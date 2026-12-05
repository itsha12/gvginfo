# Direction (Fable Analysis; replaced in place, read first by every Fable Analysis session)

State: 5 December 2026. The price is settled (`docs/fable/price-call-1.md`). The way to the better call has
changed (R-1038): his hypotheses are tested on their direct results and then priced, and new hypotheses come from
blind situations he judges. The first five are read (`docs/opus/hypotheses-1.md`). The even fight is no play of its
own (R-1034). The push on the Lord waits for his answers (R-1030). His marks on the first ten situations are read
and give twelve more hypotheses; the usual-deaths yardstick is specified (R-1041, R-1043).

## What the engine must do (his three needs, paraphrased)
1. **Coverage:** the report gives a named play and cause to the chance's movement. No big swing, and no long stretch
   of small ones, where the engine sees nothing.
2. **Accuracy:** a team said to be at 80% wins about 80% of the time, at every stage. The price must not be the weak link.
3. **True verdicts:** "teams in this spot gained 5 running and lost 10 holding" must be true of teams in that spot.

## The standing rule (agreed by him, 4 December)
No proposal reaches him until it has been checked against four things, and it says plainly what it has not checked:
1. his rulings on the topic (`docs/RULINGS.md`, by way of `docs/DEFINITIONS.md`);
2. his Denning lines on the topic (`knowledge/tactics.md`), each of his examples run through the proposal;
3. his marks on the topic (the review key, the flag card marks, the Lord and execution rows);
4. the engine as it is today (the code and `docs/ENGINE_NOTES.md`), including what already does the job.
Fable Analysis works from his exact words, not a summary, and reasons about the project as a whole: before a step is
specified, ask which of his three needs it serves and how he would know it had.
**The flag and Lord proposals wait (their eight questions are not to be answered now).** None blocks the hypotheses.
Five are put to him as blind situations instead: a Lord attacked with no play holding it, and what he calls both
teams in each other's bases (One v Team 22:20, Book v hook 22:25); when to send the first runner; no flag sent while
their boosts land; a held team's flag. Two wait for the report's final form: how a Lord killed before 21:00 is told,
and the flag told in five states. One stays owed: the price does not see a Lord about to die, put to him again at the
next fit or when a Lord hypothesis needs a price. Nothing on the flag or the Lord push is built meanwhile. Whether a
call was the better one is found by the hypotheses (R-1038, below).

## How the better call is found (R-1038, R-1032)
- **What was tried and is closed.** Setting teams who made one call beside teams who made the other in like spots does
  not name a better call for the flag decisions: no method's verdict holds on matches it has not seen
  (`docs/opus/status-quo-measurement.md`, `docs/opus/call-test-67.md`). Two reasons, both permanent. Teams choose their
  call, so where his rules bite hardest nearly everyone makes the same one and the other side has no cases. And the
  price is fair for a team one player down in every kind of spot, so a flag call by itself moves the win chance by a
  fraction of a point: the points are won in the fight the call sets up.
- **The method now.** A hypothesis of his names a situation, a choice and a result that can be seen in the match (a
  kill, deaths, the flag in, the runner dying). It is tested on that direct result, on every case in the data, with
  the fight held alike and a check of what would show if nothing were there. The price then says what the result is
  worth in the spot. Win chance is read second, never first: it is the noisiest thing that can be measured.
- **What the price can do with a result.** It sizes a death by the seconds to the base res (about 4, 6 and 9 points in
  a close game) and by the players left, and it is fair afterwards whoever died. A monk down 45 s or more costs about
  5 points more than another player down as long; a monk lost with no res ready is the one place it looks too kind.
- **Three kinds of answer, all results.** A hypothesis holds; it shows no difference; or there are too few cases to
  say. The third is not a failure and is said as it is.
- **Where hypotheses come from.** Real moments described in text for him to judge blind: no outcome, no win chance, no
  engine reading, a line for his reason. His reason is turned into the next hypothesis. Easy moments first (one
  decision live, the game in the balance), then two decisions at once, then sequences. He marks them on the site
  (`#/situations`, R-1040): a choice, a reason, what it depends on and what the description left out, saved to
  `data/situations/marks.json`. Sealed answers never go on the page or in the repository.
- **His earlier marks.** The 67 flag card marks were made with the engine's reading on the card and carry no reasons.
  They are not used as a test of a call again.
