# 10_independent.md — Kimi K3 独立评测机构核验（研究员：独立评测机构研究员）

## 研究范围说明

本文件系统核验独立评测机构对 Kimi K3（Moonshot AI，2026-07-16 发布）的评测结果，覆盖：Artificial Analysis（Intelligence Index / Coding Index / Agentic Index / GDPval-AA v2 / AutomationBench-AA / τ³-Banking / 速度、价格、token 用量评价）、Vals AI（Vals Index 总榜、Terminal-Bench 2.1 托管榜）、Arena.ai / LMArena（Frontend Code Arena、文本总榜）、BenchLM（模型页 provenance 记录与博客分析）、llm-stats.com（聚合榜）、LiveBench（阴性结果）。

方法纪律：所有机构页面均用 kimi_fetch_v2 实际打开；arena.ai 与 lmarena.ai 直连被拒（403 / 网络错误），其数字改由 Arena 官方公告转引（经 BenchLM 博客）+ 两处独立转述交叉确认，并在条目内注明；所有分数以抓取时刻（2026-07-17）页面状态为准。

总体结论先行：K3 的独立评测画像为「综合智能前沿第 4（AA 57 分）／Vals 综合第 2（74.70%，与第 1 名差距小于误差）／Arena 前端偏好第 1（1679 Elo）但文本总榜仅约第 9（1486 Elo）／AutomationBench-AA 第 1（52.7%）」，同时 AA 实测其输出 token 用量为中位数 2 倍以上、速度慢于均值、定价偏高。中文媒体流传的「AA 第 3」「GDPval 仅次于 Fable 5」与 AA 官网逐条排名不符，已在条目中双向记录。

## 实际使用过的搜索关键词清单

1. `Artificial Analysis Kimi K3 Intelligence Index`
2. `Kimi K3 benchmark evaluation Moonshot AI July 2026`
3. `LMArena WebDev leaderboard Kimi K3`
4. `Vals AI leaderboard Kimi K3`
5. `LiveBench Kimi K3 livebench.ai`
6. `"kimi k3" OR "kimi-k3" livebench leaderboard score`

## 实际打开过的 URL 清单（含失败记录）

成功打开并阅读：
1. https://artificialanalysis.ai/models/kimi-k3 — AA K3 模型页（Intelligence Index 57、#4/189、速度/价格/冗长度）
2. https://artificialanalysis.ai/leaderboards/models — AA 总榜（前 5 名逐条排名）
3. https://artificialanalysis.ai/evaluations/gdpval-aa — GDPval-AA v2 完整榜单（162 条）
4. https://artificialanalysis.ai/evaluations/automationbench-aa — AutomationBench-AA 榜单与方法
5. https://artificialanalysis.ai/evaluations/tau3-banking — τ³-Banking 页（分数为 JS 渲染，文本未含数值）
6. https://www.vals.ai/models/kimi_kimi-k3 — Vals K3 模型页（74.70% ±0.96，分榜排名）
7. https://www.vals.ai/home — Vals 首页（Vals Index 更新至 7/9/2026 区块）
8. https://www.vals.ai/benchmarks/terminal-bench-2-1 — Vals Terminal-Bench 2.1 榜（Key Takeaways 未含 K3，见 IND-09 冲突）
9. https://benchlm.ai/models/kimi-3 — BenchLM K3 模型页（52 行 provenance 全记录）
10. https://benchlm.ai/blog/posts/kimi-3-release-data-coming-soon — BenchLM 发布日分析
11. https://llm-stats.com/ — LLM Stats 聚合榜（330 模型，K3 第 7）
12. https://rohitai.com/blog/kimi-k3-open-model-harness-contract — 独立开发者深度分析（含 Arena/Vals/AA 快照与 Willison 实测转述）
13. https://livebench.ai — LiveBench 首页（JS 空壳，无内容）
14. https://github.com/LiveBench/LiveBench/blob/main/changelog.md — LiveBench 更新日志（经搜索摘要阅读，最新任务更新 2026-01-08，无 K3）

打开失败：
- https://arena.ai/leaderboard — 403
- https://arena.ai/leaderboard/code — 403
- https://lmarena.ai/leaderboard — 网络错误

仅经搜索摘要获取、未打开全文（已在条目内标注为转述）：finance.sina.com.cn、163.com、tech.ifeng.com、m.sohu.com（四篇同源中文实测稿）；arena.ai/leaderboard 搜索快照；openlm.ai/kimi-k3（官方 benchmark 表镜像）；gmicloud.ai、 digitalapplied.com（对比分析稿）。

---

