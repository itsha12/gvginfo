# Measurement 1: is a swing filed under the play that caused it? (Builder A, 3 December 2026)

Directions: `docs/fable/measurements-1.md`, measurement 1. Batch 18 (Train batch 47206431538), stored data only: no engine change, no trial, no fit.
Scripts (outside the repository): `.claude/discussion/measure-scripts/` `ex.py`, `ex2.py`, `ex3.py` (readings from the stored replays with the
engine's own GameState, Scoreboard, LordState; engine code as at the run's commit 9c3300a3), `mlib.py`, `m1a.py`, `m1b.py`, `m1t.py`.

**What batch 18's artifacts hold** (local, complete): `series`; `prep.tgz` (the win model's table, every input every 5 s, 1,106 matches; prepared
data; **the ten held-out models, twice**: 20 fold files, two keys); `families` (`plays.json.gz`: 58,362 plays with windows, 45,977 decision
records); `famparts-*` (case files; execution by kind of play, not each death); the same in parts (`tables-*`, `shard-*`, `read-*`); `part-*`.
From the replays (not in the artifacts): each Lord's seconds left and help apart, the carrier's time, 45% players' places, res returns, boosts.

**Basis.** The series' 1,007 matches (the counted ones); winner from `data/matches`. A reading every 5 s, each team (every 15 s never falls 0 to
15 s before a res); a band and its mirror are exact opposites. Past the end a move ends at 100 or 0. Ranges: 90%, whole matches drawn
again. Every reading is known at its second (positions, clocks, the table's inputs, the past price): nothing looks ahead.

## (a) Can the price's own next move be foretold?

Mean change of the team's chance (points) over the next 30, 60, 90, 120 s, by band of each reading. 1,007 matches, 333,178 readings.

**1. Net dead players back at the next res, by seconds to it** (own minus enemy; the minus side is the exact mirror; net +1 is within ±0.3 at 60 s in every band)

| band | 30 s | 60 s | 90 s | 120 s | matches (readings) |
|---|---|---|---|---|---|
| 0-15 s, net +2 | +0.6 [+0.2, +1.0] | +0.9 [+0.3, +1.5] | +0.5 [-0.2, +1.1] | +0.2 [-0.4, +0.9] | 520 (1,457) |
| 0-15 s, net +3 | +1.3 [+0.9, +1.6] | +1.3 [+0.9, +1.7] | +0.9 [+0.4, +1.4] | +0.6 [+0.0, +1.2] | 762 (2,468) |
| 15-30 s, net +2 | +0.9 [+0.5, +1.4] | +0.6 [+0.1, +1.2] | +0.6 [-0.1, +1.2] | +0.2 [-0.5, +0.9] | 556 (1,962) |
| 15-30 s, net +3 | +1.0 [+0.6, +1.4] | +0.8 [+0.3, +1.3] | +0.7 [+0.2, +1.2] | +0.4 [-0.2, +0.9] | 795 (3,445) |
| 30-60 s, net +2 | -0.1 [-0.3, +0.2] | +0.7 [+0.4, +1.2] | +0.9 [+0.3, +1.4] | +0.6 [+0.0, +1.2] | 678 (3,467) |
| 30-60 s, net +3 | -0.5 [-0.8, -0.3] | -0.0 [-0.5, +0.5] | -0.1 [-0.6, +0.4] | -0.2 [-0.8, +0.3] | 847 (5,465) |
| 60-120 s, net +2 | -0.4 [-0.7, -0.1] | -0.5 [-1.0, -0.0] | -0.2 [-0.8, +0.4] | -0.1 [-0.8, +0.6] | 794 (3,857) |
| 60-120 s, net +3 | -0.9 [-1.1, -0.6] | -1.7 [-2.1, -1.3] | -1.5 [-2.0, -1.0] | -1.5 [-2.1, -0.9] | 773 (4,018) |

**2. Own Lord with enemy damage dealers at him: seconds left, help, guard** (help later than 30 s left: 30-60 s, 211 readings, ranges ±4 or wider)

| band | 30 s | 60 s | 90 s | 120 s | matches (readings) |
|---|---|---|---|---|---|
| under 15 s, help later, guard dead | -1.5 [-1.9, -1.2] | -1.6 [-2.2, -1.0] | -1.4 [-2.1, -0.7] | -1.4 [-2.1, -0.5] | 850 (4,689) |
| under 15 s, help later, guard alive | -2.2 [-3.4, -1.1] | -1.9 [-3.8, -0.2] | -1.7 [-4.0, +0.3] | -1.6 [-3.8, +0.6] | 293 (1,419) |
| under 15 s, help in time, guard dead | -0.1 [-0.8, +0.6] | -0.4 [-1.4, +0.4] | -0.6 [-1.6, +0.2] | -0.7 [-1.7, +0.2] | 172 (623) |
| 15-30 s, help later, guard dead | -1.4 [-1.9, -0.8] | -2.4 [-3.3, -1.6] | -2.9 [-3.8, -2.0] | -3.0 [-4.0, -2.1] | 538 (2,508) |
| 15-30 s, help later, guard alive | -1.5 [-1.9, -1.1] | -2.2 [-3.0, -1.6] | -2.1 [-3.0, -1.3] | -2.1 [-3.0, -1.3] | 766 (6,272) |
| 15-30 s, help in time, guard dead | -0.8 [-1.1, -0.4] | -1.1 [-1.6, -0.6] | -1.8 [-2.5, -1.2] | -2.3 [-3.2, -1.5] | 353 (3,868) |
| 15-30 s, help in time, guard alive | -0.4 [-0.7, -0.2] | -0.6 [-1.1, -0.2] | -0.9 [-1.5, -0.3] | -0.9 [-1.8, -0.2] | 722 (10,076) |
| 30-60 s, help in time, guard dead | -0.8 [-1.3, -0.3] | -0.5 [-1.3, +0.4] | -0.9 [-1.9, +0.1] | -1.2 [-2.2, -0.3] | 303 (3,413) |
| 30-60 s, help in time, guard alive | -0.4 [-0.7, -0.2] | -0.7 [-1.1, -0.3] | -0.6 [-1.2, -0.0] | -0.5 [-1.3, +0.2] | 807 (11,878) |
| 60-120 s, help in time, guard dead | -0.3 [-0.8, +0.1] | -0.7 [-1.5, -0.0] | -0.7 [-1.5, +0.2] | -0.8 [-1.8, +0.2] | 264 (3,178) |
| 60-120 s, help in time, guard alive | -0.3 [-0.5, -0.1] | -0.4 [-0.7, -0.1] | -0.4 [-0.8, +0.0] | -0.5 [-1.0, +0.1] | 889 (14,481) |

**3. Own flag carried while the other team holds the stand: the carrier's time against their boost**

| band | 30 s | 60 s | 90 s | 120 s | matches (readings) |
|---|---|---|---|---|---|
| short >15 s | +0.1 [-0.2, +0.4] | -0.1 [-0.6, +0.5] | -0.4 [-1.1, +0.4] | -0.8 [-1.6, +0.0] | 363 (1,499) |
| short 0-15 s | +1.3 [+0.8, +1.7] | +1.1 [+0.6, +1.7] | +1.6 [+1.0, +2.2] | +1.2 [+0.5, +2.0] | 498 (2,477) |
| spare 0-15 s | +0.2 [-0.3, +0.6] | +0.3 [-0.3, +0.9] | +0.6 [-0.1, +1.2] | +0.9 [+0.2, +1.6] | 602 (4,246) |
| spare 15-45 s | +0.9 [+0.7, +1.2] | +1.0 [+0.6, +1.4] | +1.0 [+0.6, +1.4] | +1.0 [+0.5, +1.5] | 784 (13,794) |
| spare 45+ s | +1.4 [+1.3, +1.5] | +1.5 [+1.3, +1.7] | +1.4 [+1.1, +1.6] | +1.5 [+1.3, +1.7] | 912 (44,406) |

**4 to 7** (4, 6, 7: the other side of each is the mirror; the middle band of each is 0.0)

| band | 30 s | 60 s | 90 s | 120 s | matches (readings) |
|---|---|---|---|---|---|
| 4. energy gap, own minus enemy: <=-20 | +1.3 [+1.0, +1.5] | +1.5 [+1.0, +1.9] | +1.3 [+0.8, +1.8] | +1.3 [+0.6, +1.8] | 868 (10,570) |
| 4. energy gap, own minus enemy: -20..-10 | +0.9 [+0.8, +1.1] | +1.3 [+1.1, +1.5] | +1.3 [+1.0, +1.6] | +1.2 [+0.8, +1.6] | 1001 (40,173) |
| 4. energy gap, own minus enemy: -10..-3 | +0.2 [+0.1, +0.3] | +0.3 [+0.1, +0.4] | +0.3 [+0.1, +0.5] | +0.3 [+0.1, +0.5] | 1004 (65,593) |
| 5. own living at 45%+ DP in the enemy base or pit: 1 | -0.1 [-1.0, +0.9] | +0.1 [-1.5, +1.8] | +0.2 [-1.7, +2.3] | +0.7 [-1.6, +3.1] | 135 (1,669) |
| 5. own living at 45%+ DP in the enemy base or pit: 2+ | +4.4 [-0.4, +10.6] | +7.3 [+0.1, +16.5] | +10.4 [+1.0, +23.0] | +12.6 [+2.4, +26.3] | 30 (235) |
| 6. fight state (enemy minus own expected deaths): <=-1 | -0.5 [-0.8, -0.3] | -0.8 [-1.1, -0.5] | -0.9 [-1.2, -0.6] | -1.1 [-1.5, -0.8] | 866 (5,498) |
| 6. fight state (enemy minus own expected deaths): -1..-0.4 | -0.0 [-0.2, +0.1] | +0.1 [-0.1, +0.3] | -0.0 [-0.3, +0.2] | -0.2 [-0.5, +0.2] | 1004 (15,175) |
| 6. fight state (enemy minus own expected deaths): -0.4..-0.1 | +0.0 [-0.1, +0.1] | +0.3 [+0.1, +0.4] | +0.3 [+0.1, +0.5] | +0.2 [-0.1, +0.5] | 1007 (39,976) |
| 7. the price's own move, last 30 s: <=-20 | +2.1 [+1.5, +2.7] | +3.8 [+3.1, +4.6] | +4.6 [+3.8, +5.5] | +4.4 [+3.5, +5.3] | 485 (5,617) |
| 7. the price's own move, last 30 s: -20..-10 | +1.8 [+1.5, +2.0] | +2.5 [+2.2, +2.8] | +2.7 [+2.4, +3.1] | +2.8 [+2.4, +3.1] | 678 (15,616) |
| 7. the price's own move, last 30 s: -10..-5 | +1.1 [+1.0, +1.3] | +1.6 [+1.4, +1.7] | +1.6 [+1.4, +1.8] | +1.6 [+1.4, +1.8] | 792 (25,598) |

**The joint fit** (all seven readings as bands, additive, ridge; fitted on nine groups, tested on the tenth, `cache.FOLDS` hashing): share of
the variance of the 60 s move foretold on unseen matches **2.19% [1.83, 2.52]**, 1,007 matches. Each reading's own part (the share lost
without it): price's own move (7) +1.15; energy gap (4) +0.40; flag carrier (3) +0.23; Lord (2) +0.16; res (1) +0.14; fight state (6) +0.04;
45% in the enemy base (5) -0.02.

