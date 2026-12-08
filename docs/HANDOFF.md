# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
Fable Analysis 27's batch 6 (docs/fable/fa27-digest-batch6.md) and the Python switch. Items 1 to 4 wait on him; item 5 is answered.
1. **Set 3, situation 6 (Crew v hook, 4:25 to 5:10,
   https://gvg.report/report/fae27012-dd9a-5d52-a821-89a22a89d957#map).** At 5:08 Crew's Fire Ele, Air Ele, Ritualist
   and 8 Monk stand at hook's back door, having followed hook's five in from the field (fighting both ways at 4:29 to
   4:34, nothing hit by the four from 4:33 to 5:08, Crew caps at 5:07); Crew's other three alive are at hook's front
   door and front footmen. The page calls the four a split. What is Crew's four? (a) Not a split: Crew's main team has
   pushed hook into its base and stands across both doors (recommended; situation 6 leaves set 3, which stays at nine,
   and the moment becomes a round 6 test that a main team following the other home is not a split); (b) a split of
   four with Crew's main team the three at the front, hook's five its answer (the page is rewritten by hand, then
   marked); (c) something else. Either way it is not shown as it stands.
   **Set 3 situations 1 to 5 and 7 to 10 can be marked now** on the site: all ten pages are the same on round 5.
2. **Round 6's list (Reading only, no wording, nothing reads the win chance; one Development check a change, one trial,
   no Train batch).** In order: (1) players joined into fights by who is fighting whom, switched on only after two mends
   (a stand-off no longer ends a fight, R-464; a defender who gave ground in front of a split stays its answer, R-1092)
   and his 323 marked rows scored, every changed row read against the replay and the right-looking ones shown to him;
   (2) who is the split, by what a group is doing (R-1091, R-1092), a main team following the other home not a split,
   and the facts still on "the largest group" moved to the main team; (3) the kill expected at a team's own state:
   "kills ahead" taken apart into team strength and death penalty on the monks, the ratio table made again; (4) gaining
   on flags by the second (R-1081), checked on Men v HC 9:49, Crew v hook 3:45 and hdm v Men's chain calls; (5) the
   first reading that uses the stored decisions (a run, a double run, the wait after a cap, a split and its answer
   beside what each usually buys), a new kind of play, so put to him as a design before it is built (R-496).
   Recommended: yes. His commentaries of HC v Men and Men v yM are read as they come and do not hold the round.
