# Denning's four hypotheses, tested on their direct results (2026-12-04)

Read only, on stored batch 18 data (the 1,007 counted matches, main's engine code, the held-out price series of calibration
970818d5); nothing was fitted and nothing run on GitHub. Directed by Fable Analysis 11; measured by Opus Builder A2.
Rulings applied: R-1036 (damage in H1), R-1037 (the usual flagger in H1). Scripts and raw outputs, with ten random cases a side
and every case of a small row, are kept beside the session notes (`hypotheses-results/`), not in the repository. Each hypothesis
is set out in paraphrase.

Common rules: every figure gives its cases and matches; ranges are 90%, from drawing whole matches again (1,000 draws); the
no-information check shuffles the label being tested inside the cells held alike (200 shuffles); "too few" under 15 cases a
side. The steady price is the median of seven 5 s readings of the held-out price; past a match's end its result stands in.
Cut points marked "Claude's" are choices Fable Analysis may overrule. A verdict is a reading of the data, not advice.

| hypothesis | verdict |
|---|---|
| H2. A spike on a target on death penalty kills more often than one on a boosted target | holds (for death penalty; the boost gives no protection once the fight is held) |
| H1. Two of their damage dead: staying, or running on the 8 monk, beats running on a damage dealer | holds on kills; the 8 monk's flag gets in less often |
| H4. Running a flag through eight when two or more down and stuck in base | leans (the flag in less often than runs in general, not than other runs two down; no extra deaths) |
| H4b. Running through eight while two or more are away on an unanswered split | leans overall; does not hold in his own picture (all eight alive, down only by the split) |
| H3. Capping first as eight in the first two minutes against seven with one back | too few |
| H5. A runner on death penalty dies more often on the run, and the flag is lost with him | holds |
| Job 0. Does the price treat every death the same? | the price is fair on average; a monk down long, and a monk with no res ready, cost more |

## Job 0. Does the price treat every death the same?

