# Engine notes, section 44 (Execution, the build): His marks actioned: Men v Crew, RACK v hdm and Men v NwAy, R-839 to R-842, balling, Shadow Shroud, the sum, his two reading changes (R-811 to R-862)

- **His marks of Men v Crew actioned (2026-11-27, night; R-811 to R-820; `bundle-4` c477e8c).** `Forensics.chances` rebuilt at
  the moment of a chance: a hex or a disable is said only of a skill the monk could otherwise have cast then (in reach, in time, off
  recharge, hands free); where none applies and he was in reach with a skill off recharge, the row says there was no time (`no_time`:
  `fast`, the time to see the hit and the cast longer than the player lived; `hands`, a cast begun before he could have seen it, and
  its aftercast). Shield Guardian is an enchantment like any other under Shadow Shroud, and `cast_on` no longer counts it on a
  Shrouded player. `_disables` reads nine more skills by their own text (`DISABLE_ON_INTERRUPT`; after the skill's recharge where the
  text says "additional"; Power Lock and Complicate are left as built), Diversion bars every skill (`barred(..., "skill")`), and
  Arcane Thievery and Arcane Larceny are kept apart (`thieved`: the record names no spell). `intr_time` adds `ARROW_FLIGHT_S` 0.2 to a
  bow interrupt. On an attempt: the interrupter's energy (no chance where gvg.report's model has him out), who landed an interrupt
  (`by`, `done`), every spike skill cast (`spike_casts`), and a player who landed one or threw and missed comes off the other casts'
  chances. `prot_would` counts Divine Favor only where the walk shows the prot itself healing. `monks_at` lists only monks in reach,
  with the seconds each hex or disable was on them. `death_rulings` (on the death alone, so the checks of `cases.py attempts` on
  attempts are untouched by it): the prots and heals that fall short dropped (`short`), two skills a monk, `in_reach`, `nearest`,
  `too_fast`, the set's `held_s`, `shield_saves`, `stripped` (with `prot_would` from the strip for a prot), `hurt_before` (hits from a
  cast aimed at a team mate, inside `AREA_LAG_S` 1.2 s of it, on a burst). `death_lines` rewritten in the match report's wording.
  Tested on his fifteen marks (each comment answered in the row as rebuilt) and the development set: 6,935 plays and the moments
  identical to the digest of ccd0a55, 323 Classic rows pass. Of 1,619 deaths: a prot fault on 455 (524 before), a heal 358 (368), an
  interrupt 147 (155); 112 with a prot or heal dropped as short; too fast 57; no other monk in reach 608; an enchantment stripped on
  390, a prot on 149, of which 65 would have saved him had it stayed; hurt before a burst by area damage 20; an interrupt landed 6,
  thrown and missed 16; Arcane Thievery on a monk 25. **Found, not built**: balling (Rule 7) reads the hits of one cast on several
  players inside 0.15 s of one another, but the record sets Invoke Lightning's hits on its other targets half a second apart each
  (Men v Crew 1:57.7 to 1:59.6), so they are missed: to be measured on the development set before `BALL_S` is touched. "Sufficient
  energy" of an interrupter is the model's where it reads him; Lyssa's Assault has no length in its text the parser reads.

