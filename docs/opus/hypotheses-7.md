# H46, the res as execution (2026-12-05)

_Opus Builder C20's note, filed whole; Fable Analysis 18's read is in `docs/fable/DIRECTION.md`._

For Fable Analysis 18, specification `fa18-spec-h46.md`. Read only, on the 1,007 counted matches of stored batch 18, with main's engine at 9e88c3fa
(the checkout C18 used). Nothing was fitted, nothing ran on GitHub, no engine file changed, no sealed field was read, no report wording.

Ranges are 90%, from drawing whole matches again (200 draws). "No information" means the label was shuffled inside the held cells 200 times. "Held as
test 1" means these were held alike: enemies within cast range of the player resing (0-2, 3-5, 6+); their ready interrupts in reach that can stop
this cast (0, 1, 2, 3+); who lay dead (C18's groups); the fight state in thirds; numbers alive. A figure is a reading of the data, not advice.

Scripts and outputs are in `hypotheses-kit/`:
- `c20_ex.py` → `c20_out/`: C18's pool and cast reading, copied, with H46's fields added (3.7 minutes on six workers);
- `c20_strength.py` → `c20_strength.json`: each guild's strength before each match, rebuilt in time order;
- `c20.py` → `results/c20.txt`: every table below, the checks, ten tries a side with links;
- `c20b.py` → `results/c20b.txt`: an interrupt wasted on a fake against one that caught the re-cast, with ten cases each.

**The pool is C18's, unchanged:** 8,970 deaths in 981 matches, and 7,381 res casts. Every death's casts (start second and outcome) agree with C18's
`c18r_out`: 0 differ.

## Verdicts

| prediction | verdict |
|---|---|
| **P1.** A real res cast with an Aegis on the player resing is interrupted less | **holds**: about 26 points fewer interrupted, with cancelled casts out |
| **P2.** With no Aegis, a real cast after fakes is interrupted less | **His prediction: not shown.** Named on the opposite statement (Fable Analysis 18's ruling), "a real cast after fakes is interrupted more" **holds**: +8 points, and the inside-one-match check has the same sign (60% of split pairs). Their ready interrupts at the real cast do not change. **But** where the fake used up the interrupter's last interrupt that could stop the cast, the next real cast was interrupted 32% against 74% (too few: 62 and 38). See section 9. |
| **P3.** A team that waits for the Aegis gets the res more often | **holds**: +9.6 points resed before the base res, 5 s less down, and the player resing dies less |
| **P4.** P3 holds when losing; the Aegis on a res is not explained by the fight | **too few** inside the losing third (62 tries waited). There the gain is +11 points, its range above 0. The share that waited is the same winning and even (17%) and about half when losing (9%). |
| **P5.** Stronger guilds wait for the Aegis more often | **holds**: 22% of tries in the strongest third against 9% in the weakest; held, +12 points |

## 0. How the record tells a cancel (asked first)

The record (`Forensics.casts`) reads a cast's end from the raw events:
- start `cs`;
- finished `cf`;
- stopped `cx`;
- interrupted `ir`.

A stop with an interrupt record on it (who stopped it, with what) is **interrupted**. A stop with none is **cancelled**: the caster's own.

| what broke the cast | how the record shows it | count in the pool |
|---|---|---|
| an interrupt skill | `ir` with the interrupter named | 1,848 |
| a knockdown on the caster | **recorded as an interrupt**: all 178 knocked-down casts have an interrupt record with the knocker named. None reads as cancelled. | 178 |
| the caster killed | 36 read as cancelled, 6 as interrupted, 3 finished first. The 36 are kept apart as "broken by death" and count as real casts, as the specification says. | 45 |
| the caster moved | **Cannot be told apart from a cancel.** In Guild Wars, moving stops a cast, and nothing moves a player against his will except a knockdown. A move is the caster's own act, like pressing escape, so it stays in "cancelled". | — |

One more kind was found and kept apart. A cast stopped within 1 s of the dead player standing up is **"stopped, he was up"**: 417 casts. Another
team-mate's res finished first, or the base res came. It is neither a fake nor giving up.

So the 7,381 casts read as:

| kind | casts |
|---|---|
| finished | 3,394 |
| interrupted (knockdowns included) | 2,026 |
| broken by death | 36 |
| fake (cancelled, another res cast on him within 10 s) | 1,077 |
| gave up (cancelled, none after) | 431 |
| stopped, he was up | 417 |

**Real casts** (finished, interrupted, broken by death): 5,456.

## 1. Count first

**Tries by the fakes before the first real cast:**

| fakes before the first real cast | tries (matches) |
|---|---|
| 0 | 3,622 (887) |
| 1 | 330 (248) |
| 2 | 81 (70) |
| 3 or more | 50 (44) |
| res casts, none of them real | 141 (130) |
| no res cast at all | 4,746 (878) |

**Real casts by the Aegis on the player resing:**
- at any moment of the cast: 659 (369 matches);
- up at the cast's start: 266;
- none: 4,797 (896 matches).

**An Aegis that ended before the cast did:** 102 of the 659. Among the 573 casts that finished with an Aegis on at some moment, 58 lost it
before the finish.

**The Aegis is longer than its text.** The recorded effect on the player resing is mostly 4 s: 743 of 1,051 effects. 190 are 3 s and 89 are 6 s.
The skill text says 1 to 3 s, and the res skills take 3 to 5 s (Death Pact Signet 4, Flesh of My Flesh 4, Resurrection Signet 3, Resurrect 5). I
have not looked into why the record is longer.

**Real casts by waiting**, with the try counted by its first real cast:

| label | real casts (matches) | tries (matches) |
|---|---|---|
| waited | 514 (319) | 344 (241) |
| did not wait | 2,619 (709) | 2,029 (699) |
| could not: Aegis 5 to 15 s from recharge | 500 (302) | 364 (268) |
| could not: Aegis over 15 s from recharge | 735 (374) | 522 (342) |
| could not: the carrier is the one dead | 427 (204) | 296 (204) |
| could not: carrier dead (another player) | 69 (55) | 51 (45) |
| could not: the carrier is the one resing (Aegis cannot target its caster) | 9 (7) | 7 (5) |
| no carrier on the team | 583 (177) | 470 (177) |

- **Half of "waited" is a fast throw, not a wait.** Of the 344 tries that waited, the Aegis was already up at the cast's start in 175. In 169 it
  landed in the cast's first second. The specification's definition takes in both.
- **"Did not wait" mostly had the prot free.** In 1,401 of the 2,029 tries the carrier stood within cast range of the player resing, with Aegis
  ready or within 5 s of it. In 628 he was further away. Both were resed 83% of the time.

**Their interrupt at a fake: readable.** The record holds the other team's targeted casts. An interrupt skill thrown at the player resing during a
fake, or within 1 s after it, is seen at 130 of 1,077 fakes (12%), in 114 tries in 90 matches. Every one of those interrupt casts finished.
- The skills: Complicate 84, Cry of Frustration 15, Power Spike 15, Psychic Instability 8, others 8.
- **gvg.report's own interrupt attempts (extras, R-639) agree.** They hold an attempt on him in that window at 127 of the fakes. Their read of the
  miss is "cancel" (the target stopped casting) in 101.
- Instant interrupt uses with no recorded target in that window: 0.
- **Check:** of 2,026 interrupted real casts, 1,741 show their interrupt cast at him in the window. All 2,026 have an interrupt record naming who
  stopped them.

**Every side has 100 or more, except one.** The losing third of P4 holds 62 tries that waited.

## 2. P1: interrupted among real casts, Aegis on the player resing against none

**Aegis up at the cast's start (C18's rule), against no Aegis at any moment:**
- raw: interrupted 21.4% [266] against 40.5% [4,797];
- finished 78.6% against 58.8%.

| held alike | interrupted, Aegis less none (points) | casts used | no information |
|---|---|---|---|
| nothing | -19.1 (-23.9 to -14.4) | 266 against 4,797 | ±5 |
| enemies near, ready interrupts | -25.5 (-30.0 to -20.6) | 266 | ±5 |
| + who lay dead | -25.6 (-30.8 to -21.0) | 266 | ±5 |
| **all of test 1** | **-25.9 (-31.0 to -20.2)** | 262, 903 matches | ±5.5 |
| all of test 1, ready interrupts counted as C18 did (any kind) | -26.9 (-32.6 to -21.4) | 263 | ±5.7 |

**Aegis at any moment of the cast:** -32.7 (-35.6 to -29.1) [651 of 659], with test 1 held. This reading favours the Aegis: a cast interrupted
early has less time for an Aegis to land on it. The start reading is the clean one.

**The Aegis helps exactly when they have an interrupt ready.** Interrupted, Aegis at the start against none, by their ready interrupts in reach:

| their ready interrupts in reach | Aegis at the start | no Aegis |
|---|---|---|
| 0 | 14.8% [61] | 15.2% [1,792] |
| 1 | 21.6% [139] | 51.4% [2,013] |
| 2 | 26.8% [56] | 63.6% [854] |
| 3 or more | 30.0% [10] | 65.9% [138] |

**By who lay dead:**
- any other player: 20.7% against 39.9%;
- the other backline monk: 24.6% against 42.3%;
- the Aegis monk: 1 cast with an Aegis, against 427 without.

**Inside one match** (the same team's real casts, 10 minutes or less apart): where only one of the pair was interrupted, it was the one with the
Aegis in 21.1% of 559 split pairs.

**Verdict: holds.** With cancelled casts out, the gap is still about 26 points, so C18's 27 points were not fakes. His sentence "aegis just means
your res will get interrupted less" is what the data show.

## 3. P2: real casts with no Aegis, by the fakes before them

**First real cast of the try:**

| fakes before | real casts (matches) | interrupted | finished | their ready interrupts in reach at the real cast | the same at the try's first cast |
|---|---|---|---|---|---|
| 0 | 3,272 (872) | 36.6% | 62.8% | 0.81 | 0.81 |
| 1 | 256 (203) | 45.3% | 53.1% | 0.86 | 0.93 |
| 2 or more | 105 (82) | 56.2% | 43.8% | 0.83 | 0.94 |

**Held as test 1, interrupted, fakes before less none:**

| fakes before | points | used | no information |
|---|---|---|---|
| 1 | +5.1 (+0.6 to +10.2) | 245 | ±5 |
| 2 or more | +14.9 (+5.7 to +23.0) | 100 | ±7 |
| 1 or more | +7.9 (+3.7 to +13.2) | 345 | ±4 |
| 1 or more, their ready interrupts not held | +9.0 (+4.5 to +13.3) | 355 | ±5 |

Every real cast, counting the fakes since the last real cast: the same (+5.1, +14.4, +7.7).

**The fake's job, seen directly: it barely moves their ready interrupts.**
- Held: their ready interrupts in reach at the real cast, fakes less none: -0.0 (-0.1 to +0.1).
- The same try, from the first fake to the first real cast (362 tries): 0.93 → 0.85 ready interrupts in reach. Fewer in 55 tries, more in 27, the
  same in 280.

**Why: most fakes draw nothing, and some re-casts come too soon** (`results/c20b.txt`):
- 947 of the 1,077 fakes drew no interrupt skill at all.
- **109 drew one that was wasted.** It ended 0.1 to 0.3 s after the cancel with nothing to stop. This is the fake working as he describes.
- **21 drew one that caught the re-cast.** The same player's same skill stopped the next res cast, begun 0.2 to 0.6 s after the cancel (median
  0.4 s). In those, the next cast was interrupted 20 times out of 21.
- The next res cast after the fake:

| the fake | fakes | next cast finished | next cast interrupted | cancelled again |
|---|---|---|---|---|
| drew no interrupt | 947 | 31.5% | 21.8% | 46.8% |
| drew one, wasted | 109 | 29.4% | 29.4% | 41.3% |
| drew one, it caught the re-cast | 21 | 0.0% | 95.2% | 4.8% |

- **The next cast comes very fast.** Median 0.7 s after the fake (quartiles 0.4 to 1.4 s). The longer the gap, the more often the next cast
  finished: 27% at under 0.5 s, 42% at 2 to 5 s, 54% at 5 to 10 s.
- A real cast after a fake that drew an interrupt skill was interrupted 64.5% [93]; after fakes that drew none, 46.2% [392].

**Verdict: no difference in the direction he predicted.**
- The measured difference runs the other way: after fakes the real cast is interrupted more.
- The fakes do not lower their ready interrupts at the real cast.
- **What was held:** enemies near, their ready interrupts, who lay dead, the fight state and numbers.
- **What was not held:**
  - how many interrupt skills each interrupter carries (a mesmer counts once however many he has);
  - whom their interrupters were watching;
  - Complicate's disable on the next res skill.

  So a team that fakes is likely one already under a mesmer's eye. I do not say what holding those would show.

## 4. P3: per try with a living carrier, waited against did not wait

The label is the try's first real cast.

**All tries:** waited 344 (241 matches), did not wait 2,029 (699 matches).

| outcome | raw: waited / did not wait | held as test 1 with the base res band (20-60 s, over 60 s) | no information |
|---|---|---|---|
| resed before the base res | 89.5% / 82.8% | **+9.6 points (+6.0 to +13.1)** | ±4 |
| seconds down | 21.4 / 26.6 | **-5.2 s (-8.3 to -2.3)** | ±2.7 |
| a player resing died in the try | 4.4% / 8.7% | **-4.4 points (-7.3 to -2.1)** | ±3 |
| a second own death within 60 s | 48.8% / 56.8% | -4.0 points (-9.8 to +0.6) | ±4.8 |

**By the seconds to the base res:**

| seconds to the base res | tries waited | resed | seconds down | player resing died | second own death in 60 s |
|---|---|---|---|---|---|
| 20 to 60 | 102 | +12.9 (+1.6 to +21.4) | -1.4 (-5.2 to +2.8) | -2.2 (-8.2 to +3.4) | +4.4 (-5.6 to +14.7) |
| over 60 | 242 | +8.3 (+5.1 to +12.2) | -6.7 (-10.1 to -3.0) | -5.3 (-8.2 to -2.8) | -7.3 (-13.4 to -1.0) |

**Beside: the label read as "any real cast of the try waited"** (461 tries):
- resed +11.0 (+7.6 to +15.2);
- seconds down -2.0 (-5.1 to +0.8);
- player resing died -4.7 (-7.5 to -2.6);
- a second own death -10.7 (-15.0 to -5.6).

**Inside one match** (the same team, a try that waited and one that did not, 10 minutes or less apart; 563 pairs in 190 team-matches): where only
one was resed, it was the one that waited in 62.8% of 164 split pairs.

**Raw, resed before the base res by each label:**
- waited 89.5%;
- no carrier on the team 86.2%;
- did not wait 82.8%;
- could not, carrier is the one dead 81.8%;
- could not, Aegis over 15 s away 81.4%;
- could not, 5 to 15 s away 78.6%;
- could not, carrier dead 72.5%.

**Verdict: holds.** Waiting for the Aegis gets the res about 10 points more often. The dead player is down about 5 s less, so waiting does not cost
time overall. The player resing dies about half as often.

## 5. P4: the losing fight

**Inside the losing third of the fight state** (at the first real cast): waited 62 (58 matches), did not wait 622.

| outcome | raw | held as P3 | no information |
|---|---|---|---|
| resed | 83.9% / 80.1% | +11.4 (+1.4 to +20.0) | ±10 |
| seconds down | 29.1 / 27.5 | -0.9 (-10.0 to +8.7) | ±8 |
| a player resing died | 9.7% / 13.8% | -7.2 (-15.4 to +1.2) | ±8.6 |
| a second own death in 60 s | 74.2% / 75.6% | +0.8 (-10.8 to +10.7) | ±10 |

The winning third, for comparison (146 waited): resed +6.1 (+1.2 to +12.1); a second own death -10.0 (-18.1 to -2.8).

**The share that waited, by the fight state:**

| fight state third | waited | did not wait | share waited (of waited + did not wait) | could not | share waited of every try with a carrier |
|---|---|---|---|---|---|
| winning | 146 | 720 | 16.9% (14.4 to 19.0) | 389 | 11.6% |
| even | 136 | 682 | 16.6% (14.5 to 19.2) | 395 | 11.2% |
| losing | 62 | 622 | 9.1% (7.2 to 10.8) | 456 | 5.4% |

**Losing, the prot is more often the dead one.** Of tries with a carrier on the team:
- the carrier was the dead player in 11.6% losing, against 5.9% winning;
- the carrier was dead (another player) in 3.3%, against 0.3%;
- Aegis away on recharge: 25% in every third.

**Verdict: too few** (62 tries waited inside the losing third). The gain from waiting is still there when losing, +11 points with its range above 0,
so that half of "what would count as wrong" is not met. But the share that waited falls by about half from the even third to the losing one. His
word holds in part:
- a team that is losing and waits still gets the gain;
- teams that are losing wait about half as often as teams that are not;
- part of that is their prot being the one dead.

## 6. P5: stronger guilds wait more

Strength is the guild's own fitted rating from every result before the match (`strength.fit`, rebuilt in time order; never today's Elo table),
with gvg.report's Elo rebuilt match by match beside it. Tries rated: 2,362 of 2,373.

