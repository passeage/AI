# 官方 MakeHuman CC0 眼部资产核实与兼容性报告

- 时间：2026-12-25 16:20–16:46
- 来源：`https://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip`（mirror1，280,737,770 B；官方页 `https://static.makehumancommunity.org/assets/assetpacks/makehuman_system_assets.html` 标注 267 MB）
- 许可：**CC0 1.0**（资产内 `.mhclo` 头注明 "explicitly released as CC0 in september 2020"，版权方 Data Collection AB / Joel Palmius / Jonas Hauquier）
- 下载方式：代理下完整包速度仅约 5–100 KB/s，故采用 HTTP Range 精确读取 ZIP 中央目录（517 条目）并仅提取 14 个眼部/眉毛/睫毛目标文件，全部 CRC32 校验通过。提取清单见 `third_party/asset_packs/mh_system_extract/extracted_manifest.json`。

## 已核实资产
| 文件 | 大小 | 结构 |
|---|---|---|
| `eyes/high-poly/high-poly.obj` | 100,882 B | 1,064 顶点 / 1,020 面 / 808 UV；4 个连通分量（左右各内眼球 276 顶点 + 外角膜层 256 顶点） |
| `eyes/high-poly/high-poly.mhclo` | 72,490 B | `basemesh hm08`，1,064 行顶点匹配数据（v1 v2 v3 w1 w2 w3 dx dy dz） |
| `eyes/low-poly/low-poly.obj` + `.mhclo` | 6,604 / 1,344 B | 96 顶点 / 86 面 |
| `eyes/materials/brown.mhmat` + `brown_eye.png` | 1,247 / 610,817 B | 1024×1024 RGBA 虹膜/巩膜/角膜贴图；Alpha 0 占比 1.3%（角膜透明区） |
| `eyebrows/eyebrow001/*`（obj/mhclo/mhmat/png） | 8,227–89,619 B | 124 顶点 / 96 面 |
| `eyelashes/eyelashes01/*` | 18,832–91,600 B | 250 顶点 / 184 面；`.mhclo` 为 250 行直接基础顶点索引 |

## Blender 5.0 兼容性实测
- OBJ 可正常导入（`bpy.ops.wm.obj_import`），UV 与贴图正常加载。
- **坐标陷阱**：官方 OBJ 为 Y-up 且约 10 倍单位；导入器默认矩阵旋转 Y-up→Z-up，保留旋转并设 `scale=0.075~0.1` 才能得到约 24 mm 眼球；若直接覆写 mhclo 计算坐标又保留导入矩阵会被二次旋转到错误空间（已定位并修复）。
- **mhclo 陷阱**：`.mhclo` 的参考顶点（如 14598–14738）对应 MPFB hm08 的**眼眶/眼睑区域**而非眼球中心；直接用 `w*base[v]+offset` 生成的网格跨度约 5.7 cm，远大于 24 mm 眼球；高模 OBJ 的内眼球+外角膜层需要 MPFB 官方 Apply Assets 流程或 GUI 手工对位。
- **材质节点陷阱**：Blender 5.0 中文 locale 下新建材质节点名为中文（`原理化 BSDF` / `材质输出`），按英文名 `nodes.get("Principled BSDF")` 会返回 None 并误建未连接输出的第二个 BSDF；需按 `bl_idname` 查找并显式连接 Output。

## 结论
官方 CC0 资产来源、许可、结构与 Blender 5.0 导入兼容性**已核实 PASS**；但当前 v4 头部眼睑为闭合眼窝壳，无法仅靠后台 Python 调整眼球位置/材质实现「上下眼睑真正包裹眼球、内眦/外眦/泪阜与眼裂协调」。该部分已按用户要求标记为 **GUI 人工操作环节**，见 `GUI_SCULPT_TASKS.md`。
