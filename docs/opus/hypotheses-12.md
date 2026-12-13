# Set 2's hypotheses H49 to H61, tested on their direct results (filed 13 December 2026)

_Filed on 13 December 2026 from the surviving notes, by the hypotheses lead's filing (R-1144). The tests were run on 5 and 6 December by
the Opus builders C27, C28, C29, C31 (three pages), C32, C33 and J3, and read by Fable Analysis 20, 22 and 23. Nothing was re-run for this
page: every figure is copied from the builders' pages, and where Fable Analysis read a result differently from its builder, Fable's
verdict is the one given. Until today the only record of these results on main was two paragraphs of `docs/fable/DIRECTION.md` ("How the
better call is found": "Set 2's tests and his two hypotheses, read 5 December" and "Set 2's last tests, read 5 December")._

## What is true today

Every verdict is a reading of the data, not advice. Four verdicts only (holds, leans, no difference, too few), with "closed" or "not
testable" where Fable Analysis said so. All on the 1,007 counted matches of stored batch 18.

- **H49, a team two damage dealers down: holds as a fact of every kind; the contrast with other kinds is not shown.**
  - Two or more of its damage dealers dead, every kind keeps about an eighth of its kills (0.11 to 0.16 of its full rate, fight held). A pure
    spike keeps 0.13, no smaller a share than the others.
  - A pure spike two down keeps fewer of its kill attempts (0.12) than 8v8 pressure (0.24) and split (0.32): holds, by the seconds.
  - One down, a pure spike still keeps 0.63 of its kills; a balanced spike keeps 0.17. Balanced spike does not sit between.
- **H50, a two-monk build as its damage dealers die: no difference.** Closed: too few within a kind, for good on these matches.
- **H51, a team short a backline monk, by what it fights (as he amended it):**
  - a backline monk **dead** costs +0.73 deaths a minute against 8v8 pressure (numbers held, the same team in the same match with all its
    monks there);
  - that is more than against balanced spike (+1.26 between them: holds), split (+0.94: leans) and pure spike (+0.62, range -0.05 to +1.31:
    leans; clear in September only); it is no more than against balanced (no difference);
  - a monk **away and not carrying** the flag shows no cost; **away carrying** the flag is too few; **exactly 7 v 8** is too few.
- **H52 (a), their boost and a spike's kill: holds.** Three big hits together kill 12 points less often on a target at +10% morale than at 0
  (all kinds), and 23 points more often on one at -16 to -30%. H2's "a boost gives no protection" stands only for the engine's wider spike.
- **H52 (b), their boost and a spike build's kills a minute: closed as read.** Against a control for the minute: all kinds -0.037 (leans);
  balanced spike -0.125 (holds); 8v8 pressure +0.102 (leans the other way); pure spike 85 boosts, too few for good.
- **H53, a backline monk dead away from home, fall back: not supported as worded; the choice closed as too few.**
  - Moving home inside a minute goes with more own deaths (2.3 to 2.6 in the minute against 1.5), also among teams already on their own
    backside (49 home inside 10 s: 2.6; 29 stayed: 1.2).
  - The 30 backside stays were held under the same push (the other team on our side of the stand 87% against 100%) and had their monk back
    sooner (base res 43 s against 75 s; resed by a skill 33% against 25%). 30 stays is too few to judge the choice.
- **H54, a flag in hand at the stand capped first: too few** (42 cases).
- **H55, come out again when their runner leaves: too few** (58 returns). No sign a return is timed on their runner: 6 of 58 within 15 s,
  where chance gives 8%.
- **H56, their split with no monk met by as many or more with a monk:**
  - our NPCs kept, footmen counted: **holds** (0.45 fewer lost in three minutes);
  - fewer answerers dead on our ground: **leans**;
  - more of the split killed: **no difference**; a cost in flags: **no difference**;
  - pushed on to their side: a count (followed 42% against 26 to 31%; a follow takes about twice their NPCs);
  - the monk's own part: **too few** (17 answers of as many or more with no monk).
- **H57, a held team's flag: holds, both parts.** A run through the team holding you in loses the runner 12% against 5% and scores 70%
  against 84% (193 runs). When they pull out after the base res, the runner sets off within 30 s in 37% of cases against 16% by chance.
- **H58, four or fewer alive (as he amended it): his two conditions carry it; the choice closed as not testable.** With the other team already
  in the pit, 80 to 88% lose within three minutes wherever they stand; with four or more pit NPCs 12 to 23% come back, with none or one 0 to
  6%. Teams home when they fall to four almost never step out (6 of 671).
- **H59, energy hidden on the shield set against denial: closed.** Monks hide because they are low. 8.6% of denial landings on backline monks
  hit a monk showing 0, and take nothing (his mechanic, R-1050).
- **H60, monk casting efficiency: closed.** Waste can be read fight by fight, but at equal danger it shows no difference in deaths; by the
  whole match the engine's figure reads the damage the team faced (the spike check fails in every version); efficient by habit, a guild's
  monks keep their energy up (lower monk at 28 or under 16.9% against 21.8% of the eight-a-side main fight, about 5% less energy spent a
  minute: holds), and that shows in no kind of death (no difference).
- **H61, falling back and the deaths that start a fall (his):**
  - first half, quick deaths after a fall back: **holds** on three pools of teams that fell back after something went wrong (+0.64 deaths in
    60 s; bursts and pressure, not spikes); it does not show at a level price with nobody just dead;
  - second half, fewer deaths that start a losing slide, at level prices (473 moves home, 631 stays): **leans** (a fall's first death in 180 s
    9.7% against 17.3%, held -6.3);
  - the retreat from the stand or beyond (127 against 334): **leans** (7.9% against 18.3%; -6.8 held, -10.3 with kinds and strength held;
    inside one guild -3.2, not clear), with its cost counted (kills, the stand, a boost, an NPC);
  - the short step from the own backside or half (336 against 127): **no difference** on that death; it costs an NPC and kills.

## How these were measured

Read only, on stored batch 18: the 1,007 counted matches, main's engine of 5 December (the `flagcount` worktree at b4d882f6 for C28, C29 and
C31; the `c27-set2` worktree, which holds `Energy.pool`, for C27 and C33). Nothing was fitted and nothing ran on GitHub. No sealed field was
read and no report wording was written. Of `data/situations/set-2.json` only the situations each builder checked were opened.

The specification was Fable Analysis 19's (`fa19-spec-set2-tests.md`, notes folder), amended by Fable Analysis 20 (`fa20-batch-read.md`,
Decision 4) and 22 (`fa22-batch-read.md`, Part 2 C). Each hypothesis is set out in paraphrase; his own words are in DIRECTION, "From his marks
on set 2".

Common rules (C19's rule, as in `hypotheses-6.md`):
- **Holds** needs all three: the 90% range from 300 draws of whole matches is clear of 0; the difference lies beyond the range from 200
  shuffles of the label inside the held cells ("no information"); the same team inside one match agrees in sign.
- **Leans** is one of the first two. **Too few** is under 100 a side or under 30 matches.
- For rates counted by the second, "enough" is 3,000 main-fight seconds and 30 matches a side (Fable Analysis 22, answer A1); events are
  printed beside. Shares of events (a kill share of attempts) stay counted in events.
- A resign's and the 28:00 end's deaths are out (`Moments.over`). Kill attempts are the engine's three: a spike, a burst on a hurt player,
  pressure. "Three together" is three or more big hits inside 0.5 s. A backline monk is told by his bar (`common.monk_kind`, R-698).
- The kind of build is the final one (C33's `final_rows.json`, the same as `data/build_kinds.json`): pure spike (invoke and Word of Censure
  apart), balanced spike, 8v8 pressure (AoD train and hexway apart), split (dual ele and 4/4 apart), balanced; the 8v8 grouping (pure spike
  with 8v8 pressure) an extra row; "other" and Singust left out and counted. "Firm teams" are those whose kind is told firmly.
- Every definition was checked by eye on ten cases; ten cases a side were drawn with link and time.

**One fault found after the first read (C33, job 3).** In 12 team-matches a team killed its own players before the match clock (minion bomb
and physical-way teams; 22 deaths at -53 to -28 s). C27's base read those players as dead from 0:00 for up to 1,200 s: 4,108 seconds of "a
backline monk dead" (7.2%), nearly all on one side of H51. Mended (`base2.npz`); H50 and H51 below give the mended figures. The same fault was
then swept through every kit script (job J1, read by Fable Analysis 23): no other filed verdict moved.

Scripts and full outputs are kept beside the session notes (`hypotheses-kit/c27/`, `c28*`, `c29*`, `c31/`, `c32*`, `c33fu/`, `j3/`), not in
the repository. **Not recovered for this page:** the full tables those outputs hold (every kind and every cut) were not opened; only what the
builders' pages carry is here. Where a page names its ten cases a side only by file, that is said under the hypothesis.

## H49. A team two of its damage dealers down

**The hypothesis.** A pure spike build with two of its spikers dead is "never going to score kills", so it sits in its pit until the base
res; it keeps a far smaller share of its full rate than any other kind, and balanced spike sits between (set 2, situation 3).

**Verdict.** Holds as a fact of every kind: two down, every kind keeps about an eighth of its kills. The contrast with other kinds is not
shown on kills. On attempts, pure spike keeps fewer than 8v8 pressure and split (holds, by the seconds). Balanced spike is not between.

**Count.** One row a team-second at the main fight, 0:00 to the end less 90 s: 1,263,190 rows, the state read one second before the events
in it. Damage dealers dead: the team's players who are not backline monks by bar (a Word of Censure monk counts as damage, R-1036,
R-1037), none, one, two or more. Attempts: spikes 8,039, bursts on a hurt player 14,494, pressure 9,827; three together 1,701. Deaths
8,680. Held: the defenders alive, each side's backline monks alive, the minute in fives.

Raw rates a minute at the main fight, all teams (by none / one / two or more dead):

| kind | seconds | attempts | three together | kills |
|---|---|---|---|---|
| pure spike | 82,250 / 6,703 / 3,186 | 2.906 / 1.978 / 0.320 | 0.721 / 0.367 / 0.075 | 1.085 / 0.671 / 0.132 |
| - invoke | 56,689 / 4,609 / 2,026 | 3.027 / 2.161 / 0.267 | 0.433 / 0.156 / 0.030 | 0.949 / 0.742 / 0.089 |
| - Word of Censure | 22,196 / 2,079 / 1,160 | 2.625 / 1.587 / 0.414 | 1.476 / 0.837 / 0.155 | 1.352 / 0.519 / 0.207 |
| balanced spike | 148,545 / 8,716 / 2,975 | 2.344 / 0.764 / 0.282 | 0.215 / 0.062 / 0.000 | 0.631 / 0.089 / 0.061 |
| 8v8 pressure | 105,384 / 10,665 / 5,358 | 2.089 / 1.013 / 0.482 | 0.001 / 0 / 0 | 0.565 / 0.180 / 0.045 |
| - AoD train | 63,702 / 5,985 / 2,477 | 1.832 / 0.602 / 0.242 | 0 / 0 / 0 | 0.506 / 0.110 / 0.024 |
| - hexway | 41,682 / 4,680 / 2,881 | 2.482 / 1.538 / 0.687 | 0.001 / 0 / 0 | 0.656 / 0.269 / 0.062 |
| split | 102,023 / 13,191 / 5,315 | 0.856 / 0.373 / 0.237 | 0.008 / 0 / 0 | 0.255 / 0.077 / 0.023 |
| balanced | 606,326 / 60,840 / 23,868 | 1.432 / 0.555 / 0.158 | 0.010 / 0.001 / 0 | 0.353 / 0.096 / 0.028 |
| 8v8 grouping | 187,634 / 17,368 / 8,544 | 2.447 / 1.385 / 0.421 | 0.317 / 0.142 / 0.028 | 0.793 / 0.370 / 0.077 |

