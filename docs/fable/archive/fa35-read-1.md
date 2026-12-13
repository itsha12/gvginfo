# Fable Analysis 35, read 1: the cuts of Step 6b (9 December 2026)

**In short.**
1. **The cuts are sound almost everywhere.** Of the 453 changed split plays, 290 differ only in the record's
   own keys (which record a play belongs to, when that record was told); 21 attacker plays differ in size,
   defenders, answer, job or players, and 12 of those are the went-home clause already read. Counted by the
   second over all 82 games: on the 53,898 seconds both readings tell, the players counted on a split or on
   its defence differ in 296 seconds. 284 of 289 join and leave lines are the same.
2. **One game is told wrongly by 6b where the hold told it rightly: 옷옷옷옷 v Team 16:52 to 17:12 and 18:14
   to 18:58.** A false "three against 6 defending; Prot, Mesmer collapse", and a full collapse stretched by
   22 seconds over "5 players" where 옷옷옷옷's Air Ele stands alone in Team's pit against Team's 8 Monk. Root
   traced (section b). **I do not accept the cuts until this is settled, and I specify no mend:** the two
   mends I measured move 634 and 226 lines.
3. **The door a play is named by goes stale in a long record.** Three stretches (524 s) name another door
   than the hold; in two of them (430 s) positions say the hold was right (section c).
4. **Two small losses, listed and left:** one collapse no longer told (xxx v ohno 24:28), one new short play
   (옷옷옷옷 v Team 10:44).
5. **What I ask:** one measurement from builder 5 (section e). Nothing for Denning.

**Read whole:** `fa33-handover.md`, `fa32-handover.md`, `fa30-handover.md` (limits), Fable Analysis 33's three
reads, `rebuild-step6d.md`, `docs/HANDOFF.md`, WRONG-TURNS 32 to 63, his words of 4, 7 and 8 December;
`split_plays` at 078ea4fd from its head to the wording of a play.
**Measured by me** (`fa35-read-1/`; copies of c77c8935 and 078ea4fd outside the repository, the switch on):
the builder's two plays files (`on.json` the hold with 6a, `h_on.json` 6b) play against play; for all 82
games under both builds, every told reading of every split record, turn stretches included, with who is
counted and where each stands (`all2.py`, `cmp2_out.txt`); traces of OG v cope, xxx v ohno, 옷옷옷옷 v Team,
meow v One, NwAy v Men 862d6629, Team v BcS, ohno v Fun (`out_*.txt`); the turn and the members at 옷옷옷옷 v
Team 18:00 (`turn_team_*.txt`, `mem_team_*.txt`); two candidate mends on all 82 games (`editg.py`,
`moved_g1.txt`, `moved_g2.txt`).
**Not read or run:** the replay itself (positions and records only); any score, self-check or `compare.py`
of the candidates; the 55 numbers plays, 9 flag plays and the other kinds that changed; the stored facts;
Step 7a and 7b (r6-rebuild is now 0dbe2a5e; everything here is 078ea4fd against c77c8935); handover items
3 and 5 (the four stretches not called, BcS v hook 6:34). ENGINE_NOTES 13 I read through the hand-in only.

## (a) What changed, counted

| Of the 453 changed split plays (all sides) | |
|---|---|
| Same words, same end, same answer; only the record's keys or the figures beside differ | 290 |
| Belong to another record than under the hold | 203 |
| End at another second | 73 |
| Numbers along the way differ | 28 (14 situations, each told on two or three sides) |
| Attacker plays whose size, defenders, answer, job or players differ | 21: 12 the went-home clause, 9 others |

| All 82 games | The hold with 6a | 6b |
|---|---|---|
| Attacker split plays, joins and leaves apart | 1,031 over 59,437 s | 1,023 over 59,671 s |
| Longer than 3 min, 5 min, 10 min | 57, 20, 0 | 57, 21, 1 |
| Of 24 s or less | 339 | 350 |
| Split records told | 442 | 418 |
| "Collapsed on" | 141 | 143 (one lost, one new) |
| "Met by a full collapse" | 111 | 94 |

The one play over ten minutes is OG v cope 0:32 to 22:56 (section d).

**By the second.** Every told reading, turn stretches included: seconds told by both 53,898; the counted
split players differ in 152 s, the counted defenders in 204 s, either in 296 s. Nine runs of 12 s or longer,
170 s in all. A counted split player standing among three or more of his own team who are not counted: 328 s
under the hold, 366 s under 6b. So where the two builds tell the same seconds they count the same players,
and the hold was no better at seeing a split player back with his team.

**The ten with the most changes to their numbers, each beside the hold's plays and against positions:**