## (b) The step at the event, and where it is filed

Step = the chance of the team the event favours, 5 s after less 5 s before (for a Lord death: from 30 s before to the end). Filed: the play
windows (`plays.json.gz` t0..t1, either team) that overlap the 10 s round the event (the last 30 s for a Lord). "The play they died in" =
a play whose window holds the death of a player who comes back at that res. A flag play = flag, boost, opening, push flagger, flagger pushed.
A Lord play = split, lord, pinned (held in). Win points a match = the sum of |step| over the 1,007 matches, divided by 1,007.

| Event | Filed under | Events (matches) | Mean step | Win points a match |
|---|---|---|---|---|
| Base res (net 1+ back) | the play they died in | 2,415 (895) | +1.6 [+1.4, +1.8] | 7.58 [6.85, 8.37] |
| | a base res play only | 372 (295) | +1.0 [+0.5, +1.5] | 1.02 [0.83, 1.20] |
| | another play | 329 (251) | +0.9 [+0.5, +1.3] | 0.89 [0.75, 1.03] |
| | none | 36 (35) | +0.3 [-1.2, +1.8] | 0.11 [0.06, 0.17] |
| Boost lands (holder's chance) | a flag play | 1,972 (756) | -1.0 [-1.1, -0.8] | 5.18 [4.66, 5.70] |
| | another play | 869 (513) | -0.5 [-0.7, -0.3] | 1.41 [1.18, 1.67] |
| | none | 42 (41) | +0.1 [-0.4, +0.7] | 0.03 [0.01, 0.06] |
| Lord dies (killers, last 30 s) | a split, Lord or held-in play | 810 (808) | +2.6 [+2.0, +3.2] | 2.72 [2.28, 3.21] |
| | another play | 104 (104) | +1.1 [+0.3, +1.9] | 0.14 [0.06, 0.24] |
| | none | 18 (18) | too few | 0.03 [0.00, 0.09] |

Base res by net back: 1+ +1.5 [+1.3, +1.7] (945 m); 2+ +2.1 [+1.8, +2.4] (825 m); 3+ +2.7 [+2.4, +3.1] (635 m). Misfiled (another kind or
none), win points a match: base res 2.02, boost 1.44, Lord 0.17. The holder's chance falls about a point when its boost lands.

## (c) The price of leaving late (pushes on a Lord)

A push: enemy damage dealers at a Lord on consecutive seconds (gaps to 10 s merged), 10 s or longer: 4,581 in 988 matches. A defender
who went home: away at the push's start, reaches the Lord's area before it ends. He set off at the start of his steady approach. Spare =
the Lord's seconds left then (`features._lord_kill_s`) less the first defender's measured run. Lord dies = during the push or 60 s after.

| When the defenders set off | Pushes (matches) | Lord dies, % | Chance at setting off | 60 s on | Change |
|---|---|---|---|---|---|
| before the push reached him | 2,237 (777) | 20 [18, 21] | 36.0 [34.4, 37.6] | 35.6 [33.9, 37.2] | -0.5 [-0.9, -0.1] |
| spare 40 s or more | 598 (376) | 17 [15, 19] | 36.3 [33.5, 39.0] | 35.7 [32.8, 38.5] | -0.6 [-1.3, -0.0] |
| spare 20 to 40 s | 236 (182) | 25 [20, 30] | 26.1 [22.6, 29.8] | 25.8 [22.0, 29.7] | -0.3 [-1.7, +0.9] |
| spare 0 to 20 s | 192 (170) | 38 [32, 44] | 26.1 [21.6, 30.7] | 24.9 [20.4, 29.8] | -1.1 [-2.7, +0.4] |
| spare -20 to 0 s | 42 (40) | 33 [21, 46] | 29.9 [21.6, 38.8] | 24.7 [16.3, 33.4] | -5.2 [-10.4, -1.0] |
| nobody went home (spare under -20 s: 5 pushes, too few) | 1,271 (602) | 17 [15, 19] | 37.1 [35.1, 39.2] | 37.1 [34.9, 39.1] | +0.0 [-0.6, +0.5] |

## (d) The ceiling: the price 30 to 120 s later used as the forecast now

| Stage (matches, readings) | Price now | +30 s (gain) | +60 s (gain) | +90 s (gain) | +120 s (gain) |
|---|---|---|---|---|---|
| whole (1,007, 333,178) | 0.341 | 0.327 (0.014 [0.013, 0.015]) | 0.314 (0.028 [0.026, 0.030]) | 0.300 (0.041 [0.038, 0.044]) | 0.288 (0.053 [0.049, 0.057]) |
| 0 to 7 min (1,007, 158,578) | 0.338 | 0.326 (0.012 [0.010, 0.014]) | 0.313 (0.024 [0.021, 0.028]) | 0.302 (0.036 [0.031, 0.041]) | 0.290 (0.047 [0.040, 0.054]) |
| 7 to 14 (764, 94,074) | 0.333 | 0.322 (0.011 [0.009, 0.014]) | 0.312 (0.021 [0.016, 0.027]) | 0.302 (0.031 [0.024, 0.039]) | 0.293 (0.040 [0.031, 0.050]) |
| 14 to 21 (402, 52,730) | 0.368 | 0.355 (0.013 [0.009, 0.017]) | 0.343 (0.025 [0.019, 0.033]) | 0.331 (0.037 [0.028, 0.048]) | 0.319 (0.048 [0.037, 0.063]) |
| 21 on (243, 27,796) | 0.340 | 0.302 (0.038 [0.032, 0.044]) | 0.265 (0.075 [0.063, 0.088]) | 0.232 (0.108 [0.091, 0.129]) | 0.199 (0.141 [0.119, 0.168]) |

Log loss of the result (lower is better); gain = the price now less the later price as forecast, with its range.

## The test moments (chance of the team named, every 5 s; the readings of (a) at the key seconds)

| Moment | Rows of time and chance | Readings |
|---|---|---|
| RACK v OG, RACK | 5:45 56, 5:50 60, 5:55 58, 6:00 68, 6:10 65, 6:20 63, 6:30 59, 6:35 62, **6:40 16**, 6:50 19, 7:00 22 | 6:35 OG's boost 23 s off, RACK's flag 19 s ("spare 0-15"); 6:40 boost 18, flag 21 ("short 0-15", band mean +1.1 at 60 s) |
| Book v Fun, Fun | 1:50 98, 1:55 98, **2:00 73**, 2:05 52, 2:10 29, 2:15 22, 2:20 14 | 1:50 Fun's Lord: 4 at him, 19.7 s left, help 22.3, guard dead (reading 2's worst band, -2.4); net -3 back at the res in 10 s (-1.3) |
| MBP v Dz, Dz | 5:10 19, 5:15 32, 5:30 36, 5:45 38, 5:55 32, **6:00 42**, 6:05 52, 6:10 57 | net +4 back from 5:15 (res in 45 s: band -0.0; in 15: +0.8; in 5: +1.3) |
| cope v Fun, cope | 1:05 13, 1:20 23, 1:40 27, 1:45 35 (cope caps), 1:55 38, **2:00 52**, 2:05 56 | net +5 back from 1:00 (res in 60 to 5 s: bands -0.0 to +1.3) |
| One v Team, One | 22:30 96, 22:40 96, 22:55 97, **23:00 84**, 23:05 67, 23:10 49, 23:15 4 | One's Lord 22:40 2 at him, 44 s left, help 15 (in time); 22:55 3, 29 s, 17 (in time); "help later" only from 23:05 (10.5 s, 24.5) |
| Dz v hook, Dz | 8:15 95, 8:30 96, 8:45 97, 8:55 97, 9:00 95, **9:05 50** | Dz's Lord, guard dead: 8:15 1 at him, 88 s left, help 31; 8:45 2, 35 s, 18; 8:55 2, 24 s, 14: always "help in time" |

