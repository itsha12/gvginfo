# 45. The price review (R-946, R-963, R-964): the logic pass, the checks of both prices, the candidates

State on 2 December 2026. Stored data only: no play moved. Engine files changed on `reading-price`: `model.py`, `features.py`, `cache.py`
(the win model's table gains five columns; nothing a play is built from). Read with DEFINITIONS, "Similar cases" (the price).

## The commands (the checks are one command now)
- `python3 model.py checks --price "<name>=<series file>" [--price ...] [--tables <folder>] [--exact] [--json <out>]`: every price given goes
  through the same checks on the same matches, to 28:00: the table below, the calibration by stage and strength gap, the held-out test. A
  price is a chance for each team every 5 s (`{"step": 5, "matches": {report id: {team: [...]}}}`). A price whose two chances do not add
  to 100 is read again mirrored. Moves are read over 10 s (the stand-in is kept every 10 s and shows a death or a boost up to one reading
  late); `--exact` reads them over 5 s, which gives the first pass's figures for the win model back to the decimal (the port's check).
- `python3 model.py standin-series <plays file> <out.json.gz>`: the stand-in's chance on the same 5 s grid (its own fit and position, as
  `cases.py winchance`; the other team's chance is 100 less it).
- `python3 model.py candidates <out folder> [--price "the stand-in=<file>"] [--only ...] [--tables <folder>] [--first N]`: every candidate
  of `model.VARIANTS` fitted without each of the 10 fixed groups of matches, calibrated by minute from its own held-out chances, written
  as a price, then all through `checks`. On GitHub at a checkpoint, never in a chat. `--first N` is a test of the code only.
