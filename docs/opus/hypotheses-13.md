# Hypotheses, restart batch 2 (13 December): TB finished, H10, H16

Opus Hypotheses lead (batch 2). The order is Fable Analysis 49's read 1, section 4: TB finished, then TA cut again, then
the ratio, then H10, then H16. TB, H10 and H16 were run here. TA's re-cut, the ratio (T2) and H31's count were not reached
and wait for the next lead.

## How every test here is run
- **Data.** Round 7's trial plays, which is today's main engine. Counted matches only. The tests-only games and the
  henchman games are left out. The fetched November and December games are not read. The scripts are outside the
  repository, in the notes folder's `hyp-r2/`.
- **Definitions.** Each was fixed in the script's header before any result was read.
- **The figure.** The difference held alike inside cells, each cell weighted by its smaller side. The 90% range comes
  from drawing whole matches again (200 draws).
- **The no-information run.** The label is shuffled inside the cells; the 95th percentile of the absolute figure is
  shown as "no-info".
- **Four verdicts only:** holds, leans, no difference, too few.
- **The fight, held alike.** Players alive on each side (8 / 7 / 6 or fewer) and the minute in fives.
- **The fight state, in a second run.** This is the deaths model's state in thirds, at H2's filed cut points (+0.02 and
  +0.16, enemy less own expected deaths in the next 10 s). It is read from the only cache of fight-state predictions on
  this PC: 5 December's training set, 554 matches, each predicted by a model that never saw it. So the fight state is held
  on about half the cases only, and every line says so.
- **Rules of this batch (Fable Analysis 49).**
  - No case is left out by anything that happened after the choice.
  - Cases are read before the hand-in. A verdict whose cases were not read says "cases not read" in its own line.
- **Links.** Cases carry gvg.report links and times. No case goes to Denning until the gvg.report-to-Tolkano table
  exists.

## TB. Who answers a split of two or three, and with how many (finished)
- **Reading.** tested.py reading 1, "the answer to a split", on round 7's groups, 90 s from the first answer. The record
  of decisions' own answer still rests on the old groups.
- **Count:** 1,122 first answers in 506 matches:

| answer | cases |
|---|---|
| as many or more | 539 |
| nobody | 188 |
| fewer than came, two or more | 177 |
| the 8 Monk alone | 114 |
| one other player alone | 104 |

  The fight state is read on 548 of these.
- **Kills at the main fight.** The splitting team's deaths in 90 s, less the split's own players.
- **Inside one match.** Cells are the match, the defending team and the split's size. Only a team that answered both
  ways in one match counts.

**Each answer against as many or more** (split size, players alive each side and the minute held):

| answer | main-fight kills | pit NPCs lost | NPCs lost | main-fight deaths |
|---|---|---|---|---|
| nobody | +0.28 (+0.13 to +0.49; no-info 0.18) holds | +0.70 (+0.57 to +0.90; 0.16) holds | +0.65 holds | -0.05, no difference |
| the 8 Monk alone | +0.52 (+0.25 to +0.82; 0.23) holds | +0.36 (+0.20 to +0.53; 0.15) holds | +0.49 holds | +0.01, no difference |
| one other alone | +0.04 (-0.18 to +0.25) no difference | +0.30 (+0.16 to +0.50; 0.17) holds | +0.25 (+0.07 to +0.47; 0.21) leans | +0.03, no difference |
| fewer, two or more | +0.19 (-0.01 to +0.38; 0.21) no difference | +0.26 (+0.16 to +0.37; 0.14) holds | +0.41 holds | +0.02, no difference |

**The same with the fight state also held** (cached matches only, about half):

| answer | main-fight kills | pit NPCs lost |
|---|---|---|
| nobody, 93 v 268 | +0.30 (-0.03 to +0.55; 0.33) no difference | +0.68 (+0.42 to +1.15; 0.23) holds |
| the 8 Monk alone, 64 v 268 | +0.39 (+0.05 to +0.85; 0.33) leans | +0.16 (-0.06 to +0.48; 0.26) no difference |
| one other alone, 45 v 268 | +0.07, no difference | -0.02, no difference |
| fewer, two or more, 78 v 268 | -0.07, no difference | +0.25 (+0.09 to +0.46; 0.15) holds |

**Inside one match** (the same team answering both ways):

| answer | main-fight kills | pit NPCs lost | main-fight deaths |
|---|---|---|---|
| nobody | +0.18 (-0.11 to +0.41; 0.37) no difference | +0.55 (+0.26 to +0.87; 0.38) holds | **+0.47 (+0.22 to +0.78; 0.31) holds** |
| the 8 Monk alone | -0.24, no difference | +0.35 (-0.04 to +0.85; 0.53) no difference | -0.47 (-0.92 to +0.02; 0.56) no difference |
| one other alone | -0.12, no difference | +0.13, no difference | +0.30, no difference |
| fewer, two or more | +0.05, no difference | +0.27 (+0.00 to +0.53; 0.29) leans | +0.12, no difference |