### IND-01
- 能力类别: 推理与指令遵循（综合智能指数）
- 具体主张: Kimi K3 在 Artificial Analysis Intelligence Index v4.1 得 57 分，AA 总榜 148 个上榜模型中列第 4；K3 模型页另标注「# 4 / 189」（同价位推理模型对比类口径）
- 证据等级: B
- 来源名称: Artificial Analysis LLM Leaderboard；Kimi K3 model page
- 发布机构或作者: Artificial Analysis
- 原始页面地址: https://artificialanalysis.ai/leaderboards/models ; https://artificialanalysis.ai/models/kimi-k3
- 发布日期: 页面动态更新；K3 数据 2026-07-16 上线（模型页标 "Released July 16, 2026"）
- 获取日期: 2026-07-17
- 涉及模型版本: kimi-k3（reasoning 版本；AA 注明该页展示 reasoning 版）
- Benchmark 或真实任务名称: Artificial Analysis Intelligence Index v4.1（9 项合成：GDPval-AA v2、τ³-Banking、Terminal-Bench v2.1、SciCode、Humanity's Last Exam、GPQA Diamond、CritPt、AA-Omniscience、AA-LCR）
- K3 的结果: 57 分，第 4 / 148 上榜（模型页对比类 #4/189）；同页注明「well above average（同类均值 30）」
- 对比模型及结果: 1. Claude Fable 5 (Adaptive Reasoning, Max Effort, Opus 4.8 Fallback) 60；2. GPT-5.6 Sol (max) 59；3. GPT-5.6 Sol (xhigh) 58；5. GPT-5.6 Sol (high) 56；开放权重第一为 GLM-5.2 (max) 51（AA 原话：K3 之后开放权重榜由 GLM-5.2 领跑）
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 独立评测，走 Kimi 官方 API；K3 公开 API 目前仅 max reasoning effort（无档位可调）
- 是否官方自测: 否
- 可疑评测条件差异: 中文媒体普遍表述为「57 分排第三」（见 IND-02），与 AA 官网逐条排名 #4 不符；可能原因：媒体按「模型家族」去重（Fable / Sol / K3 = 第 3），或未区分 Sol 的 max / xhigh 两个独立条目；148 与 189 两个分母分别是「上榜模型总数」与「模型页对比类」
- 能支持什么: K3 综合智能进入前沿第一梯队，位于 Fable 5 与 Sol 高档位之后、Sol (high) 之前；若 7-27 权重兑现，将成为 AA 榜上分数最高的开放权重模型（57 > GLM-5.2 的 51）
- 不能证明什么: 「K3 全球第三」；K3 在所有 9 个子项上均超过 Opus 4.8 / GPT-5.5
- 可信度: 高
- 限制说明: 指数为 AA 自定义权重的合成；部分子项（GDPval-AA、τ³-Banking、AA-Omniscience 等）为 AA 私有实现，不可完全复现

### IND-02
- 能力类别: 推理与指令遵循（冲突口径记录）
- 具体主张: 中文媒体称「K3 以 57 分在 Artificial Analysis Intelligence Index 排第三，仅次于 Claude Fable 5 和 GPT-5.6 Sol，领先 Opus 4.8、GPT-5.5」；另有媒体称「GDPval v2 上 K3 Elo 1668，仅次于 Fable 5」
- 证据等级: C
- 来源名称: 《连夜实测 Kimi K3，建议改名 Kable》（新浪/搜狐/凤凰/网易同源转载）；《Kimi K3，冲上全球第一梯队》（网易）
- 发布机构或作者: 新浪科技等（原始作者未署名，多平台同稿）
- 原始页面地址: https://finance.sina.com.cn/tech/roll/2026-07-17/doc-iniianxe7431251.shtml ; https://www.163.com/dy/article/L21F6M7N0556703U.html
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17（经搜索摘要获取，未打开全文）
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: AA Intelligence Index；GDPval v2（转述）
- K3 的结果: 57 分「第三」（转述）；GDPval v2 Elo 1668「仅次于 Fable 5」（转述）
- 对比模型及结果: Fable 5、GPT-5.6 Sol 在前；Opus 4.8、GPT-5.5 在后（转述）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 未说明
- 是否官方自测: 否（媒体转述 AA 数据）
- 可疑评测条件差异: 分数 57 与 AA 官网一致，但名次「第三」与 AA 官网 #4 不符（IND-01）；「GDPval 仅次于 Fable 5」与 AA 榜单 GPT-5.6 Sol (max) 1743、Sol (xhigh) 1702 均高于 K3 1668 不符（IND-03）。可能原因：按模型家族去重计数、截图时点早于 Sol 高档位入库、或未区分 effort 档位
- 能支持什么: 媒体传播口径的存在及其与一手来源的偏差形态
- 不能证明什么: 任何精确排名（媒体未附可检查方法）
- 可信度: 中
- 限制说明: 同源多平台转载，实为一条证据而非四条独立证据

