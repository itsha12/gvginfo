# Fable Analysis 31, read 2: 5a's stop traced, one clause, and the next measurement (9 December 2026)

**In short.** The stop is right, the failing row is right as he marked it, and the fault is in my specification
of 5a. I traced HC v cope 4:56 to 5:46 with 5a off and on. HC's Prot leaves the split at 5:08, walks to his main
team, and stands with it, named, from 5:18 to 5:32. Then the name slips off him for six seconds and 5a puts him
back "on the split" he left, because I let a player's spell run on for twenty seconds whether or not he had gone
back to his main team in between. R-511 already says he has left. **Next: the same patch with that one clause,
measured by the fresh builder (5a').** In my scratch it gives HC v cope today's plays exactly. **For Denning:
nothing new; the one question of read 1 stands for the morning.**

Read whole: `rebuild-step5a.md`, the patch, `named_5a.txt`, the HC v cope lines of `gone_new_5a.md`. **Traced
and measured by me** (`fa31-read-2/`; the builder's patch on a copy of 27dfb63b outside the repository, the hold
on): HC v cope 4:56 to 5:46, HC, every reading, 5a off and on (name and line, split, push, each player's
distance to the nearest named player); that game's split plays three ways; and over all 82 development games,
the split records three ways and the split plays two ways (`split_plays` only). **Not read or run:** the other
176 gone and 178 new plays of `gone_new_5a.md` against the replay; any score or self-check (the builder's); the
six cases of 5b against the replay.

## (a) What the hand-in shows

The measurement is as specified, written properly (`_reach`, the readings in order, no recursion), and it
agrees with my scratch count in shape. The guard holds (hold v Men, no record), nothing is made, nothing is
lost, self-check 0, the switch off byte for byte.

**The failing row: f1-3d0f-20, HC v cope 4:28 to 5:44**
(https://gvg.report/report/3d0f3fc5-d078-50f8-adfa-ba7becc95a8a#map; look from 5:08 to 5:40). From the trace:
- To 5:16 HC's Hammer, Ranger and Prot are on the split at cope's front door, 4,600 to 5,800 from HC's five.
- The Prot turns back at about 5:08 (his words on the row: "Prot (HC) leaves the split at 5:08"). He is 2,300
  from the named players at 5:16, 750 at 5:20 and 224 from HC's 7 Monk at 5:22. The name takes him at 5:18 and
  keeps him to 5:32. He is back with his main team.
- At 5:34 the judgement reads a divide for six seconds and names HC's other five without the Prot and the 7
  Monk, who are walking forward 1,700 to 2,600 from them.
- 5a at 5:34 to 5:38: the Prot is on the enemy's ground, not named, and his spell on the split "still runs"
  (his last reading on it was 5:16, within the 20 s a spell is joined across). So he is kept on the split. The
  record gives him 4:28 to 5:38 where today gives 4:28 to 5:16, and `split_plays` then tells "Prot leaves at
  5:16" and "Prot joins HC's split at 5:28". He never went back to it.

**The fault is mine, in one phrase.** I wrote "has been on the split for `SPLIT_MIN_S` or more in his running
spell (counted as `attempts` counts a spell, readings joined across `SPLIT_GAP_S`)". `attempts` joins a spell
across twenty seconds of a player being neither on the split nor the push. It was never asked to join across a
stretch in which he was the main team. R-511: "a player who goes from a split back to his main team has left
it". The clause to keep a held split must stop at that.

**The builder's note on the 94 ends** (41 "main team joined" ends come from the name moving onto the split's
own players, none from 5a's merge test). True, and worth saying plainly: 5a ends a held split at the merge or
when the name takes its players, whichever is first. Whether the name is right to take them at each of the 41
is the name's question and not `_over`'s; I have read none of the 41. The clause below does not change that,
and makes it the stated rule: a named player is not on a split.

**5b.** Six readings in 82 games where the name leaves five who still stand together (three by a death among
them, two by one player's last door, one by a step off the enemy's ground), and seven where the guide's answer
is taken back at the next reading, every one by the front-lane line. Both faults are real and both are small.
**No mend is specified.** They are listed for the round's close as known faults of the judgement, with the
builder's six links, and they wait for his answer to read 1's question, since a mend there changes who is named
at five against three. (Why Apes v cope 8:20 is not among the six is not looked at, by the builder or by me.)

**The one new history row** (s1-20, NwAy v hook 3:04, his mark on the old page: wrong): the record there runs
to 4:28 where today's ends 3:46. I have not read it against the replay; it is first on my list when the score
is 322 and 0.

## (b) The next step: 5a', one measurement, for the fresh builder

The builder's `step5a_measured.patch` as it is, with one change. His sentence: "a player who goes from a split
back to his main team has left it" (R-511).

- A player's running spell, as 5a counts it, **ends at any reading at which he is named** *(added: "named" is
  the name as told with the hold on, the same name `_over` already reads; it is the engine's own measure of
  being with the main team)*. From then he holds no split until he has again been on one for `SPLIT_MIN_S`.
- Nothing else changes: the nobody-left test, the merge, the groups, `attempts`, `split_plays`.
In the patch it is one line in the update of the running spell (`fa31-read-2/clause_on_5a.patch`): where he is
not on the split and is named, the count goes to nothing.

Checked in words. HC v cope: the Prot is named at 5:18, his spell ends, and at 5:34 he is the push as today.
R-560, R-1093, R-1094: a split whose players are never named still ends only at the merge (OG v cope, Crew v
hook). R-561 (the name changes hands): the players it moves onto were already the push by being named; the
clause adds nothing. hold v Men: no spell of 15 s there to keep.

**What my scratch run of it shows** (records and `split_plays` only, all 82 games, the hold on; my comparison of
plays is by side and words and is coarser than `compare.py`, so the builder's figures are the ones that count):

| | The hold alone | 5a | 5a' |
|---|---|---|---|
| Split records | 507 | 471 | 477 |
| Records unchanged | | 396 | 409 |
| Records ending later / joined to the one after | | 72 / 36 (the builder's) | 75 / 30 |
| Split plays | 3,192 | 3,210 | 3,193 |
| Split plays identical to the hold's | | 2,898 | 2,937 |
| HC v cope 4:28 to 5:44, the plays | "2 v 1 from 5:08" | "2 v 2 from 5:16, 3 v 3 from 5:28" | **as the hold's, line for line** |

The named moments are as 5a has them (OG v cope one record 0:16 to 24:16; Men v hold 9:18 to 10:54; 옷옷옷옷 v
RACK to 10:52; hold v RACK to 12:18; HC v Team unchanged; no record at hold v Men), except Men v hold 7:44,
which ends 8:18 again as today. Fourteen games differ between 5a and 5a': in each a record ends where the name
came onto its players (ohno v One 4:44, NwAy v Men 10:56, hold v BcS 11:26, BcS v hook 5:42 among them).

**Report**, as for 5a: the score at the switch with every failing row, link and time; `jobs.selfcheck`;
`compare.py` against the hold-on plays by kind, with every gone and new play listed as in `gone_new_5a.md`; the
history rows that do not hold; 0e's two tables; the named moments of read 1, and HC v cope 4:28 to 5:44 with
its plays set out. **Stop** on any passing row failing: hand in the rows, tune nothing. I trace it before
anything else is written.

**If it is 322 and 0:** nothing is built until I have read the gone and new plays against the replay: the ten
longest of each, s1-20, and the rest of `gone_new.md` from Step 4. Then I say whether `GVG_MAIN_BUILD` goes on,
the hold and 5a' together. **If a row fails,** I trace it; I do not expect to write a third variant, and if the
trace does not show a phrase of mine at fault as this one did, Step 5 closes with the hold alone and 5a goes to
the round's list of what is not built.

## (c) For Denning

**Nothing new.** Read 1's question (Apes v cope from 6:28: the five as the main team, or as a split with the
collapse told) stands for the morning as written there.

## Decided by Claude (his to overrule)

- f1-3d0f-20 is right as he marked it; the fault was 5a's wording.
- A player named since his last reading on a split has left it (R-511); 5a's running spell ends there.
- A held split ends at the merge or when the name takes its players, whichever is first; the second is the
  name's to mend, not `_over`'s.
- 5b's two faults of the judgement (six and seven readings in 82 games) are not mended this step; they are kept
  for the round's close and wait on his answer to read 1's question.
- The 177 gone and 179 new plays of 5a are not read; 5a' replaces it and its lists are the ones read.

**For WRONG-TURNS, one line (mine):** "9 Dec 2026. Step 5a specified a held split by 'his running spell, counted
as `attempts` counts a spell' (Fable Analysis 31, read 1), which joins across twenty seconds whatever the player
did in them. Measured: one passing row failed (HC v cope f1-3d0f-20): HC's Prot, back with his main team and
named for fourteen seconds, was put back on the split he had left. The rule: when a clause borrows a count from
the engine, say what the count was built to join across, and check the borrowed use against the ruling on
leaving (R-511) before it goes to a builder; my own scratch measure read records only and could not see it."
