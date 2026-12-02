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
- **Answered and filed, nothing waits:** Sentences' five questions (R-984 to R-988); the five matches whose clock
  cannot be trusted are out (R-989, "(a) Leave them out"); the price (R-981 wide set; R-983 fit of record at round 2's
  checkpoint).
- **His to overrule:** the choices under "Decided by Claude this round" below.
- **His remark, kept:** "I feel like the co-ordination in Code since our change has been lacking."

## How to read this
Rewritten each session; under 80 lines and about 6,000 characters below the starter block. Then `docs/WORKFLOW.md`,
and only the notes named beside the item you take up. Plan `docs/PLAN.md`; rulings `docs/RULINGS.md` (search it).

## State (2026-12-02; rulings to R-989, SO THE NEXT RULING IS R-990)
- **The price (notes `docs/engine_notes/45-price-review.md`):** the wide set is the win model of record in the code
  (`model.RECORD`); `price-switch` (54ac24e) is main with the price's four files alone; its trial 46921147583 moved
  no play. The wide set's series, mirrored: `winmodel-series` 120da00. Nothing but documents is on main.
- **`round2-reading` (d5f7292c; notes `docs/engine_notes/44-round-2.md`):** round 2's steps 0 to 5, 12 and 13b,
  instant skills' uses, R-989's five matches out, `price-switch` and main merged in. 323 Classic rows pass; the
  development set is 82 matches, 6,936 plays; steps 4 and 5 move no play. Counted matches: 1,007 (R-989 took five out; the fits lose them at
  round 2's checkpoint). Round 1's Train batch: run 46674645824, main 520e408.
- **`round2-sentences` (4c6a52d9; notes 22):** R-962's form at his times: `cases.py usual` writes every decision's
  sentence; an exchange ends when the last runner is in or stopped (R-986); like spots with the chance weighted
  three times (`cases.py level`). Its checks: 321 Classic rows pass, the 2 known RACK double-run rows fail (R-983).
- R-969: a cap with no player is given a team (Phase B). R-970: the obelisk's caps are caps, read 2 to 3 s early.
  R-971: no vine seed in the win model. R-972: strength counts for less as the clock runs. R-973: all 22 in one run.

## Next
1. **Reading, round 2's Phase B on `round2-reading`** (notes 44 round 2; the order is the specification's section 6,
   `docs/opus/execution-round2-draft.md`): next 13a, 7, 8, 10 with 9, 6, 11, the rest of 13; the cap with no
   player (R-969); the obelisk cap's second (R-970). **Wanted by Sentences, still to write (the price's records):**
   the result at the exact second a flag exchange ends (R-986; 294 exchanges end past the 180 s record), the base
   res play's record at 30 s (read at 60 s until then), a death's chance 20 s on (R-985), the opening's two rewordings.
2. **For Sentences and Report, from Reading:** the main-fight rows `flag_cost[rid].even` with `main`: true
   (`execution.say_even`; step 2); the runner pushed `flag_cost[rid].runner_pushed` (`say_pushed`; step 3); what
   became of each death `flag_cost[rid].deaths[i].after` ({kind, dead_s, back, res, missed, stopped};
   `execution.say_after`; step 13b); escapes from a collapse `flag_cost[rid].escapes` (`say_escape`; step 4); target
   choice on the split, its NPCs in order and NPC damage taken `flag_cost[rid].split_targets` (`say_targets`; step 5).
3. **The switch (R-981, R-983).** The fit of record is round 2's checkpoint Train batch. **Sentences (`cases.py`),
   on the series of `winmodel-series`:** the win model's price the default, the account's parts and the win chance
   line told from the win model; then the accounts' similar-spots line in R-962's form and the gate (R-956) on the
   usual results. **For Report:** `cases.usual_lines(X, reports, rids)` gives each decision's `line` and facts.
4. **Opus:** the Train batch writes and keeps the series and runs the reports on it; the digest gains a hash of the
   per-play execution measures (notes 45); at the checkpoint the grid's count and a first ledger (R-958); 3.8's
   specification.
5. **After his marks:** `data/model/report_marks.json` into the review key; cards and rows once, in round 3.

## Decided by Claude this round (his to overrule)
- R-989's build: the sixth match with no one base res (yM v RV da4ecc5f) has a recorded length that fits its Lord's
  death, was not put to him and stays in, on the mark; the list is written by hand, a match added only at his word.
- Step 13b (notes 44): a resurrection the caster cancelled is counted, not named (fake casts); a return the record
  does not explain (3 of 1,511 deaths on the development set) is said as "not recorded", never read as a base res.
- Steps 4 and 5 (notes 44): an escape is read over the split's own collapse play; a removal interrupted is said with
  its chance, the fault stands. A kill attempt on a job to kill is right on a backline monk, wrong on a frontliner
  with a monk of theirs there, neither on the midline; any NPC damage in the 10 s before a death feeds it, its amount
  said (no cut-off).
- Step 2: a main fight's seconds go to a play whose players are half or more of its side; smallest 2 v 2. Step 3:
  read over the play's span; a pusher is named by the push record or hit the runner in the 10 s before. Step 12: an
  offset from 3 s, to the second, on two agreeing returns; a match with no one base res stays on the mark, named.
- Sentences, the times of the kinds he did not name (R-984): fall back after kills, up, 90 s; a
  push on their flagger 60 s; a trade with a split 60 s; with a runner away or players on the way, the answers as
  after kills (pit 60 s, footmen 90 s, NPCs 60 s, a backup flag 60 s); up at the main fight, send more on our split
  60 s, collapse or pull a defender back on theirs 60 s; "stay and kill" and "stay and fight" at the time of the best
  other answer. The chance counts three times a variable (R-988). Two answers "stand apart" where their 90% ranges
  do not touch; "about the usual" inside the usual's range.
- Sentences' wordings ("1 of Crew's split of 3 is defended by ..."; "waits back" on the flag cards; no "caps over
  it" in an opening; "none of MBP's split is on Crew's side at that second").
- The price (the switch, the fifth and third sets, the run's reading, the audit): notes 45; word for word in the
  handoff of main ade047f9, with the earlier ones (R-966 to R-968) in the handoff of main 8171ecc.

## For Opus (Fable never edits `docs/OPUS.md`)
- The "Price candidates" workflow: wanted, the gain over "as it is" in its table (today from a scratch script) and
  the run's tables kept in the artifact (a moment's inputs cannot be read without them).

## Cautions
- Never print or decode a sealed field. No engine change on main piecemeal (R-898); a chat changes only its lane's
  files (R-900). Fetch before every push. Say how many plays a fault's fix would move.
