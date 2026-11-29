# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. `CLAUDE.md` is loaded already: read this, then only the section of
`docs/ENGINE_NOTES.md` named beside the item you take up. The plan is `docs/REDESIGN.md`, the definitions
`docs/DEFINITIONS.md`, the rulings `docs/RULINGS.md` (search it), the history `docs/CHANGELOG.md`. For execution work
read `docs/EXECUTION.md` first: the catalogue of every why, its rules, and the order of work.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> check out `bundle-4` in a second worktree, then carry on with "Next".
> (If the clone leaves `bundle-4` untracked: `git fetch --depth=50 origin bundle-4:refs/remotes/origin/bundle-4`.)

## State (2026-11-28, late night: rulings to R-858; nothing running; `bundle-4` 75dffe9, main as pushed)
- Main's engine is unchanged (SPEC.md). Bundle 4 is on `bundle-4` and lands in one piece, then one rebuild (R-322).
  658 replays stored; 564 count (R-477); 506 trained, the new code fits on 471. Baseline `baseline-2026-11-15`. R-570
  holds. Readings, digest, cards and execution rows are those of 04310c3 / f563834 (since then: tooling only).
- The trial is read (run 46221885494 at f563834, 42 minutes; ENGINE_NOTES section 37, last items): every gate holds
  on GitHub's machine, the digest agrees in all 564 matches. Twelve of seventeen report files differ from the
  branch's; the printed figures agree; a chat cannot fetch the artifact, so the size is unmeasured: the next trial
  prints it (`tools/golden/reports_differ.py`). The removed knowledge pages stay off (`pages_off.py` before each
  workflow's commit). The merge on paper: one conflict, `CLAUDE.md` (keep main's).
- Opus's part is done (`docs/opus/`: SPEC and METHODS drafts; the readability test, which FAILS:
  `readability-2026-11-28.md`, the fixes by file). The exporter is reviewed ("For Opus").
- A FAULT found, not fixed on `bundle-4` (ENGINE_NOTES section 20): the deaths recorded as the match ends are read as
  deaths of the game when four or fewer of the losers were alive (687 of 10,179 deaths, 291 of 562 matches). The fix
  waits on the branch `match-over` (7496f32, on 75dffe9): a reading change (471 of 6,937 development-set plays move).

## Next (put to him 2026-11-28, late night; his word decides between 1 and 2)
1. Recommended: one more bundled change on `bundle-4` before the merge, Fable's (one chat):
   a. `match-over` onto `bundle-4` (fast-forward), the development set and the review key again;
   b. the readability fixes in engine files (Opus's list): the advice stated per scenario (`learning.s_families`);
      the cards (`cases.py card`): a verdict for each look, "flag lead change", units; the model page: whose side
      "own" is, runner classes 5 and 6, the group labels, for the nodes that stay; the death row's sum line against
      its head (`execution.py`; Men v Crew 2:04: "212 in 0.5 s, most of the 186 health", "84 health of 465");
   c. the play record to carry whose next flag is up at the end of the 180 s (`Moments.flag_up`), for the report;
   d. `review.js`: the Execution view's "How to read and mark a row" is out of date (Opus left it to Fable).
   Then Opus: a full run (digest, cards, execution rows, winchance, report files), the readability test again; he
   starts a second trial, a chat reads its summary.
2. Or the merge as it stands: the rebuild then carries the end deaths, and their fix needs a second rebuild (hours).
3. His list of R-398 (items 1, 2, 3's remainder, 6, 7, 8, 10; from `docs/opus/pre-training-drafts.md`), his word on
   each. The merge only at his explicit word; then one Train batch (he starts it, `add_batch` no, `trial` no): hours.
4. The rebuild read with him: the section side by side, the old kinds on 471 matches against "before" on 506 (say so),
   which prices are kept (R-858). Then (c), the old kinds retired (ENGINE_NOTES section 37; `pages_off.py` with them);
   Fable settles there the drafts' two "[Fable: check]" marks (which old node models stay; whether Discovery resumes).

## Open for Denning
0. Held at his word (R-554): the cards for a flag in hand (R-553 to build) and a double run from the sender's side.
1. Run again's gain on unseen matches (+2.0 at 90 s, +3.3 at 180 s; R-856): to set out to him spot by spot at the rebuild.
2. Claude's readings in R-811 to R-817, R-822 to R-830, R-832, R-835, R-837, R-840, R-841, R-847, R-849: his to correct.
   No row for an even 6v6 and below. Wiki sync: his button before the retrain (R-765, R-398 item 6). R-673, R-576, R-575.

## For Opus (Fable never edits `docs/OPUS.md`)
- The exporter, Fable's one review (2f68d33; the 562 files of `reports`): sound; no blank from the cards' sentences.
  To change: (1) `ending` from the replay (the losing Guild Lord's `dt` is a Lord kill, else Lord damage), not the
  length: 32882ec3 is wrong (Lord dead at 27:53). (2) `in_hand` is the exporter's own rule: drop it until 1c gives
  the engine's (R-486, R-553). (3) `kind()` passes unknown first words as "info": keep the full table, stop on one
  not in it (R-460); `faults` and the "miss" lines differ in 4,270 of 10,179 deaths: show the lines' number. (4)
  `lead_change`, deaths, boosts from the case (`c["hard"]["180"]`); stop when a card with a reading yields no
  alternatives. (5) Draw a moment at its own chance (159 of 2,670 sit over 5 points off the 10 s line); a team's
  deaths from the list, not `recent.json` (114 of 1,124 differ). (6) After the rebuild, price as the cards do (R-858).
- After a full run, `python3 tools/golden/reports_differ.py <the commit before>` says what moved, in words.

## Running it
- Local engine: `git fetch --depth 1 --no-filter origin +replays:refs/remotes/origin/replays` (seconds). `moments.py`
  and the gates need only Python; `cases.py` numpy and scikit-learn; the win model `interpret-core==0.7.8` and main's
  cache (`cache.py sync pull`). On 2 cores, 7 GB: the development set 5 minutes (`moments.py all <file> --dev --jobs
  2`); a full run 84 (`tools/golden/families.sh run <work dir> <out dir> <main's review key>`; `cases.py winchance`
  apart), the machine to itself. `PYTHONDONTWRITEBYTECODE=1`; never edit an engine file while a run is going: take
  the "before" from another worktree at the old commit. After a change: `tools/golden/review.py score <file> --key
  <main>/data/model/review_key.json`, then `tools/golden/compare.py <before> <after>` (or `digest.py check`). The
  view's rows: `review.py execution <file> <main>/data/model/execution_rows.json 51683de9 d06ef3c7 c19f13e3`. Site
  check: `python3 -m http.server`, then playwright with `/usr/bin/google-chrome`. A run on GitHub: a chat cannot
  fetch its artifact; read the job's log (`gh run view <id> --log --job <job id>`).

## Cautions
- Never print or decode a sealed field in a chat. Don't merge `bundle-4` piecemeal (R-322). The branch's own
  `CLAUDE.md` and `docs/` are old copies: main's are kept up to date. `data/skills.json` is never edited by hand.
  `data/model/interrupt_worth.json` (branch) and `docs/EXECUTION.md`'s lists are one list: change both. Another chat
  may push to `bundle-4` or to main: fetch before every push. Say how many plays a fault's fix would move.
