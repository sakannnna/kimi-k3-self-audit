# 04_coding.md — Kimi K3 长程编程证据核验

## 研究范围说明

本文件核验 Kimi K3（2026-07-16/17 发布）在编程/长程编程维度的全部公开证据，覆盖官方公布的 8 项编程 benchmark（DeepSWE、ProgramBench、Terminal-Bench 2.1、FrontierSWE、SWE Marathon、PostTrainBench、MLS Bench Lite、Kimi Code Bench 2.0）及官方案例中未列入大表的 SciCode / LiveCodeBench / SWE-bench 系列。核心方法：以官方技术博客全文为基准，逐一打开各 benchmark 的官方榜单页面（DeepSWE、FrontierSWE、SWE-Marathon、vals.ai ProgramBench、Artificial Analysis Terminal-Bench v2.1），核对 K3 是否已上榜、对比模型分数是否一致、测试条件是否可比。所有"获取日期"为 2026-07-17。

关键总体结论（详见各条目）：
1. Kimi 官方大表中的 K3 编程分数**全部为厂商自测**；截至今天，DeepSWE、FrontierSWE、SWE-Marathon 三个官方榜单均**未列出 K3**。
2. 对比模型分数与官方榜单大体吻合（DeepSWE、ProgramBench），但 **SWE-Marathon 出现巨大冲突**（官方榜 Opus 4.8 = 26%，Kimi 表中 Opus 4.8 = 40.0）。
3. 官方 footnotes 明确承认混合 harness（KimiCode / Claude Code / Codex / Terminus 2 / 官方数字混用）、全部 max 思考强度、PostTrainBench 中 Fable 5 存在 fallback 到 Opus 4.8 的机制。
4. K3 大表**完全没有** SWE-bench Verified/Pro、LiveCodeBench、SciCode 分数——而这些正是 K2.6 时代主打的编程指标，属于显著的信号性缺席。

## 实际使用过的搜索关键词清单

- "Kimi K3 release benchmarks DeepSWE ProgramBench Terminal-Bench"
- "Kimi K3 发布 编程 benchmark DeepSWE 67.5 Terminal-Bench 88.3"
- "DeepSWE benchmark leaderboard official mini-SWE-agent"
- "\"SWE Marathon\" benchmark long-horizon coding leaderboard"
- "SWE-bench verified leaderboard July 2026 Kimi K3"

## 实际打开过的 URL 清单

- https://www.kimi.com/blog/kimi-k3 （官方技术博客全文，含完整 benchmark 大表与 16 条 footnotes）
- https://deepswe.datacurve.ai/ （DeepSWE 官方榜单，页面标注 updated July 16, 2026）
- https://www.frontierswe.com/ （FrontierSWE 官方榜单）
- https://www.tbench.ai/leaderboard （Terminal-Bench 官方入口页；2.1 子榜为 JS 动态渲染，未能读到行数据）
- https://www.vals.ai/benchmarks/programbench （vals.ai ProgramBench 页，标注 Updated 7/14/2026）
- https://artificialanalysis.ai/evaluations/terminalbench-v2-1 （AA 独立 Terminal-Bench v2.1 页）
- https://artificialanalysis.ai/models/kimi-k3 （AA K3 模型页；数值图表为 JS 渲染未取到，数字改经 nxcode 与 benchlm 转引）
- https://www.nxcode.io/resources/news/kimi-k3-benchmarks-coding-agent-evaluation-guide-2026 （NxCode 评测指南全文）
- https://www.swe-marathon.org/ （SWE-Marathon 官方榜单）
- https://aireiter.com/blog/kimi-k3 （AIReiter 上手实测）

---

### CODE-01
- 能力类别: 长程编程
- 具体主张: Moonshot 官方发布 K3 编程 benchmark 大表：DeepSWE 67.5、ProgramBench 77.8、Terminal-Bench 2.1 88.3、FrontierSWE 81.2（支配率）、SWE Marathon 42.0、PostTrainBench 36.6、MLS Bench Lite 48.3、Kimi Code Bench 2.0（内部）72.9；官方自述"overall performance still trails the most powerful proprietary models, Claude Fable 5 and GPT 5.6 Sol"，但"consistently outperforming other tested models"。
- 证据等级: A
- 来源名称: Kimi K3 官方技术博客 "Kimi K3: Open Frontier Intelligence"（Full Benchmark Table + Footnotes）
- 发布机构或作者: Moonshot AI（月之暗面）
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 (max)；对比 Claude Fable 5 (max, with fallback)、GPT 5.6 Sol (max)、Claude Opus 4.8 (max)、GPT 5.5 (xhigh)、GLM-5.2 (max)
- Benchmark 或真实任务名称: DeepSWE / ProgramBench / Terminal-Bench 2.1 / FrontierSWE / SWE Marathon / PostTrainBench / MLS Bench Lite / Kimi Code Bench 2.0
- K3 的结果: 67.5 / 77.8 / 88.3 / 81.2 / 42.0 / 36.6 / 48.3 / 72.9
- 对比模型及结果（按官方大表，顺序 Fable 5 / Sol / Opus 4.8 / GPT-5.5 / GLM-5.2）: DeepSWE 70.0/73.0/59.0/67.0/46.2；ProgramBench 76.8/77.6/71.9/70.8/63.7；TB2.1 84.6/88.8/84.6/83.4/82.7；FrontierSWE 86.6/71.3/66.7/64.9/67.3；SWE Marathon 35.0/39.0/40.0/14.0/13.0；PostTrainBench 41.4/34.6/34.1/28.4/34.3；MLS Bench Lite 49.9/46.2/42.8/35.5/40.4；KCB 2.0 76.9/64.8/71.7/69.0/64.2
- 测试条件（Harness / 思考强度 / 上下文管理等）: 官方 footnotes 总述：K3 全部结果 reasoning effort = max，temperature=1.0、top-p=1.0；按 benchmark 分别使用 KimiCode、Claude Code、Codex 三种 harness。具体：DeepSWE K3 用 KimiCode（67.5），另注明 mini-SWE-agent 下 67.3；TB2.1 K3 用 KimiCode，其余模型取各自最优 harness 的最好成绩（GLM-5.2 用 Claude Code；Fable/Opus 用 Terminus 2，引自 AA；GPT-5.5/Sol 用 Codex，引自 OpenAI 博客）；ProgramBench K3 用 KimiCode，其余引自 vals.ai；SWE Marathon K3/Opus/Fable 用 Claude Code，Sol 用 Codex；FrontierSWE K3 用 KimiCode、Sol 用 Codex，其余引自 frontierswe.com，支配率由 Moonshot 用官方脚本重算（截至 2026-07-16）；PostTrainBench K3/Fable/Sol 由 Moonshot 用官方 Harbor 实现自测（3 次平均），GLM/GPT-5.5/Opus 采用官方结果；MLS Bench Lite K3 用 KimiCode；KCB 2.0 K3 同时用 KimiCode 与 Claude Code。
- 是否官方自测: 是
- 可疑评测条件差异: 混合 harness（K3 始终用自家 KimiCode，对手取各家最优 harness 成绩）；全部 max/xhigh 思考强度，无低档对照；Fable 5 标注 "with fallback"；GPT-5.5 用 xhigh 而非 max。
- 能支持什么: K3 官方编程分数的原始出处与完整测试条件披露；这是核验其他一切证据的基准文档。官方主动披露混合 harness 与 fallback，透明度高于多数厂商。
- 不能证明什么: 不能证明 K3 在统一 harness 下领先；不能证明第三方可复现这些数字。
- 可信度: 高（作为"官方主张"的一手出处）；但作为"能力事实"需降级看待
- 限制说明: 大表中无 SWE-bench Verified/Pro、LiveCodeBench、SciCode；无置信区间；K3 的多数分数在发布日未见于各 benchmark 官方榜单（见 CODE-02/06/07）。

