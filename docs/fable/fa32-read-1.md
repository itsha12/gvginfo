# Fable Analysis 32, read 1: Step 6 specified (9 December 2026)

**In short.** Step 6 was to be two things: a split record read by the second (so that 5a', the split that ends
at the merge, can go in), and the answer to a split counted anew by R-1093. I read the code and his rows before
writing, and the second half does not survive the reading.

1. **The answer is not moved.** The plan was to count a split's defenders as "the enemy players in the split's
   told fight". On his marked rows that count is wrong in both directions, and today's count is the one he
   marked: where the two differ on a row he marked correct with the defenders named, today's agrees with his
   line 15 times and the told fight's never. Section (b).
2. **Step 6 is therefore one build: the record read by the second (6a), then 5a' on top (6b).** Twelve places
   in the plays, and eight other modules, ask something of a whole record; each is listed with what it asks.
   Section (c).
3. **One of those whole-record tests tells full collapses that did not happen, today, before any 5a'.**
   "Five or more went home for it" is counted over the whole record and dated at the first of them. Seventeen
   plays of the development set are told "met by a full collapse" by it alone; asked of its own stretch, seven
   stay and ten go. **One of the ten is a row he marked Classic, correct** (hold v RACK 7:00). One short
   question for him, section (e).
4. **Men v hold 10:40, the answer's "first test", is not Step 6's.** Main counts five defenders there, the
   branch counts two and then one since the fights switch went on, his answer was three. The cause is which
   fight a defender is given to (R-519) once the told fight holds a split and a lone main-team player, which is
   Step 7's subject. It moves there with its trace. Section (d).

Nothing here turns on his answer to the morning's two-part question. The three games at that shape (Apes v
cope ce7e957d, ohno v Book 9eb315c2, hdm v Men 368cb5d2) are listed apart in the builder's report and not
judged until the name's step.

