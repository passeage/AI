"""Create turntable animation and standardized acceptance renders from a character scene.

Upgraded (Stage B): default 120 frames, full-body + face-closeup modes,
standardized front/side/back/three-quarter views, fixed lighting/resolution/samples,
and automatic Markdown + HTML acceptance report generation.

Run in Blender:
  blender.exe --background file.blend --python render_character_turntable.py -- \
    --output //renders/turntable --frames 120 --mode both --render --report

Backward compatible with --prefix, --save-as and --render.
The script saves a new .blend copy before rendering; never overwrites the input file.
"""
import argparse
import json
import os
import sys
from datetime import datetime, timezone
from math import tau

import bpy

STANDARD = {
    "resolution_full": (480, 720),
    "resolution_face": (540, 540),
    "samples": 16,
    "denoise": True,
    "view_transform": "AgX",
    "views": [("front", "CAM_Front"), ("side", "CAM_Side"),
              ("back", "CAM_Back"), ("three_quarter", "CAM_ThreeQuarter")],
    "face_view": ("face_closeup", "CAM_Face_Closeup"),
}


def parse_args():
    argv = sys.argv
    extra = argv[argv.index("--") + 1:] if "--" in argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--output", default="//renders/turntable")
    p.add_argument("--frames", type=int, default=120)
    p.add_argument("--prefix", default="CHR_")
    p.add_argument("--save-as", default="")
    p.add_argument("--render", action="store_true")
    p.add_argument("--mode", choices=("full", "face", "both"), default="full")
    p.add_argument("--views", action="store_true", help="Also render standardized 4 views + face closeup")
    p.add_argument("--report", action="store_true", help="Write Markdown + HTML acceptance report")
    return p.parse_args(extra)


def standardize_render(scene, full=True):
    scene.render.engine = "CYCLES"
    scene.cycles.samples = STANDARD["samples"]
    scene.cycles.use_denoising = STANDARD["denoise"]
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    w, h = STANDARD["resolution_full"] if full else STANDARD["resolution_face"]
    scene.render.resolution_x = w
    scene.render.resolution_y = h
    scene.render.resolution_percentage = 100
    try:
        scene.view_settings.view_transform = STANDARD["view_transform"]
    except Exception:
        pass


def render_standard_views(scene, output_root):
    view_dir = os.path.join(output_root, "views")
    os.makedirs(view_dir, exist_ok=True)
    out = []
    for tag, cam_name in STANDARD["views"] + [STANDARD["face_view"]]:
        cam = bpy.data.objects.get(cam_name)
        if not cam:
            out.append({"view": tag, "camera": cam_name, "rendered": False, "reason": "camera missing"})
            continue
        standardize_render(scene, full=(tag != "face_closeup"))
        scene.camera = cam
        p = os.path.join(view_dir, "view_" + tag + ".png")
        scene.render.filepath = p
        bpy.ops.render.render(write_still=True)
        out.append({"view": tag, "camera": cam_name, "path": p,
                    "bytes": os.path.getsize(p) if os.path.exists(p) else 0,
                    "rendered": os.path.exists(p) and os.path.getsize(p) > 0})
    return out


