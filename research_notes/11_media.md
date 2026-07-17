# 11_media.md — 媒体实测与开发者复现证据（MED 前缀）

## 研究范围说明

本文件由「媒体实测与复现研究员」角色编写，目标是为「Kimi K3 能力证据地图」项目收集媒体实测与开发者复现类证据，重点是：①各家对"跑分 vs 真实体验"的评价；②真实任务复现结果（成功与失败均收录）；③对官方 benchmark 可比性的具体批评（harness 混杂、厂商自测、榜单缺席）；④token 消耗、速度、成本的实测数据。

证据分级遵循项目约定：A=官方一手；B=独立评测/公开排行榜；C=有可检查过程的专业媒体实测与开发者复现；D=缺完整提示词/过程/结果记录的演示与社媒帖子。所有页面均通过 kimi_search_v2 检索、用 kimi_fetch_v2 或搜索返回的全文摘录实际阅读；未能打开全文或无法核实的信息在条目内标注"未验证"。获取日期统一为 2026-07-17。

注意：K3 于 2026-07-16 晚发布，绝大多数媒体证据发布仅 1 天左右，独立复现整体稀缺；多家媒体的"实测"实为对 Artificial Analysis / Arena 数据的转述，条目内已区分"亲自实测"与"转述"。

## 实际使用过的搜索关键词清单

1. `Kimi K3 review hands-on coding evaluation nxcode`
2. `Kimi K3 实测 评测 体验 编程`
3. `kingy.ai Kimi K3 review`
4. `latent.space AINews Kimi K3 Moonshot`
5. `felloai Kimi K3 hands-on test review`
6. `量子位 机器之心 Kimi K3 实测 体验 编程`
7. `爱范儿 OR 极客公园 OR 品玩 Kimi K3 上手 实测`
8. `Simon Willison Kimi K3 first look`
9. `nowosci.ai OR kingy.ai "Kimi K3"`
10. `Kimi K3 YouTube 实测 复现 编程 agent 完整过程`
11. `"Kimi K3" 体验 实测 感受 token 消耗 速度 贵`
12. `Ethan Mollick Kimi K3 impression test`
13. `felloai.com Kimi K3 explained`
14. `机器之心 OR 量子位 Kimi K3 实测 案例 一手体验`

## 实际打开/阅读过的 URL 清单

1. https://www.nxcode.io/zh/resources/news/kimi-k3-benchmarks-coding-agent-evaluation-guide-2026 （中文版全文，经搜索摘录阅读）
2. https://www.nxcode.io/resources/news/kimi-k3-benchmarks-coding-agent-evaluation-guide-2026 （英文版全文，经搜索摘录阅读）
3. https://www.latent.space/p/ainews-kimi-k3-28t-a50b-the-largest （全文，经搜索摘录阅读）
4. https://www.huxiu.com/article/4875973.html?type=text （kimi_fetch_v2 打开全文）
5. https://simonwillison.net/2026/Jul/16/kimi-k3/ （kimi_fetch_v2 打开全文）
6. https://www.buildfastwithai.com/blogs/kimi-k3-review （全文，经搜索摘录阅读）
7. https://felloai.com/kimi-k3/ （全文，经搜索摘录阅读）
8. https://venturebeat.com/technology/chinas-moonshot-ai-releases-kimi-k3-the-largest-open-source-model-ever-rivaling-top-u-s-systems （全文，经搜索摘录阅读）
9. https://benchlm.ai/blog/posts/kimi-3-release-data-coming-soon （全文，经搜索摘录阅读）
10. https://news.mydrivers.com/blog/20260716.htm （全文，经搜索摘录阅读）
11. https://segmentfault.com/a/1190000048036122 （全文，经搜索摘录阅读）
12. https://www.163.com/dy/article/L21B67O005445SO5.html （全文，经搜索摘录阅读）
13. https://www.geekpark.net/news/367409 （全文，经搜索摘录阅读）
14. https://linkloot.io/blog/moonshot-kimi-k3-2-8t-july-27-weights （全文，经搜索摘录阅读）
15. https://www.modemguides.com/blogs/ai-infrastructure/run-kimi-k3-locally-hardware-reality-check （全文，经搜索摘录阅读）
16. https://www.cnblogs.com/htai/p/21559329 （全文，经搜索摘录阅读）
17. https://www.marktechpost.com/2026/07/16/moonshot-ai-releases-kimi-k3-a-2-8-trillion-parameter-open-moe-model-with-kimi-delta-attention-and-1m-context/ （全文，经搜索摘录阅读）
18. https://www.promppy.com/item/117796 （Ethan Mollick shader 测试的韩语转述页，经搜索摘录阅读）
19. https://platform.kimi.com/docs/guide/kimi-k3-quickstart （官方 API 文档，经搜索摘录阅读，仅用于核对测试条件）

## 证据条目

