# Measurement 6: coverage as the ledger, by what moved the chance (Builder B, 3 December 2026)

Directions: `docs/fable/measurements-1.md`, measurement 6. Batch 18 (Train batch 47206431538), stored data only: no engine change, no trial. Scripts (outside the repository, can be run again): `.claude/discussion/measure-scripts/` `m6_coverage.py` (the ledger by input group), `cov_run.py` (coverage.py as it stands, with the one change below), `m6_terms.py` (the terms behind one step), `m6_print.py`; venv `venv-m6` from `.github/workflows/train-requirements.txt`. Output: `measure-scripts/m6out/`.

## What batch 18's artifacts hold (read from the local download)

- `families`: `plays.json.gz` (1,010 matches, 3 of them tests only; 58,362 plays; `records`; `flag_cost` with each match's deaths, execution by play, attempts, pressure, split targets and holds, and the rest), `section.md`, `truths.json`, `steps.tsv`, logs. No coverage output: coverage.py did not run in batch 18 (no log names it), so its first output is the one below.
- `series`: the win model's held-out chance, 1,007 matches, every 5 s, mirrored (fit key 7ea5e0e63c5d, calibration 970818d5). Prices only, no contributions.
- `prep` (`prep.tgz`): `fits/wp/7ea5e0e63c5d/`: **the ten held-out models, twice** (20 fold files under two training-set keys); `prepared/table`: the win model's table for 1,106 matches (every input at every reading); `prepared/analysis`, `eventlayer`, `pressure`, `rows`; fight state.
- `tables-0` to `tables-5`: tables, rows, pressure and fight state again in parts; `tables-extra` empty. `shard-0` to `-15`: prepared analysis, event layer, pressure, rows. `read-0` to `-15`: the plays file in parts. `famparts-*`, `part-main`, `part-cands`, `part-nodes-deaths`: logs, patches and learning-report parts (their cache archives are empty).
- **Contributions by input are not stored; they were recomputed** from the ten held-out models and the tables (`WPModel` terms, `eval_terms`). Both sets of fold files give back the stored series exactly; on all 1,007 matches the recomputed price matches the series to 0.01 point (the script stops at 0.06, R-460). Part (a) therefore needed no GitHub run.

## coverage.py's output (as it stands)

It stops on batch 18's plays file (R-460): `split_targets` entries carry their time as a pair `[start, end]`, a shape it does not know. Run with one change (such an entry read at its start; it touches only the execution column of the count, not the ledger). 1,010 matches, 1,007 with a series.

| Kind of play | Team-seconds | Share | Plays | With own execution entry | With the other team's |
|---|---|---|---|---|---|
| split | 804,472 | 48.4% | 25,630 | 25,625 | 25,369 |
| flag | 566,813 | 34.1% | 8,884 | 8,271 | 8,318 |
| numbers | 538,197 | 32.4% | 11,118 | 10,128 | 10,116 |
| pinned | 177,416 | 10.7% | 2,656 | 2,288 | 2,450 |
| opening | 127,621 | 7.7% | 2,020 | 1,684 | 1,692 |
| boost | 104,807 | 6.3% | 2,694 | 2,445 | 2,478 |
| base res | 97,648 | 5.9% | 1,998 | 1,914 | 1,838 |
| push flagger / flagger pushed | 55,675 each | 3.4% | 1,570 each | 1,387 / 1,562 | 1,562 / 1,387 |
| lord | 28,846 | 1.7% | 222 | 221 | 221 |

In no play of the team: 14.3% of team-seconds. In no play of either team: 54,164 of 830,720 match seconds (6.5%). Ledger: inside one window 39,548 win points (12.5%), inside more than one 257,686 (81.6%), inside none 18,522 (5.9%). Largest stacks: flag + split 41,288; flag + numbers + split 21,318; two splits 19,018; two flag plays 13,553; numbers + split 12,563; flag + numbers 12,286.

## (a) and (b): the shares, whole and by stage (accounted for / inside a play, another cause / inside none)

1,007 matches, 165,582 steps of 5 s, 315,756 win points of movement (313 a match on average). Steps of 2 points or more: 48,953, holding 258,569 points (82%). A step is inside a play when the play's window (t0 to t1, either team) holds the step's middle (coverage.py's rule). Each step's movement is split by input group (map below); a group's share counts as accounted for when a covering play concerns that group. Ranges: 90%, drawing whole matches again (1,000 draws). Main reading: a pair's change goes to the input of the pair that changed (both changed: half each).

| Stage | Win points | Accounted for | Inside a play, another cause | Clock and strength | Inside none | Of all: undone within 15 s |
|---|---|---|---|---|---|---|
| Whole (1,007 matches) | 315,756 | 68.8% (67.9 to 69.9) | 24.2% (23.5 to 25.0) | 1.1% (1.0 to 1.1) | 5.9% (5.3 to 6.4) | 51.8% (51.4 to 52.2) |
| 0:00 to 5:00 | 110,118 | 69.9% (68.6 to 71.1) | 21.9% (20.9 to 22.9) | 1.1% | 7.1% (6.3 to 8.0) | 52.1% |
| 5:00 to 10:00 | 78,984 | 64.5% (62.8 to 65.9) | 28.0% (26.9 to 29.2) | 1.2% | 6.3% (5.5 to 7.2) | 51.8% |
| 10:00 to 15:00 | 52,555 | 65.4% (63.4 to 67.3) | 28.5% (26.9 to 30.2) | 1.1% | 5.0% (4.2 to 5.9) | 52.3% |
| 15:00 to 20:00 | 36,543 | 69.2% (67.2 to 71.0) | 24.6% (23.2 to 26.1) | 1.3% | 4.9% (3.9 to 6.0) | 52.7% |
| 20:00 to 25:00 | 27,000 | 75.0% (73.0 to 76.9) | 20.5% (19.1 to 22.0) | 0.5% | 4.0% (3.0 to 5.0) | 51.9% |
| 25:00 to the end | 10,555 | 90.2% (88.6 to 91.7) | 8.0% (6.9 to 9.2) | 0.2% | 1.5% (0.7 to 2.5) | 43.0% (40.3 to 45.5) |

The same, other readings (whole): a step inside a play when it touches the window at all: 71.3 / 22.9 / 1.1 / 4.7. Pairs filed to a fixed group (the map's pair list): 68.3 / 24.8 / 1.0 / 5.9. **Narrow map of kinds to groups** (below): 54.4% (53.4 to 55.4) / 38.7% (37.8 to 39.5) / 1.1 / 5.9.

**By group** (share of all movement; then of that group's movement: accounted for, another cause, none; own flicker = the group's own move undone by the same group within 15 s):

| Group | Share of movement | Accounted | Another cause | None | Own flicker (all steps / steps of 2+) |
|---|---|---|---|---|---|
| kills, death penalty, health | 38.1% (37.3 to 38.8) | 77% | 16% | 7% | 43% / 40% |
| the fight | 30.0% (29.6 to 30.5) | 46% | 48% | 7% | 52% / 50% |
| flag and morale | 17.2% (16.7 to 17.6) | 77% | 19% | 5% | 30% / 27% |
| where players stand | 6.7% (6.4 to 7.0) | 91% | 6% | 3% | 27% / 25% |
| the Lord and 28:00 | 4.7% (4.1 to 5.3) | 96% | 4% | 1% | 33% / 32% |
| pit NPCs | 2.2% (2.1 to 2.4) | 94% | 5% | 1% | 4% / 4% |
| clock and strength | 1.2% (1.1 to 1.2) | (no play) | 93% | 7% | 13% / 10% |

With pairs fixed, the Lord group holds 6.5% (5.9 to 7.1) and flag 16.1%: the moves of certain morale through its four pairs with Lord inputs.

**Inside one window only, by kind** (steps, matches, win points; accounted / another cause; groups that moved it):

| Kind | Steps | Matches | Points | Accounted | Another | Groups |
|---|---|---|---|---|---|---|
| flag | 10,396 | 675 | 23,010 | 18% | 81% | kills 43, fight 35, flag 18, where 3 |
| pinned | 5,485 | 463 | 6,241 | 60% | 38% | kills 43, fight 29, flag 10, where 9, Lord 5, NPCs 4 |
| boost | 2,628 | 388 | 4,260 | 25% | 74% | kills 41, fight 28, flag 25, where 3 |
| opening | 1,079 | 133 | 2,839 | 99% | 0% | kills 53, fight 31, flag 14 |
| base res | 1,359 | 337 | 1,982 | 81% | 18% | kills 46, fight 27, flag 15, where 8, Lord 3 |
| numbers | 1,117 | 255 | 1,216 | 81% | 18% | kills 46, fight 29, flag 14, where 6 |

**Groups (each input once; Fable Analysis to check).** Flag and morale: flag_lead, stand, boost_clock, boost_near, carrying_diff_smooth, morale_certain_diff, map_flag_run. Kills, death penalty and health: alive_diff, alive_after_res_diff, down_diff_s, no_res_dead_diff, monks_alive_diff, res_in, health_diff, dp_worst_diff, monk_dp_diff, morale_total (both teams' death penalty), spike_killable_diff. The fight: fight_state, fight_half, monk_energy_diff, monk_energy_low_diff. Pit NPCs: knights_diff, archers_diff, bodyguard_diff, footmen_lost_diff, npcs_late_diff. The Lord and 28:00: lord_damage_diff, lord_health_diff, lord_hp_gr_diff, lord_exposed_diff, lord_dps_own, lord_dps_enemy, lord_reach, lord_guard, aggr_diff, aggr_reach. Where players stand: main_diff_smooth, split_diff_smooth, pit_pressure_diff_smooth. Clock and strength: minute, strength_gap (and the strength term), map_pit_to_stand, map_bases_apart, the four flux inputs, spike_build_own/enemy (constant in a match), and the calibration's change with the minute. **Pairs apart** (main reading: to the input that changed; fixed reading: to the group named): strength_gap & minute (clock); lord_damage_diff & minute, lord_reach & alive_diff, lord_damage_diff & morale_certain_diff, lord_guard & morale_certain_diff, lord_hp_gr_diff & morale_certain_diff, lord_reach & lord_guard, aggr_reach & lord_guard (Lord); alive_diff & res_in, health_diff & alive_diff (kills); monk_energy_diff & fight_state, aggr_diff & morale_certain_diff (fight).

**Map of kinds to groups.** Broad (main): flag, boost: flag. Push flagger, flagger pushed: flag, kills, where. Opening: flag, kills, fight, where. Numbers: kills, fight, where. Base res: kills, fight, where. Split, pinned: where, NPCs, Lord, kills. Lord: Lord, NPCs, kills, where, fight. Narrow: push flagger, flagger pushed: flag, kills; opening: flag, where; base res: kills, fight; split, pinned: where, NPCs, Lord; lord: Lord, NPCs (the rest as broad). Clock and strength is concerned by no kind. The plays carry no link from a death to the fight it happened in, so "accounted" means a covering play concerns the group, not that the event is placed in that play.

## (c) Stacked plays (81.6% of movement; 132,689 steps)

A stacked step is "one group" when one group holds 80% or more of its movement; else "mixed". Of 257,686 stacked points: mixed 197,958 (77%); one group 59,728 (23%), of which that group is concerned by exactly one of the covering kinds 27,699, by several 20,944, by none 11,086.

| Kinds together | Steps | Matches | Points | One group (by one kind / several / none) | Mixed |
|---|---|---|---|---|---|
| flag + split | 18,414 | 636 | 41,288 | 21% (14 / 0 / 7) | 79% |
| flag + numbers + split | 9,463 | 589 | 21,318 | 19% (10 / 9 / 0) | 81% |
| two splits | 8,816 | 655 | 19,018 | 24% (16 / 0 / 9) | 76% |
| two flag plays | 5,383 | 452 | 13,553 | 25% (5 / 0 / 21) | 75% |
| numbers + split | 6,119 | 615 | 12,563 | 21% (8 / 11 / 2) | 79% |
| flag + numbers | 5,545 | 593 | 12,286 | 25% (24 / 0 / 0) | 75% |
| flag + opening | 5,800 | 846 | 8,996 | 39% (37 / 2 / 0) | 61% |
| numbers + pinned + split | 4,500 | 424 | 8,185 | 20% (2 / 17 / 0) | 80% |

## (d) Flicker

Movement of the price undone within 15 s (three steps): 51.8% (51.4 to 52.2) of all movement; 49.5% (49.1 to 50.0) of the movement of steps of 2 points or more. Each group's own move undone by itself within 15 s: 40.6% (40.2 to 40.9) of all; 38.4% (38.0 to 38.8) of steps of 2+. By group in the table above: the fight 52%, kills 43%, Lord 33%, flag 30%, where 27%, clock 13%, NPCs 4%.

## (e) Quiet stretches and the largest items inside none

Stretches inside no play of either team: 2,630, of which 182 last 60 s or more. Of those, 140 (in 100 matches; 11,935 s) hold 5 points or more of movement in sum: 5,381 points (1.7% of all movement).

The 20 largest items inside none (pieces of at most 30 s, as coverage.py cuts them; chance of the team named first):

| Match | Time | Moved | Chance | Groups | Link |
|---|---|---|---|---|---|
| SKT v Team | 0:35 to 1:05 | 79.1 | SKT 79 to 28 | kills 53%, fight 39% | https://gvg.report/report/ca9fff05-75ee-5560-ac55-aaf38e196ff0#map |
| One v ohno | 2:50 to 3:15 | 77.6 | One 69 to 43 | flag 60%, kills 34% | https://gvg.report/report/1036f735-ead5-51d8-a1d5-51011f898559#map |
| BcS v Team | 3:05 to 3:15 | 61.6 | BcS 42 to 63 | kills 46%, flag 43%, fight 11% | https://gvg.report/report/0fb75f74-f5e5-5f52-acb0-1d363b6cbcb1#map |
| DUM v RV | 2:25 to 2:50 | 61.0 | DUM 79 to 41 | kills 65%, fight 18%, flag 15% | https://gvg.report/report/eaf05d44-9eb8-558c-a324-253f43a11041#map |
| cope v One | 9:20 to 9:50 | 59.7 | cope 60 to 53 | kills 55%, fight 25%, flag 20% | https://gvg.report/report/f30bb176-a527-508c-acd5-f289b304ee79#map |
| chic v Team | 2:10 to 2:40 | 58.4 | chic 27 to 60 | kills 61%, fight 31% | https://gvg.report/report/875fcdcf-c9c2-5dc9-aca7-b50b27c17974#map |
| Book v hold | 5:15 to 5:45 | 56.7 | Book 42 to 68 | kills 65%, fight 17%, flag 15% | https://gvg.report/report/5e048e82-5096-54d7-a22b-bba4f491614d#map |
| BcS v Team | 5:30 to 5:45 | 53.0 | BcS 68 to 22 | flag 54%, kills 36% | https://gvg.report/report/0fb75f74-f5e5-5f52-acb0-1d363b6cbcb1#map |
| chic v push | 1:20 to 1:50 | 52.6 | chic 47 to 77 | fight 47%, kills 42% | https://gvg.report/report/39ef76be-daa4-5af8-a2cf-f22ede916ffd#map |
| chic v MBP | 3:50 to 4:15 | 52.6 | chic 33 to 62 | kills 73%, fight 19% | https://gvg.report/report/cfb210c6-5d21-583b-af16-60549f24c666#map |
| 옷옷옷옷 v Men | 15:50 to 16:20 | 52.2 | 옷옷옷옷 46 to 23 | kills 62%, fight 28% | https://gvg.report/report/36a65ac6-e25a-5d66-a8ed-2bf1032f243a#map |
| Men v HH | 7:45 to 8:15 | 50.6 | Men 62 to 63 | kills 68%, fight 27% | https://gvg.report/report/7705f6af-cdaf-58ca-a8e7-aae663f5168d#map |
| Dz v DMG | 0:40 to 0:50 | 49.1 | Dz 65 to 16 | kills 73%, fight 14%, flag 12% | https://gvg.report/report/799ca1a5-3c22-51c7-a654-f3b25368173a#map |
| Men v HH | 10:55 to 11:25 | 47.6 | Men 56 to 44 | kills 56%, flag 32% | https://gvg.report/report/7705f6af-cdaf-58ca-a8e7-aae663f5168d#map |
| Fun v hold | 4:55 to 5:20 | 46.7 | Fun 48 to 31 | kills 77%, fight 11%, flag 11% | https://gvg.report/report/99d9b260-fc3f-5305-af78-06ad28699323#map |
| Team v BcS | 4:30 to 5:00 | 45.9 | Team 44 to 78 | fight 32%, where 22%, kills 18% | https://gvg.report/report/06acd6d9-af4f-5039-a106-ab545218e441#map |
| 옷옷옷옷 v Men | 10:20 to 10:50 | 45.9 | 옷옷옷옷 44 to 26 | kills 66%, fight 26% | https://gvg.report/report/36a65ac6-e25a-5d66-a8ed-2bf1032f243a#map |
| Apes v hook | 2:35 to 3:05 | 45.3 | Apes 43 to 20 | kills 53%, flag 35%, fight 12% | https://gvg.report/report/f73f66ef-3b62-5857-a032-a0db4c574d97#map |
| 옷옷옷옷 v Men | 1:30 to 2:00 | 44.9 | 옷옷옷옷 40 to 28 | kills 45%, fight 39%, flag 14% | https://gvg.report/report/26fe2851-0355-5e98-a698-eed9daf582a9#map |
| 옷옷옷옷 v Men | 9:50 to 10:20 | 44.8 | 옷옷옷옷 34 to 44 | kills 51%, fight 48% | https://gvg.report/report/36a65ac6-e25a-5d66-a8ed-2bf1032f243a#map |

The 10 largest quiet stretches (60 s or more inside no play, 5 points or more in sum):

| Match | Time | Moved | Chance | Groups | Link |
|---|---|---|---|---|---|
| RV v DUM | 2:25 to 4:20 | 163.4 | RV 20 to 39 | kills 62%, fight 31% | https://gvg.report/report/ff36af3a-df6e-5df3-a14f-570897b7df1b#map |
| One v ohno | 1:20 to 3:15 | 152.7 | One 43 to 43 | flag 43%, kills 35%, fight 21% | https://gvg.report/report/1036f735-ead5-51d8-a1d5-51011f898559#map |
| Book v hold | 4:45 to 6:15 | 139.5 | Book 39 to 60 | kills 67%, fight 21%, flag 10% | https://gvg.report/report/5e048e82-5096-54d7-a22b-bba4f491614d#map |
| Men v Team | 0:20 to 1:40 | 120.9 | Men 77 to 51 | kills 68%, fight 26% | https://gvg.report/report/0f3c18b0-3123-5d2d-a09a-1930936ffbc7#map |
| Team v 옷옷옷옷 | 0:20 to 5:00 | 115.2 | Team 17 to 9 | fight 53%, kills 43% | https://gvg.report/report/838de574-f3e9-5399-ab07-fbc323bb1e3f#map |
| cope v One | 9:20 to 10:50 | 108.0 | cope 60 to 62 | kills 58%, fight 25%, flag 17% | https://gvg.report/report/f30bb176-a527-508c-acd5-f289b304ee79#map |
| cope v hold | 0:30 to 3:25 | 105.6 | cope 78 to 57 | fight 62%, kills 37% | https://gvg.report/report/0ab1d6cd-09aa-503b-ad34-cdfc570a52b0#map |
| cope v 옷옷옷옷 | 1:30 to 3:40 | 100.3 | cope 23 to 6 | kills 67%, fight 27% | https://gvg.report/report/ea8fa36e-8b89-53bc-ae15-2c7d8ed262fa#map |
| Apes v hook | 2:05 to 3:20 | 100.2 | Apes 45 to 17 | kills 47%, fight 37%, flag 16% | https://gvg.report/report/f73f66ef-3b62-5857-a032-a0db4c574d97#map |
| MBP v DMG | 1:05 to 2:35 | 94.8 | MBP 38 to 69 | fight 55%, kills 38% | https://gvg.report/report/c63abf8c-fada-5522-a0ee-60a14882b18a#map |

Terms behind two of them (`m6_terms.py`; mirrored log odds): SKT v Team 0:40 to 1:00: fight_state and health_diff move 0.1 to 0.4 each step and back (0.48 to -0.59 between 0:50 and 1:00), then the first deaths at 1:00. One v ohno 2:55 and 3:05: the pairs of morale_certain_diff with lord_hp_gr_diff, lord_guard, aggr_diff and lord_damage_diff move 0.2 to 0.8 each, up then down, at minute 3.

## The test moments, step by step (RACK's and One's chance; kinds of the covering plays; win points by group; where filed)

RACK v OG (https://gvg.report/report/af756cd3-e7c6-5ef2-a156-826ef30ca698#map), 5:40 to 7:10: every step is inside base res, flag, numbers and split (boost from 6:25). 5:55 to 6:00: 57.7 to 68.3 (kills 8.5: lord_reach & alive_diff as RACK's dead return). 6:30: 58.6 to 61.9 (fight 2.4; filed another cause). **6:35 to 6:40: 61.9 to 16.0** (flag 42.7, fight 2.0, kills 1.1: morale_certain_diff -15 to -95 and boost_near -1 to -2, through its pairs with Lord health, Lord guard, aggressiveness and Lord damage; filed accounted, under boost and flag). 6:40 to 6:55: 16.0 to 16.3 in small steps (fight, flag); 6:55 to 7:00: 16.3 to 22.0 (flag 3.2, fight 2.3). 7:05: 21.6 to 23.4 (filed another cause, numbers and split only).

One v Team (https://gvg.report/report/9fb1069f-7f28-563b-a567-81ad4186deaf#map), 22:25 to 23:20: every step to 23:15 is inside numbers and split (no Lord play: batch 18's lord kind is the 28:00 race). 22:25 to 22:55: 94.6 to 96.8, steps of 0 to 1.5. **22:55 to 23:00: 96.8 to 83.6** (Lord 12.5: lord_damage_diff & morale_certain_diff, then lord_health_diff -0.03 to -0.23). 23:00 to 23:05: 83.6 to 66.9 (Lord 15.9: lord_health_diff to -0.53). 23:05 to 23:10: 66.9 to 49.1 (Lord 10.5, where 4.5). 23:10 to 23:15: 49.1 to 4.2 (kills 30.4: alive_diff 0 to -8, monks_alive_diff; Lord 7.5; NPCs 5.2). All filed accounted (split concerns the Lord, numbers concerns kills). 23:15: 4.2 to 5.6, inside none.

## Decided by Builder B (for Fable Analysis to overrule)

Each step's movement is shared among groups by the size of each group's change of the mirrored log odds (gross, so a step is counted once); the calibration's change with the minute goes to clock and strength. A step of no movement is nobody's. Stacked step "one group" at 80%; large step 2 points; flicker = the part of a step taken back within the next three steps (15 s), capped at the step. Quiet stretch: inside no play of either team 60 s or more, with 5 points or more of movement in sum (the net is in the table). Stages by five minutes. Matches: the 1,007 of the series (the plays file's 1,010 less the 3 tests-only games; none without a series).
