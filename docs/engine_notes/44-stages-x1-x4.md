# Engine notes, section 44 (Execution, the build): Stages X1 to X5 as planned: the window, the kill attempt record, stage X3's cases, stage X4's death lines (R-701 to R-715)

- One reading, `execution.py`, for both teams; the death accounts in `forensics.py`. Stages X1 to X5 as in the plan.
  What the old engine carried that the record lacked on 2026-11-24 (from `learnednodes.EXPECTED` and
  `knowledge/model.md`): spike spread, casts while Dazed, Blind split by frontline and defensive, the right hex,
  strip value and best target, control on a runner, escapes in a collapse, the burst inputs of kill conversion.
  `lnrows.py`, `eventlayer.py` and `causalchain.py` imported `tq.py`, which retires at the close.
- Stage X1, built 2026-11-24 on `bundle-4`: the window is the whole play (R-710; `HOLD_FIRST_S` keeps a hold's first
  20 s as `first` for R-621, read by `cases.py execution` section D); `MEASURES` gains `spike_spread` (the middle
  spike's spread of big hits, from the event layer's spikes), `spikes_on_healers` (no direction until X2 reads it
  against the job, R-709), `dazed_casts`, `blind_front_secs`, `blind_def_secs`, `strip_right`, `strip_value`,
  `hex_right` (the event layer's records valued against what was in range, `eventlayer.valued`, now applied in
  `Exec`), `cripple_secs` (control on a runner) and `escapes_ready` (speed and escape skills off recharge at the
  start). `lnrows.py`, `eventlayer.py` and `causalchain.py` read `events.analysis` and their own values loader, never
  `tq.py` (`ask.py` and `learning.py`, report layer, still do: rewritten or retired at the close). Development set:
  6,934 plays identical, only `flag_cost[rid].execution` moved (82 matches); 323 Classic rows pass. Not yet built
  from the old nodes: the burst inputs of kill conversion, which belong to the attempt record (X2).
- Stage X2, first piece, built 2026-11-24: the kill attempt record, `execution.attempts(E)` (kept beside the plays as
  `flag_cost[rid].attempts`; `python3 execution.py attempts <report id> [m:ss]` says each in sentences,
  `say_attempt`; `cases.py attempts <plays file>` the first look). Every spike of both teams (`events._spikes`: 400+
  on one player inside 3 s) is read to its own outcome (R-710: his death, or 8 s, `ATT_AFTER_S`). The package
  (R-708): spread and share in the first second (`events._landing`), strips on him by the spiking team from 3 s
  before the first big hit (`ATT_BEFORE_S`) with the first one's lead and whether a prot came off, pressure on his
  team's backline monks (interrupts, knockdowns, Dazed at the first hit) with its lead, prots up on him, prots and
  heals cast on him with their offsets. Missed chances (R-713, `MISSED_KINDS`): defence prot and heal (a monk with
  one ready, in reach, at a half-second moment within `CHANCE_S` 1.5 s of the first hit at which it could still land
  a quarter second before the death; casting on another player under `PRESSED` 250 in 2 s is busy, R-711, and only
  counted busy if he was so at every moment; out of energy, R-681, no chance); defence interrupt (each spike skill
  cast on him that went off with an interrupt of ours ready, in range and able to stop it: `intr_kind` reads each
  interrupt's own text for spell, attack or any action, and leaves out those thrown only on a condition the
  thrower does not choose, `CONDITIONAL`; `intr_range` melee 250, bow, else cast range); attack strip (a prot up, a
  strip ready and in range, none came); attack pressure (an interrupt able to stop a spell ready on one of their
  monks in reach of him, none landed on their monks). Every row carries who had what ready.
  First look on the development set (74 matches, 1,034 attempts, 33% killed; a report, nothing tested): big hits
  within 1.0 s killed 47%, 1.0 to 2.0 s 27%, over 2.0 s 25% (R-701 reads as he says); a heal ready and nobody
  healing within 1.5 s, 77% killed, healed 18%; a prot, no chance at all 51%, missed 30%, missed by one and taken by
  another 16%, taken 32%. Strips and pressure on the monks go with fewer kills and an interrupt missed with fewer
  than none possible (29% against 50%): both mark the situation (strips come on protted targets; no interrupt
  possible means interrupters dead or away), so X3 compares only like with like. Busy at every moment: 0 times.
  Development set: plays identical, only `execution` and the new `attempts` moved; key as before.
