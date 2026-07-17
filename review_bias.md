# Kimi K3 能力证据地图 — 反偏见审查（红队）

审查日期：2026-07-17｜审查范围：evidence.json（207 条证据 / 52 条 benchmark / 六维判断 / 时间线）、conclusions_draft.md、methodology.md；抽查 research_notes\ 中 04_coding、03_evolution、06_vision、10_independent、11_media、01_official 比对关键数字。

## 总体判定：需修改后进入网页制作

证据纪律整体优秀（冲突双向保留、反面证据充分、官方自认局限收录完整），但存在 3 处硬性事实/纪律错误（P0）与若干限定缺失，必须在网页化前修正。

## 逐项审查结果

1. **营销语言：通过。** 全文无「遥遥领先/全面超越/国产之光/碾压/吊打」作为主张出现；「最强」「碾压」仅见于引述、否定句（如"'最强编程模型'不成立"）或媒体错误记录（REA-15、MED-12）。轻微：栏1#1 标题写「总榜第 3–4 名」，标题层保留了未证实的媒体口径 #3（正文已仲裁为 AA 页面 #4），建议标题直接写第 4。

2. **「领先/第一」限定条件：部分通过（2 处不通过）。**
   - 栏1#6 Arena 前端榜第一：已注明 1,757 票、±17、初步榜、偏好投票非正确性 ✓；**但未注明同一 Arena 体系文本总榜仅约 #9**（IND-11 有证据：1486 Elo、3,026 票、区间 #4–27）——不通过，必须补。
   - 栏1#4 AutomationBench-AA 第一：注明 AA 原文可核 ✓；但未注明前三名差距仅 1.3–1.5 分、单次运行噪声可改名次，且未注明 Objectives Completed 子项第一是 Grok 4.5（80%，K3 75% 第二，总分第一主要来自更少违规）——必须补。
   - 栏1#3 GDPval-AA：1668 vs 1687 已双向 ✓；但「开源模型第一」未注明 AA 当前将 K3 标为 proprietary（权重未发布，7-27 前仅是承诺；"top-ranked open-source"是 llm-stats 自家口径）；CI ±31 未提。栏1#1「开源第一梯队」、evidence.json research 维度 summary（line 88）「开源第 1」同病，均需加限定。

3. **六维正反证据：通过。** 六个 dimension 均有 strongestSupport + mainCounter；judgment 均标「官方自测口径」，未把官方自测数字当独立结论。小瑕疵：vision judgment（line 69）称 OmniDocBench「优势方向有官方与案例支持」——实际仅官方自测（VIS-01）+ 官方榜未收录（VIS-15），无独立案例，建议改为「仅官方自测支持」。

4. **D 级证据：1 处不通过。** 12 条 D 级（EVO-06、VIS-11、VIS-13、CTX-16、REA-15、IND-15、MED-08、USR-08、USR-09、USR-17、USR-18、USR-20）无一单独支撑三栏结论 ✓；但 conclusions 第四节第 5 条「偏好榜第一与真实任务翻车案例并存 [OFF-17][USR-08][MED-08]」中「翻车案例」仅由两条 D 级支撑（USR-08 Mollick 循环吐槽、MED-08 快科技 20 分钟 SVG），OFF-17 只证明 UX 差距。违反自定的「D 级不作唯一依据」纪律。改法：换引 MED-02（C，虎嗅小蜜蜂翻车）与 USR-19（C，Rush Test 5 处具体缺陷）。

5. **内部 benchmark 标注：通过，1 处表述不符。** kcb2（line 651）、deck-bench（line 1243）、perceptionbench（line 1667）caveat 均含「无法独立审计」✓；Knowledge Work Bench 无 benchmark 条目（RES-13 已说明其仅为一图无分数表），但 methodology 第 5 节第 2 条称四个内部 benchmark「的 caveat 均标注『无法独立审计』」——与实际不符，需改为「三个有条目的内部 benchmark 均标注；Knowledge Work Bench 无公开分数、未单列条目」。

