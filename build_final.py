# -*- coding: utf-8 -*-
"""第二部分：组装 evidence.json（meta/dimensions/timeline/benchmarks/evidence）与 sources.csv。
dimensions、timeline、benchmarks 由证据整合分析师基于 12 份笔记人工编辑，数字逐条转录。"""
import json, io, os, csv, re
from collections import OrderedDict, Counter

BASE = os.path.dirname(os.path.abspath(__file__))
evidence = json.load(io.open(os.path.join(BASE, "evidence_parsed_draft.json"), encoding="utf-8"))

# ============ dimensions（六维） ============
dimensions = [
 OrderedDict([
  ("id","coding"),("name","长程编程"),
  ("summary","官方 8 项编程 benchmark（厂商自测+混合 harness）显示 K3 居第一梯队；独立侧 AA TB2.1 85.0 / Vals 80.90 / DeepSWE 未上榜低于自报值；SWE-Marathon 与官方榜严重冲突未仲裁；官方案例（24h 内核优化、48h 芯片设计、MiniTriton）无轨迹可核；Frontend Code Arena 偏好榜第 1 与真实任务翻车案例并存。"),
  ("evidenceLevel","充分"),
  ("judgment","K3 编程能力进入前沿第一梯队有官方与独立双向证据，但'最强编程模型'不成立：统一 harness 口径下未见领先 GPT-5.6 Sol/Claude Fable 5 的证据，SWE-Marathon 42.0 与官方榜口径冲突未解，DeepSWE/FrontierSWE/SWE-Marathon 三官方榜均未收录 K3。"),
  ("strongestSupport",["CODE-01","CODE-10","IND-10","IND-08","MED-06"]),
  ("mainCounter",["CODE-07","CODE-02","IND-09","MED-02"]),
  ("vsOldKimi","长程编程不是 K3 首创：K2.6 已有 12–13 小时连续执行与 4,000+ 工具调用案例，K2.7 Code 完成代码专项化；K3 的官方分绝对值大幅上移（如 DeepSWE 榜 K2.6=24%→K2.7 Code=31%→K3 自称 67.3），但伴随整套 benchmark 换血（弃用 SWE-bench Verified/Pro、LiveCodeBench、SciCode），跨代幅度无法用同榜数据完整验证。"),
  ("userMeaning","日常编程可到第一梯队体验，但重度 agentic 编程建议用官方 Kimi Code harness（thinking 历史敏感），成本按'每任务总 token'核算；关键生产任务在独立复现落地前不宜直接替换已验证模型。")
 ]),
 OrderedDict([
  ("id","agent"),("name","Agent 工具调用"),
  ("summary","混合画像：BrowseComp 91.2（官方口径第一）、AutomationBench-AA 52.7%（独立第一）、DeepSearchQA f1 95.0 领先；但 Toolathlon-Verified、APEX-Agents、Job Bench、Office QA Pro 落后 Fable 5 甚至 Opus 4.8；MCPMark、Claw Eval、OSWorld-Verified 三项 K2.6 时代公布过的指标 K3 全部缺席；官方自认 thinking 历史敏感与过度主动两项 agent 侧局限。"),
  ("evidenceLevel","充分"),
  ("judgment","检索/自动化类 agent 任务有官方+独立双向领先证据；但'持续执行最强'不成立——长程 agent 执行（APEX）官方自测仅列对比集第 4–5 名，工具调用正确性（Toolathlon）明确落后，且 K3 表现强依赖 harness 正确回传 thinking 历史。"),
  ("strongestSupport",["AGT-01","IND-04","AGT-05","AGT-20"]),
  ("mainCounter",["AGT-03","AGT-06","AGT-09","AGT-16"]),
  ("vsOldKimi","Agent 定位自 K2（2025-07）即有，Agent Swarm 首发于 K2.5（100 子代理）、K2.6 扩至约 300 子代理并有 5 天自主运维案例；K3 新增的是 Swarm Max 产品变体与更高的单项分数，但 K3 代未公布任何 swarm vs 单 agent 对比分。"),
  ("userMeaning","检索、表格、自动化类任务可以期待前沿表现；接入第三方 agent 框架时优先选已验证兼容的 harness，并在 system prompt/AGENTS.md 中显式约束自主边界。")
 ]),
 OrderedDict([
  ("id","vision"),("name","视觉理解"),
  ("summary","官方 12 项视觉指标中 K3 仅 OmniDocBench 明确第一（ZeroBench 并列），多数行落后 Fable 5 或 Sol；AA 独立复测 MMMU-Pro 80.5 与官方 81.6 方向一致；PerceptionBench 为官方自建且 K3 输 Sol；视频理解无 benchmark，仅有媒体实测（14/16 功能点）；视觉闭环（截图迭代）无第三方完整复现。"),
  ("evidenceLevel","中等"),
  ("judgment","原生视觉达前沿梯队（官方自测口径），文档解析（OmniDocBench）优势方向有官方与案例支持；但'视觉领先'不成立，视频理解与视觉闭环暂无可核验的第三方证据。"),
  ("strongestSupport",["VIS-01","VIS-08","MED-07","MED-06"]),
  ("mainCounter",["VIS-04","VIS-10","VIS-14","VIS-15"]),
  ("vsOldKimi","视觉理解是 K2.5（2026-01）首发能力，K3 是继承+加强：同口径指标 MMMU-Pro 78.5→81.6、MathVision 84.2→94.3、ZeroBench 9.0→23.0；K2.6 的 V* 指标（96.9）在 K3 表中消失未解释。注意 K2.5 仅图像输入，K3/K2.6/K2.7 增加视频输入。"),
  ("userMeaning","截图改代码、文档解析类需求可用且方向领先；不要按'视觉第一'预期；视频理解可用但不完善（时间戳漂移）。")
 ]),
 OrderedDict([
  ("id","research"),("name","深度研究与知识工作"),
  ("summary","AA 独立评测给出两个 Elo 锚点：GDPval-AA v2 1668（总榜第 4、开源第 1）、AA-Briefcase 1548（第 2，差距主要在 presentation 维度）；BrowseComp 91.2 官方口径第一但 BenchLM 快照 Sol 92.2 更高；DeepSearchQA 只报 f1 口径；WideSearch 缺席；Knowledge Work Bench/DECK-Bench 内部不可审计；ASIC 行研报告产出物公开可检查。"),
  ("evidenceLevel","中等"),
  ("judgment","职业知识工作任务达前沿第 2–4 位有独立评测支撑，深度检索（BrowseComp/DeepSearchQA）是强项方向；但内部知识工作基准不可审计，部分指标存在选择性口径披露（f1 vs accuracy）。"),
  ("strongestSupport",["RES-02","RES-03","RES-04","IND-03","RES-15","RES-11"]),
  ("mainCounter",["RES-08","RES-09","RES-10","RES-13","RES-19"]),
  ("vsOldKimi","深度研究产品线（Kimi-Researcher）自 2025-06 运营，K2.5/K2.6 已有 BrowseComp/DeepSearchQA/WideSearch 披露惯例；K3 新增的是 AA 体系 Elo 大幅上移（GDPval-AA 较 K2.6 +477）与 Kimi Work 交互式报告/Widget 产品形态，但 WideSearch 等旧指标未延续披露。"),
  ("userMeaning","行研、检索、报告类任务可作为主力候选；产出物建议抽查事实；对'内部评测领先'类表述保持折扣。")
 ]),
 OrderedDict([
  ("id","context"),("name","长上下文"),
  ("summary","1M token（1,048,576）规格与统一定价为官方 A 级事实；但官方 35 项评测表中没有任何长上下文检索评测（NIAH/RULER/MRCR 缺席，与 K2.5 发布惯例反差）；6.3× 解码加速出自 48B Kimi Linear 研究模型而非 K3 本体；AA-LCR 74.7% 仅覆盖 ~100K 文档；第三方实测仅到 650K tokens；KV cache 占用无法计算。"),
  ("evidenceLevel","薄弱"),
  ("judgment","'有 1M 窗口'是事实，'1M 窗口质量如何'目前几乎没有可核验证据：无官方检索类分数、无 100K 以上独立测量，最远的第三方实测到 650K（表现基本准确）。"),
  ("strongestSupport",["CTX-01","CTX-02","CTX-11","CTX-13"]),
  ("mainCounter",["CTX-07","CTX-08","CTX-15","CTX-10"]),
  ("vsOldKimi","1M 是 K3 真正的新增规格（K2 系为 128K→256K，4 倍提升）；K2.5 发布时曾公布 LongBench v2 61.0 与 AA-LCR 70.0，K3 未延续该披露惯例，长上下文证据反而比上一代发布时更少。"),
  ("userMeaning","API 侧 1M 同价可用，几百 K 级别有可用性旁证；百万级满窗的关键任务建议先做自己的小样本测试；注意 C 端 1M 是付费档位权益（256K/1M 分层）。")
 ]),
 OrderedDict([
  ("id","reasoning"),("name","推理与指令遵循"),
  ("summary","GPQA-Diamond 93.5 官方自测与 AA 独立复测一致；HLE 是官方自认最大短板（无工具 43.5，落后 Fable 5 近 10 分）；AA Intelligence Index 57 列第 4/148；AIME 2026=96.7 仅见于 K2.6 博客回填表、发布表无此行；指令遵循无任何量化 benchmark，官方自认'过度主动'；AA-Omniscience 幻觉率 50.9% 较 K2.6 的 39% 恶化。"),
  ("evidenceLevel","中等"),
  ("judgment","科学推理（GPQA）第一梯队有官方+独立互证；深度知识推理（HLE）明确落后最强闭源；数学竞赛分数（AIME 96.7）无发布表与独立榜单支撑；指令遵循/多步稳定性只有定性证据且偏负面。"),
  ("strongestSupport",["REA-01","REA-09","IND-01","REA-11"]),
  ("mainCounter",["REA-02","REA-03","REA-05","REA-06","USR-15"]),
  ("vsOldKimi","长思考能力首发于 K2 Thinking（2025-11），K3 新增的是'默认且仅 max 思考档'的产品形态；官方口径 GPQA 87.6→90.5→93.5、HLE 无工具 30.1→34.7→43.5 有代际提升，但 AIME/HMMT 从 K3 发布表中整体消失，无法接续比较。"),
  ("userMeaning","复杂推理可用，但所有分数都是 max 档上限（成本与延迟也最高）；对指令边界敏感的场景（不让模型擅自行动）需要显式 prompt 约束。")
 ]),
]

