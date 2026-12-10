# 方案一 · AI建模 × 光固化 × 手涂潮玩

> 小而美主理人手作限量潮玩｜5–10cm 微缩｜每周 48h 限量预售｜定价 150–500 元
> 项目管理：pm-audit（项目 id `chaowan`）｜仓库：https://github.com/KKK9747human/chaowan-mvp ｜状态：**已开工，GitHub 链路打通**

## 文档地图

| 文件 | 内容 |
|---|---|
| [docs/00-总纲.md](docs/00-总纲.md) | 定位、六主线、风险分级、七阶段流程、决策点 |
| [docs/01-合规与版权.md](docs/01-合规与版权.md) | IP 授权边界、平台规则、红黄绿清单、上架自检 |
| [docs/02-产品与成本.md](docs/02-产品与成本.md) | 比例/风格/SKU、成本表、单只经济账、回本模型 |
| [docs/03-建模与后处理.md](docs/03-建模与后处理.md) | 商业工具出模、修件/抽壳/打孔脚本、打印 SOP、工时压缩 |
| [docs/04-运营与交付.md](docs/04-运营与交付.md) | 渠道冷启动、48h 限量机制、包装物流、售后复购 |
| [docs/05-大创与团队.md](docs/05-大创与团队.md) | 申报书骨架、导师清单与自荐邮件、校内资源、分工 |
| [docs/06-MVP与验证.md](docs/06-MVP与验证.md) | MVP 定义、首周清单、指标及格线、Go/Pivot/Stop |

## 工作流（pm-audit）

- **计划**：`E:\code\pm-audit\projects\chaowan\plan.json`（17 节点 / 3 决策点，DAG 校验 PASS）
- **关键路径**：P0a→P2a→P2b→P3a→P4a→P6a→P6b = **15 人日**
- **接入 agent**：`cd E:/code/pm-audit && node bin/pmctl.mjs onboard chaowan`（整段复制进会话即可开工）
- **工作台**：`cd E:/code/pm-audit && npm start` → http://127.0.0.1:7317
- **本地校验脚本**：`node scripts/dag-check.mjs "E:/code/pm-audit/projects/chaowan/plan.json"`

## 当前状态（2026-12-10 已打通）

- 公开仓库：https://github.com/KKK9747human/chaowan-mvp（main，含 `.pm/chaowan/` 数据包）
- pm-audit 已接入真实仓库：`doctor chaowan` 全绿，17 节点 + 关键路径 15 人日
- agent 简报与 `AGENT.md` 已写回远端，可直接让 agent 按节点开工

## 日常操作

```sh
cd E:/code/pm-audit
node bin/pmctl.mjs audit chaowan     # 拉最新 GitHub 证据，刷新节点状态
node bin/pmctl.mjs onboard chaowan   # 生成 agent 接入提示词
node bin/pmctl.mjs sync chaowan      # 队友从远端 .pm/ 读最新版
npm start                            # 工作台 http://127.0.0.1:7317
```