6. **时间线归属：通过主项，1 处内部矛盾。** 视觉/多模态→K2.5、Agent Swarm→K2.5/K2.6、代码专项→K2.7 Code 归属全部正确，K3 节点明确「非首创」✓。但 timeline K2.5 条目（line 172）写「图像+视频输入」，与 VIS-03（API 文档：kimi-k2.5 仅理解图片，视频自 K2.6/K2.7/K3 起）及 vision 维度 vsOldKimi（line 82 已正确注明）矛盾；EVO-05 未记录该冲突。时间线需加注两口径冲突（官方博客列过 VideoMMMU vs API 文档称仅图片）。

7. **冲突数字双向保留：通过。** 五组抽查全部双向：SWE-Marathon 42.0 vs 官方榜 Grok 29.0（CODE-07 + benchmark caveat，结论栏2#3 未仲裁 ✓）；Terminal-Bench 88.3/85.0/80.9 三条独立 benchmark ✓；BrowseComp 91.2/90.4 两条 + BenchLM 快照 Sol 92.2（AGT-02）✓；GDPval-AA 1668/1687（AGT-07、REA-15、methodology 规则 6 取 1668）✓；AIME 96.7（aime2026-backfill + REA-03/04/05/06，栏3#2）✓。额外收录了 GPQA 91.2 vs 93.5、HLE 58.7 vs 43.5/56.0 的官方内冲突（REA-05/06），加分。

8. **栏1 分类合理性：基本通过。** 逐条核对：#1（AA 57、#4/148，IND-01/REA-09/CODE-11 多源 ✓）、#5（AA-Briefcase 第 2，官方脚注引 AA + 媒体转引 ✓）、#7（MMMU-Pro 81.6 vs AA 80.5 双源互证 ✓）、#8（规格定价三方一致 ✓）、#9/#10（官方自认，符合栏1 收录规则 ✓）。#2 GPQA 标题已写明「官方自测」，独立互证仅 benchlm 单镜像行（IND-16 limitations 已注明），可留栏1 但建议条内注明独立证据强度。#3/#4/#6 按第 2 项补限定后可留栏1，无需整体降级。

9. **「是否需要焦虑」：框架通过，3 处需改。** 覆盖可获得性、成本、任务完成率、稳定性/速度、产品体验、分层建议，非唯跑分 ✓。问题：
   - **事实错误（P0）**：第四节第 2 条「低于 Sol 的 $1.04 与 Fable 的 $1.80」——$1.80 是 Opus 4.8 的每任务成本（USR-15/MED-05/IND-06 三处一致），不是 Fable 5。
   - 第 3 条「综合位于第 2–4 名区间」漏掉 llm-stats 第 7/330（IND-14），应改为「第 2–7 名，取决于榜单口径；价格敏感口径明显吃亏」。
   - 第 1 条「Fable 5 与 Sol 获取门槛显著更高（订阅等级与区域限制）[MED-06][MED-15]」：两条引用均不支撑该句（MED-06 是 K3 上手实测、MED-15 是本地部署/定价），属无证据断言，需补来源或改为定性背景。
   - 分层建议「幻觉率差距」（line 91）：USR-15 仅为 K3 vs K2.6（39%→51%）且口径存疑（aa-omniscience caveat 已注明），不能证明 Fable/Sol 幻觉率更低，建议改写为「K3 幻觉率较 K2.6 恶化的信号（口径待核）」。

10. **stance 抽查 20 条：通过。** 抽查 OFF-01/02/04/06/13/16、CODE-09/15、AGT-02/15、VIS-07/11/13、CTX-04/11/16、REA-04、RES-08/11、USR-03/04、MED-06、IND-12 共 23 条，未发现反例错标 support；官方演示/规格按 methodology 明示规则标 support 属规则内行为。提醒：stance=support 集合被官方材料主导（A 级 103 条），下游使用必须联合 grade 过滤。边缘条目 3 条：CTX-16（D 级轶事标 support，其 doesNotProve 自述「不能证明任何结论」，建议改 neutral）、VIS-11（D 级 Kivine 演示标 support，可保留但同上提醒）、REA-04（官方回填表标 support，supports 实指「官方表述的出处」，建议加注释防误读）。

