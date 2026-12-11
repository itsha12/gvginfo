# Fable Analysis 36, read 2: T7's fix read; the cap counted twice is a clock fault, not a lead fault (9 December 2026)

**In short.**
1. **The T7 commit is accepted** (`r6-rebuild` 92f9c7b8, `truths.py` only). T7 holds at +0.46 (0.32 to 0.58);
   the verdict does not change, so nothing goes to Denning. The thin cell stays "a stay, behind", 19 rows.
2. **Question 1: the seven later "opening" plays stay out.** "The opening" in the engine is his own definition
   (R-500, R-541: the flag plays before the first cap), not "told from 0:00" as I wrote in read 1. The similar
   cases leave out exactly the same 43 by the same key. My "nine" was a miscount of mine, section (a).
3. **Question 2: yes, it changes read 1 (b), and it changes what the mend would be.** I traced why the
   double-run arm does not carry the extra flag: it is anchored before our cap, fourteen seconds on average,
   so our cap lands inside its window and is counted once, rightly. The other arms are anchored on the cap's
   second and count it in the start and again in the change. So every arm's 90 s change holds our cap; what
   differs between the arms is the start they are matched on (a flag apart) and the second their clock starts.
   **The mend I named in read 1, `consequence` reading its first lead as `_state` does, would be wrong:** it
   would take the cap out of the run and stay arms and leave it in the double run's, a whole flag in the
   double run's favour. Section (b).
4. **Nothing is specified for a builder.** It is a fault of the flag family's clock in one group of scenarios,
   it is in the Reading lane's and the Sentences lane's files, and it goes on a round's list as written in
   (b). Step 7 does not wait on it and neither does the switch.

**For Denning: nothing.**

**Read whole:** `t7-fix.md`; `later_openings.md`; `jobs.py` 440 to 520 (the opening's test, the anchor, the
clock) and `cases.py` 140 to 165 and 390 to 434 (`position`, `cases`) at f7f7a850; R-485, R-500, R-541, R-546.
**Measured by me** (`fa36-read-2/anchor.py`; builder 5's switch-on plays file): the flag plays with
`from_cap`, the opening out, by our answer and by whether the play is told before our cap.
**Not read or run:** `t7_rows_*.md` beyond the tables in the hand-in; `capcount_on_*.md`; the matched sets
themselves; the caps of the seven later openings against the replay (I take `first_flags` as the code states
it); any flag card.

## (a) T7

Accepted as committed: one reading of the lead, the opening out, the R-460 stop on the key now read. The move
from +0.36 to +0.46 is the first correction's alone, as the builder shows; the opening out alone gives +0.39.

**The seven.** The engine calls a flag play the opening when nobody has capped yet and it is each team's first
flag (`first_flags`; R-500: "while nobody has a flag capped, nobody is behind on flags"), or a run from before
the gates. That can be as late as 6:37 in a game where nobody has capped by then. R-541 puts "the flag plays
before the first cap" out of the similar cases for the answer to a run ("a completely different decision"),
and `cases.py` does so by `p.get("opening")`. T7 is a truth about the answer to a run, so it takes the same
set out by the same key. The starts of half a flag in five of the seven are the tally of runs under way
(R-408), not a stand held.

**What I got wrong in read 1:** I wrote "nine" from the rows that 7c brought in and "told from 0:00" from
those nine, without counting the key I was specifying. 34 more were already read by the old reader. The
specification was right and its description was not.

For the documents pass: ENGINE_NOTES 21's T7 entry gets a line for 92f9c7b8 (the builder says so).

## (b) The cap at the anchor's second

The builder's count stands: 165 of 245 flag plays that are ours from our own cap are a flag apart, every other
kind 0 to 5%, and in the "Our flag just in" scenarios every arm carries it but the double run's.

Why the double run's does not (`anchor.py`; flag plays with `from_cap`, the opening out):

| Our answer | Told before our cap | Plays | A flag apart | Mean 90 s change | Anchor to our cap |
|---|---|---|---|---|---|
| a stay | no | 70 | 67 | -0.02 | 0 s |
| a single run | no | 58 | 51 | +0.43 | 0 s |
| a single run | yes | 3 | 0 | +1.00 | 32 s |
| a double run | no | 5 | 4 | +0.51 | 0 s |
| a double run | yes | 38 | 1 | +0.71 | 14 s |

A double run is told from when its second player goes back (R-485), which is before our flag is in
(`clock.before_cap`); its `state` and `after` are read at that second. The stay and the single run are read at
our cap (R-546: "counted from its own cap"). So inside one scenario named "15 s after our cap":
- **the 90 s change of every arm holds our own cap**: the double run's because the cap comes inside its
  window, the others' because the change is counted from before the cap of the anchor's second. On the change
  alone the arms are level, which is what read 1 said, for a reason read 1 did not know;
- **the start each case is matched on is a flag apart**: the others' start holds the cap, the double run's
  does not, though it is the same cap of the same run. That is the builder's 75 sets (a carrying case read
  against double runs that carry none);
- **the double run's window starts fourteen seconds earlier** than the window of the arms it is compared with,
  and its "15 s after our cap" is read on another clock.
`cases.position` prices a case's start and end from `after.lead[0]` and `[1]`, so the priced change counts our
cap in every arm too; only the matching column (`state.flag_lead`) and the flags-at-90-s figure see the split.

**So the fault is not that a lead is read two ways; it is that one arm of a decision "from our cap" is not
anchored on our cap.** R-546 and R-485 each do what they say, and they meet here.

**For the round's list, as one item of the flag family (not built now, nothing specified):** in the scenarios
that are ours from our own cap, every arm is read from one second and the cap of that second is counted once,
in the start. In that order: the clock first, then the lead. The second half alone must never be built. It
touches `jobs.py` (the anchor of a play told before the cap), `Moments.consequence`, and `cases.py`, and it
moves the similar cases of four scenarios (about 207 cases), so it is put to him on a round's list with its
moved cases read (R-898, R-899), by whoever holds the flag family then. Whether the double run's decision is
made when the second player goes back or at the cap is a GvG question, and his words of 4 December already
speak to it ("we send a player to run again BEFORE we have capped"): it would go to him with moments, not be
settled in code.

Until then, what is true of today's figures: the flag family's reading of a double run against a stay or a
single run "just after our cap" compares records a flag apart in their start and fourteen seconds apart in
their clock. Those verdicts were readings and not advice already; this is one more reason.

## Decided by Claude (his to overrule)

- 92f9c7b8 is accepted. The opening in T7 is R-541's set, all 43.
- Read 1 (b)'s named mend (`consequence` alone) is withdrawn.
- The cap counted twice is listed as a clock fault of the "from our cap" scenarios for a later round; nothing
  is built or measured further now.

**For WRONG-TURNS, one line (mine):** "9 Dec 2026. Read 1 of Fable Analysis 36 named a mend for the cap counted
twice in a stored record (`consequence` to read its first lead as `_state` does) and said both arms of a
run-again decision carried the extra flag, from reading two lines of code. Counted, the double-run arm does
not: it is anchored before our cap, and the named mend would have put a whole flag in its favour. Caught
because a count was asked for before any mend. The rule: a mend of how a record is read is not named, even in
passing, before the record's anchor is counted for every arm that is compared on it."
