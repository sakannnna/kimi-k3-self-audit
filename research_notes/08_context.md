# 08_context.md — Kimi K3 长上下文（100 万 token）维度证据地图

## 研究范围说明

本文件核验 Kimi K3「100 万 token 长上下文」维度的七个子问题：
① 官方 1M token（1,048,576）声明与上下文定价；
② KDA 混合线性注意力在百万 token 下 6.3x 解码加速的技术出处；
③ 官方有无公布长上下文检索类评测（NIAH、RULER、MRCR、LongBench 等）及分数；
④ 独立第三方对 K3 长上下文实际效果的测试或评价；
⑤ BrowseComp「无上下文压缩」说法的原文；
⑥ 与 K2 系 256K 上下文的差异；
⑦ 百万上下文实际使用成本估算（按官方定价）。
所有条目获取日期均为 2026-07-17。证据等级：A 官方一手 / B 独立评测 / C 媒体与用户案例 / D 未验证。

## 实际使用过的搜索关键词清单

1. `Kimi K3 发布 1M token 上下文 Kimi Delta Attention`（kimi_search_v2）
2. `Kimi K3 announcement 1 million context KDA 6.3x decoding speedup`（kimi_search_v2）
3. `Kimi K3 official tech blog moonshot "Introducing Kimi K3" site:kimi.com OR moonshot`（kimi_search_v2）
4. `Kimi Linear KDA paper arXiv delta attention hybrid linear attention 75% KV cache`（kimi_search_v2）
5. `platform.moonshot.ai docs kimi-k3 pricing context 1M cache`（kimi_search_v2）
6. `Kimi K3 长上下文 实测 百万 token RULER NIAH 大海捞针 测试`（kimi_search_v2）
7. `"Kimi K3" long context test review 1M tokens independent evaluation hands-on`（kimi_search_v2）
8. `Artificial Analysis AA-LCR long context reasoning leaderboard Kimi K3`（kimi_search_v2，服务 404 失败）
9. `Artificial Analysis long context reasoning AA-LCR Kimi K3 score`（kimi_search_v2，服务 404 失败）
10. `"AA-LCR" long context Kimi`（kimi_search_v2）

## 实际打开过的 URL 清单（kimi_fetch_v2）

1. https://www.kimi.com/blog/kimi-k3 — 官方 K3 技术博客全文（含完整 benchmark 表与脚注）
2. https://arxiv.org/abs/2510.26692 — Kimi Linear 论文摘要页
3. https://www.kimi.com/ai-models/kimi-k2-6 — K2.6 官方模型页（未含上下文规格，未用作证据）
4. https://aireiter.com/zh/blog/kimi-k3 — 第三方实测博客
5. https://platform.kimi.ai/docs/llms.txt — 官方 API 文档索引
6. https://platform.kimi.ai/docs/pricing/chat-k3.md — 官方 K3 定价页
7. https://platform.kimi.ai/docs/guide/kimi-k3-quickstart.md — 官方 K3 Quickstart
8. https://platform.kimi.ai/docs/models.md — 官方模型列表
9. https://artificialanalysis.ai/models/kimi-k3 — Artificial Analysis K3 模型页
10. https://www.kimi.com/zh-cn/blog/kimi-k3 — 返回英文版同一内容（用于核对语言版本）
11. https://artificialanalysis.ai/evaluations/aa-lcr — 404 失败
12. https://artificialanalysis.ai/evaluations/artificial-analysis-long-context-reasoning — AA-LCR 官方排行榜
13. https://www.buildfastwithai.com/blogs/kimi-k3-review — 第三方 650K token 实测
14. https://vramcalculator.com/kimi-k3-vram-requirements/ — 第三方 VRAM/KV cache 分析
15. https://www.latent.space/p/ainews-kimi-k3-28t-a50b-the-largest — Latent Space AINews 聚合（含官方 X 公告转引、用户案例）
16. https://www.kimi.com/blog/kimi-k2-5 — K2.5 官方技术博客（抓取仅返回页面上半部分；benchmark 表内容经 kimi_search_v2 对该页面的正文提取获得）

---

### CTX-01
- 能力类别: 长上下文
- 具体主张: Kimi K3 官方宣布具备 100 万 token 上下文窗口（"a 1-million-token context window"）
- 证据等级: A
- 来源名称: Kimi K3 Tech Blog: Open Frontier Intelligence
- 发布机构或作者: Moonshot AI（Kimi Team）
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（kimi-k3，max thinking）
- Benchmark 或真实任务名称: 无（规格声明）
- K3 的结果: 官方原文："Kimi K3 is a 2.8T-parameter model built on our Kimi Delta Attention and Attention Residuals, with native vision capabilities and a 1-million-token context window."
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用（声明性内容）
- 是否官方自测: 是
- 可疑评测条件差异: 无（规格声明，非评测）
- 能支持什么: 官方确实公开发布了 1M token 上下文声明，且与 KDA/AttnRes 架构绑定叙述
- 不能证明什么: 不能证明 1M 窗口内的检索/推理质量；声明不等于有效上下文长度
- 可信度: 高
- 限制说明: 仅为官方声明；有效上下文需独立评测验证（见 CTX-11/CTX-13）

