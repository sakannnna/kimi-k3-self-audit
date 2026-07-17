# 07_research.md — Kimi K3 深度研究与知识工作维度证据（RES 前缀）

## 研究范围说明

本文件覆盖 Kimi K3「深度研究与知识工作」维度的证据核验，任务范围包括：DeepSearchQA 95.0（f1 与 accuracy 两种口径核查）、WideSearch、HLE w/ tools、GDPval-AA v2（Elo）、AA-Briefcase（Elo）、SpreadsheetBench 2 34.8、Knowledge Work Bench（内部）、DECK-Bench 73.5（内部）；区分官方自测与 Artificial Analysis 等第三方来源；核查 Kimi Work 产品案例（咨询级行研报告、动态图形视频）的可检查性；并收集 nxcode 等来源对内部 benchmark 不可独立审计的批评。

方法：全部结论仅来自本轮（2026-07-17）用 kimi_search_v2 检索、用 kimi_fetch_v2 实际打开阅读的页面。任务简报中的两个预定数字（GDPval-AA v2 = 1687 Elo、AA-Briefcase = 1527）在所有实际抓到的页面中均未出现，实际核到的官方/第三方数字为 1668 / 1548，按"未验证"处理并记录实际值。kimi_fetch_v2 打开 artificialanalysis.ai 模型页时，页面数值部分为 JS 渲染未取回，仅取回方法论文本，因此 AA 的具体数值经由 llm-stats（榜单镜像）与 officechai / nxcode（媒体转述）两个独立路径交叉确认。

## 实际使用过的搜索关键词清单

1. `Kimi K3 发布 技术博客 benchmark DeepSearchQA WideSearch`
2. `Kimi K3 Artificial Analysis GDPval Briefcase Elo`
3. `Kimi K3 SpreadsheetBench HLE Humanity's Last Exam tools`
4. `nxcode Kimi K3 评测 质疑 内部 benchmark`
5. `"Kimi K3" 官方博客 kimi.com moonshot 发布 2.8T 参数 评测`
6. `"Kimi K3" "DeepSearchQA" OR "GDPval-AA" OR "AA-Briefcase" 评测`
7. `artificialanalysis.ai "Kimi K3" intelligence index GDPval`
8. `DeepSearchQA leaderboard Kimi K3 accuracy f1 browsecomp`
9. `"Kimi K3" WideSearch 深度研究 实测 Kimi Work 行研报告`
10. `"AA-Briefcase" leaderboard Elo Kimi K3 1548`
11. `Kimi K3 实测 深度研究 知识工作 体验 评测 机器之心 OR 量子位 OR Founder Park`
12. `Kimi K3 Kimi Work 案例 42年 ASIC 行业研究 交互式报告 复现`

## 实际打开过的 URL 清单

用 kimi_fetch_v2 打开并阅读全文（或页面主体）：

1. https://www.kimi.com/blog/kimi-k3 — Kimi K3 官方发布博客（含完整 benchmark 表与 16 条脚注、3 条已知局限）
2. https://www.nxcode.io/zh/resources/news/kimi-k3-benchmarks-coding-agent-evaluation-guide-2026 — nxcode 评测方法批评长文（全文）
3. https://llm-stats.com/benchmarks/gdpval-aa — GDPval-AA 第三方榜单（39 模型完整表）
4. https://artificialanalysis.ai/models/kimi-k3 — AA 的 K3 模型页（数值为 JS 渲染未取回，仅取回 Intelligence Index v4.1 / AA-Briefcase / GDPval-AA v2 方法论文本）
5. https://m.sohu.com/a/1051454738_610300 — 量子位 K3 发布报道（全文）
6. https://asic42cn.ok.kimi.link/ — Kimi Work 官方案例"推理芯片四十二年"交互研究报告（全文可读，含附录方法与出处纪律说明）

经搜索结果返回的大段正文阅读（未再单独 fetch）：

7. https://www.kimi.com/blog/kimi-k2-6 — K2.6 官方博客 benchmark 表与脚注（DeepSearchQA 双口径、WideSearch 80.8 等）
8. https://www.kimi.com/zh-cn/help/deep-research/deep-research-overview — Kimi 深度研究产品帮助文档
9. https://officechai.com/ai/kimi-k3-places-third-right-behind-fable-5-and-gpt-5-6-sol-on-artificial-analysis-intelligence-index/ — officechai 转述 AA 独立评测
10. https://officechai.com/ai/kimi-k3-benchmarks/ — officechai 对官方 benchmark 表的解读
11. https://benchlm.ai/benchmarks/spreadsheetBench2 — BenchLM 的 SpreadsheetBench 2 镜像页
12. https://benchlm.ai/benchmarks/browseComp — BenchLM 的 BrowseComp 榜单
13. https://www.mindstudio.ai/blog/humanities-last-exam-benchmark-score-inflation-explained — K2 时代 HLE 自报与独立测试差距分析
14. https://cloud.tencent.com/developer/article/2652153 — Kimi Researcher 深度研究一手实测（K2 时代，对比 ChatGPT/Gemini）
15. https://www.163.com/dy/article/L21D3A760511D6RL.html — 媒体报道，明确指出官方知识工作案例缺独立复现
16. https://arxiv.org/html/2508.07999v2 — WideSearch 原论文（含 Kimi K2 基线成绩）
17. https://artificialanalysis.ai/evaluations/humanitys-last-exam — AA 的 HLE 榜单页
18. https://labs.scale.com/leaderboard/humanitys_last_exam — Scale/CAIS 官方 HLE 榜单
19. https://www.163.com/dy/article/L2145KNC055627NS.html — 中文自媒体对 K3 agentic benchmark 的逐项解读
20. https://www.stheadline.com/zh-hans/realtime-finance/3594640/ — 星岛头条发布日报道（定价、可用性）
21. https://www.digitalapplied.com/blog/kimi-k3-vs-claude-fable-5-frontier-comparison-2026 — Digital Applied 按官方表重算的 K3 vs Fable 5 记分卡
22. https://www.datalearner.com/ai-models/pretrained-models/kimi-k3 — DataLearner 结构化录入的 35 条官方评测
23. https://segmentfault.com/a/1190000048036122 — SegmentFault 发布解读（含 AA 14 项对比转述）
24. https://finance.sina.com.cn/roll/2026-07-17/doc-iniiahrn1287046.shtml — 官方博客中文版全文转载（含视频剪辑案例细节）

