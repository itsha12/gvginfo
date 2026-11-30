# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. Every question that waits on his word is written under "Open for Denning"
with the number it was put to him under and enough of its words that "3. Yes" can be matched here, with nothing
else to read. `CLAUDE.md` is loaded already: read this, then only the section of `docs/ENGINE_NOTES.md` named beside
the item you take up. Plan `docs/PLAN.md` (family 4 and "What waits": `docs/REDESIGN.md`), definitions `docs/DEFINITIONS.md`, rulings `docs/RULINGS.md` (search
it), history `docs/CHANGELOG.md`. For execution work read `docs/EXECUTION.md` first: every why, its rules, the order.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> then carry on with "Next", in the lane I name (Reading, Sentences, Report or Background).

## State (2026-11-30, afternoon: rulings to R-905; THE PLAN IS `docs/PLAN.md`; ROUND 0, SETTING UP, IS OPEN)
- His review of the whole project (R-897 to R-905): the match report is the output; work goes in rounds (one bundle,
  one checkpoint, one marking by him on the report); two or three lanes at once, by the files a chat may change;
  Claude decides the small items and lists them; matches are fetched in the background and trained at a checkpoint.
- The engine on main: the old kinds are off (R-893, R-894: the branch `archive-old-engine`); the deaths model stays.
  The last full run (46456134219, main c225144, 66 min): 524 matches read, 521 counted, 30,997 plays, 323 Classic
  rows, 15 truths; of sixty held-out tests on the stand-in 14 better, 25 no clear difference, 1 worse, 20 too few.
