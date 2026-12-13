# Coverage 1: which of a report's decisions Denning's tested calls speak to (R-1041), after H1 to H34

Read only, on stored batch 18 data: the 1,007 counted matches, the plays file, the pools of the hypothesis tests and the ledger
(`tools/golden/ledger.py`). Nothing was fitted, nothing was run on GitHub, and no sealed field was read. Specified by Fable Analysis 15, with the
questions settled by Fable Analysis 16; counted by Opus Builder C9. The scripts and full tables are kept beside the session notes, not in the
repository.

**None of this is in a report yet.** No reading places a team in these spots today. The count says which decisions a tested call of his speaks
to, so where readings would land. It does not say what the engine reads.

## The count

- **Matches:** the 1,007 counted matches of batch 18.
- **Decisions: 39,836, or 39.6 a match.**
  - One decision is one team's play in the plays file.
  - A split's phases (one team, one split) are one decision.
  - The "about 25 a match" said before counted moments, some of them once for both teams. A hypothesis names a team, so the unit here is a team's
    decision.
- **Every hypothesis's pool can be matched.** Each spot of each pool carries the match, the team and the second.
  - Where a spot also carries the team's name, it agrees with the plays file every time.
  - H2's and H12's spots are the attacking team's decisions: for H12, the team that made the kill.
- **Swing points:** the movements of the steady win chance, as the ledger shares them out.
  - Batch 18's chance split into its seven causes was rebuilt from the stored held-out models. It is within 0.02 points of the stored chance at
    every reading.
  - On it the ledger gives measurement 9's figures exactly: 106,732.9 swing points (106 a match), 66.5% of them filed under a play.
  - A share filed under plays goes half to each team's side, and each side's half equally among the plays it is filed under.

**How a decision is counted.** A decision counts for a hypothesis when all three of these hold:
- its team is the spot's team;
- the second it is told falls inside the spot (5 s either side);
- it is of a kind the hypothesis is about.

A spot runs from its second to the end of the time in which that hypothesis reads its choice: 30 s for H1, 45 s after a capture for H29 and
H31, 60 s for an answer to a split, and so on. The kinds each hypothesis is about:

| hypothesis | kinds of decision |
|---|---|
| H1 | numbers, flag game |
| H6, H33, H34 | numbers |
| H6b | numbers, flag game |
| H9 | numbers, push on a flagger, flag game |
| H19 | their boost coming |
| H21 | their boost coming, flag game |
| H24, H25 | splits |
| H29, H31 | flag game |
| H30 | splits, flag game |
| H32 | push on a flagger |
| H4 | a team pinned, flag game |
| H5 | flag game, opening |
| H2, H12 (whom to spike) | numbers |

**What counts.** These hypotheses read as holds, leans or a trade:
- H1, H6b, H9, H19, H21, H24, H25, H29 to H34, as their verdicts read;
- H6, only where their monks are pressed (its verdict);
- H4, which leans;
- H5, only on runs where the runner sent, or the team's usual runner, was on death penalty. Those are the only runs where it names a choice.

Not counted:
- H4b: it does not hold in his own picture.
- H2 and H12: they are a choice of target inside the fight, not one of the report's calls (press, hold or run). They are shown beside the
  headline as "whom to spike".

**The loose reading, not used.** Counted by team and second alone, without the kind, the same hypotheses would cover 63.9% of decisions and 45.1%
of swing points. That counts any decision told inside a spot, whatever it is about: a split decision told in the second after a capture would
count under H29. A call about the flag after a cap says nothing to a split, so this reading is not used.

## The headline

**A tested call of his speaks to 37.0% of a team's decisions (14.6 of 39.6 a match), which carry 28.2% of all swing points.** Fable Analysis 12's
first figure was about 2 in 25 (8%).

Whom to spike (H2, and H12 on players already on death penalty), beside the headline: 8.4% of decisions and 7.3% of swing points, all at the main
fight. With it, 40.8% of decisions and 30.9% of swing points.

## By kind of moment

| kind of moment | decisions a match | swing points a match | covered a match | share of the kind's decisions | share of the kind's swing points |
|---|---|---|---|---|---|
| numbers at the main fight | 11.00 | 22.5 | 3.79 | 34% | 40% |
| splits | 7.17 | 23.6 | 4.20 | 59% | 58% |
| their boost coming | 2.67 | 3.0 | 0.41 | 15% | 12% |
| a team pinned | 2.63 | 3.0 | 0.48 | 18% | 9% |
| the base res | 1.98 | 2.3 | 0 | 0% | 0% |
| a push on a flagger | 3.11 | 1.5 | 1.70 | 55% | 55% |
| the opening | 3.75 | 2.6 | 0.01 | 0% | 0% |
| the flag game otherwise | 7.04 | 10.5 | 4.04 | 57% | 55% |
| the Lord (28:00) | 0.22 | 1.5 | 0 | 0% | 0% |

With whom to spike added, numbers at the main fight rises to 48% of its decisions and 53% of its swing points.

