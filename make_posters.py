# -*- coding: utf-8 -*-
"""K3 能力证据地图 · 五张 3:4 静态海报（PIL 重构图，非网页截图）"""
import json, os
from k3_style import *

OUT = os.path.dirname(os.path.abspath(__file__))

def load_matrix():
    raw = open(os.path.join(OUT, 'story_data.js'), encoding='utf-8').read()
    i = raw.index('"matrix"')
    j = raw.index('{', i)
    depth = 0
    for k in range(j, len(raw)):
        if raw[k] == '{':
            depth += 1
        elif raw[k] == '}':
            depth -= 1
            if depth == 0:
                return json.loads(raw[j:k + 1])
    raise RuntimeError('matrix not found')

# ---------------------------------------------------------------- 1 封面
def poster_cover():
    img, d = new_canvas()
    header(d, 'KIMI K3 能力证据地图 · 封面', '01 / 05')
    d.text((MX, 148), '我让 K3 给自己', font=font('serif', 80), fill=INK0, anchor='la')
    d.text((MX, 252), '做了一次尽调', font=font('serif', 80), fill=INK0, anchor='la')
    d.text((MX, 388), '它真正进步了什么，哪些只是官方说法？',
           font=font('sans', 34), fill=INK1, anchor='la')
    d.line([(MX, 460), (XR, 460)], fill=LINE, width=1)
    cx, cy, R = W // 2, 866, 286
    draw_loop(d, cx, cy, R, 17, label_size=30)
    d.text((cx, cy - 26), '能力执行闭环', font=font('serif', 40), fill=INK0, anchor='mm')
    d.text((cx, cy + 24), '七节点 · 首尾相接', font=font('sans', 24), fill=INK2, anchor='mm')
    d.line([(MX, 1300), (XR, 1300)], fill=LINE, width=1)
    cols = [(MX, 447), (447, 795), (795, XR)]
    f_num = font('sansb', 62)
    stats = [
        ([('63', f_num, INK0)], '来源簇（聚类后）'),
        ([('56', f_num, BLUE), (' · ', f_num, INK2), ('7', f_num, SILVER)], '独立簇 · 官方簇'),
        ([('87', f_num, RED)], '反例条目（已核验）'),
    ]
    for i, (spans, label) in enumerate(stats):
        x0, x1 = cols[i]
        ccx = (x0 + x1) / 2
        draw_spans(d, ccx, 1336, spans, anchor='ma')
        d.text((ccx, 1424), label, font=font('sans', 24), fill=INK2, anchor='ma')
        if i:
            d.line([(x0, 1330), (x0, 1452)], fill=LINE, width=1)
    footer(d)
    img.save(os.path.join(OUT, 'cover_3x4.png'))

# ---------------------------------------------------------------- 2 演进
EVO_ROWS = [
    ('K2', '2025-07', '智能体化基座',
     '1T/32B MoE 开放权重 · agentic 定位确立 · 128K 上下文', 'EVO-01 · EVO-13'),
    ('K2.5', '2026-01', '原生多模态 + Agent Swarm',
     '首个原生多模态；Swarm 首发：100 子代理 / 1,500 次调用', 'EVO-05 · AGT-15'),
    ('K2.6', '2026-04', '长程编程与 Swarm 扩展',
     '12–13 小时连续任务、4,000+ 工具调用；Swarm 扩至约 300 子代理', 'EVO-07 · AGT-14'),
    ('K2.7 Code', '2026-06', '代码专项',
     'K2 系首个代码专项模型；仅思考模式，思考 token 约 -30%', 'EVO-09'),
    ('K3', '2026-07', '1M 上下文 + 执行闭环',
     '100 万 token（K2 系 4 倍）；六层能力首次接入同一闭环', 'EVO-13 · OFF-11 · OFF-10'),
]

