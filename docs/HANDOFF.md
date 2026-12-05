# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
- **Set 2 of the situations** (`#/situations/set-2`, numbers down from deaths) is his next act: this round ends at
  the digest of the three tests now running (the very-low energy check with H43's re-cuts; the spare flag at a stand
  loss; H47b with H48), and nothing new is started until he has marked it (his word, 5 December). The engine round of
  first readings is merged (9e0ee9c8); its checkpoint closed on the trial's reports, with no second Train batch
  (97142cbb, R-1049). The test queue is `docs/fable/TEST-QUEUE.md`.
- **NEW, 5 December (C24's energy check): a quick in-game test.** When a monk at 0 energy on a low set (spear and
  shield, max 25) swaps to his high set (max 72), does his energy move by the difference (to 47), stay at 0, or
  something else? And swapping down, does he lose the difference? In 42% of very-low moments the monk has just
  swapped up, and gvg.report gives far less than the engine's rule (energy moves by the difference). H43 holds either
  way (+14.5, +7.7, +2.6 on readings with no swap). Recommended: a test in game, then a **Tested** line.
- **Waiting for later, none needed now (Fable Analysis 12):** the Lord push's and the flag's eight questions. Lord 3
  and 4 and Flag 3 and 4 become blind situations, Flag 2 a hypothesis; Lord 2 and Flag 1 wait for the report's final
  form; Lord 1 (the price blind to a Lord about to die) stays owed, for the next fit of the price.
