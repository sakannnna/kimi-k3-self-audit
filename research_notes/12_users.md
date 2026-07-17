# 12_users.md — Kimi K3 真实用户反馈、失败案例与已知限制（前缀：USR）

## 研究范围说明

本文件由「用户反馈与失败案例研究员」角色编写，任务是收集 Kimi K3（2026-07-16/17 发布）的真实用户反馈、失败案例与已知限制。覆盖 Reddit（r/LocalLLaMA、r/kimi、r/singularity）、Hacker News、X、知乎、V2EX、即刻等平台。

**样本性质总体声明（重要）**：模型发布仅约 1 天（获取日期 2026-07-17），几乎所有用户反馈都是**首日印象（first-day impressions）**，不存在任何"深度使用数周"的样本。样本量参考：Hacker News 主帖（"Kimi K3: Open Frontier Intelligence"，story id 48935342）发布于 2026-07-16，约 1505 赞、903 条评论，是目前最大的公开讨论池；r/singularity 发布帖（"Chinese fable 5"）约 329 engagement。中文平台上，知乎相关问答页（question/2060635206651065501）与知乎专栏文章（p/2061195879932081066）抓取时被 403 拒绝，只能依据搜索摘要引用并在条目内注明；**即刻平台上未检索到任何与 Kimi K3 相关的有效讨论**（检索仅返回 OPPO K3 手机等同名噪音），如实记录为"未覆盖"；Reddit 原帖直接抓取失败（网络错误），Reddit 内容均经由二手转述获得并降级标注。

## 实际使用过的搜索关键词清单

1. `Kimi K3 用户评价 失败 bug`
2. `Kimi K3 Reddit LocalLLaMA`
3. `Kimi K3 Hacker News discussion`
4. `Kimi K3 知乎 体验 实测`
5. `Kimi K3 V2EX 讨论 营销 体验`
6. `Kimi K3 本地部署 显存 2TB VRAM LocalLLaMA`
7. `"Kimi K3 is now live" news.ycombinator.com`
8. `r/singularity "Chinese Fable 5 is here" Kimi K3 reddit`
9. `即刻 Kimi K3 讨论 OR 即刻 App Kimi K3`
10. `reddit r/kimi K3 "weekly quota" 6% per hour`
11. `Kimi K3 翻车 失败 实测 差 不稳定`（结果几乎全是同名商品噪音，未产生有效证据）

## 实际打开过的 URL 清单

成功打开并阅读全文/完整数据：
- https://simonwillison.net/2026/Jul/16/kimi-k3/ （Simon Willison 博客全文）
- https://www.gmicloud.ai/zh-tw/blog/kimi-k3-is-here-to-topple-gpt-and-claude-is-it-that-good （GMI Cloud 博客全文）
- https://www.eesel.ai/es/blog/kimi-k3-explicado （eesel AI 博客全文，含 HN 引文）
- https://www.webreactiva.com/blog/kimi-k3 （Web Reactiva 博客全文）
- https://www.163.com/dy/article/L21V9L7905199NPP.html （21世纪经济报道转载全文）
- https://aireiter.com/zh/blog/kimi-k3 （AIReiter 上手感全文）
- https://h89.cn/archives/655.html （h89.cn 博客全文）
- https://hn.algolia.com/api/v1/search?query=Kimi%20K3&tags=story （HN 官方 API，帖子列表）
- https://hn.algolia.com/api/v1/items/48935342 （HN 主帖评论树，原始数据约 39 万字符，读取了其中前 5 万字符）
- https://hn.algolia.com/api/v1/search?query=K3&tags=comment,story_48935342&hitsPerPage=50 （HN 主帖评论检索）
- https://vettedconsumer.com/kimi-k3-the-largest-open-model-ever-2-8t-params-and-why-almost-no-one-can-run-it-locally/ （Vetted Consumer 部署分析全文）
- https://learnku.com/articles/92795 （V2EX 帖 t/1227856 的全文转载）
- https://finance.sina.cn/stock/jdts/2026-07-17/detail-iniiaxny7406527.d.html （新浪财经/创业邦全文）
- https://generative-ai.review/2026/07/kimi-k3-rush-test-vs-claude-fable/ （Terry Lurie 定性对比测试全文，含完整提示词）

打开失败（如实记录）：
- https://www.zhihu.com/question/2060635206651065501/answer/2060813422292473104 （403）
- https://zhuanlan.zhihu.com/p/2061195879932081066 （403）
- https://old.reddit.com/r/LocalLLaMA/comments/1uy3a0q/kimi_k3_released_on_web_and_app/ （网络错误）

仅通过搜索结果摘要使用、未单独打开的来源（条目内已注明）：techtwitter.com（X 趋势存档，含 Ethan Mollick 推文）、llm-kb.com（Reddit 帖索引）、global.v2ex.co/t/1227326（V2EX 营销帖，搜索摘要含全部 5 条回复）、tophub.today（V2EX 热榜）、fortune.com、neura.market、digitalapplied.com。

---

