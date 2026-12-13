# Fable Analysis 42, read 5: round 8 goes on (R-1135). Step 5 from his set-5 marks; step 4 again (12 Dec)

Nothing built, nothing on GitHub. One print made by me this read (positions, main's engine at 726546a4, five games; listed in section 6). No question for Denning: his marks settle step 5.

## 1. What his set-5 marks say, in GvG terms

Thirteen cards newly marked, two settled from set 4 (cards 3 and 6), card 16 not watched. Eleven times he chose "exactly those within casting range of the split in the 30 s". The three that are not a plain (a), and the four notes, give the rule:

1. **A defender is a player who engages the split.** Engaging is coming within casting range of a split player. Standing off, or walking back, is not defending if the split is never engaged (card 1, hold v RACK 24:54: RACK's Prot and Water Ele walked back, nobody came within range, nobody defends; "If defenders eventually got into pit and prevented hold's, I would have said 6 and 8 defending").
2. **One who sets out and does arrive counts.** Card 13 (옷옷옷옷 v RACK 6:00): six of 옷옷옷옷 leave RACK's pit at 6:00, and "all 8 players end up killing the split". My print: at 6:30 all eight stand in their own pit with RACK's five; RACK's Ritualist is dead by 6:40, the Hammer and 8 Monk by 7:00. Three of the eight (Monks 3, 4, 5) are not within casting range of a split player until the window's last second, and he still counts them.
3. **One who sets out and never arrives does not count, but the collapse is to be told.** Card 8 (Dz v Team 7:50): four defend; "Full team was collapsing. Never got in range to defend because split died too fast, but if he lived longer, should identify full team collapse." So "coming" is a fact of its own beside "defending".
4. **A player of the main fight whom the split passes is not a defender** (card 5, HC v cope 1:58: the AoB Derv fights at cope's front door until about 2:22; at 2:28 HC's six pass cope's Hammer B and Prot at the greater stand for two seconds; he goes home to defend only from about 2:40). Cards 3 and 6 (set 4) say the same of hold's Mesmer and of BcS's Monk 4 and 7 Monk.
5. **A monk who heals the defenders defends**, though he is hardly in range himself (card 9: Men's 8 Monk, one second in range, but he leaves Men's main group with the Hammer B and Mes/A as their monk; card 10: cope's 7 Monk; card 6: BcS's Prot, 9 s of heals on the defenders and no act of his own).
6. **Defenders come and go inside one split** (card 12: the Hammer "only defends for the last part", from 5:28; card 2: hdm's Prot from 1:13; card 7: on the attackers' side, Men's Prot joins the split about 12:02 and leaves about 12:23; my print agrees to the reading).
7. **A split at a door and in the pit of one base is one split** at 1,800 and 3,200 apart (cards 14, 15: one defence for both groups). Card 16 (6,100 apart) is unmarked, so R-1124's "strung out in one base" has no mark at that distance.

Today's reading (r8-label; `jobs.py` `defends`) differs in three ways: its reach is 1,600 or 2,600, not casting range; it counts a player standing between the split and his pit whether or not anyone ever engages (R-512); and a phase names "the n who were there most", which loses who came when. By the cards' text today meets about seven of the fifteen (4, 10, 11, 14, 15, likely 2 and 7; not 1, 3, 5, 6, 8, 9, 12, 13).

## 2. Step 5: the design, for one builder step

**Coverage-grid row:** "Splits and their answer" (who answers a split, and with how many). The stored "coming" fact also feeds "The main fight while a split is out" (a player who has set out is gone from the main fight's numbers), but nothing reads it there this step.

**Branch:** `r8-defend`, from `r8-label` c4f54856. One Fable builder, one step. Files: `jobs.py` (`defends` and what it calls); `common.py` only if a constant is needed. No new `.py` in `tools/replay_analysis/`.

**A. One function, fed the split's players.** `defence(team, split players by second, t0, t1)` returns, per player of the defending team, his stretches and their kind. It takes the split's players as an argument and never asks the name or the record. `split_plays` calls it with the record's players. This is why the step is safe if the cut is redone: a new cut changes what is passed in, not the function; only the run and the Classic score are redone, and the fifteen cards' test is fed the card's own split players, so it does not move with the cut.

**B. Engaged, by the second** (2 s readings). A living player of the defending team is engaged when:
- he is within casting range (`CAST_R`, 1,250) of a living split player; or
- he is a backline monk or other healer who lands a heal or prot on a team mate who is engaged then or was in the last 6 s (the print's "aid to a defender", as `r8-defenders-print` counted it).

**C. A stay.** Today's rule is kept: a run of engaged readings is a stay once it lasts 12 s with gaps of 6 s bridged, or at once if he or a split player dies in it, or the game ends in it. This is what leaves out a split that walks past (the AoB Derv's two seconds).

**D. Counted from setting out or from taking his stand.** A player with a stay is counted from the earlier of: the second he left his fight and began closing on the split (no enemy of the attackers' other players within casting range, distance to the split falling); or the second he took a stand at home between the split and his Lord (today's clause (b), R-512). Never earlier than the split's start. A player with no stay is not a defender at all.

**E. Stored beside it, counted nowhere:** for each player who set out or stood but never had a stay: `came` (from, to, where from, "the split died first", "the split left first" or "turned back"). A collapse is the players who came from the main team's fight (R-519, kept); "full collapse" when every living player of the team comes. Card 8's and card 1's players land here.

**F. The one-fight exclusion is kept as it is** (never while he stands among three or more of the attackers' other players; the R-519 sorting). No new clause for card 3 (R-465): if hold's Mesmer is still named there, it is reported, not mended.

**G. The phase names and numbers** come from the stays, second by second: "3 v 2 from 4:58, 3 v 3 from 5:28", and the head names everyone who had a stay in the phase with his from-time, not "the n most often". Report sentences are not touched (no wording this round).

**The test: his fifteen cards.** For each card, the function is fed the card's split players over the card's window (card 13: to 7:00, the split's death); the set of players counted on the defence at any second of the window must be his set:

| Card | Game, window, link | His defenders | Also to hold |
|---|---|---|---|
| 1 | hold v RACK 24:54–25:16, https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map | nobody | Prot, Water Ele stored as `came` |
| 2 | RACK v hdm 0:56–1:26, https://gvg.report/report/d06ef3c7-521d-5de4-a453-5fdb82c7c467#map | Monk 4, 8 Monk, Prot | |
| 3 (set 4) | Men v hold 10:40–11:10, https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map | Water Ele, Prot, 7 Monk | not the Mesmer, not the Earth Ele |
| 4 | Men v NwAy 14:16–14:46, https://gvg.report/report/c19f13e3-7c93-5ea8-ae4c-16f2d75104da#map | Mes/A, 8 Monk | |
| 5 | HC v cope 1:58–2:28, https://gvg.report/report/3d0f3fc5-d078-50f8-adfa-ba7becc95a8a#map | Mes/A, Stand Mes, 8 Monk | the AoB Derv not before he leaves cope's front door (about 2:22) |
| 6 (set 4) | BcS v hook 6:30–7:00, https://gvg.report/report/9d84b1e6-6aef-5d0c-a417-fb87875add27#map | Warrior 2, Monk 3, Mesmer, Prot, 8 Monk | |
| 7 | NwAy v Men 11:50–12:20, https://gvg.report/report/862d6629-38f3-5359-a885-0285354ce534#map | Hammer, Monk 3, Monk 4, 8 Monk | |
| 8 | Dz v Team 7:50–8:04, https://gvg.report/report/15a20f7a-0112-519a-a5f9-797a6822bf1b#map | Monk 1, Prot, Mesmer, 8 Monk | the others who set out stored as `came`, "the split died first" |
| 9 | Men v RACK 3:42–4:12, https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map | Hammer B, Mes/A, 8 Monk | |
| 10 | HC v cope 0:46–1:16, same game as 5 | Hammer A, Mes/A, 7 Monk | |
| 11 | Men v RACK 18:14–18:44, same game as 9 | Hammer B, Mes/A, 8 Monk | |
| 12 | Men v hold 4:58–5:28, same game as 3 | Ranger, Ritualist 2, Hammer | the Hammer not before 5:20 |
| 13 | 옷옷옷옷 v RACK 6:00–7:00, https://gvg.report/report/a8ba43a8-7703-5131-a6ce-9e274fbd3ac4#map | all eight | told as a full collapse |
| 14 | Crew v cope 15:18–15:48, https://gvg.report/report/cd870ad3-52e8-5de9-a73a-897015fab0dc#map | Dervish, Mes/A, 8 Monk | |
| 15 | Men v hook 5:24–5:54, https://gvg.report/report/ad75813a-2393-56f4-aee1-975ff4c85196#map | 8 Monk | |

**What must hold:**
- the thirteen newly marked cards and card 6: all fourteen met. Card 3 is reported either way (no reading has met it yet).
- `review.py score` with main's key: no Classic row fails but the six whose defenders his set-5 marks themselves change: f1-d492-64 (card 1: nobody, was Prot and Water Ele), f1-3d0f-13 (card 5), f1-45cf-11 (card 9: the 8 Monk added), f1-572c-23 (card 12), f1-15a2-24 (card 8: four, not six), f1-a8ba-15 (card 13: all eight). **Before the build, the co-ordinator writes his set-5 words into those six rows of the key on main**, so that the score tests the new marks.
- `compare.py` against r8-label: only split plays' defence keys and the new `came` key differ; the list of other keys that moved is handed in, and must be empty.
- handed in with it: for every card, each defending player's stretches and kind; for card 13, what the records tell from 6:30 to 7:00 today (the record's split ends at 6:30, where 옷옷옷옷's whole team is home; the kill of the split is in some other play).

**The stop.** If any of the fourteen cards fails, or a Classic row outside the six fails, the builder stops and hands in the failing cards with every player's stretches. No second mend without a read of mine.

**Taken literally from his marks; his to overrule at the marking:**
- card 5: HC's Stand Mes defends (he took out the AoB Derv only). He stands at the flag stand, within range of cope's Hammer B for 13 s as the split goes by.
- cards 9 and 10: Men's 8 Monk (1 s in range) and cope's 7 Monk (3 s) defend, as healers of the defenders.

## 3. Step 4 again, in read 4's order

**4-i. The test table (Opus builder; at once with step 5; no engine file).** One file, `data/model/cut_table.json`, and a checker in `tools/golden/` (not in `tools/replay_analysis/`). Each line is one thing he marked about who is away at a second: game, team, time, and one of: "these players are one split from this second"; "no split here"; "two splits, these and these"; "this player joins at / leaves at"; "the team's name is these players". Lines come only from his words:
- the Classic rows of split, push and hold plays in the development games (their starts, ends and players), the 17 rows that failed on r8-cut first;
- set 4's thirteen checks (cards 1, 6, 7, 8, 11, 12, 14, 17, 20, 22) and R-1125 as amended by R-1129 (Men v hold 13:08, 5 v 7);
- R-1124's marked cases (two doors, two splits; strung out, one split; on the split from arrival), RACK v hdm 0:22 and Men v hold 10:40;
- set 5: card 7's note (Men's Prot on the split about 12:02 to 12:23, where today has four from 11:48 to 12:38), cards 14 and 15 (door and pit, one split).
Not in it: anything he has not marked (my two withdrawn questions; the split lines of set 5's cards, which he was shown and not asked).
Handed in: the table; its score on r8-label's records and on r8-cut's two stored runs, line by line.
**Stop:** on r8-label's records the table must agree with `review.py` on every Classic row it was drawn from (a row that passes there is met in the table, one that fails is not). If it does not, the table is wrong and is mended before anything reads it.

**4-ii. The readers (Fable builder; after step 5 is in, because both change `jobs.py`).** The readers that choose a play by `kind` or ask the name by the second (the 29 that need the ruled name, and `split_plays` / `push_plays`) take who is on the play from the record instead. The cut and the name are not changed. **Must hold:** 7,040 plays the same, 322 and 0 (with the six rows of step 5 as then marked), nothing else in the record. Then one extra run with his order of the name switched in for the label the record carries: the count of plays that move is handed in (it was about 300 through `kind`).
**Stop:** any play differs in the first run: the builder stops and names the reader. No rule added to make it agree.

**4-iii. The cut (my design, read after 4-i and 4-ii are in; one builder step).** Designed against the table's baseline, lesson by lesson. Same stop as before: the table's lines met by r8-label stay met, the cut's own lines are named beforehand, and a miss ends step 4 for the round.

## 4. The order of the round's remaining work

1. **Now, at once (different files):** step 5 on `r8-defend` (Fable builder; `jobs.py`); the table on `r8-table` (Opus builder; a data file and `tools/golden/`). First, the co-ordinator's six key rows.
2. **Then:** the readers' step, on top of `r8-defend` (same file as step 5, so never beside it).
3. **Then:** my read of the table's baseline and the readers' run; the cut's design; its one builder step.
4. **Step 6** (a fight that moves into a pit) after the cut, or after the cut's stop: it reads the fights the cut leaves.
5. **The checkpoint** comes when step 5 has passed and step 4 has either passed or met a stop: one trial from the joined branch, then his marking. If the cut stops again, the round's tree is `r8-defend` with the readers' step, and the cut goes to round 9 with the table.

## 5. The standing check of earlier rulings

- **R-1135** in force: round 8 open; read 4's (a) not taken.
- **R-1134** (his yes to step 4) is live again; not met until 4-iii passes.
- **R-1129 to R-1133, R-1123** are still in the label only; no play reads them until the readers' step and the cut.
- **R-512** (standing between the split and what it came for) is narrowed by card 1: it counts only where the defence engages. DEFINITIONS' line is to be replaced when step 5 lands.
- **R-519** (collapse) kept; cards 8 and 13 add "a collapse is told from setting out, and a full collapse by name". His earlier words on s1-21 stand beside it: a collapse means the defence becomes at least one more than the split.
- **R-1110** (a fight is casting range) agrees with the eleven (a) marks; the defence's 1,600 reach goes.
- **R-1124** holds on cards 14 and 15; at 6,100 apart (card 16) there is no mark.
- **R-1127, R-1128** (set 4's cards 8 and 14) are cards 3 and 6 of the test; not asked again.
- **Six of his earlier "correct" marks are changed by his own set-5 answers** (the rows in section 2). The newer, explicit answer is taken; the key should say so in his words.

## 6. Checked, and not

- **Print (mine, positions by group, main's engine):** 옷옷옷옷 v RACK 6:00–7:00 (all eight home at 6:30; three of RACK dead by 7:00); HC v cope 1:58–3:00 (the AoB Derv at cope's front door to 2:20, passes the greater stand at 2:28, at HC's front door with the 8 Monk and Mes/A from 2:40); Men v RACK 3:42–4:10 (Men's 8 Monk, Mes/A and Hammer B leave as three; RACK's Ranger dead by 4:10); Dz v Team 7:50–8:10 (Team's Warrior dead by 8:04; six of Dz together at 7:58); NwAy v Men 11:50–12:36 (Men's Prot with the split at 12:02 and 12:12, gone at 12:24).
- **Not checked:** heals and acts on the cards of set 5 (the design's healer clause rests on set 4's print for card 6, and on places for cards 9 and 10); whether the fourteen cards pass, which is the builder's test; the Tolkano links; why card 16 could not be watched.

## 7. Questions for Denning

None. At the marking he may overrule the two literal readings in section 2. Card 16 could be put to him again at the checkpoint if its Tolkano link is mended (the co-ordinator's to look at).
