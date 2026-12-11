# Fable Analysis 30, read 2: the hold of the name measured, one row, and the last measurement of Step 4 (9 December 2026)

**In short.** The stop is right and the failing row is his row read correctly, so the fault is the hold's, in one
word of my specification: I wrote "at every reading for twelve seconds", where the engine's own twelve-second
rule everywhere else does not count a break shorter than twelve seconds (R-579). I traced hold v Men 4:30 to
5:36 myself. **Next: one more measurement, the same patch with that one clause put right and "a move" as the
count 0d has it. It is the last variant of Step 4.** If it holds 322 and 0, I read its gone and new plays before
it is built. If it does not, Step 4 closes with the line stored and nothing else, and the round goes to Step 5.
**For Denning: nothing.**

Read whole: `rebuild-step4c.md`; its `named.txt` for hold v Men, Men v hold and HC v Team; the plays of hold v
Men under today and under both variants (`b870_plays.json`); R-561, R-487, R-513, R-579 again. **Traced by me**
(`fa30-read-2/lay.py`, on a copy of 9d18a73b outside the repository): hold v Men 4:30 to 5:36, both teams, every
four seconds: today's chain groups, the name and its line, the told fights, who is at home and who is on the
enemy's ground. **Not read:** any of the gone or new plays of `compare1.txt` and `compare2.txt`; the ten longest
of item 3's count.

## (a) What the hand-in shows

**The check owed is done:** 9d18a73b with `GVG_MAIN_BUILD` off is byte for byte the default. Good.

