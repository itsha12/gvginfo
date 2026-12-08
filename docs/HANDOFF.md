# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
Batch 6 (docs/fable/fa27-digest-batch6.md), answered 8 December except item 4; his words went whole to Fable Analysis 28
(local_360d191d, under BACKUP co-ordinator 1), which digests them into NOTES/fa28-digest-batch1.md. Not filed yet.
1. **Answered: situation 6 is a split of four,** Crew's main team at the front door (his (b), not Fable's (a)). His
   definition: a team in two places is two teams until they properly merge, because the defender, usually all eight in
   one place, can turn on either side and kill it before the monks get in range. This changes round 6 item 2 and may
   amend R-1092's "named by what it is doing"; Fable Analysis 28 proposes the ruling wording (next ruling R-1093).
2. **Answered: round 6's list agreed,** item 2 changed as above.
3. **Answered: the grid.** (1) agreed (no new row). (2) his accounts: SKT v Team, both teams give up the flag to fight
   eight on eight (common for hexway and pure spike); One v ohno, a straight eight on eight, the flag a zugzwang (no
   one caps first for fear of the overcap); cope v One, One caps, cope falls back and sits in base after its 6 dies.
   (3) his account of Crew v hook 4:25 to 5:10 (Crew played it well: the split waits for space from hook's main team,
   two monks sent back to secure the flag, a gambit put to hook), with his question "does this make sense?" for Fable.
   (4) agreed, with three questions to Fable: chains (told him: recorded at every link, judged only by item 5);
   numbers advantage from kills (why not this round?); the split's escape path (his creating space defines it).
   Warrior's and Burning Isle: December matches fetched after round 6, stored, not counted.
4. **Open: Fable's decision on "their answer"** (a defender who gave ground in front of the split stays its answer,
   R-1092, in place of who stands within 1,250). Explained to him 8 December; recommended keep; he has not ruled.
5. **Python 3.14: he said take 3.14's values; not merged yet.** Branch py314-switch 71fa7dd2. The trials fail because
   GitHub's 16 GB runners run out of memory: every report job loads the whole plays record (about 17 GB loaded) on
   3.13 and 3.14 alike (round 5's reports peaked at 14.7 to 15.1 GB and survived by luck). More swap mended families;
   reports (d) died in 48080881612 and reports (b) in 48098110475. The builder (local_9138f133) brings options with
   costs (the lean loader, larger runners, splitting report groups); nothing runs until the co-ordinator says. Run
   time on 3.14 is about 85 to 90 minutes against 70, all in the report jobs, from the swapping.

**Answered, kept for reference:** batch 5 (7 December night: round 5 merged; R-1091, R-1092; set 3 kept; he commentates
HC v Men and Men v yM; claude/opus-unpriced-1338c1 kept as it is, left out of every branch clean-up; gaining on flags
fourth in round 6; nothing overruled). Earlier answers: R-1055 to R-1090 (search RULINGS); the fuller list is HANDOFF
at 32aea2ba. Parked by him (6 December): the old marking list, the last minutes' view, the team report's 13 points.
Not blocking: one more commentary, a long eight on eight to a Lord push or 28:00.

## How to read this
Rewritten each session; under 80 lines below the starter block. Then `docs/WORKFLOW.md` and only the notes named
beside your item; plan `docs/PLAN.md`, `docs/fable/DIRECTION.md`; rulings `docs/RULINGS.md` (search it).

## State (2026-12-08, evening; rulings to R-1092, SO THE NEXT RULING IS R-1093)
- Main 32aea2ba: round 5 merged (trial 47969441591; Development check 47985213950, 323 Classic, plays the same).
- Fit of record: batch 18 (Train batch 47206431538); no Train batch until the price fit (R-1055); price under review.
- Fable Analysis 28 (local_360d191d) leads round 6; Fable Analysis 27 handed over (NOTES/fa27-handover.md), keep for questions.
- Co-ordinator from 8 December evening: BACKUP co-ordinator 1 (local_697282a1, bk3-*; its Fable Analysis 1 is now
  Fable Analysis 28). BACKUP co-ordinator 2 (local_132540b2, bk4-*) stays spare. Spares fetch main before work.
- Branches kept: r5-f1, r5-f2, r5-f3, r5-joined (the fit's build, off), r5-main-team (round 6 item 2), r5-fights
  (round 6 item 1), py314-switch, claude/opus-unpriced-1338c1, the data branches.

## Next
1. The report jobs' memory (item 5), then one trial and the merge. Fable Analysis 28's batch relayed whole; rulings filed.
2. Round 6 by Reading builders on branches, Fable Analysis 27 reading each changed row; one trial at the end.
   At its checkpoint, from the trial's record, his three tables again (asked 8 December): the monk ratio table (with
   strength and death penalty apart, item 3), the 7 on 8 rates, and death penalty H2 and H12, beside the old figures.
3. Set 3's marks read by a Fable Analysis once he has marked.

## Cautions
- `moments.py all` hangs after 16 matches on Windows / Python 3.12; rerun in rounds with a timeout (it resumes).
- On Windows run review.py with PYTHONUTF8=1. Never print or decode a sealed field. No engine change on main
  piecemeal (R-898); a chat changes only its lane's files (R-900). Fetch before every push.
