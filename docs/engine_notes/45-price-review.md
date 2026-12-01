# 45. The price review (R-946, R-963, R-964): the logic pass and the checks of the win model

State on 1 December 2026, late. Stored data only: no play moved, no engine file changed. Read with DEFINITIONS, "Similar cases" (the price).

## What was read, and how to read it again
- The win model's held-out chance every 5 s (`winmodel-series`, run 46674645824) and each match's table (`model.match_table`), from the batch's
  `prep` artifact kept on his computer (the artifact itself is expired). A match's chance is rebuilt to 0.0 of the saved series from the fold
  models in that copy, with every term's part (`WPModel._terms`).
- The checks were run from scratch scripts outside the repository (a session's scratch folder: not kept). When the price is rebuilt they
  belong in `model.py` as one command which prints the table below, so each candidate price is put through the same checks.
- 1,011 matches, 167,185 readings a team; 2 matches have no winner recorded and are left out of every "won" figure. "Gap" is the share that
  won less what the model said, with a 90% range from drawing matches again.

## The first worked example, in parts (his question, R-967)
MBP v Crew 18:46 (b2611ae9), the stand-in's price, 60 nearest like spots a call:
- Held off: 0.47 kills, 0.25 deaths, flag lead -0.69, plain result -2.5 at 60 s, adjusted worth -0.8; chance at the start 67.6%.
- A runner sent at once: 0.22 kills, 0.15 deaths, flag lead -0.53, plain -2.4, worth -4.1; chance at the start 55.8%. MBP's own start 81.8%.
- So the plain results are equal and the 3.3 points are the adjustment to MBP's spot from two groups 12 points apart: the selection rule fails.
- The 60 s read is mid-exchange. Where a runner was sent at once: their run 44 s, ours off 7 s after theirs and 69 s long, our flag in 29 s
  after theirs (why the answering run measures longer is not checked). The enemy holds the stand in 36 of 60 at 60 s, 29 at 90, 25 at 120,
  18 at 150; flag lead change -0.53 at 60 s, -0.22 at 150 s; plain result -2.4 at 60 s, -0.7 at 120 s, +1.5 at 180 s (held off: -2.5, +0.4,
  +0.8). To build (R-967): the read at the later of the two flags' arrival. It is `cases.py`'s (the Sentences lane) if the 30 s grid of the
  stored `after` is fine enough; a read at the exact second needs a key on the play (`moments.py`, the Reading lane, at a checkpoint).

## The two walks (R-964)
- Men v HC fab6db23 (HC won on Lord damage). Men's chance: 19 steps of 8+ points in 5 s (a match's median is 2). 0:50 +18.7 as HC's 7 Monk
  dies, 0:55 -12.6 as he is up (the same at 6:25 and 12:15); 3:00 -28.0 at HC's boost (morale difference +30 to -50: HC carried two deaths'
  penalty, and the morale curve is steepest about even); 13:30 to 26:10 at 70 to 80% on death penalty (HC at 22 deaths) with two archers and a
  knight lost; 26:10 to 26:35 from 71 to 9 as Men loses five players in HC's base and HC's two take the Lord damage lead, the fight state
  against Men from 25:55. Strength: one constant part, never moving.
- **A reading fault found, not root-caused:** the stand is read as nobody's from 0:00 to 4:50 and the first cap at 4:36, though all eight HC
  players gain 10 morale at 3:00 (`st.morale`), which is a boost. Across the matches, 26 of 1,076 morale jumps of 60+ come with the stand
  read as nobody's, 22 of them in the first five minutes: a cap missed in the opening. It must fail loudly (R-460) once the cause is known.
- hdm v Men 0f1fd794 (Men won on Lord damage). Start 57% for Men on an even strength gap (the builds' Lord damage terms); 2:25 a one-reading
  swing of the fight state, 60 to 46 to 62; 5:55 Men's boost +10.5 at the tick, flat from 5:25 though hdm's runner was stopped at the spawn;
  12:45 two deaths, 64 to 39 to 57 in 10 s; 23:55 hdm's boost -20 at the tick (-16 without the fight state's swing of that reading).
- Rows after 28:00 exist in the table (all eight of one team read as dead): to cut.

## The checks across all matches
| Check | What the data says | Verdict |
|---|---|---|
| Symmetry | The two teams' chances are off 100 by 3+ points in 8.0% of readings, by 5+ in 3.7% | Fails: the price is to be made to mirror |
| Strength | One constant part a match | Passes |
| Jumps | 5,302 steps of 8+ points in 5 s (3.2% of steps); 21% undone by 70%+ within 15 s | Too jumpy |
| Lag | A 30 s move against the next 30 s: correlation -0.115. After a move of 15+ in 30 s (1,071) the next 30 s takes back 2.6 of 22.5 | It over-reacts; it does not lag |
| A boost coming | Own boost 60 to 120 s away: gap +0.5 (-0.2 to +1.3). 30 to 60 s: +1.5 (+0.2 to +2.7). 0 to 30 s: +2.5 (+1.1 to +3.8). With 25 to 30 s left the boost lands in 76% | The chance should rise about 2.5 points over the last minute; most of a boost's worth is rightly at the tick (R-966) |
| A boost landing | Step at the tick: +5.1 where no boost was held before (825), +8.0 of those about even on morale (192), +7.4 behind on morale, +3.2 ahead; -0.2 where the team was boosted already (1,375). Flat for the 30 s before and the 60 s after | His "10" is near the even case; Men v HC's 28 is an edge of the morale curve |
| A death, then a res | 11,186 deaths read 20 s+ before the base res: up within 10 s 24%, 20 s 31%, 60 s 42%. Up within 10 s: -4.9 at the death, -0.6 once up. The 60 s after: gap -1.1 (-2.2 to -0.2) | The model takes back about a point too much (R-965); and it prices every death as down until the base res |
| A death, he stays down | The 20 s after: gap -0.4 (-1.2 to +0.3) | Passes |
| The fight state flicker | 735 one-reading swings of 0.3+ and back with nothing else changed, in 450 matches; the chance moves 1.9 on average, 5.4 at the 90th percentile | Small; smooth the input |
| A fight being lost | Fight state -0.5 or lower: gap -1.9 (-2.6 to -1.1); from minute 20: -3.9 (-6.1 to -1.5) | The model is too kind to the losing side late (the collapse of Men v HC) |
| NPC worth by minute (R-968) | One knight down, minute 24 on: gap -11.1 (-23.4 to +1.0; 43 matches). Archers down, minute 24 on: +8.3 (-2.3 to +19.3). Knights and archers down, minute 0 to 10: -4.0 (-6.3 to -1.5) | Not shown either way late; too few matches |
| The start level | Favoured at 50 to 55%: won 58.7% (63 matches); 55 to 60: 60.7%; 60 to 70: 68.3%; 70 to 85: 77.1%; 85+: 95.7%. Strength gap under 100 and a start of 55%+: model 60.2%, won 62.7% (75) | The builds' start level holds |

## What follows for the price (to build in the review; nothing built)
1. One number for morale is two things (R-966): death penalty and boosts are to be separate inputs (the plays already carry `morale_parts`).
2. A dead player's time down as it is usually (by the res left to his team and where he lies), not the seconds to the base res (R-965).
3. The chance mirrored between the two teams; the fight state smoothed; rows after the end cut.
4. Inputs for a fight in a base with the base res near (R-946's list), tested on the "fight being lost" gap.
5. Each candidate is put through the table above and the held-out test, against the stand-in (R-963).
6. Not done: the same rules on the stand-in's price; calibration by stage and by strength gap as one table; the missed opening cap.
