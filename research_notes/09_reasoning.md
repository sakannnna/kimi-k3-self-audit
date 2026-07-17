# Kimi K3 能力证据地图 — 09 推理、数学、指令遵循与多步稳定性（REA）

## 研究范围说明

本文件负责核验 Kimi K3 在推理、数学、指令遵循与多步稳定性维度的证据，重点包括：

1. K3 发布日（2026-07-16）官方技术博客完整评测表中推理类数字：GPQA-Diamond 93.5、HLE-Full 43.5（无工具）/ 56.0（带工具）。
2. 任务指派中提到的 AIME 2026（96.7？）、HMMT 2026 是否存在于 K3 官方发布材料中（核查结果：发布日官方表**不含** AIME/HMMT 行，96.7 仅见于 K2.6 博客中的 K3 预览对比表）。
3. K2.6 官方博客中「K3 vs K2.6」对比表（HLE 58.7 vs 54.0、GPQA 91.2 vs 88.4、AIME 96.7 vs 93.3、SWE-Bench Pro 63.4 vs 58.6、Terminal-Bench 2.0 71.8 vs 66.7）与 K3 发布日官方表之间的差异与冲突。
4. 官方关于指令遵循与多步稳定性的表述，以及官方 Limitations 中的反面证据。
5. 独立榜单核查：Artificial Analysis、LMArena、LiveBench、MathArena（AIME/HMMT 独立数学榜单）。

## 实际使用过的搜索关键词清单

- `Kimi K3 发布 技术博客 GPQA AIME 2026 benchmark`
- `Kimi K2.6 博客 K3 vs K2.6 对比 HLE GPQA AIME Terminal-Bench`
- `LiveBench Kimi K3 reasoning 排行榜`
- `Kimi K3 实测 推理 数学 AIME 评测 媒体`

## 实际打开过的 URL 清单

- https://www.kimi.com/blog/kimi-k3 （K3 官方技术博客全文，含完整评测表与 Limitations）
- https://www.kimi.com/blog/kimi-k2-6 （K2.6 官方技术博客全文，含 K3 vs K2.6 预览表与 K2.6 主表）
- https://artificialanalysis.ai/models/kimi-k3 （Artificial Analysis K3 独立评测页）
- https://livebench.ai/ （LiveBench 首页，最新 release 2026-06-25）
- https://matharena.ai/ （MathArena 首页，AIME/HMMT 独立数学榜单）
- https://benchlm.ai/blog/posts/kimi-3-release-data-coming-soon （BenchLM K3 发布数据汇总，转述 AA/Vals/LMArena 数字）
- https://www.datalearner.com/ai-models/pretrained-models/kimi-k3 （DataLearner 结构化录入官方 35 条评测）
- https://openrouter.ai/moonshotai/kimi-k3 （OpenRouter K3 模型页）
- https://www.163.com/dy/article/L21B67O005445SO5.html （网易号自媒体 K3 报道，含与官方不符的数字）

---

### REA-01
- 能力类别: 推理与指令遵循
- 具体主张: Kimi K3 在 GPQA-Diamond 上取得 93.5，领先 Claude Fable 5（92.6）、Claude Opus 4.8（91.0）、GLM-5.2（91.2），与 GPT 5.5（93.5）持平，落后于 GPT 5.6 Sol（94.1）
- 证据等级: A
- 来源名称: Kimi K3 Tech Blog: Open Frontier Intelligence — Full Benchmark Table
- 发布机构或作者: Moonshot AI（月之暗面）
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max thinking effort）
- Benchmark 或真实任务名称: GPQA-Diamond
- K3 的结果: 93.5
- 对比模型及结果: Claude Fable 5 (max, with fallback) 92.6；GPT 5.6 Sol (max) 94.1；Claude Opus 4.8 (max) 91.0；GPT 5.5 (xhigh) 93.5；GLM-5.2 (max) 91.2
- 测试条件（Harness / 思考强度 / 上下文管理等）: 官方脚注：K3 全部结果 reasoning effort = max，temperature = 1.0，top-p = 1.0；GPQA 行未标注特殊 harness（推理类不走 agent harness）
- 是否官方自测: 是
- 可疑评测条件差异: K3 仅 max 一档可用（发布时无 low/high），对比模型的 effort 档位各不相同（xhigh/max）；各家 GPQA 分数部分可能引自各自官方报告，采样次数与平均方式未逐行说明
- 能支持什么: 官方自测口径下 K3 研究生级科学推理处于第一梯队，与 GPT 5.5 持平、略低于 GPT 5.6 Sol
- 不能证明什么: 不能证明独立复现下仍为此值；不能证明低思考档位下的表现；不能证明 GPQA 之外的一般推理能力
- 可信度: 高（官方一手原文，数字已从页面全文直接抓取）
- 限制说明: 官方自测，权重未发布，第三方暂未独立复现该行

