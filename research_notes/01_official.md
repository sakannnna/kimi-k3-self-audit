# 01_official.md — Kimi K3 官方一手发布材料核验

- 研究员角色：官方发布材料研究员（前缀 OFF）
- 获取日期：2026-07-17（所有条目统一）

## 研究范围说明

本文件核验 Kimi K3 官方一手发布材料：kimi.com 官方技术博客发布文（全文抓取）、Kimi API 官方文档（kimi-k3 quickstart、通用 quickstart、定价页）、moonshot.ai 官网首页、MoonshotAI GitHub 组织页、官方 X 账号 @Kimi_Moonshot 发布帖。覆盖任务要求的五项：①官方完整 benchmark 总表（逐项记录分数与脚注中的 Harness/思考强度条件）；②官方演示案例（内核优化、MiniTriton、48 小时芯片设计、约 2 小时天体物理复现、行研报告、视频/游戏）的完整度评估；③K3 Max / K3 Swarm Max 差异与 thinking mode；④官方自述局限；⑤架构创新点（KDA、AttnRes、Stable LatentMoE、SiTU、Muon 等）与效率数字（6.3x、25%、2.5x）的出处核验。

方法论说明（诚实披露）：

- 官方博客 https://www.kimi.com/blog/kimi-k3 为最主要 A 级来源，正文逐字抓取成功，含完整 benchmark 表与 16 条脚注。
- 官方 X 帖未能直接打开 x.com 原帖（登录墙）；但 techstartups.com 与 nextbigfuture.com 两个独立媒体页面均嵌入该帖并逐字引用，两处引用文本完全一致，且附原帖图片链接 pic.twitter.com/eFHEbdxn3P 与署名 "Kimi.ai (@Kimi_Moonshot) July 16, 2026"。按 A 级内容收录，在限制说明中标注获取方式。
- Hugging Face 组织页（huggingface.co/moonshotai）两次抓取均网络错误，权重是否已挂出标"未验证"。
- moonshotai.github.io 根路径仅跳转；/Kimi-K3/ 返回 404，即 GitHub Pages 尚无 K3 专页。
- 中国站定价页（platform.moonshot.cn）列出 Kimi K3 条目但具体数字为 JS 动态渲染未抓到；人民币价格采用 DataLearner 二手转述并降级标注。
- 官方演示案例：抓取到的博客文本中，各案例均只有叙述性文字与结果数字，未附可下载的过程记录、轨迹或代码链接（不排除原页含图片/视频展示，但无可检查的文字型 artifact）。

## 实际使用过的搜索关键词清单

1. `Kimi K3 发布 月之暗面 官方博客 2.8T MoE`
2. `Kimi K3 Max K3 Swarm Max 变体 官方`
3. `Kimi_Moonshot X 推特 Kimi K3 发布 6.3x decoding`
4. `"K3 Swarm Max" OR "kimi-k3-swarm" 官方 文档 kimi`

## 实际打开过的 URL 清单

1. https://www.kimi.com/blog/kimi-k3 — 官方 K3 发布博客（全文抓取，主要 A 级来源）
2. https://www.kimi.com/blog — 官方博客列表页（显示 "Kimi K3 2026/07/17"、"PerceptionBench 2026/07/16" 两个条目）
3. https://www.kimi.com/blog/perceptionbench — 仅返回列表页（SPA 渲染，未取到正文）
4. https://platform.kimi.ai/docs/guide/kimi-k3-quickstart — 官方 API 文档 K3 快速开始（全文）
5. https://platform.kimi.ai/docs/pricing — 官方定价页（部分；JS 渲染，仅见模型列表框架）
6. https://platform.kimi.ai/docs/pricing/kimi-k3 — 实际返回通用 quickstart 页（含 K3 模型能力、多模态输入规格说明）
7. https://platform.moonshot.cn/docs/pricing/chat — 中国站定价页（部分；列出 K3 条目、无具体数值）
8. https://www.moonshot.ai/ — 官网首页（抓取时首屏主推仍为 Kimi K2.6）
9. https://moonshotai.github.io/ — 仅跳转页
10. https://moonshotai.github.io/Kimi-K3/ — 404
11. https://github.com/moonshotai — MoonshotAI GitHub 组织页（全文）
12. https://huggingface.co/moonshotai — 两次抓取均网络错误（未验证）
13. https://techstartups.com/2026/07/16/moonshot-ai-launches-kimi-k3-claims-1-spot-on-code-arena-beating-claude-fable-5/ — 媒体页，含官方 X 帖逐字引用与嵌入（已打开全文）
14. https://www.nextbigfuture.com/2026/07/china-ai-model-kimi-k3-scores-near-fable-and-gpt-5-6.html — 媒体页，含官方 X 两帖逐字引用与嵌入（已打开全文）

## 跨条目来源冲突与备注

- 冲突 1（发布日期）：官方博客列表页标注 2026/07/17；X 帖署名 July 16, 2026；多数美国媒体写 7 月 16 日。digitalapplied.com 指出系太平洋时区 vs 中国时区差异。各条目按来源自身标注记录。
- 冲突 2（效率数字渠道差异）："6.3x 解码加速" 与 "~25% 训练效率（<2% 额外成本）" 仅见于官方 X 帖；官方博客正文没有这两个数字，博客只给出 "相比 K2 约 2.5x 整体扩展效率提升"。第三方 Founder Park 文章写 "最高 6 倍"，与 X 帖 6.3x 略有出入，本文件以 X 帖原文为准。
- 冲突 3（变体命名不一致）：官方博客与 API 文档均未出现 "K3 Max / K3 Swarm Max" 名称（API 文档仅有模型名 `kimi-k3`）；该二名称见诸应用内模型选择器（aireiter.com 第一手截图）与多家媒体（techstartups、koc.com.tw、wanflow）报道。可能原因：产品 UI 展示名 vs 技术博客/API 文体差异；官方未在文字材料中正式定义两个变体。
- 冲突 4（BrowseComp 双数字）：官方自报两个 BrowseComp 分数——91.2（采用 Claude model card 的 300K 上下文压缩策略）与 90.4（1M 上下文、无上下文管理）。官方在脚注中主动披露，属透明的条件差异。
- 备注：moonshot.ai 官网首页抓取时仍展示 K2.6，官网更新滞后于博客与 API 文档。

---

