# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. Every question that waits on his word is written under "Open for Denning"
with the number it was put to him under and enough of its words that "3. Yes" can be matched here, with nothing
else to read. `CLAUDE.md` is loaded already: read this, then only the section of `docs/ENGINE_NOTES.md` named beside
the item you take up. Plan `docs/REDESIGN.md`, definitions `docs/DEFINITIONS.md`, rulings `docs/RULINGS.md` (search
it), history `docs/CHANGELOG.md`. For execution work read `docs/EXECUTION.md` first: every why, its rules, the order.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> check out `bundle-4` in a second worktree, then carry on with "Next".
> (If the clone leaves `bundle-4` untracked: `git fetch --depth=50 origin bundle-4:refs/remotes/origin/bundle-4`.)

## State (2026-11-29, 13:50: rulings to R-873; HIS THIRD TRIAL IS RUNNING; main as pushed; `bundle-4` 0ed4b7f)
- Main's engine is unchanged (SPEC.md). Bundle 4 is on `bundle-4` and lands in one piece, then one rebuild (R-322).
  521 MATCHES COUNT ON THE BRANCH (the line at 6 September, R-864; 564 on main until the merge) and three earlier
  games are read as tests only (R-866); 475 of the trained are left. Baseline `baseline-2026-11-15`. R-570 holds.
- SINCE THE SECOND TRIAL (it held), ON `bundle-4`, IN THE THIRD: b20a65c, the readability test's words (no record
  moves); 0ed4b7f, the counting line (notes section 38). Development set: plays identical, 323 Classic rows pass.
- His list of R-398 is gone through (R-863 to R-870): what waits is in REDESIGN.md ("What waits").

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
   rest of the model page, the two lists (kept, retired) of the old engine's rulings in DEFINITIONS.md; the old
   engine's measurements come off the tactics page (R-873: say how many lines first). Then the archive branch and
   the deletions (R-865), GitHub's Node 24 actions (on one small run), then the faster runs (R-872; section 37).

## Open for Denning
- Family 4 (the game plan): ten decision points with no place yet, put to him 2026-11-29, each for "add", "leave"
  or his correction (in full: REDESIGN.md, "Family 4: what it is to hold"): 1 the answer to a turtle, and stepping
  out of one; 2 the answer to a Lord push (all home, some, or race; healing the Lord); 3 how many go to the Lord
  against Entourage's count; 4 the res clock (back out before their res; wait for our own); 5 the last flag (no
  boost after 26:00); 6 death penalty as a plan (play for the boost; chase a player out at 60%); 7 footmen as a
  target; 8 Resurrection Signet, now or kept; 9 Isle of Solitude's teleporter as a route; 10 firing the trebuchet.
- Only the merge waits otherwise. At the rebuild: Run again's gain (+2.0 at 90 s, +3.3 at 180 s; R-856) spot by spot.
  After it, at every batch's report: REDESIGN.md, "What waits" (R-867).

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- After his third trial: as for the second (`git fetch --depth 1 origin trial-output:refs/remotes/origin/trial-output`;
  `files/data/model/*` to `bundle-4`, `site/*` to main's `data/model/`). Expect 524 matches read, 3 tests only, every
  count lower (521 matches), the digest the same on every match read. SPEC and METHODS drafts: the line is 6 September.
- The exporter: the cards' flag sentences now read "X's flag still out at the end of the 180 s (it goes in later, at
  11:36)", the second look "Second look, 30 s in (nobody sent by 15 s)"; the rows' `faults` is the fault lines' number;
  a situation's `context` is from the whole field. Check the report page on them; run it again after the trial.
- The clean-up he ruled (R-871, R-873), after the trial is read. Read section 34 of `docs/ENGINE_NOTES.md` first: it
  is the specification and the checks. Drafts into `docs/opus/` for Fable's check, nothing in place: (1) the short
  `CLAUDE.md` with `docs/DATA_REFERENCE.md`; (2) the register's 35 long lines; (3) section 44 by reading. Yours on
  main: the Mechanics tab off, `knowledge/mechanics.md` (`index.json` and the engine untouched; the Model tab stays).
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
