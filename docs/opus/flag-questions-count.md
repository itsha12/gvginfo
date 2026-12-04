# Flag questions A to G, counted against the matches (Opus builder, 4 December 2026)

Part 3 of `docs/fable/price-answers-read-4.md`: before Denning rules on Fable Analysis 3's seven flag questions, check
them against real matches. This is read only. No engine change was made, nothing was run on GitHub, and no file was added
to `tools/replay_analysis/`. The scripts are scratch files outside the repository.

**What was read.** Read-4 in full; his messages of 4 December (paraphrased here, never quoted: they are not for the
repository); `docs/ENGINE_NOTES.md` sections 15 to 19 and 22; the code that asks the flag questions (`moments.py`:
`triggers`, `run_starts`, `flag_lives`, `flag_backs`, `held_at`, `boost_worth`; `jobs.py`: `opening`, `flag_plays`,
`boost_plays`; `cases.py`: `cases`, `read_cases`, `card`); the rulings R-434, R-553, R-576, R-611, R-619 and R-1014 to
R-1024; the cards written today (`data/model/flag_cards.json`); and Fable Analysis 4's cold read of A to G (kept locally,
not in the repository).

**What the figures are from.**
- **The matches:** the 1,007 counted matches of batch 18's full run (1,010 less the three kept as tests only, R-866).
  All 1,007 are in `common.replay_ids()` today, and all 1,007 were read; none failed.
- **Questions B to G, and the runs, caps, flags and deaths:** each match read through main's engine as it stands
  (c9c4c78e: `GameState`, `Moments`), with the engine's own readings. R-1014's three tests are applied as the choice check
  applied them (the 839 of 1,025).
- **What the cards answered:** batch 18's stored plays file, the plays the cards are written from.
- **Count 6:** the choice check's cases (batch 18).

**What was not read** (Fable's second rule): no replay was watched. The ten matches in count 7 are listed from the data
and are for Denning to read against the game. `cases.py`'s like spots and verdicts were not run. The engine of batch 18's
plays file and main's engine today are not quite the same code, so B as counted from main (8,652) and B as told on the
cards (5,105 plays) are counted differently; both are given, each named. The ranges are 90%, from drawing whole matches
again 1,000 times. Fewer than 30 matches is "too few".

## In short

1. **One flag situation from his words cannot be seen at all, and one conflicts with a ruling.**
   - **A runner killed on his way to his flag, before he picks it up, is invisible.** The engine's run record starts at a
     pickup at the flag spawn, so a runner who dies first is no run, and no question and no failure is recorded. His own
     example (the team decides to run, the runner dies, it decides to run again) is caught by F only when the runner dies
     carrying. How often a runner dies before the pickup cannot be counted with the existing readings: the count is
     unknown, not small.
   - **A team held in its own base.** R-434 says a team held in cannot run and makes no flag decision. His words of
     today describe exactly such a team choosing, as a gamble, to sit in its pit and leave the flag while its split tries
     to win. In the data, 43% of question G (516 of 1,210) falls to a team held in, and such teams still set off 404 runs
     (0.40 a match). Before G is built, he has to say whether that is a decision.
2. **Fable's three expectations, measured:**
   - **"Most stretches of a minute or more hold two or more questions"**: true of under half when the questions are
     counted for one team: 49% (48 to 50). It rises with length: 43% of stretches of 1 to 3 minutes, 60% of 3 to 5, and
     74% of 5 or more. Counting both teams' questions together, more stretches hold two or more.
   - **"F happens about once a match"**: it happens more, 1.90 a match (1.81 to 1.99): 1.68 on flags the engine counts
     as runs.
   - **"G with nobody on the flag is rarer than the 30 s question made it look"**: not rarer. G with nobody on the flag
     falls 1,210 times (1.20 a match), against 1,085 "sent nobody" at the 30 s question. But 516 of the 1,210 fall to a
     team held in its base, and in 395 the boost would give the boosting team nothing.
3. **The questions come in pairs.** 41% of all questions after the opening (8,289 of 20,205) fall within 20 s of another
   question to the same team: their runner sets off as our flag goes in, and one runner answers both. 20 s is the
   engine's own rule for "one moment" (MERGE_S). Merged by that rule there are 15.7 decisions a match, not 20.1. Read-4
   does not say what happens when two questions fall together; it has to.
4. **A to G leave almost no run unexplained, and the engine's cards today leave most.** Of the 8,735 runs after the
   opening, 158 (2%) have no question to their team in the 180 s before them. Today 33% of runs are told as a team's
   answer on a flag card, and 53% are on a card at all, as the answer or as the run a card answers. Fable Analysis 4
   found the same gap: 45% of runs on no card. Most of what A to G add is C at caps where the other team's flag is not on
   its way (5,035 of 7,015 caps carry no card) and F, which is not asked today.
5. **Count 6, finding 6.** Teams with no runner 15 s after their own cap win less than the price says: -3.5 (-5.8 to
   -1.4). That holds whether or not somebody set off in the next 60 s: -3.1 if so, -4.1 if not. The gap is smallest, and
   not clear, where the team made a kill in the next minute: -1.7 (-5.6 to +2.0), against -4.2 without a kill. The ranges
   overlap, so no difference between the groups is shown.

## 1. What exists today, question by question

| | The question (read-4) | Asked today? By which reading | How its answer is read |
|---|---|---|---|
| A | The match opens | **Yes, all of it.** `jobs.opening` / `cases.py opening`, the seven decisions of R-611 | Per team: who went where from the gates, whether a flag was brought up and on whom, cap or hold, hand-off, a player sent back before anyone capped, a split in the first 3:00, and what was done with the flag when the other team brought none. Results at 5:00 and 8:00 |
| B | A player of theirs sets off for a flag | **Yes.** `Moments.triggers` (`enemy_run`, at `_went_to_run`, R-461) → `jobs.flag_plays` → the cards (`cases.py card`) | Read at 15 s and 30 s after their runner set off (R-543): a runner out, a double run, or none yet. The card tells our runner's set-off in seconds, or "sends nobody in the next three minutes", and what followed 180 s on. Shadow of Haste runs (R-456), the opening and "our flag already in hand" are set aside |
| C | Our flag goes in | **Partly.** Only where their flag is still on its way (`clock.from_cap`, R-546): "Run again, or not?". 1,980 of 7,015 caps after the opening | The same reads, counted from our cap. A runner who went back before our flag was in is told as "sent before its own flag was in" (R-485) |
| D | Their flag goes in, no question asked about that flag | **No.** A flag only brought up with the team is no moment for either side (R-505, `not_run`) | — |
| E | Our flag in hand, in position at the stand, and they hold the stand | **Not as a question.** "Our flag already in hand" is read only when their runner sets off (625 plays), and then the cards set it aside. The flag in hand of R-553 is held for its own cards (R-554, not built) | — |
| F | Our run fails | **No.** The return is recorded (`flag_backs`, R-481); nothing is asked | — |
| G | The last second a run can still stop their boost, nobody on the flag | **No.** In its place, "their boost is 30 s away" (`boost_plays`), which R-1018 found too late | At 30 s: run, or concede (job "Deny their boost" or "Concede the boost for kills") |

One card or play of each kind that exists:
- **B** (Team v HC, 2:55, https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map): "HC's Mes/A sets off for
  a flag (single run). Team holds the stand, boost in 86 s." The answer: "Team sends its Monk 5 (WoC) 47 s later." What
  followed, 180 s on: HC's flag in at 3:35, Team's at 4:34, Team's chance 39% to 35%.
- **C** (the same match, 4:34): "Team's flag goes in while HC's Mes/A is still on his way with theirs (he set off at
  4:12). Run again, or not?" The answer: "Team sends its Monk 5 (WoC) 18 s later."
