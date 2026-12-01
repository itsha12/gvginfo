# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
He has put off items 1 to 3 (1 December). Items 4 to 6 are new, from the price review (2 December).
- **1. Isle of Meditation's top obelisk is capped far more often than the 2 in 80 he was given:** 84 caps in 61
  of 130 counted matches by his definition, 46 in the first minute. To look at: chic v True, chic's Warrior at 0:28,
  https://gvg.report/report/041fd700-c4ee-5bee-a248-27631dfc2c04#map; mddl v hold, hold at 0:31,
  https://gvg.report/report/10bc4cdc-245a-54f2-a51b-b4312437bf06#map. Are these caps? (a) Yes: "one line a cap"
  (R-937) gets a second look (recommended); (b) no: he says what they are and the reading is rebuilt.
- **2. His marks on round 1's five reports** (R-938). The worked examples, Time X and Time Y stay HELD until the
  price is decided (R-946, R-963); the 60 s flag figures are not used at all (R-967).
- **3. A look at round 2's team report** on the site: Men v RACK 0:57 to 3:53, One v Crew 4:21 (OPUS.md).
- **4. The price: the checks are ready to show him (R-946).** Both prices went through the same checks on 1,009
  matches. The win model as it stands foretells who wins better than the stand-in (log loss 0.3487 against 0.3604;
  the gain's 90% range +0.0011 to +0.0217: clear, not by much), at every stage. The stand-in does not price a
  player being down (a team a man down wins 3.7 points less often than it says) nor a fight being lost (4.0); the
  win model is jumpy; both say 2 to 4 points too much for the stronger team from minute 10. (a) Fit the candidate
  changes first, then switch the price once (recommended); (b) switch to the win model, mirrored, now.
- **5. The run of the candidates (about a Train batch: every table built again, 70 fits).** Built, not fitted:
  death penalty and boosts as two inputs; a dead player's usual time down (with a teammate in reach and 110 s to
  the base res he is usually down 69 s, not 110); the fight state smoothed; a fight in a base with the base res
  near; rows after 28:00 cut. His yes starts it at a checkpoint.
- **6. A cap with no player is thrown away (the missed opening cap, at its root).** The replay records 141 of
  8,787 caps with no player (76 matches; 122 in the first five minutes, mostly both runners arriving together), and
  the engine drops them: Men v HC, HC's cap at 0:56, https://gvg.report/report/fab6db23-d17f-5f25-a3ad-21d104f56939#map.
  The fix gives the cap to the team whose runner is at the stand (or who takes the boost 120 s on); it moves flag
  plays in up to 76 matches. (a) Yes, with round 2's Phase B (recommended); (b) no.
- **His remark, kept:** "I feel like the co-ordination in Code since our change has been lacking."

## How to read this
Rewritten each session; under 80 lines and about 6,000 characters below the starter block. Then `docs/WORKFLOW.md`,
and only the notes named beside the item you take up. Plan `docs/PLAN.md`; rulings `docs/RULINGS.md` (search it).

## State (2026-12-02; rulings to R-968, SO THE NEXT RULING IS R-969)
- **The price review (R-946, R-963 to R-968; notes `docs/engine_notes/45-price-review.md`), on `reading-price`
  (9e5b823 and this handoff):** the checks are one command (`model.py checks`: the table, calibration by stage and
  strength gap, the held-out test); the stand-in is on the same 5 s grid (`model.py standin-series`; both series of
  run 46674645824 on `winmodel-series`, 087bc67); the candidates are built (`model.py candidates`, five new columns
  of the win model's table, `data/benchmarks/time_down.json`) and tested as code only. Nothing a play is built from
  changed; no fit of record was made.
- `round2-reading` (engine a0dad23; notes `docs/engine_notes/44-round-2.md`): round 2's steps 0 and 1. 323 Classic
  rows pass. Round 1's Train batch: run 46674645824, main 520e408. Nothing is running.

## Next
1. **Reading, the candidates' run (a checkpoint, at his word, item 5):** on `reading-price`, a Train batch's
   prepare job, then `model.py candidates /tmp/cand --price "the stand-in=<series>"`; read its table (notes 45);
   keep what beats "as it is" and the stand-in; show him the price (item 4), switch at his word. Then R-947's
   check and R-946's inputs not built (monks' energy, a split standing in a base, NPCs by the clock).
2. **Reading, round 2's Phase B on `round2-reading`** (notes 44 round 2): 2, 3, 12, 13b, 4, 5, 13a, 7, 8, 10
   with 9, 6, 11, the rest of 13; with it the opening cap's fix if he says yes (item 6).
3. **Sentences (`round2-sentences`):** a flag call read at the end of its exchange (R-967); like spots level at
   the start (notes 45); R-962's form; Time X, Time Y and the examples again once the price is decided.
4. **Opus:** at the checkpoint the grid's count and a first ledger (R-958); 3.8's specification; the team report
   (`round2-team-report` 5d7630c) merged.
5. **After his marks:** `data/model/report_marks.json` into the review key; cards and rows once, in round 3.

## Decided by Claude this round (his to overrule)
- The price review: the held-out test is log loss on the same readings every 15 s; moves are read over 10 s for
  both prices; a dead player's usual time down is read by the seconds to the base res and whether a living
  teammate is within casting range (res skills left are not recorded); the smoothed fight state is the middle of
  three readings; "in a base" is more than half of a main group within a base or pit.
- Earlier ones (R-966 to R-968, notes 44 round 2, the plan review, the team report): the handoff of main 8171ecc.

## For Opus (Fable never edits `docs/OPUS.md`)
- **A workflow for the candidates' run:** from a chosen branch, the Train batch's prepare job (tables, fight state;
  no batch added, nothing committed), then `python3 model.py candidates /tmp/cand --price "the stand-in=<file>"`
  (the series on `winmodel-series`); output and `/tmp/cand` kept as an artifact.
- If `down_usual_diff_s` is kept: `features.py time-down` before the tables at each Train batch. R-958.

## Cautions
- Never print or decode a sealed field. No engine change on main piecemeal (R-898); a chat changes only its lane's
  files (R-900). Fetch before every push. Say how many plays a fault's fix would move.
