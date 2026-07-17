# -*- coding: utf-8 -*-
"""Apply review_bias.md must-fix items to evidence.json, then verify counts."""
import json
from collections import Counter

PATH = "evidence.json"
with open(PATH, encoding="utf-8") as f:
    d = json.load(f)

changes = []

# --- P1-4: research dimension summary, add proprietary qualifier to "开源第 1"
for v in d["dimensions"]:
    if v["id"] == "research":
        old = "GDPval-AA v2 1668（总榜第 4、开源第 1）"
        new = "GDPval-AA v2 1668（总榜第 4、开放权重口径第 1——AA 当前将 K3 标注为 proprietary，权重承诺 2026-07-27 前发布；「top-ranked open-source」为 llm-stats 自家口径）"
        assert old in v["summary"], "research summary anchor not found"
        v["summary"] = v["summary"].replace(old, new)
        changes.append("P1-4 research summary")

# --- P2-10: vision judgment
for v in d["dimensions"]:
    if v["id"] == "vision":
        old = "文档解析（OmniDocBench）优势方向有官方与案例支持"
        new = "文档解析（OmniDocBench）优势方向仅官方自测支持（VIS-01，官方榜未收录 K3，无独立案例）"
        assert old in v["judgment"], "vision judgment anchor not found"
        v["judgment"] = v["judgment"].replace(old, new)
        changes.append("P2-10 vision judgment")

# --- P1-6: timeline K2.5 entry, annotate image/video input conflict (VIS-03)
for t in d["timeline"]:
    if t["version"] == "K2.5":
        old = "首个原生多模态（图像+视频输入、视觉编程）"
        new = "首个原生多模态（图像输入、视觉编程）"
        assert old in t["newCapabilities"][0], "K2.5 capability anchor not found"
        t["newCapabilities"][0] = t["newCapabilities"][0].replace(old, new)
        t["note"] += " 口径冲突记录：官方博客曾列 VideoMMMU 等视频指标，而 API 文档（VIS-03）称 kimi-k2.5 仅理解图片、视频输入自 K2.6/K2.7/K3 起——「图像+视频输入」写法与 VIS-03 矛盾，两口径并存待官方澄清，本时间线按 API 文档记为图像输入。"
        if "VIS-03" not in t["evidenceIds"]:
            t["evidenceIds"].append("VIS-03")
        changes.append("P1-6 timeline K2.5")

# --- P2-9: positionBasis on every benchmark + meta.schemaNote
for b in d["benchmarks"]:
    b["positionBasis"] = "official" if b.get("official") else "independent"
d["meta"]["schemaNote"] = (
    "网页渲染 k3position 时必须与同条 caveat 同屏显示，不得单独放大「领先」标签；"
    "positionBasis=official 表示该位置反映 Kimi 官方表内排名（厂商自测口径），"
    "positionBasis=independent 表示该位置来自独立榜单/评测机构页面。"
)
changes.append("P2-9 positionBasis + schemaNote")

# --- Optional 4: CTX-16, REA-04 stance -> neutral + stance note in limitations
for e in d["evidence"]:
    if e["id"] == "CTX-16":
        assert e["stance"] == "support"
        e["stance"] = "neutral"
        e["limitations"] += "；立场注释：本条为 D 级轶事，doesNotProve 自述「不能证明任何关于 1M 质量、成本优势的结论」，红队审查（2026-07-17）后 stance 由 support 改为 neutral，仅作背景信号。"
        changes.append("OPT4 CTX-16 stance")
    if e["id"] == "REA-04":
        assert e["stance"] == "support"
        e["stance"] = "neutral"
        e["limitations"] += "；立场注释：supports 实指「官方表述的出处」而非对能力主张的独立支持，红队审查（2026-07-17）后 stance 由 support 改为 neutral，防误读。"
        changes.append("OPT4 REA-04 stance")

# --- Optional 5: recompute meta.counts from actual evidence array
ev = d["evidence"]
grade = Counter(e["grade"][0].upper() for e in ev)  # 复合等级取首字母，与 methodology 一致
stance = Counter(e["stance"] for e in ev)
actual = {
    "totalEvidence": len(ev),
    "gradeA": grade.get("A", 0),
    "gradeB": grade.get("B", 0),
    "gradeC": grade.get("C", 0),
    "gradeD": grade.get("D", 0),
    "support": stance.get("support", 0),
    "counter": stance.get("counter", 0),
    "neutral": stance.get("neutral", 0),
}
print("actual counts from array:", actual)
meta_c = d["meta"]["counts"]
diff = {k: (meta_c.get(k), v) for k, v in actual.items() if meta_c.get(k) != v}
print("diff meta vs actual:", diff)
for k, v in actual.items():
    meta_c[k] = v
changes.append("OPT5 meta.counts reconciled (diff keys: %s)" % list(diff))

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=1)

# --- validation: JSON legal + counts self-consistent + positionBasis values
d2 = json.load(open(PATH, encoding="utf-8"))
ev2 = d2["evidence"]
g = Counter(e["grade"][0].upper() for e in ev2)
s = Counter(e["stance"] for e in ev2)
c = d2["meta"]["counts"]
ok = (
    c["totalEvidence"] == len(ev2)
    and c["gradeA"] == g["A"] and c["gradeB"] == g["B"]
    and c["gradeC"] == g["C"] and c["gradeD"] == g["D"]
    and c["support"] == s["support"] and c["counter"] == s["counter"]
    and c["neutral"] == s["neutral"]
    and all(b.get("positionBasis") in ("official", "independent") for b in d2["benchmarks"])
    and "schemaNote" in d2["meta"]
)
print("changes applied:", changes)
print("benchmarks:", len(d2["benchmarks"]),
      "| positionBasis official:", sum(1 for b in d2["benchmarks"] if b["positionBasis"] == "official"),
      "| independent:", sum(1 for b in d2["benchmarks"] if b["positionBasis"] == "independent"))
print("counts after fix:", c)
print("VALIDATION:", "PASS" if ok else "FAIL")
