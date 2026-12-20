#!/usr/bin/env python3
"""Builds the static site: home page, course page, 15 lesson pages and the tools page.

Run:  python3 build.py
All diagrams are drawn here as inline SVG, so the site has no image files to manage.
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).parent
SITE = "StockMarket AI"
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
    s = rect(220, 10, 200, 48, "#0b1f3a", rx=10) + text(320, 40, "Company needs ₹10 crore", "#fff", 14, 700)
    for i in range(5):
        x = 30 + i * 120
        s += line(320, 58, x + 50, 100, MUTED, 1.5)
        s += rect(x, 100, 100, 46, "#ecfdf3", G, rx=8)
        s += text(x + 50, 121, "1 part", G, 13, 700) + text(x + 50, 138, "= 1 share", INK, 12, 500)
    s += text(320, 176, "Small pieces of ownership sold to the public = SHARES (EQUITY)", MUTED, 13, 600)
    return fig(640, 190, s, "Splitting ownership into shares lets a company raise money from many people.")


def d_line_vs_candle():
    vals = [700, 710, 720, 710, 730]
    ohlc = [(692, 705, 688, 700), (700, 715, 696, 710), (710, 724, 706, 720), (720, 722, 704, 710), (710, 734, 708, 730)]
    Y = lambda v: round(230 - (v - 680) * 3.6, 1)
    s = text(150, 18, "LINE CHART · closing price only", INK, 13, 700)
    pts = [(40 + i * 55, Y(v)) for i, v in enumerate(vals)]
    s += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{B}" stroke-width="3"/>'
    for i, (x, y) in enumerate(pts):
        s += f'<circle cx="{x}" cy="{y}" r="4" fill="{B}"/>' + text(x, y - 10, vals[i], INK, 11, 600)
        s += text(x, 250, f"Day {10 + i}", MUTED, 11, 500)
    s += line(330, 20, 330, 250, "#e2e8f0", 1)
    s += text(490, 18, "CANDLE CHART · open, high, low, close", INK, 13, 700)
    for i, (o, h, l, c) in enumerate(ohlc):
        x = 380 + i * 55
        s += candle(x, Y(o), Y(h), Y(l), Y(c), 20)
        s += text(x, 250, f"Day {10 + i}", MUTED, 11, 500)
    return fig(640, 262, s, "The same five days drawn two ways. Candles show far more information.")


def d_candle_anatomy():
    s = ""
    for x, bull in ((170, True), (450, False)):
        col = G if bull else R
        s += line(x, 30, x, 230, col, 3)
        s += rect(x - 30, 75, 60, 110, col, rx=4)
        top_lbl, bot_lbl = ("Close", "Open") if bull else ("Open", "Close")
        for y, lb in ((30, "High"), (75, top_lbl), (185, bot_lbl), (230, "Low")):
            s += line(x + 36, y, x + 70, y, MUTED, 1, "4 3") + text(x + 76, y + 4, lb, INK, 13, 700, "start")
        s += text(x - 44, 56, "Upper wick", MUTED, 12, 600, "end")
        s += text(x - 44, 134, "Body", col, 13, 700, "end")
        s += text(x - 44, 212, "Lower wick", MUTED, 12, 600, "end")
        s += text(x, 262, "BULLISH candle" if bull else "BEARISH candle", col, 14, 800)
        s += text(x, 280, "Close is above Open" if bull else "Close is below Open", MUTED, 12, 500)
    return fig(640, 292, s, "The tips of the wicks are the HIGH and LOW. The body is between OPEN and CLOSE.")


def d_volatility():
    def mini(pts, col, title, sub):
        p = " ".join(f"{x},{y}" for x, y in pts)
        return fig(200, 110, f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="3" stroke-linejoin="round"/>'
                   + text(100, 92, title, col, 13, 700) + text(100, 107, sub, MUTED, 11, 500), "")
    return ('<div class="fig-grid c3">' +
            mini([(10, 60), (60, 55), (110, 50), (160, 46), (190, 42)], B, "LOW volatility", "Slow, steady moves") +
            mini([(10, 65), (45, 40), (80, 55), (115, 30), (150, 45), (190, 20)], A, "MEDIUM volatility", "Normal swings") +
            mini([(10, 50), (35, 10), (60, 70), (85, 15), (110, 72), (140, 8), (165, 66), (190, 20)], R, "HIGH volatility", "Big, fast jumps and falls") +
            "</div>")


UP = [(15, 200, "L"), (65, 140, "H"), (105, 172, "HL"), (165, 95, "HH"), (205, 130, "HL"), (275, 40, "HH")]


def d_trends():
    side = [(15, 110, ""), (55, 60, "EH"), (100, 160, "EL"), (145, 60, "EH"), (190, 160, "EL"), (235, 60, "EH"), (280, 160, "EL")]
    return ('<div class="fig-grid c3">' +
            fig(300, 240, zigzag(UP, G) + text(150, 232, "UPTREND · Higher highs + higher lows", G, 12, 700)) +
            fig(300, 240, zigzag(UP, R, 230, flip=True) + text(150, 232, "DOWNTREND · Lower highs + lower lows", R, 12, 700)) +
            fig(300, 240, zigzag(side, B) + text(150, 232, "SIDEWAYS · Equal highs + equal lows", B, 12, 700)) +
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
    s += line(225, by, 480, by, A, 2, "6 4") + text(498, by - 6 if not flip else by + 16, "break level", A, 10, 700, "end")
    cy = H - 215 if flip else 215
    s += f'<circle cx="365" cy="{cy}" r="11" fill="none" stroke="{INK}" stroke-width="2"/>'
    title = "DOWNTREND → UPTREND" if flip else "UPTREND → DOWNTREND"
    s += text(250, 22, title, G if flip else R, 14, 800)
    cap = ("Price rises above the last lower high and makes a higher high: the trend is turning UP."
           if flip else "Price breaks below the last higher low and makes a lower low: the trend is turning DOWN.")
    return fig(500, H, s, cap)


def d_sr():
    s = rect(0, 40, 640, 28, "#fef2f2") + rect(0, 196, 640, 28, "#ecfdf3")
    s += line(0, 54, 640, 54, R, 2, "8 5") + line(0, 210, 640, 210, G, 2, "8 5")
    s += text(632, 34, "RESISTANCE · ceiling (sellers stop the rise)", R, 12, 700, "end")
    s += text(632, 244, "SUPPORT · floor (buyers stop the fall)", G, 12, 700, "end")
    pts = [(10, 140), (80, 58), (150, 205), (240, 58), (320, 206), (410, 58), (490, 205), (580, 100), (630, 130)]
    s += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
    return fig(640, 256, s, "The more times price turns at a level, the stronger that level is.")


def d_breakout(flip=False):
    H = 240
    F = (lambda y: H - y) if flip else (lambda y: y)
    pts = [(10, 205), (60, 125), (100, 180), (150, 124), (190, 170), (235, 70), (270, 118), (310, 30)]
    s = line(0, F(120), 320, F(120), B, 2, "8 5")
    s += f'<polyline points="{" ".join(f"{x},{F(y)}" for x, y in pts)}" fill="none" stroke="{R if flip else G}" stroke-width="3" stroke-linejoin="round"/>'
    s += f'<circle cx="270" cy="{F(118)}" r="9" fill="none" stroke="{INK}" stroke-width="2"/>'
    if flip:
        s += text(12, F(120) - 8, "Old support", B, 11, 700, "start")
        s += text(260, F(118) - 16, "Retest: now RESISTANCE", INK, 11, 700, "end")
        s += text(160, 20, "BREAKDOWN + RETEST", R, 13, 800)
    else:
        s += text(12, F(120) - 8, "Old resistance", B, 11, 700, "start")
        s += text(260, F(118) + 24, "Retest: now SUPPORT", INK, 11, 700, "end")
        s += text(160, 232, "BREAKOUT + RETEST", G, 13, 800)
    return fig(320, H, s)


def pattern(kind):
    """Small diagram for each candlestick pattern."""
    s, title, sub, col = "", "", "", INK
    if kind == "hammer":
        s = candle(60, 55, 45, 125, 42, 22, G); title, sub, col = "Hammer", "Long lower wick", G
    elif kind == "bull_engulf":
        s = candle(45, 60, 52, 98, 88, 16) + candle(78, 100, 30, 108, 40, 24); title, sub, col = "Bullish Engulfing", "Big green eats the red", G
    elif kind == "bull_maru":
        s = candle(60, 120, 30, 120, 30, 26, G); title, sub, col = "Bullish Marubozu", "All body, no wicks", G
    elif kind == "inv_hammer":
        s = candle(60, 88, 30, 98, 95, 22, R); title, sub, col = "Inverted Hammer", "Long upper wick", R
    elif kind == "bear_engulf":
        s = candle(45, 90, 50, 98, 60, 16) + candle(78, 40, 32, 120, 112, 24); title, sub, col = "Bearish Engulfing", "Big red eats the green", R
    elif kind == "bear_maru":
        s = candle(60, 30, 30, 120, 120, 26, R); title, sub, col = "Bearish Marubozu", "All body, no wicks", R
    elif kind == "doji":
        s = line(60, 35, 60, 115, B, 2) + rect(46, 74, 28, 3, B); title, sub, col = "Doji", "Open ≈ Close", B
    elif kind == "mother_baby":
        s = candle(45, 115, 25, 125, 35, 24, G) + candle(80, 62, 55, 90, 78, 14, R); title, sub, col = "Mother Baby", "Small inside big", B
    s = f'<g transform="translate(20,0)">{s}</g>' + text(80, 150, title, col, 14, 800) + text(80, 167, sub, MUTED, 12, 500)
    return fig(160, 172, s)


def d_setup(short=False):
    """Long (buy) setup; mirrored to draw the short (sell) setup."""
    H = 330
    F = (lambda y: H - y) if short else (lambda y: y)
    up = [(20, 300, ""), (90, 215, "H"), (140, 255, "HL"), (220, 172, ""), (270, 220, "HL"), (360, 110, "HH"), (432, 168, "")]
    col = R if short else G
    s = line(150, F(172), 630, F(172), B, 2, "8 5")
    s += text(156, F(172) + (18 if short else -8), "Resistance (old support)" if short else "Support (old resistance)", B, 12, 700, "start")
    s += zigzag(up, col, H, flip=short)
    # signal candle
    o, h, l, c = 168, 150, 194, 156
    s += candle(445, F(o), F(h), F(l), F(c), 20, col)
    s += text(436, F(l) + (-10 if short else 20), "Inverted hammer" if short else "Hammer", INK, 12, 700, "end")
    entry, sl = 146, 196
    target = entry - 2 * (sl - entry)
    s += rect(470, min(F(entry), F(target)), 160, abs(F(entry) - F(target)), "#16a34a", opacity=.14)
    s += rect(470, min(F(entry), F(sl)), 160, abs(F(entry) - F(sl)), "#dc2626", opacity=.14)
    s += line(470, F(entry), 630, F(entry), INK, 1.5)
    s += line(470, F(target), 630, F(target), G, 1.5)
    s += line(470, F(sl), 630, F(sl), R, 1.5)
    path = [(445, 158), (500, 120), (535, 138), (610, target + 4)]
    s += f'<polyline points="{" ".join(f"{x},{F(y)}" for x, y in path)}" fill="none" stroke="{col}" stroke-width="3" stroke-linejoin="round"/>'
    s += text(626, F(target) + (16 if short else -6), "TARGET · 2 × risk", G, 11, 800, "end")
    s += text(626, F(entry) + (-6 if short else 14), "ENTRY · below candle LOW" if short else "ENTRY · above candle HIGH", INK, 11, 800, "end")
    s += text(626, F(sl) + (-6 if short else 16), "STOP-LOSS · above HIGH" if short else "STOP-LOSS · below LOW", R, 11, 800, "end")
    title = "SHORT (SELL) SETUP" if short else "LONG (BUY) SETUP"
    s += text(20, 22, title, col, 14, 800, "start")
    return fig(640, H, s)


def d_ready_wait():
    def panel(ready):
        s = line(10, 120, 290, 120, B, 2, "8 5")
        if ready:
            pts = [(10, 40), (70, 80), (110, 60), (170, 112)]
            s += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="2.5"/>'
            s += candle(190, 112, 104, 136, 106, 14, G)
            s += text(240, 100, "AT the level", G, 12, 800)
            s += text(150, 170, "✓ READY — trade the break", G, 14, 800)
        else:
            pts = [(10, 70), (70, 30), (110, 60), (170, 40), (210, 62)]
            s += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="2.5"/>'
            s += line(230, 66, 230, 114, A, 2, "4 3") + text(238, 96, "gap", A, 12, 700, "start")
            s += text(150, 170, "⏳ WAIT — set an alert", A, 14, 800)
        return fig(300, 180, s)
    return f'<div class="fig-grid c2">{panel(True)}{panel(False)}</div>'

# --------------------------------------------------------------------------
# Lessons
# --------------------------------------------------------------------------

PARTS = [
    ("Part 1 · Market basics", "How the market works and who is in it", range(0, 5)),
    ("Part 2 · Mindset & charts", "Thinking like a trader and reading price", range(5, 7)),
    ("Part 3 · Price action", "Trend, levels and candle signals", range(7, 11)),
    ("Part 4 · The strategy", "Rules you can follow, test and repeat", range(11, 15)),
]

L = []  # each lesson: dict(slug, title, lead, mins, body, take, quiz)


def lesson(slug, title, lead, mins, body, take, quiz):
    L.append(dict(slug=slug, title=title, lead=lead, mins=mins, body=body, take=take, quiz=quiz))


lesson("what-is-the-stock-market", "What Is the Stock Market?",
       "Where stock markets began, and what you actually own when you buy a share.", 6,
       f"""
