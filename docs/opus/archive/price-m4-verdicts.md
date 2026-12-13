# Measurement 4: does a verdict hold on unseen matches? (its own calibration) — results

Builder C (Opus), 3 December 2026, for Fable Analysis (`docs/fable/measurements-1.md`, measurement 4). Results only.

**What was run.** The same decision records as measurement 2 (`docs/opus/price-m2-ruler.md`): `cases.py usual ... all` run locally on
batch 18's plays and series (main's `cases.py`, unchanged since the run's commit 9c3300a), 21,062 decisions of 998 counted matches,
every case priced by the win model's held-out series. Then `cases.py gate` on that file. Scripts: the notes folder,
`builder-c-scripts/` (`run_usual.py`, `m2m4.py`).

**Own match out of its like spots: checked in the code.** A usual result's like spots are found with `rid != own rid`
(`Scenario.near(..., heldout=False)` and `LikeSpots.groups`), and every like spot's result is from the held-out series (the win model
fitted without its fold). The bands below are drawn again by whole matches (1,000 draws, 90%); a band under 30 matches is "too few".

## (a) The gate on batch 18 (`cases.py gate`), beside round 1's (`docs/ENGINE_NOTES.md`, "The gate")

off = the middle distance between a team's result and its call's usual (usual), or the plain mean of that call in that kind of spot
from other matches (plain), win points. lean = result less usual, 90% range over whole matches. slope = result on usual (1 right, 0 no
information), range by leaving out one of 10 groups of matches.

| kind | read | matches | off, usual | off, plain | lean (90% range) | kills | deaths | slope (range) | verdict | round 1: slope, verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| their flag run answered | 2932 | 723 | 4.5 | 4.3 | +0.02 (-0.3, +0.4) | +0.04 | +0.09 | 0.61 (0.36, 0.85) | no nearer than the plain mean | 0.51, holds |
| run again after our cap | 1365 | 465 | 5.3 | 5.1 | +0.40 (-0.1, +0.9) | +0.06 | +0.05 | 0.37 (-0.01, 0.74) | no nearer than the plain mean | 0.26, no nearer |
| a flag in hand | 191 | 130 | 6.0 | 6.0 | -0.10 (-1.5, +1.3) | +0.02 | -0.01 | 0.63 (0.18, 1.08) | holds | 0.56, holds |
| their boost 30 s away | 2457 | 762 | 2.2 | 2.2 | -0.21 (-0.5, +0.1) | +0.01 | +0.02 | 0.85 (0.41, 1.28) | no nearer than the plain mean | 0.76, holds |
| numbers after kills | 4432 | 879 | 2.8 | 3.3 | +0.18 (+0.0, +0.3) | +0.03 | +0.03 | 1.02 (0.91, 1.12) | holds | 1.00, holds |
| the main fight with a split out | 3754 | 624 | 4.2 | 3.9 | +0.07 (-0.1, +0.2) | +0.07 | +0.07 | 0.65 (0.41, 0.89) | no nearer than the plain mean | 0.65, no nearer |
| the answer to a split | 3028 | 780 | 3.4 | 3.3 | -0.06 (-0.4, +0.2) | +0.05 | +0.03 | 0.39 (0.27, 0.51) | no nearer than the plain mean | 0.40, no nearer |
| leaving before their base res | 1936 | 826 | 1.6 | 1.7 | -0.09 (-0.5, +0.3) | +0.01 | +0.04 | 0.68 (0.21, 1.14) | holds | 0.99, holds |

Round 1's figures are on round 1's plays and the series of `winmodel-series` (notes, 2 December); batch 18's on batch 18's plays and
series. No kind leans by 1 point or more; three hold, five are no nearer a team's result than the plain mean of the call (round 1: five
and three). The two that changed verdict: their flag run answered, off 4.5 against the plain mean's 4.3 (round 1: 4.5 against 4.6);
their boost, 2.2 against 2.2 (round 1: 2.2 against 2.3); the gate's rule lets the usual be at most 0.05 further off than the plain mean.

## (b) The difference between calls: said against found, by kind and band

For each decision with a usual for its own call and for at least one other answer (20,041 decisions, 997 matches): said = the usual of
the team's own call less the usual of the best other answer (both from like spots of other matches); found = the team's own result less
that other answer's usual. Win points. The bands are those of the directions (said under nought: the team's call is the usual worse one).

