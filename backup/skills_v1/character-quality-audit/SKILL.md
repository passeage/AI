---
name: character-quality-audit
description: Audit Blender character projects for structure, geometry, materials, UVs, rig readiness, missing assets and delivery completeness.
---
# Character Quality Audit

## Audit principles
- Inspect the actual saved .blend, not only the build script or a screenshot.
- Separate machine-checkable results from visual/artistic review.
- Never report a criterion as passed if it was not tested.
- Report warnings and skipped checks; do not silently downgrade requirements.

## Machine checks
1. File opens in a fresh Blender background process.
2. Required character collections and expected objects exist.
3. Meshes have geometry, no loose vertices, no degenerate faces and no unexpected non-manifold edges.
4. Meshes have UV layers and material slots where required.
5. Textures referenced by image nodes exist or are packed; flag missing paths.
6. Armatures and vertex groups exist when rigging is required.
7. Meshes intended for deformation have an armature modifier and matching vertex groups.
8. Scene has a camera, render engine, resolution, frame rate and output settings.
9. No obvious placeholder object names remain in deliverable collections.
10. Project report and asset/license manifest exist.

## Visual checks requiring human review
- Anatomy and silhouette from front/side/back/three-quarter.
- Face identity and expression deformation.
- Topology flow around joints and face.
- Skin/eye/hair/fabric material plausibility.
- Clothing fit, hair intersections and accessory attachment.
- Rig deformation at extreme poses and foot contact.
- Turntable continuity, flicker and shading artifacts.

## Severity
- BLOCKER: file fails to open, required geometry missing, broken links, unusable rig.
- MAJOR: severe anatomy/topology/deformation defects or identity drift.
- MINOR: localized shading, texture, naming or detail issues.
- NOTE: optimization or polish suggestions.

## Report format
Return timestamp, Blender version, project path, tested checks, passed/failed/skipped counts, severity-grouped findings, evidence paths and next corrective action. Machine validation is not a substitute for artistic approval.
