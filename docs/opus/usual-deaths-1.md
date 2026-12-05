# The usual-deaths yardstick: how many deaths a team on given terms usually takes (2026-12-05)

Read only, on stored batch 18 data: the 1,007 counted matches, main's engine code at b4d882f6, and the batch's stored tables.
- Nothing was fitted into the engine, nothing ran on GitHub, and no term was added.
- Specified by Fable Analysis 12 (the specification: count first, 30 s windows, the team's own deaths, the terms only, version B with monk energy). Read by Fable Analysis 13; measured by Opus Builder C2.
- Scripts, tables and full outputs are kept beside the session notes (`hypotheses-kit/`: `ud_ex.py`, `ud.py`, `ud_why_ex.py`, `ud2.py`; `results/ud.txt`, `ud2.txt`, `ud15.txt`), not in the repository.
- No report line is proposed here.

Common rules:
- Every figure is held out: each window's usual deaths come from a model fitted on the other nine groups of matches (`cache.FOLDS` = 10, `cache.fold_of`), never its own.
- Ranges are 90%, from drawing whole matches again (1,000 draws); for the check by guild, from drawing guilds again.
- Cut points are Claude's unless they come from the specification; Fable Analysis may overrule any.
- A figure here is a reading of the data, not advice.

| check | result |
|---|---|
| 1. True on unseen matches | holds: calibrated in all ten bands; 25.0% of the deviance explained; per team per match, deaths correlate with usual deaths at 0.77 |
| 2. Not luck (a guild's odd matches against its even ones) | holds: 0.67 (0.54 to 0.84). But a guild's own death rate is as stable without the terms (0.73) |
| 3. It is execution (the gap against the report's missed saves) | **fails**: -0.05 per kill attempt faced, +0.04 per death. The mix of whys is flat across the gap |
| 4. No information (terms shuffled within the minute band) | holds: 0.1% of the deviance explained, flat calibration |
| 5. Against H2's route (the usual kill share of each spike faced) | ties per match (0.77 against 0.76). Parts with the number of spikes faced |
| 6. Sizes | middle gap 1.5 deaths a match (about 5 points); 0.4 deaths a two-minute stretch (1.4 points) |
| The other team's strength (a test only) | moves the gap from +0.23 a window (weakest fifth) to -0.06 (strongest) |
| Calibration inside cells | holds for teams down one and down two or more at all five places; one cell off |
| The grid moved 15 s | changes nothing that matters; the grid stays from 0:00 |

**What is true today.**
- A team's deaths in a fight can be set against the usual for teams on its terms: "took 6 deaths where teams on these terms usually take 3.5".
- How many of those deaths had a save open and missed is recorded, by kind (section 3).
- Whether the misses may be called the reason is not shown: check 3 fails. It waits for the next measurement, the cost of each kind of missed save (H35).

## The yardstick

- **Window:** 30 s, on a grid from 0:00, kept where the two main groups are in one fight at its first second.
  - The main fight at second t is the largest group of `Moments.fights(t)` that holds both teams and at least half of each team's living main team (`Moments.main_team`). This is the test `Moments._numbers` puts to one team, put to both.
  - Windows with under 90 s of the match left are kept apart.
- **Outcome:** the team's own deaths in the window. A death counts if the player stood in the main fight at a 2 s reading 1 to 5 s before he died, wherever the fight had moved. Deaths away from it (a flagger, a split) are out; the count of deaths anywhere is given beside it.
- **Terms at the window's first second, for the team and for the other team:**

  | term | bands | reading |
  |---|---|---|
  | players at the main fight | 4 or fewer, 5, 6, 7, 8 | the same group, so the term and the outcome agree on who is in the fight |
  | death penalty, the team's sum | 0; -1 to -30; -31 to -75; -76 to -150; below -150 | `st.morale` |
  | its backline monks' worst | 0 or above; -1 to -15; -16 to -30; below -30 | `st.morale` |
  | backline monks at the fight | 0 to 3 | `common.monk_kind` |
  | place, by whose ground | own base or pit (pit, base, either door); own side (footies, field); the stand (and the greater stand); their side; their base or pit | |
  | pit NPCs lost by the side whose ground it is | 0; 1 or 2; 3 or more; no pit term at the stand | `Moments._npc_deaths`, counted as `Moments._state` counts them |
  | a ready res | yes or no | `features._res_ready` |
  | seconds to the base res | 20 or less; 20 to 60; over 60 | `st.next_res` |
  | the minute | in fives, 25 and over as one | |

- **Version B adds each side's lowest backline monk energy.** Alive monks only; in thirds of his own top on the double high scale (`Match.energy().at`: mid / top), with "no monk alive" as a band.
- **Version B2 is the same on the energy the monk shows** on the set he holds, cut at 5, 8 and 15. B is the version kept; B2 stands beside it.
- **Usual deaths:** a Poisson count model on these terms, one-hot, with a small ridge (alpha 1e-4), fitted on the other nine groups.
  - Cells were not used: with 16 terms there are far too many for 42,000 windows.
  - The count model stays white box: each term is a multiplier.
- **The gap:** deaths taken less usual deaths, summed over a stretch.

**Count first.**
- **The engine's deaths model is not terms only.** `nodes.py` reads health, damage taken, prots and blocks up, hexes, kiting, conditions and more, which are what dying looks like. So the yardstick was built fresh.
- **Windows:** 27,870 windows in 1,007 matches. 23,452 (84%) have the two main groups in one fight, in 1,006 matches; 2,462 of them, with under 90 s left, are kept apart.
- **Team-windows:** 41,980, with 9,006 deaths in the fight (0.21 a team-window) and 10,576 anywhere.
  - Deaths a team-window: 0 in 35,857; 1 in 4,235; 2 in 1,253; 3 in 404; 4 or more in 231.
- **Energy is read in every window.** "Thirds of his top" mostly tells which weapon set a monk holds:
  - At two thirds (47 of a top of 72) the shown energy is 4 in the middle. At a third (24) it is 14.
  - A monk sitting on a low set with a high set to swap to is not dry. Only 821 team-windows fall under a third.

**What the count model leans on** (version B, multiplier against the mean of its term):

| term | strongest bands |
|---|---|
| the other team at the fight | 8: x2.44; 4 or fewer: x0.20 |
| own death penalty | below -150: x2.50; none: x0.67 |
| own backline monks at the fight | 0: x3.36; 1: x2.08; 3: x0.79 |
| the other team's ready res | none: x1.45 |
| own ready res | yes: x1.11 (a team carrying a ready res has often just lost players) |
| own lowest monk energy | under a third of his top: x2.36; over two thirds: x0.81 |
| the minute | 0 to 5: x1.35 |
| place, pit NPCs, the base res | small (x0.85 to x1.14) |

## 1. True on unseen matches

Windows in ten bands of usual deaths (version B, held out):

| band | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| usual a window | 0.02 | 0.04 | 0.06 | 0.08 | 0.11 | 0.14 | 0.19 | 0.25 | 0.38 | 0.86 |
| taken a window | 0.01 | 0.03 | 0.05 | 0.07 | 0.10 | 0.13 | 0.19 | 0.28 | 0.44 | 0.82 |

- Bands 8 and 9 run a little hot: 0.28 (0.27 to 0.30) and 0.44 (0.42 to 0.47).
- Deviance explained:

  | version | deviance explained |
  |---|---|
  | A (no energy) | 23.1% |
  | B | 25.0% |
  | B2 | 23.4% |

- Per team per match (2,012), deaths taken correlate with usual deaths at 0.77. By fifth of usual deaths a match:

  | fifth | 1 | 2 | 3 | 4 | 5 |
  |---|---|---|---|---|---|
  | usual | 0.6 | 1.7 | 3.3 | 5.6 | 11.3 |
  | taken | 0.3 | 1.6 | 3.3 | 6.4 | 10.8 |

- The late windows (under 90 s left) are their own thing: 4,924 team-windows hold 4,229 deaths against 2,255 usual.

## 2. Not luck

- **The test:** each guild's mean gap a window in its odd matches against its even matches (date order), 37 guilds with 10 or more matches.
  - Correlation 0.67 (0.54 to 0.84); split-half reliability of a guild's whole gap 0.80. Version A gives 0.63.
- **The plain meaning.** With the terms shuffled the same figure is 0.73. The stable thing is the guild: strong guilds die less. The terms add nothing to the stability; they keep a team put five against eight from being blamed for it.
- **The other team's strength is in the gap**, since it is no term (below).

## 3. It is execution: fails

**The gap against saves missed** (1,538 team-matches facing 5 or more kill attempts; misses are `execution.attempts`' missed chances on the defence side):
- **Per kill attempt faced: -0.05.** By fifths it runs +0.06, +0.09, +0.10, +0.07, +0.03 a window, an upside-down U.
- **Per death: +0.04**, also an upside-down U.
- The engine's deaths model agrees with the gap (its part the terms do not explain: 0.55), but it is not taken as a pass. It reads what dying looks like, so it agrees with the gap because both see the deaths.

**Why it fails: the mix of whys is flat across the gap.** All 9,006 deaths in the fight windows were matched to `execution.deaths` (team, role, second within 0.6 s). Each was put in one class, in the reading's own order (R-815): a fault listed (missed); else too fast; else no means; else some monks too fast; else nothing listed.

| class | fifth 1 (gap -3.9 a match) | 2 (-1.3) | 3 (-0.5) | 4 (+0.7) | 5 (+4.9) |
|---|---|---|---|---|---|
| missed | 54% (52-56) | 60% (57-63) | 59% (55-63) | 56% (55-58) | 59% (58-60) |
| too fast | 3% | 3% | 3% | 4% | 3% |
| no means: no live backline monk | 4% (3-5) | 5% | 6% | 6% | 9% (9-10) |
| no means: no monk in reach | 17% (15-19) | 13% | 13% | 15% | 12% (11-12) |
| no means: a monk busy | 3% | 3% | 4% | 4% | 3% |
| no means: out of energy | 0% | 0% | 1% | 0% | 0% |
| no means: skills disabled or barred | 2% | 1% | 1% | 1% | 1% |
| some monks too fast | 4% | 4% | 4% | 4% | 4% |
| nothing listed | 12% | 11% | 9% | 10% | 9% |
| deaths | 1,423 | 846 | 492 | 1,913 | 4,332 |

- "A monk busy" covers busy on a player under pressure, under a spike or pressure himself, and his hands full.
- "Nothing listed" is a death with no fault, no no-chance row and a monk in reach.

**Saves open and missed, by kind, on the same deaths** (a death can carry several):

| missed | fifth 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| a prot | 36% | 43% | 43% | 39% | 46% |
| a heal | 29% | 35% | 37% | 33% | 36% |
| an interrupt | 20% | 18% | 18% | 16% | 12% |

- On every fifth, a monk too fast on 15 to 20%.

**Reading.** A team far over usual dies of the same mix of whys as a team far under it, only more often. "No means" rises with the gap only through the backline being dead. The miss list does not tell the bad days from the good, so it cannot today be given as the reason for a gap.

**The gap in two parts** (per team per match):

| part | middle size | correlation with the gap | odd and even by guild | shuffled run |
|---|---|---|---|---|
| 1. kill attempts faced less the usual number on the terms (a count model on the same terms, held out; 18.4% of the deviance) | 3.4 | 0.39 | 0.51 (0.33 to 0.75) | 0.61 (terms shuffled in the minute band) |
| 2. deaths anywhere less H2's usual share of the attempts faced | 1.54 | 0.56 | 0.80 (0.70 to 0.90) | 0.75 (each attempt's cell shuffled in the minute band) |

- The two parts correlate -0.30: a team that lets in more spikes than usual loses fewer of them than usual.
- Part 2 counts deaths anywhere because `execution.attempts` does not say whether the target was in the main fight.

## 4. No information

20 shuffles of the terms between windows inside the minute band:
- 0.1% of the deviance explained (0.0 to 0.2), with flat calibration (0.16 to 0.27 usual across the bands);
- check 3's correlation -0.02;
- check 2's 0.73 (the guilds' own death rates, as said).

## 5. Against H2's route

The usual kill share of each kill attempt faced, by the target's morale and the main-fight numbers (shares held out), summed per window.
- **Per window it correlates better with deaths** (0.53 against 0.38), because it takes the number of spikes as given.
- **Per team per match the two tie** (0.76 against 0.77), and the two gaps correlate 0.56.
- **Where they part:**

  | kill attempts faced in the window | windows | taken | yardstick | H2's route |
  |---|---|---|---|---|
  | 0 | 25,627 | 0.04 | 0.15 | 0.00 |
  | 1 | 9,889 | 0.28 | 0.25 | 0.29 |
  | 2 | 4,335 | 0.63 | 0.36 | 0.63 |
  | 3 or 4 | 2,031 | 1.10 | 0.47 | 1.11 |
  | 5 or more | 98 | 2.01 | 0.57 | 1.86 |

  - H2's route calls a window in which a team let in four spikes usual.
  - The yardstick's gap holds both letting the spikes come and the share that killed.

## 6. Sizes

Worth = the gap times the price's fall for one single death at that res clock and players left (Job 0's singles).

| stretch | middle gap | one in four over | one in ten over |
|---|---|---|---|
| a match (2,012) | 1.5 deaths (5.0 points) | 3.0 deaths (10.1 points) | 5.3 deaths (16.6 points) |
| a two-minute stretch with fighting (12,940) | 0.4 deaths (1.4 points) | 0.8 deaths (2.8 points) | 1.6 deaths (5.3 points) |

## Against the price, and the other team's strength

**The yardstick does not restate the price.** Usual deaths from the terms correlate 0.42 with usual deaths from the price.

| model (held out) | deviance explained |
|---|---|
| the price in tenths, with the minute | 13.6% |
| the terms | 25.0% |
| both | 27.5% |

**But the gap leans with the price:** +0.085 a window for a team under 10%, -0.04 over 80%. The price is not added to the terms, because it falls with the deaths themselves.

**The other team's strength, as a test only, not a term.** The stored table's `strength_gap` (own less enemy; strength.py's blend, rebuilt in time order):

| fifth of the strength gap | team-matches | middle | gap a window (90% range) | gap a match |
|---|---|---|---|---|
| 1 | 403 | -600 | +0.233 (+0.190 to +0.283) | +1.46 |
| 2 | 402 | -304 | +0.099 (+0.073 to +0.129) | +0.45 |
| 3 | 402 | 0 | -0.014 (-0.032 to +0.003) | -0.48 |
| 4 | 402 | +304 | -0.021 (-0.037 to -0.008) | -0.56 |
| 5 | 403 | +600 | -0.061 (-0.069 to -0.054) | -0.92 |

- Correlation with the gap a window: -0.31.
- **Inside each strength fifth, about half of the lean with the price goes. What is left keeps its direction.** Under 20% against 80% or over:
  - fifth 1: +0.100 against -0.031;
  - fifth 2: +0.045 against -0.019;
  - fifth 3: +0.016 against -0.027;
  - fifth 4: +0.080 against -0.034.
- Whether "usual" should mean against any team or against a team as strong as the one faced is put to Denning with these figures.

## Calibration inside cells

Usual against taken a window, teams down at the main fight, by place (version B, held out):

| numbers | own base or pit | own side | the stand | their side | their base or pit |
|---|---|---|---|---|---|
| down one | 0.39 / 0.41 (0.38-0.45) [2,121] | 0.23 / 0.27 (0.22-0.31) [610] | 0.26 / 0.26 (0.24-0.28) [3,476] | 0.17 / 0.22 (0.18-0.27) [495] | 0.20 / 0.20 (0.17-0.23) [1,146] |
| down two or more | 0.71 / 0.70 (0.65-0.75) [1,493] | 0.47 / 0.37 (0.31-0.44) [372] | 0.52 / 0.55 (0.49-0.60) [1,147] | 0.31 / 0.26 (0.18-0.33) [203] | 0.41 / 0.45 (0.37-0.54) [412] |

- Level is within 0.02 at every place.
- **One cell is off:** down two or more on their own side (0.47 usual, 0.37 taken). Their side, down one, runs a little hot.
- **A team down two or more holding in its own base is calibrated.** The windows with far fewer deaths than usual there are the tail of a calibrated cell, not a missing term.

## The grid moved 15 s

Windows from 0:15, so that the seconds to the base res fall in all three bands. On the grid from 0:00, which sits on the base res clock, the band "20 s or less" held only 94 team-windows.

| | grid from 0:00 | grid from 0:15 |
|---|---|---|
| fight windows | 23,452 | 23,691 |
| res bands (20 s or less / 20 to 60 / over 60) | 94 / 21,208 / 20,678 | 10,164 / 10,754 / 21,464 |
| res multipliers | x0.85 / x1.12 / x0.89 | x0.98 / x1.14 / x0.95 |
| deviance explained | 25.0% | 24.9% |
| check 2 | 0.67 | 0.70 |
| check 3 (misses per attempt) | -0.05 | -0.03 |

- The base res clock adds little once the numbers, death penalty and ready res are known.
- The grid stays from 0:00.

## Cases read

- **Ten windows at random each way** from the largest gaps, and ten from the middle, are in `results/ud.txt` with replay links and death times.
- **hdm v One** (2bd43b13-b0d7-5fe4-ab0c-32897209152f, by two-minute stretches):
  - One's deaths in fight windows run near usual most of the match. They run over in three stretches: 6:00 to 8:00 (3 against 0.7), 14:00 to 16:00 (5 against 0.6) and 22:00 to 24:00 (8 against 2.4).
  - hdm took no death in a fight window after 2:00, against 0.1 to 0.4 usual a stretch.
- **Situation 5 of set 1** (hdm v 옷옷옷옷, from 7:05): 옷옷옷옷 took 3 against 1.0 usual in the first minute, then 8 against 0.7 in the windows from 8:00 to 9:00.
- **Situation 6** (One v TFS, from 12:37): no deaths either side to 14:00 (about 0.5 usual each); then One took 2 against 0.4 and TFS 2 against 0.1.

## Next

The cost of each kind of missed save (H35, specified by Fable Analysis 13) decides whether the misses on a death may be called its reason. Its count comes first.
