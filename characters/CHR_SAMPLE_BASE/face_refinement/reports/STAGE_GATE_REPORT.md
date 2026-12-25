# 面部精修与眼部重建阶段 — 分项门禁验收报告

- 时间：2026-12-25 16:16–16:48
- 基线：v4 `CHR_SCULPT_v4.blend` SHA256 `75e1973560510d374124d18e78c05f955560cb2b082ff946a58a4b6a7dbede34`（只读保护）
- 工作目录：`face_refinement/`（独立新建，所有版本另存）
- 证据：`evidence/final/`（19 项，含中性/侧向掠射/柔和电影三种光照）、`evidence/comparison/`（3 张 v4→本阶段对比）、`evidence/v1_mhclo`、`v2_mhclo`、`v3_mhclo`（迭代诊断证据）

## 分项门禁
| 门禁 | 自动/资产结果 | 人工视觉结论 | PASS/FAIL |
|---|---|---|---|
| **1. 眼部结构** | 官方 CC0 眼球/眉毛/睫毛已核实并 CRC 校验导入；mhclo 顶点匹配、OBJ 轴旋转与 10x 单位问题已定位 | 眼窝仍为暗红空腔；虹膜不可见；上下眼睑未包裹眼球；参考眼球未进入生产装配 | **FAIL（MAJOR）** |
| **2. 面部形体** | v4 连续场雕刻保留，未叠加程序化高斯代替人工雕刻 | 眉弓/眶缘/鼻翼/唇/耳仍接近 MPFB 中性默认脸，缺少人工雕刻的立体解剖与五官精修 | **FAIL（MAJOR）** |
| **3. 皮肤细节** | `CHR_FACE_SKIN_TEST.blend`：SSS 0.14、Roughness 0.38–0.54、Pore Bump 0.025（Scale 260）；官方眉毛/睫毛仅参考 | 中性/掠射/电影光下皮肤干净、无过强毛孔或脏污感、无塑料感；为基础材质测试通过，最终效果待人工终审 | **PASS(基础测试) / 待人工终审** |

## 关键证据路径
- 面部正面/左右45°/左右侧面：`evidence/final/face/`
- 双眼局部与单眼：`evidence/final/eyes/`
- 眼睑与眼球结构检查线框：`evidence/final/structure/eyelid_structure_wire.png`
- 鼻/唇/耳特写：`evidence/final/details/`
- 三光照皮肤测试：`evidence/final/skin_lighting/skin_{neutral,raking,cinematic}_*.png`
- 修改前后对比：`evidence/comparison/compare_*.png`

## 明确未完成（不得伪称完成）
1. 眼睑重建（上下眼睑、内外眦、泪阜、眼睑边缘与眼球贴合）必须在 Blender GUI Sculpt Mode 人工完成，见 `GUI_SCULPT_TASKS.md`。
2. 面部人工雕刻（眉弓/眼眶/鼻/唇/下颌/耳）必须在 GUI 完成；后台 Python 连续场不能替代人工笔刷雕刻。
3. 官方眉毛/睫毛需眼裂与眼睑修复后手工拟合。

## 决策
**眼部与面部门禁 FAIL，本阶段不得宣布通过，不进入服装、头发、最终绑定与动画。** 已交付可直接打开的 `CHR_FACE_GUI_TASK.blend`、官方 CC0 资产核实报告、GUI 操作任务单与三光照全套证据，供下一轮 GUI 人工精修后复验。
