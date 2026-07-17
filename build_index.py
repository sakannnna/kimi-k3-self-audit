# build_index.py — 由 story_data.js + evidence.json 生成 index.html 的数据驱动片段并注入模板。
# 不修改任何事实与判断；所有文本直接取自数据源（claims 截取自 evidence.json）。
import json, re, html, math, pathlib

ROOT = pathlib.Path(__file__).parent
sd_raw = (ROOT / "story_data.js").read_text(encoding="utf-8")
m = re.search(r"window\.STORY_DATA\s*=\s*(\{.*\})\s*;?\s*$", sd_raw, re.S)
SD = json.loads(m.group(1))
EV = {e["id"]: e for e in json.loads((ROOT / "evidence.json").read_text(encoding="utf-8"))["evidence"]}

def esc(s): return html.escape(str(s).replace("**", ""), quote=True)

def trunc(s, n=112):
    s = re.sub(r"\s+", " ", str(s)).strip()
    if len(s) <= n: return s
    cut = s[:n]
    for p in "。；;，,":
        i = cut.rfind(p)
        if i >= n * 0.5: return cut[:i + 1]
    return cut.rstrip("，,。；; ") + "…"

def col_of(ev):
    """按 methodology.md §9 归类规则推断证据所属矩阵列。"""
    if ev.get("stance") == "counter": return "失败反例"
    bm = (ev.get("benchmark") or "")
    g = ev.get("grade")
    if g == "A":
        if bm and "不适用" not in bm and "未公布" not in bm: return "官方Benchmark"
        return "官方规格"
    if g == "B": return "独立评测"
    if g == "C": return "独立复现" if ev.get("is_reproduction") else "用户案例"
    return "用户案例"

def eid(id_):
    return f'<a class="eid" href="evidence.html#{id_}" aria-label="查看证据 {id_}">[{id_}]</a>'

# ---------- 第二幕：五代面板 ----------
TAG_CLS = {"trulyNew": ("t-new", "新增"), "inherited": ("t-inh", "继承"),
           "strengthened": ("t-str", "强化")}
def act2_panels():
    out = []
    for i, g in enumerate(SD["evolution"]):
        x = ' data-x' if i > 0 else ''
        parts = [f'<article class="genpanel" data-gen="{i}"{x} aria-label="{esc(g["version"])} 能力清单">']
        parts.append(f'<h3>{esc(g["version"])} <span class="gdate">{esc(g["date"])}</span></h3>')
        for key, (cls, lab) in TAG_CLS.items():
            for it in g.get(key) or []:
                parts.append(f'<p class="tag {cls}"><span class="tlab">{lab}</span><span>{esc(it["text"])}</span></p>')
        for it in g.get("mistakenAsK3First") or []:
            parts.append(f'<p class="tag t-nf"><span class="tlab">非 K3 首创</span><span>{esc(it["text"])} '
                         f'<i>实际始于 {esc(it["actualOrigin"])}</i></span></p>')
        parts.append('</article>')
        out.append("\n".join(parts))
    return "\n".join(out)

# ---------- 第二幕：闭环 SVG ----------
def ring_svg():
    names = ["理解", "计划", "调用工具", "执行", "查看结果", "修改", "交付"]
    cx, cy, r = 400.0, 180.0, 105.0
    ang = [-90 + i * 360 / 7 for i in range(7)]
    def pt(a, rr=r):
        t = math.radians(a)
        return cx + rr * math.cos(t), cy + rr * math.sin(t)
    lab_pos = [(0, -28, "middle"), (18, -8, "start"), (20, 4, "start"), (6, 28, "middle"),
               (-6, 28, "middle"), (-20, 4, "end"), (-18, -8, "end")]
    s = ['<svg class="ring" viewBox="0 0 640 360" role="img" '
         'aria-label="五代能力汇流成环形闭环：理解、计划、调用工具、执行、查看结果、修改、交付，交付再回流到理解">',
         '<defs><marker id="arr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6.5" markerHeight="6.5" '
         'orient="auto-start-reverse"><path d="M0 0.5 L8 4 L0 7.5" fill="none" style="stroke:var(--moon)" stroke-width="1.2"/></marker></defs>']
    gens = ["K2", "K2.5", "K2.6", "K2.7C", "K3"]
    for i, gn in enumerate(gens):
        y = 52 + i * 64
        cls = "rl rl-k3" if i == 4 else "rl"
        s.append(f'<text class="rlab" x="8" y="{y + 3}" style="--d:{0.05 * i:.2f}s">{gn}</text>')
        s.append(f'<path class="{cls}" style="--d:{0.08 * i:.2f}s" pathLength="100" '
                 f'd="M 46 {y} C 150 {y}, 235 178, 289 181"/>')
    for i in range(7):
        a0, a1 = ang[i] + 9, ang[(i + 1) % 7] - 9 + (360 if i == 6 else 0)
        x0, y0 = pt(a0); x1, y1 = pt(a1)
        s.append(f'<path class="ra" style="--d:{0.42 + 0.09 * i:.2f}s" pathLength="100" '
                 f'd="M {x0:.1f} {y0:.1f} A {r} {r} 0 0 1 {x1:.1f} {y1:.1f}" marker-end="url(#arr)"/>')
    for i, nm in enumerate(names):
        x, y = pt(ang[i])
        dx, dy, anc = lab_pos[i]
        s.append(f'<circle class="rn" style="--d:{0.5 + 0.09 * i:.2f}s" cx="{x:.1f}" cy="{y:.1f}" r="5"/>')
        s.append(f'<text class="rt" style="--d:{0.55 + 0.09 * i:.2f}s" x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anc}">{nm}</text>')
    s.append('</svg>')
    return "".join(s)