### IND-03
- 能力类别: 深度研究与知识工作
- 具体主张: GDPval-AA v2 榜单上 Kimi K3 以 1668 Elo 列全表第 4（162 个条目），仅次于 Fable 5 与 GPT-5.6 Sol 的两个档位
- 证据等级: B
- 来源名称: GDPval-AA v2 Leaderboard
- 发布机构或作者: Artificial Analysis
- 原始页面地址: https://artificialanalysis.ai/evaluations/gdpval-aa
- 发布日期: 动态更新（K3 行 2026-07 入库）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（对比条目含各模型不同 effort 档位）
- Benchmark 或真实任务名称: GDPval-AA v2（OpenAI GDPval 数据集：44 个职业、9 个行业的真实工作任务；AA 自建 agentic loop「Stirrup」，含 shell 与 web 浏览，盲测成对比较得出 Elo，人类基线锚定 1000）
- K3 的结果: 1668 Elo（CI -31/+31），第 4
- 对比模型及结果: 1. Claude Fable 5 (Max Effort, Opus 4.8 Fallback) 1760；2. GPT-5.6 Sol (max) 1743；3. GPT-5.6 Sol (xhigh) 1702；5. Sol (high) 1630；6. Sonnet 5 1607；7. Opus 4.8 1600；14. GLM-5.2 (max) 1514；18. GPT-5.5 (xhigh) 1493；49. Kimi K2.6 1191；51. Kimi K2.7 Code 1187；73. Kimi K2.5 1009
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA Stirrup agentic loop（shell + web）；对比模型按各自 effort 档位分别列条
- 是否官方自测: 否
- 可疑评测条件差异: 另经 BenchLM 镜像同步的 GDPval-AA normalized 为 58.4%（与 Elo 并存的另一口径）；媒体「仅次于 Fable 5」说法未计 Sol max/xhigh（见 IND-02）
- 能支持什么: K3 真实职业任务能力达前沿第 3–4 位（按家族最好成绩：Fable 1760 > Sol 1743 > K3 1668）；较 K2.6（1191）提升约 +477 Elo，跨代提升巨大
- 不能证明什么: K3 超过 Sol 最高档位；Elo 不等于任务绝对完成率
- 可信度: 高
- 限制说明: GDPval-AA 为 AA 私有实现（与 OpenAI 原始 GDPval 口径不同）；K3 CI ±31，与 Sol (xhigh) 差距 34 分约 1σ 边缘

### IND-04
- 能力类别: Agent工具调用
- 具体主张: Kimi K3 在 AutomationBench-AA 以 52.7% 列 36 个模型第 1（AA 页面原文："Kimi K3 scores the highest on AutomationBench-AA with a score of 52.7%"）
- 证据等级: B
- 来源名称: AutomationBench-AA: Agentic SaaS Workflow Benchmark
- 发布机构或作者: Artificial Analysis（benchmark 原始开发：Zapier，arXiv 2604.18934）
- 原始页面地址: https://artificialanalysis.ai/evaluations/automationbench-aa
- 发布日期: 动态更新（2026-07 含 K3）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: AutomationBench-AA（657 任务、6 业务域：Finance/HR/Marketing/Operations/Sales/Support；模拟 Gmail、Google Sheets、Slack、Salesforce、Zendesk、Jira、HubSpot 环境；Score = 无 guardrail 违规完成的任务目标比例，任一违规该任务清零）
- K3 的结果: Score 52.7%（第 1）；Objectives Completed（不计违规）75%（第 2）
- 对比模型及结果: Grok 4.5 (high) 51.4%（第 2）；GPT-5.6 Sol (max) 51.2%（第 3）；Objectives Completed 子项：Grok 4.5 (high) 80% 第 1、K3 75% 第 2、Muse Spark 1.1 (xhigh) 74% 第 3
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 独立运行其自有实现；程序化终态评分
- 是否官方自测: 否
- 可疑评测条件差异: Moonshot 官方自测同名 benchmark 仅 30.8%（600 任务公开子集、官方 GitHub setup、口径为任务完成相关指标）——任务集（600 vs 657）、指标口径、harness 均不同，两个数字不可互换，必须并列引用并注明口径
- 能支持什么: K3 在模拟 SaaS 工作流自动化上居独立评测榜首；与 Grok 4.5 / Sol 差距仅 1.3–1.5 分
- 不能证明什么: 真实企业系统环境表现；K3 的「目标完成总量」第一（Objectives Completed 第一是 Grok 4.5，K3 优势部分来自更少违规）
- 可信度: 高
- 限制说明: 前三名差距很小，单次运行噪声可能改变名次；benchmark 论文自注「最强前沿模型亦低于 10%」（指 Zapier 原始全完成任务口径）

### IND-05
- 能力类别: Agent工具调用
- 具体主张: Kimi K3 在 AA 的 τ³-Banking 评测得 33.4%
- 证据等级: B
- 来源名称: Artificial Analysis τ³-Banking leaderboard（经 BenchLM 镜像同步，provenance 注明 "Display-only row synced from the current Artificial Analysis evaluation leaderboard"）
- 发布机构或作者: Artificial Analysis（benchmark 原始开发：Sierra Research τ-Knowledge 框架）
- 原始页面地址: https://artificialanalysis.ai/evaluations/tau3-banking ; 镜像 https://benchlm.ai/models/kimi-3
- 发布日期: 动态更新
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: τ³-Banking（金融科技客服：大型非结构化知识库导航 + 多步工具调用解决银行工作流）
- K3 的结果: 33.4%
- 对比模型及结果: 本次未能取得（AA 页面分数为 JS 渲染，抓取文本不含数值；BenchLM 镜像未列对比模型）
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 独立评测；细节未能核验
- 是否官方自测: 否
- 可疑评测条件差异: 33.4% 明显偏低，提示该任务对全模型都很难或 K3 在此弱项，但缺对比数据无法区分
- 能支持什么: AA 实测 K3 τ³-Banking 得分数字存在且为 33.4%
- 不能证明什么: K3 在该榜的排名与相对强弱
- 可信度: 中
- 限制说明: 单一镜像来源；一手页面已打开但分数未进入文本渲染，建议后续用浏览器人工复核

