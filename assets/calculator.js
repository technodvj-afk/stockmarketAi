// Position-size calculator: fixed % risk, shares to buy, and target at the chosen reward:risk.
(function () {
  const $ = id => document.getElementById(id);
  const inr = v => "₹" + v.toLocaleString("en-IN", { maximumFractionDigits: 2 });
  function calc() {
    const side = $("c-side").value, cap = +$("c-cap").value, riskPct = +$("c-risk").value;
    const entry = +$("c-entry").value, stop = +$("c-stop").value, rr = +$("c-rr").value;
    const out = $("c-out");
    const perShare = side === "long" ? entry - stop : stop - entry;
    if (!(cap > 0 && riskPct > 0 && entry > 0 && stop > 0)) { out.innerHTML = '<p class="err">Enter positive numbers in every field.</p>'; return; }
    if (perShare <= 0) {
      out.innerHTML = `<p class="err">For a ${side} trade the stop-loss must be ${side === "long" ? "below" : "above"} the entry.</p>`; return;
    }
    const maxRisk = cap * riskPct / 100;
    let qty = Math.floor(maxRisk / perShare);
    const affordable = Math.floor(cap / entry);
    const capped = qty > affordable;
    if (capped) qty = affordable;
    const target = side === "long" ? entry + rr * perShare : entry - rr * perShare;
    out.innerHTML = `
      <div class="line"><span>Max risk allowed</span><b>${inr(maxRisk)}</b></div>
      <div class="line"><span>Risk per share</span><b>${inr(perShare)}</b></div>
      <div class="line"><span>Shares to ${side === "long" ? "buy" : "sell"}</span><b>${qty.toLocaleString("en-IN")}</b></div>
      <div class="line"><span>Position value</span><b>${inr(qty * entry)}</b></div>
      <div class="line"><span>Loss if stop-loss hits</span><b style="color:#dc2626">− ${inr(qty * perShare)}</b></div>
      <div class="line"><span>Target price (1 : ${rr})</span><b style="color:#16a34a">${inr(target)}</b></div>
      <div class="line"><span>Profit if target hits</span><b style="color:#16a34a">+ ${inr(qty * perShare * rr)}</b></div>
      ${capped ? '<p style="margin-top:10px;color:#d97706;font-size:.9rem">Quantity limited by your capital (no leverage assumed).</p>' : ""}
      <p style="margin-top:10px;color:#64748b;font-size:.82rem">Excludes brokerage, taxes and slippage.</p>`;
  }
  ["c-side", "c-cap", "c-risk", "c-entry", "c-stop", "c-rr"].forEach(id => $(id).addEventListener("input", calc));
  calc();
})();
