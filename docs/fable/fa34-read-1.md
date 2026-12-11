# Fable Analysis 34, read 1: Step 7 traced, counted and specified in part (9 December 2026)

**In short.**
1. **How numbers are read today:** one fight at each reading, the fight holding half of team 1's main team, and
   only failing that team 2's. Over the 82 development games the two main teams stand in the same fight for 82%
   of the seconds, in two different fights for 4.7% (114 stretches of 12 s or longer, 3,908 s, 40 games), and in
   those the second fight is not read. Section (a).
2. **Step 7a, the second fight read with R-519 asked of it, is measured and can be built:** the self-check
   stays 0 (it read 3 in round 6's build, which asked R-519 of the first fight only), **no play goes**, and 31
   numbers rows come, 16 situations in 13 games. One condition is needed, found by reading the first
   measurement's moved plays: a second fight that is a split's own fight is left to the split. Section (b).
3. **Eleven of those 16 situations are fights of one or two players a side**, read as "the main fight" because
   the main team's name is carried by one or two players at that second. That is the name's fault, not the
   numbers'. In 2,788 of the 84,672 seconds read today the name is on one or two players while five or more of
   that team are alive. Section (b), and for the co-ordinator in (e).
4. **Men v hold 10:40 is traced to the reading and the second, and I specify no mend.** Three mechanisms give
   "two, then one" where he answered three. I measured four candidate mends on all 82 games. None gives three:
   the best gives four (his three and hold's Mesmer), moves about 300 plays in 34 games and touches 17 rows he
   marked Classic, correct. Section (c).
5. **Two clauses in the engine are built on the mark he replaced on 7 December** ("5 players defending"), and
   both are in the way of his three. One is in `split_plays` (Step 6's ground). Section (d).

**For Denning: nothing new.** Nothing here gates on him.

**Read whole:** the handovers of Fable Analysis 29 to 32, read 1 and 2 of Fable Analysis 32, read 1 of Fable
Analysis 33, his words of 4, 7 and 8 December, WRONG-TURNS 44 to 61, HANDOFF; round 6's `item2-d.md` section 3
and Fable Analysis 28's reads 3 to 5 (the withdrawn build of this step); `Moments._numbers`, `_numbers_in`,
`_split_candidates`, `fight_side`, `fights`; `jobs.numbers_plays`, `selfcheck`, `split_plays` 770 to 870;
R-350, R-351, R-421, R-506, R-512, R-513, R-519, R-1093, R-1094, R-1110, R-1111; review key row f1-572c-37.
**Measured and traced by me** (`fa34-read-1/`; a copy of `r6-rebuild` c77c8935 outside the repository, the
fights switch on and the hold of the name on unless said; `switches_moments.diff` and `switches_jobs.diff` are
every line I added): Men v hold 10:30 to 11:10 reading by reading, each defender's trades and the two passes of
R-519's reading; all 82 development games for the count of section (a), hold on and off; every candidate below
alone on all 82 (`jobs.plays` whole, split, numbers and the rest), with `jobs.selfcheck`; the moved plays set
beside his rows in the key.
**Not read or run:** any score or `compare.py` (the builder's; my comparison counts a changed line as one gone
and one new); the replay itself for any moved play (I read positions and fights, not the map); the moved plays
of the candidates of section (c) one by one; the stored facts.

## (a) How the numbers are read today, counted

`_numbers` reads one fight a reading (every 2 s): for team 1, the told fight with players of both teams that
holds half or more of its living main team; if team 1 has none, team 2's. Everything after (who counts, R-519,
the stretches) is asked of that one fight. Seconds of the 82 games (93,262), by where the two main teams stand
(`count_hold_on.txt`; the hold off differs by under 0.2 points):

| | Seconds | |
|---|---|---|
| Both main teams in the same fight | 76,766 | 82.3% |
| Neither in a fight with the enemy | 8,590 | 9.2% |
| **In two different fights** | 4,408 | 4.7%: team 1's is read, team 2's is not |
| Only team 2's main team in a fight | 2,042 | 2.2% (read) |
| Only team 1's | 1,456 | 1.6% (read) |

Every fight with players of both teams that is **not** the one read, followed while it lasts 12 s or longer
(`others_on.txt`, each with its link):

| The fight | Stretches | Seconds |
|---|---|---|
| Holds half a main team; a told split counts half its players or more | 102 | 9,780 |
| **Holds half a main team; a told split counts some of them** | 24 | 1,118 |
| **Holds half a main team; no told split counts any** | 27 | 796 |
| Holds no main team; a told split counts half or more | 355 | 24,800 |
| Holds no main team; some | 43 | 1,824 |
| Holds no main team; no told split (side fights: a flagger pushed, one on one) | 148 | 3,658 |

So the ground Step 7 can add is the two bold rows: 51 stretches, about 1,900 s in 82 games. It is small.

**R-519's question** (which of two fights a player counts in) arises today 1,035 times (585 defenders, 450 split
players). The name the main fight is chosen by is on one or two players, with five or more of that team alive,
in 2,788 of the 84,672 seconds read.

## (b) Step 7a: the second fight read, R-519 asked of it

His ruling: "A numbers advantage is read in every fight on the map, not only where the main groups meet"
(R-351). Round 6 built it and withdrew it: the second fight was read without R-519's question and three
players counted in two fights at once (R-488).

**First measure (`R2`):** the same reading run whole on the second fight, R-519 included, the answers joined (a
player stands in one fight of a second, so the two sets of answers never meet). Self-check 0. 34 numbers rows
come. But 41 split lines go and 45 come in eight games, and I read two:
- **옷옷옷옷 v Team 17:26 to 17:52** (https://gvg.report/report/c8e26dc9-8cfb-5a36-aa1a-38f8c416753d#map, from
  17:24; `t_team1726_r2.txt`). Today: "two players (Fire Ele, Air Ele) against 4 defending (7 Monk, Hammer,
  Ranger, 8 Monk)". From 17:36 Team's Hammer and 7 Monk are in a fight with four of 옷옷옷옷 on the field; the two
  Eles are each alone elsewhere. `R2` reads two defending (Ranger, 8 Monk). By the fights that is the better
  reading.
