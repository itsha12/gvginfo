# H47, time spent as an easy target (2026-12-05)

Opus Builder C23, for Fable Analysis 18 through the co-ordinator. Built to `fa18-spec-h47.md`. Read only, on batch 18's 1,007 counted matches, all read
with no extraction error. Nothing fitted, nothing on GitHub, no sealed field read, no report wording, no repository edit. H43's bands and reliable
readings are C19's functions, copied and not rebuilt. The count went first (`c23-h47-count.md`); its readings stand unchanged, with one check added
(S1 held 3 s, below).

## Files (all in `hypotheses-kit/`)

| file | what |
|---|---|
| `c23_ex.py` → `c23_out/` | One code for every player-second in a fight, 0 to `Moments.over` - 90. It holds the context (main fight, split, carrying) and the bits for S1, S1n, S2, S3, S5a, S5b, on -16% and under 50%. Each team's alive count a second. Every S1 and S2 stretch start, with the 5 s before (test 5). 284 s on six workers. |
| `c23_h47.py [count\|all]` → `results/c23_h47_count.txt`, `results/c23_h47.txt` | The count and the six tests, the ten stretches a state, `c23_starts.json`. `C23_LAG=5` → `results/c23_h47_lag5.txt`: events read on the state 5 s before. |
| `c23_r707.py` → `results/c23_r707.txt` | 20 S1 and 20 S3 stretch starts against the raw track and the raw events. |
| `c23_between.py` → `results/c23_between.txt` | Do guilds differ in their time in a state by more than chance. |

**Verdicts:** as H40 and H43.
- Ranges are 90%, from drawing whole matches again (300 draws).
- No information:
  - tests 1 and 2: the state's seconds shifted by a random offset inside the same fight, 200 times;
  - tests 3 and 4: the label shuffled inside the held cells, 200 times.
- **holds** = the range is clear of 0 and the difference lies beyond the no-information range; **leans** = one of the two; under 30 matches a side is "too few".

**Choices of Claude** (listed in the count note, still open to be overruled):
- a damage dealer's range: the bow in hand for a bow, 250 for a frontline player, 1,250 otherwise;
- a health sample may be at most 2 s old;
- "landed" = any heal by his team, or a finished Block or Damage Reduction cast by his team on him. Instant prots with no cast record are missed;
- an attempt or a death is read on the state 1 s before (a 5 s check is beside);
- a player with no other backline monk alive is kept apart as S1n;
- test 3 takes team-matches with 60 s or more of level time;
- test 4's "match won" is read on the share of all main-fight time.

## The answer in short

