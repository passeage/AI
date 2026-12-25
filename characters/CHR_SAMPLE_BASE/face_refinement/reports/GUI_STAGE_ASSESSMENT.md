# CHR_FACE_GUI_TASK Blender GUI 人工雕刻阶段 — 实机状态与限制报告

- 时间：2026-12-25 16:52–16:58
- 项目：`D:\AI_Studio\AI\characters\CHR_SAMPLE_BASE\face_refinement\CHR_FACE_GUI_TASK.blend`

## 1. 已实际完成的 GUI 启动与加载核验
- 启动命令（PowerShell `Start-Process`）：`C:\Program Files\Blender Foundation\Blender 5.0\blender.exe "D:\AI_Studio\AI\characters\CHR_SAMPLE_BASE\face_refinement\CHR_FACE_GUI_TASK.blend"`，并仅在进程内设置 `BLENDER_USER_EXTENSIONS=D:\AI_Studio\AI\third_party\mpfb_extensions`（MPFB2 可用）。
- Blender 5.0.0 GUI 进程 PID `38728`，`Responding=True`。
- 窗口标题实测：`* CHR_FACE_GUI_TASK [D:\AI_Studio\AI\characters\CHR_SAMPLE_BASE\face_refinement\CHR_FACE_GUI_TASK.blend] - Blender 5.0.0`，确认工程已成功载入。
- 工程文件存在，2,072,553 字节；此前后台核验记录：头部网格 `CHR_SAMPLE_BaseMesh`（19,158 顶点 / 18,486 面 / 100% 四边面 / Multires + MASK 修改器）、官方 CC0 参考眼球/眉毛/睫毛 3 个对象、3 组灯光与外部贴图路径均有效（`OFFICIAL_EYE_ASSET_VERIFICATION.md`、`gui_and_skin_setup.json`）。

## 2. 无法继续代操作的原因（工具操作限制）
- 本会话**没有可用的桌面 GUI 控制能力**：未安装 `workbuddy-computer-use` Skill，未发现 Computer Use 工具，插件市场检索亦无对应桌面控制连接器；现有能力仅能启动 GUI 进程、读取窗口标题，不能发送鼠标/键盘事件或捕获桌面像素进行笔刷交互。
- 因此**无法真实执行 Sculpt Mode 笔刷、眼睑开合与 GUI 视觉判断**；按用户要求，不以后台 Python 位移场或材质调整冒充人工雕刻，不创建 FACE_EYE_01/02/03/FINAL 虚假检查点。

## 3. 无法完成的具体结构与原因
| 结构 | 无法完成原因 | 性质 |
|---|---|---|
| 眼裂/上下眼睑连续弧线 | `CHR_SAMPLE_BaseMesh` 眼窝为闭合壳体（暗红内腔在眼球前方），需要 GUI 手工打开眼裂并重建上下睑缘与厚度 | **拓扑问题 + 工具操作限制** |
| 内眦、外眦、泪阜 | 需在打开的眼裂上手工雕刻泪阜、泪小管与内外眦过渡，不能用球体/遮挡物替代 | **建模技术问题 + 工具操作限制** |
| 官方眼球与眼睑贴合 | `.mhclo` 参考 hm08 眼眶顶点而非眼球中心，官方 OBJ 为 Y-up/10x 单位；需 GUI 按正面/45°/侧面逐视角对位并雕眼睑包裹 | **资产适配问题 + 工具操作限制** |
| 眼睑开合/眨眼测试 | 需面部骨骼或 Shape Keys，属于后续绑定阶段且依赖GUI 设置 | **工具操作限制（且超出本阶段范围）** |

## 4. 需要的人工操作（已准备就绪）
1. 在已打开的 Blender GUI 中操作 `CHR_FACE_GUI_TASK.blend`，按 `GUI_SCULPT_TASKS.md` 任务 1 执行：
   - Sculpt Mode + Multires → 打开眼裂 → 放置官方 24 mm 眼球（参考 `REF_CC0_OfficialHighPolyEyes`）→ 雕刻上下眼睑/内外眦/泪阜 → 检查正面/45°/侧面/线框贴合。
2. 每阶段另存：`FACE_EYE_01.blend`（眼球定位）、`FACE_EYE_02.blend`（眼睑初建）、`FACE_EYE_03.blend`（眼角精修）、`FACE_EYE_FINAL.blend`（验收候选），不得覆盖 v4 与原始任务工程。
3. 完成后用 `blender/scripts/render_face_evidence.py` 输出多视角与线框证据，逐项视觉 PASS/FAIL 验收。

## 5. 当前工程保存位置
- GUI 任务工程：`D:\AI_Studio\AI\characters\CHR_SAMPLE_BASE\face_refinement\CHR_FACE_GUI_TASK.blend`（已在 GUI 中打开，未改动、未覆盖）
- 基线只读：`D:\AI_Studio\AI\characters\CHR_SAMPLE_BASE\v2_sculpt\CHR_SCULPT_v4.blend`
- 官方 CC0 参考资产：`D:\AI_Studio\AI\third_party\asset_packs\mh_system_extract\`
- 任务单与门禁：`face_refinement/reports/GUI_SCULPT_TASKS.md`、`STAGE_GATE_REPORT.md`

## 6. 启用桌面控制后的后续
若 WorkBuddy 启用桌面 Computer Use（设置 > Agent > Computer control 或安装对应插件），即可在同一任务中直接接管已启动的 Blender GUI，按任务单完成逐笔刷雕刻与检查点保存。