# ============ timeline（五节点） ============
timeline = [
 OrderedDict([("version","K2"),("date","2025-07"),
  ("newCapabilities",["1T/32B MoE 开放权重（Modified MIT）","agentic/工具调用定位确立","128K 上下文"]),
  ("note","纯文本、非思考模型；视觉与长思考尚不存在。SWE-bench Verified (Agentic) 单次 65.8%，为当时开源 SOTA 但仍低于 Claude 4 系列。"),
  ("evidenceIds",["EVO-01","EVO-02"])]),
 OrderedDict([("version","K2.5"),("date","2026-01"),
  ("newCapabilities",["首个原生多模态（图像+视频输入、视觉编程）","Agent Swarm 首发（最多 100 子代理 / 1,500 次工具调用 / 提速 4.5×）","延续 256K 上下文"]),
  ("note","多模态与 Agent Swarm 均非 K3 首创，首发于此；官方曾公布 LongBench v2 61.0、AA-LCR 70.0 等长上下文指标。"),
  ("evidenceIds",["EVO-05","VIS-05","CTX-10","AGT-15"])]),
 OrderedDict([("version","K2.6"),("date","2026-04"),
  ("newCapabilities",["长程代码执行显著加强（12–13 小时连续任务、4,000+ 工具调用）","Agent Swarm 扩至约 300 子代理","多天自主运维（5 天 RL infra agent 案例）","K2 系首次达到 HLE 带工具 54.0"]),
  ("note","长程编程叙事的真正起点；注意其官方博客页面在 K3 发布后被回填 K3 对比表（EVO-08），引用该页数字需警惕。"),
  ("evidenceIds",["EVO-07","AGT-14","REA-16"])]),
 OrderedDict([("version","K2.7 Code"),("date","2026-06"),
  ("newCapabilities",["K2 系首个代码专项模型","仅思考模式（thinking-only）","思考 token 消耗较 K2.6 平均减少约 30%","低价 coding SKU（$0.95/$4.00）"]),
  ("note","专项模型而非全面迭代（官方明示通用工作推荐 K2.6）；Kimi Code Bench v2 62.0 vs K2.6 50.9；发布日期官方页面存在 06-15/06-25 两说。"),
  ("evidenceIds",["EVO-09","API-08"])]),
 OrderedDict([("version","K3"),("date","2026-07"),
  ("newCapabilities",["2.8T 规模与 KDA + AttnRes + Stable LatentMoE 新架构（896 专家激活 16）","100 万 token 上下文（K2 系的 4 倍）","默认且仅 max 思考档","视觉闭环（vision in the loop）与知识工作产品化（Kimi Work Widgets/Dashboard）","K3 Max / K3 Swarm Max 产品变体","承诺 2026-07-27 前开放权重（'首个开放 3T 级'目前仍是承诺）"]),
  ("note","原生视觉、Agent Swarm、长程编程均为继承自 K2.5/K2.6 的加强而非首创；发布仅 1 天，绝大多数分数为官方自测，官方榜单尚未收录。"),
  ("evidenceIds",["EVO-10","EVO-13","OFF-01","OFF-12","OFF-16","API-14"])]),
]

# ============ benchmarks ============
B = []
def bm(id,name,cat,k3,unit,rivals,source,official,harness,thinking,eids,caveat,pos):
    B.append(OrderedDict([("id",id),("name",name),("category",cat),("k3",k3),("unit",unit),
        ("rivals",[OrderedDict([("model",m),("score",s)]) for m,s in rivals]),
        ("source",source),("official",official),("harness",harness),("thinking",thinking),
        ("evidenceIds",eids),("caveat",caveat),("k3position",pos)]))

# ---- coding ----
bm("deepswe-kimicode","DeepSWE（官方自报，KimiCode）","coding",67.5,"分",
   [("GPT-5.6 Sol",73.0),("Claude Fable 5",70.0),("GPT-5.5",67.0),("Claude Opus 4.8",59.0),("GLM-5.2",46.2)],
   "Kimi 官方博客大表",True,"KimiCode（对比模型各自最佳 harness）","max",
   ["OFF-02","CODE-01","CODE-02"],
   "K3 为厂商自测，截至 2026-07-17 未出现在 DeepSWE 官方榜；GLM-5.2 官方榜为 44%±2%，Kimi 表取 GLM 博客自报 46.2；K3 用自家 KimiCode、对手取各自最优 harness，条件不对等。","落后")
