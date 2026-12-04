# Job 3 of the price call: the verdict test, done properly — results

Opus Builder (job 3), 4 December 2026, for Fable Analysis (`docs/fable/price-call-1.md`, Part 1, 3, job 3). Results, then the call's rule
applied. Where a verdict is mentioned it is a reading, not advice: no held-out test has shown a gain for it.

**What was run.** The same decision records as measurements 2 and 4 (`cases.py usual ... all` on batch 18's plays and held-out series, Train
batch 47206431538; main's `cases.py`, unchanged since the run's commit 9c3300a): 21,062 decisions of 998 counted matches, every case priced
by the win model. A decision whose match has no winner is left out. For (iii) the flag cases were built again on the stand-in (`example_build`
with `use_stand_in`); 81 positions the stand-in cannot price (a value of the position missing) are left out of the stand-in's column and
counted. Scripts outside the repository (the notes folder of backup co-ordinator 2, `price-m7-scripts/`: `m7.py`, `standin_build.py`, and
their full outputs `m7_i.txt`, `m7_iii.txt`, with every pair of calls). Ranges are 90%, from drawing whole matches again (1,000 draws). A band
or a cell under 30 matches (on either side, for a comparison of two calls) is "too few" and is not read as a finding.

**Own match out of its like spots.** As in measurement 4: a usual's like spots are found with `rid != own rid`, and every like spot's result
is from the held-out series. Nothing here changes that.

## How (i) and (ii) are built

- For each kind and each pair of calls A and B that the like spots priced for a decision (neither "too few"), and for which the team made A
  or B: said = A's usual less B's usual (like spots of other matches only). A decision enters once for each other call priced beside its
  own. A pair is read only with 30 matches or more on each side (teams that made A, teams that made B): 20,034 decisions in 47,192 rows.
- **(i) found** = the mean result (win points over the report's own window, the record's `own`) of teams that made A, less that of teams
  that made B, in the same band of said. Both sides are real results; neither side holds a usual.
- **(ii) wins**: the same two groups, each team's result taken as won (100 or 0) less its chance at the call.
- **Bands** are folded: in each row the call the like spots favour is "favoured" and said is its advantage; found is the favoured call's
  teams less the other's. Pairs are pooled within a band, each weighted by n₁n₀/(n₁+n₀).
- **The slope** is the bands' slope at row level: result = (each pair's own level) + (each pair's own trend with said) + slope × (favoured ×
  said). It is nought at said nought, as the bands are. 1 is a verdict that holds as said, 0 one that carries nothing.
- **Within a pair only** (second slope): each pair is also given its own difference between the two calls, so the slope asks whether said
  tracks the result beyond the pair's average. This is the stricter question; the call asked for the first.

**What the test shows if the like spots knew nothing.** Two checks, 200 draws each. (a) Each row's said replaced by the size of another
row's of the same kind, with a random sign (said then carries nothing about these teams' results, nor which call of the pair is better):
the slope is +0.00 to +0.03 in all eight kinds. (b) Within a pair, said shuffled among the pair's rows: -0.03 to +0.15. Measurement 4(b)'s
build put to the same check gives 0.14 to 0.97 (Fable's fault: the other call's usual sits on both sides). This build gives about 0.

| kind | with no information: this build | (90% of draws) | measurement 4(b)'s build, real | its build with no information |
|---|---|---|---|---|
| their flag run answered | -0.01 | -0.37 to +0.34 | 0.58 | 0.47 |
| run again after our cap | +0.01 | -0.39 to +0.39 | 0.61 | 0.71 |
| a flag in hand | +0.01 | -1.50 to +1.30 | 0.66 | 0.97 |
| their boost 30 s away | +0.00 | -0.17 to +0.19 | 0.98 | 0.76 |
| numbers after kills | -0.01 | -0.19 to +0.21 | 0.83 | 0.14 |
| the main fight with a split out | +0.01 | -0.14 to +0.15 | 0.58 | 0.45 |
| the answer to a split | +0.00 | -0.11 to +0.12 | 0.67 | 0.57 |
| leaving before their base res | +0.01 | -0.41 to +0.43 | 0.63 | 0.27 |

## (i) and (ii): the slopes by kind

