# Round 2, Phase A: execution on the split and on flag runs, the attack's setups, the team report (Opus, 2026-11-30)

The specification of round 2's new readings (R-908 to R-918, in `docs/RULINGS.md`). Written by Opus so the Reading
lane builds without designing. When it is built, its rows go into `docs/EXECUTION.md` (sections A to D, by who is at
fault) and its build notes into `docs/ENGINE_NOTES.md` section 44, as for every execution why. Section 5's lists wait
for his approval; everything else is Claude's to settle and list (R-899).

**Checked by Fable on 2026-11-30 (a review and documents chat, no engine change).** The data was checked on 30 to 141
counted matches in place of one, the lists against `data/skills.json`, `data/skill_stats.json` and the skill tags.
What was wrong is put right in place and marked "Corrected:"; the largest: not every condition names its skill; a
condition on an NPC is not in the record the engine reads conditions from; a setup is checked against the skill's own
outcome before it is read; the lists of section 5 follow from the skill tags he has reviewed (the speed list lacked
Dash, on 6,921 bars); the order of work. The four points put to him with the check were answered the same evening
(R-915 to R-919) and are worked in: the Mind skills (3.5), what else round 2 holds (3.7), a setup on the caster (3.5).

## 1. What changes in kind
Until now execution was read around kill attempts and deaths: every why answers questions 1 to 3 of
`docs/EXECUTION.md`. Round 2 reads execution on every kind of play, for each team, in the unit the play costs:

| Play | Unit | Said where |
|---|---|---|
| A flag run | seconds of flag time lost (the runner's time to the stand against the hall's usual, `data/benchmarks/flag_arrival.json`), and deaths | the flag moment, and the team report |
| A split | NPCs taken or lost, kills, deaths, against the split's job (`jobs.py`) | the split's account, and the team report |
| A kill attempt | a kill or no kill, as now | the attempt and the death, as now |
| A play as a whole | figures (tier 3): no verdict | the team report |

Every reading follows the rules already ruled: time to react (Rule 1: 200 ms plus the cast time; the clock starts at
the cast's start for an interrupt, at the snare or knockdown landing for a removal or a prevention), estimates are
fine (Rule 2), a field of gvg.report's is checked against the raw record before a reading is built on it (R-707), a
reading that fails fails loudly (R-460). A kind he has ruled by name (R-909 to R-911) stands, with its check on
unseen matches said beside it (Rule 29); the check of each kind is in the play's own unit (does taking the chance go
with the flag arriving sooner, the split player living, the NPC falling), 9 of 10 groups, at round 2's trial.

## 2. The data (Opus on one replay; checked by Fable on counted matches from 6 September, R-707)
- **NPCs have no positions.** None of 5,181 NPC agents in 141 counted matches holds a track (the only tracks that
  are no player's are henchmen, in games that are out, R-476). The spots the engine has for NPCs (`state.MapGeo`:
  where their attackers stood, his hall labels) are where an NPC stands at rest, not where it has walked to. Balling
  NPCs is therefore read from hits, not distance (3.4).
- **Knights' targets are recorded.** 1,303 attack starts and 1,697 damage rows of knights in 30 matches, every one
  naming its target (`at`, `dm`). A knight is known by gvg.report's label (`npc` on the agent), which an agent gets
  only once some record names it as a target: 1,924 of the 5,181 NPC agents carry no kind. The knights of a pit that
  a split hits are labelled; an NPC with no kind is never read as a knight.
- **Who caused a condition** is in gvg.report's effects record (`effects`: start, end, skill, caster, target,
  condition), the record the engine reads conditions from (`Forensics.effects_on`, `has`). The condition rows (`co`,
  `cr`) name no caster. In 60 matches the effects record names the skill and the caster of every Cripple (2,492),
  Disease, Cracked Armor and Weakness, of 86% of Deep Wounds, 74% of Poison, 66% of Bleeding, 60% of Burning, 42% of
  Blind and 30% of Daze; 359 conditions read "weakness or cracked armor", the two not told apart (397 read Weakness,
  1,601 Cracked Armor). *Corrected: the draft had every condition naming its skill.*
- **A Cripple from an archer's Pin Down** is a Cripple whose skill is Pin Down and whose caster is no player: 1,410
  of 1,654 in 60 matches (1,017 by an agent labelled an archer, 393 by an NPC with no label: among NPCs only archers
  carry it); 244 by a ranger player. *Corrected: "the caster is an archer agent" would lose the 393.*
