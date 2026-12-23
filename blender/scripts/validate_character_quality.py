"""Extended character quality validation (UV, weights, rig, 8 extreme poses).

Builds on validate_character_asset.py without replacing it.
Machine checks NEVER substitute for artistic approval; visual items are emitted
with severity MANUAL_REVIEW and are not silently upgraded to PASS.

Run:
  blender.exe --background file.blend --python validate_character_quality.py -- --output <dir>
Exit code: 0 = no BLOCKER/MAJOR; 2 = machine failures.
"""
import argparse
import json
import math
import os
import sys
from datetime import datetime, timezone
from collections import defaultdict

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    from pose_test_suite import POSE_SUITE, REGIONS, apply_pose
except ImportError:
    POSE_SUITE, REGIONS, apply_pose = {}, {}, None


def parse_args():
    argv = sys.argv
    extra = argv[argv.index("--") + 1:] if "--" in argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--output", default="//reports")
    p.add_argument("--character-prefix", default="CHR_")
    p.add_argument("--allow-stacked", default="", help="Comma-separated object names allowed to have stacked/mirrored UV")
    p.add_argument("--max-uv-tris", type=int, default=2500)
    p.add_argument("--skip-poses", action="store_true")
    return p.parse_args(extra)


def check(name, passed, detail, severity="MAJOR", category="structure"):
    return {"name": name, "passed": bool(passed), "detail": str(detail),
            "severity": severity, "category": category}


def tri_overlap_2d(t1, t2):
    """SAT test for two 2D triangles; ignores shared UV vertices/touching edges."""
    def project(tri, axis):
        vals = [p[0] * axis[0] + p[1] * axis[1] for p in tri]
        return min(vals), max(vals)
    for tri in (t1, t2):
        for i in range(3):
            a, b = tri[i], tri[(i + 1) % 3]
            edge = (b[0] - a[0], b[1] - a[1])
            if abs(edge[0]) + abs(edge[1]) < 1e-9:
                continue
            axis = (-edge[1], edge[0])
            p1, q1 = project(t1, axis)
            p2, q2 = project(t2, axis)
            if q1 <= p2 + 1e-6 or q2 <= p1 + 1e-6:
                return False
    return True


def uv_triangles(mesh, uv_layer):
    tris = []
    for poly in mesh.polygons:
        loops = list(poly.loop_indices)
        uv = [tuple(uv_layer.data[li].uv) for li in loops]
        for k in range(1, len(loops) - 1):
            tris.append((uv[0], uv[k], uv[k + 1]))
    return tris


def analyze_uv(obj, allow_stacked, max_tris):
    mesh = obj.data
    layers = list(mesh.uv_layers)
    out = {"object": obj.name, "layers": [], "capped": False}
    if not layers:
        return out
    for layer in layers:
        uv = layer.data
        if not uv:
            continue
        us = [d.uv[0] for d in uv]
        vs = [d.uv[1] for d in uv]
        oor = sum(1 for d in uv if d.uv[0] < -1e-4 or d.uv[0] > 1.0001 or d.uv[1] < -1e-4 or d.uv[1] > 1.0001)
        tris = uv_triangles(mesh, layer)
        capped = len(tris) > max_tris
        overlaps = 0
        identical = 0
        if not capped:
            cell = 0.025
            grid = defaultdict(list)
            for idx, t in enumerate(tris):
                xs = [p[0] for p in t]
                ys = [p[1] for p in t]
                for gx in range(int(min(xs) / cell), int(max(xs) / cell) + 1):
                    for gy in range(int(min(ys) / cell), int(max(ys) / cell) + 1):
                        grid[(gx, gy)].append(idx)
            seen = set()
            for bucket in grid.values():
                if len(bucket) > 80:
                    continue
                for a_i in range(len(bucket)):
                    for b_i in range(a_i + 1, len(bucket)):
                        i, j = bucket[a_i], bucket[b_i]
                        key = (i, j) if i < j else (j, i)
                        if key in seen:
                            continue
                        seen.add(key)
                        t1, t2 = tris[i], tris[j]
                        if t1 == t2 or set(t1) == set(t2):
                            identical += 1
                            continue
                        if set(t1) & set(t2):
                            continue  # shared UV vertices / adjacent seam
                        if tri_overlap_2d(t1, t2):
                            overlaps += 1
        is_mirror = obj.name.endswith((".L", ".R", "_L", "_R"))
        intentional = obj.name in allow_stacked or is_mirror
        out["layers"].append({
            "name": layer.name,
            "bounds_u": [round(min(us), 4), round(max(us), 4)],
            "bounds_v": [round(min(vs), 4), round(max(vs), 4)],
            "out_of_range_loops": oor,
            "uv_triangles": len(tris),
            "overlap_pairs": overlaps,
            "identical_stacked_pairs": identical,
            "intentional_mirror_or_allowlisted": intentional,
            "capped": capped,
            "verdict": ("MANUAL_REVIEW" if overlaps > 0 and intentional else
                        "FAIL" if overlaps > 0 else
                        "MANUAL_REVIEW" if capped else "PASS"),
        })
    return out