### IND-06
- 能力类别: 局限与失败（效率、成本与冗长度）
- 具体主张: AA 实测：K3 输出速度 62 tok/s 慢于均值、Intelligence Index 全程输出 130M tokens（约为中位数 2 倍）属「very verbose」、定价 $3/$15 属「somewhat expensive」
- 证据等级: B
- 来源名称: Kimi K3 - Intelligence, Performance & Price Analysis（AA 模型页）
- 发布机构或作者: Artificial Analysis
- 原始页面地址: https://artificialanalysis.ai/models/kimi-k3
- 发布日期: 动态更新（K3 数据 2026-07-16 上线）
- 获取日期: 2026-07-17
- 涉及模型版本: kimi-k3（reasoning 版，官方 API）
- Benchmark 或真实任务名称: AA Intelligence Index 运行计量（速度 / TTFT / 价格 / token 用量 / 评测成本）
- K3 的结果: 输出速度 62.0 tok/s（#88/189，同类中位 70.2）；TTFT 1.99s（优于中位 2.58s）；价格 $3.00 输入 / $15.00 输出（#127/189，对比类均值 $1.75/$8.40）；cached 输入 $0.30（-90%）；Intelligence Index 总输出 130M tokens（#63/189，中位 63M）；完整评测成本 $2,690.80；blended 价 $2.31/M（7:2:1 cache:input:output）
- 对比模型及结果: 成本/任务 $0.94（AA X 帖口径，经 BenchLM 引用）：接近 GPT-5.6 Sol、约为 Claude Opus 4.8 一半、远高于开放权重同类
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 计量基于其测试的官方 API 配置（页面注明 "based on Kimi's API"），每日多次测量
- 是否官方自测: 否
- 可疑评测条件差异: K3 推理档位不可调（max 常开），是 130M 输出 token 的结构性原因；其他模型可用低档位评测而 K3 不能，对比时需注意
- 能支持什么: 「K3 输出 token 用量高、生成速度慢于中位数、定价偏高」三条 AA 负面评价均有可核数字支持
- 不能证明什么: 其他部署/第三方 provider 下的速度与价格；token 用量高不等于任务成本一定更高（若一次做对）
- 可信度: 高
- 限制说明: 速度/延迟为 API 计量，随负载波动；$0.94/任务为 AA 自算口径，非榜单行

### IND-07
- 能力类别: 局限与失败（reasoning token 膨胀的用户复现）
- 具体主张: Simon Willison 经 OpenRouter 实测：95 token 提示词，K3 返回 16,658 输出 tokens（其中 13,241 为 reasoning tokens），单调用成本约 $0.25
- 证据等级: C
- 来源名称: Kimi K3: The 2.8T Model Promising Open Weights—and a Hidden Harness Contract（转述 Willison 早期实测）
- 发布机构或作者: Rohit Ramachandran（rohitai.com），原始实测者 Simon Willison
- 原始页面地址: https://rohitai.com/blog/kimi-k3-open-model-harness-contract
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: kimi-k3（OpenRouter 路由）
- Benchmark 或真实任务名称: 真实小任务调用（非 benchmark）
- K3 的结果: 95 输入 → 16,658 输出（13,241 reasoning），约 $0.25
- 对比模型及结果: 无直接对比；与 AA 的 130M vs 63M（IND-06）方向一致
- 测试条件（Harness / 思考强度 / 上下文管理等）: OpenRouter 路由；max reasoning 默认常开
- 是否官方自测: 否
- 可疑评测条件差异: 无
- 能支持什么: 独立开发者复现了 K3「小任务也产生巨量 reasoning token」的现象，与 AA 计量互证
- 不能证明什么: 系统性成本结论（单一样本、小任务）
- 可信度: 中
- 限制说明: 二手转述，未直接打开 Willison 原文；建议后续补一手链接

