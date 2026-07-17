# 05_agent.md — Kimi K3「Agent 工具调用 / 持续执行」能力证据文件

- 研究员角色：Agent工具调用研究员（前缀 AGT）
- 获取日期：2026-07-17（统一）
- 证据分级：A 官方一手 / B 独立评测 / C 媒体与用户案例 / D 未验证

## 研究范围说明

本文件只覆盖 K3 在 Agent / 工具调用 / 持续自主执行维度的证据：BrowseComp、Toolathlon(-Verified)、MCP Atlas / MCPMark、Claw Eval、APEX-Agents、OSWorld-Verified、Automation Bench、tau3-banking（AA 体系）、GDPval-AA / AA-Briefcase、长时间自主运行（48h 芯片设计、24h kernel 优化、多小时编码）、Agent Swarm（K3 Swarm Max）与单 agent 差异、工具调用可靠性与官方自认局限。编码纯分数（SWE 系列）与纯视觉/推理条目留给其他研究员，仅在涉及 agent harness 差异时引用。

总体结论先行：**K3 的 agent 官方分数是"混合画像"——BrowseComp / Automation Bench / DeepSearchQA 领先，Toolathlon-Verified / APEX-Agents / Job Bench 明确落后于 Fable 5 甚至 Opus 4.8；MCPMark、Claw Eval、OSWorld-Verified 三项 K2.6 时代公布过的指标，K3 官方博客均未公布（未验证）；48 小时芯片设计等长程案例全部来自官方自述，截至 2026-07-17 无第三方复现。**

## 实际使用过的搜索关键词清单

1. `Kimi K3 BrowseComp 91.2 agent benchmark`
2. `Kimi K3 发布 benchmark Toolathlon MCPMark APEX-Agents`
3. `Kimi K3 official blog moonshot.ai "K3" agent swarm "Swarm Max"`
4. `Kimi K3 "Claw Eval" OR "OSWorld" OR "tau3-banking" benchmark agent`
5. `"Introducing Kimi K3" Moonshot 官方 技术博客 kimi.com blog`
6. `"Kimi K3" "Claw Eval" pass@3 OR pass^3 clawbench`
7. `Kimi K3 实测 agent 工具调用 稳定性 第三方 评测 失败`

## 实际打开过的 URL 清单

1. https://www.kimi.com/blog/kimi-k3 （官方 K3 技术博客，全文，A）
2. https://www.kimi.com/blog/kimi-k2-6 （官方 K2.6 技术博客，全文，A）
3. https://www.kimi.com/blog/agent-swarm （官方 Agent Swarm 介绍，全文，A）
4. https://venturebeat.com/technology/chinas-moonshot-ai-releases-kimi-k3-the-largest-open-source-model-ever-rivaling-top-u-s-systems （全文，C）
5. https://www.datalearner.com/ai-models/pretrained-models/kimi-k3 （全文，B/C 聚合）
6. https://artificialanalysis.ai/models/kimi-k3 （全文；图表数字为动态渲染，正文可读部分有限，B）
7. https://benchlm.ai/benchmarks/browseComp （全文，B 聚合榜）
8. https://benchlm.ai/compare/deepseek-v4-pro-max-vs-kimi-3 （全文，B 聚合，含 AA 数据转引）
9. https://aireiter.com/blog/kimi-k3 （全文，C 第三方上手）
10. https://github.com/eval-sys/mcpmark （全文，B benchmark 官方仓库）
11. https://github.com/AstrBotDevs/AstrBot/issues/5728 （全文，C 用户 issue）
12. https://www.marktechpost.com/2026/07/16/moonshot-ai-releases-kimi-k3-... （抓取失败，HTTP 520，仅采用搜索摘要并标注）

---

### AGT-01
- 能力类别: Agent工具调用
- 具体主张: Kimi K3 在 BrowseComp 取得 91.2，官方对比集中排名第一；且该分数采用 300K 触发上下文压缩的策略；1M 窗口不做任何上下文管理时为 90.4
- 证据等级: A
- 来源名称: Kimi K3 官方技术博客《Kimi K3: Open Frontier Intelligence》Full Benchmark Table + Footnotes
- 发布机构或作者: Moonshot AI（月之暗面）
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max reasoning effort，temperature=1.0，top-p=1.0）
- Benchmark 或真实任务名称: BrowseComp
- K3 的结果: 91.2（300K 上下文压缩策略）；90.4（1M 窗口、无上下文管理）
- 对比模型及结果: Claude Fable 5 (max, with fallback) 88.0；GPT 5.6 Sol (max) 90.4；Claude Opus 4.8 (max) 84.3；GPT 5.5 (xhigh) 84.4；GLM-5.2 未报
- 测试条件（Harness / 思考强度 / 上下文管理等）: 官方脚注：采用"Claude 模型卡同款"context-compaction 策略、300K tokens 触发；对比模型分数引自 anthropic.com/news/claude-fable-5-mythos-5 与 openai.com/index/gpt-5-6/
- 是否官方自测: 是
- 可疑评测条件差异: ① 媒体广泛转述"单 agent 无上下文压缩 91.2"，但官方脚注显示 91.2 恰恰使用了 300K 压缩策略，"无压缩"对应 90.4——传播口径与官方脚注存在错位；② 对比模型分数为引用对方官方口径，harness 未必一致
- 能支持什么: K3 在长程网页检索 agent 任务上处于第一梯队，90.4–91.2 区间可靠（官方口径）
- 不能证明什么: 不能证明"无需任何上下文管理即达 91.2"；不能证明独立第三方可复现
- 可信度: 中（官方自测，脚注透明度高，但对外传播口径被简化）
- 限制说明: BrowseComp 对比模型分数非同一 harness 重测