bm("deepswe-minisweagent","DeepSWE（mini-SWE-agent 统一 harness）","coding",67.3,"分",
   [("GPT-5.6 Sol (max)",73.0),("Claude Fable 5 (max)",70.0),("GPT-5.5 (xhigh)",67.0),("Claude Opus 4.8 (max)",59.0),("Kimi K2.7 Code",31.0)],
   "DeepSWE 官方榜（对比列）+ Kimi 官方脚注（K3 值）",False,"mini-SWE-agent（固定 commit adfe2023，2.5h 上限）","max",
   ["CODE-02","CODE-03","MED-01"],
   "K3 的 67.3 来自 Kimi 脚注转述、官方榜（15 模型，更新至 2026-07-16）无 K3 行；若属实约与 GPT-5.5 同档；对手分数带 95% 置信区间（±2%~±6%）。","落后")
bm("programbench","Program Bench（Raw Pass Rate）","coding",77.8,"分",
   [("GPT-5.6 Sol",77.6),("Claude Fable 5",76.8),("Claude Opus 4.8",71.9),("GPT-5.5",70.8),("GLM-5.2",63.7)],
   "Kimi 官方博客大表（对比列引自 vals.ai）",True,"KimiCode","max",
   ["OFF-02","CODE-05","MED-04"],
   "77.8 是隐藏测试平均通过率（Raw Pass Rate）而非完全解决率——Fully Resolved 口径下 Fable 5 也仅 4/200；ProgramBench 作者 Ofir Press 公开批评该口径夸大实用性；K3 未出现在 vals.ai 页面。","领先")
bm("terminalbench21-official","Terminal Bench 2.1（官方自报，KimiCode）","coding",88.3,"分",
   [("GPT-5.6 Sol",88.8),("Claude Fable 5",84.6),("Claude Opus 4.8",84.6),("GPT-5.5",83.4),("GLM-5.2",82.7)],
   "Kimi 官方博客大表",True,"KimiCode（对比模型取各自最佳 harness 最优分）","max",
   ["OFF-02","CODE-01","CODE-04"],
   "K3 只报 KimiCode 单 harness 分，对比模型跨 harness 取最优（Fable/Opus 引自 AA/Terminus 2，GPT 系引自 OpenAI 博客/Codex）；同一指标另有 AA 85.0、Vals 80.90 两个独立口径，三者不可混用。","居中")
bm("terminalbench21-aa","Terminal-Bench v2.1（AA 独立，Terminus 2）","coding",85.0,"分",
   [("GPT-5.6 Sol (xhigh)",89.5),("GPT-5.6 Terra (max)",88.0),("GPT-5.6 Sol (max)",88.0)],
   "Artificial Analysis（经 benchlm 镜像转引）",False,"Terminus 2 + e2b，pass@1 avg@3","max（K3 仅 max 档）",
   ["CODE-04","CODE-11","IND-16"],
   "K3 的 85.0 经 benchlm 镜像转引 AA（标注 2026-07-15/16 核实），AA 页面图表 JS 渲染未能直接核到；与官方自报 88.3 差 3.3 分，主要嫌疑为 harness 差异。","落后")
bm("terminalbench21-vals","Terminal-Bench 2.1（Vals 托管，Terminus 2）","coding",80.90,"分",
   [("GPT-5.6 Sol",85.77),("Claude Fable 5",80.52)],
   "Vals AI（经 BenchLM 镜像）",False,"Terminus 2 + daytona（时间限制；Fable 含 Opus 4.8 回退）","max（K3 仅 max 档）",
   ["IND-09","MED-10"],
   "取自 BenchLM 对 Vals 的镜像快照（Vals 结果表 JS 渲染）；Vals 页面 Key Takeaways 文本未含 K3/Sol（疑似未更新）；与官方 88.3 差约 7.4 分——harness 影响的具体量化案例。","居中")
bm("frontierswe","FrontierSWE（支配率，官方重算）","coding",81.2,"分",
   [("Claude Fable 5",86.6),("GPT-5.6 Sol",71.3),("GLM-5.2",67.3),("Claude Opus 4.8",66.7),("GPT-5.5",64.9)],
   "Kimi 官方博客大表（官方脚本重算）",True,"KimiCode（Sol 为 Codex）","max",
   ["OFF-02","CODE-06"],
   "K3 未上官方榜；支配率为 Moonshot 用官方脚本重算（截至 2026-07-16），与官方榜展示口径系统性差 3–6 分（官方榜 Fable 89% vs 重算 86.6）。","落后")
bm("swe-marathon","SWE Marathon（官方自报）","coding",42.0,"分",
   [("Claude Opus 4.8",40.0),("GPT-5.6 Sol",39.0),("Claude Fable 5",35.0),("GPT-5.5",14.0),("GLM-5.2",13.0)],
   "Kimi 官方博客大表",True,"Claude Code（Sol 用 Codex）","max",
   ["OFF-02","CODE-07","CODE-16"],
   "最大冲突点：官方榜（二元 pass@1）为 Grok 4.5 29.0 / Opus 26.0 / Fable 24.0 / GPT-5.5 12.0 / GLM 13.0 / K2.6 0.0，且官方榜无 K3 与 Sol 行；Kimi 未披露计分口径（二元 vs 部分分）与 trial 数；仅 20 任务小样本，'K3 第一'按官方榜口径不成立。","领先")
bm("posttrainbench","PostTrainBench","coding",36.6,"分",
   [("Claude Fable 5",41.4),("GPT-5.6 Sol",34.6),("GLM-5.2",34.3),("Claude Opus 4.8",34.1),("GPT-5.5",28.4)],
   "Kimi 官方博客大表（footnote 6）",True,"Claude Code（K3/Fable）、Codex（Sol）；官方 Harbor 实现 3 次平均","max",
   ["OFF-02","CODE-08"],
   "K3/Fable/Sol 三行由 Moonshot 自测，GLM/GPT-5.5/Opus 三行采用官方结果；Fable 5 被拒请求自动 fallback 到 Opus 4.8，'Fable 41.4'实为混合体成绩。","居中")
bm("mls-bench","MLS Bench（Lite）","coding",48.3,"分",
   [("Claude Fable 5",49.9),("GPT-5.6 Sol",46.2),("Claude Opus 4.8",42.8),("GLM-5.2",40.4),("GPT-5.5",35.5)],
   "Kimi 官方博客大表",True,"KimiCode","max",
   ["OFF-02","CODE-01"],
   "官方自测（KimiCode harness），对比列来源混杂；无第三方复现。","居中")
bm("kcb2","Kimi Code Bench 2.0（内部）","coding",72.9,"分",
   [("Claude Fable 5",76.9),("Claude Opus 4.8",71.7),("GPT-5.5",69.0),("GPT-5.6 Sol",64.8),("GLM-5.2",64.2)],
   "Kimi 官方博客大表（footnote 8）",True,"KimiCode + Claude Code 双 harness（K3）","max",
   ["OFF-02","CODE-09","RES-13"],
   "内部基准，数据集与验证器未公开，无法独立审计；K3 用双 harness 而对手单 harness，未说明取均值还是取优。","居中")
bm("aa-coding-index","AA Coding Index","coding",76.24,"分",
   [("GPT-5.6 Terra",76.7),("GLM-5.2",68.8),("Qwen3.7 Max",66.0)],
   "Artificial Analysis（经 AA X 帖与 BenchLM 镜像双源一致）",False,"AA 自有管线（官方 API）","max（K3 仅 max 档）",
   ["CODE-11","IND-16","MED-10"],
   "指数构成权重未公开；镜像四舍五入口径 76.2。","居中")
