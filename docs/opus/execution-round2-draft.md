# Round 2, Phase A: execution on the split and on flag runs, the attack's setups, the team report (Opus, 2026-11-30)

The specification of round 2's new readings (R-908 to R-918, in `docs/RULINGS.md`). Written by Opus so the Reading
lane builds without designing. When it is built, its rows go into `docs/EXECUTION.md` (sections A to D, by who is at
fault) and its build notes into `docs/ENGINE_NOTES.md` section 44, as for every execution why. Section 5's lists are
approved (R-921); everything else is Claude's to settle and list (R-899).

**His answers of 2026-11-30, 21:46, filed by Fable the same night (R-921 to R-924):** the lists as six groups with his
changes (section 5); his account of one flag run worked into 3.1 and 3.2 (R-922); positioning and a flag dropped for a
split to round 3 (3.6, R-923); the first-minute errands of Druid's Isle and Isle of Meditation taken up, their
specification is 3.8 (R-924; drafted by Opus the same night, his questions on it outstanding).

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

### 3.1 Saving a flag run (R-910, R-922)
On every flag play of a team, for its runner, from pickup to capture or drop:
- **A snare not interrupted**: a cast on the runner of a skill in `interrupt_worth.json`'s "flag" list, with an
  interrupt ready, in range and with time to react (Rule 1), on a team mate or on the runner himself: his own
  interrupts are defence, and a miss with one ready is his fault (R-922). A player's Pin Down is on that list and can
  be caught, as a bow attack (R-727, R-922: he faults the runner for not interrupting it with Complicate up).
  Caltrops, "You're All Alone!" and Harrier's Grasp cannot be caught (the catalogue's note); an archer's Pin Down is
  no interrupt chance and is read from the outcome (R-909). *Corrected: the draft had Pin Down among the skills that
  cannot be caught.*
- **A knockdown or a spell at the runner not interrupted** (R-922): the same chance test on a knockdown skill cast at
  him (Hammer Bash) and on a spell cast at him that is on the lists of skills worth interrupting (Energy Surge, which
  "could have been Power Spiked"), with an interrupt ready on him or on a team mate. An interrupt he lands on a skill
  aimed at himself is his good play (Rapid Fire).
- **A snare or Cripple not removed**: Crippled or under a slowing hex for longer than the time to react, a removal
  that takes it off (group 2) ready on a team mate in range, or on the runner himself, with the energy for it, and
  none cast, or one cast late (Life Sheath ready and the Cripple left on him: a fault, R-922). Said with the seconds
  he stayed slowed after the chance. Where a removal of one condition was cast and the record shows which condition
  ended with it (the effects record: another condition's end at the cast, the Cripple still on him), the monk is not
  at fault: nothing he could do (R-922). Only where the record does not show it is the removal read as taking the
  Cripple: an upper bound, said so, as for Deep Wound (Rule 53).
- **A knockdown not prevented**: a knockdown on the runner while a knockdown prevention (group 3) was ready on a
  team mate in range with the energy. A monk out of range is no fault for the cast (R-922; whether he could have
  stood in range is positioning, round 3, R-923). The chance begins when a pusher who carries a knockdown is on him
  (the push record, notes 16), or at the knockdown skill's cast if that is earlier: Aura of Stability is cast ahead
  of a hammer (tactics `M6`), not at the swing. An instant knockdown with no pusher on him before it ("Coward!") is
  no fault.
- **Good play, each team's own entry** (R-912, R-922): a Cripple or snare taken off quickly, a prevention or a prot
  landing ahead of the knockdown or the burst (Guardian, Aura of Faith), an interrupt landed on a snare; and for the
  other team the snare, knockdown or interrupt that landed.
- **Cost**: seconds of flag time, from the slowed time at the runner's normal speed (50% slower for a Cripple, the hex's
  own figure for a hex) plus the knockdown's length; and a death if he died within 10 s of the chance. The run's own
  measure stays its arrival against the hall's usual (R-427).

