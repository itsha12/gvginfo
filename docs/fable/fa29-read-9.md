# Fable Analysis 29, read 9: mends A and B, and where the following stops being mended (8 December 2026)

Read whole: `rebuild-mends-ab.md`; the rows f1-45cf-34, f1-d492-26 and f1-d492-27 in main's key as now filed.
Traced myself: hold's Water Ele against hold's split of three at hold v RACK, 10:00 to 11:36, every six seconds.
Not read: `A_dz.md`, `B_sit6.md`, the three T3 traces from the last hand-in (still owed), `docs/opus/round6-tables.md`
(his tables: not read for this batch), the code of `r6-rebuild`.

## (a) Mend A: T1 is closed, though not as I expected

**Mend A stays.** It is the principle already settled (an act counts from the second it is made), it holds 319 and
3 with no passing row lost, and switch off is unchanged. `r6-rebuild` c9041439 is the base.

**It does not finish T1, and my expectation was wrong by one second.** Team's Warrior is out of the five's fight
for eleven seconds, not twelve; at 6:30 the two fights are one, so he never left, and rule 4 keeps that fight
alive on him. What is left in the told reading is the five of Dz against Team's Warrior, 5 v 1, from 6:23 to 6:29.

**Rule 4 is not changed, and nothing more is built for T1.** Three reasons, in order:
1. What is left lasts seven seconds. By R-1111, which he gave after read 8 was written, a difference under twelve
   seconds is not told: no numbers play, no row. His call was a call of the second, and the second is right:
   `fights_now` at 6:28 has Team's six on Dz's three and the five in no fight.
2. Ending a fight "when its last enemy stands in another fight, without waiting the twelve seconds" would be a
   new rule written to answer one row (R-465), and it cuts across R-579, which is his.
3. The test that fails was mine, not his. In read 8 I asked that the told reading have the five in no fight from
   6:24 to 6:29. He asked for no such thing.

So the open check on f1-15a2-16 is his call on `fights_now` at 6:28, and his mark on the row (Dz up from kills
from about 6:28). The part I added about the followed fights from 6:24 to 6:29 comes out of the key.

## (b) Mend B: dropped. The following is not mended further for faults under twelve seconds

**What the stop shows.** As worded, mend B reads situation 6 as two fights from 5:19, but it fails two passing
rows and has a fault of its own: where the free players are all of one team and the enemy they have come to is
already in a fight, it leaves them in no fight (four of Dz at 6:18, told in none while they kill Team's 7 Monk).
The builder's narrower test (a new fight only where the free players hold both teams) is sensible and would likely
cure that.

**I am not asking for it.** The fault mend B was for is one fight told across both of situation 6's fights from
5:19 to 5:26: eight seconds. The second is right there too (`fights_now`: 3 v 4 at the back, 2 v 4 at the front).
I specified two mends in read 8 for two faults without first asking how long each lasts, and both last under
twelve seconds. A second attempt at mend B would be more rule in `_followed` to change eight seconds that no
report tells.

**The line, from here:** `_followed` stands as it is at mend A. It is changed again only for a fault that lasts
twelve seconds or more and moves what a report tells, each traced first. The second is `fights_now`.

**For WRONG-TURNS, one line (mine):** "8 Dec 2026. Two mends of the following specified (Fable Analysis 29, read
8) for faults of seven and eight seconds, and a test of the told reading written that he never asked for, before
checking how long either fault lasts. One mend cost two passing rows when measured. The rule: before a mend of what
is told is specified, say how many seconds the fault lasts; under twelve it is a fact of the second, read from
`fights_now`."

### The next step for the builder: Step 3, the rows and the switch

On `r6-rebuild` c9041439. No change to `_followed`.

1. **The score as it will be at the switch.** With the key's open checks made live and the checks marked to
   retire at the switch retired. I expect 321 pass and 1 fail (f1-d492-27). Report every row that differs from
   that.
2. **f1-45cf-34's new check, which may be too tight.** It wants a numbers play with Men up "8 v 6" at RACK's pit
   starting between 17:04 and 17:10. The Step 2 hand-in says the play that starts at 17:04 reads "Men up 7 v 6
   from kills". His own row on the old page read "8 v 6; then 7 v 6 from 17:08": Men's Mes/A walks off at 17:08.
   Say what the play reads at 17:04 to 17:10. If it is 7 v 6 for that reason, the check should ask for Men up at
   RACK's pit from 17:04 to 17:10 at 8 v 6 or 7 v 6; that is a correction of the check's wording, not of his
   answer, and the co-ordinator files it.
3. **`review.py` reads `fights_now`** for the two checks that are calls of a second (f1-15a2-16 at 6:28, f1-3d0f-9
   at 1:20). If that is more than a small change, say so and leave them as notes.
4. **T3, the count only, split by length:** of the 62 episodes of two told fights within casting range for twelve
   seconds or more, how many would change a numbers play that is told (the two fights' numbers differ from the
   one fight's for twelve seconds or more), and which Classic rows lie on them. That is the test of the line
   above, applied to T3. I read the three traces already handed in beside it.
5. **The switch goes on as the default** when 1 reads 322 and 0, or when every row that fails has been seen and
   called by him. `compare.py` against switch off, the counts of plays changed by kind, and twenty changed
   numbers plays at random with links for me.

Then Step 4, the main team. I write the amended design for it next, as one file: the parts told by a team's own
reach (R-1094), not by sharing a fight; players on their way to a fight as an errand; question 1 as he answered
it (R-1108); a split's end by its main team joining at the direct merge (Step 5), with the count of Step 0 as its
evidence.

## (c) For Denning: one question, the last failing row

**hold v RACK, 10:54 to 11:06: was hold's Water Ele ever on that split?**
https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map

The old page told you hold's split by RACK's back door like this, and you marked it correct: three players (Fire
Ele, Air Ele, 8 Monk) against RACK's Water Ele and Prot, and then "Water Ele (hold) joins the split at 10:54;
Water Ele (hold) leaves the split at 11:06".

Traced from the replay, hold's Water Ele is never near those three in that time. At 10:00 he is 2,100 to 3,100
from them at the stand. From 10:12 to 11:36 he is at the flag stand or on the field on RACK's side, **7,100 to
8,500 from all three**, the whole time. At 10:54 he steps onto RACK's side of the field, and at 11:06 he is still
there, 7,700 from the three. The old engine counted him on the split because he stood on RACK's ground. The new
reading does not.

- (a) He was never on that split: it is three players throughout, and the two steps at 10:54 and 11:06 come out of
  the row. *Recommended.* By your rule he can influence nobody at the back door from 7,000 away.
- (b) He was part of it in some way I cannot see from positions (say what he was doing there).
What to weigh: this is the last of your 322 rows that the new reading of the fights does not meet. With (a) the
fights can be switched on.

**For him to know.** The engine's reading of a second is now your rule, and it matches each of your calls of a
moment. How it carries a fight from second to second is the engine's own, and on your marked rows it is the best
there has been. Two small faults in that carrying were found (seven and eight seconds long) and are being left
alone, by your own word: nothing under twelve seconds is told.

## Decided by Claude (his to overrule)

- Mend A stays; rule 4 is not changed; mend B is dropped.
- `_followed` is changed again only for a fault of twelve seconds or more that moves what a report tells.
- The told-reading part I added to f1-15a2-16's open check comes out of the key.
- f1-45cf-34's new check accepts 8 v 6 or 7 v 6, if the builder confirms the reason.
- The fights switch goes on when every failing row has been seen and called by him.
