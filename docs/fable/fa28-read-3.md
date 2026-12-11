# Item 2, parts a and b, read (Fable Analysis 28, 8 December 2026)

Read whole: `item2-a.md`, `item2-b.md`; ENGINE_NOTES 11 on `r6-fights`; R-335, R-351, R-560, R-561. Not read:
`named_tests.md`, the trace file, the branch's code, any of these games' replays this time. His call at Men v HC 7:25
I took from the commentary notes (`c40-engine-beside-commentary.md`, row M21).

**Verdict.** Part a passes: the trace found a real fault and its mend is right. Part b is a sound first build, and
the builder was right to stop at its three faults. None of them needs Denning: each is settled below from rulings
he has given, and listed under "Decided by Claude" for him to overrule. **No new question for him in this read.**
The eight already with him stand as they are.

## 1. Part a

- **The trace's mend: agreed.** Seven players dropped from a fight because the one enemy they were on died, with
  four enemies of that fight still standing, is exactly the fault it looked like. "A part most of which is in no raw
  fight is not held apart by the raw fights; where its players stand decides" is step A's principle again.
- **Book v Crew 16:12 reading 7 v 7, 3,700 across: accepted.** The 6 v 6 at 1,503 I asked for in the first brief was
  the narrowed build's figure, not a mark of his. Book's Monk 5 and Crew's Hammer stand inside the hold of the stand
  fight's players and have not walked away, so they are in it. The pit 1 v 1 is kept, which was the point.
- **Wider groups are the price** (over 4,000 across 8,830 to 10,070 s; the old chain 14,252). Accepted. The twenty
  longest are listed again at the next hand-in so the width can be read, not only counted.
- **Step 3's hold on the change only: agreed.** A stretch keeps the reason it starts with.
- **Men v RACK under the one-team reading, the chase its own fight from 15:12 and not 15:00: taken as kept**, for a
  candidate. His row holds. If he chooses the one-team answer to the knot question, the twelve seconds from 15:00
  are shown to him then.
- **The rows that differ only in a start** (hold v Men 5:42 at 5:50; hold v RACK 0:16 at 0:24, the first act) are
  held until he has answered the knot question, then put to him in one short list with Men v Crew 24:00.

## 2. Part b: what the builder does next, in this order

Everything behind the fights switch; both teams asked stays the default for the knots until he answers. After each
step: the development set, the score with main's key, `compare.py`, and the counts named.

**Step 1. Players with no monk near (fault 2).** R-1094 speaks of monks because a monk is what makes two groups
one team. It says nothing of four damage dealers running to a base together, and an aggro bubble is too tight for
players strung out on a path. So: two of a team's players **neither of whom is within casting range of one of his
own monks** are together when they stand within FIGHT_LINK of each other (the reach the old groups and `main_team`
use; no new constant), chained among such players only. A group with a monk in it still takes in a player, or
another group, only by R-1094's test. And a group's name changes only when the new name holds 12 s (R-579, as
everything else is dated).
Count: split stretches, how many of one player, how many under 12 s (now 2,990, 2,107 and 1,264). Tests: NwAy v
hook 0:04, NwAy's four one group and the base trade read on both sides; HC v Team 12:38, HC's Hammer, Ranger and
Prot one group; hold v RACK 10:04, whether hold's Water Ele is in the split of three and when he leaves it. If he
is still a group of one there, give his distances to the three from 10:02 to 11:30: that row then comes to me.

**Step 2. The main team on the followed groups (fault 1).** `main_team`'s judgement is not the fault: his guide, an
even divide by R-335, a held base by R-506 and his marks stay as they are. The fault is that it is asked again
every two seconds on a chain of its own. So the name "main" is carried by a followed group and changes hands only
at an event:
- a team in one group: that group;
- two groups merge (R-1094): the merged group;
- a group divides: `main_team`'s own tests are asked once, of the two followed parts, over the whole stretch they
  stay apart (hindsight is allowed), and the answer holds for that whole stretch.