<h2>Where it all started</h2>
{cards([("b", "🌍 1600s · Amsterdam", "The Amsterdam Stock Exchange was the world's first. The Dutch East India Company was the first company to sell its shares to the public."),
        ("g", "🇮🇳 1875 · Bombay", "The Bombay Stock Exchange (BSE), Asia's oldest exchange, began with a group of brokers meeting under a banyan tree in Mumbai.")], 2)}
<p>This course follows a simple road map. We start with the <strong>basics</strong> (history, segments, activities, parties, brokers), then learn how to <strong>read price</strong>, and finish with a complete <strong>trading strategy</strong> you can test.</p>
{steps(["History", "Segments", "Activities", "Parties", "Brokers"])}

<h2>What is a share?</h2>
<p>Suppose a company needs ₹10 crore to grow. Instead of taking one big loan, it divides its ownership into many small pieces and sells them to the public. Each piece is a <strong>share</strong>. Together, these shares are called <strong>equity</strong>.</p>
{d_shares()}
{callout("good", "In simple words", "When you buy a share, you become a part-owner of that company. If the business grows and earns more, the value of your share can grow too. If the business struggles, the share price can fall.")}

<h2>Why do share prices move?</h2>
<p>A share's price is simply the last price at which a buyer and a seller agreed to trade. When more people want to buy than sell, price rises. When more people want to sell, price falls. News, company results, the economy and emotions such as fear and greed all change how many people want to buy or sell. You will see exactly how this works in Lesson 7.</p>
""",
       ["Stock markets began in Amsterdam in the 1600s. India's BSE (1875) is Asia's oldest exchange.",
        "A share is a small piece of ownership in a company. All shares together are called equity.",
        "Prices move because the balance between buyers and sellers keeps changing."],
       [("What do you become when you buy a share?", "A part-owner of the company, owning a small slice of its equity."),
        ("Which was Asia's first stock exchange, and when did it start?", "The Bombay Stock Exchange (BSE), in 1875.")])

lesson("market-segments", "Market Segments",
       "The market is like a mall with different shops. Each segment trades a different kind of product.", 5,
       f"""
