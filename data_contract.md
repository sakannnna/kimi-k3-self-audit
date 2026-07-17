# 数据契约 — story_data.js 与 data.js

> 面向两名前端工程师。两个文件均为 `window.*` 全局赋值，`<script src>` 引入即可（file:// 协议可用，无需 fetch）。
> 生成链路：`evidence.json`（唯一事实源）→ `build_story.py` → `story_data.js` + 写回 `evidence.json` 新字段；`evidence.json` + `conclusions_final.md` → `build_data.py` → `data.js`。禁止手工编辑两个 js 产物；改数据请改 evidence.json 后重跑脚本。
> 规则文档：`methodology.md` 第 6–9 节。评分是结构化启发评分，不是真值；冲突口径全部保留，前端不得隐藏 counter 证据。

---

## 一、story_data.js（六幕叙事页）

`window.STORY_DATA = { generatedAt, source, capabilityChain, evolution, matrix, benchmarks6, autonomySpectrum, conclusionBranches, stats, heroJudgments }`

### 1. capabilityChain（第一幕：能力链，6 层）

```json
[{ "layer": "长文本", "earliestModel": "早期 Kimi / K2", "note": "一句说明", "evidenceIds": ["EVO-01"] }]
```

- 六层固定顺序：长文本 / 多模态 / 工具调用 / 长程执行 / 视觉反馈闭环 / 知识工作交付。
- `earliestModel` 为最早出现该能力的模型代（多模态=K2.5、Agent Swarm=K2.5/K2.6、代码专项=K2.7 Code、视觉反馈闭环与知识工作交付=K3 才完整）。

### 2. evolution（第二幕：五代演进，5 代）

```json
[{ "version": "K2.5", "date": "2026-01",
   "trulyNew":         [{ "text": "...", "evidenceIds": ["EVO-05"] }],
   "inherited":        [{ "text": "...", "evidenceIds": ["EVO-13"] }],
   "strengthened":     [{ "text": "...", "evidenceIds": ["CTX-10"] }],
   "mistakenAsK3First":[{ "text": "原生视觉/多模态输入", "actualOrigin": "K2.5（2026-01）", "evidenceIds": ["EVO-05"] }] }]
```

- 五代固定：K2 / K2.5 / K2.6 / K2.7 Code / K3。
- `mistakenAsK3First`：该代能力中常被误认为 K3 首创的项，`actualOrigin` 标真实首创代；K3 节点此数组为空（它是被误记的目的地）。数组可为空，前端需判空。

### 3. matrix（第三幕：六维 × 六列证据矩阵）

```json
{ "columns": ["官方规格","官方Benchmark","独立评测","独立复现","用户案例","失败反例"],
  "rows": [{ "dimension": "长程编程", "dimensionName": "长程编程",
    "cells": { "官方规格": { "itemCount": 0, "clusterCount": 0, "unverifiedCount": 0,
                            "coverage": 0, "hasConflict": false, "hasCounter": true,
                            "topSupport": [], "topCounter": "CODE-07", "cannotProve": "本维度暂无此类证据" },
               "...": "其余五列同构" } }] }
```

- 6 行 × 6 列 = 36 格；`cells` 以列名为键，六列全量存在（空格的 itemCount=0）。
- `clusterCount`：按 `source_cluster` 去重的独立证据簇数；`unverifiedCount`：格内 D 级（未验证信息）条目数；`coverage`：0–3。
- `hasCounter` 为行级标记（该维度存在反例即 true），非格内统计；`topCounter` 在该列无 counter 时回退为维度级反例，前端应据此做弱化展示。
- 列归类规则见 methodology.md 第 9 节；「产品能力/局限与失败/演进史」三个跨维度分类的 100 条不进入 matrix。

### 4. benchmarks6（第四幕：六个代表 benchmark）

```json
[{ "id": "terminal-bench-2.1", "name": "Terminal-Bench 2.1（三口径）",
   "k3": 88.3, "k3Label": "官方自报（KimiCode）",
   "k3Alt": [{ "label": "AA 独立（Terminus 2 + e2b，pass@1 avg@3）", "value": 85.0 }],
   "unit": "分",
   "k26": null, "k27code": null, "k26Note": "K2.6 仅有 Terminal-Bench 2.0=66.7（版本不同，不可比）",
   "gpt56sol": 89.5, "gpt56solLabel": "AA 口径 Sol (xhigh)；…",
   "fable5": 84.6, "fable5Label": "官方表引 AA（Terminus 2）；…",
   "source": "…", "officialSelfTest": true, "harness": "…", "thinking": "max",
   "comparable": false, "comparableReason": "…", "comparableNote": "（仅 comparable=true 时出现）",
   "k3Gap": { "value": 4.5, "direction": "落后", "close": false, "note": "…" },
   "evidenceIds": ["OFF-02"] }]
```

- `k26` / `k27code`：evidence.json / research_notes 无值即为 `null`（未编数），前端显示「—」并附 `k26Note`。
- `comparable=false` 时必须同屏展示 `comparableReason`；`comparable=true` 时 `comparableReason=null`、给 `comparableNote`。
- `k3Gap.direction` ∈ {领先, 落后, 持平}；`close=true` 表示差距 <2 个百分点，UI 标「接近」。
- `officialSelfTest` 指主值（k3）是否厂商自测；`k3Alt` 中的独立口径在 label 内注明。

### 5. autonomySpectrum（第五幕：自主性光谱，6 场景）

```json
[{ "scene": "搜集资料", "benefit": "能力收益", "risk": "主要风险",
   "promptAdvice": "提示词约束建议", "evidenceIds": ["RES-11"] }]
```

- 六场景固定：搜集资料 / 修改代码 / 自动调用工具 / 多小时持续运行 / 自动改变方案 / 未经确认采取行动（自主性递增）。
- benefit 与 risk 必须同屏，不得只渲染 benefit。

