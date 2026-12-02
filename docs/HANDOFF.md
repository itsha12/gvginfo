# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
He has put off items 1 to 3 (1 December). Items 4 and 5 are from the audit of the win model (2 December).
- **1. Isle of Meditation's top obelisk is capped far more often than the 2 in 80 he was given:** 84 caps in 61
  of 130 counted matches by his definition, 46 in the first minute. To look at: chic v True, chic's Warrior at 0:28,
  https://gvg.report/report/041fd700-c4ee-5bee-a248-27631dfc2c04#map; mddl v hold, hold at 0:31,
  https://gvg.report/report/10bc4cdc-245a-54f2-a51b-b4312437bf06#map. Are these caps? (a) Yes: "one line a cap"
  (R-937) gets a second look (recommended); (b) no: he says what they are and the reading is rebuilt.
- **2. His marks on round 1's five reports** (R-938). The worked examples, Time X and Time Y stay HELD until the
  price is decided (R-946, R-963); the 60 s flag figures are not used at all (R-967).
- **3. A look at round 2's team report** on the site: Men v RACK 0:57 to 3:53, One v Crew 4:21 (OPUS.md).
- **4. May the strength gap count for less as the game shows otherwise?** He ruled that strength sets the starting
  level and is never a reason the chance moved (R-946). The audit's largest fault: a team 100+ points stronger that
  is behind on two or more of players alive, knights, archers, morale and the stand wins far less than both prices
  say: said 53, won 44 in minutes 0 to 10; said 40, won 23 in 10 to 20; said 37, won 17.5 from minute 20 (62
  matches). Level on the field the stronger team is priced right. Men v Crew, Men 505 stronger, 170 morale behind
  and the stand lost from 12:25: said 54% on average to 24:50, lost;
  https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map. (a) Yes: the weight of strength falls as the
  clock runs and the field speaks, the starting level stays as it is, and a report names the field as the reason,
  never strength (recommended; built as two candidates); (b) no: strength stays one constant and the fault stays.
- **5. The run of the candidates, now 19 for 7 (190 fits for 70; its machine time is not measured).** The audit
  added twelve (notes 45, "The audit"). (a) All 19 in one run, then the price is switched once (recommended);
  (b) the six largest first (strength twice, the tiebreak, the monks' energy, the boost's gain, all together).
- **His remark, kept:** "I feel like the co-ordination in Code since our change has been lacking."

## How to read this
Rewritten each session; under 80 lines and about 6,000 characters below the starter block. Then `docs/WORKFLOW.md`,
and only the notes named beside the item you take up. Plan `docs/PLAN.md`; rulings `docs/RULINGS.md` (search it).

## State (2026-12-02; rulings to R-969, SO THE NEXT RULING IS R-970)
- **The price review (R-946, R-963 to R-968; notes `docs/engine_notes/45-price-review.md`), on `reading-price`:**
  the audit is done. Eight faults (strength at full weight when the field says otherwise; the tiebreak in the last
  minute; the monks' energy missing; a boost by what it adds; a team held in its base; counts that flicker; step
  curves; a full pit), each with a candidate built and tested as code only: 13 new columns of the win model's
  table, 19 variants (`model.py candidates`), 4 new checks (`model.py checks`). No fit of record; no play moved.
  As it stands the win model beats the stand-in held out (log loss 0.3487 against 0.3604, clear, not by much).
- R-969: a cap with no player is given a team, built with round 2's Phase B.
- `round2-reading` (engine a0dad23; notes `docs/engine_notes/44-round-2.md`): round 2's steps 0 and 1. 323 Classic
  rows pass. Round 1's Train batch: run 46674645824, main 520e408. Nothing is running.

## Next
1. **Reading, the candidates' run (a checkpoint, at his word, items 4 and 5):** on `reading-price`, a Train
   batch's prepare job, then `model.py candidates /tmp/cand --price "the stand-in=<series>"`; read its table and
   checks (notes 45: what is kept); one fit of the kept together; show him the price, switch at his word.
2. **Reading, round 2's Phase B on `round2-reading`** (notes 44 round 2): 2, 3, 12, 13b, 4, 5, 13a, 7, 8, 10
   with 9, 6, 11, the rest of 13; with it the cap with no player (R-969).
3. **Sentences (`round2-sentences`):** a flag call read at the end of its exchange (R-967); like spots level at
   the start (notes 45); R-962's form; Time X, Time Y and the examples again once the price is decided.
4. **Opus:** at the checkpoint the grid's count and a first ledger (R-958); 3.8's specification; the team report
   (`round2-team-report` 5d7630c) merged.
5. **After his marks:** `data/model/report_marks.json` into the review key; cards and rows once, in round 3.

## Decided by Claude this round (his to overrule)
- The audit: "behind on the field" is behind on two or more of five edges; the tiebreak's input is the Lord damage
  lead over the seconds left; the monks' energy is the mean of the living backline monks (energy.py's scale); a
  smoothed count is the middle of three readings; a candidate is kept if it beats "as it is" clear of nought or
  mends its check without losing.
- The price review: the held-out test is log loss on the same readings every 15 s; moves are read over 10 s.
- Earlier ones (R-966 to R-968, notes 44 round 2, the team report): the handoff of main 8171ecc.

## For Opus (Fable never edits `docs/OPUS.md`)
- **A workflow for the candidates' run:** from a chosen branch, the Train batch's prepare job (tables, fight state;
  no batch added, nothing committed), then `python3 model.py candidates /tmp/cand --price "the stand-in=<file>"`
  (the series on `winmodel-series`), `--only` as an input; output and `/tmp/cand` kept as an artifact. 190 fits.
- If `down_usual_diff_s` is kept: `features.py time-down` before the tables at each Train batch. R-958.

## Cautions
- Never print or decode a sealed field. No engine change on main piecemeal (R-898); a chat changes only its lane's
  files (R-900). Fetch before every push. Say how many plays a fault's fix would move.
