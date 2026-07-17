# 06_vision.md — Kimi K3 视觉理解维度证据记录

## 研究范围说明

本文件为「Kimi K3 能力证据地图」项目的视觉理解（Vision）维度尽调记录，由视觉理解研究员于 2026-07-17 完成。覆盖范围：

1. K3 官方视觉基准分数核验：MathVision 94.3 / 97.8（w/ python）、MMMU-Pro 81.6、OmniDocBench 91.1、CharXiv、BabyVision、ZeroBench、WorldVQA、PerceptionBench，以及任务清单中提到的「V* w/ python」。
2. K3 模态边界：输入模态（文本+图像，是否含视频）、输出模态。
3. 代际基线：K2.5（首个原生多模态 K2.x）与 K2.6 的同 benchmark 分数，计算 K3 相对提升。
4. 独立视觉榜单交叉核验：MathVision 官方榜单、MMMU/MMMU-Pro 相关独立评测（Artificial Analysis）、OmniDocBench 官方仓库。
5. 官方「视觉反馈闭环」（vision in the loop：截图→改代码→再截图）案例的第三方复现情况。

重要口径修正：任务清单给出的「MathVision 94.3（w/ python）」与官方原文不符——官方表中 **94.3 为不带 python 的分数，97.8 才是 w/ python**（见 VIS-01）。任务清单中的「V* w/ python」在 K3 官方表中**不存在**，该指标出现在 K2.6 官方模型卡中（96.9），K3 未公布 V* 分数（见 VIS-06），标「未验证」。

## 实际使用过的搜索关键词清单

- Kimi K3 MathVision MMMU-Pro benchmark vision
- Kimi K3 发布 视觉理解 多模态 benchmark
- Kimi K3 OmniDocBench V* PerceptionBench
- Kimi K3 技术博客 kimi.com blog 发布 视觉 benchmark MathVision 97.8
- Kimi K2.5 MMMU-Pro MathVision 多模态 benchmark 分数
- PerceptionBench benchmark 视觉感知 benchmark 谁发布
- "Kimi K2.5" 技术博客 多模态 MMMU MathVision 视觉 benchmark
- kimi.com blog K2.5 发布 原生多模态 MMMU-Pro MathVision
- MathVision leaderboard Kimi K3 site:mathvision.ai OR math-vision
- Kimi K3 实测 截图 前端 游戏开发 视觉反馈 复现 评测
- MMMU-Pro leaderboard "K3" OR "Kimi" 2026 leaderboard validation overall

## 实际打开过（kimi_fetch_v2 抓取全文）的 URL 清单

1. https://www.kimi.com/blog/kimi-k3 — 官方 K3 技术博客（完整基准表 + 脚注 + 案例 + Limitations）
2. https://platform.kimi.com/docs/guide/use-kimi-vision-model — 官方 API 视觉输入文档（模态边界）
3. https://mathllm.github.io/mathvision/ — MathVision 官方榜单（主榜 + 开源榜完整排名）
4. https://mmmu-benchmark.github.io/ — MMMU 官方站（榜单为动态加载，未读到 K3 数据）
5. https://www.kimi.com/blog/kimi-k2-6 — 官方 K2.6 博客（Visual Agents 栏目含 MathVision w/ python、V* w/ python）
6. https://artificialanalysis.ai/models/kimi-k3 — Artificial Analysis K3 模型页（模态、指数、独立评测清单）
7. https://aireiter.com/blog/kimi-k3 — 第三方 hands-on 实测（产品形态、长任务实测）
8. https://openrouter.ai/moonshotai/kimi-k3 — OpenRouter K3 模型页（模态与定位描述）
9. https://gitcode.com/MoonshotAI/Kimi-K2.6 — K2.6 官方模型卡镜像（完整视觉基准表 + 评测条件脚注）

另通过搜索结果正文阅读了以下来源的关键内容（未逐页二次抓取，引用处已注明）：kingy.ai K3 benchmark 分析、marktechpost K3 报道、benchlm.ai K3 页面及其 CharXiv/PerceptionBench 镜像页、kimi.com/blog/kimi-k2-5（K2.5 官方博客正文片段）、kimi.com/blog/perception-bench（PerceptionBench 官方说明片段）、新浪财经/硅星人 K3 实测报道、aitntnews/智东西 Kivine 报道、artificialanalysis.ai/evaluations/mmmu-pro、github.com/opendatalab/OmniDocBench README。

---

