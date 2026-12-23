---
name: character-quality-audit
description: 人物质量审计：机器结构检查 + 8 类人工视觉门禁，拒绝虚报 PASS。
---
# character-quality-audit

## 定位与硬约束
最终放行门禁。机器审计通过不等于电影级通过；每项必须附证据图、自动结果、人工结论与明确 PASS/FAIL。

> **禁止**：不得用 loft/tube/sphere 等程序化几何拼接冒充专业人体建模；不得把 MPFB 默认生成模型或任何未雕刻基础网格标记为电影级成品。程序脚本只负责自动化操作、数据检查、批处理和证据归档。

## 输入
已保存 .blend、全部渲染证据、脚本机器审计报告、character_spec.md。

## 输出
quality_validation_report.json/.md、8 类视觉验收表、acceptance_report.md、known_issues.md、PASS/FAIL 结论。

## 使用工具（已在本机 Blender 5.0 实测）
`validate_character_asset.py`、`validate_character_quality.py`、`render_character_turntable.py`（120 帧 + 5 视图 + 报告）、独立后台进程重开验证。

## 执行步骤
1. 新进程重开 .blend 并验证外部资源 → 2. 运行两个验证器 → 3. 逐项检查 8 类视觉证据（比例解剖/面部五官/拓扑 UV/皮肤材质/服装头发/绑定表情/动作极端姿态/最终渲染）→ 4. 人工逐项填 PASS/FAIL 与证据路径 → 5. 任一 FAIL 则总体 FAIL。

## 验收标准
8 类视觉检查全部人工 PASS + 机器 0 BLOCKER/MAJOR + 0 缺失外部资源 + 无未关闭问题。

## 失败处理
任一视觉项 FAIL 或机器 BLOCKER/MAJOR → 总体 FAIL，如实标记为 Blockout/未完成，禁止降低电影级标准。
