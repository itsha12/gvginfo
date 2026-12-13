# Fable Analysis 50, read 1: his answers on the five owed rows (13 Dec)

Nothing built, nothing on GitHub. Main at c4159893, `round-8` at 94209039. I changed no file in the repository.

**The three things that matter most:**
1. **Three of the five rows are not read wrong.** With his words of 13 December, hold v RACK and Dz v Team are fine as the engine reads them. Men v hold was never read wrong: the engine has the Ranger and Ritualist 2 defending and the Hammer joining at 5:24, which is what he says. Our check asked for it in a form the plays do not use.
2. **Two rows stay owed, on the engine:** HC v cope 1:58 (it counts the AoB Derv and leaves out the Stand Mes) and Men v RACK 3:42 (it leaves out the 8 Monk). The owed list goes from five to two.
3. **The landing question is still open, now for two rows.** He answered the rows and did not pick a or b. It is restated in section 4. Recommendation unchanged: a.

## 1. Was the question the right one? Row by row

**It was the right question for two rows and the wrong one for three.** Fable Analysis 47 told him five rows were "still read wrong" and said in its own section 7 that it had not looked at which check fails or at the engine's play. I looked. What the engine reads is from two stored runs of the 82 development games: main's engine (`main_dev.json`, step J) and `round-8` (`join_dev.json`, step A's run of 12 Dec 22:12). The two agree on all five splits, play for play.

| Row | The engine reads (main and round 8 alike) | His set-5 mark, as the check was written | His words of 13 December | Now |
|---|---|---|---|---|
| **hold v RACK 24:54** (f1-d492-64) | RACK's **Prot and Water Ele** defend, two against hold's three (Fire Ele, Air Ele, Mesmer), 24:54 to 25:08 | Nobody of RACK defends ("8 and 6 were going back to defend but the split never engaged ... I don't think they ever counted as 'defending'") | "who does it say defends? if it says 6 & 8 that is fine" | **Passes.** The check is corrected by his new words. |
| **HC v cope 1:58** (f1-3d0f-13) | HC's **Mes/A, 8 Monk and AoB Derv** defend, three against three, from 1:58 | Mes/A, Stand Mes and 8 Monk; "AoB not defending, does not influence split at all" | "the AoB derv does NOT defend" | **Fails on the engine.** Owed. |
| **Dz v Team 7:50** (f1-15a2-24) | **Six** of Dz (Monk 1, Prot, Mesmer, 8 Monk, Monk 2, Monk 5) against Team's Warrior, told as a collapse from the main fight, 7:50 to 8:04. A second play beside it, 7:42 to 8:04, says the whole team turned for it and did not reach it (full collapse) | Four, not six; "Full team was collapsing. Never got in range to defend because split died too fast" | "it was a collapse so if it says 6, that is fine" | **Passes.** The check is corrected by his new words. |
| **Men v RACK 3:42** (f1-45cf-11) | Men's **Hammer B and Mes/A** against RACK's Ranger, 3:42 to 4:10. No 8 Monk | Hammer B, Mes/A and 8 Monk | "yes. Men's Hammer, Mes/A and 8 Monk defend." | **Fails on the engine.** Owed. |
| **Men v hold 4:58** (f1-572c-23) | Men's **Ranger and Ritualist 2** defend hold's three from 3:02; "**Hammer joins the defence** ... at 5:24: 3 v 2 becomes 3 v 3" | Ranger, Ritualist 2 and Hammer, "warrior only defends for the last part" (of 4:58 to 5:28) | "yes, Men's Ranger, Ritualist 2 and Hammer, the Hammer only at the end." | **Passes on the engine. The check failed on its own form.** |

**His question on hold v RACK, answered directly: it says the 6 and the 8.** RACK's Prot is party slot 6 and RACK's Water Ele is party slot 8 (`data/matches/2026-11.json`; the 8 is his own character). The play reads "RACK against hold's split by the back door: 2 (Prot, Water Ele) against three players", 24:54 to 25:08. `round-8` also stores both as having stood at their own front footmen from 24:54 to 25:04, "the split left first". So by his words it is fine as it is.

**Men v hold, why the check failed.** The check wanted one play that names all three. The engine tells the two who defend throughout on the split's own play and the Hammer on a play of his own when he joins (5:24, four seconds inside "about 5:20 to 5:28"). The reading is his; the form of the check was ours. When the check was written on 12 December its note said the row then showed "Ranger, Hammer; 3 v 3 from 6:22". That was the row as shown to him earlier, not what main's engine reads today.

**Men v RACK, what the miss is.** The engine has the 8 Monk defending this same split until two seconds before the window: he fights RACK's Hammer from 3:22 to 3:40, and the play before (3:08 to 3:44) reads "2 (Mes/A, 8 Monk) against two players". When RACK's Hammer is gone the split is the Ranger alone, the play is cut again at 3:42, and the 8 Monk is dropped: he is 1,870 to 2,140 from the Ranger until 3:54 and within casting range for one second, 3:57 (step C's print). The stored label for the whole split names exactly his three: Hammer B, Mes/A, 8 Monk. So the engine does not lack the player; it loses him where it cuts the split into stretches by its numbers.

**HC v cope, what the miss is.** `round-8`'s stored label already reads this one as he does: Stand Mes engaged from 1:58 to 2:16, AoB Derv not before 2:30. The plays still read the old defenders. This is the row step F was for.

## 2. The checks to rewrite, and the owed list

**Tested, not only reasoned.** I scored a scratch copy of main's key (outside the repository), with the three checks below, against both runs. Both read: **320 pass, 2 fail** (f1-45cf-11 and f1-3d0f-13); split rows 85 of 87; every other kind whole. No other row moved.

The key is written on main only, by whoever the co-ordinator gives it to, with his words verbatim (R-452). For each of the three: the set-5 words stay in `why`, his 13 December words are added beside them whole, and the row's `note` ("fails until step 5 is built") is replaced.

1. **f1-d492-64, hold v RACK.** His new words: "who does it say defends? if it says 6 & 8 that is fine". Both readings now pass: nobody, or the Prot and the Water Ele. The check that passed in the test: no defender play of RACK in 24:54 to 25:16 with a count of defenders other than none or two (`none`, `want: {"defenders": [1,3,4,5,6,7,8]}`). The old check (no defender play at all) is retired with the date and his words.
2. **f1-15a2-24, Dz v Team.** His new words: "it was a collapse so if it says 6, that is fine". The check that passed: a defender play of Dz in 7:50 to 8:04 that says collapse, names Monk 1, Prot, Mesmer and 8 Monk, and counts four or six defenders (`scenario~: "collapse"`, `defenders: [4, 6]`). The "exactly four" check is retired.
3. **f1-572c-23, Men v hold.** His words are unchanged and confirmed ("yes ... the Hammer only at the end"). Three checks in place of one, all passing: the defender play over 4:58 to 5:28 names the Ranger and Ritualist 2 and no third; a play that starts between 5:14 and 5:28 says the Hammer joins the defence; no defender play over 4:58 to 5:12 names the Hammer.

**The owed list shrinks to two.** `data/model/owed_rows.json` (on `r9-gate`) loses f1-d492-64, f1-15a2-24 and f1-572c-23 in the same step as the key, as step J's gate asks ("OWED ROW NOW PASSES ... strike it"). It keeps:
- f1-3d0f-13, HC v cope 1:58: HC's Mes/A, Stand Mes and 8 Monk defend; the AoB Derv does not.
- f1-45cf-11, Men v RACK 3:42: Men's Hammer, Mes/A and 8 Monk defend.

Every score then reads "320 pass, 2 fail", both owed by the defence in the plays.

## 3. What else this changes

- **The defence print (K): its target is smaller and two of its four readings lose their reason.** V1 (step F as built) and V3 (today's, less players on their way who never stood or engaged) both came from his set-5 cards 1 and 8. He now accepts the engine's reading on both. No Classic row asks any longer that a player "coming" be taken out of the defenders. That leaves two things for a reading to do: the HC v cope swap (the label does it) and keeping the 8 Monk at Men v RACK 3:42 (no reading does it). K is scored against the rewritten key, or its counts are read wrong.
- **One addition to K's print, no new reading:** for Men v RACK 3:22 to 4:00, the 8 Monk second by second (where he stands, in whose way, whom he casts on) and the reason the play is cut at 3:42. Fable Analysis 47 asked for him "under each: is he given". The question underneath is whether a player who has defended a split is still its defender when one of its players leaves and he stays at home. That is put to nobody until the print shows what he did in those twenty seconds.
- **F's diagnosis stands, and is stronger.** F went wrong by reading "standing at home in the split's way" as coming, against R-512. His answer on hold v RACK goes the same way as R-512: two players who stood at their own footmen and never fought may be told as defending. I do not read it as more than that: he said the reading is fine, not that they defended. So the checks accept both.
- **His R-512 examples: nothing changes.** None of his five answers touches them. Today's engine passes them (F broke three of them, and F is stopped).
- **Card 12's known state changes.** Step F reported "its Hammer counts in the label only from 5:28". The plays have him from 5:24. Neither is against his words.
- **The trial:** nothing changes. The gate reads the list; with two rows on it the gate passes as before.
- **R-494:** still binds. Two Classic rows are read wrong, and the defence is the first work on splits.

## 4. For Denning

**1. May round 8 go onto main while two of your marked rows on who defends a split are still read wrong?**

What it is. You answered the five rows. Three are settled by your answers and need nothing built: hold v RACK (the engine says the 6 and the 8, RACK's Prot and Water Ele, which you said is fine), Dz v Team (it says six, as a collapse, which you said is fine), and Men v hold (the engine already has the Ranger and Ritualist 2 defending and the Hammer joining at 5:24; our check was wrong, not the reading). Two are still read wrong:
- **HC v cope 1:58 to 2:28** (https://tolkano.com/match/1793739866203515 at 1:58): the engine counts HC's Mes/A, 8 Monk and AoB Derv. You say Mes/A, Stand Mes and 8 Monk; the AoB Derv does not defend.
- **Men v RACK 3:42 to 4:12** (https://tolkano.com/match/1793648539626584 at 3:42): the engine counts Men's Hammer and Mes/A. You say the 8 Monk too. The engine has him defending this split until 3:40, while he fights RACK's Hammer, and drops him when the Hammer is gone and only the Ranger is left.

What the data says. Main's engine today reads both the same wrong way; round 8 changes neither. Your rule (R-494) says a Classic row read wrong is fixed first, and no round has gone onto main with one failing.

- a) Round 8 goes onto main now, with these two named as owed. The defence stays the first work on splits.
- b) Nothing from round 8 goes onto main until both read as you marked them.
- Recommendation: a. Holding round 8 back fixes neither sooner, and main reads them wrongly either way.

**Said, yours to overrule:** on hold v RACK and Dz v Team the checks will accept both readings (nobody or the 6 and the 8; four or six as a collapse), since you said the engine's is fine and did not withdraw your set-5 words.

## 5. Decided by Claude in this read (R-899)

- The three checks are rewritten as in section 2; their forms are the ones tested.
- The Hammer's join in Men v hold is checked between 5:14 and 5:28, around his "only at the end" of a window that closes at 5:28.
- K is scored on the rewritten key and gains the Men v RACK print of the 8 Monk.
- No question to him on why the 8 Monk still defends at 3:42 until that print is read.

## 6. Not checked

- I ran no engine. The plays are from two stored runs of 12 December; `round-8` has not moved since (94209039), main's engine has had documents only.
- Step H's mend (`r9-jobs-mend`) is not in either run. It touches flag plays; I did not check that it leaves these five splits alone.
- I did not watch the replays. Where the 8 Monk stands from 3:42 to 3:54 is from step C's distances, not seen.
- That the Water Ele is RACK's only player his "8" can mean: from the party slots in `data/matches`, and his own character is in slot 8.
- The check forms were tested on these two runs only, not against step F's run or K's readings.
- The scratch key and scores are in my scratchpad (`C:\Users\jhenr\AppData\Local\Temp\claude\s\730144213199\scratchpad\key_fa50.json`, `score.txt`), which can be cleared.
