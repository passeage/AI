# Blender MCP 与 Python API

Blender 是本仓库目标工作站的核心三维创作环境。当前不能把候选 MCP 记为用户电脑上已安装。

## 候选项目
- `ahujasid/mcp-for-blender`
- `kleer001/blender-mcp`

接入前需检查仓库活跃度、最新发行版、Blender API 兼容性、Windows 支持、通信方式、权限边界和许可证。

## 基础自动化
即使暂不接入 MCP，也可通过 Blender Python API 执行本仓库的脚本，例如：
`blender/scripts/create_cinematic_starter_scene.py`。

## 目标能力
场景搭建、对象/网格建模、材质节点、灯光、相机、骨骼与动画、渲染设置、批量导出。所有操作必须保留原生可编辑 .blend 工程。
