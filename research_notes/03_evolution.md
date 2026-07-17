# 03_evolution.md — Kimi 模型演进史证据文件（EVO 前缀）

## 研究范围说明

本文件梳理 Kimi 模型从 K2（2025-07）到 K3（2026-07）的演进时间线，供「Kimi K3 能力证据地图」网页时间线模块使用。每个节点只记录**真正新增或显著加强的能力**，并严格区分：K2.5 首发的原生多模态/Agent Swarm、K2.6 首发的长程代码执行、K2.7 Code 的代码专项化，均**不是** K3 首创。重点核验了 kimi.com/blog/kimi-k2-6 页面中出现的 K3 对比表（HLE 58.7 等）是否为发布后补（结论：几乎可以确定是 2026-07-16 K3 发布后回填，详见 EVO-08）。

所有证据获取日期：2026-07-17。所有数字均来自本人用 kimi_fetch_v2 实际抓取到的页面原文；搜索摘要中可见但正文未能打开核实的内容，已标注。

## 实际使用过的搜索关键词清单

1. `Kimi K2 发布 2025年7月 1T 参数 MoE 开源 Moonshot`
2. `Kimi K2.5 发布 多模态 视觉 Moonshot 官方博客`
3. `Kimi K2.7 Code 发布 定价 代码模型 Moonshot`
4. `Kimi K3 发布 kimi.com blog 技术博客 2.8T MoE Kimi Delta Attention`
5. `"Kimi K2 Thinking" 发布 开源 2025年11月 INT4 256K 官方博客`
6. `"K3 Max" "K3 Swarm Max" Kimi 变体 官方`

## 实际打开过的 URL 清单

| URL | 结果 |
|---|---|
| https://www.kimi.com/blog/kimi-k2-6 | ✅ 成功，全文（含可疑 K3 对比表） |
| https://www.kimi.com/blog/kimi-k2-5 | ✅ 成功，全文 |
| https://www.kimi.com/resources/kimi-k2-7-code | ✅ 成功，全文（含 benchmark、架构、定价） |
| https://www.kimi.com/blog/kimi-k3 | ✅ 成功，全文（含完整 benchmark 表、脚注、Limitations） |
| https://github.com/MoonshotAI/Kimi-K2 | ✅ 成功，README 全文（含 K2 评测表、许可证） |
| https://platform.kimi.com/blog/tags/announcement | ✅ 成功（官方公告索引，确认各公告日期） |
| https://www.kimi.com/blog/kimi-k2 | ⚠️ 打开但仅返回页脚导航，无正文（该 slug 无有效内容） |
| https://huggingface.co/moonshotai/Kimi-K2-Instruct | ❌ 网络错误，未能打开 |

---

### EVO-01
- 能力类别: 演进史
- 具体主张: Kimi K2 于 2025-07-11 发布并开源：1T 总参数 / 32B 激活 MoE（384 专家选 8、1 共享专家、61 层、MLA）、128K 上下文、Modified MIT 许可证，定位 agentic（"Agentic Intelligence: Specifically designed for tool use, reasoning, and autonomous problem-solving"），分 Kimi-K2-Base 与 Kimi-K2-Instruct 两个版本。
- 证据等级: A
- 来源名称: MoonshotAI/Kimi-K2 GitHub 仓库 README（官方）
- 发布机构或作者: Moonshot AI（月之暗面）
- 原始页面地址: https://github.com/MoonshotAI/Kimi-K2
- 发布日期: 仓库随 K2 发布建立（2025-07；README 未写日期，发布日期 2025-07-11 由 China Daily、知乎 AI 早报等多个 A 级来源交叉确认）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi-K2-Base / Kimi-K2-Instruct
- Benchmark 或真实任务名称: SWE-bench Verified (Agentic)、LiveCodeBench v6、Tau2、AceBench 等
- K3 的结果: 不适用（本条目为 K2 节点）。K2-Instruct 官方成绩：SWE-bench Verified (Agentic) 单次 65.8%、多次 71.6%；LiveCodeBench v6 Pass@1 53.7%；Tau2 retail 70.6 / airline 56.5 / telecom 65.8；AceBench 76.5；MATH-500 97.4
- 对比模型及结果: 官方同表对比 DeepSeek-V3-0324（SWE-bench Agentic 单次 38.8）、Qwen3-235B-A22B（34.4）、Claude Sonnet 4（72.7*）、Claude Opus 4（72.5*）、GPT-4.1（54.6）；K2 为开源模型 SOTA，但仍低于 Claude 4 系列
- 测试条件（Harness / 思考强度 / 上下文管理等）: 除 SWE-bench Verified (Agentless) 用 16k 输出外，其余均 8k 输出 token；带 * 数字直接引自各模型自家 tech report/blog（条件不可比）；推荐 temperature=0.6
- 是否官方自测: 是
- 可疑评测条件差异: 对比 Claude 的数字带 * 号（引自对方自报），非统一条件复测
- 能支持什么: K2 的发布时间、架构参数、开源协议、agentic 定位、当时官方基准成绩
- 不能证明什么: 不能证明 K2 发布时具备视觉或长思考能力（见 EVO-02，恰恰没有）
- 可信度: 高
- 限制说明: 发布日期本身不在 README 页面内，依赖 China Daily（https://cn.chinadaily.com.cn/a/202507/19/WS687b5661a310028a84abeae7.html）与知乎 AI 早报（https://zhuanlan.zhihu.com/p/1927265656660796188）佐证；HuggingFace 模型卡本次未能打开（网络错误）