- `python3 features.py time-down`: how long a dead player stays down (`data/benchmarks/time_down.json`; in the cache's key).
- The two prices of run 46674645824 are kept on the branch `winmodel-series` (the win model's and the stand-in's series). The tables of
  that run are in its `prep` artifact, expired on GitHub and kept on his computer: `--tables` reads such a folder.

## Both prices through the same checks (1,009 matches, 166,577 readings a team; 2 matches have no winner recorded)
"Gap" is the share that won less what the price said, with a 90% range from drawing matches again.

| Check | The stand-in | The win model | Verdict |
|---|---|---|---|
| Symmetry | Mirrors by its build | Off 100 by 3+ in 7.9% of readings, 5+ in 3.7% | The win model is to be mirrored: mirrored it tests a hair better (below) |
| Strength | One constant part | One constant part | Both pass |
| Jumps (8+ points in 10 s) | 1,710 (2.1% of steps); 4% undone within 15 s | 4,843 (5.9%); 21% undone | The win model is jumpy; the stand-in is calm because it knows less |
| Lag (a 30 s move against the next) | Correlation +0.076; after a move of 15+ it goes on by 2.4 of 19.2 | -0.118; it takes back 2.7 of 22.4 | The stand-in lags a little; the win model over-reacts |
| A boost coming | 30 to 60 s away +0.9 (-0.3 to +2.2); 0 to 30 s +1.5 (+0.1 to +2.9) | +1.5 (+0.4 to +2.7); +2.5 (+1.0 to +3.8) | Both owe a point or two in the last minute (R-966) |
| A boost landing | +5.4 where none was held; +6.7 even on morale, +8.3 behind, +3.9 ahead; +0.8 where boosted already | +5.1; +7.7, +7.3, +3.3; +0.1 | The two agree: his "10" is near the even case |
| A death, then a res | +1.4 at the death, +1.1 once he is up (it prices only his death penalty); the 60 s after -1.3 (-2.2 to -0.4) | +2.2 (10 s read; 4.9 at 5 s), +0.9 once up; -1.2 (-2.2 to -0.2) | Both take back about a point too much (R-965) |
| A death, he stays down | The 20 s after: gap -3.7 (-4.4 to -3.0) | -0.4 (-1.1 to +0.4) | The stand-in does not price a player being down; the win model passes |
| The fight state flicker | Moves 0.4 (it does not read the fight) | 735 swings; 2.0 on average, 5.4 at the 90th percentile | Smooth the input |
| A fight being lost | Fight state -0.5 or lower: -4.0 (-4.7 to -3.4); from minute 20 -3.8 (-6.0 to -1.5) | -1.9 (-2.6 to -1.2); from minute 20 -3.9 (-6.3 to -1.8) | The stand-in is blind to it; the win model is too kind late |
| NPC worth late (R-968) | One knight down, minute 24 on: -10.6 (-24.0 to +1.7; 41 matches) | -11.4 (-24.2 to +3.3; 42) | Not shown either way: too few matches |
| The start level | Favoured 50 to 55%: won 56.0%; 55 to 60: 58.0; 60 to 70: 69.9; 70 to 85: 83.5; 85+: 96.7 | 58.7; 60.7; 68.3; 77.1; 95.7 | The stand-in undersells the favourite at 70 to 85% by some 6 points; the win model's start holds |

## Calibration by stage and strength gap (the stronger team's side: said, won, gap)
| Stage | Strength gap | The stand-in | The win model | Matches |
|---|---|---|---|---|
| 0 to 5 min | any | 79.6, 82.1, +2.5 (+1.2 to +4.3) | 82.0, 82.1, +0.1 (-1.3 to +1.8) | 1,009 |
| 0 to 5 min | 250 or more | 87.7, 91.1, +3.3 (+1.6 to +4.7) | 90.5, 91.1, +0.6 (-1.2 to +1.9) | 676 |
| 5 to 10 min | any | 79.8, 78.8, -0.9 (-2.7 to +1.0) | 80.7, 78.9, -1.8 (-3.7 to +0.1) | 920 |
| 10 to 18 min | any | 75.3, 73.4, -1.9 (-4.5 to +0.7) | 76.0, 73.4, -2.6 (-5.4 to -0.2) | 556 |
| 18 to 24 min | any | 72.7, 70.0, -2.8 (-6.4 to +0.7) | 73.4, 70.0, -3.4 (-6.9 to -0.1) | 289 |
| 24 to 28 min | any | 68.9, 64.9, -4.0 (-8.5 to +0.2) | 69.4, 64.9, -4.4 (-9.4 to -0.7) | 170 |
| The whole match | under 100 | 56.6, 56.8, +0.2 (-5.5 to +6.8) | 57.0, 56.8, -0.2 (-5.9 to +6.6) | 138 |
| The whole match | 100 to 250 | 67.9, 65.0, -3.0 (-8.1 to +2.2) | 68.6, 65.0, -3.6 (-8.4 to +1.3) | 195 |
| The whole match | 250 or more | 87.3, 88.0, +0.7 (-1.3 to +2.5) | 89.2, 88.0, -1.2 (-3.3 to +0.7) | 676 |

Read: both prices say too much for the stronger team as the match goes on (2 to 4 points from minute 10), the win model a little more:
a long match is evidence the weaker team is holding, and neither price has learnt it fully (the win model has the clock only as one
curve and two pairs). Even games are priced right at every stage. The command prints every cell (stage by gap band).

## The held-out test (111,246 readings every 15 s, the same for every price; log loss, lower is better)
| Price | Log loss | Brier | 0 to 5 | 5 to 10 | 10 to 18 | 18 to 24 | 24 to 28 min | Gain over the stand-in (90% range) |
|---|---|---|---|---|---|---|---|---|
| The stand-in | 0.3604 | 0.1136 | 0.3598 | 0.3384 | 0.3713 | 0.3905 | 0.3666 | |
| The win model | 0.3487 | 0.1110 | 0.3489 | 0.3260 | 0.3574 | 0.3854 | 0.3495 | +0.0117 (+0.0011 to +0.0217): beats it |
| The win model, mirrored | 0.3483 | 0.1109 | 0.3487 | 0.3257 | 0.3569 | 0.3843 | 0.3474 | +0.0121 (+0.0015 to +0.0222): beats it |

The win model as it stands already foretells who wins better than the stand-in, at every stage, and the range is clear of nought, though
not by much. Cautions: the win model's calibration by minute is made from its own held-out chances over all the matches, the stand-in
has none; and the stand-in is fitted on the positions of plays, the win model on every 15 s. Each candidate is set against the same line.

## The missed opening cap, at its root
- The replay's flag list holds caps with no player (`[561, "flagstand_captured", null]` in Men v HC, 0:56, where both runners were at the
  stand inside one second), and `state._flag` keeps only caps whose player has a team. Every reader of `st.caps` loses them: the
  scoreboard's stand and boost clock (the win model), and `jobs.py` and `moments.py` (the plays).
- All stored matches: 141 of 8,787 caps have no player, in 76 of 1,015 matches; 122 of them in the first five minutes. In 103 one team
  alone has a flag carrier within 600 of the stand at that second; in 27 both teams have (the race of the opening); in 11 nobody has. Where
  a boost can be seen 120 s on and a carrier stood near (24), the nearest carrier's team is the team boosted in 23.
- The fix, not built (it moves plays: his word first): a cap with no player is given to the one team with a carrier at the stand; where
  both or neither stand there, to the team that takes the boost 120 s on or holds the stand at the next named cap; a cap that still has no
  team stops the run (R-460). Plays move in up to 76 matches (their opening flag plays and whatever reads the stand after them).

