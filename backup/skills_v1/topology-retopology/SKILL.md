---
name: topology-retopology
description: Plan clean, deformation-aware topology, UVs and multiresolution workflows for photorealistic Blender characters.
---
# Topology, Retopology and UV

## Topology strategy
- Decide whether the asset is a hero close-up, mid-shot or background character before choosing density.
- Preserve a high-poly sculpt. Retopologize a separate production mesh; do not destroy the source.
- Use quad-dominant edge flow around eyes, mouth, nostrils, shoulders, elbows, wrists, hips, knees and ankles.
- Place poles away from high-deformation and high-visibility areas where possible.
- Avoid long thin triangles, accidental non-manifold edges, internal faces, duplicate vertices and unstable shading.
- Use support loops or subdivision creases intentionally; test silhouette after subdivision.

## Deformation loops
- Eyes: concentric loops following eyelid opening.
- Mouth: concentric loops around lips and mouth corners, supporting speech and expression.
- Shoulders and hips: loops that preserve volume through rotation.
- Elbows and knees: sufficient loops across the bend, with topology aligned to deformation.
- Hands: maintain readable knuckles and webbing; avoid collapsed finger bases.

## UV and maps
- Plan seams in low-visibility or natural garment/body boundaries.
- Check texel density consistency for the intended camera distance.
- Prevent UV overlaps unless intentionally mirrored/stacked and compatible with the texture workflow.
- Bake normals, AO and displacement from high to low poly using explicit cage and ray-distance checks.
- Validate tangent-space normal orientation and seams under grazing light.

## Automated checks
Run Blender mesh checks for non-manifold edges, loose geometry, degenerate faces, zero-area faces, unapplied transforms where relevant, missing UV maps and missing materials. Automated checks do not replace visual review of edge flow or deformation.

## Deliverables
Keep high-poly, retopo, UV and final deformation mesh identifiable. Include topology screenshots and a deformation test report.
