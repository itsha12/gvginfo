# Engine notes, section 44 (Execution, the build): His answers on stage 4, the catalogue's stage 3, what a missed prot would have stopped, a monk's own chance, too late (R-767 to R-802)

- His answers on stage 4, built 2026-11-27 (`bundle-4` 25047ff; R-779 to R-783). No full run (R-766); every count is the development set's (82 matches).
  **The pressure line** is his: `forensics.DANGER_HP` 225 (R-779), the second and the 90 in 3 s as before. `cases.py pressure` has 225 on its grid and
  prints what his line gives beside the rule's (`pressure_cases.json` is stale until it is run again). 1,707 pressure attempts of their own, 25% killed
  (at 175: 1,601 and 38%: a wider line holds more players who live).
  **A burst on a hurt player is a spike** (R-780; `Forensics.spikes`, which `attempts` and `killed_from` read; `events._spikes` and every reading built
  on the spikes of 400 untouched): 200 or more inside 3 s that is two thirds or more of the health the replay last found him at (`HURT_SHARE`,
  `HURT_FLOOR`), none inside a spike's own reading or in the 6 s before one, what a hex did to him left out (below). The share and the floor from the
  data (scratch table, 82 matches): at two thirds such a burst kills within 8 s 31 to 33% of the time at every floor from 100 to 250 (a spike of 400:
  33%), at half his health 19 to 20%, at three quarters 36 to 40%; the floor is half a spike, so that with the pressure line a player under about 300
  is read by one or the other. The record carries `hurt` (his health as it began). 1,034 spikes of 400 (33.3% killed) and 1,944 bursts (31.0%; a middle
  344 health and 285 landed): the bursts are two thirds of all spikes now, and many are on players near full health who took just under 400 (Men v Crew
  26:51, the Ranger: 369 on 414 of 493). Of 1,619 deaths 940 by spike (596 of them a burst), 378 kept in danger, 301 neither (111 nothing landed).
  **The even 7v7** (R-781; `even_rows`, `EVEN_N`): the largest fight with eight or seven a side, a stretch read at one number, ids `even_7v7`; the 74
  rows of 8v8 are as they were, 9 rows of 7v7 beside them (a middle 15 s: most 7v7s lie under a play).
  **Pact kills and nothing landed** (R-783; `Forensics.pact_kill`; corrected in f93fd2c): Death Pact Signet kills its caster ("The next time
  that ally dies within 120 seconds, so do you"): a finished cast of it by the dying player inside 120 s, on an ally whose next death after the cast
  is in the same fifth of a second as his own. Checked (R-707): of 104 finished casts where both died afterwards, 61 are at the very tenth. Built the
  wrong way round at first (the resurrected player read as the one the pact kills; 25047ff and 116ef1a carry that), found on his own example, 옷옷옷옷
  v cope 4:34: cope's Mesmer, the caster, dies with nothing landed as the 7 Monk he resurrected 117 s before dies. 54 pact kills among the deaths, 37
  of them deaths with nothing landed in the record (a third of the 111: the rest, 74, list no fault): the death says so and lists no fault, the
  resurrected player's death says whose it brought (`took`), the attempt carries `pact` (4; still counted as killed: to be left out of the check at the
  full run). A death with nothing landed (`nothing_landed`, 111) lists no fault.
