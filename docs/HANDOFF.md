# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
- **1. The price is the wide set (R-981). The switch moves no play; when its fit of record lands is his to say.**
  The trial (46921147583, on `price-switch`) read every counted match again: 1,015 matches, 58,719 plays, none moved.
  It stopped at the review key on two Classic rows, neither to do with a win chance: Men v RACK 0:51
  (https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map, RACK's Mes/A goes back at 0:32) and hold v
  RACK 3:04 (https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map, RACK's Air Ele 2 goes back at
  2:28). He ruled both RACK double runs (R-960) and the key on main says so; the reading that tells them so is
  round 2's second-runner rebuild, on `round2-reading`, not on main. So every full run on main fails those two
  rows until it lands, the fit of record among them. That rebuild moves plays (on the 82 development matches,
  140 of 6,933 plays in 20 matches). Options: **(a, recommended) the fit of record lands with round 2 at its
  checkpoint**; until then the reports are built on the wide set's series from the last run (the same model,
  kept on `winmodel-series`); **(b)** the second-runner rebuild lands on main now with the price, ahead of the
  rest of round 2: a trial first says how many plays move on all 1,015 matches, and they are put to him.
- **2. The last minutes' view (R-975, R-977): his "Sure"**; built after the switch, on the round's list.
- **3. His marks on round 1's five reports** (R-938), paused after part of MBP v Crew (saved, main 4e61214) until
  the report is made clearer (Report, `report-clearer`); he marks in Key moments, grades and "read correctly",
  ignoring win figures. The worked examples, Time X and Time Y stay HELD until the switch has landed (R-963);
  60 s flag figures unused (R-967).
- **4. The team report: his 13 points are filed (R-982, amending R-954's form)**; built by Report and Sentences;
  he marks the rest once they are on the site.
- **His remark, kept:** "I feel like the co-ordination in Code since our change has been lacking."

## How to read this
Rewritten each session; under 80 lines and about 6,000 characters below the starter block. Then `docs/WORKFLOW.md`,
and only the notes named beside the item you take up. Plan `docs/PLAN.md`; rulings `docs/RULINGS.md` (search it).

## State (2026-12-02; rulings to R-982, SO THE NEXT RULING IS R-983)
- **The price (notes `docs/engine_notes/45-price-review.md`, "The trial of the switch"):** the wide set is the
  win model of record in the code (`model.RECORD`); `price-switch` (54ac24e) is main with the price's four files
  alone; its trial 46921147583 moved no play and failed two Classic rows that main's own engine fails (the key was
  amended after round 1's batch; the fix is round 2's). The wide set's series, mirrored:
  `winmodel-series` 120da00, `wide_set_mirrored_run46888539663.json.gz`. Nothing but documents is on main.
- R-969: a cap with no player is given a team (Phase B). R-970: the obelisk's caps are caps, read 2 to 3 s early.
  R-971: no vine seed in the win model. R-972: strength counts for less as the clock runs. R-973: all 22 in one run.
- `round2-reading` (engine a0dad23; notes `docs/engine_notes/44-round-2.md`): round 2's steps 0 and 1. 323 Classic
  rows pass. Round 1's Train batch: run 46674645824, main 520e408.

## Next
1. **The switch (R-981).** His word on item 1 says when `price-switch` lands and the fit of record runs (a
   Train batch, `add_batch` = no). **Sentences (`cases.py`), now, on the series of `winmodel-series`:** the
   win model's price the default, the account's parts and the win chance line told from the win model.
   **Opus:** the Train batch writes and keeps the series and runs the reports on it; the digest gains a hash of
   the per-play execution measures (they moved unseen, notes 45).
2. **Reading, round 2's Phase B on `round2-reading`** (notes 44 round 2): 2, 3, 12, 13b, 4, 5, 13a, 7, 8, 10
   with 9, 6, 11, the rest of 13; the cap with no player (R-969); the obelisk cap's second (R-970).
3. **Sentences (`round2-sentences` 9e666a7b):** his changes from MBP v Crew and his words on the two lines he
   could not read are in the words (a split off their ground says which: "already over (it ended at 9:20)" or not
   across); the five reports exported again, run 46919039794 (to be read). **For Report:** the unseen-matches
   check comes off the card (his word) and is said once at the foot for each kind: a split's last line, `foot`
   (`L(a, "foot")`: "A split of one player: checked on matches the engine had not seen: holds as advice."); flag
   cards carry none yet. **For Reading:** the opening's two rewordings at their root (`story.py`, `jobs.py`).
   Next: R-967's read; R-962's form; the times after the switch.
4. **Opus:** at the checkpoint the grid's count and a first ledger (R-958); 3.8's specification.
5. **After his marks:** `data/model/report_marks.json` into the review key; cards and rows once, in round 3.

## Decided by Claude this round (his to overrule)
- Sentences: "1 of Crew's split of 3 is defended by ..."; "waits back" on the flag cards too; no "caps over it" in any opening.
  A split still out but off their ground at the read is said "none of MBP's split is on Crew's side at that second".
- The switch (notes 45): the record is the default of every fit in `model.py`; it is built on a price-only branch;
  `cases.py` and the workflow are left to their lanes.
- The fifth set (notes 45): the blend's weight is one figure for the whole match, on a grid of 0.01; the sets' names;
  "as it is" is not fitted again; the blend is also read against the wide set shrunk by the same weight.
- The fifth run's reading: "keeps narrow's last two minutes" is read on the figures as well as the ranges, so
  the blend is put to him and not taken by the rule alone.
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
