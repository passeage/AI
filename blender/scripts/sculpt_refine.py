# -*- coding: utf-8 -*-
"""Continuous anatomical sculpting & facial refinement on the approved MPFB base mesh.

Deforms the EXISTING 100%-quad mesh along smooth 3D anatomical influence fields
(never stacks spheres or拼接 geometry), preserves topology and identity,
adds Multires for subdivision, and recalibrates CC0 eyeballs with object-space iris.

Run:
  blender.exe --background <v1_initial/CHR_SAMPLE_BASE.blend> --python sculpt_refine.py \
    -- --output <v2_sculpt/CHR_SCULPT_v2.blend> --evidence <v2_sculpt/evidence>
"""
import argparse
import bpy
import json
import math
import os
import sys
from mathutils import Vector

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)
import mpfb_bootstrap as boot  # noqa: F401  (keeps MPFB extension available if needed)


def parse_args():
    argv = sys.argv
    extra = argv[argv.index("--") + 1:] if "--" in argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--output", required=True)
    p.add_argument("--evidence", required=True)
    p.add_argument("--samples", type=int, default=24)
    p.add_argument("--intensity", type=float, default=1.0)
    return p.parse_args(extra)


def g3(p, c, s):
    return math.exp(-0.5 * (((p.x - c[0]) / s[0]) ** 2 +
                            ((p.y - c[1]) / s[1]) ** 2 +
                            ((p.z - c[2]) / s[2]) ** 2))


def seg_field(p, a, b, radius, longitudinal_sigma=None):
    """Smooth Gaussian distance to a 3D anatomical segment (ridge/groove)."""
    va, vb = Vector(a), Vector(b)
    ab = vb - va
    l2 = ab.length_squared
    t = max(0.0, min(1.0, (p - va).dot(ab) / max(l2, 1e-9)))
    closest = va + ab * t
    d = (p - closest).length
    val = math.exp(-0.5 * (d / radius) ** 2)
    if longitudinal_sigma:
        mid = (va + vb) * 0.5
        val *= math.exp(-0.5 * ((p - mid).length / longitudinal_sigma) ** 2)
    return val