### CTX-02
- 能力类别: 长上下文
- 具体主张: 官方定价页确认 kimi-k3 上下文窗口为 1,048,576 tokens（即 2^20），定价 $0.30（缓存命中输入）/ $3.00（缓存未命中输入）/ $15.00（输出）每 1M tokens
- 证据等级: A
- 来源名称: Flagship Model Kimi K3 Pricing（Kimi API Platform 文档）
- 发布机构或作者: Moonshot AI（Kimi API Platform）
- 原始页面地址: https://platform.kimi.ai/docs/pricing/chat-k3.md
- 发布日期: 2026-07-16（随发布上线；页面未标注日期）
- 获取日期: 2026-07-17
- 涉及模型版本: kimi-k3
- Benchmark 或真实任务名称: 无（定价文档）
- K3 的结果: 表格行：kimi-k3 | 单位 1M tokens | 缓存命中输入 $0.30 | 缓存未命中输入 $3.00 | 输出 $15.00 | Context Window "1,048,576 tokens"；并注明 "Here, 1M = 1,000,000"
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: 无
- 能支持什么: ①"1M"的精确定义为 1,048,576 tokens（2^20，非 10^6）；②上下文长度与价格直接挂钩的官方依据
- 不能证明什么: 不能证明任何第三方渠道（如 OpenRouter 标注 1.05M）与此一致；不能证明实际可用窗口不被系统提示等占用
- 可信度: 高
- 限制说明: 页面未标注更新日期；税费另计

### CTX-03
- 能力类别: 产品能力
- 具体主张: K3 上下文定价不按长度分档（flat pricing），1M 与短上下文同价；max_completion_tokens 默认 131,072、最高 1,048,576；上下文缓存自动生效
- 证据等级: A
- 来源名称: Kimi K3 Quickstart（Kimi API Platform 文档）
- 发布机构或作者: Moonshot AI（Kimi API Platform）
- 原始页面地址: https://platform.kimi.ai/docs/guide/kimi-k3-quickstart.md
- 发布日期: 2026-07-16（随发布上线；页面未标注日期）
- 获取日期: 2026-07-17
- 涉及模型版本: kimi-k3
- Benchmark 或真实任务名称: 无（API 文档）
- K3 的结果: FAQ 原文："Kimi K3 offers a 1M-token context and uses flat pay-as-you-go pricing — there is no tiering by context length."；限制项："max_completion_tokens defaults to 131072 and can be set up to 1048576"；"Context caching is automatic for regular model requests"
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: 无
- 能支持什么: ①1M 上下文无价格阶梯（与部分厂商 >200K 加价做法不同）；②输出上限默认 131K、可配到 1M；③长前缀缓存自动且无需参数
- 不能证明什么: 不能证明缓存命中率实际水平（官方技术博客称 coding 负载 >90%，见 CTX-17 引用）；不能证明满窗调用的延迟表现
- 可信度: 高
- 限制说明: "no tiering" 表述来自 FAQ；定价表本身只列单一价格行，两处互证

### CTX-04
- 能力类别: 长上下文
- 具体主张: 官方 X 公告宣称 "Kimi Delta Attention enables up to 6.3x faster decoding in million-token contexts"（KDA 在百万 token 上下文下实现最高 6.3 倍解码加速）
- 证据等级: A（官方声明，经二手页面转引核实）
- 来源名称: @Kimi_Moonshot 官方 X 发布帖（经 Latent Space AINews 与 LearnKu 转引）
- 发布机构或作者: Moonshot AI（@Kimi_Moonshot）；转引：Latent Space AINews（Swyx 团队）、LearnKu
- 原始页面地址: https://www.latent.space/p/ainews-kimi-k3-28t-a50b-the-largest （转引页面）；原帖为 X 平台 @Kimi_Moonshot 2026-07-16 发布帖（未能直接抓取）
- 发布日期: 2026-07-16（原帖）；2026-07-17（转引）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 无（架构效率声明）
- K3 的结果: "up to 6.3x faster decoding in million-token contexts"
- 对比模型及结果: 未在公告中给出基线（基线见于 Kimi Linear 论文，为全注意力 MLA，见 CTX-05/CTX-06）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 公告未披露测量条件
- 是否官方自测: 是
- 可疑评测条件差异: 公告未说明该数字来自 48B 的 Kimi Linear 研究模型还是 K3 本体；两处模型规模差约 58 倍
- 能支持什么: 6.3x 说法确为官方发布口径，非媒体杜撰
- 不能证明什么: 不能证明 K3 生产模型在 1M 下实测达到 6.3x；不能证明对终端用户的延迟收益
- 可信度: 中
- 限制说明: X 原帖无法直接抓取，内容经两个独立二手来源（Latent Space、LearnKu）一致转引；数字的技术出处为 Kimi Linear 论文（CTX-05/06），系 48B 研究模型结果