def poster_evolution():
    img, d = new_canvas()
    header(d, '能力证据地图 · 能力演进', '02 / 05')
    d.text((MX, 140), '五代积累，汇成一个闭环', font=font('serif', 58), fill=INK0, anchor='la')
    d.text((MX, 224), '每一代，只计一个真正的新增能力（truly new）',
           font=font('sans', 26), fill=INK1, anchor='la')

    y0, row_h, k3_h, gap = 292, 168, 212, 18
    badge_w, badge_h = 168, 54
    badge_cx = MX + badge_w / 2
    y = y0
    centers = []
    for idx, row in enumerate(EVO_ROWS):
        h = k3_h if idx == 4 else row_h
        centers.append((y, y + h))
        y += h + gap
    # 连接线段（避开徽章与日期文字）
    for idx in range(4):
        prev_mid = (centers[idx][0] + centers[idx][1]) / 2
        next_mid = (centers[idx + 1][0] + centers[idx + 1][1]) / 2
        y_a = prev_mid + badge_h / 2 + 40
        y_b = next_mid - badge_h / 2 - 8
        d.line([(badge_cx, y_a), (badge_cx, y_b)], fill=LINE2, width=2)
        if idx == 3:
            arrowhead(d, (badge_cx, y_b + 4), 90, 10, MOON)

    for idx, (gen, date, cap, desc, ids) in enumerate(EVO_ROWS):
        ry0, ry1 = centers[idx]
        mid = (ry0 + ry1) / 2
        is_k3 = idx == 4
        if is_k3:
            d.rounded_rectangle([MX, ry0, XR, ry1], radius=14,
                                fill=BG1, outline=MOON, width=2)
        bx0, by0 = MX, mid - badge_h / 2
        if is_k3:
            d.rounded_rectangle([bx0, by0, bx0 + badge_w, by0 + badge_h],
                                radius=badge_h / 2, fill=MOON)
            d.text((bx0 + badge_w / 2, by0 + badge_h / 2 - 1), gen,
                   font=font('sansb', 26), fill=BG0, anchor='mm')
        else:
            d.rounded_rectangle([bx0, by0, bx0 + badge_w, by0 + badge_h],
                                radius=badge_h / 2, fill=BG1, outline=LINE2, width=2)
            d.text((bx0 + badge_w / 2, by0 + badge_h / 2 - 1), gen,
                   font=font('sansb', 26), fill=INK0, anchor='mm')
        d.text((badge_cx, by0 + badge_h + 8), date, font=font('mono', 20),
               fill=INK2, anchor='ma')
        tx = 300
        if is_k3:
            d.text((tx, ry0 + 34), cap, font=font('sansb', 38), fill=MOON, anchor='la')
            d.text((tx, ry0 + 96), desc, font=font('sans', 26), fill=INK1, anchor='la')
            d.text((tx, ry0 + 146), ids, font=font('mono', 20), fill=INK2, anchor='la')
            draw_loop(d, 1068, mid, 56, 6, with_labels=False)
        else:
            d.text((tx, ry0 + 34), cap, font=font('sansb', 36), fill=INK0, anchor='la')
            d.text((tx, ry0 + 94), desc, font=font('sans', 25), fill=INK1, anchor='la')
            d.text((XR - 16, ry0 + 40), ids, font=font('mono', 20), fill=INK2, anchor='ra')
            d.line([(MX, ry1 + gap / 2), (XR, ry1 + gap / 2)], fill=LINE, width=1)

    by0, by1 = 1280, 1428
    d.rectangle([MX, by0, XR, by1], fill=BG1)
    d.rectangle([MX, by0, MX + 5, by1], fill=MOON)
    f_c = font('sans', 29)
    draw_spans(d, 128, by0 + 30,
               [('多模态、Agent、长程编程', f_c, INK0), ('都不是 K3 首创——', f_c, INK1)])
    draw_spans(d, 128, by0 + 86,
               [('K3 把它们接成了', f_c, INK0),
                ('一个完整执行闭环', font('sansb', 29), MOON), ('。', f_c, INK0)])
    footer(d)
    img.save(os.path.join(OUT, 'evolution_3x4.png'))

# ---------------------------------------------------------------- 3 证据矩阵
COV_A = {0: 0.16, 1: 0.42, 2: 0.68, 3: 1.0}
ROW_LABELS = {'长程编程': ['长程编程'], 'Agent工具调用': ['Agent', '工具调用'],
              '视觉理解': ['视觉理解'], '深度研究与知识工作': ['深度研究', '知识工作'],
              '长上下文': ['长上下文'], '推理与指令遵循': ['推理与', '指令遵循']}
