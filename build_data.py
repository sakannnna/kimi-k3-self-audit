#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_data.py — 生成「Kimi K3 能力证据地图」网页的数据文件 data.js

输入（同目录）：
  - evidence.json         定稿结构化数据（meta / dimensions / timeline / benchmarks / evidence）
  - conclusions_final.md  定稿结论（解析为结构化对象）

输出：
  - data.js               window.EVIDENCE_DATA = {...}（供 index.html 以 <script src> 引入，
                          file:// 协议双击打开亦可正常工作，无需 fetch）

复跑：python build_data.py
脚本内置断言：条目数与解析结构不符合预期时会报错退出，保证可审计。
"""

import json
import re
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EVIDENCE_JSON = ROOT / "evidence.json"
CONCLUSIONS_MD = ROOT / "conclusions_final.md"
OUT_JS = ROOT / "data.js"

ID_RE = re.compile(r"\[([A-Z]{2,4}-\d{2})\]")


# ----------------------------------------------------------------------------- helpers

def extract_ids(text: str):
    """按出现顺序提取证据 ID（去重）。"""
    ids = []
    for m in ID_RE.finditer(text):
        if m.group(1) not in ids:
            ids.append(m.group(1))
    return ids


def strip_ids(text: str) -> str:
    """从展示文本中移除 [XXX-NN] 引用标记（ID 单独以徽章形式渲染）。"""
    t = ID_RE.sub("", text)
    return re.sub(r"[ \t]+", " ", t).strip()


def clean_md(text: str) -> str:
    return text.replace("**", "").strip()


def parse_item(line: str):
    """解析 '1. **lead** rest' 或 '- **lead**：rest' 形式的条目。"""
    m = re.match(r"^(?:\d+\.\s+|-\s+)(.*)$", line.strip())
    body = m.group(1)
    ids = extract_ids(body)
    body = strip_ids(body)
    bm = re.match(r"^\*\*(.+?)\*\*\s*[：:]?\s*(.*)$", body, re.S)
    if bm:
        lead, text = clean_md(bm.group(1)), clean_md(bm.group(2))
    else:
        lead, text = "", clean_md(body)
    return {"lead": lead, "text": text, "ids": ids}


def numbered_lines(block: str):
    return [ln for ln in block.splitlines() if re.match(r"^\d+\.\s", ln.strip())]


def bullet_lines(block: str):
    return [ln for ln in block.splitlines() if ln.strip().startswith("- ")]


# ----------------------------------------------------------------------------- conclusions parsing

def parse_conclusions(md: str) -> dict:
    out = {}

    # 头部信息：定稿日期行 + 两条引用块说明
    date_m = re.search(r"^定稿日期\s*(\S+?)，基于\s*(\d+)\s*条证据（(.+?)）。", md, re.M)
    out["dateLine"] = date_m.group(0).strip() if date_m else ""
    quotes = [ln.lstrip("> ").strip() for ln in md.splitlines() if ln.startswith("> ")]
    out["preamble"] = quotes

    # 按二级标题切分
    secs = re.split(r"^## ", md, flags=re.M)
    sec_map = {}
    for s in secs[1:]:
        title = s.splitlines()[0].strip()
        sec_map[title] = s

    # --- 一、三栏结论 ---
    sec1 = next(v for k, v in sec_map.items() if k.startswith("一、"))
    col_blocks = re.split(r"^### ", sec1, flags=re.M)[1:]
    columns = []
    for blk in col_blocks:
        head = blk.splitlines()[0].strip()
        hm = re.match(r"^栏\s*(\d+)[：:]\s*(.+?)(?:（(.+)）)?\s*$", head)
        title, rule = hm.group(2), (hm.group(3) or "")
        items = [parse_item(ln) for ln in numbered_lines(blk)]
        columns.append({"title": title, "rule": rule, "items": items})
    out["columns"] = columns

    # --- 二、六个维度的一句话判断 ---
    sec2 = next(v for k, v in sec_map.items() if k.startswith("二、"))
    dim_judgments = []
    for ln in bullet_lines(sec2):
        ids = extract_ids(ln)
        body = strip_ids(re.sub(r"^-\s+", "", ln.strip()))
        bm = re.match(r"^\*\*(.+?)（(.+?)，证据等级：(.+?)）\*\*[：:]\s*(.*)$", body, re.S)
        if bm:
            dim_judgments.append({
                "name": clean_md(bm.group(1)),
                "dimId": bm.group(2).strip(),
                "level": bm.group(3).strip(),
                "text": clean_md(bm.group(4)),
                "ids": ids,
            })
    out["dimensionJudgments"] = dim_judgments

    # --- 三、相比旧 Kimi，K3 真正新增了什么 ---
    sec3 = next(v for k, v in sec_map.items() if k.startswith("三、"))
    intro_m = re.search(r"先扣除.*", sec3)
    out["whatsNew"] = {
        "notNewIntro": clean_md(intro_m.group(0)) if intro_m else "",
        "notNew": [],
        "reallyNew": [],
    }
    parts3 = re.split(r"^K3 真正新增的：\s*$", sec3, flags=re.M)
    out["whatsNew"]["notNew"] = [parse_item(ln) for ln in bullet_lines(parts3[0])]
    if len(parts3) > 1:
        out["whatsNew"]["reallyNew"] = [parse_item(ln) for ln in numbered_lines(parts3[1])]

    # --- 四、用不上 GPT-5.6 Sol 和 Claude Fable 5，需要焦虑吗 ---
    sec4 = next(v for k, v in sec_map.items() if k.startswith("四、"))
    ans_m = re.search(r"^\*\*短答：(.+?)\*\*", sec4, re.M)
    parts4 = re.split(r"^\*\*分层建议\*\*(.*)$", sec4, flags=re.M)
    points = [parse_item(ln) for ln in numbered_lines(parts4[0])]
    advice = []
    if len(parts4) >= 3:
        advice = [parse_item(ln) for ln in bullet_lines(parts4[2])]
    out["anxiety"] = {
        "question": "用不上 GPT-5.6 Sol 和 Claude Fable 5，是否需要焦虑？",
        "shortAnswer": ("短答：" + ans_m.group(1)) if ans_m else "",
        "points": points,
        "adviceIntro": "分层建议" + (parts4[1].strip() if len(parts4) >= 2 else ""),
        "advice": advice,
    }

    # --- 五、使用本结论时的注意事项 ---
    sec5 = next(v for k, v in sec_map.items() if k.startswith("五、"))
    out["notes"] = [parse_item(ln) for ln in bullet_lines(sec5)]

    return out


# ----------------------------------------------------------------------------- page-level curated blocks
# 以下两块内容提炼自 conclusions_final.md（首屏三句判断对应三栏结论与六维判断；
# K3 节点「非首创」清单对应第三节 notNew 条目），在此显式列出以便审计。

HERO_JUDGMENTS = [
    "K3 在开放权重口径下进入综合智能第一梯队（AA 智能指数第 4）；编程、Agent 自动化与知识工作任务有官方与独立来源双向证据支撑。",
    "视觉、深度研究、推理三个维度证据中等：MMMU-Pro 等个别指标官方与独立互证一致，但多数对比项落后 GPT-5.6 Sol 或 Claude Fable 5，HLE 是官方自认的最大短板。",
    "长上下文实际检索质量、幻觉率是否退化、低思考档表现等关键问题暂无足够证据；研究截止 2026-07-17（K3 发布第 1 天），多数分数为厂商自测。",
]

# 案例与反例四组卡片。evidenceIds 均指向 evidence 数组中的真实条目；
# artifact 标注依据各条目 limitations 字段（是否有公开轨迹/成品链接）。
CASE_GROUPS = [
    {
        "id": "official-cases",
        "title": "官方长程任务案例",
        "note": "以下均为官方自述演示（A 级来源，但属厂商自测案例），媒体报道时已标注「company-staged demo」属性；"
                "除 ASIC 行研网站外均无公开轨迹或可检查 artifact。",
        "items": [
            {"title": "48 小时芯片设计", "artifact": "无可检查 artifact",
             "summary": "官方称 K3 单次 48 小时自主运行，用开源 EDA 工具在 Nangate 45nm 库上完成 4mm² 推理芯片的设计、优化与验证（100MHz 时序收敛）；一线媒体报道时明确注明「公司摆拍的演示，非独立结果」。",
             "evidenceIds": ["OFF-08", "AGT-12", "MED-09"]},
            {"title": "24 小时 GPU 内核优化", "artifact": "无可检查 artifact",
             "summary": "官方擂台实测：4 个内核任务、独立沙箱、最长 24 小时；AttnRes kernel 前向+反向从 283.6ms 优化到 114.4ms，K3 与 Fable 5（带 fallback）相当，超过 Opus 4.8 / Sol / GPT-5.5；抓取文本中无轨迹/代码链接。",
             "evidenceIds": ["OFF-06", "CODE-10", "AGT-13"]},
            {"title": "MiniTriton 编译器", "artifact": "无可检查 artifact",
             "summary": "官方称 K3 从零构建了 MiniTriton——一个类 Triton 的紧凑 GPU 编译器（自有 tile 级 IR 与 lowering 管线）；属官方发布叙述，无独立复现。",
             "evidenceIds": ["OFF-07", "CODE-10"]},
            {"title": "天体物理复现（约 2 小时）", "artifact": "无可检查 artifact",
             "summary": "官方称 K3 约 2 小时完成通常需经验研究员 1–2 周的计算天体物理复现工作（I–Love–Q 普适关系）；抓取文本无 artifact 链接，完整度为叙述+数字。",
             "evidenceIds": ["OFF-09", "AGT-13"]},
            {"title": "ASIC 行业研究网站", "artifact": "部分可检查（成品有公开链接，已验证存在）",
             "summary": "Kimi Work 中 K3 生成「推理芯片四十二年」交互式行研网站：120+ 轮递归自我改进、2800+ 次网页搜索/抓取、1100+ 次终端数据拉取、处理 87 份季报与 99 份原始 PDF 合计 1.1 万+ 页；属官方精选最佳案例。",
             "evidenceIds": ["OFF-10", "RES-15"]},
        ],
    },
    {
        "id": "independent-cases",
        "title": "独立复现与第三方上手案例",
        "note": "第三方在发布首日完成的上手/复现记录（C 级为主），过程披露程度不一，但均非官方摆拍。",
        "items": [
            {"title": "媒体编辑四负载实测", "artifact": "过程部分披露",
             "summary": "媒体编辑经 App / Playground / API 实测四个固定工作负载：价格史研究 12 个数据点对 11 个；异步竞态 bug 一次定位根因；65 万 token 仓库检索仅漏 1 条 50 万之后的引用；6 分钟视频 16 个功能抓到 14 个。总评 web agent 9/10、coding 8/10、video 7.5/10。",
             "evidenceIds": ["MED-06"]},
            {"title": "Mollick 固定 shader 探针", "artifact": "提示词固定、结果可在线查看",
             "summary": "沃顿教授 Ethan Mollick 用固定探针要求生成「暴风雨海面上的新哥特式塔楼之城」twigl.app shader，K3 忠实呈现复杂视觉要求；评价为非常好的开放权重模型，但可能未达 Fable / Sol Max 级别。",
             "evidenceIds": ["MED-07"]},
            {"title": "独立博客 hands-on（Kimi Code + K3 Max）", "artifact": "过程记录公开",
             "summary": "确认产品形态（K3 Max / K3 Swarm Max、按会员等级分层 256K/1M 上下文），同时记录速度偏慢、思考冗长等体验短板。",
             "evidenceIds": ["VIS-14", "CODE-15", "AGT-18"]},
            {"title": "65 万 token 真实仓库实测", "artifact": "任务描述公开",
             "summary": "第三方装入约 650,000 tokens 真实仓库代码与文档，要求带文件级引用的依赖升级方案：前/中/后段检索准确，仅 500K 之后漏 1 条引用；评价优于同期对比模型。",
             "evidenceIds": ["CTX-13"]},
        ],
    },
    {
        "id": "user-reproducible",
        "title": "普通用户可复现的任务",
        "note": "以下任务提示词或流程公开（或有公开成品链接），普通用户可自行复现验证；复现时请记录模型档位与 harness。",
        "items": [
            {"title": "twigl.app shader 生成", "artifact": "提示词公开",
             "summary": "Mollick 的固定 shader 探针（暴风雨海面 / 新哥特式塔楼之城）可直接在 twigl.app 复跑，与原文结果对照。",
             "evidenceIds": ["MED-07"]},
            {"title": "Three.js 金字塔建造动画", "artifact": "起始提示词全文公开 + 结果在线可交互",
             "summary": "Terry Lurie 用 Gemini 生成的固定起始提示词（全文公开）让 K3 与 Fable 各构建 7 阶段 Three.js 埃及金字塔物理解说动画，结果在线可交互查看——本批用户证据中过程最完整的一条（其缺陷见下组「失败与不稳定案例」）。",
             "evidenceIds": ["USR-19"]},
            {"title": "四个固定工作负载", "artifact": "任务设定公开",
             "summary": "价格史研究（附一手来源引用）、异步竞态 bug 定位、65 万 token 仓库依赖升级、视频功能点清单——四类任务设定明确，可按文复跑并对比 K2.7 Code 等旧模型。",
             "evidenceIds": ["MED-06"]},
            {"title": "公开演示成品（网页版 macOS 等）", "artifact": "成品链接公开",
             "summary": "发布前后社区热传的演示：网页版 macOS（还原 Sequoia 风格桌面）等有公开链接，可直接打开检验完成度；注意此类演示多为一次性生成，不代表稳定性。",
             "evidenceIds": ["USR-20"]},
        ],
    },
    {
        "id": "failure-cases",
        "title": "失败与不稳定案例",
        "note": "反例与限制证据（counter 立场）。收录原则：失败案例与成功案例同等收录，不隐藏反方口径。",
        "items": [
            {"title": "虎嗅 ASCII《小蜜蜂》翻车", "artifact": "任务可复现",
             "summary": "让 K3 用 BAT 批处理在 Windows 10 命令行写可玩、键盘可控、敌机可移动的 ASCII《小蜜蜂》：免费版 K3 生成了整齐画面但键盘无法控制角色，多轮修改仍失败——偏好榜第一与真实任务翻车并存。",
             "evidenceIds": ["MED-02"]},
            {"title": "Terry Lurie 3D 测试的 5 处缺陷", "artifact": "提示词公开、结果可交互",
             "summary": "同一公开测试中 K3 的失败点：①推理极慢（每次主要交互 10–15 分钟）；②重物被拖错方向；③既有金字塔结构「一团糟」；④最终拖曳进入空中、违反重力；⑤地面平面闪烁。优点（图形/纹理/滚木物理）与缺陷并存。",
             "evidenceIds": ["USR-19"]},
            {"title": "幻觉率上升信号", "artifact": "二手转引，口径待核",
             "summary": "据 AA 数据（经转述）：K3 幻觉率从 K2.6 的 39% 升至 51%；AA 同时将 K3 标记为速度较慢且输出冗长。该数字为二手转引、与 AA-Omniscience 口径关系未厘清，不能据此断言竞品更低。",
             "evidenceIds": ["USR-15", "MED-05"]},
            {"title": "官方自认「过度主动」等三项局限", "artifact": "官方博客原文",
             "summary": "官方在发布材料中自己列出：①thinking 历史敏感（harness 未完整回传思考历史会退化）；②模型过于主动；③会话中途切换模型会退化——直接影响 agent 场景与指令遵循稳定性。",
             "evidenceIds": ["OFF-17", "USR-12", "REA-08", "AGT-16", "CODE-14"]},
            {"title": "慢、冗长、超时的首日反馈", "artifact": "多来源汇总",
             "summary": "各论坛首日反馈反复出现「慢、推理过长、重复观点、超时、价格高」；10 词提示词即可消耗 1.3 万推理 token（单发 0.25 美元）——影响体验而非能力上限。",
             "evidenceIds": ["USR-16", "USR-01", "USR-04", "USR-06"]},
        ],
    },
]


# ----------------------------------------------------------------------------- main

def _strip_emphasis(obj):
    """递归移除展示文本中的 markdown 强调符号 **（证据原文保留在 evidence.json）。"""
    if isinstance(obj, str):
        return obj.replace("**", "")
    if isinstance(obj, list):
        return [_strip_emphasis(x) for x in obj]
    if isinstance(obj, dict):
        return {k: _strip_emphasis(v) for k, v in obj.items()}
    return obj


def main():
    data = _strip_emphasis(json.loads(EVIDENCE_JSON.read_text(encoding="utf-8")))
    md = CONCLUSIONS_MD.read_text(encoding="utf-8")
    conclusions = parse_conclusions(md)

    # ---- 断言：结构完整性（可审计） ----
    assert len(data["evidence"]) == 207, f"evidence 条数异常: {len(data['evidence'])}"
    assert len(data["benchmarks"]) == 52, f"benchmarks 条数异常: {len(data['benchmarks'])}"
    assert len(data["dimensions"]) == 6, f"dimensions 条数异常: {len(data['dimensions'])}"
    assert len(data["timeline"]) == 5, f"timeline 节点数异常: {len(data['timeline'])}"
    c = conclusions
    assert len(c["columns"]) == 3, f"三栏结论栏数异常: {len(c['columns'])}"
    col_n = [len(x["items"]) for x in c["columns"]]
    assert col_n == [10, 8, 9], f"三栏条目数异常: {col_n}"
    assert len(c["dimensionJudgments"]) == 6, f"六维判断条数异常: {len(c['dimensionJudgments'])}"
    assert len(c["whatsNew"]["notNew"]) == 5, f"notNew 条数异常: {len(c['whatsNew']['notNew'])}"
    assert len(c["whatsNew"]["reallyNew"]) == 5, f"reallyNew 条数异常: {len(c['whatsNew']['reallyNew'])}"
    assert len(c["anxiety"]["points"]) == 5, f"anxiety 要点数异常: {len(c['anxiety']['points'])}"
    assert len(c["anxiety"]["advice"]) == 2, f"分层建议条数异常: {len(c['anxiety']['advice'])}"
    assert len(c["notes"]) == 5, f"注意事项条数异常: {len(c['notes'])}"

    # 案例组引用的证据 ID 必须全部存在
    ev_ids = {e["id"] for e in data["evidence"]}
    missing = [i for g in CASE_GROUPS for it in g["items"] for i in it["evidenceIds"] if i not in ev_ids]
    assert not missing, f"案例组引用了不存在的证据 ID: {missing}"
    # 结论中引用的证据 ID 校验（仅警告，不阻断：结论引用的应全部在库中）
    all_c_ids = set()
    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == "ids":
                    all_c_ids.update(v)
                else:
                    walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(c)
    missing_c = sorted(i for i in all_c_ids if i not in ev_ids)
    if missing_c:
        print(f"[warn] 结论引用了库中不存在的证据 ID: {missing_c}", file=sys.stderr)

    # K3 时间线节点的「非首创」标注：取自 conclusions 第三节 notNew 条目的 lead
    timeline_extra = {"K3": {"notFirst": [it["lead"] for it in c["whatsNew"]["notNew"]]}}

    payload = {
        "meta": data["meta"],
        "dimensions": data["dimensions"],
        "timeline": data["timeline"],
        "timelineExtra": timeline_extra,
        "benchmarks": data["benchmarks"],
        "evidence": data["evidence"],
        "conclusions": c,
        "heroJudgments": HERO_JUDGMENTS,
        "caseGroups": CASE_GROUPS,
        "gradeLegend": [
            {"grade": "A", "name": "官方一手", "desc": "官方博客 / 文档 / 定价页 / GitHub / 署名论文；A 级 ≠ 可信结论，自测分数仍需独立复测"},
            {"grade": "B", "name": "独立评测", "desc": "有公开方法论的第三方评测机构与可复核榜单（AA、Vals、LMArena 等）"},
            {"grade": "C", "name": "媒体与用户案例", "desc": "署名编辑实测、一线媒体报道、可溯源的用户记录"},
            {"grade": "D", "name": "未验证", "desc": "论坛帖、聚合站快照、无法溯源的转述；不作为任何结论的唯一依据"},
        ],
    }

    stamp = datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d %H:%M:%S UTC+8")
    js = (
        "// data.js — 由 build_data.py 自动生成，请勿手工编辑。\n"
        f"// 数据源: evidence.json + conclusions_final.md ｜ 生成时间: {stamp}\n"
        "window.EVIDENCE_DATA = "
        + json.dumps(payload, ensure_ascii=False, indent=1)
        + ";\n"
    )
    OUT_JS.write_text(js, encoding="utf-8")

    print(f"OK  data.js 已生成（{OUT_JS.stat().st_size/1024:.0f} KB）")
    print(f"    evidence={len(data['evidence'])} benchmarks={len(data['benchmarks'])} "
          f"dimensions={len(data['dimensions'])} timeline={len(data['timeline'])}")
    print(f"    conclusions: columns={col_n} dims={len(c['dimensionJudgments'])} "
          f"notNew={len(c['whatsNew']['notNew'])} reallyNew={len(c['whatsNew']['reallyNew'])} "
          f"anxiety={len(c['anxiety']['points'])}+{len(c['anxiety']['advice'])} notes={len(c['notes'])}")
    print(f"    caseGroups={len(CASE_GROUPS)} 组 / {sum(len(g['items']) for g in CASE_GROUPS)} 条")


if __name__ == "__main__":
    main()