The fall of a death = the dying team's steady price 10 s before it less its steady price 20 s after (points; positive = it
fell). 16,858 deaths in 1,004 matches: 8,149 single deaths; 3,081 groups (deaths within 10 s of another of the same team)
holding 8,709 deaths, reported apart. Who died: a backline monk (by his bar, `common.monk_kind`; a monk who was also the
flagger counts as a monk, 46 cases), the team's main flagger (most carrying seconds on his team), any other player. Death
penalty bands (Claude's): 0 or a boost, -1 to -15, -16 to -30, below -30. 5,051 single deaths come with the price already
under 20%, where a death moves it less than a point, so each table is given for all single deaths and for the price 20 to 80
before (2,067 deaths, 473 matches).

| row | all single deaths: fall | price 20 to 80: fall |
|---|---|---|
| backline monk | +3.1 (+2.7 to +3.4) [2,461] | +8.3 (+7.2 to +9.3) [581] |
| the team's main flagger | +2.7 (+2.3 to +3.2) [1,049] | +7.1 (+5.8 to +8.5) [262] |
| any other player | +2.8 (+2.6 to +3.0) [4,639] | +6.9 (+6.3 to +7.4) [1,224] |
| death penalty 0 or a boost | +3.3 [4,970] | +7.3 [1,496] |
| -1 to -15 | +2.7 [1,845] | +8.4 [381] |
| -16 to -30 | +1.4 [774] | +5.7 [131] |
| below -30 | +1.3 [560] | +3.7 [59] |
| base res in 20 s or less / 20 to 60 / over 60 | +1.4 / +2.5 / +3.6 | +3.9 / +6.3 / +9.1 |
| team alive after: 7 / 6 / 5 or fewer | +3.7 / +1.9 / +0.4 | +7.8 / +5.6 / +2.6 |

- Who died: the spread between rows is 0.4 points over all (no information 0.1 to 0.7) and 1.4 at price 20 to 80 (no
  information 0.3 to 2.1): the same within a point.
- Death penalty: 2.0 points over all (no information 1.4 to 2.1, so mostly the price before) and 4.7 at price 20 to 80 (no
  information 0.6 to 4.2, at the edge): a death on heavy death penalty moves the price less.
- The res clock (spread 5.2 against 0.9 at price 20 to 80) and the players left alive (5.2 against 1.6) move the fall most.
- Groups, fall per death: 2 deaths +2.0, 3 deaths +1.5, 4 or more +1.0.
- Which inputs carry the fall (each term's change in log odds, own less theirs, halved): a monk's death -0.83 in all (kills
  -0.52, Lord -0.24, flag -0.10), another player's -0.61 (kills -0.38, Lord -0.13, flag -0.10). The monk's extra is
  monks_alive_diff, monk_dp_diff and Lord health lost in the window.

### Job 0b. Is the price fair after a death, by who died?

From the steady price 20 s after each single death: the match result less it (the ruler), the price 90 s further on less it,
and the team's own deaths in the 90 s after the death.

| who died | ruler, all | price 90 s on, all | own deaths in 90 s, all | ruler, start 20 to 80 |
|---|---|---|---|---|
| backline monk | -0.65 (-1.80 to +0.42) | +0.24 | 2.01 (1.92 to 2.10) | -1.3 (-5.4 to +2.8) [491] |
| the team's main flagger | -1.29 (-2.84 to +0.30) | -0.25 | 1.87 | -4.1 (-9.0 to +1.4) [223] |
| any other player | -0.27 (-1.36 to +0.83) | +0.18 | 1.73 (1.66 to 1.79) | -0.4 (-3.2 to +2.8) [1,103] |

- Monk less other: the ruler -0.38 (-1.79 to +0.95; no information -1.15 to +1.16), the price 90 s on +0.06: the price is
  fair after a monk's death. Own deaths in 90 s +0.28 (+0.18 to +0.38; no information +0.02 to +0.18): a team that loses a
  monk loses more players after it, and the price already carries it.
- Death penalty: the price 90 s on drifts down after a death on heavy death penalty (-0.90 at -16 to -30, -0.76 below -30;
  spread 1.46 against no information 0.20 to 1.06); the ruler stays inside no information. A slow price, not a wrong one by
  the result. The res clock: flat in both outcomes.

### Who died by how long he was down, and the whole cost (Job 0c)

Denning's guess: a monk who cannot be raised costs more than a damage dealer down as long. Time down = the seconds from the
death to the first second he is alive again (raised in the fight or at the base); a player never raised before the match's end
is a band of his own. Job 0c = the steady price 10 s before less 90 s after. Not checked: time down is known only afterwards,
and a monk stays down long partly because the fight went badly, so the long-down rows carry the cost of that whole spot.

Backline monk less any other player, price 20 to 80 before (90% range; no information = who died shuffled inside price bands):

| outcome | under 15 s | 15 to 45 s | 45 to 90 s | over 90 s |
|---|---|---|---|---|
| fall, 10 s before less 20 s after | -0.4 | +2.4 (+0.1 to +4.6) | +5.6 (+2.6 to +8.3); no information ±2.5 | +6.3 (+2.6 to +10.0) |
| own deaths in 90 s | +0.07 | +0.20 | +0.70 (+0.31 to +1.07); no information ±0.33 | +0.63 |
| Job 0c | -2.1 | -0.4 | +5.0 (-0.1 to +9.9) | +8.7 (+1.8 to +15.8) |
| deaths (monk / other) | 323 / 587 | 139 / 302 | 73 / 229 | 17 / 86 |

- A monk down 45 s or more costs clearly more than another player down as long, in the price's fall, in the deaths that
  follow and over the whole 90 s; a monk raised within 15 s costs no more than anyone. The ruler shows no gap in any band.
- With no res ready at the death, the ruler after a monk's death is -3.1 against another player's (-5.5 to -0.9; no
  information -2.1 to +1.8; -15.6 on 65 monk deaths at price 20 to 80): the one place a monk's death looks underpriced.
- Job 0c by who died, without time down: monk +2.9, flagger +3.0, other +2.7 over all; +7.2 / +8.5 / +6.5 at price 20 to 80.
  Monk less other +0.2 and +0.7, inside no information.

## H2. A spike on a target on death penalty kills more often than one on a boosted target

Hypothesis: spiking a player at -30% death penalty leads to a kill more often than spiking one at +10% morale.
**Verdict: holds for death penalty; the boost's protection is not seen once the fight state is held.**

Count: every kill attempt of main's `execution.attempts`, 31,667 in 1,006 matches; killed = the record's `killed`; the target's
morale at the first big hit (`state.morale`, agreeing with the record's `state.ceiling` on every attempt). Held alike: the
attacker's fight state (the table's `fight_state`, thirds of the attempts: Claude's cut points +0.02 and +0.16), numbers at the
main fight, a backline monk target, the target team's backline monks alive, the minute in fives.

| target's morale | attempts (matches) | kill share, % | less the 0 band, fight state held | less the 0 band, all held |
|---|---|---|---|---|
| boosted | 4,888 (658) | 22.1 (20.8 to 23.4) | -0.2 (-1.5 to +1.0) | +0.4 (-1.3 to +1.9) |
| 0 | 15,281 (1,006) | 28.4 (27.4 to 29.3) | | |
| -1 to -15 | 7,011 (957) | 40.1 (38.8 to 41.4) | +6.1 (+4.9 to +7.3) | +7.1 (+5.8 to +8.3) |
| -16 to -30 | 2,872 (719) | 45.8 (43.8 to 47.7) | +9.0 (+7.1 to +11.1) | +11.3 (+9.3 to +13.1) |
| below -30 | 1,615 (445) | 55.2 (52.9 to 57.9) | +16.0 (+13.9 to +18.5) | +18.6 (+15.8 to +21.9) |

- No information: within ±2.7 points everywhere.
- Inside one match (same attacking team, two targets in different bands within 3 minutes, 71,198 pairs): the lower-morale
  target was the one that died in 58.6% of split pairs (56.4 to 60.6; no information 48.8 to 51.2). A boosted target against
  one at 0: 400 against 376, no edge.
- About two thirds of the raw rise survives holding the fight state; the rest was teams on death penalty losing the fight.
- Not checked: an attempt is also told by a burst that takes two thirds of a hurt player's health, which a lower ceiling meets
  more easily; some records show health 0% at the first big hit and the target living.
- *The burst rule, checked on 5 December (H2c, `hypotheses-6.md`): on the 400+ spikes alone, the same damage on any target, H2 holds and is
  larger (+10.5, +14.5 and +23.9 points by band, everything held).*

## H1. Two of their damage dead: stay, run on the 8 monk, or run on a damage dealer

The 8 monk's flag result is withdrawn: see `h1-flag-by-stand.md`.

Hypothesis: when two of the other team's damage dealers are dead, staying to kill, or running the flag on the 8 monk, is better
than running it on a damage dealer. **Verdict: holds on kills, also with the fight held alike; the 8 monk's flag gets in less
often than a damage dealer's.**

Count: damage (R-1036) = not a healer and not a Ritualist; the usual flagger who is a damage dealer runs on a damage (R-1037). A
moment = the first second two or more of the other team's damage are dead at once; the call = who first picks up the team's
flag in the next 30 s; the 8 monk = party slot 8 (`data/matches`) and a backline monk by his bar. 1,612 moments in 739 matches
with 90 s or more left (891 with less left out, mostly end-of-match collapses).

| call | cases (matches) | kills in 90 s | own deaths | own flag in, % | price 90 s on |
|---|---|---|---|---|---|
| nobody carries | 1,265 (650) | 2.62 (2.51 to 2.74) | 0.19 | 22 | +0.6 |
| the 8 monk | 89 (75) | 2.51 (2.13 to 2.88) | 0.13 | 71 (63 to 79) | +1.5 |
| a damage dealer | 194 (157) | 1.46 (1.28 to 1.66) | 0.19 | 80 (75 to 84) | +0.3 |
| the usual flagger, not a damage dealer | 21 (21) | 1.95 | 0.29 | 71 | +1.8 |

Held alike: the fight state at the moment (H2's thirds), their damage dead (two; three or more), own alive (8 / 7 / 6 or fewer),
theirs alive (6 or more / 5 / 4 or fewer), the minute in fives (Claude's bands); then also the flag's state (at the spawn, a
runner out, own cap just landed) and the price band. Each call less a damage dealer:

| comparison | kills in 90 s | own deaths | own flag in, points | price 90 s on |
|---|---|---|---|---|
| nobody carries, the fight held | +1.18 (+0.94 to +1.45); no information ±0.3 | +0.04 | -60 | +0.6 (-1.4 to +2.2) |
| the 8 monk, the fight held | +1.10 (+0.71 to +1.55); no information ±0.5 | 0.00 | -14 (-25 to -3); no information ±12 | +1.4 (-2.8 to +4.9) |
| nobody carries, all held | +1.28 (+1.02 to +1.61) | +0.05 | -61 | +1.3 (+0.2 to +3.0) |
| the 8 monk, all held | +1.19 (+0.65 to +1.76) | +0.04 | -16 (-28 to +1) | +1.4 (-3.4 to +5.7) |

- The 8 monk's kills gap survives holding the fight (+0.97 before, +1.10 after); so does staying's (+1.05 before, +1.18 after).
- The flag at the spawn alone gives the same: nobody carries +1.48 kills, the 8 monk +0.97 (+0.44 to +1.49), the fight held.
- The price is not clearly better within 90 s but for staying with everything held (+1.3, from +0.2).
- Not checked: the call is read after the moment; the fight beyond the cells above is not held.

## H4. Running a flag through eight when two or more down and stuck in base

Hypothesis: running a flag through the other team's eight when more than two players down and stuck in the base is less likely
to get in and more likely to cost deaths. **Verdict: leans.**

Count: a run = a flag life from the pickup at the own spawn (`Moments.flag_lives`), read at the second its carrier first stands
outside his home (10,307 runs). Stuck in base = `features._fight_base` -1. Through eight (Claude's) = more than half of the
enemy's living main group within a spell range of a drawn flag run of the team's side. Run time (Claude's) = the side's shortest
drawn flag run walked at the carry speed. 39 of the 69 runs of the case leave within 90 s of the match's end, so the table keeps
runs and spots with 90 s or more left.

| runs | cases (matches) | runner died, % | in within run time + 30 s, % | in at all, % | returned, % | team deaths in 90 s |
|---|---|---|---|---|---|---|
| two or more down, stuck in base | 30 (30) | 13 | 67 | 70 (57 to 83) | 27 | 2.60 (1.97 to 3.20) |
| of them through eight | 24 | 12 | 62 | 67 | 29 | 2.54 |
| every other run | 10,013 (1,006) | 5 | 73 | 84 | 13 | 0.62 |
| two or more down, not stuck | 187 (149) | 14 | 50 | 64 | 33 | 1.77 |
| stuck, not two down | 169 (123) | 9 | 73 | 82 | 15 | 1.35 |
| same spot, nobody running within 30 s | 650 spots (398) | | | | | 2.77 (2.55 to 3.00) |

- No information (the case's label shuffled inside bands of the minute): in at all -14 points against -11 to +9; deaths
  +1.98 against ±0.35.
- The flag gets in less often than runs in general, about as often as other runs made two down; the deaths belong to the
  spot, since a team in it that does not run loses as many.
- Not checked: nothing beyond the minute is held alike in the gap.

### H4b. Two or more away on a split, not answered

Hypothesis (his later picture): a team not really behind with two or more splitting should not run a flag through the other
team's eight, but wait for the split to be answered and run then. **Verdict: leans over all spots; does not hold in his own
picture (all eight alive on both teams, the main fight down only by the split).**

Count: the spot = the team's `main_diff_smooth` -2 or worse with its `split_diff_smooth` +2 or more (own less enemy players on a
split), one case a stretch (2,324 spots in 626 matches). Side 1: a run leaves while the spot holds. Side 2: the run leaves after
the other team answers (the main fight no longer two down, the split still out), within 90 s of the spot's start. Side 3: no
run in 90 s. Each run is counted once, under the latest spot that began before it; deaths are counted over the 90 s from the
runner's leaving (side 3 from the spot's start); only cases whose 90 s fall inside the match.

| pool, side | cases (matches) | runner died, % | in in time, % | in at all, % | team deaths in 90 s |
|---|---|---|---|---|---|
| all spots: 1. run while unanswered | 297 (199) | 8 | 72 | 80 | 0.97 (0.82 to 1.14) |
| all spots: 2. run after the answer | 366 (234) | 3 | 78 | 87 | 0.68 (0.58 to 0.80) |
| all spots: 3. no run | 996 (451) | | | | 1.35 |
| eight alive, down only by the split: 1. | 90 (77) | 4 | 82 | 90 | 0.69 (0.47 to 0.93) |
| eight alive, down only by the split: 2. | 127 (108) | 2 | 79 | 89 | 0.61 (0.43 to 0.82) |
| eight alive, down only by the split: 3. | 311 (228) | | | | 1.03 |

Side 1 less side 2, held alike on the price (20-point bands) and the minute (fives); no information = the side shuffled inside
those cells:

| pool | runner died, points | in at all, points | team deaths in 90 s |
|---|---|---|---|
| all spots | +4.4 (+1.6 to +7.4); no information ±2.9 | -6.5 (-11.2 to -1.8); no information ±5.4 | +0.33 (+0.16 to +0.53); no information ±0.2 |
| all spots, price 35 to 65 (51 v 50) | +6.2 (-2.2 to +14.9) | -3.7 (-17.6 to +10.5) | +0.39 (+0.01 to +0.93); no information ±0.45 |
| eight alive, down only by the split | +3.5 (0.0 to +7.2); no information ±3.3 | +1.5 (-5.9 to +10.0) | +0.14 (-0.18 to +0.43) |
| the same, price 35 to 65 (20 v 24) | 0 | -4.8 (-22.2 to +8.0) | +0.15 (-0.61 to +1.13) |

- Over all spots the run made before the answer gets in less often, costs the runner more often and the team more players;
  most of those spots have players dead as well as away.
- In his own picture the flag gets in as often either way and the deaths do not differ.
- Not checked: what became of the split (its kills, NPCs and deaths); the spot is taken from the table, not from a split play.

## H5. A runner on death penalty dies more often on the run, and the flag is lost with him

Hypothesis: a flagger on heavy death penalty should be replaced, because he is likely to die on the run and the team then loses
the flag as well as the death. **Verdict: holds.**

Count: the H4 runs, 10,307; the rates use the 10,043 with 90 s or more left (1,006 matches). The runner's morale at the second
he leaves (`state.morale`), in H2's bands. Held alike: the fight state (H2's thirds, the reading at the leaving), own alive
(8 / 7 / 6 or fewer), theirs alive (6 or more / 5 / 4 or fewer), most of their main group on the drawn flag run, the runner a
backline monk, the minute in fives (9,128 runs with a fight state reading).

| runner's morale | runs (matches) | runner died, % | in at all, % | in in time, % | returned, % | given he died: returned / not in, % |
|---|---|---|---|---|---|---|
| boosted | 1,317 (380) | 2.4 (1.6 to 3.1) | 85.5 | 76.2 | 10.4 | 55 / 71 (31 deaths) |
| 0 | 7,161 (1,006) | 4.7 (4.2 to 5.1) | 85.1 | 72.8 | 12.6 | 73 / 86 (334) |
| -1 to -15 | 1,163 (462) | 8.0 (6.7 to 9.4) | 79.9 | 70.1 | 17.6 | 77 / 95 (93) |
| -16 to -30 | 275 (166) | 12.7 (9.3 to 16.3) | 76.0 | 68.4 | 21.8 | 77 / 80 (35) |
| below -30 | 127 (82) | 17.3 (11.4 to 23.8) | 59.1 (51.1 to 66.7) | 49.6 | 35.4 | 68 / 95 (22) |

Each band less the 0 band, held alike (points; no information = the band shuffled inside the cells):

| runner's morale | runner died | flag in at all | returned |
|---|---|---|---|
| boosted | -0.3 (-1.4 to +0.8) | -3.5 (-5.6 to -1.4); no information ±1.9 | +1.6 (-0.3 to +3.7) |
| -1 to -15 | +3.9 (+2.4 to +5.6); no information ±1.3 | -6.6 (-8.6 to -4.3); no information ±1.9 | +5.9 (+3.6 to +8.4) |
| -16 to -30 | +7.6 (+4.5 to +11.3); no information -2.4 to +2.9 | -9.2 (-14.3 to -3.6); no information ±4.1 | +9.1 (+4.5 to +13.4) |
| below -30 | +13.2 (+6.8 to +19.9); no information -2.9 to +4.5 | -28.1 (-35.5 to -19.7); no information ±5.8 | +24.0 (+17.0 to +32.0) |

- Holding the fight barely moves the gaps (runner died +3.6 / +8.3 / +12.9 raw).
- Inside one match (the same team's runs on different runners in different bands, 8,920 pairs): where exactly one runner died,
  it was the lower-morale one in 64.1% (55.2 to 72.1; no information 44.3 to 55.3).
- The usual flagger (most carrying seconds on his team) alive and at -16 or worse when a run leaves: he ran anyway 191 times (90
  matches; runner died 14%, flag in 75%, returned 24%), somebody else ran 164 times (99 matches; 10%, 72%, 23%). Teams rarely swap
  him for death penalty: he ran 54% of runs at -16 or worse against 59% above it. The substitutes split by their own morale:

| the usual flagger alive at -16 or worse, who ran | runs (matches) | runner died, % | flag in at all, % | returned, % |
|---|---|---|---|---|
| the usual flagger anyway | 191 (90) | 14 (10 to 19) | 75 (68 to 80) | 24 (18 to 30) |
| a substitute at 0 or boosted | 75 (47) | 9 (3 to 17) | 75 (65 to 83) | 21 (13 to 31) |
| a substitute on any death penalty | 89 (64) | 11 (6 to 17) | 70 (61 to 77) | 25 (18 to 33) |

  A substitute with no death penalty dies less often than the usual flagger at -16 or worse (9% against 14%), but the ranges
  overlap and the flag gets in as often (75% each): on these few runs the swap's gain is not shown, though it points his way.
- Not checked: a boosted runner's flag gets in 3.5 points less often than one at 0 once held, which is not explained here.

## H3. Capping first as eight in the first two minutes against seven with one back

Hypothesis: capping first in the first two minutes as eight, when the other team has a player waiting back, lowers the win
chance. **Verdict: too few.**

Count: the opening as main's `jobs.opening` reads it; eight at the stand against seven with one back at home (127 cases in 127
matches) or with one waiting at the flag spawn (100). Cap first = the eight cap within 2:00 and before the seven.

| call | cases | flag lead at 5:00 | boosts by 5:00, own v theirs | deaths by 5:00, own v theirs | price at 5:00 less at the meeting |
|---|---|---|---|---|---|
| one back: cap first | 16 | +0.52 | 0.62 v 0.25 | 1.9 v 4.3 | +3.5 |
| one back: hold, cap second | 102 | -0.13 | 0.18 v 0.34 | 2.4 v 2.5 | +0.7 |
| waiting at the spawn: cap first (too few) | 10 | +0.35 | 0.5 v 0.4 | 1.8 v 2.9 | +4.2 |
| waiting at the spawn: hold, cap second | 84 | -0.16 | 0.19 v 0.36 | 2.5 v 2.6 | +1.6 |

- No ranges and no no-information check at this size; every cap-first case is listed in the raw output. The cases point against
  the hypothesis, and the fight decides most of them.
- Not checked: nothing is held alike. Caps recorded with no player are dropped by the engine until R-969's fix (76 matches),
  which may move some first caps.
