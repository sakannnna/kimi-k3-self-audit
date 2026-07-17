# 02_api.md — Kimi K3 工程与商业事实核验（API / 定价 / 部署）

## 研究范围说明

本文件负责核验 Kimi K3（2026-07-16/17 发布）的 API 工程与商业事实，覆盖：①确切定价（国际/中国双区域、缓存命中/未命中、是否 1M 上下文同价）、自动上下文缓存机制与官方缓存命中率说法；②API 兼容性（OpenAI SDK、端点、速率限制）；③开放权重承诺（2026-07-27、许可证类型）与官方部署建议（64 卡 Supernode）；④KDA 与 Attention Residuals 的 GitHub 开源现状；⑤K3 Max / K3 Swarm Max 在 API 与产品侧的型号名与上下文档位。

方法：以 kimi_search_v2 检索、以 kimi_fetch_v2 实际打开并阅读官方页面全文（platform.kimi.com、platform.kimi.ai / platform.moonshot.ai、kimi.com、github.com/MoonshotAI）。官方页面为准；第三方转载仅作补充并标低可信度。所有"获取日期"为 2026-07-17。

局限：Hugging Face（huggingface.co）在本环境多次抓取失败（网络错误），无法直接核验 moonshotai 组织页与模型卡；kimi.com/membership/pricing 为 JS 渲染页面，抓取未获得正文，会员价格细节只能引用二手来源并标注。

## 实际使用过的搜索关键词清单

1. `Kimi K3 API pricing input output cached per million tokens`
2. `Kimi K3 发布 2.8T MoE 1M context 开放权重`
3. `platform.moonshot.ai pricing kimi-k3 价格 文档`
4. `MoonshotAI GitHub Kimi Delta Attention KDA Attention Residuals repository open source`
5. `Kimi K3 权重 Modified MIT 许可证 Hugging Face`
6. `Kimi 会员 K3 Max K3 Swarm Max 256K 1M 上下文 会员等级 Moderato Allegretto`
7. `"K3 Max" "K3 Swarm Max" kimi.com 官方 变体`

## 实际打开过的 URL 清单

成功读取正文：
- https://www.kimi.com/blog/kimi-k3 （官方技术博客，英文全文）
- https://www.kimi.com/zh-cn/blog/kimi-k3 （返回同一英文内容）
- https://platform.kimi.com/docs/llms.txt （官方文档索引）
- https://platform.kimi.com/docs/pricing （模型推理价格说明）
- https://platform.kimi.com/docs/pricing/chat-k3.md （K3 中国区定价）
- https://platform.kimi.com/docs/models.md （API 模型列表）
- https://platform.kimi.com/docs/guide/kimi-k3-quickstart.md （K3 快速开始，中国区）
- https://platform.kimi.com/docs/pricing/limits.md （充值与限速）
- https://platform.kimi.com/docs/guide/migrating-from-openai-to-kimi.md （OpenAI 兼容性）
- https://platform.kimi.com/docs/guide/use-context-caching-feature-of-kimi-api.md （上下文缓存）
- https://platform.kimi.com/docs/pricing/tools.md （联网搜索定价）
- https://platform.kimi.com/docs/pricing/batch.md （批量推理定价）
- https://platform.kimi.com/docs/guide/product-plans.md （产品方案对比）
- https://platform.kimi.com/docs/changelog/changelog/changelog.md （更新日志，停在 2025-04-07）
- https://platform.moonshot.ai/docs/pricing （国际站定价首页，内容滞后，未见 K3 条目）
- https://platform.moonshot.ai/docs/pricing/chat-k3 （国际站 K3 定价页，表格未渲染出数字）
- https://platform.moonshot.ai/docs/pricing/chat-k3.md （国际站 K3 定价，由 platform.kimi.ai 提供，含完整价格表）
- https://platform.moonshot.ai/docs/guide/kimi-k3-quickstart.md （国际站 K3 快速开始，含 api.moonshot.ai 端点）
- https://www.kimi.com/code/docs/kimi-code/models.html （Kimi Code 官方模型配置文档）
- https://github.com/MoonshotAI/Kimi-K2 （K2 官方仓库，含 Modified MIT 许可声明）

打开失败 / 未获得正文（如实记录）：
- https://huggingface.co/moonshotai — 网络错误，多次失败
- https://huggingface.co/moonshotai/Kimi-K2.7-Code — 网络错误
- https://github.com/MoonshotAI/Kimi-K3 — 网络错误（直接 fetch）
- https://api.github.com/repos/MoonshotAI/Kimi-K3 — HTTP 404（仓库不存在）
- https://www.kimi.com/membership/pricing — 仅返回 JS 壳，无正文
- https://www.kimi.com/pricing — 仅返回 JS 壳，无正文

---