COL_LABELS = [('官方', '规格'), ('官方', 'Bench'), ('独立', '评测'),
              ('独立', '复现'), ('用户', '案例'), ('失败', '反例')]

def draw_cell(d, x, y, w, h, cell, is_counter_col):
    n = cell['clusterCount']
    d.rectangle([x, y, x + w, y + h], fill=lerp(BG0, BG2, COV_A.get(cell['coverage'], 0.4)))
    if n == 0:
        d.text((x + w / 2, y + h / 2), '—', font=font('sans', 26), fill=INK2, anchor='mm')
    else:
        dotcol = RED if is_counter_col else SILVER
        cnt = min(n, 7)
        cols = 4
        pitch, r = 26, 8
        rows = (cnt + cols - 1) // cols
        bw = (min(cnt, cols) - 1) * pitch
        bh = (rows - 1) * pitch
        oy_shift = 8 if n > 7 else 0
        ox, oy = x + w / 2 - bw / 2, y + h / 2 - bh / 2 - oy_shift
        for i in range(cnt):
            rr, cc = divmod(i, cols)
            dx, dy = ox + cc * pitch, oy + rr * pitch
            d.ellipse([dx - r, dy - r, dx + r, dy + r], fill=dotcol)
        if n > 7:
            d.text((x + w / 2, y + h / 2 + bh / 2 + 18), '+%d' % (n - 7),
                   font=font('mono', 20), fill=INK1, anchor='mm')
    if cell['hasConflict']:
        L = 38
        for off in range(7, L, 8):
            d.line([(x + w - off, y + 1), (x + w - 1, y + off)], fill=REDDIM, width=2)
        d.line([(x + w - L, y + 1), (x + w - 1, y + 1), (x + w - 1, y + L)],
               fill=REDDIM, width=1)
    if is_counter_col and n > 0:
        yy = y + h - 6
        xx = x + 10
        while xx < x + w - 16:
            d.line([(xx, yy), (xx + 8, yy)], fill=RED, width=3)
            xx += 15

