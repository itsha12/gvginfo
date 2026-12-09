# Round 6's tables, from the trial's record (trial 48212458658, round-6 0ac5f4e3, 9 December 2026)

From the trial's plays file (GitHub run 48212458658, artifact `plays`), switch off (the fights as the engine groups them today). 1,010 matches
read; the 3 games kept as tests only are left out of every figure (R-866), so 1,007. Development-set checks of the same tables against the new
grouping: `r6-tables-switch.md` beside this file. Nothing here is a finding and there is no win chance. Every figure has its range. The scripts
and every full table are in `round6-tables/` beside this file (krtable7.py from the old co-ordinator's r6-killrate folder; h2h12.py, even2.py,
counted_wrap.py, which leaves out the test-only games).

**The 7 on 8 rates (item 3b) are not in this round.** Item 3b, a numbers advantage from kills, is not built on any branch. By the round's list it
is built after item 3 is read at this trial. The nearest figures here are the "a player up" rows of Table 1.

## Table 1. The monk ratio table: his rows, with the "a player up" rows

*Made on the fights as the engine groups them today. Checked on 82 matches against the new grouping: none of your rows moves beyond its range.*

Each: our kills a minute / theirs on us in the same seconds, the edge with its 90% range (drawing whole matches again), [seconds, matches]; *thin* = under 30 matches. The old figures are by kills ahead so far; the new ones hold strength level (within 200) and look at the monks' death penalty. A reading of the stored matches, not a finding; no win chance.

### Every fight with hits between the teams (1007 matches)

**five on three at eight on eight**: 0.72 / 0.46, edge +0.26 (+0.23 to +0.30) [194,826 s, 711 m]
- old, by kills ahead: behind or level: -0.40 (-0.47 to -0.34) [101,572, 594]; 1 to 3 up: +0.57 (+0.49 to +0.66) [45,981, 456]; 4 or more up: +1.40 (+1.28 to +1.51) [47,273, 402]
- by strength: weaker by 200+: -0.56 (-0.67 to -0.46) [64,199, 365]; within 200: +0.23 (+0.16 to +0.29) [60,353, 186]; stronger by 200+: +1.04 (+0.94 to +1.15) [70,274, 368]
- level strength, no death penalty on either side's monks: 0.44 / 0.31, edge +0.13 (+0.08 to +0.20) [31,695 s, 154 m]
- level strength, their monks 1 to 15, ours none: 0.91 / 0.20, edge +0.70 (+0.51 to +0.91) [9,730 s, 102 m]
- level strength, their monks 16 or more, ours none: 1.26 / 0.18, edge +1.08 (+0.84 to +1.36) [6,946 s, 66 m]
- level strength, ours 1 to 15, theirs none: 0.28 / 0.81, edge -0.52 (-0.73 to -0.32) [5,504 s, 79 m]
- what the other side usually holds in those seconds: 2 / 3 or more 44%; 1 / 3 or more 23%; 2 / 2 (2 to 2.5) 7%

**five on three at eight on eight, a player up**: 0.91 / 0.10, edge +0.82 (+0.75 to +0.88) [75,802 s, 612 m]
- level strength, no death penalty on either side's monks: 0.48 / 0.08, edge +0.40 (+0.31 to +0.50) [12,757 s, 129 m]
- level strength, their monks 1 to 15, ours none: 0.96 / 0.08, edge +0.88 (+0.62 to +1.14) [5,040 s, 83 m]
- level strength, their monks 16 or more, ours none: 1.33 / 0.08, edge +1.25 (+0.98 to +1.61) [3,165 s, 53 m]
- level strength, ours 1 to 15, theirs none: 0.32 / 0.19, edge +0.13 (-0.10 to +0.39) [1,887 s, 53 m]

