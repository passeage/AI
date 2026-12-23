---
name: skin-pbr
description: 皮肤 PBR 材质：受限 SSS、粗糙度变化、皮肤微细节与多灯光 Lookdev。
---
# skin-pbr

## 定位与硬约束
消除塑料感与蜡感，使皮肤在中性棚拍、三分之四与轮廓光下均可信。

> **禁止**：不得用 loft/tube/sphere 等程序化几何拼接冒充专业人体建模；不得把 MPFB 默认生成模型或任何未雕刻基础网格标记为电影级成品。程序脚本只负责自动化操作、数据检查、批处理和证据归档。

## 输入
UV 与烘焙贴图、真实皮肤参考、色彩管理设置（AgX）。

## 输出
皮肤/眼睛/唇/睫毛材质节点与贴图清单、材质球与多灯光测试图、人工材质验收结论。

## 使用工具（已在本机 Blender 5.0 实测）
Blender 5.0 Principled BSDF（Subsurface Weight/Radius、Roughness、Sheen）、Cycles、AgX；MPFB 自带 `makeskin.json`/`enhanced_skin.json` 与 CC0 纹理，或 CC0 `makehuman_system_assets` 皮肤包。

## 执行步骤
1. 校准真实尺度与基础肤色 → 2. 设置受限 SSS（避免蜡感/过橙）→ 3. 接入毛孔/皮纹/粗糙度变化贴图 → 4. 眼球分层（巩膜/虹膜/瞳孔/角膜）→ 5. 中性/3/4/轮廓光三套测试 → 6. 人工签字。

## 验收标准
高光不剪切、暗部不死黑、无塑料/蜡感，近景皮肤微细节尺度正确；人工 PASS。

## 失败处理
塑料感、SSS 过度或贴图尺度错误 → 回归材质节点与 UV 密度调整，禁止用纯色节点冒充皮肤。