### EVO-02
- 能力类别: 演进史
- 具体主张: K2 发布时是**非思考、纯文本**模型：官方 README 称 Kimi-K2-Instruct "is a reflex-grade model without long thinking"；官方发布通稿明确表示"未来计划为 Kimi K2 加入思考和视觉理解能力"——即视觉/多模态在 2025-07 的 K2 上不存在。
- 证据等级: A（README 原文）/ B（通稿转载）
- 来源名称: MoonshotAI/Kimi-K2 GitHub README；知乎专栏《AI 早报 2025-07-12》转官方发布内容
- 发布机构或作者: Moonshot AI；知乎（转载官方信息）
- 原始页面地址: https://github.com/MoonshotAI/Kimi-K2 ; https://zhuanlan.zhihu.com/p/1927265656660796188
- 发布日期: 2025-07-11 / 2025-07-12
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi-K2-Instruct
- Benchmark 或真实任务名称: 不适用（能力有无的认定）
- K3 的结果: 不适用
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是（官方对自家模型能力的陈述）
- 可疑评测条件差异: 无
- 能支持什么: 多模态与长思考**不是** K2 的能力；它们是后续版本（K2 Thinking、K2.5）才加入的——时间线模块不得把"视觉理解"标到 K2 节点
- 不能证明什么: 不能证明 K2 系列后续永远无视觉（事实上 K2.5 加入了）
- 可信度: 高
- 限制说明: "未来加入思考和视觉"一句来自知乎转载的官方发布内容，本人未能在 kimi.com 原始公告页打开（https://www.kimi.com/blog/kimi-k2 仅返回页脚），该句按 B 级处理


### EVO-03
- 能力类别: 演进史
- 具体主张: 2025-09-05 Kimi K2-0905 版更新：进一步增强代码能力，并将上下文窗口从 128K 升级到 256K（K2 系列的第一次重要中期更新）。
- 证据等级: A（官方公告索引确认日期与标题）+ B（官方通稿转载确认细节）
- 来源名称: Kimi 开放平台官方博客 announcement 索引；腾讯新闻转载月之暗面官方通稿（码荟）
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://platform.kimi.com/blog/tags/announcement ; https://news.qq.com/rain/a/20251111A01FBF00
- 发布日期: 2025-09-05（通稿转载页发布于 2025-11-11，内含官方时间线回顾）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi-K2-Instruct-0905
- Benchmark 或真实任务名称: 未在抓取页面给出具体分数
- K3 的结果: 不适用
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 上下文 128K→256K
- 是否官方自测: 是
- 可疑评测条件差异: 无
- 能支持什么: K2 生命周期内存在 0905 中期更新；256K 上下文在 2025-09 已实现（早于 K2.5/K3）
- 不能证明什么: 0905 版具体基准提升幅度（官方索引页与转载通稿均未给数字）
- 可信度: 高
- 限制说明: 官方索引仅给出公告标题《Kimi K2 模型更新，带来更强的代码能力、更快的 API》（2025-09-05），细节数字依赖通稿转载


