"""English content: diagram strings (S), interface strings (UI), course parts and lessons."""
from sitekit import *
import sitekit

LANG, LANG_NAME, HTML_LANG = "en", "English", "en"

S = dict(
    sh_need="Company needs ₹10 crore", sh_part="1 part", sh_share="= 1 share",
    sh_note="Small pieces of ownership sold to the public = SHARES (EQUITY)",
    sh_cap="Splitting ownership into shares lets a company raise money from many people.",
    lc_line="LINE CHART · closing price only", lc_candle="CANDLE CHART · open, high, low, close", day="Day",
    lc_cap="The same five days drawn two ways. Candles show far more information.",
    high="High", low="Low", open="Open", close="Close", upper_wick="Upper wick", body="Body", lower_wick="Lower wick",
    bull_c="BULLISH candle", bear_c="BEARISH candle", bull_c2="Close is above Open", bear_c2="Close is below Open",
    anat_cap="The tips of the wicks are the HIGH and LOW. The body is between OPEN and CLOSE.",
    v_low="LOW volatility", v_low2="Slow, steady moves", v_mid="MEDIUM volatility", v_mid2="Normal swings",
    v_high="HIGH volatility", v_high2="Big, fast jumps and falls",
    t_up="UPTREND · Higher highs + higher lows", t_down="DOWNTREND · Lower highs + lower lows",
    t_side="SIDEWAYS · Equal highs + equal lows",
    break_level="break level", ch_u2d="UPTREND → DOWNTREND", ch_d2u="DOWNTREND → UPTREND",
    ch_cap_down="Price breaks below the last higher low and makes a lower low: the trend is turning DOWN.",
    ch_cap_up="Price rises above the last lower high and makes a higher high: the trend is turning UP.",
    sr_res="RESISTANCE · ceiling (sellers stop the rise)", sr_sup="SUPPORT · floor (buyers stop the fall)",
    sr_cap="The more times price turns at a level, the stronger that level is.",
    old_sup="Old support", retest_res="Retest: now RESISTANCE", bd_retest="BREAKDOWN + RETEST",
    old_res="Old resistance", retest_sup="Retest: now SUPPORT", bo_retest="BREAKOUT + RETEST",
    p_hammer="Hammer", p_hammer2="Long lower wick", p_be="Bullish Engulfing", p_be2="Big green eats the red",
    p_bm="Bullish Marubozu", p_m2="All body, no wicks", p_ih="Inverted Hammer", p_ih2="Long upper wick",
    p_bre="Bearish Engulfing", p_bre2="Big red eats the green", p_brm="Bearish Marubozu",
    p_doji="Doji", p_doji2="Open ≈ Close", p_mb="Mother Baby", p_mb2="Small inside big",
    su_sup="Support (old resistance)", su_res="Resistance (old support)", su_target="TARGET · 2 × risk",
    su_entry_l="ENTRY · above candle HIGH", su_entry_s="ENTRY · below candle LOW",
    su_sl_l="STOP-LOSS · below LOW", su_sl_s="STOP-LOSS · above HIGH",
    su_long="LONG (BUY) SETUP", su_short="SHORT (SELL) SETUP",
    rw_at="AT the level", rw_ready="✓ READY — trade the break", rw_gap="gap", rw_wait="⏳ WAIT — set an alert",
)
sitekit.S = S