<p>A <strong>segment</strong> is a section of the market where one type of product is traded. Indian exchanges have three main segments. Two more global markets, forex and crypto, are also widely traded.</p>
{table(["Segment", "What is traded", "Examples", "Timing (IST)"], [
    ["<b>Equity</b>", "Shares of companies", "Reliance, TCS, Tata Steel, Tata Power, Wipro and thousands more", "9:15 AM – 3:30 PM"],
    ["<b>Commodity (non-agri)</b>", "Metals and energy", "Gold, silver, aluminium, zinc, copper, crude oil, natural gas", "9:00 AM – 11:30 PM"],
    ["<b>Commodity (agri)</b>", "Farm products", "Jowar, bajra, haldi (turmeric), dhaniya (coriander)", "9:00 AM – 5:00 PM"],
    ["<b>Currency</b>", "Rupee vs other currencies", "USD-INR, GBP-INR, EUR-INR, JPY-INR", "9:00 AM – 5:00 PM"],
    ["<b>Forex</b> (global)", "Foreign currency pairs", "GBP-USD, EUR-USD", "24 hours × 5 days"],
    ["<b>Crypto</b> (global)", "Digital coins", "Bitcoin, Ethereum, Solana", "24 hours × 7 days"],
])}
{callout("info", "Easy way to remember", "<b>Equity</b> = companies. <b>Commodity</b> = things (gold, oil, crops). <b>Currency</b> = money of countries. Forex and crypto trade almost all the time; the Indian stock market does not.")}
{callout("warn", "Timings can change", "Exchanges occasionally adjust trading hours (for example, commodity hours shift with US daylight saving). Always check the current timings on the NSE, BSE or MCX website.")}
<p>This course focuses on the <strong>equity segment</strong>, but the chart-reading skills you learn work the same way in every segment.</p>
""",
       ["A segment is a section of the market for one type of product.",
        "Equity (shares), commodity (metals, energy, crops) and currency are the main Indian segments.",
        "Indian equity trades 9:15 AM to 3:30 PM on weekdays; forex and crypto trade almost non-stop."],
       [("In which segment would you trade gold?", "The commodity segment (non-agricultural)."),
        ("What are the equity market hours in India?", "9:15 AM to 3:30 PM, Monday to Friday.")])

lesson("investing-trading-hedging", "Investing, Trading & Hedging",
       "Three different reasons people use the market, and the type of analysis each one needs.", 7,
       f"""
{cards([("g", "Investing", "Long term (years). Buy good businesses and hold them. Uses <b>fundamental analysis</b>."),
        ("b", "Trading", "Short term (minutes to weeks). Earn from price moves. Uses <b>technical analysis</b>."),
        ("a", "Hedging", "Risk protection. Guard against a bad price move, like insurance.")], 3)}

<h2>Investing = fundamental analysis</h2>
<p>An investor studies the <em>business</em> behind the share, step by step:</p>
{steps(["Sector", "Business model", "Management", "Competitors", "Financials", "Valuation"])}
<p><strong>Example:</strong> choose a sector you believe will grow (automobile, green energy, AI, FMCG, pharma). Inside automobiles, compare the business models of companies such as Tata Motors, M&amp;M, TVS, Ather and Ola before deciding which one is worth owning.</p>

<h2>Trading = technical analysis</h2>
<p>A trader studies the <em>price chart</em>. This is the main subject of this course, and the lessons follow exactly this order:</p>
{steps(["Price", "Chart", "Candles", "Swing", "Trend", "Support / Resistance", "Breakout", "Retest", "Strategy", "Backtest", "Front test"])}
<h3>Types of trading, by holding time</h3>
{table(["Type", "How long you hold"], [
    ["Scalping", "A few minutes. Many quick trades inside one day."],
    ["Intraday", "Same day. Buy and sell before 3:30 PM."],
    ["BTST (Buy Today, Sell Tomorrow)", "1 – 2 days."],
    ["Swing", "A few days to a few weeks (sometimes longer)."],
])}

<h2>Hedging = protection</h2>
<p>A chips company sells a packet for ₹10. Roughly ₹3 goes on potatoes, ₹6 on packing, ads and other costs, and only about ₹0.80 is profit. If the price of potatoes suddenly jumps from ₹20/kg to ₹30/kg, the whole profit can disappear.</p>
<p>So the company signs a contract with farmers to buy potatoes at a fixed price (about ₹20–22/kg) for the next four years. Even if the market price goes to ₹30, the company is safe. Reducing risk like this is called <strong>hedging</strong>. In the stock market, traders and businesses hedge with instruments such as futures and options.</p>
""",
       ["Investing is long term and uses fundamental analysis of the business.",
        "Trading is short term and uses technical analysis of the price chart.",
        "Hedging reduces risk by locking in a price, like buying insurance."],
       [("Which analysis does a swing trader mainly use?", "Technical analysis: reading the price chart."),
        ("In the chips example, what risk was the company hedging?", "A rise in the price of potatoes, its main raw material.")])

lesson("market-participants", "Who's Who in the Market",
       "Who controls the market, who runs it, who connects you to it, and who trades in it.", 6,
       f"""
{steps(["SEBI", "Exchanges", "Brokers", "Traders & investors"], end=True)}
{table(["Party", "Role, in simple words", "Examples"], [
    ["<b>SEBI</b><br><small>Securities and Exchange Board of India</small>", "The police and referee of the market: regulation, supervision and protecting investors.", "—"],
    ["<b>Exchanges</b>", "The marketplace where buyers and sellers meet.", "NSE (1992), BSE (1875), MCX and NCDEX (commodities), MSEI"],
    ["<b>Brokers</b>", "The middleman. You cannot go to the exchange directly; you trade through a broker.", "Full-service and discount brokers (Lesson 5)"],
    ["<b>Retail traders</b>", "Ordinary individuals, or small groups of individuals.", "You and me"],
    ["<b>FIIs</b>", "Foreign institutional investors: big money from outside India.", "Global funds and banks from the USA, UK, Singapore, UAE, Japan"],
    ["<b>DIIs</b>", "Domestic institutional investors: big Indian institutions.", "Mutual funds, insurance companies, banks"],
    ["<b>Government</b>", "A participant and a policy maker.", "—"],
])}
{callout("info", "Why FIIs and DIIs matter", "Institutions move very large amounts of money. When they buy or sell heavily, whole sectors and indices can move. Their daily buy/sell figures are published by the exchanges and are watched closely by traders.")}

<h2>The BFSI sector</h2>
<p>BFSI stands for <strong>Banking, Financial Services and Insurance</strong>. It is one of the largest sectors in the Indian market.</p>
{table(["Group", "What they do", "Examples"], [
    ["Banking", "Accept deposits and give loans", "HDFC Bank, ICICI Bank, SBI, Axis Bank, Bank of Baroda, PNB"],
    ["NBFC – AMC", "Run mutual funds", "SBI MF, ICICI Prudential MF, Nippon India MF"],
    ["NBFC – Finance", "Give loans, but are not banks", "Bajaj Finance, Shriram Finance, Cholamandalam, Muthoot Finance"],
    ["Insurance", "Life and general insurance", "LIC, SBI Life, Bajaj, Tata AIA"],
])}
<p><small>NBFC = Non-Banking Financial Company. AMC = Asset Management Company.</small></p>
""",
       ["SEBI regulates; exchanges host the trading; brokers connect you; traders and investors trade.",
        "Big institutions (FIIs and DIIs) can move the market with large buying or selling.",
        "BFSI = Banking, Financial Services and Insurance, a major sector of the market."],
       [("Who is the market regulator in India?", "SEBI, the Securities and Exchange Board of India."),
        ("Can you place an order directly with the NSE?", "No. Retail traders must go through a registered broker.")])

lesson("brokers-and-demat", "Brokers & Demat Account",
       "Your gateway to the market: choosing a broker and understanding where your shares are kept.", 5,
       f"""
