# Photorealistic Character Production Workflow (v3: Base-Mesh-First + Human Visual Gates)

## Goal & hard rules
Produce a reusable, editable, animation-ready **film-grade** character asset with stable identity and documented quality, targeting Blender 5.0 on Windows 11 + RTX A4000 under WorkBuddy orchestration.

> 1. **禁止程序化人体拼接**：不得用 loft/tube/sphere 生成人体或五官（CHR_001/CHR_002/CHR_003 已证实此路线只能得到 Blockout）。
> 2. **基础人体优先**：从 MPFB2（CC0 核心资产）或 Blender Studio Human Base Meshes v1.4.1（CC0）等合规高质量基础网格起步；不得把 MPFB 默认模型直接认定为电影级成品。
> 3. **机器审计通过 != 电影级通过**：顶点数/面数/材质数/脚本退出码只证明结构完整；电影级放行必须依赖 8 类人工视觉验收逐项 PASS 与证据图。
> 4. **样板未过不扩大生产**：基础人体+面部样板未通过视觉验收前，禁止进入服装、头发、绑定、动作与批量生产。

## Inputs / Project layout
- Inputs: character brief, approved references with license records, target proportions/identity anchors, shot distances, animation needs, VRAM budget.
- Layout: `CHAR_<id>/{project,source/scripts,source/references,source/highpoly,textures/source,textures/baked,renders/{clay,lookdev,turntable,pose_tests},reports}`.

## Verified tooling baseline (Blender 5.0.0, 2026-12-23)
- Base human: MPFB2 v2.0.18 installed as isolated extension (`BLENDER_USER_EXTENSIONS=D:\AI_Studio\AI\third_party\mpfb_extensions`), 19,158 verts / 18,486 faces / 100% quads / 1,477 morph targets / 163-bone built-in rig.
- Base mesh library: Blender Studio Human Base Meshes v1.4.1 CC0 (382 objects, `GEO-body_male_realistic` 99.8% quads, `GEO-head_sculpting_realistic`, eyes/eyelids/ears/jaw/hand).
- CC0 skin: MakeHuman `skins02_cc0` (`toigo_light_skin_male_freckles.mhmat` + textures).
- Native: Multires, Sculpt, Voxel/QuadriFlow, Smart UV, Cycles AO bake, Hair Curves, Cloth/Collision, Rigify, Shape Keys. See `docs/toolchain/toolchain_compatibility.md` and `docs/route/PHASE_2_TOOLCHAIN.md`.
- Audit: `validate_character_asset.py`, `validate_character_quality.py`, `pose_test_suite.py`, `render_character_turntable.py`.

---

## Stage 2 — Base human selection & anatomy (基础人体选择与解剖)
- **输入**：规格、许可来源表、目标比例。
- **任务**：导入/生成 MPFB 或 Blender Studio CC0 基础人体，调整比例并记录来源、四边面比例、UV、真实尺度、landmark 测量。
- **自动检查**：`validate_character_asset.py` 结构/UV/材质；许可与哈希记录。
- **人工视觉检查**：正/侧/背 Clay 全身图，比例、骨骼标志、手足、自然不对称。
- **通过 / 失败**：PASS = 无拼接感 + 比例解剖合格 + 许可清晰；FAIL = 比例/解剖错误、拓扑低质、来源不明。
- **检查点/证据/报告**：`project/CHAR_<id>_base.blend`；`renders/clay/view_front|side|back.png`；`reports/stage_02.md`。

## Stage 3 — Face & facial features (基础人体+面部样板门禁)
- **输入**：通过 Stage 2 的基础人体、身份锚点、五官参考。
- **任务**：在基础网格上人工雕刻颅骨/下颌/颧骨/眉弓；完成眼球与上下眼睑贴合、泪阜/内外眦、鼻梁鼻翼鼻孔、上下唇与口裂、牙弓与口腔、耳廓；眉毛睫毛与皮肤微细节。
- **自动检查**：Shape Keys/分件命名、UV/材质槽、五官对象存在性。
- **人工视觉检查**：正面/侧面/45° 面部近景 + 眼/鼻/嘴/耳局部特写；对照阶段 4 样板验收记录。
- **通过 / 失败**：PASS = 五官结构完整、虹膜居中可见、眼睑贴合、无点状替代/空腔；FAIL = 眼窝空腔、虹膜不可见、无眉毛睫毛、点状鼻孔、塑料感。
- **检查点/证据/报告**：`project/CHAR_<id>_face_sample.blend`；`renders/face/*`、`renders/details/*`；`reports/stage_03.md`。
- **硬门**：本阶段 FAIL 则立即停止，不得进入 Stage 4–9。