1. **The attackers see it, and the states kill (tests 1 and 2), at the main fight:**
   - Every state holds, inside the same team and match, against the shifted-seconds range.
   - Deaths per minute in the state against out of it, the same team-match:
     - S1 out of reach: x3.0 (+0.09 a player-minute);
     - S2 on -16% in their reach: x3.2 (+0.26);
     - S3 left hurt: x15.6;
     - S5b the frontmost player on death penalty: x4.7.
   - Kill attempts begun on the player: S1 x1.3, S2 x2.9, S3 x2.1, S5b x3.9.
   - **S4 the monks' band:** deaths a team-minute at the main fight, against the same team's minutes at 39 and over:
     - 12 or under x4.3 (+0.88);
     - 13 to 28 x2.4;
     - 29 to 38 x1.6.
   - Attempts faced by band: x2.0, x1.6, x1.4.
   - All hold. With the state read 5 s before the event, every one still holds, smaller (S3's deaths fall from x15.6 to x7.6).
2. **While the game is level (test 3), strength gap and hall held, three states carry his line and two do not:**
   - **S2 holds:**
     - Team-matches with any time on -16% in their reach (110) die 0.35 a minute while level; those with none (345) die 0.11.
     - Held: +0.23 a minute (+0.16 to +0.30), against a no-information range of -0.11 to +0.06.
     - S5a and S5b hold the same (+0.24, +0.22).
   - **S4 at 28 or under holds:**
     - Teams above the middle share (12.7%) die 0.21 a minute against 0.12.
     - Held: +0.08 (+0.03 to +0.13).
   - **S3 shows no difference** (+0.02).
   - **S4 at 12 or under shows no difference** (+0.01). Time at 12 or under is rare (the middle team-match has none).
   - **S1 goes the other way:**
     - Teams with more time out of their monks' reach die less while level: 0.14 against 0.22.
     - Held: -0.10 (-0.19 to -0.01), "holds" by the rule, but on the wrong side of his line.
     - The wide band (25 to 75%) gives the same five verdicts, with S1 at -0.14.
3. **Inside one guild (test 4):**
   - A guild's level games with more S2 / S5 time than its own middle die more while level: +0.19 to +0.20, holds.
   - S1 leans the other way (-0.08); S3 shows no difference.
   - Matches won are much lower with more S2, S3 and S5 time (-0.17 to -0.30). Nothing guards this against a team already beaten.
4. **Is it the team's own doing (test 5, counts):**
   - S1 at the main fight, the player in his main group 5 s before:
     - his own move alone took him out of reach in 44%;
     - the monks' move alone in 24%;
     - both in 5%;
     - only the two moves together in 27%.
   - S2 at the main fight:
     - "they came on" 31%;
     - "he moved in" 26%;
     - only the two together 34%;
     - both 10%.
5. **Teams differ beyond chance in S2 and S5, not clearly in S1 or S3:**
   - The method: 39 guilds' matches split into two halves; how well a guild's share in one half matches its share in the other.
   - S2 +0.68 and S5b +0.62, against a no-information range of about ±0.3.
   - S1 +0.21 and S3 +0.29, inside it.

**His line against the data:** right in part.
- **The death-penalty states carry it:**
  - S2, and S5, its "frontmost on death penalty" form.
  - They kill by the second, they differ between guilds, and teams with more of them die more while the game is level, strength held. The same holds inside one guild.
- **The monks' band carries it** at 28 or under.
- **Being left hurt kills by the second,** but teams with more of it do not die more while level.
- **Being out of the monks' reach kills by the second, yet teams that spend more time out of reach die less while level.**
  - So S1 time, counted as he counts it, is not a team's carelessness in these data. The data do not say why.
  - What they show: 44% of S1 starts are the player's own step, and a quarter of S3's time is also S1.
- None of this says the states cause the deaths; see "Where selection limits it".

## 1. Count (from `c23-h47-count.md`, unchanged)

- **Player-seconds in a fight** (90 s or more left):
  - main fight 7.85 M (2,182 h);
  - split 1.55 M;
  - carrying 0.32 M.
- **Share of main-fight time:**
  - S1 10.7%;
  - S1n 0.6%;
  - S2 2.4%;
  - S3 0.5%;
  - S5a 1.7%;
  - S5b 1.2%.
- **S4 team-seconds read:** 82%.
  - 12 or under 1.8%;
  - 13 to 28 16.8%;
  - 29 to 38 37.0%;
  - 39 and over 44.3%.
- **Level time:** 455 team-matches with 60 s or more; 796 in the wide band.
- **S1 held 3 s** (the added check): 7.1% of main-fight time. The middle team-match has 5.2% (fifths 2.0 / 4.1 / 5.2 / 6.7 / 11.6%).

## 2. Tests 1 and 2: attempts and deaths per player-minute, in the state against out of it, inside the same team-match

Main fight; held = the in-state rate less the same team-match's out rate, weighted by in-state minutes; ratio = in-state events over those
expected at the team-match's own out rate.

| state | minutes in (team-matches, matches) | attempts: raw in / out, held (90%), ratio, verdict | deaths: raw in / out, held (90%), ratio, verdict |
|---|---|---|---|
| S1 | 14,028 (2,005, 1,006) | 0.167 / 0.173, +0.039 (+0.032 to +0.046), x1.30, holds | 0.133 / 0.054, +0.088 (+0.082 to +0.095), x2.99, holds |
| S1 held 3 s | 9,765 (1,993, 1,003) | +0.055, x1.45, holds | +0.104, x3.37, holds |
| S1n (no other monk alive) | 733 (529, 468) | +0.147, x1.59, holds | +0.377, x3.61, holds |
| S2 | 3,182 (815, 718) | 0.794 / 0.215, +0.520 (+0.484 to +0.550), x2.89, holds | 0.384 / 0.090, +0.264 (+0.241 to +0.284), x3.18, holds |
| S3 | 613 (1,430, 939) | 0.421 / 0.179, +0.219, x2.09, holds | 1.554 / 0.061, +1.455, x15.6, holds |
| S5a | 2,265 (790, 697) | +0.657, x3.48, holds | +0.330, x3.99, holds |
| S5b | 1,538 (735, 650) | 1.000 / 0.220, +0.744, x3.90, holds | 0.486 / 0.090, +0.383, x4.70, holds |
| beside: on -16% | 5,831 (850, 739) | +0.189, x1.70, leans | +0.095, x1.75, holds |
| beside: under 50% | 3,052 (1,935, 1,003) | +0.565, x3.97, holds | +1.338, x35.9, holds |

- **S4 (team-minutes at the main fight), each band against the same team-match's minutes at 39 and over:**

| band | team-minutes (team-matches) | attempts faced: raw / 39+, held, ratio | deaths: raw / 39+, held, ratio |
|---|---|---|---|
| 12 or under | 312 (621) | 1.99 / 0.77, +1.01 (+0.84 to +1.14), x2.03, holds | 1.15 / 0.18, +0.88 (+0.76 to +1.00), x4.25, holds |
| 13 to 28 | 2,906 (1,683) | 1.58 / 0.84, +0.59, x1.60, holds | 0.62 / 0.22, +0.36, x2.38, holds |
| 29 to 38 | 6,396 (1,868) | 1.32 / 0.85, +0.35, x1.36, holds | 0.40 / 0.23, +0.16, x1.64, holds |

- **The state read 5 s before the event** (`results/c23_h47_lag5.txt`), deaths ratio:
  - S1 x2.67; S1 held 3 s x2.89; S2 x2.67; S3 x7.64; S5b x3.59; S4 x4.21, x2.48, x1.65.
  - All still hold.
- **Splits:**
  - Every state holds or leans.
  - S2's deaths x6.3, S5b's x6.5. Few minutes: S2 120, S5b 39, though over 30 matches a side.
  - S1 on a split is the split's design: x1.8 deaths.
- **The carrier:**
  - S1 lowers the attempts on him (x0.52, holds) but raises his deaths (x1.71).
  - S2 and S5 hold.
  - S1n, S3's attempts and on -16% show no difference, on very few minutes.
- **What the shift check cannot do:**
  - A state that lasts a whole fight (on -16%, and so much of S2) keeps its label when shifted inside that fight.
  - For "on -16%" alone the no-information range sits on the value itself: hence "leans". For S2 and S5 it does not.

## 3. Test 3: share of time against deaths per minute while level (main fight)

Team-matches with 60 s or more at steady price 40 to 60 and eight alive. Label: above the pool's middle share; where the middle is 0, above 0.
Deaths per team-minute of that time, weighted by minutes. Held on the strength gap in fifths and the hall.

| state | above / below (matches) | cut | deaths a minute above / below | held (90%) | no information | verdict |
|---|---|---|---|---|---|---|
| S1 | 227 / 228 (143 / 146) | 7.3% | 0.136 / 0.218 | -0.101 (-0.187 to -0.005) | -0.079 to +0.032 | holds, the other way |
| S2 | 110 / 345 (95 / 222) | 0 | 0.350 / 0.111 | **+0.233 (+0.156 to +0.303)** | -0.106 to +0.055 | holds |
| S3 | 195 / 260 (149 / 189) | 0 | 0.196 / 0.150 | +0.023 (-0.042 to +0.074) | -0.067 to +0.032 | no difference |
| S5a | 107 / 348 | 0 | 0.360 / 0.110 | +0.240 (+0.161 to +0.315) | -0.099 to +0.058 | holds |
| S5b | 97 / 358 (85 / 226) | 0 | 0.348 / 0.121 | +0.220 (+0.139 to +0.298) | -0.103 to +0.056 | holds |
| S4 at 12 or under | 93 / 345 | 0 | 0.166 / 0.172 | +0.012 (-0.044 to +0.072) | -0.047 to +0.054 | no difference |
| S4 at 28 or under | 218 / 220 (160 / 163) | 12.7% | 0.214 / 0.123 | **+0.078 (+0.030 to +0.127)** | -0.063 to +0.038 | holds |

Raw, deaths a minute while level by fifth of the share:
- S1: 0.32, 0.18, 0.16, 0.16, 0.11. Teams with the least S1 time die most.
- S2: 0.10, 0.11, 0.13, 0.14, 0.38. Its top fifth is 0.5% to 37%.
- S3: 0.14, 0.15, 0.15, 0.18, 0.25.
- S4 at 28 or under: 0.14, 0.12, 0.14, 0.21, 0.27.

**The wide band (25 to 75%)** gives the same verdicts:
- S1 -0.14, holds the other way;
- S2 +0.19;
- S5a +0.20;
- S5b +0.18;
- S3 +0.02, no difference;
- S4 at 12 or under +0.01, no difference;
- S4 at 28 or under +0.07, holds.

**With the 5 s lag:**
- S1 -0.09, leans;
- the others unchanged: S2 +0.23, S5b +0.22, S4 at 28 or under +0.09.

## 4. Test 4: inside one guild

20 guilds with 8 or more team-matches in the level pool (382 team-matches), and 39 guilds for matches won (1,908). Above / below the guild's own
middle share; held on the guild and the opponent's strength in fifths.

| state | deaths a minute while level: raw above / below, held (90%), verdict | match won: raw above / below, held (90%), verdict |
|---|---|---|
| S1 | 0.130 / 0.203, -0.078 (-0.157 to -0.017), leans | 50% / 52%, -0.014, no difference |
| S2 | 0.342 / 0.106, **+0.191 (+0.083 to +0.286)**, holds | 20% / 69%, -0.30 (-0.34 to -0.25), holds |
| S3 | 0.199 / 0.138, +0.017, no difference | 37% / 64%, -0.18, holds |
| S5a | 0.351 / 0.106, +0.200, holds | 21% / 68%, -0.27, holds |
| S5b | 0.349 / 0.114, +0.190 (+0.093 to +0.297), holds | 21% / 67%, -0.27, holds |

The "match won" column takes the share over the whole match. A team already losing gathers death penalty and hurt players, so that column is not
guarded the way the level column is.

## 5. Test 5: is it the team's own doing (counts, no verdict)

**S1 starts** at the main fight. "His move alone" means the monks are held where they stood 5 s before; "theirs alone" holds him.

| context, in his main group 5 s before | starts | his move alone | the monks' alone | both | only together |
|---|---|---|---|---|---|
| main fight, in | 88,649 | 44.1% | 24.1% | 5.0% | 26.8% |
| main fight, not in | 9,739 | 30.9% | 32.0% | 22.7% | 14.3% |
| split, in | 8,727 | 44.6% | 28.1% | 6.5% | 20.8% |
| split, not in | 11,210 | 41.5% | 29.1% | 12.9% | 16.5% |

Middle move over the 5 s at the main fight, in his group: his 693, the monks' 539.

**S2 starts** (two or more of their damage dealers come in range of a player on -16%):

| context | starts | he moved in | they came on | both | only together | in his main group 5 s before |
|---|---|---|---|---|---|---|
| main fight | 11,927 | 25.6% | 30.5% | 10.3% | 33.6% | 89.7% |
| split | 1,032 | 15.2% | 31.3% | 6.6% | 46.9% | 39.0% |

## 6. Test 6: R-1045's results per team-minute at the main fight, inside the same team-match

The comparison is a team-second with any player in the state against one with none; for S4, each band against 39 and over. The range is shown;
no shift check was run for this test.

| result | S1 | S2 | S3 | S5a | S4 12 or under | S4 13 to 28 | S4 29 to 38 |
|---|---|---|---|---|---|---|---|
| own deaths | +0.15 x1.39 | +0.32 x1.37 | +2.96 x6.0 | +0.36 x1.44 | +1.06 x4.3 | +0.38 x2.1 | +0.15 x1.5 |
| kills | -0.03 x0.95 | +0.08 x1.40 | -0.06 x0.83 | +0.09 x1.43 | +0.12 x1.41 | +0.14 x1.45 | +0.13 x1.36 |
| our flag in | not clear | -0.11 x0.65 | -0.14 x0.56 | -0.11 x0.66 | -0.14 x0.68 | -0.10 x0.76 | -0.07 x0.83 |
| their flag in | +0.05 x1.14 | -0.13 x0.62 | -0.07 x0.80 | -0.12 x0.66 | -0.23 x0.50 | -0.15 x0.64 | -0.10 x0.77 |
| our boosts | -0.02 x0.81 | not clear | not clear | not clear | not clear | not clear | +0.01 x1.15 |
| their boosts | -0.02 x0.81 | +0.15 x2.20 | not clear | +0.14 x1.99 | +0.06 x1.52 | +0.06 x1.66 | +0.02 x1.25 |
| their pit NPCs killed | +0.02 x1.11 | -0.06 x0.56 | not clear | -0.05 x0.62 | -0.06 x0.69 | not clear | not clear |
| our pit NPCs lost | not clear | not clear | +0.12 x1.41 | not clear | not clear | not clear | not clear |

"Not clear" = the 90% range crosses 0. Full table: `results/c23_h47.txt`.

Read this table as seconds of heavy fighting:
- Where a team has a player in S2 or low monks, both teams kill more.
- Fewer flags come in on either side.
- The other team's boosts tick more: those are seconds when the other team holds the stand.

## 7. Checks

- **R-707** (`results/c23_r707.txt`): 20 S1 and 20 S3 stretch starts at random, against the raw track and the raw events.
  - **S3: 20 of 20 agree:**
    - health under 50% at each second on the raw samples;
    - nothing landed in the 3 s, on the raw `hl` events and finished prot casts.
  - **S1: 20 of 20 agree** on the engine's own position rule (`Match.snap`, the nearest sample).
    - But read on the last sample before the second instead, 13 of the 20 starts are not out of reach.
    - Most S1 starts sit at the edge of cast range (nearest monk 1,250 to 1,400), and the edge flickers from second to second.
    - Hence the check **S1 held 3 s:** it gives the same results, a little stronger (deaths x3.4).
- **Ten stretches a state, with links and the second each began:** `results/c23_h47.txt`, the last section.
- **Teams differ beyond chance** (`results/c23_between.txt`):
  - 39 guilds with 8 or more team-matches; each guild's matches split alternately into two halves.
  - Correlation of the guild's share between its halves, against the guild labels shuffled 200 times:
    - S1 +0.21 (no information -0.31 to +0.34);
    - S2 +0.68 (-0.29 to +0.32);
    - S3 +0.29 (-0.26 to +0.31);
    - S5b +0.62 (-0.30 to +0.27).
  - Guild means range 3.5 to 35.8% for S1 and 0 to 5.6% for S2.
  - S2's consistency may be the guild's strength itself: a weaker guild dies more and so carries more death penalty. This check holds nothing.
- **Deaths at or after `Moments.over`** are not read: the range ends 90 s before it. So no resign or 28:00 death is counted.
- **Under 30 matches a side:** none in the main-fight rows. The carrier's S1n, S3 and on -16% rows have very few minutes (17 to 183).

## 8. Where selection limits it

- **A team is driven into these states as well as walking into them.**
  - S2 and S5 need a player on -16%, which only earlier deaths give.
  - So time in S2 partly counts a team's earlier losses, and a team that died before may be weaker in ways the strength gap misses.
- **What test 3 and test 4 guard:**
  - test 3 keeps only level seconds with eight alive, and holds the strength gap and the hall;
  - test 4 compares a guild with itself, the opponent's strength held.
- **What they do not cover:**
  - the match-up (builds and energy denial);
  - the fight's length;
  - who was ahead before the level stretch;
  - the deaths that put the death penalty on in the first place.
- **Test 2 on S3 reads partly the dying itself:** a pressure death passes through low health. The 5 s lag halves it (x15.6 to x7.6) but cannot remove it.
- **Test 5 is a count of who moved, not of intent.** A player who steps out to chase or to kite and a monk who backs off from pressure look alike.
- **S1 against his line:**
  - the per-second danger is real (x3);
  - the team-level relation runs the other way while level, in both bands and inside one guild (leans).
  - The data do not say why.

## For Fable Analysis 18

- Nothing technical is left open on my side.
- **One question that needs a GvG word, not a technical choice:** whether S1 should be read only for players who stand in front of their monks (frontline and midline toward the other team), rather than for every player.
  - A player behind his monks, or off to the side kiting, is counted in S1 now.
  - I did not build that reading. It is Fable's to define.

## The count

Opus Builder C23, for Fable Analysis 18 through the co-ordinator. Read only, batch 18's 1,007 counted matches (all read, no extraction error). Nothing
fitted, nothing on GitHub, no sealed field, no report wording. Scripts: `hypotheses-kit/c23_ex.py` → `c23_out/` (a code for every player-second in a
fight), `hypotheses-kit/c23_h47.py count` → `results/c23_h47_count.txt` (the whole count; this note is its digest). H43's bands and reliable readings
are C19's functions, copied, not rebuilt.

## Readings (fixed before any result; C = Claude's, to be overruled)
- **Seconds read:** every second from 0 to `Moments.over` - 90, every living player (`Moments.AL`) in a `Moments.fights` group holding players of both
  teams. Main fight = ud_ex.py's rule (the largest such group holding half of each team's living main team); any other fight = "split"; a carrier
  (`Moments.carrying`) is kept apart wherever he is.
