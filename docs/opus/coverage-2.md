# The coverage count again, R-1041 (2026-12-05)

Opus Builder C22, for Fable Analysis 18 (`fa18-spec-3b-and-coverage.md`, Job B). Read only, on stored batch 18 data: the 1,007 counted
matches, the plays file, the kit's pools and the ledger. Nothing was fitted, nothing ran on GitHub, no sealed field was read, and no
repository file changed. **This is a count, with no verdicts.**

**The swing points rest on batch 18's price as it is (R-1049: no new fit).** They are C9's ledger, unchanged: 106,732.9 swing points, 66.5%
filed under a play.

Files, in `hypotheses-kit/c22/`:
- `coverage.py`: C9's script, unchanged except that the new pools are added under `C22=1`.
- `build_pools.py` → `pools/`: the new pools, in C9's format.
- `plays_all.pkl`: rebuilt with C9's `plays_slim.py`.

Full output: `hypotheses-kit/results/c22_coverage.txt`. The run is `FINAL=1 KINDMATCH=1 C22=1 python coverage.py`.

**C9's method, unchanged.** With the new pools left out, the script gives coverage-1's figures exactly: 37.0% of decisions and 28.2% of swing
points. Only C9's narrower reading is used: a decision counts only for a hypothesis of its own kind (`c9_kind.txt`). The "as written" reading
is withdrawn and not reported.

## The pools added, and the kind of decision each speaks to

Each new pool was built from its own script's pool code, run as it is up to the line where the pool is complete, or from the pool file that
script wrote. Each pool's count agrees with its builder's note.

| pool | from | verdict | spots | the spot (team; window) | kind of decision |
|---|---|---|---|---|---|
| H41a, the ratio at the main fight | `c18m.py` R | holds | 20,998 team rows (10,499 with the job) | a 10 s main-fight sample (no split out) where one side has the job by his ratios. Both teams' rows are counted; 20 s, the outcome's window | numbers at the main fight |
| H41b, the ratio at a split | `c18m.py` SR | leans | 829 | a split phase whose damage meets his ratio against the defending monks; the splitting team; the phase | splits |
| H41c, their monks drawn to our split | `c18m.py` SR | holds | 817 | the same phases, their monks drawn and our main team with the job; the splitting team; the phase | splits, numbers at the main fight |
| H42, a res on the Aegis monk (with H11) | `c18r.py` DE | 6a no difference; 6b and 6c hold | 4,224 | a death with a res cast begun on him (90 s left, 20 s to the base res); his team; 20 s, H33's window | numbers at the main fight (the res, as H33) |
| Job 1: a backline monk's death by time down | `c12_j0d.py`'s pool (`j0_singles.json`) | holds past 60 s on price, from 30 s on deaths | 2,461 | a backline monk's single death; his team; 60 s | numbers at the main fight (the res, as H33) |

Job 1's other re-cuts change no pool that counts:
- **H25 by who holds** (a trade, leans) has the same spots as H25, which already counts.
- **H9 by snare** is too few as cut; H9 counts as filed.
- **H39** is no difference, so it does not count.
- **H22** stays too few.

**Of the fight (execution), counted apart, in a separate column:**

