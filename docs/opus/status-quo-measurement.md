# The status-quo measurement: is an 8v7 just an 8v7, and can a call be judged by the status quo it leads to? (Opus builder, 4 December 2026)

This is the measurement Denning asked for after talking it through with Fable Analysis 9. It follows section 4 of Fable Analysis 9's note on
the even fight, including the cause-by-cause addition to 4.1. His idea: judge a call by the status quo it leads to, whatever kind of decision
made it.

How it was run:
- **Stored data only.** It uses batch 18, the 1,007 counted matches, its plays, its held-out price series and its prepared tables.
- **No fit, and nothing run on GitHub.** Method 1 reads batch 18's own ten held-out win models, which were stored with the batch's prepared data.
- **The price was checked first.** Re-read from those models and tables, it gives back the stored series within 0.009 points at every reading
  sampled.
- **Scripts.** They are scratch files outside the repository.
- **Nothing sealed was read.** His marks are plain text.
- **Ranges.** Every range is 90%, from drawing whole matches again (1,000 draws; for the cards, whole games, 10,000 draws). A cell under 30
  matches on either side is "too few".
- **Verdicts are readings.** Where a method favours a call, that is a reading, not advice. No held-out test here shows a gain for it.

## In short

- **4.1, cause by cause.** The price's own surprise is the change in the steady price after the stretch begins. The six readings held alike are
  death penalty, pit NPCs, flag state, the res clock, where the fight is and the minute. With those held alike, the price's surprise is:
  - **The same for a runner away and a player on a split.** The gap is -0.6 points at 60 s (range -2.2 to +0.8) and +0.1 at 90 s (-1.9 to
    +2.0). The two causes that are calls price alike.
  - **Different for "on the way".** A player walking between fights, alone, not running a flag and not on a split, counts as on the way. Teams
    one down for a runner, or for a split, fare 1.6 and 2.3 points better at 60 s than the price says, against teams one down for a player on the
    way. None of the five added readings closes either gap. The starting price closes the split one.
  - **Different for "dead" at 60 s, but not at 90 s.**
    - Runner v dead is -1.8 at 60 s (-3.7 to -0.3) and -1.1 at 90 s (-3.6 to +0.9).
    - Split v dead is together at both: -0.3 and +0.8.
    - Dead stretches also carry about one more death of their own in the 90 s, with everything held alike: the fight that killed the player goes
      on.
  - **So "an 8v7 is just an 8v7" holds for the two chosen causes against each other.** It does not hold for "on the way". It holds against
    "dead" only after 90 s.
  - Fable's expectation was that causes differ raw and come together once matched. That is not what happened. Raw, they already price alike
    (gaps within 1.5 points); matching opens small gaps.
- **Method 2's pool, by 4.1's rule.**
  - **Pooled:** runner and split, and every reading with the numbers even.
  - **Kept out and named:** on the way and dead, because they stand apart from a chosen cause. Also "home" (held back in base) and mixed causes
    (51% of stretches), because 4.1 did not test them.
  - Both pools are reported.
- **4.2, two verdict methods through job 3's honest test.** Today's like spots on the same decisions give back job 3's figures exactly: 0.43
  for their flag run answered, 0.14 for run again, 0.95 for their boost 30 s away.
  - **Method 1** prices both status quos. It is clear of nought in no kind. Their flag run answered is +2.14 (-0.52 to +4.94). Within the pair it
    is +2.79 (+0.18 to +5.61), just clear.
    - Method 1 stops on their boost 30 s away (2,371 of 2,456 decisions) and on a flag in hand (R-460).
    - The price barely tells the two status quos apart. One runner away and a flag on the way 20 s on move it a median 0.17 points.
  - **Method 2** uses like spots by status quo. It is clear above nought in no kind and clear below nought in one or two:
    - On the full pool, run again is -0.80 (-1.51 to -0.16).
    - On 4.1's pool, their flag run answered is -0.35 (-0.56 to -0.15).
    - Its favoured call's teams do slightly worse than the other call's.
  - **Fable's pass line** was a slope clearly above nought in more kinds than today's one. Neither method passes.
- **4.3, against his 67 marked cards.** 55 cards carry a call of his and a reading (method 1: 48).

  | Reading | Agrees | Range | His commoner call | Shuffled: at least this often |
  |---|---|---|---|---|
  | Today's like spots | 27 of 55 (49%) | 34 to 60 | 53% | 0.61 |
  | Method 1 | 26 of 48 (54%) | 39 to 69 | 56% | 0.44 |
  | Method 2, full pool | 29 of 55 (53%) | 44 to 63 | 53% | 0.43 |
  | Method 2, 4.1's pool | 31 of 55 (56%) | 43 to 70 | 53% | 0.22 |

  "Shuffled" means his marks shuffled among cards of the same kind. None is clearly above the commoner-call line.
- **By Fable's lines, neither method passes.** That line says the report then explains and does not advise, and that goes to him as a shortfall
  of his need. The decision is his, through Fable and the co-ordinator, not this document's.

## 4.1 Is an 8v7 just an 8v7?

**The stretches.**
- **What counts.** A stretch is a team one player down at the main fight on the price's own count (the table's `main_diff_smooth` = -1) for
  10 s or longer, that is three readings or more, 5 s apart.
- **How many.** There are 8,596 stretches in 984 matches. Two matches have no result and are left out.
- **Its cause.** At the stretch's first reading where the engine's own count is one down too, the down team has one player more away from its
  main group than the other team has, for one of these reasons. If the extra absences mix causes, the stretch is "mixed".

| Cause | What it means | Stretches |
|---|---|---|
| runner | carried a flag at some second within 30 s either side | 1,534 |
| split | in the enemy's base or pit, or in another group of two or more away from home | 384 |
| on the way | alone in the field | 647 |
| dead | dead | 1,180 |
| home | in his own base or pit | 435 |
| mixed | the extra absences mix causes | 4,416 |

- **The absent player.** He is the down team's player away for that cause whose absence began last. He was found for every single-cause
  stretch (4,180).
- **Where the dead came back:**
  - at the base res, 498;
  - raised at the fight, 591;
  - not before the end, 87;
  - unknown, 4.

**The outcome.**
- **What is measured.** The down team's steady price 60 and 90 s on, less its steady price at the start. Past the match's end, the result
  (100 or 0) stands in. Deaths of each side in the 90 s are counted too.
- **What it means.** The steady price at the start already prices the 8v7, so this outcome is the price's surprise. "An 8v7 is just an 8v7"
  means that surprise does not depend on the cause.

**Held alike, coarsened into cells:**
- **Death penalty.** Worst and monks', each team's lead in three bands.
- **Pit NPCs.** Sign of the lead.
- **Flag state.** Who holds the stand, the boost clock in five bands, and a flag on the way.
- **The res clock.** Under 20 s, 20 to 60 s, over 60 s.
- **Where the down team's main group is.** Own side, stand, field, enemy side.
- **The minute.** In fives.

A gap is the pooled difference within cells holding both causes. The no-information run shuffles the causes within those cells, 200 times.

**Price at the start.** The causes start at very different prices:
- dead 18.6%
- runner 51.2%
- split 59.6%
- on the way 53.4%

The starting price, in fifths, is given as one more reading held alike.

### Every pair of causes, all stretches