### OFF-01
- 能力类别: 演进史
- 具体主张: Kimi K3 是月之暗面迄今最强模型：2.8T 参数、KDA + Attention Residuals 架构、原生视觉、100 万 token 上下文；号称"全球首个开放的 3T 级模型"，面向长程编程、知识工作与推理；过去 12 个月中有 9 个月 Kimi 模型保持开放模型参数量上限（附开放前沿模型尺寸时间线图）。
- 证据等级: A
- 来源名称: Kimi 官方技术博客《Kimi K3》发布文（"Today, we are introducing Kimi K3 — our most capable model..."）
- 发布机构或作者: Moonshot AI（月之暗面）
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-17（官方博客列表页标注；X 帖为 2026-07-16，系时区差异）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max 思考档）
- Benchmark 或真实任务名称: 不适用（发布定位声明；附开放模型参数量时间线图，含 DeepSeek V4 Pro 1.6T、GLM、Qwen、MiniMax 等对比）
- K3 的结果: 2.8T 总参数；1M token 上下文；首个开放 3T 级模型
- 对比模型及结果: 图中对比各公司旗舰开放模型参数量（DeepSeek 1.6T、Xiaomi 1.02T、Thinking Machines 975B、Z.AI 744B、MiniMax 428B、Alibaba 397B 等）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: "参数量上限"图只含开放模型与旗舰模型（图注自述口径），不含闭源模型
- 能支持什么: K3 的官方定位、发布日期、核心规格（2.8T/1M/原生视觉）的官方出处；"首个开放 3T 级"是官方自称口径
- 不能证明什么: "9/12 个月保持上限"依赖官方自绘图表的口径选择，未逐项核验；不构成性能证据
- 可信度: 高（规格与定位）；中（"保持上限"的自述统计）
- 限制说明: "world's first open 3T-class model" 中 "open" 指承诺开放权重（7 月 27 日前），发布当下权重尚不可下载（见 OFF-16）

### OFF-02
- 能力类别: 长程编程
- 具体主张: 官方完整 benchmark 总表之编程类 8 项：K3 在其中 5 项（Program Bench、SWE Marathon、FrontierSWE、MLS Bench 之外含——见下）领先或接近领先；整体与 Fable 5 / GPT-5.6 Sol 互有胜负，稳定超过 Opus 4.8 / GPT-5.5 / GLM-5.2。
- 证据等级: A
- 来源名称: Kimi 官方技术博客"Full Benchmark Table"编程部分 + 脚注 1–8
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 (max)；对比：Claude Fable 5 (max, with fallback)、GPT 5.6 Sol (max)、Claude Opus 4.8 (max)、GPT 5.5 (xhigh)、GLM-5.2 (max)
- Benchmark 或真实任务名称: DeepSWE、Program Bench、Terminal Bench 2.1、FrontierSWE、SWE Marathon、PostTrain Bench、MLS Bench、Kimi Code Bench 2.0（内部）
- K3 的结果: DeepSWE 67.5；Program Bench 77.8；Terminal Bench 2.1 88.3；FrontierSWE 81.2；SWE Marathon 42.0；PostTrain Bench 36.6；MLS Bench 48.3；KCB 2.0 72.9
- 对比模型及结果: DeepSWE：Fable 70.0 / Sol 73.0 / Opus 59.0 / 5.5 67.0 / GLM 46.2；Program Bench：76.8 / 77.6 / 71.9 / 70.8 / 63.7；Terminal Bench 2.1：84.6 / 88.8 / 84.6 / 83.4 / 82.7；FrontierSWE：86.6 / 71.3 / 66.7 / 64.9 / 67.3；SWE Marathon：35.0 / 39.0 / 40.0 / 14.0 / 13.0；PostTrain Bench：41.4 / 34.6 / 34.1 / 28.4 / 34.3；MLS Bench：49.9 / 46.2 / 42.8 / 35.5 / 40.4；KCB 2.0：76.9 / 64.8 / 71.7 / 69.0 / 64.2
- 测试条件（Harness / 思考强度 / 上下文管理等）: K3 全部 reasoning effort=max、temperature=1.0、top-p=1.0。Harness 混合：K3 在 DeepSWE/Terminal-Bench/Program Bench/FrontierSWE/MLS Bench 用 KimiCode harness；SWE Marathon 用 Claude Code；PostTrain Bench 用官方 Harbor 实现跑 3 次取平均（K3 与 Fable 用 Claude Code，Sol 用 Codex）；KCB 2.0 用 KimiCode+Claude Code 双 harness。对比模型来源混杂：部分取官方 leaderboard（DeepSWE、vals.ai、frontierswe.com），部分引 GLM-5.2 发布博客，Terminal Bench 对其余模型报"跨 harness 最佳分"
- 是否官方自测: 是（部分分数引自第三方榜单/友商博客，见脚注）
- 可疑评测条件差异: ①K3 主要用自家 KimiCode harness，对比模型多用 Claude Code/Codex/Terminus 2，harness 不同可比性存疑；②Terminal Bench 2.1 对"其余所有模型报各 harness 最佳分"，而 K3 只报 KimiCode 单 harness 分（对 K3 偏严）；③DeepSWE 另披露 K3 用 mini-SWE-agent harness 得 67.3（低于 KimiCode 的 67.5）；④Fable 5 在 Claude Code 下被拒的请求自动回退 Opus 4.8（表头 "with fallback"）；⑤GPT 5.5 用 "xhigh" 而非 max；⑥FrontierSWE  dominance 分由官方用官方脚本重算（截至 2026-07-16）
- 能支持什么: 官方口径下 K3 编程能力处于第一梯队：8 项中在 Program Bench、SWE Marathon、FrontierSWE 上超 GPT-5.6 Sol，在多数项上超 Opus 4.8 与 GPT-5.5；但在 DeepSWE、Terminal Bench、PostTrain、MLS、KCB 上仍落后 Fable 5 或 Sol
- 不能证明什么: 不能证明独立复现下的相对排名（混合 harness + 官方自选上报）；内部 benchmark（KCB 2.0）无法外部核验
- 可信度: 中（官方自测 + 条件披露较完整，但 harness 混杂系统性影响可比性）
- 限制说明: 所有分数为官方自报或官方转引；SWE Marathon K3 42.0 为 8 项中领先幅度最大的一项（Fable 35.0）；GLM-5.2 分数全部引自 z.ai 博客而非官方复测