## Stage 4 — High-poly sculpt & production topology / UV
- **输入**：通过 Stage 3 的面部+身体基础；高模源计划。
- **任务**：Multires/Sculpt 高模细化；另存变形用生产网格（眼周/口周同心环线、关节支撑环线）；UV 接缝规划与法线/AO/位移烘焙。
- **自动检查**：`validate_character_quality.py` UV 越界/意外重叠、非流形/退化/散点、外部贴图路径。
- **人工视觉检查**：线框拓扑图、UV 布局、烘焙掠射光接缝。
- **通过 / 失败**：PASS = 0 机器 MAJOR + 环线与接缝人工确认；FAIL = 意外 UV 重叠、极点位于高变形区、烘焙穿帮。
- **检查点/证据/报告**：`project/CHAR_<id>_retopo.blend`、`_uv_baked.blend`；`renders/topology/*`、`renders/uv/*`；`reports/stage_04.md`。

## Stage 5 — Skin PBR & look development
- **输入**：UV 与烘焙贴图、CC0 皮肤贴图或 MPFB 皮肤节点树、AgX 设置。
- **任务**：皮肤受限 SSS、毛孔/皮纹法线与粗糙度变化、眼球分层、唇/甲/耳材质；低成本预览与最终预设。
- **自动检查**：材质槽、贴图路径、渲染设备与显存记录。
- **人工视觉检查**：中性/三分之四/轮廓光近景，不蜡不橙不塑料、高光不剪切。
- **通过 / 失败**：PASS = 三类灯光下皮肤可信；FAIL = 塑料/蜡感、贴图尺度错误、纯色节点替代。
- **检查点/证据/报告**：`project/CHAR_<id>_lookdev.blend`；`renders/skin_test/*`；`reports/stage_05.md`。

## Stage 6 — Wardrobe, cloth & hair grooming（仅在样板 PASS 后启用）
- **输入**：通过 Stage 3–5 的样板工程；服装/发型设计与许可。
- **任务**：分层服装（厚度/缝线/布料解算/碰撞）；头发发际线、主发团、次发束与 flyaway。
- **自动检查**：命名/集合、Cloth/Collision 配置、BVH 穿插统计（视觉判定标 `MANUAL_REVIEW`）。
- **人工视觉检查**：中性及 8 姿态服装贴合、发际线、背光轮廓、穿插。
- **通过 / 失败**：PASS = 无可见重大穿插，褶皱/发丝可信；FAIL = 刚性壳体、头盔式头发、明显穿模。
- **检查点/证据/报告**：`project/CHAR_<id>_wardrobe.blend`；`renders/lookdev/wardrobe_*`；`reports/stage_06.md`。

## Stage 7 — Rigging, facial expressions & extreme poses
- **输入**：生产网格、未绑定检查点、动画与表情需求。
- **任务**：MPFB 内置 rig 或 Rigify + 控制层；人工修正肩腋/肘/腕/髋/膝权重；面部 Shape Keys/骨控与表情组合测试；8 姿态测试集。
- **自动检查**：`validate_character_quality.py` 骨骼命名/层级、未绑定顶点、权重归一化、异常权重、8 姿态关节与 BVH 统计。
- **人工视觉检查**：8 姿态与表情近景，无肩腋塌陷、扭转、穿插、眼睑咬合。
- **通过 / 失败**：PASS = 机器权重 0 MAJOR + 姿态/表情人工签字；FAIL = 仅存在 Armature 修改器或任一极值姿态崩坏。
- **检查点/证据/报告**：`project/CHAR_<id>_rigged.blend`；`renders/pose_tests/*`、`renders/expressions/*`；`reports/stage_07.md`。

