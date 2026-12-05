# Denning's hypotheses H6 to H9 and H12, tested on their direct results

## What is true today

- **H6 (a), their monks pressed: holds.** A numbers edge gives more kills when their monks are low: +0.31 kills in 60 s on the
  energy shown, +0.50 on the scaled figure, +0.49 on his single high set. It is the same with each kill counted once, and
  inside one match (1.18 against 0.92 kills). Their lowest monk and the mean of their monks give about the same.
- **H6 (b), "it lasts": cannot be read as asked.** By the second the edge is told, most of their runners are already near the
  end of their run: the three bands end 22, 10 and 10 s on. So "how long he will be away" does not separate the cases.
- **H6b, his situation 10 (up a player because their runner is away: keep everyone, or send our own runner): leans.**
  - Keeping everyone gains kills: +0.17 in 45 s.
  - The gain is larger when their monks are pressed (+0.29) than when they are fresh (+0.13). The two ranges overlap, so the
    difference between them is not shown. And the gain is not nothing when they are fresh, as he predicted.
  - It costs our flag, in about 27 points less often within 90 s (in part by construction). With their monks fresh, it also
    comes with a boost of theirs about 12 points more often.
  - "How long their runner will be away" cannot be read as asked: by the second the edge is told, most runners are near the end
    of their run (22, 10 and 10 s to go by third).
  - The energy figure is his single high set (R-1044): the energy shown, plus what a single high set would add.
- **H7, his prediction (a main group down by its own split dies if it stays): not shown.** Staying, it loses 0.2 to 0.6
  players in 90 s, on every pool.
  - With the side fixed by the first 20 s, there is no difference on the flag: it is picked up 39% of the time both ways, and
    own flag in is 54% against 55%.
  - On deaths it leans against the chosen fall back: +0.32 (+0.13 to +0.58; nothing-there ±0.27), at the edge.
  - The earlier lean to "going home for the flag" is withdrawn: that side was told by its own success.
  - The pool is two or more down. At his three or more down there are too few: 14 on the flag side.
  - Caution: deaths are counted over 90 s, not wipes, so a fall back made to avoid a wipe is not tested by this.
- **H8: too few in his picture.** There are 8 cases of his call (called back, and a flag run).
  - Called back with no run, against left out: no difference on deaths or flags.
  - An idle split left out takes almost nothing more: 0.05 NPCs and 0.02 kills in 90 s.
- **H9: holds on their flag.** A push with no runner of ours stops it 23 points more often than staying (-38 to -10;
  nothing-there ±12).
  - There is no difference on the stand held or on our next boost two minutes on, nor on kills and deaths against staying.
  - Cautions: the 20 s pool was cut after the first look; "push and a runner" is 21 cases; the push is told by position.
- **H12: holds for a first death penalty, with his deaths so far held.** That is +0.15 of his deaths in 3 minutes (+0.06 to
  +0.23; nothing-there ±0.10).
  - Heavier death penalty: too few (67 and 9 players).
  - The inside-one-match pair comparison is set aside: the pair is chosen because the second death happened.
  - The first run's +0.28 is the upper figure, and it is mostly "he has died before".

## How these were measured

Read only, on stored batch 18 data: the 1,007 counted matches; batch 18's plays file, with its numbers, split, push and flag
plays and their energy readings; main's engine code; and the held-out price series of calibration 970818d5. Nothing was fitted
and nothing run on GitHub.

The hypotheses were worded by Fable Analysis 12 from his marks on the first ten situations (R-1040) and measured by Opus
Builder C1 (R-1039). The verdicts are Fable Analysis 15's, read with Fable Analysis 13's and 14's.

Scripts and raw outputs are kept beside the session notes (`hypotheses-kit/`, files `c1_*`), not in the repository. They list
every case of a side under thirty and ten random cases otherwise, each with its link and time. Each hypothesis is set out in
paraphrase.

Common rules as in `hypotheses-1.md`:
- Every figure gives its cases, and its matches where that matters.
- Ranges are 90%, from drawing whole matches again.
- The no-information check shuffles the label inside the cells held alike (200 shuffles).
- Cases with under 90 s of the match left are kept apart.
- Fight state is the deaths model's reading in the win-model table (enemy less own expected deaths), in thirds of the cases of
  each test.