### OFF-03
- 能力类别: Agent工具调用
- 具体主张: 官方 benchmark 总表之 Agentic/生产力类 12 项：K3 在 BrowseComp（91.2，六项对比中最高）、DeepSearchQA（95.0）、Automation Bench（30.8，最高）、SpreadsheetBench 2（34.8，最高）领先；在 GDPval-AA v2、Toolathlon、Job Bench、APEX-Agents、Office QA Pro 上落后 Fable 5。
- 证据等级: A
- 来源名称: Kimi 官方技术博客"Full Benchmark Table"Agentic 部分 + 脚注 9–14
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: 同 OFF-02
- Benchmark 或真实任务名称: GDPval-AA v2 (Elo)、BrowseComp、DeepSearchQA (f1)、Toolathlon-Verified、MCP Atlas、Automation Bench、Job Bench、AA-Briefcase (Elo)、APEX-Agents、Office QA Pro、SpreadsheetBench 2、DECK-Bench（内部）
- K3 的结果: 1668.0 / 91.2 / 95.0 / 73.2 / 84.2 / 30.8 / 52.9 / 1548.0 / 37.6 / 63.3 / 34.8 / 73.5
- 对比模型及结果: GDPval-AA：Fable 1760 / Sol 1748 / Opus 1600 / 5.5 1494 / GLM 1514；BrowseComp：88.0 / 90.4 / 84.3 / 84.4 / —；DeepSearchQA：94.2 / — / 93.1 / — / —；Toolathlon：77.9 / 74.9 / 76.2 / 73.5 / 59.9；MCP Atlas：84.7 / 83.6 / 83.6 / 82.8 / 82.6；Automation Bench：29.1 / 29.7 / 27.2 / 22.7 / 12.9；Job Bench：57.4 / 46.5 / 48.4 / 38.3 / 43.4；AA-Briefcase：1583 / 1495 / 1354 / 1158 / 1260；APEX-Agents：43.3 / 39.9 / 39.4 / 38.5 / 35.6；Office QA Pro：69.9* / 63.2* / 63.9* / 60.9* / 41.4；SpreadsheetBench 2：34.7* / 32.4* / 31.6* / 29.1* / 28.1；DECK-Bench：73.0 / 74.7 / 66.9 / 68.2 / 68.6
- 测试条件（Harness / 思考强度 / 上下文管理等）: K3 全程 max effort。MCP Atlas：500 题公开子集、100 轮上限、Gemini 3.1 Pro 当裁判；AutomationBench：600 题公开子集、按官方 GitHub 设置；Office QA Pro：整个 PDF 语料全部渲染为图片、无机器可读文本（纯视觉条件）；Office QA Pro 与 SpreadsheetBench 2 中 K3/GLM/Claude 系用 Claude Code harness，GPT 系用 Codex；GDPval-AA v2 与 AA-Briefcase 分数直接引自 artificialanalysis.ai；BrowseComp 用 300K 压缩策略（见 OFF-18）
- 是否官方自测: 是（两项 Elo 类引自第三方 Artificial Analysis）
- 可疑评测条件差异: ①Office QA Pro 等带 * 的对比分数与 K3 不同条件（脚注未逐项展开 * 含义，仅见 harness 分组）；②GDPval-AA/AA-Briefcase 为第三方分数转引，K3 是否同批送测不明；③BrowseComp 91.2 依赖 300K 压缩策略（非原生 1M 直跑，原生为 90.4）
- 能支持什么: K3 在长程检索（BrowseComp 91.2，官方表中最高）、自动化（Automation Bench 30.8 最高）、电子表格任务上官方口径领先；但在综合 Agent 工作产出（GDPval-AA、Job Bench、APEX-Agents）上仍落后 Fable 5 与 GPT-5.6 Sol
- 不能证明什么: 不能证明真实生产环境中的 Agent 成功率；内部 DECK-Bench 不可外部核验；Elo 类分数的投票/裁判口径未由官方披露
- 可信度: 中
- 限制说明: 表中 "—" 表示官方未提供该项对比分数（如 GLM-5.2 在 Agentic 多项缺失）；DeepSearchQA 只有 Fable 与 Opus 对比分

### OFF-04
- 能力类别: 推理与指令遵循
- 具体主张: 官方 benchmark 总表之推理与知识类：GPQA-Diamond K3 93.5，与 GPT 5.5 持平、低于 GPT-5.6 Sol 94.1；HLE-Full（含工具版）K3 明显落后 Fable 5 与 Sol。
- 证据等级: A
- 来源名称: Kimi 官方技术博客"Full Benchmark Table"Reasoning & Knowledge 部分
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: 同 OFF-02
- Benchmark 或真实任务名称: GPQA-Diamond；HLE-Full；HLE-Full w/ tools
- K3 的结果: GPQA 93.5；HLE-Full 43.5；HLE w/ tools 56.0
- 对比模型及结果: GPQA：Fable 92.6 / Sol 94.1 / Opus 91.0 / 5.5 93.5 / GLM 91.2；HLE-Full：53.3 / 44.5 / 49.8* / 41.4* / —；HLE w/ tools：63.0 / 58.0 / 57.9* / 52.2* / —
- 测试条件（Harness / 思考强度 / 上下文管理等）: K3 max effort、temperature=1.0、top-p=1.0；Opus 4.8 与 GPT 5.5 的 HLE 分数带 *（脚注未展开说明 * 具体含义）
- 是否官方自测: 是
- 可疑评测条件差异: Opus/5.5 的 HLE 分数带星号，条件未明；GLM-5.2 无 HLE 分数；HLE w/ tools 各家用什么工具集未披露
- 能支持什么: 官方口径下 K3 推理知识与前沿差距：GPQA 基本持平（93.5 vs Sol 94.1），HLE 差距明显（43.5 vs Fable 53.3；带工具 56.0 vs 63.0）——是官方自己展示的最大短板之一
- 不能证明什么: 不能证明非官方条件下的推理排名；单项 GPQA 接近不代表整体推理持平
- 可信度: 中（官方自测，但主动展示了对自己不利的数字，增加了可信性）
- 限制说明: HLE 为超高难度基准，分数方差大；官方未披露 HLE 的运行次数与方差

