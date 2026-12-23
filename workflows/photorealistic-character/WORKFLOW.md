# Photorealistic Character Production Workflow

## Goal
Produce a reusable, editable, animation-ready character asset with stable identity and documented quality. This workflow targets Blender 5.x and WorkBuddy orchestration. It does not promise fully automatic hero-quality sculpting: manual artistic review and, where appropriate, licensed base assets remain part of the pipeline.

## Inputs
- Character brief and intended camera distance / shot types.
- Approved visual references and license/source records.
- Target body proportions, identity anchors, wardrobe and expression requirements.
- Animation requirements and target frame rate.
- Output resolution, renderer and VRAM budget.

## Project layout
```
CHAR_<id>/
  project/
    CHR_<id>_master.blend
  source/
    scripts/
    references/
    highpoly/
  textures/
    source/
    baked/
  renders/
    clay/
    lookdev/
    turntable/
    pose_tests/
  reports/
    character_spec.md
    asset_manifest.json
    validation_report.json
    known_issues.md
```

## Stages and gates

### 0. Brief and reference control
Create `character_spec.md` with role, height/scale, proportions, age range, silhouette, identity anchors, wardrobe layers, hair strategy, expressions, target shots and animation needs. Record source, author, license and allowed use for each reference. **Gate:** no modeling until the brief and reference set are coherent.

### 1. Identity and silhouette sheet
Generate or assemble front, side, back and three-quarter views with consistent scale, neutral pose and camera. Do not use inconsistent perspective references as direct orthographic measurements. **Gate:** approve silhouette, head/body ratio, face anchors and costume shape.

### 2. Blockout and anatomy
Build primary body masses and costume volumes. Review clay renders from front, side, back and three-quarter. Check joint placement, hands, feet, posture and natural asymmetry. **Gate:** no secondary detail until proportions pass.

### 3. Head and face
Sculpt skull planes, eyelids, nose, lips, ears and jaw. Establish neutral face and required expression shapes. Test eye direction, blink and mouth open/close. **Gate:** face identity recognizable across views and expressions.

### 4. High-poly and production topology
Preserve sculpt source; create a separate deformation-ready mesh. Build edge loops around eyes, mouth, shoulders, elbows, wrists, hips and knees. Create UVs and bake maps with cage/ray-distance checks. **Gate:** no critical non-manifold/degenerate geometry; deformation zones visually reviewed.

### 5. Wardrobe, hair and accessories
Build clothing in layers, with thickness, seams, closures and material-specific folds. Create hair with a defined hairline and layered clumps. Check collision and intersections in neutral and extreme poses. **Gate:** no visible major intersections in required shots.

### 6. Materials and look development
Calibrate skin, eyes, hair, fabric, leather and metal under neutral studio lighting. Save a low-cost preview preset and final preset. **Gate:** materials remain plausible under front, three-quarter and rim lighting.

### 7. Rigging and deformation
Create body armature, control rig or documented controls, weights, constraints and facial controls as required. Test neutral pose, arms overhead, shoulder rotation, elbow/knee bends, crouch, walk cycle, blink and speech shapes. **Gate:** no severe collapse, mesh tearing or foot sliding in test clips.

### 8. Turntable and pose tests
Render a full 360-degree turntable and pose-test set. Inspect silhouette, shading, texture seams, hair/clothing collision and identity drift. **Gate:** all critical views reviewed.

### 9. Save, reopen and validate
Save the master .blend, close process, reopen in a fresh background process and run `validate_character_asset.py`. Generate JSON and Markdown reports. Pack textures or provide a deterministic relative-path texture folder.

## Acceptance criteria
| Area | Pass condition |
|---|---|
| Project integrity | Reopens cleanly; no missing required assets |
| Identity | Face and silhouette anchors consistent across views |
| Anatomy | Plausible proportions, joints, hands and feet |
| Topology | No critical mesh defects; deformation loops visually reviewed |
| UV / textures | UVs present; maps linked or packed; seams checked |
| Materials | Skin/eyes/hair/wardrobe plausible under neutral and cinematic light |
| Rig | Required controls exist; pose tests show no severe deformation |
| Animation | Required motion tests completed; foot contact and intersections reviewed |
| Delivery | .blend, source scripts, textures, renders, spec, manifest and reports present |

## WorkBuddy orchestration
- Use one source-of-truth character spec.
- Execute each stage as a bounded task and create a checkpoint before proceeding.
- Ask for approval only at the defined gates, not after every minor operation.
- Keep generated code and assets inside the character project folder.
- If a stage requires manual sculpting, retopology, grooming or weight painting, prepare the scene and instructions, then clearly identify the manual step.
- Never mark the full workflow complete based solely on a procedural blockout or a successful render.

## Deliverables
Editable master .blend, high-poly/source mesh where available, production mesh, UVs, materials, rig, action tests, turntable, texture files, character spec, license manifest, validation report and known-issues list.
