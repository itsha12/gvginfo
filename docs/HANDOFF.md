# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
- **1. The price of a position (R-946, R-980): WAITING ON RUN 46888539663, the last; then his word to switch.**
  Nothing for him to decide until it is read. His word (R-980) set the run: the base (the four with the tiebreak
  reached: log loss 0.3448 whole, 0.3461 to 26:00, 0.2614 in the last two minutes) as the line, and four options.
  Narrow: the base with the tiebreak on aggressiveness (what decides 28:00) and a boost that cannot be stopped.
  Mid: narrow with the main fight on the enemy half, counts smoothed, NPCs killed late, aggressiveness and the
  Lord's health. Wide: mid with an enemy dead with no res left and a dead monk. Wide blended with the stand-in
  (his question; the weight chosen on nine groups of matches, scored on the tenth). The rule, set before the run:
  the switch goes to the widest that is not worse than the base clear of nought, whole and to 26:00, and keeps
  narrow's last two minutes; the blend is taken only if it clears the same rule, since it makes every figure
  two-part. When the run is read the result and the price the rule names are put to him here, in full.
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

## State (2026-12-02; rulings to R-980, SO THE NEXT RULING IS R-981)
- **The price review (notes `docs/engine_notes/45-price-review.md`, "The fifth set"), on `reading-price`
  (2b0eef3 the code):** four runs read; the fifth set built (R-980: narrow, mid, wide, wide blended with the
  stand-in; `model._FIFTH`, `model._blend`), tested as code; run 46888539663 started, not read. 59 candidates, none
  discarded (R-974). No price switched, no play moved.
- R-969: a cap with no player is given a team (Phase B). R-970: the obelisk's caps are caps, read 2 to 3 s early.
  R-971: no vine seed in the win model. R-972: strength counts for less as the clock runs. R-973: all 22 in one run.
- `round2-reading` (engine a0dad23; notes `docs/engine_notes/44-round-2.md`): round 2's steps 0 and 1. 323 Classic
  rows pass. Round 1's Train batch: run 46674645824, main 520e408.

## Next
1. **Reading, at the coordinator's go: read run 46888539663** (notes 45, "The fifth set": by stage with the split
   at 26:00, each option paired by match against the base, R-980's rule applied, the blend set against the wide
   set shrunk by the same weight); put the price the rule names to him. **Then the switch, once:** the fit of
   record on a Train batch, the win model mirrored as the price in the plays, the plays compared with the run
   before (how many move is said first).
2. **Reading, round 2's Phase B on `round2-reading`** (notes 44 round 2): 2, 3, 12, 13b, 4, 5, 13a, 7, 8, 10
   with 9, 6, 11, the rest of 13; the cap with no player (R-969); the obelisk cap's second (R-970).
3. **Sentences (`round2-sentences`):** a flag call read at the end of its exchange (R-967); like spots level at
   the start (notes 45); R-962's form; Time X, Time Y and the examples again once the price is switched.
4. **Opus:** at the checkpoint the grid's count and a first ledger (R-958); 3.8's specification.
5. **After his marks:** `data/model/report_marks.json` into the review key; cards and rows once, in round 3.

## Decided by Claude this round (his to overrule)
- The fifth set (notes 45): the blend's weight is one figure for the whole match, on a grid of 0.01; the sets' names;
  "as it is" is not fitted again; the blend is also read against the wide set shrunk by the same weight.
- The third set (notes 45): the 30 s window on the monks; a knock-down 4 s apart; pinned over 180 s at 60 points;
  the tiebreak's marks (0.1 to 2) and the fit's given steps; the clock in two-minute steps as a candidate of its own.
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
