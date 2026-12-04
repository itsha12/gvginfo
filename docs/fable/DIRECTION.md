# Direction (Fable Analysis; replaced in place, read first by every Fable Analysis session)

State: 4 December 2026, late. The price is settled (`docs/fable/price-call-1.md`). The verdict test, the choice check and the
ledger are read (`price-m7-read.md`, `price-m8-read.md` with `price-m8-read-2.md`, `price-m9-read.md`, all in `docs/fable/`).
His answers to all of them are in (`docs/fable/price-answers-read.md` and `price-answers-read-2.md`; `-read-3.md`, `-read-4.md`; rulings R-1001 to R-1024). The next round holds two new
plays: the push on the Lord and the even fight.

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
**Flag proposals are paused** until the cold read of questions A to G and the builder's count are in.

## Where things stand
- **Nothing interim (R-1023).** He uses no report until the project is complete. No stop-gap line and no "until it is
  built" wording. What will be built is built by the end; what will not gets a permanent answer agreed with him. Before
  writing "for now" anywhere, stop and name the permanent answer.
- **The price is batch 18's win model, as it is.** No forward part, no narrow readings as inputs, no roll, no new fit.
- **It is read two ways.** Verdict windows read it as it stands. The ledger and the shown curve read the steady price
  (the middle value of the seven readings centred on each one), each swing shared out by cause from the model's parts.
- **No line names a better call, in any kind of play.** A decision's line gives what happened and the guild's result against
  the usual for its own call (R-1008). The one pair that might have passed, their boost 30 s away (run a flag or send none),
  failed at the ruler: teams that sent none with a run open won 5.8 less than the price said at the window's end (-8.5 to
  -3.1), after the boost had landed. It is the teams, not the call.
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
   - the push on the Lord before 28:00 with leaving late (R-1010; one Fable builder; can start, it is specified);
   - the even fight (R-1015) with every death tied to its fight. **Fable Analysis specifies it first.** Begins: both main
     teams in the fight, the same number alive, no split out. Ends: a lasting numbers gap, a split leaving, a team falling
     back. No call judged. It names its row on the coverage grid (R-913).
   - Built side by side on two branches, landing together; the even fight first if only one can be built at a time.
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

## What waits
- **Doubts about the plan itself** (`docs/fable/plan-doubts.md`): his third need is not met and that was filed as a state;
  the even fight may lift coverage by definition; the Lord push has an existing reading not yet read; the ledger's random
  swings are unread; the Reading order and "one more fit" were set without reading `EXECUTION.md` and `PLAN.md`.
- **The flag decisions, the round after next** (R-1019; `price-answers-read-4.md`, which replaces the proposals of read-2
  and read-3). Both units I proposed are withdrawn: the boost clock, and cap to cap (R-1024: one stretch can hold several
  decisions, caps can be ten minutes apart, a decision needs its own second, price and window). The form is the one his
  marked flag cards already have: a question put to a team by an event in the game, the answer read over the time that
  follows (at once, waited then sent, held, a second player, nobody), a fixed window. The questions: A the opening; B
  their player sets off; C our flag goes in; D their flag goes in with no question open; E our flag in position (cap or
  hold, R-553); F our run fails (missing today); G the last second anybody could set off before their boost (in place of
  30 s). **Before specifying: the builder's account of what exists and its count (read-4, Part 3).** Four questions wait
  on him (read-4, 1.4): is A to G the right form and complete; "could not run" as no living player could make it (amends
  R-1014); G in place of 30 s; one more fit of the price before the end (amends R-1012).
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

## How a result is judged here
- Results, not summaries: the tables, the test moments, and fresh moments with link and time.
- Every figure with the matches it rests on and a range from drawing whole matches again; under 30 matches is "too few".
- A reading is not advice until its held-out test shows a gain.
- A measurement's own build is checked before its figure is believed: ask what it would show if nothing were there.
- A gap that shows on every price may still be the price: all three can lack the same reading (finding 6).
- Before proposing to replace a reading, read how it is built and his marks on it. Before proposing a unit, run every one of
  his examples through it, and ask where the price is read.
- When his judgement of a moment and the data differ, find what he is using that the engine is not, and measure that.