### API-01
- 能力类别: 产品能力
- 具体主张: 官方技术博客公布 Kimi K3 API 国际定价：缓存命中输入 $0.30/MTok、缓存未命中输入 $3.00/MTok、输出 $15.00/MTok；官方 API 由 Mooncake 分离式推理架构支撑，编程负载缓存命中率超过 90%；API 中选用模型名为 `kimi-k3`；完整权重将于 2026-07-27 前发布；发布时默认且仅有 max 思考档，low/high 档后续推出。
- 证据等级: A
- 来源名称: Introducing Kimi K3（Kimi 官方技术博客，Availability 一节）
- 发布机构或作者: Moonshot AI（月之暗面）
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（API 型号 `kimi-k3`）
- Benchmark 或真实任务名称: 不适用（定价与可用性声明）；同页另含 35 项 max 档评测表
- K3 的结果: $0.30 / $3.00 / $15.00 每 MTok（缓存命中输入 / 未命中输入 / 输出）；编程负载缓存命中率 >90%
- 对比模型及结果: 博客自述整体表现仍落后于 Claude Fable 5 与 GPT 5.6 Sol，领先 Opus 4.8、GPT 5.5、GLM-5.2 等其余受测模型
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用（商业条款）；评测部分统一 reasoning effort = max、temperature=1.0、top-p=1.0
- 是否官方自测: 是
- 可疑评测条件差异: 缓存命中率 >90% 为官方自报口径，仅限定"编程负载"，未给出统计方法、样本量与其他负载类型的命中率
- 能支持什么: K3 国际 API 定价、模型 ID、缓存命中率官方说法、权重发布时间承诺、思考档位现状
- 不能证明什么: 实际用户负载能否复现 >90% 命中率；非编程负载（长文档 QA、多轮闲聊）的命中率；价格长期稳定性
- 可信度: 高
- 限制说明: 价格为发布时牌价，可能随促销（发布限时充值返券最高 30%）与实际账单不同；命中率无第三方审计

### API-02
- 能力类别: 产品能力
- 具体主张: 中国区官方定价页：`kimi-k3` 每 1M tokens 输入（缓存命中）¥2.00、输入（缓存未命中）¥20.00、输出 ¥100.00；上下文窗口 1,048,576 tokens。
- 证据等级: A
- 来源名称: 旗舰模型 Kimi K3 定价（Kimi API 开放平台文档）
- 发布机构或作者: Moonshot AI / Kimi API 开放平台
- 原始页面地址: https://platform.kimi.com/docs/pricing/chat-k3.md （页面形态：https://platform.kimi.com/docs/pricing/chat-k3）
- 发布日期: 2026-07（页面未标注，随 K3 发布上线）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（`kimi-k3`）
- Benchmark 或真实任务名称: 不适用
- K3 的结果: ¥2.00 / ¥20.00 / ¥100.00 每 1M tokens；1,048,576 tokens 上下文
- 对比模型及结果: 同站其他模型页：Kimi K2.7 Code、K2.6、K2.5、Moonshot V1 各有定价页（本次未逐一展开数字）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: 无
- 能支持什么: 中国区人民币定价与上下文窗口的官方口径；与国际美元价形成双区域价目
- 不能证明什么: 含税/发票细节；企业合同折扣
- 可信度: 高
- 限制说明: 页面同时警告"联网搜索（web_search）正在更新升级中，近期不建议使用，当前文档已经过时"

### API-03
- 能力类别: 产品能力
- 具体主张: 国际区官方定价页（platform.kimi.ai 提供）：`kimi-k3` 每 1M tokens 输入（缓存命中）$0.30、输入（缓存未命中）$3.00、输出 $15.00；上下文 1,048,576 tokens；价格不含适用税费，结账时按司法辖区计算。
- 证据等级: A
- 来源名称: Flagship Model Kimi K3 Pricing（Kimi API Platform 国际文档）
- 发布机构或作者: Moonshot AI / Kimi API Platform
- 原始页面地址: https://platform.moonshot.ai/docs/pricing/chat-k3.md （实际由 https://platform.kimi.ai 文档体系提供）
- 发布日期: 2026-07（随 K3 发布上线）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（`kimi-k3`）
- Benchmark 或真实任务名称: 不适用
- K3 的结果: $0.30 / $3.00 / $15.00 每 1M tokens；1,048,576 tokens
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: 无
- 能支持什么: 国际美元定价与官方博客口径完全一致；国际文档体系已迁移/同步至 platform.kimi.ai
- 不能证明什么: 各支付渠道实际扣款汇率与税费
- 可信度: 高
- 限制说明: 同一页面的非 .md 版本表格未能在抓取中渲染；platform.moonshot.ai/docs/pricing 首页内容滞后（抓取时仅列 K2.5/K2/V1，未见 K3），说明国际站部分页面更新不及时