- A verdict is a reading of the data, not advice.

**Monk energy (R-1044).** He reads a monk's energy as one figure: the total counting a single high set. It is not the energy on
the set held (the figure gvg.report shows), and not the double high set that the engine's 0 to 72 scale counts.
- The engine has no reading of its own for the single high set. It is taken from the engine's figures: what gvg.report shows,
  plus what taking up a single high set would add, never less than shown.
- `energy.py` counts a single high set as holding 62 at no Energy Storage, against 72 for a double high set. So the figure is
  shown + max(scaled − shown − 10, 0).
- Every energy row below names its figure.

## H6. A numbers edge gives kills only if it lasts and their monks are pressed

**The hypothesis.** When up one or more at the main fight, the edge turns into kills only if it lasts and the other team's
backline monks are pressed (low on energy, or on death penalty).

**Verdict.**
- Their monks pressed: holds, on every energy figure.
- "It lasts": cannot be read as asked. By the second the edge is told, most of their runners are near the end of their run, so
  how long he will be away does not separate the cases (see H6b).
- H6b, his situation 10: leans.

**Count.** Batch 18's numbers plays on the side up, after a wipe left out: 5,661 edges in 992 matches, 5,119 of them with 90 s or
more left (979 matches).
- Their monks are the backline monks of the other team in that fight; 4,649 edges have their energy read.
- Their monks' death penalty is their mean morale at the told second.
- Kills are counted in a fixed window: the 60 s from the told second, the same on both sides. The length as it happened is
  circular, since kills lengthen an edge. So the length a team could see coming is used instead: for edges from kills, how far
  off their base res is.
- Held alike: fight state thirds; own alive two or more more than theirs, and theirs alive; the minute in fives; and the edge's
  source (kills, players split elsewhere, a runner away, players on the way).

| comparison, held alike, kills in the 60 s window | figure | cases | kills | own deaths | no information on kills |
|---|---|---|---|---|---|
| their monks' energy, low third (under 42.5) less high third (over 52) | single high set | 1,523 v 1,510 | +0.49 (+0.37 to +0.62) | 0.00 | -0.15 to +0.13 |
| pressed (low third, or death penalty below -15) less not | single high set | 1,662 v 2,939 | +0.46 (+0.38 to +0.55) | +0.01 | ±0.09 |
| their monks' energy, low third (under 15.3) less high third (over 24) | the set held, as shown | 1,520 v 1,505 | +0.31 (+0.19 to +0.43) | -0.01 | -0.13 to +0.11 |
| the same, their lowest monk (under 7, over 19) | the set held, as shown | 1,414 v 1,448 | +0.27 (+0.17 to +0.39) | -0.04 | ±0.12 |
| their monks' energy, low third less high third | double high set (0 to 72) | 1,539 v 1,507 | +0.50 (+0.38 to +0.62) | 0.00 | ±0.13 |
| their monks' mean death penalty below -15 less 0 or boosted | | 271 v 2,688 | +0.59 (+0.36 to +0.80) | -0.05 | -0.23 to +0.21 |
| from kills: their base res 20 to 60 s off, less under 20 s | | 740 v 278 | +0.30 (+0.11 to +0.54) | -0.02 | ±0.23 |
| from kills: their base res over 60 s off, less under 20 s | | 779 v 275 | +0.10 (-0.13 to +0.32) | 0.00 | ±0.22 |
| from kills: base res 20 s or more off, not pressed, less under 20 s, not pressed | double high set | 643 v 133 | +0.06 (-0.34 to +0.35) | +0.05 | ±0.27 |

**Pressed holds.** With the fight held, pressed monks give about half a kill more in the minute on his figure. On the energy
shown it is about a third of a kill.
- The mean of their monks and their lowest monk give about the same.
- Inside one match (657 team-matches with a pressed and a not-pressed edge, energy shown): 1.18 against 0.92 kills, +0.26 (no
  information ±0.11).