### VIS-01
- 能力类别: 视觉理解
- 具体主张: 官方公布 K3 视觉基准全表：MMMU-Pro 81.6 / w/ python 83.4；CharXiv (RQ) 84.8 / w/ python 91.3；MathVision 94.3 / w/ python 97.8；BabyVision w/ python 85.7；ZeroBench_main (pass@5) 23.0 / w/ python 41.0；WorldVQA ForceAnswer 51.0；OmniDocBench 91.1；PerceptionBench 58.5
- 证据等级: A
- 来源名称: Kimi K3 Tech Blog: Open Frontier Intelligence — Full Benchmark Table（Vision 部分）+ Footnotes 15/16
- 发布机构或作者: Moonshot AI（Kimi Team）
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max thinking）；对比 Claude Fable 5 (max, with fallback)、GPT 5.6 Sol (max)、Claude Opus 4.8 (max)、GPT 5.5 (xhigh)、GLM-5.2 (max)
- Benchmark 或真实任务名称: MMMU-Pro、CharXiv (RQ)、MathVision、BabyVision、ZeroBench_main、WorldVQA、OmniDocBench、PerceptionBench
- K3 的结果: 见上「具体主张」；其中 OmniDocBench 91.1 为同表五模型中最高；ZeroBench_main 23.0 与 Fable 5 并列最高
- 对比模型及结果: MMMU-Pro：Fable 81.2 / Sol 83.0 / Opus 78.9 / GPT-5.5 81.2；MMMU-Pro w/ python：Fable 86.5 / Sol 84.6 / Opus 82.7；MathVision：Fable 94.8 / Sol 95.8 / Opus 86.7 / GPT-5.5 92.2；MathVision w/ python：Fable 98.6 / Sol 97.8 / Opus 97.1 / GPT-5.5 96.8；CharXiv w/ python：Fable 93.5 / Sol 89.1 / Opus 89.9；BabyVision w/ python：Fable 90.5 / Sol 88.9 / Opus 81.2；ZeroBench w/ python：Fable 46.0 / Sol 35.0 / GPT-5.5 41.0；WorldVQA：Fable 56.7 / Sol 41.8 / Opus 39.1；OmniDocBench：Fable 89.8 / Sol 85.8 / Opus 87.9 / GPT-5.5 89.4；PerceptionBench：Fable 57.2 / Sol 59.7 / Opus 47.2 / GPT-5.5 55.8
- 测试条件（Harness / 思考强度 / 上下文管理等）: 全部为 reasoning effort=max、temperature=1.0、top-p=1.0；脚注 15：除 ZeroBench 按官方设置跑 5 次外，所有多模态分数为 3 次运行平均；MMMU-Pro 遵循官方协议（保留输入顺序、图像前置）
- 是否官方自测: 是
- 可疑评测条件差异: ①多数视觉行 K3 并非第一：MMMU-Pro 输 Sol 1.4 分、MMMU-Pro w/ python 输 Fable 3.1 分、MathVision 无 python 输 Sol 1.5 分、MathVision w/ python 输 Fable 0.8 分、BabyVision 输 Fable 4.8 分、PerceptionBench 输 Sol 1.2 分；②仅 3 次运行平均，抽样噪声不可忽略；③GLM-5.2 视觉行全部缺测（—），对比面不完整
- 能支持什么: K3 具备前沿级原生视觉理解能力，官方口径下与 Fable 5/Sol 同档、稳定高于 Opus 4.8；在文档解析（OmniDocBench）上有明显优势
- 不能证明什么: 不能证明「K3 视觉全面领先」——12 个视觉指标中 K3 只在 OmniDocBench 明确第一（ZeroBench_main 为并列）；全部为厂商自测，未见榜单方或第三方复核
- 可信度: 高（作为官方主张的一手记录）；作为能力结论为中等
- 限制说明: 官方自测、样本仅 3 次平均；对比模型的分数来源与 harness 未逐行注明；任务清单中「MathVision 94.3（w/ python）」系误引，94.3 为不带 python 分数

### VIS-02
- 能力类别: 视觉理解（视觉反馈闭环 / vision in the loop）
- 具体主张: K3 能在代码与实时截图之间无缝迭代——「看到」渲染结果并修改代码（"achieves true 'vision in the loop' by seamlessly iterating between code and live screenshots—instantly seeing and refining outputs"），面向游戏开发、前端、CAD 场景；官方案例为 Three.js WebGPU 程序化 3D 开放世界游戏
- 证据等级: A
- 来源名称: Kimi K3 Tech Blog — Coding / Game Dev and Digital Creation 章节
- 发布机构或作者: Moonshot AI（Kimi Team）
- 原始页面地址: https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max）
- Benchmark 或真实任务名称: 真实任务案例：3D Open World（浏览器 3D 探索游戏，Three.js WebGPU + GPU compute，程序化地形/天气，外部资产为牛仔与马模型及地形数据）
- K3 的结果: 官方宣称完成完整可玩的 3D 开放世界；无量化指标、无失败率、无人工干预次数披露
- 对比模型及结果: 无对比
- 测试条件（Harness / 思考强度 / 上下文管理等）: 未披露 harness 与人工监督程度；同一页面其他案例（Kernel 优化）注明「identical sandbox」，游戏案例未注明
- 是否官方自测: 是
- 可疑评测条件差异: 展示的是精心挑选的成功案例；外部 3D 资产由生成工具产出，非全部由 K3 生成
- 能支持什么: K3 产品定位上将视觉理解与长程编程闭环结合，且官方给出了可观看的案例产物
- 不能证明什么: 不能证明闭环迭代的成功率、稳定性与可复现性；无提示词、无过程记录、无第三方复核
- 可信度: 中
- 限制说明: 官方演示性质；第三方复现情况见 VIS-11/VIS-12/VIS-13/VIS-14