- **Read so far** (`docs/opus/hypotheses-1.md`): a spike on a player at -16 to -30% kills 11 points more often than on
  one at 0 in a like fight, below -30% 19 points, and a boost gives no protection (holds). With two or more of their
  damage dealers dead, staying or running on the 8 monk gives about one more kill in 90 s than running on a damage
  dealer, with the fight held alike; the 8 monk's flag gets in about 14 points less often (holds on kills). Running a
  flag while two or more are away on an unanswered split: no difference in his picture. Capping first as eight against
  seven with one back: too few cases.
- **What his sentence needs, part by part (R-1041 to R-1043).** What happened and what the deaths cost are read. The
  call comes from the hypotheses. "The execution was lacking" means the team's deaths set against what teams on those
  terms usually take (R-1043): the usual-deaths yardstick. A call is judged also when the game is already tilted, its
  worth given as it was (R-1042): the figure comes from the direct result and the price, and is often about a point.
- **Coverage is counted after each batch (R-1041).** Of the decisions a stored report lists (about 25 a match), how
  many a hypothesis that holds speaks to. After the first five: about 2 in 25. Situations are aimed at the commonest
  moments: numbers at the main fight (6 a match), splits (4), their boost coming (3), a team pinned (3), the base res
  (2), a push on a flagger (1 to 2), the opening (1).
- **No Lord or split hypothesis is read on the win chance 90 s on.** Its direct result is the Lord dying or the NPCs
  taken; the price does not see a Lord about to die until his last seconds.
- **From his marks on set 1:** how long an advantage lasts decides whether to press it or run; monk energy on both
  sides is in four of his ten reasons and no reading uses it for a call; he names an order of acts, not one act; his
  default flips on conditions he states. Hypotheses H6 to H17 follow from them (the list is with the hypotheses lead).
  First batch: a numbers edge by how long it lasts and their monks' state (H6); a main group three or more down by
  its own split, fall back or stay (H7); a split that has hit nothing, called back or left (H8); their runner picking
  up while we hold the stand and are up, push on him or not (H9); whether a kill on a player on death penalty leads
  to more kills on him (H12).

## Where things stand
- **Nothing interim (R-1023).** He uses no report until the project is complete. No stop-gap line and no "until it is
  built" wording. What will be built is built by the end; what will not gets a permanent answer agreed with him. Before
  writing "for now" anywhere, stop and name the permanent answer.
- **The price is batch 18's win model, as it is.** No forward part, no narrow readings as inputs, no roll, no new fit.
- **It is read two ways.** Verdict windows read it as it stands. The ledger and the shown curve read the steady price
  (the middle value of the seven readings centred on each one), each swing shared out by cause from the model's parts.
- **A better call is named only where one of his hypotheses has held on its direct result** (R-1038, with R-1008). No
  like-spots verdict names one. Their boost 30 s away is no decision (R-1018) and its slope is not used.
- **"Could have run" is R-1014's three tests** (someone to run, a flag to run, time), used only to say why a team could not.
  A runner in the fight is not stopped, and "could have" is not "should have": a team may leave a flag out because the run
  would cost too much or their boost would give them little (R-1017). Such a line never reads as a fault.
- **The 30 s question is asked too late to be a decision** (R-1018): 839 of 1,025 teams that sent none could no longer
  run. No lines are written for it; proposed in its place, the last second anybody could still set off.
- **A general fact is not a tactic** (R-1013): what the data knows about a pair of calls in general is kept in
  `docs/fable/findings.md` and checked again as matches are added. It goes neither on the tactics page nor into a line.
- **The ledger works.** An average match has 106 win points of real swings and 19 of drift. 66.5% of swing points are filed
  under a play that concerns their cause (59.7% if the Lord's share under splits is counted unfiled; 65.2% without each
  match's last swing). The hole is one thing: about a quarter of all swing points are kills and the turn of a fight where no
  play is running, through the first twenty minutes.
- **The weight of the report** is on what happened in each play, which play moved the chance (the ledger) and why each kill
  and death happened (the execution reading). He says a lot of the game is decided in even fights with no decision attached
  (R-1015), so the execution reading carries those minutes.

## Why (one line each)
- Timing: 2.2% of the price's next-minute move can be foretold; 3.6 of 313 points a match are filed under the wrong
  play at a res, a boost or a Lord kill.
- Flicker: 52% of all movement is undone within 15 s. Smoothing inside the model tests worse, so it is done in the reading.
- Verdicts: in kinds with many calls the like spots know which call usually does better, not this spot's gap (within a pair,
  nought or below).
