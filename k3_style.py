# -*- coding: utf-8 -*-
"""K3 证据地图海报共享绘图模块（深色数据新闻风设计令牌）"""
import os, math
from PIL import Image, ImageDraw, ImageFont

W, H = 1242, 1656
MX = 92
XR = W - MX  # 1150

def hx(s):
    return tuple(int(s[i:i+2], 16) for i in (1, 3, 5))

BG0 = hx('#0e0f11'); BG1 = hx('#14161a'); BG2 = hx('#1b1e23')
LINE = hx('#262a30'); LINE2 = hx('#3a3f47')
INK0 = hx('#e9e5db'); INK1 = hx('#b3ada0'); INK2 = hx('#7a7466')
SILVER = hx('#c8ccd4'); BLUE = hx('#8fa8bd'); MOON = hx('#d9cf8a')
RED = hx('#b26a5e'); REDDIM = hx('#7c4a43')
DIMARROW = hx('#4a5058')

FDIR = r'C:\Windows\Fonts'
_fc = {}

def font(kind, size):
    key = (kind, size)
    if key in _fc:
        return _fc[key]
    f = None
    if kind == 'serif':
        p = os.path.join(FDIR, 'NotoSerifSC-VF.ttf')
        if os.path.exists(p):
            try:
                f = ImageFont.truetype(p, size)
                try:
                    f.set_variation_by_name('Bold')
                except Exception:
                    pass
            except Exception:
                f = None
        if f is None:
            for n in ('simsunb.ttf', 'msyhbd.ttc'):
                p = os.path.join(FDIR, n)
                if os.path.exists(p):
                    try:
                        f = ImageFont.truetype(p, size); break
                    except Exception:
                        pass
    else:
        table = {
            'sans': ['msyh.ttc', 'simhei.ttf'],
            'sansb': ['msyhbd.ttc', 'msyh.ttc', 'simhei.ttf'],
            'mono': ['consola.ttf', 'msyh.ttc'],
            'monob': ['consolab.ttf', 'consola.ttf', 'msyh.ttc'],
        }
        for n in table[kind]:
            p = os.path.join(FDIR, n)
            if os.path.exists(p):
                try:
                    f = ImageFont.truetype(p, size); break
                except Exception:
                    pass
    if f is None:
        f = ImageFont.load_default()
    _fc[key] = f
    return f

def new_canvas():
    img = Image.new('RGB', (W, H), BG0)
    return img, ImageDraw.Draw(img)

def lerp(c1, c2, t):
    return tuple(round(a + (b - a) * t) for a, b in zip(c1, c2))

def tw(draw, text, f):
    return draw.textlength(text, font=f)

def draw_tracked(draw, x, y, text, f, fill, tracking=4, anchor='la'):
    total = sum(tw(draw, ch, f) for ch in text) + tracking * (len(text) - 1)
    if anchor == 'ra':
        x -= total
    cx = x
    for ch in text:
        draw.text((cx, y), ch, font=f, fill=fill, anchor='la')
        cx += tw(draw, ch, f) + tracking
    return total

def spans_width(draw, spans):
    return sum(tw(draw, t, f) for t, f, c in spans)

def draw_spans(draw, x, y, spans, anchor='la'):
    w = spans_width(draw, spans)
    if anchor == 'ra':
        x -= w
    elif anchor == 'ma':
        x -= w / 2
    cx = x
    for t, f, c in spans:
        draw.text((cx, y), t, font=f, fill=c, anchor='la')
        cx += tw(draw, t, f)
    return w

def wrap_atoms(draw, text, f, max_w):
    atoms, buf = [], ''
    for ch in text:
        if ord(ch) < 128 and ch != ' ':
            buf += ch
        else:
            if buf:
                atoms.append(buf); buf = ''
            atoms.append(ch)
    if buf:
        atoms.append(buf)
    lines, cur = [], ''
    no_lead = '，。；、）：）》」”！？—·'
    for a in atoms:
        t = cur + a
        if not cur or tw(draw, t, f) <= max_w:
            cur = t
        elif a.strip() and a.strip()[0] in no_lead:
            # 标点不允许出现在行首：挤进上一行
            lines.append((cur + a).rstrip()); cur = ''
        else:
            lines.append(cur.rstrip()); cur = a.lstrip()
    if cur:
        lines.append(cur.rstrip())
    return lines