---

### RES-01
- 能力类别: 深度研究与知识工作
- 具体主张: 官方发布博客给出含 35 项结果的完整 benchmark 表，知识工作/Agentic 部分包含 GDPval-AA v2、BrowseComp、DeepSearchQA、AA-Briefcase、SpreadsheetBench 2、DECK-Bench（内部）等；脚注 14 明确"GDPval-AA v2 and AA-Briefcase scores are cited from https://artificialanalysis.ai/"，即这两项为第三方 Artificial Analysis 数据，其余多数为 Moonshot 自测或内部评测
- 证据等级: A
- 来源名称: Kimi K3 Tech Blog: Open Frontier Intelligence
- 发布机构或作者: Moonshot AI（月之暗面官方）
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max thinking effort，temperature=1.0，top-p=1.0）
- Benchmark 或真实任务名称: 官方完整 benchmark 表（知识工作与 Agentic 部分）
- K3 的结果: GDPval-AA v2 1668.0；AA-Briefcase 1548.0；DeepSearchQA (f1) 95.0；BrowseComp 91.2；SpreadsheetBench 2 34.8；DECK-Bench (Internal) 73.5；Office QA Pro 63.3；Job Bench 52.9；Automation Bench 30.8
- 对比模型及结果: Claude Fable 5 (max, with fallback)、GPT 5.6 Sol (max)、Claude Opus 4.8 (max)、GPT 5.5 (xhigh)、GLM-5.2 (max)；如 GDPval-AA v2：Fable 5 1760 / GPT 5.6 Sol 1748 / Opus 4.8 1600 / GPT 5.5 1494 / GLM-5.2 1514
- 测试条件（Harness / 思考强度 / 上下文管理等）: 全部 K3 结果为 reasoning effort = max；按 benchmark 分别使用 KimiCode、Claude Code 或 Codex 三种 harness；知识工作类中 OfficeQA Pro 与 SpreadsheetBench 2 用 Claude Code（GPT 系用 Codex）；BrowseComp 用 300K token 触发的上下文压缩策略
- 是否官方自测: 是（除 GDPval-AA v2 与 AA-Briefcase 注明引自 AA 外）
- 可疑评测条件差异: 对比模型分数来源混杂（官方榜单、第三方榜单、厂商博客、Moonshot 自跑）；部分对手分数带星号；Fable 5 存在 Opus 4.8 回退行为；Elo 为相对分，随参评集合变化
- 能支持什么: 官方对知识工作各 benchmark 的主张口径、归因（哪些是 AA 第三方数据、哪些是内部评测）与测试条件的完整披露框架
- 不能证明什么: 除 AA 两项外的分数未被独立复现；内部 benchmark 的方法与数据未公开
- 可信度: 高（作为官方主张的一手记录）；其中自测分数的客观性为中等
- 限制说明: 官方自己在博客中承认"overall performance still trails Claude Fable 5 and GPT 5.6 Sol"，并列出 3 条已知局限（思考历史敏感、过度主动、体验差距）

### RES-02
- 能力类别: 深度研究与知识工作
- 具体主张: Kimi K3 在 GDPval-AA v2（真实职业知识工作任务，Elo 制）得分 1668.0，超过 Claude Opus 4.8（1600）与 GPT 5.5（1494），落后于 Claude Fable 5（1760）与 GPT 5.6 Sol（1748），为官方表中知识工作类核心第三方指标
- 证据等级: A（官方博客转引第三方数据）
- 来源名称: Kimi K3 Tech Blog 完整 benchmark 表（脚注 14）
- 发布机构或作者: Moonshot AI；原始数据方 Artificial Analysis
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 (max)
- Benchmark 或真实任务名称: GDPval-AA v2（Elo-score）
- K3 的结果: 1668.0 Elo
- 对比模型及结果: Fable 5 1760；GPT 5.6 Sol 1748；Opus 4.8 1600；GPT 5.5 1494；GLM-5.2 1514
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 的 Stirrup 框架（Shell + 网页浏览 + Web Fetch/Search，Brave Search API，E2B 沙箱，每任务最多 100 回合，70% 上下文压缩，Gemini 3 Pro Preview 做盲评成对打分，Bradley-Terry Elo，锚定 GPT-5.1 Non-Reasoning = 1000）——框架细节来自 gitcode.csdn.net 对 GDPval-AA 方法论的整理页
- 是否官方自测: 否（AA 独立评测，官方转引）
- 可疑评测条件差异: Elo 随参评集合与时间漂移；官方表内 Fable 5 = 1760 与其他来源的 1750/1815 不一致（见 RES-03）
- 能支持什么: K3 在职业知识工作任务上处于前沿梯队、稳居开源第一、超过 Opus 4.8 这一代次模型
- 不能证明什么: 不能证明 K3 优于 Fable 5 / GPT 5.6 Sol；Elo 差距（约 80-92 分）对应的实际胜率未披露
- 可信度: 高
- 限制说明: 任务简报中的"1687 Elo"未在任何来源核到，实际值为 1668；GDPval 任务集本身仅 220 任务、44 职业，评分模型偏好可能引入偏差