| strength third (fitted) | tries (matches) | share waited | resed, waited | resed, did not wait |
|---|---|---|---|---|
| weakest | 782 (290) | 8.8% (6.9 to 11.1) | 94.2% | 82.3% |
| middle | 795 (282) | 12.8% (10.9 to 15.3) | 86.3% | 82.0% |
| strongest | 785 (296) | 21.8% (19.0 to 24.8) | 89.5% | 84.4% |

- Held (fight state, who lay dead, their ready interrupts): strongest less weakest **+12.1 points (+8.0 to +15.8)**. No information ±3.5.
- Elo instead: 10.4%, 12.1%, 21.1%; held +10.0 (+5.8 to +13.5).

**Verdict: holds.** The strongest guilds wait for the Aegis about two and a half times as often as the weakest.

## 7. R-1045's results in the 60 s from the death (both teams), waited against did not wait

2,373 tries, every one with its 60 s inside the match. Held as test 3.

| result in 60 s | waited | did not wait | held difference | no information |
|---|---|---|---|---|
| kills | 0.29 | 0.30 | -0.02 (-0.10 to +0.06) | ±0.08 |
| **own deaths** | 1.99 | 2.39 | **-0.29 (-0.45 to -0.15)** | ±0.19 |
| our flags in | 0.18 | 0.18 | +0.00 | ±0.04 |
| their flags in | 0.27 | 0.25 | +0.02 (-0.03 to +0.07) | ±0.05 |
| our boosts | 0.09 | 0.07 | +0.02 | ±0.03 |
| their boosts | 0.15 | 0.18 | -0.03 (-0.07 to +0.02) | ±0.04 |
| their pit NPCs | 0.11 | 0.08 | +0.01 | ±0.04 |
| their NPCs | 0.14 | 0.12 | -0.00 | ±0.05 |
| our pit NPCs lost | 0.27 | 0.36 | -0.04 (-0.10 to +0.03) | ±0.06 |
| **our NPCs lost** | 0.34 | 0.49 | **-0.08 (-0.16 to -0.00)** | ±0.07 |
| Lord, either side | 0 | 0 | — | — |
| death penalty on them | 3.9 | 4.2 | -0.5 (-1.4 to +0.6) | ±1.1 |
| **death penalty on us** | 26.5 | 31.7 | **-4.1 (-6.1 to -2.4)** | ±1.8 |