### REA-02
- 能力类别: 推理与指令遵循
- 具体主张: Kimi K3 在 HLE-Full（Humanity's Last Exam 全集，无工具）得 43.5，带工具 56.0；无工具成绩明显低于 Claude Fable 5（53.3）和 Claude Opus 4.8（49.8*）
- 证据等级: A
- 来源名称: Kimi K3 Tech Blog: Open Frontier Intelligence — Full Benchmark Table
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max）
- Benchmark 或真实任务名称: HLE-Full；HLE-Full w/ tools
- K3 的结果: HLE-Full 43.5；HLE-Full w/ tools 56.0
- 对比模型及结果: 无工具 — Fable 5 53.3、GPT 5.6 Sol 44.5、Opus 4.8 49.8*、GPT 5.5 41.4*、GLM-5.2 —（未报）；带工具 — Fable 5 63.0、GPT 5.6 Sol 58.0、Opus 4.8 57.9*、GPT 5.5 52.2*
- 测试条件（Harness / 思考强度 / 上下文管理等）: K3 max effort、temp 1.0、top-p 1.0；带 * 的对比分数为官方标注的引用/复评值（官方表带星号行）；带工具配置的工具集未在 K3 博客逐行展开
- 是否官方自测: 是
- 可疑评测条件差异: Opus 4.8 与 GPT 5.5 两行带星号，说明非同一评测管线产出；各模型「带工具」的工具集与上下文管理策略可能不同（K2.6 博客脚注显示其 HLE 评测用 98,304 token 最大生成长度，K3 博客未重复该细节）
- 能支持什么: K3 的深度知识推理（HLE）无工具时与最强闭源模型有约 6-10 分差距，官方表本身即构成"K3 在 HLE 上不敌 Fable 5/Opus 4.8"的反面证据
- 不能证明什么: 不能证明 HLE text-only 子集表现；不能证明低思考档表现
- 可信度: 高
- 限制说明: 官方自测；注意 K3 发布表的 HLE 口径与 K2.6 博客预览表的"Humanity's Last Exam 58.7"不一致（见 REA-05、REA-06）

### REA-03
- 能力类别: 推理与指令遵循
- 具体主张: 任务指派中需核对的「AIME 2026（96.7？）」「HMMT 2026」在 K3 发布日官方评测表中**不存在**——官方 K3 表的 Reasoning & Knowledge 部分只有 GPQA-Diamond、HLE-Full、HLE-Full w/ tools 三行，没有任何 AIME/HMMT 行；AIME 96.7 仅出现在 K2.6 博客的 K3 预览对比表中
- 证据等级: A
- 来源名称: Kimi K3 Tech Blog（发布日官方表）与 Kimi K2.6 Tech Blog（预览表）对照
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3 ；https://www.kimi.com/blog/kimi-k2-6
- 发布日期: 2026-07-16（K3 博客）；K2.6 博客标注 2026-04-20 但内含 K3 对比表，说明页面在 K3 发布后被更新
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max）
- Benchmark 或真实任务名称: AIME 2026；HMMT 2026 (Feb)
- K3 的结果: 发布日官方表：无 AIME/HMMT 行；K2.6 博客预览表：AIME 2026 = 96.7
- 对比模型及结果: 预览表中 GPT-5.4 95.0、Claude Opus 4.6 92.8、Gemini 3.1 Pro 94.2（注意：这些对比对象是上一代，与 K3 发布表的 Fable 5/Sol/Opus 4.8 阵容完全不同）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 预览表无任何脚注说明测试条件；K3 发布表脚注也未提及 AIME
- 是否官方自测: 是（两个来源均为官方）
- 可疑评测条件差异: 预览表可能基于早期 K3 检查点或不同采样设置；发布表删除 AIME/HMMT 行的原因官方未解释（可能原因：竞赛题集污染风险、对比模型无公开 AIME 2026 分数、或 K3 在 max 档重测后数字变化）
- 能支持什么: "K3 AIME 2026 = 96.7" 这一说法在发布日官方材料中无独立支撑，引用时必须标注其仅来自 K2.6 博客预览表
- 不能证明什么: 不能证明 K3 在 AIME 2026 上的实际水平；不能证明官方撤下该行的原因
- 可信度: 高（两页全文均已抓取核对）
- 限制说明: 属于"缺失证据"型发现；后续技术报告可能补充 AIME/HMMT 数据

