# Mechanics

Guild Wars 1 mechanics and rules, one part for each topic (the site's old Mechanics pages, merged word for word on
2026-11-29, R-873). Lines starting **Tested** are Denning's own in-game results and override the wiki. Each part keeps
its own source line; `knowledge/README.md` gives, for each old page name, its heading here.

## Contents

- Character: [Health and regeneration](#health-and-regeneration), [Energy](#energy), [Attributes and runes](#attributes-and-runes), [Armor](#armor), [Conditions](#conditions)
- Damage: [Damage formula](#damage-formula), [Critical hits](#critical-hits), [Weapons](#weapons), [Weapon modifiers](#weapon-modifiers), [Stacking caps](#stacking-caps)
- Skills and timing: [Attack speed and timing](#attack-speed-and-timing), [Adrenaline](#adrenaline), [Casting, recharge and interrupts](#casting-recharge-and-interrupts), [Blocking, stances and enchantments](#blocking-stances-and-enchantments), [Ranges](#ranges)
- Creatures: [Spirits](#spirits), [Minions](#minions), [Pets](#pets)
- Testing: [Master of Damage](#master-of-damage), [Test scenarios and open questions](#test-scenarios-and-open-questions)
- Reference: [Template codes](#template-codes), [Skill data format](#skill-data-format)
- Misc: [Misc](#misc)

## Health and regeneration

Source: Guild Wars Wiki, pulled 2026-10-08. Lines starting **Tested** are in-game test results and override the wiki.

### Max Health (level 20, PvP)
- Base max Health 480.
- Rune of Superior Vigor +50 (doesn't stack with another Vigor rune). Rune of Vitae +10 each (stacks).
- Survivor Insignia: +15 chest, +10 legs, +5 on each other piece.
- Attribute runes cost Health: Minor +1 (no cost), Major +2 (−35 Health), Superior +3 (−75 Health). The Health
  penalties always stack.
- Most Health possible from runes and insignia: 610 (Dervish 635).
- Martial weapon suffix "of Fortitude" +30 Health. Shields and foci: up to +30 Health, or +45 while enchanted or in a
  stance, or +60 while hexed (from handles and cores).

### Regeneration and degeneration
- Each pip = 2 Health per second. Net regeneration is capped at +10 pips and degeneration at −10 pips; the cap is
  applied after adding everything up.
- Regeneration is not healing, and degeneration is not damage.
- Natural regeneration (while not attacking, not losing Health, not targeted by or using foe-targeted spells or
  signets): starts at +1 pip after about 5 seconds, then +1 pip every 2 seconds, up to +7.

### Healing
- Healing reductions stack multiplicatively; the total is capped at −40%.
- "Health gain" and life stealing are not healing: healing modifiers and Deep Wound don't affect them, and they don't
  trigger on-heal effects.
- Life stealing ignores armor and is not damage (but see the Master of Damage page: it does count it).

### Sacrifice
- Sacrifice is Health loss as a percentage of max Health. It can kill you, and nothing reduces it except lowering
  your max Health.

## Energy

Source: Guild Wars Wiki, pulled 2026-10-08. Lines starting **Tested** are in-game test results and override the wiki.

### Base energy by profession (from profession armor)
| Profession | Max energy | Energy regeneration (pips) |
|---|---|---|
| Warrior | 20 | 2 |
| Ranger | 25 | 3 |
| Assassin, Dervish | 25 | 4 |
| Paragon | 30 | 2 |
| Monk, Necromancer, Mesmer, Elementalist, Ritualist | 30 | 4 |

One pip = 1 energy every 3 seconds.

### Adding energy
- Energy Storage (Elementalist primary): +3 max energy per rank.
- Radiant Insignia: +3 chest, +2 legs, +1 other pieces. Rune of Attunement: +2 each (stacks).
- Staff: +10 inherent (+5 more from a prefix). Focus items: up to +12.
- Martial weapon inscription "I have the power!": +5 energy.
- Zealous weapon prefix: +1 energy per hit, −1 energy regeneration.
- Caster inscriptions and cores with "+15 energy, −1 energy regeneration" (see Weapon modifiers).

### Limits
- Energy regeneration and degeneration cap at ±10 pips.
- Overcast lowers max energy, recovers 1 per 3 seconds, and persists through death.
- Each maintained enchantment costs −1 energy pip (see Blocking, stances and enchantments).
- **Tested (2026-12-05):** energy is one pool shared by the weapon sets; a set's energy bonus only changes how much
  of that pool can be used or taken. A monk with 10 energy on his high set who swaps to his shield set shows 0 but
  still holds 10 of his high set's 62 (in effect below 0 on the shield set); regenerating 2 puts him at 12 of 62 on
  the high set while the shield set still shows 0. Energy steal never takes the pool below 0: an Energy Surge on a
  character showing 0 on his shield set takes none of the energy hidden by the high set. This is energy hiding
  (wiki.guildwars.com/wiki/Energy_hiding).

## Attributes and runes

Source: Guild Wars Wiki, pulled 2026-10-08. Lines starting **Tested** are in-game test results and override the wiki.

### Attribute points
- 200 points at level 20. Cumulative cost per rank: 1:1, 2:3, 3:6, 4:10, 5:15, 6:21, 7:28, 8:37, 9:48, 10:61, 11:77,
  12:97. 12 is the highest you can buy.
- Common spreads: 12+12+3; 12+10+8 (+5 left); 12+11+6; 12+9+9 (+7 left); 11+10+10 (+1 left).
- Secondary profession: no access to its primary attribute, and runes and headgear only work for your primary
  profession, so secondary attributes cap at 12.
- Rank cap is 20 (21 with weapon "+1 attribute (chance)" mods).

### Bonus ranks
- Attribute runes: Minor +1, Major +2 (−35 Health), Superior +3 (−75 Health). Rune bonuses don't stack with each other
  but do stack with headgear (+1). Primary profession only.
- Weapon suffix "of <Attribute>" and the off-hand inscription "Master of My Domain": +1 with a 10–20% chance, only
  for the skill being used.
- Weakness lowers all attributes above 0 by 1 (see Conditions).

### Primary attributes (inherent effects)
- **Strength** (Warrior): attack skills gain 1% armor penetration per rank (not auto-attacks; not if the skill already
  has armor penetration).
- **Expertise** (Ranger): −4% energy cost per rank for attack skills, rituals, touch skills and all Ranger skills.
- **Divine Favor** (Monk): Monk spells that target an ally heal the primary target +3.2 per rank (rounded); untargeted
  Monk spells heal the caster. Applies after the spell's own effect.
- **Soul Reaping** (Necromancer): +1 energy per rank when a non-spirit creature dies within about 2508 gwinches;
  at most 3 times per 15 seconds.
- **Fast Casting** (Mesmer): spells cast in time / 2^(rank/15) (about ×0.955 per rank); signets −3% per rank. In PvP
  it does not affect non-Mesmer spells or signets with activation under 2 seconds, and gives no recharge benefit.
  Not subject to the −25% cast-time cap.
- **Energy Storage** (Elementalist): +3 max energy per rank.
- **Critical Strikes** (Assassin): +1% critical chance per rank; energy per critical hit: 1 at ranks 3–7, 2 at 8–12,
  3 at 13–17, 4 at 18+.
- **Spawning Power** (Ritualist): +4% Health per rank to creatures you create (spirits, minions); +4% weapon spell
  duration per rank.
- **Leadership** (Paragon): +2 energy per ally affected by your shouts and chants, max 1 energy per 2 ranks.
- **Mysticism** (Dervish): −4% cost per rank for Dervish enchantments (the armor bonus is PvE only).

## Armor

Source: Guild Wars Wiki, pulled 2026-10-08. Lines starting **Tested** are in-game test results and override the wiki.

### Basic armor (max armor, before insignia)
| Profession | Armor | Inherent bonus |
|---|---|---|
| Warrior | 80 | +20 vs physical |
| Paragon | 80 | none (+5 energy on chest and arms) |
| Ranger | 70 | +30 vs elemental |
| Assassin, Dervish | 70 | Dervish +25 Health on chest |
| Monk, Necromancer, Mesmer, Elementalist, Ritualist | 60 | none |

### Insignia
One per armor piece. Armor from insignia is core armor (uncapped).
- **Any profession:** Survivor (Health), Radiant (energy), Stalwart +10 vs physical, Brawler's +10 while attacking,
  Blessed +10 while enchanted, Herald's +10 while holding an item, Sentry's +10 in a stance.
- **Warrior:** Knight's (−3 physical damage received), Dreadnought +10 vs elemental, Sentinel's +20 vs elemental
  (needs 13 Strength), Lieutenant's (−20% hex duration, −5% damage dealt, −20 armor), Stonefist (+1s to your
  knockdowns, max 3s).
- **Ranger:** Frostbound / Pyrebound / Stormbound / Earthbound +15 vs that element, Scout's +10 during a preparation,
  Beastmaster's +10 while your pet is alive.
- **Monk:** Wanderer's +10 vs elemental, Disciple's +15 while conditioned, Anchorite's +5/+5/+5 while recharging
  1/3/5 skills.
- **Necromancer:** Blighter's +20 while hexed, Bonelace +15 vs piercing, Minion Master's +5/+5/+5 for 1/3/5 minions,
  Tormentor's +10 (but +6/+4/+2 holy damage taken), Undertaker's +5 per 20% Health missing (up to +20),
  Bloodstained (−25% cast time of corpse spells).
- **Mesmer:** Virtuoso's +15 while activating skills, Artificer's +3 per equipped signet, Prodigy's +5/+5/+5 while
  recharging 1/3/5 skills.
- **Elementalist:** Aeromancer / Geomancer / Hydromancer / Pyromancer +10 vs elemental and +10 more vs their element,
  Prismatic +5 per Air/Earth/Fire/Water at 9+.
- **Assassin:** Infiltrator's / Saboteur's / Vanguard's +10 physical and +10 vs piercing / slashing / blunt,
  Nightstalker's +15 while attacking.
- **Ritualist:** Ghost Forge +15 under a weapon spell, Mystic's +15 while activating skills, Shaman's +5/+5/+5
  controlling 1/2/3 spirits.
- **Paragon:** Centurion's +10 under a shout, echo or chant.
- **Dervish:** Forsaken +10 while not enchanted, Windwalker +5 per enchantment (up to +20). Mysticism's armor bonus is
  PvE only.
- Warrior Rune of Absorption: −1/−2/−3 physical damage taken (doesn't stack).

### Shields and hit locations
- Shields: base armor 16 if you meet the requirement (8 if not), plus handle and inscription bonuses.
- Normal and ranged attacks hit: chest 37.5%, legs 25%, head / hands / feet 12.5% each. Only the struck piece's armor
  counts; insignia only apply to their own piece. Armor bonuses from skills and weapons apply to every piece.

### Armor calculation
1. Core armor = basic armor + insignia + base shield armor + inscriptions (uncapped).
2. Bonus armor = all other effects (skills, weapon mods, etc.). If the net bonus is 26 or more, add 25, or the largest
   single bonus if that is higher than 25 (penalties are then ignored, a known bug). If 25 or less, add it. A negative
   bonus can only lower armor to 60, or to core armor if core armor is below 60.
3. Apply armor penetration (%).
4. Special armor: "I Am Unstoppable!", Illusionary Weaponry and Mantra of Signets bonuses; critical hit, Barbed
   Arrows, Healing Signet and Shadowy Burden penalties. Added last, uncapped.

## Conditions

Source: Guild Wars Wiki, pulled 2026-10-08. Lines starting **Tested** are in-game test results and override the wiki.

Conditions have fixed effects; they don't scale with attributes.

| Condition | Effect |
|---|---|
| Bleeding | −3 regeneration pips (−6 Health per second) |
| Burning | −7 pips (−14 Health per second) |
| Poison | −4 pips (−8 Health per second) |
| Disease | −4 pips; spreads to nearby creatures of the same type |
| Blind | attacks have a 90% chance to miss |
| Cracked Armor | −20 armor (can't reduce armor below 60) |
| Crippled | move 50% slower |
| Dazed | spells take twice as long to cast; any successful attack interrupts your spells; interrupts a spell when applied |
| Deep Wound | −20% max Health (never more than 100) and the same amount off current Health, so on a spike it acts like about 100 extra damage; direct healing −20%; the Health returns when it ends (see note below) |
| Weakness | weapon damage 66% less and −1 to all attributes (details below) |

### Weakness
- **Tested (2026-10-08):** Weakness reduces damage by 66% (you deal 34% of normal), not "deal 66% of normal". It only
  applies to auto-attack damage.
- **Tested (2026-10-08):** it also lowers attributes by 1, so weapon mastery drops a rank and damage falls further
  (rank 12 → 11 is ×0.917; critical chance also drops about 1%). Expected auto-attack DPS under Weakness ≈ 0.31 × normal.
- Wiki: the reduction applies only to the equipped weapon's base damage (so an attack skill's "+X" bonus damage isn't
  reduced). Only attributes above 0 are lowered, never below 0; rank-0 attributes stay 0 even if runes would raise
  them. Can make you fail weapon or skill requirements.

### Rules for all conditions
- Reapplying a condition only extends it if the new duration is longer than what remains.
- Condition-duration reductions (runes −20%, off-hand inscriptions −20%) apply separately and round separately.
- Weapon condition prefixes (Barbed, Crippling, Cruel, Heavy, Poisonous, Silencing) make that condition last 33%
  longer on your hits.
- Non-fleshy creatures (minions except Flesh Golem, spirits) are immune to Bleeding, Poison and Disease. Spirits are
  immune to every condition except Burning.
- Combined degeneration is capped at −10 pips: Burning + Poison + Bleeding is −20 Health per second, not −28.

- Deep Wound detail (Guild Wars Wiki notes, as quoted on GWGuru; pulled 2026-11-04): the loss is 20% of max Health,
  capped at 100, taken from both max and current Health at once; direct healing is reduced by 20% (not regeneration);
  removing it restores the same amount. It is why a spike with Deep Wound (for example from the Rit/Para in invoke
  spike) kills about 100 Health sooner.
  Confirmed by Denning (2026-11-29, R-885): it gives back up to 100 Health when it ends; the engine's sum of a death
  counts it so.

## Damage formula

Source: Guild Wars Wiki, pulled 2026-10-08. Lines starting **Tested** are in-game test results and override the wiki.
The calculator in `tools/gw_calc.py` uses these formulas.

### Armor-respecting damage
Weapon damage and most elemental spell damage:

`damage = base × 2^((strike level − effective armor) / 40)`

- 60 armor is the baseline: a level 20 spell, or a weapon at rank 12, deals exactly its stated damage to 60 armor.
- Every +40 armor halves damage; every −40 doubles it. −20 armor ≈ ×1.414; +20 armor ≈ ×0.707.
- Weapon strike level = 5 × weapon-mastery rank up to 12, then only +2 per rank above 12 (level 20).
- Damage per mastery rank, relative to 12: 0: 35.6%, 4: 50%, 8: 70.7%, 9: 77.1%, 10: 84.1%, 11: 91.7%, 12: 100%,
  13: 103.5%, 14: 107.2%, 15: 111%, 16: 114.9%.
- Below the weapon's attribute requirement: 1/3 damage. PvP weapons require 9.
- Skill damage scales with character level: 100% at level 20 (66% at 12, 37.2% at 1).
- **Tested (2026-10-08):** the auto-attack predictions for axe (≈17.8 DPS) and hammer (≈20.4 DPS) against the Master
  of Damage were right, which confirms this formula, the ×1.2 customization and the 12% crit chance at rank 12.

### Base damage multipliers
- Customization ×1.20 (every PvP weapon is customized automatically).
- Damage inscription +15% or +20% (see Weapon modifiers). Treated as multiplying with customization; the wiki doesn't
  say whether they add or multiply.
- Weakness ×0.34 on auto-attacks (see Conditions).
- These affect base weapon damage only, not an attack skill's "+X" bonus.

### Armor penetration
- Effective armor = armor × (1 − armor penetration). Only the highest armor penetration applies.
- Air Magic lightning spells 25%; Strength 1% per rank for attack skills; Sundering prefix 20% chance of 20%;
  hornbow 10%.

### Armor-ignoring damage
- Typeless "X damage", shadow damage, most holy damage (undead and minions take double holy), attack-skill bonus
  damage, life stealing, Health loss. Chaos and dark damage (wands and staves) respect armor.
- An attack skill's "+X damage" is added into the same damage packet as the weapon hit. Strength's armor penetration
  applies to the weapon part of attack skills.

### Order
- Damage multipliers (Frenzy-type ×2 damage taken, etc.) apply after armor.
- Outline: armor → attack-skill bonus → ×2 effects → flat and percentage reductions (Protective Bond, Shielding Hands,
  etc.). Flat reductions apply last, per packet.
- Damage is applied in whole numbers per packet.
- Projectiles deal more damage shooting downhill and less uphill (up to about double from high ground).

## Critical hits

Source: Guild Wars Wiki, pulled 2026-10-08. Lines starting **Tested** are in-game test results and override the wiki.

- A critical hit uses the weapon's maximum damage and acts as if the target had 20 less armor: max × √2 (×1.414).
- **Scythes are different:** a scythe critical is max damage × 2^(1/8) (×1.09) instead of ×1.414.
- Spirits' critical hits deal no extra damage. Pets and minions crit for ×1.414 but don't use max damage.
- Critical chance against a level 20 target ≈ weapon-mastery rank in % (within 1%). Critical Strikes adds +1% per rank,
  multiplying with that. Skill bonuses (Critical Eye, Way of the Assassin, etc.) add together.
- Melee hits on a target moving away from you (struck from behind while moving) always crit.
- Staves and wands have an extremely low critical rate.
- Open question: the exact base critical-chance formula (the wiki shows it only as an image).

## Weapons

Source: Guild Wars Wiki, pulled 2026-10-08. Lines starting **Tested** are in-game test results and override the wiki.
Max-damage PvP weapons. Every PvP weapon requires 9 in its attribute and is customized (+20% damage).

| Weapon | Damage | Attack interval (s) | Range (gwinches) | Damage type | Notes |
|---|---|---|---|---|---|
| Axe | 6–28 | 1.33 | melee | slashing | big crits |
| Sword | 15–22 | 1.33 | melee | slashing | consistent |
| Hammer | 19–35 | 1.75 | melee | blunt | two-handed |
| Daggers | 7–17 | 1.33 | melee | piercing / slashing | double strike: 2% + 2% per Dagger Mastery rank; dual attacks always double strike |
| Scythe | 9–41 | 1.5 | melee | slashing | hits the target and up to 2 more foes adjacent to it; every hit gets all skill bonuses; crit ×1.09 |
| Spear | 14–27 | 1.5 | 1004 | piercing | one-handed (shield allowed) |
| Flatbow | 15–28 | 2.025 | 1498 | piercing | high arc, slow projectile (0.88s at shortbow range) |
| Shortbow | 15–28 | 2.025 | 1004 | piercing | |
| Longbow | 15–28 | 2.475 | 1498 | piercing | |
| Recurve | 15–28 | 2.475 | 1273 | piercing | fastest projectile (0.40s) |
| Hornbow | 15–28 | 2.7 | 1273 | piercing | 10% armor penetration |
| Staff / Wand | 11–22 | 1.75 | 1248 | by attribute | damage scales with level, not attribute |

Range also changes with height.

### Auto-attack DPS against the Master of Damage
Customized max PvP weapon, rank 12, 12% critical chance, no buffs (from `tools/gw_calc.py`).

| Weapon | Plain | +15% inscription | +20% inscription | Sundering | Vampiric | Under Weakness |
|---|---|---|---|---|---|---|
| Axe | 17.8 | 20.4 | 21.5 | 18.6 | 20.0 | 5.5 |
| Sword | 18.1 | 20.8 | 21.9 | 18.9 | 20.3 | 5.6 |
| Hammer | 20.4 | 23.4 | 24.6 | 21.3 | 23.2 | 6.3 |
| Daggers | 15.3 | 17.6 | 18.5 | 16.0 | 18.1 | 4.7 |
| Scythe (one target) | 21.9 | 25.2 | 26.5 | 22.9 | 25.2 | 6.8 |
| Spear | 18.1 | 20.8 | 21.9 | 18.9 | 20.1 | 5.6 |
| Flatbow / shortbow | 14.0 | 16.1 | 17.0 | 14.7 | 16.5 | 4.3 |
| Longbow / recurve | 11.5 | 13.2 | 13.9 | 12.0 | 13.5 | 3.6 |
| Hornbow | 11.7 | 13.4 | 14.1 | 11.9 | 13.5 | 3.6 |

- **Tested (2026-10-08):** axe ≈17.8 and hammer ≈20.4 are right.
- Vampiric adds its life steal per hit because the Master of Damage counts life steal (tested).

Reference DPS from the wiki (uncustomized, no crits, rank 12, against 60 armor): axe 12.75, sword 13.88,
hammer 15.43, daggers 11.34, scythe 14.29 per target, spear 13.67, flatbow / shortbow 10.75, longbow / recurve 8.96,
hornbow 8.84, staff / wand 9.43.

## Weapon modifiers

Source: Guild Wars Wiki pages Inscription, Axe Haft, Axe Grip, Hammer Haft, Scythe Snathe, Bow String and Damage
calculation, pulled 2026-10-08. Max values shown (PvP weapons always get max values). Lines starting **Tested** are in-game
test results and override the wiki.

A martial weapon takes one prefix, one suffix and one inscription. On PvP weapons the inscription replaces the
inherent modifier.

### Damage inscriptions (any weapon; pick one)
| Inscription | Effect |
|---|---|
| "Strength and Honor" | +15% damage while Health is above 50% |
| "Guided by Fate" | +15% damage while enchanted |
| "Dance with Death" | +15% damage while in a stance |
| "Too Much Information" | +15% damage against hexed foes |
| "To the Pain!" | +15% damage, −10 armor while attacking (only against enemy weapon attacks) |
| "Brawn over Brains" | +15% damage, −5 energy |
| "Vengeance is Mine" | +20% damage while Health is below 50% |
| "Don't Fear the Reaper" | +20% damage while hexed |
- These raise base weapon damage only (not an attack skill's "+X" bonus).
- The wiki notes the +20% inscriptions actually give +21% (the same as 11 armor penetration). The calculator uses ×1.21.

### Other martial inscriptions
- "I have the power!": +5 energy.
- "Let the Memory Live Again": 10% chance to halve the recharge of spells. ("Don't Think Twice" — 10% chance to halve
  spell casting time — fits any weapon.)

### Prefixes (pick one)
| Prefix | Effect | Damage effect |
|---|---|---|
| Vampiric | life steal per hit: **3** on one-handed weapons (axe, sword, daggers, spear), **5** on two-handed (hammer, scythe, bows); −1 Health regeneration | life steal ignores armor; the Master of Damage counts it |
| Zealous | +1 energy per hit; −1 energy regeneration | none |
| Sundering | 20% chance per hit of 20% armor penetration | ≈ +4–5% DPS against 60 armor; doesn't add to Strength's armor penetration (highest wins) |
| Furious | 10% chance to double adrenaline gained on hit | none |
| Barbed / Crippling / Cruel / Heavy / Poisonous / Silencing | +33% duration of Bleeding / Crippled / Deep Wound / Weakness / Poison / Dazed you cause | none |
| Ebon / Fiery / Icy / Shocking | changes damage type to earth / fire / cold / lightning | gets around +armor vs physical (Warrior +20, Stalwart); no change against the Master of Damage |
Not every weapon has every prefix: bows have Silencing but no Cruel, Heavy or Furious; hammers have no Barbed,
Crippling or Poisonous.

- **Tested (2026-10-08):** a Vampiric axe's life steal does count as damage on the Master of Damage.

### Suffixes (pick one)
| Suffix | Effect |
|---|---|
| of Fortitude | +30 Health |
| of Defense | +5 armor |
| of Shelter | +7 armor against physical damage |
| of Warding | +7 armor against elemental damage |
| of Enchanting | enchantments last 20% longer |
| of <Weapon> Mastery (e.g. of Axe Mastery) | +1 to that attribute with a 20% chance, only while using skills (no effect on auto-attacks) |
| of <creature> slaying | +20% damage against one creature type (PvE only) |
Armor from suffixes is bonus armor (counts toward the +25 cap); armor from inscriptions is core armor (uncapped).

### Off-hand and shield inscriptions (for reference)
- Damage reduction: "Sheltered by Faith" −2 physical damage while enchanted; "Run For Your Life!" −2 while in a stance;
  "Nothing to Fear" −3 while hexed; "Luck of the Draw" 20% chance of −5.
- +10 armor against one damage type (blunt, piercing, slashing, cold, earth, fire, lightning).
- −20% duration of one condition (Bleeding, Blind, Crippled, Dazed, Deep Wound, Disease, Poison, Weakness).
- "Master of My Domain": +1 to the item's attribute, 20% chance, for the skill being used.
- Focus only: +5 armor under a condition (Health above 50%, enchanted, attacking, casting, against elemental or
  physical), +10 armor while Health is below 50% or hexed, "Live for Today" +15 energy and −1 energy regeneration,
  "Serenity Now" / "Forget Me Not" chance to halve spell recharge.

### Caster weapons
- Spellcasting-weapon inscriptions: "Hale and Hearty" +5 energy while Health is above 50%, "Have Faith" +5 while
  enchanted, "Don't call it a comeback!" +7 while Health is below 50%, "I am Sorrow." +7 while hexed, "Seize the Day"
  +15 energy and −1 energy regeneration, "Aptitude not Attitude" 20% chance to halve casting time of spells of the
  item's attribute.
- Staff: +10 energy inherent (+5 more from a prefix). Wands, shields and foci take a suffix only.

## Stacking caps

Source: Guild Wars Wiki, pulled 2026-10-08. Lines starting **Tested** are in-game test results and override the wiki.

| Property | Max bonus | Max penalty | Notes |
|---|---|---|---|
| Attack speed | +33% | −50% | multiplicative |
| Movement speed | +34% | −50% | a few skills go past it (Burning Speed, Pious Haste, Dash; Winter's Embrace below) |
| Block / miss chance | 100% | — | multiplicative |
| Healing | — | −40% | multiplicative |
| Adrenaline gain | +100% | −50% | |
| Health / energy regeneration | +10 pips | −10 pips | also for single effects |
| Recharge time | — | −50% | a single skill effect can go past it |
| Activation time | +150% | −25% | Fast Casting exempt |
| Armor (bonus) | +25 | down to 60 | see Armor |
| Attributes | 20 | 0 | 21 with weapon chance mods |

Most effects of the same skill don't stack (the newest or strongest wins). Different skills' effects stack unless
capped.

## Attack speed and timing

Source: Guild Wars Wiki, pulled 2026-10-08. Lines starting **Tested** are in-game test results and override the wiki.

### Auto-attacks and attack skills
- Auto-attacks: one hit per attack interval; the hit lands halfway through the swing.
- Attack skill with no stated activation time: takes one normal attack interval of your weapon and hits at the
  halfway point. Chaining these has the same cadence as auto-attacking.
- Attack skill with a stated activation time (e.g. ½s or 1s): that activation replaces the weapon swing; the hit lands
  halfway through it, and it skips the "return to neutral" second half of the previous attack. So a short-activation
  attack used right after another attack lands much sooner. Example: Executioner's Strike after Eviscerate lands
  1.33s later; Agonizing Chop (1s activation) after Eviscerate lands 0.5s later.
- Example: Protector's Strike under Frenzy — interval ⅓s, connects about 0.17s after activation.

### Attack speed (IAS and slows)
- Attack speed changes scale attack intervals and attack-skill activation times. Effects that change spell cast time
  (Migraine etc.) don't affect attack skills.
- Stacking is multiplicative, capped at +33% faster (interval ×0.67) and −50% slower (interval ×1.5).
- A stated "+33%" shortens the interval by 33% → about +49% attacks per second; "+25%" → +33%; "−30%" → −23%;
  "−50%" → −33%. Real rate gain = x / (100 − x).

### Aftercast
- Attack skills with a stated activation have no aftercast, except Ranger bow skills with activation times (¾s).
- Bow, dagger and hammer attack skills without activation have a ¾s animation; other weapons ½s.

## Adrenaline

Source: Guild Wars Wiki, pulled 2026-10-08. Lines starting **Tested** are in-game test results and override the wiki.

- 1 strike (25 units) per successful weapon hit (per hit for multi-hit attacks).
- 1 unit per 1% of max Health lost to damage.
- Each adrenal skill fills its own pool. Using an adrenal skill empties its pool and removes 1 strike from every other
  adrenal skill.
- Recharging or disabled adrenal skills can't build adrenaline.
- All adrenaline is lost on death or after 25 seconds without gaining any.
- Adrenaline-gain multipliers cap at +100%; flat adrenaline gains are uncapped.
- Blocked attacks give no adrenaline. Furious weapons: 10% chance to double adrenaline gained on hit.

## Casting, recharge and interrupts

Source: Guild Wars Wiki, pulled 2026-10-08. Lines starting **Tested** are in-game test results and override the wiki.

### Casting and aftercast
- Most spells, signets, glyphs, chants, echoes and rituals: stated cast time + ¾s aftercast (you can't move, attack
  or act during it).
- No activation and no aftercast: shouts, stances, flash enchantments. These can be used while acting or knocked down,
  except flash enchantments, which can't be used while activating another skill or knocked down.
- Activation-time modifiers (non-attack) cap at −25% and +150%. Fast Casting is outside that cap.
- Dazed doubles spell cast time.

### Recharge
- Recharge starts when the skill finishes or is interrupted. Failed skills recharge instantly.
- Recharge reductions stack multiplicatively to −50% (a single skill effect can go further).
- Effects that change recharge round to the nearest second.

### Interrupts, knockdowns and failing
- Interrupts stop any skill with an activation time and all attacks; the interrupted skill goes on full recharge.
- Knockdown (2s by default; 3s with Stonefist and some skills) is not an interrupt, so anti-interrupt effects don't
  stop it.
- A skill fails if a requirement isn't met, the target dies, or a failure effect triggers: costs are lost and the
  skill recharges instantly. Low-attribute skills that say so have about a 50% failure chance.

## Blocking, stances and enchantments

Source: Guild Wars Wiki, pulled 2026-10-08. Lines starting **Tested** are in-game test results and override the wiki.

### Block and miss
- Block and miss chances stack multiplicatively (two 50% effects = 75%). Miss is checked before block.
- Blocked attacks deal no damage and give no adrenaline. "Evade" no longer exists (it is now block).

### One at a time
- Only one stance at a time: a new one replaces the old (the old one's end effect triggers, if any).
- Likewise one preparation, glyph, weapon spell and form at a time, and one bundle (e.g. item-spell ashes).

### Enchantments and hexes
- Reapplying: if the new cast would be weaker, the stronger values continue until the original would have expired; if
  equal or stronger, it acts as newly cast.
- Removal usually takes the most recent one ("covering").
- Upkeep: each maintained enchantment costs −1 energy pip. It drops if net energy degeneration would pass −10, if
  energy hits 0, or if the target is out of party range (5020) for more than 5 seconds.
- **Tested (2026-12-05):** enchantment durations round up after a +20% enchantment mod: Aegis (3 seconds) lasts 4
  seconds with it.

## Ranges

Source: Guild Wars Wiki, pulled 2026-10-08. Lines starting **Tested** are in-game test results and override the wiki.

| Range | Gwinches | Notes |
|---|---|---|
| Touch / melee | 144 | targeting distance for melee and touch skills |
| Adjacent | 166 | "adjacent to you / to target"; scythe extra hits |
| Nearby | 252 | some skills use 240 (Aftershock, Earthquake, Liquid Flame, Gust, etc.) |
| In the area | 322 | largest offensive-spell area; wards and wells |
| Half range | ≈624 | half of casting range; for bow skills, half the bow's range |
| Shortbow / spear | 1004 | |
| Earshot (aggro bubble) | 1012 | most shouts and chants (some 1000); targeted shouts use casting range |
| Casting range | 1248 | spells, signets, targeted shouts, wands and staves |
| Recurve / hornbow | 1273 | |
| Flatbow / longbow / attack spirits | 1498 | |
| Soul Reaping | 2508 | |
| Spirit range | 2512 | passive spirit effects; a same-name spirit replaces the old one within this range |
| Large nature ritual range | 3500 | stated on some nature rituals since Feb 2026; the wiki says it may not be live — test |
| Party / compass range | 5020 | party-wide skills; maintained enchantments drop beyond it |

## Spirits

Source: Guild Wars Wiki, pulled 2026-10-08. Lines starting **Tested** are in-game test results and override the wiki.
Nature rituals and binding rituals.

- Health ≈ 20 × level, +4% per Spawning Power rank of the creator (level 10: 200 Health at 0 Spawning Power, 296 at
  12; level 20: 400 / 592).
- Armor ≈ 2 + 6 × level (level 10: 62, level 15: 92, level 20: 122). Level is stated in each ritual's description and
  scales with attribute.
- Attack spirits: ranged attacks every 2s (2s activation), longbow range (1498), armor-ignoring damage. They can crit,
  but crits do no extra damage. 31 energy, 4 pips.
- Immune to enchantments, hexes, other spirits' passive effects, weapon spells, wards, healing (Divine Favor
  included), and every condition except Burning. "Health gain" effects work on them.
- Can be knocked down. Affected by shouts and chants unless the skill says otherwise.
- Allies, not party members. Non-fleshy.
- A same-name allied spirit inside spirit range replaces the old one (triggering end effects); nature rituals also
  replace enemy spirits of the same name.

## Minions

Source: Guild Wars Wiki, pulled 2026-10-08. Lines starting **Tested** are in-game test results and override the wiki.

- Armor 3.75 × level + 5 (Bone Fiend 2.84 × level + 3.1).
- Health degeneration starts at 1 pip and grows by 1 pip every 20 seconds (a level 18 minion lives about 84s).
- Melee minions attack every 3.1s; Bone Fiends every 1.86s at half longbow range.
- Crits do ×1.414 but don't use max damage.
- Control limit: 2 + 1 per 2 ranks of Death Magic (12 Death Magic → 8, 16 → 10).
- Non-fleshy (except Flesh Golem); take double holy damage; become masterless (hostile to everyone) if the master dies.

## Pets

Source: Guild Wars Wiki, pulled 2026-10-08. Lines starting **Tested** are in-game test results and override the wiki.
Ranger animal companions.

- Level 20: 80 armor. Health 480 (Elder), 540 Hearty, 510 Playful, 450 Aggressive, 420 Dire.
- Damage at 12 Beast Mastery (non-crit): Elder 17–29, Dire 20–32, Hearty 15–25. Crit ≈ ×1.414 (not max damage).
- Attack every 2s (Racing Beetle and Moa are faster). Most pets move 25% faster than normal.
- In GvG pets take 15% death penalty when they die, and your skills are disabled for 10..3 seconds (Beast Mastery
  0..15).
- Pet attack skills only work within party range.

## Master of Damage

Source: Guild Wars Wiki, pulled 2026-10-08. Lines starting **Tested** are in-game test results and override the wiki.
The testing NPC on the Isle of the Nameless.

### Stats
- Level 20, treated as a primary Elementalist: 590 Health, 30 energy, 60 armor. So stated spell damage and rank-12
  weapon damage hit him at face value.
- Does not attack. Heals himself before lethal damage (he can't die, but reports time-to-kill).

### What he reports
- Average DPS for the last 5 seconds, every 5 seconds.
- After /bow or 3 minutes: total damage, total time, average DPS, best single second and when, and how long it took to
  "kill" him (590 damage).

### What he counts
- Counts Health degeneration.
- **Tested (2026-10-08):** counts life stealing — a Vampiric axe's life steal shows up as damage.
- Does not count Deep Wound's −20% max Health.
- Damage to the two dummies next to him is not counted (extra scythe and area hits won't show).
- **Tested (2026-10-08):** Cracked Armor has no effect on him (his 60 armor is already the floor).

### Confirmed results
- **Tested (2026-10-08):** auto-attack axe ≈17.8 DPS and hammer ≈20.4 DPS, as predicted (customized max PvP weapon,
  rank 12, no inscription).

## Test scenarios and open questions

Predictions from `tools/gw_calc.py` against the Master of Damage (60 armor). Assumptions: customized max PvP weapon,
rank 12 weapon mastery, 12% critical chance (16% at rank 16), no buffs. Record results on the page they belong to and
mark them here.

| # | Test | Prediction | Result |
|---|---|---|---|
| 1 | Axe auto-attack DPS, 3 minutes | ≈17.8 DPS (≈20.4 with a +15% inscription) | **Confirmed 2026-10-08** |
| 2 | Sword auto-attack | ≈18.1 DPS | |
| 3 | Hammer auto-attack | ≈20.4 DPS; non-crit hits average 32 (23–42), crits 59 | **Confirmed 2026-10-08** |
| 4 | Daggers auto-attack, 12 Dagger Mastery | ≈15.3 DPS (26% double strike) | |
| 5 | Scythe auto-attack (the Master of Damage counts only himself) | ≈21.9 DPS; crits ≈54 (×1.09, not ×1.414); normal hits 11–49 | |
| 6 | Same weapon at 16 mastery (rune + headgear) | ≈+15% damage per hit vs rank 12 (not +33%) | |
| 7 | Any weapon under +33% attack speed (Frenzy, Flurry) | interval ×0.67; DPS ≈ ×1.49 | |
| 8 | Two attack-speed effects stacked | still capped at ×0.67 interval | |
| 9 | Eviscerate at 12 Axe, 12 Strength | non-crit 46–76 (average ≈61); crit ≈92 | |
| 10 | Eviscerate → Agonizing Chop timing | second hit lands about 0.5s after the first (vs 1.33s for a no-activation follow-up) | |
| 11 | Fire spell with stated damage X | exactly X per hit | |
| 12 | Air (lightning) spell with stated damage X | ≈ X × 1.30 (25% armor penetration vs 60 armor) | |
| 13 | Burning alone, 10s | 140 damage counted (−14 Health per second) | |
| 14 | Burning + Poison + Bleeding | capped at −10 pips → 20 per second, not 28 | |
| 15 | Weakness on you, auto-attacking | 66% less damage | **Confirmed 2026-10-08** (also −1 attributes; axe ≈5.5 DPS) |
| 16 | Vampiric axe | +3 per hit counted as damage | **Confirmed 2026-10-08** (counts life steal) |
| 17 | Cracked Armor on the Master of Damage | no change | **Confirmed 2026-10-08** |
| 18 | Hornbow vs longbow | hornbow per hit ×1.11 (10% armor penetration) but slower interval: ≈11.7 vs 11.5 DPS | |
| 19 | +20% inscription ("Vengeance is Mine" below 50% Health) | wiki says it's really +21%: axe ≈21.5 DPS | |
| 20 | Sundering axe | ≈18.6 DPS (+4.6%) | |
| 21 | Weakness with an attack skill | does the "+X" bonus get reduced? (wiki: no, only weapon base damage) | |

### Open questions
- Exact base critical-chance formula.
- Whether the Feb 2026 nature ritual range increase (3500) is live.
- The aggressiveness and order-of-damage-modifiers wiki pages are partly outdated.
- Whether inscription and customization bonuses add or multiply (the calculator multiplies; tests 1 and 3 had no
  inscription, so they don't settle it).

## Template codes

Source: Guild Wars Wiki ("Skill template format", "Equipment template format"), pulled 2026-10-08.

### Skill templates
- Base64, read lowest bit first. Header: 4 bits type (14) + 4 bits version (0); 2-bit code for bits per profession id
  (code × 2 + 4), primary and secondary profession; 4-bit attribute count, 4-bit code for bits per attribute id
  (code + 4), then per attribute: id + 4-bit rank; 4-bit code for bits per skill id (code + 8), then 8 skill ids;
  1 trailing zero bit.
- Codes use canonical skill ids, not PvP ids (e.g. Shadow Form (PvP) 2862 → 826). `data/template_id_map.json` maps
  them; the portal and `tools/gwtemplate.py` do it automatically.
- Codes store base ranks only (max 12); rune and headgear bonuses aren't in the code.
- Profession ids: 0 None, 1 Warrior, 2 Ranger, 3 Monk, 4 Necromancer, 5 Mesmer, 6 Elementalist, 7 Assassin,
  8 Ritualist, 9 Paragon, 10 Dervish.
- Attribute ids: 0 Fast Casting, 1 Illusion, 2 Domination, 3 Inspiration, 4 Blood, 5 Death, 6 Soul Reaping, 7 Curses,
  8 Air, 9 Earth, 10 Fire, 11 Water, 12 Energy Storage, 13 Healing, 14 Smiting, 15 Protection, 16 Divine Favor,
  17 Strength, 18 Axe, 19 Hammer, 20 Swordsmanship, 21 Tactics, 22 Beast Mastery, 23 Expertise, 24 Wilderness
  Survival, 25 Marksmanship, 29 Dagger Mastery, 30 Deadly Arts, 31 Shadow Arts, 32 Communing, 33 Restoration,
  34 Channeling, 35 Critical Strikes, 36 Spawning Power, 37 Spear Mastery, 38 Command, 39 Motivation, 40 Leadership,
  41 Scythe Mastery, 42 Wind Prayers, 43 Earth Prayers, 44 Mysticism.

### Equipment templates
- Type 15. Per item: slot (0 weapon, 1 off-hand, 2 chest, 3 legs, 4 head, 5 feet, 6 hands), item id, modifier count,
  dye, modifier ids. Full item and modifier id lists are on the wiki's "Equipment template format" page.
- Saved with your bars on the Templates page (each template and variation can hold several equipment sets).

## Skill data format
*(The page's own title: How the skill data is written.)*

### How to use this file (instructions for the assistant)

- Treat the skill entries below as the authoritative numbers. Quote values from the file; do not rely on memory for
  skill numbers, because many skills were rebalanced in 2026.
- Only PvP-legal skills are listed. PvE-only skills are excluded. Where a skill has a separate PvP version, only the
  "(PvP)" version is listed — that is the version used in GvG.
- When asked for damage, DPS, healing, timing or energy math, compute it with the formulas on the Damage formula, Weapons, Weapon modifiers and Attack speed pages and show
  the assumptions (attribute ranks, armor, weapon, crit chance, modifiers).
- Mark anything that comes from general knowledge rather than this file as such.
- Lines starting **Tested** on any knowledge page (and the Misc page) are the user's own in-game results. They override the wiki.
- Default GvG assumptions unless the user says otherwise: level 20, max armor, max-damage PvP weapons (PvP weapons are
  always max stats, requirement 9, and auto-customized for +20% damage), everything else (runes, insignia,
  inscriptions, attribute spread) variable.

#### Skill entry format
```
Name #ID | [Elite] Type | Campaign | costs
  Description. Ranges shown as a..b = value at attribute rank 0..rank 15.
  ~ Variable :: values at ranks 0-21, grouped in fives (e.g. "10-14: v10 v11 v12 v13 v14")
  # tags: conditions/effects caused, removed or prevented; target; range; area of effect; flags
  ! BUG / ANOMALY notes from the wiki (mechanical quirks not in the description)
```
Costs: E = energy, Ad = adrenaline strikes, S = sacrifice (% of max Health), U-1 = upkeep (−1 energy regeneration
pip while maintained), O = overcast, C = activation (cast) time in seconds, R = recharge in seconds. No C means no
activation time (instant, or for attack skills: uses the weapon's attack timing — see the Attack speed and timing page).
`[derived]` progression lines were not on the wiki's progression table; they are computed from the description range
with the wiki's own formula: value(rank) = round(v0 + rank × (v15 − v0)/15), rounding half away from zero.
"#ID" is the skill ID used in skill template codes (from Skill_template_format/Skill_list).

Effective attribute ranks above 12 come from a superior rune (+3, primary profession only), headgear (+1, primary
profession only) and skills/effects. Rank cap is 20 (21 with weapon "+1 attribute (chance)" mods).


### Wiki bug/anomaly notes
Included per skill as `!` lines. Lines tagged "[from PvE version page]" are notes written for the PvE version of a skill
that also has a PvP version; they usually still apply but check numbers.

## Misc

In-game findings that don't belong on another page. Findings that do belong somewhere (a condition, a weapon,
the Master of Damage) go on that page as a line starting **Tested (date):** — those lines override the wiki.

Tested findings so far are on: Conditions (Weakness), Weapon modifiers (Vampiric), Master of Damage (life steal,
Cracked Armor, axe and hammer DPS), GvG match rules (Victory or Death).

### Findings
- Nothing here yet.
