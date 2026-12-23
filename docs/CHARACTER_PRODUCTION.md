# 通用电影级写实人物生产系统

## 当前范围
本阶段为 WorkBuddy 建立人物生产专业知识、Blender 工程脚手架、自动化验收与标准工作流。它是生产框架，不是自动雕刻器；电影级人体、面部、服装和毛发仍需视觉审查，部分步骤可能需要人工雕刻、重拓扑、梳理毛发或权重修正。

## 新增能力
- Skills：人物生产总控、人体解剖、面部雕刻、拓扑/UV、服装/头发、Look Development、质量审计。
- Scripts：创建人物工程目录与集合；机器可读的工程质量检查；转台动画；基础姿态测试。
- Workflow：从角色规格、身份设计、Blockout 到高模、重拓扑、Lookdev、Rig、动作测试和交付。

## 本地安装
1. 将仓库克隆到本地，例如 `D:\AI\AI`。
2. 在仓库根目录运行：
   `powershell -ExecutionPolicy Bypass -File .\scripts\windows\install_workbuddy_character_skills.ps1`
3. WorkBuddy 刷新/重启后确认新增 7 个 Skill。
4. 使用 Blender 绝对路径执行脚本。人物工程脚手架命令示例：
   ```powershell
   & "C:\Program Files\Blender Foundation\Blender 5.0\blender.exe" --background --factory-startup --python .\blender\scripts\create_character_project.py -- --name CHR_001 --output "D:\AI_Studio\characters\CHR_001"
   ```
5. 脚手架只创建可编辑项目结构、比例参考、摄影棚相机灯光和规格文件，不会伪装成已完成的人体模型。

## 自动化验收
在保存后的工程上执行：
```powershell
& "C:\Program Files\Blender Foundation\Blender 5.0\blender.exe" --background "D:\AI_Studio\characters\CHR_001\project\CHR_001_master.blend" --python .\blender\scripts\validate_character_asset.py -- --output "D:\AI_Studio\characters\CHR_001\reports"
```
退出码 0 表示机器检查没有 Blocker/Major；退出码 2 表示存在需要处理的机器检查失败。它不会自动判断面部是否好看、拓扑流向是否专业或动画是否具有表演质量，这些需要按工作流做视觉验收。

## 重要边界
- 不包含未经许可的商业人体扫描、付费模型或第三方资产。
- 不将基础几何体或自动生成的 mannequin 标记为 photorealistic hero character。
- 不自动覆盖已有目录；脚本创建项目时要求输出目录不存在。
- 8GB VRAM 下先使用低采样、低分辨率和分层渲染，再逐步提高质量。
