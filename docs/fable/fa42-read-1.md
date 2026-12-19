# Fable Analysis 42, read 1: the fights before the name, the monks as a guide, the earlier rulings, round 8 (12 December 2026)

**The answers.**
1. **He is right.** Round 8 is stuck on the name, and the name is not what a report needs. A report needs the
   fights: where each one is, who is in it on each side, and what it is for. The engine tells those already.
   The name sticks because the engine uses it to cut splits into plays, so a change of name at one second moves
   plays minutes away. That is an engine fault and not a GvG question (section 1).
2. **The monks are the best single guide his rulings have.** Set against 24 moments he has called, "the 7 Monk's
   part is the main team" gives his call at 19, misses 3 and is silent at 2. Size gives it at almost none of the divided ones. In the stored
   games the 7 Monk is in the part the engine names main in 81% of divided seconds and the 8 Monk in 25%
   (section 2). It goes in as the second test of the name, after "together", and as a standing check on it.
3. **One of his two answers of this morning rests on a wrong description, and it was Fable's.** At Men v hold
   13:08 all eight of Men stood together at hold's back door 16 seconds earlier. Read 2 told him Men "was already
   divided when the three went round the back". Question 1 below puts it again with the positions.
4. **Five questions for him** (section 3), each a or b. Three are on earlier rulings that the monks explain
   better than size or the base does.
5. **Round 8 stays open** (his word, added while I worked). Six further steps on `r8-join` 94969d5e, in order,
   each with its row of the coverage grid (section 4). The first three start now. The seven-line name is
   finished with; the name comes back as a label, measured from his guide.
6. **The check of earlier rulings is standing**, part of every round's start (section 5).

**Is the question right?** Yes, with one correction to the brief. It says the two asked rows are settled and the
line is 322 and 0. For hold v Men 4:52 that is so: his (b) keeps the row. For Men v hold 13:08 it is not yet: his
(a) replaces a row whose checks on main still ask for a numbers play, and `r8-join` passes that row only because
the key has not been changed. If (a) stands after question 1, the row's checks become an open check until step 4 of section 4 is in
and the line is 321 Classic and one open. If he answers (b), the row stays as he first marked it.

**Checked against.** His words of 12 December, whole. Rulings R-335, R-355, R-364, R-392, R-421, R-442, R-487,
R-502, R-506, R-513, R-560, R-579 and R-1093 to R-1128, read in full. DEFINITIONS on the main team and splits.
PLAN section 12, every row. Key rows f1-572c-44 and f1-b870-14 as they stand on main. The engine as it is: the
name's code header and its role names, and its real output on the 82 development games (below).
**Read whole:** the brief; `fa41-handover.md`, `fa41-read-1.md`, `fa41-read-2.md`; `r8-name.md`; `r8-join.md`;
HANDOFF and WORKFLOW on main 38ef3003. `r8-name-2.md` (it landed while I worked; read whole for section 4). **Not read:** the traces, any
diff, any replay by eye, `fa36-read-4-commentary.md`, `.claude/discussion/`.
**Run by me** (main's engine, round 7's name, read only; scripts and prints in `fa42-read-1/`): one count over
the 82 development games, 46 seconds; two prints of who stands where at 24 ruled moments and at three plays.

## 1. The fights and the name

### What he said, three times now

- 17 November, R-506, on five who leave a base that is held in: whether they are called the split or the main
  team "doesn't really matter in this circumstance".
- 8 December, R-1108: "The wording doesn't matter in particular". And R-1093: a team in two groups "really is 2
  different teams until they properly merge", each its own fight "whatever it is called".
- 12 December: "we are really getting stuck up on this mainteam thing when the important thing is recognizing
  the different fights."

Each time the engine work went back to the name. He is right to say it again.

### What a report needs, row by row of the coverage grid