### RES-03
- 能力类别: 深度研究与知识工作
- 具体主张: 第三方榜单 llm-stats 的 GDPval-AA 页确认 Kimi K3 = 1668.000、排名第 3（39 个模型），为排名最高的开源模型；同时显示 Fable 5 = 1815、GPT-5.6 Sol = 1747.8、Opus 4.8 = 1638
- 证据等级: B
- 来源名称: GDPval-AA Leaderboard — LLM Stats
- 发布机构或作者: llm-stats.com（独立榜单聚合站，数据标注为"Run independently by Artificial Analysis"）
- 原始页面地址: https://llm-stats.com/benchmarks/gdpval-aa
- 发布日期: 页面标注"Last updated July 17, 2026"
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: GDPval-AA（Elo）
- K3 的结果: 1668.000，第 3 名；"top-ranked open-source model"；页面 FAQ 称"在前 10% 分差内 K3 最便宜（$3/M input）"
- 对比模型及结果: Claude Fable 5 = 1815（第 1）；GPT-5.6 Sol = 1747.8（第 2）；Claude Opus 4.8 = 1638（第 4）；Claude Sonnet 5 = 1618（第 5）；Kimi K2.6 = 1202（第 22）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 未在页面展开（底层为 AA 评测）；页面注明 Verification: Verified 0 / Self-reported 6 / Status Unverified
- 是否官方自测: 否
- 可疑评测条件差异: Fable 5 在此页为 1815，官方 K3 博客表内为 1760，officechai 文中为 1750——三个来源三个数，原因是 Elo 榜单随新模型加入动态重算、各来源快照时间不同；K3 的 1668 在官方与第三方一致
- 能支持什么: K3 的 GDPval-AA 1668 与开源第一、总榜第三的地位有第三方页面独立佐证，非仅官方口径
- 不能证明什么: llm-stats 自身标注 0 条 verified、6 条 self-reported，其本身也未逐题复现 AA 评测；不能证明 1668 对应的绝对任务完成质量
- 可信度: 中-高
- 限制说明: 聚合站数据，非 AA 原站直接取数（AA 原站数值为 JS 渲染未能抓取）；存在快照时间差

### RES-04
- 能力类别: 深度研究与知识工作
- 具体主张: Kimi K3 在 AA-Briefcase（Artificial Analysis 自建的私有长程 agentic 知识工作评测，Elo 制，聚合 rubric 通过率、分析质量 Elo 与呈现质量 Elo）得分 1548.0，排名第 2，仅次于 Claude Fable 5（1583），高于 GPT 5.6 Sol（1495）、Opus 4.8（1354）
- 证据等级: A（官方博客转引第三方数据）
- 来源名称: Kimi K3 Tech Blog 完整 benchmark 表（脚注 14，引自 artificialanalysis.ai）
- 发布机构或作者: Moonshot AI；原始数据方 Artificial Analysis
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 (max)
- Benchmark 或真实任务名称: AA-Briefcase（Elo-score）
- K3 的结果: 1548.0 Elo，第 2 名
- 对比模型及结果: Fable 5 1583；GPT 5.6 Sol 1495；Opus 4.8 1354；GLM-5.2 1260；GPT 5.5 1158
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 私有评测；AA-Briefcase Elo 为合成指标（rubric pass rate 经合成对局换算为 Elo + analytical quality Elo + presentation Elo，95% CI，下限截断为 0）——来自 AA 模型页方法论文本
- 是否官方自测: 否（AA 独立评测，官方转引）
- 可疑评测条件差异: AA-Briefcase 为私有评测（任务不公开），外部无法逐题核验；"Elo 为相对分，随参评集合改变"（nxcode 术语表亦强调）
- 能支持什么: 任务简报"第 2 名"的排名主张成立（数值实为 1548 而非 1527）；K3 在长程知识工作任务上仅落后 Fable 5 约 35 Elo
- 不能证明什么: 35 分 Elo 差距的实际体感；私有任务集无法排除评测方与厂商间的口径偏差
- 可信度: 中-高
- 限制说明: 任务简报中的"1527"未在任何来源核到；officechai（RES-05）给出补充：K3 与 Fable 5 的差距主要来自 presentation（呈现）维度而非 rubric/分析质量

### RES-05
- 能力类别: 深度研究与知识工作
- 具体主张: officechai 转述 Artificial Analysis 独立评测：K3 的 AA Intelligence Index = 57，总榜第 3（Fable 5 = 60、GPT-5.6 Sol = 59）；GDPval-AA v2 上 K3 = 1668，较 K2.6 的 1191 提升近 500 分，超过 Claude Sonnet 5（1607）与 Opus 4.8（1600）；AA-Briefcase 上 K3 = 1548 第 2，较 K2.6 提升 732 分；AA 指出 K3 与 Fable 5 在 rubric 与分析质量上接近，真正差距在 presentation 质量（该维度 GPT-5.6 Sol 领先）
- 证据等级: C（专业媒体转述独立评测机构数据，AA 原页数值未能直接抓取）
- 来源名称: Kimi K3 Places Third, Right Behind Fable 5 And GPT 5.6 Sol On Artificial Analysis Intelligence Index
- 发布机构或作者: OfficeChai（印度科技媒体）
- 原始页面地址: https://officechai.com/ai/kimi-k3-places-third-right-behind-fable-5-and-gpt-5-6-sol-on-artificial-analysis-intelligence-index/
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: Artificial Analysis Intelligence Index v4.1；GDPval-AA v2；AA-Briefcase
- K3 的结果: Intelligence Index 57（第 3）；GDPval-AA v2 1668；AA-Briefcase 1548（第 2）
- 对比模型及结果: Fable 5 Index 60 / GDPval 1750；GPT-5.6 Sol Index 59 / GDPval 1748；K2.6 Index 54 / GDPval 1191
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA Intelligence Index v4.1 含 9 项评测（GDPval-AA v2、τ³-Banking、Terminal-Bench v2.1、SciCode、HLE、GPQA Diamond、CritPt、AA-Omniscience、AA-LCR）
- 是否官方自测: 否（AA 独立数据，媒体转述）
- 可疑评测条件差异: nxcode 同日文章称 K3 在 AA 页面展示的同类模型中"排第四"——排名口径（全部模型 vs 页面展示队列）或快照时间不同；Fable 5 GDPval 此处为 1750，与官方表 1760、llm-stats 1815 均不同（Elo 快照漂移）
- 能支持什么: AA 第三方确认 K3 处于前沿梯队第 3-4 名区间；知识工作两个 Elo 指标较 K2.6 有大幅代际提升
- 不能证明什么: 第 3 与第 4 的口径分歧无法在当前快照下仲裁；媒体转述未附 AA 原始图表数据
- 可信度: 中
- 限制说明: 二手转述；GDPval 的 K2.6 基数（1191）与 llm-stats（1202）略有出入，进一步说明 Elo 动态性

