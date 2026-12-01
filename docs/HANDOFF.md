# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator starts and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
- Nothing from Reading waits on him. A fix of memory or time alone that moves no play may be merged and a batch
  run again without asking (his standing yes, `docs/WORKFLOW.md`).
- **His answers of 1 December to round 1's checkpoint (Opus's questions), for Reading to file:** (1) he marks the
  five reports as proposed, no swap: MBP v Crew b2611ae9, BcS v Book 773967ee, chic v cope dc54df8d, One v ohno
  1036f735, One v Crew cd45824c (`#/report/<id>`; times in `docs/opus/round1-checkpoint.md`); the grid's question (1)
  is answered from his marks. (4) The decision to split at all, stages 2 to 4, and Discovery on the families (both
  crossed their REDESIGN "What waits" lines with this batch) go on round 3's list, Discovery's design put to him
  before it is built. (5) The 47 matches with the base res off the clock stay in the reports until round 2's fix.
- **Waits on him:** his marks on the five; the grid's question (2), which he answers later: what happened at five
  moves of the chance of winning that no moment covers (One v Crew 1:00, 10:30, 11:20; One v ohno 5:30 to 6:10 and
  10:00 to 10:40; detail in `docs/opus/round1-checkpoint.md`).
- **Asked 1 December (Opus): the two prices side by side now?** The families are priced by the stand-in alone (R-904);
  the win model's prices were last set beside them at the rebuild (521 matches: stand-in 14 better, 1 worse; win
  model 11 better, 1 worse). R-904 runs them again "on the first big batch": this batch took in 636. Opus recommends
  one run now (GitHub, no play moves), the two shown side by side.
- Filed at his word of 1 December: R-937 (each cap of the top obelisk is one line for now, a decision later).
  Python 3.12.10 is on this computer for his account (winget), the batch's packages in the Reading worktree's `.venv`.
- Branches: 13 deleted at his word (1 December); none of the old list is left.

## How to read this
Rewritten each session; under 80 lines and about 6,000 characters below the starter block. `CLAUDE.md` is loaded already: read this, then
`docs/WORKFLOW.md` if unsure whose a job is, then only the section of `docs/ENGINE_NOTES.md` named beside the item
you take up. Plan `docs/PLAN.md` (12: the coverage grid), rulings `docs/RULINGS.md` (search it), definitions
`docs/DEFINITIONS.md`, history `docs/CHANGELOG.md`, execution `docs/EXECUTION.md`.

## State (2026-12-01, 11:30; rulings to R-937, SO THE NEXT RULING IS R-938)
- **Round 1 and its fixes are on main** (`round1-fix` e0482c8; its trial 46575105957; notes 38, 42 and 44, last items).
- **THE TRAIN BATCH LANDED: run 46674645824, main 520e408** (batch 18, `add_batch` = yes; one hour). Nothing is
  running. `counted.json` holds all 1,207 stored replays; the batches list 1,111 from the counting line (636 new,
  64 of them henchman games); 1,015 matches are read (1,012 and the three tests-only), 58,719 plays, 46,144
  moments, 77,934 execution records; the win model is trained on 1,009.
- **Its gate:** the 524 matches read before differ in 0 plays and 0 moments; 491 are new. Execution records differ
  in 386 of the 524, as expected and not failing (the usual rank of a prot and the event-layer values move with
  the matches, R-926). Classic rows 323 of 323 (every kind); truths 15 hold, 0 fail.
- **The win model's honest test** (`data/model/reports/latest.md`): 85% on unseen matches against 77% for strength
  alone (log loss 0.361 v 0.482; before the batch 0.393); even games 77% v 61%.
- **Four runs failed before it** (memory); the fixes are proven by this run (notes 38, last three items).
- **The read of fetched matches (R-934)**, workflow "Read fetched matches" (notes 38), runs before any batch that
  takes matches in: `gh workflow run "Read fetched matches" --ref main -R itsha12/gvginfo`.
- **Not written again: main's Flag advice cards and Execution rows** (45 of his 61 marked cards would ask to be
  marked again). They are written from the Train batch's plays, said to him first (Next, 4).
- **Round 2 (R-908 to R-924, R-928 to R-932):** specification `docs/opus/execution-round2-draft.md`; grid PLAN 12.

## Next
1. **The checkpoint (round 1's): Opus's part is done** (For Opus); his marks on the five reports and his answers wait.
2. **Reading: round 2's Phase B on `round2-reading`**, cut from main now the batch has landed (a fresh session), in the specification's
   order (section 6): 0, the checks of section 2 as steps of the run and each new record's shape; 1, saving a flag
   run (3.1; first test Men v RACK 45cf6756, 0:57 to 3:53, each moment as he read it); then 2 to 12. With it the two
   Reading faults from Men v RACK 0:51 (notes 38, last items: a second runner who stops short; `_state`'s stand).
   Also Reading's: the check of `other_stand` at the obelisk (R-931, end) and of 3.8 against the data (R-924).
3. **Opus:** the grid's count at the checkpoint; 3.8's specification (the obelisk part waits, R-937); the team report.
4. **After his marks:** `data/model/report_marks.json` into the review key; the cards and rows written again from
   the batch's plays, the number of his marked cards that change said to him first.
5. **Sentences:** `cases.py times` is built on `round2-sentences` (d4b2dba; notes 22, last item). At the checkpoint:
   `times:times:times_cases` as a report of `tools/golden/families.sh`; the full figures and candidate times go to
   him before any card is written at them. Then round 2's words. Round 3's list: the accounts of R-932.

## Decided by Claude this round (his to overrule)
- The read of fetched matches was not run again before the third batch: the fix changes no step of it (the
  read of 46575386468 stands). It went to main before the merge (tooling outside the engine; no play moves). The
  trial's seven report files with moved figures were merged unread: every one a count of hall NPCs.
- Opus: the workflow "Export match reports" is on main (tooling, started by hand, no play moves), run with
  the engine at the batch's finish commit 520e408 (d92859c's code; the run's own commit lacks the batch's counted list).
- Earlier items of round 1 and round 2's Phase A: notes 38, last item; the specification's section 7.

## For Opus (Fable never edits `docs/OPUS.md`)
- Done (Opus, 1 December): the batch's run report (`docs/OPUS.md`), the exporter on its plays (`reports` 2ac68aa,
  1,012 files, workflow "Export match reports"), the five reports and the grid's questions, the base res clock
  (`docs/opus/round1-checkpoint.md`), the readability test (`docs/opus/readability-2026-12-01.md`: passes with
  faults, for Reading's word pass; listed under "For Fable"). Cleared from "For Fable": his words of 22:25 and 22:32.

## Cautions
- Never print or decode a sealed field. No engine change on main piecemeal (R-898); a chat changes only its lane's
  files (R-900). Fetch before every push. Say how many plays a fault's fix would move.
- A batch moves the usual rank: after one, a death's line "at the usual rank" reads at the new rank in every match.