### AGT-02
- 能力类别: Agent工具调用
- 具体主张: 第三方聚合榜 BenchLM 显示 BrowseComp 第一名是 GPT-5.6 Sol（92.2%），Kimi K3（91.2%）第二——与"K3 BrowseComp SOTA/第一"的说法冲突
- 证据等级: B
- 来源名称: BenchLM.ai BrowseComp Leaderboard（数据核验日 2026-07-16）
- 发布机构或作者: BenchLM.ai
- 原始页面地址: https://benchlm.ai/benchmarks/browseComp
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3；GPT-5.6 Sol；GPT-5.5 Pro
- Benchmark 或真实任务名称: BrowseComp
- K3 的结果: 91.2%（第 2 名，共 32 个模型）
- 对比模型及结果: GPT-5.6 Sol 92.2%（第 1）；GPT-5.5 Pro 90.1%（第 3）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 聚合榜未逐条公开 harness；BenchLM 注明 BrowseComp 2026 季度刷新、公开题集
- 是否官方自测: 否
- 可疑评测条件差异: GPT-5.6 Sol 在 OpenAI 官方口径为 90.4（K3 博客引用），BenchLM 榜为 92.2——评测时间、harness、上下文管理或题目版本不同均可能造成；K3 的 91.2 两边一致
- 能支持什么: "K3 BrowseComp 第一"并不稳固，至少一个第三方榜单上 GPT-5.6 Sol 更高
- 不能证明什么: 不能证明 BenchLM 的 92.2 与官方 90.4 哪个条件更严格；两者都可能为真
- 可信度: 中
- 限制说明: 聚合站，未见原始 trajectory；标记为来源冲突，双方均记录

### AGT-03
- 能力类别: Agent工具调用
- 具体主张: K3 在 Toolathlon-Verified 得 73.2，落后于 Fable 5（77.9）、Opus 4.8（76.2）、GPT 5.6 Sol（74.9），仅略低于 GPT 5.5（73.5）——官方自己公布的反面证据
- 证据等级: A
- 来源名称: Kimi K3 官方技术博客 Full Benchmark Table
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max）
- Benchmark 或真实任务名称: Toolathlon-Verified
- K3 的结果: 73.2
- 对比模型及结果: Fable 5 77.9；GPT 5.6 Sol 74.9；Opus 4.8 76.2；GPT 5.5 73.5；GLM-5.2 59.9
- 测试条件（Harness / 思考强度 / 上下文管理等）: 官方统一说明：全部 K3 结果 max 思考、temp=1.0/top-p=1.0；agentic benchmark 按条目使用 KimiCode / Claude Code / Codex 三种 harness 之一（该条未单独注明）
- 是否官方自测: 是
- 可疑评测条件差异: 官方未公布 Toolathlon-Verified 各模型具体 harness 与工具配置；不同 harness 对工具调用类任务影响大
- 能支持什么: 在"工具使用正确性"类评测上 K3 不是最强，官方数据直接否定"全面超越"叙事
- 不能证明什么: 不能证明差距来自模型本身还是 harness 适配
- 可信度: 中高（官方主动公布落后项，利于尽调）
- 限制说明: 无第三方复现

### AGT-04
- 能力类别: Agent工具调用
- 具体主张: K3 在 MCP Atlas 得 84.2，与 Fable 5（84.7）基本持平，未领先 Opus 4.8 / GPT 5.6 Sol（均 83.6）多少；测试使用 Gemini 3.1 Pro 作为裁判
- 证据等级: A
- 来源名称: Kimi K3 官方技术博客 Full Benchmark Table + Footnotes
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max）
- Benchmark 或真实任务名称: MCP Atlas（500 任务公开子集）
- K3 的结果: 84.2
- 对比模型及结果: Fable 5 84.7；GPT 5.6 Sol 83.6；Opus 4.8 83.6；GPT 5.5 82.8；GLM-5.2 82.6
- 测试条件（Harness / 思考强度 / 上下文管理等）: 官方脚注：500-task 公开子集、100 轮上限、Gemini 3.1 Pro 作 judge
- 是否官方自测: 是
- 可疑评测条件差异: 由第三方模型（Gemini 3.1 Pro）担任裁判，裁判偏好可能系统性影响分数；max 思考档 vs 对比模型档位未逐条标注
- 能支持什么: K3 在 MCP 工具链任务上达到前沿均值水平，但与最强闭源无显著差距优势
- 不能证明什么: 不能证明"K3 MCP 工具调用领先"；也不等于 MCPMark 成绩（两者是不同评测）
- 可信度: 中
- 限制说明: LLM-as-judge 评测，主观成分存在

