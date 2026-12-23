# CHR_SAMPLE_BASE 版本记录

| 版本 | 目录 | .blend | 来源 / 关系 | 状态 |
|---|---|---|---|---|
| v1_initial（初版） | `v1_initial/` | `CHR_SAMPLE_BASE.blend` SHA256 `2d79eaf7225b73e85b17f09847edecfa2ec9488a1f5f69a5a858bc3e5dd4ec75` | MPFB2 v2.0.18 基础人体 + MakeHuman `skins02_cc0` 皮肤 + Blender Studio CC0 眼球；初版视觉确认基线（原目录 `C:/Users/Admin/WorkBuddy/2026-12-23-14-06-56/route_rebuild/sample_base_v3`） | **只读保护，不修改** |
| v2_sculpt（精修版） | `v2_sculpt/` | `CHR_SCULPT_v2.blend` / `v3` / **`CHR_SCULPT_v4.blend`（当前最终）** | 由 v1_initial 复制后在原 19,158 顶点 / 100% 四边面连续网格上做解剖与面部精细雕刻，保留原拓扑与身份；v2 眼球前凸、v3 强化体块、v4 加锐正负沟线与掠射光 | 程序雕刻底稿 PASS；电影级视觉验收 FAIL（见 `v2_sculpt/reports/SCULPT_ACCEPTANCE.md`） |
| v1_initial 证据 | `v1_initial/evidence_manifest.json` 等 | — | v1 全身/面部/五官/拓扑/UV/皮肤证据与脚本 | 保留 |
| v2_sculpt 证据 | `v2_sculpt/evidence/` | — | 精修版渲染、雕刻前后对比、网格检查与验收报告 | 生成中 |

## 版本保护规则
- 任何精修只写入 `v2_sculpt/`，并以新文件名保存，不覆盖 `CHR_SAMPLE_BASE.blend`。
- 每次迭代保留 `.blend` 与变更日志；不删除 v1 原始模型、脚本、材质和资产。
