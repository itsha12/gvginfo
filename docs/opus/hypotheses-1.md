# Denning's four hypotheses, tested on their direct results (2026-12-04)

Read only, on stored batch 18 data (the 1,007 counted matches, main's engine code, the held-out price series of calibration
970818d5); nothing was fitted and nothing run on GitHub. Directed by Fable Analysis 11; measured by Opus Builder A2.
Rulings applied: R-1036 (damage in H1), R-1037 (the usual flagger in H1). Scripts and raw outputs are kept beside the session notes
(`hypotheses-results/`), not in the repository.

Common rules: every figure gives its cases and matches; ranges are 90%, from drawing whole matches again (1,000 draws); the
no-information check shuffles the label being tested inside the cells held alike (200 shuffles); "too few" under 15 cases a
side. The steady price is the median of seven 5 s readings of the held-out price; past a match's end its result stands in.
The cut points below marked "Claude's" are choices Fable Analysis may overrule.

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

## Job 0b. Is the price fair after a death, by who died?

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
  the result.
- The res clock: flat in both outcomes.

### Who died by how long he was down, and the whole cost (Job 0c)

Time down = the seconds from the death to the first second he is alive again (raised in the fight or at the base); a player
never raised before the match's end is a band of his own. Job 0c = the steady price 10 s before less 90 s after. Time down is
known only afterwards: a monk stays down long partly because the fight went badly, so the long-down rows carry the cost of
that whole spot.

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

Every kill attempt of main's `execution.attempts` (31,667 in 1,006 matches); killed = the record's `killed`; the target's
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

- No-information ranges are within ±2.7 points everywhere.
- Inside one match (same attacking team, two targets in different bands within 3 minutes, 71,198 pairs): the lower-morale
  target was the one that died in 58.6% of split pairs (56.4 to 60.6; no information 48.8 to 51.2). A boosted target against
  one at 0: 400 against 376, no edge.
- Holds: the kill share rises step by step with death penalty, about two thirds of the raw rise survives holding the fight
  state, and it survives the pairs. The boost's protection is not seen once the fight state is held.
- Limits: an attempt is also told by a burst that takes two thirds of a hurt player's health, which a lower ceiling meets
  more easily; some records show health 0% at the first big hit and the target living.

## H4. A flag run through eight when two or more down and stuck in base

