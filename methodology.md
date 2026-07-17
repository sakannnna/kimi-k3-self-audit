# Kimi K3 能力证据地图 — 方法论

> 本文件说明 207 条证据条目的分级、收录与排除、冲突处理、立场（stance）判定规则，以及本次整合的固有局限。配套文件：`evidence.json`（结构化证据库）、`sources.csv`（来源清单）、`research_log.md`（检索与核验日志）、`conclusions_draft.md`（结论草稿）。

---

## 1. 证据分级定义（A/B/C/D 四级）

| 等级 | 定义 | 典型来源 | 数量 |
|---|---|---|---|
| **A** | 官方一手材料：Kimi/Moonshot 官方博客、官方文档、官方定价页、官方 GitHub、官方 X 账号、Kimi 团队署名论文 | kimi.com/blog、platform.kimi.ai、github.com/MoonshotAI、Kimi Linear 论文 | 103 |
| **B** | 独立评测机构与公开榜单：有公开方法论的第三方评测、可复核的榜单页面 | Artificial Analysis、Vals AI、LMArena、BenchLM、DeepSWE/SWE-Marathon/Terminal-Bench 官方榜 | 39 |
| **C** | 媒体实测与用户案例：署名的编辑实测、一线科技媒体报道、可溯源的用户记录（含转引二手数据但标明出处的） | TechCrunch 类媒体、AIReiter、dev.to、个人技术博客 | 53 |
| **D** | 未验证信息：匿名论坛帖、无法溯源的截图/转述、聚合站快照、明确标注猜测的内容 | 聚合站、论坛帖、社群传言 | 12 |

说明：

- 复合等级（如「A/D」）取首字母计入统计，细节保留在该条目的 `limitations` 字段。
- A 级 ≠ 可信结论。A 级只表示「来源是官方一手」，官方自测分数仍需独立复测才能进入结论栏 1；`officialSelfTest` 字段单独标记厂商自测。
- D 级证据不作为任何结论的唯一依据（纪律性规则，见 `conclusions_draft.md` 第五节）。

## 2. 收录与排除规则

**收录**：

1. 与 Kimi K3 能力主张直接相关的可核查陈述（分数、规格、价格、案例、限制、对比）。
2. 官方对旧模型（K2/K2.5/K2.6/K2.7 Code）的回填数据，用于演进时间线与跨代对比。
3. 冲突双方的全部口径——冲突不是排除理由，是收录理由。
4. 负面证据（失败案例、官方自认局限、独立复测低于自报值）与正面证据同等收录。

**排除**：

1. 与能力主张无关的纯营销文案、融资/公司新闻。
2. 无法定位到任何具体来源的二手转述（「网传」「据悉」且无链接/截图）。
3. 重复内容：同一来源被多份笔记引用时合并为一条来源（`sources.csv` 去重后 59 个来源），证据条目按维度各记一条。
4. 发布前泄露/隐身模型信息仅作背景收录并标注推断属性（如「Kivine = K3」为社区推断，IND-13）。

## 3. 冲突处理规则

1. **不选择有利结果**：冲突双方（或三方）全部保留在 `evidence.json` 的对应条目与 `benchmarks` 数组中；同一指标多口径时拆为多条 benchmark 记录（例：Terminal-Bench 拆为官方 88.3 / AA 85.0 / Vals 80.90 三条；BrowseComp 拆为 91.2 压缩 / 90.4 无压缩两条）。
2. **优先检查差异来源**再下判断：模型版本、harness（KimiCode vs mini-SWE-agent vs Terminus 2）、思考强度、上下文压缩与否、评测时间、榜单收录状态。
3. **不可比即声明不可比**：harness 或条件不对等时，在 `caveat` 中写明，不强行排名。
4. **官方榜未收录即标注**：K3 自报分数但未出现在该 benchmark 官方榜单页面的，一律在 caveat 写明「截至 2026-07-17 官方榜未收录 K3」。
5. **无法仲裁的冲突**进入 `research_log.md` 冲突清单，结论中标注「待技术报告/待官方榜收录仲裁」，不强行裁决。
6. **数字以可核到来源的一方为准**：如 GDPval-AA 1668（官方/AA 可核）vs 1687（媒体流传，未核到原始来源），取 1668 并在日志中记录差异。

