# 阶段 4：单一基础人体与面部样板（CHR_SAMPLE_BASE）实机验收

- 时间：2026-12-23 16:28–16:52
- 独立目录：`C:\Users\Admin\WorkBuddy\2026-12-23-14-06-56\route_rebuild\sample_base_v3`（迭代 v1–v6 全部保留，未覆盖）
- 主工程：`CHR_SAMPLE_BASE.blend`（可编辑，含 MPFB 基础人体、CC0 皮肤、CC0 眼球、灯光与 11 台相机）
- 构建脚本：`blender/scripts/build_sample_base.py`（`BLENDER_USER_EXTENSIONS=D:/AI_Studio/AI/third_party/mpfb_extensions` 启动）
- **总体结论：作为「可继续雕刻的高质量基础人体」PASS；作为「电影级面部样板」FAIL（眼窝/虹膜对位与皮肤微细节未达标），按门禁规则不进入服装、头发、绑定与批量生产。**

## 1. 来源与许可
| 资产 | 来源 | 许可 |
|---|---|---|
| 基础人体 | MPFB2 v2.0.18 `HumanService.create_human()` | 代码 GPLv3 / 核心资产 CC0 |
| 皮肤材质 | MakeHuman `skins02_cc0` → `toigo_light_skin_male_freckles.mhmat` + 4–5 MB 漫反射贴图 | CC0 |
| 眼球 | Blender Studio Human Base Meshes v1.4.1 `GEO-body_male_realistic.eye.L/R` | CC0 |
| 灯泡/灯光/相机 | Blender 5.0 原生 | — |

## 2. 网格与机器审计
- 基础人体：19,158 顶点 / 18,486 面 / **100% 四边面** / `UVMap` / 高度 1.695 m / 7 个材质槽（body/lips/nails/ears 等）。
- 眼球：2 个 CC0 写实眼球（546 顶点/个，100% 四边面）。
- 原版验证器：12/13 通过，0 BLOCKER/MAJOR；唯一 NOTE 为 `armature_exists`（本阶段按计划不做绑定）。
- 扩展验证器：UV 越界/意外重叠/非流形/退化/散点全部通过；`armature_exists` BLOCKER 与 8 姿态跳过为**本阶段预期**（尚未进入绑定阶段，非人物质量缺陷）。

## 3. 证据清单（`sample_base_v3`）
- 全身：`full_body/full_front.png`、`full_side.png`、`full_back.png`
- 面部：`face/face_front.png`、`face_side.png`、`face_45.png`
- 局部：`details/detail_eye.png`、`detail_nose.png`、`detail_mouth.png`、`detail_ear.png`、`detail_hand.png`
- 拓扑：`topology/topology_face_wire.png`、`topology_body_wire.png`（可见眼周/口周/耳周真实同心四边面环线）
- UV：`uv/uv_layout.svg`（后台 `bpy.ops.uv.export_layout` 需 GPU 绘图不可用，采用 UV 坐标矢量导出降级方案）
- 皮肤测试：`skin_test/skin_clay_face_45.png` vs `skin_cc0_face_45.png`
- 清单：`evidence_manifest.json`、构建日志 `build_sample.log`

## 4. 人工视觉验收（8 类门禁，逐项 PASS/FAIL）
| # | 检查项 | 证据 | 人工结论 | PASS/FAIL |
|---|---|---|---|---|
| 1 | 人体比例与解剖 | `full_body/*.png` | 头身比、肩宽、骨盆、四肢与手足比例真实自然，无几何拼接痕迹；相对 CHR_002 为质变 | **PASS** |
| 2 | 面部雕刻与五官结构 | `face/*.png`、`details/detail_eye|nose|mouth|ear.png` | 鼻、唇、耳、手结构真实（有雀斑、指甲、耳廓）；**但眼窝内虹膜不可见、可见暗红空腔与少量巩膜，缺眉毛/睫毛** | **FAIL** |
| 3 | 拓扑与 UV | `topology/*_wire.png`、`uv/uv_layout.svg` | 100% 四边面、眼口耳同心环线、UV 0 越界 0 意外重叠；但 UV 接缝专业规划待人工审校 | **PASS(基础) / 待人工终审** |
| 4 | 皮肤材质与细节 | `skin_test/*.png`、`details/detail_mouth.png` | CC0 皮肤纹理与雀斑生效，非塑料/纯色；但近景仍偏平滑、缺毛孔/法线微细节与粗糙度层次 | **FAIL(电影级)** |
| 5 | 服装与头发 | 未制作 | 按路线要求样板阶段不启用 | **N/A（禁止进入）** |
| 6 | 绑定与表情 | 未制作 | 按路线要求样板阶段不启用 | **N/A（禁止进入）** |
| 7 | 动作与极端姿态 | 未制作 | 同上 | **N/A（禁止进入）** |
| 8 | 最终渲染 | 全套证据图 | 作为基础人体 Clay/Lookdev 证据充分；作为电影级面部近景不合格 | **FAIL** |

## 5. 修复尝试与未关闭问题
- `sample_base_v4`–`v6`：三次尝试导入 CC0 写实眼球并校准位置/虹膜材质（前移、下移、法线方向虹膜、绝对方向映射），仍无法让虹膜在眼睑开口内稳定居中，证明**需要 MPFB 官方眼 proxy 资产与人工对位**，不能靠脚本盲调。
- 未关闭问题：`C-01` 眼睛虹膜对位（MAJOR）；`C-02` 缺眉毛/睫毛（MAJOR）；`C-03` 皮肤微表面/毛孔法线不足（MAJOR）；`C-04` 头部高模雕刻尚未进行（当前为 MPFB 默认中性脸，不得标为电影级成品）；`C-05` UV 接缝人工审校待完成。

## 6. 决策
**不进入服装、头发、绑定、动作与批量生产。** 下一轮必须先取得并加载 MPFB `makehuman_system_assets`（CC0，含官方眼 proxy/表情）或人工完成眼球对位与眼睑贴合，补全眉毛睫毛与皮肤微细节，再重新提交面部样板视觉验收。
