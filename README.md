# AI Blender Cinematic Studio

面向 Windows 的 AI 驱动 Blender 电影级三维制作工作站。以可编辑的 Blender 原生工程、Python 自动化脚本、可复用 Skills 和标准化制作流程为核心，当前总控目标为 **WorkBuddy**，用于场景、人物、材质、灯光、动画、镜头与渲染。

> 基础版本按 Windows 11 + NVIDIA RTX A4000 Laptop 8GB VRAM 的使用场景设计。优先保证建模和低分辨率预览稳定；复杂场景的高分辨率 Cycles 最终渲染需逐镜头测试显存。

## 快速入口
- [Windows 安装指南](INSTALL.md)
- [MCP 与软件集成总览](integrations/README.md)
- [历史 MCP 状态台账](integrations/STATUS_REGISTER.md)
- [Skills 技能目录](skills/README.md)
- [工作流目录](workflows/README.md)
- [工作站架构](docs/ARCHITECTURE.md)
- [制作与交付标准](docs/DELIVERY_STANDARD.md)
- [通用电影级写实人物生产系统](docs/CHARACTER_PRODUCTION.md)
- [资产许可规范](docs/ASSET_LICENSING.md)
- [8GB 显存策略](blender/presets/README.md)

## 当前实施状态
- WorkBuddy 5.13.2 可执行本地 Python / PowerShell 与 Blender 后台脚本。
- Blender 5.0.0 已通过场景构建、Cycles OptiX GPU 探针、工程重开和预览渲染测试。
- 通用电影级写实人物生产 Skills、脚本和工作流已归档；尚待安装到本机 WorkBuddy 并以真实人物资产完成端到端验收。
- AE / PS / Remotion / Premiere 等集成状态以 [状态台账](integrations/STATUS_REGISTER.md) 为准。

## 设计原则
1. 工程可编辑：交付 .blend、对象、材质节点、骨骼、关键帧、相机、灯光和源脚本，不把 MP4 当作唯一成果。
2. 可重复执行：脚本使用明确命名，不随意删除或覆盖用户数据。
3. 先验证再集成：第三方 MCP / 插件需核对维护状态、Blender 版本兼容性和许可证。
4. 安全默认：不提交密钥、不自动上传素材、不静默安装未知可执行文件。
5. 状态准确：已安装、已配置、已验证、已调研候选分开登记。

## 目录
- blender：脚本与渲染预设
- skills：WorkBuddy 技能规范
- workflows：人物、场景、电影动画和后期工作流
- integrations：WorkBuddy / Adobe / ChatCut / Remotion / Blender 集成与状态
- scripts/windows：环境检查与 WorkBuddy Skill 安装脚本
- docs：架构、许可和交付规范
