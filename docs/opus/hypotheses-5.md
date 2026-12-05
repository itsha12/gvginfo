# The re-cuts of 5 December

Five earlier tests, cut again the way Denning asked when he read their results (5 December). No new method: each is the earlier test's
pool and rule, cut by one more thing.

## What is true today

- **H39, a long numbers disadvantage and the down team's monks: no difference beyond about 2 points of 62 for the team down; the team
  up's monks recover a little (holds, small).**
  - The down team's backline monks do run lower in long edges: 44.5 in the first 15 s, 40.5 past two minutes.
  - Against the same monk at level numbers, in the same minute and a like fight, the difference is under one point either way. In a
    looser match (the same five minutes), it is about 2 points lower past 60 s.
  - The team up's monks are 1 to 2.4 points higher than at level numbers from 30 s on. This is clear and small.
  - So monks get low in a fight that is going badly, whatever the head count. Being a player down adds almost nothing of its own.
    "The edge" and "their monks low" stay two things, as H6 has them.
- **H9 by snare, going out to meet their runner: too few as cut.** Nearly every group that goes out carries a snare (63 of 76). The
  13 that carried none are too few to compare. With a snare, the push still stops their flag 20 points more often than staying.
- **H25 by who holds a lone attacker: a trade, leans.** The 8 monk alone and one other player alone come out the same on pit NPCs and
  on the attacker's death:
  - Both save about half an NPC against nobody going. Only a collapse kills the attacker more often.
  - With the 8 monk away, the main team loses a fifth of a player more in 90 s.
  - It also gets 0.6 more kills. This is larger than the deaths, and is partly which builds have a Ritualist or a Mes/A to send.
- **A backline monk's death by time down: holds past 60 s on price, and from 30 s on the team's further deaths.**
  - In close games, a backline monk down over 60 s costs about 5 points more than another player down as long (72 deaths). Over
    90 s, about 7 (21 deaths). Past 30 s the price shows nothing more.
  - His team loses about half a player more in the next 90 s from 30 s down on.
- **H22 as a count, staying in the other team's base through their base res: too few to compare (13 stepped out).**
  - In the 60 s after the res, the 185 teams that stayed got 1.54 kills, lost 0.17 players and took 0.55 NPCs, nearly all pit NPCs.
  - The kills are of players coming back at the res, and they sit in few cases: the median is 1, and a fifth of the cases hold 63%
    of the kills.

## How these were measured

Read only, on stored batch 18 data: the 1,007 counted matches, batch 18's plays file and main's engine code. Nothing was fitted and
nothing was run on GitHub.
- The re-cuts were set by Fable Analysis 16 from Denning's eleven points of 5 December (R-1038, R-1039).
- They were measured by Opus Builder C12. The verdicts are Fable Analysis 17's.
- Each hypothesis is set out in paraphrase.

Scripts and raw outputs are kept beside the session notes (`hypotheses-kit/`, files `c12_*`), not in the repository. They list ten
random cases a side, each with its link and time.

Common rules as in `hypotheses-1.md`:
- Every figure gives its cases.
- Ranges are 90%, from drawing whole matches again.
- The no-information check shuffles the label inside the cells held alike.
- A verdict is a reading of the data, not advice.

**Two checks before filing (asked by Fable Analysis 17).**
- **Do monks who are dry cast less, and so get read less?** Energy is read only just after the monk's own cast, so if they did, H39
  would miss the driest seconds. They do not. The down team's backline monks cast about 0.22 times a second in every band of the
  edge, the same as at level numbers in the same cells (within ±0.02 everywhere).
- **Does the match's end get into the counts?** A resign, or the 28:00 end, kills a whole side at once. The kit's death tables leave
  out every death at or after the match's last second, so deaths at or after a match's end were never in the pools here.
  - Checked against the raw record on 40 replays: the one whole-side wipe in them falls 0 to 2.4 s after the last second.
  - H25 and H22 also keep only windows that end before the match does.

## H39. A long numbers disadvantage drains the down team's monks