- The catalogue's stage 3, built 2026-11-27 with the tag file (`bundle-4` 116ef1a; R-720 to R-726, R-736 to R-740, R-751, R-767 to R-778). No full run:
  no new kind is checked on unseen matches yet (Rule 29: at the run for stages 1 to 4). Plays identical (6,935), 323 Classic rows pass.
  **The tags read**: `intr_kind` (reach and on demand: Disrupting Chop in, Exhausting Assault out, R-774; an untagged skill by its text as before),
  `is_strip` (`strip_at_once`, R-773: Mark of Insecurity, Order of Apostasy, Rending Aura and Well of the Profane are no strip on demand),
  `removes_cond` (who a removal lands on), `tag_of`, `untagged` (`flag_cost[rid].untagged`; the run prints them: 10 skills in 6 matches).
  **Found on the way**: `Forensics.sdata` looked a skill up by the replay's spelling alone and missed eleven skills the replays write without
  punctuation (Protector's Strike 4,861 casts, Glass Arrows, Harrier's Grasp, Protector's Defense, Wounding Strike, Recovery, Bull's Strike: 2% of
  casts); it falls back to `common.skill_row` (id, then the plain name). The engine's `is_prot` (the skill data's causes) misses 16 skills the tags
  have stopping damage on an ally, Aegis, Life Sheath, Shield of Absorption, Aura of Faith and Spell Breaker among them, and reads Spirit Bond as a
  heal only: not changed here, it moves to the tags with the prot amounts (R-784).
  **The joins, checked first** (R-707; 44 matches, scratch scripts): a knockdown names its skill (97 of Bull's Strike; 36% of its finished casts on a
  player knock him down); a condition names none (the effect's skill field is no skill for conditions), so Harrier's Cripple is told from the hit: 58
  Cripples at a hit by an attacker with Harrier's Grasp up, 8 of them with another Cripple skill cast on him (left out); damage rows carry no skill
  and gvg.report's hints carry no attacker, so a hex's own damage is told by its amounts (`Forensics.trigger_rows`: under Empathy the caster's rows
  come as 47, 94, 141; 91% of plain attacks finished under it have one; attack skills set it off too, so its hits are counted, not the attacks); 85%
  of spells finished under Backfire have its hit; 59 of 81 spells started under Shame fail as the hex goes; the hits of one cast land in the tenth it
  finishes (4,860 of 4,968); Mind Burn hits two or more on 13% of casts, Energy Surge (nearby) on 30%, a scythe on 4% of its tenths.
  **Triggers** (`execution.triggers`, `flag_cost[rid].triggers`; each play names its own, `walked`; `python3 execution.py triggers <report id>`): 877
  rows, 10.7 a match: Empathy 312 (1,396 hits, 64,376 damage, in 13 matches), Bull's Strike 250, Shame 126, Harrier's Grasp 88, Daze left 83, Backfire
  18 (9 by a backline monk, 16 casts with Spirit Bond on: no fault). Clumsiness, Ineptitude and Diversion are read and did not occur.
  **Balling** (`execution.balling`, `flag_cost[rid].balled`; `execution.py balled`): 773 adjacent (a scythe 532, Mind Burn 118, Shell Shock 72, Death
  Blossom 38; a middle 28 on the other player; 82 with three or more hit) and 1,065 nearby (Energy Surge 795, Lamentation 266), counted apart: his
  rule names adjacent damage, put to him.
  **On every kill attempt** (`execution.tagged_parts`; words `say_parts`, in `say_attempt`, `say_pressure`, `say_fail` and a death): `stance` (76
  attempts with Frenzy, Frenzied Defense or Primal Rage up while hits landed; the share the skill added from its text, a third to a half by rank),
  `walked`, the missed kind "deep wound" (348 attempts, 121 deaths: `Forensics.chances` with `removes_cond`, Deep Wound still on him at the outcome);
  on a spike `into` (441: Guardian 229, Shield Guardian 166, Mirage Cloak 26, Aegis 22; 24% killed against 28%), `deep_wound` (carried in reach at
  2,388 spikes, on him in time at 1,116: 35% killed against 30% without), `elsewhere` (511: 25% against 27%). These three are whys, not faults.
  **Not read**: wards (no record but the cast: 18 Ward Against Melee in 44 matches) and spirits (no position in the replays; no Shelter, Union or
  Displacement in the 44); Rule 11 (R-726) stays read over the play. **For the full run**: every new kind once on unseen matches; pact kills out
  of the check; `cases.py pressure` again; the hurt bursts change who is a spike target in `cases.py attempts` (the situation model holds health).

- What a missed prot would have stopped, built 2026-11-27 with R-787, R-789 and R-790 as one bundled change (`bundle-4` 97bac17; R-784, R-785, R-791 to
  R-793). No full run: no kind is checked on unseen matches yet. Plays identical (6,935), 323 Classic rows pass.
  **A hit** (`Forensics.hits_on`): gvg.report writes the parts of one hit as rows of their own (an attack skill's added damage is a row that ignores
  armour beside the blow), so the rows of one source on a player in one tenth are one hit, with the part that respects armour kept. The replays name
  no skill on a hit, so it is told as an attack, a spell or neither from what its source was doing: an attack skill is a cast in the record and starts
  no attack (found here: a third of the warriors' hits read as neither until it was joined); a critical row; an armoured hit after an attack he began in
  the 3 s before; an NPC's armoured hit; a damaging cast finished in that tenth, or one on this player in the 1.5 s before (a projectile). Checked
  (R-707) against gvg.report's recaps, which name the skill, on the 82 matches: 2,056 recaps, attacks 303,000 by its skills against 308,000 here, spells
  432,000 against 441,000, 7% told as neither; the share that is attacks agrees within 10 points on 77% of recaps (middle gap 3.6 points).
  **The rules** (`forensics.PROT_RULES`, one line a skill as he approved them, R-791; `prot_rule`): block, full, next, each, fatal, share, cap, ramp,
  armor, flat, bond, onhit, blind. `is_prot` reads it: Aegis, Life Sheath, Shield of Absorption, Aura of Faith, Spell Breaker and Shield Guardian (cast
  on nobody: a prot on the players in earshot of its caster, `Forensics.cast_on`) are prots now, Spirit Bond a prot and no longer a heal; wards, spirits,
  Aura of Stability and Vital Weapon are out; Protector's Defense, the shouts and chants are never a chance; an untagged skill (Xinrae's Weapon, Life
  Bond) is read from the skill data as before and has no amount.
  **The amount** (`execution.prot_would`, in `_amounts`; the old figure kept as `gave`): the sum of the attempt walked again, event by event as `ledger`
  lays it out, once as it was and once with the prot on him from the second it would have landed (the chance's moment and the cast time, Daze doubling
  it) to the skill's end: `stopped`, `healed` (as far as he had the health missing), and on a death `lives` and `left` (above nought at every moment to
  the end: told only where the parts explain the death to within 60, else None). Technical choices, Claude's: the caster's rank from gvg.report, else
  the middle rank of those who carry the skill in the matches that count (`usual`; 1,285 of 6,390 amounts: a third of the monks have no Protection
  Prayers rank); a set that lengthens enchantments adds a fifth; a Monk spell's cast heals by its caster's Divine Favor (3.2 a rank: about 40), counted
  in `healed`; a block is its chance times that attacker's average attack this match (the ruling's words), never more than the hit; armour as if no
  other bonus were on him. On 24 matches the blocks by the average come to 11,431 over 444 chances, on the hits that landed 13,075 (14% more: a spike's
  hits are bigger than the average), and 7 of 98 deaths change from not enough to enough: put to him.
  **What moved** (82 matches, before and after): a prot cast in time on 1,697 spikes (893); missed prot rows 1,439 on spikes and 1,451 on pressure
  attempts (2,100, 1,892: a monk who cast Spirit Bond or Aegis did prot); missed heals 499 and 465 (1,374, 1,342: 1,847 of the 2,716 old missed heals
  were Spirit Bond alone); deaths with a prot fault 387 (426), a heal fault 245 (337); faults 1,769 (2,003). A prot up as the spike began on 898 spikes
  (457), so the strip missed on 123 (46) and 98 failed spikes carry that fault (32): Spirit Bond, Aegis and Life Sheath are prots to strip. A cast,
  mean stopped and healed: Guardian 27 and 36, Shield Guardian 17 and 16, Spirit Bond 0 and 120, Reversal of Fortune 40 and 78, Shielding Hands 44 and
  39, Aegis 99 and 33, Life Sheath 43 and 72, Aura of Faith 57 and 73, Protective Spirit 54 and 40. Of 378 deaths with a prot fault: on 251 a prot
  would have outlasted what landed, on 35 none, 92 not told; where it does the middle margin is 74 health and a third (265 of 815) are under 50, many
  by the Divine Favor heal alone (Men v Crew 4:05, the Prot: 23 over, Guardian stops nothing and its cast heals 45). The reading ends at the death:
  what would have landed after is in no record. Put to him.
  **A pressed monk** (R-790, R-793; `Forensics.chances`, `pressed`): 250 or more on himself in the 2 s before: 9 rows, 4 on deaths.
  **Balling** (R-787): a cast that reaches nearby foes is a fault as the adjacent is (1,065: Energy Surge 795, Lamentation 266); a cast that reaches
  foes in the area is read and none hit two players; an effect that stays on the ground is never balling (R-793).
  **Casts caught** (R-789, R-793; `execution.caught`, `caught_by_player`): every player's, as context for the report (`flag_cost[rid].caught_by_player`:
  3,555 on the 82 matches; the backline monks' 1,375 as before, 2,180 by others, 165 non-monks caught five times or more in a game); a fault is a
  backline monk's inside the kill attempt that killed a player of his team, his own or one for him, set by `deaths` and said on that death (114 casts
  on 113 deaths); a play's `caught` holds the faults alone and its row says none; the measure `into_ready` counts what it did.
  **For the full run**: prot and heal are new kinds now (the prot test and Spirit Bond moved): checked again on unseen matches with the rest.
