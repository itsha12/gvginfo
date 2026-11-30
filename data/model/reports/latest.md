# Learning report, batch 17

Trained on 440 matches (57 new in this batch). Variables in use: 33; build variables from 60 matches, interactions from 40.

## 0. Data integrity

- Lengths repaired: 19 (1f65fd3b 150 s -> 1027 s) (bbef1904 617 s -> 599 s) (36a65ac6 1319 s -> 1294 s) (ba85aafc 811 s -> 793 s) (f9d6932f 235 s -> 218 s) (82fa12be 488 s -> 467 s) (cf2968cd 178 s -> 363 s) (713d9cd0 376 s -> 353 s) (366b75bc 667 s -> 650 s) (90ad5f3b 167 s -> 651 s) (dc8e5146 175 s -> 321 s) (149fbdc6 700 s -> 676 s) (1796f9bc 1679 s -> 1661 s) (681495c7 153 s -> 980 s) (74be0781 247 s -> 231 s) (74e9e7f5 1195 s -> 1178 s) (81c3fba6 337 s -> 320 s) (9b962f38 338 s -> 318 s) (ad5a505f 718 s -> 700 s) 
- Matches with a team's Lord damage not observed (left blank, not zero): 33
- Pit NPCs added from the standard roster (never seen in the replay): 1913 in 434 matches
- Left out of training: 35

## 1. The honest test

**Beats strength alone (clear: the range excludes 0).** Held-out accuracy (matches held out whole), log loss in brackets (lower is better):

