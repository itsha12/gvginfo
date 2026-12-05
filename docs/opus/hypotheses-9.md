# H44 and H45 (2026-12-05)

Opus Builder C21, 5 December 2026, built to `fa18-spec-h44-h45.md` with Fable Analysis 18's five answers of the same day. Read only, on batch 18's
1,007 counted matches (all read, none failed). Engine: main at b4d882f6, as C17. Nothing was fitted, nothing went to GitHub, no sealed field was read,
and there is no report wording here. A verdict is a reading of the data, not advice.

Scripts in the kit (`hypotheses-kit/`):
- `c21_ex.py` → `c21_out/`: per match, the level seconds, the hindrances, the removal casts and the H45 attempt readings.
- `c21_tg_ex.py` → `c21_tg_out/`: attack and cast targets in the 6 s before each attempt.
- `c21_lib.py`: shared helpers.
- `c21_h44.py` → `results/c21_h44.txt`, `results/c21_h44_count.txt`, and `results/c21_h44_nokeep.txt` (the check described below).
- `c21_h45.py` → `results/c21_h45.txt` and `results/c21_h45_count.txt` (level pool); `POOL=wide` → `results/c21_h45_wide*.txt`.
- `c21_check.py` → `results/c21_check.txt` (R-707).
- Window rows: `c21_h44_rows.json`.

Common rules, the same as C17:
- Ranges are 90%, from drawing whole matches again (300 draws).
- "No information" is the label shuffled inside the held cells, 200 times.
- Verdicts: **holds** = the range is clear of 0, the difference is outside the no-information range, and inside one match it has the same sign; **leans** =
  one of the first two; otherwise **no difference**. A side under 100 is **too few**.
- Cut-offs marked C: are mine (the list is in section 5).

## 1. What is true today

**H44, level fights (2,729 windows of up to 20 s in 317 matches, both teams eight alive at a main fight, price 40 to 60):**
- **Damage dealers free (P1): no difference on attempts once the other four are held.**
  - Alone, it reads the other way: a team with two or more damage dealers hindered begins more attempts (0.37 against 0.29 a window, held on the
    minute and strength gap, "holds" against his prediction).
  - That comes from being in the fight. Hindrances land on players who are in range and casting (interrupted −0.11 is the largest). Held on the
    players in range, the ratio and both monks' energy, it goes to +0.02 (range −0.01 to +0.06): no difference.
  - **His test of "wrong" is met.** With only the strength gap held, attempts do not rise with damage dealers free (−0.04, the other way). So free
    damage dealers are not what lets a team make its attempts in these data.
  - On kills, with the others held, all free gets +1.4 points of a kill in the window (holds). But this is fragile: in the run where windows the kill
    cuts short are dropped (the check), it is −0.4, no difference.
- **What does go with attempts:**
  - **P5, damage dealers in range: holds, and it is the largest reading.** 5 or more in range against 2 or fewer: +0.49 attempts a window, +0.21
    attempts with 2+ big hits together, +12.5 points of a kill. It stands with the others held, and inside one match.
  - **P2, the ratio met (R-457): holds.** +0.16 attempts with the others held, +0.09 attempts with 2+ together. Alone it is +6.6 points of a kill;
    with the others held, +1.8 (range touches 0): no difference.
  - **P3, their lower backline monk at 28 or under: on kills, holds** (+3.4 points with the others held, +4.5 alone). On attempts it holds alone
    (+0.09) and is no difference with the others held. It does not raise the share of attempts with hits landing together.
  - **P4, their own lower monk 29 or over: leans** on attempts (+0.05 with the others held). Alone it is no difference.
- So in a level fight the attempts come from damage dealers standing in range of the enemy and a ratio that can kill. Low energy on their backline
  shows on the kill, not on the attempt.

**H45, the attempts of C17's pools (1,625 level, 4,821 wide):**
- **The build (P1): holds, large.**
  - Spike build by the engine's label: 15.3% of attempts with 3+ big hits inside 0.5 s, against 1.7% (+13.3 held).
  - For 2+ hits: 49.7% against 15.1%.
  - By label, 3+ together: WoC spike 25%, invoke spike 17%, paragon spike 8%, balance 1.7%.
- **Damage dealers free and in range at the first hit (P2): holds, beside the build.**
  - 4+ against 2 or fewer: +12.1 points (level), +12.4 (wide).
  - With the build held: +5.0, leans (level); +9.9, holds (wide).
  - Inside one match, the same team's attempts with more free and in range have 3+ together more often in 65% of split pairs (no information
    42 to 59%); wide 64% (no information 44 to 55%).