- Stage X2, the rest, built 2026-11-24 (the stage is complete):
  Each attempt carries `state` at the first big hit, what the old kill conversion node read (health %, maximum against
  normal from death penalty or morale, his healers in range, hexes on him, distance from his main group): context.
  One reading of a monk's chance (R-703, R-711, R-713): `forensics.Forensics.ready`, `busy`, `chances` (`CHANCE_S`,
  `PRESSED` live there), used by the attempts and the death accounts. `is_prot` and `is_heal` there too: a heal is no
  prot (Shielding Hands) and does not heal only on a removal (Dismiss Condition out, Blessed Light in, by which comes
  first in its text). The death account gains `healed` (healing landed from the start of the killing burst, and the
  heal or prot chances missed), `recap` (gvg.report's recap beside our reading: its healing by source, prots up,
  interrupts, knockdowns) and `monk_casting` (each of his team's backline monks' whole-game casting efficiency,
  placed as R-704; context, never why he died). `flag_cost[rid].casting` keeps every monk's row beside the plays.
  `execution.py` gains: `intr_tried`, `intr_missed_share`, `intr_slow_share` (gvg.report's attempts, R-639); on an
  attempt, an interrupt thrown at a spike skill that missed is told with gvg.report's read of why; target choice
  against the play's objective (R-702, R-709): `objective(p)` from the job's words (to kill, offence; to hold,
  survive, delay, keep busy, reach cover, or a team held in its base, defence; anything else none), `disrupt_right`
  (knockdowns and interrupts on their backline monks when killing, on their non-healers when holding) and
  `dmg_on_front` (damage on their frontline when killing); the record keeps `objective`. R-712: `spike_kill_share`
  (conversion), `res_tried`, `res_first_s`, `res_stopped_share` (a res cast is any cast on a dead team mate: the
  replays record no resurrection), `ground_back` (the group's walk towards its own pit over the first 20 s, no
  direction), `water_share` (of the time in a labelled flag stand area, the share in labelled Water; Druid's Isle,
  median 0.71 to 0.79 a match on the development set, R-314).
  Checked against the raw record (R-707, 40 matches): 2,006 of gvg.report's 2,011 interrupt hits are interrupts in
  the replays (its 1,309 misses are new); 680 of 821 deaths have a recap, every one on a replay death, 92% of its
  prots on him in the replay; 79% of its strip links match an enchantment ending in the replay (ours stay the source).
  The flag left lying (R-706): `run_starts` gives `sent_off`, and `jobs` starts the run there: walked back from the
  take-up while the taker drew nearer the flag (as `nearer`) and was apart from his main group; only where a team mate
  takes up a flag another put down (R-581, "sent for"); under `SENT_MIN` (600) walked, at the take-up. Built so after
  five Classic rows failed on a first reading that walked back through his team's own movement (hold v Men 5:15, Men v
  NwAy 8:19, hold v RACK 16:43 and 24:45, 옷옷옷옷 v hdm 7:29); the carrier taking up his own flag is Claude's reading of
  "sent for", his to correct. 옷옷옷옷 v RACK: RACK's run now starts 6:14 (his Visible row holds). Development set: 323
  Classic rows pass; 51 flag runs start earlier (median a few seconds), one history row no longer holds (cope v Team
  2:43, marked wrong before the fresh start).