- **A condition on a target at a moment.** On a player: the effects record. On an NPC: the condition rows alone,
  since the effects record holds no condition on an NPC (Glowing Gaze at an NPC: Burning on it by the effects record
  in 0 of 89 casts, by the rows in 74). On players the two differ for Burning in one case in ten (Glowing Gaze) to
  four in ten (Steam, 22 of 57), and the skill's outcome sides with the effects record (Blind followed in 51 of 57). So a
  reading on an NPC target is a figure only (tier 3), said as read from the rows. *Corrected: the draft read both
  from the rows.*
- **A skill's own outcome is in the record, and is the check of every setup.** The knockdown record names its skill
  (Mind Shock, Stoning); a new Deep Wound, Blind, Cripple or Burning shows on the target as the cast ends.
  gvg.report names the skill on some (Crushing Blow's Deep Wound, 827 of 832) and never on others (Fierce Blow's 0 of
  30, Steam's Blind 0 of 51): the test is "a new condition of that kind inside the cast's window", never the named
  one. Finished casts on players, 60 matches:

  | Skill (its setup, its effect) | Setup on, effect came | Setup on, none | Setup off, effect came | Setup off, none |
  |---|---|---|---|---|
  | Crushing Blow (knocked down, Deep Wound) | 832 | 127 | 23 | 78 |
  | Gash (Bleeding, Deep Wound) | 140 | 32 | 4 | 24 |
  | Axe Rake (Deep Wound, Cripple) | 48 | 5 | 0 | 24 |
  | Fierce Blow (Weakness, Deep Wound) | 30 | 11 | 0 | 3 |
  | Steam (Burning, Blind) | 51 | 6 | 0 | 9 |
  | Stoning (Weakness, knockdown) | 14 | 7 | 9 | 37 |
  | Body Blow (Cracked Armor, Deep Wound) | 0 | 0 | 1 | 25 |

  With the setup on, a skill gives nothing one time in four to ten: a block or a miss (not recorded per attack),
  or the condition on him already. With the setup off by the record the effect still comes at times (Crushing Blow
  23 of 101, Stoning 9 of 46): the knockdown record misses some, and Weakness is not always told from Cracked Armor.
  So a why needs both: the setup off by the record, and no effect.
- **How often a skill goes in without its setup** (the same casts): Body Blow 26 of 26, Stoning 46 of 67, Shock
  Arrow 88 of 177, Agonizing Chop 33 of 95, Axe Rake 24 of 77, Teinai's Wind 39 of 151, Gash 28 of 200, Steam 9 of
  66, Crushing Blow 101 of 1,060, Glowing Gaze 23 of 237, Fierce Blow 3 of 44. A skill that goes in without its setup
  most of the time is being used as plain damage (Body Blow never met Cracked Armor): see 3.5.
- **Weapon sets and energy.** Which set is a high set is gvg.report's label of it ("Single High", "Double High"),
  which `energy.py` reads already (`SET_HOLDS`), and gvg.report's maximum for the player (`cap`) moves as he changes
  set: from a wand and focus to double high +30 (the commonest figure for a Mesmer, 41 of 89 changes, and a Monk, 22
  of 49; 26 to 34 for an Elementalist, whose Energy Storage and Overcast are in it), from a staff +32, from a shield
  set +37 to +47, from a wand and focus to single high +15. R-911's +30 is the first of these. *Corrected: the
  draft's check, the model's most energy rising by about 30 at the change, does not show it (median +21): the energy
  is spent at once. The maximum shows it.* The model holds all sixteen players (475 of 475 in 30 matches), though
  `Energy.at` answers for the monks and the midline alone (R-665, R-670, R-675).
- **The Mind skills against the model** (finished casts on players, 60 matches; the model's range is a point, its
  median width 0). Where the model has the caster above the target the bonus came in 295 of 316 Mind Burns and 117 of
  124 Mind Shocks; where it has him at or under the target it still came in 13 of 26 and 7 of 18. So whether the
  bonus came is read from the record (Burning from that cast, the knockdown), and the model gives only the reason. A
  Mind skill misses its bonus about one cast in nine (Mind Burn 41 of 362, Mind Shock 18 of 142). Of 26
  Elementalists carrying a Mind skill, 8 showed a double high set in the match, 3 a single high, 15 none.
- **Adrenaline is not in the replays** (`docs/EXECUTION.md`, limits): a setup that hangs on adrenaline cannot be
  judged ready; such skills are read only where the setup is on the target.

## 3. The readings (Phase B, Reading lane)

### 3.1 Saving a flag run (R-910)
On every flag play of a team, for its runner, from pickup to capture or drop:
- **A snare not interrupted**: a cast on the runner of a skill in `interrupt_worth.json`'s "flag" list, with an
  interrupt of his team ready, in range and with time to react (Rule 1). Pin Down, Caltrops, "You're All Alone!" and
  Harrier's Grasp cannot be caught (the catalogue's note).
