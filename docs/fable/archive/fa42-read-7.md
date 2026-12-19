# Fable Analysis 42, read 7: step 5 after its stop; a sixth marking set (12 Dec)

Nothing built, nothing on GitHub. Read: `r8-defend.md` with `diag1.txt`; `r8-name-stretches.md` and the twelve prints (first, middle and last reading of each); the label's code on r8-label (the lines of its tests). Two prints of my own (main's engine): cope v Team 2:30 to 3:44 and hdm v hook 7:10 to 8:36. No question for Denning beyond the set.

## 1. Step 5, in GvG terms

**What failed, and whose it is.** The design's, in three places. The build did what the design said.

1. **I took the defenders for a fact beside the play. In the engine they cut the play.** A split's play is told in phases, and a new phase starts each time the number defending changes (3 v 2, then 3 v 3). So a new reading of who defends moves where every phase starts and ends, and with it the numbers plays, the job, the answer and the call: 2,453 plays changed, 1,218 gone, 1,084 new, 25 Classic rows failing. My "only the defence keys may differ" could not hold. Cutting a split's phases is part of step 4, the cut.
2. **The cards' test was fed too little.** A stay needs 12 s, and I fed the function only the card's 30 s. Cards 12 and 14 fail only for that (the Hammer arrives at the window's last second; the 8 Monk's stay began before it). Fed the split's whole life they are met.
3. **Two clauses were wrong on the facts:**
   - *The healer clause* (card 9, Men v RACK 3:42). Men's 8 Monk lands no heal. He stands at Men's front door about 1,900 from RACK's Ranger for 14 s, beside the Mes/A, while the Hammer B kills the Ranger. He defends by standing with the defenders, ready, not by a heal that was never needed. That is card 1's own rule from the other side: he said he would have counted RACK's two had the defence engaged.
   - *The one-fight exclusion* (card 10, HC v cope 0:46). HC's Ranger comes to cope's front door 2,200 from the flag stand, where both teams stand. cope's Hammer A walks over and hits him, still within casting range of three of HC's others for the first seconds, so the exclusion throws him out, and the Mes/A and 7 Monk with him. A player who hits the split is on the split, whoever else is near.
   - Card 8's Monk 1 (in range for the split's last two seconds, given to the main fight by the collapse's sorting, R-519) and card 3 stay unmet. I do not mend them (R-465).

Also: `came` as built is too wide to mean anything (2,034 entries, 1,561 "turned back", a runner going home among them).

**Can the defenders be a stored fact that moves no play? Yes, and that is the next step.** As the name's label was stored: the split's phases keep today's reading of the defence, untouched, and the new reading is stored beside each split play, read by nothing. It becomes the play's defence when the cut is built, because the phases are the cut's. The cards are then met as a fact, not yet in a report, and that should be said to him plainly.

**The next builder step** (the same Fable builder, one step, on `r8-defend`):
- `split_plays` reads the defence as on r8-label; every phase, `t1`, job, answer and call as on r8-label.
- The new `defence` is called once for each split record, fed the record's players over its whole life, and stored on the record as `defence_label`: each defender's stretches (who, from, to, whether he engaged, stood or healed).
- Two changes to it, from section 1.3: a player within casting range of an engaged team mate, and of none of the attackers' other players, counts with him (the defenders' group; a monk standing with them); and inside the one-fight exclusion a player whose own hit or cast is on a split player counts on the split for those readings.
- `came` is kept only for players who left a fight with the attackers' other players, or stood at home; stored, marked not ready.
- **Must hold:** 7,040 plays, 0 changed, 0 gone, 0 new against r8-label; Classic 317 and 5 as on r8-label (the five are rows now carrying his set-5 words, which only the cut can pass; they are named in the hand-in and stay failing until then); the record's diff shows `defence_label` and `came` and nothing else.
- **Handed in:** the fifteen cards read from `defence_label` over each card's window, every player's stretches.
- **The stop:** a play that moves, or a Classic row that changes either way. The cards have no stop this time: I read the result. Expected: all but cards 3 and 8; a card beyond those two that fails comes back named, not mended.

**For the co-ordinator, f1-d492-64:** it cannot pass as written on any branch that still tells the old defence. Its row should check his set-5 words only (nobody of RACK defends), and it is one of the five that wait for the cut.

**For the table (`r8-table`):** the fifteen cards' defenders go in as lines ("at this second these players defend this split"), so the cut is designed with the phases in view.

## 2. A sixth marking set: the main team's name, ten cards

From the twelve stretches. Two are left out:
- **Stretch 4** (Men v hold 13:52 to 15:06) is the play of R-1129 a minute on: the 7 Monk, Ritualist 2 and AoB Derv at hold's back door with the rest strung out behind. He has ruled it; it is not asked again (R-1128).
- **Stretch 10** (hdm v hook 8:24 to 8:40) is a fault of the label, not a question. My print: hdm's four (8 Monk, Air Ele, Fire Ele, Mesmer) have been round the back in hook's base since 7:10. At 8:26 they step off hook's ground on their way out and for 14 s the label names them the main team by size. A split does not become the main team by walking home (R-1133's own cases). It goes to the cut's list under lesson 1 (the ground cannot be told from one second).

