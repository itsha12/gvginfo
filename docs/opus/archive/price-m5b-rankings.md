# The price against Denning's rankings, set 1 (measurement 5, second part)

Builder A, 3 December 2026. Documents only: no engine change, no trial, no Train batch.

**Basis.** The same as the first part (`docs/opus/price-m5-rankings.md`): batch 18's series (run 47206431538), each team's held-out win chance every 5 s over the 1,007 counted matches. His orders are in `docs/fable/rankings-1.md`, marked before he saw any result. Item 4 he did not rank, so it is skipped.

**The form.** The move is the named team's price from t−1 s to 20 s and 60 s after; won less said is its result (100 or 0) less the price just before; 90% ranges from drawing whole matches again; under 30 matches is "too few". Each step of his order is a paired test: agree or disagree when the range is wholly on one side, cannot tell when it crosses 0. Orders 5, 6 and 11 are states, tested on the price's level then with the share won beside it. Cases of one match and team closer than 30 s (60 s for order 6) count once; order 5 takes one a match a kind. Readings come from the stored replays through the engine's code at the run's commit; only the one marked "known only afterwards" looks past the moment. One real case a kind is shown; a second is in the local `m5b_tables.md`.

**Result by order** (his window, or the widened one where his was too thin): agree 1 (order 11, 17:00–25:00); partly agree 3 (orders 1, 6 and 7 widened); cannot tell 5 (orders 2, 3, 5, 8, 10); too few 1 (order 9). Over the twenty steps tested, 6 agree, 2 disagree, 12 cannot tell; 3 more steps had too few cases.
## 1. A pit NPC lost at about 10:00 (least bad first: footman, knight, archer, Bodyguard)
For the team that loses the NPC, 7:00–13:00. Knights, archers and the Bodyguard are counted in the pit only; footmen come from the engine's list.

| Kind | Cases (matches) | Move at 20 s | Move at 60 s | Won less said | No Lord death in 60 s: 20 s, 60 s |
|---|---|---|---|---|---|
| A. a footman | 434 (247) | +0.2 [−0.7, +1.1] | +0.3 [−0.9, +1.5] | +2.5 [−0.7, +5.4] | +0.3, +0.4 (232 m) |
| B. a knight | 533 (323) | −4.1 [−4.9, −3.3] | −3.8 [−4.6, −2.8] | −4.0 [−6.1, −2.0] | −4.4, −4.7 (286 m) |
| C. a pit archer | 440 (291) | −2.7 [−3.5, −2.0] | −3.4 [−4.4, −2.6] | −5.1 [−7.2, −3.2] | −3.4, −4.0 (234 m) |
| D. the Bodyguard | 287 (273) | −2.0 [−2.8, −1.2] | −2.9 [−3.8, −2.0] | −2.4 [−4.0, −0.6] | −2.0, −1.8 (103 m) |

**Steps:** Footman to knight: agree, +4.4 [+3.3, +5.3] at 20 s; Knight to archer: disagree at 20 s, −1.4 [−2.1, −0.5]: the knight costs more. At 60 s, cannot tell; Archer to Bodyguard: cannot tell, −0.7 [−1.8, +0.2]. The widened window, 5:00–15:00, gives the same verdicts.
Real case: Team v Apes, 8:35, a knight, 77 → 68. https://gvg.report/report/f4c0236f-a002-5267-a665-c25e208b12ab#map
## 2. A boost lands at about −30 against morale even (the −30 boost worth more)
Morale is the team's sum over its players, read 5 s before.

| Kind | Cases (matches) | Move at 20 s | Move at 60 s | Won less said |
|---|---|---|---|---|
| A. morale −45 to −15 | 256 (224) | −0.8 [−1.6, +0.1] | −1.1 [−2.4, +0.3] | −1.6 [−5.0, +2.1] |
| B. morale at nought | 536 (526) | −1.0 [−1.4, −0.6] | −1.3 [−1.9, −0.8] | −1.0 [−3.2, +1.0] |

**Steps:** A against B, cannot tell, +0.3 [−0.7, +1.2]. The price prices a boost at the capture, two minutes earlier (measurement 1), so the landing cannot show what a boost is worth. The capture is the moment to test; no new reading is needed for it.
Real case: Book v Men, 7:35, Book at −22, 7 → 4. https://gvg.report/report/8761c13a-c756-54ac-abb2-6f9d6278eb2f#map
## 3. Two up at the stand: the base res 100 s away against the rest (100 s the better)
A death at the stand that leaves the killers exactly 2 up. The res is the table's res_in; the price is the team ahead's.

