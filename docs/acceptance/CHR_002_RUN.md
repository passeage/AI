# CHR_002 — 本机部署版人物生产系统第二轮实机验收

> 状态：自动化链路 PASS；电影级成品人物 FAIL。  
> 证据来源：用户于 2026-12-23 提供的 WorkBuddy 实机验收摘要。此归档记录摘要，不替代原始 39 个文件。

## 验收环境与隔离

- 部署仓库：`D:\AI_Studio\AI`
- 独立验收目录：`C:\Users\Admin\WorkBuddy\2026-12-23-14-06-56\character_acceptance_deployed\CHR_002_RUN`
- 证据文件：39 个 / 约 6.0 MB
- 未覆盖上一轮 `CHR_001_RUN2` 或其他既有工程。
- WorkBuddy 已直接调用本机安装的 9 个核心 Skills；只读核对其余 5 个规范，覆盖 14/14。

## Skills 覆盖

已直接调用：
- character-production
- human-anatomy
- character-modeling
- face-sculpting
- topology-retopology
- clothing-hair
- character-lookdev
- character-rigging
- character-quality-audit

只读规范：
- animation
- cinematic-camera
- lighting
- photorealistic-rendering
- scene-design

## 自动化执行结果

- `create_character_project.py`：成功生成项目工程；本机临时补丁副本补建 `project/` 目录。
- 自建 `build_character_asset.py`：生成 68 个 CHR 网格、4,944 顶点、4,407 面、14 材质、20 骨骨架及权重。
- `validate_character_asset.py`：v1、v2、posed 三次独立后台重开验证，均 14/14 通过，退出码 0。
- `character_pose_test.py`：生成 `ACT_Rig_Pose_Diagnostic`，诊断关键帧 f1/9/17/25。
- `render_character_turntable.py`：生成 8 帧转台及独立 .blend。
- 自建视图渲染脚本：生成正面、侧面、背面、三分之四、面部特写等五视角图，以及三视图/转台拼图。
- Cycles + OptiX（NVIDIA RTX A4000 Laptop GPU），16 samples + OIDN + AgX。
- v2 与 posed 工程经独立后台进程重开；机器审计 14/14 通过，记录为 0 非流形、0 退化、0 散点，UV/材质/骨骼修改器齐全，无缺失外部图像。

## 人物完成度判定

已完成：可编辑写实比例 Blockout、程序化人体与面部块面、分层服装和头发块面、基础 PBR Lookdev、20 骨 deform 骨架、解析权重和诊断动作。

未完成：电影级高模雕刻、生产级眼口环线拓扑、UV 烘焙贴图、专业权重绘制、表情控制、布料解算、发丝 Grooming。

**最终定性：可编辑的写实比例 Blockout + Lookdev + 基础绑定测试件；不是电影级成品人物。**

## 质量门

- Stage 2：本次摘要未单独给出门禁签字；Blockout 不得视为成品。
- Stage 3：FAIL（面部解剖和表情系统不足）
- Stage 4：FAIL（生产拓扑、UV 与烘焙未完成）
- Stage 5：FAIL（服装与头发未达到物理制作/碰撞验收）
- Stage 7：FAIL（抬臂 55° 肩腋塌陷，袖口/背心穿插；权重仍需人工修正）
- Stage 8：FAIL（仅 8 帧抽帧转台；全身尺度面部不可辨）

## 缺陷记录

### 脚本/安装缺陷
- ISS-01：项目脚手架保存路径缺少 `project/` 目录。
- ISS-02：脚手架中途失败缺少目录回滚。
- ISS-03：验证器按集合名前缀识别人物，可能把影棚/参考集合内对象误算为人物网格。
- ISS-04：PowerShell 5.1 下安装脚本对 `$PSScriptRoot` 的默认参数依赖不稳。

### 艺术质量缺陷
- Q-01：非电影级写实雕刻（成品级 BLOCKER）。
- Q-02：面部解剖与表情缺失（点状鼻孔、缺少下睑/口腔/牙齿）。
- Q-03：生产拓扑与 UV 未达标。
- Q-04：抬臂时肩腋塌陷，衣袖与背心穿插。
- Q-05：服装/头发不是物理制作级资产。
- Q-06：缺少 PBR 贴图烘焙。
- Q-07：转台帧数不足，面部细节不可辨。

## 下一轮放行条件

1. 完成本文件所列脚本缺陷修复，并在本机 Windows PowerShell 5.1 / Blender 5.0 做回归。
2. 增加 UV 重叠、权重归一化、极端姿态穿插检测；穿插检测需结合人工视觉审查，机器结果不能单独签字。
3. 输出至少 120 帧完整转台 playblast，并补充面部近景与关键姿态对比。
4. 建立合法授权的高模/扫描底模来源记录；完成人工雕刻、重拓扑、UV、烘焙、Grooming、权重与表情 Shape Keys。
5. Stage 2–9 每一阶段均需保存工程检查点、渲染证据、机器报告和人工签字；任何 BLOCKER 未关闭不得标记为成品。

## 重要边界

机器审计 14/14 只说明当前自动化检查项通过，不等于艺术质量通过。成功保存、重开、渲染或生成骨架，也不能代替面部、拓扑、材质、变形和镜头可读性的视觉验收。
