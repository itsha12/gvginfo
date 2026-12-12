# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
1. **Set-4, card 15** (Book v Apes 22:24, Tolkano https://tolkano.com/match/1789592781369528 at 22:13): he marked it
"partly right" with no words. The card: with Apes held in its base, five of Book fight two of Apes at Apes's pit and one
of Book is against three of Apes at Apes's front door. What is wrong in it? (Set-4 filed as key set p5, 17fbb0af.)
2. **Set-4, card 17** (OG v cope 11:40, Tolkano https://tolkano.com/match/1792268603691382 at 11:29): "not really a fight":
(a) both second fights not worth telling, or only the one against three at the stand; (b) why: nobody really attacking,
too short or moving, or nothing at stake. Sets what round 8's count of small second fights looks for (fa39-read-1 q2).
3. **Set-4, card 1** (hold v Dz 1:30 to 3:50, Tolkano https://tolkano.com/match/1791663966877101 at 1:19): a long one
on one away from both teams: (a) told as nothing, as now; (b) a fight of its own, told once with how it ended
(Fable recommends); (c) Dz's split of one with the Ritualist defending. A new kind of play (fa39-read-1 q3).
4. **Round 8's list** (fa39-read-1 section 4, eleven items): his go-ahead for round 8 (standing authority was for
round 7). Round 7 merges meanwhile (Fable Analysis 39: nothing in his marks holds it).
5. **R-1028 accepted 11 Dec** (Fable's answer with its added sentence; in WORKFLOW "Holding these
rules" (5); filed as R-1116, 1bacbdca).
**Answered 10 December, filed as R-1112 to R-1115 (11 Dec, 5806f487):** Apes v cope 6:28 b (R-1112); hdm v Men 26:00 a
(R-1113); hold v RACK 7:00 a (R-1114, key f1-d492-19); round 7 drops Step 8 (R-1115). Set 3: six marked, read by Fable
Analysis 36 (read 4, section 4); his note on situation 2 was right (the page read a cap on one side only); not scored.

**Answered 8-9 December, late night:** read 1's and read 3's questions: R-1105 to R-1110 (2139f5f9, 7025f318; round 6
closed, the rebuild is round 7); read 6's question, option a ("12s is way too little to do anything"): R-1111; read 8's Men v RACK 16:50, option a, in the key (f1-45cf-34) (e468748d); read 9's hold v RACK 10:54 Water Ele, option a, in the key (f1-d492-27) (e16f64e7). He asked Fable for the tables' highlights against what he thought, and what the five on three row's 0.72 / 0.46 means (fa29-tables-for-him.md, coming).
**Answered 8 December, late night:** One v ohno, "gaining", item 5's design Q1 to Q4 and his notes on what a run, a
double run and a wait cost: R-1096 to R-1104 (6470f9f6). **Answered, kept for reference:** Fable Analysis 28's batch 1 (8 December night: R-1093, R-1094, R-1095; situation 6
into the review key in his words; round 6's list). The plays file's store (built and merged, fd624878). Batches 5 and 6
(7-8 December). Earlier answers: R-1055 to R-1090 (search RULINGS); the fuller list is HANDOFF at 32aea2ba. Parked by
him (6 December): the old marking list, the last minutes' view, the team report's 13 points. Not blocking: one more
commentary, a long eight on eight to a Lord push or 28:00.

## How to read this
Rewritten each session; under 80 lines below the starter block. Then `docs/WORKFLOW.md` and only the notes named
beside your item; plan `docs/PLAN.md`, `docs/fable/DIRECTION.md`; rulings `docs/RULINGS.md` (search it).

## State (2026-12-11; rulings to R-1116, filed 11 Dec, SO THE NEXT RULING IS R-1117)
- Main: round 6 merged (ef228b61; trial 48212458658 green, no play moved, 322 Classic). Review key 322 Classic with his
  answers to Men v RACK 16:50 (f1-45cf-34, wording corrected 9a5baaab) and hold v RACK 10:54 Water Ele (f1-d492-27,
  e16f64e7), checks open with `live_at`/`retires_at` the fights switch. Numpy pin judged at the next trial. Fit of
  record batch 18; no Train batch until the price fit (R-1055). Standing authority renewed for round 7 (9 Dec).
- Tables (his word, 9 Dec): no new table build every round; an Opus builder (local_3f099dfe, "tables talk") sends
  him the most recent tables and talks through what helps him in a chart; done 9 Dec: four charts (8v8 and 7v7 baseline by monk death penalty; optional by monk energy; four true match-ups, edge only; spike kill share by target death penalty band), level strength, no win chance, figures only, "thin" under 30; a one-off kept as context, not a spec for every round (notes folder tables-talk.md; his long words stay out of the repository). Built 9 Dec at his word ("build it now") from the round 6 trial's plays (run 48212458658), sent to him, nothing committed; limits on the page: the time-a-player-up clock restarts on any change, 3D v 2M thin (202 s), 7v7 on 12 kills each way. Step 8 no longer waits on it.
- His round 6 tables, parked by him (9 Dec: he reads them and Fable's note again after round 7): `docs/opus/round6-tables.md`; Fable's note for him `docs/fable/fa29-tables-for-him.md` (rows
  are one side's position, any numbers: renamed at Step 8, true mirror rows first).
- Round 7 = the main-team rebuild, on r6-rebuild 9d18a73b: the fights by his rule (R-1110) under `_followed`, mends A
  and D, `fights_now` stored; GVG_FIGHT_BUILD on by default there (322/0 at the switch, scored with a scratch key copy
  with live_at made live and retires_at retired); review.py reads `fights_now` checks. Step 4 (the main team,
  GVG_MAIN_BUILD, off) stopped twice: 295/27, then 293/29 (rebuild-step4b.md); Fable Analysis 30's read 1
  (docs/fable/fa30-read-1.md) withdraws the design's steps 1 and 2; the hold of the name built on r6-rebuild 27dfb63b
  (GVG_MAIN_BUILD, off; 322/0 on); Step 5 closed with the hold alone (fa31-read-3.md: 5a' passed 322/0 but told
  false plays; 5a moves into Step 6). GVG_MAIN_BUILD off until his two-part answer, then one measured step on the name
  at that shape (fa31-read-4.md: elsewhere the hold is a gain). r6-rebuild 6349cf58 (ENGINE_NOTES 13, documents).
  Step 6 (fa32-read-1.md; shrunk by fa32-read-2.md to the record's own spells, then 5a') being measured by builder 3; Men v hold
  10:40 moved to Step 7. Decided by Claude: builders report size and defenders at his marked split rows beside the
  score; whether the key takes them as checks is left to the checkpoint. Not built: Step 1, read 6's
  principles, mends B and C (patches kept). Left, in order (fa29-read-12 b, fa29-handover.md): Step 4, Step 5, Step 6
  (the answer, first test Men v hold 10:40), Step 7, the `_numbers` count and the piles, Step 8 the figures, the
  documents; then one trial, his marking, and at the merge the key's switch checks turned on main.
- Sessions (11 Dec): live co-ordinator local_d4f793a9 (bk5-coord's worktree); Fable Analysis 37 (local_82bf02a8,
  worktree fa37) reading N2 and g2 (fa37-brief.md). Spares, each in its own worktree, remote tools off: Opus
  spare-ob-1 (local_af46d6d0), spare-ob-2 (local_04abb56f), spare-ob-3 (local_9e3d80ec); Fable spare-fa-1
  (local_c9eb66dd), spare-fa-2 (local_33dbe69d). Notes folder: side-session-notes/local_6bcc234e-4f57-4447-8ac5-71061502f257/.
- Branches: main, r6-rebuild, archive-old-engine, the price branches (reading-price, claude/opus-unpriced-1338c1), the
  data branches. Merged and r5 branches deleted 9 Dec; old worktrees removed (stray files kept in
  .claude/discussion/cleanup-2026-12-09/).

## Next
0. Round 7 (fa38-read-2 section 4; round7-trial.md, round7-merge.md): first trial 48808148065 (r6-rebuild) gates held on
   the turned key. Joined tree `round-7` 2fb1547f (step 3; dev plays equal the first trial's; with both switches off
   only `facts3.split_space`, a stored fact no play reads, differs in 71 of 82: counted met, decided by Claude, for
   ENGINE_NOTES 52 at step 9). MAIN'S KEY IS TURNED (617a19b5) for the second trial, Train batch 48820757728 from
   round-7: start no Development check or other run from main until it is read; revert 617a19b5 if it fails. Then
   step 6 readability test, step 7 his marking, step 8 the merge, step 9 documents.
1. His marking, short, at his word (11 Dec, "Short marking after trial"): the kept lists only (Fable Analysis 33 to
   35's; Men v RACK 12:22; Book v One 10:08; 7a's sixteen situations; hold's Mesmer at Men v hold 10:40;
   fa36-handover.md), after step 3. His word (11 Dec): the commentary feeds round 8: after the freeze an Opus builder
   files the HC v Men rows and makes counts 1 to 3; a Fable Analysis that has not read his rows reads them; what it
   finds goes on round 8's list with his marks and fa38-read-1 section 2's measurement.
2. His HC v Men commentary: read whole by Fable Analysis 36 (fa36-read-4-commentary.md, kept in the notes folder,
   out of the repository until the checkpoint's plays are frozen: no builder reads it). The test is four counts on his
   60 rows, after round 7's checkpoint. It is not the eight on eight DIRECTION asked for; that one stays parked.
3. Fable reads filed under docs/fable/ through fa38-read-2 (fa36's commentary part held back); WRONG-TURNS to 73.
5. For a later round's list: the clock of the "from our cap" scenarios (fa36-read-2); the same cap fault on the
   situations page (fa36-read-4, 4). R-487's bracket and R-1108 are limited by R-1112 (fa36-read-4, 1 a).

## Cautions
- Review key: f1-5317-13 is set aside under `set_aside` (R-527); re-filing set f1 with `review.py file` would bring
  its Classic grade back. f1-45cf-32's checks rewritten to the new reading.
- Relay Fable's reads and designs to him whole, never a summary.
- Local tests run on Python 3.14 (`py -3.14`, PYTHONUTF8=1); the PC's default `python` is 3.12. `moments.py all`
  hangs after 16 matches on Windows; rerun in rounds with a timeout. Never print or decode a sealed field. No engine
  change on main piecemeal (R-898); a chat changes only its lane's files (R-900). Fetch before every push.
