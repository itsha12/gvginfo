# GvG Info: handoff

Rewritten each session; under 80 lines and about 6,000 characters. `CLAUDE.md` is loaded already: read this, then
`docs/WORKFLOW.md` if unsure whose a job is, then only the section of `docs/ENGINE_NOTES.md` named beside the item
you take up. Plan `docs/PLAN.md` (12: the coverage grid), rulings `docs/RULINGS.md` (search it), definitions
`docs/DEFINITIONS.md`, history `docs/CHANGELOG.md`, execution `docs/EXECUTION.md`.

## State (2026-12-01, 08:30; rulings to R-934, SO THE NEXT RULING IS R-935)
- **Round 1 and its fixes are on main.** `round1-fix` is merged (e0482c8) with its trial's digest and report files
  (0b7471b). The trial (46575105957, "new readings"): 524 matches, 30,997 plays; plays and moments moved in Crew v BcS
  3ee18c0c and chic v aloo bad498e0 and in no other match (their footman's death is now its team's); 323 Classic
  rows, 15 truths. What the first batch died on and how each was fixed: notes 38, 42 and 44, last items.
- **THE THIRD TRAIN BATCH, 46644371210, FAILED IN `prepare` AND COMMITTED NOTHING** (`counted.json` is as it was,
  524); so did the second (46577496690). Nothing is running. Everything that reads matches has passed twice on
  1,015 matches: plays and moments of the 524 old matches differ in 0; execution records moved in 386 (R-926).
- **What stopped it, read from the log the memory watch kept:** the second batch's fix held (the win model's ten
  held-out models and the calibration ran with 12 GB free). The next command built the fight-state predictions a
  second time, all six groups in one process (12.7 GB): the folder they are kept in was named by a key holding a
  win-model file that the step before writes again, so the ones the `tables` jobs had built were not found.
- **The fix is on `batch-fightstate-memory` (c0789f4), NOT MERGED, NOT RUN** (notes 38, last item): the folder's key
  without the win model's files; the build one group at a time; the deaths model's table read a match at a time;
  its seven fits in `part` handed over one by one (by the same arithmetic `part` would have stopped next). No
  row, fit or play changes. Unchecked by any run: no Python on his machine.
- **The read of fetched matches (R-934) is on main** (fd5ade6; workflow "Read fetched matches",
  `tools/golden/readcheck.py`; notes 38): all 491 new matches read clean on the merged engine (46575386468). Run
  it before any batch that takes matches in: `gh workflow run "Read fetched matches" --ref main -R itsha12/gvginfo`.
- **Not written again: main's Flag advice cards and Execution rows** (45 of his 61 marked cards would ask to be
  marked again). They are written from the Train batch's plays, said to him first (Next, 4).
- **Round 2 (R-908 to R-924, R-928 to R-932):** specification `docs/opus/execution-round2-draft.md`; grid PLAN 12.

## Next
1. **At his word only (Open for Denning, 1): merge `batch-fightstate-memory`, then one Train batch** with
   `add_batch` = yes; never queue a second. Passed: `counted.json` at 1,015 and the gate's lines, then the
   checkpoint work below. Failed: say it as failed; the memory watch's lines say what starved.
2. **Reading: round 2's Phase B on `round2-reading`**, cut from main after the batch lands, in the specification's
   order (section 6): 0, the checks of section 2 as steps of the run and each new record's shape; 1, saving a flag
   run (3.1; first test Men v RACK 45cf6756, 0:57 to 3:53, each moment as he read it); then 2 to 12. With it the two
   Reading faults from Men v RACK 0:51 (notes 38, last items: a second runner who stops short; `_state`'s stand).
   Also Reading's: the check of `other_stand` at the obelisk (R-931, end) and of 3.8 against the data (R-924).
3. **Opus, at the checkpoint:** the batch's run report; the exporter on the batch's plays; five reports for him to
   mark; the readability test; the grid's questions (1) and (2); then 3.8's specification and the team report.
4. **After his marks:** `data/model/report_marks.json` into the review key; the cards and rows written again from
   the batch's plays, the number of his marked cards that change said to him first.
5. **Sentences:** `cases.py times` is built on `round2-sentences` (d4b2dba; notes 22, last item). At the checkpoint:
   `times:times:times_cases` as a report of `tools/golden/families.sh`; the full figures and candidate times go to
   him before any card is written at them. Then round 2's words. Round 3's list: the accounts of R-932.

## Decided by Claude this round (his to overrule)
- The read of fetched matches was not run again before the third batch: the fix changes no step of it (the
  read of 46575386468 stands). It went to main before the merge (tooling outside the engine; no play moves). The
  trial's seven report files with moved figures were merged unread: every one a count of hall NPCs.
- Earlier items of round 1 and round 2's Phase A: notes 38, last item; the specification's section 7.

## Open for Denning
- **1. The third Train batch failed too, one command further on (State). Run it a fourth time?** The cause is
  found this time, not guessed, and the fix is built and unrun. (a) Recommended: merge it and run one more batch
  (80 minutes or more). (b) Take the batch in with the families alone and leave the win model's report for
  later: the match report needs only the families' plays, but that changes how the run works.
- To come to him after a batch lands: its snapshot; round 1's five reports to mark, with the grid's questions (1)
  and (2) (Opus); Opus's team report.
- R-932 put three kinds on round 3's list (the numbers moments, a team held in its base, the boost, each told as a
  decision card): his to move into round 2.
- His to overrule (R-924): the top obelisk of Isle of Meditation counted with the errands taken up now.
- His to delete (a chat cannot): the branches `bundle-4`, `match-report`, `report-prototype`, `mechanics-off`,
  `wiki-on-builds`, `baseline-2026-11-15`, `plan-report-first`, `round0-reading`, `report-marks`, `round1-reading`,
  `round1-sentences`, `round1-report`, `round1`, `round1-fix`, `batch-prepare-memory` (all merged); `batch-pressure-memory` (not merged,
  R-933); `read-check`, `read-check-main` (the read's test branches); `team-report-proto` (superseded).

## For Opus (Fable never edits `docs/OPUS.md`)
- Acted on, to clear from "For Fable": his word of 22:32 (R-932; PLAN 12's rows) and of 22:25 (R-928 to R-931).
  Not yet: the `other_stand` check and 3.8 against the data (Next, 2); `report_marks.json` (Next, 4).
- The batches 46577496690 and 46644371210 failed in `prepare` (State): the run report waits for one that lands.
- The base res clock's line (R-907) goes to him with the batch's report. The grid's count at the checkpoint is
  still to be written (a script outside `tools/replay_analysis/`).

## Cautions
- Never print or decode a sealed field. No engine change on main piecemeal (R-898); a chat changes only its lane's
  files (R-900). Fetch before every push. Say how many plays a fault's fix would move.
- A batch moves the usual rank: after one, a death's line "at the usual rank" reads at the new rank in every match.