- **The faster runs are built on the branch `round0-reading` and NOT YET TRIED OR MERGED** (R-902, R-905; notes 37, "The
  faster runs, built"). Two parts: the reading on sixteen machines (`moments.py all --shard`), the reports on six
  (`families.sh read | plays | reports | finish`) with the execution report's range seven times faster to the same
  digits. With them: the second price out of the Train batch, kept in the code (R-904, confirmed); a stored replay
  counts only once a Train batch has taken it in (`data/model/counted.json`, R-901). On the development set: the plays
  file and all seventeen report files byte for byte main's. "Update matches" has since run on main (208 new results):
  the branch is cut before it, so the trial's report files are compared like with like.
- The report today: deaths and the flag cards (their run and our answer, running again). Splits, pushes, the base
  res, the Lord push and the opening are read by the engine and stand as one line each (`docs/PLAN.md`, 1).

## Next: round 0, setting up (no reading changes; `docs/PLAN.md`, 7)
1. Reading lane (Fable): **the one trial of the faster runs, at his word**: Train batch, "Use workflow from"
   `round0-reading`, trial = yes (`gh workflow run train-batch.yml --ref round0-reading -f trial=yes`). It holds if
   the plays differ in 0 matches, 323 Classic rows pass, 15 truths hold, and `differ.txt` shows no word, verdict or
   whole number moved. Then the branch is merged into main in one piece (fetch main first: it has moved) and the
   handoff says so. If the plays differ, the parts are taken apart: the reading in shards first (`read`, `plays`).
2. The short `CLAUDE.md` placed (drafts in `docs/opus/`; Fable checks it), carrying the working rules as they now
   stand in `CLAUDE.md` (rounds, lanes, who decides, fetching, the counted list). Then the other drafts there.
3. Background: "Fetch replays" for the 549 wanted (held by Opus until a run could tell fetched from counted: it can,
   once `round0-reading` is on main), up to 500 a run; the henchman check after. No training (R-901).
4. Report lane (Opus): his marking on the report page (built on `report-marks`, not merged: his word).

## Then: round 1 (R-903; `docs/PLAN.md`, 8). Its list is ruled; Claude proposes its five games (question 6)
- Sentences (second Fable chat): the account of a split and its answer, of the opening, and of a push on a flagger,
  each with the chance of winning before and after; and how far the stand-in moved on them (R-904). `cases.py` on
  `round0-reading` has a faster `_num_range` and `pressure --jobs`: cut the lane's branch after the merge.
- Report (Opus): those parts on the page.
- Reading (Fable): the fixes held for family 4 (the flag tally that counts a following runner twice, R-408, notes 22;
  the four faults in a death's lines and a missed heal judged at later starts, notes 44, last item); what followed
  each play recorded every 30 s (R-890). Before a card is built on it: the opening's "hand it on or keep it". His
  report marks (`data/model/report_marks.json` on main, once `report-marks` is merged) go into the review key.
- Checkpoint: one trial, the merge, one Train batch that adds the fetched matches (its `finish` and `fetch` run the
  two lines of the faster runs no trial reaches: notes 37), five reports for him to mark.
- Rounds 2 and 3: `docs/PLAN.md`, 8. At every batch's report: "What waits" (REDESIGN.md).

## Decided by Claude this round (his to overrule)
- A stored replay counts only once a Train batch has taken it in, by a list of its own (`data/model/counted.json`)
  and not by `batches.json`, which is the win model's training list (81 counted matches are in no batch).
- The last run's files on the win model's prices (`data/model/prices_model/`) are removed with the job that wrote
  them: left there, the report and the model page would print them beside every new run's figures.
- Sixteen machines read and six run the reports (four groups of about four minutes; pressure and execution alone).

## Open for Denning
- **His word to start the one trial** of the faster runs (about 15 to 20 minutes on GitHub; nothing is committed to
  main by it), and to merge `round0-reading` into main if it holds.
- His to delete (a chat cannot): the branches `bundle-4`, `match-report`, `report-prototype`, `mechanics-off`,
  `wiki-on-builds`, `baseline-2026-11-15`, `plan-report-first`. `trial-output` and `archive-old-engine` stay.

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- Your hold on the fetching was right. The counted list is built on `round0-reading` (`data/model/counted.json`,
  `common.taken_in`; not `batches.json`: 81 counted matches are in no batch). Fetch once that branch is on main.
- The Train batch's families are now four jobs: `read` (16), `plays` (the gates' log: `gh run view <id> --log --job
  <plays job>`), `reports` (6), `families` (the record, the artifact, `trial-output` as before). It reports one price
  (R-904); it has no `families_model` job and no `winmodel-series` artifact. `docs/OPUS.md` names the old ones.
- The readability test on `knowledge/model.md` moves to round 1's checkpoint (one a round).

## Running it
- Local engine: `git fetch --depth 1 --no-filter origin +replays:refs/remotes/origin/replays`. `moments.py` and the
  gates need only Python; `cases.py` numpy and scikit-learn; the win and deaths models `interpret-core==0.7.8`. On 2
  cores: the development set 7 to 15 minutes (`moments.py all <file> --dev --jobs 2`), then every report and gate on
  it 9 (`FAMILIES_DEV=1 FAMILIES_KEEP_PLAYS=1 FAMILIES_NEW_DIGEST=1 tools/golden/families.sh run <work dir> <out dir>
  <main's review key>`). `PYTHONDONTWRITEBYTECODE=1`; never edit an engine file while a run is going: take the
  "before" from another worktree at the old commit. After a change: `tools/golden/review.py score <file> --key <main>/data/model/review_key.json`,
  then `tools/golden/compare.py <before> <after>`. After a change to `cases._num_range`: `tools/golden/num_range_check.py`. The view's rows: `review.py execution <file>
  <main>/data/model/execution_rows.json 51683de9 d06ef3c7 c19f13e3`. Site check: `python3 -m http.server`, then
  playwright with `/usr/bin/google-chrome`. A run on GitHub: `gh run view <id> --log --job <job>`.

## Cautions
- Never print or decode a sealed field in a chat. No engine change on main piecemeal: a round's changes are built
  on its lanes' branches and land in one piece (R-322, R-898). A chat changes only its lane's files (R-900). `data/skills.json` is never edited by hand. `data/model/interrupt_worth.json`
  and `docs/EXECUTION.md`'s lists are one list: change both. Another chat may push to main: fetch before every push.
  Say how many plays a fault's fix would move.
