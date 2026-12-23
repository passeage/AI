# Skills 技能目录索引

技能用于把重复的专业方法沉淀为可调用的指令规范。WorkBuddy 安装包中的 Markdown Skills 需要有独立目录和根目录 `SKILL.md`。

## Blender / 三维制作
- [scene-design](scene-design/SKILL.md)：场景设计与空间布局
- [character-modeling](character-modeling/SKILL.md)：人物建模与身份一致性
- [character-production](character-production/SKILL.md)：通用电影级人物生产总控
- [human-anatomy](human-anatomy/SKILL.md)：人体比例、解剖与轮廓
- [face-sculpting](face-sculpting/SKILL.md)：头部雕刻、身份锚点与表情
- [topology-retopology](topology-retopology/SKILL.md)：拓扑、重拓扑、UV 与烘焙
- [clothing-hair](clothing-hair/SKILL.md)：服装、头发和配饰
- [character-lookdev](character-lookdev/SKILL.md)：皮肤、眼睛、头发、织物材质与灯光
- [character-quality-audit](character-quality-audit/SKILL.md)：人物工程自动化质量审计
- [character-rigging](character-rigging/SKILL.md)：骨骼、控制器与蒙皮
- [animation](animation/SKILL.md)：角色、道具和镜头动画
- [cinematic-camera](cinematic-camera/SKILL.md)：景别、焦段、构图和运镜
- [lighting](lighting/SKILL.md)：电影灯光
- [photorealistic-rendering](photorealistic-rendering/SKILL.md)：PBR 与写实渲染

## Adobe / 视频制作
- AE Motion Designer Skill：用户此前明确要求使用；本仓库先记录于 [集成状态台账](../integrations/STATUS_REGISTER.md)，技能源文件尚未导入本仓库。
- Photoshop / Illustrator：暂以工具集成说明为主，待确认实际 Skills 包。

## Remotion
- 曾研究 Remotion 官方 Skills；本机具体安装版本与源文件位置待盘点。

## 安装到 WorkBuddy
在仓库根目录打开 PowerShell：
```powershell
.\scripts\windows\install_workbuddy_character_skills.ps1
```
默认安装到 `$env:USERPROFILE\.workbuddy\skills\`，不会覆盖已有同名 Skill。需要替换时显式加 `-Force`，旧目录会先备份。

## 导入说明
本目录 Markdown Skill 是可读的工作规范；是否被 WorkBuddy 识别取决于宿主 Skill 规范。安装后请刷新 Skills 并确认每个技能出现在列表中。
