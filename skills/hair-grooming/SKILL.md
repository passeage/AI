---
name: hair-grooming
description: 头发 Grooming：发际线、主发团、次发束与 flyaway 的专业梳理。
---
# hair-grooming

## 定位与硬约束
在面部样板通过后才启用；禁止头盔式单块发片或刚性条带冒充头发。

> **禁止**：不得用 loft/tube/sphere 等程序化几何拼接冒充专业人体建模；不得把 MPFB 默认生成模型或任何未雕刻基础网格标记为电影级成品。程序脚本只负责自动化操作、数据检查、批处理和证据归档。

## 输入
头部高模/生产网格、发际线与发型设计、许可记录。

## 输出
Hair Curves / 发片工程、发际线检查图、背光与运动碰撞检查图。

## 使用工具（已在本机 Blender 5.0 实测）
Blender 5.0 Hair Curves、Geometry Nodes、Sculpt/Comb 笔刷、Principled Hair BSDF；CharMorph 发型库为待实测备选。

## 执行步骤
1. 定义发际线与生长方向 → 2. 主发团轮廓 → 3. 次发束与 flyaway → 4. 背光/深浅背景轮廓检查 → 5. 运动碰撞检查与人工签字。

## 验收标准
发际线自然、轮廓分层可读、与面部/肩部无明显穿插；人工 PASS。

## 失败处理
头盔感、发片穿模或无法跟随变形 → 重新梳理。