| pair | outcome | raw gap | with the six held alike | stretches used | matches, first / second | no information (matched) | apart? |
|---|---|---|---|---|---|---|---|
| runner v split | steady price 60 s on | -1.2 (-2.4 to -0.2) | -0.6 (-2.2 to +0.8) | 649 of 1918 | 307 / 140 | -0.00 (-1.84 to +1.60) | together |
| runner v split | steady price 90 s on | -1.3 (-2.7 to -0.0) | +0.1 (-1.9 to +2.0) | 649 of 1918 | 307 / 140 | -0.11 (-2.29 to +1.78) | together |
| runner v split | own deaths, 90 s | +0.1 (-0.1 to +0.2) | -0.0 (-0.2 to +0.2) | 649 of 1918 | 307 / 140 | +0.01 (-0.18 to +0.20) | together |
| runner v split | their deaths, 90 s | -0.1 (-0.2 to +0.0) | +0.1 (-0.2 to +0.3) | 649 of 1918 | 307 / 140 | +0.01 (-0.19 to +0.23) | together |
| runner v on the way | steady price 60 s on | +0.3 (-0.6 to +1.1) | +1.6 (+0.4 to +3.2) | 960 of 2181 | 377 / 250 | -0.04 (-1.26 to +1.35) | apart |
| runner v on the way | steady price 90 s on | +0.2 (-0.8 to +1.1) | +1.6 (-0.0 to +3.4) | 960 of 2181 | 377 / 250 | -0.08 (-1.68 to +1.55) | together |
| runner v on the way | own deaths, 90 s | -0.1 (-0.2 to +0.1) | -0.3 (-0.5 to -0.1) | 960 of 2181 | 377 / 250 | -0.01 (-0.16 to +0.16) | apart |
| runner v on the way | their deaths, 90 s | -0.1 (-0.2 to +0.0) | +0.1 (-0.1 to +0.2) | 960 of 2181 | 377 / 250 | +0.01 (-0.14 to +0.16) | together |
| split v on the way | steady price 60 s on | +1.5 (+0.3 to +2.8) | +2.3 (+0.8 to +4.5) | 381 of 1031 | 133 / 178 | +0.03 (-1.90 to +1.85) | apart |
| split v on the way | steady price 90 s on | +1.5 (+0.0 to +3.0) | +2.8 (+0.4 to +5.0) | 381 of 1031 | 133 / 178 | +0.01 (-2.33 to +2.28) | apart |
| split v on the way | own deaths, 90 s | -0.1 (-0.3 to +0.0) | -0.3 (-0.6 to -0.0) | 381 of 1031 | 133 / 178 | -0.01 (-0.32 to +0.24) | apart |
| split v on the way | their deaths, 90 s | +0.0 (-0.1 to +0.2) | +0.0 (-0.2 to +0.3) | 381 of 1031 | 133 / 178 | +0.01 (-0.27 to +0.24) | together |
| runner v dead | steady price 60 s on | -0.0 (-0.7 to +0.6) | -1.8 (-3.7 to -0.3) | 975 of 2714 | 324 / 329 | -0.16 (-1.61 to +1.14) | apart |
| runner v dead | steady price 90 s on | +0.5 (-0.3 to +1.2) | -1.1 (-3.6 to +0.9) | 975 of 2714 | 324 / 329 | +0.07 (-1.90 to +1.97) | together |
| runner v dead | own deaths, 90 s | -1.9 (-2.0 to -1.7) | -0.9 (-1.3 to -0.6) | 975 of 2714 | 324 / 329 | +0.01 (-0.28 to +0.31) | apart |
| runner v dead | their deaths, 90 s | +0.3 (+0.2 to +0.4) | +0.0 (-0.2 to +0.2) | 975 of 2714 | 324 / 329 | -0.00 (-0.17 to +0.15) | together |
| split v dead | steady price 60 s on | +1.2 (+0.2 to +2.4) | -0.3 (-2.8 to +1.8) | 385 of 1564 | 110 / 211 | +0.03 (-1.78 to +1.82) | together |
| split v dead | steady price 90 s on | +1.8 (+0.4 to +3.2) | +0.8 (-3.2 to +3.7) | 385 of 1564 | 110 / 211 | -0.04 (-2.55 to +2.68) | together |
| split v dead | own deaths, 90 s | -1.9 (-2.1 to -1.8) | -1.0 (-1.6 to -0.7) | 385 of 1564 | 110 / 211 | +0.05 (-0.46 to +0.52) | apart |
| split v dead | their deaths, 90 s | +0.4 (+0.3 to +0.5) | +0.1 (-0.2 to +0.3) | 385 of 1564 | 110 / 211 | -0.02 (-0.22 to +0.18) | together |
| on the way v dead | steady price 60 s on | -0.3 (-1.1 to +0.5) | -2.2 (-4.6 to -0.7) | 677 of 1827 | 191 / 317 | +0.08 (-1.63 to +1.84) | apart |
| on the way v dead | steady price 90 s on | +0.3 (-0.7 to +1.2) | -1.3 (-4.0 to +0.8) | 677 of 1827 | 191 / 317 | +0.11 (-1.87 to +2.13) | together |
| on the way v dead | own deaths, 90 s | -1.8 (-2.0 to -1.6) | -1.1 (-1.5 to -0.7) | 677 of 1827 | 191 / 317 | -0.00 (-0.45 to +0.34) | apart |
| on the way v dead | their deaths, 90 s | +0.4 (+0.3 to +0.5) | +0.2 (-0.1 to +0.3) | 677 of 1827 | 191 / 317 | +0.00 (-0.18 to +0.18) | together |

### One more reading held alike at a time (the six, plus one), all stretches

"Apart" means the range with the six held alike is clear of nought. The five added readings are:
- the seconds to the base res, in 15 s steps;
- the absent player's own death penalty: none, down to -15, below -15;
- a ready res on his team, as `features._res_ready` reads it;
- where he comes back: the base, the fight, or not before the end; for a cause other than dead, the fight;
- whether he is a backline monk, told by his bar (`common.monk_kind`, R-698).

The starting price is shown last, as a check. Each entry gives the gap, its range and, in brackets, the stretches used.

- **runner v split, 60 s:**
  - seconds to the base res: -0.3 (-2.0 to +1.5) [377]
  - his own death penalty: -0.8 (-2.5 to +0.9) [577]
  - a ready res on his team: -0.5 (-2.4 to +1.3) [573]
  - where he comes back: -0.6 (-2.2 to +0.8) [649]
  - a backline monk away: -0.5 (-2.3 to +1.2) [606]
  - price at the start: +0.4 (-1.4 to +2.1) [357]
- **runner v split, 90 s:**
  - seconds to the base res: +1.0 (-1.2 to +3.1) [377]
  - his own death penalty: +0.1 (-2.0 to +2.2) [577]
  - a ready res on his team: +0.1 (-2.1 to +2.7) [573]
  - where he comes back: +0.1 (-1.9 to +2.0) [649]
  - a backline monk away: +0.1 (-2.1 to +2.2) [606]
  - price at the start: +1.8 (-0.5 to +3.7) [357]
- **runner v on the way, 60 s:**
  - seconds to the base res: +2.7 (+1.1 to +4.8) [614]
  - his own death penalty: +1.8 (+0.4 to +3.6) [861]
  - a ready res on his team: +1.3 (+0.0 to +3.2) [800]
  - where he comes back: +1.6 (+0.4 to +3.2) [960]
  - a backline monk away: +1.7 (+0.3 to +3.6) [885]
  - price at the start: +1.8 (+0.5 to +3.6) [592]
- **runner v on the way, 90 s:**
  - seconds to the base res: +2.6 (+1.0 to +5.0) [614]
  - his own death penalty: +2.1 (+0.4 to +4.0) [861]
  - a ready res on his team: +1.5 (-0.2 to +3.5) [800]
  - where he comes back: +1.6 (-0.0 to +3.4) [960]
  - a backline monk away: +1.5 (-0.2 to +3.6) [885]
  - price at the start: +2.0 (+0.4 to +3.8) [592]
- **split v on the way, 60 s:**
  - seconds to the base res: +3.4 (+0.6 to +7.5) [219]
  - his own death penalty: +2.8 (+1.1 to +5.1) [340]
  - a ready res on his team: +2.1 (+0.2 to +4.6) [305]
  - where he comes back: +2.3 (+0.8 to +4.5) [381]
  - a backline monk away: +3.1 (+1.2 to +5.5) [330]
  - price at the start: +1.8 (-0.1 to +3.9) [231]
