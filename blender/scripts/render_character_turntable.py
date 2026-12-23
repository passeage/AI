"""Create a turntable animation from the current character scene.

Run in Blender:
  blender.exe --background file.blend --python render_character_turntable.py -- --output //renders/turntable --frames 120

The script rotates a generated empty parent around the scene origin and parents selected
character objects to it. It saves a new .blend copy before rendering; never overwrite the
input file unless an explicit output .blend is provided.
"""
import argparse
import os
import sys
import bpy
from math import tau


def parse_args():
    argv = sys.argv
    extra = argv[argv.index("--") + 1:] if "--" in argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--output", default="//renders/turntable")
    p.add_argument("--frames", type=int, default=120)
    p.add_argument("--prefix", default="CHR_")
    p.add_argument("--save-as", default="")
    p.add_argument("--render", action="store_true")
    return p.parse_args(extra)


def main():
    opt = parse_args()
    if opt.frames < 2:
        raise ValueError("--frames must be at least 2")
    output = bpy.path.abspath(opt.output)
    os.makedirs(output, exist_ok=True)
    scene = bpy.context.scene
    character_objects = [o for o in bpy.data.objects if o.name.startswith(opt.prefix) and o.type not in {"CAMERA", "LIGHT"}]
    if not character_objects:
        raise RuntimeError(f"No objects found with prefix {opt.prefix!r}; refusing to rotate the whole scene.")

    pivot = bpy.data.objects.new("CTRL_Turntable_Pivot", None)
    scene.collection.objects.link(pivot)
    pivot.empty_display_type = "CIRCLE"
    pivot.location = (0, 0, 0)
    for obj in character_objects:
        world = obj.matrix_world.copy()
        obj.parent = pivot
        obj.matrix_world = world

    pivot.rotation_euler.z = 0
    pivot.keyframe_insert(data_path="rotation_euler", frame=1, index=2)
    pivot.rotation_euler.z = tau
    pivot.keyframe_insert(data_path="rotation_euler", frame=opt.frames, index=2)
    scene.frame_start = 1
    scene.frame_end = opt.frames
    scene.render.image_settings.file_format = "PNG"
    scene.render.resolution_percentage = min(scene.render.resolution_percentage, 100)
    scene.render.filepath = os.path.join(output, "turntable_")
    if opt.save_as:
        save_path = bpy.path.abspath(opt.save_as)
    else:
        source = bpy.data.filepath
        base = os.path.splitext(os.path.basename(source))[0] or "character"
        save_path = os.path.join(output, base + "_turntable.blend")
    bpy.ops.wm.save_as_mainfile(filepath=save_path)
    if opt.render:
        bpy.ops.render.render(animation=True)
    print(f"TURN_TABLE_BLEND={save_path}")
    print(f"TURN_TABLE_OUTPUT={scene.render.filepath}")
    print(f"TURN_TABLE_OBJECTS={len(character_objects)}")


if __name__ == "__main__":
    main()