### AGT-05
- 能力类别: Agent工具调用
- 具体主张: K3 在 Automation Bench 得 30.8，官方对比集第一；AA 体系的 AutomationBench-AA 另据转引为 52.7
- 证据等级: A（Automation Bench 30.8 及对比）；B（AA AutomationBench 52.7，BenchLM 转引 AA）
- 来源名称: Kimi K3 官方技术博客；BenchLM 对比页（转引 Artificial Analysis）
- 发布机构或作者: Moonshot AI；BenchLM.ai / Artificial Analysis
- 原始页面地址: https://www.kimi.com/blog/kimi-k3 ; https://benchlm.ai/compare/deepseek-v4-pro-max-vs-kimi-3
- 发布日期: 2026-07-16 / 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max）
- Benchmark 或真实任务名称: Automation Bench（600 任务公开子集）；AutomationBench-AA
- K3 的结果: 30.8（官方表）；52.7（AA 口径，转引）
- 对比模型及结果: Fable 5 29.1；GPT 5.6 Sol 29.7；Opus 4.8 27.2；GPT 5.5 22.7；GLM-5.2 12.9
- 测试条件（Harness / 思考强度 / 上下文管理等）: 官方脚注：600-task 公开子集，其余遵循官方 GitHub 设置；OfficeQA Pro/SpreadsheetBench 2 用 Claude Code（K3、GLM、Claude 系）与 Codex（GPT 系）harness
- 是否官方自测: 是（30.8）；否（52.7 为 AA 独立体系，但数字经二手转引）
- 可疑评测条件差异: 绝对分数低（30.8/100 量级），说明任务本身极难，头部差距 1–3 分的统计意义未知；两个"Automation Bench"口径（30.8 vs 52.7）不同，勿混用
- 能支持什么: K3 在真实任务自动化评测上领先官方对比集，是其 agent 维度最强支持证据之一
- 不能证明什么: 不能证明领先幅度超过评测噪声；52.7 未在 AA 官网逐条核到（页面动态渲染）
- 可信度: 中（30.8）/ 中低（52.7，转引）
- 限制说明: AA 数字需待 AA 官网可检索后二次核验

### AGT-06
- 能力类别: Agent工具调用
- 具体主张: K3 在 APEX-Agents 得 37.6，在官方对比集中仅高于 GLM-5.2（35.6），低于 Fable 5（43.3）、GPT 5.6 Sol（39.9）、Opus 4.8（39.4）、GPT 5.5（38.5）——长程 agent 任务的官方反面证据
- 证据等级: A
- 来源名称: Kimi K3 官方技术博客 Full Benchmark Table
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max）
- Benchmark 或真实任务名称: APEX-Agents（长程 agent 任务；K2.6 博客注明按 AA 做法评 480 题中的 452 题）
- K3 的结果: 37.6
- 对比模型及结果: Fable 5 43.3；GPT 5.6 Sol 39.9；Opus 4.8 39.4；GPT 5.5 38.5；GLM-5.2 35.6
- 测试条件（Harness / 思考强度 / 上下文管理等）: max 思考档；具体 harness 未单独注明（官方通则：三种 harness 之一）
- 是否官方自测: 是
- 可疑评测条件差异: 未注明是否沿用 K2.6 时期的 452/480 题子集；任务子集变化会改变绝对分
- 能支持什么: 在最难的长程 agent 执行评测上，K3 位于官方对比集第 4–5 名，"持续执行最强"不成立
- 不能证明什么: 不能证明 K3 弱于 Opus 4.8 的结论可推广到所有长程任务（BrowseComp 上结论相反）
- 可信度: 中高（官方公布不利数字）
- 限制说明: 无第三方复现

### AGT-07
- 能力类别: Agent工具调用
- 具体主张: GDPval-AA v2 与 AA-Briefcase 的 K3 分数存在两个版本：官方博客 1668 / 1548，VentureBeat 报道 1687 / 1527（均归因 Artificial Analysis）
- 证据等级: A（官方博客引用 AA）+ C（VentureBeat 报道 AA 数据）
- 来源名称: Kimi K3 官方技术博客；VentureBeat《China's Moonshot AI releases Kimi K3...》
- 发布机构或作者: Moonshot AI；VentureBeat
- 原始页面地址: https://www.kimi.com/blog/kimi-k3 ; https://venturebeat.com/technology/chinas-moonshot-ai-releases-kimi-k3-the-largest-open-source-model-ever-rivaling-top-u-s-systems
- 发布日期: 2026-07-16（两源同）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max）
- Benchmark 或真实任务名称: GDPval-AA v2（Elo）；AA-Briefcase（Elo，AA 私有长程知识工作 benchmark）
- K3 的结果: 官方口径 1668 / 1548；VB 口径 1687 / 1527
- 对比模型及结果: 官方表：Fable 5 1760 / 1583，GPT 5.6 Sol 1748 / 1495，Opus 4.8 1600 / 1354，GPT 5.5 1494 / 1158，GLM-5.2 1514 / 1260。VB：Fable 5 Max 1815 / 1587，GPT-5.6 Sol Max 1747.8 / 1495，Opus 4.8 1600 / —
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 私有评测体系，官方博客注明"scores cited from artificialanalysis.ai"；Elo 随参评模型池动态变化
- 是否官方自测: 否（底层数据来自 AA）；但由官方引用
- 可疑评测条件差异: Elo 类分数随模型池与时间漂移；AA 页面注明评测为"私有评估"；VB 的 Fable 5 1815 也高于官方表的 1760，提示两边抓取 AA 数据的时间/版本不同
- 能支持什么: K3 在 AA 知识工作评测中稳定位于第 2–3 名（仅次 Fable 5 / GPT 5.6 Sol，高于 Opus 4.8）
- 不能证明什么: 精确 Elo 分值不可锁定；两个版本都可能是"某一时刻真值"
- 可信度: 中
- 限制说明: 已按项目规则双记录并注明可能原因（评测时间/Elo 版本）

