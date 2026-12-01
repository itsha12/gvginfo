# GvG Info: handoff

Rewritten each session; under 80 lines and about 6,000 characters. `CLAUDE.md` is loaded already: read this, then
`docs/WORKFLOW.md` if unsure whose a job is, then only the section of `docs/ENGINE_NOTES.md` named beside the item
you take up. Plan `docs/PLAN.md` (12: the coverage grid), rulings `docs/RULINGS.md` (search it), definitions
`docs/DEFINITIONS.md`, history `docs/CHANGELOG.md`, execution `docs/EXECUTION.md`.

## State (2026-12-01, 07:20; rulings to R-934, SO THE NEXT RULING IS R-935)
- **Round 1 and its fixes are on main.** `round1-fix` is merged (e0482c8) with its trial's digest and report files
  (0b7471b). The trial (46575105957, "new readings"): 524 matches, 30,997 plays; plays and moments moved in Crew v BcS
  3ee18c0c and chic v aloo bad498e0 and in no other match (their footman's death is now its team's); 323 Classic
  rows, 15 truths. What the first batch died on and how each was fixed: notes 38, 42 and 44, last items.
- **THE THIRD TRAIN BATCH, 46644371210, IS RUNNING** (started 07:15 on main 625d890, `add_batch` = yes, at his word;
  80 minutes or more). Never queue a second. The coordinator watches it; its result is read from GitHub.
- **The second batch, 46577496690, failed and committed nothing** (`counted.json` is as it was, 524): its `prepare`
  job's machine was lost after 58 minutes in "Held-out models and fight-state predictions", its log with it.
  Everything that reads matches passed on 1,015 matches: plays and moments of the 524 old matches differ in 0;
  execution records moved in 386 (R-926); 323 Classic rows; 15 truths; every report ran; digest of 58,719 plays.
- **The fix for its likely cause is merged** (`batch-prepare-memory`, main 625d890; notes 38, last item): the cause
  is read from the code, not proven. Every process of `prepare` held every trained match's win-model table (475
  trained matches then, about 1,113 now, 16 GB); now one table at a time, the same rows, so no play moves. A memory
  watch beside `prepare`, `part` and `finish` ends a starving step with its log kept. The batch is its first
  test (no Python on his machine); `part` and `finish` have never run at this size.
- **The read of fetched matches (R-934) is on main** (fd5ade6; workflow "Read fetched matches",
  `tools/golden/readcheck.py`; notes 38): all 491 new matches read clean on the merged engine (46575386468). Run
  it before any batch that takes matches in: `gh workflow run "Read fetched matches" --ref main -R itsha12/gvginfo`.
- **Not written again: main's Flag advice cards and Execution rows** (45 of his 61 marked cards would ask to be
  marked again). They are written from the Train batch's plays, said to him first (Next, 4).
- **Round 2 (R-908 to R-924, R-928 to R-932):** specification `docs/opus/execution-round2-draft.md`; grid PLAN 12.

## Next
1. **Read the batch 46644371210 from GitHub when it ends** (one session only, at the coordinator's word). Passed:
   `counted.json` at 1,015, the gate's lines (plays of the 524 old matches differ in 0), then the checkpoint work
   below. Failed: say it as failed; the memory watch's lines in the failed step's log say what starved.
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
- Nothing waits on him while the batch runs. If it fails again: whether to take the batch in with the families
  alone and leave the win model's report for later (the match report needs only the families' plays).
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
- The batch 46644371210 is running (State): its run report is yours when it lands.
- The base res clock's line (R-907) goes to him with the batch's report. The grid's count at the checkpoint is
  still to be written (a script outside `tools/replay_analysis/`).

## Cautions
- Never print or decode a sealed field. No engine change on main piecemeal (R-898); a chat changes only its lane's
  files (R-900). Fetch before every push. Say how many plays a fault's fix would move.
- A batch moves the usual rank: after one, a death's line "at the usual rank" reads at the new rank in every match.