### MED-01
- 能力类别: 长程编程
- 具体主张: K3 的编程 benchmark 表不能当作干净的模型对模型比较——官方表格混合了 Kimi Code、Claude Code、Codex、Terminus、mini-SWE-agent 五种 harness，且全部使用最大思考强度；"harness 是产品的一部分"，K3 对"保留思考历史"敏感，换 harness 或会话中途切模型会导致质量大幅波动；证据足以支持严肃试点，但不足以宣布"最强编程模型"。
- 证据等级: C
- 来源名称: Kimi K3 Benchmark 怎么看：面向编程智能体的评估指南（中英双语版）
- 发布机构或作者: NxCode（nxcode.io）
- 原始页面地址: https://www.nxcode.io/zh/resources/news/kimi-k3-benchmarks-coding-agent-evaluation-guide-2026 ；英文版 https://www.nxcode.io/resources/news/kimi-k3-benchmarks-coding-agent-evaluation-guide-2026
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max 思考强度）；对比 GPT-5.6 Sol、GPT-5.5、Claude Opus 4.8、Claude Fable 5、GLM-5.2
- Benchmark 或真实任务名称: DeepSWE、ProgramBench、Terminal-Bench 2.1、FrontierSWE、SWE Marathon、PostTrainBench、MLS Bench Lite、Kimi Code Bench 2.0（评测地图梳理）
- K3 的结果: 引用官方口径：DeepSWE Kimi Code 组合 67.5、统一 mini-SWE-agent 框架 67.3；ProgramBench 原始隐藏测试通过率 77.8；Terminal-Bench 2.1 88.3；FrontierSWE 支配率 81.2；SWE Marathon 42.0；PostTrainBench 36.6；MLS Bench Lite 48.3；Kimi Code Bench 2.0（内部）72.9
- 对比模型及结果: DeepSWE 统一框架下 GPT-5.6 Sol 约 73%，K3 的 67.3 大致处于 GPT-5.5 附近；Terminal-Bench 2.1 官方表中 GPT-5.6 Sol 88.8、两款 Claude 84.6
- 测试条件（Harness / 思考强度 / 上下文管理等）: 文章核心论点即条件不可比：K3 用 Kimi Code（max 思考强度、保留全部思考历史），其他模型分别用 Claude Code / Codex / Terminus / mini-SWE-agent，思考强度均为最大（GPT-5.5 用 "xhigh"）；SWE Marathon 为厂商自测；Kimi Code Bench 2.0 数据集与验证器未公开
- 是否官方自测: 否（第三方分析），但被分析的数字多为 Moonshot 自测
- 可疑评测条件差异: 混合 harness、混合思考强度、部分分数尚未出现在评测方公开榜单（FrontierSWE 支配率 81.2、Terminal-Bench 88.3 在 AA 独立榜单写作时仍显示 84.6 为最高公开结果）
- 能支持什么: 官方编程 benchmark 表存在系统性的可比性问题；DeepSWE 统一框架 67.3 是相对干净的证据，显示 K3 约在 GPT-5.5 水平、低于 GPT-5.6 Sol；K3 表现依赖 Kimi Code harness 与思考历史保留
- 不能证明什么: 不能证明 K3 在任何统一条件下强于或弱于某一特定模型；文章本身未独立重跑任何 benchmark
- 可信度: 高
- 限制说明: 属方法分析文章而非实测；其引用的官方数字需在官方一手材料中复核（由其他研究员覆盖）；"约 73%""大致处于 GPT-5.5 附近"为作者转述口径

### MED-02
- 能力类别: 局限与失败
- 具体主张: 真实开发任务复现翻车：让 K3 用 BAT 批处理脚本在 Windows 10 命令行写一个可玩、键盘可控、敌机可移动的 ASCII 版《小蜜蜂》游戏——免费版 K3 生成了整齐的游戏画面但键盘无法控制角色，多轮修改仍失败；升级到 699 元订阅版后连续尝试 5 次连画面都没有正常输出；同一道题 GPT-5.6 Codex 一次完成、程序可直接运行。文章同时确认 WebDev Arena 上 K3 以 1679 分全球第一，形成"排行榜第一 vs 真实开发翻车"的直接冲突。
- 证据等级: C
- 来源名称: Kimi K3登顶全球排行榜第一，但真实编程测试中表现不佳，引发AI应试能力与工作能力之辩
- 发布机构或作者: 虎嗅（huxiu.com），测试中视频作者为其朋友"童佟"
- 原始页面地址: https://www.huxiu.com/article/4875973.html
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（免费版 + 699 元订阅版，疑对应 Kimi.com 聊天产品，具体模型 ID/harness 未说明）；GPT-5.6 Codex
- Benchmark 或真实任务名称: 真实任务——BAT 批处理 ASCII《小蜜蜂》游戏（刻意选取训练数据稀少、无标准答案的偏门任务）；对照榜单 WebDev Arena
- K3 的结果: 失败。免费版：画面生成但键盘不可控，多轮修改失败；付费版：5 次尝试均未正常输出画面
- 对比模型及结果: GPT-5.6 Codex 一次完成、可直接运行（单次任务）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 未披露完整提示词与逐轮对话记录；产品形态为 Kimi 网页/App 聊天（免费版与 699 元订阅版），对照为 GPT-5.6 Codex（agent harness）。harness 与思考强度不对等（聊天产品 vs 编程 agent）
- 是否官方自测: 否
- 可疑评测条件差异: K3 在聊天产品中测试、GPT-5.6 在 Codex agent 中测试，harness 严重不对等；单任务、单次尝试（付费版 5 次），无统计意义；测试者非程序员视角的媒体转述（虎嗅作者转述朋友视频）
- 能支持什么: 存在至少一个公开记录的真实任务上 K3 聊天产品版失败而 Codex 成功的案例；"跑分第一不等于真实任务第一"有具体实例；偏门低污染任务上 K3 可能暴露短板
- 不能证明什么: 不能证明 Codex 整体强于 K3；不能证明 K3 在 Kimi Code harness 下同样失败；单一任务无法外推
- 可信度: 中
- 限制说明: 完整提示词、逐轮修改记录、付费版 5 次失败的具体输出均未随文公开；原始视频未独立核验；作者本人也声明"不能因此否定 K3 整体能力"

