# Groundwork for round 2's steps 7, 8, 6 and 11, and the Lord record's Blind misses (Opus, 2026-12-02)

Asked by his word of 2 December (HANDOFF "Next" 1, 3 and 4): the data checks (R-707) and a short specification for
each item, so that the Reading lane checks and builds from it. Nothing is built; no file outside `docs/opus/` changed.
The specification these steps belong to is `docs/opus/execution-round2-draft.md` (sections 2, 3.4, 3.5, 3.7); this
note does not repeat it, it says what the data allows and what to build.

**How it was checked.** The engine code read is `round2-reading` **d5f7292c** (`execution.py`, `jobs.py`,
`data/model/round2_lists.json`, `skill_tags.json`, `interrupt_worth.json`). The data is the stored replays and
extras of the `replays` branch (226b2103), read raw by scratch scripts outside the repository. The sample: counted
matches (`data/model/counted.json`) from 6 September with an extras file, **leaving out the 82-match development set**
(review key, golden, line-up and whole-game matches) and the henchman games: a pool of 940. Most checks use 60 of
them (seed 3); the Lord check uses all 940, since a miss through Blind is rare. Every figure below is from that
sample unless it says otherwise.

| Item | State | Checked against |
|---|---|---|
| A. The Lord record's Blind misses and Blurred Vision (R-707 for R-917) | **done**: the record cannot be used; read from the hex and the condition instead | d5f7292c, 940 matches |
| B. Step 7, tier 3 figures: setups, spell immunity, interrupts | **done** for the data; two skills open (Wounding Strike, Agonizing Chop) | d5f7292c, 60 matches |
| C. Step 8, tier 1 setups on a failed spike | **done** for the data; groups 5 and 6 are not in the lists file yet | d5f7292c, 60 matches |
| D. Step 6, NPCs balled | **done**: readable from hits and knights' targets, no positions | d5f7292c, 60 matches |
| E. Step 11, healing NPCs | **done**: readable from the extras' heal rows | d5f7292c, 60 matches |

## A. The Lord record's misses through Blind, and Blurred Vision (R-917; R-707) — done

**The question** (R-917, HANDOFF "Next" 3): the Lord push account is to say which defender blinded or blurred the
players attacking a Lord. Does gvg.report's Lord record ("an attack on a Lord missed through Blind", worth 30)
include misses through Blurred Vision?

**What the record holds** (`Extras.lord_record`, the extras' `lord.events`: a damage row carries a "Blind miss
worth"). In all 940 matches:
- Only **3 rows** carry a Blind miss (3 matches: 1bfe590c, 750186c6, 45a78828), each worth 30 with 0 damage. In all
  three the attacker was **Blind** by the effects record and by the condition rows; **none under Blurred Vision**.
  The team scores' `blind` is non-zero in the same 3 matches only.
- Meanwhile the replays show **137 attack starts on a Lord by a Blinded attacker** (27 matches) and **170 under
  Blurred Vision** (21 matches; 2 under both), by the effects record (`effects`: Blind as the condition `blind`,
  Blurred Vision as skill 235 on the attacker) against the attack starts (`at`) whose target is a Lord.
- Of those attack starts, the share followed by damage from the same attacker on the Lord within 2.5 s: 86% with
  neither, **76% under Blurred Vision**, **47% Blinded**. (A rough test: the damage can be another attack or a spell;
  it shows that both work on a Lord's attackers and that the record books almost none of it.)
- Who put it there: the effects record names the caster of every Blurred Vision on a Lord's attacker (49 of 49
  intervals) and of 27 of 48 Blinds (Blinding Flash, Blinding Surge, and others; 21 with no skill or caster).
- Separately, the record books a Blind **put on a Lord** (`condition` rows, 71 matches), which R-917 says is not what
  counts; that stays inside the rebuilt score as nobody's play (R-917, unchanged).

**Finding.** gvg.report's "missed through Blind" holds no miss through Blurred Vision, and catches about 3 of some
137 attacks thrown Blinded. It cannot carry the Lord push account's line. R-917's fallback applies, and to Blind as
well as Blurred Vision.

**Specification (Sentences' line in the Lord push account; Reading supplies the record).** For each attack start on
a Lord (`at`, target the Lord) inside the Lord push: the attacker's state from the effects record at the start (Blind,
Blurred Vision; the condition rows as a second source for Blind, which agreed in all 3 cases above). A figure a
defender and a team: "Crew's Mesmer blurred 2 of One's attackers on the Lord for 9 attacks; One's Dervish attacked
the Lord Blinded 6 times", with the caster where the effects record names him and "not recorded" where not (never
guessed). The attackers' side, R-917's "left it on them": the removal of group 2's rule (hexes for Blurred Vision,
conditions for Blind), ready on a team mate in reach and free to cast (`execution._first_free`, the reading 3.1 uses)
while it was on, and the seconds it stayed. No miss count is said as a fact (a miss is not recorded per attack); the
30 a miss in the aggressiveness score stays gvg.report's and is said only where the record books it. Decided by
Claude: the 2.5 s damage test above is a check, not a reading; it is not built.