### RES-06
- 能力类别: 深度研究与知识工作
- 具体主张: Kimi K3 在 SpreadsheetBench 2（电子表格分析与编辑 agentic 任务）得分 34.8，为官方表内该项第一，以 0.1 分险胜 Fable 5（34.7*）
- 证据等级: A
- 来源名称: Kimi K3 Tech Blog 完整 benchmark 表（脚注 10）
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 (max)
- Benchmark 或真实任务名称: SpreadsheetBench 2
- K3 的结果: 34.8
- 对比模型及结果: Fable 5 34.7*；GPT 5.6 Sol 32.4*；Opus 4.8 31.6*；GPT 5.5 29.1*；GLM-5.2 28.1
- 测试条件（Harness / 思考强度 / 上下文管理等）: 脚注 10：K3、GLM-5.2、Opus 4.8、Fable 5 用 Claude Code harness 评测；GPT 5.5 与 GPT 5.6 Sol 用 Codex harness；对手分数带星号
- 是否官方自测: 是
- 可疑评测条件差异: 对手分数带星号（官方未在脚注展开星号含义）；K3 与 Fable 5 差距仅 0.1 分，无置信区间披露，单题成败即可逆转排名；harness 混用（Claude Code vs Codex）
- 能支持什么: 在官方自测口径下，K3 的表格处理能力与 Fable 5 基本打平、明显强于其余对比模型
- 不能证明什么: 0.1 分不构成统计意义上的领先；未见第三方同条件复现
- 可信度: 中
- 限制说明: 官方自测 + 星号口径不明；需等待评测方独立榜单收录 K3

### RES-07
- 能力类别: 深度研究与知识工作
- 具体主张: 第三方镜像站 BenchLM 的 SpreadsheetBench 2 页面收录 Kimi K3 = 34.8%，为当前唯一收录模型（"1 model"），并注明"Moonshot evaluates Kimi K3 with the Claude Code harness"，将该值存为"display-only"（仅展示、不参与排名计分）
- 证据等级: B
- 来源名称: SpreadsheetBench 2 Leaderboard & Scores — BenchLM
- 发布机构或作者: BenchLM.ai
- 原始页面地址: https://benchlm.ai/benchmarks/spreadsheetBench2
- 发布日期: 2026-07-16（Data verified July 16, 2026）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: SpreadsheetBench 2
- K3 的结果: 34.8%（public snapshot 唯一数值）
- 对比模型及结果: 无（榜单仅 K3 一个模型）
- 测试条件（Harness / 思考强度 / 上下文管理等）: BenchLM 注明 Claude Code harness，与官方脚注 10 一致
- 是否官方自测: 底层是（BenchLM 明确标注该值为 provider-exact / display-only evidence）
- 可疑评测条件差异: 无其他模型同榜，无法横向比较；"display-only"状态说明第三方尚未独立运行该 benchmark
- 能支持什么: 官方 34.8 的数值与 harness 口径被第三方站点原样收录，无篡改
- 不能证明什么: 第三方未独立验证该分数；榜单只有 K3 一家恰恰说明"第一"暂无竞争语境
- 可信度: 中
- 限制说明: 镜像性质；印证"34.8 为厂商自测值"这一归因判断

### RES-08
- 能力类别: 深度研究与知识工作
- 具体主张: 官方表中 DeepSearchQA（f1-score）K3 = 95.0，高于 Fable 5（94.2）与 Opus 4.8（93.1），GPT 5.6 Sol 与 GPT 5.5 无数据（"—"）；注意官方仅公布 f1 口径，未公布 accuracy 口径
- 证据等级: A
- 来源名称: Kimi K3 Tech Blog 完整 benchmark 表
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 (max)
- Benchmark 或真实任务名称: DeepSearchQA（f1-score）
- K3 的结果: f1 = 95.0；accuracy 未公布
- 对比模型及结果: Fable 5 f1 = 94.2；Opus 4.8 f1 = 93.1；GPT 5.6 Sol / GPT 5.5 / GLM-5.2 均为"—"
- 测试条件（Harness / 思考强度 / 上下文管理等）: K3 博客对 DeepSearchQA 无任何脚注说明（harness、上下文管理、题目来源均未披露）；参照 K2.6 博客做法：K2.6 当时未做上下文管理、超长任务直接记为失败，且对手分数引自"Claude Opus 4.7 System Card"
- 是否官方自测: 是
- 可疑评测条件差异: ①两种口径问题：K2.6 官方曾同时公布 DeepSearchQA f1（92.5）与 accuracy（83.0），两者相差 9.5 分；K3 只公布了明显更高的 f1 口径（95.0），accuracy 口径缺席，存在选择性披露更漂亮口径的嫌疑；②对手只有两个模型有分数，GPT 系缺席；③无脚注，测试条件不透明
- 能支持什么: 在官方自测的 f1 口径下，K3 的深度搜索问答能力略优于 Fable 5 / Opus 4.8
- 不能证明什么: 不能证明 K3 在 accuracy 口径下同样领先（K2.6 时代两口径差距近 10 分）；不能证明对 GPT 系模型的优势
- 可信度: 中
- 限制说明: 任务简报关注的"f1 与 accuracy 两种口径"核查结论：官方对 K3 只报了 f1；DeepSearchQA 非广泛通行的公开榜单，未找到第三方对 K3 的独立复测