### CODE-02
- 能力类别: 长程编程
- 具体主张: 核验点①——DeepSWE 官方榜单（deepswe.datacurve.ai，页面标注 113 tasks · updated July 16, 2026）截至 2026-07-17 **未列出 Kimi K3**。榜单共 15 个模型，全部使用统一的 mini-swe-agent harness。
- 证据等级: B
- 来源名称: DeepSWE Leaderboard（官方）
- 发布机构或作者: Datacurve
- 原始页面地址: https://deepswe.datacurve.ai/
- 发布日期: 榜单更新 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: gpt-5.6-sol [max]、claude-fable-5 [max]、gpt-5.6-terra [max]、gpt-5.6-luna [max]、gpt-5.5 [xhigh]、claude-opus-4.8 [max]、claude-sonnet-5、grok-4.5、muse-spark-1.1、gpt-5.4、glm-5.2 [max]、gemini-3.5-flash、kimi-k2.7-code、claude-sonnet-4.6、gemini-3.1-pro
- Benchmark 或真实任务名称: DeepSWE v1.1（113 任务 / 91 仓库 / 5 语言，pass@1 含 95% 置信区间、成本、输出 token、步数）
- K3 的结果: 未上榜（官方页无 K3 行）
- 对比模型及结果: gpt-5.6-sol [max] 73%±3%（$8.39/任务）；claude-fable-5 [max] 70%±4%（$21.63/任务）；gpt-5.6-terra 70%±3%；gpt-5.6-luna 67%±4%；gpt-5.5 [xhigh] 67%±6%；claude-opus-4.8 [max] 59%±2%；glm-5.2 [max] 44%±2%；kimi-k2.7-code 31%±1%（$2.82/任务）
- 测试条件: 全部模型统一 mini-swe-agent harness（固定 commit adfe2023），隔离容器、无网络、2.5 小时 wall-clock 上限，无步数/成本上限
- 是否官方自测: 否（DeepSWE 由第三方 Datacurve 运营；各模型分数为榜单方跑或提交后按统一 harness 展示）
- 可疑评测条件差异: Kimi 博客 footnote 称 K3 在 mini-SWE-agent 下 67.3"from the official DeepSWE leaderboard"，但今日官方榜单页面（含 15/15 模型完整列表）无 K3 行。可能原因：Moonshot 自测后未提交/未被收录；或提交尚在审核。
- 能支持什么: ① K3 的 DeepSWE 67.3/67.5 截至今天仍是厂商自测，未被榜单方确认；② Kimi 大表中 Fable 70.0 / Sol 73.0 / GPT-5.5 67.0 / Opus 59.0 与官方榜完全吻合，说明大表对比列来源可靠；③ **GLM-5.2 不一致**：官方榜 44%±2%，Kimi 大表用 GLM 博客的 46.2——Kimi 选择了对手方自报的更高数字。
- 不能证明什么: 不能证明 K3 真实 DeepSWE 水平；67.3 若属实将排在 GPT-5.5（67%）附近、低于 Sol（73%）。
- 可信度: 高
- 限制说明: 网页经 kimi_fetch_v2 抓取，完整列出 15 个模型；不排除抓取后数小时内榜单更新。