### MED-03
- 能力类别: 推理与指令遵循
- 具体主张: 开发者可复现的单提示词实测：经 OpenRouter 调用 kimi-k3 生成"骑自行车的鹈鹕 SVG"，消耗 95 input tokens + 16,658 output tokens（其中 13,241 为 reasoning tokens），单条提示成本 25 美分——K3 发布时只有 max 一档思考强度，简单任务也会产生大量推理 token，成本高；另发现"hi"计入 86 tokens，推测存在约 85 token 的隐藏系统提示；图像输入理解（为自己生成的 SVG 写 alt text）质量很好，仅 0.6 美分。
- 证据等级: C
- 来源名称: Kimi K3, and what we can still learn from the pelican benchmark
- 发布机构或作者: Simon Willison（simonwillison.net，Django 联创、独立开发者）
- 原始页面地址: https://simonwillison.net/2026/Jul/16/kimi-k3/
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（经 OpenRouter 的 `openrouter/moonshotai/kimi-k3`，reasoning_effort=max 唯一档位）
- Benchmark 或真实任务名称: 自选固定探针任务"Generate an SVG of a pelican riding a bicycle"（其个人 21 个月历史的 pelican benchmark）+ 图像描述任务
- K3 的结果: 成功生成有效 SVG；95 input / 16,658 output tokens（13,241 reasoning + 3,417 回答），成本 $0.25；图像 alt text 描述准确详细，成本 $0.006
- 对比模型及结果: 未直接对比其他模型本次输出；指出 GPT-5.6 和 Claude Fable 5 的"鹈鹕"已被 GLM-5.2 超过，说明该探针与模型整体能力的相关性已断裂
- 测试条件（Harness / 思考强度 / 上下文管理等）: OpenRouter 代理至 Moonshot 官方 API；`llm` CLI + llm-openrouter 插件；reasoning_effort=max（发布时唯一档位）
- 是否官方自测: 否
- 可疑评测条件差异: OpenRouter 渠道与官方直连可能存在计费/路由差异；"85 token 隐藏系统提示"为推测，模型拒绝泄露
- 能支持什么: K3 在 max-only 思考强度下简单任务成本高（一条一句话提示 $0.25）；reasoning token 占比极高（约 80%）；视觉输入（图像描述）能力可实际使用且便宜；K3 经 OpenRouter 可正常调用
- 不能证明什么: 单提示词探针不能衡量 agentic 工具调用与长程能力（作者本人明确声明"不要用鹈鹕比较模型"）；不能证明官方直连 API 的 token 计数相同
- 可信度: 高
- 限制说明: 转录全文公开、命令可复现，但 SVG 质量评价为主观；成本数字依赖 OpenRouter 计费口径

### MED-04
- 能力类别: Agent工具调用
- 具体主张: 对官方 benchmark 的三项具体可比性批评被公开记录：①ProgramBench 作者 Ofir Press 指出 Moonshot 使用了他们"不推荐"的指标——平均实现百分比（部分分）而非"完全可运行程序数"，会夸大实用性；②Bindu Reddy 质疑 K3 的 benchmark 故事需在 LiveBench 等隐藏/防污染评测上验证，且"思考时间过长"会使真实成本更差；③社区指出官方表混合 Kimi Code/Claude Code/Codex 等不同 harness；另有人质疑 Arena 用户偏好 Three.js/3D 小游戏，可能使擅长生成炫目网页游戏的模型得分虚高。
- 证据等级: C
- 来源名称: [AINews] Kimi K3 2.8T-A50B: the largest open model ever released; Opus 4.8-class at Sonnet 5 pricing
- 发布机构或作者: Latent Space（latent.space，AINews 栏目，聚合 12 个 subreddit、544 个 Twitter 账号并标注来源）
- 原始页面地址: https://www.latent.space/p/ainews-kimi-k3-28t-a50b-the-largest
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: ProgramBench（指标口径争议）、LiveBench（污染质疑）、Arena 系列（分布偏质疑疑）
- K3 的结果: 官方 ProgramBench 原始测试通过率 77.8（被质疑口径）；Arena Frontend Code 1679 第一（被质疑任务分布偏好）
- 对比模型及结果: 不涉及具体对比数字
- 测试条件（Harness / 思考强度 / 上下文管理等）: 批评对象即官方表的条件：混合 harness、最大思考强度、厂商自选指标口径
- 是否官方自测: 否（批评者含 benchmark 作者本人）
- 可疑评测条件差异: ProgramBench 部分分 vs 完整解决率；Arena 人工偏好对"视觉炫目"的系统性偏好；benchmark 训练污染风险未排除
- 能支持什么: 官方 ProgramBench 77.8 的口径问题有 benchmark 作者本人背书；对 Arena 与公开 benchmark 的污染/分布批评在发布首日即存在且来源可查
- 不能证明什么: 不能证明 K3 确实针对 benchmark 做了定向优化（批评者仅提出风险）；不能给出 K3 在推荐口径下的真实分数
- 可信度: 中
- 限制说明: AINews 为社媒聚合，单条批评的原始推文未逐条打开核验；Ofir Press 的批评内容与 nxcode 指南"77.8 是原始通过率而非完整解决率"的解读相互印证

### MED-05
- 能力类别: 产品能力
- 具体主张: 发布首日的真实使用体验与运行数据汇总（均标注来源）：实测输出速度约 26-28 tok/s（OpenRouter 经 Moonshot API，两位独立观察者），慢于 Opus，有人猜测投机解码尚未启用；Ethan Mollick 上手评价"非常好的开放权重模型，但不是 Sol Max 或 Fable 级别"；用户 nrehiew 称 K3 智能强但慢、有时"过度检查"（over-checks），在审美/品味上仍落后 Claude；Artificial Analysis 数据：智能指数 57、每任务成本 $0.94（GPT-5.6 Sol $1.04、Opus 4.8 $1.80）、整套指数消耗 1.32 亿输出 token（比 K2.6 的 1.66 亿少 21%）、AA-Omniscience 准确率 46%（K2.6 为 33%）但幻觉率恶化至 51%（K2.6 为 39%）。
- 证据等级: C
- 来源名称: [AINews] Kimi K3 2.8T-A50B（同上 Latent Space 聚合）
- 发布机构或作者: Latent Space；原始来源：@scaling01、@nrehiew_、@emollick、@ArtificialAnlys
- 原始页面地址: https://www.latent.space/p/ainews-kimi-k3-28t-a50b-the-largest
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（OpenRouter/官方 API）；对比 K2.6、Opus 4.8、GPT-5.6 Sol、Fable 5
- Benchmark 或真实任务名称: AA Intelligence Index、AA-Omniscience；真实使用速度观察
- K3 的结果: 速度 26-28 tok/s（用户实测）；AA 指数 57；$0.94/任务；1.32 亿输出 token；Omniscience 准确率 46%/幻觉率 51%
- 对比模型及结果: K2.6 输出 1.66 亿 token、Omniscience 准确率 33%/幻觉率 39%；GPT-5.6 Sol $1.04/任务；Opus 4.8 $1.80/任务
- 测试条件（Harness / 思考强度 / 上下文管理等）: 用户测速走 OpenRouter→Moonshot API；AA 数据为其测试供应商配置；Mollick 与 nrehiew 为产品内上手体验，条件未详述
- 是否官方自测: 否
- 可疑评测条件差异: 用户实测 26-28 tok/s 与 AA 官方测得 62 tok/s 存在约 2 倍差距，可能原因：供应商/路由不同、投机解码未启用、测量时段负载不同（发布首日）
- 能支持什么: K3 发布首日体验层一致画像是"能力强但慢、思考量大、成本高"；幻觉率较 K2.6 恶化有独立数据来源；每任务成本与 GPT-5.6 Sol 相当
- 不能证明什么: 26-28 tok/s 不能代表官方直连 API 或后续优化的速度；Mollick/nrehiew 印象为定性评价非系统评测
- 可信度: 中
- 限制说明: 聚合来源，个体观察样本小；AA 数字为转述，需与 AA 原始页面核对（属其他研究员范围）；幻觉率"恶化"的测量口径（Omniscience 特定设计）需阅读原文确认

