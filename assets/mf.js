// Mutual fund calculators. Text comes from window.I18N.
(function () {
  const T = window.I18N || {};
  const t = (k, v = {}) => (T[k] || k).replace(/\{(\w+)\}/g, (_, x) => v[x]);
  const $ = i => document.getElementById(i), n = i => Math.max(0, +$(i).value || 0);
  const inr = v => {
    if (!isFinite(v)) return "—";
    const s = v < 0 ? "−" : ""; v = Math.abs(v);
    if (v >= 1e7) return s + "₹" + (v / 1e7).toLocaleString("en-IN", { maximumFractionDigits: 2 }) + " " + t("cr_s");
    if (v >= 1e5) return s + "₹" + (v / 1e5).toLocaleString("en-IN", { maximumFractionDigits: 2 }) + " " + t("l_s");
    return s + "₹" + Math.round(v).toLocaleString("en-IN");
  };
  const set = (id, main, sub) => { $(id + "Out").textContent = main; if ($(id + "Sub")) $(id + "Sub").textContent = sub || ""; };

  function sip() { const m = n("sA"), r = n("sR") / 1200, k = n("sY") * 12, fv = r ? m * ((1 + r) ** k - 1) / r * (1 + r) : m * k, inv = m * k;
    set("s", inr(fv), t("invested", { a: inr(inv), g: inr(fv - inv) })); }
  function lump() { const a = n("lA"), fv = a * (1 + n("lR") / 100) ** n("lY");
    set("l", inr(fv), t("times", { x: (fv / (a || 1)).toFixed(1), g: inr(fv - a) })); }
  function dbl() { const r = Math.max(0.1, n("dR"));
    set("d", t("years", { y: (72 / r).toFixed(1) }), t("exact", { y: (Math.log(2) / Math.log(1 + r / 100)).toFixed(2) })); }
  function real() { const r = n("rR"), i = n("rI"), x = ((1 + r / 100) / (1 + i / 100) - 1) * 100;
    set("r", t("pa", { x: x.toFixed(2) }), x < 0 ? t("lose") : t("simple", { x: (r - i).toFixed(1) })); }
  function swp() { let c = n("wC"); const w = n("wM"), r = n("wR") / 1200; let m = 0;
    if (!w) return set("w", t("no_wd"), "");
    if (c * r >= w) return set("w", t("forever"), t("covers", { a: inr(c * r) }));
    while (c > 0 && m < 1200) { c = c * (1 + r) - w; m++; }
    set("w", m >= 1200 ? t("hundred") : t("yrs_m", { y: Math.floor(m / 12), m: m % 12 }), t("total_wd", { a: inr(w * m) })); }
  function goal() { const g = n("gT"), r = n("gR") / 1200, k = n("gY") * 12, p = r ? g / (((1 + r) ** k - 1) / r * (1 + r)) : g / k;
    set("g", inr(p)); }
  function alloc() { const a = Math.min(100, n("age")), c = n("corpus"), e = Math.max(0, 100 - a), g = (100 - e) / 2;
    const parts = [[t("equity"), e, "#7fb3e6"], [t("gold"), g, "#ffd84a"], [t("bonds"), g, "#a6d9b8"]];
    $("split").innerHTML = parts.filter(x => x[1] > 0).map(([, v, col]) => `<div style="width:${v}%;background:${col}">${v >= 12 ? Math.round(v) + "%" : ""}</div>`).join("");
    $("splitT").innerHTML = parts.map(([l, v]) => `<b>${l}</b> ${v.toFixed(1)}% · ${inr(c * v / 100)}`).join("<br>"); }
  function emerg() { const e = n("exp");
    $("emT").innerHTML = `<tr><th>${t("months")}</th><th>${t("fund_need")}</th></tr>` +
      [6, 9, 12, 18].map(m => `<tr><td>${t("n_months", { m })}</td><td><b>${inr(e * m)}</b></td></tr>`).join(""); }
  function pe() { const v = +$("pe").value || 0;
    const k = v < 19 ? "pe_vc" : v < 21 ? "pe_c" : v <= 23 ? "pe_f" : "pe_o";
    $("peOut").textContent = t(k); $("peSub").textContent = t(k + "_a"); }

  const map = { sA: sip, sR: sip, sY: sip, lA: lump, lR: lump, lY: lump, dR: dbl, rR: real, rI: real,
    wC: swp, wM: swp, wR: swp, gT: goal, gR: goal, gY: goal, age: alloc, corpus: alloc, exp: emerg, pe: pe };
  for (const k in map) $(k).addEventListener("input", map[k]);
  [sip, lump, dbl, real, swp, goal, alloc, emerg, pe].forEach(f => f());
})();
