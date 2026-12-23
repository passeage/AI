"""Generate simple rig pose-test actions on an existing armature.

This is a diagnostic starter, not an auto-rigger. Bone names vary by rig; provide
--bones as JSON mapping, e.g. '{"upper_arm.L":"upper_arm.L","forearm.L":"forearm.L"}'.
If no matching bones are supplied, the script reports the armature bones and exits
without changing the scene.
"""
import argparse
import json
import math
import sys
import bpy


def parse_args():
    argv = sys.argv
    extra = argv[argv.index("--") + 1:] if "--" in argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--armature", default="")
    p.add_argument("--bones", default="{}")
    p.add_argument("--start", type=int, default=1)
    return p.parse_args(extra)


def main():
    opt = parse_args()
    arm = bpy.data.objects.get(opt.armature) if opt.armature else next((o for o in bpy.data.objects if o.type == "ARMATURE"), None)
    if not arm or arm.type != "ARMATURE":
        raise RuntimeError("No armature found. Supply --armature ARMATURE_OBJECT_NAME.")
    mapping = json.loads(opt.bones)
    if not mapping:
        print("AVAILABLE_BONES=" + json.dumps([b.name for b in arm.data.bones], ensure_ascii=False))
        print("No pose changes made. Supply --bones JSON to map rig-specific bone names.")
        return
    missing = [v for v in mapping.values() if v not in arm.pose.bones]
    if missing:
        raise RuntimeError("Mapped bones not found: " + ", ".join(missing))

    scene = bpy.context.scene
    scene.frame_start = opt.start
    scene.frame_end = opt.start + 24
    poses = [
        ("neutral", 0, {}),
        ("arm_raise", 8, {"upper_arm.L": math.radians(-55), "upper_arm.R": math.radians(55)}),
        ("elbow_bend", 16, {"forearm.L": math.radians(-65), "forearm.R": math.radians(65)}),
        ("return", 24, {})
    ]
    action_name = "ACT_Rig_Pose_Diagnostic"
    if arm.animation_data is None:
        arm.animation_data_create()
    action = bpy.data.actions.new(action_name)
    arm.animation_data.action = action
    for label, offset, rotations in poses:
        scene.frame_set(opt.start + offset)
        for semantic, angle in rotations.items():
            bone_name = mapping.get(semantic)
            if not bone_name:
                continue
            pb = arm.pose.bones[bone_name]
            pb.rotation_mode = "XYZ"
            pb.rotation_euler.x = angle
            pb.keyframe_insert(data_path="rotation_euler", frame=scene.frame_current, group=bone_name)
        print(f"POSE_KEYED={label}:{scene.frame_current}")
    print(f"POSE_TEST_ACTION={action_name}")


if __name__ == "__main__":
    main()