def draw_para(draw, x, y, text, f, fill, max_w, line_h):
    lines = wrap_atoms(draw, text, f, max_w)
    for i, ln in enumerate(lines):
        draw.text((x, y + i * line_h), ln, font=f, fill=fill, anchor='la')
    return len(lines)

def draw_chip(draw, x, y, text, f, color, fill=None, anchor='la', pad_x=18):
    w = tw(draw, text, f) + pad_x * 2
    h = int(f.size * 1.32) + 14
    if anchor == 'ra':
        x -= w
    draw.rounded_rectangle([x, y, x + w, y + h], radius=h / 2,
                           outline=color, width=2, fill=fill)
    draw.text((x + w / 2, y + h / 2 - 1), text, font=f, fill=color, anchor='mm')
    return w, h

def arrowhead(draw, tip, angle_deg, size, color):
    a = math.radians(angle_deg)
    spread = math.radians(24)
    p1 = (tip[0] - size * math.cos(a - spread), tip[1] - size * math.sin(a - spread))
    p2 = (tip[0] - size * math.cos(a + spread), tip[1] - size * math.sin(a + spread))
    draw.polygon([tip, p1, p2], fill=color)

LOOP_STEPS = [('理解', MOON), ('计划', MOON), ('调用工具', SILVER), ('执行', BLUE),
              ('查看结果', SILVER), ('修改', hx('#c9907f')), ('交付', MOON)]

def draw_loop(draw, cx, cy, R, node_r, label_size=30, with_labels=True):
    """七节点能力执行闭环：理解→计划→调用工具→执行→查看结果→修改→交付（顺时针）"""
    if with_labels:
        draw.ellipse([cx - R - 88, cy - R - 88, cx + R + 88, cy + R + 88],
                     outline=LINE, width=1)
    draw.ellipse([cx - R, cy - R, cx + R, cy + R], outline=LINE2, width=3)
    draw.arc([cx - R, cy - R, cx + R, cy + R], start=-90, end=-38, fill=MOON, width=6)
    step = 360.0 / 7
    for i in range(7):  # 槽位中点箭头（方向指示）
        mid = -90 + step * (i + 0.5)
        a = math.radians(mid)
        tip = (cx + R * math.cos(a), cy + R * math.sin(a))
        col = MOON if i in (0, 1) else DIMARROW
        arrowhead(draw, tip, mid + 90, 11 if with_labels else 8, col)
    for i, (label, col) in enumerate(LOOP_STEPS):
        ang = math.radians(-90 + step * i)
        nx, ny = cx + R * math.cos(ang), cy + R * math.sin(ang)
        r = node_r * (1.25 if i == 0 else 1.0)
        draw.ellipse([nx - r, ny - r, nx + r, ny + r], fill=col, outline=BG0, width=2)
        if with_labels:
            lr = R + 66
            lx, ly = cx + lr * math.cos(ang), cy + lr * math.sin(ang)
            c = math.cos(ang)
            anch = 'mm' if abs(c) < 0.45 else ('lm' if c > 0 else 'rm')
            f = font('sansb', label_size) if i in (0, 6) else font('sans', label_size)
            draw.text((lx, ly), label, font=f, fill=col, anchor=anch)

def header(draw, kicker, page_no):
    draw_tracked(draw, MX, 92, kicker, font('sans', 23), INK2, tracking=5)
    draw.text((XR, 92), page_no, font=font('mono', 22), fill=INK2, anchor='ra')

def footer(draw):
    draw.line([(MX, 1544), (XR, 1544)], fill=LINE, width=1)
    draw_tracked(draw, MX, 1568, 'KIMI K3 能力证据地图', font('sans', 20), INK2, tracking=3)
    draw.text((XR, 1564), '核验于 2026-07-17 · 发布第 1 天',
              font=font('sans', 22), fill=INK2, anchor='ra')