### OFF-05
- 能力类别: 视觉理解
- 具体主张: 官方 benchmark 总表之视觉类 12 项：K3 在 OmniDocBench（91.1，最高）、WorldVQA ForceAnswer（51.0，第二）、PerceptionBench（58.5，第二）表现强；但在 MMMU-Pro w/ python、CharXiv、BabyVision、ZeroBench w/ python 等多项落后 Fable 5；MathVision 系列与 Fable/Sol 互有胜负。
- 证据等级: A
- 来源名称: Kimi 官方技术博客"Full Benchmark Table"Vision 部分 + 脚注 15–16
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: 同 OFF-02（K3 原生视觉；输出仅文本）
- Benchmark 或真实任务名称: MMMU-Pro（±python）、CharXiv RQ（±python）、MathVision（±python）、BabyVision w/ python、ZeroBench_main pass@5（±python）、WorldVQA ForceAnswer、OmniDocBench、PerceptionBench
- K3 的结果: 81.6 / 83.4 / 84.8 / 91.3 / 94.3 / 97.8 / 85.7 / 23.0 / 41.0 / 51.0 / 91.1 / 58.5
- 对比模型及结果（Fable 5 / Sol / Opus / 5.5；GLM 全部无分）: MMMU-Pro 81.2/83.0/78.9/81.2；MMMU-Pro+py 86.5/84.6/82.7/83.2；CharXiv 88.9/84.6/80.5/84.1；CharXiv+py 93.5/89.1/89.9/89.0；MathVision 94.8/95.8/86.7/92.2；MathVision+py 98.6/97.8/97.1/96.8；BabyVision+py 90.5/88.9/81.2/83.6；ZeroBench 23.0/17.0/17.0/22.0；ZeroBench+py 46.0/35.0/34.0/41.0；WorldVQA 56.7/41.8/39.1/38.5；OmniDocBench 89.8/85.8/87.9/89.4；PerceptionBench 57.2/59.7/47.2/55.8
- 测试条件（Harness / 思考强度 / 上下文管理等）: 除 ZeroBench 按官方设置跑 5 次（pass@5）外，全部多模态分数 3 次取平均；MMMU-Pro 按官方协议（保持原输入顺序、图前置）；PerceptionBench 脚注 16 明确为"官方自建（in-house）benchmark，聚焦原子视觉感知能力"
- 是否官方自测: 是
- 可疑评测条件差异: ①PerceptionBench 是官方自建基准，外部无法核验，K3 58.5 vs Fable 57.2 的微弱领先意义有限；②带 python 的视觉项允许代码辅助，各家 python 使用深度未统一披露
- 能支持什么: K3 原生视觉达前沿梯队：12 项中 OmniDocBench 第一、WorldVQA/PerceptionBench 第二；同时官方数据自身显示 K3 在带 python 的视觉推理项上普遍落后 Fable 5（如 MMMU-Pro+py 83.4 vs 86.5，BabyVision 85.7 vs 90.5）
- 不能证明什么: 不能证明视频理解能力（表中全部为静态图像基准；官方博客文字称支持视频输入，无视频 benchmark）；自建 benchmark 不构成独立证据
- 可信度: 中（公开基准部分）；低（PerceptionBench 自建部分）
- 限制说明: 官方博客列表页显示 PerceptionBench 有独立介绍页（2026/07/16），但抓取时只返回列表，正文未获取

### OFF-06
- 能力类别: 长程编程
- 具体主张: 官方 GPU 内核优化实测：4 个任务、每模型独立沙箱、最长 24 小时预算。K3 与 Fable 5（带 fallback）表现相当，显著超过 Opus 4.8、GPT-5.6 Sol、GPT-5.5。
- 证据等级: A
- 来源名称: Kimi 官方技术博客"Kernel Optimization"案例
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（未注明思考档，按全站默认 max）；对比 Fable 5、Opus 4.8、GPT-5.6 Sol、GPT-5.5
- Benchmark 或真实任务名称: 四个真实内核任务：AttnRes Kernel（FLA Triton，生产形状 96 层/dim 8192/8192 tokens）、DSA Kernel（TileLang，1M 序列、对齐 DeepSeek-V3.2 超参）、MLA-512 Kernel（从零写，batch 1/64 heads/8192 tokens，H200）、KDA Kernel（"另一家厂商"的 GPGPU）
- K3 的结果: ①AttnRes：15 小时连续迭代，前向+反向 283.6ms→114.4ms，并设计了新的两阶段内核算法；②DSA：端到端时间 -55.1%（Fable 5 -57.3%，第二）；③MLA-512：517.8 TFLOPS（前向+反向），超过 H200 BF16 理论峰值一半，高于次优模型的 492.7 TFLOPS；④KDA on GPGPU：-73.6%（官方称"可能仍有空间"）
- 对比模型及结果: 官方文字结论："performed competitively with Fable 5 (with fallback) and substantially outperformed Opus 4.8, GPT 5.6 Sol, and GPT 5.5"；逐项仅给出 Fable 的 DSA -57.3% 与"次优模型"MLA 492.7 TFLOPS，未给出全部对比模型逐项数字
- 测试条件（Harness / 思考强度 / 上下文管理等）: 每模型独立相同沙箱、最长 24 小时 profile/重写/benchmark；NVIDIA H200 与"另一家厂商 GPGPU"双平台；Fable 5 由第三方评测、结果可能含 fallback；官方自述"多数模型的部分轨迹含有在数值容差内的可接受精度捷径"
- 是否官方自测: 是（Fable 5 由第三方测）
- 可疑评测条件差异: Fable 5 由第三方评测且可能含 fallback；"可接受精度捷径"由官方自己判定容差；未给出完整对比数字表；硬件含非 NVIDIA 的 GPGPU，复现难度高
- 能支持什么: K3 具备超长时程（15h+）连续内核优化能力且达到与 Fable 5 相当水平；K3 开发后期"一个早期版本已承担团队大部分内核优化工作"（官方自述）
- 不能证明什么: 无公开轨迹/代码，无法核验 -55.1% 等数字；不能推广到一般编程任务
- 可信度: 中（数字具体、条件披露较多，但无轨迹公开）
- 限制说明: 抓取文本中无轨迹/代码链接；"早期 K3 承担团队内核优化"为自述，无法外部验证

### OFF-07
- 能力类别: 长程编程
- 具体主张: 官方称 K3 从零构建了 MiniTriton——一个类 Triton 的紧凑 GPU 编译器（自有 tile 级 IR over MLIR、优化 pass、PTX 代码生成管线）；在 roofline 基准上性能与 Triton / torch.compile 相当或更优（部分负载超 Triton），并能端到端跑 nanoGPT 训练、loss 曲线与参考实现仅轻微偏离。
- 证据等级: A
- 来源名称: Kimi 官方技术博客"GPU Compiler Development"案例
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 真实任务：从零开发 GPU 编程系统（DSL 前端 → IR pass → PTX codegen → runtime）；roofline 微基准 + nanoGPT 端到端训练
- K3 的结果: MiniTriton 完成全管线；roofline 基准"on par with or better than Triton and torch.compile"；nanoGPT 训练稳定收敛、loss 曲线紧贴参考
- 对比模型及结果: 未给出其他模型在此任务上的对照（非多模型对比，是能力演示）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 未披露（无 harness、轮数、时长、人工干预程度说明）
- 是否官方自测: 是
- 可疑评测条件差异: "部分负载超 Triton"未给出具体负载清单与数字；nanoGPT 收敛"轻微偏离"未量化；无开源仓库链接
- 能支持什么: 官方演示级证据：K3 能完成编译器级长程工程（非孤立内核）
- 不能证明什么: 无可检查代码/仓库，无法核验 MiniTriton 真实性能；不能证明其他模型做不到
- 可信度: 中低（叙述完整但无 artifact）
- 限制说明: 抓取文本无代码/仓库/数据链接；完整度弱于 OFF-06（连数字都很少）

