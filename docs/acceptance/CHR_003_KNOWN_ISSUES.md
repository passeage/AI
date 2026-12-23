# CHR_003 问题清单

| ID | 严重度 | 项目 | 证据 |
|---|---|---|---|
| C-01 | MAJOR | 发片/头皮 UV 残留意外重叠：`CHR_Hair_Clump_00/16/25/26/27`、`CHR_Hair_Scalp`（1–16 对/对象） | `reports/quality_validation_report.json` |
| C-02 | NOTE | 多对象存在空变形组（程序化全 20 骨建组） | 同上 `empty_deform_groups` |
| C-03 | BLOCKER(成品级) | 非电影级写实人物：程序化放样 Blockout，无人工雕刻 | `renders/turntable/views/view_face_closeup.png` |
| C-04 | MAJOR | 面部结构不足：点状鼻孔、外露整齐齿列、无真实口腔/泪阜/下睑贴合 | 同上、Stage 3 未签字 |
| C-05 | MAJOR | 生产拓扑与 UV 接缝、AO/法线烘焙缺失 | Stage 4 未签字 |
| C-06 | MAJOR | 8 姿态严重形变/穿插（肩腋塌陷、衣袖穿模、深蹲失衡、躯干扭曲） | `renders/pose_tests/pose_contact_sheet.png`、`pose_suite_report.json` |
| C-07 | MAJOR | 服装/头发为程序化壳体与刚性发片，无布料解算与发丝梳理 | 五视角与转台 |
| C-08 | NOTE | Blender 5.0 `--background --python` 脚本异常时进程退出码仍为 0 | 阶段 A 回归日志；建议脚本显式 `sys.exit(1)` |
