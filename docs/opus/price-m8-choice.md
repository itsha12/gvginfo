# The choice check: did the teams choose freely? — results

Opus Builder (job 3), 4 December 2026. Specification: Fable Analysis, `docs/fable/price-m7-read.md` section 4. The reading of "open" is
Fable Analysis 3's (4 December), built on R-1014 as set right on main (bb730fc3). Results, then which pairs survive. Where a verdict is
mentioned it is a reading, not advice: no held-out test has shown a gain for it.

**In short.**
- **Their boost 30 s away survives, and grows.**
  - Among the teams that sent no flag although a run was open, the slope is 1.47 (0.99 to 1.87), and 1.49 (0.95 to 1.94) held level for
    strength and the chance at the call.
  - It holds with 5 s less or more allowed for the run: 1.40 and 1.35.
- **Stay and kill against a backup flag does not survive held level.** Among the teams that stayed while a run was open, it is 1.67 (1.06
  to 2.37) plain, but 0.50 (-0.14 to 1.16) held level.
- **Stay and kill against a push for NPCs** has no definition of "open" (R-1014 defines a run). It is reported as held level for strength
  and the chance at the call: 0.61 (0.08 to 1.11).
- By R-1013 neither numbers pair can reach a report line whatever it shows: the check only marks findings 2 and 3.

**What was run.**
- The same decision records as job 3 (batch 18, Train batch 47206431538; the pairs as `docs/opus/price-m7-verdicts.md` reads them, a pair
  read only with 30 matches or more on each side).
- "Open" is read from each match's replay through the engine as it stands on main: `GameState` and `Moments`, flag lives and carries,
  alive, positions every second, the stand's holder. That is 960 matches, read in 72 s, with no match failing.
- Nothing after the call's second is read anywhere:
  - not the main team (it looks ahead);
  - not the scoreboard's carry speeds (measured over the whole match);
  - not a carry begun in the 5 s before the call (a pickup is known to be a carry only 5 s after it, `SERIOUS_CARRY_S`); a player holding
    the flag at the call is read anyway.
- Scripts outside the repository: backup co-ordinator 2's notes folder, `price-m7-scripts/` (`open_read.py`, `m8.py`, `m8b.py`, outputs
  `m8.txt`, `m8b.txt`).
- Ranges are 90%, from drawing whole matches again (1,000 draws). A group under 30 matches on a side is "too few".

## 1. The two groups, on what was known before the call

The 60 s change is read from the held-out series at the call's second less 60 s (for the numbers pairs, where 60 s before falls inside
the match: 1,386, 372 and 150 decisions); it agrees with the numbers cases' own record in every case. The boost plays keep no record of it.

| pair | measure | call A | call B | A less B (90% range) |
|---|---|---|---|---|
| their boost: run a flag (A, 1432 decisions, 587 matches) v send no flag (B, 1025, 541) | chance at the call (%) | 36.4 | 19.6 | +16.8 (+14.4 to +19.3) |
| | its change over the 60 s before (points) | +0.2 | -2.0 | +2.2 (+1.4 to +2.8) |
| | strength gap | -77 | -190 | +113 (+86 to +140) |
| | flag lead (flags) | -0.69 | -1.03 | +0.34 (+0.30 to +0.37) |
| numbers: stay and kill (A, 1549, 727) v push into their base for NPCs (B, 388, 311) | chance at the call (%) | 72.4 | 85.7 | -13.3 (-15.7 to -11.0) |
| | its change over the 60 s before | +3.1 | +5.2 | -2.1 (-3.0 to -1.2) |
| | strength gap | +160 | +277 | -117 (-152 to -80) |
| | flag lead | +0.35 | +0.58 | -0.24 (-0.30 to -0.17) |
| numbers: stay and kill (A, 1549, 727) v run a flag for a backup (B, 167, 145) | chance at the call (%) | 72.4 | 61.4 | +11.0 (+6.8 to +15.3) |
| | its change over the 60 s before | +3.1 | +4.3 | -1.2 (-2.7 to +0.1) |
| | strength gap | +160 | +114 | +46 (-8 to +98) |
| | flag lead | +0.35 | -0.26 | +0.60 (+0.50 to +0.71) |

