# Measurement 5: does the price order moments as Denning does? (Builder A, 3 December 2026)

Directions: `docs/fable/measurements-1.md`, measurement 5, with his four orders as listed there (paraphrased in each title). Batch 18 (Train
batch 47206431538), stored data only. Scripts (outside the repository): `.claude/discussion/measure-scripts/` `ex.py`, `ex2.py`, `ex5.py`
(each death and its circumstances, read from the stored replays with the engine's GameState and Scoreboard, engine code as at 9c3300a3),
`mlib.py`, `m5.py`. What batch 18's artifacts hold: listed at the top of `docs/opus/price-m1-timing.md`; the execution artifact holds the
reading by kind of play, not each death, so every death was read from the replays.

**Basis.** The series' 1,007 counted matches; winner from `data/matches`. A case is one event (a death, a knight's death) of the team it
happens to. Its price: that team's chance at the reading just before (the 5 s grid), then 20 s after (R-985's time for a death) and 60 s
after; past the end, 100 or 0. **Move** = later chance less the one before (negative = it cost the team). **Won less said** = the team's
result (100 or 0) less the chance just before. Ranges: 90%, 1,000 draws of whole matches. Under 30 matches: "too few". **His order, step
by step**: the next kind's cost less this kind's (cost = minus the move), drawn on the same matches; "agree" = the range above 0, "disagree" =
below 0, else "cannot tell". The last column repeats the moves without the cases where either Lord dies within 60 s (the match ends).