### AGT-08
- 能力类别: Agent工具调用
- 具体主张: AA 体系 agentic 指标：tau3-banking 33.4、AA Agentic Index 50.1（对比 DeepSeek V4 Pro Max 36.4）
- 证据等级: B（BenchLM 转引 Artificial Analysis，标注 Source）
- 来源名称: BenchLM《DeepSeek V4 Pro (Max) vs Kimi K3》对比页（数据核验 2026-07-17）
- 发布机构或作者: BenchLM.ai（底层数据 Artificial Analysis）
- 原始页面地址: https://benchlm.ai/compare/deepseek-v4-pro-max-vs-kimi-3
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3；DeepSeek V4 Pro (Max)
- Benchmark 或真实任务名称: τ³-Banking（agentic tool use）；AA Agentic Index
- K3 的结果: tau3-banking 33.4%；Agentic Index 50.1%
- 对比模型及结果: DeepSeek V4 Pro (Max)：tau3-banking 未列出；Agentic Index 36.4%
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 自有评测管线，细节未在转引页展开；AA 模型页注明 K3 为 reasoning 模型、1M 上下文
- 是否官方自测: 否
- 可疑评测条件差异: 33.4 的绝对水平偏低，需对照 tau3 全榜才知其相对位置；转引页无法看到完整榜单
- 能支持什么: 有独立机构实测的 K3 工具使用类分数存在，且明显高于 DeepSeek V4 Pro Max
- 不能证明什么: 不能证明 tau3-banking 33.4 在全部模型中的排名；数字未经 AA 官网逐条核验（动态页面）
- 可信度: 中
- 限制说明: 二手转引，建议权重开放后复查 AA 官网

### AGT-09
- 能力类别: Agent工具调用
- 具体主张: K3 没有公布 MCPMark 成绩——K2.6 官方公布过 MCPMark 55.9（旧任务集），而 MCPMark Verified 官方榜单目前是 gpt-5.5 (xhigh) 92.9%、kimi-k2.7 81.1%；K3 在该榜缺席
- 证据等级: B（MCPMark 官方 GitHub 仓库）+ A（K2.6 官方博客）
- 来源名称: eval-sys/mcpmark GitHub README；Kimi K2.6 官方技术博客
- 发布机构或作者: eval-sys（MCPMark 团队）；Moonshot AI
- 原始页面地址: https://github.com/eval-sys/mcpmark ; https://www.kimi.com/blog/kimi-k2-6
- 发布日期: 2026-06-12（MCPMark Verified 公告）/ 2026-04-20（K2.6 博客）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（缺席）；Kimi K2.7；Kimi K2.6；GPT-5.5
- Benchmark 或真实任务名称: MCPMark / MCPMark Verified（Notion/GitHub/Filesystem/Postgres/Playwright 真实 MCP 环境，pass@k 与 pass^k 稳定性指标）
- K3 的结果: 未公布 / 未验证
- 对比模型及结果: gpt-5.5 (xhigh) 92.9%（Verified）；kimi-k2.7 81.1%（Verified）；K2.6 55.9（官方自测，旧集，官方自述早期版本分数"已废弃、不可直接比较"）
- 测试条件（Harness / 思考强度 / 上下文管理等）: MCPMark-Agent 标准工具调用循环、隔离沙箱、版本锁定环境；K2.6 官方自测为旧任务集
- 是否官方自测: 混合（Verified 榜单为第三方；K2.6 55.9 为官方）
- 可疑评测条件差异: 新旧任务集不可比；K3 发布仅 1 天，第三方来不及测
- 能支持什么: 截至 2026-07-17，K3 在最直接的 MCP 工具调用稳定性公开评测上无任何可核验数据；"K3 工具调用强"在 MCPMark 维度未验证
- 不能证明什么: 不能证明 K3 MCPMark 会低；缺席≠差
- 可信度: 高（对"缺席"这一事实）
- 限制说明: 需跟踪 MCPMark 后续更新