<p>A broker does two jobs: it <strong>maintains your demat account</strong>, and it <strong>sends your buy and sell orders</strong> to the exchange.</p>
{table(["", "Full-service broker", "Discount broker"], [
    ["<b>Examples</b>", "Motilal Oswal, ICICI Direct, Sharekhan, IIFL, Anand Rathi", "Zerodha, Upstox, Groww, Angel One, 5paisa"],
    ["<b>Brokerage</b>", "A percentage of the trade value", "Flat fee, often about ₹20 per order"],
    ["<b>Service</b>", "Dedicated relationship manager", "Self-service"],
    ["<b>Products</b>", "Research, advice, mutual funds, PMS", "Mostly just the trading platform"],
    ["<b>Tools</b>", "Desktop terminal, web and mobile app", "Website and mobile app"],
])}

<h2>How your money and shares flow</h2>
{steps(["Bank account (money)", "Trading account (via broker)", "Demat account (holds shares)"], "green")}
{callout("good", "In simple words", "Your bank account keeps your money. Your demat account keeps your shares in electronic form, like a locker for shares. The trading account is the link that lets you buy and sell.")}
{callout("warn", "Costs add up", "Besides brokerage, every trade carries taxes and fees such as STT, exchange charges, GST and stamp duty. For frequent traders these costs matter, so check your broker's charges page before you start.")}
""",
       ["A broker holds your demat account and sends your orders to the exchange.",
        "Full-service brokers offer advice and service; discount brokers offer low, flat fees.",
        "Money sits in your bank account; shares sit in your demat account."],
       [("What does a demat account hold?", "Your shares, in electronic form."),
        ("What is the main advantage of a discount broker?", "Low, fixed brokerage, typically around ₹20 per order.")])

lesson("trading-mindset", "The Trading Mindset",
       "Why risk management and psychology matter far more than chart reading.", 8,
       f"""
<div class="bars">
  <div class="bar"><span>Technical analysis</span><div class="track"><div class="fill" style="width:10%;background:{B}">10%</div></div></div>
  <div class="bar"><span>Risk management + psychology</span><div class="track"><div class="fill" style="width:90%;background:{G}">90%</div></div></div>
</div>
<p>Reading charts is important, but it is only a small part of success. How much you risk, how quickly you cut losses, and how calmly you follow your rules decide whether you make money.</p>

<h2>The 4-step process</h2>
{cards([("b", "1 · Strategy", "Fixed, written rules."), ("b", "2 · Backtest", "Test the rules on old charts."),
        ("b", "3 · Edge", "Proof that the rules work over many trades."), ("g", "4 · Execution", "Follow the rules exactly, live.")], 4)}
<p>Strategy, backtesting and finding your edge are preparation. Execution is the smallest step, but you must follow your rules exactly.</p>

<h2>Big profit, small loss</h2>
<p>You do not need to win every trade. You need your wins to be <strong>bigger</strong> than your losses. Here is the example used in class, with a risk-to-reward ratio of 1 : 2:</p>
{table(["Capital", "Risk per trade (2%)", "Reward per trade (4%)", "Trades", "Wins / losses"], [
    ["₹1,00,000", "₹2,000", "₹4,000", "500", "200 wins / 300 losses"]])}
<div class="bars">
  <div class="bar"><span>200 wins × ₹4,000</span><div class="track"><div class="fill" style="width:100%;background:{G}">+ ₹8,00,000</div></div></div>
  <div class="bar"><span>300 losses × ₹2,000</span><div class="track"><div class="fill" style="width:75%;background:{R}">− ₹6,00,000</div></div></div>
  <div class="bar"><span><b>Net result</b></span><div class="track"><div class="fill" style="width:25%;background:{INK}">+ ₹2,00,000</div></div></div>
</div>
{callout("good", "The magic of risk : reward", "You won only 40% of the trades (and lost 60%!) and still made ₹2,00,000, because each win was twice the size of each loss. With 1 : 2, you break even at about a 34% win rate.")}
<p><small>This example ignores brokerage, taxes and slippage, which reduce real-world results.</small></p>

<h2>The danger of discretion</h2>
<p>Discretion means breaking your own rules in the middle of a plan. Watch what happens:</p>
{table(["Trade", "What happened", "Result", "Running total"], [
    ["1, 2, 3", "Rules followed", "+₹2,000 each", "+₹6,000"],
    ["4", "Over-confident, took a bigger size", "−₹2,000", "+₹4,000"],
    ["5", "Loss", "−₹2,000", "+₹2,000"],
    ["6", "Doubled the size to “recover”", "−₹3,000", "−₹1,000"],
], {(0, 2): "pos", (0, 3): "pos", (1, 2): "neg", (2, 2): "neg", (3, 2): "neg", (3, 3): "neg"})}
{callout("bad", "Two enemies", "<b>Over-confidence</b> and <b>discretion</b>. Keep the same risk on every trade. Your risk is the loss you have already accepted before you enter.")}
{callout("warn", "A sobering fact", "SEBI studies have found that about 9 out of 10 individual traders in futures and options lose money. Discipline and small, fixed risk are what keep you in the game.")}
""",
       ["Success is about 10% chart reading and 90% risk management and psychology.",
        "With a 1 : 2 risk-to-reward, you can lose most trades and still be profitable.",
        "Risk the same fixed amount every trade. Avoid over-confidence and changing rules mid-way."],
       [("With capital ₹1,00,000 and 2% risk, how much can you lose on one trade?", "₹2,000."),
        ("Why is doubling your size after a loss dangerous?", "It breaks your fixed-risk rule. One more loss becomes much bigger and can wipe out earlier profits.")])

lesson("price-charts-candles", "Price, Charts & Candles",
       "How a price is formed, and the three ways to draw it.", 8,
       f"""
<h2>How is a price made?</h2>
<p>Buyers want to buy cheap and sellers want to sell high. A trade only happens at a price where both agree. The list of waiting buy and sell orders is called <strong>market depth</strong>.</p>
{table(["Buyers (bid)", "Sellers (ask)"], [["₹500", "₹505"], ["₹495", "₹510"], ["₹490", "₹1,000 (too high, nobody will buy)"]])}
<p>Here trades happen around ₹500–505. If buyers become eager and pay ₹505, the price moves up. If sellers become scared and accept ₹495, the price moves down. That moving price is what we chart.</p>

<h2>Three ways to show price</h2>
<ol>
<li><strong>Table</strong>: just numbers (Day 10: 700, Day 11: 710, Day 12: 720…). Hard to read.</li>
<li><strong>Line chart</strong>: joins only the closing prices.</li>
<li><strong>Candlestick chart</strong>: shows Open, High, Low and Close (OHLC) for every period. This is what traders use.</li>
</ol>
{d_line_vs_candle()}

<h2>Reading one candle</h2>
{d_candle_anatomy()}
{callout("info", "Remember", "<b style='color:#16a34a'>Green</b> = price closed higher than it opened (buyers won). <b style='color:#dc2626'>Red</b> = price closed lower than it opened (sellers won). The thin wicks show how far price travelled before coming back.")}
<p>Each candle can represent any time period: 1 minute, 15 minutes, 1 hour, 1 day. This is called the <strong>timeframe</strong>. The practice examples in this course mostly use the 1-hour chart.</p>

<h2>Volatility: how “jumpy” a stock is</h2>
{d_volatility()}
""",
       ["A trade happens only where a buyer and a seller agree. Eager buyers push price up, scared sellers push it down.",
        "Candles show Open, High, Low and Close; line charts show only the close.",
        "Green candle: close above open. Red candle: close below open. Wicks mark the high and low."],
       [("What do the tips of the wicks show?", "The highest and lowest prices of that period."),
        ("A candle opened at ₹200 and closed at ₹190. What colour is it?", "Red (bearish): it closed below where it opened.")])

lesson("swings-and-trend", "Swings & Trend",
       "Price never moves in a straight line. It moves in waves, and those waves reveal the trend.", 7,
       f"""
