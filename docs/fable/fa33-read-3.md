# Fable Analysis 33, read 3: Step 6b accepted for what it tells; the `blocks` clause; the overlap (9 December 2026)

**In short.**
1. **Step 6b (`r6-rebuild` 078ea4fd) tells almost exactly the same seconds as a split as the hold did.** Of
   the 124 gone and 133 new plays, nearly all are the same seconds cut into different plays (a split told once
   where it was told in four). Counted by the second: ten stretches of 12 s or longer are newly told a split
   and five are no longer told, in all 82 games. I set each of the fifteen against where its players stand.
   Eleven are right, none is plainly wrong, four I do not call. **I accept it as laid in.** The switch stays
   off for the reasons it was already off (his answers, the step on the name).
2. **The lone-enemy clause in `blocks` stays.** Switched off alone it moves 176 lines out and 148 in across 19
   games and takes Men v hold 10:40 from "two, then one defending" to "one": further from his three, not
   nearer. "The rest of his team by the second" asked of `blocks` alone moves 73 and 62 in 9 games and does
   not change 10:40 at all. Neither is what stands between the engine and his three.
3. **The builder's overlap question: left as it is.** A defended stretch told beside a turn's play is how the
   reading was built, on his marks.

**For Denning: nothing new.**

**Read whole:** `rebuild-step6d.md`; `fa34-read-1.md` sections (b), (d), (e); `blocks`, `defends`, `absorb`
and the turns in `split_plays` at 078ea4fd.
**Measured by me** (`fa33-read-3/`; a copy of 078ea4fd outside the repository, `edit4.py` the two switches):
`split_plays` and `push_plays` of all 82 games as committed, with the lone-enemy clause off (`bl`), with the
rest of his team by the second in `blocks` (`mb`), and both; the attacker's split plays by the second against
the hold with 6a, every stretch of 12 s or longer told by one and not the other, with where its players stand
(`acc.py`, `acc_out.txt`).
**Not read or run:** any score of `bl` or `mb`; the replay itself (positions only); **the cuts**: where a play
now begins and ends inside seconds both readings tell, its numbers along the way and its join and leave
lines (the 453 changed split plays); the numbers, flag and base-res plays that moved.

## (a) The acceptance reading

Attacker's split plays, joins and leaves apart: the hold with 6a tells 1,042 plays over 59,564 s; 6b tells
1,034 over 59,798 s. A play follows its players past the record's end already, so a record that 5a' makes
longer mostly re-cuts seconds that were told.

| Newly told a split (10) | Where the players stand | |
|---|---|---|
| NwAy v hook 4:00 to 4:38, NwAy's four | at hook's back footmen, 2,800 to 5,100 from the rest of NwAy | right (R-1092) |
| ohno v Fun 10:14 to 11:08, Monk 5 alone | on Fun's side of the field, 2,100 to 4,200 from his team, no enemy near | right: a lone player walking in |
| hdm v 옷옷옷옷 15:40 to 16:32, Air Ele alone | at their back door, 3,500 or more from his team | right |
| hold v Dz 8:02 to 8:20 and 9:06 to 9:46, Dz's Prot alone | on hold's side, mostly 1,200 to 2,900 from his team | right, short |
| xxx v ohno 21:40 to 22:04, ohno's Air Ele | across the half-way line, 1,800 to 3,300 from his team | right, short |
| NwAy v Men d6ef0b00 2:26 to 2:50, Men's Hammer | in the field, a team mate 90 to 400 away | not called |
| NwAy v hook 4:50 to 5:10, NwAy's Dervish | at the half-way line, three of his team within 1,600 in half the readings | not called |
| QenK v Fun 0:24 to 0:42, two Eles | at the stand, 135 to 575 from their team | not called (one of the two short plays the clause out brought) |
| **hold v BcS 13:26 to 14:32**, hold's four | at BcS's back door, others of hold 50 to 400 away, three or more of them within 1,600 in 5 of 17 readings | not called: it may be hold's main team coming round the back, the shape his morning question is about |