### API-04
- 能力类别: 产品能力
- 具体主张: 官方快速开始明确：K3 上下文 1M tokens，计费不按上下文长度分段（flat pay-as-you-go），输入（区分缓存命中/未命中）与输出按统一单价计费；中国区 base_url 为 `https://api.moonshot.cn/v1`，国际区为 `https://api.moonshot.ai/v1`；使用 OpenAI SDK（openai>=1.0）调用，model 填 `kimi-k3`；`reasoning_effort` 当前仅 `max`；`max_completion_tokens` 默认 131,072、最大 1,048,576；`temperature=1.0`、`top_p=0.95`、`n=1` 等为固定值；视觉输入不支持公网图片 URL（需 base64 或 `ms://<file-id>`）；国内新用户 15 元赠送代金券不可用于 K3。
- 证据等级: A
- 来源名称: Kimi K3 模型介绍 / Introducing Kimi K3（Kimi API 开放平台快速开始，中/英双版本）
- 发布机构或作者: Moonshot AI / Kimi API 开放平台
- 原始页面地址: https://platform.kimi.com/docs/guide/kimi-k3-quickstart.md ；https://platform.moonshot.ai/docs/guide/kimi-k3-quickstart.md
- 发布日期: 2026-07（随 K3 发布上线）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（`kimi-k3`）
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 见"具体主张"全部参数
- 对比模型及结果: 文档提示 K3 使用顶层 `reasoning_effort`，不要使用 K2.x 的 `thinking` 参数（与 K2.6/K2.5 的参数差异）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: 无
- 能支持什么: "1M 上下文同价"在 API 侧成立（官方 FAQ 明示不分段）；双区域端点；SDK 与关键参数约束
- 不能证明什么: 会员/App 侧的上下文档位（那是另一条产品线，见 API-09、API-15）
- 可信度: 高
- 限制说明: 默认 max_completion_tokens 131,072 远小于 1M 窗口，需显式调大才能长输出；固定采样参数意味着无法关闭思考或降温

### API-05
- 能力类别: 产品能力
- 具体主张: 官方兼容性文档：Kimi API 兼容 OpenAI 接口规范，可用 OpenAI 官方 Python/NodeJS SDK，仅需替换 `base_url`（`https://api.moonshot.cn/v1`）与 `api_key`；已兼容端点清单为 `/v1/chat/completions`、`/v1/files`、`/v1/files/{file_id}`、`/v1/files/{file_id}/content`；差异点：Kimi 的 `temperature` 取值范围 [0,1]（OpenAI 为 [0,2]）；temperature=0 时 n>1 会报 invalid_request_error；已废弃的 `functions`（function_call）不受支持，仅支持 tool_calls；`kimi-k3` 支持 `tool_choice` 的 none/auto/required/null，而 `kimi-k2.7-code` 与 `kimi-k2.6` 不支持 `"required"`。
- 证据等级: A
- 来源名称: OpenAI API 协议兼容性提示（Kimi API 开放平台文档）
- 发布机构或作者: Moonshot AI / Kimi API 开放平台
- 原始页面地址: https://platform.kimi.com/docs/guide/migrating-from-openai-to-kimi.md
- 发布日期: 2026-07（页面示例已默认使用 `kimi-k3`）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（`kimi-k3`），对照 `kimi-k2.7-code`、`kimi-k2.6`
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 见"具体主张"
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: 无
- 能支持什么: OpenAI SDK 兼容性的官方承诺与边界；可用端点清单；tool_choice 行为差异
- 不能证明什么: 与 OpenAI 全部参数的逐一等价（如 logprobs、seed 等未提及）；Anthropic 协议兼容性（K2 仓库声称 OpenAI/Anthropic 兼容，见 API-13，但 K3 文档未展开）
- 可信度: 高
- 限制说明: "尽力保证兼容"是官方措辞，隐含非 100% 等价；流式 usage 的放置位置与 OpenAI 不同（每个 choice 结束块都有 usage）

### API-06
- 能力类别: 产品能力
- 具体主张: 官方速率限制按账户累计充值金额分 Tier0–Tier5：Tier0（¥0）并发 1 / RPM 3 / TPM 50 万 / TPD 150 万；Tier1（¥50）50 / 200 / 200 万 / 不限；Tier2（¥100）100 / 500 / 300 万 / 不限；Tier3（¥500）200 / 5000 / 300 万 / 不限；Tier4（¥5,000）400 / 5000 / 400 万 / 不限；Tier5（¥20,000）1000 / 10000 / 500 万 / 不限。代金券不计入累计充值；集群满载时可能临时限流。
- 证据等级: A
- 来源名称: 充值与限速（Kimi API 开放平台文档）
- 发布机构或作者: Moonshot AI / Kimi API 开放平台
- 原始页面地址: https://platform.kimi.com/docs/pricing/limits.md
- 发布日期: 2026-07（抓取时现行版本）
- 获取日期: 2026-07-17
- 涉及模型版本: 全平台模型（含 Kimi K3）
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 不适用（账户级限速，非模型级）
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: 无
- 能支持什么: 官方限速结构与提额路径（联系销售表单）；免费/Tier0 几乎不可用于严肃测试（RPM=3）
- 不能证明什么: K3 是否有模型级额外限速（文档未给出 K3 专属限额）；实际 TPM 是否按模型区分
- 可信度: 高
- 限制说明: 国际站是否存在美元计价 Tier 未在本次抓取中核验

