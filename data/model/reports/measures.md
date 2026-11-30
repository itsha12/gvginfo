# Event-layer measures (step 1), 141 matches

Descriptive only: each measure split by who won the fight (or how a run, split or power play turned out). Step 2's node models test these as causes on unseen matches.

## Wrong casts (per player per fight)
- healer, interrupted after casting into a ready interrupt (no cancel): winners 0.11 (2812), losers 0.33 (2642)
- healer, casts interrupted: winners 0.12 (2812), losers 0.36 (2642)
- healer, casts while Dazed: winners 0.0 (2812), losers 0.03 (2642)
- healer, attacks while Blind: winners 0.0 (2812), losers 0.0 (2642)
- midline, interrupted after casting into a ready interrupt (no cancel): winners 0.17 (3391), losers 0.27 (2994)
- midline, casts interrupted: winners 0.18 (3391), losers 0.29 (2994)
- midline, casts while Dazed: winners 0.0 (3391), losers 0.01 (2994)
- midline, attacks while Blind: winners 0.01 (3391), losers 0.03 (2994)
- frontline, interrupted after casting into a ready interrupt (no cancel): winners 0.04 (1623), losers 0.12 (1297)
- frontline, casts interrupted: winners 0.04 (1623), losers 0.14 (1297)
- frontline, casts while Dazed: winners 0.0 (1623), losers 0.01 (1297)
- frontline, attacks while Blind: winners 0.11 (1623), losers 0.07 (1297)

## Frontline peel (share of frontline damage, per player per fight)
- on attackers of own backline: winners 0.48, losers 0.56 (1508 / 1180)
- on enemy healers: winners 0.41, losers 0.31 (1508 / 1180)

## Strips, Blind and hex removal (per team per match; winners against losers of the match)
- strips per match: winners 25.61, losers 20.79 (141 / 141 team-matches)
- useful share of strips: winners 0.66, losers 0.69 (137 / 126 team-matches)
- prots stripped off targets under attack: winners 6.65, losers 5.08 (141 / 141 team-matches)
- wasted removal casts: winners 21.15, losers 11.84 (141 / 141 team-matches)
- Blinds on enemy frontline: winners 0.87, losers 1.53 (141 / 141 team-matches)
- defensive Blinds (on a player hitting own healers): winners 0.26, losers 0.7 (141 / 141 team-matches)
- hexes on own healers removed (share): winners 0.32, losers 0.21 (128 / 134 team-matches)
- median seconds a hex stayed on own healers: winners 6.41, losers 5.66 (128 / 134 team-matches)

## Step 2a: right strip targets, right hexes removed, damage against the role's usual
Values from data (eventlayer_values.json): enchantments by recorded output per second up, hexes by recorded damage plus the drop in the hexed player's output.
- most valuable enchantments to strip (per second up): Patient Spirit 55.41, Aura of Faith 41.63, Reversal of Fortune 25.95, Double Dragon 23.7, Balthazar's Aura 23.66, Holy Veil 21.14, Divine Spirit 20.65, Grenth's Aura 20.37
- most costly hexes (per second on): Deep Freeze 111.64 (direct 111.75, output drop -0.11, 17), Shatterstone 69.42 (direct 72.03, output drop -2.62, 881), Incendiary Bonds 59.26 (direct 59.46, output drop -0.2, 51), Smoldering Embers 54.81 (direct 57.09, output drop -2.27, 1747), Lightning Strike 43.55 (direct 44.75, output drop -1.21, 5887), Illusion of Pain 29.91 (direct 31.21, output drop -1.3, 42), Backfire 25.74 (direct 24.07, output drop 1.67, 181), Lightning Surge 24.72 (direct 31.7, output drop -6.98, 2439)
- strips on the best target in range (share): winners 0.52, losers 0.44 (137 / 126 team-matches)
- hex removals that took the most costly hex in range (share): winners 0.66, losers 0.62 (128 / 129 team-matches)
- value-weighted seconds a removed hex stayed on: winners 4.85, losers 5.3 (128 / 125 team-matches)
- healer, damage against the role's usual: winners 1.22 (48), losers 1.14 (31)
- midline, damage against the role's usual: winners 1.32 (3376), losers 0.88 (2952)
- frontline, damage against the role's usual: winners 1.35 (1623), losers 0.77 (1297)

## Spike timing (kill rate by how tightly the big hits landed)
- spread 0 to 0.5 s: killed 60 of 171 (35%)
- spread 0.5 to 1.5 s: killed 176 of 404 (44%)
- spread 1.5 to 9 s: killed 185 of 595 (31%)

## Run timing (capture rate)
- into an enemy power play: 169 of 321 (53%); otherwise 909 of 1743 (52%)
- enemy holds, its boost in 0 to 30 s: 33 of 85 (39%)
- enemy holds, its boost in 30 to 60 s: 85 of 170 (50%)
- enemy holds, its boost in 60 to 121 s: 488 of 812 (60%)
- runner Crippled during the run: 124 of 177 (70%); not: 954 of 1887 (51%) (read with care: runs that get far are the ones that get Crippled; the run-outcome node of step 2 reads it at the same point of the run)
- runner knocked down: 99 of 161 (61%)

## Enemy captures (from the defending side)
- captures: 1078; runner never pushed: 535; median run 34.0 s; median defenders free 8.0; nearest defender at mid-run, median 1868.0

## Splits
- splits: 884, into the base: 358
- answered on time (15 s or less): 302; pit NPCs killed per split 0.58, split deaths 0.33
- answered in 15 to 60 s: 19; pit NPCs killed per split 0.89, split deaths 0.11
- answered after 60 s: 5; pit NPCs killed per split 3.60, split deaths 0.20
- never answered: 32; pit NPCs killed per split 0.69
- size 1: 335; enemies drawn 2.0, own main minus enemy main +0.1, pit kills 0.34
- size 2: 230; enemies drawn 2.4, own main minus enemy main +0.0, pit kills 0.40
- size 3+: 319; enemies drawn 2.5, own main minus enemy main -0.4, pit kills 0.38

## Power plays (all sizes)
- 1 up: 902; killed in 382 (42%); lost a player in 96
- 2 up: 179; killed in 89 (50%); lost a player in 18
- 3+ up: 113; killed in 68 (60%); lost a player in 12
- why the enemy was short (player-seconds): dead 15889, push side 4830, backside 4133, enemy base 4000, own base 3564, running flag 2032