- Stage X3, built 2026-11-24/25 (R-714, R-715 ruled first): `cases.py attempts` sections G and H, `cases.py execution` section C (`x3_*` in `cases.py`; kept
  in `data/model/attempts_cases.json` and `execution_cases.json`). Full run 2026-11-25 on the timed record: 33,089 plays identical to the run before, only
  `attempts` moved; 323 Classic rows pass. Found on the way: the attempt record read taken against missed over different seconds (a spike that kills ends at
  the death, median 1.7 s; one that fails is read 8 s), so strips and interrupts on the monks piled up on failed spikes; the record now keeps each strip's,
  interrupt's and knockdown's time (`strip.at`, `pressure.interrupts_at`, `knockdowns_at`, `at` on interrupt chances) and X3 reads taken and missed only to
  `CHANCE_S` (1.5 s) after the first big hit, a part done later kept apart as late. 78 counted matches have no attempt: no 3 s burst on one player reached
  400 (the damage record is whole; their deaths come by pressure on players already low, read by the death accounts), not a failed reading.
  Missed chances (5,317 attempts, 486 matches): like with like = killed less the kill expected from the situation at the first big hit alone (target,
  prots on him, health and ceiling, healers in range, hexes, distance from his group, attackers), the expectation fitted without the attempt's group of
  matches. Prot passes (taken 21% killed, missed 33%; -10.9 points, -13.1 to -8.3; 9 of 10 groups), heal passes (-43.0, 10 of 10), interrupt on a spike
  skill passes (-17.8, -28.4 to -6.4, 8 of 9; only 36 cleanly taken); strip reads backwards (-8.8, 3 of 10: never a fault, R-285), pressure on his monks
  fails (-2.5, -6.5 to +2.0). The together window (R-708): no lead of the strip or the first interrupt on the monks shows a gain against it ready and not
  done; strips of a prot before the first big hit are almost never seen (26), so no window is measured yet. The bar (`X3_BUT`): range clear and the right
  sign in every group but one, set against the same test on records shuffled among plays of the same kind (with a 7 of 10 bar 92 measures passed against
  9, 26 and 14 shuffled; with this bar 49 against 1, 3 and 4, win points only). Measures, both outcomes (win points and net kills 90 s on): 132 pass, 2,
  13 and 9 on shuffles; 111 read backwards, about as many as the shuffles give (36 to 52 on win points), so most backwards readings are noise, not
  reactions. `spike_kill_share` and `dmg` against net kills come close to the outcome itself: X4 says them as context, never as a fault.
- Stage X3's remainder, built 2026-11-25: a play's own outcome (`cases.exec_own`, kept on each case of `exec_cases` as `own`; `cases.py execution` section
  C2, `x3.own` in `execution_cases.json`), said from the side of the team making the play: a split holds when nobody on it dies (R-517, R-523; the
  attacker's row) and the defence's side of the same seconds is a split player killed; a push on a flagger stops their flag and the flagger's team gets it
  in. Only the rows whose job it is: no change inside a split fight (R-511), no main team's row, no push team (R-487), no split nobody defends from the
  defence's side, no Shadow of Haste run (R-456). Same bar, counted apart from the two general outcomes (which read as before: 132 pass, 2, 13 and 9
  shuffled): 30 pass against 5, 2 and 3. A split loses nobody in 86% of 1,707 plays: of its own measures only `into_ready` passes (casts into a ready
  interrupt, -10.0 points, 9 of 10) and 13 read backwards (its damage, knockdowns, kiting, strips: a split that fights is a split being fought, never a
  fault, R-285); 14 of the defence's pass against it (damage -22.9, interrupts on its healers -32.5, knockdowns on a casting player -18.6, Cripple -11.2,
  interrupts thrown late +13.3). The defence kills a split player in 17% of 1,501 plays: 11 of its own pass (damage +20.3, interrupts on the split's
  healers +29.4, knockdowns on casting +23.7, strips, drain, Cripple, interrupts thrown late -18.4). A push stops their flag in 22% of 655 plays: the
  pushers' damage against their usual passes (+14.4), their Cripple reads backwards (a long chase); of the flagger's team's own measures none passes for
  getting the flag in (79%), only the pushers' damage against it (-13.2). Damage on a split or a flagger is close to the outcome itself, as `dmg` is to
  net kills: context, never a fault.
