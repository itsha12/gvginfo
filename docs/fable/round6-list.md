# Round 6's list (Fable Analysis 28, 8 December 2026, after his answers to batch 1)

Reading only. No report wording is built or asked. Nothing reads the win chance. One Development check a change; one
trial at the end and no Train batch. Starts once the Python 3.14 switch has landed. Every item is a stored fact or a
rebuilt reading tested on his marked rows; no kind of play is used downstream until he says it is ready (R-496). No
new threshold to answer a wrong row (R-465). Order is by dependence.

1. **Fights by who is fighting whom** (branch `r5-fights`, behind `GVG_FIGHT_BUILD`, off). Three mends before it is
   switched on: (i) a stand-off does not end a fight: it ends when players walk apart or die (R-464); (ii) a defender
   who gives ground in front of a split while it follows him stays its answer (R-1092, R-1093); (iii) a group apart
   that hits nobody stays a unit of its own, neither folded into another group nor dropped (R-1093; test: Crew's four,
   Crew v hook fae27012, 4:34 to 5:06). Then his 323 marked rows are scored; every row that reads differently goes to
   Fable Analysis 28 with its link and time before anything is switched (R-494).
2. **Which groups are which** (branch `r5-main-team` holds the earlier piece). Every group apart is its own team until
   merged (R-1093). The main team is the group with the flag job (R-335), never the largest. Split, answer and base
   trade by R-1091, R-1092, R-1093. The merge by R-1094: a monk of either group in casting range of one of the other
   group's players, held 12 s. The answer, and who is only in reach, by R-1093. Then the facts that read "the largest
   group" move to the main team. Tests, all on fae27012 unless named: the split of four from 4:40 with the main team
   three at the front; the answer three against four from 5:15 to 6:40; hook's Stand Mes and Warrior 1 in reach to
   about 5:15; the merge at about 7:10; Men v hold 10:58 and HC v Team 13:22 (R-560's two merges, split until 11:08 and
   13:22); Men v hold 19:38 (R-561); his calls at Crew v hook 0:15 and Men v HC 7:25; NwAy v hook 0:04 (R-1091).
   - **2b. The space of a split**, stored, judged by nothing. First a count (R-707): on which halls and for how many
     seconds `hallmap.walk` gives a walked distance. Then, for every second a group stands apart on the enemy's ground:
     walked distance and running seconds from each enemy player not in its fight; the seconds until it would be
     outnumbered if they turned now (defenders enough to be one more than the split, R-441); its own seconds to its
     team's nearest group and out by the way it came; the margin; and once the enemy turns (R-508), the seconds from
     the turn to the split moving, to the defenders arriving, and to the split's help arriving. Check: fae27012, first
     NPC hit 5:06 with three of Crew's four 2,560 to 3,000 straight (2,720 to 3,380 walked) from hook's nearest three
     and Crew's Fire Ele ahead at 1,650 to 1,960 (1,660 to 2,110 walked; corrected 8 Dec from item 2b's count); the turn at 6:40; hook on the four by
     about 7:05; Crew's main team five to ten seconds behind.
3. **The kill expected at the team's own state.** "Kills ahead" taken apart into the stronger team (its rating before
   the match) and death penalty on the monks; the ratio table made again with the two apart.
   - **3b. A numbers advantage from kills, and a team held in its base, as events with their own times**, only after
     item 3 (the team up is usually the stronger: the same selection). From the death that makes it to the res or
     death that ends it (R-552, R-555): the fight's terms through it, kills each way against the usual on those terms
     at the team's own state, what the team down did (stayed, the footmen, the pit or base) and for how long. R-557 and
     R-621 stand: execution, no decision, no cards. Check: cope v One f30bb176, 8:59 to 9:55.
4. **Gaining on flags by the second (R-1081), and the chains, stored.** Each carrier's seconds to the stand and the
   difference when both flags are out, checked on Men v HC 9:49, Crew v hook 3:45 and hdm v Men's chain calls; the
   chain and the lead recorded at every link, judged by nothing until item 5. Added: where each team's flag is each
   second (at home, carried, in hand at the stand, on the ground) and whether the stand is capped, so that keeping
   eight and "nobody caps first" can be told. Checks: One v ohno 1036f735, 0:52 to 5:08 (corrected 8 Dec: One's flag in hand at the stand from 0:32 to 0:52 with nothing capped, then put down and back at One's spawn at 0:53.6; ohno's flag lying in ohno's base, where it was put before the clock, until 4:10; R-1095); SKT v Team ca9fff05 (SKT's flag put
   down at 0:11 about 2,800 short of the stand, back at its spawn at 0:23.5, never picked up again).
5. **The first reading from the stored decisions**: a design put to Denning before anything is built (R-899, R-496).
   It covers: a flag run, a double run, the wait after a cap, a split and its answer, each beside what it usually buys
   on those terms; keeping eight in its three forms (R-1095); a split read as he read Crew v hook (what it did to the
   ratio in each fight, and the choices it put to the other team: push the split out, push a flag out, or turtle).
   After it, not in this round: what a build wants, measured from what the line-up does (his word), with his
   corrections.

At the checkpoint, from the trial's record: his three tables again (the monk ratio table with strength and death
penalty apart; the 7 on 8 rates, which is 3b; death penalty H2 and H12), beside the old figures. His commentaries of
HC v Men and Men v yM are read as they come and do not hold the round. The December matches on Warrior's Isle and
Burning Isle are fetched after the round, stored and not counted (R-901).

**Decided by Claude this round so far (for him to overrule):** two groups walking to each other with no enemy near
merge on R-1094's test; the numbers advantage from kills is read only after item 3; the space uses walked distance
from the hall maps after a count of its cover; the cut-offs of casting range and of "in reach".
