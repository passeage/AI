# 工作流目录索引

本仓库工作流按制作阶段分类，目标是让 WorkBuddy 按步骤执行并交付可编辑工程。

| 类别 | 工作流 | 适用任务 |
|---|---|---|
| 历史重建 | [historical-reconstruction](historical-reconstruction/WORKFLOW.md) | 历史人物、建筑、服饰、器物和场景复原 |
| 电影动画 | [cinematic-animation](cinematic-animation/WORKFLOW.md) | 镜头脚本、调度、Blocking、动画精修和渲染 |
| 人物资产 | [character-production](character-production/WORKFLOW.md) | 三视图、建模、材质、绑定、表情和动作测试 |
| **电影级写实人物** | [photorealistic-character](photorealistic-character/WORKFLOW.md) | 通用人物设计、写实建模、拓扑、服装、毛发、绑定与验收 |
| 视频后期 | [video-post-production](video-post-production/WORKFLOW.md) | Blender → AE / Photoshop / Remotion |

## 关联软件
- Blender：三维资产、场景、动画和渲染。
- After Effects：合成、粒子、光效、转场和动态图形。
- Photoshop：贴图、海报、抠图和静帧修饰。
- Remotion：参数化字幕、信息图、批量合成。
- ChatCut：桌面剪辑，具体能力以实际连接器为准。

## 工作流规则
每个工作流应包含输入、前置依赖、执行步骤、质量检查、输出物和失败回退。不要把单纯的软件清单当作工作流。