<p>Every up-wave ends at a <strong>swing high</strong> and every down-wave ends at a <strong>swing low</strong>. We compare each new high and low with the previous one:</p>
{table(["Label", "Meaning", "Tells us"], [
    ["<b style='color:#16a34a'>HH</b> · Higher High", "New high is above the previous high", "Buyers are strong"],
    ["<b style='color:#16a34a'>HL</b> · Higher Low", "New low is above the previous low", "Buyers are strong"],
    ["<b style='color:#dc2626'>LH</b> · Lower High", "New high is below the previous high", "Sellers are strong"],
    ["<b style='color:#dc2626'>LL</b> · Lower Low", "New low is below the previous low", "Sellers are strong"],
    ["<b style='color:#2563eb'>EH / EL</b> · Equal High / Low", "About the same level as before", "Balance, sideways market"],
])}

<h2>The three trends</h2>
{d_trends()}
{callout("good", "Golden rule", "Trade with the trend. In an uptrend look only for BUY (long) trades. In a downtrend look only for SELL (short) trades. In a sideways market be careful, because there is no clear direction.")}

<h2>How to practise</h2>
<p>Open any 1-hour chart. Starting from the left, mark every swing as H, L, HH, HL, LH, LL, EH or EL. Then ask: which labels appear most in the last part of the chart? That is the current trend. Do this on 10 different stocks and it will quickly become second nature.</p>
""",
       ["Swings are the waves of price; each ends at a swing high or swing low.",
        "Uptrend = higher highs + higher lows. Downtrend = lower highs + lower lows. Sideways = equal highs and lows.",
        "Trade in the direction of the trend."],
       [("A chart shows HH, HL, HH, HL. What is the trend?", "An uptrend."),
        ("Which trades should you look for in a downtrend?", "Only short (sell) trades.")])

lesson("change-in-trend", "Change in Trend",
       "How to spot when a trend is turning, without reacting to a single candle.", 5,
       f"""
<div class="fig-grid c2">{d_change(False)}{d_change(True)}</div>
<h2>Steps to confirm a change</h2>
<ol>
<li><strong>Uptrend ending:</strong> price fails to make a new HH and makes a <b style="color:#dc2626">LH</b> instead, then breaks below the last <b style="color:#16a34a">HL</b> to make a <b style="color:#dc2626">LL</b>. Now the trend is DOWN.</li>
<li><strong>Downtrend ending:</strong> price fails to make a new LL and makes a <b style="color:#16a34a">HL</b> instead, then breaks above the last <b style="color:#dc2626">LH</b> to make a <b style="color:#16a34a">HH</b>. Now the trend is UP.</li>
<li>The circled point is the <strong>point of confirmation</strong>: the first new LL (or HH) after the break.</li>
</ol>
{callout("warn", "Be patient", "One red candle does not end an uptrend. Wait for the structure to change (LH followed by LL, or HL followed by HH) before you change your view.")}
""",
       ["An uptrend ends when price makes a lower high and then breaks the last higher low.",
        "A downtrend ends when price makes a higher low and then breaks the last lower high.",
        "Wait for the structure to confirm. A single candle is not a trend change."],
       [("An uptrend makes a lower high. Has the trend changed yet?", "Not yet. It is a warning. The change is confirmed when price breaks below the last higher low."),
        ("What confirms a new uptrend?", "A higher low, followed by a break above the last lower high (a new higher high).")])

lesson("support-resistance", "Support, Resistance, Breakout & Retest",
       "The floors and ceilings of price, and the best place to enter a trade.", 7,
       f"""
{d_sr()}
<p><strong>Support</strong> is a price where a fall stopped before, because buyers stepped in. <strong>Resistance</strong> is a price where a rise stopped before, because sellers stepped in. The more often a level is touched, the stronger it is.</p>

<h2>Breakout, breakdown and retest</h2>
<div class="fig-grid c2">{d_breakout(False)}{d_breakout(True)}</div>
{table(["Word", "Meaning"], [
    ["<b>Breakout</b>", "Price closes above resistance."],
    ["<b>Breakdown</b>", "Price closes below support."],
    ["<b>Retest</b>", "After breaking a level, price comes back to test it. Old resistance now acts as support (and old support as resistance). <b>This is our favourite place to enter.</b>"],
])}
{callout("info", "How to draw levels", "Look to the left of the chart. Draw horizontal lines where price turned several times (swing highs and swing lows). Fewer, stronger lines are better than many weak ones.")}
""",
       ["Support is a floor where buyers stop a fall; resistance is a ceiling where sellers stop a rise.",
        "A breakout closes above resistance; a breakdown closes below support.",
        "After a break, old resistance becomes support (and vice versa). The retest is the best entry zone."],
       [("Price breaks above ₹500 resistance, then falls back to ₹500. What is this called?", "A retest. ₹500 should now act as support."),
        ("Where do you draw support and resistance lines?", "At prices where the chart has turned several times before, looking to the left.")])

lesson("candlestick-patterns", "Candlestick Patterns",
       "The eight price-action signals we wait for at support or resistance.", 8,
       f"""
<p>A candlestick pattern shows who won the fight between buyers and sellers at a key level. We use <strong>8 patterns in 3 groups</strong>.</p>
<h3 style="color:#16a34a">Bullish · use at support in an uptrend</h3>
<div class="fig-grid c4">{pattern("hammer")}{pattern("bull_engulf")}{pattern("bull_maru")}</div>
<h3 style="color:#dc2626">Bearish · use at resistance in a downtrend</h3>
<div class="fig-grid c4">{pattern("inv_hammer")}{pattern("bear_engulf")}{pattern("bear_maru")}</div>
<h3 style="color:#2563eb">Neutral · direction comes from the trend</h3>
<div class="fig-grid c4">{pattern("doji")}{pattern("mother_baby")}</div>

{table(["Group", "Pattern", "What it means", "Use at"], [
    ["Bullish", "<b>Hammer</b>", "Sellers pushed price down, but buyers pushed it back up: long lower wick.", "Support"],
    ["Bullish", "<b>Bullish Engulfing</b>", "A big green candle completely covers the previous red one: buyers took control.", "Support"],
    ["Bullish", "<b>Bullish Marubozu</b>", "Full green body with no wicks: buyers controlled the whole candle.", "Support"],
    ["Bearish", "<b>Inverted Hammer</b>", "Buyers pushed up, but sellers pushed it back down: long upper wick.", "Resistance"],
    ["Bearish", "<b>Bearish Engulfing</b>", "A big red candle completely covers the previous green one: sellers took control.", "Resistance"],
    ["Bearish", "<b>Bearish Marubozu</b>", "Full red body with no wicks: sellers controlled the whole candle.", "Resistance"],
    ["Neutral", "<b>Doji</b>", "Open ≈ close. Nobody won; the market is deciding.", "Both"],
    ["Neutral", "<b>Mother Baby</b>", "A small candle (baby) sits fully inside the previous big candle (mother). Price is resting.", "Both"],
])}
{callout("info", "Neutral candles take the trend's direction", "A doji or mother baby at support in an uptrend is treated as a buy signal. At resistance in a downtrend, it is treated as a sell signal.")}
{callout("warn", "A note on names", "Many books call a long-upper-wick candle at the top of a move a <b>shooting star</b>, and reserve “inverted hammer” for the same shape at the bottom. In this course it is used at resistance, as a bearish signal.")}
""",
       ["Bullish signals: hammer, bullish engulfing, bullish marubozu. Use them at support in an uptrend.",
        "Bearish signals: inverted hammer, bearish engulfing, bearish marubozu. Use them at resistance in a downtrend.",
        "Neutral signals (doji, mother baby) take their direction from the trend."],
       [("What does a long lower wick on a hammer tell you?", "Sellers pushed price down, but buyers pushed it back up: buyers are stepping in."),
        ("A doji forms at support in an uptrend. How do you treat it?", "As a buy signal, because neutral candles take the trend's direction.")])

lesson("the-strategy", "The Strategy: 4 Conditions",
       "Everything so far, combined into one simple rule set with an exact entry, stop-loss and target.", 9,
       f"""
{cards([("b", "1 · Trend", "Direction is compulsory."), ("b", "2 · Retest", "On support or resistance."),
        ("b", "3 · Price action", "A signal candle forms."), ("b", "4 · Break", "Price breaks the candle's high or low.")], 4)}