### MED-06
- 能力类别: 深度研究与知识工作
- 具体主张: 媒体编辑亲自用四个固定工作负载实测 K3（Kimi App、Playground、API）：①Agentic 网络研究——重建 4 个 AI 模型 2026 年价格史并附一手来源引用，12 个数据点对 11 个，1 处把传闻当实锤；GPT-5.6 Sol 同任务更快但更浅；②编程对比 K2.7 Code——异步竞态 bug K3 一次定位根因（K2.7 Code 需 3 次提示），但常规工单两者都成功且 K2.7 成本约为 K3 的 1/4；③65 万 token 真实仓库+文档中做依赖升级计划，早/中/晚段检索准确，仅漏 1 个 50 万 token 之后的引用；④6 分钟产品演示视频生成带时间戳的功能清单，16 个功能抓到 14 个，后半段 timestamps 漂移数秒。总评：web agent 9/10、coding 8/10、video 7.5/10。
- 证据等级: C
- 来源名称: Kimi K3 Review: Benchmarks, Pricing, and K2 Comparison
- 发布机构或作者: Build Fast with AI（buildfastwithai.com，作者 Satvik）
- 原始页面地址: https://www.buildfastwithai.com/blogs/kimi-k3-review
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（App/Playground/API）；对比 K2.7 Code、GPT-5.6 Sol、Claude Fable 5、Muse Spark 1.1、Gemini 3.1 Pro
- Benchmark 或真实任务名称: 四个自选真实任务（跨模型复用的固定工作负载）：价格史研究、竞态 bug 调试、65 万 token 依赖升级计划、视频功能清单
- K3 的结果: 研究 11/12 数据点正确；难题一次定位根因；65 万 token 检索仅漏 1 处引用；视频 14/16 功能
- 对比模型及结果: GPT-5.6 Sol 研究更快更浅、长上下文表现接近；K2.7 Code 常规任务成本约 1/4；Fable 5 调试出 1 个 K3 绕过的边界情况；视频理解落后 Gemini 3.1 Pro；Muse Spark 1.1 同长上下文测试表现更差
- 测试条件（Harness / 思考强度 / 上下文管理等）: Kimi App、Playground、API 三渠道；工作负载与其历史评测文章固定复用；未披露逐条提示词与原始轨迹（称改编 harness 收录于其 gen-ai-experiments 仓库）
- 是否官方自测: 否
- 可疑评测条件差异: 未给出 K3 与对照模型的逐任务 token/费用明细（仅"约 1/4"）；四任务样本小；视频测试单一
- 能支持什么: K3 长上下文检索在 65 万 token 真实材料上基本可用；Agentic 研究质量高但存在把传闻当事实的失败模式；K3 适合"最难 20%"任务、K2.7 Code 适合走量的分层用法有实测支持；视频理解可用但不完善
- 不能证明什么: 四任务不能代表统计显著的能力排序；成本对比无精确数字；"Opus 4.7+ 社区评价"为二手印象
- 可信度: 中
- 限制说明: 作者称在"发布窗口期"测试，样本与过程披露有限；文中引用的 BrowseComp 91.2%、GPQA 93.5%、AA Elo 1547 等为官方/AA 转述，非其自测

### MED-07
- 能力类别: 视觉理解
- 具体主张: Ethan Mollick（沃顿教授）公开其固定 shader 探针测试结果：要求 K3 生成可在 twigl.app 运行的"暴风雨海面上无尽延展的新哥特式塔楼之城" shader，K3 生成代码忠实呈现了复杂视觉要求；Mollick 评价 K3 是非常好的开放权重模型，但可能未达到（Claude）Fable / GPT-5.6 Sol Max 级别。
- 证据等级: C
- 来源名称: Ethan Mollick 的 Kimi K3 shader 生成测试（经 latent.space 引用与韩语转述页记录）
- 发布机构或作者: Ethan Mollick（@emollick）；转述：Latent Space AINews、promppy.com（韩语，注明 AI 摘要可能不准确）
- 原始页面地址: https://www.promppy.com/item/117796 （转述页，内含原帖链接）；latent.space 引用见 MED-05
- 发布日期: 2026-07-16（原帖）/ 2026-07-17（转述）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3；隐含对比 Claude Fable 5、GPT-5.6 Sol Max
- Benchmark 或真实任务名称: Mollick 个人固定 shader 生成探针（twigl.app 可执行验证）
- K3 的结果: 成功——生成的 shader 代码可运行且忠实呈现复杂视觉要求
- 对比模型及结果: 定性："不及 Sol Max / Fable 级别"（未给出同任务逐模型对比数据）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 未披露（疑为 Kimi 聊天产品或 API 直测）；twigl.app 提供可执行验证环境
- 是否官方自测: 否
- 可疑评测条件差异: 无（单探针、结果可在 twigl.app 复现）
- 能支持什么: K3 在"视觉描述→可执行图形代码"任务上有可检查的成功案例；一线独立观察者对其定位是"开放权重中顶尖、但未达最强闭源"
- 不能证明什么: 单探针成功不能外推整体前端/图形能力排序；韩语转述页为 AI 摘要，细节（如具体模型名表述）需以原帖为准
- 可信度: 中
- 限制说明: 原帖（X/Twitter）全文未直接打开，依赖两处转述；转述页明确标注"AI 摘要，可能不准确"