- **A** (the same match): "The opening. Team: 8 to the stand; no flag brought up; Monk 5 (WoC) goes back for its first at
  0:03, capped at 2:20. HC: 8 to the stand; no flag brought up; Mes/A goes back for its first at 0:07, returned at 2:16
  without a cap. Nobody caps for the first 2:20. Team caps first at 2:20; HC caps over it at 3:35." Job: get the first
  flag in.
- **The 30 s question** (One v DMG, 15:38, https://gvg.report/report/00331085-84e0-5a8b-ac23-4077dac58c02#map):
  "DMG's boost is 30 s away; One: no runner; the rest fall back into the base." Job: concede the boost for kills; test:
  more of theirs die than of ours.
- **A flag already in hand** (the same match, 0:43): "DMG has a flag already in hand (Ritualist) ..." Job: cap just
  before their boost, or keep the flag for their cap. The plays exist, but the cards do not use them.

**The two checks Fable could not make:**
- **Does the opening tell each of its choices?** Yes. On batch 18's 2,006 openings (`data/model/opening_cases.json`):
  from the gates, all eight to the stand 954, a split 537, a player back at the spawn for the next flag 184, other 331. A
  first flag brought up in 86%, none in 285. Cap or hold, told for 860 openings (26% hold). Hand-off, told (27%). A
  player sent back before anyone capped (11%). No flag against us (73 cap inside 15 s, 16 hold 15 s or more, 26 never
  cap). Bringing the flag up or leaving it back, leaving a player back, and capping first are all told.
- **Is the main team's play read while a runner is out?** Partly. Every flag moment carries the team's call as "N
  runners; the rest ...". On batch 18's moments with a runner out, the rest: stay at the stand 6,472, fall back into the
  base 2,036, fall to the footmen 1,130, stay on the enemy's side 1,068, push in 1,011, retreat to the pit 829, and less
  often others. A main fight down a player because of a runner is a numbers play of its own ("from a runner away", 646
  plays, e.g. "One up on numbers in the main fight (8 v 7, the flag stand), from a runner away", job "turn the extra
  player into a kill before the numbers are level"). The flag play gives the team that stays a job ("kill with the extra
  player while their runner is away") and gives the deaths at the main fight beside it. **Not read:** an extra player
  sent to help a run, unless he becomes a hand-off or a double run (F11); and the backline falling back once the runner
  is capping alone (F12), which shows only as the rest's movement.

## 2. The counts

### Count 1: how often each question happens (1,007 matches, both teams together)

| | Question | Times | Matches | A match (90% range) |
|---|---|---|---|---|
| A | The match opens | 2,014 | 1,007 | 2.00 |
| B | A player of theirs sets off for a flag (main's moments, the first flags left to A) | 8,652 | 916 | 8.59 (8.18 to 9.03) |
| C | Our flag goes in (every cap after the first flags) | 7,015 | 806 | 6.97 (6.56 to 7.36) |
| D | Their flag goes in with no question asked about it | 148 | 76 | 0.15 (0.11 to 0.18) |
| E | Our flag in hand in the flag stand area for 15 s or more while they hold the stand | 1,268 | 462 | 1.26 (1.14 to 1.37) |
| F | Our run fails | 1,912 | 790 | 1.90 (1.81 to 1.99) |
| G | The last second a run still fits, nobody yet on the flag | 1,210 | 580 | 1.20 (1.13 to 1.28) |

Of the B questions, 433 (5%) fall in the first 30 s. Some of these are opening runs whose run record matched no flag
life; I could not tell which without watching.

**B: how the answers divide**, on the cards' plays (batch 18: 5,105 plays in 849 matches, 1,171 of them Shadow of Haste
runs, which the cards set aside). Read at the cards' own seconds: 15 s, 30 s and three minutes.

| Answer | Plays | Share (90% range) | Matches |
|---|---|---|---|
| Waited, then sent (31 to 180 s) | 1,903 | 37% (36 to 38) | 630 |
| At once (out by 15 s) | 1,015 | 20% (19 to 21) | 443 |
| Nobody in the next three minutes | 858 | 17% (16 to 18) | 606 |
| By 30 s | 689 | 13% (13 to 14) | 413 |
| Our flag already in hand (set aside by the cards) | 482 | 9% (9 to 10) | 278 |
| A second player (double run) | 158 | 3% (3 to 4) | 115 |

**C: how the answers divide.** On the cards (1,980 plays in 560 matches, 451 of them Shadow of Haste): waited, then sent
589 (30%, 28 to 32); at once 485 (24%, 23 to 26); sent before our own flag was in, a double run, 395 (20%, 18 to 22); by
30 s 204 (10%); nobody in three minutes 200 (10%, 9 to 11); a second player 107 (5%).

Over every cap after the first flags (main's engine, 7,015): sent 31 to 180 s later 2,267 (32%, 31 to 34); at once 1,377
(20%, 19 to 21); a runner already out for the next flag 1,190 (17%, 16 to 18); by 30 s 1,002 (14%, 13 to 15); nobody
before the match ended 909 (13%, 12 to 14); after three minutes 270 (4%, 3 to 4).

The largest answer to both B and C is "waited, then sent". That is the "wait: look for a kill first, then send" of his
marks, and the cards already read it as a delay in seconds.

### Count 2: F, our run fails (1,912 in 790 matches)

| Kind | Times | Matches | A match (90% range) |
|---|---|---|---|
| The runner died carrying (the last carrier dies within 2 s of putting it down) | 404 | 327 | 0.40 (0.37 to 0.44) |
| A hand-off returned (two or more players carried it) | 463 | 340 | 0.46 (0.42 to 0.50) |
| The flag dropped and returned | 1,045 | 559 | 1.04 (0.97 to 1.11) |

1,689 of the 1,912 (88%, 87 to 90) are on a flag the engine counts as a run, not a part-run or a flag held at home.

How soon those teams ran again (1,689):
- **ran again by 15 s:** 254 (15%, 14 to 17)
- **by 60 s:** 373 (22%, 20 to 24)
- **by 180 s:** 315 (19%, 17 to 20)
- **after three minutes:** 141 (8%, 7 to 10)
- **another runner already out:** 225 (13%, 12 to 15)
- **did not run again before the match ended:** 381 (23%, 21 to 24)

Where they did run again, the median wait was 52 s (quartiles 20 and 110).

**Not in F, and not readable:** a runner who dies on his way to the flag. The engine records no run before a pickup (see
section 3). The five runs found where the first carrier died between "going to run" and the pickup are an artefact, not
a measure of this.

### Count 3: E, a flag in hand in the flag stand area while they hold the stand, 15 s or more

1,268 holds in 462 matches, 1.26 a match (1.14 to 1.37). Of them, 228 (18%) are on the team's first flag, which is the
opening's "cap or hold" (A). After the opening: **1,040 in 391 matches, 1.03 a match (0.93 to 1.14).**
- **What became of the flag:** capped from the hold 868 (83%, 81 to 86); returned 103 (10%, 8 to 12); taken out of the
  area and capped later 68 (7%).
- **How long the hold lasted:** median 20 s (quartiles 16 and 28; 90th percentile 40). 27 holds lasted 60 s or more,
  and one lasted 100 s or more.
- **When it was capped against their boost clock** (868 capped from the hold):

| Their next boost at our cap | Caps | Share (90% range) |
|---|---|---|
| 0 to 15 s away | 95 | 11% (9 to 13) |
| 16 to 30 s away | 115 | 13% (11 to 15) |
| 31 to 60 s away | 229 | 26% (24 to 29) |
| 61 to 120 s away | 429 | 49% (46 to 53) |

So most flags held at the stand go in early in the other team's two minutes. The long hold of his example, about 1:55
held and capped just before their boost, is rare as E is read. It may be held elsewhere (the greater stand area, not the
flag stand area); see section 4.

### Count 4: G, the last second a run could still stop their boost

For every stretch in which one team held the stand, each boost in it was taken in turn: one that landed, or the one that
a cap stopped. For the other team, R-1014's three tests were applied every 2 s back from the boost, to find the last
second at which a living player who had carried could still set off from where he stood (with the flag at home or in a
living player's hands) and be in before it.

10,242 boosts in play in 963 matches: 2,835 landed (2.82 a match, 2.70 to 2.94), and 7,407 were stopped by a cap. Most of
the stopped ones are ordinary exchanges: a cap comes before two minutes are up.

| Boosts that landed (2,835) | Boosts | Share (90% range) | Matches |
|---|---|---|---|
| Somebody on the flag by the last second | 1,325 | 47% (45 to 49) | 663 |
| **Nobody on the flag by the last second (G)** | 1,177 | 42% (40 to 44) | 564 |
| No second fitted, from their cap or last boost to this one | 333 | 12% (10 to 13) | 209 |

Of the boosts stopped by a cap, 7,372 of 7,407 had somebody on the flag by the last second. In 33 the engine found
nobody, which is a reading fault worth a look (30 matches). Where no second fitted at all, the reason at the stretch's
start was: no flag at home 306; runner dead and nobody out of the fight 12; no carry yet 8; nobody alive who had carried
7; too far 2.

G with nobody on the flag (1,210):
- **the team was held in its own base or pit at that second:** 516 (43%, 40 to 45). R-434 and R-619 say such a team
  makes no flag decision.
- **the boost landed:** 1,177 (97%)
- **the boost would give the boosting team nothing (all eight at the full +10%):** 395 (33%, 30 to 35)
- **seconds from G to the boost:** median 40 (quartiles 33 and 52)

So G falls about 40 s before the boost. That is earlier than 30 s, though not by much: the last second is usually set by
a runner already standing near the stand. Beside it, the 30 s question asked 2,686 times in 806 matches (batch 18), and
the team sent nobody 1,085 times.

What the boosts that landed gave the boosting team (`Moments.boost_worth`, the eight summed): nothing (full +10%) 878;
1 to 30 points 797; 31 to 60 points 117; 61 to 80 points 1,043.

### Count 5: his point, the questions in each stretch from cap to cap

There are 9,580 stretches in 1,007 matches (from the gates to the first cap, cap to cap, and the last cap to the end),
9.51 a match (9.10 to 9.93). Their length: median 51 s (quartiles 24 and 94; 90th percentile 194 s); the longest is 27
minutes.

| Length | Stretches | Share (90% range) |
|---|---|---|
| Under 1 minute | 5,447 | 57% (56 to 58) |
| 1 to 3 minutes | 3,075 | 32% (31 to 33) |
| 3 to 5 minutes | 539 | 6% (5 to 6) |
| 5 minutes or more | 519 | 5% (5 to 6) |

A question that falls at a cap is counted in the stretch that cap opens.

| Questions in a stretch | Both teams together (9,580) | For one team (each stretch counted once a team, 19,160) |
|---|---|---|
| 0 | 623 (7%, 6 to 7) | 4,983 (26%) |
| 1 | 2,768 (29%, 28 to 30) | 8,562 (45%, 44 to 45) |
| 2 | 2,657 (28%, 27 to 29) | 4,117 (21%, 21 to 22) |
| 3 or more | 3,532 (37%, 36 to 38) | 1,498 (8%, 7 to 8) |

Stretches of a minute or more, for one team: **49% (48 to 50) hold two or more questions** (49% too without the stretch
from the gates). By length: 1 to 3 minutes, 1.37 questions on average, 43% two or more; 3 to 5 minutes, 1.85, 60%; 5
minutes or more, 2.85, 74% (71 to 77).

**Matches with no boost at all: 124 of 1,007 (12.3%, 10.5 to 14.0).** Teams that never boost in their match: 984 of
2,014 (49%). Matches with two caps or fewer: 238.

### Count 6: "no runner yet" 15 s after our own cap (finding 6)

760 decisions in 400 matches, the ruler's gap at 30 s on the win model: won, less the chance at the call plus its change
over 30 s, as the choice check read it.

| Group | Decisions | Matches | Gap, win points (90% range) |
|---|---|---|---|
| All | 760 | 400 | -3.5 (-5.8 to -1.4) |
| Somebody set off in the next 60 s | 439 | 251 | -3.1 (-6.2 to -0.1) |
| Nobody set off in the next 60 s | 321 | 265 | -4.1 (-7.2 to -1.2) |
| A kill in the next 60 s | 199 | 167 | -1.7 (-5.6 to +2.0) |
| No kill in the next 60 s | 561 | 336 | -4.2 (-6.9 to -1.5) |
| Sent, and a kill | 115 | 99 | -1.7 (-7.2 to +4.5) |
| Sent, no kill | 324 | 209 | -3.6 (-7.2 to -0.1) |
| Nobody sent, and a kill | 84 | 79 | -1.7 (-7.3 to +3.3) |
| Nobody sent, no kill | 237 | 207 | -5.0 (-8.6 to -1.6) |

The gap does not belong to the teams that sent nobody: it is there whether or not a runner followed within a minute. It
is smallest where a kill followed, but every range overlaps, so no group is shown to differ.

### Count 7: ten matches drawn at random

These are in the appendix: each team's questions in order, with times and the replay link, and what the team did next.
They are listed from the data, not watched.

## 3. Flag situations from his words, run against A to G and the data

His examples of 4 December, paraphrased, each with where it falls and what the data says.

| His situation | Caught by | What the data says |
|---|---|---|
| The opening: bring the flag up or leave it back; leave a player back for the second run; cap first | A | All told today (section 1) |
| They cap first, we double run before our own cap | C ("sent before our own flag was in") and B (a second player) | 395 such answers on C cards; 1,190 caps with a runner already out |
| A double run at any point, with neither cap recent | The answer to B or C, read as "a second player" | 1,702 runs (19%) set off while the team's own flag was still out; 27 of them had no question to the team in the 180 s before |
| Wait and kill: hold the flag about 1:55, cap, then send nobody for a minute | E, then C | E holds of 60 s or more after the opening: 27; of 100 s or more: 1. As E is read (the flag stand area) the long hold is rare. 11% of caps from a hold land with their boost 15 s away or less |
| We cap, they cap, we try to kill for a minute, then send with about 60 s left on their boost | The answer to B or D, "waited, then sent" | "Waited, then sent" is the largest answer to B (37%) and to C (32%); 3% of runs come 120 to 180 s after their question |
| Run, the runner dies, the flag is returned, run again | F, only if he dies carrying | **Not caught if he dies before the pickup**: the engine has no run before a pickup, so this cannot be counted |
| A split on our NPCs, so the runner cannot be spared; collapse, push it out, then run | The answer to an earlier B or C, if within three minutes; the split's end is no question | 20% of runs set off within 30 s of a split on their own base ending. Of the 158 runs no question holds, 25 did (16%) |
| Stuck in the base with heavy death penalty, the split winning: sit in the pit and leave the flag (the gamble) | G at each boost; **R-434 says no decision** | 516 of 1,210 G questions fall to a team held in; held-in teams still set off 404 runs. This needs his ruling |
| Main team down players and heavy death penalty in its base: a run straight through them would cost a wipe | G, or the answer "nobody" to B or D, with the facts beside it | Not separable without a new reading of "would die trying" (R-1017: a fact, never a fault) |
| Who runs: the flagger, a frontliner, a player back from a split or from the res | A fact on every send | 28% of runs set off within 30 s after a base res, against 26% of all match seconds: the res is no flag moment of its own in the data |

**Two more things the data shows that A to G do not settle:**
- **Questions that fall together.** 41% of questions fall within 20 s of another to the same team (with what: B with C
  2,986 times, E with C or B 808, F with B 254). On the One v Men list (appendix) at 4:08: One's flag goes in, and in the
  same second Men's player sets off, and One's Mesmer 31 s later answers both. Read-4 gives each question its own second,
  price and window. Two windows read over the same act would count it twice. The engine already treats triggers within
  20 s as one moment (MERGE_S).
- **D is very rare.** 148 times in 76 matches. A flag walked up with the team and capped with no run told is nearly
  always caught by B first (its later carry is a run, R-505).

## 4. What could not be read (R-460)

- **A runner killed before he picks up his flag.** No run record exists before a pickup (`run_starts`: "one record a
  fresh pickup at the spawn"). It needs a reading of a player going for his flag, and that would be new.
- **E outside the flag stand area.** E was read in the engine's flag stand area (`place_at` "stand"). A flag held in the
  greater stand area, or at a door, is not in it. I did not widen it: that would be a new threshold.
- **G's "nobody on the flag"** is read from the engine's counted runs and its carries. A runner on his way to his spawn
  before the pickup counts as nobody (the same limit as the first point).
- **"Would cost too much"** (deaths, NPCs, a wipe) is not read at the second of a question.
- **33 stopped boosts** show nobody on the flag although a cap stopped them: a fault in this count's reading of "on
  the flag", not looked into.
- **Opening runs read as B** (433 B questions in the first 30 s): some are the opening's second runs. I could not tell
  how many without watching.

## 5. How it was counted

- **A, B:** B is every counted run of the other team (`run_starts` without `not_run`; `not_run_first` from
  `under_way`), at `_went_to_run`, the team's first flag life left to A.
- **C:** every cap whose flag life is not the team's first.
- **D:** a cap of the other team whose flag life had no counted run.
- **E:** a carrier alive in the flag stand area, second by second, while the other team holds the stand, for 15 s or
  more in one carry.
- **F:** a flag life of the team that ended returned (gvg.report's flag objects, R-481), at its last serious carry's end.
  "Died carrying" is a death within -1.5 to +2.5 s of that end; a "hand-off" is two or more serious carriers.
- **G:** described in count 4. "On the flag" is a counted run of the team set off by that second whose flag life was
  still going since the last cap or boost, or the flag in a player's hands.
- **Stretches:** cut at every cap. A question at a cap goes to the stretch that cap opens.
- **The answers to B and C on cards:** our runner's set-off against the card's clock (`clock.anchor`): by 15 s, by 30 s,
  31 to 180 s, none. A double run is `our_double` or `before_cap`.
- **Ranges:** whole matches drawn again, 1,000 times, 90%.
- **Scripts** (scratch, outside the repository): one record a match through main's engine, then the counts. No
  thresholds other than the engine's own and the 15 s of E, which read-4 sets.

## Appendix: ten matches drawn at random (count 7)

Drawn with a fixed seed from the 1,007. Each line gives the time, the question, the team it is put to, what happened,
and what the team did next: its next run, or for E what became of the flag, or for G the boost and what it gave. Times
are the match clock. Not watched.

### hdm v Book, Isle of Weeping Stone, 2026-09-24, 9 min — https://gvg.report/report/bc881136-fb76-5d27-ac37-6a800a7c95b1#map
  caps: 1:45 Book, 2:07 hdm, 5:45 Book, 6:32 hdm, 9:33 Book; boosts landed: 4:07 hdm, 8:32 hdm
  0:00  A  hdm: the match opens. Then: see the opening row.
  0:00  A  Book: the match opens. Then: see the opening row.
  2:05  B  hdm: a player of Book sets off for a flag. Then: no run by hdm in 3 min.
  3:25  F  Book: Book's run fails: hand-off returned. Then: Book sends Dervish +1 s.
  3:27  B  hdm: a player of Book sets off for a flag. Then: hdm sends Hammer +105 s.
  5:12  B  Book: a player of hdm sets off for a flag. Then: Book sends Ritualist +58 s.
  5:45  C  Book: Book's flag goes in. Then: Book sends Ritualist +25 s.
  6:10  B  hdm: a player of Book sets off for a flag. Then: no run by hdm in 3 min.
  6:32  C  hdm: hdm's flag goes in. Then: no run by hdm in 3 min.
  7:02  F  Book: Book's run fails: flag dropped and returned. Then: Book sends 8 Monk +111 s.
  8:03  G  Book: last second a run stops hdm's boost at 8:32; nobody on the flag. Then: boost landed; it gave 10 points.
  8:53  B  hdm: a player of Book sets off for a flag. Then: no run by hdm in 3 min.
  9:33  C  Book: Book's flag goes in. Then: no run by Book in 3 min.

### Book v hdm, Imperial Isle, 2026-11-20, 8 min — https://gvg.report/report/7b7aeeb2-f25e-5e0d-af09-529e925b2e30#map
  caps: 1:40 hdm; boosts landed: 3:40 hdm, 5:40 hdm, 7:40 hdm
  0:00  A  Book: the match opens. Then: see the opening row.
  0:00  A  hdm: the match opens. Then: see the opening row.
  1:10  B  Book: a player of hdm sets off for a flag. Then: no run by Book in 3 min.
  1:19  F  hdm: hdm's run fails: hand-off returned. Then: hdm sends Mes/A +36 s.
  1:26  F  Book: Book's run fails: flag dropped and returned. Then: no run by Book in 3 min.
  1:40  C  hdm: hdm's flag goes in. Then: hdm sends Mes/A +14 s.
  1:55  B  Book: a player of hdm sets off for a flag. Then: no run by Book in 3 min.
  3:15  G  Book: last second a run stops hdm's boost at 3:40; nobody on the flag. Then: boost landed; it gave 80 points.
  3:15  F  hdm: hdm's run fails: flag dropped and returned. Then: no run by hdm in 3 min.
  5:07  G  Book: last second a run stops hdm's boost at 5:40; nobody on the flag. Then: boost landed; it gave 0 points; team held in its base.
  7:05  G  Book: last second a run stops hdm's boost at 7:40; nobody on the flag. Then: boost landed; it gave 0 points; team held in its base.

### chic v meow, Isle of Solitude, 2026-10-06, 19 min — https://gvg.report/report/023475ba-4e0c-5ce0-a1d6-f9c660a5d16d#map
  caps: 0:26 chic, 0:39 meow, 1:16 chic, 2:04 meow, 2:49 chic, 3:17 meow, 4:54 chic, 6:18 meow, 6:52 chic, 7:33 meow, 9:08 chic, 10:08 meow; boosts landed: 12:08 meow, 14:08 meow, 16:08 meow, 18:08 meow
  0:00  A  chic: the match opens. Then: see the opening row.
  0:00  A  meow: the match opens. Then: see the opening row.
  0:10  B  meow: a player of chic sets off for a flag. Then: meow sends Monk 4 (WoC) +63 s.
  1:13  B  chic: a player of meow sets off for a flag. Then: chic sends Water Ele +58 s.
  1:16  C  chic: chic's flag goes in. Then: chic sends Water Ele +55 s.
  2:04  C  meow: meow's flag goes in. Then: meow sends Monk 4 (WoC) +17 s.
  2:11  B  meow: a player of chic sets off for a flag. Then: meow sends Monk 4 (WoC) +10 s.
  2:21  B  chic: a player of meow sets off for a flag. Then: chic sends AoB Derv +42 s.
  2:49  C  chic: chic's flag goes in. Then: chic sends AoB Derv +13 s.
  2:52  E  meow: meow's flag held at the stand (25 s) while chic holds it. Then: capped 3:17.
  3:03  B  meow: a player of chic sets off for a flag. Then: meow sends Monk 4 (WoC) +126 s.
  3:17  C  meow: meow's flag goes in. Then: meow sends Monk 4 (WoC) +112 s.
  4:22  E  chic: chic's flag held at the stand (32 s) while meow holds it. Then: capped 4:54.
  4:54  C  chic: chic's flag goes in. Then: chic sends Water Ele +69 s.
  5:09  B  chic: a player of meow sets off for a flag. Then: chic sends Water Ele +54 s.
  6:02  E  meow: meow's flag held at the stand (16 s) while chic holds it. Then: capped 6:18.
  6:03  B  meow: a player of chic sets off for a flag. Then: meow sends Monk 4 (WoC) +44 s.
  6:18  C  meow: meow's flag goes in. Then: meow sends Monk 4 (WoC) +29 s.
  6:47  B  chic: a player of meow sets off for a flag. Then: chic sends AoB Derv +74 s.
  6:52  C  chic: chic's flag goes in. Then: chic sends AoB Derv +69 s.
  7:17  E  meow: meow's flag held at the stand (16 s) while chic holds it. Then: capped 7:33.
  7:33  C  meow: meow's flag goes in. Then: meow sends Monk 4 (WoC) +86 s.
  8:01  B  meow: a player of chic sets off for a flag. Then: meow sends Monk 4 (WoC) +58 s.
  8:59  B  chic: a player of meow sets off for a flag. Then: no run by chic in 3 min.
  9:08  C  chic: chic's flag goes in. Then: no run by chic in 3 min.
  10:08  C  meow: meow's flag goes in. Then: no run by meow in 3 min.
  11:05  G  chic: last second a run stops meow's boost at 12:08; nobody on the flag. Then: boost landed; it gave 80 points.
  12:51  G  chic: last second a run stops meow's boost at 14:08; nobody on the flag. Then: boost landed; it gave 10 points; team held in its base.
  15:25  G  chic: last second a run stops meow's boost at 16:08; nobody on the flag. Then: boost landed; it gave 0 points; team held in its base.
  16:54  B  meow: a player of chic sets off for a flag. Then: no run by meow in 3 min.

### Team v EDGE, Isle of Weeping Stone, 2026-09-27, 17 min — https://gvg.report/report/56fbdf34-7209-5215-a2f8-31ed675cd120#map
  caps: 0:17 Team, 1:21 EDGE, 1:26 Team, 2:08 EDGE, 2:29 Team, 3:52 EDGE, 4:01 Team, 6:57 EDGE, 7:20 Team, 7:36 EDGE, 8:21 Team, 8:24 EDGE, 9:32 Team, 13:37 EDGE, 14:32 Team, 16:37 EDGE; boosts landed: 6:01 Team, 11:32 Team, 13:32 Team, 16:32 Team
  0:00  A  Team: the match opens. Then: see the opening row.
  0:00  A  EDGE: the match opens. Then: see the opening row.
  0:20  B  EDGE: a player of Team sets off for a flag. Then: EDGE sends AoB Derv +26 s.
  0:46  B  Team: a player of EDGE sets off for a flag. Then: Team sends Ritualist +49 s.
  0:47  E  EDGE: EDGE's flag held at the stand (34 s) while Team holds it. Then: capped 1:21.
  1:26  C  Team: Team's flag goes in. Then: Team sends Ritualist +9 s.
  1:35  B  EDGE: a player of Team sets off for a flag. Then: EDGE sends AoB Derv +84 s.
  1:49  E  EDGE: EDGE's flag held at the stand (19 s) while Team holds it. Then: capped 2:08.
  2:08  C  EDGE: EDGE's flag goes in. Then: EDGE sends AoB Derv +51 s.
  2:19  B  EDGE: a player of Team sets off for a flag. Then: EDGE sends AoB Derv +40 s.
  2:29  C  Team: Team's flag goes in. Then: Team sends Mes/A +94 s.
  2:59  B  Team: a player of EDGE sets off for a flag. Then: Team sends Mes/A +65 s.
  3:52  C  EDGE: EDGE's flag goes in. Then: EDGE sends AoB Derv +131 s.
  4:01  C  Team: Team's flag goes in. Then: Team sends Mes/A +3 s.
  4:04  B  EDGE: a player of Team sets off for a flag. Then: EDGE sends AoB Derv +120 s.
  5:08  G  EDGE: last second a run stops Team's boost at 6:01; nobody on the flag. Then: boost landed; it gave 80 points.
  6:04  B  Team: a player of EDGE sets off for a flag. Then: Team sends Ritualist +91 s.
  6:45  B  Team: a player of EDGE sets off for a flag. Then: Team sends Ritualist +50 s.
  6:57  C  EDGE: EDGE's flag goes in. Then: EDGE sends Fire Ele +6 s.
  7:03  B  Team: a player of EDGE sets off for a flag. Then: Team sends Ritualist +32 s.
  7:20  C  Team: Team's flag goes in. Then: Team sends Ritualist +14 s.
  7:35  B  EDGE: a player of Team sets off for a flag. Then: EDGE sends AoB Derv +168 s.
  7:36  C  EDGE: EDGE's flag goes in. Then: EDGE sends AoB Derv +166 s.
  8:21  C  Team: Team's flag goes in. Then: Team sends Ritualist +23 s.
  8:24  C  EDGE: EDGE's flag goes in. Then: EDGE sends AoB Derv +118 s.
  8:45  B  EDGE: a player of Team sets off for a flag. Then: EDGE sends AoB Derv +98 s.
  9:32  C  Team: Team's flag goes in. Then: no run by Team in 3 min.
  10:23  B  Team: a player of EDGE sets off for a flag. Then: no run by Team in 3 min.
  13:19  E  EDGE: EDGE's flag held at the stand (18 s) while Team holds it. Then: capped 13:37.
  13:37  C  EDGE: EDGE's flag goes in. Then: EDGE sends Hammer +148 s.
  13:49  B  EDGE: a player of Team sets off for a flag. Then: EDGE sends Hammer +137 s.
  14:32  C  Team: Team's flag goes in. Then: Team sends 8 Monk +97 s.
  15:51  G  EDGE: last second a run stops Team's boost at 16:32; nobody on the flag. Then: boost landed; it gave 0 points; team held in its base.
  16:06  B  Team: a player of EDGE sets off for a flag. Then: Team sends 8 Monk +3 s.
  16:09  B  EDGE: a player of Team sets off for a flag. Then: no run by EDGE in 3 min.
  16:37  C  EDGE: EDGE's flag goes in. Then: no run by EDGE in 3 min.

### One v Men, Isle of Meditation, 2026-10-17, 23 min — https://gvg.report/report/137d4b45-d222-5cd3-aac5-ed8855f315d4#map
  caps: 0:48 One, 1:14 Men, 2:37 One, 3:52 Men, 4:08 One, 4:28 Men, 4:57 One, 5:17 Men, 5:44 One, 5:56 Men, 7:12 One, 7:59 Men, 8:02 One, 8:38 Men, 9:30 One, 9:30 Men, 10:15 One, 11:27 Men, 12:52 One, 12:53 Men, 17:42 One, 17:43 Men; boosts landed: 14:53 Men, 16:53 Men, 19:43 Men, 21:43 Men
  0:00  A  One: the match opens. Then: see the opening row.
  0:00  A  Men: the match opens. Then: see the opening row.
  0:01  B  One: a player of Men sets off for a flag. Then: One sends Air Ele 2 +56 s.
  0:37  F  Men: Men's run fails: hand-off returned. Then: Men sends Ritualist +7 s.
  0:45  B  One: a player of Men sets off for a flag. Then: One sends Air Ele 2 +12 s.
  0:57  B  Men: a player of One sets off for a flag. Then: Men sends Hammer +95 s.
  1:14  C  Men: Men's flag goes in. Then: Men sends Hammer +77 s.
  1:23  B  Men: a player of One sets off for a flag. Then: Men sends Hammer +69 s.
  1:44  F  One: One's run fails: flag dropped and returned. Then: One sends Air Ele 2 +29 s.
  2:13  B  Men: a player of One sets off for a flag. Then: Men sends Hammer +19 s.
  2:28  F  Men: Men's run fails: hand-off returned. Then: Men sends Hammer +4 s.
  2:32  B  One: a player of Men sets off for a flag. Then: One sends Mesmer +29 s.
  2:37  C  One: One's flag goes in. Then: One sends Mesmer +23 s.
  3:01  B  Men: a player of One sets off for a flag. Then: Men sends Hammer +36 s.
  3:17  F  One: One's run fails: flag dropped and returned. Then: One sends Mesmer +26 s.
  3:37  B  One: a player of Men sets off for a flag. Then: One sends Mesmer +6 s.
  3:43  B  Men: a player of One sets off for a flag. Then: Men sends Hammer +25 s.
  3:52  C  Men: Men's flag goes in. Then: Men sends Hammer +16 s.
  4:08  B  One: a player of Men sets off for a flag. Then: One sends Mesmer +31 s.
  4:08  C  One: One's flag goes in. Then: One sends Mesmer +31 s.
  4:28  C  Men: Men's flag goes in. Then: Men sends Ranger +31 s.
  4:39  B  Men: a player of One sets off for a flag. Then: Men sends Ranger +20 s.
  4:57  C  One: One's flag goes in. Then: One sends Air Ele 2 +27 s.
  4:59  B  One: a player of Men sets off for a flag. Then: One sends Air Ele 2 +25 s.
  5:17  C  Men: Men's flag goes in. Then: Men sends Ranger +24 s.
  5:24  B  Men: a player of One sets off for a flag. Then: Men sends Ranger +18 s.
  5:42  B  One: a player of Men sets off for a flag. Then: One sends Air Ele 2 +78 s.
  5:44  C  One: One's flag goes in. Then: One sends Air Ele 2 +76 s.
  5:56  C  Men: Men's flag goes in. Then: Men sends Ritualist +111 s.
  7:00  B  Men: a player of One sets off for a flag. Then: Men sends Ritualist +48 s.
  7:12  C  One: One's flag goes in. Then: One sends Air Ele 2 +72 s.
  7:48  B  One: a player of Men sets off for a flag. Then: One sends Air Ele 2 +36 s.
  7:59  C  Men: Men's flag goes in. Then: Men sends Ranger +11 s.
  8:02  C  One: One's flag goes in. Then: One sends Air Ele 2 +22 s.
  8:10  B  One: a player of Men sets off for a flag. Then: One sends Air Ele 2 +14 s.
  8:24  B  Men: a player of One sets off for a flag. Then: Men sends Hammer +70 s.
  8:38  C  Men: Men's flag goes in. Then: Men sends Hammer +56 s.
  9:10  B  Men: a player of One sets off for a flag. Then: Men sends Hammer +24 s.
  9:30  C  One: One's flag goes in. Then: One sends Air Ele 2 +34 s.
  9:30  C  Men: Men's flag goes in. Then: Men sends Hammer +4 s.
  9:34  B  One: a player of Men sets off for a flag. Then: One sends Air Ele 2 +30 s.
  10:04  B  Men: a player of One sets off for a flag. Then: Men sends Ritualist +94 s.
  10:15  C  One: One's flag goes in. Then: One sends Air Ele 2 +168 s.
  11:10  E  Men: Men's flag held at the stand (17 s) while One holds it. Then: capped 11:27.
  11:27  C  Men: Men's flag goes in. Then: Men sends Ritualist +11 s.
  11:38  B  One: a player of Men sets off for a flag. Then: One sends Air Ele 2 +85 s.
  12:52  C  One: One's flag goes in. Then: One sends Air Ele 2 +10 s.
  12:53  C  Men: Men's flag goes in. Then: no run by Men in 3 min.
  13:03  B  Men: a player of One sets off for a flag. Then: no run by Men in 3 min.
  17:42  C  One: One's flag goes in. Then: no run by One in 3 min.
  17:43  D  One: Men's flag goes in, no question asked about it. Then: no run by One in 3 min.
  17:43  C  Men: Men's flag goes in. Then: Men sends 8 Monk +76 s.
  19:00  B  One: a player of Men sets off for a flag. Then: no run by One in 3 min.
  19:02  G  One: last second a run stops Men's boost at 19:43; nobody on the flag. Then: boost landed; it gave 10 points; team held in its base.
  19:29  F  Men: Men's run fails: flag dropped and returned. Then: no run by Men in 3 min.
  20:28  G  One: last second a run stops Men's boost at 21:43; nobody on the flag. Then: boost landed; it gave 0 points; team held in its base.

### Team v cope, Isle of Jade, 2026-10-21, 3 min — https://gvg.report/report/31a56cfb-c75a-591f-a7f5-befe157174dd#map
  caps: 3:05 cope; boosts landed: none
  0:00  A  Team: the match opens. Then: see the opening row.
  0:00  A  cope: the match opens. Then: see the opening row.
  2:39  F  Team: Team's run fails: flag dropped and returned. Then: no run by Team in 3 min.

### cope v Book, Uncharted Isle, 2026-10-28, 28 min — https://gvg.report/report/c80a8da8-02f5-5ef2-a906-7fff922d7aae#map
  caps: 0:35 Book, 0:39 cope, 1:18 Book, 1:32 cope, 2:32 Book, 3:28 cope, 3:53 Book, 5:29 cope, 5:40 Book, 6:24 cope, 7:20 Book, 7:25 cope, 7:54 Book, 8:31 cope, 9:58 Book, 10:04 cope, 11:13 Book, 11:37 cope, 12:03 Book, 12:50 cope, 14:00 Book, 14:03 cope, 20:16 Book, 22:21 cope, 23:20 Book, 24:36 cope; boosts landed: 16:03 cope, 18:03 cope, 20:03 cope, 22:16 Book, 26:36 cope
  0:00  A  cope: the match opens. Then: see the opening row.
  0:00  A  Book: the match opens. Then: see the opening row.
  0:19  B  cope: a player of Book sets off for a flag. Then: cope sends Ritualist +16 s.
  0:35  B  Book: a player of cope sets off for a flag. Then: Book sends Ritualist +61 s.
  1:18  B  Book: a player of cope sets off for a flag. Then: Book sends Ritualist +18 s.
  1:18  C  Book: Book's flag goes in. Then: Book sends Ritualist +18 s.
  1:32  C  cope: cope's flag goes in. Then: cope sends Mes/A +154 s.
  1:36  B  cope: a player of Book sets off for a flag. Then: cope sends Mes/A +151 s.
  2:32  C  Book: Book's flag goes in. Then: Book sends Dervish +30 s.
  3:02  B  cope: a player of Book sets off for a flag. Then: cope sends Mes/A +65 s.
  3:28  C  cope: cope's flag goes in. Then: cope sends Mes/A +38 s.
  3:53  C  Book: Book's flag goes in. Then: Book sends Ritualist +31 s.
  4:07  B  Book: a player of cope sets off for a flag. Then: Book sends Ritualist +18 s.
  4:25  B  cope: a player of Book sets off for a flag. Then: cope sends Mes/A +59 s.
  5:24  B  Book: a player of cope sets off for a flag. Then: Book sends Ritualist +24 s.
  5:29  C  cope: cope's flag goes in. Then: cope sends Hammer +16 s.
  5:40  C  Book: Book's flag goes in. Then: Book sends Ritualist +8 s.
  5:46  B  Book: a player of cope sets off for a flag. Then: Book sends Ritualist +2 s.
  5:48  B  cope: a player of Book sets off for a flag. Then: cope sends Hammer +56 s.
  6:24  C  cope: cope's flag goes in. Then: cope sends Hammer +20 s.
  6:27  B  cope: a player of Book sets off for a flag. Then: cope sends Hammer +17 s.
  6:44  B  Book: a player of cope sets off for a flag. Then: Book sends Dervish +86 s.
  6:55  E  Book: Book's flag held at the stand (25 s) while cope holds it. Then: capped 7:20.
  7:20  C  Book: Book's flag goes in. Then: Book sends Dervish +50 s.
  7:25  C  cope: cope's flag goes in. Then: cope sends AoB Derv +53 s.
  7:54  C  Book: Book's flag goes in. Then: Book sends Dervish +16 s.
  8:10  B  cope: a player of Book sets off for a flag. Then: cope sends AoB Derv +9 s.
  8:19  B  Book: a player of cope sets off for a flag. Then: Book sends Air Ele +109 s.
  8:31  C  cope: cope's flag goes in. Then: cope sends Hammer +82 s.
  9:53  B  Book: a player of cope sets off for a flag. Then: Book sends Air Ele +15 s.
  9:58  C  Book: Book's flag goes in. Then: Book sends Air Ele +9 s.
  10:04  C  cope: cope's flag goes in. Then: cope sends Mes/A +94 s.
  10:08  B  cope: a player of Book sets off for a flag. Then: cope sends Mes/A +91 s.
  11:11  B  cope: a player of Book sets off for a flag. Then: cope sends Mes/A +28 s.
  11:13  C  Book: Book's flag goes in. Then: Book sends Dervish +100 s.
  11:37  C  cope: cope's flag goes in. Then: cope sends Mes/A +2 s.
  11:39  B  Book: a player of cope sets off for a flag. Then: Book sends Dervish +74 s.
  12:03  C  Book: Book's flag goes in. Then: Book sends Dervish +50 s.
  12:40  B  Book: a player of cope sets off for a flag. Then: Book sends Dervish +13 s.
  12:50  C  cope: cope's flag goes in. Then: cope sends Mes/A +46 s.
  12:53  B  cope: a player of Book sets off for a flag. Then: cope sends Mes/A +44 s.
  13:31  B  cope: a player of Book sets off for a flag. Then: cope sends Mes/A +6 s.
  13:37  B  Book: a player of cope sets off for a flag. Then: no run by Book in 3 min.
  13:43  E  Book: Book's flag held at the stand (17 s) while cope holds it. Then: capped 14:00.
  14:00  C  Book: Book's flag goes in. Then: no run by Book in 3 min.
  14:03  C  cope: cope's flag goes in. Then: no run by cope in 3 min.
  20:16  C  Book: Book's flag goes in. Then: Book sends Dervish +150 s.
  20:32  F  cope: cope's run fails: flag dropped and returned. Then: cope sends 8 Monk +17 s.
  20:49  B  Book: a player of cope sets off for a flag. Then: Book sends Dervish +118 s.
  22:21  C  cope: cope's flag goes in. Then: cope sends Mes/A +73 s.
  22:47  B  cope: a player of Book sets off for a flag. Then: cope sends Mes/A +47 s.
  23:20  C  Book: Book's flag goes in. Then: no run by Book in 3 min.
  23:34  B  Book: a player of cope sets off for a flag. Then: no run by Book in 3 min.
  24:36  C  cope: cope's flag goes in. Then: cope sends 8 Monk +84 s.
  26:01  B  Book: a player of cope sets off for a flag. Then: no run by Book in 3 min.
  26:16  F  cope: cope's run fails: flag dropped and returned. Then: no run by cope in 3 min.

### meow v RV, Nomad's Isle, 2026-11-15, 4 min — https://gvg.report/report/2874e501-8d54-52b7-af3c-b44754a0965e#map
  caps: 0:30 RV, 1:31 meow; boosts landed: 3:31 meow
  0:00  A  meow: the match opens. Then: see the opening row.
  0:00  A  RV: the match opens. Then: see the opening row.
  0:41  E  meow: meow's flag held at the stand (16 s) while RV holds it. Then: capped later, 1:31.
  1:15  E  meow: meow's flag held at the stand (16 s) while RV holds it. Then: capped 1:31.
  3:06  G  RV: last second a run stops meow's boost at 3:31; nobody on the flag. Then: boost landed; it gave 80 points; team held in its base.

### chic v RJT, Imperial Isle, 2026-11-26, 12 min — https://gvg.report/report/17554ff1-84fb-5d87-a38c-be51aafbb8bc#map
  caps: 3:20 RJT, 3:30 chic, 4:05 RJT; boosts landed: 6:05 RJT, 8:05 RJT, 10:05 RJT, 12:05 RJT
  0:00  A  chic: the match opens. Then: see the opening row.
  0:00  A  RJT: the match opens. Then: see the opening row.
  0:41  F  RJT: RJT's run fails: flag dropped and returned. Then: RJT sends AoB Derv +9 s.
  0:50  B  chic: a player of RJT sets off for a flag. Then: no run by chic in 3 min.
  3:18  B  chic: a player of RJT sets off for a flag. Then: no run by chic in 3 min.
  3:20  C  RJT: RJT's flag goes in. Then: RJT sends AoB Derv +34 s.
  3:55  B  chic: a player of RJT sets off for a flag. Then: no run by chic in 3 min.
  4:05  C  RJT: RJT's flag goes in. Then: no run by RJT in 3 min.
  4:24  G  chic: last second a run stops RJT's boost at 6:05; nobody on the flag. Then: boost landed; it gave 80 points.
  7:34  G  chic: last second a run stops RJT's boost at 8:05; nobody on the flag. Then: boost landed; it gave 10 points; team held in its base.
  9:24  G  chic: last second a run stops RJT's boost at 10:05; nobody on the flag. Then: boost landed; it gave 5 points; team held in its base.
  10:40  G  chic: last second a run stops RJT's boost at 12:05; nobody on the flag. Then: boost landed; it gave 0 points; team held in its base.

### OG v cope, Uncharted Isle, 2026-10-17, 27 min — https://gvg.report/report/84586253-61c8-5848-ad75-1bfda24302ba#map
  caps: 0:35 cope, 1:01 OG, 1:57 cope, 2:16 OG, 2:52 cope, 3:19 OG, 3:46 cope, 4:18 OG, 5:07 cope, 5:45 OG, 6:28 cope, 7:32 OG, 8:55 cope, 9:40 OG, 10:42 cope, 11:10 OG, 12:19 cope, 12:42 OG, 13:52 cope, 15:17 OG, 15:17 cope, 16:50 OG, 17:10 cope, 18:10 OG, 18:31 cope, 21:09 OG, 21:43 cope, 21:58 OG, 22:19 cope, 22:54 OG, 24:46 cope, 25:49 OG; boosts landed: 20:31 cope
  0:00  A  OG: the match opens. Then: see the opening row.
  0:00  A  cope: the match opens. Then: see the opening row.
  0:48  B  cope: a player of OG sets off for a flag. Then: cope sends AoB Derv +11 s.
  0:59  B  OG: a player of cope sets off for a flag. Then: OG sends Mesmer +84 s.
  1:42  B  OG: a player of cope sets off for a flag. Then: OG sends Mesmer +41 s.
  1:57  C  cope: cope's flag goes in. Then: cope sends Hammer +39 s.
  2:16  C  OG: OG's flag goes in. Then: OG sends Mesmer +7 s.
  2:23  B  cope: a player of OG sets off for a flag. Then: cope sends Hammer +13 s.
  2:36  B  OG: a player of cope sets off for a flag. Then: OG sends AoB Derv +36 s.
  2:52  C  cope: cope's flag goes in. Then: cope sends Mes/A +49 s.
  3:12  B  cope: a player of OG sets off for a flag. Then: cope sends Mes/A +30 s.
  3:19  C  OG: OG's flag goes in. Then: OG sends Mesmer +29 s.
  3:42  B  OG: a player of cope sets off for a flag. Then: OG sends Mesmer +7 s.
  3:46  C  cope: cope's flag goes in. Then: cope sends Mes/A +82 s.
  3:49  B  cope: a player of OG sets off for a flag. Then: cope sends Mes/A +79 s.
  4:18  C  OG: OG's flag goes in. Then: OG sends Ranger +133 s.
  5:07  C  cope: cope's flag goes in. Then: cope sends Mes/A +1 s.
  5:08  B  OG: a player of cope sets off for a flag. Then: OG sends Ranger +83 s.
  5:45  C  OG: OG's flag goes in. Then: OG sends Ranger +46 s.
  6:28  C  cope: cope's flag goes in. Then: cope sends Ritualist +36 s.
  6:31  B  cope: a player of OG sets off for a flag. Then: cope sends Ritualist +33 s.
  6:50  B  cope: a player of OG sets off for a flag. Then: cope sends Ritualist +14 s.
  7:04  B  OG: a player of cope sets off for a flag. Then: OG sends AoB Derv +127 s.
  7:32  C  OG: OG's flag goes in. Then: OG sends AoB Derv +98 s.
  7:50  F  cope: cope's run fails: flag dropped and returned. Then: cope sends Ritualist +1 s.
  7:51  B  OG: a player of cope sets off for a flag. Then: OG sends AoB Derv +80 s.
  8:39  E  cope: cope's flag held at the stand (16 s) while OG holds it. Then: capped 8:55.
  8:55  C  cope: cope's flag goes in. Then: cope sends Ritualist +31 s.
  9:11  B  cope: a player of OG sets off for a flag. Then: cope sends Ritualist +15 s.
  9:26  B  OG: a player of cope sets off for a flag. Then: OG sends Mesmer +75 s.
  9:40  C  OG: OG's flag goes in. Then: OG sends Mesmer +61 s.
  10:27  E  cope: cope's flag held at the stand (15 s) while OG holds it. Then: capped 10:42.
  10:41  B  cope: a player of OG sets off for a flag. Then: cope sends Ritualist +12 s.
  10:42  C  cope: cope's flag goes in. Then: cope sends Ritualist +10 s.
  10:53  B  OG: a player of cope sets off for a flag. Then: no run by OG in 3 min.
  11:10  C  OG: OG's flag goes in. Then: OG sends Mesmer +178 s.
  12:01  E  cope: cope's flag held at the stand (18 s) while OG holds it. Then: capped 12:19.
  12:19  C  cope: cope's flag goes in. Then: cope sends Ritualist +50 s.
  12:42  C  OG: OG's flag goes in. Then: OG sends Mesmer +86 s.
  13:09  B  OG: a player of cope sets off for a flag. Then: OG sends Mesmer +60 s.
  13:52  C  cope: cope's flag goes in. Then: cope sends Hammer +86 s.
  14:09  B  cope: a player of OG sets off for a flag. Then: cope sends Hammer +70 s.
  15:06  B  cope: a player of OG sets off for a flag. Then: cope sends Hammer +13 s.
  15:17  C  OG: OG's flag goes in. Then: OG sends Mesmer +32 s.
  15:17  D  OG: cope's flag goes in, no question asked about it. Then: OG sends Mesmer +31 s.
  15:17  C  cope: cope's flag goes in. Then: cope sends Hammer +1 s.
  15:19  B  OG: a player of cope sets off for a flag. Then: OG sends Mesmer +30 s.
  15:34  F  OG: OG's run fails: flag dropped and returned. Then: OG sends Mesmer +14 s.
  15:49  B  cope: a player of OG sets off for a flag. Then: cope sends Prot +101 s.
  16:39  B  cope: a player of OG sets off for a flag. Then: cope sends Prot +51 s.
  16:50  C  OG: OG's flag goes in. Then: OG sends Mesmer +67 s.
  17:10  C  cope: cope's flag goes in. Then: cope sends Prot +20 s.
  17:30  B  OG: a player of cope sets off for a flag. Then: OG sends Mesmer +28 s.
  17:58  B  cope: a player of OG sets off for a flag. Then: cope sends Mes/A +136 s.
  18:10  C  OG: OG's flag goes in. Then: OG sends Mesmer +160 s.
  18:31  C  cope: cope's flag goes in. Then: cope sends Mes/A +102 s.
  20:14  B  OG: a player of cope sets off for a flag. Then: OG sends Mesmer +37 s.
  20:51  B  cope: a player of OG sets off for a flag. Then: cope sends Ritualist +32 s.
  21:09  C  OG: OG's flag goes in. Then: OG sends Mesmer +42 s.
  21:23  B  OG: a player of cope sets off for a flag. Then: OG sends Mesmer +28 s.
  21:43  C  cope: cope's flag goes in. Then: cope sends Prot +95 s.
  21:51  B  cope: a player of OG sets off for a flag. Then: cope sends Prot +88 s.
  21:58  C  OG: OG's flag goes in. Then: OG sends 8 Monk +61 s.
  22:19  C  cope: cope's flag goes in. Then: cope sends Prot +59 s.
  22:54  C  OG: OG's flag goes in. Then: OG sends 8 Monk +5 s.
  22:59  B  cope: a player of OG sets off for a flag. Then: cope sends Prot +20 s.
  23:19  B  OG: a player of cope sets off for a flag. Then: no run by OG in 3 min.
  24:46  C  cope: cope's flag goes in. Then: no run by cope in 3 min.
  25:49  C  OG: OG's flag goes in. Then: no run by OG in 3 min.