`main_team`'s own FIGHT_LINK chain goes. Tests: situation 6, hook's main team one group from 5:00 to 5:28, Crew's
the front group from 4:40 to 7:10; Men v hold 10:30 to 11:08, Men's main team the three who come in by the front
door, never the five (R-560: "a classic split pushing in backdoor, and then the other three join"); HC v Team 12:32
to 13:22, HC's Ranger, Prot and Hammer, joined by its 7 Monk, the split, and the rest the main team until they go
in (R-560); Men v hold 19:38 (R-561). Count: "main" stretches and those under 12 s (now 1,642 and 650). This moves
the five readers and, through `main_team`, plays: every Classic row that differs comes to me with its link.

**Step 3. A split is dated from its parting (fault 3).** R-1093: the other group is the split "whichever walked
away". A followed group has one life, from the second it parted from its team to its merge or death. If in that
life it comes to stand on the enemy's ground, it is a split from its parting, not from the second it arrived. A
group that never goes there stays "apart" (players walking back from the base res, a runner, a group at home). A
group that is an answer first and a split after keeps R-1092's dating (a split from the second the group it chased
is dead or back and it stays). Tests: Crew v hook 07b6b99a, hook's four a split from their parting, by his call at
0:15; NwAy v hook 0:04, both fours from about 0:04; Crew v hook fae27012, Crew's four from 4:40 to 4:48 as now.
His call at Men v HC 7:25 (https://gvg.report/report/faec428a-5b92-54d1-a28c-b79c7f27cfcf#map), in paraphrase:
HC's 8 Monk died at 7:20 cut off from his team, his nearest monk about 5,500 away, to Men's Hammer A and Ranger,
who had gone after HC's group; HC's Mesmer was at the front and added nothing there. The reading wanted from 7:14 to
7:34: Men's players on HC's 8 Monk are a named group (the answer that followed HC's split home, R-1092, or a split
once HC's group is gone), not "apart"; and HC's 8 Monk is a group away from HC's main team.

Hand in steps 1 to 3 together. Then:

**Step 4. Numbers are read in every fight a main team stands in.** The builder's question (which is the main fight
when the two main teams are in different fights) is answered by R-351: "a numbers advantage is read in every fight
on the map, not only where the main groups meet", and by his row at hold v Men 4:52. So `_numbers` does not choose
one. Every fight that holds players of a main team is read; when the two main teams are in different fights there
are two readings, each naming whom that main team is fighting (the other main team, a split, an answer). A fight
that holds neither main team is a split's or a side fight and is told with the split (R-488: a numbers stretch that
is mostly a split's fight folds into the split). Tests: hold v RACK 1:58 (hold's five against two of RACK, and
hold's three against RACK's six: told as hold's split of three with RACK its answer, not "hold up 5 v 1" alone);
Men v hold 14:18; hold v Men 4:52. This moves numbers plays: the score, and every row that differs, to me.

**Step 5. The split record on the naming.** `jobs.split_plays` reads who is the split, its answer and those in
reach from `group_names`, in place of its own legs and of "within 1,250 of the split" (R-1093 amended that count).
Last, because all 87 split rows ride on it. The two failing rows are its first tests: hold v RACK 10:04 and HC v
cope 4:28 (the naming has HC's Prot gone at 5:14 where his row says 5:08: say which second each reading takes for
"left", the last second with the group or the first second out of its hold).

Not in these steps: item 2b's storing (an Opus builder, after step 3 is handed in, in a module that is not
`moments.py`); the one-team reading stays a setting, off.

## 3. Smaller points

- **hook's Stand Mes and Warrior 1 "in reach" to 5:26**, where I wrote "about 5:15": accepted as it reads. My figure
  was rough. They stand on that ground in no fight until 5:28. Item 2b's walked seconds will show them going away
  from the split from about 5:15, which is the better way to say it than a name.
- **A base trade flagged when one side's split is a single player:** left. A solo split is a split (his line S1).
- **The five readers behind the fights switch:** right; switch off stays equal to main in every record.

## 4. Decided by Claude (his to overrule)

- Players with no monk in casting range are grouped with each other within FIGHT_LINK; a group with a monk takes
  players in only by R-1094.
- The main team's name is carried by a group and judged once for each time a team divides, over the whole time it
  stays divided.
- A split is a split from the second it parted from its team, if it goes on to the enemy's ground.
- Numbers are read in every fight a main team stands in (R-351); a fight with neither main team is told with the
  split.
- A name must hold 12 s to change.
- Book v Crew 16:12 reads one 7 v 7 at the stand.
