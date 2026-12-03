# Learning report, batch 18

Trained on 1005 matches (635 new in this batch). Variables in use: 50; build variables from 60 matches, interactions from 40.

## 0. Data integrity

- Lengths repaired: 35 (bbef1904 617 s -> 599 s) (36a65ac6 1319 s -> 1294 s) (ba85aafc 811 s -> 793 s) (f9d6932f 235 s -> 218 s) (82fa12be 488 s -> 467 s) (cf2968cd 178 s -> 363 s) (713d9cd0 376 s -> 353 s) (366b75bc 667 s -> 650 s) (149fbdc6 700 s -> 676 s) (1796f9bc 1679 s -> 1661 s) (74be0781 247 s -> 231 s) (74e9e7f5 1195 s -> 1178 s) (81c3fba6 337 s -> 320 s) (9b962f38 338 s -> 318 s) (ad5a505f 718 s -> 700 s) (1226d63d 650 s -> 634 s) (20e64c1a 1618 s -> 1602 s) (2d633115 329 s -> 310 s) (30a7c2a8 421 s -> 402 s) (35d3d325 1492 s -> 1472 s) (3a340e21 149 s -> 127 s) (7b7aeeb2 517 s -> 497 s) (7c27bfcb 1144 s -> 1123 s) (899b9032 907 s -> 885 s) (953160c4 827 s -> 807 s) (a327ac56 1427 s -> 1411 s) (a491d469 1274 s -> 1258 s) (a7d72fe7 283 s -> 785 s) (b438482d 485 s -> 469 s) (c8faa13c 548 s -> 526 s) (cb4a420d 1525 s -> 1509 s) (ddf077e9 725 s -> 701 s) (e2c34be6 577 s -> 557 s) (eb6aae96 1648 s -> 1630 s) (ec0dbd5d 241 s -> 221 s) 
- Matches with a team's Lord damage not observed (left blank, not zero): 69
- Pit NPCs added from the standard roster (never seen in the replay): 4499 in 1012 matches
- Left out of training: 99

## 1. The honest test

**Beats strength alone (clear: the range excludes 0).** Held-out accuracy (matches held out whole), log loss in brackets (lower is better):