Left out and counted: other 72,112 s in 106 matches; Singust 5,733 s in 11; other pure spikes (Rangerspike, Rit/Para) 3,380 s in 7.

The share kept (rate two down over rate at none, held):

| kind | attempts kept | three together kept | kills kept | one dead: attempts / kills kept |
|---|---|---|---|---|
| pure spike | 0.12 | 0.07 | 0.13 | 0.67 / 0.63 |
| - invoke | 0.10 | 0.06 | 0.13 | |
| - Word of Censure | 0.15 | 0.09 | 0.16 | |
| balanced spike | 0.15 | 0.00 | 0.13 | 0.36 / 0.17 |
| 8v8 pressure | 0.24 | | 0.11 | |
| split | 0.32 | | 0.15 | |
| balanced | 0.13 | | 0.11 | |

The prediction, pure spike against each kind (matches; events; seconds on the fewer side, from C33's job 1):

| contrast | outcome | pure spike less the other (90%) | matches; events; seconds | verdict (events / by the seconds) |
|---|---|---|---|---|
| v balanced spike | attempts | -0.03 (-0.15 to +0.06) | 65 / 70; 17 / 14; 3,186 / 2,975 | too few / too few |
| v 8v8 pressure | attempts | -0.12 (-0.25 to -0.03); inside one match -0.25 | 65 / 85; 17 / 43; 3,186 / 5,358 | too few / **holds** |
| v 8v8 pressure | kills | +0.01 | 65 / 85; 7 / 4 | too few / no difference |
| v split | attempts | -0.20 (-0.36 to -0.07); inside one match -0.40 | 65 / 92; 17 / 21; 3,186 / 5,315 | too few / **holds** |
| v split | kills | -0.03 | 65 / 92; 7 / 2 | too few / no difference |
| v balanced | attempts / kills | -0.01 / +0.02 | 65 / 395; 17 / 63; 3,186 / 23,868 | too few / no difference |
| balanced spike v each | attempts and kills | -0.09 / -0.17 / +0.02 | balanced spike has 2,975 s two down | too few |

- Firm teams: the same verdicts on every row. On the mended base (C33): the prediction's rows unchanged; two minor rows move from holds to
  leans (8v8 pressure's kills after a fast spike, split's three-together attempts).
- No cell is too few on matches alone: every cell too few by the seconds is also short of 3,000 seconds.

**Ten cases a side.** Pure spike two or more down: 164 stretches in 65 matches; none dead: 1,824. Examples on the page (the ten are in
`out_cases.txt` in the kit, not copied here):
- [d743cea3 4:54](https://gvg.report/report/d743cea3-7d2a-5335-a809-8a68fdff8cef#map): Paragon and a Word of Censure monk dead, 7 v 8.
- [9058fd45 7:08](https://gvg.report/report/9058fd45-ae2a-565c-acd9-22836be9d45d#map): Dervish, Air Ele and a backline monk dead, 4 v 7.
- [0fa9dabf 19:08](https://gvg.report/report/0fa9dabf-c930-5951-af44-57c47abe58c4#map): Fire Ele and two Air Eles dead, 4 v 6.
- None dead: [63227475 3:15](https://gvg.report/report/63227475-cb33-502a-a39b-c255a58a061a#map) (98 s, 3 attempts);
  [2df9b7fd 12:32](https://gvg.report/report/2df9b7fd-823e-5df7-ad4e-192612cd9249#map) (83 s, 4 attempts).

**Not checked.**
- The count is any two players dead who are not backline monks, not "two of the spikers". H49 on the spikers alone (players carrying the
  build's signature skill) is a cut left (TEST-QUEUE section 6).
- Whether a pure spike two down stops trying because it cannot kill or because it rightly chooses not to: the matches cannot say.
- On events every two-down cell is under 100 a side; only the seconds reading gives verdicts.

## H50. A two-monk build as its damage dealers die

**The hypothesis.** A spike build has two backline monks, so part of its defence is its offence: a two-monk team climbs more in own deaths
as its damage dealers fall than a three-monk team (set 2, situation 3).

**Verdict.** No difference. Closed: too few within a kind, for good on these matches.

**Count.** The climb is own deaths a minute two or more down less at none, held as in H49. "Two against three" is the stored backline count
of the line-up, not the kind.

| contrast | two / three | difference (90%) | matches; events; seconds (two / three) | verdict |
|---|---|---|---|---|
| all kinds, first base | 0.675 / 0.450 | +0.225 (-0.323 to +0.767); inside one match -0.024 | 136 / 584; 233 / 790; 7,083 / 35,565 | leans / leans |
| **all kinds, mended base** | | **-0.026 (-0.652 to +0.564)** | | **no difference** |
| all kinds, ratio | 1.526 / 1.514 | +0.012 | | no difference |
| all kinds, after a fast spike | 0.106 / 0.068 | +0.038; inside -0.069 | | no difference |
| all kinds, no fast spike | 0.569 / 0.383 | +0.187; inside +0.045 | | no difference |
| 8v8 pressure | | +0.514 | 46 / 45; 97 / 60; 2,527 / 2,831 | too few |
| split | | -0.525 | 17 / 77; 7 / 82; 772 / 4,405 | too few |
| balanced | | -1.022 | 24 / 374; 35 / 517; 1,239 / 22,629 | too few |

- The first "leans" came from the minion bomb teams' damage dealers wrongly read as dead before the clock; mended, it is gone. Firm teams
  were already no difference.
- Within pure spike and balanced spike there is nothing to compare: pure spike has 127 two-monk matches against 15 three-monk; balanced spike
  5 against 207. Nearly every two-monk team is a pure spike or a hexway, so H50 and H49 overlap.

**Ten cases a side.** Listed in `out_cases.txt` in the kit; not on the page and not copied here.

## H51. A team short a backline monk, by what it is fighting

**The hypothesis (as he amended it).** Missing a backline monk hurts a lot against a pressure or burst build, much more than against a spike
build. His words: a monk "dead OR AWAY is going to take fewer deaths in 8v7 fights than a backline monk dead in 8v7 fights against pressure
build, but I may have made that too restrictive so test a few options" (set 2, situation 4).

**Verdict.**
- A backline monk **dead** costs more against 8v8 pressure than against balanced spike (holds), split (leans) and pure spike (leans; clear in
  September only); no more than against balanced (no difference), which fits his own picture of balanced.
- A monk **away and not carrying**: no cost seen against pressure or balanced. **Away carrying the flag**: too few. **Exactly 7 v 8**: too few.
- Teams choose when their monk is away, so "no cost seen" is not "safe".

**Count.** The cost is the team's own deaths a minute while short, less its rate with all its backline monks at the fight in the same match:
the team-match is the held cell, so strength is held and the inside-one-match test is met by construction. Fight (b): fewer backline monks
there than in the line-up, their damage dealers there at least the team's heads. Missing is dead, away (alive but coded off the main fight)
or either.

**First reading, held on the team-match only** (fight (b), missing either; mended base in the last column):

| contrast | cost X / Y (first base) | X less Y (90%) | matches; events; seconds | verdict | mended |
|---|---|---|---|---|---|
| against pressure v pure spike | 0.919 / 0.014 | +0.905 (+0.541 to +1.281) | 130 / 144; 204 / 342; 7,749 / 15,374 | holds | +0.849, holds |
| against pressure v balanced spike | 0.919 / -0.125 | +1.044 (+0.642 to +1.433) | 130 / 138; 204 / 180; 7,749 / 13,034 | holds | +0.933, holds |
| against pressure v split | 0.919 / 0.436 | +0.483 (+0.142 to +0.858) | 130 / 120; 204 / 110; 7,749 / 7,805 | holds | **+0.427 (-0.006 to +0.785), leans** |
| against pressure v balanced | 0.919 / 0.852 | +0.066 | 130 / 508 | no difference | +0.012, no difference |
| against pure spike v balanced | 0.014 / 0.852 | -0.838 | 144 / 508 | holds | -0.836, holds |
| against AoD train v hexway | 0.585 / 1.281 | -0.696 | 73 / 60 | too few / leans | -0.596 |

**Second reading, the head difference held as well (-3 to +3)**, with the 4,108 faulty seconds taken out (C33) and the mended base beside:

| missing | contrast | first base | without the fault (90%) | matches; events; seconds | verdict | mended |
|---|---|---|---|---|---|---|
| either | pressure v pure spike | +0.353 | +0.323 (-0.092 to +0.834) | 161 / 162; 311 / 426; 25,728 / 21,730 | no difference | +0.323 |
| either | pressure v balanced spike | +0.280 | +0.238 (+0.088 to +0.376) | 161 / 185 | holds | +0.224, holds |
| either | pressure v split | +0.313 | +0.284 (+0.088 to +0.495) | 161 / 164 | holds | +0.284, holds |
| either | pressure v balanced | +0.062 | +0.032 | 161 / 732 | no difference | |
| **dead** | pressure v pure spike | +0.744 | **+0.623 (-0.052 to +1.307)** | 100 / 123; 186 / 217; 4,190 / 5,974 | no difference (Fable: **leans**) | +0.616 |
| **dead** | pressure v balanced spike | +1.439 | **+1.258 (+0.677 to +1.840)** | 100 / 136; 186 / 127; 4,190 / 6,378 | **holds** | +1.188, holds |
| **dead** | pressure v split | +1.038 | **+0.940 (+0.036 to +1.798)** | 100 / 87; 186 / 60; 4,190 / 3,547 | **leans** | +0.933 |
| **dead** | pressure v balanced | +0.279 | +0.158 | 100 / 446 | no difference | |
| dead, no fast spike | pressure v balanced spike / split / pure spike | | +0.944 / +1.010 / +0.474 | | holds / holds / no difference | |

Fable Analysis 23 reads "dead, pressure against pure spike" as **leans**: the gap is the same size as before (+0.62), its range just reaches
0, the first reading across teams still holds (+0.85), and by month it was clear in September only.

The cost of a monk dead against each kind, as put to him (first base; mended: 8v8 pressure +0.73, the rest about the same):

| the other team is | extra own deaths a minute, a backline monk dead |
|---|---|
| 8v8 pressure | +0.85 (mended +0.73) |
| balanced | +0.57 |
| pure spike | +0.11 |
| split | -0.19 |
| balanced spike | -0.59 |

**Away, cut in two (C33, job 3 (b)):**

| missing | contrast | cost X / Y | X less Y (90%) | matches; events; seconds | verdict |
|---|---|---|---|---|---|
| away carrying | pressure v pure spike | -0.290 / 0.162 | -0.452 | 51 / 53; **1** / 27; 1,661 / 1,641 | too few |
| away carrying | pressure v balanced spike / balanced / split | | -0.117 / -0.169 / +0.032 | 1 own death on the pressure side | too few |
| away not carrying | pressure v pure spike | -0.046 / -0.568 | +0.521 (+0.020 to +1.155) | 125 / 132; 98 / 136; 19,001 / 12,789 | holds by the seconds, from the low pure spike figure, not a cost against pressure |
| away not carrying | pressure v balanced spike | -0.046 / -0.136 | +0.090 | 125 / 151 | no difference |
| away not carrying | pressure v balanced | -0.046 / -0.032 | -0.014 | 125 / 692 | no difference |
| away not carrying | pressure v split | -0.046 / -0.241 | +0.195 (+0.023 to +0.379) | 125 / 164 | leans |
| away not carrying | pure spike v balanced | -0.568 / -0.032 | -0.535 (-1.236 to -0.029) | 132 / 692 | holds |

- Against pure spike, a team with a monk away and not carrying takes fewer deaths than with all its monks there (-0.57 a minute).
- Firm teams: the same verdicts in every version. Fight (a), exactly 7 v 8: too few on seconds in every cell (59 to 1,346 s).

**Ten cases a side** (H51 against pressure, 7 v 8 with a monk dead or away, and the base): listed in `out_cases.txt`, not on the page. On
the page, for the fault and the away cut:
- The fault: [5f380eb5](https://gvg.report/report/5f380eb5-7b0f-5b35-acbd-b82c08e02750#map) at 0:39, a backline monk dead at -48.1 s read
  dead for 326 s; [d26a7f5c](https://gvg.report/report/d26a7f5c-428f-5b34-a25c-11b4dcb407be#map), 1,200 s.
- Away carrying (1,009 stretches): [862d6629 20:48](https://gvg.report/report/862d6629-38f3-5359-a885-0285354ce534#map) (7 v 8, one own
  death); [773967ee 18:56](https://gvg.report/report/773967ee-0700-53f9-a9eb-b80aa0e8ae05#map) (42 s);
  [ee3a719f 15:43](https://gvg.report/report/ee3a719f-bd1a-561d-a5b5-57cae6999c1f#map) (67 s at 6 v 8);
  [e9b8486c 20:30](https://gvg.report/report/e9b8486c-7ef2-5f6c-a4a4-01cc729c9afd#map) (4 v 6); six more in `out_c33_cases.txt`.
- Away not carrying (13,709 stretches): [51e3dd35 14:54](https://gvg.report/report/51e3dd35-03b1-5cc3-afb9-08d363872074#map) (5 v 7, two
  own deaths); [ecf3315b 12:50](https://gvg.report/report/ecf3315b-bcef-5dd1-a7e1-6afe043ac073#map) (70 s at 3 v 4); eight more in the file.

**Not checked.** The no-fast-spike part could be split only against split and balanced spike; the other contrasts are too few in
no-fast-spike deaths. Fight (c) one down and two or more down, dead and away apart, are in `out_h51.txt` only and not recovered here.

## H52. Their boost and a spike build's kills

**The hypothesis.** If they boost, it significantly decreases a spike build's chance to kill (set 2, situation 5). Read two ways: (a) the
kill share of three-together attempts by the target's morale; (b) the team's kills a minute in the three minutes after the other team's
boost lands against the three before.

### H52 (a): three hits together, by the target's morale

**Verdict.** Holds: on a target at +10%, three together kill 12 points less often than at 0 (all kinds); on one at -16 to -30%, 23 points more.
This corrects what he had been told from H2 ("a boost gives no protection"): that was counted on every spike the engine names, which takes in
slower ones.

**Count.** 2,080 three-together attempts, 1,010 killed. Held: attackers and defenders at the main fight, whether the target is a backline
monk, the minute in fives. Only the spike kinds make three-together attempts (8v8 pressure made one, split 19).

Kill share by the target's morale:

| attacking kind | +10 | +1 to +9 | 0 | -1 to -15 | -16 to -30 | below -30 |
|---|---|---|---|---|---|---|
| pure spike | 29% of 141 | 31% of 26 | 48% of 601 | 63% of 315 | 74% of 145 | 81% of 74 |
| - invoke | 22% of 50 | 12% of 8 | 41% of 268 | 60% of 109 | 64% of 58 | 74% of 23 |
| - Word of Censure | 33% of 91 | 39% of 18 | 51% of 310 | 64% of 197 | 82% of 82 | 85% of 47 |
| balanced spike | 25% of 72 | 0% of 3 | 36% of 344 | 47% of 132 | 60% of 43 | 73% of 26 |
| balanced | 26% of 27 | 50% of 2 | 25% of 68 | 73% of 22 | 0% of 1 | 100% of 4 |

| kind | band against 0 | held difference, points (90%) | no information | inside one match | attempts | verdict |
|---|---|---|---|---|---|---|
| pure spike | +10 | -9.8 (-25.2 to -3.5) | -10.7 to +10.1 | -12.5 | 122 / 459 | leans |
| pure spike | -1 to -15 | +17.0 (+8.0 to +23.5) | -7.2 to +5.6 | -10.3 | 291 / 589 | leans |
| pure spike | -16 to -30 | +23.0 (+13.4 to +31.8) | -11.7 to +8.9 | +10.2 | 133 / 534 | holds |
| pure spike | below -30 | +35.5 (+21.0 to +43.4) | -16.0 to +12.3 | +16.7 | 62 / 328 | too few |
| balanced spike | -1 to -15 | +6.2 | | -17.5 | 123 / 309 | no difference |
| **all kinds** | **+10** | **-12.0 (-20.4 to -4.2)** | -8.7 to +5.9 | -11.9 | 228 / 840 | **holds** |
| all kinds | -1 to -15 | +16.9 | | -11.1 | 460 / 1,007 | leans |
| **all kinds** | **-16 to -30** | **+23.4 (+13.3 to +33.9)** | -10.1 to +6.5 | +18.0 | 185 / 912 | **holds** |
| all kinds | below -30 | +34.4 | | +2.0 | 96 / 667 | too few |

Firm teams: all kinds +10 -12.2 (holds), -16 to -30 +22.6 (holds); the rest the same.

**Cases on the page** (short ids, as given; the full links are in `out_cases.txt`, not copied):
- Morale +10 (246 attempts): 33dab8e5 14:46, Men invoke on a Word of Censure monk, killed; 336d3897 17:53, MBP on 8 Monk, killed at 8 v 6.
- Below -30 (104): 349561f3 12:00, BcS balanced spike on the AoB Derv at -43, killed; f30bb176 20:52 and 18:50, cope Word of Censure on the
  AoB Derv at -50 and -39, killed both times.

### H52 (b): kills a minute before and after their boost

**Verdict.** Closed as read. Most of the first result (kills rose after the boost for every kind) is the minute: teams with no boost against
them gain +0.12 kills a minute over the same six match minutes. Against that control: all kinds -0.037 (leans); balanced spike -0.125
(holds); 8v8 pressure +0.102 (leans the other way); pure spike too few, for good.

**Count.** 1,700 landed boosts with 180 s before and after inside the match (1,694 with a control; six Singust boosts had none). First
reading, the boosted-against team's own change:

| kind (boosted against) | boosts / matches | kills a minute before / after | after less before (90%) | verdict |
|---|---|---|---|---|
| pure spike | 85 / 40 | 0.400 / 0.537 | +0.137 (-0.008 to +0.296) | too few |
| balanced spike | 161 / 59 | 0.263 / 0.273 | +0.010 | no difference |
| 8v8 pressure | 197 / 69 | 0.222 / 0.415 | +0.193 (+0.104 to +0.279) | holds |
| split | 177 / 71 | 0.168 / 0.228 | +0.060 | holds |
| balanced | 922 / 345 | 0.152 / 0.218 | +0.067 | holds |
| all kinds | 1,700 / 578 | 0.180 / 0.262 | +0.083 (+0.063 to +0.106) | holds |

Against the boosting team's own change and a control (every team of the same kind in another match over the same six match minutes, with no
boost of its other team in them):

| kind | boosting team's change | (i) the two changes' difference | control's change | (ii) change less control (90%) | verdict |
|---|---|---|---|---|---|
| all kinds | +0.057 | +0.025 | +0.120 | -0.037 (-0.058 to -0.013) | leans |
| 8v8 grouping | +0.014 | +0.162 | +0.107 | +0.069 (-0.001 to +0.135) | no difference |
| pure spike | +0.082 | +0.055 | +0.129 | +0.008 (-0.141 to +0.170) | too few |
| **balanced spike** | **+0.205** | -0.195 | +0.135 | **-0.125 (-0.171 to -0.062)** | **holds** |
| 8v8 pressure | -0.015 | +0.208 | +0.091 | +0.102 (+0.012 to +0.188) | leans |
| split | +0.024 | +0.036 | +0.098 | -0.038 (-0.090 to +0.019) | no difference |
| balanced | +0.047 | +0.020 | +0.128 | -0.061 (-0.082 to -0.037) | leans |

- Firm teams: the same but balanced (-0.047, leans) and all kinds (-0.024, no difference).
- Read with (a): a boost costs a build that kills by spikes and bursts, and does not cost a pressure build.

**Cases on the page** (boosts against balanced spike): [70fad44b 9:19](https://gvg.report/report/70fad44b-559e-58ec-a8b8-c26386fcc533#map),
Men's AoD train boosts against One, which kills 0 before and 0 after while Men kills 8 and 9;
[2bd43b13 14:42](https://gvg.report/report/2bd43b13-b0d7-5fe4-ab0c-32897209152f#map), hdm against One, hdm kills 1 then 6;
[f768ce91 3:02](https://gvg.report/report/f768ce91-9695-59fd-a587-597a8615c3c9#map), Crew against TFS, TFS kills 4 then 1; seven more in
`out_c33_cases.txt`. Pure spike boosted against (short ids): 33dab8e5 4:13, BcS kills 0 before, 7 after; d016987b 3:59, OG kills 1 before, 0
after, with 17 own deaths after.

**Not checked.** Each row reads what follows a boost, not what the boost causes; the strength gap is not held.

## H53. A backline monk dead away from home: fall back

**The hypothesis.** With a backline monk dead away from home and no res, fall back; most of all with the base res 20 s or under (set 2,
situations 1 and 4).

**Verdict.**
- As worded, not supported: moving home goes with more own deaths, not fewer, in every band and cut the data fills.
- That is not a verdict on staying. The teams that stayed were held under the same push and had their monk back sooner. The choice to stay or
  go home is closed as too few (30 stays on the own backside).

**Count.** A backline monk dies at the main fight before the match's end, his team otherwise whole (seven alive), all the other team's backline
monks alive, no res inside 15 s, his group away from its own base and not already at its footmen. 5,650 backline monk deaths; left out:
team under seven alive 3,192, not at the main fight 818, resed inside 15 s 773, group in its own base 296, already at its footmen 47, other
team short of a monk 33, under 20 s left 8, nobody of his group alive at +20 s 11. **Pool: 483 deaths in 365 matches** (461 with 60 s left).

**Moving home** (the test as revised): the first second, within 60 s of the death, from which the group that was with him (the main group a
second before his death, less him, counting only those alive and not dead since) stands in its footmen, own base or own pit for 3 s running.

| band | to footmen / base | cases (matches) | own deaths 60 / 90 / 180 s | kills 60 / 180 s | our flag in 90 s | their boost stopped | our NPCs lost 90 s | own morale sum 90 s |
|---|---|---|---|---|---|---|---|---|
| inside 10 s | 18 / 43 | 61 (60) | 2.59 / 3.15 / 4.93 | 0.20 / 0.72 | 0.15 | 0.11 | 1.66 | -52.8 |
| 10 to 20 s | 23 / 46 | 69 (69) | 2.32 / 2.94 / 3.94 | 0.00 / 0.35 | 0.22 | 0.20 | 1.29 | -54.6 |
| 20 to 40 s | 27 / 92 | 119 (110) | 2.39 / 2.94 / 4.62 | 0.08 / 0.62 | 0.19 | 0.19 | 1.03 | -49.3 |
| 40 to 60 s | 13 / 40 | 53 (51) | 2.55 / 3.21 / 4.55 | 0.04 / 0.40 | 0.26 | 0.21 | 0.83 | -53.6 |
| not inside 60 s | | 138 (127) | 1.46 / 1.93 / 2.99 | 0.22 / 0.78 | 0.42 | 0.40 | 0.41 | -32.8 |
| group dead first | | 21 (21) | 4.86 / 5.43 / 6.95 | 0.14 / 0.48 | 0.00 | 0.00 | 1.33 | -83.2 |

Deaths before the move decide how this can be read:

| band | another own death before the move | own deaths before the move | own deaths in the 60 s after the move itself |
|---|---|---|---|
| inside 10 s | 26% | 0.31 | 2.41 |
| 10 to 20 s | 64% | 0.94 | 1.75 |
| 20 to 40 s | 82% | 1.42 | 1.50 |
| 40 to 60 s | 79% | 2.13 | 1.30 |
| not inside 60 s (first 10 / 20 / 40 / 60 s) | 19% / 40% / 54% / 61% | 0.23 / 0.62 / 1.13 / 1.46 | |

| comparison | result | verdict |
|---|---|---|
| moved home inside 60 s (302) against not (138) | own deaths held +0.81 / +0.85 / +1.19 in 60 / 90 / 180 s | holds against the prediction; a timing count, not the choice |
| inside 10 s (61) against not inside 60 s (138), the band nearly free of earlier deaths | 2.59 against 1.46 in 60 s, held +0.93 (+0.42 to +1.42) | too few (61; only 4 team-matches with both) |
| 20 to 40 s against not | +0.81 / +0.84 / +1.40 | leans |
| to the base (221) / to the footmen (81) | base: +0.76 deaths in 60 s, fewer kills, fewer flags in, more NPCs lost | base holds; footmen too few |
| by base res band (20 s or under 47 / 31) | 2.15 against 1.06 deaths in 60 s | too few in every band |
| other results, 90 s | our flag in -0.27; their boost stopped -0.25; our NPCs lost +0.80; own morale -14.7; their morale +9.6; kills in 60 s -0.10 | holds, all six; their flag in -0.10 leans |
| the first reading (fell back by +20 s against stayed), superseded | own deaths +0.06 / +0.07 / -0.11 | no difference |

**Who could stay** (C31b, job 2; counts, no test), by where the group stood a second before:

| where the group stood | band | deaths (matches) | resed by a skill in 60 s | their group on our side +15 s / +30 s | own deaths 60 / 180 s |
|---|---|---|---|---|---|
| own side | home inside 10 s | 53 (52) | 25% | 100% / 98% | 2.64 / 5.25 |
| own side | home 10 to 60 s | 85 (76) | 16% | 87% / 94% | 2.42 / 4.07 |
| own side | not home inside 60 s | 30 (29) | 33% | 87% / 83% | 1.23 / 3.50 |
| the stand | home 10 to 60 s | 63 (57) | 17% | 44% / 81% | 2.52 / 5.19 |
| the stand | not home inside 60 s | 33 (31) | 55% | 9% / 18% | 1.36 / 2.42 |
| their side | home 10 to 60 s | 71 (64) | 4% | 27% / 68% | 2.20 / 3.94 |
| their side | not home inside 60 s | 67 (63) | 25% | 21% / 24% | 1.69 / 3.15 |

- On the own backside the stays were held under the same push: after a home move the other team followed into our base (25 of 53 in it at
  +15 s); after a stay it stood facing our group on our backside.
- The stays had the monk back sooner: base res due in a median 43 s against 75 s; back inside 20 s by base res or by a skill inside 60 s, 18 of
  30 against 18 of 53. A ready res in reach at the death: 17 of 30 against 35 of 53, not more often.
- Inside each band deaths go with how fast the monk came back: stays with the monk back fast 1.00 own deaths in 60 s, other stays 1.58; home
  inside 10 s with the monk back fast 2.00, other home moves 2.97.

**Cases.** C28's ten a band are in `results/c28.txt` (not copied). On the pages:
- A pass, not a stop: Team 2:00, [1a97aef4](https://gvg.report/report/1a97aef4-5562-538c-a9e8-90d5fe7efce6#map) (touched its footmen at +7 s,
  in the field again by +11 s). Slow walks counted as staying: Crew 1:28, QenK 5:36 (no links on the page).
- Stays with the monk back fast: [22f1796e 1:25](https://gvg.report/report/22f1796e-b583-5b05-a92c-717224213e39#map) (TFS, resed at 1:50, no
  deaths); [cbb9f741 3:33](https://gvg.report/report/cbb9f741-7392-5556-a572-fe98934102da#map) (DUM, resed at 3:49, no deaths);
  [8c126413 5:58](https://gvg.report/report/8c126413-c7c8-5013-a905-5d440ccd4008#map) (TFS, base res in 1 s).
- A stay with no quick res: [45a78828 4:24](https://gvg.report/report/45a78828-077f-5a83-aff6-8fd8c98da280#map) (DUM, base res in 96 s; three
  deaths in 60 s).
- Home inside 10 s: [d93289f2 3:29](https://gvg.report/report/d93289f2-9328-53a3-ae4a-3a7c5464b2ba#map) (hook; all eight of the other team in
  its base at +15 s; five deaths); [4e85c33c 1:19](https://gvg.report/report/4e85c33c-5c4f-5442-a71d-78dd002948df#map) (TFS; six deaths).
- Followed into the base and losing players there (Fable Analysis 20's read):
  [13bbd90b from 11:02](https://gvg.report/report/13bbd90b-447d-58ff-ad9b-68f14cefa564#map) (push: seven at the backside, four in the pit by
  11:25, one left by 11:43).
- All 30 stays and ten home moves are in `results/c31_stay.txt` (not copied).

**Not checked.** No "chosen or driven" cut is made (his word). The 3 s hold can catch a pass through the footmen; some slow walks home count as
staying.

## H54. A flag in hand at the stand when the monk dies: cap first

**The hypothesis.** A flag in hand at the stand is capped first; with both flags there, cap second (set 2).

**Verdict.** Too few.

**Count.** 42 cases in 41 matches: one of ours carries our flag within the stand's range (1,500) at the death (H53's pool).

| side | cases | fell back by +20 s | own deaths in the 20 s round the cap | our flag in 90 s | their flag in 90 s | own deaths 60 s | kills 60 s |
|---|---|---|---|---|---|---|---|
| capped within 10 s | 22 (21 m) | 27% | 1.45 | 1.00 | 0.73 | 2.27 | 0.14 |
| not capped within 10 s | 20 (20 m) | 10% | 1.35 | 0.50 | 0.80 | 2.15 | 0.05 |

- In the 22 caps (0 to 9 s after the death) the group then stayed in 16 and fell back in 6 (5 after the cap).
- **Both flags at the stand** (14 cases): in 7 the team that lost its monk never capped within 60 s and the other did; where both capped (7),
  the second capper held the stand 30 s later every time, which follows almost from what a cap is.

| match | team | death | we capped | they capped | the second capper |
|---|---|---|---|---|---|
| [0f3510eb](https://gvg.report/report/0f3510eb-c197-5156-a470-dbc2fc94da39#map) | BcS | 16:46 | | 17:14 | |
| [17662751](https://gvg.report/report/17662751-a293-59b0-a656-6e1f3c2bad73#map) | hook | 1:43 | 2:08 | 2:15 | they |
| [25a90723](https://gvg.report/report/25a90723-16b6-533d-a15d-570d9901c8a7#map) | BcS | 5:26 | | 5:29 | |
| [2966a590](https://gvg.report/report/2966a590-a5ee-5ced-a212-686c4e56aa06#map) | Team | 10:51 | 11:07 | 11:04 | we |
| [41bbdce7](https://gvg.report/report/41bbdce7-0931-5a8c-a04b-9fad3c44a431#map) | DUM | 1:15 | 1:16 | 1:19 | they |
| [4f797656](https://gvg.report/report/4f797656-00dc-5206-a6b4-f343360c5ce1#map) | Book | 1:17 | | 1:42 | |
| [94d74d87](https://gvg.report/report/94d74d87-fbd0-5de2-af5b-180902fee866#map) | push | 16:05 | | 16:18 | |
| [a056d87c](https://gvg.report/report/a056d87c-3b63-5f1d-a2f2-723edaed3de6#map) | DUM | 2:32 | | 3:17 | |
| [ad4aaeb2](https://gvg.report/report/ad4aaeb2-5ca6-5a3d-a6bc-cd93a9c1e183#map) | hook | 0:52 | | 0:57 | |
| [bbef1904](https://gvg.report/report/bbef1904-cc55-54a4-aea4-ec0367e0d00b#map) | HC | 8:09 | 8:16 | 8:14 | we |
| [bf17b54e](https://gvg.report/report/bf17b54e-b4e4-50e3-a763-0de82e844800#map) | MBP | 13:59 | 14:08 | 14:06 | we |
| [e13c2198](https://gvg.report/report/e13c2198-c0f1-5b0d-a527-d4cccf82d086#map) | RACK | 8:00 | | 8:07 | |
| [e733bec8](https://gvg.report/report/e733bec8-49db-5f86-a4ed-82d4a17616f4#map) | One | 5:47 | 6:46 | 6:14 | we |
| [efb56ec6](https://gvg.report/report/efb56ec6-4ef7-57bd-a53b-cc0ba78e84a6#map) | hold | 8:33 | 8:35 | 8:41 | they |

**Not checked.** "The team that caps second keeps the stand" over longer spans was not tested.

## H55. Come out again when their runner leaves

**The hypothesis.** After a fall back, come out again when their runner leaves (set 2).

**Verdict.** Too few. No sign that teams time their return on the runner.

**Count.** "Out again": the team's main group, four or more strong, out in the field for 5 s running (the eye check rejected the group that was
with him: by then it is often one or two survivors). "Their runner left": a run of theirs at the second its carrier leaves the base.

| count | value |
|---|---|
| fell back | 130 |
| out again within 240 s of the death | 58 (55 matches); not 72 |
| seconds from the fall back to out again, quartiles | 43, 87, 112 |
| out again within 15 s after their runner left | 6 of 58 (10%); 8% if the return second were drawn at random |
| out again within 20 s after a base res (a comparison) | 13 of 58 (22%); random 17% |

The 60 s after the return, their runner away (22) against not (36): own deaths 0.77 / 0.44, kills 0.23 / 0.31, our flag in 90 s 0.55 / 0.69,
their NPCs 0.27 / 0.28, our NPCs lost 0.41 / 0.47. All too few.

**Cases.** Ten returns read by eye are in `results/c28_returns_eye.txt`; the page names two (RJT 2:32, One 2:24) with no links. Not recovered.

## H56. Their split with no monk, met by as many or more with a monk

**The hypothesis.** Their split of two to four with no backline monk, met by as many or more of ours with a monk: their split players die, our
NPCs are kept, at some cost in flags; then it is pushed on to their pit (set 2, situation 2).

**Verdict.**
- NPCs kept (footmen counted): **holds**. Pit NPCs alone: no difference.
- Fewer of the answerers dead on our ground: **leans**.
- More of the split killed: **no difference**. A cost in flags: **no difference**.
- Pushed on: a count. Followed 42% against 26 to 31%; a follow takes about twice their NPCs and loses almost nobody.
- What the monk himself adds: **too few** (17 answers of as many or more with no monk).

**Count.** 2,282 split records reached a base or pit. Out: a backline monk on them 1,453 (most the 8 Monk alone, 877); five or more on our
ground 123; under 90 s left 99. **Kept 607**: 444 of two, 130 of three, 46 of four. An answerer is one of ours within 1,250 of a split player on
our ground for 3 s or more of the 30 s from the arrival; our main team at home at the arrival is set apart (102).

| answer inside 30 s | cases (matches) | split dead 90 s / 180 s | ours dead on our ground 90 s | our pit NPCs lost 90 / 180 s | our NPCs incl. footmen lost 180 s | our caps / their caps 180 s |
|---|---|---|---|---|---|---|
| as many or more, with a monk | 161 (123) | 0.67 / 0.99 | 0.12 | 0.31 / 0.49 | 1.03 | 1.04 / 1.01 |
| as many or more, no monk | 17 (17) | 0.94 / 1.43 | 0.24 | 0.35 / 0.71 | 1.43 | 1.07 / 1.00 |
| fewer, with a monk | 146 (117) | 0.56 / 0.95 | 0.25 | 0.47 / 0.66 | 1.52 | 1.02 / 0.91 |
| fewer, no monk | 75 (66) | 0.56 / 0.94 | 0.29 | 0.37 / 0.55 | 1.45 | 1.02 / 1.09 |
| nobody | 106 (97) | 0.39 / 0.84 | 0.06 | 0.49 / 0.84 | 2.26 | 1.14 / 1.03 |
| our main team at home (apart) | 102 (83) | 0.28 / 0.59 | 0.39 | 0.18 / 0.46 | 1.08 | 1.10 / 0.98 |

The test: as many or more with a monk, less every other answer (main team at home out); held: fight state third, own and their alive, the minute.

| result | held difference (90%) [compared] | no information | inside one match | verdict |
|---|---|---|---|---|
| their split dead, 90 s | +0.13 (-0.04 to +0.25) [155 v 324] | -0.12 to +0.14 | +0.20 | no difference |
| their split dead, 180 s | +0.01 (-0.13 to +0.22) | -0.17 to +0.17 | +0.20 | no difference |
| ours dead on our ground, 90 s | -0.11 (-0.22 to -0.03) | -0.11 to +0.09 | +0.02 | leans |
| our pit NPCs lost, 180 s | -0.11 (-0.30 to +0.07) | -0.18 to +0.18 | -0.28 | no difference |
| **our NPCs incl. footmen lost, 180 s** | **-0.45 (-0.76 to -0.20)** | -0.28 to +0.31 | -0.58 | **holds** |
| our deaths at the main fight, 90 s | +0.14 (-0.03 to +0.29) | -0.14 to +0.14 | +0.07 | no difference |
| caps ours less theirs, 180 s | -0.05 (-0.15 to +0.05) | -0.11 to +0.11 | +0.28 | no difference |
| kills less own deaths, 180 s | -0.21 (-0.77 to +0.34) | -0.49 to +0.59 | +0.36 | no difference |

- With a monk, as many or more against fewer (149 v 141): ours dead on our ground -0.20 holds; NPCs incl. footmen -0.44 holds; caps ours less
  theirs -0.12 leans (the only sign of his "cost in flags"); split players killed no difference.

Pushed on to their pit (a count; following is a choice made after the result, so it is not held):

| answer | split left | followed within 60 s | their NPCs lost in 90 s, followed / not | followers' deaths in 90 s |
|---|---|---|---|---|
| as many or more, with a monk | 142 | 60 (42%) | 0.80 / 0.38 | 0.02 |
| as many or more, no monk | 14 | 6 (43%) | 0.83 / 0.00 | 0.00 |
| fewer, with a monk | 119 | 31 (26%) | 0.84 / 0.34 | 0.00 |
| fewer, no monk | 67 | 21 (31%) | 0.81 / 0.35 | 0.00 |

**Cases on the page** (ten a side in `results/c29_h56.txt`):
- As many or more, with a monk: [24173655 17:07](https://gvg.report/report/24173655-4544-50ae-a0b2-cad93ab50403#map) (Book's Dervish and
  Ritualist in BcS's base, answered by Monk 4 (WoC), Mesmer and 8 Monk; one split player dead; followed);
  [76b61497 0:31](https://gvg.report/report/76b61497-96ee-5a39-a277-b7be16c608a0#map) (Book's Fire and Air Ele in OG's base, answered by Ranger
  and 8 Monk; one dead; followed); [51bd654c 3:27](https://gvg.report/report/51bd654c-ac93-5d8d-ac8b-047fba53b23b#map) (RJT's Ranger and Mes/A
  in Apes's base, answered by Necromancer, Prot and 8 Monk; one dead; one pit NPC lost).
- Fewer, with a monk (the 8 Monk alone): [1cb73c20 3:11](https://gvg.report/report/1cb73c20-1b06-5b7b-a728-25c7640f8a84#map) (ohno's Water and
  Fire Ele in Fun's base; three pit NPCs lost); [0f3510eb 20:38](https://gvg.report/report/0f3510eb-c197-5156-a470-dbc2fc94da39#map) (BcS's
  Ranger and Mes/A in MBP's base; both dead); [10ee28cd 7:43](https://gvg.report/report/10ee28cd-46c2-5ba6-a52a-1f22783183ca#map) (TFS's Hammer
  and Ranger in BcS's base; nothing lost).
- Nobody: [736d10c5 0:20](https://gvg.report/report/736d10c5-a66b-59c7-a6d6-450714d38e57#map) (hdm's dual ele in Fun's base; two pit NPCs
  lost); [2c764dac 3:55](https://gvg.report/report/2c764dac-d2cb-50e3-a072-6b5b3bb9b633#map) (Team's three in BcS's base; one lost);
  [a44589cc 5:32](https://gvg.report/report/a44589cc-6a77-54f1-a3fc-4df044769e09#map) (Crew's three in Apes's base; none lost).

**Not checked.** Two of ten definition cases were borderline, both from the engine's split record (Men in Dz 14:05, a fight at Dz's front door;
Men in Crew 3:37, read as "nobody" with Crew's main team closing in 20 s). A split with a monk on it was not compared: 877 of the 1,453 such
records have the 8 Monk alone, which reads like a runner counted as a split player (put to Reading as a count, Fable Analysis 20).

## H57. A held team's flag

**The hypothesis.** A team held in its base runs no flag through the team holding it; it fights at its pit after its base res and runs when
they pull out (set 2, situation 8).

**Verdict.** Holds, both parts.

**Count.** 2,073 pinned stretches (`jobs.pinned`, R-434). Of 10,149 flag runs, 193 (in 159 matches) set off while the team was held.

| runs | cases (matches) | runner dead on the run | flag in |
|---|---|---|---|
| through them (held) | 193 (159) | 12% | 70% |
| not held | 9,956 (1,007) | 5% | 84% |

| held alike on | result | held difference (90%) | no information | inside one match | verdict |
|---|---|---|---|---|---|
| own and their alive, minute | runner dead | +5.1 points (+1.1 to +8.9) | -3.2 to +3.7 | +4.3 [161] | **holds** |
| own and their alive, minute | flag in | -9.4 points (-15.3 to -3.3) | -4.6 to +5.0 | -6.1 [161] | **holds** |
| the same and fight state | runner dead | +3.8 (-0.3 to +7.3) | -3.2 to +3.5 | +2.5 | leans |
| the same and fight state | flag in | -7.8 (-14.2 to -2.7) | -4.7 to +4.7 | -3.4 | **holds** |

The runs through them ended: captured 135, returned 49, still out at the end 9.

**After the held team's base res** (835 stretches held at a base res with 120 s or more left): the other team's main team left within 60 s in
30%, within 120 s in 46% (alike whether the held team was eight before the res or waiting on dead). Of 292 with a leave inside 120 s and a later
run of the held team, the runner set off: before they left 79 (27%); 0 to 15 s after 59; 16 to 30 s 49; 31 to 60 s 35; over 60 s 70. At the
team's own rate, chance gives 9% within 15 s and 16% within 30 s; the 37% within 30 s is **+20.5 points** (+15.7 to +25.6; 223 matches).

**Cases on the page** (ten a side in `results/c29_h57.txt`):
- Runs through them: [b37877e9 14:31](https://gvg.report/report/b37877e9-78a5-5f6f-aeaa-9ad5c4b86c23#map) (hook's Dervish runs while held, dies,
  the flag is returned); [137d4b45 6:36](https://gvg.report/report/137d4b45-d222-5cd3-aac5-ed8855f315d4#map) (One's Dervish runs while held and
  captures).
- After the res: [43f2a69e](https://gvg.report/report/43f2a69e-ae28-594c-ad65-7e7c59abb475#map) (res 6:00; True held by chic; chic leaves at
  6:32, True's runner sets off at 6:38); [a44589cc](https://gvg.report/report/a44589cc-6a77-54f1-a3fc-4df044769e09#map) (res 24:00; Apes held
  by Crew; Crew leaves at 24:40, the run starts at 25:09).

**Not checked.** A quarter of held teams ran before the other team left, and in over half the other team was still there two minutes after
the res; whether those early runs were forced was not read.

## H58. Four or fewer alive: where the survivors make their stand

**The hypothesis (as he amended it).** Four or fewer alive making their stand among their pit NPCs have a chance of a come back, and outside
almost none; fewer the fewer NPCs are left; if the other team is already in the pit you are likely to lose (set 2, situation 6).

**Verdict.**
- His two conditions carry the result (counts): the other team already in the pit, 80 to 88% lost within three minutes wherever they stood;
  four or more pit NPCs, 12 to 23% came back; none or one, 0 to 6%.
- His comparison (among the NPCs against outside), with the NPCs left and the other team's place held: no difference on a come back; leans
  worse on a match won.
- The choice itself is closed as not testable: a team home when it falls to four practically never steps out (6 of 671).

**Count.** 1,505 falls to four or fewer from five or more; 4 wipes at that second apart; out: base res under 20 s off 290, under 15 s to the end
92. **Kept 1,119.** Where they fell against where they stood in the next 15 s: fell at home 671 (among the pit NPCs 459, in the base 206,
outside 6); fell outside 448 (back among the NPCs 21, back in the base 99, still outside 328). A come back: no own death from the fall until
the team stands at seven or more again, inside 120 s of the res.

| stand in next 15 s | cases (matches) | wiped before res | match lost before res | come back | pit NPCs lost 3 min | match lost by play 3 min | match won |
|---|---|---|---|---|---|---|---|
| among own pit NPCs | 480 (404) | 23% | 62% | 5% | 1.84 | 84% | 1% |
| in own base, not the pit | 305 (254) | 17% | 45% | 14% | 2.12 | 63% | 5% |
| outside | 334 (280) | 10% | 49% | 13% | 1.93 | 65% | 9% |

His cuts (cases; come back; match won):

| the other team | own pit NPCs | among own pit NPCs | in own base | outside |
|---|---|---|---|---|
| already in our pit | none or one | 141; 1%; 0% | 32; 6%; 3% | 52; 0%; 6% |
| already in our pit | two or three | 151; 3%; 1% | 28; 8%; 0% | 44; 10%; 2% |
| already in our pit | four or more | 78; 12%; 3% | 20; 20%; 10% | 37; 17%; 11% |
| in our base | none or one | 25; 4%; 0% | 18; 0%; 0% | 5 |
| in our base | two or three | 36; 0%; 3% | 31; 10%; 0% | 16; 7%; 19% |
| in our base | four or more | 47; 17%; 4% | 108; 12%; 5% | 70; 21%; 9% |
| not yet there | none or one | 1 | 3 | 12; 25%; 0% |
| not yet there | two or three | 1 | 9 | 16; 7%; 6% |
| not yet there | four or more | 0 | 56; 23%; 9% | 82; 14%; 13% |

| comparison (held on the minute, alive, death penalty) | result | held difference (90%) | verdict |
|---|---|---|---|
| among NPCs less outside | come back | -6.5 (-9.7 to -3.1) [459 v 311] | holds, worse among NPCs |
| the same, NPCs left and the other team's place held too | come back | -3.3 (-7.4 to +0.0) [430 v 207] | no difference |
| the same | come back, none dead 60 s after the res | -3.8 (-7.1 to -0.8) | holds, worse |
| the same | match lost by play, 3 min | +1.8 (-3.8 to +7.7) | no difference |
| the same | match won | -5.2 (-9.9 to -1.4) | leans, worse |
| fell at home: among NPCs less in the base | every result | come back -1.2, lost +6.8, won -0.7, all across 0 [415 v 172] | no difference |
| fell at home: among NPCs less outside | every result | [396 v 6] | too few; closed as not testable |

**Cases on the page** (ten a side in `results/c29_h58.txt`):
- Among the NPCs: [39e9d728 16:59](https://gvg.report/report/39e9d728-9eec-5804-a9cf-14db1ef436c2#map) (DUM, four alive, one pit NPC left, the
  other team in its pit; alive at the res, a death before seven again); [3401bbf1 17:17](https://gvg.report/report/3401bbf1-caab-59fb-a265-14999e1e25d0#map)
  (Crew, three NPCs, the other team in its pit; lost within three minutes).
- In the base: [bca7f248 7:18](https://gvg.report/report/bca7f248-b0a7-5c15-a018-914233c74a70#map) (True, three NPCs, the other team in its
  base; all four alive at the res; a come back).
- Outside: [5f9df5bb 15:03](https://gvg.report/report/5f9df5bb-014e-5494-a552-e66a2dc9794d#map) (OG, four alive out on the map, the other team
  in its base; OG won).

**Not checked.** "Outside" is a team caught out, not one that left its NPCs; "teams of five or six stepping out to meet them at the stand" is
not his line and was not built (Fable Analysis 20).

## H59. Energy hidden on the shield set against denial

**The hypothesis.** From his energy answer (a monk at 0 on a lower set has his energy hidden from denial): a monk who hides energy on his shield
set loses less to energy denial and spends less time very low. The prediction was Fable Analysis's, not his.

**Verdict.** Closed. Monks who hide more spend more time at 12 or under, not less: a monk swaps to his shield set because he is low, so hiding
follows the low energy. The prediction cannot be tested by comparing monks.

**Count.** 42,170 denial landings on backline monks in 949 matches (Mind Wrack 18,510; Energy Surge 11,576; Energy Burn 6,483; Power Leak
2,226; Shame 1,824; Malaise 1,544; Guilt 7). Hidden (showing 0 on a set below his single high): **3,608, 8.6%** (on a shield set 2,578 of
21,043). On hidden landings the skills read 5,214 energy and the engine takes 0, by his mechanic (R-1050). Groups: any hiding (1,280
monk-matches) against none (2,243), held on the other team's denial skills and landings.

| more / less hiding | raw | held difference (90%) | no information | inside one match | verdict |
|---|---|---|---|---|---|
| energy taken a minute alive | 3.90 / 2.94 | -0.379 (-0.605 to -0.174) | -0.207 to +0.230 | +0.859 | leans |
| seconds at 12 or under a minute alive | 1.02 / 0.28 | +0.818 (+0.689 to +0.951) | -0.133 to +0.129 | +0.514 | holds, against the prediction |
| share of read time at 12 or under | 1.7% / 0.5% | +1.4 | | +0.9 | holds, against the prediction |

**Cases on the page** (short ids): eb6aae96 4:53, Mind Wrack on 8 Monk on his single high showing 0 (the skill reads 1, the engine takes 0, a
carried pool of 28.7); deb3087e 10:16, Shame on 7 Monk showing 30 (reads 14, takes 14). The rest are in `out_cases.txt`.

**Not checked.** The order-of-events test (a monk's drain in the 20 s after he swaps down against staying up) was not ordered (TEST-QUEUE
section 6). The pool's fixed single high of 62 (915 of 1,782 monks show 57 on theirs) was later settled as 62 for every monk (R-1075).

## H60. Monk casting efficiency

**The hypothesis.** Off spikes, efficiency matters because energy lasts longer (first worded to him as "a bad day away from spikes is about
monk casting efficiency"; on 5 December he said "a bad day" is not his word). His three doubts on the measure: it depends on how much damage a
team takes; overhealing does not matter much on spikes; a skill like Healing Burst overheals by its nature.

**Verdict.** Closed (Fable Analysis 23).
- Waste can be read fight by fight (count: yes).
- At equal danger (a heal on a healthy player while a team-mate was under half; a prot on a player nobody attacked while a team-mate was
  attacked with no prot): **no difference** in deaths or energy.
- By the whole match on the engine's figure: the efficient team takes more burst and pressure deaths (+0.053 held), because the figure reads
  the damage the team faced; the spike check fails in every version, so this is not read as a verdict on the monks.
- By habit (the guild's figure in its other matches): monks keep their energy up (**holds**), and that shows in no kind of death (**no
  difference**).

**Count, fight by fight (C31).** 1,740,941 heal events of backline monks; missing health read on 97.5%; overheal 30.2% of 78.1 million healed.
Against gvg.report's own totals (25 matches, 146 monks): correlation 0.96 on points, 0.86 on shares; about 80% of their total. 536,079 prot
windows; 31.2% wasted (no hit, nothing aimed, no proc). Windows: main-fight pieces of 120 s; level (40 to 60%) 1,093 team-pieces in 251 matches,
wide (25 to 75%) 3,231 in 430.

| reading | result | verdict |
|---|---|---|
| (a) less waste, more energy at the end, level pool | all three measures | no difference |
| (a) wide pool, prot waste | lower monk at 12 or under +3.2 points with less waste | holds against the prediction; gone with both halves' damage held |
| (b) less waste, fewer burst and pressure deaths, wide pool | wasted energy +0.13, overheal +0.15 a window (more deaths) | holds against the prediction |
| spike deaths, wide pool | -0.03 to -0.06 | holds, small, the other way |
| by the other team's kind | hexway 122 / 33, AoD train 120 / 63 | too few |

**At equal danger (C31b).**

| measure (wide pool) | own deaths, second half | burst and pressure | spike | verdict |
|---|---|---|---|---|
| misplaced heals, all windows | -0.14 | -0.08 | -0.03 | holds, but it is the chance, not the choice |
| misplaced heals, only windows with the chance, the chance held | -0.05 | -0.00 | -0.05 | no difference (spike holds, small) |
| misplaced prots, Shield Guardian in / out | +0.05 / +0.02 | +0.04 / +0.03 | -0.01 / -0.03 | no difference |
| Shield Guardian alone | +0.04 | +0.02 | +0.02 | no difference (lower monk at 28 or under -4.5, holds) |

Level pool (618 guarded windows): nothing.

**By the whole match (C31c, job 2; casting.py's points an energy).** 2,010 team-matches; median 16.5 useful points a point of energy (5% 11.5,
95% 22.4). Efficient (median or over) against less, the other team's kind, their denial, strength and damage taken in fifths held:

| result (a minute of main fight) | raw a / b | all held | verdict |
|---|---|---|---|
| burst and pressure deaths | 0.489 / 0.357 | +0.053 (-0.012 to +0.081) | leans, against the prediction |
| pressure deaths | 0.200 / 0.115 | +0.040 | holds, against |
| spike deaths (the check) | 0.102 / 0.175 | -0.018 | leans (the check fails) |
| burst and pressure, price 25 to 75 | 0.225 / 0.167 | +0.081 | holds, against |

- With each monk placed against his elite's median: burst and pressure -0.016 (no difference), spike -0.035 (holds): the check fails again.
- Healing Burst bars score highest on this figure (21.8; Blessed Light 15.9, Aura of Faith 14.9, Life Sheath 12.3, Shield of Regeneration 11.5).
- **The habit:** a guild's efficiency in half its matches against the other half correlates at 0.66 (40 guilds). Labelled by its other matches
  (1,993 team-matches, 43 guilds), all four held: every death row no difference.

**Energy by habit (J3, 6 December), the last test.** Efficient by habit against less, all four held, eight alive each side:

| figure | lower monk at 28 or under | energy spent a monk-minute | burst and pressure deaths a main-fight minute |
|---|---|---|---|
| gvg.report's overheal share | 16.9% against 21.8%: -5.0 points (-6.1 to -3.1), **holds** | 70.9 against 74.6: -3.7, **holds** | -0.015 (-0.097 to +0.050), no difference |
| the engine's points an energy | 17.0% against 20.1%: -3.1, leans | 71.2 against 74.3: -3.1, holds | -0.023 (-0.081 to +0.024), no difference |

**Cases on the pages.**
- Overheal read by eye (C31, ten, all right): [0625a9e9 7:34](https://gvg.report/report/0625a9e9-a9d5-5d4a-a5c0-8f66d2df5dab#map),
  [cb5a5f57 9:53](https://gvg.report/report/cb5a5f57-be04-5af2-aa60-8114e98e1202#map), [28e88163 4:50](https://gvg.report/report/28e88163-23ea-5bde-a017-049a9db8101f#map),
  [a491d469 8:17](https://gvg.report/report/a491d469-6397-5630-ae5f-c781f6a04caa#map), [365bffbf 13:41](https://gvg.report/report/365bffbf-d72b-56fd-ae1a-6fdf2724a4d4#map),
  [102d8727 27:19](https://gvg.report/report/102d8727-2bd9-5765-aee1-4935fff0e27c#map), [354d49dc 5:17](https://gvg.report/report/354d49dc-0138-5578-a1ac-7bf4282fc96f#map),
  [28e88163 5:24](https://gvg.report/report/28e88163-23ea-5bde-a017-049a9db8101f#map), [e4bd9c29 9:24](https://gvg.report/report/e4bd9c29-b8fe-54bd-a9c0-04de76ac13ac#map),
  [5f9df5bb 16:34](https://gvg.report/report/5f9df5bb-014e-5494-a552-e66a2dc9794d#map). A wasted prot:
  [0a683b06 10:07](https://gvg.report/report/0a683b06-f139-5649-aea9-1b60ab4037e1#map) (Reversal of Fortune on a Hammer, 8 s at 100%).
- Misplaced heals (C31b): [5ad0bc19 9:18](https://gvg.report/report/5ad0bc19-ccbb-50f7-a4b5-3475530562d0#map),
  [a0fae334 10:48](https://gvg.report/report/a0fae334-fc73-546f-aefc-9b8b16607862#map), [3c610121 6:35](https://gvg.report/report/3c610121-1795-52d0-a8d4-e98ad758a844#map),
  [83991db3 14:01](https://gvg.report/report/83991db3-8df8-5d70-a6ee-15aef06f3a8f#map), [566a6ddf 4:48](https://gvg.report/report/566a6ddf-a121-5094-aa53-edfbaedd94b2#map) (a
  self-heal), [50c2ae05 10:26](https://gvg.report/report/50c2ae05-9d23-5a19-a4c6-26b32ecec067#map) (a self-heal). Misplaced prots:
  [7705f6af 12:23](https://gvg.report/report/7705f6af-cdaf-58ca-a8e7-aae663f5168d#map), [cd45824c 6:12](https://gvg.report/report/cd45824c-42c7-56e1-ad83-f8b4d54d3288#map),
  [af756cd3 2:26](https://gvg.report/report/af756cd3-e7c6-5ef2-a156-826ef30ca698#map), [b0bc6175 2:53](https://gvg.report/report/b0bc6175-1d7f-50ad-a9e4-079d885f00a6#map).
- By the match, efficient (time of the team's first burst or pressure death at the main fight):
  [064d60c1 2:48](https://gvg.report/report/064d60c1-c732-562b-a2e3-e0fd8cb3e3ff#map), [0fce6cf8 17:34](https://gvg.report/report/0fce6cf8-5626-53eb-a4d5-dcc8d9878e3f#map),
  [26ba6a2d 1:38](https://gvg.report/report/26ba6a2d-768d-504d-ace8-19241884f21c#map), [301cf599 3:25](https://gvg.report/report/301cf599-22b0-5cee-a098-9bedc7bdcff3#map),
  [314e7d2b 2:14](https://gvg.report/report/314e7d2b-299f-5290-aed0-8f4fc426446e#map), [7cb3ef17 8:21](https://gvg.report/report/7cb3ef17-7a51-54de-aa0f-2b41f2bd6f9e#map),
  [9288c2a2 0:30](https://gvg.report/report/9288c2a2-eb24-5586-a88c-235a930adb7a#map), [ac507af3 1:31](https://gvg.report/report/ac507af3-c1fe-51f9-a331-14219e0c3d84#map),
  [dca58d4b 0:25](https://gvg.report/report/dca58d4b-d092-5123-a0cf-939c9922f0ba#map), [f91a907c 2:04](https://gvg.report/report/f91a907c-1b3b-5071-a102-4d93560f37ee#map).
- Less efficient: [09d2abcb 2:42](https://gvg.report/report/09d2abcb-8c61-52f1-ac60-67367d988be2#map), [102d8727 0:40](https://gvg.report/report/102d8727-2bd9-5765-aee1-4935fff0e27c#map),
  [254f8928 2:03](https://gvg.report/report/254f8928-1914-5170-a0fe-cccf2d42171a#map), [25b008b8 10:03](https://gvg.report/report/25b008b8-486d-5f15-a310-114f6eecca05#map),
  [26fc55ad 1:30](https://gvg.report/report/26fc55ad-3036-5e2e-ab07-272810dac765#map), [45dce220 17:21](https://gvg.report/report/45dce220-c25c-5517-a3fe-d3aecae8b24b#map),
  [da8868e6 1:38](https://gvg.report/report/da8868e6-09eb-5df0-a211-441a872b6434#map), [eae17208 2:31](https://gvg.report/report/eae17208-7245-5c98-a97a-e1643098fc80#map),
  [f88e977a 4:01](https://gvg.report/report/f88e977a-151e-5803-a3ff-b8ca2f3e07f9#map), [fe0bdc51 3:46](https://gvg.report/report/fe0bdc51-c534-5b26-ae81-159809f5b3b7#map).
- J3's ten cases a side are in `hypotheses-kit/j3/`; Fable Analysis 23 did not read them, and they are not copied here.

**Not checked.** A heal event carries no skill, so a heal that fires on its own cannot be told from one the monk aimed (two of the ten misplaced
heals are self-heals). Heals are not tied to their casts (not needed now that H60 is closed).

## H61. Falling back, and the deaths that start a fall

**The hypothesis (his).** Falling back brings deaths quickly, but fewer of the deaths that lose a level game.

**Verdict.**
- **First half: holds** on three pools of fall backs taken after something had gone wrong (their boost 30 s off, H19; players split elsewhere,
  H7; a monk dead away from home, C28's pool): +0.64 deaths in 60 s, bursts and pressure, not spikes. It does not show at level prices.
- **Second half, at level prices: leans.** A team that moves home with the game level and nobody just dead is at the start of a losing slide
  less often in the next three minutes. Fable Analysis 22 read it as leans: the same team inside one match shows almost no gap, and more than
  half the moves are short steps.
- **With its cost (C31c), the two kinds of move apart:** the retreat from the stand or beyond **leans** (Fable Analysis 23; C31 had "holds"):
  fewer slide-starting deaths, at a cost in kills, the stand, a boost and an NPC; as the win chance reads it, the cost and the saving cancel.
  The short step from the own backside or half: **no difference** on that death; it costs an NPC and kills.

**Count, the three earlier pools (C31).** H19 148 fall backs / 194 stays; H7 185 / 98; C28 302 / 138; all three 635 / 430. Only 48 and 37
spots stand in the 40 to 60% band, where a fall can start. F1 is H38b's first death of a fall.

| reading (fell back less stayed, held) | own deaths 60 s | 3+ in 60 s | own deaths 60 to 180 s | F1 in 180 s | Lord dead in 5 min |
|---|---|---|---|---|---|
| all three pools (635 / 430) | **+0.64 (holds)** | +13.1 pts (holds) | +0.33 (holds) | +0.0 (2.6% / 2.8%) | +14.5 pts (holds) |
| all three, 25 to 75% (152 / 120) | +0.65 (leans) | +13.2 (leans) | +0.16 | +2.5 (too few) | +10.1 (holds) |
| all three, 40 to 60% (48 / 37) | +0.51 (too few) | | | +1.0 (too few) | |
| H19 | +0.42 (holds) | | | | |
| H7 | +0.36 (too few) | | | | |
| C28 | +0.90 (holds) | +21.3 (holds) | +0.53 (holds) | +0.2 | +19.4 (holds) |

By kind in the first 60 s: bursts +0.30 (holds), pressure +0.32 (holds), spikes -0.05 (no difference).

**At level prices (C31b, job 3).** A move home: the main group begins 3 s running in its footmen, own base or own pit after 5 s in the field, the
steady price 40 to 60, 240 s left, no own death in the 10 s before. Moves home at any price 6,182; **473 in 169 matches** (400 in 142 with all
eight alive). Stays: one 2 s sample a team-match, main fight on, price 40 to 60, no own death in the 10 s before, no move in the next 60 s: 631
in 326 matches. Held: numbers and the minute in fives.

| reading | F1 in 180 s | F1 in 60 s | own deaths 60 s |
|---|---|---|---|
| no own death in the 10 s before, 473 v 631 | 9.7% / 17.3%; -6.3 (-9.9 to -2.8) | 2.5% / 5.5%; -2.7 | 0.25 / 0.37; -0.14, leans |
| all eight alive, 400 v 631 | 9.5% / 17.3%; -6.6, leans | -3.3, leans | -0.18, leans |
| with the fight on, 350 v 631 | 10.6% / 17.3%; -5.5, leans | -3.0, holds | -0.14, leans |

Inside one team-match (182 to 221 pairs) the gap is smaller or gone: F1 -1.4, deaths +0.08.

**With its cost (C31c, job 1).** Together (473 against 631), numbers and minute held:

| result | moves / stays (raw) | held difference (90%) | inside one team-match | verdict |
|---|---|---|---|---|
| own deaths in 180 s | 0.83 / 1.35 | -0.54 (-0.71 to -0.33) | +0.01 | leans (inside one guild -0.46, holds) |
| kills in 60 s / 180 s | 0.28 / 0.56; 1.00 / 1.52 | -0.21; -0.41 | -0.16; -0.14 | holds |
| their caps in 180 s | 1.36 / 1.19 | +0.20 (+0.02 to +0.36) | +0.03 | holds |
| seconds the stand is ours, of 60 | 24.6 / 27.1 | -2.5 | -2.3 | holds |
| our boosts in 180 s | 0.15 / 0.25 | -0.10 | -0.05 | holds |
| own NPCs lost in 60 s | 0.40 / 0.26 | +0.16 | +0.22 | holds |
| F1 in 180 s | 9.7% / 17.3% | -6.3 (-9.9 to -2.8) | -1.4 | holds by the rule (Fable: leans) |
| price at +180 less at the move | +2.6 / +0.7 | +1.6 (-0.4 to +4.0) | +0.1 | no difference (+2.9 holds with kinds and strength held) |
| under 25 for 60 s inside 300 s | 14.8% / 27.9% | -10.3 | +0.5 | leans |

The two kinds of move apart (numbers and minute held):

| result | short step: from own side (336 v 127) | retreat: from the stand or beyond (127 v 334) |
|---|---|---|
| own deaths in 180 s | -0.51 leans | **-0.53 holds** |
| kills in 60 s / 180 s | **-0.28 holds** / -0.37 leans | -0.05 / **-0.38 holds** |
| stand ours, of 60 / of 180 | +0.2 / +5.8, no difference | **-5.7 / -15.5, hold** |
| our boosts in 60 / 180 s | no difference | **-0.06 / -0.14, hold** |
| own NPCs lost in 60 s | **+0.22 holds** | **+0.29 holds** |
| F1 in 60 / 180 s | +0.8 / -1.5, no difference | -2.9 / **-6.8 holds** (7.9% against 18.3%) |
| price at +180 less at the move | +2.7, no difference | +1.1, no difference |
| under 25 inside 300 s | -12.2 holds | -8.0 leans |

- With both kinds and strength held (short step 144 v 80, retreat 66 v 133): the retreat keeps F1 in 180 s (-10.3, holds) and NPCs lost (+0.29,
  holds); its stand and boost costs fall to no difference and leans. Inside one guild, together, F1 in 180 s -3.2 (-6.9 to +0.5): not clear.
- By own kind: balanced (242 moves, 325 stays) holds every row the way "together" goes; the other four kinds too few.

**Cases, the three earlier pools (C31, 25 to 75% band).** Fell back:
[1729daac 19:33](https://gvg.report/report/1729daac-175f-50db-a0ee-ea543f3a22e0#map), [f4c0236f 16:27](https://gvg.report/report/f4c0236f-a002-5267-a665-c25e208b12ab#map),
[b2611ae9 20:04](https://gvg.report/report/b2611ae9-afb9-5829-a97a-a9b81a7afc56#map), [10470242 4:00](https://gvg.report/report/10470242-471b-532c-a54a-6d3b4e31d116#map),
[06d2fc28 21:48](https://gvg.report/report/06d2fc28-9c14-54ed-a966-f2b914e3c347#map), [89be584a 3:55](https://gvg.report/report/89be584a-157f-52b6-a42c-0c8a6633f245#map),
[d337174b 22:50](https://gvg.report/report/d337174b-ad35-5942-a119-7d0eea38398c#map), [a491d469 18:16](https://gvg.report/report/a491d469-6397-5630-ae5f-c781f6a04caa#map),
[892d580f 6:06](https://gvg.report/report/892d580f-2720-5766-a93d-ec462f126bad#map), [b4aff9c2 19:09](https://gvg.report/report/b4aff9c2-4332-552b-a325-cb5bb60f86a7#map).
Stayed: [81e4e1cf 16:26](https://gvg.report/report/81e4e1cf-38d2-5900-a5a0-89cf00c71d12#map), [70134991 22:26](https://gvg.report/report/70134991-57bc-5b1d-a499-e6d242bb35af#map),
[24173655 10:32](https://gvg.report/report/24173655-4544-50ae-a0b2-cad93ab50403#map), [82fa12be 5:17](https://gvg.report/report/82fa12be-98d8-57e0-aa8e-c8e1e0253ea4#map),
[8cf10244 23:40](https://gvg.report/report/8cf10244-9bc2-51a1-a550-173cd254ef7c#map), [cda1cfd5 4:48](https://gvg.report/report/cda1cfd5-862d-5596-a2c7-a0d8f513b40c#map),
[b2611ae9 10:38](https://gvg.report/report/b2611ae9-afb9-5829-a97a-a9b81a7afc56#map), [0ab1d6cd 12:33](https://gvg.report/report/0ab1d6cd-09aa-503b-ad34-cdfc570a52b0#map),
[24173655 13:08](https://gvg.report/report/24173655-4544-50ae-a0b2-cad93ab50403#map), [d492aa6c 12:21](https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map).

**Cases at level prices (C31c).** Short steps:
[029c0e7c 0:47](https://gvg.report/report/029c0e7c-f732-5f44-ab2d-b41a6cd0b2d7#map), [0fa9dabf 4:01](https://gvg.report/report/0fa9dabf-c930-5951-af44-57c47abe58c4#map),
[25a90723 17:38](https://gvg.report/report/25a90723-16b6-533d-a15d-570d9901c8a7#map), [336d3897 0:29](https://gvg.report/report/336d3897-3c0b-5213-a44b-4a84419cc9e1#map),
[3401bbf1 9:08](https://gvg.report/report/3401bbf1-caab-59fb-a265-14999e1e25d0#map), [368cb5d2 2:58](https://gvg.report/report/368cb5d2-f517-5137-ae27-0607789747a8#map),
[506102ee 6:06](https://gvg.report/report/506102ee-ef94-5ecf-a485-c1c836193322#map), [95340aa2 3:00](https://gvg.report/report/95340aa2-3f83-508f-a4c7-3d21ae54524a#map),
[bf17b54e 3:52](https://gvg.report/report/bf17b54e-b4e4-50e3-a763-0de82e844800#map), [cfb210c6 4:30](https://gvg.report/report/cfb210c6-5d21-583b-af16-60549f24c666#map).
Retreats: [029c0e7c 14:42](https://gvg.report/report/029c0e7c-f732-5f44-ab2d-b41a6cd0b2d7#map), [029c0e7c 19:03](https://gvg.report/report/029c0e7c-f732-5f44-ab2d-b41a6cd0b2d7#map),
[231f0dd3 3:20](https://gvg.report/report/231f0dd3-f5cc-56a6-a187-a3bf9c99cc9e#map), [4158d234 6:08](https://gvg.report/report/4158d234-8598-59ec-a745-5f6a17686242#map),
[83991db3 15:24](https://gvg.report/report/83991db3-8df8-5d70-a6ee-15aef06f3a8f#map), [8cf10244 23:52](https://gvg.report/report/8cf10244-9bc2-51a1-a550-173cd254ef7c#map),
[c1fb82ff 11:15](https://gvg.report/report/c1fb82ff-3538-5a02-a2d4-3ab9d54765d8#map), [ccd78801 13:12](https://gvg.report/report/ccd78801-c6e8-549b-add2-ca9c98926d1c#map),
[d6ef0b00 5:02](https://gvg.report/report/d6ef0b00-a841-55ac-a976-4eca9f15c175#map), [fde73a11 6:13](https://gvg.report/report/fde73a11-3451-527b-a389-c4b07a8070f4#map).
Stays on the own side: [075cee4a 1:12](https://gvg.report/report/075cee4a-ce3f-5ea6-af34-31a500f6cb4e#map), [10ee28cd 0:42](https://gvg.report/report/10ee28cd-46c2-5ba6-a52a-1f22783183ca#map),
[1babf0a8 16:54](https://gvg.report/report/1babf0a8-5703-5e0b-a35b-21c0a612549c#map), [37ccbc87 22:14](https://gvg.report/report/37ccbc87-b760-5bd4-adaa-f841953ea14f#map),
[68400b6e 10:30](https://gvg.report/report/68400b6e-739a-59f6-aaa0-002a5c87cbd1#map), [835a576d 0:58](https://gvg.report/report/835a576d-2100-585e-ae93-219966560c35#map),
[8da8570a 11:08](https://gvg.report/report/8da8570a-2b81-55ee-a016-95ea78476208#map), [b57ab90a 5:48](https://gvg.report/report/b57ab90a-ef22-530b-a461-7359224952f4#map),
[dca994da 3:52](https://gvg.report/report/dca994da-671d-546a-ae29-8c6cbb1e0f17#map), [f34cb3a9 0:12](https://gvg.report/report/f34cb3a9-98c7-53d0-a980-60aa7dd5bc8d#map).
Stays at the stand or beyond: [4d955e11 4:08](https://gvg.report/report/4d955e11-8302-5ba8-a749-b5ddfab9a145#map), [50c2ae05 14:16](https://gvg.report/report/50c2ae05-9d23-5a19-a4c6-26b32ecec067#map),
[51683de9 22:58](https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map), [604b7218 5:12](https://gvg.report/report/604b7218-9477-583b-af89-d37263a2767e#map),
[81b3dd52 2:02](https://gvg.report/report/81b3dd52-3bfe-509d-ad69-512a13359820#map), [82fa12be 1:34](https://gvg.report/report/82fa12be-98d8-57e0-aa8e-c8e1e0253ea4#map),
[875fcdcf 3:24](https://gvg.report/report/875fcdcf-c9c2-5dc9-aca7-b50b27c17974#map), [910546b6 2:02](https://gvg.report/report/910546b6-f76c-5018-ad4f-35e89cc07170#map),
[9a080f4e 1:16](https://gvg.report/report/9a080f4e-ff97-5cac-a8d7-47610a9a0b2a#map), [ead4474d 2:34](https://gvg.report/report/ead4474d-8e4d-5de7-a143-5b1d62946d32#map).

**Not checked.** No "chosen or driven" cut is made (his word). Several short steps are the opening's first walk home (0:12 to 1:12). The price
is read as a direction only; no win points are claimed (R-1055).

## Also on these pages (not numbered H49 to H61)

Read in the same batches and filed in DIRECTION; their builders' pages are in the notes folder:
- **Monk energy as one pool (C27).** Hidden is 6.2% of monk-seconds; on 34% of hidden samples the pool reads a band lower. **H43 part A on the
  pool: unchanged at every band** (a death in the next minute 22%, 27%, 34%, 45% by the lower monk's band).
- **H40 with pressure (C32, `c32-h40-all-kinds.md`).** Kill share: spike 23.5%, burst on a hurt player 10.7%, pressure 7.4%. On pressure a kill
  goes with the defence's monks worked on. Not copied here: its page was not read for this filing.
- **Death penalty on pressure (C32 checks).** The reversal (-5.3) was the 225-point line; by the minute pressure kills rise with death penalty
  (0.0043, 0.0075, 0.0116 a minute).
- **The track's knocked-down state (C32 checks).** The knockdown list misses none; 'k' also marks the second after a plain interrupt (9.4% of
  'k' samples on backline monks); 14.8% of interrupts on backline monks are knockdowns.
- **"Full team collapses" on a split (C33, R-1062: six or more of those alive).** Pure spike collapses on 22% of splits (63), against 14 to 15%
  for balanced, balanced spike and 8v8 pressure and 8% for split; not home, 18% against 7 to 10%. Counts, no verdict.

## What could not be recovered

- **The full output tables** (every kind and cut: `out_h49.txt`, `out_h50.txt`, `out_h51.txt`, `out_h51b.txt`, `out_h52.txt`,
  `results/c28*.txt`, `results/c29_*.txt`, `results/c31_*.txt`) sit in the kit beside the scripts and were not opened for this page.
- **Ten cases a side named only by file:** H49 (five examples given), H50 and H51 (`out_cases.txt`; none inline), H52 (a) and H59 (short ids,
  no full links), H53's ten a band (`results/c28.txt`; one link inline), H55 (`results/c28_returns_eye.txt`; no links), J3's (H60, not read by
  Fable Analysis 23).
- **H51:** fight (c), one down and two or more down with dead and away apart, and every cell too few under the seconds rule (490 cells in the
  first reading) are only in `out_h51.txt`.
- **H52 (a) and (b):** the strength gap is not held in any table; the boosting team's own rows by kind are only partly on C33's page.
- **H53 to H55:** C28's per-case table (`c28_rows.json`) holds both teams' H45 kinds for a re-cut by C30's kinds; that re-cut was not made.
- **H58:** the cross-table of "the next 15 s" against "until the base res" is only in `results/c29_h58.txt`.
- **H61:** firm-teams rows of the level test are too few on both sides of both kinds of move; the price figures are directions only.
- **Fable Analysis's own wording of each hypothesis to him** is in DIRECTION ("From his marks on set 2"); the specification that fixed the
  definitions before any result was read (`fa19-spec-set2-tests.md`) was not reopened for this page.

## All of set 2's hypotheses together

| | verdict | the direct result that tells it |
|---|---|---|
| H49 a team two damage dealers down | holds for every kind; the contrast not shown | every kind keeps 0.11 to 0.16 of its kills; pure spike 0.13; attempts kept 0.12 against 0.24 and 0.32 (holds) |
| H50 a two-monk build as its damage dealers die | no difference (closed) | -0.026 on the mended base; too few within a kind, for good |
| H51 a monk dead, against 8v8 pressure | holds against balanced spike; leans against split and pure spike | +0.73 a minute against pressure; +1.26, +0.94, +0.62 more than against the three |
| H51 a monk away | no difference (not carrying); too few (carrying) | -0.05 against pressure; one own death carrying |
| H51 exactly 7 v 8 | too few | 59 to 1,346 s a cell |
| H52 (a) three together on a boosted target | holds | -12.0 points at +10%; +23.4 at -16 to -30% |
| H52 (b) kills after their boost | closed as read | all kinds -0.037 leans; balanced spike -0.125 holds; 8v8 pressure +0.102 leans the other way; pure spike too few |
| H53 a monk dead away from home, fall back | not supported as worded; the choice too few (closed) | 2.3 to 2.6 deaths in the minute against 1.5; stays held under the same push, monk back sooner |
| H54 a flag in hand at the stand capped first | too few | 22 against 20 |
| H55 out again when their runner leaves | too few | 6 of 58 within 15 s; chance 8% |
| H56 their split met by as many or more with a monk | holds on NPCs; leans on answerers; no difference on kills and flags; the monk's part too few | 0.45 fewer NPCs lost in 3 min; followed 42% against 26 to 31% |
| H57 a held team's flag | holds, both parts | runner dead 12% against 5%, flag in 70% against 84%; runs within 30 s of their leaving 37% against 16% |
| H58 four or fewer alive | his conditions carry it; the choice not testable (closed) | other team in the pit: 80 to 88% lost; four or more NPCs: 12 to 23% come back; 6 of 671 step out |
| H59 energy hidden against denial | closed | monks hide because they are low; 8.6% of landings hit a monk showing 0 |
| H60 monk casting efficiency | closed: no difference in deaths; energy kept by habit holds | lower monk at 28 or under 16.9% against 21.8%; deaths -0.015 |
| H61 first half, quick deaths after a fall back | holds (after something went wrong); not at level | +0.64 deaths in 60 s, bursts and pressure |
| H61 second half, at level prices | leans | slide-starting death in 180 s 9.7% against 17.3% |
| H61 the retreat from the stand or beyond | leans, its cost counted | 7.9% against 18.3%; the stand -15.5 s of 180, boosts -0.14, NPCs +0.29, kills -0.38 |
| H61 the short step | no difference | NPCs +0.22, kills -0.28 in 60 s |
