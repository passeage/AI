# Skills 技能目录索引（v2：基础人体优先路线）

## 核心原则
- **禁止**用 loft/tube/sphere 程序化拼接人体冒充专业建模（v1 的 CHR_001/CHR_002/CHR_003 已证明此路线只能得到 Blockout）。
- **优先复用合规高质量基础人体**：MPFB2（GPLv3 代码 / CC0 核心资产）与 Blender Studio Human Base Meshes v1.4.1（CC0）。
- 程序脚本只负责自动化操作、数据检查、批处理和证据归档；雕刻、重拓扑、Grooming、权重与视觉验收必须人工签字。
- 机器审计通过不等于电影级人物通过；样板视觉验收通过前禁止扩大批量生产。

## 人物生产 Skills（14 个，v2 重建）
| Skill | 职责 |
|---|---|
| `character-production` | 总控：规格、阶段检查点、人工门禁、禁止批量提前放行 |
| `base-mesh-generation` | 基础人体模型选择与生成：MPFB2 / Blender Studio CC0 导入、许可、参数化 |
| `human-anatomy` | 人体解剖与比例验收 |
| `body-sculpting` | 身体高模雕刻（Multires / Sculpt） |
| `face-sculpting` | 面部雕刻与身份锚点 |
| `facial-features` | 眼/眼睑/鼻/嘴/牙齿/耳部结构 |
| `topology-retopology` | 面部与身体重拓扑 |
| `uv-baking` | UV 展开与贴图烘焙 |
| `skin-pbr` | 皮肤 PBR 材质与 Lookdev |
| `clothing-cloth` | 服装建模与布料（样板通过后启用） |
| `hair-grooming` | 头发 Grooming（样板通过后启用） |
| `character-rigging` | 专业角色绑定与权重修正 |
| `facial-expressions` | 面部表情系统 |
| `character-quality-audit` | 机器检查 + 8 类人工视觉质量门禁 |

## 场景/镜头/渲染 Skills（5 个，保留）
`scene-design`、`cinematic-camera`、`lighting`、`photorealistic-rendering`、`animation`。

## 安装到 WorkBuddy
```powershell
powershell -ExecutionPolicy Bypass -File "D:\AI_Studio\AI\scripts\windows\install_workbuddy_character_skills.ps1"
```
默认安装到 `$env:USERPROFILE\.workbuddy\skills\`，不覆盖已有同名 Skill；v1 旧技能原文备份在 `backup/skills_v1/`，已安装旧副本备份在 `backup/workbuddy_skills_v1/`。

## MPFB2 隔离扩展加载
```bash
BLENDER_USER_EXTENSIONS="D:/AI_Studio/AI/third_party/mpfb_extensions" \
  "C:/Program Files/Blender Foundation/Blender 5.0/blender.exe" --background --python <script.py>
```
详见 `docs/route/PHASE_2_TOOLCHAIN.md`。

## Adobe / 视频制作（沿用原记录）
- AE Motion Designer Skill：用户此前明确要求使用；本仓库先记录于 [集成状态台账](../integrations/STATUS_REGISTER.md)，技能源文件尚未导入本仓库。
- Photoshop / Illustrator / Remotion：暂以工具集成说明为主，待确认实际 Skills 包。