## 4. stance（立场）判定规则

每条证据相对「K3 的能力主张」判定三态之一：

- **support**：直接支持某项能力主张（官方/独立分数达标、规格确认、成功案例、独立复现与官方方向一致）。
- **counter**：反例、限制、失败、负面发现（官方自认局限、独立复测低于自报、用户翻车记录、幻觉恶化、口径批评）。
- **neutral**：背景信息（规格罗列、演进史、价格、架构说明、发布信息）——不直接支持也不反驳能力主张。

判定由脚本按人工审定的条目清单（COUNTER/NEUTRAL 集合）执行，默认归 support；分布为 support 64 / counter 87 / neutral 56（红队审查 2026-07-17 将 CTX-16、REA-04 改判 neutral 后的脚本复核值，与 evidence.json 实际数组一致）。counter 多于 support 是有意为之：本次整合对官方局限、口径冲突、独立复测差异做了穷尽收录。

## 5. 固有局限（阅读结论前必读）

1. **时效**：全部数据采集于 2026-07-17，即 K3 发布后第 1 天。独立评测仅 AA、Vals、LMArena 出了初步结果；多数官方榜单（DeepSWE、SWE-Marathon、vals.ai ProgramBench、LMArena 主榜）尚未收录 K3。
2. **多数分数是官方自测**：35 项发布大表全为厂商自测，harness 混合（K3 用 KimiCode，对手取各自最优），无法独立审计；三个有条目的官方自建 benchmark（KCB 2.0、DECK-Bench、PerceptionBench）的 caveat 均标注「无法独立审计」；Knowledge Work Bench 无公开分数表，未单列条目（RES-13）。
3. **部分独立数值为转引**：AA 的部分数据（幻觉率 51%、每任务成本、输出 token 量）经媒体/聚合站转引，未逐条回到 AA 原始页面核对。
4. **HuggingFace 未能访问**：权重发布状态以官方 GitHub 与官方博客核查为准。
5. **搜索结果摘录未全部回源**：部分 C/D 级条目来自搜索引擎快照摘录，原始页面未逐一打开复核（各方向失败 URL 见 `research_log.md`）。
6. **中文媒体「第 3」与 AA 页面「第 4」等口径差**：一律以原始榜单页面为准，差异记录在案。

---

## 6. 来源类型命名说明（UI 层）

自 2026-07-17 数据层再加工起，UI 层不再使用「A/B/C/D 级」字样，改称为**来源类型**：

| UI 名称 | 对应原等级 | 含义 |
|---|---|---|
| **官方一手** | A | 官方博客 / 文档 / 定价页 / GitHub / 署名论文 |
| **独立评测** | B | 有公开方法论的第三方评测机构与可复核榜单 |
| **媒体与用户案例** | C | 署名编辑实测、一线媒体报道、可溯源的用户记录 |
| **未验证信息** | D | 论坛帖、聚合站快照、无法溯源的转述 |

底层 `grade` 字段保持不变，仅 UI 展示层换名；「D 级不作为任何结论的唯一依据」纪律同样适用于「未验证信息」。

## 7. 来源聚类规则（original_source_id / source_cluster / independent_from_official / is_reproduction）

机械实现见 `build_story.py`（聚类清单为显式可审计的 ID→簇映射）。规则如下：

**聚类（R1–R4）**：

