// Match report: one match drawn in the browser from its file on the reports branch, never saved. Opened as
// #/report/<match id> from the Match report button on Recent matches. The files are written after each full run by
// tools/report/export.py (one a counted match, plus index.json); the layout is the one agreed on the prototype
// (the Docs spec "GvG Info: match report spec").
import { esc, skillBar, settings } from "../core.js";
import { loadMarks, marking } from "./report-marks.js";

const clock = (s) => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, "0")}`;
const SIDE = { blue: "#1f5fd1", red: "#c62828" };
const MOMENT = "#6b4fb8"; // key moments, in the chart and on the map
const MISSED = { prot: "prots", heal: "heals", interrupt: "interrupts" };
const KIND = { split: "Split", numbers: "Numbers", "push flagger": "Push on the flagger", "flagger pushed": "Push on the flagger", held: "Held in base", res: "Base res", lord: "Lord push", opening: "Opening" };
const ORDER = { info: 0, ok: 1, miss: 2 };      // a death's lines: what happened (grey), then what went right (green), then the faults (red)
let cut = 5;
let loneOpen = true;       // "Deaths outside the key moments": open or folded, kept when the slider redraws the page

const fromBranch = (path) => {
  const s = { owner: "itsha12", repo: "gvginfo", ...settings() };
  return fetch(`https://raw.githubusercontent.com/${s.owner}/${s.repo}/reports/${path}`, { cache: "no-cache" }).then((x) => (x.ok ? x.json() : null)).catch(() => null);
};