Own deaths here count the first death too, which is why they start near 2. Waiting costs nothing on kills or flags, and saves about 0.3 own deaths
and 4 points of death penalty in the minute.

## 8. Checks

- **R-707:** 20 fakes and 20 real casts at random against the raw cast events. All 40 agree. Every fake's raw events show `cs` then `cx` with no
  `ir`, and the next res cast 0.2 to 4.3 s later. Listed in `results/c20.txt` with links.
- **No information** is given beside every held figure above.
- **Bow interrupts from beyond cast range** (CAST_R = 1,250): of 2,028 interrupts that landed on real res casts, 16 (0.8%) came from beyond it.
  10 were Complicate and 1 Distracting Shot; only 1 came from beyond 1.25 times cast range. "In reach" misses almost nothing here.
- **Ten tries a side** with link and the time of the death are in `results/c20.txt`, section 8. In each waited try the Aegis is seen on the player
  resing at the cast's start or within its first second. In each did-not-wait try a living carrier had Aegis ready or within 5 s of it.

**Where selection limits it.**
- The Aegis is the prot's act, so "waited" also stands for a prot who is free and watching. That half of "waited" is a fast throw in the cast's
  first second shows this.
- Held: enemies near, their ready interrupts, who lay dead, the fight state, numbers alive, the base res band.
- Not held:
  - where the prot stood (in range or not; raw resed is the same either way);
  - what else he was casting;
  - how many interrupt skills each enemy carries.