# ---------- 第三幕：矩阵 ----------
COV_OP = {0: .2, 1: .4, 2: .65, 3: 1.0}
COV_TX = {0: "覆盖不足", 1: "覆盖薄弱", 2: "覆盖中等", 3: "覆盖充分"}
JUDGE = {
 "长程编程": "官方 8 项编程 benchmark 显示 K3 居第一梯队，独立侧整体低于自报值且 SWE-Marathon 冲突未仲裁——「第一梯队」可信，「官方大表里的具体分差」不可全信。",
 "Agent工具调用": "AutomationBench-AA 独立第一、GDPval-AA 开放权重口径第一相互印证办事能力；但 thinking 历史敏感、过度主动、速度慢三项短板同样确凿。",
 "视觉理解": "MMMU-Pro 官方与独立互证一致是亮点，其余多数指标落后 Fable 5 / Sol，视频理解无 benchmark。",
 "深度研究与知识工作": "BrowseComp 第一有压缩口径水分，Briefcase 第 2 较扎实，深度研究能力介于两者之间。",
 "长上下文": "规格与定价三方互证，但检索质量零实测，所有效率数字来自 48B 研究模型外推。",
 "推理与指令遵循": "GPQA 互证一致、HLE 官方自认落后、幻觉率疑恶化——强在知识工作，弱在前沿推理与事实可靠性。",
}
def cell_svg(c, col):
    n, extra = min(7, c["clusterCount"]), max(0, c["clusterCount"] - 7)
    p = []
    for k in range(n):
        x = 8 + (k % 4) * 10
        y = 18 if k < 4 else 28
        p.append(f'<circle cx="{x}" cy="{y}" r="3"/>')
    if extra: p.append(f'<text x="30" y="41" class="plus">+{extra}</text>')
    if c["hasConflict"]:
        p.append('<path d="M44 0 L44 19 L25 0 Z" fill="url(#mxh)"/>')
    if col == "失败反例" and c["itemCount"] > 0:
        p.append('<line class="gap" x1="7" y1="41" x2="37" y2="41"/>')
    return f'<svg viewBox="0 0 44 44" aria-hidden="true">{"".join(p)}</svg>'

def matrix_rows():
    cols, out = SD["matrix"]["columns"], []
    for ri, row in enumerate(SD["matrix"]["rows"]):
        out.append(f'<div class="mx-row"><div class="mx-dim">{esc(row["dimensionName"])}</div><div class="mx-cells">')
        for ci, col in enumerate(cols):
            c = row["cells"][col]
            gap = (col == "失败反例" and c["itemCount"] > 0)
            aria = (f'{row["dimensionName"]}，{col}：{c["clusterCount"]} 个独立证据簇，{COV_TX[c["coverage"]]}'
                    f'{"，存在口径冲突" if c["hasConflict"] else ""}{"，含重要反例" if gap else ""}。按回车查看详情')
            out.append(f'<button class="cell" style="opacity:{COV_OP[c["coverage"]]}" data-c="{ri * 6 + ci}" '
                       f'aria-label="{esc(aria)}">{cell_svg(c, col)}</button>')
        out.append('</div></div>')
    return "\n".join(out)

def support_lis(ids):
    if not ids: return '<li class="none">此类证据暂缺。</li>'
    lis = []
    for id_ in ids[:2]:
        e = EV.get(id_)
        claim = trunc(e["claim"]) if e else "（原文见证据库）"
        lis.append(f'<li>{esc(claim)}{eid(id_)}</li>')
    return "".join(lis)