**The 8 Monk alone against one other player alone, directly** (H25's question), 114 against 104 cases in 161 matches:

| held | main-fight kills | pit NPCs lost | NPCs lost | main-fight deaths |
|---|---|---|---|---|
| numbers and minute | +0.53 (+0.13 to +0.84; no-info 0.47) leans | +0.13, no difference | +0.36 (+0.11 to +0.73; 0.30) leans | +0.03, no difference |
| + fight state (64 v 45) | +0.38 (-0.04 to +1.05; 0.52) no difference | +0.14, no difference | +0.29 (+0.05 to +0.77; 0.40) no difference | -0.09, no difference |
| split size only | +0.52 (+0.22 to +0.81; 0.40) leans | +0.11, no difference | +0.33 (+0.07 to +0.65; 0.31) leans | -0.16, no difference |

**Verdicts:**
- **Sending fewer than came loses pit NPCs. Holds** with the numbers and the minute held: nobody about two thirds of a
  pit NPC in 90 s, every other smaller answer about a quarter to a third. For nobody it also holds inside one match and
  with the fight state held. For the 8 Monk alone and for one other alone it is lost once the fight state is held, on
  half the matches.
- **What the main team gains in kills. Holds for nobody (+0.28) and for the 8 Monk alone (+0.52)** with the numbers and
  the minute held. It does not survive inside one match. With the fight state held, the 8 Monk alone keeps a lean and
  nobody does not. A team keeping seven at the main fight kills more there, but part of that is which teams choose it.
- **Nobody answering, inside one match, costs main-fight deaths: +0.47 (holds).** When the same team lets a split go, it
  also loses more players at the main fight. Selection is likely: a team lets a split go when its main fight is already
  going badly. Not his claim, and to be read with the cases.
- **The 8 Monk alone against one other player alone: leans to the 8 Monk.** About half a kill more at the main fight
  (+0.53) and a third of an NPC more lost. It is no difference once the fight state is held, on 109 cases. Not settled.
  This agrees with H25's "a trade".
- **Selection, said plainly.** Teams choose few when their main fight needs players. The main-fight result is held by
  players alive and the minute everywhere, and by the fight state on half.

**The cases.** Ten a side were read against the replays: who stood where at the arrival and 30, 60 and 90 s on, and
every death with its place. Script `readtb.py`, output `tb_read.txt`.
- **The record matches the replay** in all 50 on who answered and who died where.
- **Nine of the 50 are opening splits** (the answer's second at 0:06 to 0:32). Both teams are still at their own side
  then. One of them (`0f6a7e67`, 0:06, One against hdm) has the split's three still at their own backside when the answer
  is read. The split's arrival in the opening is early by its own definition. Worth a cut without the first 40 s.
- **Two "8 Monk alone" cases became a whole-team collapse within 30 to 60 s** (Fun 9:42 in `1cb73c20`; mddl 20:58 in
  `3fde4c49`). Their label is the first answer, as defined. The record's `collapse_60` holds the collapse.
- **The 8 Monk alone, as read:** the 8 Monk stays at the base or backside while the other seven push. In Apes against
  True at 8:20 (`6acf4b9e`), the seven killed two at the stand and the push. In Fun against Book at 11:00 (`0fa9dabf`),
  the seven killed the split's two. This is the GvG reading of the +0.5 main-fight kills.
- **Nobody, as read:** the main team was pushing the other base or fighting at the stand while the two damage dealers
  took pit NPCs. For example, Team against BcS at 6:18 (`7969ece1`): two pit NPCs lost, no deaths.

## H10. Two of their damage dealers dead: stay about 45 s, then run on a damage dealer
- **Can the record of decisions find the moment? Partly.**
  - The spot is H1's spot (`facts.h1_spot`: the first second two or more of their damage dealers are dead at once).
  - The run is the record of decisions' flag run (pickup and runner).
  - The stay is not a decision kind. It is told by the pickup's second.
- **Pool:** our flag at the spawn, 150 s or more left.
- **The three choices:**
  - **A:** a damage dealer picks the flag up inside 30 s.
  - **B:** nobody picks it up inside 30 s, then a damage dealer does 30 to 75 s after the spot (his line).
  - **C:** nobody picks it up inside 75 s.
- **A damage dealer** (R-1036): the record's runner kind is a weapon character, or a caster with no "Rit" in the role.
- **Results,** all from the spot: kills and own deaths in 90 and 150 s; our caps and theirs in 150 s.
- **Held:** their damage dealers dead (2, or 3 and more), own alive, theirs alive (6+, 5, 4 or fewer, as in H1), the
  minute; then the fight state as well.
- **Count:** 2,503 spots.
  - Left out at the spot itself: 1,029 with the flag not at the spawn, 763 with under 150 s left.
  - A 105, B 53, C 404, in 372 matches.
  - Kept apart: 69 where a non-damage-dealer took it at 30 to 75 s, and 80 others (the 8 Monk 48).

| comparison | kills 90 s | kills 150 s | own deaths 90 s | our caps 150 s | their caps 150 s | caps net 150 s |
|---|---|---|---|---|---|---|
| B against A (53 v 105) | -0.09, no difference | -0.22, no difference | +0.12, no difference | -0.06, no difference | +0.19 (-0.02 to +0.44; 0.27) no difference | **-0.25 (-0.42 to -0.01; 0.21) leans** |
| B against A, fight state (21 v 57) | +0.21 | -0.37 | +0.07 | -0.10 | +0.39 | -0.49 (-0.99 to -0.13; 0.38) leans |
| B against C (53 v 404) | -0.93 (-1.41 to -0.57; 0.47) holds | -1.75 holds | +0.07 | +0.88 holds | +0.67 holds | +0.21 (+0.07 to +0.34; 0.12) holds |
| C against A (404 v 105) | +0.80 (+0.54 to +1.15; 0.41) holds | +1.47 holds | +0.02 | -0.92 holds | -0.47 holds | -0.45 (-0.56 to -0.35; 0.10) holds |

**Verdicts (cases not read):**
- **His line, B against A: no difference in kills or deaths, and leans worse on flags.** Staying about 45 s and then
  running on a damage dealer kills no more than running on a damage dealer at once. It ends about a quarter of a cap
  behind in 2.5 minutes, because their caps rise. B has 53 cases, the fewest of any choice here.
- **Against staying the whole 75 s (C), B gives up about a kill in 90 s for nine tenths of a cap,** a quarter of a cap
  net. C against A repeats H1: staying kills about 0.8 more in 90 s, and gives about half a cap net.
- **Not read:** his two further cuts, our own monks' energy (the energy pool is stored, not extracted here) and their
  ready res.

## H16. A snare on our side stops their flags
- **Can the record of decisions find the moment? Partly.**
  - Their flag runs are decisions.
  - A snare carried is not a field on the run. It is read from the bars, the way buildfeat reads it.
  - A snare at a push on their runner is in the execution record (`snare_chances`, unit push), not in the record of
    decisions.
- **His word "a snare on our side" has two readings here. Both were run.**

**(a) Carried.**
- **Pool:** their flag runs (captured or returned) not inside the last 90 s.
- **Our team carries a snare** when any bar of ours holds one (buildfeat's FEATURES snares, on data/matches' bars, split
  skills translated).
- **Held:** their runner's kind, own alive, theirs alive, the minute. This is across matches: the snare is part of a
  build.
- **Count:** 9,827 runs against teams carrying a snare, 365 against teams carrying none, in 990 matches. 4,225 of 4,468
  teams carry a snare.

| cut | their run captured, snare against none |
|---|---|
| all | -4.1 points (-6.8 to -0.9; no-info 3.7) leans |
| + fight state | -4.0 (-11.3 to +4.6) no difference |
| our flag lead at their pickup: behind or level | +0.3, no difference |
| up under 1 | -5.6 (-11.2 to -0.7; 7.6) leans |
| up 1 or more | **-14.5 (-21.0 to -7.3; 10.2) holds** |

**(b) At a push on their runner.**
- **The spot:** every push on their runner where one of ours had a snare ready, in reach and free (execution's snare
  chances).
- **The choice:** a snare used by any holder, against none used. Pushes where a snare was used and did not land stay on
  the used side.
- **No push is left out.** One with no flag outcome counts as not returned.
- **Held:** own alive, theirs alive, the minute.
- **Count:** 943 used against 184 unused, in 464 matches.

| cut | their flag returned | their runner died on the push |
|---|---|---|
| numbers and minute | +3.8 points (-0.7 to +9.2; 5.7) no difference | +6.3 (+3.7 to +9.6; 4.5) holds |
| + fight state (467 v 95) | +2.2, no difference | +4.2 (-0.3 to +8.9; 5.8) no difference |
| inside one match | +1.0, no difference | +1.7, no difference |

**Verdicts (cases not read):**
- **Carried: leans.** Their flag gets in about 4 points less often against a team carrying a snare. Nearly every team
  carries one, so the comparison is with 365 runs against the few builds with none.
- **His second line in its direct form:** the gap is nothing when we are behind or level, and 14.5 points when we are up
  a flag or more (holds; only 62 runs against no snare there). Read plainly, a snare's flag-stopping shows where it
  matters to stop their flag. This is a direct result, not a win figure (R-1055). Whether it means "being up matters
  less" is a GvG word for Fable.
- **Used at a push: no difference on the flag.** It holds that their runner dies more often (+6 points) with the
  numbers and the minute held. That is lost with the fight state held and inside one match.

## Not done in this batch, with the reason
- **TA cut again** (Fable Analysis 49's item 2), **the ratio on today's fights** (T2, item 3) and **H31's "could run"
  count** (item 6): not reached. Next lead.
- **The cases of H10 and H16:** listed in `cases2.json` and `h16b_read.json`, not read.
- **The fight state on every match:** only 554 matches have cached predictions. Building the rest is a fightstate
  build over every trained match. Settle it with the coordinator, not in a chat.
