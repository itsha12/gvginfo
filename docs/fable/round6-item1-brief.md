# Round 6, item 1: fights by who is fighting whom (builder specification)

Fable Analysis 28, 8 December 2026. For `docs/fable/round6-item1-brief.md`. The list is `docs/fable/round6-list.md`.
Written against main fd624878 and `r5-fights` e6d7c6ed. Section 6 gives what can run beside it and who builds what.

## 1. What this is for

Every later item counts the players in a fight, so the fights come first. Denning read two rows on the new grouping
and said it was right in both (Men v RACK 15:20, Men v hold 10:40): numbers are counted where players are fighting
each other. His rulings the build stands on: R-350 (12 s to count), R-464 (joining and leaving are read from
movement), R-488 (one fight at a time, or none), R-579 (away for less than 12 s has not left), R-1092, R-1093
(two groups are two teams until they merge; a split is a split while it hits nothing).

The part of a report it corrects: the numbers in every fight, and so the numbers plays, the split and its answer.
Nothing is switched in this item. It ends at a hand-in.

## 2. Where to start

- New branch `r6-fights` from main, with `r5-fights` merged in (it merges into main with no conflict; it was cut from
  `engine-round-4` 369bcc46, 129 commits behind). Files: `tools/replay_analysis/moments.py` and `common.py` only, and
  ENGINE_NOTES section 12. `common.py` belongs to this builder for the round: no other job edits it.
- The switch stays `common.FIGHT_BUILD` (`GVG_FIGHT_BUILD=1`), off by default. With it off the engine must read
  exactly as main does: prove it with `tools/golden/compare.py` on the development set before anything else.
- Read first: `Moments._followed`, `_acts_raw`, `_groups_by_acts` on the branch; ENGINE_NOTES 12; and in the old
  notes folder (`side-session-notes/local_ff49063f-5259-4e32-9104-6d09307c1b6c/`) `r5-9.md` from "Batch 4" down,
  `fa27-r5-9-answer.md` (what a hand-in must show, items 1 to 6) and the scripts in `r5-9/` (`stats.py`, `summ2.py`,
  `extra.py`, `dump.py`, `seq.py`, `drop.py`): reuse them, outside the repository.
- Python 3.14 (`py -3.14`), `PYTHONUTF8=1`. No full run in a chat: the development set only (82 matches), in rounds
  with a timeout. No new `.py` file in `tools/replay_analysis/`.

## 3. The three mends

No new constant in any of them. The distances and times are the ones in `common.py` already (FIGHT_HOLD, FIGHT_HOLD_S,
FIGHT_ACT, FIGHT_CLOSE, FIGHT_LINK, CAST_R, JOIN_S, TURN_CLOSE, TURN_S). If a mend seems to need a new one, stop and
say so (R-465).

### (i) A stand-off does not end a fight

