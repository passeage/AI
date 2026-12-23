---
name: character-production
description: Coordinate a complete photorealistic, animation-ready 3D character pipeline in Blender, from reference and identity design through modeling, surfacing, rigging, validation and delivery.
---
# Character Production — WorkBuddy

## Mission
Produce a believable, recognizable, editable and animation-ready character. The deliverable is a structured Blender project and reusable source assets, not a single beauty render.

## Operating rules
1. Read the brief and create a character specification before modeling: role, age range, body type, proportions, facial identity anchors, wardrobe, materials, target shots, animation needs and reference provenance.
2. Separate **design approval** from **production approval**. Lock silhouette and identity anchors before high-frequency detail.
3. Use reference images as evidence, not as permission to copy a living person's identity or protected character design. Record source and license for every external asset.
4. Prefer a coherent high-quality base mesh plus sculpted detail, clean retopology, UVs and PBR maps. Do not claim a procedural primitive mannequin is a finished photorealistic human.
5. Keep anatomy, clothing, hair, accessories, eyes, teeth and rig controls logically separated and named.
6. Make non-destructive changes where practical. Preserve source sculpt/high-poly, retopology, UV and final rig stages in separate collections or files.
7. Never overwrite user assets silently. Use versioned output directories and save checkpoints.
8. Validate the actual Blender file after saving by reopening it in a fresh background process.

## Required production stages
A. Brief & identity sheet: front/side/back full-body, neutral A-pose, consistent camera, scale, proportions, costume layers and color/material callouts.
B. Blockout: body proportions, silhouette, head-to-body ratio, major costume volumes. Approve before detail.
C. Anatomy: skeletal landmarks, joint volumes, muscle groups and natural asymmetry. Avoid inflated bodybuilder anatomy unless brief requires it.
D. Face: skull planes, jaw, cheekbones, eye sockets, eyelids, nose, lips, ears and expression shapes. Establish identity anchors and neutral expression.
E. Retopology: deformation-friendly edge flow around eyes, mouth, shoulders, elbows, wrists, hips, knees and ankles. Keep topology density purposeful.
F. Clothing & hair: build garments as separate layers with thickness, seams, folds and believable material response. Hair must have a defined scalp/hairline, silhouette and groom strategy.
G. Look development: calibrated skin, eyes, hair, cloth, leather, metal and footwear materials; correct roughness variation and scale.
H. Rigging: body armature, deformation weights, facial controls when required, constraints and a documented control scheme.
I. Animation readiness: neutral pose, range-of-motion tests, facial expression tests, cloth/hair collision review and foot-contact check.
J. Delivery: editable .blend, source scripts, texture files, references/license manifest, turntable, validation report and known-issues list.

## WorkBuddy execution protocol
- Delegate only bounded stages; keep one character specification as the source of truth.
- After each stage, inspect a render or viewport capture and compare it against the identity sheet.
- If a test fails, report the failing criterion, correct it, rerun the relevant test and retain the prior version.
- Use Blender background Python for deterministic setup, reports and batch rendering; use interactive Blender for sculpting, manual retopology, grooming and artistic review where necessary.
- If a task requires specialist manual work or external licensed assets, say so explicitly. Do not fabricate completion.

## Naming and collections
Use collections: `CHR_<id>_BODY`, `CHR_<id>_FACE`, `CHR_<id>_CLOTHING`, `CHR_<id>_HAIR`, `CHR_<id>_ACCESSORIES`, `CHR_<id>_RIG`, `CHR_<id>_LIGHTS`, `CHR_<id>_CAMERAS`.
Use object prefixes `CHR_`, `RIG_`, `MAT_`, `TEX_`, `CTRL_`. Avoid generic names such as Cube.001.

## Definition of done
A character is not "production ready" until the quality gates in `workflows/photorealistic-character/WORKFLOW.md` pass or are explicitly marked as known limitations.
