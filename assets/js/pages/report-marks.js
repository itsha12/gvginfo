// Marking on the match report (R-897; docs/PLAN.md 2, step 5): his marks on each moment of a report, saved to
// data/model/report_marks.json as the Game review's marks are. Two formats, as on the old views:
// - a decision (a flag moment, a split, a push, the opening, the base res, a Lord push, any other moment line): the
//   Game review's grade (classic, visible, weak, no decision, repeat), then whether the engine read it correctly
//   (correct, partly, incorrect) with what is off, then his words;
// - a death: the Execution view's correct, partly or incorrect, with what is off, then his words;
// - an execution entry of round 2 (a team's faults, good play and counts on one flag run; id e-<s>-<team>-<runner's team>-<run>): as a death;
// - a decision's sentence on the team report (R-990; id u-<the play's id>, from cases.usual_lines): as a decision.
// Each mark keeps the text he saw and the engine commit; a moment reworded since is flagged, never marked over (R-903).
// He can add a moment the report left out (time, kind, words) and a note on the whole game. Marks are kept in this
// browser until Save. Nothing here shows in the clean view or the PDF.
import { esc, readJson, writeJson, canSave, toast } from "../core.js";

const FILE = "data/model/report_marks.json";
const DRAFT = "gvginfo.reportMarks.draft";
const ABOUT = "Denning's marks on the match report (R-897; docs/PLAN.md 2, step 5), by match. For a decision (a flag moment, a split, a push, the opening, the base res, a Lord push, any other moment line; and a decision's sentence on the team report, ids u-<the play's id>, R-990): his grade (classic, visible, weak, none = no decision, repeat), why for a visible, weak or no decision grade (brief, small, nofight, unclear), whether the engine read it correct, partly or incorrect, what he ticked as off (numbers, who, when, where, kind = kind of play), his words. For a death, and for an execution entry of round 2 (ids e-<s>-<column team>-<runner's team>-<run>: one team's faults, good play and counts on one flag run): correct, partly or incorrect, what he ticked as off (extra = a chance listed was not there, missing = a missed chance is not listed, who, when, death = how he died), his words. Each mark keeps `text`, the words he saw, and `engine`, the commit of the report; `was` holds earlier marks on words since changed. `added` holds the moments he says the report left out (time, kind, words); `notes` his note on the game. Only what he marked. Saved by the page; Claude files them in the review key.";

const GRADE = [["classic", "Classic"], ["visible", "Visible"], ["weak", "Weak"], ["none", "No decision"], ["repeat", "Repeat"]];
const READ = [["correct", "Correct"], ["partly", "Partly"], ["incorrect", "Incorrect"]];
const OFFS = [["numbers", "Numbers"], ["who", "Who"], ["when", "When"], ["where", "Where"], ["kind", "Kind of play"]];
const XOFFS = [["extra", "A chance listed was not there"], ["missing", "A missed chance is not listed"], ["who", "Who"], ["when", "When"], ["death", "How he died"]];
const REASONS = [["brief", "Too brief"], ["small", "Impact too small to make a difference"], ["nofight", "No real fight, nothing at stake"], ["unclear", "Weak or unclear small edge in real game"]];
const KINDS = ["flag", "split", "push on a flagger", "held in base", "base res", "Lord push", "opening", "numbers", "death", "other"];
const LABEL = Object.fromEntries([...GRADE, ...READ]);

let showTodo = false;     // the rows not marked yet in red: one setting with the Game review's (R-492)
try { showTodo = localStorage.getItem("gvginfo.review.todo") === "1"; } catch { /* off */ }
let file = null;          // the saved file, read once a page load
let draft = {};           // {rid: {marks: {id: mark}, added: [...]?, notes: "..."?}}
try { draft = JSON.parse(localStorage.getItem(DRAFT) || "{}"); } catch { draft = {}; }
const keep = () => { try { localStorage.setItem(DRAFT, JSON.stringify(draft)); } catch { /* kept on the page until saved */ } };

export async function loadMarks() { if (!file) file = (await readJson(FILE, null)) || { about: ABOUT, games: {} }; }