- strength only: all 78% (0.479), 0-5 min 83% (0.391), 5-10 min 80% (0.451), 10-15 min 75% (0.549), 15-end min 72% (0.6), matches lasting 15 min+ 74% (0.582), matches even on strength (gap under 200) 66% (0.623)
- glass box: all 83% (0.393), 0-5 min 83% (0.362), 5-10 min 84% (0.352), 10-15 min 82% (0.419), 15-end min 81% (0.476), matches lasting 15 min+ 79% (0.491), matches even on strength (gap under 200) 74% (0.545)
- glass box without corrections: all 82% (0.41), 0-5 min 82% (0.382), 5-10 min 83% (0.37), 10-15 min 82% (0.448), 15-end min 82% (0.473), matches lasting 15 min+ 78% (0.503), matches even on strength (gap under 200) 72% (0.576)
- black box: all 80% (0.582), 0-5 min 82% (0.543), 5-10 min 82% (0.533), 10-15 min 78% (0.632), 15-end min 78% (0.668), matches lasting 15 min+ 76% (0.723), matches even on strength (gap under 200) 68% (0.871)
- By month played (glass box against strength alone, log loss; matches): 2026-09 0.452 v 0.541 (195); 2026-10 0.361 v 0.453 (199); 2026-11 0.287 v 0.331 (46)
- By strength band (glass box against strength alone, log loss; matches): even (gap under 200) 0.545 v 0.623 (127); moderate (200 to 600) 0.372 v 0.483 (232); uneven (600+) 0.076 v 0.072 (81)
- Gain over strength alone (log loss, resampling whole matches): +0.085 (90% range +0.042 to +0.127).
- Cap test on spike_killable_diff (held-out log loss, 440 matches): none 0.3957, 10 points 0.3983, 15 points 0.3977, 20 points 0.3966, 25 points 0.3955; chosen: no cap (no option beat it on unseen matches).
- Pairs (a pair enters the model only if it is among the 8 strongest on each half of the matches, 221 and 219): map_bases_apart with morale_diff.
- Pair test (morale_diff with map_flag_run, map_pit_to_stand, map_bases_apart; morale_total with map_flag_run, map_pit_to_stand, map_bases_apart; held-out log loss, 440 matches): allowed 0.3957, blocked 0.3933; chosen: blocked (it predicts unseen matches better).
- Calibration by minute (held-out predictions on 475 matches; pooled cells joined by straight lines, blended by minute; every win chance below and in the families' prices on the win model goes through it). Predicted -> how often those teams won -> calibrated:
  - 0 to 6 min: 0.6% -> won 1.0% (262 matches) -> 1.0%; 3.3% -> won 4.0% (258 matches) -> 3.9%; 42.6% -> won 41.3% (159 matches) -> 41.3%; 57.4% -> won 59.0% (152 matches) -> 59.0%; 92.5% -> won 94.0% (267 matches) -> 94.0%; 99.4% -> won 99.0% (262 matches) -> 99.0%
  - 6 to 12 min: 0.6% -> won 1.4% (256 matches) -> 1.4%; 3.3% -> won 6.2% (174 matches) -> 6.1%; 43.0% -> won 45.1% (94 matches) -> 45.0%; 57.1% -> won 53.7% (92 matches) -> 53.9%; 92.6% -> won 91.1% (162 matches) -> 91.1%; 99.4% -> won 98.4% (258 matches) -> 98.4%
  - 12 to 18 min: 0.6% -> won 2.5% (139 matches) -> 2.4%; 3.3% -> won 7.8% (104 matches) -> 7.6%; 42.9% -> won 40.9% (58 matches) -> 41.0%; 56.9% -> won 59.7% (60 matches) -> 59.4%; 92.6% -> won 90.2% (94 matches) -> 90.3%; 99.3% -> won 96.3% (139 matches) -> 96.4%
  - 18 to end min: 0.6% -> won 2.9% (114 matches) -> 2.8%; 3.2% -> won 10.6% (82 matches) -> 10.2%; 43.1% -> won 50.4% (38 matches) -> 43.5%; 57.3% -> won 47.1% (38 matches) -> 54.1%; 92.5% -> won 79.2% (78 matches) -> 80.0%; 99.4% -> won 97.3% (117 matches) -> 97.4%

## What changed since the last batch

- No batch before this one to compare with.

## 2. What it leans on

- **morale_diff** 0.75: own minus enemy morale summed over players (boosts +, death penalty -)
- **knights_diff** 0.321: own minus enemy pit knights alive
- **lord_dps_own** 0.2: own build's measured Lord damage per second if all its non-healers were at the Lord
- **lord_dps_enemy** 0.199: enemy build's measured Lord damage per second
- **footmen_lost_diff** 0.196: own minus enemy footmen lost so far (base NPCs, not pit NPCs). Proposed 2026-11-06 from OG comms ([ohno v NwAy]: 'this way we don't lose footmen'); moved in as footmen alive after chunk 4, then counted as losses after chunk 5 (Denning): a footman only enters the replay once something touches it, so 'alive' marked a base that was visited and read backwards (-42 points at +4); deaths are always recorded
- **stand** 0.18: who holds the flag stand: 1 own, 0 nobody, -1 enemy
- **alive_diff** 0.137: own minus enemy players alive
- **spike_killable_diff** 0.135: enemy minus own players within one spike of the other side (DP stacking; 0 unless a spike build is involved)
- **fight_state** 0.134: who is winning the fight now: enemy minus own expected deaths in the next 10 s, from a deaths model that never saw the match (fightstate.py)
- **flag_lead** 0.124: seconds up (+) or down (-) on flags: enemy's response minus own on the next capture exchange
- **archers_diff** 0.121: own minus enemy pit archers alive
- **down_diff_s** 0.114: enemy minus own seconds until all dead players are back (+ = the enemy has more time down)

## 3. The curves in words

Points = win-chance points added to an otherwise even game at each range of the variable.

- **morale_diff** rises from -44.7 to +40.6 points (-485.0..-210.5: -44.7; -154.5..-110.5: -19.5; -79.5..-45.5: -14.7; -15.5..-0.5: -3.4; 0.5..17.5: +5.1; 52.5..90.5: +16.6; 135.5..199.5: +21.7)
- **knights_diff** rises from -21.2 to +21.4 points (-2.0..-1.5: -21.2; -1.5..-0.5: -14.7; -0.5..0.5: -0.1; 0.5..1.5: +15.1; 1.5..2.0: +21.4)
- **lord_dps_own** is flat from +4.9 to +5.0 points (56.3..81.6: +4.9; 84.05..86.9: -5.0; 90.2..91.35: +5.0; 94.75..96.2: -5.0; 96.85..96.95: -5.0; 100.8..106.35: -5.0; 112.15..126.75: +5.0)
- **lord_dps_enemy** is flat from -4.1 to -5.0 points (56.3..81.6: -4.1; 84.05..86.9: +5.0; 90.2..91.35: -5.0; 94.75..96.2: +5.0; 96.85..96.95: +5.0; 100.8..106.35: +5.0; 112.15..126.75: -5.0)
- **footmen_lost_diff** rises from -31.5 to +31.9 points (-4.0..-3.5: -31.5; -3.5..-2.5: -30.4; -2.5..-1.5: -8.4; -1.5..-0.5: -8.0; -0.5..0.5: +0.1; 0.5..1.5: +8.0; 1.5..2.5: +8.1; 2.5..3.5: +30.5; 3.5..4.0: +31.9)
- **stand** rises from -4.9 to +4.9 points (-1.0..-0.5: -4.9; -0.5..0.5: +0.1; 0.5..1.0: +4.9)
- **alive_diff** rises from -25.9 to +18.8 points (-8.0..-6.5: -25.9; -4.5..-3.5: -14.9; -2.5..-1.5: -9.5; -0.5..0.5: +0.1; 1.5..2.5: +9.4; 3.5..4.5: +15.6)
- **spike_killable_diff** rises from -30.7 to +30.6 points (-8.0..-7.5: -30.7; -4.5..-3.5: -13.8; -2.5..-1.5: -6.3; -0.5..0.5: -0.0; 1.5..2.5: +7.2; 3.5..4.5: +14.2; 7.5..8.0: +30.6)
- **fight_state** rises from -9.3 to +11.3 points (-4.16..-0.36: -9.3; -0.16..-0.08: -3.9; -0.04..-0.02: -1.7; -0.01..-0.0: -0.4; 0.01..0.02: +0.2; 0.04..0.08: +2.3; 0.15..0.35: +4.8)
- **flag_lead** rises from -10.8 to +10.1 points (-140.0..-62.5: -10.8; -52.5..-37.5: -2.6; -26.5..-16.5: -1.3; -7.5..-0.5: -0.4; 5.5..14.5: +1.0; 25.5..37.5: +2.1; 52.5..62.5: +3.3)

## 4. What the win model may be missing

**Interaction candidates** (a screen: pairs whose combination seems to matter beyond each alone; untested until held-out matches confirm them; switched on in the model from 40 matches):

- morale_diff with spike_killable_diff (screen 0.124)
- morale_diff with knights_diff (screen 0.121)
- alive_diff with morale_diff (screen 0.121)
- morale_diff with morale_total (screen 0.120)
- down_diff_s with morale_diff (screen 0.119)
- morale_diff with lord_damage_diff (screen 0.118)
- boost_clock with morale_diff (screen 0.117)
- stand with morale_diff (screen 0.117)

**Candidate variables** (proposed variables, tested on unseen matches; log loss, lower is better):

- turtle_diff: 0.393 without, 0.393 with: does not improve yet. own minus enemy share of live players at home (own base or pit). Proposed 2026-11-06 from OG comms ([ohno v One], [ohno v Crew]: 'they are turtling, we have to make a play'); comms_vars.py: teams that turtled 60 s won 3 of 13 times
- no_healer_groups_diff: 0.393 without, 0.393 with: does not improve yet. own minus enemy groups of 2+ with no healer. Proposed 2026-11-06 from OG comms ([ohno v One]: keep a prot and a monk on one side, the Rit and a monk on the other); comms_vars.py: such groups lose players twice as often
- solo_healers_diff: 0.393 without, 0.393 with: does not improve yet. own minus enemy healers with no other own healer within casting range. Proposed 2026-11-06 from OG comms ('solo monk, go on the monk'); Denning: a monk alone has no other monk to support it

**Surprises** (moments where the held-out model was most confident about the team that went on to lose; each points to something the variables don't capture yet):

- NwAy v Men (d6ef0b00) at 25:45: a model that never saw this match gave Men 10.0%, and Men won. Why it thought so: archers_diff -27.6, morale_diff -20.3, flag_lead -10.8, lord_damage_diff & minute -10.0, knights_diff -9.8
- BcS v Book (349561f3) at 16:00: a model that never saw this match gave Book 20.7%, and Book won. Why it thought so: morale_diff -21.0, knights_diff -16.0, team strength +12.0, down_diff_s -11.0, archers_diff +10.5
- hold v Fun (7cb3ef17) at 3:45: a model that never saw this match gave hold 2.0%, and hold won. Why it thought so: alive_diff -38.0, team strength +30.3, morale_diff -23.4, knights_diff -15.6, main_diff -13.2
- Dz v TFS (0881f8b3) at 1:15: a model that never saw this match gave TFS 2.0%, and TFS won. Why it thought so: team strength -46.5, fight_state -6.9, lord_dps_own -5.0, lord_dps_enemy +4.5, alive_diff -4.3
- DMG v Free (d9e8531e) at 17:15: a model that never saw this match gave Free 8.6%, and Free won. Why it thought so: team strength -46.3, morale_diff +22.6, archers_diff -22.5, spike_killable_diff +22.3, knights_diff -22.0
- DMG v chic (933638bc) at 19:00: a model that never saw this match gave chic 11.8%, and chic won. Why it thought so: team strength -22.0, morale_diff -20.7, fight_state -9.4, footmen_lost_diff +9.2, alive_diff -7.8

## 5. Denning's rulings seen through the model

Win chance from a model that never saw the match, 20 s before and 60 s after each ruled moment. Contributions are points for an otherwise even game (the curves' scale).

- hdm v HC (28447c4a) 5:01 (split answered), HC: 33.3% 20 s before -> 49.4% 60 s after (+16.1). After: knights_diff -25.5, morale_diff +14.8, team strength -5.4, stand +5.3
- hdm v HC (28447c4a) 5:01 (split answered), hdm: 66.5% 20 s before -> 50.6% 60 s after (-15.9). After: knights_diff +25.4, morale_diff -13.5, team strength +5.4, stand -5.4
- hdm v HC (28447c4a) 1:02 (split detection), HC: 42.9% 20 s before -> 37.4% 60 s after (-5.5). After: team strength -5.4, stand -5.4, morale_diff +5.0, lord_dps_own -5.0
- hdm v HC (28447c4a) 1:02 (split detection), hdm: 58.4% 20 s before -> 61.0% 60 s after (+2.6). After: team strength +5.4, stand +5.3, lord_dps_own -5.0, lord_dps_enemy +5.0
- hdm v HC (28447c4a) 7:10 (8 monk in base after the pit died), HC: 13.8% 20 s before -> 18.0% 60 s after (+4.2). After: knights_diff -25.5, morale_diff +14.8, lord_exposed_diff -10.8, archers_diff -10.4
- hdm v HC (28447c4a) 7:10 (8 monk in base after the pit died), hdm: 91.9% 20 s before -> 82.0% 60 s after (-9.9). After: knights_diff +25.4, morale_diff -13.5, lord_exposed_diff +10.7, archers_diff +10.5
- hdm v HC (bbef1904) 8:10 (death), HC: 52.6% 20 s before -> 7.2% 60 s after (-45.4). After: down_diff_s -16.5, morale_diff -14.5, alive_diff -9.8, fight_state -9.0
- hdm v HC (bbef1904) 8:10 (death), hdm: 45.2% 20 s before -> 92.7% 60 s after (+47.5). After: morale_diff +17.8, down_diff_s +15.7, alive_diff +11.4, fight_state +10.2
- Men v HC (faec428a) 9:31 (death), HC: 33.2% 20 s before -> 28.1% 60 s after (-5.1). After: knights_diff -14.6, footmen_lost_diff -7.0, stand -5.4, lord_dps_own -5.0
- Men v HC (faec428a) 9:31 (death), Men: 67.3% 20 s before -> 72.2% 60 s after (+4.9). After: knights_diff +14.9, footmen_lost_diff +6.9, stand +5.3, morale_diff +5.0

## 6. The deaths model (what the win model reads as "who is winning the fight")

Each player's chance of dying in the next 10 s, from what happened before the moment (time order enforced), tested on matches it never saw. The win model takes enemy minus own expected deaths from it. It explains no decision and gives no advice: why a player died is the execution reading's answer. AUC = how often a moment that led to a death scores above one that didn't (0.5 = guessing, 1 = perfect).

**deaths** (440 matches, 929429 moments, 28279 results): adds to the simple baseline (AUC 0.927 against 0.788 for health_pct and damage_taken_3s alone).
- **enemies_near** (enemies within 1,500) rises from -23.0 to +26.1 points (0.0..0.5: -23.0; 0.5..1.5: -14.3; 1.5..2.5: -2.4; 2.5..3.5: +1.3; 3.5..4.5: +6.3; 4.5..5.5: +8.3; 5.5..6.5: +13.3; 6.5..7.5: +17.7; 7.5..8.0: +26.1)
- **strength_gap** (own minus enemy team strength) falls from +12.6 to -13.4 points (-1183.0..-577.5: +12.6; -434.5..-355.5: +9.2; -253.0..-171.5: +7.6; -81.0..-4.5: +2.4; 69.0..159.0: -2.6; 243.0..344.0: -5.0; 433.5..577.5: -12.9)
- **allies_near** (allies within 1,500) falls from +20.8 to -7.6 points (0.0..0.5: +20.8; 0.5..1.5: +10.6; 1.5..2.5: +5.8; 2.5..3.5: +0.2; 3.5..4.5: -2.5; 4.5..5.5: -5.4; 5.5..6.5: -6.7; 6.5..7.0: -7.6)
- **local_diff** (allies minus enemies within 2,000) falls from +24.2 to -10.7 points (-8.0..-3.5: +24.2; -2.5..-1.5: +13.3; -0.5..0.5: -6.3; 1.5..2.5: -8.5; 3.5..4.5: +5.0; 5.5..7.0: -10.7)
- **health_pct** (current health %) falls from +39.1 to -4.7 points (1.0..47.5: +39.1; 59.5..67.5: +17.4; 73.5..78.5: +6.8; 82.5..85.5: +2.0; 88.5..91.5: -0.7; 93.5..95.5: -2.7; 97.5..99.5: -3.8)
- **enemy_interrupts** (enemy interrupt skills) falls from +3.4 to -4.9 points (0.0..0.5: +3.4; 0.5..1.5: +16.2; 1.5..2.5: +5.1; 2.5..3.5: +1.5; 3.5..4.5: +1.4; 4.5..5.5: -3.6; 5.5..6.5: -3.7; 6.5..7.5: -8.0; 7.5..9.0: -4.9)
- **dist_own_pit** (distance from its own pit) rises from -3.0 to +10.3 points (4.0..1365.5: -3.0; 2443.5..4160.5: -2.3; 5311.5..6187.5: -3.6; 6856.5..7372.5: -2.7; 7949.5..8614.5: -2.0; 9488.5..10497.5: +0.7; 11681.5..13110.5: +6.9)
- **healers_in_range** (own healers alive within cast range (other than the player)) falls from +6.8 to -0.5 points (0.0..0.5: +6.8; 0.5..1.5: -0.2; 1.5..2.5: -4.8; 2.5..3.0: -0.5)
- **health_ceiling** (maximum health after death penalty, as a share of normal) falls from +17.6 to -4.8 points (0.4..0.69: +17.6; 0.71..0.84: +11.0; 0.85..0.89: +7.3; 0.94..0.95: +3.6; 0.99..1.06: -0.7)

## The families: each held-out test

The decision tier reads a decision from the plays of every counted match and judges a call by the nearest cases of other matches. A family's test asks: where the advice is clear, did the teams whose call matched it do better than those whose call did not, on matches the advice never saw, in win points over the window, set against the same position, with a 90% range from drawing whole matches again. "better" = the range lies wholly above 0; "worse" = wholly below; "too few to call" = fewer than 30 cases on either side (the call matched the advice, or did not). A reading is a reading, not advice, until its own scenario's test shows a gain. Each line names the situation and the seconds after the decision at which the result is read, says in how many cases the nearest cases favoured one call clearly and which calls those were, and then how the teams that made that call fared against those that made another. The count beside a family's name is every case it read; each test holds the cases of its own scenario at its own second, so the tests' counts are not parts of that count and do not add up to it.

**The run** (commit c225144): 521 counted matches read and 3 games kept as tests only (read against Denning's marks, in no case and no figure below), 30,997 plays, 0 stopped with an error. The situations Denning graded Classic, which the engine must read as he did (the review key): 323 pass, 0 fail. The known truths (statements about the game Denning approved, which the plays must bear out): 15 hold, 0 fail, 0 not clear, 0 too few to call. The plays against those of the last full run, match by match (its digest): the same.

### Each family's held-out test

Priced both ways: by the stand-in (a small model of the position from seven quantities) and by the win model (its held-out chance of winning every 5 s; a match counted and not trained keeps the stand-in). The stand-in's prices are the ones the cards and reports use (R-858); the win model's are read beside them at every run, and take their place only if the families' tests come to be no worse on them (R-894).

**The flag family (their boost, a flag in hand, their run and our answer, running again)** (5216 cases read in all; 16 tests). A flag in hand is among the cases and has no test: its card is held until more matches are trained

- their boost 30 s away, every case, 90 s on: the advice was clear in 839 of 1,249 cases (the advice: run a flag 764; send no flag 75); the team's own call matched it in 578. Where it matched, against where it did not: +5.7 points (90% range +4.2 to +7.3): better. On the win model's prices: +2.8 points (90% range +1.1 to +4.7): better.
- their boost 30 s away, without the flag only held at home, 90 s on: the advice was clear in 718 of 1,074 cases (the advice: run a flag 654; send no flag 64); the team's own call matched it in 468. Where it matched, against where it did not: +7.0 points (90% range +5.4 to +8.8): better. On the win model's prices: +3.7 points (90% range +1.6 to +5.8): better.
- their boost 30 s away, every case, 180 s on: the advice was clear in 619 of 1,249 cases (the advice: run a flag 515; send no flag 104); the team's own call matched it in 455. Where it matched, against where it did not: +6.6 points (90% range +3.2 to +10.6): better. On the win model's prices: +5.0 points (90% range +1.8 to +8.7): better.
- their boost 30 s away, without the flag only held at home, 180 s on: the advice was clear in 546 of 1,074 cases (the advice: run a flag 449; send no flag 97); the team's own call matched it in 389. Where it matched, against where it did not: +8.4 points (90% range +5.1 to +12.0): better. On the win model's prices: +6.6 points (90% range +2.3 to +10.3): better.
- their run, our answer read at 15 s, 60 s on: the advice was clear in 978 of 1,755 cases (the advice: a runner sent by now 800; no runner yet 178); the team's own call matched it in 307. Where it matched, against where it did not: +1.3 points (90% range +0.5 to +2.2): better. On the win model's prices: +0.5 points (90% range -0.7 to +1.7): no clear difference.
- their run, our answer read at 15 s, 90 s on: the advice was clear in 919 of 1,755 cases (the advice: a runner sent by now 691; no runner yet 228); the team's own call matched it in 326. Where it matched, against where it did not: +1.1 points (90% range -0.1 to +2.2): no clear difference. On the win model's prices: -1.4 points (90% range -2.8 to +0.01): no clear difference.
- their run, our answer read at 15 s, 180 s on: the advice was clear in 833 of 1,755 cases (the advice: a runner sent by now 488; no runner yet 345); the team's own call matched it in 375. Where it matched, against where it did not: +0.5 points (90% range -1.5 to +2.3): no clear difference. On the win model's prices: -1.6 points (90% range -3.4 to +0.3): no clear difference.
- their run, our answer read at 30 s, 60 s on: the advice was clear in 554 of 1,165 cases (the advice: a runner sent by now 366; no runner yet 188); the team's own call matched it in 219. Where it matched, against where it did not: +0.6 points (90% range -0.7 to +2.1): no clear difference. On the win model's prices: +0.1 points (90% range -1.8 to +1.6): no clear difference.
- their run, our answer read at 30 s, 90 s on: the advice was clear in 550 of 1,165 cases (the advice: a runner sent by now 356; no runner yet 194); the team's own call matched it in 217. Where it matched, against where it did not: +1.7 points (90% range -0.3 to +3.5): no clear difference. On the win model's prices: +0.6 points (90% range -1.5 to +2.5): no clear difference.
- their run, our answer read at 30 s, 180 s on: the advice was clear in 534 of 1,165 cases (the advice: a runner sent by now 291; no runner yet 243); the team's own call matched it in 249. Where it matched, against where it did not: +0.8 points (90% range -1.6 to +3.3): no clear difference. On the win model's prices: -1.5 points (90% range -4.2 to +1.1): no clear difference.
- our flag just in, theirs still coming: run again, read 15 s after our cap, 60 s on: the advice was clear in 384 of 688 cases (the advice: a double run started by now 318; a runner sent by now 42; no runner yet 24); the team's own call matched it in 99. Where it matched, against where it did not: +1.6 points (90% range +0.1 to +3.1): better (the minute before the decision already differed, -1.9 points: the teams, not only the call). On the win model's prices: +0.2 points (90% range -1.6 to +2.1): no clear difference.
- our flag just in, theirs still coming: run again, read 15 s after our cap, 90 s on: the advice was clear in 365 of 688 cases (the advice: a double run started by now 236; a runner sent by now 84; no runner yet 45); the team's own call matched it in 129. Where it matched, against where it did not: +2.9 points (90% range +1.4 to +4.4): better. On the win model's prices: +1.6 points (90% range -0.7 to +3.5): no clear difference.
- our flag just in, theirs still coming: run again, read 15 s after our cap, 180 s on: the advice was clear in 335 of 688 cases (the advice: a double run started by now 154; a runner sent by now 110; no runner yet 71); the team's own call matched it in 105. Where it matched, against where it did not: +3.2 points (90% range -0.3 to +6.4): no clear difference. On the win model's prices: +1.6 points (90% range -1.6 to +4.9): no clear difference.
- our flag just in, theirs still coming: run again, read 30 s after our cap, 60 s on: the advice was clear in 11 of 245 cases (the advice: a runner sent by now 7; no runner yet 4); the team's own call matched it in 3. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- our flag just in, theirs still coming: run again, read 30 s after our cap, 90 s on: the advice was clear in 12 of 245 cases (the advice: a runner sent by now 12); the team's own call matched it in 0. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- our flag just in, theirs still coming: run again, read 30 s after our cap, 180 s on: the advice was clear in 11 of 245 cases (the advice: a runner sent by now 11); the team's own call matched it in 0. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.

**A numbers advantage from kills, a runner away or players on the way** (2333 cases read in all; 12 tests)

- Down on numbers from a runner away or players on the way, 60 s on: the advice was clear in 61 of 284 cases (the advice: stay and fight 47; fall to footmen 14); the team's own call matched it in 37. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- Down on numbers from a runner away or players on the way, 90 s on: the advice was clear in 63 of 284 cases (the advice: stay and fight 52; fall to footmen 11); the team's own call matched it in 41. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- Down on numbers from a runner away or players on the way, 180 s on: the advice was clear in 70 of 284 cases (the advice: stay and fight 61; fall to footmen 9); the team's own call matched it in 50. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- Down on numbers from kills, 60 s on: the advice was clear in 334 of 830 cases (the advice: retreat to the pit 216; stay and fight 77; fall to footmen 41); the team's own call matched it in 95. Where it matched, against where it did not: +1.2 points (90% range -0.9 to +3.4): no clear difference. On the win model's prices: -0.6 points (90% range -3.9 to +2.6): no clear difference.
- Down on numbers from kills, 90 s on: the advice was clear in 346 of 830 cases (the advice: retreat to the pit 218; stay and fight 98; fall to footmen 30); the team's own call matched it in 123. Where it matched, against where it did not: +1.0 points (90% range -1.1 to +3.4): no clear difference. On the win model's prices: -2.7 points (90% range -5.3 to +0.02): no clear difference.
- Down on numbers from kills, 180 s on: the advice was clear in 276 of 830 cases (the advice: retreat to the pit 147; stay and fight 75; fall to footmen 54); the team's own call matched it in 116. Where it matched, against where it did not: +1.7 points (90% range -2.1 to +4.7): no clear difference. On the win model's prices: +0.3 points (90% range -2.9 to +3.6): no clear difference.
- Up on numbers from a runner away or players on the way, 60 s on: the advice was clear in 0 of 236 cases; the team's own call matched it in 0. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- Up on numbers from a runner away or players on the way, 90 s on: the advice was clear in 0 of 236 cases; the team's own call matched it in 0. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- Up on numbers from a runner away or players on the way, 180 s on: the advice was clear in 0 of 236 cases; the team's own call matched it in 0. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- Up on numbers from kills, 60 s on: the advice was clear in 213 of 983 cases (the advice: push into their base for NPCs 118; fall back and reset 42; run a flag for a backup 33; stay and kill 20); the team's own call matched it in 35. Where it matched, against where it did not: +1.1 points (90% range -1.4 to +3.9): no clear difference (the minute before the decision already differed, +3.4 points: the teams, not only the call). On the win model's prices: too few to call.
- Up on numbers from kills, 90 s on: the advice was clear in 261 of 983 cases (the advice: push into their base for NPCs 135; fall back and reset 58; run a flag for a backup 50; stay and kill 18); the team's own call matched it in 45. Where it matched, against where it did not: +1.7 points (90% range -1.2 to +4.7): no clear difference (the minute before the decision already differed, +2.1 points: the teams, not only the call). On the win model's prices: too few to call.
- Up on numbers from kills, 180 s on: the advice was clear in 238 of 983 cases (the advice: push into their base for NPCs 107; run a flag for a backup 70; fall back and reset 35; stay and kill 26); the team's own call matched it in 38. Where it matched, against where it did not: +1.8 points (90% range -1.6 to +5.2): no clear difference. On the win model's prices: too few to call.

**The answer to a split** (1799 cases read in all; 12 tests)

- A split of one player, 60 s on: the advice was clear in 150 of 726 cases (the advice: nobody coming 86; one defender, not a monk 32; one defender, a monk 20; a defender on his way 12); the team's own call matched it in 38. Where it matched, against where it did not: +0.6 points (90% range -2.0 to +4.3): no clear difference (the minute before the decision already differed, -2.3 points: the teams, not only the call). On the win model's prices: +0.4 points (90% range -2.6 to +3.6): no clear difference.
- A split of one player, 90 s on: the advice was clear in 214 of 726 cases (the advice: nobody coming 71; a defender on his way 58; one defender, a monk 46; one defender, not a monk 39); the team's own call matched it in 50. Where it matched, against where it did not: +4.9 points (90% range +1.0 to +9.0): better (the minute before the decision already differed, -1.8 points: the teams, not only the call). On the win model's prices: +5.0 points (90% range +1.9 to +8.4): better.
- A split of one player, 180 s on: the advice was clear in 187 of 726 cases (the advice: a defender on his way 76; nobody coming 59; one defender, not a monk 29; one defender, a monk 22; add one 1); the team's own call matched it in 47. Where it matched, against where it did not: +8.7 points (90% range +3.5 to +13.9): better. On the win model's prices: +6.7 points (90% range +3.0 to +10.4): better.
- A split of two players, 60 s on: the advice was clear in 101 of 354 cases (the advice: one defender 56; mirror 42; a defender on his way 3); the team's own call matched it in 29. Where it matched, against where it did not: too few to call. On the win model's prices: +1.3 points (90% range -1.3 to +4.5): no clear difference.
- A split of two players, 90 s on: the advice was clear in 102 of 354 cases (the advice: mirror 59; one defender 30; a defender on his way 13); the team's own call matched it in 27. Where it matched, against where it did not: too few to call. On the win model's prices: -0.7 points (90% range -5.2 to +4.9): no clear difference.
- A split of two players, 180 s on: the advice was clear in 104 of 354 cases (the advice: one defender 67; mirror 22; a defender on his way 15); the team's own call matched it in 27. Where it matched, against where it did not: too few to call. On the win model's prices: +6.3 points (90% range +1.6 to +12.4): better.
- A split of three players, 60 s on: the advice was clear in 55 of 332 cases (the advice: one defender 30; mirror 19; fewer than the split 6); the team's own call matched it in 10. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- A split of three players, 90 s on: the advice was clear in 62 of 332 cases (the advice: one defender 42; mirror 12; fewer than the split 8); the team's own call matched it in 10. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- A split of three players, 180 s on: the advice was clear in 50 of 332 cases (the advice: mirror 20; one defender 18; fewer than the split 12); the team's own call matched it in 11. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- A split of four or more, 60 s on: the advice was clear in 135 of 274 cases (the advice: mirror 98; fewer than the split 37); the team's own call matched it in 47. Where it matched, against where it did not: +5.1 points (90% range +2.0 to +8.4): better (the minute before the decision already differed, +2.7 points: the teams, not only the call). On the win model's prices: +2.3 points (90% range -0.3 to +5.9): no clear difference.
- A split of four or more, 90 s on: the advice was clear in 144 of 274 cases (the advice: mirror 84; fewer than the split 60); the team's own call matched it in 48. Where it matched, against where it did not: +5.0 points (90% range +0.02 to +10.0): better. On the win model's prices: +0.3 points (90% range -5.4 to +4.8): no clear difference.
- A split of four or more, 180 s on: the advice was clear in 112 of 274 cases (the advice: mirror 58; fewer than the split 54); the team's own call matched it in 31. Where it matched, against where it did not: +0.7 points (90% range -9.2 to +8.4): no clear difference. On the win model's prices: -1.3 points (90% range -10.5 to +5.9): no clear difference.

**The main fight while a split is out** (2188 cases read in all; 12 tests)

- Up at the main fight, their split in our base, 60 s on: the advice was clear in 136 of 803 cases (the advice: push into their base for NPCs 64; stay and kill 32; run a flag for a backup 20; pull a defender back to the main fight 14; collapse on the split 6); the team's own call matched it in 34. Where it matched, against where it did not: -1.4 points (90% range -5.5 to +2.2): no clear difference. On the win model's prices: too few to call.
- Up at the main fight, their split in our base, 90 s on: the advice was clear in 216 of 803 cases (the advice: collapse on the split 127; stay and kill 42; run a flag for a backup 19; push into their base for NPCs 17; pull a defender back to the main fight 11); the team's own call matched it in 41. Where it matched, against where it did not: +2.2 points (90% range -1.8 to +6.7): no clear difference. On the win model's prices: -1.9 points (90% range -6.3 to +3.2): no clear difference.
- Up at the main fight, their split in our base, 180 s on: the advice was clear in 240 of 803 cases (the advice: collapse on the split 100; pull a defender back to the main fight 86; run a flag for a backup 21; push into their base for NPCs 19; stay and kill 14); the team's own call matched it in 28. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- Down at the main fight, our split out, 60 s on: the advice was clear in 300 of 706 cases (the advice: send more on the split 155; fall to footmen 62; bring players back from the split 57; stay and fight 26); the team's own call matched it in 48. Where it matched, against where it did not: +1.4 points (90% range -0.8 to +3.2): no clear difference. On the win model's prices: -0.0 points (90% range -2.8 to +2.6): no clear difference.
- Down at the main fight, our split out, 90 s on: the advice was clear in 321 of 706 cases (the advice: send more on the split 150; fall to footmen 96; stay and fight 44; bring players back from the split 31); the team's own call matched it in 62. Where it matched, against where it did not: +1.0 points (90% range -1.3 to +3.3): no clear difference (the minute before the decision already differed, -1.5 points: the teams, not only the call). On the win model's prices: +0.3 points (90% range -2.5 to +3.1): no clear difference.
- Down at the main fight, our split out, 180 s on: the advice was clear in 285 of 706 cases (the advice: send more on the split 136; fall to footmen 80; stay and fight 43; bring players back from the split 26); the team's own call matched it in 62. Where it matched, against where it did not: +5.4 points (90% range +0.1 to +10.2): better. On the win model's prices: +5.4 points (90% range +0.9 to +9.6): better.
- Down at the main fight, their split in our base, 60 s on: the advice was clear in 72 of 349 cases (the advice: collapse on the split 39; stay and fight 33); the team's own call matched it in 26. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- Down at the main fight, their split in our base, 90 s on: the advice was clear in 78 of 349 cases (the advice: collapse on the split 45; stay and fight 25; pull a defender back to the main fight 8); the team's own call matched it in 24. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- Down at the main fight, their split in our base, 180 s on: the advice was clear in 114 of 349 cases (the advice: collapse on the split 55; stay and fight 47; pull a defender back to the main fight 12); the team's own call matched it in 37. Where it matched, against where it did not: -1.1 points (90% range -7.9 to +5.7): no clear difference. On the win model's prices: -2.7 points (90% range -7.4 to +2.4): no clear difference.
- Up at the main fight, our split out, 60 s on: the advice was clear in 116 of 330 cases (the advice: bring players back from the split 48; stay and kill 36; run a flag for a backup 32); the team's own call matched it in 25. Where it matched, against where it did not: too few to call. On the win model's prices: +1.8 points (90% range -0.6 to +4.4): no clear difference.
- Up at the main fight, our split out, 90 s on: the advice was clear in 110 of 330 cases (the advice: bring players back from the split 50; stay and kill 36; run a flag for a backup 24); the team's own call matched it in 24. Where it matched, against where it did not: too few to call. On the win model's prices: -0.3 points (90% range -2.7 to +2.8): no clear difference.
- Up at the main fight, our split out, 180 s on: the advice was clear in 132 of 330 cases (the advice: bring players back from the split 64; stay and kill 53; run a flag for a backup 15); the team's own call matched it in 31. Where it matched, against where it did not: +1.7 points (90% range -2.5 to +7.1): no clear difference. On the win model's prices: +1.2 points (90% range -2.9 to +6.0): no clear difference.

**The opening** (1036 cases read in all; 8 tests)

- at the stand with a flag, no split: hold it 15 s or more, or cap without holding, at 5:00 on the match clock: the advice was clear in 223 of 469 cases (the advice: holds 217; does not hold 6); the team's own call matched it in 64. Where it matched, against where it did not: +5.7 points (90% range +0.8 to +10.6): better. On the win model's prices: +6.3 points (90% range +0.6 to +11.7): better.
- at the stand with a flag, no split: hold it 15 s or more, or cap without holding, at 8:00 on the match clock: the advice was clear in 177 of 469 cases (the advice: holds 175; does not hold 2); the team's own call matched it in 39. Where it matched, against where it did not: +0.5 points (90% range -7.3 to +9.3): no clear difference. On the win model's prices: +6.2 points (90% range +0.5 to +11.9): better.
- eight at the stand with a flag: hold, or cap without holding, at 5:00 on the match clock: the advice was clear in 201 of 341 cases (the advice: holds 197; does not hold 4); the team's own call matched it in 65. Where it matched, against where it did not: +8.3 points (90% range +3.6 to +14.9): better. On the win model's prices: +5.1 points (90% range +0.6 to +9.8): better.
- eight at the stand with a flag: hold, or cap without holding, at 8:00 on the match clock: the advice was clear in 135 of 341 cases (the advice: holds 132; does not hold 3); the team's own call matched it in 37. Where it matched, against where it did not: +2.3 points (90% range -5.4 to +10.3): no clear difference. On the win model's prices: +4.3 points (90% range -0.8 to +9.6): no clear difference.
- a first flag brought up, no split: hand it on or keep it, at 5:00 on the match clock: the advice was clear in 98 of 469 cases (the advice: keeps it 67; hands it on 31); the team's own call matched it in 64. Where it matched, against where it did not: +1.3 points (90% range -7.3 to +11.8): no clear difference. On the win model's prices: too few to call.
- a first flag brought up, no split: hand it on or keep it, at 8:00 on the match clock: the advice was clear in 92 of 469 cases (the advice: keeps it 63; hands it on 29); the team's own call matched it in 61. Where it matched, against where it did not: -10.2 points (90% range -19.5 to -1.3): worse. On the win model's prices: -10.1 points (90% range -19.1 to -1.1): worse.
- from the gates: a split, or all eight to the stand, at 5:00 on the match clock: the advice was clear in 176 of 751 cases (the advice: eight to the stand 149; a split 27); the team's own call matched it in 113. Where it matched, against where it did not: -0.6 points (90% range -4.7 to +3.4): no clear difference. On the win model's prices: -0.3 points (90% range -3.7 to +3.8): no clear difference.
- from the gates: a split, or all eight to the stand, at 8:00 on the match clock: the advice was clear in 174 of 751 cases (the advice: eight to the stand 124; a split 50); the team's own call matched it in 87. Where it matched, against where it did not: -0.5 points (90% range -6.1 to +4.7): no clear difference. On the win model's prices: -0.9 points (90% range -6.7 to +4.7): no clear difference.

**In all, on the stand-in: 14 better, 25 no clear difference, 1 worse, 20 too few to call.** **On the win model's prices: 11 better, 28 no clear difference, 1 worse, 20 too few to call.**

Tests whose reading differs between the two prices: 5 from better to no clear difference; 1 from no clear difference to better; 5 from no clear difference to too few to call; 1 from too few to call to better; 4 from too few to call to no clear difference.

## For Denning

- Candidate variables for the win model waiting on his word: 3 (section 4).
- What waits for more matches (R-867): Claude checks each item's line against this run and brings him the ones that have crossed it, with what the data says.

