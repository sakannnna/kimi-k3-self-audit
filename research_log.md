# Kimi K3 能力证据地图 — 研究日志

> 记录 12 个调研方向的分工、实际使用的搜索关键词、来源核验情况、跨来源主要冲突，以及整合阶段的人工判断点。数据采集窗口：2026-07-17（K3 发布后第 1 天）。
> 各方向的完整条目见 `research_notes/` 下对应文件；结构化结果见 `evidence.json`（207 条）与 `sources.csv`（59 个去重来源）。

---

## 一、12 个调研方向分工

| # | 文件 | 方向 | 证据前缀 | 条目数 |
|---|---|---|---|---|
| 1 | 01_official.md | 官方一手发布材料（博客/文档/定价/GitHub/X） | OFF | 20 |
| 2 | 02_api.md | API、定价、会员体系、开源权重与许可证 | API | 18 |
| 3 | 03_evolution.md | 版本演进史（K2→K2.5→K2.6→K2.7 Code→K3） | EVO | 13 |
| 4 | 04_coding.md | 编程能力（SWE 系、Terminal-Bench、ProgramBench） | CODE | 16 |
| 5 | 05_agent.md | Agent 与工具调用（BrowseComp、Toolathlon、swarm） | AGT | 20 |
| 6 | 06_vision.md | 视觉与多模态（MMMU、MathVision、OmniDocBench） | VIS | 15 |
| 7 | 07_research.md | 联网检索与深度研究（DeepSearchQA、GDPval、Briefcase） | RES | 19 |
| 8 | 08_context.md | 长上下文（1M 规格、KDA 论文、检索实测） | CTX | 17 |
| 9 | 09_reasoning.md | 推理、数学、指令遵循（GPQA、HLE、AIME） | REA | 16 |
| 10 | 10_independent.md | 独立第三方评测（AA、Vals、LMArena、LiveBench、BenchLM） | IND | 16 |
| 11 | 11_media.md | 媒体实测与报道 | MED | 17 |
| 12 | 12_users.md | 用户社区反馈（Reddit、HN、知乎、V2EX、即刻） | USR | 20 |

合计 207 条证据条目。分级分布：A=103，B=39，C=53，D=12。立场分布：support=64，counter=87，neutral=56（程序校验通过；红队审查后 CTX-16、REA-04 由 support 改判 neutral，见 review_bias.md 可选建议 4）。

## 二、各方向搜索关键词（原样收录自各笔记文件头）

**01 官方（4 组）**：`Kimi K3 发布 月之暗面 官方博客 2.8T MoE`；`Kimi K3 Max K3 Swarm Max 变体 官方`；`Kimi_Moonshot X 推特 Kimi K3 发布 6.3x decoding`；`"K3 Swarm Max" OR "kimi-k3-swarm" 官方 文档 kimi`

**02 API/定价（7 组）**：`Kimi K3 API pricing input output cached per million tokens`；`Kimi K3 发布 2.8T MoE 1M context 开放权重`；`platform.moonshot.ai pricing kimi-k3 价格 文档`；`MoonshotAI GitHub Kimi Delta Attention KDA Attention Residuals repository open source`；`Kimi K3 权重 Modified MIT 许可证 Hugging Face`；`Kimi 会员 K3 Max K3 Swarm Max 256K 1M 上下文 会员等级 Moderato Allegretto`；`"K3 Max" "K3 Swarm Max" kimi.com 官方 变体`

**03 演进史（6 组）**：`Kimi K2 发布 2025年7月 1T 参数 MoE 开源 Moonshot`；`Kimi K2.5 发布 多模态 视觉 Moonshot 官方博客`；`Kimi K2.7 Code 发布 定价 代码模型 Moonshot`；`Kimi K3 发布 kimi.com blog 技术博客 2.8T MoE Kimi Delta Attention`；`"Kimi K2 Thinking" 发布 开源 2025年11月 INT4 256K 官方博客`；`"K3 Max" "K3 Swarm Max" Kimi 变体 官方`

**04 编程（5 组）**：`Kimi K3 release benchmarks DeepSWE ProgramBench Terminal-Bench`；`Kimi K3 发布 编程 benchmark DeepSWE 67.5 Terminal-Bench 88.3`；`DeepSWE benchmark leaderboard official mini-SWE-agent`；`"SWE Marathon" benchmark long-horizon coding leaderboard`；`SWE-bench verified leaderboard July 2026 Kimi K3`

