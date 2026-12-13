# Hypotheses, restart batch 3 (13 December 2026)

Opus Hypotheses lead (batch 3). The order is Fable Analysis 49's read 1, section 4, as left by batch 2: read the cases of H10
and H16, then TA cut again, then the ratio (T2) on today's record, then H31's count. All four were run. Nothing here is
an engine reading. Fable reads this batch before anything changes the engine (R-1039).

## How every test here is run
- **Data.** Round 7's trial plays, which is today's main engine. Counted matches only. The tests-only games and the
  henchman games are left out. The 111 fetched November and December games are not read. The scripts are outside the
  repository, in the notes folder's `hyp-r3/`.
- **The figure** is batch 2's: the difference held alike inside cells, each cell weighted by its smaller side. The 90%
  range comes from drawing whole matches again, 200 times. "No-info" is the 95th percentile of the absolute figure with
  the label shuffled inside the cells.
- **Four verdicts only:** holds, leans, no difference, too few.
- **Fight state** (the deaths model's thirds) is read only on the 554 matches with cached predictions, as in batch 2.
  Every line that holds it says so.
- **Two rules (Fable Analysis 49).** No case is left out by anything that happened after the choice. Cases are read
  before the hand-in.
- **Links.** Every case read carries its Tolkano link from `data/tolkano_ids.json`. Tolkano's clock is ours.

## 1. The cases of H10 and H16, read
Batch 2 ran H10 and H16 without reading them. Seventy cases have now been read against the replays.

### H10 (two of their damage dealers dead; 30 cases: 10 each of A, B and C)
- **The record matches the replay in all 30.** The first pickup of our flag is on the second the record gives:
  - A: a damage dealer +3 to +26 s;
  - B: a damage dealer +31 to +72 s;
  - C: nobody before +81 s, or nobody at all.
- **What "staying" was, as read.** In C (nobody runs inside 75 s), the whole team went into their base in 7 of 10. In B
  it did so in 4 of 10, then ran when the push ended. In A it did so in 2 of 10, with 2 more sending four in while the
  runner went.
  - So C against A mostly compares **a base push by all eight** with a run.
  - C's kills come from that push: 21 kills in 90 s across C's 10 cases, against 17 across B's and 10 across A's.
    Examples: One against DUM at 5:29 (`2afda98e`), five kills inside their base, no cap; HH against TFS at 1:45
    (`4e85c33c`), five kills.
- **The spot is often inside a wipe.** In 6 of 30 cases more than two of theirs were dead at the spot, monks among
  them. In two cases (hdm against One at 11:43; HH against TFS at 1:45) six were dead. The cells hold their players
  alive, so this is held, but "two damage dealers dead" is often more than that.
- **Six of 30 spots are in the first 2:30.**

### H16 (a): a snare carried (20 cases: 10 against teams carrying one, 10 against teams carrying none)
- **The record matches the replay on who ran and how the run ended**, apart from the six opening runs. Those are four
  against teams with no snare and two against teams with one. Each of these runs is picked up before 0:00 (the
  record's pickup is 37 to 54 s before 0:00), so no player of the other team is near. These runs cannot test a snare.
- **No Crippled condition was put on the runner in any of the 20.**
  - In 12 of the 14 runs after the opening, nobody of ours came within 1,250 of the runner (the reader's "near" mark;
    in GvG terms about the reach of a normal spell) at any 5 s check.
  - The two that met any were Team's Mes/A against hook at 19:28 (`90810e04`) and hdm's Mes/A against Apes at 2:33
    (`c303cc03`). In both, one to four of ours were near; no snare.
- **So "carrying a snare" is a build difference, not snares on runners.** The -4 points on their runs captured
  (batch 2) is not seen as snares on the run in any case read.

### H16 (b): a snare used at a push on their runner (20 cases: 10 used, 10 ready and unused)
- **The record matches the replay on the push, the runner and the skills.**
- **Crippled was seen on the runner in 6 of the 10 "used"** (Harrier's Grasp, Signet of Pious Restraint, Pin Down,
  Crippling Anguish).
  - Three of the other four used water or ice snares (Freezing Gust, Ice Prison, Shard Storm). These slow but are not
    Crippled; the stored `landed` count says they landed.
  - The fourth, team against hook at 2:52 (`cb4a420d`), is one Pin Down with `landed` 0.
- **In 2 of the 10 "unused" the runner was Crippled anyway**, from another source: True's Dervish against Crew at 16:31
  (`394418d7`); BcS's AoB Derv against hold at 8:54 (`78f14e00`).
- **A reading fault: in 3 of the 20 pushes the pushed player held no flag over the push.**
  - BcS's Monk 5 against Team at 7:00 (`8240a0a7`); hook's Ritualist against Crew at 18:20 (`fae27012`); chic's 8 Monk
    against MBP at 13:26 (`c778418a`). In each the record's flag outcome is blank.
  - batch 2's re-cut counted these as "not returned", by Fable Analysis 49's rule.
  - They are not pushes on a runner. The push on a flagger names a player who had already capped or dropped. This is
    for the Reading lane to check in `execution.snare_chances`, not something to answer with a new cut-off (R-465).
- **"Ready and unused" is mostly one skill.** Six of the 10 are a Ranger's Pin Down and two are Caltrops.

**H10 and H16 verdicts after reading.** The filed verdicts stand as figures. What the reading adds:
- H10's "staying" is mostly a base push.
- H16 (a) is a build comparison with no snare seen on a runner.
- H16 (b) includes pushes on players with no flag (3 of 20).

## 2. TA: the wait after our cap against running again, cut again on Fable Analysis 49's terms
- **Pool:** every "after our cap" decision in the record, with R-1014 passing at the cap and 240 s or more left.
  - **No case is dropped for anything after the cap.**
  - Choice by the set-off clock:
    - double run (set off before the cap);
    - run (0 to 10 s after);
    - 10 to 45 s (shown);
    - stay (no set-off inside 45 s).
- **Held:** kills-ahead class, players alive each side (8 / 7 / 6-), the minute in fives, and the lead band at the cap
  (R-408's tally as stored). Then the fight state on half the matches. Then inside one match.
- **His tally by the second is not stored.** Building it needs every match rebuilt. So the flag result is the
  scoreboard's flag lead at +120 and +240 s (tested.py `lead_after`, in seconds; for 6,645 of 7,034 caps), with caps
  beside it. This is not R-408's tally and is said so.
- **Count:** 7,034 caps in 815 matches.
  - 1,747 runs, 2,053 stays, 1,513 double runs, 1,721 at 10 to 45 s.
  - Out at the cap: 35 that R-1014 says could not run, and 1,510 with under 240 s left.

**Run (0 to 10 s) against stay:**

| result | numbers, minute, kills ahead, band held | + fight state (half) | inside one match |
|---|---|---|---|
| caps net, 2 min | **+0.15 (+0.11 to +0.17; no-info 0.04) holds** | +0.13 holds | +0.15 holds |
| caps net, 4 min | +0.03 (-0.00 to +0.06) no difference | +0.02 no difference | +0.02 no difference |
| scoreboard flag lead, +2 min | **+15.0 s (+12.7 to +17.1; 2.7) holds** | +13.2 holds | +11.8 holds |
| scoreboard flag lead, +4 min | +4.9 s (+2.5 to +7.3; 3.3) holds | +4.9 (+0.9 to +8.5; 3.9) holds | +1.3, no difference |
| own deaths, 60 s | **-0.26 (-0.31 to -0.21; 0.06) holds** | -0.31 holds | -0.22 holds |
| own deaths, 90 s | -0.32 holds | -0.37 holds | -0.26 holds |
| kills, 60 s | **-0.32 (-0.37 to -0.28; 0.05) holds** | -0.31 holds | -0.35 holds |
| kills, 90 s | -0.44 holds | -0.38 holds | -0.45 holds |
| their boosts, 180 s | -0.07 (-0.09 to -0.06; 0.02) holds | -0.08 holds | -0.07 holds |

- **By lead band** (run against stay, numbers held), every band reads the same way:
  - caps at 2 min: +0.09 under 0.5, +0.32 at 0.5 to 1.0, +0.23 at 1.0 to 1.5;
  - own deaths in 60 s: -0.25, -0.30, -0.25;
  - kills in 60 s: -0.33, -0.32, -0.31.
- **Double run against stay:** about the same as a run.
  - caps at 2 min +0.16; at 4 min +0.04 (+0.01 to +0.07), leans;
  - scoreboard lead +16.6 s and +5.5 s;
  - own deaths -0.26; kills -0.32.
- **10 to 45 s:**
  - Against a stay it looks like a run: caps at 2 min +0.14, own deaths -0.22, kills -0.19.
  - Against a run: kills +0.14 in 60 s (holds), own deaths +0.04 (no-info 0.05, no difference), caps the same.
- **H29's kills (their flag on its way at our cap), run or double against stay:**
  - numbers held: own deaths -0.41 and kills -0.28 in 60 s (both hold);
  - with the fight state held (848 caps): own deaths **-0.48 (-0.66 to -0.23; 0.17) holds**, kills **-0.24 (-0.34 to
    -0.13; 0.10) holds**;
  - caps at 4 min +0.11 and scoreboard lead +7.6 s at 4 min (both hold).
  - **This settles H29's open line:** the kills staying buys do show once the fight is held alike, about a quarter of
    a kill in the minute. Staying costs about half a player in the same minute.
- **His 1.5-flag turn: the count.**
  - Lead at our cap: 1,185 sit at exactly 1.0, 213 at 1.05 to 1.5, and 10 at 1.5 or more.
  - At 1.05 to 1.5, 180 ran and 5 stayed: **too few**.
  - The lead the team reaches at the end of its next run (R-408 as stored on that flag run) is 1.5 or more in 32 of
    1,707 runs, 39 of 1,471 double runs and 31 of 1,762 stays. That is about 2% each way. The largest is 2.35.
  - At exactly 1.0 (their flag at home), run against stay:
    - caps at 2 min +0.20 (holds), at 4 min +0.02 (no difference);
    - scoreboard lead +20.0 s and +7.3 s (both hold);
    - kills -0.37 and own deaths -0.19 in 60 s (both hold).
  - **The turn cannot be placed on this record.** A team very rarely stands 1.5 up, before or after a run. The
    question to him, if Fable puts it: what he counts as 1.5 flags up, with this count in front of him.
- **Cases (30 read: 10 runs, 10 stays, 10 double runs).**
  - The record matches the replay on who capped and when the next pickup came. Runs picked up +4 to +40 s, with one
    exception: OG at 22:54 in `84586253`, first pickup +65 s; three of OG died at their backside in the 30 s after.
  - Stays picked up +64 s or later, or never.
  - **One stay is a team held in its own base.** Book against hook at 3:47 (`19f38ea6`): seven of hook were in Book's
    base for the whole minute. R-1014 passed at the cap, but this is not a free stay. Selection.
  - Seven of the 30 caps are in the first 1:30.

**Verdicts:**
- **Running again within 10 s of our cap, against staying: holds on flags at two minutes** (+0.15 caps net; +15 s on the
  scoreboard's flag lead). At four minutes it is no difference on caps and +4.9 s on the scoreboard lead, lost inside
  one match.
- **Running again costs fewer own deaths (-0.26 in the minute) and fewer kills (-0.32).** Both hold with the fight state
  held and inside one match. Their boosts -0.07 holds.
- This agrees with H29 and T1. Fable Analysis 49's recount is confirmed with the fight held alike. TA's filed
  verdicts stay withdrawn.
- Selection, said plainly: a team stays when its fight is going well. With the fight state held on half the matches,
  the kills staying buys remain.

## 3. The ratio (T2's main figure) on round 7's record
- **What could be read.** T2 (7 December) sampled every 2 s of every fight on the old groups. That needs every match
  rebuilt.
- **What round 7 stores.** The ratio, on the rebuilt main team (R-335, item 14c, the carrier out by R-1064), on every
  numbers play: each main group's damage dealers and backline monks at the play's start.
- **So this is T2's figure on the numbers plays** (an edge in the main fight: 8 against 7, 7 against 6 and so on, both
  the side up and the side down). It is not T2's every-2-s sample, and its size is not comparable one for one.
- **Pool:** 11,830 numbers plays in 1,002 matches. Out: 39 not counted, 62 with no main group read, and 292 whose 60 s
  run past the match's end.
  - Our ratio met (common.can_kill: our main damage against their main backline monks): 6,040 met, 5,790 not.
- **Results:** kills and own deaths in the 60 s from the play's start. The play's own record was checked against the
  deaths record on 1,709 plays: it gives [own, theirs] and matches in 1,681.

| cut | kills in 60 s, met less not met | own deaths in 60 s |
|---|---|---|
| numbers, minute, up or down held | **+0.25 (+0.20 to +0.28; no-info 0.05) holds** | +0.34 (+0.30 to +0.41; 0.06) holds |
| + their ratio met held | +0.21 (+0.16 to +0.24; 0.05) holds | +0.34 holds |
| + both teams' main monks held | +0.24 (+0.17 to +0.30; 0.08) holds | +0.25 (+0.17 to +0.31; 0.08) holds |
| inside one match (match, team, numbers) | +0.08 (-0.01 to +0.17; 0.10) no difference | +0.15 (+0.07 to +0.24; 0.10) leans |
| up on numbers only (2,600 v 562) | +0.71 (+0.56 to +0.85; 0.19) holds | +0.03, no difference |
| down on numbers only (1,021 v 1,874) | +0.11 (+0.08 to +0.15; 0.04) holds | +0.88 (+0.76 to +1.06; 0.16) holds |

- **By the numbers** (kills in 60 s, met less not met, minute held):
  - 8 against 7: +0.42 (no-info 0.33), holds;
  - 7 against 8: +0.17, holds;
  - 7 against 6: +0.66, holds;
  - 6 against 7: +0.12, holds;
  - 6 against 5: +0.36, holds;
  - 5 against 6: +0.09, no difference.
- **By the step (our main damage less their main monks), raw kills in 60 s:**
  - 0.24 at -2, 0.31 at -1, 0.29 at 0;
  - 0.44 at +1 (mostly not met);
  - 0.89 at +2, 1.54 at +3, 2.04 at +4.
  - The jump is at two more damage than their monks, as T2's two levels had it.

**Verdicts:**
- **Our ratio met kills more: holds on today's record**, +0.21 to +0.25 kills in the minute from a numbers play's
  start, with numbers, minute, side, their ratio and both teams' monks held. It is no difference inside one match.
  T2's direction holds on the rebuilt main team. The size here is smaller than T2's +0.46 a minute, on a different
  sample (numbers plays, not every fight every 2 s).
- **A met ratio also comes with more own deaths** (+0.25 with the monks held). The side down on numbers with its ratio
  met loses +0.88 players in the minute. As read, a team down whose ratio is met has often lost a monk, so it has
  damage and no heals. The trade is new here, not in T2. **For Fable.**
- Selection, said plainly: a met ratio is also a sign of who is winning. Cells take part of it out, not all.
- The fight state was not held here; the numbers plays hold no fight state, and the cache covers half.

## 4. H31's count: could they run? (fa49-read-1 section 2)
- **Pool:** tested.py reading 8 ("after their cap, no run of ours out"), counted matches, not under 90 s left: 5,443 caps
  in 909 matches.
- **R-1014's three tests at their cap, read from the stored records.** The engine's own `decisions.could_run` needs
  every match rebuilt (the cache on this PC holds 86 matches), so its rule is applied to the records:
  - **runner:** the player who carried our flags most so far is alive, or another who has carried is alive. The
    engine's "not in the fight" is not read here.
  - **flag:** not lying on the ground at the cap (a "flag on the ground" decision covering the cap fails it). The
    engine counts a flag lying in its own base as at home; that is not read here, so this test fails more than the
    engine's would.
  - **time:** their boost lands 120 s after their cap, and our usual run (the median from pickup to cap of our captured
    runs so far) fits inside it. With no captured run before, this test is not read.
- **Count:**

| band | pass all three | fail | why they fail |
|---|---|---|---|
| nobody out by 45 s | **1,974 (86%)** | 321 | time 155; flag on the ground 96; runner dead 54; more than one 16 |
| 15 to 45 s | 1,793 | 223 | time 122; flag on the ground 82; runner dead 10; more than one 9 |
| within 15 s | 1,014 | 118 | time 66; flag on the ground 48; more than one 4 |

  Time could not be read (no captured run before) in 162, 90 and 41 of these.

**H31 cut again on the caps that pass, each band against "within 15 s"** (our alive, theirs alive, the opening and the
minute held):

| result | nobody by 45 s, all caps | nobody by 45 s, passing R-1014 | 15 to 45 s, passing |
|---|---|---|---|
| scoreboard flag lead, +2 min | -14.5 s (-17.3 to -11.6; 3.0) holds | **-14.9 s (-17.8 to -11.8; 3.3) holds** | -8.4 s holds |
| scoreboard flag lead, +4 min | -11.8 s holds | **-11.7 s holds** | -8.4 s holds |
| own deaths, 90 s | +0.47 holds | **+0.47 (+0.38 to +0.56; 0.12) holds** | +0.07, no difference |
| kills, 90 s | +0.14 holds | +0.14 (+0.05 to +0.22; 0.11) holds | -0.04, no difference |
| our boosts, 180 s | -0.13 holds | -0.13 holds | -0.04 holds |
| their boosts, 180 s | +0.30 holds | **+0.30 (+0.27 to +0.32; 0.03) holds** | -0.00, no difference |

**Verdict.**
- The cost of nobody out by 45 s after their cap is unchanged on the 86% of caps where we could have run:
  - 15 s behind on the scoreboard's flag lead at two minutes;
  - nearly half a player more lost in 90 s;
  - a third of a boost more for them.
- 15 to 45 s also costs about 8 s of flag lead against within 15 s, with no cost in deaths.
- **"Could run" does not explain the cost away.** Whether H31 may now name a better call is Fable's (R-1014, R-1017).
  His R-1057 line, inside 10 s on flag lead, stays the one that names a call.
- Cases not read (the R-1014 count is a count; ten passing and ten failing are listed in `hyp-r3/h31_cases.json`).

## Not done, with the reason
- **R-408's tally at two and four minutes:** not stored by the second. The scoreboard's flag lead stands in for it, said
  so above.
- **T2 on every fight every 2 s:** needs a Moments build per match. That is a full run on GitHub, the coordinator's call.
- **The fight state on every match:** as batch 2. Only 554 cached matches.
- **H31's cases:** listed, not read.
