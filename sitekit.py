"""Shared helpers and SVG diagrams. Diagram text comes from S, set per language by the content files."""
from pathlib import Path
from html import escape

G, R, B, A, INK, MUTED = "#16a34a", "#dc2626", "#2563eb", "#d97706", "#0f172a", "#64748b"

# --------------------------------------------------------------------------
# SVG helpers
# --------------------------------------------------------------------------

def fig(w, h, inner, caption="", label=""):
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return (f'<figure class="fig"><svg viewBox="0 0 {w} {h}" role="img" '
            f'aria-label="{escape(label or caption)}">{inner}</svg>{cap}</figure>')


def text(x, y, s, color=INK, size=13, weight=600, anchor="middle"):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{s}</text>')


def line(x1, y1, x2, y2, color=MUTED, width=1.5, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"{d}/>'


def rect(x, y, w, h, fill, stroke="none", rx=0, opacity=1):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" '
            f'rx="{rx}" opacity="{opacity}"/>')


def candle(x, o, h, l, c, w=16, color=None):
    """Draw one candle. Values are SVG y-coordinates (smaller = higher price)."""
    col = color or (G if c <= o else R)
    top, bot = min(o, c), max(o, c)
    body = max(bot - top, 2)
    return (line(x, h, x, l, col, 2) +
            rect(x - w / 2, top, w, body, col, rx=2))


FLIP = {"HH": "LL", "HL": "LH", "LH": "HL", "LL": "HH", "H": "L", "L": "H", "EH": "EL", "EL": "EH"}
LABEL_COLOR = {"HH": G, "HL": G, "LH": R, "LL": R, "H": INK, "L": INK, "EH": B, "EL": B}


def zigzag(pts, color, height=None, flip=False, width=3):
    """pts: list of (x, y, label). Labels go above peaks and below troughs."""
    if flip:
        pts = [(x, height - y, FLIP.get(lb, lb)) for x, y, lb in pts]
    out = [f'<polyline points="{" ".join(f"{x},{y}" for x, y, _ in pts)}" fill="none" '
           f'stroke="{color}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"/>']
    for i, (x, y, lb) in enumerate(pts):
        if not lb:
            continue
        prev_y = pts[i - 1][1] if i else pts[i + 1][1]
        nxt_y = pts[i + 1][1] if i + 1 < len(pts) else prev_y
        peak = y <= prev_y and y <= nxt_y
        out.append(text(x, y - 10 if peak else y + 20, lb, LABEL_COLOR.get(lb, INK), 13, 700))
    return "".join(out)


def steps(items, kind="", end=False):
    parts = []
    for i, s in enumerate(items):
        cls = ' class="end"' if end and i == len(items) - 1 else ""
        parts.append(f"<span{cls}>{s}</span>")
    return f'<div class="flow {kind}">' + "<i>→</i>".join(parts) + "</div>"


def callout(kind, title, body):
    return f'<div class="callout {kind}"><b class="t">{title}</b><p>{body}</p></div>'


def table(head, rows, classes=None):
    th = "".join(f"<th>{h}</th>" for h in head)
    trs = []
    for r_i, row in enumerate(rows):
        tds = []
        for c_i, cell in enumerate(row):
            cls = ""
            if classes and (r_i, c_i) in classes:
                cls = f' class="{classes[(r_i, c_i)]}"'
            tds.append(f"<td{cls}>{cell}</td>")
        trs.append("<tr>" + "".join(tds) + "</tr>")
    return f'<div class="table-wrap"><table><thead><tr>{th}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>'


def cards(items, cols=3):
    html = "".join(f'<div class="card {c}"><h4>{t}</h4><p>{b}</p></div>' for c, t, b in items)
    return f'<div class="cards c{cols}">{html}</div>'

# --------------------------------------------------------------------------
# Diagrams
# --------------------------------------------------------------------------

def d_shares():
    s = rect(220, 10, 200, 48, "#0b1f3a", rx=10) + text(320, 40, S["sh_need"], "#fff", 14, 700)
    for i in range(5):
        x = 30 + i * 120
        s += line(320, 58, x + 50, 100, MUTED, 1.5)
        s += rect(x, 100, 100, 46, "#ecfdf3", G, rx=8)
        s += text(x + 50, 121, S["sh_part"], G, 13, 700) + text(x + 50, 138, S["sh_share"], INK, 12, 500)
    s += text(320, 176, S["sh_note"], MUTED, 13, 600)
    return fig(640, 190, s, S["sh_cap"])