### CTX-05
- 能力类别: 长上下文
- 具体主张: Kimi Linear 论文（KDA 的技术出处）称：混合线性注意力架构在 1M 上下文下解码吞吐量最高达全注意力（MLA）的 6 倍，KV cache 用量最多降低 75%
- 证据等级: A
- 来源名称: Kimi Linear: An Expressive, Efficient Attention Architecture（arXiv:2510.26692）
- 发布机构或作者: Kimi Team / Moonshot AI（Yu Zhang, Zongyu Lin, …, Zhilin Yang, Yulun Du 等）
- 原始页面地址: https://arxiv.org/abs/2510.26692
- 发布日期: 2025-10-30（v1）；2025-11-01（v2）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi Linear 研究模型（48B 总参数 / 3B 激活，KDA:MLA = 3:1 层间混合）——注意：非 K3
- Benchmark 或真实任务名称: 解码吞吐量对比（1M context）；KV cache 占用
- K3 的结果: 不适用（研究模型结果）；"reducing KV cache usage by up to 75% and achieving up to 6× decoding throughput for a 1M context"
- 对比模型及结果: 全注意力 MLA 基线（同训练配方 1.4T tokens 公平对比）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 48B/3B 模型，1.4T tokens 训练，相同 recipe 对照
- 是否官方自测: 是（论文为 Moonshot 官方研究）
- 可疑评测条件差异: 摘要口径为 "up to 6×"，与图 1 的 6.3× TPOT 及官方公告的 6.3× 存在口径差（throughput vs TPOT、批次条件不同）
- 能支持什么: KDA 6.3x/6x 加速声称有同行可检的论文出处与方法论（公平对比、开源 kernel）
- 不能证明什么: 不能证明 2.8T 的 K3 在 1M 下获得相同倍数；论文模型规模与 K3 差两个数量级
- 可信度: 高（对论文自身结论）；中（对 K3 的外推）
- 限制说明: 数字来自 48B 研究模型；K3 的具体 KDA 配置（层数、混合比）待技术报告公布

### CTX-06
- 能力类别: 长上下文
- 具体主张: Kimi Linear 论文图 1 与正文：1M tokens 时 TPOT 6.3× 优于 MLA（1.84 ms vs 11.48 ms）；128k 长度 RULER 得分 84.3（Pareto 最优，3.98× 加速）；论文后段报告 5.7T tokens 训练的 Kimi Linear 在 1M 长度 RULER 上得 94.8
- 证据等级: A
- 来源名称: Kimi Linear 论文 PDF（arXiv:2510.26692；表格内容另经 kexue.fm 镜像 PDF 正文提取核对）
- 发布机构或作者: Kimi Team / Moonshot AI
- 原始页面地址: https://arxiv.org/pdf/2510.26692 （镜像核对：https://kexue.fm/usr/uploads/2026/01/1142758176.pdf）
- 发布日期: 2025-10-30（v1）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi Linear 研究模型（48B/3B）——非 K3
- Benchmark 或真实任务名称: TPOT vs 解码长度（图 1b）；RULER（128k 与 1M）；MRCR、HELMET-ICL、LongBench V2、Frames、RepoQA、Long Code Arena（128k 长上下文套件）
- K3 的结果: 不适用（研究模型）：TPOT 1.84 ms（1M）；RULER@128k 84.3；RULER@1M 94.8（5.7T tokens 版本）；MRCR 29.6（128k，MLA 22.6）；RepoQA 68.5（128k）
- 对比模型及结果: MLA：TPOT 11.48 ms（1M）、RULER@128k 81.3、MRCR 22.6、RepoQA 63.0；GDN-H：RULER@128k 80.5
- 测试条件（Harness / 思考强度 / 上下文管理等）: 1.4T tokens 同配方公平对比（128k 套件）；5.7T tokens 扩展训练（1M RULER）；更大 batch 带来 TPOT 优势
- 是否官方自测: 是
- 可疑评测条件差异: 6.3× 为 TPOT 口径且 "enables larger batches"，与摘要 "up to 6× decoding throughput" 口径不同；RULER@1M 94.8 出自 5.7T tokens 版本而非 1.4T 主实验
- 能支持什么: "6.3x" 数字的确切出处与测量口径（TPOT、对 MLA、48B 模型、1M tokens）；KDA 架构在研究中模型上的长上下文检索能力（RULER/MRCR 等）
- 不能证明什么: 不能证明 K3 的 1M RULER 分数；不能证明生产部署延迟收益
- 可信度: 高
- 限制说明: RULER@1M 94.8 经中文镜像 PDF 正文核对，arXiv 摘要页未含该数字；全部数字属于 48B 研究模型

