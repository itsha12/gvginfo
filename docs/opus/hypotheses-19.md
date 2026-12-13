# Hypotheses, lane 3 (13 December): q10, q9, q27 and H6's cut, the hand-ins

Opus, hypothesis lane 3. Two hand-ins, copied whole in the order they were made: the count, and the results (as Fable
Analysis 60's batch read 1 set them). Only headings and the place of the prints are changed. Nothing here is an engine
reading; the verdicts filed are Fable Analysis 60's batch read 2, in `docs/fable/RESULTS.md` under "Lane 3", which
corrects this page where they differ: **q10 a trade (the cost before our cap not measured); q9 no difference, not
"leans"; q27 a new row, "holds, as a count", with both teams at eight leaning, not "nothing"; H6's cut holds.** The
prints and scratch scripts named below were kept outside the repository.

## Part 1. The count (the first hand-in)

The counts only. No comparison has been run and none will be until the co-ordinator says so. A7 waits for lane 2's "falls back"
count. Prints and scripts were kept outside the repository (`hyp-lane3-count/`). Nothing was on GitHub or in the repository when it was handed in. No sealed field was read.

**What was read.** 1,007 counted games (`common.replay_ids()` on main f361fa86; no tests-only game in it).
- q10, q9: round 7's decision record, stored 12 Dec (`r7dec.pkl`, from the Opus hypotheses lead). This is before round 9 lands,
  so it holds the flag runs as the engine built them on 12 Dec.
- q9's morale: the replays' own morale events, the same source as `state.morale`.
- The carries and Shadow of Haste bars: the replays.
- Deaths: `fc3.pkl`. Caps and the clock: `sec.pkl`.
- H6: the batch 18 plays and per-monk energy H6 was filed on (`hypotheses-kit`), so the cut sits on the filed result. Lane 4
  runs H6 again on today's engine.

**Rules applied to every count.**
- Shadow of Haste runs before 22 October are kept apart (R-456): the runner or any carrier of the run has the skill on his bar.
- The opening (a label second before 0:40) is kept apart.
- A moment with under 130 s of the match left is kept apart.
- A team that lost a player in the 10 s before the label second is kept apart (not free to choose).
- Each label is fixed at one second. Nothing is sorted by length.

### The two flag-record limits (fa58-read-1 section 4), counted on my cases
- **Fault 1:** a run opened on a lift put down inside 10 s on our own side.
- **Fault 2:** a run whose capping carry began at the stand: a ready flag capped and read as a run.
- Each was found from the replay's carries, matched to the run by its pickup. They are kept countable apart in every table below.

| cases | fault 1 | fault 2 |
|---|---|---|
| q10 double, early (1,164) | 11 | 61 |
| q10 double, late (297) | 6 | 7 |
| q10 single (2,117) | 27 | 54 |
| q10 other runner (1,687) | 41 | 49 |
| q9 usual flagger heavy (312) | 6 | 5 |
| all counted flag runs (6,792) | 125 | 190 |

A third limit was found here, on the set-off second the labels are fixed at.
- The record says for each run whether the set-off was read (`set_off_read`). Where it was not, the label second is the
  pickup.
- Set-off read: 1,155 of the 1,164 early double runs, but only 97 of the 297 late ones.
- Singles 1,972 of 2,117; other runners 1,303 of 1,687.
- For q9's heavy cases, 90 of 125 (he ran) and 114 of 187 (another ran).
- A late double run's clock therefore mostly starts at the pickup, not at the second the player turned for home.

### q10. A double run against a single run (R-1078, R-472)
**The labels, at the next run's set-off.**
- Each flag run that follows a run of the same team is labelled.
- **Double:** the run's double mark (by form or by set-off) and the record's double run. It is **early** when the second
  player set off before our cap, and **late** when he set off after it but before the capper could have got back.
- **Single:** the capper runs again himself (R-472).
- **Other runner:** another player who set off after the capper could have been back. This includes a player home anyway,
  whom R-1078 excludes as a second runner. It is kept apart as a third side.
- **After a flag not capped:** the run before was not capped. Kept apart.

| label | counted (matches) | Shadow of Haste | opening | under 130 s left | a player of ours died in the 10 s before |
|---|---|---|---|---|---|
| double, early | **1,164** (391) | 268 | 232 | 14 | 24 |
| double, late | **297** (212) | 117 | 184 | 7 | 16 |
| single | **2,117** (568) | 668 | 26 | 78 | 88 |
| other runner | 1,687 (579) | 337 | 9 | 100 | 98 |
| after a flag not capped | 934 (461) | 192 | 64 | 118 | 122 |

- Every side is over 30.
- Inside one match: 450 team-matches hold a double and a single.
- By month (early, late, single, other):
  - September 512, 131, 784, 717
  - October 345, 100, 553, 443
  - November 307, 66, 780, 527
- From 22 October only: early 365, late 89, single 880.

**Ten of each read against the replay** (`read_cases.txt`: the carries from 45 s before to 60 s after, and the runner's
place at the set-off and 5 s and 15 s after).
- **Single:** 10 of 10 are the capper going back for the next flag himself. Examples:
  - BcS v Fun 2:29: Monk 5 caps 2:28, picks up 2:56. https://tolkano.com/match/1788900645625329
  - RACK v 戦戦戦戦 4:50: Hammer A caps 4:49, picks up 5:23. https://tolkano.com/match/1794968984967639
- **Double, early: 7 of 10 are his double run.**
  - MBP v RJT 1:39: Mes/A carries 1:11 to 1:50 and caps. Hammer B turned for home at 1:39 and picks up at 2:00.
    https://tolkano.com/match/1793780072538686
  - MBP v RACK 3:45 and Apes v BcS 1:29 are the same shape.
  - One of the seven (hold v BcS 15:35) is the first carrier handing the flag to the Mesmer and going back himself. That
    is a double by R-1078's words, since the second runner is not the capper, but it is a hand-off shape.
  - **3 are doubtful.**
    - One v Apes 10:06: One's Mes/A is in the enemy base at the set-off and no carry starts in the next 60 s. That is
      likely a player back from a split, whom R-1078 excludes. https://tolkano.com/match/1789250570587542
    - OG v hold 4:44: the runner is in the enemy base at the set-off. The same question.
      https://tolkano.com/match/1790539544338512
    - Men v cope 6:21: Men's Hammer is still at the stand 15 s after the set-off, and picks up at 6:58 after the cap at
      6:51. That is a late double read as early. https://tolkano.com/match/1788985650189968
- **Double, late: 8 of 10 read right**, if loosely.
  - Three are at the first cap after the opening (MBP v chic 0:48, MBP v chic 1:00, Crew v hook 2:25). That is H17's spot,
    "cap second and send a player back at once".
  - **2 are wrong.**
    - DUM v chic 3:05: a lift put down inside 3 s (fault 1). https://tolkano.com/match/1791876151977610
    - cope v Apes 1:20: the record names the 8 Monk as the capper, but the replay has cope's Mes/A capping at 1:19 and
      lifting the next flag at 1:20. So either the capper is misnamed and this is a single, or the flag record has a hole
      (fault 4). https://tolkano.com/match/1794608711686032

**So, for q10:**
- The single side is clean.
- The early double side holds about 3 in 10 doubtful cases. Two of them are a runner coming from the enemy base, which
  R-1078 excludes.
- The late side is mostly clocked from the pickup.
- Before any comparison, I'd hold the early doubles to runners whose set-off was not inside the enemy base or a split
  (the split record can tell them). Fable or the co-ordinator to say.

**The results he named** ("judged on flag advantage and on kills"):
- The flag lead and tally at 60 s and 120 s from the label.
- The next cap's second.
- Kills and own deaths at the main fight the second runner leaves, over 30 s and 60 s.
- All held alike: alive each side, the minute, the tally band, the fight state on half; inside one match; shuffled labels.

**The clock is the open choice.**
- An early double sets off before our cap. A single cannot set off until after it.
- My proposal is to measure both sides from our cap, with the early doubles' own seconds from their set-off shown beside it.
- To be ruled by the co-ordinator or Fable before any run.

### q9. Who is sent to run when the usual flagger is on heavy death penalty (with H5)
**The usual flagger** is fixed at the set-off second: the player of his team with the most carrying seconds in the match
before that second. That never uses later runs. H5's whole-match flagger is shown beside it. Heavy is -16 or worse.

| the usual flagger, alive at the set-off, his morale | runs (matches) | he ran | another ran |
|---|---|---|---|
| boosted | 1,226 (320) | 532 | 694 |
| 0 | 4,146 (761) | 1,717 | 2,429 |
| -1 to -15 | 949 (321) | 431 | 518 |
| **-16 to -30** | 229 (115) | 96 | 133 |
| **below -30** | 83 (47) | **29** (too few) | 54 |
| dead at the set-off | 132 | 7 | 125 |

- **Heavy, both bands: he ran 125, another ran 187** (136 team-matches, 37 with both). Over 30 each side; below -30 alone
  "he ran" is too few.
- H5's whole-match flagger on the same runs: he ran 151, another 156. As filed on batch 18 it was 191 against 164.
- **The usual flagger is a loose role.** Even at 0 morale another player runs 59% of the time. "The usual flagger" on this
  record is the most frequent runner, not a fixed job, so q9 compares "did the usual one run" against a base rate that is
  already mostly "another".
- The substitutes' own morale, of 187: 0 in 69, boosted 17, -1 to -15 55, -16 to -30 25, below -30 21. That is 46 at -16 or
  worse themselves.
- Overlap with q10: of the 312 heavy cases, 52 are singles, 49 other runners, 41 early doubles and 11 late doubles. The
  rest followed an uncapped flag or were a team's first run. Who runs and how the run was sent are tangled.

**Ten of each read:**
- **He ran: 10 of 10 are the named player carrying.** Two are hand-ons.
  - Crew v Team 17:20: Monk 4 drops, Warrior 1 caps, Monk 4 goes again. https://tolkano.com/match/1789076456246415
  - meow v BcS 4:03: AoB carries to 4:25, Mes/A caps from the stand (fault 2's shape).
    https://tolkano.com/match/1791059599272139
- **Another ran: 9 of 10 are another player carrying while the usual one was alive.**
  - TFS v 옷옷옷옷 8:01 (unconfirmed pair) is the usual flagger's dropped flag picked up by a team mate. That is a flag
    handed on, not a choice of who to send. https://tolkano.com/match/1791578304290344
  - Book v Team 18:19 is also an early double run. https://tolkano.com/match/1792610765629795
- **H5's loose end:** the runner's own morale on the counted runs is boosted 1,140, 0 4,053, -1 to -15 1,187, -16 to -30 270,
  below -30 142. That is enough to recount "a boosted runner's flag gets in less often".

**The results:** the runner dead on the run, the flag in at all, the flag in in time, our flag returned, own deaths at the
fight, held as H5.

### q27. Kills in the 15 s before a base res against the 15 s after
- **Base res:** every 2:00 of the match clock (`RES_EVERY`). Each match's own res second is read from when its dead come
  back, 0.5 to 1 s before the even minute.
- **A team-res moment** is one team at one res. Its deaths are the other team's kills.

| | moments (matches) | deaths 15 s before | deaths 15 s after | moments with a death before / after / both |
|---|---|---|---|---|
| 130 s or more left | **10,180** (926) | **1,196** | **956** | 979 / 819 / 224 |
| under 130 s left, apart | 2,282 | 717 | 812 | 483 / 520 / 232 |

- By 5 s from the res: -15 to -10 s 416; -10 to -5 s 406; -5 to 0 s 371; 0 to +5 s 378; +5 to +10 s 275; +10 to +15 s 297.
- By res, the before side is larger at every res to 16:00. Before against after:
  - 2:00: 258 against 211
  - 4:00: 196 against 152
  - 6:00: 148 against 123
  - 8:00: 124 against 96
- 363 of 1,852 team-matches hold deaths on both sides at some res.
- This is a count of when deaths fall, not a choice. A held comparison needs Fable's design. The "before" deaths come
  back at once (5,283 players were resed at the base res having died before it). That is why a kill there is cheap, and
  is his "timing" point.

**Ten of each read: 20 of 20 read right.** The deaths fall where stored, and the "before" dead stand up at the res second.
- chic v OG 3:59: three of chic's die at 3:47 to 3:57 and all eight stand at 3:58.
  https://gvg.report/report/26c11b11-3665-564e-acd3-cd17cad20529
- Team v Men 4:01: Team's Hammer and Stand Mes die 3 s after they are resed (caught at their base res).
  https://tolkano.com/match/1794514339488561
- Men v Fun 6:01: Warrior 2 dies at 6:01 and is up again at 6:06. https://tolkano.com/match/1789248759869642

**Not built:** "why some teams caught at their base res die and others do not", and "a team dying before time on
purpose". The first needs where the res comes up and who waits there. The second needs the energy reading. Both are for
after the count.

### H6's two cuts ("their monks pressed": all low against one low; the edge with their monks not pressed)
- **Data:** the filed data, batch 18's numbers edges on the side up, after a wipe left out: 5,661, of which 5,119 have
  90 s or more left (as filed) and 4,795 have 130 s or more.
- **The figure:** his figure (R-1044, the single high set) for each of the fight's backline monks of the team down.
- **"Low"** is under 40.8: the low third of all 10,605 monk readings, fixed by rule as H6's thirds were.
- The shown figure (gvg.report's energy on the set held, low under 13.0) is printed beside it in `h6cut.txt`.

| their monks, 130 s or more left, his figure | edges (matches) |
|---|---|
| **all low** (two or three monks, all under 40.8) | **418** (all 2 low 194, all 3 low 224) |
| **exactly one low** (1 of 2 low 418, 1 of 3 low 531) | **949** |
| two of three low | 433 |
| **none low, not on death penalty below -15** (two or more monks) | **1,601** |
| one monk only (not low 609, low 134) | 743, apart |
| their monks on death penalty below -15 | 175, apart, every cut too few |
| no energy read | 446 |

- With 90 s or more left, as filed: all low 474, exactly one low 1,010, none low 1,664.
- On the shown figure the "all low" side is smaller: 303.

**Ten of each listed with links and their monks' figures** (`extra.txt`). **Not read against the replay:** the replay reader
shows places, not energy. The energy reading was checked under R-707 when H6 was filed (hypotheses-8).
- What the list shows: the "all low" monks mostly sit just under the line (37 and 37; 36 and 32). "All low" on this
  line is often two monks in the high thirties, not two dry monks.
- One drawn edge is at 0:36, inside the opening. H6 as filed did not set the opening apart. I'd do so in the cut.

**The results** as H6: the other team's deaths and own deaths in the 60 s from the told second, held as filed (fight state
thirds, alive, the minute, the edge's source), inside one match, shuffled labels.

### Questions before any comparison (for Fable or the co-ordinator; none is Denning's yet)
1. **q10, the early doubles that set off from the enemy base** (2 of 10 read): set them apart as "back from a split" under
   R-1078 before comparing? They can be told from the split record.
2. **q10, the clock:** measure both sides from our cap, or each from its own set-off?
3. **q9:** with "the usual flagger" this loose (another ran 59% even at 0 morale), should the flagger be fixed across the
   guild's other games (the same character, from `data/matches/`) rather than inside the match?
4. **H6:** is "low" a third of all monk readings (40.8, as fixed here), or his own line for a pressed monk if he has one?
5. **A7** waits on lane 2's "falls back" count.

## Part 2. The results (as Fable's batch read 1, section 2, set them)

Run as Fable's batch read 1, section 2 (Lane 3) says. Prints and scripts were kept outside the repository
(`hyp-lane3-results/`). The count before it is Part 1. Nothing was on GitHub or in the repository when it was handed in. No sealed field was read.

**These are readings of what teams usually got, not advice** (R-904): no held-out test has been run. No win points
(R-1055). Each result carries its own verdict (R-1045).

**Common to every table.**
- **Source:** round 7's record of decisions, stored 12 Dec, on the 1,007 counted games. Each result is run again after
  the flag design's part 1 and after round 9 lands.
- **Held alike:** alive on each side (8, 7, 6 or fewer), the minute in fives, and the tally band (behind, level, ahead).
  q9 also holds the kind of run.
- **Fight state:** held only where it is read. That is 554 of the 1,007 games on round 7's cache, and batch 18's own
  table for H6.
- **Inside one match:** the team-match is the cell.
- **Ranges:** 90%, from drawing whole matches again (200 draws).
- **No-information line:** labels shuffled inside the cells (200 shuffles).
- **Verdict words:**
  - *holds:* larger than the no-information line, and the range clear of 0.
  - *leans:* near the line, or the range clear of 0.
  - *too few:* a side under 30.
- **Kept apart:** Shadow of Haste runs before 22 October (R-456), the opening, under 130 s left, and a player of ours
  just lost.
- **Fault 1** (a lift put down) stays in, with its counts as given in the count. 125 of 6,792 runs.

### q10. A double run against a single run
**The set-apart first (R-1078).**
- 140 early doubles whose runner set off from the enemy's base, or while he was in a split of his team (the split record,
  ±2 s), are set apart: 134 from a split and 19 from the enemy base, some both.
- That leaves **1,024 early doubles** (1,009 with a cap and 130 s left after it).
- **Ten more early doubles read** (`read_cases2.txt`): **8 of 10 are his double run**, so it may run.
  - **Two of the eight are hand-ons:** the first carrier hands the flag on and goes back.
    - 옷옷옷옷 v Team 0:50 (https://tolkano.com/match/1791057254459650)
    - Men v HC 8:07 (https://tolkano.com/match/1794165560365719)
  - **Two name the wrong capper:** the double is real, but the record's capper is not the one who capped.
    - hook v Men 2:19 (https://tolkano.com/match/1788818787994352)
    - ohno v push 0:47 (https://tolkano.com/match/1788730984071197)
  - **One is marginal:** HC v hdm 2:24. The Hammer is at the stand at the set-off and goes home about the cap.
    https://tolkano.com/match/1793741033246603
  - **Two doubtful.** In each the runner is still on the push side or at the stand after the cap, so he set off after it:
    - Book v hook 18:38 (https://tolkano.com/match/1790011054270814)
    - Book v hook 4:06 (https://tolkano.com/match/1794607892584574)
- **Late doubles:** only the 97 whose set-off was read. The other 200 are clocked from the pickup and kept apart.

**The clocks.**
- Flag results are counted from our cap, for every side: the lead and tally change at 60 s and 120 s, and the seconds
  to our next cap.
- Fight results are counted from each runner's own set-off, over the seconds he is away (to his run's end). The same is
  given from our cap beside.
- "Kills" are the other team's deaths; own deaths leave the runner out. Both are counted anywhere on the map, not only
  at the main fight.

**Early double (1,009) against single (2,117)**, held alike:

| result | early double less single (90%) | no-info | verdict | inside one match |
|---|---|---|---|---|
| flag lead change, 60 s after our cap | **+24.9 s** (+22.7 to +27.7) | 3.7 | holds | +24.1, holds |
| flag lead change, 120 s after | **+14.9 s** (+12.7 to +17.6) | 3.5 | holds | +9.7, holds |
| tally change, 60 s after | +0.31 (+0.27 to +0.37) | 0.06 | holds | +0.33, holds |
| tally change, 120 s after | +0.11 (+0.06 to +0.16) | 0.06 | holds | +0.01, no difference |
| seconds from our cap to our next cap | **-41.7 s** (-47.2 to -34.6) | 7.1 | holds | -40.9, holds |
| kills while the runner is away | +0.00 (-0.06 to +0.07) | 0.09 | no difference | +0.08, leans |
| own deaths while he is away (runner apart) | -0.10 (-0.16 to -0.03) | 0.09 | holds | +0.00, no difference |
| the runner died on the run | -1.4 points (-2.6 to -0.3) | 1.6 | leans | -1.2, no difference |
| seconds he is away | +7.5 (+3.3 to +11.3) | 5.0 | holds | +5.3, leans |
| kills, 60 s from our cap | **-0.11** (-0.16 to -0.06) | 0.06 | holds | -0.08, holds |
| own deaths, 60 s from our cap | -0.03 | 0.05 | no difference | +0.04, no difference |

- With the fight state held (515 against 1,091), the flag figures are the same. The kills in the 60 s from our cap are
  -0.07 (leans), and own deaths while away are -0.13 (holds).
- **What it says:**
  - The early double gains what he named: the next flag comes about 40 s sooner and the flag lead is +15 to +25 s up.
  - It costs a little at the fight in the minute after our cap: about a tenth of a kill fewer, inside one match too.
    That is one fewer body there.
  - While the second runner is away, kills are no different, and own deaths are no worse.
  - The gain is partly built in. At our cap the double's next flag is already on its way, and that is the thing being
    bought.
- **Verdict:** a trade. The flag gain holds; the cost in kills in the minute after the cap holds, small.

**Late double (97 with the set-off read) against single:**
- Flag lead +18.6 s at 60 s (holds) and +13.0 s at 120 s (holds; inside one match +2.2, no difference).
- Next cap 33 s sooner (holds, inside one match too).
- Kills and own deaths: no difference. Own deaths 60 s from our cap -0.12 (leans).
- 97 is enough to run, but with the fight state held it is 47. That is near the line, so the 120 s and fight figures are
  thin.

**Other runner (1,686) against single, as the third side:**
- The flag comes 33 s later (holds), and the tally is down -0.06 at 60 s and -0.11 at 120 s (holds).
- Kills +0.10 and own deaths +0.10 in the 60 s from our cap (both hold).
- An "other runner" run is a slower flag, with more fighting around it. That is likely because these are runs sent from
  the middle of a fight, or from a player home for another reason (about 60% were already in base or on our backside at the set-off: 389 and 616 of about 1,680). It is
  no choice of the team's to pick; it is the comparison's base line.

### q9. The usual flagger on heavy death penalty: he ran (125) against another ran (187)
- **First half (the count):** teams do not change who runs. Another player runs 60% when the usual one is on -16 or
  worse, and 59% at no death penalty.
- **Held alike** (alive each side, minute, the kind of run):
  - **Runner died on the run:** 17.6% against 8.6% raw; held **+7.7 points** (-0.1 to +15.1, no-info 8.5): **leans**.
    With the fight state held (66 against 105): no difference. Inside one match: +5.7, no difference.
  - **Flag in at all:** 69% against 66%; held +0.9 points: **no difference**. Flag returned: no difference.
  - **Kills in 60 s:** no difference held alike. With the fight state held, +0.23 (holds, on 66 against 105). Own deaths:
    no difference.
- **The -16 to -30 band alone** (96 against 133):
  - Runner died +9.3 points (leans).
  - Inside one match: the flag in +16 points and returned -16 points when he ran himself (both lean). That runs against
    the swap, on few cases.
- **Below -30 alone:** 29 against 54, too few. Not run.
- **What it says:** H5's direction shows again (a runner on heavy death penalty dies more on his run), but the flag gets
  in as often. Swapping him out buys nothing seen on the flag.
- **Verdict:** runner's death leans; the flag no difference; too few below -30.

**H5's loose end: a boosted runner (1,140) against a runner at 0 (4,053), all counted runs:**
- Flag in at all: no difference held alike (+0.5 points). Inside one match **-7.7 points (holds)**; with the fight state
  held, -3.8 (leans).
- Returned: -3.7 points (holds).
- Kills in 60 s: +0.14 (holds). Own deaths: -0.05 (holds).
- **What it says:** inside one match, a team's boosted runs get in less often than its unboosted ones. That is the old
  loose end, seen again. A boost is held while the team holds the stand and is winning: kills are up, deaths down. A
  team holding the stand may also bring its flag in less urgently.
- **Not checked:** whether the flag is held at the stand on purpose (the stay).

### q27. Deaths in the 15 s before a base res against the 15 s after (pairs inside the moment)

| | team-moments | before less after, a moment (90%) | no-info | verdict |
|---|---|---|---|---|
| **at the base res**, all | 10,180 (926 matches) | **+0.024** (+0.017 to +0.030) | 0.011 | holds |
| both teams at eight 15 s before | 5,644 | -0.003 | 0.012 | no difference |
| not both at eight | 4,536 | **+0.057** (+0.045 to +0.070) | 0.014 | holds |
| **the check: the odd minute** (res + 60 s), all | 9,690 | **-0.026** (-0.034 to -0.019) | 0.011 | holds (the other way) |
| odd minute, both at eight | 6,852 | -0.025 | 0.011 | holds |
| odd minute, not both at eight | 2,838 | -0.028 | 0.021 | holds |

- **What it says:**
  - **Away from the res:** deaths come after the 15 s mark more than before it. Fights build, and one death brings the
    next.
  - **At the res it turns:** more deaths fall in the 15 s before it than after, about 0.05 a team-moment against the
    check.
  - **Where it comes from:** all of it is moments where somebody was already down 15 s before. With both teams at
    eight, the res changes nothing.
  - **The reading:** the res stops a fight's cascade (the dead come back and the side that was losing bodies is whole
    again); it is not a team holding its kills.
- **Not read:** whether a team "times" a kill for just after the res, and "dying before time on purpose". It is a count
  of when deaths fall, filed as that.

### H6's cut, on his four bands (energy.POOL_BANDS; his figure, rounded)
**Count again.**
- 5,661 edges; opening 353 apart, under 130 s left 864 apart; **4,444 counted**.
- Their monks by band, over all readings:
  - 12 or under: **81**
  - 13 to 28: 620
  - 29 to 38: 1,996
  - 39 and over: 6,848
- **His lowest band almost never holds a monk at the told second.**

| their monks at the told second | edges (matches) |
|---|---|
| all in the lowest band (12 or under) | **0** |
| all in the two lowest (28 or under) | **23** (23) |
| two of three in the two lowest | 66 |
| exactly one in the two lowest | **446** (322) |
| none in the two lowest (their monks not pressed) | **2,772** (792) |
| one monk only | 689, apart |
| their monks on death penalty below -15 | 161, apart |
| no energy read | 287 |

**Run, held as H6 was filed** (fight state thirds; own two or more more than theirs, with theirs alive; minute in fives;
the edge's source). Kills and own deaths in the 60 s from the told second:
- **All low against one low:** 23 against 446, **too few**. With all in the lowest band there is none.
- **Exactly one in the two lowest against none** (446 against 2,772):
  - Kills **+0.38** (+0.26 to +0.51; no-info 0.14): **holds**. Inside one match +0.40, holds.
  - Own deaths: no difference.
- **All in the two lowest against none:** 23 against 2,772. +0.73 kills, too few.
- **What it says:**
  - On his bands, "their monks pressed" in practice means one monk of theirs at 28 or under.
  - That edge gives about four tenths of a kill more in the minute than an edge on fresh monks. Own deaths are no
    worse.
  - "All of them low" is too rare at the second an edge is told to be read.
- **Verdict:** one pressed monk against none holds; all against one is too few.

### Not checked
- Fight state is held on just over half the games (round 7's cache, 554 of 1,007).
- Kills and deaths are counted anywhere on the map, not at the main fight alone.
- q10's misnamed capper (2 of 10 read) is not mended. It does not change a double into a single in those two.
- Late doubles without a read set-off are kept apart, not mended.
- q9's 'how' is blank in 324 runs; they count as "not in".
- A7 waits with lane 2 (the Reading lane's "falls back").
