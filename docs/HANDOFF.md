# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. `CLAUDE.md` is loaded already: read this, then only the section of
`docs/ENGINE_NOTES.md` named beside the item you take up. The plan is `docs/REDESIGN.md`, the definitions
`docs/DEFINITIONS.md`, the rulings `docs/RULINGS.md` (search it), the history `docs/CHANGELOG.md`. For execution work
read `docs/EXECUTION.md` first: the catalogue of every why, its rules, and the order of work.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> check out `bundle-4` in a second worktree, then carry on with "Next".
> (If the clone leaves `bundle-4` untracked: `git fetch --depth=50 origin bundle-4:refs/remotes/origin/bundle-4`.)

## State (2026-11-29, 13:50: rulings to R-873; HIS THIRD TRIAL IS RUNNING; main as pushed; `bundle-4` 0ed4b7f)
- Main's engine is unchanged (SPEC.md). Bundle 4 is on `bundle-4` and lands in one piece, then one rebuild (R-322).
  521 MATCHES COUNT ON THE BRANCH (the line at 6 September, R-864; 564 on main until the merge) and three earlier
  games are read as tests only (R-866); 475 of the trained are left. Baseline `baseline-2026-11-15`. R-570 holds.
- SINCE THE SECOND TRIAL (it held: `docs/OPUS.md`, "Run reports"), ON `bundle-4`, PUSHED, NOT YET RUN IN FULL:
  b20a65c, the words the readability test asked for (notes sections 22, 37, 44; no record moves); 0ed4b7f, the
  counting line with the tests-only games (notes section 38, last item). Development set: plays identical on all 82
  matches both times, 323 Classic rows pass, the digest holds, every report ran (on 79 matches after the line).
- His list of R-398 is gone through (R-863 to R-870; notes section 38): the register's review is in
  `docs/DEFINITIONS.md` (last section), what waits in REDESIGN.md ("What waits, and when each is taken up").

## Next
1. His third trial is running: run 46294479726 at `bundle-4` 0ed4b7f, started 13:18 on 2026-11-29, about 45 minutes
   (the digest must hold on the 524 matches read). No second run beside it; no push to `bundle-4` until it is read.
2. Opus reads it as before: `files/` to `bundle-4`, `site/` to main (say how many marked cards ask to be marked
   again: the similar cases are now from 521 matches), the exporter run again, the readability test again (the model
   page's glossary and old node models wait for (c)). Then Opus's clean-up drafts (below; R-871, R-873).
3. The merge only at his explicit word (two conflicts on paper, `CLAUDE.md` and `data/model/flag_cards.json`: keep
   main's); then one Train batch (he starts it, `add_batch` no, `trial` no): hours.
4. The rebuild read with him: the section side by side, the old kinds on the 475 trained matches against "before"
   on 506 (say so), which prices are kept (R-858), Run again spot by spot (R-856). Then (c), the old kinds retired
   (section 37; `pages_off.py` with them): Fable settles which old node models stay, whether Discovery resumes, the
   rest of the model page, and the two lists (kept, retired) of the old engine's rulings in DEFINITIONS.md; the old
   engine's measurements come off the tactics page (R-873: say how many lines first). Then the archive branch and
   the deletions (R-865), GitHub's Node 24 actions (Opus's proposal: versions checked against each action's release
   notes, on one small run), and only then the faster runs (R-872; notes section 37, "Faster runs").

## Open for Denning
- Nothing waits on his word but the merge (his answers on the clean-up are filed, R-871 to R-873). At the rebuild:
  Run again's gain (+2.0 at 90 s, +3.3 at 180 s; R-856) spot by spot. After it, at every batch's report: REDESIGN.md,
  "What waits" (R-867).

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- After his third trial: as for the second (`gh run view <id> --log --job <job>`; `git fetch --depth 1 origin
  trial-output:refs/remotes/origin/trial-output`; `files/data/model/*` to `bundle-4`, `site/*` to main's
  `data/model/`). Expect 524 matches read, 3 of them tests only, every report's counts lower (521 matches) and the
  digest the same on every match read. The drafts of SPEC and METHODS: the line is 6 September (R-864, R-866).
- The exporter: the cards' flag sentences now read "X's flag still out at the end of the 180 s (it goes in later, at
  11:36)" and the second look "Second look, 30 s in (nobody sent by 15 s)"; the rows' `faults` is the fault lines'
  number; a situation's `context` reads "killed 3 with its 15 spikes and did 71 damage a living player of its own
  every 10 s". Check the report page on them; run the exporter again after the third trial.
- The clean-up he ruled (R-871, R-873), after the trial is read. Read section 34 of `docs/ENGINE_NOTES.md` first: it
  is the specification and the checks. Drafts into `docs/opus/` for Fable's check, nothing in place: (1) the short
  `CLAUDE.md` with `docs/DATA_REFERENCE.md`; (2) the register's 35 long lines; (3) section 44 by reading. Yours to do
  on main: the Mechanics tab off the site and `knowledge/mechanics.md` (`knowledge/index.json` untouched until the
  merge; no engine file touched; the Model tab stays).
- The register (R-870; no ruling renumbered, no line's words changed): (1) draft, in `docs/opus/definitions-draft.md`
  for Fable's check, the definition lines of the twenty rulings DEFINITIONS.md lists as "not yet under their topic"
  (R-326, R-328, R-332, R-333, R-336, R-337, R-343, R-344, R-346 to R-349, R-352, R-353, R-361, R-366, R-367, R-413,
  R-415, R-659), each with its *As built* from the notes and `common.py` on `bundle-4`; (2) split the heading over
  R-779 to R-842 by session; (3) where a ruling carries "amended by", see that DEFINITIONS.md cites the amending one.

## Running it
- Local engine: `git fetch --depth 1 --no-filter origin +replays:refs/remotes/origin/replays`. `moments.py` and the
  gates need only Python; `cases.py` numpy and scikit-learn; the win model `interpret-core==0.7.8` and main's cache.
  On 2 cores: the development set 7 minutes (`moments.py all <file> --dev --jobs 2`), then every report and gate on
  it 11 (`FAMILIES_DEV=1 FAMILIES_KEEP_PLAYS=1 FAMILIES_NEW_DIGEST=1 tools/golden/families.sh run <work dir> <out
  dir> <main's review key>`). `PYTHONDONTWRITEBYTECODE=1`; never edit an engine file while a run is going: take the
  "before" from another worktree at the old commit. After a change: `tools/golden/review.py score <file> --key
  <main>/data/model/review_key.json`, then `tools/golden/compare.py <before> <after>`. The view's rows: `review.py
  execution <file> <main>/data/model/execution_rows.json 51683de9 d06ef3c7 c19f13e3`. Site check: `python3 -m
  http.server`, then playwright with `/usr/bin/google-chrome`. A run on GitHub: `gh run view <id> --log --job <job>`.

## Cautions
- Never print or decode a sealed field in a chat. Don't merge `bundle-4` piecemeal (R-322). The branch's own
  `CLAUDE.md` and `docs/` are old copies: main's are kept up to date. `data/skills.json` is never edited by hand.
  `data/model/interrupt_worth.json` (branch) and `docs/EXECUTION.md`'s lists are one list: change both. Another chat
  may push to `bundle-4` or to main: fetch before every push. Say how many plays a fault's fix would move.