### AGT-10
- 能力类别: Agent工具调用
- 具体主张: Claw Eval（pass^3 / pass@3）同样只有 K2.6 代官方数据：pass^3 62.3 / pass@3 80.9（v1.1，max-tokens-per-step=16384）；K3 官方博客未公布 Claw Eval
- 证据等级: A（K2.6 官方博客）
- 来源名称: Kimi K2.6 官方技术博客 Benchmark Table + Footnotes
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k2-6
- 发布日期: 2026-04-20
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K2.6；GPT-5.4；Claude Opus 4.6；Gemini 3.1 Pro；Kimi K2.5；K3（缺席）
- Benchmark 或真实任务名称: Claw Eval v1.1（pass^3 一致性 / pass@3 通过率）
- K3 的结果: 未公布 / 未验证
- 对比模型及结果: K2.6 pass^3 62.3 / pass@3 80.9；Opus 4.6 pass^3 70.4 / pass@3 82.4（K2.6 在 pass^3 上明显落后 Opus 4.6）
- 测试条件（Harness / 思考强度 / 上下文管理等）: Claw Eval v1.1，max-tokens-per-step = 16384（官方脚注）
- 是否官方自测: 是（K2.6 代）
- 可疑评测条件差异: pass^3（三次全对）远比 pass@3 苛刻，是"多步稳定性"的直接度量；K2.6 在此项落后 Opus 4.6 达 8.1 分
- 能支持什么: ① Kimi 系上一代在持续稳定性（pass^k）指标上曾显著弱于 Opus；② K3 官方选择不公布该项，该维度证据空白
- 不能证明什么: 不能证明 K3 的 pass^3 高低
- 可信度: 高（对"K3 未公布"）；中（对 K2.6 数字本身）
- 限制说明: K3 是否补测未知

### AGT-11
- 能力类别: Agent工具调用
- 具体主张: OSWorld-Verified 也只有 K2.6 代数据：73.1（GPT-5.4 75.0、Opus 4.6 72.7）；K3 官方未公布；第三方 BenchLM 的 agentic 权重中 OSWorld-Verified 占 35%，K3 该项"Not measured"
- 证据等级: A（K2.6 官方博客）+ B（BenchLM 对比页）
- 来源名称: Kimi K2.6 官方技术博客；BenchLM《Claude Opus 4.6 vs Kimi K3》
- 发布机构或作者: Moonshot AI；BenchLM.ai
- 原始页面地址: https://www.kimi.com/blog/kimi-k2-6 ; https://benchlm.ai/compare/claude-opus-4-6-vs-kimi-3
- 发布日期: 2026-04-20 / 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K2.6；Kimi K3（缺席）
- Benchmark 或真实任务名称: OSWorld-Verified（真实 OS 桌面 agent 操作）
- K3 的结果: 未公布 / 未验证
- 对比模型及结果: K2.6 73.1；GPT-5.4 75.0；Opus 4.6 72.7（K2.6 官方表）
- 测试条件（Harness / 思考强度 / 上下文管理等）: K2.6 官方测试细节见 K2.6 博客脚注；BenchLM 端 K3 无数据
- 是否官方自测: 是（K2.6 代）
- 可疑评测条件差异: 桌面操作类评测对 harness（截图回路、动作空间）极敏感
- 能支持什么: "K3 是强电脑操作 agent"目前无任何公开分数支撑
- 不能证明什么: 不能证明 K3 OSWorld 能力弱
- 可信度: 高（对"未公布"这一事实）
- 限制说明: 同上，跟踪后续

### AGT-12
- 能力类别: 产品能力
- 具体主张: K3 在一次连续 48 小时自主运行中完成一颗推理芯片的设计、优化与验证（Nangate 45nm，4mm²，100MHz 时序收敛，仿真解码 >8,700 tokens/s，146 万标准单元，0.277MB SRAM，INT4 MAC 阵列）
- 证据等级: A（官方博客自述）；C（VentureBeat 转述并评论）
- 来源名称: Kimi K3 官方技术博客（Chip Design 一节）；VentureBeat 报道
- 发布机构或作者: Moonshot AI；VentureBeat
- 原始页面地址: https://www.kimi.com/blog/kimi-k3 ; https://venturebeat.com/technology/chinas-moonshot-ai-releases-kimi-k3-the-largest-open-source-model-ever-rivaling-top-u-s-systems
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（官方称"early proof of concept"，未注明具体 checkpoint）
- Benchmark 或真实任务名称: 48 小时端到端芯片设计（开源 EDA 工具链）
- K3 的结果: 单次 48h 自主运行完成设计-优化-验证全流程；4mm²、100MHz、>8,700 tok/s（仿真）
- 对比模型及结果: 无对比模型
- 测试条件（Harness / 思考强度 / 上下文管理等）: 官方未披露 harness 细节、人工干预次数、失败重启次数；"single 48-hour autonomous run"为官方措辞
- 是否官方自测: 是
- 可疑评测条件差异: 无完整日志/录像公开；"自主"程度不可核验；芯片为教学级 PoC 而非生产芯片
- 能支持什么: K3 具备以"天"为单位的任务编排潜力（官方证据级）
- 不能证明什么: 不能证明 48 小时全程无人工干预；不能证明第三方可复现；不能证明该能力可迁移到任意工程任务
- 可信度: 中（官方背书 + 媒体转述，缺原始记录）
- 限制说明: VB 报道本身也是基于官方材料，非独立验证；21 世纪经济报道提到马斯克在相关报道下评论"Impressive"，属社媒反应，不构成技术验证（D 级，不采为证据条目）

