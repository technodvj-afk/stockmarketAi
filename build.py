#!/usr/bin/env python3
"""Builds the static site in three languages.

    python3 build.py

English is the default and lives at the site root; Hindi at /hi/ and Gujarati at /gu/.
Lesson text is in content/en.py, content/hi.py and content/gu.py; shared helpers and
diagrams are in sitekit.py. Every language must have the same lessons, in the same order.
"""
import importlib
import json
from html import escape
from pathlib import Path

import sitekit
from sitekit import zigzag, UP, INK

ROOT = Path(__file__).parent
SITE = "StockMarket AI"
LANGS = [("en", ""), ("hi", "hi/"), ("gu", "gu/")]   # code, folder
SWITCH_LABEL = {"en": "EN", "hi": "हिंदी", "gu": "ગુજરાતી"}
FONT = {"en": "", "hi": "&family=Noto+Sans+Devanagari:wght@400;500;600;700;800",
        "gu": "&family=Noto+Sans+Gujarati:wght@400;500;600;700;800"}

LOGO = ('<span class="logo"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#ffd84a" '
        'stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><polyline points="3 17 9 11 13 15 21 7"/>'
        '<polyline points="15 7 21 7 21 13"/></svg></span>')
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Crect width='24' height='24' rx='6' fill='%230b1f3a'/%3E"
           "%3Cpolyline points='4 16 9 11 13 14 20 7' fill='none' stroke='%23ffd84a' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E")


class Lang:
    """One language: its content module plus where its pages live."""

    def __init__(self, code, folder):
        self.code, self.folder = code, folder
        self.m = importlib.import_module(f"content.{code}")   # sets sitekit.S as it loads
        self.UI, self.JS, self.L, self.PARTS = self.m.UI, self.m.JS, self.m.L, self.m.PARTS
        for i, x in enumerate(self.L):
            x["n"] = i + 1
            x["file"] = f"{i + 1:02d}-{x['slug']}.html"


def page(lg, rel, title, desc, body, active="", extra_js=""):
    """rel: page path inside the language folder, e.g. 'learn/01-x.html'."""
    U = lg.UI
    depth = rel.count("/") + lg.folder.count("/")
    root = "../" * depth                       # to the site root (assets)
    base = "../" * rel.count("/")              # to this language's root

    def nav(href, label, key):
        cls = ' class="active"' if key == active else ""
        return f'<a href="{base}{href}"{cls}>{label}</a>'

    switch = "".join(
        f'<a href="{root}{folder}{rel}" hreflang="{c}" lang="{c}"{" class=on" if c == lg.code else ""}>{SWITCH_LABEL[c]}</a>'
        for c, folder in LANGS)
    alternates = "".join(f'<link rel="alternate" hreflang="{c}" href="{root}{folder}{rel}">' for c, folder in LANGS)
    return f"""<!DOCTYPE html>
<html lang="{lg.m.HTML_LANG}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:type" content="website">
{alternates}
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800{FONT[lg.code]}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/style.css">
</head>
<body>
<header class="topbar"><div class="wrap">
  <a class="brand" href="{base}index.html">{LOGO}StockMarket <span class="ai">AI</span></a>
  <nav class="nav">{nav("learn/index.html", U["nav_course"], "learn")}{nav("tools/index.html", U["nav_tools"], "tools")}{nav("tools/ipo.html", U["nav_ipo"], "ipo")}{nav("tools/mf.html", U["nav_mf"], "mf")}{nav("tools/planner.html", U["nav_pl"], "planner")}
    <span class="lang-switch" aria-label="Language">{switch}</span>
    <a class="cta" href="{base}learn/{lg.L[0]['file']}">{U["nav_start"]}</a></nav>
</div></header>
{body}
<footer class="site"><div class="wrap">
  <div><b style="color:#0f172a">StockMarket AI</b><br>{U["footer_tag"]}</div>
  <p class="disc">{U["disclaimer"]}</p>
</div></footer>
{extra_js}<script src="{root}assets/site.js"></script>
</body>
</html>
"""