**The hold does what it was for.** Moves of the name 972 to 563 (447 by 0d's test), stretches under twelve
seconds 279 to 55 (16), self-check 0. It costs one row.

**The row: hold v Men 4:52 to 5:30, f1-b870-14**
(https://gvg.report/report/b870f84e-b838-5f2a-ae83-b1e25499d9ee#map, from 4:30). What happens, from the trace:
- To 4:46 Men's six hold hold's five in hold's base by the front. hold has three (Ritualist, Ranger, AoB Derv)
  in Men's base against Men's Ritualist 2.
- At 4:50 Men's Ritualist 1, AoB Derv and Hammer leave the front door and walk home; they are in Men's base by
  5:10 to 5:14. Men's 7 Monk, Prot and Mesmer stay at hold's front door against hold's four until 5:22, then
  walk off too. From 5:22 five of Men are at home (the Ranger is back), one group of four by 5:30.
- His row: hold up 4 v 3 at hold's front door, "from players split elsewhere". Marked correct.

That is his rulings as they stand. From 4:50 to 5:22 Men are three at the door, three walking home and one at
home: neither part is a split (R-487). From about 5:22 the larger part has formed at home, and by R-561 the three
left at the door are then the split ("players who stay at the enemy's door while the larger part of their team
forms elsewhere"). Today's plays say that: numbers 4 v 3 from 4:50 to 5:22, then R-513 from 5:30.

Under the hold the numbers plays go and "Men's split by the front door: three players (7 Monk, Mesmer, Prot)
against 4 defending" runs from 4:46 to 5:30. Two monks and a Mesmer left behind at a door for forty seconds are
not a split from 4:46 by any ruling. **The row is right and the hold's reading is wrong.**

**The builder's question 1: one name broken by a 2 s answer, or a row passing for the wrong reason? Both, and
they are two different faults.**
1. *The hold's fault (mine).* At 5:14 the front-lane line names Men's three at the door for ten seconds; one
   reading at 5:24 gives another answer; the three again for four seconds; at 5:30 the part at home. That is one
   name of sixteen seconds with a two-second break, and my words dropped it. The same shape the other way is Men
   v hold 10:12, where one two-second answer kept the name on the five for fourteen seconds after the three were
   resed. R-579 is "a player away from his fight for less than 12 s has not left it", and `_followed` and the
   groups of round 6 both apply it to a change as "breaks shorter than `JOIN_S` not counted either way". The
   hold of the name should have been written the same way. It was not, and nothing in the design asked for
   "every reading".
2. *A fault the flicker has been hiding (not the hold's, not mended here).* Today, from 4:50 to 5:14, the name is
   on the three walking home, so for those 24 seconds too the three at the door are "on the enemy's ground and
   not the main team", which is how a split is read (`_over`). The numbers plays survive today only because the
   name comes to the three at 5:14 and the split's seconds stay under half of the stretch. So today's reading is
   right here partly by the flicker. The root is that players left at a door are read as a split from the second
   the team divides, and R-561 makes them one only once the larger part has formed elsewhere. **That is
   `_over`'s, and it goes on Step 5's list as a named test: hold v Men 4:50 to 5:30, Men's three at hold's front
   door no split before the five stand at home (about 5:22).** No rule is added for it now (R-465).

**The builder's question 2: which test of a move.** 0d's: fewer than half of the larger of the two sets. My
sentence in read 1 said "its players" and also "as the builder's count 0d has it"; the second is what I meant
and the first was loose wording. It is the test the 972 and 279 were counted with. Both score the same.

**Item 3's count.** Of his 85 Classic split rows, in 14 (16%) the split and its main team are in one told fight
for half the play or more, and three of read 1's four traces are among them. One told fight holds two of a
team's chain groups for twelve seconds or more 99 times, in 47 of 82 matches. So the design's first sentence
was wrong about one split row in six, which is enough to stop it and not so much that the told fights are in
doubt. Half of the ten longest are Men v Crew's Ranger and Warrior standing just past 1,600 from their six: a
team's own back pair, which is the old chain's fault 1, not a split. Kept for Step 7: in those fourteen rows a
count of "the fight the main team stands in" would take the split's players in, so Step 7 names its numbers by
the team's own group inside the fight, not by the told fight alone. I read the ten longest before Step 7 is
specified.

## (b) The next step

**One measurement, read only, uncommitted, the same patch with two changes.** The design's sentence again
(step 4): "The name moves from one part to another only when the lines have given the other part for 12 s,
dated from when that began (R-579)."

- A move is 0d's (variant 2).
- When the answer at a reading is a move from the told name, call the answer the new name. **The new name
  holds** when answers that are not a move from it run from that reading to twelve seconds on or more, breaks
  shorter than twelve seconds not counted (R-579, as `_followed` has it). Then the name moves at that first
  reading; inside a break the told name is the new name's living players.
- As measured already, kept: the name also moves when every answer for twelve seconds is a move from the told
  name, though no one new name holds (A to B to C).
- Otherwise the told name stays. Nobody passes through, and is neutral inside a window, as the builder decided.
Everything else as measured: today's chain, lines, order and memory untouched; `_parts` not read.

Every word above that the design does not have is mine: "a move" and its test, "the living players of the name",
the break clause taken from R-579, the A to B to C clause.

Checked in words: hold v Men 5:14 (ten seconds, a two-second break, four seconds, then another name at 5:30):
sixteen seconds, the three hold from 5:14, as today. Men v hold 10:00 (the three from 10:00, a two-second break
at 10:12): the three hold from 10:00, as today. Men v hold 19:38 (R-561), HC v Team 13:22, R-506's "at once":
a name that lasts is told at its own second. 옷옷옷옷 v RACK 9:52: the six last from 9:52, so no change; I do not
expect it met.

**Report:** as in read 1 (score at the switch with every failing row; `compare.py` against `default2.json` by
kind; self-check; moves and short stretches; the named moments), and one thing more: hold v Men 4:46 to 5:36,
the plays of both teams as they then stand.

**Stop** on any passing row failing, and tune nothing.

**What follows, either way, so that Step 4 ends here:**
- **322 and 0:** the gone and new plays come to me with links and times, all of them (about 70 each by the last
  measurement), not the first twelve. I read ten of each against the replay. If they read as flicker removed, it
  is built behind `GVG_MAIN_BUILD` (which then means this; `_parts` and its two builds come out of the tip and
  stay in the branch's history), and I say in the next read whether it goes on by default.
- **Any row fails:** no further variant. Step 4 closes as: the line that gave each reading's answer stored
  (`_mt_why`, read by no play), nothing told changed, `_parts` out of the tip. The round goes to Step 5.

**Step 5's list gains one test from this read** (hold v Men 4:50 to 5:30, above). Step 5's specification is my
next read after this measurement, and before it I trace `_over` on that moment and on the two confirmed ends
(HC v Team 13:22, Men v hold 11:08).

## (c) For Denning

**Nothing.**

## Decided by Claude (his to overrule)

- The failing row is right as he marked it; the fault is the hold's wording, and a second fault under it is
  `_over`'s and goes to Step 5.
- "A move" is the count 0d's test (fewer than half of the larger set).
- The hold of the name does not count breaks shorter than twelve seconds, as R-579 is applied elsewhere.
- This is the last variant of Step 4: it is built at 322 and 0 after ten gone and ten new plays are read, or
  Step 4 closes with only the line stored.
- Step 7 will name its numbers by the team's own group inside a told fight (from item 3's count).

**For WRONG-TURNS, one line (mine):** "9 Dec 2026. The hold of the name specified as 'at every reading for
twelve seconds' (Fable Analysis 30, read 1), stricter than the engine's own twelve-second rule (R-579: breaks
under twelve seconds not counted), and with two tests of 'a move' in one sentence. Measured: one passing row
failed (hold v Men 4:52) and Men v hold 10:00 read fourteen seconds late. The rule: a twelve-second clause is
copied from how R-579 is already built, never worded afresh; and a term borrowed from a count is given by that
count's definition only."
