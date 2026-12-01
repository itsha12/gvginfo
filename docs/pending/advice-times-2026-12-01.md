# Discussion with Denning, 1 December 2026: the advice list's three times, and what the match report is

Session: Fable, discussion only. Nothing in the repository was edited or committed. For a Reading session to file
(rulings from R-941, HANDOFF, PLAN, DEFINITIONS). His words are quoted; the rest is Fable's reading of them.

## The question asked, and the premise
- On the advice list the premise is right: `cases.advice_test(S, K, H)` calls `Scenario.read(i, K, True, H)`, so each
  row picks its advice from what did best at that row's own time. (More at the main fight after kills: push for NPCs
  60% at 60 s; at 180 s fall back 35%, push 30%, backup flag 29%.)
- In the report and on the cards it is not: advice is always chosen at 180 s (R-886; `ACCT_H`, the cards' `read(...,
  "180")`), the opening at 5:00 and 8:00. So only the 180 s rows test what a report says. Of the list's 18 "better"
  rows 5 are 180 s rows and 2 are opening rows; 11 test advice no report gives.
- He did not choose among (a), (b), (c). He stepped back to what the report is, and the question is overtaken:
  under his model each kind of decision has one time, so one row and one piece of advice.

## His model of the match report (his words, shortened only)
"Team's face each other on a match. There is a starting win chance for each team (based on builds, the line-up, the
hall). At some point in the match, they are going to come to a place to make a decision ... Flag decisions will have
a time (Time X) that it takes to display/enact/implement its win chance ... We will see what the usual Time X is for
different types of decisions. ... The report sees at Time X, Team B's win chance decreases by 10%. Now we still don't
know if that was the wrong decision or if there were other (e.g. execution) factors. So we see what teams usually do
in that situation and what the win chance usually is at Time X."
- Same call usually gains: right call, bad execution: "We list out the faults."
- Same call usually loses: wrong call.
- Same call usually loses but this team gained: wrong call, the other team's poor execution, "and we can see the faults".
- No decision (a straight 8 v 8): a death has its faults and its win chance "measured at Time Y, which is the usual
  time a death takes to fully show its results on the win chance".
- The sentence he wants, no label of the four needed: "You made decision Y (which it already does); it resulted in
  -15% WR; teams in similar situations making decision Y usually resulted in +10% WR."

- **His correction to the coordinator, 1 December:** "Time Y is not just relating to deaths, it was just an example
  of a time measurement not associated with a decision but rather with an execution (e.g. failed spike would go here
  too). Time X was just my fill in for the time before it has an effect. It will be different based on the win
  chance." So Time Y is the measured time for any kind of execution event (deaths, failed spikes, ...) to show on
  the win chance; Time X the same for each kind of decision; both read from the win chance, not set by hand.

## Where the engine differs (Fable's reading of the code and SPEC; a Reading session confirms 2 and 4)
1. No Time X: every kind is read at 60, 90, 180 s and the verdict is at 180 s. R-890 already asks for the times from
   a check; `followed` (every 30 s) was built in round 1; `cases.py times` on `round2-sentences` waits to show him.
2. The join is missing: the engine has each call's usual worth and the team's own result, but does not set the
   team's result against the usual result of its own call and list the faults (either team's) from that window.
   Decisions and execution were built as two tracks.
3. The held-out advice test became the centrepiece; in his model it is only a gate on whether like spots can be trusted.
4. A death has no Time Y.

## What he agreed (each needs filing as a ruling)
- The sentence above is what a decision says in a report; the unseen-matches test stays as a gate behind it.
- Worse than usual with no fault found: say it plainly ("I will go with your recommendation").
- Time X (R-890's check) comes first: "I think so?" The result, the usual figure and the fault window hang on it.
- Like spots: weights per kind of decision, measured (R-544's equal weight was tested on flag plays only), and a
  limit on how far a like case may be ("no like spots" in place of a figure), both checked on his marked cards
  before use: "Yes." His examples: snares matter for the answer to a run and little for push-or-backup-flag after a
  wipe; base res in 30 s matters after a wipe and little at 7 v 7 with all alive.
- The price: review and improve it, the win model the candidate to take over from the stand-in: "I agree."
  AMENDS R-904. Nothing switched until the checks are shown to him. His point: strength does not change in a game.
  Agreed reading: the strength gap sets the starting level and is never a reason the chance moved. Checks proposed:
  calibration by stage and gap; whether the price lags (predicts its own later rise) and what predicts it; likely
  missing inputs (players dead now and seconds to their return, monks' energy, whose base the fight is in, a split
  standing in a base, the match clock, which NPC was lost); stays white box. A better price shortens Time X.
- Do the faults explain the gap: test it per kind of moment (share of the gap that goes with faults found, share
  with none, which faults carry most); at each checkpoint he is shown a few of the largest "no fault found" moments.
  His doubt: "I'm just not sure we will have the data to measure this."
- A ledger that adds up: every win point from the starting chance to the end given once to a decision, execution or
  "not explained"; overlapping windows not counted twice: "I think this makes sense."
- Guilds: no filter, every guild stays in, comparison by strength gap. No note in the report (Fable withdrew it).
  His reasoning: a top team pushing a weaker one, "it will be hard for us to tell 'is 12 WP because this is a good
  play generally or is this a bad/risky play that works because the stronger team just dominates the weaker team?'
  But with equally good (or equally bad) teams, we will be able to see this." Background figures for the model page
  only: guilds behind each call; whether a call has cases between equal teams.
- Decisions with no trigger (never split, wrong game plan): "Understood"; round 3's list as it stands.
- One worked example per kind of moment, written in full sentences and approved by him before more is built; Fable
  proposes them, he corrects: "Yes." His description above is the first (a flag run).

## Open
- The example moments are to be proposed to him (not yet done).
- Whether a call is worth the same between two equal mid teams as between two equal top teams: unknown; treated as
  the same unless the "no fault found" moments say otherwise.
- The advice list page meanwhile: Fable's suggestion (not ruled) is a wording change only, marking the 180 s rows
  as the report's advice.
- Which round: Time X, the price checks and the faults-against-gap check read stored data (no measurement rebuild);
  the join, the ledger and Time Y change what a report says: a round's list, put to him.
