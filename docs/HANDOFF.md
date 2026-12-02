# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
- **1. His marks on round 1's five reports** (R-938): the report is made clearer and exported again (reports 97e1917e);
  he marks Key moments, grades and "read correctly", ignoring win figures.
- **2. The last minutes' view (R-975, R-977): his "Sure"**; built after the fit of record lands.
- **3. The team report: his 13 points are filed (R-982)**; built by Report and Sentences; he marks the rest on the site.
- **4. May Reading stop after step 11, to bring the checkpoint forward?** Step 13's small readings (a snare ready and
  unused on a pusher or a collapse; the split's speed and escape skills kept for its escape; how fast NPCs fell
  against the usual; when a split left and the chase) already move to round 3 if not done by the checkpoint (R-916).
  Stopping after 11 saves about a third of Reading's remaining list. Recommended: keep 13a (a snare ready and unused,
  the mirror of steps 1 and 4, cheap) and move the rest of 13 to round 3; steps 7 and 8 (a play's figures, the
  setups of a failed spike) stay, being what the reports' execution most lacks.
- **Answered and filed, nothing waits:** R-984 to R-990 (Sentences' five; the five broken-clock matches out; round
  2's reports carry the new decision sentences for him to mark, R-990); the price (R-981; fit of record R-983).
- **His to overrule:** the choices under "Decided by Claude this round" below.
- **His remark, kept:** "I feel like the co-ordination in Code since our change has been lacking."

## How to read this
Rewritten each session; under 80 lines and about 6,000 characters below the starter block. Then `docs/WORKFLOW.md`,
and only the notes named beside the item you take up. Plan `docs/PLAN.md`; rulings `docs/RULINGS.md` (search it).

## State (2026-12-02; rulings to R-990, SO THE NEXT RULING IS R-991)
- **The price (notes 45):** the wide set is `model.RECORD`; `price-switch` (54ac24e, trial 46921147583, no play
  moved) is in `round2-reading`; its series, mirrored: `winmodel-series` 120da00. Nothing but documents is on main.
- **`round2-reading` (d5f7292c; notes `docs/engine_notes/44-round-2.md`):** round 2's steps 0 to 5, 12 and 13b,
  instant skills' uses, R-989's five matches out, `price-switch` and main merged in. 323 Classic rows pass; the
  development set is 82 matches, 6,936 plays; no step moved a play. Counted: 1,007 (the fits lose R-989's five at
  round 2's checkpoint). Round 1's Train batch: run 46674645824, main 520e408.
- **`round2-sentences` (4c6a52d9; notes 22):** R-962's form at his times: `cases.py usual` writes every decision's
  sentence; an exchange ends when the last runner is in or stopped (R-986); like spots with the chance weighted
  three times (`cases.py level`). Its checks: 321 Classic rows pass, the 2 known RACK double-run rows fail (R-983).
- `docs/PLAN.md` sections 1, 8 and 12 rewritten to what has been done and ruled (R-990): round 2's real list, round 3
  cut down, the grid with R-958's four states a row (time, example, usual, faults).

## Next
1. **Reading, round 2's Phase B on `round2-reading`** (notes 44 round 2; the order is the specification's section 6,
   `docs/opus/execution-round2-draft.md`; PLAN 8): next **R-947's check** (do the faults explain the gap between a
   team's result and the usual one, by kind; the largest moments with no fault found), taking `round2-sentences` in
   read only; then 13a, 7, 8, 10 with 9 (after Opus's 3.8, checked), 6, 11, the rest of 13 (his item 4); R-969; R-970.
   **Wanted by Sentences:** the result at the exact second a flag exchange ends (R-986), the base res play's record at
   30 s, a death's chance 20 s on (R-985), the opening's two rewordings.
2. **For Sentences and Report, from Reading** (shapes in notes 44 round 2): `flag_cost[rid]`'s `even` (`main`: true),
   `runner_pushed`, `deaths[i].after`, `escapes`, `split_targets`, each said by its `execution.say_*`.
3. **The switch (R-981, R-983).** The fit of record is round 2's checkpoint Train batch. **Sentences (`cases.py`),
   on the series of `winmodel-series`:** the win model's price the default, the account's parts and the win chance
   line told from the win model; then the accounts' similar-spots line in R-962's form and the gate (R-956) on the
   usual results; then, movable to round 3 (R-916), the Lord push with aggressiveness (R-917; first whether the Lord
   record's Blind misses include Blurred Vision, R-707) and spikes saved, each team; R-982's points 4, 10, 11 (words).
   **Report:** built on `round2-team-report-3` fbaf7b0: R-982's page share; each decision's sentence with a marking box
   behind `LINES_ON` (off until R-947's check and the gate, R-990; `#/report/<id>/lines` shows it). Lands at the checkpoint.
4. **Opus:** first 3.8's specification (vine seed, obelisk; before Reading's step 9); then the Train batch keeps the
   series and runs the reports on it, its digest with a hash of the per-play execution measures (notes 45); then the
   script of the checkpoint's grid count and first ledger (R-958).
5. **After his marks:** `data/model/report_marks.json` into the review key; cards and rows once, in round 3.

## Decided by Claude this round (his to overrule)
- R-989: the sixth match with no one base res (yM v RV da4ecc5f) has a length that fits its Lord's death and stays
  in, on the mark; a match joins the list only at his word. PLAN's rewrite (R-990): the grid's four states as read.
- Steps 2 to 13b (notes 44, each step's "Decided by Claude"): a main fight's seconds go to a play with half or more
  of its side, smallest 2 v 2; a pusher is named by the push record or a hit in the 10 s before; an escape is read
  over the split's own collapse, a removal interrupted still a fault; a kill attempt on a job to kill is right on a
  backline monk, wrong on a frontliner with their monk there; the base res offset from 3 s on two agreeing returns; a
  cancelled res is counted, not named; an unexplained return (3 of 1,511) is "not recorded".
- Sentences, the times of the kinds he did not name (R-984): fall back after kills, up, 90 s; a
  push on their flagger 60 s; a trade with a split 60 s; with a runner away or players on the way, the answers as
  after kills (pit 60 s, footmen 90 s, NPCs 60 s, a backup flag 60 s); up at the main fight, send more on our split
  60 s, collapse or pull a defender back on theirs 60 s; "stay and kill" and "stay and fight" at the time of the best
  other answer. The chance counts three times a variable (R-988). Two answers "stand apart" where their 90% ranges
  do not touch; "about the usual" inside the usual's range.
- Sentences' wordings and the price's choices (the switch, the sets, the run's reading, the audit): notes 22 and
  45; word for word in the handoff of main ade047f9, the earlier ones (R-966 to R-968) in that of main 8171ecc.

## For Opus (Fable never edits `docs/OPUS.md`)
- The "Price candidates" workflow: wanted, the gain over "as it is" in its table (today from a scratch script) and
  the run's tables kept in the artifact (a moment's inputs cannot be read without them).

## Cautions
- Never print or decode a sealed field. No engine change on main piecemeal (R-898); a chat changes only its lane's
  files (R-900). Fetch before every push. Say how many plays a fault's fix would move.
