"""Unified 8-pose diagnostic suite for character deformation review.

Provides pose definitions used by validate_character_quality.py and optionally
generates a diagnostic Action on an existing armature.

Pose angles are initial diagnostic values for a Blender 5.0 humanoid deform rig;
anatomical correctness and visual quality ALWAYS require human review.
"""
import math
import bpy

# Semantic pose definitions: bone -> (rx, ry, rz) in radians, plus pelvis delta location
POSE_SUITE = {
    "T_Pose": {
        "upper_arm.L": (0.0, 0.0, -0.55),
        "upper_arm.R": (0.0, 0.0, 0.55),
        "forearm.L": (0.0, 0.0, 0.0),
        "forearm.R": (0.0, 0.0, 0.0),
    },
    "A_Pose": {},
    "Arms_Up": {
        "upper_arm.L": (-1.05, 0.0, -0.45),
        "upper_arm.R": (-1.05, 0.0, 0.45),
        "forearm.L": (-0.35, 0.0, 0.0),
        "forearm.R": (-0.35, 0.0, 0.0),
    },
    "Arms_Forward": {
        "upper_arm.L": (-1.25, 0.0, 0.0),
        "upper_arm.R": (-1.25, 0.0, 0.0),
        "forearm.L": (-0.20, 0.0, 0.0),
        "forearm.R": (-0.20, 0.0, 0.0),
    },
    "Elbow_Bend": {
        "forearm.L": (-1.30, 0.0, 0.0),
        "forearm.R": (-1.30, 0.0, 0.0),
    },
    "Deep_Squat": {
        "pelvis_location": (0.0, 0.0, -0.32),
        "thigh.L": (-1.05, 0.0, 0.0),
        "thigh.R": (-1.05, 0.0, 0.0),
        "shin.L": (1.75, 0.0, 0.0),
        "shin.R": (1.75, 0.0, 0.0),
    },
    "Single_Leg_Lift": {
        "thigh.L": (-0.90, 0.0, 0.0),
        "shin.L": (1.10, 0.0, 0.0),
    },
    "Torso_Twist": {
        "spine": (0.0, 0.0, 0.42),
        "chest": (0.0, 0.0, 0.35),
        "head": (0.0, 0.0, -0.28),
    },
}

REGIONS = {
    "shoulder_axilla": ["CHR_Body_Arm_L", "CHR_Body_Arm_R", "CHR_Cloth_Sleeve_L", "CHR_Cloth_Sleeve_R", "CHR_Cloth_Vest"],
    "elbow": ["CHR_Body_Arm_L", "CHR_Body_Arm_R", "CHR_Cloth_Sleeve_L", "CHR_Cloth_Sleeve_R"],
    "wrist": ["CHR_Body_Palm_L", "CHR_Body_Palm_R", "CHR_Cloth_Sleeve_L", "CHR_Cloth_Sleeve_R"],
    "hip": ["CHR_Body_Leg_L", "CHR_Body_Leg_R", "CHR_Cloth_Trouser_L", "CHR_Cloth_Trouser_R"],
    "knee": ["CHR_Body_Leg_L", "CHR_Body_Leg_R", "CHR_Cloth_Trouser_L", "CHR_Cloth_Trouser_R"],
}


def apply_pose(armature, pose_name):
    """Apply one named pose to an armature in the current scene (in-memory only)."""
    if pose_name not in POSE_SUITE:
        raise ValueError("Unknown pose: " + pose_name)
    spec = POSE_SUITE[pose_name]
    for pb in armature.pose.bones:
        pb.rotation_mode = "XYZ"
        pb.rotation_euler = (0.0, 0.0, 0.0)
        pb.location = (0.0, 0.0, 0.0)
    for bone_name, value in spec.items():
        if bone_name == "pelvis_location":
            if "pelvis" in armature.pose.bones:
                armature.pose.bones["pelvis"].location = value
            continue
        pb = armature.pose.bones.get(bone_name)
        if pb is not None:
            pb.rotation_euler = value
    bpy.context.view_layer.update()


def create_pose_action(armature, start_frame=1, step=10):
    """Key all 8 poses into a diagnostic Action (frame step apart)."""
    scene = bpy.context.scene
    if armature.animation_data is None:
        armature.animation_data_create()
    action = bpy.data.actions.new("ACT_Unified_Pose_Diagnostic")
    armature.animation_data.action = action
    frame_map = {}
    for i, name in enumerate(POSE_SUITE.keys()):
        f = start_frame + i * step
        apply_pose(armature, name)
        for pb in armature.pose.bones:
            pb.keyframe_insert(data_path="rotation_euler", frame=f, group=pb.name)
            if pb.name == "pelvis":
                pb.keyframe_insert(data_path="location", frame=f, group=pb.name)
        frame_map[name] = f
    scene.frame_start = start_frame
    scene.frame_end = start_frame + (len(POSE_SUITE) - 1) * step
    return action, frame_map
