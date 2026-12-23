# 阶段 C：电影级人物生产工具链兼容性实测 — 结果

- 时间：2026-12-23 15:25–15:28
- 环境：Blender 5.0.0 / Python 3.11.13 / Windows 11 / RTX A4000 Laptop GPU；`--background --factory-startup`，`userpref.blend` 时间戳未变
- 探针：`toolchain_probe.py`；日志 `probe_log.txt`；结构化结果 `toolchain_compatibility.json` / `.md`

| # | 能力 | 实测 | 结果 |
|---|---|---|---|
| 1.1 | Multires 细分雕刻 | `multires_subdivide` levels=1 | YES |
| 1.2 | Sculpt 模式 | 进入/退出 SCULPT | YES（需 GUI + 人工） |
| 1.3 | Voxel Remesh | 顶点 536 | YES |
| 2.1 | QuadriFlow 重拓扑 | 359 四边面 | YES |
| 2.2 | Decimate + Shrinkwrap | 修改器可用 | YES |
| 3.1 | Shape Keys + Drivers | 2 keys / 1 driver | YES |
| 4.1 | Smart UV Project | uv_layers=1 | YES（接缝需人工规划） |
| 4.2 | Cycles AO 烘焙 | 64×64 图像 16384 px | YES |
| 5.1 | Principled Hair BSDF | 18 inputs | YES |
| 5.2 | 皮肤 SSS | Weight/Radius 输入齐全 | YES |
| 6.1 | Hair Curves | `Curves` 数据块可用 | YES（梳理需人工） |
| 7.1 | Cloth + Collision | 修改器可用 | YES |
| 8.1 | Rigify | 模块加载、`pose.rigify_generate` 存在 | YES（仅进程内，未改用户配置） |
| 9.1 | 权重平滑/迁移 | 后台 `vertex_group_smooth` poll 失败；直接权重 API 与 `data_transfer` 可用 | PARTIAL（后台上下文限制） |

## 自动化 vs 人工制作边界（WorkBuddy 辅助流程）
- **可自动化**：Multires 细分、Voxel/QuadriFlow 重拓扑、Smart UV、AO/法线烘焙、Shape Keys/驱动、Cloth/Collision 修改器配置、Rigify 进程内启用、权重算法平滑、机器审计。
- **必须人工**：解剖与面部雕刻判断、眼口鼻眼睑与牙齿造型、重拓扑环线布局、UV 接缝/texel 密度决策、发际线与发丝梳理、服装版型与褶皱审美、极端姿态权重修正与表演质量、最终视觉验收。
- **WorkBuddy 辅助人工环节方式**：生成检查点 `.blend` 与任务说明 → 人工在 Blender GUI 雕刻/重拓扑/梳理 → WorkBuddy 自动执行重开、UV/权重/姿态审计、标准化视图与 120 帧转台渲染 → 输出差异报告与问题清单，形成闭环迭代。
