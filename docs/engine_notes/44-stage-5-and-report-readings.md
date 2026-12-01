# Engine notes, section 44 (Execution, the build): Stage 5, the readings from positions; the bundled change after the full run and the match report's readings (R-803 to R-810)

- Stage 5, the readings from positions, built 2026-11-27 (evening) as one bundled change (`bundle-4` f2b8796; R-803, R-804; `execution.positions`,
  `position_parts`, `place_at`, `followed`, `area_hits`, `say_position`, `say_place`; `cases.py positions`). No full run: Opus's is wanted (HANDOFF).
  **Two records.** `flag_cost[rid].positions`: the faults tied to no kill attempt, listed on the play's row (R-745; each play's `positions`, own and
  their): Flail lock, standing in area damage, should have kited. On every kill attempt and death: `place` (too deep), `followed` (monk following),
  `stood` (his own rows inside it), `snared` (the attack's frontline, a why) and `crits_moving` (context).
  **Flail lock** (R-724): a Flail carrier's hits land with him a middle 115 from his target, 76% within 250, flat beyond (hits told as attacks at 600
  and more are 8%: wrongly told hits, not reach), so melee reach is 250 (`MELEE_R`, R-741). Read every half second from the nearest position sample:
  a stretch of more than 2 s with no living enemy player or NPC inside 250. 163 rows, 840 s, on warriors in 5 of the 82 matches (433 stances).
  **Standing in area damage** (R-735, R-803): the skills whose damage stays at a spot are the tags' `lasting` ones that add damage on a foe, traps
  left out; how long each lasts and its beat are read from its own text (`area_skill`: a text with no length stops the reading). A hit names no
  skill: a cast's hits on a player are its caster's rows on him a whole number of beats after the cast finished (to 0.25 s; they fall on the same
  tenth, cast after cast), of the one amount most of them share, plus the rows for less on that very tenth (a prot cut the hit). Read from two such
  hits; a fault from the third, the row carrying how many counted hits found him knocked down or slowed (context, R-803). Cast on the set: Symbol of
  Wrath 112, Lava Font 89, Ray of Judgment 72; 44 rows in 6 matches (Symbol of Wrath 35), 82 counted hits, 3,064 damage; knocked down on 7 rows.
  Checked (R-707): gvg.report's recaps cannot check it, for they put the caster's other spells under the area skill (18 recap rows name one, none
  agrees; "Symbol of Wrath 258 in 5" is two hits of 40, two of 20 under a prot, Word of Censure's 130 and Castigation Signet's 28). Checked on the
  raw rows instead: the hits fall at the cast's end plus 1, 2, 3 s, at 40 or 42 each, the skill text's figure at ranks 15 and 16.
  **Should have kited** (R-746, R-792, R-804): a hit by a melee attacker (a Warrior, Dervish or Assassin within 250) on a player not of the
  frontline, standing still (idle or attacking at the position samples either side: `_states`), not casting, not knocked down, another melee hit
  having landed on him 0.2 to 3 s before (he had seen it: R-716's reaction, the slowest swing); never while the attacker has Bull's Strike off
  recharge or Harrier's Grasp up or off recharge. Hits no further than 3 s apart are one row. 878 rows in 67 matches, 1,401 hits, 54,052 damage;
  565 rows are one hit; Paragons 149, Prot monks 144. On the attempts it reads backwards (below): put to him (R-744).
  **Too deep** (R-741, R-804; `place_at`): his team in the fight is he and the team mates in a fight with an enemy he is in a fight with
  (`Moments.linked`); the line runs from the middle of those team mates to the middle of those enemies; the front line is the most forward team
  mate who is no backline monk (a monk who has followed does not make the front line). `past` is how far he stands beyond that player at the first
  big hit. No front line where only monks are with him (`alone`: 412 of 4,685 attempts; a decision, not execution). The cut-off is the one distance
  that best tells the attempts that kill from those that do not (two rates against one, the largest gain in likelihood, 30 attempts either side:
  `cases._best_cut`): 1,200 for players who are no backline monk (225 attempts at or past it, 47.6% killed; 22.4% short of it; 1,200 to 1,550
  leaving each tenth of the matches out), which is a cast range: at 1,200 past the front line no monk behind it reaches him. 158 of 1,619 deaths
  are too deep; 108 of them list no prot or heal fault. A backline monk is read on the same cut-off.
  **Monk following** (R-804; `followed`): a kill attempt on a backline monk who stands 400 or more past his front line, behind a team mate who is
  1,200 or more past it (the front line told without that player), within a cast range of him. The 400 is the same rule on the attempts on
  backline monks by the monk's own distance past the front line (319 at or past it, 50.8% killed; 24.4% short; 350 to 400 leaving each tenth out).
  71 attempts (55 of the 4,685 not carried on from a spike), 18 deaths.
  **The snared frontline** (a why, R-804): each frontline attacker in the fight with the target who was Crippled or under a slowing hex (the tags'
  `slows` on a foe, R-738's left out) and out of melee reach of the target for a second or longer of the attempt. 305 attempts.
  **Crits while moving** (context, R-746): critical melee hits on the target with both samples moving: 1,070 hits on 722 attempts.
  **Checked once on the development set** (`cases.py positions`, section B; with it against without, then on the spikes like with like as stage X3):
  too deep 51.7% killed against 27.9%, like with like +5.2 points (-0.2 to +10.2), 6 groups of 10: fails, so a why and no fault yet
  (`POSITION_FAULTS`, R-713); monk following 30.9% against 29.4%, -6.4: fails; standing in area damage 22 attempts, too few; should have kited
  19.6% against 29.8%, -9.4 (-14.7 to -3.5): reads backwards; the attack's frontline snared 21.6% against 29.9%, -9.6 (-16.0 to -4.5), 9 of 10:
  passes as a why of a failed kill. **Run** (82 matches, f2b8796 against 6ebb141): 6,935 plays identical, 323 Classic rows pass, no record differs
  but the new keys (`positions`, `place`, `followed`, `stood`, `snared`, `crits_moving`); deaths with a prot fault 539, a heal fault 389, as before.
  **Not built**: the three readings the match report asks for (Shadow Shroud on the target, their monks disabled at the spike itself, the weapon
  set the target was in: parked with the report, `docs/OPUS.md`); X4's sentences in `cases.py` do not pass the stage 3 or stage 5 rows to `say_faults` yet (X4 again, after the full run).

- **The bundled change after the full run, and the match report's readings** (2026-11-27, evening; `bundle-4` 0a8cca9; R-805 to R-810).
  **Out**: should have kited (withdrawn, R-806), standing in area damage (set aside, R-807: `area_hits` and `area_skill` are kept, nothing
  reads them), an attacker on another target (dropped, R-809). `positions` now holds Flail lock alone; the attempts and deaths lose `stood`
  and `elsewhere`. **Cut-offs** from the 564 counted matches (the full run at f2b8796): `DEEP_PAST` 1,000 (1,000 or 950 leaving each tenth
  out), `FOLLOW_PAST` 450 (not steady: nought in five tenths; told only behind a too-deep player, R-808). The development set's own rule still
  gives 1,200 and 400, so `cases.py positions` says "not the rule's cut-off on this file" there: the full run is the one that sets them.
  **Spikes and bursts apart** (R-805): the record's `hurt` tells a burst on a hurt player; `chance_tests` reads the interrupt on spikes only,
  `deaths` lists it on a spike only, and the death is said as a spike or a burst. The interrupt is a fault on a spike by his ruling
  (`FAULT_BY_RULING`): `cases.py attempts` shows its check beside it and no longer stops on it. Of the set's 940 deaths by damage inside 3 s,
  344 are spikes and 596 bursts; deaths with an interrupt fault 371 to 155.
  **At the spike itself** (the catalogue's section B; `Forensics._disables`, `disabled`, `barred`, read inside `ready` and `chances`): a skill
  the enemy disabled is not ready (Power Block: the interrupted skill and its attribute's on his bar; Power Lock, Complicate: the interrupted
  skill; Blackout: all, its target as `pressure.py` reads it; Signet of Humility: his elite; Diversion: the skill used as the hex ended, for its
  recharge and the added time; each for as long as the skill's text gives at its caster's rank). No enchantment is a chance on a target under
  Shadow Shroud (a party-wide prot, `PROT_RULES`' `party`, is left a chance: Claude's reading); no spell from a monk under Shame. A monk left
  with nothing says so (`barred`, `disabled` on the row; "Not a chance" on the death). `ready` is the one reading, so interrupts and strips
  take a disabled skill as not ready too (the trigger rows of two matches moved). On every attempt: `set` (the set he held at the first big
  hit, `has_shield`), `shroud` (its seconds from the first big hit), `monks` (each of his monks knocked down, Dazed, with prots or heals
  disabled, or under Shame or Diversion), `landed` (the prots and heals that landed for him, a heal with the healing the replay records),
  `dw` (Deep Wound on him: none, left, off), and `into` gains `attacks` and `spells` (a block is said and tested only against a spike with
  attacks in it). A chance carries the monk's `energy` (least and most, gvg.report's model).
  **What a missed chance would have done, and by when** (`saves`, `interrupt_saves`): the sum of the death walked again (`_sum_events`,
  `_sum_walk`, the ledger's own events) with the cast added at each tenth of a second from the monk's first chance to the death: a prot by
  `prot_would`, a heal by what a cast of it gave him on average this match, an interrupt by what one cast of the skill did. Lives, short by
  how much, and the latest start that still saves him; not told where the sum does not balance (`WOULD_BALANCE`). On the set: prots 1,107
  would have saved, 217 not enough, 429 not told; heals 494, 42, 208; interrupts 245, 72, 65.
  **The sentences** (`death_lines`, the match report's wording): the head (what killed him, the damage from the first big hit to the death,
  what was missed by kind), the sum, what applied at the spike, his own play, a line for each missed chance, what was done for him, what was
  no chance. `review.py execution` passes the trigger rows; `cases.exec_say` passes the stage 3 and stage 5 rows to `say_faults`.
  **Checked once** (`cases.py attempts`, section H, in the engine now: stance, block, immunity, Deep Wound in time, Deep Wound left, Shadow
  Shroud, a monk stopped, the interrupt on a burst, and prot, heal and Deep Wound on the times a player was kept in danger). On the set: Deep
  Wound left with a removal ready passes (58.2% killed against 30.7%, +29.5); Deep Wound not on him in time passes as a why (-6.5); a block
  reads backwards (+5.6, 4 of 10); the stance fails; a monk stopped +5.7 (8 of 10); the interrupt on spikes alone has 12 taken (too few on
  the set). The full run decides each.
  **The full run at 90223ed, and two tests set right** (2026-11-28; `bundle-4` d019748, `cases.py` only, no reading changes; plays and moments
  identical to the digest on all 564). The interrupt on a spike passes (168 taken; -16.1, 10/10). A block read backwards (+2.7, 2/10) and the
  stance failed (+1.8, 5/10) for faults of the test, not of the readings. A block: the situation held level counts the prots on him, and Guardian
  is one of them, so a block was set against the other prots (Spirit Bond, Shielding Hands, Protective Spirit), not against no block. Left out of
  that count (`_x3_situation`'s `leave`; the other prots still held level) it passes: 22.1% killed against 33.8%, -5.2 (-6.8 to -3.5), 10/10; no
  other prot on either side -7.3, 10/10. By how much of the spike was attacks (scratch, not in the report): a third or less -0.9 (no difference),
  a third to two thirds -5.1, two thirds or more -8.5 (10/10). The blocks: Guardian 1,389, Shield Guardian 813, Swirling Aura 104, Protector's
  Defense 62, Mirage Cloak 45, Aegis 35. Spell immunity the same way: 37 rows, +1.6, no answer. The stance: a warrior in Frenzy was set against
  every player who is no monk, and those who carry it are killed less whatever they do (the target's armour class added to the situation moves it
  to +3.9 only: not the whole of it). Set against the same players in the same matches out of a stance (`same`): 282 at 24.1% killed against 351
  at 19.1%, +11.8 (+7.0 to +17.1), 10/10. From the sum: 68 deaths with one up (Frenzy 221 attempts, Primal Rage 49, Frenzied Defense 12, the
  last on monks); the skill's own share at the least 100 or more on 48 of them (middle 126). The plain test's figure is kept beside each
  (`against_all`). Tried the same way and not changed: too deep (+5.3, 9/10 against the same players; +4.4, 8/10 among players seen both ways:
  not steady) and monk following (+11.4, 8/10): the situation already holds his distance from his group. The burst's interrupt (H2) moved to
  +7.9, 8/10 with one interrupt a player: one group short; not a fault by R-805.
  **His answers and the four that still failed** (2026-11-28, later the same morning; `bundle-4` 9ff24ab, one bundled change; development set:
  plays and moments identical to the digest, 323 Classic rows pass). R-831: a block is said, and tested, only where more than a third of the
  spike is attacks (`BLOCK_SHARE`, `into_block`; 305 spikes of the set's 389 keep the line; the check on those -6.4, -8.1 to -4.7, 10/10). R-832:
  a stance that blocks (`STANCE_BLOCKS`, Frenzied Defense) keeps `spells`, what spells landed while it was up (`Forensics.hits_on`'s class, a
  signet or touch skill with them), is a fault only where that is more than nought, and its own doing is half of it (9 of the set's 10 rows are
  faults still). R-834: too deep and monk following are kept on every record and said nowhere (`POSITIONS_PAUSED`: `say_place`, a death's
  "Positioning:" lines, `cases.py positions` sections A and B; 195 deaths of the set too deep, 25 followed). Main's rows written again (four
  lost a Positioning line).
  Why each of the four fails (evidence rows in section H; section G and `chance_tests` as they were, his rulings to come). **The strip**
  (+0.1): the test asks for a prot on him at the first big hit, so a strip before it that left no prot (395 attempts, 35.4% killed) is in
  neither group, and where a prot was left the count held level is already one lower. With the prots before the strip held level: a prot
  stripped before the first big hit 31.0% killed against 23.5% (prots on him, a strip ready, none in time), +6.8 (+2.8 to +11.0), 7/10: the
  range clear, two groups short; in the 1.5 s after it 23.6%, +0.3: nothing. After a strip in time a prot landed again on 1,164 of 1,955
  (8.0% killed where it did, 52.0% where none did). Not yet changed: `chance_tests` still leaves the 395 out of "done in time" (an engine
  fault, with his answer on R-729's "or during it"). **Pressure on their monks** (-1.1): an interrupt can only land on a monk who casts; on
  4,582 spikes the monks began nothing for the target (63.2% killed), and those sit in the missed group (1,280 of 5,168) more than in the
  taken (418 of 2,153). Read by what it stopped: a prot or heal for the target interrupted 34.3% killed against 20.8% (cast for him, none
  interrupted), +10.0 (+8.0 to +11.9), 10/10; against those with an interrupt of the attack's ready +6.0 (+4.0 to +8.3), 8/10 (scratch); a
  monk knocked down +6.0, 10/10; Dazed +10.1, 8/10 (155). **Shadow Shroud** (+3.6): no enchantment can be cast under it (a prot landed in time
  on 20% against 48% of the same teams' other spikes), so the prots held level take its work out; with none held level and against the same
  teams in the same matches 40.3% against 36.6%, +10.1 (+5.5 to +15.6), 8/10: 315 spikes by 38 teams, too few matches for the groups bar.
  **Spell immunity** (37 rows): every one is Aegis (PvP: 1 to 3 s, no hostile spell can target him and attacks on him fail; no Spell Breaker
  or Obsidian Flesh on a bar). 7,065 Aegis casts in the stored matches against 41 attempts with it up: a spike it stops lands nothing, and an
  attempt is 400 landed, so the check sees only the spikes that got through (gvg.report credits it 0.6 prevented a cast for the same
  reason). Needs a reading from the casts aimed at him while it was up (a spike thrown, not a spike landed): not built, put to him.
  **R-835 to R-838 built** (2026-11-28, midday; `bundle-4` 59c47b0, one bundled change; Fable's full run at it: plays and moments identical
  to the digest on all 564, 323 Classic rows pass on the set, `attempts_cases.json` from that run).
  **The strip that matters** (R-835; `strip_effective`, in `chance_tests`). Each strip on an attempt is kept with what it took (`strip.rows`:
  s against the first big hit, the enchantment, the strip, a prot, a heal by `is_prot` and `is_heal` on the enchantment's own skill data via
  `ench_off`, and whether the strip deals damage, `STRIP_HITS`). On the set 1,780 strips: Shatter Enchantment 1,085, Shatter Storm 316, Drain
  Enchantment 115; taken most: Patient Spirit, Spirit Bond, Shielding Hands, Guardian. The check, each part against its own like. Before the
  first big hit (section G's row; against a prot on him before, a strip ready and none): 715 at 32.3% killed against 648 at 23.5%, +5.8 (+2.1
  to +9.4), 7/10; spikes alone +9.4 (+2.8 to +17.1), 8/10; bursts +2.2, 6/10. During it: a strip can only take what the monks put on, so it
  is set against the attempts where an enchantment prot or heal landed on him during it and stayed (`during`, `took`): spikes 19.3% against
  14.2%, +8.3 (+5.8 to +10.5), 9/10; with a damaging strip +7.7, 9/10; with a strip dealing none +14.5 (116 rows), 9/10; bursts +3.7 (+2.4 to
  +5.1), 9/10. Set against a prot on him before and no strip (the first try) a strip during read nought on spikes and backwards on bursts:
  the wrong like, the same fault as the block's. Left for his word: a strip dealing no damage during a spike is not counted (it reads
  strongest), and a damaging strip counts whatever it took (1,586 spikes so counted, 1,083 of them took a prot or heal).
  **The attack's good play on their monks** (R-836; `monks_stopped` kept as `good`, `monks_at`'s `down_by`; "Enemy good play:" on a death).
  A prot or heal for the target stopped: 252 on the set (Power Spike 74, Complicate 30, Shame 28, Power Leak 21); +10.0, 10/10. A monk in
  reach down as the spike lands (his words: casting or not): 598 attempts, +8.1 (+4.8 to +11.8), 7/10; any of his monks knocked down from 3
  s before to 1.5 s after: 2,496, +6.0, 10/10. Not on a death read from a pressure attempt (no `good` there yet).
  **The spike thrown** (R-837; `thrown`, kept as `flag_cost[rid].thrown`; `say_thrown`; `python3 execution.py thrown <report id> [m:ss]
  [aegis]`; `cases.py attempts` section J). Checked against the raw record first (R-707, 16 matches, 303 Aegis): of the spells and hexes
  aimed at a player that end while Aegis is on him 46 of 56 stop with no interrupt recorded, against 13 of 320 in the 3 s either side; a
  signet lands, an attack skill is recorded finished. The record's end of Aegis is gvg.report's simulation (4 s on 125 of 163, 6 s on 14): read
  no longer than 3.6 s from its start (`AEGIS_MAX_S`). Pricing a cast from gvg.report's summary or from the replay's own hits agrees. 6,478
  thrown in 508 matches, 25.5% killed; 71% landed as a kill attempt, and of the landed spikes of 400 about 55% are found thrown (the pricing
  is the low side: a skill that never did damage in the match has no price). Aegis on him as the first skill lands: 21 (a spell cannot be
  begun on him). Aegis coming during it: 347, 1.7% killed against 29.0% with neither Aegis nor a block (-27.1, 10/10 like with like, which
  flatters it: Aegis can only come to a player still alive); against the plain spikes whose target was still alive when it came 22.4% died
  after that moment (scratch: the record keeps no time of death; add it). 315 spells stopped on Aegis in 196 of the 368 spikes. A block at
  its start, no Aegis: 1,083, 16.8% against 29.0%, -10.3 (-12.5 to -8.1), 10/10 (on the attempts -6.4: the spikes a block stops outright
  are counted here).
  **Found, not fixed**: the casts in a death's "Success:" line come in a different order from one run to the next (the same sentences): five
  rows of main's view changed so. (Fixed at f7165b1, below.)
  **The win chance over the match** (`Moments.position_series`, kept as `flag_cost[rid].series`; `cases.py winchance <file> --json <out>`):
  the position every 10 s and at each death, priced by the price of a result fitted without the match's group. A death's change is the
  price of its death penalty alone (15%, to the floor of 60%, by the game's rule: the replay writes the new figure late on one death in
  eight): -2.0 points on average on the set. For the match report's exporter; the output is not kept in the repository.
  **The full run** (`moments.run_all`): each match is written to a file of its own (`<out>.parts/`) and the plays file put together from
  them, so the parent holds nothing (82 matches are 120 MB as written; 564 held at once was what killed a worker). A run that stops goes on
  where it stopped (same engine, by a hash of the code); a worker that dies stops the run with an error (R-460). Workers peak near 150 MB.
  **Run** (82 matches, 0a8cca9 against f2b8796): 6,935 plays and 5,420 records identical, 323 Classic rows pass; beside the plays only
  `attempts`, `pressure`, `deaths`, `fails`, `positions`, `series`, the trigger rows of two matches, and the plays' places in `positions`
  differ. Deaths with a prot fault 539 to 524, a heal fault 389 to 368 (disabled skills, Shadow Shroud, Shame), Deep Wound 168 to 159; too
  deep 158 to 195, monk following 18 to 25 (the lower cut-off). 66 chances barred by a hex and 40 disabled on deaths; Shadow Shroud on 25
  deaths, a monk stopped on 198. **Not built**: an interrupter's energy (the model reads monks and the midline only); Shadow Shroud and the
  monks' state as missed chances of the attack's; the weapon set he swapped to.