| Play | What changed | Against positions |
|---|---|---|
| OG v cope 0:32 (to 22:56, was 7:16) | the hold's four plays are one; its numbers are theirs end to end, but 2:02 to 2:22 reads 3 v 3 (hold: 3 v 2) | the hold is right there: cope's Hammer and Ritualist stand at cope's front door, 5,900 to 7,200 from the split. 20 s. Otherwise the same |
| xxx v ohno 18:08 (to 24:30, was 18:22) | three plays are one; "the whole team turns on it" at 18:08 gone with the clause | numbers the same second for second |
| xxx v ohno 24:42 (to 26:18, was 24:56) | "4 v 1, then 2 v 1 from 25:08" and a leave line, where the hold cut to two players at 24:54 | 6b nearer: xxx's Prot and 8 Monk are still within 720 of the two Eles until 25:00. The leave is told 8 s late |
| xxx v ohno 24:28 | "Prot collapse from the main fight" lost; reads "a player or more down", 4 v 5 | a loss, section d |
| meow v One 7:12 (to 11:42, was 10:20) | two plays are one, a new leave line for One's Prot at 10:26 | right; the Prot is 3,200 away by 10:14, so 12 s late |
| NwAy v Men 862d6629 5:28 (to 8:38, was 6:12) | joined with the play the went-home clause had cut off | numbers the same |
| 옷옷옷옷 v Team 6:14, 10:58 | joined; 10:44 to 11:00 now its own 16 s play | section d |
| 옷옷옷옷 v Team 15:48 | a join told at 16:04, was 16:08 | nothing in it |
| 옷옷옷옷 v Team 20:04 (to 22:24, was 20:36) | joined; **named "by the front door"** | the Air Ele is at Team's back door and pit throughout: section c |
| **옷옷옷옷 v Team 18:04** | "one player (Air Ele)" becomes "5 players"; ends 18:58, was 18:36 | **wrong: section b** |

