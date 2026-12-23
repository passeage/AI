---
name: character-lookdev
description: Develop physically plausible skin, eye, hair, fabric, leather and metal materials and cinematic lighting for Blender characters.
---
# Character Look Development

## Material calibration
- Work at known physical scale and use a consistent color-management/view-transform setup.
- Skin: use Principled BSDF with restrained subsurface scattering, roughness variation and subtle color variation. Avoid waxy over-scattering and orange saturation.
- Eyes: separate sclera, iris, pupil and cornea; use plausible roughness and refraction/highlight behavior without turning eyes into glass marbles.
- Hair: layer base color, roughness and anisotropy/highlight response appropriate to the groom.
- Fabric: use weave/bump at physically plausible scale; vary roughness and sheen by textile.
- Leather: use restrained specular response and edge wear only where justified.
- Metal: distinguish polished, brushed, oxidized and painted surfaces through roughness/metalness and microstructure.

## Lighting
- Begin with neutral studio key/fill/rim to inspect form and material.
- Use a gray-card-like neutral reference before stylized color grading.
- Avoid clipping skin highlights and crushed shadow detail.
- Test front, three-quarter, side and back/rim lighting.
- Keep lighting separate from the character asset collection so the asset can be reused.

## Render performance
- Make a low-cost lookdev preset for iteration and a separate final preset.
- Use texture resolution appropriate to shot size; avoid 8K textures on background assets.
- Validate GPU memory before high-resolution rendering on 8GB VRAM hardware.
- Save render settings and color-management metadata with the project.

## Delivery
Include neutral material swatches, front/three-quarter beauty renders, turntable, texture inventory and color-management settings.