### API-07
- 能力类别: 产品能力
- 具体主张: 官方上下文缓存文档：Context Caching 对所有模型请求全自动启用，无需手动创建缓存、无需缓存 ID、无需管理 TTL；系统检测重复初始上下文（system prompt、知识文档、工具定义）时自动复用；特定场景成本最高可降 90%；长文本场景首 Token 延迟平均可降至 5 秒内；建议将固定大段上下文放在 messages 数组最前以提高命中率。
- 证据等级: A
- 来源名称: 使用 Kimi API 的 Context Caching 功能（Kimi API 开放平台文档）
- 发布机构或作者: Moonshot AI / Kimi API 开放平台
- 原始页面地址: https://platform.kimi.com/docs/guide/use-context-caching-feature-of-kimi-api.md
- 发布日期: 2026-07（抓取时现行版本；功能 2024-07 公测、2024-11 全量，见 changelog）
- 获取日期: 2026-07-17
- 涉及模型版本: 全平台模型（含 Kimi K3）
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 缓存命中输入按 ¥2.00 / $0.30 每 1M tokens 计费（价为未命中的 1/10，见 API-02/03）
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: "最高可降本 90%"、"首 Token 平均 5 秒内"为官方营销口径，未给测量条件；与博客"编程负载命中率 >90%"（API-01）是两个不同表述（降本幅度 vs 命中率），不宜混用
- 能支持什么: 缓存为自动前缀缓存、无显式管理接口；命中价 = 1/10 的机制成立
- 不能证明什么: 任意工作负载的实际命中率与首 Token 延迟
- 可信度: 高
- 限制说明: 该页面为通用文档，未提 K3 专属缓存行为；Kimi Code 官方文档另指出"切换模型/思考档位会使已建缓存失效"（见 API-09）

### API-08
- 能力类别: 演进史
- 具体主张: 官方 API 模型列表：当前多模态模型为 `kimi-k3`（2.8T 参数、原生视觉、100 万 token 上下文）、`kimi-k2.7-code`、`kimi-k2.7-code-highspeed`（约 180 Tokens/s，短上下文可达 260 Tokens/s）、`kimi-k2.6`（256k）、`kimi-k2.5`（256k）；Moonshot V1 系列（8k/32k/128k 及 vision-preview）预计 2026-08-31 全平台下线；K3 发布后 `kimi-k2.5` 与 `moonshot-v1` 已停止向新注册用户开放；`kimi-k2` 系列 5 个型号已于 2026-05-25 下线；`kimi-latest` 于 2026-01-28 下线；`kimi-thinking-preview` 于 2025-11-11 下线。API 中不存在 `kimi-k3-max` / `kimi-k3-swarm-max` 等型号。
- 证据等级: A
- 来源名称: 模型列表（Kimi API 开放平台文档）
- 发布机构或作者: Moonshot AI / Kimi API 开放平台
- 原始页面地址: https://platform.kimi.com/docs/models.md
- 发布日期: 2026-07（抓取时现行版本）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3、K2.7 Code、K2.6、K2.5、K2（已下线）、Moonshot V1
- Benchmark 或真实任务名称: 不适用
- K3 的结果: API 唯一 K3 型号 `kimi-k3`，1M 上下文
- 对比模型及结果: 见"具体主张"各型号上下文档位
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: 无
- 能支持什么: API 侧 K3 只有一个 SKU；"K3 Max / K3 Swarm Max"不是 API 型号名（该命名属 App/会员产品线，见 API-16）；官方模型代际与下线节奏
- 不能证明什么: 未来是否新增 K3 衍生 API 型号
- 可信度: 高
- 限制说明: 模型下线日期以页面公告为准，可能调整

