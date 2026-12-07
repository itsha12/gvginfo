# Brief: item 12, each decision read by what it did to the numbers (round 5, R-1084; Fable Analysis 27, 7 December 2026)

One Opus builder, Reading lane. It starts with step 1 (a count, read-only) now; steps 2 on wait for item 11's record
(`brief-r5-11.md`) and build on its branch. A stored record only: no play moves, no wording, no verdict.

Give the builder, whole: Part A of `docs/fable/day-review-2026-12-07-answers.md` and his three answers of the fresh
read (the co-ordinator's words file). Rulings: R-1078, R-1081 to R-1088, R-1014, R-1057, R-546, R-350, R-408.
`docs/fable/fresh-read-2026-12-07.md` Parts B and D. Read against his words; where this brief does not settle a
judgement, stop and ask.

## What it is for

His words: "we just need to make sure the decisions that create these situations (flags, splits, etc.) are shown
because a fundamental underpinning of most of these decisions are to get to the ratios we want in order to kill."
And the end he names: a report that sees games as he does, with the data's numbers in place of his intuition on the
right play, "with execution showing when right calls don't end with the advantage expected".

So **the unit is the decision, not the moment.** For each decision the record says: what it did to the bodies and
the ratio in each fight and for how long; what teams usually kill on those terms; what it bought elsewhere; what
this team got; and, where the terms gave a kill to make and none came, why. Grid row (new): "What a decision did to
the numbers in each fight". Summing over a decision's own window is also what makes the stored state's flicker
matter little.

## The kinds of decision, and each one's window

| Kind | Starts | Ends |
|---|---|---|
| A flag run | the runner's set-off (R-546) | he is back in his team's fight (R-350's 12 s), or dead |
| Run again after our cap (R-1057) | the cap | as a flag run |
| A double run (R-1078) | the second runner's set-off | both are back |
| A stay (R-1087) | the definition of `brief-r5-counts.md`, C1b, as its count leaves it | a runner sent; the lead gone; a boost; a death on its side |
| A split | its first player leaves his main team | its players are back, or dead |
| The answer to a split | the first answerer leaves, or the split arrives with nobody sent | the split's end |
| The flag brought into a fight (R-1085) | the carrier comes within reach of the fight | the cap, the hand-off, the drop, or his leaving |

The answer to a split is stored by what it leaves on both sides, in halves: nobody sent; a monk sent; a damage
dealer sent; more. Who is "the split" and who "the answer" where both teams have players out is not settled (item
10); store the two groups and item 10's three tells (who left first, who headed for the enemy base, who was already
out as an answer) and name nothing.

The flag brought in has **three branches, each a trade** (his words: "give up flag entirely (just drop it); hand off
to mesmer (risk of return); or run in on warrior (safe re the flag advantage but you give up the kill
opportunity)"): carried in on a weapon character; handed off; dropped. Each is stored with the ratio it made
(the seconds the ratio is met with the carrier counted and not without him are already stored: `ratio_met` against
`ratio_met_all`) and what it cost or risked on flags (the flag capped, returned, lost; the seconds to the cap). No
branch is called a fault. The fourteen plays of ENGINE_NOTES 49 are its first pool.

"Capped and nobody sent" (round 4's moment) is split by the lead and by R-1014: with a lead and a player who could
run it is the start of a stay, never "nothing done"; with nobody able to run it is "could not"; only the rest stays
under "nothing done".

## The record, for each decision

1. Team, kind, start, end, the players in it, replay link.
2. **In each fight, for each side, over the window** (from item 11's record): the seconds on each set of terms
   (bodies, attackers, damage and monks in halves, the player difference, their lower monk's band); the kills
   teams usually make in those seconds (seconds times the usual rate, summed) for each side; the kills this team
   made and the deaths it took there.
3. **The same for the 30 s before the start,** so the change the decision made is on the record and not inferred.
4. **What it bought or cost elsewhere:** the tally at start and end (R-408) and "gaining" (R-1081: how far along
   each team's next run is); NPCs taken or lost; a boost landed, denied or given up.
5. **Their lower backline monk's band at the start and the end** (energy drawn down carries into the next try).
6. **Could not:** R-1014's three tests at the start, so a team that could not run is never read as one that stayed.
7. **The decision before it of the same kind by the same team,** so two stays read as one plan.
8. **Why no kill came,** where its side's usual kills over the window are well above what it made: the link to round
   4's job-stretch record (attempts, attackers hindered, interrupts on their monks, their monks' energy). The link
   only; no cut-off for "well above" is chosen here: store both numbers.

## Steps

1. **Count first (read-only, now, on round 4's trial output):** decisions of each kind a match on the development
   set and on the counted matches; how many windows overlap another decision of the same team; the middle length of
   each kind's window; how many decisions have every field readable. Hand it in before building.
2. Build the record beside the plays (a module of the reading's own; name it in the hand-in).
3. Hand in, for me to read **decision by decision**: every decision of the three commentary games' first ten
   minutes beside his calls (a check, not a pass: every session has seen those calls); ten decisions of each kind at
   random from other matches, with link and time; and three whole matches, every decision in order.
4. The checks as in `brief-r5-11.md` (development set, 323 Classic, `compare.py`: no play may move). ENGINE_NOTES
   section the same session.

## How the round passes

On this record read against the replay, decision by decision, on a handful of matches, and on calls not yet seen (a
new commentary of his, asked for). The strict moment test stays as a guard, not the pass. Nothing here is advice:
whether a call was the right one is a hypothesis test on these records afterwards, on the direct result, fight held
alike.