- A monk's own chance on himself, and taken means landed, built 2026-11-27 (late afternoon) as one bundled change (`bundle-4` 3111449; R-794 to R-798). No
  full run: Opus's run at 97bac17 does not hold it, so prot, heal and the Deep Wound left are read again at stage 5's full run.
  **Found** on his question of why Guardian's Divine Favor was the answer to the Prot's death in Men v Crew at 4:05 (five spells from 4:04.3 to 4:05.7,
  563 on 540 health): `Forensics.chances` read "in reach" as `dist(h, tgt) or 1e9`, and a monk's distance to himself is nought, so no monk's own prot
  or heal on himself was ever a chance. There the Prot had Spirit Bond ready with his hands free for a second and began Blessed Light a second after
  the first big hit, cut off by his death; the 8 Monk's Guardian (nothing blocked, 45 healed by Divine Favor, 22 over) was the only row.
  **His own chance** (R-796; `chances`, the row's `self`; `forensics.can_self`): the spiked or pressed monk is read as any other monk on the same clock
  (`REACT_S` after the first big hit, then the cast: Spirit Bond lands 0.45 s after it), with the skills that can be cast on their own caster (the
  skill data's target is not "other allies", its words not "target other": Infuse Health, Heal Other, Dwayna's Kiss and Aegis are out); the guards
  for a monk under a spike or pressure (R-747, R-790) were already written for another player only. `prot_would` counts Divine Favor on his own cast
  (a targeted Monk spell heals its target, an untargeted one its caster: Shield Guardian). The same reading gives a removal of Deep Wound from himself.
  **Taken means landed** (R-797; `forensics.outcome`, `landed`, `Forensics.taken_in_time(.., end)`, `Forensics.begun`; `chance_tests` and X3's own
  `taken` in `cases.py`): a kind is taken where a cast of it on him, begun in the seconds a chance is looked for, finished, and where he died finished
  before he died. `prots_cast` and `heals_cast` say how each cast ended: the record's finished, cancelled or interrupted, or "after he died"
  (`forensics.LATE`). A death keeps `begun` ([kind, skill, seconds after the start, how it ended]) for a kind not taken, said as "Begun on him in time
  but never landed". The monk who began the cast is still skipped for that kind (he acted): whether he had an earlier moment is put to him.
  **What moved** (82 matches, before and after; 6,935 plays identical, 323 Classic rows pass): deaths with a prot fault 525 (387), a heal fault 344
  (245), faults 2,137 (1,769); 209 deaths carry a row on the dying monk himself (a prot 154, a heal 96; on 98 one of his own prots would have outlasted
  what landed: Guardian 105 rows, Shield Guardian 89, Spirit Bond 66, Blessed Light 52, Reversal of Fortune 42). A prot taken on 306 deaths (408), a
  heal on 256 (359); 192 deaths have a cast begun that never landed (118 heals, 113 prots: 126 cancelled, 95 interrupted, 10 finished after he died).
  Spikes with a prot in time 1,581 (1,697): killed 15.3% where it landed (19.1% by the old reading) and 50.5% where it was missed (47.5%); a heal
  13.8% (17.9%) and 58.9% (60.4%). Pressure attempts: a prot 15.9% (17.8%) and 34.0% (30.4%); a heal 15.1% (17.6%) and 42.9% (38.0%). Missed prot
  rows 1,709 on spikes (270 his own) and 1,871 on pressure attempts (420); missed heals 652 (153) and 619 (154); Deep Wound left 289 (58) and 295 (72).
  Of 384 deaths with a prot fault told, a prot would have outlasted what landed on 343, none on 41 (141 not told). R-798: Guardian keeps a player
  alive by Divine Favor alone on 29 of 1,491 deaths (29 to 45 healed, 1 to 45 over), kept as built.
- Too late, built 2026-11-27 (`bundle-4` 6ebb141; R-801, R-802). `Forensics.chances(.., died)`: where the player died at `end`, a monk whose cast of that
  kind on him was cut off by the death (cancelled within `CUT_S`, 0.3 s, of it, or finished after it) and none of whose casts landed is read for a moment
  before the cast he did begin at which that same skill, cast then, would have landed, by the reading of any chance: a chance row with `too_late` (the
  second he did begin it), said "Too late by <team>"; where there is no such moment he gets no row and no "no chance" (he acted; the cast is in `begun`,
  which now holds every cast on him to the death that never landed). An interrupted cast is never this (R-789). The reaction stays `REACT_S` 0.2 (R-801).
  On the 82 matches (6,935 plays identical, 323 Classic rows pass): 99 rows on 87 deaths (59 heals, 40 prots; 13 the dying monk's own; Blessed Light 26,
  Infuse Health 20, Spirit Bond 8), begun a middle 1.3 s after the start where 0.2 s was open. Deaths with a prot fault 539 (525), a heal fault 389
  (344), faults 2,236 (2,137). Spikes killed 51.4% where a prot was missed and 62.6% where a heal was (15.3% and 13.8% where it landed).
