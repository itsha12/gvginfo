# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
He is marking items 1 and 2 now (2 December). The obelisk, strength and the run are settled: R-970 to R-973.
- **1. His marks on round 1's five reports** (R-938), paused after part of MBP v Crew (saved, main 4e61214) until
  the report is made clearer; he marks in Key moments, grades and "read correctly", ignoring win figures. The worked
  examples, Time X and Time Y stay HELD until the price is decided (R-946, R-963); 60 s flag figures unused (R-967).
- **2. The team report: answered by his 13 points (2 December), for Reading to file (amends R-954's form):** the
  opening as the chance at 0:00 and 1:00 only, "what stood after" removed; no flag situation on split decisions; the
  base res timing only on held in base, numbers, death and base res; the best alternative only; Decision then the
  answer as the first two rows, both bold; a split: decision, the split, win chance, pit, morale, main fight; the
  trade folded into the result, saying which is on the split and which elsewhere; deaths in a window folded by
  default, counts in the title ("Deaths in this window: One 1, Crew 2"); "reaches at X"; "Mes/A is defended by
  Crew's Ritualist."; less repetition; "Crew flagging on Mes/A"; more colons ("Deaths: One 15, Crew 0"). His words:
  "It's really good, there's just a lot to read, so we want to make it as clear as possible." Built by Report
  (`report-clearer`, page) and Sentences (`cases.py` words); he marks the rest once they are on the site.
- **To come, after the candidates' run:** the price's checks shown to him, and his word to switch it (R-946).
- **His remark, kept:** "I feel like the co-ordination in Code since our change has been lacking."

## How to read this
Rewritten each session; under 80 lines and about 6,000 characters below the starter block. Then `docs/WORKFLOW.md`,
and only the notes named beside the item you take up. Plan `docs/PLAN.md`; rulings `docs/RULINGS.md` (search it).

## State (2026-12-02; rulings to R-973, SO THE NEXT RULING IS R-974)
- **The price review (R-946, R-963 to R-968; notes `docs/engine_notes/45-price-review.md`), on `reading-price`:**
  the audit is done. Nine faults (strength at full weight when the field says otherwise; the tiebreak in the last
  minute; the monks' energy missing; a boost by what it adds; a team held in its base; counts that flicker; step
  curves; a full pit; death penalty on one player), each with a candidate built and tested as code only: 18 new columns of the win model's
  table, 22 variants (`model.py candidates`), 4 new checks (`model.py checks`). No fit of record; no play moved.
  As it stands the win model beats the stand-in held out (log loss 0.3487 against 0.3604).
- R-969: a cap with no player is given a team, built with round 2's Phase B. R-970: the obelisk's caps are caps,
  read 2 to 3 s early (to find and mend in Phase B); R-937 gets its second look. R-971: no vine seed in the win
  model for now. R-972: strength counts for less as the clock runs and the field speaks. R-973: all 22 in one run.
- `round2-reading` (engine a0dad23; notes `docs/engine_notes/44-round-2.md`): round 2's steps 0 and 1. 323 Classic
  rows pass. Round 1's Train batch: run 46674645824, main 520e408. Nothing is running.

## Next
1. **The candidates' run (R-973): Opus (`opus-cand-run`) builds the workflow and starts it;** on `reading-price`, a Train
   batch's prepare job, then `model.py candidates /tmp/cand --price "the stand-in=<series>"`; read its table and
   checks (notes 45: what is kept); one fit of the kept together; show him the price, switch at his word.
2. **Reading, round 2's Phase B on `round2-reading`** (notes 44 round 2): 2, 3, 12, 13b, 4, 5, 13a, 7, 8, 10
   with 9, 6, 11, the rest of 13; with it the cap with no player (R-969) and the obelisk cap's second (R-970).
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
- Earlier ones (R-966 to R-968, notes 44 round 2): the handoff of main 8171ecc.

## For Opus (Fable never edits `docs/OPUS.md`)
- **A workflow for the candidates' run:** from a chosen branch, the Train batch's prepare job (tables, fight state;
  no batch added, nothing committed), then `python3 model.py candidates /tmp/cand --price "the stand-in=<file>"`
  (the series on `winmodel-series`), `--only` as an input; output and `/tmp/cand` kept as an artifact. 220 fits.
- If `down_usual_diff_s` is kept: `features.py time-down` before the tables at each Train batch. R-958.

## Cautions
- Never print or decode a sealed field. No engine change on main piecemeal (R-898); a chat changes only its lane's
  files (R-900). Fetch before every push. Say how many plays a fault's fix would move.