### OFF-08
- 能力类别: Agent工具调用
- 具体主张: 官方称 K3 在一次 48 小时单次自主运行中，用开源 EDA 工具在 Nangate 45nm 库上完成了一颗芯片的设计、优化与验证——该芯片用于运行一个基于 K3 自身架构的 nano 模型（"a chip built by a model, for a model"）。
- 证据等级: A
- 来源名称: Kimi 官方技术博客"Chip Design"案例
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 真实任务：48 小时自主芯片设计（开源 EDA 工具链，Nangate 45nm PDK）
- K3 的结果: 4 mm² 内 100 MHz 时序收敛；仿真解码吞吐 >8,700 tokens/s；146 万标准单元；0.277 MB SRAM；INT4 MAC 阵列（融合反量化）
- 对比模型及结果: 无（单一能力演示，无其他模型对照）
- 测试条件（Harness / 思考强度 / 上下文管理等）: "single 48-hour autonomous run"；工具链为开源 EDA；官方自定位为"早期概念验证（early proof of concept）"
- 是否官方自测: 是
- 可疑评测条件差异: 无人工干预程度的细节；45nm 教学级 PDK、nano 模型负载，与工业芯片设计难度差距大；仿真吞吐非流片实测
- 能支持什么: K3 能驱动真实开源工具链完成超长时程、多阶段 EDA 流程（官方 PoC 口径）
- 不能证明什么: 无 GDS/网表/日志公开，无法核验；不能证明可设计有商业价值的芯片
- 可信度: 中
- 限制说明: 抓取文本无设计文件/日志链接；数字仅为官方文字自述

### OFF-09
- 能力类别: 深度研究与知识工作
- 具体主张: 官方称 K3 约 2 小时完成了通常需经验研究员 1–2 周的计算天体物理复现工作（I–Love–Q 普适关系）。
- 证据等级: A
- 来源名称: Kimi 官方技术博客"Coding for Research"案例
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 真实科研任务：复现计算天体物理 I–Love–Q 普适关系
- K3 的结果: 交叉核验 20+ 篇论文；实现完整数值管线；评估 300+ 状态方程；发现已发表公式中的不一致；生成 3,000+ 行 Python 代码；产出交互式 HTML dashboard
- 对比模型及结果: 无模型对照；对照为"经验研究员 1–2 周"的官方估计
- 测试条件（Harness / 思考强度 / 上下文管理等）: 未披露 harness 与人工干预程度；"in one case"单案例
- 是否官方自测: 是
- 可疑评测条件差异: "1–2 周人类工作量"为官方类比估计，无第三方校准；"发现已发表公式不一致"未指明是哪篇论文哪个公式
- 能支持什么: K3 在文献→可执行代码→验证的科研闭环上有官方案例级证据
- 不能证明什么: 无代码/dashboard 公开链接，无法核验复现正确性；单案例不能推广
- 可信度: 中
- 限制说明: 抓取文本无 artifact 链接；完整度为叙述+数字

### OFF-10
- 能力类别: 深度研究与知识工作
- 具体主张: 官方知识工作案例三则：①42 年 AI ASIC 行业交互式研究网站（120+ 轮递归自我改进；2.8k+ 次网页搜索/抓取 + 1.1k+ 次终端数据拉取；覆盖 11k+ 页面、87 份季报、99 份原始 PDF）；②聚变行业咨询级报告（时间线、漏斗图、区间条形图、甘特图、出版级 slides）；③GWTC-5 引力波分析（391 个事件、20+ 并发子 Agent、7 张科学可视化、2 张表、综合 10+ 篇文献）。另称 K3 (max) 在官方内部评测（源自真实用户-Agent 工作流）中一致领先，并展示一张内部评测图。
- 证据等级: A
- 来源名称: Kimi 官方技术博客"Knowledge Work / Research with Interactive Visualization"部分
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 (max)，运行环境为 Kimi Work
- Benchmark 或真实任务名称: 真实任务：行业研究报告 ×2、引力波数据分析 ×1；+ 官方未命名内部评测集
- K3 的结果: 上述过程数字（120+ 轮、2.8k+ 搜索、1.1k+ 终端拉取、11k+ 页、87 季报、99 PDF；391 事件、20+ 子 Agent、7 图 2 表 10+ 论文）；内部评测"一致领先"（图一张，抓取文本无数值）
- 对比模型及结果: 内部评测图未在抓取文本中给出对比方名称与数值
- 测试条件（Harness / 思考强度 / 上下文管理等）: Kimi Work 环境；max 档；其余未披露
- 是否官方自测: 是
- 可疑评测条件差异: 内部评测无名称、无方法、无数值，不可核验；案例过程数字（2.8k+ 搜索等）为官方自述，无日志
- 能支持什么: 官方对 K3+Kimi Work 知识工作产品形态的定义（交互式报告/Widget/Dashboard）；案例级深度研究能力主张
- 不能证明什么: 报告质量无第三方评估；内部评测图不构成证据
- 可信度: 中（案例数字）；低（内部评测"一致领先"主张）
- 限制说明: 抓取文本中案例无成品链接；仅一张图片（内部评测图）

### OFF-11
- 能力类别: 产品能力
- 具体主张: 官方演示视频与游戏类案例：①K3 制作 3Blue1Brown 风格、讲解自身架构的动态图形视频；②K3 从 56 段素材剪辑自己的预告片（选段、动接动剪辑、帧级节拍同步、音频处理、多轮修改），官方类比"熟练剪辑师 1–2 个工作日 / 新手 3–5 天"；③浏览器端全程序化 3D 开放世界游戏（Three.js WebGPU + GPU compute，程序化地形、森林/木屋村/雪山/动态天气，骑士与马模型由 3D 资产生成工具制作），强调 "vision in the loop"（代码↔截图迭代）。
- 证据等级: A
- 来源名称: Kimi 官方技术博客"Video Editing / Game Dev and Digital Creation"案例
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 真实创作任务：动态图形视频、56 素材短片剪辑、3D 开放世界游戏
- K3 的结果: 完成上述作品（官方展示）；3D 游戏自述"外部资产：动画牛仔与马模型、地形数据"
- 对比模型及结果: 无；仅官方对人类剪辑师工时的类比
- 测试条件（Harness / 思考强度 / 上下文管理等）: 未披露
- 是否官方自测: 是
- 可疑评测条件差异: 3D 游戏使用了外部生成资产与地形数据，非完全从零；视频类无逐帧可检查过程
- 能支持什么: K3 原生多模态在"看截图改代码"创作闭环中的官方演示
- 不能证明什么: 无工程文件/轨迹；展示成品可能经过人工挑选
- 可信度: 中低
- 限制说明: 抓取文本无视频/游戏可玩链接，仅叙述