### REA-04
- 能力类别: 推理与指令遵循
- 具体主张: K2.6 官方博客中的「K3 vs K2.6」预览对比表声称：K3 在 HLE 58.7、GPQA Diamond 91.2、AIME 2026 96.7、SWE-Bench Pro 63.4、Terminal-Bench 2.0 71.8，全面超过 K2.6；并附文字表述"K3 shows measurable gains in instruction following, reasoning, and multi-step task stability, outperforming K2.6 in all enterprise-grade benchmarks"
- 证据等级: A
- 来源名称: Kimi K2.6 Tech Blog: Advancing Open-Source Coding（页面顶部 K3 对比表）
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k2-6
- 发布日期: 页面标注 2026-04-20，但 K3 对比表显然为 K3 发布前后更新的内容（K3 于 2026-07-16 才发布）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（未标注档位）；Kimi K2.6
- Benchmark 或真实任务名称: Humanity's Last Exam；GPQA Diamond；AIME 2026；SWE-Bench Pro；Terminal-Bench 2.0
- K3 的结果: HLE 58.7；GPQA 91.2；AIME 96.7；SWE-Bench Pro 63.4；Terminal-Bench 2.0 71.8
- 对比模型及结果: K2.6：HLE 54.0、GPQA 88.4、AIME 93.3、SWE-Bench Pro 58.6、Terminal-Bench 2.0 66.7；GPT-5.4：52.1/89.6/95.0/57.7/65.4；Claude Opus 4.6：53.0/88.8/92.8/53.4/65.4；Gemini 3.1 Pro：51.4/89.1/94.2/54.2/68.5
- 测试条件（Harness / 思考强度 / 上下文管理等）: 该表无脚注、无 harness 说明、无思考强度说明；同页 K2.6 主表的脚注（temp 1.0、top-p 1.0、context 262,144、HLE 最大生成 98,304 tokens）是否适用于该 K3 预览表未知
- 是否官方自测: 是
- 可疑评测条件差异: 该表 K2.6 的 HLE 54.0 与 K2.6 主表"HLE-Full w/ tools 54.0"相同，说明预览表的"HLE"很可能是带工具口径但未标注；K2.6 的 GPQA 88.4 / AIME 93.3 与 K2.6 主表的 90.5 / 96.4 矛盾（见 REA-05）
- 能支持什么: 官方确曾以书面形式表述 K3 在指令遵循、推理、多步任务稳定性上相对 K2.6 有可衡量提升；这是"官方关于指令遵循与多步稳定性表述"的直接出处
- 不能证明什么: 不能证明表中任何 K3 数字与发布日口径一致（多项不一致，见 REA-05、REA-06）；该表述无任何公开指令遵循基准（如 IFEval/IFBench）数字支撑
- 可信度: 高（官方原文已抓取）
- 限制说明: 该表与发布日官方表冲突较多，引用时需成对注明两套数字

