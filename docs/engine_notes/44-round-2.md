# Section 44, round 2: execution beyond kills and deaths (R-908 to R-937)

Build notes of round 2's Phase B, on the branch `round2-reading` (not on main until the round lands in one piece, R-898). The specification is
`docs/opus/execution-round2-draft.md`; its section 6 is the order. One part a step, in the order built.

## Running the engine on his computer (2026-12-01)
- **Run every local command with `py -3.14` and `PYTHONUTF8=1`** (and `PYTHONDONTWRITEBYTECODE=1`), the pool launcher below included. The PC's default
  Python, 3.12, has no scipy: under it every game fails, and the run looks exactly like the pool hang (12 Dec: three runs lost to it). Check with
  `py -3.14 -c "import scipy"` before blaming the pool. (Python 3.12.10, installed for his account on 1 December, is not
  the one to run; the packages are `.github/workflows/train-requirements.txt`.) The development set reads in two minutes on its twelve cores.
- The pool hang: `moments.py all` stops for ever on Windows once every worker has read four matches (the pool's `max_tasks_per_child=4` does not start new workers
  there): give `--jobs` a quarter of the matches or more (`--jobs 21` for the development set's 82), or kill it and run the same command again (it takes
  up where it stopped). `tools/golden/families.sh` does not run there (`resource`). Not changed: the workflow's machines are Linux.

## Step 0: the checks of the data, as part of every run (the specification's section 2; R-707)
- `execution.round2_checks(E)` counts them for one match, `moments.py all` keeps them beside the plays (`flag_cost[rid].round2_checks`), sums them and
  prints them with the run's other counts (`execution.say_checks`); `execution.py checks <report id>` prints one match's. Four of them are faults that
  end the run with an error (R-460), since a reading rests on each: an NPC that holds a position track; a knight's attack or damage row with no
  target; a condition on an NPC in the effects record; a Cripple from Pin Down by an NPC that is labelled and is no archer.
- The development set (82 matches, 2026-12-01): 3,462 NPC agents, none with a track, 2,330 with gvg.report's kind; knights' 5,638 attack starts and
  7,205 damage rows all name their target; in the effects record every Cripple (4,422), Disease, Weakness and Cracked Armor on a player names its
  skill and caster, Deep Wound 5,121 of 5,794, Poison 3,728 of 4,910, Bleeding 4,078 of 6,667, Burning 8,139 of 14,319, Blind 529 of 602, Daze 93 of
  356; 570 read "weakness or cracked armor"; 2,819 Cripples from Pin Down, 384 by a player, 1,904 by an archer, 531 by an NPC with no kind, none by
  any other NPC; 10,995 condition rows on NPCs and none in the effects record. All as the specification has them.
- Not built in step 0, and why: each skill's table of setup against outcome, the weapon sets against gvg.report's maximum and the Mind skills against
  the energy model are counted by the readings that rest on them (steps 7 and 8), where the skills they count are first listed (groups 5 and 6).
- The lists (R-921) are `data/model/round2_lists.json`, read by `execution.group(n)`: each group's rule over the skill tags is in the code
  (`GROUP_RULES`), its named exceptions in the file; an exception that names no tagged skill stops the reading. Built: group 2 (35 skills by the rule,
  six out, Holy Veil in) and group 3 (five by the rule, Ward of Stability out). Groups 1, 4, 5 and 6 come with steps 3, 7 and 8.
- Each new record's shape, for the Sentences and Report lanes: the shape of step 1's record is below, with one run's rows as written
  (`docs/engine_notes/44-round-2-flag-saves-sample.json`). The records of the later steps are shaped when each is built, its first commit.

## Step 1: saving a flag run (`execution.flag_saves`; the specification's 3.1; R-910, R-922)
- One row a thing done to a runner or for him, on every carry of a flag that lasts `SERIOUS_CARRY_S` or longer, from the pickup to the capture or the
  put-down. Kept beside the plays (`flag_cost[rid].flag_saves`); each execution record names the rows inside its play as places in that list
  (`saves`: `own` where the runner is one of the play's players, `their` where he is an enemy it met). No play reads it and none moved: the
  development set's 6,933 plays are the same, 323 Classic rows pass. The execution records gain a key, so the next trial is a "new readings" one.
- Every row: `t`, `tm`, `team`, `foe`, `id` and `who` (the runner), `run` (pickup, end), `side`, `kind`, `died` (he died within 10 s). `side` is whose
  entry it is: `fault` and `good` are the runner's team's, `their good` the other team's (R-912), `context` neither. The kinds and their own fields
  are in the function's own words; in short: `not interrupted` (`what` snare, knockdown or spell; `skill`, `of`, `by`, `self`, `tried`, `cost_s`),
  `interrupted`, `slowed` (`what`, `skill`, `by`, `archer`, `s`, `removed`, `others`, `chances`, `wait_s`, `after_s`, `ran_out`, `cost_s`), `removed`,
  `knocked down` (`skill`, `by`, `instant`, `chances`, `out_of_reach`, `cost_s`), `prevented`, `prot ahead`, and the mirror's `snare landed`,
  `knockdown landed`, `interrupt landed`. `cost_s` is seconds of flag time: half the slowed time for a Cripple, the hex's own figure for a hex (from
  its text), 2 s a knockdown. On a `not interrupted` row it is the whole of what the skill let through, on a `slowed` row the stretch's own: the same
  seconds, never to be added.
