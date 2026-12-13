# Hypotheses, batch 6 (13 December): the hand-in

Opus Hypotheses lead (batch 6). The order is Fable Analysis 54's read 1, section 3: (1) his turn counted by the second while their runner is
out; (2) T3, only if a cut by place finds it. Both were run, and every test's cases were read before this hand-in (50 prints). Nothing here is
an engine reading; Fable reads this batch before anything changes the engine (R-1039).

## How every test here is run
- **Data.** Round 7's trial plays and record of decisions, which is today's main engine (the replay-analysis code on main is unchanged since
  68e7e391, which batches 4 and 5 read). Counted matches only: the tests-only and henchman games are out, and the 111 fetched November and
  December games are not read.
- **Read from the engine's own functions** on the `replays` branch, with no engine change: batch 4's every-second extract (`flagstate.flag_at`,
  the stand's owner, R-408's tally, the scoreboard's flag lead), batch 5's shape arrivals and carries, and two new extracts in this batch: each
  side's main team (`Moments.main_alive`, R-335) with its flag carrier taken out, every second the stand is ours and their flag is carried, and
  every second of the 180 after each shape arrival (317,342 team-seconds in 908 matches); and, for T3, the picker's main team and whether both
  main teams are in one fight at the pickup second.
- **The figure** is batch 2's: the difference held alike inside cells, each cell weighted by its smaller side. The 90% range comes from drawing
  whole matches again, 200 times. "No-info" is the 95th percentile with the label shuffled inside the cells. **Three ways:** cells; cells plus
  the fight state (the deaths model's thirds, on the 554 cached matches only, "half"); inside one match (the same team in the same game).
- **Four verdicts only:** holds, leans, no difference, too few (a side under 30).
- Fa51's and fa53's rules kept: openings (before 0:40) apart; 130 s or more left. Fa54's: a kill counted in the cell the fight stood in the
  second before it; the carrier counted out of his team's attack wherever he stands (R-1086, R-1100); the flag game proper kept apart.
- **Cases:** ten a side for every comparison, read against the replay prints. Every case carries its Tolkano link and time (times are on our
  clock; Tolkano's can run about ten seconds earlier).

## 1. His turn, counted by the second while their runner is out (R-1149)
**His words (R-1149):** "it's when we have the stand capped, we have a back-up flag in hand close to the stand, and they haven't picked up yet
or just picked up flag." Then the team stays and plays eight against seven.

**Definitions, fixed before reading** (scratch `ext6.py`, `item1.py`).
- **Attack:** a team's main team (R-335) less any of its players holding a flag. "Ours larger": our attack more than theirs. "8 against 7":
  our attack 8, theirs 7 or fewer.
- **The flag game proper**, at a second: both teams eight alive and no split out on either side (the record of decisions' split plays, from
  their start to their end).
- **The shape:** batch 5's 274 arrivals. Followed from the arrival to their cap, or 180 s. **Their run:** from their pickup (the first second
  at or after the arrival with their flag carried) to the first second it is not carried. **The stretch of ours larger:** the first second of
  their run with ours larger, while it lasts. Its end: their cap (within 2 s); a death (within 2 s); their flag dropped or returned; our
  back-up taken up; else a player joining or leaving a main team.
- **Comparison, per second:** every second with the stand ours and their flag carried. 1 = our flag at the stand as a back-up (in hand
  waiting, or on the ground at the stand); 0 = our flag carried and not yet at the stand (our run under way). Kills and own deaths a minute.
- **Comparison, per pickup:** each pickup of theirs (their flag at home the second before, carried at it) with the stand ours, labelled by
  our flag at that second as above. Results: kills and own deaths in 60 s; their cap inside that run within 120 s; seconds to it; the
  scoreboard's flag lead change to two minutes on. Held: alive each side and the minute; + fight state; inside one match.

### The count (handed in first)
**274 shapes in 184 matches: 117 the flag game proper at the arrival (94 matches), 157 the rest.**

Seconds from the arrival to their cap or 180 s, by where their flag is, with their carrier out of their attack:

| | their flag at home | their runner away from their main team | their runner inside it | their flag on the ground or elsewhere |
|---|---|---|---|---|
| **flag game proper:** seconds | 6,030 | 1,615 | 3,148 | 1,192 |
| ours larger | 35% | 40% | 42% | 26% |
| 8 against 7 or fewer | 16% | 10% | 14% | 11% |
| mean attack difference (ours less theirs) | +0.20 | +0.16 | +0.27 | +0.07 |
| **the rest:** seconds | 9,587 | 2,158 | 3,690 | 2,589 |
| ours larger | 49% | 55% | 55% | 58% |
| 8 against 7 or fewer | 20% | 16% | 20% | 29% |
| mean attack difference | +0.78 | +0.68 | +0.79 | +1.04 |

- **With their carrier counted out, where he walks makes little difference.** In the flag game proper our attack is the larger one in 40 to
  42% of the seconds their flag is out, against 35% while it is at home: about one second in eight more, not the two in three that fa54's
  recount found by the bodies at +10 s. A full 8 against 7 or fewer is 10 to 14% of their run's seconds.
- **Their pickup:** inside 180 s (before their cap) in 102 of the 117 flag-game shapes and 232 of 274 in all; the middle wait from our
  arrival is 2 s in the flag game proper (5 s in all; it counts a flag already out at the arrival as 0). Their run lasts 31 s at the middle.
- **How long ours is larger in their run (flag game proper):** a stretch of ours larger comes in 72 of 102 runs (8 against 7 or fewer inside
  it in 23). It starts at their pickup (middle 0 s) and lasts 11 s at the middle (a quarter 5 s, three quarters 23 s). Over their whole run
  ours is larger 40% of the seconds on average; larger the whole run in 13, never in 30. The rest: a stretch in 103 of 130, 13 s at the middle.
- **Where it ends (all 175 stretches):** a player joining or leaving a main team 76; their flag dropped or returned 51; their cap 30; our
  back-up taken up 11; the window 4; **a death 3** (ours 2, theirs 1). In the flag game proper: 37, 13, 12, 7, 2 and 1.
- Commonest attack pairs ten seconds after their pickup (ours, theirs): 7 v 7 (21), 6 v 7 (17), 6 v 6 (15), 7 v 6 (13), 8 v 7 (13).

**Cases read (10 stretches).** The stretch and its end match the print in 9 of 10. His picture is there in two: RV v DUM at 7:18
(https://tolkano.com/match/1794025543556459): RV eight at the stand, DUM seven with their Assassin running; no kill; DUM capped 7:44, RV 7:50;
Crew v Apes at 6:24 (https://tolkano.com/match/1789801944460691): Apes's Dervish out from 6:08; caps traded at 6:58 and 7:03, one kill after.
Three of the four "flag game proper" stretches read are a push into their base or a scattered game: xxx v Crew at 14:48
(https://tolkano.com/match/1789162892365170, xxx in Crew's base), hdm v Book at 10:09 (https://tolkano.com/match/1795281588730894, both
spread in four or five groups). The rest are mostly a flag race in which both teams' runners are out (Dz v MBP 20:11, caps at 20:48 and 20:58;
Apes v Dz 1:25, caps at 2:11 and 2:17).

### Comparison, per second: back-up at the stand (1) against our run under way (0), while their flag is out
All: 15,202 against 84,420 seconds in 750 matches. Ours larger: 63% of seconds against 30%; mean attack difference +0.84 against +0.02.

| result | cells | + fight state (half) | inside one match |
|---|---|---|---|
| **all:** attack difference | **+0.72 (+0.60 to +0.83; no-info 0.03), holds** | +0.59, holds | +0.56, holds |
| kills a minute | +0.08 (0.00 to +0.15; 0.07), leans | +0.04 (0.13) | +0.03 (0.11) |
| own deaths a minute | +0.11 (+0.01 to +0.21; 0.06), holds | +0.15 (0.10), holds | +0.06 (0.10) |
| **flag game proper** (8,558 against 49,273 s, 662 matches): attack difference | +0.80, holds | +0.61, holds | +0.58, holds |
| kills a minute | **+0.13 (+0.04 to +0.26; 0.07), holds** | +0.10 (0.13), leans | +0.03 (0.14) |
| own deaths a minute | +0.05 (0.09) | +0.05 (0.10) | +0.10 (0.12), leans |
| **the rest** (6,644 against 35,147 s): kills a minute | 0.00 | -0.04 | -0.02 |
| own deaths a minute | +0.17 (0.10), holds | +0.29 (0.17), holds | +0.07 (0.15) |

### Comparison, per pickup of theirs: back-up at the stand (1) against our run under way (0)
All: 139 against 785 pickups in 448 matches. Their cap within 120 s: 42% against 81%; their run to a cap 55 s against 41 s at the middle;
attack difference at the pickup +1.06 against -0.18.

| result | cells | + fight state (half) | inside one match |
|---|---|---|---|
| **all:** kills, 60 s | **+0.21 (+0.07 to +0.34; 0.17), holds** | +0.03 (0.22) | -0.01 (0.24) |
| own deaths, 60 s | +0.05 (0.12) | +0.15 (0.18), leans | +0.12 (0.21) |
| their cap within 120 s | **-0.35 (-0.43 to -0.29; 0.08), holds** | -0.26 (0.11), holds | -0.13 (-0.27 to -0.00; 0.18), leans |
| seconds to their cap (67 against 666) | +15 s (15), holds | 0 | +3 s |
| flag lead, 2 min | **+19.5 s (+14.5 to +24.8; 7.7), holds** | +15.4 s (10.2), holds | +9.6 s (10.4), leans |
| **flag game proper** (70 against 422, 302 matches): kills, 60 s | **+0.29 (+0.10 to +0.47; 0.19), holds** | +0.05 (0.26) | +0.08 (0.31) |
| own deaths, 60 s | -0.10 (0.15), leans | -0.11 (0.17), leans | -0.01 |
| their cap within 120 s (30% against 81%) | **-0.50 (-0.60 to -0.40; 0.11), holds** | -0.41 (0.15), holds | **-0.26 (-0.43 to -0.06; 0.23), holds** |
| seconds to their cap | too few (23) | too few | too few |
| flag lead, 2 min | +19.8 s (10.4), holds | +17.1 s (11.5), holds | +7.4 s (17.6) |
| **the rest** (69 against 363): kills, 60 s | +0.11 (0.27) | +0.05 | -0.12 |
| own deaths, 60 s | +0.20 (0.21), leans | +0.46 (0.31), holds | +0.28 (0.36), leans |
| their cap within 120 s | -0.20 (0.13), holds | -0.14 (0.17), leans | -0.15 (0.33) |
| flag lead, 2 min | +18.6 s (11.0), holds | +17.8 s (14.2), holds | +11.8 s (14.3), leans |

### Cases read (20, per pickup)
**Back-up at the stand (10).** **Their "pickup" is a touch, dropped inside 10 s, in 6 of 10**, mostly with our team at or in their base:
BcS v hook at 17:16 (https://tolkano.com/match/1791495963268476): BcS seven in hook's base, hook's Ranger holds it 4 s, BcS kill five by 18:58;
Crew v Men at 18:22 (https://tolkano.com/match/1790979575895112): Crew eight pushing, Men eight in their base, a Warrior holds it 10 s, nothing
for a minute; also Men v hdm 9:11 (1 s), cope v One 6:00 (5 s), Free v Crew 6:12 (7 s), One v cope 4:25 (8 s). Four are a real run, and three
of those capped: げえええ v push at 19:14 (https://tolkano.com/match/1789582118942154), hold v MBP at 21:29 (hold lost three, MBP capped 22:28),
hdm v cope 16:25 (a run handed on, then caps traded four times). **His picture is there once, and it went against the staying team:** One v cope
at 4:25 (https://tolkano.com/match/1789330609219659): One eight pushing with the back-up at the stand, cope seven and their 8 Monk at home;
One lost three players (5:05, 5:34, 6:06) and cope capped at 5:48. Two labelled "flag game proper" are splits the split record does not
hold: Men v hdm at 9:11 (https://tolkano.com/match/1794607992115468, four and four a side, hdm's four in Men's base) and cope v One 6:00
(players of both in both bases).

**Our run under way (10).** 8 of 10 are a flag race: both runners out, caps traded inside a minute (meow v True 6:49; True v 옷옷옷옷 0:51; RACK
v chic 10:10, https://tolkano.com/match/1794025541817445, four caps in two minutes; Men v NwAy 12:22; BcS v hook 3:50, both Ritualists running;
Apes v One 4:02). One is a touch under pressure: hdm v TFS at 7:00 (https://tolkano.com/match/1790284493204460), TFS's Ritualist holds it 9 s
while hdm's eight kill four. Their pickup is a real run in 9 of 10.

### Verdict
- **The count, fa54's question ("is it eight against seven, and for how long"):** with their carrier counted out of their attack, in the flag
  game proper our attack is the larger one in about 40% of the seconds of their run (35% before they pick up), a full 8 against 7 in about one
  second in eight. When it comes it starts as they pick up and lasts about 11 s at the middle; it almost never ends in a kill (3 of 175): it
  ends when a player joins or leaves a main team, or their flag is dropped, returned or capped.
- **Kills, his gain:** leans at most. Per second in the flag game proper +0.13 kills a minute (holds in cells; leans with the fight state;
  nothing inside one match). Per pickup +0.29 kills in 60 s (holds in cells; nothing with the fight state or inside one match). The attack
  difference itself holds three ways (+0.6 to +0.8 of a player): the extra body is there and the kills are not shown.
- **Their cap stopped or delayed: holds as measured, three ways in the flag game proper** (their cap within 120 s, 26 to 50 points less), **and
  the cases show a selection**: with our back-up at the stand their "pickup" is a touch in 6 of 10, mostly with our team at their base, against
  1 of 10 while our run is under way (a flag race). So the figure mostly says the other team rarely runs into a team 1.5 up; it does not yet
  show that staying stops a run they have started.
- **Flag lead, 2 min: holds across games** (+15 to +20 s), leans inside one match (+10 s), no difference inside one match in the flag game
  proper. Not checked: whether the scoreboard's flag lead counts the back-up at the stand itself.
- **Own deaths:** no difference in the flag game proper; up outside it (+0.17 a minute, the rest: holds in cells and with the fight state).
- **His turn itself is still neither shown nor refuted.** The comparison is now the same spot (their flag out, the stand ours) with our
  runner back against our runner out, but "their pickup" mixes a run with a touch, and the touch side is a team already pressing.
- Selection, plainly: teams chose where their runner was. A team whose back-up is already at the stand is a team that is ahead and often at
  their base.

## 2. T3 by a cut by place: a weapon character takes the flag up inside the fight
**His calls (M10, M23, C20):** a weapon character carrying is out for offence; R-1086.

**Definitions, fixed before reading** (scratch `ext6b.py`, `item2.py`). Pool: batch 5's carries from 0:40 with 60 s or more left, **not from
home** (handed on, or from the ground). **The spot, by place only (fa54):** at the pickup second the picker is in his own main team, and the two
main teams are in one fight (a living player of each within 1,600). Nothing that follows the pickup is in it. Label: weapon character (R-344,
R-1064) against caster or monk. Results as batch 5. Held: alive each side, minute, tally band; + fight state; inside one match.

**Count.** Not from home: 1,970 weapon carries and 3,092 caster or monk. Picker in his main team: 1,286 and 1,892; main teams in one fight:
1,507 and 2,323; **both (the spot): 972 against 1,394 in 676 matches** (weapon 605 handed on, 367 from the ground; caster or monk 732 and 662).
824 of the 972 also pass batch 5's "fight in reach". Weapon pickers: Hammers 296, AoB Dervishes 248, Dervishes 153, Warriors 129, Rangers 43;
casters and monks: Mesmers 250, Mes/A 228, Ritualists 152, 8 Monks 118, Stand Mes 117. The picker stands about 1,000 from the nearest of their
main team at the middle (980 weapon, 1,025 caster).

| result | cells | + fight state (half) | inside one match | verdict |
|---|---|---|---|---|
| kills, 20 s | **-0.04 (-0.06 to -0.02; 0.02)** | -0.04 (0.04), holds | -0.04 (0.04), holds | **holds** |
| kills, 40 s | **-0.07 (-0.11 to -0.03; 0.04)** | -0.05 (0.06), leans | -0.09 (0.06), holds | **holds** |
| own deaths, 20 s | 0.00 | -0.02 | +0.04 (0.04), leans | no difference |
| own deaths, 40 s | +0.01 | -0.02 | +0.05 (0.07), leans | no difference |
| capped within 30 s | **+0.16 (+0.12 to +0.20; 0.05)** | +0.17 (0.06), holds | +0.19 (0.06), holds | **holds** |
| returned | -0.02 | -0.06 (0.05), holds | -0.03 (0.04), leans | no difference |

**Cases read (20).** The picker and his kind match in 20 of 20.
- **Weapon (10): a pickup inside a real fight in 3 of 10**, and none went badly: Crew v xxx at 3:23 (https://tolkano.com/match/1789162892365170),
  Crew's Dervish takes it from the 7 Monk, xxx lose a player at 3:24 and 3:45, Crew cap 3:41; MBP v TFS at 2:38
  (https://tolkano.com/match/1790460357605253), handed to the AoB Dervish with three of MBP in TFS's base, a kill at 2:39, cap 3:10; One v ohno at
  5:52 (https://tolkano.com/match/1789648094522826), eight against eight, handed on, capped 6:04, a kill at 6:15. **The other seven are a hand-on
  inside a running team** passing near the other main team (a monk or Ritualist to the Dervish on the way to the stand: xxx v ohno 11:15,
  https://tolkano.com/match/1788735197426407; Book v ohno 6:35; Dz v cope 1:12; Book v Dz 2:50), and one from the ground at the stand (BcS v hold
  14:51).
- **Caster or monk (10):** a fight in view in 2 (hook v Dz at 7:46, https://tolkano.com/match/1790629343503954: hook's Mesmer from the ground, Dz
  lose three by 8:25; cope v One at 5:17, cope's 8 Monk, One lose a Ranger at 5:34, cope cap 5:48); the rest are hand-ons and short pickups on
  the way (Men's 7 Monk 1:28 for 2 s; Crew's 7 Monk 12:57 for 7 s).

**Verdict: holds as measured (the same trade as batches 4 and 5), and his call is still not found by place.** A weapon character taking the flag
up near the other main team costs his team about 0.04 of a kill in 20 s and 0.07 in 40 s, and the flag is in inside 30 s 16 points more often,
three ways. The count is past 30 (972), but "in his main team, the main teams in one fight" mostly finds a planned hand-on inside a running team
within 1,600 of the other team (7 of 10 weapon cases); the three real fights read went well for the picker's team. Under fa54's rule this is
T3's last try: **filed as holds on plain runs near a fight; his call not isolated by a cut by place.**

## For the Reading lane (through the coordinator; no engine change made)
1. The record of decisions' split plays miss splits at these seconds: Men v hdm 9:11 (four and four a side, hdm's four in Men's base,
   https://tolkano.com/match/1794607992115468) and cope v One 6:00 (https://tolkano.com/match/1791143039113711).
2. A flag held for 1 to 10 s at home under pressure counts as a carry (a "pickup"), e.g. hdm's Prot 9:11 for 1 s, hook's Ranger 17:16 for 4 s:
   not a fault, but any reading of "their run" needs to tell a touch from a run (by place, at the pickup).

## Not done
- His turn with their pickup told by place (a touch at their home under pressure against a run leaving their base): the next fair cut, if Fable
  orders one.
- The fight state on every match (as before: half).
- Whether the scoreboard's flag lead counts our back-up at the stand.