### RES-09
- 能力类别: 深度研究与知识工作
- 具体主张: 核查结论——WideSearch 未出现在 Kimi K3 官方 benchmark 表中；上一代 K2.6 官方表曾报告 WideSearch (item-f1) = 80.8（对比 K2.5 的 72.7，GPT-5.4 / Opus 4.6 / Gemini 3.1 Pro 均为"—"）
- 证据等级: A（基于对两代官方博客全文的直接核查）
- 来源名称: Kimi K3 Tech Blog（缺席事实）+ Kimi K2.6 Tech Blog（前代数据）
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3 ；https://www.kimi.com/blog/kimi-k2-6
- 发布日期: 2026-07-16（K3）/ 2026-04-20（K2.6）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 (max)；Kimi K2.6
- Benchmark 或真实任务名称: WideSearch（item-f1）
- K3 的结果: 未公布（官方表无此行）
- 对比模型及结果: K2.6 官方值 80.8；WideSearch 原论文（arXiv 2508.07999，字节 Seed 团队）中 Kimi K2 单智能体 Success Rate 仅 1.1%（Avg@4）、Item F1 约 54.4（Avg@4），o3 成功率 4.5% 为最佳
- 测试条件（Harness / 思考强度 / 上下文管理等）: K2.6 当时用"hide tool result"上下文管理；WideSearch 论文用 Bing Search API + 网页读取工具的最朴素单/多智能体框架
- 是否官方自测: 不适用（缺席本身即发现）
- 可疑评测条件差异: 可能原因：K3 发布表改换了 agentic 评测组合（新增 AA-Briefcase、JobBench、Automation Bench 等）；也可能 WideSearch 成绩不利于叙事而未列入——无法从现有材料区分，两种可能都记录
- 能支持什么: 任务简报中"WideSearch"一项对 K3 无官方数据可查；任何宣称 K3 WideSearch 分数的说法当前都无来源
- 不能证明什么: 不能证明 K3 在 WideSearch 上弱或强；缺席≠失败
- 可信度: 高（关于"缺席"这一事实）
- 限制说明: WideSearch 论文（2025-08，字节）显示该 benchmark 上所有模型成功率都极低（最佳 5.1% Pass@4），与厂商常用的 item-f1 口径差异巨大，即便日后补报也需注意口径

### RES-10
- 能力类别: 深度研究与知识工作
- 具体主张: 官方表中 HLE-Full w/ tools（人类最后考试·带工具）K3 = 56.0，低于 Fable 5（63.0）与 GPT 5.6 Sol（58.0），高于 Opus 4.8（57.9* 原文如此）与 GPT 5.5（52.2*）；不带工具 HLE-Full K3 = 43.5
- 证据等级: A
- 来源名称: Kimi K3 Tech Blog 完整 benchmark 表
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 (max)
- Benchmark 或真实任务名称: HLE-Full / HLE-Full w/ tools（Humanity's Last Exam，2500 题）
- K3 的结果: 带工具 56.0；不带工具 43.5
- 对比模型及结果: 带工具：Fable 5 63.0、GPT 5.6 Sol 58.0、Opus 4.8 57.9*、GPT 5.5 52.2*；不带工具：Fable 5 53.3、GPT 5.6 Sol 44.5、Opus 4.8 49.8*、GPT 5.5 41.4*
- 测试条件（Harness / 思考强度 / 上下文管理等）: 官方未给 HLE 专项脚注（工具配置、上下文管理、最大生成长度均未披露；K2.6 时代曾披露带工具时最大生成 262,144 token、只保留最近一轮工具消息的上下文策略）
- 是否官方自测: 是
- 可疑评测条件差异: ①官方表内 GPT 5.6 Sol 不带工具 = 44.5，而 AA 的 HLE 榜单页显示 GPT-5.6 Sol (max) = 47.2；官方表 Opus 4.8 = 49.8* 而 AA 页显示 45.7——对手分数与第三方榜单不一致，来源与快照不同；②官方表中 Opus 4.8 带工具 57.9 高于 K3 的 56.0，与"K3 全面超 Opus 4.8"的媒体标题相矛盾（媒体普遍未提此项）
- 能支持什么: K3 带工具 HLE 处于前沿梯队但未领先；官方自测口径下与 Opus 4.8 互有胜负
- 不能证明什么: 无第三方对 K3 的 HLE 独立复测（Scale/CAIS 官方榜单与 BenchLM 快照中均未出现 K3）；自测条件不透明
- 可信度: 中
- 限制说明: 历史教训见 RES-19：K2 时代官方 HLE 自报与独立测试曾差 21 分，自测 HLE 类分数需谨慎对待

### RES-11
- 能力类别: 深度研究与知识工作
- 具体主张: 官方表中 BrowseComp（浏览环境复杂信息检索，深度研究核心代理指标）K3 = 91.2，为表内第一（GPT 5.6 Sol 90.4、Fable 5 88.0、Opus 4.8 84.3）
- 证据等级: A
- 来源名称: Kimi K3 Tech Blog 完整 benchmark 表（脚注 13）
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 (max)
- Benchmark 或真实任务名称: BrowseComp
- K3 的结果: 91.2（300K 压缩策略下）；90.4（1M 全上下文、不做上下文管理）
- 对比模型及结果: GPT 5.6 Sol 90.4；Fable 5 88.0；Opus 4.8 84.3；GPT 5.5 84.4；对手分数引自 anthropic.com 与 openai.com 官方页面
- 测试条件（Harness / 思考强度 / 上下文管理等）: 脚注 13：采用 Claude 模型卡同款上下文压缩策略、300K token 触发；官方同时披露 1M 无压缩下 K3 = 90.4
- 是否官方自测: 是
- 可疑评测条件差异: ①BenchLM 的 BrowseComp 榜单（2026-07-16 快照）显示 GPT-5.6 Sol = 92.2 领先、K3 = 91.2 第二——与官方表内 GPT 5.6 Sol = 90.4 冲突，"K3 第一"只在官方选用的对手快照下成立；②压缩策略本身影响分数（300K 压缩 91.2 vs 1M 无压缩 90.4），与其他模型所用策略未必一致
- 能支持什么: K3 的浏览检索能力处于第一梯队，官方自测与第三方镜像的 K3 数值一致（91.2）
- 不能证明什么: 不能稳定支持"K3 BrowseComp 全球第一"——第三方快照下 GPT-5.6 Sol 更高；压缩策略差异影响可比性
- 可信度: 中
- 限制说明: 典型的榜单快照冲突案例；BenchLM 注明该榜"接近饱和，前 3 名仅差 2.1 分"