def d_line_vs_candle():
    vals = [700, 710, 720, 710, 730]
    ohlc = [(692, 705, 688, 700), (700, 715, 696, 710), (710, 724, 706, 720), (720, 722, 704, 710), (710, 734, 708, 730)]
    Y = lambda v: round(230 - (v - 680) * 3.6, 1)
    s = text(150, 18, S["lc_line"], INK, 13, 700)
    pts = [(40 + i * 55, Y(v)) for i, v in enumerate(vals)]
    s += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{B}" stroke-width="3"/>'
    for i, (x, y) in enumerate(pts):
        s += f'<circle cx="{x}" cy="{y}" r="4" fill="{B}"/>' + text(x, y - 10, vals[i], INK, 11, 600)
        s += text(x, 250, f"{S['day']} {10 + i}", MUTED, 11, 500)
    s += line(330, 20, 330, 250, "#e2e8f0", 1)
    s += text(490, 18, S["lc_candle"], INK, 13, 700)
    for i, (o, h, l, c) in enumerate(ohlc):
        x = 380 + i * 55
        s += candle(x, Y(o), Y(h), Y(l), Y(c), 20)
        s += text(x, 250, f"{S['day']} {10 + i}", MUTED, 11, 500)
    return fig(640, 262, s, S["lc_cap"])


def d_candle_anatomy():
    s = ""
    for x, bull in ((170, True), (450, False)):
        col = G if bull else R
        s += line(x, 30, x, 230, col, 3)
        s += rect(x - 30, 75, 60, 110, col, rx=4)
        top_lbl, bot_lbl = (S["close"], S["open"]) if bull else (S["open"], S["close"])
        for y, lb in ((30, S["high"]), (75, top_lbl), (185, bot_lbl), (230, S["low"])):
            s += line(x + 36, y, x + 70, y, MUTED, 1, "4 3") + text(x + 76, y + 4, lb, INK, 13, 700, "start")
        s += text(x - 44, 56, S["upper_wick"], MUTED, 12, 600, "end")
        s += text(x - 44, 134, S["body"], col, 13, 700, "end")
        s += text(x - 44, 212, S["lower_wick"], MUTED, 12, 600, "end")
        s += text(x, 262, S["bull_c"] if bull else S["bear_c"], col, 14, 800)
        s += text(x, 280, S["bull_c2"] if bull else S["bear_c2"], MUTED, 12, 500)
    return fig(640, 292, s, S["anat_cap"])


def d_volatility():
    def mini(pts, col, title, sub):
        p = " ".join(f"{x},{y}" for x, y in pts)
        return fig(200, 110, f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="3" stroke-linejoin="round"/>'
                   + text(100, 92, title, col, 13, 700) + text(100, 107, sub, MUTED, 11, 500), "")
    return ('<div class="fig-grid c3">' +
            mini([(10, 60), (60, 55), (110, 50), (160, 46), (190, 42)], B, S["v_low"], S["v_low2"]) +
            mini([(10, 65), (45, 40), (80, 55), (115, 30), (150, 45), (190, 20)], A, S["v_mid"], S["v_mid2"]) +
            mini([(10, 50), (35, 10), (60, 70), (85, 15), (110, 72), (140, 8), (165, 66), (190, 20)], R, S["v_high"], S["v_high2"]) +
            "</div>")


UP = [(15, 200, "L"), (65, 140, "H"), (105, 172, "HL"), (165, 95, "HH"), (205, 130, "HL"), (275, 40, "HH")]


def d_trends():
    side = [(15, 110, ""), (55, 60, "EH"), (100, 160, "EL"), (145, 60, "EH"), (190, 160, "EL"), (235, 60, "EH"), (280, 160, "EL")]
    return ('<div class="fig-grid c3">' +
            fig(300, 240, zigzag(UP, G) + text(150, 232, S["t_up"], G, 12, 700)) +
            fig(300, 240, zigzag(UP, R, 230, flip=True) + text(150, 232, S["t_down"], R, 12, 700)) +
            fig(300, 240, zigzag(side, B) + text(150, 232, S["t_side"], B, 12, 700)) +
            "</div>")


