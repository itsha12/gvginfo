# The next round's first two items: the brief (a spare Fable Analysis, 7 December 2026)

For the co-ordinator, and through it for the builders. Item 9 of `day-review-2026-12-07-answers.md (his words in Part A are kept on his machine; the co-ordinator gives them whole)` Part C (the
joining of players into fights, rebuilt at its root) and item 10 (who is the splitting team). Ruled as the next round's
first items (R-1084). Nothing was built: the counts below were run by scratch scripts outside the repository on a
scratch checkout of `engine-round-4` 369bcc46 (since removed). Scripts and their outputs are in `round5-count/` beside
this file (`count.py`, `mutual.py`, `look.py`, `count_out.json`, `mutual_out.json`).

## 1. Why this is first, in his words

Give any builder Part A of `day-review-2026-12-07-answers.md` whole. The lines this item answers to:

> the headline I see is that round 4 did not do what it is built for. What do we need to do to fill that gap?

> So in a "classic" 3v3 (2 damage 1 monk each side), the two damage isn't really expected to kill on either side.
> BUT, when one of the damage leaves (e.g. to run a flag like in that hook match), now it is 3v2 (still with 2 damage
> against 1 monk) and that side DOES have a kill opportunity.

> we just need to make sure the decisions that create these situations (flags, splits, etc.) are shown because a
> fundamental underpinning of most of these decisions are to get to the ratios we want in order to kill.