- Counting each kill once (132 of 4,826 fell in two windows) changes nothing.

**"It lasts" cannot be read as asked.** For edges from kills, the length a team could see coming at the told second adds a
quarter of a kill at most, and nothing when their monks are fresh. His picture is an edge from their runner away, and those
edges are few in the plays: R-431 merges 3,751 of the 4,424 runner-away differences into the same team's flag decision. H6b
takes them from the records instead. There, by the second the edge is told, most of their runners are near the end of their
run, so how long he will be away does not separate the cases.

Own deaths do not differ in any comparison.

Not checked:
- Pressed monks partly mean a fight already going the other way; the fight state is held only in thirds.
- A ready res on their side is not in the test.

### H6b. Up a player because their runner is away: keep everyone, or send our own runner

**His prediction.** Keeping everyone at the fight gains no kills unless their monks are pressed.

**Verdict: leans.** Keeping everyone gains kills, more when their monks are pressed, and not nothing when they are fresh. It
costs our flag. The energy figure is his single high set (R-1044), made as set out at the top of the page.

**Count.** Numbers records on the side up from their runner away, merged into the flag decision or not, with 90 s or more left:
2,186.
- Their runner is found from the flag runs. 720 have a run of theirs under way at that second. 747 had a run end in the 40 s
  before: he is on his way back, kept as a fourth band. 719 show neither and are left out.
- That leaves 1,467 spots in 607 matches. The sides, from the first 15 s: kept everyone 1,264; sent our own runner 174 (an own
  flag run leaving); pushed on their runner 29, kept apart.
- Pressed: their alive backline monks' mean on the single high set in the low third (under 45 energy), or their mean death
  penalty below -15.
- How long he will be away, as foreseeable then: how far into his run he is (under 8 s, 8 to 22 s, over 22 s since he left his
  base). The median time until his run ends is 22, 10 and 10 s, so this does not separate the cases.

Kept everyone less sent our own runner, held alike (fight state thirds, up two or more and their alive, the minute):

| cell | cases | kills in 45 s | own deaths in 45 s | own flag in within 90 s, points | a boost of theirs within 180 s, points |
|---|---|---|---|---|---|
| all | 1,257 v 172 | +0.17 (+0.09 to +0.24; no information ±0.11) | -0.01 | -27 | +7 (+1 to +11) |
| their monks pressed | 420 v 58 | +0.29 (+0.13 to +0.42; no information -0.29 to +0.21) | -0.10 | -23 | -6 |
| their monks not pressed | 835 v 114 | +0.13 (+0.04 to +0.21; no information ±0.12) | +0.03 | -30 | +12 (+6 to +18) |
| their runner on his way back | 630 v 108 | +0.20 (+0.10 to +0.30) | -0.02 | -30 | +5 |

What the figures show:
- Keeping everyone gains more kills when their monks are pressed, but not nothing when they are fresh. The two ranges overlap,
  so the difference between them is not shown.
- Its cost is our own flag: about 27 points less within 90 s (in part by construction, since nobody was sent). When their
  monks are fresh, it also comes with a boost of theirs more often.
- Kills until their runner's run ends do not differ (0.00 overall; +0.28 pressed, on 109 v 16).
- The bands of how far into his run hold too few spots on the sent-a-runner side to read.

## H7. A main group several down because its own players are split: fall back or stay

**The hypothesis.** A main group three or more down because its own players are on a split dies if it stays in reach; falling
back costs nothing.

**Verdict.**
- His prediction is not shown: staying, the group loses 0.2 to 0.6 players in 90 s, on every pool.
- With the side fixed by the first 20 s:
  - No difference on the flag.
  - On deaths it leans against the chosen fall back (+0.32, at the edge).
- The earlier lean to "going home for the flag" is withdrawn: that side was told by its own success.
- The pool is two or more down. At his three or more down there are too few (14 on the flag side).
- Caution: deaths are counted over 90 s, not wipes, so a fall back made to avoid a wipe is not tested by this.

**The first pool was wider than his picture.** It took the play's own call, read 20 s in (R-556), on 2,812 plays in 738 matches.
Falls back less stays, held alike:

