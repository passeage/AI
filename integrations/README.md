# MCP 与软件集成目录

这里集中管理曾经使用、安装、配置或调研过的 MCP / 自动化连接。状态以 `STATUS_REGISTER.md` 为准，严禁把“看过教程/讨论过”写成“已安装”。

## 分类

| 分类 | 目标软件/系统 | 目录 | 状态摘要 |
|---|---|---|---|
| Adobe 视频后期 | After Effects | [adobe/after-effects](adobe/after-effects/README.md) | Surehand AE MCP 已配置；需逐项验证桥接 |
| Adobe 图像 | Photoshop | [adobe/photoshop](adobe/photoshop/README.md) | Photoshop MCP 已安装配置；曾遇到 UXP 连接问题 |
| Adobe 平面设计 | Illustrator | [adobe/illustrator](adobe/illustrator/README.md) | 调研过候选方案，未确认安装 |
| 桌面剪辑 | ChatCut Desktop | [chatcut](chatcut/README.md) | WorkBuddy 配置中存在 MCP 项，运行状态待复测 |
| 视频程序化制作 | Remotion | [remotion](remotion/README.md) | Remotion 已安装并可调用；具体 MCP/Skill 版本待盘点 |
| 三维制作 | Blender | [blender](blender/README.md) | 作为本仓库核心集成目标；MCP 方案待验证 |
| Agent 平台 | Codex / WorkBuddy | [agents](agents/README.md) | 两者作为主要自动化入口；历史配置中有禁用项 |

## 重要约定

- 配置样例只放占位符，不提交真实密钥、Token、私有路径或个人配置文件。
- 每个 MCP 记录：官方来源、版本、启动方式、宿主、目标软件、权限范围、已验证功能、已知问题、回滚方式。
- 先检查当前配置和服务是否存在，再安装；禁止重复安装同一 MCP。
- 一个 MCP 可被多个宿主使用，但需分别验证 Codex 与 WorkBuddy 的传输协议和配置格式。
