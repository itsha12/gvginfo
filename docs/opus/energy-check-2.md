# The very low energy band against the raw record (energy check 2, 2026-12-05)

**Verdict (Fable Analysis 19):** confirmed where one set is held (98% within 5); a few points low at times. At a weapon swap, settled by Denning's answer (R-1050, energy hiding): gvg.report's lower figure after a swap up is right and the rebuild's set-change rule below is wrong there; the after-a-set-change moments are truly very low. R-1044's sum on a shield set showing 0 (the "37" in the example below) is the reading that is wrong.

Opus Builder C24, for Fable Analysis 18 through the co-ordinator. Read only, on C19's readings of batch 18's 1,007 counted matches (part A's
33,089 kept moments). Nothing fitted, nothing on GitHub, no sealed field read, no report wording. Energy bands are Denning's: 12 or under,
13 to 28, 29 to 38, 39 and over (R-1044's single-high-set figure, as C19 read it).

## Verdict first

| question | answer |
|---|---|
| Where the monk keeps one weapon set, do very low readings agree with his casts? | **Yes.** From the reading before to the very-low reading: 98% within 5 of the rebuild (320 readings), median gap -0.1. From it to the next: 98% within 5 (170). The same as the upper bands. |
| Do very low readings sit too low? | **By a few points at times, not by a band.** In the 10 s after a very-low reading, 39% of his casts cost more than gvg.report's highest estimate could pay, short by a median 3.5. But the same is true lower in the scale generally: 30% at 13 to 28, 21% at 29 to 38, 2.5% at 39 and over, short by 2.9, 3.3 and 2.2. The figure is often a little low whenever the monk is low, by about the same few points. |
| Where do the large disagreements come from? | **Changes of weapon set, only.** 246 of the 579 very-low moments (42%) are a monk whose reading sits more than 10 below what C7's set-change rule carries forward from his reading a few seconds before (median 38 there). Typically: at or near 0 on a shield set, he changes to his high set to cast, and gvg.report gives him much less than the difference in maximum. |
| Can the raw record say which is right at those changes? | **No.** He changes back within about 2 s; in the 30 cases where he stayed 6 s or more on the high set, his casts prove no more than gvg.report's figure plus about 3. The record cannot tell 5 from 38 there. What the game does to energy at such a change is the question (below). |
| Does it change H43? | **No.** Part A's climb is the same on the readings the record confirms (no set change since the monk's previous reading): +14.5, +7.7, +2.6 points against 39 and over, every step holding. The after-a-set-change moments, taken alone, die like very-low moments (43.5% against 46.2%), not like 29 to 38 (27.8%), which is where C7's rule would put many of them. |

## What was done

**The rebuild** (`hypotheses-kit/c24_energy.py`, results `results/c24_energy.txt`). For every distinct reliable reading in part A's moments
(66,178 monk-samples: 605 at 12 or under, 6,392 at 13 to 28, 19,443 at 29 to 38, 39,738 at 39 and over), a reliable reading being a gvg.report
sample within 3 s after a cast of the monk's own (C7's rule, as C19), the energy is rebuilt from the cast record:
- starting from gvg.report's shown energy at one reliable reading, forward to the monk's next reliable reading;
- natural regeneration by the set held (4 pips; 3 on single high; 2 on double high);
- the listed cost of every cast he started (a cancelled or interrupted cast still costs, R-680);
- the engine's energy denial on him (C19's mended units, `c19_c7.py`);
- C7's mended set-change rule: at a change of maximum the energy moves by the difference, never under 0; a morale change cuts to the new maximum;
- stopped at the maximum and at 0; a death between the two readings ends the pair.