### CODE-03
- 能力类别: 长程编程
- 具体主张: DeepSWE 测量什么：113 个从零原创（非改编自真实 commit/PR）的长程软件工程任务，覆盖 91 仓库、5 种语言（TypeScript/Go/Python/JavaScript/Rust），手写行为验证器；任务 prompt 约为 SWE-bench Pro 一半长，但参考解代码量约 5.5 倍、输出 token 约 2 倍；主打抗污染。
- 证据等级: B
- 来源名称: DeepSWE 官方博客 + arXiv 论文（2607.07946）
- 发布机构或作者: Datacurve（Wenqi Huang, Charley Lee, Leonard Tng, Serena Ge）
- 原始页面地址: https://deepswe.datacurve.ai/blog/deepswe ；https://arxiv.org/html/2607.07946v1
- 发布日期: 2026-05-26（博客）；2026-07-08（arXiv）
- 获取日期: 2026-07-17
- 涉及模型版本: 不涉及 K3（K3 发布前）
- Benchmark 或真实任务名称: DeepSWE
- K3 的结果: 无
- 对比模型及结果: 发布时快照：gpt-5.5 [xhigh] 70%±3%、gpt-5.4 56%、claude-opus-4.7 54%、kimi-k2.6 24%±2%
- 测试条件: 统一 mini-swe-agent；Pier（Harbor 兼容）运行；每任务隔离 Docker；air-gapped
- 是否官方自测: 否
- 可疑评测条件差异: 固定 mini-swe-agent 而非各家原生 CLI（Claude Code/Codex/Cursor），论文自述这是为了测"模型"而非脚手架；官方承认局限：仅 ≥500 star 开源仓库、5 种语言、C++/Java 覆盖不足。
- 能支持什么: DeepSWE 67.3/67.5 这一分数的语义——低污染、长程、统一 harness 下的 pass@1；以及 K2.6（24%）→ K2.7 Code（31%，见 CODE-02）→ K3（声称 67.3）的代际跨度之大，本身就提示需要第三方复现。
- 不能证明什么: 不直接证明任何 K3 数字。
- 可信度: 高
- 限制说明: 发布方 Datacurve 为数据标注公司，与 Moonshot 无公开利益关联；榜单行仍属"自报+统一 harness"混合模式。

### CODE-04
- 能力类别: 长程编程
- 具体主张: 核验点①——Terminal-Bench 2.1 的独立标尺：Artificial Analysis 独立运营 Terminal-Bench v2.1（89 任务，Terminus 2 harness，e2b 沙箱，pass@1，每任务 3 次重复）。截至 2026-07-17，AA 页显示领先成绩为 GPT-5.6 Sol (xhigh) 89.5%、GPT-5.6 Terra (max) 88.0%、GPT-5.6 Sol (max) 88.0%。Kimi 大表中 K3 的 88.3 是 Moonshot 用 KimiCode 自测，非 AA 独立结果；大表对比列 Claude 系 84.6 引自 AA（Terminus 2）、GPT 系 88.8 引自 OpenAI 博客（Codex）。
- 证据等级: B
- 来源名称: Artificial Analysis — Terminal-Bench v2.1 Benchmark Leaderboard
- 发布机构或作者: Artificial Analysis（独立评测机构）
- 原始页面地址: https://artificialanalysis.ai/evaluations/terminalbench-v2-1
- 发布日期: 页面持续更新；获取时 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: GPT-5.6 Sol (xhigh/max)、GPT-5.6 Terra (max) 等 156 模型池中的 30 个展示
- Benchmark 或真实任务名称: Terminal-Bench v2.1（Laude Institute / Stanford / 开源社区；v2.0 的修复版，修补 Dockerfile 与指令-测试不一致）
- K3 的结果: AA 页面前三文字摘要未出现 K3；第三方镜像 benchlm（标注来源为 AA，2026-07-15/16 核实）记录 "AA Terminal-Bench 2.1: Kimi K3 = 85.0%"——即 AA 很可能已独立测出 K3 = 85.0（Terminus 2），比 Kimi 自报的 88.3（KimiCode）低 3.3 分
- 对比模型及结果: GPT-5.6 Sol (xhigh) 89.5、Terra (max) 88.0、Sol (max) 88.0（AA 独立）；Kimi 大表对比列：Fable 84.6、Opus 84.6（AA/Terminus 2）；Sol 88.8、GPT-5.5 83.4（OpenAI 博客/Codex）；GLM-5.2 82.7（GLM 博客/Claude Code）
- 测试条件: AA：Terminus 2 + e2b，pass@1 avg@3；Kimi 自测 K3：KimiCode harness
- 是否官方自测: 否（AA 部分）；K3 的 88.3 为官方自测
- 可疑评测条件差异: K3 用 KimiCode，对比模型分别取 Terminus 2 / Claude Code / Codex 的最好成绩——harness 不同；nxcode 指出"88.3 需要公开轨迹与同框架复现才能成为干净的比较事实"。
- 能支持什么: ① K3 的 TB2.1 独立复现值（85.0，若 benchlm 镜像准确）仍属第一梯队，但低于自报值；② 大表中"K3 88.3 逼近 Sol 88.8"的比较跨越了两套 harness 与两个来源。
- 不能证明什么: 85.0 的镜像值未能直接在 AA 页面文字区核到（图表为 JS 渲染），需后续人工确认。
- 可信度: 中
- 限制说明: tbench.ai 官方 2.1 榜单子页为动态渲染，本次未能读取行数据；K3 是否已提交官方榜单未确认。