- **S1:** no other backline monk of his team alive within `CAST_R` (1,250) at that second (positions a second, `Moments.P`). C: a player whose team
  has no other backline monk alive is a separate state, **S1n**, not S1.
- **S2:** morale -16 or worse and 2+ of their living damage dealers (R-1036) within their own range of him. C: range = the bow in hand
  (`Forensics.bow_range`) for a bow; 250 (`execution.MELEE_R`) for a frontline player; 1,250 otherwise (as `execution.intr_range` reads ranges).
- **S3:** health under 50% at each of the seconds t-3 to t, nothing landed on him in (t-3, t]. C: a health sample may be at most **2 s old** (the track
  is about one a second); landed = any heal on him by his team, himself included (the `hl` events), or a finished cast by his team on him whose skill
  causes Block or Damage Reduction, at its end. Instant prots with no cast record are not seen.
- **S4:** C19's reading exactly (two or more backline monks alive, all read, lowest two, the last gvg.report sample in the 15 s before lying within 3 s
  after his own cast, rounded, Denning's bands). A team-second at the main fight.
- **S5:** S2 while a team mate in the same fight, alive, at 0% or better, stands further than he does from his nearest living damage dealer of theirs.
  Two readings: **S5a** any team mate; **S5b** a team mate who is a damage dealer himself (monks stand at the back by design, so S5a is nearly S2).