- **The ten situations (first set): marked** (`data/situations/marks.json`).
- **His marking list (he marks later).** Round 1's five reports (R-938; reports 97e1917e): key moments, grades, "read
  correctly", ignoring win figures. Step 12, base res: Men v Apes 3:28 (https://gvg.report/report/149fbdc6-f703-5171-a24e-9165a20cecb6#map).
  Step 13b, what became of a death: hold v hook 11:03 to 12:00 (https://gvg.report/report/fe0bdc51-c534-5b26-ae81-159809f5b3b7#map).
  Steps 4, 5 (escapes, target choice on a split): Men v RACK 18:53 (https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map),
  hdm v One 15:06 to 15:23 (https://gvg.report/report/2bd43b13-b0d7-5fe4-ab0c-32897209152f#map), BcS v hook 17:09
  (https://gvg.report/report/25a90723-16b6-533d-a15d-570d9901c8a7#map), with Reading's two questions: is a frontliner
  the wrong target when a collapse kills on a split (R-702); how much NPC damage makes a death "fed by NPCs"? Step 13a,
  a snare ready and unused: RJT v RACK 10:05 (https://gvg.report/report/eea5ba87-ac20-5ba3-a6c9-965f11ca8a65#map).
- **The last minutes' view (R-975, R-977) after the fit of record; the team report's 13 points (R-982), on the site.**
- **Answered today, filed R-1025 to R-1043** (search RULINGS): his short answers quoted (R-1025, R-1026); Fable chats
  (R-1027, R-1028); the mock report (R-1029); the Lord held (R-1030); trial held (R-1031); the better call a goal
  (R-1032), found by testing his hypotheses (R-1038), Opus leading, Fable reading (R-1039), situations marked on the site (R-1040); new matches wait (R-1033); the even fight no play (R-1034); the
  status-quo measurement (R-1035); H1's damage (H1 only) and flagger (R-1036,
  R-1037); Fable Analysis 12's plan changes (R-1041); a tilted game judged in points (R-1042); execution as deaths
  against the usual (R-1043).
- **Answered 5 December: R-1044 to R-1048** (energy with his single high set; gains and costs ticked; usual deaths
  for any team, report-form questions wait; set 2 leads with numbers down from deaths; H18 to H34 tested). R-1049: the price
  is next fitted once, not now, after the next engine round with the next matches, at his word. On the fit's list:
  `model.price_parts`' fixed list needs a part for every pair the screen can pick, its owner by meaning set by Fable Analysis. Suggested by Fable Analysis 19: the fit is the Train batch at the next engine round's checkpoint, after its trial, with the matches since 1 December, at his word; whether it waits for the push on the Lord is asked when it is due.

## How to read this
Rewritten each session; under 80 lines below the starter block. Then `docs/WORKFLOW.md` and only the notes named
beside your item; plan `docs/PLAN.md`, `docs/fable/DIRECTION.md`; rulings `docs/RULINGS.md` (search it).

## State (2026-12-04; rulings to R-1049, SO THE NEXT RULING IS R-1050)
- Fit of record: round 2's Train batch 47206431538 (batch 18; held-out log loss 0.347). Counted 1,007; no new matches
  taken in (R-1006); every match to November is taken in, 24 of 1 to 3 December not fetched (R-1033). Price jobs 1 and 2 merged (1f9ec552: the price's parts with the series; the steady price and the
  ledger, `tools/golden/ledger.py`); the speed changes on main (a17e4eec, R-1011), not yet run on GitHub; the proving
  trial held (R-1031).
- Next round (R-1016): the push on the Lord (held, R-1030; its questions wait for later); the even fight is off it (R-1034).
  The flag decisions follow (R-1019). DIRECTION.md updated (Fable Analysis 11): the hypotheses route, R-1030's hold.
- WORKFLOW.md now holds the audit's six changes (R-1025 to R-1029): his words whole; the brief; "Checked against",
  count first, cold read; builds tested on sentences; the end-state page and one mock report; a wrong-turn list.
- `round2-reading` 58b5bfdf and `round2-sentences` e47ce0ed: older lane branches (notes 44, 22); their open steps
  (Reading 7, 8, 10 with 9, 6, 11; Sentences' account parts and the Lord push wording) are Fable Analysis's to order.

## Next
1. **Fable Analysis:** the hypotheses route (R-1038): his hypotheses tested on their direct results, each priced
   (`docs/opus/hypotheses-1.md`, ea60b05a), new ones built from the blind situations he judges; Fable Analysis 9's
   question on advice from five named conditions is overtaken. Next: R-1041's four changes (the usual-deaths yardstick first);
   the mock report when it judges right (R-1029).
2. **Opus:** the status-quo measurement (R-1035, read only, `docs/opus/status-quo-measurement.md`). Done: the call
   test (R-1032, `docs/opus/call-test-67.md`, 662dc5c9): today's favoured call agrees with him on 27 of 55, no better than chance.
3. **After his marks:** `data/model/report_marks.json` into the review key; cards and rows once, in round 3.
4. **Reading** (eight readings built, `tested.py`, ENGINE_NOTES 46). Next round: (a) Moments built before features, nodes,
   scoreboard, fights read death times, in every run; (b) a resign by `docs/opus/resigns-1.md` mark B; (c) the ratio's sizes
   (R-457, hypotheses-6); (d) a res cast: Aegis on the reser, their ready interrupts in reach; (e) each kill attempt (h40-1):
   big hits in 0.5 s and health gone, out of his monks' reach, monks under the energy figure, a second attempt in 5 s.

## Decided by Claude this round (his to overrule)
- The price's parts for pairs are given by a rule, not a fixed list (DIRECTION, "The next fit of the price"). A flag made ready is stored by place (by the stand, at home), so no ruling on a flag kept at home is needed. "Actually spikes" is kept as counts of attempts a team a match (Fable Analysis 19).
- Facts are stored on the up-from-kills numbers event with no card or family; R-557 and R-957 unchanged (Fable Analysis 16).
- R-989's sixth match stays in; the grid's four states as read (R-990). Steps 2 to 13b and Sentences' choices: each
  step's "Decided by Claude" in notes 44 and 22; the price's choices in notes 45.
- Reading 8 stores the fight state and R-1014's three tests as not read, with the reason (no function for them yet).
- Round-first-readings' checkpoint closes on the trial's reports (run 47503576852), with no second Train batch: a refit
  would change the price (R-1049; the Train batch 47532971396 stopped on a pair `price_parts` does not list).
- R-1028's cold read is for definitions only, not for every measurement (the audit's change 4).
- H1's "8 monk" (R-1036): the slot-8 player only when he is a backline monk by his bar (`common.monk_kind`, R-698), Fable Analysis 11.

## For Opus (Fable never edits `docs/OPUS.md`)
- The "Price candidates" workflow: wanted, the gain over "as it is" in its table, and the run's tables kept in the artifact.

## Cautions
- `moments.py all` (4 workers, max_tasks_per_child=4) hangs after 16 matches on Windows / Python 3.12; rerun in rounds
  with a timeout (it resumes) until Reading fixes it (B5, 2026-12-04).
- Never print or decode a sealed field. No engine change on main piecemeal (R-898); a chat changes only its lane's
  files (R-900). Fetch before every push. Say how many plays a fault's fix would move.