### VIS-03
- 能力类别: 产品能力（模态边界）
- 具体主张: K3 API 支持图像（png/jpeg/webp/gif）与视频（mp4/mpeg/mov/avi/x-flv/mpg/webm/wmv/3gpp）输入，输出为文本；视觉输入不支持公网图片 URL，仅支持 base64 或 ms://<file-id>；kimi-k2.5 仅理解图片，kimi-k3/kimi-k2.6/kimi-k2.7-code 同时理解视频
- 证据等级: A
- 来源名称: Kimi API 开放平台文档《配置 Kimi 视觉模型》
- 发布机构或作者: Moonshot AI / Kimi API 开放平台
- 原始页面地址: https://platform.kimi.com/docs/guide/use-kimi-vision-model
- 发布日期: 2026-07-16（页面更新日期）
- 获取日期: 2026-07-17
- 涉及模型版本: kimi-k3、kimi-k2.5、kimi-k2.6、kimi-k2.7-code、moonshot-v1-*-vision-preview
- Benchmark 或真实任务名称: 不适用（API 能力文档）
- K3 的结果: 模态边界确认：输入=文本+图像+视频；输出=文本；请求体 ≤100M；建议图片 ≤4K（4096×2160）、视频 ≤1080p；视频按关键帧动态计 token
- 对比模型及结果: kimi-k2.5 仅图片输入（不支持视频）——模态边界上 K3 相对 K2.5 扩展了视频理解
- 测试条件（Harness / 思考强度 / 上下文管理等）: 不适用
- 是否官方自测: 是
- 可疑评测条件差异: 无
- 能支持什么: 权威界定 K3 模态边界：原生多模态理解（图+视频）输入、纯文本输出；不支持图像/视频生成；公网 URL 直传不可用
- 不能证明什么: 不能证明视频理解的实际质量（文档未给视频 benchmark）；不支持公网 URL 属工程限制而非能力结论
- 可信度: 高
- 限制说明: 该页为 API 能力说明，不代表各模态实际表现水平

### VIS-04
- 能力类别: 视觉理解（感知能力诊断）
- 具体主张: PerceptionBench 是 Moonshot 自建的「原子视觉感知」内部基准（官方脚注 16 明确 "in-house benchmark"）：从 40+ 个现有基准中模型的真实失败归因出 10 项原子感知能力、3,000 道验证题；所有受测模型准确率均未超过 60%；K3 得 58.5，低于 GPT-5.6 Sol 的 59.7
- 证据等级: A
- 来源名称: Kimi Blog《Introducing PerceptionBench》+ K3 技术博客脚注 16
- 发布机构或作者: Moonshot AI（Kimi Team）
- 原始页面地址: https://www.kimi.com/blog/perception-bench ；https://www.kimi.com/blog/kimi-k3
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（max）等前沿模型
- Benchmark 或真实任务名称: PerceptionBench（内部，3,000 题，10 项原子感知能力）
- K3 的结果: 58.5（同表：Sol 59.7、Fable 57.2、GPT-5.5 55.8、Opus 4.8 47.2）
- 对比模型及结果: 见上；K3 在自家内部基准上未拿第一
- 测试条件（Harness / 思考强度 / 上下文管理等）: 与其他多模态分数相同，3 次运行平均；题目「只看就能答、无需推理与外部知识」
- 是否官方自测: 是
- 可疑评测条件差异: 基准为发布方自建，题目分布由其对「模型失败」的归因决定，存在定义权偏差；但官方同时公布了 K3 落后 Sol 的结果，降低了粉饰嫌疑
- 能支持什么: ①确认任务清单中「PerceptionBench（内部？）」——确为内部基准；②官方自己的证据表明当前所有前沿模型（含 K3）原子感知能力均未过 60%，且大量正确答案重复提问无法复现（「模型常在猜而非真正看见」）
- 不能证明什么: 不能作为跨厂商公平对比依据（基准未开源验证、无第三方复现）；不能证明 K3 感知领先
- 可信度: 中（官方自述且对己不利的数据点反而较可信）
- 限制说明: 内部基准，无公开数据集与第三方复核；benchlm.ai 将该分标记为 display-only、「not independently reproducible」

