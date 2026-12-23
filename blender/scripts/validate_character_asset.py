"""Machine-check a saved Blender character project and write JSON/Markdown reports.

Run:
  blender.exe --background file.blend --python validate_character_asset.py -- --output "D:/project/reports"
Exit code: 0 = no blockers/major failures; 2 = one or more blockers/major failures.
Visual anatomy, topology flow and artistic quality still require human review.
"""
import argparse
import json
import os
import sys
from datetime import datetime, timezone

import bpy


def parse_args():
    argv = sys.argv
    extra = argv[argv.index("--") + 1:] if "--" in argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="//reports")
    parser.add_argument("--character-prefix", default="CHR_")
    parser.add_argument("--require-rig", action="store_true")
    return parser.parse_args(extra)


def check(name, passed, detail, severity="MAJOR"):
    return {"name": name, "passed": bool(passed), "detail": str(detail), "severity": severity}


def main():
    opt = parse_args()
    output = bpy.path.abspath(opt.output)
    os.makedirs(output, exist_ok=True)
    results = []
    character_collection_suffixes = ("_BODY", "_FACE", "_CLOTHING", "_HAIR", "_ACCESSORIES", "_PROPS")
    meshes = [o for o in bpy.data.objects if o.type == "MESH" and (
        o.name.startswith(opt.character_prefix) or any(
            c.name.startswith(opt.character_prefix) and c.name[len(opt.character_prefix):].split("_")[0] in {s[1:] for s in character_collection_suffixes}
            for c in o.users_collection
        )
    )]
    armatures = [o for o in bpy.data.objects if o.type == "ARMATURE"]
    results.append(check("character_mesh_exists", len(meshes) > 0, f"{len(meshes)} character mesh object(s)", "BLOCKER"))
    results.append(check("scene_camera_exists", bpy.context.scene.camera is not None, "Scene camera assigned" if bpy.context.scene.camera else "No active camera", "MAJOR"))
    results.append(check("render_engine_configured", bpy.context.scene.render.engine in {"CYCLES", "BLENDER_EEVEE_NEXT"}, bpy.context.scene.render.engine, "MAJOR"))
    results.append(check("render_resolution_configured", bpy.context.scene.render.resolution_x > 0 and bpy.context.scene.render.resolution_y > 0, f'{bpy.context.scene.render.resolution_x}x{bpy.context.scene.render.resolution_y}', "MAJOR"))
    results.append(check("armature_exists", len(armatures) > 0, f"{len(armatures)} armature(s)", "MAJOR" if opt.require_rig else "NOTE"))

    mesh_count = 0
    nonmanifold = 0
    boundary_edges = 0
    wire_edges = 0
    loose_vertices = 0
    degenerate_faces = 0
    uv_missing = []
    material_missing = []
    deformation_missing = []
    for obj in meshes:
        mesh_count += 1
        mesh = obj.data
        if not mesh.uv_layers:
            uv_missing.append(obj.name)
        if len(obj.material_slots) == 0:
            material_missing.append(obj.name)
        if obj.type == "MESH":
            bm = None
            try:
                import bmesh
                bm = bmesh.new()
                bm.from_mesh(mesh)
                nonmanifold += sum(1 for e in bm.edges if len(e.link_faces) > 2)
                boundary_edges += sum(1 for e in bm.edges if len(e.link_faces) == 1)
                wire_edges += sum(1 for e in bm.edges if len(e.link_faces) == 0)
                loose_vertices += sum(1 for v in bm.verts if not v.link_edges)
                degenerate_faces += sum(1 for f in bm.faces if f.calc_area() <= 1e-12)
            finally:
                if bm:
                    bm.free()
        has_armature_mod = any(m.type == "ARMATURE" for m in obj.modifiers)
        if opt.require_rig and not has_armature_mod:
            deformation_missing.append(obj.name)

    results.append(check("nonmanifold_edges", nonmanifold == 0, f"{nonmanifold} edges shared by more than two faces", "MAJOR"))
    results.append(check("boundary_edges", True, f"{boundary_edges} boundary edge(s); review clothing shells/cards as appropriate", "NOTE"))
    results.append(check("wire_edges", wire_edges == 0, f"{wire_edges} edge(s) with no linked faces", "MAJOR"))
    results.append(check("loose_vertices", loose_vertices == 0, f"{loose_vertices} loose vertex/vertices", "MAJOR"))
    results.append(check("degenerate_faces", degenerate_faces == 0, f"{degenerate_faces} zero-area face(s)", "MAJOR"))
    results.append(check("uv_layers", not uv_missing, f"Missing on: {uv_missing[:30]}", "MAJOR"))
    results.append(check("material_slots", not material_missing, f"Missing on: {material_missing[:30]}", "MINOR"))
    if opt.require_rig:
        results.append(check("armature_modifiers", not deformation_missing, f"Missing on: {deformation_missing[:30]}", "MAJOR"))

    missing_images = []
    for image in bpy.data.images:
        if image.source == "FILE" and image.filepath and not image.packed_file:
            path = bpy.path.abspath(image.filepath)
            if not os.path.exists(path):
                missing_images.append({"image": image.name, "path": path})
    results.append(check("external_images", not missing_images, f"{len(missing_images)} missing external image(s)", "BLOCKER"))

    counts = {"objects": len(bpy.data.objects), "character_meshes": mesh_count, "armatures": len(armatures),
              "materials": len(bpy.data.materials), "images": len(bpy.data.images)}
    failed = [r for r in results if not r["passed"]]
    blockers = [r for r in failed if r["severity"] == "BLOCKER"]
    majors = [r for r in failed if r["severity"] == "MAJOR"]
    report = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "blend_file": bpy.data.filepath,
        "blender_version": bpy.app.version_string,
        "counts": counts,
        "summary": {"passed": len(results)-len(failed), "failed": len(failed), "blockers": len(blockers), "major_failures": len(majors)},
        "checks": results,
        "visual_review_required": ["anatomy_and_silhouette", "face_identity", "topology_flow", "material_plausibility", "deformation_quality", "hair_and_clothing_intersections"]
    }
    json_path = os.path.join(output, "validation_report.json")
    md_path = os.path.join(output, "validation_report.md")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    lines = ["# Character Validation Report", "", f"- Blend: {bpy.data.filepath}", f"- Blender: {bpy.app.version_string}",
             f"- Counts: {counts}", f"- Summary: {report['summary']}", "", "## Checks"]
    lines += [f"- [{'x' if r['passed'] else ' '}] **{r['name']}** ({r['severity']}): {r['detail']}" for r in results]
    lines += ["", "## Visual review required"] + [f"- {x}" for x in report["visual_review_required"]]
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"VALIDATION_JSON={json_path}")
    print(f"VALIDATION_MD={md_path}")
    print(f"VALIDATION_SUMMARY={json.dumps(report['summary'])}")
    if blockers or majors:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