<p><strong>All four conditions must be true.</strong> If even one is missing, there is no trade.</p>
<h3 style="color:#16a34a">Long (buy) rule</h3>
{steps(["Uptrend", "Retest on SUPPORT", "Bullish or neutral candle", "HIGH break", "BUY"], "green", True)}
<h3 style="color:#dc2626">Short (sell) rule</h3>
{steps(["Downtrend", "Retest on RESISTANCE", "Bearish or neutral candle", "LOW break", "SELL"], "red", True)}

{d_setup(False)}
{d_setup(True)}

<h2>Entry, stop-loss and target</h2>
{table(["", "Long (buy)", "Short (sell)"], [
    ["<b>Entry</b>", "1 tick above the signal candle's HIGH. Example: high = ₹100 → entry ₹101 (or the next tick).", "1 tick below the signal candle's LOW."],
    ["<b>Stop-loss</b>", "Below the signal candle's LOW.", "Above the signal candle's HIGH."],
    ["<b>Target</b>", "At least 2 × the risk (1 : 2).", "At least 2 × the risk (1 : 2)."],
])}
{callout("good", "The break is the trigger", "Spotting the candle is not the trade. Wait for price to actually break the candle's high (long) or low (short). That break confirms the move has started. If it never breaks, you never enter, and you lose nothing.")}
<h3>Worked example</h3>
<p>A hammer forms at support with a high of ₹250 and a low of ₹244. Entry = ₹250.05, stop-loss = ₹243.95, so the risk is about ₹6.10 per share. Target = entry + 2 × risk ≈ ₹262.25. With ₹2,000 maximum risk you can buy 2,000 ÷ 6.10 ≈ <strong>327 shares</strong>. The <a href="../tools/index.html#calculator">position-size calculator</a> does this for you.</p>
{callout("info", "On TradingView", "Use the <b>Long Position</b> and <b>Short Position</b> drawing tools. They draw exactly these two boxes: green for the target zone and red for the stop-loss zone, and they show the risk-to-reward ratio.")}
""",
       ["Four conditions: trend, retest of support/resistance, signal candle, high/low break. All four are required.",
        "Long: enter above the signal candle's high, stop below its low. Short: the mirror image.",
        "Target at least 2 × the risk, and size the position so the loss equals your fixed risk."],
       [("You see a hammer at support in a DOWNtrend. Do you buy?", "No. Trend direction is compulsory; a downtrend allows only short trades."),
        ("Signal candle high ₹100, low ₹96. Where are entry, stop and target for a long?", "Entry about ₹100.05, stop about ₹95.95, risk ≈ ₹4.10, target ≈ ₹108.25 (2 × risk above entry).")])

lesson("forecasting-the-trade", "Forecasting: Ready or Wait?",
       "Sort every setup into one of two buckets before you place anything.", 4,
       f"""
<p>Most of trading is patience. Before placing any order, scan the chart and put each setup into one of two buckets.</p>
{d_ready_wait()}
{cards([("g", "✓ Ready to trade", "Price has already reached the level and a signal candle is forming. Take the trade on the break."),
        ("a", "⏳ Wait for level", "Price is still away from the level. No trade. Set a price alert and wait for it to come back.")], 2)}
<h2>The simple rule</h2>
{steps(["Price AT the level", "Signal candle", "READY: trade the break"], "green", True)}
{steps(["Price AWAY from the level", "WAIT: set an alert, do nothing"], "", True)}
{callout("info", "Why forecast first?", "It stops the two most common beginner mistakes: entering early, before price reaches support or resistance, and chasing a move that has already run.")}
{callout("warn", "One line to remember", "If you have to ask “is it at the level yet?”, the answer is <b>wait</b>.")}
""",
       ["Ready = price is at the level and a signal candle has formed. Trade the break.",
        "Wait = price is away from the level. Set an alert and do nothing.",
        "Forecasting prevents entering too early and chasing moves."],
       [("Price is 3% above support in an uptrend. Ready or wait?", "Wait. Set an alert at support."),
        ("What two mistakes does forecasting prevent?", "Entering before price reaches the level, and chasing a move that has already happened.")])

lesson("practice-examples", "Practice Examples",
       "Real setups marked during class and homework, and the lessons they teach.", 7,
       f"""
<p>Every example below follows the same four conditions. Green box = target zone, red box = stop-loss zone, blue lines = support and resistance. All examples are on the 1-hour chart. Prices are approximate.</p>

<h2>Long (buy) examples</h2>
{table(["Stock", "Setup", "Signal", "Result"], [
    ["Aegis Logistics", "Uptrend → retest support", "Hammer → high break", "Target hit"],
    ["HDFC Bank", "Uptrend → pull-back to ~₹714–720 support", "Hammer → high break", "Rose to ~₹749"],
    ["Axis Bank", "New uptrend after a sharp fall → retest ~₹1,200", "Hammer → high break", "Rose to ~₹1,260"],
    ["GNFC", "Uptrend → support", "Bullish engulfing, later a hammer", "Two longs worked"],
    ["ITC", "Uptrend → support", "Bullish engulfing → high break", "Target hit"],
    ["Adani Enterprises", "Uptrend → retest support", "Hammer → high break", "First trade hit stop-loss; a later setup hit target"],
], {(5, 3): "neg"})}

<h2>Short (sell) examples</h2>
{table(["Stock", "Setup", "Signal", "Result"], [
    ["CDSL", "Downtrend → retest resistance", "Bearish engulfing → low break", "Fell ~₹60"],
    ["ICICI Bank", "Downtrend → retest resistance", "Inverted hammer → low break", "~₹1,400 → ~₹1,350"],
    ["SBI", "One strong downtrend", "Inverted hammer, mother baby, bearish engulfing, mother baby", "Four separate shorts"],
    ["JSW Energy", "Downtrend → retest resistance", "Mother baby → low break", "~₹545 → ~₹515"],
    ["HCL Tech", "Downtrend → resistance", "Neutral candle → low break", "Worked: neutral candles follow the trend"],
    ["Infosys, ONGC, Titan, Hindalco, AU Bank", "Downtrend → resistance", "Mother baby, doji, bearish engulfing", "Repeated shorts in each trend"],
    ["Mphasis", "Downtrend → resistance", "Mother baby; later bearish engulfing", "First hit stop-loss; second hit target"],
], {(6, 3): "neg"})}

{callout("info", "A strong trend gives many chances", "In SBI's downtrend there were four separate short setups, each at a resistance retest followed by a low break. You do not need to catch the first move.")}
{callout("warn", "Not every trade wins", "Adani Enterprises and Mphasis both hit stop-loss on one trade. That is normal. With a 1 : 2 risk-to-reward you can lose more trades than you win and still make money (Lesson 6).")}