### RES-12
- 能力类别: 深度研究与知识工作
- 具体主张: 官方表中 DECK-Bench（Internal，内部评测）K3 = 73.5，低于 GPT 5.6 Sol（74.7），高于 Fable 5（73.0）、GPT 5.5（68.2）、GLM-5.2（68.6）、Opus 4.8（66.9）
- 证据等级: A（官方一手；但为内部 benchmark）
- 来源名称: Kimi K3 Tech Blog 完整 benchmark 表
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 (max)
- Benchmark 或真实任务名称: DECK-Bench（Internal）
- K3 的结果: 73.5
- 对比模型及结果: GPT 5.6 Sol 74.7；Fable 5 73.0；GPT 5.5 68.2；GLM-5.2 68.6；Opus 4.8 66.9
- 测试条件（Harness / 思考强度 / 上下文管理等）: 无任何脚注——DECK-Bench 测什么、多少任务、什么 harness、如何打分，发布材料均未说明
- 是否官方自测: 是（且为内部自建评测）
- 可疑评测条件差异: 评测定义本身不公开；对手模型在内部评测上的分数如何获得（自跑？引用？）未说明
- 能支持什么: 仅能支持"官方宣称在自家内部评测上 K3 排第 2"这一主张的存在
- 不能证明什么: 一切外部结论——无法独立审计（见 RES-13），不能作为 K3 知识工作能力的独立证据
- 可信度: 低
- 限制说明: 任务简报关注的"73.5（内部）"属实存在；值得注意官方自家评测上 K3 仍输给 GPT 5.6 Sol，这一点反而增加了该数字的些许可信度（非全表第一）

### RES-13
- 能力类别: 局限与失败（评测方法论批评）
- 具体主张: nxcode 评测指南明确指出：官方发布材料中的内部 benchmark——Knowledge Work Bench、Kimi Code Bench 2.0、DECK-Bench 与 PerceptionBench——"无法从发布材料独立审计"（内部的……也无法从发布材料独立审计）；官方知识工作一节只给出"内部评测稳定提升"的文字加一张图，没有数据集、验证器或方法披露
- 证据等级: C（专业工程媒体的系统性分析，推理过程可检查）
- 来源名称: Kimi K3 Benchmark 怎么看：面向编程智能体的评估指南
- 发布机构或作者: NxCode（nxcode.io）
- 原始页面地址: https://www.nxcode.io/zh/resources/news/kimi-k3-benchmarks-coding-agent-evaluation-guide-2026
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: Knowledge Work Bench / Kimi Code Bench 2.0 / DECK-Bench / PerceptionBench（均为内部）
- K3 的结果: KCB 2.0 = 72.9；DECK-Bench = 73.5（官方表）；Knowledge Work Bench 仅见于博客"内部评测"配图，无分数表
- 对比模型及结果: 官方表内 KCB 2.0 中 Fable 5 = 76.9 高于 K3
- 测试条件（Harness / 思考强度 / 上下文管理等）: nxcode 指出官方表混用 Kimi Code、Claude Code、Codex、Terminus 与 mini-SWE-agent，思考强度、回退、工具循环、上下文策略均不一致
- 是否官方自测: 被批评对象均为官方内部评测
- 可疑评测条件差异: 内部评测无公开数据集与验证器；混合 harness 使模型间差异无法归因于模型本身
- 能支持什么: 任务简报问题③的答案——"知识工作"类内部 benchmark 为何无法独立审计：数据集未公开、验证器未公开、方法未披露、无第三方轨迹；nxcode 明确提出应等待独立榜单、轨迹、费用与置信区间
- 不能证明什么: 不能证明内部分数是假的，只能证明其不可核验
- 可信度: 高（作为方法论批评）
- 限制说明: nxcode 原文焦点在编程维度，但"内部评测无法审计"的批评明确覆盖 Knowledge Work Bench 与 DECK-Bench；该文同时肯定"K3 已从值得关注的发布变成值得测试的模型"

### RES-14
- 能力类别: 深度研究与知识工作（独立第三方运行特征）
- 具体主张: nxcode 转述 Artificial Analysis 独立测量的运行数据：K3 输出速度 62 token/s（低于同档中位数约 72）；完整评测产生约 1.3 亿输出 token（中位数约 6300 万）；估算总费用 2690.80 美元；AA 因权重未发布将 K3 暂标为 proprietary；nxcode 称 K3 在 AA 第四版综合智能指数得 57 分、在页面展示队列中排第 4
- 证据等级: C（媒体转述 AA 独立数据）
- 来源名称: Kimi K3 Benchmark 怎么看：面向编程智能体的评估指南
- 发布机构或作者: NxCode（nxcode.io）
- 原始页面地址: https://www.nxcode.io/zh/resources/news/kimi-k3-benchmarks-coding-agent-evaluation-guide-2026
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（API，max thinking）
- Benchmark 或真实任务名称: Artificial Analysis Intelligence Index（运行成本与速度测量）
- K3 的结果: Index 57；62 tok/s；约 1.3 亿输出 token；评测成本约 $2690.80
- 对比模型及结果: 同档输出速度中位数约 72 tok/s；输出 token 中位数约 6300 万
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 标准评测管线；K3 当前仅 max thinking 档
- 是否官方自测: 否（AA 独立测量，媒体转述）
- 可疑评测条件差异: 排名冲突——officechai 称 K3 排第 3（Fable 5 = 60、GPT-5.6 Sol = 59），nxcode 称排第 4；可能原因：统计队列不同（是否含某些展示模型）或榜单快照时间差数小时
- 能支持什么: 知识工作的高分数伴随高推理成本——输出量大（约 2 倍中位数）、速度慢于中位数、单次评测费用高，知识工作场景采用 K3 需核算"每个可验收成果的成本"
- 不能证明什么: 不能据此判断单位成本优劣（高解决率可能摊薄成本）；$2690.80 为估算值
- 可信度: 中
- 限制说明: 二手转述；AA 原页数值未能直接抓取验证