**five on two**: 1.72 / 0.60, edge +1.12 (+1.02 to +1.23) [98,730 s, 906 m]
- old, by kills ahead: behind or level: -0.44 (-0.57 to -0.30) [41,338, 585]; 1 to 3 up: +1.51 (+1.33 to +1.69) [21,519, 598]; 4 or more up: +2.69 (+2.51 to +2.85) [35,873, 682]
- by strength: weaker by 200+: -0.11 (-0.34 to +0.09) [26,029, 358]; within 200: +0.94 (+0.77 to +1.16) [27,445, 247]; stronger by 200+: +1.94 (+1.72 to +2.18) [45,256, 575]
- level strength, no death penalty on either side's monks: 1.38 / 0.54, edge +0.84 (+0.69 to +1.00) [12,582 s, 217 m]
- level strength, their monks 1 to 15, ours none: 2.44 / 0.29, edge +2.15 (+1.71 to +2.62) [4,386 s, 137 m]
- level strength, their monks 16 or more, ours none: 2.91 / 0.18, edge +2.73 (+2.22 to +3.42) [2,685 s, 72 m]
- level strength, ours 1 to 15, theirs none: 0.89 / 1.34, edge -0.45 (-1.06 to +0.13) [3,353 s, 85 m]
- what the other side usually holds in those seconds: 2.5 or over / 3 or more 23%; 2.5 or over / 2 (2 to 2.5) 14%; 2 / 3 or more 10%

**five on two, a player up**: 2.21 / 0.22, edge +1.99 (+1.87 to +2.12) [60,782 s, 900 m]
- level strength, no death penalty on either side's monks: 1.54 / 0.18, edge +1.35 (+1.18 to +1.57) [8,160 s, 216 m]
- level strength, their monks 1 to 15, ours none: 2.77 / 0.09, edge +2.68 (+2.27 to +3.12) [3,336 s, 127 m]
- level strength, their monks 16 or more, ours none: 3.19 / 0.06, edge +3.13 (+2.53 to +3.83) [1,879 s, 71 m]
- level strength, ours 1 to 15, theirs none: 1.04 / 0.45, edge +0.59 (+0.11 to +1.04) [1,726 s, 71 m]

**two on one, three on two**: 0.27 / 0.36, edge -0.08 (-0.13 to -0.04) [113,965 s, 684 m]
- old, by kills ahead: behind or level: -0.28 (-0.34 to -0.23) [76,556, 646]; 1 to 3 up: +0.16 (+0.11 to +0.21) [25,701, 326]; 4 or more up: +0.69 (+0.56 to +0.84) [11,708, 256]
- by strength: weaker by 200+: -0.49 (-0.57 to -0.40) [34,072, 384]; within 200: -0.09 (-0.15 to -0.03) [45,029, 204]; stronger by 200+: +0.33 (+0.24 to +0.40) [34,864, 351]
- level strength, no death penalty on either side's monks: 0.18 / 0.18, edge +0.00 (-0.05 to +0.05) [24,368 s, 157 m]
- level strength, their monks 1 to 15, ours none: 0.25 / 0.20, edge +0.05 (-0.10 to +0.21) [3,893 s, 60 m]
- level strength, their monks 16 or more, ours none: 1.64 / 0.00, edge +1.64 (+0.97 to +2.51) [475 s, 24 m] *thin*
- level strength, ours 1 to 15, theirs none: 0.13 / 0.47, edge -0.34 (-0.60 to -0.18) [5,978 s, 92 m]
- what the other side usually holds in those seconds: 1 / 1 (1 to 1.5) 28%; 0 / 1 (1 to 1.5) 13%; 1 / 2 (2 to 2.5) 12%

**two on one, three on two, a player up**: 0.41 / 0.05, edge +0.36 (+0.30 to +0.41) [35,525 s, 559 m]
- level strength, no death penalty on either side's monks: 0.22 / 0.03, edge +0.20 (+0.12 to +0.29) [7,013 s, 121 m]
- level strength, their monks 1 to 15, ours none: 0.46 / 0.06, edge +0.40 (+0.13 to +0.82) [1,039 s, 39 m]
- level strength, their monks 16 or more, ours none: 1.00 / 0.00, edge +1.00 (+0.46 to +1.55) [300 s, 15 m] *thin*
- level strength, ours 1 to 15, theirs none: 0.26 / 0.15, edge +0.11 (-0.14 to +0.35) [1,617 s, 45 m]