### IND-08
- 能力类别: 深度研究与知识工作（金融+编码加权综合榜）
- 具体主张: Kimi K3 在 Vals Index 得 74.70% ±0.96，总榜第 2 / 38 个模型——落后 Fable 5、领先 GPT-5.6 Sol 的说法成立，但与第 1 名差距（0.4 分）小于误差范围
- 证据等级: B
- 来源名称: Vals AI: Kimi K3 model page；Vals AI home
- 发布机构或作者: Vals AI, Inc.
- 原始页面地址: https://www.vals.ai/models/kimi_kimi-k3 ; https://www.vals.ai/home
- 发布日期: 模型页动态（首页 Vals Index 快照标 7/9/2026，K3 行已入库）
- 获取日期: 2026-07-17
- 涉及模型版本: kimi-k3（Vals 记录：temperature 1、max output 1,048,576、默认 provider Moonshot AI、context 1M）
- Benchmark 或真实任务名称: Vals Index v1.2（Vals 自跑评测，金融/法律/软件/医疗等域内任务，私有+托管任务混合加权）
- K3 的结果: 74.70% ±0.96（第 2/38）；Latency (Vals Index) 1223.56s；分榜排名 2/38、2/123、16/73、2/43（页面渲染缺 benchmark 名称，其中一个分榜仅 16/73）；首页摘要：最强子项 SWE-bench Verified Vals Index 95.10%
- 对比模型及结果: Fable 5 75.1%（第 1）、GPT-5.6 Sol 73.1%（第 3）——rohitai.com 2026-07-17 快照口径；另经 BenchLM 引用：CorpFin v2 71.562、MedCode 48.884
- 测试条件（Harness / 思考强度 / 上下文管理等）: Vals 自跑；各 benchmark 可能用不同 provider/参数（页面有免责声明）
- 是否官方自测: 否
- 可疑评测条件差异: Vals Index 为私有加权合成，含不可复现的私有任务；K3 与 Fable 5 的 0.4 分差距在 ±0.96 误差内，「第 2」名次的统计意义有限；存在仅 16/73 的分榜，说明 K3 在 Vals 体系内并非全面领先
- 能支持什么: 「K3 Vals 总榜第 2、落后 Fable 5 领先 Sol」成立（需带误差说明）；K3 SWE-bench Verified (Vals) 95.10% 为强编程信号
- 不能证明什么: 「全能力第二」（Vals 偏重金融+编码）；名次稳定性
- 可信度: 高（分数）/ 中（与第 1 名的差距判断）
- 限制说明: Vals 首页与模型页部分数字经 JS 渲染，分榜名称未取全；74.7 与首页摘要、rohitai 快照、BenchLM 引用四处一致

### IND-09
- 能力类别: 长程编程（终端任务；含 harness 冲突）
- 具体主张: Vals 托管 Terminal-Bench 2.1 上 K3 得 80.90% 列第 2/43（GPT-5.6 Sol 85.77% 第 1）；但 Vals 官网 Key Takeaways 文本仍写「Fable 5 以 80.52% 居首」且未提 K3——页面文本与数据快照不一致
- 证据等级: B
- 来源名称: Vals AI Terminal-Bench 2.1 benchmark page；BenchLM 的 Vals TB 2.1 镜像页
- 发布机构或作者: Vals AI, Inc.（镜像：BenchLM）
- 原始页面地址: https://www.vals.ai/benchmarks/terminal-bench-2-1 ; https://benchlm.ai/benchmarks/valsTerminalBench21
- 发布日期: Vals 页标 Updated 7/16/2026；镜像同步同日
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: Terminal-Bench 2.1（89 个终端任务：软件工程/系统管理/数据处理/模型训练/安全；pass@1；pytest 全过才得分）
- K3 的结果: 80.90%（镜像快照第 2/43；与 Vals 模型页 "2/43" 排名一致）
- 对比模型及结果: GPT-5.6 Sol 85.77%（第 1）、Claude Fable 5 80.52%（第 3）（镜像口径）；Vals 页面文本口径：Fable 5 80.52% > GPT 5.5 76.40% > Gemini 3.5 Flash 74.16% > Opus 4.8 71.91%（未含 K3 与 Sol）
- 测试条件（Harness / 思考强度 / 上下文管理等）: Vals 用 Terminus 2 harness、daytona 远程环境、时间限制（非 turn 限制）；Fable 5 运行带 Opus 4.8 拒答回退
- 是否官方自测: 否
- 可疑评测条件差异: 同一 benchmark 三套数字并存——Moonshot 官方 88.3%（KimiCode harness）、AA 85.0%（AA 实现）、Vals 80.90%（Terminus 2）：harness 差异可解释约 7 分波动；Vals 页面 takeaways 文本疑似未随数据更新（或 K3/Sol 行更晚入库）
- 能支持什么: Terminal-Bench 2.1 分数高度 harness 依赖；K3 在 Terminus 2 口径下居第 2
- 不能证明什么: K3 的「真实」TB 2.1 水平是 88.3%（官方口径不可与独立口径混用）
- 可信度: 中
- 限制说明: K3 分数取自 BenchLM 对 Vals 的镜像（Vals 结果表 JS 渲染未入文本）；镜像注明 capture 自 Vals 官网 7/16 更新