### 3.2 The runner pushed, and his speed (R-910, R-922)
- **His speed skills** (group 1: the skills tagged as a speed boost, with R-921's exceptions): one ready and unused
  for the whole of a run longer than its recharge, or not used while snared or pushed. A figure on the run (seconds he
  could have saved), a fault only where he was caught: pushed, knocked down or killed after the chance. A boost a
  team mate casts on him ("Fall Back!", Windborne Speed) is the team's, read the same way.
- **His defence when pushed** (a push on a flagger, ENGINE_NOTES 16): his own stance, self-heal or escape ready and
  unused (catalogue A, "His own stance, escape or self-heal unused when ready", built here), and a skill of group 4
  ready and not cast on the pusher (Weakness on a warrior, Blind on an attacker, Empathy). Read over the whole push,
  each time the skill is ready again, not once (R-922: Empathy up and not cast for a while is a fault; each cast of
  it on the pusher is good play).
- **His team's help on the pusher** (the catalogue's "No peel" row, built as a missed chance for the run): none
  while he was pushed is the row's fault. The help he named is good play, said for the team (R-922): a team mate
  attacking the pusher, a hex of group 4 on him, Energy Surge on pushers balled together.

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
- **Tier 1, a why on a spike that did not kill**: a skill of group 5 that finished on the spike's target, whose
  setup was off by the record as it landed and whose effect did not come (2: both, never the setup alone). Not said
  where the effect was on him already (a Deep Wound he had), where Weakness and Cracked Armor are not told apart, or
  where no bar of the team carries a skill that gives the setup (that is the build, R-539, not execution: Body Blow
  on a team with no Cracked Armor). Said on the attempt beside the strip and Deep Wound whys, with what it lost: the
  skill's extra damage at the caster's rank from its text (`prog`), the Deep Wound, knockdown or interrupt not given.
  A skill that goes in without its setup in most of its casts over the counted matches (2) is a figure only (tier 3);
  Chest Thumper stays in tier 1 at his word, a team that runs it being held to having Cracked Armor ready (R-921).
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
- **Tier 3, figures over a play, each team** (no verdict, R-911): for each skill of groups 5 and 6 cast in the play,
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
The path of an escape and half-running (R-909; asked again and given no round, R-924); too deep and a monk following
(R-834, paused); positioning to play defensively, a runner or monk who could have stood in range and did not, and a
runner dropping the flag to answer a split (both round 3, R-923); what the coverage grid (`docs/PLAN.md`, 12) gives
to round 3.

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
- **The split's speed and escape skills kept for its escape**: 3.2's reading on a split player: one of group 1 or an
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

### 3.8 The first-minute errands: Druid's Isle's vine seed, Isle of Meditation's obelisk (R-878, R-880, R-924; Opus, 2026-11-30, night)
**Replaced by `docs/opus/spec-3.8-vine-obelisk.md` (2026-12-02: all stored matches, R-970, R-971); what follows is history.**
**Amended by him, 2026-12-01 (R-936): the obelisk is not a first-minute errand and is to be handled differently; this section is built for the vine seed alone, and of the obelisk's parts below only the one line a cap is built for now (R-937; the `other_stand` check stands, R-931).**
Taken up at his answer of 21:46 to grid question (4) (R-924) for the two halls with an object that have counted matches. They
are decisions of the opening (R-878), read for each team, with the other team's answer as its mirror. Warrior's Isle,
Frozen Isle, Isle of Wurms and Burning Isle wait for their matches (REDESIGN.md, What waits 6). The flag's way on
Druid's Isle stays execution (3.3; R-879, R-882), and rests on this section's seed state.

**What the data shows** (Opus, a scratch script outside the repository, on the counted matches only: 75 of Druid's
Isle, 80 of Isle of Meditation; the 41 and 50 fetched since are read once round 1's Train batch takes them in, R-901).
- **The seed is in gvg.report's record.** The objectives' carrier inferences hold the two seeds as objects with a
  position every few seconds, and at times the player carrying them (the object's type number differs by match: 47
  and 48 most often). The engine reads none of it; notes 39 read the cap from the bridge alone. *To check first
  (R-707), step 0 of 3.8:* that the type is told from the flags' by where it first lies (a seed spawns in a base, beside
  its Guild Lord or its seed point), on every counted match.
