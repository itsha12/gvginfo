# gvg.report's monk energy against the raw record (R-707)

**Corrected 5 December 2026 (`hypotheses-8.md`):** the finding that gvg.report's figure reads too high under energy denial came from a units fault in `c7.py` (denial seconds compared with tenths). Mended, it reverses: gvg.report takes most denial in (the rebuild with the engine's denial is a median 0.5 above it, with none 2.6 above). The quiet-spell finding and the reliable-reading rule are unchanged.

Opus Builder C7, 2026-12-04, as Fable Analysis 15 specified it. The check of the field that H6, H6b, H19 and set 2's
energy line rest on. Documents only: nothing in the engine changed.

## What is true today

- **With one weapon set held, gvg.report's backline-monk energy follows his casts and natural regeneration closely.** Its
  readings are within 2 of a rebuild from the replay in 77% of cases and within 5 in 89% (median gap 0.5). 35 of 40 monks
  drawn at random are within 2.
- **It reads monks too low in three ways:**
  - **Quiet spells.** With no cast for 8 s or more it shows no regeneration in 54% of spells (a median 7 short). It catches
    up in a jump at the next cast. This is 6.2% of a monk's time alive.
  - **Changes of weapon set below full.** These fit no single rule. With them in, the median gap is 3.5, and 20% of readings
    are 10 or more off.
  - **Casts it says he could not pay.** At 8.5% of monk casts its most energy is under the cost, by 3.4 on average.
- **It reads monks too high under denial.** It takes no enemy energy denial: Energy Burn, Power Leak, Energy Surge and Mind
  Wrack leave its figure where a no-denial rebuild puts it.
  - The engine's own denial reading (`energy.denial`) is too big in places: with it, a rebuild runs dry while the monk keeps
    casting in 16% of the stretches it touches. The truth lies between the two.
- **Timing is right.** A sample holds the casts begun up to its second.
- **For the tests:** read monk energy as indicative, not measured.
  - "Pressed" readings are the weaker side: they can be stale or caught mid-swap.
  - "Fresh" (near full) readings are the reliable side: gvg.report agrees at every change of set from full.
  - The single-high-set figure (R-1044) carries the shown figure's error one for one.

## How it was done

- **Pool.** The 1,007 counted matches of batch 18 (equal to `common.replay_ids()`), all with gvg.report's energy. 5,577
  backline monks (`common.monk_kind`).
- **Stretches.** A stretch runs between two samples where gvg.report shows him full for certain (its least at his maximum),
  from 0:00. The two pools:
  - steady set: 12,442 stretches on 1,924 monks;
  - set changes allowed: 49,278 on 4,838.
- **The rebuild.** From full:
  - natural regeneration of 4 pips (3 on Single High, 2 on Double High);
  - the listed cost of every cast begun (`cs`, or `ca` alone for an instant skill; R-680);
  - optionally `energy.denial`;
  - at a change of set, energy moves by the difference of the maxima (R-667, R-686); at a morale change it is cut to the new
    maximum.