## B. Step 7: a play's figures, tier 3 (3.5's last items) — done, two skills open

Three figures a play and a team: casts of groups 5 and 6 with their setup out of all casts; spells into spell
immunity; interrupts taken out of chances. With them the table of setup against outcome for each skill, printed by
the run (the check step 8 rests on).

### B1. The lists: groups 5 and 6 are not built in d5f7292c
`round2_lists.json` holds groups 1 to 4 and `execution.GROUP_RULES` rules 1 to 4. The tags cannot give 5 and 6 by a
rule alone: `trigger` says "has a condition" or "health below" without which condition or how far, and the caster's
own setups (Wearying Strike, Wounding Strike) carry no trigger at all. **Specification:** groups 5 and 6 go into
`round2_lists.json` as a table a skill (his approved lists, `docs/opus/round2-lists.md` 5 and 6 with his answers),
each row naming its setup and its effect, read by one function (`setup_of(name)`), with a check that every name is in
the tag file (R-460, as `group(n)` does):

| Setup kind | Read at the landing from | Skills (examples) |
|---|---|---|
| target knocked down | the knockdown record (`knockdowns`) on him in the 3 s before | Crushing Blow, Pulverizing Smash |
| a condition on the target | the effects record on a player; the condition rows on an NPC (section 2) | Gash, Chest Thumper, Fierce Blow, Axe Rake, Teinai's Wind, Steam, Agonizing Chop, Glowing Gaze, Shock Arrow |
| two hexes or more | the effects record (hexes, family `h`) | Accumulated Pain |
| health under half | the track's `hp` | Merciless Spear, Augury of Death |
| target not moving | the track's state | Cruel Spear |
| more energy than the target | gvg.report's energy model, both players (R-915) | Mind Burn, Mind Shock, Mind Freeze |
| a Dervish enchantment taken off the caster | the effects record on the caster: one ending at the landing | Wearying Strike, Wounding Strike |
| an enchantment on the caster | the effects record on the caster | Golden Fang Strike |

The effect a row: a new condition of that kind on the target inside the cast's window (never the named one,
section 2), a knockdown (the knockdown record), or an interrupt (the interrupts record, interrupter and target).