### VIS-05
- 能力类别: 演进史（K2.5 多模态基线 → K3 代际提升）
- 具体主张: K2.5（2026-01-27 发布，首个原生多模态 K2.x，15T 混合视觉+文本 token 续训）官方视觉分数：MMMU-Pro 78.5、MathVision 84.2、CharXiv (RQ) 77.5、OmniDocBench 1.5 88.8、VideoMMMU 86.6、MMVU 80.4、ZeroBench 9.0 / w/ tools 11.0、WorldVQA 46.3、MathVista (mini) 90.1、OCRBench 92.3、InfoVQA 92.6
- 证据等级: A
- 来源名称: Kimi K2.5 Tech Blog: Visual Agentic Intelligence（Benchmark table）；ModelScope/gitcode 上 MoonshotAI/Kimi-K2.5 官方模型卡同样收录
- 发布机构或作者: Moonshot AI（Kimi Team）
- 原始页面地址: https://www.kimi.com/blog/kimi-k2-5
- 发布日期: 2026-01-27
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K2.5（Thinking）；对比 GPT-5.2 (xhigh)、Claude 4.5 Opus、Gemini 3 Pro、DeepSeek V3.2、Qwen3-VL-235B
- Benchmark 或真实任务名称: MMMU-Pro、MathVision、CharXiv、OmniDocBench 1.5、VideoMMMU、MMVU、ZeroBench、WorldVQA 等
- K3 的结果: 相对 K2.5 的官方口径提升：MMMU-Pro 78.5→81.6（+3.1）；MathVision 84.2→94.3（+10.1）；CharXiv 77.5→84.8（+7.3）；ZeroBench 9.0→23.0（+14.0，pass@5）；WorldVQA 46.3→51.0（+4.7）
- 对比模型及结果: K2.5 时代同表：MMMU-Pro 最高为 Gemini 3 Pro 81.0；MathVision 最高 Gemini 3 Pro 86.1*
- 测试条件（Harness / 思考强度 / 上下文管理等）: K2.5 视觉评测脚注与 K2.6 一致（3 次平均、MMMU-Pro 官方协议）；注意 K2.5 用 OmniDocBench **1.5**，K3 用 OmniDocBench（版本未标 1.5），两版本口径可能不同
- 是否官方自测: 是
- 可疑评测条件差异: OmniDocBench 1.5（K2.5，88.8）vs OmniDocBench（K3，91.1）版本不同，不能直接做差；K2.5 无 python 工具行（仅 ZeroBench 有 w/ tools）
- 能支持什么: K2.5 已具备完整多模态基线（图+视频理解、VideoMMMU 86.6），K3 在同 benchmark 上有可见代际提升，其中 MathVision（+10.1）与 ZeroBench（+14.0）提升幅度最大
- 不能证明什么: 不能证明提升全部来自视觉能力本身（推理、思考强度、训练配方同时变化）；OmniDocBench 版本差异使该指标代际差不可比
- 可信度: 高（官方一手、两代同口径指标较多）
- 限制说明: 两代均为官方自测；K2.5 对比模型阵容（GPT-5.2/Opus 4.5/Gemini 3 Pro）与 K3（Fable 5/Sol/Opus 4.8）不同，跨代横比对手已换

### VIS-06
- 能力类别: 演进史（K2.6 基线；V* 指标核验）
- 具体主张: K2.6（2026-04 发布）官方模型卡视觉表：MMMU-Pro 79.4 / w/ python 80.1；CharXiv (RQ) 80.4 / w/ python 86.7；MathVision 87.4 / w/ python 93.2；BabyVision 39.8 / w/ python 68.5；**V* w/ python 96.9**；视频对话为实验性功能、仅官方 API 支持
- 证据等级: A
- 来源名称: MoonshotAI/Kimi-K2.6 官方模型卡（gitcode 镜像，与 HF 官方仓库一致）
- 发布机构或作者: Moonshot AI
- 原始页面地址: https://gitcode.com/MoonshotAI/Kimi-K2.6
- 发布日期: 2026-04（K2.6 发布；页面未标精确日期，第三方报道为 2026-04-20/30）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K2.6；对比 GPT-5.4 (xhigh)、Claude Opus 4.6 (max)、Gemini 3.1 Pro (thinking high)、Kimi K2.5
- Benchmark 或真实任务名称: MMMU-Pro、CharXiv、MathVision、BabyVision、V* Benchmark
- K3 的结果: K3 相对 K2.6：MMMU-Pro 79.4→81.6（+2.2）；MMMU-Pro w/ python 80.1→83.4（+3.3）；CharXiv w/ python 86.7→91.3（+4.6）；MathVision 87.4→94.3（+6.9）；MathVision w/ python 93.2→97.8（+4.6）；BabyVision w/ python 68.5→85.7（+17.2）；**V*：K3 官方表未公布，无法对比（未验证）**
- 对比模型及结果: K2.6 同表 V* w/ python：GPT-5.4 98.4*、Opus 4.6 86.4*、Gemini 3.1 Pro 96.9*、K2.5 86.9
- 测试条件（Harness / 思考强度 / 上下文管理等）: K2.6 视觉脚注：max tokens=98,304，3 次平均（avg@3）；w/ python 设置每步 ≤65,536 tokens、最多 50 步；MMMU-Pro 官方协议；温度 1.0、top-p 1.0、256K 上下文
- 是否官方自测: 是
- 可疑评测条件差异: 带 * 分数为官方同条件复测；V* 在 K3 官方表中消失的可能原因：指标饱和（K2.6 已 96.9，区分度低）或不利结果未被披露，无法证实
- 能支持什么: ①K2.6→K3 视觉推理代际提升明显（MathVision +6.9、BabyVision w/ python +17.2）；②任务清单中「V* w/ python」实为 K2.6 指标（96.9），K3 无官方 V* 分数；③K2.6 与 K3 的视觉评测协议一致（avg@3、MMMU-Pro 官方协议），代际差可比性较好
- 不能证明什么: 不能证明 K3 在 V* 高分辨率感知上的水平；不能解释 V* 为何从 K3 表中移除
- 可信度: 高
- 限制说明: 镜像站抓取，内容以 HF/官方仓库为准；K2.6 卡未列 OmniDocBench/PerceptionBench/WorldVQA ForceAnswer，指标集两代不完全对齐

