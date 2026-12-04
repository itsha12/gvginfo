# Can the engine tell which call was right? Its favoured call beside his 67 marked flag cards (Opus builder, 4 December 2026)

Denning chose (c) on the plan audit's question 1: before deciding whether the finished report must name the better call,
test the engine on stored data. Set its favoured call beside his own call on the flag cards he marked. If it agrees with
him well above chance, naming the better call is worth building toward. If not, find out why. This is read only: no
engine change and no GitHub run. The scripts are scratch files outside the repository. Nothing sealed was read: his
marks file and the cards' readings are plain text, and no blind pick or golden moment was touched.

## In short

**The engine's favoured call agrees with his on 27 of 55 cards (49%), and chance does as well.**
- **The range:** drawing whole games again gives 35 to 60%.
- **Against chance:** always saying his commoner call scores 53%. Shuffling the engine's calls across the same cards
  scores 49% on average, and does at least as well as the engine 61% of the time.
- **Where the engine is sure of itself it does no better:** 13 of 27 (48%) where its reading is clear.
- **Held out** (like spots from other groups of matches only) it is the same: 27 of 55.

**So on these cards the like spots, as matched today, do not tell his call.** They lean to sending, 36 of 55, where he
sends on 26 of 55. The disagreement sits almost entirely in one situation: **the team holds the stand and their runner
has set off.** There he holds or waits on 27 of 43 cards, the engine favours sending on 24 of 43, and they agree on only
17 of 43. Where the other team holds the stand both say send, and they agree on 10 of 12.

**What the like spots do not match on, at the cards where they disagree,** is in section 3, card by card. On these few
cards three things lean with his call and not with the engine's:
- **What our own next boost would give us.** He holds where it gives less: 52 points on average, against 70 where he
  sends. The like spots match on the seconds to the boost, not on what it gives.
- **How many of their players carry death penalty.** He holds where more of theirs do: 2.8 players against 1.3.
- **Where their main team stands on the ladder.** 1.6 steps where he holds, 0.6 where he sends (steps from the stand,
  positive toward the other team's base, as `jobs` counts them).

The seconds to our boost also differ (67 s where he holds, 94 s where he sends), though the like spots do match on that.
He also sends more often when his own team has players on death penalty (2.0 on his send cards against 0.8). The engine
leans the other way on our boost: it favours sending where our boost gives less (55 points) and holding where it gives
more (72). None of these is tested: 55 cards cannot test them.

**Is 67 enough?** It is enough to say the engine does not agree with him two times in three: the top of the range is 60%.
It is not enough to tell 50% from 58%, nor to show which unmatched factor matters. Only 11 games carry a scored card, and
the games range is the one that counts.

**One more thing found:** the reading moved under the new price. On the 29 cards that showed him a clear reading when he
marked, and that could be found again, today's reading keeps the same side on 20 and flips 9. Eight of the flips go to
"send". Where the shown reading took a side, it agreed with his call on 27 of 34. That was on the older price, and he
could see the reading as he marked. Today's price, read blind, does not repeat it. A further 30 cards had shown him no
clear difference.

## 1. What was done

- **The cards.** His 67 marks (`data/model/flag_card_marks.json`): send 32, hold 23, wait 8, no difference 1, don't
  know 1. Two marks carry no call on the latest card; their call is taken from the earlier mark kept under `was`.
- **The engine's favoured call.** It is the same reading the cards use: `cases.build` on batch 18's stored plays, the
  win model's price (batch 18's held-out series, 1,007 matches), K chosen by `choose_k` (120), then `Scenario.read(i, K,
  heldout=False, "180")` at the first look, 15 s after their runner set off (or after our cap for "run again"). The
  favoured call is the reading's `advice`, the call with the best worth: "a runner sent by now" or "a double run started
  by now" count as send, and "no runner yet" as not sending. Whether it is clear, not clear or "an unusual spot" is the
  reading's own. The held-out reading is the same call with `heldout=True`.
- **What was not used as an input:** his marks and the card text he saw were read only to score.
- **Finding the cards.** Play ids have shifted since the cards were written. Each card was found by its match, team and
  kind (an answer to their run, or "run again"), within 5 s of its second: 14 under the same id, 44 under a shifted id
  (40 at the same second, 3 at one second, 1 at five seconds). **9 could not be found** (no play of that team and kind
  within 5 s on batch 18): HC v Team 11:35; Men v Crew 5:52 and 12:26; two in 45cf6756 (0:51, 1:27); three in d492aa6c
  (3:04, 4:14, 11:10); 53175808 3:21.