def poster_matrix():
    matrix = load_matrix()
    img, d = new_canvas()
    header(d, '能力证据地图 · 证据矩阵', '03 / 05')
    d.text((MX, 136), '证据在哪，缺口就在哪', font=font('serif', 56), fill=INK0, anchor='la')
    f_c = font('sans', 28)
    draw_spans(d, MX, 214,
               [('编程和 Agent 的证据最完整；视觉与知识工作已有较强迹象；', f_c, INK0)])
    draw_spans(d, MX, 258,
               [('100 万上下文的质量证据反而', f_c, INK0), ('最薄弱', font('sansb', 28), RED),
                ('。', f_c, INK0)])

    gx0, gx1 = 250, 1142
    cw = (gx1 - gx0) / 6.0
    top_y, cell_h = 470, 116
    groups = [(0, 2, '官方口径', SILVER), (2, 5, '独立 / 第三方', BLUE), (5, 6, '反例', RED)]
    for c0, c1, label, col in groups:
        x0, x1 = gx0 + c0 * cw + 8, gx0 + c1 * cw - 8
        d.line([(x0, 340), (x1, 340)], fill=col, width=1)
        d.line([(x0, 340), (x0, 345)], fill=col, width=1)
        d.line([(x1, 340), (x1, 345)], fill=col, width=1)
        d.text(((x0 + x1) / 2, 322), label, font=font('sans', 20), fill=col, anchor='mb')
    for i, (l1, l2) in enumerate(COL_LABELS):
        ccx = gx0 + (i + 0.5) * cw
        d.text((ccx, 372), l1, font=font('sans', 23), fill=INK1, anchor='ma')
        d.text((ccx, 402), l2, font=font('sans', 23), fill=INK1, anchor='ma')
    conflicts = empties = 0
    weakest = None
    for r, row in enumerate(matrix['rows']):
        ry = top_y + r * cell_h
        labels = ROW_LABELS[row['dimension']]
        for li, lab in enumerate(labels):
            d.text((gx0 - 16, ry + cell_h / 2 + (li - (len(labels) - 1) / 2) * 30),
                   lab, font=font('sans', 23), fill=INK1, anchor='rm')
        for c, colname in enumerate(matrix['columns']):
            cell = row['cells'][colname]
            cx0 = gx0 + c * cw
            draw_cell(d, cx0, ry, cw, cell_h, cell, c == 5)
            if cell['hasConflict']:
                conflicts += 1
            if cell['clusterCount'] == 0:
                empties += 1
            if row['dimension'] == '长上下文' and colname == '独立评测':
                weakest = (cx0, ry, cw, cell_h)
    for i in range(7):
        xx = gx0 + i * cw
        d.line([(xx, top_y), (xx, top_y + 6 * cell_h)], fill=LINE, width=1)
    for i in range(7):
        yy = top_y + i * cell_h
        d.line([(gx0, yy), (gx1, yy)], fill=LINE, width=1)
    d.rectangle([gx0, top_y, gx1, top_y + 6 * cell_h], outline=LINE2, width=2)
    if weakest:
        x, y, w, h = weakest
        d.rectangle([x + 2, y + 2, x + w - 2, y + h - 2], outline=MOON, width=3)

    ly = 1196
    items = [
        ('dots', '圆点 = 证据簇数'),
        ('hatch', '斜纹 = 口径冲突'),
        ('gap', '红缺口 = 反例'),
        ('dash', '— = 暂无证据'),
    ]
    for i, (kind, text) in enumerate(items):
        x = MX + i * 265
        if kind == 'dots':
            for k in range(3):
                d.ellipse([x + k * 18, ly + 4, x + k * 18 + 9, ly + 13], fill=SILVER)
        elif kind == 'hatch':
            d.rectangle([x, ly, x + 16, ly + 16], outline=LINE2, width=1)
            for off in range(4, 16, 6):
                d.line([(x + 16 - off, ly), (x + 16, ly + off)], fill=REDDIM, width=2)
        elif kind == 'gap':
            for k in range(3):
                d.line([(x + k * 15, ly + 8), (x + k * 15 + 9, ly + 8)], fill=RED, width=3)
        else:
            d.text((x, ly - 4), '—', font=font('sans', 24), fill=INK2, anchor='la')
        d.text((x + 58, ly - 3), text, font=font('sans', 21), fill=INK1, anchor='la')
    d.text((MX, 1240), '格底亮度 = 充分度（0–3 级）· 簇数 >7 记 +n',
           font=font('sans', 21), fill=INK2, anchor='la')
    d.text((XR, 1240), '数据：story_data.js · matrix（36 格）', font=font('sans', 21),
           fill=INK2, anchor='ra')
    draw_spans(d, MX, 1306,
               [('读法：先看亮度与点密度（证据多少），再看斜纹与红缺口（证据质量风险）；',
                 font('sans', 24), INK1)])
    draw_spans(d, MX, 1350,
               [('黄框', font('sansb', 24), MOON),
                (' = 结论所指最薄弱格：长上下文 × 独立评测，仅 1 个证据簇。', font('sans', 24), INK1)])
    d.text((W / 2, 1432),
           '36 格 · %d 格存在口径冲突 · 六维均有反例记录 · %d 格暂无证据' % (conflicts, empties),
           font=font('sans', 24), fill=INK2, anchor='ma')
    footer(d)
    img.save(os.path.join(OUT, 'evidence_map_3x4.png'))

# ---------------------------------------------------------------- 4 Benchmark
BAR_X0, BAR_X1 = 300, 1030
BAR_W = BAR_X1 - BAR_X0