UI = dict(
    nav_home="Home", nav_course="Course", nav_tools="Tools", nav_ipo="IPO Check", nav_start="Start learning",
    footer_tag="Free stock market lessons for beginners.",
    disclaimer="For education only. Nothing on this site is investment advice or a recommendation to buy or sell any security. Trading involves risk of loss. Consult a SEBI-registered adviser before investing.",
    lesson_of="Lesson {n} of {t}", min_read="{m} min read", mins="min", course="Course", lesson="Lesson",
    takeaways="Key takeaways", check="Check yourself", show="Show answer", hide="Hide",
    mark="Mark lesson as complete", done="✓ Completed", prev="← Previous", next="Next lesson →",
    after_last="Put it to work →", all_lessons="☰ All lessons",
    course_eyebrow="The course", course_h="Stock market basics, price-action trading, IPOs & mutual funds",
    course_p="{n} short lessons, about {h} hours in total. Work through them in order: each one builds on the last.",
    course_done="You have completed {d} of {n}.",
    course_desc="A free, lesson-by-lesson stock market course for beginners.",
    home_title="Learn the stock market, lesson by lesson",
    home_desc="A free, beginner-friendly stock market course: basics, charts, candlesticks, support and resistance, a complete price-action strategy, and IPOs.",
    hero_eyebrow="Free course · {n} lessons", hero_h="Learn the stock market, one lesson at a time.",
    hero_p="From “what is a share?” to a complete, rule-based price-action strategy, smart IPO investing and long-term mutual fund planning. Plain language, clear diagrams and a quick self-check at the end of every lesson.",
    hero_cta1="Start Lesson 1 →", hero_cta2="Check an IPO", hero_chart="Higher highs + higher lows = uptrend",
    stat1="Step-by-step lessons", stat2="Total reading time", stat2_v="~{h} hrs", stat3="Candlestick patterns", stat4="Languages",
    cur_eyebrow="Curriculum", cur_h="What you'll learn",
    cur_p="Six parts: from the basics to a trading strategy you can backtest, then IPOs and mutual funds. Your progress is saved in this browser.",
    why_eyebrow="Why this course", why_h="Built for complete beginners",
    f1_h="Clear diagrams", f1_p="Every idea, from a single candle to a full trade setup, is drawn as a clean chart.",
    f2_h="One simple strategy", f2_p="Trend, retest, signal candle, break. Four conditions with an exact entry, stop-loss and target.",
    f3_h="Risk first", f3_p="Learn why position sizing and discipline matter more than any indicator.",
    ipo_band_h="Thinking of applying for an IPO?",
    ipo_band_p="Enter the GMP, issue size and subscription. The IPO Check applies the course rules and estimates your allotment chance.",
    ipo_band_btn="Open IPO Check →",
    cta_h="Put the lessons to work", cta_p="Read trend signals with the AI insight demo, and size every trade with the risk calculator.",
    cta_btn="Open the tools →",
    tools_title="Tools", tools_desc="AI trend insight demo and a position-size calculator for traders.",
    tools_eyebrow="Tools", tools_h="Practice tools", tools_p="Small tools to go with the course. They all run entirely in your browser.",
    ai_h="🤖 AI trend insight", ai_badge="Demo · simulated prices",
    ai_p="Pick a stock and ask for an insight. It reads moving averages, RSI, momentum and volatility, then gives a Bullish, Bearish or Neutral view.",
    watchlist="Watchlist", ask_ai="🤖 Ask AI for insight",
    calc_h="🧮 Position-size calculator",
    calc_p="Enter your capital, the % you are willing to risk, and the entry and stop-loss from your signal candle (Lesson 12). It tells you how many shares to trade and where your target is.",
    c_dir="Trade direction", c_long="Long (buy)", c_short="Short (sell)", c_cap="Capital (₹)", c_risk="Risk per trade (%)",
    c_entry="Entry price (₹)", c_stop="Stop-loss (₹)", c_rr="Reward : risk", c_rr_def="1 : 2 (course default)",
    nav_mf="MF Calculators", mf_title="Mutual fund calculators",
    mf_desc="SIP, lump sum, SWP, goal, real return, asset allocation, emergency fund and Nifty P/E calculators.",
    mf_eyebrow="Mutual funds", mf_h="Mutual fund calculators",
    mf_p="Try your own numbers. Results assume a steady yearly return, which real markets don't give. The ideas behind each one are in Part 6 of the course.",
    mf_band_h="Planning long-term investments?", mf_band_p="Work out your SIP, goal amount, asset mix and emergency fund with the mutual fund calculators.",
    mf_band_btn="Open MF calculators →",
    m_sip="SIP", m_amt="Monthly SIP (₹)", m_ret="Expected return (% a year)", m_yrs="Years",
    m_lump="Lump sum", m_lamt="Amount (₹)", m_72="Rule of 72", m_r="Return (% a year)",
    m_real="Real return after inflation", m_inf="Inflation (% a year)",
    m_swp="SWP: how long will it last?", m_corpus="Corpus (₹)", m_wd="Monthly withdrawal (₹)",
    m_goal="Goal: SIP needed", m_target="Target amount (₹)", m_need="Monthly SIP needed",
    m_alloc="Asset allocation by age", m_age="Your age", m_inv="Amount to invest (₹)",
    m_em="Emergency fund", m_exp="Monthly expenses (₹)", m_pe="Market valuation", m_pev="Today's Nifty 50 P/E",
    ipo_title="IPO Check", ipo_desc="Check an IPO against simple rules: GMP, retail size, allotment chance and a long-term checklist.",
    ipo_eyebrow="IPO Check", ipo_h="Should I apply for this IPO?",
    ipo_p="Fill in the IPO details from the RHP and a GMP source on the last day of the issue. The check applies the rules from Lesson 18 and the RHP checklist from Lesson 19.",
    i_basics="1 · Issue details", i_name="IPO name (optional)", i_type="Board", i_main="Mainboard (NSE / BSE)", i_sme="SME",
    i_price="Issue price, upper band (₹)", i_gmp="GMP (₹ per share)", i_size="Issue size (₹ crore)",
    i_profit="Company status", i_profit_y="Profit-making (retail 35%)", i_profit_n="Loss-making (retail 10%)",
    i_retail="Retail quota (%)", i_lot="Value of 1 lot (₹)", i_sub="Retail subscription (× times, optional)",
    i_acc="Family PANs you can apply with", i_lt="2 · Long-term checklist (from the RHP, optional)",
    i_hint="Example values are filled in. Replace them with the real IPO's numbers.",
    lt=["Revenue growing 15%+ a year", "Net profit (PAT) rising every year", "ROE or ROCE above 15%",
        "Debt / equity below 0.5", "Operating cash flow positive", "Fresh issue larger than OFS",
        "Promoter holding 50%+ after the IPO", "No major legal cases against company or promoters"],
)

JS = dict(
    analyzing="🤖 Analyzing {s}…", view="AI view on {s}:", conf="{c}% confidence",
    Bullish="Bullish", Bearish="Bearish", Neutral="Neutral", days="{s} · 60 days",
    up_ma="Short-term average ({a}) is above the long-term average ({b}): uptrend.",
    dn_ma="Short-term average ({a}) is below the long-term average ({b}): downtrend.",
    rsi_hi="RSI is {r}: looks overbought, a pull-back is possible.",
    rsi_lo="RSI is {r}: looks oversold, a bounce is possible.",
    rsi_mid="RSI is {r}: neither overbought nor oversold.",
    mom_up="Strong momentum: +{m}% over 20 days.", mom_dn="Weak momentum: {m}% over 20 days.",
    mom_flat="Flat momentum: {m}% over 20 days.",
    vol="Annualised volatility is {v}%: {k}.", vol_hi="high risk", vol_mid="moderate risk", vol_lo="low risk",
    c_err="Enter positive numbers in every field.", c_err_long="For a long trade the stop-loss must be below the entry.",
    c_err_short="For a short trade the stop-loss must be above the entry.",
    c_max="Max risk allowed", c_ps="Risk per share", c_qty_l="Shares to buy", c_qty_s="Shares to sell",
    c_val="Position value", c_loss="Loss if stop-loss hits", c_tgt="Target price (1 : {rr})",
    c_prof="Profit if target hits", c_cap="Quantity limited by your capital (no leverage assumed).",
    c_ex="Excludes brokerage, taxes and slippage.",
    i_err="Enter the issue price, GMP and issue size.",
    v_avoid="AVOID", v_apply="APPLY", v_strong="APPLY (strong)",
    v_avoid_p="GMP is below 15%. The listing gain is too small for the risk. Skip this IPO.",
    v_apply_p="GMP is 15–30%. Apply with 2–4 accounts (1 lot each).",
    v_strong_p="GMP is 30% or more. Apply with up to 4 accounts (1 lot each).",
    gmp_pct="GMP", exp_list="Expected listing price", exp_range="Possible range (±15%)",
    r_size="Retail portion", r_lots="Retail lots (approx. winners)", r_band="Retail size rating",
    low="Low", med="Medium", high="High", acc_use="Accounts to use",
    ch_h="Allotment chance", ch_1="With 1 account", ch_n="With {n} accounts", ch_need="Enter the retail subscription (on the last day) to estimate the chance.",
    lt_h="Long-term score", lt_strong="Strong fundamentals", lt_mixed="Mixed: read the RHP carefully", lt_weak="Weak: better for listing gain only, or skip",
    lt_none="Tick the checklist after reading the RHP (Sections IV, V and VI).",
    n_hni="Issue size is ₹2,000 crore or more: the HNI quota is also large, so HNIs can consider applying.",
    n_sme="SME IPO: bigger minimum investment, higher risk and lower liquidity.",
    n_loss="Loss-making company: only 10% for retail, and the risk is higher.",
    n_small="Retail portion is below ₹300 crore, so there are few lots and the allotment chance is low.",
    n_gmp="GMP is an unofficial grey-market estimate, not a guarantee. Listings can differ by 15% or more.",
    n_pan="1 PAN = 1 application. Apply for only 1 lot per PAN: retail winners get 1 lot either way.",
    notes="Points to note", cr="₹{v} cr",
    cr_s="Cr", l_s="L", invested="Invested {a} · Gain {g}", times="{x}× your money · Gain {g}",
    years="{y} years", exact="Exact: {y} years", pa="{x}% a year", lose="Your money loses buying power",
    simple="Simple estimate: {x}%", no_wd="No withdrawal", forever="Lasts forever",
    covers="Monthly return {a} covers the withdrawal", yrs_m="{y} yrs {m} months", hundred="100+ years",
    total_wd="Total withdrawn about {a}", equity="Equity", gold="Gold & silver", bonds="Bonds",
    months="Months", fund_need="Fund needed", n_months="{m} months",
    pe_vc="Very cheap", pe_vc_a="Invest more, consider a lump sum", pe_c="Cheap", pe_c_a="Invest more",
    pe_f="Fair", pe_f_a="Continue normal SIPs", pe_o="Overvalued", pe_o_a="Reduce SIPs, keep money in bonds",
)

