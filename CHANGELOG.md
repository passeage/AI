# 更新日志

## 0.6.0 - 2026-12-25（WorkBuddy Windows 桌面控制能力建设）
- 核实并启用官方 `@oai/cua-repl`（Codex 26.1218.6710.0 内置 `cua_node`），修复旧版禁用 `cua_repl` 的失效路径；备份 `~/.workbuddy/mcp.json` 后更新启用配置（需重启 WorkBuddy 生效）。
- 新增后台驱动 `tools/desktop_control/cua_driver.py`（当前会话无需重启即可调用真实桌面 CUA）、统一 Skill `skills/desktop-control/SKILL.md`（已安装）。
- 实测 7 项：3840×2160 桌面截图、Blender 窗口识别、激活、安全点击「文件」菜单、F3+`paste("CUA_TEST")` 键盘输入、界面变化识别、二次截图；`CHR_FACE_GUI_TASK.blend` SHA256 前后一致，未修改模型。
- 记录可信模块目录、同会话截图基准、Blender 用 `paste` 等关键配置；归档安全证据与日志，排除含其他窗口的桌面原始截图。

## 0.5.0 - 2026-12-25（面部精修与眼部重建阶段）
- 版本保护：v4 基线 SHA256 `75e19735…` 只读记录于 `face_refinement/VERSION_RECORD.md`，新建独立 `face_refinement/` 目录，v1–v3 实验版本保留可回退。
- 官方 MakeHuman CC0 眼部资产核实与精确提取：通过 HTTP Range 从 `makehuman_system_assets_cc0.zip`（280,737,770 B，CC0）提取 eyes high/low-poly、brown 虹膜贴图、眉毛与睫毛共 14 个文件并 CRC32 校验；定位 mhclo（参考 hm08 眼眶顶点）、OBJ Y-up/10x 单位、中文 locale 材质节点名等 Blender 5.0 集成陷阱，详见 `OFFICIAL_EYE_ASSET_VERIFICATION.md`。
- 新增 `attach_mhclo_assets.py`、`prepare_face_gui_task.py`、`render_face_evidence.py`。
- 输出 `CHR_FACE_GUI_TASK.blend`（可直接打开的人工雕刻任务工程，含官方参考资产与任务提示）、`CHR_FACE_SKIN_TEST.blend`（SSS 0.14 / Roughness 0.38–0.54 / 微毛孔 Bump 0.025）、19 项三光照证据与 3 张 v4 对比图。
- 分项门禁：眼部结构 **FAIL**（闭合眼窝壳未包裹眼球、虹膜不可见）、面部形体 **FAIL**（需 GUI 人工雕刻）、皮肤基础材质测试 **PASS(待人工终审)**；提供 `GUI_SCULPT_TASKS.md` 明确 GUI 人工步骤，不伪称完成。

## 0.4.0 - 2026-12-23（人体精细雕刻与面部精修）
- 建立版本保护：`characters/CHR_SAMPLE_BASE/v1_initial/`（只读初版，SHA256 记录于 `VERSIONS.md`）与 `v2_sculpt/`（独立精修目录，未覆盖初版）。
- 新增 `blender/scripts/sculpt_refine.py`：在现有 19,158 顶点 / 100% 四边面连续网格上以 60+ 解剖连续影响场沿法线雕刻（肩颈锁骨、胸背、腰腹骨盆、四肢、手足、眉弓/眶缘/鼻/唇/下颌/耳廓），加 Multires Level 1；禁止球体堆叠与几何拼接。
- 迭代 v2→v3→v4：修正眼球前凸与虹膜方向、强化胸肌下缘/锁骨/三角肌沟等正负体块并增加掠射雕塑光；保留全部中间版本。
- 输出 15 项 v4 证据图（全身三视图、面部三视图、眼/鼻/嘴/耳/手特写、肩颈/胸背/足特写）+ 4 张雕刻前后对比图 + 网格结构报告与验收报告。
- 视觉验收结论：结构 PASS（0 非流形/0 退化/100% 四边面）；**电影级解剖与面部精修 FAIL**，眼窝虹膜对位/眼睑包裹、人工雕刻体块与皮肤微细节仍待人工完成，见 `v2_sculpt/reports/SCULPT_ACCEPTANCE.md`。