### USR-01
- 能力类别: 局限与失败（推理 token 消耗失控 / 成本）
- 具体主张: Kimi K3 只有 "max" 一档思考强度，一句 10 个词的简单提示词消耗 13,241 个推理 token（总输出 16,658 token），单发成本 0.25 美元；且输入侧存在约 85 token 的隐藏系统提示（"hi" 计为 86 token），模型拒绝泄露其内容。
- 证据等级: C
- 来源名称: "Kimi K3, and what we can still learn from the pelican benchmark"，Simon Willison's Weblog
- 发布机构或作者: Simon Willison（知名独立开发者、Datasette/llm 作者）
- 原始页面地址: https://simonwillison.net/2026/Jul/16/kimi-k3/
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（经 OpenRouter 的 moonshotai/kimi-k3）
- Benchmark 或真实任务名称: Pelican benchmark（"Generate an SVG of a pelican riding a bicycle" 单提示词测试）+ 图像理解（alt text 生成）
- K3 的结果: 95 input tokens / 16,658 output tokens（其中 13,241 为 reasoning），成本 $0.25；SVG 有效且较 Kimi 2.5 明显进步；视觉 alt text 质量"非常好"（0.6 美分）
- 对比模型及结果: OpenAI tokenizer 对同一提示计 10 token；Anthropic Opus 4.6 计 10、Opus 4.7 计 30、Sonnet 5/Fable 5 计 25；K3 计 95
- 测试条件（Harness / 思考强度 / 上下文管理等）: llm CLI + llm-openrouter 插件，经 OpenRouter 走官方 API；reasoning_effort 仅 "max" 可选
- 是否官方自测: 否
- 可疑评测条件差异: 经 OpenRouter 代理而非直连官方 API，可能多一层系统提示注入；作者自己强调 pelican 不是能力基准，只是"hello world + 成本探针"
- 能支持什么: K3 当前思考强度不可调、推理 token 消耗大、简单任务成本显著高于预期；存在未公开的输入侧 token 开销
- 不能证明什么: 不能证明 K3 在真实长程任务中的性价比；单发玩具任务的成本不能外推到 agentic 工作流
- 可信度: 高
- 限制说明: 样本性质为首日单次实验；作者明确声明该测试与模型真实能力相关性已"基本脱钩"。数字为作者实测并公开 transcript，可复核。

### USR-02
- 能力类别: 产品能力（社区首日反应样本池总览）
- 具体主张: Hacker News 主帖 "Kimi K3: Open Frontier Intelligence" 在发布首日获得约 1505 赞、903 条评论，成为目前最大的公开讨论池；评论分布明显两极：赞叹开放权重达到 Fable 级 vs 抱怨价格高、token 效率低、会员配额困惑。
- 证据等级: C
- 来源名称: Hacker News 主帖及评论树（经 HN Algolia 官方 API 读取）
- 发布机构或作者: Hacker News 用户 vincent_s 发帖，903 条评论为众多用户
- 原始页面地址: https://news.ycombinator.com/item?id=48935342 （数据经 https://hn.algolia.com/api/v1/items/48935342 读取）
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（kimi-k3）
- Benchmark 或真实任务名称: 不适用（社区讨论池）
- K3 的结果: 不适用
- 对比模型及结果: 评论中频繁对比 Fable 5、GPT-5.6 Sol、Opus 4.8、GLM-5.2、DeepSeek V4 Pro
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 否
- 可疑评测条件差异: 评论者使用的入口不一（官方 API / OpenRouter / Kimi Code / 免费层），思考强度均为 max，任务类型差异极大
- 能支持什么: K3 发布在英文开发者社区引发顶级热度（首日 900+ 评论）；支持/反面意见都大量存在，不存在社区共识"碾压"或"翻车"
- 不能证明什么: 赞数/评论数不能证明模型质量；HN 人群偏向英文独立开发者，不能代表企业用户或中文用户
- 可信度: 高（作为讨论池存在性与规模的证据）
- 限制说明: 样本性质为首日（<24h）讨论快照；评论树原始数据约 39 万字符，本研究读取了约前 5 万字符及定向检索，个别高赞支线可能遗漏。

### USR-03
- 能力类别: 产品能力（正面真实使用案例·首日印象）
- 具体主张: HN 用户 InsideOutSanta 使用数小时后表示"我认为这是个惊人的模型，盲测中我不确定能区分它和 Fable"；且 $100 Kimi Coding 计划的配额与他主要用 Fable 时 $200 Anthropic 计划的配额"大致相当"。
- 证据等级: C
- 来源名称: HN 主帖评论（评论 id 48939172、48939912）
- 发布机构或作者: Hacker News 用户 InsideOutSanta
- 原始页面地址: https://news.ycombinator.com/item?id=48939172 （经 https://hn.algolia.com/api/v1/items/48935342 读取原文）
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3；对比 Claude Fable 5、GLM-5.2
- Benchmark 或真实任务名称: 日常编程工作（未指明具体任务）
- K3 的结果: "amazing model... not sure I could tell the difference between this and Fable in a blind test"；另称 "K3 is in the same ballpark as Fable or Sol"
- 对比模型及结果: GLM-5.2 " noticeably below Opus 4.8 or GPT-5.5 in real-world usage"
- 测试条件（Harness / 思考强度 / 上下文管理等）: Kimi Coding 计划（$100 档），数小时使用
- 是否官方自测: 否
- 可疑评测条件差异: 订阅配额对比涉及 Anthropic 与 Kimi 两套不同的计费/限流机制，"大致相当"是主观感受非计量
- 能支持什么: 至少一位真实付费开发者在首日实际工作中感到 K3 接近 Fable 水平，且订阅性价比可接受
- 不能证明什么: 单用户数小时体验不能证明普遍结论；"盲测"是修辞而非正式双盲
- 可信度: 中
- 限制说明: 样本性质为首日印象；同一作者在帖内多次发言，立场明显偏正面，可能存在早期采用者偏好。

