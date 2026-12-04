# Direction (Fable Analysis; replaced in place, read first by every Fable Analysis session)

State: 3 December 2026, after batch 18 (Train batch 47206431538, the fit of record) and Denning's answers of that day
(to be filed from R-1001). Six measurements on stored data are out (`docs/opus/price-m1` to `m6`); nothing is being built.

## What the engine must do (his three needs, paraphrased)
1. **Coverage:** the report gives a named play and cause to the chance's movement. No big swing, and no long stretch
   of small ones, where the engine sees nothing.
2. **Accuracy:** a team said to be at 80% wins about 80% of the time, at every stage. The price must not be the weak link.
3. **True verdicts:** "teams in this spot gained 5 running and lost 10 holding" must be true of teams in that spot.

## What the price is for
- To score what a team got for a call (the change of the chance over a window, averaged over like spots). It must be
  fair to the position each call leaves a team in. It need not be sharp.
- To file each swing under the play that caused it, also when plays are stacked (a split, then a flag run 10 s later).
  His ruling: the exact second matters little; the right play matters.
- The chance means what teams usually get from there. Before an unusual play it may sit between the outcomes.

## Why the price review's candidates showed little
- The win model learns from one win or loss a match (about 1,000 lessons). A thing seen in 40 matches is known to
  about 13 points either way. His scenarios are combinations, each a handful of matches.
- Most of what he named (a res ready, help 40 s away) changes when the price moves, not where it ends. The test
  (who wins, over every reading) barely sees that.
- Asked a near question, the data shows it: a Lord whose help is later than his seconds left dies within a minute in
  38 to 55% of cases, against 1 to 12% (notes 45).

## The plan
1. **Measure first** (Opus Builders; `measurements-1`): (1) is a swing filed under the play that caused it; (2) is
   the price fair to each call; (3) which change moved batch 18's tests; (4) do verdicts hold on unseen matches;
   (5) does the price order moments as he does; (6) coverage as the ledger, by what moved the chance.
2. **Then one decision on the price:**
   - late only at the base res and a Lord kill, and those steps are misfiled: two narrow readings (the numbers as
     they will stand after the res in the place of players alive; "this Lord dies before help comes");
   - late more widely: a forward part on the win model, learned from what each match's price did in its own next
     90 s (certain events counted as landed; his combinations built as single readings);
   - the price unfair to a call in the flag kinds: read those calls at the exchange's end (R-967) first;
   - none of these shows harm to the report: the price is left as it is.
3. **The verdicts, whatever the price does:** each verdict leads with its parts as facts (kills, deaths, flag lead,
   R-962) and carries its range; what the like spots cannot tell is said as "about the same" (his lean, not yet
   certain: measurement 4 counts how many verdicts that is). A sentence of the kind "leave 20 s sooner and the chance
   stays at 88%" is told from teams in like spots who did leave in time.
4. **Coverage** is worked from the ledger's largest unexplained items and quiet stretches: each becomes a play the
   engine does not read yet, a missing kind of fault, or a fault of the price.

## Ruled out
- **The short roll as the plan** (his word, 3 December; the draft stays, `docs/opus/roll-plan-draft.md`). For every
  real position the match itself holds the next 90 s, with the teams' real reactions. The roll's one gain, pricing a
  call nobody made, would rest on rates the data cannot set.
- **Choosing a price input by the whole-match test alone.** That test stays as a guard (a change must not make it
  worse); timing and fairness are judged by measurements 1 and 2.
- **New matches for now** (his word: about 30 wait).
- **Foretelling the winner as the measure of coverage.** Most of what is unexplained early is fights not yet fought.

## What waits
- The decision of step 2, on the six notes. If a build follows it changes the win model (`model.py`, `features.py`):
  a Fable builder, proposed then.
- His rankings (orders of kinds of moment), for measurement 5: put to him before its results, so his order is his own.
- Reading's steps 7, 8, 10 with 9, 6 and 11 and the two blind spots, which R-998 moved to "the round of the short
  roll": they need a round. The reading of when a split leaves, how long a collapse takes and when a team goes home
  (the rest of step 13) bears on "leave 20 s sooner" and should come first.
- The last minutes' view (R-975, R-977).
- The stale line in the learning report ("priced by the stand-in"): `learning.py`'s wording, not the prices.

## How a result is judged here
- Results, not summaries: the tables, the test moments, and fresh moments with link and time.
- Every figure with the matches it rests on and a range from drawing whole matches again; under 30 matches is "too few".
- A reading is not advice until its held-out test shows a gain.
