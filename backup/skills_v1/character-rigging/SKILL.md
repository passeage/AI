---
name: character-rigging
description: Build production-ready body and facial rigs, deformation weights, controls and diagnostic animation tests for Blender characters.
---
# Character Rigging

## Pre-rig requirements
- Confirm approved proportions, neutral A-pose, scale, production topology and joint locations.
- Freeze naming conventions and identify deform meshes, clothing, hair and accessories.
- Preserve an unrigged mesh checkpoint before binding.
- Decide whether the project uses a native armature workflow or a compatible rigging add-on; record the dependency and version.

## Skeleton design
- Separate deform bones from animator-facing controls.
- Use a consistent left/right naming convention and clear hierarchy.
- Include spine, neck, head, clavicle, upper/lower arms, hands/fingers, pelvis, upper/lower legs and feet as required by shot demands.
- Keep bone roll and local axes consistent; document non-standard conventions.
- Add IK/FK switching, pole targets, foot roll and space switching only when the animation needs them.

## Skinning
- Start with automatic weights only as an initial guess; inspect and correct weights manually.
- Test shoulder lift, arm twist, elbow bend, wrist rotation, hip rotation, knee bend, ankle flex and finger curl.
- Check volume loss, candy-wrapper twisting, pinching, mesh tearing and clothing penetration.
- Use corrective shape keys or corrective smooth only where justified and documented.

## Face rig
- Choose shape keys, bone-based controls or a hybrid approach according to dialogue and expression needs.
- Minimum test set: neutral, blink, jaw open, smile, frown and speech shapes when dialogue is required.
- Validate combined expressions, not only isolated keys.
- Keep identity anchors stable during expressions; inspect eyelid contact, lip closure and cheek deformation.

## Animation diagnostics
- Create a neutral pose, arms raised, elbows bent, crouch, walk contact and turn test.
- Check foot sliding, ground contact, knee direction, shoulder deformation, joint collapse and cloth/hair collision.
- Keep diagnostic actions separate from final performance actions.

## Delivery
Provide armature, control scheme notes, weight-paint checkpoint, diagnostic actions, pose-test renders and a list of known limitations. A rig is not accepted merely because an armature modifier exists.
