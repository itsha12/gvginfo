# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
- **Reading, 1: the top obelisk of Isle of Meditation is capped far more often than the 2 in 80 he was given.** By
  his own definition (a flag put down at the obelisk and a new flag at the spawn, no pickup between) the engine
  reads 84 caps in 61 of the 130 counted matches there, 46 in the first minute (most at 0:27 to 0:40); in 82 the
  flag is back at its spawn the second it is put down (his two took 4 to 6 s). To look at: chic v True, chic's
  Warrior at 0:28, https://gvg.report/report/041fd700-c4ee-5bee-a248-27631dfc2c04#map; mddl v hold, hold at 0:31,
  https://gvg.report/report/10bc4cdc-245a-54f2-a51b-b4312437bf06#map. Are these caps? (a) Yes: capped in nearly half
  the games, and "one line a cap" (R-937) may deserve a second look (recommended to check); (b) no: he says what
  they are, and the reading of a cap there is rebuilt. Nothing is built for the obelisk until he says.
- **Reading, 2: on a flag run, whose fault is a snare or a knockdown that was not interrupted?** Filed as R-942
  ("the snares/kds are runner's fault, but the other should be a count"); the spells are a count now. Of the 120
  snares and knockdowns that landed on a runner with an interrupt ready (development set), the runner's own was
  ready in 56; in 64 only a team mate's was (Men v RACK 3:29, https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map:
  Pin Down on RACK's Mes/A, his Complicate recharging, the Stand Mes's Complicate in range). (a) The runner's
  team's fault either way, the row naming who had the interrupt (as built; recommended); (b) a fault only where the
  runner's own was ready, a team mate's a count; (c) each player's own fault, said apart. For him to know: by R-941
  (late is over 3.15 s) the removal he called quick at 2:11 is late (4.9 s, 133% slower); his word if it should not be.
- **Reading, 3: is hold v RACK 3:04 a RACK double run, as he amended Men v RACK 0:51 to be?**
  https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map: hold caps at 2:16; RACK's Air Ele 2 leaves
  the stand at 2:28 and waits just outside his flag spawn from 2:42; RACK caps at 2:50; he takes the next flag at
  2:54. He graded the row Classic, correct as "RACK single run (Air Ele 2)", told from hold's cap at 3:04: the shape
  of Men v RACK 0:51, a second player back before his team's cap. (a) Amend it: a RACK double run told from 2:28
  (recommended: R-472, R-485); (b) a single run, and he says what differs. The second-runner fix waits on this.
- **Waits on him:** his marks on round 1's five reports (R-938: MBP v Crew b2611ae9, BcS v Book 773967ee, chic v
  cope dc54df8d, One v ohno 1036f735, One v Crew cd45824c); the grid's question (2), which he answers later: what
  happened at five moves of the chance of winning that no moment covers (One v Crew 1:00, 10:30, 11:20; One v ohno
  5:30 to 6:10 and 10:00 to 10:40; detail in `docs/opus/round1-checkpoint.md`).