### VIS-07
- 能力类别: 视觉理解（独立榜单交叉核验 — MathVision）
- 具体主张: MathVision 官方榜单（抓取于 2026-07-17）上**没有 Kimi K3**；榜首为 GPT-5.4 (xhigh, w/ Python, 3rd-party eval) 96.1，第二 Gemini 3.1 Pro (w/ Python, 3rd-party) 95.7，第三 Kimi K2.6 (w/ Python) 93.2（开源榜第一）；无工具最高为 GPT-5.4 92.0（3rd-party）
- 证据等级: B
- 来源名称: MATH-Vision Main Leaderboard / Open Source Leaderboard
- 发布机构或作者: MATH-Vision 团队（NeurIPS DB Track 2024，CUHK 等）
- 原始页面地址: https://mathllm.github.io/mathvision/
- 发布日期: 榜单持续更新（最新条目日期 2026-04-28）
- 获取日期: 2026-07-17
- 涉及模型版本: 榜单含 Kimi K2.6 (87.4 no tools / 93.2 w/ Python)、Kimi K2.5 (84.2 / 85.0 w/ Python)；无 K3 条目
- Benchmark 或真实任务名称: MATH-Vision（3,040 题全量测试集）
- K3 的结果: 未在榜 → 官方宣称的 94.3 / 97.8（w/ python）未获榜单方收录或独立复核；若属实，97.8 将超过现榜首 96.1
- 对比模型及结果: GPT-5.4 w/ Python 96.1（3rd-party eval）；Gemini 3.1 Pro w/ Python 95.7（3rd-party eval）；K2.6 w/ Python 93.2（与官方模型卡一致）；K2.5 84.2（与官方博客一致）
- 测试条件（Harness / 思考强度 / 上下文管理等）: 榜单收录厂商提交与 3rd-party eval 两类，条目有标注
- 是否官方自测: 否（榜单方维护；K2.x 条目与官方口径一致，说明官方提交流程通畅）
- 可疑评测条件差异: K3 发布仅 1 天，榜单未收录可能只是时滞；不能据此断言官方分数不实
- 能支持什么: ①K2.6 的 MathVision 93.2（w/ Python）经过榜单方收录，与官方一致，增强了同协议下 K3 官方分的可信度；②截至 2026-07-17，K3 的 MathVision 分数仍属未独立复核状态
- 不能证明什么: 不能证明 K3 官方 94.3/97.8 为假；发布首日未上榜不构成反证
- 可信度: 高（榜单方一手页面，本次实际抓取）
- 限制说明: 榜单更新频率有限；「3rd-party eval」条目的评测方未逐一标明

### VIS-08
- 能力类别: 视觉理解（独立评测 — MMMU-Pro）
- 具体主张: Artificial Analysis 独立测得 Kimi K3 Max 的 MMMU-Pro 为 80.5%，低于 Moonshot 官方公布的 81.6（差 1.1 分）；AA 的 MMMU-Pro 独立榜单前三名未见 K3（Gemini 3.5 Flash high 84%、Gemini 3.5 Flash medium 84%、GPT-5.6 Sol max 83%）；同独立口径下 Gemini 3.1 Pro Preview 82.4% > K3 80.5%
- 证据等级: B
- 来源名称: kingy.ai《Kimi K3 Benchmarks, Specs and Pricing》（引 AA 独立数据）；benchlm.ai K3 页面（AA-MMMU-Pro 80.5%，标注来源 Artificial Analysis）；artificialanalysis.ai/evaluations/mmmu-pro（独立榜前三）
- 发布机构或作者: Artificial Analysis（独立评测方）；kingy.ai / benchlm.ai（转引与镜像）
- 原始页面地址: https://kingy.ai/blog/kimi-k3-benchmarks-specs-price-fable-5-gpt-5-6-sol/ ；https://benchlm.ai/models/kimi-3 ；https://artificialanalysis.ai/evaluations/mmmu-pro
- 发布日期: 2026-07-16（kingy.ai）；2026-07-16/17（benchlm）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 Max；Gemini 3.5 Flash、GPT-5.6 Sol、Gemini 3.1 Pro Preview、Grok 4.5 等
- Benchmark 或真实任务名称: MMMU-Pro（AA 独立运行）
- K3 的结果: 80.5%（AA 独立口径）
- 对比模型及结果: GPT-5.6 Sol (max) 83%、Gemini 3.5 Flash 84%、Gemini 3.1 Pro Preview 82.4%、Grok 4.5 High 80.4%
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 自有评测管线；与官方「3 次平均、官方协议」的测试条件不同
- 是否官方自测: 否
- 可疑评测条件差异: 官方 81.6 vs AA 80.5 差 1.1 分，可能原因：输入顺序/图像前置等协议细节、抽样次数（3 次平均）、API 配置差异；差值在同类历史案例中属常见范围
- 能支持什么: K3 的 MMMU-Pro 能力经独立复测处于 80-82 区间，官方 81.6 未夸大失真；同时独立口径下 K3 不敌 Gemini 3.1 Pro/3.5 Flash 与 Sol
- 不能证明什么: 不能解决 1.1 分差异的确切成因；AA 榜单抓取片段未直接显示 K3 行（80.5 来自 kingy.ai/benchlm 对 AA 数据的转引）
- 可信度: 中
- 限制说明: 80.5 为二手转引 AA 数据（两处独立转引相互印证）；MMMU 官方站（mmmu-benchmark.github.io）榜单为动态加载，本次抓取未能读取 K3 条目，MMMU 官方榜是否收录 K3 标「未验证」

