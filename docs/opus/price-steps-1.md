# Price steps with no death near (2026-12-05)

Read only, on stored batch 18 data: the 1,007 counted matches, the batch's stored held-out price series, fold models and tables, and main's engine
code at b4d882f6.
- Nothing was fitted into the engine, nothing ran on GitHub, and no term was added.
- Specified by Fable Analysis 17 from the Men finding in `docs/opus/resigns-1.md`, and read by it; measured by Opus Builder C15.
- Scripts and outputs are kept beside the session notes, not in the repository (`hypotheses-kit/`):
  - scripts: `c15_steps.py` (`LEFT=0` gives the same count with no 90 s rule), `c15_steps_read.py`;
  - output: `results/c15_steps_read.txt`.
- No report line is proposed here. A figure here is a count, not advice.

## The count's rules

- **A step:** one 5 s move of the stored series, the price as it stands, of 15 points or more.
- **No death on either team** (`c4_res_out`) from 10 s before the step's start to 5 s after its end.
- **90 s or more of the match left** (`Moments.over`).
- **Counted once a match-step,** on the team whose price fell.

## How the carrier is told

1. Take the fold model's own score for every term (`ebm.eval_terms`) at the step's two readings, for both teams.
2. A term's part of the move is its change for the team that fell, less its change for the team that rose. The price sets the two teams' log
   odds against each other.
3. Each term's part goes to the inputs inside it whose value changed in the step, shared equally if several did. A pair term whose other half is
   blank and unchanged goes wholly to the input that moved.
4. An input's part is the sum of what it receives. **The carrier is the input with the largest part in the direction of the fall.**
5. "Through pairs whose Lord half is blank": the share of `morale_certain_diff`'s part that came from its pairs with `aggr_diff`,
   `lord_hp_gr_diff`, `lord_guard` or `lord_damage_diff` while that half is blank at the step.

