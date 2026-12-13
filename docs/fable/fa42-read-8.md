# Fable Analysis 42, read 8: set 6 read; the cut's design; the halls (12 Dec)

Nothing built, nothing on GitHub. Read: `r8-cut-prints.md` (the row table, the three traces, lessons 2 and 3), `r8-table.md`, `r8-halls-print.md`, his set-6 marks on main. One print of my own (main's engine, players by group): hdm v hook 0:10 to 2:20 both teams; cope v Team 3:22 and 3:36 (Team); RACK v chic 26:20 and 26:48 both teams. Three questions for Denning, in section 4.

## 1. Set 6 in GvG terms

| Card | His answer | What it says |
|---|---|---|
| 1, 2 | a | The 7 Monk's three are the main team, at the stand or at the enemy's front door, though four or five stand at home. R-1131 holds. |
| 4 | a | cope's four or five round the back at Team's back door, with the 7 Monk and Prot, are the main team. The 8 Monk and Hammer at the stand are not. |
| 9 | c | RACK's three in chic's pit with the 7 Monk are the main team (a Lord push at 26:48). The label had taken them out as "round the back". |
| 7 | a | 옷옷옷옷's 7 Monk and Prot keep the name while the 8 Monk's part goes in by the other door. |
| 6 | b | SKT's five at NwAy's front door are the main team, not the 7 Monk's three: "they only have 2 monks (and 1 8 rit). In 2 monk comps, the rule of 7 monk sometimes doesn't work." |
| 5 | own words | The five round the back are "definitely a split"; cope has no clear main team; if one must be named, the 7 Monk, Necromancer and AoB Derv, each standing alone. |
| 10 | own words | BcS's Dervish, Mesmer and Prot in hook's pit are a split. The Air Ele is running a flag alone. The main team, "if there is one", is the 7 Monk and the 8 Monk, who are apart. |
| 3, 8 | not watched | Not asked again. |

**What card 6 does to R-1131.** It needs a line added, in his words, not a question. R-1131 was said of a backline of three monks, where the 7 Monk and Prot go together and the 8 Monk runs flags. SKT has two monks and a Ritualist in the eighth slot; the print has the Prot with the five and the 7 Monk with the three. My reading, his to overrule: **with two backline monks, the 7 Monk's part is the main team only when both monks are in it; when they are in different parts the monks do not decide, and the flags and then size do** (the five pushing a door, as he marked SKT at 14:50, R-421). The co-ordinator files his words as a ruling amending R-1131.

**What cards 4 and 9 do to R-1130.** They read the same shape the other way, so by R-1128 (3) it goes to him: question 1. My print of R-1130's own play shows one thing that differs. At hdm v hook 0:10 to 2:00, hdm's 8 Monk, Air Ele and Fire Ele hold the flag stand against three of hook (hook's 8 Monk, Ritualist 2 and Mesmer), an even fight on the flag, while the five are at hook's back door. At cope v Team 3:22 nobody of Team is at the stand: all six living stand at their own front door, and cope's 8 Monk and Hammer stand at the greater stand facing nobody. At RACK v chic 26:48 chic's two left at home are in their pit, and chic's players by the stand are dead or leaving.

**What cards 5 and 10 add** (no question; both are his words):
- **A team can have no clear main team.** The name is still told, marked "not clear", so nothing downstream builds a main fight on it.
- **A lone 7 Monk still holds the name**, with everyone else of his team who is not on a split and not running a flag alone. The label today asks for a part of two.
- **A part in the enemy's pit without the 7 Monk is a split**, whichever door it used and though it holds the Prot (card 10). With the 7 Monk's part read first this falls out by itself.

## 2. The cut's design: no third cut by place; put his name under the cut that stands

**What the prints and the table say.** r8-label's cut meets 245 of the table's 252 lines of his marks. My cut by place met 228 and 231. The lessons' prints show why mine broke up his plays: in 62 of 108 restarts the first players' time is on no record at all; 212 of the 441 records that are not one group are the whole-team records I designed; twelve seconds at another door split NwAy's Hammer off a split he marked as one (Men v NwAy 14:38). Two designs of mine failed, and a third on the same idea would be a guess.

**The four lessons, answered against that:**
1. *The ground cannot be told from one second.* r8-label's cut already dates comings and goings with its holds, and meets his lines. The fault that remains is in the label of the name, which is judged afresh every 2 s: hdm v hook 8:26, where a split of two minutes is named the main team by size as it walks home. Mended below (N4).
2. *Strung out against merged (R-1124 (2), R-1094).* It bit my whole-team records. On r8-label the only lines it leaves unmet are the two-door ones: Men v RACK 18:14 and set 4's card 7 (four lines). They stay named as known misses this step: his mark at Men v NwAy 14:38 (the Hammer at the front door and the Dervish at the back for 20 s, one split) reads the other way from "two doors, two splits", and that needs a card with a print before anything is built on it.
3. *Whom a newcomer joins.* r8-label meets both of his cases (RACK v hdm 0:22, Men v hold 10:40). Nothing to build.
4. *A whole team dividing in a base; the rows of a start window.* Both were my cut's faults. r8-label passes those rows.

**What is left unmet on r8-label is the name, not the cut:** set 4's cards 11 and 22 (the label answers both), set 6's cards, and the open checks of set 4. So the step is the name.

**One builder step: his order of the name becomes the name the plays read** (Fable builder; branch `r8-name` from r8-label c4f54856; `moments.py` only; `main_team` returns the label's reading, the label's key stays).

The order, as amended by set 6:
- **Together** (all but two, the dead counted apart): as the label has it.
- **N1. The 7 Monk's part**, the Prot's where there is no 7 Monk or he is dead. With two backline monks (`common.monk_kind`, R-698): only when both are in the part, else on to the flags (card 6).
- **N2. Round the back**, by question 1. Built both ways behind one switch, and both runs handed in, so his answer picks without a second build:
  - *run A:* the 7 Monk's part is read before the place, always;
  - *run B:* the part round the back with the 7 Monk is the split only while the rest of its team fights the enemy at the flag stand (two or more of each within casting range there); otherwise the 7 Monk's part is the main team.
- **N3. A lone 7 Monk** holds the name with every team mate who is not on a split record and not carrying a flag alone; the stretch is stored "not clear" (cards 5 and 10). This replaces the label's "players not round the back hold the name".
- **The flags, then size**, as the label has them, with **N4:** a part whose players are on a running split record does not take the name by the flags or by size (R-1133: a split stays the split).
- R-392 and the hold of a told name: as the label has them.

**Handed in, for each run:** the Classic score with every failing row and its positions; the table's score line by line (252 and set 6's lines); set 4's and set 6's open checks met; `compare.py` against r8-label by kind of play; the seconds where the new name differs from r8-label's `name_label`.

**What must hold, each run:**
- every table line r8-label meets stays met (245), and cards 11 and 22 of set 4 become met;
- set 6: cards 1, 2, 5, 6, 7 and 10 met in both runs; cards 4 and 9 met in run A, and in run B if my reading of the difference is right;
- Classic: no row that passes on r8-label fails, but for rows on two plays that questions 2 and 3 are about: Men v RACK 12:48 (f1-45cf-missed-2), and HC v cope 0:20, 0:46 and 2:08 (the name's change at 1:48 moves the Ranger's record). The five rows of who defends stay failing as now.

**The stop.** Any other Classic row failing, or a table line lost: nothing is mended; it comes back named with its print. For reference, his order under this cut scored 315 and 7 before the label's mends (step 2), against 305 and 17 for the cut by place.

**What this does to the round's list.**
- **Step 4-ii (the readers) is dropped.** It was needed to carry a cut that did not know the name; there is no such cut now.
- **R-1134** (his yes to a cut by place with the name put on last) is not met as worded. What it was for is met another way: his rulings on the name reach the plays. This is a technical route, decided by Claude, his to overrule; it should be said to him in those words.
- **After the name step:** the defence into a split's phases (step 5's second half: `defence_label` becomes the play's defence; test, his fifteen cards and the five rows), then step 6, then the checkpoint.
- **r8-table** stays the test for all of it. `r8-cut` joins nothing.

## 3. The halls

**Warrior's Isle: no question to him now.**
- What the kit decisions are is already written from his words (`hall_features.json`: the kit taken home, the kit taken to the enemy's trebuchet, a kit stolen), and the print shows all three in the record as carries.
- The builder's recommendation, to read the decision from the carry and leave the shot unread, is a limit of the data and Claude's to decide. Decided: yes. The carry (who, from where, to where), the repair and the load are read; a repair whose actor is not beside a trebuchet is told as unattributed; the report says plainly that the shot and its effect are not in the record (R-460).
- Nothing can be built or tested until matches on the hall from 6 September on are stored and taken in. His eye is wanted then, on the first counted games' carries, as cards.
- Open on the technical side: whether gvg.report's raw payload holds the shot outside the trim. If it does, that is a new extras version (a fetch, not training).

**Burning Isle: nothing to ask, nothing to build yet.** The sentinels have no place, no health and no player damage in the three stored games, and nobody goes near them in the first two minutes. Whether a team killing them shows in the record waits for a game where a team does it. When the new matches are fetched, the first print is: any game with player damage or attacks on the unnamed Mantra of Recovery casters before 8:00.

## 4. Questions for Denning (three, each checked against a print)

**Question 1. When the 7 Monk's part goes round the back: R-1130 against cards 4 and 9 of set 6.**
- R-1130's play: hdm v hook, 0:10 to 2:00, https://gvg.report/report/8bf4ffae-780e-535e-aa7b-44027b0fa6cc#map. hdm's 7 Monk, Prot, Mesmer, Ritualist and AoB Derv are at hook's back door against four of hook. hdm's 8 Monk, Air Ele and Fire Ele are at the flag stand against hook's 8 Monk, Ritualist 2 and Mesmer. He ruled the five the split and the three at the stand the main team.
- Card 4: cope v Team, 3:22 to 3:48, https://gvg.report/report/427c825b-7e7f-54f4-aba9-7de41c9fcbaf#map. cope's 7 Monk, Prot, Mes/A and Stand Mes 2 are at Team's back door; all six living of Team are at their own front door; cope's 8 Monk and Hammer are at the greater stand with nobody of Team near. He marked the part round the back the main team. Card 9 (RACK v chic 26:48) is the same with the 7 Monk in chic's pit.
- a) There is a rule: the 7 Monk's part round the back is the split only while the rest of its team is fighting the enemy at the flag stand, as hdm's three were. When the enemy is not contesting the stand, the 7 Monk's part is the main team wherever it goes.
- b) No rule: hdm v hook 0:08 is one of the rare cases told by eye. The engine reads the 7 Monk's part as the main team always, and that one play is a known miss.
- In a report: under (a) hdm's opening is told as a five-player split with the flag fight as the main fight; under (b) as hdm's main team at hook's back door and three holding the stand.
- Recommendation: a. It keeps his ruling and both of his new marks, and it is R-1123's own wording ("the smaller part stays on the flag").