**The form of every card:** line 1 the game, hall, Tolkano link and time (ours beside it); line 2 the two or three parts and where each stands; the question "Which part is <team>'s main team?"; the choices; a last choice "neither, or depends on" with the reason box. Hidden detail: the print (`r8-name-stretches/NN-….md`), the replay link, which test the label used and which part round 7 named. The choices do not say which is the label's.

| # | Line 1 | Line 2 | Choices |
|---|---|---|---|
| 1 | hdm v Men, Uncharted Isle. Tolkano https://tolkano.com/match/1792268622438647 at 4:58 to 6:06 (our 4:58 to 6:06). Replay https://gvg.report/report/368cb5d2-f517-5137-ae27-0607789747a8#map | Men's Hammer, Ranger, Prot and 8 Monk are at home in Men's pit against four of hdm at Men's back door. The 7 Monk, AoB Derv and Mesmer are at the flag stand against four of hdm. The Ritualist is between. | a) the three at the stand with the 7 Monk; b) the four at home |
| 2 | ohno v Book, Corrupted Isle. Tolkano https://tolkano.com/match/1789331959569411 at 14:39 to 15:39 (our 14:38 to 15:38). Replay https://gvg.report/report/9eb315c2-bb0f-54aa-ae59-20db911cdbed#map | ohno's 7 Monk, Hammer A and Prot are at Book's front door. The 8 Monk, Air Ele, Hammer B and Monk 4 are at home at ohno's back door and pit, where Book's Dervish and 8 Monk come. | a) the three at Book's front door with the 7 Monk; b) the four at home |
| 3 | Men v HC, Corrupted Isle. Tolkano https://tolkano.com/match/1793648539626586 at 18:54 to 19:26 (our clock) (our 18:54 to 19:26; Tolkano's clock may be a few seconds off here). Replay https://gvg.report/report/faec428a-5b92-54d1-a28c-b79c7f27cfcf#map | Men's 7 Monk, Hammer A and Ranger are at HC's front door against three of HC. The 8 Monk, Prot, Hammer B, Mesmer and Monk 4 are at the greater stand against five of HC. | a) the three at HC's front door with the 7 Monk; b) the five at the stand |
| 4 | cope v Team, Isle of Jade. Tolkano https://tolkano.com/match/1792702041667874 at 3:23 to 3:49 (our 3:22 to 3:48). Replay https://gvg.report/report/427c825b-7e7f-54f4-aba9-7de41c9fcbaf#map | cope's 7 Monk, Prot, Mes/A and Stand Mes 2 (Stand Mes 1 from 3:32) are round the back at Team's back door; Team has two dead. The 8 Monk and Hammer are at the greater stand. The AoB Derv is at home. | a) the four or five at Team's back door with the 7 Monk; b) the 8 Monk and Hammer at the stand |
| 5 | Apes v cope, Uncharted Isle. Tolkano https://tolkano.com/match/1792700243996287 at 4:00 to 4:34 (our 4:00 to 4:34). Replay https://gvg.report/report/ce7e957d-b8a2-5c04-a7cf-b0e4f3fa5816#map | cope's 8 Monk, Hammer, Ranger, Prot and Mesmer are round the back at Apes's back door. The 7 Monk (field, cope's side), the AoB Derv (cope's back door) and the Necromancer (greater stand) each stand alone. | a) the five round the back; b) the three who are not, though apart from each other |
| 6 | NwAy v SKT, Isle of Solitude. Tolkano https://tolkano.com/match/1789675588805767 at 12:30 to 14:06 (our clock) (our 12:30 to 14:06; Tolkano's clock may be a few seconds off here). Replay https://gvg.report/report/457b3a21-b67f-5164-a70d-adfd73423fcf#map | SKT's AoB Derv, Ranger, Mesmer, Prot and Ritualist are at NwAy's front door against five of NwAy. The 7 Monk, Hammer and Necromancer are in the field against NwAy's Hammer, Mes/A and 8 Monk. | a) the three in the field with the 7 Monk; b) the five at NwAy's front door |
| 7 | 옷옷옷옷 v Men, Isle of Jade. Tolkano https://tolkano.com/match/1792097437119687 at 3:14 to 3:34 (our 3:14 to 3:34). Replay https://gvg.report/report/26fe2851-0355-5e98-a698-eed9daf582a9#map | 옷옷옷옷 (Mes/A dead) goes into Men's base in two parts: the 8 Monk, AoB Derv and Dervish by the front door with the Stand Mes; the 7 Monk and Prot by the back door, where all of Men stand. The Hammer is behind at the greater stand. | a) the 7 Monk and Prot; b) the 8 Monk's part |
| 8 | NwAy v Men, Uncharted Isle. Tolkano https://tolkano.com/match/1790011069779555 at 12:44 to 12:56 (our clock) (our 12:44 to 12:56). Replay https://gvg.report/report/d6ef0b00-a841-55ac-a976-4eca9f15c175#map | Men's Hammer, AoB Derv, Ranger, Mesmer and 8 Monk are together in the field. The 7 Monk and Prot are a pair apart from them, the 7 Monk falling back to Men's front footmen. | a) the five with the 8 Monk; b) the 7 Monk and Prot |
| 9 | RACK v chic, Imperial Isle. Tolkano https://tolkano.com/match/1794025541817445 at 26:48 to 27:18 (our 26:48 to 27:18). Replay https://gvg.report/report/bb669b6f-5c52-589e-a4ed-1c621556c9a4#map | RACK's 7 Monk, Hammer A and Ranger are in chic's pit. The 8 Monk and Mes/A are at home in RACK's pit against three of chic. The Hammer B and Stand Mes are at the flag stand. | a) the 8 Monk and Mes/A at home; b) the Hammer B and Stand Mes at the stand; c) the three in chic's pit with the 7 Monk |
| 10 | BcS v hook, Isle of Weeping Stone. Tolkano https://tolkano.com/match/1789076134458009 at 16:37 to 16:57 (our 16:36 to 16:56). Replay https://gvg.report/report/25a90723-16b6-533d-a15d-570d9901c8a7#map | BcS (Ritualist dead): the Dervish, Mesmer and Prot are in hook's pit. The 8 Monk and Air Ele are at BcS's front door, then the stand. The 7 Monk is alone at home. The Fire Ele is alone at hook's back door. | a) the three in hook's pit; b) the 8 Monk and Air Ele; c) the 7 Monk at home |