### USR-04
- 能力类别: 局限与失败（负面真实使用案例·复杂任务迷失）
- 具体主张: HN 用户 vidarh（自称 Kimi 最高档订阅用户）表示："K3 在我看来仍低于 Sonnet，甚至低于 4.5……2.7 在 Sonnet 和 Opus 毫无问题的任务上会彻底迷失（gets totally lost），K3 看起来依然如此。"
- 证据等级: C
- 来源名称: HN 主帖评论（评论 id 48941041）
- 发布机构或作者: Hacker News 用户 vidarh
- 原始页面地址: https://news.ycombinator.com/item?id=48941041 （经 https://hn.algolia.com/api/v1/search?query=K3&tags=comment,story_48935342 读取原文）
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（及 K2.7 的既往体验）；对比 Claude Sonnet（含 4.5）、Opus
- Benchmark 或真实任务名称: "远比普通应用复杂"的未指明任务
- K3 的结果: 数小时使用后"仍低于 Sonnet，甚至低于 4.5"
- 对比模型及结果: Sonnet/Opus 在其复杂任务上"毫无问题"
- 测试条件（Harness / 思考强度 / 上下文管理等）: 自称持有 Kimi 最高档订阅；使用数小时
- 是否官方自测: 否
- 可疑评测条件差异: 该用户自称任务复杂度远高于平均水平，可能触到 K3 弱项；与 USR-03 的正面评价直接冲突，可能原因：任务类型不同、Harness 不同（Kimi 产品内 vs API 工具链）、均为数小时浅样本
- 能支持什么: 存在首日真实用户在复杂任务上认为 K3 不如 Sonnet 档模型的反面证据
- 不能证明什么: 未给出可复现的任务与输出，无法验证"彻底迷失"的具体形态
- 可信度: 中
- 限制说明: 样本性质为首日数小时印象；用户自己也承认"很多用例中它可能比我看到的更好"。与 USR-03 构成同源（同帖）冲突样本，两边都应保留。

### USR-05
- 能力类别: 产品能力（正面案例·推理轨迹透明性）
- 具体主张: HN 用户 ImageXav（自称 Fable 重度用户）称赞 K3 暴露了完整推理轨迹："我几乎忘了能看到这些有多美好……能看到它所有奇怪的转弯，意味着我能更彻底地调试思路"；并称 K3 在他一个"没有任何 LLM 攻克过"的冷门课题上"第一眼看就走得很远"。
- 证据等级: C
- 来源名称: HN 主帖评论（评论 id 48939333）
- 发布机构或作者: Hacker News 用户 ImageXav
- 原始页面地址: https://news.ycombinator.com/item?id=48939333 （经 https://hn.algolia.com/api/v1/items/48935342 读取原文）
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3；对比 Claude Fable 5
- Benchmark 或真实任务名称: 未指明的"niche hobby horse"（冷门个人课题）
- K3 的结果: 首日试用中在该冷门课题上"似乎走得很远"，表示将继续测试
- 对比模型及结果: Fable 5 构建应用出色但"推理完全不透明"，用户因此不打算续订 Anthropic
- 测试条件（Harness / 思考强度 / 上下文管理等）: 未说明，首日数小时
- 是否官方自测: 否
- 可疑评测条件差异: 该用户对 Anthropic 隐藏推理轨迹有强烈不满，评价可能受"透明性偏好"放大
- 能支持什么: K3 推理轨迹可见对部分开发者是实际工作流优势；存在个案称其在冷门难题上有进展
- 不能证明什么: "走得很远"无 checkpoint、无结果物，不能证明最终成功
- 可信度: 中
- 限制说明: 样本性质为首日印象+情绪正面；冷门课题内容未披露，无法复核。

### USR-06
- 能力类别: 局限与失败（配额/成本消耗过快）
- 具体主张: Reddit r/kimi 上首批详细上手帖之一称："The Kimi K3 is good... but it's not that much better than the Kimi K2.7"，并指出在持续负载下"每小时消耗约 6% 的周配额"（consumes about 6% of the weekly quota per hour）。
- 证据等级: C
- 来源名称: GMI Cloud 博客 "Kimi K3: Can It Topple GPT and Claude?" 转述 r/kimi 帖
- 发布机构或作者: GMI Cloud（转述）；原作者为 r/kimi 匿名用户
- 原始页面地址: https://www.gmicloud.ai/zh-tw/blog/kimi-k3-is-here-to-topple-gpt-and-claude-is-it-that-good
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 vs Kimi K2.7
- Benchmark 或真实任务名称: 持续 agentic 负载（sustained load）
- K3 的结果: 持续使用每小时烧掉约 6% 周配额（折算约 17 小时重度使用即耗尽一周配额）
- 对比模型及结果: 相对 K2.7 提升"没有那么大"
- 测试条件（Harness / 思考强度 / 上下文管理等）: 未指明；持续 agentic 负载
- 是否官方自测: 否
- 可疑评测条件差异: 周配额制与 Kimi 按时间窗计量的产品之间的对应关系不明；与 USR-19（aireiter 4 小时仅耗约 15%）在配额体验上方向相反，可能原因：计划档位不同、K3 Max vs K3 Swarm Max、任务并发度不同
- 能支持什么: 至少一组早期用户报告配额消耗是规模化使用 K3 的现实约束
- 不能证明什么: 二手转述，原帖（Reddit）未能打开核实，无法确认测量口径；"6%"数字无法复核
- 可信度: 中
- 限制说明: 样本性质为首日印象的二手转述；GMI Cloud 是销售 K3 推理服务的厂商，存在选择性引用动机，但其引用方向（挑配额抱怨来警示）反而偏向谨慎。

