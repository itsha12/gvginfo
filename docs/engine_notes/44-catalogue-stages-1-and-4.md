# Engine notes, section 44 (Execution, the build): The catalogue's stage 1 (a monk's chance), the skill tags, the stage 1 remainder, stage 4 (the ledger, pressure) (R-716 to R-766)

- The catalogue (`docs/EXECUTION.md`; R-716 to R-752), stage 1, first piece, built 2026-11-25 (`bundle-4` 45ad7cf). A monk's chance (`Forensics.chances`):
  looked for every tenth from `REACT_S` (0.2 s, R-716) after the first big hit (R-748) to `CHANCE_S`, the cast fitting before the outcome (the quarter
  second's margin of the first build is gone: the reaction replaces it), a spell's cast time doubled while he is Dazed (`dazed_at`), his own aftercast over
  (`in_aftercast`, `AFTERCAST_S` 0.75 after a finished spell, signet or ritual), and no spike on himself (R-747: `SPIKE_DMG` inside `SPIKE_S` from a hit on
  him, the spike's own line; said as "himself under a spike", a no chance like busy and out of energy). An interrupt on a spike skill
  (`execution.attempts`): only a skill on the defensive side of the approved list (`worth`, `data/model/interrupt_worth.json` on the branch, the words in
  `docs/EXECUTION.md`; a missing file stops the reading), where the cast took at least `REACT_S` and the interrupt's own time (`intr_time`, R-750: a spell
  its cast time, an attack half its activation or its weapon's swing, `SWING`), the interrupter off recharge, hands free and out of his aftercast 0.2 s
  after the cast began. How long a cast took is the replay's record of it (cast start to finish), never the skill data's cast time: checked on 14 matches,
  Hammer Bash and Crushing Blow finish in a median 0.5 s (0.8 with no attack speed boost: the hit lands halfway through the swing, as
  `knowledge/attack-timing.md` says), Dismember and Bull's Strike 0.4, Protector's Strike 0.1; a 1 s spell 0.5 on a half-cast; a Mesmer's Shame 1.1.
  Development set: 6,935 plays identical, 323 Classic rows pass. Of 1,619 deaths, 715 list a missed chance (744 before): an interrupt 383 (637), a prot 746
  (788), a heal 565 (617); a monk himself under a spike 5 times, busy 2, out of energy 57. In the attempt record, interrupt chances 1,695 (3,080) and
  taken 89 (115: an interrupt on a skill off the list is no longer counted either way). Not yet done: the check on unseen matches again (a full run and
  `cases.py attempts`: `FAULT_KINDS` stands on the old reading's verdicts until then); the strip missed listed on failed spikes (R-729, R-744);
  `into_ready` filtered by R-743. Found in the review of the catalogue (scratch scripts, not the engine; each to be read through the engine before it is
  used, R-707): damage rows carry no skill (0 of 3,466 in d1e4b578); a melee hit is a crit on 23% of hits on a player standing, 52% moving at both samples,
  65% moving away, a ranged hit 13% either way (87 matches); 11% of Mind Burn and 10% of Teinai's Wind casts hit two or more players (101 matches); 41
  skills that are not attacks or instant have no cast time in `data/skills.json` (the wiki sync's fault); `intr_kind` misses Disrupting Chop, whose skill
  data lacks "Interrupt" among its causes.

- The skill tags (`data/model/skill_tags.json`, `bundle-4` 37f10b4; stage 2, R-753 to R-765), checked 2026-11-27 against `data/skills.json`, the bars
  in `data/matches/` and the catalogue, before anything reads them. Holds: 577 ids, all PvP ids, names and types as the skill data; every cast time
  equal to the skill data's, the eight it lacks at 1.5 s (R-764); the scope as stated (876 matches from 7 September to 8 November, 571 skills on 4 or
  more bars, six more); every word inside the file's own vocabulary; the twelve rulings applied, but for Twisting Fangs (Deep Wound, no "cuts
  healing"). The interrupt reach agrees with `execution.intr_kind` and catches Disrupting Chop, which the skill data's `causes` lacks (the engine's
  reading misses it today): stage 3 takes the reach from the tags and keeps `CONDITIONAL` for what is thrown on demand. Lacking for stage 3: who a
  skill lands on (a block on the target and a hex on the attacker are both "stops damage" with area "target"; the skill data's `target` is empty for
  307 of the 577); a mark for a skill that raises the damage its user takes (Rule 25: Frenzy, Frenzied Defense, Primal Rage); R-738's snares marked as
  not checked. Lacking for stage 5: which area effects stay on the ground (Chaos Storm and Symbol of Wrath are "in the area", Lava Font "adjacent").
  Not in the file though the catalogue names them: Spell Breaker, Shadow Form, Obsidian Flesh, Earth Shaker, Mark of Pain, Sum of All Fears, Teinai's
  Prison (and Dolyak Signet and Seeping Wound, which Rule 23 drops). From 1 September, where the engine's matches start, 221 skills on a bar are
  untagged (476 of 120,606 bar slots, in 265 of 1,000 matches; 25 of them on 4 or more bars): an untagged skill is counted and listed by the run,
  never a stop and never read as doing nothing (R-460). The path stands (beside `interrupt_worth.json`; keys the in-game PvP ids). The file goes into
  `cache.DATA_DEPS` once a prepared reading leans on it.

- The catalogue's stage 1, the remainder, built 2026-11-27 (`bundle-4` 4af6a49; the tag file's commit is da11306 since that day, with Twisting Fangs
  given "cuts healing"). Failed spikes (`execution.fails`, kept as `flag_cost[rid].fails`; `python3 execution.py fails <report id> [m:ss]`; words
  `say_fail`): every spike that did not kill, with the attack's miss of a kind he rules by name (`RULED_KINDS`, the strip: R-729, R-744), read by
  `chance_tests` over the same seconds as X3 (a prot on the target at the first big hit, a strip ready and in range, none from 3 s before it to 1.5 s
  after); a strip that took a prot off in those seconds is said as good play, one that came later or took no prot off is kept apart as late and is not
  listed as a fault (the record does not say it was ready at the first hit). The check's result is said beside the fault (`ruled_check` reads the last
  `cases.py attempts` kept in `attempts_cases.json`; that report now names the ruled kinds and which read backwards). A strip is told from the
  reviewed tags where a skill is tagged (`execution.tags`, `is_strip`; a missing file stops the reading): the skill data lists what a skill removes
  without saying from whom, so Wearying Strike and eight other skills that spend their user's own enchantment read as strips (3 attempt records on the
  development set). Casts caught (`execution.caught`, `flag_cost[rid].caught`; `python3 execution.py caught <report id>`; words `say_caught`; R-743):
  a cast by a backline monk (by his bar) of a skill on either side of the approved list, interrupted, where the interrupt that stopped it (the
  replay's own interrupt record: interrupter and skill) was ready, in range and able to stop that kind of skill when the cast began. The measure
  `into_ready` counts these alone. Checked against the raw record on 14 matches (R-707): all 296 interrupted casts of listed skills by backline monks
  have an interrupt row; 257 had some enemy interrupt ready at the start, 217 the one that stopped them (the others were stopped by Lyssa's Haste,
  Shame already on the caster, a Hammer Bash knockdown or an interrupt that came off recharge during the cast: not this fault). Each play's record
  names its failed spikes and casts caught (`fails`, `caught`: own and their, places in the match's lists) and `say_faults` says them (R-745).
  Development set (82 matches): 6,935 plays identical, 323 Classic rows pass; attempts and deaths as before but for those 3 records; 690 failed
  spikes, a prot on the target at 103, the strip in time at 47, missed at 7, late or no prot off at 18; 1,375 casts caught, a median of 13 a match
  (Guardian 486, Blessed Light 326, Healing Burst 302; by Power Spike 441, Complicate 298, Power Leak 209); `into_ready` on 654 plays where it was on
  4,461. No full run (R-766): `FAULT_KINDS` and the check beside the strip stand on the old reading's verdicts until the run for stages 1 to 4. Still
  read from the skill data, for stage 3 with the tags: which strips are thrown on demand (a spirit, a well or a hex that makes enchantments expire is
  "ready" today), and `intr_kind`, which misses Disrupting Chop.

- The catalogue's stage 4, built 2026-11-27 (`bundle-4` c43c85a, on the tag file's d345505; R-731 to R-734, R-741, R-749): the ledger, the pressure attempt, question 3 by attempt, the
  even 8v8's row. No full run (R-766): the cut-offs and every count below are the development set's (82 matches) and are read again at the run for
  stages 1 to 4.
  **Health in points** (`Forensics.max_health`, `health`, `sample`): the weapon set in his hands (gvg.report's figure for each set) plus 4.8 a point of
  morale or death penalty as it stood before that second (a death's own 15% is recorded at the death) less Deep Wound (a fifth, at most 100). Checked
  against the maximum in gvg.report's recaps (R-707): within a point at 84% of 2,171 recaps, within a weapon set (30 or 60) at 91%. A first reading
  (the set times 1 + morale, the death's own penalty in) was within a point at 15%: found by setting the two side by side.
  **The ledger** (`execution.ledger`, on every spike and pressure attempt as `ledger`, on every death and failed spike; words `say_ledger`): health at
  the start, what landed (hits by their players, by their NPCs, degen from every source, Deep Wound's cut), what was healed, health at the end, and
  `unread`, what the parts leave over, kept and shown (R-460). Read between two of his samples (the last at or before the attempt's first hit, the first
  at or after its outcome; his death where he died). Found on the way: (1) healing rows are heals as cast, overhealing in (a first sum left a middle
  +600 on a player healed to full): what landed is read by walking hits and heals in order from his health at the start, a heal filling him no further
  than his maximum then, the rest kept as `overhealed`; (2) Deep Wound gives its health back as it ends: without that, attempts with Deep Wound on a
  player who lived were a middle 30 to 77 over; with it they balance. The sum balances within 25 points on 64% of 1,002 spikes and within 60 on 88%
  (pressure attempts 66% and 86%; deaths by spike or pressure 92 to 93% within 60). Not in the replays: what never landed. `stopped` is gvg.report's
  recap of the death or the survived spike (`_recap`: its own second lies a middle 2.7 s after our first big hit; 1,006 of 1,034 spikes have one, 785
  of 1,778 pressure attempts), by prot, with attacks blocked; None where it has none, never nought. Its credit is small: nought on 72% of spike recaps,
  Reversal of Fortune a middle 50, Shielding Hands 45, Guardian 0 (a block is scored at 36 and Aegis, Protective Spirit and Aura of Stability at
  nothing, as section 43 found). `off_shield`: what landed off his shield set while not casting and what a shield would have stopped of it.
  As it fell: spikes that killed, a middle 465 health at the start, 554 landed, 22 healed; spikes he lived, 500, 625 landed, 535 healed.
  **The amount beside a missed chance** (R-734; `_amounts`, `Exec.per_use`, words `say_amounts`): what a cast of that skill gave that player on
  average this match, from gvg.report's summary: a monk's prot or heal as `casting.py` reads it (healing landed with Divine Favor, and prevention), an
  interrupt's worth as the damage a cast of the skill that went off did for its caster (`data/matches`; checked, R-707, on 14 matches: a player's
  total is the replay's own hits, middle ratio 1.00; skills hold a middle 55% of it, the rest plain attacks), a strip's as what the prots on the target
  stopped in that attempt (the recap). Aegis, Protective Spirit and Aura of Stability are said as not measured, never as nought (R-704 c). 1,507 of
  1,526 faults on deaths carry one. A limit to say whenever one is shown: these are averages of every cast, and gvg.report's prevention is low, so a
  prot reads as 20 to 60 where his own example was "about 300". The root reading would work out from each prot's text what it stops of the hits that
  did land (Protective Spirit's cap, Shielding Hands' cut, Reversal of Fortune's one hit, a block's half): not built.
  **The pressure attempt** (`Forensics.danger`, `death_start`, `killed_from`; `execution.pressure`, kept as `flag_cost[rid].pressure`; `python3
  execution.py pressure <report id> [m:ss]`, words `say_pressure`): a player at or under DANGER_HP (175) health at successive samples for
  DANGER_KEPT_S (1 s) or longer with DANGER_FIRE (90 in 3 s) landed on him by the enemy, hits by players and NPCs and degen that is theirs or
  nobody's. It starts at the first sample that finds him at or under the line (no earlier than the run of hits it is told from), and ends at his
  death, at the first sample above the line, or 6 s after the last thing landed (left alone); two on a player less than 6 s apart are one. Shaped as
  a spike's record (`prots_cast`, `heals_cast`, `missed` from `Forensics.chances`, the clock from its start as from a spike's first big hit, R-748).
  One begun inside a spike's own reading is that attempt going on (`after_spike`) and is counted in nothing. The cut-offs are from the data (R-741;
  `cases.py pressure <plays file>`, kept in `data/model/pressure_cases.json`, which also says whether the engine's constants still follow from its
  table). Claude's rule, his to correct: an attempt should be as dangerous as a spike, so of the lines "for a while" allows (a second or longer) at
  which a player dies within 8 s at least as often as a spike kills (33.3%), the one that holds the most deaths with no spike: 1,604 attempts, 34.9%
  dead within 8 s, 48.1% of the 1,275 deaths with no spike. Health in points beat health as a share at every line; a single sample under the line
  (no "while") holds more deaths but is ruled out by his words. As built: 1,778 attempts, 177 of them a spike going on; of the 1,601, 612 killed
  (38%), 941 escaped, 47 left alone; a middle 3.1 s. Killed: 140 health at the start, 180 landed, nothing healed; lived: 143, 91 landed, 203 healed.
  **Deaths** (R-749; `execution.deaths`, `forensics.death`): `Forensics.killing_burst` (the heaviest 2 s) is gone. A death by spike is read as before;
  a death with no spike from the pressure attempt that killed him (`kept` true); one that is neither, from the first thing the enemy landed on him
  after the replay last found him above the line (`death_start`; 2 s before the death where nothing is recorded). Of 1,619 deaths: 344 by spike, 613
  kept in danger, 662 neither. The 662 are players already hurt (a middle 232 health, quartiles 190 to 338) finished with a middle 195 landed in 1.4
  s: under the spike's 400 and too quick to be "kept". Put to him (is a burst that takes most of a hurt player's health a spike?); nothing changed
  (R-465). Deaths with no spike listing a fault: 405 (486 on the heaviest 2 s; a prot 311 from 406, a heal 269 from 300). 113 deaths have nothing
  landed in the record and mostly no recap (39 list a fault): `say_ledger` says the record does not tell what killed him; whether a fault should be
  listed there is his (asked before, section above).
  **Question 3 and the enemy's credit** (R-732, R-733): each play's record names the attempts made inside it (`attempts`, `pressure`: own and their,
  places in the match's lists). `asks_q3`: where the play's job is to kill, and on every numbers advantage from the side that has it whatever its
  call. `say_q3` lists every attempt with its sum; `credit` and `say_credit` say apart what the defence did in time (prots, heals, interrupts) with
  what was stopped and healed; `say_faults` and `say_fail` carry them. Of 2,166 plays with the job to kill, 664 made a kill attempt of either kind
  (numbers 47% of 366, splits 29% of 1,207, flag plays 25% of 453, boost plays 21% of 140): for most, the answer to question 3 starts with "no
  attempt was made". Whether that is itself a play-level fault (R-745) is his.
  **The even 8v8's row** (R-731; `execution.even_rows`, kept as `flag_cost[rid].even`; `python3 execution.py even <report id>`, words `say_even`):
  all sixteen alive in one fight (`Moments.fights`), no stand-off (R-405), JOIN_S (12 s) or longer with one missed reading allowed; the seconds
  inside a play of either team are that play's (a fight is told once), so a row is the part no play covers, itself 12 s or longer (`under` names the
  plays that took the rest). Both teams by `Exec.side` with the objective to kill, and question 3 for each. Sixteen stand in one fight for about a
  quarter of a match; a quarter of that is under no play. 74 rows in 32 of the 82 matches, a middle 24 s; 158 kill attempts and 36 deaths in them.
  "8v8" is read to the letter (his to correct: 7v7 with both runners away is no row). No decision, no card, no test (R-557).
  Development set: 6,935 plays identical to 4af6a49 (`compare.py`), 323 Classic rows pass; beside the plays only the deaths with no spike moved
  (1,127), the rest gained keys. Also mended: `cases.py execution-say` stopped on any play where a measure added since X1 stood out (no words for 23
  measures in `EXEC_SAY`; it now says the measure's own). Not done, for the full run: the chances on a pressure attempt checked on unseen matches
  (now possible: 989 lived), `cases.py attempts` and `execution` again, `execution_rows.json` (the Execution view shows none of this yet).

