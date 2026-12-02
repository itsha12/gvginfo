# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
- **1. Sentences' five answers are filed (R-984 to R-988) and built** (`round2-sentences` a724ab8a, notes 22):
  nothing waits on him here but the choices under "Decided by Claude" (the times of the kinds he did not name).
- **2. His marks on round 1's five reports** (R-938): the report is made clearer and exported again (reports 97e1917e);
  he marks Key moments, grades and "read correctly", ignoring win figures.
- **3. The last minutes' view (R-975, R-977): his "Sure"**; built after the fit of record lands.
- **4. The team report: his 13 points are filed (R-982)**; built by Report and Sentences; he marks the rest on the site.
- **Lanes (coordinator, 2 December evening):** a new coordinator took over. Reading's step 3 (the runner pushed) is
  with a fresh Reading session; Sentences' next job goes to a fresh session once (1) and (2) are answered.
- **5. Five matches whose clock cannot be trusted (Reading, step 12; notes 44).** In RACK v hdm 1f65fd3b, cope v Crew
  681495c7, hdm v Dz 7491864f, hook v Team 90ad5f3b and GW크 v chic dc8e5146 gvg.report's recorded length is far short of
  the Lord's death (153 s against 979 s in cope v Crew) and the base res drifts through the match (17, 27, 44, 53 s after
  the mark), so no second of theirs is sure. Options: (a) out of every reading, as the henchman games are; (b) kept, the
  base res left on the mark, as now. Recommended (a). None is in the development set or the five reports.
- **The price:** nothing waits on him (R-981 wide set; R-983 fit of record at round 2's checkpoint).
- **His remark, kept:** "I feel like the co-ordination in Code since our change has been lacking."

## How to read this
Rewritten each session; under 80 lines and about 6,000 characters below the starter block. Then `docs/WORKFLOW.md`,
and only the notes named beside the item you take up. Plan `docs/PLAN.md`; rulings `docs/RULINGS.md` (search it).

## State (2026-12-02; rulings to R-988, SO THE NEXT RULING IS R-989)
- **The price (notes `docs/engine_notes/45-price-review.md`, "The trial of the switch"):** the wide set is the
  win model of record in the code (`model.RECORD`); `price-switch` (54ac24e) is main with the price's four files
  alone; its trial 46921147583 moved no play and failed two Classic rows that main's own engine fails (the key was
  amended after round 1's batch; the fix is round 2's). The wide set's series, mirrored:
  `winmodel-series` 120da00, `wide_set_mirrored_run46888539663.json.gz`. Nothing but documents is on main.
- R-969: a cap with no player is given a team (Phase B). R-970: the obelisk's caps are caps, read 2 to 3 s early.
  R-971: no vine seed in the win model. R-972: strength counts for less as the clock runs. R-973: all 22 in one run.
- `round2-reading` (f8f99f40; notes `docs/engine_notes/44-round-2.md`): round 2's steps 0, 1, 2, 3 and 12 (the base
  res read at the match's own second, R-907: 25 of 1,015 matches lie 3 to 12 s early; on the development set 151 plays
  change, 4 go and 14 come, all in its three offset matches), instant skills' uses, `price-switch` and main merged in. 323 Classic rows pass. Round 1's Train batch: run 46674645824, main 520e408.

## Next
1. **The switch (R-981, R-983).** The fit of record is round 2's checkpoint Train batch; `price-switch`
   (54ac24e) is brought into `round2-reading` by Reading. **Sentences (`cases.py`), now, on the series of `winmodel-series`:** the
   win model's price the default, the account's parts and the win chance line told from the win model.
   **Opus:** the Train batch writes and keeps the series and runs the reports on it; the digest gains a hash of
   the per-play execution measures (they moved unseen, notes 45).
2. **Reading, round 2's Phase B on `round2-reading`** (notes 44 round 2; steps 2, 3 and 12 done): next
   13b, 4, 5, 13a, 7, 8, 10 with 9, 6, 11, the rest of 13; the cap with no player (R-969); the obelisk
   cap's second (R-970). **For Sentences and Report:** the main-fight rows are in `flag_cost[rid].even` with
   `main`: true, `splits`, `ids` (notes 44, step 2); `execution.say_even` says them. The runner pushed: `flag_cost[rid]
   .runner_pushed` (kinds `speed`, `defence`, `help`; notes 44, step 3), each record's `pushed`; `execution.say_pushed`.
3. **Sentences (`round2-sentences` a724ab8a; notes 22):** R-962's form at his times is built: `cases.py usual`
   writes every decision's sentence (the guild's result at its kind's time, the usual for the same call, the best
   other answer, the faults); an exchange ends when the last runner is in or stopped (R-986); like spots are found
   with the chance weighted three times (`cases.py level`). No play can move; the development set was not run.
   **For Report:** `cases.usual_lines(X, reports, rids)` gives each decision's `line` and facts for the page; the
   accounts' "similar spots" line still reads 180 s and changes with the page, once. **For Reading:** the base res
   play's record at 30 s (read at 60 s until then); the result at the exact second an exchange ends (294 exchanges
   end past the 180 s record); a death's chance 20 s on (R-985) on the death lines; the opening's two rewordings.
   Next: the accounts' similar-spots line in the same form; the gate (R-956) on the usual results.
4. **Opus:** at the checkpoint the grid's count and a first ledger (R-958); 3.8's specification.
5. **After his marks:** `data/model/report_marks.json` into the review key; cards and rows once, in round 3.

## Decided by Claude this round (his to overrule)
- Step 2 (notes 44): a main fight's seconds go to a play whose players are half or more of its side; smallest 2 v 2.
  Step 3: read over the play's span; a pusher is named by the push record or hit the runner in the 10 s before.
  Step 12: an offset from 3 s, to the second, on two agreeing returns; a match with no one base res stays on the mark, named.
- Sentences, the times of the kinds he did not name (R-984): fall back after kills, up, 90 s (as with a runner away);
  a push on their flagger 60 s (as a push for NPCs); a trade with a split 60 s (as more sent on the split); with a
  runner away or players on the way, the same answers as after kills (pit 60 s, footmen 90 s, NPCs 60 s, a backup flag
  60 s); up at the main fight, send more on our split 60 s, collapse or pull a defender back on theirs 60 s; "stay and
  kill" and "stay and fight" at the time of the best other answer. The chance counts three times a variable (R-988).
  Two answers "stand apart" where their 90% ranges do not touch; "about the usual" inside the usual's range.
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