| kind | decisions | matches | pairs read | slope (i), win points | slope (ii), wins less chance | within a pair only |
|---|---|---|---|---|---|---|
| their flag run answered | 2932 | 723 | 1 | +0.43 (-0.03 to +0.90) | +0.76 (-0.53 to +2.01) | +0.17 (-0.33 to +0.69) |
| run again after our cap | 1359 | 465 | 1 | +0.14 (-0.23 to +0.50) | +0.49 (-0.85 to +1.77) | -0.28 (-0.69 to +0.14) |
| a flag in hand | 137 | 102 | 1 | +0.34 (-0.97 to +1.81) | -2.13 (-7.25 to +2.58) | -5.45 (-8.57 to -2.61) |
| their boost 30 s away | 2457 | 762 | 1 | **+0.95 (+0.53 to +1.37)** | +1.14 (-0.02 to +2.39) | +0.97 (+0.52 to +1.44) |
| numbers after kills | 4432 | 879 | 9 | **+0.66 (+0.33 to +1.00)** | **+1.02 (+0.22 to +1.83)** | -0.21 (-0.64 to +0.23) |
| the main fight with a split out | 3754 | 624 | 35 | +0.27 (-0.04 to +0.57) | -0.54 (-1.42 to +0.29) | -0.66 (-1.04 to -0.26) |
| the answer to a split | 3028 | 780 | 43 | **+0.44 (+0.09 to +0.77)** | +0.33 (-0.69 to +1.32) | -0.02 (-0.37 to +0.37) |
| leaving before their base res | 1935 | 826 | 1 | **+0.67 (+0.03 to +1.33)** | -0.18 (-1.82 to +1.58) | -0.26 (-1.11 to +0.62) |

Bold: clear of nought. The flag kinds are read at 15 s (the report's read); a flag in hand is one pair only (capped before theirs got in, or
overcap at once: the other calls have under 30 matches on a side).

**Against the expectation.**
- Numbers after kills: 0.66 (0.33 to 1.00), just under the 0.7 to 1 expected, its range holding it. Their boost: 0.95 (0.53 to 1.37), as
  expected.
- Their flag run answered 0.43 (-0.03 to 0.90), the main fight with a split out 0.27 (-0.04 to 0.57), the answer to a split 0.44 (0.09 to
  0.77). None stays at 0.5 or more, so not the surprise. Two sit above the 0 to 0.3 expected, and the answer to a split is clear of nought.
