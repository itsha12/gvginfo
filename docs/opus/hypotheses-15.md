# Hypotheses, batch 4 (13 December): the hand-in

Opus Hypotheses lead (batch 4). The order is Fable Analysis 51's read 1, section 3. Items 1 to 6 were run. Item 7 (H10 once
more) was not reached. Nothing here is an engine reading; Fable reads this batch before anything changes the engine (R-1039).

## How every test here is run
- **Data.** Round 7's trial plays and record of decisions, which is today's main engine. Counted matches only: the tests-only
  and henchman games are out, and the 111 fetched November and December games are not read.
- **Two new extracts**, both read from the engine's own functions on the `replays` branch, with no engine change:
  - our main team at a play's start and 10 s on (`Moments.main_alive`, 2,971 plays);
  - every second of 1,007 matches: `flagstate.flag_at` (each flag's standing, its carrier, `waiting_at_stand`; on the ground,
    `flagstate.lying`'s place), the stand's owner, R-408's tally, and the scoreboard's `flag_lead`. Also caps, pit NPC deaths
    and boosts.
- **The figure** is batch 2's: the difference held alike inside cells, each cell weighted by its smaller side. The 90% range
  comes from drawing whole matches again, 200 times. "No-info" is the 95th percentile with the label shuffled inside the
  cells.
- **Three ways for every result:** cells; cells plus the fight state (the deaths model's thirds, on the 554 cached matches
  only, "half"); and inside one match.
- **Four verdicts only:** holds, leans, no difference, too few.
- **Fable Analysis 51's two proposed rules are applied.** Where a choice is told over a stretch, the result is counted again
  from the stretch's end. Opening runs and splits (before 0:40) are kept apart.
- **Cases.** Ten a side for every test, read against the replays: 130 prints, read by three reader agents of this session
  from the prints (`hyp-r4/read_*.txt`). TB's 50 cases were read in batch 2. Every case carries its Tolkano link.
- **Scripts** are outside the repository, in the notes folder's `hyp-r4/` (`lib4.py` holds the figure and the windows).

## 1. The back-up flag held at the stand, with the stand ours (his shape, R-1149)
**His words (answer to fa51's question 1):** "it's when we have the stand capped, we have a back-up flag in hand close to
the stand, and they haven't picked up yet or just picked up flag". The number is for the data to show.

**Definitions, fixed before reading.**
- **Arrival (the spot):** the first second our flag reaches the stand area while the stand is ours. Either it is in hand
  there (`waiting_at_stand`), or it is put down there straight from a carry.
- **His shape:** at the arrival, their flag is at home, or was picked up 15 s or less before.
- **The choice, at +10 s:**
  - held: still in hand, or capped back;
  - dropped: lying on the ground.
- **Results from +10 s:**
  - kills and own deaths in 60 s;
  - caps ours less theirs, and the scoreboard's flag lead change, to +130 s;
  - their boosts in 180 s;
  - the seconds from their cap to our cap-back.

**Count.**
- 1,041 arrivals with the stand ours. In 554 of them their flag had been out longer; 88 had it on the ground; 23 had it at
  the stand.
- His shape, past the opening and with 130 s or more left: **329 in 224 matches. 146 were held** (82 in hand at the stand,
  64 carried on) **and 183 dropped.**
- **Their flag:** at home 55 held and 117 dropped; just picked up 91 held and 66 dropped.

**The number (R-408's tally at the arrival, in his shape).**
- Held: median 1.35 (a quarter at 1.04 or less, a quarter at 1.68 or more). 84 of 146 are at 1.3 or over.
- Dropped: median 1.70; 134 of 183 are at 1.3 or over.
- So his shape sits at about **1.3 to 1.7 on the tally**: one flag up plus the back-up at the stand. In R-408's units that is
  "a flag and a half".

**Results: held against dropped, his shape.**

| result | cells (alive each side, minute, tally band) | + fight state (half) | inside one match |
|---|---|---|---|
| kills, 60 s | -0.14 (-0.34 to +0.03; no-info 0.22) | +0.09 | -0.09 |
| own deaths, 60 s | -0.07 (no-info 0.17) | -0.08 | -0.04 |
| caps net, 2 min | -0.02 (0.11) | -0.12 | +0.02 |
| scoreboard flag lead, 2 min | -0.0 s (8.6) | -10.2 s (12.9) | +3.4 s |
| their boosts, 3 min | -0.01 | -0.04 | +0.02 |
| cap-back after their cap | -7.8 s (22.4; 105 v 77) | +10 s | +6 s |

Raw, held teams made fewer kills (0.37 against 0.72 in the minute). Held alike, that goes away.

**Cases read (20).**
- Held: 6 of 10 match the replay clearly.
  - Two are weak: cope v One at 2:50 (https://tolkano.com/match/1792261424883760) and MBP v RV at 2:42
    (https://tolkano.com/match/1793779467239045). In both the carrier is out on the push side, not at the stand.
  - In two the print shows no carrier at the second: Apes v Book at 12:53 (https://tolkano.com/match/1795211290843591) and
    Men v Team at 5:07 (https://tolkano.com/match/1794343819396596). The engine reads a flag in hand that the carries do
    not show. That is for the Reading lane to check.
  - Five of the six clear ones are cap-backs, both caps inside seconds: RACK v MBP at 8:28 (9:37 and 9:39); MBP v Dz at
    14:06; Men v cope at 20:40, both capping at 21:16 with Men killing two at the stand
    (https://tolkano.com/match/1790719612804763); TFS v One at 10:04; cope v Book at 6:03.
  - "Just picked up" was 40 to 75 s old in two (TFS v One, cope v Book): the 15 s test reads the last pickup run, not the
    first.
- Dropped: 9 of 10 have no carrier at +10 s. Only four show a real put-down at the stand. For example, DMG v Team at 15:37
  (https://tolkano.com/match/1788735123514954): DMG's Mes/A put it down at the stand and DMG capped back seven seconds after
  Team. The others are a flag lying near the stand that the arrival rule took as a fresh arrival.

**Verdict: no difference** between holding the back-up in hand and putting it down, on kills, deaths, flags and the
cap-back, all three ways.
- The test is weak on the dropped side: 4 of 10 cases read are a real put-down.
- What his shape is, as read: one flag up with the back-up waiting at the stand (tally 1.3 to 1.7). In the held cases read,
  the back-up's work is the cap-back within seconds of their cap.
- **His "stay to kill 8 against 7" at this point is not yet tested**: the team at the stand in this shape against the same
  lead without a back-up out. For Fable to order.

## 2. Down a player at the main fight: damage kept in against pulled out
**Definitions, fixed before reading.**
- **Pool:** every numbers play on the side down, with the main team read and 80 s or more left.
- **Pulled out:** one or more of our main team's damage dealers (not a backline monk) is alive and out of the main team
  10 s on.
- **Kept in:** each one is in it or dead.
- **Held:** the numbers, the minute, our main damage and monks, their main damage and monks; then the fight state; then
  inside one match.
- **Results from +10 s.**
- **Re-cut after reading the cases** (the definitions otherwise unchanged): the opening (before 0:40) is kept apart, and a
  pulled-out damage dealer who sets off with our flag within 30 s is left out.

**Count:** 2,517 plays in 895 matches, 369 pulled out against 2,148 kept in. 231 opening plays and 205 with under 80 s
left are apart. Pulled out by one: 289; two: 66; three or four: 14. Our monks also left in 126.

**Results, pulled out (not to run the flag) against kept in.**

| result | cells | + fight state (half) | inside one match |
|---|---|---|---|
| kills, 60 s | -0.05 (no-info 0.10) | -0.08 | +0.02 |
| own deaths, 60 s | +0.13 (0.34) | **+0.72 (+0.21 to +1.26; 0.55) holds** | +0.02 |
| scoreboard flag lead, 2 min | -1.7 s | -12 s (14.7), leans | +6 s |
| caps net, 2 min | +0.03 | -0.08 | +0.06 |
| our NPCs lost, 60 s | -0.03 | +0.08 | +0.08 |
| their NPCs taken, 60 s | +0.12 (0.10) holds | +0.02 | +0.06 |

- **Down from kills only** (2,131): the same picture. Own deaths are +0.72 with the fight state held, kills -0.11 (leans),
  and the flag lead -16 s (leans). Inside one match everything is no difference.
- **Before the re-cut** (openings in, 423 against 2,325): the same.

**Cases read (20).**
- All 20 match the record's labels.
- Pulled out is mostly big deficits (2v6, 4v8, 5v8, 6v8) and players going to the flag or to defend. Four of ten picked up
  our flag within 10 to 40 s. Examples:
  - Free's Monk 5 at 14:02 (https://tolkano.com/match/1791143718596906);
  - chic's Dervish at 23:36 (https://tolkano.com/match/1794025541817445);
  - Crew v Apes at 12:14 (https://tolkano.com/match/1792187156515654): the Monk 1 took the flag, then four of Crew died in
    26 s.
- Four of ten kept-in cases were openings (now kept apart), and five were base or backside defence: often there was
  nothing to pull out to.

**Verdict: no difference across matches and inside one match.** The +0.72 own deaths with the fight state held (holds on
half the matches) is not seen the other two ways. Selection, said plainly: teams pull damage out when they are losing
badly, and the fight state takes some of that out on half the matches only.
- **The ratio's down side (fa51):** a down team whose damage stays in loses more players. This test does not show that
  keeping damage in costs players. If anything, pulling out does, on the half with the fight state. Not a result.

## 3. TB without opening splits (Fable Analysis 51's owed table)
Batch 2's rows without the 230 splits that arrive before 0:40: 902 answers in 416 matches.

**Pit NPCs lost in 90 s, each answer against sending as many or more:**

| answer | cells | + fight state (half) | inside one match | verdict |
|---|---|---|---|---|
| nobody (152) | **+0.52 (+0.38 to +0.69; 0.15)** | +0.38 (0.25) | +0.58 (0.36) | **holds** |
| fewer than came, two or more (134) | +0.25 (0.13) | +0.23 (0.18) | +0.27 (0.33) | **leans** |
| the 8 Monk alone (93) | +0.32 (0.17) | +0.14 (0.29) | +0.21 | **leans** |
| one other alone (91) | +0.29 (0.15) | -0.02 | +0.06 | **leans** |

- **Kills at the main fight:**
  - nobody +0.31 (no-info 0.23), gone with the fight state held and inside one match: leans;
  - the 8 Monk alone +0.52 (0.29), gone the other two ways: leans.
- **The 8 Monk alone against one other alone:** +0.55 main-fight kills (no-info 0.45), leans; pit NPCs +0.11, no
  difference. H25 stays a trade, as filed.
- **"Nobody, inside one match"** main-fight deaths +0.57 (no-info 0.46), as in batch 2. As fa51 read it, this is the reason
  for the choice, not its cost.
- **Sizes for filing:** nobody costs about half a pit NPC (+0.52) in 90 s. Fable Analysis 51's "about two thirds" (+0.70) was
  partly opening splits.
- Cases: batch 2's 50 read (41 past the opening).

## 4. H16 (b) on the run's time, with queue row 15
**Definitions.**
- **Pool:** every push on their flag runner with a snare of ours ready (`execution.snare_chances`, unit push), its start
  40 s or later, 150 s or more left.
- Their flag must be out at the push's start. Pushes where it was not are counted apart, 281 of them: fa51's fault, now
  counted.
- **Results from the push:**
  - their cap within 30 and 60 s;
  - seconds to their cap (within 120 s);
  - their scoreboard flag lead change to +120 s;
  - the runner died.

**Count:** 726 pushes in 356 matches. 632 used a snare (282 landed, 350 used and none landed) and 94 were ready and
unused.

| comparison | cap in 30 s | cap in 60 s | seconds to cap | their flag lead, 2 min | runner died |
|---|---|---|---|---|---|
| used against unused (cells) | -0.03 | +0.05 | +4.5 s (7.0) | -5.6 s (9.6) | **+0.06 (0.06) holds** |
| + fight state | +0.02 | +0.05 | +2.1 | -1.9 | +0.04 |
| inside one match | +0.07 | +0.15 leans | -3.2 | +7.6 | 0.00 |
| **landed** against unused (cells) | -0.09 leans | +0.04 | **+7.1 s (6.5) holds** | -4.9 | +0.05 leans |
| + fight state | -0.07 | +0.02 | +4.2 | -2.9 | 0.00 |
| inside one match | +0.13 | +0.19 (holds, the wrong way) | -7.2 | +12.5 | 0.00 |
| landed against used, none landed (cells) | **-0.12 (0.07) holds** | -0.02 | +3.4 | -0.1 | -0.02 |
| + fight state | **-0.16 (0.11) holds** | -0.02 | +4.2 | -0.1 | -0.06 |
| inside one match | -0.11 | -0.14 leans | +5.6 | -5.8 | -0.02 |

**Cases read (30).**
- 26 of 30 match.
- **Four are a different runner** than the one named. In each the named player picked the flag up only later, after a drop
  or a hand-off:
  - Men at 0:42 (https://tolkano.com/match/1793648539626584);
  - BcS at 1:16 (https://tolkano.com/match/1793997542530899);
  - Book at 14:48 (https://tolkano.com/match/1793130374055111);
  - chic at 9:38 (https://tolkano.com/match/1795063677202414).
  
  The push names a player who was not then carrying, the same fault as fa51's three.
- "Used, none landed" is nine times in ten Harrier's Grasp. Three of its caps came within 10 s of the push: a snare used at
  the stand.
- Landed is mostly Pin Down (7 of 10), and 4 of 10 landed pushes are in the first 1:04.

**Verdict.**
- **A snare that lands slows their cap:**
  - a third fewer of their caps inside 30 s than a used snare that missed (-0.12, holds with the fight state held; leans
    inside one match);
  - about 7 s longer to their cap than no snare used (holds on cells only).
- **It does not stop the flag:** no difference on caps at 60 s, or on their flag lead two minutes on.
- **Used against unused: no difference on the run's time.** Runner died +0.06 holds on cells only, as batch 2.
- H16 (b) on flags: no difference. Row 15: **leans** on time (a landed snare delays their cap by seconds, not a flag).

## 5. The commentary tests: T3, T4, T12
### T3. A flag carried into a fight by a weapon character, against a caster or monk
**Definitions.**
- **Pool:** 'flag in a fight', branch carried in, from 0:40, 60 s or more left.
- **The comparison:** weapon character (2,568) against smite, backline or other (4,821), in 872 matches.

| result | cells | + fight state (half) | inside one match |
|---|---|---|---|
| carrier's team kills, 20 s | **-0.06 (no-info 0.02) holds** | -0.05 holds | -0.05 holds |
| kills, 40 s | **-0.13 (0.03) holds** | -0.08 holds | -0.10 holds |
| own deaths, 20 and 40 s | -0.01 / +0.01 no difference | no difference | no difference |
| flag capped within 30 s | **+0.11 (0.02) holds** | +0.13 holds | +0.14 holds |
| flag returned | -0.02 (0.01) holds | -0.02 leans | -0.03 holds |

**Cases read (20).**
- The carrier matches in 20 of 20.
- A fight is visible at the start in only 5 of 10 a side.
- The weapon carriers are mostly the team's set runners (AoB Derv 4, Hammer 3, Warrior 2) on plain cap runs. They made
  0 kills in all 10.
- The caster and monk carriers made kills in 3 of 10; for example, Book's Mes/A at 1:45
  (https://tolkano.com/match/1794867468300125), with two kills at the stand.

**Verdict: holds as a trade.**
- A weapon character carrying makes about a tenth of a kill fewer in 40 s (his and R-1086's point: a weapon character
  carrying is out for offence).
- The flag gets in within 30 s 11 to 14 points more often, with no difference in own deaths.
- Selection, said plainly: weapon carriers are mostly dedicated runners on clean runs, not a weapon character picking a
  flag up inside a fight. His calls (M10, M23, C20) are about the latter. A narrower cut (carrier picks up inside a fight)
  is for Fable to order.

### T4. The usual defender carrying the flag when a split comes
**Definitions.**
- **Usual defender:** the player named most in the team's other answers that match, at least twice.
- **The comparison:** he carries at the split's arrival (151) against not (1,471), in 314 matches; 1,129 splits had no
  usual defender.
- He is the 8 Monk in 614 splits, a Ritualist in 219, a Mes/A in 153.

| result | cells | + fight state | inside one match |
|---|---|---|---|
| pit NPCs lost, 90 s | +0.08 (0.14) | +0.17 (0.23) | +0.13 (0.16) leans |
| all NPCs lost | +0.10 | +0.19 | +0.11 |
| main-fight dead | -0.11 (0.16) | -0.15 | -0.17 (0.18) leans |
| kills | +0.06 | +0.44 (0.33) holds | +0.06 |

**Cases read (20).**
- Label 1: 8 of 10 match. Two cannot be confirmed: the case team is itself in the other base (chic at 16:28,
  https://tolkano.com/match/1795290114740247; Team at 13:44).
- The split's arrival is visible in the groups in only 4 of 20.
- "He carries" is often the middle of a normal run, close to a cap. "He does not" is often "nobody carries".

**Verdict: no difference** (leans on pit NPCs inside one match, +0.13). The label is mixed with flag timing.

### T12. A player just base-resed or home from a split takes the next flag
**Definitions.**
- **Pool:** flag runs from 0:40, 90 s or more left, with a just-back player of that team at the pickup (resed, or a split
  of his ended, in the 20 s before).
- **The comparison:** a just-back runner (676: 621 resed, 55 from a split) against another runner (809), in 640 matches.

| result | cells | + fight state | inside one match |
|---|---|---|---|
| run captured | **-0.09 (0.06) holds** | -0.09 holds | +0.03 no difference |
| runner died | +0.06 (0.04) holds | +0.05 leans | 0.00 |
| seconds to cap | **+17 s (7.7) holds** | +21 s holds | +14 s holds |
| team kills, 60 s | +0.06 leans | +0.06 | +0.06 |
| own deaths, 60 s | +0.13 (0.12) holds | +0.14 | -0.06 |
| scoreboard flag lead, 2 min | -2.7 s | -2.1 | -5.9 |

**Cases read (20).**
- The runner matches in 20 of 20. Whether he was just back cannot be seen in the prints.
- Most just-back runners set off from the base group, a longer walk to the stand. In 6 of 10 the just-back player is the
  only candidate named.
- Six of 20 are at about 2:00, near the first wave.

**Verdict: leans.** A just-back runner's flag takes about 15 to 20 s longer to get in (holds all three ways). Captured and
deaths do not hold inside one match, and the flag lead is no difference.
- The time is mostly the walk from base: his line (bring the flag on the resed player, keep the main fight at strength)
  does not cost flags here, and gives no gain this test can see. The main fight's side (8 kept at main) is not measured
  here.

## 6. Queue row 6: a split answered within about 15 s against one at about 60 s
**Definitions.**
- **Pool:** answers to a split with someone sent, from 0:40, 165 s or more left. The delay is the answer's start less the
  split's arrival.
- **The comparison:** 0 to 15 s (1,543) against 45 to 75 s (47), in 554 matches.
- **Apart:** 642 answers that started before the recorded arrival, 301 at 15 to 45 s, 13 later.
- **Results** from arrival +75 s (the stretch's end) to +165 s, and, shown, from the arrival to +90 s.

| result | cells | + fight state | inside one match |
|---|---|---|---|
| pit NPCs lost, +75 to +165 s | -0.20 (0.20) leans | -0.39, too few (24) | **-0.35 (0.22) holds** |
| all NPCs lost, +75 to +165 s | -0.18 | too few | -0.39 (0.28) holds |
| own deaths, +75 to +165 s | -0.17 | too few | -0.11 |
| NPCs lost, arrival to +90 s | -1.24 (0.32) holds | too few | -1.33 holds |

**Cases read (20).**
- **The arrival is the weak part.** The print confirms a split arriving at the recorded second in only 3 of 20.
- In 7 of the 10 "within 15 s" cases first drawn, the answer had started before the arrival (now kept apart).
- Late answers came late because:
  - the team was away (in their base or at the pit);
  - a flag was being carried;
  - the main fight had wiped (chic at 21:24, https://tolkano.com/match/1791877271198392);
  - or a lone opening splitter.
- One lone splitter cost 4 or 5 NPCs: hook v Book at 2:34 (https://tolkano.com/match/1794865833479304).

**Verdict: too few for now.** The late side has 47 cases, and 24 with the fight state. The arrival is not read reliably (3 of
20 confirmed). Inside one match the late answer costs about a third of a pit NPC more after the stretch. The split's
arrival second is for the Reading lane to check (the queue's known gap 4).

## 7. H10 once more: not reached.

## For the Reading lane (through the coordinator; no engine change made)
1. **The push on a flagger names a player who is not carrying**: 4 of 30 more (item 4), beside fa51's 3.
2. **`flagstate` reads a flag in hand at the stand where `Match.carries` shows no carrier**: 2 of 10 held cases in item 1
   (Apes v Book 12:53; Men v Team 5:07).
3. **A split's arrival second:** confirmed in 3 of 20 prints; 642 answers start before it (item 6).

## Not done
- H10 once more.
- His "stay to kill 8 against 7" with the back-up at the stand, against the same lead with no back-up out.
- The fight state on every match (as before: half).
