# Instructions for Claude working in this repository

This repo is Denning's Guild Wars 1 GvG portal and data store. He plays GvG only.

## Answering questions
- Skill facts: `data/skills.json` (PvP-legal skills only; split skills use their "(PvP)" version). Query it with a
  short Python script, never read whole. Its fields, the gvg.report data files, the replays and their extras, the
  schedule's sources and the rune table: `docs/DATA.md` (read the part a task needs).
- Denning's tested notes `data/skill_notes.json` override the wiki. Mechanics: `knowledge/mechanics.md` (a heading per
  topic; `knowledge/README.md` says where old pages went), with `gvg-rules.md`, `guild-lord.md`, `guild-halls.md`.
  Lines starting **Tested (date):** are his in-game results and override everything; Misc holds tested findings that
  fit no other heading.
- Damage/DPS math: `tools/gw_calc.py`, showing assumptions (ranks, armor, weapon, crit chance, modifiers). Template
  codes: `tools/gwtemplate.py`. His saved bars: `data/templates.json`.
- Match data from gvg.report (an in-game observer's estimates; AT/mAT): `data/matches/`, the summaries in `data/`
  (recent, builds, guilds, players, skill_stats, meta, player_combat) and the replays on the `replays` branch, all
  described in `docs/DATA.md`. Read replays and extras with a short script, never whole. Per-minute rates use full
  match length; character names are not accounts (people: `data/aliases.json`, edited on the Players page).
- gvg.report sometimes records split skills by their original id; translate with `template_id_map.json` as
  `aggregate.mjs` does before querying raw match files.
- Bar order everywhere: elite first, then the family's skills most to least common (then attribute, name)
  (`orderBar` in `tools/gvgreport/aggregate.mjs`). Runes are derived from bonus ranks; runes or insignias he gives go
  in `data/build_gear.json` and replace derived ones. Build themes: core = on 70%+ of a family's bars, optional = 5%+.
- Guild usual lineup: a lineup the guild actually played, the one sharing the most builds with its other games (per
  map too), plus its most played full lineups.
- Tournament schedule, rotation and flux: `assets/js/schedule.js`, from the Guild Wars Wiki only
  (Automated_tournament, Flux; never gvg.report). Times stored in UTC, shown in Eastern only. No AT-B. A start
  between midnight and 6 a.m. is on the previous day's row. Next MAT: third Saturday, 16:00 UTC (R-810).
- Site home is Schedule (`#/`); Recent matches is `#/matches`.

## Match analysis
- Replay toolkit: `tools/replay_analysis/` (`replaylib.py`, `report.py`). Start every match review from `report.py`;
  deep reviews from `analyze.py <id>`, then `fights.py`, `scoreboard.py`, `episodes.py`. Improve these tools rather
  than writing one-off scripts. Judge flag position by the scoreboard's flag lead, never by who holds the stand.
  Thresholds live in `common.py`; tactics line ids (`F1`, `S18`) stay stable.
- `knowledge/tactics.md` is the model of how GvG is won; **Denning:** lines override everything. Use it, with a
  confidence level, for "what should they have done". After each review: an entry in `knowledge/match-reviews.md`;
  its lessons as general **Claude:** lines on tactics with match tags as evidence; a contradicted line revised, not
  doubled; his answers as **Denning:** lines (no dates). Tactics stays a model, not a log.
- Every "why" is answered with data: `forensics.py` (a death's questions, against every stored match), `events.py`
  (the smaller events), `execution.py` (every kill attempt and death, `docs/EXECUTION.md`). If the data cannot answer,
  say so and add the measurement to forensics.py. METHODS.md "Answer exemplars" shows the depth expected.
- Commentary and comms: paraphrased claims only (never transcripts) in `data/commentary/<source>.json`, lined up by
  `timeline.py`, measured by `comms_vars.py`; the new variables matter most (Denning).
- Insights are about decisions and consequences, not correlations; each analysis ends with specific questions for
  Denning.

## The engine: goal, data, documents
- The goal is plays better than experts can see, from data: values come from measurement, never guessed weights. The
  win-probability model stays white box (readable contributions, explanation breakdowns, his corrections in
  `data/model_corrections.json` with his reason). It is trained only at a round's checkpoint, by a Train batch
  (R-901). Explain the learning report to Denning in words, with match moments; after each batch give a snapshot
  across all the learnings, favouring the detailed ones (the win model's honest test and curves, every family's
  held-out test, the execution checks, what has crossed its line in REDESIGN "What waits").
- Which matches count: from 6 September 2026 (R-864; `common.TRAIN_FROM`, picks from `common.PICK_FROM`); strength and
  lineup ratings use every result. Three earlier games are tests only (R-866, `common.TESTS_ONLY`); henchman games
  are out (R-476, R-477; `integrity.py henchmen` after a fetch). Any new replay pool uses `common.replay_ids()`.
  Detail: METHODS.md "Which matches count" and `docs/DATA.md`.
- Data integrity first (`integrity.py`, inside `Match()`); strength `strength.py`/`lineup.py` (today's Elo never
  trains the model); `lord.py`, `fightstate.py` (from the deaths model of `nodes.py`); directory and Elo sync and
  player groupings as in `docs/DATA.md`. The old decision kinds, node models and causal map are retired (R-894; one
  copy on the branch `archive-old-engine`); the deaths model stays.
- Speed: `cache.py sync pull` then `cache.py warm` at a session's start, `cache.py sync push` after building. Never
  refit a held-out model directly (`WPModel.heldout`, `nodes.heldout_node`, `cache.FOLDS`). Cache keys are by layer
  (`cache.py info`): an edit to a measurement module invalidates prepared data, an edit to a report module (learning,
  modelpage, ask, cases, story) nothing. Train batches run on GitHub ("Train batch" workflow), never in a chat.
- Tracking: `data/model/match_status.json` (`status.py sync` after each batch, `status.py mark` after walking him
  through an event).
- Documents (read `docs/HANDOFF.md` at the start of a chat; open the others when the task needs them):
  HANDOFF (starter block, "Open for Denning", state; under 80 lines) · WORKFLOW (how the work is run) · PLAN (the plan,
  rounds, lanes; section 12 the coverage grid; read it before proposing what to build next) · SPEC (the engine now) ·
  ENGINE_NOTES (how each reading is built and tested; its index is the first 70 lines, read the section before
  changing a reading) · DEFINITIONS (current definitions with their rulings; read instead of the register) · RULINGS
  (R-nnn, never renumbered, new ones appended with the next number; searched, never read whole; a ruling overrides
  Claude's reasoning: cite, don't re-litigate) · EXECUTION (the execution catalogue; read it before any execution
  work) · REDESIGN (the decision tier; "Family 4" and "What waits" stand) · CHANGELOG (newest first, ≤10 lines a
  session, never read whole) · `knowledge/model.md` (generated by `modelpage.py`) · METHODS.md (how each concept is
  measured) · `docs/DATA.md` (the data reference).

## Writing to Denning
- Explain fully, never in shorthand (R-329): what is to be done, why, what he should consider; engine labels always
  with their GvG meaning. Anything needing his ruling is set out in the chat itself (what it is in GvG terms, what the
  data says, the options, the recommendation), never "see the document"; the same items go under HANDOFF "Open for
  Denning" that session.
- Every match moment put to him carries its replay link and the time to look at.
- A verdict is a reading, not advice, until the held-out test shows a gain for its scenario: say so whenever one is
  shown. Settle technical choices yourself; bring him GvG questions only.
- Every turn ends with what is now on GitHub, what is still running, and every question that waits on him, in full.

## Working rules for the engine (every session; detail in `docs/ENGINE_NOTES.md` sections 9, 30 to 35)
- The match report is the output (R-897): every job names the part of a report it adds to or corrects; one that names
  no part of a report is not built. A new reading names its coverage-grid row (R-913, R-919; PLAN 12). Work goes in
  rounds (R-898): one bundle, one checkpoint (one trial, then one Train batch), one marking by him. No engine change
  on main piecemeal: a round's changes are built on branches and land in one piece. At a round's start the grid is
  checked and its four questions go to him with the round's list; at a checkpoint the run's report counts the seconds
  in each kind of play and in none.
- Lanes (R-900, PLAN 3): a chat changes only its lane's files. Reading: the measurement modules (`moments.py`,
  `jobs.py`, `execution.py` and the rest), the only lane that can move a play. Sentences: `cases.py`. Report:
  `tools/report/` and `assets/`. Sentences and Report are closed until he opens them (R-1046). Who builds:
  `docs/WORKFLOW.md`, "Who does what"; several Opus builders may build Reading at once, one piece a round moving plays
  (R-1070). What a lane needs from another goes on that lane's list in the handoff, never built across the line.
- Who decides (R-899): Claude decides small items and lists them under "Decided by Claude this round"; a round's
  contents, a new kind of play, a change to a ruled definition, anything irreversible or costly goes to him first,
  once. Marks and wording only at a checkpoint; the old Flag advice cards and Execution rows are not put to him again
  (R-903).
- Check the reading after every change (R-453): development set, then `review.py score --key
  <main>/data/model/review_key.json`. A failing Classic row is fixed first (R-494). Full runs only at a checkpoint, on
  GitHub (R-899). After a change to a record compare plays with `tools/golden/compare.py`: only the named keys differ.
- No new rule or threshold to answer a wrong row (R-465): rebuild the reading at its root, with his marked rows as the
  test. A failing reading fails loudly, never blank (R-460).
- His marks go into the review key the same session, in his words; an engine fault he points out is a check, not a
  ruling (R-452). Never write over rows he has marked without saying so; Lord push rows and cards are marked on the
  site. No kind of play is used downstream until he says it is ready (R-496).
- Fetching is not training (R-901): a stored replay counts only once a Train batch with `add_batch` = yes took it in
  (`data/model/counted.json`, written by `batch.py add` alone, read by `common.taken_in`); until then no run reads it,
  a trial included. One price is used and reported: the win model's fit of record (R-981; batch 18 today). The
  stand-in is not gone back to. The next fit is one, later (R-1049, R-1055).
- Never decode or print a sealed field (blind picks, golden moments). Transcripts never go in the repo.
- Documents: SPEC and METHODS replaced in place; CHANGELOG ≤10 lines a session; HANDOFF under 80 lines below its
  starter block, which every rewrite keeps at the top; when a ruling changes a definition, its DEFINITIONS line is
  replaced and the amended ruling marked where it stands (R-452); no session narrative anywhere else. Build notes go
  in the reading's ENGINE_NOTES section the same session (a new reading: next section number and a line in its
  index), never in this file, and in HANDOFF only as state.
