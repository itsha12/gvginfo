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
let team = "";             // the team toggle: "" both teams side by side, or one team's tag
let mode = "key";          // the view toggle: "key" (key moments) or "cycles" (the two-minute cycles of the base res)
const CYCLE = 120;
const UNITS = [            // a cycle's tally, each team, in every unit (R-912)
  ["flag_s", "Flag seconds", "seconds its flag stood on the stand", (v) => `${v} s`],
  ["kills", "Kills", "players of the other team killed", (v) => v],
  ["npcs", "NPCs", "the other team's NPCs killed", (v) => v],
  ["lord", "Lord damage", "damage on the other team's Lord (gvg.report's record)", (v) => v],
  ["aggr", "Aggressiveness", "the 28:00 score (R-634)", (v) => v],
  ["monk_energy", "Monks' energy", "the team's monks, average over the two minutes (gvg.report's model)", (v) => v],
];

const fromBranch = (path) => {
  const s = { owner: "itsha12", repo: "gvginfo", ...settings() };
  return fetch(`https://raw.githubusercontent.com/${s.owner}/${s.repo}/reports/${path}`, { cache: "no-cache" }).then((x) => (x.ok ? x.json() : null)).catch(() => null);
};

// Each decision's sentence on the team report, with a marking box (R-990, amending R-954; `cases.usual_lines`, the report file's `usual`). Off until
// R-947's check (Reading) and the gate R-956 (Sentences) have landed: then set true. Until then `#/report/<id>/lines` shows them for a look.
// The page takes the sentence as it comes (`line`) and keys the mark by the play's id: it never reads the words.
const LINES_ON = false;
const UKIND = { flag: "Flag", again: "Run again", split: "Split", numbers: "Numbers", main: "Main fight", boost: "Boost", res: "Base res" };

