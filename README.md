# 方案一 · AI建模 × 光固化 × 手涂潮玩

> 小而美主理人手作限量潮玩｜5–10cm 微缩｜每周 48h 限量预售｜定价 150–500 元
> 项目管理：pm-audit（项目 id `chaowan`）｜状态：框架 + 六主线细化完成，待 GitHub 链路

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

## 当前唯一卡点

`gh` 凭据失效（keyring token invalid）。恢复步骤（需本人操作）：

```sh
gh auth login        # 浏览器登录 KKK9747human
```

登录后：
1. 建公开仓库（可用 pm-audit 工作台「立项页 → 创建 GitHub 仓库」，或 `gh repo create KKK9747human/chaowan --public`）；
2. 把 `projects/chaowan/project.json` 的 `repo` 填上，跑 `node bin/pmctl.mjs audit chaowan` 拉首次证据；
3. 之后节点状态由 GitHub 提交/PR 自动算进度。

> 在 gh 恢复前，方案一的**本地计划、审计视图、agent 接入提示词**均已可用，不影响开工。
