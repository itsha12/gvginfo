# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. `CLAUDE.md` is loaded already: read this, then only the section of
`docs/ENGINE_NOTES.md` named beside the item you take up. The plan is `docs/REDESIGN.md`, the definitions
`docs/DEFINITIONS.md`, the rulings `docs/RULINGS.md` (search it), the history `docs/CHANGELOG.md`. For execution work
read `docs/EXECUTION.md` first: the catalogue of every why, its rules, and the order of work.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> check out `bundle-4` in a second worktree, then carry on with "Next".
> (If the clone leaves `bundle-4` untracked: `git fetch --depth=50 origin bundle-4:refs/remotes/origin/bundle-4`.)

## State (2026-11-28, night: rulings to R-858; nothing running; `bundle-4` f563834, main as pushed)
- Main's engine is unchanged (SPEC.md). Bundle 4 (redesign step 2, stages D and E) is on `bundle-4` and lands in one
  piece, then one rebuild (R-322). 658 replays stored, each with its file beside it; 564 count (R-477); 506 trained, of
  which the new code fits on 471 (the 35 henchman games among them are out, R-477). Baseline (R-491):
  `baseline-2026-11-15`. Thirteen games graded (set f1); R-570 holds. No workflow is running. The readings, main's
  flag cards and `execution_rows.json` are those of 04310c3 (ENGINE_NOTES sections 44 and 22, last items).
- Fable's part of the close is built and tried (R-855; `bundle-4` f563834; ENGINE_NOTES section 37, last item):
  `tools/golden/families.sh` (the families job's commands, for the workflow and a chat); in `train-batch.yml` the jobs
  `families` and `families_model`, the win model's series and the `trial` input; the learning report's section "The
  new families beside the old kinds"; `cases.py --prices model`. No reading moved (same measurement key, every report
  byte for byte the same). Run in the chat (84 minutes): 564 matches, no errors, 33,106 plays, 323 Classic rows pass,
  15 truths hold, the digest the same, the seventeen report files those of 130e76f.
- The families' sixty held-out tests on the stand-in: 14 better, 32 no clear difference, 14 too few. On the win
  model's prices from main's old models (plumbing only, nothing kept): 8 better, 33 no clear difference, 4 worse, 15.

## Next (the close goes on; no reading changes: R-322)
1. He starts the trial (R-857): GitHub, Actions, "Train batch", "Run workflow"; "Use workflow from" = `bundle-4`;
   "Trial" = yes. About an hour; nothing is fetched or committed. Then a chat reads it (Opus can: the run's summary
   and the artifact `families`): every gate, the digest on GitHub's machine, which report files differ from the
   branch's, how long. A digest or a report that differs there is Fable's to look into before the merge.
2. Opus's part can begin now (R-855; he was told 2026-11-28, night): SPEC and METHODS drafted, the readability test.
3. Fable, before the merge (a short chat): keep the Train batch from bringing back the pages Opus took off main
   (OPUS.md "For Fable": written by `behaviour.py` with an index line, `causal_map.py`, `discover.py`,
   `learnednodes.py`, `learning.py`, `model.py`, `values.py`; `modelpage.py`'s page and index line stay), at the
   workflow's finish step so that no engine file moves; and the one review of Opus's exporter (branch `match-report`).
4. His list of R-398 (items 1, 2, 3's remainder, 6, 7, 8, 10; from `docs/opus/pre-training-drafts.md`), his word on
   each. The merge only at his explicit word; then one Train batch (he starts it, `add_batch` no, `trial` no): hours.
5. The rebuild read with him: the section side by side, the old kinds on 471 matches against "before" on 506 (say so),
   which prices are kept (R-858). Then the old kinds retired (`decisions.py`, `usual.py`, `advice.py`, `tq.py`, their
   parts of `learning.py` and the workflow, R-398 item 3's files, the prices not kept); the cards again if they moved.

## Open for Denning
0. Held at his word (R-554): the cards for a flag in hand (R-553 to build) and a double run from the sender's side.
1. Run again shows a gain on unseen matches (+2.0 at 90 s, +3.3 at 180 s): noted as a reading (R-856); to set out
   to him spot by spot (`cases.py test`, sections 5 and 8) when he asks or at the rebuild.
2. Claude's readings in R-811 to R-817, R-822 to R-830, R-832, R-835, R-837, R-840, R-841, R-847, R-849: his to correct.
   No row for an even 6v6 and below. Wiki sync: his button before the retrain (R-765, R-398 item 6). R-673, R-576, R-575.
   Put only GvG questions to him (R-858: a pricing question went to him that was Claude's to settle).

## For Opus (Fable never edits `docs/OPUS.md`)
- The guild page scrolls sideways at phone width (390 wide, 85 px over): "Most played full lineups" (`.comp`).
- The Execution view's "How to read and mark a row" (`review.js`) is out of date (three kinds, the heaviest 2 s).
- The exporter: a death's "Enemy good play:" can now hold Shadow Shroud (`shroud_by`); a failed spike's faults can
  be of kind `let through` (`skill`, `monk`, `at`, `by`, `tried`); a flag play's clock has `before_cap`.
- Full runs: `tools/golden/families.sh run <work dir> <out dir> <main>/data/model/review_key.json` is the whole script
  now (`FAMILIES_KEEP_PLAYS=1` to take it up after a stop); `cases.py winchance` is still run apart for the exporter.
- For METHODS ("Train batch on GitHub") and SPEC: the jobs `families` and `families_model`, the `trial` input, the win
  model's series, the section of the learning report and `--prices model` are set out in ENGINE_NOTES section 37.

## Running it
- Local engine: `git fetch --depth 1 --no-filter origin +replays:refs/remotes/origin/replays` (the files beside the
  replays come with it; about 150 MB). `jobs.py`, `moments.py`, `casting.py`, the gate, the line-up and
  `confidence.py` need only Python; `cases.py` needs numpy and scikit-learn (no cache for its reports); the win model
  needs `pip install interpret-core==0.7.8` and main's cache (`cache.py sync pull`; ten fits, five minutes). On 2 cores
  and 7 GB: the development set about 7 minutes (`moments.py all <file> --dev`, 82 matches); a full run 30 with two
  workers and the machine to itself, then the gates 1, `cases.py execution` 27, `pressure` 10, each other report
  about a minute at 3.5 GB (`ladder` before `test`, R-545). Set `PYTHONDONTWRITEBYTECODE=1`; never edit an engine
  file, or `families.sh`, while a run is going (workers are started afresh and read the code again). After a change: `tools/golden/review.py score <file> --key
  <main>/data/model/review_key.json`, then `tools/golden/compare.py <before> <after>` (or `digest.py check`).
  The view's rows: `review.py execution <file> <main>/data/model/execution_rows.json 51683de9 d06ef3c7 c19f13e3`;
  one match's deaths in words: `execution.py deaths <the whole report id>`.
  Site check: `python3 -m http.server`, then playwright with `/usr/bin/google-chrome`, api.github.com mocked.

## Cautions
- Never print or decode a sealed field in a chat. Don't merge `bundle-4` piecemeal (R-322). The branch's own
  `CLAUDE.md` and `docs/` are old copies: main's are kept up to date. `data/skills.json` is never edited by hand.
- `data/model/interrupt_worth.json` (branch) and `docs/EXECUTION.md`'s lists are one list: change both. Another chat
  may push to `bundle-4` (data files only): fetch before every push there. When a fault is found, say how many plays its
  fix would move, not only how many trip the check (2026-11-28: 62 tripped, 228 moved).