### CTX-07
- 能力类别: 长上下文
- 具体主张: 负面发现——K3 官方发布的完整 benchmark 表（35 项，含 Coding/Agentic/Reasoning/Vision）中没有任何专门的长上下文检索评测（NIAH、RULER、MRCR、LongBench、InfiniteBench 等均未出现）
- 证据等级: A
- 来源名称: Kimi K3 Tech Blog — Full Benchmark Table 及全部脚注
- 发布机构或作者: Moonshot AI（Kimi Team）
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max）
- Benchmark 或真实任务名称: 官方 35 项评测中无长上下文检索类项目；与长上下文最接近的是 BrowseComp（脚注提及 1M 窗口无上下文管理跑分）与 Office QA Pro（整个 PDF 语料以图片形式输入）
- K3 的结果: 无 NIAH/RULER/MRCR/LongBench 分数公布
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: 不适用
- 能支持什么: 截至 2026-07-17，K3 的 1M 上下文"质量"没有官方检索类评测背书；官方称更多评测细节将随技术报告公布
- 不能证明什么: 不能证明 K3 长上下文能力差；缺席≠失败，可能只是发布节奏（技术报告未出）
- 可信度: 高
- 限制说明: 与 K2.5 发布时公布 LongBench v2 + AA-LCR（CTX-10）形成反差；技术报告（承诺随权重发布）可能补充

### CTX-08
- 能力类别: 长上下文
- 具体主张: BrowseComp「无上下文压缩」说法存在官方内部冲突：Quickstart 称 91.2 分是"无上下文压缩、无额外上下文管理技术"取得；技术博客脚注则称表中 91.2 采用了 Claude 模型卡同款上下文压缩策略（300K 触发），而"1M 窗口 + 无上下文管理"的跑分为 90.4
- 证据等级: A
- 来源名称: ①Kimi K3 Quickstart；②Kimi K3 Tech Blog 脚注（BrowseComp 条）
- 发布机构或作者: Moonshot AI
- 原始页面地址: ①https://platform.kimi.ai/docs/guide/kimi-k3-quickstart.md ②https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max）
- Benchmark 或真实任务名称: BrowseComp（长程网页检索 agent 评测）
- K3 的结果: 表中 91.2（官方脚注口径：采用 300K 触发的上下文压缩）；90.4（1M 窗口、无上下文管理）；Quickstart 口径："in a single-agent setup Kimi K3 achieves a SOTA score of 91.2 on BrowseComp without context compression or additional context-management techniques"
- 对比模型及结果: Claude Fable 5 88.0、GPT 5.6 Sol 90.4、Claude Opus 4.8 84.3、GPT 5.5 84.4（官方表，引自 Anthropic/OpenAI 发布页）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 单 agent；压缩策略触发点 300K tokens（沿用 Claude 模型卡策略）；对照组为 1M 窗口不做任何上下文管理
- 是否官方自测: 是
- 可疑评测条件差异: 官方两个页面口径互相矛盾；对比模型分数引自对方发布材料，各自的上下文管理策略未必与 K3 相同
- 能支持什么: ①K3 在 BrowseComp 上无论是否压缩均为已公布最高分（90.4/91.2）；②1M 窗口免管理跑 agent 任务是官方卖点且确有无管理跑分
- 不能证明什么: 不能证明"91.2 完全无压缩"（Quickstart 说法与自家脚注冲突）；不能证明与对比模型条件完全对等
- 可信度: 中（因官方自相矛盾）
- 限制说明: 媒体（如 nowosci.ai）直接沿用 Quickstart 的"91.2 无压缩"说法，属于对冲突口径的单边采信；谨慎结论是"90.4（无管理）–91.2（300K 压缩）"

