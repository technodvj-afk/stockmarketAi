# StockMarket AI

A free, beginner-friendly stock market course in **English, हिंदी and ગુજરાતી**, with tools.
Live: https://technodvj-afk.github.io/stockmarketAi/

- **Course:** 22 lessons in 6 parts: market basics, mindset & charts, price action, the strategy, IPOs, mutual funds.
- **Tools:** AI trend insight demo (simulated prices) and a position-size calculator.
- **IPO Check:** GMP, retail size, allotment chance and a long-term RHP checklist.
- **Financial planner:** surplus, emergency fund, ready-made plans, investment mix, retirement projection, goals, net worth and checklist (saved in the browser).
- **MF calculators:** SIP, lump sum, Rule of 72, real return, SWP, goal SIP, asset allocation, emergency fund, Nifty P/E.

Educational only, not investment advice.

## Editing

The HTML pages are generated. Do not edit them by hand.

| File | What it holds |
|---|---|
| `content/en.py`, `content/hi.py`, `content/gu.py` | All text for each language: lessons, UI strings, JS strings, diagram labels |
| `sitekit.py` | Shared helpers and SVG diagrams |
| `build.py` | Page templates; writes English at `/`, Hindi at `/hi/`, Gujarati at `/gu/` |
| `assets/` | CSS and JavaScript (`site.js`, `analyzer.js`, `calculator.js`, `ipo.js`, `mf.js`, `planner.js`) |

All three content files must have the same lesson slugs and the same keys; `build.py` checks this.

```
python3 build.py
git add -A && git commit -m "Update lessons" && git push
```

GitHub Pages updates the live site about a minute after the push.
