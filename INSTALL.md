# Windows 安装指南

## 基础环境
- Windows 11 64 位。
- Blender 官方稳定版；建议优先选用当前受支持的 LTS 版本，并核对 MCP 项目的版本要求。
- Git for Windows。
- NVIDIA Studio Driver（NVIDIA GPU 用户）。
- Node.js 仅在所选 MCP 服务需要时安装。已有 Node 24.x 可先保留，按具体项目依赖确认兼容性。
- Blender 自带 Python；不要把外部 Python 的包视为 Blender 内已安装。

## 获取项目
```powershell
git clone https://github.com/passeage/AI.git
cd AI
```

## 环境检查
```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\windows\check_environment.ps1
```
检查脚本只读取环境，不安装软件、不改系统设置。

## 生成可编辑示例场景
在 Blender 的 Scripting 工作区打开 `blender/scripts/create_cinematic_starter_scene.py` 并运行。场景会新增一个独立集合，不删除原有对象。完成后使用 Save As 保存 .blend。

命令行方式（按本机实际路径修改）：
```powershell
& "C:\Program Files\Blender Foundation\Blender 4.5\blender.exe" --background --python .\blender\scripts\create_cinematic_starter_scene.py
```

## MCP 配置
模板位于 `integrations/codex/` 和 `integrations/workbuddy/`。其中 command、args 和 Blender 路径是占位符，必须替换为已验证 MCP 的真实启动命令。先核对官方仓库、README、发行版本、许可证、Blender 版本要求和通信协议。不要提交 Token、密码或 API Key。

## 8GB 显存建议
建模与低模预览优先；贴图先用 2K；复杂资产使用代理模型、实例化和 LOD；Cycles 从 16–32 samples、50% 分辨率开始。最终渲染逐镜头测试峰值显存，必要时降低贴图尺寸、反弹次数、体积效果或改用 CPU / 云端渲染。降低采样不一定能解决几何体、BVH、贴图和体积缓存导致的 OOM。

## 安全与备份
先复制工程再运行自动化。重要 .blend 与素材独立备份；Git 主要管理脚本、文档和配置。脚本不应覆盖原始资产。