- **split v on the way, 90 s:**
  - seconds to the base res: +3.8 (+0.2 to +7.9) [219]
  - his own death penalty: +3.2 (+0.7 to +5.6) [340]
  - a ready res on his team: +2.7 (-0.4 to +5.3) [305]
  - where he comes back: +2.8 (+0.4 to +5.0) [381]
  - a backline monk away: +3.6 (+0.9 to +6.0) [330]
  - price at the start: +1.9 (-0.5 to +4.4) [231]
- **runner v dead, 60 s:**
  - seconds to the base res: -2.5 (-5.4 to -0.3) [377]
  - his own death penalty: -2.5 (-6.7 to +0.2) [256]
  - a ready res on his team: -2.2 (-4.1 to -0.5) [708]
  - where he comes back: -2.8 (-5.4 to -0.6) [581]
  - a backline monk away: -1.9 (-4.1 to -0.4) [851]
  - price at the start: -1.4 (-2.9 to +0.3) [513]
- **runner v dead, 90 s:**
  - seconds to the base res: -2.2 (-5.9 to +0.5) [377]
  - his own death penalty: -2.5 (-8.3 to +1.0) [256]
  - a ready res on his team: -1.3 (-4.0 to +1.0) [708]
  - where he comes back: -1.6 (-4.8 to +1.1) [581]
  - a backline monk away: -1.2 (-4.1 to +0.7) [851]
  - price at the start: -0.4 (-2.8 to +2.1) [513]
- **split v dead, 60 s:**
  - seconds to the base res: +0.0 (-4.3 to +4.3) [158]
  - his own death penalty: too few (21/109 matches)
  - a ready res on his team: -0.6 (-3.5 to +2.1) [306]
  - where he comes back: -1.9 (-5.9 to +1.6) [219]
  - a backline monk away: -0.2 (-2.9 to +2.1) [319]
  - price at the start: +1.0 (-0.3 to +3.3) [238]
- **split v dead, 90 s:**
  - seconds to the base res: +0.0 (-6.0 to +4.9) [158]
  - his own death penalty: too few (21/109 matches)
  - a ready res on his team: +0.3 (-4.4 to +3.8) [306]
  - where he comes back: -0.8 (-6.9 to +3.5) [219]
  - a backline monk away: +1.4 (-2.9 to +4.6) [319]
  - price at the start: +1.4 (-1.4 to +5.6) [238]
- **on the way v dead, 60 s:**
  - seconds to the base res: -3.5 (-6.9 to -0.7) [288]
  - his own death penalty: +0.8 (-1.9 to +3.6) [205]
  - a ready res on his team: -2.1 (-4.6 to -0.3) [532]
  - where he comes back: -3.7 (-6.3 to -1.6) [427]
  - a backline monk away: -2.7 (-5.3 to -0.8) [571]
  - price at the start: +0.6 (-1.2 to +1.7) [422]
- **on the way v dead, 90 s:**
  - seconds to the base res: -2.9 (-6.8 to +0.6) [288]
  - his own death penalty: +2.1 (-1.6 to +5.9) [205]
  - a ready res on his team: -0.8 (-3.6 to +1.4) [532]
  - where he comes back: -2.4 (-5.8 to +0.1) [427]
  - a backline monk away: -1.3 (-4.2 to +0.9) [571]
  - price at the start: +1.5 (-0.4 to +3.0) [422]

**What would close each pair that stays apart:**
- **Runner v on the way, and split v on the way.** None of the five added readings closes these. The gaps stay +1.3 to +3.8 points.
  - A ready res on the team narrows runner v on the way at 60 s to +1.3 (0.0 to +3.2).
  - The starting price brings split v on the way within reach of nought: +1.8 (-0.1 to +3.9).
  - The on-the-way player is alone and often coming back from a res or out of a broken fight. He is a different status quo from a planned
    absence, and the price prices him as worse than he turns out.
- **Runner v dead at 60 s.** Three readings bring the range to touch nought:
  - his own death penalty: -2.5 (-6.7 to +0.2), on 256 stretches;
  - the starting price: -1.4 (-2.9 to +0.3);
  - where he comes back: -2.8 (-5.4 to -0.6), which does not close it.
  - At 90 s the pair is already together.
- **On the way v dead at 60 s.** His own death penalty closes it: +0.8 (-1.9 to +3.6). So does the starting price: +0.6 (-1.2 to +1.7).

### Every pair of causes, a strict 8v7 (the other team has all eight at the main fight)

| pair | outcome | raw gap | with the six held alike | stretches used | matches, first / second | no information (matched) | apart? |
|---|---|---|---|---|---|---|---|
| runner v split | steady price 60 s on | -1.8 (-3.5 to -0.2) | -3.0 (-6.0 to -0.4) | 236 of 1320 | 157 / 37 | -0.18 (-2.84 to +3.04) | apart |
| runner v split | steady price 90 s on | -2.0 (-4.3 to +0.2) | -2.8 (-6.2 to +1.0) | 236 of 1320 | 157 / 37 | -0.01 (-4.57 to +3.87) | together |
| runner v split | own deaths, 90 s | +0.2 (+0.0 to +0.4) | +0.1 (-0.4 to +0.4) | 236 of 1320 | 157 / 37 | -0.00 (-0.43 to +0.46) | together |
| runner v split | their deaths, 90 s | -0.3 (-0.6 to -0.1) | -0.0 (-0.7 to +0.6) | 236 of 1320 | 157 / 37 | +0.05 (-0.48 to +0.62) | together |
| runner v on the way | steady price 60 s on | +0.8 (-0.2 to +1.8) | +1.9 (+0.2 to +4.0) | 530 of 1555 | 235 / 150 | -0.10 (-1.66 to +1.62) | apart |
| runner v on the way | steady price 90 s on | +0.8 (-0.4 to +2.0) | +2.0 (+0.0 to +4.3) | 530 of 1555 | 235 / 150 | +0.05 (-2.12 to +1.94) | apart |
| runner v on the way | own deaths, 90 s | -0.3 (-0.4 to -0.1) | -0.5 (-0.8 to -0.2) | 530 of 1555 | 235 / 150 | +0.00 (-0.26 to +0.25) | apart |
| runner v on the way | their deaths, 90 s | +0.0 (-0.1 to +0.1) | +0.0 (-0.2 to +0.3) | 530 of 1555 | 235 / 150 | -0.01 (-0.23 to +0.20) | together |
| split v on the way | steady price 60 s on | +2.6 (+0.9 to +4.5) | +3.7 (+1.0 to +6.8) | 159 of 503 | 49 / 94 | +0.06 (-2.48 to +2.67) | apart |
| split v on the way | steady price 90 s on | +2.8 (+0.4 to +5.3) | +4.6 (+0.2 to +8.4) | 159 of 503 | 49 / 94 | -0.13 (-3.73 to +3.59) | apart |
| split v on the way | own deaths, 90 s | -0.5 (-0.7 to -0.3) | +0.0 (-0.4 to +0.5) | 159 of 503 | 49 / 94 | +0.01 (-0.38 to +0.35) | together |
| split v on the way | their deaths, 90 s | +0.3 (+0.1 to +0.6) | +0.0 (-0.6 to +0.6) | 159 of 503 | 49 / 94 | +0.00 (-0.45 to +0.52) | together |
| runner v dead | steady price 60 s on | +0.2 (-0.5 to +0.9) | -2.6 (-5.1 to -0.5) | 584 of 2190 | 214 / 225 | -0.01 (-1.98 to +2.01) | apart |
| runner v dead | steady price 90 s on | +0.8 (-0.0 to +1.7) | -0.7 (-3.8 to +1.8) | 584 of 2190 | 214 / 225 | +0.00 (-2.48 to +2.41) | together |
| runner v dead | own deaths, 90 s | -2.0 (-2.2 to -1.8) | -1.1 (-1.6 to -0.8) | 584 of 2190 | 214 / 225 | +0.02 (-0.37 to +0.41) | apart |
| runner v dead | their deaths, 90 s | +0.3 (+0.2 to +0.4) | +0.0 (-0.3 to +0.2) | 584 of 2190 | 214 / 225 | -0.01 (-0.20 to +0.19) | together |
| split v dead | steady price 60 s on | +2.0 (+0.4 to +3.6) | -0.4 (-7.9 to +4.1) | 147 of 1138 | 32 / 94 | -0.13 (-4.46 to +4.08) | together |
| split v dead | steady price 90 s on | +2.8 (+0.6 to +5.1) | +3.1 (-9.0 to +10.2) | 147 of 1138 | 32 / 94 | -0.30 (-7.57 to +6.36) | together |
| split v dead | own deaths, 90 s | -2.2 (-2.5 to -2.0) | -1.9 (-2.9 to -1.2) | 147 of 1138 | 32 / 94 | -0.03 (-0.91 to +0.78) | apart |
| split v dead | their deaths, 90 s | +0.7 (+0.5 to +0.9) | +0.2 (-0.7 to +0.9) | 147 of 1138 | 32 / 94 | +0.01 (-0.51 to +0.54) | together |
| on the way v dead | steady price 60 s on | -0.6 (-1.6 to +0.3) | -0.8 (-3.8 to +1.0) | 439 of 1373 | 102 / 245 | +0.01 (-2.25 to +2.49) | together |
| on the way v dead | steady price 90 s on | +0.1 (-1.1 to +1.1) | +0.7 (-2.8 to +3.1) | 439 of 1373 | 102 / 245 | -0.01 (-2.71 to +3.16) | together |
| on the way v dead | own deaths, 90 s | -1.7 (-2.0 to -1.5) | -1.2 (-1.8 to -0.6) | 439 of 1373 | 102 / 245 | +0.01 (-0.59 to +0.64) | apart |
| on the way v dead | their deaths, 90 s | +0.3 (+0.2 to +0.5) | +0.1 (-0.3 to +0.3) | 439 of 1373 | 102 / 245 | +0.01 (-0.25 to +0.28) | together |