### VIS-09
- 能力类别: 产品能力（第三方机构档案）
- 具体主张: Artificial Analysis 模型页确认 K3 输入模态=text+image、输出=text；标注为 Proprietary（权重尚未公开）；Intelligence Index v4.1 得分 57（#4/189）；整套评测 K3 消耗 130M 输出 tokens（远超中位 63M）、输出速度 62 t/s；AA 的 18 项独立评测清单中含 MMMU-Pro（Visual reasoning）
- 证据等级: B
- 来源名称: Artificial Analysis — Kimi K3 model page
- 发布机构或作者: Artificial Analysis
- 原始页面地址: https://artificialanalysis.ai/models/kimi-k3
- 发布日期: 2026-07（页面随评测更新）
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（reasoning 配置）
- Benchmark 或真实任务名称: AA Intelligence Index v4.1 及其 18 项独立评测（含 MMMU-Pro）
- K3 的结果: Index 57（#4/189）；模态 text+image→text；1M 上下文
- 对比模型及结果: 页面提示同类中位 Index 约 30；benchlm 镜像显示 Fable 5 59.9、GPT-5.6 Sol 58.9、K3 57.1
- 测试条件（Harness / 思考强度 / 上下文管理等）: AA 第一方 API 实测；Index 为英文文本套件（AA 自述 "English-only, text-only"，不含多模态与多语言）
- 是否官方自测: 否
- 可疑评测条件差异: AA 页面模态仅列 text+image，未列视频——反映 AA 评测覆盖而非模型能力上限（官方 API 文档确认支持视频输入，见 VIS-03）
- 能支持什么: 第三方机构层面确认 K3 的模态边界（图输入、文本输出）与综合档位；其视觉独立评测仅覆盖 MMMU-Pro 一项
- 不能证明什么: 不能覆盖视频理解与文档解析等视觉细分能力；Index 本身不含视觉
- 可信度: 高
- 限制说明: AA 视觉评测维度单一；「Proprietary」标注反映权重未发布之现状（官方承诺 2026-07-27 前开放）

### VIS-10
- 能力类别: 视觉理解（独立分析对官方视觉数据的审读）
- 具体主张: 独立分析指出：官方视觉对比仍为厂商采集（vendor-collected），部分视觉测试仅 3 次运行平均；这些数据「支持严肃的多模态能力主张，但不支持视觉全能桂冠」（"support a serious multimodal capability claim, not a universal vision crown"）；且官方引用的若干公开榜单上发布首日还看不到 K3 条目
- 证据等级: B
- 来源名称: kingy.ai《Kimi K3 Benchmarks, Specs and Pricing: How It Ranks vs Frontier and Open Models》
- 发布机构或作者: kingy.ai（独立分析博客，注明 "separates independent evaluation data from Moonshot AI's launch claims"）
- 原始页面地址: https://kingy.ai/blog/kimi-k3-benchmarks-specs-price-fable-5-gpt-5-6-sol/
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 Max 等
- Benchmark 或真实任务名称: MMMU-Pro、CharXiv、MathVision、OmniDocBench 等官方视觉行
- K3 的结果: 引用官方值并标注其局限（3 次平均、厂商自测）
- 对比模型及结果: Fable 5、GPT-5.6 Sol、Gemini 3.1 Pro、Grok 4.5、Muse Spark 1.1
- 测试条件（Harness / 思考强度 / 上下文管理等）: 分析对象为官方表 + AA 独立数据
- 是否官方自测: 否
- 可疑评测条件差异: 指出官方表混合 KimiCode/Claude Code/Codex 三种 harness，部分 K3 结果发布首日未出现在被引用的公开榜单上
- 能支持什么: 为官方视觉数据的可信度边界提供第三方审读框架：方向可信、幅度待复核
- 不能证明什么: 不构成对任何单项分数的独立复测
- 可信度: 中
- 限制说明: 分析性质来源；其引用的 AA 数字（如 MMMU-Pro 80.5）本文件已在 VIS-08 单独核验