**The hypothesis.** The longer a team stays a player or more down, the lower its monks' energy gets. If so, how long the edge has
lasted and how low their monks are would be one thing, not two.

**Verdict: no difference beyond about 2 points of 62 for the team down; the team up's monks recover a little (holds, small).**

**Count.**
- **The pool:** H6's numbers edges at the main fight, 90 s or more left, one per arising. There are 5,119 in 979 matches.
  - By size: down 1, 2,633; down 2 or more, 1,069; size not recorded at the told second, 1,417.
  - Lasting over 60 s, 1,414; over 120 s, 351.
- **The reading:** the team down's own backline monks.
  - Energy is on R-1044's figure, as if on a single high set (62 at full).
  - Only readings within 3 s after a cast of the monk's own count (the energy check's rule). That gives 181,845 readings inside
    edges.
- **Level numbers:** seconds where both teams have as many alive (the corrected stand-up second) and no numbers edge is open.
- **Held alike:**
  - Close: the same monk, the same match minute and the same fight-state third.
  - Looser: the same monk, the same five-minute block and the same fight-state third.

| seconds since the edge arose | readings (matches) | mean energy in the edge | edge less level, same minute and fight (90%) | edges moved to a random start | same five minutes |
|---|---|---|---|---|---|
| 0 to 15 s | 57,110 (979) | 44.5 | -0.5 (-0.6 to -0.3) | -0.2 to 0.0 | 0.0 |
| 15 to 30 s | 38,957 (962) | 43.8 | -0.2 (-0.4 to +0.1) | -0.2 to 0.0 | -0.2 |
| 30 to 60 s | 44,761 (923) | 42.2 | +0.1 (-0.2 to +0.4) | -0.3 to -0.1 | -1.1 |
| 60 to 120 s | 29,430 (720) | 41.3 | +0.7 (+0.1 to +1.1), 4,112 readings held | -0.4 to 0.0 | -1.8 |
| over 120 s | 11,587 (264) | 40.5 | +0.7 (-0.5 to +1.9), 965 readings held, 79 matches | -0.5 to +0.1 | -2.1 |

- **By size:**
  - Down 1 runs like all edges: -0.7 to +1.8 in the close cell.
  - Down 2 or more shows no drain either. Its -2.1 past 120 s rests on 184 readings in 19 matches, too few.
- **The team up's own backline monks**, against their own level numbers in the close cell:
  - -0.7 in the first 15 s, then +0.3, +1.0 and +1.5 to 120 s.
  - When the team down is 2 or more down: +1.5, +2.4 and +2.3 from 15 s to 120 s. Clear.
- **Casts a second**, the team down's backline monks, every 2 s alive:
  - about 0.22 in every band;
  - edge less level within ±0.02 everywhere (all edges +0.002, -0.001 to +0.006).

**The cast check.** Energy is read only just after the monk's own cast, so a dry monk who casts less would be read less. He does not
cast less: the casts-a-second line above is the same during an edge as at level numbers.

**Limits.**
1. gvg.report's energy is weakest when a monk is low (the energy check): it reads too low after a quiet spell.
2. Holding a like fight may hold away part of the claim, since a fight going badly is how a team comes to be down. The raw fall
   (44.5 to 40.5) is the claim with nothing held.

## H9 by snare. Holding the stand and up on players, their runner setting off: go out to meet him, cut by snares

**The hypothesis.** Going out to meet their runner works better with snares: it is a push on a flagger.

**Verdict: too few as cut.**

**Count.**
- **The pool:** exactly H9's as filed (`hypotheses-2.md`): holding the stand, up on players, their runner leaving within 20 s. There
  are 273 spots in 211 matches.
- **A push:** our main group's middle within 2,500 of their runner for 2 s or more in his first 30 s, away from the stand.
- **The players who went:** those in our main group for at least half the seconds it was on him.
- **Snares:** snare skills on the bar.

| side | no snare carrier | one | two or more |
|---|---|---|---|
| push, no runner of ours (76) | 13 | 24 | 39 |
| stays (107), in its main group | 27 | 34 | 46 |