### API-09
- 能力类别: 产品能力
- 具体主张: Kimi Code 官方模型配置文档：Kimi Code 提供 2 个模型共 3 个 ID——`k3`（Kimi K3，上下文最高 1M）、`kimi-for-coding`（K2.7 Code，256k）、`kimi-for-coding-highspeed`（K2.7 Code 高速版，6 倍速 3 倍消耗，256k）；`k3` 按会员档位限制：Andante 不支持、Moderato 最高 256K、Allegretto 及以上最高 1M；超档调用返回 401；`k3` 思考程度当前仅 max（low/high 后续开放），effort 映射：null→max、未知值→HTTP 400、ultra/max/xhigh→max、high/medium→high（待开放）、none→关闭思考；切换模型或思考档位会使已建立的上下文缓存失效，官方建议新开会话；第三方工具需手动把上下文窗口配置为 1048576 才能用满 1M。
- 证据等级: A
- 来源名称: 模型配置（Kimi Code 官方文档）
- 发布机构或作者: Moonshot AI / Kimi Code
- 原始页面地址: https://www.kimi.com/code/docs/kimi-code/models.html
- 发布日期: 2026-07（随 K3 发布上线）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（Kimi Code 内 ID `k3`）、Kimi K2.7 Code
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 见"具体主张"
- 对比模型及结果: K2.7 Code 全会员可用；高速版需 Allegretto 及以上
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: 无
- 能支持什么: 会员侧 256K/1M 上下文档位的官方依据；Kimi Code 与开放平台的型号 ID 差异（`k3` vs `kimi-k3`）；缓存失效机制与 401 行为
- 不能证明什么: 会员价格（该页未列价格）；App 端（非 Kimi Code）的档位限制
- 可信度: 高
- 限制说明: "6 倍速 3 倍消耗"为官方对高速版的描述，未给测量方法

### API-10
- 能力类别: 局限与失败
- 具体主张: 官方批量推理定价页：Batch API 费用为标准模型价格的 60%，但发布时仅支持 `kimi-k2.7-code`、`kimi-k2.6`、`kimi-k2.5` 三个模型，Kimi K3 不在 Batch 支持列表中。
- 证据等级: A
- 来源名称: 批量推理定价（Kimi API 开放平台文档）
- 发布机构或作者: Moonshot AI / Kimi API 开放平台
- 原始页面地址: https://platform.kimi.com/docs/pricing/batch.md
- 发布日期: 2026-07（抓取时现行版本）
- 获取日期: 2026-07-17
- 涉及模型版本: kimi-k2.7-code / kimi-k2.6 / kimi-k2.5（Batch）；Kimi K3（不支持）
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 无 Batch 价格（发布时不支持）
- 对比模型及结果: K2.7 Code（Batch）¥0.78/¥3.90/¥16.20；K2.6（Batch）¥0.66/¥3.90/¥16.20；K2.5（Batch）¥0.42/¥2.40/¥12.60（每 1M tokens，缓存命中/未命中/输出）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: 无
- 能支持什么: K3 发布时无批量折扣通道，大批量离线任务成本无法按 6 折优化
- 不能证明什么: 后续是否会加入 K3 Batch
- 可信度: 高
- 限制说明: 支持列表可能随更新变化，以文档现行版本为准

### API-11
- 能力类别: 局限与失败
- 具体主张: 官方联网搜索定价页：`$web_search` 工具每次触发收费 ¥0.03；搜索结果所占 Tokens 会在下次调用 /chat/completions 时计入总 Tokens 计费；页面顶部有官方警告："联网搜索（web_search）正在更新升级中，近期不建议使用该功能，当前文档已经过时"。
- 证据等级: A
- 来源名称: 联网搜索定价（Kimi API 开放平台文档）
- 发布机构或作者: Moonshot AI / Kimi API 开放平台
- 原始页面地址: https://platform.kimi.com/docs/pricing/tools.md
- 发布日期: 2026-07（抓取时现行版本，官方自标注"已过时"）
- 获取日期: 2026-07-17
- 涉及模型版本: 全平台模型（含 Kimi K3）
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 联网搜索 ¥0.03/次（约 $0.004，按常见汇率）
- 对比模型及结果: 第三方报道出现 $0.004/次（与 ¥0.03 一致）与 $0.015/次（不一致）两种说法，见 API-17
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: 官方自述文档过时，价格与功能状态均可能变动
- 能支持什么: 中国区联网搜索现行牌价与计费逻辑；K3 发布时 web_search 处于不可用/升级状态这一官方事实
- 不能证明什么: 升级后的新定价；国际区美元价
- 可信度: 中
- 限制说明: 官方明确标注文档过时，引用时需附"升级中"前提

