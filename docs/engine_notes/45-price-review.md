# 45. The price review (R-946, R-963, R-964): the logic pass, the checks of both prices, the audit, the candidates

State on 2 December 2026: he took the wide set (R-981); the switch is built on `price-switch`; its trial (46921147583) is read: no play moves; the fit of record waits on round 2's second-runner fix ("The trial of the switch", near the end). Stored data only: no play moved. Engine files changed on `reading-price`: `model.py`, `features.py`,
`cache.py` (the win model's table gains eighteen columns; nothing a play is built from). Read with DEFINITIONS, "Similar cases" (the price).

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
- `python3 features.py blind-cover`: the blind spots' inputs against the raw record on the development set (R-707; "The blind spots").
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
- The fix, not built (R-969: with round 2's Phase B): a cap with no player is given to the one team with a carrier at the stand; where
  both or neither stand there, to the team that takes the boost 120 s on or holds the stand at the next named cap; a cap that still has no
  team stops the run (R-460). Plays move in up to 76 matches (their opening flag plays and whatever reads the stand after them).

## The audit (2 December): every input against the data and his model of the game
His words: "I feel like there are probably other fixes to the win model that have to happen." Every input's readings were set against how
often the team won (the win model's held-out chance, mirrored; 1,009 matches; gap = won less said, 90% range), whole and by stage, then
again in even games (strength gap under 100) to tell a fault of the input from a fault of strength. Four checks are added to `checks`
("The stronger team behind on the field", "The tiebreak in the last minute", "A boost coming, by what it adds", "A team held in its base").

**Faults found, largest first**
1. **Strength keeps its full weight when the field says otherwise** (both prices). The chance is strength plus the field, added. A team 100+
   stronger and behind on two or more of players alive, knights, archers, morale and the stand: said 52.8, won 44.1 in minutes 0 to 10
   (gap -8.8, -14.7 to -4.2; 310 matches); said 40.2, won 23.0 in 10 to 20 (-17.2; 132); said 37.3, won 17.5 from 20 (-19.8, -27.1 to
   -11.9; 62). The stand-in: -9.1, -13.0, -10.8. Level on the field the stronger team is priced right (+2.1). In even games a lead on the
   field is priced right at every stage (but a fight being won early, +4.7, and fault 2), so the "too kind to the stronger team from minute 10", the "too kind to the side losing a fight late"
   and the late gaps on players alive (+7 to +9), time down (+8) and a Lord damage lead by the weaker team (+18) are this one fault.
   Men v Crew 51683de9, 12:25 to 24:50: Men (505 stronger) 170 morale behind with the stand lost, said 54% on average, lost.
   Candidates: `strength with the clock` (the pair strength gap and minute), `strength with the field` (strength gap with morale, players
   alive, knights, the stand, the fight state). The strength gap gets no curve of its own: its level at 0:00 stays the constant part. His word: yes (R-972).
2. **The tiebreak in the last minute** (both prices). A Lord damage lead of 1,000+ from 27:00, strength gap under 250: said 80.5, won 97.6
   (+17.1, +11.6 to +22.2; 60 matches); with fewer players alive said 58.8, won 92.4 (+33.6; 20). 24:00 to 27:00 is not shown (+5.6, +8.2).
   Nothing tells the model the match ends: players alive and the fight count at 27:30 as at minute 10. hdm v HC 524ee2e7, 27:00: hdm 7,973
   ahead on Lord damage and three players down, said 31%, won. Candidate `the tiebreak's clock`: `lord_catchup`, the lead over the seconds left.
3. **The monks' energy is missing** (R-946's list). All monks alive on both sides, own mean energy less the enemy's (energy.py's scale): 20+
   behind -8.7 (-11.8 to -5.6; 644 matches), 10 to 20 behind -3.6, 10 to 20 ahead +3.6, 20+ ahead +8.5, in every stage; with the fight level
   +-4.5 (+1.7 to +7.5). In even games +-2.5, not clear (131 matches): part of it is strength. hdm v Men 368cb5d2, 14:45 to 15:45: hdm's
   monks at 36 against Men's 59, said 45%, lost. Candidate `the monks' energy`: `monk_energy_diff`, with the fight state.
4. **A boost coming, by what it adds** (R-966). Own boost 0 to 30 s away: +3.5 (+2.3 to +4.8) where the team's morale is under 40 of 80,
   +2.1 at 40 to 79, +1.3 on a full boost (not clear). Whether the enemy carries a flag makes no difference (+2.0 against +2.6): his word
   that no rule for a "safe" boost is wanted holds. hdm v Men 0f1fd794, 5:25 to 5:55: flat, then +10.5 at the tick. Candidate `the boost's
   gain`: `boost_gain`, what the next boost adds to its holder (10 a player to a most of +10), with the boost clock.
5. **A team held in its base** (W5 "position and territory"; `turtle_diff`, a candidate since 6 November, never moved in): 60 points more
   of the team at home than of the enemy: said 13.0, won 10.5 (-2.5, -3.7 to -1.2; 931 matches); from minute 20 -6.7 (-10.3 to -3.1). hold v
   MBP 11697e16, 22:00 to 27:40: said 33% on average, lost. Candidate `held in its base`; `fight in a base` reads the same ground the other way.
6. **The counts of who stands where flicker.** One reading's swing and back: the main groups' difference 11,784 times (the chance moves 1.9
   on average, 5.2 at the 90th percentile), players on a split 5,827, flag carriers 4,471, players in a pit 3,382; the fight state's 735 are
   the least of it. Crew v Men 51683de9, 6:10: Crew's main group reads +5, +2, +5 and Crew's chance 49, 42, 49. Candidate `counts
   smoothed`: each as the middle of its last three readings.
7. **Step curves.** Every curve has 16 steps, and morale's step at +19.5 is 8.6 points wide (Men v HC 3:00, -28 at HC's boost across two
   steps). Candidate `finer curves` (32 steps); `morale in two` bears on it too.
8. **Players in a full pit** (W5 "an intact pit kills attackers"): 3+ in the enemy's pit with both its knights alive, minutes 10 to 20:
   -4.6 (-9.3 to -0.1; 258 matches); not shown early or late. OG v cope 84586253, 11:05 to 19:45: said 67%, lost. Candidate `a full pit`.

9. **Death penalty on one player** (his point, 2 December: "-45 dp spread across a team is generally thought of as less detrimental than
   -45dp on a monk"; morale is summed over the team). A team 30 to 60 behind on death penalty from minute 10: with one player at 45+ said
   38.1, won 22.4 (-15.7, -24.2 to -8.0; 33 matches); with nobody past 30, -1.2. A player at 60 (out of the base res) and none of the enemy's:
   -2.6 (-4.9 to -0.6). On the monks at equal totals (15 to 29 more on ours): -4.7 (-9.5 to +0.7; 345 matches), his way, not clear.
   Candidate `death penalty by player`: `dp_worst_diff` (the most on any one player) and `monk_dp_diff` (the backline monks' sum).

**Asked by him on 2 December, and where each stands**
- NPCs at minute 2 as at minute 20: one curve for every minute today; `NPCs by the clock` built. Splits: `split_diff` is in the model and
  priced within a point. Positioning: `fight in a base` (with the base res clock) and `held in its base` built.
- Each hall's own mechanic (the Meditation obelisk, the gate lock on Frozen and Weeping, levers, the trebuchet, the catapult, the vine seed):
  not in the model and no reading of them exists yet (round 2's 3.8; the obelisk's cap waits on his answer). A candidate once each is read.
- Res skills left, the flag dropped or in transit, conditions and hexes, the midline's energy and energy denial, the hall and the starting
  side, momentum: not built; `opus-unpriced` measures each against the win model first. Morale is already capped by player (+10, -60) before
  it is summed. Footmen are in as footmen lost (alive reads backwards: an untouched footman is not in a replay). A leaver, the home guild: dropped by him.

**From the Opus measurement of what the win model does not price** (`docs/opus/unpriced-actions.md`, branch `claude/opus-unpriced-1338c1`;
like readings by stage, price band, fight and start strength)
- Its largest, the weaker team still level from minute 10 (+12.2, +6.7 to +17.4; 236 matches), is fault 1 from the other side. Its main fight in
  the enemy's base (+1.9), in the own base (-2.1) and by the own res shrine (-1.8) are `fight in a base`; pit NPCs priced too low in the first
  ten minutes (archers +2.3, knights +1.3) are `NPCs by the clock`.
- Candidates built from it: `a health lead` (`health_diff`, the living players' mean health, with players alive: +4.6, +2.9 to +6.3, at the
  same numbers alive); `a carrier near the stand` (`carrier_near_diff`: +1.1, the price late by 0.6); the lowest monk's energy
  (`monk_energy_low_diff`, in `the monks' energy`).
- Not built: hexes on the enemy monks (+3.5), enchantments up (+2.6), a monk knocked down (+1.7) or interrupted (+1.1): each is read from a
  gvg.report field that is first to be checked against the raw record (R-707). The health lead by hall (+11 on Meditation, Jade and Nomad's,
  none on Imperial and Weeping Stone): after the run says what the health lead is worth. Meditation's Fireballs (+9.2 from +0.2, 65 matches)
  and Druid's vine seed (-3.7, 98 matches): weak, and neither is read by the engine yet; the vine seed is left off at his word (R-971).
- It finds death penalty on a monk not clear (-1.6, -3.2 to +0.2) and one player at 45+ no different at equal totals (0.0); fault 9's clear
  slice is 33 matches of a team already 30 to 60 behind. `death penalty by player` stays for the run to say; it is the weakest of the nine.

**Tested and not a fault** (no candidate, or a cheap one for the record)
- A dead monk against any other dead player (R-965): one down and he is a monk -1.8 (-4.1 to +0.3), not a monk -0.3. Not shown; `a dead
  monk` (`monks_alive_diff`) is built so the run can say.
- The flag lead, the stand, a flag in hand, players on a split, the main groups' numbers: every band within about a point, none clear.
- Knights, archers, the Bodyguard, the Lord exposed: +1 to +3 for the team ahead, not clear; by the clock not shown (R-968). `NPCs by the
  clock` (the pairs with minute) is built so the run can say.
- Players dead and the seconds to their return: right in even games at every stage; the late gaps are fault 1.
- The start level, the morale difference, a team with no healer in a group, a monk alone: no clear gap.

**Not built, and why**
- The calibration's last band runs from 18:00 to the end; said 50 to 60 at 24 to 28 wins 64. To split at 24:00 if the gap stays after fault 1.
- A split standing in a base (R-946's list): `split_diff` and `pit_pressure_diff` price it within a point; `fight_base` reads the main groups.
- The res skills left to a team (R-965): no record of them is kept; a boost recharges a Resurrection Signet, which `boost_gain` does not read.

## The candidates (built, not fitted)
Eighteen columns in every table (`features.PRICE_CANDIDATES`, kept apart from the learning report's one-at-a-time candidates) and twenty-two
variants (`model.VARIANTS`), each in the place of the input it replaces, its corrections and chosen pairs carried over. The first five:
1. `as it is`: the win model fitted the same way, the line the others are set against. `rows after 28:00 cut`: its rows from 28:00 left
   out of training (the replay runs on with a whole team read as dead).
2. `morale in two` (R-966): `dp_diff` and `boost_diff` in the place of `morale_diff` (at every reading the two add to it).
3. `usual time down` (R-965): `down_usual_diff_s` in the place of `down_diff_s`. Measured on 1,012 matches: a dead player with a living
   teammate within casting range is usually down 69 s with 110 s to the base res, 56 s with 70, 37 s with 40; with nobody near, 105, 69 and
   42 s. The res skills left to his team are not read (no record of them is kept): to add if this candidate helps.
4. `fight state smoothed`: the middle of the fight state's last three readings (no one-reading swing passes).
5. `fight in a base` (R-946's list): `fight_base` (+1 own main group in the enemy's home, -1 the enemy's in ours) with the pairs
   `fight_base` and `res_in`, `fight_base` and `fight_state`. Men v HC from 26:10 reads +1 for Men.
6. `the first five together`. The mirrored reading of every candidate comes from `checks` with no fit.

The audit's (each against the fault of the same number above): `strength with the clock` and `strength with the field` (1; `strength` in a
variant lets the strength gap into the pairs named and gives it no curve), `the tiebreak's clock` (2; `lord_catchup`, with players alive),
`the monks' energy` (3; `monk_energy_diff`, blank where a team has no monk alive), `the boost's gain` (4; `boost_gain`), `held in its base`
(5; `turtle_diff`), `counts smoothed` (6; four `_smooth` columns made in `features.table` from the rows before), `finer curves` (7; the
fit's `max_bins` 32), `a full pit` (8), `NPCs by the clock` (knights, archers and the Bodyguard each with minute: his point that an NPC taken at
minute 2 is priced as one taken at minute 20; by stage the team a knight up is +3.4, +1.3, +5.8 and two up +1.4, +1.9, +3.8, the last clear), `a dead monk` (`monks_alive_diff`), `death penalty by player` (9), and `all together` (every input and pair
of the first five and of the audit, rows after 28:00 cut; not the finer curves).
- Tested here, as code only: the new columns on Men v HC (each mirrors at every reading) and on the 102 stored matches outside the 1,009
  (none fails, all have energy); `checks` on the stored tables (the four new checks; every earlier figure the same to the decimal); the whole
  path on 60 and 80 matches with the stored tables for the variants that need no new column (as it is, the two of strength, held in its
  base, a full pit, NPCs by the clock). No result is read from those.
- To run them (a checkpoint, GitHub): the prepare job of a Train batch on `reading-price` (the tables are built again: the measurement
  key changed), then `model.py candidates /tmp/cand --price "the stand-in=<the series on winmodel-series>"`. 220 fits (22 variants, 10
  groups each), where the first list was 70: `--only "<name>,<name>"` runs a part. It needs a workflow (the Background lane's).
- What the run is read for: each candidate's held-out log loss against `as it is` and the stand-in, and whether its own check is mended
  (the four new checks beside the twelve). Kept: what beats `as it is` clear of nought, or mends its check without losing; then one fit of
  the kept ones together.

## The candidates' run (run 46780326317, 2 December; 47 of 47 jobs; artifact `price-candidates`)
All 22 fitted without each of the 10 groups, read mirrored, on the same 111,246 readings of 1,009 matches. The run's table sets each
against the stand-in only; the gain over `as it is` was read from the artifact's series the same way (the same readings, matches drawn
again 400 times; a scratch script, no fit). Log loss, lower is better; gains with their 90% range.

| Candidate (mirrored) | Log loss | Over the stand-in | Over `as it is` | By stage, where clear | Its own check |
|---|---|---|---|---|---|
| The stand-in | 0.3604 | | -0.0122 | | |
| As it is | 0.3481 | +0.0122 (+0.0026 to +0.0212) | | | |
| Death penalty by player | 0.3462 | +0.0142 | +0.0020 (-0.0005 to +0.0048) | Better at 5 to 10 min | Jumps fewer (5.2% of steps for 5.8%); a quick res taken back 0.9 for 1.3; a boost's step falls to +3.4 |
| A health lead | 0.3465 | +0.0139 | +0.0017 (-0.0001 to +0.0035) | Better at 0 to 5 | A fight being lost -1.4 for -2.0; jumps more (7.0%) |
| The monks' energy | 0.3471 | +0.0133 | +0.0011 (-0.0006 to +0.0027) | Better at 0 to 5 | None of its own; jumps a little more (6.3%) |
| Morale in two | 0.3474 | +0.0130 | +0.0008 (-0.0008 to +0.0026) | None | A boost's step even on morale +7.0; behind +5.1 (worse) |
| Strength with the clock | 0.3479 | +0.0124 | +0.0002 (-0.0047 to +0.0056) | Worse at 0 to 5 (-0.0021), better at 24 to 28 (+0.0155) | Mended, below |
| The first five together | 0.3478 | +0.0126 | +0.0003 (-0.0015 to +0.0023) | Worse at 24 to 28 (-0.0124) | |
| Counts smoothed | 0.3480 | +0.0124 | +0.0001 (-0.0002 to +0.0004) | Better at 18 to 24 | Jumps the same (5.8%): not mended |
| A carrier near the stand | 0.3482 | +0.0122 | -0.0000 | None | Nothing |
| Rows after 28:00 cut | 0.3482 | +0.0122 | -0.0001 | Worse at 24 to 28 (-0.0051) | The tiebreak worse (+18.7) |
| The boost's gain | 0.3482 | +0.0121 | -0.0001 | None | Morale under 40: +3.1 for +3.6: not mended |
| A full pit | 0.3483 | +0.0121 | -0.0001 | None | Nothing |
| Usual time down | 0.3483 | +0.0121 | -0.0002 (-0.0003 to -0.0000) | Worse at 24 to 28 | A quick res -1.3 as before: not mended |
| Fight in a base | 0.3484 | +0.0120 | -0.0003 | None | Nothing |
| Held in its base | 0.3485 | +0.0119 | -0.0003 | None | -2.1 for -2.7, late -6.1 for -6.9: not mended |
| A dead monk | 0.3485 | +0.0119 | -0.0003 | Worse at 18 to 24 | Nothing (R-965's point stands unshown) |
| NPCs by the clock | 0.3485 | +0.0119 | -0.0004 | Worse at 24 to 28 (-0.0080) | Early NPCs -3.5 for -4.0; nothing late |
| Fight state smoothed | 0.3487 | +0.0117 | -0.0006 (-0.0008 to -0.0004) | Worse at every stage | The flicker 0.8 for 1.9: mended, at a clear loss |
| The tiebreak's clock | 0.3488 | +0.0116 | -0.0006 | None | From 27:00 +15.3 for +17.3; fewer alive +32.2 for +33.7: not mended |
| Finer curves | 0.3503 | +0.0100, not told apart | -0.0022 (-0.0039 to -0.0006) | Worse at most stages | Nothing |
| All together | 0.3513 | +0.0090, not told apart | -0.0032 (-0.0115 to +0.0067) | None clear | Fault 1 and the calibration mended; a boost's step +3.3 |
| Strength with the field | 0.3518 | +0.0086, not told apart | -0.0036 (-0.0089 to +0.0022) | Worse at 0 to 10, better at 24 to 28 (+0.0144) | Fault 1 mended as the clock's does |

**Read**
- Nothing beats `as it is` clear of nought on the whole test. Three come near, each a new input: death penalty by player, a health lead,
  the monks' energy (the ranges just touch nought; each is clear in one early stage). Nineteen of 22 beat the stand-in clear of nought;
  finer curves, strength with the field and all together are not told apart from it.
- Do nothing: a carrier near the stand, a full pit, fight in a base, held in its base, a dead monk, the boost's gain, counts smoothed,
  rows after 28:00 cut, NPCs by the clock, the tiebreak's clock (its fault stands). Hurt, clear: finer curves, fight state smoothed, usual time down (a hair).
- All together is worse than every candidate alone but one: the changes do not add. The first five together are no better than morale in two alone.
- **Strength with the clock mends the largest fault without a loss on the whole test** (R-972's change). The stronger team behind on the
  field: said less won -2.9, -8.0, -8.9 by stage where `as it is` has -8.7, -17.4, -19.9 (the stand-in -9.1, -13.0, -10.8). The stronger
  team's side by stage: +0.6, +0.2, +0.2, -0.2, -1.2 where `as it is` has +0.2, -1.6, -2.4, -3.3, -4.3 (three of them clear). A fight being
  lost late -2.9 for -4.0; a boost 0 to 30 s away +1.7 for +2.7; held in its base late -5.4 for -6.9. Its costs: the first five minutes
  are priced a little worse (0.3509 for 0.3488, clear) and it jumps more (7.3% of steps move 8+ points in 10 s for 5.8%; 23% undone for 21%).
- By the rule set before the run (kept: beats `as it is` clear of nought, or mends its check without losing): strength with the clock
  alone is kept. The three inputs are near and are to be tried with it in one fit.

**The price proposed** (no switch and no play moved until his word): the win model, mirrored, with strength counting for less as the clock
runs, and with death penalty by player, a health lead and the monks' energy added if one fit of the four together (10 fits, a run through the coordinator) beats
strength with the clock alone and keeps fault 1 mended; if it does not, strength with the clock alone. Measured today for that fallback: log loss
0.3479 against the stand-in's 0.3604 (+0.0124, +0.0026 to +0.0226). In GvG terms, each with the moment the two prices part most:
- Strength with the clock: a guild's rating says less the longer the weaker team has held. Men v Crew 51683de9, 12:25 to 24:50: Men (574
  stronger) behind on morale with the stand lost; `as it is` said 54% for Men, the stand-in 46%, this 36%; Crew won.
  https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map
- Death penalty by player: 45 on one player is worse than 45 spread over the team (his point). BcS v MBP 0f3510eb, 10:30 to 11:30: MBP said
  51% by `as it is`, 69% by this, 33% by the stand-in; MBP won. https://gvg.report/report/0f3510eb-c197-5156-a470-dbc2fc94da39#map
- A health lead: the team whose living players stand at more health is ahead before anyone dies. One v DMG 00331085, 9:00 to 10:00: DMG
  said 47% by `as it is`, 65% by this, 44% by the stand-in; DMG won. https://gvg.report/report/00331085-84e0-5a8b-ac23-4077dac58c02#map
- The monks' energy: hdm v Men 368cb5d2, 14:45 to 15:45, hdm's monks at 36 against Men's 59: hdm said 45% by `as it is`, 31% by this, 57% by
  the stand-in; Men won. https://gvg.report/report/368cb5d2-f517-5137-ae27-0607789747a8#map
  (The inputs' own values at the three new moments were not read here: the run's tables are not in the artifact.)

**What it still gets wrong** (any of the choices)
- The tiebreak in the last minute: a Lord damage lead of 1,000+ from 27:00 is said 82, wins 98; with fewer players alive said 59, wins 92
  (20 matches). hdm v HC 524ee2e7, 27:00: hdm said 28 to 34% by every win model, won. `lord_catchup` did not mend it: to rebuild at its root.
- The stronger team behind on the field is still 8 to 9 points too high from minute 10. A boost 0 to 30 s away is 1.7 to 2.7 short. A
  quick res is taken back about a point. It over-reacts (a fifth of its jumps are undone within 15 s). A team held in its base late is 5 to 7 too high.
- The fight state's flicker (2 points a swing): smoothing the input mends it and costs on the test; left as it is.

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

## After the run: his answers (R-974, R-975) and the second run
- R-974: "(a) but keep options". Two candidates added to `model.VARIANTS` (reading-price 6aabc93, code only): `the four together` (strength
  with the clock, death penalty by player, a health lead, the monks' energy) and `the three inputs together` (the same without strength, to
  tell whether the inputs add). Run 46791543745 of "Price candidates" (`only`: as it is, strength with the clock, and the two), 40 fits.
  Nothing is discarded: every candidate's code and series stay.
- His "it could even be that it works all the way up until chaos at the end", on the first run's series (log loss, mirrored):

| Price | 0:00 to 26:00 | 24 to 26 | 26 to 27 | 27 to 28 |
|---|---|---|---|---|
| The stand-in | 0.3608 | 0.3900 | 0.3711 | 0.2866 |
| As it is | 0.3489 | 0.3808 | 0.3495 | 0.2377 |
| Strength with the clock | 0.3489 | 0.3617 | 0.3447 | 0.2212 |
| A health lead | 0.3472 | 0.3801 | 0.3529 | 0.2346 |
| Death penalty by player | 0.3469 | 0.3824 | 0.3525 | 0.2452 |
| The monks' energy | 0.3478 | 0.3838 | 0.3575 | 0.2365 |

  (169 matches reach 24:00, 123 reach 26:00, 105 reach 27:00.) The last minute is the best foretold stretch of every price, not the worst:
  most matches that reach it are settled by then; the misses are the close ones (the tiebreak check: said 82, wins 98). The hardest stretch
  is 18:00 to 26:00. The three inputs earn their gain before 26:00; strength with the clock earns its gain after 24:00.
- R-975: the last minutes are not mended by a rule. Proposed for the report, not built: from about 26:00 the chance shown with how unsure
  it is (how often a price of that size was right at that minute), and the two ways the match can still turn named: the defence killing
  the attackers, the offence killing the defence and the Lord before 28:00.

## The second run (run 46791543745, 2 December; success; artifact `price-candidates`)
Four candidates, mirrored, the same 111,246 readings; the gains paired by match as before (a scratch script, no fit). Log loss by stage:

| Price | Whole | 0 to 5 | 5 to 10 | 10 to 18 | 18 to 24 | 24 to 26 | 26 to 28 | To 26:00 |
|---|---|---|---|---|---|---|---|---|
| The stand-in | 0.3604 | 0.3598 | 0.3384 | 0.3713 | 0.3905 | 0.3900 | 0.3328 | 0.3608 |
| As it is | 0.3482 | 0.3488 | 0.3254 | 0.3567 | 0.3841 | 0.3809 | 0.2989 | 0.3489 |
| Strength with the clock | 0.3479 | 0.3509 | 0.3262 | 0.3560 | 0.3800 | 0.3617 | 0.2887 | 0.3489 |
| The three inputs together | 0.3440 | 0.3441 | 0.3196 | 0.3530 | 0.3823 | 0.3831 | 0.3069 | 0.3446 |
| The four together | 0.3451 | 0.3462 | 0.3210 | 0.3542 | 0.3813 | 0.3728 | 0.3040 | 0.3457 |

- The three inputs together is the first candidate to beat `as it is` clear of nought: +0.0041 (+0.0008 to +0.0078); to 26:00 +0.0043 (+0.0009
  to +0.0080). The inputs add to each other (each alone +0.0011 to +0.0020). It leaves the largest fault as it was: the stronger team behind
  on the field -7.5, -16.7, -18.8 by stage; the stronger side too high from minute 10 (-2.3, -3.2, -3.9). Worse than strength with the clock
  from 24:00, clear (-0.0214 at 24 to 26, -0.0183 at 26 to 28).
- The four together: over the stand-in +0.0153 (+0.0051 to +0.0255); over `as it is` +0.0031 (-0.0034 to +0.0105); over strength with the
  clock alone +0.0029 (-0.0010 to +0.0072), clear at 0 to 5 (+0.0047) and 5 to 10 (+0.0052), worse at 26 to 28 (-0.0153, clear). It keeps
  the largest fault mended (-2.6, -8.0, -8.7) and the stronger side right at every stage (+0.6, +0.2, +0.3, +0.1, -0.6), and it has no cost in the
  first five minutes (0.3462 for `as it is` 0.3488, where strength with the clock alone has 0.3509). A quick res is taken back 0.4 for 1.3 (mended);
  a fight being lost -1.2 (late -3.1); a boost 0 to 30 s away +1.8. Costs: it jumps most (8.2% of steps for 5.8%; 25% undone), a boost's
  step at the tick falls to +3.7 (+5.7 even on morale) for +5.0 (+7.6), and the last two minutes are worse than strength with the clock alone.
- By R-974's test the four together does not beat strength with the clock alone clear of nought on the whole test (the range touches
  nought); it does in the first ten minutes, and it keeps the fault mended. Proposed to him: the four together.
- Still wrong in all four: the tiebreak from 27:00 (said 82, wins 98; fewer alive said 64, wins 92), the stronger team behind from minute
  10 (8 to 9 points), a team held in its base late (-6.2), the over-reaction.
- His answers of 2 December filed: R-976 (the opening's chance at 1:00), R-977 (the last minutes' view, built after the switch).

## The third set (R-978, 2 December): built, tested as code, run 46802344891 read (the next section)
His words, to the price question: "(d) anything else we can fix?", then to the list of nine: "Let's go with everything except for items 8 and 9" (out: the
health lead by hall, training on more matches). Thirteen columns more in the table (`features.PRICE_CANDIDATES`, 31 in all) and ten variants more
(`model.VARIANTS`, 34), each **the four together with its own inputs on top**. Engine files: `features.py`, `model.py`. No play moved.

**The fields against the raw record first (R-707; `python3 features.py monk-cover`, 40 matches spread over the pool)**
| Field (gvg.report) | Against the raw record | Verdict |
|---|---|---|
| `interrupts`, on a backline monk | 1,109 of 1,109 rows have the monk's raw interrupt or stopped cast within 1 s; 964 of 967 raw interrupts have a row | Passes |
| `effects`, hexes on a monk | 3,113 of 3,217 have the caster's cast begun at that monk in the 6 s before, 74% the raw effect on him within 0.3 s; no such cast was stopped; 11 of 28,246 seconds run past his death | Passes, as hexes put on (the starts) |
| `effects`, enchantments on a player | 76% a cast at the target (the rest come off attack and area skills), 50% the raw effect; 12 of 44,847 follow a stopped cast; the ends are gvg.report's model in half; 0.8% of the seconds run past the target's death | Passes as an estimate (R-717) |
| `knockdowns`, on a monk | 270 of 1,060 knock-downs of monks in the raw track (state `k`) have no row | **Fails**: the input reads the raw track |

**The root found: the fit joins a rare value to its neighbour.** Every input is cut into 16 steps of about equal count, so a state that is rare and
decisive is averaged with the common one beside it. On made-up data a state worth 2.5 (log odds) on 0.3% of rows was learned as 0.3; with its own step,
as 1.4 to 1.6. That is where `lord_catchup` failed (from 27:00 a lead of 1,000+ is under 1% of rows). A variant may now give the fit an input's steps
(`cuts` in its spec, `model._CUTS`; `_JOB_CUTS`, the fit's `feature_types`); the steps are the input's own marks.

**The candidates** (each on the four together; pairs after the four's)
| Candidate | Inputs | Pairs offered | Steps given |
|---|---|---|---|
| The monks under pressure (1) | `monk_hexes_diff`, `monk_intr_diff`, `monk_kd_diff` (the last 30 s, on the enemy's backline monks less on the own), `ench_up_diff` (enchantments up now) | none | the three counts |
| The tiebreak reached (2) | `lord_reach`: the Lord damage lead over what the team behind can still do before 28:00 (its build's measured Lord damage a second times the seconds its damage dealers still have at the Lord after their run there; a dead player waits for his base res), kept at the marks 0.1, 0.25, 0.5, 0.75, 1, 1.5, 2; `lord_guard`: 1 + the knights and Bodyguard of the team ahead | `lord_reach` with `lord_guard`, with `alive_diff` | both |
| Strength learned from the match (3) | `kills_so_far_diff`, `boosts_so_far_diff` (since 0:00; knights and archers are in already) | the strength gap with each | none |
| Strength learned without the clock | the same on the three inputs: the strength gap pairs with the match so far and not with the clock | | none |
| Pinned in its base (4) | `pinned_diff_s` (seconds of the last 180 held in its base, the enemy's less the own; held = 60 points more of the team at home than of the enemy), `npcs_lost_lately_diff` (pit NPCs lost in the last 180 s) | `pinned_diff_s` with `minute`, with `npcs_lost_lately_diff` | both |
| A boost that cannot be stopped (5) | `boost_near`: a boost 30 s or less away, 2 where the other team's flag cannot reach the stand before it (the scoreboard's time for that flag), 1 where it can | none | its five values |
| The clock in two-minute steps | no input: `minute` cut at every base res and at 27:00 (16 steps of equal count put the last two minutes in one step with minute 20) | | `minute` |
| Deaths that last to the end (6) | `out_to_end_diff`: the dead whom no base res brings back before 28:00 (from 26:00) | `alive_diff` with `minute`, `morale_diff` with `minute` | the input, `minute` |
| The fight state before (7) | `fight_state_before`: the mean of the fight state's readings 10 to 20 s back | with `fight_state` | none |
| The third set together | all of them | all | all |

- In GvG terms, hdm v HC 524ee2e7 at 27:00 (hdm 7,973 ahead on Lord damage with three down, said 31% by every win model, won): `lord_reach` reads 2 for
  hdm (HC cannot make the lead up at twice its full Lord damage for the seconds left) and `lord_guard` 2 (one of its knights and Bodyguard left). https://gvg.report/report/524ee2e7-d9a8-53fe-aa2f-2529db6eedce#map
- Five checks added to `checks` (blank on tables stored before): a boost that cannot be stopped, a team pinned in its base, a death that lasts to the
  end, the tiebreak out of reach, the monks under pressure.
- Tested here, as code only: every new column mirrors at every reading of 29 matches; all 1,111 counted matches read with no failure and no reading unmirrored (one reading a minute; `lord_reach` blank in 5% of readings, Lord damage not observed); the whole path (`model.py candidates`, the given steps, the checks) on 50 matches with a made-up fight state. No result is read from those.
- The run: 46802344891 of "Price candidates" (ref `reading-price` aff444f; 12 candidates, 120 fits): as it is, the four together (the same-run line), the ten above. Read for: each against the four together, as it is and the stand-in, by stage with the split at 26:00, and its own check.
- Decided by Claude (his to overrule): the 30 s window (the Opus measurement's); a knock-down 4 s apart; pinned over 180 s at the audit's 60 points; the
  reach's marks and its cap at 2; the clock's steps; `the clock in two-minute steps` added as a candidate of its own, so the steps are told from the inputs.
- Not built: a monk's hexes up now (their ends are modelled; the starts are read), a res skill left (no record).

## The third run (run 46802344891, 2 December; success; artifact `price-candidates`)
Twelve candidates, mirrored, the same 111,246 readings of 1,009 matches; gains paired by match, matches drawn again 400 times (a scratch script on the
artifact's series, no fit). Log loss by stage; "over the four" is the gain over the four together of the same run (* = clear of nought).

| Price | Whole | 0 to 5 | 5 to 10 | 10 to 18 | 18 to 24 | 24 to 26 | 26 to 28 | To 26:00 | Over the four, whole | Over the four, 26 to 28 |
|---|---|---|---|---|---|---|---|---|---|---|
| The stand-in | 0.3604 | 0.3598 | 0.3384 | 0.3713 | 0.3905 | 0.3900 | 0.3328 | 0.3608 | | |
| As it is | 0.3482 | 0.3488 | 0.3254 | 0.3568 | 0.3841 | 0.3809 | 0.2988 | 0.3489 | -0.0031 (-0.0098 to +0.0024) | +0.0052 (-0.0144 to +0.0282) |
| The four together | 0.3451 | 0.3462 | 0.3210 | 0.3542 | 0.3813 | 0.3729 | 0.3040 | 0.3457 | | |
| The monks under pressure | 0.3446 | 0.3456 | 0.3205 | 0.3531 | 0.3830 | 0.3745 | 0.2999 | 0.3453 | +0.0005 (-0.0016 to +0.0026) | +0.0041* |
| **The tiebreak reached** | 0.3448 | 0.3466 | 0.3212 | 0.3545 | 0.3835 | 0.3672 | **0.2614** | 0.3461 | +0.0003 (-0.0013 to +0.0022) | **+0.0427 (+0.0130 to +0.0775)*** |
| The clock in two-minute steps | 0.3449 | 0.3462 | 0.3209 | 0.3542 | 0.3811 | 0.3733 | 0.2963 | 0.3457 | +0.0001* | +0.0077 (+0.0040 to +0.0117)* |
| A boost that cannot be stopped | 0.3451 | 0.3460 | 0.3210 | 0.3546 | 0.3813 | 0.3720 | 0.3046 | 0.3457 | -0.0000 | -0.0005 |
| The fight state before | 0.3455 | 0.3465 | 0.3213 | 0.3547 | 0.3820 | 0.3743 | 0.3034 | 0.3461 | -0.0004* | +0.0007 |
| Deaths that last to the end | 0.3456 | 0.3465 | 0.3215 | 0.3552 | 0.3822 | 0.3758 | 0.2951 | 0.3464 | -0.0005* | +0.0090* |
| Pinned in its base | 0.3464 | 0.3469 | 0.3217 | 0.3564 | 0.3831 | 0.3767 | 0.3085 | 0.3470 | -0.0013* | -0.0044 |
| Strength learned without the clock | 0.3505 | 0.3492 | 0.3286 | 0.3587 | 0.3883 | 0.3830 | 0.3273 | 0.3509 | -0.0055* | -0.0232* |
| Strength learned from the match | 0.3506 | 0.3482 | 0.3279 | 0.3591 | 0.3909 | 0.3883 | 0.3323 | 0.3508 | -0.0055* | -0.0282* |
| The third set together | 0.3534 | 0.3491 | 0.3318 | 0.3647 | 0.4006 | 0.3864 | 0.2796 | 0.3545 | -0.0083* | +0.0245 |

**Each against its own check** (the four together first, then the candidate)
- **The tiebreak reached mends the tiebreak.** A Lord damage lead of 1,000+ from 27:00: said 82.0, won 97.6 becomes said 92.8 (gap +4.9, +2.4 to +7.5,
  for +15.6); with fewer players alive said 63.6 becomes 84.6, won 92.4 (+7.8, not clear, for +28.9). A lead the team behind cannot make up, from 26:00:
  said 87.1 becomes 95.1, won 98.3 (118 matches). The last two minutes are the best any price has had (0.2614; strength with the clock alone had 0.2887);
  nothing is lost before 26:00 (-0.0004, not clear) and no other check moves (jumps 8.1% for 8.2%; the strength fault -2.5, -7.7, -8.4). One cost: a
  team with more players out to the end is said 18.9 for 17.5, won 15.4 (gap -3.5, clear, for -2.1). hdm v HC 524ee2e7, 26:00 to 27:50 (hdm 7,973
  ahead on Lord damage with three down at 27:00, won): the four together said hdm 43, 55, 37, 18, 37%; this 78, 82, 74, 53, 72%.
  https://gvg.report/report/524ee2e7-d9a8-53fe-aa2f-2529db6eedce#map  Men v HC fab6db23 from 27:00 (HC ahead after Men's five died in its base, won): 78, 76, 90
  becomes 93, 98, 98. https://gvg.report/report/fab6db23-d17f-5f25-a3ad-21d104f56939#map
- The clock in two-minute steps: a small clear gain in the last two minutes (+0.0077), nothing before; the tiebreak from 27:00 said 84.5 for 82.0. Not
  fitted with the tiebreak reached yet (the together fit holds every input).
- Deaths that last to the end: better in the last two minutes (+0.0090, clear), a hair worse before (-0.0007, clear); its check -1.5 for -2.1 (neither clear).
- A boost that cannot be stopped: its check is mended (said 82.6 for 81.2, won 83.2: +0.7 for +2.0; a boost 0 to 30 s away +0.6 for +1.8) at no gain
  and no loss on the test. His rule holds in the data: where the flag cannot arrive the boost was underpriced, and now is not.
- The monks under pressure: level on the test (+0.0005), clear only at 26 to 28; its check moves from +1.2 to -0.2 (hexes) and +1.4 to +1.0 (a monk
  knocked down); it jumps most (9.9% of steps for 8.2%; 31% undone). The Opus gaps (+3.5, +1.7) were mostly inside what the four already price.
- Pinned in its base: its check a little better (from minute 20 -4.1 for -5.5) at a clear loss on the test. The fight state before: the flicker is
  not mended (2.4 for 2.3) and it loses a hair. Left.
- Strength learned from the match hurts, with or without the clock (-0.0055, clear; worst late): kills and boosts so far paired with the strength
  gap let the fit learn which teams won. The stronger team behind from minute 10 stays 8 to 9 points too high in every candidate.
- The third set together is the worst of the run: the changes do not add, as in the first run.

**The price named for his word:** the four together with the tiebreak reached (strength with the clock, death penalty by player, a health lead, the
monks' energy, and the Lord damage lead set against what the team behind can still do). Over the stand-in +0.0156 (+0.0054 to +0.0252); whole 0.3448;
to 26:00 0.3461; the last two minutes 0.2614 for the stand-in's 0.3328. Next to try, at a later batch and not before the switch: it with the clock in
two-minute steps and the boost that cannot be stopped, in one fit. Still wrong: the stronger team behind from minute 10 (8 points), a team held in its
base late (5 to 6), the over-reaction (a quarter of its jumps undone), a team with more players out at the end 3.5 too high.

## The blending look (2 December, his word: "there may be combinations that could be more optimal"; no fit, no run)
On the stored held-out series of the three runs (33 candidates and the stand-in, mirrored, the same 111,246 readings). Base: the four together with
the tiebreak reached (0.3448). Each other price is blended with the base in log odds, its weight chosen on nine groups of matches and scored on the
tenth; the gain is paired by match (* = clear of nought). A scratch script outside the repository.
- **No candidate's blend beats the base clear of nought.** Blending with `as it is` alone gives +0.0007 (two fits averaged are steadier), so that is
  the line: morale in two and the first five together +0.0009, the 28:00 cut, counts smoothed, usual time down +0.0008, the rest of run 1 +0.0003 to
  +0.0007, strength with the clock +0.0006, the three inputs +0.0007, death penalty by player, the monks' energy, a health lead +0.0004 to +0.0006
  (the base holds them). Run 3's: the monks under pressure +0.0002, the clock's steps and the boost 0.0000, the fight state before, deaths to the end,
  pinned in its base -0.0001, strength learned -0.0002 to -0.0004, all together -0.0003. None gains in the last two minutes.
- **The stand-in is the one price that adds:** +0.0027 (-0.0001 to +0.0053) at its chosen weight (0.29); at a fixed 0.2, +0.0028 (+0.0008 to +0.0047)*,
  with +0.0021* at 0 to 5 minutes and +0.0081 (+0.0024 to +0.0138)* at 18:00 to 26:00. It is a small straight-line model, calm where the win model
  over-reacts, and it reads two things the win model does not: gvg.report's aggressiveness lead (the 28:00 score) and its Lord health.
- Overlaps (the change each makes to the four together, correlated; whole | 26:00 to 28:00): deaths to the end with the clock's steps 0.48 | 0.85
  (one change late); the tiebreak reached with deaths to the end 0.38 | 0.41, with the clock's steps under 0.15 | 0.66; the two of strength learned
  0.96; the boost, the monks and pinned with nothing (under 0.3). In run 1: a full pit, fight in a base and the boost's gain move together (0.72 to 0.80).
- **Combinations proposed to fit (each on the base; the base again as the same-run line; 70 fits):**
  1. with the clock in two-minute steps and the boost that cannot be stopped: each mends its check at no loss, and neither overlaps the tiebreak.
  2. (1) with `out_to_end_diff` alone, without its two pairs: the late gain (+0.0090) with the pairs that cost before 26:00 left out.
  3. (1) with `monk_hexes_diff` alone: the one monk input whose check moved, without the three that added jumps.
  4. (1) with the stand-in's two inputs the win model lacks, the aggressiveness lead and gvg.report's Lord health (a new column each, R-707 first).
  5. (1) fitted steadier (eight bags for four): the averaging gain every blend shows, kept white box.
  6. (1) with (3) and (4): the widest set the blends support.
  Left out, with why: strength learned from the match (hurts), pinned in its base and the fight state before (hurt a hair, blend nil), the first
  run's inputs (blend at the averaging line).

## The fourth set (R-979, 2 December): built, tested as code, run 46814275927 read (the next section)
His go after the blending look: each candidate **alone** on the base (the four together with the tiebreak reached, refitted in the same run as
`the tiebreak reached`). Eleven columns more (42 in `features.PRICE_CANDIDATES`) and 21 variants (`model._FOURTH`; 55 in all). No play moved.

| Candidate | Input | Read from |
|---|---|---|
| An enemy dead with no res left (his definition) | `no_res_dead_diff`: the dead of a team where nobody alive on it holds a ready res (a res skill recharged since its last use, or a Resurrection Signet not used since the team's last boost); 0 where a teammate can res | observed bars and the raw casts |
| NPCs killed late | `npcs_late_diff`: knights, archers, the Bodyguard and footmen killed from 20:00 | the raw deaths |
| The Bodyguard killed | `bodyguard_since_diff`: seconds since each Bodyguard died, to 120 | the raw deaths |
| A monk killed | `monk_killed_lately_diff`: backline monks killed in the last 30 s | the raw deaths |
| Positioning | `out_of_range_diff` (living players beyond casting range of every living backline monk of theirs), `monk_spread_diff` (the widest distance between two living monks) | the tracks |
| The main fight on the enemy half | `fight_half`: the point between the two main groups (within 2,500) nearer whose res shrine | the tracks |
| A damage lead | `dmg_lately_diff`: damage on the other team's players in the last 20 s, own less enemy | the raw hits (gvg.report's amounts, R-717) |
| Aggressiveness and the Lord's health | `aggr_diff` (R-634: what decides 28:00), `lord_hp_gr_diff` (R-635) | gvg.report's Lord record (checked, R-632, ENGINE_NOTES 25) |
| The tiebreak on aggressiveness (Claude's) | `aggr_reach`: `lord_reach` with the aggressiveness lead, paired with `lord_guard` | the same |
| Again, each alone on the base | the clock in two-minute steps, a boost that cannot be stopped, the fight state before, the boost's gain, a full pit, usual time down, a dead monk, counts smoothed, NPCs by the clock, fight in a base, morale in two | |
| The base fitted steadier | eight bags for four | |

- R-707, the res reading (41 matches): 366 of 367 res casts begun are of a skill on the caster's observed bar; 116 of 656 players hold a res; 72% of
  bars are seen whole, so a res never cast on a part-seen bar is missed. A cast counts as used where the raw record has it finished or its target stands
  again within 12 s (a third of res casts are stopped or interrupted). The other new inputs read the raw record or the Lord record checked before.
- Found while building: the win model's Lord damage is not what decides 28:00; aggressiveness is (R-634), and only the stand-in read it.
- Tested as code only: all 1,111 counted matches with no failure and no reading unmirrored (`aggr_diff` and the reaches blank in 5%, Lord damage
  not seen); the whole path on 40 matches for eight of the variants (a replaced input, given steps, eight bags). No result is read from those.
- The run: 46814275927 (ref `reading-price` 68e808c; 23 candidates, 230 fits): as it is, the tiebreak reached (the line), the 21.
- Decided by Claude: the Bodyguard's seconds to 120; "late" for NPCs from 20:00; the main fight within 2,500; a res used when its target is up in
  12 s; the tiebreak on aggressiveness added; the best single candidate is not fitted steadier in this run (one pass).

## The fourth run (run 46814275927, 2 December; success; artifact `price-candidates`)
Twenty-three candidates, mirrored, the same 111,246 readings of 1,009 matches. The base (the four together with the tiebreak reached) came back the
same as in the third run (0.3448). Gains are over the base, paired by match (* = clear of nought); a scratch script on the artifact's series, no fit.

| Each alone on the base | Whole | To 26:00 | 26 to 28 | Over the base, whole | Over the base, 26 to 28 | Verdict |
|---|---|---|---|---|---|---|
| The stand-in | 0.3604 | 0.3608 | 0.3328 | -0.0156* | -0.0713* | |
| As it is | 0.3481 | 0.3489 | 0.2989 | -0.0033 | -0.0375 | |
| **The base** | 0.3448 | 0.3461 | 0.2614 | | | |
| The main fight on the enemy half | 0.3446 | 0.3459 | 0.2606 | +0.0002 (-0.0005 to +0.0010) | +0.0008 | Costs nothing |
| Counts smoothed | 0.3446 | 0.3459 | 0.2625 | +0.0002 (-0.0001 to +0.0005) | -0.0011 | Costs nothing |
| **The tiebreak on aggressiveness** | 0.3447 | 0.3462 | **0.2477** | +0.0001 (-0.0003 to +0.0005) | **+0.0138 (+0.0034 to +0.0274)*** | Gains late, costs nothing |
| The clock in two-minute steps | 0.3447 | 0.3460 | 0.2609 | +0.0001* | +0.0005 | Costs nothing |
| A boost that cannot be stopped | 0.3447 | 0.3460 | 0.2611 | +0.0001 | +0.0003 | Its check mended (+0.8 for +2.1); costs nothing |
| NPCs killed late | 0.3447 | 0.3461 | 0.2574 | +0.0001 (-0.0005 to +0.0006) | +0.0040 (-0.0040 to +0.0126) | Costs nothing |
| Aggressiveness and the Lord's health | 0.3448 | 0.3461 | 0.2571 | 0.0000 (-0.0010 to +0.0011) | +0.0043 (-0.0032 to +0.0132) | Costs nothing; best at 18 to 24 (0.3806 for 0.3835) |
| An enemy dead with no res left | 0.3448 | 0.3461 | 0.2635 | 0.0000 | -0.0021* | Level; a hair worse late |
| The base fitted steadier | 0.3449 | 0.3462 | 0.2617 | -0.0001 | -0.0003 | Nothing |
| A dead monk | 0.3449 | 0.3462 | 0.2611 | -0.0001 | +0.0003 | Nothing |
| The Bodyguard killed | 0.3449 | 0.3462 | 0.2644 | -0.0001 | -0.0030* | Worse late |
| Usual time down | 0.3449 | 0.3462 | 0.2632 | -0.0001 | -0.0017* | Worse late |
| The boost's gain; a full pit; a monk killed | 0.3450 | 0.3462 to 0.3463 | 0.2611 to 0.2629 | -0.0002 | nil | Nothing |
| NPCs by the clock | 0.3450 | 0.3462 | 0.2702 | -0.0002 | -0.0088* | Worse late |
| A damage lead | 0.3451 | 0.3464 | 0.2614 | -0.0003 | 0.0000 | Nothing (the health lead holds it) |
| The fight state before; fight in a base | 0.3452 | 0.3465 | 0.2621, 0.2631 | -0.0004* | nil | Cost, clear |
| Morale in two | 0.3455 | 0.3467 | 0.2649 | -0.0007 | -0.0035 | Cost |
| Positioning | 0.3455 | 0.3468 | 0.2612 | -0.0007* | nil | Cost, clear (as the Opus measurement found: nothing there) |

- **No single input beats the base clear of nought on the whole test**; seven cost nothing, and one gains where it was built to: the tiebreak on
  aggressiveness, in the last two minutes (0.2477, the best any price has had). A lead of 1,000+ from 27:00: said 94.4, won 97.6 (+3.2 for the base's
  +4.9); with fewer players alive said 89.3, won 92.4 (+3.1 for +7.8). Its cost is the base's, a little more: more players out at the end said 19.6, wins 15.4.
- His no res left: level on the whole test and a hair worse in the last two minutes; a quick res's check does not move (a death taken back +2.5 then
  +1.5). The reading holds only what the observer saw of bars (72% whole).
- **The blending look on this run's series** (each blended with the base, the weight chosen on nine groups and scored on the tenth): nothing adds on
  the whole test (the best +0.0001); the tiebreak on aggressiveness adds in the last two minutes (+0.0093*); the stand-in still adds (+0.0027, -0.0000
  to +0.0053), and `aggressiveness and the Lord's health` as inputs does not take that gain (so the stand-in's gain is its calm, not those two inputs).
  Stacked on top of each other (candidates and weights chosen on nine groups, scored on the tenth): -0.0005 after one, -0.0008 after six, none clear;
  with the stand-in allowed +0.0027 after it and no more after. So the inputs neither add to each other nor cost: a combination is for his wish to
  have the variables in, not for score. Overlaps of the changes are all under 0.4 but fight in a base with the boost's gain (0.60).
- **The combinations proposed for a last fit** (one run, the base again as the line; 40 fits):
  1. *The narrow one:* the base with the tiebreak on aggressiveness, the clock in two-minute steps and a boost that cannot be stopped.
  2. *The wide one (his "more variables"):* (1) with the main fight on the enemy half, NPCs killed late, aggressiveness and the Lord's health, and
     the counts smoothed. Every part cost nothing alone.
  3. *The widest:* (2) with an enemy dead with no res left and a dead monk (level alone; his own two).
  The rule for the switch, set before the run: the widest that is not worse than the base clear of nought, whole and to 26:00, and keeps the last two
  minutes of (1). Twice now changes fitted together scored worse than apart, so the run decides, not the sum of the singles.

## The fifth set (R-980, 2 December): built, tested as code, run 46888539663 read (the next section)
His word after the fourth run: one more run, the last, the base as the line and four options. Four variants more (`model._FIFTH`; 59 in all), no new
column, no play moved. The base is refitted in the same run as `the tiebreak reached`.

| Option | In `model.VARIANTS` | The base with |
|---|---|---|
| Narrow | `the narrow set` | the tiebreak on aggressiveness (`aggr_reach`, paired with `lord_guard`) and a boost that cannot be stopped (`boost_near`); he dropped the clock in two-minute steps |
| Mid | `the mid set` | narrow, with the main fight on the enemy half (`fight_half`), the counts smoothed (four inputs replaced), NPCs killed late (`npcs_late_diff`), aggressiveness and the Lord's health (`aggr_diff`, `lord_hp_gr_diff`) |
| Wide | `the wide set` | mid, with an enemy dead with no res left (`no_res_dead_diff`) and a dead monk (`monks_alive_diff`) |
| Wide blended with the stand-in (his question) | `the wide set blended with the stand-in` | the wide set's fit, then the blend below |

- **The blend (`model._blend`).** Both prices are read mirrored, then averaged in log odds: (1 - w) of the wide set's and w of the stand-in's. For each
  of the 10 groups of matches w is the one (on a grid of 0.01) with the least log loss on the readings of the other nine (every 15 s to 28:00, the loss
  as the held-out test counts it), so no match's result chose its own weight. Where the stand-in has no reading the wide set's mirrored chance stands.
  The ten weights are printed in the fit job's log and kept in the series file (`blend`). The wide set is fitted a second time for it (the same fit;
  one machine a candidate), so the workflow is unchanged.
- **The rule for the switch, set before the run (R-980):** the widest that is not worse than the base clear of nought, whole and to 26:00, and keeps
  narrow's last two minutes; the blend is judged by the same rule and taken only if it clears it, since it makes every figure of the price two-part.
- Tested as code only, no result read from it. The blend on made-up data: two equally noisy readings of one truth get a weight of 0.48 to 0.49 and the
  log loss falls (0.718 to 0.644); the result mirrors exactly; a match the other price lacks keeps the candidate's mirrored chance. The whole path on 40
  matches for the five (the base, the three sets, the blend): every series written, the checks run, the blend comes out mirrored.
- **A caution for the reading, seen in both tests (the run answered it: not so here, the next section).** A price that over-reacts gains from being pulled towards anything calmer: on made-up data a second
  price of pure noise still got a weight of 0.4. So a gain for the blend does not show that the stand-in knows something; it may be its calm alone
  (the blending look said the same). The reading sets the blend against the wide set shrunk towards even by the same weight (a scratch script on the
  run's series, no fit): if that does as well, the gain is had without a two-part price. On 40 matches the weights ran from 0 to 0.54 by group
  and the blend scored worse than both its parts (four matches a group: the weight is chosen against the group it is scored on); 1,009 matches steady it.
- The run: 46888539663 (ref `reading-price` 2b0eef3; 5 candidates, 50 fits): the tiebreak reached (the line), the three sets, the blend.
- Decided by Claude: the blend's weight is one figure for the whole match, not one by stage; its grid of 0.01; the names of the sets; "as it is" is not
  fitted again (the base is the line; its figures stand from the fourth run).

## The fifth run (run 46888539663, 2 December; success; artifact `price-candidates`)
Five candidates, mirrored (the blend is mirrored as built), the same 111,246 readings of 1,009 matches. The base came back the same a third time
(0.3448). Gains are paired by match, over the base and over narrow's last two minutes (* = clear of nought; 90% range from drawing matches again); a
scratch script on the artifact's series, no fit.

| Option | Whole | To 26:00 | 26 to 28 | Over the base, whole | Over the base, to 26:00 | Over the base, 26 to 28 | Over narrow, 26 to 28 |
|---|---|---|---|---|---|---|---|
| The stand-in | 0.3604 | 0.3608 | 0.3328 | -0.0156* | -0.0147* | -0.0714* | -0.0869* |
| **The base** | 0.3448 | 0.3461 | 0.2614 | | | | -0.0155* |
| Narrow | 0.3449 | 0.3464 | 0.2458 | -0.0001 (-0.0005 to +0.0003) | -0.0003 (-0.0007 to -0.0000)* | +0.0155 (+0.0042 to +0.0291)* | |
| Mid | 0.3443 | 0.3459 | 0.2411 | +0.0005 (-0.0009 to +0.0019) | +0.0002 (-0.0011 to +0.0015) | +0.0202 (+0.0034 to +0.0399)* | +0.0047 (-0.0061 to +0.0166) |
| **Wide** | 0.3445 | 0.3461 | **0.2411** | +0.0003 (-0.0013 to +0.0019) | -0.0000 (-0.0015 to +0.0015) | +0.0202 (+0.0032 to +0.0400)* | +0.0047 (-0.0065 to +0.0168) |
| Wide blended with the stand-in | **0.3422** | **0.3437** | 0.2477 | +0.0026 (-0.0007 to +0.0058) | +0.0024 (-0.0008 to +0.0056) | +0.0136 (-0.0106 to +0.0373) | -0.0019 (-0.0200 to +0.0158) |

- **The blend's weight:** the stand-in's share by group left out 0.23 to 0.35 (0.28, 0.35, 0.33, 0.31, 0.23, 0.34, 0.26, 0.30, 0.30, 0.27): steady.
  Over the wide set it gains +0.0023 whole (-0.0006 to +0.0051) and +0.0024 to 26:00 (-0.0004 to +0.0051), neither clear; in the last two minutes it
  gives back -0.0066 (-0.0210 to +0.0062), not clear. By stage over the base: 0 to 5 min +0.0027*, 18 to 24 +0.0097 (-0.0009 to +0.0200), 24 to 26 +0.0057.
- **The caution answered: the blend's gain is not calm alone.** The wide set shrunk towards even by the blend's own weights scores 0.3604 (worse by
  0.0159*); given its own best shrink, chosen on nine groups, it takes a weight of 0.00 to 0.02 and gains nothing. So the stand-in adds something the
  win model does not hold. The blend also jumps less: steps of 8+ points in 10 s on 5.4% of steps for the wide set's 8.5%, 18% of them undone for 25%.
- **By stage over the base (the three sets):** the mid and wide sets gain at 18 to 24 (+0.0035, +0.0031, not clear; aggressiveness and the Lord's
  health) and cost a little at 10 to 18 (-0.0017, -0.0018, not clear); narrow costs -0.0008* at 10 to 18. Wide against mid: level everywhere
  (+0.0002 whole in mid's favour, 0.0000 in the last two minutes): no res left and a dead monk neither add nor cost.
- **The late game, the wide set** (the base in brackets). A Lord damage lead of 1,000+ from 27:00: said 94.4, won 97.6, gap +3.2 (+4.9); with fewer
  players alive said 90.0, won 92.4, +2.5 (+7.8). More players out to the end than the enemy, from 26:00: said 19.3, won 15.4, -3.9 (-3.5). A lead
  out of reach from 26:00: said 95.5, won 98.3, +2.8 (+3.2). A boost that cannot be stopped: +0.8 (+2.1), its check mended. **The blend:** 92.6 for
  97.6, +5.0; fewer alive 87.9 for 92.4, +4.6; more out to the end 19.6 for 15.4, -4.2; out of reach +3.3: the stand-in pulls the last minute back.
- **R-980's rule applied.** Narrow: level whole, worse than the base to 26:00 by 0.0003, clear by a hair: it fails on the letter. Mid: not worse
  whole or to 26:00, the last two minutes 0.2411 for narrow's 0.2458: passes. Wide: the same (0.0000 to 26:00, 0.2411): passes, and is wider. **Of
  the three sets the rule picks the wide set.** The blend: not worse than the base anywhere clear of nought, and not told apart from narrow in the last
  two minutes, so on the ranges it clears too; on the figures it does not keep narrow's last two minutes (0.2477 for 0.2458, and for the wide set's
  0.2411), and its gain over the wide set is not clear of nought. Claude's reading: the rule's pick is **the wide set**; the blend is put to him as
  the one open choice (a gain of about 0.002 that the test cannot yet tell from nought, calmer steps, a last minute a little worse, every figure
  two-part).

## The switch (R-981, 2 December: "Go with wide."): built, tested as code, trial 46921147583 read (the next section)
- **The win model of record is the wide set** (`model.RECORD = _WIDE`). Every fit that is not a candidate's uses it, in this process and in a worker:
  `_frame` gives its 51 columns, `corrections()` carries his corrections to it (the strength gap gets no curve of its own; a correction naming a
  replaced input goes to what stands for it), `steady_choice()` gives the chosen pairs then the record's, `_types` its given steps, `terms_for`
  the strength gap for its pairs. So `WPModel.fit_on` and `heldout`, `calibrate`, `validate`, `cap_test`, `test_candidates` and `fit_and_save` all
  fit the wide set with no caller changed. A candidate's fit sets `_JOB` and is fitted as before (`corrections(record=False)`,
  `steady_choice(record=False)`); "as it is" is still the old win model. The pairs screened on two halves leave the strength gap out.
- **Tested as code (60 matches, no result read):** the record's fit gives the same chances as the candidate `the wide set` on the same rows (the
  largest difference 0.0); 44 terms, the strength gap none of them; `explain`, `readable` (every term described), `validate` and
  `test_candidates` run.
- **The price branch cannot land as it is.** `reading-price` was cut from `round2-reading`: it carries round 2's changes to `moments.py`, `jobs.py`
  and `execution.py` (729924f, fa3aca7, and 5786a28 and a0dad23, both "NOT FOR MERGE until he rules"), which move plays. The price's own engine
  changes are `model.py`, `features.py`, `cache.py` and `data/benchmarks/time_down.json`. **`price-switch`** is main with those four files alone
  (54ac24e); the win model's table on it is the same as on `reading-price`, row for row, on the five matches checked (1,948 rows, 85 columns).
- **Do plays move?** On `price-switch` no file a play is read by differs from main's but `cache.py` (three lines: the table's key), which the
  reading reaches through `energy` and `pressure`; the price is not in the plays file at all (it is read by `cases.py` from a series). So none
  should. The check is the trial's digest: run 46921147583 (Train batch, trial = yes, on `price-switch`), which reads every counted match again and sets
  the plays against the digest of round 1's Train batch. Its count is said before anything lands on main.
- **What the switch still needs, each in its lane (nothing built across the line):**
  1. *Reading, after the trial:* at the coordinator's go `price-switch` lands on main (documents apart), then a Train batch with `add_batch` = no
     is the fit of record: the held-out models, the calibration and `wp_model.json` are the wide set's.
  2. *Sentences (`cases.py`):* `winmodel_series` writes each team's chance mirrored (`model.mirrored`, both teams of a reading); the win model's
     price is the default (`--prices model` today); the account's "what the change was made of" (`MOVE_PARTS`, the stand-in's seven quantities,
     with a stop where its parts do not add up) is told from the win model's parts (`WPModel.explain`); the match report's win chance line
     (`winchance`) reads the series. The price of one more death at a position that never happened stays the stand-in's until a way to price it
     by the win model is built.
  3. *Opus (the workflow, `tools/golden/families.sh`):* the Train batch writes the series after the held-out models and the calibration, keeps it
     where a later run can read it (an artifact is gone in a day), and runs the reports on it.
- The lead kept (R-981): what the stand-in knows that the wide set does not (the blend's +0.0023, not clear of nought, not its calm alone).
- Decided by Claude: the record is set in the code as the default of every fit, not passed by each caller; the switch is built on a price-only
  branch; the pairs screened on two halves do not include the strength gap (as in every run of the review).

## The trial of the switch (run 46921147583, 2 December; every read, the plays and the reports succeeded; the families step FAILED at the review key)
- **No play moves.** The digest check, every counted match read again on `price-switch` against round 1's Train batch: 1,015 matches, 58,719 plays;
  plays differ in 0 matches, moments in 0, the execution records (kill attempts, pressure attempts, deaths) in 0; none gone, none new.
  (`compare.py` was not run on the two plays files, 7.4 GB each: the digest is the same comparison by hash, on every match.)
- **The failure is not the price.** Two Classic rows fail: f1-45cf-4, Men v RACK 0:51 (the key wants RACK's answer a double run; the engine reads a
  single run sent at 0:57) and f1-d492-9, hold v RACK 3:04 (the key wants a RACK double run with the Air Ele 2 its second runner; the engine reads
  a single run sent at 3:04). Neither rests on a win chance. Main's review key was amended to those readings on 1 December at 15:23 (6070790, R-960),
  after round 1's Train batch (520e408, 11:04); the reading that gives them is round 2's second-runner rebuild (5786a28, a0dad23, on
  `round2-reading`, landed there on his word, R-960), which is not on main. With plays identical to the last full run, **main's own engine fails
  the same two rows today: so would any trial or Train batch on main.** 321 Classic rows pass.
- **The report files:** ten differ from main's beyond the sixth digit only. `execution_cases.json` differs in four measures, `dmg_v_usual`,
  `strip_value`, `strip_right`, `hex_right` (and the readings and verdicts built on them): each rests on `data/benchmarks/eventlayer_values.json`
  (the usual damage of a role, the worth of an enchantment or a hex), which round 1's Train batch wrote anew after its own read. A read on main's
  files now uses the newer values, on any branch; `price-switch` does not touch that file. Not shown by a trial of main itself (none run). The
  per-play execution measures are in no hash of the digest: a gap in the gate, written for Opus.
- **What it means for the switch.** The fit of record is a Train batch on main, and a Train batch on main stops at the review key until the
  second-runner reading is there. That reading moves plays (140 of 6,933 in 20 of the development set's 82 matches, the play's `moment` aside;
  notes 44 round 2) and is round 2's, which lands in one piece (R-898). So: (a) the fit of record waits for round 2's checkpoint and lands with it;
  or (b) the second-runner rebuild is landed early with the price, which is his word to give (it moves plays he has not seen on the full set).
- **Meanwhile the price exists as a series:** the wide set's held-out chances from run 46888539663, mirrored, are kept on the branch
  `winmodel-series` (`wide_set_mirrored_run46888539663.json.gz`, 1,011 matches, every pair adds to 100; 120da00). `model.RECORD` fits the same
  model (tested equal), so Sentences can build and test `cases.py --prices model --series <that file>` on it now, before any Train batch.
- Decided by Claude: the series of the fifth run stands in for the fit of record's until that has run; nothing is landed on main.

## The blind spots (R-996, R-997, 2 December): built, measured on the development set, run 46977256024 started
His word "(a)": the four faults of the price that Opus found in R-947's ten largest no-fault moments (`docs/opus/r947-moments.md`) are mended before
round 2's checkpoint, as candidates. Engine files on `round2-reading` 58b5bfdf: `features.py` (five columns in the win model's table, `blind-cover`),
`model.py` (`_SIXTH`: six variants, 65 in all). Nothing a play is built from; the record (`model.RECORD`) is untouched.

**Blind spot 3 checked first: the Lord's health was not blank.** `lord_health_diff` is always rebuilt from the replay's damage on the Lord (`lord.py`),
whether gvg.report has a health estimate or not; `lord_hp_gr_diff` (gvg.report's, in the wide set) reads a full Lord where it has none. One v Team
9fb1069f: rebuilt health 100% to 22:50, 97% at 22:55, 77, 47, 1 at 23:10: the Lord died from full in 20 s, so health cannot say it sooner; what could
is position (four of Team within 1,500 of him from 22:45, eight by 23:05). Dz v hook dbdba26a: rebuilt 97% at 8:25, 81 at 8:40, 54 at 8:55, 41 at
9:00 (gvg.report's 94, 69, 36, 17: the rebuild runs 15 to 25 points high in the last 20 s), the guard dead, and the price held 94 to 96%: both health
inputs were there and carried little. The root is the one of "The third set": a rare low value joined to its neighbour's step.

| Input (`features.PRICE_CANDIDATES`) | What it reads |
|---|---|
| `alive_after_res_diff` | Own minus enemy players as they will stand after the next base res if nobody else dies: the living and the dead under 60% death penalty; from 26:00 the living alone |
| `morale_certain_diff` | Morale with the holder's next boost already in it (`boost_gain`) wherever the other team's flag cannot reach the stand before the boost (the scoreboard's flag time, as `boost_near`, at any distance to the boost); otherwise morale as it is |
| `lord_kill_s_diff` | The seconds each Lord has left with the damage dealers standing at him now (within 2,000, as `pit_pressure_diff`): his health over their build's measured Lord damage a second times the share of its damage dealers there; to 120 s, 120 with nobody at him; own less enemy |
| `lord_help_s_diff` | The seconds until the defending team has as many players at its Lord as the enemy has there (the run of the last defender needed; a dead one waits for the base res); 0 where they are there or nobody attacks |
| `lord_att_monks_diff` | Backline monks standing at the enemy's Lord with a damage dealer ("3 damage and a monk") |

**The variants, each on the record (`the wide set`, refitted in the run as the line):** `the numbers after the res` (the input, players alive beside the
seconds to the res, the seconds to the res in steps near it: 5, 10, 15, 20, 30, 45, 60, 90); `a certain boost counted` (in morale's place) and `a
certain boost beside morale`; `the Lord's health in its own steps` (no new input: both health readings in twelve given steps); `the Lord under threat`
(the three Lord inputs, the seconds left beside the seconds of help and beside the guard dead); `the blind spots together` (all but "beside morale").

**Against the raw record (R-707; `python3 features.py blind-cover`, the development set's 82 matches)**
- The res: of 762 dead players said to come back at the last reading before a res, 689 (90%) are alive in the track 5 s after it; of 40 at 60%, 2.
- A certain boost: read certain, it landed (no cap by the other team before it) in 1,810 of 1,827 readings 0 to 30 s off, 348 of 360 at 30 to 60 s, 21
  of 22 beyond; read as one that can be stopped, in 49%, 60% and 37%. Certain beyond 60 s is rare (22 readings).
- The Lord, dead within 60 s, by the seconds left, help and guard: under 15 s with help later 41% (guard dead, 232 readings) and 46% (guard alive, 98);
  15 to 30 s with help later 55% and 25%; 30 to 60 s with help later 38% and 7%; help in time 1 to 12% in every band but under 15 s (10%, 22%).
- At the faults: Book v Fun 1:50, players alive +3 for Fun and after the res 0; One v Team, One's Lord 44 s left from 22:40, 29 at 22:55, 10 at 23:05;
  RACK v OG, the boost reads certain from 6:40, not 6:07 (RACK could still have run a flag from its spawn until then, by the scoreboard's flag time):
  17 s before it lands, so that step moves and may not shrink. Each column mirrors at every reading (12 matches).
- A caution: the seconds left take no account of the pit's NPCs (Dz's five at hook's guarded Lord read 19 to 31 s for a Lord never hurt); the fit reads
  the guard beside it. The rebuild's health is used, so the seconds run long at the very end (Dz v hook).

**The run:** 46977256024 ("Price candidates", ref `round2-reading` 58b5bfdf; 7 candidates, 70 fits). To be read as the fifth run was: each against the
line whole, to 26:00 and 26 to 28, paired by match, with the stand-in; then each fault's own check (the step of the chance at every res and boost in
the series; the chance against the Lord's seconds left before every Lord kill). Kept: what is not worse than the line clear of nought and mends its
check; the kept go into the fit of record at the checkpoint (R-983). Not tested as a fit here (no prepared tables on this computer): the variants'
columns, pairs and steps were checked as code.
- Decided by Claude: "at the Lord" is within 2,000 of him (the radius `pit_pressure_diff` already uses); a damage dealer is every player who is not a
  backline monk; help is counted to as many defenders as attackers; both readings to 120 s; the steps of each input; the boost is certain by the
  scoreboard's flag time at any distance, not only inside 30 s.

## The sixth run (run 46977256024, 2 December; success; artifact `price-candidates`): read
Seven candidates, each read mirrored, 1,005 matches with a winner, the same readings every 15 s to 28:00 (55,422; a scratch script on the artifact's
series, no fit). Gains are over the wide set as refitted in this run (0.3432 whole), paired by match (* = clear of nought; 90% range from drawing
matches again). The "decisive moments" are the 60 s before a Lord kill, a backline monk's death, a base res and a boost (asked for by the coordinator).

| Candidate | Whole | To 26:00 | 26 to 28 | Before a Lord kill | Before a monk's death | Before a base res | Before a boost | Lurches of 30+ in 10 s |
|---|---|---|---|---|---|---|---|---|
| The stand-in | -0.0163* | -0.0151* | -0.0951* | -0.0354* | -0.0285* | -0.0145* | -0.0167* | 0 |
| The wide set (the line) | 0.3432 | 0.3448 | 0.2416 | 0.1020 | 0.2468 | 0.3535 | 0.2769 | 369 |
| The numbers after the res | +0.0002 | +0.0000 | **+0.0135*** (+0.0033 to +0.0231) | +0.0017 | +0.0005 | +0.0002 | +0.0005 | 366 |
| A certain boost counted | **+0.0006*** (+0.0002 to +0.0010) | **+0.0006*** | -0.0015 | +0.0008 | +0.0004 | +0.0006* | **+0.0017*** (+0.0008 to +0.0029) | 376 |
| A certain boost beside morale | +0.0000 | +0.0000 | +0.0005 | +0.0002 | +0.0003 | +0.0002 | +0.0005 | 358 |
| The Lord's health in its own steps | -0.0000 | -0.0000 | +0.0008 | -0.0001 | -0.0001 | -0.0002* | -0.0000 | 378 |
| The Lord under threat | -0.0004 | -0.0003 | -0.0037 | +0.0007 | +0.0002 | -0.0002 | -0.0009* | 376 |
| The blind spots together | +0.0004 | +0.0002 | +0.0111 (-0.0016 to +0.0235) | **+0.0040*** (+0.0013 to +0.0064) | +0.0012* | +0.0002 | +0.0011 | 386 |

**Each fault's own check (the chance of the team named, the wide set then the candidate)**
- *The res.* Book v Fun, Fun: 97, 96 at 1:50 and 1:55, 72 at 2:00, 10 at 2:20; with the numbers after the res 97, 96, 72, 12. MBP v Dz, MBP at 5:15
  and 5:55: 70, 64 for 68, 61 (49 at the res either way). cope v Fun, Fun at 1:05 and 1:55: 89, 64 for 86, 60 (48 at the res). **Not mended**: two to
  four points of a fall of twenty to forty. Across every res the chance moves 3.24 points on average for 3.12, and by 15+ at 201 for 220. Its clear gain is
  elsewhere, in the last two minutes (the seconds to the res in given steps tell the fit that no res is left).
- *A certain boost.* RACK v OG, RACK: the wide set 60 at 6:35, 54 at 6:40 and 6:55, 23 at 7:00; counted, 60 at 6:35, **15 at 6:40**, 15 at 6:55, 21 at
  7:00. The boost is priced when it becomes certain, 17 s sooner, as the measurement said it would be; the step is not smaller, it is earlier (and
  larger: 45 points for 31). Across every boost the chance moves 2.34 for 2.67, by 15+ at 50 for 72. **Mended as built** (certain by the flag's time,
  not from the dropped flag at 6:07). Beside morale it does nothing: the fit keeps morale.
- *A Lord kill under way.* One v Team, One, 22:45 to 23:10: the wide set 95, 96, 91, 88, 73, 57; the Lord under threat 96, 96, 93, 90, 77, 63; the
  health's steps 95, 96, 92, 87, 68, 54. Dz v hook, Dz, 8:20 to 9:00: 96 to 97 throughout for every candidate. **Not mended by either.** His point
  (R-997) is not answered by this build.

**Read**
- **Kept, to be put to him: `a certain boost counted`** (not worse anywhere clear of nought, a clear gain whole and before a boost, its check mended as
  built) and **`the numbers after the res`** for the last two minutes alone (+0.0135*, level elsewhere), with the plain statement that it does not
  mend the res fault it was built for. Not kept: a certain boost beside morale, the Lord's health in its own steps (nothing either way), the Lord
  under threat (level to slightly worse, clear before a boost).
- **Together** is the best in the 60 s before a Lord kill (+0.0040*) and a monk's death (+0.0012*) and not told apart from the line elsewhere; it
  lurches a little more (386 for 369). No candidate reduces the lurches; the stand-in has none because it knows less.
- **Why the res and the Lord are not mended (a reading, not yet tested).** The dev-set measurement shows the signal is there (a Lord with help later
  than his seconds left and no guard died within 60 s in 38 to 55% of readings). The fit does not use it: each input enters as one added part beside a
  position already at 95% on morale and kills (some three in log odds), the inputs are differences of the two Lords (a guarded Lord with five at him
  reads like a dying one), and the state is rare. The same holds for players alive three up 5 s before the res. An added input of this size cannot
  carry a state that should overrule the rest.
- **The next build, not started (his word first, R-996 stands):** read the state itself, one input with its own steps and no difference of the two
  Lords: "this Lord dies before help comes" (his seconds left under his help's seconds, with the guard dead or not, by gvg.report's health where it has
  one); and for the res, players alive replaced by the numbers after the res inside the last 10 to 15 s before it, not set beside them. Tested the
  same way, with the six moments as the check.
- Decided by Claude: the decisive moments are read at 60 s before each event on the 15 s grid; a lurch is 30+ points over 10 s on the 5 s grid.

## What follows
1. Trial 46921147583 read (do plays move); `price-switch` to main at the coordinator's go and the fit of record; Sentences' and Opus's parts of the switch (above). Was: his word on the price: the wide set, or the wide set blended with the stand-in (HANDOFF, "Open for Denning"); then the switch, once (R-946): the fit of record, the win model mirrored in
   `cases.py`'s price, the plays compared with the run before; the worked examples, Time X and Time Y follow it (Sentences).
2. The last minutes' view (R-977), on the round's list after the switch. The opening cap's fix with round 2's Phase B (R-969).
3. Then R-947's check (faults against the gap) and the exact-second read of R-967 if the 30 s grid is too coarse.
