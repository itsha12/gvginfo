# Fable Analysis 52, read 1: round 8's batch before step I (13 Dec)

Nothing built, nothing on GitHub, no file in the repository changed. Main at f8976b4c (the documents clean-up is
landing on it), `round-8` at 94209039. Tips confirmed with `git ls-remote`: `r9-jobs-mend` a84f486c,
`r9-jobs-mend-h2` 6b9b351e, `r9-npc` 79ef63c7, `r9-gate` d78aa1f4, `r9-hyp-mend` d3a0fab1, `r9-decisions` a12b2701.

Unlike the reads before this one, I ran the engine: read-only scripts from my scratchpad, on `r9-jobs-mend-h2`, on 17
windows of 12 development games, HC v Men, Crew v hook, HC v Team and HC v cope. Prints are in
`C:\Users\jhenr\AppData\Local\Temp\claude\s\705945557092\scratchpad\out` (it can be cleared).

**The three things that matter most:**
1. **Step I can run now, with one line changed first.** H's push mend holds. H2's branch joins with one named
   second change (section 2). All five branches merge into `round-8` with no conflict (tried locally, thrown away).
2. **Fable Analysis 47's must-show for the nine opening flag plays was wrong, not H2's build.** It forbade "stays"
   and "answers with its next flag", which are the two outcomes of the decision it asked for ("run again or not").
   What H2's build really lacks is the clock that decision is counted from. That is a known gap on nine plays in
   1,010 matches, and it goes to the flag decisions' design, not into round 8.
3. **His question on HC v cope: yes, it is only timing.** The engine's count is right every second (3 v 3). The
   names are wrong for the first half minute, because one play covers 1:58 to 3:32 with one list of names
   (section 5). Nothing new is owed beyond the one row already owed.

## 1. H's 46 moved plays, and the 20:13 point

**They hold.** I checked every moved pair against the replay: where the "flagger" stood every four seconds, when he
capped, and where and when he next picked a flag up.

**What H's change does, in GvG terms.** Before, a player counted as "going back for the flag" from 45 seconds before
his next pickup, wherever that pickup was. So a runner who had just capped, and who 30 seconds later took up a flag
lying by the stand or handed to him at his front door, was a "flagger" in the seconds after his cap, standing at the
stand. R-577 says he is not. Now he counts as going back only when the flag he takes next is at his own flag spawn.

| Moved play | What the replay shows | Holds? |
|---|---|---|
| push v True 14:30 (gone) | push's Dervish capped at 14:16 and stands on the stand until 14:48. True's Monk 4 "pushing" him is True's own flag carrier, capping at 14:34. | Yes: R-577's case. |
| NwAy v Men 0:22 (gone) | Both first flags arriving at the stand; NwAy's Dervish caps at 0:25. A 3 s play. | Yes. |
| NwAy v Men 21:46 (gone) | Men's Ritualist has just handed the flag on (21:45) and stands at the stand until 22:02. | Yes. |
| RACK v chic 19:42 (gone) | RACK's Hammer A is at the stand and takes up a flag lying in the greater stand area at 19:49. | Yes. |
| hold v Dz 6:12, hdm v Men 6:34 (gone) | A carrier in his last 2 to 5 s before capping at the stand. The old push only reached its six seconds by counting the seconds after his cap. | Yes. |
| BcS v hook 20:34 (gone) | BcS's Monk 4 walks out from his own front door to a flag lying at the stand. He is not going home. | Yes. |
| NwAy v Men 9:52 (re-cut) | Before: Men's Ritualist, himself carrying a flag, "pushes" NwAy's Dervish, who stands at the stand for 44 s. Now: NwAy's Dervish pushes Men's carrier, then the AoB Derv he hands it to. | Yes: clearly better (R-528). |
| hdm v Men 14:02 and 15:58 (new) | hdm's Dervish carrying, pushed by Men's Ritualist and AoB Derv. Before, the push ran on 20 s past his cap, took in Men's Ranger and 7 Monk at the stand, and was no play. | Yes. |
| The four "fewer pushers" | Each lost pusher was counted only in the seconds after the cap, at the stand. | Yes. |
| Team v hook 20:56 (gone) | hook's AoB Derv leaves the stand at 21:00 and meets his flag at his own front door at 21:17; Team's Mes/A and Prot follow him, a third joins, and they stay at hook's front door until 22:12, 28 s after the flag is in. | Yes, by R-530: players who stay on after the flag has gone are a split. The engine tells them as Team's split by the front door from 21:16. The 20 s walk before it is told as nothing. |
| xxx v ohno 14:28 (gone) | xxx's AoB Derv waits at his own front footmen for a flag his Mesmer is bringing out; ohno's AoB Derv is on him for 10 s. | **Doubtful.** See below. |
| TFS v 옷옷옷옷 9:04 (re-cut) | TFS's carrier is killed at 9:06; the Mes/A takes the flag up at 9:09 and dies. Now a play of **zero seconds**, 9:10 to 9:10. | The reading is right; a play of no length is a blemish. |