**three on two with two monks holding**: 0.17 / 0.48, edge -0.31 (-0.36 to -0.25) [108,627 s, 781 m]
- old, by kills ahead: behind or level: -0.51 (-0.58 to -0.45) [73,844, 751]; 1 to 3 up: +0.01 (-0.04 to +0.07) [20,779, 369]; 4 or more up: +0.32 (+0.20 to +0.42) [14,004, 274]
- by strength: weaker by 200+: -0.65 (-0.76 to -0.56) [33,820, 455]; within 200: -0.28 (-0.35 to -0.21) [41,876, 224]; stronger by 200+: +0.02 (-0.06 to +0.09) [32,931, 412]
- level strength, no death penalty on either side's monks: 0.08 / 0.27, edge -0.18 (-0.24 to -0.14) [22,750 s, 185 m]
- level strength, their monks 1 to 15, ours none: 0.34 / 0.20, edge +0.14 (-0.04 to +0.34) [5,135 s, 86 m]
- level strength, their monks 16 or more, ours none: 0.80 / 0.24, edge +0.56 (+0.17 to +0.99) [1,276 s, 47 m]
- level strength, ours 1 to 15, theirs none: 0.07 / 0.64, edge -0.57 (-0.80 to -0.40) [6,396 s, 121 m]
- what the other side usually holds in those seconds: 1 / 2 (2 to 2.5) 15%; 1 / 3 or more 14%; 0 / 2 (2 to 2.5) 13%

**three on two with two monks holding, a player up**: 0.23 / 0.10, edge +0.14 (+0.09 to +0.18) [35,447 s, 518 m]
- level strength, no death penalty on either side's monks: 0.08 / 0.05, edge +0.04 (-0.01 to +0.09) [9,251 s, 125 m]
- level strength, their monks 1 to 15, ours none: 0.41 / 0.00, edge +0.41 (+0.23 to +0.64) [2,061 s, 63 m]
- level strength, their monks 16 or more, ours none: 1.27 / 0.00, edge +1.27 (+0.80 to +1.77) [567 s, 29 m] *thin*
- level strength, ours 1 to 15, theirs none: 0.00 / 0.25, edge -0.25 (-0.48 to -0.08) [1,418 s, 68 m]

### The main fight, nobody on a split or answering one (958 matches)

**five on three at eight on eight**: 0.70 / 0.51, edge +0.19 (+0.16 to +0.23) [153,599 s, 629 m]
- old, by kills ahead: behind or level: -0.49 (-0.57 to -0.41) [83,835, 513]; 1 to 3 up: +0.59 (+0.50 to +0.69) [34,498, 365]; 4 or more up: +1.42 (+1.29 to +1.54) [35,266, 340]
- by strength: weaker by 200+: -0.71 (-0.84 to -0.60) [51,016, 340]; within 200: +0.19 (+0.11 to +0.25) [47,453, 169]; stronger by 200+: +1.03 (+0.91 to +1.14) [55,130, 324]
- level strength, no death penalty on either side's monks: 0.44 / 0.33, edge +0.11 (+0.05 to +0.17) [26,240 s, 133 m]
- level strength, their monks 1 to 15, ours none: 0.99 / 0.25, edge +0.74 (+0.53 to +0.96) [6,822 s, 82 m]
- level strength, their monks 16 or more, ours none: 1.36 / 0.16, edge +1.20 (+0.83 to +1.61) [4,602 s, 55 m]
- level strength, ours 1 to 15, theirs none: 0.31 / 0.86, edge -0.55 (-0.79 to -0.31) [4,607 s, 70 m]
- what the other side usually holds in those seconds: 2 / 3 or more 53%; 1 / 3 or more 25%; 0 / 3 or more 6%

**five on three at eight on eight, a player up**: 0.93 / 0.09, edge +0.83 (+0.75 to +0.91) [50,642 s, 519 m]
- level strength, no death penalty on either side's monks: 0.50 / 0.09, edge +0.40 (+0.29 to +0.51) [9,531 s, 101 m]
- level strength, their monks 1 to 15, ours none: 1.04 / 0.08, edge +0.97 (+0.64 to +1.29) [3,165 s, 65 m]
- level strength, their monks 16 or more, ours none: 1.59 / 0.04, edge +1.56 (+1.10 to +2.20) [1,695 s, 40 m]
- level strength, ours 1 to 15, theirs none: 0.39 / 0.26, edge +0.13 (-0.15 to +0.49) [1,390 s, 46 m]

