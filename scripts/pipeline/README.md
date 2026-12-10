# 方案一 · 生产线 demo

把「网络热梗 → 图片资产 → 3D 模型资产 → 涂色规划 → 灰模打印」整条链跑成一个**能跑的 demo**。
商业工具（文生图 / 图生 3D）用 provider 适配层 + mock 实现，零网络零付费，接口预留真实接入点。

## 跑

```sh
cd E:/code/chaowan-mvp/scripts/pipeline
python run_demo.py
```

产物在 `output/`，打开 `output/index.html` 看总览（暗色，含每角色三视图 + 阶段表）。

## 五个阶段

| 阶段 | 模块 | 产物 |
|---|---|---|
| S1 热梗→简报 | `stages/s1_brief.py` | `brief/<id>.md` + 文生图提示词 |
| S2 图片资产 | `stages/s2_image.py` | `image/<id>-card.svg`（立牌）+ `-prompt.txt` |
| S3 3D 模型 | `stages/s3_model.py` | `model/<id>-whole.stl` + 5 个分件 STL（80mm 归一） |
| S4 涂色规划 | `stages/s4_paintplan.py` | `paint/<id>-paintplan.csv` + `-parts.svg`（分件配色） |
| S5 灰模打印 | `stages/s5_print.py` | `print/<id>-printplan.json` + `-bed.svg`（排版/支撑/工时） |

## 接真实商业工具

只需实现 `providers/base.py` 的两个方法，替换 `providers/mock.py`：

- `ImageProvider.text_to_image(prompt, out_path)`：接即梦/可灵/Midjourney/LongCat 多模态
- `ModelProvider.image_to_model(ref_image, out_path, target_height_mm)`：接 Tripo/Meshy/Rodin

管线其余部分（分件、归一、涂色、排版）不动。建议先用真实工具出 1 张参考图 + 1 个 GLB，验证 S3 的 STL 处理链。

## 关键数字（demo 实测）

- 单只手涂 **27 min**（目标 <30，达标）｜分件：底 3 / 身 8 / 头 10 / 耳 3+3
- 墙钟打印 **43.2 min**（分件同床并行）｜后处理整件一次 **20 min**
- 主规格 80mm，5 分件，打印床 120×68mm

## 说明

- 网格生成是手写的 ASCII STL（`mesh.py`），**不依赖 trimesh**，保证零安装可跑；生产可换 trimesh/manifold3d。
- 热梗输入用**原创角色**（情绪小兽），规避 IP 红线（见 `docs/01-合规与版权.md`）。真实运营把热梗自有化后再进管线。
- 当前为几何近似（圆身+圆头+锥耳+底座），用于打通流程与验收，不是最终造型。