### MED-08
- 能力类别: 产品能力
- 具体主张: 国内用户网页版实测复现"鹈鹕 SVG"探针：生成耗时约 20 分钟，速度明显慢，且效果疑似不如内测用户展示的版本——作者猜测网页版 K3 可能"不够满血"（存在限制）。同文记录 K3 发布方式异常低调：无发布会、无通稿，用户先在 Arena 排行榜发现匿名代号"Kivine"分数直逼 Claude Fable 5 后才发现 K3 上线。
- 证据等级: D
- 来源名称: 国产第一个Fable级性能大模型 Kimi K3发布：1M上下文（快科技 7 月 16 日 Blog 版资讯）
- 发布机构或作者: 快科技（news.mydrivers.com）
- 原始页面地址: https://news.mydrivers.com/blog/20260716.htm
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（Kimi 网页版）
- Benchmark 或真实任务名称: 鹈鹕 SVG 生成探针（社区流行的非正式测试）
- K3 的结果: 成功生成 SVG 但耗时约 20 分钟，效果"好像比网上内测的略差"
- 对比模型及结果: 与内测用户展示版本的主观对比（疑似更差）；无其他模型对照
- 测试条件（Harness / 思考强度 / 上下文管理等）: Kimi 网页版（免费/付费档位未说明）；单次尝试
- 是否官方自测: 否
- 可疑评测条件差异: 网页版产品可能有隐藏限制（作者自述"可能不够满血"为猜测，未验证）；发布首日服务负载可能极高
- 能支持什么: 存在"网页版体验慢（20 分钟/单 SVG）且质量疑似受限"的用户侧记录；K3 上线采用匿名代号先入榜的发布策略有第三方记录
- 不能证明什么: 不能证明网页版与 API 版存在系统性质量差异；"不够满血"纯属猜测；20 分钟耗时不代表稳态速度
- 可信度: 低
- 限制说明: 无完整提示词、无截图核验过程、单次观察；媒体快讯体裁，细节少

### MED-09
- 能力类别: 长程编程
- 具体主张: 国际一线科技媒体报道并对官方演示明确标注证据属性：K3 在 48 小时连续自主运行中用开源 EDA 工具完成 4 mm² 芯片完整设计流程（100MHz 时序收敛）——报道明确注明这是"company-staged demo, not an independent result"（公司摆拍的演示，非独立结果）；并报道权重将于 7 月 27 日发布、API 兼容 OpenAI SDK、定价 $3/$15/$0.30、8 月 12 日前充值返利最高 30%。
- 证据等级: C
- 来源名称: China's Moonshot AI releases Kimi K3, the largest open-source model ever, rivaling top U.S. systems
- 发布机构或作者: VentureBeat
- 原始页面地址: https://venturebeat.com/technology/chinas-moonshot-ai-releases-kimi-k3-the-largest-open-source-model-ever-rivaling-top-u-s-systems
- 发布日期: 2026-07-16（检索页显示 2026-07-17 有更新）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 官方 48 小时芯片设计概念验证（媒体转述）
- K3 的结果: 官方称完成 4 mm² 芯片构建/优化/验证、100MHz 时序收敛（媒体注明为官方演示）
- 对比模型及结果: 无
- 测试条件（Harness / 思考强度 / 上下文管理等）: 官方演示条件未公开；媒体无法独立核验
- 是否官方自测: 被报道的内容是（官方演示）；报道行为本身不是
- 可疑评测条件差异: 官方长程演示无任何第三方可检查轨迹
- 能支持什么: 主流媒体在转述官方演示时已开始主动标注"非独立结果"，说明该演示的证据等级争议是公开可见的；定价与发布细节与官方一致
- 不能证明什么: 不能为芯片设计演示本身的能力主张背书
- 可信度: 中
- 限制说明: 综合报道非实测；文中 Moonshot 融资/估值信息（$4.3B→寻求 $5B）属背景，未经独立核验

