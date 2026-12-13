# Fable Analysis 30, read 1: Step 4's second stop, traced, and the next step (9 December 2026)

**In short.** I traced the first failing row of four games myself before writing anything. Both builds fail for
one reason, and it is not the builder's: **the design's own first two steps go against his rows.** (1) "Players
of a team in the same fight are one part" makes a split and its team one part whenever one told fight holds
both, which it does at 2,000 to 3,000 apart. (2) "Errands come out first" takes out, or gives away, the three of
Men who walk from the base res at Men v hold 10:00, and those three are his main team. The builder's question 1
(monks joining across) is not the cause at Men v hold. **Next step: no third build of the parts.** One
measurement, uncommitted: today's `main_team` and its chain untouched, with only the twelve-second hold of the
name and the stored line (4c) laid on it. Floor 322 and 0. **For Denning: nothing.**

Read whole: `fa29-handover.md`; `rebuild-step4b.md`, `rebuild-step4.md`, `rebuild-handover.md`; Fable Analysis
29's read 13 and sections (c) of reads 10, 11 and 12; the main-team design, sections 2, 3 and 5 word by word;
R-560, R-561, R-506, R-579, R-1093, R-1094, R-1108, R-1110, R-1111 in the register; `_parts` and `main_team` on
`r6-rebuild` 9d18a73b line by line; WRONG-TURNS 44 to 54. **Traced by me** (scripts in `fa30-read-1/`, run on a
copy of 9d18a73b outside the repository): Men v hold 9:10 to 11:08; hold v RACK 0:30 to 2:46; HC v cope 1:16 to
2:04; Dz v Team 6:20 to 7:20. **Not read:** the other 25 failing rows; any pile; reads 1 to 9 except where named.

## (a) What the hand-in shows, and what the traces add

The hand-in is exact about the scores (293 and 29; 17 rows fail in both builds; 4c works). Its one explanation
marked "not traced" is wrong, and the trace matters more than the score.

**Men v hold 10:00 to 11:08** (https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map, from 10:00).
Men's Prot, Ranger and Ritualist 2 are dead at 9:56 and stand in Men's base at 10:00: the base res. They walk out
by the front, strung out. From 10:20 to 10:52 the Prot is 1,740 to 7,200 from the Ranger and Ritualist 2 is 1,900 to
6,500 from both; none of them is within 2,300 of the five's 7 Monk until 11:04. No monk of either group is in
casting range of the other until then, so R-1094 joins nothing here, and the direct test's 11:07 stands.
- Build 2 reads each of the three as "alone and in no fight", and its lone-runner rule gives each to the part he
  stands in within the minute, which is the five's. So the team reads as together from 10:20: seven as one part.
- Build 1 read the same three as errands ("on his way"), took them out, and the five were all that was left.
- Today's reading puts the name on the three at 10:00 by the front-lane line and then follows its players (the
  Ranger, at times with Ritualist 2). Ragged, and right about who is the split.

Both builds did what the design's step 2 says: "A runner, a player walking back from the base res and a dead
player are not parts to be judged." **Here the players walking back from the base res are the main team**, in
his own words on this game (R-560: "the other three join in a 'pincer' movement through the frontdoor"). The
design lists this game as a test and its step 2 fails it in words, before any code.

