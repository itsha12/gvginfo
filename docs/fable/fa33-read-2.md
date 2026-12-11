# Fable Analysis 33, read 2: Step 6c read; the went-home clause (9 December 2026)

**In short.**
1. **6a is built and right** (`r6-rebuild` c77c8935). The failing check on GitHub is the three key rows that
   turn at the merge, no other.
2. **The chase and the push on a flagger hold at 322 and 0 each, and both are to be laid in with 5a'.** Every
   named test reads as specified.
3. **The went-home clause ("five or more went home for it" tells a full collapse) is wrong far more often
   than right.** I set all 17 of its plays against where the players stand: in 13 the defending team did not
   go home for the split (it was pushed home by the split's main team, or it never went home), in 2 it did,
   2 I cannot call. I tried the clause rebuilt as a reading of the second (the whole team stands at home,
   away from the split's main team): it told 141 plays a full collapse where the clause tells 9. That
   rebuild is withdrawn before it reached a builder.
4. **So the next measure is the clause left out**, under the switch: a full collapse is told by the turn
   (R-508) and by the numbers, which tell 93 of the 110 today. Measured by me on the 82 games: 22 lines gone
   and 30 new in 6 games. It rests on his answer to the question already with him (hold v RACK 7:00): (a)
   confirms it; (b) brings the clause back as a named test.
5. **6b is then one commit behind the switch, off**: 5a', the chase, the push, the clause out. It is "laid
   in", not accepted, until the gone and new plays are read (section d).

**For Denning: nothing new.** One line is added to the question he already has (section e).

**Read whole:** `rebuild-step6c.md`, `went_home_table.md`, `instr.py`, `named_6c.md`'s heads.
**Measured and traced by me** (`fa33-read-2/`; my scratch copy of 6b with the chase and the push, `edit3.py`
the two switches added): for each of the 17 plays, every four seconds of its stretch: how many of the
defending team are alive and at home, how many of the split's other players stand on the defenders' side,
how many defenders stand within 1,600 of those, and how many within 1,600 and 2,500 of the split
(`went_home_by_position.txt`, `wh_out.txt`); `split_plays` and `push_plays` of all 82 games with the clause
out (`w0`) and with it read by the second (`w1`).
**Not read or run:** any score of `w0` (the builder's); the gone and new lists of 6c one by one; the replay
itself (positions and records only); the numbers, flag and base-res plays.

## (a) What the builder handed in

Nothing to correct. Three notes:
- The ten new pushes and the six returned ones are the ones I traced; `pushes_6c.md` agrees with mine.
- With the chase s1-20 holds again, so the history rows are back to the hold's twelve.
- His table's guard column is the finding: at Crew v hdm, 2, 4, 4 and 6 of hdm's seven named players stand on
  Crew's side at the seconds Crew "goes home", and `_over` reads none of them in a push.

## (b) The went-home clause, play by play

How the clause works: a defender-team player is filed "went home for it" if at any time in the record he
stands at home for twelve seconds, was not at home when the split left, and is not a defender. Five such
players, the first of them inside a stretch, and the stretch is told "the whole team turns on it".

| Play (the hold's 17) | What the positions show | |
|---|---|---|
| Crew v hdm 6:36 (new under 6b) | Crew's seven at their front door with hdm's seven on them; the Ranger alone 3,000 to 5,000 away | pushed home |
| Dz v Crew 3:56 | all eight of Dz at home with five of Crew's other six on Dz's side, six of Dz within 1,600 of them | pushed home |
| push v True 1:20 | True at home from 1:36 with five of push's other six on True's side | pushed home |
| push v True 3:32 | True at home from 3:40 with three to six of push's others on True's side, seven of True within 1,600 of them | pushed home |
| RACK v chic 8:22 to 10:16 | nobody of chic at home until 9:42; eight at 9:58 with five of RACK's on chic's side | pushed home, and late |
| hold v RACK 7:00 (his row) | none or one of RACK at home, 7:00 to 8:04; six or seven of RACK within 1,600 of hold's five at the stand | never went home |
| NwAy v Men 862d6629 6:10 | two or three of NwAy at home throughout | never went home |
| NwAy v Men 506102ee 16:14, 16:46 | none to four of Men at home | never went home |
| NwAy v ohno 1:30 | one or two of ohno at home | never went home |
| Team v BcS 4:42 | none to four of BcS at home | never went home |
| hold v Dz 2:20 | none to three of hold at home; the play itself is the chase of read 1 | never went home |
| 옷옷옷옷 v Team 6:16 | four or five of Team at home before the split set out and throughout | were there already |
| BcS v hook 9:58 to 10:40 | hook goes home at 10:46, after the play, with three on the split | true, dated a play early |
| **BcS v hook 6:34** | all eight of hook go home between 6:38 and 6:46, nobody of BcS's other four near them, the split 4,000 away | **went home for it** |
| **xxx v ohno 18:08** | six of ohno at home, eight by 18:20, none within 1,600 of xxx's others | **went home for it** |
| xxx v ohno 24:54 | all eight of ohno at home for 24 s, two to four of xxx's others on ohno's side but none within 1,600 | not called |
| push v True 10:06 | all eight of True at home at one second, gone again by 10:22 | not called |

Links: `went_home_table.md` has each. 13 of 17 are not a team going home for a split.

**Why a rebuilt clause is not the answer.** The fault is in what the record counts: "at home for twelve
seconds at some time in the record" is true of players who were pushed home, who resed at the base, who ran a
flag, who never left. I tried the clause as R-1102's own picture ("a turtle is really just a full collapse
that never leaves the base ... all your team together but in your base"): in a stretch, all but one of the
defending team stand at home, counting nobody who stands within 1,600 of a player of the split's team who is
not on it. Measured: **141 plays told "the whole team turns on it" with fewer than six defending, against 9**;
620 lines gone and 535 new in 48 games. A team stands in its base in the opening seconds, after a base res,
while it is held in, and on small halls most of the time. "Everybody is at home" does not say why. It is
withdrawn.

**The clause left out** (`w0`: full collapse by the numbers clause or a turn, as today, and nothing else).
Measured on 6b with the chase and the push: 22 lines gone, 30 new, **6 games** (`moved_clause_dropped.txt`).
- Nine plays lose "the whole team turns on it" and read by their numbers: BcS v hook 6:34 and 9:58, Crew v
  hdm 6:36, NwAy v Men 506102ee 16:14 and 16:46, RACK v chic 8:22, push v True 1:20, 3:32 and 10:06.
- It moves more than the words, which I did not trace: at BcS v hook 11:40 "BcS's split by the front door:
  three players" becomes "BcS's push team at the front door (its defence team at home)", to 13:16; and two
  short plays appear (BcS v hook 0:52 to 1:14, QenK v Fun 0:24 to 0:50). The builder says which reader takes
  "whole team" from this clause, before it is scored.
- **Lost with it: BcS v hook 6:34**
  (https://gvg.report/report/25a90723-16b6-533d-a15d-570d9901c8a7#map, 6:30 to 7:10), the one clear case of
  a whole team walking home for a split it does not reach. It reads "4 players against 0 defending". By
  R-1102 that is a full collapse; the turn (R-508) does not tell it. It becomes a named test for the turn,
  not a reason to keep a clause that is wrong in 13 of 17.

## (c) The next measure, for the fresh builder

On c77c8935, behind `GVG_MAIN_BUILD`:
1. Lay in 5a' (`rebuild-step5b/step5a_prime_measured.patch`), the chase and the push
   (`rebuild-step6c/step6c_measured.patch`, the scratch variable taken out so that both read the main switch
   only).
2. **Measure the clause left out**, alone on that: in `split_plays` the two uses of
   `len(wb) >= 5 and an.get("went_back_t") is not None and ... <= an["went_back_t"] <= ...` (in `kind_of` and
   in `full`) read false with the switch on. The record keeps `went_back` as it is: the stored facts and the
   moment of `moments.py` 3979 to 3984 are not touched. Report: the score at the switch with every failing
   row; self-check; `compare.py` against 6b with the chase and the push, every gone and new play; the switch
   off byte for byte; `beside.py`; which readers take "whole team" from this clause and what each does
   without it (BcS v hook 11:40 first); the nine plays as they read. **Stop** on any passing row failing.
3. **If it holds, commit 1 and 2 as one commit**, the switch off, ENGINE_NOTES 13 saying: laid in and not yet
   accepted; the clause is out on his pending answer to hold v RACK 7:00; BcS v hook 6:34 is the turn's named
   test.
4. Not wanted: any new test of who went home; item 5 of the first 6a (asked of its stretch), which this
   replaces.

## (d) What is owed before 6b is accepted (mine, or my successor's)

- The gone and new plays of 6b against the hold, read against positions: the ten longest of each, every play
  of OG v cope and NwAy v hook, and the games nobody has read (`gone_new_both_hold.md`; 옷옷옷옷 v Team, xxx v
  ohno, Dz v Crew, Team v hook and Team v BcS carry the most).
- Two new collapse lines of read 1, still unread: NwAy v Men d6ef0b00 22:16 and hold v BcS 14:12.
- hold v Dz 15:22 (6a), not called.

## (e) For Denning

**No new question.** To the question he has on **hold v RACK 7:00 to 7:46**, one line for the co-ordinator to
add: "Fable has since set all 17 plays told this way against where the players stand: in 13 the defending
team did not go home for the split. With (a) that clause is taken out and a full collapse is told only by
the team turning on the split or by its numbers; with (b) it stays." Nothing else changes in the question.

**Kept for the round's marking, added to read 1's list:** BcS v hook 6:34 to 7:10 (link above): hook's eight
walk home from the stand while BcS's four are at hook's back door 4,000 away and BcS's other four stay at the
stand; whether that is a full collapse though nobody reaches the split.

## Decided by Claude (his to overrule)

- The went-home clause is taken out under the switch, on his pending answer; it is not rebuilt.
- 6b is committed behind the switch, off, as laid in and not accepted, so that the next builder starts from a
  commit and not from four patches.
- BcS v hook 6:34 is a named test of the turn; nothing is specified for it now.
- The reading of the second I tried is withdrawn on its measure.

**For WRONG-TURNS, one line (mine, caught before it went out):** "9 Dec 2026. The went-home clause of a full
collapse redrawn as a reading of the second (the whole team at home, away from the split's main team) from
17 traced plays (Fable Analysis 33, read 2). Measured before it was written into a specification: 141 plays
told a full collapse against 9. A team stands in its base for many reasons. The rule held: a redrawn test is
run on all 82 games before it is put in a read, and where a clause is wrong in most of its plays the first
measure is the clause left out."

**On handing over:** I can take one more read (the went-home measure and the acceptance reading of section
d); after that, a fresh Fable Analysis. My handover would be `fa33-handover.md`.

## Added after Fable Analysis 34's Step 7 read (its sections b and e): the order, and two things on my ground

**Step 6's remaining commit first, then Step 7a on it.** Section (c) above is one short measure on work
already scored three ways; it changes the split records (5a') and `split_plays`. Step 7a changes `_numbers`
only and was measured on 6a's plays, where no play goes and 31 numbers rows come. Under 5a' 64 split records
end later, and 7a's one condition (a second fight is left to the split where half its players are the
split's) reads those records, so its 31 rows and "no play gone" have to be measured again on the new base
anyway. One builder, in that order, each its own hand-in. If the clause-out measure stops, 7a need not wait:
it is then measured on 6b with the chase and the push and the clause as it is.

**The lone-enemy clause in `blocks`** (built on his replaced mark of five defending at Men v hold 10:40): mine
to measure, not measured in this read. It is owed with the acceptance reading (section d): the clause switched
off alone, on all 82 games, the plays at his marked rows set beside the lines he was shown.

**"The rest of his team by the second"** (the first 6a's item 2): withdrawn in Fable Analysis 32's read 2
because as built it broke HC v cope f1-3d0f-15; with the code's own clause put back ("one still to come to it
is coming with it") the row passed and it still moved 142 lines out and 127 in across 19 games, unread. It is
not in Step 6's commit. If Men v hold 10:40 needs it to read his three, that is a named test asking for one
left-out item, which is how read 2 of Fable Analysis 32 said such an item comes back: specified from that
trace, measured alone on the committed Step 6, its moved plays read. It belongs to the read that takes
`blocks`, since both touch who defends at 10:40.