- **P5 is a count of choices:** stronger guilds may also simply have prots who are free more often.

## For Fable Analysis 18

- **P1, P3 and P5 hold.** The Aegis on the player resing cuts the interrupted share by about 26 points. A team that waits for it is resed about
  10 points more often, down 5 s less, and loses about 0.3 fewer players in the minute. Strong guilds wait more.
- **P2 goes against his account as measured.**
  - A real cast after fakes is interrupted more, not less.
  - The fakes do not lower their ready interrupts.
  - Only 12% of fakes draw an interrupt skill. Of those, 1 in 6 is caught on a re-cast begun under 0.6 s after the cancel.
  - Named on the opposite statement, as Fable Analysis 18 ruled (section 9.1).
- **P4 is too few inside the losing third**, though the gain is there. The share that waited halves when losing.
- Both questions were answered by Fable Analysis 18. The re-cut is section 9.

## 9. Re-cut (Fable Analysis 18's answers and fixes)

Script `c20c.py` → `results/c20c.txt`, with `c20w_ex.py` → `c20w_out.json` (the 109 wasted interrupts looked at one by one). Same pool, same holding.
"Too few" marks any side under 100; it is still shown.

### 9.1 P2's name, and the check inside one match

- **Inside one match:** the same team's first real casts with no Aegis, one with a fake before it and one with none, 10 minutes or less apart. 793
  pairs in 217 team-matches. Where only one was interrupted, it was the one after a fake in **225 of 373 split pairs (60.3%)**. No information is
  50%.
