---
name: uv-baking
description: UV 展开与贴图烘焙：接缝规划、texel 密度与法线/AO/位移烘焙校验。
---
# uv-baking

## 定位与硬约束
为 PBR 材质提供无意外重叠、接缝可控的 UV 与可靠烘焙贴图。

> **禁止**：不得用 loft/tube/sphere 等程序化几何拼接冒充专业人体建模；不得把 MPFB 默认生成模型或任何未雕刻基础网格标记为电影级成品。程序脚本只负责自动化操作、数据检查、批处理和证据归档。

## 输入
生产级重拓扑网格、高模源、烘焙目标分辨率与渲染预算。

## 输出
UV 布局检查图、烘焙贴图（法线/AO/位移/曲率）、烘焙报告与 `validate_character_quality.py` UV 检测 JSON。

## 使用工具（已在本机 Blender 5.0 实测）
Blender 5.0 UV Editor、Smart UV Project / 手工接缝与 Unwrap、Cycles Bake、UDIM 可选；`validate_character_quality.py`（UV 越界/重叠 SAT 检测，区分镜像堆叠）。

## 执行步骤
1. 规划低可见接缝 → 2. 展开并统一 texel 密度 → 3. 运行 UV 机器检测并修复意外重叠 → 4. 设置 cage/ray-distance 烘焙法线/AO/位移 → 5. 掠射光与接缝检查 → 6. 贴图路径打包或相对路径归档。

## 验收标准
UV 0 越界、0 意外重叠（有意镜像/堆叠已登记）；烘焙无接缝/翻转法线；外部图像 0 缺失；人工 PASS。

## 失败处理
UV 重叠或烘焙接缝明显 → 重新规划接缝并重烘，不得以自动 Smart UV 结果直接放行。