Dz v Crew 10:32, xxx v ohno 13:18, Team v hook 12:22 (one number added each as a play runs on) and BcS v
hook 11:40 (Fable Analysis 33's) I did not set against positions.

## (b) 옷옷옷옷 v Team 16:52 and 18:14: the false plays

https://gvg.report/report/c8e26dc9-8cfb-5a36-aa1a-38f8c416753d#map, 16:40 to 17:15 and 17:50 to 19:00.

**What the positions show.** From 17:50 four of 옷옷옷옷 are at Team's front door and its Air Ele is alone at
Team's back door, 7,000 away. Team's eight turn on the four at 18:00. By 18:20 the four are back with their
main team in front of Team's door; from 18:22 to 18:54 the Air Ele is alone in Team's pit with Team's 8 Monk
on him (74 to 1,245 apart), nobody else within 5,600 of him.

| | The hold | 6b |
|---|---|---|
| 16:52 to 17:12 | "two players (Air Ele, Fire Ele) against 2 defending (Ranger, 8 Monk)" from 17:00 | "three players (Air Ele, Fire Ele, Dervish) against 6 defending (...); Prot, Mesmer collapse from the main fight" |
| 18:04 on | "one player (Air Ele); Team turns on it from 18:00 with 8", to 18:36 | "5 players (Air Ele, Prot, Dervish, Mesmer, Fire Ele); Team turns on it from 18:00 with 8", to 18:58 |
| 18:14 to 19:18 | "one player (Air Ele) against 1 defending (8 Monk); 1 v 1 from 18:14, 2 v 2 from 18:54" | not told until 18:56 |

Neither names the turn well (it was on the four at the front door), but the hold has the 1 v 1 in the pit and
6b loses it under a collapse of eight on "2 v 8".

**Why** (`mem_team_b6.txt`, `turn_team_b6.txt`). Under 5a' this is one record from 15:48 to 25:40 with six of
옷옷옷옷's eight as members, most of them in two spells.
- 6a counts a member "inside one of his own spells, widened by 20 s". The Dervish's spells are 16:08 to 16:48
  and 18:54 to 19:48. So he is counted to 17:08 and again from 18:34, standing with his main team at Team's
  front door. Under the hold these were two records, and he was not listed on the second until 18:54.
- "Not while he stands with three of the rest of his team" cannot hold: the rest of his team is read as
  those the record never lists, and here that is two players.
- Team's main team, facing 옷옷옷옷's at the front door, is then within reach of "a split player" and is
  counted as defending: 2 v 6, 2 v 8, "the whole team", and the turn takes those phases and runs on.
- 옷옷옷옷's Prot from 18:14 to 18:32 is a third cause: R-519's reading gives him to the main fight under the
  hold and not under 6b. That is Step 7's ground; I name it and stop.

This is the fault Fable Analysis 32 found at OG v cope 2:58 (its item 2, "the rest of his team by the
second"), withdrawn then because as built it broke a row. It is rare (the 9 runs above) and it made a false
play.

**The two mends I measured, and why neither is specified.** Both read "the rest of his team" at a second as
whoever is not on the record at that second by 6a's own helper (so a member 20 s from his next spell is
still "coming with it", the clause the code's comment states).

| Candidate (`editg.py`) | Lines gone, new | Games | 옷옷옷옷 v Team |
|---|---|---|---|
| `g1`: everywhere the rest is asked (who is on it, who is followed, an enemy at the main fight, `blocks`) | 324, 310 | 39 | not read |
| `g2`: only for who is on the split (who is followed past his spell, and "stands with the rest") | 112, 114 | 23 | the hold's four lines come back, word for word but one join at 18:48 for 18:54 |

My count compares a play's words, so a play whose players are listed in another order counts as gone and
new; the true movement is smaller and I did not read it. 226 lines for a minute of one game is not a mend I
put my name to from a trace (WRONG-TURNS 60, 63).

## (c) The door goes stale

A play keeps the door its record came in by unless all its players start it out in the field (the comment
above the door in `split_plays`; his mark, Men v hold 10:40, "a split through the backdoor not front"). Under
the hold a new record read its door afresh. Under 5a' one record runs on.

| Stretch | The hold | 6b | Where the split stands |
|---|---|---|---|
| 옷옷옷옷 v Team 20:38 to 25:48 | back door | front door | Team's back door and pit: the hold right |
| Team v BcS 6:42 to 9:16 (https://gvg.report/report/2c764dac-d2cb-50e3-a072-6b5b3bb9b633#map) | back door | front door | BcS's back door, then base and pit: the hold right. The record began with Team's Hammer at the front door at 4:42 |
| ohno v Fun 11:10 to 12:04 | front door | back door | not called |

524 seconds of 56,992. In 옷옷옷옷 v Team the hold was already wrong from 18:14 to 20:34 (front door, the Air
Ele at the back): the fault is older than 6b, and 6b makes it last longer. No mend specified; two named
tests for whoever takes it: Team v BcS 6:38 and 옷옷옷옷 v Team 20:34 read "back door".

## (d) Small things, listed and left

- **xxx v ohno 24:28 to 24:44** (https://gvg.report/report/29aad8d4-e585-5b0a-af7d-93527a333d2b#map, from
  24:20): ohno's Prot left the defence at 22:24, stood with his main team, and comes back for 12 s as the
  fifth defender on four. The hold told "Prot collapse from the main fight" (R-429). 6b does not, because
  "who came" is read against the defenders of the stretch before, which now runs from 18:08 and lists him.
  One play in 82 games; hold v BcS 14:12 gains a collapse the same way.
- **옷옷옷옷 v Team 10:44 to 11:00**: a 16 s play, "two players against 3 defending". Same counts by the
  second as the hold; a short outnumbering is cut as its own play except at a record's start, and this is no
  longer a record's start. The design doing what it says.
- **OG v cope 0:32 to 22:56 is one play of 22 minutes**, "three players against 3 defending" with 26 numbers
  along the way, one answer and one job. By R-365 (a split fight is told once, cut only where the kind of
  answer changes) that is right, and the hold's cuts at 7:16, 9:42 and 13:42 were the record ending early.
  I flag it because a job judged over 22 minutes says little. It is the figures' ground (Step 8), not a cut
  to change here.
- **24 fewer split records** means 24 fewer cases with their own told second for the split family. Intended
  by 5a'.
- A third of all split plays are 24 s or shorter under both builds (339 and 350). Not 6b's doing; noted
  against his words of 8 December ("12s is way too little to do anything").

## (e) What I ask of builder 5

One measurement on r6-rebuild as it stands, behind `GVG_MAIN_BUILD`, nothing committed:
1. Lay in the `g2` blocks of `fa35-read-1/editg.py` (three edits in `split_plays`: `rest` in the following
   loop, `mates_at`, and `raw`'s "stands with the rest"; the `g1` edits to `at_main` and `blocks` are not
   wanted). Report as before: the score at the switch with every failing row; self-check; `compare.py`
   against the tip with every gone, new and changed play, **counted without regard to the order players are
   listed in**; the switch off byte for byte; `beside.py`.
2. Named tests: 옷옷옷옷 v Team reads "two players against 2 defending" from about 17:00, no "against 6
   defending" at 16:52, the turn at 18:04 ends by 18:36, and "one player (Air Ele) against 1 defending (8
   Monk)" from 18:14; HC v cope f1-3d0f-15 holds (the row Fable Analysis 32's item 2 broke); Men v hold
   10:40 and OG v cope 2:58 as they read now.
3. **Stop** on any passing row failing; tune nothing. If it holds, I read its moved plays before anything
   is built.

If the co-ordinator would rather not spend a builder on it, the other course is to leave 6b as it is and
carry 옷옷옷옷 v Team 18:14 as a known false play into the round's marking. I recommend the measurement: it
is the same root that has now made a false play twice.

## (f) For Denning

**Nothing new.** His three questions stand; nothing here turns on them. Kept for the round's marking, added
to Fable Analysis 33's list: 옷옷옷옷 v Team 17:50 to 19:00 (link in b): four at Team's front door and one at
its back door told as one split of five, Team's turn on the four, then the Air Ele alone in the pit.

## Decided by Claude (his to overrule)

- The cuts of Step 6b are not accepted yet, on one game; everything else in them is accepted as read here.
- No mend is specified from the trace; `g1` is dropped on its measure, `g2` goes to a builder to be scored.
- The stale door, the lost collapse at xxx v ohno 24:28 and the 16 s play at 옷옷옷옷 v Team 10:44 are left
  as they are, the door with two named tests.
- OG v cope's 22-minute play is left to Step 8.

## Owed by me, not done

Handover items 3 (the four stretches not called, hold v BcS 13:26 first) and 5 (BcS v hook 6:34's turn); the
two collapse lines and hold v Dz 15:22 of `fa33-handover.md` section 4; the numbers and flag plays that
changed; ohno v Fun 11:10's door.

**For WRONG-TURNS, one line (mine, caught before it went out):** "9 Dec 2026. The by-the-second count of
Step 6b's cuts first read from `M._split_at`, which leaves out every stretch told by a turn (Fable Analysis
35, read 1). It showed two runs of 12 s; the one false play in the cuts sat inside a turn and was found only
by tracing a changed play. Counted again with turn stretches in: nine runs. The rule: before a count of what
a reading tells is trusted, say what the counted record leaves out, and trace the largest changed plays
beside it."

## Added at the co-ordinator's asking: known truth T3 with the switch on (builder 5's `rebuild-step7c.md`)

T3 is "a main team pushing a flagger stops the flag more often than one player does". The truths tool reads
it HOLDS with the switch off (main team 30% of 33, one player 14% of 90, difference +16%, range 1% to 32%)
and NOT CLEAR with it on (29% of 34, 15% of 96, +15%, range -0% to 31%).

**What moved it, counted by me** (`fa35-read-1/t3.py`, `t3_out.txt`; the builder's switch-off file, the hold
with 6a and 6b, T3's own test of a push laid on each):
- **Step 6b adds five one-player pushes and takes none away**: HC v cope 1:04, NwAy v hook 0:32, hdm v HC
  4:56 and 7:38 (none stops the flag) and push v True 16:40 (stops it). All five are among the ten Fable
  Analysis 33 traced in its read 1, section (d): each a lone player at the flag stand, 1,700 to 9,400 from
  the split he was listed on, hidden before as "a split with a part-run". The other five of the ten are not
  pushes of one player or of a main team, so T3 does not count them.
- The hold alone (before 6b) moves four more: one main-team push gone (Men v NwAy 7:28), one new (ohno v
  Book 16:02), one moved by two seconds (RACK v chic 13:06), one new one-player push (Team v BcS 1:28). None
  stops the flag. I did not trace these four.
- My totals are 35 main-team pushes and 90 one-player pushes with the switch off, where the tool has 33 and
  90: it leaves out games mine does not. The entering pushes are the same kind either way.

**Reading.** The truth did not turn. The gap is +15% where it was +16%, and the range's lower end moved from
1% to just under nothing, on about 130 pushes. It was at the edge before; five more lone pushes, one of
which worked, put it over. The five are right as pushes by position. This is a truth too thin to bear its
own weight, not a fault in Step 6b.

**What it needs before the switch goes on:**
1. Builder 5 prints T3's own rows from both plays files with the truths tool's own filter (which pushes
   enter and leave, each with its match, second, size and whether the flag stopped), so that the list above
   is confirmed on the tool's counted games and not only on mine. Ten minutes; no engine file.
2. The four pushes the hold moves are set against positions (mine, next read), since nobody has.
3. ENGINE_NOTES 21 says under T3: NOT CLEAR with the switch on, by five lone pushes at the stand that the
   old reading hid inside a split; the gap unchanged in size.
4. It is shown as it is at the round's checkpoint. **It does not hold the switch**, and it is not a question
   for Denning: nothing asks him to rule, and the statement he approved still points the same way.

One thing I will not do is look for a reading of "a main team push" that brings the line back to HOLDS: that
would be fitting a reading to a check (R-465).
