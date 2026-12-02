# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
- **1. The price of a position (R-946): which one the reports use.** The candidates' run is read (run 46780326317;
  notes 45). On 1,009 matches held out (log loss, lower is better): the stand-in 0.3604; the win model as it is,
  mirrored, 0.3481 (clear of the stand-in); none of the 22 changes beats "as it is" clear of nought. Nearest: death
  penalty on one player 0.3462, a health lead 0.3465, the monks' energy 0.3471. "Strength counting for less as the
  clock runs" (R-972) scores the same (0.3479) and mends the largest fault: the stronger team behind on the field is
  3, 8 and 9 points too high by stage for 9, 17 and 20, and the stronger side is priced right at every stage; it
  costs a little in the first five minutes and jumps more. All 22 together is worse than each alone. Men v Crew
  12:25 to 24:50 (https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map): Men, 574 stronger, behind
  on morale with the stand lost: as it is 54% for Men, the stand-in 46%, strength with the clock 36%; Crew won.
  Options: **(a, recommended)** one more small run (10 fits): strength with the clock with the three near inputs;
  switch to it if it beats strength with the clock alone and keeps that fault mended, else to strength with the
  clock alone; one switch either way. **(b)** Switch now to strength with the clock alone. **(c)** Switch now to
  the win model as it is, mirrored (calmest, best early, the strength fault left in). **(d)** Keep the stand-in.
  Why (a): the price is switched once and the examples, Time X and Time Y are built on it; the three inputs are
  each a real edge he named and one fit says whether they add.
- **2. The last minute.** No change mended it: a Lord damage lead of 1,000+ from 27:00 is said 82% and wins 98%;
  with fewer players alive said 59%, wins 92% (20 matches; hdm v HC 27:00, hdm said 31%, won:
  https://gvg.report/report/524ee2e7-d9a8-53fe-aa2f-2529db6eedce#map). His read, to rebuild it at its root: from
  27:00, what can still turn a match for the team behind on Lord damage, and from what minute does he play for
  the damage lead alone?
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

## State (2026-12-02; rulings to R-973, SO THE NEXT RULING IS R-974)
- **The price review (notes `docs/engine_notes/45-price-review.md`, "The candidates' run"), on `reading-price`:**
  all 22 candidates fitted and read; the table, each one's check and what the price still gets wrong are in the
  notes. No price switched, no play moved, no fit of record. Kept by the rule: strength with the clock.
- R-969: a cap with no player is given a team (Phase B). R-970: the obelisk's caps are caps, read 2 to 3 s early.
  R-971: no vine seed in the win model. R-972: strength counts for less as the clock runs. R-973: all 22 in one run.
- `round2-reading` (engine a0dad23; notes `docs/engine_notes/44-round-2.md`): round 2's steps 0 and 1. 323 Classic
  rows pass. Round 1's Train batch: run 46674645824, main 520e408.

## Next
1. **His word on item 1.** On (a): the coordinator starts "Price candidates" on `reading-price` for one new variant
   (Reading adds it to `model.VARIANTS`: strength with the clock, death penalty by player, a health lead, the
   monks' energy); Reading reads it and names the price; then the switch, once.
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