- C: an attempt or a death is read on the state **1 s before** its second (the attempt at its first big hit, `c17_out`; the death from C4's corrected
  record). Level = steady price 40 to 60 and eight alive by C4's record.

## Count
- 2,014 team-matches. In the range: 11,057 deaths and 26,497 kill attempts (pacts out).
- **Player-seconds in a fight:** main fight 7,854,590 (2,182 h); split 1,552,055 (431 h); carrying the flag 319,785 (89 h).

| state | main fight | split | carrying |
|---|---|---|---|
| S1 out of reach | 842,059 (10.7%) | 819,678 (52.8%) | 82,623 (25.8%) |
| S1n no other monk alive | 47,816 (0.6%) | 15,568 (1.0%) | 1,445 (0.5%) |
| S2 on -16% in their reach | 190,902 (2.4%) | 7,184 (0.5%) | 2,681 (0.8%) |
| S3 left hurt | 36,786 (0.5%) | 19,831 (1.3%) | 1,095 (0.3%) |
| S5a | 135,919 (1.7%) | 4,222 | 1,922 |
| S5b | 92,262 (1.2%) | 2,343 | 1,310 |
| beside: on -16% or worse | 349,866 (4.5%) | 65,861 | 11,046 |
| beside: under 50% health | 183,140 (2.3%) | 55,503 | 6,690 |