def d_change(flip=False):
    H = 280
    pts = [(20, 250, "L"), (80, 170, "H"), (125, 210, "HL"), (195, 110, "HH"), (245, 165, "HL"),
           (300, 130, "LH"), (365, 215, "LL"), (415, 185, "LH"), (470, 250, "LL")]
    col_line = f'<polyline points="{" ".join(f"{x},{(H - y) if flip else y}" for x, y, _ in pts[:5])}" fill="none" stroke="{R if flip else G}" stroke-width="3" stroke-linejoin="round"/>'
    s = zigzag(pts[4:], G if flip else R, H, flip)
    lbls = zigzag(pts[:5], R if flip else G, H, flip).split("/>", 1)[1]  # labels only for first leg
    by = H - 165 if flip else 165
    s = col_line + lbls + s
    s += line(225, by, 480, by, A, 2, "6 4") + text(498, by - 6 if not flip else by + 16, S["break_level"], A, 10, 700, "end")
    cy = H - 215 if flip else 215
    s += f'<circle cx="365" cy="{cy}" r="11" fill="none" stroke="{INK}" stroke-width="2"/>'
    title = S["ch_d2u"] if flip else S["ch_u2d"]
    s += text(250, 22, title, G if flip else R, 14, 800)
    cap = (S["ch_cap_up"]
           if flip else S["ch_cap_down"])
    return fig(500, H, s, cap)


def d_sr():
    s = rect(0, 40, 640, 28, "#fef2f2") + rect(0, 196, 640, 28, "#ecfdf3")
    s += line(0, 54, 640, 54, R, 2, "8 5") + line(0, 210, 640, 210, G, 2, "8 5")
    s += text(632, 34, S["sr_res"], R, 12, 700, "end")
    s += text(632, 244, S["sr_sup"], G, 12, 700, "end")
    pts = [(10, 140), (80, 58), (150, 205), (240, 58), (320, 206), (410, 58), (490, 205), (580, 100), (630, 130)]
    s += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
    return fig(640, 256, s, S["sr_cap"])


def d_breakout(flip=False):
    H = 240
    F = (lambda y: H - y) if flip else (lambda y: y)
    pts = [(10, 205), (60, 125), (100, 180), (150, 124), (190, 170), (235, 70), (270, 118), (310, 30)]
    s = line(0, F(120), 320, F(120), B, 2, "8 5")
    s += f'<polyline points="{" ".join(f"{x},{F(y)}" for x, y in pts)}" fill="none" stroke="{R if flip else G}" stroke-width="3" stroke-linejoin="round"/>'
    s += f'<circle cx="270" cy="{F(118)}" r="9" fill="none" stroke="{INK}" stroke-width="2"/>'
    if flip:
        s += text(12, F(120) - 8, S["old_sup"], B, 11, 700, "start")
        s += text(260, F(118) - 16, S["retest_res"], INK, 11, 700, "end")
        s += text(160, 20, S["bd_retest"], R, 13, 800)
    else:
        s += text(12, F(120) - 8, S["old_res"], B, 11, 700, "start")
        s += text(260, F(118) + 24, S["retest_sup"], INK, 11, 700, "end")
        s += text(160, 232, S["bo_retest"], G, 13, 800)
    return fig(320, H, s)