- Beside it, every real cast with no Aegis: 56.7% of 907 split pairs.
- **The verdict, on Fable Analysis 18's rule:** "a real cast after fakes is interrupted more" **holds**, since the check has the same sign as the
  held +7.9. His own prediction (interrupted less): **not shown**.

### 9.2 P2 by the gap since the last fake

A re-cast a fraction of a second after the cancel is not the fake he describes, so the real cast is split by the seconds from the last fake's cancel.

First real cast of the try, no Aegis:

| gap since the last fake | real casts (matches) | interrupted | finished | held as test 1, interrupted less no fake | finished less no fake | no information |
|---|---|---|---|---|---|---|
| no fake | 3,272 (872) | 36.6% | 62.8% | | | |
| under 1 s | 224 (168) | 50.9% | 48.2% | +7.1 (+0.8 to +14.1) | -7.0 (-13.2 to -0.9) | ±5.4 |
| 1 to 3 s | 94 (81), too few | 46.8% | 52.1% | +9.3 (+2.7 to +17.4) | -10.2 (-17.1 to -3.7) | ±7 |
| over 3 s | 43 (42), too few | 39.5% | 58.1% | +9.0 (-2.5 to +20.2) | -10.8 (-22.9 to +1.9) | ±12 |

Every real cast, with the last fake since the last real cast:
- under 1 s: +8.2 (+3.0 to +13.3) [291];
- 1 to 3 s: +6.1 (-0.3 to +12.3) [136];
- over 3 s: +8.8 (-2.7 to +18.8) [58, too few].

