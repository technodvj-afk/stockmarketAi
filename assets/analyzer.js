// AI trend insight demo: simulated prices + indicator-based reading. Text comes from window.I18N.
(function () {
  const T = window.I18N || {};
  const f = (k, v) => (T[k] || k).replace(/\{(\w+)\}/g, (_, x) => v[x]);
  const STOCKS = [
    { sym: "RELIANCE", name: "Reliance Industries", base: 1290 },
    { sym: "TCS", name: "Tata Consultancy Services", base: 3450 },
    { sym: "HDFCBANK", name: "HDFC Bank", base: 1720 },
    { sym: "INFY", name: "Infosys", base: 1580 },
    { sym: "ICICIBANK", name: "ICICI Bank", base: 1290 },
    { sym: "ITC", name: "ITC", base: 410 },
  ];
  STOCKS.forEach(s => {
    let p = s.base; const drift = (Math.random() - 0.5) * 0.006;
    s.history = Array.from({ length: 60 }, () => (p *= 1 + drift + (Math.random() - 0.5) * 0.04));
  });
  let selected = STOCKS[0];
  const last = a => a[a.length - 1];
  const inr = v => "₹" + v.toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const pct = s => (last(s.history) / s.history[s.history.length - 2] - 1) * 100;

  function renderWatchlist() {
    const box = document.getElementById("watchlist");
    box.innerHTML = STOCKS.map(s => {
      const c = pct(s);
      return `<div class="stock ${s === selected ? "active" : ""}" data-sym="${s.sym}">
        <div><div class="sym">${s.sym}</div><div class="name">${s.name}</div></div>
        <div class="price">${inr(last(s.history))}
          <div class="${c >= 0 ? "up" : "down"}">${c >= 0 ? "+" : ""}${c.toFixed(2)}%</div></div></div>`;
    }).join("");
    box.querySelectorAll(".stock").forEach(el => el.onclick = () => {
      selected = STOCKS.find(s => s.sym === el.dataset.sym);
      document.getElementById("insight").classList.add("hidden");
      renderWatchlist(); drawChart();
    });
  }

  function drawChart() {
    const cv = document.getElementById("chart"), ctx = cv.getContext("2d");
    const h = selected.history, min = Math.min(...h), max = Math.max(...h), pad = 20;
    const x = i => pad + (i / (h.length - 1)) * (cv.width - 2 * pad);
    const y = v => cv.height - pad - ((v - min) / (max - min || 1)) * (cv.height - 2 * pad);
    const up = last(h) >= h[0], color = up ? "#4ade80" : "#f87171";
    ctx.clearRect(0, 0, cv.width, cv.height);
    ctx.beginPath();
    h.forEach((v, i) => i ? ctx.lineTo(x(i), y(v)) : ctx.moveTo(x(i), y(v)));
    ctx.strokeStyle = color; ctx.lineWidth = 2.5; ctx.stroke();
    ctx.lineTo(x(h.length - 1), cv.height - pad); ctx.lineTo(x(0), cv.height - pad);
    ctx.fillStyle = color + "22"; ctx.fill();
    document.getElementById("chart-title").textContent = f("days", { s: selected.sym });
    document.getElementById("chart-price").innerHTML = `<span class="${up ? "up" : "down"}">${inr(last(h))}</span>`;
  }

  const sma = (a, n) => a.slice(-n).reduce((p, q) => p + q, 0) / n;
  function rsi(a, n = 14) {
    let g = 0, l = 0;
    for (let i = a.length - n; i < a.length; i++) { const d = a[i] - a[i - 1]; d > 0 ? (g += d) : (l -= d); }
    return l === 0 ? 100 : 100 - 100 / (1 + g / l);
  }

  function analyze(s) {
    const h = s.history, price = last(h), s10 = sma(h, 10), s30 = sma(h, 30), r = rsi(h);
    const mom = (price / h[h.length - 20] - 1) * 100;
    const rets = h.slice(1).map((v, i) => v / h[i] - 1);
    const mean = rets.reduce((p, q) => p + q, 0) / rets.length;
    const vol = Math.sqrt(rets.reduce((p, q) => p + (q - mean) ** 2, 0) / rets.length) * Math.sqrt(252) * 100;
    let score = 0; const notes = [], ma = { a: inr(s10), b: inr(s30) }, rv = { r: r.toFixed(0) }, mv = { m: mom.toFixed(1) };
    if (s10 > s30) { score++; notes.push(f("up_ma", ma)); } else { score--; notes.push(f("dn_ma", ma)); }
    if (r > 70) { score--; notes.push(f("rsi_hi", rv)); } else if (r < 30) { score++; notes.push(f("rsi_lo", rv)); } else notes.push(f("rsi_mid", rv));
    if (mom > 3) { score++; notes.push(f("mom_up", mv)); } else if (mom < -3) { score--; notes.push(f("mom_dn", mv)); } else notes.push(f("mom_flat", mv));
    notes.push(f("vol", { v: vol.toFixed(0), k: T[vol > 45 ? "vol_hi" : vol > 25 ? "vol_mid" : "vol_lo"] }));
    const view = score >= 2 ? "Bullish" : score <= -2 ? "Bearish" : "Neutral";
    return { view, conf: Math.min(95, 50 + Math.abs(score) * 15), notes };
  }

  document.getElementById("analyze").onclick = () => {
    const box = document.getElementById("insight");
    box.classList.remove("hidden");
    box.textContent = f("analyzing", { s: selected.sym });
    setTimeout(() => {
      const a = analyze(selected);
      box.innerHTML = `<strong>${f("view", { s: selected.sym })}</strong>
        <span class="badge ${a.view}">${T[a.view]}</span> (${f("conf", { c: a.conf })})
        <ul>${a.notes.map(n => `<li>${n}</li>`).join("")}</ul>`;
    }, 700);
  };

  setInterval(() => {
    STOCKS.forEach(s => { s.history.push(last(s.history) * (1 + (Math.random() - 0.5) * 0.01)); s.history.shift(); });
    renderWatchlist(); drawChart();
  }, 3000);
  renderWatchlist(); drawChart();
})();