| Part of a report | What it needs | Does it need the name? |
|---|---|---|
| Splits and their answer | a part of a team on the other team's ground while the rest is elsewhere; who of the other team faces it; NPCs and kills | No. The place and the two sides. |
| The main fight while a split is out | the other fight of the same two teams at the same time, and its numbers | No. "The other fight." |
| What a decision did to the numbers in each fight (R-1104, R-1107) | every fight with its numbers, then the same with the players put back | No. Putting players back is the same sum from either side. |
| A numbers advantage "from players split elsewhere" | the count in this fight and where the missing players are | No. |
| When a split ends | the two parts merge: a monk of one in casting range of a player of the other for 12 s (R-1094) | No. The merge is the same from both sides. |
| A team held in its base; the Lord push | how many of the enemy are in the base, and whether the rest of their team is there too | Only "is it all of them but two" (R-502). |
| A push on a flagger; a flag run | who carries, who left which fight to go to him | No. Players, not names. |
| The base res as a decision | which fight the resed players will walk back to | Barely: the fight that has their monks. |
| The sentence itself | what to call each part: "Men's split of three", "hold's main team" | Yes. Here only. |

So the name is needed for the words of a sentence, and nothing measured needs it. One fact does carry real GvG
weight in several rows, and it is the one he has just given: **which fight has the team's main healing.** A part
with the 7 Monk can stay in a long fight. A part with the 8 Monk can live on its own for a while. A part with no
monk is on a clock, which is R-1093's reason for calling two groups two teams ("the team defending can turn on
one side and kill it before the team's monks can get in range"). That fact belongs on every fight of a divided
team, whatever the fight is called: "Crew's four at hook's back door, with the 8 Monk".

### Why round 8 stuck

In the engine, a player is on a split when he is on the other team's ground **and not in the main team**. So the
name comes first and the splits are what is left over. Every split's first and last second hang on the name.
That is why:
- four forms of the name were measured (S 307 and 15, D 309 and 13, the build 307 and 15, the four mends 307 and
  15) and each lost eight to fifteen rows he had marked;
