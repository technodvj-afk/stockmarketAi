// Financial planner: surplus, emergency fund, plan templates, mix, projection, goals, net worth, checklist.
// All text comes from window.I18N; the plan is saved in this browser (localStorage "smai-plan").
(function () {
  const T = window.I18N || {};
  const $ = (i) => document.getElementById(i);
  const f = (s, o) => String(s).replace(/\{(\w+)\}/g, (_, k) => (o[k] ?? ""));
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const inr = (v) => {
    if (!isFinite(v)) return "—";
    const s = v < 0 ? "−" : ""; v = Math.abs(v);
    if (v >= 1e7) return s + "₹" + (v / 1e7).toLocaleString("en-IN", { maximumFractionDigits: 2 }) + " " + T.cr_s;
    if (v >= 1e5) return s + "₹" + (v / 1e5).toLocaleString("en-IN", { maximumFractionDigits: 2 }) + " " + T.l_s;
    return s + "₹" + Math.round(v).toLocaleString("en-IN");
  };
  const KEY = "smai-plan";

  const B = [["lc", "eq", "#7fb3e6"], ["mc", "eq", "#5f97d0"], ["sc", "eq", "#4378b3"], ["gd", "gs", "#ffd84a"],
             ["sv", "gs", "#e0c25a"], ["bp", "bd", "#a6d9b8"], ["cb", "bd", "#7fc49a"]];
  const BL = (k) => T["p_" + k];
  const G = { eq: T.p_eq, gs: T.p_gs, bd: T.p_bd };
  const DEF = {
    age: 35, retire: 60, inc: 150000, exp: 50000, emi: 0, have: 300000, infl: 5, step: 10, efM: "6", efCur: 100000, efPct: 30,
    invOv: "", pe: "", tpl: "bal", alloc: {}, rets: { lc: 12, mc: 13, sc: 14, gd: 12, sv: 12, bp: 7, cb: 7.5 },
    goals: [{ n: T.p_dg[0], c: 2000000, y: 15 }, { n: T.p_dg[1], c: 1500000, y: 7 }, { n: T.p_dg[2], c: 800000, y: 4 }],
    assets: [{ n: T.p_da[0], v: 150000, d: false }, { n: T.p_da[1], v: 300000, d: false }, { n: T.p_da[2], v: 200000, d: false }, { n: T.p_da[3], v: 500000, d: true }],
    liabs: [{ n: T.p_dl, v: 200000 }], chk: {},
  };
  const clone = (o) => JSON.parse(JSON.stringify(o));
  let S;

  function tplMix(k, age) {
    let eq = 100 - age;
    if (k === "safe") eq = Math.max(20, eq - 15);
    if (k === "grow") eq = Math.min(90, eq + 15);
    eq = Math.max(0, Math.min(100, eq));
    const rest = 100 - eq;
    const es = k === "safe" ? [70, 20, 10] : k === "grow" ? [35, 35, 30] : [46, 31, 23];
    const gs = rest * (k === "safe" ? 0.4 : 0.5), bd = rest - gs, bpS = k === "safe" ? 5 / 7 : 4 / 7;
    const r = (v) => Math.round(v * 2) / 2;
    const m = { lc: r(eq * es[0] / 100), mc: r(eq * es[1] / 100), sc: r(eq * es[2] / 100), gd: r(gs * 5 / 7), sv: r(gs * 2 / 7), bp: r(bd * bpS), cb: 0 };
    m.cb = Math.round((100 - Object.values(m).reduce((a, b) => a + b, 0)) * 2) / 2;
    return m;
  }
  const TPL = ["safe", "bal", "grow"];

  function drawTpls() {
    $("tpls").innerHTML = TPL.map((k) => {
      const m = tplMix(k, S.age), eq = m.lc + m.mc + m.sc, gs = m.gd + m.sv, bd = m.bp + m.cb, on = S.tpl === k;
      return `<div class="pl-tpl ${on ? "on" : ""}">${k === "bal" ? `<span class="tag">${T.p_rec}</span>` : ""}<h3>${T["p_" + k]}</h3>
        <p class="cap">${T["p_" + k + "_d"]}</p>
        <div class="pl-mini"><div style="width:${eq}%;background:#7fb3e6"></div><div style="width:${gs}%;background:#ffd84a"></div><div style="width:${bd}%;background:#a6d9b8"></div></div>
        <div class="pl-num"><b>${eq}%</b> ${T.p_eq_s} · <b>${gs}%</b> ${T.p_gs_s} · <b>${bd}%</b> ${T.p_bd_s}</div>
        <ul>${T["p_" + k + "_p"].map((p) => `<li>${p}</li>`).join("")}</ul>
        <button type="button" data-tpl="${k}" class="btn ${on ? "btn-dark" : "btn-outline"}">${on ? T.p_inuse : T.p_use}</button></div>`;
    }).join("") + `<p class="cap" style="grid-column:1/-1;margin:0">${S.tpl === "custom" ? T.p_custom_note : f(T.p_age_note, { a: S.age })}</p>`;
  }

  function drawMix() {
    let h = `<thead><tr><th>${T.p_th_where}</th><th>${T.p_th_share}</th><th>${T.p_th_ret}</th><th>${T.p_th_month}</th></tr></thead><tbody>`;
    for (const g of ["eq", "gs", "bd"]) {
      h += `<tr class="grp"><td>${G[g]}</td><td id="gp-${g}" class="pl-num"></td><td></td><td id="gm-${g}" class="pl-num"></td></tr>`;
      for (const [k, gg] of B) if (gg === g)
        h += `<tr><td>${BL(k)}</td><td><input type="number" data-a="${k}" min="0" max="100" step="0.5" value="${S.alloc[k]}" aria-label="${BL(k)} · ${T.p_th_share}"></td>
          <td><input type="number" data-r="${k}" min="0" max="40" step="0.5" value="${S.rets[k]}" aria-label="${BL(k)} · ${T.p_th_ret}"></td><td id="m-${k}" class="pl-num"></td></tr>`;
    }
    $("mixT").innerHTML = h + "</tbody>";
  }

  function rowTable(id, list, kind) {
    const x = (l, i) => `<button type="button" class="x" data-del="${l}" data-i="${i}" aria-label="×">×</button>`;
    const hd = kind === "g" ? `<tr><th>${T.p_g_goal}</th><th>${T.p_g_cost}</th><th>${T.p_g_years}</th><th>${T.p_g_future}</th><th>${T.p_g_sip}</th><th></th></tr>`
      : kind === "a" ? `<tr><th>${T.p_a_asset}</th><th>${T.p_a_value}</th><th>${T.p_a_dep}</th><th></th></tr>`
      : `<tr><th>${T.p_l_loan}</th><th>${T.p_l_out}</th><th></th></tr>`;
    $(id).innerHTML = "<thead>" + hd + "</thead><tbody>" + list.map((o, i) => {
      if (kind === "g") return `<tr><td><input data-l="goals" data-i="${i}" data-f="n" value="${esc(o.n)}" aria-label="${T.p_g_goal}"></td>
        <td><input type="number" data-l="goals" data-i="${i}" data-f="c" value="${o.c}" min="0" step="10000" aria-label="${T.p_g_cost}"></td>
        <td><input type="number" data-l="goals" data-i="${i}" data-f="y" value="${o.y}" min="1" max="50" style="max-width:80px" aria-label="${T.p_g_years}"></td>
        <td class="pl-num" id="gf-${i}"></td><td class="pl-num" id="gs-${i}"></td><td>${x("goals", i)}</td></tr>`;
      if (kind === "a") return `<tr><td><input data-l="assets" data-i="${i}" data-f="n" value="${esc(o.n)}" aria-label="${T.p_a_asset}"></td>
        <td><input type="number" data-l="assets" data-i="${i}" data-f="v" value="${o.v}" min="0" step="10000" aria-label="${T.p_a_value}"></td>
        <td><input type="checkbox" data-l="assets" data-i="${i}" data-f="d" ${o.d ? "checked" : ""} class="cb" aria-label="${T.p_a_dep}"></td><td>${x("assets", i)}</td></tr>`;
      return `<tr><td><input data-l="liabs" data-i="${i}" data-f="n" value="${esc(o.n)}" aria-label="${T.p_l_loan}"></td>
        <td><input type="number" data-l="liabs" data-i="${i}" data-f="v" value="${o.v}" min="0" step="10000" aria-label="${T.p_l_out}"></td><td>${x("liabs", i)}</td></tr>`;
    }).join("") +
      (kind === "a" ? `<tr><td><b>${T.p_tot_a}</b></td><td class="pl-num"><b id="aTot"></b></td><td></td><td></td></tr>`
        : kind === "l" ? `<tr><td><b>${T.p_tot_l}</b></td><td class="pl-num"><b id="lTot"></b></td><td></td></tr>` : "") + "</tbody>";
  }

  function drawChk() {
    $("chk").innerHTML = T.p_chk.map((c, i) => `<li><input type="checkbox" id="c${i}" data-c="${i}" ${S.chk[i] ? "checked" : ""}><label for="c${i}">${c}</label></li>`).join("");
  }
  function fillFields() { document.querySelectorAll("[data-k]").forEach((e) => { e.value = S[e.dataset.k] ?? ""; }); }
  function drawAll() { fillFields(); drawTpls(); drawMix(); rowTable("gT", S.goals, "g"); rowTable("aT", S.assets, "a"); rowTable("lT", S.liabs, "l"); drawChk(); calc(); }

  let last = {};
  function calc() {
    const age = +S.age || 0, ret = Math.max(age + 1, +S.retire || 60), inc = +S.inc || 0, exp = +S.exp || 0, emi = +S.emi || 0, infl = +S.infl || 0;
    const sur = inc - exp - emi, rate = inc ? sur / inc * 100 : 0;
    const efT = exp * (+S.efM), efGap = Math.max(0, efT - (+S.efCur || 0)), efMon = efGap > 0 ? Math.max(0, sur) * (+S.efPct || 0) / 100 : 0;
    const auto = Math.max(0, sur - efMon), inv = S.invOv !== "" && S.invOv != null ? Math.max(0, +S.invOv) : auto;
    const tot = B.reduce((a, [k]) => a + (+S.alloc[k] || 0), 0);
    const blend = tot ? B.reduce((a, [k]) => a + (+S.alloc[k] || 0) * (+S.rets[k] || 0), 0) / tot : 0;

    $("kSur").textContent = inr(sur); $("kRate").textContent = Math.round(rate) + "%"; $("kInv").textContent = inr(inv);
    $("payFirst").innerHTML = sur <= 0 ? `<span class="pl-warn">${T.p_pay_bad}</span>`
      : f(T.p_pay, { i: inr(inc), v: inr(inv + efMon), l: inr(inc - inv - efMon), r: Math.round(rate) }) + (rate < 20 ? T.p_pay_lo : rate >= 30 ? T.p_pay_hi : T.p_pay_ok);

    $("efH").textContent = efGap > 0 ? f(T.p_ef_build, { a: inr(efGap) }) : T.p_ef_full;
    $("efTxt").innerHTML = f(T.p_ef_target, { m: S.efM, e: inr(exp), t: inr(efT) }) + "<br>" +
      (efGap > 0 ? (efMon > 0 ? f(T.p_ef_fill, { a: inr(efMon), n: Math.ceil(efGap / efMon) }) : `<span class="pl-warn">${T.p_ef_set}</span>`)
        : `<span class="pl-ok">${T.p_ef_done}</span>`);
    $("efBar").style.width = Math.min(100, efT ? (+S.efCur || 0) / efT * 100 : 100) + "%";

    const gp = { eq: 0, gs: 0, bd: 0 };
    for (const [k, g] of B) { const p = +S.alloc[k] || 0; gp[g] += p; const m = $("m-" + k); if (m) m.textContent = inr(inv * p / 100); }
    for (const g in gp) { $("gp-" + g).textContent = gp[g].toFixed(1) + "%"; $("gm-" + g).textContent = inr(inv * gp[g] / 100); }
    $("split").innerHTML = B.filter(([k]) => (+S.alloc[k] || 0) > 0).map(([k, , c]) =>
      `<div style="width:${(+S.alloc[k]) / Math.max(tot, 100) * 100}%;background:${c}" title="${BL(k)}">${(+S.alloc[k]) >= 9 ? Math.round(+S.alloc[k]) + "%" : ""}</div>`).join("");
    const f1 = (v) => (+v.toFixed(1)).toString();
    $("mixH").textContent = f(T.p_mixH, { e: f1(gp.eq), g: f1(gp.gs), b: f1(gp.bd) });
    $("mixNote").innerHTML = Math.abs(tot - 100) > 0.01 ? `<span class="pl-warn">${f(T.p_mix_bad, { t: tot.toFixed(1) })}</span>`
      : `<span class="pl-ok">${T.p_mix_ok}</span> ${f(T.p_mix_ret, { r: blend.toFixed(2) })}`;
    const pe = S.pe === "" || S.pe == null ? null : +S.pe;
    $("peNote").textContent = pe == null ? T.p_pe_none : f(pe < 19 ? T.p_pe_vc : pe < 21 ? T.p_pe_c : pe <= 23 ? T.p_pe_f : T.p_pe_o, { p: pe });

    const yrs = ret - age, r = blend / 1200, step = (+S.step || 0) / 100;
    let c = +S.have || 0, put = c, sip = inv; const pts = [[0, c, c, c]];
    for (let y = 1; y <= yrs; y++) { for (let m = 0; m < 12; m++) { c = c * (1 + r) + sip; put += sip; } pts.push([y, c, c / (1 + infl / 100) ** y, put]); sip *= 1 + step; }
    const real = c / (1 + infl / 100) ** yrs;
    $("kCorp").textContent = inr(c); $("kCorpL").textContent = f(T.p_corpL, { a: ret });
    $("futH").textContent = f(T.p_futH, { a: ret, c: inr(c) });
    $("pCorp").textContent = inr(c); $("pReal").textContent = inr(real); $("pIn").textContent = inr(put);
    $("pDbl").textContent = blend ? f(T.p_years, { y: (72 / blend).toFixed(1) }) : "—"; $("pSwp").textContent = inr(c * 0.04 / 12);
    $("hTitle").textContent = sur > 0 ? f(T.p_hTitle, { i: inr(inv), c: inr(c), a: ret }) : T.p_hFix;
    $("hSub").textContent = f(T.p_hSub, { a: age, p: S.tpl === "custom" ? T.p_custom : T["p_" + S.tpl], r: blend.toFixed(1), f: infl });
    last.pts = pts; draw();

    let gt = 0;
    S.goals.forEach((o, i) => {
      const fv = (+o.c || 0) * (1 + infl / 100) ** (+o.y || 0), k = (+o.y || 0) * 12;
      const need = k ? (r ? fv / (((1 + r) ** k - 1) / r * (1 + r)) : fv / k) : 0; gt += need;
      const a = $("gf-" + i), b = $("gs-" + i); if (a) a.textContent = inr(fv); if (b) b.innerHTML = "<b>" + inr(need) + "</b>";
    });
    $("goalH").textContent = S.goals.length ? f(T.p_goalH, { a: inr(gt) }) : T.p_goals;
    $("goalNote").innerHTML = !S.goals.length ? "" : gt <= inv
      ? `<span class="pl-ok">${T.p_g_ok}</span> ${f(T.p_g_ok2, { i: inr(inv), r: blend.toFixed(1) })}`
      : `<span class="pl-warn">${f(T.p_g_short, { a: inr(gt - inv) })}</span> ${T.p_g_short2}`;

    const at = S.assets.reduce((a, o) => a + (+o.v || 0), 0), lt = S.liabs.reduce((a, o) => a + (+o.v || 0), 0);
    const dep = S.assets.filter((o) => o.d).reduce((a, o) => a + (+o.v || 0), 0);
    if ($("aTot")) $("aTot").textContent = inr(at); if ($("lTot")) $("lTot").textContent = inr(lt);
    $("nwH").textContent = f(T.p_nwH, { a: inr(at - lt) }) + (dep ? f(T.p_nw_dep, { a: inr(dep) }) : "");
    save();
  }

  function draw() {
    const svg = $("plSvg"), W = svg.clientWidth || 600, H = 280, p = { l: 72, r: 12, t: 12, b: 28 }, pts = last.pts || [[0, 0, 0, 0]];
    const n = pts.length - 1 || 1, mx = Math.max(...pts.map((x) => x[1]), 1), iw = W - p.l - p.r, ih = H - p.t - p.b;
    const X = (i) => p.l + i / n * iw, Y = (v) => p.t + ih - v / mx * ih;
    const line = (j, col, w) => `<path d="${pts.map((q, i) => (i ? "L" : "M") + X(i).toFixed(1) + "," + Y(q[j]).toFixed(1)).join("")}" fill="none" stroke="${col}" stroke-width="${w}"/>`;
    let ax = "";
    for (let i = 0; i <= 4; i++) { const v = mx * i / 4; ax += `<line x1="${p.l}" x2="${W - p.r}" y1="${Y(v)}" y2="${Y(v)}" stroke="#e3e7ec"/><text class="ax" x="${p.l - 8}" y="${Y(v) + 4}" text-anchor="end">${inr(v)}</text>`; }
    const st = n <= 10 ? 1 : n <= 25 ? 5 : 10, a0 = +S.age || 0;
    for (let i = 0; i <= n; i += st) ax += `<text class="ax" x="${X(i)}" y="${H - 8}" text-anchor="middle">${a0 + i}</text>`;
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = ax + line(3, "#c9d0d8", 3) + line(2, "#e0a800", 2.5) + line(1, "#34475b", 3);
  }
  if (window.ResizeObserver) new ResizeObserver(draw).observe($("plSvg"));

  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* private mode */ } }
  function boot() {
    let saved = null;
    try { saved = JSON.parse(localStorage.getItem(KEY) || "null"); } catch (e) { saved = null; }
    S = Object.assign(clone(DEF), saved || {});
    if (!S.alloc || !Object.keys(S.alloc).length) S.alloc = tplMix(S.tpl === "custom" ? "bal" : S.tpl, S.age);
    drawAll();
  }

  document.addEventListener("input", (e) => {
    const t = e.target, d = t.dataset;
    if (d.k) {
      S[d.k] = t.type === "number" ? (t.value === "" ? "" : +t.value) : t.value;
      if (d.k === "age" && S.tpl !== "custom") { S.alloc = tplMix(S.tpl, +S.age || 0); drawTpls(); drawMix(); }
      else if (d.k === "age") drawTpls();
      calc();
    } else if (d.a) { S.alloc[d.a] = +t.value || 0; if (S.tpl !== "custom") { S.tpl = "custom"; drawTpls(); } calc(); }
    else if (d.r) { S.rets[d.r] = +t.value || 0; calc(); }
    else if (d.l) { const o = S[d.l][+d.i]; o[d.f] = t.type === "checkbox" ? t.checked : t.type === "number" ? +t.value : t.value; calc(); }
    else if (d.c != null) { S.chk[d.c] = t.checked; save(); }
  });
  document.addEventListener("click", (e) => {
    const b = e.target.closest("button"); if (!b) return; const d = b.dataset;
    if (d.tpl) { S.tpl = d.tpl; S.alloc = tplMix(d.tpl, +S.age || 0); drawTpls(); drawMix(); calc(); }
    else if (d.del) { S[d.del].splice(+d.i, 1); rowTable(d.del === "goals" ? "gT" : d.del === "assets" ? "aT" : "lT", S[d.del], d.del[0]); calc(); }
    else if (b.id === "addG") { S.goals.push({ n: T.p_new_goal, c: 500000, y: 5 }); rowTable("gT", S.goals, "g"); calc(); }
    else if (b.id === "addA") { S.assets.push({ n: T.p_new_asset, v: 0, d: false }); rowTable("aT", S.assets, "a"); calc(); }
    else if (b.id === "addL") { S.liabs.push({ n: T.p_new_loan, v: 0 }); rowTable("lT", S.liabs, "l"); calc(); }
    else if (b.id === "reset") { S = clone(DEF); S.alloc = tplMix("bal", S.age); drawAll(); }
  });

  boot();
})();
