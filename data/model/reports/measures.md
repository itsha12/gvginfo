# Event-layer measures (step 1), 626 matches

Descriptive only: each measure split by who won the fight (or how a run or a split turned out). Step 2's node models test these as causes on unseen matches.

## Wrong casts (per player per fight)
- healer, interrupted after casting into a ready interrupt (no cancel): winners 0.12 (12679), losers 0.32 (12498)
- healer, casts interrupted: winners 0.13 (12679), losers 0.34 (12498)
- healer, casts while Dazed: winners 0.02 (12679), losers 0.03 (12498)
- healer, attacks while Blind: winners 0.0 (12679), losers 0.0 (12498)
- midline, interrupted after casting into a ready interrupt (no cancel): winners 0.18 (17338), losers 0.24 (14319)
- midline, casts interrupted: winners 0.19 (17338), losers 0.26 (14319)
- midline, casts while Dazed: winners 0.01 (17338), losers 0.01 (14319)
- midline, attacks while Blind: winners 0.02 (17338), losers 0.01 (14319)
- frontline, interrupted after casting into a ready interrupt (no cancel): winners 0.04 (6970), losers 0.11 (6112)
- frontline, casts interrupted: winners 0.04 (6970), losers 0.12 (6112)
- frontline, casts while Dazed: winners 0.0 (6970), losers 0.0 (6112)
- frontline, attacks while Blind: winners 0.11 (6970), losers 0.13 (6112)

## Frontline peel (share of frontline damage, per player per fight)
- on attackers of own backline: winners 0.47, losers 0.55 (6621 / 5668)
- on enemy healers: winners 0.43, losers 0.32 (6621 / 5668)

## Strips, Blind and hex removal (per team per match; winners against losers of the match)
- strips per match: winners 28.84, losers 24.13 (624 / 624 team-matches)
- useful share of strips: winners 0.69, losers 0.73 (605 / 573 team-matches)
- prots stripped off targets under attack: winners 7.14, losers 5.44 (624 / 624 team-matches)
- wasted removal casts: winners 22.41, losers 16.13 (624 / 624 team-matches)
- Blinds on enemy frontline: winners 1.37, losers 2.36 (624 / 624 team-matches)
- defensive Blinds (on a player hitting own healers): winners 0.28, losers 0.66 (624 / 624 team-matches)
- hexes on own healers removed (share): winners 0.3, losers 0.21 (584 / 594 team-matches)
- median seconds a hex stayed on own healers: winners 7.16, losers 5.86 (584 / 594 team-matches)

## Step 2a: right strip targets, right hexes removed, damage against the role's usual
Values from data (eventlayer_values.json): enchantments by recorded output per second up, hexes by recorded damage plus the drop in the hexed player's output.
- most valuable enchantments to strip (per second up): Patient Spirit 54.7, Aura of Faith 42.1, Reversal of Fortune 26.13, Balthazar's Aura 20.61, Double Dragon 20.28, Grenth's Aura 20.08, Life Sheath 19.98, Dwayna's Sorrow 18.22
- most costly hexes (per second on): Shatterstone 68.07 (direct 70.24, output drop -2.17, 2089), Incendiary Bonds 63.74 (direct 61.64, output drop 2.11, 71), Wandering Eye 62.15 (direct 55.45, output drop 6.69, 60), Smoldering Embers 58.24 (direct 58.61, output drop -0.37, 3339), Lightning Strike 42.2 (direct 43.3, output drop -1.1, 11767), Illusion of Pain 35.23 (direct 35.51, output drop -0.28, 340), Clumsiness 32.79 (direct 23.48, output drop 9.3, 69), Ineptitude 27.81 (direct 21.86, output drop 5.95, 80)
- strips on the best target in range (share): winners 0.5, losers 0.44 (604 / 573 team-matches)
- hex removals that took the most costly hex in range (share): winners 0.65, losers 0.61 (593 / 583 team-matches)
- value-weighted seconds a removed hex stayed on: winners 5.2, losers 5.61 (587 / 578 team-matches)
- healer, damage against the role's usual: winners 1.18 (125), losers 0.98 (199)
- midline, damage against the role's usual: winners 1.39 (17277), losers 0.98 (14199)
- frontline, damage against the role's usual: winners 1.36 (6970), losers 0.82 (6112)

## Spike timing (kill rate by how tightly the big hits landed)
- spread 0 to 0.5 s: killed 459 of 1110 (41%)
- spread 0.5 to 1.5 s: killed 765 of 1921 (40%)
- spread 1.5 to 9 s: killed 1035 of 3455 (30%)

## Run timing (capture rate)
- into an enemy power play: 740 of 1365 (54%); otherwise 4129 of 8032 (51%)
- enemy holds, its boost in 0 to 30 s: 161 of 362 (44%)
- enemy holds, its boost in 30 to 60 s: 329 of 653 (50%)
- enemy holds, its boost in 60 to 121 s: 2212 of 3667 (60%)
- runner Crippled during the run: 451 of 654 (69%); not: 4418 of 8743 (51%) (read with care: runs that get far are the ones that get Crippled; the run-outcome node of step 2 reads it at the same point of the run)
- runner knocked down: 618 of 904 (68%)

## Enemy captures (from the defending side)
- captures: 4869; runner never pushed: 2303; median run 34 s; median defenders free 8; nearest defender at mid-run, median 1453.5

## Splits
- splits: 4099, into the base: 1805
- answered on time (15 s or less): 1585; pit NPCs killed per split 0.57, split deaths 0.34
- answered in 15 to 60 s: 85; pit NPCs killed per split 1.18, split deaths 0.24
- answered after 60 s: 13; pit NPCs killed per split 3.38, split deaths 0.23
- never answered: 122; pit NPCs killed per split 0.48
- size 1: 1528; enemies drawn 2.1, own main minus enemy main +0.0, pit kills 0.30
- size 2: 1025; enemies drawn 2.4, own main minus enemy main -0.2, pit kills 0.36
- size 3+: 1546; enemies drawn 2.5, own main minus enemy main -0.5, pit kills 0.40