- How it is read. The interrupt chance is the test of a spike skill's chance (`attempts`), asked of every skill begun on the runner that landed. A
  bow attack skill is opened in the replay and never closed (Pin Down at 2:42.6, its hit at 2:43.8), so `Forensics.casts` holds none: `execution.aimed`
  adds them, ended at the archer's first hit on that target inside 2.5 s. A removal's or a prevention's chance is one moment of a monk's chance
  (`_free_to`: alive, in reach, off recharge, hands free, aftercast over, not under pressure, not out of energy, not barred by a hex). A prevention
  must still be on him at the knockdown (its length at its caster's rank, the usual rank where gvg.report has none); the chance begins when the
  player who knocked him down came on him (his hits and skills on the runner with no break of `PUSHFLAG_GAP_S`), or at the knockdown skill's cast.
- **The first test, Men v RACK 45cf6756, RACK's Mes/A from 0:57 to 3:53, against his account (`docs/opus/grid-q3-men-v-rack.md`).** Read as he read
  them: Hammer Bash at 2:24 not interrupted with Complicate up, and the Prot out of reach for Aura of Stability (no fault); Pin Down at 2:42 not
  interrupted with Complicate up, and the Energy Surge of the same second with Power Spike up; the Cripple of 2:43 with Life Sheath ready on the Prot
  from 2:45.4 and the 8 Monk's Dismiss Condition taking Burning (no fault of his); Energy Surge at 2:59; Pin Down at 3:15; the Dismiss Condition of
  3:21 taking Burning; Rapid Fire interrupted by the runner at 1:54 and 3:21; no interrupt chance on the Pin Downs of 2:10 and 3:29 for the runner
  (Complicate recharging); "Coward!" at 3:43 instant, no chance.
- **Not read as he read them, and why.** (a) "Removed quickly" at 1:12 and 2:11 and "late" at 2:43: the waits from the first chance to the removal
  are 1.4 s, 4.9 s and 6.2 s; by his rule since (R-941, below) 1:12 is no fault, 2:43 is late and so is 2:11, which he had called quick (said to
  him). (b) The good Aura of Faith of 3:47: a prot ahead of a burst is read only on a kill attempt
  he lived through, and the burst it stopped never reached the size of one; to be read with step 3 (the runner pushed). (c) Empathy at 2:32, the
  Dervish on the pushers, Energy Surge on the pushers: step 3's (3.2). (d) Positioning at 3:37 and the flag dropped at 3:53: round 3 (R-923).
- **Rows the reading adds that he did not name**, for his mark at the checkpoint: Pin Down at 1:11 not interrupted with Complicate up (the Ranger
  1,180 away); the Stand Mes's Mind Wrack at 2:28, 2:48 and 2:57 and Energy Surge at 2:26 (the runner down, RACK's Stand Mes with Power Spike in
  range); Pin Down at 3:29 with RACK's Stand Mes's Complicate in range; Life Sheath ready on the Prot and never cast on the Cripples of 3:16 and 3:30.
- The development set: 2,135 rows on 489 runs. Faults: 733 not interrupted (613 of them a spell, Mind Wrack 157, Energy Surge 102, Shatter
  Enchantment 90; 83 a snare, 37 a knockdown; the runner's own interrupt among those ready in 328), 59 slowed with a chance and no removal, 61
  knocked down with a prevention ready. Of 261 slowed stretches 142 were taken off by a removal, half inside 2.4 s. Of 214 knockdowns on a runner 99
  are "Coward!". The check on unseen matches (does a chance taken go with the flag arriving sooner) is the trial's.
- Decided by Claude (his to overrule): the usual wait is one figure kept in the lists file, not each run's own; a `count` is a value of `side`; a snare or a knockdown not interrupted is a fault only where the Cripple, the hex or the knockdown came of it;
  each skill is its own chance, whatever else the same interrupt could have stopped that second (he faults Pin Down and Energy Surge of 2:42 both);
  a spell at the runner is a chance only if it is a spell on the list of skills worth interrupting (Burning Arrow, an attack, is not asked); a monk
  whose removal took another condition by the record is no chance on that stretch; a slow that began before the pickup is not this run's; a bow
  attack lands inside 2.5 s; who is "on" the runner for his own interrupts is the push record's players without their backline monks, or anyone who
  landed something on him in the 10 s before.

## Step 2: the main fight while a split is out (`execution.main_even_rows`; R-914, amending R-868; 2026-12-02)
- One execution-only row for an even main fight of 6 v 6 or fewer while a told split of either team is out, read as an even 8v8's (both teams trying
  to kill, question 3 attempt by attempt). Kept with the even 8v8's rows (`flag_cost[rid].even`, returned by `even_rows`); told apart by `main`: true,
  with `splits` (the splits out, by name) and `ids` (each team's players of the fight). The measures, kill attempts, deaths, failed spikes and casts
  caught are those of the fight's own players, not the whole teams'. `execution.py even <report id>` says them. No play reads it.
- How it is read. The main fight is the one fight both teams' main teams stand in (`Moments._tl`, the numbers record's own reading), the same number
  a side, not a stand-off, at a second a told split has players on the enemy's ground (`M._split_at`, from `jobs.split_plays`; a missing record stops
  the reading, R-460). A stretch is JOIN_S or longer at one number, one missed reading allowed, as the 8v8's.
- "Unless the play's job says otherwise" (R-914). A split out always has plays over the same seconds (its own, the runners'), so the 8v8's test
  (any play takes the seconds) would leave no row. Here a play takes the seconds only where it is a play of the main fight itself: the players its
  execution is read for (`Exec.players`) are half or more of its team's side of that fight ("Kill at the main fight", a hold, a numbers play, a
  boost conceded for kills). Such a play has its own job and record; the row is what no such play holds, where that is JOIN_S or longer; `under`
  names the plays that took the rest.
- The development set (82 matches): 277 such stretches, 7,910 s, most of them inside a play of the main fight; 114 rows in 42 matches, 2,578 s
  (6v6 32, 5v5 44, 4v4 29, 3v3 9); 74 kill attempts and 11 deaths inside them. The 82 rows of the even 8v8 and 7v7 are as they were. No play moves
  (6,926 the same); 323 Classic rows pass. First example, for his mark at the checkpoint: Men v RACK
  (https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map) 12:40 to 12:57, a 5v5 while RACK's split from 12:26 is out; neither team
  makes a kill attempt.
- Decided by Claude (his to overrule): a play of the main fight is one whose players are half or more of its team's side of it; the smallest fight
  read is 2 v 2; the even 8v8 and 7v7 keep their own test (any play takes the seconds), so their rows do not move.
- With this step `price-switch` (54ac24e: `model.py`, `features.py`, `cache.py`, the time-down benchmark) and main are merged into the branch
  (41358f60), so the checkpoint's Train batch is the fit of record (R-983). Development set before and after the merge: no play differs.

## Instant skills' uses (a check, R-452, R-707; 2026-12-02)
- The fault: gvg.report records the use of a stance, a shout, a flash enchantment or a skill with no cast as `skill.activated` (`ca` in the trim) and
  no module read it, so `Forensics.ready` read every instant skill as always off recharge (Men v RACK 45cf6756: Sprint 142 `ca` rows, no use).