## Five fresh moments: the five largest misfiled steps of (b)

| Match | Look at | Step | Filed under | Link |
|---|---|---|---|---|
| Book v hook | 23:05 to 23:40 (hook's Lord dies 23:35) | Book 7 to 47 in 30 s, 96 after | flag, numbers (no split, Lord or held-in window) | https://gvg.report/report/68400b6e-739a-59f6-aaa0-002a5c87cbd1#map |
| BcS v Apes | 25:40 to 26:10 (BcS's boost lands 26:04, cap 20:04) | BcS 58 to 81 at the boost, 98 at 26:09 | numbers, pinned, split | https://gvg.report/report/37c85b7e-85d0-5da5-aba5-fa3ce7d79be8#map |
| 戦戦戦戦 v DUM | 23:30 to 24:10 (the 24:00 res, one of DUM back) | DUM 17 to 54 | a base res play only | https://gvg.report/report/8a2a19fe-35d3-5ea2-aa13-1b987fec2bee#map |
| cope v Team | 14:08 to 14:43 (cope's Lord dies 14:38) | Team 48 to 82 at 14:13, 97 after | boost, numbers | https://gvg.report/report/427c825b-7e7f-54f4-aba9-7de41c9fcbaf#map |
| Team v hook | 25:40 to 26:10 (the 26:00 res, eight of hook back) | hook 6 to 34, 51 at 26:10 | a base res play only | https://gvg.report/report/90810e04-6855-5045-a7f4-d32f47815ade#map |