<h2>Your homework</h2>
<ol>
<li>Pick 10 liquid stocks (for example, large banks and IT companies).</li>
<li>For each one, open the 1-hour, 15-minute and daily charts.</li>
<li>Mark the current trend, draw support and resistance, and look for a retest.</li>
<li>Identify any bullish, bearish or neutral signal candles at those levels.</li>
<li>Record every setup in a journal: entry, stop-loss, target and result. This is your <strong>backtest</strong>.</li>
<li>After 50+ backtested trades with a positive result, <strong>front test</strong> with very small size.</li>
</ol>
""",
       ["The same four conditions produced longs in uptrends and shorts in downtrends across many stocks.",
        "Strong trends offer several entries; you do not need the first one.",
        "Losing trades are part of the plan. Journal every trade, then backtest before risking real money."],
       [("What should you do before trading a strategy with real money?", "Backtest it on old charts, then front test with very small size."),
        ("Two of the example trades hit stop-loss. Does that mean the strategy failed?", "No. With 1 : 2 risk-to-reward, losses are expected; what matters is the result over many trades.")])

lesson("checklist-and-glossary", "Final Checklist & Glossary",
       "Keep this page next to your screen.", 5,
       f"""
<h2>Before every trade</h2>
<ul class="checklist">
<li><b>Trend:</b> is it an uptrend (HH, HL) or downtrend (LH, LL)? If sideways, skip.</li>
<li><b>Level:</b> have I drawn support and resistance from the left side of the chart?</li>
<li><b>Retest:</b> has price come back to the level? (Uptrend → support, downtrend → resistance.)</li>
<li><b>Candle:</b> is there a bullish, bearish or neutral signal at that level?</li>
<li><b>Ready or wait:</b> is price actually AT the level?</li>
<li><b>Break:</b> wait for the candle's HIGH break (long) or LOW break (short).</li>
<li><b>Stop-loss:</b> placed beyond the candle's low (long) or high (short)?</li>
<li><b>Target:</b> at least 2 × the risk?</li>
<li><b>Risk:</b> am I risking the same fixed amount (for example, 2% of capital)? No over-confidence, no discretion.</li>
</ul>

<h2>Glossary</h2>
<dl class="glossary">
<dt>Share / Equity</dt><dd>A small part of a company's ownership.</dd>
<dt>Segment</dt><dd>A section of the market: equity, commodity or currency.</dd>
<dt>SEBI</dt><dd>India's market regulator: regulation, supervision, investor protection.</dd>
<dt>Broker</dt><dd>The middleman who sends your orders to the exchange.</dd>
<dt>Demat account</dt><dd>An electronic locker that holds your shares.</dd>
<dt>FII / DII</dt><dd>Large foreign / domestic institutions that invest in the market.</dd>
<dt>OHLC</dt><dd>Open, High, Low, Close: the four prices inside one candle.</dd>
<dt>Timeframe</dt><dd>The period each candle represents (1 min, 15 min, 1 hour, 1 day).</dd>
<dt>Swing</dt><dd>One wave of price, up to a high or down to a low.</dd>
<dt>HH / HL / LH / LL</dt><dd>Higher high, higher low, lower high, lower low.</dd>
<dt>Support / Resistance</dt><dd>A floor / ceiling where price has turned before.</dd>
<dt>Breakout / Breakdown</dt><dd>Price closes above resistance / below support.</dd>
<dt>Retest</dt><dd>Price comes back to a broken level to test it again.</dd>
<dt>Long / Short</dt><dd>Buy first to profit from a rise / sell first to profit from a fall.</dd>
<dt>Stop-loss</dt><dd>The price where you exit to keep a loss small.</dd>
<dt>Risk : Reward</dt><dd>How much you can lose vs. how much you can gain (we use 1 : 2).</dd>
<dt>Backtesting</dt><dd>Testing a strategy on past charts.</dd>
<dt>Front testing</dt><dd>Testing a strategy live with very small money.</dd>
<dt>Hedging</dt><dd>Protecting yourself from a bad price move.</dd>
<dt>Volatility</dt><dd>How much and how fast a price moves up and down.</dd>
</dl>
{callout("good", "You've finished the course", "Next: try the <a href='../tools/index.html'>AI insight tool and position-size calculator</a>, then start your backtesting journal.")}
""",
       ["Run the checklist before every trade. If any box is unticked, there is no trade.",
        "Keep risk fixed and small. Let the 1 : 2 risk-to-reward do the work.",
        "Backtest, then front test, before committing real capital."],
       [("What is the first item on the checklist?", "Trend. If the market is sideways, skip the trade."),
        ("What is front testing?", "Testing your strategy on live charts with very small money, after a successful backtest.")])

for i, x in enumerate(L):
    x["n"] = i + 1
    x["file"] = f"{i + 1:02d}-{x['slug']}.html"

# --------------------------------------------------------------------------
# Page templates
# --------------------------------------------------------------------------

LOGO = ('<span class="logo"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#4ade80" '
        'stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><polyline points="3 17 9 11 13 15 21 7"/>'
        '<polyline points="15 7 21 7 21 13"/></svg></span>')
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Crect width='24' height='24' rx='6' fill='%230b1f3a'/%3E"
           "%3Cpolyline points='4 16 9 11 13 14 20 7' fill='none' stroke='%234ade80' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E")
DISCLAIMER = ("For education only. Nothing on this site is investment advice or a recommendation to buy or sell any security. "
              "Trading involves risk of loss. Consult a SEBI-registered adviser before investing.")


def page(title, desc, body, base, active=""):
    def nav(href, label, key):
        cls = ' class="active"' if key == active else ""
        return f'<a href="{base}{href}"{cls}>{label}</a>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:type" content="website">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{base}assets/style.css">
</head>
<body>
<header class="topbar"><div class="wrap">
  <a class="brand" href="{base}index.html">{LOGO}StockMarket <span class="ai">AI</span></a>
  <nav class="nav">{nav("index.html", "Home", "home")}{nav("learn/index.html", "Course", "learn")}{nav("tools/index.html", "Tools", "tools")}<a class="cta" href="{base}learn/{L[0]['file']}">Start learning</a></nav>
</div></header>
{body}
<footer class="site"><div class="wrap">
  <div><b style="color:#0f172a">StockMarket AI</b><br>Free stock market lessons for beginners.</div>
  <p class="disc">{DISCLAIMER}</p>
</div></footer>
<script src="{base}assets/site.js"></script>
</body>
</html>
"""


def curriculum(base):
    out = []
    for title, sub, rng in PARTS:
        items = "".join(
            f'<li data-lesson="{L[i]["slug"]}"><a href="{base}{L[i]["file"]}"><span class="num">{L[i]["n"]}</span>'
            f'{L[i]["title"]}<span class="mins">{L[i]["mins"]} min</span></a></li>' for i in rng)
        out.append(f'<div class="part"><h3>{title}</h3><div class="part-sub">{sub}</div><ol>{items}</ol></div>')
    return '<div class="parts">' + "".join(out) + "</div>"


def sidebar(cur):
    out = []
    for title, _, rng in PARTS:
        out.append(f"<h4>{title}</h4>")
        for i in rng:
            x = L[i]
            cls = ' class="current"' if x is cur else ""
            out.append(f'<a href="{x["file"]}"{cls} data-lesson="{x["slug"]}"><span class="num">{x["n"]}</span>{x["title"]}</a>')
    return '<aside class="sidebar">' + "".join(out) + "</aside>"


