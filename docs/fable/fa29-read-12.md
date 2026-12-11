# Fable Analysis 29, read 12: mends C and D, the switch, and Step 4 (9 December 2026)

Read whole: `rebuild-mends-cd.md`. Read against the replay myself, on the engine of `r6-rebuild` 99b8f690 outside
the repository (the told fights beside the fights of the second, every two to four seconds round each row's
start): five of the six rows mend C fails (f1-b870-14, f1-572c-44, f1-d492-38, f1-b870-19, f1-c19f-11). Not read:
the three lists of losses by overlap, the patches, the code, mend C's own reading of those rows (I do not have that
engine; I read 99b8f690 and the bare second).

## (a) The builder's three questions

### 1. Mend C: closed in this form. No narrower form is specified

Mend D worked first time because it was the rule's own words. Mend C was a new test of mine laid into rule 3, and
it is the third such (after the five principles of read 6 and mend B) that the measurement has stopped. I am not
writing a fourth.

What I saw in the five rows explains why it cannot simply be narrowed. Where two teams stand at about casting range
and poke at each other, the fights of the second flicker hard: at hold v Men 4:40 to 4:50 the second reads 5 v 5,
5 v 1, 5 v 6, 5 v 2, 5 v 2, 5 v 3 in ten seconds, with four or five of Men a few hundred from each other and just
outside 1,250 of anyone of hold. A leaving rule driven by the bare second moves starts by six to eight seconds
there, which is all that three of the six rows fail on. The hold of rule 3 is what steadies those seconds. And on
two of the rows his own number is the second's and not what is told today (hold v RACK 13:52: his row says 4 v 7,
the second reads 5 v 7 then 4 v 7, the engine tells 6 v 7 with hold's Air Ele counted from 1,300 to 2,300 away).
So the six rows are not evidence that he counts far players, and they are not evidence that mend C is right
either. They cannot be settled from the score.

**What is kept, for "What waits" in DIRECTION, not lost:** the fault is real and has one clean shape. A single
player stands beyond casting range of everybody in his fight for thirty seconds or more while the fight goes on,
and is still counted (hdm v One 11:02, One's Monk 4, forty seconds; Men v Crew 22:34, Men's AoB Derv, thirty; hold
v RACK 13:52, hold's Air Ele). The measured patch, its six rows and what it gains (fights over 4,000 across down
from 11,426 seconds to 6,810) stay in the notes folder. It comes back as a set of such moments for Denning to call,
when the main team is done, and is rebuilt from his calls.

### 2. cope v hold 8:44: yes, trace `_numbers` there

With the fight read 5 v 6 the play is still not told. That is outside the following and inside what a report
tells, so it is inside the line. One trace, read only: cope v hold 8:40 to 9:10 on 3ab681cc, why no numbers play
is told for cope while the told fight holds a difference for twelve seconds or more.

### 3. The 152 losses by overlap: sort them into two piles before anyone reads them

For each of the 89 situations under mend D: does the **told** main fight hold that difference for twelve seconds
or more running inside the play's span?
- **Yes:** the fight is right and `_numbers` does not tell it. That is cope v hold's fault; the trace in 2 should
  explain most of these at once.
- **No:** the count itself differs (the following holds or drops a player). These are mend C's ground.
The two counts, each list with links, the plays of 24 seconds or more first. I read ten of each against the replay.
The same sort for the plays told only with the switch on, so that gains and losses are counted the same way.

## (b) The switch: yes, it goes on now

On `r6-rebuild` 3ab681cc, scored on main's key at e16f64e7 or later. **If it reads 322 pass, 0 fail, self-check 0,
and switch off still gives main's plays byte for byte, the fights switch goes on as the default.** Every one of
his rows passes, his three calls of a second are met by `fights_now`, and what is left (mend C's shape, the
losses) is listed and does not gate it. If it does not read 322 and 0, the rows come to me first.

At the switch, in the same commit: the key's `live_at` checks made live and its `retires_at` checks retired, on
main, by the co-ordinator's builder; ENGINE_NOTES 12 brought up to date (his rule for the second; mend A; mend D;
what was measured and not built: Step 1, the five principles, mends B and C, each in a line with its score).

**What is left before round 7's trial, in order:**
1. Step 4, the main team (below).
2. Step 5: `_over` does not take a split's players into a push before the direct merge (R-1094).
3. Step 6: the answer to a split by R-1093. First test: Men v hold 10:40, three defending. Before it, the 34 marked
   rows where the answer differs, read by me.