## Stage 8 — Turntable & final render evidence
- **输入**：完整角色工程。
- **任务**：`render_character_turntable.py --frames 120 --mode both --views --report --render`，统一灯光/相机/分辨率（480×720 全身 / 540×540 近景）/16 samples/OIDN/AgX。
- **自动检查**：120 帧与 5 视图 PNG 非零字节、MD/HTML 报告；关键帧抽检无黑帧。
- **人工视觉检查**：360° 轮廓连续、身份无漂移、接缝/闪烁、穿插、近景材质。
- **通过 / 失败**：PASS = 全部输出 + 人工确认；FAIL = 缺帧/黑帧/身份漂移/明显穿插。
- **检查点/证据/报告**：`project/CHAR_<id>_turntable.blend`；`renders/turntable/*`；`reports/stage_08.md`。

## Stage 9 — Reopen, deliver & final sign-off
- **输入**：Stage 2–8 全部人工签字与报告。
- **任务**：保存 master `.blend`；**全新后台进程重开**并运行两个验证器；重新渲染验证外部资源；整理源脚本、贴图、许可与问题清单。
- **自动检查**：重开成功、0 BLOCKER/MAJOR、0 缺失外部图像、渲染可复现。
- **人工视觉检查**：8 类门禁汇总签字。
- **通过 / 失败**：PASS = 8 类全 PASS + 机器通过 + 0 未关闭问题；FAIL = 任一项未通过，**如实标记 FAIL / 基础样板，不得降低标准**。

---

## 8 类人工视觉质量门禁（每项必须有证据图 + 自动结果 + 人工结论 + PASS/FAIL）

| # | 检查项 | 必需证据图 | 自动检查 | 人工验收结论 | PASS / FAIL |
|---|---|---|---|---|---|
| 1 | 人体比例与解剖 | 全身正/侧/背 Clay | landmark 测量、机器结构 | 比例/骨骼标志/手足/自然不对称 | 逐项填写 |
| 2 | 面部雕刻与五官结构 | 面部正/侧/45° + 眼/鼻/嘴/耳局部 | 分件与 Shape Keys 检查 | 虹膜可见、眼睑贴合、鼻孔开口、唇闭合、牙弓、耳廓、眉睫 | 逐项填写 |
| 3 | 拓扑与 UV | 线框拓扑图 + UV 布局/接缝图 | UV 越界/重叠、非流形/退化 | 眼口关节环线流向、极点与接缝位置 | 逐项填写 |
| 4 | 皮肤材质与细节 | 中性/3/4/轮廓光近景 + Clay 对照 | 贴图路径/材质槽/色彩管理 | 无塑料蜡感、微表面尺度、高光暗部 | 逐项填写 |
| 5 | 服装与头发 | 服装贴合图 + 背光发型图 + 碰撞图 | BVH 穿插计数（MANUAL_REVIEW） | 褶皱、发际线、发丝轮廓、穿插 | 逐项填写 |
| 6 | 绑定与表情 | 控制器图 + 表情对照图 | 权重归一化/未绑定/异常权重 | 控制可用性、表情组合无咬合塌陷 | 逐项填写 |
| 7 | 动作与极端姿态 | 8 姿态对照图 | 姿态关节坐标/BVH | 肩腋/肘/髋/膝体积、脚底接触、碰撞 | 逐项填写 |
| 8 | 最终渲染 | 120 帧转台抽检 + 5 视图 + 近景 beauty | 输出完整性/黑帧抽检 | 身份一致、光照一致、无闪烁与穿帮 | 逐项填写 |

**放行规则**：8 项全部人工 PASS 且机器 0 BLOCKER/MAJOR，才可在验收报告签署「电影级成品」；否则如实标注当前实际等级（基础样板 / Blockout / 未完成）与 `known_issues.md`。

## WorkBuddy orchestration rules
1. 单一 `character_spec.md` 作为事实源；每阶段保存检查点与版本化目录，不覆盖历史工程。
2. 仅在阶段 Gate 处请求批准；需要人工雕刻/重拓扑/Grooming/权重时，准备场景与说明并明确标出人工步骤，**不得伪造自动化完成**。
3. 脚本只做自动化操作、数据检查、批渲染与证据归档；所有渲染证据保留路径与时间戳。