**five on two**: 1.75 / 0.70, edge +1.05 (+0.92 to +1.17) [76,130 s, 782 m]
- old, by kills ahead: behind or level: -0.64 (-0.79 to -0.48) [32,854, 446]; 1 to 3 up: +1.58 (+1.36 to +1.80) [16,239, 462]; 4 or more up: +2.79 (+2.56 to +2.99) [27,037, 574]
- by strength: weaker by 200+: -0.40 (-0.68 to -0.16) [18,355, 277]; within 200: +0.86 (+0.65 to +1.09) [20,820, 210]; stronger by 200+: +1.88 (+1.63 to +2.13) [36,955, 500]
- level strength, no death penalty on either side's monks: 1.45 / 0.66, edge +0.79 (+0.60 to +0.98) [9,546 s, 170 m]
- level strength, their monks 1 to 15, ours none: 2.71 / 0.40, edge +2.32 (+1.78 to +2.87) [3,186 s, 105 m]
- level strength, their monks 16 or more, ours none: 2.93 / 0.24, edge +2.69 (+2.18 to +3.64) [2,009 s, 53 m]
- level strength, ours 1 to 15, theirs none: 0.91 / 1.38, edge -0.47 (-1.22 to +0.13) [2,951 s, 70 m]
- what the other side usually holds in those seconds: 2.5 or over / 3 or more 30%; 2.5 or over / 2 (2 to 2.5) 18%; 2 / 3 or more 12%

**five on two, a player up**: 2.48 / 0.25, edge +2.23 (+2.08 to +2.37) [40,283 s, 773 m]
- level strength, no death penalty on either side's monks: 1.76 / 0.24, edge +1.52 (+1.28 to +1.79) [5,297 s, 167 m]
- level strength, their monks 1 to 15, ours none: 3.33 / 0.14, edge +3.19 (+2.70 to +3.74) [2,180 s, 99 m]
- level strength, their monks 16 or more, ours none: 3.43 / 0.10, edge +3.34 (+2.59 to +4.25) [1,241 s, 52 m]
- level strength, ours 1 to 15, theirs none: 1.15 / 0.38, edge +0.77 (+0.20 to +1.22) [1,406 s, 58 m]

**two on one, three on two**: 0.18 / 1.04, edge -0.86 (-1.11 to -0.52) [3,010 s, 207 m]
- old, by kills ahead: behind or level: -1.27 (-1.57 to -0.93) [2,315, 156]; 1 to 3 up: +0.58 (-0.14 to +1.47) [411, 34]; 4 or more up: +0.42 (+0.00 to +0.95) [284, 48]
- by strength: weaker by 200+: -1.24 (-1.69 to -0.73) [1,014, 76]; within 200: -1.22 (-1.63 to -0.78) [1,133, 67]; stronger by 200+: +0.07 (-0.39 to +0.51) [863, 74]
- level strength, no death penalty on either side's monks: 0.42 / 0.69, edge -0.28 (-0.72 to +0.25) [433 s, 37 m]
- level strength, their monks 1 to 15, ours none: -
- level strength, their monks 16 or more, ours none: 0.00 / 0.00, edge +0.00 (+0.00 to +0.00) [2 s, 1 m] *thin*
- level strength, ours 1 to 15, theirs none: 0.00 / 1.61, edge -1.61 (-2.44 to -0.89) [373 s, 28 m] *thin*
- what the other side usually holds in those seconds: 2.5 or over / 3 or more 19%; 1 / 2 (2 to 2.5) 15%; 2.5 or over / 2 (2 to 2.5) 12%

**two on one, three on two, a player up**: 0.53 / 0.00, edge +0.53 (+0.14 to +0.91) [456 s, 65 m]
- level strength, no death penalty on either side's monks: 3.24 / 0.00, edge +3.24 (+0.00 to +6.43) [37 s, 10 m] *thin*
- level strength, their monks 1 to 15, ours none: -
- level strength, their monks 16 or more, ours none: 0.00 / 0.00, edge +0.00 (+0.00 to +0.00) [1 s, 1 m] *thin*
- level strength, ours 1 to 15, theirs none: 0.00 / 0.00, edge +0.00 (+0.00 to +0.00) [67 s, 6 m] *thin*