- **Within a pair only, every kind with more than one pair is at nought or below.** Numbers -0.21 (-0.64 to +0.23), the answer to a split
  -0.02 (-0.37 to +0.37), the main fight -0.66 (-1.04 to -0.26).
  - What the like spots know is which call of a pair usually does better in spots of that kind. They do not know when, in this spot, the gap
    is wider or narrower than usual.
  - Where a kind has one pair, the two slopes are the same question. Their boost holds it (0.97); the others do not.
  - So in kinds with many calls, a verdict is worth about what the plain mean of each call is worth (measurement 4's gate said the same).
- In wins (ii) only numbers after kills is clear: +1.02 (+0.22 to +1.83). The wins figures are three to five times wider, since one match
  result stands for each team.

## (i) and (ii): the bands (favoured call less the other)

| kind | band of said | rows | matches, favoured / other | said | found, win points | wins less chance |
|---|---|---|---|---|---|---|
| their flag run answered | 0 to 2 | 2152 | 480 / 515 | +0.9 | +0.6 (-0.3 to +1.4) | +1.4 (-1.1 to +3.8) |
| their flag run answered | 2 to 5 | 718 | 196 / 289 | +3.0 | -1.3 (-3.2 to +0.5) | -0.8 (-5.5 to +3.8) |
| their flag run answered | 5 to 10 | 61 | 10 / 46 | +6.3 | too few | too few |
| run again | 0 to 2 | 687 | 231 / 216 | +1.0 | +0.0 (-1.5 to +1.5) | +0.3 (-5.3 to +6.1) |
| run again | 2 to 5 | 634 | 203 / 219 | +3.0 | +1.0 (-0.6 to +2.4) | +1.7 (-3.3 to +6.7) |
| run again | 5 to 10 | 44 | 21 / 20 | +5.7 | too few | too few |
| a flag in hand | 0 to 2 | 57 | 13 / 39 | +1.4 | too few | too few |
| a flag in hand | 2 to 5 | 80 | 35 / 33 | +3.0 | -0.4 (-4.9 to +4.3) | -6.5 (-22.8 to +9.6) |
| their boost | 0 to 2 | 1478 | 434 / 451 | +0.7 | +0.2 (-0.2 to +0.7) | +1.4 (-1.1 to +4.0) |
| their boost | 2 to 5 | 546 | 265 / 113 | +3.3 | +2.6 (+0.6 to +4.7) | +0.0 (-8.2 to +8.5) |
| their boost | 5 to 10 | 354 | 165 / 69 | +7.0 | +9.9 (+6.5 to +13.7) | +12.3 (+2.4 to +22.4) |
| their boost | 10 or more | 79 | 58 / 8 | +11.5 | too few | too few |
| numbers | 0 to 2 | 5479 | 780 / 803 | +0.8 | +0.6 (+0.1 to +1.1) | +0.5 (-0.7 to +1.7) |
| numbers | 2 to 5 | 1979 | 380 / 590 | +3.1 | +3.1 (+1.9 to +4.3) | +4.9 (+1.2 to +8.5) |
| numbers | 5 to 10 | 440 | 128 / 164 | +6.3 | +2.1 (-1.5 to +5.6) | +4.0 (-4.1 to +12.8) |
| main fight, split out | 0 to 2 | 7832 | 594 / 606 | +0.9 | +0.4 (-0.1 to +0.8) | -0.4 (-2.0 to +1.1) |
| main fight, split out | 2 to 5 | 4969 | 530 / 501 | +3.1 | +1.6 (+0.6 to +2.6) | -1.1 (-4.1 to +1.6) |
| main fight, split out | 5 to 10 | 449 | 192 / 108 | +5.8 | -1.2 (-4.4 to +2.0) | +0.8 (-7.6 to +8.1) |
| answer to a split | 0 to 2 | 11678 | 752 / 751 | +0.9 | +0.8 (+0.4 to +1.2) | +0.0 (-1.4 to +1.4) |
| answer to a split | 2 to 5 | 5291 | 574 / 621 | +3.0 | +0.7 (-0.3 to +1.8) | +0.9 (-2.1 to +4.0) |
| answer to a split | 5 to 10 | 244 | 63 / 95 | +5.6 | +5.2 (-0.5 to +11.6) | +7.8 (-4.3 to +19.9) |
| before their base res | 0 to 2 | 1627 | 635 / 366 | +0.9 | +1.2 (+0.3 to +2.2) | -0.7 (-3.2 to +1.6) |
| before their base res | 2 to 5 | 282 | 55 / 180 | +3.1 | -0.8 (-4.1 to +2.8) | -0.0 (-9.4 to +10.4) |
| before their base res | 5 to 10 | 27 | 1 / 24 | +5.7 | too few | too few |

**Numbers after kills, pair by pair** (folded slope; said's spread inside the pair in brackets):

| pair | decisions A / B | matches A / B | slope |
|---|---|---|---|
| stay and kill v push into their base for NPCs | 1549 / 388 | 727 / 311 | +1.14 (+0.68 to +1.62) |
| stay and kill v run a flag for a backup | 1549 / 167 | 727 / 145 | +2.07 (+1.46 to +2.74) |
| stay and kill v fall back and reset | 119 / 131 | 106 / 124 | -1.28 (-2.58 to -0.13) |
| stay and fight v fall to footmen | 845 / 414 | 531 / 321 | +0.02 (-0.69 to +0.64) |
| stay and fight v retreat to the pit | 618 / 201 | 398 / 183 | -1.85 (-3.23 to -0.07) |
| fall to footmen v retreat to the pit | 348 / 201 | 276 / 183 | -0.80 (-2.75 to +1.21) |
| push into their base for NPCs v fall back and reset | 388 / 131 | 311 / 124 | +0.25 (-0.74 to +1.39) |
| push into their base for NPCs v run a flag for a backup | 388 / 167 | 311 / 145 | +0.80 (-0.01 to +1.66) |
| run a flag for a backup v fall back and reset | 167 / 131 | 145 / 124 | +0.35 (-0.38 to +1.26) |

The kind's 0.66 comes from the two pairs with "stay and kill" against a push or a flag run. Two pairs are clear below nought: a team
on top falling back, and a team behind retreating to the pit. The main fight's 35 pairs: 1 clear above nought, 2 clear below. The answer to a
split's 43 pairs: 6 clear above, 3 clear below. Every pair is in `m7_i.txt`. A pair whose said barely varies (spread under 1 point) gives
wild slopes, such as mirror v the whole team, -10.2: not to be read alone.

## (iii) The ruler again: run again (read 15) and their flag run answered read at 30 s, on three prices

said = the mean price (%) at that second; gap = won less said, points. The steady price is the middle value of the seven readings centred on
each reading (15 s each side); a window the match ended inside stands at 100 or 0 on all three. "call" is the runner's setting off for their
flag run answered (the play's anchor) and our cap for run again; the windows are counted from there.

**Run again after our cap** (1,376 decisions, 468 matches):

| call | window | decisions | matches | won | win model: said, gap | steady price: said, gap | stand-in: said, gap |
|---|---|---|---|---|---|---|---|
| no runner yet | call | 760 | 400 | 46.8 | 48.6, -1.8 (-4.1 to +0.6) | 49.7, **-2.8 (-5.2 to -0.5)** | 47.7, -0.9 (-3.2 to +1.4) |
| no runner yet | 30 s | 760 | 400 | 46.8 | 50.4, **-3.5 (-5.8 to -1.3)** | 50.3, **-3.5 (-5.8 to -1.2)** | 49.4, **-2.6 (-4.8 to -0.3)** |
| no runner yet | 60 s | 760 | 400 | 46.8 | 48.8, -2.0 (-4.2 to +0.3) | 49.1, -2.2 (-4.5 to +0.1) | 47.7, -0.9 (-3.1 to +1.4) |
| no runner yet | 90 s | 757 | 400 | 46.6 | 48.1, -1.5 (-3.7 to +0.7) | 48.3, -1.7 (-3.9 to +0.5) | 47.6, -1.0 (-3.3 to +1.3) |
| no runner yet | 180 s | 756 | 398 | 47.0 | 48.8, -1.8 (-4.0 to +0.3) | 48.6, -1.7 (-3.8 to +0.5) | 48.2, -1.3 (-3.3 to +1.0) |
| a runner sent | call | 616 | 266 | 51.0 | 48.5, **+2.5 (+0.5 to +4.4)** | 49.2, +1.8 (-0.2 to +3.7) | 48.1, **+2.9 (+1.0 to +4.8)** |
| a runner sent | 30 s | 616 | 266 | 51.0 | 50.7, +0.3 (-1.6 to +2.1) | 50.6, +0.4 (-1.5 to +2.3) | 51.1, -0.1 (-2.0 to +1.7) |
| a runner sent | 60 s | 616 | 266 | 51.0 | 49.8, +1.2 (-0.8 to +3.1) | 49.9, +1.1 (-0.8 to +3.0) | 49.9, +1.0 (-0.9 to +2.9) |
| a runner sent | 90 s | 615 | 266 | 51.1 | 50.0, +1.0 (-0.7 to +2.7) | 50.0, +1.1 (-0.7 to +2.9) | 50.9, +0.2 (-1.6 to +1.9) |
| a runner sent | 180 s | 616 | 266 | 51.0 | 50.1, +0.9 (-0.7 to +2.6) | 50.2, +0.8 (-0.8 to +2.4) | 49.8, +1.1 (-0.5 to +2.7) |

**Their flag run answered, read at 30 s** (2,306 decisions, 699 matches):

| call | window | decisions | matches | won | win model: said, gap | steady price: said, gap | stand-in: said, gap |
|---|---|---|---|---|---|---|---|
| no runner yet | call | 1895 | 680 | 54.7 | 54.0, +0.7 (-0.6 to +1.9) | 54.2, +0.5 (-0.7 to +1.7) | 55.1, -0.4 (-1.6 to +0.9) |
| no runner yet | 30 s | 1886 | 679 | 54.5 | 54.2, +0.3 (-0.9 to +1.4) | 54.1, +0.3 (-0.9 to +1.4) | 53.9, +0.5 (-0.7 to +1.8) |
| no runner yet | 60 s | 1890 | 679 | 54.6 | 54.0, +0.6 (-0.5 to +1.7) | 54.0, +0.6 (-0.5 to +1.7) | 52.7, **+1.9 (+0.7 to +3.1)** |
| no runner yet | 90 s | 1891 | 678 | 54.6 | 53.4, **+1.2 (+0.1 to +2.3)** | 53.5, **+1.2 (+0.0 to +2.3)** | 52.8, **+1.8 (+0.7 to +3.1)** |
| no runner yet | 180 s | 1890 | 678 | 54.7 | 53.4, **+1.3 (+0.2 to +2.3)** | 53.4, **+1.2 (+0.1 to +2.3)** | 53.7, +0.9 (-0.2 to +2.1) |
| a runner sent | call | 411 | 269 | 52.6 | 53.0, -0.4 (-3.6 to +2.8) | 53.1, -0.5 (-3.7 to +2.6) | 53.2, -0.7 (-3.7 to +2.3) |
| a runner sent | 30 s | 411 | 269 | 52.6 | 52.6, -0.1 (-3.3 to +3.1) | 52.7, -0.1 (-3.4 to +3.0) | 52.0, +0.6 (-2.4 to +3.6) |
| a runner sent | 60 s | 411 | 269 | 52.6 | 52.3, +0.2 (-3.0 to +3.3) | 52.1, +0.5 (-2.7 to +3.6) | 51.9, +0.7 (-2.4 to +3.7) |
| a runner sent | 90 s | 411 | 269 | 52.6 | 52.1, +0.5 (-2.8 to +3.7) | 52.1, +0.5 (-2.9 to +3.6) | 51.9, +0.6 (-2.3 to +3.5) |
| a runner sent | 180 s | 408 | 268 | 52.5 | 52.5, -0.1 (-3.0 to +2.9) | 52.5, -0.0 (-3.0 to +2.9) | 52.3, +0.1 (-2.7 to +2.9) |

**What it says.**
- **The lean against running again stays on the steady price.** At 30 s, "no runner yet" is priced 3.5 points kinder than those teams fared:
  -3.5 (-5.8 to -1.2), the same as the win model. It was not flicker, so not that surprise.
  - The stand-in shows the same lean, smaller: -2.6 (-4.8 to -0.3).
  - At the call, the steady price leans the other way for "a runner sent" (+1.8, range touching nought) and for "no runner yet" (-2.8, clear).
- **Run again is at or below nought on the win model at the 30 s read**, as expected: "no runner yet" -3.5, "a runner sent" +0.3 (-1.6 to
  +2.1). Its slope in (i) is +0.14 (-0.23 to +0.50).
- **Our answer read at 30 s is fair to within 1 point up to 60 s on the win model and the steady price.** Teams with no runner yet then win
  about 1.2 points more than priced at 90 and 180 s. The stand-in has the same from 60 s.

## The rule applied

The call's rule: a kind's lines name a better call only where the kind's slope is clear of nought, and neither call's ruler gap is clear of
nought at that window. The ruler gap at the report's own window: won less the price at the window's end (chance at call + the team's own
result), win model, per call.

| kind | slope (i) | clear of nought? | calls with a ruler gap clear of nought at the report's window | result |
|---|---|---|---|---|
| their flag run answered | +0.43 (-0.03 to +0.90) | no | none | **fails**: facts and own usual only |
| run again after our cap | +0.14 (-0.23 to +0.50) | no | none (no runner yet -1.5, -3.7 to +0.7, at 90 s) | **fails** |
| a flag in hand | +0.34 (-0.97 to +1.81) | no | none read (overcap at once -6.0, -13.8 to +1.3) | **fails** |
| their boost 30 s away | +0.95 (+0.53 to +1.37) | yes | none (run a flag -0.4, send no flag -0.7, at 30 s) | **passes**: run a flag v send no flag may be named |
| numbers after kills | +0.66 (+0.33 to +1.00) | yes | none of the seven calls read (push into their base +2.2, -0.0 to +4.4, the nearest) | **passes**: any two of stay and kill, stay and fight, fall to footmen, push into their base for NPCs, retreat to the pit, run a flag for a backup, fall back and reset; not trade with a split or push their flagger (too few) |
| the main fight with a split out | +0.27 (-0.04 to +0.57) | no | none | **fails** |
| the answer to a split | +0.44 (+0.09 to +0.77) | yes | nobody coming -5.5 (-8.4 to -2.7); the whole team -8.1 (-15.3 to -0.5); a collapse -4.8 (-9.5 to -0.2) | **passes in part**: a better call is named only between two of a defender on his way, mirror, one defender, not a monk, fewer than the split, one defender, add one, one defender, a monk, two or more extra, two monks; never where either call is nobody coming, the whole team or a collapse |
| leaving before their base res | +0.67 (+0.03 to +1.33) | yes | stayed through the res +1.9 (+0.8 to +3.0) at 60 s | **fails in practice**: its one pair holds a call the price is unfair to |

**Pass: their boost 30 s away, numbers after kills, the answer to a split (in part).** Fail: their flag run answered, run again after our
cap, a flag in hand, the main fight with a split out, leaving before their base res. Three things to weigh beside the rule:
- The answer to a split passes on the pairs' averages alone (within a pair, -0.02). It names the call that usually does better in that kind
  of split, not one read off this spot.
- Its slope in wins is not clear: +0.33 (-0.69 to +1.32).
- Numbers after kills passes on the same footing, but it is also clear in wins (+1.02). Their boost passes on both counts within its one
  pair.

## Test moments

The two decisions with the largest said in each kind (both sides of a pair), and for (iii) the two where the steady price and the win model
differ most at 30 s. The time is the decision's second (for a split, the split's crossing; for a flag run, their runner's setting off; for
run again, our cap).

- Their flag run answered:
  - Book v True, True at 20:13 (https://gvg.report/report/0e1f8299-992b-5ee2-a24b-ddbf13461a6d#map), no runner yet against a runner sent,
    said -10.8; own result +34.3, won less chance +39.4.
  - cope v One, One at 5:17 (https://gvg.report/report/f30bb176-a527-508c-acd5-f289b304ee79#map), no runner yet, said -9.5; own result -22.6,
    won less chance -51.0.
- Run again:
  - MBP v Team, MBP at 10:45 (https://gvg.report/report/bf17b54e-b4e4-50e3-a763-0de82e844800#map), a runner sent, said for it +7.6; own
    result -0.6, won less chance -30.8.
  - Dz v Team, Dz at 14:13 (https://gvg.report/report/e56d2a28-d1c7-5905-a062-a402a5612478#map), a runner sent, said for it +7.2; own result
    -3.2, won less chance +56.0.
- A flag in hand:
  - Dz v Crew, Dz at 5:42 (https://gvg.report/report/1729daac-175f-50db-a0ee-ea543f3a22e0#map), overcap at once, said for it +3.9; own result
    -14.4, won less chance -54.4.
  - Book v DRKN, Book at 15:51 (https://gvg.report/report/1e6a4d0a-90e6-5967-a6d5-5e341e3ef3c2#map), capped before theirs got in, said
    against it -3.9; own result -0.0, won less chance +2.7.
- Their boost:
  - Book v Crew, Book at 16:15 (https://gvg.report/report/6aaa0f6d-da4e-5666-a036-7527fc7bd9d4#map), run a flag, said +15.4; own result
    +11.2, won less chance +48.7.
  - chic v GW크, GW크 at 16:42 (https://gvg.report/report/2bbdd83c-7649-5482-abb3-f9080ec5b956#map), run a flag, said +14.5; own result
    +13.1, won less chance -48.6.
- Numbers after kills:
  - ohno v One, One at 1:54 (https://gvg.report/report/18b0e3e7-f4e4-5464-a9d6-47e1ee2013dc#map), stay and fight against fall to footmen,
    said -12.7; own result -15.3, won less chance -44.9.
  - 옷옷옷옷 v Team, Team at 5:46 (https://gvg.report/report/c8e26dc9-8cfb-5a36-aa1a-38f8c416753d#map), fall back and reset against stay and
    kill, said for stay and kill +10.6; own result -1.9, won less chance -32.2.
- The main fight with a split out:
  - Dz v Crew, Dz at 11:48 (https://gvg.report/report/1729daac-175f-50db-a0ee-ea543f3a22e0#map), run a flag for a backup against collapse on
    the split, said for the collapse +8.7; own result -22.4, won less chance -39.6.
  - Fun v hook, hook at 8:34 (https://gvg.report/report/0e2a7988-e373-516e-af33-d673edbcf52c#map), send more on the split against stay and
    fight, said for sending more +8.6; own result -26.9, won less chance -35.6.
- The answer to a split:
  - hook v Crew, hook at 22:36 (https://gvg.report/report/865d2640-b1d7-590a-afc9-c766efaa0286#map), a defender on his way against one
    defender, not a monk, said +7.8; own result -15.8, won less chance -17.8.
  - Book v hook, hook at 2:52 (https://gvg.report/report/19f38ea6-59d3-5264-a5a1-8ae0fea2e640#map), the same pair, said +7.8; own result
    -2.9, won less chance +52.8.
- Leaving before their base res:
  - Men v Crew, Crew at 3:40 (https://gvg.report/report/4f645fbd-0559-5978-ac3b-7283366eb358#map), stayed through the res, said -7.6; own
    result -20.6, won less chance +60.9.
  - 옷옷옷옷 v Men, 옷옷옷옷 at 17:29 (https://gvg.report/report/36a65ac6-e25a-5d66-a8ed-2bf1032f243a#map), stayed through the res, said -6.8;
    own result -2.5, won less chance +76.9.
- (iii), run again, no runner yet:
  - RACK v OG, RACK at 12:36 (https://gvg.report/report/3c3b8d0e-134a-5580-a75d-a2d6a3666371#map): at 30 s the win model 48.4, steady 30.4,
    stand-in 21.7; RACK won.
  - Book v BcS, BcS at 11:01 (https://gvg.report/report/24173655-4544-50ae-a0b2-cad93ab50403#map): win model 43.0, steady 60.4, stand-in
    68.4; BcS lost.
- (iii), our answer read at 30 s:
  - cope v Men, Men at 8:52 (https://gvg.report/report/f9af8425-778d-5552-a118-183cdf621ec6#map), no runner yet: at 30 s the win model
    76.4, steady 52.9, stand-in 93.0; Men lost.
  - TFS v One, TFS at 13:38 (https://gvg.report/report/dac72124-47c5-543d-a076-dd8afe568f6a#map), a runner sent: win model 56.7, steady
    36.8, stand-in 39.4; TFS lost.

Single moments are anecdotes: one large said with a poor result does not count against a kind; the bands and slopes do.

## What I did not check

- Whether a team's choice of call is itself a sign of how the spot was going. Teams that made A and teams that made B are compared as they
  chose, inside the same band of said. A slope can hold through choice as well as through the call.
- Why 81 stored positions miss a value the stand-in needs (the win model prices them from its own table). They are left out of the
  stand-in's windows. A window left out for any reason (this, or a record that does not reach it) is left out of all three prices, so the
  three columns are read on the same rows; the cells' counts show it (at most 9 of 1,895 decisions in a cell).

## The res-window ruler (R-1012, condition 2)

Asked by Fable Analysis (`docs/fable/price-m7-read.md`, section 3) for condition 2 of R-1012. The question: is the price clearly off, by 3
points or more, for calls whose report window ends in the last 15 s before a base res?

**What was run.**
- The same decision records: every decision of numbers after kills, the main fight with a split out and the answer to a split that has a
  report window and a winner. That is 11,560 decisions of 998 matches.
- The base res is every two minutes of the match clock plus the match's own offset (R-907, the `res_clock` kept beside batch 18's plays).
  24 of the 998 matches are off the two-minute mark, by 3 to 12 s.
- Players back at a res: each team's deaths whose end is "base res" at that res (the execution record's `after`, on the match's own clock).
- A window is read as before a res when the next base res comes 0 to 15 s after the window's end, inside the match.
  - "Gets players back": the decision's team gets two or more players more back at that res than the other team.
  - "Faces them": the other team gets two or more more back.
  - "Under two net": a res, but neither team gets two or more more back.
  - "Elsewhere": every other window.
- Gap = won (100 or 0) less the price at the window's end (the chance at the call plus the team's own result), win model, in points.
- A window the match ended inside stands at 100 or 0: checked on all 231 such windows, none off. A window ending at the match's last second
  is read at the price's last reading.
- Scripts: `m7_res.py` and `res_extract.py`, beside the others.

| kind | side | decisions | matches | price at the window's end | won | gap (90% range) |
|---|---|---|---|---|---|---|
| all three | gets players back | 221 | 189 | 13.3 | 12.2 | -1.1 (-4.0 to +1.6) |
| all three | faces them | 314 | 262 | 88.3 | 87.9 | -0.4 (-3.3 to +2.2) |
| all three | a res, under two net | 1012 | 473 | 53.5 | 53.1 | -0.4 (-2.1 to +1.3) |
| all three | elsewhere | 10013 | 983 | 53.1 | 53.1 | -0.0 (-0.6 to +0.5) |
| numbers after kills | gets players back | 125 | 114 | 11.6 | 11.2 | -0.4 (-3.6 to +3.1) |
| numbers after kills | faces them | 174 | 156 | 89.8 | 88.5 | -1.3 (-4.6 to +2.0) |
| numbers after kills | elsewhere | 3857 | 863 | 55.0 | 55.7 | +0.7 (+0.3 to +1.1) |
| main fight, split out | gets players back | 58 | 54 | 15.5 | 13.8 | -1.7 (-7.5 to +4.5) |
| main fight, split out | faces them | 77 | 73 | 87.4 | 87.0 | -0.4 (-5.3 to +4.3) |
| main fight, split out | elsewhere | 3293 | 612 | 51.1 | 51.2 | +0.1 (-0.3 to +0.4) |
| answer to a split | gets players back | 38 | 36 | 15.4 | 13.2 | -2.3 (-9.6 to +6.2) |
| answer to a split | faces them | 63 | 62 | 85.1 | 87.3 | +2.2 (-2.3 to +6.7) |
| answer to a split | elsewhere | 2863 | 776 | 53.0 | 51.9 | -1.1 (-2.7 to +0.4) |

(The "under two net" rows by kind are in `m7_res.txt`: -1.3, +0.6, -0.7, none clear.)

**Condition 2 is not met.**
- Both sides are within 2 points of what they won (-1.1 and -0.4), and neither is clear of nought, on 189 and 262 matches.
- No kind's side reaches 3 points clear. The widest, the answer to a split, are -2.3 and +2.2 on 36 and 62 matches, with ranges about 15 points
  wide.
- The team about to get players back is not priced too low at the window's end: it stands at 13% and wins 12%.
- Fable's expectation (both within 2 points, not clear) holds. The "if anything" lean it gave, that the team about to get players back wins a
  little more than priced, does not show: -1.1 (-4.0 to +1.6).
- The only clear cell is numbers after kills elsewhere: +0.7 (+0.3 to +1.1) on 863 matches, well under the 3-point line.

**Moments** (the largest gaps on each side; the window's end, the res, and the net players back):
- Book v hook, hook "fall to footmen" at 16:20 (https://gvg.report/report/19f38ea6-59d3-5264-a5a1-8ae0fea2e640#map). The window ends at 17:50,
  the res is 18:00 with hook 6 back net. Priced 2.4 at 17:50; hook won.
- The same match, Book "stay and kill" at 16:58. The window ends at 17:58; priced 97.6 at 17:58; Book lost.
- Apes v True, True "one defender" at 10:52 (https://gvg.report/report/0b6d6241-6bf7-5ff8-a863-d460d4b165f6#map). The window ends at 11:52,
  the res is 12:00 with True 7 back net. Priced 6.3; True won.
- One v Dz, One "stay and kill" at 2:52 (https://gvg.report/report/a3bd5b54-4a0b-513b-a061-3e5d1657a445#map). The window ends at 3:52, the
  res is 4:00 with Dz 6 back net. Priced 97.6; One lost.

These are the late step of R-1012 (Book v Fun at 1:55 is the same shape). They are real and rare: on average they do not bend the ruler.