### CTX-09
- 能力类别: 演进史
- 具体主张: 官方模型列表确认 K2 系（kimi-k2.5 / kimi-k2.6 / kimi-k2.7-code）上下文均为 256K，kimi-k3 为 1M——上下文窗口扩大 4 倍
- 证据等级: A
- 来源名称: Model List（Kimi API Platform 文档）
- 发布机构或作者: Moonshot AI（Kimi API Platform）
- 原始页面地址: https://platform.kimi.ai/docs/models.md
- 发布日期: 2026-07-17 抓取时现行版本（页面未标注日期）
- 获取日期: 2026-07-17
- 涉及模型版本: kimi-k3、kimi-k2.7-code、kimi-k2.6、kimi-k2.5（kimi-k2 系列 2026-05-25 已弃用）
- Benchmark 或真实任务名称: 无（规格文档）
- K3 的结果: "1M-token context window"
- 对比模型及结果: kimi-k2.7-code "Context 256k"；kimi-k2.6 "Context 256k"；kimi-k2.5 "Context 256k"
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: 无
- 能支持什么: K2 系 256K → K3 1M（4×）的官方一手依据；K2 系仍并行售卖（除初代 k2 已弃用）
- 不能证明什么: 初代 K2（2025-07）的 128K 窗口不在此页（该系列已弃用下架）；128K 说法仅见第三方（buildfastwithai 称 "eight times the original K2's 128K"）
- 可信度: 高
- 限制说明: 页面快照性质，未来会变动；初代 K2 的 128K 需另查存档（本文件未单独核实）

### CTX-10
- 能力类别: 演进史
- 具体主张: K2.5 时代官方曾公布专门长上下文评测：LongBench v2 61.0、AA-LCR 70.0（avg@3）；BrowseComp 无管理 60.6 / 有上下文管理 74.9——说明官方有长上下文评测惯例，K3 发布表中反而缺席
- 证据等级: A
- 来源名称: Kimi K2.5 Tech Blog: Visual Agentic Intelligence（Appendix benchmark 表与脚注 6）
- 发布机构或作者: Moonshot AI（Kimi Team）
- 原始页面地址: https://www.kimi.com/blog/kimi-k2-5
- 发布日期: 未在页面标注（K2.5 发布期，2026 年初）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K2.5（Thinking）
- Benchmark 或真实任务名称: LongBench v2；AA-LCR；BrowseComp（含 w/ ctx mgm 变体）
- K3 的结果: 不适用（K2.5 数据）：LongBench v2 61.0；AA-LCR 70.0；BrowseComp 60.6 / 74.9（w/ ctx mgm）
- 对比模型及结果: LongBench v2：GPT-5.2 (xhigh) 54.5*、Claude 4.5 Opus 64.4*、Gemini 3 Pro 68.2*、DeepSeek V3.2 59.8*；AA-LCR：GPT-5.2 72.3*、Claude 4.5 Opus 71.3*、Gemini 3 Pro 65.3*、DeepSeek V3.2 64.3*（*为官方转引）
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA-LCR avg@3；LongBench v2 提示词一致且输入标准化到 ~128k tokens（脚注 6）
- 是否官方自测: 是（K2.5 为官方自测，对比模型为转引）
- 可疑评测条件差异: LongBench v2 输入被截到 ~128k，未测 K2.5 的 256K 满窗；K2.5 的 AA-LCR 70.0 为官方自测，K3 的 74.7 为 AA 独立测（CTX-11），来源口径不同
- 能支持什么: ①官方此前把 LongBench v2/AA-LCR 当作长上下文标准披露项；②K3 发布未延续该惯例（或留待技术报告）；③K2.5→K3 长上下文演进基线（70.0→74.7，跨来源粗比）
- 不能证明什么: 不能证明 K3 在 LongBench v2 上的分数；跨代分数比较受评测口径差异影响
- 可信度: 中
- 限制说明: 直接抓取该页仅返回页面前半部分；benchmark 表与脚注内容经 kimi_search_v2 对该官方页面的正文提取获得，建议技术报告发布后复核

### CTX-11
- 能力类别: 长上下文
- 具体主张: 独立评测机构 Artificial Analysis 的 AA-LCR（长上下文推理）排行榜显示 Kimi K3 得分 74.7%，为"已公布结果模型中最高"；但同一页面另一处写 GPT-5.2 Codex (xhigh) 75.7% 为最高，存在页面内部矛盾
- 证据等级: B
- 来源名称: Artificial Analysis Long Context Reasoning Benchmark Leaderboard（AA-LCR）
- 发布机构或作者: Artificial Analysis
- 原始页面地址: https://artificialanalysis.ai/evaluations/artificial-analysis-long-context-reasoning
- 发布日期: 2026-07-17 抓取时现行版本（页面未标注日期；AA-LCR 首发于 2025-08-05）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（reasoning 版本，经 Kimi 官方 API 测）
- Benchmark 或真实任务名称: AA-LCR：100 道人工设计问题，文档集 10k–100k tokens（cl100k_base），多文档抽取+跨文档推理，LLM 判分 pass/fail
- K3 的结果: 74.7%（FAQ："Kimi K3 has the highest AA-LCR score, with a score of 74.7% among models with published AA-LCR results."）
- 对比模型及结果: 页面正文："GPT-5.2 Codex (xhigh) scores the highest on AA-LCR with a score of 75.7%, followed by GPT-5 (high) 75.6%, GPT-5.1 (high) 75.0%"——与 FAQ 的 K3 最高说法直接冲突
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 独立测量；0-shot；pass@1；重复 3 次取平均；判分模型为 LLM；输入为纯英文文档
- 是否官方自测: 否
- 可疑评测条件差异: AA-LCR 文档最长约 100k tokens，远未触达 K3 的 1M 窗口上限——它验证的是"长文档推理"而非"百万 token 检索"；页面正文与 FAQ 排名口径不一致（可能正文文案未随 K3 上榜更新）
- 能支持什么: ①存在针对 K3 的独立长上下文推理测量且结果靠前（74.7%）；②独立机构确认 K3 具备真实的长文档推理能力而非纸面规格
- 不能证明什么: 不能证明 K3 在 >100K–1M 区间的表现；"最高"排名因页面内部矛盾需谨慎引用
- 可信度: 中
- 限制说明: 排行榜为动态页面，分数与排名随时间变化；74.7% 与 75.7% 谁为榜首以 AA 当前榜单图为准（图文区域为 JS 渲染，文本抓取未见完整榜单表）

