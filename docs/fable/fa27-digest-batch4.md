# Fable Analysis 27: digest of batch 4 (7 December 2026)

Read: r5-12.md step 3 and `r5-12/step3/` (hdm v Men decision by decision with his calls; the ends of the other two commentary
files; thirty of the "ten of each kind"; the summary), r5-14c.md whole, r5-9.md "Batch 3", r5-11b.md's additions.

## The trial is a go once r5-checkpoint's checks pass, without item 14c

## 1. Item 12 (r5-decisions 24f6153e): ready for the trial

Read against his calls in hdm v Men (https://gvg.report/report/0f1fd794-46cd-5fb1-a661-a7ec5f1cbadd#map), the record sees
the game the way he called it:
- **0:23 to 1:44:** hdm's double run with the Mes/A sent before the cap; his calls at 0:25, 0:44 and 1:32 all fall in it.
- **0:32 to 1:52:** Men's second flag on Hammer B, held at the stand 17 s, then on the Mesmer 24 s; his 0:44 ("on a Warrior,
  cannot cap, will drop to a Mesmer") and 1:14 ("drops the flag to the Mesmer, as predicted").
- **3:54 to 5:54:** Men's sit. Capped at 3:54 a flag up, no set-off for 311 s, 96 s meeting the stay's test from 4:06, the
  lead spent from 1.0 to 0.3, ended by the boost; his 3:53, 4:15, 4:52 and 5:53 all fall in it.
The two calls it misses (Crew v hook 0:15, Men v HC 7:25) are round 4's split records, as the builder says: items 9 and 10.
The thirty random decisions read are consistent in themselves (cap, wait, what ended it, who dropped where, who answered).

**Known gaps, to go in ENGINE_NOTES 51 as they stand (none stops the trial; nothing reads the record):**
1. A sit that goes on past the team's own boost has no window after the boost (Men's runs to 9:19; the window ends 5:54).
   The wait to the set-off (311 s) is stored, so it can be read; a later round gives it a window.
2. A double run and its flag run are two decisions with one window and the same figures; any count must take one.
3. Their monk's band is not read at the start on about a quarter of decisions.
4. Splits and answers rest on round 4's split records and today's groups.
5. Some "after our cap" entries print "team 2 (team 2)" for the team. Check before the trial that the record itself stores
   the team's tag there; if only the hand-in script drops it, leave it.

## 2. Item 14c (r5-main-team 74b9a4ec): does not join, in whole or in part

- The hand checks are about even (numbers job 3 new against 4 old; dying monk's group 2 against 5; reading 3 at 5 and 5;
  moves home 3 against 2 with 3 new wrong). Only level seconds is clearly better (7 against 0), and it alone is not worth
  a cherry-pick across a commit it depends on, the night before the one trial.
- **What it found is worth more than the swap.** The engine's reading of the main team (R-335) is itself faulty in four
  ways: it takes the pair with the flag as the main team while the fight is elsewhere; it chains in a player 1,300 to
  1,600 off; its label jumps between groups; and it flickers every 2 s (the two RJT v RACK rows he marked right).
- Two of the facts ask a question the main team does not answer: "who was with the dying monk" and "was this death at the
  main fight". Agreed: those are read from the player's own fight, not from the main team.
- So item 14c goes with item 9, after his answer on one fight: the main team's reading is rebuilt first, then the readers
  move. The branch is kept as it is.
- **What this means for the trial's tables:** `kill_terms` and `decisions` read the main fight from who is away, which
  rests on this same main-team reading. Where nobody is on a split (the run, the stay, eight on eight) the main team is
  nearly everyone and the figures are safe. Figures from seconds with a split out are marked "on today's main team" and not
  put to him.

## 3. Item 9 (r5-fights 44726885): build the narrowed out test now

- The mirror is right and stays (Men v RACK 13:26 now dates inside his row's window).
- The narrowing does not wait for his answer. Two players who are in no raw fight holding each other in a fight 11,000
  away is wrong under either answer: under (a) the fights by acts are still what reads splits and small fights. Build it
  behind the switch (an enemy holds a player in a followed fight only if that enemy is himself in a raw fight with the
  fight's players), count again, and score again against his 323 rows. Still nothing switched.

## 4. Item 11 (r5-ratio 09ab2b51): accepted

Kills ahead so far is in; the table and page scripts are ready. One change to the naming before the tables are made: a
cell under 30 matches gets "too few", never "even: kills both ways" (a wide range that takes in nought is not a finding
of evenness). On the development set five on three at eight on eight already reads "even" from the edge where the ruled
label said "expected" on every second, which is R-1090 doing its work.

## 5. What is left

**Before the trial (r5-checkpoint):**
1. Join 24f6153e; the development set, `review.py score` with main's key (323 Classic), `compare.py` against main: nothing
   differs but `kill_terms` and `decisions`.
2. Point 1's fifth gap checked; the five gaps written into ENGINE_NOTES 51.
3. The readability test on the model page's new section, by a fresh session.
4. r5-runs' page script passing on the development set's stored `decisions`.
Then the one trial.

**After the trial, in one batch to me:** the ratio table and his examples named from the edge (`krtable2.py`, `krpage.py`);
the run and stay page from the stored record, beside the scratch figures already sent to him; the count of seconds in
each kind of decision and in none (R-913); "gaining on flags" (R-1081) read from the record with cases.

**Not in this checkpoint, next round:** item 9 with the main team's reading rebuilt, item 14c on top of it, item 10. All
three turn on his answer to "when is it one fight". I still owe the question on who is the split when both teams have
players out; I write it when item 9's narrowed count is in, so both go to him together.

## Decided by Claude this batch (for him to overrule)

Item 14c out of the checkpoint whole; the narrowed out test built now; "too few" before a name from the edge; figures
from seconds with a split out not put to him from this trial.