| kind | said band | decisions | matches | said (mean) | found (90% range) |
|---|---|---|---|---|---|
| flag run answered | under -10 | 1 | 1 | -10.8 | too few |
| flag run answered | -10 to -5 | 49 | 44 | -6.4 | -6.9 (-10.6, -3.1) |
| flag run answered | -5 to -2 | 474 | 290 | -3.1 | -0.4 (-1.5, +0.8) |
| flag run answered | -2 to 0 | 1128 | 514 | -0.9 | -1.2 (-1.8, -0.5) |
| flag run answered | 0 to 2 | 1024 | 480 | +0.9 | +0.3 (-0.2, +0.8) |
| flag run answered | 2 to 5 | 246 | 196 | +2.8 | +1.1 (-0.4, +2.5) |
| flag run answered | 5 to 10 | 10 | 10 | +6.2 | too few |
| run again | -10 to -5 | 23 | 20 | -5.7 | too few |
| run again | -5 to -2 | 296 | 218 | -3.0 | -1.9 (-2.9, -0.8) |
| run again | -2 to 0 | 311 | 216 | -1.0 | +0.1 (-0.9, +1.4) |
| run again | 0 to 2 | 377 | 231 | +1.0 | +1.3 (+0.2, +2.3) |
| run again | 2 to 5 | 337 | 203 | +3.0 | +2.4 (+1.4, +3.4) |
| run again | 5 to 10 | 21 | 21 | +5.6 | too few |
| flag in hand | -5 to -2 | 40 | 33 | -2.8 | -1.0 (-4.7, +2.7) |
| flag in hand | -2 to 0 | 43 | 39 | -1.4 | -3.5 (-6.3, -1.1) |
| flag in hand | 0 to 2 | 14 | 13 | +1.4 | too few |
| flag in hand | 2 to 5 | 40 | 35 | +3.1 | +1.7 (-0.9, +4.3) |
| boost 30 s away | under -10 | 8 | 8 | -11.4 | too few |
| boost 30 s away | -10 to -5 | 87 | 69 | -6.9 | -9.8 (-13.1, -6.8) |
| boost 30 s away | -5 to -2 | 154 | 112 | -3.2 | -3.7 (-5.6, -2.1) |
| boost 30 s away | -2 to 0 | 721 | 447 | -0.6 | -0.5 (-0.8, -0.1) |
| boost 30 s away | 0 to 2 | 758 | 436 | +0.8 | +0.6 (+0.4, +1.0) |
| boost 30 s away | 2 to 5 | 391 | 265 | +3.3 | +2.3 (+1.3, +3.2) |
| boost 30 s away | 5 to 10 | 267 | 165 | +7.1 | +7.2 (+5.9, +8.6) |
| boost 30 s away | 10 or more | 71 | 58 | +11.5 | +11.0 (+8.4, +13.2) |
| numbers | under -10 | 3 | 3 | -11.2 | too few |
| numbers | -10 to -5 | 216 | 164 | -6.2 | -4.7 (-6.1, -3.1) |
| numbers | -5 to -2 | 989 | 562 | -3.1 | -3.0 (-3.6, -2.4) |
| numbers | -2 to 0 | 2154 | 757 | -1.0 | -0.5 (-0.8, -0.2) |
| numbers | 0 to 2 | 851 | 528 | +0.8 | +0.4 (-0.3, +1.0) |
| numbers | 2 to 5 | 208 | 175 | +2.9 | +1.6 (+0.0, +3.5) |
| numbers | 5 to 10 | 11 | 10 | +5.6 | too few |
| main fight, split out | -10 to -5 | 138 | 107 | -5.8 | -3.2 (-5.2, -1.3) |
| main fight, split out | -5 to -2 | 1310 | 486 | -3.1 | -2.8 (-3.3, -2.2) |
| main fight, split out | -2 to 0 | 1597 | 529 | -1.0 | -1.0 (-1.4, -0.6) |
| main fight, split out | 0 to 2 | 628 | 339 | +0.7 | +0.3 (-0.3, +1.0) |
| main fight, split out | 2 to 5 | 81 | 71 | +2.6 | -2.5 (-4.6, -0.4) |
| answer to a split | -10 to -5 | 105 | 94 | -5.6 | -5.0 (-6.8, -3.2) |
| answer to a split | -5 to -2 | 1389 | 603 | -3.2 | -2.7 (-3.2, -2.3) |
| answer to a split | -2 to 0 | 1125 | 525 | -1.1 | -1.7 (-2.2, -1.2) |
| answer to a split | 0 to 2 | 340 | 229 | +0.8 | +0.7 (-0.4, +1.8) |
| answer to a split | 2 to 5 | 69 | 59 | +2.7 | -0.9 (-3.6, +1.6) |
| before their base res | -10 to -5 | 26 | 24 | -5.7 | too few |
| before their base res | -5 to -2 | 220 | 178 | -3.1 | -1.8 (-3.6, +0.3) |
| before their base res | -2 to 0 | 501 | 366 | -0.9 | -1.0 (-1.9, -0.0) |
| before their base res | 0 to 2 | 1128 | 636 | +1.0 | +0.8 (+0.5, +1.1) |
| before their base res | 2 to 5 | 60 | 55 | +2.9 | -0.9 (-3.8, +1.8) |
| before their base res | 5 to 10 | 1 | 1 | +5.3 | too few |

## Slopes of found on said, and (c) with the team's part held level

