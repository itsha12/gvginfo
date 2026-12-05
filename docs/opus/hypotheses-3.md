# Denning's hypotheses H18, H19, H21, H22, H24, H25 and the K2 count, tested on their direct results

## What is true today

- **H19, their boost 30 s off and no run of ours (stay in the fight, or fall back).**
  - Staying in the fight holds for a team not losing: about half a kill more in 90 s.
  - Falling back is not shown to save anybody: over 180 s there is no difference in wipes, deaths or players alive, for a losing
    team too. Its deaths come sooner (three or more in 90 s, +18 points), and it costs about one own NPC more.
  - His line that a losing team may as well fall back: on players, no difference over three minutes; on NPCs, it costs.
- **H21, keep the runner in for a kill and send him at the last second a run still fits.**
  - His line holds on the cost: a run sent in the last 10 s that still fits stops their boost as often as one sent a minute
    early.
  - The kill gain leans and is too few to say (42 cases; 0.57 against 0.32 raw, not clear held alike).
  - The margin is thin: up to 10 s past the last second their boost lands 27 points more often and our flag is in 44 points less
    often. Never sending goes with 0.6 more own deaths.
  - The first reading's cost came from runs that left too late for their runner: it took one run time for the whole team.
- **H25, a lone attacker in our base (collapse on him if we have a snare, hold one against one if not): holds, both halves.**
  With a snare the collapse kills him three times as often (30% against 10%) and loses no more pit NPCs. Without one it seldom
  kills (19% against 12%) and loses a quarter of a pit NPC more.
- **H24, who goes back to a split, by its size: partly.**
  - Sending nobody, or the 8 Monk alone, loses about half a pit NPC more against two, and more against three.
  - The 8 Monk alone against three (his S25): the cost he names shows (pit NPCs +0.6, the monk dead 21 points more often), and
    so does a gain at the main fight (about one kill more). 20 cases: too few for the net.
- **H22, in their base at their base res (stay or step out): too few, and that is the permanent answer.** 13 teams of 198 stepped
  out: teams do not step out, so the data cannot compare. What it does say: a team that stays loses 0.17 players in the minute
  after the res.
- **H18, after a base res (wait for the raised players or fight on short): too few, and that is the permanent answer.** 9 teams
  waited out of their base. It does answer his open question: a raised player rejoins the main team in a middle 14 s, from 4 to
  39 s by hall (small samples).
- **K2: a count.** 33.7% of kill attempts kill in the 15 s before a base res, against 30.7% in the 15 s after. Not held alike.

## How these were measured

Read only, on stored batch 18 data: the 1,007 counted matches; batch 18's plays file, with its flag decisions (the engine's
"their boost is 30 s away" records and their own 90 s and 180 s after) and its split plays; main's engine code; and the held-out
price series of calibration 970818d5 (the steady price: the middle of seven readings 5 s apart). Nothing was fitted and nothing
run on GitHub.

The hypotheses were worded by Fable Analysis 13 from his tactics lines (D4a, D4b, F57, S19, S20, S25, S26, S31, P11, P17 to P19,
J8) and measured by Opus Builder C3 (R-1039). The verdicts are Fable Analysis 15's, amended by the two re-cuts it asked for.

Scripts and raw outputs are kept beside the session notes (`hypotheses-kit/`, files `c3_*`), not in the repository. They list
every case of a side under thirty and ten random cases otherwise, each with its link and time. Each hypothesis is set out in
paraphrase.

Common rules as in `hypotheses-1.md`:
- Every figure gives its cases, and its matches where that matters.
- Ranges are 90%, from drawing whole matches again.
- The no-information check shuffles the label inside the cells held alike (200 shuffles).
- Cases with under 90 s of the match left are kept apart (H22: 60 s).
- Fight state is the deaths model's reading in the win-model table (enemy less own expected deaths), in thirds of the cases of
  each test.
- Every definition was fixed before its data was read; a cut point chosen by the builder is named as such.
- For each choice, what it is claimed to gain and what it is claimed to cost are read apart, the direct result first and the
  price second.
