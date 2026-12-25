# face_refinement 版本保护记录

## 基线：v4（只读，不可覆盖）
- 工程：`../v2_sculpt/CHR_SCULPT_v4.blend`
- SHA256：`75e1973560510d374124d18e78c05f955560cb2b082ff946a58a4b6a7dbede34`
- 大小：2,052,274 字节
- 来源：v1_initial（`CHR_SAMPLE_BASE.blend` SHA256 `2d79eaf7225b73e85b17f09847edecfa2ec9488a1f5f69a5a858bc3e5dd4ec75`）经 `sculpt_refine.py` 60+ 解剖连续场 + Multires Level 1 精修
- 依赖资产：
  - MPFB2 v2.0.18 隔离扩展 `third_party/mpfb_extensions`（GPLv3 代码 / CC0 核心资产）
  - MakeHuman `skins02_cc0` → `skins/toigo_light_skin_male_freckles.mhmat` + 漫反射贴图（CC0）
  - Blender Studio Human Base Meshes v1.4.1 → `GEO-body_male_realistic.eye.L/R`（CC0）
  - Blender 5.0 原生灯光/相机/材质

## 精修工作目录
- 目录：`face_refinement/`（独立新建，不覆盖 v4）
- 版本策略：`CHR_FACE_v1.blend` → `v2` → `v3` → `CHR_FACE_GUI_TASK.blend` / `CHR_FACE_SKIN_TEST.blend`，每次另存新文件；失败版本保留；回退目标即 v4 基线。
- v1–v3 为官方 mhclo/OBJ 挂载实验（因轴旋转、10x 单位、mhclo 参考眼眶顶点等差异未达生产级，保留作诊断证据）；最终交付为 GUI 任务工程与皮肤测试工程。
- 本阶段范围：仅眼部重建、面部精修与皮肤细节；不进入服装、头发、最终绑定与动画。