**Question 2. Men v RACK, 12:32 to 12:56: the 7 Monk and one other leave a base where five stay.** https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map
- RACK's 7 Monk and Hammer leave RACK's base at 12:32 and are at Men's front door from 12:48 to 12:56, where RACK's Ranger already is. RACK's other five (8 Monk, Prot, AoB Derv, both Mesmers) stay at home against five of Men. In November he marked this "rack's simultaneous split join (7 monk, hammer)".
- a) As he marked it: the three at Men's front door are a split, and the five at home with the Prot and 8 Monk are RACK's main team. (Then the 7 Monk's part is not the main team when the Prot and most of the team stay behind.)
- b) By R-1131 and cards 1 and 2 of set 6: the 7 Monk's three are RACK's main team, and the five at home are a defence.
- Recommendation: a. It differs from cards 1 and 2 in that the Prot stays with the five, and his mark was made watching the play.

**Question 3. HC v cope, 1:48 to 2:04: three at the enemy's front door with the Prot, four at the stand with the 7 Monk.** https://gvg.report/report/3d0f3fc5-d078-50f8-adfa-ba7becc95a8a#map
- HC's AoB Derv, Hammer and Prot stand on cope's side of cope's front door. HC's 7 Monk, 8 Monk and both Mesmers are at the flag stand. HC's Ranger is alone in cope's pit.
- a) The four at the stand with the 7 Monk are HC's main team; the three at cope's front door are a second split.
- b) The three at cope's front door are HC's main team pushing; the four at the stand are behind it.
- Recommendation: a, by R-1131. (On card 5 of set 5 he said of this same minute that the AoB Derv was not defending; that fits either.)

