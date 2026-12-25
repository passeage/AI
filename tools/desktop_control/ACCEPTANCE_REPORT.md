# WorkBuddy 桌面 GUI 控制能力 — 验收报告

- 时间：2026-12-25 16:59–17:54
- 环境：Windows 11 / WorkBuddy 5.13.2 / Blender 5.0.0 / 3840×2160 物理桌面
- 结论：**PASS —— WorkBuddy 已具备真实桌面截图、鼠标、键盘与窗口交互能力，可可靠操作 Blender 5.0；可复用至 Photoshop / Illustrator / After Effects。**

## 1. 使用的工具与 MCP
| 项目 | 名称与位置 | 状态 |
|---|---|---|
| MCP 服务 | `cua_repl`（`@oai/cua-repl` v0.1.9），`D:\WindowsApps\OpenAI.Codex_26.1218.6710.0_x64__2p2nqsd0c76g0\app\resources\cua_node\bin\` | 已验证并写入 `~/.workbuddy/mcp.json`（启用） |
| 后台驱动 | `D:\AI_Studio\AI\tools\desktop_control\cua_driver.py` | 当前会话直接可用（无需重启 WorkBuddy） |
| Skill | `skills/desktop-control/SKILL.md` → `~/.workbuddy/skills/desktop-control` | 已安装 |
| 禁用项核查 | `node_repl` / `cua_repl` 原指向旧版 Codex `26.1201.5006.0`（路径失效）；新版 `26.1218.6710.0` 中 `node_repl.exe`、`@oai/cua-repl` 均存在 | `cua_repl` 已修复启用；`node_repl` 保留禁用 |

## 2. 真实能力测试证据（不修改人物模型）
| # | 测试 | 结果 | 证据 |
|---|---|---|---|
| 1 | 获取桌面截图 | PASS：3840×2160 真实桌面 JPEG | `evidence/01_desktop_before.png`、`02_shot_before.png` |
| 2 | 识别 Blender 窗口 | PASS：标题 `CHR_FACE_GUI_TASK [...] - Blender 5.0.0`，Outliner 见 `CHR_SAMPLE_BaseMesh` 与 3 个官方参考资产，属性面板见 `REF_CC0_OfficialEyelashes` 变换 | `evidence/02_shot_before.png` |
| 3 | 激活 Blender 窗口 | PASS：Blender 前景最大化，CUA 点击「文件」菜单成功 | `evidence/03_click_file_menu.png` |
| 4 | 安全鼠标点击 | PASS：`cua.desktop.click([80,92])` 打开「文件」菜单（新建/打开/保存/导入/导出等） | `evidence/03_click_file_menu.png` |
| 5 | 键盘输入测试文本 | PASS：F3 + `paste("CUA_TEST")` 在 Blender 搜索框显示 `CUA_TEST` 与「未找到结果」 | `evidence/05_f3_paste.png` |
| 6 | 界面变化识别 | PASS：视觉检查确认菜单弹出与搜索框文本，日志 `logs/cua_04.jsonl` | 同上 + 日志 |
| 7 | 二次截图与工程保护 | PASS：`07_shot_final.png`；`CHR_FACE_GUI_TASK.blend` SHA256 前后均为 `1573c2a1e5412fd393985627bad75dc2708e1397ce2d09f4f1a791fe3dd112fc` | `07_shot_final.png` |

## 3. 关键配置与踩坑
- `cua_repl` MCP 服务本身可直接启动并返回 `initialize`/`tools/list`（`js` 工具），但首次 `cua.getState()` 需设置 `NODE_REPL_NODE_MODULE_DIRS`、`NODE_REPL_TRUSTED_CODE_PATHS`、`NODE_REPL_TRUSTED_RPC_ENABLED=1`、`NODE_REPL_LAZY_TRUSTED_WORKER=1`，否则报 `Trusted RPC package must resolve within a configured trusted module directory: @oai/sky/service`。
- CUA 坐标基于最新桌面截图物理像素；**同会话点击前必须 `getScreenshot()`**，否则报 `Take a desktop screenshot before clicking within its bounds`。
- Blender 自定义 UI 中 `typeText` 未进入搜索框，改用 `paste("CUA_TEST")` 成功（会替换剪贴板）。
- `cua_repl` 首次调用必须仅执行 `await cua.getState();` 一次。
- PowerShell `Add-Type` 被安全策略拦截，窗口发现/激活改用 `Get-Process` + CUA 点击，无需编译 .NET。

## 4. 结论与复用
- **Blender 5.0 可靠性**：已实测截图、窗口识别、安全点击、文本输入与界面变化识别；具备进入 GUI 雕刻阶段的操作基础。注意：鼠标坐标需逐轮以截图为基准，复杂雕刻仍需分批小步操作与每步视觉复核。
- **跨软件复用**：`cua.desktop` 为 Windows 原生桌面接口，不依赖 Blender，可直接复用于 Photoshop、Illustrator、After Effects、Premiere Pro 等 GUI 软件。
- **生效说明**：`~/.workbuddy/mcp.json` 已更新并备份；WorkBuddy 重启后 `cua_repl` 进入会话工具目录；当前会话用 `cua_driver.py` 后台驱动即可。
- **下一步**：恢复 `CHR_FACE_GUI_TASK` 的眼部重建任务，使用本桌面控制能力在 GUI 中按 `GUI_SCULPT_TASKS.md` 执行并检查点保存。
