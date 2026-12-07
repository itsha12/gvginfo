# Brief: item 11, the kill to make as a measured rate (round 5, R-1084; Fable Analysis 27, 7 December 2026)

One Opus builder, Reading lane, a branch from `engine-round-4` c43cd227 (`r5-ratio`). It builds a stored record
only: **no play's job, call or result changes in this brief.** The plays that use the ratio move once, in a last
step that starts at Fable Analysis's word after the hand-in is read and item 9's groups are switched.

Give the builder, whole: Part A of `docs/fable/day-review-2026-12-07-answers.md` and his three answers of the fresh
read (the co-ordinator's words file). Rulings: R-1064, R-1072 to R-1077, R-1082, R-1083, R-1086, R-1088. Notes:
ENGINE_NOTES 49. Read against his words, not against this brief; a judgement this brief does not settle: stop and
ask.

## What it is for (the report's part and the grid's row)

Grid row "Who has the job to kill, on each side of the map". The report's line "who had a kill to make here, and
how often teams on those terms make it". His words: the ratios "aren't clean and it depends on actual players"; "2
damage can kill 1 monk if his energy is low OR if the monk's players are outnumbered"; five on three kills "MUCH
more" a player up. So the kill to make is **a rate that is measured, with a name on top**, not a yes or no line.
R-1083's three names (expected, a chance, not expected) are the label; the stored number is the usual kills a minute
on those terms. A builder who builds R-1083 as a rule has built the wrong thing (the fresh read's finding 3).

## The record: each second, each fight holding both teams, each side

1. **Bodies:** its living players in the fight.
2. **Attackers:** bodies less its weapon characters carrying a flag (R-1086, R-1072).
3. **Damage, in halves** (R-1074): a damage dealer 1; a smite monk 1 (R-698); a spear Ritualist 1; the hybrid
   Ritualist 0.5; a healing or protection Ritualist 0; a backline monk 0. A weapon character carrying is out for
   that second (R-1064, R-1077).
4. **Monks, in halves:** backline monks and healing or protection Ritualists 1 each; hybrids stored as their own
   count beside, not folded in. R-1088 (his working view) counts a hybrid as half a monk in small fights only, and
   the line for "small" is not set. Store what lets either be read.
5. **The lower backline monk's energy band** on each side (12 or under; 13 to 28; 29 to 38; 39 or over; pool 62).
6. **The player difference for its own kill:** its attackers less their bodies (R-1086). It can differ for the two
   sides of one fight.
7. **Why the numbers are what they are:** from round 4's `away` record, for each side: who is away from this fight
   and why (dead; running a flag; on a split; answering one; just resed). One class for the side: nobody away; a
   runner; a split or its answer; a death; more than one.
8. **The terms:** (its damage less their monks; their monks 1, 2, 3 or more; the player difference; their lower
   monk's band; the cause class).
9. **The usual rate on those terms:** kills a minute by teams on those terms, from the table below, with the matches
   it rests on. Read for a match from the folds that do not hold it (`cache.FOLDS`), never fitted on itself.
10. **The label:** R-1083 as ruled (`label_ruled`), and beside it the label read from the rate (`label_rate`).
    Which one a play reads is his to say (a question is with him); store both.

Where a fight cannot be read (a bar not seen whole that decides a count), it fails loudly (R-460).

## The table of rates

Measured once on the counted matches (`common.replay_ids()`), by the same record: kills a minute for each terms
cell, with matches, seconds and a range from drawing whole matches again. A cell under 30 matches is "too few" and
the record falls back in a fixed order (drop the cause; then the band; then the player difference) and says which
level it read. Builder C2's read-only count (`brief-r5-counts.md`, C2a) makes a first version of this table at the
main fight; start from its script and its definitions, and do not redefine a cut it has fixed.

## The hand-in (before any play reads it)

1. The table, whole.
2. **His examples, each as a row with its measured rate and both labels, holds or fails:**
   - two damage and one monk a side, even: not expected of either;
   - the same with one damage dealer gone to run a flag (three on two): a kill to make for the three;
   - two monks against three damage, three on two: the monks hold;
   - one monk and a damage dealer against two damage and a monk, three on two: he does not hold;
   - five damage on three monks: kills, and much more a player up;
   - four damage and three monks against five and two (a split defended by a monk): both;
   - four and three against four and three: neither, unless a player up;
   - 2.5 damage and 1.5 monks against three and one (the 4v4 builds): a chance for both;
   - six damage and two monks against five and three: both.
3. Inside one match (the same team on two sets of terms), and a no-information run (the terms shuffled inside the
   fight state): what the table shows if nothing were there.
4. Ten seconds at random for each label, with replay link and time and the record at that second.
5. The seconds a match where the two labels differ, by cell.
6. The checks: the development set; `review.py score` with main's key (323 Classic must pass; nothing may move, since
   no play reads the record yet); `compare.py` against the run before, the new keys named. ENGINE_NOTES gets a
   section for this reading in the same session. No `.py` added to `tools/replay_analysis/` unless it is the
   reading's own module; say which.

## What it must not do
- Change `common.can_kill`, `common.line`, or any play's job (that is the last step, later, once).
- Read the group at one second for a play (the fault of piece 3): the record is by the second; a play will carry
  the seconds at each level.
- Fit a cut-off to a call of his. The three commentary games are a check on fields, not a place to tune.
