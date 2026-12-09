# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
Each was put to him in full in the chat on 8 December, late night (`docs/fable/fa29-read-1.md`, section e).
1. **Win points: the order.** Each decision stored now as a trade in the game's own units (seconds on which numbers,
   kills made, deaths taken, flags, NPCs); after the one fit of the price each side priced at that second and netted;
   a decision called wrong where its net is clearly below zero and that holds on unseen games. (a) that order
   (recommended); (b) price now on today's price and again after the fit; (c) else.
2. **Small groups inside a fight** (the old "knot" question, rewritten in plain words, fa29-read-1.md c): HC v cope
   1:20-1:30 and Dz v Team 6:28, one fight or two, and what makes the chase at Men v RACK 15:10 different. (a) two
   fights; (b) one fight while the dived team is still together; (c) another reason. No recommendation. The fights
   switch and the main-team rebuild wait on it.
3. **When a split is priced, do its answerers go back too** (Crew v hook fae27012 5:18-6:40): (a) only the split's
   four; (b) the split's four and hook's three answerers, against the plain fight (recommended; also both runners
   for a run that draws theirs out); (c) else. The open part of R-1104.
4. **Main-team design Q1:** an uneven divide where the smaller part has the flags: (a) size decides, the runner
   counted where he returns, the flag side only an even divide (recommended); (b) the flag group always; (c) else.
5. **Main-team design Q2:** rebuilt in round 6 or the next: (a) the next round, first item (recommended). Round 6's
   close waits on this.
6. **Men v Crew 24:00:** the 7 v 8 told from the Dervish's death at 24:00, not 24:26. Recommended (a).
7. **Set 3:** nine situations to mark on the site (1 to 5 and 7 to 10).
8. **Sessions:** archive Fable Analysis 28 (local_360d191d) and the finished r6-fights builder (local_b009512d) from
   the sidebar (the app does not let the co-ordinator archive). And whether to renew the standing authority he gave
   for the store build (ended with it) for round 6's close.

**Answered 8 December, late night:** One v ohno, "gaining", item 5's design Q1 to Q4 and his notes on what a run, a
double run and a wait cost: R-1096 to R-1104 (6470f9f6). **Answered, kept for reference:** Fable Analysis 28's batch 1 (8 December night: R-1093, R-1094, R-1095; situation 6
into the review key in his words; round 6's list). The plays file's store (built and merged, fd624878). Batches 5 and 6
(7-8 December). Earlier answers: R-1055 to R-1090 (search RULINGS); the fuller list is HANDOFF at 32aea2ba. Parked by
him (6 December): the old marking list, the last minutes' view, the team report's 13 points. Not blocking: one more
commentary, a long eight on eight to a Lord push or 28:00.

## How to read this
Rewritten each session; under 80 lines below the starter block. Then `docs/WORKFLOW.md` and only the notes named
beside your item; plan `docs/PLAN.md`, `docs/fable/DIRECTION.md`; rulings `docs/RULINGS.md` (search it).

## State (2026-12-08, late night; rulings to R-1095, SO THE NEXT RULING IS R-1096)
- Main be98f0b9: 3.14, the plays-file store, the export fix (45417170; site reports written again, reports 64b41548),
  review key 322 Classic (d5d26c85). Fit of record batch 18; no Train batch until the price fit (R-1055).
- Round 6 (`docs/fable/round6-list.md`, `round6-item1-brief.md`; Fable's reads `docs/fable/fa28-read-*.md`), all on
  branches, nothing switched, no play moved:
  - r6-fights 83c34bf5 (items 1 and 2, step 4 out, behind GVG_FIGHT_BUILD, off; off equals main in plays and records): the fights
    by who fights whom (switch on: 314 pass, 8 fail: the knot question and a short list of starts); the groups by
    R-1094 and their names (stored, not ready, R-496); numbers in every fight (step 4) withdrawn into the main-team design. Done for this round.
  - r6-flags d0b1bb42 (item 4, ready to join), r6-killrate 7dae97a0 (item 3, ready; checkpoint table script
    `krtable7.py` in the old co-ordinator's notes folder r6-killrate/, his rows in denning.md).
  - r6-split-space f0732d37 (item 2b, second hand-in: own monk, way out, dead with res, read on past "main team joined" to the merge, `facts3.split_space`, ENGINE_NOTES 52; off equals r6-fights but for that key;
    on 314/8, selfcheck 0). Its CLAUDE.md index line goes in with the round's merge: "- 52. The space of a split, in
    walked seconds (round 6, item 2b; `facts3.split_space`, stored with the fights switch off and on)". Passed (fa29-read-2.md); its three additions, the "main team joined" count and the fae27012 trace being built.
- Sessions: co-ordinator from 8 December late night: bk4-coord (local_132540b2). Fable Analysis 28 (local_360d191d)
  hands over (fa28-handover.md in the old co-ordinator's notes folder); the next Fable Analysis is a spare (bk3-fa-2,
  bk4-fa-1, bk4-fa-2). Opus spares with light context: bk4-ob-3, bk4-ob-4, bk4-ob-5. Fable builder spare: bk4-fb-2.
  Old co-ordinator's notes folder: side-session-notes/local_697282a1-de2e-4610-9bf7-5aa7c9970196/ (hand-ins r6-*/).
- Branches kept: r5-f1, r5-f2, r5-f3, r5-joined, r5-main-team (merged into r6-fights), r5-fights, py314-switch,
  claude/opus-unpriced-1338c1, the data branches.

## Next
1. Fable Analysis 28 handed over (`docs/fable/fa28-handover.md`; its last read `fa28-read-5.md`: step 4 withdrawn
   into the design, selfcheck 3 a stop). The r6-fights builder is taking step 4 out (back to 314/8, selfcheck 0), then
   is archived. Wake the next Fable Analysis with fa28-handover.md, and Denning's answers as they come. Owed to him
   after his knot answer: the short list of rows differing only in a start, and hold's Water Ele at hold v RACK 10:04.
2. Item 2b's storing hand-in, read by the Fable Analysis.
3. Round 6's close, if he answers main-team Q2 (a): join r6-fights, r6-flags, r6-killrate, r6-split-space on one round
   branch; one trial (switch off, so no play moves; the numpy pin judged there: kept only if the reports match exactly
   across machines); his two tables from the trial's record (the monk ratio table by `krtable7.py` with its "a player up"
   rows and Fable 29's two marking lines, death penalty H2 and H12, beside the old figures; the 7 on 8 rates are item 3b,
   not built: tell him so; seven on seven against eight on eight inside one match, fa29-read-2.md c); merge; his marking. The knot answer then switches the fights on
   at the next round's start, with the main-team rebuild.
4. His answers go into RULINGS (from R-1096) and the review key in his words the same session; One v ohno confirmed or
   not on R-1095 (marked "example corrected, his confirmation asked").
5. Set 3's marks read by a Fable Analysis once he has marked.

## Cautions
- Review key: f1-5317-13 is set aside under `set_aside` (R-527); re-filing set f1 with `review.py file` would bring
  its Classic grade back. f1-45cf-32's checks rewritten to the new reading.
- Relay Fable's reads and designs to him whole, never a summary.
- Local tests run on Python 3.14 (`py -3.14`, PYTHONUTF8=1); the PC's default `python` is 3.12. `moments.py all`
  hangs after 16 matches on Windows; rerun in rounds with a timeout. Never print or decode a sealed field. No engine
  change on main piecemeal (R-898); a chat changes only its lane's files (R-900). Fetch before every push.
