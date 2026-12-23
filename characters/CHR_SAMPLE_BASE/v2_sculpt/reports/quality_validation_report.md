# Extended Character Quality Validation

- Blend: C:\Users\Admin\WorkBuddy\2026-12-23-14-06-56\route_rebuild\sample_base_v3\CHR_SAMPLE_BASE.blend
- Blender: 5.0.0
- Counts: {'meshes': 3, 'armatures': 0, 'materials': 10}
- Summary: {'passed': 4, 'failed': 2, 'blockers': 1, 'major_failures': 0, 'manual_review_items': 2}

## Checks

- [x] **uv_layers_present** (MAJOR / UV): Missing: []
- [x] **uv_bounds_0_1** (MAJOR / UV): Out-of-range: []
- [x] **uv_unexpected_overlap** (MAJOR / UV): Unexpected overlaps: []
- [x] **uv_intentional_stack_review** (MANUAL_REVIEW / UV): Mirrored/stacked/capped need manual review: ['CHR_SAMPLE_BaseMesh']
- [ ] **armature_exists** (BLOCKER / RIG): No armature
- [ ] **extreme_pose_set_8** (MANUAL_REVIEW / POSE): Skipped or no armature

## Visual / artistic review (NOT machine-passable)

- Anatomy & silhouette, face identity, topology flow, UV seams, material plausibility,
  cloth/hair intersection, extreme-pose deformation, turntable continuity.