### CTX-12
- 能力类别: 长上下文
- 具体主张: Artificial Analysis K3 模型页独立确认：上下文窗口 1M tokens；Intelligence Index 57（#4/189）；输出速度 62 tok/s；TTFT 1.99s；评测产出 130M output tokens（冗长度高于中位 63M）；评测总成本 $2,690.80；因权重未发布被标注为 Proprietary
- 证据等级: B
- 来源名称: Kimi K3 — Intelligence, Performance & Price Analysis（Artificial Analysis）
- 发布机构或作者: Artificial Analysis
- 原始页面地址: https://artificialanalysis.ai/models/kimi-k3
- 发布日期: 2026-07-17 抓取时快照
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（reasoning；经 Kimi 第一方 API）
- Benchmark 或真实任务名称: Artificial Analysis Intelligence Index v4.1（9 项：GDPval-AA v2、𝜏³-Banking、Terminal-Bench v2.1、SciCode、HLE、GPQA Diamond、CritPt、AA-Omniscience、AA-LCR）
- K3 的结果: Index 57（#4/189）；62.0 tok/s；TTFT 1.99s；130M output tokens；$2,690.80 评测成本；context 1M；混合价 $2.31/M（7:2:1 缓存命中/输入/输出比）
- 对比模型及结果: 同价位 reasoning 模型中位：速度 70.2 tok/s、输出 63M tokens、输入价 $1.75、输出价 $8.40；Opus 4.8 Index 56（latent.space 引 AA：Fable 5 60、GPT-5.6 59）
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 独立测量，经 Kimi 第一方 API；reasoning 模式
- 是否官方自测: 否
- 可疑评测条件差异: 速度测量为第一方 API；OpenRouter 渠道社区实测仅 ~26–28 tok/s（latent.space 转引 @scaling01/@nrehiew_），差异或来自投机解码是否启用与提供方
- 能支持什么: ①第三方确认 1M 窗口与官方定价属实；②K3 输出冗长（130M tokens）直接影响长上下文 agent 任务的实际账单；③"开放权重"在 2026-07-17 仍是承诺而非事实（AA 标注 Proprietary）
- 不能证明什么: 不能证明 1M 满窗下的检索质量（AA-LCR 仅 ~100K 级文档，见 CTX-11）
- 可信度: 高
- 限制说明: Index 分数为快照；AA 的"Proprietary"标注会随 7 月 27 日权重发布而改变

### CTX-13
- 能力类别: 长上下文
- 具体主张: 第三方实测者向 K3 装入约 650,000 tokens 的真实仓库代码与文档并要求带文件级引用的依赖升级方案：K3 对前、中、后段内容检索准确，仅在 500K 之后漏掉 1 条引用；评价"优于 Muse Spark 1.1、接近 GPT-5.6 Sol"，"是真实能力而非规格数字"
- 证据等级: C
- 来源名称: Kimi K3 Review: Benchmarks, Pricing, and K2 Comparison（"Test 3: The 1M Context Window"）
- 发布机构或作者: Build Fast with AI（博主 Satvik 团队媒体）
- 原始页面地址: https://www.buildfastwithai.com/blogs/kimi-k3-review
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（Kimi app / Playground / API）
- Benchmark 或真实任务名称: 真实任务：~650K tokens 混合仓库代码+文档 → 依赖升级计划（文件级引用）
- K3 的结果: 前/中/后段检索准确，500K 后漏 1 条引用
- 对比模型及结果: Muse Spark 1.1（同测试表现更差）；GPT-5.6 Sol（接近 K3）；另述 K2.7 Code 在常规工单成本约为 K3 的 1/4
- 测试条件（Harness / 思考强度 / 上下文管理等）: 未公开完整提示词；作者称测试 harness 改编自其 gen-ai-experiments notebooks；思考强度默认（发布期仅 max）
- 是否官方自测: 否
- 可疑评测条件差异: 无控制变量设计；无公开原始记录；样本仅一次任务
- 能支持什么: 存在 500K–650K 区间的第三方实际使用证据，方向为"可用且检索基本准确"
- 不能证明什么: 不能证明 650K–1M 区间表现；单次任务、无复现材料，不能作为主要结论唯一依据
- 可信度: 中
- 限制说明: 媒体实测，方法与原始输出未完整公开；该站点为课程营销媒体，存在立场激励

