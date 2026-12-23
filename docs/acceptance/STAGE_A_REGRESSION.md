# 阶段 A：同步并回归 GitHub 修复 — 实测结果

- 时间：2026-12-23 15:18–15:21
- 本地仓库：`D:\AI_Studio\AI`
- 同步前：`07a6034`（工作区干净）；同步后：`c0e00ef003422bd6d8a8e158ab58f100dce2a529`（`git pull --ff-only origin main`，退出码 0）
- 逐项差异检查：仅 3 个目标脚本 + 2 个新增验收文档变更，本地无其他修改，未覆盖用户文件。

| 回归项 | 命令/方法 | 日志 | 退出码 | 结果 |
|---|---|---|---|---|
| ISS-01 建立 `project/` | `blender.exe --background --factory-startup --python D:\AI_Studio\AI\blender\scripts\create_character_project.py -- --name CHR_REG_A --output ...\CHR_REG_A` | `A_regression_create.txt` | 0 | **PASS**：`project/` 与 `CHR_REG_A_master.blend` 均存在 |
| ISS-02A 不误删旧工程 | 对含 `user_data.txt` 的已存在目录执行脚手架 | `A_regression_create.txt` | 脚本抛 `FileExistsError`；Blender 进程退出码 0 | **PASS**：`SENTINEL_PRESERVED=True` |
| ISS-02B 仅回滚本次新建目录 | 临时探针在保存前注入 `RuntimeError("SIMULATED_SAVE_FAILURE")` 执行真实 `main()` try/except | `A_regression_rollback2.txt` | 脚本异常；Blender 进程退出码 0 | **PASS**：`ROLLBACK_DIR_EXISTS=False`，旧目录哨兵仍在 |
| ISS-03 区分人物资产与影棚 | 构造probe：将 `ENV_Studio_Ground`/`REF_1M_Scale_Block` 移入 `CHR_002_STUDIO` 集合，运行修复版 `validate_character_asset.py --require-rig` | `A_regression_iss03.txt`、`iss03_reports/validation_report.md` | 0 | **PASS**：14/14 通过，0 BLOCKER / 0 MAJOR |
| ISS-04 PowerShell 5.1 默认路径 | `powershell.exe -NoProfile -ExecutionPolicy Bypass -File "D:\AI_Studio\AI\scripts\windows\install_workbuddy_character_skills.ps1"`（无 `-RepoRoot`、无 `-Force`） | `A_regression_iss04.txt` | 0 | **PASS**：9 项均 "Skipping existing skill"，`CHANGED_SKILLS=0` |

**额外发现**：Blender 5.0 `--background --python` 在 Python 脚本抛异常时进程退出码仍为 0（需脚本显式 `sys.exit(1)` 才能用于 CI 判定）。建议后续在仓库脚本中补充非零退出码。
