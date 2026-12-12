# Fable Analysis 42, read 4: the close of round 8 under the stop (12 Dec)

Nothing built, nothing run, nothing to GitHub. This read rests on `r8-cut-2.md`, the scores in `r8-cut-2/`, and main's HANDOFF at 8f12140e.

## The answers
1. **The stop applies and I hold to it.** Step 4b made run 1 worse (305 and 17, from 308 and 14), broke eight rows he marked correct, and left 441 of 1,220 records that are not one group. `r8-cut` is kept on GitHub and joins nothing.
2. **The checkpoint tree is `r8-monks` 4aa25dca plus one small step:** his order of the name stored as a fact beside the plays. That step is needed, on a branch from r8-monks, and an Opus builder can do it (section 1).
3. **Step 5 (who defends a split) moves to round 9,** first on its list. Round 8 does not wait on his set-5 marks (section 2).
4. **What round 8 does not give him, said plainly:** his rulings of today on the name (R-1129 to R-1133) and R-1134 are in no play. The plays of the checkpoint still use round 7's name, the held-base rule included. They are stored as a label only.
5. **One question for Denning** (section 6): whether round 8 closes this way.

## Read and not read
- **Read whole:** `r8-cut-2.md`; the open-check lines of `score_b_off.txt`; main's HANDOFF.
- **Not read:** `broken_rows_plays.txt`, the `rec2_*` records, any print. The builder made no positions prints for this step. Nothing below describes a position.

## 1. What goes into the checkpoint tree

**Already built and joined in `r8-monks` 4aa25dca (322 and 0, 7,040 plays):**
- `r8-push-place`: a push that ends before it starts; a lone player on a flagger going back; the place a fight is named at.
- `r8-death-facts`: NPC damage over a death's 20 s; a monk out of range at the first hit; the facts beside each small second fight.
- `fight_monks`: the backline monks on every fight of a divided team.

**One step more: the label (Opus builder, branch `r8-label` from r8-monks 4aa25dca).**
- **Why a step is needed:** his order exists only inside `main_team` behind `r8-cut`'s switch, where it also sorts records. On r8-monks the plays are cut by `main_team`, so his order cannot go there without moving plays.
- **What is built:** a second function beside `main_team`, read by nothing, holding his order as measured (together with the dead counted as apart; round the back, R-1130; the 7 Monk's part, the Prot's where there is none or he is dead, R-1131; the flags; size, R-1133; no held-base rule, R-1132; the players not round the back hold the name when nothing of two or more is left). The code is `r8-cut` 044d6e02's, copied, not rewritten.
- **What is stored:** one record key, as `fight_monks` is: for each team, stretches with from, to, who is named and which test named them. Nothing on a play; no play reads it (R-496).
- **Coverage-grid row:** "The main fight while a split is out" (a stored fact beside it, read by nothing yet).
- **What must hold:**
  - 7,040 plays the same against r8-monks; 0 changed, gone or new.
  - 322 Classic pass, 0 fail.
  - A key-by-key diff of the records shows the one new key and nothing else.
  - The 7 Monk check on the label: 93 stretches in 36 games, 3,138 s, as `r8-cut`'s run 2 gave; a different figure is reported, not mended.
- **What the builder hands in beside those:** for each game, the seconds in which the label and round 7's name disagree on a divided team, and the ten longest such stretches with replay link and time. Those are for the marking list.
- **The key:** Men v hold 13:08 (f1-572c-44) needs no rewrite if the row still stands as he first marked it (R-1129 put it back). The co-ordinator confirms that before the trial.

**The checkpoint:** one trial from `r8-label`. No Train batch. No wording.