### AGT-13
- 能力类别: 产品能力
- 具体主张: 官方另有两个长程持续执行案例：① GPU kernel 优化——独立沙箱内最长 24 小时 profile/重写/benchmark 四项任务（H200 及另一厂商 GPGPU），K3 与 Fable 5 (with fallback) 相当、明显优于 Opus 4.8 / GPT 5.6 Sol / GPT 5.5；② 计算天体物理 I-Love-Q 复现——约 2 小时完成资深研究者 1–2 周工作，阅读交叉验证 20+ 篇论文、生成 3,000+ 行 Python
- 证据等级: A
- 来源名称: Kimi K3 官方技术博客（Kernel Optimization / Coding for Research 两节）
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（kernel 部分注明"开发后期的早期版本 K3 已承担团队多数 kernel 优化工作"）
- Benchmark 或真实任务名称: 24h kernel 优化沙箱测试；I-Love-Q 关系复现
- K3 的结果: 与 Fable 5 相当、优于 Opus 4.8/GPT 5.6 Sol/GPT 5.5（kernel）；约 2 小时完成复现（astro）
- 对比模型及结果: 见上（官方定性描述，未给出逐模型量化分数）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 相同沙箱、最长 24 小时；官方注明"部分轨迹含可接受的精度捷径"；Fable 5 由第三方评测且可能含 fallback
- 是否官方自测: 是
- 可疑评测条件差异: kernel 结果无量化分数表，只有定性结论；"早期版本 K3"与发布版可能存在差异
- 能支持什么: K3 支持小时级–天级持续工程会话的官方证据（多案例、跨硬件）
- 不能证明什么: 无第三方复现；量化优势幅度未知
- 可信度: 中
- 限制说明: 定性案例，缺原始轨迹

### AGT-14
- 能力类别: 演进史
- 具体主张: K3 之前的 Kimi 模型已有可核实的长时间自主运行记录：K2.6 官方博客披露 ① RL infra 团队的 K2.6 agent 连续自主运行 5 天（监控、事故响应、系统运维，公开了匿名化 worklog）；② 12 小时连续执行、4,000+ 次工具调用、14 轮迭代完成 Zig 推理优化（~15→~193 tok/s）；③ 13 小时、1,000+ 次工具调用改造 exchange-core（吞吐 +185%）
- 证据等级: A
- 来源名称: Kimi K2.6 官方技术博客（Long-Horizon Coding / Proactive Agents 两节）
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k2-6
- 发布日期: 2026-04-20
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K2.6
- Benchmark 或真实任务名称: 5 天运维 agent worklog；12h Zig 推理优化；13h exchange-core 改造
- K3 的结果: 不适用（前身模型）；用于校准"K3 多小时/48h"主张的叙事连续性
- 对比模型及结果: 无
- 测试条件（Harness / 思考强度 / 上下文管理等）: 官方自述；worklog 匿名化处理
- 是否官方自测: 是
- 可疑评测条件差异: 均为官方挑选的成功案例；无失败率统计
- 能支持什么: "多天/多小时自主运行"是 Kimi 产品线的延续性主张，非 K3 首次编造；K2.6 时代即有 5 天案例
- 不能证明什么: 不能证明这些案例有第三方审计；不能外推 K3 的实际稳定性
- 可信度: 中
- 限制说明: 官方营销语境下的案例集

### AGT-15
- 能力类别: Agent工具调用
- 具体主张: Agent Swarm 与单 agent 的差异证据：K2.5 代 100 子 agent / 1,500 工具调用 / 比串行快 4.5 倍；K2.6 代扩至 300 子 agent / 4,000 协调步数；K2.6 官方 BrowseComp 单 agent 83.2 vs agent swarm 86.3（+3.1）；K3 推出独立变体 K3 Swarm Max（"大规模搜索、批处理"），但 K3 代未公布任何 swarm vs 单 agent 的对比分数
- 证据等级: A（K2.5/K2.6 官方博客）+ C（aireiter 对 K3 Swarm Max 应用内截图的核验）
- 来源名称: Kimi 官方《Agent Swarm: Scale Out, Not Just Up》；Kimi K2.6 官方博客；aireiter.com K3 上手文
- 发布机构或作者: Moonshot AI；AIReiter
- 原始页面地址: https://www.kimi.com/blog/agent-swarm ; https://www.kimi.com/blog/kimi-k2-6 ; https://aireiter.com/blog/kimi-k3
- 发布日期: 2025（Agent Swarm 文）/ 2026-04-20 / 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K2.5 / K2.6 / K3 Max / K3 Swarm Max
- Benchmark 或真实任务名称: BrowseComp（单 agent vs agent swarm）；Agent Swarm 产品能力
- K3 的结果: K3 Swarm Max 变体存在（产品确认）；K3 代 swarm 分数未公布
- 对比模型及结果: K2.6：单 agent 83.2 → swarm 86.3（BrowseComp）；K2.5：74.9 → 78.4
- 测试条件（Harness / 思考强度 / 上下文管理等）: 官方 swarm 架构：动态任务分解、异构子 agent 并行；K3 官方博客的 91.2 为单 agent 口径
- 是否官方自测: 是（分数部分）
- 可疑评测条件差异: swarm 提分（+3.1）来自 K2.6 代，不能自动平移到 K3；K3 单 agent 已达 91.2，swarm 边际收益未知
- 能支持什么: ① swarm 对检索类任务有官方量化增益（K2.6 代）；② K3 产品线确实区分单 agent（K3 Max）与 swarm（K3 Swarm Max）
- 不能证明什么: 不能证明 K3 swarm 的具体增益；K3 Swarm Max 无独立 benchmark
- 可信度: 中
- 限制说明: K3 代 swarm 证据目前只有产品形态，无性能数据

