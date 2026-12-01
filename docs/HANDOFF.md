# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
He has put off items 1 to 3 (1 December). Nothing new waits on him from the price review.
- **1. Isle of Meditation's top obelisk is capped far more often than the 2 in 80 he was given:** 84 caps in 61
  of 130 counted matches by his definition, 46 in the first minute; in 82 the flag is back at its spawn the second
  it is put down. To look at: chic v True, chic's Warrior at 0:28,
  https://gvg.report/report/041fd700-c4ee-5bee-a248-27631dfc2c04#map; mddl v hold, hold at 0:31,
  https://gvg.report/report/10bc4cdc-245a-54f2-a51b-b4312437bf06#map. Are these caps? (a) Yes: "one line a cap"
  (R-937) gets a second look (recommended); (b) no: he says what they are and the reading is rebuilt.
- **2. His marks on round 1's five reports** (R-938: MBP v Crew b2611ae9, BcS v Book 773967ee, chic v cope
  dc54df8d, One v ohno 1036f735, One v Crew cd45824c). The worked examples and Time X and Time Y stay HELD until
  the price review is shown to him (R-946, R-963); the 60 s flag figures are not used at all (R-967).
- **3. A look at round 2's team report** on the site (main 4a183e9; the "2-minute cycles" view, not for marking):
  Men v RACK, RACK's run 0:57 to 3:53, and One v Crew 4:21; detail in OPUS.md.
- **His remark, kept:** "I feel like the co-ordination in Code since our change has been lacking." Nothing read off
  the win chance goes to him before the price review (WORKFLOW).

## How to read this
Rewritten each session; under 80 lines and about 6,000 characters below the starter block. Then `docs/WORKFLOW.md`,
and only the notes named beside the item you take up. Plan `docs/PLAN.md`; rulings `docs/RULINGS.md` (search it).

## State (2026-12-01, late night; rulings to R-968, SO THE NEXT RULING IS R-969)
- **The price review has begun (R-946, R-963 to R-968; notes `docs/engine_notes/45-price-review.md`).** One Fable
  session carries it as the Reading lane's job (branch `reading-price`). Done, on stored data, no play moved: the
  logic pass, the walks of Men v HC and hdm v Men with him, twelve checks of the win model on 1,011 matches. The win
  model over-reacts and does not lag; its two chances do not mirror (off 100 by 3+ in 8% of readings); it prices a
  death as down until the base res and takes a quick res back a point too much; a boost is rightly worth most at
  the tick (+5, +8 about even on morale) with some 2.5 points owed in the last minute; the builds' start level holds;
  NPC worth late is not shown either way. His first worked example: the runners are not down flags, its 60 s read
  is mid-exchange and its 3.3-point gap is two groups 12 points apart at the start.
- **A reading fault, not root-caused:** a cap missed in the opening (Men v HC: HC boosted at 3:00, first cap read
  at 4:36); 22 matches show a boost in the first five minutes with the stand read as nobody's.
- `round2-reading` (engine a0dad23; notes `docs/engine_notes/44-round-2.md`): round 2's steps 0 and 1, R-941,
  R-942, R-960. 323 Classic rows pass, none fails. Round 1's Train batch landed (run 46674645824, main 520e408):
  1,015 matches, 58,719 plays. The win model's series of that run is on `winmodel-series`. Nothing is running.

## Next
1. **Reading, the price review (first, R-963), on `reading-price`:** build the candidates of notes 45 "What
   follows" (death penalty and boosts as two inputs; a dead player's usual time down; the chance mirrored; the fight
   state smoothed; a fight in a base with the base res near) and put each through the checks' table and the held-out
   test against the stand-in; the same rules on the stand-in; calibration by stage and strength gap; the missed
   opening cap, to its root. Fits run at a checkpoint on GitHub, never in a chat. Then R-947's check (faults against
   the gap) and the exact-second read of R-967 if the 30 s grid is too coarse.
2. **Reading, round 2's Phase B on `round2-reading`** (notes 44 round 2), after the price review: 2, 3, 12, 13b, 4,
   5, 13a, 7, 8, 10 with 9, 6, 11, the rest of 13. Every fault row keeps its second, team and player.
3. **Sentences (`round2-sentences`):** a flag call read at the end of its exchange (R-967: the later of the two
   flags' arrival on the stored 30 s grid; the boost that follows where a runner is stopped or none is sent), and
   like spots whose two groups are level at the start (notes 45); sentences in R-962's form; Time X, Time Y and the
   worked examples again once the price is decided; round 2's words.
4. **Opus:** at the checkpoint the grid's count and a first ledger (R-958); 3.8's specification (the obelisk part
   waits, R-937); the team report (`round2-team-report` 5d7630c) merged at the checkpoint.
5. **After his marks:** `data/model/report_marks.json` into the review key. Cards and rows are written once, in
   round 3; its list (R-955) is put to him once the examples are approved.

## Decided by Claude this round (his to overrule)
- The price review: a flag call is read at the later of the two flags' arrival (R-967); no "safe boost" rule, the
  rise before a boost is read from the data (R-966); his 55/45 for Men v HC at 25:00 is a check, not a correction
  (R-968); the checks become one `model.py` command when the price is rebuilt (they ran from scratch scripts).
- Reading (notes 44 round 2): four data checks stop a run; each skill at the runner is its own chance; a bow attack
  lands inside 2.5 s; R-941's usual wait is one figure; a second runner "left the field" where the walk read back
  to starts outside his base and pit; a double run is told from the first second of the second runner's walk home.
- From the plan review (R-899): cards and rows are not written again after his marks but once, in round 3; Time Y
  is measured with Time X, on both prices; a first ledger at round 2's checkpoint; no advice list until round 3.
- Opus, the team report: one execution entry for each flag run and team; counts under Figures; no mark on decisions
  in the team view; Lord damage from the replay's own hits; monks' energy and the 28:00 score left blank.

## For Opus (Fable never edits `docs/OPUS.md`)
- R-958 (a first ledger beside the checkpoint's count). R-954 is built (Next 4).

## Cautions
- Never print or decode a sealed field. No engine change on main piecemeal (R-898); a chat changes only its lane's
  files (R-900). Fetch before every push. Say how many plays a fault's fix would move.
