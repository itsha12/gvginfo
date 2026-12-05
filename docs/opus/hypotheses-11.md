# H43b, F2, H47b and H48: the round's last batch (2026-12-05)

The builders' notes whole (C24, C25, C26), read by Fable Analysis 19.

## Verdicts

| test | verdict |
|---|---|
| The very low energy band against the raw record | confirmed where one set is held (98% within 5); a few points low at times; at a swap up settled by his answer (R-1050): gvg.report's low figure is right |
| H43b (a): the bands with strength and their denial held | holds, a little larger (+15.2, +8.1, +3.3); in all nine strength cells; 29 to 38 only against two or more denial skills |
| H43b (b): a quick res after a fast-spike kill | back to eight: holds to 60 s (+64, +32), no difference at 120 s; the price 120 s on: leans (+3.3, not inside one match); further deaths: no difference; a slide: leans the other way (+4.7; +8.1 holds with the price before held) |
| F2: the spare flag at a stand loss | holds at every place it is counted (in hands at home +42 / +14; lying at home +19 / +8); by the stand too few (28) |
| H47b: cut off from his monks, in their reach, by the second | holds in every cell (deaths x5.5 to x8.7); out of their reach leans (rates a tenth as big); by distance holds |
| H47b: any cell as a team's habit while level | no cell holds; 17 of 29 hold the other way; closed as a habit |
| H48: hindered by the second | holds, every kind (big hits x0.59 all kinds) |
| H48: a team's habit while level; removal speed; defensive interrupts | no difference (attempts lean, -0.32); Blind too few |
| H48: snared more, own deaths while level | holds (+0.08; inside one guild +0.06) |

## The builders' questions, answered (Fable Analysis 19)

**C24.** The weapon-swap question is answered by Denning (R-1050, energy hiding): gvg.report's figure after a swap up is right and C7's set-change rule in the rebuild is wrong there; R-1044's sum over-reads only at 0 on a lower set.

**C25.** (1) Which flags are a back-up flag for F2: every place is kept, with the seconds since the pickup
and the zone; the "made ready" reading is taken up 30 s or more before the loss and still at home or by the
stand. (2) "In hands, within the stand's range" is outside F2: the stand fight. (3) What became of the 28
flags by the stand (returned, or lying to the end): a small cut, kept in TEST-QUEUE section 6; the 28 stay
"too few for now".

**C26.** (1) Withdrawn: "a team pinned on its monks" is not a concept of his (his word, 5 December) and no such reading is built or tested; the line stays a count with no reading given. The fight-state cut is kept small, only if a reading comes to need it. (2) Yes: the snare belongs with footing; queued on every player, with H3b. (3) No: the
attempt is not reweighted. The interrupt dating at 2 s is accepted.

## H43b: the bands with strength and denial held; a quick res (C24)

Opus Builder C24, for Fable Analysis 18 through the co-ordinator. Read only, on C19's files (batch 18's 1,007 counted matches). Nothing fitted,
nothing on GitHub, no sealed field read, no report wording. Energy bands are Denning's: 12 or under, 13 to 28, 29 to 38, 39 and over.
Script `hypotheses-kit/c24_h43b.py`, results `hypotheses-kit/results/c24_h43b.txt`. Verdicts as C19's (300 draws of whole matches, 200
shuffles inside the held cells, the same team inside one match; "too few" under 100 a side).

## Verdict first

| re-cut | result | verdict |
|---|---|---|
| (a) Part A, held also on the strength gap and the other team's energy-denial skills | Share of minutes with an own death, each band less 39 and over: **+15.2, +8.1, +3.3 points** (C19: +14.2, +7.3, +2.6). Every step between neighbouring bands holds (+7.2, +4.5, +3.3). No-spike deaths, deaths with no attempt, slides and pressure attempts faced all hold in every band; fast-spike deaths show no difference (13 to 28 leans, +0.01 a minute). | **holds, a little larger** |
| (a) inside each strength-gap third | Every band above 39 and over in every third: lowest third +14.2, +8.6, +3.0; middle +18.8, +8.8, +3.6; highest +11.4, +6.8, +3.1. | **holds in all nine** |
| (a) inside each count of their denial skills | With 2 or more (81% of moments): +17.2, +8.5, +3.9, all hold. With 1: 13 to 28 +5.5 holds, 29 to 38 no difference, 12 or under too few (52). With none: 13 to 28 +7.1 holds, 29 to 38 no difference, 12 or under too few (59). | **holds where the cases are; 29 to 38 only against two or more** |
| (b) back to eight after a fast-spike kill | Resed within 10 s against down over 30 s or the base res, back to eight: **+64 points at 30 s, +32 at 60 s (both hold), +5 at 120 s (no difference).** 10 to 30 s: +60, +23 (hold), +2 (no difference). | **holds to 60 s, gone by 120 s** |
| (b) the steady price 120 s on | Resed within 10 s: the price falls 3.9 points over the 2 minutes, against 6.8 for the slow side; held **+3.3 (leans)**, and +2.6 (leans) with the price just before also held. Inside one match the sign is the other way (-0.6). 10 to 30 s: no difference. | **leans: about 3 points less lost** |
| (b) a slide (3+ further deaths in 90 s) | Resed within 10 s 32%, slow side 29%: held **+4.7, the wrong way for the quick res (leans)**; with the price just before held, **+8.1 (holds)**. 10 to 30 s: no difference. | **no protection; slightly more slides after a quick res** |

## (a) Part A held also on the strength gap and the other team's energy-denial skills

**What was held.** C19's keys (own and their alive, the minute in fives, the fight state in thirds), plus:
- the strength gap in thirds: the team's own gap at the moment, from batch 18's tables (as C21 read it), cut at -175 and +203;
- the other team's count of energy-denial skills on its bars: 0, 1, 2 or more.
  - Choice of Claude: an energy-denial skill is one the engine's denial reading reads (`energy.py`: Mind Wrack, Energy Surge, Energy Burn, Power
    Leak, Shame, Guilt, Malaise), counted on the other team's eight bars as the replay holds them; a skill on two bars counts twice.
  - The deaths model's own match-up count (`buildfeat.py`, "Energy Loss" in what a skill causes) was not used: it also counts skills that cost
    the caster energy (Glyph of Essence, Ether Feast, Protective Bond, Divine Boon), so it is not a count of denial on this team.

**Count.** All 33,089 moments have both. By band:

| band | gap: lowest third | middle | highest | their denial skills 0 | 1 | 2 or more |
|---|---|---|---|---|---|---|
| 12 or under (579) | 36% | 38% | 26% | 10% | 9% | 81% |
| 13 to 28 (5,505) | 35% | 35% | 29% | 8% | 9% | 82% |
| 29 to 38 (12,272) | 33% | 35% | 33% | 9% | 10% | 81% |
| 39 and over (14,733) | 32% | 32% | 35% | 12% | 11% | 77% |

Low monks lean a little towards weaker teams and teams facing more denial, as expected; not enough to move the result.

**Held, each band less 39 and over, in 60 s:**

| result | 12 or under | 13 to 28 | 29 to 38 |
|---|---|---|---|
| share with an own death (points) | +15.2 (+10.8 to +18.7) holds | +8.1 (+6.7 to +9.6) holds | +3.3 (+2.2 to +4.3) holds |
| own deaths | +0.61 holds | +0.26 holds | +0.09 holds |
| own deaths, no fast spike | +0.61 (+0.48 to +0.75) holds | +0.25 holds | +0.08 holds |
| own deaths from a fast spike | -0.00 no difference | +0.01 leans | +0.00 no difference |
| own deaths with no attempt at all | +0.36 holds | +0.12 holds | +0.04 holds |
| slide (points) | +10.4 holds | +4.4 holds | +1.2 holds |
| pressure attempts faced | +0.48 holds | +0.35 holds | +0.19 holds |
| kills | +0.03 no difference | +0.02 no difference | +0.01 no difference |

- **With the fight state not held** (the strength gap and denial count instead): +19.9, +11.1, +5.0, all hold; here fast-spike deaths hold at
  13 to 28 (+0.02) and 29 to 38 (+0.01), which goes away once the fight state is held.
- **Steps, held on all the keys:** 12 or under against 13 to 28 +7.2 (+3.9 to +10.8); 13 to 28 against 29 to 38 +4.5; 29 to 38 against 39 and
  over +3.3. All hold, for deaths, no-spike deaths, deaths with no attempt and slides alike. Fast-spike deaths: no difference at every step.
- **Raw, share with an own death, by their denial skills:**

| their denial skills | 12 or under | 13 to 28 | 29 to 38 | 39 and over |
|---|---|---|---|---|
| 0 | 39.0% of 59 | 41.4% of 459 | 32.7% of 1,145 | 28.1% of 1,837 |
| 1 | 46.2% of 52 | 36.9% of 512 | 30.0% of 1,230 | 26.9% of 1,567 |
| 2 or more | 45.9% of 468 | 34.1% of 4,534 | 26.9% of 9,897 | 20.1% of 11,329 |

  A note on that table: teams facing no denial die more at 39 and over (28% against 20%). Which builds carry no denial skill is not read
  here; so the small-count rows are a different set of match-ups, not only "less denial".

## (b) A quick res after a fast-spike kill

**Rows.** Part D's 1,363 fast-spike kills on a team of eight at the main fight with 90 s or more left (506 matches): resed within 10 s 595;
10 to 30 s 269; over 30 s or back at the base res 499.
- 85 kills have under 120 s left: left out of "back to eight at 120 s" only.
- 117 have no price 120 s on (past the end, or no series): left out of the price result only.
- Choice of Claude: the steady price is the median of seven 5 s readings of batch 18's held-out series (the stand-in's price, R-904). "Just
  before" is the seven readings ending at the last one before the kill; "120 s on" the seven ending at the kill plus 120 s.
