---
name: desktop-control
description: Windows 11 desktop GUI control for WorkBuddy via verified @oai/cua-repl MCP (screenshot, mouse, keyboard, window interaction) with project-file protection and evidence archiving.
---
# Desktop Control — WorkBuddy Windows GUI 操作

## 定位与硬约束
统一桌面操作规范，使 WorkBuddy 能真实操作 Windows 桌面软件（Blender 5.0、Photoshop、Illustrator、After Effects 等）的鼠标、键盘、窗口与截图。
- **优先专用接口**：若目标软件已有 MCP/CLI/API，优先使用；仅当必须 GUI 交互时启用本 Skill。
- **工程文件保护**：操作前记录目标 `.blend/.psd/.aep` 的 SHA256；禁止在测试/探索步骤中覆盖或保存未确认工程；每一步保留截图证据。
- **不得伪造**：任何「点击/输入/验收」必须有前后截图与可验证的界面变化；工具失败必须如实报告。

## 输入
- 目标窗口名称或 PID、操作目的、允许的安全交互区域清单、受保护工程路径及 SHA256。

## 输出
- 操作日志 `tools/desktop_control/logs/*.jsonl`、前后截图 `tools/desktop_control/evidence/*.png`、界面变化结论、受保护文件 SHA256 复核结果。

## 使用工具（本机已实测）
- **MCP**：`cua_repl`（`@oai/cua-repl` v0.1.9，Codex 26.1218.6710.0 内置，stdio `js` 工具，暴露 `cua.desktop`：`getScreenshot()` / `click([x,y])` / `move` / `drag` / `scroll` / `pressKey` / `typeText` / `paste`）。配置见 `~/.workbuddy/mcp.json`（原始备份 `tools/desktop_control/backup/mcp.json.bak-20261225`）。**修改 MCP 配置后需重启 WorkBuddy 才会在会话工具目录生效。**
- **后台驱动（当前会话即可用，无需重启）**：`python D:\AI_Studio\AI\tools\desktop_control\cua_driver.py --steps <steps.json> --out-dir <evidence> --log <log.jsonl>`，复用同一 MCP stdio 协议与环境变量，支持多步持久会话。
- **窗口发现/激活**：PowerShell `Get-Process` 读取 PID 与 `MainWindowTitle`；`Start-Process` 启动 GUI；必要时用 CUA 点击任务栏或窗口标题栏激活（CUA `windows_desktop` 不提供 `listWindows()`/`getApp()`，需用 Win32 或截图识别窗口）。

## 执行步骤
1. **前置检查**：记录受保护工程 SHA256；确认目标软件进程、窗口标题与分辨率（CUA 坐标为物理像素，3840×2160）。
2. **同会话先截图**：每次新会话的第一次 `js` 调用必须是 `await cua.getState();`；随后**在任何点击前**必须调用 `await cua.desktop.getScreenshot();` 建立坐标基准（否则报 "Take a desktop screenshot before clicking within its bounds"）。
3. **窗口识别与激活**：从截图识别窗口位置/标题，必要时点击标题栏或安全空白区激活。
4. **鼠标操作**：`await cua.desktop.click([x, y], { mouseButton: "left" });`；坐标来自最近一次截图；仅在白名单安全区域操作（菜单、标题栏、空白面板），避开画布/模型区域与删除/覆盖按钮。
5. **键盘操作**：`pressKey("Escape")` / `pressKey("F3")`；**Blender 自定义 UI 输入文本用 `paste("TEXT")` 更可靠**（`typeText` 在 Blender F3 搜索框实测未生效，`paste` 已实测生效）；粘贴会替换 Windows 剪贴板。
6. **结果验证**：操作后 `getScreenshot()` 并用视觉检查确认界面变化；记录证据路径。
7. **退出清理**：`Escape` 关闭临时菜单/弹窗；再次截图确认无残留对话框；复核受保护工程 SHA256 未变。

## 验收标准
- 截图为非零字节且可见目标窗口；点击/输入后有可识别的界面变化；受保护工程 SHA256 前后一致；日志与截图归档完整；无异常弹窗或误操作。

## 失败处理
- `Trusted RPC package must resolve...` → 必须设置 `NODE_REPL_NODE_MODULE_DIRS`、`NODE_REPL_TRUSTED_CODE_PATHS`、`NODE_REPL_TRUSTED_RPC_ENABLED=1`、`NODE_REPL_LAZY_TRUSTED_WORKER=1`（已在 `cua_driver.py` 与 mcp.json 中配置）。
- `Take a desktop screenshot before clicking` → 同会话先 `getScreenshot()`。
- 文本未进入 Blender 搜索框 → 改用 `paste()` 并等待 500–700 ms。
- 超时/内核崩溃 → 重启 `cua_driver.py` 会话，重新 `getState()` + `getScreenshot()`；保留失败日志。
- 任何误触风险 → 立即 `Escape`，停止操作并报告，不继续尝试。

## 工程保护与日志
- 严禁在验收/探索阶段执行 Ctrl+S；需保存时另存新版本文件名并先备份。
- 每次操作生成一个 `steps_*.json`、一个 `logs/cua_*.jsonl` 及对应 `evidence/*.png`，便于回退与审计。
