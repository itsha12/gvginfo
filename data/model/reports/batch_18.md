# Learning report, batch 18

Trained on 1009 matches (636 new in this batch). Variables in use: 33; build variables from 60 matches, interactions from 40.

## 0. Data integrity

- Lengths repaired: 40 (1f65fd3b 150 s -> 1027 s) (bbef1904 617 s -> 599 s) (36a65ac6 1319 s -> 1294 s) (ba85aafc 811 s -> 793 s) (f9d6932f 235 s -> 218 s) (82fa12be 488 s -> 467 s) (cf2968cd 178 s -> 363 s) (713d9cd0 376 s -> 353 s) (366b75bc 667 s -> 650 s) (90ad5f3b 167 s -> 651 s) (dc8e5146 175 s -> 321 s) (149fbdc6 700 s -> 676 s) (1796f9bc 1679 s -> 1661 s) (681495c7 153 s -> 980 s) (74be0781 247 s -> 231 s) (74e9e7f5 1195 s -> 1178 s) (81c3fba6 337 s -> 320 s) (9b962f38 338 s -> 318 s) (ad5a505f 718 s -> 700 s) (1226d63d 650 s -> 634 s) (20e64c1a 1618 s -> 1602 s) (2d633115 329 s -> 310 s) (30a7c2a8 421 s -> 402 s) (35d3d325 1492 s -> 1472 s) (3a340e21 149 s -> 127 s) (7491864f 845 s -> 1360 s) (7b7aeeb2 517 s -> 497 s) (7c27bfcb 1144 s -> 1123 s) (899b9032 907 s -> 885 s) (953160c4 827 s -> 807 s) (a327ac56 1427 s -> 1411 s) (a491d469 1274 s -> 1258 s) (a7d72fe7 283 s -> 785 s) (b438482d 485 s -> 469 s) (c8faa13c 548 s -> 526 s) (cb4a420d 1525 s -> 1509 s) (ddf077e9 725 s -> 701 s) (e2c34be6 577 s -> 557 s) (eb6aae96 1648 s -> 1630 s) (ec0dbd5d 241 s -> 221 s) 
- Matches with a team's Lord damage not observed (left blank, not zero): 69
- Pit NPCs added from the standard roster (never seen in the replay): 4512 in 1017 matches
- Left out of training: 100

## 1. The honest test

**Beats strength alone (clear: the range excludes 0).** Held-out accuracy (matches held out whole), log loss in brackets (lower is better):