| side | their flag in | their runner dead | own deaths in 90 s |
|---|---|---|---|
| push, no snare (13) | 46% | 15% | 0.23 |
| push, one snare carrier (24) | 54% | 17% | 0.50 |
| push, two or more (39) | 69% | 10% | 0.26 |
| stays, no snare (27) | 93% | 0% | 0.26 |
| stays, a snare (80) | 85% | 9% | 0.20 |

- **Held alike as filed** (fight-state third, up by 1 or 2 or more, the minute in fives):
  - With a snare in the group, the push stops their flag 20 points more often than staying (-38 to -7; nothing-there ±15; 55 v 63
    cases). Their flag is returned 17 points more often.
  - With no snare: 7 v 14 cases, too few.
  - A push with a snare against one with none: 30 v 12 cases, too few. The point estimate goes the wrong way (their flag in 7 points
    more often with a snare).

**Not checked.** A snare carried is not a snare landed. The fair test is on every push on their runner, by whether a snare landed
on him. It is queued as a new test.

## H25 by who holds. A lone attacker in our base: the 8 monk alone, one other player alone, nobody, or collapse

**The hypothesis.** Sending the 8 monk alone against one damage dealer costs deaths at the main fight but loses fewer NPCs.

**Verdict: a trade, leans.**

**Count.**
- **The pool:** H25's as filed (`hypotheses-3.md`), splits of one with 90 s or more left. There are 1,620 in 614 matches.

| who holds him | cases (matches) | attacker dead | defenders dead | pit NPCs lost | own deaths away from the split | kills at the main fight |
|---|---|---|---|---|---|---|
| the 8 monk alone | 132 (108) | 0.09 | 0.04 | 0.27 | 0.60 | 1.18 |
| one other player alone | 331 (224) | 0.13 | 0.04 | 0.31 | 0.38 | 0.47 |
| nobody | 622 (381) | 0.12 | 0.00 | 0.82 | 0.40 | 0.87 |
| collapse | 535 (327) | 0.26 | 0.16 | 0.47 | 0.42 | 0.59 |

- **One other player alone, by role:** Ritualist 104, Mes/A 59, Dervish 22, Ranger 17, and others. 20 of them are a backline monk who
  is not the 8 monk.
- **Held alike** on fight-state third and minute, each less the 8 monk alone, over 90 s:

| | attacker dead | defenders dead | pit NPCs lost | own deaths away from the split | kills at the main fight |
|---|---|---|---|---|---|
| one other player alone | +0.04 (-0.02 to +0.09) | 0.00 | +0.01 (-0.16 to +0.13) | -0.20 (-0.39 to -0.01) | -0.62 (-0.92 to -0.32) |
| nobody | +0.03 | -0.04 | +0.54 (+0.41 to +0.69) | -0.14 (-0.34 to +0.04) | -0.29 (-0.58 to 0.00) |
| collapse | +0.19 (+0.15 to +0.23) | +0.10 (+0.05 to +0.15) | +0.16 (+0.02 to +0.27) | -0.20 (-0.42 to +0.04) | -0.48 (-0.76 to -0.20) |

- **The reading:**
  - "Costs deaths" holds against another lone holder, by a fifth of a player.
  - "Fewer NPCs" shows no difference from another lone holder. It holds against nobody going.
  - The kills follow S20 on the tactics page: with the 8 monk defending, all the damage stays at the main fight.
- **Why it leans and does not hold:** the other holder is mostly a Ritualist or a Mes/A, so the comparison is also of which builds
  have such a player to send. Inside one match there are 17 pairs.

**Not checked.** The same guild's same line-up making both answers across matches. Queued as a small test.

## A backline monk's death by time down, cumulative

**The hypothesis.** A backline monk's death costs more than another player's once he is down long without being resed, and the line
is earlier than 90 s: over 30 or 60 s.

**Verdict: holds past 60 s on price, and from 30 s on the team's further deaths.**

**Count.**
- **The pool:** single deaths as in Job 0c, with the corrected stand-up second. There are 8,149 deaths in 997 matches; in close games
  (price 20 to 80 before the death), 2,067.