### API-12
- 能力类别: 演进史
- 具体主张: KDA 与 Attention Residuals 均已有 MoonshotAI 官方 GitHub 开源仓库：① MoonshotAI/Kimi-Linear（2025-10-29）：Kimi Linear 混合线性注意力架构，核心为 KDA（对 gated delta rule 的细粒度门控改进），3:1 KDA:MLA 混合比，KV cache 需求最多降 75%，1M token 上下文下解码吞吐最高 6 倍；KDA kernel 已开源进 FLA（fla-org/flash-linear-attention），并发布 48B/3B 激活的 Base 与 Instruct 两个 checkpoint（5.7T tokens 训练，Hugging Face 托管）；② MoonshotAI/Attention-Residuals（2026-03）：AttnRes 官方仓库，论文已挂 arXiv（Hugging Face papers 页 2603.15031），在 Kimi Linear 48B/3B、1.4T tokens 上验证下游提升（如 GPQA-Diamond 36.9→44.4），Block AttnRes 以 1.25 倍计算匹配基线 loss；③ MoonshotAI/FlashKDA（2026-04-20）：高性能 KDA CUDA kernels，要求 SM90+、CUDA 12.9+、PyTorch 2.4+，MIT 许可，451 stars。
- 证据等级: A
- 来源名称: GitHub MoonshotAI 组织下三个官方仓库（README）
- 发布机构或作者: Moonshot AI（Kimi Team）；FlashKDA 署名 Yutian Chen, Zhiyuan Li, Yucheng Wang, Ming Wei
- 原始页面地址: https://github.com/MoonshotAI/Kimi-Linear ；https://github.com/MoonshotAI/Attention-Residuals ；https://github.com/MoonshotAI/FlashKDA
- 发布日期: 2025-10-29 / 2026-03-15 / 2026-04-20
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi Linear 48B（KDA/AttnRes 验证载体）；Kimi K3（架构继承者）
- Benchmark 或真实任务名称: Kimi Linear 内部评测（MMLU/GPQA-Diamond/BBH/Math/HumanEval/MBPP 等）
- K3 的结果: 不适用（K3 技术报告尚未发布；K3 博客称基于 KDA + AttnRes 构建）
- 对比模型及结果: AttnRes vs 标准残差基线：GPQA-Diamond 36.9→44.4、Math 53.5→57.1、HumanEval 59.1→62.2（Kimi Linear 48B/3B、1.4T tokens）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: 无
- 能支持什么: K3 的两项核心架构技术在发布前已有官方开源实现与论文；KDA 生态（FLA、FlashKDA、vLLM prefill-cache 贡献）存在
- 不能证明什么: K3 所用 KDA/AttnRes 与上述公开版本的差异（K3 规模配置未公开）；K3 技术报告内容
- 可信度: 高
- 限制说明: Hugging Face 页面本次未能打开，checkpoint 链接有效性未复核；社区另有多个非官方复现（AbdelStark/attnres、kyegomez/attn_res、hwilner/kimi-delta-attention 等），不应误认为官方

### API-13
- 能力类别: 演进史
- 具体主张: K3 权重许可证类型官方尚未公布；可核验的官方先例是 Kimi K2：其 GitHub 仓库 License 一节明示"Both the code and the model weights are released under the Modified MIT License"，且 K2 在 platform.moonshot.ai 提供 OpenAI/Anthropic 兼容 API。多家第三方（aireiter、koc.com.tw 等）称 K3 将采用 Modified MIT，但官方 K3 博客与 API 文档（本次抓取的版本）均未写明许可证；datalearner 明确记录"许可证需以届时公告为准"。
- 证据等级: A（K2 先例部分）/ D（"K3 = Modified MIT" 的说法）
- 来源名称: MoonshotAI/Kimi-K2 GitHub 仓库 README；对照：datalearner 模型页、aireiter 评测文
- 发布机构或作者: Moonshot AI（Kimi Team）；对照方为第三方
- 原始页面地址: https://github.com/MoonshotAI/Kimi-K2 ；https://www.datalearner.com/ai-models/pretrained-models/kimi-k3 ；https://aireiter.com/blog/kimi-k3
- 发布日期: 2025-07（K2 仓库）；2026-07-16/17（对照页面）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K2（许可证先例）；Kimi K3（许可证未定）
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 许可证未公布（截至 2026-07-17）
- 对比模型及结果: K2 代码与权重均为 Modified MIT
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是（K2 部分）
- 可疑评测条件差异: 不适用（此为来源冲突：第三方"Modified MIT" vs 官方未表态；可能原因是沿用 K2 系列惯例的推断被当作事实传播）
- 能支持什么: "Modified MIT"目前只是有依据的先例推断，不是 K3 的官方承诺；K2 线确有该许可传统
- 不能证明什么: K3 权重的实际许可条款（需等 7 月 27 日前权重仓库挂出 LICENSE 文件）
- 可信度: 高（对"未公布"这一状态的判断）；低（对任何"K3 已确定 Modified MIT"的说法）
- 限制说明: Hugging Face 本次无法访问，未能核查 moonshotai 组织页是否有 K3 预告页或许可字段