- The record first, on eight matches (Men v RACK and seven drawn): 3,478 `ca` rows, every one [t, "ca", agent, none, skill, none]; all of them a
  stance (1,888), a flash enchantment (1,081), a shout (457) or a skill with no cast (52), none an attack skill or a spell; 8 follow a start of the
  same skill inside a second (one use); 76 fall before the gates open. The gaps between one player's uses of a skill sit on its recharge (Sprint 15.1 s
  and up, Harrier's Grasp 15.0); those under it are Dash (7.1 s against the skill data's 12), Harrier's Haste and Whirling Charge: the skill data's
  recharge or an effect on it, not the record's (not looked into).
- The fix at the root: `Forensics.casts` takes the `ca` rows in as uses (`_use`; read by `last_use` and `ready`), with no cast window; one inside
  `INSTANT_SAME_S` (1 s) of a start of the same skill is that use. Development set: no play moves (6,926 the same), no execution record moves (6,893),
  323 Classic rows pass; one row of `flag_saves` moves: of step 1's 61 "knocked down with a prevention ready" faults all 61 stand, and one (Men v NwAy
  506102ee, 18:30, the AoB Derv) loses the chance of his own Fleeting Stability, which was recharging (the Prot's Aura of Stability stays).
- Not done, for the list: `energy.py`, `pressure.py` and `movepower.py` read starts alone, so an instant skill's energy is in no reading of theirs.

## Step 3: the runner pushed, and his speed (`execution.runner_pushed`; the specification's 3.2; R-910, R-922; 2026-12-02)
- A record beside the plays (`flag_cost[rid].runner_pushed`), as `flag_saves` is; each execution record names the rows inside its play (`pushed`:
  `own`, `their`). No play reads it: the development set's 6,926 plays are the same, 323 Classic rows pass; every execution record gains the key.
  `execution.py pushed <report id> [m:ss]` says a match's rows (`say_pushed`). Every row: `t`, `tm`, `team`, `foe`, `id`, `who` (the runner), `side`
  (as `flag_saves`), `kind`, `died`. Three kinds:
  - `speed`, on every run of `SERIOUS_CARRY_S` or longer (`run`): a skill of group 1 ready and not used, his own (`own`) or a team mate's boost on
    him (`by`). `unused` with `could_s` (never used on a run longer than its recharge; the flag seconds its uses would have saved); `missed`, each
    stretch he was snared or pushed with it ready ([what, second, seconds in]). A count, and a fault only where he was caught after it (`caught`).
  - `defence`, over the play in which he is pushed (`push`, with the push records inside it, `pushes`): each time a skill of group 4 was ready with a
    pusher to cast it on (`on`), or his own stance or self-heal with a pusher's hit in the 10 s before (`own`). `cast`, `wait_s`, `open_s`, `late`.
    Good where used; a fault where used late or left longer than 1.5 times the usual wait (R-941's form); a chance that closed sooner is context.
  - `help`, one row a play: `pushers`, `by` (each team mate's hits and finished skills on them), `kd`, `intr`, `own_hits`. None is the fault.
- The span. The push record on RACK's Mes/A ends at 1:54; the play runs 1:08 to 3:53 and his faults lie after 1:54. The rows are read over the play
  "flagger pushed" (to the end of that flag, every push record on it inside); a push record no play took (a split on a carrier, R-430) keeps its own
  span; a play that holds no record stops the reading (R-460). Who is pushing him at a second: the players a push record names at that second (its
  backline monks left out), or any enemy but a backline monk who hit him or began a skill on him in the `PUSHFLAG_GAP_S` (10 s) before. A team
  mate's hit, skill, knockdown or interrupt is help only on a player pushing him at that second, so the main fight's own trade is not counted.
- The lists (R-921): group 1 (tagged `speeds_up`; Shadow of Haste, Siphon Speed and Primal Rage out; Godspeed only while he is enchanted, "Lead the
  Way!" only with an ally in earshot) and group 4 (stops damage on a foe; Backfire, Decapitate, Gaze from Beyond out; Steam only on a Burning
  pusher). The usual wait is `figures.usual_defence_wait_s`: 1.5 s, the middle one of the development set's 81 defences used; the run prints its own.
- Men v RACK (https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map), RACK's Mes/A pushed 1:08 to 3:53, against his account: Empathy
  on Hammer B used at 1:25 (1.4 s) and 1:55; ready and left at 1:38 (6.5 s), 1:46 (7 s), 2:10, 2:30 (3.5 s: his "Empathy not cast" of 2:32), 3:00
  and 3:10; used late at 2:16 (3.7 s) and 3:22 on the Ranger (8.5 s). Help: the AoB Derv 204 hits on the pushers, the Stand Mes Energy Surge, Mind
  Wrack and Shatter Enchantment, 3 knockdowns and 2 interrupts on them. Speed: Enchanted Haste ready and unused while Crippled at 2:11, 2:43 and 3:30.
- The development set: 827 rows. Speed 156 (59 faults, 97 counts); defence 362 (49 good, 32 used late, 206 left too long, 75 context); help 309
  (152 with help, 157 with none).
- Decided by Claude (his to overrule): the span and who is pushing, as above; a pusher is found on a grid of half a second; one figure for the usual
  wait, in the lists file; a defence left unused is judged on how long its chance stood, the same cut-off as a late one.
- Not built: the snares on a pusher who chases (step 13); a chance that closes for a second and opens again is two rows (1:36 and 1:38 above).

## Step 4: escapes from a collapse (`execution.escapes`; the specification's 3.4; R-909; 2026-12-02)
- What it is. A record beside the plays (`flag_cost[rid].escapes`), `flag_saves`' reading on a new unit: each player of a split, over the play in
  which his split is collapsed on (the split's own play whose answer is "collapsed on" or "met by a full collapse": from the collapse being told,
  R-508, to the end of that stretch of the split). No new cut-off (R-465): the span is the play's, the chances are `flag_saves`' own (an interrupt
  ready, in range and in time; a removal ready with its caster free; late by R-941's 1.5 times the usual wait), a death is fed within `SAVE_DEATH_S`.
- The rows: (a) `not interrupted`, a snare begun on him that landed with an interrupt of his team ready (a fault); (b) `slowed`, every stretch he was
  Crippled or under a slowing hex, the removal that took it, who had one ready and free, how late it came (a fault where a chance was there and none
  took it, or it came late); (c) `slowed` with `archer`: Crippled by an archer's Pin Down while leaving, said from the outcome, no dodge. The mirror:
  `snare landed` and `interrupt landed` are the defenders' good play; `interrupted` and `removed` the split's. Each row: `play`, `collapse` (its
  span), `full`, `came` (the defenders' play of the same stretch), `split`, `cost_s` (seconds of his escape), `died`. No knockdowns and no prot ahead
  (the specification names neither for an escape). `execution.py escapes <report id> [m:ss]` says them (`say_escape`).
- How it is built. `flag_saves`' per-run reading is moved, unchanged, into `_slow_rows(E, a, tm, t0, t1, row, ...)`, which both readings call (one
  reading, two units). Each execution record names the rows inside its play (`escapes`: `own`, `their`). A split play whose player the replay cannot
  name stops the reading (R-460).
- With it, in both readings: a chance now says the removal its holder began on the slowed player and had interrupted (`chances[i].stopped`:
  [skill, seconds in, by whom]). Before, the 8 Monk of the example read "had Dismiss Condition ready and no removal took it" with his own Dismiss
  Condition interrupted by Hammer Bash unsaid. The side is not changed by it (no new rule); three rows of `flag_saves` gain the key.
- The development set (82 matches): 257 collapse plays; 452 rows on 203 players of 139 of them, in 48 matches. Faults 87 (a snare not interrupted
  12; slowed with a removal ready and none taken 42, 21 more from an archer's Pin Down; a late removal 12), 15 of them with his death inside 10 s,
  268 s of escape in the slowed ones. Context 177 (69 an archer's Pin Down). Good 41. The defenders' good play 147 (80 snares, 67 interrupts landed).
- Checks: no play reads it; against the run before no play differs (6,936 the same), no other record differs but the three `flag_saves` rows; 323
  Classic rows pass, the review key's other counts the same.
- First example for his eye: Men v RACK (https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map), RACK's split collapsed on by Men's
  Hammer A and Ranger 18:48 to 19:08. At 18:53 Men's Ranger's Pin Down on RACK's 8 Monk is not interrupted with RACK's Ranger's Savage Shot ready and
  in range; he is Crippled 6.9 s from 18:54 with his own Dismiss Condition ready, begins it 3.2 s in and has it interrupted by Hammer A's Hammer
  Bash (18:57); he dies inside 10 s. Men's entry for the same seconds: the snare landed, two interrupts landed.
- Decided by Claude (his to overrule): the span is the split's own play (a full collapse from its turn, so the seconds the team is still on its way
  are inside it); an interrupted removal is said with the chance and leaves the fault standing.
- Not built: the path of the escape and half-running (R-909, R-924: given no round); the speed and escape skills kept for the escape (step 13).

## Step 5: target choice on the split, NPCs among the targets, NPC damage against the job (`execution.split_targets`; 3.4; R-909, R-702, R-709; 2026-12-02)
- What it is. One row for each play of a split, the split's own and its defenders' (`flag_cost[rid].split_targets`; each execution record holds its
  row's place, `targets`). No play reads it. `execution.py targets <report id> [m:ss]` says them (`say_targets`). Three parts:
  - `attempts`: each kill attempt the play's team made on an enemy the play met, inside the play, against the play's job (`objective`), attempt by
    attempt where `dmg_on_front` reads the whole play. On a job to kill, `right` where the target is a backline monk (R-702: "killing, monks over
    warriors") and `wrong` where he stood in their frontline while a backline monk of theirs was among the enemy the play met (the catalogue's
    "frontline over monks when trying to kill"). An attempt on their midline, or on a frontliner with no monk there, is neither. On a job to hold or
    survive, or one that gives no right target (NPCs to take), `right` is None.
  - `npcs` (the split's own play): every enemy NPC its players damaged, in the order the damage went in, by kind (archer, knight, Bodyguard, Guild
    Lord, footman; "no kind" where gvg.report gives none), with the damage (hits and degen; the Lord's from gvg.report's Lord record, R-632), who
    dealt it and the NPC's death inside the play. No verdict on the order until he rules one.
  - `npc_taken` (the split's own play on a job to hold, survive or keep defenders busy): their NPCs' damage on its players by kind and by player, and
    each of them who died inside the play with NPC damage on him in the `SAVE_DEATH_S` before: the amount, and its share of the hits on him in those
    seconds. A fault where it fed a death (the specification's words); no cut-off on the amount (R-465), so the amount is said with it.
- The development set: 2,907 rows (1,328 the split's, 1,579 the defenders'; 927 on a job to kill, 1,240 to hold, 740 with no right target). On a job
  to kill, the split's 227 attempts: 91 right, 30 wrong, 106 neither; the defenders' 149: 48 right, 25 wrong, 76 neither. 818 attempts fall in plays
  whose job gives no kill to choose. NPCs damaged in 671 rows; the first NPC hit: an archer 208, a knight 128, a footman 126, the Guild Lord 83, one
  with no kind 81, the Bodyguard 45. Jobs to hold: 507 rows, NPC damage taken in 260, a death fed in 38.
- Checks: against the run before no play differs (6,936 the same) and no other record differs; 323 Classic rows pass, the other counts the same.
- Examples for his eye. hdm v One (https://gvg.report/report/2bd43b13-b0d7-5fe4-ab0c-32897209152f#map) 15:06 to 15:26: One's Paragon 1, alone on
  hdm's Lord with the job to hold two defenders, takes 311 from the Guild Lord, the Bodyguard and a knight and dies at 15:23, 255 of it in the 10 s
  before, 83% of the hits on him. BcS v hook (https://gvg.report/report/25a90723-16b6-533d-a15d-570d9901c8a7#map) 17:09: hook, turned on BcS's
  split of Dervish, Prot and Mesmer with the job to kill it, makes its one kill attempt on the Dervish (frontline) with the Prot there: read wrong,
  and it killed.
- Decided by Claude (his to overrule): `wrong` needs a backline monk of theirs among the enemy the play met; the midline is neither right nor wrong;
  NPCs are listed on every play of the split's own, whatever its job (the job is in the row); any NPC damage in the 10 s before a death feeds it,
  with its amount and share said (2 of damage, 1%, is a fault by these words: for his eye at the marking, not answered with a cut-off here).
- Not built: NPCs balled (step 6); how fast NPCs fell (step 13).

## Step 12: the base res at the match's own second (`execution.res_offset`; R-907, R-940; 2026-12-02)
- What it is. In some matches the stored clock runs ahead of the game's own two-minute clock, so the dead come back some seconds before the
  stored 2:00, 4:00 and so on. Every reading of the base res (the base res plays, caught out, left before the res, held in base to the res, the
  hard res, a position's `res_in`, the story's lines) now reads it at the match's own second: `GameState.next_res`, `res_marks`, `res_phase`,
  from `Match.res_clock()` ({`off`, `kind`, `n`, `phase`, `away`}), which is also the `res_clock` record beside the plays.
- How the offset is taken (the docstring has it in full). The returns with no resurrection skill, while the match is on; the largest set of them
  at one point of the two minutes (within `RES_CLOCK_OFF_S`, 3 s). On the mark where that set's middle is within 3 s of where a return is found
  in a match whose clock is right (`RES_FOUND_S`, −0.8 s: the middle of 7,723 such returns). Off the mark the offset is taken only where the set
  is two returns or more, more than half of them, and no two players outside it came back together; else the match stays on the mark and is
  named at the end of the run ("no one clock", or one return alone).
- Found on the way (a check, R-452): a player dead when the Lord dies is stood up with the end of the match. About 150 such "returns" were counted as
  base res by round 1's count, and many of its 47 matches "off the mark" were only that (returns 11 to 15 s before the stored end).
- The record first (R-707), all 1,015 read matches: on the mark 883; off 25, all early, by 3 to 12 s, steady through the match (Men v Apes
  149fbdc6: nine returns at five base res, all 12.3 to 13.0 s before the mark); no return 51; one return 50 (three of them off the mark and
  left on it: 1796f9bc, 81c3fba6, 82fa12be); no one clock 6 (1f65fd3b, 681495c7, 7491864f, 90ad5f3b, dc8e5146, da4ecc5f). The second witness:
  gvg.report's recorded length ends 10 to 17 s after the Lord's death (nearly always 11 to 15) in the 803 matches on the mark with one, and that much plus the offset
  in all 22 off matches with one (Men v Apes 25 s, offset 12; Crew v Free 15 s, offset 3). Not used by the reading; it is the check.
- For the list, not built: five of the six "no one clock" matches have a recorded length far short of their Lord's death (153 s against 979 s
  in cope v Crew 681495c7) and a base res that drifts through the match: their clock is not to be trusted for any reading (a question for him:
  out, as the henchman games are?). In several DUM matches many returns fall away from the res with no resurrection skill in the record
  (64b0a2fa 7 of 13): a resurrection `raised` does not see. The recorded length could give an offset where a match has one return or none.
- The development set (82 matches) against the run before: three matches are read at an offset (Men v Apes 149fbdc6 −12 s, 옷옷옷옷 v Men
  36a65ac6 −11 s, QenK v Fun 7ff01864 −9 s, the last a game kept as a test only) and every play that moves is in them: 151 plays change
  (`res_in` in the position on nearly all; `clock.hard_res` on 26; the scenario's words on 7; `t1` on 4; a flag lead on 3), 4 "pinned" plays go
  and 3 come at the res's own second, and 11 base res plays are new, which were not told while the res was read 9 to 12 s late. The other 79
  matches: no play differs. 323 Classic rows pass; the review key's other counts are the same as the run before.
  First example for his mark: Men v Apes (https://gvg.report/report/149fbdc6-f703-5171-a24e-9165a20cecb6#map), the base res at 3:48, 5:48, 7:48 and 9:48 of the
  stored clock: "Men has 7 in Apes's base at the base res: 7 stay" (told at 3:28) was not a play before.
- What moves besides: `res_in` is an input of the win model and of the deaths model, so their fits move with the checkpoint's Train batch (the
  25 matches); `state.py` is a measurement module, so prepared data is built again.
- Decided by Claude (his to overrule): an offset is applied from 3 s (the count's own line), to the whole second; two returns that agree are
  needed; a match that holds no one base res stays on the mark and is named, the run does not stop.

## The five matches whose clock cannot be trusted are out (R-989; 2026-12-02)
- His ruling: "(a) Leave them out". RACK v hdm 1f65fd3b, cope v Crew 681495c7, hdm v Dz 7491864f, hook v Team 90ad5f3b and GW크 v chic dc8e5146 are
  left out of every reading, as the games with a henchman are (R-476, R-477). The sixth "no one clock" match (yM v RV da4ecc5f) has a recorded
  length that fits its Lord's death, was not put to him and stays in, on the mark.
- How: `data/model/clock_games.json` (a list he ruled on, written by hand; a match is added only at his word) read by `common.clock_games()`;
  `common.replay_index` takes them out of every pool and `common.counts` out of the batches, so no fit, case, figure or benchmark holds one. Their
  results still count for ratings. Without the file the run stops (R-460).
- What it removes: the counted matches go from 1,012 to 1,007 (a full run reads 1,010 with the three kept as tests); all five had been taken in
  by a Train batch, so the fits lose five matches at round 2's checkpoint. None is in the development set or the five reports: on the development
  set no play differs (6,936 the same), the run's own lines are the same, 323 Classic rows pass and every other count of the review key is the same.

## Step 13b: what became of each death (`execution.death_after`; the specification's 3.7; 2026-12-02)
- What it is. Each death's record gains `after`: how the death ended. `kind` "raised" (a resurrection skill: who, what and how soon stay in the
  death's `raised`, as before), "base res" (the replay next finds him alive at a base res of the match's own clock, step 12's offset in place: `res`
  the base res, `missed` the base res that went by while he lay dead), "to the end" (never found alive again while the match is on) or "not
  recorded" (found alive away from any base res with no resurrection finished on him in the record). `dead_s` the seconds he lay dead; `back` the
  second he is found alive. `stopped`: each resurrection a team mate began on him while he lay dead that did not finish, with how (interrupted, by
  which enemy and with what where gvg.report's interrupt record names them; hit while Dazed; cancelled by the caster, which is also a fake cast).
- The words: one "Context:" line on the death (`say_after`, inside `death_lines`): "he lay dead 55.8 s, to the base res at 12:00; AoB Derv's
  Death Pact Signet on him was interrupted by hold's Stand Mes with Complicate at 11:09". A raised death keeps its own line and gains the
  resurrections stopped before it. None is a fault: an interrupted resurrection is the other team's good play, told as context.
- No new cut-off (R-465): a return is at the base res by step 12's own line (`RES_CLOCK_OFF_S` round `RES_FOUND_S`), a resurrection by the skill tags.
- The development set (82 matches, 1,511 deaths while the match is on): base res 769 (the middle one lay dead 40.5 s; on 8 a base res went by
  first: he died in the second it went), raised 402, to the end 337, not recorded 3 (hold v hook fe0bdc51 18:10, where a Resurrect on him starts and
  stops in one tenth of a second 3 s before he stands; 617aa3df 17:25; c8e26dc9 25:20): said as that and named at the end of the run, never read as
  a base res (R-460). Resurrections begun on a dead player and not finished: 250 interrupted, 303 cancelled.
- Checks: no play reads it, and against the run before no play differs (6,936 the same); 323 Classic rows pass, the review key's other counts the same.
  First example for his eye: hold v hook (https://gvg.report/report/fe0bdc51-c534-5b26-ae81-159809f5b3b7#map), hook's 7 Monk dead at 11:03, the Death
  Pact Signet on him interrupted at 11:09, back at the base res at 12:00.
- For Sentences and Report: `flag_cost[rid].deaths[i].after` ({kind, dead_s, back, res, missed, stopped}); `execution.say_after(d)`.
- Not taken with it (they are the price's records, not the death's): the result at the exact second a flag exchange ends (R-986), the base res
  play's record at 30 s, a death's chance 20 s on (R-985). They stay on Reading's list.
- Decided by Claude (his to overrule): a cancelled resurrection is counted, not named (fake casts); the three returns the record does not explain
  are said as they are.

## Step 13a: a snare ready and unused (`execution.snare_chances`, `say_snare`; `execution.py snares`; the specification's 3.7; R-916, R-991; 2026-12-02)
- What it is. A record beside the plays (`flag_cost[rid].snares`), the mirror of `flag_saves` and `escapes`, read for the team that holds the snare.
  Two units (`unit`): `push`, a player pushing the other team's runner over the push (the spans and the pushers `runner_pushed` reads, moved unchanged
  into `_push_spans` and `_pushers`, which both readings call); `collapse`, a defender who came to a collapse on a split (the defenders' play of the
  stretch `escapes` reads), for each player of the split. One row for each holder, snare and target over the span. No play reads it.
- A chance: a stretch in which the target is alive and not slowed already, the holder is pushing him or came to the collapse, the target is in the
  skill's reach (`intr_range`: bow range, melee reach, cast range; half of it for a skill of half range) and the holder could use it (a spell or signet
  by `_free_to`; an attack or a stance by its recharge, his hands, his energy, and not Blinded). It counts where it stood `REACT_S` or he used it.
- The rows. `snare unused`: he had the chance and began no snare of that kind on the target in the whole span (`chances`, `open_s`; `elsewhere` where
  he used it on another player in a chance: then no fault). A fault where the target got away (`away`: the flag was captured and the runner did not die
  on the push; the split player did not die within `SAVE_DEATH_S`), context where he did not. `snare used`: good; `uses` [second, seconds after the
  chance began, landed, seconds it cost him], with the chances he left besides as a figure. No new cut-off (R-465).
- The list (`round2_lists.json`, group 7; `GROUP_RULES[7]` is `_slows`): tagged as slowing a foe, the catalogue's not-snares left out. Left out by
  Claude, each with its reason in the file (the record cannot tell their chance): Axe Rake, Crippling Slash (adrenaline), Black Mantis Thrust, Mantis
  Touch, Grasping Earth, Spike Trap, Aura of Thorns, "You're All Alone!", Mind Freeze. On a condition the reading tests: Melandru's Shot and Harrier's
  Grasp (the target moving, by his position samples), Maiming Spear (Bleeding), Freezing Gust (no Water Magic hex on him).
- The development set (82 matches): 451 rows in 64 matches. Push: 159 used, 25 unused with the flag in (faults), 16 unused, flag not in. Collapse: 168
  used, 40 unused and he got away (faults), 43 unused and he died. Faults by skill: Caltrops 20, Pin Down 18, Signet of Pious Restraint 7, Harrier's
  Grasp 5, Siphon Speed 4, Freezing Gust 4. Rows by skill: Harrier's Grasp 132, Caltrops 111, Pin Down 68, Siphon Speed 32.
- **Found, a limit of the record (a check, R-707; not mended):** of 474 uses, 183 read as landed, 51 as not, 240 as "not recorded". The effects record
  names no caster for a Cripple from a melee hit under Harrier's Grasp (194 uses: all "not recorded" unless a Cripple of his is named), and writes
  Caltrops' Cripple as a condition of no kind and no caster beside its Bleeding (옷옷옷옷 v RACK a8ba43a8, 6:18 and 6:31). So (a) `landed` and `cost_s` are
  not to be said for those two skills, and (b) a player Crippled by Caltrops is not read as slowed by `_snare_at`, `flag_saves` or `escapes`, and
  may be given a chance here while he is Crippled. To do before the checkpoint: count the conditions of no kind over the counted matches and say
  whether one beside a Bleeding at a Caltrops' end is its Cripple; then `E.crip` takes it in and the three readings are run again.
- Checks: against the run before, no play differs (6,936 the same) and no other record differs (6,903 execution records but for the new `snares`
  key); `review.py score` with main's key: 323 Classic rows pass, the other counts the same.
- Example for his eye: RJT v RACK (https://gvg.report/report/eea5ba87-ac20-5ba3-a6c9-965f11ca8a65#map), RACK's Ranger pushing RJT's Mes/A 10:04 to
  10:49: Pin Down ready and the runner in bow range for 21.5 s from 10:05, never used on him; the flag went in. Men v RACK 45cf6756, 1:11 to 3:53:
  Men's Ranger used Pin Down on RACK's Mes/A seven times, five landed, 17.8 s of his flag time.
- For Sentences and Report: `flag_cost[rid].snares` ({t, tm, team, foe, id, who, unit, span, on, on_id, skill, away, died, chances, open_s, side,
  kind; `uses`, `landed`, `cost_s` or `elsewhere`; `flag` on a push; `play`, `full` on a collapse}); each execution record's `snares` (`own`, `their`);
  `execution.say_snare(r)`. `gap_faults` takes its faults ("snare unused: he got away").
- Decided by Claude (his to overrule): one row a holder, snare and target over the span, a fault only where none was begun on him in the whole span;
  a target slowed already is no chance; a backline monk who came to a collapse with a snare is read as any defender; group 7's left-outs.
- Not built (round 3, R-991): the split's speed and escape skills kept for its escape; how fast NPCs fell; when a split left and the chase.

## His answers on step 1 (R-941, R-942) and the two faults from Men v RACK 0:51 (2026-12-01, a second session)
- **A late removal (R-941).** A `slowed` row whose removal came after a chance holds `wait_s` (first chance to the removal landing), `slower_pct`
  (how much slower than the usual wait, in per cent; under nought, quicker) and `late`: more than `LATE_REMOVAL` (1.5, his figure) times the usual
  wait. A late removal is a fault, as one that never came is. The usual wait is one figure for every match, `execution.usual_wait()`, kept in
  `data/model/round2_lists.json` (`figures.usual_removal_wait_s`: 2.1 s, the middle one of the development set's 111 such removals); a missing figure
  stops the reading (R-460). `moments.py all` prints the run's own beside it, so that it is read again from all counted matches at the checkpoint and
  changed in that file alone. Development set: 33 of the 111 are late (3.15 s or more); slowed rows: 92 faults (59 never taken off, 33 late), 169
  context. Men v RACK: 1:12 no fault (1.4 s, 33% quicker), 2:11 late (4.9 s, 133% slower: the 8 Monk free from 2:11.5 protted the Dervish twice
  first), 2:43 late (6.2 s, 195% slower).
- **Spells a count (R-942).** A `not interrupted` row is `side` "fault" for a snare or a knockdown (120 on the development set: 83 and 37) and
  "count" for a listed spell (613): a new value of `side`, the runner's team's entry, no fault. Whose fault a snare or knockdown is has not moved:
  the row is the runner's team's, `by` names every interrupt that was ready and `self` marks the runner's own (56 of the 120; in 64 only a team
  mate's was ready). Whether "runner's fault" means his own alone is put back to him; either answer is one test on `self`.
- No play moves by either; the sample rows (`44-round-2-flag-saves-sample.json`) are written again.
- **Fault (ii), the flag lead beside a position, fixed** (`Moments.lead_value(..., cap=True)`, `lead_at(..., cap=True)`, read by `_state` alone).
  The tally is kept every 2 s on the whole second and a cap to the tenth: a cap recorded after that reading and before the position's second is
  out was in the position's stand and not in its lead. Where there is one, both tallies are read at the position's own second with the cap landed
  (the stand its new holder's, the capped flag no longer in hand); every other reader of the lead is as it was. Development set: 291 of 6,933 plays
  move, in `flag_lead` and `lead_band` of a position alone (220 at the play's own second, 138 of them to another band, 200 holding the stand they
  have just taken; the rest in the position 60 s before or at the second a play is told); none gone, none new; 323 Classic rows pass. Men v RACK
  0:51: RACK holds the stand it has just taken and is half a flag up (0.69), where the card said flags level (-0.33).
- **Fault (i), a second runner who stops short of his spawn: rebuilt, and landed on `round2-reading` on his word (R-960; 2026-12-01, night).**
  What is built: `run_starts` reads a runner whom the last leg leaves with neither a set-off nor a wait through a stop he made alone on his way
  home (apart from his team's main group, giving up less than an aggro bubble of the ground made), and `_flag_rows` reads a second player sent at
  the opening once the other team's flag is in as a decision of its own second, not as part of a double run from the gates. With both, his amended
  row f1-45cf-4 holds (RACK double run told from 0:29, the 0:51 cap said beside it) and HC v cope 0:30 ("HC stays") holds.
- **The rebuild (2026-12-01, evening).** As first built (5786a28) the stop reading over-reached on Men v hold 10:12 (f1-572c-35, Classic): hold's
  Earth Ele, at home while Men fights in hold's pit, walks from one side of his own pit to the spawn at 9:44 (2,500 to 340 from it), steps away
  to 1,050 and takes the new flag at 10:02; his step away was read as a stop on his way home and the walk across the pit as a runner sent at 9:44,
  so Men's run of 10:12 became the answer to it. The root: going back for a flag is a leaving of the field, and that walk never left his base.
  A stop is now passed over only where the walk read back to (`for_good`) starts outside his own base and pit (`home`, the test `waited_back`
  already used; `place_at`); otherwise the last leg stands as it was read. No figure is added. Men v RACK 0:29 is unchanged (the Mes/A turns at
  the stand); Men v hold 10:12 passes.
- **Landed (R-960).** He answered that hold v RACK 3:04 is a RACK double run told from 2:28, as Men v RACK 0:51 is. `round2-second-runner` (a0dad23)
  is merged into `round2-reading`; in main's review key f1-d492-9 is amended in his words (its first check, a hold play starting between 2:58 and
  3:10, retired; the new one asks for a hold flag play over 2:28 to 2:54 that reads RACK's run as a double run with the Air Ele 2 its second
  runner) and f1-45cf-4's old auto check is retired, its open check closed. The development set and `review.py score` after the merge: 323
  Classic rows pass, none fails; `compare.py` against `round2-reading` 6cd2300 shows the same 140 plays in 20 of 82 matches as measured before
  (86 changed, 31 gone, 23 new, the play's `moment` aside; 69 more differ in `moment` alone, their place in the match). hold v RACK as it reads
  now: hold's play of 2:14 to 3:04, "RACK double run (first runner Rit/Para, capping the flag before; second runner Air Ele 2, back for this
  one); hold single run (Earth Ele)"; the play of 3:04 is gone. The play starts at 2:14, not at 2:28: `run_starts` reads the set-off from the
  first second of the walk home (the Air Ele 2 stands at the stand until 2:16, as hold's flag goes in, walks from 2:16 and is clear of his
  team's main group between 2:28 and 2:30), as it does in Men v RACK (0:29, clear of the stand area at 0:35). Decided by Claude, his to
  overrule: a double run is told from the first second of the second runner's walk home, not from the second he is clear of his team.
- **As measured before it landed (R-494).** Against `round2-reading` fa3aca7 on the development set: 140 of 6,933 plays move in 20 of 82 matches, the play's
  `moment` aside (86 changed: 35 split, 21 flag, 12 opening, 11 numbers, 3 boost, 4 pushes; 31 gone: 22 flag, 9 numbers; 23 new: 22 flag, 1
  numbers); the first build moved 177 by the same count (109, 41, 27). The review key: 321 Classic rows pass and two fail. hold v RACK 3:04
  (f1-d492-9): RACK's Air Ele 2 leaves the stand at 2:28, stands 40 outside the spawn's 800 from 2:42, RACK caps at 2:50, he takes the flag at
  2:54: the same shape as Men v RACK, where his row says "RACK single run (Air Ele 2)"; put to him, and left failing until he answers. The old
  auto check of f1-45cf-4 (a start in [45, 57]) fails because his amended reading now holds; it is retired in main's review key when the fix
  lands. History row c1-2 (Men v RACK 0:51, marked "partly" before 2026-11-15) no longer holds: reported, blocks nothing. Read through every
  stop, whether or not the last leg is a set-off by itself, twelve Classic flag rows fail: tried and taken out.

## The obelisk of Isle of Meditation: the check of `other_stand` (R-931; 2026-12-01)
- `Moments.flag_lives` sets `other_stand` on a flag put down within 400 of the Obelisk flag stand, with no enemy player on it, that gvg.report's flag
  object shows back at its spawn. That is his definition of a cap (R-931). Fun's three drops in Fun v hook 0e2a7988 are not read as caps (the flag is
  taken up again, never back at a spawn); his two caps are (True v Apes 366b75bc: put down 1:18, back 1:22; MBP v Dz ad347cfb: put down 0:32, back
  0:38). Nothing to change: no play moves.
- What the same reading counts on all 130 counted matches of the hall: 84 such caps in 61 matches, 46 of them inside the first minute (one in each
  of 46 matches, most at 0:27 to 0:40), 35 after 1:30. In 82 of the 84 the flag is back at its spawn within the second it is put down; only his two
  took four and six seconds, with the flag lying at the obelisk between. The specification's "2 caps in 80 counted matches" counted flags left lying
  at the obelisk, which a cap does not leave. Put to him with two matches to look at (HANDOFF, "Open for Denning"): R-931's count and R-937's
  "one line a cap" rest on it.

## R-947's check: do the faults found explain the gap (`execution.gap_check`, `say_gap`; `execution.py gap`; 2026-12-02)
- **What it reads.** `python execution.py gap <decisions file> <plays file> [--json out] [--top n]`. The decisions are the facts a decision's sentence is
  written from (`cases.usual_facts` of the Sentences lane, taken in read only from the worktree of `round2-sentences` 4c6a52d9, not merged: one row a
  decision with `rid`, `kind`, `team`, `foe`, `window`, `own.win_points`, `usual.win_points`; written by a scratch driver, kept in the sessions' shared
  notes folder, `r947/usual_all.py`). The gap of a decision is its own change in the chance of winning over its window (his times, R-984 to R-986) less
  the usual one of the same call in like spots, in win points. Its faults are the rows of the match's records inside the window (`GAP_LISTS`: a death's
  missed chances, the dying team's; a failed spike's, the attackers'; the triggers walked into, balling, Flail lock, a monk's cast caught inside a kill
  attempt; round 2's flag run, runner pushed, escape and split target rows where `side` is `fault`), the team's own and the other team's apart.
- **What it gives, by kind of moment.** The shortfall (the gaps under the usual, summed) shared between decisions with a fault on one of the team's
  deaths, with other faults only, and with none found, each beside its share of the decisions; the mirror for the surplus and the other team's faults;
  a least-squares fit of the gap on the net count of each kind of fault, with its share of the spread on the decisions fitted and on matches held out
  (`cache.fold_of`); each fault's win points and what it carries; then the largest moments under the usual with no fault of the team's found, `top` a
  kind, one a moment (overlapping windows of a match are one), each with its link and time, and said where the match ends inside the window.
- **No cut-off is set (R-465).** Every gap under the usual counts at its size; a fault counts whatever it cost. A fault row with no second or team, a
  decision with a result and no window, a match the decisions name that the plays file lacks: each stops the run (R-460). A record the plays file was
  run without is named in the first lines ("NOT in this plays file"); a decision with no usual result or no result read is counted and said.
- **Round 1's plays (run 46674645824, 1,015 matches; the win model's wide series; round 1's faults only).** 21,129 decisions, 20,158 read (534 with no
  result, 437 with too few like spots). All kinds: decisions with a fault on a death of their own are 16% of the decisions and hold 36% of the
  shortfall (mean gap -6.2); other faults only 48% and 39% (+1.1); none found 36% and 26% (+1.4). By kind the "none found" share of the shortfall:
  a flag in hand 7%, run again 18%, a flag run answered 19%, numbers 20%, the main fight with a split out 25%, the base res 31%, a split 34%, their
  boost 43%. The fit: the counts of faults account for 8% of the spread of the gaps (8% on unseen matches); by kind 14% run again, 13% a flag run
  answered, 9% the main fight, 8% a split and their boost, 5% numbers, 2% the base res. So the faults go with the gap in the right direction, and
  explain little of its size: his doubt (R-947) holds on today's faults. Most carried: a death with a missed prot (-1.1 a fault), a monk's cast
  caught inside a kill attempt (-3.5), balling (-0.24, by its count), a death with a missed interrupt (-0.9), Bull's Strike walked into (-0.8). No
  sign of cost: Flail lock, Harrier's Toss, Backfire, a spike with a strip unused (+0.7: the wrong sign).
- **The development set with round 2's faults (82 matches, 2,308 decisions read).** The same shape (none found: 36% of decisions, 27% of the
  shortfall); the fit 15% on the decisions and 10% on unseen matches; by kind it does not hold up unseen (too few decisions a kind). Of round 2's
  rows, "the flag run: not interrupted" carries most (-2.0 a fault, 221 found).
- **To know when reading it.** A fault on a death means a death, and the price counts a death: part of that group's gap is the death itself. Three of
  round 1's five largest no-fault moments hold the match's end in their window (the fall is the loss). The largest of all (One v Team 22:30, Dz v hook
  8:32, 96% to a loss inside 90 s with nobody dead) are to be looked at as a check of the price or the match end before they are shown to him.
- **Checks.** The development set: 6,936 plays, the same before and after (`compare.py`: 0 changed, gone or new); `review.py score` with main's
  key: 323 Classic rows pass, none fails. The "match ends inside" words were added after that run: they touch `gap_check`'s output alone.
- **Wanted from Sentences (its list):** `cases.usual_lines` records to carry `window` and `foe`, and `cases.py usual` to take every match, so the
  checkpoint runs the check from `cases.py usual --json` with no driver.
- **Decided by Claude (R-899):** the three groups (a fault on a death; other faults only; none found); net counts in the fit (the team's less the
  other team's); three moments a kind shown.