### IND-10
- 能力类别: 长程编程（前端/Web 生成，人类偏好）
- 具体主张: Kimi K3 首秀即登 Arena Frontend Code Arena 第 1：1679 Elo（±17）、1,757 票（2026-07-17 初步快照）；7 个前端域中 6 个第 1，Gaming 第 2（次于 Fable 5）；较 K2.6 的第 18 名跃升 17 位
- 证据等级: B
- 来源名称: Arena.ai 官方公告（2026-07-16，经 BenchLM 博客引用）；BenchLM 模型页 Arena 镜像；rohitai.com 快照
- 发布机构或作者: Arena.ai（原 LMArena）；转引方 BenchLM、Rohit Ramachandran
- 原始页面地址: https://arena.ai/leaderboard/code（403 未能直连）; https://benchlm.ai/blog/posts/kimi-3-release-data-coming-soon ; https://rohitai.com/blog/kimi-k3-open-model-harness-contract
- 发布日期: 公告 2026-07-16；快照 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: kimi-k3（Arena 于 7-16 unblind 该 ID；此前以隐身模型 "Kivine" 出现）
- Benchmark 或真实任务名称: Arena Frontend Code Arena（众包盲投 pairwise 偏好，Elo/Bradley-Terry）
- K3 的结果: 1679 Elo（CI ±17），第 1；1,757 票
- 对比模型及结果: Claude Fable 5 1631 ±13；GPT-5.6 Sol（Codex harness）1618 ±13
- 测试条件（Harness / 思考强度 / 上下文管理等）: 用户自由提示词盲投；初步榜（preliminary），票仓年轻
- 是否官方自测: 否
- 可疑评测条件差异: 偏好投票偏向视觉惊艳度（K3 倾向复杂、视觉野心大的输出——隐身期 Kivine 对战记录即如此），不等同代码正确性
- 能支持什么: K3 前端/Web 界面生成的人类偏好第 1（任务 brief 中「WebDev 榜第 1」说法成立，榜单正式名称为 Frontend Code Arena）
- 不能证明什么: 后端正确性、仓库级维护、通用编程第一；票数少、CI ±17，与 Fable 5 的 48 分差距约 2.8σ，初步榜可能重排
- 可信度: 中-高
- 限制说明: 未能直连 arena.ai（403）；数字来自 Arena 公告转引 + BenchLM 镜像 + rohitai 快照三处一致

### IND-11
- 能力类别: 推理与指令遵循（通用文本，人类偏好；与前端榜的反差证据）
- 具体主张: 同一 Arena 体系内，K3 文本总榜仅约第 9（1486 Elo ±10.8，3,026 票，初步），与 Frontend Code 第 1 形成鲜明反差
- 证据等级: B
- 来源名称: Arena.ai leaderboard（搜索快照）；BenchLM 模型页 Chatbot Arena 镜像表；rohitai.com
- 发布机构或作者: Arena.ai（原 LMArena）；镜像 BenchLM
- 原始页面地址: https://arena.ai/leaderboard（403 未能直连，经搜索快照）; https://benchlm.ai/models/kimi-3 ; https://rohitai.com/blog/kimi-k3-open-model-harness-contract
- 发布日期: 快照 2026-07-16/17
- 获取日期: 2026-07-17
- 涉及模型版本: kimi-k3
- Benchmark 或真实任务名称: Arena Text Overall 及各视图（Coding / Hard Prompts / IF / Creative Writing / Multi-turn 等）
- K3 的结果: Text Overall 1486 ±10.8（3,026 票，初步约第 9；rohitai 记排名区间 #4–27）；Coding 1530 ±21.7（798 票）；Hard Prompts 1506 ±13.7（1,943 票）；Hard Prompts (English) 1518；Longer Query 1498；Instruction Following 1480；Creative Writing 1478；Multi-turn 1487；arena.ai 快照行列：kimi-k3 各列 9/18/10/10/–/6/9/8
- 对比模型及结果: 文本总榜前列为 Claude Fable 5（快照第 1）及多个 Opus 变体；GPT-5.6 Sol (xhigh) 第 10 附近
- 测试条件（Harness / 思考强度 / 上下文管理等）: 众包盲投；初步榜，CI 约 ±11
- 是否官方自测: 否
- 可疑评测条件差异: 前端榜 #1 与文本榜 #9 并存——「K3 Arena 第一」的说法必须限定榜单，否则误导
- 能支持什么: K3 通用聊天偏好处于前沿中游（~#9），不支持「Arena 总榜第一」
- 不能证明什么: 最终名次（初步票仓，区间 #4–27 很宽）
- 可信度: 中-高
- 限制说明: 直连失败，依赖快照+两处镜像一致

### IND-12
- 能力类别: 产品能力（证据溯源与排名资格）
- 具体主张: BenchLM 为 K3 建立 52/313 项 benchmark 记录（34 verified + 18 provisional），但保持 Overall Unranked（rankingEligible=false）：52 行中 34 行为 Moonshot 官方数据（provider_exact），AA/Vals 行仅 display-only 同步，加权编程区（SWE-bench Pro、LiveCodeBench 类）无独立覆盖
- 证据等级: B
- 来源名称: Kimi K3 — BenchLM model profile
- 发布机构或作者: BenchLM
- 原始页面地址: https://benchlm.ai/models/kimi-3
- 发布日期: 数据核验标 July 17, 2026
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: BenchLM 全追踪体系（313 项 benchmark、8 类别加权）
- K3 的结果: Overall Unranked；类别分：Agentic 89.0、Knowledge 87.0、Multimodal 72.5（#24/112，79 百分位，唯一入排名的类别）；Coding 区全 display-only；Math/Multilingual/IF 无数据；Arena Elo 镜像 1486；速度镜像 62 tok/s
- 对比模型及结果: Peer position 区列 Opus 4.6（84.0，#7）、Qwen3.7 Max（83.0，#8）等；K3 暂以 82.0 列席但不入榜
- 测试条件（Harness / 思考强度 / 上下文管理等）: BenchLM 逐行标注 provenance（provider_exact = 厂商自报；Reported = 独立机构同步）
- 是否官方自测: 否（但其 52 行中 34 行登记的是官方自测数据）
- 可疑评测条件差异: BenchLM 明确指出官方表 BrowseComp 91.2%（300K 触发压缩）与 90.4%（裸 1M）两个设置并存，拒绝压平为一个数
- 能支持什么: 截至 2026-07-17，K3 公开分数的大头仍是厂商一手数据；独立覆盖不足以支撑可靠综合排名——「排名尚早」是有据判断
- 不能证明什么: K3 任何绝对能力水平（该页是元数据/证据登记）
- 可信度: 高
- 限制说明: BenchLM 加权体系细节不完全公开；其「not scored」判定是其自家规则，非行业共识

