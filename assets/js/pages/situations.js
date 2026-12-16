// Blind situations (R-1038 to R-1040, R-1045): real moments told as they stood, for Denning to judge on the site. Each set is
// a file data/situations/set-<n>.json (found by trying set-1, set-2, ... until one is missing, so a new set needs no code
// change); his marks are saved to data/situations/marks.json as the report's marks are (report-marks.js): kept in this
// browser until Save, then merged into the freshest copy on GitHub. The sealed answers are never on this page.
// Two shapes of situation: set 1's one `question` with `options`; from set 2, `questions` (a list, each {q, options}) and
// the set's `ticks` (what his choice is expected to gain and to give up, R-1045), with "what if they do the other thing".
// Set 3 (our own split) has two or three questions a situation and two more lines ("Split", "Their answer"), all as
// plain lines. A set marked `placeholder: true` is a form waiting for its content: the page says so and saves nothing.
// A situation with `settled` ({note, said, date}) is answered by his own account instead (set 3's situation 6, R-1095):
// it is shown with that account and no form, and is not counted among the situations to mark.
import { esc, readJson, writeJson, canSave, toast } from "../core.js";

// A card line as HTML: escaped as before, with any https:// address made a link that opens in a new tab
// (a trailing full stop, comma, semicolon or closing bracket stays text).
const lineHtml = (l) => String(l).split(/(https:\/\/[^\s<>"]+)/).map((part, i) => {
  if (i % 2 === 0) return esc(part);
  const m = part.match(/^(.*?)([.,;)]*)$/);
  return `<a href="${esc(m[1])}" target="_blank" rel="noopener">${esc(m[1])}</a>${esc(m[2])}`;
}).join("");

const DIR = "data/situations";
const FILE = `${DIR}/marks.json`;
const DRAFT = "gvginfo.situations.draft";
const ABOUT = "Denning's marks on the blind situations (R-1038 to R-1040, R-1045), by set and situation number. Set 1 (one question): `choice` (the option's letter) and `choice_text` (its words as he saw them), `question`. From set 2 (two or three questions): `answers`, one per question in order, each {question, choice, choice_text, text (the free line: who, or the order of acts)}; `gains` and `gives_up` ({ticked: [the results as he saw them], other: the free text of \"something else\"}); `other_choice` (what happens if they do the other thing). Both: `why` (his reason), `depends` (what it depends on), `leaves_out` (what the situation leaves out that he would need) and `saved` (when). Only what he marked. Saved by the Situations page.";
const TEXTS = ["why", "depends", "leaves_out", "other_choice", "gains_other", "gives_up_other"];

let sets = null;          // [{id, title, about, how, situations, ticks?}], read once a page load
let file = null;          // the saved marks file
let draft = {};           // {setId: {n: {field: value}}}: set 1 {choice, why, depends, leaves_out}; set 2 flat (see `flat`)
try { draft = JSON.parse(localStorage.getItem(DRAFT) || "{}"); } catch { draft = {}; }
const keep = () => { try { localStorage.setItem(DRAFT, JSON.stringify(draft)); } catch { /* kept on the page until saved */ } };

async function loadSets() {
  if (sets) return;
  const found = [];
  for (let i = 1; i < 100; i++) {
    const s = await readJson(`${DIR}/set-${i}.json`, null);
    if (!s) break;
    found.push({ id: `set-${i}`, ...s });
  }
  sets = found;
}

export async function renderSituations(view, [setId] = []) {
  view.innerHTML = `<p class="muted">Loading the situations…</p>`;
  await loadSets();
  if (!file) file = (await readJson(FILE, null)) || { about: ABOUT, sets: {} };
  if (!sets.length) { view.innerHTML = `<div class="empty-state">No situations yet. A set goes in ${DIR}/set-1.json.</div>`; return; }
  const set = sets.find((s) => s.id === setId) || sets[sets.length - 1];
  draw(view, set);
}