- **A snare or Cripple not removed**: Crippled or under a slowing hex for longer than the time to react, a removal
  that takes it off (list L3) ready on a team mate in range, or on the runner himself, with the energy for it, and
  none cast. Said with the seconds he stayed slowed after the chance. A removal that takes one condition is read as
  taking the Cripple (which condition goes is not in the record): an upper bound, said so, as for Deep Wound (Rule 53).
- **A knockdown not prevented**: a knockdown on the runner while a knockdown prevention (list L3) was ready on a
  team mate in range with the energy. The chance begins when a pusher who carries a knockdown is on him (the push
  record, notes 16), or at the knockdown skill's cast if that is earlier: Aura of Stability is cast ahead of a hammer
  (tactics `M6`), not at the swing. An instant knockdown with no pusher on him before it ("Coward!") is no fault.
- **Cost**: seconds of flag time, from the slowed time at the runner's normal speed (50% slower for a Cripple, the hex's
  own figure for a hex) plus the knockdown's length; and a death if he died within 10 s of the chance. The run's own
  measure stays its arrival against the hall's usual (R-427).

### 3.2 The runner pushed, and his speed (R-910)
- **His speed skills** (list L4: the skills tagged as a speed boost): one ready and unused for the whole of a run
  longer than its recharge, or not used while snared or pushed. A figure on the run (seconds he could have saved), a
  fault only where he was caught: pushed, knocked down or killed after the chance. A boost a team mate casts on him
  ("Fall Back!", Windborne Speed) is the team's, read the same way.
- **His defence when pushed** (a push on a flagger, ENGINE_NOTES 16): his own stance, self-heal or escape ready and
  unused (catalogue A, "His own stance, escape or self-heal unused when ready", built here), and a skill of list L5
  ready and not cast on the pusher (Weakness on a warrior, Blind on an attacker); his team's help on the pusher (the
  catalogue's "No peel" row, built as a missed chance for the run).

### 3.3 The way the flag is run (R-910)
On Isle of Jade, Imperial Isle and Druid's Isle, the route already recorded on each run (`flags_record`):
- **Short way, and he died on it**: "likely wrong" (his words), said with the death.
- **Long way while the short way was open and no enemy player stood near the short route's path** during the time
  he would have taken on it: wrong, said with the seconds lost (the two routes' usual times). Druid's Isle: the
  short way exists only once his own vine seed is capped (the first crossing of the bridge, REDESIGN.md); before
  that the long way is no fault.
- "Near" is read from the data, not set (R-741): the distance from the short route's path at which the enemies
  stood who landed a hit or a snare on a runner on it, over the counted matches, its 90th part of a hundred. Until
  that is read, spell range (`common.CAST_R`, 1,250). *Corrected: the draft set 1,000, about an aggro circle; a
  snare is cast from further.*

### 3.4 Execution on the split (R-909)
For the players of a split and the defenders who answer it, over the split's phases (`jobs.py`):
- **Target choice by attempt**: each kill attempt's target against the job (`execution.objective`, attempt by attempt
  in place of over the play). An NPC is no kill attempt (the engine reads those on players): on a job to take NPCs
  (`objective` gives it no right target), the damage on NPCs by kind (archers, knights, Bodyguard, Lord) is listed in
  the order it went in, with each NPC's death. No verdict on the order of NPCs until he rules one (put to him in the
  team report's first marking; tactics `P9` is his line for a main team, knights first).
- **NPC damage taken against the job**: NPC damage on a split player whose job is to hold, survive or keep defenders
  busy (not to take NPCs): listed with its amount and the deaths it fed into. A fault where it fed a death.