### VIS-11
- 能力类别: 视觉理解（视觉闭环的社区/媒体旁证）
- 具体主张: 发布前匿名模型「Kivine」在 Arena 刷屏（社区依 K2.5「Kiwido」/K2.6「Kiwire」代号规律认定为 Moonshot K3）：一句话生成可玩的网页版 Minecraft 克隆与《杀戮尖塔》，画面透视稳定、动作衔接流畅、具备可玩性；另有 Flappy Bird 对比视频宣称 K3「明显优于」Opus 4.8
- 证据等级: D（媒体报道的社媒/Arena 演示，缺完整提示词与过程；媒体报道本身为 C 级记录，结论按 D 处理）
- 来源名称: 新浪财经（硅星人）《Kimi K3：很强，很贵，很爱给你炫技》；智东西/aitntnews《匿名模型Kivine外网刷屏》
- 发布机构或作者: 硅星人（周一笑）；智东西
- 原始页面地址: https://finance.sina.cn/stock/jdts/2026-07-17/detail-iniianxe7451387.d.html ；https://www.aitntnews.com/newDetail.html?newId=27311
- 发布日期: 2026-07-15/16/17
- 获取日期: 2026-07-17
- 涉及模型版本: Kivine（疑似 K3 匿名版）；Kimi K3
- Benchmark 或真实任务名称: 真实任务：一句话生成 Minecraft 克隆、杀戮尖塔、Flappy Bird 对比（Web 前端+游戏渲染）
- K3 的结果: 生成结果可直接打开游玩；媒体描述「视觉风格还原、空间结构建模、基础操作逻辑复现完成度较高」
- 对比模型及结果: Flappy Bird 视频称 K3「明显优于」Opus 4.8（视频证据，不可复核）；科技记者 Chris 对比 K3 与 GPT-5.6 Sol (xhigh)：GPT-5.6 光照与特效更好，K3 画面更流畅（见 VIS-13）
- 测试条件（Harness / 思考强度 / 上下文管理等）: Arena 匿名环境，条件不明
- 是否官方自测: 否（但 Kivine 身份未获官方正式确认，仅社区推断）
- 可疑评测条件差异: 匿名 Arena 演示普遍存在选择性展示；「明显优于」类视频无提示词、无多次采样对照
- 能支持什么: K3 的前端/游戏生成能力在发布前后有真实社区使用痕迹，与官方「视觉闭环」叙事方向一致
- 不能证明什么: 不能证明视觉闭环（截图迭代）的稳定性与成功率；Kivine=K3 属社区推断
- 可信度: 低
- 限制说明: 按项目规则，D 级证据不得作为主要结论唯一依据；此处仅作旁证

### VIS-12
- 能力类别: 视觉理解（视觉闭环媒体实测叙述）
- 具体主张: 媒体报道称「在实际测试中，K3 完成了从零开发一个包含完整光影和交互机制的 3D 小游戏的任务，整个过程包含视觉反馈驱动的多轮迭代」；并称模型可在源代码与渲染结果之间来回切换，结合截图、日志、测试结果判断下一步修改
- 证据等级: C
- 来源名称: 新浪财经《2.8万亿参数，Kimi K3凌晨发布，正面硬刚Claude和GPT》
- 发布机构或作者: 新浪财经（科技频道）
- 原始页面地址: https://finance.sina.cn/stock/jdts/2026-07-17/detail-iniiaxny7406527.d.html
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3
- Benchmark 或真实任务名称: 真实任务：从零开发 3D 小游戏（光影+交互机制），视觉反馈驱动多轮迭代
- K3 的结果: 完成任务（无量化指标）
- 对比模型及结果: 无
- 测试条件（Harness / 思考强度 / 上下文管理等）: 未披露（疑为观看官方演示或受控体验，文中未给出提示词/过程记录/产物链接）
- 是否官方自测: 否（但测试条件不可检查，可能转述官方演示）
- 可疑评测条件差异: 「实际测试」主体不明——是记者亲测还是观摩官方 demo，文中无法区分
- 能支持什么: 视觉闭环叙事在专业媒体渠道有一致的二手叙述
- 不能证明什么: 不构成独立复现；无产物、无过程
- 可信度: 低
- 限制说明: 与官方博客案例高度同源，独立性存疑

### VIS-13
- 能力类别: 视觉理解（第三方对比体验 — 游戏画面生成）
- 具体主张: 科技记者 Chris 对比 K3 与 GPT-5.6 Sol（extra high）的游戏画面生成：GPT-5.6 在光照和特效方面更好，K3 的画面流畅得多
- 证据等级: D
- 来源名称: aitntnews《匿名模型Kivine外网刷屏，开发者们都在猜：这是Kimi-K3？》
- 发布机构或作者: aitntnews（转述科技记者 Chris 的对比）
- 原始页面地址: https://www.aitntnews.com/newDetail.html?newId=27311
- 发布日期: 2026-07-16
- 获取日期: 2026-07-17
- 涉及模型版本: Kivine/疑似 K3 vs GPT-5.6 Sol (xhigh)
- Benchmark 或真实任务名称: 游戏画面生成对比（主观体验）
- K3 的结果: 流畅度更好；光照/特效逊于 GPT-5.6
- 对比模型及结果: GPT-5.6 Sol：光照特效更好
- 测试条件（Harness / 思考强度 / 上下文管理等）: 未披露
- 是否官方自测: 否
- 可疑评测条件差异: 主观观感、单一任务、无过程记录
- 能支持什么: 第三方体验中 K3 并非全面碾压——至少在画面质感上存在逊于 GPT-5.6 的维度
- 不能证明什么: 任何量化结论
- 可信度: 低
- 限制说明: 双重转述（媒体转述个人体验），按 D 级处理