def curriculum(lg, base):
    out = []
    for title, sub, rng in lg.PARTS:
        items = "".join(
            f'<li data-lesson="{lg.L[i]["slug"]}"><a href="{base}{lg.L[i]["file"]}"><span class="num">{lg.L[i]["n"]}</span>'
            f'{lg.L[i]["title"]}<span class="mins">{lg.L[i]["mins"]} {lg.UI["mins"]}</span></a></li>' for i in rng)
        out.append(f'<div class="part"><h3>{title}</h3><div class="part-sub">{sub}</div><ol>{items}</ol></div>')
    return '<div class="parts">' + "".join(out) + "</div>"


def sidebar(lg, cur):
    out = []
    for title, _, rng in lg.PARTS:
        out.append(f"<h4>{title}</h4>")
        for i in rng:
            x = lg.L[i]
            cls = ' class="current"' if x is cur else ""
            out.append(f'<a href="{x["file"]}"{cls} data-lesson="{x["slug"]}"><span class="num">{x["n"]}</span>{x["title"]}</a>')
    return '<aside class="sidebar">' + "".join(out) + "</aside>"


def build_lesson(lg, x):
    U, L = lg.UI, lg.L
    n, total = x["n"], len(L)
    prev_ = L[n - 2] if n > 1 else None
    next_ = L[n] if n < total else None
    take = "".join(f"<li>{t}</li>" for t in x["take"])
    quiz = "".join(f'<details><summary data-show="{U["show"]}" data-hide="{U["hide"]}">{q}</summary><p>{a}</p></details>'
                   for q, a in x["quiz"])
    pager = ""
    if prev_:
        pager += f'<a class="prev" href="{prev_["file"]}"><small>{U["prev"]}</small><b>{prev_["title"]}</b></a>'
    if next_:
        pager += f'<a class="next" href="{next_["file"]}"><small>{U["next"]}</small><b>{next_["title"]}</b></a>'
    else:
        pager += f'<a class="next" href="../tools/ipo.html"><small>{U["after_last"]}</small><b>{U["nav_ipo"]}</b></a>'
    body = f"""
<div class="layout">
{sidebar(lg, x)}
<main class="lesson">
  <button class="btn btn-outline sidebar-toggle">{U["all_lessons"]}</button>
  <div class="crumbs" style="margin-top:14px"><a href="index.html">{U["course"]}</a> / {U["lesson"]} {n}</div>
  <div class="meta"><span class="pill">{U["lesson_of"].format(n=n, t=total)}</span><span>{U["min_read"].format(m=x["mins"])}</span></div>
  <h1>{x["title"]}</h1>
  <p class="lead">{x["lead"]}</p>
  <div class="progress"><i style="width:{round(n / total * 100)}%"></i></div>
  {x["body"]}
  <div class="takeaways"><h3>{U["takeaways"]}</h3><ul>{take}</ul></div>
  <div class="quiz"><h3>{U["check"]}</h3>{quiz}</div>
  <div class="complete-row"><button id="mark-done" class="btn btn-done" data-slug="{x["slug"]}" data-todo="{U["mark"]}" data-done="{U["done"]}">{U["mark"]}</button></div>
  <nav class="pager">{pager}</nav>
</main>
</div>"""
    return page(lg, f"learn/{x['file']}", f"{x['title']} · {U['lesson']} {n} · {SITE}", x["lead"], body, "learn")


def hours(lg):
    return round(sum(x["mins"] for x in lg.L) / 60, 1)


def build_course(lg):
    U = lg.UI
    done = U["course_done"].format(d='<b id="done-count">0</b>', n=len(lg.L))
    body = f"""
<section class="block"><div class="wrap">
  <div class="section-head"><div class="eyebrow">{U["course_eyebrow"]}</div>
  <h2>{U["course_h"]}</h2>
  <p>{U["course_p"].format(n=len(lg.L), h=hours(lg))} {done}</p></div>
  {curriculum(lg, "")}
</div></section>"""
    return page(lg, "learn/index.html", f"{U['course']} · {SITE}", U["course_desc"], body, "learn")


