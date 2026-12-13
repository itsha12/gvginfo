# Fable Analysis 42: hand-over to the next Fable Analysis (12 Dec, after read 8)

For a fresh Fable taking the design reads of round 8. Read this, then `fa42-read-8.md`, then only what a task needs. The co-ordinator's brief for your first read comes separately; this file is state, not instruction.

## How the reads work
- One wake per read: a brief or hand-in in this NOTES folder, one file handed in here (`faNN-read-N.md`), one line to the co-ordinator, nothing to GitHub, no build, no git beyond a detached checkout of main to read.
- Every match moment put to Denning carries its replay link and time; every question that describes positions is checked against a print first (R-1128). Questions are a/b with a recommendation, at most three a read.
- Scratch scripts live outside the repository. `at.py` (players of a team by group, with place, at home, round the back) is in my scratchpad and may be gone; the builders' `pos.py` in `r8-defenders-set/scripts/` does the same job. Local runs: `py -3.14` with `PYTHONUTF8=1`.
- Never decode a sealed field; never open `fa36-read-4-commentary.md` or `.claude/discussion/`; no report wording this round; Denning is the only name in the repository.

## Where round 8 stands
- **Base:** `r8-label` c4f54856 (push and place fixes, death facts, monks on every fight, his order of the name stored as `name_label`, read by nothing). 7,040 plays; Classic 317 pass and 5 fail on main's key (the five are rows rewritten with his set-5 words on who defends; they pass only when the defence reaches the plays).
- **The test table:** `r8-table` 3fda0071, `data/model/cut_table.json` and `tools/golden/cut_table.py`. 252 lines of his marks on who is away; r8-label meets 245. Set 6's name lines were being added.
- **`r8-cut`** (044d6e02): my cut by place, stopped twice (305/17, then worse). Kept, joins nothing. Read 8 gives it up as a design.
- **`r8-defend`** (bc5817d9): step 5 as first built moved 2,453 plays, because a split's phases are cut by its defenders. Being rebuilt to store the new defence as `defence_label`, read by nothing, plays exactly as r8-label (read 7).
- **Running beside it, each one file, moving no play:** spike setups (`execution.py`), flag drops (`flagstate.py`), NPC kill speed (`npcpower.py`). The fetch of November and December replays (not trained).
- **Proposed in read 8, not yet started:** the name step on `r8-name` (his order as amended by set 6 becomes the name the plays read; two runs, A and B, for question 1). Then the defence into the phases, step 6, the checkpoint.

## His marks and what they settled
- **Set 5 (who defends a split):** a defender engages the split (casting range); standing off or walking back is not defending if the defence never engages; a full collapse counts everyone who arrives; a collapse that never arrives is told as coming, not defending; a main-fight player the split walks past is not a defender; defenders come and go inside a split. Read 5, section 1; read 7, section 1 for what the first build got wrong.
- **Set 6 (the name):** the 7 Monk's part is the main team at the stand, at an enemy door, round the back and in the enemy pit (cards 1, 2, 4, 9, 7); with two backline monks the rule does not hold when the monks are apart (card 6); a team can have no clear main team (cards 5, 10); a part in the enemy pit without the 7 Monk is a split. Read 8, section 1.
- **Rulings since read 1:** R-1129 to R-1135. R-1131 is to be amended by card 6; R-1130 is question 1 of read 8.

## Open with Denning (read 8's three questions)
1. R-1130 against cards 4 and 9: is the 7 Monk's part round the back a split only while the rest fights at the stand (a, recommended), or is hdm v hook 0:08 a rare case by eye (b).
2. Men v RACK 12:32 to 12:56: the 7 Monk and Hammer join the Ranger at Men's front door while five with the Prot stay home: split as he marked in November (a, recommended), or main team by R-1131 (b).
3. HC v cope 1:48 to 2:04: four at the stand with the 7 Monk the main team and three at cope's front door a second split (a, recommended), or the three the main team (b).

## Waiting, not yet asked
- **Two doors, two splits (R-1124 (1))** against his mark at Men v NwAy 14:38 (the Hammer at the front door, the Dervish at the back, one split). Needs a card; the print is `r8-cut-prints/positions/` f1-c19f-36. Four table lines stay unmet until then.
- **Set 5's card 16** and **set 6's cards 3 and 8** were not watchable; not asked again unless the link is the fault.
- **Group 2** (read 6, section 3) comes after the checkpoint, because it reads plays he has not yet marked (R-496). Designs I offered ahead: the chase of a split that has left (after the defence is in), a flag carried into a fight (after the flag drops are in).
- **Warrior's Isle and Burning Isle:** nothing to ask until counted matches on them are stored; read 8, section 3.

## What I got wrong, so it is not repeated
- **Designing a new layer without checking what the old one already meets.** The old cut meets 245 of 252 lines of his marks. Ask for the table's baseline before designing a replacement of anything.
- **Assuming a fact is beside the plays when the plays are cut by it.** The defenders cut a split's phases; a test of "only these keys may differ" must be checked against how the reader uses the fact before it is written into a brief.
- **Feeding a test less than the reading needs.** A 12 s stay cannot be judged in a 30 s window cut at both ends.
- **Reading his (a) on a card more literally than the facts bear.** Check each named player against the print (heals, hits, places) before turning a mark into a clause.
- **Storing a new reading read by nothing first** (the label, `defence_label`, jobs A to C) has worked every time: plays the same, one new key, his eye at the checkpoint.

## Files of mine in this folder
`fa42-read-1.md` to `fa42-read-8.md`, this file. The briefs are `fa42-brief.md`, `fa42-read-2-brief.md`, `fa42-read-5-brief.md`; later reads were briefed in the co-ordinator's messages.
