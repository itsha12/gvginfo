# Denning's hypotheses H6 to H9 and H12, tested on their direct results (2026-12-04)

Fable Analysis 13 has read all five and asked for re-runs of H7 and H8 on his exact picture; this page is amended when they are in.

Read only, on stored batch 18 data (the 1,007 counted matches, batch 18's plays file with its numbers, split, push and flag
plays and their energy readings, main's engine code, the held-out price series of calibration 970818d5); nothing was fitted and
nothing run on GitHub. Hypotheses worded by Fable Analysis 12 from his marks on the first ten situations (R-1040); measured by
Opus Builder C1 (R-1039). Fable Analysis has not yet read these results (its session was closed when they were sent); they wait
for that read before he sees them. Scripts and raw outputs, with ten random cases a side (link and time), are kept beside the
session notes (`hypotheses-kit/`, files `c1_*`), not in the repository. Each hypothesis is set out in paraphrase.

Common rules as in `hypotheses-1.md`: every figure gives its cases (and matches where it matters); ranges are 90%, from drawing
whole matches again; the no-information check shuffles the label inside the cells held alike (200 shuffles); cases with under
90 s of the match left are kept apart. Fight state = the deaths model's reading in the win-model table (enemy less own expected
deaths), in thirds of the cases of each test. A verdict is a reading of the data, not advice.

| hypothesis | verdict |
|---|---|
| H12. A player killed while on death penalty is killed again sooner, and the 20 s price undersells that kill | holds |
| H6. A numbers edge at the main fight gives kills only if it lasts and their monks are pressed | leans (their monks pressed holds; the length that can be foreseen adds little) |
| H7. A main group three or more down because its own players are split dies if it stays; falling back costs nothing | no difference on deaths; falling back costs both teams' flags (wider pools point against it) |
| H8. A split that has hit nothing for 10 s, with the main group two down, is better called back | no difference |
| H9. Holding the stand and up on players as their runner sets off: push out to kill him | no difference against staying; against sending our own runner, a trade of their flag for ours |

## H6. A numbers edge gives kills only if it lasts and their monks are pressed

Hypothesis: when up one or more at the main fight, the edge turns into kills only if it lasts and the other team's backline
monks are pressed (low on energy, or on death penalty). **Verdict: leans.**

Count: batch 18's numbers plays, the side up, after a wipe left out: 5,661 edges in 992 matches, 5,119 with 90 s or more left
(979 matches). How long it lasts = the edge's own clock, from when it arose to when it ended. Their monks' energy = the play's
energy reading at its told second (the backline monks of the other team in that fight; 4,649 read), in thirds: under 52.5, 52.5
to 62, over 62 on the 0 to 72 scale. Their monks' death penalty = the mean morale of their backline monks at the told second
(the replay's morale records). Kills = the other team's deaths, own deaths = the team up's, from the told second. Held alike:
fight state thirds, own alive two or more more than theirs and theirs alive, the minute in fives, and the edge's source (kills,
players split elsewhere, a runner away, players on the way).

| edge lasted | cases (matches) | kills to 30 s after it ends | own deaths |
|---|---|---|---|
| under 20 s | 1,162 (570) | 0.36 | 0.22 |
| 20 to 60 s | 2,614 (798) | 0.86 | 0.28 |
| over 60 s | 1,343 (757) | 3.52 | 0.33 |

The length as it happened is circular: kills lengthen an edge, and a long edge has a longer window. So the tests use a fixed
window (the 60 s from the told second, the same on both sides), and the length a team could see coming: for edges from kills,
how far off their base res is.

| comparison, held alike, 60 s window | cases | kills | own deaths | no information on kills |
|---|---|---|---|---|
| their monks' energy low third less high third | 1,539 v 1,507 | +0.50 (+0.38 to +0.62) | 0.00 | ±0.13 |
| their monks' mean death penalty below -15 less 0 or boosted | 271 v 2,688 | +0.59 (+0.36 to +0.80) | -0.05 | -0.23 to +0.21 |
| lasted over 60 s and monks pressed, less lasted over 60 s and not pressed | 534 v 649 | +0.45 (+0.26 to +0.64) | -0.01 | ±0.20 |
| from kills: their base res 20 to 60 s off, less under 20 s | 740 v 278 | +0.30 (+0.11 to +0.54) | -0.02 | ±0.23 |
| from kills: their base res over 60 s off, less under 20 s | 779 v 275 | +0.10 (-0.13 to +0.32) | 0.00 | ±0.22 |
| from kills: base res 20 s or more off and monks pressed, less base res under 20 s and not pressed | 770 v 131 | +0.47 (+0.02 to +0.83) | +0.08 | ±0.42 |
| from kills: base res 20 s or more off, not pressed, less under 20 s, not pressed | 643 v 133 | +0.06 (-0.34 to +0.35) | +0.05 | ±0.27 |

- Pressed monks (either reading) give about half a kill more in the minute, with the fight held; that half holds.
- The length that can be seen at the told second adds little on its own (a quarter of a kill at most) and nothing when their
  monks are fresh.