def build_home(lg):
    U, L = lg.UI, lg.L
    hero_chart = zigzag(UP, "#1d7a46", width=3.5)
    body = f"""
<section class="hero"><div class="wrap">
  <div>
    <div class="eyebrow">{U["hero_eyebrow"].format(n=len(L))}</div>
    <h1>{U["hero_h"]}</h1>
    <p class="lead">{U["hero_p"]}</p>
    <div class="actions">
      <a class="btn btn-dark" href="learn/{L[0]['file']}">{U["hero_cta1"]}</a>
      <a class="btn btn-ghost" href="tools/ipo.html">{U["hero_cta2"]}</a>
    </div>
  </div>
  <div class="hero-card"><svg viewBox="0 0 300 220" role="img" aria-label="{escape(U['hero_chart'])}">{hero_chart}
    <text x="150" y="214" fill="#56606b" font-size="12" font-weight="600" text-anchor="middle">{U["hero_chart"]}</text></svg></div>
</div></section>

<div class="wrap"><div class="stats">
  <div class="stat"><b>{len(L)}</b><span>{U["stat1"]}</span></div>
  <div class="stat"><b>{U["stat2_v"].format(h=hours(lg))}</b><span>{U["stat2"]}</span></div>
  <div class="stat"><b>8</b><span>{U["stat3"]}</span></div>
  <div class="stat"><b>3</b><span>{U["stat4"]}</span></div>
</div></div>

<section class="block"><div class="wrap">
  <div class="section-head"><div class="eyebrow">{U["cur_eyebrow"]}</div><h2>{U["cur_h"]}</h2>
  <p>{U["cur_p"]}</p></div>
  {curriculum(lg, "learn/")}
</div></section>

<section class="block soft"><div class="wrap">
  <div class="section-head"><div class="eyebrow">{U["why_eyebrow"]}</div><h2>{U["why_h"]}</h2></div>
  <div class="features">
    <div class="feature"><div class="icon" style="background:#ecfdf3">📈</div><h3>{U["f1_h"]}</h3><p>{U["f1_p"]}</p></div>
    <div class="feature"><div class="icon" style="background:#eff6ff">🧭</div><h3>{U["f2_h"]}</h3><p>{U["f2_p"]}</p></div>
    <div class="feature"><div class="icon" style="background:#fffbeb">🛡️</div><h3>{U["f3_h"]}</h3><p>{U["f3_p"]}</p></div>
  </div>
</div></section>

<section class="block"><div class="wrap" style="display:grid;gap:20px">
  <div class="cta-band">
    <div><h2>{U["ipo_band_h"]}</h2><p>{U["ipo_band_p"]}</p></div>
    <a class="btn btn-primary" href="tools/ipo.html">{U["ipo_band_btn"]}</a>
  </div>
  <div class="cta-band alt">
    <div><h2>{U["mf_band_h"]}</h2><p>{U["mf_band_p"]}</p></div>
    <a class="btn btn-primary" href="tools/mf.html">{U["mf_band_btn"]}</a>
  </div>
  <div class="cta-band">
    <div><h2>{U["pl_band_h"]}</h2><p>{U["pl_band_p"]}</p></div>
    <a class="btn btn-primary" href="tools/planner.html">{U["pl_band_btn"]}</a>
  </div>
  <div class="cta-band alt">
    <div><h2>{U["cta_h"]}</h2><p>{U["cta_p"]}</p></div>
    <a class="btn btn-primary" href="tools/index.html">{U["cta_btn"]}</a>
  </div>
</div></section>"""
    return page(lg, "index.html", f"{SITE} · {U['home_title']}", U["home_desc"], body, "home")


def i18n_script(lg):
    return f"<script>window.I18N = {json.dumps(lg.JS, ensure_ascii=False)};</script>\n"


