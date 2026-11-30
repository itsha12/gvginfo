# Round 2, Phase A: execution on the split and on flag runs, the attack's setups, the team report (Opus, 2026-11-30)

The specification of round 2's new readings (R-908 to R-912; their text in `docs/opus/round2-plan-draft.md`). Written
by Opus so the Reading lane builds without designing. When it is built, its rows go into `docs/EXECUTION.md` (sections
A to D, by who is at fault) and its build notes into `docs/ENGINE_NOTES.md` section 44, as for every execution why.
Section 5's lists wait for his approval; everything else is Claude's to settle and list (R-899).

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
fine (Rule 2), the unseen-match check (9 of 10 groups) unless ruled by name (R-842), a reading that fails fails loudly
(R-460).

## 2. The data (checked 2026-11-30 on a stored replay, Nomad's Isle, `2026-11/03f3bd70-5f0b-551f-a9f5-32195602189b`)
- **NPCs have no positions**: no NPC of the 50 in that match has a track. Balling NPCs is therefore read from hits,
  not distance (3.3).
- **Knights' targets are recorded**: every knight attack start and damage event names its target (`at`, `dm`).
- **Every condition names the skill that caused it**: a Cripple carries its skill id (in that match 28 from Pin Down,
  18 from Caltrops), Burning likewise (32 from Burning Arrow). Pin Down is cast by the archers there (36 casts, with
  their target), so "Crippled by archer Pin Down" is the Cripple whose skill is Pin Down and whose caster at that time
  is an archer agent (a ranger player may carry Pin Down too: told apart by the caster).
- **Conditions on a target at a moment** come from the condition record (`co`, `cr`): Burning, Bleeding, Crippled,
  Weakness, Deep Wound, Blind, Cracked Armor and the rest, as `execution.py` already reads Cripple.
- **Weapon sets**: each player's held set every second (`w` on the track) and his sets' labels; the energy of a set is
  not in the trim. gvg.report's energy model (least and most every two seconds, the extras file) is the source of a
  player's energy; a high set is +30 Energy always (R-911). To check on the small set before Mind skills are read:
  that the model's most energy rises by about 30 when a player swaps into his high set, which tells which set is high.
- **Adrenaline is not in the replays** (`docs/EXECUTION.md`, limits): a setup that hangs on adrenaline cannot be
  judged ready; such skills are read only where the setup is on the target.

## 3. The readings (Phase B, Reading lane)

### 3.1 Saving a flag run (R-910)
On every flag play of a team, for its runner, from pickup to capture or drop:
- **A snare not interrupted**: a cast on the runner of a skill in `interrupt_worth.json`'s "flag" list, with an
  interrupt of his team ready, in range and with time to react (Rule 1). Pin Down, Caltrops, "You're All Alone!" and
  Harrier's Grasp cannot be caught (the catalogue's note).
- **A snare or Cripple not removed**: Crippled or under a slowing hex for longer than the time to react, a removal
  that takes it off (list L3) ready on a team mate in range with the energy for it, and none cast. Said with the
  seconds he stayed slowed after the chance.
- **A knockdown not prevented**: a knockdown on the runner while a knockdown prevention (list L3) was ready on a team
  mate in range with the energy, the knockdown skill's cast visible for the time to react (Rule 1 from the cast's
  start; an instant knockdown, e.g. "Coward!" or a melee hit, gives no chance and is no fault).
- **Cost**: seconds of flag time, from the slowed time at the runner's normal speed (50% slower for a Cripple, the hex's
  own figure for a hex) plus the knockdown's length; and a death if he died within 10 s of the chance.

### 3.2 The runner pushed, and his speed (R-910)
- **His speed skills** (list L4): one ready and unused for the whole of a run longer than its recharge, or not used
  while snared or pushed. A figure on the run (seconds he could have saved), a fault only where he was caught: pushed,
  knocked down or killed after the chance.
- **His defence when pushed** (a push on a flagger, ENGINE_NOTES 16): his own stance, self-heal or escape ready and
  unused (catalogue A, "His own stance, escape or self-heal unused when ready", built here), and a skill of list L5
  ready and not cast on the pusher (Weakness on a warrior, Blind on an attacker); his team's help on the pusher (the
  catalogue's "No peel" row, built as a missed chance for the run).