def pattern(kind):
    """Small diagram for each candlestick pattern."""
    s, title, sub, col = "", "", "", INK
    if kind == "hammer":
        s = candle(60, 55, 45, 125, 42, 22, G); title, sub, col = S["p_hammer"], S["p_hammer2"], G
    elif kind == "bull_engulf":
        s = candle(45, 60, 52, 98, 88, 16) + candle(78, 100, 30, 108, 40, 24); title, sub, col = S["p_be"], S["p_be2"], G
    elif kind == "bull_maru":
        s = candle(60, 120, 30, 120, 30, 26, G); title, sub, col = S["p_bm"], S["p_m2"], G
    elif kind == "inv_hammer":
        s = candle(60, 88, 30, 98, 95, 22, R); title, sub, col = S["p_ih"], S["p_ih2"], R
    elif kind == "bear_engulf":
        s = candle(45, 90, 50, 98, 60, 16) + candle(78, 40, 32, 120, 112, 24); title, sub, col = S["p_bre"], S["p_bre2"], R
    elif kind == "bear_maru":
        s = candle(60, 30, 30, 120, 120, 26, R); title, sub, col = S["p_brm"], S["p_m2"], R
    elif kind == "doji":
        s = line(60, 35, 60, 115, B, 2) + rect(46, 74, 28, 3, B); title, sub, col = S["p_doji"], S["p_doji2"], B
    elif kind == "mother_baby":
        s = candle(45, 115, 25, 125, 35, 24, G) + candle(80, 62, 55, 90, 78, 14, R); title, sub, col = S["p_mb"], S["p_mb2"], B
    s = f'<g transform="translate(20,0)">{s}</g>' + text(80, 150, title, col, 14, 800) + text(80, 167, sub, MUTED, 12, 500)
    return fig(160, 172, s)


def d_setup(short=False):
    """Long (buy) setup; mirrored to draw the short (sell) setup."""
    H = 330
    F = (lambda y: H - y) if short else (lambda y: y)
    up = [(20, 300, ""), (90, 215, "H"), (140, 255, "HL"), (220, 172, ""), (270, 220, "HL"), (360, 110, "HH"), (432, 168, "")]
    col = R if short else G
    s = line(150, F(172), 630, F(172), B, 2, "8 5")
    s += text(156, F(172) + (18 if short else -8), S["su_res"] if short else S["su_sup"], B, 12, 700, "start")
    s += zigzag(up, col, H, flip=short)
    # signal candle
    o, h, l, c = 168, 150, 194, 156
    s += candle(445, F(o), F(h), F(l), F(c), 20, col)
    s += text(436, F(l) + (-10 if short else 20), S["p_ih"] if short else S["p_hammer"], INK, 12, 700, "end")
    entry, sl = 146, 196
    target = entry - 2 * (sl - entry)
    s += rect(470, min(F(entry), F(target)), 160, abs(F(entry) - F(target)), "#16a34a", opacity=.14)
    s += rect(470, min(F(entry), F(sl)), 160, abs(F(entry) - F(sl)), "#dc2626", opacity=.14)
    s += line(470, F(entry), 630, F(entry), INK, 1.5)
    s += line(470, F(target), 630, F(target), G, 1.5)
    s += line(470, F(sl), 630, F(sl), R, 1.5)
    path = [(445, 158), (500, 120), (535, 138), (610, target + 4)]
    s += f'<polyline points="{" ".join(f"{x},{F(y)}" for x, y in path)}" fill="none" stroke="{col}" stroke-width="3" stroke-linejoin="round"/>'
    s += text(626, F(target) + (16 if short else -6), S["su_target"], G, 11, 800, "end")
    s += text(626, F(entry) + (-6 if short else 14), S["su_entry_s"] if short else S["su_entry_l"], INK, 11, 800, "end")
    s += text(626, F(sl) + (-6 if short else 16), S["su_sl_s"] if short else S["su_sl_l"], R, 11, 800, "end")
    title = S["su_short"] if short else S["su_long"]
    s += text(20, 22, title, col, 14, 800, "start")
    return fig(640, H, s)


def d_ready_wait():
    def panel(ready):
        s = line(10, 120, 290, 120, B, 2, "8 5")
        if ready:
            pts = [(10, 40), (70, 80), (110, 60), (170, 112)]
            s += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="2.5"/>'
            s += candle(190, 112, 104, 136, 106, 14, G)
            s += text(240, 100, S["rw_at"], G, 12, 800)
            s += text(150, 170, S["rw_ready"], G, 14, 800)
        else:
            pts = [(10, 70), (70, 30), (110, 60), (170, 40), (210, 62)]
            s += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="2.5"/>'
            s += line(230, 66, 230, 114, A, 2, "4 3") + text(238, 96, S["rw_gap"], A, 12, 700, "start")
            s += text(150, 170, S["rw_wait"], A, 14, 800)
        return fig(300, 180, s)
    return f'<div class="fig-grid c2">{panel(True)}{panel(False)}</div>'


S = {}  # diagram strings for the current language (set by content/<lang>.py)