def build_fields(intensity):
    """Anatomical continuous displacement fields, in meters, along surface normal."""
    F = []

    def add(name, amp, fn, side=None, asym=0.03):
        F.append({"name": name, "amp": amp * intensity, "fn": fn,
                  "side": side, "asym": asym})

    # ---- Shoulder / neck / clavicle ----
    add("clavicle_ridge", 0.0085, lambda p: seg_field(p, (0.015, -0.118, 1.405), (0.175, -0.055, 1.395), 0.014), side=1)
    add("supraclavicular_fossa", -0.0070, lambda p: g3(p, (0.095, -0.080, 1.425), (0.040, 0.030, 0.016)), side=1)
    add("sternocleidomastoid", 0.0060, lambda p: seg_field(p, (0.055, 0.010, 1.465), (0.020, -0.115, 1.385), 0.012), side=1)
    add("trapezius_slope", 0.0090, lambda p: seg_field(p, (0.042, 0.032, 1.485), (0.180, 0.008, 1.390), 0.032), side=1)
    add("deltoid_cap", 0.0130, lambda p: g3(p, (0.195, -0.015, 1.330), (0.045, 0.045, 0.060)), side=1)
    add("sternal_notch", -0.0050, lambda p: g3(p, (0.0, -0.125, 1.400), (0.014, 0.020, 0.014)))

    # ---- Chest / back musculature ----
    add("pectoralis_major", 0.0140, lambda p: g3(p, (0.088, -0.098, 1.292), (0.065, 0.036, 0.046)), side=1)
    add("pectoralis_inferior_fold", -0.0045, lambda p: seg_field(p, (0.025, -0.115, 1.240), (0.155, -0.075, 1.245), 0.010), side=1)
    add("sternum_groove", -0.0055, lambda p: g3(p, (0.0, -0.120, 1.300), (0.014, 0.025, 0.075)))
    add("serratus", 0.0050, lambda p: g3(p, (0.145, -0.072, 1.205), (0.030, 0.028, 0.045)), side=1)
    add("scapula_ridge", 0.0075, lambda p: g3(p, (0.120, 0.055, 1.320), (0.042, 0.022, 0.050)), side=1)
    add("latissimus_dorsi", 0.0085, lambda p: g3(p, (0.125, 0.050, 1.190), (0.052, 0.028, 0.080)), side=1)
    add("erector_spinae_groove", -0.0055, lambda p: g3(p, (0.0, 0.058, 1.200), (0.020, 0.020, 0.130)))

    # ---- Abdomen / pelvis ----
    add("rectus_abdominis", 0.0052, lambda p: g3(p, (0.042, -0.108, 1.105), (0.032, 0.032, 0.085)), side=1)
    add("linea_alba", -0.0028, lambda p: g3(p, (0.0, -0.118, 1.100), (0.012, 0.025, 0.095)))
    add("external_oblique", 0.0042, lambda p: g3(p, (0.130, -0.055, 1.080), (0.035, 0.040, 0.070)), side=1)
    add("iliac_crest", 0.0060, lambda p: g3(p, (0.125, -0.040, 1.000), (0.038, 0.040, 0.030)), side=1)
    add("inguinal_crease", -0.0035, lambda p: g3(p, (0.088, -0.100, 0.925), (0.045, 0.025, 0.018)), side=1)

    # ---- Arms (A-pose) ----
    add("biceps", 0.0050, lambda p: seg_field(p, (0.225, -0.040, 1.255), (0.290, -0.035, 1.130), 0.032), side=1)
    add("triceps", 0.0042, lambda p: seg_field(p, (0.235, 0.015, 1.260), (0.300, 0.020, 1.130), 0.032), side=1)
    add("brachioradialis", 0.0040, lambda p: seg_field(p, (0.345, -0.040, 1.070), (0.420, -0.035, 0.960), 0.028), side=1)
    add("olecranon", 0.0028, lambda p: g3(p, (0.330, 0.018, 1.085), (0.020, 0.018, 0.022)), side=1)
    add("wrist_taper", -0.0025, lambda p: g3(p, (0.455, -0.020, 0.915), (0.028, 0.025, 0.025)), side=1)

    # ---- Legs ----
    add("vastus_lateralis", 0.0060, lambda p: g3(p, (0.140, -0.060, 0.700), (0.040, 0.045, 0.105)), side=1)
    add("vastus_medialis", 0.0050, lambda p: g3(p, (0.065, -0.075, 0.600), (0.032, 0.035, 0.070)), side=1)
    add("patella", 0.0050, lambda p: g3(p, (0.105, -0.112, 0.500), (0.026, 0.022, 0.026)), side=1)
    add("hamstring", 0.0048, lambda p: g3(p, (0.105, 0.060, 0.685), (0.040, 0.035, 0.110)), side=1)
    add("gastrocnemius", 0.0070, lambda p: g3(p, (0.115, 0.052, 0.340), (0.038, 0.035, 0.090)), side=1)
    add("achilles_tendon", 0.0028, lambda p: g3(p, (0.115, 0.045, 0.155), (0.015, 0.015, 0.065)), side=1)
    add("medial_malleolus", 0.0030, lambda p: g3(p, (0.088, -0.020, 0.090), (0.016, 0.018, 0.022)), side=1)

    # ---- Face (eye_z ~ 1.562, mouth ~ 1.472, chin ~ 1.440) ----
    add("brow_ridge", 0.0045, lambda p: g3(p, (0.034, -0.142, 1.586), (0.032, 0.020, 0.010)), side=1)
    add("glabella", 0.0022, lambda p: g3(p, (0.0, -0.148, 1.580), (0.014, 0.018, 0.010)))
    add("orbital_rim_upper", 0.0028, lambda p: seg_field(p, (0.012, -0.145, 1.576), (0.058, -0.132, 1.570), 0.006), side=1)
    add("zygomatic_arch", 0.0042, lambda p: g3(p, (0.062, -0.125, 1.538), (0.022, 0.024, 0.018)), side=1)
    add("nasal_bridge", 0.0055, lambda p: seg_field(p, (0.0, -0.152, 1.568), (0.0, -0.165, 1.515), 0.010))
    add("nasal_tip", 0.0060, lambda p: g3(p, (0.0, -0.172, 1.505), (0.012, 0.012, 0.010)))
    add("nasal_alae", 0.0036, lambda p: g3(p, (0.017, -0.160, 1.502), (0.008, 0.010, 0.008)), side=1)
    add("nasolabial_fold", -0.0022, lambda p: seg_field(p, (0.025, -0.152, 1.498), (0.042, -0.132, 1.460), 0.007), side=1)
    add("philtrum", -0.0016, lambda p: g3(p, (0.0, -0.152, 1.485), (0.007, 0.008, 0.007)))
    add("upper_lip", 0.0030, lambda p: g3(p, (0.0, -0.150, 1.477), (0.024, 0.008, 0.0045)))
    add("lower_lip", 0.0032, lambda p: g3(p, (0.0, -0.148, 1.464), (0.023, 0.008, 0.005)))
    add("mouth_line", -0.0018, lambda p: g3(p, (0.0, -0.152, 1.471), (0.024, 0.007, 0.002)))
    add("mental_protuberance", 0.0042, lambda p: g3(p, (0.0, -0.140, 1.440), (0.020, 0.016, 0.014)))
    add("jaw_angle", 0.0030, lambda p: g3(p, (0.075, -0.015, 1.470), (0.020, 0.026, 0.024)), side=1)
    add("ear_helix", 0.0024, lambda p: g3(p, (0.090, 0.002, 1.550), (0.008, 0.016, 0.024)), side=1)

    # ---- Hands / feet ----
    add("knuckle_ridge", 0.0018, lambda p: g3(p, (0.460, -0.090, 0.905), (0.030, 0.030, 0.015)), side=1)
    add("thenar_eminence", 0.0018, lambda p: g3(p, (0.435, -0.055, 0.930), (0.025, 0.022, 0.022)), side=1)
    add("foot_arch", 0.0020, lambda p: g3(p, (0.105, -0.055, 0.040), (0.025, 0.045, 0.018)), side=1)
    add("toe_ridge", 0.0014, lambda p: g3(p, (0.105, -0.125, 0.022), (0.035, 0.030, 0.012)), side=1)

    # ---- v4 sharper anatomical planes & separation grooves ----
    add("clavicle_crisp_ridge", 0.0100, lambda p: seg_field(p, (0.020, -0.122, 1.410), (0.175, -0.058, 1.398), 0.009), side=1)
    add("deltopectoral_groove", -0.0070, lambda p: seg_field(p, (0.155, -0.085, 1.365), (0.155, -0.075, 1.270), 0.011), side=1)
    add("pectoralis_low_plane", 0.0110, lambda p: g3(p, (0.085, -0.102, 1.275), (0.058, 0.028, 0.032)), side=1)
    add("pectoralis_inferior_crease_v4", -0.0065, lambda p: seg_field(p, (0.025, -0.118, 1.235), (0.150, -0.078, 1.240), 0.008), side=1)
    add("scapular_spine", 0.0075, lambda p: seg_field(p, (0.030, 0.055, 1.355), (0.150, 0.048, 1.335), 0.010), side=1)
    add("rectus_tendinous_inscription", -0.0035, lambda p: seg_field(p, (0.012, -0.118, 1.125), (0.072, -0.100, 1.125), 0.006), side=1)
    add("linea_alba_v4", -0.0040, lambda p: seg_field(p, (0.0, -0.120, 1.020), (0.0, -0.118, 1.180), 0.008))
    add("iliac_crest_v4", 0.0080, lambda p: seg_field(p, (0.045, -0.095, 1.015), (0.145, -0.035, 1.010), 0.011), side=1)
    add("vastus Medialis_teardrop", 0.0070, lambda p: g3(p, (0.070, -0.085, 0.585), (0.026, 0.028, 0.055)), side=1)
    add("patellar_tendon_groove", -0.0040, lambda p: g3(p, (0.105, -0.108, 0.455), (0.018, 0.018, 0.035)), side=1)
    add("gastrocnemius_medial_head", 0.0060, lambda p: g3(p, (0.092, 0.055, 0.360), (0.024, 0.025, 0.065)), side=1)
    add("brow_arch_v4", 0.0040, lambda p: seg_field(p, (0.012, -0.145, 1.590), (0.062, -0.130, 1.582), 0.007), side=1)
    add("lower_eyelid_rim", 0.0025, lambda p: seg_field(p, (0.012, -0.145, 1.552), (0.058, -0.132, 1.556), 0.006), side=1)
    add("nasal_alar_crease", -0.0020, lambda p: seg_field(p, (0.019, -0.160, 1.512), (0.028, -0.148, 1.495), 0.006), side=1)
    add("mentolabial_sulcus", -0.0025, lambda p: g3(p, (0.0, -0.145, 1.452), (0.024, 0.012, 0.006)))
    return F