- **Two signs of a cap, which disagree.** A seed object within 350 of a capping circle (the labels' outer "Vine seed"
  points, R-317) by 1:30: 41 seeds in 38 of 75 matches. A living player on the middle third of a Bridge area by 1:30
  (notes 39): 21. The bridge misses a vine nobody walked; the object over-counts a seed carried past the circle (base
  B's circle lies on the ordinary way to the stand) or put down beside it. The cap is to be read as the seed object's
  last record at the circle (it stays there or goes), checked against the first crossing on every match where both
  exist; a seed read as capped with no crossing in the whole match is said as such.
- **The labels make notes 39's crossing unequal.** Base A's Bridge area has its middle 1,400 from its circle; base B's
  has its middle 155 from it, so a player standing on base B's circle reads as on its bridge. The crossing is read on
  the third of the bridge at the base's end instead (decided by Claude, section 7).
- **A team can grow a vine into the enemy's base.** Of the 41 early seeds at a circle, 12 were brought by the team
  whose base the circle is not, its own seed taken to their circle: Dz v ohno (https://gvg.report/report/0ac3b55c-5222-5954-acdb-c264654a916e#map):
  Dz's Warrior put Dz's seed on ohno's circle at 0:29, and five of Dz crossed the new vine into ohno's base by 0:39;
  Men v fM 0:28, EDGE v cope 0:33, Dz v xxx 1:18 the same. So the seed is two plays: on one's own circle a short way
  home for one's flag that is also a back way in for the enemy; on theirs, a way into their base for a split. Over
  the whole of the matches, on the bases that had a vine, its own team crossed it 705 times and the enemy 442.
  **His answers (2026-11-30, 22:25):** a vine stays up for the whole match; either team can pick up, and so steal,
  either seed; a seed dropped off its circle does knock down as the wiki says, but is not used as a weapon in GvG.
- **Who goes and when.** The seed reaches the circle at 0:23 to 0:53 in the opening's cluster (half by 0:30), then the
  caps thin out (1:32 to 24:22, the bridge's reading). Carriers of the 41: Dervish 17, Warrior 7, Monk 5,
  Elementalist 5, Ranger 4, Ritualist 2, Paragon 1. From the circle to the first crossing, 4 to 11 s on most.
- **The obelisk is capped, rarely, and a put-down there is not a cap.** A flag was put down within 400 of the
  Obelisk flag stand 5 times in 3 of 80 counted matches. *Corrected by him (22:25):* in Fun v hook
  (https://gvg.report/report/0e2a7988-e373-516e-af33-d673edbcf52c#map) Fun's Elementalist only dropped the flag there and
  took it up again at 0:58, 2:30 and 3:45 (the 4:05 capture at the tower is hook's); the caps are MBP v Dz
  (https://gvg.report/report/ad347cfb-1179-5a06-a484-37aa63bfebd4#map), Dz's, at 0:40 (the drop the draft took for it is at 0:32)
  and True v Apes (https://gvg.report/report/366b75bc-9286-522b-a3a0-b9c199291d1a#map) at 1:27 (not 1:18): 2 caps in 80.
  What tells them apart in the record: in both caps the flag object put down at the obelisk is followed by a new
  flag object at a spawn, with no pickup between (0:38 and 1:22 on gvg.report's clock, a few seconds before his
  times); in Fun v hook no flag appears at a spawn until 4:05. In MBP v Dz the cap is Dz's (his correction of 22:31:
  "it is Dz who caps"), as gvg.report's inferred carriers have it (a Dz player puts the flag down at the obelisk at
  0:32, another takes it up at 0:37). *Step 0 of 3.8 for the obelisk:* the cap read as a put-down at the obelisk stand
  followed by a flag at a spawn with no pickup between, checked on his two caps and Fun's three drops; the capping
  team from the inferred carrier, checked against the players standing at the obelisk at that second. *For Fable, a check (R-452):* the
  engine's `other_stand` (`moments.py`) ends a flag's life "back from the hall's other flag stand" on a put-down near
  the obelisk with no enemy near, so it likely reads Fun's three drops as caps: how many plays that moves is to be
  said. REDESIGN.md's "no capture there in 40 replays" is now 2 caps in 80 counted matches.
- **The obelisk's effect leaves no trace.** No fire damage from an unlabelled NPC lands on a player in the 80 matches:
  the beach statues' Fireballs are not in the record. Holding the obelisk does the extra damage the wiki gives (his
  answer, 22:25), but who holds it is a state read from the last cap, and what it did is not measurable. Standing near the obelisk says nothing: it is 2,472 from the tower stand, on the way, and
  players of 60 of the 80 matches pass within 400 of it.

**The reading (Reading lane; a new kind of play, put to him before it is built, R-899).**
- **The seed, each team, each match: one decision with four answers** (his answer (a), 22:25): its seed kept home,
  put on its own circle, put on theirs, or capped later; a split through the vine is read as the split it is (3.4).
  Either seed can be taken up by either team (his answer), so each cap is said with whose seed it was and who
  carried it (a stolen seed said as stolen). A seed dropped off a circle is no play of its own (not used as a weapon in
  GvG, his answer): it is part of its carry, and no knockdown reading is built. With the time, the carrier, and
  who went with him (players within cast range of him, 1,250, `common.CAST_R`, as the seed reached the circle). "At the
  start" is by 1:30 (the end of the opening's cluster, from the data, R-741); a later cap is said with its time and the
  play it fell in (a split, a run).
- **The vine state through the match**, kept on the match like the flag lives: each base's vine up from its cap to
  the match's end (a vine stays up, his answer). 3.3
  reads the flag's way from it (before its own vine is up the long way is no fault), and every crossing is said with
  the vine it used: a team's runs home over its own vine; a team's players into their base over a vine (a split or a
  collapse by that way); the enemy into one's own base over one's own vine.
- **What it costs, in the play's units** (section 1): flag seconds (each run home over the vine against the long way's
  usual, the two routes' usual times of 3.3); the opening's player-seconds (the carrier and those with him away from
  the stand until they reach it or a fight); kills, NPCs and deaths of the plays that went through a vine (the split's
  own account, 3.4); and, for a team that capped its own circle, the enemy's entries into its base over that vine
  with what they took (his answer, yes to both, 22:25), said as figures beside the decision's price. Priced as the opening is, by the stand-in (R-904), and said as what was done and its cost; "right"
  or "wrong" only where the scenario's held-out test shows a gain (75 matches: "too few to call" until more are taken in).
- **The other team's side**: its answer to the seed (its players on the carrier or at the circle within the time to
  react; its use of the other's vine; its defence at its own back once a vine into its base is up). Execution on the
  errand itself is what is read already: the carrier's death, a knockdown on him, a snare (3.1's form, on the carrier).
- **The obelisk, each match**: a cap is one line, team, runner and time, with the flag it spent (the run's own cost, as
  any run to the Obelisk flag stand is told now, `jobs.py`) and who held the obelisk from then; a flag only dropped
  there and taken up again is no cap and no line. No family, no price of its own, no verdict: 2 caps in 80 matches
  cannot be tested; counted at every batch, as the halls with no matches are.
- **Where it is said**: the opening's account (round 1's) gains one line a team for its errand; the team report's
  opening carries it with its costs; the coverage grid's row "The opening: the halls' first-minute errands" moves to
  round 2 for these two halls (PLAN.md 12, for Fable).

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

## 5. Lists (approved 2026-11-30, 21:46; R-921)
The lists are the six groups of `docs/opus/round2-lists.md`, each a rule drawn from the skill tags, with his answers
at its foot. They replace L1 to L5: group 1 is L4 (speed), group 2 and group 3 are L3 (a snare taken off, a knockdown
stopped), group 4 is L5 (defence on a pusher), group 5 is L1 (tier 1), group 6 is L2 (tier 3). As he left them:

| Group | Rule | His changes to the defaults put to him |
|---|---|---|
| 1. Speed on a run | tagged as a speed boost; Shadow of Haste, Siphon Speed, Primal Rage out; Godspeed only while enchanted; "Lead the Way!" only with an ally in earshot | none |
| 2. A Cripple or slowing hex taken off | tagged as removing conditions or hexes from an ally or the caster; Mend Body and Soul, Recovery out | Spotless Soul and Spotless Mind out; Holy Veil in |
| 3. A knockdown stopped | tagged as stopping disables | Ward of Stability out: Aura of Stability, Fleeting Stability, Balanced Stance, "Brace Yourself!" |
| 4. Defence on a pusher | tagged as stopping damage on a foe, and the snares of the snare reading on a pusher who chases; Backfire, Decapitate, Gaze from Beyond out | Oppressive Gaze in with no condition asked; Steam only where the pusher is Burning |
| 5. Setups that change a spike (tier 1) | the skill's damage, Deep Wound, knockdown, interrupt or Daze hangs on the target's state or the caster's own (R-918) | Chest Thumper stays; Body Blow, Stoning, Augury of Death to group 6 |
| 6. Setups as figures (tier 3) | the setup gives energy, a pressure condition, splash or a snare | Angorodon's Gaze, Melandru's Shot, Mystic Twister in; Bull's Strike, "Coward!", Enraged Smash in, as casts on a moving target out of all casts |

Built as one data file read by the engine, each group its rule over `data/model/skill_tags.json` and its named
exceptions (as `data/model/interrupt_worth.json` holds the skills worth interrupting), so that a skill tagged later
falls into its group without a new list.

His account of Men v RACK, 0:57 to 3:53 (the grid's question 3; `docs/opus/grid-q3-men-v-rack.md`) is filed as R-922
and worked into 3.1 and 3.2 above: a player's Pin Down can be interrupted; the runner's own interrupts, on a snare, a
knockdown or a spell cast at him; which condition a removal took, where the record shows it; the defence on the
pusher read over the whole push; the team's help on the pusher and the good play to say. The moments of that run are
the first test of 3.1 and 3.2 on the development set (the match is counted): each fault and each "no fault" he named,
at its time, read as he read it.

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
8. 3.5 Tier 1 setups on a failed spike, the caster's own among them (group 5; the Mind skills as R-915 has them).
9. 3.8 The vine seed and its state through the match (step 0's checks first: the seed objects, the cap against the
   crossing, the obelisk's cap against his two and Fun's three drops), then 3.3 on it; the obelisk's line with them.
10. 3.3 The way the flag is run.
11. 3.4 Healing NPCs and the team.
12. The base res offset (R-907), from round 1's count at its trial. *It was on the plan's list and not in the order.*
13. 3.7's small readings, in this order (R-916: built last, to round 3 if not done): a snare ready and unused; the
    split's speed and escape skills; what became of each death (after 12); how fast NPCs fell; when a split left and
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
is checked against the Lord record before it is said. With R-921 and R-922: Chest Thumper is the one exception to
"mostly used without its setup is a figure only", and stays no fault where no bar of the team gives Cracked Armor; an
archer's Pin Down is no interrupt chance; a spell at the runner is a chance only if it is on the lists of skills
worth interrupting; the lists are one data file of rules over the skill tags. With 3.8 (Opus): a seed is capped at its last record at the circle, checked against
the first crossing; the crossing is read on the bridge's third at the base's end (the labels put base B's middle
third on its circle); "at the start" is by 1:30, the end of the opening's cluster; who went with the carrier is who
stood within cast range of him as the seed reached the circle; the obelisk is a line with no family or price of its own.