### IND-13
- 能力类别: 演进史（K3 证据链时间线：隐身模型 → 泄露 → 官方确认 → 独立评测落地）
- 具体主张: BenchLM 发布日分析：①发布前 TestingCatalog 在 LMArena 抓到隐身模型 "Kivine"（疑似 K3，单局对战输 Fable 5）；②WeChat 流出的 6 项分数（DeepSWE 67.5 / FrontierSWE 81.2 / Kimi Code Bench 2.0 72.9 / Terminal-Bench 2.1 88.3 / Program Bench 77.8 / SWE Marathon 42.0）被官方表逐一精确确认；③AA-Briefcase 现值 1547 Elo 比 Moonshot 发布快照 1548 低 1 分；④OpenRouter 独立显示相同上下文与定价；⑤结论「一个 K3 领先的偏好榜 + 两个居前部的独立综合榜 + 加权编程区仍 display-only」
- 证据等级: B
- 来源名称: Kimi K3's Official Benchmark Table（BenchLM 博客）
- 发布机构或作者: BenchLM
- 原始页面地址: https://benchlm.ai/blog/posts/kimi-3-release-data-coming-soon
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（含隐身期 Kivine）
- Benchmark 或真实任务名称: 多项（provenance 分析）
- K3 的结果: 见上述 6 项确认值；GDPval-AA v2 1668 Elo、AA-Briefcase 1548→1547、BrowseComp 91.2%/90.4% 双设置
- 对比模型及结果: AA 将 K3 GDPval-AA 1668 与 K2.6 的 1190 对比
- 测试条件（Harness / 思考强度 / 上下文管理等）: 官方行均为 temperature 1.0 / top-p 1.0；harness 逐行标注 KimiCode / Claude Code / Codex
- 是否官方自测: 否（分析对象含官方数据）
- 可疑评测条件差异: AA-Briefcase 1547 vs 官方快照 1548（1 分差，评测时点小差）
- 能支持什么: K3 证据链可审计：泄露值→官方确认→独立值基本吻合；「官方分数≠可排名证据」的判断成立
- 不能证明什么: 任何性能结论（该文是元分析）
- 可信度: 中-高
- 限制说明: 博客含作者判断（如对 Lisan al Gaib 预测的批评），事实与观点需分开读

### IND-14
- 能力类别: 推理与指令遵循（第三方聚合榜口径对比）
- 具体主张: llm-stats.com 聚合榜上 K3 以 48.4 分列第 7/330（标记 NEW），低于 Sol/Fable/Opus 4.8/Seed 2.1 Pro/Sonnet 5/Mythos Preview——名次显著低于 AA（#4）与 Vals（#2）
- 证据等级: C
- 来源名称: The AI Leaderboard（llm-stats.com）
- 发布机构或作者: llm-stats.com
- 原始页面地址: https://llm-stats.com/
- 发布日期: 动态（2026-07-17 快照含 K3 NEW）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: LLM Stats Score（GPQA Diamond + SWE-bench Verified + coding arena + 价格的复合分）
- K3 的结果: 48.4（第 7/330）；分项 59.8 / 51.9 / 47.0；context 1.0M；blended $4.33
- 对比模型及结果: 1. GPT-5.6 Sol 53.9；2. Claude Fable 5 50.9；3. Claude Opus 4.8 49.9；4. Seed 2.1 Pro 49.3；5. Claude Sonnet 5 49.2；6. Claude Mythos Preview 48.8；8. Qwen3.7 Max 48.1
- 测试条件（Harness / 思考强度 / 上下文管理等）: 聚合既有公开结果+价格掺入；价格/元数据每小时校验
- 是否官方自测: 否
- 可疑评测条件差异: 与 AA #4、Vals #2 的名次差主要来自：价格计入总分（K3 偏贵被惩罚）、子项选择不同（GPQA/SWE-bench 而非 GDPval/Agentic）
- 能支持什么: 跨机构名次区间认知——K3 的综合名次在 #2~#7 之间取决于榜单口径；价格敏感口径下 K3 明显吃亏
- 不能证明什么: 任一单维能力；该榜为二次聚合，原始数据非其自测
- 可信度: 中
- 限制说明: 聚合权重不透明；330 模型含大量非前沿模型，前 10 内比较才有意义