**three on two with two monks holding**: 0.22 / 1.17, edge -0.95 (-1.16 to -0.75) [13,535 s, 526 m]
- old, by kills ahead: behind or level: -1.42 (-1.63 to -1.21) [10,194, 459]; 1 to 3 up: +0.12 (-0.04 to +0.30) [1,509, 143]; 4 or more up: +0.82 (+0.48 to +1.19) [1,832, 121]
- by strength: weaker by 200+: -1.60 (-1.91 to -1.30) [4,947, 250]; within 200: -1.05 (-1.37 to -0.76) [4,509, 168]; stronger by 200+: -0.04 (-0.28 to +0.21) [4,079, 217]
- level strength, no death penalty on either side's monks: 0.00 / 0.82, edge -0.82 (-1.10 to -0.59) [1,976 s, 113 m]
- level strength, their monks 1 to 15, ours none: 1.07 / 0.61, edge +0.46 (-0.72 to +1.85) [393 s, 39 m]
- level strength, their monks 16 or more, ours none: 0.86 / 0.00, edge +0.86 (+0.00 to +1.77) [140 s, 15 m] *thin*
- level strength, ours 1 to 15, theirs none: 0.00 / 1.16, edge -1.16 (-1.57 to -0.74) [1,244 s, 65 m]
- what the other side usually holds in those seconds: 1 / 3 or more 17%; 2 / 3 or more 15%; 2.5 or over / 3 or more 14%

*On the new grouping this row holds about 60% more seconds and reads about a third milder, in the same direction. It is made again when the fights switch.*

**three on two with two monks holding, a player up**: 0.41 / 0.14, edge +0.28 (+0.07 to +0.49) [2,604 s, 221 m]
- level strength, no death penalty on either side's monks: 0.00 / 0.29, edge -0.29 (-0.63 to +0.00) [408 s, 42 m]
- level strength, their monks 1 to 15, ours none: 1.09 / 0.00, edge +1.09 (+0.00 to +2.37) [220 s, 21 m] *thin*
- level strength, their monks 16 or more, ours none: 0.86 / 0.00, edge +0.86 (+0.00 to +1.49) [70 s, 9 m] *thin*
- level strength, ours 1 to 15, theirs none: 0.00 / 0.00, edge +0.00 (+0.00 to +0.00) [147 s, 20 m] *thin*

## Table 2. Death penalty: H2 and H12, beside the old figures

Read from `tested.dp_reach` on every kill attempt and every death of the trial's record (1007 matches; 31,667 kill attempts, 16,876 deaths). The old figures are the hypotheses' own tests (docs/opus/hypotheses-1.md H2 and hypotheses-2.md H12), which held the fight (H2) or his deaths so far (H12); the new figures are the raw shares, nothing held, so they are a comparison, not the same test. 90% ranges by drawing whole matches again.

**H2: a spike on a player on heavier death penalty kills more often.** Kill share of kill attempts by the target's death penalty band:

| target's band | kill share | against 0 (new, raw) | against 0 (old, the fight held) | attempts, matches |
|---|---|---|---|---|
| boosted | 0.221 (0.208 to 0.234) | -6.3 points (-7.9 to -4.9) | - | 4,888, 658 |
| 0 | 0.284 (0.275 to 0.293) | - | - | 15,281, 1006 |
| -1 to -15 | 0.401 (0.387 to 0.413) | +11.7 points (+10.5 to +12.8) | +7.1 points | 7,011, 957 |
| -16 to -30 | 0.458 (0.439 to 0.478) | +17.4 points (+15.5 to +19.4) | +11.3 points | 2,872, 719 |
| below -30 | 0.552 (0.527 to 0.576) | +26.8 points (+24.2 to +29.1) | +18.6 points | 1,615, 445 |

A team mate on a heavier band within reach of at least half the attackers: kill share 0.307 (0.295 to 0.319) (9,813 attempts) against 0.339 (0.329 to 0.348) (21,854) where none was. Raw, nothing held.

**H12: a player killed at -15% death penalty or worse dies again more often.** His deaths in the 3 minutes after, by his band at the death:

| his band | his deaths in 3 min | against 0 or boosted (new, raw) | old (his deaths so far held) | deaths, matches |
|---|---|---|---|---|
| 0 or boosted | 0.323 (0.309 to 0.338) | - | - | 9,095, 1006 |
| -1 to -15 | 0.383 (0.364 to 0.399) | +0.060 (+0.042 to +0.076) | +0.15 | 4,410, 965 |
| -16 to -30 | 0.395 (0.372 to 0.422) | +0.072 (+0.044 to +0.102) | too few | 2,000, 736 |
| below -30 | 0.381 (0.339 to 0.430) | +0.058 (+0.014 to +0.110) | too few | 1,371, 466 |

Both H2 and H12 are the same, key for key, under the new grouping of the fights (checked on 82 matches): the switch does not touch them.

## Table 3. Seven on seven against eight on eight (fa29-read-2.md (c)) (1007 matches)