### EVO-04
- 能力类别: 演进史
- 具体主张: 2025-11-06 发布并开源 Kimi K2 Thinking：K2 系列首次获得长思考能力；官方称可连续执行 200–300 次工具调用；采用 INT4 量化感知训练（QAT）；256K 上下文；HLE（text-only，允许工具）44.9% 超过 GPT-5 的 41.7%。
- 证据等级: A（官方公告索引确认日期与标题；腾讯新闻转载官方通稿给出 200–300 次工具调用与 44.9%）/ B（36氪报道 GPT-5 对比值）
- 来源名称: Kimi 开放平台官方博客 announcement 索引；腾讯新闻转载官方通稿；36氪《详解Kimi K2 Thinking》
- 发布机构或作者: Moonshot AI；36氪（授权转载量子位）
- 原始页面地址: https://platform.kimi.com/blog/tags/announcement ; https://news.qq.com/rain/a/20251111A01FBF00 ; https://m.36kr.com/p/3543851834322816
- 发布日期: 2025-11-06（官方公告）/ 2025-11-08（36氪）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K2 Thinking
- Benchmark 或真实任务名称: Humanity's Last Exam（text-only，w/ tools）、BrowseComp、SEAL-0
- K3 的结果: 不适用（本条目为 K2 Thinking 节点）。K2 Thinking：HLE w/ tools 44.9%
- 对比模型及结果: GPT-5 HLE w/ tools 41.7%（36氪引述）；官方通稿称刷新 SOTA、超越 GPT-5 与 Claude Sonnet 4.5 (Thinking)
- 测试条件（Harness / 思考强度 / 上下文管理等）: 允许使用工具（搜索、Python、网页浏览）；INT4 精度下报告成绩；256K 上下文
- 是否官方自测: 是
- 可疑评测条件差异: 官方通稿自述"为确保快速轻量化体验，kimi.com/App 聊天模式仅部署部分工具并减少工具调用步数，聊天功能可能无法完全匹配基准测试分数"——官方自己承认产品默认配置与评测条件有差距
- 能支持什么: 长思考/推理能力是 K2 Thinking（2025-11）新增的，不是 K3 首创；"模型即 Agent"、多步工具调用在 2025-11 已是 Kimi 主线
- 不能证明什么: 44.9% 与 GPT-5 41.7% 是否完全同条件（GPT-5 数字为转引）
- 可信度: 高（存在事实）/ 中（具体对比数字）
- 限制说明: 本人未打开 K2 Thinking 原始技术博客（moonshotai.github.io/Kimi-K2/thinking.html，仅在 36氪文中见到链接），数字以官方通稿转载+36氪为准


### EVO-05
- 能力类别: 演进史
- 具体主张: Kimi K2.5 于 2026-01-27 发布并开源，是 Kimi 系列**首个原生多模态模型**：在 K2 基础上用约 15T 混合视觉+文本 token 继续预训练，支持图像与视频输入、视觉编程（image/video-to-code、视觉 debug）；同时首发自导向 Agent Swarm——最多 100 个子代理、最多 1,500 次工具调用、执行时间最多缩短 4.5 倍（PARL 训练）。即：多模态与 Agent Swarm 均为 K2.5 已有能力，非 K3 首创。
- 证据等级: A
- 来源名称: Kimi K2.5 Tech Blog（官方）；Kimi 官网模型页（确认发布日期）
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k2-5 ; https://www.kimi.com/zh-cn/ai-models/kimi-k2-5
- 发布日期: 2026-01-27（官网模型页明确写明）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K2.5（Instant / Thinking / Agent / Agent Swarm(Beta) 四模式）
- Benchmark 或真实任务名称: HLE-Full、BrowseComp、DeepSearchQA、SWE-Bench Verified、SWE-Bench Multilingual、MMMU Pro、MathVision、OmniDocBench 1.5、VideoMMMU、LongVideoBench（官方博客列出榜单图，抓取文本未含具体数值）
- K3 的结果: 不适用（本条目为 K2.5 节点）
- 对比模型及结果: 官方博客称"across three agentic benchmarks—HLE, BrowseComp, and SWE-Verified—Kimi K2.5 delivers strong performance at a fraction of the cost"；财新报道（A 级媒体，https://www.caixin.com/2026-01-28/102408817.html）：官方榜单显示 agent 任务得分超过 OpenAI/Anthropic/Google 最新模型，代码接近 GPT-5.2、略逊 Claude Opus 4.5，图像视频接近 Gemini 3 Pro
- 测试条件（Harness / 思考强度 / 上下文管理等）: Agent Swarm 当时为 Beta；具体数值在博客图片中，文本抓取未获得
- 是否官方自测: 是
- 可疑评测条件差异: 博客数值以图片呈现，无法文本化核验；财新数字为官方榜单转述
- 能支持什么: ①多模态/视觉能力首发于 K2.5（2026-01），K3 的"原生视觉"是继承+加强；②Agent Swarm 首发于 K2.5（100 子代理）；③视频理解首发于 K2.5
- 不能证明什么: K2.5 各 benchmark 的具体分数（图片未文本化）；财新所述"超过 OpenAI/Anthropic 最新模型"为官方榜单口径，非独立复测
- 可信度: 高
- 限制说明: 具体分数需查看官方博客图片；K2.5 博客未在抓取文本中显示发布日期，日期以官网模型页与财新报道交叉确认