- a change of the name at HC v cope 2:46 moved a play at 0:20, two minutes earlier, through the split's record;
- each mend that passed its own rows lost others (read 2's caution, and it happened again).

That pattern is not a rule being nearly right. It is the wrong thing standing first. In GvG terms the order
should be the other way: **find the fights; find the part of a team that is on the other team's ground while the
rest is elsewhere (that part is attacking a base, by whatever name); and name the parts last**, for the sentence.
Then a different name changes a word and no play moves.

### Can the fights be told well without settling the name first?

- **Who is in which fight, each second: yes, and it is built.** R-1110 (players who can cast on one another are
  in one fight) went in with round 7's fights switch. The name plays no part in it.
- **The plays as they are cut today: no.** They are cut by the name, as above. Taking the name out of the cut is
  a change to how a split's record is made. It is a design step, it moves plays, and it is round 8's step 4 (section 4).
- **So for round 8:** nothing more can be won on the name without that step. What round 8 has (the push fixes
  and the death facts) does not touch the name and stands at 322 and 0.

## 2. The monks as a guide (R-1127)

### Who the 7 Monk is, for the engine

A backline monk is told by his bar (R-698): he heals and protects. His name comes from his party slot: the
backline monk in slot 6 is the Prot (his "6 monk"), then the 7 Monk and the 8 Monk. So the guide reads two
things the engine holds already. One limit: **9 of 164 team line-ups have no backline monk in slot 7** (hdm in
hdm v Men, hook in hdm v hook, Dz, Crew, 옷옷옷옷 twice, and three more). For those the guide says nothing about
the 7 Monk and the Prot's part stands in, or nothing does.

### What the stored games show

82 development games, every two seconds, each team. A second counts when the team has five or more alive and is
divided: its largest group holds fewer than all but two of the living. That is 71,212 team-seconds of 182,064
(39%). The name is round 7's, the one on main.

| Monk | Divided seconds, alive | In the part named main | In the largest part | On the flag path or in the field | At home | On the other team's ground round the back |
|---|---|---|---|---|---|---|
| 7 Monk | 67,580 | **81%** | 56% | 74% | 22% | **3%** |
| Prot (slot 6) | 65,368 | 69% | 50% | 63% | 32% | 5% |
| 8 Monk | 68,050 | **25%** | 30% | 35% | 39% | **26%** |

- **The 7 Monk and the 8 Monk are in different parts in 87% of the seconds both are alive and the team is
  divided.** Of those, the 7 Monk is in the named main team and the 8 Monk is not in 81%; the other way round in
  13%; neither in 6%.
- **The 7 Monk round the back is rare: 3% of his divided seconds.** The 8 Monk is there in 26% of his, and when
  he is, the engine names his part the main team in 1%.
- **The 8 Monk at home is 39%.** That is his "defences".
- **Size is a poor guide.** The 7 Monk is in the largest part in only 56% of divided seconds. The main team is
  very often not the bigger part.
- **November** (16 of the 82 games): the 7 Monk in the named main team 68%, the Prot 68%, the 8 Monk 40%.
  September was 84, 66 and 19; October 83, 72 and 27. That fits his "in November sometimes it's the 6 monk",
  with a caution: the name here is the engine's own, so part of the shift may be the engine and not the teams.

His guide holds in the data as he gave it: the 7 Monk with the main team, the 8 Monk with splits and defences,
the Prot between the two.

### The guide against his own calls

At 24 moments he has ruled on or marked, I printed each team's parts and its monks
(`fa42-read-1/parts_at_ruled_moments.txt`). "The part with the 7 Monk is the main team":

- **Gives his call at 19.** Among them every case that size got wrong: Apes v cope 6:40 (7 Monk, Prot and
  Mesmer at home; the five out with the 8 Monk), Crew v hook 4:50, ohno v NwAy 1:26 (card 22), OG v cope 11:40
  (card 17), hold v RACK 3:58, 4:30 and 7:00 (the 8 Monk with the Eles is the split each time, at five and
  three and at four and four), Men v hold 18:20 (hold's 7 Monk and Prot in the pit, its 8 Monk out), hold v Men
  4:52 (his answer (b) of this morning), HC v Team 13:30 and BcS v hook 20:22 (the 7 Monk round the back with
  six: the main team, R-502), HC v cope 4:12, cope's five at 3:42 in the same game, and Apes v BcS 20:50
  (card 11).
- **Gives his call at all five "held in by the front" rows** that failed in the name's build: Men v NwAy 0:24,
  1:08 and 4:32 and RACK v hdm 5:22 and 6:30. In each the five who are out have the 7 Monk; the three at home
  have the 8 Monk and the Prot. At Apes v cope it is the other way round, and there he called the five the
  split. Read 2 told these apart by the door (front or back). The monks tell them apart with no rule about
  doors or about a base held in.
- **Does not give his call at 3:** hdm v hook 0:08 to 2:20 (question 2), Men v hold 13:08 (question 1), and HC v
  cope 2:30, where two Classic rows need the 8 Monk and AoB Derv as the main team while the 7 Monk, Prot,
  Hammer and Stand Mes stand as four. I do not understand that play well enough to ask about it; it needs a
  print first.
- **Says nothing at 2:** hdm v Men 26:10 (hdm has no 7 Monk) and Dz v Team 6:44 (Team's 7 Monk is dead; R-392
  keeps the name with his part).

"The part round the back is the split" (R-1123) gives his call at every one of these where a part is round the
back, the two it was built from included. So place and the monks agree nearly everywhere, and where they
disagree is exactly where the questions are.

### Where it sits in the reading

Not a tie-break: R-355 has the count of monks as a tie-break and that is too weak, since it is which monk that
tells, and the monks decide many uneven divides. Not the first test either: he said it is no hard rule, nine
line-ups have no 7 Monk, and NwAy v SKT 14:50 is his own ruling (R-421) that five at NwAy's front door are SKT's
main team though the 7 Monk is not with them (the Prot is). So:

1. **For telling the fights: not used.** Fights are told by casting range.
2. **As a fact on every fight of a divided team: stored.** Which backline monks each side has in it.
3. **For the name: the second test.** Together first (all but two: the main team wherever it goes). Then the
   part with the 7 Monk; the Prot's part where the line-up has no 7 Monk or he is dead; then size and the flags
   as before. Whether "round the back" stands above the monks is questions 1 and 2.
4. **As a check on the name, from now on:** every stretch of 12 s or more where the 7 Monk is alive, the team
   is divided, and the name is on a part without him. On main today that is **261 stretches in 53 of the 82
   games, 10,382 seconds** (the median 26 s, 41 of a minute or more). In 193 he is on the flag path or in the
   field, in 43 at home, in 25 round the back. These are the likeliest wrong names in the engine, found
   without a rule. The longest are in `fa42-read-1/` (run `agg.py`): SKT 14:50 to 21:00 in NwAy v SKT, Men
   12:38 to 18:04 in hdm v Men, NwAy 6:40 to 11:52 in Men v NwAy. I have read none of them one by one.

## 3. For Denning: five questions

You asked for a or b wherever an earlier ruling may be wrong. The first is not an earlier ruling: it is this
morning's, and the fault is in how it was put to you. gvg.report links; Tolkano's clock is ours within 2 s [corrected 19 December: not 11 s behind].

**Question 1. Men v hold, 13:08 to 13:36, put again with the positions.**
https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map at 12:52, then 13:08.
This morning it was put as: three of Men at hold's back door, three in the field, and Men "already divided when
the three went round the back". You answered (a), the three are a split. The positions say otherwise:
- 12:52: **all eight of Men stand together at hold's back door.**
- 13:00: seven at the back door in two groups (Ritualist 2, 7 Monk, Ranger, AoB Derv; and Prot, Ritualist 1,
  Hammer), the Mesmer just behind.
- 13:08: Ritualist 2, 7 Monk, AoB Derv and Ranger at the back door. Prot, Mesmer and Ritualist 1 strung out
  behind them on the same lane, still on hold's ground. The Hammer has gone to the front.
- 13:16 to 13:40: the 7 Monk, Ritualist 2 and AoB Derv stay at the back door; the other five fall back into the
  field in two groups.
- hold has seven at its back door at 13:08.
- The row you first marked correct said "Men down on numbers in the main fight (5 v 7, hold's back door; then 6
  v 7 from 13:24)". Read 2 quoted it to you as "3 v 5". That was wrong too.

So Men went in as a whole team by the back (your ruling on a team that goes round the back together, HC v Team),
and what is left at the door is its 7 Monk with two others while the rest fall back.
- (a) Your answer stands: the three at the back door are a split, the players in the field the main team.
- (b) They are Men's main team at hold's back door, outnumbered and coming apart: the row as you first marked it.

*What changes in a report:* under (a), "Men's split of three against five defending". Under (b), "Men's main
team down five against seven at hold's back door; Men stayed". *Recommendation:* (b). The team arrived whole,
the 7 Monk is there, and the others are strung out on the one lane, which you ruled is one group (Dz v Team
6:44).

**Question 2. hdm v hook, 0:08 to 2:20: the 7 Monk and the Prot are both with the five round the back.**
https://gvg.report/report/8bf4ffae-780e-535e-aa7b-44027b0fa6cc#map at 0:30 and 1:30.
From 0:10 hdm's 7 Monk, Prot, Mesmer, Ritualist and AoB Derv leave by their own back door and stand at hook's
back door from about 1:00, against three or four of hook at home (Monk 4, Ritualist 1, Fire Ele, at times the
Air Ele). hdm's 8 Monk, Air Ele and Fire Ele go to the stand, against hook's 8 Monk, Ritualist 2 and Mesmer. By
2:00 hdm's three have been pushed back to their own front door. This morning you answered (a) to "the larger
part round the back is the split": the five are the split and the three at the stand are the main team. Your
guide says the other thing: both of hdm's main healers are with the five, and its 8 Monk is with the three.
- (a) It stands: round the back makes them the split, even with the 7 Monk and the Prot. One of the rare cases.
- (b) The five are hdm's main team, pushing hook's back door from the first second, and the three at the stand
  with the 8 Monk are the small part: a stand party, in effect hdm's split.

*What the data says:* the 7 Monk is round the back while his team is divided in 3% of his seconds; this is the
second longest stretch of it in the 82 games. *What changes in a report:* the two fights are told the same
either way (five on three or four at hook's back door; three on three at the stand). Only the words change, and
which fight is "the main fight while a split is out". *What to consider:* your answer decides the general case
too. If (a), the place outranks the monks and I order the name that way. If (b), the monks outrank the place, and
"round the back is the split" holds only for a part without the 7 Monk. *Recommendation:* (b), by your guide and
because nothing but the door says split here. I hold it with less confidence than question 1.

**Question 3. The larger part at home (R-513, 18 November) against this morning's hold v Men 4:52.**
Men v hold 18:20: https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map at 18:20.
hold v Men 4:52: https://gvg.report/report/b870f84e-b838-5f2a-ae83-b1e25499d9ee#map at 4:52.
In November you ruled that a team with the larger part of its players at home is defending with its main team
and those who go out are a split ("Hold very clearly has a 5 man mainteam defending its base"). This morning
you ruled the other way at hold v Men 4:52: Men's three at hold's front door are the main team though more of
Men are at or going home. The monks explain both. At 18:20 hold's 7 Monk and Prot are in the pit with the
Mesmer and Water Ele, and its 8 Monk is out with the Eles. At 4:52 Men's 7 Monk, Prot and Mesmer are the three
at hold's front door; the Ritualist and AoB Derv are walking home to answer hold's three in Men's pit, the
Ranger is dead, Ritualist 2 is in the pit.
- (a) The November ruling is restated: the part with the 7 Monk is the main team, at home or away. A larger part
  at home without him is a defence.
- (b) It stays as it is, by size, and 4:52 is an exception for a reason of its own (please say which).

*Recommendation:* (a).

**Question 4. Players who leave a base that is held in (R-506, 17 November; R-1112, 10 December).**
Apes v cope: https://gvg.report/report/ce7e957d-b8a2-5c04-a7cf-b0e4f3fa5816#map at 6:40.
Men v NwAy: https://gvg.report/report/c19f13e3-7c93-5ea8-ae4c-16f2d75104da#map at 1:10 and 4:32.
RACK v hdm: https://gvg.report/report/d06ef3c7-521d-5de4-a453-5fdb82c7c467#map at 2:00.
At Apes v cope you ruled that the five who go out are a split because the three they left are held in their
base. The engine made that a rule (enemies in the base, three at home, five out: the five are the split) and it
then called Men's five at NwAy's front door and hdm's five in RACK's pit splits, against rows you marked with
those fives as the main team. The monks: at Apes v cope the 7 Monk and Prot stay home and the 8 Monk goes with
the five. At Men v NwAy and RACK v hdm the 7 Monk goes with the five and the 8 Monk and Prot stay home.
- (a) No rule about a base held in is needed. Those who leave are the split when the 7 Monk stays home, and the
  main team when he goes with them; the players left at home with the 8 Monk are then a defence.
- (b) The held-in rule stays, and Men v NwAy and RACK v hdm are splits of five (I would bring you those rows to
  mark again).

*Recommendation:* (a). Your call at Apes v cope stands either way.

**Question 5. Size (R-487 of November, "the main team is usually the larger group"; R-1108 of 8 December).**
hold v RACK: https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map at 3:58 and 4:30.
On 8 December you agreed, for measurement, that size decides an uneven divide ("I think a) is fine. The wording
doesn't matter in particular"). Since then you have ruled against size at Apes v cope, hdm v Men 26:10, hdm v
hook, ohno v NwAy and hold v Men 4:52, and in the stored games the 7 Monk is in the larger part only 56% of the
time. At hold v RACK the 8 Monk and the Eles are hold's split at five and three (3:58) and still at four and
four (4:30), when the Earth Ele has gone with them: the size changed and the split did not.
- (a) Size is no longer a test of the main team. It is the last tie-break, after together, the monks and the
  flags.
- (b) Size stays the test at an uneven divide, with the exceptions listed one by one.

*Recommendation:* (a).

**Not asked, and why.** R-502 (a team round the back together is the main team) and R-560 (a split until the
rest join it) agree with the guide. R-335 and R-355 (an even divide: the flag side, the count of monks a
tie-break) are sharpened by it, not contradicted: I read "which monk" in place of "how many" (Decided by
Claude). R-364 (four pushing into a passive defence are a main team push) gets its test from the guide: the four
with the 7 Monk. HC v cope 2:30 needs a print before it can be asked. NwAy v SKT 14:50 (R-421) shows the guide
is not a hard rule, as you said; no question.

## 4. Round 8: it stays open, and what it builds next

*(Rewritten after his words added on 12 December: "I can have more steps for round 8, it seems like we haven't
build much for it yet." My first answer here was to close it now. That is withdrawn.)*

**Where round 8 stands.** `r8-join` 94969d5e holds the push fixes and the death facts at 322 and 0, and it is the
base every step below is built on. The name's branch `r8-name` 6a47defc stays as it is and is not joined: its
last step missed (A 309 and 13, C1 307 and 15, C3 314 and 8, D 308 and 14, joined 307 and 15). That name, the
seven lines in order, is finished with. No fifth mend of it.

**What the last hand-in adds to section 1.** `r8-name-2.md`, read whole. Mend D ("round the back is where a part
arrives, by the back door or in the base") turned a main team that holds the enemy in its own base, by the
front, into a split: Men v hold 17:44, Men v NwAy 1:08 and 6:08, RACK v hdm 0:52 and 0:56. The words "in its
base" cannot tell a split that came round the back from a main team that pushed in by the front. The monks can:
in every one of those five the part in the enemy's base has the 7 Monk. And the build's own print of hold v Men
4:52 shows that question 2 of read 2 was also put to him wrongly ("four at home against three out"): at 4:52
one of Men was at home, three were walking home, the Ranger was dead. His answer (b) fits what the print shows.
So both of this morning's questions described the positions wrongly. His (b) was right in spite of it; his (a)
is question 1 above.

**The further steps, in order.** Each names its row of the coverage grid. Steps 1 to 3 start now and wait on
nothing from him. Steps 4 and 5 need his yes, because they change how a play is cut and what a defender is.

| Step | What is built | Row of the grid | Who | Waits on |
|---|---|---|---|---|
| 1 | **The monks stored on every fight.** For each fight of a divided team, each second: which backline monks each side has in it (7 Monk, 8 Monk, Prot, by bar and slot), and none where none. A fact only; it moves no play | Splits and their answer; The main fight while a split is out; Deaths (it sits beside "no monk in range", R-1122) | Opus, on `r8-join` | nothing |
| 2 | **The name from his guide, measured on a copy, both orders.** Together (all but two) first. Then order X: the part with the 7 Monk (the Prot's where the line-up has none or he is dead), then round the back, the flags, size. Order Y: round the back first, then the monks. Printed for each: Classic pass and fail with every failing row named; set p5; read 1's test table; every moved play by kind; the 261 check stretches before and after. No mend after the print | Splits and their answer; The main fight while a split is out; A team held in its base | Opus, on a copy of `r8-join` | nothing (his answers to questions 1 and 2 pick X or Y; both are measured so the print does not wait) |
| 3 | **The defenders' marking set drawn** (read 2, section 2: about fifteen splits across its six shapes), each row listing every player of the defending team, where he stands, and which monks are at home. Put to him to mark "who defends this split?" | Splits and their answer (the other team's side) | Opus draws it; he marks | nothing to draw it |
| 4 | **A split's record cut by place and by the merge, the name put on last** (section 1). A part of a team on the other team's ground while the rest is elsewhere is an attack on that base from the second it arrives (R-1124) until it merges with the rest (R-1094) or goes home. The main-team name is then a label on the parts and cuts nothing. First a count: of the 58 readers of the name, which still need it. Then a Fable design read, then one Fable builder step | Splits and their answer; The main fight while a split is out; What a decision did to the numbers in each fight | Opus count, Fable design, one Fable builder step (the reason: every line of it is a GvG call on when an attack on a base starts and ends) | his yes; step 2's print |
| 5 | **Who defends a split**, designed from his marks on step 3's set, built in the same Fable builder step as 4 or straight after it | Splits and their answer (the other team's side); p5-8, p5-14, card 7's second check | Fable design, Fable builder | his marks on step 3; step 4 |
| 6 | **The place of a fight that moves into a pit** (p5-12): the play keeps its place along the way, or a fight that enters a pit is a new play (the 30 door-to-pit fights: pit NPCs join in 27, the Lord in 18, eight go in and come out). One question to him with those counts, then built | A numbers advantage from kills; A team held in its base; The Lord push | his answer, then Opus | steps 4 and 5 in, so it is asked once the fights are cut right |

**Why this order.** Steps 1 and 2 are his guide put to work at no risk: one stores a fact, one measures on a
copy. Step 2 tells whether the name by the monks holds his rows; if it is at the line it joins round 8 as the
label. Step 4 is the one that ends the trouble, because after it a wrong name is a wrong word and not a moved
play, and it should be designed with step 2's print in hand. Step 3 costs him fifteen marks and unblocks step 5.

**What I expect of step 2, and what I do not know.** From section 2's print I expect order X to meet the five
held-in rows, the five rows D lost, hold v Men 4:52, HC v cope 4:12 and hold v RACK 3:58 to 7:00, and to fail
hdm v hook's opening and card 22's name test only if the monks rank above the door (that is question 2). It is
not measured, and five forms of the name before it missed. If neither order is at the line, the name still does
not block round 8: steps 4 and 5 make it a label.

**The line for step 2.** 322 and 0, less only rows that his answers to section 3's questions change, each
named. Anything else: the print comes back to a Fable read with the failing rows, and nothing is tuned.

**The checkpoint** comes when steps 1 to 5 are in (6 if answered): one trial from the joined tree; the 15
truths; set p5's open checks each named met or open; the plays against round 7's by kind; the model page row by
row; the coverage count. He marks then: read 2's list (NwAy v hook 3:04, the new push at NwAy v Men 21:46, ten
quiet second fights, ten deaths where a monk was in range and then was not), the splits whose start or end
moved, the defenders where they changed, and the ten longest stretches still left on the monk check. No wording
is put to him. No Train batch.

## 5. The check of earlier rulings: standing, at every round's start (R-1128, his words of 12 December)

His words: "it doesn't just have to be a 1 time for 'rulings holding us back' it can do the same check for
future rounds if it thinks things are holding us back." So it is part of every round's start from now on, beside
the coverage grid's four questions (PLAN 12). For the handover, what the check is:

1. **List the rulings the round's readings rest on**, by number, from DEFINITIONS and the reading's notes.
2. **Set each against what he has said since:** his set 4 marks and anything later, and his newest guide. Where
   a ruling names a play, print who stands where at that play (`fa42-read-1/at.py` does it for any game, team
   and time) and read the ruling against the print.
3. **A ruling goes to him as a or b, before anything is built on it,** when a later mark of his reads the same
   shape the other way; when a build that follows it has failed his rows twice; or when the print shows the
   play was not as the ruling's question described it. Each with the play, its replay link and time, what
   changes in a report, and a recommendation.
4. **Every question that describes positions is checked against a print before it reaches him.** Both of read
   2's questions failed this. He does not watch replays to answer, so what he is told is what he rules on.
5. **A ruling stands until he answers** (R-1128), and an answer of his is never re-asked in the same round
   unless the question itself was wrong, which is said in the first line.

This round's check is section 3. For the builders: a row that fails because an earlier ruling and a later one
disagree is not mended and not failed. It comes back named, for an a or b.

## Decided by Claude (his to overrule)

- Round 8 stays open on `r8-join`, as he said; its further steps and their order are section 4's. The seven-line
  name gets no fifth mend, and C3 alone is not taken.
- Step 2 measures both orders (the monks above the door, the door above the monks) so it does not wait on him.
- The check of earlier rulings is run as section 5 sets out; a question that describes positions is checked
  against a print before it reaches him.
- The monks are stored as a fact on every fight of a divided team, and used as the second test of the name and
  as a standing check; they are not used to tell the fights.
- "The 7 Monk" for the engine is the backline monk by his bar (R-698) in party slot 7; the Prot's part stands in
  where a line-up has none or he is dead.
- At an even divide, the tie-break is which monk, not how many (R-355 sharpened).
- A divided second, for the count: five or more alive and the largest group under all but two of the living.
- Questions 1 and 2 are put again though he answered both this morning: the first was misdescribed, the second
  disagrees with his own guide given in the same message.
- The split record's cut without the name is round 8's step 4: a count, a Fable design, then one Fable builder
  step, on his yes.

## Not done, said plainly

- The name by the monks is not measured against the Classic rows. Section 2's "19 of 24" is my print of 24
  moments, read by me, not a score.
- The count uses round 7's name. Where that name is wrong the 81% is wrong with it; the true figure for his own
  eye is likely higher, and I cannot show that.
- I read none of the 261 stretches one by one, and no replay by eye. Positions are the engine's groups and place
  names at even seconds; "at the back door" is the place of a group's first player.
- HC v cope 2:30 is not understood and not asked.
- November's shift is 16 games on the engine's own name.
- I did not check how many of the 58 readers of the name would still need it once the split record is cut by
  place. That is the design step's first count.