- **hdm v Men 5:40 to 6:02** (https://gvg.report/report/368cb5d2-f517-5137-ae27-0607789747a8#map, from 5:36;
  `t_hdm540_r2.txt`). The second fight there is hdm's split of four against Men's four at Men's back door: Men's
  main team by name is its four defenders. `R2` gives every player in it to the split but Men's Ritualist, who
  comes for twelve seconds and is given "the main fight", in a fight where nobody else is in a main fight. The
  told play "collapse by Ritualist from the main fight" goes and three plays become one of ten minutes. That is
  a fault: a second fight that is wholly a split's fight has no main fight in it to give anybody to.

**Second measure (`R2b`), the one I specify:** the same, and a reading of the second fight is left out where
half or more of its players are counted by the split's own reading at that second (on the split or defending
it): that fight is the split's and is told there, as he marked at RJT v RACK 11:08 ("you called this fight and
period a split already", R-483, R-488). *(Added by me: "half or more", the measure `numbers_plays` already uses
for the same question; "the split's own reading" is the silent pass `_split_candidates`.)*

Measured on all 82: **no play gone; 31 numbers rows new in 13 games; self-check 0.** It does not move
옷옷옷옷 v Team 17:26: that play stays at four defending, and is kept as a moment for section (c)'s question.

The 16 situations (the larger side first; `moved_R2b.txt` has both rows of each and the links):

| Smaller side three or more (5) | Smaller side one or two (11) |
|---|---|
| Team v BcS 1:28, BcS 7 v 4, field on BcS's side | Apes v BcS 20:58, 2 v 1, the stand area |
| Book v One 10:08, One 5 v 4, Book's front door | Apes v cope 13:22, 3 v 1, Apes's pit |
| Apes v cope 6:58, cope 4 v 3, Apes's pit | BcS v hook 6:30, 3 v 2 |
| NwAy v Men 506102ee 4:32, Men 4 v 3, the stand | Book v Apes 22:24, 3 v 1, Apes's front door |
| Men v RACK 12:22, RACK 4 v 3, RACK's pit | OG v cope 11:40, 3 v 1; 26:00, 4 v 2 |
| | RJT v RACK 11:08, 2 v 1, the stand |
| | ohno v Book 13:34, 4 v 2; ohno v NwAy 1:26, 4 v 2 |
| | xxx v ohno 16:00 and 16:42, 3 v 2 |

The eleven on the right are each "the main fight" only because the name sits on one or two players there. I
add no size limit to hide them (R-465): they are the name's to mend, and they are listed so that the name's
step can be judged on them. Apes v cope is one of the three games waiting on his answer to the morning's
question; its two rows are listed apart.