## 5. The standing check of earlier rulings

- **R-1131:** amended by his words on card 6 (two backline monks). To be filed.
- **R-1130, R-1123:** question 1.
- **R-1134:** not met as worded; section 2.
- **R-1133:** broken by the label at hdm v hook 8:26; mended by N4.
- **R-1124 (1)** (two doors, two splits) against his mark at Men v NwAy 14:38: not built on; a card later, with the print that exists (`r8-cut-prints/positions/`, f1-c19f-36).
- **R-421** (SKT's five at 14:50): now agrees with card 6.
- **R-392:** holds on card 7.
- **R-878:** Warrior's Isle's three decisions are read from the carry; the shot is unread and said so.
- **R-1128:** cards 3 and 8 of set 6, unwatched, are not asked again; questions 2 and 3 were withdrawn to the marking list in read 3 and are asked now because the name step's expected rows rest on them.

## 6. Not checked

- The 108 restarts' and the 49 grown records' prints were not read one by one; I read the builder's tables and the two named cases.
- Why the label does not read cope's four at Team's back door as "round the back" (it names them by the 7 Monk's test, which is his answer): the builder of the name step finds it in the code.
- I ran no engine build. Run A and run B's scores are the builder's to show.

## 7. Added after `r8-p7-key.md` (set 6 in the key as p7; the table on r8-table 1c5f3cc0)

The baseline it gives: on r8-label the label meets 2 of the 10 name lines (cards 4 and 7), round 7's name 1 (card 6); the label is close on card 1 (33 of 35 readings) and card 5 (12 of 18). This changes how section 2's "must hold" for set 6 is to be judged, not the design:
- **A name line is scored by readings, not all or nothing.** The players of a part change inside a card's window (card 2: the Prot leaves the three and the Mesmer comes). The builder hands in, for each card and each run, the readings met of the readings in the window, beside the line's pass or fail.
- **Set 6's bar for the name step:** in both runs, cards 4 and 7 stay met; cards 1, 2, 5, 6 and 10 each meet more readings than on r8-label, and card 6 is met (N1); card 9 is met in run A. A card that meets fewer readings than on r8-label comes back named, as a table line lost.
- **Card 10's Air Ele** has a record of his own from 16:42 while he runs a flag alone. N3 leaves him out of the name either way (on a split record, or carrying alone), so nothing changes; the builder says which of the two took him out.
- **Card 5's twelve of eighteen** is the label naming the three singles in most readings already; N3 is what should bring the rest.