### RES-15
- 能力类别: 产品能力（Kimi Work 知识工作案例）
- 具体主张: 官方案例 1：Kimi Work 中的 K3 生成"推理芯片四十二年"交互式行研网站——120+ 轮递归自我改进、2800+ 次网页搜索/抓取、1100+ 次终端数据拉取、处理 87 份季报与 99 份原始 PDF 合计 1.1 万+ 页；该报告有公开链接，本轮已实际打开验证其真实存在且内容完整
- 证据等级: A（官方案例）+ 产出物公开可检查（过程数字不可核验）
- 来源名称: Kimi K3 Tech Blog 知识工作案例 + asic42cn.ok.kimi.link 交互报告
- 发布机构或作者: Moonshot AI（Kimi Work 产品产出）
- 原始页面地址: https://www.kimi.com/blog/kimi-k3 ；https://asic42cn.ok.kimi.link/
- 发布日期: 2026-07-16（博客）；报告自身标注"数据截至 2026-07-12，更新于 2026-07-14"
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（Kimi Work 环境）
- Benchmark 或真实任务名称: 真实任务——覆盖 1985-2026 年 ASIC/推理芯片行业的咨询级交互研究报告
- K3 的结果: 交付一个完整交互网站：六个时间窗口复盘 + S10 共识压力测试 + §9 双情景裁决（基准 3.0-4.3×，终止开关 +14%）+ §10 证伪触发器监测板 + 附录出处纪律（24 条一手引文、7 条全文呈现、每个数字标注四类出处与日期）
- 对比模型及结果: 无（单模型展示）
- 测试条件（Harness / 思考强度 / 上下文管理等）: Kimi Work 产品环境；过程指标（120+ 轮迭代、2800+ 搜索、1100+ 终端拉取）为官方自述，无轨迹公开
- 是否官方自测: 是
- 可疑评测条件差异: 无对照组；"资深研究员需一到两周"类对比无第三方计时
- 能支持什么: K3 在 Kimi Work 中确实能产出结构完整、带出处纪律、公开可访问的长篇交互式行研产品——产出物本身可被任何人打开核验内容质量，这比单纯 benchmark 数字更可检查
- 不能证明什么: 过程数字（搜索次数、迭代轮数、耗时）无法核验；报告内容的 factual 准确性未经系统抽查；不能证明同类产出可稳定复现（单次展示）
- 可信度: 中（产出存在性高可信；过程与普遍性低可信）
- 限制说明: 报告附录自述"可视化参考 ai-2040.com 的叙事仪表盘模式"并含"Kimi Research"类综合出处；属官方精选最佳案例（best-case showcase）

### RES-16
- 能力类别: 产品能力（Kimi Work 其他知识工作案例与媒体核查）
- 具体主张: 官方知识工作案例还包括：可控核聚变咨询式行研（时间线/漏斗图/甘特图/发布级 slides）、GWTC-5 引力波分析（391 事件、20+ 并发子智能体、7 图 2 表、综合 10+ 论文）、3Blue1Brown 风格自架构讲解视频（4 分半）、从 56 段素材自剪品牌预告片；媒体（网易科技）明确指出"上述案例均来自月之暗面的官方展示，尚缺少外部机构对过程和结果的独立复现"
- 证据等级: A（官方案例）/ C（媒体的核查性表述）
- 来源名称: Kimi K3 官方博客中文版（新浪转载）+ 网易《Kimi K3 杀疯了》报道
- 发布机构或作者: Moonshot AI；网易科技自媒体
- 原始页面地址: https://finance.sina.com.cn/roll/2026-07-17/doc-iniiahrn1287046.shtml ；https://www.163.com/dy/article/L21D3A760511D6RL.html
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（Kimi Work）
- Benchmark 或真实任务名称: 真实任务——行研报告、科学分析、动态图形视频、视频剪辑
- K3 的结果: 官方案例均宣称完成；视频类产出（预告片）随发布公开可见
- 对比模型及结果: 官方称高密度短视频"有经验剪辑师需 1-2 个工作日，新手 3-5 天"
- 测试条件（Harness / 思考强度 / 上下文管理等）: Kimi Work / 接入 Blender MCP；无过程轨迹
- 是否官方自测: 是
- 可疑评测条件差异: 精选案例无对照；视频剪辑类"节省工时"对比无第三方验证
- 能支持什么: 官方在知识工作/动态图形视频方向的产品意图与单点展示存在；至少一家媒体明确标注了"缺独立复现"，符合尽调所需的对冲表述
- 不能证明什么: 产出的稳定性、可复现性与内容准确性；GWTC-5 分析的科学正确性无外部评审
- 可信度: 中-低
- 限制说明: 除 ASIC 报告（RES-15）与预告片视频外，核聚变报告与 GWTC-5 分析未发现公开可访问的完整产出链接

### RES-17
- 能力类别: 产品能力（深度研究产品形态）
- 具体主张: Kimi 官方帮助文档披露"深度研究"产品的工作链路数字：每任务平均 23 步推理、规划 74 个关键词、找到 206 个网址并筛选前 3.2%、报告平均万字以上、平均引用约 26 个可溯源信源（内嵌高亮跳转）；交付物为文本报告 + 可交互可视化报告两份；执行 10-25 分钟异步运行
- 证据等级: A（官方产品文档）
- 来源名称: Kimi 深度研究是什么？产品介绍与使用方法
- 发布机构或作者: Kimi / Moonshot AI 官方帮助中心
- 原始页面地址: https://www.kimi.com/zh-cn/help/deep-research/deep-research-overview
- 发布日期: 2026-07-13（页面更新）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi-Researcher 模型（文档未标注 K3；深度研究功能由 Kimi-Researcher 驱动）
- Benchmark 或真实任务名称: 产品功能描述（非 benchmark）
- K3 的结果: 不适用（文档面向深度研究功能整体）
- 对比模型及结果: 无
- 测试条件（Harness / 思考强度 / 上下文管理等）: 异步执行；不适用场景明确列出（创意写作、娱乐问题、固定模板 PPT）
- 是否官方自测: 是（产品文档）
- 可疑评测条件差异: 平均数字为官方运营口径，无审计
- 能支持什么: Kimi 深度研究产品的设计形态与官方承诺的可溯源性（引用内嵌、高亮原文）是可检查的产品级主张——用户可逐条点开引用验证
- 不能证明什么: 23 步/74 词/206 网址等运营均值无法外部核验；文档未承诺由 K3 驱动该功能
- 可信度: 中
- 限制说明: 深度研究功能与 K3 的关系在文档中未写明，归因到 K3 需谨慎；该功能 2025-06 起以 Kimi-Researcher（K2 时代）运营