bm("aa-scicode","AA-SciCode","coding",58.7,"分",
   [("GLM-5.2",50.5)],
   "Artificial Analysis（经 BenchLM 镜像转引）",False,"AA 自有管线","max（K3 仅 max 档）",
   ["CODE-11","IND-16"],
   "单镜像来源，对比数据有限；注意与 K2.6 博客回填表中'AIME 96.7'无关，此为 SciCode。","居中")

# ---- agent ----
bm("toolathlon","Toolathlon-Verified","agent",73.2,"分",
   [("Claude Fable 5",77.9),("Claude Opus 4.8",76.2),("GPT-5.6 Sol",74.9),("GPT-5.5",73.5),("GLM-5.2",59.9)],
   "Kimi 官方博客大表",True,"未单独注明（三种 harness 之一）","max",
   ["OFF-03","AGT-03"],
   "官方自测且主动公布的落后项；各模型 harness 与工具配置未逐条披露，harness 对工具调用类任务影响大。","落后")
bm("mcp-atlas","MCP Atlas","agent",84.2,"分",
   [("Claude Fable 5",84.7),("GPT-5.6 Sol",83.6),("Claude Opus 4.8",83.6),("GPT-5.5",82.8),("GLM-5.2",82.6)],
   "Kimi 官方博客大表",True,"500 题公开子集、100 轮上限、Gemini 3.1 Pro 任裁判","max",
   ["OFF-03","AGT-04"],
   "LLM-as-judge（第三方模型裁判），裁判偏好可能系统性影响分数；头部 5 名差距仅 2.1 分。","居中")
bm("automation-bench","Automation Bench（官方口径，600 题公开子集）","agent",30.8,"分",
   [("GPT-5.6 Sol",29.7),("Claude Fable 5",29.1),("Claude Opus 4.8",27.2),("GPT-5.5",22.7),("GLM-5.2",12.9)],
   "Kimi 官方博客大表",True,"按官方 GitHub 设置","max",
   ["OFF-03","AGT-05"],
   "绝对分数低（30.8/100 量级），头部差距 1–3 分统计意义未知；与 AA 同名评测（657 题、52.7%）任务集与指标口径不同，不可互换。","领先")
bm("automationbench-aa","AutomationBench-AA（657 题）","agent",52.7,"分",
   [("Grok 4.5 (high)",51.4),("GPT-5.6 Sol (max)",51.2)],
   "Artificial Analysis（AA 页面原文）",False,"AA 自有实现，程序化终态评分（违规清零）","max（K3 仅 max 档）",
   ["IND-04","AGT-05"],
   "前三名差距仅 1.3–1.5 分，单次运行噪声可改变名次；K3 的 Objectives Completed 子项 75% 为第 2（Grok 4.5 80% 第 1）——总分第一部分来自更少违规。","领先")
bm("job-bench","Job Bench","agent",52.9,"分",
   [("Claude Fable 5",57.4),("Claude Opus 4.8",48.4),("GPT-5.6 Sol",46.5),("GLM-5.2",43.4),("GPT-5.5",38.3)],
   "Kimi 官方博客大表",True,"未单独注明","max",
   ["OFF-03","AGT-20"],
   "官方自测；落后 Fable 5 但领先其余对比模型。","居中")
bm("apex-agents","APEX-Agents","agent",37.6,"分",
   [("Claude Fable 5",43.3),("GPT-5.6 Sol",39.9),("Claude Opus 4.8",39.4),("GPT-5.5",38.5),("GLM-5.2",35.6)],
   "Kimi 官方博客大表",True,"未单独注明","max",
   ["OFF-03","AGT-06"],
   "官方自测公布的不利项：长程 agent 执行上 K3 仅列对比集第 5；未注明是否沿用 K2.6 时期 452/480 题子集。","落后")
bm("tau3-banking","τ³-Banking（AA）","agent",33.4,"分",
   [],
   "Artificial Analysis（经 BenchLM 镜像转引）",False,"AA 自有评测管线","max（K3 仅 max 档）",
   ["AGT-08","IND-05"],
   "缺对比数据，无法判断相对位置；AA 页面分数 JS 渲染，数字经单镜像转引。","居中")

# ---- research ----
bm("browsecomp-300k","BrowseComp（300K 压缩策略）","research",91.2,"分",
   [("GPT-5.6 Sol",90.4),("Claude Fable 5",88.0),("GPT-5.5",84.4),("Claude Opus 4.8",84.3)],
   "Kimi 官方博客大表（footnote 13）",True,"单 agent + Claude 模型卡同款 300K 触发上下文压缩","max",
   ["OFF-03","AGT-01","RES-11","CTX-08"],
   "91.2 恰恰使用了 300K 压缩策略（Quickstart 却称'无压缩'，官方两页面口径冲突）；对比分数引自 Anthropic/OpenAI 发布页；BenchLM 快照显示 Sol 92.2 更高——'K3 第一'只在官方选用的快照下成立。","领先")
bm("browsecomp-1m","BrowseComp（1M 无上下文管理）","research",90.4,"分",
   [("GPT-5.6 Sol（官方引用口径）",90.4),("Claude Fable 5（官方引用口径）",88.0)],
   "Kimi 官方博客脚注",True,"1M 窗口、不做任何上下文管理","max",
   ["AGT-01","CTX-08","OFF-18"],
   "官方主动披露的对照口径；与 Sol 官方引用值 90.4 持平，但对比模型的上下文管理策略未知，不能视为同条件对比。","居中")
bm("gdpval-aa","GDPval-AA v2（Elo）","research",1668,"Elo",
   [("Claude Fable 5 (max)",1760),("GPT-5.6 Sol (max)",1743),("GPT-5.6 Sol (xhigh)",1702),("Claude Opus 4.8",1600),("GLM-5.2 (max)",1514),("GPT-5.5 (xhigh)",1493)],
   "Artificial Analysis（官方博客脚注 14 转引；AA 榜单核验）",False,"AA Stirrup agentic loop（shell+web，Gemini 3 Pro Preview 盲评，Bradley-Terry Elo）","max（K3 仅 max 档）",
   ["RES-02","RES-03","IND-03","AGT-07"],
   "Elo 随模型池漂移：Fable 在官方表 1760 / officechai 1750 / llm-stats 1815 三口径；VentureBeat 报 K3=1687 与官方/AA 1668 不符（未核到来源）；K3 CI ±31，与 Sol (xhigh) 差距约 1σ 边缘；AA 私有实现不可逐题复核。","落后")
bm("aa-briefcase","AA-Briefcase（Elo）","research",1548,"Elo",
   [("Claude Fable 5",1583),("GPT-5.6 Sol",1495),("Claude Opus 4.8",1354),("GLM-5.2",1260),("GPT-5.5",1158)],
   "Artificial Analysis（官方博客脚注 14 转引）",False,"AA 私有长程知识工作评测（rubric 通过率+分析质量+呈现质量合成 Elo）","max（K3 仅 max 档）",
   ["RES-04","RES-05","REA-10"],
   "AA 私有评测（任务不公开）；AA 现值 1547 比官方发布快照 1548 低 1 分（Elo 漂移）；媒体口径 1527 未核到来源；AA 指出 K3 与 Fable 的差距主要在 presentation 维度。","居中")