What follows from them: everything he ruled today about the kill to make (R-1072 to R-1085: counts in halves, the three
levels, a player advantage in the fight, the monk's energy) is read **per fight**. A three on two only exists if the
engine knows which five players are in that fight. So the report's lines "who has the kill to make, here" and "what
this run or split did to the numbers in each fight" are only as right as the joining of players into fights. Grid
rows: "Who has the job to kill, on each side of the map"; "A numbers advantage from kills"; "Splits and their answer".

## 2. How the engine joins players today (read on the branch)

`Moments.fights(t)` (`moments.py`), read by the numbers plays, the splits' defenders and round 4's state
(`situation.groups_at`):

1. Every pair of living players is asked `linked(a, b, t)`: within `FIGHT_LINK` 1,600 of each other; or within
   `FIGHT_HOLD` 2,100 having been within 1,600 in the 6 s either side; or within `FIGHT_ACT` 2,600 with one hitting or
   casting on the other in the 6 s either side.
2. The links are chained: a player joins every group that holds anyone he is linked to, and the groups he touches
   become one. Team does not matter, standing or walking does not matter.
3. One exception is cut out afterwards (R-374): a part of four or fewer, under half the group, whose players trade
   damage only with each other for 10 s either side and stand an aggro bubble clear of the rest, is its own fight.

So a group is "everybody who can be reached by stepping from player to player". Three ways it goes wrong, each seen in
his commentary games (dumps by `look.py`):

- **Players walking between two fights join them.** Crew v hook 7:41
  (https://gvg.report/report/07b6b99a-d32b-5ab2-a6a0-542a1045f980#map): one "fight" of eight against eight, 6,575
  across. There are two fights, at the stand and in the field on hook's side, and Crew's Mesmer and Prot are walking
  between them, over 2,000 from any enemy. They chain all sixteen together. Crew's 7 Monk is then never alone at the
  stand, which is his call there.
- **Two fights side by side on one lane are one group for minutes.** hdm v Men 3:59 to 5:46
  (https://gvg.report/report/0f1fd794-46cd-5fb1-a661-a7ec5f1cbadd#map): all sixteen one group at hdm's front door. At
  4:15 the group is 3,529 across: a fight at the greater stand area, another at hdm's front door, and Men's Ranger
  with hdm's Hammer B deeper still. His call at 4:15 is Men's Ranger, Hammer and 7 Monk in hdm's base; no Men split is
  recorded.
- **A link by an attack at long range joins players who are not near each other.** Crew v hook 4:36: a "5 v 4" in
  which no player is within 1,790 of an enemy.

Note for the builder, not checked further: at Crew v hook 7:24 and 8:04 the groups at that second look right in the
dump (7:24: five against four in the field on hook's side, three against four at the stand; 8:04: four against four
at the stand, three against two in the greater stand area, hook's two Eles alone at Crew's back door). The
differences recorded at those two calls (`r4-acceptance.md` section C1: C23, C25) are about a player held in a group
he has left, or going in and out of it. Trace each call to the reading it fails in before building.

## 3. The count (82 development matches, 1,536 match-minutes, every second second)

Seconds are of fights holding players of both teams (127,972 s in all; several fights can run at once).

| Measure | Seconds | Share |
|---|---|---|
| Strict: the group holds two clusters, each with both teams in it (players within an aggro bubble, 1,000), no player of one within 1,600 of the other | 2,638 | 2.1% |
| ... and the two clusters read a different kill job from the whole group | 6,064 (any two both-team clusters) | 4.7% |
| The group is more than 4,000 across | 15,626 | 12.2% |
| The group is more than 5,000 across | 6,624 | 5.2% |
| The group is more than 3,200 across (two full reaches) | 29,996 | 23.4% |
| The group holds a player with no enemy within 1,600 | 50,266 | 39.3% |
| ... two or more such players | 30,854 | 24.1% |
| The kill job changes if those players are left out | 30,512 | 23.8% (29% of the seconds a job is held) |

How to read it, honestly:
- The strict measure is a floor. It misses the 7:41 kind of second whenever a walker stands between the clusters.
- "A player with no enemy within 1,600" is a ceiling and too high: a backline monk standing behind his team in a
  normal eight on eight is one. He is in the fight by whom he heals, not by where the enemy stands.
- **The size is somewhere between 2% and about 12% of fight seconds** (the strict floor; groups over 4,000 across,
  which no single fight is). The matches differ a great deal: the median match is 1% on the strict measure, the worst
  are 7% to 12% (RJT v RACK eea5ba87, HC v cope 3d0f3fc5, Men v HC faec428a: the split-heavy games).
- **Plays that could move.** Of 5,428 plays on the development set, 761 (14%) stand within 6 s of a strict two-fights
  second that holds a player of their team: 279 of 2,445 flag plays, 174 of 1,017 split plays, 308 of 1,966 numbers
  plays. That is the floor of plays at risk, not a forecast of plays that change: a play moves only if its own count
  or job changes. On the wider measures three quarters of plays touch such a second, which says the wider measures
  cannot be used to forecast. The builder's first step is the real count: build the new groups beside the old and
  count the plays whose numbers, job or existence differ.

## 4. Item 9: the build spec (an Opus builder, a branch from `engine-round-4`; lane: Reading)

**The aim, in GvG terms.** A fight is players of the two teams acting on each other in one place. A player is in the
fight he is fighting in: one fight at a time (ENGINE_NOTES 12), and a player walking from one to another is in
neither (R-488: "just like moving to position and essentially providing no output except for changing their
position"). Two fights a walk apart are two fights even when players walk between them.

**The root to rebuild (R-465: no new rule to answer one row).** The fault is step 2 above: membership by a chain of
nearness. The engine already holds the right idea in three places, each as a patch after the chain:
- `engaged_in` and `visits` (R-464, R-350): a player has joined when he stands an aggro bubble from someone in the
  fight or acts in it, and has left when he walks away; used for the numbers, not for the groups.
- the side-fight cut (R-374): who trades damage with whom decides the fight; used only for parts of four or fewer.
- `moving` (R-488): a player in transit is in no fight; used only by one reading.
The rebuild makes these the way a group is formed, for every group and every size, in place of chain first and
exceptions after. In outline (the builder settles the mechanics and lists every cut-off under "Decided by Claude"):
1. Who is fighting whom over a short window: attacks and hostile casts between the teams; heals and prots inside a
   team. A monk belongs where he stands with the players he heals (review key s1-21, NwAy v Men 11:50: a monk healing
   across from the main fight is not on the split, so a heal alone must not pull him or the two fights together).
2. Standing players who are not acting belong to the fight they stand in (within an aggro bubble of its players), so
   a caster between casts does not drop out.
3. A player in transit (moving, not acting, not within a bubble of a fight for the joining time) is in no fight until
   he has joined (R-464, R-350's 12 s).
4. Nearness alone never joins two sets of players who do not act on each other.
5. Teleporters as now (R-575). A group still has one place, by where most of its players stand.
Existing thresholds are reused where they have a ruling behind them; no new constant is added to pass a test call.

**What must not change in this item.** The kill ratio's lines and counts (item 11 does those once, after his rulings
R-1072 to R-1085); who is the main team (R-335, `main_team`, unless a group it reads changes under it, which is
counted and reported); who is the splitting team (item 10).

**Steps.**
1. Trace: for each test call below, name the reading it fails in today (`fights`, `linked`, the numbers record,
   `attempts`, `situation`).
2. Build the new grouping beside the old (a switch, as the fifth round's `FIT_BUILD`), so both can be read in one run.
3. Count on the development set, old against new: fight seconds by size of group, groups over 4,000 across, the
   strict two-fights seconds (rerun `round5-count/count.py`: both should fall close to nothing), plays whose numbers
   or job differ, plays gone and new, by family. Hand that count in **before** switching anything over.
4. Switch over; `situation.py` and `statemoments.py` read the new groups with no change of their own.
5. Checks, in this order: the development set; `tools/golden/review.py score` with main's review key
   (`--key <main>/data/model/review_key.json`); the Classic rows (a failing Classic row is fixed before anything
   else, R-494); `tools/golden/compare.py` against the run before, with every key that moved named in the notes; the
   acceptance script on his 79 calls in its strict form (same kind and same players, the rate at seconds he did not
   call beside it). A group that cannot be read fails loudly (R-460).
6. Every marked row that moves is listed with its replay link and time, old words and new, and shown to him once
   (R-903); none is re-marked in the chat.
7. ENGINE_NOTES section 12 rewritten in the same session; SPEC and METHODS replaced in place. No `.py` added to
   `tools/replay_analysis/`.

**The tests.** His calls, with replay and time (his words for each are in `fa24-commentary-extract.md` in the notes
folder of the session that extracted them and in `r4-acceptance.md`; read them there, do not paraphrase from here):
- Crew v hook, https://gvg.report/report/07b6b99a-d32b-5ab2-a6a0-542a1045f980#map : 7:24 (hook's damage on Crew's
  lone 7 Monk at the stand), 7:41 (the same, Crew's players elsewhere), 8:04; 7:10 to 7:30 (Crew's Prot elsewhere);
  8:04 to 8:20 (hook's Prot on the split, steady and not in and out).
- hdm v Men, https://gvg.report/report/0f1fd794-46cd-5fb1-a661-a7ec5f1cbadd#map : 4:15 (Men's Ranger, Hammer and 7
  Monk in hdm's base, 3:55 to 4:24); 5:53 and 3:59 to 5:46 (Men's Ranger on hdm's pit, not in the front-door fight);
  0:23 (hdm's Mes/A has left the stand fight when he sets off, not 11 s later).
- Men v HC, https://gvg.report/report/faec428a-5b92-54d1-a28c-b79c7f27cfcf#map : 8:41 to 8:48 (HC's three on Men's
  lone 7 Monk stays one stretch); 9:49 (four and four).
- Kept as they are: R-374's opening Ranger one on one; Men v Apes 2:10
  (https://gvg.report/report/149fbdc6-f703-5171-a24e-9165a20cecb6#map), his five against three, which the long-range
  link was added for; hook v hold 13:04 ("How could hold have 4 people defending and simultaneously have 8 players
  main?"); every Classic row.
- A call it has not seen: the builder holds back Men v HC's calls until the build passes the other two games, then
  scores them once. Twice on 6 and 7 December a reading was fitted to the calls in front of it (wrong turns 33 to
  35).

**Expect.** Plays will move: this is the round's point. A numbers play that existed only because two fights were
counted as one goes; a lone monk's fight appears. The trial after it is the checkpoint he marks.

## 5. Item 10: who is the splitting team

**His call.** Crew v hook 4:36 and 5:00 (same replay): "hook splits four again; Crew defends with five" and at 5:00
hook's "split falls back". The engine records Crew's five as a split from 3:35 to 6:34, because they stand at hook's
back door, and hook's four as a split of its own from 4:09.

**What is going on, in GvG terms.** hook plays a four-man split (two Eles, the hybrid Ritualist, an 8 Monk: the build
of his description today). It split at 1:44, lost a player at 3:38, and splits again at about 4:09. Crew sends five
to meet it and pushes it back toward hook's own door. `Moments.attempts` names a split by ground: players of a team
on the enemy's side, away from their main team. So when defenders push a split back across the middle, the defenders
become "the split" and the split becomes "the defence".

**The count** (`mutual.py`, development set): 474 split records, 50,652 s. In 32 of 82 matches there are 87 pairs of
split records, one of each team, that overlap by 10 s or more; in 62 of them (3,270 s, 6.5% of split seconds) the
players of one are recorded as the defenders of the other. Those 62 are the cases where the engine has both teams
splitting in one fight. The longest: hdm v Men 12:20 to 18:04
(https://gvg.report/report/368cb5d2-f517-5137-ae27-0607789747a8#map), push v True 14:26 to 17:00
(https://gvg.report/report/597fe160-569e-5180-ae19-0f1b1ce79e10#map), hdm v hook 0:40 to 3:00
(https://gvg.report/report/8bf4ffae-780e-535e-aa7b-44027b0fa6cc#map), Men v HC 8:34 to 9:54. The full list is in
`round5-count/mutual_out.json`.

**The spec.**
1. Trace Crew v hook 4:00 to 5:10 second by second: who left their main team first, toward what, and who followed.
2. The root: a split keeps who it is from when its players leave their main team (the `left` time round 4 already
   stores) until it ends; the players who go to meet it are its defenders wherever the fight then stands. Ground
   decides where a split is, not whose it is. No rule for one row: test it on all 62 pairs. For each, say which
   team left first and by how long, and where that is not clear (both leave within a few seconds: Men v HC 8:34,
   four and four at the same second) hand the cases in as a list. **Do not decide those by a rule.** They are a GvG
   question for Denning (two splits passing each other, or one split and its answer), put to him with links.
3. Tests: Crew v hook 4:36 and 5:00 read hook splitting four, Crew defending with five; every marked split row
   (set 2, set 3's situations once he has marked them, the Classic rows); R-381, R-392 and R-487's cases in
   ENGINE_NOTES 13 and 14 unchanged.
4. Same checks and hand-in as item 9. ENGINE_NOTES 14 rewritten.

## 6. Can the two run at once

- **Not as two builds.** Both are in `moments.py`, and `attempts` reads `linked`, `FIGHT_LINK` nearness and
  `main_team` to find a split's players and its defenders. A split record built on the old groups would have to be
  checked again on the new ones.
- **Yes in part.** Item 10's steps 1 and 2 (the trace and the reading of the 62 pairs: who left first) are read-only
  and can run now, beside item 9's build. Item 10's build starts from item 9's branch once item 9 has handed in its
  count.
- Item 11 (the ratio as he described it) waits for both: it should move the plays once.

## 7. Open for Denning

Nothing from this brief yet. One question will come from item 10, step 2: when players of both teams leave their
main teams at about the same second and meet, is that two splits or a split and its answer. It will be put to him
with the cases and links, not before.