### USR-07
- 能力类别: 局限与失败（输出风格：过度复杂/视觉野心 vs 稳健）
- 具体主张: 跟踪 K3 隐身代号 "Kivine"（LMArena 匿名模型）的测试者观察到：与 Claude Fable 5 的同提示词对比中，疑似 K3 的构建"追逐复杂度和视觉野心"（chased complexity and visual ambition），而 Fable 以更快、更干净稳健的结果取胜。
- 证据等级: C
- 来源名称: GMI Cloud 博客；搜狐《Kivine模型引发热议，Kimi-K3即将登场》报道同组对比
- 发布机构或作者: GMI Cloud（转述社区测试者）；搜狐自媒体（转述 X 用户对比）
- 原始页面地址: https://www.gmicloud.ai/zh-tw/blog/kimi-k3-is-here-to-topple-gpt-and-claude-is-it-that-good ；https://m.sohu.com/a/1051205371_122004016
- 发布日期: 2026-07-17 / 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: 疑似 Kimi K3（Kivine 隐身版）vs Claude Fable 5
- Benchmark 或真实任务名称: LMArena 同提示词前端/游戏生成任务（如"宇宙模拟系统"）
- K3 的结果: 结果"更狂野、更复杂、视觉野心更大"（含第一人称高速行星自转效果）
- 对比模型及结果: Fable 5 完成更快、操作手感更干净稳健
- 测试条件（Harness / 思考强度 / 上下文管理等）: LMArena 匿名对战界面，条件对双方一致
- 是否官方自测: 否
- 可疑评测条件差异: Kivine 是发布前的隐身构建，与正式版 K3 可能不同；"更快 vs 更复杂"是风格差异而非对错， Arena 投票者偏好可能奖励视觉冲击
- 能支持什么: K3 在同条件下的输出风格倾向"堆复杂度"，可能不符合需要"干净快速完成"的生产场景
- 不能证明什么: 不能证明正式版 K3 行为相同；单个提示词的观感对比
- 可信度: 中
- 限制说明: 样本性质为发布前隐身期观察；两个来源实际指向同一批社区观察，不算独立交叉验证。

### USR-08
- 能力类别: 局限与失败（Agent 行为：循环/反复）
- 具体主张: Ethan Mollick（沃顿教授、AI 领域高关注作者）在 X 发文："Kimi K3 seems really good, closest to the frontier yet, but also wow does the model/harness love to loop back over and over again over tasks..."（模型/框架热爱在任务上一遍又一遍地循环）。
- 证据等级: D
- 来源名称: X（Twitter）趋势存档 techtwitter.com 收录的 @emollick 推文
- 发布机构或作者: Ethan Mollick（@emollick）
- 原始页面地址: https://www.techtwitter.com/twitter-trending/2026-07-16 （原推 URL 未获得）
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 未披露（日常试用）
- K3 的结果: "最接近前沿"但任务执行中反复循环（loop back）
- 对比模型及结果: 未给出
- 测试条件（Harness / 思考强度 / 上下文管理等）: 未披露；他本人也说"model/harness"无法区分责任方
- 是否官方自测: 否
- 可疑评测条件差异: 循环可能来自模型、也可能来自 Agent Harness（如 Kimi Code 的框架），作者本人已指出此归因不明
- 能支持什么: 有影响力的早期试用者观察到 K3 存在任务循环倾向；与官方自述局限"模型过于主动可能导致非预期决策"（USR-12）方向一致
- 不能证明什么: 无提示词、无过程、无结果物，不能作为循环问题的确定性证据
- 可信度: 低
- 限制说明: 未验证社媒帖子（无完整过程），按 D 级收录；仅作为"值得跟踪的假设"，不得作为循环问题的唯一依据。另其同日还发推称"Frontendmaxxing is going to become the new sycophancy"，暗示前端炫技 demo 可能高估模型真实能力。

### USR-09
- 能力类别: 产品能力（社区情绪：营销质疑）
- 具体主张: V2EX 帖《Kimi K3 营销天花板？》及 5 条回复显示部分中文开发者认为 K3 发布前的预热（倒计时、泄露、充值活动页先上后撤）是"营销套路"；有回复称"感觉他们都给国内的博主都充值了不少"，另有回复猜测 K2.7 降智是为 K3 让路、卡点与 DeepSeek 同日发布。
- 证据等级: D
- 来源名称: V2EX 帖 t/1227326（经 global.v2ex.co 镜像）
- 发布机构或作者: V2EX 用户（楼主及 as9567585、chendy、wweir、jetsung 等 5 条回复）
- 原始页面地址: https://global.v2ex.co/t/1227326
- 发布日期: 2026-07-14/15（发布前）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（发布前预热期）
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 不适用
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 否
- 可疑评测条件差异: 不适用
- 能支持什么: 中文开发者社区存在对 K3 发布营销手段的怀疑情绪；"国内博主被充值"的说法在流传——阅读中文首发测评时需要警惕利益相关
- 不能证明什么: 完全没有关于模型能力的证据；帖子仅 5 条回复，样本极小；"充值""降智"均为猜测，无任何实据
- 可信度: 低
- 限制说明: 情绪/舆论证据，不是能力证据。发布前的"明天铁定不会发布"猜测已被事实证伪（7-16 如期发布），说明该帖猜测质量不高，引用时须谨慎。

### USR-10
- 能力类别: 产品能力（定价/会员分层抱怨）
- 具体主张: V2EX 帖《KIMI 的 K3 上线了，但开会员你也用不了满血的》：Kimi Code 中 K3 的 1M 上下文需 199 元/月（Allegretto）及以上，49 元档完全不可用 K3，99 元档只有 256K；Kimi 客户端更只有 699 元/月（Allegro）才能用 1M 上下文。API 定价 20 元/100 万输入、100 元/100 万输出、缓存 2 元/100 万：比 DeepSeek V4 输入贵 6.7 倍、输出贵 16.7 倍；比 GLM 输入贵 2.5 倍、输出贵 3.6 倍。
- 证据等级: C
- 来源名称: learnku.com 对 V2EX 帖 t/1227856 的全文转载
- 发布机构或作者: V2EX 用户"六月的风"（原帖）；Junwind 的个人博客转载
- 原始页面地址: https://learnku.com/articles/92795 （原帖 www.v2ex.com/t/1227856）
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（Kimi Code / Kimi 客户端 / API）
- Benchmark 或真实任务名称: 不适用（产品权益核查）
- K3 的结果: 不适用
- 对比模型及结果: DeepSeek V4、GLM 的 API 定价（按帖主口径）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 否
- 可疑评测条件差异: 价格倍数按帖主引用的对方定价计算，未逐一核实；人民币会员档（49/99/199/699 元）与英文页面美元档（$19/39/99/199，aireiter）并存，注意币别与档位命名（Andante/Moderato/Allegretto/Allegro）映射关系——aireiter 称 Allegretto $39 即有 1M，与 V2EX 帖"Kimi 客户端 699 元才有 1M"冲突，可能原因：Kimi Code 与 Kimi 客户端两条产品线权益不同、中外定价不同
- 能支持什么: K3 的 1M 上下文被设计成付费分层权益，低档会员"开会员也用不了满血"是属实的产品策略（官方文档 USR-11 佐证档位限制存在）
- 不能证明什么: 具体倍数价格对比未独立核实；"策略不透明"是帖主观点
- 可信度: 中
- 限制说明: 样本性质为首日用户核查（含截图，本研究未见截图原件）；档位限制的事实部分与官方文档一致，观点部分属用户情绪。