- **His marks of RACK v hdm and Men v NwAy actioned (2026-11-28; R-822 to R-830; `bundle-4` 805b894, then 90223ed on his rulings).** Ten deaths of RACK v hdm
  and 12 of Men v NwAy's 21 marked (14 correct, 5 partly, 3 incorrect), filed in the review key (set x1).
  **Cast times** (`forensics.cast_s`, the one reading): the skill data's activation, and the tag file's `cast_s` where the skill data has none
  (nine tagged skills, each 1.5 s: Shield Guardian, Ethereal Burden, Lava Font, Ice Spikes, Vapor Blade, Kitah's Burden, Smoldering Embers,
  Sum of All Fears, Obsidian Flame; a skill with neither stays instant, and no interrupt reads differently). Until now `_act("")` read them as instant, so Shield Guardian was a chance inside a 0.6 s burst and left
  no aftercast. Checked against the replays (R-707): of 4,092 finished Shield Guardian casts on the development set 2,775 took 1.4 to 1.6 s
  and 1,261 a half cast of 0.7 or 0.8. `has_aftercast`, `chances`, `prot_would`, `saves`, `intr_time` and the strips read it.
  **A heal that comes later** (`forensics.heal_after`, from the skill's text): Patient Spirit heals 2 s after it lands; Vigorous Spirit and
  Watchful Intervention only as something sets them off. In `saves` such a heal gives its caster's Divine Favor with the cast (his rank in
  gvg.report's record; nothing where it has none) and the rest of what a cast of it gave on average only where it comes before the death
  (`later`, `after` on the amount); `_sum_walk` takes a heal in parts. Checked (R-707): on the set Patient Spirit's later heal row comes 1.9
  to 2.1 s after the cast finished on 8,188 of 8,579 casts. Shielding Hands' end heal was read by its rule already (`end_heal`).
  **What a cast that landed gave** (`landed_casts`): the heal rows name no skill, so a row is tied to a cast by time: the healer's rows on the
  target inside 0.3 s of the cast finishing, and for Patient Spirit and Shielding Hands his row inside `END_HEAL_S` 0.2 of the end the
  effects record gives that enchantment (`_effect_of`), a row at the finish of another of his casts on the target left to that cast.
  Checked against gvg.report's recaps (R-707), on the casts that fall whole inside a recap's 5 s, 40 matches: Patient Spirit within 5 of
  the recap on 17 of 23 (12 before: the Divine Favor alone), Shielding Hands 6 of 7 (2 before); the misses sit at the edge of the recap's
  window. On 25 matches 94% of Patient Spirit effects have such a row at their end; one stripped mostly has none, as its text says.
  `did`: Aura of Faith, which the recaps never credit, by its own rule: what landed while it was up times share / (1 - share), at its
  caster's rank or the usual one. `blocks` marks a prot that blocks: the recap's count of attacks blocked is said, or "blocking nothing".
  **A spell lost to Shame** (`Forensics.stopped_by`, `triggers`): `casts` keeps who stopped an interrupted cast and with which skill
  (gvg.report's interrupt record); the record names Shame where the hex made the spell fail. The trigger row is built from it and no longer
  from the hex in the effects record, which holds none where the hex landed and went inside one tenth. Checked (R-707): on the set the
  record names Shame on all 126 casts the hex told and on 47 more; 161 of the 173 are spells on an ally. `seen`: the seconds from the
  hex landing to the start of the cast (34 of 173 under 0.2 s, 84 a second or longer); `fault` only at 0.2 s or more (Rule 1; Claude's
  reading, R-826; replaced by R-830, below). On a death: `shamed`, a monk's prot or heal on the dying player lost to Shame inside the kill attempt (8 deaths).
  **Deep Wound left** (`removal_saves`): the sum walked again with the removal landed (his health and his maximum both rise by what Deep
  Wound took, then the removal's own heal: what a cast of it gave on average this match, else its caster's Divine Favor), from the monk's
  first chance on a grid of 0.1 s: lives, short by how much, the latest start. On the set's 159 deaths with it: 148 removals would have
  saved him, 7 not enough, 58 not told (the sum does not balance).
  **`prot_would`**: a prot does not stack with itself: while the same skill is on him from a team mate (the effects record) the missed cast
  adds nothing; and `death_rulings` drops a prot that would have stopped and healed nothing, told or not (R-812).
  **The sentences** (`death_lines`, `say_trigger` and `say_caught` with `plain`): no ruling number on a death's row; "Trigger Fault:",
  "Positioning:", "Context:", "Missed Deep Wound:" each on its own line; a burst's head with the damage inside 3 s; what was done for him
  one line a player, a prot's stopping said once after his last cast of it; "lost to Shame" under "Attempted, failed".
  **Every monk on his own at a death** (R-828, amending R-715; `bundle-4` 90223ed; first built behind a switch and held, then ruled: "Go with
  B"). His question on the Mesmer at 6:15 of RACK v hdm: the Prot's Spirit Bond and Life Sheath were ready and unused, and were not listed
  because the 8 Monk's Shielding Hands had landed. `deaths` now lists every monk's chance of a kind whatever a team mate landed (`taken`
  still records it; the casts begun and not landed are said too), `death_rulings` keeps a prot only where it alone would have saved him
  (R-812), and a cast begun too late names what else of that kind he had ready at his earlier moment (`also_ready`, `began`). The kill
  attempts' own records are untouched: R-715 stands where the player lived. On the set's 1,619 deaths: a prot line on 512 (413 before;
  102 deaths gain one, 66 of them one that would have saved him), a heal line on 390 (354; 36 gain one, 27); 13 of the 46 deaths of the
  three marked games gain a line, three of them rows he had marked correct (RACK v hdm 7:07, 7:33, 7:44 the 8 Monk): said to him.
  **Shame, the fault** (R-830, replacing the reading of R-826): `seen` is the time from the hex landing to his cast stopping, a fault at
  0.2 s or longer ("only if monk could have cancelled"). Checked (R-707): 128 of the 173 casts stop in the tenth they begin (begun under
  the hex), 45 ran 0.1 to 1.1 s (under way as it landed, failing as they would have finished); 142 are faults, 31 are not.
  **The front line** (R-829): stays the most forward team mate in the fight who is no backline monk (the Hammer at 2:04 of Men v NwAy
  stood at 1,445 along the line, the Stand Mes 2 at 436, the AoB Derv at -124): not told from frontline characters alone.
  **Run** (82 matches, against 92de38e): 6,935 plays and the moments identical to the digest of ccd0a55, `compare.py` finds no play
  changed, 323 Classic rows pass; beside the plays `attempts`, `pressure`, `deaths` (all matches), `triggers` (31), `execution` (20) and
  `fails` (11) differ. Of 1,619 deaths: a prot fault on 413 (455 before), a heal 354 (358), an interrupt 147 (147), Deep Wound 159
  (159); Shield Guardian listed 80 times (171), Patient Spirit 118 (127), Vigorous Spirit 44 (68); too fast 67 (57); Shame rows 173
  (126), 139 of them faults; a landed cast with an end heal on 89 deaths; Aura of Faith said by its rule on 52. On the attempts the
  missed prot rows go 1,633 to 1,537 and the heal rows 660 to 652 (the cast time, and Shield Guardian's aftercast), so the checks of
  `cases.py attempts` are to be read again on the full run. **Run again at 90223ed** (R-828, R-830): plays and moments identical, 323
  Classic rows pass; against 805b894 only `deaths` (78 matches) and `triggers` (19) differ, the attempts not at all.
- **R-839 to R-842 built (2026-11-28, afternoon; `bundle-4` f7165b1, one bundled change; the development set only: a full run is wanted).**
  **A strip counts by what it took** (R-839, R-840; `strip_effective`): on a spike a prot taken before the first big hit, or a prot or a
  heal taken during it; on a burst a prot or a heal before or during it; whether the strip deals damage decides nothing (`STRIP_HITS` stays
  on each row as evidence). On the set's 1,034 spikes 296 strips stay effective, 64 no longer are (a damaging strip that took neither) and
  40 newly are (a strip dealing none that took a prot or heal during it); on its 1,944 bursts 552 stay and 117 no longer are. Section H:
  the row for a strip dealing no damage now reads "the strip that matters (R-839)", and a new evidence row sets a damaging strip that took
  neither against the spikes with no strip at all (on the set 23.4% killed against 37.7%, -10.9, reads backwards: not its like, the
  full run to say). A strip in time that took nothing that counts is said so on the failed spike (`say_fail`).
  **Kept by name** (R-842; `execution.BY_NAME`, by the names of the rows of section H): a spike's prot stripped before the first big hit
  and one of his monks knocked down at the spike print "kept by his ruling, R-842, whatever the groups bar says", carry `by_name` in
  `attempts_cases.json`, and say "READS BACKWARDS: to bring to him" where they do. `X3_BUT` is unchanged. A strip before a burst is not
  in the list (his words).
  **The spike thrown on the play's row** (R-841; `record`'s `thrown`, `say_faults`'s `threw`): each play's record names the spikes thrown
  inside it by its own players on the enemy it met and by them (places in `flag_cost[rid].thrown`); the row says how many, how many landed
  too little to be a kill attempt, and each into Aegis (`say_thrown`, six at most). **The time of death** (`died`, s against the first
  skill): section J's new row sets Aegis coming during a spike against the plain spikes whose target was still alive at the middle of when
  Aegis came, both read for dying after it: on the set 58 at 1.7% against 855 at 21.5%, -19.4 (-23.8 to -15.1), 9 groups of 9.
  **The attack's good play on a death by pressure** (`pressure`'s `good`, `monks_stopped(until=)`): a pressure attempt has no first big
  hit, so the monks' prots and heals for him that the attack stopped are read from 3 s before its start to its end; a death with no attempt
  of its own reads them the same way. On the set's 1,619 deaths 80 gain an "Enemy good play:" line.
  **A slip found and put right** (59c47b0): in `deaths` the `else` that reads a death with no attempt of its own had come loose from its
  `if`, so every death whose attempt held no `good` was read a second time by the other path. Nothing differed but the order of the casts
  in "Success:" (a kill attempt gives the prots before the heals, the death's own reading player by player): the order that moved "from
  one run to the next". `landed_casts` now returns them in the order they were cast, whoever asks; 67 rows of the set change in that
  order alone.
  **Run** (82 matches, against 59c47b0): 6,935 plays and the moments identical (`compare.py`: no play changed; the digest agrees on all
  82); 323 Classic rows pass; beside the plays `attempts`, `pressure`, `execution` (all matches), `thrown` (75), `deaths` (65) and `fails` (58)
  differ. Main's rows written again: eight change, seven in the order of the casts alone (RACK v hdm 7:33 the Prot, 7:44 the 8 Monk; Men
  v NwAy 5:15, 8:38, 9:20, 14:23, 14:35) and one gains "Enemy good play:" (Men v NwAy 4:35, the Stand Mes: Healing Burst stopped with
  Power Drain).

- **Balling reads a cast that strikes its other foes one after another (2026-11-28, later; R-847; `bundle-4` 4d3866c, with the full run at it; the commit after it puts a comment's figures right and holds the run's report).**
  **Measured first** (the development set, every finished cast of a tagged area skill on an enemy player, the caster's hits on other players
  set against the hit on the target; the damage rows name no skill, so a hit is tied to a cast by its caster and its time): Energy Surge,
  Lamentation, Mind Burn, Shell Shock, Lightning Touch and Meteor land on the others in the target's own tenth (Energy Surge 1,013 of its
  hits there, 3 to 13 in any tenth after). Invoke Lightning and Chain Lightning do not: of 1,326 casts that hit their target, 3 hits on
  another player in his tenth, 314 at 0.4 to 0.6 s and 111 at 0.9 to 1.1 s, 18 elsewhere in the 1.3 s; each of a spell's size (the
  middle one the same as the target's hit). Their text is "target foe and up to two other foes near your target are struck": the record
  sets each next foe half a second after the one before. Death Blossom's second strike (0.4 s) is its own hit and is left as it was.
  **Built at the root** (`balling`; `CHAIN_STEP_S` 0.5, `CHAIN_N`): no wider `BALL_S`, which would take in the caster's other hits. A cast
  whose text strikes "up to N other foes" is read at each of its N steps after the target's hit, inside `BALL_S` of the step, on players
  other than the target; `chain` on the row names the steps that landed on a player. A step is read without the one before it (a foe
  struck between may be an NPC or a spirit, which has no row here: 14 of 111 second steps on the set have no first). The count N is read
  from the skill's own text, never from a list of names. The words are unchanged (`say_balled`: "they stood within its reach, nearby").
  **Run**: the development set against the run before it (both made the same day, `compare` by key): plays, moments and every record
  identical but `balled` and each play's places in it, in the 18 matches with such a bar; 1,838 rows become 2,164 (Invoke Lightning 1 to
  261, Chain Lightning 2 to 68; no row lost, 2 gain a player); 323 Classic rows pass. The full run (564, no errors; 37 minutes on this
  machine): the digest agrees on all 564 (33,089 plays, 26,199 moments), 323 Classic rows pass, the self-check 6 times in 4 matches as
  before; balling 11,947 rows (nearby 7,008, adjacent 4,893, in the area 46): Energy Surge 4,100, a scythe attack 3,741, Lamentation
  1,310, Invoke Lightning 1,127, Mind Burn 578, Chain Lightning 451, in 147 matches with such a row. Main's `execution_rows.json` written
  again and the same row for row (its engine stamp alone moved): nothing written over his marks.
  **A late part of the spike against its own like** (`cases.py attempts`, section I; `_x3_diff_alive`; a report, no reading moves). The
  run at f7165b1 read the strip of a prot at 3 s or later after the first big hit as killing less (-6.2) and the first interrupt on his
  monks at 1.5 to 3 s and later the same (-5.1, -22.0). Opus's reading, checked and right: a part can land late only on a target who has
  lived that long, and it was set against every attempt with the part ready and not done, the targets dead inside a second among them.
  Now each attempt is set against those whose target was still alive when its own part landed (`s`, the first big hit to the outcome);
  the old figure is kept beside it (`plain`). On the full run: the strip +3.7 at 0.5 to 1 s, +4.5 at 1 to 1.5 s, +7.6 (+3.0 to +11.6)
  at 1.5 to 3 s, +9.4 (+5.1 to +14.0) at 3 s or later; the interrupt on his monks +3.0, +3.2, +8.0 (+5.3 to +10.8) and +1.5 (-0.0 to
  +3.0). Nothing in section I reads backwards. Only `together` differs in `attempts_cases.json`. The strip before a burst (section H):
  its plain test reads backwards (-6.0, 2 groups of 10) and its own like does not (+2.2, 6 of 10, fails): the plain test holds level
  the prots on him, which is what the strip changes, so it is not its test (the rule of f7165b1); it stays not kept (R-842).

- **Shadow Shroud kept by name; a prot or heal let through with an interrupt ready (2026-11-28, evening; R-849, R-850, R-853; `bundle-4` 04310c3, with the full run at it).**
  **Shadow Shroud** (`BY_NAME`; `shroud_by`): its row "against the same team's other spikes" in `cases.py attempts` section H prints "kept by
  his ruling, R-849", carries `by_name`, and is brought to him if it reads backwards. On a death it joins "Enemy good play:" with the player
  who cast it (`shroud_by`: the enemy whose cast of it on him finished inside a second of the hex's start; named on all 70 attempts of the
  development set that have it), in short where the "Enchantment Prevention:" line above already gives its seconds. 25 of the set's 1,619
  deaths carry it; on the full run 132 of 10,218, the caster named on 312 of 315 attempts. Main's `execution_rows.json` written again: four
  rows of Men v Crew gain the line (2:20, 3:41, 4:05, 24:00; written over rows he marked, said to him), the other 42 the same. The full run: 315 spikes, 40.3% killed against 36.6% of the same teams' other spikes, +10.1 (+5.5 to +15.6), 8/10, as before.
  **Let through** (`attempts`: a `missed` row of kind `let through`, the attack's; `chance_tests`; `RULED_KINDS`; `fails`, `say_fail`,
  `say_attempt`, `say_faults`). His four points as built: read on every attempt and asked on a spike only (a burst's rows are evidence); each
  prot or heal for the target on the offensive side of the list of skills worth interrupting that landed (R-797), begun by `CHANCE_S` after
  the first big hit; an interrupter of the attack's with a skill that can stop that kind of skill (`can_stop`), the cast as long as the
  reaction and the interrupt's own time to land (`REACT_S`, `intr_time`), in its range of the monk, off recharge with hands free and his own
  aftercast over, not out of energy by gvg.report's model; the same reading as the defence's interrupt on a spike skill, turned round. An
  interrupt thrown at the cast and missed (gvg.report's attempts record) is a row with `tried`. One interrupt a player a spike (R-816): a
  player who stopped a prot or heal for the target, or threw at one, is taken off the other rows, and a row left with nobody is none. Taken, for
  the check, is the attack's good play of R-836 (`good`: a prot or heal for him stopped in those seconds) with none let through: both sides
  have a monk casting for him. A ruled kind (R-744): listed on the spike that did not kill, one sentence a cast with who could have stopped
  it and with what, the check's result beside it (`ruled_check`); where one was stopped and none let through the row says "Done in time".
  **Run**: the development set: 101 rows on spikes (4 thrown and missed) and 236 on bursts (evidence); of 2,031 spikes that did not kill 73
  list it and 31 say the stop. The full run: 616 rows on spikes (13 thrown and missed), 1,613 on bursts; of 11,390 spikes that did not kill
  453 list it and 184 say the stop. Section G: stopped 295 spikes, 37.6% killed, against 545 with one let through, 16.9%: +12.2
  points (+6.7 to +16.7), 9 groups of 10: it passes on its own (the scratch figure had been +6.0, 8/10, against every cast for him not
  stopped with an interrupt ready, bursts among them). Prot, heal and the interrupt on spikes as before (-26.8, -44.5, -16.1, all 10/10); the
  strip +5.6, 6/10 and pressure on their monks -1.1, 5/10 still fail (R-848); nothing reads backwards. `attempts_cases.json` is this run's.

- **The sum starts before the first hit (2026-11-29, `bundle-4` 7d91def; the readability test: Men v Crew 2:04, "212 in 0.5 s, most of the 186 health
  he had" over "Sum: 84 health of 465; 149 landed; 131 healed; 66 less than the parts give").** `ledger` took his last sample at or before the start
  and counted what landed after it (`Forensics.taken` is open at its start), so a first hit recorded at a sample's own tenth was left out of the sum
  while the sample's health was that of before it; the burst on a hurt player reads his health from the sample before the first hit
  (`Forensics.spikes`), so head and sum gave two figures. The sum now starts at his last sample before the start (the one at the start only where no
  earlier one finds him alive with his health read). Men v Crew 2:04 reads "Sum: 186 health of 565; 322 landed (212 in hits, 10 in degen, 100 from Deep
  Wound); 131 healed", balanced. The development set: head and sum with two health figures 62 of 597 bursts to 0; the head counting 20 or more above
  the sum 55 to 2; sums within 20 of balance 1,129 to 1,153 of 1,484 (off by more than 60: 179 to 168); 479 of 1,511 death records move (the sum, and
  with it what each prot or heal would have done and whether it saves him); the list of faults itself in 4 deaths; no play moves. Words only, the same
  day: a cast said on a "Late Prot" or "Late Heal" line is not said again under "Attempted, failed"; the Execution view's situation line counts the
  spikes that killed over the situation's own seconds from the attempts record (`review.py`: "Crew killed with 4 of its 15 spikes", where the first
  play's own share had said 0%); the view's "How to read and mark a row" is written again to the rows as they read (main, `review.js`).
  Left as he settled them: "Success: ... blocking nothing" (his mark on Men v NwAy 9:20), and the number of missed chances beside fewer lines (a line
  holds one monk's chances, or every interrupt): the count is in the rows' file only, the page does not show it.