### RES-18
- 能力类别: 深度研究与知识工作（第三方用户实测，前代产品）
- 具体主张: 开发者一手实测（K2 时代 Kimi Researcher 内测）：Kimi 深度研究在检索准确性上避免了 ChatGPT/Gemini 把"YU7"误纠正为"SU7"的主体性错误；Kimi 默认额外自动生成约 1500 行代码的可视化网页报告；评价"搜索广度深度与 ChatGPT/Gemini 差不多，写作能力稍弱，但可视化交付更友好"；用 BrowseComp 真题做了对比测试
- 证据等级: C（开发者完整操作记录，含可检查的过程描述）
- 来源名称: Kimi 深度研究一手实测，横评对决 ChatGPT、Gemini Deep Research
- 发布机构或作者: 腾讯云开发者社区专栏作者（微信公众号同步）
- 原始页面地址: https://cloud.tencent.com/developer/article/2652153
- 发布日期: 2025-06-29（原始发表）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi-Researcher（K2 时代，非 K3）
- Benchmark 或真实任务名称: 真实任务横评（汽车选购、冷门检索、BrowseComp 真题）
- K3 的结果: 不适用（前代）；记录价值在于产品线的第三方实测传统与已暴露短板
- 对比模型及结果: ChatGPT Deep Research、Gemini Deep Research：两者在汽车案例中把研究主体搞错（0 分）；Kimi 未犯该错误
- 测试条件（Harness / 思考强度 / 上下文管理等）: 内测资格实测一周余，多 case；题目部分公开
- 是否官方自测: 否
- 可疑评测条件差异: 内测版本；作者承认主观评价成分
- 能支持什么: Kimi 深度研究产品线在第三方实测中展现过真实可用的检索-写作-可视化交付链路；K3 的知识工作叙事有产品线延续性支撑
- 不能证明什么: 不能直接外推到 K3 的表现；"写作能力稍弱"的前代短板是否在 K3 解决需新实测
- 可信度: 中
- 限制说明: 前代产品证据，仅作背景与产品线延续性参考，不得作为 K3 能力的主要依据

### RES-19
- 能力类别: 局限与失败（自报分数的历史教训）
- 具体主张: MindStudio 分析：Moonshot 发布 Kimi K2 时官方 benchmark 卡列出 HLE 约 50%，独立测试者复测仅得 29.4%——21 分差距；文章归因于提示词格式、采样设置、pass@k 口径、测试时算力、谁施测等评测选择差异
- 证据等级: C（专业媒体对独立测试的报道，方法论讨论可检查）
- 来源名称: What Is the Humanities Last Exam Benchmark? How Independent Testing Revealed a 21-Point Score Inflation
- 发布机构或作者: MindStudio（AI 工具公司博客）
- 原始页面地址: https://www.mindstudio.ai/blog/humanities-last-exam-benchmark-score-inflation-explained
- 发布日期: 2026-04-07
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K2（历史案例，非 K3）
- Benchmark 或真实任务名称: HLE（Humanity's Last Exam）
- K3 的结果: 不适用；作为评估 K3 自报 HLE w/ tools 56.0（RES-10）时的历史参照
- 对比模型及结果: K2 自报 ~50% vs 独立复测 29.4%
- 测试条件（Harness / 思考强度 / 上下文管理等）: 文章列举差异来源：prompt 模板、温度、pass@1 vs 多数投票、上下文窗口、施测方利益
- 是否官方自测: 对照两方（官方自报 vs 独立复测）
- 可疑评测条件差异: 即文章主题本身
- 能支持什么: 对 K3 所有官方自测分数（DeepSearchQA 95.0、HLE w/ tools 56.0、内部 benchmark）保持方法学警惕是有历史依据的；独立复测与官方自报可能出现两位数的系统性差距
- 不能证明什么: 不能证明 K3 的分数也存在同样幅度的虚高；K2 与 K3 相隔一年，Moonshot 披露实践已有改进（K3 脚注披露了 harness 与上下文策略）
- 可信度: 中
- 限制说明: 独立复测方在文中未具名，29.4% 的原始测试记录未随文公开；作为反面证据的权重应低于直接评测

---

## 补充说明：任务简报预定数字的核查结论

- "GDPval-AA v2 = 1687 Elo"：**未验证**。官方博客与 llm-stats 均为 1668.0；officechai 转述 AA 同为 1668。未找到任何 1687 的来源。
- "AA-Briefcase = 1527，第 2 名"：**排名属实、数值未验证**。官方博客与 officechai 均为 1548.0，第 2 名（仅次于 Fable 5 1583）成立；未找到任何 1527 的来源。
- "DeepSearchQA 95.0"：数值属实，但为 **f1 口径**；accuracy 口径官方对 K3 未公布（K2.6 曾公布 f1 92.5 / accuracy 83.0 双口径）。
- "WideSearch"：**K3 官方表无此项**，任何 K3 WideSearch 分数均无来源。
- "SpreadsheetBench 2 34.8"：属实，官方自测（Claude Code harness），第三方仅镜像收录（display-only）。
- "Knowledge Work Bench / DECK-Bench 73.5（内部）"：DECK-Bench 73.5 见官方表（标注 Internal）；Knowledge Work Bench 无分数表、仅博客配图提及；两者均不可独立审计（nxcode 点名）。