### CTX-14
- 能力类别: 产品能力
- 具体主张: 第三方实测确认：同一 K3 模型在应用内按会员档位提供不同上下文——中速（Moderato）档 256K、稍快（Allegretto）及以上档 1M；API 则统一 1M。"上下文长度变成付费会员权益"
- 证据等级: C
- 来源名称: Kimi K3：1M 上下文 Agent 旗舰，实测体验（含应用内选择器截图）
- 发布机构或作者: AIReiter（博客）
- 原始页面地址: https://aireiter.com/zh/blog/kimi-k3
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: K3 Max / K3 Swarm Max（应用内选择器）；kimi-k3（API）
- Benchmark 或真实任务名称: 真实使用观察：档位截图；长时间运行（4 小时使用窗口约耗 15% 配额）；>1 小时单次长任务
- K3 的结果: 应用内 256K–1M 按档位；API 统一 1M；长任务持续运行符合设计定位
- 对比模型及结果: DoNews 快讯（2026-07-16，https://www.donews.com/news/detail/8/6636093.html）互证：Moderato（256K）、Allegretto 及以上（最高 1M）、Andante 暂未开放
- 测试条件（Harness / 思考强度 / 上下文管理等）: Kimi Code 桌面客户端；K3 Max；思考仅 max 档
- 是否官方自测: 否
- 可疑评测条件差异: "1M 上下文"对产品用户并非默认——取决于订阅档位，宣传与默认体验存在差距
- 能支持什么: ①"1M"在 C 端是付费档位权益、API 是统一 1M；②产品侧存在 256K/1M 双档（与 K2 系 256K 衔接）
- 不能证明什么: 不能证明各档位下的检索质量差异；档位命名为机器翻译回中文，官方页面用语需复核
- 可信度: 中
- 限制说明: 依赖第三方截图与转述；官方 Kimi Code 模型配置文档（llmrumors 引为来源）未直接抓取

### CTX-15
- 能力类别: 局限与失败
- 具体主张: 第三方技术分析指出：K3 在 1M 上下文下的 KV cache 占用目前无法计算——层数、KV heads、head dimension 均未披露；任何现在引用 K3 KV cache 数字的人"都是在猜"；6.3x 解码加速是注意力机制层面的厂商声明
- 证据等级: C
- 来源名称: Kimi K3 VRAM Requirements: What 2.8T Actually Takes
- 发布机构或作者: VRAMCalculator.com
- 原始页面地址: https://vramcalculator.com/kimi-k3-vram-requirements/
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（MXFP4 权重，2.8T）
- Benchmark 或真实任务名称: 无（部署算术分析）
- K3 的结果: 权重约 1.5 TB（2.8T × ~4.25 bit 算术估算）；KV cache 不可算；"Anyone quoting you a K3 KV-cache figure today is guessing."
- 对比模型及结果: DeepSeek-R1 671B（Q4_K_M 407 GB）作尺度参照；官方部署建议 64+ 加速卡 supernode
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 否
- 可疑评测条件差异: 1.5 TB 为算术估算非实测
- 能支持什么: ①1M 上下文的服务侧成本结构（KV cache）在权重/config 发布前不可审计；②6.3x 应按"厂商机制声明"对待；③自托管 1M 窗口的硬件门槛极高
- 不能证明什么: 不能证明官方 API 侧的实际服务成本或延迟
- 可信度: 中
- 限制说明: 分析基于官方已披露字段的算术推导；等 7 月 27 日 config.json 发布后可复核

