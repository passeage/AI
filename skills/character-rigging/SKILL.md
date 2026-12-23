---
name: character-rigging
description: 专业角色绑定：骨架、控制层、蒙皮权重与关键区域人工修正。
---
# character-rigging

## 定位与硬约束
以 MPFB 内置 rig 或 Rigify 为起点，权重必须经人工绘制与极端姿态修正；仅有 Armature 修改器不构成通过。

> **禁止**：不得用 loft/tube/sphere 等程序化几何拼接冒充专业人体建模；不得把 MPFB 默认生成模型或任何未雕刻基础网格标记为电影级成品。程序脚本只负责自动化操作、数据检查、批处理和证据归档。

## 输入
通过拓扑与 UV 门禁的生产网格、关节位置、未绑定检查点。

## 输出
deform 骨架 + 控制层、顶点组权重、8 姿态诊断动作与渲染、`validate_character_quality.py` 权重报告、人工签字。

## 使用工具（已在本机 Blender 5.0 实测）
MPFB `add_builtin_rig`（default / game_engine / mixamo / rigify，163 骨）；Blender 5.0 Rigify（进程内启用）；权重绘制、Data Transfer、直接权重 API。

## 执行步骤
1. 选用并记录 rig 方案 → 2. 初始自动权重 → 3. 人工修正肩腋/肘/腕/髋/膝/腰权重 → 4. 执行 8 姿态诊断（T/A/Arms_Up/Arms_Forward/Elbow_Bend/Deep_Squat/Single_Leg_Lift/Torso_Twist）→ 5. 渲染姿态对照并人工复核。

## 验收标准
0 未绑定顶点、权重归一化、0 异常权重；8 姿态无严重塌陷/撕裂/穿插，人工 PASS。

## 失败处理
任一极值姿态出现肩腋塌陷、糖果包装扭转或服装穿插 → 返回权重修正，不得放行。