**05 Agent（7 组）**：`Kimi K3 BrowseComp 91.2 agent benchmark`；`Kimi K3 发布 benchmark Toolathlon MCPMark APEX-Agents`；`Kimi K3 official blog moonshot.ai "K3" agent swarm "Swarm Max"`；`Kimi K3 "Claw Eval" OR "OSWorld" OR "tau3-banking" benchmark agent`；`"Introducing Kimi K3" Moonshot 官方 技术博客 kimi.com blog`；`"Kimi K3" "Claw Eval" pass@3 OR pass^3 clawbench`；`Kimi K3 实测 agent 工具调用 稳定性 第三方 评测 失败`

**06 视觉（11 组）**：`Kimi K3 MathVision MMMU-Pro benchmark vision`；`Kimi K3 发布 视觉理解 多模态 benchmark`；`Kimi K3 OmniDocBench V* PerceptionBench`；`Kimi K3 技术博客 kimi.com blog 发布 视觉 benchmark MathVision 97.8`；`Kimi K2.5 MMMU-Pro MathVision 多模态 benchmark 分数`；`PerceptionBench benchmark 视觉感知 benchmark 谁发布`；`"Kimi K2.5" 技术博客 多模态 MMMU MathVision 视觉 benchmark`；`kimi.com blog K2.5 发布 原生多模态 MMMU-Pro MathVision`；`MathVision leaderboard Kimi K3 site:mathvision.ai OR math-vision`；`Kimi K3 实测 截图 前端 游戏开发 视觉反馈 复现 评测`；`MMMU-Pro leaderboard "K3" OR "Kimi" 2026 leaderboard validation overall`

**07 研究（12 组）**：`Kimi K3 发布 技术博客 benchmark DeepSearchQA WideSearch`；`Kimi K3 Artificial Analysis GDPval Briefcase Elo`；`Kimi K3 SpreadsheetBench HLE Humanity's Last Exam tools`；`nxcode Kimi K3 评测 质疑 内部 benchmark`；`"Kimi K3" 官方博客 kimi.com moonshot 发布 2.8T 参数 评测`；`"Kimi K3" "DeepSearchQA" OR "GDPval-AA" OR "AA-Briefcase" 评测`；`artificialanalysis.ai "Kimi K3" intelligence index GDPval`；`DeepSearchQA leaderboard Kimi K3 accuracy f1 browsecomp`；`"Kimi K3" WideSearch 深度研究 实测 Kimi Work 行研报告`；`"AA-Briefcase" leaderboard Elo Kimi K3 1548`；`Kimi K3 实测 深度研究 知识工作 体验 评测 机器之心 OR 量子位 OR Founder Park`；`Kimi K3 Kimi Work 案例 42年 ASIC 行业研究 交互式报告 复现`

**08 长上下文（10 组）**：`Kimi K3 发布 1M token 上下文 Kimi Delta Attention`；`Kimi K3 announcement 1 million context KDA 6.3x decoding speedup`；`Kimi K3 official tech blog moonshot "Introducing Kimi K3" site:kimi.com OR moonshot`；`Kimi Linear KDA paper arXiv delta attention hybrid linear attention 75% KV cache`；`platform.moonshot.ai docs kimi-k3 pricing context 1M cache`；`Kimi K3 长上下文 实测 百万 token RULER NIAH 大海捞针 测试`；`"Kimi K3" long context test review 1M tokens independent evaluation hands-on`；`Artificial Analysis AA-LCR long context reasoning leaderboard Kimi K3`（服务 404 失败）；`Artificial Analysis long context reasoning AA-LCR Kimi K3 score`（服务 404 失败）；`"AA-LCR" long context Kimi`

**09 推理（4 组）**：`Kimi K3 发布 技术博客 GPQA AIME 2026 benchmark`；`Kimi K2.6 博客 K3 vs K2.6 对比 HLE GPQA AIME Terminal-Bench`；`LiveBench Kimi K3 reasoning 排行榜`；`Kimi K3 实测 推理 数学 AIME 评测 媒体`

**10 独立评测（6 组）**：`Artificial Analysis Kimi K3 Intelligence Index`；`Kimi K3 benchmark evaluation Moonshot AI July 2026`；`LMArena WebDev leaderboard Kimi K3`；`Vals AI leaderboard Kimi K3`；`LiveBench Kimi K3 livebench.ai`；`"kimi k3" OR "kimi-k3" livebench leaderboard score`