### VIS-14
- 能力类别: 产品能力（第三方 hands-on）
- 具体主张: 独立博客 hands-on（2026 年 7 月，Kimi Code 桌面客户端 + K3 Max）：确认产品形态（K3 Max / K3 Swarm Max 两变体、按会员等级分层 256K/1M 上下文、官方文档确认图像+视频输入）；实测集中在长程编程（原生 Mac 界面构建，单次运行超 1 小时），**未涉及视觉闭环复现**；并指出 K3 当前仅 max 思考档、输出冗长
- 证据等级: C
- 来源名称: aireiter.com《Kimi K3: The 1M-Context Agent Flagship, Hands-On》
- 发布机构或作者: AIReiter（独立博客）
- 原始页面地址: https://aireiter.com/blog/kimi-k3
- 发布日期: 2026-07-17
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3 Max（Kimi Code 桌面端）
- Benchmark 或真实任务名称: 真实任务：为网络工具构建原生 Mac 界面（长程编程）
- K3 的结果: 体感约 Claude Opus 4.8 档；4 小时配额窗跑大任务仅耗约 15%
- 对比模型及结果: 引用官方表与 AA 排名
- 测试条件（Harness / 思考强度 / 上下文管理等）: Kimi Code 桌面客户端，max thinking
- 是否官方自测: 否
- 可疑评测条件差异: 无（但其视觉部分仅转述官方文档）
- 能支持什么: 发布首日第三方实测主要验证编程与产品形态；视觉闭环（截图迭代）截至 2026-07-17 未见完整第三方复现记录
- 不能证明什么: 不能证明视觉闭环不可复现——只是尚未有人公开复现
- 可信度: 中
- 限制说明: 单个作者、单日体验

### VIS-15
- 能力类别: 视觉理解（独立榜单交叉核验 — OmniDocBench）
- 具体主张: OmniDocBench 官方仓库（opendatalab）的 end2end 评测模型列表中**没有 Kimi K3**（列表以 MinerU、GLM-OCR、PaddleOCR-VL、dots.ocr 等文档解析专用模型为主）；社区 issue 显示该榜分数对推理管线高度敏感（有用户本地复现 GLM-OCR 仅得 93，官方报 94.6）
- 证据等级: B
- 来源名称: OmniDocBench GitHub README + GLM-OCR issue #47
- 发布机构或作者: OpenDataLab（上海人工智能实验室）；GLM-OCR 仓库社区
- 原始页面地址: https://github.com/opendatalab/OmniDocBench/blob/main/README.md ；https://github.com/zai-org/GLM-OCR/issues/47
- 发布日期: README 持续更新；issue 为 2026-02-04
- 获取日期: 2026-07-17
- 涉及模型版本: Kimi K3（未收录）；GLM-OCR 等
- Benchmark 或真实任务名称: OmniDocBench（文档解析端到端评测）
- K3 的结果: 官方宣称 91.1（见 VIS-01），榜单方未收录、无第三方复现
- 对比模型及结果: 官方表内对比：Fable 89.8、Opus 4.8 87.9、GPT-5.5 89.4、Sol 85.8
- 测试条件（Harness / 思考强度 / 上下文管理等）: OmniDocBench 官方评测管线要求 md 输出 + quick_match 等配置；复现敏感度有社区实证
- 是否官方自测: 否（榜单方页面）
- 可疑评测条件差异: OmniDocBench 分数依赖推理方式（图像 vs PDF 输入）、prompt 与后处理；K2.5 用的是 OmniDocBench **1.5**（88.8），K3 标 OmniDocBench（91.1）——版本口径差异待技术报告澄清
- 能支持什么: K3 的 OmniDocBench 91.1 目前只有官方口径；该 benchmark 本身复现敏感，跨来源比较需谨慎
- 不能证明什么: 不能证明 91.1 不可复现；通用模型本就不常在 OmniDocBench 官方模型列表中
- 可信度: 高（对「榜单未收录」这一事实）；对分数本身的推断为低
- 限制说明: 官方列表偏向文档解析专用模型，通用多模态模型缺席属常态；注意与 VIS-05 的版本口径问题联动

---

## 附：视觉维度关键冲突点汇总（便于主研究员整合）

1. **口径冲突**：任务清单/部分媒体写「MathVision 94.3（w/ python）」，官方原文为 94.3（无 python）/ 97.8（w/ python）。
2. **MMMU-Pro 官方 vs 独立**：81.6（官方自测）vs 80.5（Artificial Analysis 独立），差 1.1 分，方向一致、幅度存疑。
3. **官方视觉表内 K3 多数行非第一**：12 个视觉指标中 K3 仅 OmniDocBench 明确第一（ZeroBench_main 与 Fable 并列）；MMMU-Pro、MathVision、BabyVision、PerceptionBench 均输 Fable 或 Sol。
4. **内部基准 K3 也不夺冠**：PerceptionBench（Moonshot 自建）K3 58.5 < Sol 59.7。
5. **V* 指标消失**：K2.6 官方卡有 V* w/ python 96.9，K3 官方表不再列出；K3 的 V* 分数标「未验证」。
6. **独立榜单缺口**：MathVision 官方榜、OmniDocBench 官方仓库列表均未收录 K3（发布首日，可能为时滞）；MMMU 官方榜动态加载未能核实。
7. **视觉闭环复现缺口**：截至 2026-07-17，未见带完整提示词/过程/产物的第三方视觉闭环复现；仅有 Arena 匿名演示（D 级）与媒体转述（C 级）。