- **NPCs balled** (Dervishes and warriors only, R-909): on a job to take NPCs with a Dervish or a warrior in the split,
  (a) the knights' targets: both knights on one player of the split, or on two; (b) each scythe attack and each
  attack skill of a warrior's tagged as reaching adjacent foes (`execution`'s balling reading, turned on NPCs): how
  many NPCs it hit. Said "balled" where at least half of those attacks into the pit hit two NPCs or more; "not
  balled, knights on two targets" where the knights spent most of the time on two players. No positions are needed (2).
- **Escapes from a collapse**: in the seconds after the defenders reach the split (ENGINE_NOTES 13, the collapse),
  (a) a snare on a split player that a ready interrupt could have stopped, (b) a Cripple or slowing hex a ready
  removal could have taken off, each with the death it fed or the seconds it cost, and (c) a split player Crippled by
  an archer's Pin Down while leaving (2: the caster no player), said from the outcome, no dodge (R-909). The mirror,
  each team's own: the defenders' snares, interrupts and Cripples landed on the escape are their good play.
- **Healing NPCs and the team** (What waits 9): heals on the team's own NPCs by NPC and by kind, during a split on
  its base and during the Lord push. A figure only, as R-291 asked, until he rules on what is wrong.

### 3.5 The attack's setups (R-911)
- **Tier 1, a why on a spike that did not kill**: a skill of list L1 that finished on the spike's target, whose
  setup was off by the record as it landed and whose effect did not come (2: both, never the setup alone). Not said
  where the effect was on him already (a Deep Wound he had), where Weakness and Cracked Armor are not told apart, or
  where no bar of the team carries a skill that gives the setup (that is the build, R-539, not execution: Body Blow
  on a team with no Cracked Armor). Said on the attempt beside the strip and Deep Wound whys, with what it lost: the
  skill's extra damage at the caster's rank from its text (`prog`), the Deep Wound, knockdown or interrupt not given.
  A skill that goes in without its setup in most of its casts over the counted matches (2) is a figure only (tier 3).
- **A setup on the caster himself** (R-918): Wearying Strike and Wounding Strike give their Deep Wound only where
  they take a Dervish enchantment off their user, Golden Fang Strike only with an enchantment on its user. The same
  test: no such enchantment on him by the effects record as the attack landed, and no Deep Wound came.
- **A Mind skill** (R-911, R-915): the bonus is missed where no Burning, knockdown or slow came of the finished cast
  and the target was not burning or down already; "for want of energy" is said where the model has the caster at or
  under the target. The fault: his energy, with what a double high set would have added to the set he held (the
  engine's scale, `Energy.at`: 30 off a wand and focus, 32 off a staff, 42 off a shield set, 10 off a single high,
  nothing on double high), would have been more than the target's. The target's energy is the model's whoever he is
  (read from the file for this comparison alone: `Energy.at` answers only for monks and the midline). The fault is
  said whether or not the caster showed a high set in the match: one who runs a Mind skill is held to a double high
  set, and where he showed none that is said with it.
- **Tier 3, figures over a play, each team** (no verdict, R-911): for each skill of lists L1 and L2 cast in the play,
  casts with the setup out of all casts ("Glowing Gaze 30 times, twice on a Burning target"), on players by the
  effects record and on NPCs by the condition rows (2); spells cast at a target under Spell Breaker out of all
  spells at him (the spell immunity reading, `execution`, counted by caster); interrupts missed out of chances, the
  chance test of stage 1 asked of every cast of a listed skill in the play (R-727), not of a spike's skills alone
  (his example counts 40 on one split). Shown in the team report beside the play. Each skill's table of setup
  against outcome (2) is printed by the run: the check tier 1 rests on.
- **Figures the engine keeps already.** Every play's execution record holds some fifty measures for each side
  (`execution.MEASURES`: damage against the usual, interrupts, strips, energy taken, damage on NPCs and healing of
  its own, seconds Crippled, speed skills ready, the res), with their words and the spread of the same kind of play
  (`cases.py`, `EXEC_SAY`). They are figures of this kind and no report shows them: the team report carries them
  in round 2 (R-916), the ones that bear on the kind of play, chosen by the Sentences lane. No reading is needed.
- **Tier 2, a wasted cast as a fault**: not built (R-911).

### 3.6 Not built in round 2
The path of an escape and half-running (R-909); too deep and a monk following (R-834, paused); what the coverage
grid (`docs/PLAN.md`, 12) gives to round 3.