def apply_anatomical_fields(human, intensity):
    mesh = human.data
    fields = build_fields(intensity)
    before = [v.co.copy() for v in mesh.vertices]
    normals = [v.normal.copy() for v in mesh.vertices]
    stats = {}
    for f in fields:
        stats[f["name"]] = {"amp_mm": round(f["amp"] * 1000, 2), "affected_verts": 0}
    for i, v in enumerate(mesh.vertices):
        p = before[i]
        n = normals[i]
        delta = 0.0
        for f in fields:
            side = f["side"]
            if side is not None:
                # Mirror x for right/left side; slight natural asymmetry
                q = Vector((abs(p.x), p.y, p.z))
                w = f["fn"](q) * f["amp"]
                if p.x < 0:
                    w *= (1.0 - f["asym"])
                else:
                    w *= (1.0 + f["asym"] * 0.3)
            else:
                w = f["fn"](p) * f["amp"]
            if abs(w) > 1e-6:
                delta += w
                stats[f["name"]]["affected_verts"] += 1
        # Clamp per-vertex displacement to avoid self-intersection
        delta = max(-0.011, min(0.011, delta))
        v.co = p + n * delta
    mesh.update()
    return stats


def fix_eyes(human):
    """Recalibrate CC0 eyeballs to eyelid opening with object-space iris shader."""
    zmax = max(v.co.z for v in human.data.vertices)
    eye_z = zmax - 0.115 + 0.01
    em = bpy.data.materials.get("MAT_CHR_ProceduralEye") or bpy.data.materials.new("MAT_CHR_ProceduralEye")
    em.use_nodes = True
    nt = em.node_tree
    nt.nodes.clear()
    outn = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.05
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.55
    tc = nt.nodes.new("ShaderNodeTexCoord")
    norm = nt.nodes.new("ShaderNodeVectorMath"); norm.operation = "NORMALIZE"
    nt.links.new(tc.outputs["Object"], norm.inputs[0])
    dot = nt.nodes.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"
    dot.inputs[1].default_value = (0.0, -1.0, 0.0)
    nt.links.new(norm.outputs["Vector"], dot.inputs[0])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    cr = ramp.color_ramp
    cr.elements[0].position = 0.0; cr.elements[0].color = (0.90, 0.88, 0.84, 1.0)
    e1 = cr.elements.new(0.70); e1.color = (0.90, 0.88, 0.84, 1.0)
    e2 = cr.elements.new(0.73); e2.color = (0.17, 0.095, 0.042, 1.0)
    e3 = cr.elements.new(0.955); e3.color = (0.08, 0.042, 0.020, 1.0)
    e4 = cr.elements.new(0.970); e4.color = (0.008, 0.008, 0.010, 1.0)
    nt.links.new(dot.outputs["Value"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(bsdf.outputs["BSDF"], outn.inputs["Surface"])
    info = {}
    for name in ("CHR_SAMPLE_Eye_R", "CHR_SAMPLE_Eye_L"):
        o = bpy.data.objects.get(name)
        if not o:
            continue
        side = 1 if name.endswith("_R") else -1
        o.location = (side * 0.034, -0.118, eye_z - 0.002)
        o.scale = (0.75, 0.75, 0.75)
        o.data.materials.clear()
        o.data.materials.append(em)
        info[name] = list(round(x, 4) for x in o.location)
    return info


def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def render_cam(scene, cam, path, w, h, samples):
    scene.camera = cam
    scene.render.resolution_x = w
    scene.render.resolution_y = h
    scene.cycles.samples = samples
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    return {"path": path, "bytes": os.path.getsize(path) if os.path.exists(path) else 0}


def main():
    opt = parse_args()
    out_blend = os.path.abspath(opt.output)
    ev = os.path.abspath(opt.evidence)
    os.makedirs(os.path.dirname(out_blend), exist_ok=True)
    for sub in ("full_body", "face", "details", "sculpt_regions", "comparison"):
        os.makedirs(os.path.join(ev, sub), exist_ok=True)
    if os.path.exists(out_blend):
        raise RuntimeError("Refusing to overwrite: " + out_blend)

    human = bpy.data.objects.get("CHR_SAMPLE_BaseMesh")
    if not human:
        raise RuntimeError("CHR_SAMPLE_BaseMesh not found")
    scene = bpy.context.scene
    stats = apply_anatomical_fields(human, opt.intensity)
    eye_info = fix_eyes(human)

    # Add Multires for continuous subdivision (fallback Subsurf if shape keys conflict)
    multires = "NONE"
    try:
        m = human.modifiers.new("Sculpt_Multires", "MULTIRES")
        bpy.context.view_layer.objects.active = human
        bpy.ops.object.multires_subdivide(modifier=m.name, mode="CATMULL_CLARK")
        m.levels = 1
        m.render_levels = 1
        multires = "MULTIRES_LEVEL_1"
    except Exception as exc:
        print("MULTIRES_FALLBACK=", exc, flush=True)
        s = human.modifiers.new("Sculpt_Subsurf", "SUBSURF")
        s.levels = 1
        s.render_levels = 1
        multires = "SUBSURF_LEVEL_1"

    # Structure report
    mesh = human.data
    import bmesh
    bm = bmesh.new(); bm.from_mesh(mesh)
    nonmanifold = sum(1 for e in bm.edges if len(e.link_faces) > 2)
    boundary = sum(1 for e in bm.edges if len(e.link_faces) == 1)
    degenerate = sum(1 for f in bm.faces if f.calc_area() <= 1e-12)
    bm.free()
    quads = sum(1 for p in mesh.polygons if len(p.vertices) == 4)
    structure = {"verts": len(mesh.vertices), "faces": len(mesh.polygons),
                 "quads": quads, "quad_ratio": round(quads / max(len(mesh.polygons), 1), 4),
                 "nonmanifold_edges": nonmanifold, "boundary_edges": boundary,
                 "degenerate_faces": degenerate, "uv_layers": [u.name for u in mesh.uv_layers],
                 "materials": [m.name for m in mesh.materials if m],
                 "multires": multires, "eyes": eye_info}

    # Raking key light for anatomical relief readability (preserves original studio lights)
    ld = bpy.data.lights.new("LGT_Sculpt_Raking", "AREA")
    ld.energy = 260
    ld.shape = "DISK"
    ld.size = 0.7
    ld.color = (1.0, 0.95, 0.88)
    rk = bpy.data.objects.new("LGT_Sculpt_Raking", ld)
    (bpy.data.collections.get("SAMPLE_STUDIO") or scene.collection).objects.link(rk)
    rk.location = Vector((1.35, -1.10, 1.85))
    rk.rotation_euler = (Vector((0, -0.05, 1.25)) - rk.location).to_track_quat("-Z", "Y").to_euler()
    kb = bpy.data.objects.get("LGT_Key")
    if kb:
        kb.data.energy = 240
    fb = bpy.data.objects.get("LGT_Fill")
    if fb:
        fb.data.energy = 90

    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    try:
        prefs = bpy.context.preferences.addons["cycles"].preferences
        prefs.compute_device_type = "OPTIX"; prefs.get_devices()
        if any(d.type == "OPTIX" for d in prefs.devices):
            for d in prefs.devices: d.use = (d.type == "OPTIX")
            scene.cycles.device = "GPU"
    except Exception:
        pass
    scene.cycles.use_denoising = True
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.view_settings.view_transform = "AgX"

    # Cameras from existing + new sculpt-region cameras
    zs = [v.co.z for v in mesh.vertices]
    zmax = max(zs)
    head_z = zmax - 0.115
    eye_z = head_z + 0.01
    cams = {
        "full_front": bpy.data.objects["CAM_Full_Front"],
        "full_side": bpy.data.objects["CAM_Full_Side"],
        "full_back": bpy.data.objects["CAM_Full_Back"],
        "face_front": bpy.data.objects["CAM_Face_Front"],
        "face_45": bpy.data.objects["CAM_Face_45"],
        "face_side": bpy.data.objects["CAM_Face_Side"],
        "detail_eye": bpy.data.objects["CAM_Detail_Eye"],
        "detail_nose": bpy.data.objects["CAM_Detail_Nose"],
        "detail_mouth": bpy.data.objects["CAM_Detail_Mouth"],
        "detail_ear": bpy.data.objects["CAM_Detail_Ear"],
        "detail_hand": bpy.data.objects["CAM_Detail_Hand"],
    }
    c_cams = bpy.data.collections.get("SAMPLE_CAMERAS") or scene.collection

    def ncam(name, loc, target, lens):
        cd = bpy.data.cameras.new(name); cd.lens = lens
        ob = bpy.data.objects.new(name, cd); c_cams.objects.link(ob)
        ob.location = Vector(loc); aim(ob, target)
        return ob

    cams["sculpt_shoulder_neck"] = ncam("CAM_Sculpt_ShoulderNeck", (0.55, -0.85, 1.42), (0, -0.05, 1.38), 70)
    cams["sculpt_chest_front"] = ncam("CAM_Sculpt_ChestFront", (0.35, -0.95, 1.26), (0, -0.08, 1.26), 65)
    cams["sculpt_back"] = ncam("CAM_Sculpt_Back", (0.30, 0.95, 1.26), (0, 0.05, 1.26), 65)
    cams["sculpt_foot"] = ncam("CAM_Sculpt_Foot", (0.35, -0.45, 0.12), (0.105, -0.06, 0.05), 75)

    # Save refined project first
    scene.camera = cams["face_45"]
    bpy.ops.wm.save_as_mainfile(filepath=out_blend)

    evidence = {}
    plan = [
        ("full_front", "full_body", 480, 720), ("full_side", "full_body", 480, 720), ("full_back", "full_body", 480, 720),
        ("face_front", "face", 540, 540), ("face_45", "face", 540, 540), ("face_side", "face", 540, 540),
        ("detail_eye", "details", 480, 480), ("detail_nose", "details", 480, 480), ("detail_mouth", "details", 480, 480),
        ("detail_ear", "details", 480, 480), ("detail_hand", "details", 480, 480),
        ("sculpt_shoulder_neck", "sculpt_regions", 540, 540), ("sculpt_chest_front", "sculpt_regions", 540, 540),
        ("sculpt_back", "sculpt_regions", 540, 540), ("sculpt_foot", "sculpt_regions", 480, 480),
    ]
    for key, sub, w, h in plan:
        evidence[key] = render_cam(scene, cams[key], os.path.join(ev, sub, key + ".png"), w, h, opt.samples)

    with open(os.path.join(ev, "sculpt_changelog.json"), "w", encoding="utf-8") as f:
        json.dump({"blend": out_blend, "blender": bpy.app.version_string,
                   "intensity": opt.intensity, "fields": stats, "structure": structure,
                   "evidence": evidence}, f, ensure_ascii=False, indent=2)
    with open(os.path.join(ev, "mesh_structure_report.json"), "w", encoding="utf-8") as f:
        json.dump(structure, f, ensure_ascii=False, indent=2)
    print("SCULPT_BLEND=" + out_blend, flush=True)
    print("SCULPT_STRUCTURE=" + json.dumps(structure), flush=True)
    print("SCULPT_EVIDENCE=%d" % len(evidence), flush=True)


if __name__ == "__main__":
    main()