The choice is a sign of the spot in all three pairs:
- Teams that sent no flag before their boost were further behind, weaker and falling.
- Teams that pushed for NPCs were further ahead and stronger than those that stayed to kill.
- Teams that ran a backup flag were behind on flags.

## 2. The test again inside like groups (no "open" yet)

Each group is given its own level and trend (the slope of job 3 with the pair's terms read inside each group).

| pair | as in job 3 | strength thirds | chance bands (under 25, 25 to 50, 50 to 75, 75 or more) | both |
|---|---|---|---|---|
| their boost | 0.95 (0.53 to 1.37) | 0.92 (0.51 to 1.34) | 0.87 (0.46 to 1.28) | 0.87 (0.51 to 1.29) |
| stay and kill v push for NPCs | 1.14 (0.68 to 1.62) | 1.12 (0.66 to 1.59) | 0.58 (0.05 to 1.09) | 0.61 (0.08 to 1.11) |
| stay and kill v a backup flag | 2.07 (1.46 to 2.74) | 1.87 (1.21 to 2.55) | 0.74 (0.10 to 1.40) | 0.70 (0.11 to 1.36) |

- The chance at the call carries the numbers pairs' slopes; the strength gap barely moves them. Their boost hardly moves under either.
- Group by group, every group of 30 matches a side or more is listed in `m8.txt`. Among teams at 75% or more:
  - stay and kill v push: 0.93 (0.54 to 1.30);
  - stay and kill v a backup flag: 1.22 (0.11 to 2.24).

  The groups below 50% are mostly too few on the push and backup side.

## 3. "Open" (R-1014, read as Fable Analysis 3 set it)

**How it is read**, at the call's second:
- **Candidates:** the players of the team with a flag carry begun (and known to be a carry) before the call, the pre-game flag included.
- **The runner:** the candidate with the most such carries, a tie going to the latest carry.
- **Someone to run:** the runner alive, or another candidate alive and not in the fight. "Not in the fight" means no living enemy within
  `FIGHT_LINK` (1,600) at the call or in the 5 s before it. For the runner it is recorded, not tested.
- **The flag:** at its spawn (no flag life running), in a living team mate's hands, or lying in the field. Where a living player holds it,
  he is the one who runs, and tests 1 and 4 are read on him.
- **The run fits:**
  - The run is his walk to the spawn (none if he holds the flag), at the run speed scaled by his pace, plus the walked carry to the stand at
    his carry speed. The walk to the stand starts from where he stands if he holds the flag.
  - His carry speed is measured as the hall's usual is: pickup at the spawn to arriving within `STAND_R` of the stand, on two or more of his
    carries before the call. Otherwise the hall's usual (`flag_arrival.json`, as it is) is used.
  - The shortest run among those who pass counts.
  - It fits if it is no longer than the seconds left to their boost at the call. These are read from the replay (the stand's holder and
    its boost clock) for all 1,025 "send no flag" decisions; the 30 s fallback was never used. The median was 30.5 s, the range 30.0 to
    30.9 s.
  - The pace was his own for 258 decisions and the hall's for 650; 117 stopped at an earlier test.
- **Numbers, stay and kill v a backup flag:** tests 1 to 3, no time test, read on the teams that stayed. Staying was open to every team
  that ran.
- **Numbers, stay and kill v push for NPCs:** no filter.

**Their boost: the teams that sent no flag** (1,025 decisions, 541 matches):

| | decisions | matches | chance at the call |
|---|---|---|---|
| open | 186 | 139 | 16.0% |
| not open: too far | 434 | 274 | 21.5% |
| not open: no flag at home (lying in the field) | 288 | 202 | 24.1% |
| not open: nobody out of the fight (runner dead, the other candidates alive but fighting) | 83 | 78 | 7.7% |
| not open: runner dead (no candidate alive) | 29 | 29 | 6.2% |
| not open: no carry yet | 5 | 3 | 2.1% |
| not open, all | 839 | 473 | 20.4% |
| (teams that ran a flag) | 1432 | 587 | 36.4% |

- Four in five teams that sent no flag could not have run, mostly because the run was too long for the 30 s left. In a typical hall the
  walk from the stand to the spawn and the carry back take far longer than 30 s. Most of these teams run from the flag in hand or from
  near the spawn, or not at all.
- **Against the expectation:** Fable expected the teams that could not run to carry most of the gap in the chance at the call (19.6%
  against 36.4%). They do not. The open teams stand lower, at 16.0%, than the teams that could not run, at 20.4%. Choosing to concede
  the boost while a run was open is itself the mark of a team well behind.

**Their boost: the slope among teams for whom the other call was open** (all teams that ran, and the open "send no flag" teams):

| allowed for the run | "send no flag" decisions (matches) | plain | held level for strength and the chance at the call |
|---|---|---|---|
| the seconds left to their boost | 186 (139) | **1.47 (0.99 to 1.87)** | **1.49 (0.95 to 1.94)** |
| 5 s less | 104 (83) | **1.40 (0.92 to 1.80)** | **1.44 (0.89 to 1.89)** |
| 5 s more | 283 (207) | **1.35 (0.84 to 1.83)** | **1.33 (0.79 to 1.85)** |
| (the not open only, against the same teams that ran) | 839 (473) | 0.83 (0.36 to 1.31) | |

The result does not turn on the 30 s line.

**Their boost: split by whether the runner was in the fight** (open teams only; decides nothing now, for the snared or pressed runner's
question to Denning):

| runner at the call | decisions | matches, ran / sent none | plain | held level |
|---|---|---|---|---|
| in the fight | 1115 | 476 / 110 | 1.44 (0.94 to 1.87) | 1.44 (0.89 to 1.93) |
| out of the fight | 453 | 291 / 32 | 1.75 (0.25 to 2.75) | 1.52 (0.18 to 2.50) |

**Numbers, stay and kill v a backup flag: the teams that stayed** (1,549 decisions, 727 matches):

| | decisions | matches | chance at the call |
|---|---|---|---|
| open | 1221 | 625 | 70.5% |
| not open: no flag at home | 322 | 227 | 79.8% |
| not open: no carry yet | 3 | 3 | 61.8% |
| not open: nobody out of the fight | 2 | 2 | 47.0% |
| not open: runner dead | 1 | 1 | 27.4% |
| (teams that ran a backup flag) | 167 | 145 | 61.4% |

| among open | decisions | plain | held level for strength and the chance at the call |
|---|---|---|---|
| stayed (open) 1221 (625 matches) and ran a backup 167 (145 matches) | 1388 | 1.67 (1.06 to 2.37) | 0.50 (-0.14 to 1.16) |
| (the not open only, 328 on 233 matches, against the same teams that ran) | | 0.67 (-0.32 to 1.80) | |

**Numbers, stay and kill v push into their base for NPCs** (1,937 decisions; no filter): plain 1.14 (0.68 to 1.62); held level for
strength and the chance at the call, open not defined: 0.61 (0.08 to 1.11).

## 4. Which pairs survive

A pair survives if its slope among teams for whom the other call was open is clear of nought.

| pair | among open, plain | among open, held level | survives |
|---|---|---|---|
| their boost 30 s away: run a flag v send no flag | 1.47 (0.99 to 1.87) | 1.49 (0.95 to 1.94) | **yes**, plain and held level, with 5 s less or more allowed |
| numbers: stay and kill v run a flag for a backup | 1.67 (1.06 to 2.37) | 0.50 (-0.14 to 1.16) | **no once held level**: it passes the plain test only, on the teams' different chances (72% against 61%) |
| numbers: stay and kill v push into their base for NPCs | open not defined | 0.61 (0.08 to 1.11), held level only | marked only: open not defined; by R-1013 it reaches no line |

- **Against the expectation:**
  - Their boost keeps 0.6 or more, clear, as expected; it rises to about 1.4 to 1.5.
  - Stay and kill against a backup flag falls below 0.70 held level (0.50) and is no longer clear, as Fable thought it might.
- Their boost's slope above 1 means the open teams that sent no flag did even worse than the like spots said. That is about 1.5 points for
  every point said. A team that concedes a boost it could have denied loses more than the usual for that call.

## 5. "No runner yet" after our own cap (finding 6), tests 1 to 3

Read at the call (our cap plus 15 s). There is no time test, since there is no boost to beat. The ruler gap at 30 s is on the win model.

| call | open / not open | decisions | matches | gap at 30 s |
|---|---|---|---|---|
| no runner yet | open | 742 | 392 | **-3.3 (-5.6 to -1.0)** |
| no runner yet | not open | 18 | 18 | too few |
| a runner sent | open | 606 | 262 | +0.2 (-1.7 to +2.0) |
| a runner sent | not open | 10 | 8 | too few |

Almost every team with no runner yet could have run by tests 1 to 3: 742 of 760. The lean stays among them, at -3.3. So finding 6 is not
teams that could not run, as far as the runner, the flag and the fight tell it. What remains unread is whether the run would have been in
time for anything; that has no deadline here.

## Test moments

The time is the call's second.
- Open, sent no flag:
  - hdm v One, One at 10:34 (https://gvg.report/report/0121638f-833a-5966-a282-d3a89894da44#map). Runner AoB Derv, in the fight; flag at
    home; run 31 s against 31 s left; One lost.
  - Book v Apes, Apes at 11:58 (https://gvg.report/report/0408be72-d8e9-570b-a194-6690f709c11a#map). The flag was in Monk 5 (WoC)'s hands
    (in the fight); run 16 s against 30 s left; Apes lost.
- Not open, too far:
  - One v DMG, One at 15:38 (https://gvg.report/report/00331085-84e0-5a8b-ac23-4077dac58c02#map). Runner Monk 4 (WoC), in the fight; flag at
    home; run 73 s against 30 s; One lost.
  - One v True, One at 5:03 (https://gvg.report/report/00410f95-20a4-5dfe-a0f4-76e9df4b138f#map). Runner Dervish, in the fight; flag at
    home; run 42 s against 30 s; One lost.

## What I did not check

- Whether a flag reported "lying" can be one the team set down on purpose near its own spawn. It is read as not at home, as R-1014 says.
- Pathing: the walked distance is the hall's walk from the player's snapped position. A player standing where the walk is not defined has no
  run: 0 decisions in the boost pair stopped there (the "no run read" reason never occurred).
- The no-information check of job 3 was not run again on the open subset. The slope is the same build as job 3's on fewer decisions, so a
  slope above 1 is read as the open teams' result, not checked against a null here. Its size rests on 139 matches on the open "send no
  flag" side, and its range runs from about 1 to 1.9.

## 6. Fable's two checks on the open boost teams (`docs/fable/price-m8-read.md`, section 2)

The same records and build as section 3. The groups are the 1,432 decisions to run a flag (587 matches) and the 186 decisions to send no
flag although a run was open (139 matches). Script `m8c.py`, output `m8c.txt`, in the same notes folder as the other scripts.

**a. The no-information check on the open subset.**
- Each decision's "said" was replaced by the size of another decision's, with a random sign, 500 times.
- Plain: the real slope is 1.47; with no information it is -0.01 (5% to 95%: -0.18 to +0.17).
- Held level: the real slope is 1.49; with no information it is +0.01 (-0.17 to +0.17).
- No draw reached the real slope. The build is sound on this subset: the uneven sides do not make the slope.

**b. The ruler for the two groups** (won less the price, points; 90% ranges):

| | read at the call's second (won less the chance at the call) | read at the report's window (won less the price at the window's end) |
|---|---|---|
| sent no flag with a run open (186 decisions, 139 matches) | **-7.9 (-10.8 to -5.1)** | -5.8 (-8.5 to -3.1) |
| ran a flag (1,432, 587) | -0.3 (-2.5 to +1.9) | -0.4 (-2.7 to +1.6) |
| ran less sent none | +7.6 (+4.4 to +11.0) | +5.4 (+2.2 to +8.7) |

- At the call's second the call has cost nothing yet. Even so, the teams that conceded with a run open won about 8 points less than their
  chance said, clear of nought and well past 3 points.
- **By Fable's rule this is the teams, not the call.** They were worse off than the price could see, and the pair does not name a better
  call. Their boost stays a finding.
- The teams that ran won what they were priced at.
- Between the call and the window the price fell by 2.1 points on average for the teams that sent no flag (+0.2 for those that ran). The
  window gap is smaller only because the price had caught up with part of that trouble.

**The 186 split by the flag:**

| flag at the call | sent no flag: decisions (matches) | chance at the call | ruler at the call's second | slope against the teams that ran: plain / held level |
|---|---|---|---|---|
| at home | 107 (73) | 15.1% | -5.8 (-9.3 to -2.2) | +0.19 (-0.58 to +0.89) / +0.13 (-0.66 to +0.90) |
| in a player's hands | 79 (73) | 17.1% | -10.8 (-14.9 to -6.6) | +1.96 (+1.49 to +2.40) / +2.08 (+1.58 to +2.57) |

- The slope lies entirely with the teams whose flag was already in a player's hands and who did not bring it in. Whether the holder himself
  was in the fight was not read: the reading records "in the fight" for the team's runner only.
- Those teams were also the ones furthest below their price at the call's second, by about 11 points.
- Where the flag was at home, not running shows no slope at all.
- This fits Fable's picture of a flag carrier caught in the fight: a team in trouble the price does not see, not a team that chose badly.
  The holder's own fight state is still to be read.

## 7. What the boost would give the boosting team (`docs/fable/price-answers-read.md`, Part 3)

Denning judged two moments by how much the boost would give the boosting team (all eight at the full +10%, or carrying death penalty), and by
the numbers at the main fight. This section reads both at the call's second, nothing after. The decisions are the same 2,457 as section 3
(1,432 ran a flag, 1,025 sent none) on 762 matches; no match failed. Scripts `morale_read.py`, `morale_chk.py`, `morale_chk2.py`, `m8d.py`,
output `m8d.txt`, in the notes folder.

**Does the engine read a player's morale at a second? Yes.**
- `GameState.morale(player, t)` is the replay's own morale record: each change of a player's maximum health in percent, -60 to +10, the last
  one at or before t.
- `Moments.boost_worth` turns that into what the next boost would add.
- The boosting team is the team whose boost it is, the other team. The stand's holder at the call is that team in 2,447 of the 2,457.

**The check against the raw record (R-707).** Drops in the morale record were set against gvg.report's deaths per team per match (1,524 team
matches).
- The record never shows more drops than deaths.
- They are equal in 1,070 team matches and fewer in 454. In all, 12,692 drops against 13,640 deaths: 93%.
- On 60 matches, the replay's deaths with no drop in the record within 3 s:
  - 17 came at -60 already, where no drop is possible;
  - 52 fell in the match's last 5 s;
  - 198 of about 1,240 had no reason found. The observer's morale record misses some deaths.
- So the record can understate death penalty. It cannot make a team look as though it carries penalty when it does not.
- A strict check was run: a team counts as at the full +10 only if none of its players died after his last morale record and before the
  call. It moved no decision. None of the 501 decisions read at the full +10 had such a death, so that group is sound. "With room" may hold
  teams with more room than the record shows.

**1. What the boost would give at the call** (the boosting team's eight):

| | decisions | all eight at +10 | players below +10, mean | mean morale | what the boost adds over the eight (points) |
|---|---|---|---|---|---|
| all | 2,457 | 20.4% | 4.72 | +2.2 | 46.2 |
| ran a flag | 1,432 | 13.5% | 5.50 | +0.6 | 54.3 |
| sent none | 1,025 | 30.0% | 3.64 | +4.3 | 34.9 |

- Players below +10 across all 2,457: 0 below in 501 decisions; 1 to 7 below in 720; all eight below in 1,236.
- Teams sent none more often when the boost would give the other team little. Teams that sent none faced a boosting team already at the full
  +10 in 30% of decisions; teams that ran, in 13.5%.

**2 and 3. The slope, the ruler and the price's fall, by group** (90% ranges; "too few" under 30 matches on a side).
- The ruler is won less the price: at the call, less the chance at the call; at the window's end, less the price there.
- The price's fall is the window's price less the call's.

| scope, boosting team | ran / sent none: decisions (matches) | slope plain / held level | ruler at the call: ran / sent none | ruler at the window's end: ran / sent none | price over the window, sent none |
|---|---|---|---|---|---|
| all teams, at the full +10 | 194 (133) / 307 (189) | -0.24 (-1.12 to +0.73) / +0.08 | -0.2 / -1.1 (-4.1 to +1.9) | +0.1 / -1.2 (-3.9 to +1.6) | +0.1 (-0.6 to +0.8) |
| all teams, with room | 1,238 (563) / 718 (469) | +1.05 (+0.62 to +1.48) / +0.99 (+0.61 to +1.43) | -0.3 / -2.7 (-5.0 to -0.0) | -0.5 / -0.6 (-2.9 to +1.9) | -2.1 (-2.7 to -1.4) |
| run open, at the full +10 | 194 (133) / 50 (40) | -0.05 (-0.94 to +0.83) / +0.48 (-0.43 to +1.69) | -0.2 / -6.0 (-8.6 to -3.7) | +0.1 / -5.7 (-8.1 to -3.7) | -0.3 (-1.0 to +0.4) |
| run open, with room | 1,238 (563) / 136 (115) | +1.59 (+1.08 to +2.03) / +1.59 (+1.04 to +2.06) | -0.3 / -8.6 (-12.3 to -4.8) | -0.5 / -5.9 (-9.4 to -2.3) | -2.7 (-3.7 to -1.7) |
| run open, flag home, at the full +10 | 194 (133) / 36 (28) | too few | | | |
| run open, flag home, with room | 1,238 (563) / 71 (55) | +0.32 (-0.61 to +1.17) / +0.25 (-0.64 to +1.06) | -0.3 / -6.2 (-11.3 to -1.1) | -0.5 / -5.6 (-10.7 to -0.7) | -0.6 (-1.5 to +0.4) |
| run open, flag in hand, at the full +10 | 194 (133) / 14 (14) | too few | | | |
| run open, flag in hand, with room | 1,238 (563) / 65 (62) | +2.05 (+1.56 to +2.54) / +2.12 (+1.58 to +2.63) | -0.3 / -11.3 (-16.1 to -6.2) | -0.5 / -6.2 (-10.7 to -1.2) | -5.0 (-6.5 to -3.6) |

The ranges of the "ran" rulers are in `m8d.txt`. They are -5.6 to +5.7 at the full +10 and -2.6 to +1.8 with room. The strict grouping gives the same table.

What it says, in the game's terms:
- **All teams.** Where the boosting team was already at the full +10, running or not made no difference (slope about nought). Neither side
  won more or less than priced. Where the boost would give them something, the slope is about 1.
  - The price falls 2.1 points over the window for the teams that sent none with room. With the full +10 it does not fall at all.
  - By the window's end, the teams that sent none with room win what they were priced at (-0.6).
  - So the price sees what a boost is worth, as Denning reads the game, and the ruler gap is no different once the boost has landed. This
    is the first of Fable's two outcomes.
- **The 186 with a run open.** The teams that sent none stood below their price at the call in both groups:
  - -6.0 where the boost would give nothing, and the price does not fall over the window there;
  - -8.6 with room, where the price falls 2.7.

  The trouble the price does not see (section 6) is there whatever the boost was worth.
- **By the flag.** With room and the flag at home, the slope is +0.3, not clear. With room and the flag in a player's hands, it is +2.1, the
  ruler at the call is -11.3, and the price falls 5.0 points over the window. Both flag groups at the full +10 are too few.
- Nothing here names a better call. Each group is decided at the call's second.

**4. The numbers at the main fight at the call, the 79 flag holders** (sent none, run open, flag in a player's hands; 73 matches):
- The main fight is read now-only: the largest group of living players of both teams linked within `FIGHT_LINK`. The engine's main team
  looks ahead, so it is not used.
- At the main fight, on average: the holder's team 5.15, the boosting team 5.54. Alive: 7.49 against 7.95.
- The holder's team was down at the main fight in 22 decisions, level in 43 and up in 14. In 9 there was no group holding both teams.
- The commonest numbers: 8 v 8 (16), 5 v 5 (5), 6 v 6, 8 v 7, 7 v 7, 4 v 4 and 7 v 8 (4 each).
- The holder himself was in the main fight in 52 of the 79, and within `FIGHT_LINK` of a living enemy in 49.
- Beside them, the teams that ran with the flag in hand (1,135 decisions, 530 matches) were down at the main fight as often (28%). Their
  holder was in the main fight in 61%, against 66% for the 79.
- So the 79 were not commonly outnumbered at the main fight, and their holders were in the fight about as often as those who ran. What sets
  them apart is not visible in the numbers at the call.