**11 媒体（14 组）**：`Kimi K3 review hands-on coding evaluation nxcode`；`Kimi K3 实测 评测 体验 编程`；`kingy.ai Kimi K3 review`；`latent.space AINews Kimi K3 Moonshot`；`felloai Kimi K3 hands-on test review`；`量子位 机器之心 Kimi K3 实测 体验 编程`；`爱范儿 OR 极客公园 OR 品玩 Kimi K3 上手 实测`；`Simon Willison Kimi K3 first look`；`nowosci.ai OR kingy.ai "Kimi K3"`；`Kimi K3 YouTube 实测 复现 编程 agent 完整过程`；`"Kimi K3" 体验 实测 感受 token 消耗 速度 贵`；`Ethan Mollick Kimi K3 impression test`；`felloai.com Kimi K3 explained`；`机器之心 OR 量子位 Kimi K3 实测 案例 一手体验`

**12 用户（11 组）**：`Kimi K3 用户评价 失败 bug`；`Kimi K3 Reddit LocalLLaMA`；`Kimi K3 Hacker News discussion`；`Kimi K3 知乎 体验 实测`；`Kimi K3 V2EX 讨论 营销 体验`；`Kimi K3 本地部署 显存 2TB VRAM LocalLLaMA`；`"Kimi K3 is now live" news.ycombinator.com`；`r/singularity "Chinese Fable 5 is here" Kimi K3 reddit`；`即刻 Kimi K3 讨论 OR 即刻 App Kimi K3`；`reddit r/kimi K3 "weekly quota" 6% per hour`；`Kimi K3 翻车 失败 实测 差 不稳定`（结果几乎全是同名商品噪音，未产生有效证据）

## 三、各方向来源核验情况

| 方向 | URL 清单条目 | 核验结果摘要 |
|---|---|---|
| 01 官方 | 14 | 官方博客/文档/GitHub 全文成功；HuggingFace 组织页两次网络错误未验证；moonshotai.github.io/Kimi-K3/ 404；x.com 登录墙（X 帖内容经 techstartups 与 nextbigfuture 两家独立页面逐字互证后按 A 级收录）；perceptionbench 博客 SPA 未取到正文；中国站定价页 JS 未渲染 |
| 02 API | 26 | 官方文档/定价/GitHub 为主，约 20 个成功；约 6 个失败或部分（含 HuggingFace 抓取失败、JS 渲染页面数值未取到） |
| 03 演进 | 8 | 6 成功；kimi.com/blog/kimi-k2 仅返回页脚无正文；huggingface.co/moonshotai/Kimi-K2-Instruct 网络错误 |
| 04 编程 | 10 | 全部打开成功；其中 tbench.ai 2.1 子榜与 AA 模型页图表为 JS 动态渲染，行数据改经 NxCode/BenchLM 转引 |
| 05 Agent | 12 | 11 成功；marktechpost 抓取失败（HTTP 520），仅采用搜索摘要并标注 |
| 06 视觉 | 9 个 fetch 全文 + 约 8 个搜索摘录 | 官方博客、MMMU/MathVision 榜单等可读；部分榜单 JS 渲染 |
| 07 研究 | 24（6 个 fetch 全文 + 18 个搜索结果全文摘录） | 官方与聚合页为主；无 fetch 失败记录 |
| 08 上下文 | 16 | 14 成功；AA-LCR 页面 404（两次换词均失败）；个别页面部分可读 |
| 09 推理 | 9 | 全部打开；LiveBench 最新 release 为 2026-06-25（无 K3）；MathArena 无 K3 |
| 10 独立评测 | 17 | 14 成功；3 失败（403/网络错误）；AA 页面部分图表 JS 渲染，数字经转引 |
| 11 媒体 | 19 | 17 成功 |
| 12 用户 | 17 | 14 成功；3 失败；另有若干条目仅基于搜索结果摘要（已逐条标注） |

去重后来源共 59 个（`sources.csv`）：官方 8、独立评测机构/公开榜单 11、其余为媒体/个人/聚合/未验证；经核验成功打开的来源 49 个，未验证 10 个。

## 四、主要冲突清单（跨来源）

**七条核心冲突（全部双向保留在 evidence.json）：**

