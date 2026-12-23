# -*- coding: utf-8 -*-
"""Build ONE base body + face sample from MPFB2 (CC0 base + CC0 skin) and render evidence.

No procedural body assembly, no complex clothing, no scene/animation.
Run:
  BLENDER_USER_EXTENSIONS="D:/AI_Studio/AI/third_party/mpfb_extensions" \
    blender.exe --background --python build_sample_base.py -- --output <dir>
"""
import argparse
import bpy
import json
import os
import sys
from mathutils import Vector

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)
import mpfb_bootstrap as boot

REPO = os.path.dirname(os.path.dirname(SCRIPT_DIR))
SKIN_MHMAT = os.path.join(REPO, "third_party", "asset_packs", "skins",
                          "toigo_light_skin_male_freckles",
                          "toigo_light_skin_male_freckles.mhmat")


def parse_args():
    argv = sys.argv
    extra = argv[argv.index("--") + 1:] if "--" in argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--output", required=True)
    p.add_argument("--samples", type=int, default=24)
    return p.parse_args(extra)


def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def make_cam(name, loc, target, lens, coll):
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    cd.sensor_width = 36.0
    ob = bpy.data.objects.new(name, cd)
    coll.objects.link(ob)
    ob.location = Vector(loc)
    aim(ob, target)
    return ob


def make_area(name, loc, target, energy, size, color, coll):
    ld = bpy.data.lights.new(name, "AREA")
    ld.energy = energy
    ld.shape = "DISK"
    ld.size = size
    ld.color = color
    ob = bpy.data.objects.new(name, ld)
    coll.objects.link(ob)
    ob.location = Vector(loc)
    aim(ob, target)
    return ob