- strength only: all 77% (0.482), 0-5 min 82% (0.402), 5-10 min 79% (0.461), 10-15 min 74% (0.54), 15-end min 70% (0.597), matches lasting 15 min+ 71% (0.585), matches even on strength (gap under 200) 61% (0.664)
- glass box: all 85% (0.361), 0-5 min 84% (0.355), 5-10 min 86% (0.338), 10-15 min 84% (0.368), 15-end min 84% (0.394), matches lasting 15 min+ 80% (0.447), matches even on strength (gap under 200) 77% (0.492)
- glass box without corrections: all 84% (0.367), 0-5 min 84% (0.367), 5-10 min 86% (0.343), 10-15 min 84% (0.373), 15-end min 84% (0.392), matches lasting 15 min+ 80% (0.452), matches even on strength (gap under 200) 77% (0.5)
- black box: all 81% (0.455), 0-5 min 81% (0.441), 5-10 min 82% (0.426), 10-15 min 81% (0.468), 15-end min 80% (0.503), matches lasting 15 min+ 76% (0.576), matches even on strength (gap under 200) 70% (0.634)
- By month played (glass box against strength alone, log loss; matches): 2026-09 0.373 v 0.522 (403); 2026-10 0.361 v 0.479 (345); 2026-11 0.345 v 0.43 (261)
- By strength band (glass box against strength alone, log loss; matches): even (gap under 200) 0.492 v 0.664 (273); moderate (200 to 600) 0.35 v 0.462 (535); uneven (600+) 0.073 v 0.104 (201)
- Gain over strength alone (log loss, resampling whole matches): +0.121 (90% range +0.095 to +0.147).
- Change since batch 17: glass box log loss 0.393 -> 0.361; strength only 0.479 -> 0.482.
- Cap test on spike_killable_diff (held-out log loss, 1009 matches): none 0.3611, 10 points 0.3606, 15 points 0.3607, 20 points 0.3609, 25 points 0.3611; chosen: no cap (no option beat it on unseen matches).
- Pairs (a pair enters the model only if it is among the 8 strongest on each half of the matches, 526 and 483): lord_health_diff with morale_diff, lord_damage_diff with morale_diff.
- Pair test (morale_diff with map_flag_run, map_pit_to_stand, map_bases_apart; morale_total with map_flag_run, map_pit_to_stand, map_bases_apart; held-out log loss, 1009 matches): allowed 0.3611, blocked 0.3611; chosen: allowed (blocking didn't predict unseen matches better).
- Calibration by minute (held-out predictions on 1111 matches; pooled cells joined by straight lines, blended by minute; every win chance below and in the families' prices on the win model goes through it). Predicted -> how often those teams won -> calibrated:
  - 0 to 6 min: 0.6% -> won 0.9% (650 matches) -> 0.9%; 3.3% -> won 4.2% (617 matches) -> 4.2%; 42.5% -> won 43.7% (331 matches) -> 43.7%; 57.5% -> won 56.0% (328 matches) -> 56.0%; 92.7% -> won 89.2% (593 matches) -> 89.2%; 99.4% -> won 99.1% (655 matches) -> 99.1%
  - 6 to 12 min: 0.5% -> won 0.8% (597 matches) -> 0.8%; 3.3% -> won 7.9% (340 matches) -> 7.8%; 42.4% -> won 40.3% (192 matches) -> 40.4%; 57.7% -> won 58.7% (201 matches) -> 58.7%; 92.7% -> won 85.0% (336 matches) -> 85.1%; 99.5% -> won 99.1% (590 matches) -> 99.1%
  - 12 to 18 min: 0.6% -> won 2.1% (327 matches) -> 2.1%; 3.3% -> won 8.2% (200 matches) -> 8.1%; 42.1% -> won 45.5% (117 matches) -> 45.4%; 58.2% -> won 54.6% (116 matches) -> 54.8%; 92.8% -> won 86.0% (187 matches) -> 86.1%; 99.4% -> won 97.6% (325 matches) -> 97.6%
  - 18 to end min: 0.6% -> won 1.8% (256 matches) -> 1.7%; 3.3% -> won 10.9% (182 matches) -> 10.7%; 42.0% -> won 47.1% (100 matches) -> 46.9%; 58.1% -> won 54.3% (88 matches) -> 54.5%; 92.7% -> won 80.1% (161 matches) -> 80.5%; 99.4% -> won 98.3% (245 matches) -> 98.3%

## What changed since the last batch

- Win-model terms that moved most (importance): footmen_lost_diff -0.186, lord_damage_diff & morale_diff +0.171, lord_health_diff & morale_diff +0.095, spike_killable_diff -0.078, flag_lead -0.064, lord_dps_own -0.055.
- Honest test: glass box 0.393 -> 0.361, strength alone 0.479 -> 0.482 (batch 17 -> 18).

## 2. What it leans on

- **morale_diff** 0.78 (was 0.75): own minus enemy morale summed over players (boosts +, death penalty -)
- **knights_diff** 0.323 (was 0.321): own minus enemy pit knights alive
- **stand** 0.191 (was 0.18): who holds the flag stand: 1 own, 0 nobody, -1 enemy
- **lord_damage_diff & morale_diff** 0.171 (new): own minus enemy Lord damage dealt so far (the 28:00 tiebreak; players can't see it); blank when either team's Lord damage wasn't observed TOGETHER WITH own minus enemy morale summed over players (boosts +, death penalty -)
- **lord_dps_own** 0.145 (was 0.2): own build's measured Lord damage per second if all its non-healers were at the Lord
- **lord_dps_enemy** 0.145 (was 0.199): enemy build's measured Lord damage per second
- **down_diff_s** 0.142 (was 0.114): enemy minus own seconds until all dead players are back (+ = the enemy has more time down)
- **fight_state** 0.142 (was 0.134): who is winning the fight now: enemy minus own expected deaths in the next 10 s, from a deaths model that never saw the match (fightstate.py)
- **alive_diff** 0.115 (was 0.137): own minus enemy players alive
- **spike_build_own** 0.1 (was 0.067): own build is a spike build (1) or not (0)
- **archers_diff** 0.099 (was 0.121): own minus enemy pit archers alive
- **lord_health_diff & morale_diff** 0.095 (new): own minus enemy Lord health as a share of its max (rebuilt from damage, healing and measured regeneration, lord.py); blank if unobserved TOGETHER WITH own minus enemy morale summed over players (boosts +, death penalty -)

## 3. The curves in words

Points = win-chance points added to an otherwise even game at each range of the variable.

- **morale_diff** rises from -38.5 to +35.9 points (-515.0..-211.5: -38.5; -154.5..-111.5: -27.2; -80.5..-45.5: -15.8; -15.5..-0.5: -4.3; 0.5..19.5: +5.7; 55.5..94.5: +15.8; 135.5..197.5: +30.3)
- **knights_diff** rises from -19.9 to +19.8 points (-2.0..-1.5: -19.9; -1.5..-0.5: -14.3; -0.5..0.5: -0.0; 0.5..1.5: +14.7; 1.5..2.0: +19.8)
- **stand** rises from -5.3 to +5.3 points (-1.0..-0.5: -5.3; -0.5..0.5: -0.1; 0.5..1.0: +5.3)
- **lord_damage_diff & morale_diff** (interaction): see wp_model.md
- **lord_dps_own** rises from -5.0 to +2.9 points (46.1..81.3: -5.0; 84.05..86.25: -0.9; 89.0..91.35: +4.3; 94.75..96.2: -5.0; 96.6..96.95: +2.1; 102.05..106.35: -3.0; 113.55..128.55: +2.1)
- **lord_dps_enemy** falls from +5.0 to -3.4 points (46.1..81.3: +5.0; 84.05..86.25: +0.4; 89.0..91.35: -4.0; 94.75..96.2: +5.0; 96.6..96.95: -2.1; 102.05..106.35: +3.2; 113.55..128.55: -2.4)
- **down_diff_s** rises from -26.6 to +27.4 points (-960.0..-217.5: -26.6; -127.5..-97.5: -12.7; -82.5..-67.5: -6.5; -37.5..-7.5: -1.5; 7.5..37.5: +2.1; 67.5..97.5: +7.5; 127.5..217.5: +18.4)
- **fight_state** rises from -10.3 to +10.5 points (-3.77..-0.35: -10.3; -0.15..-0.08: -4.1; -0.04..-0.02: -1.7; -0.01..-0.0: -0.1; 0.01..0.02: +0.6; 0.04..0.08: +2.8; 0.15..0.35: +5.7)
- **alive_diff** rises from -19.9 to +17.5 points (-8.0..-6.5: -19.9; -4.5..-3.5: -14.2; -2.5..-1.5: -7.7; -0.5..0.5: +0.0; 1.5..2.5: +8.2; 3.5..4.5: +14.4)
- **spike_build_own** rises from -1.6 to +5.5 points (0.0..0.5: -1.6; 0.5..1.0: +5.5)

## 4. What the win model may be missing

**Interaction candidates** (a screen: pairs whose combination seems to matter beyond each alone; untested until held-out matches confirm them; switched on in the model from 40 matches):

- morale_diff with knights_diff (screen 0.127)
- morale_diff with lord_damage_diff (screen 0.121)
- morale_diff with morale_total (screen 0.121)
- alive_diff with morale_diff (screen 0.121)
- down_diff_s with morale_diff (screen 0.120)
- boost_clock with morale_diff (screen 0.118)
- stand with morale_diff (screen 0.118)
- morale_diff with lord_exposed_diff (screen 0.117)

**Candidate variables** (proposed variables, tested on unseen matches; log loss, lower is better):

- turtle_diff: 0.361 without, 0.362 with: does not improve yet. own minus enemy share of live players at home (own base or pit). Proposed 2026-11-06 from OG comms ([ohno v One], [ohno v Crew]: 'they are turtling, we have to make a play'); comms_vars.py: teams that turtled 60 s won 3 of 13 times
- no_healer_groups_diff: 0.361 without, 0.361 with: does not improve yet. own minus enemy groups of 2+ with no healer. Proposed 2026-11-06 from OG comms ([ohno v One]: keep a prot and a monk on one side, the Rit and a monk on the other); comms_vars.py: such groups lose players twice as often
- solo_healers_diff: 0.361 without, 0.361 with: does not improve yet. own minus enemy healers with no other own healer within casting range. Proposed 2026-11-06 from OG comms ('solo monk, go on the monk'); Denning: a monk alone has no other monk to support it

**Surprises** (moments where the held-out model was most confident about the team that went on to lose; each points to something the variables don't capture yet):

- chic v meow (d337174b) at 8:00: a model that never saw this match gave chic 10.0%, and chic won. Why it thought so: team strength -39.4, morale_diff +29.2, lord_damage_diff & morale_diff -24.6, archers_diff -14.5, lord_exposed_diff -9.8
- Apes v RJT (51bd654c) at 12:45: a model that never saw this match gave Apes 3.2%, and Apes won. Why it thought so: team strength -31.7, knights_diff -20.3, lord_health_diff -19.2, morale_diff -17.0, lord_exposed_diff -8.0
- Dz v TFS (0881f8b3) at 3:00: a model that never saw this match gave TFS 1.9%, and TFS won. Why it thought so: team strength -46.5, morale_diff -13.4, fight_state -10.6, spike_build_own +5.8, spike_build_enemy -5.7
- Dz v hook (dbdba26a) at 7:45: a model that never saw this match gave hook 4.3%, and hook won. Why it thought so: team strength -48.2, morale_diff -36.7, lord_damage_diff & morale_diff +25.8, knights_diff +14.1, alive_diff -11.6
- BcS v hook (d64207ef) at 7:15: a model that never saw this match gave hook 0.8%, and hook won. Why it thought so: morale_diff -39.1, team strength -37.8, knights_diff -20.7, lord_damage_diff & morale_diff -14.3, spike_killable_diff -10.0
- hold v Fun (7cb3ef17) at 3:30: a model that never saw this match gave hold 3.5%, and hold won. Why it thought so: team strength +30.3, morale_diff -29.9, alive_diff -20.7, down_diff_s -19.7, knights_diff -16.6

## 5. Denning's rulings seen through the model

Win chance from a model that never saw the match, 20 s before and 60 s after each ruled moment. Contributions are points for an otherwise even game (the curves' scale).

- hdm v HC (28447c4a) 5:01 (split answered), HC: 35.9% 20 s before -> 58.1% 60 s after (+22.2). After: knights_diff -18.9, morale_diff +15.8, stand +5.7, team strength -5.4
- hdm v HC (28447c4a) 5:01 (split answered), hdm: 63.7% 20 s before -> 41.4% 60 s after (-22.3). After: knights_diff +18.5, morale_diff -14.3, stand -5.8, team strength +5.4
- hdm v HC (28447c4a) 1:02 (split detection), HC: 45.6% 20 s before -> 40.4% 60 s after (-5.2). After: stand -5.8, team strength -5.4, morale_diff +5.2, carrying_diff -4.1
- hdm v HC (28447c4a) 1:02 (split detection), hdm: 54.2% 20 s before -> 58.0% 60 s after (+3.8). After: stand +5.7, team strength +5.4, morale_diff -5.3, carrying_diff +4.2
- hdm v HC (28447c4a) 7:10 (8 monk in base after the pit died), HC: 25.1% 20 s before -> 27.7% 60 s after (+2.6). After: knights_diff -18.9, morale_diff +15.8, lord_exposed_diff -9.8, archers_diff -8.1
- hdm v HC (28447c4a) 7:10 (8 monk in base after the pit died), hdm: 77.4% 20 s before -> 75.3% 60 s after (-2.1). After: knights_diff +18.5, morale_diff -14.3, lord_damage_diff & minute +11.7, lord_exposed_diff +9.3
- hdm v HC (bbef1904) 8:10 (death), HC: 61.5% 20 s before -> 15.8% 60 s after (-45.7). After: down_diff_s -17.6, morale_diff -15.1, alive_diff -11.6, fight_state -9.3
- hdm v HC (bbef1904) 8:10 (death), hdm: 38.0% 20 s before -> 82.8% 60 s after (+44.8). After: down_diff_s +17.9, morale_diff +12.8, alive_diff +11.3, fight_state +9.2
- Men v HC (faec428a) 9:31 (death), HC: 34.8% 20 s before -> 29.2% 60 s after (-5.6). After: knights_diff -13.7, stand -5.8, morale_diff -5.3, lord_dps_enemy -5.0
- Men v HC (faec428a) 9:31 (death), Men: 64.2% 20 s before -> 70.9% 60 s after (+6.7). After: knights_diff +13.8, stand +5.7, morale_diff +5.2, lord_dps_own +5.0

## 6. The deaths model (what the win model reads as "who is winning the fight")

Each player's chance of dying in the next 10 s, from what happened before the moment (time order enforced), tested on matches it never saw. The win model takes enemy minus own expected deaths from it. It explains no decision and gives no advice: why a player died is the execution reading's answer. AUC = how often a moment that led to a death scores above one that didn't (0.5 = guessing, 1 = perfect).

**deaths** (1011 matches, 2125550 moments, 64450 results): adds to the simple baseline (AUC 0.927 against 0.789 for health_pct and damage_taken_3s alone).
- **enemies_near** (enemies within 1,500) rises from -23.8 to +24.3 points (0.0..0.5: -23.8; 0.5..1.5: -13.3; 1.5..2.5: -2.1; 2.5..3.5: +1.4; 3.5..4.5: +5.5; 4.5..5.5: +8.1; 5.5..6.5: +12.3; 6.5..7.5: +17.1; 7.5..8.0: +24.3)
- **strength_gap** (own minus enemy team strength) falls from +13.7 to -14.3 points (-1183.0..-577.5: +13.7; -444.5..-359.5: +8.1; -259.5..-164.5: +5.3; -78.5..-3.5: +2.0; 77.5..164.5: -2.8; 259.5..356.5: -4.7; 444.5..578.5: -11.7)
- **allies_near** (allies within 1,500) falls from +20.0 to -7.1 points (0.0..0.5: +20.0; 0.5..1.5: +10.2; 1.5..2.5: +4.3; 2.5..3.5: +0.4; 3.5..4.5: -3.1; 4.5..5.5: -4.3; 5.5..6.5: -5.7; 6.5..7.0: -7.1)
- **health_pct** (current health %) falls from +39.1 to -4.5 points (1.0..46.5: +39.1; 59.5..67.5: +17.7; 73.5..78.5: +7.1; 82.5..85.5: +3.0; 88.5..91.5: -0.9; 93.5..95.5: -2.7; 97.5..99.5: -4.7)
- **local_diff** (allies minus enemies within 2,000) falls from +23.1 to -4.2 points (-8.0..-3.5: +23.1; -2.5..-1.5: +11.6; -0.5..0.5: -5.8; 1.5..2.5: -8.7; 3.5..4.5: +2.0; 5.5..7.0: -4.2)
- **healers_in_range** (own healers alive within cast range (other than the player)) falls from +8.0 to -13.5 points (0.0..0.5: +8.0; 0.5..1.5: +0.1; 1.5..2.5: -5.0; 2.5..3.5: -2.0; 3.5..4.5: -17.1; 4.5..5.0: -13.5)
- **health_ceiling** (maximum health after death penalty, as a share of normal) falls from +17.6 to -5.1 points (0.4..0.69: +17.6; 0.7..0.76: +12.7; 0.84..0.85: +8.3; 0.89..0.94: +5.0; 0.95..0.99: +1.6; 1.06..1.1: -5.1)
- **own_morale** (the player's own morale: negative = death penalty, positive = boost (OG comms: fight the player with 30 DP)) falls from +17.9 to -5.3 points (-60.0..-30.5: +17.9; -29.5..-24.5: +11.6; -15.5..-14.5: +8.9; -11.5..-5.5: +4.3; -4.5..-0.5: +1.1; 5.5..10.0: -5.3)
- **prot_up** (a prot (Guardian, Spirit Bond, Life Sheath, Protective Spirit...) on the player now) falls from +1.8 to -7.6 points (0.0..0.5: +1.8; 0.5..1.0: -7.6)

## The families: each held-out test

The decision tier reads a decision from the plays of every counted match and judges a call by the nearest cases of other matches. A family's test asks: where the advice is clear, did the teams whose call matched it do better than those whose call did not, on matches the advice never saw, in win points over the window, set against the same position, with a 90% range from drawing whole matches again. "better" = the range lies wholly above 0; "worse" = wholly below; "too few to call" = fewer than 30 cases on either side (the call matched the advice, or did not). A reading is a reading, not advice, until its own scenario's test shows a gain. Each line names the situation and the seconds after the decision at which the result is read, says in how many cases the nearest cases favoured one call clearly and which calls those were, and then how the teams that made that call fared against those that made another. The count beside a family's name is every case it read; each test holds the cases of its own scenario at its own second, so the tests' counts are not parts of that count and do not add up to it.

**The run** (commit d92859c): 1012 counted matches read and 3 games kept as tests only (read against Denning's marks, in no case and no figure below), 58,719 plays, 0 stopped with an error. The situations Denning graded Classic, which the engine must read as he did (the review key): 323 pass, 0 fail. The known truths (statements about the game Denning approved, which the plays must bear out): 15 hold, 0 fail, 0 not clear, 0 too few to call. The plays against those of the last full run, match by match (its digest): the same in every play and moment of the matches read before; their death, kill-attempt and pressure records moved with the batch taken in (execution records (kill attempts, pressure attempts, deaths) differ in 386 of the 524 matches both hold them for: 00331085, 01c0b3c1, 023475ba, 02380efc, 03a87923, 0426f3a7, 04a72e8e, 05302d96, 0625a9e9, 06acd6d9, 075cee4a, 0881f8b3, 08ae81ba, 09d2abcb, 0ab1d6cd, 0ac3b55c, 0c702715, 0dfb1709, 0e1f8299, 0e72cb3c; not failing: this run takes a batch in, and the usual rank of a prot moves with the matches that count (R-906)); the digest is made again from this run.

### Each family's held-out test

Priced by the stand-in (a small model of the position from seven quantities), the one price in use (R-904). The win model's pricing of the families is kept in the code and is to be read again on a big training batch; no run prices them that way until then.

**The flag family (their boost, a flag in hand, their run and our answer, running again)** (10414 cases read in all; 16 tests). A flag in hand is among the cases and has no test: its card is held until more matches are trained

- their boost 30 s away, every case, 90 s on: the advice was clear in 1,529 of 2,523 cases (the advice: run a flag 1,468; send no flag 61); the team's own call matched it in 1,051. Where it matched, against where it did not: +6.4 points (90% range +5.0 to +7.7): better.
- their boost 30 s away, without the flag only held at home, 90 s on: the advice was clear in 1,333 of 2,200 cases (the advice: run a flag 1,282; send no flag 51); the team's own call matched it in 865. Where it matched, against where it did not: +7.6 points (90% range +6.3 to +8.9): better.
- their boost 30 s away, every case, 180 s on: the advice was clear in 1,217 of 2,523 cases (the advice: run a flag 1,153; send no flag 64); the team's own call matched it in 891. Where it matched, against where it did not: +7.8 points (90% range +5.7 to +10.3): better.
- their boost 30 s away, without the flag only held at home, 180 s on: the advice was clear in 1,062 of 2,200 cases (the advice: run a flag 1,004; send no flag 58); the team's own call matched it in 742. Where it matched, against where it did not: +9.7 points (90% range +7.0 to +12.2): better.
- their run, our answer read at 15 s, 60 s on: the advice was clear in 1,274 of 3,476 cases (the advice: a runner sent by now 967; no runner yet 226; a double run started by now 81); the team's own call matched it in 376. Where it matched, against where it did not: +1.3 points (90% range +0.5 to +1.9): better (the minute before the decision already differed, -0.7 points: the teams, not only the call).
- their run, our answer read at 15 s, 90 s on: the advice was clear in 1,209 of 3,476 cases (the advice: a runner sent by now 861; no runner yet 277; a double run started by now 71); the team's own call matched it in 381. Where it matched, against where it did not: +1.0 points (90% range -0.1 to +1.9): no clear difference.
- their run, our answer read at 15 s, 180 s on: the advice was clear in 1,091 of 3,476 cases (the advice: a runner sent by now 712; no runner yet 353; a double run started by now 26); the team's own call matched it in 401. Where it matched, against where it did not: +1.7 points (90% range -0.3 to +3.5): no clear difference.
- their run, our answer read at 30 s, 60 s on: the advice was clear in 944 of 2,317 cases (the advice: a runner sent by now 652; no runner yet 292); the team's own call matched it in 380. Where it matched, against where it did not: +0.8 points (90% range +0.03 to +1.7): better.
- their run, our answer read at 30 s, 90 s on: the advice was clear in 908 of 2,317 cases (the advice: a runner sent by now 630; no runner yet 278); the team's own call matched it in 360. Where it matched, against where it did not: +0.9 points (90% range -0.2 to +2.0): no clear difference.
- their run, our answer read at 30 s, 180 s on: the advice was clear in 928 of 2,317 cases (the advice: a runner sent by now 491; no runner yet 437); the team's own call matched it in 478. Where it matched, against where it did not: +2.3 points (90% range +0.5 to +4.1): better.
- our flag just in, theirs still coming: run again, read 15 s after our cap, 60 s on: the advice was clear in 643 of 1,325 cases (the advice: a double run started by now 525; a runner sent by now 100; no runner yet 18); the team's own call matched it in 131. Where it matched, against where it did not: +1.5 points (90% range +0.3 to +2.6): better.
- our flag just in, theirs still coming: run again, read 15 s after our cap, 90 s on: the advice was clear in 500 of 1,325 cases (the advice: a double run started by now 380; a runner sent by now 95; no runner yet 25); the team's own call matched it in 118. Where it matched, against where it did not: +0.5 points (90% range -1.3 to +2.1): no clear difference.
- our flag just in, theirs still coming: run again, read 15 s after our cap, 180 s on: the advice was clear in 384 of 1,325 cases (the advice: a double run started by now 220; a runner sent by now 103; no runner yet 61); the team's own call matched it in 123. Where it matched, against where it did not: -0.9 points (90% range -3.8 to +1.4): no clear difference.
- our flag just in, theirs still coming: run again, read 30 s after our cap, 60 s on: the advice was clear in 181 of 492 cases (the advice: a runner sent by now 158; no runner yet 23); the team's own call matched it in 39. Where it matched, against where it did not: -1.1 points (90% range -2.8 to +0.7): no clear difference.
- our flag just in, theirs still coming: run again, read 30 s after our cap, 90 s on: the advice was clear in 204 of 492 cases (the advice: a runner sent by now 184; no runner yet 20); the team's own call matched it in 44. Where it matched, against where it did not: +0.8 points (90% range -1.2 to +3.3): no clear difference.
- our flag just in, theirs still coming: run again, read 30 s after our cap, 180 s on: the advice was clear in 147 of 492 cases (the advice: a runner sent by now 133; no runner yet 14); the team's own call matched it in 33. Where it matched, against where it did not: -3.5 points (90% range -8.9 to +1.2): no clear difference.

**A numbers advantage from kills, a runner away or players on the way** (4589 cases read in all; 12 tests)

- Down on numbers from a runner away or players on the way, 60 s on: the advice was clear in 180 of 550 cases (the advice: stay and fight 102; fall to footmen 78); the team's own call matched it in 83. Where it matched, against where it did not: -1.9 points (90% range -4.8 to +1.3): no clear difference.
- Down on numbers from a runner away or players on the way, 90 s on: the advice was clear in 165 of 550 cases (the advice: fall to footmen 89; stay and fight 76); the team's own call matched it in 59. Where it matched, against where it did not: +0.1 points (90% range -2.8 to +3.3): no clear difference.
- Down on numbers from a runner away or players on the way, 180 s on: the advice was clear in 139 of 550 cases (the advice: fall to footmen 85; stay and fight 54); the team's own call matched it in 45. Where it matched, against where it did not: +0.4 points (90% range -5.9 to +7.2): no clear difference.
- Down on numbers from kills, 60 s on: the advice was clear in 699 of 1,609 cases (the advice: stay and fight 423; retreat to the pit 245; fall to footmen 31); the team's own call matched it in 324. Where it matched, against where it did not: +2.0 points (90% range +0.4 to +3.2): better.
- Down on numbers from kills, 90 s on: the advice was clear in 631 of 1,609 cases (the advice: stay and fight 347; retreat to the pit 237; fall to footmen 47); the team's own call matched it in 311. Where it matched, against where it did not: +2.3 points (90% range +0.7 to +3.9): better.
- Down on numbers from kills, 180 s on: the advice was clear in 517 of 1,609 cases (the advice: stay and fight 219; retreat to the pit 216; fall to footmen 82); the team's own call matched it in 236. Where it matched, against where it did not: -0.0 points (90% range -2.4 to +2.2): no clear difference.
- Up on numbers from a runner away or players on the way, 60 s on: the advice was clear in 31 of 443 cases (the advice: push into their base for NPCs 29; stay and kill 2); the team's own call matched it in 6. Where it matched, against where it did not: too few to call.
- Up on numbers from a runner away or players on the way, 90 s on: the advice was clear in 35 of 443 cases (the advice: run a flag for a backup 31; stay and kill 4); the team's own call matched it in 7. Where it matched, against where it did not: too few to call.
- Up on numbers from a runner away or players on the way, 180 s on: the advice was clear in 32 of 443 cases (the advice: stay and kill 17; run a flag for a backup 15); the team's own call matched it in 11. Where it matched, against where it did not: too few to call.
- Up on numbers from kills, 60 s on: the advice was clear in 733 of 1,987 cases (the advice: push into their base for NPCs 437; fall back and reset 160; stay and kill 85; run a flag for a backup 51); the team's own call matched it in 173. Where it matched, against where it did not: +3.0 points (90% range +1.9 to +4.1): better.
- Up on numbers from kills, 90 s on: the advice was clear in 699 of 1,987 cases (the advice: push into their base for NPCs 304; fall back and reset 203; run a flag for a backup 108; stay and kill 84); the team's own call matched it in 163. Where it matched, against where it did not: +2.5 points (90% range +1.2 to +3.8): better.
- Up on numbers from kills, 180 s on: the advice was clear in 585 of 1,987 cases (the advice: fall back and reset 202; push into their base for NPCs 178; run a flag for a backup 167; stay and kill 38); the team's own call matched it in 93. Where it matched, against where it did not: +2.4 points (90% range +0.2 to +4.5): better.

**The answer to a split** (3515 cases read in all; 12 tests)

- A split of one player, 60 s on: the advice was clear in 142 of 1,546 cases (the advice: add one 45; nobody coming 28; one defender, not a monk 27; one defender, a monk 24; a defender on his way 18); the team's own call matched it in 29. Where it matched, against where it did not: too few to call.
- A split of one player, 90 s on: the advice was clear in 121 of 1,546 cases (the advice: a defender on his way 43; add one 26; one defender, a monk 21; nobody coming 16; one defender, not a monk 15); the team's own call matched it in 22. Where it matched, against where it did not: too few to call.
- A split of one player, 180 s on: the advice was clear in 283 of 1,546 cases (the advice: a defender on his way 135; add one 87; one defender, not a monk 29; nobody coming 27; one defender, a monk 5); the team's own call matched it in 52. Where it matched, against where it did not: +7.1 points (90% range +2.0 to +12.7): better.
- A split of two players, 60 s on: the advice was clear in 118 of 637 cases (the advice: one defender 63; a defender on his way 28; mirror 20; add one 7); the team's own call matched it in 28. Where it matched, against where it did not: too few to call.
- A split of two players, 90 s on: the advice was clear in 119 of 637 cases (the advice: mirror 45; one defender 42; a defender on his way 18; add one 14); the team's own call matched it in 28. Where it matched, against where it did not: too few to call.
- A split of two players, 180 s on: the advice was clear in 158 of 637 cases (the advice: one defender 75; a defender on his way 60; mirror 13; add one 10); the team's own call matched it in 36. Where it matched, against where it did not: +0.3 points (90% range -4.8 to +6.0): no clear difference.
- A split of three players, 60 s on: the advice was clear in 198 of 612 cases (the advice: one defender 154; mirror 33; fewer than the split 11); the team's own call matched it in 46. Where it matched, against where it did not: -2.2 points (90% range -3.9 to -0.5): worse.
- A split of three players, 90 s on: the advice was clear in 217 of 612 cases (the advice: one defender 164; fewer than the split 33; mirror 17; add one 3); the team's own call matched it in 41. Where it matched, against where it did not: -2.8 points (90% range -4.9 to -0.4): worse.
- A split of three players, 180 s on: the advice was clear in 262 of 612 cases (the advice: one defender 191; fewer than the split 61; mirror 10); the team's own call matched it in 44. Where it matched, against where it did not: +0.9 points (90% range -5.8 to +5.0): no clear difference.
- A split of four or more, 60 s on: the advice was clear in 129 of 486 cases (the advice: mirror 74; fewer than the split 41; one defender 14); the team's own call matched it in 38. Where it matched, against where it did not: +3.6 points (90% range -0.1 to +6.6): no clear difference (the minute before the decision already differed, +3.0 points: the teams, not only the call).
- A split of four or more, 90 s on: the advice was clear in 76 of 486 cases (the advice: fewer than the split 40; mirror 25; one defender 11); the team's own call matched it in 25. Where it matched, against where it did not: too few to call.
- A split of four or more, 180 s on: the advice was clear in 83 of 486 cases (the advice: one defender 51; fewer than the split 21; mirror 11); the team's own call matched it in 12. Where it matched, against where it did not: too few to call.

**The main fight while a split is out** (3884 cases read in all; 12 tests)

- Up at the main fight, their split in our base, 60 s on: the advice was clear in 546 of 1,416 cases (the advice: push into their base for NPCs 410; collapse on the split 42; fall back and reset 33; pull a defender back to the main fight 30; run a flag for a backup 22; stay and kill 9); the team's own call matched it in 45. Where it matched, against where it did not: +0.2 points (90% range -2.2 to +2.6): no clear difference.
- Up at the main fight, their split in our base, 90 s on: the advice was clear in 477 of 1,416 cases (the advice: push into their base for NPCs 235; collapse on the split 137; pull a defender back to the main fight 52; stay and kill 19; fall back and reset 19; run a flag for a backup 15); the team's own call matched it in 58. Where it matched, against where it did not: +1.3 points (90% range -1.4 to +4.0): no clear difference.
- Up at the main fight, their split in our base, 180 s on: the advice was clear in 445 of 1,416 cases (the advice: push into their base for NPCs 174; pull a defender back to the main fight 108; collapse on the split 102; fall back and reset 36; run a flag for a backup 20; stay and kill 5); the team's own call matched it in 43. Where it matched, against where it did not: -3.1 points (90% range -9.1 to +2.5): no clear difference.
- Down at the main fight, our split out, 60 s on: the advice was clear in 425 of 1,240 cases (the advice: send more on the split 220; stay and fight 112; bring players back from the split 48; fall to footmen 40; retreat to the pit 5); the team's own call matched it in 122. Where it matched, against where it did not: +2.3 points (90% range +0.9 to +3.8): better.
- Down at the main fight, our split out, 90 s on: the advice was clear in 381 of 1,240 cases (the advice: send more on the split 157; fall to footmen 98; stay and fight 93; bring players back from the split 31; retreat to the pit 2); the team's own call matched it in 101. Where it matched, against where it did not: +1.0 points (90% range -1.0 to +3.0): no clear difference.
- Down at the main fight, our split out, 180 s on: the advice was clear in 317 of 1,240 cases (the advice: send more on the split 180; fall to footmen 60; stay and fight 59; bring players back from the split 18); the team's own call matched it in 79. Where it matched, against where it did not: -4.4 points (90% range -9.1 to +0.02): no clear difference.
- Down at the main fight, their split in our base, 60 s on: the advice was clear in 257 of 638 cases (the advice: collapse on the split 108; fall to footmen 71; pull a defender back to the main fight 55; stay and fight 23); the team's own call matched it in 53. Where it matched, against where it did not: +1.4 points (90% range +0.2 to +2.6): better.
- Down at the main fight, their split in our base, 90 s on: the advice was clear in 271 of 638 cases (the advice: collapse on the split 108; pull a defender back to the main fight 90; fall to footmen 68; stay and fight 5); the team's own call matched it in 51. Where it matched, against where it did not: +0.4 points (90% range -2.0 to +2.9): no clear difference.
- Down at the main fight, their split in our base, 180 s on: the advice was clear in 238 of 638 cases (the advice: collapse on the split 133; pull a defender back to the main fight 59; fall to footmen 31; stay and fight 15); the team's own call matched it in 56. Where it matched, against where it did not: -0.2 points (90% range -3.1 to +2.8): no clear difference.
- Up at the main fight, our split out, 60 s on: the advice was clear in 82 of 590 cases (the advice: bring players back from the split 57; stay and kill 19; run a flag for a backup 6); the team's own call matched it in 29. Where it matched, against where it did not: too few to call.
- Up at the main fight, our split out, 90 s on: the advice was clear in 106 of 590 cases (the advice: bring players back from the split 73; stay and kill 24; run a flag for a backup 9); the team's own call matched it in 33. Where it matched, against where it did not: -3.6 points (90% range -7.1 to -0.1): worse.
- Up at the main fight, our split out, 180 s on: the advice was clear in 127 of 590 cases (the advice: bring players back from the split 85; stay and kill 42); the team's own call matched it in 32. Where it matched, against where it did not: -6.3 points (90% range -11.8 to -1.0): worse (the minute before the decision already differed, +2.2 points: the teams, not only the call).

**The opening** (2016 cases read in all; 8 tests)

- at the stand with a flag, no split: hold it 15 s or more, or cap without holding, at 5:00 on the match clock: the advice was clear in 399 of 852 cases (the advice: holds 386; does not hold 13); the team's own call matched it in 117. Where it matched, against where it did not: +5.2 points (90% range +1.4 to +8.8): better.
- at the stand with a flag, no split: hold it 15 s or more, or cap without holding, at 8:00 on the match clock: the advice was clear in 362 of 852 cases (the advice: holds 352; does not hold 10); the team's own call matched it in 87. Where it matched, against where it did not: +2.0 points (90% range -2.5 to +7.0): no clear difference.
- eight at the stand with a flag: hold, or cap without holding, at 5:00 on the match clock: the advice was clear in 344 of 620 cases (the advice: holds 332; does not hold 12); the team's own call matched it in 122. Where it matched, against where it did not: +5.5 points (90% range +2.0 to +8.8): better.
- eight at the stand with a flag: hold, or cap without holding, at 8:00 on the match clock: the advice was clear in 227 of 620 cases (the advice: holds 203; does not hold 24); the team's own call matched it in 76. Where it matched, against where it did not: -0.9 points (90% range -7.2 to +5.8): no clear difference.
- a first flag brought up, no split: hand it on or keep it, at 5:00 on the match clock: the advice was clear in 205 of 852 cases (the advice: hands it on 144; keeps it 61); the team's own call matched it in 86. Where it matched, against where it did not: -4.6 points (90% range -9.8 to +0.3): no clear difference.
- a first flag brought up, no split: hand it on or keep it, at 8:00 on the match clock: the advice was clear in 231 of 852 cases (the advice: hands it on 154; keeps it 77); the team's own call matched it in 91. Where it matched, against where it did not: -7.0 points (90% range -12.8 to +0.4): no clear difference.
- from the gates: a split, or all eight to the stand, at 5:00 on the match clock: the advice was clear in 272 of 1,482 cases (the advice: eight to the stand 174; a split 98); the team's own call matched it in 148. Where it matched, against where it did not: -1.3 points (90% range -4.9 to +2.9): no clear difference.
- from the gates: a split, or all eight to the stand, at 8:00 on the match clock: the advice was clear in 270 of 1,482 cases (the advice: eight to the stand 139; a split 131); the team's own call matched it in 132. Where it matched, against where it did not: -4.1 points (90% range -8.2 to +0.1): no clear difference.

**In all, on the stand-in: 18 better, 28 no clear difference, 4 worse, 10 too few to call.**

## For Denning

- Candidate variables for the win model waiting on his word: 3 (section 4).
- What waits for more matches (R-867): Claude checks each item's line against this run and brings him the ones that have crossed it, with what the data says.