- **Set apart.** Stretches with cost cuts, energy gains or upkeeps (Healer's Covenant, Holy Veil, Air of Enchantment,
  Eremite's Zeal, Zealous Benediction, glyphs, Divine Spirit). gvg.report models at least Air of Enchantment.
- **The draw.** 40 monks, seed 707, one clean stretch and one sample each.

| reading | samples | median gap | within 2 | within 5 | 10 or more | 40 drawn: within 2 / within 5 / 10+ |
|---|---|---|---|---|---|---|
| steady set, no denial | 67,471 | 0.5 | 77% | 89% | 4.7% | 35 / 39 / 0 |
| steady set, engine's denial | 67,471 | 0.5 | 74% | 87% | 6.4% | 31 / 36 / 1 |
| set changes, no denial | 1,207,308 | 3.5 | 39% | 64% | 19.5% | 13 / 31 / 5 |
| set changes, engine's denial | 1,207,308 | 3.7 | 38% | 63% | 20.1% | 13 / 30 / 4 |

- **Steady set, by stretch length:** under 20 s, 91% of samples within 2; over 120 s, 39%.
- **Other rules at a change of set fit worse:** median gaps 5.0 to 7.0.

## Where it goes wrong

| fault | count | effect |
|---|---|---|
| stall in quiet spells (8 s+, starting 6+ under max) | 19,726 spells; no rise in 54% | a median 7 short at the spell's end; +11 jump at the next cast (94% jump 5+) |
| stale figure | 6.2% of monk samples alive (8.9% of those under 20) | too low |
| change of set below full | about a quarter follow the difference; down, 30% keep energy; up, 45% land about 5 higher | unreliable near a change |
| casts its most could not pay | 73,544 of 872,159 (6.6% steady, 11.8% near a change) | too low by 3.4 |
| denial not taken | 529 steady stretches with denial (mean 14.1) | about 1 under the no-denial rebuild, whatever the denial |

## Cases (`https://gvg.report/report/<id>#map`, match time)

1. **Agreement.** `f73f66ef-3b62-5857-a032-a0db4c574d97`, 11:40 to 11:56, Fede. Within 0.5 at every sample.
2. **Agreement through a fight.** `a9241601-d45e-5924-a4e5-67d5f81bb054`, 3:08 to 3:42, Smelly The Monk. 8 casts, every
   sample within 1.
3. **Power Leak not taken.** `21459385-888c-5151-aacd-349d9608b7f6`, 0:25, Imattackingyou.
4. **Energy Burn not taken.** `9e6d6ce3-cbe4-5c03-a01a-c8dbf58d8542`, 0:51, Heal Jobss.
5. **Stall.** `397a1568-406b-5f47-ac44-bab6782a68a1`, 5:20 to 5:32, Mini Spe. Flat at 16 of 40, then +14 at the next cast.
6. **Long stall.** `d64207ef-3c3c-59c7-af70-4c6a554ed7c5`, 3:02 to 4:12, Minimari Nakutzio. Flat at 13 of 25 for 70 s, then +26.
7. **Stall in a fight.** `37f68dcf-cec5-589d-a82b-84860433614f`, 1:04 to 1:18, Farmer Il. Stays at 26 while the rebuild
   reaches 42.
8. **Unpayable cast.** `cd45824c-42c7-56e1-ad83-f8b4d54d3288`, 21:18, King O K O. Vigorous Spirit cast while its most is 0.
9. **gvg.report right, rebuild set apart.** `ab96c638-2402-5f7c-a754-1abbacf32564`, 4:16 to 5:16, The Berlin Wall. Stays
   near full under Air of Enchantment.
10. **Set change below full.** `d0964b86-7360-5a3a-a88b-037b4d2006d9`, 0:16, I Let You Live Long. 25 to 40 at 15 energy
    gives 40, where the difference and regeneration give 32.7.

## The swap question, and the H6 re-cut

- **A change of weapon set, in the game** (Fable Analysis 15): current energy moves by the difference of the two maxima,
  full or not, and never goes below 0. That is the rule the rebuild used, so the 3.5 median gap with set changes is the
  estimate's own error.
- **H6, their monks pressed, re-cut** (5,112 edges). Each monk's energy is now taken only from a reading within 3 s after a
  cast of his own: the last such reading in the 15 s before the edge. 668 edges have no such reading for any of their monks
  and are left out. Kills in 60 s, low third less high third, held alike:

  | figure | old reading | new reading | nothing-there range (new) |
  |---|---|---|---|
  | shown | +0.31 (0.21 to 0.42) | +0.31 (0.21 to 0.42) | -0.11 to 0.10 |
  | single high set (R-1044) | +0.49 | +0.46 (0.35 to 0.58) | -0.13 to 0.10 |
  | shown, monks under denial in the 20 s before left out (816 edges out) | +0.32 | +0.30 (0.19 to 0.39) | -0.11 to 0.11 |
  | single high set, monks under denial left out | +0.50 | +0.49 (0.36 to 0.62) | -0.16 to 0.13 |

  - Neither the stall nor the denial makes the result. H6 (a) keeps "holds".
  - Scripts are in the kit, outside the repository (`c7*.py`, `c7_h6r.py`).
