# R-947's ten largest "worse than usual, no fault found" moments, looked at in the replays (Opus, 2026-12-02)

What this is: Reading's R-947 check (`execution.py gap`, notes 44 round 2, `round2-reading` 48719f28) listed the moments where a team's
chance fell furthest below the usual result of the same call with no fault of the team's found. The check's own note asked for the
largest to be looked at before any is shown to Denning: 96% to a loss with nobody dead may be the price or the match end, not GvG.
This note looks at the ten in the replays and says which are real.

Read from: round 1's plays (run 46674645824) as the check listed them (`gap_r1.txt` in the sessions' shared notes, `r947/`); the
replays and their extras on `replays`; the price, the wide set's mirrored series (`winmodel-series`,
`wide_set_mirrored_run46888539663.json.gz`, every 5 s). Lord health is gvg.report's estimate (extras `lord.health`) where it has one;
aggressiveness is summed from the extras' Lord record (damage, Blind misses, effects on one's own Lord). Scratch scripts outside the
repository. Nothing in the engine was run or changed.

## The verdicts

| # | Moment | Verdict | Look at |
|---|---|---|---|
| 1 | One v Team 22:30 | **Real** (with a price lag inside it) | 22:40 to 23:10 |
| 2 | Dz v hook 8:32 | **Real** (with a price lag inside it) | 8:20 to 9:01 |
| 3 | Book v Fun 1:53 | **Fault of the price** (the base res, the Lord) | not shown |
| 4 | One v cope 26:33 | **Real** | 26:33 to 27:03 |
| 5 | Book v Fun 6:12 | **Real** | 6:40 to 7:11 |
| 6 | DMG v chic 20:26 | **Real** | 20:40 to 21:17 |
| 7 | RACK v OG 6:04 | **Fault of the price** (a boost known two minutes ahead) | not shown |
| 8 | NwAy v Men 8:30 | **Real** | 9:15 to 9:28 |
| 9 | MBP v Dz 5:14 | **Fault of the price** (the base res) | not shown |
| 10 | cope v Fun 1:05 | **Fault of the price** (the base res) | not shown |

Six real, four faults of the price, none of the match-end handling. The three whose match ends inside the window (1, 2, 5) are real:
in each the Lord was killed by play inside the window, so the fall to a loss is the result of that play, not an artefact. No window is
wrong in itself; in 3, 7, 9 and 10 the window holds a scheduled event (the res at the two-minute mark, a morale boost two minutes after a
cap) that the price should have carried before the call, which is the price's fault and not the window's.

"Real" means the fall is GvG that happened in the window. It does not mean the named call caused it: in 4 and 7 the call the check
names ("send no flag", "mirror") had nothing to do with what moved the chance. And "no fault found" is true of the fault lists as they
stand, not of the play: every real one is a kind of fault the lists do not yet hold (below).

## Each moment