def analyze_weights(obj, armature):
    mesh = obj.data
    deform_names = {b.name for b in armature.data.bones if b.use_deform}
    groups = {g.index: g.name for g in obj.vertex_groups}
    unbound, non_norm, abnormal = [], [], []
    empty_groups = []
    used = defaultdict(float)
    max_v = len(mesh.vertices)
    for v in mesh.vertices:
        weights = [(groups.get(g.group, "?"), g.weight) for g in v.groups]
        total = sum(w for _, w in weights)
        if total <= 1e-6:
            if len(unbound) < 20:
                unbound.append(v.index)
        elif abs(total - 1.0) > 0.01:
            if len(non_norm) < 20:
                non_norm.append({"vertex": v.index, "sum": round(total, 4)})
        for name, w in weights:
            if w < -1e-6 or w > 1.0 + 1e-6:
                if len(abnormal) < 20:
                    abnormal.append({"vertex": v.index, "bone": name, "weight": round(w, 4)})
            used[name] += w
    for name in deform_names:
        if used.get(name, 0.0) <= 1e-6:
            empty_groups.append(name)
    return {
        "object": obj.name, "vertices": max_v,
        "unbound_vertices": unbound, "non_normalized_samples": non_norm,
        "abnormal_weight_samples": abnormal,
        "empty_deform_groups": empty_groups,
    }


def analyze_rig(armature):
    bones = armature.data.bones
    names = [b.name for b in bones]
    bad_names = [n for n in names if " " in n or n.startswith(("Bone", "Untitled"))]
    roots = [b.name for b in bones if b.parent is None]
    cycles = []
    for b in bones:
        seen = set()
        cur = b
        while cur is not None:
            if cur.name in seen:
                cycles.append(b.name)
                break
            seen.add(cur.name)
            cur = cur.parent
    non_deform = [b.name for b in bones if not b.use_deform]
    return {"bone_count": len(bones), "deform_bones": len(bones) - len(non_deform),
            "bad_names": bad_names, "root_bones": roots, "cycles": cycles,
            "non_deform_bones": non_deform}


def evaluated_bvh(obj, depsgraph):
    ev = obj.evaluated_get(depsgraph)
    mesh = ev.to_mesh()
    verts = [ev.matrix_world @ v.co for v in mesh.vertices]
    polys = [list(p.vertices) for p in mesh.polygons]
    bvh = BVHTree.FromPolygons(verts, polys, all_triangles=False)
    ev.to_mesh_clear()
    return bvh