### CODE-05
- 能力类别: 长程编程
- 具体主张: 核验点①③——ProgramBench（vals.ai 镜像页，Updated 7/14/2026）：200 个任务，只给可执行文件+行为文档，不给源码、不能联网，需重建程序并通过超 24.8 万项隐藏行为测试。官方指标 Fully Resolved 极其严格：领先模型也只完全解出极少任务（Fable 5 仅 4 个，Opus 4.8 仅 2 个）。Kimi 大表的 77.8 是 Raw Pass Rate（隐藏测试平均通过率），不是完全解决率。K3 未出现在 vals.ai 页面要点中。
- 证据等级: B
- 来源名称: ProgramBench — vals.ai benchmark 页
- 发布机构或作者: vals.ai（镜像 ProgramBench 团队的数据）
- 原始页面地址: https://www.vals.ai/benchmarks/programbench
- 发布日期: 页面标注 Updated 7/14/2026
- 获取日期: 2026-07-17
- 涉及模型版本: Claude Fable 5、Claude Opus 4.8、GPT-5.6 Sol、GPT 5.5、GPT 5.4 等
- Benchmark 或真实任务名称: ProgramBench（200 任务）
- K3 的结果: 不在 vals.ai 页（Kimi 自报 77.8 Raw Pass Rate，KimiCode harness）
- 对比模型及结果: Fable 5 Raw Pass Rate 76.80%（与 Kimi 大表 76.8 完全吻合）、66 个 Almost Resolved、4 个 Fully Resolved；Opus 4.8 71.88%（大表 71.9）、31 个 Almost Resolved、2 个 Fully Resolved；GPT 5.4 68.6%（成本 <$8/任务）；Kimi 大表另列 Sol 77.6、GPT-5.5 70.8、GLM-5.2 63.7
- 测试条件: vals.ai 按 ProgramBench 官方协议跑；Kimi 大表对比列引自 vals.ai，K3 行为 Moonshot 用 KimiCode 自测
- 是否官方自测: K3 分数：是；对比分数：否
- 可疑评测条件差异: "77.8 排名第一"的解读风险高——Raw Pass Rate 与 Fully Resolved 是两个数量级的概念；Fable 5 Raw 76.8 但 Fully Resolved 只有 4/200。媒体（ifanr 等）直接写"Program Bench 77.8 排名第一"未注明口径。
- 能支持什么: K3 若 77.8 属实，说明其行为级重建能力略超 Fable 5（76.8）与 Sol（77.6）；但"完全重建程序"层面所有模型都极弱。
- 不能证明什么: 不能证明 K3 重建了 77.8% 的程序；不能证明 K3 在 Fully Resolved 口径下领先（该口径未公布）。
- 可信度: 高（对 vals.ai 侧）；K3 数值本身为官方自测
- 限制说明: vals.ai 页面 Huge 表格经抓取截断，K3 是否在其完整模型列表尾部未能 100% 排除，但页面"Key Takeaways"仅提 Fable 5/Opus，且更新日期（7/14）早于 K3 发布。

### CODE-06
- 能力类别: 长程编程
- 具体主张: 核验点①——FrontierSWE 官方榜单（frontierswe.com，Proximal 运营）截至 2026-07-17 **未列出 K3**。官方榜支配率（Dominance = 对随机对手的任务级胜率）与 Kimi 大表的"重算值"存在系统性差异：官方榜 Fable 5 = 89%，Kimi 重算 Fable 5 = 86.6。
- 证据等级: B
- 来源名称: FrontierSWE 官方 Leaderboard
- 发布机构或作者: Proximal
- 原始页面地址: https://www.frontierswe.com/
- 发布日期: 页面持续更新；Kimi footnote 称其重算截至 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: 官方榜：Fable 5（Claude Code）、Grok 4.5（Grok CLI）、Opus 4.8（Claude Code）、GLM-5.2（Claude Code）、GPT-5.5（Codex）、Opus 4.7/4.6、GPT-5.4、Composer 2.5、Gemini 3.1 Pro、Kimi K2.6（Kimi CLI）、Kimi K2.5 等 15 个
- Benchmark 或真实任务名称: FrontierSWE（实现 / 性能优化 / 研究三类超高难任务；5 个实现任务所有模型 0/5 完全成功，用 best@5 测试通过率做部分分排名）
- K3 的结果: 未上榜；Kimi 自报支配率 81.2（KimiCode harness，官方脚本重算）
- 对比模型及结果（官方榜 vs Kimi 大表）: Fable 5：官方 89% vs 大表 86.6；Opus 4.8：官方 73% vs 大表 66.7；GLM-5.2：官方 72% vs 大表 67.3；GPT-5.5：官方 70% vs 大表 64.9；GPT-5.6 Sol：官方榜无此行 vs 大表 71.3（Codex，Moonshot 自测）；Kimi K2.6：官方 25%（Kimi CLI）
- 测试条件: 官方榜按各自 CLI harness；Kimi 大表对比列"from frontierswe.com"但用官方脚本从原始分重算支配率
- 是否官方自测: K3 与 Sol 两行：是（Moonshot 跑）；其余引自官方榜后重算
- 可疑评测条件差异: 重算口径与官方展示口径不一致（所有共有模型大表值均低于官方榜 3–6 分）；可能原因：支配率重算的归一化/任务集版本差异、官方榜可能含部分分处理差异。双方数字都应记录。
- 能支持什么: ① K3 的 81.2 是"厂商自测+自算"的外部 benchmark 应用，非榜单方发布；② 即便按 Kimi 口径，K3（81.2）仍低于 Fable 5（86.6），高于 Opus 4.8；③ K2.6 官方值 25% 可作演进基线。
- 不能证明什么: 不能证明 K3 在 FrontierSWE 官方口径下的确切位置。
- 可信度: 高（对官方榜状态）；中（对冲突归因）
- 限制说明: 官方榜页面未标注最近更新时间；无法排除 K3 提交在途。