1. **SWE-Marathon：官方榜 vs Kimi 大表。** Kimi 自报 42.0 与 SWE-Marathon 官方榜单数据严重冲突（差数个百分点），且 K3 未出现在该榜官方页面。未获仲裁，待官方榜收录或技术报告。[CODE-07][CODE-13]
2. **Terminal-Bench 三口径并存。** 官方自报 88.3（KimiCode harness）/ AA 独立 85.0（Terminus 2）/ Vals 80.90——三个 harness、三种条件，不可混用；evidence.json 拆为三条 benchmark 记录。[OFF-02][CODE-04]
3. **BrowseComp 91.2（压缩）vs 90.4（无压缩）。** 91.2 采用 Claude model card 的 300K 上下文压缩策略，90.4 为 1M 无上下文管理；官方脚注主动披露。与对手无压缩口径对比时只能用 90.4。[OFF-03][RES-11]
4. **K2.6 博客回填数据与 HLE 58.7 对不上。** K2.6 博客内的 K3 预览表为发布后回填，其中 HLE 数字与 K3 发布表（43.5）对不上；且预览表与 K2.6 主表自相矛盾。凡回填表数据均在 caveat 标注。[REA-03][REA-04]
5. **GDPval-AA 1668 vs 媒体 1687。** 1687 见于一线媒体报道，未核到 AA/官方原始出处；以 1668 为准，1687 在对应条目 limitations 中记录。[RES-01][MED-12]
6. **速度：AA 62 tok/s vs OpenRouter 实测 26–28 tok/s。** AA 为受控评测环境；26–28 为两位独立观察者经 OpenRouter（Moonshot API）实测。两者不必然矛盾（不同负载与路由），均收录。[RES-14][IND-06][MED-05]
7. **AIME 2026 = 96.7 无发布表支撑。** 仅见于 K2.6 博客回填表，K3 发布日官方 35 项评测表中不存在 AIME/HMMT 行；MathArena 独立榜无 K3。单列为「仅回填表」条目，不作结论依据。[REA-03]

**其余记录在案的冲突：**

8. FrontierSWE：第三方按官方题集重算与官方榜分数差 3–6 分（口径/版本差异）。
9. DeepSWE 上 GLM-5.2：官方榜 44%±2% vs Kimi 大表取 GLM 博客自报 46.2。
10. AA-LCR 页面内部矛盾：74.7 vs 75.7 两个数字同页并存（页面已 404，仅留转引）。
11. 幻觉率：K3 51% vs K2.6 39%（AA 数据经 h89.cn 与 Simon Willison 转引），与 AA-Omniscience 50.9% 口径关系未厘清。[USR-15]
12. 配额：「6%/小时」（Reddit）vs「4 小时大任务仅耗约 15%」（AIReiter 上手），口径不同不可直接换算。[AGT-18]
13. 1M 上下文会员门槛：aireiter 记录 $39 档 vs V2EX 帖称 699 元档，价格体系随地区/时间变动，未仲裁。[API-15]
14. AA Intelligence Index 名次：「第 3」（中文媒体）vs「第 4/148」（AA 页面），以 AA 页面为准。[IND-01][IND-02]
15. 发布日期：官方博客列表页 2026-07-17 vs X 帖 2026-07-16（时区差异，digitalapplied 有说明）。
16. 效率数字：官方 X 帖「6.3x」vs Founder Park「最高 6 倍」，以 X 帖原文为准；博客正文仅「约 2.5x 整体扩展效率」。[OFF-13]
17. 变体命名：「K3 Max / K3 Swarm Max」不见于官方博客与 API 文档（仅模型名 `kimi-k3`），名称来自应用内选择器与媒体。

## 五、整合阶段的人工判断点

1. **stance 归类**：207 条逐条人工审定 COUNTER/NEUTRAL 清单后由脚本执行；默认归 support。counter（87）多于 support（64）是有意为之——官方局限、口径冲突、独立复测差异被穷尽收录。
2. **SWE-Marathon 口径仲裁挂起**：双方数字都保留，结论标「待技术报告/官方榜收录」，不选边。
3. **「Kivine = K3」按社区推断处理**：TestingCatalog 在 LMArena 抓到的隐身模型，标注为推断，不作官方事实。[IND-13]
4. **1687 未核到来源**：以官方/AA 口径 1668 为准；报道 1687 的媒体条目保留并标注差异。
5. **复合证据等级取首字母**（如「A/D」计 A），细节留 limitations；D 级不作任何结论的唯一依据。
6. **官方自建 benchmark（KCB 2.0、DECK-Bench、PerceptionBench、Knowledge Work Bench）** caveat 统一含「无法独立审计」。
7. **深度研究功能与 K3 的归因**：官方帮助文档未写明该功能由 K3 驱动（2025-06 起由 Kimi-Researcher 运营），相关条目已标注归因需谨慎。[RES 条目]
8. **时间戳口径**：所有获取日期统一为 2026-07-17；榜单页面自身的「更新至」日期逐条转录于 caveat。

## 第八阶段：网页验证与导出（2026-07-17）