- **S4** (team-seconds with a player at the main fight 1,265,019; read 81.9%): 12 or under 18,713 (1.8%); 13 to 28 174,375 (16.8%); 29 to 38 383,850
  (37.0%); 39 and over 459,344 (44.3%). While level: 1,292 / 14,202 / 36,169 / 41,269.
- **Share of a team-match's main-fight time** (20 / 40 / 50 / 60 / 80th; 1,943 team-matches with 600 player-seconds or more):
  - S1: 3.7 / 6.5 / 8.3 / 10.4 / 16.6%
  - S2: 0.0 / 0.0 / 0.0 / 0.1 / 3.5% (most team-matches have none: a team must have players on -16%)
  - S3: 0.0 / 0.1 / 0.2 / 0.3 / 0.8%
  - S5a: 0 / 0 / 0 / 0 / 2.5%; S5b: 0 / 0 / 0 / 0 / 1.5%
  - S4 at 28 or under (of read team-seconds): 3.6 / 11.1 / 14.4 / 18.4 / 29.6%; at 12 or under: 0 / 0 / 0 / 0 / 2.1%.
- **Level time (test 3):** 677 team-matches have some; 455 have 60 s or more (110,353 team-seconds). Wide (25 to 75): 796 with 60 s or more.
- **Two states together** (main fight; share of the row state's seconds also in the column state): S2 → S5a 71%; S3 → S1 25%; S3 → monks at 28
  or under 30%; S2 → monks at 28 or under 27%; S1 → monks low 10% (base 16%); S1 → S2 0.9%; S1 → S3 1.1%. Apart from S5 inside S2, the states rarely
  coincide.
- **Events in each state (main fight, state 1 s before):** attempts 22,591, of them S1 2,349, S1n 309, S2 2,527, S3 258, S5a 2,088, S5b 1,538;
  deaths 8,183, of them S1 1,860, S1n 395, S2 1,223, S3 953, S5a 998, S5b 748. Split: attempts 3,034 (S1 1,774), deaths 2,248 (S1 1,830, S3 595).
  Carrier: attempts 859, deaths 328. Not in a fight the second before: 13 attempts, 298 deaths.
- **Stretch starts at the main fight:** S1 98,808; S2 11,927; S3 8,864; S5a 15,116. S1 flickers: a player at the edge of cast range moves in and out
  second to second.

## Notes
- **S5 can be read, but S5a adds little:** it holds in 71% of S2's seconds, because the monks stand behind by design. S5b (a damage dealer at 0% or
  better further back) is the cleaner reading of "the frontmost player is the one on death penalty". Both are carried; Fable may drop S5a.
- **S3 is rare** (0.5% of main-fight time; 258 attempts and 953 deaths in it). A death under pressure passes through low health, so test 2 on S3 reads
  partly the dying itself; the analysis reads the state 1 s before and keeps a 5 s check beside.
- **S2 lives in few team-matches** (the middle team-match has none), so test 3 and 4 on S2 compare teams with some S2 time against none.
- I go on to the tests unless told otherwise; none of the above has been read against a result.