**Specification for the builder (after Step 6 is committed; behind `GVG_MAIN_BUILD`; one hand-in).**
1. `_numbers` keeps, beside the fight it reads, the other main team's fight where the two stand in two
   different fights, chosen by the same line (half or more of that team's living main team, the largest).
2. `_numbers_in` is run on it whole, as on the first, R-519's reading included. The two answers are joined:
   who is given to which fight, the log, the players who have not left (R-579), the level stretches. Each
   stretch of the second fight is marked as such.
3. A reading of the second fight is left out as above (half or more of its players counted by the split's
   silent reading).
4. Nothing else changes. My scratch is the `R2` and `R2b` blocks of `switches_moments.diff`; build it properly,
   do not lay the scratch in.
**Report:** the score at the switch with every failing row; `jobs.selfcheck` (0, or the match); `compare.py` by
kind with every gone and new play, against 6a's plays with the switch on (I expect none gone and the 31 new
rows; Step 6's later parts may change that); the switch off byte for byte; the 16 situations in a table with
both sides' counts; `beside.py`. **Stop** on a passing row failing, on a self-check above 0, or on any play
gone: hand in, tune nothing. No row of it is ready (R-496) until he has marked the 16 at the checkpoint.

## (c) Men v hold 10:40: the trace, and four mends that do not give three

https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map, 10:40 to 11:08. Men's Hammer, 7 Monk,
Mesmer, Ritualist 1 and AoB Derv at hold's back door; Men's Ranger alone at the front; the rest of Men come by
the front from 10:58 and the parts merge at about 11:00 to 11:06. His answer: three defend (Water Ele, Prot,
7 Monk). The branch tells "4 against 2 (Water Ele, Mesmer) from 10:40, 4 against 1 from 10:52".

What happens, reading by reading (`mvh_off.txt`, `mvh_def.txt`, `mvh_ev.txt`):
1. **The split's own reading counts all five of hold as defenders from 10:40**, by standing in the way (R-512).
2. **No main fight is read until 10:48.** From 10:48 one told fight holds Men's five, Men's Ranger and hold's
   five (hold's five link the two doors), and it is read as the main fight because it holds "half of Men's main
   team": the Ranger, alone, is Men's main team by name. R-519's question arises for all five of hold there,
   from 10:48, eight seconds after they began to defend.
3. **Second by second, R-519's reading gets his answer for the two monks:** hold's 7 Monk and Prot read "the
   split's fight" at every reading from 10:48 to 10:56, "the main fight" from 10:58 (they trade with Men's
   Hammer and AoB Derv, who at 11:02 and 11:04 are no longer on the split: the merge).
4. **Then the twelve-second clause undoes it.** "A turn of under 12 s is no turn" is asked of the stretch since
   the question arose (10:48 to 10:56, ten seconds), not of the time he has been defending (from 10:40, eighteen
   seconds). The ten seconds are folded into "the main fight", and with them the eight before: the 7 Monk and
   the Prot are never counted on the defence at all.
5. **hold's Earth Ele** trades with Men's Ranger at the front door from 10:42 to 10:56, 1,130 to 1,780 from him
   and 1,740 to 3,380 from the split. Those trades are not counted, by a clause: "one enemy walking up alone
   draws nobody off the defence". Section (d).
6. **hold's Mesmer** hits nobody and heals nobody until 11:04. From 10:40 to 10:54 he is nearer the Ranger
   (1,390 to 2,330) than the split (2,040 to 3,650); at 10:56 he is 1,000 from both. Nothing in R-519's words
   places him; the reading leaves him where the split's reading put him, on the defence.

Four candidates, each alone on all 82 games (`mvh_cfg.txt` for this game; `moved_*.txt` for every play):

| Candidate | Men v hold 10:40 reads | Gone | New | Games |
|---|---|---|---|---|
| Today | two, then one | | | |
| A: the head of the stretch counts the seconds he already defended | five to 11:04, nobody ever in the main fight | 78 | 83 | 12 |
| A2: the same at both ends (the tail counts the seconds after, in the main fight) | five to 10:54, four at 10:56, then one | 208 | 195 | 30 |
| B1: a lone enemy's trades count | no change | 115 | 117 | 15 |
| A2 and B1 | **four** (Water Ele, Prot, 7 Monk, Mesmer) to 10:56, then one | 312 | 296 | 34 |
| B2: `blocks` counts a lone enemy (in `split_plays`) | two (Water Ele, Prot) | 175 | 145 | 20 |

A2 with B1 touches 17 rows he marked Classic, correct (`rows_A2B1.txt`: HC v cope f1-3d0f-5, 7, 8, 11, 13, 15;
Dz v Team f1-15a2-5, 6, 9; Men v hold f1-572c-23, 29, 32 among them). I have not read whether each still
passes; one of them, f1-3d0f-15, is the row that stopped Step 6a's first build.

**So I specify none of them.** The count goes from two to four, not to three, at a cost nobody has read. The
honest position: his three needs (i) the fold of point 4 mended, (ii) the lone-enemy clause of point 5 gone, in
two places, and (iii) a line for a defender who trades with nobody and stands nearer the other door (point 6),
which no ruling gives. (iii) is a new test of membership, and by the rule of mend C (WRONG-TURNS 53) it goes to
him as moments first, not into the engine. The moments I would show him, once a build can show the engine's
line beside each: Men v hold 10:40 to 10:56 (hold's Mesmer), 옷옷옷옷 v Team 17:26 to 17:52 (Team's Hammer and
7 Monk, in another fight 17:36 on). **The open check on f1-572c-37 stays open.**

What I would measure next, and only on the co-ordinator's word, since it is not small: A2 alone scored by the
builder with `beside.py`, so that the 30 games are judged against his lines and not my count. It is the one
candidate that is a rule's own words ("a turn of under 12 s is no turn", asked of the time he was really
there) and not a new test.