def build_tools(lg):
    U = lg.UI
    body = f"""
<section class="block"><div class="wrap">
  <div class="section-head"><div class="eyebrow">{U["tools_eyebrow"]}</div><h2>{U["tools_h"]}</h2>
  <p>{U["tools_p"]}</p></div>
  <div class="tool-grid">

  <div>
    <h3 style="margin-bottom:6px">{U["ai_h"]} <span class="pill" style="font-size:.75rem">{U["ai_badge"]}</span></h3>
    <p style="color:#64748b;margin-bottom:14px">{U["ai_p"]}</p>
    <div class="terminal">
      <div class="pane"><h3>{U["watchlist"]}</h3><div id="watchlist"></div></div>
      <div class="pane">
        <div class="row"><h3 id="chart-title">Chart</h3><span id="chart-price"></span></div>
        <canvas id="chart" width="800" height="300"></canvas>
        <button id="analyze">{U["ask_ai"]}</button>
        <div id="insight" class="insight hidden"></div>
      </div>
    </div>
  </div>

  <div id="calculator">
    <h3 style="margin-bottom:6px">{U["calc_h"]}</h3>
    <p style="color:#64748b;margin-bottom:14px">{U["calc_p"]}</p>
    <div class="calc">
      <div>
        <label for="c-side">{U["c_dir"]}</label>
        <select id="c-side"><option value="long">{U["c_long"]}</option><option value="short">{U["c_short"]}</option></select>
        <div class="two">
          <div><label for="c-cap">{U["c_cap"]}</label><input id="c-cap" type="number" value="100000" min="0"></div>
          <div><label for="c-risk">{U["c_risk"]}</label><input id="c-risk" type="number" value="2" step="0.1" min="0"></div>
        </div>
        <div class="two">
          <div><label for="c-entry">{U["c_entry"]}</label><input id="c-entry" type="number" value="250.05" step="0.05"></div>
          <div><label for="c-stop">{U["c_stop"]}</label><input id="c-stop" type="number" value="243.95" step="0.05"></div>
        </div>
        <label for="c-rr">{U["c_rr"]}</label>
        <select id="c-rr"><option value="2">{U["c_rr_def"]}</option><option value="1.5">1 : 1.5</option><option value="3">1 : 3</option></select>
      </div>
      <div class="result" id="c-out"></div>
    </div>
  </div>

  </div>
</div></section>"""
    root = "../" * (1 + lg.folder.count("/"))
    js = i18n_script(lg) + f'<script src="{root}assets/analyzer.js"></script>\n<script src="{root}assets/calculator.js"></script>\n'
    return page(lg, "tools/index.html", f"{U['tools_title']} · {SITE}", U["tools_desc"], body, "tools", js)


def build_ipo(lg):
    U = lg.UI
    checks = "".join(f'<label class="check"><input type="checkbox" class="lt" value="{i}"> {t}</label>'
                     for i, t in enumerate(U["lt"]))
    body = f"""
<section class="block"><div class="wrap">
  <div class="section-head"><div class="eyebrow">{U["ipo_eyebrow"]}</div><h2>{U["ipo_h"]}</h2>
  <p>{U["ipo_p"]}</p></div>
  <div class="calc ipo">
    <div>
      <h3>{U["i_basics"]}</h3>
      <p class="hint">{U["i_hint"]}</p>
      <label for="i-name">{U["i_name"]}</label><input id="i-name" type="text" placeholder="ABC Ltd">
      <div class="two">
        <div><label for="i-type">{U["i_type"]}</label><select id="i-type"><option value="main">{U["i_main"]}</option><option value="sme">{U["i_sme"]}</option></select></div>
        <div><label for="i-profit">{U["i_profit"]}</label><select id="i-profit"><option value="35">{U["i_profit_y"]}</option><option value="10">{U["i_profit_n"]}</option></select></div>
      </div>
      <div class="two">
        <div><label for="i-price">{U["i_price"]}</label><input id="i-price" type="number" value="100" min="0"></div>
        <div><label for="i-gmp">{U["i_gmp"]}</label><input id="i-gmp" type="number" value="22"></div>
      </div>
      <div class="two">
        <div><label for="i-size">{U["i_size"]}</label><input id="i-size" type="number" value="1000" min="0"></div>
        <div><label for="i-retail">{U["i_retail"]}</label><input id="i-retail" type="number" value="35" min="0" max="100"></div>
      </div>
      <div class="two">
        <div><label for="i-lot">{U["i_lot"]}</label><input id="i-lot" type="number" value="15000" min="0"></div>
        <div><label for="i-sub">{U["i_sub"]}</label><input id="i-sub" type="number" value="40" min="0" step="0.1"></div>
      </div>
      <label for="i-acc">{U["i_acc"]}</label><input id="i-acc" type="number" value="4" min="1" max="20">
      <h3 style="margin-top:22px">{U["i_lt"]}</h3>
      <div class="checks">{checks}</div>
    </div>
    <div class="result" id="i-out"></div>
  </div>
</div></section>"""
    root = "../" * (1 + lg.folder.count("/"))
    js = i18n_script(lg) + f'<script src="{root}assets/ipo.js"></script>\n'
    return page(lg, "tools/ipo.html", f"{U['ipo_title']} · {SITE}", U["ipo_desc"], body, "ipo", js)