def counter_html(cid, col):
    e = EV.get(cid)
    claim = trunc(e["claim"]) if e else "（原文见证据库）"
    fb = ""
    if e and col_of(e) != col:
        fb = '<span class="dr-fb">该列暂无反例条目，此处回退为维度级最强反例，仅作风险提示。</span>'
    return f'{esc(claim)}{eid(cid)}{fb}'

def drawer_templates():
    cols, out = SD["matrix"]["columns"], []
    for ri, row in enumerate(SD["matrix"]["rows"]):
        for ci, col in enumerate(cols):
            c = row["cells"][col]
            idx = ri * 6 + ci
            out.append(f'''<template id="dt-{idx}">
<h3 class="dr-title">{esc(row["dimensionName"])} × {esc(col)}</h3>
<p class="dr-judge">{esc(JUDGE[row["dimension"]])}</p>
<h4>两条最强支持</h4>
<ul class="dr-sup">{support_lis(c["topSupport"])}</ul>
<h4>一条主要反例</h4>
<p class="dr-counter">{counter_html(c["topCounter"], col)}</p>
<h4>它不能证明什么</h4>
<p class="dr-cant">{esc(c["cannotProve"])}</p>
<a class="dr-full" href="evidence.html">查看完整证据 →</a>
</template>''')
    return "\n".join(out)

def matrix_details():
    cols, out = SD["matrix"]["columns"], []
    for row in SD["matrix"]["rows"]:
        out.append(f'<details class="mx-fb-row"><summary>{esc(row["dimensionName"])}：六列证据明细</summary>'
                   f'<p class="dj">{esc(JUDGE[row["dimension"]])}</p>')
        for col in cols:
            c = row["cells"][col]
            sup = "；".join(f'{esc(trunc(EV[i]["claim"], 90))} [{i}]' for i in c["topSupport"][:2] if i in EV) or "此类证据暂缺"
            cnt = ""
            if c["topCounter"] in EV:
                cnt = esc(trunc(EV[c["topCounter"]]["claim"], 90)) + f' [{c["topCounter"]}]'
            out.append(f'<div class="mdf"><b>{esc(col)}（{c["clusterCount"]} 簇 / {COV_TX[c["coverage"]]}）</b>'
                       f'<p>支持：{sup}</p><p>反例：{cnt}</p><p>不能证明：{esc(c["cannotProve"])}</p></div>')
        out.append('</details>')
    return "\n".join(out)

# ---------- 第四幕：六张定程点图 ----------
TAB_NAMES = ["Terminal-Bench 2.1", "AutomationBench", "BrowseComp", "GDPval-AA", "MMMU-Pro", "HLE-Full"]
ALT_SHORT = {"terminal-bench-2.1": ["K3·AA 独立", "K3·Vals"], "automationbench": ["K3·AA 独立"],
             "browsecomp": ["K3·无压缩"], "gdpval-aa": [], "mmmu-pro": ["K3·AA 复测"], "hle-full": ["K3·带工具"]}