- **R1** 同一发布者/机构/作者归一簇；同一媒体的不同文章归一簇（如 Simon Willison 的两篇文章同属 `simon_willison` 簇）。
- **R2** 转载/镜像不单独成簇，归入原始出处簇；条目 `limitations` 中的既有转载说明保留不动（如 USR-06 原始出处为 Reddit r/kimi 匿名用户，GMI Cloud 仅转述，归 `reddit_rkimi` 簇）。
- **R3** 多来源复合条目按首个署名来源（原始出处）归簇（如 AGT-05「Moonshot AI；BenchLM/AA」归 `official_blog`）。
- **R4** 官方渠道细分为五簇：`official_blog`（Kimi 官方博客）、`official_docs`（Kimi 官方文档）、`official_github`（Moonshot AI 官方 GitHub，含 gitcode 官方模型卡镜像）、`official_x`（Kimi 官方 X 账号）、`official_paper`（Kimi 团队署名论文）。

**independent_from_official 判定**：

- 官方五簇 = `false`；
- 第三方条目内容整体转述官方材料/官方发布信息、无独立增量 = `false`（本库命中 2 条：USR-12「21世纪经济报道转述月之暗面官方材料」、API-16「多媒体转官方发布说明」）；
- **第三方榜单/媒体转引官方自报数字的也为 `false`**——本库中此类条目的主要出处已按 R2/R3 并入官方簇（如 RES-02、RES-04、AGT-05、REA-07），故无额外命中；规则保留，供后续新增条目适用；
- 其余第三方（与月之暗面无隶属、无官方供稿关系）= `true`。

**is_reproduction 判定**：

- `true`：有完整提示词/过程/可检查结果的独立复现或 hands-on 实测——Simon Willison 实测（MED-03、USR-01）、buildfastwithai 四任务与 65 万 token 仓库实测（MED-06、CTX-13）、Terry Lurie 3D 测试（USR-19）、虎嗅 ASCII 复现（MED-02）、Mollick 固定 shader 探针（MED-07）、AA/Vals 独立跑分（16 条）、LMArena 众包盲投公开榜单（3 条）、AIReiter hands-on（5 条）、腾讯云专栏深度研究一手实测（RES-18）、AstrBot issue 完整日志（AGT-17），合计 33 条；
- `false`：纯转述、只有结论截图、纯社媒感叹、榜单未收录核查、方法评论、硬件/成本推算。

**簇统计**（写入 `meta.clusterStats`）：总簇数 63，其中官方簇 5；独立簇 56（独立簇 = 簇内全部条目 `independent_from_official=true`）。

## 8. 置信度评分规则（scores 对象）

> **本节评分为结构化启发评分（structured heuristic scoring），不是真值。** 它把「来源离官方多远、方法披露多少、第三方能否重跑、与 K3 能力主张多相关」四个可机械判定的维度量化，用于前端排序与筛选；它不代表「这条证据的结论是错的/对的」。冲突证据不因低分而被隐藏。

每条证据新增 `scores` 对象，四维各 1–5 整数，加 `composite` 综合分（保留 1 位小数）：

**independence 独立性**：

| 分值 | 情形 |
|---|---|
| 1 | 官方（官方五簇） |
| 2 | 官方材料中核心数据转引第三方（RES-02、RES-04）；或第三方转述官方材料无独立增量（USR-12、API-16）；或社媒/未验证（社媒五簇、全部 D 级） |
| 3 | 媒体/个人报道、分析、推算（C 级非实测） |
| 4 | 媒体/个人 hands-on 实测（C 级且 is_reproduction=true） |
| 5 | 独立评测机构/公开榜单（AA、Vals、LMArena、DeepSWE 等 B 级簇及公开核查） |

**transparency 方法透明度**（扫描 `conditions`+`benchmark` 字段的六类条件披露关键词：harness／思考档与采样参数／上下文管理／样本量与运行次数／评分方法／提示词与过程）：