### EVO-06
- 能力类别: 演进史
- 具体主张: 【冲突记录】第三方模型信息站 therouter.ai 称"2025-09-22 月之暗面发布 K2.5，支持多模态输入和 256K 上下文……新增 MoonViT 视觉编码器"，与官方口径（K2.5 发布于 2026-01-27）直接冲突。
- 证据等级: D
- 来源名称: TheRouter.ai 模型页《Kimi K2 定价、上下文与能力》"动态与变更"栏目
- 发布机构或作者: TheRouter.ai（第三方聚合站）
- 原始页面地址: https://therouter.ai/zh/models/moonshot--kimi-k2/
- 发布日期: 页面标注条目日期 2025-09-22（页面本身抓取于 2026-07-17）
- 获取日期: 2026-07-17
- 涉及模型版本: 其所谓"K2.5"（疑似与 K2-0905 / 内部版本混淆）
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 不适用
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 否
- 可疑评测条件差异: 可能原因：①把 2025-09-05 的 K2-0905 更新误记为"K2.5"；②引用了 2025 年 9 月某个内部/测试版本的泄露信息；③聚合站数据录入错误
- 能支持什么: 网络上存在与官方冲突的 K2.5 发布日期说法，做时间线时应以官方 2026-01-27 为准
- 不能证明什么: 不能证明 2025-09 存在一个公开的"K2.5"
- 可信度: 低
- 限制说明: 单一第三方来源，无第二来源佐证；与官方博客、官网模型页、财新报道三方矛盾，判定为错误或误导性信息，仅作冲突记录


### EVO-07
- 能力类别: 演进史
- 具体主张: Kimi K2.6 于 2026-04-20 发布并开源（Modified MIT），官方定位 "state-of-the-art coding, long-horizon execution, and agent swarm capabilities"：长程代码能力显著加强（官方案例：12 小时/4,000+ 次工具调用在 Mac 上部署并用 Zig 优化 Qwen3.5-0.8B 推理，吞吐 ~15→~193 tokens/s；13 小时重构 exchange-core 撮合引擎，修改 4,000+ 行代码，中位吞吐 +185%）；第三方报道其 Agent Swarm 扩至最多 300 个并行子代理、每次运行跨 4,000 步。
- 证据等级: A（官方博客原文与案例）/ C（发布日期、300 子代理数字来自 remio.ai 报道；财新为 A 级媒体佐证发布时点与 Claw Bench +10%）
- 来源名称: Kimi K2.6 官方博客；remio.ai 报道；财新网报道
- 发布机构或作者: Moonshot AI；remio.ai；财新
- 原始页面地址: https://www.kimi.com/blog/kimi-k2-6 ; https://www.remio.ai/zh/post/kimi-k2-6-在-claude-opus-4-7-发布四天后问世。定价低-10×，且为开放权重。 ; https://www.caixin.com/2026-04-21/102436250.html
- 发布日期: 2026-04-20（remio；财新报道日期 2026-04-21）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K2.6
- Benchmark 或真实任务名称: SWE-Bench Pro、Terminal-Bench 2.0、SWE-Bench Verified、Kimi Code Bench（内部）、Kimi Claw Bench（内部）；真实任务：Qwen3.5-0.8B Zig 推理优化、exchange-core 重构
- K3 的结果: 不适用（本条目为 K2.6 节点）。K2.6 官方表内数值：SWE-Bench Pro 58.6、Terminal-Bench 2.0 66.7、HLE 54.0、GPQA Diamond 88.4、AIME 2026 93.3（注意：该表现存于被回填过的页面，见 EVO-08）；remio 引 SWE-Bench Verified 80.2
- 对比模型及结果: 同表 GPT-5.4（SWE-Bench Pro 57.7）、Claude Opus 4.6（53.4）、Gemini 3.1 Pro（54.2）；Claude Opus 4.7 SWE-Bench Verified 87.6（remio）；财新：内部 Claw Bench 上 K2.6 比 K2.5 综合性能 +10%
- 测试条件（Harness / 思考强度 / 上下文管理等）: 官方长程案例为 12–13 小时连续执行、1,000–4,000+ 次工具调用；remio 称 256K 上下文、Modified MIT、API $0.60/M input、$2.50/M output
- 是否官方自测: 是（官方博客与内部 benchmark）
- 可疑评测条件差异: 页面中的对比表已被回填 K3 列（见 EVO-08），K2.6 列数值与 4 月第三方报道一致（SWE-Bench Pro 58.6），但表格整体可信度受回填影响
- 能支持什么: 长程（long-horizon）代码执行与 Agent Swarm 的规模化（300 子代理）在 K2.6（2026-04）已实现，K3 是继承+加强；K2.6 发布时点与当时竞争格局
- 不能证明什么: 官方长程案例为精选 demo，不代表平均表现；300 子代理数字未在官方抓取文本中出现（仅 remio）
- 可信度: 高（发布事实与官方案例）/ 中（300 子代理、定价细节）
- 限制说明: 官方博客页面已含 K3 内容，无法通过该页面区分"4 月原文"与"7 月回填"的逐字边界（除 K3 列与 K3 段落外）；建议用 Wayback Machine 存档做最终核验（本次未做）