## The candidates (built, not fitted)
Five columns in every table (`features.PRICE_CANDIDATES`, kept apart from the learning report's one-at-a-time candidates) and seven
variants (`model.VARIANTS`), each in the place of the input it replaces, its corrections and chosen pairs carried over:
1. `as it is`: the win model fitted the same way, the line the others are set against. `rows after 28:00 cut`: its rows from 28:00 left
   out of training (the replay runs on with a whole team read as dead).
2. `morale in two` (R-966): `dp_diff` and `boost_diff` in the place of `morale_diff` (at every reading the two add to it).
3. `usual time down` (R-965): `down_usual_diff_s` in the place of `down_diff_s`. Measured on 1,012 matches: a dead player with a living
   teammate within casting range is usually down 69 s with 110 s to the base res, 56 s with 70, 37 s with 40; with nobody near, 105, 69 and
   42 s. The res skills left to his team are not read (no record of them is kept): to add if this candidate helps.
4. `fight state smoothed`: the middle of the fight state's last three readings (no one-reading swing passes).
5. `fight in a base` (R-946's list): `fight_base` (+1 own main group in the enemy's home, -1 the enemy's in ours) with the pairs
   `fight_base` and `res_in`, `fight_base` and `fight_state`. Men v HC from 26:10 reads +1 for Men.
6. `all together`. The mirrored reading of every one of them comes from `checks` with no fit.
- Tested here: the columns on Men v HC (every reading), and the whole path (fit, calibration, series, checks) on 60 matches with the
  stored tables, which hold none of the new columns (so only variants 1 ran). That is a test of the code, not a result.
- To run them (a checkpoint, GitHub): the prepare job of a Train batch on `reading-price` (the tables are built again: the measurement
  key changed), then `model.py candidates /tmp/cand --price "the stand-in=<the series on winmodel-series>"`. 70 fits. It needs a workflow
  (the Background lane's): none runs "prepare, then one command" from a branch today.
- Not built: the monks' energy, a split standing in a base, which NPC was lost by the clock (R-946's list): after the first run shows
  what the five are worth.

## The first worked example, in parts (his question, R-967)
MBP v Crew 18:46 (b2611ae9), the stand-in's price, 60 nearest like spots a call:
- Held off: 0.47 kills, 0.25 deaths, flag lead -0.69, plain result -2.5 at 60 s, adjusted worth -0.8; chance at the start 67.6%.
- A runner sent at once: 0.22 kills, 0.15 deaths, flag lead -0.53, plain -2.4, worth -4.1; chance at the start 55.8%. MBP's own start 81.8%.
- So the plain results are equal and the 3.3 points are the adjustment to MBP's spot from two groups 12 points apart: the selection rule fails.
- The 60 s read is mid-exchange. Where a runner was sent at once: their run 44 s, ours off 7 s after theirs and 69 s long, our flag in 29 s
  after theirs. The enemy holds the stand in 36 of 60 at 60 s, 29 at 90, 25 at 120, 18 at 150; flag lead change -0.53 at 60 s, -0.22 at
  150 s; plain result -2.4 at 60 s, -0.7 at 120 s, +1.5 at 180 s (held off: -2.5, +0.4, +0.8). Built by the Sentences lane (R-967).

## The two walks (R-964)
- Men v HC fab6db23 (HC won on Lord damage). Men's chance: 19 steps of 8+ points in 5 s (a match's median is 2). 0:50 +18.7 as HC's 7 Monk
  dies, 0:55 -12.6 as he is up (the same at 6:25 and 12:15); 3:00 -28.0 at HC's boost (morale difference +30 to -50: HC carried two deaths'
  penalty, and the morale curve is steepest about even); 13:30 to 26:10 at 70 to 80% on death penalty (HC at 22 deaths) with two archers and a
  knight lost; 26:10 to 26:35 from 71 to 9 as Men loses five players in HC's base and HC's two take the Lord damage lead, the fight state
  against Men from 25:55. Strength: one constant part, never moving. The stand read as nobody's to 4:50: the cap of 0:56 has no player (above).
- hdm v Men 0f1fd794 (Men won on Lord damage). Start 57% for Men on an even strength gap (the builds' Lord damage terms); 2:25 a one-reading
  swing of the fight state, 60 to 46 to 62; 5:55 Men's boost +10.5 at the tick, flat from 5:25 though hdm's runner was stopped at the spawn;
  12:45 two deaths, 64 to 39 to 57 in 10 s; 23:55 hdm's boost -20 at the tick (-16 without the fight state's swing of that reading).

## What follows
1. The run of the candidates at a checkpoint, at his word (above); its table decides which changes the win model keeps.
2. The price is switched only after the checks are shown to him (R-946): the tables above are what is shown.
3. The opening cap's fix, at his word (it moves plays).
4. Then R-947's check (faults against the gap) and the exact-second read of R-967 if the 30 s grid is too coarse.