### CTX-16
- 能力类别: 长上下文
- 具体主张: X 平台用户报告：①K3 用约 600K tokens、3 次提示生成 CS:GO×Portal 克隆游戏，按 API 计价成本 $3.24；②另一用户让 K3 在近 1M 上下文下持续工作数小时构建 web DOS 模拟器，人工干预少
- 证据等级: D
- 来源名称: Latent Space AINews "Early hands-on signals"（聚合 @ChrissGPT、@bigeagle_xd 的 X 帖）
- 发布机构或作者: Latent Space（AINews）；原始作者为 X 用户 @ChrissGPT、@bigeagle_xd
- 原始页面地址: https://www.latent.space/p/ainews-kimi-k3-28t-a50b-the-largest
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（API / Kimi 产品）
- Benchmark 或真实任务名称: 真实任务：游戏生成（~600K tokens）；web DOS 模拟器（近 1M context，数小时）
- K3 的结果: 600K tokens / $3.24 完成 3-shot 游戏克隆；近 1M context 数小时连续工作
- 对比模型及结果: @ChrissGPT 声称同任务 Fable 5 / GPT-5.6 Sol 成本更高（未给出完整账单）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 未披露；无完整提示词、过程记录或可检查产物链接
- 是否官方自测: 否
- 可疑评测条件差异: 成本对比无账单凭证；"近 1M context"为发帖者自述
- 能支持什么: 仅作为"有用户在超长上下文场景实际使用"的轶事信号收录
- 不能证明什么: 不能证明任何关于 1M 质量、成本优势的结论；按项目原则 D 级不得作为主要结论唯一依据
- 可信度: 低
- 限制说明: 二手聚合的社媒帖，无过程与结果可检查；$3.24 与官方定价算术相容（60 万输入缓存未命中约 $1.8 + 输出），但无法验证 token 构成

### CTX-17
- 能力类别: 长上下文
- 具体主张: 按官方定价估算百万上下文单次调用成本：1M 输入（缓存未命中）= $3.00；1M 输入（缓存命中）= $0.30；1M 输入 + 1 万输出 ≈ $3.15（无缓存）；极限情形 1M 输入 + 131,072 输出（默认上限）≈ $4.97；若官方宣称的 coding 负载 >90% 缓存命中率成立，重复长前缀场景输入成本近 $0.30
- 证据等级: A（定价依据为官方一手；金额为基于官方定价的算术推导，非页面原文）
- 来源名称: Kimi K3 官方定价页 + 官方技术博客（缓存命中率表述）
- 发布机构或作者: Moonshot AI；算术推导由本研究员完成
- 原始页面地址: https://platform.kimi.ai/docs/pricing/chat-k3.md ；https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: kimi-k3
- Benchmark 或真实任务名称: 成本估算（算术）：1M tokens × $3.00/M = $3.00；1M × $0.30/M = $0.30；10K × $15/M = $0.15；131,072 × $15/M ≈ $1.97
- K3 的结果: 满窗单次调用输入成本 $0.30–$3.00；含输出典型约 $3.15–$4.97
- 对比模型及结果: 官方技术博客："Powered by Mooncake's disaggregated inference architecture, the official Kimi API achieves a cache hit rate above 90% in coding workloads."；AA 混合价 $2.31/M（7:2:1）；K2.7 Code 价格约为其 1/3–1/4（第三方 vorplabs：K2.7 $0.95/$4.00）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用（价格算术）
- 是否官方自测: 是（定价）；否（推导）
- 可疑评测条件差异: K3 输出冗长（AA 实测 130M output tokens/整套评测，CTX-12）意味着长上下文 agent 任务实际账单由输出侧主导，单看输入价会低估
- 能支持什么: 百万上下文"用一次多少钱"的数量级：个位数美元/次（无缓存）；有缓存重复场景可低一个数量级
- 不能证明什么: 不能证明典型任务的真实 token 消耗分布；未计 web_search 等附加计费（$0.015/次，第三方报道）
- 可信度: 高（算术本身）；中（>90% 缓存命中率为官方自述）
- 限制说明: 中国区定价（¥2/¥20/¥100，DataLearner 转载官方）未在官方英文页直接核对，未纳入计算

---

## 冲突与备注（汇总）

1. **BrowseComp 口径冲突（CTX-08）**：Quickstart 称 91.2"无上下文压缩"；技术博客脚注称 91.2 采用 300K 触发的压缩、无管理跑分为 90.4。可能原因：文档撰写人不同步/营销口径简化。
2. **AA-LCR 榜首冲突（CTX-11）**：AA 页面正文（GPT-5.2 Codex 75.7% 最高）与 FAQ（K3 74.7% 最高）矛盾。可能原因：正文文案未随 K3 上榜更新。
3. **6.3x vs 6x（CTX-04/05/06）**：论文摘要 "up to 6× decoding throughput"、图 1 "6.3× faster TPOT"、官方公告 "up to 6.3x faster decoding" 三种口径并存；且全部出自 48B 研究模型而非 K3 本体。
4. **输出速度差异（CTX-12）**：AA 测第一方 API 62 tok/s；OpenRouter 渠道社区实测 ~26–28 tok/s。可能原因：投机解码未启用、提供方与负载不同。
5. **K3 发布未含专门长上下文检索评测（CTX-07）**，与 K2.5 发布惯例（CTX-10）不一致；官方称细节随技术报告公布——7 月 27 日权重/报告发布后为复核时点。
