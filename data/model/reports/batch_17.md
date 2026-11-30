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
- glass box without corrections: all 82% (0.41), 0-5 min 82% (0.382), 5-10 min 83% (0.37), 10-15 min 82% (0.449), 15-end min 82% (0.473), matches lasting 15 min+ 78% (0.503), matches even on strength (gap under 200) 72% (0.576)
- black box: all 80% (0.577), 0-5 min 81% (0.537), 5-10 min 82% (0.534), 10-15 min 78% (0.622), 15-end min 79% (0.662), matches lasting 15 min+ 75% (0.726), matches even on strength (gap under 200) 69% (0.86)
- By month played (glass box against strength alone, log loss; matches): 2026-09 0.452 v 0.541 (195); 2026-10 0.361 v 0.453 (199); 2026-11 0.287 v 0.331 (46)
- By strength band (glass box against strength alone, log loss; matches): even (gap under 200) 0.545 v 0.623 (127); moderate (200 to 600) 0.372 v 0.483 (232); uneven (600+) 0.076 v 0.072 (81)
- Gain over strength alone (log loss, resampling whole matches): +0.085 (90% range +0.042 to +0.127).
- Change since batch 16: glass box log loss 0.355 -> 0.393; strength only 0.47 -> 0.479.
- Cap test on spike_killable_diff (held-out log loss, 440 matches): none 0.3957, 10 points 0.3983, 15 points 0.3977, 20 points 0.3966, 25 points 0.3955; chosen: no cap (no option beat it on unseen matches).
- Pairs (a pair enters the model only if it is among the 8 strongest on each half of the matches, 221 and 219): map_bases_apart with morale_diff.
- Pair test (morale_diff with map_flag_run, map_pit_to_stand, map_bases_apart; morale_total with map_flag_run, map_pit_to_stand, map_bases_apart; held-out log loss, 440 matches): allowed 0.3957, blocked 0.3933; chosen: blocked (it predicts unseen matches better).
- Calibration by minute (held-out predictions on 475 matches; pooled cells joined by straight lines, blended by minute; every win chance below and in values, usual play and the TQs goes through it). Predicted -> how often those teams won -> calibrated:
  - 0 to 6 min: 0.6% -> won 1.0% (262 matches) -> 1.0%; 3.3% -> won 4.0% (258 matches) -> 3.9%; 42.6% -> won 41.3% (159 matches) -> 41.3%; 57.4% -> won 59.1% (152 matches) -> 59.1%; 92.5% -> won 94.0% (267 matches) -> 94.0%; 99.4% -> won 99.0% (262 matches) -> 99.0%
  - 6 to 12 min: 0.6% -> won 1.4% (256 matches) -> 1.4%; 3.3% -> won 6.2% (173 matches) -> 6.1%; 43.0% -> won 45.0% (94 matches) -> 44.9%; 57.1% -> won 53.7% (92 matches) -> 53.9%; 92.6% -> won 91.2% (162 matches) -> 91.2%; 99.4% -> won 98.4% (258 matches) -> 98.4%
  - 12 to 18 min: 0.6% -> won 2.5% (139 matches) -> 2.4%; 3.3% -> won 7.9% (104 matches) -> 7.7%; 42.8% -> won 40.8% (58 matches) -> 40.9%; 56.8% -> won 59.5% (60 matches) -> 59.3%; 92.6% -> won 90.2% (94 matches) -> 90.3%; 99.3% -> won 96.2% (139 matches) -> 96.4%
  - 18 to end min: 0.6% -> won 2.9% (114 matches) -> 2.8%; 3.2% -> won 10.6% (82 matches) -> 10.1%; 43.1% -> won 50.8% (38 matches) -> 43.5%; 57.4% -> won 46.4% (37 matches) -> 54.1%; 92.5% -> won 79.0% (78 matches) -> 79.8%; 99.4% -> won 97.3% (117 matches) -> 97.4%

## What changed since the last batch

- Learned-node links: 22 status changes since 2026-11-09: run_outcome P.10 -> R.3: supported -> not clear yet (+0.0038); run_outcome K.11 -> R.3: rejected -> not clear yet (-0.0005); run_outcome C.map -> R.3: supported -> not clear yet (+0.0036); run_outcome C.strength -> R.3: not clear yet -> supported (+0.0009); flag_swing C.strength -> R.3: not clear yet -> supported (+0.07); run_defence P.10 -> R.3: supported -> not clear yet (+0.0008); run_defence C.map -> R.3: supported -> not clear yet (+0.0044); power_play P.2 -> K.4: supported -> not clear yet (+0.0046); power_play P.24 -> K.4: not clear yet -> supported (+0.0098); power_play P.26 -> K.4: not clear yet -> supported (+0.002); power_play P.22 -> K.4: not clear yet -> supported (+0.0026); fight_outcome P.13 -> R.2: not clear yet -> supported (+0.0012); fight_outcome P.23 -> R.2: not clear yet -> supported (+0.0008); fight_outcome P.26 -> R.2: rejected -> not clear yet (+0.0002); fight_outcome C.builds -> R.2: not clear yet -> supported (+0.0037); split_effect P.11 -> R.5: supported -> not clear yet (+0.0014); split_effect A.allocation -> R.5: supported -> not clear yet (+0.0004); split_effect C.builds -> R.5: not clear yet -> supported (+0.0055); split_effect K.13 -> R.5: not clear yet -> supported (+0.004); collapse P.9 -> R.1: not clear yet -> rejected (-0.0028); collapse K.5 -> R.1: supported -> not clear yet (+0.0017); collapse P.20 -> R.1: supported -> not clear yet (+0.0022).
- Links no longer fitted: power_play K.5 -> K.4, pit_npc_loss K.1 -> R.5, collapse K.13 -> R.1, power_play P.21 -> K.4, power_play P.23 -> K.4.
- Inputs left out so the nodes fit the data: 3 (collapse split_escapes; collapse split_speed_power; collapse escape_ready).
- Links held as the enemy's concurrent response (measured, not fitted): K.5 -> K.4; K.1 -> R.5; P.21 -> K.4; P.23 -> K.4.
- Inputs that mark the situation (never a fix): collapse split_self_defence.

## 2. What it leans on

