---
name: topology-retopology
description: 面部与身体重拓扑：保留高模源，构建变形友好的四边面生产网格。
---
# topology-retopology

## 定位与硬约束
为绑定与表情提供可控变形环线，不以 QuadriFlow 自动结果直接替代人工环线审校。

> **禁止**：不得用 loft/tube/sphere 等程序化几何拼接冒充专业人体建模；不得把 MPFB 默认生成模型或任何未雕刻基础网格标记为电影级成品。程序脚本只负责自动化操作、数据检查、批处理和证据归档。

## 输入
已通过视觉验收的高模源、动画/表情需求、镜头密度预算。

## 输出
生产网格 .blend、线框拓扑检查图（眼周/口周/肩/肘/髋/膝）、非流形/退化机器报告、人工拓扑签字。

## 使用工具（已在本机 Blender 5.0 实测）
Blender 5.0 QuadriFlow Remesh、Voxel Remesh、Decimate、Shrinkwrap、手工环线编辑；`validate_character_asset.py` / `validate_character_quality.py`。

## 执行步骤
1. 保留高模源 → 2. 生成四边面生产网格 → 3. 人工布置眼周/口周同心环线与关节支撑环线 → 4. Shrinkwrap 贴合高模 → 5. 机器检查非流形/退化/散点 → 6. 弯曲测试与线框截图。

## 验收标准
0 非流形/退化/散点；眼口关节环线经人工确认；细分后轮廓与高模一致；人工 PASS。

## 失败处理
拓扑流向混乱、极点位于高可见/高变形区或机器检查 MAJOR → 重做局部环线。