### REA-05
- 能力类别: 推理与指令遵循
- 具体主张: 【冲突记录】GPQA-Diamond：K2.6 博客预览表称 K3 = 91.2，K3 发布日官方表称 K3 = 93.5，同一模型同一基准两个官方数字相差 2.3 分；且预览表中 K2.6 = 88.4 与 K2.6 主表的 90.5 自相矛盾，AIME 预览表 K2.6 = 93.3 与主表 96.4 矛盾
- 证据等级: A
- 来源名称: Kimi K2.6 Tech Blog（预览表 + 主表）vs Kimi K3 Tech Blog（发布表）
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k2-6 ；https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-04-20（K2.6 页面标注，K3 表为后加）；2026-07-16（K3）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3；Kimi K2.6
- Benchmark 或真实任务名称: GPQA-Diamond；AIME 2026
- K3 的结果: 预览表 GPQA 91.2 / AIME 96.7；发布表 GPQA 93.5 / 无 AIME 行
- 对比模型及结果: K2.6 预览表 GPQA 88.4 / AIME 93.3；K2.6 主表 GPQA 90.5 / AIME 96.4
- 测试条件（Harness / 思考强度 / 上下文管理等）: 预览表无条件说明；K2.6 主表脚注为 temp 1.0、top-p 1.0、262,144 context、thinking mode；K3 发布表为 max effort、temp 1.0、top-p 1.0
- 是否官方自测: 是
- 可疑评测条件差异: 可能原因：(1) 预览表使用早期 K3 检查点或非 max 思考档；(2) 采样平均方式不同（单次 vs avg@N）；(3) 预览表中 K2.6 数字可能对应另一内部检查点或不同 prompt 集；(4) 发布表数字为正式发布版重测。官方未给出任何解释
- 能支持什么: 官方不同页面间存在可核查的数字冲突，尽调引用 GPQA 时必须注明口径（91.2 预览 vs 93.5 发布）
- 不能证明什么: 不能证明哪一组数字更接近独立复现值
- 可信度: 高
- 限制说明: 冲突双方均为官方一手来源；这是本项目要求记录的典型"来源冲突"案例

### REA-06
- 能力类别: 推理与指令遵循
- 具体主张: 【冲突记录】HLE 与 Terminal-Bench：预览表 "Humanity's Last Exam" K3 = 58.7，与发布表 HLE-Full（43.5）和 HLE-Full w/ tools（56.0）都对不上；预览表 "Terminal-Bench 2.0" K3 = 71.8，发布表改为 "Terminal Bench 2.1" K3 = 88.3；预览表的 SWE-Bench Pro 63.4 在发布表中整体消失（发布表编程行换成 DeepSWE/FrontierSWE/Program Bench 等新基准）
- 证据等级: A
- 来源名称: Kimi K2.6 Tech Blog（预览表）vs Kimi K3 Tech Blog（发布表）
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k2-6 ；https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-04-20（页面标注）/ 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: HLE；Terminal-Bench 2.0 vs 2.1；SWE-Bench Pro
- K3 的结果: HLE 58.7（预览）vs 43.5/56.0（发布）；Terminal-Bench 2.0 71.8（预览）vs Terminal-Bench 2.1 88.3（发布）；SWE-Bench Pro 63.4（预览）vs 发布表无该行
- 对比模型及结果: 预览表用 GPT-5.4/Opus 4.6/Gemini 3.1 Pro 对比；发布表用 Fable 5/GPT 5.6 Sol/Opus 4.8/GPT 5.5/GLM-5.2 对比
- 测试条件（Harness / 思考强度 / 上下文管理等）: 发布表 Terminal-Bench 2.1 脚注：K3 用 KimiCode harness，其他模型取各自最佳 harness 成绩（Opus 4.8/Fable 5 用 Terminus 2，GPT 5.5/5.6 Sol 用 Codex）
- 是否官方自测: 是
- 可疑评测条件差异: 可能原因：(1) 预览表 HLE 58.7 可能对应带工具+不同工具集/上下文管理的内部口径；(2) Terminal-Bench 2.0→2.1 是基准版本升级，分数不可直接比较；(3) 不同 harness（Terminus-2 vs KimiCode）对 Terminal-Bench 分数影响大（K2.6 时期第三方已指出该基准 harness 敏感）；(4) 预览表可能基于早期 K3 检查点
- 能支持什么: 预览表与发布表的差异主要由基准版本、工具口径、harness 与可能的检查点差异共同造成；引用 Terminal-Bench 时必须带版本号（2.0 或 2.1）
- 不能证明什么: 不能证明 K3 在同一口径下的 Terminal-Bench 2.0 真实水平；不能证明 58.7 的具体评测配置
- 可信度: 高
- 限制说明: 官方未就两表差异发布勘误或说明

