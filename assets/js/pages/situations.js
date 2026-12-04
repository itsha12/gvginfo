// Blind situations (R-1038 to R-1040): real moments told as they stood, for Denning to judge on the site. Each set is a
// file data/situations/set-<n>.json (found by trying set-1, set-2, ... until one is missing, so a new set needs no code
// change); his marks are saved to data/situations/marks.json as the report's marks are (report-marks.js): kept in this
// browser until Save, then merged into the freshest copy on GitHub. The sealed answers are never on this page.
import { esc, readJson, writeJson, canSave, toast } from "../core.js";

const DIR = "data/situations";
const FILE = `${DIR}/marks.json`;
const DRAFT = "gvginfo.situations.draft";
const ABOUT = "Denning's marks on the blind situations (R-1038 to R-1040), by set and situation number. For each: `choice` (the option's letter) and `choice_text` (its words as he saw them), `why` (his reason), `depends` (what it depends on), `leaves_out` (what the situation leaves out that he would need), `question` (the question as he saw it) and `saved` (when). Only what he marked. Saved by the Situations page.";
const FIELDS = ["choice", "why", "depends", "leaves_out"];

let sets = null;          // [{id, title, about, how, situations}], read once a page load
let file = null;          // the saved marks file
let draft = {};           // {setId: {n: {choice?, why?, depends?, leaves_out?}}}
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

