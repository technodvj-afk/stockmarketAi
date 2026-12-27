// Position-size calculator: fixed % risk, quantity, and target at the chosen reward:risk.
(function () {
  const T = window.I18N || {};
  const t = (k, v = {}) => (T[k] || k).replace(/\{(\w+)\}/g, (_, x) => v[x]);
  const $ = id => document.getElementById(id);
  const inr = v => "₹" + v.toLocaleString("en-IN", { maximumFractionDigits: 2 });
  function calc() {
    const side = $("c-side").value, cap = +$("c-cap").value, riskPct = +$("c-risk").value;
    const entry = +$("c-entry").value, stop = +$("c-stop").value, rr = +$("c-rr").value, out = $("c-out");
    const perShare = side === "long" ? entry - stop : stop - entry;
    if (!(cap > 0 && riskPct > 0 && entry > 0 && stop > 0)) { out.innerHTML = `<p class="err">${t("c_err")}</p>`; return; }
    if (perShare <= 0) { out.innerHTML = `<p class="err">${t(side === "long" ? "c_err_long" : "c_err_short")}</p>`; return; }
    const maxRisk = cap * riskPct / 100;
    let qty = Math.floor(maxRisk / perShare);
    const capped = qty > Math.floor(cap / entry);
    if (capped) qty = Math.floor(cap / entry);
    const target = side === "long" ? entry + rr * perShare : entry - rr * perShare;
    out.innerHTML = `
      <div class="line"><span>${t("c_max")}</span><b>${inr(maxRisk)}</b></div>
      <div class="line"><span>${t("c_ps")}</span><b>${inr(perShare)}</b></div>
      <div class="line"><span>${t(side === "long" ? "c_qty_l" : "c_qty_s")}</span><b>${qty.toLocaleString("en-IN")}</b></div>
      <div class="line"><span>${t("c_val")}</span><b>${inr(qty * entry)}</b></div>
      <div class="line"><span>${t("c_loss")}</span><b style="color:#dc2626">− ${inr(qty * perShare)}</b></div>
      <div class="line"><span>${t("c_tgt", { rr })}</span><b style="color:#16a34a">${inr(target)}</b></div>
      <div class="line"><span>${t("c_prof")}</span><b style="color:#16a34a">+ ${inr(qty * perShare * rr)}</b></div>
      ${capped ? `<p style="margin-top:10px;color:#d97706;font-size:.9rem">${t("c_cap")}</p>` : ""}
      <p style="margin-top:10px;color:#64748b;font-size:.82rem">${t("c_ex")}</p>`;
  }
  ["c-side", "c-cap", "c-risk", "c-entry", "c-stop", "c-rr"].forEach(id => $(id).addEventListener("input", calc));
  calc();
})();
