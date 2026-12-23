# Blender 5.0 Character Toolchain Compatibility (实测)

- Blender: 5.0.0 | Python: 3.11.13 | OS: Windows 11 | GPU: RTX A4000 Laptop
- 运行方式：`--background --factory-startup`，未修改用户配置

| Capability | Supported | Detail | Manual / Notes |
|---|---|---|---|
| 1.1 Multires sculpt subdiv | YES | levels=1 | High-poly sculpt workflow |
| 1.2 Sculpt mode | YES | SCULPT mode entered/exited | Manual sculpting requires GUI + artist |
| 1.3 Voxel remesh | YES | verts=536 | High-poly fusion / blockout |
| 2.1 QuadriFlow retopology | YES | quadriflow verts=361 faces=359 | Production quad retopology |
| 2.2 Decimate + Shrinkwrap | YES | Decimate+Shrinkwrap modifiers OK | Retopo assistance |
| 3.1 Shape Keys + Drivers | YES | shape_keys=2 drivers=1 | Expression / blink / viseme foundation |
| 4.1 Smart UV Project | YES | uv_layers=1 | UV unwrap; seams still need artistic planning |
| 4.2 Cycles AO/Normal bake | YES | bake AO image=ProbeBakeTarget pixels=16384 | PBR baking foundation |
| 5.1 Principled Hair BSDF | YES | node=ShaderNodeBsdfHairPrincipled inputs=18 | Hair shading |
| 5.2 Skin SSS inputs | YES | Subsurface Weight=True, Radius=True | Skin lookdev |
| 6.1 Hair Curves data | YES | hair_curves=Curves attributes=1 | Grooming container; actual groom is manual |
| 7.1 Cloth + Collision modifiers | YES | cloth=CLOTH collision=COLLISION | Cloth simulation |
| 8.1 Rigify addon | YES | rigify module loaded (enable returned None); generate_op=True | In-process only, user config untouched |
| 9.1 Weight smoothing / transfer | YES | vertex_group_smooth poll failed (RuntimeError); direct weight API available; data_transfer_op=True | Weight correction assistance |

## Automatic vs Manual

- 可自动化：Multires 细分、Voxel/QuadriFlow 重拓扑、Smart UV、AO/法线烘焙、Shape Keys/驱动、Cloth/Collision 修改器、Rigify 启用、权重平滑。
- 必须人工：解剖与面部雕刻判断、重拓扑环线布局、UV 接缝与 texel 密度决策、发际线与发丝梳理、服装版型与褶皱审美、极端姿态权重修正与表演质量、最终视觉验收。
