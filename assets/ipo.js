// IPO Check: applies the course's short-term rules (GMP, retail size, allotment chance)
// and scores the long-term RHP checklist. Text comes from window.I18N.
(function () {
  const T = window.I18N || {};
  const t = (k, v = {}) => (T[k] || k).replace(/\{(\w+)\}/g, (_, x) => v[x]);
  const $ = id => document.getElementById(id);
  const num = id => parseFloat($(id).value);
  const inr = v => "₹" + v.toLocaleString("en-IN", { maximumFractionDigits: 2 });
  const cr = v => t("cr", { v: v.toLocaleString("en-IN", { maximumFractionDigits: 1 }) });
  const pct = v => (v * 100 < 10 ? (v * 100).toFixed(1) : Math.round(v * 100)) + "%";
  const line = (k, v, color) => `<div class="line"><span>${k}</span><b${color ? ` style="color:${color}"` : ""}>${v}</b></div>`;

  $("i-profit").addEventListener("change", () => { $("i-retail").value = $("i-profit").value; calc(); });
  $("i-type").addEventListener("change", () => { $("i-lot").value = $("i-type").value === "sme" ? 120000 : 15000; calc(); });

  function calc() {
    const out = $("i-out");
    const price = num("i-price"), gmp = num("i-gmp"), size = num("i-size");
    const retailPct = num("i-retail"), lot = num("i-lot"), sub = num("i-sub");
    const accounts = Math.max(1, Math.round(num("i-acc") || 1));
    if (!(price > 0) || isNaN(gmp) || !(size > 0)) { out.innerHTML = `<p class="err">${t("i_err")}</p>`; return; }

    const g = gmp / price;
    const verdict = g < 0.15 ? "avoid" : g < 0.30 ? "apply" : "strong";
    const useAcc = verdict === "avoid" ? 0 : Math.min(accounts, 4);   // class rule: up to 4 family PANs
    const retailCr = size * (retailPct || 0) / 100;
    const lots = lot > 0 ? retailCr * 1e7 / lot : 0;
    const band = retailCr < 300 ? "low" : retailCr <= 500 ? "med" : "high";
    const bandColor = { low: "#dc2626", med: "#d97706", high: "#16a34a" }[band];

    const colors = { avoid: ["#fef2f2", "#dc2626"], apply: ["#ecfdf3", "#16a34a"], strong: ["#ecfdf3", "#15803d"] }[verdict];
    const name = $("i-name").value.trim();
    let html = `<div class="verdict" style="background:${colors[0]};border-color:${colors[1]}">
      ${name ? `<small>${name.replace(/</g, "&lt;")}</small>` : ""}
      <b style="color:${colors[1]}">${t("v_" + verdict)}</b><p>${t("v_" + verdict + "_p")}</p></div>`;

    html += line(t("gmp_pct"), (g * 100).toFixed(1) + "%", g < 0.15 ? "#dc2626" : "#16a34a");
    html += line(t("exp_list"), inr(price + gmp));
    html += line(t("exp_range"), `${inr(price * (1 + g - 0.15))} – ${inr(price * (1 + g + 0.15))}`);
    html += line(t("r_size"), cr(retailCr));
    html += line(t("r_lots"), Math.round(lots).toLocaleString("en-IN"));
    html += line(t("r_band"), t(band), bandColor);
    html += line(t("acc_use"), String(useAcc));

    html += `<h4>${t("ch_h")}</h4>`;
    if (sub > 0) {
      const c1 = Math.min(1, 1 / sub);
      const cn = n => 1 - Math.pow(1 - c1, n);
      html += line(t("ch_1"), pct(c1));
      [2, 4].concat(accounts !== 2 && accounts !== 4 && accounts !== 1 ? [accounts] : []).sort((a, b) => a - b)
        .forEach(n => { html += line(t("ch_n", { n }), pct(cn(n)), n === useAcc ? "#2563eb" : ""); });
    } else {
      html += `<p class="muted">${t("ch_need")}</p>`;
    }

    const ticked = document.querySelectorAll(".lt:checked").length, total = document.querySelectorAll(".lt").length;
    html += `<h4>${t("lt_h")}</h4>`;
    if (ticked) {
      const k = ticked >= 6 ? "lt_strong" : ticked >= 4 ? "lt_mixed" : "lt_weak";
      const c = ticked >= 6 ? "#16a34a" : ticked >= 4 ? "#d97706" : "#dc2626";
      html += line(t(k), `${ticked} / ${total}`, c);
    } else {
      html += `<p class="muted">${t("lt_none")}</p>`;
    }

    const notes = [];
    if (band === "low") notes.push(t("n_small"));
    if (size >= 2000) notes.push(t("n_hni"));
    if ($("i-type").value === "sme") notes.push(t("n_sme"));
    if ($("i-profit").value === "10") notes.push(t("n_loss"));
    notes.push(t("n_pan"), t("n_gmp"));
    html += `<h4>${t("notes")}</h4><ul class="notes">${notes.map(n => `<li>${n}</li>`).join("")}</ul>`;
    out.innerHTML = html;
  }

  document.querySelectorAll(".ipo input, .ipo select").forEach(el => el.addEventListener("input", calc));
  calc();
})();