### OFF-12
- 能力类别: 演进史
- 具体主张: 官方架构说明：K3 = KDA（Kimi Delta Attention，混合线性注意力）+ AttnRes（Attention Residuals，跨深度选择性检索表征）+ Stable LatentMoE（896 专家激活 16）；配套训练技术：Quantile Balancing（从 router 分位数直接推导专家分配，去掉启发式更新与敏感超参）、Per-Head Muon（逐注意力头独立优化）、SiTU（Sigmoid Tanh Unit）与 Gated MLA；整体带来"相比 K2 约 2.5× 整体扩展效率提升"。推理侧：SFT 起即量化感知训练（MXFP4 权重 + MXFP8 激活）；全均衡专家并行训练（静态形状、关键路径无主机同步）；KDA 对前缀缓存有新挑战，官方已向 vLLM 社区提交对应实现（随模型发布）；推荐 64+ 加速卡 supernode 部署。
- 证据等级: A
- 来源名称: Kimi 官方技术博客"Architecture and Infrastructure"部分
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 不适用（架构与训练/推理工程声明）
- K3 的结果: 2.5× scaling efficiency vs K2（官方称 "approximate"）；16/896 专家激活
- 对比模型及结果: 仅与 K2 对比（2.5×），无其他模型
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: 2.5×"扩展效率"未给定义（何种 loss/算力曲线口径）；技术报告未发布，无法核验；KDA 层占比（3:1 等细节）未见于博客正文（第三方报道有 3:1 说法，官方博客未写）
- 能支持什么: 架构创新点清单与 2.5× 数字的官方出处；MXFP4/MXFP8、vLLM 贡献、64+ 卡部署建议的官方出处
- 不能证明什么: 各组件的消融贡献；2.5× 的可复现口径
- 可信度: 中（定性清单高；2.5× 定量为中）
- 限制说明: 官方明确"更多技术细节将随技术报告公布"，本条目数字均为发布日口径

### OFF-13
- 能力类别: 演进史
- 具体主张: 官方 X 发布帖给出两个博客正文没有的效率数字："Kimi Delta Attention enables up to 6.3x faster decoding in million-token contexts"；"Attention Residuals deliver ~25% higher training efficiency at <2% additional cost"；并称 K3"built for long-horizon agentic coding and self-evolving workflows"。
- 证据等级: A（内容经两家独立媒体页面逐字引用交叉核验；获取方式见限制说明）
- 来源名称: X 帖 "Introducing Kimi K3: Open Frontier Intelligence"（@Kimi_Moonshot）
- 发布机构或作者: Moonshot AI 官方 X 账号 Kimi.ai (@Kimi_Moonshot)
- 原始页面地址: x.com 原帖（含图片 pic.twitter.com/eFHEbdxn3P）；核验页面：https://techstartups.com/2026/07/16/moonshot-ai-launches-kimi-k3-claims-1-spot-on-code-arena-beating-claude-fable-5/ 与 https://www.nextbigfuture.com/2026/07/china-ai-model-kimi-k3-scores-near-fable-and-gpt-5-6.html
- 发布日期: 2026-07-16（帖署名）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 不适用（效率声明）
- K3 的结果: 百万 token 上下文下最高 6.3× 解码加速（KDA）；训练效率约 +25%、额外成本 <2%（AttnRes）
- 对比模型及结果: 未指明基线（"faster decoding" 相对何种注意力实现未注明）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 未披露（"up to"上限口径）
- 是否官方自测: 是
- 可疑评测条件差异: "up to 6.3×" 为最佳情形上限，基线未注明；25%/<2% 无测量口径；两个数字未进入博客正文，仅见于社媒帖
- 能支持什么: 6.3× 与 25% 两个数字确系官方发布口径（非媒体杜撰）
- 不能证明什么: 数字本身的可复现性；与第三方"最高 6 倍"（Founder Park）转述存在小出入
- 可信度: 中（出处核验为高；数字核验为中低）
- 限制说明: x.com 原帖未能直接抓取（登录墙）；两家媒体页面引用文本逐字一致且含原帖图片链接与署名日期，交叉采信；另有一帖讲 KDA/AttnRes/MoE（pic.twitter.com/yyFMLACiek）内容同博客

### OFF-14
- 能力类别: 产品能力
- 具体主张: 官方 API 文档对 K3 的工程约束：模型名 `kimi-k3`；思考模式常开，`reasoning_effort` 目前仅支持 `max`（默认），low/high 后续推出（不再使用 K2.x 的 `thinking` 参数）；`max_completion_tokens` 默认 131072、最高 1048576；temperature=1.0、top_p=0.95、n=1、presence/frequency penalty=0 为固定值，请求中应省略；多轮与工具调用必须完整回传 assistant 消息（含 thinking 内容），不得只留 content；视觉输入不支持公网图片 URL（须 base64 或 ms://file-id）；图像建议 ≤4K、视频 ≤1080p；Web search 工具"正在升级，近期不建议使用"；上下文缓存自动（无需 cache ID/TTL）；1M 上下文按统一费率计费、不按长度分档。
- 证据等级: A
- 来源名称: Kimi API 官方文档《Kimi K3 Quickstart》与通用 Quickstart 页
- 发布机构或作者: Moonshot AI（Kimi API Platform）
- 原始页面地址: https://platform.kimi.ai/docs/guide/kimi-k3-quickstart ；https://platform.kimi.ai/docs/pricing/kimi-k3（实际返回通用 quickstart 内容）
- 发布日期: 2026-07-17（搜索结果显示 16 小时前更新，与发布同步）
- 获取日期: 2026-07-17
- 涉及模型版本: kimi-k3（API）；文档同时列出 kimi-k2.7-code(-highspeed)、kimi-k2.6
- Benchmark 或真实任务名称: 不适用（API 工程文档）
- K3 的结果: 上述参数与限制
- 对比模型及结果: 文档内对比 K2.7 Code（256K、coding 向）与 K2.6（256K、通用）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 即文档本身
- 是否官方自测: 是
- 可疑评测条件差异: 文档固定 top_p=0.95 与博客脚注评测用 top-p=1.0 不一致（评测条件 vs 服务默认条件的差异，见 OFF-18 冲突记录）
- 能支持什么: K3 API 的真实可用性、参数契约、思考档现状（仅 max）、多模态输入规格、"必须回传 thinking 历史"这一工程约束与官方局限 1 互为印证
- 不能证明什么: 实际服务质量（延迟、稳定性）；web search 何时恢复
- 可信度: 高
- 限制说明: 文档未提 K3 Max / K3 Swarm Max 命名；视频输入在 quickstart 中列入多模态说明（text/image/video input → text out）