### REA-07
- 能力类别: 推理与指令遵循
- 具体主张: K3 发布时仅提供 max 思考档：官方博客称"At launch, Kimi K3 will use max thinking effort by default, with low- and high-effort modes to be introduced in subsequent updates"；全部官方评测均在 reasoning effort = max、temperature = 1.0、top-p = 1.0 下测得；OpenRouter 模型页独立佐证"reasoning effort currently supports only the max level (default)"
- 证据等级: A（官方）+ B（OpenRouter 独立页面佐证）
- 来源名称: Kimi K3 Tech Blog；OpenRouter Kimi K3 模型页
- 发布机构或作者: Moonshot AI；OpenRouter
- 原始页面地址: https://www.kimi.com/blog/kimi-k3 ；https://openrouter.ai/moonshotai/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max only）
- Benchmark 或真实任务名称: 全部官方推理评测的统一测试条件
- K3 的结果: 不适用（条件说明）
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: reasoning effort = max；temperature = 1.0；top-p = 1.0；agentic 基准按行使用 KimiCode / Claude Code / Codex 三种 harness
- 是否官方自测: 是
- 可疑评测条件差异: max 档意味着评测成本与延迟均最高；低/高档开放后推理分数可能变化；与对比模型的 xhigh/max effort 混排存在档位不可比性
- 能支持什么: 所有 K3 官方推理数字都对应"最高思考强度"这一上限条件，不能外推到默认低成本用法
- 不能证明什么: 不能证明 low/high 档开放后的推理表现
- 可信度: 高
- 限制说明: 无

### REA-08
- 能力类别: 局限与失败
- 具体主张: 官方 Limitations 自曝三类与指令遵循/多步稳定性直接相关的问题：(1) thinking 历史敏感——harness 未完整回传历史 thinking 内容或会话中途切换到 K3 时"generation quality may become highly unstable"；(2) 过度主动——遇到小问题或用户意图模糊时"may make unexpected decisions on the user's behalf"，官方建议用 system prompt/AGENTS.md 显式约束；(3) 与 Claude Fable 5 和 GPT 5.6 Sol 相比"exhibits a noticeable gap in user experience"
- 证据等级: A
- 来源名称: Kimi K3 Tech Blog — Limitations 章节
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 不适用（官方限制声明）
- K3 的结果: 不适用
- 对比模型及结果: 官方自述用户体验与 Fable 5、GPT 5.6 Sol 有明显差距
- 测试条件（Harness / 思考强度 / 上下文管理等）: 与 harness 的 thinking 历史回传兼容性直接相关；官方推荐 Kimi Code
- 是否官方自测: 是
- 可疑评测条件差异: 无
- 能支持什么: K3 的多步稳定性高度依赖 harness 正确回传 thinking 历史；指令边界遵循（不擅自行动）弱于理想水平——这是官方承认的指令遵循反面证据
- 不能证明什么: 不能量化这些问题的发生频率；不能证明在 Kimi Code harness 下问题消失
- 可信度: 高
- 限制说明: 官方定性描述，无量化数据

### REA-09
- 能力类别: 推理与指令遵循
- 具体主张: Artificial Analysis 独立评测 Kimi K3：Intelligence Index 57，排名第 4/189；该指数 v4.1 包含 GPQA Diamond、Humanity's Last Exam、SciCode、CritPt（物理推理）等 9 项评测；K3 评测评测中生成 130M 输出 tokens（远高于中位 63M，"very verbose"）；输出速度 62 t/s，TTFT 1.99s
- 证据等级: B
- 来源名称: Artificial Analysis — Kimi K3 model page
- 发布机构或作者: Artificial Analysis
- 原始页面地址: https://artificialanalysis.ai/models/kimi-k3
- 发布日期: 2026-07-16（K3 发布后上线）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（reasoning 版本，经 Kimi 官方 API）
- Benchmark 或真实任务名称: Artificial Analysis Intelligence Index v4.1（含 GPQA Diamond、HLE、CritPt 等）
- K3 的结果: Intelligence Index 57（#4/189）；130M 输出 tokens；62 t/s
- 对比模型及结果: 页面摘要称 K3 智能水平接近 Claude Opus 4.8 与 GPT-5.5，落后于 Claude Fable 5 与 GPT-5.6 Sol；同类模型均值 30
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 自有评测管线，经 Kimi 第一方 API 测试；非官方 harness
- 是否官方自测: 否
- 可疑评测条件差异: AA 管线与官方 harness 不同；K3 单项 GPQA/HLE 分数在页面上以图表形式呈现，本次抓取的文本未渲染出单项数值
- 能支持什么: 独立第三方确认 K3 综合推理智能处于第一梯队（前 4），但非第一；K3 推理冗长度显著偏高（token 效率低的反面证据）
- 不能证明什么: 不能从本次抓取给出 AA 口径下 K3 的 GPQA/HLE 单项分数
- 可信度: 高
- 限制说明: 单项分数需进一步从 AA 图表或 API 获取；130M tokens 的冗长度同时推高评测成本（AA 称评测花费 $2,690.80）