### MED-10
- 能力类别: 长程编程
- 具体主张: 第三方榜单追踪站汇总两家独立评测机构数据并指出口径差异：Artificial Analysis 对 K3 的独立评测为智能指数 57.11、Coding Index 76.24、Agentic Index 50.07，输出速度 62 tok/s、首 token 延迟 1.99s，GDPval-AA 1668 Elo（K2.6 为 1190），AA-Briefcase 1547（比 Moonshot 发布快照低 1 分），AutomationBench-AA 52.7 居该榜第一；另一家机构 Vals 的独立评测（Vals Index v1.2）为总分 74.7，其托管版 Terminal-Bench 2.1 测得 80.899、CorpFin v2 71.562、MedCode 48.884。
- 证据等级: B
- 来源名称: Kimi K3's Official Benchmark Table（BenchLM 发布日追踪帖）
- 发布机构或作者: BenchLM（benchlm.ai，第三方 benchmark 追踪站；原始数据方：Artificial Analysis、Vals）
- 原始页面地址: https://benchlm.ai/blog/posts/kimi-3-release-data-coming-soon
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3；对比 K2.6、Opus 4.8、GPT-5.5、Fable 5、GPT-5.6 Sol
- Benchmark 或真实任务名称: AA Intelligence Index v4 / Coding Index / Agentic Index、GDPval-AA、AA-Briefcase、AutomationBench-AA；Vals Index v1.2、Vals 托管 Terminal-Bench 2.1、CorpFin v2、MedCode
- K3 的结果: AA 指数 57.11；62 tok/s、TTFT 1.99s；GDPval-AA 1668；Briefcase 1547；AutomationBench 52.7（第一）；Vals 74.7；Vals 托管 Terminal-Bench 2.1 仅 80.899
- 对比模型及结果: AA 称 K3 智能接近 Opus 4.8 与 GPT-5.5、落后 Fable 5 与 GPT-5.6 Sol；GDPval-AA K2.6 为 1190
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 与 Vals 各自独立 pipeline；BenchLM 注明 Vals 的 Terminal-Bench 为"hosted 视图"（托管变体），与 Moonshot 自测口径不同
- 是否官方自测: 否
- 可疑评测条件差异: Vals 托管 Terminal-Bench 2.1 的 80.899 与 Moonshot 自报 88.3 相差约 7.4 分——harness（Vals 托管环境 vs Kimi Code）与任务变体不同是主要嫌疑；AA-Briefcase 1547 比官方快照低 1 分（快照时间差）
- 能支持什么: K3 已有两家独立机构的评测数据且方向一致（前沿梯队、agentic 项强）；官方 Terminal-Bench 88.3 与独立托管复测 80.9 存在显著差距，是"harness 影响分数"的具体量化案例
- 不能证明什么: Vals 托管变体与官方 Terminal-Bench 2.1 的任务集是否完全一致需查 Vals 原文；62 tok/s 仅为 AA 所测供应商配置
- 可信度: 中
- 限制说明: BenchLM 为聚合转述站，自身不执行评测；AA/Vals 原始页面未在本角色范围内逐一打开；部分数字（如 57.11 vs 媒体普遍写的 57）存在小数位口径差

### MED-11
- 能力类别: 产品能力
- 具体主张: 技术社区深度文章梳理能力边界与官方态度：据 AA 独立评测和官方数据，K3 在 14 项测试中击败 GPT-5.6 Sol 11 项、全面击败 Opus 4.8，Frontend Code Arena 以 1679 分登顶（超越 Claude Fable 5），但综合智能指数 57 仍落后 Fable 5 与 GPT-5.6 Sol；月之暗面官方在发布博客中"坦言整体表现仍落后最强闭源系统"；默认思考强度为 max（后续增加 low/high 档）；官方称 K3 相比 K2 整体扩展效率提升约 2.5 倍。
- 证据等级: C
- 来源名称: Kimi K3 正式发布：2.8 万亿参数全球最大开源模型，差距到底还有多少
- 发布机构或作者: SegmentFault 思否（segmentfault.com）
- 原始页面地址: https://segmentfault.com/a/1190000048036122
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3；对比 GPT-5.6 Sol、Opus 4.8、Fable 5
- Benchmark 或真实任务名称: AA 14 项测试组合、Frontend Code Arena、AA 综合智能指数（转述）
- K3 的结果: 14 项中 11 项胜 GPT-5.6 Sol；Frontend Arena 1679 第一；综合指数 57（第四）
- 对比模型及结果: 全面击败 Opus 4.8；落后 Fable 5、GPT-5.6 Sol
- 测试条件（Harness / 思考强度 / 上下文管理等）: 转述 AA 与官方口径；指出默认 max 思考强度
- 是否官方自测: 否（媒体转述官方+AA）
- 可疑评测条件差异: "11/14 胜 GPT-5.6 Sol"为社区聚合口径，latent.space 明确提醒该类说法"取决于 benchmark 集与具体方法，应谨慎对待"
- 能支持什么: "官方自认落后 Fable 5/GPT-5.6 Sol"这一事实被多家中文技术媒体一致记录；能力版图（前端强、综合第四）的中文媒体共识形成
- 不能证明什么: 不能证明 14 项测试的具体构成与口径；媒体文章自身无实测
- 可信度: 中
- 限制说明: 聚合写作，无一手测试；"11/14"与 latent.space 记录（"beats GPT-5.6 Sol on 11 of 14"为社区聚合、应谨慎）互相印证其非官方口径

### MED-12
- 能力类别: 局限与失败
- 具体主张: 媒体报道突出官方自我定位的"落差"：K3 在 GDPval-AA v2 上以 1687 分位列第三（次于 Claude Fable 5 Max 与 GPT-5.6 Sol Max）；月之暗面官方坦承 K3 整体表现仍落后最强闭源模型 Claude Fable 5 和 GPT-5.6 Sol，"但稳定超过其他所有模型"；GPU 内核优化测试中（各模型独立 GPU 沙箱、最多 24 小时、4 个内核任务）K3 接近 Fable 5、明显领先 Opus 4.8/GPT-5.6 Sol/GPT-5.5。
- 证据等级: C
- 来源名称: Kimi K3 震撼登场：2.8万亿参数全球最大开源模型，编程能力登顶世界第一
- 发布机构或作者: 网易号（163.com）科技自媒体
- 原始页面地址: https://www.163.com/dy/article/L21B67O005445SO5.html
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3；对比 Fable 5 Max、GPT-5.6 Sol Max、Opus 4.8、GPT-5.5
- Benchmark 或真实任务名称: GDPval-AA v2、官方 GPU 内核优化测试（转述）
- K3 的结果: GDPval-AA v2 1687（第三）；内核优化接近 Fable 5
- 对比模型及结果: Fable 5 Max、GPT-5.6 Sol Max 高于 K3（具体分值文中未列，latent.space 记录 GPT-5.6 Sol 为 1747.8）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 内核测试为官方设定（独立 GPU 沙箱、24 小时上限）；其余转述
- 是否官方自测: 转述的内容多为官方自测
- 可疑评测条件差异: GDPval-AA 1687（官方/媒体口径）与 AA 独立测得 1668（见 MED-10）相差 19 分——快照时间或运行批次不同；标题"编程能力登顶世界第一"与正文"官方坦承落后"自相矛盾，是标题党典型案例
- 能支持什么: "官方承认落后前二、领先其余"的定位在中文媒体形成一致记录；官方内核优化测试条件（24h/4 任务/独立沙箱）有媒体留存
- 不能证明什么: 内核优化结果无独立复现；GDPval 两个口径谁更新需查 AA 原页
- 可信度: 中
- 限制说明: 自媒体体裁、标题夸大（"登顶世界第一"与正文矛盾）；无一手实测