Both sides hold the same: seven on seven with four damage and three monks each; eight on eight with five damage and three monks each. Kills made a minute / deaths taken a minute (90% range, whole matches drawn again) [side-seconds, matches, kills]. When both sides hold the same terms a side's kills made equal its deaths taken, so each row is also cut by the stronger and the weaker side (strength gap before the match). A reading of the stored matches, not a finding; no win chance.

#### Every fight with hits between the teams

| row | side | kills made / deaths taken | [side-seconds, matches, kills] |
|---|---|---|---|
| eight on eight, 5 damage / 3 monks each | a side | 0.62 (0.57 to 0.68) / 0.62 (0.57 to 0.68) | [85,632, 275, 884] |
| eight on eight, 5 damage / 3 monks each | the stronger side | 0.97 (0.88 to 1.08) / 0.27 (0.23 to 0.32) | [42,816, 275, 691] |
| eight on eight, 5 damage / 3 monks each | the weaker side | 0.27 (0.23 to 0.32) / 0.97 (0.88 to 1.08) | [42,816, 275, 193] |
| seven on seven, 4 damage / 3 monks each | a side | 0.21 (0.18 to 0.23) / 0.21 (0.18 to 0.23) | [53,124, 427, 183] |
| seven on seven, 4 damage / 3 monks each | the stronger side | 0.28 (0.23 to 0.32) / 0.14 (0.11 to 0.17) | [26,562, 427, 122] |
| seven on seven, 4 damage / 3 monks each | the weaker side | 0.14 (0.11 to 0.17) / 0.28 (0.23 to 0.32) | [26,562, 427, 61] |
| seven on seven, 4 damage / 3 monks each, a runner out on each side | a side | 0.18 (0.13 to 0.21) / 0.18 (0.13 to 0.21) | [20,774, 271, 61] |
| seven on seven, 4 damage / 3 monks each, a runner out on each side | the stronger side | 0.20 (0.14 to 0.27) / 0.15 (0.10 to 0.21) | [10,387, 271, 35] |
| seven on seven, 4 damage / 3 monks each, a runner out on each side | the weaker side | 0.15 (0.10 to 0.21) / 0.20 (0.14 to 0.27) | [10,387, 271, 26] |

**Inside one match** (only the matches holding both rows: the same two teams; ranges drawn over those matches):

| seven on seven | side | matches | eight: kills / deaths | seven: kills / deaths | seven less eight: kills / deaths |
|---|---|---|---|---|---|
| all | a side | 223 | 0.55 (0.51 to 0.59) / 0.55 (0.51 to 0.59) [73,136 s, 672 k] | 0.19 (0.15 to 0.22) / 0.19 (0.15 to 0.22) [30,140 s, 94 k] | -0.36 (-0.41 to -0.32) / -0.36 (-0.41 to -0.32) |
| all | the stronger side | 223 | 0.82 (0.73 to 0.89) / 0.29 (0.24 to 0.34) [36,568 s, 497 k] | 0.23 (0.18 to 0.28) / 0.15 (0.10 to 0.20) [15,070 s, 57 k] | -0.59 (-0.67 to -0.50) / -0.14 (-0.20 to -0.08) |
| all | the weaker side | 223 | 0.29 (0.24 to 0.34) / 0.82 (0.73 to 0.89) [36,568 s, 175 k] | 0.15 (0.10 to 0.20) / 0.23 (0.18 to 0.28) [15,070 s, 37 k] | -0.14 (-0.20 to -0.08) / -0.59 (-0.67 to -0.50) |
| a runner out on each side | a side | 162 | 0.53 (0.47 to 0.59) / 0.53 (0.47 to 0.59) [53,800 s, 473 k] | 0.17 (0.13 to 0.23) / 0.17 (0.13 to 0.23) [12,702 s, 37 k] | -0.35 (-0.42 to -0.28) / -0.35 (-0.42 to -0.28) |
| a runner out on each side | the stronger side | 162 | 0.75 (0.66 to 0.84) / 0.30 (0.25 to 0.37) [26,900 s, 338 k] | 0.18 (0.11 to 0.25) / 0.17 (0.10 to 0.25) [6,351 s, 19 k] | -0.57 (-0.68 to -0.48) / -0.13 (-0.22 to -0.03) |
| a runner out on each side | the weaker side | 162 | 0.30 (0.25 to 0.37) / 0.75 (0.66 to 0.84) [26,900 s, 135 k] | 0.17 (0.10 to 0.25) / 0.18 (0.11 to 0.25) [6,351 s, 18 k] | -0.13 (-0.22 to -0.03) / -0.57 (-0.68 to -0.48) |

