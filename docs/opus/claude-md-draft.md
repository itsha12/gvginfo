# Instructions for Claude working in this repository

This repo is Denning's Guild Wars 1 GvG portal and data store. He plays GvG only.

## Where things are
- `docs/DATA_REFERENCE.md`, read when the task needs it: the skill and match data and their fields, gvg.report and
  its endpoints, the replays and their extras, the knowledge documents, the review workflow and the old engine's
  tools, the schedule, builds, runes and line-ups, people, tracking, the cache and the counting line in full.
- The engine's documents. At the start of a chat read only `docs/HANDOFF.md`; open the others when the task needs
  them (each is described in full in `docs/DATA_REFERENCE.md`):
  - `docs/HANDOFF.md`: state, next step, open rulings; under 80 lines, rewritten each session.
  - `docs/ENGINE_NOTES.md`: how each reading is built and tested, its index at its head (`grep -n "^### "`);
    read a reading's section before changing it.
  - `docs/SPEC.md`: the engine as it is now (until the close, main's engine); replaced in place.
  - `docs/REDESIGN.md`: the plan for the decision tier.
  - `docs/RULINGS.md`: his rulings, R-nnn, never renumbered; a ruling overrides Claude's reasoning; search it.
  - `docs/DEFINITIONS.md`: the current definitions by topic, each citing its rulings; read it, not the register.
  - `docs/EXECUTION.md`: the execution catalogue; read it before any execution work.
  - `docs/CHANGELOG.md`: dated session log, newest first, at most ten lines a session; never read it whole.
  - `knowledge/model.md`: written each run: every fitted node; the readability test reads it alone.
  - `tools/replay_analysis/METHODS.md`: how each concept is measured.

## Writing to Denning
- Writing to Denning in this project (R-329): explain fully, not in shorthand: what is to be done, why, and what he
  should consider. Engine labels (P.26, K.4, R.2, bundle and stage names) are always given with their GvG meaning.
  Whenever something needs his ruling, or he asks what is outstanding, set every item out in the chat itself (what it
  is in GvG terms, what the data says, the options, the recommendation) so he can rule there; never point him to a
  document to find it.
- Insights must be about decisions and consequences, not correlations. End each analysis with specific questions for
  Denning.

## Working rules for the analysis engine (every session)
The full rules, with how each reading is built and the games it is tested against, are in `docs/ENGINE_NOTES.md`
(moved there word for word on 2026-11-24). These are the ones no session may miss:
- `bundle-4` lands in one piece, then one rebuild (R-322); never merge it piecemeal. The branch's own `CLAUDE.md` and
  `docs/` are old copies: main's are the ones kept up to date. No engine change between chunks: one bundled change,
  one rebuild, compared with the reading before it.
- Check the reading after every change (R-453): the development set, then `review.py score` with main's review key.
  A failing Classic row is fixed before anything else (R-494). Full runs only at a checkpoint, and a full run needs
  the machine to itself (a second run beside it hangs without a word). After a change to a record, compare the plays
  with the run before (`tools/golden/compare.py`): nothing may differ but the keys the notes name.
- No new rule or threshold to answer a wrong row (R-465): rebuild the reading at its root, with his marked rows as the
  test. A reading which fails must fail loudly, never become a blank (R-460).
- His marks go into the review key the same session, in his words; an engine fault he points out is a check, not a
  ruling (R-452). Never write cards or rows again over ones he has marked without saying so; Lord push rows and cards
  are marked on the site, never in the chat. No kind of play is used downstream until he says it is ready (R-496).
- Every match moment put to him carries its replay link and the time of the thing he is to look at.
- A verdict is a reading, not advice, until the held-out test shows a gain for its scenario: say so whenever one is
  shown to him. Settle the technical choices yourself; bring him GvG questions only.
- No more matches are trained until the engine is ready (R-570): never propose it as the next step. Before the first
  training run after the engine is built, go through his list (R-398).
- Never decode or print a sealed field (blind picks, golden moments). Transcripts never go in the repo: paraphrased
  statements only.
- Documents: SPEC.md and METHODS.md are replaced in place; the CHANGELOG gets at most ten lines per session; HANDOFF.md
  stays under 80 lines. Don't write session narrative into any other file.
- Before an engine change ships, a fresh session reads `knowledge/model.md` alone and must be able to explain each
  node in GvG terms (the readability test).
- Never add a `.py` file to `tools/replay_analysis/` for site or tooling work: every file there is part of the
  measurement cache key and would force a full rebuild. A scratch script lives outside the repository.
- Engine build notes (how a reading is built, what it is tested against, what was found) go in the section of that
  reading in `docs/ENGINE_NOTES.md`, the same session; a new reading gets the next section number and a line in the
  index below. Never in this file, and in HANDOFF.md only as state.
- The review key, `dev_set.json` and `game_reviews.json` are written on main only: pass `--key
  <main>/data/model/review_key.json` and copy a changed file to the branch. The rows of the Game review's other views
  (`lord_rows.json`, `execution_rows.json`) are written to main the same way; his marks on them are the site's files.
  Files the site saves whole (hall labels, golden and review marks) are his: after a change to one here he reloads the
  page first, and changed `data/maps/labels/*.json` are copied to the branch before a hall is read. Party slots are in
  `data/matches/`, not in the replays. Never queue two Train batch runs.
- A backline monk is told by his bar (`common.monk_kind`, R-698), never by his party slot or his role name.
- A reading built on a gvg.report field is first checked against the raw record on a sample of matches before
  it is used (R-707; e.g. `casting.py cover`).

## Rules
- Do not edit `data/skills.json` by hand; it is regenerated from the wiki. Put corrections in `data/skill_notes.json`
  or the matching `knowledge/` page as a **Tested (date):** line.
- When Denning reports a tested mechanic, add a **Tested (date):** line to the part of `knowledge/mechanics.md` it
  belongs to (or its Misc part if none fits), and mark the matching row in its Test scenarios part. When he asks to
  change a page or a part, edit only that one.
- Never abbreviate Master of Damage. Don't use "My" in page names or text.
- Victory or Death is no longer in the game; ignore wiki text that describes it.

## Layout
- `index.html`, `assets/` — the portal (static site, GitHub Pages, no build step).
- `data/` — skills, template id map, templates, skill notes.
- `knowledge/` — the game knowledge as documents (`README.md` lists them): `mechanics.md`, the GvG pages, tactics and
  match reviews, and `model.md`, the one shown on the site (Model tab; `index.json` lists the Model tab's pages).
- `tools/` — calculator (`gw_calc.py`), template codec (`gwtemplate.py`), `gvgreport/` (sync + aggregate, Node),
  `wiki/sync.mjs` (skill refresh, Node), `replay_analysis/` (the
  engine), `maps/` (map data for the site).
- `.github/workflows/` — "Update matches" (started from the portal's Recent matches page), "Update skills from the
  wiki" (from Builds), and the engine's workflows (Train batch, Fetch replays, and the rest).

## Working alongside Opus
- Denning runs Opus chats beside Fable's (full runs, reports, documentation drafts, site pages). Fable: at the start
  of a session read only the "For Fable" section of `docs/OPUS.md`; never edit that file. Opus: follow its rules.
