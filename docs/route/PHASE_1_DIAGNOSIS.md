# 阶段 1：现有电影级人物生产系统技术诊断

- 时间：2026-12-23 16:12
- 仓库：`D:\AI_Studio\AI` @ `f77f467`
- 历史工程保留核对：`CHR_001_RUN2`（41 文件）、`CHR_002_RUN`（39 文件）、`CHR_003_RUN`（162 文件）全部存在且未改动。

## 1. 现有脚本分类

| 脚本 | 性质 | 判定 |
|---|---|---|
| `blender/scripts/create_character_project.py` | 项目目录/集合/棚拍灯相机/比例尺脚手架，不生成人体 | **保留**（工程结构层） |
| `blender/scripts/create_cinematic_starter_scene.py` | 场景脚手架 | **保留**（场景层） |
| `blender/scripts/validate_character_asset.py` | 结构完整性与外部资源机器审计 | **保留**（审计层） |
| `blender/scripts/validate_character_quality.py` | UV/权重/骨骼/8 姿态 BVH 与 MANUAL_REVIEW 输出 | **保留**（审计层） |
| `blender/scripts/pose_test_suite.py` | 8 姿态定义与动作生成 | **保留**（诊断层） |
| `blender/scripts/render_character_turntable.py` | 120 帧转台、标准化视图、MD/HTML 报告 | **保留**（证据层） |
| `blender/scripts/character_pose_test.py` | 旧版单姿态诊断 | **保留兼容**，逐步由 `pose_test_suite.py` 取代 |
| 测试目录中的 `build_character_asset.py` / `build_character_chr003.py` | **用 loft/tube/sphere 拼接人体、数学变形五官、偏置壳体服装、刚性发片** | **废弃**：这是 CHR_001/CHR_002/CHR_003 只能得到 Blockout 的根本原因，禁止再复用 |

## 2. 现有 Skills 与 WORKFLOW.md 的缺陷

1. `character-modeling` / `face-sculpting` / `human-anatomy` / `clothing-hair` / `character-lookdev` 仅为通用文字规范，未强制**以合规高质量基础人体网格为起点**，也未禁止程序化几何拼接；因此执行层自然滑向 loft/tube 拼装。
2. `WORKFLOW.md` Stage 2 允许「程序化 Blockout」进入后续流程，Stage 3 未要求真实眼睑/口腔/牙齿/耳部雕刻与高模源，Stage 4 未要求来自高模的变形环线重拓扑与烘焙贴图。
3. 质量门禁仍以机器检查（顶点数、UV、权重、脚本退出码）为主，人工视觉验收没有逐项证据图与 PASS/FAIL 记录；虽然声明「机器通过 ≠ 电影级」，但缺少可执行的人工签字表。
4. 缺失「基础人体模型选择与生成」专项 Skill，以及专业 Grooming、布料、Rigify/控制 rig、面部表情系统的明确工具链与输入/输出契约。

## 3. 需要替换的部分（路线纠偏）

- **人体来源**：从「Python 程序化拼接」替换为「合规高质量基础人体网格（MPFB / MakeHuman 系列 或 Blender Studio Project Heist Realistic Human Base Mesh）→ 高模雕刻 → 生产重拓扑 → UV/烘焙」。
- **建模方法**：程序脚本只负责自动化操作、比例参数化、数据检查、批处理与证据归档；人体/面部形态必须由专业基础网格 + 人工雕刻产生。
- **Skills**：重建为 14 个带明确输入/输出/工具/步骤/验收/失败处理的执行契约，并新增「基础人体模型选择与生成」职责。
- **质量门禁**：8 类检查每项必须有证据图、自动结果、人工验收结论与 PASS/FAIL；样板人物未通过视觉验收前禁止进入服装/批量生产。

## 4. 保留与不覆盖
- 不修改、不删除 `CHR_001_RUN2`、`CHR_002_RUN`、`CHR_003_RUN` 及任何历史渲染/报告。
- 现有 14 个 Skills 原文备份至 `backup/skills_v1/` 后再升级；历史提交保留在 Git 中。
