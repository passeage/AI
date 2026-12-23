# Photorealistic Character Production Workflow (Stage 2–9 Quality Gates)

## Goal & hard rule
Produce a reusable, editable, animation-ready **film-grade** character asset with stable identity and documented quality, targeting Blender 5.x on Windows 11 + RTX A4000 under WorkBuddy orchestration.

> **MACHINE AUDIT PASS != FILM-GRADE PASS.** `validate_character_asset.py` and `validate_character_quality.py` only prove structural/technical integrity. A character may be marked **film-grade** ONLY after every visual gate in Stage 2–9 is explicitly approved by a human artist with renders as evidence. Procedural blockouts, primitives or mannequins MUST be reported as FAIL / BLOCKOUT, never as finished photorealistic heroes.

## Inputs
- Character brief and intended camera distance / shot types.
- Approved visual references and license/source records.
- Target body proportions, identity anchors, wardrobe and expression requirements.
- Animation requirements and target frame rate.
- Output resolution, renderer and VRAM budget.

## Project layout
```
CHAR_<id>/
  project/  source/scripts/  source/references/  source/highpoly/
  textures/source/  textures/baked/
  renders/clay/  renders/lookdev/  renders/turntable/  renders/pose_tests/
  reports/character_spec.md  reports/asset_manifest.json
  reports/validation_report.json  reports/quality_validation_report.json
  reports/known_issues.md  reports/acceptance_report.md
```

## Tooling baseline (verified in Blender 5.0.0, 2026-12-23)
- Machine audit: `blender/scripts/validate_character_asset.py` (structure), `blender/scripts/validate_character_quality.py` (UV/weights/rig/8 extreme poses), `blender/scripts/pose_test_suite.py`.
- Turntable & views: `blender/scripts/render_character_turntable.py` (default 120 frames, `--mode full|face|both`, `--views`, `--report`).
- Verified native capabilities: Multires, Sculpt mode, Voxel/QuadriFlow remesh, Shape Keys + Drivers, Smart UV, Cycles AO bake, Principled Hair BSDF, Hair Curves, Cloth/Collision, Rigify (in-process), direct weight API. See `docs/toolchain/toolchain_compatibility.md`.
- No paid assets/plugins assumed; all external references and base meshes require license records.

---

## Stage 2 — Blockout and anatomy
- **输入**：Stage 0 已批准 `character_spec.md`、身份锚点、比例表、服装轮廓、许可来源记录。
- **制作任务**：按真实尺度搭建主要体块与服装体积，A-pose 中性站立，检查头身比、关节位置、手足比例、自然不对称。
- **自动化检查**：`validate_character_asset.py`（对象存在、非流形/退化/散点、UV/材质槽）；`validate_character_quality.py`（权重/骨骼基础）。
- **人工视觉检查**：正/侧/背/三分之四 Clay 视图审查轮廓、头身比、肩髋膝踝位置、姿态自然度。
- **通过标准**：机器结构 0 BLOCKER/MAJOR；四视图轮廓与规格一致且经人工签字。
- **失败标准**：比例偏差、关节错位、明显几何体拼凑、无材料/UV 或机器 MAJOR 失败。
- **检查点**：`project/CHAR_<id>_blockout.blend`（保留未修改版本）。
- **渲染证据**：`renders/clay/view_front|side|back|three_quarter.png`。
- **验收报告**：`reports/stage_02.md`（机器结果 + 人工签字 + 未决项）。

## Stage 3 — Head, face and expression structure
- **输入**：批准的中性头部轮廓、身份锚点（颅骨、额、眉弓、眼距、眼睑、鼻梁/鼻尖/鼻翼、颧骨、下颌、唇、耳、发际线）、表情清单。
- **制作任务**：雕刻颅骨与下颌体块、眼窝与包裹眼球的眼睑（上/下睑、泪阜、内外眦）、鼻梁鼻翼鼻孔、上下唇与口裂、颊部与耳廓；制作牙齿/口腔；建立 neutral / blink / smile / frown / jaw open / speech Shape Keys 或骨控。
- **自动化检查**：Shape Keys 与驱动存在性、眼部/口腔对象命名与分件、UV/权重基础检查。
- **人工视觉检查**：灰模正面/侧面/三分之四近景、眼睑贴合、唇闭合、表情组合无穿插与体积塌陷、身份一致性。
- **通过标准**：近景中五官结构和身份锚点稳定可信；表情组合无眼睑咬合、唇穿插或皱纹塌陷；人工签字。
- **失败标准**：程序化点状鼻孔/无眼睑/无口腔、表情塌缩、身份漂移、仅靠贴图掩盖结构错误。
- **检查点**：`project/CHAR_<id>_head_highpoly.blend` + `CHAR_<id>_face_rig.blend`。
- **渲染证据**：`renders/clay/face_neutral|blink|smile|jaw_open.png`、`renders/lookdev/face_closeup.png`。
- **验收报告**：`reports/stage_03.md`。