**The fault.** In `_followed.out_of`, an enemy holds a player in a fight only while that enemy is himself in a raw
fight (`fighting(y)`, batch 4's narrowing). So when nobody acts for 12 s the whole fight lapses and a new one starts
when the acts resume: 66,512 player-seconds on the development set, 22,382 of them backline monks. The narrowing was
made for another job, the far pair (Book v Crew 16:12, Men v NwAy 13:09: a Dervish and an 8 Monk at a pit held in the
stand fight across the map). One test was answering two questions.

**The mend, in two steps.**

Step A (build it). Take the two questions apart.
- *Is the fight still going.* Quiet ends nobody's membership. A player of a followed fight is held by the enemy
  players who hold that fight's label, within FIGHT_HOLD or acting on him, whether or not anyone is in a raw fight
  that second. The team-mate hold stays as it is (within FIGHT_HOLD of an engaged team mate). `fighting(y)` goes.
- *Has the fight come apart.* Rule 1 of `_followed` divides a fight only on its raw parts. Add the division by
  standing: when the players of one followed fight fall into two parts, no player of one holding any player of the
  other (the same hold as above, both ways), for JOIN_S, dated from the second they parted, with breaks shorter
  than JOIN_S not counted (`held`, as rules 1 and 2 use it), the fight divides. A part with both teams goes on as a
  fight of its own. A part of one team holds no label and is that team's group apart (mend iii).
- A fight ends when one of its teams has no living player in it, or when a division leaves it with one team.

This is R-1093 said of a fight ("two different teams until they properly merge") and R-464 (leaving is the walk
away). It must give the far pair their own fight: Book v Crew 16:12 a 6 v 6 at the stand about 1,500 across, with
Crew's Dervish and Book's 8 Monk a 1 v 1 at Book's pit; Men v NwAy 13:09 and 13:32 the same, the 6 v 5 kept.
*Decided by Claude, his to overrule:* such a pair is a fight of its own though neither acts on the other (the old
reading had it so; R-1093, a split is a split while it hits nothing).

Step B (count it, do not build it). Step A cannot hold two teams that back off beyond FIGHT_HOLD of each other and
then fight again: of the 66,512, 24,052 were 2,100 to 3,000 from the fight's nearest enemy and 9,358 beyond 3,000.
After step A, count on the development set every fight that ends by its teams drawing apart and whose players are
in a fight with each other again later: how many, the seconds between, how far apart the teams stood at the widest,
and whether a flag ran, a player died or a group left for a base in between. Twenty at random, each with its replay
link and the time. That goes to Fable Analysis 28, who decides or puts it to Denning. Until then such a stretch
reads as two teams in no fight, and a new fight when they meet.

### (ii) A defender who gives ground in front of a split stays its answer

**The fault.** A defender who backs off beyond FIGHT_HOLD of a split for 12 s leaves its fight, though the split is
coming on after him. R-1092 and R-1093: the answer is "the defenders fighting it, or giving ground in front of it
while it follows them".

**The mend.** First see what step A does by itself: with quiet no longer ending membership, a defender who gives
ground inside FIGHT_HOLD stays. Then, only if the test below still fails: a player beyond FIGHT_HOLD of his fight's
enemies has not walked away while an enemy player of that fight is making for him, or he for them, by the measure
R-508 already built for the turn (`TURN_CLOSE` over `TURN_S`), used as it is. He has left when he goes to another
fight, or draws off with nobody of the fight coming after him, for JOIN_S.

Who is the answer and who is only in reach is item 2, not this item. Here the question is only membership.

### (iii) A group apart that hits nobody stays a unit of its own

**The fault to rule out.** A team's group that is away from its other players and acts on nobody must come out of
`fights(t)` as one group, the same players all through: not folded into another of its team's groups, not held in a
fight it has walked out of, and not missing. `_groups_by_acts` already returns each team's rest by FIGHT_LINK;
check that it holds through the test below, second by second.

If the group is there in `fights(t)` but `split_plays` or `main_team` does not see it, write that down with the
seconds. Do not mend it there: that is item 2.

### The test for the three together: situation 6

Crew v hook, Isle of Solitude, https://gvg.report/report/fae27012-dd9a-5d52-a821-89a22a89d957#map
(Denning's account is in the review key, situation 6; his sentence: "I see a split of 4 for crew and mainteam is at
the front door").
- 4:25 to 4:34: the field fight.
- 4:34 to 5:06: Crew's four (Fire Ele, Air Ele, Ritualist, 8 Monk) hit nobody. From 4:40, when Crew's Prot and 7
  Monk leave them for the front, the four are one unit of four at every second, and hook's players in front of
  them are read as facing those four, not Crew's front group.
- 5:06: the four's first hit on an NPC. They stay one unit of four to about 7:05.
- About 7:10: Crew's two groups in one fight again in hook's base (the merge is item 2's to date; here, say what
  second the fights become one).
Give the groups at every second second from 4:20 to 7:20, old and new, with the distances between the four and each
hook player: this also shows whether mend (ii)'s second part is needed. Do not tune to it (R-465): if the reading
needs a change that only this game asks for, stop and say so.

## 4. Then his 323 marked rows

`tools/golden/review.py score <plays> --key <main>/data/model/review_key.json`, on the development set, switch off
and switch on.

Switch off must be 323 pass, 0 fail. The narrowed build failed 15 with the switch on (`r5-9.md`, "The 15 Classic
fails"). For every row that fails or reads differently with the mends in, give: the row id, the game, the replay
link, the time, what the old reading says, what the new reading says, his mark in his words, and which mend or
which step of `_followed` makes the difference. Three are known beforehand:
- Men v RACK 15:20 (f1-45cf-32) and Men v hold 10:40 (f1-572c-37): he has said the new reading is right in both.
  They will differ from the key as it stands. Say so; the key is changed on main by the co-ordinator, in his words.
- 옷옷옷옷 v hdm 9:00 (f1-5317-13): the row he withdrew for the clock (R-527). Report it; nothing is built for it.
No row is answered by a new rule or a number moved (R-465). A row the mends do not explain is reported, not fixed.

## 5. The hand-in (to the co-ordinator; the rows go on to Fable Analysis 28)

One file in the notes folder, with scripts and dumps beside it:
1. Switch off: `compare.py` against main's development plays, nothing differing.
2. The count, old against new, the same measures as `r5-9.md`'s batch 4 table: strict two-fights seconds; groups
   over 4,000 and over 5,000 across; membership and numbers changes a match-minute and the median seconds numbers
   hold; backline monk seconds in no fight while his team fights, in the four distance bands; casting on nobody in
   reach; players in two fights (must be 0); the 66,512 again (what step A gets back, by band).
3. Step B's count and its twenty.
4. Situation 6, section 3's table.
5. The far pairs (Book v Crew 16:12, Men v NwAy 13:09 and 13:32) and FA27's test seconds again (`r5-9/
   test_seconds_old_b.md`: Crew v hook, hdm v Men 0:20 to 0:34, 3:56 to 4:24, 5:46, 5:53, the four trimmed seconds).
6. The score, and every row that differs, as section 4 asks.
7. `compare.py` old against new: plays the same, changed, gone, new, by kind; and how far the stored records that
   read `Moments.fights` move (`situation.groups_at`, `killrate`, `decisions`, `statemoments`): counts only.
8. `jobs.selfcheck` (R-488), old and new.
9. The twenty longest stretches over 4,000 across, with links.
10. "Decided by Claude", every choice made on the way.
ENGINE_NOTES 12 is brought up to date on the branch in the same session. No play is used downstream and nothing is
switched until Denning says the kind is ready (R-496, R-494); the switch goes on, if it does, at the round's trial.

## 6. What can run beside it, and who builds what

| Job | Files | Builder | When |
|---|---|---|---|
| Item 1, this brief | `moments.py`, `common.py`, ENGINE_NOTES 12 | Fable builder | now |
| Item 2b, first step: the count of `hallmap.walk`'s cover | none (a scratch script outside the repository) | Opus | now |
| Item 3: the kill expected at the team's own state | `killrate.py`, ENGINE_NOTES 50 | Opus | now |
| Item 4: gaining on flags, the chains, the flag each second | `flagstate.py`, `decisions.py`, ENGINE_NOTES 49 and 51 | Opus | now |
| Item 5: the design | none (a document from Fable Analysis 28) | Fable Analysis 28 | now |
| Item 2: which groups are which; then 2b's storing | `moments.py`, `facts.py`, `facts3.py`, `tested.py` (`r5-main-team`) | Fable builder | after item 1's hand-in is read |
| Item 3b: numbers from kills and held in base as events | `killrate.py` or `execution.py` | Opus | after item 3, and after item 1 is read |

Only one Fable builder is needed at a time: item 1, then item 2. Items 3 and 4 and the count go to Opus builders,
each on a branch of its own from main, joined at the round's end. None of them touches `moments.py`, `common.py` or
`cases.py` (the export-fix job has `cases.py` 195): a constant a job needs stays in its own module, and anything it
wants from another file is said to the co-ordinator, not built (R-900). Items 3 and 4 read `Moments.fights` through
`situation.groups_at`, so their figures are made again once the switch is settled; their code does not change.

**Item 2b, first step (Opus, read only; R-707).** For every hall in the stored matches: does `hallmap.walk(p, q)`
give a walked distance between two players' places, for what share of sampled pairs (a hundred seconds a match, each
split-sized pair across the two bases and the stand), and where it does not, why (no map, a teleporter, a gap in
the walkable ground). Beside it, the walked against the straight-line distance where both exist. Check on Crew v
hook fae27012 at 5:06: the four to the nearest hook players, about 2,300 to 2,700 straight-line. A table by hall.

**Item 3 (Opus).** In `killrate.py`'s record, on each side of each fight, two more stored fields and nothing else:
the team's strength gap before the match (`strength.py`'s time-ordered reading, the same figure for the whole
match, read and not refitted), and the death penalty of each of its backline monks in the fight at that second.
A field that cannot be read says why (R-460). No play reads them. Then, in a scratch script outside the
repository, the monk ratio table made again from the development record three ways: as now by "kills ahead"; by the
strength gap alone; by the monks' death penalty alone; and the two together where the cells hold enough seconds.
The cuts of strength and of death penalty are the table's, not the engine's: show the counts under each so thin
cells are seen, and quote none of them as a finding. No win chance anywhere. To Fable Analysis 28.

**Item 4 (Opus).** Stored facts, judged by nothing. `flagstate.flag_at` already gives each flag's place, its
carrier and the stand's owner. Add: (a) for every second a flag is carried towards the stand, the carrier's
running seconds to the stand, and when both teams' flags are out, the difference (R-1081: who is gaining on flags),
with the same reading `decisions.py` takes at a window's start and end so the two cannot disagree; (b) each flag's
state in four words, at home, carried, in hand at the stand, on the ground, and whether the stand is capped and by
whom; (c) at every capture, the link of the chain it is and the lead then (R-1081's chain, as `decisions.py` reads
it). Checks, each with the seconds read out: Men v HC 9:49; Crew v hook fae27012 3:45; hdm v Men's chain calls; One
v ohno 1036f735 0:52 to 5:08 (corrected 8 Dec: One's flag in hand at the stand from 0:32 to 0:52 with nothing capped, then put down and back at One's spawn at 0:53.6; ohno's flag lying in ohno's base, where it was put before the clock, until 4:10); SKT v Team ca9fff05
(SKT's flag put down at 0:11 about 2,800 short of the stand, back at its spawn at 0:23.5, never picked up again). Where the walked distance is missing,
say which reading of the distance was used. The plays must not differ (`compare.py`).

**Checked for this brief, and not checked.** Checked: `r5-fights` merges into main without conflict; the code of
`_followed`, `_acts_raw` and `_groups_by_acts` as it stands at e6d7c6ed; `r5-9.md`'s figures and its fifteen rows;
the rulings named. Not checked: that the mends pass situation 6 (that is the builder's test); whether the review key
already carries his word on the two rows; what `decisions.py` stores of the chain today, beyond its header; the
cover of `hallmap.walk`; the files of the export-fix job beyond the co-ordinator's list.