// one report's marking: the page calls row() while drawing, and wire() once
export function marking(r, redraw) {
  const rid = r.rid;
  const saved = () => file?.games?.[rid] || {};
  const d = () => (draft[rid] ||= { marks: {} });
  const texts = {};                                              // id -> the words shown now (filled as rows are drawn)
  const markOf = (id) => draft[rid]?.marks?.[id] || saved().marks?.[id] || {};      // a draft mark is whole (put writes it so)
  const has = (m) => !!(m.grade || m.mark || m.why);
  const unsaved = () => Object.keys(draft[rid]?.marks || {}).length + (draft[rid]?.added !== undefined ? 1 : 0) + (draft[rid]?.notes !== undefined ? 1 : 0);
  const reworded = (id) => { const s = saved().marks?.[id]; return !!(s && s.text != null && texts[id] != null && s.text !== texts[id] && !draft[rid]?.marks?.[id]); };

  const radios = (id, list, key, m) => `<div class="rp-mk-opts">${list.map(([v, t]) => `<label class="${key === "grade" ? `rv-g rv-g-${v}` : "rv-r"}${m[key] === v ? " on" : ""}"><input type="radio" name="${key}-${esc(id)}" data-k="${key}" value="${v}"${m[key] === v ? " checked" : ""}>${t}</label>`).join("")}</div>`;
  const ticks = (list, key, m, head) => `<div class="rp-mk-ticks"><span class="muted small">${head}</span> ${list.map(([v, t]) => `<label><input type="checkbox" data-k="${key}" value="${v}"${(m[key] || []).includes(v) ? " checked" : ""}> ${t}</label>`).join("")}</div>`;

  // the controls of one moment: kind "decision", "death" or "execution" (round 2's entries, marked as a death is)
  const controls = (id, kind, m) => {
    const ex = kind !== "decision";
    const read = ex || ["classic", "visible", "weak"].includes(m.grade);
    return `<div class="muted small"><b>Your mark.</b> ${kind === "death" ? "Is this death read correctly?" : ex ? "Are these faults and good play read correctly?" : "Is it a decision, and how clear a one?"}</div>
      ${ex ? "" : radios(id, GRADE, "grade", m)}
      ${!ex && ["visible", "weak", "none"].includes(m.grade) ? ticks(REASONS, "reason", m, m.grade === "visible" ? "What keeps it from Classic (optional):" : "Why:") : ""}
      ${read ? `${ex ? "" : `<div class="muted small">Did the engine read it correctly?</div>`}${radios(id, READ, "mark", m)}` : ""}
      ${read && ["partly", "incorrect"].includes(m.mark) ? ticks(kind === "death" ? XOFFS : ex ? XOFFS.slice(0, 4) : OFFS, "off", m, "What is off:") : ""}
      <input type="text" data-k="why" placeholder="${ex ? "your words: what was there to be done, and was it" : "your words: what you see here"}" value="${esc(m.why || "")}">`;
  };

  // done as on the old views (a death is optional: never counted as not marked, never shown in red): a decision once graded and, when it is one, its reading marked; a death once marked
  const done = (kind, m) => kind !== "decision" ? !!m.mark : !!m.grade && (["none", "repeat"].includes(m.grade) || !!m.mark);
  // a row: the moment's id, its kind and the words he sees
  const row = (id, kind, text) => {
    texts[id] = text;
    const m = markOf(id);
    return `<div class="rp-mk rp-work-only rp-noprint ${done(kind, m) && !reworded(id) ? "rp-mk-done" : kind !== "decision" ? "" : "rp-mk-todo"}" data-mid="${esc(id)}" data-mkind="${kind}">
      ${reworded(id) ? `<p class="rp-mk-warn small">Reworded since you marked it: your mark stays as it was until you mark it again. You saw: <i>${esc(saved().marks[id].text)}</i></p>` : ""}
      ${controls(id, kind, m)}</div>`;
  };
  // the state of a death's mark, for its folded line
  const badge = (id) => { const m = markOf(id); return has(m) ? `<span class="rp-mk-badge rp-work-only rp-noprint">${esc([LABEL[m.grade], LABEL[m.mark]].filter(Boolean).join(", ") || "words")}</span>` : ""; };

  const added = () => draft[rid]?.added ?? saved().added ?? [];
  const notes = () => draft[rid]?.notes ?? saved().notes ?? "";
  const left = (view) => view.querySelectorAll(".rp-mk-todo").length;
  const bar = (view) => {
    const ids = new Set([...Object.keys(saved().marks || {}), ...Object.keys(draft[rid]?.marks || {})]);
    const n = [...ids].filter((id) => has(markOf(id))).length, u = unsaved();
    return `<span><b>${n} marked</b>${added().length ? `, ${added().length} added` : ""}${u ? `, <b class="rp-mk-not">${u} not saved yet</b>` : ""}</span>
      <button class="btn small primary" data-mk-save${u ? "" : " disabled"}>Save this match's marks</button>
      <button class="btn small ${showTodo ? "primary" : "ghost"}" data-mk-todo title="Moments you have not marked yet are shown in red. Press again to hide the red.">${showTodo ? "Hide" : "Show"} the rows not marked yet${view ? ` (${left(view)})` : ""}</button>
      ${showTodo && (!view || left(view)) ? `<button class="btn small ghost" data-mk-next>Go to the next one</button>` : ""}
      ${canSave() ? "" : `<b>Add your GitHub key in Settings to save.</b>`}`;
  };
  const head = () => `<details class="rp-mk-help rp-work-only rp-noprint"><summary>Marking this report</summary><ul class="small">
      <li><b>A decision</b> (a flag moment, and each line under Other moments): grade it as on the Game review (<b>Classic</b>, <b>Visible</b>, <b>Weak</b>, <b>No decision</b>, or <b>Repeat</b> when another moment already tells it), then whether the engine read it <b>Correct</b>, <b>Partly</b> or <b>Incorrect</b>, tick what is off and say what you see.</li>
      <li><b>A death</b>: open it, then <b>Correct</b> (what is listed was there to be done, and nothing is missing), <b>Partly</b> or <b>Incorrect</b>, as on the Execution view. Its line shows your mark once made.</li>
      <li>Mark what you want; a moment left alone carries no mark. At the foot of the page, add a moment the report left out and a note on the whole match.</li>
      <li><b>Show the rows not marked yet</b> puts every decision you still have to mark in red, with a count (Other moments in red holds one); deaths are optional and are left out; press it again to hide the red. <b>Go to the next one</b> opens and scrolls to the next one below.</li>
      <li>Marks are kept in this browser as you go and reach the engine when you press Save. Moments below the key-moment slider are under Other moments, with their marks.</li></ul></details>
    <div class="rp-mk-bar rp-work-only rp-noprint">${bar()}</div>`;
  const foot = () => `<section class="rp-mk-foot rp-work-only rp-noprint"><h3 class="rp-h">Moments the report left out</h3>
      <table class="rp-mk-add"><thead><tr><th>Time</th><th>Kind</th><th>Your words: what happened, and what the report should say</th><th></th></tr></thead><tbody>
      ${added().map((a, i) => `<tr data-ai="${i}"><td><input type="text" data-a="t" value="${esc(a.t || "")}" placeholder="m:ss" size="5"></td>
        <td><select data-a="kind">${KINDS.map((k) => `<option${a.kind === k ? " selected" : ""}>${k}</option>`).join("")}</select></td>
        <td><input type="text" data-a="why" value="${esc(a.why || "")}"></td><td><button class="btn small" data-a-del>Remove</button></td></tr>`).join("")}
      </tbody></table><button class="btn small" data-a-new>Add a moment</button>
      <h3 class="rp-h">On the whole match</h3>
      <textarea data-mk-notes placeholder="Anything about this match the report does not read at all, or reads wrongly throughout.">${esc(notes())}</textarea>
      <div class="rp-mk-bar">${bar()}</div></section>`;

  const refreshBars = (view) => { view.classList.toggle("rp-showtodo", showTodo); view.querySelectorAll(".rp-mk-bar").forEach((b) => { b.innerHTML = bar(view); }); };
  const put = (id, patch) => {
    const was = saved().marks?.[id];
    const base = draft[rid]?.marks?.[id] || (reworded(id) ? { was: [...(was.was || []), { ...was, was: undefined }] } : {});
    d().marks[id] = { ...base, ...patch, text: texts[id], engine: r.engine };
    keep();
  };

  let lastGo = null;
  const wire = (view) => {
    view.addEventListener("change", (e) => {
      const box = e.target.closest(".rp-mk"); if (!box) return;
      const id = box.dataset.mid, k = e.target.dataset.k; if (!k) return;
      const cur = reworded(id) ? {} : markOf(id);      // a moment reworded since his mark starts clean, the old mark kept under `was`
      if (e.target.type === "checkbox") put(id, { ...cur, [k]: [...box.querySelectorAll(`input[data-k="${k}"]:checked`)].map((x) => x.value) });
      else if (k === "grade") put(id, { ...cur, grade: e.target.value, ...(["none", "repeat"].includes(e.target.value) ? { mark: undefined, off: [] } : {}), ...(e.target.value === "classic" || e.target.value === "repeat" ? { reason: [] } : {}) });
      else if (k === "mark") put(id, { ...cur, mark: e.target.value, ...(e.target.value === "correct" ? { off: [] } : {}) });
      else put(id, { ...cur, [k]: e.target.value.trim() });
      if (k !== "why") { const was = lastGo === box; box.outerHTML = row(id, box.dataset.mkind, texts[id]); if (was) lastGo = view.querySelector(`.rp-mk[data-mid="${CSS.escape(id)}"]`); const s = view.querySelector(`[data-badge="${CSS.escape(id)}"]`); if (s) s.innerHTML = badge(id); }
      refreshBars(view);
    });
    view.addEventListener("input", (e) => {
      if (e.target.matches("[data-mk-notes]")) { d().notes = e.target.value; keep(); refreshBars(view); return; }
      const tr = e.target.closest("[data-ai]"); if (!tr) return;
      const a = added().map((x) => ({ ...x })); a[+tr.dataset.ai][e.target.dataset.a] = e.target.value; d().added = a; keep(); refreshBars(view);
    });
    view.addEventListener("click", async (e) => {
      if (e.target.matches("[data-mk-todo]")) { showTodo = !showTodo; try { localStorage.setItem("gvginfo.review.todo", showTodo ? "1" : "0"); } catch { /* this visit only */ } refreshBars(view); return; }
      if (e.target.matches("[data-mk-next]")) {        // the first not marked below the top of the window (a folded one by its folded line), else the first of all
        const top = (el) => { let c = null; for (let x = el.parentElement; x && x !== view; x = x.parentElement) if (x.tagName === "DETAILS" && !x.open) c = x; return (c ? c.querySelector("summary") : el).getBoundingClientRect().top; };
        const T = [...view.querySelectorAll(".rp-mk-todo")];
        const last = lastGo && view.contains(lastGo) ? lastGo : null;     // after the one it last went to, in page order; else below the top of the window
        const el = (last ? T.find((x) => last.compareDocumentPosition(x) & Node.DOCUMENT_POSITION_FOLLOWING) : T.find((x) => top(x) > 90)) || T[0]; if (!el) return;
        lastGo = el;
        for (let x = el.parentElement; x && x !== view; x = x.parentElement) if (x.tagName === "DETAILS") x.open = true;
        el.scrollIntoView({ block: "center" }); return;
      }
      if (e.target.matches("[data-a-new]")) { d().added = [...added(), { t: "", kind: "flag", why: "" }]; keep(); redraw(); return; }
      if (e.target.matches("[data-a-del]")) { const a = [...added()]; a.splice(+e.target.closest("[data-ai]").dataset.ai, 1); d().added = a; keep(); redraw(); return; }
      if (!e.target.matches("[data-mk-save]")) return;
      if (!canSave()) { toast("Add your GitHub key in Settings to save."); return; }
      e.target.disabled = true;
      try {
        const now = (await readJson(FILE, null)) || { games: {} };
        const g = now.games[rid] || {}, dr = draft[rid] || {};
        const marks = { ...(g.marks || {}) };
        for (const [id, m] of Object.entries(dr.marks || {})) {
          const clean = Object.fromEntries(Object.entries(m).filter(([, v]) => v !== undefined && !(Array.isArray(v) && !v.length) && v !== ""));
          if (has(clean)) marks[id] = clean; else delete marks[id];
        }
        const game = { teams: r.teams.map((t) => t.tag), map: r.map, date: r.date, engine: r.engine, marks,
          added: (dr.added ?? g.added ?? []).filter((a) => a.t || a.why), notes: (dr.notes ?? g.notes ?? "").trim() };
        if (!game.added.length) delete game.added;
        if (!game.notes) delete game.notes;
        now.about = ABOUT; now.games = { ...now.games, [rid]: game };
        if (!Object.keys(marks).length && !game.added && !game.notes) delete now.games[rid];
        await writeJson(FILE, now, `Report marks: ${game.teams.join(" v ")}, ${game.map}`);
        file = now; delete draft[rid]; keep(); toast("Saved"); redraw();
      } catch (err) { toast(err.message); e.target.disabled = false; }
    });
  };

  return { row, badge, head, foot, wire, refresh: refreshBars };
}