### B2. The landing time
A finished cast is the caster's `cs` followed by his next `cf` (the `cf` carries no skill). **Found:** a spear
attack has no `cf` (a Paragon's shout runs beside it): Chest Thumper went "unfinished" 167 times of 220 that way.
Read with the first damage row from the caster on the target after the start, it reads as the others do. The
reading takes the landing as the `cf` where there is one, else the first damage row of the caster on the target
within 6 s (a projectile's flight), else the cast is "not read" and counted as such.

### B3. Setup against outcome, 60 matches (finished casts on players)
| Skill | On, effect | On, none | Off, effect | Off, none | Already on him |
|---|---|---|---|---|---|
| Crushing Blow (down; Deep Wound) | 983 | 117 | 5 | 73 | 57 |
| Gash (Bleeding; Deep Wound) | 558 | 75 | 7 | 89 | 105 |
| Chest Thumper (Cracked Armor; Deep Wound; landing by damage) | 136 | 22 | 18 | 29 | 17 |
| Fierce Blow (Weakness; Deep Wound) | 16 | 6 | 2 | 10 | 0 |
| Axe Rake (Deep Wound; Cripple) | 70 | 8 | 1 | 26 | 13 |
| Steam (Burning; Blind) | 72 | 4 | 0 | 8 | 3 |
| Teinai's Wind (Burning; interrupt), target casting | 18 | 1 | 0 | 10 | |
| Wearying Strike (Dervish enchantment off; Deep Wound) | 841 | 145 | 8 | 13 | 32 |
| Golden Fang Strike (enchanted; Deep Wound) | 105 | 32 | 1 | 24 | 9 |
| Mind Burn (more energy; Burning) | 377 | 20 | 15 | 17 | 92 |
| Mind Shock (more energy; knockdown) | 144 | 18 | 9 | 8 | 8 |
| Stoning (Weakness; knockdown) | 6 | 3 | 0 | 4 | |
| **Wounding Strike** (Dervish enchantment off; Deep Wound) | 68 | 5 | **82** | 13 | 4 |
| **Agonizing Chop** (Deep Wound; interrupt), target casting | 1 | 0 | 0 | 3 | |

Setup only (the effect is energy, not in the record): Glowing Gaze on a Burning target 208 of 270, Shock Arrow on a
Blinded one 12 of 89.

**Findings.** Fable's table of 30 November is borne out on matches it did not use: with the setup on the effect
comes nine times in ten or more; with it off, almost never. **Teinai's Wind's effect is an interrupt** (its text),
not a knockdown as `round2-lists.md` 5 has it: read only where the target was casting as it landed (19 and 10 casts
here); on 213 casts he was not acting and the effect cannot be read (its extra damage is the only trace). The same
for Agonizing Chop (4 readable of 34). **Open, for Fable:** Wounding Strike's test does not separate (82 Deep Wounds
with no Dervish enchantment ending in the half second after the landing); in the cases looked at the enchantment ended
0.7 s after the landing or not at all. Wearying Strike separates with the same window, so the window is not the whole
answer; Fable reads a handful of these before Wounding Strike goes into tier 1. Until then it is tier 3.
The energy model answered for both players in all 608 Mind Burn and Mind Shock casts (R-915's comparison is readable
for every target).

### B4. Spells into spell immunity
**Found:** Spell Breaker is on **no bar** in 300 sampled matches, nor Obsidian Flesh. The spell immunity played is
**Aegis (PvP)** (1 to 3 s, "cannot be the target of hostile spells, and attacks against this party member fail"; 520
bars in 300 matches), which `execution`'s `immune` reading already counts. In 60 matches (31,473 spells at enemy
players):
- **Aegis landed while the spell was being cast: 178 spells, 161 of them stopped** (`cx`). The defence's good play,
  and a figure for the caster's side ("4 spells cancelled by Aegis").
- **Begun at a target already under Aegis: 76**, of which 61 finished; of those 61, 27 were followed by damage from
  the caster on him. The effects record's ends of a 1 to 3 s enchantment are not sharp enough to call a spell begun
  under it a fault by the record alone. **Open (R-707):** Fable checks a handful against the cast's own outcome
  before this half is said.

**Specification.** The figure counts spells by caster at an enemy under spell immunity (any skill `immune` matches,
so Spell Breaker counts if it returns), in two lines: cancelled as it landed (theirs, good play) and begun into it
(said only once the open check passes). Decided by Claude, his to overrule: his "casted into SB" (R-911) is read as
spell immunity of any kind, since Spell Breaker is not in the game's play now.

### B5. Interrupts taken out of chances
The chance test is written inline inside `attempts()` (execution.py, about lines 561 to 600 at d5f7292c: worth
interrupting, `can_stop`, the time to react plus the interrupt's own time, `intr_range`, `_ready`, aftercast, out of
energy). **Specification:** lift it into one function (`intr_chance(E, cast, theirs)`: ready, tried, taken) used by
`attempts()` unchanged (`compare.py`: no play and no row may move) and asked of every cast in the play of a skill on
the interrupt lists (R-727), whoever its target. **Checked:** gvg.report's attempts (R-639) agree with the replay's
interrupts record: of 2,609 attempts that hit, 2,602 are in the interrupts record within 0.5 s, same interrupter and
target (3,869 interrupts in all). A figure a team: "missed 40 chances to interrupt, took 6".

## C. Step 8: tier 1 setups on a failed spike — done for the data