- A verdict is a reading of the data, not advice.

**Monk energy (R-1044).** His single high set, as in `hypotheses-2.md`: the energy shown, plus max(scaled − shown − 10, 0).

## H19. Their boost coming, no run of ours: stay in the fight or fall back

**The hypothesis** (D4a, D4b). With the other team's boost coming and no runner of ours out, the main team does better staying
in the fight than falling back; a team losing the fight may as well fall back. He weighs four factors: both teams' monk energy,
a numbers edge at the main fight, and who is winning the fight.

**Verdict.**
- Staying in the fight holds for a team not losing: about half a kill more in 90 s.
- Falling back is not shown to save anybody: over 180 s no difference in wipes, deaths or players alive, for a losing team too.
  Its deaths come sooner, and it costs about one own NPC more.
- His line that a losing team may as well fall back: on players, no difference over three minutes; on NPCs, it costs.

**Count.** The engine's own flag decision "their boost is 30 s away; they hold the stand" (30 s before their boost, the engine's
decision point, not 60 s), with no runner of ours in the call, nobody of ours carrying, the team not pinned, 90 s or more left:
810 decisions in 441 matches.
- **Stays:** stay at the stand, stay on their side, push up, push in: 194.
- **Falls back:** retreat to the pit, fall back into the base, fall to the footmen, fall out, read from a move: 148.
- The same back calls with no move (the team stood there already) are a different spot, a team already in its base: 414, left
  out.
- The record's own 90 s after was checked against the replay's deaths on 300 records: 300 of 300 match.

| side | cases (matches) | own deaths in 90 s | kills | own NPCs lost |
|---|---|---|---|---|
| stays | 194 (148) | 1.42 | 0.76 | 0.45 |
| falls back | 148 (131) | 2.20 | 0.18 | 1.40 |

Stays less falls back, held alike (fight state thirds; numbers at the main fight down, even or up; the minute in fives), 159 v
145:

| result | difference | no information | claimed | reading |
|---|---|---|---|---|
| kills in 90 s | +0.53 (+0.23 to +0.76) | ±0.36 | staying gains | holds |
| own deaths in 90 s | -0.64 (-1.10 to -0.06) | ±0.6 | falling back saves players | deaths come sooner after falling back (below) |
| own NPCs lost in 90 s | -0.54 (-0.87 to -0.25) | ±0.3 | | staying loses fewer |
| their boost | lands every time on both sides | | | nobody ran |
| price 90 s on | +2.8 points (-0.6 to +5.6) | ±3.4 | | not clear |

- **Driven back?** The call is read from where the group goes in the next 20 s, so a group pushed back reads as falling back.
  Where nobody of ours died in the first 20 s, counted from 20 s on: deaths -0.65, kills +0.55. The same.
- **Inside one match** (33 team-matches that did both): own deaths 1.18 staying against 1.61 falling back; kills 1.00 against
  0.32.
- **By his factors** (stays less falls back):

| factor | own deaths | kills |
|---|---|---|
| losing the fight (26 v 57) | -1.47 (-2.15 to -0.65) | +0.09 |
| even fight | +0.31, not clear | +0.34 (+0.09 to +0.52) |
| winning the fight | -1.11 (-1.72 to -0.16) | +0.84 (+0.33 to +1.39) |
| up a player or more | -1.09 (-1.78 to -0.02) | +0.98 (+0.41 to +1.51) |
| down a player or more | not clear | +0.29 (+0.05 to +0.53) |

  - Own monks' energy: no clear difference in deaths in any third; staying gives +0.60 kills in the middle third.
  - Their monks' energy: staying gives +0.58 kills in the middle third and +0.31 in the high third; the low third is too few.

**Falling back to avoid the wipe** (the re-cut). A fall back is made to avoid the wipe, not the next death, so own deaths are
read in bands and over 180 s. Falls back less stays, held alike as above (180 s results only where 180 s were left):