- **Scored:** 58 found, less 3 whose call takes no side (no difference, don't know, and one card with no call at all),
  leaves 55 cards in 11 games.
- **His "wait"** (look for a kill first, then send) is scored two ways: as not sending by 15 s, the main figure, and as
  send.

## 2. The agreement

| Cards | Agree | Share | Range, whole games drawn again | Always his commoner call | Shuffled: mean, and how often at least as good |
|---|---|---|---|---|---|
| All 55 ("wait" as not yet) | 27 | 49% | 35 to 60 | 53% | 49%; 0.61 |
| All 55 ("wait" as send) | 30 | 55% | 41 to 65 | 60% | 53%; 0.53 |
| Engine's reading clear (27) | 13 | 48% | 30 to 66 | 59% | 46%; 0.58 |
| Engine's reading not clear (23) | 11 | 48% | 28 to 58 | 61% | 54%; 0.87 |
| An unusual spot (5) | 3 | 60% | too few | 80% | — |
| His call send (26) | 17 | 65% | 53 to 73 | — | — |
| His call hold (22) | 8 | 36% | 14 to 62 | — | — |
| His call wait (7) | 2 (5 if "wait" is send) | 29% (71%) | too few | — | — |
| Held out, all 55 | 27 | 49% | 35 to 60 | 53% | 49%; 0.61 |
| Held out, reading clear (25) | 11 | 44% | 26 to 62 | 52% | 49%; 0.84 |

By situation:
- **The team holds the stand, their runner sets off** (43 cards). He: hold or wait 27, send 16. The engine: send 24, not
  yet 19. They agree on 17.
- **The other team holds the stand** (12 cards). He: send 10. The engine: send 12. They agree on 10.
- **Run again, after our cap** (6 cards): they agree on 4. **The answer to their run** (49 cards): they agree on 23.

By numbers at the main fight: when the team is a player or more up, he holds on 15 of 26 and the engine sends on 17 of
26.

## 3. Every disagreement, and what the like spots do not match on

The like spots match on these:
- the flag lead, the seconds to the boost, and each team's players at the main fight;
- each team's morale (summed over the eight), the strength gap, the hall's flag run and the chance of winning;
- for an answer to their run: the base res clock, where each main team stands (its ladder step), their runner (monk
  support, speed), each team's snares, their flag's time to the stand, whether it can beat the boost, and their monks'
  energy.

They do not match on these, all listed for each card below:
- what each team's next boost would give it;
- how many players of each team carry death penalty, rather than the morale summed;
- who on each team carries a res skill and is alive;
- our own monks' energy;
- what became of their flag;
- whether our next flag is already up.

The list is the one he names. Monks' energy is given only where the like spots match on it (their monks); our own monks'
energy is not on the plays. Ladder steps are 0 at the stand, negative toward the team's own base and positive toward the
enemy's (`jobs` steps).

28 disagreements, read as the cards read them ("wait" as not sending by 15 s). Not watched.

#### HC v Team 2:55, Team to answer — https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map
- his call: hold; the engine favours send (not clear; margin +1.0): a runner sent by now +3.4 (120 cases); no runner yet +2.4 (120 cases). Held out: send (not clear)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +1.00; boost in 86; main fight 7 v 7; morale summed +0 v -30; chance 38%; res in 65; their monks' energy 45.8
- Not matched on: what HC's next boost would give them 80 points (2 of theirs on death penalty); what Team's would give 80 (0 on DP); living players on DP Team 0 (at -30 or worse 0), HC 2 (0); res carriers alive Team: Team Warrior (Death Pact Signet PvP), Team Ranger (Resurrection Signet), Team Mesmer (Resurrection Signet); HC: HC AoB Derv (Death Pact Signet PvP), HC Stand Mes (Resurrection Signet); where each main team stands (ladder steps) [0, 0]; their flag captured; our flag already up False

#### HC v Team 5:58, Team to answer — https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map
- his call: send; the engine favours not yet (clear; margin +6.5): no runner yet +5.0 (120 cases); a runner sent by now -1.5 (120 cases); a double run started by now -2.5 (120 cases). Held out: not yet (clear)
- scenario: Our flag just in, their single run still on its way; 15 s after our cap. Matched on: flag lead +0.44; boost in 120; main fight 7 v 5; morale summed -15 v -54; chance 27%; res in 2; their monks' energy 52.3
- Not matched on: what HC's next boost would give them 80 points (4 of theirs on death penalty); what Team's would give 80 (1 on DP); living players on DP Team 1 (at -30 or worse 0), HC 4 (0); res carriers alive Team: Team Warrior (Death Pact Signet PvP), Team Ranger (Resurrection Signet), Team Mesmer (Resurrection Signet); HC: HC AoB Derv (Death Pact Signet PvP), HC Stand Mes (Resurrection Signet); where each main team stands (ladder steps) [0, 0]; their flag captured; our flag already up False

#### HC v Team 10:23, HC to answer — https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map
- his call: wait; the engine favours send (clear; margin +4.6): a runner sent by now +6.6 (86 cases); no runner yet +2.0 (120 cases). Held out: send (clear)
- scenario: Their double run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +0.97; boost in 39; main fight 4 v 4; morale summed -76 v -26; chance 71%; res in 97; their monks' energy 56.8
- Not matched on: what Team's next boost would give them 80 points (1 of theirs on death penalty); what HC's would give 80 (5 on DP); living players on DP HC 5 (at -30 or worse 0), Team 1 (0); res carriers alive HC: HC AoB Derv (Death Pact Signet PvP), HC Stand Mes (Resurrection Signet); Team: Team Warrior (Death Pact Signet PvP), Team Ranger (Resurrection Signet), Team Mesmer (Resurrection Signet); where each main team stands (ladder steps) [0, 0]; their flag captured; our flag already up False

#### HC v Team 11:18, HC to answer — https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map
- his call: send; the engine favours not yet (not clear; margin +1.5): no runner yet -0.1 (120 cases); a runner sent by now -1.6 (86 cases). Held out: not yet (not clear)
- scenario: Their double run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +0.19; boost in 69; main fight 6 v 6; morale summed -76 v -26; chance 71%; res in 42; their monks' energy 61.2
- Not matched on: what Team's next boost would give them 80 points (1 of theirs on death penalty); what HC's would give 80 (5 on DP); living players on DP HC 5 (at -30 or worse 0), Team 1 (0); res carriers alive HC: HC AoB Derv (Death Pact Signet PvP), HC Stand Mes (Resurrection Signet); Team: Team Warrior (Death Pact Signet PvP), Team Ranger (Resurrection Signet), Team Mesmer (Resurrection Signet); where each main team stands (ladder steps) [0, 1]; their flag captured; our flag already up False

#### Men v Crew 4:01, Crew to answer — https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map
- his call: hold; the engine favours send (clear; margin +8.6): a runner sent by now +7.5 (120 cases); no runner yet -1.1 (120 cases). Held out: send (clear)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +0.52; boost in 73; main fight 8 v 6; morale summed +0 v -60; chance 38%; res in 119; their monks' energy 58.0
- Not matched on: what Men's next boost would give them 80 points (3 of theirs on death penalty); what Crew's would give 80 (0 on DP); living players on DP Crew 0 (at -30 or worse 0), Men 3 (1); res carriers alive Crew: none; Men: Men AoB Derv (Death Pact Signet PvP), Men Mesmer (Death Pact Signet PvP); where each main team stands (ladder steps) [0, 0]; their flag returned; our flag already up False

#### Men v Crew 4:53, Crew to answer — https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map
- his call: hold; the engine favours send (clear; margin +11.2): a runner sent by now +4.7 (120 cases); no runner yet -6.5 (120 cases). Held out: send (clear)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +1.00; boost in 21; main fight 8 v 6; morale summed +0 v -90; chance 61%; res in 67; their monks' energy None
- Not matched on: what Men's next boost would give them 80 points (5 of theirs on death penalty); what Crew's would give 80 (0 on DP); living players on DP Crew 0 (at -30 or worse 0), Men 3 (1); res carriers alive Crew: none; Men: Men AoB Derv (Death Pact Signet PvP), Men Mesmer (Death Pact Signet PvP); where each main team stands (ladder steps) [0, 1]; their flag captured; our flag already up False

#### Men v Crew 20:48, Crew to answer — https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map
- his call: hold; the engine favours send (clear; margin +13.5): a runner sent by now +12.4 (120 cases); no runner yet -1.1 (120 cases). Held out: send (clear)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +0.60; boost in 95; main fight 8 v 8; morale summed +80 v -90; chance 56%; res in 72; their monks' energy 50.5
- Not matched on: what Men's next boost would give them 80 points (5 of theirs on death penalty); what Crew's would give 0 (0 on DP); living players on DP Crew 0 (at -30 or worse 0), Men 5 (1); res carriers alive Crew: none; Men: Men AoB Derv (Death Pact Signet PvP), Men Mesmer (Death Pact Signet PvP); where each main team stands (ladder steps) [-2, 2]; their flag returned; our flag already up False

#### Men v Crew 23:56, Crew to answer — https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map
- his call: hold; the engine favours send (clear; margin +13.5): a runner sent by now +6.9 (120 cases); no runner yet -6.6 (120 cases). Held out: send (clear)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +1.07; boost in 27; main fight 7 v 4; morale summed +80 v -90; chance 70%; res in 4; their monks' energy None
- Not matched on: what Men's next boost would give them 80 points (5 of theirs on death penalty); what Crew's would give 0 (0 on DP); living players on DP Crew 0 (at -30 or worse 0), Men 5 (1); res carriers alive Crew: none; Men: Men Mesmer (Death Pact Signet PvP) (dead: Men AoB Derv); where each main team stands (ladder steps) [0, 2]; their flag None; our flag already up False

#### Men v Crew 12:23, Crew to answer — https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map
- his call: hold; the engine favours send (not clear; margin +2.5): a runner sent by now +1.0 (120 cases); no runner yet -1.5 (120 cases); a double run started by now -2.2 (120 cases). Held out: send (not clear)
- scenario: Our flag just in, their single run still on its way; 15 s after our cap. Matched on: flag lead +0.15; boost in 120; main fight 8 v 8; morale summed +80 v -90; chance 53%; res in 97; their monks' energy 70.0
- Not matched on: what Men's next boost would give them 80 points (5 of theirs on death penalty); what Crew's would give 0 (0 on DP); living players on DP Crew 0 (at -30 or worse 0), Men 5 (1); res carriers alive Crew: none; Men: Men AoB Derv (Death Pact Signet PvP), Men Mesmer (Death Pact Signet PvP); where each main team stands (ladder steps) [0, 1]; their flag returned; our flag already up False

#### 옷옷옷옷 v RACK 1:41, 옷옷옷옷 to answer — https://gvg.report/report/a8ba43a8-7703-5131-a6ce-9e274fbd3ac4#map
- his call: send; the engine favours not yet (clear; margin +7.4): no runner yet +0.4 (120 cases); a runner sent by now -7.0 (120 cases). Held out: not yet (clear)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +0.49; boost in 64; main fight 6 v 4; morale summed +0 v +0; chance 65%; res in 19; their monks' energy None
- Not matched on: what RACK's next boost would give them 80 points (0 of theirs on death penalty); what 옷옷옷옷's would give 80 (0 on DP); living players on DP 옷옷옷옷 0 (at -30 or worse 0), RACK 0 (0); res carriers alive 옷옷옷옷: none; RACK: RACK AoB Derv (Death Pact Signet PvP), RACK Mesmer (Flesh of My Flesh PvP); where each main team stands (ladder steps) [-2, 4]; their flag captured; our flag already up False

#### 옷옷옷옷 v RACK 2:13, RACK to answer — https://gvg.report/report/a8ba43a8-7703-5131-a6ce-9e274fbd3ac4#map
- his call: wait; the engine favours send (not clear; margin +0.9): a double run started by now +2.4 (41 cases); no runner yet +1.5 (120 cases); a runner sent by now -1.2 (120 cases). Held out: send (not clear)
- scenario: Their single run; they hold the stand; 15 s after their runner set off. Matched on: flag lead -0.05; boost in 32; main fight 3 v 8; morale summed -15 v +0; chance 15%; res in 107; their monks' energy 47.0
- Not matched on: what 옷옷옷옷's next boost would give them 80 points (0 of theirs on death penalty); what RACK's would give 80 (1 on DP); living players on DP RACK 0 (at -30 or worse 0), 옷옷옷옷 0 (0); res carriers alive RACK: RACK AoB Derv (Death Pact Signet PvP), RACK Mesmer (Flesh of My Flesh PvP); 옷옷옷옷: none; where each main team stands (ladder steps) [0, 4]; their flag captured; our flag already up False

#### Men v hold 2:07, Men to answer — https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map
- his call: hold; the engine favours send (clear; margin +8.8): a runner sent by now +5.9 (120 cases); no runner yet -2.9 (120 cases). Held out: send (clear)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +1.75; boost in 10; main fight 5 v 5; morale summed +0 v +0; chance 97%; res in 113; their monks' energy 64.5
- Not matched on: what hold's next boost would give them 80 points (0 of theirs on death penalty); what Men's would give 80 (0 on DP); living players on DP Men 0 (at -30 or worse 0), hold 0 (0); res carriers alive Men: Men AoB Derv (Death Pact Signet PvP), Men Mesmer (Resurrection Signet); hold: hold Water Ele (Resurrection Signet); where each main team stands (ladder steps) [-2, 4]; their flag returned; our flag already up True

#### Men v hold 3:54, Men to answer — https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map
- his call: hold; the engine favours send (clear; margin +8.0): a runner sent by now +7.7 (120 cases); no runner yet -0.3 (120 cases). Held out: send (unusual)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +1.74; boost in 23; main fight 6 v 5; morale summed +80 v +0; chance 98%; res in 6; their monks' energy 72.0
- Not matched on: what hold's next boost would give them 80 points (0 of theirs on death penalty); what Men's would give 0 (0 on DP); living players on DP Men 0 (at -30 or worse 0), hold 0 (0); res carriers alive Men: Men AoB Derv (Death Pact Signet PvP), Men Mesmer (Resurrection Signet); hold: hold Water Ele (Resurrection Signet); where each main team stands (ladder steps) [-2, 4]; their flag returned; our flag already up True

#### Men v hold 6:18, hold to answer — https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map
- his call: wait; the engine favours send (not clear; margin +1.2): a double run started by now +2.4 (41 cases); a runner sent by now +1.2 (120 cases); no runner yet -6.3 (120 cases). Held out: send (not clear)
- scenario: Their single run; they hold the stand; 15 s after their runner set off. Matched on: flag lead -1.91; boost in 119; main fight 5 v 2; morale summed +0 v +70; chance 9%; res in 102; their monks' energy 57.5
- Not matched on: what Men's next boost would give them 10 points (0 of theirs on death penalty); what hold's would give 80 (0 on DP); living players on DP hold 0 (at -30 or worse 0), Men 0 (0); res carriers alive hold: hold Water Ele (Resurrection Signet); Men: Men AoB Derv (Death Pact Signet PvP), Men Mesmer (Resurrection Signet); where each main team stands (ladder steps) [0, 4]; their flag captured; our flag already up False

#### Men v hold 17:25, Men to answer — https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map
- his call: hold; the engine favours send (clear; margin +9.8): a runner sent by now +5.8 (120 cases); no runner yet -3.9 (120 cases). Held out: send (clear)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +0.06; boost in 42; main fight 3 v 6; morale summed +80 v -99; chance 97%; res in 35; their monks' energy 51.4
- Not matched on: what hold's next boost would give them 80 points (6 of theirs on death penalty); what Men's would give 0 (0 on DP); living players on DP Men 0 (at -30 or worse 0), hold 6 (1); res carriers alive Men: Men AoB Derv (Death Pact Signet PvP), Men Mesmer (Resurrection Signet); hold: hold Water Ele (Resurrection Signet); where each main team stands (ladder steps) [-4, 4]; their flag captured; our flag already up False

#### hold v Men 5:15, Men to answer — https://gvg.report/report/b870f84e-b838-5f2a-ae83-b1e25499d9ee#map
- his call: send; the engine favours not yet (not clear; margin +3.1): no runner yet +0.5 (120 cases); a runner sent by now -2.6 (120 cases). Held out: not yet (clear)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +1.42; boost in 82; main fight 3 v 4; morale summed +65 v -13; chance 88%; res in 45; their monks' energy 70.5
- Not matched on: what hold's next boost would give them 80 points (1 of theirs on death penalty); what Men's would give 10 (1 on DP); living players on DP Men 1 (at -30 or worse 0), hold 1 (0); res carriers alive Men: Men AoB Derv (Death Pact Signet PvP); hold: hold Mesmer (Flesh of My Flesh PvP); where each main team stands (ladder steps) [0, 2]; their flag captured; our flag already up False

#### HC v hdm 8:01, hdm to answer — https://gvg.report/report/af831111-a724-5a33-ad1d-e01bebeaac6e#map
- his call: hold; the engine favours send (clear; margin +14.6): a runner sent by now +12.2 (120 cases); no runner yet -2.4 (120 cases). Held out: send (clear)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +0.94; boost in 16; main fight 7 v 8; morale summed -15 v -28; chance 33%; res in 119; their monks' energy 55.5
- Not matched on: what HC's next boost would give them 50 points (5 of theirs on death penalty); what hdm's would give 80 (1 on DP); living players on DP hdm 1 (at -30 or worse 0), HC 5 (1); res carriers alive hdm: none; HC: HC Paragon 1 (Signet of Return PvP), HC Mesmer (Flesh of My Flesh PvP); where each main team stands (ladder steps) [-4, 2]; their flag captured; our flag already up False

#### HC v hdm 11:46, HC to answer — https://gvg.report/report/af831111-a724-5a33-ad1d-e01bebeaac6e#map
- his call: send; the engine favours not yet (not clear; margin +0.4): no runner yet +0.0 (120 cases); a runner sent by now -0.4 (120 cases). Held out: not yet (not clear)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +1.00; boost in 88; main fight 8 v 8; morale summed -133 v +70; chance 57%; res in 14; their monks' energy 47.0
- Not matched on: what hdm's next boost would give them 10 points (0 of theirs on death penalty); what HC's would give 70 (7 on DP); living players on DP HC 7 (at -30 or worse 1), hdm 0 (0); res carriers alive HC: HC Paragon 1 (Signet of Return PvP), HC Mesmer (Flesh of My Flesh PvP); hdm: none; where each main team stands (ladder steps) [0, 0]; their flag captured; our flag already up False

#### HC v hdm 16:05, hdm to answer — https://gvg.report/report/af831111-a724-5a33-ad1d-e01bebeaac6e#map
- his call: hold; the engine favours send (clear; margin +7.7): a runner sent by now +7.6 (120 cases); no runner yet -0.1 (120 cases). Held out: send (clear)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +0.47; boost in 50; main fight 8 v 6; morale summed +80 v -255; chance 96%; res in 115; their monks' energy 49.0
- Not matched on: what HC's next boost would give them 70 points (7 of theirs on death penalty); what hdm's would give 0 (0 on DP); living players on DP hdm 0 (at -30 or worse 0), HC 5 (4); res carriers alive hdm: none; HC: HC Paragon 1 (Signet of Return PvP), HC Mesmer (Flesh of My Flesh PvP); where each main team stands (ladder steps) [0, 0]; their flag None; our flag already up False

#### hold v RACK 12:29, hold to answer — https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map
- his call: send; the engine favours not yet (not clear; margin +3.6): no runner yet +6.5 (120 cases); a runner sent by now +2.9 (120 cases). Held out: not yet (not clear)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +1.00; boost in 86; main fight 7 v 8; morale summed -60 v +0; chance 17%; res in 91; their monks' energy 62.8
- Not matched on: what RACK's next boost would give them 80 points (0 of theirs on death penalty); what hold's would give 80 (3 on DP); living players on DP hold 2 (at -30 or worse 0), RACK 0 (0); res carriers alive hold: hold Water Ele (Resurrection Signet); RACK: none; where each main team stands (ladder steps) [-1, 1]; their flag captured; our flag already up False

#### hold v RACK 11:00, hold to answer — https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map
- his call: send; the engine favours not yet (not clear; margin +1.1): no runner yet -0.2 (120 cases); a runner sent by now -1.3 (120 cases). Held out: not yet (not clear)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +1.12; boost in 112; main fight 3 v 6; morale summed -45 v +0; chance 33%; res in 60; their monks' energy 72.0
- Not matched on: what RACK's next boost would give them 80 points (0 of theirs on death penalty); what hold's would give 80 (3 on DP); living players on DP hold 3 (at -30 or worse 0), RACK 0 (0); res carriers alive hold: hold Water Ele (Resurrection Signet); RACK: none; where each main team stands (ladder steps) [0, 1]; their flag captured; our flag already up False

#### HC v cope 2:33, HC to answer — https://gvg.report/report/3d0f3fc5-d078-50f8-adfa-ba7becc95a8a#map
- his call: send; the engine favours not yet (clear; margin +6.9): no runner yet -1.6 (120 cases); a runner sent by now -8.5 (120 cases). Held out: not yet (clear)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +1.60; boost in 69; main fight 2 v 5; morale summed +0 v -15; chance 96%; res in 87; their monks' energy 72.0
- Not matched on: what cope's next boost would give them 80 points (1 of theirs on death penalty); what HC's would give 80 (0 on DP); living players on DP HC 0 (at -30 or worse 0), cope 1 (0); res carriers alive HC: HC AoB Derv (Death Pact Signet PvP), HC Ranger (Resurrection Signet), HC Stand Mes (Resurrect); cope: cope Hammer A (Death Pact Signet PvP), cope Stand Mes (Resurrection Signet); where each main team stands (ladder steps) [2, 2]; their flag returned; our flag already up False

#### 옷옷옷옷 v hdm 7:24, 옷옷옷옷 to answer — https://gvg.report/report/53175808-daeb-5e11-a57e-f5b96124d398#map
- his call: hold; the engine favours send (not clear; margin +2.2): a runner sent by now +5.8 (120 cases); no runner yet +3.6 (120 cases). Held out: send (not clear)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead -0.03; boost in 59; main fight 7 v 8; morale summed -41 v -10; chance 14%; res in 36; their monks' energy 45.5
- Not matched on: what hdm's next boost would give them 80 points (2 of theirs on death penalty); what 옷옷옷옷's would give 50 (5 on DP); living players on DP 옷옷옷옷 4 (at -30 or worse 2), hdm 2 (0); res carriers alive 옷옷옷옷: 옷옷옷옷 Warrior (Death Pact Signet PvP), 옷옷옷옷 Mes/A (Flesh of My Flesh PvP); hdm: hdm Air Ele 1 (Resurrection Signet), hdm Air Ele 2 (Resurrection Signet), hdm Fire Ele (Resurrection Signet), hdm Mesmer (Death Pact Signet PvP); where each main team stands (ladder steps) [-4, 2]; their flag captured; our flag already up False

#### 옷옷옷옷 v hdm 11:32, hdm to answer — https://gvg.report/report/53175808-daeb-5e11-a57e-f5b96124d398#map
- his call: hold; the engine favours send (not clear; margin +1.5): a runner sent by now +2.7 (120 cases); no runner yet +1.2 (120 cases). Held out: send (not clear)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +0.06; boost in 34; main fight 8 v 6; morale summed +80 v -214; chance 95%; res in 28; their monks' energy 43.3
- Not matched on: what 옷옷옷옷's next boost would give them 80 points (8 of theirs on death penalty); what hdm's would give 0 (0 on DP); living players on DP hdm 0 (at -30 or worse 0), 옷옷옷옷 4 (1); res carriers alive hdm: hdm Air Ele 1 (Resurrection Signet), hdm Air Ele 2 (Resurrection Signet), hdm Fire Ele (Resurrection Signet), hdm Mesmer (Death Pact Signet PvP); 옷옷옷옷: none (dead: 옷옷옷옷 Warrior, 옷옷옷옷 Mes/A); where each main team stands (ladder steps) [-2, 2]; their flag captured; our flag already up False

#### Dz v Team 3:07, Team to answer — https://gvg.report/report/15a20f7a-0112-519a-a5f9-797a6822bf1b#map
- his call: hold; the engine favours send (unusual; margin +5.8): a runner sent by now +5.0 (120 cases); no runner yet -0.7 (120 cases). Held out: send (unusual)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +0.80; boost in 119; main fight 3 v 2; morale summed -105 v +0; chance 1%; res in 53; their monks' energy 49.0
- Not matched on: what Dz's next boost would give them 80 points (0 of theirs on death penalty); what Team's would give 80 (6 on DP); living players on DP Team 5 (at -30 or worse 1), Dz 0 (0); res carriers alive Team: Team Stand Mes (Death Pact Signet PvP) (dead: Team Warrior); Dz: Dz Monk 1 (WoC) (Resurrection Signet), Dz Monk 5 (WoC) (Resurrection Signet), Dz Prot (WoC) (Resurrection Signet); where each main team stands (ladder steps) [0, 0]; their flag captured; our flag already up False

#### Dz v Team 4:37, Dz to answer — https://gvg.report/report/15a20f7a-0112-519a-a5f9-797a6822bf1b#map
- his call: send; the engine favours not yet (unusual; margin +6.2): no runner yet +5.3 (120 cases); a runner sent by now -0.9 (88 cases). Held out: not yet (unusual)
- scenario: Their double run; we hold the stand; 15 s after their runner set off. Matched on: flag lead -0.02; boost in 84; main fight 8 v 4; morale summed +0 v -135; chance 99%; res in 83; their monks' energy 54.0
- Not matched on: what Team's next boost would give them 80 points (6 of theirs on death penalty); what Dz's would give 80 (0 on DP); living players on DP Dz 0 (at -30 or worse 0), Team 5 (2); res carriers alive Dz: Dz Monk 1 (WoC) (Resurrection Signet), Dz Monk 5 (WoC) (Resurrection Signet), Dz Prot (WoC) (Resurrection Signet); Team: Team Warrior (Resurrection Signet), Team Stand Mes (Death Pact Signet PvP); where each main team stands (ladder steps) [0, 0]; their flag captured; our flag already up False

#### Men v NwAy 8:18, Men to answer — https://gvg.report/report/c19f13e3-7c93-5ea8-ae4c-16f2d75104da#map
- his call: wait; the engine favours send (clear; margin +13.6): a runner sent by now +14.5 (120 cases); no runner yet +0.9 (120 cases). Held out: send (clear)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead -0.02; boost in 8; main fight 7 v 7; morale summed +80 v -60; chance 30%; res in 102; their monks' energy 58.0
- Not matched on: what NwAy's next boost would give them 80 points (3 of theirs on death penalty); what Men's would give 0 (0 on DP); living players on DP Men 0 (at -30 or worse 0), NwAy 3 (1); res carriers alive Men: Men AoB Derv (Death Pact Signet PvP), Men Stand Mes 2 (Flesh of My Flesh PvP); NwAy: NwAy AoB Derv (Death Pact Signet PvP), NwAy Stand Mes (Flesh of My Flesh PvP); where each main team stands (ladder steps) [-1, 1]; their flag captured; our flag already up False

#### Men v NwAy 13:29, Men to answer — https://gvg.report/report/c19f13e3-7c93-5ea8-ae4c-16f2d75104da#map
- his call: wait; the engine favours send (not clear; margin +3.2): a runner sent by now +6.1 (120 cases); no runner yet +2.9 (120 cases). Held out: send (not clear)
- scenario: Their single run; we hold the stand; 15 s after their runner set off. Matched on: flag lead +0.70; boost in 75; main fight 6 v 5; morale summed +54 v +15; chance 25%; res in 31; their monks' energy 46.2
- Not matched on: what NwAy's next boost would give them 23 points (2 of theirs on death penalty); what Men's would give 20 (2 on DP); living players on DP Men 2 (at -30 or worse 0), NwAy 2 (1); res carriers alive Men: Men AoB Derv (Death Pact Signet PvP), Men Stand Mes 2 (Flesh of My Flesh PvP); NwAy: NwAy AoB Derv (Death Pact Signet PvP), NwAy Stand Mes (Flesh of My Flesh PvP); where each main team stands (ladder steps) [-4, 4]; their flag captured; our flag already up False

## 4. What was not checked

- 9 of the 67 cards could not be found on batch 18's plays; 3 more carry a call with no side. 55 are scored.
- Only the first look (15 s) is scored; the second look (30 s) is not.
- Res carriers are read from the skill names on each bar (Death Pact Signet counted as a res); not from casts.
- Our own monks' energy is not on the plays and was not read.
- No replay was watched; every disagreement above is as the data reads it.
- Too few cards to test whether any unmatched factor tells his call: the leans in section 3 are pointers only.