- Own deaths do not differ in any comparison.
- Not checked: pressed monks partly mean a fight already going the other way (the fight state is held only in thirds); a ready
  res on their side is not in the test; the length of an edge not from kills (a runner coming back) is not read.

## H7. A main group several down because its own players are split: fall back or stay

Hypothesis: a main group three or more down because its own players are on a split dies if it stays in reach; falling back
costs nothing. **Verdict: no difference on deaths in his spot; falling back costs both teams' flags. In the wider pools
falling back comes with more deaths, not fewer.**

Count: numbers plays on the side down, from players split elsewhere: 2,812 in 738 matches. The gap = theirs less own at the
main fight at the told second. The call is the play's own, read 20 s in (R-556): falls back = retreat down the ladder or fall
out; stays = stay; pushes and splits apart. Main-group deaths = own deaths of players not on an own split play live at the told
second (1,719 of the 2,812 have one; the rest are down by players elsewhere, kept in). What the split takes = its NPC kills and
kills; own and their flag in = a cap within 90 s. Held alike: fight state thirds, the gap, own main group size, the minute.

| gap, call | cases (matches) | main-group deaths in 90 s | split deaths | kills | split's NPCs | own flag in, % | their flag in, % |
|---|---|---|---|---|---|---|---|
| three or more: falls back | 110 (95) | 1.21 | 0.21 | 0.46 | 1.92 | 41 | 39 |
| three or more: stays | 67 (59) | 0.81 | 0.49 | 0.58 | 1.06 | 63 | 72 |
| two: falls back | 288 (224) | 1.24 | 0.29 | 0.35 | 1.33 | 42 | 52 |
| two: stays | 183 (146) | 0.47 | 0.23 | 0.73 | 0.76 | 58 | 62 |

Falls back less stays, held alike:

| gap | main-group deaths in 90 s | the same, 20 to 110 s (after the call) | kills | own flag in, points | their flag in, points |
|---|---|---|---|---|---|
| three or more (56 v 51) | +0.20 (-0.48 to +0.84) | +0.16 | +0.02 | -30 (-50 to -15) | -34 (-51 to -19) |
| two (259 v 169) | +0.69 (+0.42 to +1.01); no information ±0.35 | +0.54 (+0.31 to +0.82) | -0.23 | -21 (-30 to -9) | -14 (-23 to -3) |
| one (757 v 819) | +0.48 (+0.39 to +0.67); no information ±0.13 | +0.46 | -0.17 | -15 | -14 |

- In his spot the main group does not die more for staying; it runs its flag more, and so do the other team.
- Two or one down, a group that falls back loses more players, also counted only after the call and also where nobody died in
  the first 20 s (two down +0.30, +0.01 to +0.54); its split takes a little more (+0.76 NPCs two down).
- Inside one match, where the same team made both calls: falls back 0.95 main-group deaths against stays 0.59 (three or more,
  11 team-matches); 0.85 against 0.34 (two down, 34).
- Selection: "retreat down the ladder" is read from where the main team stands 20 s in, so a team driven back reads as falling
  back; that cannot be told apart here.

## H8. A split that has hit nothing is better called back

Hypothesis: a split of ours that has been out 30 s or more and has hit nothing in the last 10 s, while the main group is two
down, is better called back. **Verdict: no difference.**