// A two-question situation's saved mark, as the page's flat fields: q0, q0_text, q1, q1_text, gains (list), gains_other,
// gives_up (list), gives_up_other, other_choice, why, depends, leaves_out.
function flat(sv) {
  if (!sv || !sv.answers) return { ...(sv || {}) };
  const f = {};
  sv.answers.forEach((a, i) => { if (a?.choice) f[`q${i}`] = a.choice; if (a?.text) f[`q${i}_text`] = a.text; });
  for (const k of ["gains", "gives_up"]) { if (sv[k]?.ticked?.length) f[k] = [...sv[k].ticked]; if (sv[k]?.other) f[`${k}_other`] = sv[k].other; }
  for (const k of ["other_choice", "why", "depends", "leaves_out"]) if (sv[k]) f[k] = sv[k];
  return f;
}
const same = (a, b) => JSON.stringify(a ?? "") === JSON.stringify(b ?? "");

function draw(view, set) {
  const sid = set.id;
  const two = (s) => Array.isArray(s.questions);
  const saved = (n) => file?.sets?.[sid]?.[n] || {};
  const savedFlat = (s) => (two(s) ? flat(saved(s.n)) : saved(s.n));
  const markOf = (s) => ({ ...savedFlat(s), ...(draft[sid]?.[s.n] || {}) });
  const unsaved = () => Object.keys(draft[sid] || {}).length;
  const done = (s) => { if (s.settled) return true; const m = markOf(s); return two(s) ? s.questions.every((_, i) => m[`q${i}`]) : !!m.choice; };
  const toMark = set.situations.filter((s) => !s.settled);
  const answered = () => toMark.filter(done).length;
  const opt = (s, k) => s.options.find((o) => o.key === k);
  const qopt = (s, i, k) => s.questions[i].options.find((o) => o.key === k);
  const ticks = set.ticks || [];

  const radios = (name, opts, chosen, label) => `<div class="sit-opts" role="radiogroup" aria-label="${esc(label)}">
      ${opts.map((o) => `<label class="sit-opt${chosen === o.key ? " on" : ""}"><input type="radio" name="${name}" value="${o.key}"${chosen === o.key ? " checked" : ""}><span class="sit-k">(${o.key})</span> <span>${esc(o.text)}${o.depends ? "…" : ""}</span></label>`).join("")}
    </div>`;

  const tickBlock = (s, m, k, title) => `<fieldset class="sit-ticks"><legend>${esc(title)}</legend>
      ${ticks.map((t, j) => { const on = (m[k] || []).includes(t.text); return `<label class="sit-tick${on ? " on" : ""}"><input type="checkbox" data-tick="${k}" value="${esc(t.text)}"${on ? " checked" : ""}> <span>${esc(t.text)}${t.free ? "" : ""}</span></label>`; }).join("")}
      ${ticks.some((t) => t.free && (m[k] || []).includes(t.text)) ? `<input class="sit-free" type="text" data-k="${k}_other" placeholder="what else" value="${esc(m[`${k}_other`] || "")}">` : ""}
    </fieldset>`;

  const body2 = (s, m) => {
    const dep = s.questions.some((q, i) => q.options.find((o) => o.key === m[`q${i}`])?.depends);
    const qs = s.questions.map((q, i) => {
      const o = qopt(s, i, m[`q${i}`]);
      return `<p class="sit-q"><b>${String.fromCharCode(65 + i)}. ${esc(q.q)}</b></p>
        ${radios(`c-${s.n}-${i}`, q.options, m[`q${i}`], `Question ${String.fromCharCode(65 + i)} of situation ${s.n}`)}
        ${o?.free ? `<label class="sit-f sit-f-on">${esc(o.text.replace(/[:\s]+$/, ""))}<input class="sit-free" type="text" data-k="q${i}_text" placeholder="${esc(o.free)}" value="${esc(m[`q${i}_text`] || "")}"></label>` : ""}`;
    }).join("");
    return `${qs}
      ${ticks.length ? `${tickBlock(s, m, "gains", "What do you expect your choice to gain? Tick any.")}
      ${tickBlock(s, m, "gives_up", "What does it give up? Tick any.")}
      <label class="sit-f">What happens if they do the other thing?<input class="sit-free" type="text" data-k="other_choice" placeholder="one line" value="${esc(m.other_choice || "")}"></label>` : ""}
      <label class="sit-f${dep ? " sit-f-on" : ""}">Depends on${dep ? "" : " (if it does)"}<textarea data-k="depends" rows="2" placeholder="what it depends on">${esc(m.depends || "")}</textarea></label>`;
  };

  const body1 = (s, m) => {
    const dep = opt(s, m.choice)?.depends;
    return `<p class="sit-q"><b>${esc(s.question)}</b></p>
      ${radios(`c-${s.n}`, s.options, m.choice, `Your choice for situation ${s.n}`)}
      <label class="sit-f${dep ? " sit-f-on" : ""}">Depends on${dep ? "" : " (if it does)"}<textarea data-k="depends" rows="2" placeholder="what it depends on">${esc(m.depends || "")}</textarea></label>`;
  };

  const nav = (s) => `<div class="sit-nav">${s.n > 1 ? `<a class="btn small ghost" href="#sit-${s.n - 1}" data-go="${s.n - 1}">← Situation ${s.n - 1}</a>` : "<span></span>"}${s.n < set.situations.length ? `<a class="btn small" href="#sit-${s.n + 1}" data-go="${s.n + 1}">Situation ${s.n + 1} →</a>` : ""}</div>`;

  const settledCard = (s) => `<section class="sit" id="sit-${s.n}" data-n="${s.n}">
      <h3 class="sit-h">Situation ${s.n} <span class="sit-done">answered in his own words</span></h3>
      <ol class="sit-lines">${s.lines.map((l) => `<li>${lineHtml(l)}</li>`).join("")}</ol>
      <p class="callout">${esc(s.settled.note)}</p>
      <blockquote class="sit-said">${esc(s.settled.said)}</blockquote>
      <p class="muted small">${esc(s.settled.date || "")}. The replay: <a href="${esc(s.replay.url)}" target="_blank" rel="noopener">open it at ${esc(s.replay.at)}</a> (gvg.report, in a new tab).</p>
      ${nav(s)}
    </section>`;

  const card = (s) => {
    if (s.settled) return settledCard(s);
    const m = markOf(s);
    const tag = two(s) ? s.questions.map((_, i) => m[`q${i}`] ? `(${m[`q${i}`]})` : "–").join(" ") : `(${m.choice})`;
    return `<section class="sit" id="sit-${s.n}" data-n="${s.n}">
      <h3 class="sit-h">Situation ${s.n}${done(s) ? ` <span class="sit-done">answered: ${esc(tag)}</span>` : ""}${draft[sid]?.[s.n] ? ` <span class="sit-unsaved">not saved yet</span>` : ""}</h3>
      <ol class="sit-lines">${s.lines.map((l) => `<li>${lineHtml(l)}</li>`).join("")}</ol>
      ${two(s) ? body2(s, m) : body1(s, m)}
      <label class="sit-f">Why? Your reason${two(s) ? (s.questions.length > 2 ? " (for all three)" : " (for both)") : ""}<textarea data-k="why" rows="3" placeholder="your reason: the part that matters most">${esc(m.why || "")}</textarea></label>
      <label class="sit-f">This situation leaves out…<textarea data-k="leaves_out" rows="2" placeholder="anything you would need to know that is not here">${esc(m.leaves_out || "")}</textarea></label>
      ${set.placeholder ? "" : `<div class="sit-replay"><button class="btn" data-show>Show what happened</button>
        <span class="sit-link" hidden>The replay shows what the team did: <a href="${esc(s.replay.url)}" target="_blank" rel="noopener">open it at ${esc(s.replay.at)}</a> (gvg.report, in a new tab).</span></div>`}
      ${nav(s)}
    </section>`;
  };

  const bar = () => {
    const u = unsaved();
    if (set.placeholder) return `<span><b>Form only: the situations are not in yet, and nothing here is saved.</b></span>`;
    return `<span><b>${answered()} of ${toMark.length} answered</b>${toMark.length < set.situations.length ? ` (${set.situations.length - toMark.length} answered in his own words, not to mark)` : ""}${u ? `, <b class="sit-unsaved">${u} not saved yet</b>` : ""}</span>
      <button class="btn primary" data-save${u ? "" : " disabled"}>Save</button>
      ${canSave() ? "" : `<span class="sit-warn">Add your GitHub key in Settings to save.</span>`}`;
  };

  view.innerHTML = `
    ${sets.length > 1 ? `<div class="tabs">${sets.map((s) => `<a class="btn small ${s.id === sid ? "primary" : "ghost"}" href="#/situations/${esc(s.id)}">${esc(s.title || s.id)}</a>`).join(" ")}</div>` : ""}
    <h2>${esc(set.title || "Situations")}</h2>
    ${set.placeholder ? `<p class="callout"><b>Not ready to answer.</b> This set's page form is built; its ten situations are placeholders until they are drawn and read. Nothing marked here is saved.</p>` : ""}
    ${set.about ? `<p>${esc(set.about)}</p>` : ""}
    ${set.how ? `<p class="callout">${esc(set.how)}</p>` : ""}
    <nav class="sit-jump" aria-label="Situations">${set.situations.map((s) => `<a href="#sit-${s.n}" data-go="${s.n}" class="${done(s) ? "on" : ""}">${s.n}</a>`).join("")}</nav>
    <div class="sit-list">${set.situations.map(card).join("")}</div>
    <div class="sit-bar">${bar()}</div>`;

  const refresh = () => {
    view.querySelector(".sit-bar").innerHTML = bar();
    view.querySelectorAll(".sit-jump a").forEach((a) => a.classList.toggle("on", done(set.situations.find((s) => s.n === +a.dataset.go))));
  };
  const put = (s, patch) => {
    const n = s.n, cur = { ...(draft[sid]?.[n] || {}), ...patch };
    const sv = savedFlat(s);
    if (Object.keys(cur).every((k) => same(cur[k] ?? (Array.isArray(sv[k]) ? [] : ""), sv[k] ?? (Array.isArray(cur[k]) ? [] : "")))) { if (draft[sid]) delete draft[sid][n]; }
    else (draft[sid] ||= {})[n] = cur;
    if (draft[sid] && !Object.keys(draft[sid]).length) delete draft[sid];
    keep();
  };
  const redrawCard = (n) => {
    const el = view.querySelector(`#sit-${n}`), s = set.situations.find((x) => x.n === n);
    const open = el.querySelector(".sit-link")?.hidden === false;
    el.outerHTML = card(s);
    if (open) { const nl = view.querySelector(`#sit-${n} .sit-link`); nl.hidden = false; nl.previousElementSibling.hidden = true; }
  };
  const sitOf = (el) => { const box = el.closest(".sit"); return box ? set.situations.find((x) => x.n === +box.dataset.n) : null; };

  view.onchange = (e) => {
    const s = sitOf(e.target); if (!s) return;
    if (e.target.type === "radio") {
      if (two(s)) { const i = +e.target.name.split("-")[2]; put(s, { [`q${i}`]: e.target.value }); }
      else put(s, { choice: e.target.value });
      redrawCard(s.n); refresh();
    } else if (e.target.type === "checkbox" && e.target.dataset.tick) {
      const k = e.target.dataset.tick, m = markOf(s);
      const L = new Set(m[k] || []); e.target.checked ? L.add(e.target.value) : L.delete(e.target.value);
      put(s, { [k]: ticks.map((t) => t.text).filter((t) => L.has(t)) });
      redrawCard(s.n); refresh();
    }
  };
  view.oninput = (e) => {
    const s = sitOf(e.target), k = e.target.dataset.k; if (!s || !k) return;
    put(s, { [k]: e.target.value });
    const box = view.querySelector(`#sit-${s.n}`), h = box.querySelector(".sit-h .sit-unsaved");
    if (draft[sid]?.[s.n] && !h) box.querySelector(".sit-h").insertAdjacentHTML("beforeend", ` <span class="sit-unsaved">not saved yet</span>`);
    if (!draft[sid]?.[s.n] && h) h.remove();
    refresh();
  };
  view.onclick = async (e) => {
    const go = e.target.closest("[data-go]");
    if (go) { e.preventDefault(); view.querySelector(`#sit-${go.dataset.go}`)?.scrollIntoView({ behavior: "smooth", block: "start" }); return; }
    if (e.target.matches("[data-show]")) { e.target.hidden = true; e.target.nextElementSibling.hidden = false; return; }
    if (!e.target.matches("[data-save]") || set.placeholder) return;
    if (!canSave()) { toast("Add your GitHub key in Settings to save."); return; }
    e.target.disabled = true;
    try {
      const now = (await readJson(FILE, null)) || { sets: {} };
      const into = { ...(now.sets?.[sid] || {}) };
      const when = new Date().toISOString();
      for (const [n, d] of Object.entries(draft[sid] || {})) {
        const s = set.situations.find((x) => x.n === +n); if (!s || s.settled) continue;
        if (two(s)) {
          const m = { ...flat(into[n]), ...d };
          for (const k of TEXTS.concat(s.questions.map((_, i) => `q${i}_text`))) { if (typeof m[k] === "string") m[k] = m[k].trim(); if (!m[k]) delete m[k]; }
          const answers = s.questions.map((q, i) => {
            const o = qopt(s, i, m[`q${i}`]);
            return o ? { question: q.q, choice: o.key, choice_text: o.text, ...(o.free && m[`q${i}_text`] ? { text: m[`q${i}_text`] } : {}) } : { question: q.q };
          });
          const tk = (k) => (m[k]?.length || m[`${k}_other`] ? { ticked: m[k] || [], ...(m[`${k}_other`] && (m[k] || []).some((t) => ticks.find((x) => x.text === t)?.free) ? { other: m[`${k}_other`] } : {}) } : null);
          const rec = { answers, ...(tk("gains") ? { gains: tk("gains") } : {}), ...(tk("gives_up") ? { gives_up: tk("gives_up") } : {}) };
          for (const k of ["other_choice", "why", "depends", "leaves_out"]) if (m[k]) rec[k] = m[k];
          if (!answers.some((a) => a.choice) && Object.keys(rec).length === 1) { delete into[n]; continue; }
          into[n] = { ...rec, saved: when };
        } else {
          const m = { ...(into[n] || {}), ...d };
          for (const k of ["why", "depends", "leaves_out"]) { if (typeof m[k] === "string") m[k] = m[k].trim(); if (!m[k]) delete m[k]; }
          if (!m.choice && !m.why && !m.depends && !m.leaves_out) { delete into[n]; continue; }
          into[n] = { ...m, ...(m.choice ? { choice_text: opt(s, m.choice)?.text } : {}), question: s.question, saved: when };
          if (!m.choice) delete into[n].choice_text;
        }
      }
      now.about = ABOUT;
      now.sets = { ...(now.sets || {}), [sid]: into };
      if (!Object.keys(into).length) delete now.sets[sid];
      await writeJson(FILE, now, `Situation marks: ${set.title || sid}`);
      file = now; delete draft[sid]; keep(); toast("Saved");
      const y = scrollY; draw(view, set); scrollTo(0, y);
    } catch (err) { toast(err.message); e.target.disabled = false; }
  };
}