bm("deepsearchqa","DeepSearchQA（f1）","research",95.0,"分",
   [("Claude Fable 5",94.2),("Claude Opus 4.8",93.1)],
   "Kimi 官方博客大表",True,"无任何脚注披露","max",
   ["OFF-03","RES-08","AGT-20"],
   "官方只公布 f1 口径、accuracy 未公布（K2.6 时代两口径相差 9.5 分），存在选择性披露嫌疑；GPT 系与 GLM 无对比分；无第三方复测。","领先")
bm("spreadsheetbench2","SpreadsheetBench 2","research",34.8,"分",
   [("Claude Fable 5",34.7),("GPT-5.6 Sol",32.4),("Claude Opus 4.8",31.6),("GPT-5.5",29.1),("GLM-5.2",28.1)],
   "Kimi 官方博客大表（footnote 10）",True,"Claude Code（K3/GLM/Claude 系）、Codex（GPT 系）","max",
   ["OFF-03","RES-06","RES-07"],
   "K3 与 Fable 仅差 0.1 分、无置信区间，单题可逆转；对手分数带 *（含义未展开）；BenchLM 仅作 display-only 收录且榜上只有 K3 一家，'第一'暂无竞争语境。","领先")
bm("office-qa-pro","Office QA Pro","research",63.3,"分",
   [("Claude Fable 5",69.9),("Claude Opus 4.8",63.9),("GPT-5.6 Sol",63.2),("GPT-5.5",60.9),("GLM-5.2",41.4)],
   "Kimi 官方博客大表",True,"整个 PDF 语料渲染为纯图片（无机器可读文本）；Claude Code / Codex 分组","max",
   ["OFF-03","AGT-20"],
   "纯视觉输入的特殊条件；对手分数带 *（含义未展开）；harness 按厂商分治，交叉比较有系统性偏差风险。","落后")
bm("deck-bench","DECK-Bench（内部）","research",73.5,"分",
   [("GPT-5.6 Sol",74.7),("Claude Fable 5",73.0),("GLM-5.2",68.6),("GPT-5.5",68.2),("Claude Opus 4.8",66.9)],
   "Kimi 官方博客大表",True,"未披露","max",
   ["OFF-03","RES-12","RES-13"],
   "内部基准：测什么、多少任务、如何打分均未披露，无法独立审计；K3 在自家基准上仍输 Sol，反而增加些许可信度。","居中")

# ---- vision ----
bm("mmmu-pro","MMMU-Pro","vision",81.6,"分",
   [("GPT-5.6 Sol",83.0),("Claude Fable 5",81.2),("GPT-5.5",81.2),("Claude Opus 4.8",78.9)],
   "Kimi 官方博客大表",True,"官方协议（保持输入顺序、图前置），3 次平均","max",
   ["OFF-05","VIS-01","VIS-08"],
   "官方自测 avg@3；AA 独立复测 80.5（-1.1 分，见 aa-mmmu-pro 条）；GLM-5.2 视觉行全部缺测。","居中")
bm("mmmu-pro-py","MMMU-Pro w/ python","vision",83.4,"分",
   [("Claude Fable 5",86.5),("GPT-5.6 Sol",84.6),("Claude Opus 4.8",82.7),("GPT-5.5",83.2)],
   "Kimi 官方博客大表",True,"允许代码辅助（各家 python 使用深度未统一披露）","max",
   ["OFF-05","VIS-01"],
   "带 python 项 K3 普遍落后 Fable 5；代码辅助深度不对称。","落后")
bm("mathvision","MathVision","vision",94.3,"分",
   [("GPT-5.6 Sol",95.8),("Claude Fable 5",94.8),("GPT-5.5",92.2),("Claude Opus 4.8",86.7)],
   "Kimi 官方博客大表",True,"3 次平均","max",
   ["OFF-05","VIS-01","VIS-07"],
   "MathVision 官方榜（抓取于 2026-07-17）未收录 K3；官方榜现榜首 GPT-5.4 w/Python 96.1 为第三方评测口径，条件不同不可直接比；注意 94.3 是不带 python 的分数（媒体常误标为 w/ python）。","居中")
bm("mathvision-py","MathVision w/ python","vision",97.8,"分",
   [("Claude Fable 5",98.6),("GPT-5.6 Sol",97.8),("Claude Opus 4.8",97.1),("GPT-5.5",96.8)],
   "Kimi 官方博客大表",True,"允许代码辅助","max",
   ["OFF-05","VIS-01","VIS-07"],
   "若属实，97.8 将超 MathVision 官方榜现榜首 96.1，但截至 2026-07-17 未获榜单方收录；与 Sol 持平、落后 Fable 0.8 分。","居中")
bm("charxiv","CharXiv RQ","vision",84.8,"分",
   [("Claude Fable 5",88.9),("GPT-5.6 Sol",84.6),("GPT-5.5",84.1),("Claude Opus 4.8",80.5)],
   "Kimi 官方博客大表",True,"3 次平均","max",
   ["OFF-05","VIS-01"],
   "官方自测；落后 Fable 5 约 4 分。","居中")
bm("charxiv-py","CharXiv RQ w/ python","vision",91.3,"分",
   [("Claude Fable 5",93.5),("Claude Opus 4.8",89.9),("GPT-5.6 Sol",89.1),("GPT-5.5",89.0)],
   "Kimi 官方博客大表",True,"允许代码辅助","max",
   ["OFF-05","VIS-01"],
   "官方自测。","居中")
bm("babyvision","BabyVision w/ python","vision",85.7,"分",
   [("Claude Fable 5",90.5),("GPT-5.6 Sol",88.9),("GPT-5.5",83.6),("Claude Opus 4.8",81.2)],
   "Kimi 官方博客大表",True,"允许代码辅助","max",
   ["OFF-05","VIS-01"],
   "官方自测；落后 Fable 5 达 4.8 分。","居中")
bm("zerobench","ZeroBench_main（pass@5）","vision",23.0,"分",
   [("Claude Fable 5",23.0),("GPT-5.5",22.0),("GPT-5.6 Sol",17.0),("Claude Opus 4.8",17.0)],
   "Kimi 官方博客大表",True,"按官方设置跑 5 次取 pass@5","max",
   ["OFF-05","VIS-01"],
   "与 Fable 并列第一；pass@5 口径；绝对分数低说明任务对全部模型极难，区分度有限。","领先")
bm("zerobench-py","ZeroBench w/ python（pass@5）","vision",41.0,"分",
   [("Claude Fable 5",46.0),("GPT-5.5",41.0),("GPT-5.6 Sol",35.0),("Claude Opus 4.8",34.0)],
   "Kimi 官方博客大表",True,"允许代码辅助","max",
   ["OFF-05","VIS-01"],
   "官方自测；落后 Fable 5。","居中")
bm("worldvqa","WorldVQA ForceAnswer","vision",51.0,"分",
   [("Claude Fable 5",56.7),("GPT-5.6 Sol",41.8),("Claude Opus 4.8",39.1),("GPT-5.5",38.5)],
   "Kimi 官方博客大表",True,"3 次平均","max",
   ["OFF-05","VIS-01"],
   "官方自测；列第二、落后 Fable 5。","居中")
bm("omnidocbench","OmniDocBench","vision",91.1,"分",
   [("Claude Fable 5",89.8),("GPT-5.5",89.4),("Claude Opus 4.8",87.9),("GPT-5.6 Sol",85.8)],
   "Kimi 官方博客大表",True,"3 次平均","max",
   ["OFF-05","VIS-01","VIS-15"],
   "官方榜（opendatalab）未收录 K3；该 benchmark 复现对推理管线高度敏感（社区 issue 实证官方 94.6 本地复现仅 93）；K2.5 用的是 OmniDocBench 1.5，版本口径待技术报告澄清。","领先")