The data behind it is B3. **Specification (3.5, tier 1, as Fable corrected it):** on a spike that did not kill
(`fails`), each skill of group 5 that finished on the target (B2's landing) with its setup off by the record and no
effect; not where the effect was on him already (the last column of B3), where Weakness and Cracked Armor are not
told apart (`weakness_or_cracked_armor`), or where no bar of the team gives the setup (R-539). What it lost: the
skill's extra damage at the caster's rank (`prog`), or the Deep Wound, knockdown or interrupt not given. A skill of
group 5 whose effect cannot be read where the target is not acting (Teinai's Wind, Agonizing Chop) is a why only
where he was casting. Wounding Strike stays out until B3's open check. The Mind skills by R-915: the bonus missed
(no Burning, knockdown or slow of that cast, the target not burning or down already), "for want of energy" where the
model has the caster at or under the target, the fault where his energy plus the scale (30, 32, 42, 10, 0) would have
been more; readable for every target (B3). The weapon set scale and the caps are Fable's of 30 November (section 2),
not checked again here.

## D. Step 6: NPCs balled — done (no positions needed)

**Checked:** NPCs have no position track: 0 of 2,037 NPC agents in 60 matches (as Fable found on 141). So it is read
from hits and knights' targets, as 3.4 says; nothing needs a position.
- **Hits on two NPCs or more.** A player's damage rows on pit NPCs (knight, archer, Bodyguard, Lord, footman),
  grouped by attacker and tenth of a second: **Dervishes 896 of 3,606 hit-moments hit two or more**, warriors 50 of
  3,858, everyone else 266 of 12,934 (area spells). The test separates a scythe on a ball of NPCs from the rest.
- **Knights' targets.** 2,893 knight attack starts, every one naming its target. In 391 five-second windows where both
  knights of a pit were attacking, **251 had them on one player, 140 on two or more**.

**Specification.** On a split whose job takes NPCs (`jobs.py`: "Kill or take NPCs", "Take NPCs or kills"; the NPC
order of step 5, `split_targets` and `_npc_on`) with a Dervish or a warrior in it: (a) of the Dervish's or warrior's
hit-moments on pit NPCs (attack rows, grouped as above; a scythe attack or a warrior skill tagged as reaching adjacent
foes), the share hitting two or more; (b) the knights' targets over the same seconds, by five-second window. Said
"balled" where half or more of those hit-moments hit two NPCs or more (Opus's cut-off of 30 November, his to
overrule; on these matches a Dervish averages a quarter over a whole match, so the split's own seconds decide it);
"not balled, knights on two targets" where the knights spent most windows on two players. A figure, each team.

## E. Step 11: healing NPCs — done

**Checked.** The replay's heal rows (`hl`) on NPCs name no skill and carry a meaningless kind (all
`armor_ignoring`), so the skill comes from the extras' `targets` rows (list `h`: caster, skill, target, healing,
Divine Favor). The two agree: 523,617 healing on NPCs by players in the event rows, 544,460 in the extras (+4%), and
1,053 of 1,056 caster-and-NPC pairs found in both. In 60 matches, players healed their own **knights 140,535, archers
118,385, footmen 78,062, Lord 62,295, Bodyguard 33,937** (about 7,200 a match on the pit), and their spirits 85,247
(spirits are NPCs too and are kept apart). The Lord record has its own heal rows (1,108), which agree in kind. Most
of it: Spirit Light Weapon, Blessed Light, Patient Spirit, Healing Burst, Shielding Hands, Shield of Regeneration,
Reversal of Fortune.

**Specification (3.4, last item; a figure only, R-291).** Heals on the team's own pit NPCs from the extras' `h` rows
(time from the event rows of the same caster and NPC), by NPC and by kind, by caster and skill, over two windows:
a split on the team's base (the split's phases, `jobs.py`), and the Lord push (the Lord push window). Spirits are left
out; a heal on an enemy NPC (area heals reach them: 10,567 on enemy spirits here) is left out. Beside it, the team's
own players' healing over the same seconds, so the share spent on NPCs is said. No verdict until he rules.

## Open after this note
1. Wounding Strike's setup window (B3): Fable's look before it is tier 1.
2. Spells begun into Aegis (B4): the outcome of those casts, before that half of the figure is said.
3. `round2-lists.md` group 5 names Teinai's Wind's effect a knockdown: it is an interrupt (B3); the lists file gets
   it right when groups 5 and 6 are written.
No GvG question for Denning came of it. Decided by Claude, his to overrule: "Spell Breaker" is read as any spell
immunity (B4); the Lord push account says Blind and Blurred Vision on attackers from the effects record, and no miss
as a fact (A).