### 6. conclusionBranches（第六幕：三任务分支结论）

```json
{ "branches": [{ "branch": "daily", "label": "日常任务", "text": "K3 已经足够强，模型差距通常小于使用方式带来的差距。", "evidenceIds": ["IND-01"] },
                { "branch": "complex", "label": "复杂任务", "text": "…" },
                { "branch": "extreme", "label": "极限任务", "text": "…" }],
  "footer": { "fixedLine": "结尾固定语", "finePrint": "小字声明" } }
```

- `text` 为给定文案，不得改写；`footer.fixedLine` 与 `finePrint` 为页尾固定内容，原样渲染。

### 7. stats / heroJudgments

```json
"stats": { "totalClusters": 63, "officialClusters": 5, "independentClusters": 56, "conflictPoints": 36 },
"heroJudgments": ["首屏判断一", "首屏判断二", "首屏判断三"]
```

- 克制版统计：不再突出 207；`conflictPoints` = suspiciousDiff/limitations 命中冲突关键词的条目数。
- `heroJudgments` 三句与 data.js 完全一致（沿用 conclusions_final.md 首屏三句）。

---

## 二、data.js（evidence.html 附录页）

`window.EVIDENCE_DATA = { meta, dimensions, timeline, timelineExtra, benchmarks, evidence, conclusions, heroJudgments, caseGroups, gradeLegend }`

### meta

```json
{ "project": "...", "generatedAt": "2026-07-17", "accessDate": "2026-07-17",
  "counts": { "totalEvidence": 207, "gradeA": 103, "gradeB": 39, "gradeC": 53, "gradeD": 12,
              "support": 64, "counter": 87, "neutral": 56,
              "verifiedSources": 49, "officialSources": 8, "independentSources": 11 },
  "schemaNote": "k3position 必须与 caveat 同屏…",
  "clusterStats": { "totalClusters": 63, "officialClusters": 5, "independentClusters": 56, "note": "…" } }
```

- `counts` 为历史口径，保持不变；`clusterStats` 为本次新增。

### dimensions（6）/ timeline（5）

- dimensions：`{ id, name, summary, evidenceLevel, judgment, strongestSupport[], mainCounter[], vsOldKimi, userMeaning }`。
- timeline：`{ version, date, newCapabilities[], note, evidenceIds[] }`；`timelineExtra.K3.notFirst[]` 为「非 K3 首创」标签。

### benchmarks（52）

```json
{ "id": "terminalbench21-aa", "name": "…", "category": "coding", "k3": 85.0, "unit": "分",
  "rivals": [{ "model": "GPT-5.6 Sol (xhigh)", "score": 89.5 }],
  "source": "…", "official": false, "harness": "…", "thinking": "…",
  "evidenceIds": ["CODE-04"], "caveat": "…", "k3position": "落后", "positionBasis": "independent" }
```

- 渲染 `k3position` 必须与同条 `caveat` 同屏（meta.schemaNote 纪律）。

### evidence（207）— 每条字段

原有 21 字段：`id, dimension, claim, grade, sourceName, publisher, url, pubDate, accessDate, models, benchmark, k3result, rivals, conditions, officialSelfTest, suspiciousDiff, supports, doesNotProve, confidence, limitations, stance`。

本次新增 5 字段（全部 207 条已覆盖）：

| 字段 | 类型 | 说明 |
|---|---|---|
| `original_source_id` | string | 规范来源 ID（小写蛇形，如 `official_blog`、`artificial_analysis`、`huxiu`、`simon_willison`、`reddit_rkimi`） |
| `source_cluster` | string | 来源簇中文名（同一发布者/机构/作者一簇；转载归入原始出处簇） |
| `independent_from_official` | bool | 与月之暗面无隶属/无官方供稿关系 = true；官方渠道、官方引自测、第三方转引官方自报、整体转述官方材料 = false |
| `is_reproduction` | bool | 有完整提示词/过程/可检查结果的独立复现或 hands-on 实测 = true（33 条） |
| `scores` | object | `{ independence, transparency, reproducibility, relevance, composite }`；前四项 1–5 整数，composite 加权（0.3/0.25/0.25/0.2）保留 1 位小数；启发评分，非真值 |

- `grade` ∈ A/B/C/D，UI 层改称来源类型：A 官方一手 / B 独立评测 / C 媒体与用户案例 / D 未验证信息（methodology.md 第 6 节）。
- `officialSelfTest` 存在 `null`（非 benchmark 条目），前端需判空。

### conclusions / heroJudgments / caseGroups / gradeLegend

- `conclusions`：`{ dateLine, preamble[], columns[3]{title,rule,items[]{lead,text,ids[]}}, dimensionJudgments[6]{name,dimId,level,text,ids[]}, whatsNew{notNewIntro,notNew[5],reallyNew[5]}, anxiety{question,shortAnswer,points[5],adviceIntro,advice[2]}, notes[5] }`。
- `heroJudgments`：3 句，与 story_data.js 一致。
- `caseGroups`：4 组 × 共 18 条 `{ title, artifact, summary, evidenceIds[] }`。
- `gradeLegend`：4 项 `{ grade, name, desc }`。

---

## 三、共用纪律

1. 所有 `evidenceIds` 均指向 `evidence` 数组中真实存在的 `id`（构建脚本已断言）；前端可直接按 id 建索引联查详情。
2. 冲突与反例（stance=counter 共 87 条）必须与 support 同权展示；不得按 composite 排序后截断隐藏。
3. 官方自测数字（officialSelfTest=true）须带「厂商自测」标识；`comparable=false` 的对比须附原因。
4. D 级/未验证信息不作为任何结论文案的唯一依据。