### EVO-08
- 能力类别: 演进史
- 具体主张: 【重点可疑发现】kimi.com/blog/kimi-k2-6 页面（K2.6 发布文，2026-04-20）当前包含一个以 "Kimi K3" 为首列的对比表（HLE 58.7、GPQA 91.2、AIME 2026 96.7、SWE-Bench Pro 63.4、Terminal-Bench 2.0 71.8），并紧跟一段文字："K3 shows measurable gains in instruction following, reasoning, and multi-step task stability, outperforming K2.6 in all enterprise-grade benchmarks." K3 直到 2026-07-16 才发布，因此该表与该段文字**在 2026-04 发布时不可能存在，必是 K3 发布后（2026-07-16/17）回填**。且该表 K3 的 HLE 58.7 与 K3 官方博客自家数字（HLE-Full 43.5 / HLE-Full w/ tools 56.0，见 EVO-10）对不上；表内还出现匿名化的 "Model A / Model B" 两列（49.8/48.3 等），在官方发布页中极不寻常。
- 证据等级: A（页面为官方一手页面；但"回填"是基于时间矛盾的推断）
- 来源名称: Kimi K2.6 官方博客（2026-07-17 抓取的当前版本）
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k2-6
- 发布日期: 原文 2026-04-20；K3 表回填时间不早于 2026-07-16（推断）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3、Kimi K2.6（表内还列 GPT-5.4、Claude Opus 4.6、Gemini 3.1 Pro、Model A、Model B）
- Benchmark 或真实任务名称: Humanity's Last Exam、GPQA Diamond、AIME 2026、SWE-Bench Pro、Terminal-Bench 2.0
- K3 的结果: 表内 K3 列：HLE 58.7、GPQA Diamond 91.2、AIME 2026 96.7、SWE-Bench Pro 63.4、Terminal-Bench 2.0 71.8
- 对比模型及结果: K2.6 列：54.0 / 88.4 / 93.3 / 58.6 / 66.7；GPT-5.4：52.1 / 89.6 / 95.0 / 57.7 / 65.4；Opus 4.6：53.0 / 88.8 / 92.8 / 53.4 / 65.4；Gemini 3.1 Pro：51.4 / 89.1 / 94.2 / 54.2 / 68.5
- 测试条件（Harness / 思考强度 / 上下文管理等）: 页面未就该表给出任何测试条件说明（无 harness、无思考强度标注）——这本身就比 K3 官方博客的详尽脚注简陋得多
- 是否官方自测: 是（官方页面），但条件未披露
- 可疑评测条件差异: ①K3 的 HLE 58.7 vs K3 官方博客 HLE-Full w/ tools 56.0 / HLE-Full 43.5——同为公司官方页面，数字口径不一致，疑似该表用的是另一种 HLE 子集/工具配置或评测版本；②GPQA 91.2 vs K3 博客 93.5 亦不一致；③对比模型停在 GPT-5.4/Opus 4.6 世代（4 月格局），而 K3 博客对比的是 GPT-5.6 Sol/Fable 5/Opus 4.8 世代——更像把 4 月旧表直接加了一列 K3；④"Model A/Model B"匿名列目的不明
- 能支持什么: 官方会在旧发布页回填新模型对比内容；引用 kimi.com 旧页面数字时必须核对页面当前版本与发布时间，且该页 K3 数字与 K3 官方博客不一致时应以 K3 博客为准
- 不能证明什么: 不能证明回填的具体日期与动机；不能证明表内任何数字是在统一条件下测得
- 可信度: 中（回填事实的推断为高可信；表内数字可信度低-中）
- 限制说明: 未使用 Wayback Machine 比对 4 月存档（本次未做），回填结论基于"K3 发布日期 2026-07-16"这一硬时间矛盾，逻辑上充分；建议后续补做存档核验