def chart_svg(b):
    elo = b["unit"] == "Elo"
    lo, hi = (1000, 1800) if elo else (0, 100)
    x0, x1, ty = 46.0, 598.0, 104.0
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    pts = []  # (label, value, cls)
    if b.get("k26") is not None: pts.append(("K2.6", b["k26"], "p-k26"))
    if b.get("k27code") is not None: pts.append(("K2.7C", b["k27code"], "p-k26"))
    shorts = ALT_SHORT.get(b["id"], [])
    for i, a in enumerate(b.get("k3Alt") or []):
        pts.append((shorts[i] if i < len(shorts) else "K3·其他口径", a["value"], "p-alt"))
    pts.append(("Sol", b["gpt56sol"], "p-rv"))
    pts.append(("Fable 5", b["fable5"], "p-rv"))
    pts = [p for p in pts if p[1] is not None]
    # 接近簇：按值排序，相邻差 <2 并入同簇（簇内跨幅 <2.5）
    vals = sorted(p[1] for p in pts)
    clusters, cur = [], []
    for v in vals:
        if cur and v - cur[-1] < 2 and v - cur[0] < 2.5: cur.append(v)
        else:
            if len(cur) >= 2: clusters.append((cur[0], cur[-1]))
            cur = [v]
    if len(cur) >= 2: clusters.append((cur[0], cur[-1]))
    # 标签布局：K3 主值置于轨上方 A1（y=30）；其余按 x 排序交替放入轨下 B1/B2 两行，行内推挤防碰撞
    def spread(xs, lo=34.0, hi=606.0, gap=88.0):
        xs = sorted(xs)
        for i in range(1, len(xs)):
            if xs[i] - xs[i - 1] < gap: xs[i] = xs[i - 1] + gap
        if xs[-1] > hi: xs = [x - (xs[-1] - hi) for x in xs]
        if xs[0] < lo: xs = [x + (lo - xs[0]) for x in xs]
        return xs
    order = sorted(pts, key=lambda p: X(p[1]))
    rows = {0: [], 1: []}  # 0=B1(y=148) 1=B2(y=172)
    for i, p in enumerate(order):
        rows[i % 2].append(p)
    placed = [("K3", b["k3"], "p-k3", X(b["k3"]), min(max(X(b["k3"]), 34.0), 606.0), 30, True)]
    for r, y in ((0, 148), (1, 172)):
        xs = spread([X(p[1]) for p in rows[r]])
        for p, lx in zip(sorted(rows[r], key=lambda p: X(p[1])), xs):
            placed.append((p[0], p[1], p[2], X(p[1]), lx, y, False))
    s = [f'<svg class="bplot" viewBox="0 0 640 188" role="img" aria-label="{esc(b["name"])} 固定量程点图，量程 {lo} 到 {hi}">']
    mid = (lo + hi) / 2
    for tv in (lo, mid, hi):
        tx = X(tv)
        s.append(f'<text class="tick" x="{tx:.0f}" y="12" text-anchor="middle">{tv:g}</text>')
        s.append(f'<line class="tickl" x1="{tx:.0f}" y1="17" x2="{tx:.0f}" y2="20"/>')
    s.append(f'<line class="trk" x1="{x0}" y1="{ty}" x2="{x1}" y2="{ty}"/>')
    for ci_, (c0, c1) in enumerate(clusters):
        mx = (X(c0) + X(c1)) / 2
        cy_ = 64 if ci_ % 2 == 0 else 86
        s.append(f'<g class="closecap"><rect x="{mx - 24:.1f}" y="{cy_}" width="48" height="17" rx="8.5"/>'
                 f'<text x="{mx:.1f}" y="{cy_ + 12}" text-anchor="middle">接近</text></g>')
    if elo:  # GDPval：K3 置信区间 ±31（哑铃+CI 示范）
        s.append(f'<line class="ci" x1="{X(b["k3"] - 31):.1f}" y1="{ty}" x2="{X(b["k3"] + 31):.1f}" y2="{ty}"/>'
                 f'<line class="ci" x1="{X(b["k3"] - 31):.1f}" y1="{ty - 5}" x2="{X(b["k3"] - 31):.1f}" y2="{ty + 5}"/>'
                 f'<line class="ci" x1="{X(b["k3"] + 31):.1f}" y1="{ty - 5}" x2="{X(b["k3"] + 31):.1f}" y2="{ty + 5}"/>')
    for lab, v, cls, x, lx, ly, above in placed:
        cy1 = ty - 9 if above else ty + 9
        ly1 = ly + 5 if above else ly - 7
        s.append(f'<line class="ll" x1="{x:.1f}" y1="{cy1}" x2="{lx:.1f}" y2="{ly1}"/>')
        s.append(f'<text class="plab {"plab-k3" if cls == "p-k3" else ""}" x="{lx:.1f}" y="{ly}" text-anchor="middle">{esc(lab)} {v:g}</text>')
        s.append(f'<circle class="{cls}" cx="{x:.1f}" cy="{ty}" r="{"6.5" if cls == "p-k3" else "5"}"/>')
    s.append('</svg>')
    return "".join(s)

def bench_tabs():
    return "\n".join(f'<button class="btab{" on" if i == 0 else ""}" role="tab" aria-selected="{"true" if i == 0 else "false"}" '
                     f'data-b="{i}">{esc(n)}</button>' for i, n in enumerate(TAB_NAMES))

