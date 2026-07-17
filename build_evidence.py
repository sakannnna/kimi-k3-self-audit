# -*- coding: utf-8 -*-
"""Kimi K3 能力证据地图 — 证据整合构建脚本
解析 research_notes/*.md 中的 207 条证据条目，生成 evidence.json 与 sources.csv。
所有数字从笔记转录；立场（stance）由分析师按项目规则逐条判定（见 stance 映射表）。
"""
import json, re, csv, io, os, sys
from collections import OrderedDict

BASE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.join(BASE, "research_notes")
FILES = ["01_official.md","02_api.md","03_evolution.md","04_coding.md","05_agent.md",
         "06_vision.md","07_research.md","08_context.md","09_reasoning.md",
         "10_independent.md","11_media.md","12_users.md"]

FIELD_MAP = [
    ("能力类别", "dimension"),
    ("具体主张", "claim"),
    ("证据等级", "_grade_raw"),
    ("来源名称", "sourceName"),
    ("发布机构或作者", "publisher"),
    ("原始页面地址", "url"),
    ("发布日期", "pubDate"),
    ("获取日期", "accessDate"),
    ("涉及模型版本", "models"),
    ("Benchmark 或真实任务名称", "benchmark"),
    ("K3 的结果", "k3result"),
    ("对比模型及结果", "rivals"),
    ("测试条件", "conditions"),
    ("是否官方自测", "_selftest_raw"),
    ("可疑评测条件差异", "suspiciousDiff"),
    ("能支持什么", "supports"),
    ("不能证明什么", "doesNotProve"),
    ("可信度", "_conf_raw"),
    ("限制说明", "limitations"),
]

def parse_file(path):
    text = io.open(path, encoding="utf-8").read()
    entries = []
    # split on "### XX-NN" headings
    parts = re.split(r"\n### ", text)
    for part in parts[1:]:
        lines = part.split("\n")
        eid = lines[0].strip()
        if not re.match(r"^[A-Z]{2,4}-\d{2}$", eid):
            continue
        e = OrderedDict()
        e["id"] = eid
        for ln in lines[1:]:
            m = re.match(r"^-\s*([^:：]{1,40})[:：]\s*(.*)$", ln)
            if not m:
                continue
            fname, val = m.group(1).strip(), m.group(2).strip()
            for key, out in FIELD_MAP:
                if fname.startswith(key):
                    e[out] = val
                    break
        entries.append(e)
    return entries

# ---------------- stance 判定（分析师逐条规则） ----------------
COUNTER = set("""OFF-04 OFF-16 OFF-17 OFF-18
API-10 API-11 API-13 API-14 API-17 API-18
EVO-08 EVO-11
CODE-02 CODE-04 CODE-05 CODE-06 CODE-07 CODE-08 CODE-12 CODE-13 CODE-14 CODE-16
AGT-02 AGT-03 AGT-06 AGT-09 AGT-10 AGT-11 AGT-16 AGT-17
VIS-04 VIS-07 VIS-10 VIS-13 VIS-14 VIS-15
RES-07 RES-08 RES-09 RES-10 RES-13 RES-14 RES-19
CTX-07 CTX-08 CTX-10 CTX-15
REA-02 REA-03 REA-05 REA-06 REA-08 REA-12 REA-13 REA-15
IND-02 IND-06 IND-07 IND-09 IND-11 IND-12 IND-14 IND-15
MED-01 MED-02 MED-03 MED-04 MED-05 MED-08 MED-09 MED-12 MED-15 MED-16 MED-17
USR-01 USR-04 USR-06 USR-07 USR-08 USR-09 USR-10 USR-12 USR-13 USR-14 USR-15 USR-16 USR-17""".split())

NEUTRAL = set("""OFF-01 OFF-12 OFF-14 OFF-15 OFF-19 OFF-20
API-01 API-02 API-03 API-04 API-05 API-06 API-07 API-08 API-09 API-12 API-15 API-16
EVO-01 EVO-02 EVO-03 EVO-04 EVO-05 EVO-06 EVO-07 EVO-09 EVO-10 EVO-12 EVO-13
CODE-03 CODE-09
AGT-14 AGT-20
VIS-03 VIS-09
RES-12 RES-16 RES-17 RES-18
CTX-01 CTX-02 CTX-03 CTX-09 CTX-14 CTX-17
REA-07 REA-14 REA-16
MED-11 MED-13 MED-14
USR-02 USR-11 USR-18""".split())

def norm_grade(raw):
    m = re.search(r"[ABCD]", raw or "")
    return m.group(0) if m else "D"

def norm_conf(raw):
    r = (raw or "").strip()
    if r.startswith("中-高") or r.startswith("中高"): return "中"
    if r.startswith("中-低") or r.startswith("中低"): return "低"
    for c in ("高","中","低"):
        if r.startswith(c): return c
    return "中"

def norm_selftest(raw):
    r = (raw or "").strip()
    if r.startswith("是"): return True
    if r.startswith("否"): return False
    return None  # 混合/部分是/不适用

def base_dim(d):
    return re.split(r"（|\(", d or "")[0].strip()

# ---------------- 解析全部文件 ----------------
evidence = []
for f in FILES:
    entries = parse_file(os.path.join(NOTES, f))
    evidence.extend(entries)

for e in evidence:
    e["dimension"] = base_dim(e.get("dimension",""))
    e["grade"] = norm_grade(e.pop("_grade_raw", ""))
    e["confidence"] = norm_conf(e.pop("_conf_raw", ""))
    e["officialSelfTest"] = norm_selftest(e.pop("_selftest_raw", ""))
    eid = e["id"]
    if eid in COUNTER: e["stance"] = "counter"
    elif eid in NEUTRAL: e["stance"] = "neutral"
    else: e["stance"] = "support"
    e["accessDate"] = "2026-07-17"
    # 按目标 schema 排序字段
    ordered = OrderedDict()
    for k in ["id","dimension","claim","grade","sourceName","publisher","url","pubDate",
              "accessDate","models","benchmark","k3result","rivals","conditions",
              "officialSelfTest","suspiciousDiff","supports","doesNotProve",
              "confidence","limitations","stance"]:
        ordered[k] = e.get(k, "")
    evidence[evidence.index(e)] = ordered

print("total evidence:", len(evidence))
from collections import Counter
print("grades:", Counter(x["grade"] for x in evidence))
print("stance:", Counter(x["stance"] for x in evidence))
print("dims:", Counter(x["dimension"] for x in evidence))
ids = [x["id"] for x in evidence]
assert len(ids) == len(set(ids)), "dup ids"
missing_fields = [x["id"] for x in evidence if not x["claim"] or not x["grade"]]
print("entries missing claim/grade:", missing_fields)
json.dump(evidence, io.open(os.path.join(BASE,"evidence_parsed_draft.json"),"w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("draft written")