**1. One v Team 22:30, One "stay and fight", 96%, ended a loss at 23:10.**
https://gvg.report/report/9fb1069f-7f28-563b-a567-81ad4186deaf#map
At 22:30 both teams were together in One's half. From 22:40 all eight of Team stood at One's Lord; One's warrior, both paragons and a
monk went to the other side of the map (by 23:05) and dealt no Lord damage there or anywhere in the match; One's mesmer and three
monks stayed. Team killed the Bodyguard at 22:52 and the Lord at 23:10 (1,861 damage on him in 25 s; One's eight died at the end).
Nobody of either team died before the Lord. The price held One at 94% to 96% until 22:55, with eight enemies on the Bodyguard, and fell
only from 23:00 (81, 67, 53, then 6 at 23:15). The 96% before the push is believable (One had led at 79% or more since minute 10); its
holding through 22:55 is not. gvg.report has no Lord health for this match (the extras' `lord.health` is empty). **Real: One lost a won
match by sending half the team away while the other team stood at their Lord.**

**2. Dz v hook 8:32, Dz "collapse on the split", 96%, ended a loss at 9:01.**
https://gvg.report/report/dbdba26a-4c69-520b-a026-21016b590aa5#map
Dz had killed eleven to one. Dz's pit NPCs were long dead (archers and knights 3:02 to 3:24, Bodyguard 5:52, the last archer 6:02),
so the Lord stood alone. hook's warrior and ranger went to him from 8:20: his health 1,693 at 8:21, 1,113 at 8:41, 709 at 8:53, 424 at
8:57, dead at 9:01. Dz sent three back (assassin, necromancer, monk), who arrived about 8:45 to 8:55 and killed the warrior at 9:00, a second too
late; hook's main team kept Dz's other five busy in the far half. The price held Dz at 94% to 96% to 8:55, with the Lord at a quarter of
his health and two enemies on him, and fell only at 9:05. **Real: a two-player split on a Lord without NPCs, answered late and too small.**

**3. Book v Fun 1:53, Fun "run a flag" (their boost 30 s away), 98%, -82 in 30 s.**
https://gvg.report/report/3a0261fe-fdf0-5460-af56-05f37c5e3186#map
At 1:53 three of Book were dead in their base, waiting for the res at 2:00; four of Book were in Fun's base on Fun's Lord, whose
Bodyguard died at 1:45; Fun's six elementalists stood mid-map. The price gave Fun 98% at 1:50 and 1:55. At 2:00 Book's three came back,
Fun's monk at the Lord died at 2:01, the Lord took about 2,000 damage in 20 s, and Fun's chance went 78, 54, 33, 16 by 2:20, then 2% from
2:40 to 3:05. Fun's Lord lived; by 4:15 Fun was at 64%, and Book won only at 7:11 (moment 5). 98% five seconds before three enemies come
back, with four enemies on an unguarded Lord, is not believable, and 2% for a Lord that then survived is an overswing. **Fault of the
price.** The flag call played no part.

**4. One v cope 26:33, One "send no flag" (their boost 30 s away), 70%, -64 in 30 s.**
https://gvg.report/report/fabafc13-44f1-5d83-a24a-1736de28d346#map
The match went to the 28:00 aggressiveness tiebreak (cope won at 27:51 replay time, both Lords alive). At 26:33 the tiebreak was close
(cope 6,931, One 6,305). One's six were in cope's base and killed three there (26:41, 26:52, 26:57); cope's mesmer and monk were in One's
base on One's Lord, against One's dervish and ritualist, who fell to 12% and 10% health. One's Lord went from 1,572 at 26:45 to 441 at
27:03; cope's Lord lost much less. By 27:03 cope led by 2,100 and the price had One at 6%. 70% at the call is believable (One had just
killed a monk and had six on cope's Lord). **Real: the tiebreak race was lost in these 30 s by two defenders against two attackers at
One's Lord, not by the fight One won in cope's base.** The flag call played no part; the moment belongs to the Lord push and aggressiveness.

**5. Book v Fun 6:12, Fun "stay and kill", 56%, ended a loss at 7:11.**
https://gvg.report/report/3a0261fe-fdf0-5460-af56-05f37c5e3186#map
A base race. Fun's six elementalists were in Book's base the whole window and never hit Book's Lord (Fun's aggressiveness for the
match is -35). Book's ritualist, dervish and elementalist (a fourth from 6:40) were in Fun's base, where Fun's two monks defended alone:
they died at 6:48 and 6:56, and the Lord at 7:11. The price at 56% is believable and fell from 6:50, with the monks' deaths. **Real.**

**6. DMG v chic 20:26, a split of one, DMG "a defender on his way", 77%, lost three.**
https://gvg.report/report/933638bc-02b4-5e63-a2d8-76b87f611018#map
chic sent one elementalist to DMG's base; DMG sent a monk home after him. The main fight, seven against seven with DMG a monk short,
was away from DMG's base: DMG's mesmer died at 20:47, a second mesmer at 21:00, the ritualist at 21:17 (and a monk at 21:34, just after the window). DMG was
2,642 behind on aggressiveness at the call and lost the tiebreak at 28:00 by 4,000. 77% is believable (DMG had killed nine to three).
**Real.** The three deaths carry no fault in today's lists.

**7. RACK v OG 6:04, a split of two, RACK "mirror", 70%, -49 with nobody dead.**
https://gvg.report/report/af756cd3-e7c6-5ef2-a156-826ef30ca698#map
Nobody died and no Lord was hit. The chance moved in one step, 56 at 6:55 to 21 at 7:00, and stayed near 20 for the rest of the match.
At 6:57 OG's morale boost landed (+10% on seven of OG), from OG's cap at 4:57, which RACK never answered: RACK's runner dropped the
flag at 5:46 and at 6:07. The boost was certain from about 6:07 on, yet the price carried none of it until it landed. **Fault of the
price.** The mirror of the split played no part. The real GvG here is the flag run that failed before the boost, a flag-kind moment
at 5:46 to 6:07, not this call.

**8. NwAy v Men 8:30, up on numbers from kills, NwAy "stay and kill", 59%, lost two.**
https://gvg.report/report/506102ee-ef94-5ecf-a485-c1c836193322#map
NwAy had killed Men's ranger just before 8:30; Men brought him back in the field by 9:10. NwAy's team was then in two parts: four
(ritualist, two elementalists, a monk) to the east, and the dervish, mesmer and both other monks with Men's whole main team. Men killed
both of those monks, at 9:25 and 9:28. 59% is believable. NwAy still won the match on the tiebreak. **Real: a double monk kill on a
divided team**, with no fault found on either death.

**9. MBP v Dz 5:14, a split of one, MBP "one defender, not a monk", 83%, -47.**
https://gvg.report/report/892d580f-2720-5766-a93d-ec462f126bad#map
MBP killed four of Dz at about 5:11 with no loss. The price went to 83%, counting four dead who would be back at the 6:00 res; it fell
at the res (64 at 5:55, 49, 40, 36 by 6:10). Dz's lone elementalist in MBP's base and MBP's ranger answering him did nothing either
way. **Fault of the price.** A GvG question does sit behind it: MBP had seven against four for 49 s and did no Lord damage (MBP's
aggressiveness for the match is -200); that is a numbers-kind moment, not this split call.

**10. cope v Fun 1:05, run again, Fun "no runner yet", 90%, -42.**
https://gvg.report/report/df634bdc-5931-5685-a8ae-133e7e360244#map
Fun had killed five of cope before 0:54 and capped at 1:05; the price put Fun at 90% with five of cope dead until the 2:00 res. The fall
is two steps: cope's own run capped at 1:42 (79 to 70) and the res at 2:00 (68 to 52). Fun won the match without a death. **Fault of the
price**, with a small real part: cope's single run went in unanswered at 1:42.

## What to fix, and in which lane (R-465: at the root, no new threshold)

- **The price (the win model, notes 45), two faults:**
  1. *Events the clock makes certain are priced only when they land.* Dead players coming back at the two-minute res (3, 9, 10) and a
     boost two minutes after a cap the other team has not answered (7) arrive as one step of 15 to 35 points, though both were known
     from the call. The model has `res_in` and `boost_clock` among its inputs, but what they are worth is not carried into the numbers
     and morale they will change. The root fix is in the price's inputs: the numbers as they will stand after the next res, and the
     morale as it will stand when a held stand boosts, beside the numbers and morale now (or `alive_diff` and `morale_diff` paired with
     `res_in` and `boost_clock`, as the variant already pairs others). Checked by: these four moments, and the size of the step at every
     res and boost in the series.
  2. *A Lord being killed is priced only when he dies.* 94% to 96% held with eight enemies at the Bodyguard (1) and with the Lord at a
     quarter of his health and two on him (2); the other way, 2% for a Lord who survived (3). Two of the three matches have no Lord
     health from gvg.report (1 and 3), so whether `lord_health_diff` was blank there or rebuilt from damage by `lord.py` is the first
     thing to check, then why the health, the reach and guard inputs carried so little. Checked by: the chance against the Lord's health
     in the last 30 s before every Lord kill in the counted matches.
- **Reading (the fault lists and R-947's check):** every real moment here is a fault the lists do not hold yet, which is why "no fault
  found": a Lord killed or out-damaged with too few at home (1, 2, 4, 5), and deaths on a team a monk short or divided (6, 8). Not a fault
  of the data; it says where R-947's "26% of the shortfall with no fault found" comes from. R-993's words ("a fair call, but no fault
  found") are right for these. The check itself needs no change; its list could say, as it says the match end, where a res or a boost
  lands inside the window, so a reader sees the price's step for what it is until the price is fixed.
- **Sentences (`cases.py`):** nothing to fix from these ten. Until the price carries the res and the boost, a "worse than usual" line
  whose window holds one of them is not to be shown to him (R-990's marking box stays off until R-947's check and the gate are passed).

## For Denning

Nothing to rule. The six real moments may go to him with the report once the price is fixed (their chances at the call are believable
on today's price; the falls inside them lag the Lord by 10 to 30 s in 1 and 2).