**验证方法。** 系统 Edge（`C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe`）`--headless=new` 无头截图 + `--dump-dom` DOM 检查。桌面端 1440px 逐区块截图（首屏 / 时间线 / 六维卡 / Benchmark×3 段 / 案例 / 证据浏览器 / 结论 / 页脚）；移动端 390px 采用「iframe 嵌套法」——无头浏览器窗口存在约 503px 最小宽度限制，直接 `--window-size=390` 得到的视口仍是 503px，把页面嵌进 390px 宽的 iframe 后，媒体查询按 iframe 宽度计算，获得真实 390px 布局。另注：JS scrollTo 定位截图在新无头模式下会出现未光栅化空白，改用「隐藏前置区块」的变体页面解决。

**验证结果。** ① 桌面与移动逐屏检查全部通过：图表文字无溢出/重叠，徽章无错位，对比条形图标签（含 `Claude Opus 4.8 (max)` 等长名称）可换行、无截断；页脚研究文档相对链接与证据条目 138 个唯一 http(s) 外链均可点且带 `target="_blank" rel="noopener"`。② 营销词检查：「遥遥领先 / 全面超越 / 国产之光 / 碾压 / 吊打」等词未作为主张出现——仅存在于方法论自戒声明、证据字段中的否定式引用（如「否定'全面超越'叙事」「标题党'世界第一'」）与来源标题照录。③ 52 张 benchmark 卡的「领先 / 居中 / 落后」标签与 caveat 同处一个 `.bm-note` 块，同屏率 52/52（DOM 正则逐卡核验；数据 52 项与 evidence.json 一致，DOM 中第 53 个匹配为脚本模板源码）。

**修复项（1 处）。** 移动端首屏统计卡「2026-07-17」在 390px 下折行为「2026-07– / 17」：`@media (max-width:860px)` 内新增 `.stat .num{font-size:22px;white-space:nowrap;}`，重截确认单行显示；桌面端不受影响（样式在移动断点内）。

**导出物（工作区根目录）。**
- `overview.png`（1440×4935，约 759KB）：网页长图，覆盖首屏 + 演进时间线 + 六维证据卡 + Benchmark 区首行卡片；Edge 无头单张 1440×4960 截取后裁去底部下一行卡片上缘。
- `mobile.png`（390×844，约 49KB）：真实 390×844 手机视口首屏（iframe 法），导航两行换行、统计卡两列，体现移动适配。
- `cover.png`（1242×1656，3:4，约 162KB）：PIL 绘制的小红书封面，米白底 #f5f1e8 / 墨色 #2c2924 / 陶土红 #a94f3d，与网页同套设计令牌；Noto Serif SC（标题）+ Noto Sans CJK SC（正文）；主标题「我让 K3 给自己做了一次尽调」，副标题「官方跑分、独立证据、真实案例和失败反例，都放进了一张图里」，含 207 条证据 / A·B·C·D 四级 / 64·87 / 2026-07-17 四格关键数字与署名条。

**备注。** 本阶段仅改动 index.html 一行 CSS，evidence.json / conclusions_final.md 未变更，`build_data.py` 无需重跑，data.js 保持 17:08 版本。

## 第九阶段：前端重构（数据新闻化）——2026-07-17 晚

1. **设计方案**：`redesign_plan.md`（12 节：视觉问题诊断、六幕滚动叙事、设计令牌、工程约束）。
2. **数据再加工**：207 条证据新增 `original_source_id` / `source_cluster` / `independent_from_official` / `is_reproduction` 与五维启发评分（独立/透明/可复现/相关/综合）；聚成 63 个来源簇（独立 56、官方相关 7）；生成 `story_data.js` 七模块叙事数据与 `data_contract.md`。
3. **页面重建**：`index.html` 重建为六幕深色数据新闻叙事（可见汉字 1,269 字）；`evidence.html` 承接 207 条完整证据库；旧版存档至 `archive_v1/`。
4. **QA**：`qa_report.md`（30 张截图、33 项交互断言、控制台零报错、360px 无溢出、reduced-motion 与无 JS 降级完整）；修复首幕 K2.7 Code 标签重叠 1 处。
5. **衍生物料**：五张 3:4 小红书图（PIL 重构图，非截图）+ `recording_script.md`（10–15 秒五镜录屏脚本）。
6. **收尾修复**：清除展示层 markdown `**` 残留（build_data.py / build_index.py 已加清洗，evidence.json 原文不动）；重新内联生成 `index_single.html`（184,736 字节），Edge file:// 验证渲染与控制台正常。