- strength only: all 77% (0.483), 0-5 min 82% (0.402), 5-10 min 79% (0.461), 10-15 min 74% (0.54), 15-end min 70% (0.597), matches lasting 15 min+ 71% (0.585), matches even on strength (gap under 200) 61% (0.663)
- glass box: all 85% (0.347), 0-5 min 85% (0.345), 5-10 min 86% (0.322), 10-15 min 85% (0.357), 15-end min 84% (0.374), matches lasting 15 min+ 81% (0.432), matches even on strength (gap under 200) 77% (0.492)
- glass box without corrections: all 84% (0.354), 0-5 min 84% (0.357), 5-10 min 86% (0.33), 10-15 min 85% (0.361), 15-end min 84% (0.374), matches lasting 15 min+ 80% (0.438), matches even on strength (gap under 200) 76% (0.507)
- black box: all 82% (0.442), 0-5 min 81% (0.436), 5-10 min 83% (0.411), 10-15 min 82% (0.444), 15-end min 80% (0.49), matches lasting 15 min+ 77% (0.551), matches even on strength (gap under 200) 71% (0.635)
- By month played (glass box against strength alone, log loss; matches): 2026-09 0.36 v 0.522 (403); 2026-10 0.345 v 0.48 (341); 2026-11 0.333 v 0.43 (261)
- By strength band (glass box against strength alone, log loss; matches): even (gap under 200) 0.492 v 0.663 (272); moderate (200 to 600) 0.324 v 0.463 (532); uneven (600+) 0.076 v 0.104 (201)
- Gain over strength alone (log loss, resampling whole matches): +0.135 (90% range +0.105 to +0.164).
- Change since batch 17: glass box log loss 0.393 -> 0.347; strength only 0.479 -> 0.483.
- Cap test on spike_killable_diff (held-out log loss, 1005 matches): none 0.3487, 10 points 0.3473, 15 points 0.3478, 20 points 0.3484, 25 points 0.3487; chosen: cap at 10 points.
- Pairs (a pair enters the model only if it is among the 8 strongest on each half of the matches, 523 and 482): lord_guard with morale_certain_diff, lord_damage_diff with morale_certain_diff, lord_hp_gr_diff with morale_certain_diff, aggr_diff with morale_certain_diff.
- Pair test (morale_certain_diff with map_flag_run, map_pit_to_stand, map_bases_apart; morale_total with map_flag_run, map_pit_to_stand, map_bases_apart; held-out log loss, 1005 matches): allowed 0.3487, blocked 0.3487; chosen: allowed (blocking didn't predict unseen matches better).
- Calibration by minute (held-out predictions on 1106 matches; pooled cells joined by straight lines, blended by minute; every win chance below and in the families' prices on the win model goes through it). Predicted -> how often those teams won -> calibrated:
  - 0 to 6 min: 0.6% -> won 1.0% (628 matches) -> 1.0%; 3.4% -> won 2.8% (626 matches) -> 2.8%; 42.4% -> won 42.9% (390 matches) -> 42.9%; 57.6% -> won 57.4% (389 matches) -> 57.4%; 92.7% -> won 90.7% (617 matches) -> 90.7%; 99.4% -> won 99.0% (635 matches) -> 99.0%
  - 6 to 12 min: 0.5% -> won 0.8% (564 matches) -> 0.8%; 3.4% -> won 4.9% (373 matches) -> 4.9%; 42.5% -> won 41.0% (246 matches) -> 41.0%; 57.6% -> won 58.3% (248 matches) -> 58.3%; 92.7% -> won 92.3% (364 matches) -> 92.3%; 99.5% -> won 99.1% (564 matches) -> 99.1%
  - 12 to 18 min: 0.6% -> won 2.7% (295 matches) -> 2.7%; 3.4% -> won 3.5% (234 matches) -> 3.5%; 42.6% -> won 41.4% (142 matches) -> 41.4%; 57.7% -> won 56.8% (151 matches) -> 56.9%; 92.8% -> won 91.1% (226 matches) -> 91.1%; 99.4% -> won 97.1% (298 matches) -> 97.2%
  - 18 to end min: 0.6% -> won 2.0% (280 matches) -> 1.9%; 3.4% -> won 4.8% (191 matches) -> 4.7%; 42.5% -> won 42.3% (102 matches) -> 42.3%; 57.4% -> won 55.4% (105 matches) -> 55.5%; 92.7% -> won 88.2% (181 matches) -> 88.4%; 99.4% -> won 97.9% (282 matches) -> 98.0%

## What changed since the last batch

- Win-model terms that moved most (importance): strength_gap & minute +0.466, dp_worst_diff +0.431, morale_certain_diff +0.377, lord_damage_diff & morale_certain_diff +0.184, footmen_lost_diff -0.173, health_diff +0.137.
- Honest test: glass box 0.393 -> 0.347, strength alone 0.479 -> 0.483 (batch 17 -> 18).

## 2. What it leans on

- **strength_gap & minute** 0.466 (new): own minus enemy strength (blend of the guild fitted rating and the lineup of players who played, strength.py blend; rating points from results before this match; 400 = 10 to 1 odds); the model's baseline TOGETHER WITH match clock in minutes
- **dp_worst_diff** 0.431 (new): own minus enemy: the most death penalty on any one player (negative = the own team's worst player carries more). Proposed 2026-12-02 in the audit, his point: death penalty spread over a team is less harmful than the same on one player. A team 30 to 60 behind on death penalty from minute 10: with one player at 45+ said 38, won 22; spread, said 30, won 29
- **morale_certain_diff** 0.377 (new): own minus enemy morale as it will stand once a boost that cannot be stopped has landed (the holder's morale with the boost's gain in it wherever the other team's flag cannot reach the stand before the boost; otherwise morale as it is). Proposed 2026-12-02 (R-996): a boost certain for 50 s was priced only when it landed (RACK v OG 6:57: 35 points in one 5 s step)
- **knights_diff** 0.307 (was 0.321): own minus enemy pit knights alive
- **lord_damage_diff & morale_certain_diff** 0.184 (new): own minus enemy Lord damage dealt so far (the 28:00 tiebreak; players can't see it); blank when either team's Lord damage wasn't observed TOGETHER WITH own minus enemy morale as it will stand once a boost that cannot be stopped has landed (the holder's morale with the boost's gain in it wherever the other team's flag cannot reach the stand before the boost; otherwise morale as it is). Proposed 2026-12-02 (R-996): a boost certain for 50 s was priced only when it landed (RACK v OG 6:57: 35 points in one 5 s step)
- **lord_dps_enemy** 0.157 (was 0.199): enemy build's measured Lord damage per second
- **lord_dps_own** 0.156 (was 0.2): own build's measured Lord damage per second if all its non-healers were at the Lord
- **archers_diff** 0.14 (was 0.121): own minus enemy pit archers alive
- **health_diff** 0.137 (new): own minus enemy mean health of the living players, in percent of their maximum; blank where a team has nobody alive. Proposed 2026-12-02 from the Opus measurement: with the same numbers alive, the fifth of readings furthest ahead on health wins 4.6 points more than said (+2.9 to +6.3; 982 matches)
- **stand** 0.121 (was 0.18): who holds the flag stand: 1 own, 0 nobody, -1 enemy
- **aggr_diff** 0.116 (new): own minus enemy aggressiveness as gvg.report scores it (R-634: what decides 28:00); blank where Lord damage was not seen. Proposed 2026-12-02 from the blending look: the stand-in reads it and is the one price that adds to the win model
- **monk_dp_diff** 0.112 (new): own minus enemy death penalty on the backline monks, summed (negative = more on the own monks). Proposed 2026-12-02 in the audit, his point ('-45 dp on a monk'): at equal totals a team whose monks carry 15 to 29 more reads -4.7 (-9.5 to +0.7), not clear

## 3. The curves in words

Points = win-chance points added to an otherwise even game at each range of the variable.

- **strength_gap & minute** (interaction): see wp_model.md
- **dp_worst_diff** rises from -20.9 to +21.5 points (-60.0..-52.5: -20.9; -44.5..-30.5: -22.2; -29.5..-15.5: -14.2; -14.5..-0.5: -4.3; 0.5..14.5: +4.6; 15.5..29.5: +13.8; 30.5..45.5: +20.6)
- **morale_certain_diff** rises from -23.9 to +19.1 points (-515.0..-209.5: -23.9; -154.5..-112.5: -12.6; -80.5..-47.5: -8.3; -15.5..-0.5: -0.9; 0.5..24.5: +2.6; 60.5..99.5: +8.2; 140.5..200.5: +15.7)
- **knights_diff** rises from -18.9 to +18.8 points (-2.0..-1.5: -18.9; -1.5..-0.5: -14.2; -0.5..0.5: +0.1; 0.5..1.5: +13.9; 1.5..2.0: +18.8)
- **lord_damage_diff & morale_certain_diff** (interaction): see wp_model.md
- **lord_dps_enemy** falls from +5.0 to -3.6 points (46.1..81.3: +5.0; 84.05..86.25: +2.1; 89.0..91.35: -5.0; 94.75..96.2: +5.0; 96.6..96.95: -1.9; 102.05..106.35: +3.4; 113.55..128.3: -3.1)
- **lord_dps_own** rises from -5.0 to +3.4 points (46.1..81.3: -5.0; 84.05..86.25: -2.5; 89.0..91.35: +5.0; 94.75..96.2: -5.0; 96.6..96.95: +2.0; 102.05..106.35: -3.1; 113.55..128.3: +2.7)
- **archers_diff** rises from -17.2 to +16.5 points (-2.0..-1.5: -17.2; -1.5..-0.5: -6.3; -0.5..0.5: +0.1; 0.5..1.5: +6.2; 1.5..2.0: +16.5)
- **health_diff** rises from -12.1 to +11.4 points (-97.38..-15.62: -12.1; -9.88..-6.63: -2.8; -4.38..-2.63: -1.3; -1.24..-0.01: -0.3; 0.26..1.63: +0.5; 3.37..5.62: +1.5; 8.87..14.51: +4.9)
- **stand** rises from -3.3 to +3.4 points (-1.0..-0.5: -3.3; -0.5..0.5: -0.4; 0.5..1.0: +3.4)

## 4. What the win model may be missing

**Interaction candidates** (a screen: pairs whose combination seems to matter beyond each alone; untested until held-out matches confirm them; switched on in the model from 40 matches):

- strength_gap with morale_certain_diff (screen 0.144)
- strength_gap with dp_worst_diff (screen 0.141)
- morale_certain_diff with dp_worst_diff (screen 0.135)
- knights_diff with dp_worst_diff (screen 0.130)
- knights_diff with morale_certain_diff (screen 0.130)
- morale_certain_diff with monk_dp_diff (screen 0.126)
- dp_worst_diff with monk_dp_diff (screen 0.125)
- morale_certain_diff with aggr_diff (screen 0.124)

**Candidate variables** (proposed variables, tested on unseen matches; log loss, lower is better):

- turtle_diff: 0.347 without, 0.347 with: does not improve yet. own minus enemy share of live players at home (own base or pit). Proposed 2026-11-06 from OG comms ([ohno v One], [ohno v Crew]: 'they are turtling, we have to make a play'); comms_vars.py: teams that turtled 60 s won 3 of 13 times
- no_healer_groups_diff: 0.347 without, 0.347 with: does not improve yet. own minus enemy groups of 2+ with no healer. Proposed 2026-11-06 from OG comms ([ohno v One]: keep a prot and a monk on one side, the Rit and a monk on the other); comms_vars.py: such groups lose players twice as often
- solo_healers_diff: 0.347 without, 0.347 with: does not improve yet. own minus enemy healers with no other own healer within casting range. Proposed 2026-11-06 from OG comms ('solo monk, go on the monk'); Denning: a monk alone has no other monk to support it

**Surprises** (moments where the held-out model was most confident about the team that went on to lose; each points to something the variables don't capture yet):

- DMG v Free (d9e8531e) at 15:15: a model that never saw this match gave Free 2.9%, and Free won. Why it thought so: team strength -46.3, archers_diff -24.4, knights_diff -21.4, strength_gap & minute +15.8, morale_certain_diff +11.0
- One v DUM (db72bb2e) at 0:45: a model that never saw this match gave DUM 1.3%, and DUM won. Why it thought so: team strength -48.9, health_diff +4.7, stand +3.8, fight_half -3.8, lord_dps_own +2.9
- Book v hook (68400b6e) at 22:45: a model that never saw this match gave Book 7.8%, and Book won. Why it thought so: team strength +35.3, morale_certain_diff -28.5, down_diff_s -26.4, strength_gap & minute -25.6, dp_worst_diff -23.2
- hdm v Men (a69674df) at 15:00: a model that never saw this match gave Men 2.7%, and Men won. Why it thought so: morale_certain_diff -24.5, dp_worst_diff -22.5, knights_diff -21.4, spike_killable_diff -10.0, aggr_diff & morale_certain_diff -8.5
- Team v RACK (2966a590) at 14:30: a model that never saw this match gave Team 2.9%, and Team won. Why it thought so: team strength -41.0, dp_worst_diff -17.3, morale_certain_diff -12.4, spike_killable_diff -10.0, strength_gap & minute +8.5
- push v げえええ (59c8737c) at 9:30: a model that never saw this match gave げえええ 1.5%, and げえええ won. Why it thought so: team strength -23.5, knights_diff -19.1, health_diff -12.0, no_res_dead_diff -11.3, strength_gap & minute +10.3

## 5. Denning's rulings seen through the model

Win chance from a model that never saw the match, 20 s before and 60 s after each ruled moment. Contributions are points for an otherwise even game (the curves' scale).

- hdm v HC (28447c4a) 5:01 (split answered), HC: 31.3% 20 s before -> 70.9% 60 s after (+39.6). After: knights_diff -18.6, dp_worst_diff +16.4, morale_certain_diff +8.5, health_diff +6.3
- hdm v HC (28447c4a) 5:01 (split answered), hdm: 67.2% 20 s before -> 28.2% 60 s after (-39.0). After: knights_diff +18.4, dp_worst_diff -16.9, health_diff -8.2, morale_certain_diff -6.3
- hdm v HC (28447c4a) 1:02 (split detection), HC: 35.7% 20 s before -> 49.1% 60 s after (+13.4). After: health_diff +6.3, dp_worst_diff +5.6, team strength -5.4, lord_dps_own -4.5
- hdm v HC (28447c4a) 1:02 (split detection), hdm: 62.4% 20 s before -> 49.3% 60 s after (-13.1). After: health_diff -8.2, dp_worst_diff -5.8, team strength +5.4, lord_dps_enemy +4.0
- hdm v HC (28447c4a) 7:10 (8 monk in base after the pit died), HC: 41.0% 20 s before -> 32.1% 60 s after (-8.9). After: knights_diff -18.6, dp_worst_diff +16.4, archers_diff -10.8, lord_exposed_diff -9.5
- hdm v HC (28447c4a) 7:10 (8 monk in base after the pit died), hdm: 65.2% 20 s before -> 67.8% 60 s after (+2.6). After: knights_diff +18.4, dp_worst_diff -16.9, lord_damage_diff & minute +14.6, aggr_diff & morale_certain_diff -11.9
- hdm v HC (bbef1904) 8:10 (death), HC: 63.6% 20 s before -> 5.4% 60 s after (-58.2). After: monks_alive_diff -16.5, dp_worst_diff -12.9, down_diff_s -12.3, health_diff -10.9
- hdm v HC (bbef1904) 8:10 (death), hdm: 34.5% 20 s before -> 94.7% 60 s after (+60.2). After: monks_alive_diff +21.0, dp_worst_diff +13.3, down_diff_s +11.5, health_diff +10.7
- Men v HC (faec428a) 9:31 (death), HC: 31.3% 20 s before -> 12.7% 60 s after (-18.6). After: dp_worst_diff -16.9, knights_diff -13.8, lord_dps_enemy -5.0, monk_dp_diff -4.3
- Men v HC (faec428a) 9:31 (death), Men: 66.5% 20 s before -> 87.2% 60 s after (+20.7). After: dp_worst_diff +16.4, knights_diff +14.2, lord_dps_own +5.0, monk_dp_diff +4.7

## 6. The deaths model (what the win model reads as "who is winning the fight")

Each player's chance of dying in the next 10 s, from what happened before the moment (time order enforced), tested on matches it never saw. The win model takes enemy minus own expected deaths from it. It explains no decision and gives no advice: why a player died is the execution reading's answer. AUC = how often a moment that led to a death scores above one that didn't (0.5 = guessing, 1 = perfect).

**deaths** (1007 matches, 2117884 moments, 64266 results): adds to the simple baseline (AUC 0.927 against 0.788 for health_pct and damage_taken_3s alone).
- **enemies_near** (enemies within 1,500) rises from -23.7 to +24.3 points (0.0..0.5: -23.7; 0.5..1.5: -13.2; 1.5..2.5: -2.2; 2.5..3.5: +1.5; 3.5..4.5: +5.2; 4.5..5.5: +8.1; 5.5..6.5: +12.3; 6.5..7.5: +17.0; 7.5..8.0: +24.3)
- **strength_gap** (own minus enemy team strength) falls from +13.7 to -13.8 points (-1183.0..-577.5: +13.7; -445.5..-359.5: +8.0; -259.5..-164.5: +5.2; -77.5..3.5: +0.7; 79.5..168.0: -2.5; 262.5..359.5: -4.3; 444.5..577.5: -12.0)
- **allies_near** (allies within 1,500) falls from +19.9 to -7.1 points (0.0..0.5: +19.9; 0.5..1.5: +10.2; 1.5..2.5: +4.3; 2.5..3.5: +0.6; 3.5..4.5: -3.0; 4.5..5.5: -4.5; 5.5..6.5: -5.6; 6.5..7.0: -7.1)
- **health_pct** (current health %) falls from +38.9 to -4.5 points (1.0..46.5: +38.9; 59.5..67.5: +17.6; 73.5..78.5: +7.8; 82.5..85.5: +2.0; 88.5..91.5: -0.5; 93.5..95.5: -3.1; 97.5..99.5: -4.5)
- **local_diff** (allies minus enemies within 2,000) falls from +22.9 to -4.2 points (-8.0..-3.5: +22.9; -2.5..-1.5: +11.8; -0.5..0.5: -5.8; 1.5..2.5: -8.8; 3.5..4.5: +2.2; 5.5..7.0: -4.2)
- **healers_in_range** (own healers alive within cast range (other than the player)) falls from +7.9 to -8.3 points (0.0..0.5: +7.9; 0.5..1.5: +0.2; 1.5..2.5: -5.0; 2.5..3.5: -2.1; 3.5..4.5: -17.0; 4.5..5.0: -8.3)
- **health_ceiling** (maximum health after death penalty, as a share of normal) falls from +18.1 to -5.0 points (0.4..0.69: +18.1; 0.7..0.76: +12.2; 0.84..0.85: +8.7; 0.89..0.94: +5.3; 0.95..0.99: +1.4; 1.06..1.1: -5.0)
- **own_morale** (the player's own morale: negative = death penalty, positive = boost (OG comms: fight the player with 30 DP)) falls from +17.4 to -5.3 points (-60.0..-30.5: +17.4; -29.5..-24.5: +12.2; -15.5..-14.5: +8.4; -11.5..-5.5: +4.8; -4.5..-0.5: +0.8; 5.5..10.0: -5.3)
- **prot_up** (a prot (Guardian, Spirit Bond, Life Sheath, Protective Spirit...) on the player now) falls from +1.8 to -7.5 points (0.0..0.5: +1.8; 0.5..1.0: -7.5)

## The families: each held-out test

The decision tier reads a decision from the plays of every counted match and judges a call by the nearest cases of other matches. A family's test asks: where the advice is clear, did the teams whose call matched it do better than those whose call did not, on matches the advice never saw, in win points over the window, set against the same position, with a 90% range from drawing whole matches again. "better" = the range lies wholly above 0; "worse" = wholly below; "too few to call" = fewer than 30 cases on either side (the call matched the advice, or did not). A reading is a reading, not advice, until its own scenario's test shows a gain. Each line names the situation and the seconds after the decision at which the result is read, says in how many cases the nearest cases favoured one call clearly and which calls those were, and then how the teams that made that call fared against those that made another. The count beside a family's name is every case it read; each test holds the cases of its own scenario at its own second, so the tests' counts are not parts of that count and do not add up to it.

**The run** (commit 9c3300a): 1007 counted matches read and 3 games kept as tests only (read against Denning's marks, in no case and no figure below), 58,362 plays, 0 stopped with an error. The situations Denning graded Classic, which the engine must read as he did (the review key): 323 pass, 0 fail. The known truths (statements about the game Denning approved, which the plays must bear out): 15 hold, 0 fail, 0 not clear, 0 too few to call. The plays against those of the last full run, match by match (its digest): the same.

### Each family's held-out test

Priced by the stand-in (a small model of the position from seven quantities), the one price in use (R-904). The win model's pricing of the families is kept in the code and is to be read again on a big training batch; no run prices them that way until then.

**The flag family (their boost, a flag in hand, their run and our answer, running again)** (10373 cases read in all; 16 tests). A flag in hand is among the cases and has no test: its card is held until more matches are trained

- their boost 30 s away, every case, 90 s on: the advice was clear in 1,044 of 2,508 cases (the advice: run a flag 879; send no flag 165); the team's own call matched it in 723. Where it matched, against where it did not: +3.0 points (90% range +1.0 to +4.9): better.
- their boost 30 s away, without the flag only held at home, 90 s on: the advice was clear in 926 of 2,186 cases (the advice: run a flag 774; send no flag 152); the team's own call matched it in 618. Where it matched, against where it did not: +4.2 points (90% range +2.0 to +6.3): better.
- their boost 30 s away, every case, 180 s on: the advice was clear in 964 of 2,508 cases (the advice: run a flag 798; send no flag 166); the team's own call matched it in 692. Where it matched, against where it did not: +4.5 points (90% range +1.6 to +7.4): better.
- their boost 30 s away, without the flag only held at home, 180 s on: the advice was clear in 865 of 2,186 cases (the advice: run a flag 711; send no flag 154); the team's own call matched it in 605. Where it matched, against where it did not: +5.8 points (90% range +2.5 to +8.9): better.
- their run, our answer read at 15 s, 60 s on: the advice was clear in 1,348 of 3,427 cases (the advice: a runner sent by now 588; no runner yet 478; a double run started by now 282); the team's own call matched it in 463. Where it matched, against where it did not: +0.8 points (90% range -0.5 to +1.9): no clear difference.
- their run, our answer read at 15 s, 90 s on: the advice was clear in 1,229 of 3,427 cases (the advice: a runner sent by now 643; no runner yet 437; a double run started by now 149); the team's own call matched it in 466. Where it matched, against where it did not: +0.7 points (90% range -1.0 to +2.5): no clear difference.
- their run, our answer read at 15 s, 180 s on: the advice was clear in 1,309 of 3,427 cases (the advice: a runner sent by now 824; no runner yet 366; a double run started by now 119); the team's own call matched it in 429. Where it matched, against where it did not: +2.5 points (90% range +0.6 to +4.4): better.
- their run, our answer read at 30 s, 60 s on: the advice was clear in 1,019 of 2,290 cases (the advice: no runner yet 606; a runner sent by now 413); the team's own call matched it in 554. Where it matched, against where it did not: +0.8 points (90% range -0.6 to +2.2): no clear difference.
- their run, our answer read at 30 s, 90 s on: the advice was clear in 942 of 2,290 cases (the advice: no runner yet 519; a runner sent by now 423); the team's own call matched it in 505. Where it matched, against where it did not: -2.0 points (90% range -3.5 to -0.5): worse.
- their run, our answer read at 30 s, 180 s on: the advice was clear in 921 of 2,290 cases (the advice: a runner sent by now 478; no runner yet 443); the team's own call matched it in 451. Where it matched, against where it did not: -1.9 points (90% range -3.8 to -0.1): worse.
- our flag just in, theirs still coming: run again, read 15 s after our cap, 60 s on: the advice was clear in 543 of 1,368 cases (the advice: a double run started by now 241; a runner sent by now 204; no runner yet 98); the team's own call matched it in 174. Where it matched, against where it did not: -3.4 points (90% range -5.8 to -0.7): worse.
- our flag just in, theirs still coming: run again, read 15 s after our cap, 90 s on: the advice was clear in 591 of 1,368 cases (the advice: a double run started by now 340; a runner sent by now 169; no runner yet 82); the team's own call matched it in 225. Where it matched, against where it did not: -2.5 points (90% range -5.0 to -0.2): worse (the minute before the decision already differed, +2.1 points: the teams, not only the call).
- our flag just in, theirs still coming: run again, read 15 s after our cap, 180 s on: the advice was clear in 592 of 1,368 cases (the advice: a double run started by now 319; a runner sent by now 166; no runner yet 107); the team's own call matched it in 224. Where it matched, against where it did not: -0.6 points (90% range -3.6 to +1.9): no clear difference.
- our flag just in, theirs still coming: run again, read 30 s after our cap, 60 s on: the advice was clear in 120 of 500 cases (the advice: no runner yet 88; a runner sent by now 32); the team's own call matched it in 80. Where it matched, against where it did not: -12.6 points (90% range -19.9 to -1.9): worse.
- our flag just in, theirs still coming: run again, read 30 s after our cap, 90 s on: the advice was clear in 110 of 500 cases (the advice: a runner sent by now 71; no runner yet 39); the team's own call matched it in 47. Where it matched, against where it did not: -9.3 points (90% range -17.2 to -1.9): worse.
- our flag just in, theirs still coming: run again, read 30 s after our cap, 180 s on: the advice was clear in 107 of 500 cases (the advice: a runner sent by now 92; no runner yet 15); the team's own call matched it in 31. Where it matched, against where it did not: -16.0 points (90% range -27.0 to -4.5): worse.

**A numbers advantage from kills, a runner away or players on the way** (4575 cases read in all; 12 tests)

- Down on numbers from a runner away or players on the way, 60 s on: the advice was clear in 153 of 552 cases (the advice: stay and fight 117; fall to footmen 36); the team's own call matched it in 91. Where it matched, against where it did not: -3.3 points (90% range -6.7 to -0.2): worse (the minute before the decision already differed, +3.5 points: the teams, not only the call).
- Down on numbers from a runner away or players on the way, 90 s on: the advice was clear in 143 of 552 cases (the advice: stay and fight 75; fall to footmen 68); the team's own call matched it in 65. Where it matched, against where it did not: -1.5 points (90% range -6.1 to +3.2): no clear difference.
- Down on numbers from a runner away or players on the way, 180 s on: the advice was clear in 133 of 552 cases (the advice: fall to footmen 67; stay and fight 66); the team's own call matched it in 59. Where it matched, against where it did not: -3.0 points (90% range -10.9 to +3.6): no clear difference (the minute before the decision already differed, +3.8 points: the teams, not only the call).
- Down on numbers from kills, 60 s on: the advice was clear in 414 of 1,603 cases (the advice: retreat to the pit 226; fall to footmen 132; stay and fight 56); the team's own call matched it in 117. Where it matched, against where it did not: -0.9 points (90% range -3.2 to +1.4): no clear difference.
- Down on numbers from kills, 90 s on: the advice was clear in 358 of 1,603 cases (the advice: retreat to the pit 182; fall to footmen 98; stay and fight 78); the team's own call matched it in 106. Where it matched, against where it did not: -1.8 points (90% range -4.3 to +0.5): no clear difference.
- Down on numbers from kills, 180 s on: the advice was clear in 437 of 1,603 cases (the advice: fall to footmen 243; retreat to the pit 150; stay and fight 44); the team's own call matched it in 130. Where it matched, against where it did not: -1.2 points (90% range -3.9 to +2.1): no clear difference.
- Up on numbers from a runner away or players on the way, 60 s on: the advice was clear in 48 of 441 cases (the advice: push into their base for NPCs 39; stay and kill 9); the team's own call matched it in 8. Where it matched, against where it did not: too few to call.
- Up on numbers from a runner away or players on the way, 90 s on: the advice was clear in 20 of 441 cases (the advice: stay and kill 20); the team's own call matched it in 10. Where it matched, against where it did not: too few to call.
- Up on numbers from a runner away or players on the way, 180 s on: the advice was clear in 28 of 441 cases (the advice: stay and kill 28); the team's own call matched it in 14. Where it matched, against where it did not: too few to call.
- Up on numbers from kills, 60 s on: the advice was clear in 627 of 1,979 cases (the advice: run a flag for a backup 221; stay and kill 173; push into their base for NPCs 152; fall back and reset 81); the team's own call matched it in 216. Where it matched, against where it did not: +3.7 points (90% range +2.1 to +5.0): better.
- Up on numbers from kills, 90 s on: the advice was clear in 505 of 1,979 cases (the advice: run a flag for a backup 177; stay and kill 122; push into their base for NPCs 109; fall back and reset 97); the team's own call matched it in 153. Where it matched, against where it did not: +4.0 points (90% range +1.6 to +6.6): better.
- Up on numbers from kills, 180 s on: the advice was clear in 563 of 1,979 cases (the advice: run a flag for a backup 244; push into their base for NPCs 160; fall back and reset 110; stay and kill 49); the team's own call matched it in 99. Where it matched, against where it did not: +1.2 points (90% range -1.3 to +4.0): no clear difference.

**The answer to a split** (3496 cases read in all; 12 tests)

- A split of one player, 60 s on: the advice was clear in 243 of 1,541 cases (the advice: a defender on his way 115; add one 73; nobody coming 23; one defender, not a monk 19; one defender, a monk 13); the team's own call matched it in 40. Where it matched, against where it did not: +4.4 points (90% range +0.6 to +8.0): better.
- A split of one player, 90 s on: the advice was clear in 161 of 1,541 cases (the advice: a defender on his way 57; add one 51; one defender, not a monk 36; nobody coming 16; one defender, a monk 1); the team's own call matched it in 31. Where it matched, against where it did not: +5.2 points (90% range -2.3 to +11.8): no clear difference.
- A split of one player, 180 s on: the advice was clear in 352 of 1,541 cases (the advice: add one 122; one defender, not a monk 84; a defender on his way 65; nobody coming 56; one defender, a monk 25); the team's own call matched it in 61. Where it matched, against where it did not: -1.4 points (90% range -6.7 to +3.1): no clear difference.
- A split of two players, 60 s on: the advice was clear in 128 of 633 cases (the advice: a defender on his way 75; one defender 45; mirror 8); the team's own call matched it in 24. Where it matched, against where it did not: too few to call.
- A split of two players, 90 s on: the advice was clear in 213 of 633 cases (the advice: one defender 105; mirror 63; a defender on his way 45); the team's own call matched it in 57. Where it matched, against where it did not: +3.7 points (90% range +0.4 to +7.2): better.
- A split of two players, 180 s on: the advice was clear in 187 of 633 cases (the advice: one defender 85; a defender on his way 65; mirror 37); the team's own call matched it in 43. Where it matched, against where it did not: +3.8 points (90% range -3.1 to +9.3): no clear difference (the minute before the decision already differed, +2.7 points: the teams, not only the call).
- A split of three players, 60 s on: the advice was clear in 325 of 606 cases (the advice: one defender 247; fewer than the split 46; mirror 31; add one 1); the team's own call matched it in 57. Where it matched, against where it did not: -2.9 points (90% range -5.7 to -0.3): worse (the minute before the decision already differed, -2.9 points: the teams, not only the call).
- A split of three players, 90 s on: the advice was clear in 259 of 606 cases (the advice: one defender 207; fewer than the split 25; mirror 16; add one 11); the team's own call matched it in 47. Where it matched, against where it did not: -5.2 points (90% range -9.2 to -0.5): worse.
- A split of three players, 180 s on: the advice was clear in 249 of 606 cases (the advice: one defender 188; fewer than the split 48; mirror 12; add one 1); the team's own call matched it in 45. Where it matched, against where it did not: -4.0 points (90% range -8.7 to +0.6): no clear difference (the minute before the decision already differed, -3.5 points: the teams, not only the call).
- A split of four or more, 60 s on: the advice was clear in 192 of 482 cases (the advice: mirror 105; fewer than the split 87); the team's own call matched it in 80. Where it matched, against where it did not: +5.1 points (90% range +1.4 to +8.5): better.
- A split of four or more, 90 s on: the advice was clear in 185 of 482 cases (the advice: fewer than the split 102; mirror 82; one defender 1); the team's own call matched it in 55. Where it matched, against where it did not: +5.0 points (90% range +0.4 to +9.7): better.
- A split of four or more, 180 s on: the advice was clear in 122 of 482 cases (the advice: mirror 65; fewer than the split 50; one defender 7); the team's own call matched it in 38. Where it matched, against where it did not: +7.3 points (90% range -2.5 to +16.3): no clear difference.

**The main fight while a split is out** (3829 cases read in all; 12 tests)

- Up at the main fight, their split in our base, 60 s on: the advice was clear in 481 of 1,402 cases (the advice: push into their base for NPCs 164; collapse on the split 133; pull a defender back to the main fight 80; stay and kill 38; run a flag for a backup 34; fall back and reset 32); the team's own call matched it in 73. Where it matched, against where it did not: -1.1 points (90% range -3.9 to +2.1): no clear difference.
- Up at the main fight, their split in our base, 90 s on: the advice was clear in 428 of 1,402 cases (the advice: collapse on the split 178; push into their base for NPCs 102; pull a defender back to the main fight 77; fall back and reset 32; stay and kill 30; run a flag for a backup 9); the team's own call matched it in 75. Where it matched, against where it did not: +2.1 points (90% range -1.5 to +5.9): no clear difference.
- Up at the main fight, their split in our base, 180 s on: the advice was clear in 415 of 1,402 cases (the advice: fall back and reset 115; collapse on the split 111; push into their base for NPCs 79; pull a defender back to the main fight 78; run a flag for a backup 31; stay and kill 1); the team's own call matched it in 45. Where it matched, against where it did not: -0.4 points (90% range -6.0 to +5.5): no clear difference.
- Down at the main fight, our split out, 60 s on: the advice was clear in 465 of 1,225 cases (the advice: send more on the split 211; bring players back from the split 176; fall to footmen 60; stay and fight 16; retreat to the pit 2); the team's own call matched it in 70. Where it matched, against where it did not: +3.9 points (90% range +0.6 to +6.9): better (the minute before the decision already differed, -2.2 points: the teams, not only the call).
- Down at the main fight, our split out, 90 s on: the advice was clear in 372 of 1,225 cases (the advice: send more on the split 175; fall to footmen 85; stay and fight 64; bring players back from the split 48); the team's own call matched it in 79. Where it matched, against where it did not: +1.3 points (90% range -1.9 to +4.6): no clear difference.
- Down at the main fight, our split out, 180 s on: the advice was clear in 147 of 1,225 cases (the advice: send more on the split 46; stay and fight 42; bring players back from the split 30; fall to footmen 29); the team's own call matched it in 41. Where it matched, against where it did not: -1.3 points (90% range -8.0 to +6.2): no clear difference.
- Down at the main fight, their split in our base, 60 s on: the advice was clear in 242 of 626 cases (the advice: collapse on the split 123; pull a defender back to the main fight 68; fall to footmen 30; stay and fight 21); the team's own call matched it in 64. Where it matched, against where it did not: -2.1 points (90% range -5.1 to +1.3): no clear difference (the minute before the decision already differed, -2.4 points: the teams, not only the call).
- Down at the main fight, their split in our base, 90 s on: the advice was clear in 239 of 626 cases (the advice: collapse on the split 88; fall to footmen 72; pull a defender back to the main fight 67; stay and fight 12); the team's own call matched it in 62. Where it matched, against where it did not: -2.5 points (90% range -6.1 to +0.9): no clear difference.
- Down at the main fight, their split in our base, 180 s on: the advice was clear in 217 of 626 cases (the advice: collapse on the split 102; pull a defender back to the main fight 77; fall to footmen 27; stay and fight 11); the team's own call matched it in 62. Where it matched, against where it did not: -2.4 points (90% range -6.4 to +1.1): no clear difference.
- Up at the main fight, our split out, 60 s on: the advice was clear in 150 of 576 cases (the advice: bring players back from the split 122; stay and kill 28); the team's own call matched it in 39. Where it matched, against where it did not: +0.7 points (90% range -1.8 to +2.9): no clear difference.
- Up at the main fight, our split out, 90 s on: the advice was clear in 177 of 576 cases (the advice: bring players back from the split 109; stay and kill 68); the team's own call matched it in 57. Where it matched, against where it did not: +1.9 points (90% range -2.2 to +5.4): no clear difference.
- Up at the main fight, our split out, 180 s on: the advice was clear in 247 of 576 cases (the advice: bring players back from the split 156; stay and kill 91); the team's own call matched it in 73. Where it matched, against where it did not: +3.9 points (90% range -0.4 to +8.0): no clear difference (the minute before the decision already differed, +2.6 points: the teams, not only the call).

**The opening** (2006 cases read in all; 8 tests)

- at the stand with a flag, no split: hold it 15 s or more, or cap without holding, at 5:00 on the match clock: the advice was clear in 370 of 850 cases (the advice: holds 367; does not hold 3); the team's own call matched it in 105. Where it matched, against where it did not: +5.6 points (90% range +1.6 to +9.8): better.
- at the stand with a flag, no split: hold it 15 s or more, or cap without holding, at 8:00 on the match clock: the advice was clear in 186 of 850 cases (the advice: holds 154; does not hold 32); the team's own call matched it in 71. Where it matched, against where it did not: -5.5 points (90% range -12.3 to +0.3): no clear difference.
- eight at the stand with a flag: hold, or cap without holding, at 5:00 on the match clock: the advice was clear in 155 of 618 cases (the advice: holds 154; does not hold 1); the team's own call matched it in 51. Where it matched, against where it did not: +4.0 points (90% range -4.1 to +11.6): no clear difference.
- eight at the stand with a flag: hold, or cap without holding, at 8:00 on the match clock: the advice was clear in 100 of 618 cases (the advice: holds 64; does not hold 36); the team's own call matched it in 51. Where it matched, against where it did not: +0.5 points (90% range -11.6 to +11.6): no clear difference.
- a first flag brought up, no split: hand it on or keep it, at 5:00 on the match clock: the advice was clear in 291 of 850 cases (the advice: hands it on 199; keeps it 92); the team's own call matched it in 118. Where it matched, against where it did not: -1.2 points (90% range -5.9 to +3.7): no clear difference.
- a first flag brought up, no split: hand it on or keep it, at 8:00 on the match clock: the advice was clear in 275 of 850 cases (the advice: keeps it 190; hands it on 85); the team's own call matched it in 161. Where it matched, against where it did not: -1.2 points (90% range -8.0 to +5.7): no clear difference.
- from the gates: a split, or all eight to the stand, at 5:00 on the match clock: the advice was clear in 166 of 1,475 cases (the advice: eight to the stand 141; a split 25); the team's own call matched it in 108. Where it matched, against where it did not: -1.7 points (90% range -7.8 to +5.6): no clear difference.
- from the gates: a split, or all eight to the stand, at 8:00 on the match clock: the advice was clear in 301 of 1,475 cases (the advice: eight to the stand 171; a split 130); the team's own call matched it in 136. Where it matched, against where it did not: -0.3 points (90% range -5.5 to +5.1): no clear difference.

**In all, on the stand-in: 13 better, 33 no clear difference, 10 worse, 4 too few to call.**

## For Denning

- Candidate variables for the win model waiting on his word: 3 (section 4).
- What waits for more matches (R-867): Claude checks each item's line against this run and brings him the ones that have crossed it, with what the data says.