### OFF-15
- 能力类别: 产品能力
- 具体主张: 官方定价：国际区每百万 tokens——缓存命中输入 $0.30、未命中输入 $3.00、输出 $15.00；依托 Mooncake 分离式推理，官方 API 在编程负载下缓存命中率 >90%（即实际输入成本可大幅下降）；中国站定价页已列出 "Kimi K3（旗舰模型，1M token 上下文）" 条目但数值未能抓取；二手来源（DataLearner）给出中国区 ¥2/¥20/¥100。
- 证据等级: A（美元价与缓存率，出自官方博客 Availability 部分）；C（人民币价，DataLearner 二手转述）
- 来源名称: Kimi 官方技术博客 Availability 部分；platform.moonshot.cn 定价页；DataLearner 模型页
- 发布机构或作者: Moonshot AI；DataLearner（二手）
- 原始页面地址: https://www.kimi.com/blog/kimi-k3 ；https://platform.moonshot.cn/docs/pricing/chat ；https://www.datalearner.com/ai-models/pretrained-models/kimi-k3
- 发布日期: 2026-07-17（博客）；2026-07-16（DataLearner 页创建，07-17 更新）
- 获取日期: 2026-07-17
- 涉及模型版本: kimi-k3
- Benchmark 或真实任务名称: 不适用
- K3 的结果: $0.30/$3.00/$15.00 per MTok；编程负载缓存命中率 >90%
- 对比模型及结果: 媒体普遍类比"对标 Sonnet 档"（非官方表述，不录为官方口径）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 缓存率基于 Mooncake 分离式推理架构的官方 API 编程场景
- 是否官方自测: 是（缓存率）
- 可疑评测条件差异: >90% 缓存率仅限"官方 API 编程负载"，不代表一般负载；据此推算"实际输入价为 1/4"来自媒体（Founder Park），非官方原话
- 能支持什么: K3 API 的官方价格锚点与缓存设计
- 不能证明什么: 人民币价格未能从官方页面直接核到数值；真实账单单价取决于负载缓存率
- 可信度: 高（美元价）；中（缓存率）；低（人民币价二手）
- 限制说明: 中国站定价数值为 JS 渲染未抓到，人民币价格标"二手待核"

### OFF-16
- 能力类别: 演进史
- 具体主张: 官方承诺完整模型权重 2026-07-27 前发布，技术报告（架构/训练/评测细节）将随后公布；发布当下（2026-07-17）权重尚未开放。实地核查：MoonshotAI GitHub 组织页无 Kimi-K3 仓库（置顶为 Kimi-K2.5、kimi-code、Kimi-Linear、Kimi-K2、checkpoint-engine、MoBA）；huggingface.co/moonshotai 两次抓取均网络错误（未验证）；moonshotai.github.io/Kimi-K3/ 返回 404。同时，K3 的架构组件此前已陆续开源：GitHub README 列出 "Attention Residuals" 研究项目、Kimi Linear（混合线性注意力）；FlashKDA 仓库（"high-performance Kimi Delta Attention kernels"，Cuda，MIT，2026-05-26 更新）已公开。
- 证据等级: A（承诺出自官方博客；现状核查为我方直接抓取）
- 来源名称: Kimi 官方技术博客 Availability 部分；GitHub MoonshotAI 组织页
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3 ；https://github.com/moonshotai ；https://moonshotai.github.io/Kimi-K3/
- 发布日期: 2026-07-17（承诺）；2026-07-17（核查时间）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3；前身 Kimi K2 / K2.5 / K2.6 / K2.7 Code
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 承诺 2026-07-27 前开放完整权重；官方称正与推理合作伙伴和开源维护者对齐细节；vLLM 的 KDA 前缀缓存实现将随模型发布
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: 无
- 能支持什么: ①"K3 已上线可用"与"K3 权重已开放"是两件事（发布日权重未开放）；②KDA/AttnRes 并非发布日才抛出，已有 FlashKDA/Kimi Linear/Attention Residuals 等先行开源与论文铺垫；③"首个开放 3T 级"的 "open" 目前是承诺状态
- 不能证明什么: 权重能否按期发布、许可证条款（二手来源称 Modified MIT，官方博客未写许可证名称）；Hugging Face 状态未验证（网络错误）
- 可信度: 高（发布日现状）；中（能否按期履约）
- 限制说明: GitHub 组织页抓取到的是 overview（前 10 仓库 + 置顶），不排除存在未显示的新仓库，但置顶与 README 均无 K3；HF 未验证

### OFF-17
- 能力类别: 局限与失败
- 具体主张: 官方在博客中明确列出三条局限：①thinking history 敏感——K3 以"保留完整 thinking 历史"模式训练，若 harness 未按要求回传全部历史 thinking 内容，或会话中途从别的模型切换到 K3，生成质量可能极不稳定，建议使用已验证兼容的 harness（如 Kimi Code）且不要中途切换；②过度主动（Excessive proactiveness）——K3 偏重长时程困难任务的训练使其在遇到小问题或意图模糊时可能替用户做意外决定，建议在 system prompt 或 AGENTS.md 中显式约束；③尽管整体有竞争力，K3 在用户体验上与 Claude Fable 5、GPT 5.6 Sol 仍有明显差距（"a noticeable gap in user experience"）。开篇亦承认"整体表现仍落后于最强专有模型 Claude Fable 5 和 GPT 5.6 Sol"。
- 证据等级: A
- 来源名称: Kimi 官方技术博客"Limitations"部分及开篇段落
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 自述三项局限
- 对比模型及结果: 自述整体落后 Fable 5 与 GPT 5.6 Sol
- 测试条件（Harness / 思考强度 / 上下文管理等）: 局限 1 直接关联 harness 的 thinking 回传行为（与 API 文档"必须完整回传 assistant 消息"互为印证，见 OFF-14）
- 是否官方自测: 是
- 可疑评测条件差异: 无（本条即官方对差异与边界的披露）
- 能支持什么: 官方承认的能力边界：非自研 harness 接入存在稳定性风险、Agent 自主边界需显式约束、对最强闭源模型仍有体验差距
- 不能证明什么: 各局限的严重程度（无量化）；第三方 harness 适配后的实际表现
- 可信度: 高（官方自述不利信息）
- 限制说明: "noticeable gap in user experience" 未定义 UX 度量；媒体转述时多简化为"整体落后"，丢失 "user experience" 限定