A run = a flag life from the pickup at the own spawn (`Moments.flag_lives`), read at the second its carrier first stands
outside his home (10,307 runs). Stuck in base = `features._fight_base` -1. Through eight (Claude's) = more than half of the
enemy's living main group within a spell range of a drawn flag run of the team's side. Run time (Claude's) = the side's
shortest drawn flag run walked at the carry speed. 39 of the 69 runs of the case leave within 90 s of the match's end, so the
table keeps runs and spots with 90 s or more left.

| runs | cases (matches) | runner died, % | in within run time + 30 s, % | in at all, % | returned, % | team deaths in 90 s |
|---|---|---|---|---|---|---|
| two or more down, stuck in base | 30 (30) | 13 | 67 | 70 (57 to 83) | 27 | 2.60 (1.97 to 3.20) |
| of them through eight | 24 | 12 | 62 | 67 | 29 | 2.54 |
| every other run | 10,013 (1,006) | 5 | 73 | 84 | 13 | 0.62 |
| two or more down, not stuck | 187 (149) | 14 | 50 | 64 | 33 | 1.77 |
| stuck, not two down | 169 (123) | 9 | 73 | 82 | 15 | 1.35 |
| same spot, nobody running within 30 s | 650 spots (398) | | | | | 2.77 (2.55 to 3.00) |

- The flag gets in less often than runs in general (-14 points; no information -11 to +9), about as often as other runs made
  two down. The deaths belong to the spot: a team in it that does not run loses as many.

### H4b. Two or more away on a split, not answered

The spot: the team's `main_diff_smooth` -2 or worse with its `split_diff_smooth` +2 or more (own less enemy players on a split),
one case per stretch; 2,066 spots with 90 s or more left. Side 1: a run leaves while the spot holds. Side 2: the run leaves
after the other team answers (the main fight no longer two down, the split still out), within 90 s.

| side | cases (matches) | runner died, % | in in time, % | in at all, % | team deaths in 90 s |
|---|---|---|---|---|---|
| 1. run while unanswered | 298 (200) | 8 | 72 | 81 | 0.96 (0.81 to 1.11) |
| 2. run after the answer | 463 (268) | 4 | 78 | 87 | 0.58 (0.49 to 0.69) |
| 3. no run within 90 s | 996 (451) | | | | 1.35 |

- Side 1 less side 2: runner died +3.6 points (+0.9 to +6.5; no information ±3.0), in at all -6.3 (-10.8 to -1.8; no
  information ±5.0), deaths +0.37 (+0.21 to +0.55; no information ±0.15). Through eight makes no visible difference.
- At price 35 to 65 (51 against 60 runs) the flag gets in as often (88% each); the deaths +0.46 (+0.05 to +0.90) at the edge.
- Side 2's 90 s include the time before its run, fought two down. What became of the split is not read here.

## H1. Two of their damage dead: stay, run on the 8 monk, or run on a damage dealer

Damage (R-1036) = not a healer and not a Ritualist; the usual flagger who is a damage dealer runs on a damage (R-1037). A
moment = the first second two or more of the other team's damage are dead at once; the call = who first picks up the team's
flag in the next 30 s; the 8 monk = party slot 8 (`data/matches`) and a backline monk by his bar. 1,612 moments in 739 matches
with 90 s or more left. Held alike: the flag's state (at the spawn, a runner out, own cap just landed) and the price band.

| call | cases (matches) | kills in 90 s | own deaths | own flag in, % | price 90 s on |
|---|---|---|---|---|---|
| nobody carries | 1,265 (650) | 2.62 (2.51 to 2.74) | 0.19 | 22 | +0.6 |
| the 8 monk | 89 (75) | 2.51 (2.13 to 2.88) | 0.13 | 71 (63 to 79) | +1.5 |
| a damage dealer | 194 (157) | 1.46 (1.28 to 1.66) | 0.19 | 80 (75 to 84) | +0.3 |
| the usual flagger, not a damage dealer | 21 (21) | 1.95 | 0.29 | 71 | +1.8 |

- Held alike, less a damage dealer: nobody carries +1.05 kills (+0.81 to +1.29; no information ±0.30), the 8 monk +0.97
  (+0.57 to +1.38; no information ±0.48); own deaths no different; the 8 monk's flag in -8 points (-17 to +0.3).
- Price 90 s on: nobody carries +1.3 (+0.0 to +2.6), the 8 monk +1.8 (-2.0 to +4.6): not clearly better.
- The call is read after the moment and only the flag's state and the price band are held: teams that stay may be those whose
  fight is going well.

## H3. Capping first as eight in the first two minutes against seven with one back

The opening as main's `jobs.opening` reads it; eight at the stand against seven with one back at home (127 cases in 127 matches) or
with one waiting at the flag spawn (100). Cap first = the eight cap within 2:00 and before the seven.

| call | cases | flag lead at 5:00 | boosts by 5:00, own v theirs | deaths by 5:00, own v theirs | price at 5:00 less at the meeting |
|---|---|---|---|---|---|
| one back: cap first | 16 | +0.52 | 0.62 v 0.25 | 1.9 v 4.3 | +3.5 |
| one back: hold, cap second | 102 | -0.13 | 0.18 v 0.34 | 2.4 v 2.5 | +0.7 |
| waiting at the spawn: cap first (too few) | 10 | +0.35 | 0.5 v 0.4 | 1.8 v 2.9 | +4.2 |
| waiting at the spawn: hold, cap second | 84 | -0.16 | 0.19 v 0.36 | 2.5 v 2.6 | +1.6 |

- Too few to rate; the cases point against the hypothesis, and the fight decides most of them. Caps recorded with no player
  are dropped by the engine until R-969's fix (76 matches), which may move some first caps.
