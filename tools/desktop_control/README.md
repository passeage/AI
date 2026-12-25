# WorkBuddy Windows 桌面控制工具（已实测）

## 组成
- **MCP 服务**：`cua_repl`（`@oai/cua-repl` v0.1.9，来自本机 Codex 26.1218.6710.0 内置 `cua_node` 运行时，非第三方下载；代码许可随 Codex 安装包）。
- **后台驱动**：`cua_driver.py`（以 stdio 协议启动同一 MCP 服务，当前会话无需重启 WorkBuddy 即可使用）。
- **Skill**：`skills/desktop-control/SKILL.md`（已安装到 `~/.workbuddy/skills/desktop-control`）。
- **配置备份**：`backup/mcp.json.bak-20261225`（SHA256 `de978b7aaa71187d717cd9a80b128804a76d68ae998265d442738c30c8f0af8b`）。

## 安装与配置
`~/.workbuddy/mcp.json` 中 `cua_repl` 条目已更新为：
- command: `D:\WindowsApps\OpenAI.Codex_26.1218.6710.0_x64__2p2nqsd0c76g0\app\resources\cua_node\bin\node.exe`
- args: `...\node_modules\@oai\cua-repl\bin\cua-repl.mjs`
- env: `CUA_REPL_NODE_REPL_PATH`、`CUA_REPL_ENABLED_SURFACES=computer`、`OAI_SKY_WINDOWS_API=windows_desktop`、`NODE_REPL_NODE_MODULE_DIRS`、`NODE_REPL_TRUSTED_CODE_PATHS`、`NODE_REPL_TRUSTED_RPC_ENABLED=1`、`NODE_REPL_LAZY_TRUSTED_WORKER=1`
- **需重启 WorkBuddy 后 `cua_repl` 才出现在会话工具目录**；当前会话可直接通过 `cua_driver.py` 后台调用。

## 快速使用
```bash
python D:/AI_Studio/AI/tools/desktop_control/cua_driver.py \
  --steps D:/AI_Studio/AI/tools/desktop_control/steps_03_interaction.json \
  --out-dir D:/AI_Studio/AI/tools/desktop_control/evidence \
  --log D:/AI_Studio/AI/tools/desktop_control/logs/cua_04.jsonl
```
关键规则：新会话首次调用 `await cua.getState();`；点击前必须同会话 `await cua.desktop.getScreenshot();`；Blender 文本输入优先 `paste()`。

## 实测能力
- 截图：3840×2160 物理像素 JPEG，实测通过。
- 窗口识别：Blender 5.0 前景窗口标题与 Outliner/属性面板可见，实测通过。
- 鼠标：点击「文件」菜单弹出菜单，实测通过。
- 键盘：F3 + `paste("CUA_TEST")` 在 Blender 搜索框显示 `CUA_TEST`，实测通过。
- 保护：测试前后 `CHR_FACE_GUI_TASK.blend` SHA256 均为 `1573c2a1e5412fd393985627bad75dc2708e1397ce2d09f4f1a791fe3dd112fc`，未修改模型。

## 隐私说明
`01_desktop_before.png` 为切换窗口前的全桌面截图，包含其他窗口内容，**仅本地保留、不提交 GitHub**；归档至仓库的 `02_shot_before.png`、`03_click_file_menu.png`、`05_f3_paste.png`、`07_shot_final.png` 仅包含 Blender 前景窗口与任务栏，无私人聊天内容。