- **morale_diff** 0.75 (was 0.828): own minus enemy morale summed over players (boosts +, death penalty -)
- **knights_diff** 0.321 (was 0.367): own minus enemy pit knights alive
- **lord_dps_own** 0.2 (was 0.186): own build's measured Lord damage per second if all its non-healers were at the Lord
- **lord_dps_enemy** 0.199 (was 0.185): enemy build's measured Lord damage per second
- **footmen_lost_diff** 0.196 (was 0.322): own minus enemy footmen lost so far (base NPCs, not pit NPCs). Proposed 2026-11-06 from OG comms ([ohno v NwAy]: 'this way we don't lose footmen'); moved in as footmen alive after chunk 4, then counted as losses after chunk 5 (Denning): a footman only enters the replay once something touches it, so 'alive' marked a base that was visited and read backwards (-42 points at +4); deaths are always recorded
- **stand** 0.18 (was 0.199): who holds the flag stand: 1 own, 0 nobody, -1 enemy
- **alive_diff** 0.137 (was 0.136): own minus enemy players alive
- **spike_killable_diff** 0.135 (was 0.194): enemy minus own players within one spike of the other side (DP stacking; 0 unless a spike build is involved)
- **fight_state** 0.134 (was 0.19): who is winning the fight now: enemy minus own expected deaths in the next 10 s, from a deaths model that never saw the match (fightstate.py)
- **flag_lead** 0.124 (was 0.159): seconds up (+) or down (-) on flags: enemy's response minus own on the next capture exchange
- **archers_diff** 0.121 (was 0.095): own minus enemy pit archers alive
- **down_diff_s** 0.114 (was 0.134): enemy minus own seconds until all dead players are back (+ = the enemy has more time down)

## 3. The curves in words

Points = win-chance points added to an otherwise even game at each range of the variable.

- **morale_diff** rises from -44.7 to +40.7 points (-485.0..-210.5: -44.7; -154.5..-110.5: -19.5; -79.5..-45.5: -14.7; -15.5..-0.5: -3.4; 0.5..17.5: +5.1; 52.5..90.5: +16.6; 135.5..199.5: +21.7)
- **knights_diff** rises from -21.2 to +21.4 points (-2.0..-1.5: -21.2; -1.5..-0.5: -14.7; -0.5..0.5: -0.1; 0.5..1.5: +15.1; 1.5..2.0: +21.4)
- **lord_dps_own** is flat from +4.9 to +5.0 points (56.3..81.6: +4.9; 84.05..86.9: -5.0; 90.2..91.35: +5.0; 94.75..96.2: -5.0; 96.85..96.95: -5.0; 100.8..106.35: -5.0; 112.15..126.75: +5.0)
- **lord_dps_enemy** is flat from -4.1 to -5.0 points (56.3..81.6: -4.1; 84.05..86.9: +5.0; 90.2..91.35: -5.0; 94.75..96.2: +5.0; 96.85..96.95: +5.0; 100.8..106.35: +5.0; 112.15..126.75: -5.0)
- **footmen_lost_diff** rises from -31.5 to +31.9 points (-4.0..-3.5: -31.5; -3.5..-2.5: -30.4; -2.5..-1.5: -8.4; -1.5..-0.5: -8.0; -0.5..0.5: +0.1; 0.5..1.5: +8.0; 1.5..2.5: +8.2; 2.5..3.5: +30.5; 3.5..4.0: +31.9)
- **stand** rises from -4.9 to +4.9 points (-1.0..-0.5: -4.9; -0.5..0.5: +0.1; 0.5..1.0: +4.9)
- **alive_diff** rises from -26.0 to +18.8 points (-8.0..-6.5: -26.0; -4.5..-3.5: -14.9; -2.5..-1.5: -9.5; -0.5..0.5: +0.1; 1.5..2.5: +9.4; 3.5..4.5: +15.6)
- **spike_killable_diff** rises from -30.7 to +30.6 points (-8.0..-7.5: -30.7; -4.5..-3.5: -13.8; -2.5..-1.5: -6.3; -0.5..0.5: -0.0; 1.5..2.5: +7.2; 3.5..4.5: +14.2; 7.5..8.0: +30.6)
- **fight_state** rises from -9.2 to +11.3 points (-4.16..-0.36: -9.2; -0.16..-0.08: -3.9; -0.04..-0.02: -1.7; -0.01..-0.0: -0.4; 0.01..0.02: +0.2; 0.04..0.08: +2.3; 0.15..0.35: +4.8)
- **flag_lead** rises from -10.8 to +10.1 points (-140.0..-62.5: -10.8; -52.5..-37.5: -2.6; -26.5..-16.5: -1.3; -7.5..-0.5: -0.4; 5.5..14.5: +1.0; 25.5..37.5: +2.1; 52.5..62.5: +3.3)

## 4. Discovery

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

- One v DUM (db72bb2e) at 6:15: a model that never saw this match gave DUM 1.2%, and DUM won. Why it thought so: team strength -48.9, morale_diff -18.8, footmen_lost_diff +10.3, stand -5.2, fight_state -5.1
- hdm v HC (28447c4a) at 18:15: a model that never saw this match gave HC 3.1%, and HC won. Why it thought so: knights_diff -25.6, morale_diff -22.6, lord_health_diff -17.0, archers_diff -13.5, fight_state -12.2
- RACK v hdm (1f65fd3b) at 15:00: a model that never saw this match gave RACK 8.5%, and RACK won. Why it thought so: knights_diff -22.2, footmen_lost_diff +22.2, morale_diff -20.3, team strength -14.0, flag_lead -12.9
- Dz v TFS (0881f8b3) at 3:00: a model that never saw this match gave TFS 1.9%, and TFS won. Why it thought so: team strength -46.5, morale_diff -10.8, fight_state -10.8, lord_dps_own -5.0, lord_dps_enemy +4.5
- push v chic (15522caa) at 15:45: a model that never saw this match gave push 5.8%, and push won. Why it thought so: team strength -29.0, knights_diff -22.1, lord_health_diff -17.0, archers_diff -16.3, morale_diff +13.9
- DMG v Free (d9e8531e) at 11:45: a model that never saw this match gave Free 7.6%, and Free won. Why it thought so: team strength -46.3, spike_killable_diff +26.3, archers_diff -22.5, knights_diff -22.0, morale_diff +19.1

## 5. Denning's rulings seen through the model

Win chance from a model that never saw the match, 20 s before and 60 s after each ruled moment. Contributions are points for an otherwise even game (the curves' scale).

- hdm v HC (28447c4a) 5:01 (split answered), HC: 33.2% 20 s before -> 49.3% 60 s after (+16.1). After: knights_diff -25.6, morale_diff +14.8, team strength -5.4, stand +5.3
- hdm v HC (28447c4a) 5:01 (split answered), hdm: 66.4% 20 s before -> 50.6% 60 s after (-15.8). After: knights_diff +25.4, morale_diff -13.5, team strength +5.4, stand -5.4
- hdm v HC (28447c4a) 1:02 (split detection), HC: 42.9% 20 s before -> 37.4% 60 s after (-5.5). After: team strength -5.4, stand -5.4, morale_diff +5.0, lord_dps_own -5.0
- hdm v HC (28447c4a) 1:02 (split detection), hdm: 58.5% 20 s before -> 61.1% 60 s after (+2.6). After: team strength +5.4, stand +5.3, lord_dps_own -5.0, lord_dps_enemy +5.0
- hdm v HC (28447c4a) 7:10 (8 monk in base after the pit died), HC: 13.8% 20 s before -> 17.9% 60 s after (+4.1). After: knights_diff -25.6, morale_diff +14.8, lord_exposed_diff -10.8, archers_diff -10.4
- hdm v HC (28447c4a) 7:10 (8 monk in base after the pit died), hdm: 92.0% 20 s before -> 82.1% 60 s after (-9.9). After: knights_diff +25.4, morale_diff -13.5, lord_exposed_diff +10.7, archers_diff +10.5
- hdm v HC (bbef1904) 8:10 (death), HC: 52.7% 20 s before -> 7.2% 60 s after (-45.5). After: down_diff_s -16.4, morale_diff -14.5, alive_diff -9.8, fight_state -9.1
- hdm v HC (bbef1904) 8:10 (death), hdm: 45.1% 20 s before -> 92.7% 60 s after (+47.6). After: morale_diff +17.8, down_diff_s +15.6, alive_diff +11.4, fight_state +10.3
- Men v HC (faec428a) 9:31 (death), HC: 33.2% 20 s before -> 28.1% 60 s after (-5.1). After: knights_diff -14.6, footmen_lost_diff -7.0, stand -5.4, lord_dps_own -5.0
- Men v HC (faec428a) 9:31 (death), Men: 67.3% 20 s before -> 72.3% 60 s after (+5.0). After: knights_diff +14.9, footmen_lost_diff +6.9, stand +5.3, morale_diff +5.0

## 6. Why: the node models

Each explains one result from what happened before it (time order enforced), tested on matches it never saw. AUC = how often a moment that led to the result scores above one that didn't (0.5 = guessing, 1 = perfect).

**deaths** (440 matches, 929429 moments, 28279 results): adds to the simple baseline (AUC 0.927 against 0.788 for health_pct and damage_taken_3s alone).
- **enemies_near** (enemies within 1,500) rises from -23.0 to +26.1 points (0.0..0.5: -23.0; 0.5..1.5: -14.3; 1.5..2.5: -2.4; 2.5..3.5: +1.3; 3.5..4.5: +6.3; 4.5..5.5: +8.3; 5.5..6.5: +13.3; 6.5..7.5: +17.7; 7.5..8.0: +26.1)
- **strength_gap** (own minus enemy team strength) falls from +12.6 to -13.4 points (-1183.0..-577.5: +12.6; -434.5..-355.5: +9.2; -253.0..-171.5: +7.6; -81.0..-4.5: +2.4; 69.0..159.0: -2.6; 243.0..344.0: -5.0; 433.5..577.5: -12.9)
- **allies_near** (allies within 1,500) falls from +20.8 to -7.6 points (0.0..0.5: +20.8; 0.5..1.5: +10.6; 1.5..2.5: +5.8; 2.5..3.5: +0.2; 3.5..4.5: -2.5; 4.5..5.5: -5.3; 5.5..6.5: -6.7; 6.5..7.0: -7.6)
- **local_diff** (allies minus enemies within 2,000) falls from +24.2 to -10.7 points (-8.0..-3.5: +24.2; -2.5..-1.5: +13.3; -0.5..0.5: -6.3; 1.5..2.5: -8.5; 3.5..4.5: +5.0; 5.5..7.0: -10.7)
- **health_pct** (current health %) falls from +39.1 to -4.7 points (1.0..47.5: +39.1; 59.5..67.5: +17.4; 73.5..78.5: +6.8; 82.5..85.5: +2.0; 88.5..91.5: -0.7; 93.5..95.5: -2.7; 97.5..99.5: -3.8)
- **enemy_interrupts** (enemy interrupt skills) falls from +3.4 to -4.9 points (0.0..0.5: +3.4; 0.5..1.5: +16.2; 1.5..2.5: +5.1; 2.5..3.5: +1.5; 3.5..4.5: +1.4; 4.5..5.5: -3.6; 5.5..6.5: -3.7; 6.5..7.5: -8.0; 7.5..9.0: -4.9)
- **dist_own_pit** (distance from its own pit) rises from -3.0 to +10.3 points (4.0..1365.5: -3.0; 2443.5..4160.5: -2.3; 5311.5..6187.5: -3.6; 6856.5..7372.5: -2.7; 7949.5..8614.5: -2.0; 9488.5..10497.5: +0.7; 11681.5..13110.5: +6.9)
- **healers_in_range** (own healers alive within cast range (other than the player)) falls from +6.8 to -0.5 points (0.0..0.5: +6.8; 0.5..1.5: -0.2; 1.5..2.5: -4.8; 2.5..3.0: -0.5)
- **health_ceiling** (maximum health after death penalty, as a share of normal) falls from +17.5 to -4.9 points (0.4..0.69: +17.5; 0.71..0.84: +11.0; 0.85..0.89: +7.3; 0.94..0.95: +3.6; 0.99..1.06: -0.7)

**kill conversion** (432 matches, 8313 moments, 2409 results): adds to the simple baseline (AUC 0.808 against 0.679 for burst_damage and target_health_pct alone).
- **burst_damage** (damage in the 2 s burst) rises from -13.8 to +28.9 points (250.0..258.5: -13.8; 267.5..278.5: -13.9; 289.5..301.5: -10.5; 315.5..331.5: -8.8; 348.5..368.5: +2.4; 391.5..417.5: +8.7; 456.5..512.5: +23.6)
- **target_ceiling** (target's health ceiling) falls from +38.0 to -15.1 points (0.4..0.56: +38.0; 0.69..0.7: +26.5; 0.76..0.84: +20.4; 0.85..0.86: +14.6; 0.88..0.94: +8.9; 0.99..1.0: -6.1; 1.1..1.1: -15.1)
- **target_healers_in_range** (target's healers in range) falls from +31.9 to -9.3 points (0.0..0.5: +31.9; 0.5..1.5: +7.3; 1.5..2.5: -5.4; 2.5..3.0: -9.3)
- **target_prot_up** (a prot on the target) falls from +6.4 to -11.5 points (0.0..0.5: +6.4; 0.5..1.0: -11.5)
- **target_health_pct** (target health % when the burst started) falls from +28.4 to -10.7 points (0.0..38.5: +28.4; 49.5..56.5: +10.6; 62.5..67.5: +2.9; 72.5..76.5: +0.6; 80.5..84.5: -1.6; 87.5..91.5: -4.4; 95.5..99.5: -8.8)
- **strength_gap** (attacking minus target team strength) rises from -5.9 to +12.7 points (-1183.0..-547.0: -5.9; -378.0..-308.0: -11.6; -216.5..-99.5: -1.7; -6.5..71.0: -1.0; 154.0..221.0: +6.3; 296.0..376.5: +5.7; 482.5..678.0: +11.4)
- **enemy_prots** (target team's prot skills) falls from +8.5 to -3.4 points (1.0..7.5: +8.5; 8.5..9.5: +3.2; 10.5..11.5: +0.1; 12.5..13.5: -0.9; 14.5..15.5: -1.0; 16.5..17.5: -3.0)
- **target_degen_pips** (degeneration on the target, pips (pressure.py)) rises from -1.4 to +5.4 points (0.0..0.05: -1.4; 0.35..1.35: +3.6; 2.25..2.65: +4.0; 2.95..3.55: +4.0; 4.25..4.95: +3.7; 5.35..5.85: -0.6; 6.75..8.65: +4.7)
- **attackers_interrupted** (interrupts on the attackers (5 s before to 2 s after)) falls from +1.1 to -15.4 points (0.0..0.5: +1.1; 0.5..1.5: -6.4; 1.5..2.5: -18.2; 2.5..4.0: -15.4)

**flag answer** (seconds an answer to an enemy capture was slower than possible; 375 matches, 3591 rows): adds to the simple baseline (typical error 15.5s against 27.9s for the median; explains 74% of the spread).
- **parked_s** (seconds the flag lay parked (dropped 5 s or more: not running yet)): 0.0..2.5: -5.3 s; 8.5..12.5: +4.7 s; 17.5..23.5: +18.9 s; 30.5..40.5: +35.7 s; 47.5..64.5: +50.7 s; 87.0..107.0: +65.9 s; 160.5..259.0: +72.9 s
- **own_deaths_during** (own deaths during the answer): 0.0..0.5: -3.7 s; 0.5..1.5: +6.2 s; 1.5..2.5: +16.5 s; 2.5..3.5: +24.2 s; 3.5..4.5: +33.3 s; 4.5..5.5: +42.7 s; 5.5..7.5: +49.2 s; 7.5..9.5: +50.1 s; 9.5..24.0: +46.1 s
- **enemy_deaths_during** (enemy deaths during the answer): 0.0..0.5: -3.8 s; 0.5..1.5: +7.9 s; 1.5..2.5: +16.6 s; 2.5..3.5: +20.5 s; 3.5..4.5: +25.1 s; 4.5..5.5: +23.6 s; 5.5..12.0: +41.2 s
- **carrier_damage_taken** (damage the carrier took while carrying): 0.0..0.5: -5.0 s; 30.5..56.5: -3.9 s; 85.5..120.5: -2.4 s; 172.5..225.5: -0.5 s; 278.5..354.5: +2.5 s; 458.5..589.5: +7.6 s; 790.0..1138.5: +16.6 s
- **enemies_in_the_way** (enemy presence along the runner's trip back to the spawn): 0.0..0.5: -4.5 s; 5.5..11.5: -3.2 s; 17.5..23.5: -2.3 s; 31.5..41.5: -0.5 s; 52.5..64.5: +1.8 s; 82.5..106.5: +6.0 s; 143.5..218.5: +13.1 s
- **possible_s** (fastest possible answer (s) from the flag model at the enemy's capture): 0.0..3.5: -8.8 s; 7.5..12.5: -4.2 s; 18.5..22.5: -0.4 s; 27.5..30.5: +2.8 s; 33.5..36.5: +4.2 s; 40.5..44.5: +4.1 s; 48.5..54.5: +2.4 s
- **runner_to_spawn** (runner's distance to its flag spawn when the enemy captured): 1.0..787.5: -6.1 s; 1505.0..2170.0: -4.0 s; 3011.5..3763.0: -0.7 s; 4295.5..4584.0: +1.7 s; 5007.5..5614.0: +1.6 s; 6270.5..6836.5: +2.7 s; 7460.5..8461.0: +2.4 s
- **flag_lead_at_enemy_cap** (own flag lead when the enemy captured): -80.0..-59.5: -2.9 s; -50.5..-40.5: +1.8 s; -33.5..-26.5: +2.8 s; -20.5..-14.5: +2.2 s; -7.5..-1.5: +0.5 s; 5.5..15.5: -2.5 s; 25.5..39.5: -3.0 s
- **quick_handoffs** (quick hand-offs (a teammate picked it up within 5 s)): 0.0..0.5: -1.4 s; 0.5..1.5: +4.6 s; 1.5..2.5: +7.5 s; 2.5..6.0: +26.8 s
- **morale_diff** (own minus enemy morale): -303.0..-111.5: +4.4 s; -75.5..-52.5: +5.1 s; -30.5..-15.5: +1.7 s; -2.5..3.5: -0.4 s; 15.5..30.5: -1.5 s; 50.5..74.5: -1.2 s; 94.5..140.5: -4.1 s

**lord damage** (Lord damage dealt in the next 10 s while players are in the enemy pit; 421 matches, 50294 rows): adds to the simple baseline (typical error 75.2 against 100.7 for the median; explains 44% of the spread).
  ('chance of any' curves: points of the chance of any Lord damage in the window; 'amount' curves: % more Lord damage when there is some.)
- **defenders (chance of any)** (own players in the pit): 0.0..0.5: +37.9 points; 0.5..1.5: +29.6 points; 1.5..2.5: +18.1 points; 2.5..3.5: -4.8 points; 3.5..4.5: -7.9 points; 4.5..5.5: -27.9 points; 5.5..6.5: -32.9 points; 6.5..7.5: -36.1 points; 7.5..8.0: -40.9 points
- **bodyguard (chance of any)** (own Bodyguard alive): 0.0..0.5: +25.9 points; 0.5..1.0: -10.5 points
- **npc_healing_10s (chance of any)** (healing on own pit NPCs and Lord in the last 10 s): 0.0..1.5: -9.0 points; 41.5..52.5: +10.1 points; 88.5..127.5: +12.4 points; 156.5..189.5: +13.8 points; 227.5..272.5: +15.2 points; 320.5..384.5: +16.4 points; 474.5..633.5: +18.0 points
- **minute (chance of any)** (match minute): 0.3..2.75: -25.1 points; 3.85..5.05: -8.7 points; 6.25..7.55: -6.8 points; 9.15..10.75: -3.7 points; 12.75..14.75: -1.6 points; 16.95..19.45: +0.1 points; 22.25..24.95: +14.6 points
- **knights (chance of any)** (own knights alive): 0.0..0.5: +10.3 points; 0.5..1.5: -8.0 points; 1.5..2.0: -10.7 points
- **attackers_share (chance of any)** (share of the attacking team's live players in the pit (OG comms: merge before pushing the pit)): 0.12..0.13: -10.1 points; 0.16..0.23: -8.2 points; 0.27..0.31: -5.5 points; 0.35..0.39: -7.4 points; 0.46..0.58: +2.0 points; 0.69..0.84: +9.0 points; 0.94..1.0: +12.2 points
- **attackers_lord_dps (chance of any)** (attackers' measured damage per second against a Lord (benchmarks)): 2.7..20.65: -28.2 points; 24.65..28.65: -10.0 points; 36.15..44.25: -1.0 points; 52.25..58.85: -0.3 points; 65.45..73.15: +1.6 points; 80.25..89.95: +10.8 points; 99.45..105.45: +11.8 points
- **attackers (chance of any)** (enemy players in the pit): 1.0..1.5: -7.0 points; 1.5..2.5: -4.6 points; 2.5..3.5: -3.6 points; 3.5..4.5: -0.7 points; 4.5..5.5: +5.3 points; 5.5..6.5: +6.4 points; 6.5..7.5: +7.0 points; 7.5..8.0: +10.9 points
- **full_pit_targets (chance of any)** (pit NPCs alive (targets the defending monks must watch, P9)): 0.0..0.5: +11.8 points; 0.5..1.5: +9.2 points; 1.5..2.5: +3.4 points; 2.5..3.5: -0.9 points; 3.5..4.5: -3.7 points; 4.5..5.5: -4.4 points; 5.5..6.0: -17.5 points
- **defenders_elsewhere (chance of any)** (own players alive outside the pit): 0.0..0.5: +4.1 points; 0.5..1.5: +4.6 points; 1.5..2.5: +4.9 points; 2.5..3.5: +4.4 points; 3.5..4.5: +2.7 points; 4.5..5.5: +0.0 points; 5.5..6.5: -0.3 points; 6.5..7.5: -12.0 points; 7.5..8.0: -12.3 points


## 6b. The learned nodes (step 2 of the learned causal map)

Each node uses only the causal-map links into it. A link's strength is how much worse the node predicts matches it never saw without that link's features (refit without them, same folds); supported when the gain is more than twice its spread across folds, rejected when dropping it helps by more than that, otherwise not clear yet.

**run outcome** (map R.3; 440 matches, 14544 cases, result rate 67%): log loss 0.5352 against 0.6358 for the simple baseline (adds to the simple baseline). Inputs 23 of a cap of 241.
- marks the situation but is an allocation decision (R-282: may still be a fix): escort
- reads backwards: likely a reaction, not a cause (R-285; never a fault or a fix): damage_so_far
- link K.13 -> R.3 [execution]: gain +0.0324 (+/- 0.0037), supported (min_capture_s)
- link S.scoreboard -> R.3 [state]: gain +0.01 (+/- 0.0016), supported (morale_diff, boost_clock)
- link P.10 -> R.3 [decision/state]: gain +0.0038 (+/- 0.002), not clear yet (stand_own, stand_enemy, enemy_boost_in, flag_lead...)
- link C.map -> R.3 [context]: gain +0.0036 (+/- 0.0027), not clear yet (run_dist)
- link A.allocation -> R.3 [decision/state]: gain +0.002 (+/- 0.0012), not clear yet (escort, own_main, enemy_main, enemy_power_play)
- link C.strength -> R.3 [context]: gain +0.0009 (+/- 0.0003), supported (strength_gap)
- link C.builds -> R.3 [context]: gain +0.0004 (+/- 0.0006), not clear yet (enemy_snares)
- link K.11 -> R.3 [execution]: gain -0.0005 (+/- 0.0007), not clear yet (crippled_so_far, knocked_down_so_far, other_control_so_far, damage_so_far...)
  - leans on **min_capture_s** (seconds the carrier needs at least to reach the stand from here, at its fastest expected carry speed (its speed skills; Denning)): +30.7 points at 0.0 to 3.85, -28.2 at 31.45 to 52.2
  - leans on **boost_clock** (boost clock (discovery, approved)): +4.0 points at -120.0 to -112.5, -20.0 at 101.5 to 120.0
  - leans on **run_dist** (distance from the team's spawn to the stand): +10.6 points at 3206.0 to 4438.0, +6.3 at 9247.5 to 9974.0

**flag swing** (map R.3; 440 matches, 16856 cases, average 0.2 s): mean absolute error (s) 26.597 against 28.1294 for the simple baseline (adds to the simple baseline). Inputs 28 of a cap of 421.
- marks the situation but is an allocation decision (R-282: may still be a fix): own_flag_duty
- link P.10 -> R.3 [state]: gain +0.81 (+/- 0.09), supported (waiting_runner, backup_flag, stand_own, stand_enemy...)
- link S.scoreboard -> R.3 [state]: gain +0.54 (+/- 0.09), supported (flag_lead, morale_diff)
- link C.strength -> R.3 [context]: gain +0.07 (+/- 0.03), supported (strength_gap)
- link R.1 -> R.3 [state]: gain +0.01 (+/- 0.01), not clear yet (own_deaths_30s, enemy_deaths_30s)
- link A.allocation -> R.3 [decision/state]: gain +0.0 (+/- 0.02), not clear yet (own_alive, enemy_alive, own_main, enemy_main...)
- link C.map -> R.3 [context]: gain +0.0 (+/- 0.01), not clear yet (run_dist)
- link C.clock -> R.3 [state]: gain -0.01 (+/- 0.01), not clear yet (minute, res_in)
  - leans on **flag_lead** (flag lead now (s)): +14.0 s at -137.0 to -62.5, -14.7 at 62.5 to 109.0
  - leans on **morale_diff** (morale, own minus enemy (discovery, approved)): -10.0 s at -445.0 to -178.5, +11.1 at 194.5 to 430.0
  - leans on **strength_gap** (team strength gap): -5.2 s at -1183.0 to -573.5, +4.3 at 573.5 to 1183.0

**run defence** (map R.3; 440 matches, 14544 cases, result rate 67%): log loss 0.5304 against 0.6358 for the simple baseline (adds to the simple baseline). Inputs 22 of a cap of 241.
- link S.scoreboard -> R.3 [state]: gain +0.0385 (+/- 0.0022), supported (boost_clock, stand, flag_lead, morale_diff...)
- link K.13 -> R.3 [state]: gain +0.0335 (+/- 0.0037), supported (min_capture_s)
- link C.map -> R.3 [context]: gain +0.0044 (+/- 0.0026), not clear yet (run_dist)
- link P.10 -> R.3 [state]: gain +0.0008 (+/- 0.0005), not clear yet (runner_class)
- link A.allocation -> R.3 [state]: gain +0.0007 (+/- 0.0006), not clear yet (escort, att_main, def_main)
- link C.strength -> R.3 [context]: gain +0.0006 (+/- 0.0005), not clear yet (strength_gap)
- link K.5 -> R.3 [execution]: gain +0.0002 (+/- 0.0002), not clear yet (healing_monks_own)
- link K.11 -> R.3 [execution]: gain +0.0001 (+/- 0.0002), not clear yet (def_snare_near)
- link A.mesa_free -> R.3 [state]: gain -0.0002 (+/- 0.0006), not clear yet (def_free, pushers_so_far, control_so_far, damage_so_far)
- link C.builds -> R.3 [context]: gain -0.0002 (+/- 0.0007), not clear yet (own_snares, own_area_damage, enemy_snares_v_own_speed)
  - leans on **min_capture_s** (seconds the carrier needs at least to reach the stand from here (its speed skills)): +32.2 points at 0.0 to 3.85, -29.1 at 31.45 to 52.2
  - leans on **stand** (stand (discovery, approved)): -9.2 points at -1.0 to -0.5, +5.6 at 0.5 to 1.0
  - leans on **flag_lead** (flag lead (discovery, approved)): -16.2 points at -137.0 to -58.5, -0.4 at 61.5 to 86.0

**capture speed** (map R.3; 423 matches, 3760 cases, average 39.9 s): mean absolute error (s) 13.4784 against 16.0074 for the simple baseline (adds to the simple baseline). Inputs 10 of a cap of 94.
- reads backwards: likely a reaction, not a cause (R-285; never a fault or a fix): def_snare_near
- link K.13 -> R.3 [state]: gain +2.27 (+/- 0.19), supported (min_capture_s)
- link A.allocation -> R.3 [decision/state]: gain +0.47 (+/- 0.1), supported (defenders_free, escort)
- link C.map -> R.3 [context]: gain +0.42 (+/- 0.05), supported (run_dist)
- link P.10 -> R.3 [state]: gain +0.2 (+/- 0.05), supported (runner_class)
- link C.strength -> R.3 [context]: gain +0.03 (+/- 0.02), not clear yet (strength_gap)
- link K.11 -> R.3 [execution]: gain -0.04 (+/- 0.02), not clear yet (pushers_10s, control_10s, damage_10s, def_snare_near)
  - leans on **min_capture_s** (seconds the carrier needed at least, at its fastest expected carry speed (its speed skills)): -16.1 s at 0.3 to 9.55, +15.0 at 36.35 to 45.4
  - leans on **escort** (the runner's escorts): -3.9 s at 0.0 to 0.5, +11.1 at 6.5 to 7.0
  - leans on **run_dist** (distance from the runner's spawn to the stand): +6.2 s at 4133.0 to 4423.5, -4.7 at 9246.5 to 9974.0

**power play** (map K.4; 437 matches, 3890 cases, result rate 41%): log loss 0.3695 against 0.6781 for the simple baseline (adds to the simple baseline). Inputs 25 of a cap of 80.
- reads backwards: likely a reaction, not a cause (R-285; never a fault or a fix): blind_secs_on_own_10s
- measured but not fitted (the enemy's response during the window): enemy_prots_10s, enemy_heal_s, enemy_kite_10s, enemy_baits_10s
- link A.allocation -> K.4 [state]: gain +0.034 (+/- 0.004), supported (size, own_main, enemy_main, short_dead...)
- link K.2 -> K.4 [execution]: gain +0.0223 (+/- 0.002), supported (dps_v_usual)
- link P.24 -> K.4 [execution]: gain +0.0098 (+/- 0.0025), supported (knockdowns_10s, knockdowns_on_casting_10s)
- link C.strength -> K.4 [context]: gain +0.0071 (+/- 0.003), supported (strength_gap)
- link P.1 -> K.4 [execution]: gain +0.0065 (+/- 0.0022), supported (spikes_on_healers, healer_damage_share)
- link S.scoreboard -> K.4 [state]: gain +0.0048 (+/- 0.0013), supported (down_diff_s, carrying_diff)
- link P.25 -> K.4 [execution]: gain +0.0048 (+/- 0.0016), supported (disable_10s)
- link P.2 -> K.4 [execution]: gain +0.0046 (+/- 0.0031), not clear yet (spikes_10s, spike_spread)
- link P.22 -> K.4 [execution]: gain +0.0026 (+/- 0.0009), supported (degen_10s)
- link P.26 -> K.4 [execution]: gain +0.002 (+/- 0.0007), supported (castprev_10s)
- link P.14 -> K.4 [decision]: gain +0.0009 (+/- 0.0009), not clear yet (pushed)
- link R.3 -> K.4 [state]: gain -0.0001 (+/- 0.0004), not clear yet (flag_lead)
- link K.11 -> K.4 [execution]: gain -0.0004 (+/- 0.0004), not clear yet (blind_secs_on_own_10s)
- link C.builds -> K.4 [context]: gain -0.0008 (+/- 0.0005), not clear yet (enemy_strips_v_own_prots)
  - leans on **short_dead** (share of the enemy's missing player-seconds: dead): -18.5 points at 0.0 to 0.01, +15.0 at 0.99 to 1.0
  - leans on **dps_v_usual** (own damage per second against the usual of the players alive): -32.4 points at 0.0 to 0.58, +23.9 at 3.09 to 21.09
  - leans on **window_s** (seconds the power play lasted): -13.6 points at 14.0 to 30.5, +31.8 at 93.5 to 351.0

**fight outcome** (map R.2; 440 matches, 3409 cases, result rate 47%): log loss 0.221 against 0.6911 for the simple baseline (adds to the simple baseline). Inputs 33 of a cap of 79.
- reads backwards: likely a reaction, not a cause (R-285; never a fault or a fix): blind_attacks_diff, blind_defensive_secs_diff, disable_diff, hex_secs_diff, knockdowns_on_casting_diff, strip_right_diff
- link S.scoreboard -> R.2 [state]: gain +0.0946 (+/- 0.0142), supported (morale_diff, fight_state, down_diff_s, alive_diff...)
- link P.2 -> R.2 [execution]: gain +0.0242 (+/- 0.0036), supported (spike_spread_diff, spikes_diff)
- link A.allocation -> R.2 [state]: gain +0.0195 (+/- 0.0051), supported (own_local, enemy_local)
- link K.1 -> R.2 [execution]: gain +0.0193 (+/- 0.0023), supported (dps_v_usual_diff)
- link P.17 -> R.2 [execution]: gain +0.0162 (+/- 0.002), supported (ready_interrupt_diff, dazed_casts_diff, blind_attacks_diff)
- link C.builds -> R.2 [context]: gain +0.0037 (+/- 0.0009), supported (own_hexes, own_heals)
- link P.13 -> R.2 [execution]: gain +0.0012 (+/- 0.0003), supported (peel_defensive_diff)
- link P.5 -> R.2 [execution]: gain +0.0008 (+/- 0.0009), not clear yet (hex_secs_diff, hex_right_diff)
- link P.23 -> R.2 [execution]: gain +0.0008 (+/- 0.0004), supported (baits_diff)
- link C.strength -> R.2 [context]: gain +0.0005 (+/- 0.0009), not clear yet (strength_gap)
- link P.24 -> R.2 [execution]: gain +0.0003 (+/- 0.0013), not clear yet (knockdowns_diff, knockdowns_on_casting_diff)
- link P.22 -> R.2 [execution]: gain +0.0002 (+/- 0.0002), not clear yet (degen_diff)
- link P.26 -> R.2 [execution]: gain +0.0002 (+/- 0.0005), not clear yet (castprev_diff)
- link P.21 -> R.2 [execution]: gain +0.0 (+/- 0.0007), not clear yet (kite_secs_diff)
- link P.1 -> R.2 [execution]: gain -0.0001 (+/- 0.0005), not clear yet (healer_focus_diff)
- link P.27 -> R.2 [execution]: gain -0.0001 (+/- 0.0008), not clear yet (prekite_secs_diff)
- link P.19 -> R.2 [execution]: gain -0.0006 (+/- 0.0006), not clear yet (blind_front_secs_diff, blind_defensive_secs_diff)
- link P.25 -> R.2 [execution]: gain -0.0008 (+/- 0.0011), not clear yet (disable_diff)
- link P.18 -> R.2 [execution]: gain -0.0017 (+/- 0.0014), not clear yet (strip_right_diff, strip_value_diff)
  - leans on **morale_diff** (morale, own minus enemy (discovery, approved)): -27.3 points at -470.0 to -214.5, +38.2 at 215.5 to 410.0
  - leans on **own_local** (own players in the fight): -40.0 points at 0.0 to 0.5, +24.3 at 7.5 to 8.0
  - leans on **enemy_local** (enemy players in the fight): +31.5 points at 0.0 to 0.5, -23.2 at 7.5 to 8.0

**split chance** (map A.allocation; 440 matches, 32528 cases, result rate 14%): log loss 0.3464 against 0.4006 for the simple baseline (adds to the simple baseline). Inputs 19 of a cap of 223.
- link S.scoreboard -> A.allocation [state]: gain +0.0281 (+/- 0.0021), supported (flag_lead, own_alive, enemy_alive, own_main...)
- link C.builds -> A.allocation [context]: gain +0.0106 (+/- 0.0026), supported (own_speed_power, own_escapes, own_snare_power, enemy_snare_power...)
- link C.clock -> A.allocation [state]: gain +0.0024 (+/- 0.0003), supported (minute, res_in)
- link C.strength -> A.allocation [context]: gain +0.0 (+/- 0.0004), not clear yet (strength_gap)
  - leans on **own_main** (own main): +28.9 points at 0.0 to 2.5, -16.2 at 7.5 to 8.0
  - leans on **spike_build_own** (own build is a spike build (discovery, approved)): +6.6 points at 0.0 to 0.5, -13.7 at 0.5 to 1.0
  - leans on **split_diff** (players splitting, own minus enemy (discovery, approved)): -17.6 points at -6.0 to -4.5, -0.5 at 1.5 to 5.0

**split answer** (map P.11; 312 matches, 1205 cases, average -5.5 s): mean absolute error (s) 15.7652 against 18.1071 for the simple baseline (adds to the simple baseline). Inputs 10 of a cap of 30.
- link A.allocation -> P.11 [state]: gain +0.82 (+/- 0.26), supported (size)
- link A.mesa_free -> P.11 [state]: gain +0.6 (+/- 0.1), supported (def_free, nearest_to_base)
- link S.scoreboard -> P.11 [state]: gain +0.54 (+/- 0.13), supported (flag_lead, def_alive, att_main, split_diff)
- link C.strength -> P.11 [context]: gain -0.0 (+/- 0.05), not clear yet (strength_gap)
- link C.clock -> P.11 [state]: gain -0.01 (+/- 0.03), not clear yet (minute)
- link C.builds -> P.11 [context]: gain -0.02 (+/- 0.04), not clear yet (own_area_damage)
  - leans on **size** (split size): +14.9 s at 1.0 to 1.5, -11.3 at 5.5 to 8.0
  - leans on **nearest_to_base** (nearest defender to its base at the split's entry): +9.4 s at 31.0 to 420.0, +9.7 at 6858.5 to 16553.0
  - leans on **split_diff** (players splitting, own minus enemy (discovery, approved)): -5.5 s at -6.0 to -5.5, +9.2 at 2.5 to 4.0

**split effect** (map R.5; 312 matches, 1205 cases, result rate 35%): log loss 0.6152 against 0.647 for the simple baseline (adds to the simple baseline). Inputs 15 of a cap of 20.
- link S.scoreboard -> R.5 [state]: gain +0.0191 (+/- 0.0044), supported (def_npc_value, def_free, morale_diff, flag_lead...)
- link C.builds -> R.5 [context]: gain +0.0055 (+/- 0.0008), supported (enemy_prots)
- link K.13 -> R.5 [execution]: gain +0.004 (+/- 0.0006), supported (split_speed_power, own_escapes_power)
- link P.11 -> R.5 [state]: gain +0.0014 (+/- 0.0009), not clear yet (latency, defenders)
- link C.strength -> R.5 [context]: gain +0.001 (+/- 0.0009), not clear yet (strength_gap)
- link A.allocation -> R.5 [decision/state]: gain +0.0004 (+/- 0.001), not clear yet (size, main_diff)
- link K.11 -> R.5 [state]: gain +0.0003 (+/- 0.001), not clear yet (def_snare_present)
- link K.8 -> R.5 [decision]: gain -0.0009 (+/- 0.0016), not clear yet (split_healers)
  - leans on **enemy_prots** (prot skills on the defenders' bars (discovery, approved)): +4.8 points at 1.0 to 9.5, -3.3 at 14.5 to 19.0
  - leans on **morale_diff** (morale, own minus enemy (discovery, approved)): -6.2 points at -430.0 to -128.0, +4.3 at 91.5 to 395.0
  - leans on **lord_damage_diff** (Lord damage, own minus enemy (discovery, approved)): -4.3 points at -17769.0 to -661.5, -7.9 at 1367.0 to 16474.0

**pit npc loss** (map R.5; 439 matches, 46654 cases, result rate 18%): log loss 0.3706 against 0.4791 for the simple baseline (adds to the simple baseline). Inputs 18 of a cap of 431.
- reads backwards: likely a reaction, not a cause (R-285; never a fault or a fix): npc_healing_10s
- measured but not fitted (the enemy's response during the window): npc_damage_5s
- link P.11 -> R.5 [decision]: gain +0.0652 (+/- 0.0033), supported (defenders, defender_healers, defenders_elsewhere)
- link S.scoreboard -> R.5 [state]: gain +0.0098 (+/- 0.001), supported (knights, archers, bodyguard, full_pit_targets)
- link C.builds -> R.5 [context]: gain +0.0033 (+/- 0.0015), supported (attackers_lord_dps, attackers_area_damage)
- link C.strength -> R.5 [context]: gain +0.0022 (+/- 0.001), supported (strength_gap)
- link A.allocation -> R.5 [state]: gain +0.002 (+/- 0.0003), supported (attackers, attacker_healers, attackers_share, attackers_outside)
- link C.clock -> R.5 [state]: gain +0.0019 (+/- 0.0007), supported (seconds_in_pit, res_in, minute)
- link K.6 -> R.5 [execution]: gain +0.0004 (+/- 0.0002), supported (npc_healing_10s)
  - leans on **defenders** (own players in the pit): +35.7 points at 0.0 to 0.5, -33.4 at 7.5 to 8.0
  - leans on **attackers_lord_dps** (attackers' measured damage per second against NPCs): -27.4 points at 2.7 to 23.55, +19.2 at 107.05 to 188.3
  - leans on **defenders_elsewhere** (own players alive outside the pit): +13.0 points at 0.0 to 0.5, -4.3 at 7.5 to 8.0

**collapse** (map R.1; 397 matches, 2842 cases, result rate 13%): log loss 0.3086 against 0.3928 for the simple baseline (adds to the simple baseline). Inputs 18 of a cap of 18; pruned: split_escapes, split_speed_power, escape_ready.
- marks the situation (predicts the previous result as well as the next; never a fix): split_self_defence
- marks the situation but is an allocation decision (R-282: may still be a fix): split_healers
- link C.strength -> R.1 [context]: gain +0.0117 (+/- 0.0027), supported (strength_gap)
- link K.1 -> R.1 [state]: gain +0.0095 (+/- 0.0015), supported (def_dps)
- link K.9 -> R.1 [state]: gain +0.0052 (+/- 0.0018), supported (split_dp)
- link A.allocation -> R.1 [decision/state]: gain +0.0029 (+/- 0.0009), supported (size, main_diff)
- link P.20 -> R.1 [execution]: gain +0.0022 (+/- 0.0011), not clear yet (depth_at_arrival, depth_median)
  - alone: depth_at_arrival (nearest split member's distance to the defending pit when the first defender arrived): gain +0.0003 (+/- 0.0006), not clear yet
  - alone: depth_median (nearest split member's median distance to the defending pit over the split): gain -0.0007 (+/- 0.0015), not clear yet
- link K.5 -> R.1 [decision/execution/state]: gain +0.0017 (+/- 0.001), not clear yet (split_healers, split_self_defence, healing_monks_enemy)
- link P.11 -> R.1 [state]: gain +0.0012 (+/- 0.0008), not clear yet (latency)
- link K.11 -> R.1 [state]: gain -0.0003 (+/- 0.0017), not clear yet (def_snare_present)
- link C.builds -> R.1 [context]: gain -0.0003 (+/- 0.0004), not clear yet (split_npc_dps)
- link S.scoreboard -> R.1 [state]: gain -0.0008 (+/- 0.0012), not clear yet (def_npc_value)
- link P.9 -> R.1 [execution/state]: gain -0.0028 (+/- 0.001), rejected (defenders_10s, contact_diff, npc_hit_to_arrival, res_in_at_arrival)
  - alone: defenders_10s (defenders arriving within 10 s of the first (arrival spread)): gain -0.0006 (+/- 0.0009), not clear yet
  - alone: contact_diff (defenders arriving within 5 s of the first, minus the split's size (numbers at contact)): gain -0.0005 (+/- 0.0009), not clear yet
  - alone: npc_hit_to_arrival (seconds from the split's first hit on an NPC to the first defender's arrival): gain -0.0009 (+/- 0.0009), not clear yet
  - alone: res_in_at_arrival (seconds to the next res when the first defender arrived): gain -0.0008 (+/- 0.0008), not clear yet
  - leans on **def_dps** (the defenders who came: their usual damage per second, summed (Denning: can they kill it)): -21.9 points at 0.0 to 1.2, +22.7 at 41.75 to 52.4
  - leans on **strength_gap** (splitting team's strength gap): +20.9 points at -1183.0 to -530.5, -9.2 at 616.5 to 1183.0
  - leans on **split_dp** (worst morale among the split members (death penalty lowers max health; Denning)): +24.7 points at -60.0 to -44.0, -10.5 at 9.5 to 10.0

## 7. The usual play

Each choice against the most common one in that kind of decision, in win-chance points over the decision's window, adjusted for the situation, with a 90% range from resampling whole matches. CLEAR = the range excludes 0. Win chance comes from a model that never saw the match. The same comparison over the 30 s BEFORE the decision is a placebo test: a choice can't cause what came before it, so a clear difference there means the effect is partly who makes that choice.

**after wipe** (1028 decisions, 417 matches; usual: pushed the pit)
- reset (n 157): -2.7 [-4.7, -1.1] CLEAR; in the 30 s before: -0.6 [-2.3, +1.0]
- took the flag (n 110): -2.0 [-5.3, +0.6]; in the 30 s before: +0.6 [-1.3, +3.1]
  By map (raw win-chance change against the usual choice on the same map; maps with 10+ cases of both):
  - reset, Corrupted Isle: -4.7 (n 19 against 89)
  - reset, Druid's Isle: -0.8 (n 24 against 112)
  - reset, Isle of Jade: -2.0 (n 29 against 105)
  - reset, Isle of Meditation: -0.4 (n 28 against 129)
  - reset, Isle of Solitude: -3.5 (n 18 against 124)
  - reset, Isle of Weeping Stone: -8.4 (n 13 against 59)
  - reset, Uncharted Isle: -10.2 (n 11 against 104)
  - took the flag, Corrupted Isle: +4.9 (n 18 against 89)
  - took the flag, Druid's Isle: -1.2 (n 19 against 112)
  - took the flag, Isle of Jade: -8.2 (n 24 against 105)
  - took the flag, Isle of Meditation: -4.7 (n 18 against 129)
  - took the flag, Isle of Weeping Stone: -2.9 (n 10 against 59)
  - took the flag, Uncharted Isle: -2.9 (n 11 against 104)

**boost clock** (1629 decisions, 410 matches; usual: not running, fought)
- not running, fell back (n 269): -0.5 [-1.6, +0.6]; in the 30 s before: -0.3 [-1.2, +0.7]
- running, advanced (n 228): +1.9 [+0.6, +3.3] CLEAR; in the 30 s before: +1.2 [+0.1, +2.2] ALREADY DIFFERENT BEFORE: partly who chooses it
- not running, advanced (n 213): +0.5 [-0.4, +1.7]; in the 30 s before: +0.5 [-0.3, +1.2]
- running, fought (n 189): +2.8 [+1.4, +3.9] CLEAR; in the 30 s before: +0.1 [-0.8, +1.0]
- running, fell back (n 138): +2.3 [+0.7, +3.8] CLEAR; in the 30 s before: +0.2 [-1.1, +1.4]
- not running, held (n 128): -0.2 [-1.4, +1.0]; in the 30 s before: -0.7 [-1.6, +0.2]
- running, held (n 87): +1.4 [+0.0, +2.7] CLEAR; in the 30 s before: +1.0 [+0.1, +2.2] ALREADY DIFFERENT BEFORE: partly who chooses it
- not running, to the spawn (n 23): +1.0 [-1.0, +3.1]; in the 30 s before: -0.2 [-2.9, +2.2]
- running, to the spawn (n 7): +2.4 [-0.4, +4.8]; in the 30 s before: +2.0 [-2.1, +5.9]
  By fight state (fightstate.py: enemy minus own expected deaths in the next 10 s; decisions split into thirds; raw win-chance change, against the usual choice in the same third):
  - not running, fell back, behind in the fight (lowest third, -0.12 or less): -0.4 (n 139 against 153)
  - not running, fell back, middle third: -0.8 (n 80 against 119)
  - not running, fell back, ahead in the fight (top third, above -0.01): -1.8 (n 50 against 75)
  - running, advanced, behind in the fight (lowest third, -0.12 or less): +0.7 (n 36 against 153)
  - running, advanced, middle third: +2.2 (n 76 against 119)
  - running, advanced, ahead in the fight (top third, above -0.01): +2.2 (n 116 against 75)
  - not running, advanced, behind in the fight (lowest third, -0.12 or less): +0.3 (n 59 against 153)
  - not running, advanced, middle third: -0.1 (n 83 against 119)
  - not running, advanced, ahead in the fight (top third, above -0.01): +1.7 (n 71 against 75)
  - running, fought, behind in the fight (lowest third, -0.12 or less): -0.2 (n 42 against 153)
  - running, fought, middle third: +1.8 (n 65 against 119)
  - running, fought, ahead in the fight (top third, above -0.01): +4.3 (n 82 against 75)
  - running, fell back, behind in the fight (lowest third, -0.12 or less): -1.8 (n 37 against 153)
  - running, fell back, middle third: +2.5 (n 52 against 119)
  - running, fell back, ahead in the fight (top third, above -0.01): +4.2 (n 49 against 75)
  - not running, held, behind in the fight (lowest third, -0.12 or less): -0.7 (n 49 against 153)
  - not running, held, middle third: -0.7 (n 36 against 119)
  - not running, held, ahead in the fight (top third, above -0.01): +0.3 (n 43 against 75)
  - running, held, behind in the fight (lowest third, -0.12 or less): too few yet (n 9 against 153; means 0.1 against -0.0)
  - running, held, middle third: +1.1 (n 31 against 119)
  - running, held, ahead in the fight (top third, above -0.01): +1.6 (n 47 against 75)
  - not running, to the spawn, behind in the fight (lowest third, -0.12 or less): +0.5 (n 16 against 153)
  - not running, to the spawn, middle third: too few yet (n 2 against 119; means 0.0 against -0.3)
  - not running, to the spawn, ahead in the fight (top third, above -0.01): too few yet (n 5 against 75; means 1.3 against -2.0)
  - running, to the spawn, behind in the fight (lowest third, -0.12 or less): too few yet (n 3 against 153; means 3.3 against -0.0)
  - running, to the spawn, middle third: too few yet (n 3 against 119; means 2.1 against -0.3)
  - running, to the spawn, ahead in the fight (top third, above -0.01): too few yet (n 1 against 75; means 0.0 against -2.0)
  By snare matchup (movepower.py: enemy snare power of the live players minus own speed power; decisions split into thirds; raw win-chance change, against the usual choice in the same third):
  - not running, fell back, little enemy snare for own speed (lowest third, -28 or less): -1.0 (n 86 against 89)
  - not running, fell back, middle third: +0.1 (n 94 against 129)
  - not running, fell back, a lot of enemy snare for own speed (top third, above -3): -1.3 (n 89 against 129)
  - running, advanced, little enemy snare for own speed (lowest third, -28 or less): +2.0 (n 85 against 89)
  - running, advanced, middle third: +1.6 (n 74 against 129)
  - running, advanced, a lot of enemy snare for own speed (top third, above -3): +0.3 (n 69 against 129)
  - not running, advanced, little enemy snare for own speed (lowest third, -28 or less): -0.4 (n 80 against 89)
  - not running, advanced, middle third: +0.6 (n 74 against 129)
  - not running, advanced, a lot of enemy snare for own speed (top third, above -3): +1.1 (n 59 against 129)
  - running, fought, little enemy snare for own speed (lowest third, -28 or less): +1.9 (n 75 against 89)
  - running, fought, middle third: +1.4 (n 52 against 129)
  - running, fought, a lot of enemy snare for own speed (top third, above -3): +2.6 (n 62 against 129)
  - running, fell back, little enemy snare for own speed (lowest third, -28 or less): +0.6 (n 58 against 89)
  - running, fell back, middle third: +3.4 (n 41 against 129)
  - running, fell back, a lot of enemy snare for own speed (top third, above -3): +1.3 (n 39 against 129)
  - not running, held, little enemy snare for own speed (lowest third, -28 or less): -0.8 (n 36 against 89)
  - not running, held, middle third: -1.2 (n 41 against 129)
  - not running, held, a lot of enemy snare for own speed (top third, above -3): -0.0 (n 51 against 129)
  - running, held, little enemy snare for own speed (lowest third, -28 or less): +0.6 (n 31 against 89)
  - running, held, middle third: +0.7 (n 31 against 129)
  - running, held, a lot of enemy snare for own speed (top third, above -3): +0.8 (n 25 against 129)
  - not running, to the spawn, little enemy snare for own speed (lowest third, -28 or less): too few yet (n 5 against 89; means 0.3 against -0.6)
  - not running, to the spawn, middle third: too few yet (n 5 against 129; means 2.6 against -0.8)
  - not running, to the spawn, a lot of enemy snare for own speed (top third, above -3): +0.3 (n 13 against 129)
  - running, to the spawn, little enemy snare for own speed (lowest third, -28 or less): too few yet (n 2 against 89; means 1.0 against -0.6)
  - running, to the spawn, middle third: too few yet (n 2 against 129; means 0.0 against -0.8)
  - running, to the spawn, a lot of enemy snare for own speed (top third, above -3): too few yet (n 3 against 129; means 4.7 against -0.3)
  By map (raw win-chance change against the usual choice on the same map; maps with 10+ cases of both):
  - not running, fell back, Corrupted Isle: +2.8 (n 41 against 41)
  - not running, fell back, Druid's Isle: -1.6 (n 40 against 42)
  - not running, fell back, Isle of Jade: -3.0 (n 24 against 54)
  - not running, fell back, Isle of Meditation: -0.3 (n 46 against 72)
  - not running, fell back, Isle of Solitude: -0.5 (n 35 against 48)
  - not running, fell back, Isle of Weeping Stone: -6.0 (n 15 against 16)
  - not running, fell back, Uncharted Isle: -0.5 (n 49 against 47)
  - running, advanced, Corrupted Isle: +1.7 (n 37 against 41)
  - running, advanced, Druid's Isle: +1.0 (n 23 against 42)
  - running, advanced, Imperial Isle: +1.7 (n 10 against 10)
  - running, advanced, Isle of Jade: -3.3 (n 13 against 54)
  - running, advanced, Isle of Meditation: +3.4 (n 54 against 72)
  - running, advanced, Isle of Solitude: +2.4 (n 35 against 48)
  - running, advanced, Isle of Weeping Stone: -1.6 (n 29 against 16)
  - running, advanced, Uncharted Isle: -1.9 (n 22 against 47)
  - not running, advanced, Corrupted Isle: +4.6 (n 39 against 41)
  - not running, advanced, Druid's Isle: +3.1 (n 18 against 42)
  - not running, advanced, Imperial Isle: +0.9 (n 11 against 10)
  - not running, advanced, Isle of Jade: -1.7 (n 18 against 54)
  - not running, advanced, Isle of Meditation: +0.9 (n 38 against 72)
  - not running, advanced, Isle of Solitude: -0.7 (n 37 against 48)
  - not running, advanced, Uncharted Isle: -2.0 (n 39 against 47)
  - running, fought, Corrupted Isle: +1.8 (n 19 against 41)
  - running, fought, Druid's Isle: +0.3 (n 38 against 42)
  - running, fought, Isle of Jade: +1.0 (n 12 against 54)
  - running, fought, Isle of Meditation: +1.2 (n 45 against 72)
  - running, fought, Isle of Solitude: +3.7 (n 33 against 48)
  - running, fought, Uncharted Isle: +2.5 (n 21 against 47)
  - running, fell back, Corrupted Isle: +5.4 (n 16 against 41)
  - running, fell back, Druid's Isle: +3.7 (n 14 against 42)
  - running, fell back, Isle of Meditation: +1.0 (n 26 against 72)
  - running, fell back, Isle of Solitude: +1.1 (n 28 against 48)
  - running, fell back, Isle of Weeping Stone: -4.2 (n 16 against 16)
  - running, fell back, Uncharted Isle: +2.2 (n 27 against 47)
  - not running, held, Corrupted Isle: -0.9 (n 17 against 41)
  - not running, held, Druid's Isle: -1.7 (n 18 against 42)
  - not running, held, Isle of Jade: -0.3 (n 27 against 54)
  - not running, held, Isle of Meditation: +1.3 (n 13 against 72)
  - not running, held, Isle of Solitude: -1.0 (n 29 against 48)
  - running, held, Isle of Jade: -0.1 (n 30 against 54)
  - running, held, Isle of Solitude: +1.8 (n 12 against 48)
  - running, held, Uncharted Isle: +4.1 (n 10 against 47)

**eight v eight or flag** (4046 decisions, 411 matches; usual: flag game)
- commit all 8 (n 1109): +0.3 [-0.7, +1.3]; in the 30 s before: -1.2 [-1.7, -0.7] ALREADY DIFFERENT BEFORE: partly who chooses it
  By map (raw win-chance change against the usual choice on the same map; maps with 10+ cases of both):
  - commit all 8, Corrupted Isle: -0.7 (n 114 against 390)
  - commit all 8, Druid's Isle: -0.9 (n 216 against 216)
  - commit all 8, Imperial Isle: -2.1 (n 48 against 204)
  - commit all 8, Isle of Jade: +3.0 (n 206 against 191)
  - commit all 8, Isle of Meditation: -0.1 (n 174 against 395)
  - commit all 8, Isle of Solitude: -1.5 (n 159 against 432)
  - commit all 8, Isle of Weeping Stone: -0.9 (n 73 against 289)
  - commit all 8, Nomad's Isle: +1.1 (n 27 against 102)
  - commit all 8, Uncharted Isle: +0.3 (n 89 against 715)

**enemy pickup** (5454 decisions, 423 matches; usual: already running, advanced)
- held, fell back (n 695): -0.3 [-1.3, +0.7]; in the 30 s before: -2.3 [-3.1, -1.6] ALREADY DIFFERENT BEFORE: partly who chooses it
- held, advanced (n 673): +0.4 [-0.7, +1.5]; in the 30 s before: -1.4 [-2.3, -0.5] ALREADY DIFFERENT BEFORE: partly who chooses it
- already running, fell back (n 600): +0.2 [-0.8, +1.3]; in the 30 s before: -0.3 [-1.3, +0.6]
- held, fought (n 551): -1.0 [-2.1, +0.4]; in the 30 s before: -1.7 [-2.5, -0.9] ALREADY DIFFERENT BEFORE: partly who chooses it
- already running, fought (n 485): -1.4 [-2.5, -0.2] CLEAR; in the 30 s before: -0.0 [-0.8, +0.5]
- ran, fell back (n 428): +1.4 [-0.0, +2.7]; in the 30 s before: -1.2 [-2.1, -0.3] ALREADY DIFFERENT BEFORE: partly who chooses it
- ran, advanced (n 302): +0.3 [-0.9, +1.5]; in the 30 s before: -0.5 [-1.7, +0.5]
- already running, held (n 269): -0.9 [-2.3, +0.5]; in the 30 s before: -0.2 [-1.3, +0.8]
- held, held (n 229): +0.6 [-0.9, +2.2]; in the 30 s before: -1.7 [-2.9, -0.7] ALREADY DIFFERENT BEFORE: partly who chooses it
- ran, fought (n 223): +0.7 [-0.6, +2.4]; in the 30 s before: -1.5 [-2.4, -0.5] ALREADY DIFFERENT BEFORE: partly who chooses it
- ran, held (n 121): +1.0 [-0.6, +2.3]; in the 30 s before: -0.7 [-1.8, +0.4]
- held, to the spawn (n 12): +2.1 [-5.1, +9.4]; in the 30 s before: +0.4 [-3.2, +3.7]
- held (n 10): -9.9 [-14.8, -5.9] CLEAR; in the 30 s before: +10.2 [+7.5, +13.3] ALREADY DIFFERENT BEFORE: partly who chooses it
- ran, to the spawn (n 10): -1.2 [-4.5, +2.5]; in the 30 s before: -1.8 [-3.4, -0.4] ALREADY DIFFERENT BEFORE: partly who chooses it
- already running, to the spawn (n 8): +6.6 [-2.3, +16.7]; in the 30 s before: -0.1 [-4.3, +2.9]
  By fight state (fightstate.py: enemy minus own expected deaths in the next 10 s; decisions split into thirds; raw win-chance change, against the usual choice in the same third):
  - held, fell back, behind in the fight (lowest third, -0.01 or less): -1.5 (n 298 against 232)
  - held, fell back, middle third: -1.3 (n 182 against 379)
  - held, fell back, ahead in the fight (top third, above +0.03): +0.3 (n 215 against 227)
  - held, advanced, behind in the fight (lowest third, -0.01 or less): -1.4 (n 166 against 232)
  - held, advanced, middle third: -1.2 (n 162 against 379)
  - held, advanced, ahead in the fight (top third, above +0.03): +0.0 (n 345 against 227)
  - already running, fell back, behind in the fight (lowest third, -0.01 or less): -0.1 (n 271 against 232)
  - already running, fell back, middle third: +0.2 (n 218 against 379)
  - already running, fell back, ahead in the fight (top third, above +0.03): +0.9 (n 111 against 227)
  - held, fought, behind in the fight (lowest third, -0.01 or less): -1.9 (n 146 against 232)
  - held, fought, middle third: -2.5 (n 100 against 379)
  - held, fought, ahead in the fight (top third, above +0.03): -1.7 (n 305 against 227)
  - already running, fought, behind in the fight (lowest third, -0.01 or less): -1.2 (n 159 against 232)
  - already running, fought, middle third: -1.9 (n 156 against 379)
  - already running, fought, ahead in the fight (top third, above +0.03): -0.6 (n 170 against 227)
  - ran, fell back, behind in the fight (lowest third, -0.01 or less): +1.6 (n 172 against 232)
  - ran, fell back, middle third: -0.2 (n 143 against 379)
  - ran, fell back, ahead in the fight (top third, above +0.03): +0.9 (n 113 against 227)
  - ran, advanced, behind in the fight (lowest third, -0.01 or less): +0.2 (n 93 against 232)
  - ran, advanced, middle third: -0.5 (n 110 against 379)
  - ran, advanced, ahead in the fight (top third, above +0.03): -1.1 (n 99 against 227)
  - already running, held, behind in the fight (lowest third, -0.01 or less): -1.8 (n 79 against 232)
  - already running, held, middle third: +0.0 (n 139 against 379)
  - already running, held, ahead in the fight (top third, above +0.03): -0.8 (n 51 against 227)
  - held, held, behind in the fight (lowest third, -0.01 or less): -1.9 (n 61 against 232)
  - held, held, middle third: +2.8 (n 92 against 379)
  - held, held, ahead in the fight (top third, above +0.03): -1.4 (n 76 against 227)
  - ran, fought, behind in the fight (lowest third, -0.01 or less): +0.4 (n 87 against 232)
  - ran, fought, middle third: -0.3 (n 67 against 379)
  - ran, fought, ahead in the fight (top third, above +0.03): -1.1 (n 69 against 227)
  - ran, held, behind in the fight (lowest third, -0.01 or less): -0.5 (n 55 against 232)
  - ran, held, middle third: +2.3 (n 44 against 379)
  - ran, held, ahead in the fight (top third, above +0.03): -0.7 (n 22 against 227)
  - held, to the spawn, behind in the fight (lowest third, -0.01 or less): too few yet (n 7 against 232; means 7.3 against 0.4)
  - held, to the spawn, middle third: too few yet (n 4 against 379; means 3.3 against -0.2)
  - held, to the spawn, ahead in the fight (top third, above +0.03): too few yet (n 1 against 227; means -3.1 against -0.2)
  - held, behind in the fight (lowest third, -0.01 or less): too few yet (n 5 against 232; means 0.3 against 0.4)
  - held, middle third: too few yet (n 4 against 379; means 0.0 against -0.2)
  - held, ahead in the fight (top third, above +0.03): too few yet (n 1 against 227; means 0.0 against -0.2)
  - ran, to the spawn, behind in the fight (lowest third, -0.01 or less): too few yet (n 4 against 232; means -4.2 against 0.4)
  - ran, to the spawn, middle third: too few yet (n 2 against 379; means 1.9 against -0.2)
  - ran, to the spawn, ahead in the fight (top third, above +0.03): too few yet (n 4 against 227; means 0.0 against -0.2)
  - already running, to the spawn, behind in the fight (lowest third, -0.01 or less): too few yet (n 5 against 232; means 11.2 against 0.4)
  - already running, to the spawn, middle third: too few yet (n 2 against 379; means -1.8 against -0.2)
  - already running, to the spawn, ahead in the fight (top third, above +0.03): too few yet (n 1 against 227; means -0.1 against -0.2)
  By snare matchup (movepower.py: enemy snare power of the live players minus own speed power; decisions split into thirds; raw win-chance change, against the usual choice in the same third):
  - held, fell back, little enemy snare for own speed (lowest third, -34 or less): -2.4 (n 236 against 301)
  - held, fell back, middle third: +1.1 (n 229 against 257)
  - held, fell back, a lot of enemy snare for own speed (top third, above -6): -1.0 (n 230 against 280)
  - held, advanced, little enemy snare for own speed (lowest third, -34 or less): -1.3 (n 250 against 301)
  - held, advanced, middle third: +1.0 (n 228 against 257)
  - held, advanced, a lot of enemy snare for own speed (top third, above -6): -1.4 (n 195 against 280)
  - already running, fell back, little enemy snare for own speed (lowest third, -34 or less): -0.1 (n 214 against 301)
  - already running, fell back, middle third: +1.2 (n 187 against 257)
  - already running, fell back, a lot of enemy snare for own speed (top third, above -6): -0.0 (n 199 against 280)
  - held, fought, little enemy snare for own speed (lowest third, -34 or less): -1.8 (n 181 against 301)
  - held, fought, middle third: +0.1 (n 200 against 257)
  - held, fought, a lot of enemy snare for own speed (top third, above -6): -4.1 (n 170 against 280)
  - already running, fought, little enemy snare for own speed (lowest third, -34 or less): -1.6 (n 130 against 301)
  - already running, fought, middle third: -1.0 (n 186 against 257)
  - already running, fought, a lot of enemy snare for own speed (top third, above -6): -1.0 (n 169 against 280)
  - ran, fell back, little enemy snare for own speed (lowest third, -34 or less): +2.0 (n 138 against 301)
  - ran, fell back, middle third: +1.5 (n 137 against 257)
  - ran, fell back, a lot of enemy snare for own speed (top third, above -6): -0.7 (n 153 against 280)
  - ran, advanced, little enemy snare for own speed (lowest third, -34 or less): +0.9 (n 96 against 301)
  - ran, advanced, middle third: -0.5 (n 101 against 257)
  - ran, advanced, a lot of enemy snare for own speed (top third, above -6): -1.6 (n 105 against 280)
  - already running, held, little enemy snare for own speed (lowest third, -34 or less): -0.4 (n 91 against 301)
  - already running, held, middle third: +1.2 (n 86 against 257)
  - already running, held, a lot of enemy snare for own speed (top third, above -6): -2.6 (n 92 against 280)
  - held, held, little enemy snare for own speed (lowest third, -34 or less): -1.0 (n 67 against 301)
  - held, held, middle third: +2.0 (n 75 against 257)
  - held, held, a lot of enemy snare for own speed (top third, above -6): -0.6 (n 87 against 280)
  - ran, fought, little enemy snare for own speed (lowest third, -34 or less): -1.8 (n 69 against 301)
  - ran, fought, middle third: +2.4 (n 77 against 257)
  - ran, fought, a lot of enemy snare for own speed (top third, above -6): -1.3 (n 77 against 280)
  - ran, held, little enemy snare for own speed (lowest third, -34 or less): +0.5 (n 44 against 301)
  - ran, held, middle third: +0.3 (n 38 against 257)
  - ran, held, a lot of enemy snare for own speed (top third, above -6): +1.0 (n 39 against 280)
  - held, to the spawn, little enemy snare for own speed (lowest third, -34 or less): too few yet (n 4 against 301; means -4.6 against 0.0)
  - held, to the spawn, middle third: too few yet (n 2 against 257; means -3.8 against -0.8)
  - held, to the spawn, a lot of enemy snare for own speed (top third, above -6): too few yet (n 6 against 280; means 14.6 against 0.6)
  - held, a lot of enemy snare for own speed (top third, above -6): -0.4 (n 10 against 280)
  - ran, to the spawn, little enemy snare for own speed (lowest third, -34 or less): too few yet (n 5 against 301; means 0.0 against 0.0)
  - ran, to the spawn, middle third: too few yet (n 4 against 257; means -3.3 against -0.8)
  - ran, to the spawn, a lot of enemy snare for own speed (top third, above -6): too few yet (n 1 against 280; means 0.1 against 0.6)
  - already running, to the spawn, little enemy snare for own speed (lowest third, -34 or less): too few yet (n 1 against 301; means 7.4 against 0.0)
  - already running, to the spawn, middle third: too few yet (n 4 against 257; means 3.8 against -0.8)
  - already running, to the spawn, a lot of enemy snare for own speed (top third, above -6): too few yet (n 3 against 280; means 9.9 against 0.6)
  By map (raw win-chance change against the usual choice on the same map; maps with 10+ cases of both):
  - held, fell back, Corrupted Isle: -1.7 (n 113 against 137)
  - held, fell back, Druid's Isle: -1.8 (n 53 against 52)
  - held, fell back, Imperial Isle: +0.8 (n 27 against 56)
  - held, fell back, Isle of Jade: +6.6 (n 59 against 65)
  - held, fell back, Isle of Meditation: -0.7 (n 116 against 113)
  - held, fell back, Isle of Solitude: -2.8 (n 106 against 111)
  - held, fell back, Isle of Weeping Stone: -3.4 (n 74 against 80)
  - held, fell back, Nomad's Isle: +0.2 (n 14 against 11)
  - held, fell back, Uncharted Isle: -0.2 (n 132 against 211)
  - held, advanced, Corrupted Isle: -1.1 (n 84 against 137)
  - held, advanced, Druid's Isle: +0.0 (n 61 against 52)
  - held, advanced, Imperial Isle: -0.5 (n 24 against 56)
  - held, advanced, Isle of Jade: +5.6 (n 77 against 65)
  - held, advanced, Isle of Meditation: +0.4 (n 114 against 113)
  - held, advanced, Isle of Solitude: -2.3 (n 98 against 111)
  - held, advanced, Isle of Weeping Stone: -4.7 (n 70 against 80)
  - held, advanced, Nomad's Isle: -1.7 (n 14 against 11)
  - held, advanced, Uncharted Isle: -0.8 (n 131 against 211)
  - already running, fell back, Corrupted Isle: +1.0 (n 91 against 137)
  - already running, fell back, Druid's Isle: +1.2 (n 33 against 52)
  - already running, fell back, Imperial Isle: +1.0 (n 24 against 56)
  - already running, fell back, Isle of Jade: +4.9 (n 29 against 65)
  - already running, fell back, Isle of Meditation: +0.5 (n 94 against 113)
  - already running, fell back, Isle of Solitude: -0.5 (n 86 against 111)
  - already running, fell back, Isle of Weeping Stone: +0.2 (n 54 against 80)
  - already running, fell back, Nomad's Isle: -2.3 (n 22 against 11)
  - already running, fell back, Uncharted Isle: -1.2 (n 167 against 211)
  - held, fought, Corrupted Isle: +0.8 (n 45 against 137)
  - held, fought, Druid's Isle: -3.4 (n 107 against 52)
  - held, fought, Imperial Isle: +0.0 (n 23 against 56)
  - held, fought, Isle of Jade: +1.3 (n 52 against 65)
  - held, fought, Isle of Meditation: +0.5 (n 114 against 113)
  - held, fought, Isle of Solitude: -4.7 (n 78 against 111)
  - held, fought, Isle of Weeping Stone: +0.1 (n 36 against 80)
  - held, fought, Nomad's Isle: -4.7 (n 34 against 11)
  - held, fought, Uncharted Isle: -5.0 (n 60 against 211)
  - already running, fought, Corrupted Isle: -2.4 (n 56 against 137)
  - already running, fought, Druid's Isle: -3.9 (n 59 against 52)
  - already running, fought, Imperial Isle: +2.6 (n 34 against 56)
  - already running, fought, Isle of Jade: -0.9 (n 27 against 65)
  - already running, fought, Isle of Meditation: -0.1 (n 72 against 113)
  - already running, fought, Isle of Solitude: -2.2 (n 76 against 111)
  - already running, fought, Isle of Weeping Stone: +0.7 (n 44 against 80)
  - already running, fought, Nomad's Isle: -2.3 (n 32 against 11)
  - already running, fought, Uncharted Isle: -1.8 (n 85 against 211)
  - ran, fell back, Corrupted Isle: +3.6 (n 70 against 137)
  - ran, fell back, Druid's Isle: -2.1 (n 29 against 52)
  - ran, fell back, Imperial Isle: +2.7 (n 21 against 56)
  - ran, fell back, Isle of Jade: +5.4 (n 28 against 65)
  - ran, fell back, Isle of Meditation: +0.4 (n 52 against 113)
  - ran, fell back, Isle of Solitude: -2.6 (n 69 against 111)
  - ran, fell back, Isle of Weeping Stone: +0.4 (n 41 against 80)
  - ran, fell back, Uncharted Isle: +1.3 (n 112 against 211)
  - ran, advanced, Corrupted Isle: -2.6 (n 41 against 137)
  - ran, advanced, Druid's Isle: -3.1 (n 16 against 52)
  - ran, advanced, Imperial Isle: -0.6 (n 26 against 56)
  - ran, advanced, Isle of Jade: +6.3 (n 26 against 65)
  - ran, advanced, Isle of Meditation: +2.9 (n 46 against 113)
  - ran, advanced, Isle of Solitude: -2.4 (n 40 against 111)
  - ran, advanced, Isle of Weeping Stone: +1.0 (n 39 against 80)
  - ran, advanced, Uncharted Isle: -2.8 (n 64 against 211)
  - already running, held, Corrupted Isle: -3.2 (n 16 against 137)
  - already running, held, Druid's Isle: -3.6 (n 29 against 52)
  - already running, held, Imperial Isle: +1.4 (n 18 against 56)
  - already running, held, Isle of Jade: +6.2 (n 41 against 65)
  - already running, held, Isle of Meditation: -2.8 (n 25 against 113)
  - already running, held, Isle of Solitude: -3.1 (n 46 against 111)
  - already running, held, Isle of Weeping Stone: -3.7 (n 25 against 80)
  - already running, held, Nomad's Isle: -0.6 (n 10 against 11)
  - already running, held, Uncharted Isle: +1.1 (n 58 against 211)
  - held, held, Corrupted Isle: -2.2 (n 16 against 137)
  - held, held, Druid's Isle: -0.6 (n 48 against 52)
  - held, held, Isle of Jade: +8.4 (n 52 against 65)
  - held, held, Isle of Meditation: -3.5 (n 28 against 113)
  - held, held, Isle of Solitude: -2.5 (n 25 against 111)
  - held, held, Isle of Weeping Stone: -3.6 (n 23 against 80)
  - held, held, Nomad's Isle: +1.3 (n 15 against 11)
  - held, held, Uncharted Isle: +0.0 (n 17 against 211)
  - ran, fought, Corrupted Isle: +2.9 (n 19 against 137)
  - ran, fought, Druid's Isle: +1.1 (n 36 against 52)
  - ran, fought, Imperial Isle: -0.7 (n 27 against 56)
  - ran, fought, Isle of Jade: +2.3 (n 10 against 65)
  - ran, fought, Isle of Meditation: +2.0 (n 31 against 113)
  - ran, fought, Isle of Solitude: -3.3 (n 33 against 111)
  - ran, fought, Isle of Weeping Stone: -3.2 (n 28 against 80)
  - ran, fought, Nomad's Isle: -3.1 (n 14 against 11)
  - ran, fought, Uncharted Isle: -0.3 (n 25 against 211)
  - ran, held, Corrupted Isle: +1.1 (n 11 against 137)
  - ran, held, Druid's Isle: -2.1 (n 20 against 52)
  - ran, held, Isle of Jade: +6.8 (n 15 against 65)
  - ran, held, Isle of Meditation: +1.2 (n 13 against 113)
  - ran, held, Isle of Solitude: -0.8 (n 19 against 111)
  - ran, held, Isle of Weeping Stone: +1.9 (n 11 against 80)
  - ran, held, Uncharted Isle: +0.6 (n 16 against 211)

**late game** (150 decisions, 75 matches; usual: 0 to 1 at the enemy Lord)
- 2 to 3 at the enemy Lord (n 55): +27.1 [+14.3, +36.6] CLEAR; in the 30 s before: +0.2 [-1.6, +2.4]
- 4+ at the enemy Lord (n 36): +45.1 [+28.9, +59.8] CLEAR; in the 30 s before: -0.3 [-2.9, +2.4]
  By map (raw win-chance change against the usual choice on the same map; maps with 10+ cases of both):
  - 2 to 3 at the enemy Lord, Isle of Solitude: +10.4 (n 12 against 11)
  - 2 to 3 at the enemy Lord, Uncharted Isle: +17.8 (n 14 against 11)

**npcs or dp** (327 decisions, 244 matches; usual: NPCs)
- DP (n 74): -1.1 [-4.8, +2.2]; in the 30 s before: +0.4 [-2.3, +2.4]
- both (n 71): +0.5 [-1.4, +2.5]; in the 30 s before: -1.2 [-3.8, +0.9]
  By map (raw win-chance change against the usual choice on the same map; maps with 10+ cases of both):
  - DP, Corrupted Isle: +1.1 (n 10 against 25)
  - DP, Druid's Isle: -0.6 (n 13 against 27)
  - DP, Isle of Jade: +1.6 (n 13 against 28)
  - DP, Isle of Meditation: +0.2 (n 21 against 30)
  - both, Druid's Isle: +4.3 (n 16 against 27)
  - both, Isle of Meditation: +2.6 (n 10 against 30)
  - both, Isle of Solitude: -0.4 (n 11 against 20)
  - both, Uncharted Isle: +1.6 (n 11 against 28)

**offence or defence** (1152 decisions, 377 matches; usual: defensive)
- offensive (n 407): +1.9 [+0.7, +3.3] CLEAR; in the 30 s before: +0.5 [-0.2, +1.2]
- mixed (n 262): +0.5 [-0.9, +2.1]; in the 30 s before: +0.1 [-0.7, +0.7]
  By map (raw win-chance change against the usual choice on the same map; maps with 10+ cases of both):
  - offensive, Corrupted Isle: +5.4 (n 56 against 54)
  - offensive, Druid's Isle: +0.9 (n 50 against 74)
  - offensive, Imperial Isle: +2.4 (n 21 against 18)
  - offensive, Isle of Jade: +0.7 (n 45 against 86)
  - offensive, Isle of Meditation: +2.6 (n 82 against 82)
  - offensive, Isle of Solitude: +5.7 (n 49 against 56)
  - offensive, Isle of Weeping Stone: +2.5 (n 22 against 18)
  - offensive, Nomad's Isle: -0.6 (n 16 against 13)
  - offensive, Uncharted Isle: +2.5 (n 63 against 73)
  - mixed, Corrupted Isle: +4.8 (n 46 against 54)
  - mixed, Druid's Isle: -3.2 (n 32 against 74)
  - mixed, Isle of Jade: +1.0 (n 35 against 86)
  - mixed, Isle of Meditation: -2.5 (n 43 against 82)
  - mixed, Isle of Solitude: +4.6 (n 37 against 56)
  - mixed, Isle of Weeping Stone: +0.8 (n 19 against 18)
  - mixed, Uncharted Isle: +1.9 (n 32 against 73)

**play for 28 or lord** (1865 decisions, 187 matches; usual: play for 28)
- push for the kill (n 747): +1.6 [+0.5, +2.8] CLEAR; in the 30 s before: +0.1 [-0.5, +0.6]
  By map (raw win-chance change against the usual choice on the same map; maps with 10+ cases of both):
  - push for the kill, Corrupted Isle: +2.5 (n 116 against 179)
  - push for the kill, Druid's Isle: +2.9 (n 51 against 49)
  - push for the kill, Imperial Isle: +2.3 (n 19 against 57)
  - push for the kill, Isle of Jade: +1.8 (n 48 against 70)
  - push for the kill, Isle of Meditation: +3.0 (n 114 against 207)
  - push for the kill, Isle of Solitude: -1.0 (n 158 against 230)
  - push for the kill, Isle of Weeping Stone: +2.2 (n 76 against 122)
  - push for the kill, Uncharted Isle: +0.8 (n 162 against 177)

**power play** (3887 decisions, 437 matches; usual: pushed, advanced)
- pushed, fought (n 850): +0.1 [-0.6, +0.7]; in the 30 s before: -0.2 [-0.7, +0.3]
- held, fought (n 492): -1.7 [-2.6, -0.9] CLEAR; in the 30 s before: -0.6 [-1.2, -0.1] ALREADY DIFFERENT BEFORE: partly who chooses it
- held, fell back (n 410): -1.9 [-3.0, -1.1] CLEAR; in the 30 s before: -0.7 [-1.4, -0.1] ALREADY DIFFERENT BEFORE: partly who chooses it
- pushed, fell back (n 409): -0.6 [-1.6, +0.3]; in the 30 s before: -0.6 [-1.2, +0.0]
- held, advanced (n 297): -1.5 [-2.4, -0.6] CLEAR; in the 30 s before: -0.5 [-1.2, +0.2]
- held, held (n 151): -2.2 [-3.1, -1.2] CLEAR; in the 30 s before: -0.8 [-1.6, +0.0]
- pushed, held (n 139): -1.1 [-2.3, +0.1]; in the 30 s before: -0.3 [-1.3, +0.8]
  By fight state (fightstate.py: enemy minus own expected deaths in the next 10 s; decisions split into thirds; raw win-chance change, against the usual choice in the same third):
  - pushed, fought, behind in the fight (lowest third, +0.00 or less): +1.7 (n 228 against 337)
  - pushed, fought, middle third: -0.3 (n 253 against 385)
  - pushed, fought, ahead in the fight (top third, above +0.09): -0.6 (n 369 against 417)
  - held, fought, behind in the fight (lowest third, +0.00 or less): -1.8 (n 150 against 337)
  - held, fought, middle third: -1.4 (n 152 against 385)
  - held, fought, ahead in the fight (top third, above +0.09): -2.1 (n 190 against 417)
  - held, fell back, behind in the fight (lowest third, +0.00 or less): -2.2 (n 186 against 337)
  - held, fell back, middle third: -2.3 (n 154 against 385)
  - held, fell back, ahead in the fight (top third, above +0.09): -0.4 (n 70 against 417)
  - pushed, fell back, behind in the fight (lowest third, +0.00 or less): +0.6 (n 167 against 337)
  - pushed, fell back, middle third: -1.2 (n 128 against 385)
  - pushed, fell back, ahead in the fight (top third, above +0.09): -2.5 (n 114 against 417)
  - held, advanced, behind in the fight (lowest third, +0.00 or less): -0.9 (n 114 against 337)
  - held, advanced, middle third: -2.6 (n 93 against 385)
  - held, advanced, ahead in the fight (top third, above +0.09): -1.0 (n 90 against 417)
  - held, held, behind in the fight (lowest third, +0.00 or less): -1.5 (n 73 against 337)
  - held, held, middle third: -2.5 (n 61 against 385)
  - held, held, ahead in the fight (top third, above +0.09): -1.9 (n 17 against 417)
  - pushed, held, behind in the fight (lowest third, +0.00 or less): -1.0 (n 59 against 337)
  - pushed, held, middle third: -0.6 (n 53 against 385)
  - pushed, held, ahead in the fight (top third, above +0.09): -1.5 (n 27 against 417)
  By map (raw win-chance change against the usual choice on the same map; maps with 10+ cases of both):
  - pushed, fought, Corrupted Isle: +0.8 (n 101 against 177)
  - pushed, fought, Druid's Isle: -0.0 (n 151 against 117)
  - pushed, fought, Imperial Isle: +2.1 (n 28 against 50)
  - pushed, fought, Isle of Jade: +1.1 (n 88 against 95)
  - pushed, fought, Isle of Meditation: -0.8 (n 136 against 242)
  - pushed, fought, Isle of Solitude: -0.9 (n 134 against 161)
  - pushed, fought, Isle of Weeping Stone: -0.0 (n 58 against 108)
  - pushed, fought, Nomad's Isle: +0.2 (n 46 against 17)
  - pushed, fought, Uncharted Isle: +0.9 (n 104 against 169)
  - held, fought, Corrupted Isle: +0.2 (n 50 against 177)
  - held, fought, Druid's Isle: -2.8 (n 88 against 117)
  - held, fought, Imperial Isle: -0.6 (n 23 against 50)
  - held, fought, Isle of Jade: -3.8 (n 48 against 95)
  - held, fought, Isle of Meditation: -2.6 (n 90 against 242)
  - held, fought, Isle of Solitude: -2.0 (n 85 against 161)
  - held, fought, Isle of Weeping Stone: -3.8 (n 27 against 108)
  - held, fought, Nomad's Isle: +2.1 (n 34 against 17)
  - held, fought, Uncharted Isle: -0.5 (n 47 against 169)
  - held, fell back, Corrupted Isle: -0.6 (n 42 against 177)
  - held, fell back, Druid's Isle: -2.0 (n 41 against 117)
  - held, fell back, Imperial Isle: -2.2 (n 24 against 50)
  - held, fell back, Isle of Jade: -3.3 (n 22 against 95)
  - held, fell back, Isle of Meditation: -2.0 (n 69 against 242)
  - held, fell back, Isle of Solitude: -1.5 (n 84 against 161)
  - held, fell back, Isle of Weeping Stone: -4.2 (n 34 against 108)
  - held, fell back, Nomad's Isle: -0.9 (n 19 against 17)
  - held, fell back, Uncharted Isle: -1.4 (n 75 against 169)
  - pushed, fell back, Corrupted Isle: -0.2 (n 63 against 177)
  - pushed, fell back, Druid's Isle: -2.3 (n 32 against 117)
  - pushed, fell back, Imperial Isle: -1.8 (n 14 against 50)
  - pushed, fell back, Isle of Jade: -3.6 (n 29 against 95)
  - pushed, fell back, Isle of Meditation: -0.7 (n 62 against 242)
  - pushed, fell back, Isle of Solitude: +1.1 (n 87 against 161)
  - pushed, fell back, Isle of Weeping Stone: -3.8 (n 30 against 108)
  - pushed, fell back, Nomad's Isle: -0.6 (n 16 against 17)
  - pushed, fell back, Uncharted Isle: +0.6 (n 72 against 169)
  - held, advanced, Corrupted Isle: +0.2 (n 41 against 177)
  - held, advanced, Druid's Isle: -2.8 (n 28 against 117)
  - held, advanced, Imperial Isle: -1.0 (n 19 against 50)
  - held, advanced, Isle of Jade: -0.6 (n 27 against 95)
  - held, advanced, Isle of Meditation: -2.0 (n 62 against 242)
  - held, advanced, Isle of Solitude: -1.1 (n 48 against 161)
  - held, advanced, Isle of Weeping Stone: -3.4 (n 23 against 108)
  - held, advanced, Uncharted Isle: -2.8 (n 43 against 169)
  - held, held, Druid's Isle: -3.0 (n 45 against 117)
  - held, held, Isle of Jade: -8.3 (n 10 against 95)
  - held, held, Isle of Meditation: -2.7 (n 15 against 242)
  - held, held, Isle of Solitude: -0.8 (n 22 against 161)
  - held, held, Isle of Weeping Stone: -2.9 (n 14 against 108)
  - held, held, Nomad's Isle: +0.3 (n 10 against 17)
  - held, held, Uncharted Isle: -0.4 (n 22 against 169)
  - pushed, held, Druid's Isle: -2.3 (n 23 against 117)
  - pushed, held, Isle of Jade: -1.3 (n 14 against 95)
  - pushed, held, Isle of Meditation: -1.5 (n 20 against 242)
  - pushed, held, Isle of Solitude: -1.3 (n 26 against 161)
  - pushed, held, Isle of Weeping Stone: -4.3 (n 19 against 108)
  - pushed, held, Uncharted Isle: +1.2 (n 22 against 169)

**runner choice** (3886 decisions, 395 matches; usual: monk)
- dervish (n 737): +0.2 [-0.8, +1.3]; in the 30 s before: -0.0 [-0.8, +0.7]
- mesmer (n 699): +0.9 [-0.1, +1.9]; in the 30 s before: +0.5 [-0.1, +1.1]
- warrior (n 512): -1.0 [-1.9, -0.0] CLEAR; in the 30 s before: +0.6 [-0.2, +1.3]
- ritualist (n 489): +0.6 [-0.4, +1.8]; in the 30 s before: -0.1 [-0.7, +0.5]
- elementalist (n 238): +0.6 [-0.9, +1.9]; in the 30 s before: +0.5 [-0.6, +1.7]
- necromancer (n 163): +0.3 [-1.5, +2.2]; in the 30 s before: -1.0 [-2.2, +0.1]
- ranger (n 78): +1.5 [-0.9, +4.0]; in the 30 s before: +0.8 [-0.5, +2.3]
- assassin (n 27): -1.6 [-5.4, +2.0]; in the 30 s before: +4.1 [+1.7, +6.4] ALREADY DIFFERENT BEFORE: partly who chooses it
- paragon (n 23): +1.3 [-2.1, +4.6]; in the 30 s before: +1.1 [-0.8, +3.1]
  By snare matchup (movepower.py: enemy snare power of the live players minus own speed power; decisions split into thirds; raw win-chance change, against the usual choice in the same third):
  - dervish, little enemy snare for own speed (lowest third, -36 or less): +0.2 (n 219 against 298)
  - dervish, middle third: +0.8 (n 257 against 367)
  - dervish, a lot of enemy snare for own speed (top third, above -6): +0.1 (n 261 against 255)
  - mesmer, little enemy snare for own speed (lowest third, -36 or less): -0.4 (n 251 against 298)
  - mesmer, middle third: -0.1 (n 161 against 367)
  - mesmer, a lot of enemy snare for own speed (top third, above -6): +1.8 (n 287 against 255)
  - warrior, little enemy snare for own speed (lowest third, -36 or less): -1.4 (n 167 against 298)
  - warrior, middle third: -0.4 (n 174 against 367)
  - warrior, a lot of enemy snare for own speed (top third, above -6): +0.2 (n 171 against 255)
  - ritualist, little enemy snare for own speed (lowest third, -36 or less): -0.5 (n 194 against 298)
  - ritualist, middle third: +0.8 (n 174 against 367)
  - ritualist, a lot of enemy snare for own speed (top third, above -6): +1.9 (n 121 against 255)
  - elementalist, little enemy snare for own speed (lowest third, -36 or less): -2.6 (n 55 against 298)
  - elementalist, middle third: +1.7 (n 91 against 367)
  - elementalist, a lot of enemy snare for own speed (top third, above -6): +1.7 (n 92 against 255)
  - necromancer, little enemy snare for own speed (lowest third, -36 or less): -1.3 (n 68 against 298)
  - necromancer, middle third: +2.5 (n 39 against 367)
  - necromancer, a lot of enemy snare for own speed (top third, above -6): +0.7 (n 56 against 255)
  - ranger, little enemy snare for own speed (lowest third, -36 or less): -0.7 (n 31 against 298)
  - ranger, middle third: -1.3 (n 20 against 367)
  - ranger, a lot of enemy snare for own speed (top third, above -6): +5.8 (n 27 against 255)
  - assassin, little enemy snare for own speed (lowest third, -36 or less): too few yet (n 9 against 298; means -1.5 against 0.8)
  - assassin, middle third: -3.0 (n 10 against 367)
  - assassin, a lot of enemy snare for own speed (top third, above -6): too few yet (n 8 against 255; means 4.0 against -0.3)
  - paragon, little enemy snare for own speed (lowest third, -36 or less): too few yet (n 9 against 298; means 2.9 against 0.8)
  - paragon, middle third: too few yet (n 8 against 367; means 4.5 against -0.2)
  - paragon, a lot of enemy snare for own speed (top third, above -6): too few yet (n 6 against 255; means -2.9 against -0.3)
  By map (raw win-chance change against the usual choice on the same map; maps with 10+ cases of both):
  - dervish, Corrupted Isle: -0.2 (n 77 against 203)
  - dervish, Druid's Isle: -0.8 (n 43 against 182)
  - dervish, Imperial Isle: +1.0 (n 41 against 15)
  - dervish, Isle of Jade: -1.4 (n 15 against 86)
  - dervish, Isle of Meditation: -0.3 (n 137 against 108)
  - dervish, Isle of Solitude: +1.1 (n 163 against 112)
  - dervish, Isle of Weeping Stone: +0.2 (n 80 against 111)
  - dervish, Uncharted Isle: +2.2 (n 174 against 86)
  - mesmer, Corrupted Isle: +1.1 (n 92 against 203)
  - mesmer, Druid's Isle: -2.6 (n 30 against 182)
  - mesmer, Imperial Isle: +0.7 (n 70 against 15)
  - mesmer, Isle of Jade: +1.1 (n 33 against 86)
  - mesmer, Isle of Meditation: +2.2 (n 100 against 108)
  - mesmer, Isle of Solitude: +0.4 (n 106 against 112)
  - mesmer, Isle of Weeping Stone: -1.1 (n 88 against 111)
  - mesmer, Nomad's Isle: -0.2 (n 21 against 17)
  - mesmer, Uncharted Isle: +2.6 (n 159 against 86)
  - warrior, Corrupted Isle: -2.9 (n 72 against 203)
  - warrior, Druid's Isle: -2.9 (n 38 against 182)
  - warrior, Imperial Isle: -0.4 (n 40 against 15)
  - warrior, Isle of Jade: +0.7 (n 28 against 86)
  - warrior, Isle of Meditation: +0.1 (n 70 against 108)
  - warrior, Isle of Solitude: +1.2 (n 76 against 112)
  - warrior, Isle of Weeping Stone: -0.1 (n 60 against 111)
  - warrior, Uncharted Isle: +0.9 (n 123 against 86)
  - ritualist, Corrupted Isle: -2.1 (n 46 against 203)
  - ritualist, Druid's Isle: +1.9 (n 23 against 182)
  - ritualist, Imperial Isle: -0.6 (n 10 against 15)
  - ritualist, Isle of Jade: +0.6 (n 33 against 86)
  - ritualist, Isle of Meditation: +1.5 (n 128 against 108)
  - ritualist, Isle of Solitude: +2.2 (n 88 against 112)
  - ritualist, Isle of Weeping Stone: -1.9 (n 55 against 111)
  - ritualist, Uncharted Isle: +3.1 (n 104 against 86)
  - elementalist, Corrupted Isle: +0.2 (n 48 against 203)
  - elementalist, Druid's Isle: +0.3 (n 27 against 182)
  - elementalist, Imperial Isle: +2.0 (n 29 against 15)
  - elementalist, Isle of Jade: +3.3 (n 32 against 86)
  - elementalist, Isle of Meditation: +2.6 (n 28 against 108)
  - elementalist, Isle of Solitude: -2.0 (n 18 against 112)
  - elementalist, Isle of Weeping Stone: -0.6 (n 27 against 111)
  - elementalist, Uncharted Isle: -0.8 (n 20 against 86)
  - necromancer, Druid's Isle: +1.9 (n 21 against 182)
  - necromancer, Isle of Jade: -1.4 (n 15 against 86)
  - necromancer, Isle of Meditation: +2.0 (n 32 against 108)
  - necromancer, Isle of Solitude: +2.9 (n 26 against 112)
  - necromancer, Isle of Weeping Stone: +2.1 (n 10 against 111)
  - necromancer, Uncharted Isle: -0.7 (n 43 against 86)
  - ranger, Corrupted Isle: +4.6 (n 12 against 203)
  - ranger, Isle of Meditation: -1.2 (n 19 against 108)
  - ranger, Uncharted Isle: +2.6 (n 17 against 86)

**split in base** (925 decisions, 285 matches; usual: defended without a collapse)
- collapsed (n 328): -0.2 [-1.4, +1.0]; in the 30 s before: +1.1 [+0.3, +1.9] ALREADY DIFFERENT BEFORE: partly who chooses it
- missed (n 97): -2.6 [-5.6, -0.6] CLEAR; in the 30 s before: +2.0 [+0.2, +3.3] ALREADY DIFFERENT BEFORE: partly who chooses it
  By map (raw win-chance change against the usual choice on the same map; maps with 10+ cases of both):
  - collapsed, Corrupted Isle: +2.2 (n 44 against 80)
  - collapsed, Druid's Isle: -1.7 (n 29 against 17)
  - collapsed, Imperial Isle: -0.1 (n 13 against 13)
  - collapsed, Isle of Meditation: +0.0 (n 68 against 71)
  - collapsed, Isle of Solitude: +1.9 (n 75 against 120)
  - collapsed, Isle of Weeping Stone: -2.8 (n 17 against 45)
  - collapsed, Nomad's Isle: -7.9 (n 19 against 12)
  - collapsed, Uncharted Isle: +0.1 (n 44 against 137)
  - missed, Corrupted Isle: +0.3 (n 13 against 80)
  - missed, Isle of Solitude: -1.6 (n 30 against 120)
  - missed, Uncharted Isle: -3.0 (n 26 against 137)

**split or stay** (15843 decisions, 440 matches; usual: stayed)
- split (n 1633): -0.4 [-0.8, -0.0] CLEAR; in the 30 s before: +0.2 [-0.1, +0.5]
  By snare matchup (movepower.py: enemy snare power of the live players minus own speed power; decisions split into thirds; raw win-chance change, against the usual choice in the same third):
  - split, little enemy snare for own speed (lowest third, -34 or less): -0.4 (n 588 against 4773)
  - split, middle third: +0.1 (n 499 against 4703)
  - split, a lot of enemy snare for own speed (top third, above -7): -1.4 (n 546 against 4734)
  By map (raw win-chance change against the usual choice on the same map; maps with 10+ cases of both):
  - split, Corrupted Isle: -1.7 (n 229 against 1789)
  - split, Druid's Isle: +0.7 (n 130 against 2091)
  - split, Imperial Isle: -0.9 (n 61 against 519)
  - split, Isle of Jade: +1.6 (n 84 against 1903)
  - split, Isle of Meditation: +0.1 (n 287 against 2299)
  - split, Isle of Solitude: -0.9 (n 282 against 2068)
  - split, Isle of Weeping Stone: -1.8 (n 132 against 1182)
  - split, Nomad's Isle: -0.3 (n 58 against 449)
  - split, Uncharted Isle: -0.8 (n 368 against 1842)

**who defends** (840 decisions, 272 matches; usual: midline alone)
- frontline alone (n 143): -1.3 [-3.3, +0.9]; in the 30 s before: +0.6 [-0.7, +1.9]
- midline with a collapse (n 106): +0.9 [-1.3, +2.9]; in the 30 s before: -0.1 [-1.1, +1.1]
- frontline with a collapse (n 106): -0.1 [-2.4, +2.4]; in the 30 s before: +1.1 [-0.5, +2.7]
- 8 Monk alone (n 78): +3.5 [-0.1, +7.1]; in the 30 s before: +0.2 [-1.5, +2.0]
- 8 Monk with a collapse (n 61): +0.0 [-2.9, +2.6]; in the 30 s before: +1.3 [+0.0, +2.9] ALREADY DIFFERENT BEFORE: partly who chooses it
- Mes/A alone (n 50): +0.3 [-2.8, +4.0]; in the 30 s before: -0.1 [-2.0, +1.9]
- healer alone (n 50): -1.5 [-4.8, +1.9]; in the 30 s before: +0.5 [-0.8, +1.9]
- Mes/A with a collapse (n 29): +1.0 [-3.4, +4.9]; in the 30 s before: +2.0 [-0.2, +4.4]
- healer with a collapse (n 26): -1.7 [-5.3, +2.3]; in the 30 s before: +5.0 [+2.8, +7.7] ALREADY DIFFERENT BEFORE: partly who chooses it
  By map (raw win-chance change against the usual choice on the same map; maps with 10+ cases of both):
  - frontline alone, Corrupted Isle: -2.3 (n 15 against 37)
  - frontline alone, Isle of Meditation: -1.3 (n 26 against 25)
  - frontline alone, Isle of Solitude: +2.7 (n 30 against 42)
  - frontline alone, Uncharted Isle: -3.2 (n 59 against 44)
  - midline with a collapse, Corrupted Isle: +3.9 (n 15 against 37)
  - midline with a collapse, Isle of Meditation: -1.0 (n 27 against 25)
  - midline with a collapse, Isle of Solitude: +3.7 (n 26 against 42)
  - frontline with a collapse, Corrupted Isle: +2.6 (n 11 against 37)
  - frontline with a collapse, Isle of Meditation: +0.1 (n 19 against 25)
  - frontline with a collapse, Isle of Solitude: +2.4 (n 31 against 42)
  - frontline with a collapse, Uncharted Isle: -0.9 (n 22 against 44)
  - 8 Monk alone, Corrupted Isle: -0.1 (n 13 against 37)
  - 8 Monk alone, Isle of Solitude: +3.1 (n 30 against 42)
  - 8 Monk alone, Uncharted Isle: +11.1 (n 11 against 44)
  - 8 Monk with a collapse, Isle of Meditation: -0.1 (n 11 against 25)
  - 8 Monk with a collapse, Isle of Solitude: +4.4 (n 12 against 42)
  - Mes/A alone, Uncharted Isle: -5.4 (n 16 against 44)
  - healer alone, Isle of Solitude: -0.7 (n 11 against 42)

**Collapses on a split: time away and its cost** (`S32`; per collapse, averages; main = what the main fight lost while the collapsers were away)

| Group | Cases | Away (median s) | Split killed | Collapser died | Own deaths at main | Enemy deaths at main | Flag lead change | DP change | Win change |
|---|---|---|---|---|---|---|---|---|---|
| all | 358 | 25 | 93 | 28 | 0.59 | 0.61 | +1.0 | -3.1 | -1.3 |
| away under 30 s | 192 | 6 | 48 | 2 | 0.09 | 0.17 | +0.2 | -0.9 | -2.0 |
| away 30 to 60 s | 57 | 43 | 11 | 7 | 0.79 | 0.3 | -11 | -10.0 | +0.3 |
| away 60 s or more | 109 | 99 | 34 | 19 | 1.38 | 1.56 | +8.8 | -3.1 | -0.7 |
| before 20:00 | 299 | 26 | 75 | 20 | 0.5 | 0.59 | +1.0 | -3.7 | -1.3 |
| from 20:00 | 59 | 18 | 18 | 8 | 1.07 | 0.76 | +1.4 | -0.1 | -1.0 |
| split member killed | 93 | 27 | 93 | 3 | 0.32 | 1.38 | +1.6 | +1.0 | +2.7 |
| no kill | 265 | 25 | 0 | 25 | 0.69 | 0.35 | +0.8 | -4.5 | -2.7 |

**Leverage: where the choice matters most** (share of the spread in win-chance change explained by the choice beyond the situation; range = best minus worst choice, in points)

- late game (150): choice explains 16.1% (situation 10.1%); range 39.9 points, best 4+ at the enemy Lord, worst 0 to 1 at the enemy Lord
- boost clock (1629): choice explains 1.7% (situation 1.7%); range 3.5 points, best running, fought, worst not running, fell back
- who defends (840): choice explains 1.3% (situation 2.6%); range 5.3 points, best 8 Monk alone, worst frontline alone
- power play (3887): choice explains 0.9% (situation 2.4%); range 2.2 points, best pushed, fought, worst held, held
- after wipe (1028): choice explains 0.8% (situation 4.1%); range 2.6 points, best pushed the pit, worst reset
- enemy pickup (5454): choice explains 0.7% (situation 3.4%); range 16.8 points, best already running, to the spawn, worst held
- offence or defence (1152): choice explains 0.7% (situation 1.4%); range 2.2 points, best offensive, worst defensive
- split in base (925): choice explains 0.4% (situation 2.0%); range 2.6 points, best defended without a collapse, worst missed
- play for 28 or lord (1865): choice explains 0.3% (situation 3.3%); range 1.5 points, best push for the kill, worst play for 28
- runner choice (3886): choice explains 0.3% (situation 4.3%); range 2.5 points, best ranger, worst assassin
- npcs or dp (327): choice explains 0.2% (situation 4.7%); range 1.4 points, best both, worst DP
- eight v eight or flag (4046): choice explains 0.0% (situation 3.9%); range 0.2 points, best commit all 8, worst flag game
- split or stay (15843): choice explains 0.0% (situation 2.7%); range 0.4 points, best stayed, worst split

**Behaviour clusters: what teams actually did** (28 UNNAMED responses for Denning to name or reject; the full list with example moments is on the page "What teams actually do", knowledge/behaviour.md)

## Does the advice work? (the goal test)

For each decision kind, the advice is built from five groups of matches and read on the sixth (unseen): teams whose choice matched the advice against teams whose didn't, win-chance change over the decision's window adjusted for the situation, 90% range from resampling whole matches. The advice = the best choice among the 15 most similar decisions (at least 5 cases, 2+ points better than the usual play), else the usual play. "Specific" = the advice differed from the usual play.

**3 of 13 kinds pass** (effect positive, range excludes 0): after_wipe, power_play, split_or_stay.

- after_wipe (1028 decisions, 417 matches): matched the advice 75% of the time; effect of matching +1.9 points (90% +0.7 to +3.6; clear); raw -0.1 matched against -3.0 not; specific advice in 5% of cases, raw effect there +2.5. Most recommended: pushed the pit (957), took the flag (45), reset (26).
- boost_clock (1629 decisions, 410 matches): matched the advice 24% of the time; effect of matching +0.5 points (90% -0.3 to +1.3; not clear); raw 0.4 matched against -0.2 not; specific advice in 1% of cases. Most recommended: not running, fought (561), running, advanced (278), running, fought (241), not running, fell back (240), not running, advanced (132), running, fell back (91).
- eight_v_eight_or_flag (4046 decisions, 411 matches): matched the advice 74% of the time; effect of matching +0.4 points (90% -0.3 to +1.1; not clear); raw -0.3 matched against -1.2 not; specific advice in 12% of cases, raw effect there -0.0. Most recommended: flag game (3391), commit all 8 (655).
- enemy_pickup (5454 decisions, 423 matches): matched the advice 20% of the time; effect of matching -0.1 points (90% -0.7 to +0.5; not clear); raw -0.3 matched against -0.5 not; specific advice in 2% of cases, raw effect there +2.7. Most recommended: already running, advanced (1144), held, fell back (777), held, advanced (718), held, fought (707), already running, fell back (662), already running, fought (648).
- late_game (150 decisions, 75 matches): matched the advice 51% of the time; effect of matching +3.2 points (90% -3.9 to +11.2; not clear); raw 2.4 matched against -1.5 not; specific advice in 36% of cases, raw effect there +6.6. Most recommended: 2 to 3 at the enemy Lord (74), 0 to 1 at the enemy Lord (42), 4+ at the enemy Lord (34).
- npcs_or_dp (327 decisions, 244 matches): matched the advice 63% of the time; effect of matching +1.2 points (90% -1.1 to +3.3; not clear); raw 0.3 matched against -0.0 not; specific advice in 11% of cases, raw effect there +1.9. Most recommended: NPCs (218), DP (64), both (45).
- offence_or_defence (1152 decisions, 377 matches): matched the advice 49% of the time; effect of matching -0.1 points (90% -1.1 to +1.0; not clear); raw 0.8 matched against 1.0 not; specific advice in 20% of cases, raw effect there -0.2. Most recommended: offensive (593), defensive (453), mixed (106).
- play_for_28_or_lord (1865 decisions, 187 matches): matched the advice 65% of the time; effect of matching +0.2 points (90% -1.2 to +1.6; not clear); raw 0.3 matched against 0.1 not; specific advice in 20% of cases, raw effect there +0.4. Most recommended: play for 28 (1241), push for the kill (624).
- power_play (3887 decisions, 437 matches): matched the advice 27% of the time; effect of matching +0.7 points (90% +0.1 to +1.2; clear); raw 1.2 matched against 0.5 not; specific advice in 3% of cases, raw effect there -2.4. Most recommended: pushed, advanced (1796), pushed, fought (1159), held, fought (342), held, fell back (241), pushed, fell back (228), held, advanced (84).
- runner_choice (3886 decisions, 395 matches): matched the advice 37% of the time; effect of matching +0.6 points (90% -0.0 to +1.2; not clear); raw 0.6 matched against 0.2 not; specific advice in 6% of cases, raw effect there +3.2. Most recommended: dervish (1175), monk (900), ritualist (698), mesmer (668), warrior (302), elementalist (101).
- split_in_base (925 decisions, 285 matches): matched the advice 49% of the time; effect of matching +0.4 points (90% -0.9 to +1.8; not clear); raw -0.9 matched against -1.2 not; specific advice in 22% of cases, raw effect there -0.8. Most recommended: defended without a collapse (567), collapsed (338), missed (20).
- split_or_stay (15843 decisions, 440 matches): matched the advice 89% of the time; effect of matching +0.6 points (90% +0.2 to +1.0; clear); raw -0.1 matched against -0.8 not; specific advice in 1% of cases, raw effect there +3.7. Most recommended: stayed (15625), split (218).
- who_defends (840 decisions, 272 matches): matched the advice 23% of the time; effect of matching -0.1 points (90% -1.7 to +1.6; not clear); raw -0.8 matched against -0.9 not; specific advice in 2% of cases. Most recommended: midline alone (319), frontline alone (198), frontline with a collapse (125), midline with a collapse (112), 8 Monk alone (43), 8 Monk with a collapse (20).

## The new families beside the old kinds

The decision tier is being replaced: the old kinds (the usual play and its goal test, above) by the new families, which read a decision from the plays of every counted match and judge a call by the nearest cases of other matches. For this rebuild both are run on the same matches and set side by side. A family's test is the same question the goal test asks: where the advice is clear, did the teams whose call matched it do better than those whose call did not, on matches the advice never saw, in win points over the window, set against the same position, with a 90% range from drawing whole matches again. "better" = the range lies wholly above 0; "worse" = wholly below; "too few to call" = fewer than 30 cases on either side (the call matched the advice, or did not). A reading is a reading, not advice, until its own scenario's test shows a gain. Each line names the situation and the seconds after the decision at which the result is read, says in how many cases the nearest cases favoured one call clearly and which calls those were, and then how the teams that made that call fared against those that made another. The count beside a family's name is every case it read; each test holds the cases of its own scenario at its own second, so the tests' counts are not parts of that count and do not add up to it.

**The new engine's run** (commit e9f875c-dirty): 521 counted matches read and 3 games kept as tests only (read against Denning's marks, in no case and no figure below), 30,997 plays, 0 stopped with an error. The situations Denning graded Classic, which the engine must read as he did (the review key): 323 pass, 0 fail. The known truths (statements about the game Denning approved, which the plays must bear out): 15 hold, 0 fail, 0 not clear, 0 too few to call. The plays against those of the last full run, match by match (its digest): the same.

### Each family's held-out test

Priced both ways: by the stand-in (a small model of the position from seven quantities) and by the win model (its held-out chance of winning every 5 s; a match counted and not trained keeps the stand-in). The win model's prices take the stand-in's place if the families' tests are no worse on them.

**The flag family (their boost, a flag in hand, their run and our answer, running again)** (5216 cases read in all; 16 tests). A flag in hand is among the cases and has no test: its card is held until more matches are trained

- their boost 30 s away, every case, 90 s on: the advice was clear in 839 of 1,249 cases (the advice: run a flag 764; send no flag 75); the team's own call matched it in 578. Where it matched, against where it did not: +5.7 points (90% range +4.2 to +7.3): better. On the win model's prices: +2.7 points (90% range +1.0 to +4.6): better.
- their boost 30 s away, without the flag only held at home, 90 s on: the advice was clear in 718 of 1,074 cases (the advice: run a flag 654; send no flag 64); the team's own call matched it in 468. Where it matched, against where it did not: +7.0 points (90% range +5.4 to +8.8): better. On the win model's prices: +3.6 points (90% range +1.5 to +5.6): better.
- their boost 30 s away, every case, 180 s on: the advice was clear in 619 of 1,249 cases (the advice: run a flag 515; send no flag 104); the team's own call matched it in 455. Where it matched, against where it did not: +6.6 points (90% range +3.2 to +10.6): better. On the win model's prices: +4.7 points (90% range +0.7 to +7.7): better.
- their boost 30 s away, without the flag only held at home, 180 s on: the advice was clear in 546 of 1,074 cases (the advice: run a flag 449; send no flag 97); the team's own call matched it in 389. Where it matched, against where it did not: +8.4 points (90% range +5.1 to +12.0): better. On the win model's prices: +6.2 points (90% range +2.1 to +9.9): better.
- their run, our answer read at 15 s, 60 s on: the advice was clear in 978 of 1,755 cases (the advice: a runner sent by now 800; no runner yet 178); the team's own call matched it in 307. Where it matched, against where it did not: +1.3 points (90% range +0.5 to +2.2): better. On the win model's prices: +0.5 points (90% range -0.5 to +1.7): no clear difference.
- their run, our answer read at 15 s, 90 s on: the advice was clear in 919 of 1,755 cases (the advice: a runner sent by now 691; no runner yet 228); the team's own call matched it in 326. Where it matched, against where it did not: +1.1 points (90% range -0.1 to +2.2): no clear difference. On the win model's prices: -1.3 points (90% range -2.7 to +0.1): no clear difference.
- their run, our answer read at 15 s, 180 s on: the advice was clear in 833 of 1,755 cases (the advice: a runner sent by now 488; no runner yet 345); the team's own call matched it in 375. Where it matched, against where it did not: +0.5 points (90% range -1.5 to +2.3): no clear difference. On the win model's prices: -1.4 points (90% range -3.5 to +0.8): no clear difference.
- their run, our answer read at 30 s, 60 s on: the advice was clear in 554 of 1,165 cases (the advice: a runner sent by now 366; no runner yet 188); the team's own call matched it in 219. Where it matched, against where it did not: +0.6 points (90% range -0.7 to +2.1): no clear difference. On the win model's prices: +0.0 points (90% range -2.0 to +1.5): no clear difference.
- their run, our answer read at 30 s, 90 s on: the advice was clear in 550 of 1,165 cases (the advice: a runner sent by now 356; no runner yet 194); the team's own call matched it in 217. Where it matched, against where it did not: +1.7 points (90% range -0.3 to +3.5): no clear difference. On the win model's prices: +0.3 points (90% range -1.8 to +2.2): no clear difference.
- their run, our answer read at 30 s, 180 s on: the advice was clear in 534 of 1,165 cases (the advice: a runner sent by now 291; no runner yet 243); the team's own call matched it in 249. Where it matched, against where it did not: +0.8 points (90% range -1.6 to +3.3): no clear difference. On the win model's prices: -1.5 points (90% range -4.2 to +1.3): no clear difference.
- our flag just in, theirs still coming: run again, read 15 s after our cap, 60 s on: the advice was clear in 384 of 688 cases (the advice: a double run started by now 318; a runner sent by now 42; no runner yet 24); the team's own call matched it in 99. Where it matched, against where it did not: +1.6 points (90% range +0.1 to +3.1): better (the minute before the decision already differed, -1.9 points: the teams, not only the call). On the win model's prices: +0.1 points (90% range -1.9 to +1.8): no clear difference.
- our flag just in, theirs still coming: run again, read 15 s after our cap, 90 s on: the advice was clear in 365 of 688 cases (the advice: a double run started by now 236; a runner sent by now 84; no runner yet 45); the team's own call matched it in 129. Where it matched, against where it did not: +2.9 points (90% range +1.4 to +4.4): better. On the win model's prices: +1.5 points (90% range -0.6 to +3.6): no clear difference.
- our flag just in, theirs still coming: run again, read 15 s after our cap, 180 s on: the advice was clear in 335 of 688 cases (the advice: a double run started by now 154; a runner sent by now 110; no runner yet 71); the team's own call matched it in 105. Where it matched, against where it did not: +3.2 points (90% range -0.3 to +6.4): no clear difference. On the win model's prices: +1.6 points (90% range -1.9 to +4.9): no clear difference.
- our flag just in, theirs still coming: run again, read 30 s after our cap, 60 s on: the advice was clear in 11 of 245 cases (the advice: a runner sent by now 7; no runner yet 4); the team's own call matched it in 3. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- our flag just in, theirs still coming: run again, read 30 s after our cap, 90 s on: the advice was clear in 12 of 245 cases (the advice: a runner sent by now 12); the team's own call matched it in 0. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- our flag just in, theirs still coming: run again, read 30 s after our cap, 180 s on: the advice was clear in 11 of 245 cases (the advice: a runner sent by now 11); the team's own call matched it in 0. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.

**A numbers advantage from kills, a runner away or players on the way** (2333 cases read in all; 12 tests)

- Down on numbers from a runner away or players on the way, 60 s on: the advice was clear in 61 of 284 cases (the advice: stay and fight 47; fall to footmen 14); the team's own call matched it in 37. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- Down on numbers from a runner away or players on the way, 90 s on: the advice was clear in 63 of 284 cases (the advice: stay and fight 52; fall to footmen 11); the team's own call matched it in 41. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- Down on numbers from a runner away or players on the way, 180 s on: the advice was clear in 70 of 284 cases (the advice: stay and fight 61; fall to footmen 9); the team's own call matched it in 50. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- Down on numbers from kills, 60 s on: the advice was clear in 334 of 830 cases (the advice: retreat to the pit 216; stay and fight 77; fall to footmen 41); the team's own call matched it in 95. Where it matched, against where it did not: +1.2 points (90% range -0.9 to +3.4): no clear difference. On the win model's prices: -0.2 points (90% range -3.3 to +2.8): no clear difference.
- Down on numbers from kills, 90 s on: the advice was clear in 346 of 830 cases (the advice: retreat to the pit 218; stay and fight 98; fall to footmen 30); the team's own call matched it in 123. Where it matched, against where it did not: +1.0 points (90% range -1.1 to +3.4): no clear difference. On the win model's prices: -2.4 points (90% range -5.9 to +0.8): no clear difference.
- Down on numbers from kills, 180 s on: the advice was clear in 276 of 830 cases (the advice: retreat to the pit 147; stay and fight 75; fall to footmen 54); the team's own call matched it in 116. Where it matched, against where it did not: +1.7 points (90% range -2.1 to +4.7): no clear difference. On the win model's prices: +0.1 points (90% range -2.7 to +3.2): no clear difference.
- Up on numbers from a runner away or players on the way, 60 s on: the advice was clear in 0 of 236 cases; the team's own call matched it in 0. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- Up on numbers from a runner away or players on the way, 90 s on: the advice was clear in 0 of 236 cases; the team's own call matched it in 0. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- Up on numbers from a runner away or players on the way, 180 s on: the advice was clear in 0 of 236 cases; the team's own call matched it in 0. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- Up on numbers from kills, 60 s on: the advice was clear in 213 of 983 cases (the advice: push into their base for NPCs 118; fall back and reset 42; run a flag for a backup 33; stay and kill 20); the team's own call matched it in 35. Where it matched, against where it did not: +1.1 points (90% range -1.4 to +3.9): no clear difference (the minute before the decision already differed, +3.4 points: the teams, not only the call). On the win model's prices: too few to call.
- Up on numbers from kills, 90 s on: the advice was clear in 261 of 983 cases (the advice: push into their base for NPCs 135; fall back and reset 58; run a flag for a backup 50; stay and kill 18); the team's own call matched it in 45. Where it matched, against where it did not: +1.7 points (90% range -1.2 to +4.7): no clear difference (the minute before the decision already differed, +2.1 points: the teams, not only the call). On the win model's prices: too few to call.
- Up on numbers from kills, 180 s on: the advice was clear in 238 of 983 cases (the advice: push into their base for NPCs 107; run a flag for a backup 70; fall back and reset 35; stay and kill 26); the team's own call matched it in 38. Where it matched, against where it did not: +1.8 points (90% range -1.6 to +5.2): no clear difference. On the win model's prices: too few to call.

**The answer to a split** (1799 cases read in all; 12 tests)

- A split of one player, 60 s on: the advice was clear in 150 of 726 cases (the advice: nobody coming 86; one defender, not a monk 32; one defender, a monk 20; a defender on his way 12); the team's own call matched it in 38. Where it matched, against where it did not: +0.6 points (90% range -2.0 to +4.3): no clear difference (the minute before the decision already differed, -2.3 points: the teams, not only the call). On the win model's prices: +0.4 points (90% range -3.4 to +3.5): no clear difference.
- A split of one player, 90 s on: the advice was clear in 214 of 726 cases (the advice: nobody coming 71; a defender on his way 58; one defender, a monk 46; one defender, not a monk 39); the team's own call matched it in 50. Where it matched, against where it did not: +4.9 points (90% range +1.0 to +9.0): better (the minute before the decision already differed, -1.8 points: the teams, not only the call). On the win model's prices: +5.0 points (90% range +1.8 to +8.0): better.
- A split of one player, 180 s on: the advice was clear in 187 of 726 cases (the advice: a defender on his way 76; nobody coming 59; one defender, not a monk 29; one defender, a monk 22; add one 1); the team's own call matched it in 47. Where it matched, against where it did not: +8.7 points (90% range +3.5 to +13.9): better. On the win model's prices: +6.4 points (90% range +2.3 to +10.4): better.
- A split of two players, 60 s on: the advice was clear in 101 of 354 cases (the advice: one defender 56; mirror 42; a defender on his way 3); the team's own call matched it in 29. Where it matched, against where it did not: too few to call. On the win model's prices: +1.5 points (90% range -1.1 to +4.7): no clear difference.
- A split of two players, 90 s on: the advice was clear in 102 of 354 cases (the advice: mirror 59; one defender 30; a defender on his way 13); the team's own call matched it in 27. Where it matched, against where it did not: too few to call. On the win model's prices: -0.6 points (90% range -5.2 to +4.8): no clear difference.
- A split of two players, 180 s on: the advice was clear in 104 of 354 cases (the advice: one defender 67; mirror 22; a defender on his way 15); the team's own call matched it in 27. Where it matched, against where it did not: too few to call. On the win model's prices: +6.3 points (90% range +1.6 to +12.4): better.
- A split of three players, 60 s on: the advice was clear in 55 of 332 cases (the advice: one defender 30; mirror 19; fewer than the split 6); the team's own call matched it in 10. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- A split of three players, 90 s on: the advice was clear in 62 of 332 cases (the advice: one defender 42; mirror 12; fewer than the split 8); the team's own call matched it in 10. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- A split of three players, 180 s on: the advice was clear in 50 of 332 cases (the advice: mirror 20; one defender 18; fewer than the split 12); the team's own call matched it in 11. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- A split of four or more, 60 s on: the advice was clear in 135 of 274 cases (the advice: mirror 98; fewer than the split 37); the team's own call matched it in 47. Where it matched, against where it did not: +5.1 points (90% range +2.0 to +8.4): better (the minute before the decision already differed, +2.7 points: the teams, not only the call). On the win model's prices: +2.5 points (90% range -0.2 to +5.7): no clear difference.
- A split of four or more, 90 s on: the advice was clear in 144 of 274 cases (the advice: mirror 84; fewer than the split 60); the team's own call matched it in 48. Where it matched, against where it did not: +5.0 points (90% range +0.02 to +10.0): better. On the win model's prices: +0.6 points (90% range -3.1 to +4.4): no clear difference.
- A split of four or more, 180 s on: the advice was clear in 112 of 274 cases (the advice: mirror 58; fewer than the split 54); the team's own call matched it in 31. Where it matched, against where it did not: +0.7 points (90% range -9.2 to +8.4): no clear difference. On the win model's prices: -1.2 points (90% range -10.5 to +6.8): no clear difference.

**The main fight while a split is out** (2188 cases read in all; 12 tests)

- Up at the main fight, their split in our base, 60 s on: the advice was clear in 136 of 803 cases (the advice: push into their base for NPCs 64; stay and kill 32; run a flag for a backup 20; pull a defender back to the main fight 14; collapse on the split 6); the team's own call matched it in 34. Where it matched, against where it did not: -1.4 points (90% range -5.5 to +2.2): no clear difference. On the win model's prices: too few to call.
- Up at the main fight, their split in our base, 90 s on: the advice was clear in 216 of 803 cases (the advice: collapse on the split 127; stay and kill 42; run a flag for a backup 19; push into their base for NPCs 17; pull a defender back to the main fight 11); the team's own call matched it in 41. Where it matched, against where it did not: +2.2 points (90% range -1.8 to +6.7): no clear difference. On the win model's prices: -2.0 points (90% range -6.8 to +3.0): no clear difference.
- Up at the main fight, their split in our base, 180 s on: the advice was clear in 240 of 803 cases (the advice: collapse on the split 100; pull a defender back to the main fight 86; run a flag for a backup 21; push into their base for NPCs 19; stay and kill 14); the team's own call matched it in 28. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- Down at the main fight, our split out, 60 s on: the advice was clear in 300 of 706 cases (the advice: send more on the split 155; fall to footmen 62; bring players back from the split 57; stay and fight 26); the team's own call matched it in 48. Where it matched, against where it did not: +1.4 points (90% range -0.8 to +3.2): no clear difference. On the win model's prices: +0.0 points (90% range -2.7 to +2.7): no clear difference.
- Down at the main fight, our split out, 90 s on: the advice was clear in 321 of 706 cases (the advice: send more on the split 150; fall to footmen 96; stay and fight 44; bring players back from the split 31); the team's own call matched it in 62. Where it matched, against where it did not: +1.0 points (90% range -1.3 to +3.3): no clear difference (the minute before the decision already differed, -1.5 points: the teams, not only the call). On the win model's prices: +0.3 points (90% range -2.5 to +3.1): no clear difference.
- Down at the main fight, our split out, 180 s on: the advice was clear in 285 of 706 cases (the advice: send more on the split 136; fall to footmen 80; stay and fight 43; bring players back from the split 26); the team's own call matched it in 62. Where it matched, against where it did not: +5.4 points (90% range +0.1 to +10.2): better. On the win model's prices: +5.2 points (90% range +1.2 to +9.3): better.
- Down at the main fight, their split in our base, 60 s on: the advice was clear in 72 of 349 cases (the advice: collapse on the split 39; stay and fight 33); the team's own call matched it in 26. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- Down at the main fight, their split in our base, 90 s on: the advice was clear in 78 of 349 cases (the advice: collapse on the split 45; stay and fight 25; pull a defender back to the main fight 8); the team's own call matched it in 24. Where it matched, against where it did not: too few to call. On the win model's prices: too few to call.
- Down at the main fight, their split in our base, 180 s on: the advice was clear in 114 of 349 cases (the advice: collapse on the split 55; stay and fight 47; pull a defender back to the main fight 12); the team's own call matched it in 37. Where it matched, against where it did not: -1.1 points (90% range -7.9 to +5.7): no clear difference. On the win model's prices: -2.4 points (90% range -8.1 to +4.0): no clear difference.
- Up at the main fight, our split out, 60 s on: the advice was clear in 116 of 330 cases (the advice: bring players back from the split 48; stay and kill 36; run a flag for a backup 32); the team's own call matched it in 25. Where it matched, against where it did not: too few to call. On the win model's prices: +1.8 points (90% range -0.6 to +4.4): no clear difference.
- Up at the main fight, our split out, 90 s on: the advice was clear in 110 of 330 cases (the advice: bring players back from the split 50; stay and kill 36; run a flag for a backup 24); the team's own call matched it in 24. Where it matched, against where it did not: too few to call. On the win model's prices: -0.5 points (90% range -2.6 to +2.6): no clear difference.
- Up at the main fight, our split out, 180 s on: the advice was clear in 132 of 330 cases (the advice: bring players back from the split 64; stay and kill 53; run a flag for a backup 15); the team's own call matched it in 31. Where it matched, against where it did not: +1.7 points (90% range -2.5 to +7.1): no clear difference. On the win model's prices: +1.1 points (90% range -3.2 to +5.9): no clear difference.

**The opening** (1036 cases read in all; 8 tests)

- at the stand with a flag, no split: hold it 15 s or more, or cap without holding, at 5:00 on the match clock: the advice was clear in 223 of 469 cases (the advice: holds 217; does not hold 6); the team's own call matched it in 64. Where it matched, against where it did not: +5.7 points (90% range +0.8 to +10.6): better. On the win model's prices: +6.2 points (90% range +0.6 to +11.7): better.
- at the stand with a flag, no split: hold it 15 s or more, or cap without holding, at 8:00 on the match clock: the advice was clear in 177 of 469 cases (the advice: holds 175; does not hold 2); the team's own call matched it in 39. Where it matched, against where it did not: +0.5 points (90% range -7.3 to +9.3): no clear difference. On the win model's prices: +6.6 points (90% range +0.6 to +12.5): better.
- eight at the stand with a flag: hold, or cap without holding, at 5:00 on the match clock: the advice was clear in 201 of 341 cases (the advice: holds 197; does not hold 4); the team's own call matched it in 65. Where it matched, against where it did not: +8.3 points (90% range +3.6 to +14.9): better. On the win model's prices: +5.1 points (90% range +0.6 to +9.8): better.
- eight at the stand with a flag: hold, or cap without holding, at 8:00 on the match clock: the advice was clear in 135 of 341 cases (the advice: holds 132; does not hold 3); the team's own call matched it in 37. Where it matched, against where it did not: +2.3 points (90% range -5.4 to +10.3): no clear difference. On the win model's prices: +4.2 points (90% range -0.8 to +9.6): no clear difference.
- a first flag brought up, no split: hand it on or keep it, at 5:00 on the match clock: the advice was clear in 98 of 469 cases (the advice: keeps it 67; hands it on 31); the team's own call matched it in 64. Where it matched, against where it did not: +1.3 points (90% range -7.3 to +11.8): no clear difference. On the win model's prices: too few to call.
- a first flag brought up, no split: hand it on or keep it, at 8:00 on the match clock: the advice was clear in 92 of 469 cases (the advice: keeps it 63; hands it on 29); the team's own call matched it in 61. Where it matched, against where it did not: -10.2 points (90% range -19.5 to -1.3): worse. On the win model's prices: -10.1 points (90% range -19.1 to -1.2): worse.
- from the gates: a split, or all eight to the stand, at 5:00 on the match clock: the advice was clear in 176 of 751 cases (the advice: eight to the stand 149; a split 27); the team's own call matched it in 113. Where it matched, against where it did not: -0.6 points (90% range -4.7 to +3.4): no clear difference. On the win model's prices: +0.6 points (90% range -3.3 to +4.5): no clear difference.
- from the gates: a split, or all eight to the stand, at 8:00 on the match clock: the advice was clear in 174 of 751 cases (the advice: eight to the stand 124; a split 50); the team's own call matched it in 87. Where it matched, against where it did not: -0.5 points (90% range -6.1 to +4.7): no clear difference. On the win model's prices: -0.8 points (90% range -6.2 to +4.8): no clear difference.

**In all, on the stand-in: 14 better, 25 no clear difference, 1 worse, 20 too few to call.** **On the win model's prices: 11 better, 28 no clear difference, 1 worse, 20 too few to call.**

Tests whose reading differs between the two prices: 5 from better to no clear difference; 1 from no clear difference to better; 5 from no clear difference to too few to call; 1 from too few to call to better; 4 from too few to call to no clear difference.

### The old kinds: this run beside their reading before

Before (main's data/model/advice_test.json as it stood before bundle 4 landed: batch 17, 506 trained matches, the old engine): 6 of 13 kinds better (the range wholly above 0, as above). This run: 3 of 13 better.

- after_wipe: before +3.0 (+1.4 to +4.5; better; 1183 decisions); this run +1.9 (+0.7 to +3.6; better; 1028 decisions)
- boost_clock: before +0.2 (-0.5 to +0.9; no clear difference; 1841 decisions); this run +0.5 (-0.3 to +1.3; no clear difference; 1629 decisions)
- eight_v_eight_or_flag: before +0.9 (-0.3 to +2.2; no clear difference; 4374 decisions); this run +0.4 (-0.3 to +1.1; no clear difference; 4046 decisions)
- enemy_pickup: before -0.6 (-1.8 to +0.5; no clear difference; 6098 decisions); this run -0.1 (-0.7 to +0.5; no clear difference; 5454 decisions)
- late_game: before +11.6 (+3.0 to +19.7; better; 164 decisions); this run +3.2 (-3.9 to +11.2; no clear difference; 150 decisions)  **<- its reading changed**
- npcs_or_dp: before +1.9 (+0.2 to +4.0; better; 296 decisions); this run +1.2 (-1.1 to +3.3; no clear difference; 327 decisions)  **<- its reading changed**
- offence_or_defence: before +0.3 (-0.8 to +1.3; no clear difference; 1274 decisions); this run -0.1 (-1.1 to +1.0; no clear difference; 1152 decisions)
- play_for_28_or_lord: before -1.0 (-1.8 to -0.3; worse; 4046 decisions); this run +0.2 (-1.2 to +1.6; no clear difference; 1865 decisions)
- power_play: before +0.8 (+0.3 to +1.4; better; 4646 decisions); this run +0.7 (+0.1 to +1.2; better; 3887 decisions)
- runner_choice: before +0.9 (+0.4 to +1.4; better; 4218 decisions); this run +0.6 (-0.0 to +1.2; no clear difference; 3886 decisions)  **<- its reading changed**
- split_in_base: before +0.9 (-0.5 to +2.3; no clear difference; 999 decisions); this run +0.4 (-0.9 to +1.8; no clear difference; 925 decisions)
- split_or_stay: before +0.6 (+0.1 to +1.0; better; 17779 decisions); this run +0.6 (+0.2 to +1.0; better; 15843 decisions)
- who_defends: before +0.1 (-2.2 to +1.8; no clear difference; 899 decisions); this run -0.1 (-1.7 to +1.6; no clear difference; 840 decisions)

## 8. What results and causes are worth

Win points for the team it happened to, from 475 matches. **Result** = how matches actually ended against what a win model that never saw the match expected just before (so it includes what the event usually led to); **model** = the win model's own change over the next 30 s. Both against matched moments without the event (same minute and win chance). A gap between the two points at a win-model curve to check.

| Event | Cases | Result | 90% range | Model (30 s) | Clear |
|---|---|---|---|---|---|
| boost | 1325 | +4.2 | +1.9 to +6.3 | +1.8 | yes |
| capture | 4184 | +2.0 | +1.8 to +2.3 | +2.8 | yes |
| capture: held longer | 3618 | +2.6 | +1.8 to +3.4 | +3.0 | yes |
| capture: overcapped within 10 s (Bounty, F36) | 566 | -1.4 | -6.3 to +3.2 | +1.1 | no |
| death (any) | 9621 | -7.5 | -8.4 to -6.6 | -4.6 | yes |
| death: against a spike build | 2878 | -6.8 | -9.1 to -4.4 | -4.5 | yes |
| death: against other builds | 6743 | -7.8 | -8.8 to -6.8 | -4.7 | yes |
| death: back within 20 s | 1674 | -7.0 | -8.7 to -5.4 | -2.1 | yes |
| death: down 20 to 60 s | 3431 | -6.3 | -7.5 to -5.2 | -4.0 | yes |
| death: down 60 s or more | 4516 | -8.5 | -9.8 to -7.4 | -6.0 | yes |
| death: healer | 3135 | -7.1 | -8.3 to -6.1 | -4.7 | yes |
| death: healer in own base or pit, back within 15 s (possibly deliberate; energy not tracked) | 225 | -4.4 | -6.8 to -2.1 | -1.2 | yes |
| death: healer, other | 2910 | -7.4 | -8.4 to -6.3 | -5.0 | yes |
| death: not a healer | 6486 | -7.6 | -8.6 to -6.6 | -4.6 | yes |
| footman lost (base NPC) | 1351 | +0.5 | -0.7 to +1.7 | +3.5 | no |
| pit NPC lost (any): taken by a spike build | 864 | -3.3 | -6.3 to -0.1 | -1.7 | yes |
| pit NPC lost (any): taken by other builds | 2988 | -4.3 | -5.6 to -3.2 | -2.0 | yes |
| pit NPC lost: archer | 2186 | -3.5 | -4.4 to -2.6 | -1.2 | yes |
| pit NPC lost: bodyguard | 516 | -3.5 | -4.6 to -2.5 | -1.5 | yes |
| pit NPC lost: knight | 1150 | -5.4 | -6.5 to -4.4 | -3.4 | yes |

**What causes are worth.** A node model's strongest range for each top variable, turned into win points: the change in the result's chance (at its real rate) times the result's value. Context (strength, build skill counts, flag lead, morale, the clock) is left out: it describes the situation, it is not a cause to fix.

*deaths* (per 10 s in that state; result worth -7.5 points, base rate 1.6%):

- enemies within 1,500 7.5 to 8: result chance +3.3 points, worth -0.25 win points
- allies within 1,500 0 to 0.5: result chance +2.2 points, worth -0.17 win points
- current health % 1 to 46.5: result chance +10.6 points, worth -0.79 win points
- allies minus enemies within 2,000 -8 to -3.5: result chance +2.6 points, worth -0.2 win points
- own healers alive within cast range (other than the player) 0 to 0.5: result chance +0.5 points, worth -0.04 win points
- a prot (Guardian, Spirit Bond, Life Sheath, Protective Spirit...) on the player now 0.5 to 1: result chance -0.4 points, worth +0.03 win points
- maximum health after death penalty, as a share of normal 0.4 to 0.69: result chance +1.6 points, worth -0.12 win points

*kill conversion* (per burst, for the attacking team; result worth +7.5 points, base rate 29.5%):

- damage in the 2 s burst 510.5 to 1069: result chance +28.9 points, worth +2.16 win points
- target's health ceiling 0.4 to 0.56: result chance +46.1 points, worth +3.46 win points
- target's healers in range 0 to 0.5: result chance +35.9 points, worth +2.7 win points
- a prot on the target 0.5 to 1: result chance -8.3 points, worth -0.62 win points
- target health % when the burst started 0 to 37.5: result chance +30.8 points, worth +2.31 win points

*pit npc loss* (per case, for the defending team; result worth -4.1 points, base rate 21.0%):

- own players in the pit 0 to 0.5: result chance +42.6 points, worth -1.73 win points
- own players alive outside the pit 0 to 0.5: result chance +12.5 points, worth -0.51 win points
- of which healers 0 to 0.5: result chance +17.3 points, worth -0.7 win points

## The TQs

Not run this chunk (batch 17; the TQs run every other chunk, or with GVG_TQS=yes).

## 9. Detailed learnings snapshot

Not run this chunk (every other chunk, or with GVG_TQS=yes).

## 10. For Denning

- Links of yours the data says to reject (rule: override yes, or not yet): P.9 -> R.1.
- Waiting list: 8 items (data/model/causal_map.json, waiting); nothing moves in until the next bundled engine change.
- Behaviour clusters no named choice covers: 28 to name or reject (knowledge/behaviour.md).