| result | all | losing third | nobody of ours dead in the first 20 s |
|---|---|---|---|
| three or more own deaths in 90 s | +18 points (+6 to +27) | +27 (+7 to +47) | +12 (+2 to +21) |
| a wipe (5 or more) in 90 s | +7 points (0 to +15) | +13 (0 to +28) | +3, not clear |
| a wipe in 180 s | -1 point, not clear | +8, not clear | -9, not clear |
| own deaths in 180 s | +0.35, not clear | +0.62, not clear | -0.12, not clear |
| more players alive than them 180 s on | -2 points, not clear | +3, not clear | -4, not clear |
| own NPCs lost in 180 s | +0.94 (+0.40 to +1.42) | +1.32 (+0.34 to +2.23) | +0.73 (+0.13 to +1.24) |

What the figures show:
- Falling back takes its deaths sooner, not more of them: by 180 s the wipes, the deaths and who has more alive are the same.
- It costs NPCs on every pool.
- With nobody of ours dead in the first 20 s, the losing third is too few to read (27 v 23 cases; 20 v 19 over 180 s).
- Not checked: the fight state is held only in thirds; the losing-third and energy rows are small (25 to 60 a side).

## H21. Their boost coming: send the runner early, at the last second a run fits, or never

**The hypothesis** (F57). Keep the runner in the fight for a kill and send him at the last second a run still fits: the run still
stops their boost, and the kill is gained.

**Verdict: his line holds on the cost; the kill gain leans and is too few to say; the margin is thin.**