3. **The coverage grid's four questions (R-913, R-919).** (1) His calls the stored decisions miss, the split call at
   Crew v hook 0:15 and Men v HC 7:25, fall under "Splits and their answer" and become item 2's tests: agree they need
   no row of their own? (2) In round 5's trial no decision is stored for 7.7% of match seconds; three of the longest
   such stretches, for him to say what happened: SKT v Team 0:35 to 1:05
   (https://gvg.report/report/ca9fff05-75ee-5560-ac55-aaf38e196ff0#map), One v ohno 2:50 to 3:15
   (https://gvg.report/report/1036f735-ead5-51d8-a1d5-51011f898559#map), cope v One 9:20 to 9:50
   (https://gvg.report/report/f30bb176-a527-508c-acd5-f289b304ee79#map); Fable reads the opening as the least-read
   part of a match. (3) Crew v hook 4:25 to 5:10 as the engine tells it ("Crew split four to hook's back door, arriving
   4:48; hook sent no answer; hook's main group four, between base and front door; the split hit hook's Ritualist and
   Warrior 1"): what did a player on either side do well or badly that this leaves out (hook backing in off the field,
   Crew following rather than holding the stand, the cap at 5:07, Crew's Prot and 7 Monk going to the front)?
   (4) The waiting rows, recommended: a flag in hand and the double run, round 6 item 5; chains, item 4 as a stored
   fact; a team held in its base, item 2; a numbers advantage from kills and the morale boost as events, still no;
   positioning to play defensively, still no (the fights must be right first); the split's escape path, still no; the
   game plan, still no until item 5 exists; the errands of Warrior's, Frozen, Wurms and Burning Isle, wait for matches.
4. **Fable's three decisions, his to overrule:** situation 6 put as a question, not rewritten; question 3(2) shown
   without win-point figures while the price is under review; "their answer" keeps a defender who gave ground in front
   of the split (R-1092) in place of who stands within 1,250.
5. **Python 3.14: answered 8 December, "take 3.14" (option a); builder py314-switch (local_9138f133) runs the new readings trial, then merges.** Branch py314-switch 75701069, not merged. Development check
   47988928311 passed (6,935 plays the same); trial 47990368511 failed its gate: 323 Classic and the truths pass, but
   a rounded number moved by one in 4 of 1,010 matches (e.g. a Lord damage 7097 to 7096), execution records by one in
   5, small damage changes in 21, and one spike that killed (61d1642d, about 23:34) no longer counts as a kill.
   Cause: Python 3.14 adds whole numbers and decimals together more exactly (7096.500000000001 on 3.13, 7096.5 on 3.14);
   no engine logic changed. Options: (a) take 3.14's values: one "new readings" trial on the branch to remake the stored
   plays, check the families job finishes (its runner lost contact after the gate), then merge (recommended: the more
   exact sums); (b) stay on 3.13 and keep the branch; (c) make the engine's sums the same on any version, an engine
   change for round 6. Round 6 starts after this lands.

**Answered, kept for reference:** batch 5 (7 December night: round 5 merged; R-1091, R-1092; set 3 kept; he commentates
HC v Men and Men v yM; claude/opus-unpriced-1338c1 kept as it is, left out of every branch clean-up; gaining on flags
fourth in round 6; nothing overruled). Earlier answers: R-1055 to R-1090 (search RULINGS); the fuller list is HANDOFF
at 32aea2ba. Parked by him (6 December): the old marking list, the last minutes' view, the team report's 13 points.
Not blocking: one more commentary, a long eight on eight to a Lord push or 28:00.

## How to read this
Rewritten each session; under 80 lines below the starter block. Then `docs/WORKFLOW.md` and only the notes named
beside your item; plan `docs/PLAN.md`, `docs/fable/DIRECTION.md`; rulings `docs/RULINGS.md` (search it).

## State (2026-12-08; rulings to R-1092, SO THE NEXT RULING IS R-1093)
- Main 32aea2ba: round 5 merged (trial 47969441591; Development check 47985213950, 323 Classic, plays the same).
- Fit of record: batch 18 (Train batch 47206431538); no Train batch until the price fit (R-1055); price under review.
- Fable Analysis 27 (local_18f6d0d6, under bk1-coord local_64e6ec74) holds the engine's context; wake it once a batch.
- Back-ups for 8 December: BACKUP co-ordinator 1 (local_697282a1, worktrees bk3-*) and 2 (local_132540b2, bk4-*),
  each 2 Fable Analysis, 2 Fable Builders, 5 Opus Builders, all idle at main 499592f8 (fetch main before work).
- Branches kept: r5-f1, r5-f2, r5-f3, r5-joined (the fit's build, off), r5-main-team (round 6 item 2), r5-fights
  (round 6 item 1), py314-switch, claude/opus-unpriced-1338c1, the data branches.

## Next
1. The 3.14 new readings trial and merge (py314-switch); then his answers to items 1 to 4.
2. Round 6 by Reading builders on branches, Fable Analysis 27 reading each changed row; one trial at the end.
   At its checkpoint, from the trial's record, his three tables again (asked 8 December): the monk ratio table (with
   strength and death penalty apart, item 3), the 7 on 8 rates, and death penalty H2 and H12, beside the old figures.
3. Set 3's marks read by a Fable Analysis once he has marked.

## Cautions
- `moments.py all` hangs after 16 matches on Windows / Python 3.12; rerun in rounds with a timeout (it resumes).
- On Windows run review.py with PYTHONUTF8=1. Never print or decode a sealed field. No engine change on main
  piecemeal (R-898); a chat changes only its lane's files (R-900). Fetch before every push.