| 分值 | 情形 |
|---|---|
| 5 | 披露 ≥2 类条件 |
| 4 | 披露 1 类条件 |
| 2 | 只报分数/结论（含官方明确「未披露」的条目） |
| 1 | 无方法（D 级且无披露） |

**reproducibility 可复现性**：

| 分值 | 情形 |
|---|---|
| 5 | 公开榜单/机构实跑可复核（AA、Vals、LMArena、DeepSWE、SWE-Marathon、LiveBench 等）；或提示词全文公开+结果在线可检查的实测（MED-03、USR-01、USR-19、MED-07） |
| 4 | 过程/任务设定公开的 hands-on；公开文档/仓库/论文可核；官方案例含公开产出物（OFF-10、RES-15 的 asic42cn.ok.kimi.link） |
| 3 | 官方博客公开 benchmark 自测（benchmark 公开可重跑但条件为厂商设定）；转引/镜像可回溯原始榜单 |
| 2 | 官方单次演示/自述案例无公开轨迹；D 级未验证信息 |
| 1 | 官方内部 benchmark：Knowledge Work Bench、Kimi Code Bench 2.0（CODE-09）、DECK-Bench（RES-12）、PerceptionBench（VIS-04）——数据集与验证器未公开，不可审计。大表条目只是「含」内部行时不适用本条 |

**relevance 相关性**：

| 分值 | 情形 |
|---|---|
| 5 | 直接测 K3 且对应当前维度 |
| 4 | K3 相邻信息（价格、规格、产品形态、发布定位；演进史维度中的 K3 节点） |
| 3 | 前代模型背景（演进史维度中的 K2.x 节点） |
| 2 | 间接行业评论（USR-09 营销讨论） |

**composite 综合置信度** = 0.3×independence + 0.25×transparency + 0.25×reproducibility + 0.2×relevance，四舍五入保留 1 位小数。权重含义：独立性权重最高（0.3），因为本项目的主要偏差风险是官方材料占比过大；透明度与可复现性次之；相关性最低，因为低相关不等于低可信。

## 9. matrix 单元格归类规则（story_data.js）

matrix 仅统计六大能力维度（长程编程 / Agent 工具调用 / 视觉理解 / 深度研究与知识工作 / 长上下文 / 推理与指令遵循）的 107 条证据；维度标记为「产品能力 / 局限与失败 / 演进史」的 100 条为跨维度条目，不进入 matrix（其反例如虎嗅翻车 MED-02 经 autonomySpectrum 与 conclusionBranches 呈现）。

单元格列归类（按序判定）：

1. `stance=counter` → **失败反例**列（不论等级）；
2. 否则 grade A 且 `benchmark` 字段为具体 benchmark → **官方Benchmark**；
3. grade A 无 benchmark（`不适用/未公布` 等）→ **官方规格**；
4. grade B → **独立评测**；
5. grade C 且 `is_reproduction=true` → **独立复现**；
6. grade C 其他 → **用户案例**；
7. grade D → **用户案例**（单元格内以 `unverifiedCount` 单独标「未验证」计数）。

单元格字段：`itemCount`（条目数）、`clusterCount`（按 `source_cluster` 去重的独立证据簇数）、`coverage`（覆盖度 0–3：空=0；1 簇且 ≤2 条=1；≥2 簇或 ≥3 条=2；≥3 簇且 ≥3 条=3）、`hasConflict`（单元格内任一条目 `suspiciousDiff/limitations/doesNotProve` 命中冲突关键词：冲突/矛盾/不一致/对不上/不符/双口径/回填/漂移/未仲裁）、`hasCounter`（行级标记：该维度是否存在 stance=counter 证据）、`topSupport`（单元格内 support/neutral 中 composite 最高的 2 条）、`topCounter`（单元格内最高 composite 的 counter；该列无 counter 时回退为维度级最高 counter，用于风险提示）、`cannotProve`（取自单元格内首要条目的 `doesNotProve` 首句；空单元格为「本维度暂无此类证据」）。