**Read whole:** the three handovers, Fable Analysis 31's four reads, `rebuild-step5c.md`, his words of 4, 7
and 8 December, WRONG-TURNS 44 to 58; `jobs.split_plays` on `r6-rebuild` 6349cf58 line by line (698 to 1240),
`_push_not_split`, `_split_on_carrier`, `push_plays`, `_K.died_main`; `Moments._over`, `attempts`,
`_attempt`, `_named`, `_team_groups`, and the reading of R-519 in `_numbers`; R-439, R-512, R-519, R-560,
R-1092, R-1093, R-1094 in the register; `item2-d.md` (where the "34 of 82" came from).
**Measured and traced by me** (`fa32-read-1/`, on a copy of 6349cf58 outside the repository, the fights switch
on and the hold on unless said): every attacker's split play at his Classic split rows in the development
set, by the second, beside the told fight's players and the names' answer (10 games hold all 87 rows; 85
plays on 78 rows); Men v hold 10:30 to 11:10 three ways (main's reading, the fights switch, the hold); Crew v
hook fae27012 4:36 to 7:12; Dz v Team 5:06 to 6:18; hold v RACK 7:00 to 7:46 and 12:56 to 13:44; which clause
tells each full collapse, all 82 games (3,192 split plays, 507 records).
**Not read or run:** any score, self-check or `compare.py` (the builder's); `jobs.py` 139 to 300 beyond the
lines that touch a record; the other modules beyond those lines; the thirteen unread games of
`gone_new_5ap.md`; the 1,091 changed plays of the hold.

## (a) Why the "34 rows" are now 31, and what reading them shows

The 34 of 82 were counted on `r6-fights` f99d718b, before his rule for the second (R-1110) and mends A and D.
Counted again on 6349cf58: of 85 split plays at his Classic split rows, the told fight holds the same
defenders as the play in 54, more in 14, fewer in 14, others in 3. (`sum_diff.txt` lists the 31, each with its
row, link and both counts; `sum_all.txt` all 85.)

A fact about the test itself, which changes how much 322 and 0 is worth here: **177 of the 220 checks on his
Classic split rows ask only that a split play of that team starts within six seconds of the one he saw.**
Fourteen pin the number of defenders. So the score sees a change to the answer only where it moves a start.
His evidence on the count is the line he was shown and marked, and I set today's play beside that line
(`marks_beside.txt`):

| Rows he marked correct, the shown line naming its defenders | Today's count agrees with his line | Differs |
|---|---|---|
| The told fight agrees too | 37 | |
| The told fight differs | **15** | 3 (two with no number in the shown line; one 1 v 3 against his 1 v 2, HC v cope 0:46) |

The told fight fails in two ways, each read against the replay:

- **It takes the whole enemy team** (14 plays). His rule for a fight links through the enemy, so a split and
  the main fight 2,000 apart are one told fight (Fable Analysis 30's finding for a team's parts; the same
  here). hold v RACK 2:16 to 2:44 (https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map): hold's
  8 Monk, Fire Ele and Air Ele at RACK's back door, nobody on them, marked correct as "against 0 defending";
  the told fight gives eight. Dz v Team 3:20, 6:54, HC v cope 2:08, hold v RACK 19:48 the same.
- **It misses a defender who is fighting nobody** (14 plays): the player R-512 is about, who stands in his
  pit or between the split and his NPCs. hold v RACK 12:58 to 13:42 (same link, from 13:00): RACK's Water Ele
  stands in his pit 2,500 to 4,200 from hold's two Eles at the back door, in no fight; marked correct as
  "2 v 1 (Water Ele)"; the told fight gives nobody. Dz v Team 5:08 to 6:18
  (https://gvg.report/report/15a20f7a-0112-519a-a5f9-797a6822bf1b#map, from 5:20): Dz's 8 Monk, carrying his
  flag, comes to Team's Warrior and 7 Monk and is on them from 5:30; marked correct "2 v 1 (8 Monk)"; the
  told fight gives nobody until 6:02. HC v cope 0:20 (the lone defender carrying his flag, R-430), Men v hold
  3:02 (his own words on that row: "ranger and 8 monk defending", from their pit) the same.

**So the count `split_plays` has is his count, built from his marks row by row, and the told fight is not a
substitute for it.** That is the reading the handovers asked for before the answer was built, and it says:
do not build it.

## (b) What R-1093 still asks of the answer, and where each part stands

His sentence (5B, "I agree as recommended"): the answer is "the defenders fighting it, or giving ground in
front of it while it follows them; a defender who walks off to another fight has left; enemy players near it
but not turned to it are counted apart, as in reach".

| Part | Today | |
|---|---|---|
| Fighting it | within 1,600 of a split player, or acting on one, for 12 s (R-350), and not standing among three of the split's team mates | his marked count; kept |
| Standing in the way without fighting (R-512) | `blocks`: on his own ground, no further from his Lord than the split, the split nearer him than any group of its team mates | his marked count; kept |
| Walks off to another fight | his stay ends when he is out of reach; R-519 gives him to one fight | see (d) |
| In reach, counted apart | not on the play; stored beside it since round 6 as the space of a split in walked seconds (`facts3.split_space`) | nothing to build |

Two moments where today's count and R-1093's own examples differ. Neither is mended in Step 6.

- **Crew v hook 4:58 to 5:22** (https://gvg.report/report/fae27012-dd9a-5d52-a821-89a22a89d957#map, from
  4:54; run alone, not in the development set; `crew_v_hook_436.txt`). Crew's four stand at hook's back door.
  hook's Stand Mes, Warrior 1 and Prot stand in hook's pit 1,650 to 3,000 from them, hitting nobody; from 5:16
  the Stand Mes and Warrior 1 go to the front. The engine tells "4 against 3 defending (Stand Mes, Prot,
  Warrior 1); the whole team turns on it: full collapse". The full collapse is the whole-record fault of
  section (c), item 5: nobody turned. The three defending are R-512's pit-standers. R-1093's example calls
  those two "in reach until about 5:15, then gone to the front". Two of his rulings touch here; kept for him
  after the build shows the play without the false collapse (section e).
- **Men v hold 10:40**: section (d).

## (c) Step 6: the specification

One build on `r6-rebuild`, behind `GVG_MAIN_BUILD` (so the default plays of the branch do not move), in two
measured parts, one hand-in.

### 6a. A record keeps each member's own spells, and everything that asks "who is on it" asks it of the second

His sentence: "Who is on a split is who is there at that moment, not everyone the split ever had" (R-439).

The record. `_attempt` already holds each member's spells (`span[a]`) and publishes only the first start and
the last end (`from`, `to`). It publishes the spells too. *(Added: the field's name, and that `from` and `to`
stay as they are for the readers that want the record's ends.)* Nothing else in how a record is made changes.

"On it at second u" is: inside one of his spells, *(added, copied from Fable Analysis 31's scratch, the one
measured: widened by `SPLIT_GAP_S` either side, and anything after his last spell left to `split_plays`' own
following as today)*. One helper, used by every reader below.

Every use of a whole record that I found, what it asks today, and what it asks of the second. The builder
reads each before changing it and reports any I missed (I counted twelve in `jobs.py`).

| # | Where | Asks of the whole record today | Asked of the second or the stretch |
|---|---|---|---|
| 1 | `split_plays`, `raw` | he is on it from his first second to his last | he is on it inside a spell (the scratch: 7 split plays differ, one game, hold v Dz 15:24) |
| 2 | `split_plays`, `mates` (in `raw`, `at_main`, `blocks`, the heads of a turn) | the rest of his team is whoever the record never lists | whoever of his team is not on it at that second. The fault at OG v cope 2:58: the Hammer, back with his main team, could not be seen to be with it, because the record's five left only three as "the rest" |
| 3 | `split_plays`, `chased` | the chasing record stood in the field and took no NPC, start to end | R-1092 in its own words: "stays the answer while the group it is chasing is in front of it, until that group is dead or back with its team; if it then stays on their ground and hits their NPCs or their base, it is a split from that second". The chase is the stretch while the split it answered is still out; what its players do after is read from that second. **Trace before building** (below) |
| 4 | `split_plays`, `was_defending` | he once came to that enemy split's defence, at any time in its record | he was on its defence, or gone home for it, no more than `SPLIT_GAP_S` before he joined this one *(added: the record's answer keeps each defender's spells, as its own loop already reads them)* |
| 5 | `split_plays`, `kind_of` and `full` | five or more went home for it at some time in the record, and the first of them in this stretch | five or more began to go home for it in this stretch *(added: "began" is each player's own first second at home, which the record's loop has and does not keep)*. Measured below |
| 6 | `_push_not_split` | every player the record lists is on the flagger; the record began near the push and ended "left" near its end | the players on it at the push's second are on the flagger; their own spell began near the push and ended by their leaving near its end |
| 7 | `_split_on_carrier` | a record is open at the push's second and lists the pushers | the pushers are on it at that second. The five pushes on cope's flagger lost under 5a' (OG v cope 2:44, 3:34, 4:30, 8:48, 10:00) |
| 8 | `_K.died_main` | a death between his first and last second on a record is a death on the split, not at the main fight; the same for the defender near him | inside a spell (the 2 s before and 8 s after kept) |
| 9 | `_flag_rows` (the second runner of a double run) | he was on a split, first second to last, when he went back | inside a spell |
| 10 | `split_plays`, the stored record of a split (`own_split`, `lord_damage`) | the other team has a record open; damage to the Lord by anyone listed, first second to last | players on it at that second; inside a spell |
| 11 | the opening (`jobs.py` 256 to 301) | which records set out by the opening, and who | the record's start: unchanged by this |
| 12 | `x["way"]`, `x["t0"]`, `x["t_in"]` on a play | the founders' door, the leaving, the crossing | the first stretch only, as today; the door is already read stretch by stretch |

Stored facts that read a member's first second to his last as one window, and take the spells instead:
`flagstate.py` 242, `situation.py` 159 to 163, `statemoments.py` 287, `decisions.py` 509 to 519, `facts.py`
1001, `facts3.py` 310 (the space of a split), `tested.py` 798, `story.py` 155 to 169 and 230. No play reads
them; each is reported with what moved.

**Item 5, measured** (`full_collapse_clause.txt`, `went_back_by_stretch.txt`; the hold on, no 5a'). Of 110
plays told as a full collapse, 76 are told by a turn (R-508), 17 by the numbers with no turn, and **17 by the
went-home clause alone, every one of them with no more defenders than split players**. Asked of its stretch:

| | Plays |
|---|---|
| Stay a full collapse (five or more went home within the stretch: BcS v hook 6:34, Dz v Crew 3:56, push v True 1:20 and 10:06, xxx v ohno 24:54, 옷옷옷옷 v Team 6:16, RACK v chic 8:22) | 7 |
| Go (the five came home over minutes: hold v RACK 7:00, one at 7:00 and four at 9:24; NwAy v Men 6:10, one at 7:00 and four from 8:22; BcS v hook 9:58; NwAy v Men 16:14 and 16:46; NwAy v ohno 1:30; Team v BcS 4:42; hold v Dz 2:20; push v True 3:32; xxx v ohno 18:08) | 10 |

I read one of the ten against the replay, hold v RACK 7:00 (section e): seven of RACK are at the stand
fighting hold's five throughout. I did not read the other nine. Under 5a' records are longer and this clause
would tell more of them, which is why it is in this build and not left.

**Item 3, a trace before it is built.** NwAy v hook 2:30 to 5:10
(https://gvg.report/report/dae60f33-00a0-5b98-ae10-69a8b5424269#map), with 5a' on: hook's split record and
NwAy's, reading by reading; where NwAy's four stand, what they hit, and the second hook's split is dead or
back with its team (his words: its Air Ele dies at 3:48). The test is his mark: no split of NwAy's told from
3:04. What is told of NwAy's four after hook's split is gone is not his marked row; it is listed for me to
read. hdm v 옷옷옷옷 3:46 (review key s1-26) stays a split of its own.

**Report for 6a alone** (the switch on, against the hold's plays at 27dfb63b with the switch on): the score at
the switch, every failing row with link and time; `jobs.selfcheck`; `compare.py` by kind with every gone and
new play; the stored facts that moved; the switch off, byte for byte.

### 6b. 5a' on top

`rebuild-step5b/step5a_prime_measured.patch` as measured: a split a record holds does not end by its main team
stepping onto the enemy's ground, it ends at R-1094's merge or when the name takes its players (R-511),
whichever is first. Not a word of it is changed.

Named tests, beside the 322:
- NwAy v hook 3:04: no split of NwAy's (s1-20).
- OG v cope (https://gvg.report/report/84586253-61c8-5848-ad75-1bfda24302ba#map): no collapse at 2:58; the
  Hammer and the 8 Monk leave OG's split at about 2:26 and join it again at 4:32; one split told to 22:56.
- OG v cope's five pushes on cope's flagger are told.
- hold v RACK 7:00 to 7:46: reported as it reads; it is his to call (section e).
- The guards: HC v cope f1-3d0f-20 line for line as the hold's; no split record of Men's three at hold v Men
  4:46 to 5:36; HC v Team 13:22 and Men v hold 11:08 as told ends.

**Report for 6a with 6b:** as for 6a, and 0e's two tables, the history rows that do not hold, and the gone and
new plays of the three five-and-three games listed apart.

**Stop** on any passing row failing or any named test failing: hand in the rows, tune nothing. I trace the
first failing row of each game before anything else is written. **If it is 322 and 0**, nothing is called
built until I have read the gone and new plays against the replay: the ten longest of each, every play of the
two games Fable Analysis 31 found false plays in, and the thirteen games he did not read.

What I expect, said as an expectation: 6a alone moves few plays (the scratch's seven, the ten full collapses,
and whatever items 3, 6 and 7 move, which nobody has measured); 6b then gives the long records without the
false collapse. I make no forecast of the score.

## (d) Men v hold 10:40: traced, and moved to Step 7

https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map, 10:40 to 11:08 (`men_v_hold_1040.txt`).
Men's Hammer, 7 Monk, Mesmer, Ritualist 1 and AoB Derv come in by hold's back door; Men's Ranger walks up
alone by the front; the rest of Men arrive by the front from 10:58, and the two parts merge at about 11:06.

| Reading | Who defends Men's split |
|---|---|
| His mark of 17 November | "5 players defending" |
| His answer of 7 December ("the way you read new is correct") | three: Water Ele, Prot, 7 Monk; the base defended from two doors. The check for three is open in the key |
| Main today (fights switch off) | five, 10:40 to 11:08, every one by R-512's standing in the way |
| The branch (fights switch on; the hold changes nothing here) | two from 10:40 (Water Ele, Mesmer), one from 10:52 (Water Ele); and Men's AoB Derv is off the split |

Where each of hold's five is, 10:42 to 10:58: the Water Ele 1,580 closing to 630 from the split, trading with
Men's Hammer and Mesmer. The 7 Monk 1,430, 1,290, 1,410 from it, then back to 2,160. The Prot in his pit
2,580 to 1,730 from it. The Earth Ele 3,380 closing to 1,330, trading with Men's Ranger at the front
throughout. The Mesmer 3,210 to 2,040 from it and 1,980 to 1,390 from Men's players at the front.

Why the branch reads two and one: from 10:48 the told fight holds Men's five, Men's Ranger and hold's five as
one fight, the main fight's numbers are read there as six against five, the question of R-519 (which of two
fights a player counts in) now arises for every one of them, and its reading gives the 7 Monk, the Prot, the
Earth Ele and the Mesmer to "the main fight" (the monks by whom they heal). On main the question never arose.

So the fights switch moved this count from five to two, eighteen seconds before the merge, and no check saw
it: the check for five was retired on 7 December and the check for three is open. It is neither of his
readings. **It is not mended in Step 6**, because the mend is in what "the main fight" is while a split has
not merged with its team (R-1093: two teams until they properly merge), and that is Step 7 (numbers in every
fight a main team stands in, R-519 asked of every fight). **It becomes Step 7's first named test**, three
defending from 10:40 to the merge, with this trace. The Earth Ele out by his trades with the Ranger is
already what his answer of three says; the two monks are the residue.

## (e) For Denning

**One short question, not urgent; it gates nothing, and can go with the morning's or wait for the marking.**

**hold v RACK 7:00 to 7:46** (https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map; look from
7:00 to 7:50). hold's Air Ele and 8 Monk walk out on RACK's side of the field, 2,100 to 3,600 from RACK's
team. Seven of RACK are at the stand fighting hold's other five the whole time (the eighth is running flags);
none of the seven goes home until 9:24. The row he was shown said "two players against 0 defending ... the whole team turns on it ... full
collapse", and he marked it Classic, correct.
- **(a) Not a collapse: a split of two with nobody defending it, 7:00 to 7:46.** Recommended. The engine
  called it a full collapse because five of RACK went home at some time in the next five minutes.
- **(b) It is a full collapse as shown.**
With (a) the row's words change from "met by a full collapse" to "undefended" when Step 6 is built, and I say
so here because it is a row he has marked.

**Kept, not asked now** (each waits on a build, so that he is shown the engine's reading and not a guess):
- Crew v hook 4:58 to 5:16 (link in section b): hook's Stand Mes and Warrior 1 stand in their pit facing
  Crew's four at the back door for about eighteen seconds and then go to the front. By R-512 they defend the
  split while they stand there; by R-1093's example they are only in reach. After Step 6 the play reads
  "4 against 3 defending" without the false collapse; it goes to him then.
- Men v hold 10:40: his answer of three stands; nothing to ask.
- From the earlier handovers, still owed: the far-player moments, the kill table both ways.

## Decided by Claude (his to overrule)

- The answer to a split is not moved onto the told fight or onto the stored names. `split_plays`' own count
  stays: it is the count his marked rows carry.
- Step 6 is 6a (the record by the second, twelve uses in the plays and eight stored facts) and 6b (5a' as
  measured), one build behind `GVG_MAIN_BUILD`, measured with the switch on.
- "On it at this second" is inside a spell widened by `SPLIT_GAP_S`, as the scratch measured it.
- The went-home clause of a full collapse is asked of its stretch; hold v RACK 7:00 changes with it and is put
  to him.
- The chase is read by R-1092's own words and traced at NwAy v hook before it is built.
- Men v hold 10:40 is Step 7's first test, not Step 6's. Its open check stays open.
- The three five-and-three games are listed apart and not judged until the name's step.
- Proposed, not done, and not mine to do: his marked-correct split rows carry the size and the defenders he
  was shown; as checks they would make the score see the answer (52 of 55 hold on the branch today). The
  co-ordinator's call whether the key takes them.

**For WRONG-TURNS, one line (the project's, found by this read):** "9 Dec 2026. The fights switch was set on
at 322 and 0 while it moved the defenders of Men v hold 10:40 from five to two (his answer: three); the check
for five had been retired and the check for three was open, and 177 of the 220 checks on his Classic split
rows ask only for a start. A switch judged by the score alone. The rule: before a switch is set, the plays at
his marked rows are set beside the lines he was shown (size and defenders), not only scored; and a plan to
replace a count (the answer by the told fight) is measured against those lines before it is specified, as it
was here: 15 to 0 for the count already there."
