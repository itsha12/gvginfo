# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
Nothing waits on him for a ruling.
1. **Set 3:** nine situations to mark on the site (1 to 5 and 7 to 10); situation 6 is his account of 8 December.

**Answered, kept for reference:** the plays file's memory (8 December night: build the store by match and part,
moment records included, after 3.14 merges; plan `docs/opus/store-build-plan.md`; the co-ordinator runs it without him,
hands off builders and itself, and may use every spare, Fable spares switched to Opus if needed, one or two Fable kept).
Fable Analysis 28's batch 1 (8 December night: R-1093 two groups are two teams until
they properly merge, with the split's answer; R-1094 the merge; R-1095 keeping eight, One v ohno not zugzwang; situation 6
into the review key in his words; what a build wants measured, with his corrections; round 6's list `docs/fable/round6-list.md`).
Batch 6 (8 December: situation 6 a split of four; round 6's list agreed; the grid). Batch 5 (7 December night: round 5 merged; R-1091, R-1092; set 3 kept; he commentates
HC v Men and Men v yM; claude/opus-unpriced-1338c1 kept as it is, left out of every branch clean-up; gaining on flags
fourth in round 6; nothing overruled). Earlier answers: R-1055 to R-1090 (search RULINGS); the fuller list is HANDOFF
at 32aea2ba. Parked by him (6 December): the old marking list, the last minutes' view, the team report's 13 points.
Not blocking: one more commentary, a long eight on eight to a Lord push or 28:00.

## How to read this
Rewritten each session; under 80 lines below the starter block. Then `docs/WORKFLOW.md` and only the notes named
beside your item; plan `docs/PLAN.md`, `docs/fable/DIRECTION.md`; rulings `docs/RULINGS.md` (search it).

## State (2026-12-08, night; rulings to R-1095, SO THE NEXT RULING IS R-1096)
- Main fd624878: Python 3.14 (3b82fdaa, Development check 48141894737) and the plays-file store (trial 48154934632,
  Development check 48161477371; reports peak 2.2-4.0 GB, was 15) merged. Round 5 merged before (32aea2ba).
- Fit of record: batch 18 (Train batch 47206431538); no Train batch until the price fit (R-1055); price under review.
- Fable Analysis 28 (local_360d191d) leads round 6; Fable Analysis 27 handed over (NOTES/fa27-handover.md), keep for questions.
- Co-ordinator from 8 December evening: local_697282a1 (was BACKUP co-ordinator 1). Working: export-fix (bk3-ob-5,
  local_5ffb14e5); round 6 (spec docs/fable/round6-item1-brief.md, bc99f076): item 1 r6-fights (Fable, local_b009512d),
  item 2b's walk count (Opus, local_af39f033, read only), item 3 r6-killrate (local_25c74f6c), item 4 r6-flags
  (local_bd479783); Fable Analysis 28 writing item 5's design. Hand-ins in the co-ordinator's notes folder, r6-*/.
  BACKUP co-ordinator 2 (local_132540b2, bk4-*) stays spare. Spares fetch main before work.
- Branches kept: r5-f1, r5-f2, r5-f3, r5-joined (the fit's build, off), r5-main-team (round 6 item 2), r5-fights
  (round 6 item 1), py314-switch, claude/opus-unpriced-1338c1, the data branches.

## Next
1. Running: the export fix with the store's leftovers (`docs/opus/store-build-plan.md`; item 3 below). Situation 6 is in
   the review key (20c36fec). At item 1's hand-in: rows f1-45cf-32 and f1-572c-37 changed in the key in his words.
2. Round 6 by Reading builders on branches (above), Fable Analysis 28 reading each changed row; item 2 (Fable) after
   item 1's hand-in is read, item 3b after items 3 and 1; one trial at the end.
   At its checkpoint, from the trial's record, his three tables again (asked 8 December): the monk ratio table (with
   strength and death penalty apart, item 3), the 7 on 8 rates, and death penalty H2 and H12, beside the old figures.
3. Report lane, found by store-D (8 December, there before the store): export.py's default `--prices` stand-in never
   calls `cases.use_stand_in()`, so it stops unless run with `--prices model --series` (as export-reports.yml line 72
   does); and with the stand-in forced, `example_build` stops at cases.py 195 on a None feature. export-reports.yml runs
   export with no `--prices` (last run 2 December), so its next run stops. Plan: after the store merges, one Opus builder
   makes the win model's price export's default with the series passed in, traces the None to its cause, one trial.
   The same job settles the store's three leftovers (Denning, 8 December: nothing left open): the swap steps removed
   if trial 1's peaks are under about 8 GB (else kept, with why); lean_report.py retired or kept by name as the local
   fallback; the numpy pin tried on its trial and on round 6's first, kept only if the five reports then match exactly,
   else dropped for good and the 1e-9 tolerance is the rule.
   Also in that job (co-ordinator's call, R-899): the families job's three pieces side by side, if trial 1's peaks
   put the three together under about 12 GB (else kept in turn, with why). The cards and rows rewrite goes behind a
   switch, off in trials and run on demand (about 12 of a trial's 20 minutes; the exporter does not read it; the
   marked-card count is 53 of 59 and tells little; the 323 review-key rows are still scored every trial; the Game
   review page keeps the cards as last written).
   Also the gates onto the store (8.5 GB on lean). The ledger by cause is untested until a series with parts exists
   (the next Train batch's prepare writes one): check it then. The store-* branches are deleted (all in main).
4. Set 3's marks read by a Fable Analysis once he has marked.

## Cautions
- `moments.py all` hangs after 16 matches on Windows / Python 3.12; rerun in rounds with a timeout (it resumes).
- Local tests run on Python 3.14 like GitHub: `py -3.14` (the pins of .github/workflows/train-requirements.txt are
  installed there since 8 December); the PC's default `python` is 3.12.
- On Windows run review.py with PYTHONUTF8=1. Never print or decode a sealed field. No engine change on main
  piecemeal (R-898); a chat changes only its lane's files (R-900). Fetch before every push.