**The last second a run fits** (the builder's cut). For each boost of theirs, L is their boost less our runner's own time to the
cap: the middle of his completed runs in that match, from leaving to the cap. Where nobody left, or the runner had no completed
run, the team's middle time is used.
- Fits used: the runner's own for 7,218 boosts looked at, the team's where nobody left for 1,966, and where the runner had no
  completed run for 662.
- The start second S is L less 60. At S they hold the stand, our flag is not carried, and S is 60 s or later.
- Results: their boost landing; our flag in before it; our kills from S to L, the same window on every side; our deaths to 30 s
  after their boost.
- Kept: 1,240 boosts in 491 matches. A runner already on his way more than 60 s before L is left out.

The curve, by when he left against the last second that fits:

| left | cases (matches) | their boost lands | our flag in | kills | own deaths |
|---|---|---|---|---|---|
| 60 to 50 s early | 186 (148) | 13% | 80% | 0.32 | 1.01 |
| 50 to 40 s early | 148 (122) | 18% | 74% | 0.38 | 1.20 |
| 40 to 30 s early | 108 (98) | 21% | 61% | 0.34 | 1.04 |
| 30 to 20 s early | 87 (81) | 30% | 60% | 0.41 | 1.52 |
| 20 to 10 s early | 56 (52) | 27% | 55% | 0.38 | 1.50 |
| the last 10 s | 42 (38) | 21% | 64% | 0.57 | 1.52 |
| up to 10 s late | 40 (38) | 55% | 25% | 0.55 | 1.65 |
| more than 10 s late | 81 (75) | 58% | 23% | 0.44 | 1.73 |
| never | 492 (265) | 79% | 8% | 0.40 | 2.31 |

Each step less the last 10 s, held alike (fight state thirds; players alive, ours less theirs; the minute):

| step | cases | their boost lands | our flag in | kills | own deaths |
|---|---|---|---|---|---|
| 60 to 50 s early | 152 v 40 | -3 points (-17 to +6) | +14 (-1 to +30) | -0.18 (-0.65 to +0.08) | -0.36, not clear |
| 20 to 10 s early | 45 v 36 | +9, not clear | -14, not clear | +0.11, not clear | -0.24, not clear |
| up to 10 s late | 25 v 36 | +27 (+2 to +43) | -44 (-67 to -16) | +0.26, not clear | -0.02 |
| more than 10 s late | 67 v 34 | +33 (+12 to +45) | -39 (-59 to -16) | +0.07 | +0.32, not clear |
| never | 348 v 41 | +56 (+41 to +68) | -62 (-73 to -48) | +0.07 | +0.62 (+0.11 to +1.10) |

No information (60 s early less the last 10 s, their boost lands): ±13 points.

What the figures show:
- **The cost he allows.** A run sent in the last 10 s that still fits stops their boost about as often as one sent a minute
  early. The steps between show no clear difference.
- **The margin.** Ten seconds late, the cost appears in full: their boost lands 27 points more often and our flag is in 44 points
  less often.
- **The kill.** 0.57 against 0.32 raw; held alike, not clear. Inside one match (28 team-matches): 0.57 against 0.26.
- **Never sending** costs about 0.6 own deaths more, and their boost lands most of the time.
- The first reading took one run time for the whole team in a match. It gave a cost of 31 points on our flag and 18 on their
  boost. That cost came from runs that left too late for their runner, and is replaced by this one.
- Not checked: who ran is not read beyond his own run times.

## H25. A lone attacker in our base: hold one against one, or collapse; by the snare

*Re-cut by who holds him (the 8 monk, one other player) on 5 December: a trade, leans (`hypotheses-5.md`).*

**The hypothesis** (S31, S19, S26). Against a lone attacker in our base, collapse on him if a snare is at hand; without one, hold
him one against one.

**Verdict: holds, both halves.**

**Count.** Batch 18's split plays, splits of one: 1,620 lone attackers.
- **Holds alone:** the defender's call is one against one, and no collapse, full collapse or added defender follows within 60 s:
  463.
- **Collapse:** a collapse, full collapse or added defender within 60 s: 535.
- **Nobody answers:** 622.
- **Snare:** a snare on the defender's or the collapser's bar.
- Results in the 90 s from the start of the fight at the split.

Collapse less holds alone, held alike (fight state thirds, the minute):

| pool | cases | attacker dead (raw) | own pit NPCs lost | defenders dead | other |
|---|---|---|---|---|---|
| all | 535 v 461 | +0.15 (+0.10 to +0.18; no information ±0.04), 0.26 against 0.12 | +0.16 (+0.08 to +0.25) | +0.11 | main-fight deaths -0.04; price -0.7, not clear |
| with a snare | 302 v 97 | +0.21 (+0.14 to +0.27), 0.30 against 0.10 | -0.02, no difference | +0.13 | kills +0.34 |
| without a snare | 218 v 364 | +0.07 (+0.03 to +0.12), 0.19 against 0.12 | +0.24 (+0.14 to +0.36) | +0.10 | price -1.85 (-3.34 to -0.16; no information ±1.8, at the edge) |

What the figures show:
- With a snare, the collapse kills three times as often and loses nothing more at the pit.
- Without one, the collapse that does not kill costs pit NPCs.
- Inside one match (142 team-matches): attacker dead 0.26 against 0.10; pit NPCs lost 0.41 against 0.25.
- Not checked: a collapse is likelier where the attacker is already on the NPCs, so part of the higher pit loss may be that.

## H24. Who goes back to a split, by its size

**The hypothesis** (S25, S20). Against a split of two, two go back, one a monk; against three, as many as they sent. The 8 Monk
alone against three costs NPCs and the monk.

**Verdict: partly.** Sending nobody, or the 8 Monk alone, loses more pit NPCs. The 8 Monk alone against three also comes with a
gain at the main fight; too few for the net.

**Count.** 3,382 split fights in 798 matches.
- The answer is the defender's first call: no answer, one defender, a player down, one against one, add one, collapse, full
  collapse. The 8 Monk is told by the role name.
- An answer followed by a collapse within 60 s is listed apart ("then collapsed on").
- Results in the 90 s from the fight's start, the same for every answer. Held alike: fight state thirds, the minute.

**Split of two**, each answer less "two, with a monk":
- **Nobody (131):** pit NPCs lost +0.48 (+0.30 to +0.66); kills +0.36 (+0.04 to +0.73); main and defender deaths no different.
- **The 8 Monk alone, held alone (59):** pit NPCs +0.44 (+0.18 to +0.66); all NPCs +0.61; the monk dead +0.15 (+0.04 to +0.29);
  kills +0.52 (+0.04 to +1.00); main deaths no different; price -1.5, not clear.
- **One, not a monk (34):** no clear difference.
- **Two, no monk (22):** defenders dead +0.27.
- **Full collapse (27):** main deaths -0.47.

**Split of three**, each answer less "as many as they sent":
- **Nobody (56):** pit NPCs +1.03 (+0.68 to +1.45).
- **One, not a monk (12):** too few.
- **The 8 Monk alone, held alone (20), his S25 case:** pit NPCs +0.62 (+0.31 to +1.03); the monk dead +0.21 (+0.03 to +0.38);
  kills +1.08 (+0.54 to +1.90); main deaths -0.12, not clear; price +6.8 (+2.4 to +14.2; no information ±4).
- **Fewer than they sent (155):** pit NPCs +0.15; price +3.3 (+1.3 to +5.0).
- **More than they sent (73):** pit NPCs -0.21; split players dead +0.25.

**Split of four or more:** fewer than they sent (211): pit NPCs +0.34, defenders dead +0.17, kills +0.20, price not clear. The
8 Monk alone: 7, too few.

What the figures show:
- The cost he names for the 8 Monk alone against three shows. So does a gain elsewhere: the main fight, seven against five,
  kills about one more (his S8 line). Only 20 cases, and the main team may already have been winning more than a fight-state
  third shows.
- Inside one match: the same direction wherever there are 10 or more team-matches.
- Not checked: the answer is the first call; later joins and leaves are not followed beyond the collapse.

## H22. In their base at their base res: stay or step out

*What staying gets, as a count, 5 December: still too few to compare (`hypotheses-5.md`).*

**The hypothesis** (P11, P17 to P19). A main team in the other team's base as their base res comes steps out before the raised
players stand, rather than stay.

**Verdict: too few, and that is the permanent answer.**

**Count** (the builder's cuts). Half or more of our main team in their pit, base or doors 20 s and 16 s before their base res,
with two or more of theirs due to be raised. Steps out: under half in their base at the res. 198 in 163 matches: stays 185,
steps out 13.

| side | their NPCs killed in the 30 s before | kills before | own deaths in the 60 s after |
|---|---|---|---|
| stays | 1.02 | 1.23 | 0.17 |
| steps out | 0.54 | 0.62 | 0.08 |

- Deaths after the res are rare either way: a team that stays loses 0.17 players in the minute after.
- With the stand held, 159 stayed and 7 stepped out; with morale 30 or more behind, 8 stayed and 1 stepped out.

## H18. After a base res: wait for the raised players, or fight on short

**The hypothesis** (J8). After a base res, the main team waits for its raised players before it fights again.

**Verdict: too few, and that is the permanent answer.**

**Count.** 371 team-res with two or more raised.
- In 307 the main team was already in its own base at the res, where the raised players join within seconds.
- Out of its base: 56 in 52 matches. Waits (in the main fight at most 20% of the time until the last raised player joins) 9;
  fights on (50% or more) 47.
- Raw: own deaths in the 60 s after 2.00 waiting against 1.06 fighting on; kills 0.11 both. The held cells hold 3 against 6.

**How long a raised player takes to rejoin** (his open question). Middle 14 s over all halls, out-of-base cases only:

| hall | middle | players |
|---|---|---|
| Corrupted Isle | 4 s | 17 |
| Imperial Isle | 10 s | 21 |
| Isle of Meditation | 10 s | 21 |
| Uncharted Isle | 12 s | 10 |
| Druid's Isle | 16 s | 9 |
| Isle of Jade | 16 s | 22 |
| Nomad's Isle | 18 s | 18 |
| Isle of Solitude | 30 s | 10 |
| Isle of Weeping Stone | 39 s | 4 |

## K2. A kill just before a res, or just after

The share of kill attempts that kill:
- in the 15 s before a base res: 33.7% (32.2 to 35.2), 3,384 attempts;
- in the 15 s after: 30.7% (29.3 to 31.9), 3,434 attempts.

A count only: nothing held alike.
