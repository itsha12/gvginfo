# Section 44, round 2: execution beyond kills and deaths (R-908 to R-937)

Build notes of round 2's Phase B, on the branch `round2-reading` (not on main until the round lands in one piece, R-898). The specification is
`docs/opus/execution-round2-draft.md`; its section 6 is the order. One part a step, in the order built.

## Running the engine on his computer (2026-12-01)
- Python 3.12.10 for his account (winget, his yes), the Train batch's packages in `.venv` of the Reading worktree (`.github/workflows/train-requirements.txt`).
  Set `PYTHONUTF8=1` and `PYTHONDONTWRITEBYTECODE=1`. The development set reads in two minutes on its twelve cores.
- `moments.py all` stops for ever on Windows once every worker has read four matches (the pool's `max_tasks_per_child=4` does not start new workers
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
- **Not read as he read them, and why.** (a) "Removed quickly" at 1:12 and 2:11 and "late" at 2:43: the record holds the wait from the first chance
  to the removal (1.4 s, 4.9 s, 6.2 s) and calls none of them late or quick: where the line lies is put to him (the usual wait on the development
  set is 2.1 s; nine removals in ten come inside 6.2 s). (b) The good Aura of Faith of 3:47: a prot ahead of a burst is read only on a kill attempt
  he lived through, and the burst it stopped never reached the size of one; to be read with step 3 (the runner pushed). (c) Empathy at 2:32, the
  Dervish on the pushers, Energy Surge on the pushers: step 3's (3.2). (d) Positioning at 3:37 and the flag dropped at 3:53: round 3 (R-923).
- **Rows the reading adds that he did not name**, for his mark at the checkpoint: Pin Down at 1:11 not interrupted with Complicate up (the Ranger
  1,180 away); the Stand Mes's Mind Wrack at 2:28, 2:48 and 2:57 and Energy Surge at 2:26 (the runner down, RACK's Stand Mes with Power Spike in
  range); Pin Down at 3:29 with RACK's Stand Mes's Complicate in range; Life Sheath ready on the Prot and never cast on the Cripples of 3:16 and 3:30.
- The development set: 2,135 rows on 489 runs. Faults: 733 not interrupted (613 of them a spell, Mind Wrack 157, Energy Surge 102, Shatter
  Enchantment 90; 83 a snare, 37 a knockdown; the runner's own interrupt among those ready in 328), 59 slowed with a chance and no removal, 61
  knocked down with a prevention ready. Of 261 slowed stretches 142 were taken off by a removal, half inside 2.4 s. Of 214 knockdowns on a runner 99
  are "Coward!". The check on unseen matches (does a chance taken go with the flag arriving sooner) is the trial's.
- Decided by Claude (his to overrule): a snare or a knockdown not interrupted is a fault only where the Cripple, the hex or the knockdown came of it;
  each skill is its own chance, whatever else the same interrupt could have stopped that second (he faults Pin Down and Energy Surge of 2:42 both);
  a spell at the runner is a chance only if it is a spell on the list of skills worth interrupting (Burning Arrow, an attack, is not asked); a monk
  whose removal took another condition by the record is no chance on that stretch; a slow that began before the pickup is not this run's; a bow
  attack lands inside 2.5 s; who is "on" the runner for his own interrupts is the push record's players without their backline monks, or anyone who
  landed something on him in the 10 s before.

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
