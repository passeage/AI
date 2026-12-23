---
name: facial-expressions
description: 面部表情系统：Shape Keys / 面部骨骼、blink / smile / frown / jaw open / speech 与组合测试。
---
# facial-expressions

## 定位与硬约束
保证表情不破坏身份锚点、不产生眼睑咬合与唇部穿插。

> **禁止**：不得用 loft/tube/sphere 等程序化几何拼接冒充专业人体建模；不得把 MPFB 默认生成模型或任何未雕刻基础网格标记为电影级成品。程序脚本只负责自动化操作、数据检查、批处理和证据归档。

## 输入
面部生产网格与五官结构、表情清单与对白需求。

## 输出
表情 Shape Keys 或面部控制 rig、表情对照图、组合表情测试报告、人工签字。

## 使用工具（已在本机 Blender 5.0 实测）
Blender 5.0 Shape Keys、Drivers、骨架约束；MPFB 表情目标仅作初始参考。

## 执行步骤
1. 建立 Basis 与中性态 → 2. 逐个制作 blink / smile / frown / jaw open / speech 形状 → 3. 测试组合表情 → 4. 近景渲染与人工复核。

## 验收标准
眼睑贴合、唇闭合正常、身份锚点稳定、组合无穿插；人工 PASS。

## 失败处理
表情塌缩、眼皮穿模或口型不可读 → 重做局部形状键与权重。