| No longer told (5) | | |
|---|---|---|
| hold v Dz 1:28, 2:20, 3:04, Dz's Dervish | the chase of read 1 | right by R-1092, kept for him |
| hold v Dz 19:18 to 19:36, hold's Hammer and Stand Mes | on hold's own side, 230 to 330 from their team | right |
| NwAy v hook 4:20 to 4:32, hook's four | 12 s | right, short |

hold v BcS: https://gvg.report/report/480337e8-5e25-5320-a7ff-45522d1bb4b2#map, from 13:20.

Together with read 2: the one false play found in 6b (Crew v hdm 6:36) is gone with the clause; OG v cope
reads one split to 22:56 with no collapse at 2:58; NwAy v hook reads no split of NwAy's before 4:00; the six
lost pushes are back.

**What "accepted" covers, and what it does not.** It covers which seconds are told a split and who is on
it. It does not cover the cuts. Before `GVG_MAIN_BUILD` is set, a sample of the changed split plays is read
for their numbers along the way: the ten with the most numbers changes, beside the hold's plays of the same
seconds. That is on the handover.

## (b) The lone-enemy clause in `blocks`

The clause: a defender standing in the way (R-512) is defending the split unless a group of the attackers'
other players is nearer him than the split is, and "a group" is two or more of them together; one of them
alone does not count. Its comment cites "5 players defending" at Men v hold 10:48, the mark he replaced.

| Measure on 078ea4fd | Lines gone, new | Games | Men v hold 10:40 | His marked-correct split rows (78 with a play at their start) |
|---|---|---|---|---|
| The clause off: one of them alone counts (`bl`) | 176, 148 | 19 | "4 players against 1 defending (Water Ele)"; the "4 v 2 from 10:40" is gone | none differs |
| The rest of his team by the second, in `blocks` only, "still to come" kept (`mb`) | 73, 62 | 9 | unchanged: two, then one | none differs |
| Both | 241, 203 | 25 | one | |

So at 10:40 the clause is the reason the engine still counts a second defender for twelve seconds, and
taking it out loses him. His three (Water Ele, Prot, 7 Monk) are not lost in `blocks`: they are taken off
the split by the last test on that line, `M.fight_side(b, u) != "main"`, R-519's reading giving them to "the
main fight", which is Fable Analysis 34's finding and Step 7's ground.

**Decision: the clause stays, and its comment is corrected** to say what it now rests on (hdm v hook 7:12 and
the measure above), not the retired mark. Nothing in Step 6 is owed to Step 7 for 10:40: neither `blocks` nor
"the rest of his team" in it moves that count. If Step 7's own mend makes 10:40 read three but for the Ranger,
this comes back as one item with that trace.

## (c) The builder's question: a defended stretch under a turn's play

Left. The comment above `absorb` gives the design and the marks: "the collapse is a situation of its own
beside what the split met meanwhile (his marks on 옷옷옷옷 v RACK 1:34 and 6:00, Classic and correct: the split
against the two who defend it, and at 1:51 and 6:01 the full team collapsing on it)". The turn takes only the
phases in which the whole team is on the split. With the went-home clause out, a phase of three against one
is no longer "the whole team", so it stays beside the turn: that is the design doing what it says. The same
holds for the two short plays before a turn (BcS v hook 0:52, QenK v Fun 0:24); QenK v Fun 0:24 is among the
four I do not call.

One thing for the builder, small and not blocking: at BcS v hook 11:40 the play's name changed from "split"
to "push team at the front door (its defence team at home)" because R-487's test is asked at the stretch's
middle second and the middle moved. A name that turns on where the middle of a stretch falls is fragile. No
change asked; it is listed for the name's step.

## (d) For Denning

Nothing new. Kept for the round's marking, from my three reads: hold v Dz 1:02 to 4:58 (the chase); the ten
pushes on a flagger; Crew v hdm 6:36; BcS v hook 6:34 (a whole team walking home for a split it never
reaches); hold v BcS 13:26 to 14:32.

## Decided by Claude (his to overrule)

- Step 6b is accepted as laid in, for the seconds it tells and who is on them; its cuts are read before the
  switch is set.
- The lone-enemy clause in `blocks` stays; its comment is corrected by the builder with the next commit.
- A defended stretch beside a turn's play is left as built.
- Nothing of Step 6 is added for Men v hold 10:40.

**For WRONG-TURNS: none from this read.**