### REA-10
- 能力类别: 推理与指令遵循
- 具体主张: BenchLM 汇总 AA 公布的更细数字：K3 Intelligence Index 57.11、Coding Index 76.24、Agentic Index 50.07；AA 的 GDPval-AA 结果 1668 Elo（K2.6 为 1190）；AA-Briefcase 1547 Elo（比官方发布表低 1 分）；每任务成本 $0.94
- 证据等级: C（专业评测追踪媒体转述 AA 一手数据，方法可检查但非 AA 原页）
- 来源名称: BenchLM — "Kimi K3's Official Benchmark Table"
- 发布机构或作者: BenchLM
- 原始页面地址: https://benchlm.ai/blog/posts/kimi-3-release-data-coming-soon
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: AA Intelligence Index / Coding Index / Agentic Index；GDPval-AA v2；AA-Briefcase
- K3 的结果: 57.11 / 76.24 / 50.07；GDPval-AA 1668 Elo；AA-Briefcase 1547 Elo
- 对比模型及结果: GDPval-AA：K2.6 = 1190 Elo；官方发布表 GDPval-AA：Fable 5 1760、GPT 5.6 Sol 1748、Opus 4.8 1600、GPT 5.5 1494、GLM-5.2 1514
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 独立管线
- 是否官方自测: 否
- 可疑评测条件差异: AA-Briefcase 1547 vs 官方表 1548 的 1 分差异说明独立复测与官方快照存在微小浮动
- 能支持什么: 独立评测确认 K3 智能体知识工作（GDPval-AA）相对 K2.6 提升巨大（+478 Elo），位列第三（次于 Fable 5 与 GPT 5.6 Sol）
- 不能证明什么: BenchLM 为二手转述，精确到小数点的数字以 AA 原页为准
- 可信度: 中
- 限制说明: 转述来源；GDPval-AA/AA-Briefcase 本身由 Artificial Analysis 拥有，官方表也是引用 AA

### REA-11
- 能力类别: 推理与指令遵循
- 具体主张: LMArena（人类偏好众包榜单）上 kimi-k3 主文本榜 1486 Elo（3,026 票）、coding 1530、hard prompts 1506；代码竞技场（Frontend Code Arena）1679 Elo 登顶第 1（K2.6 此前第 18）；置信区间约 ±11（文本榜）/±17（代码榜）
- 证据等级: B（公开排行榜实时数据，经 BenchLM 记录）
- 来源名称: LMArena 榜单数据，经 BenchLM 文章记录
- 发布机构或作者: LMArena / Arena.ai；转述：BenchLM
- 原始页面地址: https://benchlm.ai/blog/posts/kimi-3-release-data-coming-soon
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（arena 上的 kimi-k3）
- Benchmark 或真实任务名称: LMArena Text Arena / Frontend Code Arena / Hard Prompts
- K3 的结果: 文本总榜 1486（3,026 票）；hard prompts 1506；coding 1530；Frontend Code Arena 1679（#1，1,757 票）
- 对比模型及结果: Frontend Code Arena 上超过 Claude Fable 5；7 个前端领域中 6 个第一，游戏域第二（次于 Fable 5）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 用户盲测投票，非受控基准；票龄很短（发布当天）
- 是否官方自测: 否
- 可疑评测条件差异: 偏好投票受输出风格（冗长、视觉华丽）影响，不等同于推理正确性；hard prompts 1506 属于间接的指令遵循/硬提示信号
- 能支持什么: 在真实用户盲测中 K3 综合文本表现"more ordinary"（BenchLM 原话），并不拔尖；前端代码偏好显著领先
- 不能证明什么: 不能证明推理正确率；票数年轻、置信区间宽
- 可信度: 中
- 限制说明: 偏好信号，不能与客观基准混用；LMArena 原站为 JS 应用，本次未能直接渲染榜单，数字以 BenchLM 记录为准