### CODE-07
- 能力类别: 长程编程
- 具体主张: 核验点①——**最大冲突点**：SWE-Marathon 官方榜单（swe-marathon.org，Abundant AI）截至 2026-07-17 未列出 K3，且官方榜上同一批模型的分数与 Kimi 大表严重不符。官方榜（二元奖励：全部验证器通过才记 1.0）：Grok 4.5 29.0%（Grok Build）、Opus 4.8 26.0%（Claude Code）、Fable 5 24.0%（Claude Code）、GLM-5.2 13.0%（Claude Code）、GPT-5.5 12.0%（Codex CLI）、Kimi K2.6 0.0%（Kimi Code CLI 与 Terminus 2 均 0）。Kimi 大表：K3 42.0、Opus 4.8 40.0、Sol 39.0、Fable 35.0、GPT-5.5 14.0、GLM-5.2 13.0。
- 证据等级: B
- 来源名称: SWE-Marathon 官方 Leaderboard（swe-marathon.org）+ arXiv 2606.07682
- 发布机构或作者: Abundant AI（Rishi Desai 等 24 人，含 Harvard/Stanford/UCSB 等）
- 原始页面地址: https://www.swe-marathon.org/ ；https://arxiv.org/html/2606.07682v1
- 发布日期: 2026-06-05（论文）；榜单持续更新（Grok 4.5、GLM-5.2 标注 NEW）
- 获取日期: 2026-07-17
- 涉及模型版本: 官方榜 16 行（模型×harness 组合）
- Benchmark 或真实任务名称: SWE-Marathon（20 个多小时级任务：库复刻、全栈产品克隆、ML 工程、算法优化；多通道验证器 + CUA 裁判 + 反作弊管道；平均单次 rollout 27.2M–31M token）
- K3 的结果: 未上榜；Kimi 自报 42.0（Claude Code harness）
- 对比模型及结果: 冲突明细——Opus 4.8：官方 26.0% vs 大表 40.0（差 14 分）；Fable 5：官方 24.0% vs 大表 35.0（差 11 分）；GPT-5.5：官方 12.0% vs 大表 14.0；GLM-5.2：官方 13.0% vs 大表 13.0（一致）；GPT-5.6 Sol：官方榜无此行 vs 大表 39.0（Moonshot 用 Codex 自测）
- 测试条件: 官方榜为二元 pass@1；官方另报告"未校准部分分"且说明部分分通常高得多。Kimi footnote 4：K3/Opus/Fable 用 Claude Code、Sol 用 Codex；未说明二元还是部分分口径、未说明 trial 数。
- 是否官方自测: K3、Sol、以及大表中的 Opus/Fable 值：是（Moonshot 跑）
- 可疑评测条件差异: 最可能解释：Kimi 大表用了部分分/不同计分口径或自行跑了更多 trial；也不排除任务版本差异（官方标注 Fable 5 因拒绝/封禁有 5 个任务记 0）。在澄清前，"K3 SWE Marathon 42.0 排名第一"（ifanr、163 等媒体口径）不成立——按官方榜口径第一名是 Grok 4.5 的 29.0%。
- 能支持什么: ① SWE-Marathon 是仅 20 任务的小样本超长年 benchmark，几个任务即大幅移动百分比；② K3 的 42.0 与官方榜完全不可直接比较；③ K2.6 官方值 0.0% 提供演进参照。
- 不能证明什么: 不能证明 K3 在该 benchmark 上领先任何模型；也不能证明 42.0 造假——口径未披露。
- 可信度: 高（对冲突存在本身）
- 限制说明: 已向双方口径差异如实记录；待 Moonshot 技术报告或 SWE-Marathon 官方收录 K3 后仲裁。

### CODE-08
- 能力类别: 长程编程
- 具体主张: PostTrainBench（单张 H100、10 小时内改进小模型的 ML 工程 benchmark）：K3 = 36.6，低于 Fable 5 的 41.4，高于 Sol 34.6、Opus 34.1、GPT-5.5 28.4、GLM-5.2 34.3。官方 footnote 6 披露：GLM-5.2/GPT-5.5/Opus 4.8 三行直接采用官方结果，而 K3/Fable 5/Sol 三行由 Moonshot 用官方 Harbor 实现自测（max 思考强度、3 次平均；K3 与 Fable 用 Claude Code harness，Sol 用 Codex）；且 **Fable 5 在 Claude Code harness 下因用量政策被拒的请求会自动 fallback 到 Opus 4.8**。
- 证据等级: A
- 来源名称: Kimi K3 官方博客 footnote 6
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: K3 (max)、Fable 5 (max, with fallback→Opus 4.8)、Sol (max/Codex)
- Benchmark 或真实任务名称: PostTrainBench
- K3 的结果: 36.6
- 对比模型及结果: Fable 5 41.4（含 fallback）、Sol 34.6、Opus 4.8 34.1、GPT-5.5 28.4、GLM-5.2 34.3
- 测试条件: 官方 Harbor 实现；max 思考强度；3 次平均；混合 harness + 混合来源（官方结果 vs 自测）
- 是否官方自测: 部分是（K3/Fable/Sol 三行）
- 可疑评测条件差异: ① fallback 机制意味着"Fable 5 41.4"实际是 Fable 5 + Opus 4.8 混合体的成绩；② 一半行来自官方、一半自测，跑道相同但 runner 不同；③ 3 次平均的方差未披露。
- 能支持什么: K3 在受限算力 ML 工程任务上处于第二梯队头部（落后 Fable 系约 5 分）；官方对 fallback 的披露本身是评测透明度正面案例。
- 不能证明什么: 不能证明纯 Fable 5（无 fallback）与 K3 的准确差距。
- 可信度: 高（作为官方披露）
- 限制说明: PostTrainBench 官方页面本次未打开核验其原始三行数值。