def analyze_poses(armature, meshes):
    if not apply_pose:
        return {"skipped": "pose_test_suite unavailable"}
    depsgraph = bpy.context.evaluated_depsgraph_get()
    by_name = {o.name: o for o in meshes}
    pairs = [("CHR_Body_TorsoHead", "CHR_Cloth_Vest"),
             ("CHR_Body_TorsoHead", "CHR_Cloth_Tunic"),
             ("CHR_Body_Arm_L", "CHR_Cloth_Sleeve_L"),
             ("CHR_Body_Arm_R", "CHR_Cloth_Sleeve_R"),
             ("CHR_Body_Leg_L", "CHR_Cloth_Trouser_L"),
             ("CHR_Body_Leg_R", "CHR_Cloth_Trouser_R")]
    pairs = [(a, b) for a, b in pairs if a in by_name and b in by_name]
    out = {}
    for pose_name in POSE_SUITE:
        apply_pose(armature, pose_name)
        bpy.context.view_layer.update()
        joint = {}
        for bn in ("head", "hand.L", "hand.R", "foot.L", "foot.R"):
            pb = armature.pose.bones.get(bn)
            if pb:
                joint[bn] = [round(x, 3) for x in (armature.matrix_world @ pb.head)]
        overlaps = {}
        for a, b in pairs:
            try:
                bvh_a = evaluated_bvh(by_name[a], depsgraph)
                bvh_b = evaluated_bvh(by_name[b], depsgraph)
                overlaps[a + " vs " + b] = len(bvh_a.overlap(bvh_b))
            except Exception as exc:
                overlaps[a + " vs " + b] = "error:%s" % exc
        out[pose_name] = {"joint_heads_world": joint,
                          "body_clothing_bvh_overlap_pairs": overlaps,
                          "visual_review": "MANUAL_REVIEW"}
    apply_pose(armature, "A_Pose")
    return out