## Stage 4 — High-poly and production topology / UV
- **输入**：已批准高模雕刻源；镜头距离与密度预算。
- **制作任务**：保留高模源；另建变形用生产网格，眼周/口周同心环线，肩肘腕髋膝踝变形环线；极点避开高可见/高变形区；UV 接缝规划、texel 密度一致、法线/AO/位移烘焙并做 cage/ray-distance 校验。
- **自动化检查**：`validate_character_quality.py` UV 检测（存在、0–1 范围、意外 UV 重叠 SAT 检测、区分有意镜像/堆叠并标 `MANUAL_REVIEW`）、非流形/退化/散点/线边、材质与贴图路径完整性。
- **人工视觉检查**：线框/拓扑截图、UV 布局与接缝、烘焙法线掠射光检查、关节弯曲形变线框。
- **通过标准**：机器 UV 与网格 0 MAJOR；人工确认变形环线与 UV 接缝合格。
- **失败标准**：柱面自动投影造成意外重叠且未处理、眼口无同心环线、非流形/退化面、烘焙接缝明显。
- **检查点**：`project/CHAR_<id>_retopo.blend`、`CHAR_<id>_uv_baked.blend`、`source/highpoly/` 保留源。
- **渲染证据**：`renders/clay/topology_wireframe.png`、`renders/lookdev/uv_layout.png`、`renders/lookdev/bake_normal_grazing.png`。
- **验收报告**：`reports/stage_04.md` + `quality_validation_report.json`。

## Stage 5 — Wardrobe, hair and accessories
- **输入**：服装层次、版型、材质说明、发际线与发型策略、配件清单、许可记录。
- **制作任务**：分层服装（厚度/里衬/缝线/下摆/闭合件/符合重力与张力的褶皱）；头发分区发束、发际线、主发团/次发团/flyaway；配件真实尺度与挂点；中性及极端姿态碰撞检查。
- **自动化检查**：分件命名与集合、碰撞修改器配置、`validate_character_quality.py` 身体-服装 BVH 穿插统计（输出计数，视觉判定标 `MANUAL_REVIEW`）。
- **人工视觉检查**：正侧背及极端姿态下服装贴合、发际线、发丝轮廓、背光头发、配件穿模。
- **通过标准**：要求镜头中无可见重大穿插；服装褶皱与头发轮廓经人工签字。
- **失败标准**：刚性壳体冒充布料、头盔式单块头发、明显穿模或悬空、缺少厚度。
- **检查点**：`project/CHAR_<id>_wardrobe.blend`。
- **渲染证据**：`renders/lookdev/wardrobe_front|back|three_quarter.png`、`renders/pose_tests/cloth_collision_extreme.png`。
- **验收报告**：`reports/stage_05.md`。

## Stage 6 — Materials and look development
- **输入**：已批准 UV 与烘焙贴图、中性棚拍照明、目标镜头色温。
- **制作任务**：皮肤受限 SSS + 粗糙度/色泽变化；眼球巩膜/虹膜/瞳孔/角膜分层；头发 Principled Hair BSDF；织物/皮革/金属按物理尺度区分 weave/粗糙度/金属度/磨损；低成本预览与最终材质预设分离。
- **自动化检查**：材质槽完整、贴图路径存在或打包、色彩管理（AgX）、渲染设备与显存记录、低采样预览成功。
- **人工视觉检查**：中性正面/三分之四/轮廓光下皮肤不过蜡不偏橙、高光不剪切、暗部不死黑、各材质可区分。
- **通过标准**：三类灯光下材质可信且经人工签字。
- **失败标准**：纯色块、皮肤过散射/塑料感、贴图缺失、高光剪切或阴影崩坏。
- **检查点**：`project/CHAR_<id>_lookdev.blend` + 材质预设。
- **渲染证据**：`renders/lookdev/material_swatches.png`、`renders/lookdev/beauty_front|three_quarter|rim.png`。
- **验收报告**：`reports/stage_06.md`。