**What each card tests, for the co-ordinator (not shown on the card):**
- Cards 1, 2, 3, 6: R-1131 (the 7 Monk's part, at home or away) against a larger part: at home defending (1, 2), at the stand (3), pushing a door (6). Card 6 matters most: in the same game at 14:50 he marked SKT's five at NwAy's front door as the main team (R-421's case). If he says b on card 6, R-1131 has an exception for a push of five; if a, the earlier mark at 14:50 is the one to look at again.
- Card 4: R-1130's reach. The label names the part round the back the main team here, because it holds the 7 Monk and the team had stood together before it went round (my print: all eight together at 2:30; five round the back by 2:50). By R-1130's own case (hdm v hook 0:08, where the five with the 7 Monk and Prot were the split) the answer would be b.
- Card 5: the label's mend "when every part of two or more is round the back, the players who are not hold the name, though scattered" (first read at Men v hold 10:40).
- Card 7: R-392 (a dead main team's name) on a team crossing into a base in two parts.
- Card 8: the label's hold of a told name against R-1131 for 12 s while the 7 Monk falls back.
- Cards 9 and 10: three parts and none of them with a clear claim; card 9 is a Lord push in the last minutes with the 7 Monk on it.

**Lessons 2 and 3 of the cut are not folded in.** Their questions rest on RACK v hdm 0:22 and on the two-lane cases, and I hold no print of those; they wait for `r8-cut-prints.md`.

## 3. The standing check of earlier rulings

- **R-1135, R-1134:** in force; the cut's chain as read 5 set it, with the defence's phases now named as part of the cut.
- **R-512** (standing between the split and what it came for): the step that replaced its line in DEFINITIONS on `r8-defend` "marked not accepted" stays so; the line on main is unchanged until the cut.
- **R-519** (the collapse's sorting) is what keeps card 8's Monk 1 out: reported, not mended; it goes on the cut's list with the table's line for card 8.
- **R-1128:** stretch 4 not re-asked (R-1129).
- **R-1130 against the label** at cope v Team 3:22 (card 4), and **R-421's case against R-1131** at NwAy v SKT (card 6): each is a later reading of the same shape the other way, so each goes to him as a card, as R-1128 (3) asks.
- **R-1133** (a split with the 8 Monk stays the split): the label breaks it at hdm v hook 8:26 for 14 s; a fault for the cut, not a ruling to ask.
- **R-494** (a failing Classic row is fixed first): the five rows failing on r8-label fail because the key now holds his set-5 words. They are his newer marks, they can pass only with the cut, and they are named at every score until then.
- **R-496:** `defence_label` and `came` are read by nothing.

## 4. Not checked

- The twelve prints were read at three readings each, not whole; the cards' second lines are from those readings and the builder's reading-by-reading lists.
- Tolkano's pages were not opened; on cards 3 and 6 its clock may be a few seconds off (the builder's note).
- Whether the two changes of section 1 meet cards 9 and 10 is the builder's to show.

## 5. Questions for Denning

None beside the ten cards.