def build_mf(lg):
    U = lg.UI

    def box(title, fields, out_id, sub=True, extra=""):
        f = "".join(f'<label for="{i}">{U[k]}</label><input type="number" id="{i}" value="{v}" min="0" step="{st}">'
                    for i, k, v, st in fields)
        subhtml = f'<span id="{out_id}Sub"></span>' if sub else f'<span>{U["m_need"]}</span>'
        return (f'<form class="calc mf" onsubmit="return false"><h3>{U[title]}</h3>{f}'
                f'<div class="out"><b id="{out_id}Out">—</b>{subhtml}</div>{extra}</form>')

    grid = "".join([
        box("m_sip", [("sA", "m_amt", 10000, 500), ("sR", "m_ret", 12, 0.5), ("sY", "m_yrs", 20, 1)], "s"),
        box("m_lump", [("lA", "m_lamt", 100000, 1000), ("lR", "m_ret", 12, 0.5), ("lY", "m_yrs", 10, 1)], "l"),
        box("m_goal", [("gT", "m_target", 10000000, 10000), ("gR", "m_ret", 12, 0.5), ("gY", "m_yrs", 20, 1)], "g", sub=False),
        box("m_swp", [("wC", "m_corpus", 5000000, 10000), ("wM", "m_wd", 40000, 1000), ("wR", "m_r", 8, 0.5)], "w"),
        box("m_72", [("dR", "m_r", 12, 0.1)], "d"),
        box("m_real", [("rR", "m_r", 7.5, 0.1), ("rI", "m_inf", 5, 0.1)], "r"),
        box("m_pe", [("pe", "m_pev", 22, 0.1)], "pe"),
    ])
    alloc = (f'<form class="calc mf" onsubmit="return false"><h3>{U["m_alloc"]}</h3>'
             f'<label for="age">{U["m_age"]}</label><input type="number" id="age" value="30" min="18" max="90">'
             f'<label for="corpus">{U["m_inv"]}</label><input type="number" id="corpus" value="500000" min="0" step="10000">'
             f'<div class="split" id="split"></div><p id="splitT" class="cap"></p></form>')
    emerg = (f'<form class="calc mf" onsubmit="return false"><h3>{U["m_em"]}</h3>'
             f'<label for="exp">{U["m_exp"]}</label><input type="number" id="exp" value="50000" min="0" step="1000">'
             f'<table id="emT" class="emt"></table></form>')
    body = f"""
<section class="block"><div class="wrap">
  <div class="section-head"><div class="eyebrow">{U["mf_eyebrow"]}</div><h2>{U["mf_h"]}</h2><p>{U["mf_p"]}</p></div>
  <div class="mf-grid">{grid}{alloc}{emerg}</div>
</div></section>"""
    root = "../" * (1 + lg.folder.count("/"))
    js = i18n_script(lg) + f'<script src="{root}assets/mf.js"></script>\n'
    return page(lg, "tools/mf.html", f"{U['mf_title']} · {SITE}", U["mf_desc"], body, "mf", js)


