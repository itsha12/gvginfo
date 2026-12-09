# Fable Analysis 29, read 2: item 2b's storing, and his tables with the fights switch off and on (8 December 2026)

Read whole: `r6-split-space.md`; `fae27012_space.txt` (the switch-on listing 4:58 to 6:10 and 6:20 to 6:38, the turn,
the same seconds with the switch off); `r6-tables-switch.md` whole; R-364, R-560, R-1093, R-1094 in the register;
the main-team design's sections 3 and 3a. Not read: the code of `r6-split-space` 7900fb6b, ENGINE_NOTES 52, the
scores and compare files (taken from the hand-in's table), any replay, any other game's space record.

## (a) Item 2b: it passes for what it reads, and joins round 6

The builder did what was asked and stopped where it should. Plays equal `r6-fights` with the switch off and on, the
scores are the ones expected (322 and 0; 314 and 8, self-check 0), and only `facts3.split_space` differs.

The check at 5:06 holds: hook's Stand Mes, Prot and Warrior 1 are 1,656, 1,938 and 2,114 walked from the nearest of
Crew's four, the figures the walk-cover count found. And the record already tells his account of that split in
seconds. At 5:06 three of hook are 6 to 8 s away and the four would be outnumbered in 16 s. From 5:26, with hook's
damage gone to the front, every player of hook not fighting them is 15 to 25 s away, and it stays so to 6:38. That
is "Crew's split waits a bit for hook's damage and team to go towards front door so they can start engaging", read
from the walked distances.

**Its "Decided by Claude" list: all seven agreed**, with two notes for ENGINE_NOTES 52, not changes:
- Point 3 (its fight is `_followed`'s, also with the switch off): right, the old chain puts seven of hook in the
  four's fight at 5:06. It does mean "the enemy in its fight" moves if his answer on small groups changes
  `_followed`. Say so in the notes.
- Point 6 (RUN_SPEED, unboosted): say in the notes that speed skills and snares are not read.

**One thing it shows that must not be read into it later.** The round's list asked for "the margin". The record
gives its two halves, and on this split their difference is nought or less almost throughout: outnumbered in 16.4 s
against 21.8 s to walk out at 5:06, and about 21 against 20 from 5:30 to 6:38. He called this split well spaced
("has distance when they engage so could escape safely"). So "seconds until outnumbered less seconds to walk out"
is not what he means by space. A split is not caught by defenders who come from the far side at the same pace; it
is caught when they can get between it and its way out, or reach it before it moves. Nothing reads the margin, so
nothing is wrong today. Item 5 must not use it as his space. This is reasoned from one game and is mine; the
figures asked for below would show it.

**Three additions, all in `facts3.split_space`, all stored and judged by nothing.** The same builder, before the
join if the close has not come; if it has, 2b joins as it is and these go on the next round's list.
1. **Its own team's nearest monk.** His reason a split is its own team (R-1093) is that the defenders can "kill it
   before the team's monks can get in range". "Its team's nearest" is at times a lone Dervish or the runner (5:48
   to 5:54; with the switch off, the Mesmer). Beside it: the walked seconds for the nearest monk of its team who is
   not on the split to come within casting range of one of its players. Monk as R-1094 and `killrate` read it.
2. **Each enemy's walked seconds to the split's way out** (the place "out the way it came" walks to). Whether the
   defenders can cut it off is then stored, not guessed.
3. **Dead enemies, with the seconds to their base res.** They come back at the shrine in their own base, which is
   the ground the split stands on. Left out, a split looks safest just before several defenders appear beside it.
   Listed apart from the living, with the seconds, not counted into `outnumbered_s`.

## (b) 6:40 and 7:05: the split record is ending this split half a minute before his ruling does

The builder is right that it changed nothing (R-465), and right that it is not item 2b's to mend.

What happens: from 6:40 Crew's main team is on hook's ground as well, about 5,300 walked from the four.
`Moments._over` then reads all eight of Crew as one main-team push (R-364), and the split record ends at 6:38 with
"main team joined". By his rulings that is too early. R-1093 limits R-364 to "the group with the flag job or the
whole team" and says two groups are two teams "until they properly merge". R-1094 gives the merge its measure and
names this game: "the two Crew groups merge at about 7:10 in hook's base". The stored names have it right (a split
until 7:06). So the half minute in which hook turned on the four and Crew's main team was still behind, the
seconds item 2b was built to read, has no reading.

This corrects the main-team design, which says the split record's start and end do not change, and Fable Analysis
28's read 5 ("the split record stays the judge of a split's start and end"). For the start that stands. For an end
by "main team joined" it does not: the end is R-1094's merge. I will amend the design's section 3, point 5, and add
this game's 6:38 to 7:10 to its tests. It does not touch the two questions he holds on that design.

**What to do now, in this order:**
1. **A count first (read only, the split-space builder, a scratch script).** On the development set: every split
   record that ends "main team joined"; for each, whether its players and the rest of their team are merged by
   R-1094 at its last second, and if not, the seconds until they are (or that they never are); how many of these
   are plays at his marked split rows; and the trace of fae27012 from 6:38 to 7:12, reading by reading. This sizes
   the fault for the design and says how many of his rows a mend at the root would move.
2. **Then, only if the fae27012 trace reads as his account** (the four still apart to about 7:06 to 7:10; hook on
   them by about 7:05; Crew's main team five to ten seconds behind): `split_space` carries on past a record that
   ends "main team joined", reading by reading, until its players are merged with their team by R-1094, are dead,
   or have left the enemy's ground. Those readings are marked as after the record's end. This is in `facts3` only,
   moves no play, and is R-1094 as he ruled it, with no new figure. If the trace does not read that way, stop and
   hand in the count.
3. **The mend at the root is the next round's**, in the main-team rebuild: `_over` asks R-1094's merge before it
   calls two groups on the enemy's ground one push. It moves split plays, so it waits for the count and his rows.

The turn itself is read ("began 6:32, told 6:36"; his account has 6:40), and the four start out six seconds after
it. That part of the check holds.

## (c) The trial's tables: they can go to him as they are, with two lines of marking and one correction

**They can go.** On the development set no row of his moves beyond its range between the two readings of the
fights, in either pool, and H2 and H12 are the same key for key. So the trial's monk ratio table and the death
penalty rows are not figures that will be overturned at the switch. The builder's own caution is right and should
be kept beside the result: both runs read the same matches, so "inside the range" means the change is smaller than
the matches' own spread, not that there is none.

**The marking.** One line above the monk ratio table:
"Made on the fights as the engine groups them today. Checked on 82 matches against the new grouping: none of your
rows moves beyond its range."
One line under the main fight's "three on two with two monks holding":
"On the new grouping this row holds about 60% more seconds and reads about a third milder, in the same direction.
It is made again when the fights switch."
The builder's wording was "on the old fights"; this says the same and what it means.

**The correction: there are two tables at this trial, not three.** HANDOFF's close list promises "the 7 on 8
rates". Those are item 3b, which is not built on any branch and by the round's list is built only after item 3 is
read at the trial. The nearest figures the trial holds are the "a player up" rows of the monk ratio table. He
should be told that plainly at the checkpoint, and HANDOFF Next 3 should say two tables and the "a player up"
rows.

**The two rows I asked for (seven on seven against eight on eight).** The direction of his claim shows: a side
dies about 0.1 a minute at seven on seven with four damage on three monks each way, against about 0.4 at eight on
eight with five on three, and the gap is clear of nought in both pools and on both readings. Three cautions before
any of it is called a result:
- Eight on eight of exactly that kind is 19 to 21 matches and seven on seven 31 to 37, so the two rows are partly
  different teams. At the trial the script adds the comparison inside one match (the same two teams' eight on
  eight seconds against their seven on seven seconds), as the earlier tests of his hypotheses did.
- Seven on seven with a runner out on each side holds three or four kills. Its cut into the stronger and the
  weaker side is three or four deaths. The builder's reading ("it is the weaker side that it helps most") is not
  to be quoted to him or to anyone from this run.
- Seconds with a runner out are short and come at set points of the flag game; the monks' energy in them may not
  be that of a long eight on eight. The trial's table shows the lower monk's energy band beside both rows.

For the checkpoint, the script only (no engine change): the two rows on the counted pool, kills made and deaths
taken apart, the inside-one-match comparison, the energy band beside, ranges on all of it.

## (d) For Denning

**No new question.** The seven from read 1 stand, and round 6's close still waits on the main-team design's
question 2.

Three things for him to know, none needing an answer:
1. **Crew v hook, the end of the split.** The engine's split record ends Crew's four at 6:38, when Crew's main team
   steps onto hook's ground, though the two groups are still about 5,300 apart. By what you ruled (two groups are
   two teams until a monk of one is in casting range of the other for 12 seconds) the four are a split until about
   7:10, and the seconds from hook's turn at 6:40 are the ones that matter most. The main-team design you hold is
   amended on this one point: a split that ends by its main team joining ends at that merge. It is counted first
   and mended in the next round.
   https://gvg.report/report/fae27012-dd9a-5d52-a821-89a22a89d957#map, 6:38 to 7:10.
2. **Your tables at the trial.** The monk ratio table and the death penalty rows hold up when the fights are
   grouped the new way (checked on 82 matches), so they come to you from the trial as they are, with one row
   marked. The seven on eight rates are not in this round: that piece is built after the trial.
3. **Seven on seven is safer, as you said.** On 82 matches a side dies about a third as often at seven on seven,
   four damage on three monks each way, as at eight on eight with five on three. Not a result yet: it is read
   again on the full pool at the trial, inside single matches.

## Decided by Claude (his to overrule)

- Item 2b joins round 6 as built; the three additions and the readings past a record's end go in before the join
  if there is time, and on the next round's list if not.
- An end of a split by "main team joined" is R-1094's merge; the main-team design is amended on that point.
- "Seconds until outnumbered less seconds to walk out" is not read as his space of a split.
- The trial's tables go to him with the two lines above; the stronger and weaker cut of the seven on seven rows is
  not shown from the development set.