- **Guilds differ beyond chance**, inside the spike builds too.
  - Spread of the guilds' shares: 5.4 points against 2.4 to 4.3 by chance (level); 7.4 against 2.1 to 3.5 (wide).
  - Inside spike builds (wide): 12.7 against 3.4 to 5.7 by chance.
  - Inside non-spike builds: 2.2 against 1.0 to 1.7.
- **His test of "wrong" is not met.** Hits together follow the build most, but not the build alone: the attackers free and in range count beside it,
  and guilds on the same kind of build differ beyond chance.
- **P5, the same target called:**
  - As written (2 s before), it is mostly the result itself. A cast begun in the 2 s before lands inside the half second, so "3 or more on him" is
    nearly the definition of 3+ hits (2 against 1: 0.0% and 0.0%).
  - Read earlier (already on him 2 to 5 s before): it goes the other way (−8.2), and to no difference once the build is held. Builds that keep
    pressure on one target hold it longer; spikes switch onto a fresh one.
- **P3 setups and P4 interrupts: no difference once the build is held.** On the level pool P4's sides are too few. In the wide pool an attacker
  interrupted in the 3 s before goes with *more* hits together (−11.5 on 2+, holds), and that is gone with the build held (spike builds draw the
  interrupts). Defenders' interrupts spent against kept: no difference.

Selection limits all of it: a team spikes when it sees the moment, and stands in range when it means to fight. A hindrance lands where the fight
already is.

## 2. Count first (readings named)

