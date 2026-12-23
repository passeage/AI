---
name: base-mesh-generation
description: 基础人体模型选择与生成：MPFB2 与 Blender Studio CC0 写实基础网格的选型、许可核验与比例参数化。
---
# base-mesh-generation

## 定位与硬约束
确立人物几何起点。优先复用合规高质量基础人体，而不是从零用代码拼人体。

> **禁止**：不得用 loft/tube/sphere 等程序化几何拼接冒充专业人体建模；不得把 MPFB 默认生成模型或任何未雕刻基础网格标记为电影级成品。程序脚本只负责自动化操作、数据检查、批处理和证据归档。

## 输入
角色性别/年龄/身高/体型/族裔参数、许可要求、Blender 5.0 兼容要求。

## 输出
已核验许可的来源记录、基础人体 .blend（含拓扑/UV/比例测量）、MPFB 参数与形态目标清单、导入日志。

## 使用工具（已在本机 Blender 5.0 实测）
MPFB2 v2.0.18（GPLv3 代码 / CC0 核心资产，隔离扩展目录 `third_party/mpfb_extensions`）；Blender Studio Human Base Meshes v1.4.1 CC0（`third_party/human-base-meshes-bundle-v1.4.1/`）。

## 执行步骤
1. 核对来源与许可证（MPFB LICENSE.md / 官方包 SHA256）→ 2. 用 `HumanService.create_human()` 生成或用 `bpy.data.libraries.load` 导入 `GEO-body_male_realistic`/`GEO-head_sculpting_realistic` → 3. 用 1477 个 `.target.gz` 或比例参数调整身高体型 → 4. 记录四边面比例、UV、真实尺度、解剖 landmark 测量 → 5. 保存未修改基础网格检查点。

## 验收标准
许可明确可追溯；四边面主体 ≥ 98%；UV 存在；真实尺度与规格一致；无程序化拼接痕迹；人体比例与解剖 landmark 经人工审查 PASS。

## 失败处理
许可不明、拓扑不合格、比例错误或明显拼接感 → 更换基础模型或重调参数，不得直接进入雕刻。