### USR-11
- 能力类别: 产品能力（官方文档承认的档位限制与用量异常）
- 具体主张: 官方 Kimi Code 文档确认：(1) Andante（免费/最低档）不支持 K3；Moderato 档 K3 限 256K，Allegretto 及以上才有 1M；超权限调用返回 401 错误；(2) "为什么换用新模型后用量上升"——切换到新模型后原有上下文缓存不再命中，需重新预填充（re-prefill），因此切换后短期内用量看起来更高，官方建议"使用新模型时开新会话"；(3) K3 的 reasoning 仅支持 max（low/high 后续支持）。
- 证据等级: A
- 来源名称: Kimi Code 官方文档 "Model Configuration"
- 发布机构或作者: Moonshot AI（官方文档）
- 原始页面地址: https://www.kimi.com/code/docs/en/kimi-code/models
- 发布日期: 2026-07（K3 发布时更新）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（k3）、Kimi K2.7 Code（kimi-for-coding / kimi-for-coding-highspeed）
- Benchmark 或真实任务名称: 不适用（产品文档）
- K3 的结果: 不适用
- 对比模型及结果: K2.7 Code 保留为 256K 的成熟 coding 选项；HighSpeed 版 6 倍速度、3 倍配额消耗
- 测试条件（Harness / 思考强度 / 上下文管理等）: 官方产品配置说明
- 是否官方自测: 是
- 可疑评测条件差异: 不适用
- 能支持什么: 档位限制（401 场景）、切换模型导致缓存失效/用量上升、仅 max 思考强度，均为官方确认的产品事实，佐证 USR-01（仅 max）与 USR-10（档位抱怨）的事实基础
- 不能证明什么: 文档不说明缓存失效造成的实际账单增幅；不解释为何按"权益不足"返回 401 而非更明确的错误码
- 可信度: 高
- 限制说明: 官方文档随时更新，条目描述以 2026-07-17 抓取版本为准；该页经 kimi_search 结果全文获取，内容与 HN 帖中用户引用的官方页面一致。

### USR-12
- 能力类别: 局限与失败（官方自述三项局限）
- 具体主张: 月之暗面在发布材料中自己列出 K3 三项局限：(1) 对历史思考内容敏感（sensitive to historical thinking content）；(2) 模型过于主动，可能导致非预期决策（overly proactive, may cause unintended decisions）；(3) 用户体验与 Claude Fable 5 和 GPT-5.6 Sol 仍存在差距。
- 证据等级: A
- 来源名称: 21世纪经济报道（经网易号转载）《48小时跑通芯片设计全流程，Kimi K3大模型获马斯克点赞》
- 发布机构或作者: 21世纪经济报道记者雷晨（转述月之暗面官方材料）
- 原始页面地址: https://www.163.com/dy/article/L21V9L7905199NPP.html
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 不适用（官方局限声明）
- K3 的结果: 不适用
- 对比模型及结果: 官方承认用户体验落后于 Fable 5 与 GPT-5.6 Sol
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: 不适用
- 能支持什么: "过度主动/非预期决策"是厂商自己承认的局限，与社区观察（USR-07 过度复杂、USR-08 循环）相互印证；"体验差距"是官方自己划定的天花板
- 不能证明什么: 三项局限为概括性描述，无量化、无案例、无复现路径；媒体转述未给出官方原文链接
- 可信度: 中
- 限制说明: A 级（官方一手信息的媒体转述）；未能直接抓到官方技术博客对应段落原文，措辞以记者转述为准。同文另报道：马斯克在相关评测报道评论区留言 "Impressive"——此仅为一句话评论，无测试过程，按 D 级信息处理，不构成能力证据。

### USR-13
- 能力类别: 局限与失败（部署门槛：本地几乎无法运行）
- 具体主张: 本地硬件媒体推算：即使最高配的 512GB Mac Studio M3 Ultra 也无法在任何量化档位下装下 K3——IQ2 极端量化约需 0.9–1.05TB 权重（Q4 约 1.6–1.7TB、Q8 约 2.8–3.0TB），外加 10–15% 运行时开销；8×H100（640GB）都不够，IQ2 至少需要 8×H200（1,128GB）级服务器，或 2–3 台 Mac Studio 组分布式集群（约 $20,000–30,000+）。
- 证据等级: C
- 来源名称: Vetted Consumer《Kimi K3: The Largest Open Model Ever (2.8T Params), and Why Almost No One Can Run It Locally》
- 发布机构或作者: Thomas Newkirk / Vetted Consumer
- 原始页面地址: https://vettedconsumer.com/kimi-k3-the-largest-open-model-ever-2-8t-params-and-why-almost-no-one-can-run-it-locally/
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（2.8T MoE，MXFP4 量化感知训练）
- Benchmark 或真实任务名称: 部署可行性推算（基于 K2 实测 GGUF 文件体积外推：K2 Q4≈587GB、Q8≈1.09TB）
- K3 的结果: RTX 5090 32GB/2-4×3090/Strix Halo 128GB/512GB Mac Studio/8×H100 均无法运行（任何量化）
- 对比模型及结果: 同站点 K2（1T）在 512GB Mac Studio 上 Q2 可舒适运行
- 测试条件（Harness / 思考强度 / 上下文管理等）: 纯体积推算，未实测（权重尚未发布）
- 是否官方自测: 否
- 可疑评测条件差异: 激活参数量未公布，无法推算解码速度；MXFP4 原生量化可能使实际发布文件小于按 16-bit 推算的体积——推算用的是保守口径
- 能支持什么: "开放权重"对绝大多数个人开发者不等于"可本地运行"；2.8T 规模把自托管门槛推高到集群/数据中心级
- 不能证明什么: 具体文件体积要等 7-27 权重发布后才能实测；未排除未来更激进社区量化（如 1.58bit 派生）改变结论
- 可信度: 中
- 限制说明: 推算方法透明（基于 K2 实测体积×2.8 并交叉验证字节公式），作者明确声明未实测；属于"方法可检查的第三方推算"，故定 C 而非 D。