- Before an engine change ships, a fresh session reads `knowledge/model.md` alone and must explain each node in GvG
  terms (the readability test).
- Never add a `.py` file to `tools/replay_analysis/` for site or tooling work (it is in the cache key); scratch
  scripts live outside the repository.
- The review key, `dev_set.json`, `game_reviews.json`, `lord_rows.json` and `execution_rows.json` are written on main
  only (`--key <main>/...`, copy a changed file to the branch). Files the site saves whole are his: after changing
  one he reloads first; changed `data/maps/labels/*.json` are copied to the branch before a hall is read. Party slots
  are in `data/matches/`, not the replays. Never queue two Train batch runs.
- A backline monk is told by his bar (`common.monk_kind`, R-698), never slot or role name.
- A reading built on a gvg.report field is first checked against the raw record on a sample (R-707).

## Rules
- Never edit `data/skills.json` by hand (regenerated from the wiki); corrections go in `data/skill_notes.json` or a
  **Tested (date):** line. A tested mechanic he reports: a **Tested (date):** line under its heading in
  `knowledge/mechanics.md` (Misc if none) and its row under "Test scenarios and open questions" marked. When he asks
  to change a page, edit only that page.
- Never abbreviate Master of Damage. Don't use "My" in page names or text. Victory or Death is no longer in the game;
  ignore wiki text that describes it.