**Only where they had one or more ready interrupts in reach at the try's first cast** (with none there is nothing to waste):

| gap since the last fake | first real casts | interrupted (no fake 53.0%, 1,939) | held, interrupted less no fake | every real cast: held |
|---|---|---|---|---|
| under 1 s | 168 | 59.5% | +7.4 (-1.8 to +13.9) | +8.0 (+2.9 to +13.3) [227] |
| 1 to 3 s | 61, too few | 59.0% | +13.6 (+2.9 to +25.4) | +8.7 (+0.3 to +17.0) [98, too few] |
| over 3 s | 22, too few | 50.0% | +13.0 (-10.7 to +29.7) | +7.8 (-10.0 to +23.0) [35, too few] |

**The sign does not change with the gap.** A real cast after a fake is interrupted more at every gap, though over 1 s every side is too few.

### 9.3 The 109 interrupts wasted on a fake, one by one

These are fakes where an interrupt skill of theirs, thrown at the player resing, ended with nothing to stop. 100 have a real cast after them in the
try; 9 have none.

For each, the interrupter's interrupt skills were looked up at the next real cast: ready, or the seconds to their recharge. "Another interrupt
ready" counts only a skill that can stop that cast: Power Spike and Power Leak stop spells only, and Death Pact Signet, Resurrection Signet and
Signet of Return are signets. Counted with any kind, it would be 69 of 100.

