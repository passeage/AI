# Codex 与 WorkBuddy 宿主平台

## Codex
用户使用 Codex 独立桌面应用。Codex 是 MCP Host / AI Agent，不是某一个 MCP Server。此前配置中出现过 Node REPL / CUA REPL 项，但在 WorkBuddy 配置里曾标记为 disabled；不要把它们误记为已运行服务。

## WorkBuddy
用户使用 WorkBuddy 桌面端 5.x，Node.js 24.x。曾配置 Surehand AE、ChatCut Desktop、Photoshop MCP 等服务。WorkBuddy 自身的历史 MCP 配置项也曾处于 disabled。

## 管理原则
- 分别维护 Codex 与 WorkBuddy 的 MCP Host 配置。
- 对每个服务标注 enabled / disabled、启动命令、工作目录和依赖版本。
- 不要复制整个个人配置文件到仓库；仅维护脱敏模板。
- 同一 MCP 同时接入多个 Host 时，分别验证连接，不默认认为配置可互换。