## (d) Two clauses built on a mark he has replaced

On 17 November he marked this row "5 players defending". On 7 December, asked again, he said the reading of
three was correct; the check for five was retired in the key. Two clauses were written for the five, and both
are still in the engine, each citing that mark in its comment:
- `Moments._numbers_in`, the defender's trades under R-519: an enemy off the split counts only if he stands
  with another of his team ("one enemy walking up alone draws nobody off the defence ... Men v hold 10:42 ...
  '5 players defending'"). It leaves out trades in 181 of the 585 defenders' stretches, 36 games
  (`lone_on.txt`).
- `jobs.split_plays`, `blocks` (R-512's standing in the way): the split is "the one he faces" unless a group of
  two or more of its team mates is nearer ("Men v hold 10:48, '5 players defending'").

Taking the first out alone (B1) changes nothing at 10:40 and moves 115 plays; I do not ask for it. The second
is in `split_plays`, **Fable Analysis 33's ground**, and it cannot be measured as it stands: `blocks` reads
"the rest of his team" as whoever the record never lists, Men's Ranger is listed on that record (9:26 to 9:54),
so `blocks` cannot see him at the front door at all. That is item 2 of Step 6's first list (the rest of his
team by the second), measured at 275 plays and withdrawn. **What Step 7 needs from Step 6, if 10:40 is to
read three: that item, in some form.** I say so and do not build across the line.

## (e) For the co-ordinator

- **Step 7a (section b) is ready for a builder once builder 3 has committed Step 6.** It is independent of
  Step 6's remaining parts in what it changes (`_numbers` only), but it is measured on 6a's plays.
- **The name on one or two players** (2,788 s; eleven of the sixteen new situations) belongs with the one
  measured step on the name that waits on his answer. I would add these eleven to that step's named moments.
- **Nothing for Denning.** Kept for the round's marking: the 16 new numbers situations; hold's Mesmer at Men v
  hold 10:40; Team's Hammer and 7 Monk at 옷옷옷옷 v Team 17:36.
- Not done by me, owed: the moved plays of A2 read against the replay; Men v hold 13:52 to 14:52
  (`t_mvh1352.txt`: Men's three against hold's four at the back door for a minute beside a five on four, the
  names of both main teams changing every few readings with the hold on), which 7a does not tell and I did not
  trace why; the 148 side fights with no main team and no told split.

## Decided by Claude (his to overrule)

- Step 7a is the second main-team fight read by the same reading, R-519 asked of it, and left to the split
  where half or more of its players are the split's. No size limit is put on a fight to hide the small ones.
- No mend of R-519's reading is specified for Men v hold 10:40; the check for three stays open.
- A defender who trades with nobody and stands nearer another door is put to Denning as moments before any
  test is written.
- The lone-enemy clause in `blocks` is Step 6's to measure; I name the dependency and stop there.
- The sixteen new situations are not ready (R-496) until he marks them.

**For WRONG-TURNS, one line (the project's, found by this read):** "9 Dec 2026. On 7 December the check for
'5 players defending' at Men v hold 10:40 was retired in the key on his answer of three; the two clauses
written for the five (`blocks` in `split_plays`, the defender's trades in R-519's reading), each citing that
mark in its comment, stayed in the engine, and both stand in the way of his three. The rule: when a mark is
retired or replaced in the key, the engine is searched for the comments that cite it, and each clause built on
it is listed for a measured decision in the same session."