Two looks for each reading: **in** (from the previous reliable reading to this one: does this reading sit where the casts carry the earlier
one?) and **out** (from this reading to the next: does gvg.report's next reading sit where the casts carry this one?). Pairs holding a skill
whose energy rule the rebuild lacks (upkeeps, Zealous Benediction, the glyphs, Energy Tap and C7's other list) are kept apart: 2% of pairs.

A pair is short: a median 2 s at the low bands, 2 to 4 s above, because a monk casts every few seconds.

## The whole distribution

Gap = gvg.report less the rebuild, in energy (shown energy). Clean pairs.

**In** (does the reading sit where the casts carry the previous reading?):

| start band | pairs | median | 10th to 90th | within 5 | more than 5 below / above | no set change: pairs, within 5 |
|---|---|---|---|---|---|---|
| 12 or under | 592 | -2.0 | -39.5 to +0.7 | 54% | 45% / 1% | 320, 98% (median -0.1) |
| 13 to 28 | 6,209 | -0.7 | -14.9 to +1.3 | 75% | 24% / 0% | 3,801, 99% (median -0.2) |
| 29 to 38 | 18,891 | 0.0 | -3.7 to +1.3 | 91% | 8% / 1% | 9,602, 97% |
| 39 and over | 38,280 | -0.3 | -2.7 to +1.7 | 96% | 1% / 3% | 23,232, 97% |

**Out** (does the next reading sit where the casts carry this one?):

| start band | pairs | median | 10th to 90th | within 5 | more than 5 below / above | no set change: pairs, within 5 |
|---|---|---|---|---|---|---|
| 12 or under | 586 | 0.0 | -32.3 to +0.7 | 66% | 32% / 1% | 170, 98% (median 0.0) |
| 13 to 28 | 6,175 | 0.0 | -9.2 to +2.0 | 80% | 16% / 5% | 2,900, 94% (median +0.3) |
| 29 to 38 | 18,796 | -0.3 | -10.1 to +2.2 | 78% | 19% / 3% | 8,227, 95% |
| 39 and over | 38,349 | -0.2 | -2.7 to +2.0 | 96% | 2% / 2% | 20,629, 98% |

- Leaving out pairs with denial changes nothing (97% of very-low pairs have none).
- The few long pairs (over 10 s: 58 out, 6 in at 12 or under) are far off, median -20; nearly all hold set changes.
- By the start figure in finer steps (0 to 4, 5 to 8, 9 to 12 ...): the out median is 0.0 at every step; the in share more than 5 below is
  36 to 50% from 0 to 16 and falls to 25%, 20%, 15%, 5% and 2% above. The disagreement is a low-energy, set-change matter.

## The casts that prove a reading too low

`c24_afford.py` (results `results/c24_afford.txt`): every own cast in the 10 s after a reliable reading, against gvg.report's **highest** energy
for him at the sample before the cast plus 4 pips to the cast (C7's affordability rule). The game lets no spell be cast without its energy, so a
cast it could not pay proves the estimate too low there. Casts in the 2 s after a change of maximum are counted apart.

| reading | readings | with an unpaid cast | casts (steady) | unpaid | short by, median | casts near a change of maximum, unpaid |
|---|---|---|---|---|---|---|
| 12 or under, after a set change (more than 10 below the rebuild) | 264 | 33% | 150 | 65% | 3.5 | 43% of 228 |
| 12 or under, otherwise | 341 | 35% | 343 | 39% | 3.5 | 48% of 205 |
| 13 to 28, after a set change | 1,246 | 38% | 1,123 | 49% | 3.4 | 40% of 1,279 |
| 13 to 28, otherwise | 5,146 | 33% | 6,748 | 30% | 2.9 | 36% of 3,168 |
| 29 to 38 | 19,443 | 23% | 25,017 | 21% | 3.3 | 25% of 13,652 |
| 39 and over | 39,738 | 3% | 53,021 | 2.5% | 2.2 | 3% of 22,149 |

- A monk near full can rarely run short, so the top band's 2.5% is the floor, not a fair yardstick. Below it the shortfall is about the same
  size everywhere (median 3 to 3.5), and an unpaid cast is a lower bound (energy from an ally or a cost cut would also show here).
- So gvg.report reads a low monk a few points low fairly often, at 12 or under and at 13 to 28 alike. That blurs the band edges by a few
  points, as Fable Analysis 18 expected; it does not move readings by a band.

## The set-change disagreement, and why the record cannot settle it

- **What it looks like.** One drawn case (`results/c24_energy.txt`, "Forty at random"):
  https://gvg.report/report/9a1a8128-c3a5-5683-a05f-92deabee5808 at 12:16 to 12:36, monk 15. He sits at 0 on his spear and shield (maximum 25),
  changes to double high at 12:22, and gvg.report puts him at 19 to 26 (the difference in maximum would give 47). He casts Enchanted Haste,
  Shield of Regeneration and Reversal of Fortune (25 energy) by 12:25.8, back to shield at 0 by 12:28, double high again at 12:29 (gvg.report 1.5
  after a 5-energy cast), back to shield at 12:31.
- **How often.** 246 of the 579 very-low moments (42%) and 1,089 of the 5,505 at 13 to 28 (20%) have their lower monk's reading more than 10
  below C7's rule from his previous reading. C7 already found gvg.report's handling of a change to a higher set from below full irregular
  (`results/c7_swap.txt`: 24% moved by the difference, 45% neither).
- **The cast record.** Monks change back within about 2 s (median window 2 s before the next change of maximum). In the 30 cases where he
  stayed 6 s or more after the reading, his casts prove a median 3.2 energy, never more than 5 above gvg.report's figure
  (`c24_need.py`, `results/c24_need.txt`). That is a lower bound: a monk with 38 need not spend it in 6 s. The record cannot choose.
- **A behavioural sign, not proof.** Taken alone, these after-a-set-change moments lose a player in the next minute 43.5% of the time
  (12 or under) and 31.5% (13 to 28), held +13.2 and +4.5 against 39 and over (both hold). Monks really at 38 would die at about 28%. So the
  moments behave like low energy, which leans towards gvg.report's lower figure there.
- **R-1044's figure carries the same split.** On a shield set it adds the energy he would have on single high (shown plus 62 less the maximum),
  which is C7's rule: the monk above reads 37 on his shield at 12:20 and 2 on double high at 12:26. Whichever rule the game follows, one of
  those two readings is wrong, and the reliable-reading rule picks whichever set he cast on.

## Does it change H43 (`c24_energy_partA.py`, results `results/c24_energy_partA.txt`)

Part A held as C19 held (own and their alive, the minute, the fight state), share of moments with an own death in 60 s, each band against
39 and over:

| moments kept | 12 or under | 13 to 28 | 29 to 38 |
|---|---|---|---|
| all (C19) | +14.2 holds (579) | +7.3 holds | +2.6 holds |
| after-a-set-change readings set aside | +15.0 holds (333) | +8.0 holds | +2.6 holds |
| only readings with no set change since the previous reading (the record agrees) | +14.5 holds (312) | +7.7 holds | +2.6 holds |

- The steps hold too: 12 or under against 13 to 28 +5.2, 13 to 28 against 29 to 38 +5.2 (no-set-change readings).
- No-spike deaths and slides hold in every band as before; fast-spike deaths show no difference or lean slightly the other way.
- So the very-low band stands on readings the cast record confirms.

## Files (in `hypotheses-kit/`)

| file | what it holds |
|---|---|
| `c24_energy.py` → `results/c24_energy.txt` | the forward rebuild, in and out, the whole distribution, the forty a side with links and times |
| `c24_energy_low.json` | every reading at 28 or under with its in and out pairs (for anyone re-cutting) |
| `c24_afford.py` → `results/c24_afford.txt` | the unpaid casts in the 10 s after each reading |
| `c24_need.py` → `results/c24_need.txt` | the least energy his casts prove at the reading |
| `c24_spend.py` → `results/c24_spend.txt` | energy spent in the 10 s after (no difference between groups; not used) |
| `c24_energy_partA.py` → `results/c24_energy_partA.txt` | part A with the set-change readings set aside |

## Choices of Claude (for the co-ordinator to overrule)

- The rebuild starts from gvg.report's shown energy at the reading; the band is told on R-1044's figure, as part A. Both move together.
- "After a set change" = the reading more than 10 below the rebuild from the previous reliable reading; a cut-off of 10 to separate the large
  disagreements from the few-point ones (the distribution has a gap there: 10th percentile -39.5, median -2.0 at 12 or under).
- The forty a side drawn at random with seed 707 from the clean out-pairs.

## For the co-ordinator: one GvG question (route to Denning)

**What happens to a monk's energy when he changes from a set with a lower maximum to one with a higher maximum while he is low?** Example: at
0 energy on a spear and shield (maximum 25), he changes to his double high set (maximum 72). Does he then have 47 (his energy moves by the
difference in maximum, as C7's rule and R-1044's figure assume), 0 (energy stays, only the maximum changes), or something else? And the other
way: from 30 on double high to the shield set, does he keep 25 (cut to the new maximum) or drop to 0 (lose the difference)?

- Why it matters: 42% of the very-low moments (and 20% of 13 to 28) sit where the two rules disagree by a median of about 30 energy; gvg.report
  gives much less than the difference, while R-1044's figure, read on a shield set, gives the full difference. Today H43 does not depend on it
  (the result is the same on readings with no set change), but every later energy reading does.
- What the data says: the raw cast record cannot settle it (monks change back within 2 s); the moments behave like low energy, which leans
  towards gvg.report's figure.
- Options: (a) Denning states the game rule, and the figure is read by it; (b) he tests it in game (a monk at 0 on a shield set changes to
  double high and looks at his energy bar).
- Recommendation: (b) if he does not know it for certain; it is a two-minute test and every energy reading rests on it.