| pool | from | spots | the spot | the kind its spots fall in |
|---|---|---|---|---|
| H2c, H2 told by the damage | `h2_out`, attempts of 400+ (`c18_h2.py`'s run) | 10,282 | a kill attempt; the attacking team | numbers at the main fight |
| H40, the parts that hold | `c17_pool.json` and `c17_pool_wide.json` (`c17_h40.py`) | 4,813 attempts | a kill attempt in H40's pools; the attacking team | numbers at the main fight |
| Job 2's prots (h35-2) | `c13_out` (`c13.py`) | 31,667 | a kill attempt; the defending team, whose prots they are | numbers at the main fight |

**What they touch, before counting them.** Under C9's kinds, these three pools fall only on numbers decisions at the main fight. That is
the kind H2 and H12 were given. In their spots there are:
- 3.82 decisions a match: 35% of numbers decisions and 43% of numbers swing points;
- prots 2.87 a match, H2c 1.18, H40 0.48.

Most of those decisions are already covered: beyond the new decision headline they add 1.19 a match (3.0% of decisions, 2.4% of swing
points). Beyond that headline with whom to spike, they add 0.62 a match (1.6% and 1.2%). They are kept out of the decision figure below.

## The headline, before and after

| reading | decisions covered | a match | swing points under them |
|---|---|---|---|
| **before** (coverage-1's headline) | 37.0% | 14.6 | 28.2% |
| **after** (with H41a, H41b, H41c, H42 and the backline monk down) | **43.0%** | **17.0** | **34.1%** |
| after, H41a on the side with the job only | 41.8% | 16.6 | 33.3% |
| after, without H42 and the backline monk down | 41.7% | 16.5 | 33.2% |
| beside: whom to spike (H2, H12 on death penalty), as before | 8.4% | 3.3 | 7.3% |
| after, with whom to spike | 45.8% | 18.1 | 36.0% |
| **of the fight, apart** (H2c, H40, prots): in their spots | 9.6% | 3.8 | 9.2% |
| of the fight and whom to spike together | 13.2% | 5.2 | 11.2% |
| after, with whom to spike and of the fight | 47.4% | 18.7 | 37.2% |

### What each new pool adds beyond coverage-1's headline (a match)

| pool | numbers at the main fight | splits | all | share of decisions | share of all swing points |
|---|---|---|---|---|---|
| H41a | 1.05 | 0 | 1.05 | 2.7% | 2.0% |
| H41a, the side with the job only | 0.53 | 0 | 0.53 | 1.3% | 1.0% |
| H41b | 0 | 0.37 | 0.37 | 0.9% | 1.5% |
| H41c | 0.26 | 0.20 | 0.46 | 1.2% | 1.6% |
| H42 | 0.31 | 0 | 0.31 | 0.8% | 0.7% |
| a backline monk down (job 1) | 0.44 | 0 | 0.44 | 1.1% | 0.8% |
| of the fight: H2c | 0.48 | 0 | 0.48 | 1.2% | 0.9% |
| of the fight: H40 | 0.19 | 0 | 0.19 | 0.5% | 0.8% |
| of the fight: prots | 1.47 | 0 | 1.47 | 3.7% | 3.0% |

The new decision pools overlap one another: together they add 2.38 a match, less than the sum of the rows.

## By kind of moment, before and after (decisions a match; share of the kind's decisions; share of the kind's swing points)

| kind of moment | decisions a match | swing points a match | before: covered (share; of points) | after: covered (share; of points) | of the fight, apart: in spots (share; of points) |
|---|---|---|---|---|---|
| numbers at the main fight | 11.00 | 22.5 | 3.79 (34%; 40%) | **5.60 (51%; 56%)** | 3.82 (35%; 43%) |
| our own split, and splits | 7.17 | 23.6 | 4.20 (59%; 58%) | **4.76 (66%; 69%)** | 0 |
| the flag game | 7.04 | 10.5 | 4.04 (57%; 55%) | 4.04 (57%; 55%) | 0 |
| a team pinned | 2.63 | 3.0 | 0.48 (18%; 9%) | 0.48 (18%; 9%) | 0 |
| their boost coming | 2.67 | 3.0 | 0.41 (15%; 12%) | 0.41 (15%; 12%) | 0 |
| the opening | 3.75 | 2.6 | 0.01 (0%; 0%) | 0.01 (0%; 0%) | 0 |
| the base res | 1.98 | 2.3 | 0 | 0 | 0 |
| the Lord and the pit (28:00) | 0.22 | 1.5 | 0 | 0 | 0 |
| a push on a flagger | 3.11 | 1.5 | 1.70 (55%; 55%) | 1.70 (55%; 55%) | 0 |

With whom to spike added to "after", numbers at the main fight rises to 61% of its decisions and 65% of its swing points. With the fight's
pools too, it rises to 67% and 71%.

"Splits" is C9's one row: our own splits, their splits in our base, and the main team while a split is out. The plays file does not part
them, so C9's table has no separate row for "our own split".

## The largest holes left (decisions no counted call speaks to, after)

| kind of moment | uncovered decisions a match | uncovered swing points a match (before) | what sits there untested |
|---|---|---|---|
| numbers at the main fight | 5.40 | **9.9** (13.4) | H6's unpressed edges 2.14; H7 0.23 |
| splits | 2.41 | **7.2** (10.0) | H4b 0.10; H7 0.04 |
| the flag game | 3.00 | 4.7 (4.7) | H4b 0.15 |
| their boost coming | 2.26 | 2.7 (2.7) | nothing |
| a team pinned | 2.15 | 2.7 (2.7) | nothing |
| the opening | 3.75 | 2.6 (2.6) | H3 0.26 |
| the base res | 1.98 | 2.3 (2.3) | H18, H22: their spots begin at the res, after the play is told |
| the Lord and the pit | 0.22 | 1.5 (1.5) | nothing |
| a push on a flagger | 1.41 | 0.7 (0.7) | nothing |

- The new pools close part of the two largest holes, numbers and splits: 3.5 and 2.8 swing points a match less uncovered.
- The flag game, their boost coming, a team pinned, the opening, the base res and the Lord are untouched: no pool added since coverage-1
  speaks to them.
- After, the uncovered swing points are 34.3 a match. They lie mostly in numbers (9.9), splits (7.2) and the flag game (4.7).
- Spread across matches (after): the middle match has 41% of its decisions covered, the quarter points are 33% and 47%, and the extremes
  0% and 70%.

## The engine's own count: decisions carrying a `tested_call` on the development set

**How it was read.** I ran main's engine at C11's merge, 9e0ee9c8, on the development set: 82 matches, `moments.py all <file> --dev`, in
a scratch worktree, with the output kept outside the repository. Then I counted decisions with C9's unit and kinds
(`hypotheses-kit/c22/dev_tested.py` → `results/c22_dev_tested.txt` and `results/c22_dev_reading8.txt`).
- **The output agrees with C11's checks:** 6,936 plays, 1,624 of them with a `tested_call`, and `tested_call` on 79 records. It also
  stores `tested_dp` on 2,978 kill attempts and 1,511 deaths, and `tested_call` on 1,511 deaths.
- The run stopped three times on this machine: after each worker's fourth match, the worker replacement hung. Each time the same command
  took it up where it stopped, as `run_all` is built to do. This is a Windows fault in running it here, not in the engine.

**The count.** The development set holds 4,627 decisions, 56.4 a match (busier games than batch 18's 39.6). **1,624 decisions carry a
`tested_call`: 35.1%, 19.8 a match.**

| kind of moment | decisions a match | with a `tested_call` a match | share | the reading |
|---|---|---|---|---|
| numbers at the main fight | 15.52 | 7.83 | 50% | 7: a numbers edge and their monks' energy (H6), on the team up's play |
| splits | 10.73 | 5.37 | 50% | 1: the answer to a split (H24, H25), on the defender's play |
| a push on a flagger | 5.10 | 2.55 | 50% | 6: help for a pushed runner (H32), on the flagger-pushed play |
| the flag game | 10.78 | 3.24 | 30% | 5: our flag in, theirs on its way (H29) |
| the opening | 3.77 | 0.82 | 22% | 5, on the opening's flag plays |
| their boost coming | 3.89 | 0 | 0% | |
| a team pinned | 3.73 | 0 | 0% | |
| the base res | 2.46 | 0 | 0% | |
| the Lord and the pit | 0.44 | 0 | 0% | |

- **The three "50%" rows are exact by design.** Each such moment has one play for each team, and a reading stands on one of them: the team
  up for numbers, the defender for a split, the pushed runner's team for a push. The other team's decision at the same moment carries
  none.
- **Not on any play, so not in the 35.1%:**
  - reading 2 (up from kills at the stand, H34), on 79 numbers records;
  - reading 3 (the res, H33), on 1,511 deaths;
  - reading 4 (whom they spiked, H2, H12), on 2,978 kill attempts and the deaths;
  - reading 8 (after their cap, H31), 671 rows on the match's record. Matched by team and within 45 s as the coverage count does, its spots
    hold 214 flag decisions. 98 of those already carry a `tested_call`, so 116 are new. With them, 1,740 decisions (37.6%) are read by a
    tested call.

**Beside it, what the tests cover on the same matches.** 79 of the 82 matches are among batch 18's 1,007. On those 79, with batch 18's
plays:

| | share of decisions |
|---|---|
| tests cover, before (coverage-1) | 38.3% |
| tests cover, after | 44.9% |
| tests cover, after, with whom to spike | 47.2% |
| **the engine reads (`tested_call` on a play)** | **35.2%** |

By kind, tests cover (after) against what the engine reads:

| kind | tests cover | the engine reads |
|---|---|---|
| numbers | 50% | 51% |
| splits | 68% | 50% |
| a push on a flagger | 56% | 50% |
| the flag game | 57% | 30% |
| the opening | 0% | 22% |
| their boost coming | 17% | 0% |
| a team pinned | 14% | 0% |
| the base res | 0% | 0% |
| the Lord | 0% | 0% |

- The engine reads less than the tests cover in three places:
  - the flag game: reading 8 sits off the plays, and H30, H21, H1, H6b and H9 have no reading yet;
  - splits: H41b and H41c have no reading, and the attacker's side carries none;
  - their boost coming and a team pinned: H19, H21 and H4 have no reading.
- It reads more at the opening, because reading 5 stands on the opening's flag plays. The coverage count does not credit H29 there, since
  coverage-1 gave H29 the flag game only.
- The two counts use different matching. The coverage count matches a decision to a spot by team, second and kind. The engine marks the
  one play its reading stands on. So the two shares are close in meaning but not the same measure.

## Decided by Claude (overrule any)

- **H41a's spot.** Each 10 s main-fight sample where one side has the job by his ratios. The team row is counted whether it is the side with
  the job or the other side, since the hypothesis names who is expected to kill for both. The window is 20 s, the outcome's window. With
  only the side with the job: 41.8% instead of 43.0%.
- **H41b and H41c** go to the splitting team (the side whose split and main team the ratio is about), over the phase.
- **H42** is counted as a decision of the res, with H33's kind and window. It could be read as of the fight instead: whether a res gets off
  is execution. Without H42 and the backline monk down: 41.7%.
- **A backline monk's death by time down** (job 1, holds) is counted as a decision of the res, with a 60 s window. It is a death's cost more
  than a call; it adds 0.44 a match.
- **The three fight pools go to the team doing it:** the attackers for H2c and H40, the defenders for the prots.
