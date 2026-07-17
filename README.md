# Kimi K3 能力证据地图（Kimi K3 Self-Audit & Evidence Map）

一次**可审计的模型尽调**：以 K3 自身为研究对象，收集、核验并分级 207 条证据，回答一个问题——

> **K3 到底进步了什么，哪些尚未被证明？**

研究截止 **2026-07-17**（Kimi K3 发布后第 1 天）。这不是宣传稿，也不是官方跑分汇总：所有证据按来源类型四级标注（A 官方一手 / B 独立评测 / C 媒体与用户案例 / D 未验证信息），冲突数据双向保留，反例（87 条）刻意多于支持证据（64 条）。

最终成果是一篇**六幕交互式数据新闻**（深色编辑部风格）：能力跃迁装置 → 五代演进轨迹 → 6×6 证据矩阵 → Benchmark 对比舞台 → 自主性双面模块 → 结论分岔器。

![封面](cover_3x4.png)

## 在线网页入口

- **GitHub Pages**（在仓库 Settings → Pages 启用后生效）：`https://sakannnna.github.io/kimi-k3-self-audit/`
- 完整证据库：`https://sakannnna.github.io/kimi-k3-self-audit/evidence.html`
- 也可以直接下载 **`index_single.html`** 单文件版，双击即用，无需任何其他文件

## 主要发现

1. **K3 的能力并非首创，而是闭环**：多模态 = K2.5 已有，Agent Swarm = K2.5/2.6 已有，代码专项 = K2.7 Code；K3 真正的新增是 2.8T 规模、KDA/AttnRes/LatentMoE 架构、1M 上下文，以及把这些能力接成「理解 → 计划 → 调用工具 → 执行 → 查看结果 → 修改 → 交付」的完整执行闭环。
2. **证据分布不均**：编程和 Agent 的证据最完整；视觉与知识工作已有较强迹象；**100 万上下文的质量证据反而最薄弱**——官方 35 项评测中没有任何长上下文检索类测试。
3. **多数差距只是"接近"**：在可比口径下 K3 进入第一梯队（AA 智能指数第 4、Vals 总榜第 2），但与 Fable 5 / GPT-5.6 Sol 的多数相邻差距在误差范围内。
4. **跑分高度依赖测试条件**：Terminal-Bench 同一模型三个口径 88.3 / 85.0 / 80.9（Harness 差约 7 分）；SWE-Marathon 官方自报与官方榜单严重冲突，至今未仲裁。
5. **进步的另一面是行动范围**：官方自己承认三项局限——对思考历史敏感（Harness 不完整回传会"极不稳定"）、过度主动可能替用户做决定、综合体验仍落后 Fable 5 与 GPT-5.6 Sol。
6. **是否需要焦虑**：日常任务 K3 已足够（模型差距通常小于使用方式差距）；复杂任务值得作为主力候选但需检查稳定性与成本；极限任务上最强闭源模型的最后一段优势依然真实。

## 文件结构

```
index.html            六幕叙事主页（配合 story_data.js 使用）
index_single.html     零依赖单文件版主页（数据已内联）
evidence.html         完整证据库（配合 data.js：207 条证据、52 条 Benchmark、方法论全文）
story_data.js         叙事数据集（build_story.py 生成）
data.js               证据库数据（build_data.py 生成）
evidence.json         207 条证据定稿数据（含来源聚类与置信度评分）
sources.csv           59 个去重来源清单
methodology.md        研究方法、来源类型定义、聚类与评分规则、局限
research_log.md       研究过程日志（分工、关键词、17 条冲突清单、人工判断点）
redesign_plan.md      前端重构设计方案（12 节）
qa_report.md          测试报告与验收逐条回应
recording_script.md   10–15 秒网页演示录屏脚本
conclusions_final.md  定稿结论（三栏 + 六维 + 焦虑问答）
review_bias.md        红队反偏见审查报告
data_contract.md      数据字段契约
*_3x4.png             5 张小红书 3:4 图（封面/演进/证据矩阵/Benchmark/限制）
research_notes/       12 份原始研究笔记（约 450 KB 一手材料）
build_*.py            可复跑构建脚本（数据 → 网页/图片全链路）
make_posters.py       小红书图片生成脚本
index_template.html   index.html 的构建模板
```

## 本地打开方法

- 双击 `index.html`（需与 `story_data.js` 同目录）或双击 `index_single.html`（无任何依赖）
- 证据库：双击 `evidence.html`（需与 `data.js` 同目录）
- 纯静态、零外部依赖、断网可用；Chrome / Edge / Firefox / Safari 均可
- 数据更新：`python build_data.py && python build_story.py && python build_index.py`；图片更新：`python make_posters.py`

## 数据与方法说明

- **来源类型四级**：A 官方一手（103 条）/ B 独立评测（39 条）/ C 媒体与用户案例（53 条）/ D 未验证信息（12 条）
- **来源聚类**：207 条证据归入 63 个来源簇（独立 56、官方相关 7），转载归入原始出处簇；页面中的"证据数量"按独立证据簇统计
- **置信度评分**：每条证据带独立性 / 方法透明度 / 可复现性 / 相关性 / 综合置信度五个分数——**这是结构化启发评分，不是真值**（规则见 methodology.md 第 8 节）
- **冲突处理**：不选取有利结果；双向呈现；检查模型版本 / Agent Harness / 思考强度 / 上下文管理 / 评测时间差异；说明为何暂时不能直接比较

## 研究局限

- 研究截止 K3 发布后**第 1 天**，多数分数为官方自测；DeepSWE、FrontierSWE、SWE-Marathon 等官方榜单当时尚未收录 K3
- SWE-Marathon 数字冲突未仲裁；部分独立机构数值经镜像交叉确认（原页 JS 渲染无法直读）
- 内部 Benchmark（Knowledge Work Bench、Kimi Code Bench 2.0、DECK-Bench、PerceptionBench）无法独立审计
- 关键复核时点：**2026-07-27 权重发布与技术报告**

## 免责声明

- 本项目为独立研究整理，与月之暗面（Moonshot AI）**无隶属或商业关系**
- 所有数字均可追溯至 `evidence.json` 中的原始来源 URL；引用请保留来源与日期标注
- 内容不构成任何投资、采购或选型建议

## License

研究内容与代码以 MIT 发布；引用的第三方数据、商标与评测结果归原权利人所有。