| gap | main-group deaths in 90 s | own flag in, points | their flag in, points |
|---|---|---|---|
| three or more (56 v 51) | +0.20 (-0.48 to +0.84) | -30 (-50 to -15) | -34 (-51 to -19) |
| two (259 v 169) | +0.69 (+0.42 to +1.01); no information ±0.35 | -21 (-30 to -9) | -14 (-23 to -3) |

**The re-run (Fable Analysis 13's pool).** The call is told by what the team did:
- Goes home for the flag: falls back (retreat down the ladder or fall out), and a flag life of ours starts within 60 s, its
  runner not on the split.
- Falls back, no flag: the rest of the fall-backs.
- Stays.

Held alike: fight state thirds, the gap, own main group size, the minute.

Three or more down (87): goes home 14, falls back with no flag 25, stays 32.
- Raw main-group deaths in 90 s: 0.29, 1.12 and 0.56.
- This is too few on the flag side: its held cells hold 4 against 7. All 14 cases are listed in the kit.
- Four of the 14 pick the flag up within 10 s of the moment: a player was already at home.

Two down (252 in 180 matches: goes home 54, falls back with no flag 92, stays 66):

| comparison, held alike | cases | main-group deaths in 90 s | own flag in, points | their flag in, points | flag lead |
|---|---|---|---|---|---|
| goes home less stays | 42 v 49 | +0.14 (n.s.) | +13 (n.s.) | -3 | +0.55 (+0.19 to +1.05; no information ±0.45) |
| falls back, no flag, less stays | 66 v 54 | +1.00 (+0.34 to +1.58) | -34 | -27 | -0.47 |

What the figures show:
- Staying, the main group loses 0.3 to 0.6 players in 90 s. Inside one match it is 0.17 staying against 0.50 going home.
- Their main group followed in 68 to 82% of cases on every side, with no difference.
- "Falls back, no flag" holds the groups that were driven back: +0.28 deaths in the first 20 s against stays.
- "On its split" can read four to seven players beside a main group of three or four. There the engine's main group is the
  smaller half, and the count holds several split plays.

**The side fixed by the first 20 s.** This takes the success out of the side.
- A chosen fall back has a fall-back call, loses nobody of the main group in the first 20 s, and its fight state at the told
  second is not in the losing third.
- Stays are held to the same two conditions.
- Picking the flag up within 60 s is then a result.
- 103 chosen fall backs (40 of them went home for the flag) against 69 stays, two or more down pooled.

Chosen fall back less stays, held alike (77 v 59):
- main-group deaths +0.32 (+0.13 to +0.58; no information ±0.27)
- flag picked up within 60 s -11 points (n.s.); it is 39% on both sides, raw
- own flag in -4 (n.s.); 54% against 55%, raw
- their flag in -21 (-33 to -1, at the edge of no information)
- flag lead +0.20 (-0.10 to +0.65; no information ±0.35)

With the success taken out of the side, a chosen fall back picks up no more flags than staying and costs about a third of a
death more. The re-run's flag-lead gain shrinks to inside the range of no difference.

## H8. A split that has hit nothing is better called back, and the flag run

**The hypothesis.** A split of ours that has been out 30 s or more and has hit nothing in the last 10 s, while the main group is
two down, is better called back, and a flag run.

**Verdict.**
- Too few in his picture: there are 8 cases of his call (called back, and a flag run).
- Called back with no run, against left out: no difference on deaths or flags.
- An idle split left out takes almost nothing more: 0.05 NPCs and 0.02 kills in 90 s.

**The wider pool.**
- Own splits: the split plays of the attacking side, grouped by split, 3,609 in all.
- Hit nothing: no damage by any of its players on a player, an NPC or the Lord in the last 10 s.
- Two down: an own numbers play on the side down, live, its gap two or more.
- The spot: the first such second of each split, 30 s or more after it was told. 409 spots in 286 matches.

Called back less left out, held alike (102 v 200):
- main-group deaths +0.01 (-0.34 to +0.31)
- own flag in -2 points: 50% after a call back against 48% left out. The second act of his call, the flag run, was mostly absent.
- their flag in +11 (-4 to +21; no information ±11)
- the split's NPCs -0.11 (-0.21 to -0.05)

The pool was wider than his picture: it held splits of four and five of eight, the first two minutes, and main groups down by
deaths rather than by the split.

**His picture** (Fable Analysis 13's terms, fixed before the data).
- All eight alive.
- An own split of one to three, idle 10 s, out 30 s or more.
- The main group two or more down by the split alone.
- From 2:00, with 90 s or more left.

In practice the split is two or three players. With all eight of ours alive, the main fight is at most (8 less the split)
against (8 less their dead), so one player out never makes two down. That leaves 93 spots in 75 matches.

| side | cases | main-group deaths in 90 s | kills | own flag in, % | their flag in, % | their boost in 90 s, % |
|---|---|---|---|---|---|---|
| called back, then a flag run within 30 s | 8 | 0.38 | 0.75 | 100 | 62 | 12 |
| called back, no run | 24 | 0.67 | 0.33 | 33 | 33 | 25 |
| left out | 61 | 0.66 | 0.69 | 44 | 51 | 18 |

What the figures show:
- The 100% own flag in is partly by construction: the side is told by a run leaving.
- Several called-back splits end within a few seconds of the idle spot.
- "Their boost" is C1's own reading: the engine's count of boosts (one every 120 s of holding the stand), placed by C1 in this
  window.
- Held alike:
  - Called back and run, less left out (5 v 11): own flag in +0.65, main-group deaths -1.0 (-3.2 to 0).
  - Called back with no run, less left out (17 v 35): no difference on deaths, flags or boosts.
- Every case of both called-back sides is listed in the kit.

## H9. Holding the stand and up on players, their runner setting off: push him, stay, or run our own

*Re-cut by snare on 5 December: too few as cut (`hypotheses-5.md`).*

**The hypothesis.** Holding the stand and up on players as their runner sets off, the main group should go out to stop him, so
that we need not run. If that fails, there is time, because the stand is ours.

**Verdict: holds on their flag.**
- A push with no runner of ours stops that flag 23 points more often than staying.
- There is no difference on the stand held or on our next boost two minutes on, nor on kills and deaths against staying.
- Cautions:
  - The 20 s pool was cut after the first look.
  - "Push and a runner" is 21 cases.
  - The push is told by position.

**The pool.** Their run leaves within 20 s of the decision: the "an enemy player leaves to run a flag; own team holds the stand"
records with own alive more than theirs. 273 spots with 90 s or more left, in 211 matches.
- This pool is nearest his words, but it was cut after a first look at a 60 s pool.
- A push is told by position, whatever the play is named. It is our main group's middle within 2,500 of their runner (the
  engine's "the main group is on the enemy flagger") for 2 s or more in his first 30 s, while that middle is also more than
  2,500 from the stand: the group has gone out to meet him.
- A runner of ours: an own flag run leaving 10 s before to 30 s after the decision.
- The engine's "push in" call is kept apart.

| side | cases | their flag in, % | their runner dead, % | their flag returned, % | our next boost lands, % | we hold the stand 120 s on, % | kills in 90 s | own deaths |
|---|---|---|---|---|---|---|---|---|
| push, no runner of ours | 76 | 61 | 13 | 37 | 62 | 68 | 1.54 | 0.33 |
| push and a runner | 21 | 81 | 5 | 19 | 81 | 86 | 0.81 | 0.14 |
| runner only | 37 | 78 | 8 | 22 | 69 | 68 | 1.32 | 0.38 |
| stays (neither) | 107 | 87 | 7 | 11 | 58 | 70 | 1.39 | 0.21 |
| "push in" (named, apart) | 32 | 53 | 25 | 44 | 71 | 78 | 2.53 | 0.09 |

"Our next boost" is the next 120 s tick of our hold as the clock stood at the decision. It lands if we still hold the stand then.

Held alike (fight state thirds, up by one or by two or more, the minute):

| comparison | cases | their flag in, points | their flag returned | our next boost lands | stand ours 120 s on | own deaths |
|---|---|---|---|---|---|---|
| push, no runner, less stays | 74 v 92 | -23 (-38 to -10; no information ±12) | +21 (+8 to +35) | -3 (-19 to +14) | -5 (-20 to +9) | +0.10 (n.s.) |
| push, no runner, less runner only | 63 v 36 | -17 (-35 to +1) | +13 (n.s.) | -12 (n.s.) | -5 (n.s.) | +0.24 (+0.02 to +0.61) |

What the figures show:
- **The test first asked** counted a group within 2,500 of their runner without the condition that it left the stand. On it, 83
  of the 97 spots named "stay at the stand" read as pushes, because his run ends at the stand. On that test, push with no runner
  less stays gives their flag in -15 (-26 to -4) and no difference on boost or stand.
- A boost of theirs within 180 s is rare on every side (0 to 9%).
- **The wide pool** (their run leaving up to 60 s after the decision, the push read from the push-on-the-flagger plays, 629
  spots in 380 matches): no difference. Their flag got in 74% against a push, 81% staying and 83% sending our own runner.

## H12. Killing a player already on death penalty

**The hypothesis** (his answer to the target question). A player killed while already on death penalty is killed again sooner,
so the kill is worth more than its first price shows; read the price 3 minutes on, not 20 s on.

**Verdict: holds for a first death penalty, with his deaths so far held.**
- That is +0.15 of his deaths in 3 minutes (+0.06 to +0.23; nothing-there ±0.10).
- In the raw cell for players with one death before, it is 0.49 at -1 to -15 against 0.28 for those boosted back to 0.
- Heavier death penalty: too few (67 and 9 players).
- The inside-one-match pair comparison is set aside.
- The first run's +0.28 is the upper figure, and it is mostly "he has died before".

**Count.** Every death with 3 minutes or more left, with the player's morale before it: 8,550 in 914 matches.
- His kind: the runner is his team's most frequent flag carrier in that match, with two or more runs. Otherwise his line by build:
  frontline, midline or backline monk (a smite monk is midline).
- Only a player who has died before but stands at 0 or boosted can tell death penalty apart from "he is the player who dies".
  There are 311 with one death before, 63 with two and 9 with three or more.
- Players boosted back to 0 are on teams taking boosts.

| each band less 0 or boosted: his deaths in 3 min | -1 to -15 | -16 to -30 | below -30 |
|---|---|---|---|
| held on fight state and minute | +0.17 (+0.15 to +0.20) | +0.28 (+0.23 to +0.33) | +0.31 (+0.21 to +0.39) |
| also on his kind | +0.17 | +0.28 | +0.31 |
| also on his deaths so far | +0.15 (+0.06 to +0.23), 1,632 v 376 | +0.06 (-0.09 to +0.26), 307 v 67 | -0.18 (-0.41 to +0.16), 88 v 9 |

What the figures show:
- **The upper figure.** The first run's +0.28 and +0.31 are an upper figure: mostly "he has died before".
- **Heavier death penalty.** The comparison cases are too few (67 and 9). The raw row for two deaths before points his way: 0.55
  of his deaths in 3 minutes at -16 to -30, against 0.34 at -1 to -15 and 0.37 boosted back to 0.
- **Inside one match** (2,308 cases of the same player dying three times, the second death at lower morale than the first), the
  gap after his second death was shorter in 44% of cases. Where boosts came between, it was shorter in 70%. These pairs are set
  aside: a pair is chosen because the later death happened, and the check goes the wrong way for any reading.
- **The price.** Single deaths, held on the price before:
  - The dying team's price falls more by 3 minutes than at 20 s: +2.0, +1.7 and +2.5 points by band.
  - That is flat across the bands. The price is slow on a second death; it is not shown to grow with heavier death penalty.
- **His own case.** A damage dealer at -16 or worse against a fresh backline monk, 517 v 1,052 single deaths:
  - fall at 20 s: +0.20 (-0.58 to +0.98)
  - fall at 3 minutes: +1.24 (-0.04 to +2.68)
  - Not cheaper; leans dearer at 3 minutes.
- H2 (the same spike kills more often on lower morale, inside one match too) is the proof of the mechanism.