### USR-14
- 能力类别: 局限与失败（部署门槛：官方建议 64 卡超节点）
- 具体主张: 媒体报道月之暗面建议至少采用包含 64 个加速器的超级节点来部署 K3；普通开发者很难在消费级设备或常规单机服务器上完整运行未经大幅量化的版本——"从某种意义上说，这更像是一个面向云端的'可访问开源'，而非真正的本地可运行开源"。
- 证据等级: C
- 来源名称: 新浪财经转载创业邦《2.8万亿参数，Kimi K3凌晨发布，正面硬刚Claude和GPT》
- 发布机构或作者: 创业邦（作者林夕）
- 原始页面地址: https://finance.sina.cn/stock/jdts/2026-07-17/detail-iniiaxny7406527.d.html
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 不适用（部署要求）
- K3 的结果: 官方建议 64 加速器超级节点部署
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 否（媒体转述官方建议）
- 可疑评测条件差异: "64 加速器"对应的是官方满血部署建议，与 USR-13 的"8×H200 可跑 IQ2"社区推算不矛盾（满血 vs 量化、生产吞吐 vs 能跑起来），引用时应区分口径
- 能支持什么: 官方自己的部署建议即确认 K3 不是为本地/单机设计的；与 USR-13 独立推算互相印证部署门槛
- 不能证明什么: 不能证明量化版本无法在小集群运行；"可访问开源 vs 本地可运行开源"是媒体评论定性
- 可信度: 中
- 限制说明: 媒体转述，未给出官方部署文档原文链接；建议后续用官方技术报告核实"64 加速器"表述。

### USR-15
- 能力类别: 局限与失败（独立评测：幻觉率上升、速度慢、冗长；成本数据）
- 具体主张: 据 Artificial Analysis（AA）数据（经 h89.cn 与 Simon Willison 转述）：K3 幻觉率从 K2.6 的 39% 升至 51%；AA 将 K3 标记为速度较慢且输出非常冗长（slow and very verbose）；同时 K3 在 AA Intelligence Index 上输出 token 比 K2.6 少 21%；单任务成本约 $0.94（GPT-5.6 Sol $1.04、Opus 4.8 $1.80）。
- 证据等级: B
- 来源名称: h89.cn《Kimi K3 登顶：1679 分超越 Fable 5》（转述 AA）；Simon Willison 博客（引用 AA 报告原文句）
- 发布机构或作者: h89.cn 博主 / Simon Willison；原始数据方 Artificial Analysis
- 原始页面地址: https://h89.cn/archives/655.html ；https://simonwillison.net/2026/Jul/16/kimi-k3/ （AA 原始页 https://artificialanalysis.ai/models/kimi-k3 未直接抓取）
- 发布日期: 2026-07-17 / 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 vs K2.6；对比 Fable 5、GPT-5.6 Sol、Opus 4.8
- Benchmark 或真实任务名称: Artificial Analysis Intelligence Index 及其私有长程知识工作评测（Elo 1547，+732 vs K2.6，仅次于 Fable 5）
- K3 的结果: 幻觉率 51%（K2.6 为 39%）；Intelligence Index 57 分（AA 口径第 3-4 名/189 个模型）；输出 token 比 K2.6 少 21%
- 对比模型及结果: 单任务成本 $0.94 vs Sol $1.04 vs Opus 4.8 $1.80
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 标准评测管线，API 实测
- 是否官方自测: 否
- 可疑评测条件差异: "幻觉率"口径来自 AA 特定知识问答评测，"回答自信但错误"计入幻觉——更强模型更敢答可能推高该指标，不能直接等同可靠性退化
- 能支持什么: 独立第三方确认 K3 存在"幻觉率上升、速度慢、输出冗长"的可测量负面信号；同时单任务成本与 Sol 相当、为 Opus 一半
- 不能证明什么: AA 一家之口径；39%→51% 的具体测量集未见；与"token 减少 21%"并存的"冗长"标签存在口径张力（不同指标）
- 可信度: 中
- 限制说明: B 级（独立评测机构数据），但本研究经由两个二手页面转述获得，未直接打开 AA 原始页面核对，故可信度降为中；建议后续直接核对 AA 页面。

