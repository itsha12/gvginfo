# Fable Analysis 34, read 2: Step 7a's hand-in read (9 December 2026)

**In short.**
1. **Commit 7a as measured, the switch off.** 322 pass and 0 fail, self-check 0, no play gone, the 31 numbers
   plays and 16 situations of my scratch exactly, on Step 6's commit. Nothing in it is ready (R-496).
2. **Question 2 is traced: Book v Apes 22:24 is right as it reads.** Apes is told as held in its own base from
   21:36 to 22:28, and a team held in its base gets no numbers play (the rule already there). The play already
   told for the first fight at that second is one-sided for the same reason (Book up 5 v 2, no row for Apes).
3. **Question 1: the play carries a mark, and no word changes.** One small second commit, measured: each
   numbers play of a second fight carries a key saying so, and each numbers play whose seconds overlap a play
   of the other fight carries that fight's counts beside it. The words wait, as all wording does.
4. **The six pairs show something else, which is not 7a's to mend.** In four of the six the two fights add up
   to level teams (Men v RACK 4 v 3 and 3 v 4; Book v One 3 v 2 and 4 v 5; OG v cope 4 v 2 and 1 v 3; Apes v
   cope 5 v 4 and 3 v 4). At Men v RACK it is a seven on seven at RACK's front door that the told fights divide
   for eighteen seconds. The first of each pair is told today as a numbers advantage. Section (b).

**For Denning: nothing new.** One moment is added to those kept for the marking (section b).

**Read whole:** `rebuild-step7a.md`, `step7a_measured.patch`. **Traced by me** (`fa34-read-2/rec.py`; my scratch
of read 1, c77c8935 with the measured switch, which gives the same sixteen): the numbers records and the
held-in-base stretches at Book v Apes 22:10 to 22:50; the fights and main teams at Men v RACK 12:20 to 12:40.
**Not read:** `sixteen.md`, `moved_7a_6b.md`, `beside_7a.md` beyond the hand-in's tables; any replay; what
reads a play's `moment` downstream.

## (a) Book v Apes 22:24

https://gvg.report/report/27d03c34-b283-5a83-a5dd-70a02424523d#map, 22:24 to 22:44. Four numbers records are
made at 22:24, none merged: Book up 5 v 2 and Apes down 2 v 5 (the first fight, Apes's pit), Book down 1 v 3
and Apes up 3 v 1 (the second, Apes's front door). Apes is held in its base 21:36 to 22:28 and again 22:44 to
23:08; `numbers_plays` tells no numbers play for a team at a second it is held in. Both of Apes's records fall
to that. So the one-sidedness is today's reading of the first fight as much as 7a's of the second. Left as it
is. Whether a team held in its base that is three against one at its own front door should be told so is a
question for the held-in-base kind, not for this step; I note it and ask nothing.

## (b) The six pairs

Men v RACK 12:22 to 12:40 (https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map, from 12:18).
At 12:20 one fight, seven on seven, at RACK's front door. At 12:30 two told fights: Men's Hammer B, Stand Mes,
Prot and 8 Monk against RACK's Hammer, Prot and 7 Monk at the front door, and Men's Hammer A, Ranger and
7 Monk against RACK's AoB Derv, Mes/A, Stand Mes and 8 Monk in the pit. At 12:40 one fight again, five on
five. Before 7a the engine told "Men up 4 v 3" there; with 7a it tells that and "Men down 3 v 4". His own mark
on this game at 12:06 is "this is 7v7" (R-579).

What that means for the step:
- **7a is right to tell both.** Each is a fight a main team stands in; nobody is counted twice. And told
  together they show what the first alone hid: no side is a player up there.
- **Whether those eighteen seconds are two fights or one is the fights' question** (how long a told fight must
  stay divided, R-579 and R-1111), and it is the same shape as the far-player moments already kept for him.
  I add **Men v RACK 12:22 to 12:40** to the moments for the marking, shown with both plays.
- **A count worth having before Step 8, read only:** over the development set, every pair of numbers plays of
  one team that overlap, one from each fight, with the two fights' counts added. The four level sums above are
  from six pairs. If most pairs are level in sum, the kill table of Step 8 should not count either half as a
  numbers advantage, and that is for me to specify then, not now.

## (c) The second commit: a mark on the play

In `numbers_plays` only, behind `GVG_MAIN_BUILD`:
- a numbers play made from a stretch marked `second` carries `fight: "second"` *(added by me: the key's name)*;
- a numbers play whose seconds overlap, by more than one reading, a numbers stretch of the other fight carries
  `other_fight`: that stretch's counts for the two teams at the play's first second, its place, and its first
  and last second. Both plays of a pair carry it.
No word of a scenario, no time, count, job or test changes.
**Report:** the score at the switch; self-check; `compare.py` against 7a's plays: nothing gone or new, the
changed plays listed, the changed keys `fight` and `other_fight` alone (I expect 31 plays with `fight` and the
plays of the six situations with `other_fight`); the switch off byte for byte. **Stop** on anything else.

## (d) Owed before `GVG_MAIN_BUILD` goes on, not before these commits

- What reads a play's `moment`: 24 plays now hang on a numbers moment of a second fight. The builder lists the
  readers; I read them.
- ENGINE_NOTES 12 with the commit, as the builder says.

## Decided by Claude (his to overrule)

- 7a is committed as measured, switch off.
- Book v Apes 22:24 is left one-sided: a team held in its base is told there.
- The two fights are told apart by keys on the play; no wording is touched.
- The four pairs that are level in sum are not mended in Step 7; Men v RACK 12:22 goes to his marking, and the
  count of such pairs is made before Step 8.
