# What Denning needs from the price and the verdicts: a brief for Fable (Opus, 2026-12-03)

For the session already set to analyse the short roll (`docs/opus/roll-plan-draft.md`). Read this first: it says what the
analysis is for. Nothing here is ruled except where a ruling number is given. Answer him in GvG language (R-329).

## His words (2026-12-03, in chat)
"I don't know if it's a problem of the price model, or of the assessment, or if we need a roll or what." What he needs:
1. **Coverage.** The engine should account for much more of the result. He thinks it is about half today.
2. **Accuracy.** When it says a team has 80%, that team should win about 80% of the time, at every stage of the match.
   He thinks it holds at 80% but is weaker at some times. The price should be accurate enough not to be the weak link.
   He does not know how much is left to gain against what it would cost to build.
3. **Verdicts that are true.** When the report says "teams in this spot on average gained 5 points running and lost 10
   holding", that must be true of teams in that spot. He cannot see how an average can be wrong, and it must not be.

The roll is one possible answer, not the goal. The analysis should say, for each of the three, what limits it today,
whether the roll would help, and the cheapest test that settles it before about two weeks are spent.

## Where each stands (figures from batch 18, Train batch 47206431538, `data/model/reports/latest.md`, unless said)

### 1. Coverage
- The price is a log loss of 0.347 on held-out matches (batch 17: 0.393; strength alone 0.483); 85% of matches called
  right against 77% for strength alone; 77% against 61% where the strength gap is under 200.
- Opus's read of the stored series earlier on 3 December (a chat, not in the repo; to be measured again on batch 18):
  of the uncertainty about the result, about 58% is left unexplained at the start, 41% at halfway, 22% at 90% of the
  match; about half averaged over the match. Most of it is the future (fights not yet fought), which no price can know.
  So "coverage" needs a definition he can judge by: suggested, the share of the result explained at each stage, set
  against a ceiling for this data (what a price that knew every state gvg.report records could reach), not against 100%.
- A second sense of coverage, for the report: the seconds of each match that lie inside some play (R-958; the coverage
  count `tools/golden/coverage.py` now runs in the Train batch). Say which sense each figure is.

### 2. Accuracy
- Calibration by minute (section 1 of the report) is close overall. The gaps sit late and at the ends: 18 min to the
  end, said 92.7% won 88.2%, said 0.6% won 2.0%; 12 to 18 min, said 99.4% won 97.1%, said 0.6% won 2.7%.
- Known faults (R-996, R-997; notes 45 "The sixth run"): the dead count at full value until the base res brings them
  back (Book v Fun 1:53: 96% five seconds before three come back); a Lord kill under way seen only when he dies (One v
  Team 22:30). The price backs the wrong team 60 s before the end in 46 of 1,009 matches, 14 of them at 80% or more.
- The stronger team is priced 8 to 9 points too high from minute 10 (Opus, 3 December): a long match often means the
  weaker team is holding (the game plan, round 4).
- Opus's estimate (moderate confidence): with these inputs, a few percent of log loss at most is left, mostly in the
  last minute. Wanted from you: is that right, and is the price the weak link for need 3 or not?

### 3. Verdicts
- Batch 18 on the win model's price: 13 better, 33 no clear difference, 10 worse, 4 too few. Batch 17 (round 1, on the
  stand-in): 18, 28, 4, 10. The worse results now: run again after our cap (5 of 6 readings; read 30 s after the cap,
  -9 to -16 points on 80 matched); our answer to their run read at 30 s (90 s and 180 s, about -2); down on numbers
  with a runner away (60 s, but the minute before already differed by 3.5); a split of three answered by one defender
  (60 s and 90 s; worse in round 1 too, and against his own view: against three, a mirror, two monks or a full collapse).
- Two things changed between the batches at once: the price (stand-in to the win model) and round 2's readings (the
  second runner, R-960; the flag lead read with a cap that lands at the second). Nothing yet says which moved the tests.
- His question, put plainly: an average of what teams did in a spot is a fact about those teams. The fault is in using
  the nearest few dozen spots as "this spot". The likely causes, each to be measured, not assumed:
  (a) picking the best of small groups (the call that looks best among 20 to 30 cases is often the lucky one);
  (b) the call standing in for the team (strong teams hold, weak teams run), flagged where the minute before differs;
  (c) spots alike in what the matching sees but not in what decides them (who runs, builds, whether a kill was likely,
      monks' energy, whether their flag could be stopped);
  (d) the price itself (every win point is the price's; a price that misreads a stage misreads every verdict there);
  (e) how a call is read (a "no runner yet" read at 30 s holds teams that send at 31 s).

## Tests he would understand, proposed by Opus (yours to change)
- **The verdict's own calibration.** For each kind of spot: where the nearest cases say "running gains 5, holding
  loses 10", do teams in such spots in unseen matches gain about 5 running and lose about 10 holding? Plot said
  against found, as the price's calibration is plotted. This is need 3 in the form he asked it.
- **Which change moved the tests.** Batch 18's plays priced by the stand-in (the reports only, no reading run): if run
  again goes back to round 1's results, the price moved it; if not, the readings did.
- **The team, not the call.** The same tests with the strength gap and the minute before held level, to size cause (b).
- **The roll on a few spots before the whole build.** Run again after our cap and the answer to their run, priced by a
  small roll, judged by the verdict calibration above; built in full only if it beats the nearest-case average there.

## What he wants back
For each need: what limits it today, in GvG terms; the size of the gap and what closing it would take; whether the
roll helps it; the order you recommend. Keep it short enough to read in one sitting, with a match moment and its
replay link wherever a point needs one.
