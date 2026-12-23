---
name: clothing-hair
description: Create layered, physically plausible garments, accessories and groomed hair for photorealistic Blender characters.
---
# Clothing, Hair and Accessories

## Garment construction
- Treat clothing as layered objects with clear thickness, lining, seams, hems, closures and attachment logic.
- Establish garment pattern/silhouette and fit before adding folds or ornament.
- Folds must respond to gravity, body contact, fabric stiffness, pose and tension points; avoid random wrinkle noise.
- Distinguish cotton, wool, silk, leather, linen, fur and synthetic fabrics through weave/roughness/specular response, not color alone.
- Use cloth simulation as a tool, not a substitute for garment design. Apply pin groups and collision quality deliberately.
- Keep buttons, fasteners, embroidery, jewelry and armor plates as separate editable assets when practical.

## Hair
- Establish scalp volume, hairline, parting, growth direction, mass silhouette and clump hierarchy.
- Select curves/strands, cards or mesh hair based on shot distance, motion and render budget.
- Avoid a helmet-like single mass. Build primary clumps, secondary breakup and fine flyaways in that order.
- Test hair silhouette against backlight and dark/bright backgrounds.
- Validate collisions with face, shoulders, clothing and accessories during motion.

## Accessories and fit
- Model accessories at real scale and provide attachment points.
- Check penetration at neutral pose and motion extremes.
- Use consistent naming and separate collections for garments, hair and accessories.
- Record whether details are geometry, normal/bump, displacement or texture.

## Delivery
Provide wardrobe layer list, material notes, collision/fit checks, turntable and known limitations.
