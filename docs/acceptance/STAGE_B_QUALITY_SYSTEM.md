# 阶段 B：升级人物自动质量检测系统 — 实测结果

- 时间：2026-12-23 15:21–15:24
- 新增/升级脚本（均在 `D:\AI_Studio\AI\blender\scripts\`）：
  1. `pose_test_suite.py`（新增）：统一 8 姿态定义（T-Pose / A-Pose / Arms_Up / Arms_Forward / Elbow_Bend / Deep_Squat / Single_Leg_Lift / Torso_Twist）、区域映射、动作生成器。
  2. `validate_character_quality.py`（新增，不破坏原 `validate_character_asset.py`）：UV 存在/越界/意外重叠（SAT + 空间网格，区分镜像/允许堆叠/上限截断）、顶点未绑定/权重和归一化/异常权重/空变形组、骨骼命名与层级无环、8 姿态关节世界坐标与 BVH 身体-服装穿插统计；视觉项一律标 `MANUAL_REVIEW`，输出 JSON+Markdown。
  3. `render_character_turntable.py`（升级，向后兼容）：默认 120 帧、支持 `--mode full|face|both`、标准化 4 视图 + 面部近景、统一灯光/分辨率/采样/AgX、自动生成 MD+HTML 验收报告。

## 实测（在 CHR_002 已保存工程上，独立目录 `stage_B/test_on_CHR002`）
- `validate_character_quality.py` 退出码 2：`passed=10, failed=2, blockers=0, major_failures=1, manual_review_items=2`。
  - **真实检出缺陷**：`uv_unexpected_overlap` FAIL（CHR_002 的柱面 UV 导致 20+ 对象 UV 重叠，如 `CHR_Body_TorsoHead`、`CHR_Cloth_Tunic`、`CHR_Cloth_Vest` 等），证明新检测器有效；`empty_deform_groups` NOTE（20 个对象存在未使用变形组）；镜像/堆叠 UV 与姿态视觉形变正确标为 `MANUAL_REVIEW`。
  - 权重检查通过：0 未绑定顶点、0 权重和偏离、0 异常权重；骨骼命名与无环层级通过；8 姿态全部执行并输出关节坐标与 BVH 穿插统计。
- `render_character_turntable.py --frames 120 --mode full --views --report` 退出码 0：`TURN_TABLE_FRAMES=120`、`TURN_TABLE_OBJECTS=69`、5 张标准化视图 PNG 与 MD/HTML 报告均生成。

## 边界
- 机器仍无法判定面部美观、拓扑流向、材质真实感与极端姿态视觉穿插；所有此类项目以 `MANUAL_REVIEW` 输出，不虚报 PASS。