| Kind | Cases (matches) | Move at 20 s | Move at 60 s | Won less said |
|---|---|---|---|---|
| A. res 85–115 s away | 77 (55) | +7.7 [+4.8, +10.6] | +6.1 [+3.5, +8.8] | +13.3 [+6.3, +20.7] |
| B. res 10–75 s away | 216 (152) | +5.6 [+4.4, +6.9] | +4.4 [+2.8, +5.8] | +5.3 [+1.1, +9.7] |
| (60 s / 20 s, not ranked) | 104 (83) / 82 (67) | +6.8 / +4.5 | +5.9 / +3.0 | +6.4 / +1.6 |

**Steps:** A against B, cannot tell, +2.0 [−1.0, +5.0] at 20 s. It leans his way, and A's teams won 13 points more often than the price said.
Real case: RACK v hold, 8:12, hold, 63 → 81. https://gvg.report/report/e13c2198-c0f1-5b0d-a527-d4cccf82d086#map
## 5. A Lord damage lead of 1,000 (best first: at 27:30, at 26:00, at 20:00)
The lead comes from gvg.report's Lord record, where both teams were observed. The test is on the price's level.

| Kind | Cases (matches) | Chance then | Won % | Won less said | Move at 60 s |
|---|---|---|---|---|---|
| 700–1,300 ahead, numbers within one: A / B | 27 / 29 | too few | | | |
| C. at 20:00 | 38 (38) | 74 [67, 82] | 79 [68, 89] | +4.8 [−2.8, +12.1] | −1.5 [−4.3, +0.9] |
| relaxed (500–1,500, within two, ±45 s): A | 38 (38) | 81 [74, 88] | 84 [74, 94] | +3.0 [−3.2, +8.5] | +2.3 [−3.7, +7.7] |
| relaxed B | 52 (52) | 75 [69, 81] | 79 [69, 88] | +3.5 [−4.9, +11.4] | +6.3 [−0.1, +11.9] |
| relaxed C | 62 (62) | 79 [74, 84] | 79 [70, 87] | +0.1 [−6.2, +6.3] | −1.4 [−3.4, +0.4] |

**Steps (relaxed):** A to B: the chance is +5.8 [−2.9, +15.1], cannot tell; B to C: the chance is −3.5 [−10.7, +3.2], cannot tell. The 60 s move does agree, +7.7 [+1.7, +13.3].
Real case: One v cope, 26:46, cope, 82 → 98. https://gvg.report/report/fabafc13-44f1-5d83-a24a-1736de28d346#map
## 6. Three damage and a monk at their Lord, their help 60 s away (best first: Lord alone, Bodyguard only, knights dead, pit full)
The engine's at-the-Lord reading: 3+ damage and 1+ monk there, help 45–80 s away, nobody at home. The price is the attackers'.

| Kind | Cases (matches) | Chance then | Won % | Won less said | Move at 60 s |
|---|---|---|---|---|---|
| A. the Lord alone | 161 (160) | 98 [97, 99] | 99 [98, 100] | +1.4 [+0.2, +2.6] | +1.4 [+0.2, +2.6] |
| B. only the Bodyguard | 10 (10) | too few | | | |
| C. both knights dead | 147 (147) | 98 [97, 98] | 100 [100, 100] | +2.5 [+1.9, +3.2] | +2.4 [+1.8, +3.1] |
| D. the pit full | 31 (31) | 89 [81, 96] | 94 [85, 100] | +4.3 [−2.5, +11.4] | +7.1 [+2.3, +13.0] |

**Steps:** A to C: cannot tell, +0.4 [−0.7, +1.4]; C to D: agree, +8.2 [+1.8, +16.2]. With one defender at home allowed, won % agrees too. These moments are near-certain wins already.
Real case: hold v Fun, 2:56, Fun into a full pit, 82 → 91, lost. https://gvg.report/report/7cb3ef17-7a51-54de-aa0f-2b41f2bd6f9e#map
## 7. Their runner 30 s out, their boost 40 s away (best first: our flag 20 s out, snarer on him, snarer at stand, snarer dead)
They hold the stand with their flag in hand. A snarer has a chase snare on the bar (from skills.json; self-slows and Return left out). "On him" and "at the stand" are distances read from the replay. Kinds are taken in turn.

