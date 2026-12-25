# -*- coding: utf-8 -*-
"""Attach official MakeHuman CC0 assets (eyes/eyebrows/eyelashes) to MPFB human via .mhclo vertex matching.

.mhclo data lines: v1 v2 v3 w1 w2 w3 dx dy dz
asset_vertex_pos = w1*base[v1] + w2*base[v2] + w3*base[v3] + (dx,dy,dz)
Base topology is hm08 (same family as MPFB2 human). Textures/UV come from official OBJ.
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
    p.add_argument("--evidence", required=True)
    return p.parse_args(extra)


def parse_mhclo(path):
    lines = open(path, encoding="utf-8", errors="replace").read().splitlines()
    basemesh = None
    for l in lines:
        if l.startswith("basemesh "):
            basemesh = l.split()[1]
    data = []
    for l in lines:
        s = l.strip()
        if not s or s.startswith("#"):
            continue
        parts = s.split()
        if len(parts) == 9:
            try:
                data.append((int(parts[0]), int(parts[1]), int(parts[2]),
                             float(parts[3]), float(parts[4]), float(parts[5]),
                             float(parts[6]), float(parts[7]), float(parts[8])))
            except ValueError:
                continue
        elif len(parts) == 1:
            try:
                idx = int(parts[0])
                data.append((idx, idx, idx, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0))
            except ValueError:
                continue
    return basemesh, data


def make_textured_material(name, png_path, alpha=True, roughness=0.06, coat=0.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next((n for n in nt.nodes if n.bl_idname == "ShaderNodeBsdfPrincipled"), None)
    if bsdf is None:
        bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    out_node = next((n for n in nt.nodes if n.bl_idname == "ShaderNodeOutputMaterial"), None)
    if out_node is None:
        out_node = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(bsdf.outputs["BSDF"], out_node.inputs["Surface"])
    bsdf.inputs["Roughness"].default_value = roughness
    if "Coat Weight" in bsdf.inputs and coat > 0:
        bsdf.inputs["Coat Weight"].default_value = coat
    if png_path and os.path.exists(png_path):
        img = bpy.data.images.load(png_path, check_existing=True)
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = img
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
        if alpha:
            nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
    return mat


def import_obj(obj_path, name):
    before = set(bpy.data.objects)
    bpy.ops.wm.obj_import(filepath=obj_path)
    created = [o for o in bpy.data.objects if o not in before and o.type == "MESH"]
    if not created:
        raise RuntimeError("OBJ import produced no mesh: " + obj_path)
    ob = created[0]
    ob.name = name
    # OBJ importer applies Y-up -> Z-up axis rotation; clear it because mhclo
    # coordinates we assign below are already in Blender Z-up world space.
    ob.matrix_world = Matrix.Identity(4)
    for extra in created[1:]:
        bpy.data.objects.remove(extra, do_unlink=True)
    return ob


def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def render(scene, cam, path, w, h, samples):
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
    os.makedirs(ev, exist_ok=True)
    if os.path.exists(out_blend):
        raise RuntimeError("Refusing to overwrite: " + out_blend)

    human = bpy.data.objects.get("CHR_SAMPLE_BaseMesh")
    base_coords = [v.co.copy() for v in human.data.vertices]
    scene = bpy.context.scene

    assets = [
        ("eyes/high-poly/high-poly.mhclo", "eyes/high-poly/high-poly.obj",
         "eyes/materials/brown_eye.png", "CHR_FACE_OfficialEyes", True, 0.05, 0.6),
        ("eyebrows/eyebrow001/eyebrow001.mhclo", "eyebrows/eyebrow001/eyebrow001.obj",
         "eyebrows/eyebrow001/eyebrow001.png", "CHR_FACE_OfficialEyebrows", True, 0.65, 0.0),
        ("eyelashes/eyelashes01/eyelashes01.mhclo", "eyelashes/eyelashes01/eyelashes01.obj",
         "eyelashes/eyelashes01/eyelashes01.png", "CHR_FACE_OfficialEyelashes", True, 0.55, 0.0),
    ]
    log = []
    for mhclo_rel, obj_rel, png_rel, name, alpha, rough, coat in assets:
        mhclo, data = parse_mhclo(os.path.join(EX, mhclo_rel))
        ob = import_obj(os.path.join(EX, obj_rel), name)
        if len(ob.data.vertices) != len(data):
            raise RuntimeError("Vertex mismatch %s: obj=%d mhclo=%d" % (name, len(ob.data.vertices), len(data)))
        for i, (v1, v2, v3, w1, w2, w3, dx, dy, dz) in enumerate(data):
            p = base_coords[v1] * w1 + base_coords[v2] * w2 + base_coords[v3] * w3
            ob.data.vertices[i].co = p + Vector((dx, dy, dz))
        ob.data.update()
        mat = make_textured_material("MAT_" + name, os.path.join(EX, png_rel), alpha, rough, coat)
        ob.data.materials.clear()
        ob.data.materials.append(mat)
        zs = [v.co.z for v in ob.data.vertices]
        ys = [v.co.y for v in ob.data.vertices]
        xs = [v.co.x for v in ob.data.vertices]
        log.append({"name": name, "basemesh": mhclo, "verts": len(ob.data.vertices),
                    "faces": len(ob.data.polygons), "uv_layers": [u.name for u in ob.data.uv_layers],
                    "bbox": {"x": [round(min(xs), 4), round(max(xs), 4)],
                             "y": [round(min(ys), 4), round(max(ys), 4)],
                             "z": [round(min(zs), 4), round(max(zs), 4)]},
                    "texture": png_rel})
        print("ATTACHED", name, len(ob.data.vertices), log[-1]["bbox"], flush=True)

    # Remove previous placeholder eyeballs
    for n in ("CHR_SAMPLE_Eye_R", "CHR_SAMPLE_Eye_L"):
        ob = bpy.data.objects.get(n)
        if ob:
            bpy.data.objects.remove(ob, do_unlink=True)

    # Neutral lighting for structure check
    for ob in bpy.data.objects:
        if ob.type == "LIGHT":
            ob.hide_render = True
    c_lights = bpy.data.collections.get("SAMPLE_STUDIO") or scene.collection
    ld = bpy.data.lights.new("LGT_EyeCheck", "AREA")
    ld.energy = 180; ld.shape = "DISK"; ld.size = 1.4; ld.color = (1.0, 0.98, 0.95)
    lo = bpy.data.objects.new("LGT_EyeCheck", ld)
    c_lights.objects.link(lo); lo.location = Vector((0.6, -1.2, 1.9))
    aim(lo, (0, -0.05, 1.5))
    scene.render.engine = "CYCLES"; scene.cycles.device = "CPU"; scene.cycles.samples = 24
    scene.cycles.use_denoising = True
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.view_settings.view_transform = "AgX"

    zmax = max(v.co.z for v in human.data.vertices)
    head_z = zmax - 0.115
    eye_z = head_z + 0.01
    c_cams = bpy.data.collections.get("SAMPLE_CAMERAS") or scene.collection

    def cam(name, loc, tgt, lens):
        cd = bpy.data.cameras.new(name); cd.lens = lens
        ob = bpy.data.objects.new(name, cd); c_cams.objects.link(ob)
        ob.location = Vector(loc); aim(ob, tgt)
        return ob

    c_eyes = cam("CAM_Check_Eyes", (0, -0.48, eye_z + 0.005), (0, -0.11, eye_z), 85)
    c_face = cam("CAM_Check_Face45", (0.65, -0.65, head_z + 0.02), (0, -0.03, head_z - 0.02), 70)
    c_front = cam("CAM_Check_FaceFront", (0, -0.92, head_z), (0, -0.03, head_z - 0.02), 70)
    evidence = {
        "eyes_both": render(scene, c_eyes, os.path.join(ev, "mhclo_eyes_both.png"), 540, 540, 24),
        "face_45": render(scene, c_face, os.path.join(ev, "mhclo_face_45.png"), 540, 540, 24),
        "face_front": render(scene, c_front, os.path.join(ev, "mhclo_face_front.png"), 540, 540, 24),
    }

    for ob in bpy.data.objects:
        if ob.type == "LIGHT":
            ob.hide_render = False
    scene.camera = c_face
    bpy.ops.wm.save_as_mainfile(filepath=out_blend)
    with open(os.path.join(ev, "mhclo_attach_report.json"), "w", encoding="utf-8") as f:
        json.dump({"blend": out_blend, "source": EX, "assets": log, "evidence": evidence}, f, ensure_ascii=False, indent=2)
    print("ATTACH_BLEND=" + out_blend, flush=True)


if __name__ == "__main__":
    main()