**What the trial will show against his set-4 marks (set p5):** 3 of 13 open checks met (card 1 and card 20's two). Ten stay open: cards 6 (two), 7 (two), 8, 11, 12, 14, 17, 22. Round 8 does not close them. Cards 11 and 22 are about the name and are met by the label only.

## 2. Step 5 and step 6
- **Step 5 (who defends a split) moves to round 9.** Three reasons:
  - Its design needs his marks on set 5, which are not in.
  - It then needs a Fable design read and a Fable builder step, with a check after. That is a round's work, not a close's.
  - Defenders are counted on a split's record. Round 9 recuts that record, so step 5 built now would be built twice.
- His marks on set 5 lose nothing by waiting: they are round 9's first test.
- **Step 6 (a fight that moves into a pit, card 12) moves with it.**

## 3. The checkpoint's marking list, as this session knows it
The co-ordinator's own list may hold more; these are the items my reads and the handoff name.
1. **Ten quiet second fights,** each put as "a fight worth telling?" (R-1119), with replay link and time.
2. **Ten stretches where his order of the name and round 7's name disagree,** from the label step. He marks which name is right. This is the test table round 9 needs.
3. **Men v RACK 12:32 to 12:56** (https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map): RACK's 7 Monk and Hammer join the Ranger at Men's base. Withdrawn question 1.
4. **HC v cope 1:48 to 2:04** (https://gvg.report/report/3d0f3fc5-d078-50f8-adfa-ba7becc95a8a#map): three of HC on cope's side of the front door. Withdrawn question 2.
5. **NwAy v hook from 3:04** (https://gvg.report/report/dae60f33-00a0-5b98-ae10-69a8b5424269#map): hook's Air Ele's death told twice (Fable Analysis 41's read 2).
6. **Set 5** (who defends a split, 16 cards), on the site: his marks, whenever he gives them.
7. **The deaths with no monk in range:** measured only, by his word; nothing to mark.

## 4. What round 9's list carries for the cut

**Kept from this round:**
- **The name as a label works.** In both builds the records under the old name and under his order are the same but for the word. That part of R-1134 is shown.
- **`r8-cut` 044d6e02** on GitHub, switch off equal to r8-monks. Round 9 starts from its code or from its lessons, not from nothing.

**What was learnt, each a design fault of mine and not a tuning matter:**
1. **"On the other team's ground" cannot be told from one second.** Judged player by player, one trailing team mate takes a split's leaders off it (Men v hold 0:48). Judged by part, "more than half" starts every split late that crosses one player at a time (hold v RACK 8:42, 13:52). The old name did this job without saying so: it knew who the player came with. Round 9's cut needs who he walks with over the seconds around, not where he stands now.
2. **A record is not a group because two of his rulings pull apart.** R-1124 (2) joins players strung out on one lane though they are out of casting range; R-1094 says two groups are one only when merged. 441 records hold both. Round 9 needs his line between "strung out, one split" and "two groups".
3. **Who a newcomer joins depends on what the first players were.** RACK v hdm 0:22: two set out as a split and others follow; he marked one split from 0:22. Men v hold 10:40: the Hammer is left over from a push that broke up, and five come; he marked a split of five. "Newcomers outnumber" gets the second and breaks the first. The line is whether the first players set out as a split or were left behind.
4. **After the whole team divides in a base,** what is left is told as two records where he marked one split of four (Men v NwAy 4:22).
5. **The start-window rows** (hold v RACK 7:00, 12:58, 24:40; HC v cope 0:20): the same play, told from when it walks off or from when it crosses. It is one choice for the play readers, made once.
6. **The play readers choose a record by its kind and read the name by the second.** About 300 split plays come and go with the name though no record moves. Until `split_plays` and `push_plays` take a play from the record, no new name can go into the plays, whatever the cut.

**How round 9 should go, so it does not repeat this:**
- **First a test table from his marks,** before any design: every row he marked that fixes when a split starts, who is on it and when it ends. The 25 or so rows the two builds moved are its core, with the ten stretches of the marking list.
- **Then the readers** (lesson 6), on the record as it is.
- **Then the cut,** designed against the table, with lessons 1 to 4 as its questions. Any that a mark does not settle goes to him as an a or b with a print.
- **The same stop:** one build, and if it breaks rows he marked, it does not go on.

## 5. The standing check of earlier rulings
- **R-1134 (his yes to step 4) is not met in round 8.** It goes to round 9. He should hear that in plain words.
- **R-1123 and R-1129 to R-1133 are in the label only.** The plays of the checkpoint use round 7's name: size still decides an uneven divide, and the held-base rule he removed (R-1132) still names. No ruling of his is contradicted by a new build, but none of these is yet in a play.
- **R-1124 (2) against R-1094** (lesson 2) is the one place where two of his rulings need a line between them. It waits for round 9's table, so that it is put to him with marked plays and prints, not in the abstract.
- **Nothing else found.**

## 6. One question for Denning

**How does round 8 close?**
- What happened: step 4 (a split's plays cut by where its players stand, with the name only a word on it) was built twice today. The second build made more of your marked rows fail than the first, so by the rule I set beforehand it stops. The idea held in one respect: the name no longer moved any record. The cut itself is not right yet, and the faults are in my design.
- What round 8 then holds: the push and place fixes, the death facts, the monks on every fight, and your order of the name stored beside the plays as a fact. The plays themselves still use round 7's name. Ten of the thirteen open checks from your set-4 marks stay open.
- **a)** Close round 8 on that: one small builder step for the label, one trial, then your marking. Step 4, step 5 (who defends a split) and the fight that moves into a pit go to round 9, which starts from your set-5 marks and the marking list.
- **b)** Keep round 8 open for step 5: wait for your set-5 marks, design and build who defends a split on today's records, then the trial.
- **Recommendation: a.** Step 5 built on today's records would be built again when the record is recut, and a round that keeps growing is how this one got stuck.

## Decided by Claude (his to overrule)
- `r8-cut` joins nothing in round 8 and is kept.
- The label is a stored fact read by nothing, built by copying r8-cut's code onto a branch from r8-monks.
- The ten longest disagreements between the two names go on the marking list.
- Round 9's order: the test table, the readers, then the cut.

## Not done
- No print was read for this step, because none was made; the lessons of section 4 rest on the builder's tables and the records.
- Three rows of the second build were not traced by the builder (Dz v Team 6:44, Men v NwAy 14:16, the line in `flag_plays`); they go to round 9 untraced.
- I did not check that the label's code runs unchanged apart from the cut; the builder's 7 Monk figure is the test.