"The opening" is the opening's plays and its flag plays; "the flag game otherwise" is the other flag plays. A push on a flagger counts both
teams' plays: the push, and the flagger pushed.

## Each hypothesis alone

| hypothesis, verdict | decisions a match | share of decisions | share of all swing points |
|---|---|---|---|
| H24, who goes back to a split (partly) | 2.21 | 5.6% | 7.9% |
| H25, a lone attacker in our base (holds) | 1.95 | 4.9% | 4.9% |
| H6, a numbers edge with their monks pressed (holds) | 1.72 | 4.3% | 3.9% |
| H33, raise now or wait for the base res (holds on kills) | 1.23 | 3.1% | 3.0% |
| H30, their split on our NPCs as their runner leaves (trade) | 1.46 | 3.7% | 2.7% |
| H31, they have just capped: send within 15 s (holds; since 13 Dec no better call stored, 15 to 45 s the same) | 1.74 | 4.4% | 2.4% |
| H34, up from kills at the stand: push in for NPCs (holds) | 0.81 | 2.1% | 2.4% |
| H29, our cap landed: run again at once (holds) | 1.52 | 3.8% | 1.8% |
| H6b, up from their runner away: keep everyone (leans) | 0.70 | 1.8% | 1.3% |
| H1, two of their damage dead: who runs (holds) | 0.67 | 1.7% | 1.2% |
| H32, our runner pushed: one or two helpers (holds) | 1.66 | 4.2% | 0.8% |
| H21, their boost coming: send at the last second (holds on the cost) | 0.43 | 1.1% | 0.6% |
| H5, runner or usual runner on death penalty (holds) | 0.31 | 0.8% | 0.4% |
| H19, their boost coming: stay in the fight (holds, not losing) | 0.34 | 0.9% | 0.3% |
| H4, two or more down and stuck in base: run (leans) | 0.52 | 1.3% | 0.3% |
| H9, holding the stand and up, their runner setting off: push him (holds) | 0.27 | 0.7% | 0.2% |
| beside: H2, spike a target on death penalty (holds) | 3.18 | 8.0% | 7.1% |
| beside: H12, kill a player on death penalty (holds) | 1.14 | 2.9% | 2.1% |

What carries the swing points:
- **Splits answered:** H24 and H25 together.
- **The flag after a cap:** H29, H30 and H31, about 7% together.
- **Numbers with their monks pressed, and the raise by the res clock:** H6 and H33, about 7%.
- **The push in for NPCs:** H34.

H32 covers many decisions and almost no swing points: a push on a flagger moves the chance little.

Hypotheses read as "too few" or "not shown", with their spots a match:

| hypothesis | verdict | spots a match |
|---|---|---|
| H6 "it lasts" | cannot be read as asked | 5.08 (the same edges as H6) |
| H7, a main group down by its own split | not shown | 0.34 |
| H22, at their base res, stay or step out | too few | 0.20 |
| H3, the opening as eight against seven | too few | 0.13 |
| H8, an idle split called back | too few | 0.09 |
| H18, wait for the raised after a base res | too few | 0.06 |
| H4b | does not hold in his own picture | 2.31 |

## The holes

Decisions a match that no counted call speaks to, and the swing points they carry, largest first:

| kind of moment | uncovered decisions a match | uncovered swing points a match | what sits there untested |
|---|---|---|---|
| numbers at the main fight | 7.21 | 13.4 | H6's unpressed edges 2.80; H7 0.30 |
| splits (mostly our own split as attacker, and the main team while a split is out) | 2.97 | 10.0 | H4b 0.15; H7 0.07; H8 0.02 |
| the flag game otherwise | 3.00 | 4.7 | H4b 0.15 |
| their boost coming | 2.26 | 2.7 | none |
| a team pinned | 2.15 | 2.7 | none |
| the opening | 3.75 | 2.6 | H3 0.26 |
| the base res | 1.98 | 2.3 | H18, H22 (see below) |
| the Lord (28:00) | 0.22 | 1.5 | none |
| a push on a flagger | 1.41 | 0.7 | none |

Notes on the holes:
- **The largest hole is the numbers decision at the main fight** (press, hold or run), with nothing tested on 7 of its 11 decisions a match.
- **The second is our own split:** when to send one, and what the main team does meanwhile (H7 not shown, H8 too few).
- **The base res plays fall just outside H18's and H22's spots.** A base res play is told about 20 s before the res, and their spots start at the
  res. That is the counting rule, not the absence of the spot; they are 0.06 and 0.20 a match either way.

Of all decisions, 25,109 (63%) sit in no counted spot; 12,258 sit in one; 2,469 sit in two or more.

## Across matches

The share of a match's decisions that a tested call speaks to, across the 1,007 matches:

| lowest | quarter | middle | three quarters | highest |
|---|---|---|---|---|
| 0% | 29% | 35% | 41% | 67% |

A verdict is a reading of the data, not advice.