### REA-12
- 能力类别: 推理与指令遵循
- 具体主张: 【独立榜单核查·负面结果】LiveBench（含 reasoning 与 instruction following 类别的抗污染榜单）截至 2026-07-17 没有 Kimi K3：官网首页显示最新 release 为 2026-06-25，早于 K3 发布日（2026-07-16）
- 证据等级: B
- 来源名称: LiveBench 官网
- 发布机构或作者: LiveBench（Colin White 等，ICLR 2025 Spotlight）
- 原始页面地址: https://livebench.ai/
- 发布日期: 最新数据 release 2026-06-25
- 获取日期: 2026-07-17
- 涉及模型版本: 无 K3
- Benchmark 或真实任务名称: LiveBench-2026-06-25
- K3 的结果: 未上榜
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 否
- 可疑评测条件差异: 无
- 能支持什么: 截至获取日，不存在 LiveBench 口径的 K3 独立推理/指令遵循数据；任何"K3 LiveBench 分数"的说法当前均无出处
- 不能证明什么: 不能证明未来 release 不会收录 K3
- 可信度: 高（官网首页直接抓取）
- 限制说明: LiveBench 约每半年换题，下一个 release 才可能纳入 K3

### REA-13
- 能力类别: 推理与指令遵循
- 具体主张: 【独立数学榜单核查·负面结果】MathArena（ETH Zurich 团队，独立复测 AIME/HMMT 等最新竞赛题的权威数学榜单）首页推荐榜截至 2026-07-17 不含 Kimi K3：#1 GPT-5.5 (xhigh) 81.1%、#2 Claude Fable 5 (max) 78.3%、#3 GPT-5.4-Pro 75.5%、最佳开放模型 DeepSeek-v4-Flash 59.1%；各竞赛（含 AIME 2026）分榜为 JS 动态加载，本次抓取未能渲染，无法逐榜确认 K3 是否已收录
- 证据等级: B
- 来源名称: MathArena 官网
- 发布机构或作者: MathArena（ETH Zurich，Jasper de Koninck 等）
- 原始页面地址: https://matharena.ai/
- 发布日期: 持续更新
- 获取日期: 2026-07-17
- 涉及模型版本: 首页推荐榜无 K3
- Benchmark 或真实任务名称: MathArena 期望表现榜（IRT 模型，覆盖 AIME 2026、HMMT 等）
- K3 的结果: 未出现在首页推荐/总榜（各竞赛分榜未渲染，标"未验证"）
- 对比模型及结果: GPT-5.5 81.1% ±1.7；Claude Fable 5 78.3% ±1.7；GPT-5.4-Pro 75.5% ±2.9；DeepSeek-v4-Flash 59.1% ±1.3
- 测试条件（Harness / 思考强度 / 上下文管理等）: MathArena 对每题跑 4 次取平均，方法公开（arXiv:2605.00674）
- 是否官方自测: 否
- 可疑评测条件差异: 无
- 能支持什么: 截至获取日没有 MathArena 独立复测的 K3 AIME 2026/HMMT 2026 成绩；"AIME 96.7"缺乏独立数学榜单佐证
- 不能证明什么: 不能 100% 排除 K3 已出现在某个未渲染的分榜中
- 可信度: 中（首页已核实无 K3，分榜未验证）
- 限制说明: 动态页面限制；建议后续用可执行 JS 的工具复查 AIME 2026 分榜

### REA-14
- 能力类别: 推理与指令遵循
- 具体主张: DataLearner 将官方 35 条 K3 评测全部结构化录入并给出站内排名：GPQA Diamond 93.50（8/182）、HLE 43.50（44/168）、HLE 带工具 56（10/168）；确认"官方技术博客公布了 35 条 max 档结果"，推理类仅 GPQA 与两行 HLE
- 证据等级: C（第三方数据平台对官方数字的再录入，排名为其站内口径）
- 来源名称: DataLearner — Kimi K3 模型页
- 发布机构或作者: DataLearner AI
- 原始页面地址: https://www.datalearner.com/ai-models/pretrained-models/kimi-k3
- 发布日期: 2026-07-16（2026-07-17 08:50 更新）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max）
- Benchmark 或真实任务名称: GPQA Diamond；HLE；HLE w/ tools
- K3 的结果: GPQA 93.50（站内 8/182）；HLE 43.50（站内 44/168）；HLE w/ tools 56（站内 10/168）
- 对比模型及结果: 不适用（排名为其数据库内全部模型口径）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 标注"最高"思考档；注明统一 temp 1.0 / top-p 1.0
- 是否官方自测: 否（转录官方数据）
- 可疑评测条件差异: 站内排名混排了不同来源与条件的分数，仅作粗略定位
- 能支持什么: 独立第三方对官方 35 条评测的完整性交叉确认；HLE 无工具 43.5 在全模型库中仅列 44/168，是相对弱项的旁证
- 不能证明什么: 不代表独立复测
- 可信度: 中
- 限制说明: 二手转录；排名口径为其私有数据库