### EVO-09
- 能力类别: 演进史
- 具体主张: Kimi K2.7 Code 于 2026 年 6 月发布并开源（官方资源页；segmentfault 记录官方发布页日期 2026-06-15，官方定价页标注 2026-06-25，存在日期口径差异）：K2 系列首个**代码专项模型**，仅支持思考模式（不支持非思考）；相比 K2.6 思考 token 消耗平均减少约 30%；Kimi Code Bench v2 62.0 vs K2.6 50.9（+21.8%）；架构仍为 1T/32B MoE + MoonViT 400M 视觉编码器（多模态输入保留）；API 定价 $0.19（缓存命中）/ $0.95（未命中）/ $4.00（输出）每 M tokens，与任务简报中"0.95/4"一致。
- 证据等级: A
- 来源名称: Kimi 官方资源页《What is Kimi K2.7 Code?》；官方定价资源页
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/resources/kimi-k2-7-code ; https://www.kimi.com/zh-cn/resources/kimi-k2-7-code-pricing
- 发布日期: 2026-06-15（segmentfault 引官方发布页日期，https://segmentfault.com/a/1190000047863643）或 2026-06-25（官方定价页标注）——两说并存
- 获取日期: 2026-07-17
- 涉及模型版本: kimi-k2.7-code / kimi-k2.7-code-highspeed
- Benchmark 或真实任务名称: Kimi Code Bench v2（内部）、Program Bench、MLS Bench Lite、Kimi Claw 24/7 Bench（内部）、MCP Atlas、MCP Mark Verified
- K3 的结果: 不适用（本条目为 K2.7 Code 节点）。K2.7 Code：Code Bench v2 62.0、Program Bench 53.6、MLS Bench Lite 35.1、Claw 24/7 46.9、MCP Atlas 76.0、MCP Mark Verified 81.1
- 对比模型及结果: K2.6：50.9 / 48.3 / 26.7 / 42.9 / 69.4 / 72.8；GPT-5.5：69.0 / 69.1 / 35.5 / 52.8 / 79.4 / 92.9；Claude Opus 4.8：67.4 / 63.8 / 42.8 / 50.4 / 81.3 / 76.4。即 K2.7 Code 全面超 K2.6，但多数编程基准仍落后 GPT-5.5 与 Opus 4.8（MCP Mark Verified 上 81.1 > Opus 4.8 76.4 为例外）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 官方明示：K2.7 Code 与 K2.6 经 Kimi Code CLI、思考开启（temperature 1.0, top-p 0.95, 262,144-token 上下文）；GPT-5.5 用 Codex (xhigh)；Opus 4.8 用 Claude Code (xhigh)——harness 不一致
- 是否官方自测: 是
- 可疑评测条件差异: 各家 harness 不同（Kimi Code CLI vs Codex vs Claude Code）；Code Bench v2 与 Claw 24/7 为 Moonshot 内部基准
- 能支持什么: 代码专项化、thinking-only、"用更少思考 token 换更高成功率"是 K2.7 Code（2026-06）新增的能力定位，早于 K3；K2.7 的 0.95/4 定价远低于 K3 的 3/15，说明 K3 定价大幅上移是产品定位变化而非延续
- 不能证明什么: 内部基准（Code Bench v2、Claw 24/7）无法外部核验；发布具体日期（06-15 vs 06-25 两说）
- 可信度: 高
- 限制说明: 官方明示"通用工作推荐 K2.6"——K2.7 Code 是专项模型而非全面迭代；发布日期两个官方页面口径不一，时间线模块建议标"2026-06 中下旬"


