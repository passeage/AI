# 历史 MCP / 自动化工具状态台账

本台账根据此前对话中用户实际报告的安装、配置和使用情况整理。状态不是对当前电脑实时扫描的结果；需要在本机复测的项目明确标注为“待复测”。

## A. 已安装 / 已配置过

| 工具 | 目标 | 已知事实 | 当前登记状态 |
|---|---|---|---|
| Surehand AE MCP | After Effects 2025 | WorkBuddy MCP 配置中存在 Surehand AE 服务；此前用户明确表示 AE MCP 已安装并连接 WorkBuddy | 已配置；端到端功能待复测 |
| AE Motion Designer Skill | After Effects 动效 | 曾明确要求安装/使用该 Skill | 已纳入工作站技能体系；本机文件版本待盘点 |
| ChatCut Desktop MCP | ChatCut Desktop | WorkBuddy 配置中存在 `chatcut-mcp.cmd` 项 | 已配置过；运行状态待复测 |
| Photoshop MCP `@alisaitteke/photoshop-mcp@1.7.38` | Photoshop 27.5.0 / 2026 | 用户报告已安装，使用 npx offline 方式配置；曾遇到 UXP unable to connect | 已安装配置；UXP 桥接问题待排查 |
| Remotion | 程序化视频 | 用户报告 Remotion 已安装并可调用 | 已安装 / 可调用；MCP 与 Skills 具体版本待盘点 |
| Codex Node REPL / CUA REPL | Codex 桌面自动化 | 曾出现在 WorkBuddy 配置中，但条目为 disabled | 历史配置存在；当前禁用/待复测 |
| WorkBuddy MCP 自身服务 | WorkBuddy | 曾出现在配置中且为 disabled | 历史配置存在；不视为已运行 |

## B. 调研过 / 候选方案，未确认安装

| 工具 | 目标 | 调研记录 |
|---|---|---|
| `ie3jp/illustrator-mcp-server` | Illustrator | 曾讨论其工具能力与 Windows 兼容性；未确认安装 |
| `zachshallbetter/adobe-mcp` | Illustrator / Photoshop / AE / PR / InDesign | 曾作为多 Adobe 软件候选讨论；未确认安装 |
| Adobe 官方 Illustrator MCP Beta | Illustrator | 曾讨论 Beta 方案；未确认开通或安装 |
| Remocn | Remotion 工作流辅助 | 曾调研；定位偏只读组件/规划，不能等同完整桌面控制 |
| Remotion MCP App | Remotion 项目生成 | 曾调研；宿主兼容性未验证 |
| Remotion MCP Server | Remotion 项目/音频/字幕自动化 | 曾调研；未确认本机安装 |
| `@remotion/mcp` | Remotion | 曾讨论旧方案；此前记录提示不建议继续采用旧版，需重新核验当前官方状态 |
| `ahujasid/mcp-for-blender` | Blender | 作为 Blender MCP 候选；未确认本机安装 |
| `kleer001/blender-mcp` | Blender | 作为 Blender MCP 候选；未确认本机安装 |

## C. 明确不应误记为 MCP 已安装

- ComfyUI：曾讨论本地/桌面端生成环境，但不能据此认定已经安装 ComfyUI MCP。
- Illustrator：有候选方案研究记录，无安装确认。
- Blender MCP：仓库集成目标，不代表当前电脑已安装或连接。
- Codex / WorkBuddy：属于 Agent 宿主与执行平台，不等同于某一个 MCP Server。

## D. 需要本机复测的重点

1. Surehand AE：服务是否启动、AE 2025 是否连接、创建合成/图层/关键帧/渲染等功能是否正常。
2. Photoshop MCP：Node 服务启动情况、PS 27.5.0 UXP Bridge 状态、基础图层读写与导出。
3. ChatCut：命令脚本路径、服务启动、剪辑项目读取与写入权限。
4. Remotion：当前项目依赖、可调用入口、预览/渲染脚本、是否存在独立 MCP Server。
5. Codex / WorkBuddy：逐一核对当前配置，区分 enabled、disabled、失效路径与重复服务。

## E. 安全要求

不得把用户完整 MCP 配置文件、访问令牌、API Key、私有本机绝对路径提交到仓库。仓库只保存脱敏模板与安装说明。