function draw(view, set) {
  const sid = set.id;
  const saved = (n) => file?.sets?.[sid]?.[n] || {};
  const markOf = (n) => ({ ...saved(n), ...(draft[sid]?.[n] || {}) });
  const unsaved = () => Object.keys(draft[sid] || {}).length;
  const answered = () => set.situations.filter((s) => markOf(s.n).choice).length;
  const opt = (s, k) => s.options.find((o) => o.key === k);

  const card = (s) => {
    const m = markOf(s.n), dep = opt(s, m.choice)?.depends;
    return `<section class="sit" id="sit-${s.n}" data-n="${s.n}">
      <h3 class="sit-h">Situation ${s.n}${m.choice ? ` <span class="sit-done">answered: (${esc(m.choice)})</span>` : ""}${draft[sid]?.[s.n] ? ` <span class="sit-unsaved">not saved yet</span>` : ""}</h3>
      <ol class="sit-lines">${s.lines.map((l) => `<li>${esc(l)}</li>`).join("")}</ol>
      <p class="sit-q"><b>${esc(s.question)}</b></p>
      <div class="sit-opts" role="radiogroup" aria-label="Your choice for situation ${s.n}">
        ${s.options.map((o) => `<label class="sit-opt${m.choice === o.key ? " on" : ""}"><input type="radio" name="c-${s.n}" value="${o.key}"${m.choice === o.key ? " checked" : ""}><span class="sit-k">(${o.key})</span> <span>${esc(o.text)}${o.depends ? "…" : ""}</span></label>`).join("")}
      </div>
      <label class="sit-f${dep ? " sit-f-on" : ""}">Depends on${dep ? "" : " (if it does)"}<textarea data-k="depends" rows="2" placeholder="what it depends on">${esc(m.depends || "")}</textarea></label>
      <label class="sit-f">Why? Your reason<textarea data-k="why" rows="3" placeholder="your reason: the part that matters most">${esc(m.why || "")}</textarea></label>
      <label class="sit-f">This situation leaves out…<textarea data-k="leaves_out" rows="2" placeholder="anything you would need to know that is not here">${esc(m.leaves_out || "")}</textarea></label>
      <div class="sit-replay"><button class="btn" data-show>Show what happened</button>
        <span class="sit-link" hidden>The replay shows what the team did: <a href="${esc(s.replay.url)}" target="_blank" rel="noopener">open it at ${esc(s.replay.at)}</a> (gvg.report, in a new tab).</span></div>
      <div class="sit-nav">${s.n > 1 ? `<a class="btn small ghost" href="#sit-${s.n - 1}" data-go="${s.n - 1}">← Situation ${s.n - 1}</a>` : "<span></span>"}${s.n < set.situations.length ? `<a class="btn small" href="#sit-${s.n + 1}" data-go="${s.n + 1}">Situation ${s.n + 1} →</a>` : ""}</div>
    </section>`;
  };

  const bar = () => {
    const u = unsaved();
    return `<span><b>${answered()} of ${set.situations.length} answered</b>${u ? `, <b class="sit-unsaved">${u} not saved yet</b>` : ""}</span>
      <button class="btn primary" data-save${u ? "" : " disabled"}>Save</button>
      ${canSave() ? "" : `<span class="sit-warn">Add your GitHub key in Settings to save.</span>`}`;
  };

  view.innerHTML = `
    ${sets.length > 1 ? `<div class="tabs">${sets.map((s) => `<a class="btn small ${s.id === sid ? "primary" : "ghost"}" href="#/situations/${esc(s.id)}">${esc(s.title || s.id)}</a>`).join(" ")}</div>` : ""}
    <h2>${esc(set.title || "Situations")}</h2>
    ${set.about ? `<p>${esc(set.about)}</p>` : ""}
    ${set.how ? `<p class="callout">${esc(set.how)}</p>` : ""}
    <nav class="sit-jump" aria-label="Situations">${set.situations.map((s) => `<a href="#sit-${s.n}" data-go="${s.n}" class="${markOf(s.n).choice ? "on" : ""}">${s.n}</a>`).join("")}</nav>
    <div class="sit-list">${set.situations.map(card).join("")}</div>
    <div class="sit-bar">${bar()}</div>`;

  const refresh = () => {
    view.querySelector(".sit-bar").innerHTML = bar();
    view.querySelectorAll(".sit-jump a").forEach((a) => a.classList.toggle("on", !!markOf(+a.dataset.go).choice));
  };
  const put = (n, patch) => {
    const cur = { ...(draft[sid]?.[n] || {}), ...patch };
    const sv = saved(n);
    if (FIELDS.every((k) => (cur[k] ?? sv[k] ?? "") === (sv[k] ?? ""))) { if (draft[sid]) delete draft[sid][n]; }
    else (draft[sid] ||= {})[n] = cur;
    if (draft[sid] && !Object.keys(draft[sid]).length) delete draft[sid];
    keep();
  };
  const redrawCard = (n) => {
    const el = view.querySelector(`#sit-${n}`), s = set.situations.find((x) => x.n === n);
    const open = !el.querySelector(".sit-link").hidden;
    el.outerHTML = card(s);
    if (open) { const nl = view.querySelector(`#sit-${n} .sit-link`); nl.hidden = false; nl.previousElementSibling.hidden = true; }
  };

  view.onchange = (e) => {
    const box = e.target.closest(".sit"); if (!box) return;
    const n = +box.dataset.n;
    if (e.target.type === "radio") { put(n, { choice: e.target.value }); redrawCard(n); refresh(); }
  };
  view.oninput = (e) => {
    const box = e.target.closest(".sit"), k = e.target.dataset.k; if (!box || !k) return;
    const n = +box.dataset.n;
    put(n, { [k]: e.target.value });
    const h = box.querySelector(".sit-h .sit-unsaved");
    if (draft[sid]?.[n] && !h) box.querySelector(".sit-h").insertAdjacentHTML("beforeend", ` <span class="sit-unsaved">not saved yet</span>`);
    if (!draft[sid]?.[n] && h) h.remove();
    refresh();
  };
  view.onclick = async (e) => {
    const go = e.target.closest("[data-go]");
    if (go) { e.preventDefault(); view.querySelector(`#sit-${go.dataset.go}`)?.scrollIntoView({ behavior: "smooth", block: "start" }); return; }
    if (e.target.matches("[data-show]")) { e.target.hidden = true; e.target.nextElementSibling.hidden = false; return; }
    if (!e.target.matches("[data-save]")) return;
    if (!canSave()) { toast("Add your GitHub key in Settings to save."); return; }
    e.target.disabled = true;
    try {
      const now = (await readJson(FILE, null)) || { sets: {} };
      const into = { ...(now.sets?.[sid] || {}) };
      const when = new Date().toISOString();
      for (const [n, d] of Object.entries(draft[sid] || {})) {
        const s = set.situations.find((x) => x.n === +n); if (!s) continue;
        const m = { ...(into[n] || {}), ...d };
        for (const k of ["why", "depends", "leaves_out"]) { if (typeof m[k] === "string") m[k] = m[k].trim(); if (!m[k]) delete m[k]; }
        if (!m.choice && !m.why && !m.depends && !m.leaves_out) { delete into[n]; continue; }
        into[n] = { ...m, ...(m.choice ? { choice_text: opt(s, m.choice)?.text } : {}), question: s.question, saved: when };
        if (!m.choice) delete into[n].choice_text;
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