11. **benchmark caveat 防混轴：通过，1 个结构性隐患（进网页前必须处理）。** caveat 普遍写明 harness/口径/榜单收录状态/「不可混用」（terminalbench-official、automation-bench 等），Elo 条目注明漂移与 CI ✓。隐患：k3position=「领先」出现在 swe-marathon、browsecomp-300k、deepsearchqa、spreadsheetbench2、zerobench、omnidocbench、frontend-arena 等条目，反映的是官方表内位置或争议口径；网页若单独渲染 k3position 而不同屏 caveat，会把证据本身已否定的「第一」重新放大。必须改：k3position 与 caveat 绑定渲染，或拆为 officialTablePosition / independentPosition 两字段。

## 必须修改清单（按优先级）

- **P0-1** conclusions_draft.md 第四节第 2 条（line 84）：「Fable 的 $1.80」→「Opus 4.8 的 $1.80」（依据 USR-15/MED-05/IND-06）。
- **P0-2** conclusions_draft.md 栏1#6（line 17）：补「同一 Arena 体系文本总榜仅约 #9（3,026 票初步，IND-11）」。
- **P0-3** conclusions_draft.md 第四节第 5 条（line 87）：翻车案例引用由 [USR-08][MED-08]（均 D 级）换为 [MED-02][USR-19]（均 C 级）。
- **P1-4** 「开源第一/开源第一梯队」加 proprietary 限定：栏1#1（line 12）、栏1#3（line 14）、evidence.json line 88 research summary；建议统一为「开放权重口径第一（权重承诺 2026-07-27 前发布，AA 当前标注 proprietary）」。
- **P1-5** 栏1#4（line 15）：补「前三名差距仅 1.3–1.5 分、单次噪声可改名次；Objectives Completed 子项第一为 Grok 4.5（80%）」（IND-04 caveat）。
- **P1-6** evidence.json 时间线 K2.5 条目（line 172）：「图像+视频输入」标注与 VIS-03 的口径冲突（K2.5 API 仅图像输入，视频自 K2.6 起；官方博客曾列 VideoMMMU）。
- **P1-7** 第四节第 3 条（line 85）：「第 2–4 名区间」→「第 2–7 名（AA #4、Vals #2、llm-stats #7，IND-14）」；第 1 条「获取门槛」句补来源或改为定性表述。
- **P2-8** methodology.md 第 5 节第 2 条：改为「三个有条目的内部 benchmark caveat 均标注无法独立审计；Knowledge Work Bench 无公开分数表、未单列条目」。
- **P2-9** evidence.json k3position 字段：网页渲染必须与 caveat 绑定，或拆分 official/independent 两字段（进网页制作前的结构化前置修改）。
- **P2-10** evidence.json vision judgment（line 69）：「有官方与案例支持」→「仅官方自测支持」。

## 可选改进建议

1. 栏1#5 补 AA-Briefcase 1548→1547 的 Elo 漂移一句（aa-briefcase caveat 已有）。
2. 栏1#3 补 GDPval-AA CI ±31（与 Sol xhigh 差距约 1σ 边缘）。
3. 网页端对 stance=support 的证据默认联合 grade≥B 过滤展示，避免官方材料主导「支持」面。
4. CTX-16、REA-04 的 stance 建议改 neutral 或加立场注释。
5. meta.counts 建议脚本复核：人工抽点 stance=support 为 65，与 meta 的 66 差 1（可能为人工漏数，以脚本为准）。
6. 时间线 K2.7 Code 发布日期两说（06-15/06-25）已记录 ✓，网页可保留双口径。
7. 建议网页为每条 benchmark 默认展开 caveat 首句（harness/收录状态），而非折叠隐藏。