### 3.7 Added at his word (R-916, R-917)
**Words only, from records the engine keeps (Sentences and Report lanes):**
- The measures of each play as the team report's figures (3.5, last item).
- **In the Lord push account**, from gvg.report's Lord record (`Extras.lord_record`): each enchantment or weapon spell
  a team cast on its own Lord, by caster and skill, with what it cost (50, or 300 under Entourage, R-634), and the
  attacks on a Lord missed through Blind (30 each): which defender Blinded the attacker, and whether the attackers'
  team had a removal ready and left it on him. It is Blind or Blurred Vision on the attacker that counts, not Blind on
  a Lord (R-917). To check first (R-707): whether the record's "missed through Blind" holds a miss through Blurred
  Vision; if not, Blurred Vision on an attacker is said from the hex on him and his attacks, as a figure.
- **Spikes saved, each team**: of the spikes thrown and the kill attempts landed on it (`thrown`, the attempts read to
  their outcome), how many it survived, and how soon after the first big hit the prot or heal that saved him landed
  (the middle of them). A figure a team for the game, and under the play each fell in.

**Small readings, built last (Reading lane); any not done by the checkpoint moves to round 3:**
- **A snare ready and unused**, the mirror of 3.1 and of an escape: a skill tagged as slowing a foe (Rule 23's eight
  left out) ready on a pusher in reach of the runner, or on a defender of a collapse in reach of a split player, with
  time to react, none cast, and the runner got his flag in or the split player got away. That team's missed chance; a
  snare it landed is its good play, said with the seconds it cost him.
- **The split's speed and escape skills kept for its escape**: 3.2's reading on a split player: one of list L4 or an
  escape (a shadow step back, a stance) recharging as the collapse reached him, used in the seconds before with no
  enemy on him. A figure; a fault only where he was caught.