### API-14
- 能力类别: 局限与失败
- 具体主张: 截至 2026-07-17，GitHub 上不存在 MoonshotAI/Kimi-K3 仓库（GitHub API 返回 404）；直接抓取该仓库页面也失败。K3 权重尚未在任何官方渠道提供下载，与官方"2026-07-27 前发布"的承诺一致但尚未兑现。
- 证据等级: B（可直接复核的客观状态检查）
- 来源名称: GitHub REST API / GitHub 页面抓取
- 发布机构或作者: GitHub（平台状态）；检查者：本研究员
- 原始页面地址: https://api.github.com/repos/MoonshotAI/Kimi-K3 （HTTP 404）；https://github.com/MoonshotAI/Kimi-K3 （抓取失败）
- 发布日期: 不适用
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 无官方权重仓库
- 对比模型及结果: MoonshotAI 组织现有 38 个公开仓库（2026-07-04 抓取的组织页），含 Kimi-K2、Kimi-Linear、FlashKDA、Attention-Residuals、kimi-code 等
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 否
- 可疑评测条件差异: 无
- 能支持什么: 权重发布承诺截至获取日未兑现，自托管不可行；任何"已可下载 K3 权重"的说法为假
- 不能证明什么: 7 月 27 日前是否会如期发布；是否先在 Hugging Face 而非 GitHub 放出（GitHub 404 不排除 HF 占位页，本次 HF 无法访问）
- 可信度: 高
- 限制说明: 仓库可能在获取后数小时至数日内创建，本状态仅对 2026-07-17 有效

### API-15
- 能力类别: 产品能力
- 具体主张: Kimi 会员四档价格与 K3 上下文档位（二手汇总）：Andante ¥49/月、Moderato ¥99/月、Allegretto ¥199/月、Allegro ¥699/月；Kimi Code 场景：Andante 不可用 K3，Moderato 限 256K，Allegretto（¥199）及以上解锁 1M；Kimi 客户端（App）通用对话场景：仅最高档 Allegro（¥699）可使用 K3 的 1M 上下文。
- 证据等级: C
- 来源名称: V2EX 用户帖（learnku 转载，含官方截图）与掘金综合报道；IT之家报道（档位与上下文，未含价格）
- 发布机构或作者: V2EX 用户"六月的风"（转 www.v2ex.com/t/1227856）；juejin.cn 作者；IT之家
- 原始页面地址: https://learnku.com/articles/92795 ；https://juejin.cn/post/7663016955565621263 ；https://news.qq.com/rain/a/20260716A0C5Z600
- 发布日期: 2026-07-16/17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（App/会员侧，含 K3 Max 变体）
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 档位与上下文如上
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 否（但档位规则与官方 Kimi Code 文档 API-09 一致；价格为社区截图口径）
- 可疑评测条件差异: 不适用
- 能支持什么: 会员侧 256K/1M 分档真实存在（IT之家 A 级媒体 + 官方文档双重印证）；¥49/99/199/699 价格为多源一致说法
- 不能证明什么: 价格的官方页面原文（kimi.com/membership/pricing 本次抓取失败）；年付价格与海外美元会员价
- 可信度: 中
- 限制说明: 价格以社区截图为据，官方会员页为 JS 应用未能直接取证；如需引用建议复核官方会员页

### API-16
- 能力类别: 产品能力
- 具体主张: K3 在 App/客户端侧存在两个变体名："K3 Max"（面向对话与智能体任务）与 "K3 Swarm Max"（面向大规模并行搜索/批处理、多智能体工作流）；二者为产品侧选择项，不对应任何 API 型号 ID（API 仅 `kimi-k3`，Kimi Code 仅 `k3`，见 API-08/09）。
- 证据等级: C
- 来源名称: 多家媒体与社区一致报道（koc.com.tw、wanflow、aireiter、X 平台引用官方发布说明截图）
- 发布机构或作者: 各媒体编辑部 / X 用户 meng shao（@shao__meng）引用官方说明
- 原始页面地址: https://www.koc.com.tw/archives/649553 ；https://www.wanflow.com/blog/20260717-5 ；https://aireiter.com/blog/kimi-k3 ；https://aihot.virxact.com/all?channel=x&page=1
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 Max、Kimi K3 Swarm Max
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 变体命名与定位如"具体主张"
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 否（多源一致引用官方应用内文案，但本次未能在可抓取的官方页面上直接看到这两个名字）
- 可疑评测条件差异: 不适用
- 能支持什么: "K3 Max / K3 Swarm Max"为 App/会员产品线命名，而非 API SKU；上下文档位由会员等级决定（256K/1M，见 API-09/15）
- 不能证明什么: 两个变体是否为不同权重/不同推理配置（无任何官方技术材料说明二者差异）；API 未来是否拆分 SKU
- 可信度: 中
- 限制说明: 官方博客与 API 文档全文均未出现"K3 Max / K3 Swarm Max"字样；变体差异目前无技术披露