def build_planner(lg):
    U = lg.UI

    def fld(i, k, mn, mx="", st=1):
        return f'<div><label for="{i}">{U[k]}</label><input type="number" id="{i}" data-k="{i}" min="{mn}" max="{mx}" step="{st}"></div>'

    def sec(i, h, inner, hid=""):
        idattr = f' id="{hid}"' if hid else ""
        return f'<section class="pl-sec" id="{i}"><div class="wrap"><h2{idattr}>{h}</h2>{inner}</div></section>'

    secs = [("you", "pl_s_you"), ("ef", "pl_s_ef"), ("plans", "pl_s_plans"), ("mix", "pl_s_mix"),
            ("future", "pl_s_future"), ("goals", "pl_s_goals"), ("nw", "pl_s_nw"), ("check", "pl_s_check")]
    subnav = "".join(f'<a href="#{i}">{U[k]}</a>' for i, k in secs)
    you = (f'<p class="cap">{U["pl_you_cap"]}</p><div class="pl-fields">'
           + fld("age", "pl_f_age", 18, 80) + fld("retire", "pl_f_retire", 30, 85) + fld("inc", "pl_f_inc", 0, "", 1000)
           + fld("exp", "pl_f_exp", 0, "", 1000) + fld("emi", "pl_f_emi", 0, "", 500) + fld("have", "pl_f_have", 0, "", 10000)
           + fld("infl", "pl_f_infl", 0, 15, 0.5) + fld("step", "pl_f_step", 0, 50, 1)
           + f'</div><div class="pl-card" style="margin-top:16px"><h3>{U["pl_pay_h"]}</h3><p id="payFirst" style="margin:0"></p></div>')
    ef = (f'<div class="pl-two"><div class="pl-fields">'
          f'<div><label for="efM">{U["pl_ef_months"]}</label><select id="efM" data-k="efM"><option>6</option><option>9</option><option>12</option><option>18</option></select></div>'
          + fld("efCur", "pl_ef_cur", 0, "", 5000) + fld("efPct", "pl_ef_pct", 0, 100, 5)
          + f'</div><div class="pl-card"><div id="efTxt"></div><div class="pl-bar"><i id="efBar"></i></div>'
          f'<p class="cap" style="margin:0">{U["pl_ef_note"]}</p></div></div>')
    plans = f'<p>{U["pl_plans_p"]}</p><div class="pl-tpls" id="tpls"></div>'
    mix = (f'<div class="pl-fields" style="margin-bottom:14px">'
           f'<div><label for="invOv">{U["pl_inv_ov"]}</label><input type="number" id="invOv" data-k="invOv" min="0" step="1000" placeholder="{U["pl_auto"]}"></div>'
           f'<div><label for="pe">{U["pl_pe"]}</label><input type="number" id="pe" data-k="pe" min="5" max="60" step="0.1" placeholder="22"></div></div>'
           f'<div class="pl-split" id="split"></div><div class="table-wrap"><table class="pl-t" id="mixT"></table></div>'
           f'<p id="mixNote" style="margin-top:10px"></p><p id="peNote" class="cap"></p>')
    pf = "".join(f'<div><b id="{i}">—</b><span>{U[k]}</span></div>' for i, k in
                 [("pCorp", "pl_pf_corp"), ("pReal", "pl_pf_real"), ("pIn", "pl_pf_in"), ("pDbl", "pl_pf_dbl"), ("pSwp", "pl_pf_swp")])
    future = (f'<div class="pl-lg"><span><i style="background:#34475b"></i>{U["pl_lg_corp"]}</span><span><i style="background:#e0a800"></i>{U["pl_lg_real"]}</span>'
              f'<span><i style="background:#c9d0d8"></i>{U["pl_lg_in"]}</span></div>'
              f'<svg id="plSvg" class="pl-svg" role="img" aria-label="{U["pl_s_future"]}"></svg><div class="pl-pf">{pf}</div>'
              f'<p class="cap" style="margin-top:10px">{U["pl_proj_note"]}</p>')
    goals = (f'<p>{U["pl_goals_p"]}</p><div class="table-wrap"><table class="pl-t" id="gT"></table></div>'
             f'<button type="button" class="btn btn-outline" id="addG" style="margin-top:12px">{U["pl_add_goal"]}</button><p id="goalNote" style="margin-top:12px"></p>')
    nw = (f'<p>{U["pl_nw_p"]}</p><div class="pl-two">'
          f'<div><h3>{U["pl_assets"]}</h3><div class="table-wrap"><table class="pl-t" id="aT"></table></div><button type="button" class="btn btn-outline" id="addA" style="margin-top:10px">{U["pl_add_asset"]}</button></div>'
          f'<div><h3>{U["pl_liabs"]}</h3><div class="table-wrap"><table class="pl-t" id="lT"></table></div><button type="button" class="btn btn-outline" id="addL" style="margin-top:10px">{U["pl_add_loan"]}</button></div></div>')
    check = (f'<ul class="pl-chk" id="chk"></ul><p class="cap" style="margin-top:14px">{U["pl_saved"]}</p>'
             f'<button type="button" class="btn btn-outline" id="reset">{U["pl_reset"]}</button>')
    kpi = "".join(f'<div class="pl-kpi"><b id="{i}">—</b><span{" id=kCorpL" if i == "kCorp" else ""}>{U[k]}</span></div>'
                  for i, k in [("kSur", "pl_k_sur"), ("kRate", "pl_k_rate"), ("kInv", "pl_k_inv"), ("kCorp", "pl_k_corp")])
    body = f"""
<header class="pl-hero"><div class="wrap">
  <div class="eyebrow">{U["pl_eyebrow"]}</div>
  <h1 id="hTitle">{U["pl_title"]}</h1>
  <p id="hSub">{U["pl_sub"]}</p>
  <div class="pl-kpis">{kpi}</div>
</div></header>
<nav class="pl-sub" aria-label="{U["pl_title"]}"><div class="wrap">{subnav}</div></nav>
<main class="planner">
{sec("you", U["pl_s_you"], you)}
{sec("ef", U["pl_s_ef"], ef, "efH")}
{sec("plans", U["pl_plans_h"], plans)}
{sec("mix", U["pl_s_mix"], mix, "mixH")}
{sec("future", U["pl_s_future"], future, "futH")}
{sec("goals", U["pl_s_goals"], goals, "goalH")}
{sec("nw", U["pl_s_nw"], nw, "nwH")}
{sec("check", U["pl_s_check"], check)}
</main>"""
    root = "../" * (1 + lg.folder.count("/"))
    js = i18n_script(lg) + f'<script src="{root}assets/planner.js"></script>\n'
    return page(lg, "tools/planner.html", f"{U['pl_title']} · {SITE}", U["pl_desc"], body, "planner", js)