4. Step 7: numbers read in every fight a main team stands in, with R-519 asked of every fight; self-check 0.
5. The `_numbers` trace and the two piles of (a.3), and whatever mend the trace calls for.
6. Step 8: the figures made again on the new fights. The kill table both ways (the told fights, and `fights_now`
   with stand-off seconds out); its rows renamed for what they are (a side's position, any numbers) and the true
   mirror rows put first; the flag facts; the space of a split, with its merge by the direct test.
7. The documents: DIRECTION's head (my draft, with R-1105 to R-1111 and the chain line amended); the coverage
   grid's rows for the fights of the second and the told fights; `knowledge/model.md` and the readability test.
Then one trial, and his marking of what moved.

## (c) Step 4, the main team: the specification

For the Fable builder, after the switch. Design: `docs/fable/round6-main-team-design.md`, section 3, with the
points of read 10 and read 11. Evidence already in: Step 0's count 0d (the name moves 972 times, 279 stretches
under twelve seconds, 327 moves one player crossing the nearness chain, 105 the front-lane line turning over with
no chain changed); Step 3b's count of returns.

**Built behind its own switch, `GVG_MAIN_BUILD`, off.** Off, the plays are those of the fights switch alone. This
is a rebuild of a reading that 87 split rows, 49 numbers rows and 38 pinned rows pass through; it is compared row
by row before it becomes the default.

**4a. The parts of a team, at each reading.**
- Errands come out first, from the state the engine already reads each second: dead; running a flag; walking back
  from the base res; on their way to a fight (R-488, R-1105).
- Of the rest: players in the same told fight are one part. Players in no told fight are a part with the team
  mates they stand with, linked through their own players at casting range.
- Coming apart: a part divides when its players have been in different told fights, or some in a fight and others
  standing apart from it, for twelve seconds, dated from the parting (R-579).
- Coming together: two parts are one again only by R-1094, measured directly: a monk of either within casting
  range of one player of the other, held twelve seconds. Sharing a told fight through the enemy does not join them
  (situation 6, 6:48 to 7:10). A team that has stayed in one told fight is one part, whatever its own chain.
- `main_team`'s own chain of nearness goes.

**4b. The name.** His rulings, asked of those parts, in a fixed order: a held base (R-506); a dead main team
(R-392); the rest joining a split, or the larger part forming elsewhere (R-560, R-561); an uneven divide, by size,
the runner counted with the part he returns to (R-421, R-487, R-513, R-1108); an even divide, the flag side (R-335,
R-355), or a push team and a defence team (R-487); his guide of the base last. The tests inside each line are
`main_team`'s as they stand. No distance or count in them is changed.

**4c. A change holds twelve seconds and says why.** The name moves to another part only when the lines have given
that part for twelve seconds, dated from when that began. Every change stores the line that made it.

**4d. A split travelling apart** stays one split by the split record, with the number of parts it travels in
stored beside it.

**Tests, each with its seconds:** situation 6 whole (Crew's four the split from 4:40, the front group the main
team to 7:10; hook's main team one part from 5:00 to 5:28); Men v hold 10:30 to 11:08 (Men's main team the three
who come by the front, never the five) and 19:38 (R-561); HC v Team 12:32 to 13:22 (R-560); 옷옷옷옷 v RACK 9:52
(R-506); hold v Men 4:52; Men v HC 7:14 to 7:34 (the two who chased HC's 8 Monk are not Men's main team); NwAy v
hook 0:04; Crew v hook 07b6b99a 0:15; HC v cope 1:17 to 1:36 (HC one part throughout as told).

**Report:** the Classic score with both switches on, and every row that differs, with link and time, to me;
`compare.py` against the fights switch alone, by kind of play; the name's moves and its stretches under twelve
seconds, against 972 and 279; for every move, the line that made it, as 0d counted them; the returns where no monk
comes in range within 90 seconds (22 in Step 3b's count) as they then read; self-check 0.

**Stop and hand in, changing nothing, on any passing row failing.** The last attempt at this (item 2, part c)
failed twelve rows; I expect rows to differ here too, and each is read against the replay before anything is
tuned or put to him.

## (d) For Denning

**Nothing to answer.**

For him to know: the engine's fights are now read by your rule and switched on for the rebuild. All 322 of your
marked rows pass, and your three calls of a moment are met second for second. One known fault is left and written
down, not hidden: a single player who stands out of everybody's reach for half a minute is sometimes still counted
in the fight. The first mend for it cost six of your rows when measured, so it was not built. It will come to you
as a handful of moments to call, after the main team is rebuilt, which is next.

## Decided by Claude (his to overrule)

- Mend C is closed in this form and kept as a measured patch; its shape goes to him later as moments to call.
- The fights switch goes on at 322 and 0 on main's key.
- `_numbers` is traced at cope v hold; the losses are sorted by whether the told fight holds the difference.
- Step 4 is built behind its own switch, off, and compared row by row before it is the default.
- A part in no told fight is told by its own players' casting reach, not by the old chain of nearness.

**For WRONG-TURNS, one line (mine):** "9 Dec 2026. Mend C (Fable Analysis 29, read 11): a new test of leaving laid
into rule 3 of `_followed` on the strength of three losses read against the replay, called 'no question for
Denning' because his rule, R-579 and the old page agreed on those three. Measured, six of his rows failed. Three
agreeing examples are not his marked rows. The rule: `_followed` is changed only to make it do what its own
rules or his rulings already say (mends A and D); a new test of membership goes to him as moments to call first."
