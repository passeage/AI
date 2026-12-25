# -*- coding: utf-8 -*-
"""Render standardized face/eye/skin evidence under 3 lighting conditions.

Run:
  blender.exe --background <face_refinement.blend> --python render_face_evidence.py \
    -- --output <evidence_dir> --samples 24
"""
import argparse
import bpy
import json
import os
import sys
from mathutils import Vector

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)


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
    ob = bpy.data.objects.get(name)
    if ob is None:
        cd = bpy.data.cameras.new(name)
        cd.lens = lens
        ob = bpy.data.objects.new(name, cd)
        coll.objects.link(ob)
    ob.location = Vector(loc)
    aim(ob, target)
    return ob


def make_light(name, loc, target, energy, size, color, coll):
    ob = bpy.data.objects.get(name)
    if ob is None:
        ld = bpy.data.lights.new(name, "AREA")
        ob = bpy.data.objects.new(name, ld)
        coll.objects.link(ob)
    ob.data.type = "AREA"
    ob.data.shape = "DISK"
    ob.data.size = size
    ob.data.energy = energy
    ob.data.color = color
    ob.location = Vector(loc)
    aim(ob, target)
    return ob


def set_lighting(mode, head_z, coll):
    """Neutral / raking / cinematic soft lighting rigs; only evidence lights are toggled."""
    for ob in bpy.data.objects:
        if ob.type == "LIGHT" and ob.name.startswith("EVID_"):
            ob.hide_render = True
    target = (0, -0.05, head_z - 0.05)
    if mode == "neutral":
        make_light("EVID_Neutral_Key", (0.9, -1.6, head_z + 0.9), target, 150, 1.6, (1.0, 0.98, 0.96), coll).hide_render = False
        make_light("EVID_Neutral_Fill", (-1.0, -1.2, head_z + 0.4), target, 80, 1.8, (0.94, 0.96, 1.0), coll).hide_render = False
        make_light("EVID_Neutral_Rim", (0, 1.2, head_z + 0.7), target, 120, 1.4, (1.0, 0.98, 0.94), coll).hide_render = False
    elif mode == "raking":
        make_light("EVID_Raking_Key", (1.25, -0.75, head_z + 0.35), (0, -0.08, head_z - 0.05), 160, 0.35, (1.0, 0.96, 0.90), coll).hide_render = False
        make_light("EVID_Raking_Fill", (-1.0, -1.0, head_z + 0.2), target, 25, 1.8, (0.90, 0.94, 1.0), coll).hide_render = False
    elif mode == "cinematic":
        make_light("EVID_Cine_Key", (-1.1, -1.3, head_z + 0.8), target, 170, 1.0, (1.0, 0.90, 0.78), coll).hide_render = False
        make_light("EVID_Cine_Fill", (1.1, -0.9, head_z + 0.2), target, 45, 1.6, (0.78, 0.86, 1.0), coll).hide_render = False
        make_light("EVID_Cine_Rim", (0.2, 1.2, head_z + 0.9), target, 220, 0.9, (1.0, 0.92, 0.82), coll).hide_render = False
    # Hide original studio lights during evidence shots so conditions are deterministic
    for ob in bpy.data.objects:
        if ob.type == "LIGHT" and not ob.name.startswith("EVID_"):
            ob.hide_render = True