- Stage X4, built 2026-11-25 (`execution.deaths`, `death_lines`, `say_death`, `say_faults`, `chance_tests`, `FAULT_KINDS`; `python3 execution.py deaths
  <report id> [m:ss]`; `cases.py execution-say` prints each play's faults under what stands out). All three checked kinds are the defence's, so by R-714 a
  fault is listed only where a player died: `flag_cost[rid].deaths` keeps every death of a player with the chances his team missed, and each play's
  execution record names the deaths that fell inside it (`deaths.own` for its own players, `deaths.their` for the enemy players it met: places in the
  deaths record). On a spike that killed, from its kill attempt: a prot, a heal (the monk's chance in the 1.5 s from the first big hit) and an interrupt on
  each spike skill cast from 3 s before the first big hit to 1.5 s after it; on a death with no spike (under 400 inside 3 s), as the death account reads
  it: a prot and a heal from the start of the heaviest 2 s on him (`Forensics.killing_burst`), no interrupt (the chance is defined on a spike's skills). A
  kind a team mate cast in time is no fault and is not listed against the monk who held back (R-715: `Forensics.taken_in_time`, the same seconds as on an
  attempt; the death account's `healed` answer now drops it too). Busy on a player under pressure (R-711) and out of energy (R-681) are said as no chance.
  `chance_tests` is the one reading of taken and missed (X3's test in `cases.py` and the faults listed both call it); `cases.py attempts` stops with an
  error when its verdicts and `FAULT_KINDS` differ (R-460). The record holds what was there and no sentence; the words are `say_death`.
  Found on the way: the losing team recorded dying all at once as the match ends (`Moments.over`) was read as deaths, and a spike in the last 8 s as a
  kill: both left out now (2 of 1,836 kills in the attempt record; X3's verdicts as before: prot -10.9, heal -43.0, interrupt -17.8).
  Full run 2026-11-25: 33,089 plays identical, the execution records identical but for `deaths`; 323 Classic rows pass. 10,218 deaths in 564 matches: 1,834
  on a spike, 8,384 with none; 4,978 with a missed chance (1,397 of the spike deaths, 3,581 of the others; a prot at 3,785 deaths, a heal at 3,001, an
  interrupt at 1,077); busy 5 times, out of energy 286; 1,035 deaths fall inside no play. On the development set, the interrupt faults by the spike skill:
  463 on a cast of a second or more, 24 of half or three quarters of a second, 31 of a quarter second, 114 on an attack skill; 70 of 1,405 prot and heal
  faults are by a monk who himself died within 3 s of the burst's start. Both put to him as GvG questions, neither changed (R-465).
  Not tested on its own: a chance on a death with no spike (every such player died, so there is no taken-and-lived to set it against); the kinds were
  checked on spikes, and R-714 lists them in the death accounts: his marks on the Execution view are its test (stage X5). 626 of the 10,218 deaths have
  no hit recorded on the player in the 20 s before (degen, which the replay records as no damage, or life steal): the burst is then read from 2 s before
  the death, and 170 of them list a chance (Men v NwAy 14:35, the AoB Derv). Put to him with the rest; not changed (R-465).
  The Execution view (`tools/golden/review.py execution <plays file> <main>/data/model/execution_rows.json <report id> ...`; the site's Model > Game
  review > Execution; his marks to `execution_row_marks.json`): each death told once, under the shortest situation that holds it, the others named on its
  row; beside the situation, as context, each side's share of spikes that killed and its damage. Set out: Men v Crew (51683de9), RACK v hdm (d06ef3c7),
  Men v NwAy (c19f13e3): 46 deaths, 31 with a missed chance.