- Held as part D: the lower monk's band, the other team's ready interrupts in reach of the body (none / one or more), the base res band; and
  always the fight state at the death in thirds. Checks: the band not held (more cases); the steady price just before also held (in fifths).

**Raw:**

| time down | kills (matches) | back to eight at 30 s | at 60 s | at 120 s | price just before | price 120 s on less just before | slide | fight state at the death |
|---|---|---|---|---|---|---|---|---|
| resed within 10 s | 595 (305) | 71% | 65% | 64% | 39.9 | -4.2 | 33% | -0.04 |
| 10 to 30 s | 269 (199) | 70% | 61% | 61% | 36.7 | -7.0 | 28% | -0.07 |
| over 30 s or the base res | 499 (313) | 7% | 35% | 58% | 29.8 | -7.0 | 30% | -0.11 |

Quick reses happen where the team stood better before the kill (price 39.9 against 29.8, fight state -0.04 against -0.11). That is why the
fight state at the death is held in every line and the price before is held in the check.

**Held** (band, interrupts in reach, base res band, fight state at the death):

| result | resed within 10 s less over 30 s | 10 to 30 s less over 30 s |
|---|---|---|
| back to eight at 30 s (points) | +63.6 (+59.4 to +68.2) holds | +60.4 holds |
| back to eight at 60 s | +31.6 (+25.8 to +37.5) holds | +23.4 holds |
| back to eight at 120 s | +5.3 (-0.9 to +10.4) no difference | +2.2 no difference |
| steady price 120 s on less just before (points) | +3.3 (+1.3 to +5.0) leans (inside one match -0.6) | +0.2 no difference |
| slide (points) | +4.7 (+0.8 to +10.1) leans, the wrong way | -0.6 no difference |
| further own deaths in 90 s | +0.18 no difference | -0.22 no difference |

- Band not held: back to eight at 60 s +30.0 holds; at 120 s +4.9 leans; price +3.8 leans; slide +4.4 leans (the wrong way).
- Price just before also held: back to eight at 60 s +31.9 holds; price +2.6 leans; **slide +8.1 (+2.5 to +15.0) holds, the wrong way**.

**What this says, in GvG terms:**
- "Back to eight" at 30 and 60 s is largely what a quick res is: the player is up. It shows the team usually stays at eight once resed (65%
  at 60 s), but it is not evidence that the fight went better. By two minutes the slow side has caught up through the base res and other
  reses (58% against 64%, no difference).
- The steady price, the measure closest to "the fight is not doomed", leans in the quick res's favour by about 3 points over two minutes, but
  not inside the same team's games.
- Slides are slightly more common after a quick res, not less. A quick res usually means the fight is still on, both teams at the main fight
  in range: more deaths of either side follow. A slide here counts deaths only, not who is winning.
- So "a quick res leaves the fight as it was" is at most partly so: the team is back to eight sooner and loses a little less price, but the
  deaths that follow a fast-spike kill come regardless, and a little more often.

## Files (in `hypotheses-kit/`)

| file | what it holds |
|---|---|
| `c24_h43b.py` → `results/c24_h43b.txt` | both re-cuts, every table above with its full row |
| `c24_kills_b.json` | the 1,363 kills with time down, back to eight at 30, 60, 120 s, price before and its change, slide |

## For the co-ordinator

Nothing waits on Denning from this note. The one GvG question from this job (what a change of weapon set does to a low monk's energy) is in
`c24-energy-check.md`.

## F2: the spare flag at a stand loss (C25)

Opus Builder C25, for Fable Analysis 18. Read only, on batch 18's 1,007 counted matches, on the same engine as C22 (flagcount, b4d882f6).
Nothing was fitted, nothing ran on GitHub, no sealed field was read and no repository file changed. Ranges are 90%, from drawing whole
matches again. "No information" (n.i.) = the group label shuffled inside the held cells, 200 times. These are readings of the data, not advice.

Files, in `hypotheses-kit/`:
- `c25_ex.py` → `c25_out/`: every stand loss of each match, with where the losing team's flag was at that second; and every carry of every
  flag life, with the engine's own "held at home" reading (`Moments.held_at`, R-576) and who held the stand at its pickup.
- `c25.py` → `results/c25.txt`: every table below, with the cases and links.

## Verdicts

| question | reading |
|---|---|
| A spare flag out when the stand is lost: is our flag in again faster? | **Yes, at every place it can be, held alike** (minute in fives, players alive each side, fight state). Within 30 s, against no flag taken up: lying by the stand +61 points (too few, 28), held at home +42, lying at home +19. All far outside no information. |
| Does it last? | The edge shrinks with time. Within 120 s: held at home +14, lying at home +8, lying by the stand +3 (no difference). It mostly brings the flag in sooner, not more often. |
| Their first boost stopped | The holder's first boost comes 120 s after the capture, so this is the 120 s figure. Same verdict as the line above. |
| Own deaths in the 60 s after | A flag in hands: about 0.12 fewer deaths a loss. A flag lying: no difference. |
| Is C22's "held back" what the engine reads as "a flag held at home" (ENGINE_NOTES 19)? | **No. They are two different things, with no run in common.** None of C22's 26 held-back runs is read by the engine as held at home, on any second. The engine's 311 held-at-home carries include none of C22's runs. |

## The pool

- **Every stand loss in the 1,007 matches:** 7,599 losses in 851 matches. A loss is a capture of the stand from a team that held it
  (`st.caps`; a capture with no player recorded is dropped, R-969).
  - C22's figures come out the same: 28 losses with a flag lying by the stand, and 7,571 without.
- **Where the losing team's flag was at the loss second.** This is read from the engine's flag lives (`Moments.flag_lives`):
  - the flag's life still going at that second;
  - its last carry begun by then;
  - in hands, or lying where its carrier put it down.
- **Places:**
  - "Within the stand's range" means within `common.STAND_R` (1,500 units, straight line) of the hall's flag stand.
  - "Home" means Denning's labelled zones on the team's own side: own base, own pit and backside.
  - The stand's range is checked first.
- **Held alike:** the minute in fives (0 to 25 and on), own players alive (8 / 7 / 6 or fewer), theirs alive (the same bands), and the
  losing team's fight state in thirds.
  - The thirds are cut at this pool's own tertiles, -0.022 and +0.019.
  - Each group is compared with "none taken up".
- **Windows past the match's end:** a window that runs past the end with no flag in is not read (R-460). The [n] after each figure is the
  number of losses read.

## 1. The count

| where the losing team's flag was | losses | share | matches |
|---|---|---|---|
| lying within the stand's range | 28 | 0.4% | 27 |
| in hands, within the stand's range | 793 | 10% | 348 |
| in hands, outside home and the stand's range | 246 | 3% | 180 |
| held at home (base, backside, own pit) | 2,022 | 27% | 615 |
| lying at home (base, backside, own pit) | 531 | 7% | 322 |
| lying elsewhere (not asked for; push side or the far stand area) | 23 | 0.3% | 22 |
| none taken up | 3,956 | 52% | 817 |

- Every lying flag but one was left by a living player.
- The engine reads 7 of the 2,022 "held at home" carriers as holding at home inside the team (R-576).

**Read before using the groups:**
- **"In hands, within the stand's range" is the stand fight itself, not a spare flag.**
  - Our flag is back on the stand within 5 s in 67% of these losses, and the median is 3 s.
  - Our runner is at the stand when theirs caps, and caps straight back.
- **"Held at home" includes runners on their way.** The backside counts as home, as the spec says.
  - 845 of the 2,022 are carried in the backside. There the flag is in within 30 s 68% of the time, against 30% in the base.
  - 974 of the 2,022 were taken up under 10 s before the loss.
- **"In hands, outside home and the stand's range":** 182 of the 246 are inside Denning's labelled stand area but beyond 1,500 units.

## 2. Raw results

| where the flag was | losses | in within 30 s | 60 s | 120 s | their first boost stopped | own deaths in 60 s | median s when in |
|---|---|---|---|---|---|---|---|
| lying within the stand's range (too few) | 28 | 64% [25] | 75% [24] | 83% [24] | 83% [24] | 0.42 [24] | 9 |
| in hands, within the stand's range | 793 | 97% | 98% | 99% | 99% | 0.27 | 3 |
| in hands, outside home and the stand's range | 246 | 87% | 94% | 97% | 97% | 0.25 | 12 |
| held at home | 2,022 | 45% | 79% | 90% | 90% | 0.36 | 31 |
| lying at home | 531 | 22% | 55% | 83% | 83% | 0.46 | 49 |
| lying elsewhere (too few) | 23 | 43% [21] | 52% | 90% | 90% | 0.60 | 56 |
| none taken up | 3,956 | 4% [3,897] | 30% | 74% | 74% | 0.54 | 73 |

**How long before the loss the flag was taken up or put down.** "Made ready" is closest to 30 s or more.

| group | how long before the loss | losses | in within 30 s | 60 s | 120 s | own deaths in 60 s |
|---|---|---|---|---|---|---|
| lying within the stand's range | under 10 s / 10 to 30 s / 30 s or more | 7 / 4 / 17 | 57% / 100% / 57% | 86% / 100% / 62% | 86% / 100% / 77% | 0.14 / 0.25 / 0.62 |
| held at home | under 10 s / 10 to 30 s / 30 s or more | 974 / 842 / 206 | 34% / 59% / 46% | 78% / 81% / 68% | 90% / 91% / 85% | 0.37 / 0.35 / 0.40 |
| lying at home | under 10 s / 10 to 30 s / 30 s or more | 142 / 132 / 257 | 27% / 18% / 21% | 57% / 52% / 56% | 79% / 83% / 85% | 0.41 / 0.40 / 0.52 |
| none taken up | | 3,956 | 4% | 30% | 74% | 0.54 |

**By zone, home groups:**

| group | zone | losses | in within 30 s | 60 s | 120 s |
|---|---|---|---|---|---|
| held at home | own base | 1,135 | 30% | 75% | 88% |
| held at home | own pit | 42 | 2% | 76% | 88% |
| held at home | backside | 845 | 68% | 83% | 93% |
| lying at home | own base | 303 | 10% | 46% | 79% |
| lying at home | own pit | 8 | 0% | 25% | 67% |
| lying at home | backside | 220 | 40% | 69% | 88% |

## 3. Held alike: each group less "none taken up"

Points, with the 90% range; n.i. = no information; [n] = losses of the group in cells shared with "none taken up". The own deaths column is
in deaths a loss.

| where the flag was | in within 30 s | 60 s | 120 s (= their first boost stopped) | own deaths in 60 s |
|---|---|---|---|---|
| lying within the stand's range (too few) | **+60.8 (+45.4 to +76.9)** [25]; n.i. -4 to +8 | **+42.5 (+27.4 to +55.9)**; n.i. -13 to +17 | +3.4 (-9.3 to +15.7); n.i. -18 to +12 | +0.07 (-0.14 to +0.32) |
| in hands, within the stand's range (the stand fight) | +93.1 (+91.9 to +94.5) [791] | +66.3 | +20.0 (+18.3 to +21.6) | **-0.13 (-0.19 to -0.08)** |
| in hands, outside home and the stand's range | +83.4 (+80.0 to +86.9) [246] | +61.8 | +18.6 (+16.1 to +20.8) | **-0.14 (-0.23 to -0.07)** |
| held at home | **+41.5 (+39.1 to +43.6)** [2,010]; n.i. ±2 | **+46.1 (+43.8 to +48.2)** | **+14.2 (+12.5 to +16.0)**; n.i. ±2 | **-0.12 (-0.16 to -0.08)**; n.i. ±0.04 |
| lying at home | **+18.8 (+15.9 to +22.0)** [517]; n.i. ±2 | **+25.1 (+21.3 to +29.4)** | **+7.5 (+4.4 to +10.5)**; n.i. ±3 | -0.01 (-0.08 to +0.06) |
| lying elsewhere (too few) | +39.2 (+21.3 to +58.5) [21] | +21.5 (+2.3 to +40.5) | +15.8 (+5.5 to +25.3) | +0.03 (-0.27 to +0.35) |

**Read across.**
- **Denning's reason holds in direction and is wide.** A team that has its next flag out when the stand falls is back on the stand much
  sooner than a team that has not taken it up. This holds at every place the flag can be, with the minute, the numbers and the fight held
  alike.
- **By the stand it is fastest at first, but the 28 cases are too few.** Within 120 s it is level with no flag taken up. Seven of the 28 (Apes, Men 3:19, RV,
  One 2:32, chic, Team 23:45, GW크 15:37) never got a flag in again; some may be matches that ended soon after: a flag left by a stand that is then lost can sit there while the other team holds.
- **At home, in hands, is worth more than lying at home.**
  - In hands: +42 at 30 s, and the edge is still +14 at 120 s.
  - Lying at home: +19 at 30 s.
  - A flag in hands also goes with about one death in eight fewer in the next minute. A flag lying does not.
- **Not a test of the call.** This holds the fight but not why the flag was out. Many "held at home" flags were taken up under 10 s before
  the loss, so a run was already starting. The cleanest "made ready" rows (taken up or put down 30 s or more before) still beat no flag
  taken up: held at home 46% against 4% within 30 s; lying at home 21%.

## 4. C22's "held back" against the engine's "a flag held at home" (ENGINE_NOTES 19, R-576, R-869)

**They are different things, with no run in common.**
- **C22's "held back":** one of H1's runs, begun with the stand already ours, and put down (or still carried at 90 s) nearer our spawn
  than the stand. This is a flag fetched and parked at home while we hold the stand.
- **The engine's "a flag held at home":** a carry that never leaves the team's own ground while all of the team but one stands there with
  the carrier, and five or more of the enemy are in the base. This is a flag in hand while the team defends its base. It is no run and
  sends no runner.

**What the data shows:**
- **C22's runs:** 26 held-back runs found again (23 with 90 s or more left, as in C22's table, and 3 with less). All 26 were matched to the
  engine's carry.
  - The engine reads none of them as held at home, on any second.
  - Enemy players in the base at their pickup: 0 in 18, 1 in 6, and 2 in 2. The engine needs 5.