### IND-15
- 能力类别: 推理与指令遵循（榜单空缺记录）
- 具体主张: 截至 2026-07-17，LiveBench 公开渠道查不到 Kimi K3——livebench.ai 首页为 JS 空壳无法直读，GitHub changelog 最新任务更新停在 2026-01-08，两次定向搜索均无 K3 条目
- 证据等级: D（记录的是「无数据」这一阴性结果；检索过程可复核，但无法穷尽证明）
- 来源名称: LiveBench 官网与 GitHub 仓库
- 发布机构或作者: LiveBench 团队（ICLR 2025 Spotlight）
- 原始页面地址: https://livebench.ai ; https://github.com/LiveBench/LiveBench/blob/main/changelog.md
- 发布日期: changelog 最新条目 2026-01-08
- 获取日期: 2026-07-17
- 涉及模型版本: 无（K3 未收录）
- Benchmark 或真实任务名称: LiveBench（月度更新抗污染 benchmark，18+ 任务 6 类）
- K3 的结果: 未收录
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 否
- 可疑评测条件差异: 不适用
- 能支持什么: K3 在抗污染月度榜 LiveBench 上的独立验证仍是空白；新模型收录通常需 1–2 周，7-27 权重释放前后值得复查
- 不能证明什么: LiveBench 永不收录 K3；或 K3 在该榜上的任何水平
- 可信度: 中
- 限制说明: 基于 2 次定向搜索 + 1 次抓取 + 1 次 changelog 摘要阅读，非穷尽式核查；同样截至今天未见 K3 的还包括 SWE-bench 官方榜与 LiveCodeBench 官方榜（BenchLM 亦指出其加权编程区无 K3 独立覆盖）

### IND-16
- 能力类别: Agent工具调用（AA 分项综合指数）
- 具体主张: AA 于 2026-07-16 发布的 K3 独立评测中：Coding Index 76.24、Agentic Index 50.07；AA 摘要定性「智能接近 Opus 4.8 与 GPT-5.5，落后于 Fable 5 与 GPT-5.6 Sol」
- 证据等级: B
- 来源名称: Artificial Analysis K3 评测发布（X 帖，经 BenchLM 博客引用）；BenchLM 镜像行（AA Coding Index 76.2、AA Agentic Index 50.1）
- 发布机构或作者: Artificial Analysis；转引 BenchLM
- 原始页面地址: https://benchlm.ai/blog/posts/kimi-3-release-data-coming-soon ; https://benchlm.ai/models/kimi-3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: AA Coding Index；AA Agentic Index
- K3 的结果: Coding Index 76.24；Agentic Index 50.07（镜像四舍五入 76.2 / 50.1，与任务 brief 中 50.1 一致）；另镜像行：AA-SciCode 58.7%、AA Terminal-Bench v2.1 85.0%、AA-GPQA Diamond 93.5%、AA-HLE 44.3%、AA-Omniscience Index 18.4（Accuracy 46.0%、Hallucination Rate 50.9%）、AA-MMMU-Pro 80.5%
- 对比模型及结果: AA 定性对比：近 Opus 4.8 / GPT-5.5，落后 Fable 5 / GPT-5.6 Sol（未给出逐项对比数字）
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 独立评测，官方 API
- 是否官方自测: 否
- 可疑评测条件差异: AA-HLE 44.3% vs Moonshot 官方 HLE-Full 56.0%（with tools）/ 43.5%（without tools）——AA 值接近官方无工具值，工具设置是主要差异；AA-MMMU-Pro 80.5% vs 官方 81.6%（协议细节差）
- 能支持什么: brief 中 Agentic Index 50.1、Coding Index 76.2 数字属实；K3 的 Omniscience 幻觉率 50.9% 是可关注的弱项信号
- 不能证明什么: 指数构成权重（本次未展开核验）；各镜像行的原始 AA 页面数值（分项榜单页未逐一打开）
- 可信度: 中-高
- 限制说明: 两个 Index 值经 AA 官方 X 帖转引 + BenchLM 镜像双源一致；分项行（SciCode/TB2.1/GPQA/HLE/Omniscience/MMMU-Pro）为单镜像来源

---

## 附：截至 2026-07-17 各机构 K3 覆盖状态一览

| 机构 | K3 状态 | 关键数字 |
| --- | --- | --- |
| Artificial Analysis | 已收录（独立实测） | Intelligence 57（#4/148）；Coding 76.24；Agentic 50.07；GDPval-AA 1668 Elo（#4）；AutomationBench-AA 52.7%（#1）；62 tok/s；130M 输出 tokens；$2,690.80 评测成本 |
| Vals AI | 已收录（独立实测） | Vals Index 74.70% ±0.96（#2/38）；TB 2.1 (Vals) 80.90%（#2/43）；SWE-bench Verified (Vals) 95.10% |
| Arena.ai / LMArena | 已收录（初步榜） | Frontend Code #1（1679 ±17，1,757 票）；Text Overall ~#9（1486 ±10.8，3,026 票） |
| BenchLM | 已收录但 Unranked | 52/313 行（34 verified）；rankingEligible=false |
| llm-stats.com | 已收录（聚合） | 48.4（#7/330） |
| LiveBench | 未收录 | 查不到 |
| SWE-bench / LiveCodeBench 官方榜 | 未见独立覆盖 | BenchLM 加权编程区因此空缺 |