**The check on Men** (https://gvg.report/report/8a3b4cf2-14f1-5d62-a313-2a78eb0b8c98#map, 4:20 to 4:25, 47.9 points). The step falls inside
the last 90 s, so it is out of the count and was run with the rule off.
- The two teams' log odds set against each other move by -10.22.
- The carrier is `morale_certain_diff` with -9.47 (93%), and -8.84 of that comes through blank-Lord pairs.
- Its terms: Lord health & morale certain -3.53; aggressiveness & morale certain -3.02; the Lord's guard & morale certain -2.51; morale certain
  alone -0.64.
- Seen from Men alone, these are the -2.00, -2.28, -1.09 and -0.40 given in resigns-1.md. cope's mirror adds the rest.

## 1. The count

**450 steps in 206 matches** (512 with the 90 s rule off).

| size (points) | steps | started 40 to 60 | started elsewhere |
|---|---|---|---|
| 15 to 25 | 404 | 165 | 239 |
| 25 to 40 | 40 | 14 | 26 |
| over 40 | 6 | 1 | 5 |

The team that fell lost in 244 of the 450.

## 2. What carried them

| carrier | steps | of them over 25 points | mean share of the move |
|---|---|---|---|
| health_diff | 116 | 1 | 55% |
| knights_diff | 58 | 6 | 69% |
| lord_health_diff | 49 | 7 | 69% |
| stand | 38 | 0 | 37% |
| pit_pressure_diff_smooth | 30 | 2 | 58% |
| **morale_certain_diff** | **21** | **8** | 72% |
| monk_energy_diff | 17 | 0 | 42% |
| fight_half | 16 | 0 | 37% |
| no_res_dead_diff, down_diff_s | 12 each | 1 each | 44%, 72% |
| flag_lead | 11 | 1 | 45% |
| lord_damage_diff | 10 | 2 | 69% |
| monks_alive_diff | 9 | 3 | 51% |
| alive_after_res_diff, archers_diff, aggr_diff | 8 each | 6, 0, 3 | |
| fourteen others | 1 to 6 each | | |

- The small steps are mostly health and the fight (health_diff, fight_half, monk energy).
- The large ones are NPCs, the Lord, the base res and the certain boost.
- `morale_certain_diff`'s terms move the price at all in 103 of the 450.

## 3. The certain-boost steps (21)

There are two different kinds:

| | steps | size, middle | minute | the boost landed for the team that rose | the team that fell lost |
|---|---|---|---|---|---|
| **through blank-Lord pairs** (over half of the part; 81 to 93%) | **9** | **46 points** | 1:35 to 6:40, all | 6, each 16 to 41 s after the step | 7 |
| morale certain with its Lord half read (0% through blank pairs) | 12 | 17 points | 2:05 to 24:15 | 11, 4 to 43 s after | 8 |

**All nine through blank-Lord pairs come in the first seven minutes.** The Lord inputs are blank there, so the step is about 46 points where the
same input with its Lord half read moves about 17. Each of the nine is listed in `results/c15_steps_read.txt` and below.

**Right, early and abrupt, or wrong:**
- **Right but early and abrupt (6 of 9).** The boost landed 16 to 41 s later and the team that fell lost.
  - OG at 2:05 (https://gvg.report/report/22415c15-10a8-50a4-af4f-3bb410464703#map), 57% less 46.
  - RACK at 3:10 (45cf6756), 29% less 27.
  - Dz at 3:40 (7ed2ef4f), 66% less 57.
  - Dz at 3:30 (a921418b), 30% less 25.
  - RACK at 6:40 (https://gvg.report/report/af756cd3-e7c6-5ef2-a156-826ef30ca698#map), 62% less 46.
  - Crew at 1:35 (https://gvg.report/report/eafab982-95ef-528a-ada9-c5012b5c100b#map), 66% less 64.
- **Wrong (2 of 9): the boost never landed and the team that fell won.** Both sit in matches where the price swung one way, then back:
  - https://gvg.report/report/7ed2ef4f-dcb8-5652-ac78-9b8807c0be9b#map: cope 95% falls 61 points at 3:35, then Dz 66% falls 57 at 3:40.
    Morale certain goes 65 → -15 → -65 across the two steps.
  - https://gvg.report/report/0a683b06-f139-5649-aea9-1b60ab4037e1#map: hold 36% falls 35 at 2:20, then HC 99% falls 44 at 2:40.
- **The ninth** (hold at 2:20 in 0a683b06): the boost did not come within 125 s (it came 663 s later), but hold lost.
- **The other twelve** are smaller and mostly right. In 11 the boost landed, within 4 to 43 s, and the team that fell lost in 7 of those 11. In
  the 12th (hook, 0e2a7988) no boost came and hook lost.
- **Reversals:** 3 of the 21 certain-boost steps were turned back by an opposite step of 15 points or more within 30 s, against 62 of all 450.

## 4. H38's falls

- **25 of H38's 366 falls start with such a step** (one inside the fall's first 15 s, on its team). Three of them are carried by
  `morale_certain_diff`.
- **H38's ten largest "nothing seen" falls:**

| fall | step | carried by |
|---|---|---|
| Men 4:20 (50 s before the end) | 4:25, 48 points, in the last 90 s | morale_certain_diff, 93% through blank-Lord pairs |
| Book 27:25 (40 s before the end) | 27:30, 33 points, in the last 90 s | lord_reach |
| Fun 24:45 | 24:50, 29 points | alive_after_res_diff (the base res) |
| DMG 26:10 | 26:15, 26 points | aggr_reach (aggressiveness at 28:00) |
| hdm 26:50, HC 27:50, One 26:40, DUM 15:00, Book 8:55, BcS 18:15 | none: no single 5 s step of 15 points without a death near | |

- **Only Men's is a certain-boost step,** and it is in the last 90 s, outside this count's rule.
- Three are steps on the Lord, aggressiveness and the base res near 28:00.
- **The other six are not one step.** Four of them end within 90 s of the match's end.

## 5. The twenty largest

1. https://gvg.report/report/eafab982-95ef-528a-ada9-c5012b5c100b#map, 1:30 to 1:35. Crew 66% less 64. morale_certain_diff (96%), 15 → -65, 90%
   through blank-Lord pairs. Crew lost.
2. https://gvg.report/report/7ed2ef4f-dcb8-5652-ac78-9b8807c0be9b#map, 3:30 to 3:35. cope 95% less 61. morale_certain_diff (80%), 65 → -15, 86%
   blank. cope won.
3. same match, 3:35 to 3:40. Dz 66% less 57. morale_certain_diff (91%), 15 → -65, 86% blank. Dz lost.
4. https://gvg.report/report/22415c15-10a8-50a4-af4f-3bb410464703#map, 2:00 to 2:05. OG 57% less 46. morale_certain_diff (86%), 0 → -80, 86%
   blank. OG lost.
5. https://gvg.report/report/af756cd3-e7c6-5ef2-a156-826ef30ca698#map, 6:35 to 6:40. RACK 62% less 46. morale_certain_diff (89%), -15 → -95, 81%
   blank. RACK lost.
6. https://gvg.report/report/0a683b06-f139-5649-aea9-1b60ab4037e1#map, 2:35 to 2:40. HC 99% less 44. morale_certain_diff (92%), 65 → -15, 90%
   blank. HC won.
7. https://gvg.report/report/349561f3-e4e3-5107-a161-0fdcd4f4dc55#map, 16:05 to 16:10. BcS 72% less 38. alive_after_res_diff (55%). Lost.
8. https://gvg.report/report/81d780f4-dc31-596a-af9d-ca7d23b6425b#map, 4:05 to 4:10. Crew 75% less 38. knights_diff (46%). Lost.
9. https://gvg.report/report/b547337a-ad89-5dfd-a180-75e4df97f78b#map, 4:15 to 4:20. 옷옷옷옷 75% less 37. knights_diff (35%). Won.
10. https://gvg.report/report/01b3c945-db73-5ed2-ad0a-7573b855ef58#map, 2:40 to 2:45. Crew 59% less 37. lord_health_diff (82%). Won.
11. https://gvg.report/report/8a2a19fe-35d3-5ea2-aa13-1b987fec2bee#map, 23:55 to 24:00. 戦戦戦戦 83% less 37. aggr_diff (89%). Won.
12. https://gvg.report/report/457b3a21-b67f-5164-a70d-adfd73423fcf#map, 21:55 to 22:00. NwAy 78% less 37. monks_alive_diff (57%). Lost.
13. https://gvg.report/report/a491d469-6397-5630-ae5f-c781f6a04caa#map, 9:55 to 10:00. cope 91% less 36. monks_alive_diff (53%). Won.
14. https://gvg.report/report/53621cc6-df66-5bc0-a0cf-cd8481899982#map, 3:55 to 4:00. DUM 53% less 36. monks_alive_diff (44%). Lost.
15. https://gvg.report/report/0a683b06-f139-5649-aea9-1b60ab4037e1#map, 2:15 to 2:20. hold 36% less 35. morale_certain_diff (97%), 15 → -65, 90%
    blank. hold lost.
16. https://gvg.report/report/6acf4b9e-51f6-5596-a208-d4ebaf5e2539#map, 23:50 to 23:55. True 81% less 32. lord_damage_diff (65%). Won.
17. https://gvg.report/report/8cf10244-9bc2-51a1-a550-173cd254ef7c#map, 18:00 to 18:05. HC 46% less 31. lord_health_diff (80%). Lost.
18. https://gvg.report/report/029c0e7c-f732-5f44-ab2d-b41a6cd0b2d7#map, 25:55 to 26:00. Men 46% less 31. alive_after_res_diff (67%). Lost.
19. https://gvg.report/report/6acf4b9e-51f6-5596-a208-d4ebaf5e2539#map, 23:15 to 23:20. Apes 49% less 30. alive_after_res_diff (68%). Lost.
20. https://gvg.report/report/b2611ae9-afb9-5829-a97a-a9b81a7afc56#map, 9:55 to 10:00. Crew 56% less 30. no_res_dead_diff (35%). Lost.

## Cautions

1. **The carrier is a sharing rule,** not the model's own explanation. A pair whose two halves both change is split equally between them.
2. **"Boost landed" uses C4's capture list** (`c4lib.boosts`: every 120 s of holding since a capture), and caps with no player are missing
   (R-969).
3. **One step is counted once,** on the team that fell. The other team's mirror is in the attribution, not in the count.

For the next fit of the price: the certain boost read through pairs whose Lord half is blank moves a level game about 46 points in one step, 9 times in 1,007 matches, all before 6:40; two of the nine were wrong.