- **The engine's held-at-home carries:** 311 after the gates, of 15,057 carries.
  - The stand was the enemy's at the pickup in 279 of them, and ours in 23.
  - 268 had 5 or more enemy in the base at the pickup.
  - None is one of C22's held-back runs.
- **Wider: every carry begun with the stand ours and put down back toward our spawn** (any carry, not only H1's runs): 1,627 carries. The
  engine reads 17 of them as held at home.
- **At the stand losses:** the engine reads 7 of the 2,022 "held at home" flags as held at home at the loss second.

So C22's count cannot be checked against the engine's reading. "Held back" is a new thing to the engine. The nearest engine terms are
R-505's flag brought up, the part-run (R-535), and the flag left lying (R-586). None of them is "a flag made ready while the stand is ours".

All 26 held-back runs, with links and times, are in `results/c25.txt`, section 6. Two examples:
- Book, https://gvg.report/report/27d03c34-b283-5a83-a5dd-70a02424523d#map: the 8 Monk picks up at 13:46 and puts it down in the base at 13:51.
- RACK, https://gvg.report/report/5781d01c-1806-5b96-a0e7-877214a8328b#map: the 8 Monk picks up at 9:55 and puts it down at the pit at 9:56.

## Decided by C25 (to overrule)

- **Fight state:** cut in this pool's own thirds (-0.022 and +0.019), not H2's +0.02 and +0.16. H2's cuts fit a moment with two of their
  damage dealers dead, and most stand losses are near even.
- **A carrier in the backside counts as "held at home",** as the spec says. The split by zone and by time is shown, because many of these
  carriers are runners on their way.
- **"Lying elsewhere" is its own row** (23 losses, on the push side or in the labelled stand area beyond 1,500 units). The spec's four places
  did not cover it.
- **"Their first boost stopped"** is read as our flag in before 120 s from their capture (`BOOST_EVERY`). It is therefore the 120 s figure.

## Questions for Fable Analysis 18 (GvG words)

1. **Which flags count as a back-up flag for F2?**
   - A flag carried in the backside when the stand falls is often a runner on the way, not a flag kept ready.
   - The way this reads: a flag at home taken up 30 s or more before the loss and still at home. That gives 206 losses held and 257 lying.
   - The other way: every flag at home, as here.
2. **Is "in hands, within the stand's range" outside F2?** It is the stand fight itself: our runner at the stand caps straight back. This
   reading kept it apart.
3. **Is a flag left by the stand that the other team then holds the stand over a cost?** In 7 of the 28 cases no flag got in again.
   - The 28 are too few, and no wider count of flags by the stand exists in these matches.
   - Should the next step look at what became of those flags: returned, or left lying until the match ended?

## H47b: out of his monks' reach, counted narrower (C26)

Opus Builder C26, for Fable Analysis through the co-ordinator. Built to `fa18-spec-h47b-h48.md`, Job A.
- Read only, on batch 18's 1,007 counted matches; all 1,007 read with no extraction error.
- Nothing fitted, nothing on GitHub, no sealed field read, no report wording, no repository edit.
- The tests, ranges, no-information checks and verdicts are C23's, copied from `c23_h47.py` and not rebuilt.

## Files (all in `hypotheses-kit/`)

| file | what |
|---|---|
| `c26_ex.py` → `c26_out/` | C23's extraction cut to what Job A reads, with three bits added a player-second: in their reach, side, how far his nearest monk is. 370 s on six workers. Its main-fight and S1 bits agree with `c23_out` on every second of the two matches compared. |
| `c26_h47b.py` → `results/c26_h47b.txt` | The count, tests 1 to 4, the two-halves check, the kills check and the ten stretches. |

**Definitions:**
- **S1** is C23's "S1 held 3 s": no other backline monk of his alive within cast range (1,250) at t, t-1 and t-2, all three in the main fight.
- The cells are Fable Analysis 18's, fixed before the run:
  - **In their reach:** two or more of their living damage dealers within their own range of him. This is C23's S2 rule without its morale part.
  - **His job:** `common.line`, so frontline, midline or backline monk.
  - **Side:** "in front" when he is nearer the centre (the mean position) of the other team's living players in his fight than his nearest living backline monk is. Otherwise "behind or beside".
  - **How far:** the distance to his nearest monk: 1,250 to 1,500; 1,500 to 2,000; over 2,000.

**Choices of Claude** (to be overruled):
- **Tests 1 and 2: what S1 is compared against.** S1 in a cell is set against the same team-match's seconds in the same cell (job, reach and side) with a monk of his in reach.
  - For a distance band, the comparison is the same job's seconds with a monk in reach.
- **Test 3:** the pool is 455 team-matches with 60 s or more of level time (C23's). The label is above the pool's middle share, or above 0 where the middle is 0.
- **Side and the reach bits are read at the second itself;** S1's three seconds are read as C23 read them.
- **Not run:** the 5 s lag check C23 ran beside test 1. C23's S1 kept its verdicts under it.

## The answer in short

1. **By the second (tests 1 and 2), S1 kills in every cell, but it is a different danger in their reach and out of it.**
   - **In their reach,** being out of his monks' reach is deadly whatever his job or side:
     - deaths x5.5 to x8.7 against the same cell with a monk in reach (+0.37 to +0.68 a player-minute);
     - attempts begun on him x2.3 to x3.3;
     - all hold.
   - **Out of their reach,** the ratios are large (deaths x3 to x22) but the absolute rates are a tenth as big: +0.004 to +0.074 deaths a minute.
     - These mostly "lean": their no-information range sits near the value.
     - The backline monk behind or beside his monks, out of their reach, shows no difference in attempts.
   - **Distance matters:** deaths x2.8 at 1,250 to 1,500, x3.3 at 1,500 to 2,000 and x4.3 over 2,000 (all jobs, all hold).
2. **While the game is level (test 3), no cell carries his line.**
   - No cell shows teams with more of that time dying more while level.
   - **Two cells show no difference:**
     - any job, in their reach, in front: +0.03 (-0.03 to +0.07);
     - midline, in their reach, in front: +0.01.
   - **Every other cell goes the other way:** more such time, fewer deaths while level. In 17 of the 29 cells that holds by the rule (-0.08 to -0.21 a minute).
   - Inside one guild (test 4) the picture is the same: nothing above 0, many cells leaning or holding below it.
3. **The frontline pressing check (spec item 4) does not support "a team pressing".**
   - Teams with more frontline time out of monks' reach in their reach and in front kill fewer while level: -0.14 a minute (-0.23 to -0.07), holds.
   - The same holds for the backline monk's in-front cell: -0.15.
   - The frontline out-of-their-reach in-front cell shows no difference (-0.06).
4. **Guilds differ beyond chance in most of the narrow cells, though not in S1 as a whole.**
   - S1 as a whole: +0.21, inside the no-information range of ±0.32.
   - Examples of narrow cells:
     - frontline in their reach in front +0.83;
     - frontline out of their reach behind or beside +0.72;
     - any job out of their reach behind or beside +0.72;
     - midline and backline monk behind or beside +0.57 to +0.65.
   - So these are team habits. They are habits that go with fewer deaths while level, not more.

**Wrong would be** (the spec's words): "no cell where out of reach is a team's habit that goes with more deaths while level". **That is what the data show.**
- Counted on these cells, being out of his monks' reach kills the player by the second (heavily when he is in their reach).
- But no cell of it marks a team that dies more while the game is level. Most cells mark teams that die less.
- His line, as a habit that costs the team, is not borne out in any of the cells Fable Analysis fixed.

## 1. Count

Player-seconds at the main fight (90 s or more left; 7.85 M in all) with another backline monk of his alive:

| job | their reach | side | all seconds | a monk of his in reach | S1 | S1's share of the cell |
|---|---|---|---|---|---|---|
| frontline | in | in front | 696,696 | 659,339 | 20,724 | 3.0% |
| frontline | in | behind or beside | 257,364 | 242,509 | 9,128 | 3.5% |
| frontline | out | in front | 327,596 | 283,267 | 28,162 | 8.6% |
| frontline | out | behind or beside | 332,406 | 237,817 | 60,931 | 18.3% |
| midline | in | in front | 993,323 | 960,254 | 23,087 | 2.3% |
| midline | in | behind or beside | 554,172 | 538,845 | 9,820 | 1.8% |
| midline | out | in front | 743,815 | 639,677 | 80,286 | 10.8% |
| midline | out | behind or beside | 874,712 | 707,344 | 106,685 | 12.2% |
| backline monk | in | in front | 843,017 | 801,545 | 30,786 | 3.7% |
| backline monk | in | behind or beside | 658,447 | 638,432 | 13,277 | 2.0% |
| backline monk | out | in front | 659,633 | 519,151 | 117,057 | 17.7% |
| backline monk | out | behind or beside | 865,593 | 736,535 | 85,929 | 9.9% |

- **No other backline monk alive (S1n),** kept apart: frontline 3,268, midline 11,964, backline monk 32,584 player-seconds.
- **S1 by distance to his nearest monk:**

| job | 1,250 to 1,500 | 1,500 to 2,000 | over 2,000 |
|---|---|---|---|
| frontline | 34,427 | 45,144 | 39,374 |
| midline | 39,327 | 61,678 | 118,873 |
| backline monk | 34,874 | 56,407 | 155,768 |

- **About four-fifths of all S1 time is out of their reach.** In their reach, S1 is 2 to 4% of a cell.
- **A backline monk "out of reach" is often far off** (over 2,000 in 63% of his S1). That is a monk away from the other monks, for example one gone to a split or the flag stand in the main fight's group.
- **The share of a team-match's level time in each cell** (455 team-matches with 60 s or more level; 20th / 40th / middle / 60th / 80th):
  - S1 as a whole: 1.6 / 3.1 / 4.6 / 6.2 / 12.4%.
  - Any job, in their reach, in front: 0.0 / 0.2 / 0.3 / 0.5 / 1.1%.
  - Any job, in their reach, behind or beside: 0.0 / 0.0 / 0.1 / 0.2 / 0.6%.
  - Any job, out of their reach, in front: 0.0 / 0.2 / 0.5 / 1.1 / 4.4%.
  - Any job, out of their reach, behind or beside: 0.6 / 1.7 / 2.2 / 2.9 / 5.6%.
  - Most job cells have a middle of 0 while level (frontline and midline in their reach: 0 up to the 60th). Their test 3 labels are "any time in it" against "none".
  - Every cell's fifths are in `results/c26_h47b.txt`.

## 2. Tests 1 and 2: attempts begun on him and his deaths per player-minute, S1 against the same cell with a monk in reach, the same team-match

Held = the in-state rate less the same team-match's out rate, weighted by in-state minutes; ratio = in-state events over those expected at the out rate.

| cell | minutes S1 / monk in reach (matches) | attempts: held, ratio, verdict | deaths: held (90%), ratio, verdict |
|---|---|---|---|
| S1 as a whole | 9,755 / 115,822 (1,003) | +0.057, x1.47, holds | +0.108 (+0.101 to +0.117), x3.68, holds |
| any job, in reach, in front | 1,241 / 39,088 (983) | +0.49, x2.52, holds | +0.62 (+0.57 to +0.69), x6.22, holds |
| any job, in reach, behind / beside | 537 / 21,995 (897) | +0.48, x3.07, holds | +0.44, x6.65, holds |
| any job, out of reach, in front | 3,750 / 23,188 (951) | +0.028, x2.95, holds | +0.025, x8.97, leans |
| any job, out of reach, behind / beside | 4,226 / 27,914 (996) | +0.026, x2.66, holds | +0.026, x5.54, leans |
| frontline, in reach, in front | 344 / 9,849 (862) | +0.42, x2.56, holds | +0.54, x6.30, holds |
| frontline, in reach, behind / beside | 152 / 3,456 (724) | +0.39, x3.31, holds | +0.37, x5.54, holds |
| frontline, out of reach, in front | 468 / 4,336 (777) | +0.056, x4.44, holds | +0.074, x9.37, holds |
| frontline, out of reach, behind / beside | 1,015 / 3,877 (874) | +0.051, x4.87, holds | +0.040, x3.43, holds |
| midline, in reach, in front | 383 / 11,649 (793) | +0.44, x2.28, holds | +0.68, x5.75, holds |
| midline, in reach, behind / beside | 164 / 6,573 (702) | +0.62, x2.99, holds | +0.58, x5.80, holds |
| midline, out of reach, in front | 1,331 / 9,278 (829) | +0.030, x3.12, holds | +0.031, x17.9, leans |
| midline, out of reach, behind / beside | 1,778 / 11,585 (979) | +0.030, x2.38, holds | +0.031, x5.44, leans |
| backline monk, in reach, in front | 501 / 10,914 (858) | +0.58, x2.69, holds | +0.67, x8.69, holds |
| backline monk, in reach, behind / beside | 221 / 7,622 (684) | +0.47, x3.33, holds | +0.38, x8.17, holds |
| backline monk, out of reach, in front | 1,935 / 7,700 (841) | +0.025, x3.92, leans | +0.012, x21.6, holds |
| backline monk, out of reach, behind / beside | 1,432 / 11,744 (935) | +0.005, x1.46, no difference | +0.004, x3.10, leans |

**Distance** (S1 at that distance against the same job with a monk in reach):

| | attempts held, ratio | deaths held, ratio |
|---|---|---|
| any job, 1,250 to 1,500 | +0.043, x1.30 | +0.084, x2.83 |
| any job, 1,500 to 2,000 | +0.056, x1.41 | +0.099, x3.27 |
| any job, over 2,000 | +0.062, x1.58 | +0.121, x4.31 |
| frontline, over 2,000 | +0.066, x1.43 | +0.198, x3.91 |
| backline monk, over 2,000 | +0.082, x1.93 | +0.112, x6.29 |

- All hold, but one: the midline at 1,250 to 1,500 shows no difference in attempts.
- Raw rates are in `results/c26_h47b.txt`.

**What this says in GvG terms:**
- A player cut off from his monks while two of their damage dealers can hit him dies six to nine times as often as the same player, in the same match, with a monk on him.
- Cut off but out of their reach, he is rarely attacked (0.04 attempts a minute against 0.2 to 0.9 in their reach). When he is, he usually dies.

## 3. Test 3: the share of level time in the cell against own deaths a minute while level

Held on the strength gap in fifths and the hall; the label shuffled inside them 200 times.

| cell | above / below (matches) | cut | deaths a minute above / below | held (90%) | verdict |
|---|---|---|---|---|---|
| S1 as a whole | 227 / 228 (145 / 149) | 4.6% | 0.144 / 0.210 | -0.101 (-0.204 to +0.002) | leans, the other way |
| any job, in reach, in front | 227 / 228 | 0.3% | 0.185 / 0.161 | **+0.028 (-0.034 to +0.065)** | no difference |
| any job, in reach, behind / beside | 227 / 228 | 0.1% | 0.158 / 0.195 | -0.049 | no difference |
| any job, out of reach, in front | 227 / 228 | 0.5% | 0.133 / 0.223 | -0.096 (-0.202 to -0.018) | holds, the other way |
| any job, out of reach, behind / beside | 227 / 228 | 2.2% | 0.133 / 0.223 | -0.140 (-0.239 to -0.048) | holds, the other way |
| frontline, in reach, in front | 216 / 239 | any | 0.155 / 0.196 | -0.052 | no difference |
| frontline, in reach, behind / beside | 165 / 290 | any | 0.133 / 0.207 | -0.122 | holds, the other way |
| frontline, out of reach, in front | 212 / 243 | any | 0.122 / 0.241 | -0.102 | holds, the other way |
| frontline, out of reach, behind / beside | 227 / 228 | 0.4% | 0.134 / 0.223 | -0.132 | holds, the other way |
| midline, in reach, in front | 141 / 314 | any | 0.192 / 0.163 | **+0.013 (-0.054 to +0.078)** | no difference |
| midline, in reach, behind / beside | 131 / 324 | any | 0.157 / 0.184 | -0.075 | leans, the other way |
| midline, out of reach, in front | 196 / 259 | any | 0.140 / 0.212 | -0.112 | holds, the other way |
| midline, out of reach, behind / beside | 227 / 228 | 0.7% | 0.142 / 0.213 | -0.207 | holds, the other way |
| backline monk, in reach, in front | 190 / 265 | any | 0.140 / 0.210 | -0.096 | holds, the other way |
| backline monk, in reach, behind / beside | 143 / 312 | any | 0.160 / 0.183 | -0.039 | no difference |
| backline monk, out of reach, in front | 227 / 228 | 0.1% | 0.127 / 0.236 | -0.151 | holds, the other way |
| backline monk, out of reach, behind / beside | 227 / 228 | 0.5% | 0.152 / 0.200 | -0.077 | no difference |

- **The distance bands give the same:**
  - any job: -0.11 (holds), -0.10 (leans), -0.15 (holds);
  - by job: 6 of 9 hold the other way, 3 show no difference.
- **Raw, by fifth of the share,** for the two cells nearest his line:
  - any job, in reach, in front: 0.235, 0.128, 0.162, 0.178, 0.194 deaths a minute. No order.
  - any job, out of reach, behind or beside: 0.275, 0.206, 0.171, 0.136, 0.120. Falling.
- **In every cell the bottom fifth (no S1 time at all while level) dies most.** C23's S1 showed the same (0.30 in its bottom fifth).

**Kills a minute while level** (spec item 4: a frontline deep on their backline may be a team pressing):

| cell | kills above / below | held (90%) | verdict |
|---|---|---|---|
| frontline, in reach, in front | 0.221 / 0.362 | -0.144 (-0.226 to -0.068) | holds: teams with more of it kill fewer |
| frontline, out of reach, in front | 0.232 / 0.353 | -0.060 | no difference |
| midline, in reach, in front | 0.290 / 0.280 | -0.033 | no difference |
| midline, out of reach, in front | 0.270 / 0.299 | -0.073 | no difference |
| backline monk, in reach, in front | 0.230 / 0.342 | -0.147 | holds, fewer |
| backline monk, out of reach, in front | 0.249 / 0.331 | -0.060 | no difference |
| any job, in reach, in front | 0.260 / 0.310 | -0.088 | leans, fewer |

- Teams whose frontline stands cut off in front in their reach do not kill more while level; they kill fewer.
- Their deaths show no difference (-0.05). The cell is not "a team pressing" in these data.

## 4. Test 4: inside one guild

20 guilds, 382 team-matches. Each guild's level games above its own middle share against below; held on the guild and the opponent's strength.
- **No cell is above 0 with a verdict.** The two nearest:
  - any job, in reach, in front: +0.003, no difference;
  - frontline, in reach, in front: -0.010, no difference.
- **Holds the other way:**
  - any job out of reach (in front -0.072; behind or beside -0.077);
  - frontline in reach behind or beside -0.071;
  - midline out of reach behind or beside -0.098;
  - backline monk in reach in front -0.091;
  - midline at 1,250 to 1,500 -0.122.
- **Most other cells lean the other way or show no difference.** The full table is in `results/c26_h47b.txt`.

## 5. Do guilds differ beyond chance (C23's two-halves check)

39 guilds with eight or more team-matches; the correlation of a guild's share between its two halves of matches, against guild labels shuffled 200 times.

| cell | correlation | no information (90%) |
|---|---|---|
| S1 as a whole | +0.21 | -0.32 to +0.32 |
| any job, in reach, in front | +0.49 | -0.26 to +0.38 |
| any job, in reach, behind / beside | +0.59 | -0.32 to +0.36 |
| any job, out of reach, in front | +0.24 | -0.27 to +0.31 |
| any job, out of reach, behind / beside | +0.72 | -0.33 to +0.33 |
| frontline, in reach, in front | **+0.83** | -0.24 to +0.35 |
| frontline, out of reach, behind / beside | +0.72 | -0.34 to +0.34 |
| midline, out of reach, behind / beside | +0.65 | -0.34 to +0.35 |
| backline monk, in reach, behind / beside | +0.65 | -0.28 to +0.36 |
| backline monk, out of reach, in front | +0.43 | -0.32 to +0.31 |
| backline monk, out of reach, behind / beside | +0.57 | -0.29 to +0.36 |
| midline, in reach, in front | +0.11 | -0.22 to +0.40 |
| midline, out of reach, in front | +0.09 | -0.21 to +0.36 |

- **Beyond chance:**
  - 11 of the 16 reach and side cells (the any-job and job rows). Not beyond chance: any job out of reach in front; frontline out of reach in front; midline in front, in or out of reach; backline monk in reach in front.
  - 9 of the 12 distance cells. Not beyond chance: any job and midline over 2,000; backline monk at 1,250 to 1,500.
- **The cells with one or two guilds far out** (any job out of reach in front, guild means up to 26.5%) do not repeat. A few guilds' monks often stand apart there.

## 6. Ten stretches a cell at random (main fight, S1)

**In their reach, in front** (20,428 stretch starts):
- [1729daac 2:37](https://gvg.report/report/1729daac-175f-50db-a0ee-ea543f3a22e0#map): Crew Warrior, 1 s, nearest monk 1,250 to 1,500.
- [63227475 16:40](https://gvg.report/report/63227475-cb33-502a-a39b-c255a58a061a#map): Fun Elementalist, 4 s, over 2,000.
- [862d6629 21:45](https://gvg.report/report/862d6629-38f3-5359-a885-0285354ce534#map): Men Warrior, 1 s, 1,500 to 2,000.
- [885d6a9e 5:40](https://gvg.report/report/885d6a9e-8df5-5a7a-a5ca-1cdb0de0c1ca#map): push Monk (backline), 3 s, over 2,000.
- [96d2bc24 10:15](https://gvg.report/report/96d2bc24-6df5-50df-a92b-1824b2470b19#map): Rudi Warrior, 3 s, 1,500 to 2,000.
- [a8ba43a8 3:21](https://gvg.report/report/a8ba43a8-7703-5131-a6ce-9e274fbd3ac4#map): 옷옷옷옷 Mesmer, 1 s, over 2,000.
- [b8618e3f 18:24](https://gvg.report/report/b8618e3f-eccf-55ed-a38b-a261217584ba#map): True Mesmer, 3 s, 1,500 to 2,000.
- [ce2082b0 6:58](https://gvg.report/report/ce2082b0-caf2-5e98-a926-152b64dd624d#map): Apes Warrior, 4 s, 1,500 to 2,000; died at 7:05.
- [e0b7d8e2 16:03](https://gvg.report/report/e0b7d8e2-171b-535e-a4e9-b873121ab593#map): BcS Monk (backline), 1 s, 1,250 to 1,500.
- [e9bbb5bf 4:57](https://gvg.report/report/e9bbb5bf-e3f6-5d36-a168-fec153561605#map): chic Dervish, 2 s, 1,500 to 2,000; died at 4:58.

**Out of their reach, behind or beside** (59,580 stretch starts):
- [00410f95 0:46](https://gvg.report/report/00410f95-20a4-5dfe-a0f4-76e9df4b138f#map): True Mesmer, 4 s, 1,500 to 2,000.
- [06acd6d9 2:38](https://gvg.report/report/06acd6d9-af4f-5039-a106-ab545218e441#map): Team Mesmer, 5 s, over 2,000.
- [0de214b5 20:17](https://gvg.report/report/0de214b5-0692-58f6-a9c2-38b5c2048e81#map): Book Mesmer, 4 s, over 2,000.
- [1babf0a8 20:17](https://gvg.report/report/1babf0a8-5703-5e0b-a35b-21c0a612549c#map): MBP Warrior, 13 s, 1,250 to 1,500.
- [42e5914e 0:38](https://gvg.report/report/42e5914e-060c-561c-acae-3e51c34b003a#map): Crew Monk (backline), 6 s, 1,500 to 2,000.
- [6c735341 6:49](https://gvg.report/report/6c735341-b959-5a14-ace0-2dba21615bec#map): MBP Monk (backline), 7 s, 1,500 to 2,000.
- [7441bcdd 17:25](https://gvg.report/report/7441bcdd-f11f-5970-a760-a3bf6ba319fe#map): cope Dervish, 10 s, 1,500 to 2,000.
- [a8ced6ed 0:33](https://gvg.report/report/a8ced6ed-aa26-5073-a65d-59211f3c726b#map): BcS Mesmer, 2 s, 1,500 to 2,000.
- [bb669b6f 0:30](https://gvg.report/report/bb669b6f-5c52-589e-a4ed-1c621556c9a4#map): RACK Warrior, 2 s, 1,500 to 2,000.
- [da64d00e 17:57](https://gvg.report/report/da64d00e-8f6d-561c-a5b5-f3ad6c3f6c5c#map): True Monk (backline), 17 s, over 2,000.

- A stretch here ends when the cell changes, so a 1 s stretch is often S1 going on while he crosses from one cell to another.
- **Four of the ten out-of-reach stretches are in the first minute** (0:30 to 0:46): the opening walk, with the main fight already counted.

## 7. Where selection limits it

- **Test 3 compares teams, not choices.**
  - A team that stays in its monks' reach while level may be a team being pushed together onto its monks.
  - A team spread out may be a team with room.
  - Nothing here holds who controls the fight. Only the strength gap and the hall are held, and inside one guild, the opponent's strength.
- **The share of S1 time grows with time in the main fight at eight alive.**
  - A team that dies early has fewer level seconds and so less time to gather S1 in.
  - The share takes that out, but not the fight's shape.
- **Side is read on the centre of their players in the fight,** not on their backline. "In front" is nearer their group than his own monk, not "on their monks".
- **"In their reach" reads two damage dealers within their own range** (bow, 250 melee, 1,250 cast), at the second.
  - What they were doing is not read: casting on him or not, hindered, chasing.
- **Not held:**
  - the build match-up;
  - who was ahead before the level stretch;
  - the fight's length;
  - each team's style (a split-heavy team has less main-fight time).
  - I make no guess at what holding these would show.

## For Fable Analysis

- **Technical:** nothing is left open.
- **One question that needs a GvG reading, not a technical choice:**
  - In every cell, the teams with no S1 time at all while level die most (bottom fifth 0.21 to 0.33 a minute against 0.10 to 0.15 in the top fifth).
  - Is a team that never lets anyone leave its monks' reach while level a team pinned on its monks (being pressed)?
  - If so, would Fable want a reading of "pinned" (the whole team inside a small area, their side in their reach) to hold in test 3?
  - I did not build it.

## H48: offence hindered, counted on time (C26)

Opus Builder C26, for Fable Analysis through the co-ordinator. Built to `fa18-spec-h47b-h48.md`, Job B.
- Read only, on batch 18's 1,007 counted matches; all 1,007 read with no extraction error.
- Nothing fitted, nothing on GitHub, no sealed field read, no report wording, no repository edit.
- C21's definitions are used unchanged: damage dealers, in range, the hindrance kinds and "removal used". C23's tests and verdicts are used unchanged.

**His lines:**
- K12: a team that can't kill is stopped by the enemy's defence, by shutdown of its spikers (interrupts, knock-downs, Blind, enchantment removal) or by spread damage.
- K13: Blind and enchantment removal stop a kill when the team does not defend its offence (defensive interrupts, condition removal on its damage dealers).

## Files (all in `hypotheses-kit/`)

| file | what |
|---|---|
| `c26b_ex.py` → `c26b_out/` | Adds what C21 did not store: each damage dealer in range of a living enemy a second; every big hit (60 or more on an enemy player); removal casts with no target. 153 s on six workers. |
| `c26_h48.py` → `results/c26_h48.txt` | The count, tests 1 to 6 and the ten stretches. `C26_INTR=1` or `3` gives `results/c26_h48_intr1.txt` and `_intr3.txt`, the interrupt-length checks. |
| `c26b_r707.py` → `results/c26_r707.txt` | R-707: 20 hindered and 20 free seconds against the raw record. |
| `c26_rmiss.py` | How much "removal used on him" could miss. |

**Definitions:**
- **The unit:** a damage dealer's second at the main fight while he is within range of a living enemy, 90 s or more left.
  - Damage dealer (R-1036): not a healer, Ritualists out.
  - Main fight: C23's rule; carrying the flag is left out.
  - In range: frontline 300, others 1,250.
- **Hindered:** C21's kinds:
  - Blind; Weakness;
  - a hex from C21's list (one that triggers on attacking, casting or using a skill);
  - snared (Crippled or a slowing hex);
  - Dazed (not counted for frontline);
  - knocked down, counted 2 s;
  - interrupted (below).
- **The interrupt as a state** (proposed to the co-ordinator before the run and accepted by it; see "Decided by Claude" below):
  - An interrupt landed on him at t hinders him from t to t+2 s: the lost cast, the aftercast and the step to his next cast, the same length as a knock-down.
  - Checks at 1 s and 3 s are beside. The 3 s check is C21's own "landed in the 3 s before".
  - The interrupted skill's recharge, and the extra disabling some interrupts cause, are not read.
- **R:** for each Blind, Weakness, hex and snare landed on a damage dealer while he is a unit: the seconds until the record says it ended, and whether a removal cast by his team on him (himself included) fell while it lasted (C21's "used").
- **D:** interrupts the team landed on the players who put those hindrances on its damage dealers, per main-fight minute.
- **Level (test 2):** steady price 40 to 60, eight alive on each side, the team at the main fight.
  - The pool: team-matches with 60 s or more of it and 60 or more damage-dealer seconds in range in it: 417 team-matches.

**Choices of Claude** (to be overruled):
- **Which seconds a hindrance covers:** an interval hinders a second if it overlaps it.
- **Test 1, when the state is read:**
  - a big hit is read on the state of its own second;
  - an attempt he joins is read on the state of the attempt's first big hit (his role among `execution.attempts`' attackers).
- **Test 2's held cells:**
  - for "all kinds", the other team's count of hindering skills is held in thirds of its total. Nearly every team carries 2 or more interrupts and knock-downs, so 0 / 1 / 2+ would hold nothing.
  - for one kind, the count of that kind (0 / 1 / 2 or more).
  - the team's own share of damage-dealer time in range while level, in thirds.
- **R per team-match:** the mean seconds until ended, for team-matches with 5 or more such hindrances (the whole match, not level time alone: level time holds too few).
- **D:** counts any interrupt landed on those players, not only one that interrupted the hindering skill itself.
- **H's kinds overlap:** a second hindered by two kinds counts once in "all", and once under each kind.

## Decided by Claude (accepted by the co-ordinator; for Fable Analysis to overrule at the batch read)

- **How an interrupt is dated as a state:** an interrupt landed on him at t hinders him from t to t+2 s. That is the lost cast, the aftercast and the step to his next cast, the same length as C21's knock-down.
  - t to t+1 s and t to t+3 s are run beside it. The 3 s check is C21's own "landed in the 3 s before". Their results are in section 2.
  - **Left out, and listed:** the interrupted skill's recharge, and the extra disabling some interrupts cause ("disables" skills). Neither can be read reliably from the record.
  - If Fable Analysis rules otherwise, tests 2 to 6 rerun in about 20 minutes.
- **The other choices** are listed under "Choices of Claude" above.

## The answer in short

1. **By the second (test 1), a hindered damage dealer in range does less. Every kind holds.**
   - Big hits a minute, hindered against free, the same team-match:
     - knocked down x0.20;
     - Blind x0.36;
     - Weakness x0.39;
     - interrupted x0.46;
     - Dazed x0.47;
     - hexed x0.69;
     - snared x0.73;
     - all kinds x0.59 (-1.48 a minute, from 3.43).
   - Attempts he joins: knocked down x0.30, Dazed x0.52, Blind x0.56, all kinds x0.73.
   - The shifted-seconds check puts some of this on the moments themselves: with the state shifted at random inside the same in-range stretch, "all kinds" still shows -0.49 to -0.56 big hits a minute.
   - The real value is about three times that, and so beyond it.
2. **While level (test 2), teams hindered more do not make fewer attempts or kills.** Strength gap, hall, the other team's hindering skills and time in range held.
   - All kinds:
     - attempts -0.32 a minute (-0.69 to +0.02), leans;
     - attempts with two big hits inside 0.5 s -0.16, no difference;
     - kills -0.04, no difference;
     - own deaths +0.02, no difference.
   - With the hall not held (twice as many team-matches compared), every one shows no difference. Attempts -0.10, kills 0.00.
   - **By kind, one holds:** teams more snared die more while level, +0.08 a minute (+0.01 to +0.13). Inside one guild the same holds (+0.06).
   - Interrupted, knocked down, hexed, Blind and Weakness show no difference in kills or attempts.
   - Blind is too rare in a team's level time to test: 34 team-matches have any, and only 6 sit in cells holding both labels.
3. **R and D (test 3): faster removal, more removal used and more defensive interrupts change nothing measurable.**
   - R faster: kills +0.02, attempts -0.01, own deaths +0.08 (leans the wrong way).
   - Removal used on him more often: kills -0.04, no difference.
   - D, more defensive interrupts: kills -0.04, no difference; attempts with two quick hits -0.21 (leans the wrong way).
4. **Inside one guild (test 4), H shows no difference in kills.**
   - Its games with more Weakness show fewer attempts (-0.38 a minute, holds) and fewer two-hit attempts (-0.23, holds).
   - Its games with more interrupts on its damage dealers show more attempts (+0.36, holds) and more two-hit attempts (+0.17, holds).
   - Kills show no difference for any kind.
5. **Guilds differ beyond chance in H, R and D (test 5):**
   - H all +0.59;
   - interrupted +0.72;
   - knocked down +0.64;
   - hexed +0.55;
   - removal used on him +0.68;
   - D +0.63.
   - Weakness alone does not repeat (+0.07).
   - The skills guilds face are part of what repeats: a guild meets the same builds often.

**Wrong would be** (the spec's words): "with their hindrance skills and time in range held, teams hindered less make no more attempts or kills while level, and faster removal changes nothing". **That is what the data show.**
- The hindrances work on the player at the second. Hindered damage dealers land 40% fewer big hits.
- But a team hindered more over its level time does not make fewer kill attempts or kills, with the other team's hindering skills and its time in range held.
- Faster removal and more defensive interrupts go with no change in kills.
- One kind is the exception: snared teams die more while level. That is a hindrance on the team's footing, not on its offence.

## 1. Count

- **Damage-dealer seconds at the main fight in range of an enemy:** 3,585,822 (996 h).
- **Team-matches with 60 s or more of level time** (eight alive each side): 424. With 60 or more damage-dealer seconds in range in it: 417.
  - C23's 455 used own eight alive only; here both sides are at eight, as the spec asks.
- **H**, the share of those seconds hindered: pooled; the team-match's share (20th / 40th / middle / 60th / 80th, team-matches with 300 s or more); and the level pool's share of level seconds:

| kind | pooled | team-match | level pool |
|---|---|---|---|
| all | 10.3% | 4.4 / 6.8 / 8.2 / 9.9 / 15.1% | 3.1 / 5.7 / 7.2 / 9.6 / 15.9% |
| Blind | 0.5% | 0 / 0 / 0 / 0 / 0% | 0 throughout |
| Weakness | 0.9% | 0 / 0 / 0 / 0 / 0.4% | 0 throughout |
| hex | 2.9% | 0 / 0 / 0 / 0 / 4.8% | 0 / 0 / 0 / 0 / 5.5% |
| snare | 3.6% | 0.2 / 1.6 / 2.5 / 3.5 / 6.4% | 0 / 0.5 / 1.5 / 2.7 / 5.9% |
| Dazed | 0.2% | 0 throughout | 0 throughout |
| knocked down | 1.6% | 0.2 / 1.0 / 1.4 / 1.7 / 2.8% | 0 / 0.8 / 1.2 / 1.6 / 2.8% |
| interrupted (2 s) | 1.8% | 0.6 / 1.1 / 1.4 / 1.8 / 2.8% | 0.3 / 1.0 / 1.3 / 1.7 / 2.9% |

- **A team's share of its damage dealers' main-fight time in range while level:** 66 / 79 / 84 / 87 / 92%.
- **R:** Blind, Weakness, hexes and snares on a damage dealer in range.

| kind | count | seconds until ended (20th / 40th / middle / 60th / 80th) | removal by his team cast on him while it lasted |
|---|---|---|---|
| Blind | 4,063 | 1.8 / 3.0 / 3.8 / 4.3 / 6.1 | 48% |
| Weakness | 3,708 | 1.9 / 3.9 / 5.8 / 8.3 / 15.0 | 61% |
| hex | 12,332 | 2.7 / 5.7 / 7.0 / 10.9 / 16.0 | 48% |
| snare | 18,913 | 2.2 / 4.4 / 5.3 / 6.9 / 12.0 | 48% |

- **R per team-match:** mean seconds until ended 4.8 / 6.2 / 7.0 / 7.8 / 9.9 s.
- **Instant removal R could miss:**
  - No removal cast in the record lacks a target (0 of 243,604).
  - Area or party removal sits in the record as a cast on the caster himself: 29,679 such self-targeted casts.
  - Of the 37,196 hindrances on damage dealers with no removal cast on them while they lasted, 433 (1.2%) ended within 0.5 s of a team mate's self-targeted removal. Most of those were Blessed Light and Life Sheath on the monk himself.
  - So the miss is at most about 1% of hindrances.
- **D:** 0.0 / 0.1 / 0.2 / 0.4 / 1.0 a main-fight minute.
- **The other team's skills causing each hindrance** (share of team-matches with 0 / 1 / 2 or more on its bars):
  - Blind 86 / 9 / 5%;
  - Weakness 31 / 57 / 12%;
  - hex 54 / 29 / 18%;
  - snare 6 / 20 / 75%;
  - Dazed 71 / 22 / 7%;
  - knock-down 15 / 11 / 74%;
  - interrupt 4 / 4 / 92%.

## 2. Test 1: by the second, hindered in range against free in range, the same team-match

Held = the hindered rate less the same team-match's free rate, weighted by hindered minutes. No information: the state shifted at random inside the same in-range stretch, 200 times.

| kind | minutes hindered / free (matches) | big hits a minute: raw, held (90%), ratio, no information | attempts joined: raw, held, ratio, no information | verdicts |
|---|---|---|---|---|
| all | 6,181 / 53,481 (1,003) | 2.11 / 3.43, -1.48 (-1.55 to -1.41), x0.59, -0.56 to -0.49 | 0.88 / 1.14, -0.32, x0.73, -0.12 to -0.07 | holds, holds |
| Blind | 325 / 5,900 (227) | 1.37 / 3.68, -2.43, x0.36, -1.00 to -0.70 | 0.70 / 1.25, -0.55, x0.56 | holds, holds |
| Weakness | 545 / 14,306 (461) | 1.41 / 3.54, -2.17, x0.39, -1.12 to -0.94 | 0.94 / 1.01, -0.22, x0.81 | holds, holds |
| hex | 1,712 / 18,414 (497) | 2.68 / 3.56, -1.18, x0.69 | 0.99 / 1.16, -0.27, x0.79 | holds, holds |
| snare | 2,170 / 46,472 (962) | 2.61 / 3.47, -0.99, x0.73 | 0.96 / 1.17, -0.25, x0.80 | holds, holds |
| Dazed | 103 / 12,293 (296) | 1.49 / 3.31, -1.65, x0.47 | 0.54 / 1.04, -0.51, x0.52 | holds, holds |
| knocked down | 980 / 46,563 (933) | 0.69 / 3.38, -2.71, x0.20 | 0.32 / 1.12, -0.75, x0.30 | holds, holds |
| interrupted (2 s) | 1,094 / 51,710 (982) | 1.54 / 3.41, -1.85, x0.46 | 0.97 / 1.13, -0.30, x0.76 | holds, holds |

**Interrupt length checks** (big hits, attempts joined):
- 1 s: interrupted is 1.2% of the seconds; big hits x0.31 (-2.32), attempts joined x0.80. All kinds: big hits x0.58, attempts x0.73. All hold.
- 3 s: interrupted is 2.4% of the seconds; big hits x0.51 (-1.68), attempts joined x0.72. All kinds: big hits x0.59, attempts x0.73. All hold.
- The length changes the interrupted row's size, not its verdict. The all-kinds row barely moves.
- **Test 2 under the two lengths:**
  - All kinds: kills -0.02 (1 s) and -0.05 (3 s), both no difference. Attempts: -0.23 no difference (1 s), -0.39 leans (3 s).
  - Interrupted alone at 3 s: attempts +0.16 and two-hit attempts +0.14, both **hold the wrong way**. Teams interrupted more attack more while level; kills lean (+0.06).
  - At 1 s, interrupted alone shows no difference.
  - Inside one guild, interrupted gives attempts +0.31 to +0.34 (holds) at both lengths; kills show no difference at both.
  - Full tables: `results/c26_h48_intr1.txt`, `results/c26_h48_intr3.txt`.

**Reading it:**
- A Weakened damage dealer still joins attempts nearly as often (x0.81) but lands a third of the big hits: Weakness cuts the damage below 60 rather than stopping him.
- A Blinded one joins half as often.
- The shifted-seconds range lies well below 0 for Blind and Weakness. Those conditions land at moments when big hits are scarcer anyway (a target protected, a fight broken off).
- That part is not the hindrance. What lies beyond it is.

## 3. Test 2: the team's habit while level (H above against below the pool's middle)

Held: strength gap in fifths, the hall, the other team's hindering skills, the team's share of time in range. "Compared" = team-matches in cells that hold both labels.

| H | result | raw above / below | held (90%) | no information | compared | verdict |
|---|---|---|---|---|---|---|
| all | attempts | 1.017 / 1.066 | -0.32 (-0.69 to +0.02) | -0.29 to +0.17 | 201 | leans |
| all | attempts, 2+ hits in 0.5 s | 0.277 / 0.284 | -0.16 | -0.20 to +0.09 | 201 | no difference |
| all | kills | 0.199 / 0.189 | -0.04 (-0.13 to +0.01) | -0.10 to +0.04 | 201 | no difference |
| all | own deaths | 0.183 / 0.203 | +0.02 | -0.09 to +0.06 | 201 | no difference |
| all, hall not held | attempts / 2-hit attempts / kills / deaths | | -0.10 / -0.02 / +0.00 / -0.01 | | 398 | all no difference |
| Blind (any against none) | kills | 0.233 / 0.190 | -0.36 | | 6 | no difference (6 compared) |
| Weakness | attempts / 2-hit / kills / deaths | | -0.26 / -0.27 / -0.07 / +0.02 | | 134 | no difference / leans / no difference / no difference |
| hex (any against none) | attempts / 2-hit / kills / deaths | | +0.36 / +0.25 / +0.07 / -0.24 | | 53 | no difference ×3 / leans |
| snare | attempts / 2-hit / kills / **deaths** | | +0.15 / +0.14 / +0.01 / **+0.08 (+0.01 to +0.13)** | deaths: -0.11 to +0.04 | 252 | no difference / leans / no difference / **holds** |
| Dazed | all four | | -0.12 / -0.11 / +0.04 / +0.03 | | 50 | no difference |
| knocked down | all four | | +0.15 / -0.01 / +0.03 / -0.02 | | 258 | no difference |
| interrupted | attempts / 2-hit / kills / deaths | | +0.12 / +0.12 / +0.05 / -0.04 | | 320 | no difference / leans / no difference / no difference |

- **The hall makes the cells thin:** under half the pool is compared with it held. Left out, the "all kinds" verdicts stay no difference with twice the comparisons.
- **Raw rates:** interrupted teams make more attempts (1.21 against 0.88) and more two-hit attempts (0.38 against 0.19) while level.
  - Teams that attack more are interrupted more. Held, that falls to no difference.

## 4. Test 3: R and D

| measure | result | raw | held (90%) | compared | verdict |
|---|---|---|---|---|---|
| R faster (under 7.3 s) | attempts / 2-hit / kills / deaths | 1.06 / 1.03 ...; deaths 0.209 / 0.160 | -0.01 / -0.02 / +0.02 / +0.08 (-0.04 to +0.18) | 136 | no difference ×3; deaths leans the wrong way |
| removal used on him (above 50%) | attempts / 2-hit / kills / deaths | | +0.05 / -0.08 / -0.04 / -0.03 | 154 | no difference |
| D above (0.25 a minute) | attempts / **2-hit** / kills / deaths | 2-hit 0.228 / 0.331 | -0.27 / **-0.21 (-0.34 to +0.01)** / -0.04 / -0.01 | 225 | no difference / leans the wrong way / no difference / no difference |

- Without the hall, R and D show no difference on all four results.

## 5. Test 4: inside one guild (19 guilds, 344 team-matches; opponent's strength held)

- **All kinds:** no difference on all four (attempts -0.07, kills -0.02, deaths -0.02).
- **Weakness:** attempts -0.38 (-0.61 to -0.07), holds; two-hit attempts -0.23, holds; kills and deaths no difference.
- **Snare:** own deaths +0.06 (+0.01 to +0.14), holds.
- **Interrupted:** attempts +0.36 (+0.09 to +0.52), holds; two-hit attempts +0.17, holds; own deaths -0.07, leans; kills no difference.
- **Knocked down:** attempts +0.18 and kills +0.06, both lean.
- **Hex:** own deaths -0.09, leans.
- **Blind:** too few (21 matches with any).

## 6. Test 5: do guilds differ beyond chance

39 guilds for H, 35 for R and D, eight or more team-matches; halves alternate in date order.

| measure | correlation | no information (90%) | guild means |
|---|---|---|---|
| H all | +0.59 | -0.36 to +0.33 | 3.6 to 20.7% |
| Blind | +0.46 | -0.26 to +0.36 | 0 to 3.9% |
| Weakness | +0.07 | -0.30 to +0.29 | 0 to 4.4% |
| hex | +0.55 | -0.30 to +0.37 | 0 to 8.9% |
| snare | +0.50 | -0.38 to +0.35 | 0.7 to 7.6% |
| Dazed | +0.52 | -0.25 to +0.31 | 0 to 1.2% |
| knocked down | +0.64 | -0.30 to +0.30 | 0.8 to 3.4% |
| interrupted | +0.72 | -0.29 to +0.33 | 0.9 to 5.1% |
| R (s) | +0.45 | -0.37 to +0.29 | 5.4 to 10.2 s |
| removal used on him | +0.68 | -0.34 to +0.34 | 12 to 74% |
| D | +0.63 | -0.31 to +0.28 | 0.03 to 1.33 a minute |

- This check holds nothing: a guild's opponents' builds repeat too.

## 7. Test 6: R-1045's results per minute while level, H above against below (held as test 2)

| result | raw above / below | held (90%) | verdict |
|---|---|---|---|
| own deaths | 0.183 / 0.203 | +0.02 | no difference |
| kills | 0.199 / 0.189 | -0.04 | no difference |
| our flag in | 0.466 / 0.570 | -0.04 | no difference |
| their flag in | 0.486 / 0.551 | +0.00 | no difference |
| our boosts | 0.058 / 0.045 | +0.03 (-0.01 to +0.07) | leans |
| their boosts | 0.053 / 0.050 | +0.01 | no difference |
| their pit NPCs killed | 0.139 / 0.114 | -0.04 | no difference |
| our pit NPCs lost | 0.155 / 0.100 | -0.02 | no difference |

## 8. Checks

- **R-707** (`results/c26_r707.txt`): 20 hindered and 20 free stretch starts at random, read again from the raw record.
  - The checks: alive and in range on the raw track at the second; the raw effects, knock-downs and interrupts on him overlapping the second.
  - Hindered: 20 of 20 agree (hexes, Blind, Weakness, Crippled, Dazed, knock-downs, interrupts each found raw).
  - Free: 20 of 20 agree (nothing on him in the raw record).
- **Ten stretches a side,** with link and time:
  - **Hindered** (73,544 starts):
    - [366b75bc 9:06](https://gvg.report/report/366b75bc-9286-522b-a3a0-b9c199291d1a#map) True Hammer, Weakness 8 s;
    - [44bc11c2 2:50](https://gvg.report/report/44bc11c2-dad1-5402-a30c-d55b76fda4c1#map) hdm Dervish, Weakness 6 s;
    - [51bd654c 11:34](https://gvg.report/report/51bd654c-ac93-5d8d-ac8b-047fba53b23b#map) RJT Mes/A, snared 10 s;
    - [838de574 7:03](https://gvg.report/report/838de574-f3e9-5399-ab07-fbc323bb1e3f#map) Team Warrior, knocked down 3 s;
    - [892d580f 14:47](https://gvg.report/report/892d580f-2720-5766-a93d-ec462f126bad#map) MBP Ranger, snared 11 s;
    - [c57034e7 1:14](https://gvg.report/report/c57034e7-d30c-5250-ab14-22c7ef73bae3#map) Crew WoC monk, interrupted 3 s;
    - [e2459843 2:40](https://gvg.report/report/e2459843-4703-5cff-ae32-8a22436370c1#map) cope Fire Ele, interrupted 3 s;
    - [f30bb176 4:05](https://gvg.report/report/f30bb176-a527-508c-acd5-f289b304ee79#map) One Hammer, snared 3 s;
    - [fab6db23 12:33](https://gvg.report/report/fab6db23-d17f-5f25-a3ad-21d104f56939#map) HC Hammer, Blind 1 s;
    - [febccb6c 1:13](https://gvg.report/report/febccb6c-2397-5d46-abe2-e1c3bcfbeaef#map) Men Hammer, interrupted 2 s.
  - **Free** (187,698 starts):
    - [21e64b5a 0:26](https://gvg.report/report/21e64b5a-d059-5ee9-aa6d-ae057b5309c9#map) Dz Mes/A 30 s;
    - [328de049 1:15](https://gvg.report/report/328de049-54fa-5d8e-a401-651e954b288d#map) Book Hammer 4 s;
    - [45cf6756 13:10](https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map) Men Ranger 25 s;
    - [46758ff7 3:08](https://gvg.report/report/46758ff7-eaf1-5c2e-a818-3fca4b1408a1#map) HH Hammer 7 s;
    - [ac70af13 3:03](https://gvg.report/report/ac70af13-030f-5d00-aac9-f689f40a0835#map) chic Fire Ele 5 s;
    - [b44a9d45 7:22](https://gvg.report/report/b44a9d45-b0d5-5bdb-a142-0796324ff6e3#map) hook Warrior 74 s;
    - [b4cf3462 1:14](https://gvg.report/report/b4cf3462-404e-585f-a8e3-83cc3dd92a99#map) Apes Mesmer 4 s;
    - [c683aff8 5:58](https://gvg.report/report/c683aff8-bb7e-5e6b-a50e-b466c6538baf#map) Free Mesmer 14 s;
    - [e4bd9c29 8:27](https://gvg.report/report/e4bd9c29-b8fe-54bd-a9c0-04de76ac13ac#map) hook Fire Ele 4 s;
    - [e906615a 8:06](https://gvg.report/report/e906615a-ad2c-5e55-a65a-bbe6020cce4d#map) DMG Mesmer 20 s.
- **Ranges** are from drawing whole matches again (300); under 30 matches a side is "too few".
- **Deaths at or after `Moments.over`** are not read: the range ends 90 s before it.

## 9. Selection: what is held and what is not

- **Held in test 2:**
  - the strength gap;
  - the hall;
  - the other team's count of skills causing each hindrance;
  - the team's own share of damage-dealer time in range while level.
  - This last is H44's largest reading: a team in range more is hindered more just by being there.
- **Not held:**
  - **How the other team plays its hindering skills:** a count of skills on bars is not their use. A team facing a good Mesmer is hindered more than one facing a weak one with the same bar.
  - **The rest of the match-up:** the other team's defence (prots, blocks), its spread damage, its energy denial.
  - **Who was ahead before the level stretch,** and the fight's length.
  - **The team's own build:** a team with more melee is snared and knocked down more because it walks into reach.
  - I make no guess at what holding any of these would show.

## For Fable Analysis

- **Technical:** nothing is left open. The interrupt dating is under "Decided by Claude" for Fable Analysis to overrule.
- **GvG questions:**
  1. Snared teams die more while level (+0.08 a minute, holds; inside one guild +0.06, holds), while no other hindrance changes deaths or kills.
     - Is the snare a hindrance on the team's ability to walk away from pressure (back to its monks, out of a spike) rather than on its offence?
     - If so, it belongs with H47's positioning readings rather than with K12.
  2. Weakness cuts a damage dealer's big hits to two-fifths but barely his joining attempts. Inside one guild, more Weakness goes with fewer attempts (holds), but not fewer kills.
     - Should an attempt with a Weakened attacker count as half an attempt? That would be a definition for Fable Analysis.