def restore_lights():
    for ob in bpy.data.objects:
        if ob.type == "LIGHT":
            ob.hide_render = False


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
    for sub in ("face", "eyes", "details", "skin_lighting", "structure"):
        os.makedirs(os.path.join(out, sub), exist_ok=True)

    scene = bpy.context.scene
    human = bpy.data.objects.get("CHR_SAMPLE_BaseMesh")
    if not human:
        raise RuntimeError("CHR_SAMPLE_BaseMesh not found")
    zmax = max(v.co.z for v in human.data.vertices)
    head_z = zmax - 0.115
    eye_z = head_z + 0.01
    c_cams = bpy.data.collections.get("SAMPLE_CAMERAS") or scene.collection
    c_lights = bpy.data.collections.get("SAMPLE_STUDIO") or scene.collection

    cam_specs = {
        "face_front": ((0, -0.92, head_z), (0, -0.03, head_z - 0.02), 70),
        "face_45_L": ((0.65, -0.65, head_z + 0.02), (0, -0.03, head_z - 0.02), 70),
        "face_45_R": ((-0.65, -0.65, head_z + 0.02), (0, -0.03, head_z - 0.02), 70),
        "face_side_L": ((0.92, 0.0, head_z), (0, -0.03, head_z - 0.02), 70),
        "face_side_R": ((-0.92, 0.0, head_z), (0, -0.03, head_z - 0.02), 70),
        "eyes_both": ((0, -0.48, eye_z + 0.005), (0, -0.11, eye_z), 85),
        "eye_L": ((0.035, -0.36, eye_z), (0.034, -0.11, eye_z), 110),
        "eye_R": ((-0.035, -0.36, eye_z), (-0.034, -0.11, eye_z), 110),
        "detail_nose": ((0.10, -0.42, eye_z - 0.04), (0, -0.11, eye_z - 0.05), 85),
        "detail_mouth": ((0.09, -0.40, head_z - 0.08), (0, -0.10, head_z - 0.08), 85),
        "detail_ear_L": ((0.42, -0.04, head_z), (0.09, 0.0, head_z), 85),
        "detail_ear_R": ((-0.42, -0.04, head_z), (-0.09, 0.0, head_z), 85),
    }
    cams = {k: make_cam("EVID_CAM_" + k, loc, tgt, lens, c_cams) for k, (loc, tgt, lens) in cam_specs.items()}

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
    scene.view_settings.exposure = 0.0

    evidence = {}
    # Neutral lighting: all standardized views
    set_lighting("neutral", head_z, c_lights)
    for key in ("face_front", "face_45_L", "face_45_R", "face_side_L", "face_side_R"):
        evidence[key] = render_cam(scene, cams[key], os.path.join(out, "face", key + ".png"), 540, 540, opt.samples)
    for key in ("eyes_both", "eye_L", "eye_R"):
        evidence[key] = render_cam(scene, cams[key], os.path.join(out, "eyes", key + ".png"), 540, 540, opt.samples)
    for key in ("detail_nose", "detail_mouth", "detail_ear_L", "detail_ear_R"):
        evidence[key] = render_cam(scene, cams[key], os.path.join(out, "details", key + ".png"), 480, 480, opt.samples)

    # Three lighting conditions on face_45_L and eyes_both + skin test
    for mode in ("neutral", "raking", "cinematic"):
        set_lighting(mode, head_z, c_lights)
        evidence["skin_" + mode + "_face45"] = render_cam(scene, cams["face_45_L"],
            os.path.join(out, "skin_lighting", "skin_" + mode + "_face45.png"), 540, 540, opt.samples)
        evidence["skin_" + mode + "_eyes"] = render_cam(scene, cams["eyes_both"],
            os.path.join(out, "skin_lighting", "skin_" + mode + "_eyes.png"), 540, 540, opt.samples)

    # Eyelid/eyeball structure check: wireframe overlay on eyes
    set_lighting("raking", head_z, c_lights)
    wire = human.copy(); wire.data = human.data.copy()
    scene.collection.objects.link(wire)
    wire.name = "EVID_WireOverlay_TEMP"
    wm = bpy.data.materials.new("EVID_MAT_Wire")
    wm.use_nodes = True
    wb = wm.node_tree.nodes.get("Principled BSDF") or wm.node_tree.nodes.new("ShaderNodeBsdfPrincipled")
    wb.inputs["Base Color"].default_value = (0.02, 0.02, 0.02, 1.0)
    wire.data.materials.clear(); wire.data.materials.append(wm)
    mod = wire.modifiers.new("Wire", "WIREFRAME")
    mod.thickness = 0.0005; mod.use_replace = True
    human.hide_render = True
    evidence["eyelid_structure_wire"] = render_cam(scene, cams["eyes_both"],
        os.path.join(out, "structure", "eyelid_structure_wire.png"), 540, 540, 8)
    human.hide_render = False
    bpy.data.objects.remove(wire, do_unlink=True)

    restore_lights()
    with open(os.path.join(out, "evidence_manifest.json"), "w", encoding="utf-8") as f:
        json.dump({"blend": bpy.data.filepath, "blender": bpy.app.version_string,
                   "samples": opt.samples, "lighting_modes": ["neutral", "raking", "cinematic"],
                   "evidence": evidence}, f, ensure_ascii=False, indent=2)
    print("FACE_EVIDENCE_COUNT=%d" % len(evidence), flush=True)
    print("FACE_EVIDENCE_MANIFEST=" + os.path.join(out, "evidence_manifest.json"), flush=True)


if __name__ == "__main__":
    main()
