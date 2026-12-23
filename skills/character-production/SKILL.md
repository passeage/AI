---
name: character-production
description: WorkBuddy 总控：以合规高质量基础人体为起点的电影级写实人物生产与门禁编排。
---
# character-production

## 定位与硬约束
统筹 13 个专业 Skills、单一角色规格、阶段检查点与人工视觉门禁；只有 Stage 2–9 全部 PASS 才允许标记电影级成品。

> **禁止**：不得用 loft/tube/sphere 等程序化几何拼接冒充专业人体建模；不得把 MPFB 默认生成模型或任何未雕刻基础网格标记为电影级成品。程序脚本只负责自动化操作、数据检查、批处理和证据归档。

## 输入
角色简报、目标镜头距离、许可来源表、硬件预算（Blender 5.0 / RTX A4000 8GB / 64GB RAM）。

## 输出
character_spec.md、asset_manifest.json、阶段检查点 .blend、证据图、acceptance_report.md、known_issues.md。

## 使用工具（已在本机 Blender 5.0 实测）
WorkBuddy 任务编排；`create_character_project.py`；`validate_character_asset.py`；`validate_character_quality.py`；`render_character_turntable.py`。

## 执行步骤
1. 建立角色规格与许可台账 → 2. 调用 base-mesh-generation 选定基础人体 → 3. 逐阶段执行并保存检查点 → 4. 每阶段运行机器审计 + 要求人工视觉签字 → 5. 未通过则记录 known_issues 并回退到对应阶段，不扩大批量生产。

## 验收标准
所有必需阶段具备证据图、自动检查结果、人工 PASS/FAIL 结论；0 未关闭 BLOCKER/MAJOR；样板视觉验收通过前禁止批量生产。

## 失败处理
任一人工门禁 FAIL 立即停止进入下一阶段；保留失败版本与证据，输出整改清单。
