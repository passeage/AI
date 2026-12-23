# 更新日志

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