export async function renderReport(view, [rid] = []) {
  if (!rid) { view.innerHTML = `<h2>Match report</h2><p class="lede">Open a report from Recent matches.</p>`; return; }
  view.innerHTML = `<h2>Match report</h2><p class="muted">Loading…</p>`;
  const r = await fromBranch(`${encodeURIComponent(rid)}.json`);
  if (!r) {
    view.innerHTML = `<h2>Match report</h2>
      <div class="empty-state">No report for this match. Reports cover the matches the engine reads: from 1 September, without henchmen, up to the last full run.</div>
      <p><a href="https://gvg.report/report/${esc(rid)}#map" target="_blank" rel="noopener">Open the replay on gvg.report</a>.</p>`;
    return;
  }
  await loadMarks();
  const mk = marking(r, () => draw());
  const fid = (m) => `f-${m.t}-${m.team}`, did = (d) => `d-${d.t}-${d.team}-${d.who}`, oid = (m) => `o-${m.kind}-${m.t}`;
  const aid = (a) => `o-${a.kind}-${a.t}-${a.by || a.team}`;      // an account (split, push on a flagger, opening): a decision, as the Other moments line it replaces
  const accts = r.accounts || [];
  const outline = r.map_id != null ? await fetch(`data/maps/outline/${r.map_id}.json`).then((x) => (x.ok ? x.json() : null)).catch(() => null) : null;
  const [A, B] = r.teams;
  const C = { [A.tag]: SIDE[A.side] || "#1f5fd1", [B.tag]: SIDE[B.side] || "#c62828" };
  const named = (t) => `${esc(t.guild)} [${esc(t.tag)}]`;
  const pc = (v) => `${v > 0 ? "+" : ""}${v}%`;
  const wp = (v) => `${v > 0 ? "+" : ""}${v} WP`;
  const chanceOf = (tag, a) => (tag === A.tag ? a : Math.round((100 - a) * 10) / 10);

  const lineup = (t) => `<section class="rp-team">
      <h3><span class="rp-dot" style="background:${C[t.tag]}"></span>${named(t)}</h3>
      <table class="rp-lineup">${t.players.map((p) => `<tr><td class="muted">${p.pos}</td>
        <td class="rp-role"><b>${esc(p.name)}</b><br><span class="muted">${esc(p.build || `${p.p}/${p.s}`)}</span></td>
        <td>${skillBar(p.bar, null, true)}</td><td class="muted rp-d">${p.deaths ? `${p.deaths} d` : ""}</td></tr>`).join("")}</table></section>`;

  // one death: a line that opens into the full breakdown, with its change in win chance for the team that lost him
  // a pact kill is one event: the caster's death (marked `with`) is told inside the death that caused it, and the change shown is both deaths'
  const death = (d, i) => {
    const pacts = (d.pact_deaths || []).map((j) => r.deaths[j]);
    const ch = d.chance_all || d.chance;
    const sw = ch ? (d.team === A.tag ? ch[2] : -ch[2]) : null;
    return `<li id="rp-d-${i}">${pacts.map((p) => `<span id="rp-d-${r.deaths.indexOf(p)}"></span>`).join("")}<details><summary><b>${clock(d.t)}</b> ${esc(d.head.replace(/^\d+:\d\d /, "").replace(/ (Missed: [^.]+|Nothing missed)\.$/, "").replace(pacts.length ? /\.$/ : /$^/, ""))}${pacts.map((p) => `, and takes the ${esc(p.who)} with him (a pact kill)`).join("")}${pacts.length ? "." : ""}
        ${d.missed.length ? `<span class="rp-fault">Missed: ${d.missed.map((k) => MISSED[k] || k).join(", ")}</span>` : `<span class="muted">No missed chance.</span>`}
        <span data-badge="${esc(did(d))}">${mk.badge(did(d))}</span>
        ${sw == null ? "" : `<span class="rp-swing" title="${esc(d.team)}'s win chance${pacts.length ? ", both deaths" : ""}">${esc(d.team)} ${wp(sw)}${pacts.length ? " (both)" : ""}</span>`}</summary>
      <div class="rp-break">
        <p><span class="muted">Player:</span> ${esc(d.name || "")} (${esc(d.who)})</p>
        ${(() => { const m = d.head.match(/: (\d+) in ([\d.]+) s/); return m ? `<p><span class="muted">Damage:</span> ${m[1]} in ${m[2]} s</p>` : ""; })()}
        ${pacts.map((p) => `<p class="rp-info">${esc(p.head)}${p.name ? ` (${esc(p.name)})` : ""}</p>`).join("")}
        ${[...d.lines].sort((a, b) => ORDER[a[0]] - ORDER[b[0]]).map(([k, l]) => `<p class="${k === "miss" ? "rp-miss" : k === "ok" ? "rp-ok" : "rp-info"}">${esc(l)}</p>`).join("")}
        ${mk.row(did(d), "death", d.head)}
      </div></details></li>`;
  };

  const alt = (o) => { const x = o.replace(/ \(([^)]*)\)/, " [$1]"); return x.charAt(0).toUpperCase() + x.slice(1); };
  const verdict = (v) => {
    let m = v.match(/^no clear difference \(([-\d.]+)(?: win points)?, ([^)]*)\)/);
    if (m) return `No clear difference (${m[1]} WP; ${m[2]})`;
    m = v.match(/^the data favours (.*?) by ([\d.]+) win points \(([^)]*)\)/);
    return m ? `The data favours ${alt(m[1]).charAt(0).toLowerCase() + alt(m[1]).slice(1)} by ${m[2]} WP (${m[3]})` : v;
  };
  const card = (mo, n) => {
    const lead1 = mo.lead_change == null ? null : +(mo.lead0 + mo.lead_change).toFixed(2);
    const leadTxt = (v) => (Math.abs(v) < 0.005 ? "level" : `${v > 0 ? mo.team : mo.foe} +${Math.abs(v).toFixed(2)}`);
    const stand = mo.stand.replace(/, boost in (\d+) s\./, ". Boost in $1 s.");
    return `<article class="rp-card" id="rp-m-${mo.t}" style="border-left-color:${C[mo.team]}"><details class="rp-card-d" open>
      <summary><header><span class="rp-num" style="border-color:${MOMENT};color:${MOMENT}">${n}</span>
        <b>${clock(mo.t)} · Flag: ${esc(mo.scenario)} · ${esc(mo.team)} decides</b> <span class="muted">${esc(mo.team)} ${wp(mo.swing)}</span></header></summary>
      <p class="rp-lead">${esc(mo.event)}</p>
      <dl class="rp-dl">
        <dt>Flag situation</dt><dd>${/^Run again/.test(mo.stand) || !stand ? "" : esc(stand) + " "}${esc(mo.flags)}.</dd>
        <dt>Main fight</dt><dd>${esc(mo.fight)} (${esc(mo.fight_up)})${mo.places.length ? "<br>" + mo.places.map(esc).join("<br>") : ""}</dd>
        <dt>Morale</dt><dd>${esc(mo.team)} ${pc(mo.morale[mo.team])}; ${esc(mo.foe)} ${pc(mo.morale[mo.foe])}</dd>
        ${mo.base_res != null ? `<dt>Base res</dt><dd>in ${mo.base_res} s</dd>` : ""}
        <dt>Decision</dt><dd><b>${esc(mo.decision)}</b></dd>
        <dt>Result, 180 s on</dt><dd><ul class="rp-res">
          ${mo.result.map((x) => `<li>${esc(x)}</li>`).join("")}
          ${lead1 == null ? "" : `<li>Flag lead: ${esc(leadTxt(mo.lead0))} → ${esc(leadTxt(lead1))} ${mo.up_after.length ? `(${mo.up_after.map((t) => `${esc(t)}'s next flag is already up`).join("; ")})` : ""}</li>`}
          ${mo.deaths_n ? `<li>Deaths in window: ${esc(mo.deaths_n[0])} ${mo.deaths_n[1]}, ${esc(mo.deaths_n[2])} ${mo.deaths_n[3]}</li>` : ""}
          ${mo.boosts_n ? `<li>Boosts in window: ${esc(mo.boosts_n[0])} ${mo.boosts_n[1]}, ${esc(mo.boosts_n[2])} ${mo.boosts_n[3]}</li>` : ""}</ul></dd>
        <dt>Win chance</dt><dd><b>${esc(mo.team)} ${mo.chance[0]}% to ${mo.chance[1]}% (${wp(mo.chance[2])})</b>${mo.began != null ? ` <span class="muted">(${mo.began}% at 0:00)</span>` : ""}</dd>
      </dl>
      ${mo.no_second ? `<p class="muted small">${esc(mo.no_second)}</p>` : ""}
      ${mo.second ? `<p class="muted small">${esc(mo.second)}${mo.verdict_second ? ` <b>Second look: ${esc(mo.verdict_second)}.</b>` : ""}</p>` : ""}
      ${mo.deaths.length ? `<h4>Deaths in this window</h4><ul class="rp-deaths">${mo.deaths.filter((i) => r.deaths[i].with == null).map((i) => death(r.deaths[i], i)).join("")}</ul>` : ""}
      ${mo.alts.length ? `<div class="rp-alt"><h4>Alternatives (similar spots)</h4>
        <p>${esc(mo.alt_head.replace(/^180 s on, /, "180 s on "))}:</p>
        <ul class="rp-res">${mo.alts.map(([o, v, k]) => `<li>${esc(alt(o))} ${esc(v)} WP (${k} cases)</li>`).join("")}
          ${mo.alt_verdict ? `<li><b>${esc(verdict(mo.alt_verdict))}</b></li>` : ""}
          ${mo.verdict ? `<li>${esc(mo.team)}'s answer: <b>${esc(mo.verdict)}</b>.</li>` : ""}</ul></div>` : `<p class="muted small">${esc(mo.lines[4])}</p>`}
      ${mk.row(fid(mo), "decision", mo.event)}
    </details></article>`;
  };

  // an account (cases.accounts, round 1): its sentences word for word, the first as its lead; the chance of winning of the team it is told for
  const ALINE = { spot: "rp-info", price: "muted small", similar: "muted small", tested: "muted small" };
  const acctHead = (a) => a.kind === "split" ? `${esc(a.by)} splits (${a.size}) · ${esc(a.team)} answers`
    : a.kind === "push flagger" ? `${esc(a.team)} pushes ${esc(a.foe)}'s flagger` : `${esc(A.tag)} v ${esc(B.tag)}`;
  const acctChance = (a) => {
    const ch = a.chance, ks = Object.keys(ch.after).sort((x, y) => x - y);
    if (!ks.length) return "";
    const at = a.kind === "opening" ? (k) => clock(+k) : (k) => `${k} s on`;
    return `<b>${esc(a.team)} ${Math.round(ch.before)}%</b> → ${ks.map((k) => `${at(k)} ${Math.round(ch.after[k])}%`).join(", ")}${a.swing == null ? "" : ` <b>(${wp(a.swing)}${a.kind === "opening" ? ` by ${clock(+ch.read)}` : ", 180 s on"})</b>`}${ch.at_0 != null && a.kind !== "opening" ? ` <span class="muted">(${Math.round(ch.at_0)}% at 0:00)</span>` : ""}`;
  };
  const acctCard = (a, n) => {
    const [first, ...more] = a.lines;
    const col = a.kind === "opening" ? MOMENT : C[a.by || a.team];
    return `<article class="rp-card" id="rp-a-${a.t}-${esc(a.by || a.team)}" style="border-left-color:${col}"><details class="rp-card-d" open>
      <summary><header><span class="rp-num" style="border-color:${MOMENT};color:${MOMENT}">${n}</span>
        <b>${clock(a.t)} · ${esc(KIND[a.kind] || a.kind)} · ${acctHead(a)}</b> ${a.swing == null ? "" : `<span class="muted">${esc(a.team)} ${wp(a.swing)}</span>`}</header></summary>
      <p class="rp-lead">${esc(first[1])}</p>
      ${more.map(([k, l]) => `<p class="${ALINE[k] || ""}">${esc(l)}</p>`).join("")}
      ${a.kind === "opening" ? "" : `<dl class="rp-dl"><dt>Win chance</dt><dd>${acctChance(a)}</dd></dl>`}
      ${a.deaths.filter((i) => r.deaths[i].with == null).length ? `<h4>Deaths in this window</h4><ul class="rp-deaths">${a.deaths.filter((i) => r.deaths[i].with == null).map((i) => death(r.deaths[i], i)).join("")}</ul>` : ""}
      ${mk.row(aid(a), "decision", first[1])}
    </details></article>`;
  };
  const elId = (x) => (x.lines && !x.event ? `rp-a-${x.t}-${x.by || x.team}` : `rp-m-${x.t}`);

  // the hall: gvg.report's walkable outline, the key moments where the deciding team stood, the deaths where they fell
  const hall = (key) => {
    if (!outline) return `<p class="muted">No outline for this hall.</p>`;
    const [x0, y0, x1, y1] = typeof outline.bounds === "string" ? JSON.parse(outline.bounds) : outline.bounds;
    const traps = typeof outline.traps === "string" ? JSON.parse(outline.traps) : outline.traps;
    const pad = 300, Y = (y) => -y, R = (x1 - x0) / 90;
    const d = traps.map(([a, b, yt, c, e, yb]) => `M${a} ${Y(yt)}L${b} ${Y(yt)}L${e} ${Y(yb)}L${c} ${Y(yb)}Z`).join("");
    const dot = (dd, i) => { if (!dd.at) return ""; const [x, y] = dd.at, col = C[dd.team]; return `<g class="rp-go" data-go="rp-d-${i}"><circle cx="${x}" cy="${Y(y)}" r="${R * 1.4}" fill="transparent"/><title>${clock(dd.t)} ${esc(dd.team)}'s ${esc(dd.who)} dies</title>
      <path d="M${x - R} ${Y(y) - R}L${x + R} ${Y(y) + R}M${x + R} ${Y(y) - R}L${x - R} ${Y(y) + R}" stroke="${col}" stroke-width="${R * 0.45}"/></g>`; };
    const mk = (mo, i) => mo.at ? `<g class="rp-go" data-go="${esc(elId(mo))}"><title>${clock(mo.t)}: ${esc(mo.event || mo.lines[0][1])}</title><circle cx="${mo.at[0]}" cy="${Y(mo.at[1])}" r="${R * 1.7}" fill="#fff" stroke="${MOMENT}" stroke-width="${R * 0.4}"/>
      <text x="${mo.at[0]}" y="${Y(mo.at[1]) + R * 0.75}" text-anchor="middle" font-size="${R * 2.1}" fill="${MOMENT}" font-weight="600">${i + 1}</text></g>` : "";
    return `<svg viewBox="${x0 - pad} ${Y(y1) - pad} ${x1 - x0 + 2 * pad} ${y1 - y0 + 2 * pad}" class="rp-map" role="img" aria-label="${esc(r.map)}: where the key moments and deaths happened">
      <path d="${d}" fill="#e6e6e1" stroke="#e6e6e1" stroke-width="${R * 0.5}" stroke-linejoin="round"/>
      ${r.deaths.map(dot).join("")}${key.map(mk).join("")}</svg>`;
  };

  // the first team's win chance from 0:00 to the end (every 10 s and after each death, cases.py winchance)
  const chart = (key) => {
    const pts = [...r.series.filter(([, v]) => v != null)];
    for (const d of r.deaths) if (d.chance) pts.push([d.t, d.chance[1]]);
    pts.sort((a, b) => a[0] - b[0]);
    const W = 1000, H = 220, L0 = 46, X = (t) => L0 + (Math.min(t, r.dur) / r.dur) * (W - L0 - 20), Y = (v) => 12 + (1 - v / 100) * (H - 44), mid = Y(50);
    const ticks = []; for (let t = 0; t <= r.dur; t += 120) ticks.push(t);
    return `<svg viewBox="0 0 ${W} ${H}" class="rp-chart" role="img" aria-label="${esc(A.tag)}'s win chance over the match">
      <rect x="${L0}" y="${Y(100)}" width="${W - L0 - 20}" height="${mid - Y(100)}" fill="${C[A.tag]}" opacity=".07"/>
      <rect x="${L0}" y="${mid}" width="${W - L0 - 20}" height="${Y(0) - mid}" fill="${C[B.tag]}" opacity=".07"/>
      ${ticks.map((t) => `<line x1="${X(t)}" x2="${X(t)}" y1="${Y(100)}" y2="${Y(0)}" stroke="#000" opacity=".07"/><text x="${X(t)}" y="${H - 12}" text-anchor="middle" class="rp-ax">${clock(t)}</text>`).join("")}
      <line x1="${L0}" x2="${W - 20}" y1="${mid}" y2="${mid}" stroke="#888" stroke-dasharray="4 4"/>
      <text x="${L0 - 6}" y="${mid + 4}" text-anchor="end" class="rp-ax">50%</text>
      <text x="${L0 - 6}" y="${Y(100) + 10}" text-anchor="end" class="rp-ax" style="fill:${C[A.tag]}">${esc(A.tag)}</text>
      <text x="${L0 - 6}" y="${Y(0)}" text-anchor="end" class="rp-ax" style="fill:${C[B.tag]}">${esc(B.tag)}</text>
      <polyline points="${pts.map(([t, v]) => `${X(t).toFixed(1)},${Y(v).toFixed(1)}`).join(" ")}" fill="none" stroke="#111" stroke-width="2"/>
      ${r.deaths.map((d, i) => `<line class="rp-go" data-go="rp-d-${i}" x1="${X(d.t)}" x2="${X(d.t)}" y1="${Y(0) - 7}" y2="${Y(0)}" stroke="${C[d.team]}" stroke-width="2"><title>${clock(d.t)} ${esc(d.team)}'s ${esc(d.who)} dies</title></line>`).join("")}
      ${key.filter((m) => m.a_before != null).map((m) => `<g class="rp-go" data-go="${esc(elId(m))}"><circle cx="${X(m.t)}" cy="${Y(m.a_before)}" r="10" fill="#fff" stroke="${MOMENT}" stroke-width="2"/>
        <text x="${X(m.t)}" y="${Y(m.a_before) + 4}" text-anchor="middle" class="rp-ax" style="fill:${MOMENT};font-weight:600">${key.indexOf(m) + 1}</text></g>`).join("")}</svg>`;
  };

  const draw = () => {
    const isKey = (x) => (x.kind === "opening" && x.lines) || (x.swing != null && Math.abs(x.swing) >= cut);   // the opening always, one a match
    const key = [...r.moments, ...accts].filter(isKey).sort((a, b) => a.t - b.t || (a.event ? 1 : 0) - (b.event ? 1 : 0));
    const rest = r.moments.filter((m) => !isKey(m));
    const restA = accts.filter((a) => !isKey(a));
    const inKey = new Set(key.flatMap((m) => m.deaths));      // a flag card's or an account's window
    const lone = r.deaths.map((_, i) => i).filter((i) => !inKey.has(i) && r.deaths[i].with == null);
    view.querySelector("#rp-chart").innerHTML = chart(key);
    view.querySelector("#rp-map").innerHTML = hall(key);
    view.querySelector("#rp-cutv").textContent = `${cut} WP`;
    view.querySelector("#rp-cutv2").textContent = `${cut} WP`;
    view.querySelector("#rp-key").innerHTML = key.length ? key.map((m, i) => (m.event ? card(m, i + 1) : acctCard(m, i + 1))).join("") : `<p class="muted">No flag decision, split or push on a flagger moved the win chance by ${cut} WP or more.</p>`;
    view.querySelector("#rp-lone").innerHTML = lone.length ? `<details class="rp-lone-d"${loneOpen ? " open" : ""}><summary><h3 class="rp-h">Deaths outside the key moments <span class="muted">(${lone.length})</span></h3></summary><ul class="rp-deaths">${lone.map((i) => death(r.deaths[i], i)).join("")}</ul></details>` : "";
    const restAll = [...rest.map((m) => ({ t: m.t, html: `<p><b>${clock(m.t)}</b> <span class="muted">Flag:</span> ${esc(m.event)} <span class="muted">${esc(m.team)} ${m.chance[0]}% to ${m.chance[1]}%</span></p>${mk.row(fid(m), "decision", m.event)}` })),
      ...restA.map((a) => ({ t: a.t, html: `<details class="rp-acct-d"><summary><b>${clock(a.t)}</b> <span class="muted">${esc(KIND[a.kind] || a.kind)}:</span> ${esc(a.lines[0][1])} <span class="muted">${a.swing == null ? "" : `${esc(a.team)} ${Math.round(a.chance.before)}% to ${Math.round(a.chance.before + a.swing)}%`}</span></summary>
        <div class="rp-break">${a.lines.slice(1).map(([k, l]) => `<p class="${ALINE[k] || ""}">${esc(l)}</p>`).join("")}<p><span class="muted">Win chance:</span> ${acctChance(a)}</p></div></details>${mk.row(aid(a), "decision", a.lines[0][1])}` }))].sort((x, y) => x.t - y.t);
    view.querySelector("#rp-rest").innerHTML = `<summary>Other moments (${restAll.length + r.other_moments.length})</summary>
      ${restAll.map((x) => x.html).join("")}
      ${r.other_moments.map((m) => `<p><b>${clock(m.t)}</b> <span class="muted">${esc(KIND[m.kind] || m.kind)}:</span> ${esc(m.reads)}</p>${mk.row(oid(m), "decision", m.reads)}`).join("")}`;
    view.querySelector("#rp-mk-head").innerHTML = mk.head();
    view.querySelector("#rp-mk-foot").innerHTML = mk.foot();
    mk.refresh(view);
  };

  view.innerHTML = `
    <div class="rp-tools rp-noprint"><button class="btn small" id="rp-clean">Clean view for PDF</button></div>
    <div class="rp-cleanbar rp-noprint"><span>Clean view: open and closed parts are frozen as they were.</span>
      <button class="btn small primary" id="rp-print">Save as PDF</button><button class="btn small" id="rp-back">Back to the working view</button></div>
    <div class="rp-head"><div><h2>[${esc(A.tag)}] v [${esc(B.tag)}]</h2>
      <p class="lede">${named(A)} v ${named(B)} · ${esc(r.map)} · ${esc(r.occ || "")} · ${esc(r.date)} · ${clock(r.dur)} ·
        <a href="https://gvg.report/report/${esc(r.rid)}" target="_blank" rel="noopener">GvG Report</a></p></div>
      <span class="rp-result">${esc(r.result)}</span></div>
    <div id="rp-mk-head"></div>
    <div class="rp-top">
    <div class="rp-metrics">
      <div><span class="muted">Initial Win Chance</span><b>${r.start_chance != null ? `${esc(A.tag)} ${Math.round(r.start_chance)}% · ${esc(B.tag)} ${Math.round(chanceOf(B.tag, r.start_chance))}%` : "not read"}</b></div>
      <div><span class="muted">Deaths</span><b>${esc(A.tag)} ${A.deaths} · ${esc(B.tag)} ${B.deaths}</b></div></div>
    <div class="rp-teams">${lineup(A)}${lineup(B)}</div>
    <div class="rp-cols"><div>
      <h3 class="rp-h">${esc(A.tag)}'s Win Chance</h3>
      <div id="rp-chart"></div>
      <p class="rp-cut-fixed muted small">Key moments: the opening, and the flag decisions, splits and pushes on a flagger after which the win chance moved by <span id="rp-cutv2"></span> or more.</p>
      <div class="rp-cut"><label for="rp-cutr">Key moments: win chance moved by at least</label>
        <input type="range" id="rp-cutr" min="0" max="25" step="1" value="${cut}"><span id="rp-cutv"></span></div></div>
      <div><h3 class="rp-h">${esc(r.map)}</h3><div id="rp-map"></div></div></div>
    </div>
    <div id="rp-key"></div>
    <div id="rp-lone"></div>
    <details id="rp-rest" class="rp-rest"></details>
    <div id="rp-mk-foot"></div>
    <p class="muted small rp-work-only">The engine's reading at ${esc(r.engine)} (written ${esc(r.written)}${r.prices === "model" ? "; priced by the win model" : ""}). The alternatives and a split's similar spots are readings, not advice: spot by spot they do not yet hold on unseen matches.</p>`;
  view.querySelector("#rp-cutr").addEventListener("input", (e) => { cut = +e.target.value; draw(); });
  const body = document.body;
  const leave = () => { body.classList.remove("rp-clean"); window.removeEventListener("hashchange", leave); };
  view.querySelector("#rp-clean").onclick = () => { body.classList.add("rp-clean"); window.addEventListener("hashchange", leave); scrollTo({ top: 0 }); };
  view.querySelector("#rp-back").onclick = leave;
  view.querySelector("#rp-lone").addEventListener("toggle", (e) => { if (e.target.classList?.contains("rp-lone-d")) loneOpen = e.target.open; }, true);
  view.querySelector("#rp-print").onclick = () => window.print();
  // frozen: in the clean view nothing opens or closes, and the chart and map do not jump to a moment
  view.addEventListener("click", (e) => {
    if (body.classList.contains("rp-clean") && e.target.closest("summary, .rp-go")) { e.preventDefault(); e.stopPropagation(); }
  }, true);
  view.addEventListener("click", (e) => {
    const g = e.target.closest(".rp-go"); if (!g) return;
    const el = document.getElementById(g.dataset.go); if (!el) return;
    el.querySelector("details")?.setAttribute("open", "");
    el.scrollIntoView({ behavior: "smooth", block: "center" });
    el.classList.remove("rp-flash"); void el.offsetWidth; el.classList.add("rp-flash");
  });
  mk.wire(view);
  draw();
}