| the interrupter at the next real cast | real casts | interrupted | finished | stopped by that same interrupter |
|---|---|---|---|---|
| **had no other interrupt ready that could stop it** | 62, too few | **32.3%** | **66.1%** | 3 |
| had another one ready | 38, too few | 73.7% | 26.3% | 26 |

- **For comparison**, first real casts with no fake, where they had a ready interrupt at the try's first cast: interrupted 53.0%, finished 46.5%.
- **By the gap to the next real cast:** under 1 s, 40 casts (12 with another ready); 1 to 3 s, 38 (18); over 3 s, 22 (8). Where another was
  ready, about 75% were interrupted at every gap. All too few.
- The interrupter was alive and within cast range at the next real cast in 96 of 100.
- All 109 are listed in `results/c20c.txt`: link, the fake's time, the skill wasted, the next real cast, and each of the interrupter's interrupt
  skills (ready, or seconds to recharge).

**This is his fake as he describes it, seen directly**, though too few to settle. When the fake costs the interrupter his last interrupt that can
stop the res, the res finishes about two times in three. When he still holds one, it is stopped three times in four.

Most fakes do neither:
- 947 of 1,077 draw no interrupt at all;
- the interrupter usually carries a second interrupt (Complicate with Power Spike, Cry of Frustration, Psychic Instability).

