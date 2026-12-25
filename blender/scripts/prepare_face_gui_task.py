# -*- coding: utf-8 -*-
"""Prepare GUI-ready facial refinement task scene + skin detail test on v4 baseline.

Official CC0 MakeHuman eye/eyebrow/eyelash assets are imported as REFERENCE
(not production) with clear names. Manual GUI sculpting is required to rebuild
eyelids and refine face anatomy; this script does NOT claim completion.
"""
import argparse
import bpy
import json
import os
import sys
from mathutils import Vector, Matrix

EX = r"D:\AI_Studio\AI\third_party\asset_packs\mh_system_extract"


def parse_args():
    argv = sys.argv
    extra = argv[argv.index("--") + 1:] if "--" in argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--output", required=True)
    p.add_argument("--skin-test-out", required=True)
    return p.parse_args(extra)


def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def node_by_type(nt, bl_id):
    return next((n for n in nt.nodes if n.bl_idname == bl_id), None)


def texture_mat(name, png, alpha=False, roughness=0.05, coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    bs = node_by_type(nt, "ShaderNodeBsdfPrincipled") or nt.nodes.new("ShaderNodeBsdfPrincipled")
    out = node_by_type(nt, "ShaderNodeOutputMaterial") or nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(bs.outputs["BSDF"], out.inputs["Surface"])
    bs.inputs["Roughness"].default_value = roughness
    if "Coat Weight" in bs.inputs and coat > 0:
        bs.inputs["Coat Weight"].default_value = coat
    if png and os.path.exists(png):
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = bpy.data.images.load(png, check_existing=True)
        nt.links.new(tex.outputs["Color"], bs.inputs["Base Color"])
        if alpha:
            nt.links.new(tex.outputs["Alpha"], bs.inputs["Alpha"])
    return m


def import_ref_obj(rel, name, scale, loc, mat):
    before = set(bpy.data.objects)
    bpy.ops.wm.obj_import(filepath=os.path.join(EX, rel))
    created = [o for o in bpy.data.objects if o not in before and o.type == "MESH"]
    ob = created[0]
    ob.name = name
    for extra in created[1:]:
        bpy.data.objects.remove(extra, do_unlink=True)
    ob.scale = (scale,) * 3
    ob.location = loc
    ob.data.materials.clear()
    ob.data.materials.append(mat)
    return ob


def build_skin_test(human):
    """Add restrained pore normal, roughness variation and SSS test to body material."""
    mat = human.data.materials[0]
    nt = mat.node_tree
    bs = node_by_type(nt, "ShaderNodeBsdfPrincipled")
    if bs is None:
        return {"applied": False, "reason": "Principled BSDF not found"}
    # Restrained subsurface
    if "Subsurface Weight" in bs.inputs:
        bs.inputs["Subsurface Weight"].default_value = 0.14
    if "Subsurface Radius" in bs.inputs:
        bs.inputs["Subsurface Radius"].default_value = (1.0, 0.35, 0.18)
    # Roughness variation (0.38 - 0.54) via noise
    rn = nt.nodes.new("ShaderNodeTexNoise")
    rn.inputs["Scale"].default_value = 55.0
    rn.inputs["Detail"].default_value = 3.0
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = 0.2
    mr.inputs["From Max"].default_value = 0.8
    mr.inputs["To Min"].default_value = 0.38
    mr.inputs["To Max"].default_value = 0.54
    nt.links.new(rn.outputs["Fac"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], bs.inputs["Roughness"])
    # Subtle pore micro-bump
    pn = nt.nodes.new("ShaderNodeTexNoise")
    pn.inputs["Scale"].default_value = 260.0
    pn.inputs["Detail"].default_value = 4.0
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.025
    bump.inputs["Distance"].default_value = 0.0004
    nt.links.new(pn.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bs.inputs["Normal"])
    return {"applied": True, "sss_weight": 0.14, "roughness_range": [0.38, 0.54],
            "pore_bump_strength": 0.025, "pore_noise_scale": 260.0}


def main():
    opt = parse_args()
    gui_blend = os.path.abspath(opt.output)
    skin_blend = os.path.abspath(opt.skin_test_out)
    for p in (gui_blend, skin_blend):
        if os.path.exists(p):
            raise RuntimeError("Refusing to overwrite: " + p)

    human = bpy.data.objects.get("CHR_SAMPLE_BaseMesh")
    scene = bpy.context.scene
    for n in ("CHR_SAMPLE_Eye_R", "CHR_SAMPLE_Eye_L"):
        o = bpy.data.objects.get(n)
        if o:
            bpy.data.objects.remove(o, do_unlink=True)

    # Official CC0 reference assets (scale 0.075 aligns ~24mm eyeball to MPFB socket)
    eye_mat = texture_mat("MAT_REF_OfficialBrownEye", os.path.join(EX, "eyes", "materials", "brown_eye.png"),
                          alpha=False, roughness=0.04, coat=0.6)
    brow_mat = texture_mat("MAT_REF_OfficialEyebrow", os.path.join(EX, "eyebrows", "eyebrow001", "eyebrow001.png"),
                           alpha=True, roughness=0.65)
    lash_mat = texture_mat("MAT_REF_OfficialEyelash", os.path.join(EX, "eyelashes", "eyelashes01", "eyelashes01.png"),
                           alpha=True, roughness=0.55)
    refs = [
        import_ref_obj("eyes/high-poly/high-poly.obj", "REF_CC0_OfficialHighPolyEyes", 0.075, (0, -0.005, -0.028), eye_mat),
        import_ref_obj("eyebrows/eyebrow001/eyebrow001.obj", "REF_CC0_OfficialEyebrows", 0.075, (0, -0.005, -0.028), brow_mat),
        import_ref_obj("eyelashes/eyelashes01/eyelashes01.obj", "REF_CC0_OfficialEyelashes", 0.075, (0, -0.005, -0.028), lash_mat),
    ]
    for ob in refs:
        ob["workbuddy_status"] = "REFERENCE_ONLY_NOT_PRODUCTION"

    # Add a visible text note in the GUI scene
    tc = bpy.data.curves.new("GUI_TASK_NOTE", "FONT")
    tc.body = "GUI MANUAL TASK: rebuild eyelids around eye, sculpt brow/orbit/nose/lips/ear. Ref assets are REFERENCE ONLY."
    tc.size = 0.04
    to = bpy.data.objects.new("GUI_TASK_NOTE", tc)
    scene.collection.objects.link(to)
    to.location = (-0.6, -0.4, 1.8)
    to.rotation_euler = (1.5708, 0, 0)

    # Save GUI task scene (v4 base + reference assets, no skin test applied)
    bpy.ops.wm.save_as_mainfile(filepath=gui_blend)

    # Apply skin detail test on body material and save separate variant
    skin_info = build_skin_test(human)
    bpy.ops.wm.save_as_mainfile(filepath=skin_blend)

    with open(os.path.join(os.path.dirname(gui_blend), "reports", "gui_and_skin_setup.json"), "w", encoding="utf-8") as f:
        json.dump({"gui_blend": gui_blend, "skin_test_blend": skin_blend,
                   "reference_assets": [o.name for o in refs],
                   "official_source": EX,
                   "skin_test": skin_info,
                   "manual_gui_required": True}, f, ensure_ascii=False, indent=2)
    print("GUI_BLEND=" + gui_blend, flush=True)
    print("SKIN_BLEND=" + skin_blend, flush=True)


if __name__ == "__main__":
    main()
