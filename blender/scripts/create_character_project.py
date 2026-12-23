"""Create a clean, editable Blender character project scaffold.

Run:
  blender.exe --background --factory-startup --python create_character_project.py -- --name CHR_001 --output "D:/AI_Studio/characters/CHR_001"

This creates project collections, cameras/lights, a scale reference and a starter .blend.
It intentionally does NOT claim to generate a finished human character.
"""
import argparse
import json
import os
import shutil
import sys
from datetime import datetime, timezone

import bpy
from mathutils import Vector

PROJECT_DIR_CREATED = False


def args_after_separator():
    argv = sys.argv
    return argv[argv.index("--") + 1:] if "--" in argv else []


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", default="CHR_001")
    parser.add_argument("--output", required=True)
    return parser.parse_args(args_after_separator())


def ensure_collection(name, parent=None):
    coll = bpy.data.collections.get(name)
    if coll is None:
        coll = bpy.data.collections.new(name)
    target = parent or bpy.context.scene.collection
    if coll.name not in target.children:
        target.children.link(coll)
    return coll


def move_to_collection(obj, coll):
    for old in list(obj.users_collection):
        old.objects.unlink(obj)
    coll.objects.link(obj)


def make_material(name, color, roughness=0.6, metallic=0.0):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*color, 1.0)
        bsdf.inputs["Roughness"].default_value = roughness
        bsdf.inputs["Metallic"].default_value = metallic
    return mat


def create_text(name, body, location, size, material, coll):
    curve = bpy.data.curves.new(name, "FONT")
    curve.body = body
    curve.size = size
    obj = bpy.data.objects.new(name, curve)
    coll.objects.link(obj)
    obj.location = location
    obj.data.materials.append(material)
    return obj


def _main_impl():
    global PROJECT_DIR_CREATED
    opt = parse_args()
    project = os.path.abspath(opt.output)
    os.makedirs(project, exist_ok=False)
    PROJECT_DIR_CREATED = True
    for folder in ("project", "source/scripts", "source/references", "textures/source",
                   "textures/baked", "renders/clay", "renders/lookdev",
                   "renders/turntable", "renders/pose_tests", "reports"):
        os.makedirs(os.path.join(project, folder), exist_ok=True)

    # Start from an empty scene without changing the user's startup preferences.
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for coll in list(bpy.data.collections):
        if coll.name != "Collection" and coll.users == 0:
            bpy.data.collections.remove(coll)

    root = ensure_collection(f"{opt.name}_ROOT")
    body = ensure_collection(f"{opt.name}_BODY", root)
    face = ensure_collection(f"{opt.name}_FACE", root)
    clothing = ensure_collection(f"{opt.name}_CLOTHING", root)
    hair = ensure_collection(f"{opt.name}_HAIR", root)
    accessories = ensure_collection(f"{opt.name}_ACCESSORIES", root)
    rig = ensure_collection(f"{opt.name}_RIG", root)
    studio = ensure_collection(f"{opt.name}_STUDIO", root)
    refs = ensure_collection(f"{opt.name}_REFERENCE", root)

    ground_mat = make_material("MAT_Studio_Ground", (0.12, 0.13, 0.15), 0.8)
    guide_mat = make_material("MAT_Reference_Guide", (0.28, 0.55, 0.85), 0.65)
    bpy.ops.mesh.primitive_plane_add(size=10, location=(0, 0, 0))
    ground = bpy.context.object
    ground.name = "ENV_Studio_Ground"
    ground.data.materials.append(ground_mat)
    move_to_collection(ground, studio)

    # One-meter ruler and neutral human-height guide (guide only, not a character mesh).
    bpy.ops.mesh.primitive_cube_add(size=1, location=(1.8, 0, 0.5))
    ruler = bpy.context.object
    ruler.name = "REF_1M_Scale_Block"
    ruler.dimensions = (0.08, 0.08, 1.0)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    ruler.data.materials.append(guide_mat)
    move_to_collection(ruler, refs)

    bpy.ops.mesh.primitive_cube_add(size=1, location=(2.4, 0, 0.9))
    guide = bpy.context.object
    guide.name = "REF_1M80_Height_Guide"
    guide.dimensions = (0.12, 0.12, 1.8)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    guide.data.materials.append(guide_mat)
    move_to_collection(guide, refs)
    create_text("TXT_Height_Guide", "1.80 m reference only", (2.0, -0.2, 1.95), 0.12, guide_mat, refs)

    # Camera and three-point studio lighting.
    bpy.ops.object.camera_add(location=(4.8, -7.5, 2.5))
    camera = bpy.context.object
    camera.name = "CAM_Character_ThreeQuarter"
    direction = Vector((0, 0, 0.95)) - camera.location
    camera.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    camera.data.lens = 55
    move_to_collection(camera, studio)
    bpy.context.scene.camera = camera

    lights = [
        ("LGT_Key", (1.5, -3.5, 4.0), 1100, 4.0),
        ("LGT_Fill", (-3.0, -2.0, 2.5), 500, 3.0),
        ("LGT_Rim", (0.0, 3.0, 3.5), 1300, 3.0),
    ]
    for name, loc, power, size in lights:
        bpy.ops.object.light_add(type="AREA", location=loc)
        light = bpy.context.object
        light.name = name
        light.data.energy = power
        light.data.shape = "DISK"
        light.data.size = size
        light.rotation_euler = (Vector((0, 0, 1.0)) - light.location).to_track_quat("-Z", "Y").to_euler()
        move_to_collection(light, studio)

    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 16
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = os.path.join(project, "renders", "clay", "scaffold.png")
    scene.render.film_transparent = False
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.filepath = os.path.abspath(scene.render.filepath)
    scene.view_settings.view_transform = "AgX"

    spec = {
        "character_id": opt.name,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "blender_version": bpy.app.version_string,
        "units": "meters",
        "target_quality": "photorealistic",
        "status": "scaffold_only_no_character_mesh",
        "identity_anchors": [],
        "wardrobe_layers": [],
        "hair_strategy": "",
        "required_expressions": ["neutral"],
        "required_actions": [],
        "reference_sources": [],
        "license_notes": []
    }
    with open(os.path.join(project, "reports", "character_spec.json"), "w", encoding="utf-8") as f:
        json.dump(spec, f, ensure_ascii=False, indent=2)

    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(project, "project", f"{opt.name}_master.blend"))
    print(f"CHARACTER_PROJECT_CREATED={project}")


def main():
    opt = parse_args()
    project = os.path.abspath(opt.output)
    global PROJECT_DIR_CREATED
    PROJECT_DIR_CREATED = False
    try:
        _main_impl()
    except Exception:
        # Roll back only a directory created by this invocation; never touch pre-existing data.
        if PROJECT_DIR_CREATED and os.path.isdir(project):
            shutil.rmtree(project, ignore_errors=True)
        raise


if __name__ == "__main__":
    main()