def build_lesson(x):
    n, total = x["n"], len(L)
    prev_ = L[n - 2] if n > 1 else None
    next_ = L[n] if n < total else None
    take = "".join(f"<li>{t}</li>" for t in x["take"])
    quiz = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in x["quiz"])
    pager = ""
    if prev_:
        pager += f'<a class="prev" href="{prev_["file"]}"><small>← Previous</small><b>{prev_["title"]}</b></a>'
    if next_:
        pager += f'<a class="next" href="{next_["file"]}"><small>Next lesson →</small><b>{next_["title"]}</b></a>'
    else:
        pager += '<a class="next" href="../tools/index.html"><small>Put it to work →</small><b>Tools</b></a>'
    body = f"""
<div class="layout">
{sidebar(x)}
<main class="lesson">
  <button class="btn btn-outline sidebar-toggle">☰ All lessons</button>
  <div class="crumbs" style="margin-top:14px"><a href="index.html">Course</a> / Lesson {n}</div>
  <div class="meta"><span class="pill">Lesson {n} of {total}</span><span>{x["mins"]} min read</span></div>
  <h1>{x["title"]}</h1>
  <p class="lead">{x["lead"]}</p>
  <div class="progress"><i style="width:{round(n / total * 100)}%"></i></div>
  {x["body"]}
  <div class="takeaways"><h3>Key takeaways</h3><ul>{take}</ul></div>
  <div class="quiz"><h3>Check yourself</h3>{quiz}</div>
  <div class="complete-row"><button id="mark-done" class="btn btn-done" data-slug="{x["slug"]}">Mark lesson as complete</button></div>
  <nav class="pager">{pager}</nav>
</main>
</div>"""
    return page(f"{x['title']} · Lesson {n} · {SITE}", x["lead"], body, "../", "learn")


def build_course():
    total_min = sum(x["mins"] for x in L)
    body = f"""
<section class="block"><div class="wrap">
  <div class="section-head"><div class="eyebrow">The course</div>
  <h2>Stock market basics &amp; price-action trading</h2>
  <p>{len(L)} short lessons, about {round(total_min / 60, 1)} hours in total. Work through them in order: each one builds on the last.
  You have completed <b id="done-count">0</b> of {len(L)}.</p></div>
  {curriculum("")}
</div></section>"""
    return page(f"Course · {SITE}", "A free, lesson-by-lesson stock market course for beginners.", body, "../", "learn")


def build_home():
    total_min = sum(x["mins"] for x in L)
    hero_chart = zigzag(UP, "#4ade80", width=3.5).replace(f'fill="{INK}"', 'fill="#e2e8f0"')
    body = f"""
<section class="hero"><div class="wrap">
  <div>
    <div class="eyebrow">Free course · {len(L)} lessons</div>
    <h1>Learn the stock market, one lesson at a time.</h1>
    <p class="lead">From “what is a share?” to a complete, rule-based price-action strategy. Plain English, clear diagrams and a quick self-check at the end of every lesson.</p>
    <div class="actions">
      <a class="btn btn-primary" href="learn/{L[0]['file']}">Start Lesson 1 →</a>
      <a class="btn btn-ghost" href="tools/index.html">Try the AI tools</a>
    </div>
  </div>
  <div class="hero-card"><svg viewBox="0 0 300 220" role="img" aria-label="An uptrend: higher highs and higher lows">{hero_chart}
    <text x="150" y="214" fill="#94a3b8" font-size="12" font-weight="600" text-anchor="middle">Higher highs + higher lows = uptrend</text></svg></div>
</div></section>

<div class="wrap"><div class="stats">
  <div class="stat"><b>{len(L)}</b><span>Step-by-step lessons</span></div>
  <div class="stat"><b>~{round(total_min / 60, 1)} hrs</b><span>Total reading time</span></div>
  <div class="stat"><b>8</b><span>Candlestick patterns</span></div>
  <div class="stat"><b>1</b><span>Complete strategy</span></div>
</div></div>

<section class="block"><div class="wrap">
  <div class="section-head"><div class="eyebrow">Curriculum</div><h2>What you'll learn</h2>
  <p>Four parts that take you from the basics to a strategy you can backtest. Your progress is saved in this browser.</p></div>
  {curriculum("learn/")}
</div></section>

<section class="block soft"><div class="wrap">
  <div class="section-head"><div class="eyebrow">Why this course</div><h2>Built for complete beginners</h2></div>
  <div class="features">
    <div class="feature"><div class="icon" style="background:#ecfdf3">📈</div><h3>Clear diagrams</h3><p>Every idea, from a single candle to a full trade setup, is drawn as a clean chart.</p></div>
    <div class="feature"><div class="icon" style="background:#eff6ff">🧭</div><h3>One simple strategy</h3><p>Trend, retest, signal candle, break. Four conditions with an exact entry, stop-loss and target.</p></div>
    <div class="feature"><div class="icon" style="background:#fffbeb">🛡️</div><h3>Risk first</h3><p>Learn why position sizing and discipline matter more than any indicator.</p></div>
  </div>
</div></section>

<section class="block"><div class="wrap">
  <div class="cta-band">
    <div><h2>Put the lessons to work</h2><p>Read trend signals with the AI insight demo, and size every trade with the risk calculator.</p></div>
    <a class="btn btn-primary" href="tools/index.html">Open the tools →</a>
  </div>
</div></section>"""
    return page(f"{SITE} · Learn the stock market, lesson by lesson",
                "A free, beginner-friendly stock market course: basics, charts, candlesticks, support and resistance, and a complete price-action strategy.",
                body, "", "home")


def build_tools():
    body = """
<section class="block"><div class="wrap">
  <div class="section-head"><div class="eyebrow">Tools</div><h2>Practice tools</h2>
  <p>Two small tools to go with the course. Both run entirely in your browser.</p></div>
  <div class="tool-grid">

  <div>
    <h3 style="margin-bottom:6px">🤖 AI trend insight <span class="pill" style="font-size:.75rem">Demo · simulated prices</span></h3>
    <p style="color:#64748b;margin-bottom:14px">Pick a stock and ask for an insight. It reads moving averages, RSI, momentum and volatility, then gives a Bullish, Bearish or Neutral view.</p>
    <div class="terminal">
      <div class="pane"><h3>Watchlist</h3><div id="watchlist"></div></div>
      <div class="pane">
        <div class="row"><h3 id="chart-title">Chart</h3><span id="chart-price"></span></div>
        <canvas id="chart" width="800" height="300"></canvas>
        <button id="analyze">🤖 Ask AI for insight</button>
        <div id="insight" class="insight hidden"></div>
      </div>
    </div>
  </div>

  <div id="calculator">
    <h3 style="margin-bottom:6px">🧮 Position-size calculator</h3>
    <p style="color:#64748b;margin-bottom:14px">Enter your capital, the % you are willing to risk, and the entry and stop-loss from your signal candle (Lesson 12). It tells you how many shares to buy and where your 1 : 2 target is.</p>
    <div class="calc">
      <div>
        <label for="c-side">Trade direction</label>
        <select id="c-side"><option value="long">Long (buy)</option><option value="short">Short (sell)</option></select>
        <div class="two">
          <div><label for="c-cap">Capital (₹)</label><input id="c-cap" type="number" value="100000" min="0"></div>
          <div><label for="c-risk">Risk per trade (%)</label><input id="c-risk" type="number" value="2" step="0.1" min="0"></div>
        </div>
        <div class="two">
          <div><label for="c-entry">Entry price (₹)</label><input id="c-entry" type="number" value="250.05" step="0.05"></div>
          <div><label for="c-stop">Stop-loss (₹)</label><input id="c-stop" type="number" value="243.95" step="0.05"></div>
        </div>
        <label for="c-rr">Reward : risk</label>
        <select id="c-rr"><option value="2">1 : 2 (course default)</option><option value="1.5">1 : 1.5</option><option value="3">1 : 3</option></select>
      </div>
      <div class="result" id="c-out"></div>
    </div>
  </div>

  </div>
</div></section>
<script src="../assets/analyzer.js"></script>
<script src="../assets/calculator.js"></script>"""
    return page(f"Tools · {SITE}", "AI trend insight demo and a position-size calculator for traders.", body, "../", "tools")


def main():
    (ROOT / "index.html").write_text(build_home(), encoding="utf-8")
    (ROOT / "learn" / "index.html").write_text(build_course(), encoding="utf-8")
    for x in L:
        (ROOT / "learn" / x["file"]).write_text(build_lesson(x), encoding="utf-8")
    (ROOT / "tools" / "index.html").write_text(build_tools(), encoding="utf-8")
    print(f"Built home, course, {len(L)} lessons and tools.")


if __name__ == "__main__":
    main()
