// Simulated stock data + a lightweight "AI" that reads technical indicators.
const STOCKS = [
  { sym: "AAPL", name: "Apple Inc.", base: 195 },
  { sym: "MSFT", name: "Microsoft", base: 420 },
  { sym: "NVDA", name: "NVIDIA", base: 130 },
  { sym: "TSLA", name: "Tesla", base: 250 },
  { sym: "AMZN", name: "Amazon", base: 185 },
  { sym: "GOOGL", name: "Alphabet", base: 170 },
];

// Random-walk price history (60 days) for each stock
STOCKS.forEach(s => {
  let p = s.base, drift = (Math.random() - 0.5) * 0.006;
  s.history = Array.from({ length: 60 }, () => (p *= 1 + drift + (Math.random() - 0.5) * 0.04));
});

let selected = STOCKS[0];
const last = a => a[a.length - 1];
const pct = s => ((last(s.history) / s.history[s.history.length - 2] - 1) * 100);

function renderWatchlist() {
  document.getElementById("watchlist").innerHTML = STOCKS.map(s => {
    const c = pct(s);
    return `<div class="stock ${s === selected ? "active" : ""}" data-sym="${s.sym}">
      <div><div class="sym">${s.sym}</div><div class="name">${s.name}</div></div>
      <div class="price">$${last(s.history).toFixed(2)}
        <div class="${c >= 0 ? "up" : "down"}">${c >= 0 ? "+" : ""}${c.toFixed(2)}%</div></div>
    </div>`;
  }).join("");
  document.querySelectorAll(".stock").forEach(el =>
    el.onclick = () => { selected = STOCKS.find(s => s.sym === el.dataset.sym); render(); });
}

function drawChart() {
  const cv = document.getElementById("chart"), ctx = cv.getContext("2d");
  const h = selected.history, min = Math.min(...h), max = Math.max(...h), pad = 20;
  const x = i => pad + (i / (h.length - 1)) * (cv.width - 2 * pad);
  const y = v => cv.height - pad - ((v - min) / (max - min || 1)) * (cv.height - 2 * pad);
  const color = last(h) >= h[0] ? "#4ade80" : "#f87171";
  ctx.clearRect(0, 0, cv.width, cv.height);

  ctx.beginPath();
  h.forEach((v, i) => i ? ctx.lineTo(x(i), y(v)) : ctx.moveTo(x(i), y(v)));
  ctx.strokeStyle = color; ctx.lineWidth = 2.5; ctx.stroke();
  ctx.lineTo(x(h.length - 1), cv.height - pad); ctx.lineTo(x(0), cv.height - pad);
  ctx.fillStyle = color + "22"; ctx.fill();

  document.getElementById("chart-title").textContent = `${selected.sym} · 60 days`;
  document.getElementById("chart-price").innerHTML =
    `<span class="${color === "#4ade80" ? "up" : "down"}">$${last(h).toFixed(2)}</span>`;
}

// --- "AI" analysis: moving averages, RSI, momentum, volatility ---
const sma = (a, n) => a.slice(-n).reduce((x, y) => x + y, 0) / n;
function rsi(a, n = 14) {
  let g = 0, l = 0;
  for (let i = a.length - n; i < a.length; i++) {
    const d = a[i] - a[i - 1]; d > 0 ? (g += d) : (l -= d);
  }
  return l === 0 ? 100 : 100 - 100 / (1 + g / l);
}

function analyze(s) {
  const h = s.history, price = last(h);
  const s10 = sma(h, 10), s30 = sma(h, 30), r = rsi(h);
  const mom = (price / h[h.length - 20] - 1) * 100;
  const rets = h.slice(1).map((v, i) => v / h[i] - 1);
  const mean = rets.reduce((a, b) => a + b, 0) / rets.length;
  const vol = Math.sqrt(rets.reduce((a, b) => a + (b - mean) ** 2, 0) / rets.length) * Math.sqrt(252) * 100;

  let score = 0; const notes = [];
  if (s10 > s30) { score++; notes.push(`Short-term average ($${s10.toFixed(2)}) is above long-term ($${s30.toFixed(2)}) — uptrend.`); }
  else { score--; notes.push(`Short-term average ($${s10.toFixed(2)}) is below long-term ($${s30.toFixed(2)}) — downtrend.`); }
  if (r > 70) { score--; notes.push(`RSI is ${r.toFixed(0)} — looks overbought, a pullback is possible.`); }
  else if (r < 30) { score++; notes.push(`RSI is ${r.toFixed(0)} — looks oversold, a bounce is possible.`); }
  else notes.push(`RSI is ${r.toFixed(0)} — neither overbought nor oversold.`);
  if (mom > 3) { score++; notes.push(`Strong momentum: +${mom.toFixed(1)}% over 20 days.`); }
  else if (mom < -3) { score--; notes.push(`Weak momentum: ${mom.toFixed(1)}% over 20 days.`); }
  else notes.push(`Flat momentum: ${mom.toFixed(1)}% over 20 days.`);
  notes.push(`Annualized volatility is ${vol.toFixed(0)}% — ${vol > 45 ? "high risk" : vol > 25 ? "moderate risk" : "low risk"}.`);

  const view = score >= 2 ? "Bullish" : score <= -2 ? "Bearish" : "Neutral";
  const conf = Math.min(95, 50 + Math.abs(score) * 15);
  return { view, conf, notes };
}

document.getElementById("analyze").onclick = () => {
  const box = document.getElementById("insight");
  box.classList.remove("hidden");
  box.innerHTML = "🤖 Analyzing " + selected.sym + "…";
  setTimeout(() => {
    const a = analyze(selected);
    box.innerHTML = `<strong>AI view on ${selected.sym}:</strong>
      <span class="badge ${a.view}">${a.view}</span> (${a.conf}% confidence)
      <ul>${a.notes.map(n => `<li>${n}</li>`).join("")}</ul>`;
  }, 700);
};

function render() {
  renderWatchlist(); drawChart();
  document.getElementById("insight").classList.add("hidden");
}

// Live ticking prices every 3 seconds
setInterval(() => {
  STOCKS.forEach(s => s.history.push(last(s.history) * (1 + (Math.random() - 0.5) * 0.01)) && s.history.shift());
  renderWatchlist(); drawChart();
}, 3000);

render();