Count: own splits (the split plays of the attacking side, grouped by split: 3,609). Hit nothing = no damage by any of its players
on a player, an NPC or the Lord in the last 10 s (the replay's damage records). Two down = an own numbers play on the side down
live at that second, its gap two or more. The spot = the first such second of each split, 30 s or more after it was told: 409
in 286 matches. Called back = the split ends within 30 s with none of its players dying out there (145); left out = still out
30 s on (263). Results over the 90 s from the spot. Held alike: fight state thirds, the gap, the split's size, the minute.

| at the spot | cases (matches) | split's NPCs in 90 s | split players' deaths | main-group deaths | own flag in, % | their flag in, % |
|---|---|---|---|---|---|---|
| called back | 121 (95) | 0.00 | 0.57 | 0.89 | 50 | 54 |
| left out | 238 (187) | 0.17 | 0.54 | 0.71 | 48 | 45 |

Called back less left out, held alike (102 v 200): main-group deaths +0.01 (-0.34 to +0.31); split players' deaths +0.04; kills
-0.05; own flag in -2 points; their flag in +11 (-4 to +21; no information ±11); the split's NPCs -0.11 (-0.21 to -0.05).

- Calling an idle split back saves no deaths in the main group and brings no flag in; leaving it out takes a little more.
- Inside one match (30 team-matches, different splits): called back 0.38 main-group deaths, left out 0.73, not held alike.
- Not checked: "hit nothing" is damage only (a split that hexes or holds defenders reads as idle); a split may be called back
  because it is about to be caught.

## H9. Holding the stand and up on players, their runner setting off: push him, stay, or run our own

Hypothesis: holding the stand and up on players as their runner picks up, the main group should push out to kill him. **Verdict:
no difference against staying at the stand; against sending our own runner it trades their flag for ours.**

Count: flag decisions (the "an enemy player leaves to run a flag; own team holds the stand" records) with own alive more than
theirs; their run = their first flag run leaving its base from 10 s before to 60 s after: 629 spots in 380 matches (247 more had
no run in that window). Pushes the runner = a push on the flagger by the main group, from 5 s before the decision to 30 s after
the run leaves, or the decision's own push on their flagger; sends a runner = one or more of ours run and no such push; stays =
no runner and the rest at the stand; the rest (into their base, on their side, falling back) apart. Held alike: fight state
thirds, how many up (one, two or more), the minute.

| call | cases (matches) | their flag in, % | their runner dead on the run, % | kills in 90 s | own deaths | own flag in in 90 s, % |
|---|---|---|---|---|---|---|
| pushes the runner | 74 (66) | 74 | 12 | 1.36 | 0.26 | 36 |
| stays at the stand | 63 (53) | 81 | 10 | 1.08 | 0.14 | 21 |
| sends a runner | 263 (190) | 83 | 6 | 0.98 | 0.24 | 54 |

| comparison, held alike | their flag in, points | their runner dead, points | kills | own flag in, points |
|---|---|---|---|---|
| pushes less stays (62 v 57) | -3 (-16 to +11) | +2 (-9 to +12) | +0.09 | +20 (+4 to +39) |
| pushes less sends a runner (74 v 241) | -7 (-19 to +1) | +6 (-1 to +12) | +0.31 (-0.07 to +0.71) | -15 (-27 to -4) |
| check, their run leaving within 20 s: pushes less sends a runner (39 v 115) | -23 (-37 to -6) | +17 (+4 to +27) | +0.62 | -25 (-39 to -6) |

- Against a runner just leaving, the push stops their flag about as often as sending our own runner gets ours in.
- Split by their runner's morale and by our own monks' energy: too few in each cell to read once held (the push cells hold 10
  to 51 cases). In the raw rows a runner on death penalty died against a push in 3 of 23 runs, against 6 of 51 at 0 or boosted.
- Selection: a team that pushes the flagger may already have players out on that side.

## H12. Killing a player already on death penalty

Hypothesis (his answer to the target question): a player killed while already on death penalty is killed again sooner, so the
kill is worth more than its first price shows; read the price 3 minutes on, not 20 s on. **Verdict: holds.**

Count: every death, with the player's morale before it and the second he is up again: 16,876 deaths in 1,006 matches; 8,550 with
3 minutes or more left. Held alike: his team's fight state thirds, the minute, a backline monk or not, his team's deaths in the
30 s to it. The price: the dying team's steady price 10 s before less 20 s after, and less 3 minutes after, single deaths only
(no other death of his team within 10 s), held on the price before (20-point bands), the minute and monk or not.

| morale before the death | deaths (matches) | died again within 3 min, % | his deaths in 3 min | median s to his next death | team mates' deaths in 3 min |
|---|---|---|---|---|---|
| 0 or boosted | 5,607 (907) | 27.9 | 0.34 | 218 | 2.80 |
| -1 to -15 | 1,877 (666) | 38.6 | 0.48 | 186 | 3.21 |
| -16 to -30 | 682 (359) | 44.9 | 0.56 | 173 | 3.30 |
| below -30 | 384 (182) | 43.5 | 0.57 | 161 | 3.82 |

| each band less 0 or boosted, held alike | his deaths in 3 min | from when he is up | team mates' deaths in 3 min | price fall at 20 s | price fall at 3 min |
|---|---|---|---|---|---|
| -1 to -15 | +0.17 (+0.15 to +0.20) | +0.22 | +0.50 | +1.14 (+0.73 to +1.55) | +2.03 (+1.04 to +2.89) |
| -16 to -30 | +0.28 (+0.22 to +0.33) | +0.34 | +0.82 | +0.65 (+0.01 to +1.20) | +1.73 (+0.09 to +2.93) |
| below -30 | +0.31 (+0.21 to +0.39) | +0.37 | +1.42 | +0.66 (-0.04 to +1.30) | +2.45 (+0.91 to +4.13) |

No information: ±0.05 on his deaths; about ±0.5 on the fall at 20 s and ±1.2 at 3 minutes.

- He dies again sooner and more often, and so do his team mates.
- Raw, a kill on heavy death penalty moves the price less (+1.7 against +3.7 at 20 s) because it comes where the price is
  already low. With the price before held, it costs the dying team more, and more by 3 minutes than at 20 s: the 20 s price
  undersells it.
- His own case, a damage dealer at -16 or worse against a fresh backline monk (517 v 1,052 single deaths), held on the price
  band and the minute: fall at 20 s +0.20 (-0.58 to +0.98), at 3 minutes +1.24 (-0.04 to +2.68); his deaths in 3 minutes +0.21
  (+0.13 to +0.29); team mates' +0.46. The damage dealer on death penalty is at least as dear a kill by 3 minutes.
- Not checked: at mid price only (20 to 80 before) the 3-minute ranges cross zero; a team with a player on death penalty is
  partly a losing team, held only through the fight state and the price band.