**hold v RACK 2:16** (https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map, from 2:00; row
f1-d492-5, his: hold's split of three by the back door, correct). From 2:00 to 2:30 hold's three (8 Monk, Fire
Ele, Air Ele) and hold's five are **in one told fight**, 1,700 to 2,800 apart. They are two parts only because
they were apart before. The 8 Monk dies at 2:06 and is resed at 2:14; the build puts a newcomer in the part of
"those he stands with", which inside a told fight is the whole fight, so he goes to the five's part at 1,640 from
them. Then he is a monk of the five's part in casting range of the two Eles for twelve seconds, and they are
joined. One part until 2:44; the split row is gone. Today's chain keeps them two groups but for a few seconds.

**Dz v Team 6:44** (https://gvg.report/report/15a20f7a-0112-519a-a5f9-797a6822bf1b#map, from 6:40; row
f1-15a2-17, his: Team's split of Hammer and Ritualist by the back door, correct). Team's Ritualist is 2,000 to
2,200 from his nearest team mate and in the same told fight as the stand group, so he is in their part.

**HC v cope 1:48 to 2:04** (https://gvg.report/report/3d0f3fc5-d078-50f8-adfa-ba7becc95a8a#map, from 1:44; rows
f1-3d0f-11, 13). cope's Ranger is 3,200 to 3,800 from his monks from 1:48; Hammer B and the Prot go with him.
The told fights shuffle between two fights with players crossing, so no group is apart "at every reading for
twelve seconds", and all eight of each team stay one part until 2:04. Today's chain divides both teams at 1:48.

**What the four say together.** The design's step 1 is: "Players of a team in the same fight are one part,
however far the front line is from the monks." It was written to stop a team in an ordinary eight against eight
reading as several groups. But a told fight by his rule links player to player through the enemy too, and it
holds a split and the team it left while they are 2,000 to 3,000 apart (three of four traces). His rows tell a
split there. R-1093 is about a team's own groups and its own monks' reach ("before the team's monks can get in
range"); who shares a fight through the enemy does not enter it. Fable Analysis 29 saw this for coming together
(read 10: "sharing a fight through the enemy does not make two parts one"). It is just as true for staying
together, and the design has it the other way.

So the two builds did not flip between two faults of the builder's. Build 1 showed the casting-range fault and
the errands fault; build 2 cured the first and showed the told-fight fault more. **The answer to "which reach
outside a fight" was never going to pass, because the fault is inside the fight.** Today's chain, a team's own
players at the old reach, is what reads these rows right.

**The builder's three questions.**
1. *Is a monk's reach meant between any two parts?* For this step it falls away: nothing is joined by a monk's
   reach in the next step. R-1094 stays where he ruled it, a split and the team it left, which is Step 5's
   (`_over`). hold v RACK 2:14 shows what "any two parts" does when a resed monk is filed with the wrong part.
2. *Is the lone-runner test at every reading the errand meant?* It was a fair reading of read 13, and it is what
   turned Men v hold. R-1108's "the runner counted with the part he returns to" is how sizes are counted when a
   divide is judged, which today's judgement already does at the divide. It was never a rule of who is in a part.
3. *The piles recounted with "after a wipe" as a side up:* after the measurement below. It gates nothing.

**Kept:** 4c. And 옷옷옷옷 v RACK 9:52 (R-506) reading right on build 1 is a thing to look for again below.

## (b) The next step

**No third build of the parts.** Build 2 stays on the branch behind its switch, off, as history. The three named
tests not read on it (옷옷옷옷 v RACK 9:52, HC v Team, HC v cope 1:17) need not be: it is not going forward.

**1. One check owed, first (minutes):** the branch at 9d18a73b run with `GVG_MAIN_BUILD` off, `md5sum` against
`s9/default.json`. It should be byte for byte. If it is not, stop and say so before anything else.

**2. One measurement, read only, uncommitted, in a scratch worktree: 4c alone.**

The design's sentence (step 4): "The name moves from one part to another only when the lines have given the
other part for 12 s, dated from when that began (R-579). Every change is stored with the ruling that made it."

As laid on today's reading. Every word below that the design does not have is marked *added*:
- `main_team`'s chain, its lines, their order and everything they remember from reading to reading are today's,
  untouched. `_parts` is not read. *(Added: "part" here is today's chain group.)*
- At each reading the judgement gives its answer as today. *(Added, from the builder's own count 0d:)* the answer
  is **a move** when it shares fewer than half its players with the name as told at the reading before. An
  answer that is not a move is told as it is (players in and out of the same group, a death, a res).
- When the answer is a move: if the answers stay a move from the told name at every reading for `JOIN_S`, the
  name moves **at the first of those readings**, to the answer. Nothing that lasts is told later than today.
  Otherwise the told name stays: *(added)* the living players of the name as last told.
- *(Added:)* an answer of nobody (R-392, a dead main team) is told as it is and is never held or dropped.
- Each move stores the line that made it (`_mt_why` is already there).
This is the built 4c with the part's number replaced by the players. A name that goes and comes back inside
twelve seconds is steadied; A to B to C, each a move from the last, is not, as in the build.

Checked in words against the rulings it could touch: R-561 (Men v hold 19:38, the name changes hands inside a
divided stretch): the change lasts, so it is told at its own second. R-506 ("a split from the second they
leave"): the same. R-560 (HC v Team 13:22, Men v hold 11:08): the same. R-392: passed through. R-1111 ("12s is
way too little to do anything"): a name that lasts under twelve seconds and goes back is what it drops.

What it is for, in the report: every split, numbers and held-in-base row is read through the name. A name that
jumps for a few seconds starts and ends split rows that are not plays. It is aimed at the design's faults 1 (the
flicker) and 3 (no line stored). It does not touch fault 2 (who has parted is judged 30 and 60 s on); that
judgement passes his rows and stays.

**Report:** the score at the switch; every failing row with link and time; `compare.py` against `default.json`
by kind of play; `jobs.selfcheck`; the name's moves and its stretches under twelve seconds against 972 and 279;
and how these read: 옷옷옷옷 v RACK 9:52; Men v hold 10:00 to 11:08 and 19:38; HC v Team 12:32 to 13:22; hold v
Men 4:52; Men v HC 7:14 to 7:34; NwAy v hook 0:04; situation 6 (run alone). The test at Men v hold is restated
from the trace: **the five are the split until 11:08 and the name is on players of the three**; the three do
not stand together before 11:00, so "the three" as one group is not the test.

**Stop** on any passing row failing: hand in the rows, tune nothing. I make no forecast of the score. If it is
322 and 0, it is not built until I have read `compare.py`'s gone and new plays, ten of each against the replay.

**3. One count, read only, beside it** (it sizes the design's fault and is wanted for Steps 6 and 7 whatever
happens here): on the development set with the default switch, for his marked split rows, in how many are the
split's players and their main team's players in the same told fight for half the row or more; and over all
readings, how often one told fight holds two of today's chain groups of one team, each of two or more players,
for twelve seconds or more. With the ten longest, links and times.

**What I owe after it:** the design's section 3 replaced in place (steps 1 and 2 withdrawn as written, with
these four traces as the reason; steps 3, 4 and 5 kept), and Step 4's place in the round said again: whether the
main team needs new parts at all, or only a steady name on the reading that already passes.

## (c) For Denning

**Nothing.**

## Decided by Claude (his to overrule)

- No third build of a team's parts. Build 2 stays behind its switch, off, and is not checked further.
- A team's parts are not read from the told fights: a told fight holds a split and its team together through
  the enemy. The design's steps 1 and 2 are withdrawn as written.
- The lone-runner test at every reading is not the errand; R-1108's runner is counted at the divide only, as
  today.
- The next step is a measurement of 4c alone on today's reading, with "a move" as the builder's count 0d has it.
- R-1094 is not used inside the main team's reading; it is the merge of a split and its team (Step 5).
- The piles are recounted after this measurement.

**For WRONG-TURNS, one line (Fable Analysis 28's design, found by Fable Analysis 30):** "9 Dec 2026. The
main-team design's steps 1 and 2 (same fight, one part; errands out first) were never run in words against its
own named tests. Built twice: 27 and 29 passing rows failed. At Men v hold 10:00 the players walking from the
base res are his main team; at hold v RACK 2:16 a split and its team share one told fight 2,000 apart. The rule
is 50's again, and one more: when a build stops, the first failing row of each game is traced before the next
specification is written, not after."