### CODE-09
- 能力类别: 长程编程
- 具体主张: Kimi Code Bench 2.0（内部 benchmark）：K3 = 72.9，低于 Fable 5 76.9，高于 Opus 4.8 71.7、GPT-5.5 69.0、Sol 64.8、GLM-5.2 64.2。footnote 8：K3 同时用 KimiCode 与 Claude Code 两种 harness 测；全部 max 思考强度（GPT-5.5 用 xhigh）。数据集与验证器未公开，不可审计。
- 证据等级: A
- 来源名称: Kimi K3 官方博客（大表 + footnote 8）
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: K3 (max) 等 6 模型
- Benchmark 或真实任务名称: Kimi Code Bench 2.0（内部端到端编程任务）
- K3 的结果: 72.9
- 对比模型及结果: Fable 5 76.9、Opus 4.8 71.7、GPT-5.5 69.0、Sol 64.8、GLM-5.2 64.2
- 测试条件: 内部基准；K3 用 KimiCode + Claude Code 双 harness；对手 Claude Code 或 Codex
- 是否官方自测: 是（全部）
- 可疑评测条件差异: 内部集，任务分布自家掌握；K3 用双 harness 而对手单 harness，未说明取均值还是取优。
- 能支持什么: 在 Moonshot 自家分布的端到端任务上 K3 与 Opus 4.8 同档、仍逊 Fable 5；可作产品体验参照。
- 不能证明什么: 任何可外部审计的结论；媒体引用时必须标注"内部基准"。
- 可信度: 中
- 限制说明: K2.6 时代同样有内部 Kimi Code Bench（v1），版本间口径未必一致，跨代比较需谨慎。

### CODE-10
- 能力类别: 长程编程
- 具体主张: 官方长程编程案例（非榜单）：GPU kernel 优化擂台——同一沙箱、最长 24 小时。AttnRes kernel：K3 用 15 小时把前向+反向从 283.6ms 优化到 114.4ms，与 Fable 5 相当且每轮迭代更快；DSA kernel：K3 端到端提速 55.1%，次于 Fable 5 的 57.3%；MLA-512（无基线从零写）：K3 达 517.8 TFLOPS（超 H200 BF16 理论峰值一半），优于次优模型 492.7；KDA（非 NVIDIA GPGPU）：K3 提速 73.6%。另：K3 从零开发 MiniTriton 编译器（tile IR over MLIR + PTX codegen，roofline 上打平或超过 Triton，可跑 nanoGPT 端到端训练）；48 小时单次自主运行完成 Nangate 45nm 芯片设计（100MHz、模拟 8,700 tokens/s、1.46M 标准单元）。
- 证据等级: A
- 来源名称: Kimi K3 官方博客 Coding 案例章节
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: K3、Fable 5（官方注明"evaluated by a third party, and its results may include fallback behavior"）、Opus 4.8、Sol、GPT-5.5
- Benchmark 或真实任务名称: 自建 kernel 优化擂台（4 任务）+ MiniTriton + 芯片设计 PoC
- K3 的结果: 见上（4 项中 2 项第一/并列、1 项第二、1 项无对照）
- 对比模型及结果: Fable 5 DSA -57.3%（第一）；次优模型 MLA-512 492.7 TFLOPS；官方称 K3 "substantially outperformed Opus 4.8, GPT 5.6 Sol, and GPT 5.5"
- 测试条件: 相同沙箱、最长 24h、保数值精度容差；官方承认部分轨迹含"可接受的精度捷径"
- 是否官方自测: 是
- 可疑评测条件差异: Fable 5 由第三方评估且可能含 fallback；任务为自家设计（围绕 KDA/AttnRes 等 K3 自家架构组件——K3 对这些 kernel 的语义可能更熟悉，存在选题偏置）；无轨迹公开链接。
- 能支持什么: K3 具备多小时级连续迭代优化的工程耐力与性能工程直觉；是"长程编程"叙事中最具体的官方案例。
- 不能证明什么: 可复现性为零（无私有轨迹/容器镜像公开）；选题围绕自家架构，外推到通用 kernel 工作需谨慎。
- 可信度: 中
- 限制说明: "K3 开发后期承担了团队大部分 kernel 优化工作"为不可验证叙述。

### CODE-11
- 能力类别: 长程编程
- 具体主张: 独立评测侧写：Artificial Analysis 将 K3 列 Intelligence Index v4.1 第 4 名（57.1，共 189 模型），领先 Opus 4.8（56）1 分；同时测得 K3 输出速度 62 tok/s（低于对比中位数约 72）、整套评测输出 1.3 亿 token（中位数约 6,300 万）、评测总成本 $2,690.80，评价为"慢且极冗长、定价偏高"。编程相关独立分项（经 benchlm 镜像转引 AA 源，2026-07-15/16 核实）：AA Coding Index 76.2、AA-SciCode 58.7、AA Terminal-Bench 2.1 85.0、AA-LCR 74.7、CritPt 23.4。
- 证据等级: B
- 来源名称: Artificial Analysis（经 NxCode 评测指南与 benchlm 镜像页转引）
- 发布机构或作者: Artificial Analysis（独立）；转引方 NxCode、benchlm.ai
- 原始页面地址: https://artificialanalysis.ai/models/kimi-k3 ；转引：https://www.nxcode.io/resources/news/kimi-k3-benchmarks-coding-agent-evaluation-guide-2026 ；https://benchlm.ai/compare/glm-5-2-vs-kimi-3
- 发布日期: 2026-07-15 ~ 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（API 版）
- Benchmark 或真实任务名称: AA Intelligence Index v4.1（含 Terminal-Bench v2.1、SciCode 等 9 项）
- K3 的结果: Index 57.1（#4/189）；Coding Index 76.2；SciCode 58.7；TB2.1 85.0；62 tok/s；$2,690.80 评测成本
- 对比模型及结果: Opus 4.8 Index 56；GLM-5.2：Coding Index 68.8、SciCode 50.5、TB2.1 77.9；Qwen3.7 Max：Coding 66.0、TB2.1 74.5；GPT-5.6 Terra：Coding 76.7、TB2.1 88.0
- 测试条件: AA 自有 harness（TB2.1 用 Terminus 2）；独立于厂商
- 是否官方自测: 否
- 可疑评测条件差异: AA 的 85.0 与 Kimi 自报 88.3 差 3.3 分，直接体现 harness 差异（Terminus 2 vs KimiCode）；AA 因权重未发布暂将 K3 归类为 proprietary。
- 能支持什么: ① K3 编程能力处于 frontier 档有独立佐证（不是纯厂商叙事）；② 独立口径下 K3 未达到"碾压"水平：TB2.1 85.0 低于 Sol 系 88.0–89.5；③ 高 token 消耗与高成本是真实运营约束。
- 不能证明什么: AA 各分项的具体测试轨迹本次未能直接读取（页面 JS 渲染），85.0 等值来自镜像转引。
- 可信度: 中
- 限制说明: 建议后续直接在 AA 页面人工核对 K3 行；镜像站 benchlm 本身为聚合器，非一手。

