# 阶段 2：新基础人体技术路线实测与选型

- 时间：2026-12-23 16:12–16:28
- 环境：Windows 11 / Blender 5.0.0 / RTX A4000 Laptop 8GB / 64GB RAM
- 网络说明：代理下需 `curl --http1.1 --ssl-no-revoke`；所有下载均核验文件大小/哈希。

## 1. MPFB2（MakeHuman 的 Blender 扩展）—— 已实际安装并实测

| 项目 | 实测结果 |
|---|---|
| 来源 | `https://github.com/makehumancommunity/mpfb2/archive/refs/heads/master.zip`（v2.0.18，2026-12-21） |
| 许可 | 代码 **GPLv3**，核心资产（基础网格/目标/皮肤/纹理）**CC0**（`LICENSE.md` / `LICENSE.ASSETS.md`）；社区第三方资产需逐项核对 |
| Blender 5.0 兼容性 | **PASS**：必须按 Blender Extension 安装（`blender_manifest.toml`, `blender_version_min=4.2.0`）；用隔离目录 `BLENDER_USER_EXTENSIONS=D:\AI_Studio\AI\third_party\mpfb_extensions` + `bpy.ops.extensions.package_install_files` 安装并启用，未改用户全局配置 |
| Python 自动化接口 | `HumanService.create_human()`、`TargetService.load_target()`、`HumanService.add_builtin_rig()` 实测通过 |
| 生成人体 | `Human`：19,158 顶点 / 18,486 面 / **100% 四边面** / `UVMap` / 9 个宏细节 Shape Keys / 尺寸 1.051×0.43×1.659 m |
| 比例与形态目标 | 自带 **1,477 个 `.target.gz` 形态目标**（含 `nose/nose-volume-incr.target.gz` 等），实测加载成功 |
| 基础绑定 | `add_builtin_rig(human, "default")` → **163 骨骼**内置骨架；另支持 default / game_engine / cmu_mb / mixamo / rigify 等 |
| 皮肤与纹理 | 自带 `makeskin.json` / `enhanced_skin.json` / `procedural_eyes.json` 节点树与面部/唇/耳/眼睑/指甲纹理；完整 `.mhmat` 皮肤包 `makehuman_system_assets_cc0.zip`（280 MB，CC0）可按需下载 |
| 边界 | **不得将 MPFB 默认人直接认定为电影级成品**；仅作为合规、高拓扑质量、可参数化的基础人体起点，仍需人工雕刻与 Lookdev |

## 2. Blender Studio Human Base Meshes v1.4.1（CC0）—— 已实际导入并实测

| 项目 | 实测结果 |
|---|---|
| 来源 | `https://download.blender.org/demo/asset-bundles/human-base-meshes/human-base-meshes-bundle-v1.4.1.zip` |
| 校验 | 50,643,039 B；SHA256 `811f43accbb31a88266d932f8f5563b2d13586fca0ba2693aad1f5fe582b3515`（与官方公布一致） |
| 许可 | **CC0**（Blender Studio & community contributions，Requires Blender 4.2+） |
| Blender 5.0 兼容性 | **PASS**：`bpy.data.libraries.load` 正常读取 382 个网格对象 |
| 关键资产 | `GEO-body_male_realistic` 10,582 顶点 / 10,590 面 / **99.8% 四边面** / UVMap / 1.69 m；`GEO-head_sculpting_realistic` 3,307 顶点 / 99.0% 四边面；`GEO-head_animation_realistic` 3,242 顶点 / 99.1% 四边面；`GEO-body_male_realistic.eye.L/R` 546 顶点；`GEO-eyelid_upper_primitve.L/R`、`GEO-ear_primitve.L/R`、`Jaw - Realistic`、`Skull - Realistic`、`Hand - Realistic` |
| 价值 | 均匀四边面、面集、UV、A-pose、真实解剖比例，专为 Multires 雕刻与重拓扑设计，适合作为电影级高模雕刻起点 |

## 3. Blender 5.0 原生生产工具链（阶段 C 已实测）
Multires、Sculpt 模式、Voxel/QuadriFlow 重拓扑、Smart UV、Cycles AO 烘焙、Principled Hair BSDF、Hair Curves、Cloth/Collision、Rigify（进程内）、直接权重 API 均可用；后台 `vertex_group_smooth` 存在上下文限制，改用直接权重 API 或 GUI 操作。

## 4. 其他免费开源候选（未实测，仅登记）
- **CharMorph**（MB-Lab 重写，Blender 3.3+，含 Rigify 与发型库、cmedit 权重/对称修复工具）：作为备选，尚未在本机安装验证，不纳入当前主路线。
- **MakeHuman 社区 CC0 资产包**（`suits01_cc0.zip` 等衣物/毛发）：后续服装阶段按需下载并逐项核对许可。

## 5. 选定路线（先做基础人体+面部样板，不扩大批量生产）
1. **主基础人体**：MPFB2 生成参数化基础人体（100% 四边面 / 19k 顶点 / 163 骨内置 rig），结合 Blender Studio CC0 `GEO-body_male_realistic` 与 `GEO-head_sculpting_realistic` 等写实解剖网格作为雕刻/面部参考与替换部件。
2. **生产流程**：基础人体 → 比例/解剖人工审查 → 高模雕刻（Multires/Sculpt）→ 面部五官（眼/眼睑/鼻/口/牙/耳）人工雕刻 → 生产重拓扑（QuadriFlow/手工环线）→ UV 与烘焙 → 皮肤 PBR → 人工视觉门禁。
3. **禁止**：不得再用 loft/tube/sphere 拼接人体；不得把 MPFB 默认模型标为电影级成品；程序脚本只做自动化操作、数据检查、批渲染与证据归档。