### OFF-18
- 能力类别: 局限与失败
- 具体主张: 官方 benchmark 脚注披露了多处条件不对称（尽调重点记录）：①评测采样为 temperature=1.0、top-p=1.0，而 API 服务固定 top_p=0.95——评测条件与服务默认条件不同；②Harness 混杂：K3 在 6 项编程基准用自家 KimiCode harness，对比模型用 Claude Code/Codex/Terminus 2，且 Terminal-Bench 2.1 对"其余所有模型报各 harness 最佳分"（K3 只报 KimiCode 单 harness）；③Fable 5 表头标注 "with fallback"——Claude Code 下被其使用政策拒绝的请求自动回退 Opus 4.8；④GPT 5.5 用 "xhigh" 档而非 max；⑤BrowseComp 官方自报双数字：300K 压缩策略（沿用 Claude model card 做法）91.2 vs 1M 无上下文管理 90.4；⑥DeepSWE 官方脚注另给出 K3 用 mini-SWE-agent harness 得 67.3（表内为 KimiCode 的 67.5）；⑦Office QA Pro 将整个 PDF 语料渲染为纯图片（无机器可读文本）；⑧MCP Atlas 用 Gemini 3.1 Pro 当裁判；⑨三个评测为官方自建或内部（Kimi Code Bench 2.0、DECK-Bench、PerceptionBench），外部不可核验；⑩GDPval-AA v2 与 AA-Briefcase 分数直接引自 artificialanalysis.ai；⑪GLM-5.2 分数全部引自 z.ai 发布博客。
- 证据等级: A
- 来源名称: Kimi 官方技术博客"Footnotes"（16 条）
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 (max) 及 5 个对比模型
- Benchmark 或真实任务名称: 全表 35 项结果
- K3 的结果: 见 OFF-02~05
- 对比模型及结果: 见 OFF-02~05
- 测试条件（Harness / 思考强度 / 上下文管理等）: 即本条内容
- 是否官方自测: 是
- 可疑评测条件差异: 见具体主张 ①–⑪
- 能支持什么: 官方分数表的可比性边界：哪些分数是复测、哪些是转引、哪些条件对 K3 有利/不利（Terminal-Bench 的 best-of-harness 对 K3 偏严；KimiCode harness 对 K3 可能偏优）
- 不能证明什么: 各 harness 差异对分数的实际影响幅度；Fable 5 fallback 的发生频率
- 可信度: 高（条件披露本身）；对分数横向可比性的整体评价为中
- 限制说明: 官方披露颗粒度高于多数厂商发布文，但仍是选择性披露（如未给全部对比模型的逐项 harness-分数矩阵）

### OFF-19
- 能力类别: 产品能力
- 具体主张: K3 发布时存在两个产品变体：K3 Max（"聊天与 Agent，旗舰全能型"，默认选项）与 K3 Swarm Max（"大规模搜索、批量处理，一次完成更多"，面向并行多 Agent 工作流）；应用内选择器同时保留 K2.6 Fast（"快速聊天、快速回复"）。注意：官方博客与 API 文档中均未出现这两个名称（API 仅 `kimi-k3`），名称来源为应用内模型选择器截图与多家媒体报道。
- 证据等级: C（变体名称与分工：第三方第一手截图 + 多家媒体一致报道；官方文字材料未载）
- 来源名称: aireiter.com 实测文（含应用内选择器第一手截图）；Tech Startups 报道
- 发布机构或作者: aireiter.com（多语言站点）；Tech Startups
- 原始页面地址: https://aireiter.com/zh/blog/kimi-k3 ；https://techstartups.com/2026/07/16/moonshot-ai-launches-kimi-k3-claims-1-spot-on-code-arena-beating-claude-fable-5/
- 发布日期: 2026-07-17（aireiter 中文站）；2026-07-16（Tech Startups）
- 获取日期: 2026-07-17
- 涉及模型版本: K3 Max、K3 Swarm Max、K2.6 Fast（应用内）
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 两变体并存：Max=日常对话与 agentic 循环；Swarm Max=单任务分派多子 Agent 并行（延伸 Kimi Work 的 swarm 系统）
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: aireiter 另称应用内上下文按会员等级分档（256K Moderato 至 1M Allegretto+），API 统一 1M——此点未经官方页面直接核验
- 是否官方自测: 否（第三方观察官方产品 UI）
- 可疑评测条件差异: 官方不同渠道命名不一致（产品 UI vs 技术博客 vs API）；变体是否对应不同模型权重或仅不同编排，无官方说明
- 能支持什么: 产品层面存在两个 K3 入口与 Agent Swarm 定位；K2.6 降级为低延迟选项（演进史信息）
- 不能证明什么: 变体间的能力/价格/上下文差异细节；"Swarm Max"是否为独立模型
- 可信度: 中
- 限制说明: 我未能亲自截取应用内选择器；aireiter 7 月 16 日法文版称"官方尚未发布文档"（时序早于博客公开），其 7 月 17 日中文版已更新为"官方已确认"

### OFF-20
- 能力类别: 产品能力
- 具体主张: 官方可用渠道（发布日）：Kimi.com 网页与 Kimi App（iOS/Android/HarmonyOS）；Kimi Work 桌面端 3.1.0+（Windows 与 Apple silicon Mac）；Kimi Code CLI（`/model` 选择 K3）；Kimi API（`kimi-k3`）；Kimi Enterprise 企业版；发布时默认且仅有 max 思考强度，low/high 档后续更新增加；官方同时宣布 Kimi Work 新增 Widgets 与 Dashboard 功能。实地核查：moonshot.ai 官网首页抓取时首屏主推仍为 Kimi K2.6，官网更新滞后于博客。
- 证据等级: A（渠道与 thinking 档：官方博客/API 文档）；A-（官网现状：我方直接抓取）
- 来源名称: Kimi 官方技术博客 Availability 部分；API 文档；moonshot.ai 首页
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3 ；https://platform.kimi.ai/docs/guide/kimi-k3-quickstart ；https://www.moonshot.ai/
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max）；Kimi Work ≥3.1.0
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 五渠道同日可用；max 档独占发布
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 思考强度 max 为发布期唯一档（与 OFF-02~05 全部官方分数的测试条件一致）
- 是否官方自测: 是
- 可疑评测条件差异: 用户发布期无法切换 low/high，意味着所有官方 max 档分数即当前唯一可复现档位（也可视为一致性优点）
- 能支持什么: K3 产品矩阵（Kimi.com/App、Kimi Work、Kimi Code、API、Enterprise）发布日落地情况；thinking mode 现状
- 不能证明什么: 各渠道实际上下文窗口是否一致（二手来源称应用内按会员分档 256K–1M，未经官方页面核验）；Kimi Work 3.1.0 各平台实际推送进度
- 可信度: 高
- 限制说明: moonshot.ai 首页滞后仅为抓取时点状态，可能随时更新