def bench_group(d, y, name, chip, chip_col, badge, badge_col, bars, note_spans, extra=None):
    cw_, ch_ = draw_chip(d, MX, y, chip, font('sansb', 24), chip_col)
    d.text((MX + cw_ + 22, y + ch_ / 2 - 2), name, font=font('sansb', 32),
           fill=INK0, anchor='lm')
    draw_chip(d, XR, y, badge, font('sans', 22), badge_col, anchor='ra')
    bars_top = y + 84
    pitch, bar_h = 52, 34
    bars_bottom = bars_top + 2 * pitch + bar_h
    for t in (0, 25, 50, 75, 100):
        xx = BAR_X0 + t / 100 * BAR_W
        d.line([(xx, bars_top - 8), (xx, bars_bottom + 8)], fill=LINE, width=1)
        d.text((xx, bars_bottom + 14), str(t), font=font('mono', 18), fill=INK2, anchor='ma')
    for i, bar in enumerate(bars):
        by = bars_top + i * pitch
        label, val, col = bar[0], bar[1], bar[2]
        lab_f = font('sansb', 26) if i == 0 else font('sans', 26)
        d.text((MX, by + bar_h / 2), label, font=lab_f,
               fill=col if i == 0 else SILVER, anchor='lm')
        if val is None:
            d.rounded_rectangle([BAR_X0, by + 6, BAR_X0 + 280, by + bar_h - 6],
                                radius=6, outline=LINE2, width=1)
            d.text((BAR_X0 + 16, by + bar_h / 2), bar[3], font=font('sans', 20),
                   fill=INK2, anchor='lm')
            d.text((XR, by + bar_h / 2), '—', font=font('sans', 26), fill=INK2, anchor='rm')
        else:
            bx1 = BAR_X0 + val / 100 * BAR_W
            d.rectangle([BAR_X0, by, bx1, by + bar_h], fill=col)
            d.text((XR, by + bar_h / 2), '%.1f' % val, font=font('monob', 30),
                   fill=INK0, anchor='rm')
        if len(bar) > 4 and bar[4]:
            tv, tlabel = bar[4]
            tx = BAR_X0 + tv / 100 * BAR_W
            d.line([(tx, by - 10), (tx, by + bar_h + 6)], fill=BLUE, width=3)
            d.text((tx + 8, by - 34), tlabel, font=font('sans', 20), fill=BLUE, anchor='la')
    ny = bars_bottom + 48
    for spans in note_spans:
        draw_spans(d, MX, ny, spans)
        ny += 38
    if extra:
        ny += draw_para(d, MX, ny + 2, extra, font('sans', 21), INK2, XR - MX, 30) * 30

def poster_benchmark():
    img, d = new_canvas()
    header(d, '能力证据地图 · 跑分对照', '04 / 05')
    d.text((MX, 136), '只看三项，看清口径', font=font('serif', 56), fill=INK0, anchor='la')
    d.text((MX, 214), '固定 0–100 量程，柱长即分数；差距 < 2 分一律标「接近」，不靠柱长制造悬殊。',
           font=font('sans', 26), fill=INK1, anchor='la')
    f_n = font('sans', 24)
    bench_group(
        d, 316, 'AutomationBench-AA（657 题）', '领先 · 但接近', MOON,
        '独立评测 · AA', BLUE,
        [('K3', 52.7, MOON), ('Sol', 51.2, SILVER), ('Fable 5', None, SILVER, '无 AA 口径数据')],
        [[('前三名只差 ', f_n, INK1), ('1.3–1.5 分', font('sansb', 24), MOON),
          ('（K3 52.7 / Grok 4.5 51.4 / Sol 51.2）——单次运行噪声即可改变名次。', f_n, INK1)]],
        extra='Fable 5 仅有官方自建口径 29.1（600 题公开子集），与 AA 657 题口径不可互换，故不绘制。（IND-04 · AGT-05 · OFF-03）')
    bench_group(
        d, 700, 'MMMU-Pro · 多模态理解', '接近', SILVER,
        '官方自测 + AA 复测', SILVER,
        [('K3', 81.6, MOON, None, (80.5, 'AA 复测 80.5')), ('Sol', 83.0, SILVER),
         ('Fable 5', 81.2, BLUE)],
        [[('官方自测 81.6 vs AA 独立复测 80.5——', f_n, INK1),
          ('口径不同，仅方向可比', font('sansb', 24), MOON),
          ('；官方口径落后 Sol 1.4 分，标「接近」。', f_n, INK1)]],
        extra='K2.6 官方模型卡 79.4，可作代际参照（不绘入）。（OFF-05 · VIS-01 · VIS-08 · IND-16）')
    bench_group(
        d, 1084, "HLE-Full · 无工具（Humanity's Last Exam）", '明显落后', RED,
        '官方自测', SILVER,
        [('K3', 43.5, MOON), ('Sol', 44.5, SILVER), ('Fable 5', 53.3, BLUE)],
        [[('官方自认的最大短板：无工具口径', f_n, INK1),
          ('落后 Fable 5 共 9.8 分', font('sansb', 24), RED), ('。', f_n, INK1)]],
        extra='K2.6 回填页另载 K3 = 58.7，与发布表两口径都对不上（未裁决）；带工具口径 56.0，落后 7.0 分。（REA-02 · OFF-04 · EVO-08）')
    d.text((W / 2, 1466), '柱色：黄 = K3 · 银 = GPT-5.6 Sol · 蓝 = Claude Fable 5 ｜ 数据：story_data.js benchmarks6',
           font=font('sans', 22), fill=INK2, anchor='ma')
    footer(d)
    img.save(os.path.join(OUT, 'benchmark_3x4.png'))