bm("perceptionbench","PerceptionBench（官方自建）","vision",58.5,"分",
   [("GPT-5.6 Sol",59.7),("Claude Fable 5",57.2),("GPT-5.5",55.8),("Claude Opus 4.8",47.2)],
   "Kimi 官方博客大表（footnote 16）",True,"3 次平均","max",
   ["OFF-05","VIS-04"],
   "官方自建内部基准（3,000 题、10 项原子感知），无公开数据集、无法独立审计；所有受测模型均未过 60%；K3 在自家基准上输 Sol，降低粉饰嫌疑但不构成独立证据。","居中")
bm("aa-mmmu-pro","AA-MMMU-Pro（独立复测）","vision",80.5,"分",
   [("Gemini 3.5 Flash (high)",84.0),("GPT-5.6 Sol (max)",83.0),("Gemini 3.1 Pro Preview",82.4),("Grok 4.5 (high)",80.4)],
   "Artificial Analysis（经 kingy.ai 与 benchlm 两处独立转引互证）",False,"AA 自有评测管线","max（K3 仅 max 档）",
   ["VIS-08","IND-16"],
   "两处转引相互印证但非 AA 原页直读；与官方 81.6 差 1.1 分，方向一致、幅度存疑。","居中")

# ---- context ----
bm("aa-lcr","AA-LCR 长上下文推理","context",74.7,"分",
   [("GPT-5.2 Codex (xhigh)",75.7),("GPT-5 (high)",75.6),("GPT-5.1 (high)",75.0)],
   "Artificial Analysis AA-LCR 排行榜",False,"100 道人工设计问题、文档集 10k–100k tokens、LLM 判分、avg@3","max（K3 仅 max 档）",
   ["CTX-11"],
   "AA 页面正文（GPT-5.2 Codex 75.7 最高）与 FAQ（K3 74.7 为已公布结果中最高）内部矛盾；文档最长约 100K tokens，远未触达 1M 上限——验证的是长文档推理而非百万 token 检索。","居中")

# ---- reasoning ----
bm("gpqa","GPQA-Diamond","reasoning",93.5,"分",
   [("GPT-5.6 Sol",94.1),("GPT-5.5",93.5),("Claude Fable 5",92.6),("GLM-5.2",91.2),("Claude Opus 4.8",91.0)],
   "Kimi 官方博客大表",True,"无 agent harness；temp 1.0 / top-p 1.0","max",
   ["OFF-04","REA-01","REA-05"],
   "官方自测；K2.6 博客回填预览表另载 K3=91.2，两个官方页面差 2.3 分未解释；AA 独立复测（镜像行）同为 93.5 与官方一致。","居中")
bm("hle-full","HLE-Full（无工具）","reasoning",43.5,"分",
   [("Claude Fable 5",53.3),("Claude Opus 4.8",49.8),("GPT-5.6 Sol",44.5),("GPT-5.5",41.4)],
   "Kimi 官方博客大表",True,"未披露运行次数与方差","max",
   ["OFF-04","REA-02","RES-10"],
   "对手 Opus/GPT-5.5 分数带 *（条件未明）；AA 独立测 K3 HLE 44.3 与官方无工具值接近；历史教训：K2 官方 HLE 自报与独立复测曾差 21 分。","落后")
bm("hle-tools","HLE-Full w/ tools","reasoning",56.0,"分",
   [("Claude Fable 5",63.0),("GPT-5.6 Sol",58.0),("Claude Opus 4.8",57.9),("GPT-5.5",52.2)],
   "Kimi 官方博客大表",True,"工具集、上下文管理、最大生成长度均未披露","max",
   ["OFF-04","REA-02","RES-10"],
   "K2.6 页面回填表另载 K3 HLE=58.7，与本表两个口径（43.5/56.0）都对不上；对手带 * 分条件未明。","落后")
bm("aime2026-backfill","AIME 2026（仅见于 K2.6 博客回填表）","reasoning",96.7,"分",
   [("GPT-5.4",95.0),("Gemini 3.1 Pro",94.2),("Claude Opus 4.6",92.8),("Kimi K2.6（回填表口径）",93.3)],
   "Kimi K2.6 官方博客（K3 发布后回填的对比表）",True,"无任何脚注（无 harness、无思考强度标注）","未标注",
   ["REA-03","REA-04","EVO-08"],
   "K3 发布日官方评测表不含 AIME/HMMT 行，96.7 无发布表支撑；回填表对比对象为上一代（GPT-5.4/Opus 4.6），且表内 K2.6 数字与 K2.6 主表自相矛盾；MathArena 独立数学榜单未见 K3。","居中")
bm("aa-intelligence-index","AA Intelligence Index v4.1","reasoning",57.1,"分",
   [("Claude Fable 5",60.0),("GPT-5.6 Sol (max)",59.0),("GPT-5.6 Sol (xhigh)",58.0),("Claude Opus 4.8",56.0),("GPT-5.6 Sol (high)",56.0),("GLM-5.2 (max)",51.0)],
   "Artificial Analysis 总榜与 K3 模型页",False,"AA 自有管线（9 项合成，部分为私有实现）","max（K3 仅 max 档）",
   ["IND-01","REA-09","CODE-11","AGT-19"],
   "合成指数（GDPval-AA、τ³-Banking、TB2.1、SciCode、HLE、GPQA、CritPt、AA-Omniscience、AA-LCR）；K3 总榜第 4/148（模型页口径 #4/189）——中文媒体'第 3'为家族去重口径；权重未发布故 AA 暂标 proprietary。","居中")
bm("aa-omniscience","AA-Omniscience（知识问答准确率/幻觉率）","reasoning",46.0,"分",
   [("Kimi K2.6（准确率）",33.0)],
   "Artificial Analysis（经 BenchLM 镜像与 h89.cn/Willison 转述）",False,"AA 特定知识问答评测（自信但答错计入幻觉）","max（K3 仅 max 档）",
   ["IND-16","USR-15","MED-05"],
   "幻觉率 K3 50.9% vs K2.6 39%——'敢答但答错'的口径使更强模型可能系统性偏高，不能直接等同可靠性退化；镜像转引，未见原始测量集。","落后")
bm("lmarena-text","LMArena 文本总榜（Elo）","reasoning",1486,"Elo",
   [],
   "LMArena / Arena.ai（经 BenchLM 与 rohitai 快照转引）",False,"众包盲投 pairwise 偏好（非正确率）","max（K3 仅 max 档）",
   ["REA-11","IND-11"],
   "初步榜 3,026 票、CI ±10.8、排名区间 #4–27（约第 9）；与前端榜第 1 形成反差——'K3 Arena 第一'必须限定榜单；arena.ai 直连 403，数字经镜像三处一致。","居中")
bm("frontend-arena","Frontend Code Arena（Elo）","reasoning",1679,"Elo",
   [("Claude Fable 5",1631),("GPT-5.6 Sol",1618),("GLM-5.2",1587)],
   "Arena.ai 官方公告（经 BenchLM/rohitai 三处一致转引）",False,"众包盲投、初步榜","max（K3 仅 max 档）",
   ["IND-10","REA-11","MED-16","MED-04"],
   "偏好投票偏向视觉惊艳度（'Frontendmaxxing 是新的 sycophancy'质疑）；初步榜 1,757 票、CI ±17；7 个前端域中 6 个第 1、游戏域第 2（次于 Fable 5）；较 K2.6 第 18 名跃升。","领先")