- In the repository he is Denning only.

## Layout
`index.html`, `assets/` the portal (static, GitHub Pages, no build step) · `data/` · `docs/` · `knowledge/`
(`index.json` lists the Model tab) · `tools/` (`gw_calc.py`, `gwtemplate.py`, `gvgreport/`, `wiki/sync.mjs`,
`replay_analysis/`, `maps/`) · `.github/workflows/` ("Update matches", "Update skills from the wiki", from the Recent
matches page).

## Claude Code sessions (detail: `docs/WORKFLOW.md`)
- One coordinator starts the lane sessions, sends them his words and tracks what waits on him; each lane session
  works in its own worktree. The repository is already checked out: skip "attach my repo ... clone it".
- Engine runs of the development set go on GitHub's Development check (`dev-check.yml`), never his PC; every brief says
  so in words, and is checked against WORKFLOW's build checklist before it is sent.
- Saved means on GitHub: push, and confirm with `git ls-remote origin <branch>`, before a commit or branch is named in
  HANDOFF, OPUS.md or to him.
- A workflow's result (a Train batch, a trial) is read from GitHub, never assumed; a failed run is said as failed.
- A queued item belongs to one session only; the coordinator gives the go-ahead.
- Opus sessions follow `docs/OPUS.md`. Fable Analysis reads `docs/fable/DIRECTION.md` first, then its brief;
  `docs/OPUS.md` is Opus's page and Fable never edits it.