- **The two prices side by side (his yes, 1 December; run 46704346309; `docs/opus/prices-compared-2026-12-01.md`):**
  stand-in 18 better, 28 no clear difference, 4 worse, 10 too few; win model 10, 41, 4, 5. Of the stand-in's four
  "worse" (all split spots) three are no clear difference on the win model; a three-player split answered by one
  defender at 90 s is worse on both. New "worse" on the win model only: collapsing on their split while down (60 s),
  run again read 30 s after our cap (60 s), the opening's split from the gates (8:00). By R-858/R-894 the stand-in
  stays (the win model's tests are not "no worse"). Waits on him: whether the round reads the split spots again.
- Python 3.12.10 is on this computer (his yes), the packages in the Reading worktree's `.venv`. A fix of memory or
  time alone that moves no play may be merged and a batch run again without asking (`docs/WORKFLOW.md`).
- **His model of the match report (discussion with Fable, 1 December): `docs/pending/advice-times-2026-12-01.md`,
  his words, for Reading to file as rulings (from R-943), then delete that file.** It overtakes the advice-times
  question. Each kind of decision has its own "Time X" (and a death a "Time Y"); the report says "You made decision
  Y; it resulted in -15% WR; teams in similar situations making decision Y usually resulted in +10% WR", then lists
  either team's faults; a ledger gives every win point once; like spots get measured weights and a distance limit;
  the price is reviewed with the win model as candidate (amends R-904, nothing switched before the checks are shown
  to him). Which round each part goes to waits on him (coordinator asked). Branches: 13 deleted (1 December).

## How to read this
Rewritten each session; under 80 lines below the starter block. Read this, then `docs/WORKFLOW.md` if unsure whose a
job is, then only the notes named beside the item you take up. Plan `docs/PLAN.md`; rulings `docs/RULINGS.md` (search it).

## State (2026-12-01, afternoon; rulings to R-942, SO THE NEXT RULING IS R-943)
- **`round2-reading` (engine fa3aca7; notes `docs/engine_notes/44-round-2.md`):** round 2's steps 0 and 1 (the checks
  of the data, the lists file, saving a flag run, `execution.flag_saves`) with R-941 and R-942 (33 of 111 removals
  late, 613 spells a count), and the flag lead beside a position read with the cap of its own second (291 of 6,933
  development plays move, in the lead alone). 323 Classic rows pass; round 2's trial is a "new readings" one. **Not
  landed:** the second runner, `round2-second-runner` 5786a28 (two Classic rows fail; 179 plays as built).
- **Round 1's Train batch landed** (run 46674645824, main 520e408): 1,015 matches read, 58,719 plays, gate passed;
  the win model 85% on unseen matches against 77% for strength alone. Nothing is running.
- The workflow "Read fetched matches" (R-934) runs before any batch that takes matches in. Main's Flag advice cards
  and Execution rows are not written again until he is told how many of his 61 marked cards change (Next, 4).

## Next
1. **Round 1's checkpoint:** Opus's part is done; his marks on the five reports and his answers wait.
2. **Reading: round 2's Phase B goes on, `round2-reading`** (a fresh session; the engine runs on this computer,
   notes 44 round 2, first part): step 2, the main fight of 6 v 6 or fewer while a split is out (R-914); step 3,
   the runner pushed (3.2, groups 1 and 4, and a prot ahead of a burst no kill attempt holds); then 4 to 12.
   Still Reading's: the second runner (`round2-second-runner`, never merged as it is: rebuild it so that a player
   moving about in his own base is no runner going back, Men v hold 10:12; then Open, Reading 3); step 0's setup
   tables, weapon sets and Mind skills (steps 7, 8); 3.8 against the data. For Sentences and Report: `flag_saves`'
   rows (`docs/engine_notes/44-round-2-flag-saves-sample.json`): a new `side`, "count"; `late`, `slower_pct`.
3. **Opus:** the grid's count at the checkpoint; 3.8's specification (the obelisk part waits, R-937); the team report.
4. **After his marks:** `data/model/report_marks.json` into the review key; the cards and rows written again.
5. **Sentences:** `cases.py timex` on `round2-sentences` (Time X by kind, notes 22 last item): figures put to him; the worked examples, one a kind of moment, wait on his corrections; round 2's words.

## Decided by Claude this round (his to overrule)
- Reading (in full: notes 44 round 2): four of the checks stop a run; a snare or knockdown not interrupted is a
  fault only where it landed; each skill at the runner is its own chance; a bow attack lands inside 2.5 s; the
  usual wait of R-941 is one figure for every match, read again at the checkpoint; the second-runner fix is held.
- Opus: the advice list (`knowledge/advice.md`, Model tab): "not enough matches" = under 30 cases a side, or a range over 8 points
  needing 3x today's matches to call; rewritten by Train batch's finish job. Earlier: export workflow on main; notes 38; spec, 7.

## For Opus (Fable never edits `docs/OPUS.md`)
- Nothing waiting (Opus's work of 1 December is in the commits and CHANGELOG).

## Cautions
- Never print or decode a sealed field. No engine change on main piecemeal (R-898); a chat changes only its lane's
  files (R-900). Fetch before every push. Say how many plays a fault's fix would move.
