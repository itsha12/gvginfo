# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
- **1. Isle of Meditation's top obelisk is capped far more often than the 2 in 80 he was given.** By his definition
  (a flag put down at the obelisk, a new flag at the spawn, no pickup between) the engine reads 84 caps in 61 of 130
  counted matches, 46 in the first minute; in 82 the flag is back at its spawn the second it is put down (his two
  took 4 to 6 s). To look at: chic v True, chic's Warrior at 0:28,
  https://gvg.report/report/041fd700-c4ee-5bee-a248-27631dfc2c04#map; mddl v hold, hold at 0:31,
  https://gvg.report/report/10bc4cdc-245a-54f2-a51b-b4312437bf06#map. Are these caps? (a) Yes: then "one line a
  cap" (R-937) may deserve a second look (recommended to check); (b) no: he says what they are and the reading of a
  cap there is rebuilt. Nothing is built for the obelisk until he says.
- **2. Is hold v RACK 3:04 a RACK double run, as he amended Men v RACK 0:51 to be?**
  https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map: hold caps at 2:16; RACK's Air Ele 2 leaves
  the stand at 2:28 and waits just outside his flag spawn from 2:42; RACK caps at 2:50; he takes the next flag at
  2:54. He graded the row correct as "RACK single run (Air Ele 2)", told from 3:04. (a) Amend it: a RACK double run
  told from 2:28 (recommended: R-472, R-485); (b) a single run, and he says what differs from Men v RACK. It is the
  one thing the second-runner fix now waits on.
- **3. Should his removal at 2:11 in Men v RACK read late?**
  https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map: the Cripple on RACK's runner came off 4.9 s
  after the first chance, 133% slower than the usual 2.1 s; the 8 Monk protted the Dervish twice first. He had
  called it quick; by his own rule (R-941: over 3.15 s) it is late. (a) Late, as built (recommended); (b) not late:
  a monk busy protting is an excuse, which would be a new part of the reading.
- **4. Do the split spots get read again, and in which round?** The two prices side by side (run 46704346309;
  `docs/opus/prices-compared-2026-12-01.md`): stand-in 18 better, 28 no clear difference, 4 worse, 10 too few; win
  model 10, 41, 4, 5. The stand-in's four "worse" are all split spots and three are no clear difference on the win
  model. (a) Read again in round 2; (b) in round 3 with his model (recommended: the price is under review, R-946);
  (c) left.
- **5. Still with him:** his marks on round 1's five reports (R-938: MBP v Crew b2611ae9, BcS v Book 773967ee, chic
  v cope dc54df8d, One v ohno 1036f735, One v Crew cd45824c); the grid's question (2), what happened at five moves
  of the chance of winning no moment covers (One v Crew 1:00, 10:30, 11:20; One v ohno 5:30 to 6:10, 10:00 to
  10:40; `docs/opus/round1-checkpoint.md`); the worked examples, one for each kind of moment, and Time X's figures,
  which the Sentences session puts to him (R-950, R-943); Fable's review of the plan against his model
  (`docs/pending/plan-review-2026-12-01.md`), which the coordinator puts to him.

## How to read this
Rewritten each session; under 80 lines and about 6,000 characters below the starter block. Then `docs/WORKFLOW.md`,
and only the notes named beside the item you take up. Plan `docs/PLAN.md`; rulings `docs/RULINGS.md` (search it).

## State (2026-12-01, evening; rulings to R-952, SO THE NEXT RULING IS R-953)
- **His model of the match report is filed (R-943 to R-952; DEFINITIONS, "The match report's model").** Time X and
  Time Y are measured for each kind; a decision says its result against the usual result of the same call, then
  either team's faults; the price is reviewed (the stand-in stays until he sees the checks). R-951 settles R-942.
- **`round2-reading` 6cd2300 (engine fa3aca7; notes `docs/engine_notes/44-round-2.md`):** round 2's steps 0 and 1,
  R-941 and R-942, the flag lead read with the cap of its own second. 323 Classic rows pass.
- **`round2-second-runner` a0dad23, held:** rebuilt so that a stop is passed over only where the walk before it
  left the field. Men v hold 10:12 passes; f1-45cf-4's open check holds. Fails: hold v RACK 3:04 (Open, 2) and the
  old auto check of f1-45cf-4, retired when it lands. 140 plays move in 20 of 82 matches (86 changed, 31 gone, 23 new).
- Round 1's Train batch landed (run 46674645824, main 520e408): 1,015 matches, 58,719 plays. Nothing is running.

## Next
1. **Reading, round 2's Phase B on `round2-reading`** (notes 44 round 2): step 2, the main fight of 6 v 6 or fewer
   while a split is out (R-914); step 3, the runner pushed; then 4 to 12; step 0's setup tables (steps 7, 8).
2. **Reading, the checks R-952 added (stored data, no play moved; not started):** the price (calibration by stage
   and strength gap, lag, missing inputs: R-946); whether the faults found explain the gap for each kind of moment,
   with a few of the largest moments with no fault found for him at each checkpoint (R-947).
3. **Reading, on his answer to Open 2:** (a) amend the row in main's review key, retire f1-45cf-4's auto check,
   land `round2-second-runner` on `round2-reading`; (b) rebuild again with his difference as the test.
4. **Sentences (`round2-sentences`):** Time X (`cases.py times`) to him before any card; the worked examples
   (R-950); round 2's words. For Sentences and Report: `flag_saves` rows have `side` "count", `late`, `slower_pct`.
5. **Opus:** the grid's count at the checkpoint; 3.8's specification (the obelisk part waits, R-937); the team report.
6. **After his marks:** `data/model/report_marks.json` into the review key; the cards and rows written again once
   he is told how many of his 61 marked cards change. Round 3's list (his model, R-952) once the examples are approved.

## Decided by Claude this round (his to overrule)
- Reading (notes 44 round 2): four of the data checks stop a run; each skill at the runner is its own chance; a bow
  attack lands inside 2.5 s; the usual wait of R-941 is one figure, read again at the checkpoint; a second runner
  "left the field" where the walk read back to starts outside his own base and pit.
- Opus: the advice list's "not enough matches" = under 30 cases a side, or a range over 8 points.

## For Opus (Fable never edits `docs/OPUS.md`)
- R-943 to R-952 change what a report is to say from round 3 (`docs/PLAN.md`, 8); nothing to build yet.

## Cautions
- Never print or decode a sealed field. No engine change on main piecemeal (R-898); a chat changes only its lane's
  files (R-900). Fetch before every push. Say how many plays a fault's fix would move.