export async function renderReport(view, [rid, flag] = []) {
  if (!rid) { view.innerHTML = `<h2>Match report</h2><p class="lede">Open a report from Recent matches.</p>`; return; }
  view.innerHTML = `<h2>Match report</h2><p class="muted">Loading…</p>`;
  const r = await fromBranch(`${encodeURIComponent(rid)}.json`);
  if (!r) {
    view.innerHTML = `<h2>Match report</h2>
      <div class="empty-state">No report for this match. Reports cover the matches the engine reads: from 1 September, without henchmen, up to the last full run.</div>
      <p><a href="https://gvg.report/report/${esc(rid)}#map" target="_blank" rel="noopener">Open the replay on gvg.report</a>.</p>`;
    return;
  }
  // the two-minute tallies and round 2's execution entries: in the report file once the exporter writes them (export.py cycles, round2); until then a
  // file beside the site for the matches it covers (assets/proto/team-report/<id>.json, made by the same functions from the Reading lane's branch)
  const tr = r.cycles ? { cycles: r.cycles, execution: r.execution, usual: r.usual, from: null }
    : await fetch(`assets/proto/team-report/${encodeURIComponent(rid)}.json`).then((x) => (x.ok ? x.json() : null)).then((p) => p && { cycles: p.cycles, execution: p.execution, usual: p.usual, from: p.engine }).catch(() => null);
  const linesOn = LINES_ON || flag === "lines";
  const U = (linesOn && tr?.usual) || [];
  let uUsed = new Set();     // the sentences already placed on a card in this drawing of the cycles
  await loadMarks();
  const mk = marking(r, () => draw());
  const fid = (m) => `f-${m.t}-${m.team}`, did = (d) => `d-${d.t}-${d.team}-${d.who}`, oid = (m) => `o-${m.kind}-${m.t}`;
  let tv = false;            // drawing the team report (the 2-minute cycles): the decisions carry round 3's places and no mark this round
  const dmk = (id, text) => (tv ? "" : mk.row(id, "decision", text));
  const R3 = `<dt class="tr-r3">Result at Time X</dt><dd class="tr-r3">round 3</dd>
        <dt class="tr-r3">Usual result of the same call</dt><dd class="tr-r3">round 3: what teams in like spots making this call usually got</dd>
        <dt class="tr-r3">Time X</dt><dd class="tr-r3">round 3: the time this kind of call takes to show on the chance of winning, measured</dd>`;
  // a decision's sentence (R-990): on the card of the same team and second, in place of round 3's three places; a decision with no card is an entry
  // of its own in the team's Decisions. Each is marked as a decision is (is it one, and is it read correctly), by the play's id.
  const uid = (u) => `u-${u.id}`;
  const takeU = (team, t) => { const us = U.filter((u) => u.team === team && u.t === t && !uUsed.has(u)); us.forEach((u) => uUsed.add(u)); return us; };
  const uRows = (us) => us.map((u) => `<dt>The call and the usual${us.length > 1 ? ` (${esc(u.call)})` : ""}</dt><dd>${esc(u.line)}</dd>`).join("");
  const uMarks = (us) => us.map((u) => mk.row(uid(u), "decision", u.line)).join("");
  const r3For = (team, t) => { if (!tv) return { dl: "", box: "" }; const us = takeU(team, t); return us.length ? { dl: uRows(us), box: uMarks(us) } : { dl: R3, box: "" }; };
  const uEntry = (u) => `<article class="rp-card" id="tr-u-${esc(u.id)}" style="border-left-color:${C[u.team]}"><details class="rp-card-d" open>
      <summary><header><b>${clock(u.t)} · ${esc(UKIND[u.kind] || cap(u.kind))}: ${esc(u.scenario)}</b> <span class="muted">${esc(u.team)} decides</span></header></summary>
      <dl class="rp-dl"><dt>Decision</dt><dd><b>${esc(cap(u.call))}</b></dd><dt>The call and the usual</dt><dd>${esc(u.line)}</dd></dl>
      ${mk.row(uid(u), "decision", u.line)}</details></article>`;
  const aid = (a) => `o-${a.kind}-${a.t}-${a.by || a.team}`;      // an account (split, push on a flagger, opening): a decision, as the Other moments line it replaces
  const accts = r.accounts || [];
  const outline = r.map_id != null ? await fetch(`data/maps/outline/${r.map_id}.json`).then((x) => (x.ok ? x.json() : null)).catch(() => null) : null;
  const [A, B] = r.teams;
  const C = { [A.tag]: SIDE[A.side] || "#1f5fd1", [B.tag]: SIDE[B.side] || "#c62828" };
  const named = (t) => `${esc(t.guild)} [${esc(t.tag)}]`;
  const pc = (v) => `${v > 0 ? "+" : ""}${v}%`;
  const wp = (v) => `${v > 0 ? "+" : ""}${v} WP`;
  const foe = (t) => (t === A.tag ? B.tag : A.tag);
  // whose column a moment goes in: a flag card the team that decides; an account the team it is told for (a split: the team that answers it; a push:
  // the team that pushes), the other team getting a one-line pointer; the opening both teams'; an Other moments line the team its words begin with
  const ownerLine = (m) => [A.tag, B.tag].find((t) => m.reads.startsWith(`${t} `) || m.reads.startsWith(`${t}'s`)) || [A.tag, B.tag].find((t) => m.reads.includes(t)) || A.tag;
  const mine = (t) => !team || t === team;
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
  // his points of 2 December (two rounds): the situation in the lead, then what the team did (Decision; the split), then its win chance, then what
  // other teams got in like spots, then the result, then the details that bore on the call (flag situation, pit, morale, main fight). Only the
  // decision bold; an answer row only where the other team answers (a push). No base res row on a card. Colons after a result's label.
  // The deaths of the window folded, their counts in the title.
  const cap = (x) => x.charAt(0).toUpperCase() + x.slice(1);
  const low = (x) => x.charAt(0).toLowerCase() + x.slice(1);
  const colon = (x) => x.replace(/^(Deaths|NPCs lost|Boosts|Flag lead change|Dead) (?=[^:])/, "$1: ");
  const ALTS = (txt) => txt.split("; ").map((x) => x.match(/^(.*) ([-+][\d.]+) \((\d+) cases\)$/)).filter(Boolean).map((x) => [x[1], x[2], x[3]]);
  const nm = (x) => x.replace(/ \(([^)]*)\)/, ", $1");            // an answer's name in a sentence: "holding off, no runner out at 15 s"
  const best = (alts) => alts.reduce((b, x) => (b == null || parseFloat(x[1]) > parseFloat(b[1]) ? x : b), null);
  // the engine's verdict on the team's answer, in plain words: "6.8 win points under the best answer (+1.9 to +11.8), against what the data favours"
  // the engine's verdict on the team's answer ("6.8 win points under the best answer (+1.9 to +11.8), against what the data favours"), as a kind
  const verdictOf = (judge) => {
    const w = ((judge || "").match(/^(?:[\d.]+ win points under the best answer \([^)]*\), )?(.*?)\.?$/) || [])[1] || "";
    return /^the answer the data favours/.test(w) ? "best" : /^against what the data favours/.test(w) ? "against" : /^no clear difference/.test(w) ? "level"
      : /^too few/.test(w) ? "few" : w ? cap(w) + "." : "";
  };
  // what other teams got in like spots, in his form (2 December, MBP v Crew): the team's own decision and its average on the first line; then whether
  // there is a better option, naming the best answer with its figure ("[within margin]" when the gap is within chance)
  //   MBP's decision (holding off, no runner out at 15 s): +4.7 WP on average (60 cases)
  //   No clear better option. A runner out by 15 s: +8.7 WP (60 cases) [within margin].   |   Clear better option. Holding off, ...: +6.1 WP (60 cases).
  const others = (team, mineKey, alts, judge) => {
    const own = mineKey ? alts.find((x) => x[0] === mineKey || x[0].startsWith(mineKey)) : null, b = best(alts);
    const li = [], v = verdictOf(judge), other = b && b !== own;
    const bestTxt = other ? `${esc(cap(nm(b[0])))}: ${esc(b[1])} WP (${b[2]} cases)` : "";
    if (own) li.push(`${esc(team)}'s decision (${esc(nm(own[0]))}): <b>${esc(own[1])} WP</b> on average (${own[2]} cases)`);
    if (v === "best") li.push(`${esc(team)}'s decision was clearly the best.`);
    else if (v === "against") li.push(other ? `Clear better option. ${bestTxt}.` : `Clear better option.`);
    else if (v === "level") li.push(other ? `No clear better option. ${bestTxt} [within margin].` : `No clear better option: ${esc(team)}'s decision scored best.`);
    else {
      if (other) li.push(`Best answer: ${bestTxt}.`);
      if (v === "few") li.push(`Too few teams answered as ${esc(team)} did to say.`);
      else if (v) li.push(esc(v));
    }
    return li;
  };
  // a flag card's answer, as the similar spots name it, from the last sentence of the card's similar-spots line ("MBP held off: ...")
  const flagMine = (txt, team) => {
    const i = txt.lastIndexOf(`${team} `), s = i < 0 ? "" : txt.slice(i + team.length + 1);
    const m = s.match(/^(held off|had a runner out|[^:.]*double run[^:.]*)(?:: (.*?))?\.?$/);
    if (!m) return null;
    return { key: m[1] === "held off" ? "holding off" : m[1] === "had a runner out" ? "a runner out" : "a double run", judge: m[2] || "" };
  };
  const flagOthers = (mo) => {
    const out = [];
    if (mo.alts.length) {
      const f = flagMine(mo.lines[4], mo.team);
      out.push(`<ul class="rp-res">${others(mo.team, f && f.key, mo.alts, f ? f.judge : "").map((x) => `<li>${x}</li>`).join("")}</ul>`);
    } else out.push(`<span class="muted">${esc(mo.lines[4].replace(/^Similar spots: /, "").replace(new RegExp(` ${mo.team} (held off|had a runner out)\\.$`), ""))}</span>`);
    if (mo.second) {
      const m = mo.second.match(/^Second look, (.*?), 180 s on, [^:]*: (.*?): (?:the data favours .*?\)|no clear difference \([^)]*\))[^.]*\. (.*)$/);
      const f = m && flagMine(m[3], mo.team), alts = m ? ALTS(m[2]) : [];
      out.push(m && alts.length ? `<span class="muted">Second look, ${esc(m[1])}:</span><ul class="rp-res">${others(mo.team, f && f.key, alts, f ? f.judge : "").map((x) => `<li>${x}</li>`).join("")}</ul>` : `<span class="muted">${esc(mo.second)}</span>`);
    }
    if (mo.no_second) out.push(`<span class="muted">${esc(mo.no_second)}</span>`);
    return out.join("");
  };
  // the card's own team first, as its result lines are
  const deathsIn = (list, first = A.tag) => {
    if (!list.length) return "";
    const n = (t) => list.filter((i) => r.deaths[i].team === t).length;
    const [t1, t2] = first === B.tag ? [B.tag, A.tag] : [A.tag, B.tag];
    return `<details class="rp-win-d"><summary>Deaths in this window: ${esc(t1)} ${n(t1)}, ${esc(t2)} ${n(t2)}</summary>
      <ul class="rp-deaths">${list.filter((i) => r.deaths[i].with == null).map((i) => death(r.deaths[i], i)).join("")}</ul></details>`;
  };
  const OTHERS = "In other matches";
  // the details that bore on the call, folded as the window's deaths are (his point 8, 2 December): "Additional context"
  const context = (rows) => (rows.length ? `<details class="rp-win-d rp-ctx"><summary>Additional context</summary><dl class="rp-dl">${rows.map(([k, v]) => `<dt>${k}</dt><dd>${v}</dd>`).join("")}</dl></details>` : "");
  // morale at the start and the end of the window, each team on its line, the card's team first (his point 6): "MBP 0% → MBP 0%"
  const moraleRow = (s, e, first) => {
    const ts = first === B.tag ? [B.tag, A.tag] : [A.tag, B.tag];
    return ts.map((t) => `${esc(t)} ${pc(s[t])}${e ? ` → ${esc(t)} ${pc(e[t])}` : ""}`).join("<br>");
  };
  // a card's title says what happens, with its kind (his point 3): "Flag: Crew's Mesmer sets off for a flag (single run)."; the kind of call and the
  // team deciding follow, muted. A split's "sent against X" is dropped (the "answers" beside it says who).
  const unsent = (x) => x.replace(/, sent against [^.,]+(?=\.)/, "");
  const card = (mo, n, open = true, withDeaths = true) => {
    const lead1 = mo.lead_change == null ? null : +(mo.lead0 + mo.lead_change).toFixed(2);
    const leadTxt = (v) => (Math.abs(v) < 0.005 ? "level" : `${v > 0 ? mo.team : mo.foe} +${Math.abs(v).toFixed(2)}`);
    const stand = mo.stand.replace(/, boost in (\d+) s\./, ". Boost in $1 s.");
    const shown = withDeaths && mo.deaths.length;
    const u3 = r3For(mo.team, mo.t);
    // the window's deaths line goes when the folded list below gives the same counts
    const sameDeaths = shown && mo.deaths_n && [[mo.deaths_n[0], mo.deaths_n[1]], [mo.deaths_n[2], mo.deaths_n[3]]].every(([t, k]) => mo.deaths.filter((i) => r.deaths[i].team === t).length === k);
    return `<article class="rp-card" id="rp-m-${mo.t}" style="border-left-color:${C[mo.team]}"><details class="rp-card-d"${open ? " open" : ""}>
      <summary><header>${n ? `<span class="rp-num" style="border-color:${MOMENT};color:${MOMENT}">${n}</span>` : ""}
        <b>${clock(mo.t)} · Flag: ${esc(mo.event)}</b> <span class="muted">${esc(cap(mo.scenario))} · ${esc(mo.team)} decides · ${esc(mo.team)} ${wp(mo.swing)}</span></header></summary>
      <dl class="rp-dl">
        <dt>Decision</dt><dd><b>${esc(mo.decision)}</b></dd>
        <dt>Win chance</dt><dd>${esc(mo.team)} ${mo.chance[0]}% to ${mo.chance[1]}% (${wp(mo.chance[2])})${tv ? ` <span class="muted">at ${clock(mo.t)}, then 180 s on</span>` : ""}${mo.began != null ? ` <span class="muted">(${mo.began}% at 0:00)</span>` : ""}</dd>
        <dt>${OTHERS}</dt><dd>${flagOthers(mo)}</dd>
        <dt>Result, 180 s on</dt><dd><ul class="rp-res">
          ${mo.result.map((x) => `<li>${esc(colon(x))}</li>`).join("")}
          ${lead1 == null ? "" : `<li>Flag lead: ${esc(leadTxt(mo.lead0))} → ${esc(leadTxt(lead1))} ${mo.up_after.length ? `(${mo.up_after.map((t) => `${esc(t)}'s next flag is already up`).join("; ")})` : ""}</li>`}
          ${mo.deaths_n && !sameDeaths ? `<li>Deaths in this window: ${esc(mo.deaths_n[0])} ${mo.deaths_n[1]}, ${esc(mo.deaths_n[2])} ${mo.deaths_n[3]}</li>` : ""}
          ${mo.boosts_n ? `<li>Boosts in window: ${esc(mo.boosts_n[0])} ${mo.boosts_n[1]}, ${esc(mo.boosts_n[2])} ${mo.boosts_n[3]}</li>` : ""}</ul></dd>
        ${u3.dl}
      </dl>
      ${u3.box}
      ${context([["Flag situation", `${/^Run again/.test(mo.stand) || !stand ? "" : esc(stand) + " "}${esc(mo.flags)}.`],
        ["Main fight", `${esc(mo.fight)} (${esc(mo.fight_up)})${mo.places.length ? "<br>" + mo.places.map(esc).join("<br>") : ""}`],
        ["Morale", moraleRow(mo.morale, mo.morale_end, mo.team)]])}
      ${shown ? deathsIn(mo.deaths, mo.team) : ""}
      ${dmk(fid(mo), mo.event)}
    </details></article>`;
  };

  // an account (cases.accounts, round 1) laid out as a flag card is (his word, 2026-11-30): the spot taken apart into the card's rows, the answer as
  // the decision, what followed as the result 180 s on, the similar spots as what other teams got. The engine's words are kept; only their order moves.
  const L = (a, k) => (a.lines.find(([x]) => x === k) || [])[1] || "";
  const after = (txt) => txt.replace(/^[^:]*?: /, "");                 // a line without its lead-in ("The answer: ...")
  const morale = (txt) => txt.replace(/^morale \(the eight summed\) /, "").replace(/no death penalty or boost/g, "0%").replace(/ ([-+]\d+)(?=,|$)/g, " $1%").replace(", ", "; ");
  const spot = (a) => {
    const parts = after(L(a, "spot")).replace(/\.$/, "").split("; ");
    const o = { flag: [], fight: "", places: [], morale: "", res: null, pit: "", other: [] };
    for (const p of parts) {
      if (/^main fight /.test(p)) o.fight = p.replace(/^main fight /, "");
      else if (/main team at|'s at /.test(p)) o.places = p.split(/, (?=\w+'s at )/).map((x) => x.replace(/^(\w+)'s at /, "$1's main team at "));
      else if (/^morale /.test(p)) o.morale = morale(p);
      else if (/^base res in (\d+) s/.test(p)) o.res = +p.match(/^base res in (\d+) s/)[1];
      else if (/'s pit: /.test(p)) o.pit = p;
      else if (/chance of winning/.test(p)) continue;
      else if (/holds the stand|flags|flagging|flag run|stand is empty|level/.test(p)) o.flag.push(p.charAt(0).toUpperCase() + p.slice(1));
      else o.other.push(p);
    }
    return o;
  };
  const results = (a) => after(L(a, "followed")).replace(/\.$/, "").split("; ").filter((x) => !/chance of winning/.test(x)).map((x) => x.charAt(0).toUpperCase() + x.slice(1));
  const similar = (a) => {
    const t = L(a, "similar"); if (!t) return null;
    const m = t.match(/^Similar spots \(([^)]*)\), (.*?): (.*?): (the data favours .*?|no clear difference.*?)(?: over the next best| between the two best answers)?\. (\w+) answered with "([^"]+)"(?:: (.*?))?\.?$/);
    if (!m) return { raw: t };
    return { what: m[1], head: m[2], alts: ALTS(m[3]), verdict: m[4], who: m[5], answer: m[6], word: m[7] || "" };
  };
  // the held-out test of "In other matches", said once at the report's foot, one line a kind of moment (his word, 2 December, point 5 (b)): whether that
  // kind's similar spots hold as advice on matches the engine had not seen, or are a description only. Built from each split's `tested` line; a line
  // whose form is not known is shown as it is (never dropped, R-460). Flag cards carry no such test in the report file: said so, a description only.
  const testedKind = (txt) => {
    let m = txt.match(/^On unseen matches, for (.*?): teams whose answer matched clear advice against those whose answer did not, ([-+\d.]+) win points \(([^)]*)\); (.*?)\.?$/);
    if (m) {
      const holds = /hold as advice/.test(m[4]) && !/reading, not advice/.test(m[4]);
      return { kind: m[1], holds, txt: holds
        ? `holds as advice. On matches the engine had not seen, teams that answered as the data favours did ${m[2]} WP better than those that did not (${m[3]}).`
        : `a description only. On matches the engine had not seen, answering as the data favours showed no clear gain (${m[2]} WP, ${m[3]}).` };
    }
    m = txt.match(/^On unseen matches: too few cases with clear advice for (.*?) to test it/);
    if (m) return { kind: m[1], holds: false, txt: "a description only. Too few matches the engine had not seen to test it." };
    return { kind: null, holds: false, txt };
  };
  const SIZE = { "a split of one player": 1, "a split of two players": 2, "a split of three players": 3, "a split of four or more": 4 };
  const testedFoot = () => {
    const seen = new Map();
    for (const a of accts) { const t = a.kind === "split" && L(a, "tested"); if (t && !seen.has(t)) seen.set(t, testedKind(t)); }
    const rows = [...seen.values()].sort((x, y) => (SIZE[x.kind] || 9) - (SIZE[y.kind] || 9))
      .map((x) => `<li>${x.kind ? `<b>${esc(cap(x.kind))}:</b> ${esc(x.txt)}` : esc(x.txt)}</li>`);
    if (r.moments.length) rows.push(`<li><b>A flag run and its answer:</b> a description only. This report holds no test of these on matches the engine had not seen.</li>`);
    return rows.length ? `<section class="rp-tested"><h3 class="rp-h">Is "In other matches" advice?</h3><p class="muted small">Each kind of moment, tested on matches the engine had not seen.</p><ul>${rows.join("")}</ul></section>` : "";
  };
  const acctHead = (a) => a.kind === "split" ? `${esc(a.by)} splits (${a.size}) · ${esc(a.team)} answers`
    : a.kind === "push flagger" ? `${esc(a.team)} decides` : `${esc(A.tag)} v ${esc(B.tag)}`;
  // the opening's lead (his point of 2 December): no "The opening.", each team on its own line, then who caps first
  const openingLead = (txt) => {
    const s = txt.replace(/^The opening\. /, "");
    const [t1, t2] = s.startsWith(`${B.tag}: `) ? [B.tag, A.tag] : [A.tag, B.tag];
    const i2 = s.indexOf(`. ${t2}: `), i3 = i2 < 0 ? -1 : s.indexOf(". ", i2 + 2);
    if (!s.startsWith(`${t1}: `) || i2 < 0) return `<p class="rp-lead">${esc(s)}</p>`;
    const line = (x) => `<p class="rp-lead">${esc(x)}</p>`;
    return line(s.slice(0, i2 + 1)) + line(i3 < 0 ? s.slice(i2 + 2) : s.slice(i2 + 2, i3 + 1)) + (i3 < 0 ? "" : line(s.slice(i3 + 2)));
  };
  const acctCard = (a, n, open = true, withDeaths = true) => {
    const col = a.kind === "opening" ? MOMENT : C[a.team];
    const o = a.kind === "opening" ? null : spot(a);
    const ch = a.chance, aft = a.swing == null ? null : Math.round((ch.before + a.swing) * 10) / 10;
    const sim = a.kind === "split" ? similar(a) : null;
    // the result's deaths line goes when the folded list below gives the same counts (less repetition, his point of 2 December)
    const dn = (L(a, "followed").match(/deaths: (\S+) (\d+), (\S+) (\d+)/) || []).slice(1);
    const sameDeaths = withDeaths && a.deaths.length > 0 && dn.length === 4
      && [[dn[0], +dn[1]], [dn[2], +dn[3]]].every(([t, k]) => a.deaths.filter((i) => r.deaths[i].team === t).length === k);
    const dl = [], cx = [];                                    // cx: the rows folded under "Additional context"
    const moraleR = () => ["Morale", a.morale ? moraleRow(a.morale[0], a.morale[1], a.team) : esc(o.morale)];
    const chanceRow = () => ["Win chance", aft == null ? "not read" : `${esc(a.team)} ${Math.round(ch.before)}% to ${Math.round(aft)}% (${wp(a.swing)})${tv ? ` <span class="muted">at ${clock(a.t)}, then 180 s on</span>` : ""}${ch.at_0 != null ? ` <span class="muted">(${Math.round(ch.at_0)}% at 0:00)</span>` : ""}`];
    const fightRow = (extra = []) => ["Main fight", `${esc(o.fight)}${[...o.places, ...extra].map((x) => "<br>" + esc(colon(cap(x)))).join("")}`];
    const resultRow = (more = []) => ["Result, 180 s on", `<ul class="rp-res">${[...results(a).map(colon).filter((x) => !(sameDeaths && /^Deaths: /.test(x))), ...more].map((x) => `<li>${esc(x)}</li>`).join("")}</ul>`];
    if (a.kind === "split") {
      // no flag situation and no base res on a split; the trade folded into the result, its two halves said as on the split and elsewhere
      // "Elsewhere" ends at the flag lead, the match's end or the boosts, all three in the result already; each team's losses said in full
      const tr = L(a, "trade").match(/on the split (.*?); away from it (.*?)(?:, the flag lead moves|, the match ends|, boosts|\.?$)/);
      const trade = tr ? [`On the split: ${tr[1].replace(/ and loses /, ", loses ")}`, `Elsewhere: ${tr[2].replace(/^(\S+) loses (.*?) and (\S+) (?!loses )/, "$1 loses $2; $3 loses ")}`] : L(a, "trade") ? [after(L(a, "trade")).replace(/\.$/, "")] : [];
      dl.push(["Decision", `<b>${esc(after(L(a, "answer")))}</b>`]);
      dl.push(chanceRow());
      dl.push([OTHERS, sim && sim.alts ? `<ul class="rp-res">${others(a.team, sim.answer, sim.alts, sim.word).map((x) => `<li>${x}</li>`).join("")}</ul>`
        : sim ? `<span class="muted">${esc(cap(sim.raw.replace(/^Similar spots: /, "")))}</span>` : `<span class="muted">not read</span>`]);
      dl.push(resultRow(trade));
      // his order for the folded details (point 8): the split, morale, pit, main fight
      cx.push(["The split", esc(after(L(a, "split")))]);
      if (a.morale || o.morale) cx.push(moraleR());
      if (o.pit) cx.push(["Pit", esc(o.pit.replace(/^\w+'s pit: /, ""))]);
      cx.push(fightRow(o.other));
    } else if (a.kind === "push flagger") {
      dl.push(["Decision", `<b>${esc(a.by)} pushes ${esc(foe(a.by))}'s flagger (${esc(a.flagger)}, ${esc(a.flagger_was || "carrying")}) with ${a.pushers.length} (${a.pushers.map(esc).join(", ")})</b>`]);
      dl.push([`${esc(foe(a.by))}'s answer`, `<b>${a.helped && a.helped.length ? `Sends help (${a.helped.map(esc).join(", ")})` : "No help sent"}</b>`]);     // his point 6 (R-982): the Decision, then the answer, both bold
      dl.push(chanceRow());
      dl.push([OTHERS, `<span class="muted">Not read yet for a push on a flagger.</span>`]);
      dl.push(["The flag", esc(after(L(a, "flag")))]);
      dl.push(resultRow());
      cx.push(["Flag situation", `${[...o.flag, ...o.other].map((x) => esc(colon(cap(x)))).join(". ")}.`]);
      if (a.morale || o.morale) cx.push(moraleR());
      if (o.pit) cx.push(["Pit", esc(o.pit.replace(/^\w+'s pit: /, ""))]);
      cx.push(fightRow());
    } else {
      // the opening: the chance at 0:00 and at 1:00 only (1:00 from the record's chance.after["60"] once exported so, else the report's series)
      const m = L(a, "chance").match(/^(\S+)'s chance of winning: ([\d.]+)% at 0:00/);
      const of = (tag, v) => (tag === A.tag ? v : 100 - v);
      const s60 = ch && ch.after && ch.after["60"] != null ? ch.after["60"] : (() => { const v = (r.series.find(([t, x]) => t === 60 && x != null) || [])[1]; return v == null || !m ? null : of(m[1], v); })();
      const v0 = ch && ch.before != null ? ch.before : r.start_chance != null && m ? of(m[1], r.start_chance) : null;
      if (m && s60 != null && v0 != null) {
        const d = Math.round((s60 - v0) * 10) / 10;
        dl.push(["Win chance", `${esc(m[1])}'s chance of winning: ${m[2]}% at 0:00 (teams' strength and flag lead the hall gives), ${Math.round(s60)}% at 1:00 (${d > 0 ? "+" : ""}${d.toFixed(1)})`]);
      } else dl.push(["Win chance", esc(L(a, "chance"))]);
    }
    const dz = a.deaths;
    const alts = "";
    const u3 = a.kind === "opening" ? { dl: "", box: "" } : r3For(a.team, a.t);
    return `<article class="rp-card" id="rp-a-${a.t}-${esc(a.by || a.team)}" style="border-left-color:${col}"><details class="rp-card-d"${open ? " open" : ""}>
      <summary><header>${n ? `<span class="rp-num" style="border-color:${MOMENT};color:${MOMENT}">${n}</span>` : ""}
        ${a.kind === "opening" ? `<b>${clock(a.t)} · ${esc(KIND[a.kind] || a.kind)} · ${acctHead(a)}</b>`
          : `<b>${clock(a.t)} · ${esc(KIND[a.kind] || a.kind)}: ${esc(unsent(L(a, "head")))}</b> <span class="muted">${acctHead(a)}${a.swing == null ? "" : ` · ${esc(a.team)} ${wp(a.swing)}`}</span>`}</header></summary>
      ${a.kind === "opening" ? openingLead(L(a, "head")) : ""}
      <dl class="rp-dl">${dl.map(([k, v]) => `<dt>${k}</dt><dd>${v}</dd>`).join("")}${u3.dl}</dl>
      ${u3.box}
      ${context(cx)}
      ${withDeaths && dz.length ? deathsIn(dz, a.kind === "opening" ? A.tag : a.team) : ""}
      ${alts}
      ${dmk(aid(a), a.lines[0][1])}
    </details></article>`;
  };
  // in the other team's column: one line pointing to the account (the split sent against them, the push on their flagger)
  const pointer = (a) => `<p class="muted rp-ptr"><b>${clock(a.t)}</b> ${esc(KIND[a.kind])}: ${esc(unsent(L(a, "head").split(". ")[0] + "."))} <a href="#" data-go-to="rp-a-${a.t}-${esc(a.by || a.team)}">The account is under ${esc(a.team)}'s</a>.</p>`;
  const elId = (x) => (x.lines && !x.event ? `rp-a-${x.t}-${x.by || x.team}` : `rp-m-${x.t}`);

  // the hall: gvg.report's walkable outline, the key moments where the deciding team stood, the deaths where they fell
  const hall = (key) => {
    if (!outline) return `<p class="muted">No outline for this hall.</p>`;
    const [x0, y0, x1, y1] = typeof outline.bounds === "string" ? JSON.parse(outline.bounds) : outline.bounds;
    const traps = typeof outline.traps === "string" ? JSON.parse(outline.traps) : outline.traps;
    const pad = 300, Y = (y) => -y, R = (x1 - x0) / 90;
    const d = traps.map(([a, b, yt, c, e, yb]) => `M${a} ${Y(yt)}L${b} ${Y(yt)}L${e} ${Y(yb)}L${c} ${Y(yb)}Z`).join("");
    const dot = (dd, i) => { if (!dd.at || !mine(dd.team)) return ""; const [x, y] = dd.at, col = C[dd.team]; return `<g class="rp-go" data-go="rp-d-${i}"><circle cx="${x}" cy="${Y(y)}" r="${R * 1.4}" fill="transparent"/><title>${clock(dd.t)} ${esc(dd.team)}'s ${esc(dd.who)} dies</title>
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
      ${r.deaths.map((d, i) => !mine(d.team) ? "" : `<line class="rp-go" data-go="rp-d-${i}" x1="${X(d.t)}" x2="${X(d.t)}" y1="${Y(0) - 7}" y2="${Y(0)}" stroke="${C[d.team]}" stroke-width="2"><title>${clock(d.t)} ${esc(d.team)}'s ${esc(d.who)} dies</title></line>`).join("")}
      ${key.filter((m) => m.a_before != null).map((m) => `<g class="rp-go" data-go="${esc(elId(m))}"><circle cx="${X(m.t)}" cy="${Y(m.a_before)}" r="10" fill="#fff" stroke="${MOMENT}" stroke-width="2"/>
        <text x="${X(m.t)}" y="${Y(m.a_before) + 4}" text-anchor="middle" class="rp-ax" style="fill:${MOMENT};font-weight:600">${key.indexOf(m) + 1}</text></g>`).join("")}</svg>`;
  };

  // round 2's execution entries (export.py round2, from execution.flag_saves; R-910, R-922, R-941, R-942): one entry for each flag run and each team,
  // the fields laid out in plain words until the Sentences lane writes the entries' words (cases.py). A fault red, good play green, what applied grey;
  // a count (R-942: a spell at the runner that was not interrupted, not a fault) goes to Figures.
  const by1 = (b) => (b || []).join(" or ");
  const sec = (v) => `${(+v).toFixed(1).replace(/\.0$/, "")} s`;
  const cost = (x) => (x.cost_s ? ` Cost: ${sec(x.cost_s)} of flag time.` : "");
  const chances = (x) => (x.chances || []).length ? ` Ready to stop it: ${x.chances.map((c) => `${c.by} (${c.skills.join(", ")}${c.at != null ? `, from ${c.at < 0 ? "before" : `+${sec(c.at)}`}` : ""})`).join("; ")}.` : "";
  const exLine = (x, runner) => {
    const who = x.who === runner ? "the runner" : `${x.who}`;
    const of = `${foe(x.team)} ${x.of}`;                // `of` is a player of the other team than the runner's, named by his role
    switch (x.kind) {
      case "not interrupted": return `${of}'s ${x.skill} (${x.what === "spell" ? "a spell" : `a ${x.what}`}) at ${who} was not interrupted; ready: ${by1(x.by)}${x.self ? " (his own among them)" : ""}.${cost(x)}`;
      case "slowed": {
        const off = x.removed ? `taken off by ${x.removed.by}'s ${x.removed.skill} after ${sec(x.removed.at)}` : x.ran_out ? "ran out, not taken off" : "not taken off";
        const late = x.slower_pct != null ? ` The wait from the first chance was ${sec(x.wait_s)}, ${x.slower_pct > 0 ? `${x.slower_pct}% slower` : `${-x.slower_pct}% quicker`} than usual${x.late ? ": late (R-941)" : ""}.` : "";
        return `${who.charAt(0).toUpperCase() + who.slice(1)} was ${x.what} by ${by1(x.by)}'s ${x.skill}${x.archer ? " (an archer)" : ""}, ${sec(x.s)}: ${off}.${late}${chances(x)}${cost(x)}`;
      }
      case "knocked down": return `${who.charAt(0).toUpperCase() + who.slice(1)} was knocked down by ${by1(x.by)}'s ${x.skill}${x.instant ? " (no cast to answer)" : ""}.${chances(x)}${(x.out_of_reach || []).length ? ` Out of reach: ${x.out_of_reach.join(", ")}.` : ""}${cost(x)}`;
      case "interrupted": return `${by1(x.by)} interrupted ${of}'s ${x.skill}${x.what ? ` (${x.what === "pusher" ? "on the pusher" : `a ${x.what}`})` : ""}${x.self ? ", the runner himself" : ""}.`;
      case "prevented": return `${by1(x.by)} stopped ${of}'s ${x.skill}.`;
      case "prot ahead": return `Prots ahead of the damage on ${who}: ${(x.skills || []).join(", ")} (${by1(x.by)}), ${x.dmg} damage taken.`;
      case "removed": return `${x.what} taken off ${who} by ${by1(x.by)} in ${sec(x.s)}.`;
      case "snare landed": return `${by1(x.by)}'s ${x.skill} landed on ${who}.${cost(x)}`;
      case "knockdown landed": return `${by1(x.by)}'s ${x.skill} knocked ${who} down.${cost(x)}`;
      case "interrupt landed": return `${by1(x.by)} interrupted ${who}'s ${x.skill}.`;
      default: throw new Error(`a round 2 row of kind "${x.kind}" the page does not know`);      // fail loudly (R-460)
    }
  };
  const SIDECLS = { fault: "rp-miss", good: "rp-ok", "their good": "rp-ok", context: "rp-info" };
  const exHead = (e) => e.kind === "flag run" ? `${e.team}'s flag run (${e.runner})` : `On ${e.runner_team}'s flag run (${e.runner})`;
  const exEntry = (e) => {
    const rows = e.rows.filter((x) => x.side !== "count");
    const nf = rows.filter((x) => x.side === "fault").length, ng = rows.filter((x) => x.side === "good" || x.side === "their good").length;
    const lines = rows.map((x) => [x, exLine(x, e.runner)]);
    const text = `${exHead(e)}: ${lines.map(([x, l]) => `${clock(x.t)} ${l}`).join(" ")}`;
    return `<li id="tr-${esc(e.id)}"><details><summary><b>${clock(e.t)}–${clock(e.t1)}</b> ${esc(exHead(e))}
        ${nf ? `<span class="rp-fault">${nf} fault${nf > 1 ? "s" : ""}</span>` : ""} ${ng ? `<span class="rp-okb">${ng} good</span>` : ""}${!nf && !ng ? `<span class="muted">nothing to say</span>` : ""}
        <span data-badge="${esc(e.id)}">${mk.badge(e.id)}</span></summary>
      <div class="rp-break">${lines.map(([x, l]) => `<p class="${SIDECLS[x.side]}"><b>${clock(x.t)}</b> ${esc(l)}${x.died ? ` <span class="muted">(${esc(x.who)} died on this run)</span>` : ""}</p>`).join("")}
        ${mk.row(e.id, "execution", text)}</div></details></li>`;
  };
  // an entry's figures: what was counted (no verdict), for the team whose entry it is
  const exFigs = (e) => {
    const f = [], R_ = e.rows;
    const n = (k, side) => R_.filter((x) => x.kind === k && (!side || x.side === side));
    const cnt = R_.filter((x) => x.side === "count");
    if (e.kind === "flag run") {
      const sl = R_.filter((x) => x.kind === "slowed"), kd = n("knocked down");
      if (sl.length) f.push(`Slowed ${sl.length} time${sl.length > 1 ? "s" : ""}, ${sec(sl.reduce((a, x) => a + (x.s || 0), 0))} in all; ${sl.filter((x) => x.removed).length || "none"} taken off${sl.some((x) => x.late) ? `, ${sl.filter((x) => x.late).length} of them late (R-941)` : ""}`);
      if (kd.length) f.push(`Knocked down ${kd.length} time${kd.length > 1 ? "s" : ""}`);
      if (cnt.length) f.push(`Spells at the runner not interrupted (counted, not faults; R-942): ${cnt.length} (${[...new Set(cnt.map((x) => x.skill))].join(", ")})`);
      const lost = R_.filter((x) => x.side !== "their good").reduce((a, x) => a + (x.side === "fault" ? x.cost_s || 0 : 0), 0);
      if (lost) f.push(`Flag time lost to the faults: ${sec(lost)}`);
    } else {
      const sn = n("snare landed"), kn = n("knockdown landed"), it = n("interrupt landed");
      const parts = [sn.length && `${sn.length} snare${sn.length > 1 ? "s" : ""}`, kn.length && `${kn.length} knockdown${kn.length > 1 ? "s" : ""}`, it.length && `${it.length} interrupt${it.length > 1 ? "s" : ""}`].filter(Boolean);
      if (parts.length) f.push(`Landed on the runner: ${parts.join(", ")}; ${sec(R_.reduce((a, x) => a + (x.cost_s || 0), 0))} of his flag time`);
    }
    return f.length ? `<li><b>${clock(e.t)}–${clock(e.t1)}</b> ${esc(exHead(e))}: ${f.map(esc).join(". ")}.</li>` : "";
  };
  const otherLine = (m) => `<p><b>${clock(m.t)}</b> <span class="muted">${esc(KIND[m.kind] || m.kind)}:</span> ${esc(m.reads)}</p>${dmk(oid(m), m.reads)}`;
  const restFlag = (m) => `<p><b>${clock(m.t)}</b> <span class="muted">Flag:</span> ${esc(m.event)} <span class="muted">${esc(m.team)} ${m.chance[0]}% to ${m.chance[1]}%</span></p>${dmk(fid(m), m.event)}`;
  const restAcct = (a) => `<p><b>${clock(a.t)}</b> <span class="muted">${esc(KIND[a.kind] || a.kind)}:</span> ${esc(L(a, "head"))} <span class="muted">${a.swing == null ? "" : `${esc(a.team)} ${Math.round(a.chance.before)}% to ${Math.round(a.chance.before + a.swing)}%`}</span></p>${dmk(aid(a), a.lines[0][1])}`;
  const owner = (x) => (x.event ? x.team : x.kind === "opening" ? "both" : x.team);
  const pointsTo = (x) => !x.event && x.kind !== "opening" ? foe(x.team) : null;      // the column that gets a pointer line to an account
  const byTime = (xs) => xs.sort((x, y) => x[0] - y[0]).map((x) => x[1]).join("");
  const part = (name, html) => (html ? `<h5>${name}</h5>${html}` : "");
  const head = (t) => `<h4 style="color:${C[t]}">${named(t === A.tag ? A : B)}</h4>`;

  // key moments: the key cards of each team in its own column (both teams side by side), then its deaths outside them and its other moments
  const keyView = (key, keyNo) => {
    const opening = key.find((x) => owner(x) === "both");
    const col = (t) => {
      const cards = key.filter((x) => owner(x) === t).map((x) => [x.t, x.event ? card(x, keyNo.get(x)) : acctCard(x, keyNo.get(x))]);
      const ptrs = key.filter((x) => pointsTo(x) === t).map((x) => [x.t, pointer(x)]);
      const inKey = new Set(key.flatMap((m) => m.deaths));
      const lone = r.deaths.map((_, i) => i).filter((i) => !inKey.has(i) && r.deaths[i].with == null && r.deaths[i].team === t);
      const rest = [...r.moments.filter((m) => m.team === t && !keyNo.has(m)).map((m) => [m.t, restFlag(m)]),
        ...accts.filter((a) => owner(a) === t && !keyNo.has(a)).map((a) => [a.t, restAcct(a)]),
        ...r.other_moments.filter((m) => ownerLine(m) === t).map((m) => [m.t, otherLine(m)])];
      return `<div class="tr-col" style="border-top-color:${C[t]}">${head(t)}
        ${team && opening ? acctCard(opening, keyNo.get(opening)) : ""}
        ${cards.length + ptrs.length ? byTime([...cards, ...ptrs]) : `<p class="muted small">No decision of ${esc(t)}'s moved the win chance by ${cut} WP or more.</p>`}
        ${lone.length ? `<details class="rp-lone-d"${loneOpen ? " open" : ""}><summary><h3 class="rp-h">Deaths outside the key moments <span class="muted">(${lone.length})</span></h3></summary><ul class="rp-deaths">${lone.map((i) => death(r.deaths[i], i)).join("")}</ul></details>` : ""}
        ${rest.length ? `<details class="rp-rest"><summary>Other moments (${rest.length})</summary>${byTime(rest)}</details>` : ""}</div>`;
    };
    return `${opening && !team ? acctCard(opening, keyNo.get(opening)) : ""}
      <div class="tr-cols${team ? " tr-one" : ""}">${(team ? [team] : [A.tag, B.tag]).map(col).join("")}</div>`;
  };

  // the two-minute cycles: each cycle's tally, then each team's decisions, execution and figures, in time order, in the report's own form
  const cycleView = (keyNo) => { tv = true; uUsed = new Set(); try { return cycleHtml(keyNo); } finally { tv = false; } };
  const cycleHtml = (keyNo) => {
    const cyc = tr?.cycles || Array.from({ length: Math.ceil(r.dur / CYCLE) }, (_, i) => ({ from: i * CYCLE, to: Math.min((i + 1) * CYCLE, r.dur), res: (i + 1) * CYCLE < r.dur ? (i + 1) * CYCLE : null, tally: null }));
    const last = cyc[cyc.length - 1];
    const inC = (c, t) => t >= c.from && (t < c.to || c === last);
    const tags = team ? [team] : [A.tag, B.tag];
    const val = (c, u, t) => { const v = c.tally?.[t]?.[u[0]]; return v == null ? `<span class="muted" title="not in this match's record">–</span>` : u[3](v); };
    const lead = (c, u) => { const a = c.tally?.[A.tag]?.[u[0]], b = c.tally?.[B.tag]?.[u[0]]; return a == null || b == null || a === b ? "" : a > b ? A.tag : B.tag; };
    const glance = cyc[0].tally ? `<div class="tr-wrap"><table class="tr-glance"><thead><tr><th></th>${cyc.map((c, i) => `<th><a href="#" data-cy="${i}">${clock(c.from)}</a></th>`).join("")}</tr></thead>
      <tbody>${UNITS.map((u) => `<tr><th title="${esc(u[2])}">${esc(u[1])}</th>${cyc.map((c) => {
        if (u[0] === "flag_s" && !team) { const a = c.tally[A.tag].flag_s, b = c.tally[B.tag].flag_s, w = c.to - c.from;
          return `<td><div class="tr-bar" title="${esc(A.tag)} ${a} s, ${esc(B.tag)} ${b} s"><i style="width:${(100 * a) / w}%;background:${C[A.tag]}"></i><i style="width:${(100 * b) / w}%;background:${C[B.tag]}"></i></div></td>`; }
        return `<td>${tags.map((t) => `<span style="color:${C[t]}">${val(c, u, t)}</span>`).join(` <span class="muted">·</span> `)}</td>`;
      }).join("")}</tr>`).join("")}</tbody></table></div>`
      : `<p class="muted small">The two-minute tallies are not in this match's report yet (the exporter writes them from round 2 on); the moments below are grouped by cycle.</p>`;
    const cardOf = (x) => (x.event ? card(x, keyNo.get(x), keyNo.has(x), false) : acctCard(x, keyNo.get(x), keyNo.has(x), false));
    const column = (c, t) => {
      const dec = [...r.moments.filter((m) => m.team === t && inC(c, m.t)).map((m) => [m.t, cardOf(m)]),
        ...accts.filter((a) => (owner(a) === t || (team && owner(a) === "both")) && inC(c, a.t)).map((a) => [a.t, cardOf(a)]),
        ...accts.filter((a) => pointsTo(a) === t && inC(c, a.t)).map((a) => [a.t, pointer(a)]),
        ...r.other_moments.filter((m) => ownerLine(m) === t && inC(c, m.t)).map((m) => [m.t, otherLine(m)])];
      // the decisions with a sentence and no card of their own (R-990): after the cards above have taken theirs
      dec.push(...U.filter((u) => u.team === t && inC(c, u.t) && !uUsed.has(u)).map((u) => { uUsed.add(u); return [u.t, uEntry(u)]; }));
      const ent = (tr?.execution || []).filter((e) => e.team === t && inC(c, e.t));
      const exe = [...r.deaths.map((d, i) => [d, i]).filter(([d]) => d.team === t && d.with == null && inC(c, d.t)).map(([d, i]) => [d.t, death(d, i)]),
        ...ent.filter((e) => e.rows.some((x) => x.side !== "count")).map((e) => [e.t, exEntry(e)])];
      const figs = ent.map((e) => [e.t, exFigs(e)]).filter((x) => x[1]);
      return `<div class="tr-col" style="border-top-color:${C[t]}">${head(t)}
        ${part("Decisions", byTime(dec))}${part("Execution", exe.length ? `<ul class="rp-deaths">${byTime(exe)}</ul>` : "")}${part("Figures", figs.length ? `<ul class="rp-deaths">${byTime(figs)}</ul>` : "")}
        ${dec.length + exe.length + figs.length ? "" : `<p class="muted small">Nothing called or read for ${esc(t)} in these two minutes.</p>`}</div>`;
    };
    const note = `<p class="muted small tr-note rp-work-only">The team report, round 2. ${linesOn
      ? `Each decision carries its sentence (the call, its result at the time it is read, and what teams in like spots usually got with it and with the other call), with a marking box: mark whether it is a decision and whether the sentence reads it correctly. ${tr?.usual ? "" : "This report holds no sentences yet (the exporter writes them from an engine with cases.usual_lines). "}`
      : "The decisions are in round 1's form and are not for marking this round: round 3 rewrites them (the result at the call's measured time, against the usual result of the same call). "}Mark the Execution entries and what is missing.
      ${tr?.execution == null ? " Round 2's execution entries are not in this report (made before round 2's reading)." : tr.from ? ` Round 2's entries here come from the Reading lane's branch (${esc(tr.from)}), not from a full run; the words are laid out from the engine's fields until the Sentences lane writes them.` : ""}</p>`;
    return `${note}${glance}${cyc.map((c, i) => {
      const opening = team ? null : accts.find((a) => owner(a) === "both" && inC(c, a.t));
      return `<section class="tr-cycle" id="tr-cy-${i}">
      <header><h3>${clock(c.from)}–${clock(c.to)}</h3><span class="muted">${c.res ? `base res at ${clock(c.res)}` : "to the end"}</span></header>
      <div class="tr-body">${c.tally ? `<table class="tr-tally"><tr><th></th>${tags.map((t) => `<th style="color:${C[t]}">${esc(t)}</th>`).join("")}</tr>
        ${UNITS.map((u) => `<tr><td title="${esc(u[2])}">${esc(u[1])}</td>${tags.map((t) => `<td${!team && lead(c, u) === t ? ' class="tr-lead"' : ""}>${val(c, u, t)}</td>`).join("")}</tr>`).join("")}</table>` : "<div></div>"}
        <div>${opening ? cardOf(opening) : ""}<div class="tr-cols${team ? " tr-one" : ""}">${tags.map((t) => column(c, t)).join("")}</div></div></div></section>`;
    }).join("")}`;
  };

  const draw = () => {
    const isKey = (x) => (x.kind === "opening" && x.lines) || (x.swing != null && Math.abs(x.swing) >= cut);   // the opening always, one a match
    const key = [...r.moments, ...accts].filter((x) => isKey(x) && (owner(x) === "both" || mine(owner(x)))).sort((a, b) => a.t - b.t || (a.event ? 1 : 0) - (b.event ? 1 : 0));
    const keyNo = new Map(key.map((m, i) => [m, i + 1]));
    view.querySelector("#rp-chart").innerHTML = chart(key);
    view.querySelector("#rp-map").innerHTML = hall(key);
    view.querySelector("#rp-cutv").textContent = `${cut} WP`;
    view.querySelector("#rp-cutv2").textContent = `${cut} WP`;
    view.querySelectorAll("[data-team]").forEach((b) => b.classList.toggle("primary", b.dataset.team === team));
    view.querySelectorAll("[data-mode]").forEach((b) => b.classList.toggle("primary", b.dataset.mode === mode));
    view.querySelector("#rp-key").innerHTML = mode === "key" ? keyView(key, keyNo) : cycleView(keyNo);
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
    <div class="rp-toggles rp-noprint">
      <div class="rp-seg" role="group" aria-label="Team">${[A.tag, B.tag].map((t) => `<button class="btn small" data-team="${esc(t)}">${esc(t)}</button>`).join("")}<button class="btn small" data-team="">Both</button></div>
      <div class="rp-seg" role="group" aria-label="View"><button class="btn small" data-mode="cycles">2-minute cycles</button><button class="btn small" data-mode="key">Key moments</button></div></div>
    <div id="rp-mk-head"></div>
    <div class="rp-top">
    <div class="rp-metrics">
      <div><span class="muted">Initial Win Chance:</span><b>${r.start_chance != null ? `${esc(A.tag)} ${Math.round(r.start_chance)}% · ${esc(B.tag)} ${Math.round(chanceOf(B.tag, r.start_chance))}%` : "not read"}</b></div>
      <div><span class="muted">Deaths:</span><b>${esc(A.tag)} ${A.deaths} · ${esc(B.tag)} ${B.deaths}</b></div></div>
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
    ${testedFoot()}
    <div id="rp-mk-foot"></div>
    <p class="muted small rp-work-only">The engine's reading at ${esc(r.engine)} (written ${esc(r.written)}${r.prices === "model" ? "; priced by the win model" : ""}).</p>`;
  view.querySelector("#rp-cutr").addEventListener("input", (e) => { cut = +e.target.value; draw(); });
  const body = document.body;
  const leave = () => { body.classList.remove("rp-clean"); window.removeEventListener("hashchange", leave); };
  view.querySelector("#rp-clean").onclick = () => { body.classList.add("rp-clean"); window.addEventListener("hashchange", leave); scrollTo({ top: 0 }); };
  view.querySelector("#rp-back").onclick = leave;
  view.querySelector("#rp-key").addEventListener("toggle", (e) => { if (e.target.classList?.contains("rp-lone-d")) loneOpen = e.target.open; }, true);
  view.querySelectorAll("[data-team]").forEach((b) => b.addEventListener("click", () => { team = b.dataset.team; draw(); }));
  view.querySelectorAll("[data-mode]").forEach((b) => b.addEventListener("click", () => { mode = b.dataset.mode; draw(); }));
  view.querySelector("#rp-key").addEventListener("click", (e) => {
    const a = e.target.closest("[data-cy]"), g = e.target.closest("[data-go-to]");
    if (a) { e.preventDefault(); document.getElementById(`tr-cy-${a.dataset.cy}`)?.scrollIntoView({ behavior: "smooth", block: "start" }); }
    if (g) { e.preventDefault(); const el = document.getElementById(g.dataset.goTo); if (el) { openTo(el); el.scrollIntoView({ behavior: "smooth", block: "center" }); } }
  });
  // open a moment or death and every fold it sits in (a death of a key moment is folded in its window, point 8)
  function openTo(el) { el.querySelector("details")?.setAttribute("open", ""); for (let p = el.parentElement?.closest("details"); p; p = p.parentElement?.closest("details")) p.open = true; }
  view.querySelector("#rp-print").onclick = () => window.print();
  // frozen: in the clean view nothing opens or closes, and the chart and map do not jump to a moment
  view.addEventListener("click", (e) => {
    if (body.classList.contains("rp-clean") && e.target.closest("summary, .rp-go")) { e.preventDefault(); e.stopPropagation(); }
  }, true);
  view.addEventListener("click", (e) => {
    const g = e.target.closest(".rp-go"); if (!g) return;
    const el = document.getElementById(g.dataset.go); if (!el) return;
    openTo(el);
    el.scrollIntoView({ behavior: "smooth", block: "center" });
    el.classList.remove("rp-flash"); void el.offsetWidth; el.classList.add("rp-flash");
  });
  mk.wire(view);
  draw();
}