## Stage 7 — Rigging and deformation
- **输入**：已批准生产拓扑与关节位置、未绑定网格检查点、动画需求。
- **制作任务**：separate deform bones / control rig（推荐 Rigify 或记录等价方案）、命名与左右一致、蒙皮权重初始解 + 人工修正肩腋/肘/腕/髋/膝/腰部、面部控制、约束与文档。
- **自动化检查**：`validate_character_quality.py` 骨骼命名/层级无环、未绑定顶点、权重归一化、异常权重、空变形组、Armature 修改器关联；8 姿态测试集（T-Pose / A-Pose / Arms_Up / Arms_Forward / Elbow_Bend / Deep_Squat / Single_Leg_Lift / Torso_Twist）执行并输出关节坐标与 BVH 穿插计数。
- **人工视觉检查**：8 姿态渲染审查肩腋塌陷、肘膝体积、糖果包装扭转、服装穿插、脚底接触。
- **通过标准**：机器权重 0 MAJOR；8 姿态无严重塌陷/撕裂，人工签字。
- **失败标准**：未绑定顶点、权重和偏离、肩腋塌陷、衣袖穿模；**仅有 Armature 修改器不构成通过**。
- **检查点**：`project/CHAR_<id>_rigged.blend`（保留未绑定检查点）。
- **渲染证据**：`renders/pose_tests/pose_<8_names>.png` + 标准化姿态对照图。
- **验收报告**：`reports/stage_07.md` + `quality_validation_report.json`。

## Stage 8 — Turntable and pose tests
- **输入**：已绑定与 Lookdev 完整角色。
- **制作任务**：`render_character_turntable.py --frames 120 --mode both --views --report --render` 生成 120 帧全身转台、120 帧面部近景转台、标准化正/侧/背/三分之四/面部特写视图及统一姿态对照图；统一灯光、相机、分辨率（480×720 全身 / 540×540 近景）、16 samples、OIDN、AgX。
- **自动化检查**：全部帧与视图 PNG 非零字节、MD/HTML 报告生成；关键帧抽检无黑帧。
- **人工视觉检查**：360° 轮廓连续、身份无漂移、接缝/闪烁、服装与头发穿插、近景材质表现。
- **通过标准**：120 帧完整输出；人工确认转台与姿态对照无可见缺陷。
- **失败标准**：帧缺失/黑帧、身份漂移、明显穿插或光照不一致。
- **检查点**：`project/CHAR_<id>_turntable.blend`。
- **渲染证据**：`renders/turntable/full/`、`renders/turntable/face/`、`renders/turntable/views/`、`turntable_acceptance_report.md/.html`。
- **验收报告**：`reports/stage_08.md`。

## Stage 9 — Save, reopen and final delivery
- **输入**：Stage 2–8 全部签字与报告。
- **制作任务**：保存 master `.blend`，关闭进程后用**全新后台进程**重新打开；运行 `validate_character_asset.py` 与 `validate_character_quality.py`；重新渲染验证外部资源与贴图路径；整理源脚本、贴图、许可清单、资产清单、验收报告与问题清单。
- **自动化检查**：重开成功、0 BLOCKER/MAJOR（两个验证器）、0 缺失外部图像、贴图打包或相对路径确定、渲染产物可复现。
- **人工视觉检查**：最终交付渲染与 Stage 2–8 全部门禁签字汇总。
- **通过标准**：全部 Stage 2–9 人工签字 + 机器检查通过 + 无未关闭 BLOCKER/MAJOR。
- **失败标准**：任一阶段人工未签字、重开失败、机器 BLOCKER/MAJOR、缺失外部资源；**此时必须如实标记 FAIL / BLOCKOUT，不得降低电影级标准**。
- **检查点**：`project/CHAR_<id>_master.blend`（最终版）。
- **渲染证据**：最终 beauty + 转台 + 姿态对照 + 近景渲染。
- **验收报告**：`reports/acceptance_report.md`、`reports/known_issues.md`、`reports/asset_manifest.json`。

## WorkBuddy orchestration rules
1. 用一份 `character_spec.md` 作为唯一事实源；每个 Stage 作为一个有界任务并保存检查点。
2. 仅在定义的 Gate 处向用户请求批准，不因微小操作反复打断。
3. 遇到需要人工雕刻/重拓扑/梳理/权重修正的阶段：准备好场景与操作说明，明确标出人工步骤，**不得伪造自动化完成**。
4. 每轮迭代保留前一版本与失败证据；`known_issues.md` 记录所有未关闭问题与严重度。

## Deliverables
Editable master .blend, high-poly/source mesh where available, production mesh, UVs, materials, rig, action tests, 120-frame turntable, texture files, character spec, license manifest, validation/quality reports and known-issues list.