(c): strata of the strength gap (thirds of the kind's decisions) by the chance at the call (under 25, 25 to 50, 50 to 75, 75 or more);
the slope within strata (each stratum's means taken out), drawn again by whole matches. The last column gives each band's found with
every stratum's mean set to the kind's (bands of 30 matches or more).

| kind | slope of found on said | with strength gap and chance at call held level | (c) found by band, strata levelled |
|---|---|---|---|
| flag run answered | 0.58 (0.32 to 0.81) | 0.50 (0.24 to 0.72) | -10 to -5 -5.6; -5 to -2 -0.1; -2 to 0 -1.2; 0 to 2 +0.1; 2 to 5 +1.2 |
| run again | 0.61 (0.44 to 0.80) | 0.61 (0.41 to 0.80) | -5 to -2 -1.7; -2 to 0 +0.1; 0 to 2 +1.1; 2 to 5 +2.4 |
| flag in hand | 0.66 (0.03 to 1.32) | 1.39 (0.70 to 2.06) | -5 to -2 -1.7; -2 to 0 -4.3; 2 to 5 +3.2 |
| boost 30 s away | 0.98 (0.83 to 1.12) | 1.06 (0.89 to 1.22) | -10 to -5 -10.6; -5 to -2 -4.3; -2 to 0 +0.1; 0 to 2 +1.0; 2 to 5 +1.9; 5 to 10 +6.2; 10 or more +9.5 |
| numbers | 0.83 (0.64 to 1.04) | 0.82 (0.60 to 1.02) | -10 to -5 -4.5; -5 to -2 -3.0; -2 to 0 -0.6; 0 to 2 +0.4; 2 to 5 +1.5 |
| main fight, split out | 0.58 (0.36 to 0.78) | 0.51 (0.31 to 0.71) | -10 to -5 -2.9; -5 to -2 -2.6; -2 to 0 -1.2; 0 to 2 +0.2; 2 to 5 -2.6 |
| answer to a split | 0.67 (0.48 to 0.85) | 0.61 (0.41 to 0.79) | -10 to -5 -4.8; -5 to -2 -2.6; -2 to 0 -1.7; 0 to 2 +0.4; 2 to 5 -1.2 |
| before their base res | 0.63 (0.28 to 0.95) | 0.44 (0.08 to 0.83) | -5 to -2 -0.6; -2 to 0 -0.7; 0 to 2 +0.4; 2 to 5 -0.6 |

## (d) Verdicts whose said advantage is smaller than their own 90% range

Two counts: |said| under 1.645 × the two usuals' spreads combined (each usual's spread taken from its stored 90% range, the two taken
as independent); and the report's own rule in `usual_sentence` (the two 90% ranges touch: "The two answers usually come out about the
same").

| kind | decisions | said smaller than its range | share | the two ranges touch | share |
|---|---|---|---|---|---|
| their flag run answered | 2932 | 2721 | 93% | 2886 | 98% |
| run again after our cap | 1365 | 1109 | 81% | 1290 | 95% |
| a flag in hand | 137 | 131 | 96% | 137 | 100% |
| their boost 30 s away | 2457 | 1612 | 66% | 2003 | 82% |
| numbers after kills | 4432 | 3630 | 82% | 4185 | 94% |
| the main fight with a split out | 3754 | 3301 | 88% | 3688 | 98% |
| the answer to a split | 3028 | 2600 | 86% | 2977 | 98% |
| leaving before their base res | 1936 | 1749 | 90% | 1899 | 98% |
| all | 20041 | 16853 | 84% | 19065 | 95% |

## Five fresh: the largest said advantages in the kind with the lowest slope

The main fight with a split out (slope 0.58, 0.36 to 0.78; their flag run answered is also 0.58 to two places, 0.32 to 0.81, and is
higher at the third). The time is the decision's second.

| match, team, time | link | call / best other answer | said | found | own result | own call's usual | chance at call |
|---|---|---|---|---|---|---|---|
| True v Book, True, 2:36 | https://gvg.report/report/ab2c7e42-bd7b-5312-a699-3ee39fb07c97#map | send more on the split / bring players back | +4.7 | -23.4 | -23.4 | +4.6 | 38% |
| 戦戦戦戦 v DUM, 戦戦戦戦, 16:10 | https://gvg.report/report/8a2a19fe-35d3-5ea2-aa13-1b987fec2bee#map | stay and kill / pull a defender back | +4.3 | -23.5 | -22.3 | +5.5 | 69% |
| DUM v push, push, 1:28 | https://gvg.report/report/33559f2e-4aba-59c6-a03d-feccc1612442#map | send more on the split / bring players back | +4.2 | -25.4 | -25.6 | +4.0 | 45% |
| HC v hdm, HC, 17:46 | https://gvg.report/report/8cf10244-9bc2-51a1-a550-173cd254ef7c#map | collapse on the split / pull a defender back | +3.7 | +1.1 | +2.8 | +5.4 | 42% |
| Book v Crew, Book, 3:40 | https://gvg.report/report/4158d234-8598-59ec-a745-5f6a17686242#map | pull a defender back / stay and kill | +3.6 | -8.6 | -8.4 | +3.8 | 50% |