### MED-13
- 能力类别: 产品能力
- 具体主张: 极客公园快讯记录国内人民币定价与发布信息：Kimi 开放平台公示 K3（调用名 kimi-k3）按量计费——输入缓存命中每百万 token 2 元、缓存未命中 20 元、输出 100 元；并确认 Frontend Code Arena 1679 分超越 Claude Fable 5 居第一（来源标注 IT 之家）。
- 证据等级: C
- 来源名称: 极客早知道：Kimi 最强模型 K3 登场，Frontend Code Arena 跑分力压 Claude Fable 5 登顶
- 发布机构或作者: 极客公园（geekpark.net）
- 原始页面地址: https://www.geekpark.net/news/367409
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（kimi-k3）
- Benchmark 或真实任务名称: API 定价（产品事实）；Frontend Code Arena（转述）
- K3 的结果: 人民币定价：2 元（缓存命中）/20 元（未命中）/100 元（输出）每百万 token
- 对比模型及结果: 未列对比模型价格
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用（定价信息）
- 是否官方自测: 否（转述官方公示）
- 可疑评测条件差异: 人民币定价（20 元/M 输入）与美元定价（$3/M）按汇率大致吻合，但两个价目面向不同市场，需注意报价币种
- 能支持什么: K3 国内 API 人民币定价有媒体记录，与美元定价交叉一致；主要科技媒体发布日报均已覆盖 K3
- 不能证明什么: 不能证明实际计费中的缓存命中率或折扣执行细节
- 可信度: 中
- 限制说明: 快讯体裁，价格以官方页面为准；Arena 信息为二次转述（标注来源 IT 之家）

### MED-14
- 能力类别: 演进史
- 具体主张: 开发者社区记录 K3 的"静默上线"过程：7 月 16 日晚无发布会、无官博、无公众号通稿，用户先在 Arena.ai 排行榜发现匿名代号 Kivine 的模型分数直逼 Claude Fable 5，随后确认即 K3；上线时 Kimi Code 提供 K3 与 K2.7 Code 共 3 个模型 ID；文章明确提出质疑："跑分可以刷，Arena 可以投，但开发者手里的 IDE 不会骗人"，K3 的真实编程表现、定价策略、API 生态是三个待回答的问题。
- 证据等级: C
- 来源名称: Kimi K3悄悄上线：1M上下文、专攻编程，月之暗面的最强底牌亮了
- 发布机构或作者: 博客园转载（cnblogs.com/htai；原文另有 CSDN AI 编程社区版本）
- 原始页面地址: https://www.cnblogs.com/htai/p/21559329
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（上线首日）；K2.7 Code
- Benchmark 或真实任务名称: Arena.ai 匿名上榜（Kivine 代号）
- K3 的结果: 匿名代号 Kivine 在 Arena 分数"直逼 Claude Fable 5"（定性）
- 对比模型及结果: Claude Fable 5（接近对象）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 否
- 可疑评测条件差异: 匿名刷榜（silent launch）使早期 Arena 分数不含品牌偏见，但也无法对应具体模型快照版本
- 能支持什么: K3 的发布采用"先入榜、后官宣"策略，有当天社区记录；"跑分 vs IDE 实测"的怀疑论在发布当晚即出现
- 不能证明什么: "直逼 Fable 5"为定性描述，具体分差未记录；匿名期分数与公开后分数是否一致未验证
- 可信度: 中
- 限制说明: 自媒体快评，无实测；匿名代号信息未与 Arena 官方公告交叉核验

### MED-15
- 能力类别: 产品能力
- 具体主张: 基础设施媒体对"本地运行 K3"的现实核查：K3 活跃参数量官方未公布（媒体估计区间 40B-100B，技术报告随权重发布才会披露）；官方建议 64+ 加速卡超节点部署；权重承诺 7 月 27 日前发布、许可证未公布（K2.6 为修改版 MIT）；结论——2.8T 权重即便开放，自托管也只是资金雄厚团队的选项，"权重可下载≠自建更便宜"。同文记录 Simon Willison 指出 $3/$15 定价使 K3 成为"中国实验室发布过最贵的模型"、进入 Sonnet 档位，仍约为 Fable 5 定价（$10/$50）的三分之一。
- 证据等级: C
- 来源名称: Can You Run Kimi K3 Locally? The Honest Math on the New #1 Open Model
- 发布机构或作者: Modem Guides（modemguides.com）
- 原始页面地址: https://www.modemguides.com/blogs/ai-infrastructure/run-kimi-k3-locally-hardware-reality-check
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3；对比 K2.6（1T 总参/32B 活跃，修改版 MIT，权重已发布）
- Benchmark 或真实任务名称: 部署可行性分析（非 benchmark）
- K3 的结果: 活跃参数未公布；64+ 加速卡官方建议；许可证未公布
- 对比模型及结果: K2.6：1T 总参、32B 活跃、256K 上下文、修改版 MIT；Fable 5 定价 $10/$50（2026 年 6 月刊例）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 否
- 可疑评测条件差异: 活跃参数 40B-100B 为"press estimates"（媒体估计），latent.space 标题写 "2.8T-A50B"——活跃参数口径存在未证实的第三方推断
- 能支持什么: "K3 开放权重的实际可用性受制于未公布的活跃参数、许可证与极高的部署门槛"有系统的媒体分析；定价档位定位（Sonnet 级、Fable 的 1/3）有多源一致记录
- 不能证明什么: 活跃参数真实值；权重发布后的真实自托管成本
- 可信度: 中
- 限制说明: 分析性文章，核心未知量（活跃参数、许可证）只能标注未知；"40B-100B"区间不应作为事实引用

