# Fable Analysis 27: the two live briefs checked against his words (7 December 2026)

Read: `fable-review-handover.md`, `day-review-2026-12-07-his-answers.md` (Part A first), `day-review-2026-12-07.md`,
`round5-brief.md`, `round5-count/` (scripts and `mutual_out.json`), `r4-3.md`, `coord-handover-2026-12-07.md`,
WORKFLOW's Fable Analysis section and DIRECTION on main d8dd6300, rulings R-335, R-350, R-464, R-488, R-579, R-1072
to R-1085 by search, and `moments.py` on `engine-round-4` 369bcc46 (`linked`, `fights`, `engaged_in`, `visits`,
`moving`, `main_team`, `attempts`, `_attempt`). Nothing was run on the engine. Nothing in the repository was changed.

## Item 10 (r5-10): one change that matters, now

**On the brief's own times, "who left first" names the wrong team on its own test call.** Section 5 says the engine
has Crew's five as a split from 3:35 and hook's four as a split from 4:09 (hook split first at 1:44 and lost a
player at 3:38). So Crew's five left before hook's second split did. A rule "the team that left first is the split"
gives Crew, where his call at 4:36 is "hook splits four again; Crew defends with five". His word "again" is the
point: Crew's five went out to answer hook's first split and were still out when hook came again.

Changes to the trace (read-only, so cheap to make now):
1. Step 1's window starts at 1:40, hook's first split, not 4:00. It says why Crew's five were out at 3:35: whom
   they went to meet, and whether they ever went back to their main team between hook's two splits.
2. Step 2, for every one of the 62 pairs, not only "who left first and by how long" but also:
   - toward what each group set off (the enemy's base or NPCs, or the other team's players away from their main team);
   - whether either group was already out as the answer to an earlier split of the other team (the Crew v hook case);
   - where the two met, by whose side of the stand;
   - each group in halves (damage and monks, R-1074) and what each main team was left with. His words read an
     answer by what it leaves on both sides ("defend 1 damage with 1 monk ... both have an opportunity to kill").
3. No cut-off for "about the same second" is picked by the builder. The gap is handed in for all 62. On the starts
   in `mutual_out.json` the gaps run 0, 0, 4, 6, 6, 8, 10, 12 ... up to 830 s, with no clear break; half are over a
   minute. A long gap is a group that has been out for minutes, which is a different case from two groups passing.
4. The root in step 2 ("a split keeps who it is from when its players leave") is not to be taken as settled by the
   builder. The trace is to say which of these tells his call on each pair: who left first; who set off toward the
   enemy's base; who was already out as an answer. The root is written after the trace is read.

## Item 9 (r5-9): four additions to the count it hands in before switching

The brief's root is right against his words (R-464, R-488, his three on two: "when one of the damage leaves ... now
it is 3v2"). What it does not ask for, and what the hand-in needs before anything is switched:

1. **A player who acts across two fights is placed in one fight; he never joins the two.** The spec's step 1 forms
   fights from who acts on whom. A Mesmer or Ranger standing between two fights and casting into both would chain
   them by acts as walkers chain them by nearness today (the brief's own third fault, Crew v hook 4:36). Say it
   outright: the acts decide which fight a player is in, never that two fights are one.
2. **How steady the new groups are.** The stored state already flickers (a stretch's median is 3 s; caution 7), and
   R-488 says a 4 v 4 that is 3 v 4 for 3 s was a 4 v 4. A grouping built on a short window of acts could flicker
   more than the chain. Hand in, old against new: changes of a fight's membership a match-minute, and the median
   seconds a fight's numbers stay the same. If the new groups are less steady, that is fixed before the switch.
   R-579 with it: a player away under 12 s has not left; R-464 dates the leaving from when he walks away. Both hold.
3. **Who is in no fight.** Team-seconds a living player is in no fight, old against new, by what he is doing
   (carrying or going back for a flag, on a split, walking, standing). Backline monks apart: a backline monk in no
   fight while his team is in one is the fault to look for (the brief's own note on the monk standing behind).
4. **His marked rows before the switch, not after.** The side-by-side run already reads both. Hand in with the
   count: `review.py score` on the new groups, every Classic row that would fail or read differently, and the dump
   of old and new groups (players, place, numbers) at each test second of Crew v hook and hdm v Men, so the hand-in
   can be read against his words and not against the builder's "passes". And twenty seconds drawn at random where
   old and new differ, from matches that are not the commentary games, each with replay link and time.

Men v HC stays held back, as the brief says.

## Piece 3: "more than half of the play's seconds" (my view, as asked)

It is not what he meant by "by the second", but it is the nearest a single label for a whole play can come, and it
should join as it is.

- His words: "They carry on weapon damage dealers for very small portions but hand off or drop flag to someone else
  and manage to get kills because of it." The kill to make is there in the seconds nobody on a weapon carries. A
  play has one job, so any one job for a play rounds that off. More than half rounds it the least wrongly: it brings
  back all four of his marked rows, and none of his marked rows moves.
- Where it is still wrong: a Warrior who carries 60% of a two-minute numbers edge leaves his team the ratio for
  nearly 50 s, and the play reads "keep them busy, a kill is not expected of it: met". By R-1085 that carry may be
  the mistake itself (the flag carried in on a weapon character where a hand-off or a drop was open). So the 14
  plays whose job moved are not credit to the team; they are the first pool for R-1085's new kind of moment.
- So: join it; do not write R-1077 as finished in ENGINE_NOTES 49. It is finished by item 11, where the kill to make
  is a level read each second and a play carries the seconds at each level, and the plays move once. Until then
  nothing reads those 14 "met" as a team doing its job (nothing does today, R-496).
- One thing left as it was and worth saying in the notes: the group itself is still read at one second (a split
  phase's middle, a numbers play's start). That is the handover's caution 4 again, and items 9 and 11 cure it.

## For Denning

Nothing yet. The one question from item 10 (two groups that leave at about the same second and meet) goes to him
with the cases and links once the trace is read.