### CODE-12
- 能力类别: 长程编程
- 具体主张: 媒体方法论批评（核验点③）：NxCode 评测指南系统指出 Kimi 大表的不可比之处——① 混合 harness：K3 始终 KimiCode，对比模型混用 Claude Code/Codex/Terminus/官方自报，"回答的是'各家最强可用编程组合的成绩'，不是'其余条件恒定时哪个模型最好'"；② 全部 max 思考强度，无低档对照；③ K3 对 preserved thinking history 敏感，harness 是产品的一部分，跨 harness 比较天然失真；④ ProgramBench 77.8 是 Raw Pass Rate 非 Fully Resolved；⑤ SWE Marathon 仅 20 任务、K3 为厂商自测、几个任务即大幅移动分数；⑥ DeepSWE 67.3（mini-SWE-agent 同框架）是目前"证据价值最高"的一条，但公开榜单当时尚未收录。
- 证据等级: C
- 来源名称: "Kimi K3 Benchmarks Explained: A Coding-Agent Evaluation Guide"
- 发布机构或作者: NxCode Team（AI 编程工具厂商，有自身商业立场）
- 原始页面地址: https://www.nxcode.io/resources/news/kimi-k3-benchmarks-coding-agent-evaluation-guide-2026
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: K3 及大表全部对比模型
- Benchmark 或真实任务名称: 覆盖全部 8 项编程 benchmark 的方法论审查
- K3 的结果: 引用官方值并逐项标注解读风险
- 对比模型及结果: 同官方大表
- 测试条件: 不适用（评论性文章）
- 是否官方自测: 否
- 可疑评测条件差异: 即本文主题；另指出 AA 榜单更新滞后可能造成"84.6 为最高公开分"的暂时口径（我今日抓取 AA 页显示领先值已为 89.5，说明该文写作时依据的是更早快照——评测时间差异的实例）。
- 能支持什么: 为大表每一行提供"测量什么/口径风险"的对照表；佐证本报告 CODE-02/04/05/06/07 的榜单核验结论。
- 不能证明什么: 文章自身不产出新的实测数据。
- 可信度: 中
- 限制说明: NxCode 销售 AI 编程平台，其"受控 bake-off"建议与其产品利益一致；方法论批评本身成立。

### CODE-13
- 能力类别: 演进史
- 具体主张: 代际对照与"消失的 SWE-bench"：① K2.6 官方博客（2026-04-20）主打编程指标为 Terminal-Bench 2.0 66.7（Terminus-2）、SWE-Bench Pro 58.6、SWE-Bench Verified 80.2、SWE-Bench Multilingual 76.7、SciCode 52.2、LiveCodeBench v6 89.6（SWE 系列用自家改良 SWE-agent 框架、10 次平均）；而 K3 大表完全不包含 SWE-bench Verified/Pro、LiveCodeBench、SciCode 任何一行——Kimi 在 K3 代整体换用了 DeepSWE/ProgramBench/FrontierSWE/SWE Marathon 等新一套更难、更新的 benchmark。② 同一榜单上的 Kimi 代际轨迹：DeepSWE 官方榜 K2.6 = 24%（5 月快照）→ K2.7 Code = 31%±1%（7-16 榜单）→ K3 声称 67.3；FrontierSWE 官方榜 K2.6 = 25% → K3 声称 81.2；SWE-Marathon 官方榜 K2.6 = 0.0% → K3 声称 42.0。
- 证据等级: A（K2.6 官方博客）/ B（各官方榜单的 K2.x 行）
- 来源名称: Kimi K2.6 技术博客 + DeepSWE/FrontierSWE/SWE-Marathon 官方榜单
- 发布机构或作者: Moonshot AI；Datacurve；Proximal；Abundant AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k2-6 ；https://deepswe.datacurve.ai/ ；https://www.frontierswe.com/ ；https://www.swe-marathon.org/
- 发布日期: 2026-04-20（K2.6 博客）；榜单 2026-07
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K2.6、Kimi K2.7 Code、Kimi K3
- Benchmark 或真实任务名称: 见上
- K3 的结果: 见 CODE-01/02/06/07
- 对比模型及结果: K2.6：TB2.0 66.7、SWE-Pro 58.6、Verified 80.2、SciCode 52.2、LCB 89.6；DeepSWE 24%→(K2.7 Code) 31%；FrontierSWE 25%；SWE-Marathon 0.0%
- 测试条件: K2.6 时代：SWE 系列用 in-house SWE-agent 适配框架、avg@10、TB 用 Terminus-2 preserve thinking
- 是否官方自测: K2.6 数字是；榜单 K2.x 行否
- 可疑评测条件差异: 代际提升幅度（DeepSWE 31→67.3、SWE-Marathon 0→42）远超常规半代升级，且伴随整套 benchmark 换血；两种解释并存：架构/训练真实跃迁 vs 选取更有利的新评测面。证据不足以下结论。
- 能支持什么: ① K3 编程叙事建立在全新 benchmark 组合上，与 K2.x 数字多数不可直接比；② 官方榜上的 K2.6/K2.7 Code 位置为 K3 声明提供可信基线锚点。
- 不能证明什么: 不能证明 K3 相对 K2.7 Code 的真实提升幅度（跨 benchmark 套不可比）。
- 可信度: 高
- 限制说明: K2.7 Code 无官方博客细节，仅见于 DeepSWE 榜单行。