So the average real cast after a fake comes out worse.

### 9.4 P2 by the resing guild's strength (fitted rating rebuilt in time order)

| strength third | first real casts after a fake | interrupted, after a fake | interrupted, no fake | held, fakes less none | no information |
|---|---|---|---|---|---|
| weakest | 88, too few | 53.4% | 32.7% | +8.6 (-1.6 to +18.4) | ±10 |
| middle | 94, too few | 51.1% | 39.3% | +7.4 (-1.7 to +19.0) | ±10 |
| strongest | 179 | 44.7% | 38.1% | +5.0 (-1.8 to +11.7) | ±6.5 |

- The strongest guilds fake twice as often: 15.1% of their first real casts follow a fake, against 7.4% and 7.7%.
- Their real cast after a fake costs the least, +5.0, with a range that crosses 0.

### 9.5 "Waited" split: (a) Aegis already up at the start; (b) Aegis landed in the cast's first second

Each is set against "did not wait" (2,029 tries). Held as test 1 with the base res band.

| outcome | (a) up at the start, 175 tries (136 matches) | (b) landed in the first second, 169 tries (141 matches) |
|---|---|---|
| resed before the base res | +8.0 (+3.2 to +13.0); raw 87.4% / 82.8% | +11.3 (+6.6 to +16.4); raw 91.7% / 82.8% |
| seconds down | -2.1 (-6.4 to +1.2) | -8.4 (-12.6 to -3.1) |
| a player resing died in the try | -3.2 (-7.0 to +0.2) | -5.7 (-9.2 to -2.3) |
| a second own death within 60 s | -4.9 (-11.8 to +2.3) | -3.1 (-10.1 to +2.9) |

No information is about ±5 on the resed row and ±4 on the seconds row. Both sides are over 100 here (166 used each).

- **(a), the wait he describes: holds**, +8 points resed. It costs about 2 s of waiting against the faster resses of (b).
- **(b), a prot reacting**, gives the res as well and sooner.

**By the fight state third** (shares of (a) + (b) + did not wait):

| fight state third | (a) | (b) | did not wait | share (a) | share (b) |
|---|---|---|---|---|---|
| winning | 76, too few | 70, too few | 720 | 8.8% (7.0 to 10.5) | 8.1% (6.5 to 9.9) |
| even | 69, too few | 67, too few | 682 | 8.4% (6.9 to 10.1) | 8.2% (6.5 to 9.9) |
| losing | 30, too few | 32, too few | 622 | 4.4% (3.1 to 5.6) | 4.7% (3.4 to 6.0) |

Both halve in the losing third, alike. (a) the wait falls when losing just as (b) the reaction does.

**By the guild's strength third:**

| strength third | (a) | (b) | did not wait | share (a) | share (b) |
|---|---|---|---|---|---|
| weakest | 30, too few | 39, too few | 713 | 3.8% (2.7 to 5.1) | 5.0% (3.5 to 6.3) |
| middle | 60, too few | 42, too few | 693 | 7.5% (5.8 to 9.2) | 5.3% (4.0 to 6.6) |
| strongest | 84, too few | 87, too few | 614 | 10.7% (8.4 to 12.9) | 11.1% (9.3 to 12.8) |

The wait itself (a) rises steadily with strength: 3.8%, 7.5%, 10.7%. The reaction (b) jumps only in the strongest third.

### 9.6 The Aegis's recorded length

The skill's prog gives 3 s at Protection Prayers 12 to 18 and 4 s only at 19 to 21. The recorded lengths are exact whole seconds:
- 3.0 s: 171;
- 4.0 s: 677;
- 6.0 s: 89;
- 3.6 s, what 20% on 3 s gives: once.

So the 20% enchantment mod fits the 4 s only if the game rounds an enchantment's length to whole seconds. Neither the mod nor the prog gives 6 s
(twice 3 s); I do not know its cause.