- Their boost: the slope among teams with a run open (1.47) is real as a figure (no information gives -0.01) but all of it is
  the 79 decisions with the flag already in a player's hands; with the flag at home, nothing (+0.19).
- What a boost is worth: where the boosting team is at the full +10%, running or not makes no difference (slope -0.24); with
  room the slope is 1.05 and the price falls 2.1 over the window. The price sees it, as he reads the game (finding 11). With a
  run open the trouble is there either way (-5.7 and -5.9 at the window's end).
- The base res does not bend a verdict, and returns unfiled are 1.3% of swing points: question 3 is closed, R-1012 stands.
- The Lord with no play is 0.4% of swing points because a split holds it; 3.1% of side points sit under "split (defender)",
  the wrong name for a main team on a Lord.

## The plan
1. **Jobs 1 and 2 (the price's parts; the steady price and the ledger): built**, on `price-ledger`, not merged. Before they
   land: the plays compared with the run before (nothing may differ), the development set, `review.py score` with main's key.
   The first GitHub run after landing is a trial at his word, and its series must equal batch 18's (calibration 970818d5).
   The ledger is shown in no report until Fable Analysis has read the twenty random swings (in `price-m9-ledger.md`).
2. **Job 4, the next round (R-1016), at his word for its list:**
   - the push on the Lord before 28:00: held until he answers Fable Analysis's proposal (R-1030); its builder does
     not start;
   - the even fight is off the list as a play (R-1034): a decision sets the terms of a fight and the fight is where it
     is carried out. What a fight on given terms usually costs is the usual-deaths yardstick (R-1043): specified as a
     measurement on stored data, terms only (numbers, death penalty, monks alive, place and NPCs, res, the minute; a
     second version with monk energy), nothing that is itself execution. No line says a team's execution was lacking
     from it unless a guild's gap in half its matches goes with its gap in the other half;
   - beside these, the hypotheses: each new one read by an Opus builder on stored data, results to Fable Analysis.
     None changes the engine until Fable Analysis specifies a reading from the ones that hold.
3. **Reading's steps after those plays:** 8 (the setups of a kill attempt's skills), 7 (a play's figures: setups, Spell
   Breaker, interrupts), 10 (the way the flag is run), then 9, 6 and 11.
4. **Job 5:** the lines by the rule above; the shown curve is the steady price. No lines for the three flag questions:
   what the boost would give and the numbers at the main fight are facts on each flag decision.
5. **Beside these:** the faster Train batch and trial (Opus, under the standing yes).

## Ruled out
- The short roll; a forward part on the win model; the two narrow readings as price inputs; going back to the stand-in.
- Choosing a price input by the whole-match test alone (it stays as a guard; fairness is judged by the ruler).
- New matches for now (his word). "About the same" is cured only by several hundred more.
- Coverage counted step by step, or on the broad map.
- Naming a better call from a kind's slope alone, or from a pair's slope where a call's ruler gap is clear at the window.
- Reading a ruler gap at the call's second as "the teams, not the call". "Won" is the match's end and holds whatever the
  call cost. The gap at the window's end is the test.
- Building a reading of a snared or pressed runner: nothing in a line depends on it.
- A flag record for each boost clock, or for each stretch from cap to cap (R-1024): neither is a decision.
- Replacing the flag cards for their run answered and run again: they are sound in form and carry his 67 marks.
- A flag question asked at a second that is no event in the game (30 s before a boost).
- Judging a call by the status quo it leads to, by the price of both status quos, or by like spots drawn from every
  stretch in a like status quo (R-1035's measurement: neither passes).
- Testing a call on win chance first, or on teams who made each call without a direct result to compare.
- Taking the conditions of a call from his marked flag cards: they carry no reasons.

## What waits
- **Doubts about the plan itself** (`docs/fable/plan-doubts.md`): his third need is not met and that was filed as a state;
  the even fight may lift coverage by definition; the Lord push has an existing reading not yet read; the ledger's random
  swings are unread; the Reading order and "one more fit" were set without reading `EXECUTION.md` and `PLAN.md`.
- **The flag decisions, the round after next** (R-1019). Three proposals of Fable Analysis 3 are withdrawn as the
  definition: the boost clock, cap to cap (R-1024), and questions A to G (`price-answers-read-4.md`; kept only as a
  checklist with its table of his 26 examples). The working candidate is Fable Analysis 4's cold read: the flag's three
  standings (nobody on it, on its way, in hand) by whose stand it is; a decision is an act (a team changes its flag's
  standing, read at that second: R-461, R-485, R-471) or a pass; the result read at the end of the exchange (R-967,
  R-986, R-984); completeness as a count (every run and cap on a card of the team that made it). Checked against the
  code: every flag play today opens only on the other team's run, and a held team is skipped (R-434). Cautions
  (`fa4-read.md`): passes are still a list; two prices round a wait do not measure the wait; the judging is unchanged.
  **Nothing goes to him until the builder's count (`docs/opus/flag-questions-count.md`) is in.**
- **Whether the opening tells his three flag decisions** (flag brought up or left back, a player left back for the second
  run, cap first): not checked. Check it when Reading's step 9 is specified.
- **The findings page after every batch that adds matches:** each finding marked held, faded or turned.
- For the next fit of record, whenever it comes, each judged by the ruler: an undefended split (5 too kind); a runner on his
  way home for his own flag (finding 6; it may instead be a team keeping eight at the stand to try for a kill, see the count).
- R-1012's three standing triggers: his marking finds the curve not believable at a res; a new fit of record for another
  reason; the push on the Lord built and moments like Book v Fun 1:55 still not named.
- "Flag and morale with no play" (5.1% of swing points): the ten largest are in `price-m9-ledger.md`, not yet read.
- Readings the price lacks for his "depends on" (energy near the floor, a snarer's place, a flag truly returned,
  whether a res can be interrupted): none is built until a line in a report needs it.
- The last minutes' view (R-975, R-977). The stale line in the learning report ("priced by the stand-in").
- **From the hypotheses, for the next fit of record,** each judged by the ruler: a monk lost with no res ready (a team
  then does about 3 points worse than the price says); a death with the base res 20 s or less away for a player who
  comes back at the base (about 2 too kind); a death on heavy death penalty (the price takes part of the cost up to
  90 s late).
- **Readings the hypotheses that hold will need:** at a spike, whether a lower-morale target stood in reach, and
  whether each target stood in reach of his own monks; at two or more of their damage dealers dead, who took the flag
  and when. Not specified. What a fight on given terms usually costs is specified (the yardstick, above).
- **What each kind of missed fault costs** (his thought, for later): the yardstick at the level of the fault. His
  guess as a hypothesis: a missed interrupt is less deadly than a missed prot, which is less deadly than a missed
  heal. It needs the kill attempts the target survived, with the same save open, not only the deaths.
- **The situations' descriptions lack, by his marks:** each team's snares, interrupts and res skills; whether a
  target stands in reach of his own monks; where a dead player died; an option for an order of acts.
- **Still open with him:** how long a player raised at the base res takes to rejoin the fight; what a lone player
  between fights usually is; whose a kill is when a decision set the terms (Fable Analysis 9's note); three readings of his marks on set 1 for him to correct (in 4, waiting for the answer means the
  main group falls back and takes a flag on the way; in 2, a flag in a weapon attacker's hands costs his damage; in 7,
  both acts, the split pulled back and the flag run); what counts as a snare.

## How a result is judged here
- Results, not summaries: the tables, the test moments, and fresh moments with link and time.
- Every figure with the matches it rests on and a range from drawing whole matches again; under 30 matches is "too few".
- A reading is not advice until its held-out test shows a gain.
- A measurement's own build is checked before its figure is believed: ask what it would show if nothing were there.
- A gap that shows on every price may still be the price: all three can lack the same reading (finding 6).
- Before proposing to replace a reading, read how it is built and his marks on it. Before proposing a unit, run every one of
  his examples through it, and ask where the price is read.
- When his judgement of a moment and the data differ, find what he is using that the engine is not, and measure that.
- A hypothesis is read on its direct result with the fight state held alike, and again inside one match where the
  same team made both choices; a figure that is gone once the fight is held alike is "the team was winning anyway".
- The cases are read, not only the tables: ten at random a side, and every case where there are few.
