# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
- **1. The price of a position (R-946, R-974): his word to switch, and to which.** The second run is read (run
  46791543745; notes 45). Log loss, lower is better: the stand-in 0.3604; the win model as it is 0.3482; strength
  with the clock 0.3479; the three inputs together (death penalty on one player, a health lead, the monks' energy)
  0.3440; the four together (those with strength with the clock) 0.3451. To 26:00: 0.3608, 0.3489, 0.3489, 0.3446,
  0.3457; in the last two minutes 0.3328, 0.2989, 0.2887, 0.3069, 0.3040. Options: **(a, recommended) the four
  together:** it beats the stand-in clear, keeps the largest fault mended (the stronger team behind on the field
  3, 8 and 9 points too high for 9, 17 and 20; the stronger side right at every stage) and gains in the first ten
  minutes; its lead over strength with the clock alone (0.0029) is not clear of nought, it jumps most (8.2% of
  steps move 8+ points in 10 s for 5.8%) and its last two minutes are worse than strength with the clock alone.
  **(b) the three inputs together:** the best score and the only one clear of "as it is", but the strength fault
  stays (against R-972). **(c) strength with the clock alone:** the strict reading of R-974's test, best from
  24:00, a little worse in the first five minutes. **(d)** keep trying before any switch. All three beat the
  stand-in clear; all still miss the tiebreak from 27:00 (said 82%, wins 98%).
- **2. The last minutes' view (R-975, R-977): his "Sure"**; built after the switch, on the round's list.
- **3. His marks on round 1's five reports** (R-938), paused after part of MBP v Crew (saved, main 4e61214) until
  the report is made clearer (Report, `report-clearer`); he marks in Key moments, grades and "read correctly",
  ignoring win figures. The worked examples, Time X and Time Y stay HELD until the price is switched (R-963); 60 s
  flag figures unused (R-967).
- **4. The team report: his 13 points (2 December; in full in main ed3dc5b's handoff, not yet a ruling: Reading
  files them, amending R-954)**, built by Report and Sentences; he marks the rest once they are on the site.
- **His remark, kept:** "I feel like the co-ordination in Code since our change has been lacking."

## How to read this
Rewritten each session; under 80 lines and about 6,000 characters below the starter block. Then `docs/WORKFLOW.md`,
and only the notes named beside the item you take up. Plan `docs/PLAN.md`; rulings `docs/RULINGS.md` (search it).

## State (2026-12-02; rulings to R-977, SO THE NEXT RULING IS R-978)
- **The price review (notes `docs/engine_notes/45-price-review.md`, "The candidates' run"), on `reading-price`:**
  all 22 candidates fitted and read; the table, each one's check and what the price still gets wrong are in the
  notes. No price switched, no play moved. Kept by the rule: strength with the clock. Nothing discarded (R-974).
- R-969: a cap with no player is given a team (Phase B). R-970: the obelisk's caps are caps, read 2 to 3 s early.
  R-971: no vine seed in the win model. R-972: strength counts for less as the clock runs. R-973: all 22 in one run.
- `round2-reading` (engine a0dad23; notes `docs/engine_notes/44-round-2.md`): round 2's steps 0 and 1. 323 Classic
  rows pass. Round 1's Train batch: run 46674645824, main 520e408.

## Next
1. **His word on item 1; then the switch, once (Reading):** the fit of record on a Train batch, the win model
   mirrored as the price in the plays, the plays compared with the run before (how many move is said first).
2. **Reading, round 2's Phase B on `round2-reading`** (notes 44 round 2): 2, 3, 12, 13b, 4, 5, 13a, 7, 8, 10
   with 9, 6, 11, the rest of 13; the cap with no player (R-969); the obelisk cap's second (R-970).
3. **Sentences (`round2-sentences`):** a flag call read at the end of its exchange (R-967); like spots level at
   the start (notes 45); R-962's form; Time X, Time Y and the examples again once the price is switched.
4. **Opus:** at the checkpoint the grid's count and a first ledger (R-958); 3.8's specification.
5. **After his marks:** `data/model/report_marks.json` into the review key; cards and rows once, in round 3.

## Decided by Claude this round (his to overrule)
- The run's reading: every candidate is read mirrored; its gain over "as it is" is taken on the same readings with
  matches drawn again (the run's table gives it over the stand-in only); "near" is a range that touches nought.
- The audit: "behind on the field" is behind on two or more of five edges; a candidate is kept if it beats "as it
  is" clear of nought or mends its check without losing.
- Earlier ones (R-966 to R-968, notes 44 round 2): the handoff of main 8171ecc.

## For Opus (Fable never edits `docs/OPUS.md`)
- The "Price candidates" workflow: wanted, the gain over "as it is" in its table (today from a scratch script) and
  the run's tables kept in the artifact (a moment's inputs cannot be read without them).

## Cautions
- Never print or decode a sealed field. No engine change on main piecemeal (R-898); a chat changes only its lane's
  files (R-900). Fetch before every push. Say how many plays a fault's fix would move.