def main():
    opt = parse_args()
    output = bpy.path.abspath(opt.output)
    os.makedirs(output, exist_ok=True)
    allow = {x.strip() for x in opt.allow_stacked.split(",") if x.strip()}
    meshes = [o for o in bpy.data.objects if o.type == "MESH" and
              (o.name.startswith(opt.character_prefix) or
               any(c.name.startswith(opt.character_prefix) for c in o.users_collection))]
    armatures = [o for o in bpy.data.objects if o.type == "ARMATURE"]
    arm = armatures[0] if armatures else None
    results = []

    # UV checks
    uv_reports = [analyze_uv(o, allow, opt.max_uv_tris) for o in meshes]
    missing_uv = [r["object"] for r in uv_reports if not r["layers"]]
    oor_objs = [r["object"] for r in uv_reports if any(l["out_of_range_loops"] > 0 for l in r["layers"])]
    overlap_objs = [r["object"] for r in uv_reports if any(l["verdict"] == "FAIL" for l in r["layers"])]
    review_uv = [r["object"] for r in uv_reports if any(l["verdict"] == "MANUAL_REVIEW" for l in r["layers"])]
    results.append(check("uv_layers_present", not missing_uv, "Missing: %s" % missing_uv[:20], "MAJOR", "UV"))
    results.append(check("uv_bounds_0_1", not oor_objs, "Out-of-range: %s" % oor_objs[:20], "MAJOR", "UV"))
    results.append(check("uv_unexpected_overlap", not overlap_objs, "Unexpected overlaps: %s" % overlap_objs[:20], "MAJOR", "UV"))
    results.append(check("uv_intentional_stack_review", True,
                         "Mirrored/stacked/capped need manual review: %s" % review_uv[:20],
                         "MANUAL_REVIEW", "UV"))

    # Rig & weight checks
    rig_info = analyze_rig(arm) if arm else None
    if arm:
        results.append(check("bone_naming", not rig_info["bad_names"], "Bad names: %s" % rig_info["bad_names"], "MAJOR", "RIG"))
        results.append(check("bone_hierarchy_acyclic", not rig_info["cycles"], "Cycles: %s" % rig_info["cycles"], "BLOCKER", "RIG"))
        w_reports = [analyze_weights(o, arm) for o in meshes if any(m.type == "ARMATURE" for m in o.modifiers)]
        unbound = [r["object"] for r in w_reports if r["unbound_vertices"]]
        nonnorm = [r["object"] for r in w_reports if r["non_normalized_samples"]]
        abnormal = [r["object"] for r in w_reports if r["abnormal_weight_samples"]]
        emptyg = [r["object"] for r in w_reports if r["empty_deform_groups"]]
        results.append(check("unbound_vertices", not unbound, "Objects with unbound verts: %s" % unbound[:20], "MAJOR", "WEIGHT"))
        results.append(check("weight_normalization", not nonnorm, "Objects with sum!=1: %s" % nonnorm[:20], "MAJOR", "WEIGHT"))
        results.append(check("abnormal_weights", not abnormal, "Objects with <0 or >1 weights: %s" % abnormal[:20], "MAJOR", "WEIGHT"))
        results.append(check("empty_deform_groups", not emptyg, "Objects with empty deform groups: %s" % emptyg[:20], "NOTE", "WEIGHT"))
    else:
        w_reports = []
        results.append(check("armature_exists", False, "No armature", "BLOCKER", "RIG"))

    # Extreme pose checks
    pose_report = {}
    if arm and not opt.skip_poses:
        pose_report = analyze_poses(arm, meshes)
        results.append(check("extreme_pose_set_8", len(pose_report) == 8,
                             "Poses tested: %s" % ", ".join(pose_report.keys()), "MAJOR", "POSE"))
        results.append(check("pose_visual_deformation_review", True,
                             "Shoulder/elbow/wrist/hip/knee deformation & intersections require human visual review",
                             "MANUAL_REVIEW", "POSE"))
    else:
        results.append(check("extreme_pose_set_8", False, "Skipped or no armature", "MANUAL_REVIEW", "POSE"))

    failed = [r for r in results if not r["passed"]]
    blockers = [r for r in failed if r["severity"] == "BLOCKER"]
    majors = [r for r in failed if r["severity"] == "MAJOR"]
    manual = [r for r in results if r["severity"] == "MANUAL_REVIEW"]
    report = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "blend_file": bpy.data.filepath,
        "blender_version": bpy.app.version_string,
        "counts": {"meshes": len(meshes), "armatures": len(armatures), "materials": len(bpy.data.materials)},
        "summary": {"passed": len(results) - len(failed), "failed": len(failed),
                    "blockers": len(blockers), "major_failures": len(majors),
                    "manual_review_items": len(manual)},
        "checks": results,
        "uv_details": uv_reports,
        "weight_details": w_reports,
        "rig_details": rig_info,
        "pose_details": pose_report,
        "artistic_approval": "NOT_GRANTED_BY_MACHINE_CHECK",
    }
    jp = os.path.join(output, "quality_validation_report.json")
    mp = os.path.join(output, "quality_validation_report.md")
    with open(jp, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    lines = ["# Extended Character Quality Validation", "",
             "- Blend: %s" % bpy.data.filepath, "- Blender: %s" % bpy.app.version_string,
             "- Counts: %s" % report["counts"], "- Summary: %s" % report["summary"], "",
             "## Checks", ""]
    lines += ["- [%s] **%s** (%s / %s): %s" % ("x" if r["passed"] else " ", r["name"], r["severity"], r["category"], r["detail"])
              for r in results]
    lines += ["", "## Visual / artistic review (NOT machine-passable)", "",
              "- Anatomy & silhouette, face identity, topology flow, UV seams, material plausibility,",
              "  cloth/hair intersection, extreme-pose deformation, turntable continuity."]
    with open(mp, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("QUALITY_VALIDATION_JSON=" + jp)
    print("QUALITY_VALIDATION_MD=" + mp)
    print("QUALITY_VALIDATION_SUMMARY=" + json.dumps(report["summary"], ensure_ascii=False))
    if blockers or majors:
        sys.exit(2)


if __name__ == "__main__":
    main()
