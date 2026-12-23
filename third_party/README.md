# 第三方基础人体与资产（本机下载，不纳入 Git）

本目录存放本地下载/安装的免费开源基础资产（约 573 MB），**不提交到 GitHub**；按下列固定来源与哈希可复现。

## 1. MPFB2 v2.0.18（Blender 5.0 扩展）
- 来源：`https://github.com/makehumancommunity/mpfb2/archive/refs/heads/master.zip`
- 许可：代码 GPLv3；核心资产 CC0（见 `LICENSE.md` / `LICENSE.ASSETS.md`）
- 本机安装：解压后 `src/mpfb` 打包为 `mpfb-2.0.18.zip`，以隔离目录安装：
  `BLENDER_USER_EXTENSIONS="D:/AI_Studio/AI/third_party/mpfb_extensions" blender.exe --background --python-expr "import bpy; bpy.ops.extensions.package_install_files(filepath=r'D:/AI_Studio/AI/third_party/mpfb-2.0.18.zip', repo='user_default', enable_on_install=True)"`
- 自动化入口：`blender/scripts/mpfb_bootstrap.py`

## 2. Blender Studio Human Base Meshes v1.4.1（CC0）
- 来源：`https://download.blender.org/demo/asset-bundles/human-base-meshes/human-base-meshes-bundle-v1.4.1.zip`
- 大小：50,643,039 B；SHA256：`811f43accbb31a88266d932f8f5563b2d13586fca0ba2693aad1f5fe582b3515`
- 许可：CC0（Requires Blender 4.2 LTS+）
- 关键资产：`GEO-body_male_realistic`（99.8% 四边面）、`GEO-head_sculpting_realistic`、`GEO-body_male_realistic.eye.L/R` 等 382 个网格。

## 3. MakeHuman `skins02_cc0`（CC0 皮肤资产包）
- 来源：`https://files2.makehumancommunity.org/asset_packs/skins02/skins02_cc0.zip`
- 大小：76,112,708 B；许可：CC0
- 样板使用：`skins/toigo_light_skin_male_freckles/toigo_light_skin_male_freckles.mhmat` + 同名漫反射贴图。

## 4. 可选（未下载，280 MB）
- `makehuman_system_assets_cc0.zip`：`https://files2.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip`（CC0，含官方眼 proxy 与完整皮肤 `.mhmat`，用于修复样板眼窝/虹膜问题）。