### API-17
- 能力类别: 产品能力
- 具体主张: 第三方对 K3 附加费用与托管规格存在相互冲突的说法：①联网搜索单次价格：aireiter 称 $0.004/次（与官方 ¥0.03/次基本一致），buildfastwithai 称 $0.015/次（与官方价不符）；②第三方托管：gmicloud 称其平台上的 K3 托管部署定价对应 262,144 token 上下文，而官方完整规格为 1,048,576。
- 证据等级: C（两家媒体实测/整理类内容，可检查但非官方）
- 来源名称: aireiter《Kimi K3 Pricing》、buildfastwithai《Kimi K3 Review》、gmicloud 博客
- 发布机构或作者: AIReiter；BuildFastWithAI；GMI Cloud
- 原始页面地址: https://aireiter.com/blog/kimi-k3-pricing ；https://www.buildfastwithai.com/blogs/kimi-k3-review ；https://www.gmicloud.ai/zh-tw/blog/kimi-k3-is-here-to-topple-gpt-and-claude-is-it-that-good
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 不适用
- K3 的结果: 官方 API：$3/$15/$0.30 + web_search ¥0.03/次（升级中）；第三方口径见"具体主张"
- 对比模型及结果: 不适用
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 否
- 可疑评测条件差异: 联网搜索价格冲突可能原因：引用不同区域价目、过时快照或单纯笔误；官方页面自标注"文档过时、功能升级中"，三方转载放大了口径混乱；托管上下文差异可能原因：第三方推理部署的显存/成本限制，非官方规格
- 能支持什么: 引用第三方价格汇总时必须回到官方页核对；第三方托管的上下文/价格可与官方 API 不同
- 不能证明什么: 哪家的美元附加费口径最终会与国际区官方一致（国际区 web_search 价格本次未取得）
- 可信度: 中
- 限制说明: 官方 web_search 定价页自述过时，冲突需等升级后文档再裁决

### API-18
- 能力类别: 产品能力
- 具体主张: 开发者成本分析（dev.to/tokenmixai）：按官方价计算，10M 输入+2M 输出/月约 $60（无缓存）；100M 输入+20M 输出/月在 80% 缓存命中时约 $384；并引用 Artificial Analysis 观察——K3 在其评测中产生约 130M 输出 tokens，而可比模型中位数约 63M，在 $15/M 输出价下意味着同一评测规模多出约 $1,005 输出成本，"标价低不等于任务成本低"。
- 证据等级: C
- 来源名称: 《I Did the Math on Kimi K3. The $15 Output Price Isn't the Whole Cost Story.》（dev.to）
- 发布机构或作者: tokenmixai（dev.to 作者）；其中输出量数据转引自 Artificial Analysis
- 原始页面地址: https://dev.to/tokenmixai/i-did-the-math-on-kimi-k3-the-15-output-price-isnt-the-whole-cost-story-3b21
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（`kimi-k3`，发布时仅 max 思考档）
- Benchmark 或真实任务名称: Artificial Analysis 评测套件的输出 token 统计（转引）
- K3 的结果: 约 130M 输出 tokens（AA 评测口径，转引）；场景成本测算见"具体主张"
- 对比模型及结果: 可比模型中位数约 63M 输出 tokens（转引）
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 评测 harness；K3 恒为 max 思考档（发布时无低档位可选，会系统性放大输出量）
- 是否官方自测: 否
- 可疑评测条件差异: K3 仅 max 档、对手模型可低档位运行，输出量对比存在思考强度不对称；AA 评测负载不代表用户真实负载
- 能支持什么: 评估 K3 成本必须按"每任务总 token"而非"每 token 单价"；高输出量是 K3 全 max 思考档下的真实成本风险
- 不能证明什么: 用户具体工作负载的输出膨胀比例；low/high 档上线后的成本曲线
- 可信度: 中
- 限制说明: 130M/63M 为二手转引，本次未直接打开 Artificial Analysis 原始页核对

---

## 附：本次核验发现的来源冲突点汇总

1. **K3 权重许可证**：第三方（aireiter 等）称 "Modified MIT"；官方博客/文档未提许可证；datalearner 与 kimi-k2.org（非官方站）均注明"以届时公告为准"。可能原因：K2 系列（K2/K2.5/K2.6/K2.7 Code、K2 Thinking）确有 Modified MIT 先例，被推断当成事实。裁决：标"未验证"，待权重仓库 LICENSE。
2. **联网搜索单价**：官方 ¥0.03/次（≈$0.004）vs buildfastwithai 的 $0.015/次。可能原因：区域价目/过时快照/笔误；且官方自述 web_search 升级中、文档过时。
3. **"1M 上下文是否同价"**：API 官方 FAQ 明确不按上下文分段计价（flat）；但会员/App 侧按档位限制实际上下文（256K/1M）。这不是冲突而是两条产品线的差异，引用时需分清"API 价目"与"会员权益"。
4. **托管上下文规格**：gmicloud 第三方托管按 262,144 上下文计价 vs 官方 1,048,576 规格——第三方部署限制，非官方口径。
5. **官方文档自身滞后**：platform.moonshot.ai 定价首页抓取时仍只列 K2.5/K2/V1（无 K3）；开放平台 changelog 停在 2025-04-07；国际站由 platform.kimi.ai 同步提供 .md 版本才拿到 K3 价格表。引用官方站时需注意具体页面而非首页。