### USR-16
- 能力类别: 局限与失败（论坛负面模式汇总：慢/重复/超时/贵）
- 具体主张: 西班牙语开发者博客汇总各论坛首日反馈：批评面反复出现"慢、推理过长、重复观点（repetition of ideas）、超时（timeouts）、价格高"；Reddit 上"最理智"的评价是：某些情况比 Claude 快、某些情况不如其精确，大概接近 GPT-5.5，尚不及 GPT-5.6 或 Fable，最显著差异是视觉质量；V2EX 上有人认为是"营销运作精良"，关于大 repo 真实体验的提问"鲜有扎实回答"——结论是"炫技 demo 多，生产 repo 真实里程少"。
- 证据等级: C
- 来源名称: Web Reactiva《Kimi K3: el modelo de Moonshot para código, agentes y frontend》
- 发布机构或作者: Web Reactiva（西班牙开发者媒体，引用 HN"Kimi K3 is now live"帖、r/singularity"Chinese Fable 5 is here"帖、36kr）
- 原始页面地址: https://www.webreactiva.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 论坛反馈汇总（另提到一则 KingBench 视频测试 62/80，作者标注为个人基准、条件不明）
- K3 的结果: 见具体主张
- 对比模型及结果: 接近 GPT-5.5、不及 GPT-5.6/Fable（Reddit 用户口径）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 多源汇总，条件不一
- 是否官方自测: 否
- 可疑评测条件差异: "慢/超时"与官方 max-only 推理互为因果；timeouts 也可能来自 OpenRouter 等代理链路而非官方 API
- 能支持什么: 慢、冗长、重复、超时是多个独立社区在首日重复出现的抱怨模式，与 USR-01/USR-15 的可测量数据互相印证
- 不能证明什么: 二手汇总，各条抱怨的原始场景不可逐一复核；"接近 GPT-5.5"是印象不是测量
- 可信度: 中
- 限制说明: 样本性质为首日论坛汇总；作者自身立场偏"谨慎验证派"，可能放大负面声音；但与本研究收集的其他来源方向一致。

### USR-17
- 能力类别: 局限与失败（HN 零星技术质疑两则）
- 具体主张: (1) HN 用户 cyanydeez："我在本地模型上 3-4 小时就能吃掉 1M 上下文。它得格外聪明且不犯错才划算。"——质疑 1M 上下文在高强度 agentic 使用下的实际成本。(2) HN 用户 GodelNumbering：基于自己的快速测试提示词，认为 K3 在 Arc-AGI-3 上"不会取得任何有意义的分数"。
- 证据等级: D
- 来源名称: HN 主帖评论（id 48935847、48935735）
- 发布机构或作者: Hacker News 用户 cyanydeez、GodelNumbering
- 原始页面地址: https://news.ycombinator.com/item?id=48935342 （经 https://hn.algolia.com/api/v1/items/48935342 读取原文）
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: (1) 成本观点；(2) Arc-AGI-3 快速测试
- K3 的结果: (2) 快速单提示词测试后不乐观（"not achieve any meaningful score"）
- 对比模型及结果: 未给出
- 测试条件（Harness / 思考强度 / 上下文管理等）: (2) 作者自述"very quick test prompt"
- 是否官方自测: 否
- 可疑评测条件差异: Arc-AGI-3 是交互式环境评测，单提示词尝试远非正式评测协议；作者自己注明"Not that it was expected to"
- 能支持什么: 首日即有用户提出 1M 上下文的成本质疑和推理类评测的初步负面信号，值得后续正式评测跟进
- 不能证明什么: 两条都是一句话级别的观点或超快速测试，不能证明任何定量结论
- 可信度: 低
- 限制说明: D 级（缺完整过程）；仅作线索收录。

### USR-18
- 能力类别: 推理与指令遵循（小案例：自信答错的数字母问题）
- 具体主张: r/Kimi 上有人分享了与 K3 关于 "strawberrry" 中字母 r 数量的对话（HN 用户 ignoramous 转述并附 Kimi 分享链接与存档链接），评论称"K3 seems confident"。HN 用户 cmrdporcupine 补充：自己用过的旧 Kimi 模型"会长时间原地打转、反复来回思考"，该问题可能与服务端参数有关。
- 证据等级: D
- 来源名称: HN 主帖评论（id 48941823、48942599），引用 r/Kimi 分享的 Kimi 对话链接
- 发布机构或作者: Hacker News 用户 ignoramous、cmrdporcupine；原始对话来自 r/Kimi 匿名用户
- 原始页面地址: https://news.ycombinator.com/item?id=48935342 （对话存档 https://archive.vn/lTVTR，未能打开）
- 发布日期: 2026-07-16/17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 数字母（"strawberrry" 中 r 的个数）经典小陷阱
- K3 的结果: 未获得对话原文，无法确认答对还是答错，仅有"自信"的观感描述
- 对比模型及结果: 无
- 测试条件（Harness / 思考强度 / 上下文管理等）: Kimi 聊天界面，max 思考
- 是否官方自测: 否
- 可疑评测条件差异: 存档链接未能打开，无法核实模型实际回答内容
- 能支持什么: 仅能证明"社区在用小陷阱题测试 K3 并分享对话"这一行为存在
- 不能证明什么: 无法证明 K3 答错或答对；本条不构成能力证据，仅作线索
- 可信度: 低
- 限制说明: D 级（关键证据链接失效，只有二手观感描述）；收录以示样本边界。