| Kind | Cases (matches) | Move at 20 s | Move at 60 s | Won less said |
|---|---|---|---|---|
| boost in 30–50 s, runner 20–40 s: A. our flag ≤25 s out | 271 (218) | +1.3 [+0.6, +2.0] | +0.9 [−0.1, +1.8] | −0.4 [−5.0, +3.7] |
| same window, B / C / D | 6 / 7 / 9 | too few | | |
| widened (boost 20–70 s, runner 15–60 s, within 1,500): A | 1,089 (491) | +1.0 [+0.7, +1.3] | +0.9 [+0.3, +1.5] | +0.6 [−2.1, +3.2] |
| B. our snarer near their runner | 52 (37) | +0.5 [−1.0, +2.2] | −1.8 [−4.1, +0.6] | −7.4 [−14.8, −0.1] |
| C. our snarer at the stand | 42 (38) | −4.2 [−7.9, −1.3] | −3.1 [−8.0, +1.2] | −9.0 [−19.0, +2.2] |
| D. our snarer(s) dead | 34 (31) | +0.1 [−1.5, +1.9] | −0.7 [−3.2, +1.2] | +2.7 [−4.1, +10.9] |

**Steps (widened):** A to B: agree at 60 s, +2.7 [+0.2, +5.0]; B to C: agree at 20 s, +4.8 [+1.6, +8.7]; C to D: disagree at 20 s, −4.4 [−8.4, −1.1]: a snarer at the stand reads worse than a dead one.
Real case: Crew v hook, 8:01, Crew's snarer at the stand, 56 → 70. https://gvg.report/report/a25402e0-f61f-5ca3-a2d2-3983344acb8a#map
## 8. Who is dead for the next 60 s (worst first: monk ≈ runner whose flag is returned, then mesmer, then frontliner)
These are deaths with the base res 60 s or more away. "Runner" means he died carrying and his team did not take the flag up within 30 s. That stands in for "returned"; the return itself is not read.

| Kind | Cases (matches) | Move at 20 s | Move at 60 s | Won less said | No Lord death: 20 s, 60 s |
|---|---|---|---|---|---|
| A. a frontliner (no Death Pact Signet) | 1,606 (663) | −3.6 [−4.1, −3.1] | −4.1 [−4.7, −3.5] | −4.1 [−5.3, −2.8] | −4.0, −4.3 |
| B. a midline Mesmer | 1,641 (762) | −3.9 [−4.4, −3.5] | −4.2 [−4.7, −3.6] | −4.6 [−6.2, −3.2] | −4.5, −4.3 |
| C. the runner, flag not taken up | 148 (137) | −4.3 [−5.5, −3.3] | −4.5 [−5.9, −3.4] | −3.8 [−7.6, −0.4] | −4.5, −4.7 |
| D. a backline monk | 3,053 (920) | −3.8 [−4.2, −3.4] | −4.5 [−5.1, −4.0] | −4.3 [−5.2, −3.5] | −4.7, −4.6 |
| (a Dervish with Death Pact Signet) | 536 (315) | −4.5 [−5.2, −3.8] | −4.4 [−5.2, −3.7] | −5.3 [−7.5, −3.1] | −4.9, −4.2 |

**Steps:** every step cannot tell at 20 s: +0.4 [−0.1, +0.8], +0.4 [−0.6, +1.6] and −0.5 [−1.7, +0.6]. The price charges about 4 points for any 60 s death, whoever dies.
Real case: DMG v One, 12:46, One's monk dies carrying, 95 → 88. https://gvg.report/report/72ebd5c9-6d13-5b0c-ae98-298cb0375e12#map
## 9. Both our backline monks under 10 energy (less bad: they are 2 down; worse: their monk dead with a res ready)
**Too few.** The engine's energy model (the middle of least and most) shows a team's two lowest monks both under 10 at 22 readings in 14 matches, and under 30 at 634 readings in 207 matches. With his conditions added, no case is left at any cut-off; the nearest is one, at HC v Men, 21:21.
## 10. A split of two in our base at 12:00 (best first: mirror, one monk, one non-monk, nobody home)
The engine's split plays of two, starting 9:00–15:00, priced for the defenders. The play's list of who split sometimes names one player or three.

| Kind | Cases (matches) | Move at 20 s | Move at 60 s | Won less said |
|---|---|---|---|---|
| A. two defend | 151 (110) | −0.7 [−1.9, +0.3] | +0.5 [−1.2, +2.1] | −1.6 [−7.3, +4.1] |
| B. one monk | 38 (33) | +0.4 [−0.8, +1.8] | −0.7 [−2.7, +1.3] | +5.8 [−5.5, +16.8] |
| C. one non-monk | 76 (64) | +0.2 [−0.8, +1.2] | −1.0 [−3.0, +1.0] | +0.2 [−7.2, +7.4] |
| D. nobody home | 68 (61) | +1.0 [−0.5, +2.4] | −0.0 [−1.5, +1.4] | −7.1 [−14.8, +0.0] |