**Across matches** (seven less eight, every match in each row):

| seven on seven | side | kills made | deaths taken |
|---|---|---|---|
| all | a side | -0.41 (-0.47 to -0.36) | -0.41 (-0.47 to -0.36) |
| all | the stronger side | -0.69 (-0.82 to -0.59) | -0.13 (-0.18 to -0.08) |
| all | the weaker side | -0.13 (-0.18 to -0.08) | -0.69 (-0.82 to -0.59) |
| a runner out on each side | a side | -0.44 (-0.51 to -0.38) | -0.44 (-0.51 to -0.38) |
| a runner out on each side | the stronger side | -0.77 (-0.90 to -0.66) | -0.12 (-0.18 to -0.06) |
| a runner out on each side | the weaker side | -0.12 (-0.18 to -0.06) | -0.77 (-0.90 to -0.66) |

**The lower monk's energy band** (the side's own lower backline monk; share of side-seconds):

- eight on eight, 5 damage / 3 monks each, now: 29 to 38 35.1%; 39 and over 32.4%; 13 to 28 25.3%; not read 4.3%; 12 or under 2.9%
- eight on eight, 5 damage / 3 monks each, at the state's start: 39 and over 33.3%; 29 to 38 27.8%; 13 to 28 18.9%; not read 18.0%; 12 or under 1.9%
- seven on seven, 4 damage / 3 monks each, now: 39 and over 35.4%; 29 to 38 33.6%; 13 to 28 22.6%; not read 5.0%; 12 or under 3.4%
- seven on seven, 4 damage / 3 monks each, at the state's start: 39 and over 34.0%; 29 to 38 32.4%; 13 to 28 21.0%; not read 9.8%; 12 or under 2.9%
- seven on seven, 4 damage / 3 monks each, a runner out on each side, now: 29 to 38 36.6%; 39 and over 34.6%; 13 to 28 21.7%; not read 4.4%; 12 or under 2.7%
- seven on seven, 4 damage / 3 monks each, a runner out on each side, at the state's start: 29 to 38 35.9%; 39 and over 33.5%; 13 to 28 20.8%; not read 7.1%; 12 or under 2.7%

#### The main fight, nobody on a split or answering one

| row | side | kills made / deaths taken | [side-seconds, matches, kills] |
|---|---|---|---|
| eight on eight, 5 damage / 3 monks each | a side | 0.63 (0.58 to 0.68) / 0.63 (0.58 to 0.68) | [81,588, 267, 851] |
| eight on eight, 5 damage / 3 monks each | the stronger side | 0.98 (0.88 to 1.09) / 0.27 (0.23 to 0.32) | [40,794, 267, 666] |
| eight on eight, 5 damage / 3 monks each | the weaker side | 0.27 (0.23 to 0.32) / 0.98 (0.88 to 1.09) | [40,794, 267, 185] |
| seven on seven, 4 damage / 3 monks each | a side | 0.19 (0.15 to 0.22) / 0.19 (0.15 to 0.22) | [32,296, 356, 101] |
| seven on seven, 4 damage / 3 monks each | the stronger side | 0.24 (0.18 to 0.29) / 0.14 (0.10 to 0.18) | [16,148, 356, 64] |
| seven on seven, 4 damage / 3 monks each | the weaker side | 0.14 (0.10 to 0.18) / 0.24 (0.18 to 0.29) | [16,148, 356, 37] |
| seven on seven, 4 damage / 3 monks each, a runner out on each side | a side | 0.17 (0.13 to 0.21) / 0.17 (0.13 to 0.21) | [18,630, 249, 53] |
| seven on seven, 4 damage / 3 monks each, a runner out on each side | the stronger side | 0.20 (0.14 to 0.27) / 0.14 (0.09 to 0.20) | [9,315, 249, 31] |
| seven on seven, 4 damage / 3 monks each, a runner out on each side | the weaker side | 0.14 (0.09 to 0.20) / 0.20 (0.14 to 0.27) | [9,315, 249, 22] |

**Inside one match** (only the matches holding both rows: the same two teams; ranges drawn over those matches):

