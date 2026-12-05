# H1's flag result by who held the stand (row 3b, 2026-12-05)

Opus Builder C22, for Fable Analysis 18 (`fa18-spec-3b-and-coverage.md`, Job A). Read only, on batch 18's 1,007 counted matches. Nothing
was fitted, nothing ran on GitHub, no sealed field was read, and no repository file changed. Ranges are 90%, from drawing whole matches
again. "No information" = the label shuffled inside the held cells, 200 times. These are readings of the data, not advice.

Files, in `hypotheses-kit/`:
- `c22_ex.py` → `c22_out/`: H1's moments, found exactly as `h1r_ex.py` finds them, on the same engine (flagcount, b4d882f6). For each run
  it adds who held the stand at the pickup, the run's flag life, where the runner put the flag down, the R-1045 results in 90 s, and every
  stand loss of the match.
- `c22_3b.py` → `results/c22_3b.txt`: every table below, with the cases.

## The pool and the readings used

**H1's pool, unchanged.** `c22_out` gives back `h1r_out`'s moments in all 1,007 matches: the same second, call, kills and flag on every
moment.
- 283 runs with 90 s or more left: 89 on the 8 monk and 194 on a damage dealer (R-1036, R-1037).
- 36 runs with less left are set apart.

**Who held the stand.** This is read with `state.stand_owner` at the pickup second. It gives the team of the last stand capture the
observer recorded (`st.caps`). A capture with no player recorded is dropped (R-969).

**The stand's range.** The engine has one: `common.STAND_R` = 1,500 units, "around the flag stand". The engine uses it for the place
"stand" in a hall with no labels. I used it as it is.
- Distance is a straight line from the hall's flag stand to the runner's position at the second he put the flag down.
- The distances seen (below) put the five put-downs inside 1,500 well inside it, at 400 to 1,170 units. The next are at 1,625 and 1,629.
  Denning's labelled "stand" area takes in one more, at 1,629. So the cut-off does not decide the count.

**"Back toward our spawn"** is the engine's own rule from `Moments.flag_lives`: nearer the team's own spawn than the stand, walked.

**Where the flag ended** is read at the runner's put-down when it came inside the 90 s. Otherwise it is read where he stood at 90 s.

## 1. Who held the stand at the run's start

| who ran | runs | the running team | the other team | nobody |
|---|---|---|---|---|
| the 8 monk | 89 | 32 (36%) | 45 (51%) | 12 (13%) |
| a damage dealer | 194 | 49 (25%) | 126 (65%) | 19 (10%) |

The 8 monk is sent more often when the stand is already ours: 36% of his runs, against 25% of a damage dealer's.

## 2. Where the flag ended, runs with no flag in within 90 s

| who ran | stand at the start | runs | flag in | not in | died carrying | put down by the stand | put down back toward our spawn | put down elsewhere | carrying at 90 s: by the stand / back toward our spawn / elsewhere |
|---|---|---|---|---|---|---|---|---|---|
| the 8 monk | ours | 32 | 11 | 21 | 0 | 1 | 11 | 8 | 0 / 1 / 0 |
| the 8 monk | theirs | 45 | 45 | 0 | | | | | |
| the 8 monk | nobody's | 12 | 7 | 5 | 0 | 0 | 1 | 1 | 1 / 0 / 2 |
| a damage dealer | ours | 49 | 22 | 27 | 0 | 4 | 10 | 7 | 2 / 1 / 3 |
| a damage dealer | theirs | 126 | 120 | 6 | 0 | 0 | 4 | 0 | 0 / 1 / 1 |
| a damage dealer | nobody's | 19 | 13 | 6 | 0 | 0 | 2 | 0 | 1 / 0 / 3 |

