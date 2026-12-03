# Event-layer measures (step 1), 625 matches

Descriptive only: each measure split by who won the fight (or how a run or a split turned out). Step 2's node models test these as causes on unseen matches.

## Wrong casts (per player per fight)
- healer, interrupted after casting into a ready interrupt (no cancel): winners 0.12 (12654), losers 0.31 (12474)
- healer, casts interrupted: winners 0.13 (12654), losers 0.34 (12474)
- healer, casts while Dazed: winners 0.02 (12654), losers 0.03 (12474)
- healer, attacks while Blind: winners 0.0 (12654), losers 0.0 (12474)
- midline, interrupted after casting into a ready interrupt (no cancel): winners 0.18 (17305), losers 0.24 (14282)
- midline, casts interrupted: winners 0.19 (17305), losers 0.26 (14282)
- midline, casts while Dazed: winners 0.01 (17305), losers 0.01 (14282)
- midline, attacks while Blind: winners 0.02 (17305), losers 0.01 (14282)
- frontline, interrupted after casting into a ready interrupt (no cancel): winners 0.04 (6961), losers 0.11 (6112)
- frontline, casts interrupted: winners 0.04 (6961), losers 0.12 (6112)
- frontline, casts while Dazed: winners 0.0 (6961), losers 0.0 (6112)
- frontline, attacks while Blind: winners 0.11 (6961), losers 0.13 (6112)

## Frontline peel (share of frontline damage, per player per fight)
- on attackers of own backline: winners 0.47, losers 0.55 (6613 / 5668)
- on enemy healers: winners 0.43, losers 0.32 (6613 / 5668)

## Strips, Blind and hex removal (per team per match; winners against losers of the match)
- strips per match: winners 28.87, losers 24.15 (623 / 623 team-matches)
- useful share of strips: winners 0.69, losers 0.73 (604 / 572 team-matches)
- prots stripped off targets under attack: winners 7.14, losers 5.45 (623 / 623 team-matches)
- wasted removal casts: winners 22.44, losers 16.16 (623 / 623 team-matches)
- Blinds on enemy frontline: winners 1.37, losers 2.36 (623 / 623 team-matches)
- defensive Blinds (on a player hitting own healers): winners 0.28, losers 0.66 (623 / 623 team-matches)
- hexes on own healers removed (share): winners 0.3, losers 0.21 (583 / 593 team-matches)
- median seconds a hex stayed on own healers: winners 7.15, losers 5.86 (583 / 593 team-matches)

## Step 2a: right strip targets, right hexes removed, damage against the role's usual
Values from data (eventlayer_values.json): enchantments by recorded output per second up, hexes by recorded damage plus the drop in the hexed player's output.
- most valuable enchantments to strip (per second up): Patient Spirit 54.65, Aura of Faith 42.03, Reversal of Fortune 26.12, Balthazar's Aura 20.63, Double Dragon 20.28, Grenth's Aura 20.08, Life Sheath 19.96, Mark of Protection 18.58
- most costly hexes (per second on): Shatterstone 68.07 (direct 70.24, output drop -2.17, 2089), Incendiary Bonds 63.74 (direct 61.64, output drop 2.11, 71), Wandering Eye 62.15 (direct 55.45, output drop 6.69, 60), Smoldering Embers 58.25 (direct 58.68, output drop -0.43, 3299), Lightning Strike 42.31 (direct 43.4, output drop -1.09, 11674), Illusion of Pain 35.23 (direct 35.51, output drop -0.28, 340), Clumsiness 32.79 (direct 23.48, output drop 9.3, 69), Ineptitude 27.81 (direct 21.86, output drop 5.95, 80)
- strips on the best target in range (share): winners 0.5, losers 0.44 (603 / 572 team-matches)
- hex removals that took the most costly hex in range (share): winners 0.65, losers 0.61 (592 / 582 team-matches)
- value-weighted seconds a removed hex stayed on: winners 5.2, losers 5.62 (586 / 577 team-matches)
- healer, damage against the role's usual: winners 1.19 (125), losers 1.01 (191)
- midline, damage against the role's usual: winners 1.39 (17244), losers 0.98 (14162)
- frontline, damage against the role's usual: winners 1.37 (6961), losers 0.82 (6112)

## Spike timing (kill rate by how tightly the big hits landed)
- spread 0 to 0.5 s: killed 459 of 1110 (41%)
- spread 0.5 to 1.5 s: killed 765 of 1921 (40%)
- spread 1.5 to 9 s: killed 1035 of 3455 (30%)

## Run timing (capture rate)
- into an enemy power play: 739 of 1364 (54%); otherwise 4120 of 8014 (51%)
- enemy holds, its boost in 0 to 30 s: 160 of 361 (44%)
- enemy holds, its boost in 30 to 60 s: 328 of 651 (50%)
- enemy holds, its boost in 60 to 121 s: 2207 of 3659 (60%)
- runner Crippled during the run: 451 of 654 (69%); not: 4408 of 8724 (51%) (read with care: runs that get far are the ones that get Crippled; the run-outcome node of step 2 reads it at the same point of the run)
- runner knocked down: 617 of 903 (68%)

## Enemy captures (from the defending side)
- captures: 4859; runner never pushed: 2295; median run 34 s; median defenders free 8; nearest defender at mid-run, median 1448.5

## Splits
- splits: 4088, into the base: 1797
- answered on time (15 s or less): 1578; pit NPCs killed per split 0.57, split deaths 0.34
- answered in 15 to 60 s: 84; pit NPCs killed per split 1.15, split deaths 0.24
- answered after 60 s: 13; pit NPCs killed per split 3.38, split deaths 0.23
- never answered: 122; pit NPCs killed per split 0.48
- size 1: 1526; enemies drawn 2.1, own main minus enemy main +0.0, pit kills 0.30
- size 2: 1024; enemies drawn 2.4, own main minus enemy main -0.2, pit kills 0.36
- size 3+: 1538; enemies drawn 2.5, own main minus enemy main -0.5, pit kills 0.40