def add_cc0_eyes(human, eye_z):
    """Import CC0 realistic eyeball meshes from Blender Human Base Meshes bundle."""
    bundle = os.path.join(REPO, "third_party", "human-base-meshes-bundle-v1.4.1",
                          "human_base_meshes_bundle.blend")
    with bpy.data.libraries.load(bundle, link=False) as (df, dt):
        dt.objects = [n for n in df.objects if n.startswith("GEO-body_male_realistic.eye.")]
    # Procedural eye material (sclera / iris / pupil) using generated coords
    em = bpy.data.materials.new("MAT_CHR_ProceduralEye")
    em.use_nodes = True
    nt = em.node_tree
    bsdf = nt.nodes.get("Principled BSDF") or nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.06
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.45
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs["Vector"])
    dx = nt.nodes.new("ShaderNodeMath")
    dx.operation = "SUBTRACT"
    dx.inputs[1].default_value = 0.5
    nt.links.new(sep.outputs["X"], dx.inputs[0])
    dz = nt.nodes.new("ShaderNodeMath")
    dz.operation = "SUBTRACT"
    dz.inputs[1].default_value = 0.5
    nt.links.new(sep.outputs["Z"], dz.inputs[0])
    sqx = nt.nodes.new("ShaderNodeMath"); sqx.operation = "MULTIPLY"
    nt.links.new(dx.outputs[0], sqx.inputs[0]); nt.links.new(dx.outputs[0], sqx.inputs[1])
    sqz = nt.nodes.new("ShaderNodeMath"); sqz.operation = "MULTIPLY"
    nt.links.new(dz.outputs[0], sqz.inputs[0]); nt.links.new(dz.outputs[0], sqz.inputs[1])
    add = nt.nodes.new("ShaderNodeMath"); add.operation = "ADD"
    nt.links.new(sqx.outputs[0], add.inputs[0]); nt.links.new(sqz.outputs[0], add.inputs[1])
    rad = nt.nodes.new("ShaderNodeMath"); rad.operation = "SQRT"
    nt.links.new(add.outputs[0], rad.inputs[0])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    cr = ramp.color_ramp
    cr.elements[0].position = 0.0
    cr.elements[0].color = (0.01, 0.01, 0.012, 1.0)     # pupil
    e1 = cr.elements.new(0.075); e1.color = (0.02, 0.02, 0.02, 1.0)
    e2 = cr.elements.new(0.085); e2.color = (0.16, 0.09, 0.045, 1.0)  # iris
    e3 = cr.elements.new(0.165); e3.color = (0.10, 0.055, 0.025, 1.0)
    e4 = cr.elements.new(0.175); e4.color = (0.90, 0.88, 0.84, 1.0)   # sclera
    nt.links.new(rad.outputs[0], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    created = []
    for ob in dt.objects:
        if ob is None:
            continue
        side = -1 if ob.name.endswith(".L") else 1
        ob.name = "CHR_SAMPLE_Eye_" + ("L" if side < 0 else "R")
        ob.scale = (0.86, 0.86, 0.86)
        ob.location = (side * 0.034, -0.078, eye_z)
        ob.data.materials.clear()
        ob.data.materials.append(em)
        human.users_collection[0].objects.link(ob)
        created.append(ob.name)
    return created


def render_cam(scene, cam, path, w, h, samples):
    scene.camera = cam
    scene.render.resolution_x = w
    scene.render.resolution_y = h
    scene.cycles.samples = samples
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    return {"path": path, "bytes": os.path.getsize(path) if os.path.exists(path) else 0,
            "resolution": [w, h], "camera": cam.name}


def main():
    opt = parse_args()
    out = os.path.abspath(opt.output)
    os.makedirs(out, exist_ok=True)
    for sub in ("full_body", "face", "details", "topology", "uv", "skin_test"):
        os.makedirs(os.path.join(out, sub), exist_ok=True)
    blend_path = os.path.join(out, "CHR_SAMPLE_BASE.blend")
    if os.path.exists(blend_path):
        raise RuntimeError("Refusing to overwrite: " + blend_path)

    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    scene = bpy.context.scene
    HumanService = boot.dynamic_import("mpfb.services.humanservice", "HumanService")

    human = HumanService.create_human()
    human.name = "CHR_SAMPLE_BaseMesh"
    quads = sum(1 for p in human.data.polygons if len(p.vertices) == 4)
    if os.path.exists(SKIN_MHMAT):
        HumanService.set_character_skin(SKIN_MHMAT, human, skin_type="ENHANCED_SSS")
        skin_source = SKIN_MHMAT
    else:
        skin_source = "MISSING:" + SKIN_MHMAT

    # Collections
    c_studio = bpy.data.collections.new("SAMPLE_STUDIO")
    scene.collection.children.link(c_studio)
    c_cams = bpy.data.collections.new("SAMPLE_CAMERAS")
    scene.collection.children.link(c_cams)

    # Neutral studio lighting (Key / Fill / Rim)
    make_area("LGT_Key", (1.8, -2.6, 3.2), (0, 0, 1.1), 420, 2.4, (1.0, 0.96, 0.92), c_studio)
    make_area("LGT_Fill", (-2.2, -1.8, 1.8), (0, 0, 1.0), 180, 2.8, (0.90, 0.94, 1.0), c_studio)
    make_area("LGT_Rim", (0.0, 2.4, 2.8), (0, 0, 1.2), 520, 2.0, (1.0, 0.94, 0.86), c_studio)
    world = bpy.data.worlds.new("SampleWorld")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg is None:
        bg = world.node_tree.nodes.new("ShaderNodeBackground")
        out_node = world.node_tree.nodes.get("World Output") or world.node_tree.nodes.new("ShaderNodeOutputWorld")
        world.node_tree.links.new(bg.outputs["Background"], out_node.inputs["Surface"])
    bg.inputs["Color"].default_value = (0.16, 0.17, 0.19, 1.0)
    bg.inputs["Strength"].default_value = 0.25

    # Camera coordinates derived from MPFB human bbox
    zs = [v.co.z for v in human.data.vertices]
    zmin, zmax = min(zs), max(zs)
    head_z = zmax - 0.115
    eye_z = head_z + 0.01
    mouth_z = head_z - 0.08
    eye_objects = add_cc0_eyes(human, eye_z)
    # Locate right hand region
    hand_pts = [v.co for v in human.data.vertices if v.co.x > 0.32 and v.co.z < 1.05]
    if hand_pts:
        hand_c = Vector((sum(p.x for p in hand_pts) / len(hand_pts),
                         sum(p.y for p in hand_pts) / len(hand_pts),
                         sum(p.z for p in hand_pts) / len(hand_pts)))
    else:
        hand_c = Vector((0.45, 0.0, 0.85))

    cams = {
        "full_front": make_cam("CAM_Full_Front", (0, -4.2, 0.90), (0, 0, 0.85), 55, c_cams),
        "full_side": make_cam("CAM_Full_Side", (4.2, 0, 0.90), (0, 0, 0.85), 55, c_cams),
        "full_back": make_cam("CAM_Full_Back", (0, 4.2, 0.90), (0, 0, 0.85), 55, c_cams),
        "face_front": make_cam("CAM_Face_Front", (0, -0.92, head_z), (0, -0.03, head_z - 0.02), 70, c_cams),
        "face_side": make_cam("CAM_Face_Side", (0.92, 0.0, head_z), (0, -0.03, head_z - 0.02), 70, c_cams),
        "face_45": make_cam("CAM_Face_45", (0.65, -0.65, head_z + 0.02), (0, -0.03, head_z - 0.02), 70, c_cams),
        "detail_eye": make_cam("CAM_Detail_Eye", (0.16, -0.42, eye_z + 0.01), (0.035, -0.09, eye_z), 85, c_cams),
        "detail_nose": make_cam("CAM_Detail_Nose", (0.10, -0.42, eye_z - 0.04), (0, -0.11, eye_z - 0.05), 85, c_cams),
        "detail_mouth": make_cam("CAM_Detail_Mouth", (0.09, -0.40, mouth_z + 0.01), (0, -0.10, mouth_z), 85, c_cams),
        "detail_ear": make_cam("CAM_Detail_Ear", (0.42, -0.04, head_z), (0.09, 0.0, head_z), 85, c_cams),
        "detail_hand": make_cam("CAM_Detail_Hand", (hand_c.x + 0.35, hand_c.y - 0.35, hand_c.z + 0.08), hand_c, 85, c_cams),
    }

    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    # Try OptiX GPU, fallback CPU
    try:
        prefs = bpy.context.preferences.addons["cycles"].preferences
        prefs.compute_device_type = "OPTIX"
        prefs.get_devices()
        if any(d.type == "OPTIX" for d in prefs.devices):
            for d in prefs.devices:
                d.use = (d.type == "OPTIX")
            scene.cycles.device = "GPU"
    except Exception as exc:
        print("GPU fallback:", exc, flush=True)
    scene.cycles.use_denoising = True
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.exposure = 0.0
    device = scene.cycles.device

    bpy.ops.wm.save_as_mainfile(filepath=blend_path)

    evidence = {}
    for name in ("full_front", "full_side", "full_back"):
        sub = "full_body" if name.startswith("full") else "face"
        evidence[name] = render_cam(scene, cams[name], os.path.join(out, sub, name + ".png"),
                                    480, 720, opt.samples)
    for name in ("face_front", "face_side", "face_45"):
        evidence[name] = render_cam(scene, cams[name], os.path.join(out, "face", name + ".png"),
                                    540, 540, opt.samples)
    for name in ("detail_eye", "detail_nose", "detail_mouth", "detail_ear", "detail_hand"):
        evidence[name] = render_cam(scene, cams[name], os.path.join(out, "details", name + ".png"),
                                    480, 480, opt.samples)

    # Topology wireframe evidence: duplicate with wireframe modifier
    wire = human.copy()
    wire.data = human.data.copy()
    scene.collection.objects.link(wire)
    wire.name = "CHR_SAMPLE_WireframeOverlay"
    wm = bpy.data.materials.new("MAT_WireOverlay")
    wm.use_nodes = True
    wb = wm.node_tree.nodes.get("Principled BSDF") or wm.node_tree.nodes.new("ShaderNodeBsdfPrincipled")
    wb.inputs["Base Color"].default_value = (0.0, 0.0, 0.0, 1.0)
    wb.inputs["Emission Color"].default_value = (0.0, 0.0, 0.0, 1.0)
    wire.data.materials.clear()
    wire.data.materials.append(wm)
    mod = wire.modifiers.new("Wireframe", "WIREFRAME")
    mod.thickness = 0.0007
    mod.use_replace = True
    human.hide_render = True
    evidence["topology_face_wire"] = render_cam(scene, cams["face_45"],
                                                os.path.join(out, "topology", "topology_face_wire.png"),
                                                540, 540, 8)
    evidence["topology_body_wire"] = render_cam(scene, cams["full_front"],
                                                os.path.join(out, "topology", "topology_body_wire.png"),
                                                480, 720, 8)
    human.hide_render = False
    bpy.data.objects.remove(wire, do_unlink=True)

    # UV layout check image: Blender native export (needs GPU drawing), SVG fallback in background
    uv_png = os.path.join(out, "uv", "uv_layout.png")
    uv_svg = os.path.join(out, "uv", "uv_layout.svg")
    uv_ok = False
    try:
        bpy.ops.object.select_all(action="DESELECT")
        human.select_set(True)
        bpy.context.view_layer.objects.active = human
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.uv.export_layout(filepath=uv_png, size=(1024, 1024))
        bpy.ops.object.mode_set(mode="OBJECT")
        uv_ok = os.path.exists(uv_png) and os.path.getsize(uv_png) > 0
    except Exception as exc:
        print("UV_EXPORT_NATIVE_UNAVAILABLE=", str(exc)[:120], flush=True)
        try:
            bpy.ops.object.mode_set(mode="OBJECT")
        except Exception:
            pass
    if not uv_ok:
        uv_layer = human.data.uv_layers.active
        lines = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">',
                 '<rect width="1024" height="1024" fill="#14161a"/>',
                 '<rect x="0" y="0" width="1024" height="1024" fill="none" stroke="#4a5568" stroke-width="2"/>']
        for poly in human.data.polygons:
            pts = []
            for li in poly.loop_indices:
                u, v = uv_layer.data[li].uv
                pts.append("%.1f,%.1f" % (u * 1024, (1.0 - v) * 1024))
            lines.append('<polygon points="%s" fill="rgba(90,170,220,0.12)" stroke="#6bb6e8" stroke-width="0.35"/>' % " ".join(pts))
        lines.append('</svg>')
        with open(uv_svg, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
        print("UV_SVG_FALLBACK=", uv_svg, flush=True)
    evidence["uv_layout"] = {"path": uv_png if uv_ok else uv_svg,
                             "format": "PNG" if uv_ok else "SVG",
                             "bytes": os.path.getsize(uv_png if uv_ok else uv_svg)}

    # Skin material test: neutral clay comparison (single matte grey) vs CC0 skin
    skin_mat_backup = list(human.data.materials)
    clay = bpy.data.materials.new("MAT_Clay_Test")
    clay.use_nodes = True
    cb = clay.node_tree.nodes.get("Principled BSDF") or clay.node_tree.nodes.new("ShaderNodeBsdfPrincipled")
    cb.inputs["Base Color"].default_value = (0.55, 0.54, 0.52, 1.0)
    cb.inputs["Roughness"].default_value = 0.65
    human.data.materials.clear()
    human.data.materials.append(clay)
    evidence["skin_clay_comparison"] = render_cam(scene, cams["face_45"],
                                                  os.path.join(out, "skin_test", "skin_clay_face_45.png"),
                                                  540, 540, opt.samples)
    human.data.materials.clear()
    for m in skin_mat_backup:
        human.data.materials.append(m)
    evidence["skin_cc0_face_45"] = render_cam(scene, cams["face_45"],
                                              os.path.join(out, "skin_test", "skin_cc0_face_45.png"),
                                              540, 540, opt.samples)

    # Restore default camera and save final editable project
    scene.camera = cams["face_45"]
    scene.render.resolution_x = 540
    scene.render.resolution_y = 540
    scene.cycles.samples = opt.samples
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)

    manifest = {
        "blend": blend_path,
        "blender": bpy.app.version_string,
        "base_source": "MPFB2 v2.0.18 (CC0 core assets)",
        "skin_source": skin_source,
        "eye_objects": eye_objects,
        "device": device,
        "samples": opt.samples,
        "mesh": {"verts": len(human.data.vertices), "faces": len(human.data.polygons),
                 "quad_ratio": round(quads / max(len(human.data.polygons), 1), 3),
                 "uv_layers": [u.name for u in human.data.uv_layers],
                 "materials": [m.name for m in human.data.materials if m],
                 "height_m": round(zmax - zmin, 3)},
        "evidence": evidence,
    }
    with open(os.path.join(out, "evidence_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print("SAMPLE_BLEND=" + blend_path, flush=True)
    print("SAMPLE_EVIDENCE=%d" % len(evidence), flush=True)


if __name__ == "__main__":
    main()