| seven on seven | side | matches | eight: kills / deaths | seven: kills / deaths | seven less eight: kills / deaths |
|---|---|---|---|---|---|
| all | a side | 202 | 0.56 (0.51 to 0.60) / 0.56 (0.51 to 0.60) [66,678 s, 618 k] | 0.19 (0.15 to 0.23) / 0.19 (0.15 to 0.23) [19,954 s, 62 k] | -0.37 (-0.43 to -0.31) / -0.37 (-0.43 to -0.31) |
| all | the stronger side | 202 | 0.82 (0.73 to 0.90) / 0.29 (0.25 to 0.35) [33,339 s, 456 k] | 0.22 (0.17 to 0.29) / 0.15 (0.09 to 0.22) [9,977 s, 37 k] | -0.60 (-0.70 to -0.50) / -0.14 (-0.21 to -0.07) |
| all | the weaker side | 202 | 0.29 (0.25 to 0.35) / 0.82 (0.73 to 0.90) [33,339 s, 162 k] | 0.15 (0.09 to 0.22) / 0.22 (0.17 to 0.29) [9,977 s, 25 k] | -0.14 (-0.21 to -0.07) / -0.60 (-0.70 to -0.50) |
| a runner out on each side | a side | 149 | 0.54 (0.48 to 0.59) / 0.54 (0.48 to 0.59) [48,236 s, 435 k] | 0.18 (0.12 to 0.25) / 0.18 (0.12 to 0.25) [10,986 s, 33 k] | -0.36 (-0.43 to -0.28) / -0.36 (-0.43 to -0.28) |
| a runner out on each side | the stronger side | 149 | 0.78 (0.69 to 0.88) / 0.30 (0.24 to 0.37) [24,118 s, 314 k] | 0.19 (0.11 to 0.27) / 0.17 (0.11 to 0.26) [5,493 s, 17 k] | -0.60 (-0.71 to -0.47) / -0.13 (-0.21 to -0.03) |
| a runner out on each side | the weaker side | 149 | 0.30 (0.24 to 0.37) / 0.78 (0.69 to 0.88) [24,118 s, 121 k] | 0.17 (0.11 to 0.26) / 0.19 (0.11 to 0.27) [5,493 s, 16 k] | -0.13 (-0.21 to -0.03) / -0.60 (-0.71 to -0.47) |

**Across matches** (seven less eight, every match in each row):

| seven on seven | side | kills made | deaths taken |
|---|---|---|---|
| all | a side | -0.44 (-0.50 to -0.38) | -0.44 (-0.50 to -0.38) |
| all | the stronger side | -0.74 (-0.87 to -0.64) | -0.13 (-0.19 to -0.08) |
| all | the weaker side | -0.13 (-0.19 to -0.08) | -0.74 (-0.87 to -0.64) |
| a runner out on each side | a side | -0.46 (-0.53 to -0.39) | -0.46 (-0.53 to -0.39) |
| a runner out on each side | the stronger side | -0.78 (-0.91 to -0.67) | -0.13 (-0.19 to -0.07) |
| a runner out on each side | the weaker side | -0.13 (-0.19 to -0.07) | -0.78 (-0.91 to -0.67) |

**The lower monk's energy band** (the side's own lower backline monk; share of side-seconds):

- eight on eight, 5 damage / 3 monks each, now: 29 to 38 35.1%; 39 and over 32.3%; 13 to 28 25.6%; not read 4.1%; 12 or under 3.0%
- eight on eight, 5 damage / 3 monks each, at the state's start: 39 and over 33.1%; 29 to 38 27.6%; 13 to 28 18.9%; not read 18.4%; 12 or under 2.0%
- seven on seven, 4 damage / 3 monks each, now: 39 and over 35.9%; 29 to 38 33.7%; 13 to 28 22.2%; not read 4.7%; 12 or under 3.5%
- seven on seven, 4 damage / 3 monks each, at the state's start: 39 and over 33.8%; 29 to 38 32.9%; 13 to 28 21.3%; not read 8.7%; 12 or under 3.3%
- seven on seven, 4 damage / 3 monks each, a runner out on each side, now: 29 to 38 37.0%; 39 and over 33.8%; 13 to 28 22.4%; not read 3.8%; 12 or under 2.9%
- seven on seven, 4 damage / 3 monks each, a runner out on each side, at the state's start: 29 to 38 35.9%; 39 and over 32.9%; 13 to 28 21.6%; not read 6.8%; 12 or under 2.9%