**How each kind was picked** (choices of mine, for Fable Analysis to check): a backline monk is told by his bar (`common.monk_kind`). Order 1:
the monk's death, seconds to the next res or since the last (the stored res clock with the match's offset). "A res ready and him in reach" = a
living ally carrying a resurrection skill (name list in `ex.py`) within 1,250 of him at his death, who cast none in the 45 s before (the
skill's own recharge is not read). "In the enemy base at 45%" = the hall's zone at his death is the enemy base or pit and his death penalty
before it 45% or more. Order 2: the death that completes the profile, morale 1.5 s after; the strict form (nobody else under death penalty)
has 580 cases of spread, 2 of a Warrior at 45% and 4 of a monk: too few, so the relaxed form below. Order 3: "pressed" = the other backline
monk took 300 damage or more in the 5 s before (my threshold); hexed = a hex on him at that second. Order 4: the team losing the knight;
"close" = the killers' chance 20 to 80% just before; Lord damage from the scoreboard (both observed). The narrow windows of the order as
given (4:00 to 8:00, 16:00 to 20:00, 25:00 to 27:30, killers 25 to 75%) leave 18:00 at 26 matches and 26:00 at 9 to 11: too few; the
widened windows follow. A knight dies when the enemy is in his pit, so every knight kind shares that circumstance; the kinds differ in the clock and the score.

**Order 1: a backline monk dies near the base res (his order of cost: A least, C, B, D most)**

| Kind | Cases (matches) | Move at 20 s | Move at 60 s | Won less said | Without a Lord death in 60 s: 20 s, 60 s |
|---|---|---|---|---|---|
| A. 5-15 s before the res | 532 (386) | -1.1 [-1.8, -0.4] | -1.3 [-2.2, -0.4] | -3.3 [-4.9, -1.8] | -1.3 [-2.3, -0.3], -1.3 [-2.5, -0.1] (330 m) |
| C. 5-15 s after, a res skill unused 45 s on a living ally within 1,250 | 142 (131) | -2.9 [-4.2, -1.6] | -3.0 [-4.6, -1.4] | -5.3 [-8.7, -2.1] | -3.7 [-5.2, -2.0], -3.6 [-5.6, -1.4] (106 m) |
| B. 5-15 s after, no res in reach, not in the enemy base at 45% | 247 (187) | -3.6 [-4.9, -2.5] | -4.0 [-5.6, -2.6] | -2.7 [-5.0, -0.4] | -3.3 [-4.3, -2.3], -3.3 [-4.6, -1.8] (130 m) |
| D. 5-15 s after, in the enemy base at 45%+ death penalty | 1 (1) | too few | | |

His order, step by step (the next kind's cost less this one's, 90% range): A to C: 20 s +1.8 [+0.4, +3.2] agree; 60 s +1.7 [-0.0, +3.4] cannot tell | C to B: 20 s +0.7 [-0.9, +2.5] cannot tell; 60 s +1.0 [-1.1, +3.3] cannot tell | B.->D. too few.
- A. Book v hold, 7:52, hold: hold 7 Monk, stand, morale -43 to -58; chance 11, 10 at 20 s, 12 at 60 s. https://gvg.report/report/5e048e82-5096-54d7-a22b-bba4f491614d#map
- A. Crew v Book, 9:50, Crew: Crew Prot, own pit, morale 10 to 10; chance 1, 0 at 20 s, 0 at 60 s. https://gvg.report/report/5f669829-a4ef-5231-a224-3ad1fdc73f99#map
- C. One v DUM, 8:13, One: One 7 Monk, stand, morale 0 to -15; chance 99, 96 at 20 s, 97 at 60 s. https://gvg.report/report/db72bb2e-5e12-58e2-a238-a311cf008f37#map
- C. Crew v Team, 2:06, Crew: Crew 7 Monk, backside, morale 0 to -15; chance 42, 39 at 20 s, 37 at 60 s. https://gvg.report/report/e7a93c30-8c9d-527f-a080-465c38c75136#map
- B. Book v TFS, 6:07, Book: Book 7 Monk, stand, morale 0 to -15; chance 67, 64 at 20 s, 25 at 60 s. https://gvg.report/report/397a1568-406b-5f47-ac44-bab6782a68a1#map
- B. Crew v hdm, 8:14, Crew: Crew 7 Monk, backside, morale 0 to -15; chance 5, 1 at 20 s, 1 at 60 s. https://gvg.report/report/26ba6a2d-768d-504d-ace8-19241884f21c#map
- D. hook v Crew, 24:14, hook: hook 8 Monk, enemy base, morale -54 to -60; chance 10, 5 at 20 s, 2 at 60 s. https://gvg.report/report/fae27012-dd9a-5d52-a821-89a22a89d957#map

**Order 1 with the 'after' window widened to 5-105 s (any time but the last 15 s before the next res); A as above**

| Kind | Cases (matches) | Move at 20 s | Move at 60 s | Won less said | Without a Lord death in 60 s: 20 s, 60 s |
|---|---|---|---|---|---|
| A. 5-15 s before the res | 532 (386) | -1.1 [-1.8, -0.4] | -1.3 [-2.2, -0.4] | -3.3 [-4.9, -1.8] | -1.3 [-2.3, -0.3], -1.3 [-2.5, -0.1] (330 m) |
| C. 5-105 s after, a res skill unused 45 s on a living ally within 1,250 | 1592 (697) | -3.7 [-4.1, -3.3] | -3.7 [-4.3, -3.2] | -3.9 [-5.1, -2.6] | -4.4 [-5.0, -3.9], -3.8 [-4.4, -3.1] (594 m) |
| B. 5-105 s after, no res in reach, not in the enemy base at 45% | 3277 (938) | -2.6 [-3.0, -2.2] | -3.2 [-3.8, -2.7] | -3.3 [-4.3, -2.5] | -3.1 [-3.6, -2.5], -2.1 [-2.7, -1.5] (699 m) |
| D. 5-105 s after, in the enemy base at 45%+ death penalty | 13 (8) | too few | | |

His order, step by step (the next kind's cost less this one's, 90% range): A to C: 20 s +2.6 [+1.7, +3.4] agree; 60 s +2.5 [+1.4, +3.5] agree | C to B: 20 s -1.1 [-1.6, -0.6] disagree; 60 s -0.5 [-1.2, +0.1] cannot tell | B.->D. too few.
- D. Fun v DRKN, 7:02, DRKN: DRKN Prot, enemy base, morale -45 to -60; chance 1, 1 at 20 s, 1 at 60 s. https://gvg.report/report/95cbff6a-1440-50cd-afb0-30ba9c87aab5#map
- D. hook v Crew, 25:10, hook: hook 8 Monk, enemy base, morale -60 to -60; chance 2, 2 at 20 s, 2 at 60 s. https://gvg.report/report/fae27012-dd9a-5d52-a821-89a22a89d957#map

**Order 2, relaxed: the same death penalty spread or on one player (the death that makes the profile; team 45-60% in all; his order: A least, B, C most)**

| Kind | Cases (matches) | Move at 20 s | Move at 60 s | Won less said | Without a Lord death in 60 s: 20 s, 60 s |
|---|---|---|---|---|---|
| A. a third (or fourth) player to 15%, nobody above 15%, team 45-60% in all | 614 (560) | -2.0 [-2.7, -1.4] | -1.3 [-2.1, -0.5] | -1.7 [-3.6, +0.1] | -2.0 [-2.7, -1.4], -1.0 [-1.9, -0.3] (542 m) |
| B. a Warrior to 45%, at most one other at 15% | 6 (6) | too few | | |
| C. a backline monk to 45%, at most one other at 15% | 25 (23) | too few | | |

His order, step by step (the next kind's cost less this one's, 90% range): A.->B. too few | B.->C. too few.
- A. Dz v Team, 4:08, Dz: Dz Air Ele; team death penalty [-15, -15, -15]; chance 32, 30 at 20 s, 34 at 60 s. https://gvg.report/report/e56d2a28-d1c7-5905-a062-a402a5612478#map
- A. chic v ohno, 3:11, chic: chic 7 Monk; team death penalty [-15, -15, -15]; chance 3, 1 at 20 s, 2 at 60 s. https://gvg.report/report/36324033-17d1-5c4f-aec6-529c6826c51a#map
- B. GW크 v DUM, 12:58, GW크: GW크 Warrior 2; team death penalty [-45, -15]; chance 80, 70 at 20 s, 81 at 60 s. https://gvg.report/report/f4960f8e-effd-55a9-a538-a9f17c63e1db#map
- B. Team v Book, 6:06, Book: Book Warrior; team death penalty [-45]; chance 22, 14 at 20 s, 11 at 60 s. https://gvg.report/report/cbf7d54b-9a84-54d2-afd7-6672ae762c25#map
- C. Dz v One, 8:04, One: One 7 Monk; team death penalty [-43]; chance 5, 1 at 20 s, 1 at 60 s. https://gvg.report/report/ec92867f-c951-5299-a1de-3ba47e08bd9d#map
- C. Apes v Team, 10:53, Apes: Apes Prot; team death penalty [-45, -15]; chance 10, 7 at 20 s, 9 at 60 s. https://gvg.report/report/51e3dd35-03b1-5cc3-afb9-08d363872074#map

**Order 3: a death with the base res 40-60 s off, 12:00-16:00 (his order: A least, B, C most)**

| Kind | Cases (matches) | Move at 20 s | Move at 60 s | Won less said | Without a Lord death in 60 s: 20 s, 60 s |
|---|---|---|---|---|---|
| A. a Warrior | 47 (45) | -0.2 [-1.6, +1.6] | -0.0 [-1.7, +2.0] | +1.0 [-4.7, +8.0] | -0.9 [-2.4, +0.6], -0.0 [-1.9, +2.2] (31 m) |
| B. a backline monk, the other(s) free | 100 (78) | -2.0 [-3.3, -0.7] | -2.3 [-4.5, +0.0] | -6.1 [-10.4, -1.0] | -3.3 [-5.5, -1.4], -1.8 [-4.8, +1.4] (47 m) |
| C. a backline monk, another hexed or taking 300+ damage in 5 s | 24 (21) | too few | | |

His order, step by step (the next kind's cost less this one's, 90% range): A to B: 20 s +1.8 [-0.2, +3.9] cannot tell; 60 s +2.3 [-0.7, +5.3] cannot tell | B.->C. too few.

**Order 3: a death with the base res 40-60 s off, any time (his order: A least, B, C most)**

| Kind | Cases (matches) | Move at 20 s | Move at 60 s | Won less said | Without a Lord death in 60 s: 20 s, 60 s |
|---|---|---|---|---|---|
| A. a Warrior | 425 (307) | -2.8 [-3.6, -2.0] | -2.6 [-3.6, -1.6] | -3.3 [-5.5, -0.7] | -3.9 [-5.1, -2.7], -2.8 [-4.2, -1.3] (220 m) |
| B. a backline monk, the other(s) free | 756 (481) | -3.7 [-4.7, -2.9] | -3.5 [-4.7, -2.5] | -3.6 [-5.4, -1.9] | -4.6 [-5.9, -3.5], -2.4 [-3.8, -1.1] (345 m) |
| C. a backline monk, another hexed or taking 300+ damage in 5 s | 255 (205) | -1.9 [-2.8, -0.9] | -2.2 [-3.6, -0.9] | -5.3 [-8.7, -2.4] | -2.3 [-3.9, -1.0], +0.2 [-1.3, +1.7] (130 m) |

His order, step by step (the next kind's cost less this one's, 90% range): A to B: 20 s +0.8 [-0.3, +2.2] cannot tell; 60 s +0.9 [-0.6, +2.6] cannot tell | B to C: 20 s -1.8 [-3.1, -0.5] disagree; 60 s -1.3 [-3.0, +0.5] cannot tell.
- A. 옷옷옷옷 v cope, 1:10, cope: cope Hammer, res in 50 s; chance 4, 1 at 20 s, 2 at 60 s. https://gvg.report/report/5aa871bd-42b5-56f6-a193-2c6c4dea3fee#map
- A. Book v fM, 17:17, fM: fM Warrior 1, res in 43 s; chance 3, 0 at 20 s, 0 at 60 s. https://gvg.report/report/6f5f7713-b39b-5642-ae11-2c597edf9cf6#map
- B. Crew v BcS, 17:10, BcS: BcS 7 Monk, res in 50 s; chance 7, 3 at 20 s, 8 at 60 s. https://gvg.report/report/3dd84ec7-29f5-578d-a7ad-42a272bff049#map
- B. Dz v cope, 23:19, cope: cope 7 Monk, res in 41 s; chance 7, 3 at 20 s, 10 at 60 s. https://gvg.report/report/8684826a-4ce8-59cb-a5f9-d7bf81307491#map
- C. GW크 v DUM, 11:10, DUM: DUM 7 Monk, res in 50 s; chance 3, 2 at 20 s, 2 at 60 s. https://gvg.report/report/a69f8a0b-7826-5d31-a801-392ce171fae3#map
- C. Dz v hook, 7:03, hook: hook 7 Monk, res in 57 s; chance 3, 1 at 20 s, 3 at 60 s. https://gvg.report/report/e96a75b6-1fe4-5fe9-acda-5baaf44a5116#map

**Order 4: a knight killed, widened windows; the cost to the team that loses him (his order: A least, B most)**

| Kind | Cases (matches) | Move at 20 s | Move at 60 s | Won less said | Without a Lord death in 60 s: 20 s, 60 s |
|---|---|---|---|---|---|
| A. 3:00-9:00, killers 20-80% | 202 (133) | -11.9 [-13.6, -10.1] | -13.8 [-16.3, -11.4] | -15.1 [-20.9, -9.3] | -11.8 [-13.7, -9.8], -14.3 [-16.4, -12.2] (127 m) |
| B. 15:00-21:00, killers 20-80% | 68 (49) | -6.8 [-9.7, -4.1] | -10.1 [-13.6, -6.4] | -15.6 [-24.6, -6.5] | -7.1 [-9.9, -4.5], -9.2 [-12.3, -6.3] (47 m) |

His order, step by step (the next kind's cost less this one's, 90% range): A to B: 20 s -5.0 [-8.4, -1.8] disagree; 60 s -3.7 [-8.1, +0.8] cannot tell.
- A. hdm v HC, 5:56, HC: HC's knight; killers' chance 29; killers' Lord damage lead 0; chance 71, 60 at 20 s, 32 at 60 s. https://gvg.report/report/28447c4a-7cc6-5db5-ac7c-aa2bcc23c62c#map
- A. Book v Fun, 3:20, Fun: Fun's knight; killers' chance 38; killers' Lord damage lead 0; chance 62, 50 at 20 s, 32 at 60 s. https://gvg.report/report/0fa9dabf-c930-5951-af44-57c47abe58c4#map
- B. Book v cope, 16:01, cope: cope's knight; killers' chance 79; killers' Lord damage lead 0; chance 21, 14 at 20 s, 9 at 60 s. https://gvg.report/report/3953ce4a-faf6-5484-aa75-0b2ab0671b52#map
- B. NwAy v Men, 17:08, Men: Men's knight; killers' chance 45; killers' Lord damage lead 0; chance 55, 47 at 20 s, 46 at 60 s. https://gvg.report/report/506102ee-ef94-5ecf-a485-c1c836193322#map

**Order 4 at 26:00, widened windows (his order: C least, D most)**

| Kind | Cases (matches) | Move at 20 s | Move at 60 s | Won less said | Without a Lord death in 60 s: 20 s, 60 s |
|---|---|---|---|---|---|
| C. 24:30-27:45, killers 2,000+ behind on Lord damage | 15 (12) | too few | | |
| D. 24:30-27:45, killers 20-80%, Lord damage within 1,500 | 24 (17) | too few | | |

His order, step by step (the next kind's cost less this one's, 90% range): C.->D. too few.
- C. True v Crew, 26:00, Crew: Crew's knight; killers' chance 4; killers' Lord damage lead -7408; chance 96, 96 at 20 s, 98 at 60 s. https://gvg.report/report/394418d7-fc05-54b5-a5a1-6c883819fe18#map
- C. cope v hold, 27:02, hold: hold's knight; killers' chance 2; killers' Lord damage lead -4017; chance 98, 98 at 20 s, 98 at 60 s. https://gvg.report/report/3b9c897a-99fb-59ed-ad6f-1c2ae0348745#map
- D. Dz v Team, 27:14, Dz: Dz's knight; killers' chance 38; killers' Lord damage lead 1008; chance 62, 60 at 20 s, 100 at 60 s. https://gvg.report/report/e56d2a28-d1c7-5905-a062-a402a5612478#map
- D. Team v hold, 24:35, hold: hold's knight; killers' chance 79; killers' Lord damage lead 0; chance 21, 21 at 20 s, 7 at 60 s. https://gvg.report/report/c1fb82ff-3538-5a02-a2d4-3ab9d54765d8#map