### 3.3 The way the flag is run (R-910)
On Isle of Jade, Imperial Isle and Druid's Isle, the route already recorded on each run (`flags_record`):
- **Short way, and he died on it**: "likely wrong" (his words), said with the death.
- **Long way while the short way was open and no enemy player stood within 1,000 of the short route's path** during
  the time he would have taken on it: wrong, said with the seconds lost (the two routes' usual times). Druid's Isle:
  the short way exists only once his own vine seed is capped (the first crossing of the bridge, REDESIGN.md); before
  that the long way is no fault.
- Claude's cut-off, listed: 1,000 (about an aggro circle); his to overrule.

### 3.4 Execution on the split (R-909)
For the players of a split and the defenders who answer it, over the split's phases (`jobs.py`):
- **Target choice by attempt**: each kill attempt's target against the job (`execution.objective`, attempt by attempt
  in place of over the play), and NPCs among the targets: on a job to take NPCs, damage on NPCs by kind (archers,
  knights, Bodyguard, Lord) is listed in the order it went in. No verdict on the order of NPCs until he rules one
  (put to him in the team report's first marking).
- **NPC damage taken against the job**: NPC damage on a split player whose job is to hold, survive or keep defenders
  busy (not to take NPCs): listed with its amount and the deaths it fed into. A fault where it fed a death.
- **NPCs balled** (Dervishes and warriors only, R-909): on a job to take NPCs with a Dervish or a warrior in the split,
  (a) the knights' targets: both knights on one player of the split, or on two; (b) each scythe or warrior area attack
  (`execution`'s balling reading, turned on NPCs): how many NPCs it hit. Said "balled" where at least half of the area
  attacks into the pit hit two NPCs or more; "not balled, knights on two targets" where the knights spent most of the
  time on two players. No positions are needed (2).
- **Escapes from a collapse**: in the seconds after the defenders reach the split (ENGINE_NOTES 13, the collapse),
  (a) a snare on a split player that a ready interrupt could have stopped, (b) a Cripple or slowing hex a ready
  removal could have taken off, each with the death it fed or the seconds it cost, and (c) a split player Crippled by
  the archers' Pin Down while leaving (2), said from the outcome, no dodge (R-909). The mirror, each team's own: the
  defenders' snares, interrupts and Cripples landed on the escape are their good play.
- **Healing NPCs and the team** (What waits 9): heals on the team's own NPCs by NPC and by kind, during a split on
  its base and during the Lord push. A figure only, as R-291 asked, until he rules on what is wrong.

### 3.5 The attack's setups (R-911)
- **Tier 1, a why on a spike that did not kill**: a skill of list L1 landing on the spike's target without its setup
  in the record at the moment it landed (the condition on the target, the caster's energy against the target's). Said
  on the attempt beside the strip and Deep Wound whys, with what it lost: the skill's extra damage at the caster's
  rank from its text (`prog`), the Deep Wound or knockdown or interrupt not given. For a Mind skill the caster counts
  as having had the energy where his energy, or his energy plus 30 when he held another set than his high set (2),
  was more than the target's.
- **Tier 3, figures over a play, each team** (no verdict, R-911): for each skill of lists L1 and L2 cast in the play,
  casts with the setup out of all casts ("Glowing Gaze 30 times, twice on a Burning target"); spells cast at a target
  under Spell Breaker out of all spells at him (the spell immunity reading, `execution`, counted by caster); interrupts
  missed out of chances (the existing chance tests, summed). Shown in the team report beside the play.
- **Tier 2, a wasted cast as a fault**: not built (R-911).

### 3.6 Not built in round 2
The path of an escape and half-running (R-909); too deep and a monk following (R-834, paused).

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

## 5. Lists for his approval (round 2's one list)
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
| Toxic Chill, Vile Miasma, Oppressive Gaze | 144, 113, 97 | a hex, enchantment or condition on the target | Poison, the degeneration hex, Poison and Weakness |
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

## 6. The order of Phase B (cheapest and surest first)
1. 3.1 Saving a flag run (reuses the missed prot and interrupt machinery on a new unit).
2. 3.2 The runner pushed, his speed skills.
3. 3.4 Escapes from a collapse.
4. 3.4 Target choice by attempt, NPCs among the targets; NPC damage against the job.
5. 3.4 NPCs balled.
6. 3.5 Tier 1 setups on a failed spike (needs L1, and the high set check of 2 for Mind skills).
7. 3.5 Tier 3 figures.
8. 3.3 The way the flag is run.
9. 3.4 Healing NPCs and the team.
10. The main fight of 6 v 6 or fewer while a split is out (R-914): an execution row as R-731 reads an even 8 v 8.
Each on the small set, `review.py score`, `compare.py` (no play may move: these are execution records); the unseen-
match check at round 2's trial.

## 7. Decided by Claude (his to overrule)
The 1,000 distance for an enemy near the short way; "balled" at half the area attacks into the pit hitting two NPCs;
a death "fed" by a chance within 10 s; a speed skill's fault only where the runner was caught; NPC targets listed in
order with no verdict on the order; Mind skills judged with energy plus 30 off the high set (confirmed by him, R-911).