### MED-16
- 能力类别: 局限与失败
- 具体主张: 媒体综合报道中的两点批评性观察：①K3 发布首日出现"是否已上线"的信息混乱——7 月 16 日早些时候部分媒体仍称模型"将在数日内发布"，而 Moonshot 官方平台已上线 K3 quickstart（Playground 与 API 可用），felloai 将此归因于"错峰 rollout 与媒体跟进的时间差"；②felloai 明确建议："规格和价格已足够真实可据此行动，但'击败一切'的说法需要独立测试验证后再据此重构技术栈"，并建议在独立数字落地前关键编程任务保留 Opus 4.8 等已验证模型。
- 证据等级: C
- 来源名称: Kimi K3: Moonshot's 2.8T Open-Weight Model Explained
- 发布机构或作者: FelloAI（felloai.com）
- 原始页面地址: https://felloai.com/kimi-k3/
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3；对比 Opus 4.8、GPT-5.5、K2.6、Fable 5、GPT-5.6 Sol、GLM-5.2
- Benchmark 或真实任务名称: Frontend Code Arena（1679 vs Fable 5 1631、GPT-5.6 Sol 1618、GLM-5.2 1587）；AA 智能指数（57，189 个模型中第四）
- K3 的结果: 转述：Arena 1679 第一（7 个前端领域 6 个第一、游戏域第二）；AA 指数 57
- 对比模型及结果: Arena：Fable 5 1631、GPT-5.6 Sol 1618、GLM-5.2 1587；游戏域 Fable 5 仍领先
- 测试条件（Harness / 思考强度 / 上下文管理等）: 转述；记录了官方内核自优化案例细节（96 层、8192 维、15 小时迭代、283.6ms→114.4ms）
- 是否官方自测: 否（媒体），其引用案例为官方自测
- 可疑评测条件差异: 发布首日报道时间差导致"已上线/未上线"矛盾信息并存，引用 7 月 16 日早间报道需注意时效
- 能支持什么: "独立验证前不应采信全部官方说法"是多家媒体的明确编辑立场；Arena 各模型具体分值（1631/1618/1587）有媒体留存可与榜单核对
- 不能证明什么: felloai 自身无实测，其转述数字需与 Arena/AA 原页核对
- 可信度: 中
- 限制说明: 解释性文章；含 Fello 自家产品推广内容，立场需注意

### MED-17
- 能力类别: 产品能力
- 具体主张: 媒体综合考证发布的"开放"状态争议：截至 7 月 17 日，Artificial Analysis 因权重未公开而将 K3 标注为 proprietary；Moonshot 自称"首个开放 3T 级模型"并承诺 7 月 27 日前放出权重；OpenRouter 已上线 kimi-k3（1.05M 上下文、文本+图像输入、$3/$15）；nxcode 指南主张"严谨的判断应描述今天实际可用的形态（托管 API），并在权重发布后重新审查"。
- 证据等级: C
- 来源名称: Moonshot releases Kimi K3 with 2.8T parameters and July 27 weights
- 发布机构或作者: LinkLoot（linkloot.io）
- 原始页面地址: https://linkloot.io/blog/moonshot-kimi-k3-2-8t-july-27-weights
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（OpenRouter `moonshotai` provider）
- Benchmark 或真实任务名称: 不适用（可用性/定义争议）
- K3 的结果: OpenRouter 上下文窗口标称 1.05M tokens（高于官方 1M 口径）；AA 标为 proprietary
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 否
- 可疑评测条件差异: OpenRouter 标称 1.05M 上下文 vs 官方 1M——聚合商标称与实际截断策略可能不同；"开放模型"定义冲突（官方宣传 vs AA 分类）源于权重未发布的时间差
- 能支持什么: "K3 今天实际是托管专有服务、开放仅为承诺"这一状态有媒体明确记录；不同渠道上下文窗口标称值存在差异
- 不能证明什么: 权重是否如期发布、发布后许可证条款
- 可信度: 中
- 限制说明: 聚合文章；OpenRouter 标称值未在 OpenRouter 原页直接核验

---

## 冲突点汇总（跨条目）

1. **Terminal-Bench 2.1 口径冲突**：Moonshot 自报 88.3（Kimi Code harness，见 MED-01）vs Vals 独立托管复测 80.899（MED-10）vs AA 独立榜单写作时最高公开结果 84.6（MED-01）。可能原因：harness 不同（Kimi Code vs Vals 托管环境 vs Terminus/Claude Code/Codex）、任务变体与运行预算不同。
2. **输出速度冲突**：AA 测得 62 tok/s（MED-10）vs 用户 OpenRouter 实测 26-28 tok/s（MED-05）。可能原因：供应商/路由差异、投机解码未启用、发布首日负载。
3. **跑分 vs 真实体验冲突**：WebDev Arena 1679 全球第一（MED-02/11/16）vs BAT 小蜜蜂真实任务翻车（MED-02）。可能原因：Arena 偏好视觉炫目的网页生成（MED-04 记录的分布偏质疑疑）、真实任务考察"能跑起来"而非"看起来专业"、聊天产品 harness 限制。
4. **输出 token 量表述冲突**：nxcode 称 AA 测得 K3"输出量偏大（约 1.3 亿 vs 同档中位数约 6300 万）"（MED-01）vs AA 口径"比 K2.6 减少 21%（1.32 亿 vs 1.66 亿）"（MED-05）。两者不矛盾：相对同档前沿模型偏高、相对前代 K2.6 下降——引用时必须说明参照系。
5. **GDPval-AA 分数冲突**：官方/媒体口径 1687（MED-12）vs AA 独立口径 1668（MED-10）。可能原因：快照时间/运行批次不同。
6. **"开放"定义冲突**：Moonshot 自称"首个开放 3T 级模型" vs AA 标注 proprietary（MED-17）。原因：权重 7 月 27 日前才发布，当前实际形态为托管 API。
7. **活跃参数量**：官方未公布，媒体估计 40B-100B，latent.space 标题写 A50B（MED-15）——一律按"未验证"处理。