The one-more-reading lines for the strict 8v7 are in the results sent to Fable Analysis 9. Most cells with split are too few (37 matches with
split).

**What it says in GvG terms.**
- **A planned absence.** A team one down because it chose to send a player away, on a flag run or a split, fares as the price says it will,
  whichever of the two it was.
- **One player down because he is dead.** The price treats this alike within a point or two once 90 s have passed. Over the first minute such a
  team fares about 2 points better against the price than a team whose player is on a run, in the same spot (the tables give the first cause
  less the second: runner v dead, -1.8 at 60 s).
- **A player wandering back alone.** Teams one down for this fare about 2 points worse than the price says, against a planned absence.
- **The weak point.** That the starting prices differ so much (19% for dead, 51% for a runner) is the weak point of reading any of this as cause
  alone. Dead stretches are mostly teams already losing. The cells hold the six readings, not the strength of the position.

## 4.2 Two verdicts for the flag decisions

**The decisions.** These are the decision records of job 3 (`cases.py usual ... all` on batch 18):
- 2,932 for their flag run answered;
- 1,365 for run again after our cap;
- 2,456 for their boost 30 s away;
- 280 for a flag in hand.

The calls are send against hold (a double run counts as send).

**Which inputs a call moves within 20 s.**
- **Moved:**
  - `main_diff_smooth`, numbers at the main fight;
  - `carrying_diff_smooth`, a flag on the way.
- **Moved only by a cap:** `boost_clock`.
- **Also moved by a call** (both turn on whether the flag can reach the stand in time):
  - `boost_near`, a boost 30 s or less away, and whether the other team's flag can still beat it;
  - `morale_certain_diff`, morale once a boost that cannot be stopped has landed.
- **Moved in play, but not knowable for a call not made:** `fight_state`, the health lead, the monks' energy. Method 1 holds them as they were
  at the decision second.

**The other call's values.** These are the kind's mean, from the single runs actually made, 20 s after the decision:

| Kind | Runners away from the main group | Own flag carriers | Single runs |
|---|---|---|---|
| Their flag run answered | 0.81 | 0.45 | 683 |
| Run again | 0.91 | 0.17 | 317 |
| Their boost | 0.51 | 0.49 | 1,431 |

The same move is applied both ways: to a team that held, as if it had sent, and to a team that sent, as if it had held. A first build moved a
sending team by its own runner's state 20 s on. That put how the run went into the verdict, and it was dropped. The leaked build gave their flag
run answered a slope of +3.87, and that figure is not used.

**Method 1: the price of both status quos.**
- **The rows priced.** At the decision second, the spot as it was, with the three moved inputs at their values 20 s on (the call made). Against
  it, the same row with the other call's values. Both teams' rows are moved, and the result is mirrored and calibrated as the series is.
- **Where it stops (R-460):**
  - **Their boost 30 s away, almost whole.** On 2,371 of its 2,456 decisions the enemy's boost is near or certain at the decision second or
    20 s on. Whether it can still be stopped is exactly what the call changes, through the flags' reach, and the price reads that through
    `boost_near` and `morale_certain_diff`. The other call's value of those two is not in the record.
  - **A cap within 20 s.** It stops wherever the team capped within 20 s:
    - their flag run answered, 182;
    - run again, 306;
    - their boost, 23.
  - **The enemy's boost near or certain**, in the other kinds: their flag run answered 60, run again 36.
  - **A flag in hand, whole.** Its calls differ by a cap or a held flag, and the other call's stand, flag lead and boost clock depend on what the
    other team's flag does.

**Method 2: like spots by status quo.**
- **The status quo.** It is read 20 s after the decision, on fourteen readings: numbers at the main fight, a flag on the way, players on a
  split, the stand, the boost clock, the flag lead, death penalty worst and monks', morale, pit NPCs, the res clock, players alive, the minute,
  and the strength gap.