def bench_panels():
    out = []
    for i, b in enumerate(SD["benchmarks6"]):
        x = ' data-x' if i > 0 else ''
        chip = '<span class="chip ch-ind">独立评测</span>' if not b["officialSelfTest"] else '<span class="chip ch-off">官方自测</span>'
        alts = "".join(f'<li>K3 其他口径：{esc(a["label"])} = {a["value"]:g}</li>' for a in b.get("k3Alt") or [])
        cmp_line = (f'<p class="bc-cmp bad">不可直接比较：{esc(b["comparableReason"])}</p>' if not b["comparable"]
                    else f'<p class="bc-cmp ok">同口径可比：{esc(b["comparableNote"])}</p>')
        g = b["k3Gap"]
        close = '；差值 &lt;2 个百分点，标「接近」' if g["close"] else ''
        out.append(f'''<article class="bchart{" on" if i == 0 else ""}" data-cmp="{1 if b["comparable"] else 0}"{x} role="tabpanel" aria-label="{esc(b["name"])}">
<div class="bc-head"><h3>{esc(b["name"])}</h3>{chip}<span class="chip">单位：{esc(b["unit"])}</span><span class="chip">思考档：{esc(b["thinking"])}</span></div>
<div class="bc-viz">{chart_svg(b)}<p class="cmp-notice" data-x>这些结果因 Harness、思考档位或上下文管理不同而不适合直接比较。</p></div>
<p class="bc-null">未绘制：{esc(b["k26Note"])}</p>
<ul class="bc-meta">
<li>K3 主值：{esc(b["k3Label"])}</li>{alts}
<li>GPT-5.6 Sol：{esc(b["gpt56solLabel"])}</li>
<li>Claude Fable 5：{esc(b["fable5Label"])}</li>
<li>来源：{esc(b["source"])}</li>
<li>Harness：{esc(b["harness"])}</li>
</ul>
{cmp_line}
<p class="bc-gap"><span class="gapchip g-{g["direction"]}">{g["direction"]} {g["value"]:g} {esc(b["unit"])}</span>{esc(g["note"])}{close}</p>
</article>''')
    return "\n".join(out)

# ---------- 第五幕：场景卡 ----------
def scene_cards():
    out = []
    for i, sc in enumerate(SD["autonomySpectrum"]):
        x = ' data-x' if i > 0 else ''
        badges = " ".join(eid(e) for e in sc["evidenceIds"])
        out.append(f'''<article class="scenecard{" on" if i == 0 else ""}" data-scene="{i}"{x} aria-live="polite">
<h3>{esc(sc["scene"])}</h3>
<dl>
<div><dt>能力收益</dt><dd>{esc(sc["benefit"])}</dd></div>
<div class="d-risk"><dt>主要风险</dt><dd>{esc(sc["risk"])}</dd></div>
<div><dt>提示词约束建议</dt><dd>{esc(sc["promptAdvice"])}</dd></div>
<div><dt>对应证据</dt><dd class="eids">{badges}</dd></div>
</dl>
</article>''')
    return "\n".join(out)

# ---------- 第六幕：分支 ----------
SUP = {"daily": "发布当日即有五个渠道可用；成本约为最强闭源模型的三分之一。",
       "complex": "编程、办公知识工作、长文档等走量任务，K3 在独立评测中已处同一梯队。",
       "extreme": "HLE 无工具口径落后 Claude Fable 5 近 10 分，为官方自认的最大短板。"}
def branch_btns():
    return "\n".join(f'<button class="branch{" on" if i == 0 else ""}" aria-pressed="{"true" if i == 0 else "false"}" '
                     f'data-br="{i}">{esc(b["label"])}</button>'
                     for i, b in enumerate(SD["conclusionBranches"]["branches"]))
def branch_details():
    out = []
    for i, b in enumerate(SD["conclusionBranches"]["branches"]):
        x = ' data-x' if i > 0 else ''
        out.append(f'<div class="bdetail{" on" if i == 0 else ""}" data-br="{i}"{x}>'
                   f'<p class="btext">{esc(b["text"])}</p><p class="bsup">{esc(SUP[b["branch"]])}</p></div>')
    return "\n".join(out)

# ---------- 注入模板 ----------
tpl = (ROOT / "index_template.html").read_text(encoding="utf-8")
frag = {"ACT2_PANELS": act2_panels(), "RING_SVG": ring_svg(), "MATRIX_ROWS": matrix_rows(),
        "DRAWER_TEMPLATES": drawer_templates(), "MATRIX_DETAILS": matrix_details(),
        "BENCH_TABS": bench_tabs(), "BENCH_PANELS": bench_panels(),
        "SCENE_CARDS": scene_cards(), "BRANCH_BTNS": branch_btns(), "BRANCH_DETAILS": branch_details()}
for k, v in frag.items():
    mark = f"<!--@{k}@-->"
    assert mark in tpl, f"模板缺少占位符 {mark}"
    tpl = tpl.replace(mark, v)
(ROOT / "index.html").write_text(tpl, encoding="utf-8")
print(f"index.html written: {len(tpl.encode('utf-8'))} bytes")