### CODE-14
- 能力类别: 局限与失败
- 具体主张: 官方自述局限（直接引用）：① "Sensitivity to thinking history"——K3 以 preserved thinking history 模式训练，若 harness 未按要求回传全部历史思考内容、或会话中途从别的模型切到 K3，生成质量可能高度不稳定；官方建议使用经过兼容性验证的 harness（如 Kimi Code）且不要中途切换。② "Excessive proactiveness"——K3 训练侧重长程高难任务，遇到小问题或意图模糊时可能替用户做意外决定，需在 system prompt 或 AGENTS.md 中显式约束。③ 官方承认"K3 nonetheless exhibits a noticeable gap in user experience compared with Claude Fable 5 and GPT 5.6 Sol"。④ 发布初期仅 max 思考强度可用（low/high 档后续更新）。
- 证据等级: A
- 来源名称: Kimi K3 官方博客 Limitations 章节 + Availability 章节
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 不适用（部署与行为约束）
- K3 的结果: 不适用
- 对比模型及结果: 不适用
- 测试条件: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: 局限①直接解释了为什么官方坚持用 KimiCode 跑分——也意味着第三方用 mini-SWE-agent 等通用 harness 复现时成绩可能系统性偏低（对 K3 不利），或需要专门适配。
- 能支持什么: ① 官方 benchmark 数字高度绑定特定 harness 配置，外推需谨慎；② K3 的自主性风险（过度主动）是编程 Agent 落地时的真实治理问题；③ 官方未声称全面超越 Fable 5/Sol，大表解读应保留这一官方自我定位。
- 不能证明什么: 不量化局限的实际发生频率。
- 可信度: 高
- 限制说明: 局限为定性描述；无独立研究量化 thinking-history 丢失对分数的影响幅度。

### CODE-15
- 能力类别: 产品能力
- 具体主张: 第三方首日上手（C 级）：AIReiter 编辑在 Kimi Code 桌面客户端实测 K3 Max（2026-07-17 更新）：① 当前只开放 max 思考强度，每次响应思考时间很长；② 真实编程任务体感"约 Claude Opus 4.8 档"；③ 长任务耐力好——让其为网络工具构建原生 Mac 界面，任务稳定运行超 1 小时；④ 配额为时间制，4 小时重度使用约耗 15%；⑤ App 内 1M 上下文按会员等级开放（Moderato 256K / Allegretto 起 1M），API 统一 1M；⑥ 产品变体为 K3 Max 与 K3 Swarm Max（Agent Swarm 大批量并行）。
- 证据等级: C
- 来源名称: "Kimi K3: The 1M-Context Agent Flagship, Hands-On"
- 发布机构或作者: AIReiter（API 聚合平台，有带货利益）
- 原始页面地址: https://aireiter.com/blog/kimi-k3
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 Max（Kimi Code 桌面客户端）
- Benchmark 或真实任务名称: 真实任务：macOS 原生 UI 构建（>1 小时长程任务）
- K3 的结果: 定性：任务持续运行超 1 小时不中断；体感 Opus 4.8 档
- 对比模型及结果: 无定量对照
- 测试条件: Kimi Code 桌面端、max 思考强度、未披露具体 prompt 与验收标准
- 是否官方自测: 否
- 可疑评测条件差异: 无对照模型、无完成度验收记录（"任务预计运行超一小时"未报告最终成败）。
- 能支持什么: 佐证官方"长程会话耐力 + 仅 max 档 + 时间制配额"的产品形态；C 级旁证。
- 不能证明什么: 任何定量能力结论；不得作为主要结论依据。
- 可信度: 低
- 限制说明: 平台同时销售 API 聚合服务；上手内容无完整操作记录。

### CODE-16
- 能力类别: 局限与失败
- 具体主张: 中文媒体对官方数字的无差别放大：ifanr（爱范儿）与网易科技早报直接转述"Kimi K3 在 Terminal Bench 2.1、Program Bench 和 SWE Marathon 中分别取得 88.3、77.8 和 42.0 分，其中后两项排名第一"，未注明：① 全部为厂商自测；② SWE Marathon 官方榜当前第一为 Grok 4.5（29.0%）且口径不同（见 CODE-07）；③ ProgramBench 77.8 为 Raw Pass Rate 口径（见 CODE-05）。同时报道确认官方 API 定价：输入 ¥20/M（未命中缓存）、缓存命中 ¥2/M、输出 ¥100/M。
- 证据等级: C
- 来源名称: 爱范儿早报 / 网易科技早报（ifanr / 163.com）
- 发布机构或作者: 爱范儿；网易（转载同稿）
- 原始页面地址: https://www.ifanr.com/1672229 ；https://www.163.com/dy/article/L21BVJTJ05118O8G.html
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: DeepSWE / FrontierSWE / Kimi Code Bench 2.0 / Terminal Bench 2.1 / Program Bench / SWE Marathon（均为转述）
- K3 的结果: 转述官方值；明确写"DeepSWE 67.5 排名第三"
- 对比模型及结果: 未给对比明细
- 测试条件: 未说明
- 是否官方自测: 转述官方自测
- 可疑评测条件差异: 媒体未做任何口径核查；"排名第一"表述与官方榜单现状冲突（见 CODE-07）。
- 能支持什么: ① 官方定价（人民币口径）的二次确认；② 记录传播层与证据层的偏差——尽调报告中引用中文媒体报道时需回溯一手。
- 不能证明什么: 任何独立验证。
- 可信度: 中（对"官方发布了这些数字"这一事实）；低（对排名表述）
- 限制说明: 属于发布首日通稿类报道。