**H44 windows.**
- A level second: both teams all eight alive (C4's record, `c4_up_out`; engine alive for the main-fight reading); a main fight exists (ud_ex.py's:
  the largest `Moments.fights` group holding half of each team's living main team); and team 1's steady price (median of seven 5 s readings) is 40 to 60.
- 20 s windows run from a stretch's first second. Any death of either team ends the stretch (the first kill), and the window holding the death runs
  to it.
- Kept apart: windows under 10 s that no kill ends (431), and windows with under 90 s left (46).
- **2,729 windows (5,458 team rows) in 317 matches; 1,910 full 20 s windows.**
  - Attempts a team-window: 0.316; with 2+ big hits inside 0.5 s: 0.090; a kill: 7.6%.
  - Of C17's 252 level-pool kills, 223 fall inside a window. The other 29: price outside the band at the second before (16), level until the kill but
    not in a window (10), no level second in the 25 s before (3).
- Living players in the main fight group (stored a team-window, so it can be cut later): 8 in 1,837 rows; 7 in 1,431; 6 in 801; 5 in 629; 4 or fewer
  in 760.
- Damage dealers a team (R-1036: not a healer, Ritualists out): 5 in 3,088 rows; 4 in 1,971; 6 in 294; 7 in 91; 3 in 14.

| reading | team-window rows a side (matches) |
|---|---|
| P1 damage dealers free, at no moment hindered in the first 10 s (count 0 to 7) | 0: 12; 1: 105; 2: 489; 3: 1,389; 4: 2,105; 5: 1,200; 6: 128; 7: 30 |
| P1 bands | all free 2,157 (282 m); one hindered 1,970 (285 m); two or more 1,331 (252 m) |
| P1, 5 s cut (hindered 5 s or more) | all free 3,915; one hindered 1,186; two or more 357 (131 m) |
| each hindrance (rows with one or more of the team's damage dealers under it) | Blind 214 (45 m); Weakened 281; Dazed, not frontline 100 (51 m); attack/cast hex 919; snared 1,517; knocked down 1,148; interrupted 1,016 |
| P2 ratio met / not met | 2,773 / 2,685 |
| P3 their lower monk | 12 or under 67 (43 m); 13 to 28: 738; 29 to 38: 1,874; 39 and over 2,665; unread 114 |
| P4 own lower monk | the same counts (every window has both teams) |
| P5 damage dealers in range | 2 or fewer 1,481; 3 or 4: 2,767; 5 or more 1,210 |

Seconds hindered in the first 10 s, a team-window (summed over its damage dealers): snare 2.6, knocked down 0.7, hex 1.4, interrupted 0.2, the rest
under 0.4 (`results/c21_h44.txt`).

The hexes counted as punishing attacking or casting (skill tags, trigger attacking, casting or using a skill): Arcane Conundrum, Arcane Languor,
Backfire, Clumsiness, Defender's Zeal, Diversion, Empathy, Faintheartedness, Frustration, Guilt, Ineptitude, Insidious Parasite, Migraine, Mistrust,
Overload, Power Leech, Price of Failure, Price of Pride, Shadow of Fear, Shame, Spirit Shackles, Spiteful Spirit, Stolen Speed, Visions of Regret,
Wandering Eye, Wastrel's Demise, Wastrel's Worry.

Snares:
- Crippled.
- Hexes tagged "slows" (not R-738's not_snare): Binding Chains, Crippling Anguish, Deep Freeze, Earthen Shackles, Ethereal Burden, Freezing Gust,
  Grasping Earth, Ice Prison, Ice Spikes, Imagined Burden, Kitah's Burden, Mind Freeze, Shadow Prison, Shadowy Burden, Shard Storm, Shatterstone,
  Siphon Speed, Sum of All Fears, Teinai's Prison, Winter's Embrace.

Knocked down = gvg.report's knockdowns, held 2 s. Interrupted = an interrupt landed on him. Dazed counts only for a damage dealer who is not
frontline (`common.line`). Enchantment removal on an attacker (his K12) is not a state, and is left out.

**H45 attempts.** C17's pools as stored: level 1,625 attempts in 261 matches; wide 4,821 in 417. All matched.
- Hits together (`n05`): level 0: 116 (no big hit); 1: 1,011; 2: 371; 3+: 127.
- Build: spike 731 / not 894 (level); 2,161 / 2,660 (wide).
- P2 free and in range: 2 or fewer 359; 3: 529; 4 or more 737.
- P3: setup skill all in place 246; some not in place 243; none cast 1,136.
- P4: attacker interrupted 98 (level, too few); 250 (wide). Defenders' interrupts spent 45 (level, too few); 173 (wide).
- P5 (2 s before): 0: 30; 1: 300; 2: 545; 3+: 750. P5b (2 to 5 s before): 1 or none 1,057; 2: 412; 3+: 156.

Every side under 100 is marked too few in the tables. Those sides are Dazed (100, just at the line), their monk 12 or under (67), and the level
pool's P4 sides; the wide pool reads P4.

**R-707** (`results/c21_check.txt`, seed 707): 20 free and 20 hindered damage dealers at random against the raw event stream. **20 of 20 agree on each
side.**
- What the raw side reads:
  - a condition applied ('co') in the 25 s before and not removed ('cr') before the window;
  - a hex or snare hex cast on him ('cs' or 'sa') in the 20 s before;
  - the track's state 'k';
  - 'ir'.
- Two first readings were wrong and were mended before the result was read:
  - A Crippled applied minutes earlier with no 'cr' in the stream looked open.
  - Hexes are not found as 'sa'.
- How long a hex lasts is gvg.report's own simulation (close reason "simulated_duration_elapsed"); the raw stream has the cast, not the end.

## 3. H44 tables (the full tables, with each of the three results, are in `results/c21_h44.txt`)

**Each alone, attempts begun in the window.** Held on the minute and the strength gap. Fight state is left out, the lead for P1, because its deaths
model reads the hindrances: knocked down, Dazed, Crippled, interrupts, hexes, Blind and Weakness as conditions. It does not read monk energy.

| part: side / against | rows a side | attempts a side | held difference (90%) | no information | inside one match | verdict |
|---|---|---|---|---|---|---|
| P1 all free / two or more hindered | 2,157 / 1,331 | 0.290 / 0.366 | −0.074 (−0.120 to −0.029) | ±0.03 | −0.038 | holds, the other way |
| P1 all free / one hindered | 2,157 / 1,970 | 0.290 / 0.311 | −0.022 | ±0.03 | −0.009 | no difference |
| P1, 5 s cut: all free / two or more | 3,915 / 357 | 0.311 / 0.375 | −0.080 (−0.155 to −0.016) | ±0.05 | −0.010 | holds, the other way |
| Blind no / yes | 5,244 / 214 | 0.316 / 0.327 | −0.012 | | | no difference |
| Dazed (not frontline) no / yes | 5,358 / 100 | | −0.001 | | | no difference |
| Weakened no / yes | 5,177 / 281 | | −0.047 | | | no difference |
| attack/cast hex no / yes | 4,539 / 919 | 0.308 / 0.359 | −0.062 (−0.123 to −0.009) | | −0.031 | holds, the other way |
| snared no / yes | 3,941 / 1,517 | | +0.005 | | | no difference |
| knocked down no / yes | 4,310 / 1,148 | | −0.033 | | +0.051 | leans, the other way |
| interrupted no / yes | 4,442 / 1,016 | 0.292 / 0.422 | −0.113 (−0.161 to −0.069) | ±0.04 | −0.062 | holds, the other way |
| P2 ratio met / not | 2,773 / 2,685 | 0.439 / 0.189 | +0.249 (+0.220 to +0.280) | ±0.02 | +0.129 | holds |
| P5 in range 5+ / 2 or fewer | 1,210 / 1,481 | 0.616 / 0.122 | +0.488 (+0.434 to +0.540) | ±0.04 | +0.296 | holds |
| P5 in range 3 or 4 / 2 or fewer | 2,767 / 1,481 | 0.289 / 0.122 | +0.168 | ±0.03 | +0.162 | holds |

**P3 and P4, the same held on the fight state as well (the lead for them).** Attempts / a kill:

| part | attempts, held difference | verdict | kill, points | verdict |
|---|---|---|---|---|
| P3 their lower monk 13 to 28 / 39 and over | +0.11 | holds | +4.0 | holds |
| P3 29 to 38 / 39 and over | +0.09 | holds | +2.0 | holds |
| P3 28 or under / 29 or over | +0.09 | holds | +4.4 | holds |
| P3 12 or under / 39 and over | +0.26 | too few (67) | +18.3 | too few |
| P4 own lower monk 39 and over / 29 to 38 | −0.04 | holds, the other way | −1.3 | leans, the other way |
| P4 29 or over / 28 or under | −0.02 | no difference | −1.6 | no difference |

(Figures above are from the fight-state-held block of `results/c21_h44.txt`. Without fight state the P3 kill figures are +4.2, +2.1 and +4.5, the same
verdicts.) Attempts with 2+ together: P3 and P4 make no difference in any band; P1's "interrupted" is −0.06, the other way; P2 is +0.11 and P5 +0.19.

**All five together** (each held on the minute, fight state, strength gap and the other four):

| part | attempts | 2+ together | a kill (points) |
|---|---|---|---|
| P1 all free / some hindered | +0.019 (−0.006 to +0.055), no difference | −0.001, no difference | +1.4 (+0.3 to +2.9), holds |
| P2 ratio met / not | +0.159, holds | +0.090, holds | +1.8 (−0.0 to +4.2), no difference |
| P3 their lower monk 28 or under / 29+ | +0.026, no difference | −0.008, no difference | +3.4 (+0.6 to +5.7), holds |
| P4 own lower monk 29+ / 28 or under | +0.046 (+0.003 to +0.084), leans | +0.025, no difference | −0.3, no difference |
| P5 in range 5+ / 2 or fewer | +0.485, holds | +0.209, holds | +12.5, holds |

**The test of "wrong"** (only the strength gap held): all free against some hindered, −0.043 attempts (holds, the other way). Against two or more
hindered, −0.078. Damage dealers free do not raise the attempts.

**Inside one match** (the same team's windows with more damage dealers free against fewer; 23,208 pairs in 494 team-matches):
- More attempts with more free in 47.5% of split pairs (no information 47.3 to 52.5%): no difference.
- 2+ together: 41.9%, the other way.
- A kill: 47.7%.

**R-1045's results in each window, both teams** (means a team-window; each team's own row gives its side):

| damage dealers | rows | attempts | kills | own deaths | our flag in | their flag stopped | their NPCs killed | our NPCs lost | death penalty on them |
|---|---|---|---|---|---|---|---|---|---|
| all free | 2,157 | 0.290 | 0.076 | 0.058 | 0.169 | 0.008 | 0.055 | 0.081 | 1.05 |
| one hindered | 1,970 | 0.311 | 0.074 | 0.084 | 0.142 | 0.009 | 0.065 | 0.053 | 1.02 |
| two or more hindered | 1,331 | 0.366 | 0.095 | 0.108 | 0.119 | 0.009 | 0.085 | 0.060 | 1.39 |

All free less two or more hindered, held on the minute, fight state and strength gap, each with its verdict:
- attempts −0.076, holds the other way;
- kills −0.016, leans;
- own deaths −0.046, holds (fewer deaths when free);
- our flag in +0.054, holds;
- their flag stopped −0.001, no difference;
- their NPCs killed −0.037, holds;
- our NPCs lost +0.011, no difference;
- death penalty on them −0.28, leans.

The windows with damage dealers hindered are fight windows (more attempts, more deaths both ways, more NPC kills). The windows with all free are
flag-running windows (more caps).

The ratio met less not met: attempts +0.24, kills +0.061 and death penalty on them +0.89 all hold. Own deaths +0.052 also holds: a fight both teams
can kill in. Our flag in −0.029 leans, their NPCs killed −0.024 holds, and their flag stopped and our NPCs lost make no difference.

**The check** (`results/c21_h44_nokeep.txt`, windows the kill cuts short under 10 s dropped):
- All five together, attempts: P1 +0.016, no difference; P2 +0.17, holds; P5 +0.52, holds.
- Kill: P1 −0.4, no difference (+1.4 in the main run); P2 +1.5, holds; P3 +2.0, holds; P5 +5.4, holds.

**Their side of it** (every hindrance on a team's damage dealers in a window's first 10 s, by whom; K13's removal). "Carried" = a removal skill of the
right kind (conditions, or hexes) on any bar of the hindered team. "Used" = a removal cast by his team on him while it lasted.
- **Blind** (316):
  - put on by Elementalists 162, a caster not recorded 114, Ritualists 35;
  - removal carried in every case, used on him in 142 (45%).
- **Weakness** (307):
  - Necromancers 135, Dervishes 53, Warriors 49, Monks 40, Elementalists 30;
  - used in 172 (56%).
- **Daze** (101):
  - not recorded 75, Rangers 12, Dervishes 11;
  - used in 53.
- **Hexes** (1,344):
  - Empathy (Mesmer) 389, Insidious Parasite (Necromancer) 227, Wastrel's Demise 197, Faintheartedness 120, Guilt 82, Frustration 75, Migraine 70,
    Arcane Conundrum 43;
  - hex removal carried in every case, used on him in 635 (47%).
- **Snares** (2,095):
  - Crippled: not recorded 643, Rangers 220, Dervishes 182, Monks 99;
  - snare hexes: Ethereal Burden 126, Mind Freeze 123, Kitah's Burden 122, Freezing Gust 115, Shatterstone 65, Shard Storm 58;
  - used in 847 (40%); 3 cases with no removal carried.
- **Knockdowns** (1,384): "Coward!" 395, Hammer Bash 319, Psychic Instability 132, Bane Signet 80, Bull's Strike 74, Lightning Surge 62, Shove 51.
- **Interrupts** (1,247): Complicate 319, Power Spike 277, Cry of Frustration 116, Psychic Instability 110, Power Leak 75, Savage Shot 73.

An instant removal (a shout, a flash enchantment) has no target in the record, so "used" undercounts.

## 4. H45 tables (`results/c21_h45.txt`, `results/c21_h45_wide.txt`)

Share with 3+ big hits inside 0.5 s, points. Held on attackers alive, the minute, the target's death penalty band and the strength gap. "Build held" adds
the engine's label. Level pool first; wide pool after the slash where it differs.

| part: side / against | attempts a side | share a side | held difference (90%) | build held | inside one match | verdict (level / wide) |
|---|---|---|---|---|---|---|
| P1 spike build / not | 731 / 894 | 15.3 / 1.7 | +13.3 (+10.2 to +16.7) / +14.6 | | | holds / holds |
| P2 free and in range 4+ / 2 or fewer | 737 / 359 | 14.0 / 2.2 | +12.1 (+8.7 to +14.9) / +12.4 | +5.0 (+0.0 to +11.5), leans / +9.9 (+6.5 to +12.5), holds | +2.9 | holds / holds |
| P2 3 / 2 or fewer | 529 / 359 | 3.0 / 2.2 | +1.4 / +1.9 | +0.3 / +1.8, holds | | no difference / holds |
| P3 setups all in place / some not | 246 / 243 | 4.5 / 7.4 | −3.5 / −0.6 | −3.1 / +0.0 | | no difference |
| P3 all in place / no setup skill | 246 / 1,136 | 4.5 / 8.6 | −3.9 / −4.4, leans | −0.7 / −1.0, no difference | | leans (the build) |
| P4 none interrupted / an attacker interrupted | 1,527 / 98 | 7.5 / 13.3 | −5.7 / −3.1 | +0.1 / +1.6 | | too few / no difference |
| P4 defenders' interrupts spent / kept | 45 / 1,394 | | −3.5 / +1.4 | | | too few / no difference |
| P5 same target 2 s before, 3+ / 1 | 750 / 300 | 16.9 / 0.0 | +17.1 / +17.1 | +15.6 | +8.9 | holds (mostly the result itself) |
| P5b already on him 2 to 5 s before, 3+ / 1 or none | 156 / 1,057 | 3.2 / 9.6 | −8.2 / −6.6 | −1.2 / −1.1, no difference | | holds the other way, gone with the build |

On 2+ together:
- the build +35.2;
- P2 4+ against 2 or fewer +30.7 (build held +24.4, holds);
- P2 3 against 2 or fewer +8.1 (build held +8.0, holds);
- P4 in the wide pool −11.5 (holds the other way; build held −3.3, no difference).

**Inside one match** (the same team's attempts, more free and in range against fewer):
- level: 3,072 pairs in 254 team-matches; 3+ together more often with more free in 65.2% of split pairs (10.8% against 6.8%); no information 42 to
  59%;
- wide: 64.1%, no information 44 to 55%;
- on 2+ together: 60.4% (level) and 59.3% (wide).

**By guild** (30 or more attempts; the full tables in the results):
- Level: highest Fun 22.5% (100% spike-build attempts), TFS 14.0%, cope 13.9%, hdm 13.6%. Lowest chic and MBP 0.0%, Apes 1.6%.
- Wide:
  - 옷옷옷옷 32.8% (54% spike) and Fun 29.3% are highest;
  - BcS 12.4% (453 attempts);
  - chic 0.0% (238), MBP 0.8%, Apes 1.0%.
- Spread beyond chance in both pools, and inside each kind of build (section 1).

**Fable Analysis 18's counts:**
- Every archetype label, wide pool (3+ / 2+): WoC spike 25.8% / 56.2%; invoke spike 17.2 / 51.9; paragon spike 8.2 / 42.0; other 4.8 / 22.6; double
  hammer balance 2.0 / 20.9; balance 1.1 / 13.7; hex way 0.0 / 12.5. The level pool gives the same order.
- Team builds outside the spike labels with 30 or more attempts:
  - told by all eight bars' families: level 0 builds of 248; wide 5 of 423;
  - told by the non-monk bars: level 1; wide 13;
  - the highest is 6.1% (HC and hdm's "Coward!" W/A, Avatar of Balthazar D/W, Burning Arrow R/Rt, two Energy Surge, three monks);
  - **No missed spike build shows:** none above 6% at 30 attempts. Team compositions rarely reach 30 attempts, so this grain is thin.
  - By guild and label outside spikes: the highest is HC balance at 5.4% of 92.
- Attackers' families (data/builds.json; share of attempts with 3+ together where the family is among the attackers, 40 or more attempts):
  - Glass Arrows R/N 28.6% (42);
  - Word of Censure Mo/D 20.0%; Invoke Lightning E/P 19.0%; Shatter Storm Me/Rt 18.2%; Word of Censure Mo/A 17.0% (359); Mind Freeze E/A 15.1%;
  - Avatar of Balthazar D/Rt 0.0% (136); Weaken Knees N/A 0.0%; Hundred Blades W/Rt 0.8%; "Coward!" W/A 1.5% (323).

## 5. Decided by Claude (for him or Fable to overrule)

- **Windows the first kill ends are kept at any length.** Without this, 220 of the 252 kills fell out: the kill cuts its window under 10 s, and that
  window was being dropped. With it, 223 fall in. Every window cut short by anything else still needs 10 s.
- **A stretch runs to the kill.** It ends at the death's second, so the kill sits inside its window.
- **A gap of 2 s or less in the main fight or the price band, with no death in it, does not end a stretch.** It is a flicker of the reading. A gap of
  3 s gave the same counts.
- The price is team 1's steady price (team 2's is its mirror).
- **Bands:**
  - P1: all free, one hindered, two or more.
  - P5 (H44): 2 or fewer, 3 or 4, 5 or more in range.
  - P2 (H45): 2 or fewer, 3, 4 or more free and in range. "1 or none" had 99 attempts, so it was widened before any comparison was read.
  - P3/P4 pooled: 28 or under against 29 or over (his bands also given one by one).
- A knockdown counts as a hindrance for 2 s.
- **H45 P3.** A setup skill is any skill whose tag adds damage or disables on a foe with a trigger on the target's state (hexed, a condition,
  knocked down, moving, not moving, enchanted, health below 50%), or whose skills.json `requires` names knockdown, hexed or Weakness. "In place" is read
  at the cast's start.
  - Left out, because the condition is on the user or the skill reads the other way: Angorodon's Gaze, Aura Slicer, Forked Arrow, Golden Fang Strike,
    Golden Lotus Strike, Lyssa's Assault, Mind Burn, Mind Freeze, Mind Shock, Mystic Sweep, Test of Faith, Wielder's Strike.
  - A bonus that is not needed, such as Auspicious Blow's unblockable on a Weakened foe (3 of 85 in place), counts as "not in place". This is a
    reading of the tags, not Reading's step 8 (not built).
  - Not read: lead and off-hand chains, health thresholds other than 50%, "more energy".
- **H45 P5b**, the earlier window (2 to 5 s before), was added because P5 as written overlaps the hits.

## 6. Ten cases a side (each with link and time; every list is in the results files)

**H44, all free:**
1. https://gvg.report/report/7c9015db-a9a7-582e-ab60-1230dba884cc#map 20:43 to 21:03: Crew against Book; 5 of 5 free, ratio not met (4 v 3), their lower monk 25; no attempt.
2. https://gvg.report/report/0a683b06-f139-5649-aea9-1b60ab4037e1#map 10:32 to 10:52: hold against HC; 5 of 5 free, ratio met, in range 1; no attempt.
3. https://gvg.report/report/25b008b8-486d-5f15-a310-114f6eecca05#map 1:23 to 1:43: hook against Id; 4 of 4 free, in range 4; no attempt.
4. https://gvg.report/report/9d84b1e6-6aef-5d0c-a417-fb87875add27#map 5:45 to 6:05: hook against BcS; 4 of 4 free, in range 0; no attempt.
5. https://gvg.report/report/50c2ae05-9d23-5a19-a4c6-26b32ecec067#map 24:48 to 25:02: hook against BcS; 4 of 4 free, ratio met (2 v 1); one attempt, a kill.
6. https://gvg.report/report/c9ab854e-c382-5b89-a19a-e36bebaca4ae#map 3:59 to 4:19: Men against HC; 4 of 4 free, ratio not met; no attempt.
7. https://gvg.report/report/81b3dd52-3bfe-509d-ad69-512a13359820#map 1:58 to 2:08: BcS against cope; 5 of 5 free, in range 5, own lower monk 28; no attempt.
8. https://gvg.report/report/49d65e5a-4f98-5fa5-a1e1-c3007fc30a68#map 3:13 to 3:33: RV against EDGE; 3 of 3 free, their lower monk 19; no attempt.
9. https://gvg.report/report/7705f6af-cdaf-58ca-a8e7-aae663f5168d#map 12:03 to 12:23: HH against Men; 4 of 4 free, ratio met; no attempt.
10. https://gvg.report/report/b4aff9c2-4332-552b-a325-cb5bb60f86a7#map 19:59 to 20:19: One against cope; 5 of 5 free, in range 0; one attempt with 2+ together.

**H44, two or more hindered:**
1. https://gvg.report/report/0f3510eb-c197-5156-a470-dbc2fc94da39#map 6:48 to 7:08: MBP against BcS; 2 of 5 free (hex, snare, knockdown), in range 5; no attempt.
2. https://gvg.report/report/f768ce91-9695-59fd-a587-597a8615c3c9#map 6:19 to 6:39: TFS against Crew; 3 of 5 free (knocked down, interrupted); 2 attempts, one with 2+ together.
3. https://gvg.report/report/27d03c34-b283-5a83-a5dd-70a02424523d#map 1:01 to 1:07: Apes against Book; 3 of 5 free (snare, knockdown); no attempt.
4. https://gvg.report/report/25d268c2-df1f-5bdb-a03f-408aa78096c2#map 7:50 to 8:01: Crew against hook; 3 of 5 free (two hexed); a kill.
5. https://gvg.report/report/b8618e3f-eccf-55ed-a38b-a261217584ba#map 13:40 to 14:00: chic against True; 3 of 5 free (Weakened, hex, knockdown); no attempt.
6. https://gvg.report/report/a3bd5b54-4a0b-513b-a061-3e5d1657a445#map 2:43 to 2:51: One against Dz; 3 of 5 free; their lower monk 3; one attempt, a kill.
7. https://gvg.report/report/83991db3-8df8-5d70-a6ee-15aef06f3a8f#map 16:08 to 16:22: Team against Crew; 3 of 5 free (hex, snare); one attempt, a kill.
8. https://gvg.report/report/cc3caf66-432d-5c8e-ab0d-188d9961914d#map 19:13 to 19:33: hdm against Men; 2 of 5 free (five kinds); no attempt.
9. https://gvg.report/report/524ee2e7-d9a8-53fe-aa2f-2529db6eedce#map 16:48 to 16:56: hdm against HC; 2 of 4 free (hex, interrupted); one attempt, a kill.
10. https://gvg.report/report/e17839ee-79f1-5840-acc6-a7e77b60aa1d#map 7:13 to 7:33: Book against Crew; 4 of 6 free (hex, snare); their lower monk 21; no attempt.

**H45, 3+ together (level pool):**
1. https://gvg.report/report/82376d10-f3a6-5981-ab31-cca5c7b984dc#map 10:31: 戦戦戦戦 on True's Stand Mes 2; invoke spike; free and in range 2 (4 of 6 in range hindered); killed.
2. https://gvg.report/report/9c095fe4-15ee-57de-af18-26caadfc0494#map 1:39: push on QenK's 7 Monk; invoke spike; 5 free and in range, setups in place; survived.
3. https://gvg.report/report/53175808-daeb-5e11-a57e-f5b96124d398#map 4:56: hdm on 옷옷옷옷's Paragon; invoke spike; 3 free and in range, an attacker interrupted; survived.
4. https://gvg.report/report/862d6629-38f3-5359-a885-0285354ce534#map 1:11: NwAy on Men's Mesmer; WoC spike; 4 free and in range; survived.
5. https://gvg.report/report/25a90723-16b6-533d-a15d-570d9901c8a7#map 18:01: hook on BcS's Prot; WoC spike; 5; survived.
6. https://gvg.report/report/ae4ab88a-8926-53ba-ae82-03937538dd87#map 4:29: hdm on Men's 8 Monk; WoC spike; 4 big hits together; survived.
7. https://gvg.report/report/dac72124-47c5-543d-a076-dd8afe568f6a#map 14:42: One on TFS's Monk 4 (WoC); paragon spike; 5; killed.
8. https://gvg.report/report/dcb30783-ca14-5691-ada8-b64967833587#map 2:16: Fun on BcS's 8 Monk; invoke spike; 6; survived.
9. https://gvg.report/report/11697e16-9117-530b-a293-e720a802001c#map 1:14: hold on MBP's Stand Mes; paragon spike (pressure kind); 4; survived.
10. https://gvg.report/report/cbf7d54b-9a84-54d2-afd7-6672ae762c25#map 3:25: Team on Book's Mesmer; WoC spike; 4 big hits together; survived.

**H45, one big hit:**
1. https://gvg.report/report/0f3510eb-c197-5156-a470-dbc2fc94da39#map 2:58: MBP on BcS's Ranger; balance; 4 free and in range, 5 on him.
2. https://gvg.report/report/cc3caf66-432d-5c8e-ab0d-188d9961914d#map 2:37: hdm on Men's 7 Monk; balance; pressure, 2 attackers.
3. https://gvg.report/report/cc3caf66-432d-5c8e-ab0d-188d9961914d#map 2:43: the same, 6 s later.
4. https://gvg.report/report/b0bc6175-1d7f-50ad-a9e4-079d885f00a6#map 3:37: Dz on yM's AoB Derv; balance; an attacker interrupted.
5. https://gvg.report/report/9a080f4e-ff97-5cac-a8d7-47610a9a0b2a#map 2:33: Book on True's Mesmer; paragon spike; pressure, 3 attackers.
6. https://gvg.report/report/1729daac-175f-50db-a0ee-ea543f3a22e0#map 15:05: Dz on Crew's Warrior; paragon spike; pressure.
7. https://gvg.report/report/8410d3d9-9054-5a82-aa8c-9087dd6a7306#map 4:39: Free on Crew's Warrior 2; paragon spike; 4 free and in range, setups in place.
8. https://gvg.report/report/5cb6a1d7-e86e-55c5-a7c5-7536d91f58aa#map 6:42: BcS on Apes's Ritualist; balance; one attacker; killed.
9. https://gvg.report/report/b0bc6175-1d7f-50ad-a9e4-079d885f00a6#map 3:54: Dz on yM's 7 Monk; balance; pressure.
10. https://gvg.report/report/19f38ea6-59d3-5264-a5a1-8ae0fea2e640#map 2:17: hook on Book's Mes/A; balance; pressure.

## 7. Cautions and what was not done

- **H44's P1 reverses because hindrance marks a fight in progress.** An interrupt lands on a player who was casting; a knockdown and a snare land on a
  player in reach. Held on range, P1 is flat on attempts. Whether a team *kept free* (its damage dealers protected from Blind and hexes) makes more
  attempts than one that let them be hindered would need the counterfactual of who was targeted. The data hold only who was hit.
- A bow's reach beyond cast range is not read (rangers count within 1,250).
- Energy is gvg.report's estimate (R-1044 figure, C7's rule). Their lower monk is read in 5,344 of 5,458 rows.
- H45's P5 overlaps its result as written; P5b is the clean reading, and it is explained by the build.
- "Removal used" counts only casts with a target; instant removal is not attributed.
- Not built: whether a hex changed what the hexed player cast. Enchantment removal on an attacker (K12) is left out, as Fable ruled.
- Kept to read only: no engine file, no repository file, nothing fitted.
