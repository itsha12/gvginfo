# The price and the verdicts: six measurements on stored data (Fable Analysis 1, 3 December 2026)

For Opus Builders who have not seen the discussion. Read `docs/fable/DIRECTION.md` first (one page: what these are for).

## What these are for, in three lines

- The engine's output is a match report. It uses the chance of winning ("the price", the win model) to say what each play was worth, and like spots from other matches to say what a call usually gets ("the verdict").
- Denning's ruling on the price (3 December, paraphrased): the exact second the price moves matters little. What matters is that a swing is tied to the play that caused it, also when two plays are stacked (a split sent, a flag run 10 s later). And coverage means the share of the chance's movement the report gives a named play and cause: no big swing, and no long stretch of small ones, where the engine sees nothing.
- These six measurements say where the price and the verdicts fall short of that, so one decision can be made on what to build. They build nothing.

## Rules for every measurement

- **Stored data only.** No engine change, no Train batch, no trial. No `.py` file added to `tools/replay_analysis/` (every file there is in the cache key). Scratch scripts live outside the repository; keep them in the sessions' shared notes folder so they can be run again.
- **Done by the coordinator (3 December):** every artifact of run 47206431538 is being downloaded to `C:\Users\jhenr\code\gvginfo\.claude\discussion\batch18\` (local only, excluded from git; one folder per artifact). Read it there; never commit it. The coordinator says when the download has finished.
- **Do this first, today: batch 18's artifacts expire on 4 December at about 21:30 UTC.** Run 47206431538 (the Train batch of record). Download `families` (the plays file and the families' files), `prep` and `tables-*` (the win model's table: every input at every reading), and list what each holds. The `series` artifact lasts to 10 December and is also on the branch `winmodel-series` (`winmodel_series_run47206431538.json.gz`, named by `LATEST`). Tell the coordinator what you kept and where; he decides whether the plays and tables go on a branch as round 1's did (`plays`).
- **The price** is that series: each team's held-out chance every 5 s, calibrated by minute, mirrored (the two add to 100). Use it as it is. Never fit a win model yourself. If a measurement needs each reading's contributions by input (`WPModel.explain`) and the downloaded artifacts don't hold the ten held-out models, stop and say so: that is a run on GitHub, which the coordinator arranges.
- **Matches:** the counted ones only (`common.read_ids()` with `common.counted`; the three tests-only games and the henchman games are out). The winner from `data/matches/`. Say how many matches every figure rests on.
- **Ranges:** every figure with a 90% range from drawing whole matches again (the readings of one match are one draw). A cell under 30 matches is printed as "too few", never as a finding.
- **Nothing from the future in a "known now" reading.** A reading used to foretell must be built from what had happened by that second. If a column of the table looks ahead, leave it out and say so.
- **Ask, never guess.** A judgement call these directions don't settle goes to the coordinator, who brings it to Fable Analysis.
- **What comes back:** one note a measurement, `docs/opus/price-m<N>-<name>.md`, under 150 lines: the tables asked for below; the test moments, each as rows of time and chance; five fresh moments picked by the rule given, each with its gvg.report link and the time to look at. Results, not a summary and not a recommendation. Paraphrase Denning; never quote his chats (the repository is public). Never print a sealed field.

## The test moments (used by several measurements)

| Match | gvg.report id | Look at | What is known |
|---|---|---|---|
| RACK v OG | af756cd3-e7c6-5ef2-a156-826ef30ca698 | 5:46 to 7:00 | RACK's flag dropped at 5:46 and 6:07; OG's boost lands 6:57. Batch 18's price should fall near 6:40, when the boost is certain |
| Book v Fun | 3a0261fe-fdf0-5460-af56-05f37c5e3186 | 1:50 to 2:20 | Three of Book return at the 2:00 res; four of Book on Fun's Lord. The price held 96% for Fun to 1:55 |
| MBP v Dz | 892d580f-2720-5766-a93d-ec462f126bad | 5:11 to 6:10 | Four of Dz dead until the 6:00 res; the fall comes at the res |
| cope v Fun | df634bdc-5931-5685-a8ae-133e7e360244 | 1:05 to 2:00 | Five of cope dead until the 2:00 res |
| One v Team | 9fb1069f-7f28-563b-a567-81ad4186deaf | 22:30 to 23:10 | Eight of Team at One's Lord from 22:40; half of One sent away; the price held 94 to 96% to 22:55 |
| Dz v hook | dbdba26a-4c69-520b-a026-21016b590aa5 | 8:20 to 9:01 | Two of hook on an unguarded Lord; help left late; the price held 94 to 96% to 8:55 |
| One v cope | fabafc13-44f1-5d83-a24a-1736de28d346 | 26:33 to 27:03 | The 28:00 race lost at One's Lord while One won the fight in cope's base |
| DMG v chic | 933638bc-02b4-5e63-a2d8-76b87f611018 | 20:40 to 21:17 | Three deaths at the main fight while a monk had gone home after a split of one |
| NwAy v Men | 506102ee-ef94-5ecf-a485-c1c836193322 | 9:15 to 9:28 | A double monk kill on a divided team |
| MBP v Crew | b2611ae9 (prefix) | 18:46, to 21:46 | The first worked example: a flag call read at 60 s is mid-exchange (notes 45) |

## Measurement 1. Is a swing filed under the play that caused it? (the timing test)

**The question in GvG terms.** When something makes a later swing certain or likely (dead players about to come back at the base res, a boost that can no longer be stopped, a Lord who dies before help can reach him), does the price move then, or only when it lands? A late move matters only if, by the time it lands, the play that caused it is over and another play's window holds the swing.

**Compute, on the series, the tables and the plays file.**
- (a) **Can the price's own next move be foretold?** For every reading (every 15 s is enough), the change of a team's chance over the next 30, 60, 90 and 120 s (a match that ends inside ends at 100 or 0). Set its mean against bands of each of these, known at the reading:
  1. net dead players who return at the next base res (`alive_after_res_diff` less the players alive now), by the seconds to that res (bands 0 to 15, 15 to 30, 30 to 60, 60 to 120);
  2. each Lord's seconds left against the seconds his help needs (`lord_kill_s`, `lord_help_s` per Lord if the table holds them, not only their difference), with his guard dead or alive;
  3. a flag carrier on his way with the seconds he needs against the other team's boost clock;
  4. the monks' energy gap;
  5. a living player at 45% death penalty or more standing in the enemy's base;
  6. the fight state;
  7. the price's own move over the last 30 s (does it take a move back?).
  Then one joint fit of all of them on nine groups of matches, tested on the tenth (`cache.FOLDS`; any plain additive fit outside the engine): the share of the variance of the 60 s move that is foretold.
- (b) **The step at the event.** At every base res, every boost landing and in the last 30 s before every Lord death: the size of the price's move in the 10 s round it, and which play windows of either team hold that step: a play of the kind that caused it (for a res, the play in which those players died; for a boost, the flag play of the cap or of the failed run; for a Lord, the Lord push or the split), a play of another kind, or none. Sum the win points filed under another kind or none, a match.
- (c) **The price of leaving late.** For every push on a Lord: when the defenders who went home set off, how many seconds to spare did they have (the Lord's seconds left less their run)? By bands of that, how often the Lord died and the chance 60 s on. This is the figure behind a sentence of the form "leave 20 s sooner and the chance stays where it was".
- (d) **The ceiling.** The price 30, 60, 90 and 120 s later, used as the forecast now: log loss whole and by stage, beside the price's own.

**Expected.** Little is foretold overall (under about 3% of the variance), and it sits in few places: readings 1 and 2 large (10 to 40 points in their worst bands), 3 and 4 small (2 points or less, since both are inputs already), 7 slightly negative (the price takes back about a tenth of a large move). In (b) the res is the largest misfiled item.
**A surprise:** much foretold from a reading the model already has; a large drift from 5 or 6; or almost nothing misfiled in (b), which would mean the late steps do no harm to the report.
**Wrong:** a foretelling reading that looks ahead; a range drawn over readings in place of matches; the six fault moments not showing in (a)'s worst bands.
**Back:** table (a) by reading, band and horizon (mean move, range, matches); the joint share; table (b) by event (count, mean step, win points a match by where filed); table (c); table (d); the first six test moments as rows; five fresh moments = the five largest misfiled steps of (b).

## Measurement 2. Is the price fair to each call? (the ruler)

**The question.** A verdict compares what teams got for call A and for call B, as the change of the price over a window. If the price misreads the position one call leaves a team in (a player short at the stand with a flag in flight), that call is marked down for every team. Second, per his ruling on stacked plays: when another decision of the same team falls in the window, whose swing is being counted?

**Compute, on the families' decision records (`cases.py usual ... all --json`; if batch 18's artifacts don't hold it, say so before running it) with the series and the winners.**
- (a) For every kind of decision, call and window (60, 90, 180 s, and the exchange's end where the record has it): the price's mean at the window's end, how often those teams won, the gap. The same at the second of the call.
- (b) The gap at the call tells the teams apart from the call: a call whose teams already win more than the price says before making it.
- (c) Stacked decisions: for every kind, how many decisions have another decision of the same team starting inside their window (by pair of kinds), and the mean result by call for the stacked and the clean ones.

**Expected.** Gaps within 2 points in most cells. In the flag kinds ("their run and our answer", "run again after our cap") the call with a runner out is priced low at 30 to 60 s by 3 points or more, and the gap closes by 180 s or at the exchange's end.
**A surprise:** a clear gap at the call itself (the teams, not the call); gaps in the split or numbers kinds; stacked decisions differing from clean ones by 3 points or more.
**Wrong:** cells under 30 matches read as findings; the window's end taken past the match's end without the 100 or 0.
**Back:** one table a family: kind, call, window, decisions, matches, said, won, gap with range, at the call and at the end; table (c); MBP v Crew 18:46 as the worked case; five fresh = the five cells with the largest clear gap, each with two decisions of that cell (link and time).

## Measurement 3. Which change moved batch 18's tests?

**The question.** Batch 18 has 10 family tests "worse" against round 1's 4. Two things changed at once: the price (the stand-in to the win model) and round 2's readings (the second runner; the flag lead read with the cap at its second).

**Compute.** Batch 18's plays priced by the stand-in: the families' reports only, no reading run (the job already offered to Denning; on GitHub if it needs more than a chat should hold). 

**Expected.** The flag tests ("run again", "our answer read at 30 s") go back toward round 1's results on the stand-in: the price moved them. **A surprise:** they stay worse: the readings moved them, and measurement 2's flag gaps are then not the cause.
**Back:** the 60 tests in three columns (round 1 on the stand-in, batch 18 on the stand-in, batch 18 on the win model), each with its figure and range; the count of better, no clear difference, worse, too few in each.

## Measurement 4. Does a verdict hold on unseen matches? (its own calibration)

**The question.** Where the like spots say "this call gains 5 over that one here", do teams in such spots in unseen matches get about 5 more?

**Compute, on the same decision records.**
- (a) First report what `cases.py gate` already gives on batch 18, by kind: how far off, the lean, and the slope of a team's result on its call's usual (1 is right, 0 is no information).
- (b) Then the difference between calls, which the gate does not read: for each decision, the said advantage of the team's own call over the best other call (from like spots of other matches). In bands of that (under 2, 2 to 5, 5 to 10, 10 or more, and the same below nought), the found advantage: the team's result less the other call's usual. The slope of found on said, by family.
- (c) The same with the strength gap and the price at the call held level (within bands), to size the team's part.
- (d) How many verdicts of each kind have a said advantage smaller than their own 90% range: the ones a report would give as "about the same" (Denning leans to that wording and is not certain: he wants the count).

**Expected.** A slope well under 1 (0.2 to 0.5): the said advantage is larger than the found one, most where the cases are few. **A surprise:** a slope near 1 (the verdicts are sound and the "worse" tests are the price's); or a slope at or under 0 in a kind with many cases.
**Wrong:** a decision's own match among its like spots; bands filled by fewer than 30 matches read as findings.
**Back:** the gate's table; table (b) by family and band (decisions, matches, said, found, range) and the slopes; (c) beside it; (d) as a count by kind; five fresh = the five decisions with the largest said advantage in the kind with the lowest slope.

## Measurement 5. Does the price order moments as Denning does?

**The question.** He has ranked some kinds of moment from his knowledge of the game. Over the real cases of each, does the price move in his order?

**Compute, on the series, the tables and the execution records (deaths with what became of them, the base res at its own second).** For each case of each kind: the price's move over 20 s (R-985's time for a death) and 60 s, and how often the team won less what the price said just before. His orders so far (the team it happens to; "worse" = costs more):
- A backline monk's death 5 to 15 s before the base res, against 5 to 15 s after it, against after it with a res ready and him in reach, against after it in the enemy's base at 45% death penalty or more: he orders them not too bad, bad, between, decides the game slowly.
- The same total death penalty on a team: three players at about 15%, one warrior at 45%, one backline monk at 45%: spread is least bad, the monk worst.
- Who dies at about 14:00 with the base res 50 s off: a warrior, a backline monk, a monk while the other monk is hexed or pressed: each worse than the one before.
- A knight killed at about 6:00, 18:00, and 26:00 in a close match, and 26:00 when the killers are 3,000 behind on Lord damage: 18:00 slightly above 6:00; close at 26:00 above far behind at 26:00.
Further orders will come from him (the coordinator has the list); take them in the same form.

**Expected.** The price agrees on death penalty spread and on the res timing (it has both as inputs), is unsure on the knight (few matches), and cannot tell "a res ready and in reach" or "in the enemy's base". **A surprise:** a clear disagreement with any of his orders on 50 cases or more.
**Wrong:** kinds defined so that the cases differ in more than the thing ranked (say how each kind was picked and how many cases it has; under 30, "too few").
**Back:** one table an order: kind, cases, matches, the price's move at 20 s and 60 s with ranges, won less said; agree, disagree or cannot tell; two real cases a kind with link and time.

## Measurement 6. Coverage: how much of the movement has a named play and cause? (the ledger)

**The question.** His definition of coverage: of all the movement of the chance in a match, how much does the report file under a named play, with a cause. Where is the engine saying nothing?

**Compute.** Start from `tools/golden/coverage.py` (it ran in batch 18: report its output first). It files each 5 s step's movement inside one play's window, inside more than one, or inside none. Add, in a copy outside the engine's folder or in the script itself:
- (a) **By what moved it.** Each step's movement split by the win model's input groups (from each reading's contributions; see the rule above if they are not stored): flag and morale; kills, death penalty and health; the fight; pit NPCs; the Lord and the 28:00 tiebreak; where players stand (splits, pits, bases); the clock and strength. List which input you put in which group, pairs apart, for Fable Analysis to check.
- (b) **Named play and cause.** A step counts as accounted for when it lies inside a play whose kind concerns the group that moved it (flag inputs in a flag play; NPC and Lord inputs in a split, push or Lord play; kills in the play of the fight they happened in). Give the map of kinds to groups you used. The rest: inside a play but moved by something that play does not concern; inside no play.
- (c) **Stacked plays.** For steps inside more than one window: is the movement from different groups (so it can be shared out by cause) or from one group (so it cannot)? By pair of kinds.
- (d) **Flicker.** Movement undone within 15 s, by group.
- (e) **Quiet stretches.** Stretches of 60 s or more inside no play in which the chance drifts 5 points or more in sum.

**Expected.** I have no figure for the share inside no play: that is the finding. Flicker a fifth to a quarter of the movement of large steps, mostly from the counts of who stands where and the fight state. **A surprise:** over 30% of movement inside no play; or over 40% of movement inside a play moved by something the play does not concern.
**Wrong:** a step counted twice in the shares; a match with no series read silently (the script stops, R-460).
**Back:** the shares as one table (accounted for; inside a play, another cause; inside none; flicker), whole and by stage of the match; (c) by pair of kinds; the 20 largest "inside none" items and the 10 largest quiet stretches with link and time; RACK v OG 5:46 to 7:00 and One v Team 22:30 to 23:10 as rows showing where each step was filed.

## What runs at once

All six are independent once the artifacts are downloaded. Four builders:
- **Builder A:** measurement 1, then 5 (same data: the series, the tables, the execution records).
- **Builder B:** measurement 6.
- **Builder C:** measurements 2 and 4 (same decision records).
- **Builder D:** measurement 3 (a GitHub job; small).
Three builders at a minimum (D's job given to C). The download is done once, by whoever starts first, and shared.