## 0.3.0 - 2026-12-23（技术路线纠偏：基础人体优先）
- 废弃程序化 loft/tube/sphere 人体拼接路线；诊断文档 `docs/route/PHASE_1_DIAGNOSIS.md`，保留 CHR_001/CHR_002/CHR_003 全部历史文件。
- 实测并选定新基础人体路线 `docs/route/PHASE_2_TOOLCHAIN.md`：MPFB2 v2.0.18（隔离扩展安装，100% 四边面 19,158 顶点、1,477 形态目标、163 骨内置 rig）+ Blender Studio Human Base Meshes v1.4.1 CC0（99.8% 四边面写实人体/雕刻头模/眼球）+ MakeHuman `skins02_cc0` 皮肤；新增 `blender/scripts/mpfb_bootstrap.py`。
- 重建 14 个人物生产 Skills（v2，输入/输出/工具/步骤/验收/失败处理齐备，禁止程序化拼接冒充专业建模）；旧 Skills 备份至 `backup/skills_v1/` 与 `backup/workbuddy_skills_v1/`；更新安装脚本与索引。
- 新增 `blender/scripts/build_sample_base.py`，完成单一基础人体+面部样板（`docs/route/PHASE_4_SAMPLE_ACCEPTANCE.md`）：16 项证据图（全身三视图、面部三视图、眼/鼻/嘴/耳/手特写、拓扑线框、UV SVG、Clay/CC0 皮肤对照）。样板作为雕刻基础 PASS，但眼窝虹膜对位/眉毛/皮肤微细节未达电影级 → **FAIL，禁止进入服装/绑定/批量生产**。
- 重写 `workflows/photorealistic-character/WORKFLOW.md` v3：Stage 2–9 基础人体优先流程 + 8 类人工视觉质量门禁（每项证据图/自动结果/人工结论/PASS-FAIL）；明确机器审计通过 != 电影级通过。
- 第三方下载资产不纳入 Git，复现来源与哈希见 `third_party/README.md`。

## 0.2.0 - 2026-12-23
- 同步并回归 GitHub 修复（ISS-01~04）：脚手架补建 `project/` 且仅回滚本次新建目录、验证器按资产后缀区分角色与影棚、安装脚本兼容 PowerShell 5.1 `-File` 默认路径。
- 新增 `blender/scripts/pose_test_suite.py`（统一 8 姿态：T/A/Arms_Up/Arms_Forward/Elbow_Bend/Deep_Squat/Single_Leg_Lift/Torso_Twist）。
- 新增 `blender/scripts/validate_character_quality.py`（UV 越界/意外重叠 SAT 检测并区分镜像堆叠、未绑定顶点/权重归一化/异常权重/空变形组、骨骼命名层级、8 姿态关节与 BVH 穿插统计；视觉项标 MANUAL_REVIEW）。
- 升级 `blender/scripts/render_character_turntable.py`：默认 120 帧、支持全身/面部近景模式、标准化 4 视图 + 面部特写、自动 MD/HTML 验收报告；向后兼容原参数。
- 重写 `workflows/photorealistic-character/WORKFLOW.md`：Stage 2–9 每阶段含输入/制作/自动检查/人工视觉检查/通过失败标准/检查点/渲染证据/验收报告，明确「机器审计通过 != 电影级通过」。
- 归档 Blender 5.0 工具链兼容性实测 `docs/toolchain/toolchain_compatibility.md/.json`（14 项实测）。
- 完成 CHR_003 整改后实机验收：自动化链路与 120 帧转台 PASS；电影级成品 FAIL（程序化 Blockout，仍见 `docs/acceptance/CHR_003_KNOWN_ISSUES.md`）。
- 已知待办：Blender 后台脚本异常退出码仍为 0；发片 Smart UV 残留 6 对象 1–16 对重叠需人工接缝处理。

## 0.1.0 - 2026-12-23
- 建立 Blender 电影级 AI 工作站基础结构。
- 增加 Windows 环境检查与可编辑起始场景脚本。
- 增加技能、工作流、MCP 配置模板、显存和资产许可规范。