PARTS = [
    ("Part 1 · Market basics", "How the market works and who is in it", range(0, 5)),
    ("Part 2 · Mindset & charts", "Thinking like a trader and reading price", range(5, 7)),
    ("Part 3 · Price action", "Trend, levels and candle signals", range(7, 11)),
    ("Part 4 · The strategy", "Rules you can follow, test and repeat", range(11, 15)),
    ("Part 5 · IPOs", "How IPOs work and how to judge one", range(15, 19)),
    ("Part 6 · Mutual funds", "Long-term wealth with SIPs, the right funds and the right mix", range(19, 22)),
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
{callout("good", "You've finished the trading course", "Next: try the <a href='../tools/index.html'>AI insight tool and position-size calculator</a> and start your backtesting journal. Part 5 covers IPOs.")}
""",
       ["Run the checklist before every trade. If any box is unticked, there is no trade.",
        "Keep risk fixed and small. Let the 1 : 2 risk-to-reward do the work.",
        "Backtest, then front test, before committing real capital."],
       [("What is the first item on the checklist?", "Trend. If the market is sideways, skip the trade."),
        ("What is front testing?", "Testing your strategy on live charts with very small money, after a successful backtest.")])

# ---------------------------- Part 5 · IPOs ----------------------------

lesson("what-is-an-ipo", "What Is an IPO?",
       "How a private company raises money from the public for the first time, and the journey it takes to get there.", 8,
       f"""
<p>An <strong>IPO (Initial Public Offer)</strong> is when a private company sells its shares to the public <strong>for the first time</strong> and gets listed on a stock exchange (NSE / BSE).</p>
{table(["Word", "Meaning"], [["<b>Initial</b>", "For the first time"], ["<b>Public</b>", "Ordinary people, like you and me"], ["<b>Offer</b>", "Shares offered for sale"]])}
{cards([("b", "Before the IPO", "Owned by the founder, angel investors and venture capital / private equity funds. Private."),
        ("g", "After the IPO", "Also owned by mutual funds, FIIs and the public. Listed and traded on the stock market.")], 2)}

<h2>Private Ltd vs Public Ltd</h2>
{table(["", "Private Limited (Pvt Ltd)", "Public Limited (Ltd)"], [
    ["Minimum / maximum members", "2 / 200", "7 / no limit"],
    ["Minimum directors", "2", "3"],
    ["Can sell shares to the public?", "No", "Yes"],
    ["Can launch an IPO?", "No (must convert to Public Ltd first)", "Yes"],
    ["Money comes from", "Founder, angels, VCs", "VCs, PE and the public (IPO)"],
])}
{steps(["Pvt Ltd (startup)", "Public Ltd (IPO preparation)", "Listed company (trades on NSE / BSE)"])}
{callout("info", "Why do companies need money?", "In modern business, <b>growth = marketing + sales</b>. A good product is not enough; it has to be sold. Marketing and sales need money, so companies raise funds from investors and, eventually, through an IPO.")}

<h2>The funding journey</h2>
<p>A company starts as an idea. At each stage it raises money and gives away some <strong>equity (ownership)</strong> in return. Here is the class example, a company valued at about ₹1,000 crore before its IPO:</p>
{table(["Stage", "Who invests", "Amount", "Equity given", "Valuation"], [
    ["Pre-seed (idea & prototype)", "Angel investor", "₹10 cr", "30%", "~₹33 cr"],
    ["Seed (proof the idea works)", "Venture capitalist", "₹10 cr", "10%", "₹100 cr"],
    ["Series A", "VC", "₹10 cr", "7.5%", "₹125 cr"],
    ["Series B", "VC", "₹50 cr", "20%", "₹250 cr"],
    ["Series C", "VC", "₹100 cr", "20%", "₹500 cr"],
    ["Series D", "VC", "₹100 cr", "15%", "~₹750 cr"],
    ["IPO", "Public", "₹300 cr", "10%", "<b>₹3,000 cr</b>"],
])}
{callout("good", "Valuation formula", "<b>Valuation = money invested ÷ equity %</b>. For example, ₹50 cr for 20% → ₹250 cr; ₹300 cr for 10% → ₹3,000 cr.")}
<p>Early investors take the most risk, so they get more equity for less money (the angel got 30% for ₹10 cr). In later rounds, early investors often sell part of their stake to new investors: this is their <strong>exit</strong>. Every round also reduces the founder's share: <strong>more capital means less control</strong>. In the class example, investors end up with about 82.5% and the founder with about 17.5%. Holding 75% or more gives full control, because it allows special resolutions to be passed.</p>

<h2>Key IPO words</h2>
{table(["Word", "Meaning"], [
    ["<b>Merchant banker (BRLM)</b>", "The bank that manages the whole IPO: documents, SEBI approval, pricing, marketing. Fee about 2% of the issue size."],
    ["<b>DRHP</b>", "Draft Red Herring Prospectus: the first draft filed with SEBI. It has the business, financials and risks, but no price band."],
    ["<b>RHP</b>", "Red Herring Prospectus: the final document before the IPO opens, with the price band, dates and quotas."],
    ["<b>Anchor investors</b>", "Large institutions that buy shares one day before the IPO opens. Their presence builds confidence."],
    ["<b>Lot</b>", "The minimum number of shares you can apply for. Mainboard: about ₹15,000 per lot."],
])}
""",
       ["An IPO is a company's first sale of shares to the public, after which it is listed on NSE / BSE.",
        "Only a Public Ltd company can launch an IPO.",
        "Valuation = money invested ÷ equity %. Each funding round reduces the founder's share."],
       [("A VC invests ₹50 crore for 20% of a company. What is the valuation?", "₹50 cr ÷ 20% = ₹250 crore."),
        ("Which document should you read before applying: DRHP or RHP?", "The RHP. It is the final document, with the price band, dates and quotas.")])

lesson("ipo-structure", "How an IPO Is Structured",
       "Who gets the money, who can apply, how much each group gets, and what subscription means.", 9,
       f"""
<h2>Offer for sale vs fresh issue</h2>
<p>Most IPOs combine two parts. In the class example, a ₹300 crore IPO had ₹200 crore OFS and ₹100 crore fresh issue, and investors applied for ₹26,000 crore (about 87× demand).</p>
{table(["", "Offer for sale (OFS)", "Fresh issue"], [
    ["Whose shares?", "Existing shareholders' (founder, angels, VCs)", "New shares created by the company"],
    ["Who gets the money?", "The selling shareholders", "<b>The company</b>"],
    ["Does the company benefit?", "No", "Yes"],
    ["Total shares", "Unchanged", "Increase (<b>dilution</b>)"],
    ["Money used for", "Shareholders' profit / exit", "Growth, repaying loans, new factories"],
])}
{callout("info", "Tip", "A larger fresh issue is a good sign: the company is raising money to grow. A large OFS means existing investors are exiting, so look more carefully.")}

<h2>Who can apply?</h2>
{table(["Category", "Who", "Application size"], [
    ["<b>Anchor</b>", "Large QIBs, one day before the IPO opens", "₹10 cr+"],
    ["<b>QIB</b>", "Mutual funds, banks, insurers, FIIs, DIIs", "Large amounts"],
    ["<b>Big HNI (bNII)</b>", "Wealthy individuals", "Above ₹10 lakh"],
    ["<b>Small HNI (sNII)</b>", "Wealthy individuals", "₹2 – 10 lakh"],
    ["<b>Retail (RII)</b>", "Ordinary investors", "1 lot (~₹15,000) up to ₹2 lakh. Allotted by lottery."],
    ["<b>Employee quota</b>", "The company's staff", "Often at a discount"],
    ["<b>Shareholder quota</b>", "Shareholders of the parent company", "Must hold shares before the record date"],
])}
<p><strong>Shareholder quota example:</strong> if a subsidiary of a listed parent company launches an IPO, anyone holding even 1 share of the parent before the record date can also apply in the shareholder quota. That means two applications (retail + shareholder) and a better chance.</p>

<h2>Quota split: profitable vs loss-making companies</h2>
{table(["Category", "Profitable company", "Loss-making company"], [
    ["QIB (including anchor)", "50%", "75%"], ["Big HNI", "10%", "10%"], ["Small HNI", "5%", "5%"],
    ["<b>Retail</b>", "<b>35%</b>", "<b>10%</b>"]])}
<p>For a ₹1,000 crore IPO, retail gets ₹350 crore if the company is profitable, but only ₹100 crore if it is loss-making. SEBI does this to protect small investors from riskier companies.</p>

<h2>Three types of capital</h2>
{table(["Type", "Meaning", "Linked to"], [
    ["<b>Authorised capital</b>", "The maximum value of shares the company may issue (e.g. ₹1,500 cr)", "ROC (Registrar of Companies)"],
    ["<b>Issued capital</b>", "The shares actually offered in the IPO (e.g. ₹1,000 cr)", "SEBI approval"],
    ["<b>Subscribed capital</b>", "The amount the public actually applied for", "The public"],
])}

<h2>Subscription</h2>
<p><strong>Subscription (× times) = amount applied for ÷ issue size.</strong> For a ₹1,000 crore IPO:</p>
{table(["Applied", "Times", "Status", "Result"], [
    ["₹500 cr", "0.5×", "Under-subscribed", "Cancelled, money refunded"],
    ["₹900 cr", "0.9×", "Minimum reached (90%)", "Goes ahead"],
    ["₹1,000 cr", "1×", "Fully subscribed", "Everyone gets shares"],
    ["₹10,000 cr", "10×", "Over-subscribed", "Lottery"],
], {(0, 3): "neg", (3, 3): "pos"})}

<h2>Mainboard vs SME IPO</h2>
{table(["", "Mainboard", "SME"], [
    ["Company size", "Large, established", "Small and medium enterprises"],
    ["Exchange", "NSE, BSE", "NSE Emerge, BSE SME"],
    ["Minimum investment", "~₹15,000 (1 lot)", "₹1 lakh+ (1 lot)"],
    ["Risk / liquidity", "Lower risk, more liquid", "Higher risk, less liquid"],
])}
""",
       ["OFS money goes to existing shareholders; fresh-issue money goes to the company.",
        "Retail gets 35% of a profitable company's IPO but only 10% of a loss-making one.",
        "An IPO needs at least 90% subscription; above 1× allotment is by lottery."],
       [("In an OFS, who receives the money?", "The existing shareholders who sell their shares, not the company."),
        ("A ₹1,000 cr IPO receives ₹800 cr of applications. What happens?", "It is under-subscribed (0.8×, below 90%), so it is cancelled and money is refunded.")])

lesson("ipo-apply-strategy", "When to Apply: IPO Strategy",
       "The short-term (listing-gain) rules from class: GMP, retail size, allotment chance and multiple accounts.", 9,
       f"""
<p>This strategy is for the <strong>short term</strong>: sell on listing day for a quick gain. Check three things on the <strong>last day</strong> of the IPO: GMP, retail size and retail subscription.</p>

<h2>GMP (grey market premium)</h2>
<p>GMP is the unofficial premium at which IPO shares are traded informally before listing. It is a rumour-based estimate of the listing price.</p>
{table(["Example", "Value"], [["Issue price", "₹100"], ["GMP", "₹20"], ["GMP %", "20 ÷ 100 = <b>20%</b>"], ["Expected listing", "~₹120"]])}
{callout("warn", "GMP is not official", "The actual listing can differ from the GMP by 15% or more. Grey-market trading is unregulated, so treat GMP only as a signal.")}

<h2>The decision table</h2>
{table(["GMP", "Decision", "Accounts to use"], [
    ["Below 15%", "<b>AVOID</b>", "0, do not apply"],
    ["15% – 30%", "<b>Good</b>", "2 – 4"],
    ["30%+", "<b>Very good</b>", "4"],
], {(0, 1): "neg", (1, 1): "pos", (2, 1): "pos"})}
{callout("bad", "Golden rule", "If the GMP is below 15%, skip the IPO.")}

<h2>Calculating your allotment chance</h2>
<ol>
<li><strong>Retail size</strong> = issue size × retail % (e.g. ₹1,000 cr × 35% = ₹350 cr).</li>
<li><strong>Retail lots</strong> = retail size ÷ value of 1 lot (₹350 cr ÷ ₹15,000 ≈ 2.3 lakh winners).</li>
<li><strong>Chance with 1 account</strong> ≈ 1 ÷ retail subscription (at 50× ≈ 2%).</li>
<li><strong>Chance with N accounts</strong> ≈ 1 − (1 − chance)<sup>N</sup>.</li>
</ol>
{table(["Retail size", "Rating"], [["Below ₹300 cr", "Low chance"], ["₹300 – 500 cr", "Medium"], ["Above ₹500 cr", "High"]])}
<p>With a 35% retail quota, a retail size of ₹300 cr needs an IPO of about ₹850–900 cr. A ₹300 cr IPO gives retail only about ₹105 cr, so very few people get shares.</p>
{table(["Retail subscription", "1 account", "2 accounts", "4 accounts"], [
    ["10×", "~10%", "~19%", "~34%"], ["30×", "~3.3%", "~6.6%", "~13%"],
    ["50×", "~2%", "~4%", "~8%"], ["100×", "~1%", "~2%", "~4%"]])}
<p>If the issue size is ₹2,000 cr or more, the HNI quota is also large, so HNIs can consider applying too. Strong QIB subscription is a good sign.</p>

<h2>Multiple accounts and minors</h2>
<ul>
<li><strong>1 PAN = 1 application.</strong> Two applications from the same PAN get all of them rejected.</li>
<li>Apply from <strong>different family members' PANs</strong>, <strong>1 lot each</strong>. Retail lottery winners get only 1 lot, so applying for 10 lots from one account does not raise your chance.</li>
<li>A <strong>minor's PAN + minor demat account</strong> (run by a guardian) can apply for IPOs and sell the allotted shares. Intraday and F&amp;O are not allowed. Other rules depend on the broker.</li>
<li>The money must come from the minor's own bank account. Not every bank supports UPI for minor accounts, so check first.</li>
</ul>

<h2>Things to keep in mind</h2>
<ul>
<li>A 30% GMP can still end in a loss on listing.</li>
<li>Look at the business, profit/loss and valuation too, not just the GMP.</li>
<li>Loss-making companies give retail only 10%, and carry more risk.</li>
<li>SME IPOs need more money and carry more risk.</li>
<li>Only apply with money you can afford to lose.</li>
</ul>
<p>Try these rules on a real IPO with the <a href="../tools/ipo.html">IPO Check tool</a>.</p>
""",
       ["GMP below 15% → avoid. 15–30% → 2–4 accounts. 30%+ → 4 accounts.",
        "Retail size = issue size × retail %. Below ₹300 cr means a low allotment chance.",
        "Chance ≈ 1 ÷ retail subscription per account; apply 1 lot per family PAN."],
       [("Issue price ₹200, GMP ₹24. Should you apply?", "GMP % = 24 ÷ 200 = 12%, which is below 15%, so avoid."),
        ("Retail subscription is 50×. What is the chance with 4 accounts?", "About 1 − (0.98)⁴ ≈ 8%.")])

lesson("ipo-rhp-analysis", "Long-Term IPO Analysis: Reading the RHP",
       "If you plan to hold for a year or more, check the business, the numbers and the legal risks in the RHP.", 8,
       f"""
<p>For the short term, GMP, retail size and subscription are enough. To hold for <strong>a year or more</strong>, you need to understand the company's fundamentals, and they are all in the <strong>RHP</strong>.</p>
{table(["RHP section", "What it covers", "Read it for"], [
    ["II · Risk factors", "The company's main risks", "Read the top 10 risks"],
    ["III · Introduction", "The offer, objects of the issue, basis for the price", "Where the money goes"],
    ["<b>IV · About our company</b>", "Industry, business, management, promoters", "<b>Understand the business</b>"],
    ["<b>V · Financial information</b>", "Restated financial statements", "<b>Understand the numbers</b>"],
    ["<b>VI · Legal and other information</b>", "Litigation, approvals", "<b>Understand the risks</b>"],
    ["VII · Offer structure", "Quota percentages", "Retail %"],
])}

<h2>Section IV: the business</h2>
{table(["Check", "Green flag", "Red flag"], [
    ["Industry growth", "Industry growing 10%+", "Slow or shrinking industry"],
    ["What it sells", "Simple, easy to understand", "Hard to understand"],
    ["Market position", "A top 3–5 player", "Many competitors, small company"],
    ["Customer concentration", "Top 10 customers below 50% of sales", "Depends on one or two customers"],
    ["Management", "Experienced, clean record", "Frequent changes, legal cases"],
    ["Promoter holding after IPO", "50%+", "Promoters selling a large stake"],
])}

<h2>Section V: the numbers</h2>
{table(["Item", "Meaning", "Good", "Bad"], [
    ["<b>Revenue growth</b>", "How fast sales are growing", "15%+ a year", "Erratic or falling"],
    ["<b>PAT (net profit)</b>", "Profit after all expenses", "Rising every year", "Falling or a loss"],
    ["<b>EBITDA margin</b>", "Operating profit %", "Stable or rising", "Falling"],
    ["<b>ROE / ROCE</b>", "Return on equity / capital", "15%+", "Below 10%"],
    ["<b>Debt / equity</b>", "Borrowing vs own money", "Below 0.5", "Above 1"],
    ["<b>Operating cash flow</b>", "Real cash from the business", "Positive", "Repeatedly negative"],
    ["<b>P/E ratio</b>", "Price ÷ earnings per share", "Lower than peers", "Much higher than peers"],
    ["<b>Objects of the issue</b>", "Where the fresh-issue money goes", "Capex, growth, repaying debt", "Mostly OFS"],
])}
{callout("info", "Formulas", "<b>P/E</b> = share price ÷ EPS. <b>EPS</b> = net profit ÷ total shares. <b>Market cap</b> = share price × total shares after the IPO.")}

<h2>Section VI: legal risks</h2>
{table(["Check", "Green flag", "Red flag"], [
    ["Criminal cases against the company", "None", "Any"],
    ["Tax / regulatory cases", "Below 1–2% of net worth", "Large amounts"],
    ["SEBI or exchange action against promoters", "None", "Any"],
    ["Government approvals and licences", "All in place", "Pending or expired"],
])}
{callout("good", "Score it", "The <a href='../tools/ipo.html'>IPO Check tool</a> includes an 8-point long-term checklist built from these tables. 6 or more green flags is a strong company.")}
""",
       ["For long-term holding, read RHP Sections IV (business), V (financials) and VI (legal).",
        "Look for revenue growth 15%+, rising profit, ROE 15%+, low debt and positive cash flow.",
        "Red flags: one-customer dependence, mostly OFS, large legal cases, promoters selling heavily."],
       [("Which RHP section has the restated financial statements?", "Section V, Financial information."),
        ("A company's debt / equity ratio is 1.4. Green or red flag?", "Red flag: above 1 means it relies heavily on borrowing.")])


# ---------------------------- Part 6 · Mutual funds ----------------------------

lesson("mutual-fund-basics", "Mutual Fund Basics",
       "Save first, let compounding work, and understand the main types of fund and plan.", 8,
       f"""
<p>A <strong>mutual fund</strong> pools money from many people and invests it in stocks, bonds, gold, silver or a mix. A professional (or an index) decides what to buy, and you own units of the fund.</p>

<h2>Save first, then spend</h2>
<p>Most people save whatever is left after spending. A better habit is to <strong>save and invest first, then spend the rest</strong>.</p>
{table(["Approach", "Formula", "Result"], [
    ["Usual way", "Income − expenses = savings", "Little or nothing is saved"],
    ["Better way", "Income − savings = expenses", "Savings happen every month"],
], {(1, 2): "pos"})}

<h2>The Rule of 72</h2>
<p><strong>Years for money to double ≈ 72 ÷ yearly return.</strong> At 12% it doubles in about 6 years; at 8% in about 9. Starting early gives you more doublings: ₹1 lakh at 12% becomes about ₹2 lakh in 6 years, ₹4 lakh in 12, ₹8 lakh in 18 and ₹16 lakh in 24.</p>
{callout("info", "Compounding needs time", "The famous investor Rakesh Jhunjhunwala is reported to have started with about ₹5,000 in 1985 and built wealth of tens of thousands of crores over nearly four decades, by managing money well and staying invested (approximate figures).")}

<h2>Active vs passive funds</h2>
{table(["", "Active fund", "Passive fund / ETF"], [
    ["What it does", "A manager and research team buy and sell to beat the market", "Copies an index (Nifty, Sensex) or gold"],
    ["Charges (expense ratio)", "Higher, about 0.5–2% a year", "Low, about 0.05–0.5% a year"],
    ["Results", "Most active large-cap funds in India have failed to beat their index over the long run", "Index return minus a small fee"],
    ["Use when", "A fund has clearly beaten its benchmark over 5+ years", "The default choice, especially for large caps"],
])}
<p><small>ETFs trade on NSE and BSE like shares. They have the lowest charges, but you need a demat account and pay brokerage.</small></p>

<h2>Plan and option choices</h2>
{cards([("g", "Direct, not regular", "Regular plans are sold through an agent and cost more every year. Direct plans are bought straight from the fund house or a direct app. If you can choose on your own, pick direct."),
        ("g", "Growth, not IDCW", "Growth keeps the earnings inside the fund so they compound, and you pay tax only when you sell. IDCW (dividend) pays earnings out, and each payout is taxed."),
        ("a", "Avoid NFOs", "A new fund offer has no track record to judge. Prefer funds with at least 5 years of history.")], 3)}
""",
       ["Pay yourself first: income − savings = expenses.",
        "Rule of 72: money doubles in about 72 ÷ return years. Start early.",
        "Prefer low-cost index funds, direct plans and the growth option; avoid NFOs."],
       [("At 9% a year, roughly how long does money take to double?", "72 ÷ 9 = about 8 years."),
        ("Why is the growth option usually better than IDCW?", "Earnings stay invested and compound, and tax is paid only when you sell.")])

lesson("investing-in-mutual-funds", "How to Invest: SIP, Allocation & Emergency Fund",
       "When to use SIP, lump sum, STP or SWP; how to split money by age; and why the emergency fund comes first.", 9,
       f"""
<h2>Ways to invest</h2>
{table(["Method", "What it is", "When to use"], [
    ["<b>SIP</b>", "A fixed amount every month, automatically", "Always; best for salaried people"],
    ["<b>Lump sum</b>", "A large amount at once", "When the market is down"],
    ["<b>STP</b>", "Move money in steps from a debt fund to an equity fund", "When you have a lump sum but want to enter slowly"],
    ["<b>SWP</b>", "Withdraw a fixed amount every month", "For regular income, such as in retirement"],
])}
{callout("bad", "The biggest mistake", "Stopping SIPs or withdrawing when the market falls. A fall is exactly when your SIP buys more units cheaply.")}
<p><strong>Tax harvesting:</strong> you can sell and rebuy each year to use the tax-free limit on long-term equity gains (₹1.25 lakh a year under the rules from 2024; check the current limit). But never hold on to a bad investment just to save tax: if it is time to exit, exit.</p>

<h2>What really matters: return after inflation</h2>
<p>With inflation around 5% a year, an investment that earns 7.5% grows your buying power by only about 2.5%. A savings account at 3% actually <em>loses</em> buying power. Rough long-term figures from the session (before tax, not guaranteed):</p>
<div class="bars">
  <div class="bar"><span>Equity mutual funds ~12%</span><div class="track"><div class="fill" style="width:60%;background:#34475b">+7% real</div></div></div>
  <div class="bar"><span>Gold &amp; silver ~12.5%</span><div class="track"><div class="fill" style="width:62%;background:#34475b">+7.5% real</div></div></div>
  <div class="bar"><span>Land &amp; property ~8.5%</span><div class="track"><div class="fill" style="width:42%;background:#34475b">+3.5% real</div></div></div>
  <div class="bar"><span>Fixed deposit ~7.5%</span><div class="track"><div class="fill" style="width:37%;background:#34475b">+2.5% real</div></div></div>
  <div class="bar"><span>Savings account ~3%</span><div class="track"><div class="fill" style="width:15%;background:{R}">−2% real</div></div></div>
</div>
<p><strong>Bonds vs debentures:</strong> bonds pay fixed interest and are usually backed by assets or the government; RBI rate changes move their price. Debentures pay more (12–14%) because they are riskier and often unsecured. <strong>Always keep some gold and silver</strong>: they often hold up when stocks fall, and gold/silver ETFs or funds are the easiest way to own them.</p>

<h2>Split your money by age: equity = 100 − age</h2>
<p>Put <strong>100 minus your age</strong> in equity, and split the rest roughly half in gold and silver and half in bonds or debt funds. A 30-year-old would hold about 70% equity, 15% gold and silver, 15% bonds. Adjust to your comfort with risk.</p>
{callout("good", "Rebalancing", "Treat the bond part as a reserve. When the market falls sharply, move some from bonds into equity to buy cheaply. Keep this separate from your emergency fund.")}

<h2>Emergency fund first</h2>
<p>Before investing, keep <strong>6–18 months of expenses</strong> in a <strong>liquid fund</strong>. It covers a job loss or medical need without selling investments at a bad time. You can withdraw in about a day, and it usually earns more than a savings account. Choose more months if your income is unstable, you have dependants or you are the only earner, and refill it after using it.</p>
<p>Try all of this with the <a href="../tools/mf.html">mutual fund calculators</a>.</p>
""",
       ["Use SIPs by default; never stop them because the market fell.",
        "Judge every investment by its return after inflation.",
        "Equity ≈ 100 − age; keep 6–18 months of expenses in a liquid fund first."],
       [("You are 40. Roughly how much should be in equity by the 100 − age rule?", "About 60%, with the remaining 40% split between gold/silver and bonds."),
        ("Where should the emergency fund be kept?", "In a liquid fund: easy to withdraw in about a day, and it earns more than a savings account.")])

lesson("choosing-mutual-funds", "Valuation, Fund Selection & Golden Rules",
       "Check whether the market is cheap, pick funds with a real track record, and follow ten simple rules.", 8,
       f"""
<h2>Is the market cheap or expensive?</h2>
<p>The <strong>Nifty 50 P/E ratio</strong> (price ÷ earnings) shows whether the market is cheap or expensive. Find today's figure on the NSE Indices website.</p>
{table(["Nifty P/E", "Market", "Action"], [
    ["Below 19", "Very cheap", "Invest more, consider a lump sum"],
    ["19 – 21", "Cheap", "Invest more"],
    ["21 – 23", "Fair", "Continue normal SIPs"],
    ["Above 23", "Overvalued", "Reduce SIPs, park money in bonds"],
], {(0, 1): "pos", (1, 1): "pos", (3, 1): "neg"})}
{callout("warn", "Check the basis", "These bands are from the session. NSE changed its P/E calculation in 2021, which lowered readings, so compare like with like. Reduce SIPs rather than stopping them.")}

<h2>Picking equity funds</h2>
<ol>
<li>On a fund screener (for example Tickertape), filter <strong>AUM above ₹1,000 crore</strong>, direct plan, growth option.</li>
<li>Sort by <strong>5-year CAGR</strong> and shortlist the top few.</li>
<li>Compare each with its <strong>benchmark</strong> and look at the fund manager's record.</li>
<li>Check <strong>5-year rolling returns vs the benchmark</strong> (for example on AdvisorKhoj). The fund should stay ahead most of the time.</li>
<li>If no active fund clearly beats its benchmark, choose a <strong>passive index fund</strong>.</li>
</ol>
<p><strong>Beta:</strong> a high-beta fund falls more when the market falls and rises more when it rises. Lower beta is steadier.</p>

<h2>Picking debt funds</h2>
<ol>
<li><strong>Banking &amp; PSU debt funds</strong> are among the safest debt funds; corporate bond funds come next.</li>
<li>Filter <strong>AUM above ₹1,000 crore</strong> and check 5-year returns.</li>
<li>Skip dividend (IDCW) schemes; select <strong>growth</strong>.</li>
</ol>

<h2>Useful websites</h2>
{table(["Site", "Use it for"], [
    ["Tickertape", "Fund screener: AUM, 5-year CAGR, expense ratio"],
    ["AdvisorKhoj", "Rolling returns vs benchmark"],
    ["Value Research, Morningstar India", "Fund ratings, portfolios and comparisons"],
    ["NSE Indices (niftyindices.com)", "Nifty 50 P/E and index data"],
    ["AMFI (amfiindia.com)", "Official NAVs, fund data and investor education"],
])}

<h2>Ten golden rules</h2>
<ul class="checklist">
<li>Save and invest first, spend the rest.</li>
<li>Build the emergency fund before investing.</li>
<li>Choose direct plans and the growth option.</li>
<li>Prefer index funds unless an active fund clearly beats its benchmark.</li>
<li>Avoid NFOs and dividend (IDCW) schemes.</li>
<li>Never stop SIPs because the market fell.</li>
<li>Always hold some gold and silver.</li>
<li>Rebalance: move from bonds to equity when markets are cheap.</li>
<li>Don't hold a bad investment just to save tax.</li>
<li>Review your assets, liabilities and net worth regularly.</li>
</ul>
""",
       ["Nifty P/E below 21 → invest more; above 23 → reduce SIPs (but don't stop).",
        "Choose funds with AUM above ₹1,000 cr, a 5-year record and rolling returns ahead of the benchmark.",
        "When no active fund clearly wins, an index fund is the sensible default."],
       [("Nifty P/E is 24. What does the table suggest?", "The market looks overvalued: reduce SIPs and park extra money in bonds, but do not stop SIPs."),
        ("Which check shows whether a fund beats its benchmark consistently?", "5-year rolling returns compared with the benchmark.")])

# ---------------------------- Financial planner ----------------------------
UI.update(
    nav_pl="Planner", pl_title="Financial planner", pl_eyebrow="Financial planner",
    pl_desc="Plan your money in one page: surplus, emergency fund, investment mix, retirement projection, goals and net worth.",
    pl_sub="Change any number below and the whole plan updates.",
    pl_band_h="Put it all together in one plan", pl_band_p="The financial planner turns your income and expenses into an emergency fund, an investment mix, a retirement projection and a SIP for every goal.",
    pl_band_btn="Open the planner →",
    pl_k_sur="Monthly surplus", pl_k_rate="Savings rate", pl_k_inv="Invested each month", pl_k_corp="Corpus at retirement",
    pl_s_you="About you", pl_s_ef="Emergency fund", pl_s_plans="Plans", pl_s_mix="Your mix", pl_s_future="Projection",
    pl_s_goals="Goals", pl_s_nw="Net worth", pl_s_check="Checklist",
    pl_you_cap="Sample figures are filled in. Replace them with your own.",
    pl_f_age="Age", pl_f_retire="Retirement age", pl_f_inc="Monthly take-home income (₹)", pl_f_exp="Monthly expenses (₹)",
    pl_f_emi="Monthly loan EMIs (₹)", pl_f_have="Investments you already have (₹)", pl_f_infl="Inflation (% a year)",
    pl_f_step="SIP step-up each year (%)", pl_pay_h="Pay yourself first",
    pl_ef_months="Months to cover", pl_ef_cur="Already saved (₹)", pl_ef_pct="Share of surplus to it until full (%)",
    pl_ef_note="Keep it in a liquid fund: withdrawable in about a day, earns more than a savings account. Use it only for real emergencies.",
    pl_plans_h="Pick a plan, then make it yours",
    pl_plans_p="Three ready-made plans based on your age. Choose one to fill in your mix, then change any number below. Editing a number turns it into your custom plan.",
    pl_inv_ov="Monthly investment (₹, blank = all of surplus left)", pl_auto="Auto", pl_pe="Today's Nifty P/E (optional)",
    pl_lg_corp="Corpus", pl_lg_real="In today's money", pl_lg_in="Amount you put in",
    pl_pf_corp="Corpus at retirement", pl_pf_real="In today's money", pl_pf_in="Total you put in",
    pl_pf_dbl="Doubles every (Rule of 72)", pl_pf_swp="Monthly income at 4% a year withdrawal",
    pl_proj_note="Assumes steady returns, which markets never give. Treat it as a rough guide.",
    pl_goals_p="Add what you are saving for. Costs are in today's money; the planner adds inflation.", pl_add_goal="+ Add goal",
    pl_nw_p="List what you own and what you owe. Review it every few months. Mark items that lose value over time, like a car.",
    pl_assets="Assets", pl_liabs="Liabilities", pl_add_asset="+ Add asset", pl_add_loan="+ Add loan",
    pl_saved="Your plan is saved only in this browser. Nothing is sent anywhere.", pl_reset="Reset to sample figures",
)
JS.update(
    p_lc="Large cap · Nifty 50 index fund", p_mc="Mid cap · Nifty Next 50 / midcap fund", p_sc="Small or flexi cap · active fund",
    p_gd="Gold ETF or fund", p_sv="Silver ETF or fund", p_bp="Banking and PSU debt fund", p_cb="Corporate bond fund",
    p_eq="Equity", p_gs="Gold and silver", p_bd="Bonds / debt", p_eq_s="equity", p_gs_s="gold/silver", p_bd_s="bonds",
    p_safe="Safe", p_bal="Balanced", p_grow="Growth", p_rec="Recommended",
    p_safe_d="For low risk comfort or a goal within 5 years. More bonds, less small cap.",
    p_bal_d="The session rule. Good default for most people.",
    p_grow_d="For long horizons and high risk comfort. Expect bigger ups and downs.",
    p_safe_p=["Equity = 100 − age − 15", "Gold and silver 40% of the rest", "Mostly banking and PSU debt"],
    p_bal_p=["Equity = 100 − age", "Rest split half gold and silver, half bonds", "Index funds as the core"],
    p_grow_p=["Equity = 100 − age + 15", "More mid and small cap", "Stay invested through falls"],
    p_use="Use this plan", p_inuse="In use", p_custom="Custom",
    p_custom_note="<b>You are on a custom plan.</b> Pick a plan above to start again from it.", p_age_note="Percentages are for age {a}.",
    p_th_where="Where", p_th_share="Share %", p_th_ret="Return % a year", p_th_month="Monthly",
    p_g_goal="Goal", p_g_cost="Cost today (₹)", p_g_years="In years", p_g_future="Future cost", p_g_sip="SIP needed",
    p_a_asset="Asset", p_a_value="Value (₹)", p_a_dep="Loses value?", p_l_loan="Loan", p_l_out="Outstanding (₹)",
    p_tot_a="Total assets", p_tot_l="Total liabilities",
    p_chk=["Term life insurance (about 10–15× yearly income)", "Health insurance for the family", "Emergency fund in a liquid fund",
           "Direct plans, growth option", "Funds with AUM above ₹1,000 Cr and 5-year record", "Index funds as the core of equity",
           "Some gold and silver always", "No NFOs or dividend (IDCW) schemes", "SIPs automated on salary day",
           "Rebalance once a year", "Never stop SIPs when the market falls", "Review net worth every few months"],
    p_pay_bad="Your expenses and EMIs are more than your income. Cut spending or loans before investing.",
    p_pay="Income {i} − investments {v} = <b>{l}</b> left to spend. You save <b>{r}%</b> of income",
    p_pay_lo=". Aim for at least 20%.", p_pay_hi=". Excellent.", p_pay_ok=". Good.",
    p_ef_build="Build {a} more for your emergency fund", p_ef_full="Your emergency fund is full",
    p_ef_target="<b>Target:</b> {m} months × {e} = <b>{t}</b>",
    p_ef_fill="Putting <b>{a}</b> a month into a liquid fund fills it in about <b>{n} months</b>. After that, this money moves to investments.",
    p_ef_set="Set a share of surplus to fill it.", p_ef_done="Done. Refill it if you ever use it.",
    p_mixH="{e}% equity, {g}% gold and silver, {b}% bonds", p_mix_bad="Shares add up to {t}%. Make them total 100%.",
    p_mix_ok="Total 100%.", p_mix_ret="Expected blended return: <b>{r}%</b> a year.",
    p_pe_none="Add today's Nifty P/E to see if the market is cheap or expensive.",
    p_pe_vc="Nifty P/E {p}: very cheap. Consider a lump sum or moving some bonds into equity.",
    p_pe_c="Nifty P/E {p}: cheap. A good time to invest more in equity.",
    p_pe_f="Nifty P/E {p}: fair. Continue normal SIPs.",
    p_pe_o="Nifty P/E {p}: overvalued. Consider reducing equity SIPs for now and putting more into bonds. Don't stop completely.",
    p_corpL="Corpus at {a}", p_futH="By {a} you could have about {c}", p_years="{y} years",
    p_hTitle="Invest {i} a month to reach {c} by {a}", p_hFix="Fix your monthly surplus first",
    p_hSub="Age {a} · {p} plan · {r}% expected return · {f}% inflation",
    p_goalH="Your goals need {a} a month", p_goals="Goals", p_g_ok="Covered.",
    p_g_ok2="Your monthly investment of {i} is enough, at a {r}% return. Goals within 5 years are safer in debt funds.",
    p_g_short="Short by {a} a month.", p_g_short2="Invest more, push goals later, or lower their cost.",
    p_nwH="Net worth: {a}", p_nw_dep=" ({a} of assets lose value)",
    p_dg=["Child's higher education", "House down payment", "Car"], p_da=["Savings and FD", "Mutual funds", "Gold", "Car"],
    p_dl="Car loan", p_new_goal="New goal", p_new_asset="New asset", p_new_loan="New loan",
)