def main():
    langs = [Lang(c, f) for c, f in LANGS]
    slugs = [x["slug"] for x in langs[0].L]
    for lg in langs[1:]:
        assert [x["slug"] for x in lg.L] == slugs, f"{lg.code}: lessons differ from English"
        missing = set(langs[0].UI) - set(lg.UI) | set(langs[0].JS) - set(lg.JS) | set(langs[0].m.S) - set(lg.m.S)
        assert not missing, f"{lg.code}: missing strings {sorted(missing)}"
    for lg in langs:
        # diagrams in lessons were drawn while this module loaded; reset S for the home chart
        sitekit.S = lg.m.S
        out = ROOT / lg.folder
        (out / "learn").mkdir(parents=True, exist_ok=True)
        (out / "tools").mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(build_home(lg), encoding="utf-8")
        (out / "learn" / "index.html").write_text(build_course(lg), encoding="utf-8")
        for x in lg.L:
            (out / "learn" / x["file"]).write_text(build_lesson(lg, x), encoding="utf-8")
        (out / "tools" / "index.html").write_text(build_tools(lg), encoding="utf-8")
        (out / "tools" / "ipo.html").write_text(build_ipo(lg), encoding="utf-8")
        (out / "tools" / "mf.html").write_text(build_mf(lg), encoding="utf-8")
        (out / "tools" / "planner.html").write_text(build_planner(lg), encoding="utf-8")
        print(f"{lg.code}: home, course, {len(lg.L)} lessons, tools, IPO check, MF calculators, planner")


if __name__ == "__main__":
    main()