- **What became of each death**: one line on the death: resurrected by a skill (who, how many seconds after), a res
  begun on him and stopped (by whom), or the seconds he lay dead to the base res (with R-907's offset in place).
- **How fast NPCs fell**: on a split or a push whose job takes NPCs, the seconds from the first hit on each NPC to its
  death against what those bars usually take for that kind of NPC (`npcpower`, `data/benchmarks/npc_damage.json`,
  R-433). A figure, with the healing that NPC got beside it.
- **When a split left, and the chase**: the seconds from the first defender turning for it (the collapse's own
  reading, R-508: `common.TURN_CLOSE`, `TURN_S`) to the split's players making for their way out, read the same way turned round;
  and, once it has left, the seconds each defender who follows it stays away from his main fight. Figures; a fault
  of either kind is said only if it passes the check on unseen matches (R-713). Cut-offs from the data (R-741).

## 4. The team report (R-912; Sentences and Report lanes)
One part a team, for the whole game, in the order of the match:
- **Decisions**: each play the team called (a run, run again, a split, its answer, a push, the opening, the base res,
  the Lord push), with what it cost or gained in the chance of winning (the stand-in's price), and "right" or "wrong"
  only where its scenario's held-out test shows a gain (PLAN.md 1); elsewhere what was done and its cost, no verdict.
- **Execution**: under each play, that team's good play and faults from sections 3.1 to 3.5 and the existing whys,
  whether it was on offence or defence; deaths link to their death account, not repeated.
- **Figures**: the play's tier 3 figures, folded under it.
- Marking: each entry marked as the report's moments are now (`report-marks.js`).
The Sentences lane writes the entries from the records (`cases.accounts` extended); the Report lane lays out the two
parts (blue and red as in the match) and the marking. A prototype of the layout is put to him with the lists.
So that neither lane waits for the readings (PLAN.md 3), the Reading lane's first step is each new record's shape
(its fields, with one match's rows by hand): the Sentences lane writes against it and the Report lane lays it out.

## 5. Lists for his approval (round 2's one list)
**To be rebuilt by Opus in the form HANDOFF.md directs ("For Opus"): six groups in the order of a play, each a rule
drawn from the skill tags he has reviewed (R-753 to R-778), with only its exceptions for him to mark.** The tables
below stay as Opus drew them, for the rebuild. What Fable's check found in them:
- L4 lacked Dash (6,921 bars, the most carried speed skill), Natural Stride (864), Windborne Speed (733), "Lead the
  Way!" (338), Hasty Refrain (235) and nine more: the tag `speeds_up` gives 32. Out of it: Shadow of Haste (R-438),
  Primal Rage (it raises the damage he takes, Rule 25), Siphon Speed (it needs a foe).
- L3 lacked Enchanted Haste (667), Spotless Soul (154) and Spotless Mind (134), Holy Veil (126), Antidote Signet
  (65), Remove Hex (60), Divert Hexes, Pure Was Li Ming, and "Brace Yourself!" (246) against a knockdown: the tags
  give 23 skills that take a condition off an ally or the caster, 17 a hex, 5 that stop a knockdown.
- L2's row for Toxic Chill, Vile Miasma and Oppressive Gaze gave one setup for three: Toxic Chill wants a hex or an
  enchantment on the target, the other two a condition.
- L1 holds only setups on the target. A setup on the caster himself is missing: Wearying Strike (1,982 bars) gives
  its Deep Wound only where it takes a Dervish enchantment off its user, Wounding Strike (62) and Golden Fang Strike
  (279) likewise; an enchantment on a player is in the effects record. Ruled in (R-918): 3.5.
  Not readable: Spirit Burn, Essence Strike, Gaze from Beyond and Lamentation (a spirit in earshot: a spirit has no
  position), Lightning Strike and Smoldering Embers (Overcast is not in the record as such).
- The skill texts and the bar counts of L1 and L2 agree with `data/skills.json` and `data/skill_stats.json`.

Bars: the number of gvg.report bars carrying the skill (`data/skill_stats.json`, 2,123 matches). Each skill's text is
read from `data/skills.json` (the setup is in the text: its `requires` field is empty for all of them).

**L1, the attack's setups for tier 1 (and tier 3).** Proposed: the skills whose setup changes a spike.
| Skill | Bars | Its setup (from its text) | What is lost without it |
|---|---|---|---|
| Crushing Blow | 2,207 | target knocked down | the Deep Wound |
| Teinai's Wind | 737 | target Burning | 40..80 damage and the interrupt |
| Mind Burn | 658 | more Energy than the target | 15..60 damage and Burning, on adjacent foes too |
| Gash | 474 | target Bleeding | 5..20 damage and the Deep Wound |
| Cruel Spear | 441 | target not moving | the Deep Wound |
| Agonizing Chop | 359 | target has a Deep Wound | the interrupt |
| Mind Shock | 284 | more Energy than the target | 10..50 damage and the knockdown |
| Body Blow | 223 | target has Cracked Armor | the Deep Wound |
| Merciless Spear | 175 | target under 50% Health | the Deep Wound |
| Mind Freeze | 171 | more Energy than the target | 10..60 damage and the snare |
| Chest Thumper | 162 | target has Cracked Armor (Sundering Weapon, Lightning Surge and the like) | the Deep Wound |
| Steam | 133 | target Burning | 20..60 damage and Blind |
| Fierce Blow | 65 | target Weakened | the Deep Wound |
| Stoning | 80 | target Weakened | the knockdown |
| Axe Rake | 92 | target has a Deep Wound | 4..16 damage and the Cripple |
| Accumulated Pain | 91 | two hexes or more on the target | the Deep Wound |
| Pulverizing Smash | 33 | target knocked down | Weakness and the Deep Wound |
Left out, Claude's reasons: the interrupt skills (Power Spike, Complicate and the like: their setup is the target
casting, read already as interrupts), the knockdowns on a moving foe (Bull's Strike, "Coward!", Enraged Smash: the
victim's side is read; his word to add them), Auspicious Blow and Magehunter's Smash (only unblockable: the block why
covers it).

**L2, setups for tier 3 only (energy and pressure).**
| Skill | Bars | Its setup | What it gives |
|---|---|---|---|
| Castigation Signet | 1,138 | target attacking | 4..14 Energy |
| Glowing Gaze | 772 | target Burning | 5 Energy and more |
| Shock Arrow | 376 | target has Cracked Armor | 5 Energy and more |
| Glowing Ice | 209 | target under a Water Magic hex | 5 Energy and more |
| Toxic Chill | 144 | a hex or an enchantment on the target | Poison |
| Vile Miasma, Oppressive Gaze | 113, 97 | a condition on the target | the degeneration hex; Poison and Weakness |
| Freezing Gust, Icy Prism | 237, 50 | a Water Magic hex on the target | the damage in place of the snare; damage to all nearby |

**L3, removing a snare and preventing a knockdown (flag runs, escapes).**
- Cripple and other conditions: Dismiss Condition (1,264), Blessed Light (2,177), Purge Signet (893), Purge
  Conditions (775), Restore Condition (255), Mend Condition (174), Mend Ailment (96), Mending Touch (97), Smite
  Condition (67), Peace and Harmony (153), Mend Body and Soul (239, with spirits), Draw Conditions and Foul Feast
  (4,836 and 246: they take it on the caster), Life Sheath (1,782).
- Slowing hexes: Cure Hex (4,644), Blessed Light, Purge Signet, Reverse Hex (429), Deny Hexes (339), Smite Hex (198),
  Convert Hexes (146), Peace and Harmony.
- Knockdown: Aura of Stability (4,079) on another; the runner's own Balanced Stance (720) and Fleeting Stability (834).

**L4, a runner's speed skills.** Sprint (3,603), Dark Escape (2,978), Harrier's Haste (1,696), Fleeting Stability
(834), Rush (829), Storm's Embrace (823), Enchanted Haste (667), "Fall Back!" (545, the team's), Flame Djinn's Haste
(541), Whirling Charge (352), Armor of Mist (291), Enraging Charge (145), Godspeed (107, the team's, with an
enchantment), Gust (81), Featherfoot Grace (81). Shadow of Haste is left out (R-438, R-456: its flag mechanic is gone from the game).

**L5, defensive casting on a pusher** (the catalogue's "frontline hampered" list, read from the runner's side and
his team's): Weakness and Blind (any skill that causes them), Empathy, Faintheartedness, Clumsiness, Ineptitude,
Blurred Vision, Spirit Shackles, Shadow of Fear, Price of Failure, and the snares of "Snares on our attackers" on a
pusher who is chasing.

## 6. The order of Phase B (cheapest and surest first; Claude's, R-899)
0. The checks of section 2 as steps of the run (`casting.py cover` is the pattern, R-707), and each new record's
   shape for the other lanes (4).
1. 3.1 Saving a flag run (reuses the missed prot and interrupt machinery on a new unit).
2. The main fight of 6 v 6 or fewer while a split is out (R-914): an execution row as R-731 reads an even 8 v 8
   (`even_rows`). *Moved up from last: it is the surest, and the Sentences lane's item on the main fight needs it.*
3. 3.2 The runner pushed, his speed skills.
4. 3.4 Escapes from a collapse.
5. 3.4 Target choice by attempt, NPCs among the targets; NPC damage against the job.
6. 3.4 NPCs balled.
7. 3.5 Tier 3 figures, with each skill's table of setup against outcome. *Before tier 1, which rests on it.*
8. 3.5 Tier 1 setups on a failed spike, the caster's own among them (needs L1; the Mind skills as R-915 has them).
9. 3.3 The way the flag is run.
10. 3.4 Healing NPCs and the team.
11. The base res offset (R-907), from round 1's count at its trial. *It was on the plan's list and not in the order.*
12. 3.7's small readings, in this order (R-916: built last, to round 3 if not done): a snare ready and unused; the
    split's speed and escape skills; what became of each death (after 11); how fast NPCs fell; when a split left and
    the chase.
Each on the small set, `review.py score`, `compare.py` (no play may move: these are execution records); the unseen-
match check at round 2's trial.

## 7. Decided by Claude (his to overrule)
Opus's: "balled" at half the area attacks into the pit hitting two NPCs; a death "fed" by a chance within 10 s; a
speed skill's fault only where the runner was caught; NPC targets listed in order with no verdict on the order.
Fable's, at the check: a why of a setup needs the setup off by the record and no effect; none where no bar of the
team gives the setup, where the effect was on him already, or where Weakness and Cracked Armor are not told apart;
a skill mostly used without its setup is a figure only; a condition on an NPC is read from the condition rows and
said as a figure; "near the short way" is read from the data, cast range until then; an archer's Pin Down is told
by a caster who is no player; a knockdown on the runner is a chance from when a knockdown carrier is on him; the
runner's own removal counts; lists L3 to L5 follow the skill tags; the order of section 6. With R-915 to R-917: a
Mind caster who showed no high set has that said with the fault; whether a Mind skill's bonus came is read from the
record; when a split left and the chase are figures until they pass the check; Blurred Vision on a Lord's attacker
is checked against the Lord record before it is said.