### AGT-16
- 能力类别: 局限与失败
- 具体主张: 官方自认三项局限直接命中 agent 场景：① 对历史思考内容敏感——harness 未完整回传 thinking 历史、或会话中途切到 K3，生成质量会"高度不稳定"，官方建议使用 Kimi Code 等已验证 harness；② 过度主动——意图模糊时会替用户做非预期决定，需在 system prompt / AGENTS.md 中显式约束；③ 用户体验与 Fable 5、GPT 5.6 Sol 有明显差距
- 证据等级: A
- 来源名称: Kimi K3 官方技术博客 Limitations 一节
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 非 benchmark；官方局限性声明
- K3 的结果: 不适用
- 对比模型及结果: 官方承认 UX 差距（对比 Fable 5 / GPT 5.6 Sol）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 与 agent harness 深度耦合：thinking-history 保留模式是 K3 后训练方式
- 是否官方自测: 是
- 可疑评测条件差异: 该局限意味着：任何未完整回传 thinking 历史的第三方 harness 测出的 K3 分数都可能系统性偏低——这是评估一切第三方 K3 agent 分数的关键上下文
- 能支持什么: K3 的工具调用可靠性存在官方确认的 harness 依赖风险与自主性越界风险
- 不能证明什么: 不能量化"过度主动"的频率
- 可信度: 高（官方白纸黑字）
- 限制说明: 对尽调极有价值：解释了为何不同 harness 下 K3 分数可能剧烈波动

### AGT-17
- 能力类别: 局限与失败
- 具体主张: Kimi 模型在第三方 agent 框架中的工具调用协议兼容问题有公开记录：kimi-k2.5 在无工具调用时返回 `tool_calls=[]` 而非 `tool_calls=None`，导致 AstrBot v4.18.3 agent loop 无法终止、正确答案被覆盖（有完整日志与根因分析）；K3 是否有同类问题未知
- 证据等级: C
- 来源名称: GitHub Issue《[Bug] kimi-k2.5 返回 tool_calls=[] 导致 agent loop 不终止》
- 发布机构或作者: AstrBotDevs/AstrBot 社区（issue 提交者）
- 原始页面地址: https://github.com/AstrBotDevs/AstrBot/issues/5728
- 发布日期: 2026-03-04
- 获取日期: 2026-07-17
- 涉及模型版本: kimi-k2.5（K3 未涉及）
- Benchmark 或真实任务名称: 真实 agent 框架（AstrBot）多轮工具调用
- K3 的结果: 未验证
- 对比模型及结果: issue 指出"可能同样影响其他返回 tool_calls=[] 的模型"
- 测试条件（Harness / 思考强度 / 上下文管理等）: AstrBot v4.18.3；master 已修复判断逻辑
- 是否官方自测: 否
- 可疑评测条件差异: 属框架侧健壮性问题与模型侧协议习惯的叠加
- 能支持什么: Kimi 系模型在非标 harness 中的工具调用边缘行为曾造成实际故障；评估 K3 时应优先用官方验证过的 Kimi Code harness（与 AGT-16 互证）
- 不能证明什么: 不能证明 K3 存在同一 bug
- 可信度: 高（有完整日志与代码级根因）
- 限制说明: 前代模型、已修复；仅作风险模式参考

### AGT-18
- 能力类别: Agent工具调用
- 具体主张: 第三方上手实测（非系统评测）：K3 Max 当前仅 max 思考档、每次响应思考时间长；在 Kimi Code 桌面端跑大型任务 4 小时仅耗约 15% 配额；可稳定进入预计超 1 小时的单次长任务；编码体感约 Claude Opus 4.8 档
- 证据等级: C
- 来源名称: AIReiter《Kimi K3: The 1M-Context Agent Flagship, Hands-On》
- 发布机构或作者: AIReiter（第三方 API 聚合站博客）
- 原始页面地址: https://aireiter.com/blog/kimi-k3
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 Max（Kimi Code 桌面客户端）
- Benchmark 或真实任务名称: 真实上手（构建 Mac 原生网络工具界面等）
- K3 的结果: 长任务持续运行能力初步确认；4h 窗口耗 ~15% 配额；思考时间长
- 对比模型及结果: 体感"around Claude Opus 4.8 tier"（作者主观）
- 测试条件（Harness / 思考强度 / 上下文管理等）: Kimi Code 桌面端、max 思考档（唯一可选）
- 是否官方自测: 否
- 可疑评测条件差异: 单作者、单环境、无对照实验；网站本身有 API 销售利益相关
- 能支持什么: K3 长程执行的产品形态（长思考 + 时间制配额）在发布首日即可用，与官方定位一致
- 不能证明什么: 不能证明稳定性/失败率的统计结论；"Opus 4.8 档"是主观体感
- 可信度: 中低
- 限制说明: 首日上手，样本极小

