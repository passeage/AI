# GUI 人工雕刻与眼部重建任务单（可直接打开工程）

## 打开方式
- 主任务工程：`D:\AI_Studio\AI\characters\CHR_SAMPLE_BASE\face_refinement\CHR_FACE_GUI_TASK.blend`
  - 基于 v4 基线（`75e19735…`，未覆盖），已移除旧占位眼球；
  - 已导入官方 CC0 参考资产 `REF_CC0_OfficialHighPolyEyes` / `REF_CC0_OfficialEyebrows` / `REF_CC0_OfficialEyelashes`（scale 0.075，属性 `workbuddy_status=REFERENCE_ONLY_NOT_PRODUCTION`）；
  - 场景中含文字任务提示与 3 组可切换灯光。
- 皮肤测试工程：`CHR_FACE_SKIN_TEST.blend`（含受限 SSS、粗糙度变化、微毛孔法线测试）。

## 任务 1：眼部重建（最高优先级，当前 FAIL）
1. 在 Blender GUI 中打开 `CHR_FACE_GUI_TASK.blend`，选中 `CHR_SAMPLE_BaseMesh`，进入 Sculpt Mode，启用 Multires Level 1（或新建 Multires Level 2 仅用于雕刻）。
2. **先打开眼裂**：用 `Draw` / `Clay Strips` / `Crease` 笔刷沿现有暗红眼窝边缘建立上、下眼睑开口轮廓，目标眼裂宽约 28–30 mm、高约 9–10 mm，内眦低于外眦约 2 mm。
3. **放置官方眼球**：以 `REF_CC0_OfficialHighPolyEyes` 为尺度与解剖参考（成人眼球直径约 24 mm），将眼球中心置于眼眶内，使角膜前极位于上下眼睑边缘之后约 1–2 mm；虹膜中心正对视线（双眼对称）。
4. **眼睑包裹**：雕刻上眼睑（含上睑沟与睑缘厚度）、下眼睑（含下睑缘与泪沟）、内眦（泪阜 + 上下泪小管）、外眦，确保眼睑贴合眼球且无穿插。
5. **角膜与虹膜材质**：内眼球使用 `brown_eye.png` 不透明巩膜/虹膜；外角膜层使用透明薄玻璃（约 90% Transparent + 10% Glossy，Roughness 0.0）并保留高光；避免直接把 PNG Alpha 接到眼球不透明层。
6. 在正面、左右 45°、左右侧面与眼局部放大五个视角下检查虹膜可见度、眼睑包裹与双眼对称性；无法收敛则反复微调，不得用材质遮盖结构。

## 任务 2：面部人工雕刻（当前 FAIL）
使用解剖参考（如 Blender Studio Realistic Character Workflow 的头部结构讲解、MakeHuman 官方文档）逐区精修：
- 额部与眉弓：眉弓体块、眉间、额结节；
- 眼眶与颧骨：眶上缘/眶下缘、颧骨体与颧弓、泪沟；
- 鼻部：鼻根、鼻背、鼻尖、鼻翼、鼻孔开口与鼻翼沟（禁止点状鼻孔）；
- 鼻唇区：鼻唇沟、人中嵴与人中凹；
- 口部：上唇唇珠、唇峰、下唇、唇线、口角、口轮匝肌与颏唇沟；
- 下颌与颏部：下颌角、下颌缘、颏隆突；
- 耳部：耳轮、对耳轮、耳甲、耳屏、耳垂。
- 完成后另存 `CHR_FACE_GUI_v2.blend`，不要覆盖 v4 或 GUI_TASK 工程。

## 任务 3：眉毛与睫毛（当前仅参考资产）
- 在眼睑和眼球结构通过后，用 MPFB `Apply Assets → Eyebrows / Eyelashes` 或手工拟合官方 `REF_CC0_OfficialEyebrows` / `REF_CC0_OfficialEyelashes` 到眉弓与上下睑缘；不要用未拟合的参考对象直接交付。

## 任务 4：皮肤细节（当前基础测试 PASS，待人工终审）
- 皮肤测试已加入：SSS 0.14、Roughness 0.38–0.54 噪声变化、Pore Bump 强度 0.025（Scale 260，Distance 0.0004），无过强脏污感。
- GUI 中按中性光/掠射光/柔和电影光检查近景毛孔尺度与高光；如有必要加入手绘肤色变化与微皱纹（眼周、口周）。

## 验收
完成后以 `render_face_evidence.py` 重新输出 19 项证据与三光照对比，按 `STAGE_GATE_REPORT.md` 逐项人工签字；眼部、面部、皮肤三项均需 PASS 才可进入下一阶段。
