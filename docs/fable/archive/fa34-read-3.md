# Fable Analysis 34, read 3: the two things owed before the switch (9 December 2026)

**In short.**
1. **The flag play at BcS v hook 6:34 is not 7a's fault and does not hold the switch.** The one reader of a
   play's `moment` (the known truth T7, "their single run answered by a run or a stay") takes whichever moment
   of that team is nearest the play, of any kind. I counted it as it is today, before 7a: of the 513 flag plays
   that truth takes on the development set, **83 already hang on a split or a numbers moment, not on a flag
   moment**, and where both figures exist (58) they differ by 0.05 flags or more in 46, by 0.21 in the middle.
   7a adds one more. The looseness is in the truth's reader and is older than this round.
2. **So: neither -0.35 nor -0.16 is "right"; the truth should not read through `moment` at all.** A small
   item of its own, outside the engine, specified in (b). Not before the switch.
3. **`other_fight` stays as built**, pointing at any stretch of the other fight, told or not. Dz v Team 7:16 is
   a true fact beside the play (one of Dz stood against two at the stand for ten seconds). One caution for
   whoever reads the key, in (c).
4. **Step 7 has nothing left that waits on me before the switch.** Men v hold 10:40 stays open (read 1, c).

**For Denning: nothing.**

**Read whole:** `rebuild-step7b.md`; `truths.py` `_flag_answer`; `jobs.allocation`. **Measured by me**
(`fa34-read-3/mom.py`; my scratch of c77c8935, the hold on, no 7a): every flag play T7 takes in the 82 games,
the kind and second of the moment it hangs on, and its own team's nearest flag moment with its 90 s figure.
**Not read:** `keys_7b.md`, the patch, any replay; T7's own table.

## (a) The count

`allocation` gives each play "the moment of its team nearest its start" within the read window, whatever the
moment's kind. T7 then reads that moment's flag lead and its change 90 s on.

| Flag plays T7 takes (their single run; ours a run or a stay), 82 games | 513 |
|---|---|
| Hang on a flag moment | 419 |
| Hang on a split moment | 35 |
| Hang on a numbers moment | 48 |
| No moment in the window (not read) | 11 |
| Of the 83: no flag moment of that team in the window at all | 25 |
| Of the 83: both figures exist | 58; 46 differ by 0.05 or more; middle difference 0.21 |

The largest: meow v One 6:02 (a stay), +0.62 from the numbers moment at 6:04 and -1.44 from its flag moment at
6:13; hold v BcS 14:00, -0.69 and -2.07; OG v cope 20:32, -1.23 and 0.00. Every numbers or split row added to a
match can move this truth's rows, and has been doing so in every round.

## (b) What to do with T7 (a small item, not in the engine, not before the switch)

The truth's own words: "the change in flag lead at the fixed 90 s record". A flag play carries its own fixed
record, read at the second the play is told (`state`, `after`, as `cases.py` reads it). T7 should read the
play's own, and `moment` drops out of it. *(Added by me: that the play's own record is the one meant; the
docstring does not say whose.)* For a builder, in `tools/golden/truths.py` only: `_flag_answer` reads
`p["state"]["flag_lead"]` and `p["after"]["90"]["lead_change"]`; report T7's table before and after, the rows
that enter or leave, and whether T7 still holds. If the play does not carry those keys for every flag play it
takes, stop and say so; do not fall back to `moment`. T7 is "Claude, approved": if its verdict changes, that
goes to him with both tables; if only its figures move, it is reported.

## (c) `other_fight`

Leave it. Two cautions for its readers, to go in ENGINE_NOTES 12 with the next commit there:
- it can point at a stretch that is told as no play (Dz v Team 7:16: ten seconds, R-585); `from` and `to` say
  how long it lasted;
- its counts are at the play's first second, not the other play's headline. **The count of pairs I asked for
  before Step 8 must not add these keys**: it adds the two stretches' counts second by second (`ns` of each).

## (d) Where Step 7 stands, for the handover

Built and committed, switch off: 7a (48142727) and the keys (0dbe2a5e). Not built, open: Men v hold 10:40 (read
1, c and d; needs "the rest of his team by the second" from Step 6's ground and his call on a defender who
trades with nobody). Kept for his marking: the 16 new situations; Men v RACK 12:22 to 12:40 (a seven on seven
told as two fights); hold's Mesmer at Men v hold 10:40; Team's Hammer and 7 Monk at 옷옷옷옷 v Team 17:36. Owed:
the count of overlapping pairs before Step 8; the moved plays of candidate A2; Men v hold 13:52 to 14:52.

## Decided by Claude (his to overrule)

- The flag play at BcS v hook 6:34 is left; the switch does not wait on it.
- T7 is to read the flag play's own fixed record, as a separate small item in `tools/golden`.
- `other_fight` is not narrowed to told fights.

**For WRONG-TURNS, one line (the project's, found by this read):** "9 Dec 2026. The known truth T7 read each
flag play's figures through `moment`, the nearest moment of any kind; 83 of its 513 plays hung on a split or
numbers moment and 46 of 58 gave another figure. Found only because a new numbers row moved one. The rule: a
check that reads a play through a link to another record says which record it means, and a new kind of row is
followed to every reader of that link before it lands."