### EVO-10
- 能力类别: 演进史
- 具体主张: Kimi K3 于 2026-07-16 发布：2.8T 总参数（官方称"全球首个开放 3T 级模型"）、Stable LatentMoE（896 专家激活 16）、Kimi Delta Attention + Attention Residuals 新架构、100 万 token 上下文、原生视觉、相比 K2 整体扩展效率约 2.5×；上线 Kimi.com / Kimi Work / Kimi Code / Kimi API；发布时默认且仅有 max 思考档（low/high 后续提供）；完整权重承诺 2026-07-27 前发布；API 定价 $0.30（缓存命中）/ $3.00（未命中）/ $15.00（输出）每 M tokens。
- 证据等级: A
- 来源名称: Kimi K3 Tech Blog《Kimi K3: Open Frontier Intelligence》（官方）
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max）
- Benchmark 或真实任务名称: 官方全表 35 项（节选）：DeepSWE、Terminal Bench 2.1、FrontierSWE、SWE Marathon、BrowseComp、HLE-Full (w/ tools)、MMMU-Pro、MathVision、GDPval-AA v2 等
- K3 的结果: DeepSWE 67.5、Terminal-Bench 2.1 88.3、FrontierSWE 81.2、SWE Marathon 42.0、BrowseComp 91.2、HLE-Full 43.5 / w/ tools 56.0、GPQA-Diamond 93.5、MMMU-Pro 81.6、MathVision 94.3、GDPval-AA v2 (Elo) 1668
- 对比模型及结果: Claude Fable 5 (max, w/ fallback)：DeepSWE 70.0、HLE-Full w/ tools 63.0、GDPval-AA 1760；GPT 5.6 Sol (max)：73.0 / 58.0 / 1748；Claude Opus 4.8 (max)：59.0 / 57.9* / 1600；GPT 5.5 (xhigh)：67.0 / 52.2* / 1494；GLM-5.2 (max)：46.2 / — / 1514。K3 在 FrontierSWE（81.2 第一）、SWE Marathon（42.0 第一）、BrowseComp（91.2 第一）等领先，在 DeepSWE、HLE、GDPval 上落后 Fable 5 与 GPT 5.6 Sol
- 测试条件（Harness / 思考强度 / 上下文管理等）: 官方脚注：K3 全部结果 reasoning effort=max、temperature=1.0、top-p=1.0；按基准分别使用 KimiCode / Claude Code / Codex 三种 harness；Fable 5 部分成绩含 Opus 4.8 fallback；BrowseComp 采用 300K 触发上下文压缩策略（1M 无压缩时 K3 为 90.4）；GPT 5.5 为 xhigh 档
- 是否官方自测: 是
- 可疑评测条件差异: ①harness 按模型混用且多为"取各模型最好 harness 的成绩"；②部分对比数字引自第三方（DeepSWE 官方榜、vals.ai、artificialanalysis、anthropic/openai 官网）而非统一复测；③Fable 5 带 fallback 机制，严格说不是纯 Fable 5
- 能支持什么: K3 的发布时间、架构、规格、定价、权重承诺、官方 benchmark 全貌与测试条件——时间线 K3 节点的主证据
- 不能证明什么: 任何独立第三方对 K3 的复测结论（本条目为官方自测）；权重尚未放出，"开放"目前只是承诺
- 可信度: 高（官方口径事实）/ 中（自测分数的横向可比性）
- 限制说明: 抓取正文中未出现"K3 Max / K3 Swarm Max"变体名称（见 EVO-12）；官方明确说技术报告随权重发布，架构细节目前仅为博客级别披露


### EVO-11
- 能力类别: 演进史
- 具体主张: K3 官方博客罕见地直接承认差距与局限：①"overall performance still trails the most powerful proprietary models, Claude Fable 5 and GPT 5.6 Sol"；②Limitations 三节：对 thinking 历史回传敏感（harness 不回传完整历史思考或会话中途切换到 K3，生成质量会高度不稳定）；③"Excessive proactiveness"（长程训练导致模型可能替用户做意外决定，建议用 system prompt/AGENTS.md 约束）；④"exhibits a noticeable gap in user experience compared with Claude Fable 5 and GPT 5.6 Sol"。
- 证据等级: A
- 来源名称: Kimi K3 Tech Blog（官方）Limitations 节
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max）
- Benchmark 或真实任务名称: 不适用（定性声明）
- K3 的结果: 不适用
- 对比模型及结果: 官方点名 Claude Fable 5、GPT 5.6 Sol 为仍领先 K3 的两个闭源模型
- 测试条件（Harness / 思考强度 / 上下文管理等）: 与 thinking-history 训练方式、harness 兼容性直接相关
- 是否官方自测: 是
- 可疑评测条件差异: 无
- 能支持什么: 证据地图中"K3 仍非全面第一"的官方背书；局限与失败章节可直接引用；说明 harness/上下文管理对 K3 表现影响极大（评测口径差异的重要来源）
- 不能证明什么: 差距的具体幅度（需看 EVO-10 的数字与第三方复测）
- 可信度: 高
- 限制说明: 无