# ---------------------------------------------------------------- 5 限制
LIMITS = [
    ('01', '发布仅一天，独立验证少',
     '多数分数为官方自测：官方 35 项成绩均为厂商自测口径；第三方独立复测尚在早期，结论有待时间检验。',
     '出处：RES-01 · REA-14 · 证据库 stats（核验日 2026-07-17）'),
    ('02', '100 万上下文，缺质量证据',
     '官方 35 项评测中没有任何长上下文检索项（NIAH / RULER / MRCR 均缺席），>100K–1M 区间表现暂无质量证据。',
     '出处：CTX-07；矩阵「长上下文 × 独立评测」仅 1 个证据簇'),
    ('03', 'Harness 一换，分数就变',
     '同一模型 Terminal-Bench 2.1 三种口径：官方 KimiCode 88.3 / AA 托管 85.0 / Vals 托管 80.9——跨口径最多差 7.4 分。',
     '出处：CODE-01（官方）· CODE-04（AA）· IND-09（Vals）'),
]

def poster_limitations():
    img, d = new_canvas()
    header(d, '能力证据地图 · 使用限制', '05 / 05')
    d.text((MX, 136), '引用前，先看这三条', font=font('serif', 56), fill=INK0, anchor='la')
    d.text((MX, 214), '结论仍然成立，但有三条边界——每条都标了出处，可回到证据条目逐条复核。',
           font=font('sans', 26), fill=INK1, anchor='la')
    y0, card_h, gap = 292, 340, 36
    for i, (no, head, body, src) in enumerate(LIMITS):
        cy0 = y0 + i * (card_h + gap)
        cy1 = cy0 + card_h
        d.rounded_rectangle([MX, cy0, XR, cy1], radius=14, fill=BG1,
                            outline=LINE, width=1)
        d.rectangle([MX + 18, cy0 + 28, MX + 22, cy1 - 28], fill=RED)
        d.text((MX + 48, cy0 + 30), no, font=font('monob', 30), fill=RED, anchor='la')
        d.text((MX + 130, cy0 + 26), head, font=font('sansb', 40), fill=INK0, anchor='la')
        d.line([(MX + 48, cy0 + 98), (XR - 40, cy0 + 98)], fill=LINE, width=1)
        draw_para(d, MX + 48, cy0 + 120, body, font('sans', 27), INK1,
                  XR - MX - 96, 44)
        d.text((MX + 48, cy1 - 58), src, font=font('sans', 21), fill=INK2, anchor='la')
        d.text((XR - 40, cy1 - 58), '限制 %s / 03' % no, font=font('sans', 21),
               fill=INK2, anchor='ra')
    footer(d)
    img.save(os.path.join(OUT, 'limitations_3x4.png'))

if __name__ == '__main__':
    poster_cover(); print('cover ok')
    poster_evolution(); print('evolution ok')
    poster_matrix(); print('matrix ok')
    poster_benchmark(); print('benchmark ok')
    poster_limitations(); print('limitations ok')
    for n in ('cover_3x4.png', 'evolution_3x4.png', 'evidence_map_3x4.png',
              'benchmark_3x4.png', 'limitations_3x4.png'):
        p = os.path.join(OUT, n)
        from PIL import Image as I
        im = I.open(p)
        print(n, im.size, os.path.getsize(p), 'bytes')