**Steps:** every step cannot tell, here and with the start at 6:00–18:00 or at any time (690 / 185 / 389 / 344 cases). The price barely moves when a split of two arrives.
Real case: MBP v Team, 11:32, one defender, 40 → 43. https://gvg.report/report/598c342f-ec89-513e-a0df-0b09c1d51cea#map
## 11. A team held in its own base from 20:00 (best first: 1,000 ahead on Lord damage, level, 1,000 behind)
The engine's held-in plays, with the lead from gvg.report's Lord record. In 18:30–21:30, A and C have too few matches (24 and 22), so the window is widened to 17:00–25:00.

| Kind | Cases (matches) | Chance then | Won % | Won less said | Move at 60 s |
|---|---|---|---|---|---|
| A. 700+ ahead | 97 (58) | 57 [50, 65] | 60 [48, 71] | +2.8 [−7.1, +13.1] | +5.2 [+2.6, +7.8] |
| B. level (within 300) | 288 (146) | 20 [16, 24] | 16 [12, 21] | −3.5 [−8.0, +0.7] | +0.7 [−0.4, +1.8] |
| C. 700+ behind | 78 (51) | 10 [6, 14] | 12 [5, 20] | +1.7 [−3.7, +8.2] | +2.1 [+0.8, +3.4] |

**Steps:** A to B: agree on the chance (+37.2 [+29.2, +46.2]), on won % and on the move; B to C: agree on the chance (+10.0 [+4.8, +15.1]); won % cannot tell.
Real case: NwAy v SKT, 21:44, SKT, level, 20 → 54, won. https://gvg.report/report/457b3a21-b67f-5164-a70d-adfd73423fcf#map
## Each "depends on": held in the stored data? Does splitting change the result?
A split is made only where each side has 30 matches or more; differences are at 60 s.

| Order | Depends on | Held? | Split result |
|---|---|---|---|
| 3 | monk counts | yes | res 10–75 s: −0.1 [−3.2, +3.1], no change; res 100 s: too few |
| 3 | the res kept down | only afterwards (still 2 up to the res) | res 10–75 s: +1.2 [−1.8, +4.4], no change; res 100 s: too few |
| 3 | how many are down | yes | 290 of 293 cases are 8 against 6: too few to split |
| 7 | they have a snare | bars yes; snarers' places only in this scratch pass | A: +1.3 [−0.8, +3.4], no change; B–D: too few |
| 8 | who carries the res | yes (res skill on the bar) | no change for frontliner, mesmer, runner; monks almost never carry one (18) |
| 8 | where the team is | yes (zone of the death) | **changes:** a death at home costs about 2 less (frontliner +1.8, mesmer +2.3, monk +1.9, each range above 0) |
| 8 | a split out | yes (split plays) | **changes for a monk:** with their split out it costs 2.8 more [1.2, 4.5]; frontliner and mesmer no change |
| 8 | a flag returned | in hand yes; the return itself no | (it is kind C) |
| 8 | behind on flags | yes (flag lead) | **changes for a monk, against his reasoning:** behind costs 1.5 less [0.3, 2.9] (less chance left to lose) |
| 9 | the fight's place; how many are in it | positions yes, no reading of the fight's place; fight groups yes | no cases (energy) |
| 9 | NPC pressure, boosts coming, DP, prot or other monk | yes | no cases |
| 9 | builds (defensive skills) | partly (role names, the spike flag) | no cases |
| 9 | their res can be interrupted | **no** (interrupt attempts sit unread in the extras) | no cases |
| 9 | the energy itself | **too coarse** (22 readings under 10) | — |
| 10 | who is split | yes (role names) | two monks: too few; damage and a monk, and two elementalists: cannot tell |
| 10 | monk and mesmer against two elementalists | yes | 3 cases against 107: too few |

**Readings the engine lacks, for Fable Analysis:** energy near the floor (order 9); a snarer's place (order 7); a flag truly returned (order 8); whether a res can be interrupted (order 9); defensive builds (order 9); and, for order 2, the boost valued at its capture (a different moment, not a new reading).

**Scripts** (local, in `.claude/discussion/measure-scripts/`; copies in the shared notes folder under `builderA-scripts`): `ex6.py` (NPCs, who is at the Lord, snarers, energy, carriers), `ex7.py` (bars), `m5b.py` with `m5core.py` (the tables), `m5b_out.txt`.