### EVO-12
- 能力类别: 演进史
- 具体主张: K3 发布时提供两个变体：面向对话与智能体任务的 **K3 Max**，以及面向大规模并行处理的 **K3 Swarm Max**（Swarm 形态延续 K2.5→K2.6 的 Agent Swarm 路线）。
- 证据等级: C
- 来源名称: 万兴科技 wanflow 博客；kie.ai 博客
- 发布机构或作者: wanflow.com；kie.ai（均为第三方）
- 原始页面地址: https://www.wanflow.com/blog/20260717-5 ; https://kie.ai/blog/kimi-k3-vs-claude
- 发布日期: 2026-07-17 / 2026-07-15（kie.ai 页面日期早于 K3 发布日，存疑）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 Max / Kimi K3 Swarm Max
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 不适用
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 否
- 可疑评测条件差异: kie.ai 页面标注日期 2026-07-15 早于官方发布（2026-07-16），可能为预写/日期标注错误
- 能支持什么: K3 存在 Max / Swarm Max 变体命名，Swarm 路线延续
- 不能证明什么: 变体的官方定义、规格差异与定价——本人抓取的 K3 官方博客正文中**未出现**这两个变体名，需以官方文档/Kimi Work 客户端实际入口再核验
- 可信度: 中
- 限制说明: 未验证（官方一手出处未抓到）；两个第三方来源互相独立但可能同源于官方新闻稿/社媒


### EVO-13
- 能力类别: 演进史
- 具体主张: 【能力归属梳理——供时间线模块直接使用】基于上述官方一手页面，各能力的首次出现节点为：①agentic/工具调用定位：K2（2025-07-11，EVO-01）；②256K 上下文：K2-0905（2025-09-05，EVO-03）；③长思考/推理：K2 Thinking（2025-11-06，EVO-04）；④原生多模态（图像+视频输入、视觉编程）与 Agent Swarm（100 子代理/1,500 工具调用）：K2.5（2026-01-27，EVO-05）；⑤长程代码执行（12 小时级连续任务、4,000+ 工具调用）与 Swarm 扩大（约 300 子代理）：K2.6（2026-04-20，EVO-07）；⑥代码专项化、仅思考模式、思考 token 效率优化（-30%）：K2.7 Code（2026-06，EVO-09）；⑦K3（2026-07-16）真正新增：2.8T 规模与 KDA/AttnRes/LatentMoE 新架构、100 万 token 上下文（K2 系列为 128K→256K）、默认 max 思考档、Kimi Work Widgets/Dashboard 产品面、以及权重量级"开放 3T"定位。K3 的"原生视觉""Agent Swarm""长程编程"均为继承自 K2.5/K2.6 的加强，不得标注为 K3 首创。
- 证据等级: A（对官方一手页面的综合）
- 来源名称: 综合 EVO-01 至 EVO-10 所列官方页面
- 发布机构或作者: Moonshot AI（原始来源）；本条为研究员综合
- 原始页面地址: https://github.com/MoonshotAI/Kimi-K2 ; https://www.kimi.com/blog/kimi-k2-5 ; https://www.kimi.com/blog/kimi-k2-6 ; https://www.kimi.com/resources/kimi-k2-7-code ; https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-17（综合日期）
- 获取日期: 2026-07-17
- 涉及模型版本: K2 → K2-0905 → K2 Thinking → K2.5 → K2.6 → K2.7 Code → K3
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 不适用
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是（底层证据均为官方页面）
- 可疑评测条件差异: 各代 benchmark 表对比模型世代不同（K2 比 Claude 4/GPT-4.1；K2.6 比 GPT-5.4/Opus 4.6；K2.7 比 GPT-5.5/Opus 4.8；K3 比 Fable 5/GPT 5.6 Sol），跨代数字不可直接连成曲线
- 能支持什么: 时间线模块每个节点的"新增能力"标注；防止把 K2.5/K2.6/K2.7 的能力错标为 K3 首创
- 不能证明什么: 各能力的实际体验强度（官方口径不等于独立复测）
- 可信度: 高
- 限制说明: K2 Thinking 与 K2-0905 的细节依赖官方通稿转载（B 级）；"300 子代理"为 C 级