bm("vals-index","Vals Index v1.2","reasoning",74.70,"分",
   [("Claude Fable 5",75.1),("GPT-5.6 Sol",73.1)],
   "Vals AI 模型页",False,"Vals 自跑私有+托管任务加权合成（金融/法律/软件/医疗）","max（K3 仅 max 档）",
   ["IND-08"],
   "K3 为 74.70%±0.96，与第 1 名差 0.4 分小于误差范围；存在一个分榜仅 16/73；偏重金融+编码，非全能力榜。","居中")
bm("swe-bench-verified-vals","SWE-bench Verified（Vals 托管口径）","coding",95.10,"分",
   [],
   "Vals AI（经其首页摘要与模型页）",False,"Vals 自跑托管","max（K3 仅 max 档）",
   ["IND-08"],
   "Vals 首页摘要列出的 K3 最强子项；未见对比列数值；这是 K3 官方大表完全缺席的 SWE-bench 系列中唯一的第三方数据点。","居中")

# ============ sources.csv ============
CANON_RULES = [
 ("kimi.com/blog/kimi-k3", "Kimi K3 官方技术博客", "官方博客"),
 ("kimi.com/zh-cn/blog/kimi-k3", "Kimi K3 官方技术博客", "官方博客"),
 ("kimi.com/blog/kimi-k2-6", "Kimi K2.6 官方技术博客", "官方博客"),
 ("kimi.com/blog/kimi-k2-5", "Kimi K2.5 官方技术博客", "官方博客"),
 ("kimi.com/blog/agent-swarm", "Kimi Agent Swarm 官方博客", "官方博客"),
 ("kimi.com/blog/perception", "PerceptionBench 官方博客", "官方博客"),
 ("kimi.com/resources/kimi-k2-7-code", "Kimi K2.7 Code 官方资源页", "官方博客"),
 ("platform.kimi", "Kimi API 开放平台官方文档", "API文档"),
 ("platform.moonshot", "Kimi API 开放平台官方文档", "API文档"),
 ("kimi.com/code/docs", "Kimi Code 官方文档", "API文档"),
 ("kimi.com/zh-cn/help", "Kimi 官方帮助文档", "API文档"),
 ("kimi.com/zh-cn/ai-models", "Kimi 官网模型页", "官方博客"),
 ("kimi.com/ai-models", "Kimi 官网模型页", "官方博客"),
 ("kimi.com/membership", "Kimi 会员定价页（未取到正文）", "API文档"),
 ("moonshot.ai", "moonshot.ai 官网", "官方博客"),
 ("moonshotai.github.io", "MoonshotAI GitHub Pages", "官方GitHub"),
 ("github.com/MoonshotAI", "MoonshotAI GitHub 组织", "官方GitHub"),
 ("github.com/moonshotai", "MoonshotAI GitHub 组织", "官方GitHub"),
 ("api.github.com", "GitHub REST API 状态检查", "官方GitHub"),
 ("huggingface.co", "Hugging Face（本次未能访问）", "模型托管"),
 ("artificialanalysis.ai", "Artificial Analysis", "排行榜"),
 ("benchlm.ai", "BenchLM 聚合榜", "排行榜"),
 ("vals.ai", "Vals AI", "排行榜"),
 ("llm-stats.com", "llm-stats.com 聚合榜", "排行榜"),
 ("deepswe.datacurve.ai", "DeepSWE 官方榜（Datacurve）", "排行榜"),
 ("frontierswe.com", "FrontierSWE 官方榜（Proximal）", "排行榜"),
 ("swe-marathon.org", "SWE-Marathon 官方榜（Abundant AI）", "排行榜"),
 ("tbench.ai", "Terminal-Bench 官方榜", "排行榜"),
 ("mathllm.github.io", "MathVision 官方榜", "排行榜"),
 ("mmmu-benchmark.github.io", "MMMU 官方站", "排行榜"),
 ("livebench.ai", "LiveBench", "排行榜"),
 ("github.com/LiveBench", "LiveBench GitHub", "排行榜"),
 ("matharena.ai", "MathArena（ETH Zurich）", "排行榜"),
 ("github.com/eval-sys/mcpmark", "MCPMark 官方仓库", "排行榜"),
 ("github.com/opendatalab", "OmniDocBench 官方仓库", "排行榜"),
 ("labs.scale.com", "Scale/CAIS HLE 榜单", "排行榜"),
 ("arena.ai", "Arena.ai（LMArena）", "排行榜"),
 ("lmarena", "Arena.ai（LMArena）", "排行榜"),
 ("openrouter.ai", "OpenRouter 模型页", "模型托管"),
 ("arxiv.org", "arXiv 论文", "论文"),
 ("aireiter.com", "AIReiter（API 聚合站博客）", "媒体实测"),
 ("nxcode.io", "NxCode 评测指南", "媒体实测"),
 ("latent.space", "Latent Space AINews", "媒体报道"),
 ("simonwillison.net", "Simon Willison 博客", "个人博客"),
 ("buildfastwithai.com", "Build Fast with AI", "媒体实测"),
 ("venturebeat.com", "VentureBeat", "媒体报道"),
 ("huxiu.com", "虎嗅", "媒体实测"),
 ("163.com", "网易/网易号", "媒体报道"),
 ("sina", "新浪财经/新浪科技", "媒体报道"),
 ("geekpark.net", "极客公园", "媒体报道"),
 ("cnblogs.com", "博客园", "自媒体"),
 ("segmentfault.com", "SegmentFault", "媒体报道"),
 ("felloai.com", "FelloAI", "媒体报道"),
 ("linkloot.io", "LinkLoot", "媒体报道"),
 ("modemguides.com", "Modem Guides", "媒体报道"),
 ("vettedconsumer.com", "Vetted Consumer", "媒体实测"),
 ("vramcalculator.com", "VRAMCalculator.com", "媒体实测"),
 ("gmicloud.ai", "GMI Cloud 博客", "媒体报道"),
 ("kingy.ai", "kingy.ai 分析博客", "媒体实测"),
 ("techstartups.com", "Tech Startups", "媒体报道"),
 ("nextbigfuture.com", "Next Big Future", "媒体报道"),
 ("datalearner.com", "DataLearner 模型页", "聚合站"),
 ("zhihu.com", "知乎", "社媒/论坛"),
 ("learnku.com", "LearnKu（转载 V2EX）", "社媒/论坛"),
 ("juejin.cn", "掘金", "自媒体"),
 ("news.qq.com", "腾讯新闻", "媒体报道"),
 ("36kr.com", "36氪", "媒体报道"),
 ("caixin.com", "财新", "媒体报道"),
 ("remio.ai", "remio.ai", "媒体报道"),
 ("wanflow.com", "wanflow（万兴科技博客）", "媒体报道"),
 ("kie.ai", "kie.ai 博客", "媒体报道"),
 ("koc.com.tw", "KOC（台湾媒体）", "媒体报道"),
 ("therouter.ai", "TheRouter.ai 聚合站", "聚合站"),
 ("mydrivers.com", "快科技", "媒体报道"),
 ("webreactiva.com", "Web Reactiva（西语开发者媒体）", "媒体报道"),
 ("eesel.ai", "eesel AI 博客", "媒体报道"),
 ("rohitai.com", "rohitai.com（独立开发者分析）", "个人博客"),
 ("generative-ai.review", "Generative AI Review（Terry Lurie）", "媒体实测"),
 ("dev.to", "dev.to（tokenmixai）", "个人博客"),
 ("officechai.com", "OfficeChai", "媒体报道"),
 ("mindstudio.ai", "MindStudio 博客", "媒体报道"),
 ("cloud.tencent.com", "腾讯云开发者社区", "媒体实测"),
 ("donews.com", "DoNews", "媒体报道"),
 ("sohu.com", "搜狐", "媒体报道"),
 ("stheadline.com", "星岛头条", "媒体报道"),
 ("digitalapplied.com", "Digital Applied", "媒体报道"),
 ("80aj.com", "80aj 转载", "自媒体"),
 ("aitntnews.com", "AITNTNews/智东西", "媒体报道"),
 ("techtwitter.com", "techtwitter（X 趋势存档）", "社媒/论坛"),
 ("news.ycombinator.com", "Hacker News", "社媒/论坛"),
 ("hn.algolia.com", "Hacker News（Algolia API）", "社媒/论坛"),
 ("global.v2ex.co", "V2EX", "社媒/论坛"),
 ("v2ex.com", "V2EX", "社媒/论坛"),
 ("gitcode.com", "GitCode 镜像（K2.6 官方模型卡）", "模型托管"),
 ("kexue.fm", "kexue.fm 镜像（论文 PDF）", "个人博客"),
 ("marktechpost.com", "MarkTechPost", "媒体报道"),
 ("h89.cn", "h89.cn 博客", "个人博客"),
 ("promppy.com", "promppy（韩语转述页）", "自媒体"),
 ("llm-kb.com", "llm-kb.com", "聚合站"),
 ("tophub.today", "tophub.today", "聚合站"),
 ("fortune.com", "Fortune", "媒体报道"),
 ("neura.market", "neura.market", "聚合站"),
 ("openlm.ai", "openlm.ai 镜像", "聚合站"),
 ("aihot.virxact.com", "aihot 聚合", "聚合站"),
 ("asic42cn.ok.kimi.link", "Kimi Work 案例：推理芯片四十二年报告", "官方产品产出"),
 ("anthropic.com", "Anthropic 官网（对比数据来源）", "官方博客"),
 ("openai.com", "OpenAI 官网（对比数据来源）", "官方博客"),
 ("chinadaily.com.cn", "China Daily", "媒体报道"),
 ("archive.vn", "archive.vn 存档", "存档"),
 ("x.com", "X 平台", "社媒/论坛"),
 ("twitter.com", "X 平台", "社媒/论坛"),
 ("pic.twitter.com", "X 平台", "社媒/论坛"),
 ("github.com/AstrBotDevs", "AstrBot 社区 issue", "社媒/论坛"),
 ("github.com/zai-org", "GLM-OCR 社区 issue", "社媒/论坛"),
 ("nowosci", "nowosci.ai", "媒体报道"),
]
OFFICIAL_TYPES = {"官方博客","API文档","官方GitHub","官方产品产出"}
INDEPENDENT_TYPES = {"排行榜"}