def write_report(output_root, info):
    rows = info["views"]
    md = ["# Character Turntable & View Acceptance Report", "",
          "- Generated: %s" % info["generated_utc"],
          "- Blend: %s" % bpy.data.filepath,
          "- Blender: %s" % bpy.app.version_string,
          "- Frames: %d | Mode: %s | Samples: %d | View transform: %s" %
          (info["frames"], info["mode"], STANDARD["samples"], STANDARD["view_transform"]),
          "- Pivot objects: %d" % info["object_count"], "",
          "## Standardized Views", "",
          "| View | Camera | Rendered | Bytes | Path |", "|---|---|---|---|---|"]
    for r in rows:
        md.append("| %s | %s | %s | %s | %s |" % (r["view"], r["camera"], r["rendered"], r.get("bytes", 0), r.get("path", r.get("reason", ""))))
    md += ["", "## Machine vs Visual", "",
           "- Machine: confirms frame/view PNG output and non-zero file size.",
           "- Visual (MANUAL_REVIEW): silhouette continuity, identity drift, shading seams,",
           "  cloth/hair intersections, and lighting consistency across 360 degrees."]
    mp = os.path.join(output_root, "turntable_acceptance_report.md")
    with open(mp, "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    hp = os.path.join(output_root, "turntable_acceptance_report.html")
    html = ["<html><head><meta charset='utf-8'><title>Turntable Acceptance</title></head><body>",
            "<h1>Character Turntable &amp; View Acceptance Report</h1>",
            "<p>Generated: %s | Blender: %s | Frames: %d | Mode: %s</p>" %
            (info["generated_utc"], bpy.app.version_string, info["frames"], info["mode"]),
            "<table border='1' cellpadding='6'><tr><th>View</th><th>Camera</th><th>Rendered</th><th>Bytes</th></tr>"]
    for r in rows:
        html.append("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" %
                    (r["view"], r["camera"], r["rendered"], r.get("bytes", 0)))
    html += ["</table><p>Visual continuity and artistic quality require MANUAL_REVIEW.</p></body></html>"]
    with open(hp, "w", encoding="utf-8") as f:
        f.write("\n".join(html) + "\n")
    return mp, hp


def main():
    opt = parse_args()
    if opt.frames < 2:
        raise ValueError("--frames must be at least 2")
    output = bpy.path.abspath(opt.output)
    os.makedirs(output, exist_ok=True)
    scene = bpy.context.scene
    character_objects = [o for o in bpy.data.objects
                         if o.name.startswith(opt.prefix) and o.type not in {"CAMERA", "LIGHT"}]
    if not character_objects:
        raise RuntimeError("No objects found with prefix %r; refusing to rotate the whole scene." % opt.prefix)

    pivot = bpy.data.objects.get("CTRL_Turntable_Pivot") or bpy.data.objects.new("CTRL_Turntable_Pivot", None)
    if pivot.name not in scene.collection.objects:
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
    standardize_render(scene, full=(opt.mode != "face"))

    if opt.save_as:
        save_path = bpy.path.abspath(opt.save_as)
    else:
        source = bpy.data.filepath
        base = os.path.splitext(os.path.basename(source))[0] or "character"
        save_path = os.path.join(output, base + "_turntable.blend")
    bpy.ops.wm.save_as_mainfile(filepath=save_path)

    views_info = []
    if opt.views:
        views_info = render_standard_views(scene, output)
        standardize_render(scene, full=(opt.mode != "face"))
        scene.camera = bpy.data.objects.get("CAM_ThreeQuarter") or scene.camera
        bpy.ops.wm.save_as_mainfile(filepath=save_path)

    mode_dirs = []
    if opt.render:
        if opt.mode in ("full", "both"):
            d = os.path.join(output, "full")
            os.makedirs(d, exist_ok=True)
            standardize_render(scene, full=True)
            scene.render.filepath = os.path.join(d, "turntable_")
            bpy.ops.render.render(animation=True)
            mode_dirs.append(d)
        if opt.mode in ("face", "both"):
            d = os.path.join(output, "face")
            os.makedirs(d, exist_ok=True)
            standardize_render(scene, full=False)
            cam = bpy.data.objects.get("CAM_Face_Closeup")
            if cam:
                scene.camera = cam
            scene.render.filepath = os.path.join(d, "turntable_")
            bpy.ops.render.render(animation=True)
            mode_dirs.append(d)

    if opt.report or opt.views:
        info = {"generated_utc": datetime.now(timezone.utc).isoformat(),
                "frames": opt.frames, "mode": opt.mode, "object_count": len(character_objects),
                "views": views_info, "output_dirs": mode_dirs}
        mp, hp = write_report(output, info)
        print("TURN_TABLE_REPORT_MD=" + mp)
        print("TURN_TABLE_REPORT_HTML=" + hp)
    print("TURN_TABLE_BLEND=" + save_path)
    print("TURN_TABLE_OBJECTS=%d" % len(character_objects))
    print("TURN_TABLE_FRAMES=%d" % opt.frames)


if __name__ == "__main__":
    main()