### USR-19
- 能力类别: 长程编程（有完整提示词与过程的第三方对比测试，成败俱录）
- 具体主张: 博客主 Terry Lurie 用固定起始提示词（Gemini 生成、全文公开）让 K3 与 Fable 构建 7 阶段 Three.js 埃及金字塔建造物理解说动画。K3 优点：图形/纹理/动画出色、滚木物理"迄今最好"、工人动画细节（挥手、拉绳并在正确点停止）、相机跟随好。K3 失败点：①推理极慢，每次主要交互 10-15 分钟；②重物被拖错方向；③既有金字塔结构"一团糟"（a shambles）；④最终拖曳"进入空中、违反重力"；⑤地面平面闪烁。
- 证据等级: C
- 来源名称: Generative AI Review《Kimi K3 – Rush Test vs Claude Fable》
- 发布机构或作者: Terry Lurie（独立博主，持续做同系列模型对比）
- 原始页面地址: https://generative-ai.review/2026/07/kimi-k3-rush-test-vs-claude-fable/
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 Max（kimi.com 免费层）vs Claude Fable
- Benchmark 或真实任务名称: 作者自建 "Rush Test"（3D 物理解说动画生成），完整起始提示词已公开
- K3 的结果: 一次性（one-shot）生成整体"superb"但有 5 处具体缺陷（见上）
- 对比模型及结果: Fable 结果经多轮提示精修（含 K3 没有的既有金字塔结构），对比不完全对等
- 测试条件（Harness / 思考强度 / 上下文管理等）: kimi.com/chat 免费层 K3 Max，one-shot；Fable 经多轮"journey"精修；作者手动缩放录屏
- 是否官方自测: 否
- 可疑评测条件差异: 重大不对等——K3 免费层额度只够一发提示词（one-shot），Fable 是多轮精修结果；作者自己明确标注了这一点
- 能支持什么: K3 一次性前端/3D 生成质量高但存在具体物理/逻辑错误和严重速度问题；作者提供了可交互结果页供复核
- 不能证明什么: 不能据此断言 K3 优于或劣于 Fable（条件不对等）；"效果好到怀疑预训练过样本"是作者猜测无实据
- 可信度: 高（对"该测试条件下观察到什么"而言）
- 限制说明: 样本性质为首日定性测试；提示词全文公开、结果可在线交互查看，是本批用户证据中过程最完整的一条；结论受 one-shot vs multi-shot 不对等限制。

### USR-20
- 能力类别: 产品能力（演示类传播：只有结果没有过程）
- 具体主张: 发布前后 X/中文社区热传的一批演示：①有用户让 K3 生成"网页版 macOS"（macos27.kimi.page，还原 macOS Sequoia 风格桌面，HN 也有转帖）；②Kivine 时期 X 用户的一句话生成 Minecraft、"Qasrd-Rimal"沙漠集市游戏（可旋转视角、按钮可点、资源/时间/风系统联动）、"达芬奇工坊"扑翼机模拟器。此类内容均以视频/链接/截图形式传播，无提示词全文、无失败重试记录。
- 证据等级: D
- 来源名称: 80aj.com 转载报道（V2EX 网友分享）；搜狐 Kivine 报道；HN story 48944047（"macOS 27 web app made by Kimi K3"，转 mweinbach 推文）
- 发布机构或作者: 多为匿名 X/V2EX 用户；聚合报道
- 原始页面地址: https://www.80aj.com/2026/04/30/glm-5-agent-free/ （文中"挑战前端极限"节） ；https://m.sohu.com/a/1051205371_122004016 ；https://news.ycombinator.com/item?id=48944047
- 发布日期: 2026-07-15 至 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 / Kivine（疑似 K3 隐身版）
- Benchmark 或真实任务名称: 单文件 HTML 游戏/界面生成
- K3 的结果: 视觉完成度高的演示链接与视频
- 对比模型及结果: 无系统对比
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不明
- 是否官方自测: 否（传播链中无法排除官方或利益相关账号参与）
- 可疑评测条件差异: 演示通常是"多次生成中的最佳一发"（selection bias）；无 token 成本、无重试次数、无人工修补说明
- 能支持什么: K3 在前端/视觉生成上的传播热度与部分上限示例确实存在
- 不能证明什么: **不能证明长程能力**：单发 demo 无任务持久性、无错误恢复、无过程记录，无法区分"一发入魂"与"百里挑一"；Ethan Mollick 所称"Frontendmaxxing 是新的 sycophancy"正是对这类证据的警示
- 可信度: 低
- 限制说明: D 级（效果图/视频缺完整提示词、过程、源码与成本）；按项目规则，此类证据不得作为长程编程能力结论的依据。

---

## 附：本文件记录的冲突点汇总

1. **K3 真实水平判断冲突**：InsideOutSanta（盲测≈Fable，USR-03）vs vidarh（低于 Sonnet 甚至 4.5，USR-04）。可能原因：任务复杂度差异（vidarh 自称任务远超平均水平）、入口/Harness 差异、均为数小时浅样本。
2. **配额消耗冲突**：r/kimi 帖"每小时 6% 周配额"（USR-06）vs aireiter 上手"4 小时仅耗约 15%"（见于 aireiter.com，未单列条目）。可能原因：档位与计费口径不同（周配额 vs 时间窗）、K3 Max vs K3 Swarm Max、并发度不同。
3. **1M 上下文会员门槛冲突**：aireiter 称 Allegretto（$39）即有 1M；V2EX 帖称 Kimi Code 需 199 元/月、Kimi 客户端需 699 元/月（USR-10）。可能原因：产品线不同（Code vs 客户端）、币别/地区定价不同；官方文档（USR-11）仅确认"Allegretto 及以上有 1M"，未澄清客户端 699 之说。
4. **官方页面措辞变动**：HN 用户 markasoftware 称官方一度删掉了"将发布模型权重"的段落（评论 id 48936363），nmfisher 称仍能看到 "The full model weights will be released by July 27, 2026"（评论 id 48943684），ignoramous 提供了 archive.vn 存档。可能原因：页面发布后编辑+缓存不一致。提示：权重承诺在发布日曾出现文本波动，尽调应保留存档证据。
5. **AA 数据内部张力**："输出 token 比 K2.6 少 21%" 与 "very verbose" 标签并存（USR-15）；幻觉率 39%→51% 与智能分数上升并存。可能原因：不同指标口径（输出长度 vs 表达冗余度；敢答 vs 答错）。
6. **首日演示与生产体验落差**：X/中文社区炫技 demo（USR-20）与 HN/V2EX 的慢、贵、超时抱怨（USR-01/16）并存，符合"demo 多、真实 repo 里程少"（USR-16）的观察。