- No runner died carrying, and no match ended inside the 90 s, among the 283 runs.
- **When the stand was theirs, the flag got in almost every time:** the 8 monk 45 of 45, a damage dealer 120 of 126.
- **Nearly every failed cap is a run begun with the stand already ours.** That is 48 of the 65 runs with no flag in.
- **Where those 48 flags went.** Only 5 were put down by the stand. 21 were put down back on the team's own side of the hall, and 2 more
  were still carried there at 90 s:
  - in their own base, 16;
  - in the backside, 16;
  - at their own pit, 1.
  - (The figures 16 and 16 count every put-down with the stand ours, by Denning's labelled places.)
- Distances from the stand of the 41 living put-downs with the stand ours, in units: 401, 602, 1,099, 1,114, 1,171, then 1,625, 1,629,
  1,875, 1,983 and on to 9,449. Half are past 4,400.

## 3. Back-up flags

**Definition.** A back-up flag is a run where:
- the running team held the stand at the run's start;
- a living runner put the flag down within the stand's range;
- no flag was in within 90 s.

Beside it, outside the definition: **"held back"** is a run begun with the stand ours where the flag was put down, or still carried at
90 s, back toward our spawn.

| who ran | runs | back-up flags | held back | the stand ours at the start, flag in within 90 s |
|---|---|---|---|---|
| the 8 monk | 89 | 1 | 12 | 11 |
| a damage dealer | 194 | 4 | 11 | 22 |

With under 90 s left there are 0 back-up flags and 3 held back, of 36 runs.

**The back-up flag Denning describes is rare: 5 runs in 283, and only one of them on the 8 monk.** The common case is different: the flag
picked up with the stand ours and put down at home. Often this happens within seconds of the pickup, in the base or the backside. For
example:
- Book at 13:46: the 8 monk picks up and puts the flag down 5 s later, 866 units from the spawn.
- RACK at 9:55: the 8 monk picks up and puts the flag down 1 s later at the team's own pit.

## 4. H1's flag result again: the 8 monk less a damage dealer, own flag in within 90 s, in points

The holding is H1's own. "The fight held" (the filed -14) holds the fight state in thirds, their damage dead, own alive, theirs alive and
the minute in fives. "Everything held" also holds the flag's state and the price band.

| pool | 8 monk / damage dealer runs | raw flag in | the fight held [moments in shared cells]; no information | everything held; no information |
|---|---|---|---|---|
| (a) as filed | 89 / 194 | 71% / 80% | **-13.9 (-24.9 to -3.2)** [86]; -8.9 to +9.1 | -15.7 (-28.2 to +1.1) [67]; ±12 |
| (b) back-up flags out of both sides | 88 / 190 | 72% / 82% | **-14.7 (-25.3 to -3.6)** [85]; -11.5 to +10.5 | -17.3 (-30.2 to -0.6) [67]; ±13 |
| (b, beside) back-up flags and "held back" out | 76 / 179 | 83% / 87% | -4.7 (-14.3 to +5.4) [73]; -8.2 to +9.3 | -9.1 (-20.5 to +5.6) [58]; ±12 |
| (c) only runs begun with the stand not ours | 57 / 145 | 91% / 92% | **-0.4 (-11.2 to +9.6)** [52]; -7.6 to +10.3 | -2.4 (-12.6 to +10.4) [38]; ±9 |

H1's kills result is not touched here: it does not depend on the flag.

## 5. The back-up flag at the next stand loss

This is a count only, and it is too few.
- Of the 5 back-up flags, 2 have a later stand loss. At neither loss was the back-up flag still lying by the stand. One was returned by
  the other team (Team, put down 18:19, returned 19:27, stand lost 19:29). The other was taken up again by the 8 monk a second before the
  loss (One, 20:56).
- **Like moments.** There are 7,571 stand losses in the 1,007 matches with no flag of the losing team lying within the stand's range.
  After them, the flag is in again within 30 s 29% of the time, within 60 s 53%, and within 120 s 80%. When it gets in, the median is 48 s.
- **Beside, not H1's: a flag of the losing team lying by the stand at the loss**, whoever left it (every one was left by a living player).
  There are 28 losses in 27 matches. The flag is in again within 30 s 57% of the time, within 60 s 64%, and within 120 s 71%. When it
  gets in, the median is 9 s.
  - Held on the minute in fives, that is +11.7 points within 60 s.
  - **Too few (28, under 30).** It points the way Denning's reason says: a flag left by the stand gets in fast when the stand is lost.

## 6. Every direct result in 90 s (R-1045), each group

Means a run. Booleans are in %. Groups under 30 are marked too few.

| group | runs | kills | own deaths | our flags in | ours before their boost % | their flags in | our boosts | their boosts | their pit NPCs | their NPCs | our pit NPCs lost | our NPCs lost | death penalty on them / on us |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| the 8 monk, all | 89 | 2.54 | 0.13 | 0.71 | 65 | 0.21 | 0.15 | 0.06 | 1.04 | 1.39 | 0.12 | 0.21 | 35.3 / 1.4 |
| the 8 monk, back-up flag (too few) | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 / 15 |
| the 8 monk, held back (too few) | 12 | 1.42 | 0.08 | 0 | 0 | 0 | 0.50 | 0 | 0.92 | 1.25 | 0.17 | 0.17 | 21.3 / 1.3 |
| the 8 monk, stand ours, other (too few) | 19 | 2.68 | 0.05 | 0.58 | 58 | 0.42 | 0.37 | 0 | 1.05 | 1.26 | 0.05 | 0.11 | 36.4 / 0.8 |
| the 8 monk, stand not ours | 57 | 2.77 | 0.16 | 0.91 | 82 | 0.19 | 0 | 0.09 | 1.09 | 1.49 | 0.14 | 0.26 | 38.5 / 1.4 |
| a damage dealer, all | 194 | 1.52 | 0.19 | 0.84 | 70 | 0.38 | 0.08 | 0.11 | 0.66 | 0.98 | 0.13 | 0.20 | 20.8 / 2.7 |
| a damage dealer, back-up flag (too few) | 4 | 2.75 | 0 | 0 | 0 | 0.25 | 0.75 | 0 | 1.00 | 1.50 | 0.25 | 0.25 | 41.3 / 0 |
| a damage dealer, held back (too few) | 11 | 1.55 | 0.18 | 0 | 0 | 0.27 | 0.55 | 0 | 0.27 | 0.27 | 0 | 0 | 15.0 / 2.7 |
| a damage dealer, stand ours, other | 34 | 0.91 | 0.21 | 0.68 | 62 | 0.65 | 0.18 | 0.03 | 0.50 | 0.68 | 0.18 | 0.21 | 13.2 / 3.1 |
| a damage dealer, stand not ours | 145 | 1.63 | 0.19 | 0.96 | 79 | 0.32 | 0 | 0.14 | 0.72 | 1.09 | 0.12 | 0.21 | 22.5 / 2.7 |

- No Lord fell in any group's 90 s.
- The 36 runs with under 90 s left are apart. Every one of their 90 s windows runs past the match's end, so none is read (R-460).
- Read across: with the stand not ours, the 8 monk's run gets the flag in as often as a damage dealer's (0.91 against 0.96). It also gets
  about 1.1 more kills, more NPCs and more death penalty on them.

## 7. The back-up flags, every one (5)

- True, https://gvg.report/report/0426f3a7-3ddd-5a71-a53d-69597a130430#map: at 7:41 the Mesmer picks up in the base, with the stand ours
  since 6:49. He puts the flag down 1,099 units from the stand at 8:07. It is not taken up again, and the stand is not lost again.
- One, https://gvg.report/report/1036f735-ead5-51d8-a1d5-51011f898559#map: at 12:08 "Monk 4 (WoC)" (a damage dealer under R-1036) picks
  up in the base, with the stand ours since 10:05. He puts the flag down 1,171 units from the stand at 12:32. The stand is not lost again.
- cope, https://gvg.report/report/4f797656-00dc-5206-a6b4-f343360c5ce1#map: at 3:24 the Hammer picks up at the stand, with the stand ours
  since 1:42. He puts the flag down 602 units from the stand at 3:26, and the Mes/A takes it up at 3:27. This is a hand-off by the stand
  more than a back-up.
- One, https://gvg.report/report/72ebd5c9-6d13-5b0c-ae98-298cb0375e12#map: at 19:49 the 8 Monk picks up in the base, with the stand ours
  since 19:18. He puts the flag down 401 units from the stand at 20:24 and takes it up again at 20:56. The stand is lost at 20:57, and
  the flag is in at 20:58. **This is Denning's picture exactly.**
- Team, https://gvg.report/report/cbf7d54b-9a84-54d2-afd7-6672ae762c25#map: at 18:16 "Monk 5 (WoC)" picks up in the base, with the stand
  ours since 17:46. He puts the flag down 1,114 units from the stand at 18:19. The other team returns it at 19:27, the stand is lost at
  19:29, and our next flag is in at 20:42.

Ten "held back" runs are listed at the end of `results/c22_3b.txt`, with links and times.

## Verdicts, on "the 8 monk's flag gets in less often"

- **After (b), back-up flags out: holds** (-14.7, -25.3 to -3.6). Back-up flags by the stand, as defined, are rare: 5 of 283, one of them
  the 8 monk's. Taking them out moves nothing. **Said plainly: the back-up flag left by the stand does not explain the 14 points.**
- **After (c), only runs begun with the stand not ours: no difference** (-0.4, -11.2 to +9.6; raw 91% against 92%). **The 14 points come
  wholly from runs begun with the stand already ours.** The 8 monk is sent on more of these: 36% of his runs, against 25%.
  - There the flag mostly does not go to the stand at all. It is picked up and put down at home: in the base or the backside, often
    seconds after the pickup.
  - With those "held back" runs also out, the gap is -4.7 (-14.3 to +5.4): no difference.
- So Denning's reason is right in kind. The failed caps are runs made while the stand was already ours, which no team needs to cap. But
  they are flags taken up and kept at home far more often than flags left by the stand.

## Questions for Fable Analysis 18 (GvG words)

1. **Is a flag taken up while the stand is ours and put down at home (base, backside, own pit; 23 runs) the same correct play as the
   back-up flag by the stand?** If it is, H1's flag result is (b, beside): no difference. If it is not, it is (b): holds. Reading (c)
   gives no difference either way.
2. **Is "held back" the engine's "a flag held at home"** (ENGINE_NOTES section 19), so that this count can be checked against that
   reading, or is it a new thing?
3. Section 5 is too few for H1's back-up flags. The wider count (28 stand losses with a flag lying by the stand, from any run) is just
   under 30. Should the next count take every stand loss with the losing team's flag lying anywhere on its own side of the hall? That
   would also take in "held back" flags.