### REA-15
- 能力类别: 推理与指令遵循
- 具体主张: 【媒体错误记录】网易号自媒体《Kimi K3 震撼登场》一文存在多处与官方数字不符：(1) 称"GDPval-AA v2 基准上 K3 以 1687 分位列第三"，官方与 AA 均为 1668/1668；(2) 称"长周期知识工作评估 Elo 1547，相比 K2.6 提升 732 分"，按 AA 口径 K2.6 GDPval-AA 为 1190，1668-1190=478，732 无出处；(3) 笼统称 K3 在"数学推理基准 AIME 等测试中达到开源模型领先水平"但不给任何分数——而官方发布表根本没有 AIME 行
- 证据等级: D（自媒体，无方法、无原始数据，且数字与一手来源冲突）
- 来源名称: 网易号「君伟说」《Kimi K3 震撼登场：2.8万亿参数全球最大开源模型，编程能力登顶世界第一》
- 发布机构或作者: 网易号自媒体（君伟说）
- 原始页面地址: https://www.163.com/dy/article/L21B67O005445SO5.html
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: GDPval-AA v2；AA-Briefcase；AIME（无分数）
- K3 的结果: 文中称 GDPval-AA 1687（官方 1668）；提升 732 分（实应为 478）；AIME 无分数
- 对比模型及结果: 文中其余数字（Frontend Arena 1679、AA 智能指数 57、价格）与一手来源一致
- 测试条件（Harness / 思考强度 / 上下文管理等）: 无
- 是否官方自测: 否
- 可疑评测条件差异: 媒体转写错误/以讹传讹
- 能支持什么: 发布 24 小时内中文自媒体已出现数字失真，尽调引用媒体数字必须回到官方表核对
- 不能证明什么: 不能证明任何 K3 能力本身
- 可信度: 低
- 限制说明: 仅作为"媒体传播失真"证据收录，不得作为能力结论依据

### REA-16
- 能力类别: 演进史
- 具体主张: K2.6 官方主表的推理行（K2.6 发布口径）为：AIME 2026 = 96.4、HMMT 2026 (Feb) = 92.7、IMO-AnswerBench = 86.0、GPQA-Diamond = 90.5、HLE-Full = 34.7（无工具）/ 54.0（带工具）；这是衡量 K3 推理演进的官方基线，且与 K2.6 博客预览表中 K2.6 的数字（93.3/88.4）存在同页矛盾
- 证据等级: A
- 来源名称: Kimi K2.6 Tech Blog — Benchmark Table（主表）及脚注
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k2-6
- 发布日期: 2026-04-20
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K2.6（thinking）；对照 Kimi K2.5
- Benchmark 或真实任务名称: AIME 2026；HMMT 2026 (Feb)；IMO-AnswerBench；GPQA-Diamond；HLE-Full
- K3 的结果: 不适用（基线条目）
- 对比模型及结果: K2.6：96.4 / 92.7 / 86.0 / 90.5 / 34.7（带工具 54.0）；K2.5：95.8 / 87.1 / 81.8 / 87.6 / 30.1（带工具 50.2）；GPT-5.4 (xhigh)：99.2 / 97.7 / 91.4 / 92.8 / 39.8；Gemini 3.1 Pro：98.3 / 94.7 / 91.0* / 94.3 / 44.4
- 测试条件（Harness / 思考强度 / 上下文管理等）: K2.6 脚注：temp 1.0、top-p 1.0、context 262,144；HLE 等推理任务最大生成长度 98,304 tokens；带星号为官方复评
- 是否官方自测: 是
- 可疑评测条件差异: K2.6 的 HLE 评测条件（98,304 生成上限）与 K3 的 HLE 条件是否一致，K3 博客未说明
- 能支持什么: 提供 K2.5→K2.6→K3 推理演进的官方基线：GPQA 87.6→90.5→93.5（发布表口径）；HLE 无工具 30.1→34.7→43.5
- 不能证明什么: 不能据此推断 K3 的 AIME/HMMT，因为 K3 发布表无这两行；K2.6 页面同页两套 K2.6 数字的矛盾（REA-05）削弱预览表基线可靠性
- 可信度: 高
- 限制说明: 官方自测基线；与预览表矛盾处已另条记录