### AGT-19
- 能力类别: Agent工具调用
- 具体主张: Artificial Analysis 独立实测的 K3 运行特征：Intelligence Index 57（第 4/189，领先 Opus 4.8 的 56 一分）；输出速度 62 tok/s（低于均值 70）；TTFT 1.99s；跑完整套评测生成 130M tokens（"very verbose"，约为均值 63M 的两倍）；评测总成本 $2,690.80；1M 上下文确认
- 证据等级: B
- 来源名称: Artificial Analysis 模型页《Kimi K3 - Intelligence, Performance & Price Analysis》
- 发布机构或作者: Artificial Analysis
- 原始页面地址: https://artificialanalysis.ai/models/kimi-k3
- 发布日期: 2026-07（页面持续更新，抓取决 2026-07-17）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（reasoning，官方 API）
- Benchmark 或真实任务名称: AA Intelligence Index v4.1（含 GDPval-AA v2、τ³-Banking、Terminal-Bench v2.1、SciCode、HLE、GPQA Diamond、CritPt、AA-Omniscience、AA-LCR 共 9 项）
- K3 的结果: 综合 57（#4/189）；62 tok/s；130M 输出 tokens；$2,690.80
- 对比模型及结果: 同价位推理模型中位数：Index 30、70.2 tok/s、63M tokens、TTFT 2.58s
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 自有管线、官方 API；agentic 指数 τ³-Banking 已含在 v4.1 内
- 是否官方自测: 否
- 可疑评测条件差异: K3 仅 max 档可选，高 verbose 意味着同等任务 token 成本显著更高——"分数/成本比"弱于"分数"本身
- 能支持什么: 独立机构确认 K3 综合能力进入前 5；同时量化其"慢且啰嗦"的 agent 运行成本特征
- 不能证明什么: AA 页面动态图表中的逐 benchmark 分数（如 tau3-banking 33.4）未能从正文直接核到，相关数字见 AGT-08 转引
- 可信度: 中高
- 限制说明: AA 的 K3 数字截至抓取日仍在更新；与 AGT-07 的版本差即源于此

### AGT-20
- 能力类别: Agent工具调用
- 具体主张: 官方 agentic 表中更多"非领先"证据：Job Bench K3 52.9 低于 Fable 5 57.4（但高于 GPT 5.6 Sol 46.5 / Opus 4.8 48.4）；Office QA Pro K3 63.3 低于 Fable 5 69.9*、Opus 4.8 63.9*；DeepSearchQA F1 K3 95.0 高于 Fable 5 94.2 / Opus 4.8 93.1；SpreadsheetBench 2 K3 34.8 第一
- 证据等级: A
- 来源名称: Kimi K3 官方技术博客 Full Benchmark Table
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max）
- Benchmark 或真实任务名称: Job Bench / Office QA Pro / DeepSearchQA / SpreadsheetBench 2
- K3 的结果: 52.9 / 63.3 / 95.0 / 34.8
- 对比模型及结果: Job Bench：Fable 5 57.4、GPT 5.6 Sol 46.5、Opus 4.8 48.4、GPT 5.5 38.3、GLM-5.2 43.4；Office QA Pro：Fable 5 69.9*、GPT 5.6 Sol 63.2*、Opus 4.8 63.9*、GPT 5.5 60.9*、GLM-5.2 41.4；DeepSearchQA：Fable 5 94.2、Opus 4.8 93.1；SpreadsheetBench 2：Fable 5 34.7*、GPT 5.6 Sol 32.4*、Opus 4.8 31.6*、GPT 5.5 29.1*、GLM-5.2 28.1
- 测试条件（Harness / 思考强度 / 上下文管理等）: Office QA Pro / SpreadsheetBench 2：K3、GLM、Claude 系用 Claude Code harness，GPT 系用 Codex；Office QA Pro 全部 PDF 以图片形式提供、无机器可读文本（带 * 分数官方标注特殊条件）
- 是否官方自测: 是
- 可疑评测条件差异: 带 * 分数为不同条件下的重测/引用混合；harness 按厂商分治（Claude Code vs Codex），交叉比较有系统性偏差风险
- 能支持什么: K3 的 agentic 表现是"按 benchmark 分胜负"的混合画像：检索/表格类领先，求职/办公 QA 类落后 Fable 5
- 不能证明什么: 不能得出"K3 agent 全面第一"或"全面不如闭源"的单一结论
- 可信度: 中高
- 限制说明: 官方表格本身是最好的"反宣传稿"材料
