# H43, monk energy and how deaths add up; H6 with denial left out, mended; the energy check's denial units mended (2026-12-05)

Opus Builder C19, for Fable Analysis 18 through the co-ordinator. Read only, on batch 18's 1,007 counted matches. Nothing fitted, nothing on GitHub, no sealed field read, no report wording.

## Files (all in `hypotheses-kit/`; H47 can start from the first five)

| file | what it holds |
|---|---|
| `c19_moments.json` | Part A's 33,089 kept team moments: each team at the main fight, every 30 s. Holds own and their alive, the minute, the fight state and its third, the lower and other monk's band, the pair, "free" (no attempt in 10 s and no death in 20 s), denial in the 20 s before, every result at 30 and 60 s, and `rd`. `rd` lists each monk's reliable reading as [agent, R-1044 figure, gvg.report sample index, under denial in the 20 s before]. |
| `c19_moments_one.json`, `c19_moments_late.json` | The same, for moments with one backline monk alive and moments with under 90 s left (both kept apart). |
| `c19_pool_bands.json` | H40's two pools (level, wide), each attempt with the defence's lower and other band, the band with the target left out, and fast spike or pressure. |
| `c19_kills.json` | Part C's 5,047 kills: kind, band, time down, base res band, ready res, the other team's ready interrupts in reach of the body, fight state at the kill and 60 s on, second death in 60 s, further deaths in 90 s. |
| `c19_out/` (from `c19_ex.py`) | Every death of every match, with three fields: in the main fight 1 to 5 s before (ud_ex.py's rule), the other team's interrupt carriers with one ready, and how many of those stand in cast range of the body (at the death and at +5 s). |
| `c19_h43.py` → `results/c19_h43.txt` | The test (`count` → `results/c19_h43_count.txt`). |
| `c19_r707.py` → `results/c19_r707.txt` (and `C7_SWAPS=1` → `results/c19_r707_swaps.txt`) | The R-707 check. |
| `c19_cases.py` → `results/c19_cases.txt` | Every case of a side under 30. |
| `c19_h6r.py` → `results/c19_h6r.txt` | H6 with the denial fault mended. |
| `c19_c7.py`, `c19_stall.py`, `c19_quiet.py` → `results/c19_c7_*.txt` | C7's energy check with the denial units mended. |

**Bands (Denning, 5 December):**
- 12 or under: very low;
- 13 to 28: low;
- 29 to 38;
- 39 and over.

The figure is R-1044's single total. It is read only from the last gvg.report sample lying within 3 s after a cast of the monk's own, in the 15 s before the moment (C7's rule).

**Choices of Claude, all confirmed by Fable Analysis 18:**
- the figure is rounded to the whole point before banding;
- with three backline monks alive, all three must be read and the lowest two count;
- in part B the defence's band counts the target when he is a backline monk (the target-left-out reading is beside it).

**Fight state.** The deaths model behind it (nodes.py, main b4d882f6) has no monk energy among its inputs. Its nearest inputs are the other team's count of energy-denial skills (fixed for the match), interrupts on the player, and disabled skills on healers. So the parts hold the fight state, and each gives the result without it as well.

**Verdict rule:** as H40's. A difference "holds" when three things are true:
- its 90% range, from drawing whole matches again 300 times, is clear of zero;
- it lies beyond the range that comes from shuffling the bands inside the held cells 200 times;
- the same team inside one match agrees in sign.

It "leans" when one of the first two holds. Under 100 a side is "too few", still shown with its count.

## The answer in short

1. **P1 holds, and it is the clearest result so far.** Take a team at the main fight with seven or eight alive. The lower its monks' energy, the more often it loses a player in the next minute:
   - 45% of moments at 12 or under, 35% at 13 to 28, 28% at 29 to 38, and 22% at 39 and over.
   - Held on numbers, the minute and the fight state, each band is above 39 and over: +14, +7 and +3 points.
   - Each step between neighbouring bands holds, and the step is steepest at 12 or under.
   - Slides (three or more own deaths in the minute) run 17%, 10%, 6% and 4%.
   - The climb is carried entirely by deaths with no fast spike: pressure kills and deaths with no kill attempt at all. Deaths from fast spikes are flat in every band.
   - It survives every check: the fight state not held, a team that was free, moments 60 s apart, monks under denial left out.
   - Deaths are not "certain" at 12 or under: 45% of minutes have one, which is about twice the 39-and-over rate.
2. **P2 (a fast spike kills at any energy) has no difference across the three upper bands, as he says.** Fast spikes with a monk at 12 or under are too few (10 attempts in the level pool, 15 in the wide one), so P2 is read across 13 and over only. Part A agrees: fast-spike deaths a minute do not change with the band, the very-low band included (579 moments).
3. **P3 (pressure kills more the lower the band) leans.** Per attempt, the pressure kill share rises only below 29:
   - wide pool: 27% at 12 or under (93 attempts, too few), 15% at 13 to 28, 12% at 29 to 38, 11% at 39 and over;
   - held, 13 to 28 against 39 and over is +2 to +5 points, "leans" or "no difference" by pool; 29 to 38 is no different from 39 and over.
   - Most of part A's climb is that low teams face more pressure attempts. At 12 or under they face 1.44 a minute against 0.74 (held +0.48), and the attempts that come land a little more often.
4. **P4 holds as a comparison, but not in its absolute form.** A kill with the monks at 28 or under is followed by a second own death within 60 s in 66% of cases. A fast-spike kill with the monks at 29 or over is followed by one in 58%: held +7.7 points, and +4.1 with the fight state held. But 58% is not "not followed": a kill at the main fight on a team of eight is usually followed by another death whatever the energy. The band matters for kills that were not fast spikes (+4.4 with the fight state held), not for fast-spike kills.
5. **P5 (a quick res leaves the fight as it was) shows no difference in further deaths.** Fast-spike kills resed within 10 s were followed by 2.0 further own deaths in 90 s. Those down over 30 s, or back only at the base res, were followed by 1.9 (held +0.1 to +0.2, no difference). The fight state 60 s on is a little better after a quick res (+0.05 with the fight state at the death held, "leans"). So a quick res does not stop the deaths that follow a spike death at the main fight. It may leave the fight slightly less lost.

**His line against the data:** the wrong outcome the specification named, a climb from 29 to 38 down with nothing more below, is not what happens. Each lower band adds deaths beyond the one above it, and the largest step is into 12 or under. His "under 25 is low, ~10 very low" sits where the data turns. The climb does start gently at 29 to 38, so there is a small effect even above his line.

## Count

- **Part A:**
  - 46,904 team moments at the main fight, from which:
    - 3,130 were set aside for six or fewer alive;
    - 6,593 were not read (no reliable reading for a monk);
    - 72 had no backline monk, or none alive.
  - Kept apart: 979 with one monk alive and 3,041 with under 90 s left.
  - Kept: 33,089. By the lower band: 579 (270 matches, 39 guilds by tag), 5,505, 12,272 and 14,733.
  - 60 s apart: 276, 2,777, 6,206 and 7,153.
- **Part B, level pool:** fast spikes 10, 78, 179 and 189; pressure 28, 202, 475 and 338.
- **Part B, wide pool:** fast spikes 15, 219, 545 and 546; pressure 93, 732, 1,381 and 926.
- **Part C:**
  - 5,047 kills on a team of eight at the main fight with 90 s or more left.
  - By kind: 1,363 fast spikes; 2,438 kills by a pressure attempt; 1,246 with no kill attempt at all.
  - By band: 231, 1,186, 1,696 and 1,196, with 738 not read.
  - Fast spikes at 12 or under: 29, too few.
- **Part D:** fast-spike kills by time down: within 10 s 595; 10 to 30 s 269; over 30 s or the base res 499.

## Part A. The minute after (P1)

Raw, means per moment, in 60 s (the 30 s table is in `results/c19_h43.txt`):

| result | 12 or under | 13 to 28 | 29 to 38 | 39 and over |
|---|---|---|---|---|
| share with an own death | 45.3% | 34.9% | 27.8% | 21.8% |
| own deaths | 1.15 | 0.73 | 0.51 | 0.37 |
| own deaths, no fast spike on him | 1.05 | 0.62 | 0.42 | 0.29 |
| own deaths from a fast spike | 0.11 | 0.11 | 0.09 | 0.08 |
| own deaths from a pressure attempt | 0.50 | 0.35 | 0.24 | 0.17 |
| own deaths with no kill attempt at all | 0.55 | 0.28 | 0.18 | 0.12 |
| slide (three or more own deaths) | 16.9% | 9.7% | 5.9% | 3.8% |
| kills | 0.44 | 0.48 | 0.54 | 0.59 |
| fast spikes faced | 0.29 | 0.34 | 0.32 | 0.29 |
| pressure attempts faced | 1.44 | 1.23 | 1.01 | 0.74 |
| our flag in / their flag in | 0.18 / 0.23 | 0.28 / 0.27 | 0.31 / 0.31 | 0.36 / 0.35 |
| our boosts / their boosts | 0.08 / 0.19 | 0.10 / 0.14 | 0.11 / 0.10 | 0.11 / 0.07 |
| their pit NPCs killed / ours lost | 0.17 / 0.29 | 0.19 / 0.20 | 0.23 / 0.18 | 0.27 / 0.18 |
| death penalty put on them (their morale change, sum) | +1.9 | -0.7 | -3.1 | -4.9 |

Held on own and their alive, the minute in fives and the fight state in thirds, each band less 39 and over, in 60 s (90% range):

| result | 12 or under | 13 to 28 | 29 to 38 |
|---|---|---|---|
| share with an own death (points) | +14.2 (+10.1 to +17.7) holds | +7.3 (+5.8 to +8.8) holds | +2.6 (+1.7 to +3.7) holds |
| own deaths, no fast spike | +0.60 (+0.47 to +0.73) holds | +0.24 (+0.20 to +0.27) holds | +0.08 (+0.06 to +0.10) holds |
| own deaths from a fast spike | -0.01 (-0.04 to +0.02) no difference | +0.00 no difference | -0.00 no difference |
| own deaths with no attempt at all | +0.36 holds | +0.12 holds | +0.03 holds |
| slide (points) | +10.2 (+7.3 to +13.4) holds | +4.1 holds | +1.0 holds |
| kills | +0.03 no difference | +0.01 no difference | +0.02 no difference |
| pressure attempts faced | +0.48 holds | +0.35 holds | +0.19 holds |
| our flag in | -0.14 holds | -0.07 holds | -0.04 holds |
| their flag in | -0.10 holds | -0.07 holds | -0.04 holds |
| their boosts | +0.06 holds | +0.04 holds | +0.01 holds |
| our pit NPCs lost | +0.07 holds | no difference | no difference |
| their pit NPCs killed | no difference | -0.02 holds | no difference |
| death penalty put on them | +3.3 (less put on them) holds | +1.9 holds | +0.5 leans |

Steps between neighbouring bands, share with an own death in 60 s, held:
- 12 or under against 13 to 28: +5.9 (+2.9 to +9.9), holds;
- 13 to 28 against 29 to 38: +4.7, holds;
- 29 to 38 against 39 and over: +2.6, holds.

Slides step +5.2, +2.8 and +1.0, all hold. Fast-spike deaths step no difference at every step.

Checks, share with an own death in 60 s, each band less 39 and over:

| check | 12 or under | 13 to 28 | 29 to 38 |
|---|---|---|---|
| as held above | +14.2 | +7.3 | +2.6 |
| fight state not held | +20.5 | +11.4 | +4.9 |
| also held on a kill attempt faced in the 10 s before and a death in the 20 s before | +10.8 | +5.6 | +1.5 |
| free teams only (no attempt 10 s, no death 20 s) | +10.9 (312 moments) | +6.0 | +2.1 |
| moments 60 s apart (no overlapping windows) | +15.0 (276 moments) | +6.7 | +2.9 |
| monks under energy denial in the 20 s before left out | +13.0 (379 moments) | +6.8 | +2.6 |

All hold. In each check the no-spike deaths and the slides hold in every band, and fast-spike deaths show no difference, or lean slightly the other way when the 10 s and 20 s are held.

- **Inside one match**, the same team's minutes at 12 or under against its own minutes at 39 and over: +20 points (297 team-matches), the same sign.
- **The pair, held against both monks at 39 and over:**
  - 12 or under with the other at 13 to 28: +18.5;
  - 12 or under with the other at 29 to 38: +15.8;
  - 12 or under with the other at 39 and over: +5.8, leans (120 moments).
  - Both at 12 or under: 26 moments, too few, all listed in `results/c19_cases.txt`.
  - So one monk very low while the other is full costs much less than one very low with the other low too.
- **One backline monk alive** (kept apart): 26%, 48%, 55% and 80% from 39 and over down to 12 or under. The lower three sides have 158, 42 and 5 moments, too few.
- **Under 90 s left** (kept apart): 18%, 37%, 54% and 67% from 39 and over down to 12 or under.
- **Ten moments a side** (12 or under and 39 and over, with links and times): `results/c19_h43.txt`, "Ten moments a side". Every moment of the 26 where both monks were at 12 or under is in `results/c19_cases.txt`.

## Part B. The kill attempt (P2, P3)

H40's pools as built. Held as H40 held them: fight state in thirds, attackers alive, the minute, the target's death penalty band. H40's "kind" is left out of the holding because the split replaces it. Kill share, raw:

| pool, kind | 12 or under | 13 to 28 | 29 to 38 | 39 and over |
|---|---|---|---|---|
| level, fast spike | 60% of 10 | 23% of 78 | 24% of 179 | 19% of 189 |
| level, fast spike, target left out of the band | 56% of 9 | 25% of 72 | 25% of 179 | 18% of 204 |
| level, pressure | 29% of 28 | 15% of 202 | 10% of 475 | 10% of 338 |
| level, pressure, target left out | 30% of 23 | 15% of 173 | 11% of 456 | 10% of 417 |
| wide, fast spike | 53% of 15 | 24% of 219 | 22% of 545 | 20% of 546 |
| wide, fast spike, target left out | 50% of 14 | 26% of 204 | 22% of 548 | 20% of 596 |
| wide, pressure | 27% of 93 | 15% of 732 | 12% of 1,381 | 11% of 926 |
| wide, pressure, target left out | 27% of 83 | 15% of 642 | 13% of 1,350 | 12% of 1,122 |

Held, each band less 39 and over (points):

| | level 13 to 28 | level 29 to 38 | wide 13 to 28 | wide 29 to 38 | wide 12 or under |
|---|---|---|---|---|---|
| fast spike | +0.9 (too few, 78) | +1.8 no difference | +5.7 no difference | +1.9 no difference | too few (15) |
| fast spike, target left out | +4.4 (too few) | +5.6 no difference | +6.3 leans | +1.8 no difference | too few |
| pressure | +5.0 leans | -0.5 no difference | +2.3 no difference (+3.7 holds with the fight state not held) | -0.5 no difference | +12.8 (+2.9 to +21.7), too few (93) |
| pressure, target left out | +4.7 no difference | +0.6 no difference | +1.6 no difference | -0.5 no difference | +10.5, too few |

- **P2:** no difference across 13 and over, with either band reading. The ranges still allow a rise of up to about 11 points. The very-low fast spikes are too few, though their raw share (6 of 10 killed, 8 of 15) is high.
- **P3:** leans. Below 29 the pressure share climbs, steeply at 12 or under, but that side is under 100 in both pools. From 29 up it is flat.
- Taking the target out of the band changes no verdict.
- In the pairs, the kill share is highest where the lower monk is at 12 or under (in every pool and kind with cases there). The counts are small (`results/c19_h43.txt`).

## Part C. After a kill (P4)

Second own death within 60 s, raw:

| kind of kill | 12 or under | 13 to 28 | 29 to 38 | 39 and over | not read |
|---|---|---|---|---|---|
| fast spike | 76% of 29 | 61% of 235 | 59% of 460 | 58% of 439 | 67% of 200 |
| not fast | 70% of 202 | 67% of 951 | 61% of 1,236 | 55% of 757 | 61% of 538 |

Held on the seconds to the base res, a res ready on a living team-mate and who died (backline monk or not); "+ fight state" adds the fight state at the kill:

| comparison | held (90%) | + fight state |
|---|---|---|
| all kills, 12 or under / 39 and over | +12.6 (+6.5 to +18.7) holds | +8.9 (+2.2 to +14.7) holds |
| all kills, 13 to 28 / 39 and over | +8.1 holds | +3.5 (+0.0 to +7.8) holds |
| all kills, 29 to 38 / 39 and over | +3.2 no difference | +1.5 no difference |
| P4: monks 28 or under (any kill) / fast spike with monks 29 or over | +7.7 (+3.6 to +11.3) holds | +4.1 (+0.2 to +7.8) holds |
| fast-spike kills, monks 28 or under / 29 or over | +3.8 no difference | +1.1 no difference |
| not-fast kills, monks 28 or under / 29 or over | +7.5 holds | +4.4 holds |
| not fast / fast spike (kind alone) | +0.8 no difference | -0.7 no difference |

- **Raw, by the held readings:**
  - base res under 20 s: 58%; 20 to 60 s: 62%; over 60 s: 62%;
  - a res ready: 60%; no res ready: 67%;
  - a backline monk died: 69%; another player died: 58%.
- **P4 as worded:** "a kill made with the monks low is followed by a second death" holds as a difference. "A fast-spike kill with the monks not low is not followed" does not hold: 58% are.
- What separates them is the monks' band, not whether the kill was a fast spike.

## Part D. A quick res (P5)

| time down | kills (matches) | further own deaths in 90 s | fight state 60 s after less just before | fight state at the death |
|---|---|---|---|---|
| resed within 10 s | 595 (305) | 2.09 | -0.05 | -0.04 |
| 10 to 30 s | 269 (199) | 1.75 | -0.03 | -0.07 |
| over 30 s or back at the base res | 499 (313) | 1.99 | -0.09 | -0.11 |

Held on the lower monk's band, the other team's ready interrupts in reach of the body (none / one or more) and the base res band:
- **Further deaths:**
  - within 10 s against over 30 s: +0.11 (-0.13 to +0.36), no difference; +0.18 with the fight state at the death held, no difference;
  - 10 to 30 s against over 30 s: -0.24 (-0.53 to +0.03), no difference.
- **Fight state change:**
  - within 10 s: +0.035, no difference; +0.049 with the fight state at the death held, leans;
  - 10 to 30 s: +0.040, and +0.050 with the fight state held, holds.

The fight state at the death was held in the second lines only. It is somewhat better at quick reses (-0.04 against -0.11), as the specification feared, and holding it does not remove the small fight-state gain.

The other team had a ready interrupt in reach of the body in 61% of the quick reses and 66% of the rest, a modest difference.

## R-707 check of the readings

The specification asked for 40 very-low and 40 low readings checked against C7's rebuild from the raw cast record. That check can barely be made:
- C7's rebuild runs between two moments when gvg.report shows the monk full, on one maximum and one weapon set. A monk at 12 or under has almost never come from full without a set or maximum change.
- Of 6,997 distinct readings at 28 or under, only 11 lie in such a steady stretch, and none of them at 12 or under. Of the 11, 10 are within 5 of the rebuild (9 of 9 with denial left out).
- With C7's set-change rule (`C7_SWAPS=1`), 3,165 can be checked. gvg.report is lower than this rebuild, by a median of:
  - 3 at 10 to 40 s from the last full reading;
  - 6 at 40 to 80 s;
  - 12 after 80 s.
- Only 2% of the very-low readings and 34% of the low ones are within 5.
- The gap grows with how long the rebuild has run, which is how drift in the rebuild itself would look. C7 found this rule within 5 only 63% of the time even on all samples.

So the check neither confirms nor faults the very-low band. If gvg.report reads too low after long stretches, some 12-or-under moments are really higher, and selecting the lowest figures picks the largest misreadings. That would blur the bands together; it would not make them climb. Part A's climb survives with denial left out, in the 60 s-apart moments, and inside one match.

**Open, technical (for the co-ordinator):** settling the very-low figure needs a rebuild that runs from the reliable reading itself rather than from a full reading. That is a separate job. My files are kept for it.

## H6 with monks under denial left out, mended (the second job)

Script `hypotheses-kit/c19_h6r.py` (a copy of `c7_h6r.py` with one change: `energy.denial` already gives seconds, and the copy no longer divides them by ten again). Result `hypotheses-kit/results/c19_h6r.txt`.

The edge's kills in 60 s, their monks' low third less their high third, held as in c1_h6b.py, on the reliable readings (within 3 s after an own cast):

| reading | all their monks | monks under denial in the 20 s before left out, faulty script | the same, mended |
|---|---|---|---|
| shown figure | **+0.31** (0.21 to 0.42) | +0.30 (0.19 to 0.39) | **+0.32 (0.22 to 0.43)** [1,407 v 1,383 edges] |
| R-1044 single total | +0.46 (0.35 to 0.58) | +0.49 (0.36 to 0.62) | +0.47 (0.35 to 0.61) |

The mended cut leaves 4,294 edges with a reading, 818 out: 599 because no monk was left after the denial cut, against 639 in the faulty script. The figure stands; leaving out denied monks does not change H6.

## C7's "reads too high under denial", with the units mended

The kit's `c7.py` compares `energy.denial`'s seconds with its own times in tenths, so every denial was put about ten times too early. `c7_stall.py` and `c7_quiet.py` have the same fault in their "no denial" filters. Mended copies: `c19_c7.py`, `c19_stall.py`, `c19_quiet.py`; results `results/c19_c7_*.txt`.

- **The finding reverses.** With the units right, 283 steady stretches (not 529) carry denial on the monk.
  - The rebuild that takes the engine's denial in is a mean 0.7 (median 0.5) above gvg.report, with 70% of samples within 5.
  - The rebuild with no denial is a mean 3.7 (median 2.6) above, with 59% within 5.
  - So gvg.report does take most of the denial in. It does not read a monk under Mesmer pressure too high, and `energy.denial`'s amounts fit it reasonably.
  - C7's earlier picture (gvg.report 3.4 above the denial rebuild, the rebuild running dry) came from denial placed at the wrong seconds.
  - On all steady stretches the mended rebuild improves: 90% within 5, against 87%.
- **The reliable-reading rule is not touched.** It rests on the quiet-spell finding: gvg.report shows little or no regeneration through 8 s or more without a cast, then jumps at the next cast. Mended, that finding is unchanged:
  - 19,522 spells; 54% show no rise at all; median missing 7.0;
  - the jump at the next cast is a median +11 and is 5 or more in 96%.
  - Its "no denial" filter was what the fault spoiled. Excluding denial properly removes about 200 spells and changes no figure.
  - The quiet-step diagnostic is unchanged too (mean +0.41 against +0.39 in 2 s).
- One correction to the H43 specification's check wording follows: "too high under energy denial" should no longer be cited.

While re-running C7, my copy at first overwrote two kit tables (`c7_clean_lag0.json`, `c7_clean_lag0_nd.json`). I rebuilt both from the unchanged `c7.py`: the sizes and the printed results match C7's stored ones. The mended versions are kept as `c19_c7_clean_*.json`.

## Selection, and what is not held

- **The direction of cause is open.** A team's monks are low because of what came before: a long fight, energy denial, a run of spikes. A team that is being beaten is low.
- **Held against that:**
  - numbers alive on each side;
  - the minute;
  - the fight state, which reads no energy;
  - in the checks: a kill attempt faced in the 10 s before and a death in the 20 s before, free teams only, and the same team inside one match.
- **Not held:**
  - how long the fight had already run;
  - the match-up (energy denial and interrupts on the bars);
  - the teams' strength;
  - positions and the monks' distance from the fight.
- **What the data cannot separate:** whether low energy causes the deaths, or a losing fight both drains energy and causes the deaths in ways the fight state does not catch.
- Holding the 10 s and 20 s before roughly halves the difference at 12 or under (+14 to +11) but leaves every band holding.
- The R-707 question about very-low readings is above.

## For Fable Analysis 18

Nothing waits on Denning from this part. The technical points went to the co-ordinator:
- the R-707 rebuild that would settle the very-low figure;
- the kit's denial-unit fault in `c7.py`, `c7_stall.py` and `c7_quiet.py`.