- **The other call's status quo.** The same, moved as above.
- **The like spots.** For each status quo, the K = 120 nearest readings from other matches (K as today's like spots choose it). They are drawn
  from every reading (every 10 s, both teams) of every match, whatever led there, on standardized readings.
- **The outcome.** Each like spot's steady price 90 s on. Said = the call made's value less the other's.
- **The pool:**
  - in full: 166,746 readings from 1,005 matches;
  - by 4.1's rule: 91,422 readings, with 75,324 left out where one team is down for a cause kept out.
  - Today's like spots draw on the decisions of one kind and call: 120 from some hundreds to some thousands.

**The honest test.** It is job 3's (`docs/opus/price-m7-verdicts.md`), copied:
- (i) found against said, in win points;
- (ii) wins less chance;
- the slope within the pair.

The no-information checks are job 3's two:
- (a) said's size taken from another row, with a random sign;
- (b) said shuffled within the pair.

**The slopes.** Each cell gives the slope with its range. A slope of 1 is a verdict that holds as said; 0 is one that carries nothing.

| Kind | Reading | Decisions, matches (sent, held) | Slope (i), win points | Slope (ii), wins less chance | Within the pair | No information (a) | No information (b) |
|---|---|---|---|---|---|---|---|
| their flag run answered | today's like spots | 2932, 723 (339, 696) | +0.43 (-0.06 to +0.92) | +0.76 (-0.46 to +2.06) | +0.17 (-0.33 to +0.69) | -0.01 (-0.36 to +0.38) | +0.04 (-0.33 to +0.41) |
| their flag run answered | method 1 | 2690, 707 (311, 679) | +2.14 (-0.52 to +4.94) | +2.79 (-4.51 to +10.15) | +2.79 (+0.18 to +5.61) | +0.06 (-1.93 to +2.17) | -0.00 (-2.05 to +1.80) |
| their flag run answered | method 2, full pool | 2932, 723 (339, 696) | -0.22 (-0.49 to +0.05) | -0.26 (-1.09 to +0.53) | -0.07 (-0.40 to +0.26) | +0.01 (-0.25 to +0.25) | +0.00 (-0.29 to +0.30) |
| their flag run answered | method 2, 4.1's pool | 2932, 723 (339, 696) | -0.35 (-0.56 to -0.15) | -0.35 (-1.11 to +0.47) | -0.33 (-0.58 to -0.10) | +0.00 (-0.21 to +0.22) | +0.01 (-0.22 to +0.26) |
| run again after our cap | today's like spots | 1365, 465 (266, 395) | +0.14 (-0.24 to +0.51) | +0.49 (-0.88 to +1.75) | -0.28 (-0.72 to +0.15) | -0.01 (-0.50 to +0.49) | -0.00 (-0.47 to +0.54) |
| run again after our cap | method 1 | 1023, 413 (206, 356) | -1.31 (-5.16 to +2.86) | +0.60 (-12.58 to +13.99) | -1.94 (-6.01 to +2.31) | +0.06 (-3.03 to +3.68) | +0.20 (-3.19 to +3.71) |
| run again after our cap | method 2, full pool | 1365, 465 (266, 395) | -0.80 (-1.51 to -0.16) | -2.85 (-5.18 to -0.40) | -0.56 (-1.29 to +0.10) | -0.03 (-0.55 to +0.53) | +0.02 (-0.59 to +0.61) |
| run again after our cap | method 2, 4.1's pool | 1365, 465 (266, 395) | -0.39 (-0.88 to +0.06) | -0.24 (-1.58 to +1.06) | -0.40 (-0.90 to +0.05) | +0.01 (-0.37 to +0.38) | -0.02 (-0.41 to +0.40) |
| their boost 30 s away | today's like spots | 2456, 762 (586, 541) | +0.95 (+0.57 to +1.38) | +1.14 (-0.02 to +2.35) | +0.97 (+0.55 to +1.43) | -0.00 (-0.16 to +0.16) | +0.01 (-0.18 to +0.21) |
| their boost 30 s away | method 1 | 62 decisions, matches send/hold 61/0: too few | stopped or too few | | | | |
| their boost 30 s away | method 2, full pool | 2456, 762 (586, 541) | +0.09 (-0.25 to +0.42) | -2.22 (-3.36 to -0.94) | +0.08 (-0.25 to +0.40) | +0.01 (-0.26 to +0.22) | +0.00 (-0.27 to +0.25) |
| their boost 30 s away | method 2, 4.1's pool | 2456, 762 (586, 541) | +0.21 (-0.03 to +0.48) | -1.39 (-2.50 to -0.19) | +0.12 (-0.21 to +0.46) | -0.01 (-0.21 to +0.21) | +0.00 (-0.24 to +0.28) |

On the decisions all three read (method 1's stops taken out):

| Kind | Reading | Slope (i) | Within the pair |
|---|---|---|---|
| their flag run answered | today's like spots | +0.47 (-0.08 to +0.98) | +0.18 (-0.39 to +0.71) |
| their flag run answered | method 1 | +2.14 (-0.52 to +4.94) | +2.79 (+0.18 to +5.61) |
| their flag run answered | method 2, full pool | -0.24 (-0.52 to +0.05) | -0.18 (-0.51 to +0.17) |
| their flag run answered | method 2, 4.1's pool | -0.39 (-0.60 to -0.19) | -0.39 (-0.65 to -0.14) |
| run again after our cap | today's like spots | -0.05 (-0.46 to +0.36) | -0.47 (-0.95 to +0.03) |
| run again after our cap | method 1 | -1.31 (-5.16 to +2.86) | -1.94 (-6.01 to +2.31) |
| run again after our cap | method 2, full pool | -1.01 (-1.95 to -0.13) | -0.99 (-1.97 to -0.07) |
| run again after our cap | method 2, 4.1's pool | -0.30 (-0.84 to +0.21) | -0.29 (-0.89 to +0.26) |

**The bands.** These are the favoured call's teams less the other's, found in win points, for every band with 30 matches a side:

- **their flag run answered, today's like spots:**
  - 0 to 2      2152 decisions, matches, favoured / other 477/514, said +0.9: found +0.5 (-0.4 to +1.4); wins less chance +1.4 (-1.0 to +3.9)
  - 2 to 5       718 decisions, matches, favoured / other 196/289, said +3.0: found -1.3 (-3.2 to +0.6); wins less chance -0.8 (-5.7 to +3.9)
  - 5 to 10       61 decisions, matches, favoured / other 10/46, said +6.3: too few
  - 10 or more     1 decisions, matches, favoured / other 0/1, said +10.8: too few
- **their flag run answered, method 1:**
  - 0 to 2      2689 decisions, matches, favoured / other 504/573, said +0.3: found +0.4 (-0.4 to +1.2); wins less chance -1.1 (-3.5 to +1.3)
  - 2 to 5         1 decisions, matches, favoured / other 1/0, said +2.5: too few
- **their flag run answered, method 2, full pool:**
  - 0 to 2      1901 decisions, matches, favoured / other 491/453, said +0.8: found -0.2 (-1.1 to +0.7); wins less chance -0.4 (-3.1 to +2.3)
  - 2 to 5       751 decisions, matches, favoured / other 270/258, said +3.2: found -0.5 (-2.0 to +1.2); wins less chance +2.5 (-2.1 to +7.1)
  - 5 to 10      235 decisions, matches, favoured / other 83/126, said +6.7: found -2.4 (-5.9 to +0.9); wins less chance -5.6 (-13.4 to +2.4)
  - 10 or more    45 decisions, matches, favoured / other 12/33, said +12.6: too few
- **their flag run answered, method 2, 4.1's pool:**
  - 0 to 2      1698 decisions, matches, favoured / other 452/455, said +0.8: found -0.5 (-1.4 to +0.6); wins less chance +0.3 (-2.6 to +3.4)
  - 2 to 5       822 decisions, matches, favoured / other 253/303, said +3.2: found -1.6 (-2.8 to -0.3); wins less chance -3.0 (-7.1 to +1.2)
  - 5 to 10      346 decisions, matches, favoured / other 121/164, said +6.7: found -1.6 (-3.8 to +0.8); wins less chance -0.2 (-7.0 to +6.7)
  - 10 or more    66 decisions, matches, favoured / other 11/51, said +12.4: too few
- **run again after our cap, today's like spots:**
  - 0 to 2       687 decisions, matches, favoured / other 231/215, said +1.0: found +0.0 (-1.5 to +1.4); wins less chance +0.5 (-4.9 to +6.0)
  - 2 to 5       634 decisions, matches, favoured / other 203/219, said +3.0: found +1.0 (-0.4 to +2.4); wins less chance +1.7 (-3.2 to +6.7)
  - 5 to 10       44 decisions, matches, favoured / other 21/20, said +5.7: too few
- **run again after our cap, method 1:**
  - 0 to 2      1023 decisions, matches, favoured / other 263/311, said +0.3: found +0.6 (-0.7 to +1.9); wins less chance +1.3 (-2.9 to +5.3)
- **run again after our cap, method 2, full pool:**
  - 0 to 2      1052 decisions, matches, favoured / other 316/286, said +0.8: found -0.5 (-1.6 to +0.6); wins less chance -3.4 (-7.4 to +0.2)
  - 2 to 5       294 decisions, matches, favoured / other 124/99, said +2.9: found -2.8 (-5.4 to -0.4); wins less chance -8.5 (-17.0 to +0.5)
  - 5 to 10       18 decisions, matches, favoured / other 10/6, said +6.2: too few
  - 10 or more     1 decisions, matches, favoured / other 1/0, said +10.8: too few
- **run again after our cap, method 2, 4.1's pool:**
  - 0 to 2       865 decisions, matches, favoured / other 254/264, said +0.9: found +0.9 (-0.6 to +2.4); wins less chance -1.0 (-5.3 to +3.4)
  - 2 to 5       416 decisions, matches, favoured / other 146/156, said +3.1: found -0.8 (-2.9 to +1.0); wins less chance -5.7 (-12.6 to +1.3)
  - 5 to 10       84 decisions, matches, favoured / other 34/43, said +6.3: found -3.9 (-10.0 to +1.3); wins less chance +9.4 (-4.5 to +23.1)
- **their boost 30 s away, today's like spots:**
  - 0 to 2      1477 decisions, matches, favoured / other 434/451, said +0.7: found +0.2 (-0.2 to +0.6); wins less chance +1.4 (-1.1 to +3.9)
  - 2 to 5       546 decisions, matches, favoured / other 265/113, said +3.3: found +2.6 (+0.7 to +4.8); wins less chance +0.0 (-7.8 to +8.2)
  - 5 to 10      354 decisions, matches, favoured / other 165/69, said +7.0: found +9.9 (+6.6 to +13.6); wins less chance +12.3 (+2.7 to +22.1)
  - 10 or more    79 decisions, matches, favoured / other 58/8, said +11.5: too few
- **their boost 30 s away, method 2, full pool:**
  - 0 to 2      1933 decisions, matches, favoured / other 520/523, said +0.7: found +0.1 (-0.5 to +0.8); wins less chance -0.6 (-2.6 to +1.7)
  - 2 to 5       389 decisions, matches, favoured / other 154/164, said +3.1: found +1.6 (-0.2 to +3.2); wins less chance -4.3 (-10.9 to +2.9)
  - 5 to 10      107 decisions, matches, favoured / other 79/20, said +7.0: too few
  - 10 or more    27 decisions, matches, favoured / other 23/4, said +11.9: too few
- **their boost 30 s away, method 2, 4.1's pool:**
  - 0 to 2      1810 decisions, matches, favoured / other 507/528, said +0.7: found +0.0 (-0.6 to +0.7); wins less chance -4.3 (-6.7 to -1.8)
  - 2 to 5       495 decisions, matches, favoured / other 207/180, said +3.1: found +1.8 (+0.2 to +3.4); wins less chance -3.6 (-8.8 to +2.7)
  - 5 to 10      125 decisions, matches, favoured / other 76/37, said +6.7: found +2.0 (-1.0 to +5.2); wins less chance -0.3 (-12.7 to +13.3)
  - 10 or more    26 decisions, matches, favoured / other 20/4, said +13.3: too few

**What it says.**
- **Method 1.** The price moves very little between the two status quos: a median of 0.17 points for their flag run answered, 0.21 for run
  again, and 1.2 points at the 99th. So almost every decision sits in the first band.
  - Its slope is large but wide, and not clear in (i). Within the pair it is +2.79 (+0.18 to +5.61) on their flag run answered.
  - Read plainly: the price does not tell sending from holding by more than a fraction of a point. The few points it does give lean the right
    way more than chance on that one kind, but too faintly to name a call.
- **Method 2.** It leans to the wrong call where it is clear.
  - Run again, full pool: -0.80 (-1.51 to -0.16).
  - Their flag run answered, 4.1's pool: -0.35 (-0.56 to -0.15).
  - It does not gain from the pool chosen by 4.1. Its slope in wins less chance is clear below nought for their boost 30 s away (-2.22 full,
    -1.39 by 4.1's pool).
  - Why it leans the wrong way is not measured here. One possibility, not tested: like spots chosen by status quo alone mix strong and weak
    teams' stretches whose futures differ for reasons the fourteen readings do not carry.
- **Today's like spots.** Unchanged against job 3: their boost 30 s away passes (0.95), and the two flag kinds fail.

## 4.3 Against his 67 marked cards

The cards are found as in the call test (`docs/opus/call-test-67.md`): 58 found, and 9 not found on batch 18's plays.
- **His calls:** send 32, hold 23, wait 8, no difference 1, don't know 1; two taken from an earlier mark.
- **Scored:** a card with a call that takes a side and a reading: 55.
- **Method 1 stopped on 7 found cards:** six where the team capped within 20 s, one where the enemy's boost was near.
- **Method 1's margins are tiny.** 16 of the 51 it read are under 0.1 point and 44 under 0.5. Its favoured call on most cards turns on a hair.

| | His "wait" as not sending by 15 s | His "wait" as send |
|---|---|---|
| Today's like spots | 27 of 55, 49% (34 to 60); commoner 53%; shuffled 49%, p 0.61 | 30 of 55, 55% (41 to 65); commoner 60%; shuffled 53%, p 0.54 |
| Method 1 | 26 of 48, 54% (39 to 69); commoner 56%; shuffled 51%, p 0.44 | 27 of 48, 56% (42 to 68); commoner 54%; shuffled 49%, p 0.25 |
| Method 2, full pool | 29 of 55, 53% (44 to 63); commoner 53%; shuffled 50%, p 0.43 | 32 of 55, 58% (48 to 71); commoner 60%; shuffled 51%, p 0.18 |
| Method 2, 4.1's pool | 31 of 55, 56% (43 to 70); commoner 53%; shuffled 49%, p 0.22 | 32 of 55, 58% (43 to 71); commoner 60%; shuffled 52%, p 0.26 |

In each cell:
- the range is from drawing whole games again (11 games);
- "commoner" is always saying his commoner call;
- "shuffled" is his marks shuffled among cards of the same kind (20,000 times): its mean, and how often it does at least as well.

None is clearly above the commoner-call line. The 11 games give ranges about 25 points wide, so 55 cards cannot tell 50% from 60%.

### Every card

Each card gives:
- his call;
- what the team did by 15 s;
- today's favoured call;
- method 1's favoured call, with what the call made is worth over the other, in points;
- method 2's favoured call, on the full pool and on 4.1's pool, each with the same worth.

✓ agrees with his call; ✗ does not. His "wait" counts as not sending by 15 s. Read by the data only; no replay was watched.

| Card | Team, time, kind | Link | His call | Done by 15 s | Today | Method 1 | Method 2, full pool | Method 2, 4.1's pool |
|---|---|---|---|---|---|---|---|---|
| 15a20f7a-flag-1-129-6 | Dz at 2:09, their flag run answered | https://gvg.report/report/15a20f7a-0112-519a-a5f9-797a6822bf1b#map | hold | hold | hold ✓ | send (+0.00) ✗ | hold (+0.1) ✓ | hold (+1.4) ✓ |
| 15a20f7a-flag-2-187-7 | Team at 3:07, their flag run answered | https://gvg.report/report/15a20f7a-0112-519a-a5f9-797a6822bf1b#map | hold | hold | send ✗ | hold (+0.02) ✓ | send (-0.2) ✗ | send (-5.0) ✗ |
| 15a20f7a-flag-1-245-16 | Dz at 4:05, their flag run answered | https://gvg.report/report/15a20f7a-0112-519a-a5f9-797a6822bf1b#map | hold | hold | hold ✓ | hold (+0.02) ✓ | hold (+0.9) ✓ | send (-1.6) ✗ |
| 15a20f7a-flag-1-277-19 | Dz at 4:37, their flag run answered | https://gvg.report/report/15a20f7a-0112-519a-a5f9-797a6822bf1b#map | send | hold | hold ✗ | send (+0.00) ✓ | send (-5.9) ✓ | send (-5.9) ✓ |
| 3d0f3fc5-flag-1-30-8 | HC at 0:30, run again after our cap | https://gvg.report/report/3d0f3fc5-d078-50f8-adfa-ba7becc95a8a#map | hold | hold | hold ✓ | send (-0.21) ✗ | hold (+0.2) ✓ | hold (+0.7) ✓ |
| 3d0f3fc5-flag-1-153-34 | HC at 2:33, their flag run answered | https://gvg.report/report/3d0f3fc5-d078-50f8-adfa-ba7becc95a8a#map | send | hold | hold ✗ | send (-0.09) ✓ | hold (+0.6) ✗ | hold (+0.7) ✗ |
| 3d0f3fc5-flag-1-203-37 | HC at 3:23, their flag run answered | https://gvg.report/report/3d0f3fc5-d078-50f8-adfa-ba7becc95a8a#map | hold | hold | hold ✓ | send (-0.10) ✗ | send (-5.0) ✗ | send (-3.8) ✗ |
| 45cf6756-flag-2-51-6 | not found on batch 18's plays | https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map | send | | | | | |
| 45cf6756-flag-1-87-9 | not found on batch 18's plays | https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map | hold | | | | | |
| 51683de9-flag-2-352-13 | not found on batch 18's plays | https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map | wait | | | | | |
| 51683de9-flag-2-746-24 | not found on batch 18's plays | https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map | send | | | | | |
| 51683de9-flag-2-241-8 | Crew at 4:01, their flag run answered | https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map | hold | hold | send ✗ | hold (+1.03) ✓ | hold (+3.5) ✓ | hold (+0.5) ✓ |
| 51683de9-flag-2-293-10 | Crew at 4:53, their flag run answered | https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map | hold | hold | send ✗ | hold (+0.76) ✓ | send (-7.8) ✗ | hold (+1.9) ✓ |
| 51683de9-flag-1-692-23 | Men at 11:32, their flag run answered | https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map | send | send | send ✓ | stopped | send (+0.8) ✓ | send (+1.5) ✓ |
| 51683de9-flag-2-743-17 | Crew at 12:23, run again after our cap | https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map | hold | hold | send ✗ | send (-0.27) ✗ | hold (+1.1) ✓ | send (-1.2) ✗ |
| 51683de9-flag-2-1248-36 | Crew at 20:48, their flag run answered | https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map | hold | hold | send ✗ | hold (+0.56) ✓ | hold (+1.7) ✓ | send (-2.6) ✗ |
| 51683de9-flag-2-1436-43 | Crew at 23:56, their flag run answered | https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map | hold | hold | send ✗ | hold (+0.43) ✓ | hold (+1.2) ✓ | send (-0.1) ✗ |
| 53175808-flag-2-201-8 | not found on batch 18's plays | https://gvg.report/report/53175808-daeb-5e11-a57e-f5b96124d398#map | send | | | | | |
| 53175808-flag-1-449-16 | 옷옷옷옷 at 7:24, their flag run answered | https://gvg.report/report/53175808-daeb-5e11-a57e-f5b96124d398#map | hold | hold | send ✗ | send (-0.09) ✗ | hold (+3.2) ✓ | hold (+1.0) ✓ |
| 53175808-flag-2-692-24 | hdm at 11:32, their flag run answered | https://gvg.report/report/53175808-daeb-5e11-a57e-f5b96124d398#map | hold | hold | send ✗ | hold (+0.28) ✓ | send (-2.0) ✗ | hold (+0.5) ✓ |
| 572c2f95-flag-1-127-16 | Men at 2:07, their flag run answered | https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map | hold | hold | send ✗ | hold (+0.05) ✓ | send (-7.7) ✗ | send (-10.0) ✗ |
| 572c2f95-flag-1-234-31 | Men at 3:54, their flag run answered | https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map | hold | hold | send ✗ | hold (+0.06) ✓ | hold (+1.3) ✓ | hold (+6.6) ✓ |
| 572c2f95-flag-2-378-40 | hold at 6:18, their flag run answered | https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map | wait | hold | send ✗ | hold (+0.39) ✓ | send (-0.6) ✗ | hold (+2.1) ✓ |
| 572c2f95-flag-1-612-70 | Men at 10:12, their flag run answered | https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map | send | send | send ✓ | send (+0.06) ✓ | send (+0.1) ✓ | send (+0.0) ✓ |
| 572c2f95-flag-1-1045-95 | Men at 17:25, their flag run answered | https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map | hold | send | send ✗ | hold (-0.00) ✓ | hold (-0.4) ✓ | send (+4.2) ✗ |
| 572c2f95-flag-2-1073-98 | hold at 17:53, run again after our cap | https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map | unknown | hold | hold | hold (+0.00) | hold (+0.5) | send (-0.3) |
| 9b5cdf62-flag-2-695-65 | not found on batch 18's plays | https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map | send | | | | | |
| 9b5cdf62-flag-2-177-13 | Team at 2:55, their flag run answered | https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map | hold | hold | send ✗ | send (-0.44) ✗ | hold (+2.1) ✓ | hold (+1.7) ✓ |
| 9b5cdf62-flag-1-226-16 | HC at 3:42, their flag run answered | https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map | wait | hold | hold ✓ | send (-0.40) ✗ | hold (+0.9) ✓ | send (-2.8) ✗ |
| 9b5cdf62-flag-2-274-23 | Team at 4:34, run again after our cap | https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map | hold | hold | hold ✓ | send (-0.39) ✗ | hold (+3.7) ✓ | send (-1.0) ✗ |
| 9b5cdf62-flag-1-308-24 | HC at 5:08, run again after our cap | https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map | send | hold | send ✓ | send (-0.48) ✓ | hold (+4.7) ✗ | hold (+2.1) ✗ |
| 9b5cdf62-flag-2-358-29 | Team at 5:58, run again after our cap | https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map | send | hold | hold ✗ | send (-0.36) ✓ | hold (+3.2) ✗ | send (-0.3) ✓ |
| 9b5cdf62-flag-1-400-32 | HC at 6:34, their flag run answered | https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map | send | hold | send ✓ | stopped | hold (+0.0) ✗ | send (-3.5) ✓ |
| 9b5cdf62-flag-2-471-35 | Team at 7:51, their flag run answered | https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map | hold | hold | hold ✓ | hold (+0.62) ✓ | send (-0.1) ✗ | hold (+0.9) ✓ |
| 9b5cdf62-flag-2-543-40 | Team at 8:53, their flag run answered | https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map | send | send | send ✓ | send (+0.50) ✓ | hold (-1.9) ✗ | hold (-1.2) ✗ |
| 9b5cdf62-flag-1-641-55 | HC at 10:23, their flag run answered | https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map | wait | hold | send ✗ | stopped | send (-1.3) ✗ | send (-1.9) ✗ |
| 9b5cdf62-flag-1-678-58 | HC at 11:18, their flag run answered | https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map | send | send | hold ✗ | send (+0.36) ✓ | send (+0.1) ✓ | send (+0.4) ✓ |
| 9b5cdf62-flag-1-769-76 | HC at 12:49, their flag run answered | https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map | send | send | send ✓ | hold (-0.35) ✗ | hold (-1.8) ✗ | hold (-2.8) ✗ |
| 9b5cdf62-flag-2-866-86 | Team at 14:18, their flag run answered | https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map | hold | hold | hold ✓ | send (-0.25) ✗ | hold (+1.5) ✓ | hold (+0.5) ✓ |
| a8ba43a8-flag-1-101-7 | 옷옷옷옷 at 1:41, their flag run answered | https://gvg.report/report/a8ba43a8-7703-5131-a6ce-9e274fbd3ac4#map | send | hold | hold ✗ | hold (+0.27) ✗ | send (-0.0) ✓ | hold (+2.9) ✗ |
| a8ba43a8-flag-2-133-12 | RACK at 2:13, their flag run answered | https://gvg.report/report/a8ba43a8-7703-5131-a6ce-9e274fbd3ac4#map | wait | hold | send ✗ | stopped | hold (+3.9) ✓ | hold (+0.2) ✓ |
| a8ba43a8-flag-1-375-31 | 옷옷옷옷 at 6:14, their flag run answered | https://gvg.report/report/a8ba43a8-7703-5131-a6ce-9e274fbd3ac4#map | wait | hold | hold ✓ | hold (+0.32) ✓ | send (-2.6) ✗ | send (-13.6) ✗ |
| af831111-flag-2-481-14 | hdm at 8:01, their flag run answered | https://gvg.report/report/af831111-a724-5a33-ad1d-e01bebeaac6e#map | hold | send | send ✗ | send (+0.06) ✗ | hold (-0.3) ✓ | send (+1.8) ✗ |
| af831111-flag-2-604-21 | hdm at 10:04, their flag run answered | https://gvg.report/report/af831111-a724-5a33-ad1d-e01bebeaac6e#map | send | hold | send ✓ | send (-0.04) ✓ | hold (+1.3) ✗ | hold (+0.6) ✗ |
| af831111-flag-1-706-23 | HC at 11:46, their flag run answered | https://gvg.report/report/af831111-a724-5a33-ad1d-e01bebeaac6e#map | send | hold | hold ✗ | send (-0.07) ✓ | hold (+2.5) ✗ | hold (+0.8) ✗ |
| af831111-flag-1-777-24 | HC at 12:57, their flag run answered | https://gvg.report/report/af831111-a724-5a33-ad1d-e01bebeaac6e#map | send | hold | send ✓ | send (-0.04) ✓ | hold (+1.3) ✗ | hold (+0.2) ✗ |
| af831111-flag-2-965-34 | hdm at 16:05, their flag run answered | https://gvg.report/report/af831111-a724-5a33-ad1d-e01bebeaac6e#map | hold | hold | send ✗ | hold (+0.19) ✓ | send (-2.4) ✗ | send (-0.3) ✗ |
| b870f84e-flag-2-70-11 | Men at 1:10, their flag run answered | https://gvg.report/report/b870f84e-b838-5f2a-ae83-b1e25499d9ee#map | send | send | send ✓ | hold (-0.32) ✗ | send (+1.0) ✓ | send (+1.6) ✓ |
| b870f84e-flag-1-140-17 | hold at 2:20, run again after our cap | https://gvg.report/report/b870f84e-b838-5f2a-ae83-b1e25499d9ee#map | send | send | send ✓ | hold (-0.32) ✗ | hold (-0.4) ✗ | send (+5.0) ✓ |
| b870f84e-flag-2-154-20 | Men at 2:26, their flag run answered | https://gvg.report/report/b870f84e-b838-5f2a-ae83-b1e25499d9ee#map | send | hold | send ✓ | stopped | send (-0.7) ✓ | send (-2.8) ✓ |
| b870f84e-flag-2-315-28 | Men at 5:15, their flag run answered | https://gvg.report/report/b870f84e-b838-5f2a-ae83-b1e25499d9ee#map | send | hold | hold ✗ | send (-0.14) ✓ | send (-10.4) ✓ | send (-6.9) ✓ |
| b870f84e-flag-1-365-33 | hold at 6:05, run again after our cap | https://gvg.report/report/b870f84e-b838-5f2a-ae83-b1e25499d9ee#map | nodiff | hold | send | hold (+0.39) | hold (+0.4) | hold (+1.9) |
| c19f13e3-flag-1-499-37 | Men at 8:18, their flag run answered | https://gvg.report/report/c19f13e3-7c93-5ea8-ae4c-16f2d75104da#map | wait | hold | send ✗ | send (-0.37) ✗ | send (-9.8) ✗ | hold (+1.1) ✓ |
| c19f13e3-flag-2-731-52 | NwAy at 12:10, their flag run answered | https://gvg.report/report/c19f13e3-7c93-5ea8-ae4c-16f2d75104da#map | send | hold | send ✓ | hold (+0.84) ✗ | send (-1.7) ✓ | send (-5.6) ✓ |
| c19f13e3-flag-1-809-60 | Men at 13:29, their flag run answered | https://gvg.report/report/c19f13e3-7c93-5ea8-ae4c-16f2d75104da#map | wait | hold | send ✗ | send (-0.35) ✗ | send (-11.5) ✗ | send (-7.3) ✗ |
| d492aa6c-flag-1-184-22 | not found on batch 18's plays | https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map | send | | | | | |
| d492aa6c-flag-2-254-26 | not found on batch 18's plays | https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map | None (this is the same error we addressed previously. This is 1. a repeat of the previous row and 2. states a decision point for something that has already happened (RACK Air Ele 2 has already left).) | | | | | |
| d492aa6c-flag-2-670-58 | not found on batch 18's plays | https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map | send | | | | | |
| d492aa6c-flag-1-238-25 | hold at 3:56, their flag run answered | https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map | send | send | send ✓ | hold (-0.47) ✗ | send (+1.8) ✓ | send (+0.4) ✓ |
| d492aa6c-flag-2-339-32 | RACK at 5:21, their flag run answered | https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map | send | hold | send ✓ | stopped | hold (+0.0) ✗ | send (-4.2) ✓ |
| d492aa6c-flag-2-397-37 | RACK at 6:37, their flag run answered | https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map | None | send | send | hold (-0.37) | send (+1.6) | send (+3.8) |
| d492aa6c-flag-2-506-43 | RACK at 8:20, their flag run answered | https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map | send | hold | send ✓ | stopped | send (-2.5) ✓ | send (-8.9) ✓ |
| d492aa6c-flag-2-574-48 | RACK at 9:28, their flag run answered | https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map | send | hold | send ✓ | hold (+0.18) ✗ | hold (+1.6) ✗ | send (-0.6) ✓ |
| d492aa6c-flag-1-660-56 | hold at 11:00, their flag run answered | https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map | send | send | hold ✗ | hold (-0.64) ✗ | send (+4.4) ✓ | send (+6.7) ✓ |
| d492aa6c-flag-1-749-63 | hold at 12:29, their flag run answered | https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map | send | hold | hold ✗ | hold (+0.48) ✗ | hold (+0.8) ✗ | send (-2.6) ✓ |
| d492aa6c-flag-2-925-78 | RACK at 15:25, their flag run answered | https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map | hold | send | hold ✓ | hold (-1.01) ✓ | send (+0.4) ✗ | send (+0.9) ✗ |
| d492aa6c-flag-1-1003-82 | hold at 16:43, their flag run answered | https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map | send | hold | send ✓ | hold (+0.28) ✗ | send (-1.4) ✓ | send (-3.2) ✓ |

## 4.4 What it would show if nothing were there

- **4.1.** The causes are shuffled within each matched cell, 200 times. Every pair's no-information gap is centred within 0.2 points of nought.
  Its range is printed beside each gap in the tables: about ±1.5 to ±2.5 points on the price, ±0.3 on deaths.
- **4.2.** Job 3's two checks, printed with each slope:
  - (a) is centred at nought (within 0.06), with ranges from ±0.25 for method 2 to ±3.5 for method 1;
  - (b) is likewise centred at nought.
  - Method 1's ranges are wide because its said is tiny.
- **4.3.** His marks are shuffled among cards of the same kind, 20,000 times. The means are 46 to 53%, beside each agreement above.

## What was not checked

- **Method 1's held inputs.** It holds `fight_state`, health, the monks' energy and every other input at their values at the decision second.
  Only the three inputs the brief names are moved.
- **The other call's values.** They are the kind's means, not this team's own runner. A double run is read as one runner's difference when it is
  the other call.
- **4.1's causes.** They are read from positions:
  - "runner" is a flag carried within 30 s either side;
  - a split is the enemy's base or pit, or a group of two or more away from home.
  - The cause of the "mixed" half of the stretches, and of "home", was not judged.
  - The starting price, held alike as a check, closes several gaps. The cells do not hold the strength of the position.
- **Res signets.** A Resurrection Signet alone is not read. The reading is the engine's "a ready res" (a res skill recharged, or a signet not used
  since the team's last boost), on bars as observed; 72% of bars are seen whole.
- **Method 2's like spots** come from other matches (own match out), not from other groups of matches.
- **The 9 unfound cards** are listed in the call test.
- **No replay was watched.**