def canon_source(name, url):
    u = url or ""
    for key, cname, ctype in CANON_RULES:
        if key in u:
            return cname, ctype
    # fallback：按来源名粗分
    return (name or "未知来源")[:60], "媒体报道"

sources = OrderedDict()
for e in evidence:
    cname, ctype = canon_source(e["sourceName"], e["url"])
    key = cname
    if key not in sources:
        sources[key] = {
            "name": cname, "publisher_or_author": e["publisher"], "url": e["url"].split("；")[0].split(";")[0].strip(),
            "pub_date": e["pubDate"], "grade": e["grade"], "type": ctype,
            "used": [], "notes": set(),
        }
    s = sources[key]
    order = {"A":0,"B":1,"C":2,"D":3}
    if order[e["grade"]] < order[s["grade"]]:
        s["grade"] = e["grade"]
    s["used"].append(e["id"])
    lim = e.get("limitations","")
    if "未验证" in lim: s["notes"].add("含未验证内容")
    if ("未能" in lim and ("打开" in lim or "抓取" in lim)) or "抓取失败" in lim or "网络错误" in lim: s["notes"].add("部分页面未能打开")
    if "转引" in lim or "镜像" in lim or "二手" in lim: s["notes"].add("含转引/镜像/二手数据")

src_rows = []
for i,(k,s) in enumerate(sources.items(),1):
    src_rows.append({
        "source_id": f"S{i:03d}", "name": s["name"], "publisher_or_author": s["publisher_or_author"],
        "url": s["url"], "pub_date": s["pub_date"], "access_date": "2026-07-17",
        "grade": s["grade"], "type": s["type"],
        "used_in_evidence": "|".join(s["used"]), "notes": "；".join(sorted(s["notes"])),
    })

# 统计
official_src = sum(1 for s in src_rows if s["type"] in OFFICIAL_TYPES)
indep_src = sum(1 for s in src_rows if s["type"] in INDEPENDENT_TYPES)
unverified_src = sum(1 for s in src_rows if "含未验证内容" in s["notes"] or "未能打开" in s["notes"])
verified_src = len(src_rows) - unverified_src
print("sources:", len(src_rows), "official:", official_src, "independent:", indep_src,
      "verified:", verified_src, "unverified:", unverified_src)

# ============ meta ============
grades = Counter(x["grade"] for x in evidence)
stances = Counter(x["stance"] for x in evidence)
meta = OrderedDict([
    ("project","Kimi K3 能力证据地图"),
    ("generatedAt","2026-07-17"),
    ("accessDate","2026-07-17"),
    ("counts", OrderedDict([
        ("totalEvidence", len(evidence)),
        ("gradeA", grades.get("A",0)), ("gradeB", grades.get("B",0)),
        ("gradeC", grades.get("C",0)), ("gradeD", grades.get("D",0)),
        ("support", stances.get("support",0)), ("counter", stances.get("counter",0)),
        ("neutral", stances.get("neutral",0)),
        ("verifiedSources", verified_src), ("officialSources", official_src),
        ("independentSources", indep_src),
    ])),
])

out = OrderedDict([
    ("meta", meta), ("dimensions", dimensions), ("timeline", timeline),
    ("benchmarks", B), ("evidence", evidence),
])

with io.open(os.path.join(BASE,"evidence.json"),"w",encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

with io.open(os.path.join(BASE,"sources.csv"),"w",encoding="utf-8-sig",newline="") as f:
    w = csv.DictWriter(f, fieldnames=["source_id","name","publisher_or_author","url","pub_date",
                                      "access_date","grade","type","used_in_evidence","notes"])
    w.writeheader()
    for r in src_rows: w.writerow(r)

# ============ 校验 ============
c = meta["counts"]
assert c["totalEvidence"] == grades["A"]+grades["B"]+grades["C"]+grades["D"]
assert c["totalEvidence"] == stances["support"]+stances["counter"]+stances["neutral"]
assert c["gradeA"]==grades["A"] and c["gradeB"]==grades["B"] and c["gradeC"]==grades["C"] and c["gradeD"]==grades["D"]
# evidenceIds 引用完整性
all_ids = set(x["id"] for x in evidence)
bad = []
for b in B:
    for eid in b["evidenceIds"]:
        if eid not in all_ids: bad.append((b["id"],eid))
for d in dimensions:
    for eid in d["strongestSupport"]+d["mainCounter"]:
        if eid not in all_ids: bad.append(("dim:"+d["id"],eid))
for t in timeline:
    for eid in t["evidenceIds"]:
        if eid not in all_ids: bad.append(("timeline:"+t["version"],eid))
print("dangling evidenceIds:", bad)
print("benchmarks:", len(B))
print("counts:", dict(c))
print("OK")