- **Price** is the steady held-out price 10 s before the death less 90 s after (positive = fell).
- Deaths never stood up before the match's end are kept apart, as before.

Close games, a backline monk less any other player down as long:

| down | backline monk | any other player | difference in price (90%) | nothing-there | own deaths in the next 90 s, difference |
|---|---|---|---|---|---|
| over 30 s | +7.6 [169] | +6.3 [520] | +1.3 (-1.8 to +4.2) | ±3 | +0.50 (+0.27 to +0.73) |
| over 60 s | +12.9 [72] | +8.1 [238] | +4.9 (+0.1 to +9.4) | ±4 | +0.69 (+0.37 to +1.07) |
| over 90 s | +17.1 [21] | +9.8 [90] | +7.3 (+1.4 to +13.2) | ±7 | +0.63 (+0.02 to +1.28) |

- **By band of 30 s** (each death in one band), price: under 30 s -1.4; 30 to 60 s -1.3; 60 to 90 s +4.8 (not clear, 52 deaths);
  over 90 s +7.3. Own deaths: +0.09, +0.34, +0.79, +0.63.
- **On all single deaths:** price, down over 60 s +2.2 (+0.7 to +3.9), over 30 s +0.5 (not clear). Own deaths about +0.5 from 30 s
  on.
- **How often:** a backline monk is down over 30 s in 34% of his single deaths and over 60 s in 13%. Another player: 45% and 22%.

**Not checked.** Part of it runs the other way: a team already collapsing cannot res its monk, so being down long is partly a sign of
the fall, not only its cause.

## H22 as a count. In the other team's base at their base res: what staying gets

**The hypothesis.** Staying in their base through their base res, unless in danger, gains.

**Verdict: too few to compare (13 stepped out); the count is given.**

**Count.**
- **The pool:** H22's as filed (`hypotheses-3.md`): a main team with half or more of its players in the other team's base 20 s and 16
  s before their base res, two or more of theirs due. There are 198 in 163 matches: 185 stayed, 13 stepped out.

In the 60 s after the res:

| | stayed: mean (90%) | stayed: one or more | stepped out (13), mean |
|---|---|---|---|
| kills | 1.54 (1.28 to 1.77) | 54% | 1.00 |
| own deaths | 0.17 (0.11 to 0.22) | 13% | 0.08 |
| their NPCs taken | 0.55 (0.45 to 0.65) | 36% | 0.46 |
| of which pit NPCs | 0.52 | 35% | 0.08 |

- **Of the teams that stayed:**
  - Kills less own deaths: +1.37. More kills than deaths in 93, even in 74, fewer in 18.
  - Kills by how many of theirs were due at the res: 2 due, 0.97; 3, 1.69; 4 or more, 2.08.
  - The kills are of players coming back at the res, and they sit in few cases. The median is 1 kill, beside the mean of 1.54. 12 of
    the 185 got 6 or more, holding 29% of the kills; a fifth of the cases hold 63%. Without the 12, the mean is 1.16.
- **The 13 that stepped out** are listed with their links in the kit. No comparison is drawn.

## The five together

| re-cut | verdict | the figure |
|---|---|---|
| H39 monks' energy by time down on numbers | no difference beyond about 2 points of 62 for the team down; the team up's monks recover a little | same monk at level numbers: under 1 point in the close cell, about -2 past 60 s in the looser cell; team up +1 to +2.4 |
| H9 by snare | too few as cut | 13 pushes without a snare; with one, their flag stopped 20 points more often than staying |
| H25 by who holds | a trade, leans | the 8 monk against another lone holder: NPCs the same, 0.2 more own deaths, 0.6 more kills |
| a backline monk's death by time down | holds past 60 s on price, from 30 s on further deaths | over 60 s +4.9 points (72 deaths), over 90 s +7.3 (21); about half a player more from 30 s |
| H22 as a count | too few to compare | stayed: 1.54 kills, 0.17 own deaths, 0.55 NPCs in the 60 s after the res |