**Three things left, none of which holds the landing:**
- **A runner who waits to be handed the flag** (xxx v ohno 14:28) is no longer a flagger until he has it. His R-577
  answer points the same way ("he is flagger only from 5:48", the second HC's Mes/A is at his spawn). One question
  to him, section 5. Nothing waits on it.
- **"At his own flag spawn" is read as within 800 of it.** In push v True the Dervish's next flag is in his own pit,
  900 from the spawn, and fails the test. It made no difference there (he was at the stand). It could elsewhere.
- **The play of zero seconds.**
  All three go on the list for the flag decisions' design (round 9), with option 3 of H's question A.

**The 20:13 point: as built.** At 20:06 HC's Mes/A is not on his way anywhere: he is at HC's own front door and the
field in front of it from 20:00 to 20:24, and takes the flag at his spawn at 20:37. Men's Ranger is on him 20:06 to
20:16. A runner waiting at home for his flag with an enemy on him is the push at the spawn, as at 19:06. The "20:13"
is the hall's reading of when he leaves for the flag, a different clock. R-577 says "as built", and the built clock
is the 45 seconds before the pickup. **Decided: H's reading stands.**

**Whether a push play on one flag names every carrier** (H's third point): no wording is built now. It waits with
all report wording.

## 2. H2

**What the nine are.** In each, our flag was already in (or lost) before the other team's run is told. The engine
filed our flag as the answer to that run, so the play ended before it began and the match stopped.

**Its first question: is the second change allowed? No, and it is not needed.**
- H2's build gives, for the nine: our first flag in the opening row only; then a play from the second their run is
  told, reading "stays" or naming our next run. That is exactly how the engine already reads the same state when we
  set off first and our flag is in before theirs is told (the `earlier` branch refuses such a run and the play falls
  to our next run or a stay). 63 of 63 Classic flag rows pass on it.
- In GvG terms the readings are true. Crew caps a flag it had ready at 3:59 and does not run against Team's run:
  "Crew stays". Men caps at 1:25 and sends its Hammer back: Men runs again. Those are the two outcomes of "run again
  or not". My predecessor's must-show forbade both, which no build could meet.
- What is missing is the clock. R-546 counts "run again or not" from our cap. These nine are counted from their
  run (or, for Men and Crew, from their runner's set-off, 9 and 13 s before our cap). The wait is undercounted by 1 to
  16 s, and the nine are filed as answers to a run.
- The second change would start a play's clock before the play itself, for nine plays. For Men and Crew it is also
  not R-546's case: their runner was not out when the other's set off. That is a new rule to answer nine rows
  (R-465). **Not built.** It goes to the flag decisions' design.

**Its second question: the strict test, not the +5 s.**
- With +5 s, two development plays move. One (TFS v 옷옷옷옷 0:00) vanishes with no play in its place, which nobody
  has explained. An unexplained lost play does not land.
- The strict test is the fault's own definition: a run of ours that ended before theirs is told cannot be the
  answer on this play. It holds no number.
- By the clocks, all nine still read without a stop and no development play moves. H2 did not run it.

**So `r9-jobs-mend-h2` joins round 8 with this one named second change:**
- In `jobs.flag_plays`: the `new` branch tests `g["e"] > w0`. The `earlier` branch keeps `g["e"] > w0 + 5`, as it is
  on `round-8`. One line. Built on `r9-jobs-mend-h2` by step I's builder before the merge.
- **The must-show it passes** (this replaces fa47 section 8's must-show 1 and 2):
  1. The eleven trial stops all read without a stop (`one.py`).
  2. The 82 games against a run of H's tip a84f486c: **no play changed, gone or new.** Any play moving is the stop.
  3. The nine print as in H2's table (`fp.py`): our first flag in the opening row only; then a stay or our next run
     from their run's moment.
  4. 321 and 1 on main's key; Classic flag 63 of 63, opening 6 of 6.
  5. His examples as H2 printed them: R-498 (HC v Team 5:58, Team's single run, not "Team stays"), R-486 (RJT v RACK
     2:27 to 2:56), R-520 (every opening row unchanged).
- **If must-show 2 fails**, the fallback is H2's branch as it is (6b9b351e), with its two moved plays named as
  allowed. I would rather not: it is the smallest thing only if the strict line does not do what the clocks say.
- **Said in ENGINE_NOTES 16 at the join, as known gaps:** the nine are counted from their run and not from our cap
  (R-546); a flag made ready and capped within 5 s after their run is told still reads as a run in answer (NwAy v
  Men 4:27, the same shape as Men 1:25 one second the other side of the line); and the three items of section 1.

## 3. L's question, J's finding, M's prints

**L's Q1** (a runner who caps and then stands alone at the stand to the match's end; hold's Air Ele, 23:05 to
23:41): **left as built.** R-471 judges the run to its cap, and that is unchanged. The record's window measures
something else: how long the runner is away from his team. He is not back. One run in 1,273. Not a question for him.
`r9-decisions` a12b2701 joins: `decisions.py` only, the plays the same, read by nothing.

**J's finding: what the Train batch at the checkpoint does about the price. Nothing, because there is none.**
- Round 8's checkpoint is the trial. A trial fits nothing and reads the price the last kept run stored.
- A Train batch that takes games in refits everything: the deaths model, all ten held-out win models with their
  pairs and caps chosen again, the calibration, and every match's price, not only the new games'. It then moves
  LATEST, so every later trial reads the new price.
- R-1055 and R-1049 say the price is fitted once, later, and left alone until then. So **no game is taken in at
  round 8**, as fa47 already had it. Fetching goes on (R-901).
- Holding the price while taking games in is not a setting. A new game has no place in the stored held-out series,
  so it would need a price from a model fitted on the old games only, which is a new reading of the price. That
  waits for the price's own step. It is said to him in section 5, not asked.
- The gate itself is ready: `r9-gate` d78aa1f4 holds one owed row and passes.

**M's prints: nothing for the landing; three inputs for round 9.**
- *Print 1.* Of the 146 stretches where a team is divided with no split of its own, 67 are three or four at home
  answering the other team's split. 79 are left, 14 with no split of either team over them. Those 79 are the
  candidates for the kinds the record lacks. A count, not a design.
- *Print 2.* At the four seconds of HC v Men where the record and his words disagree, the raw data backs his words
  at three: Men's Monk 4 is drifting, not running, at 9:50 and runs from 10:08; nobody of Men is free at 17:00 (a
  three on three by Men's base); HC's 8 Monk never comes within 1,250 of Men's runner at 20:00. At 18:43 it backs
  the record: one HC backline monk within 3,000 of the four on four. These are read with his second commentary
  (R-1145), not put to him now.
- *Print 3.* The print the execution step is specified from (489 deaths with no monk in reach). Next read.

## 4. Step I, step K, and what round 9 starts with

**Step I (one Opus session; it changes one line and merges).**
1. On `r9-jobs-mend-h2`: the one line of section 2, with its must-show. Push; confirm with `ls-remote`.
2. Onto `round-8` 94209039, `--no-ff`, in this order: `r9-jobs-mend-h2` (it holds H's a84f486c), `r9-npc` 79ef63c7,
   `r9-gate` d78aa1f4, `r9-hyp-mend` d3a0fab1, `r9-decisions` a12b2701. All five merged clean for me.
3. Then main, last. **This one conflicts in `CLAUDE.md`**: the clean-up rewrote it on main and round 8 added one
   line. Take main's file and put round 8's line where the new layout wants it. If the clean-up has moved
   ENGINE_NOTES sections by then, round 8's 156 added lines go into the new places, none dropped.
4. Documents in the same step: ENGINE_NOTES 16 (H's paragraph is on the branch; add section 2's known gaps), 51
   (L's paragraph with its addendum, from `r9-L-decisions.md`).
5. **The 82 games:** 0 errors, 5,507 moments, nobody in two fights at once. `review.py score` with main's key
   (5bbfffc2 or later, the commit named): **321 pass, 1 fail (f1-3d0f-13)**; the gate passes and prints the one owed
   row; no "OWED ROW NOW PASSES".
6. **`compare.py` against step A's run of 94209039** (made again if its scratchpad is gone). Allowed to differ, and
   nothing else:
   - H's 46 plays, exactly the list in `r9-H-mend/moved4.txt` (10 changed, 26 gone, 10 new), and the new key
     `pushes` on every "push flagger" and "flagger pushed" play;
   - `facts.ratio.hyp` on about 3,800 plays, the stored words of H46, H12 and H31, and H31's two fields (fa49,
     section 2);
   - inside the decision record only, no play: the "after our cap" windows and `inside`; the pickup fields;
     `back_how`; a split's `stretches`, `parts_players` and `players_are`;
   - nothing from `r9-npc` or `r9-gate` in the plays.
   The builder lists every changed key path (`keys.py`). One not named here is the stop.
7. **One trial:** `trial` = "new readings", `add_batch` = no, `cards` = no, from the joined tip. Never two queued.
   It must show: 0 of 1,010 matches stopped; the key gate passing with one owed row printed in the run report.
   The digest differs by design and fails nothing. The result is read from GitHub.
8. **The readability test** on that trial's model page: a fresh session, `knowledge/model.md` alone, before and
   after.
9. **Then round 8 lands on main in one piece** (R-898), on his word of 13 December ("Round 8 can go"; R-1147), with
   f1-3d0f-13 owed. No Train batch, no marking, no wording.

**Step K, the defence print: smaller than fa47 wrote it.** His answers took away the reason for two of its four
readings (fa50, section 3), and Men v RACK no longer asks for the 8 Monk. One thing is left: HC v cope. The numbers
there are right and the names are not, because a play is cut only where the count changes, and the count did not
change when HC's Stand Mes left and its AoB Derv arrived.
- K prints two readings on the joined `round-8`, scratch copy, no branch: today's; and today's counts and cuts kept,
  with each play's names taken from the stored label over that play's own seconds, and a play cut where the
  defenders change though the count does not.
- For each: f1-3d0f-13; the other 321; every example in R-512, R-464, R-517, R-519, R-579 and R-582, whole in the
  brief (checklist 12); the fifteen cards; `compare.py`'s counts by kind of play.
- With it, for information only: Men's 8 Monk at Men v RACK 3:22 to 4:00, second by second.
- K can run beside the trial. It reads; it changes nothing.

**Round 9 starts with** (the list goes to him once, with the grid's four questions, R-913):
1. The defence on splits (R-494): K, then one Fable read, then one build. Done when f1-3d0f-13 passes, the owed
   list is empty and the key reads 322 and 0.
2. The flag made ready: option 3, the nine plays' clock, the short answers, the runner waiting for a hand-on, the
   800, the play of no length. One design, not five mends.
3. The kinds the decision record lacks, put to him once before any is built (fa47, section 4).
4. The execution step, from M's third print.
5. Taking the fetched games in, which is the price's question.

## 5. For Denning

**Answered, in his terms.**
- **HC v cope 1:58 (https://tolkano.com/match/1793739866203515 at 1:58 and at 2:20 to 2:30; our clock, and
  Tolkano's within 1 s [corrected 19 December: the ids file's 11 s is the difference in the games' lengths]). Yes, it is just timing.** The engine tells cope's split of
  three at HC's front door as one play from 1:58 to 3:32, three against three, with one list of names: Mes/A, 8
  Monk, AoB Derv. Second by second it has what you describe: HC's Stand Mes defends from 1:58 to about 2:18 and then
  goes to cope's front door (the engine lists him on HC's own split there from 2:20); the AoB Derv sets out at 2:30
  and defends from 2:32. Because one leaves as the other arrives, the count never changes, so the play is never cut,
  and its names are those who defended longest. That is why it says the AoB Derv at 1:58. It is the one row round 8
  lands owing, and it is round 9's first work.
- **Men v RACK 3:42:** your "may be acceptable" is filed; the row accepts the 8 Monk named or not.
- **Round 8:** it lands after one more trial, which needs one line changed first. No games are trained with it.

**One question. Nothing waits on it.**

**1. Is a player who is waiting to be handed the flag a flagger being pushed?**
- What it is. xxx v ohno, https://tolkano.com/match/1790011070529198, 14:28 to 14:38 on our clock (about 14:17 on
  Tolkano's). xxx's AoB Derv stands at his own front footmen, waiting for the flag his Mesmer is carrying out to
  him. ohno's AoB Derv is on him for those ten seconds. He takes the flag at 14:45 and caps at 15:03.
- What the data says. Until now the engine called him xxx's flagger from 45 seconds before he took the flag, so
  this was a push on a flagger. The mend that lands with round 8 counts a player as a flagger before he has the flag
  only when he is on his way home for a flag at his own spawn. That follows your answer on HC v Team ("he is flagger
  only from 5:48", the second HC's Mes/A is at his spawn). So this push is no longer told. It is the only play of
  its kind among the 46 that moved.
- a) Not a flagger until he has the flag. One enemy on a player standing at his own footmen is not a flag push.
- b) A flagger from when he stands waiting for it, as a runner at his spawn is.
- Recommendation: a. It is what lands. b would be built with the flag decisions in round 9.

**Said, yours to overrule.**
- No game is taken in with round 8. Taking games in refits the price of every match, and your ruling is that the
  price is fitted once, later.
- Round 9 opens with who defends a split, until HC v cope 1:58 reads as you marked it.

## 6. Decided by Claude in this read (R-899)

- H's push mend stands, the 20:13 point included: a runner waiting at home for his flag is a flagger.
- fa47 section 8's must-show 1 and 2 are replaced by section 2's. The nine read as a stay or our next run from their
  run's moment; their clock is a known gap.
- No second rule for the nine. The strict test on the `new` branch; the `earlier` branch as it was.
- `r9-jobs-mend-h2`, `r9-npc`, `r9-gate`, `r9-hyp-mend` and `r9-decisions` all join round 8.
- L's Q1 left as built.
- No Train batch and no game taken in at round 8.
- Step K is cut to two readings and scored on today's key.
- Team v hook 20:56 is a split by R-530, not asked of him.
- Proposed line for the wrong-turns list: "13 Dec 2026 | A must-show for the nine opening flag plays forbade 'stays'
  and 'answers with its next flag', the two outcomes of the decision it asked for; a builder stopped on it | written
  from the ruling's words without printing what the code tells for the same state elsewhere | A must-show is
  written as the output wanted, in the engine's own fields, after one print of a play that already has it."

## 7. Not checked

- **The strict test was not run by anyone.** That the nine read and nothing moves is read off H2's clocks. Step I's
  first act proves or stops it.
- I did not watch a replay by eye. The moved plays are read from positions every four seconds, caps and pickups.
- Why TFS v 옷옷옷옷 0:00 vanishes under +5 s: not traced. It is the reason I did not choose +5 s.
- The moved plays were run on `r9-jobs-mend-h2`. "Before" is the same code with the push reading switched back, not
  a run of `round-8`.
- The compare's allowed keys are from four hand-ins. I did not run a joined build or `keys.py`.
- The merge was tried once, locally, and thrown away. Main is moving under the clean-up; the conflict may be wider
  by the time step I merges.
- The sign of the Tolkano shift. `data/tolkano_ids.json` stores "ours less Tolkano" as 11 s for both games [corrected 19 December: that is
  the games' lengths, not the clocks]; M's
  hand-in says Tolkano is ours plus the shift. I gave our clock and said so.
- How many fetched games wait untrained: not counted.
- M's 74 KB of prints: I read the head, print 3's method and the decided list, not every table.
- No cold read of this by a second Fable session.
- **Size: this session is past 150k tokens.** A further batch goes to a fresh Fable.
