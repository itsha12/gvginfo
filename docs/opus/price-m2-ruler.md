# Measurement 2: is the price fair to each call? (the ruler) — results

Builder C (Opus), 3 December 2026, for Fable Analysis (`docs/fable/measurements-1.md`, measurement 2). Results only.

**What was run.** Batch 18 (Train batch 47206431538) stored no per-decision records: its artifacts hold the families' summaries
(`famparts-*/out/*_cases.json`, priced by the win model) and the plays file, not `cases.py usual ... all --json` nor the gate's output.
Both were run locally on main's `cases.py` (unchanged since 9c3300a, the run's commit), on batch 18's `plays.json.gz` and its series
(`winmodel_series.json.gz`, the held-out chance every 5 s), no stored reports: 3 minutes. Every case is priced by the win model
(`priced_by`: the win model). 21,062 decisions of 998 counted matches (`common.counted`; tests-only and henchman games out); a decision
whose match has no winner is left out. Scripts: the notes folder, `builder-c-scripts/` (`run_usual.py`, `m2m4.py`).

**How each cell is read.** said = the mean of the team's price (%) at that second; won = the share of those teams that won (%);
gap = won less said, in points, with a 90% range from drawing whole matches again (1,000 draws). "gap at call" is at the second of the
call; 30 to 180 s are seconds after it; "exchange's end" is the flag exchange's end (R-986, the record's `end.read`). A match that ends
inside a window stands at 100 or 0 there (`cases.priced`), so a long window's said moves toward won by construction. Flag kinds: the 15 s
read only (the one the report tells), the call split into "a runner sent" and "no runner yet" as the report does; their "call" second
is their runner's setting off (the play's anchor), so the windows are counted from there. A cell under 30 matches is "too few".

Stacked (c): a decision is stacked where another decision of the same team starts inside the window its report line reads (the
record's `window`). "clean / stacked" counts them; "stacked less clean" is the difference in the team's own result over that window
(win points, the report's window), with its range. "too few" there: under 30 matches on one side.

## (a), (b), (c) by kind and call: 195 cells read, 26 with a gap whose range is clear of nought

| kind | call | decisions | matches | said at call | won | gap at call | 30 s | 60 s | 90 s | 180 s | exchange's end | clean / stacked | stacked less clean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| flag run answered | no runner yet | 2691 | 738 | 54.1 | 54.3 | +0.2 (-0.9, +1.3) | +0.1 (-1.0, +1.1) | +0.4 (-0.5, +1.3) | +0.8 (-0.2, +1.9) | +0.8 (-0.1, +1.6) | +0.4 (-0.7, +1.6) | 530 / 1658 | -0.4 (-1.4, +0.5) |
| flag run answered | a runner sent | 762 | 343 | 50.9 | 52.6 | +1.7 (-0.7, +4.0) | +1.3 (-0.9, +3.7) | +1.6 (-0.7, +4.0) | +1.8 (-0.5, +4.3) | +1.0 (-1.3, +3.2) | +1.9 (-0.5, +4.4) | 172 / 572 | -0.6 (-2.1, +0.8) |
| run again | no runner yet | 760 | 400 | 48.6 | 46.8 | -1.8 (-4.0, +0.4) | -3.5 (-5.8, -1.3) | -2.0 (-4.1, +0.3) | -1.5 (-3.6, +0.7) | -1.8 (-3.8, +0.2) | -2.3 (-4.6, -0.1) | 235 / 515 | +1.1 (-0.5, +2.5) |
| run again | a runner sent | 616 | 266 | 48.5 | 51.0 | +2.5 (+0.7, +4.4) | +0.3 (-1.6, +2.1) | +1.2 (-0.6, +3.1) | +1.0 (-0.7, +2.8) | +0.9 (-0.7, +2.5) | +0.9 (-0.9, +2.8) | 137 / 478 | +0.5 (-1.4, +2.6) |
| flag in hand | capped before theirs got in | 137 | 101 | 40.8 | 38.7 | -2.2 (-7.4, +3.1) | -1.6 (-6.4, +3.2) | -0.5 (-5.0, +4.1) | +1.6 (-3.4, +6.6) | +0.2 (-4.6, +4.9) |  |  | too few |
| flag in hand | overcap at once | 73 | 59 | 67.4 | 61.6 | -5.7 (-14.9, +2.1) | -6.2 (-15.2, +1.6) | -6.4 (-15.5, +1.4) | -6.0 (-14.3, +1.1) | -5.3 (-12.4, +2.0) |  |  | too few |
| flag in hand | hold, not in position to overcap | 56 | 47 | 53.9 | 44.6 | -9.2 (-17.9, -0.9) | -8.3 (-16.9, -0.1) | -7.6 (-15.3, +0.9) | -6.2 (-13.8, +1.9) | -8.1 (-16.5, +0.5) |  |  | too few |
| boost 30 s away | run a flag | 1432 | 587 | 36.4 | 36.1 | -0.3 (-2.4, +1.8) | -0.4 (-2.7, +1.9) | -1.0 (-3.0, +1.2) | -0.9 (-3.0, +1.3) | -1.1 (-3.2, +0.8) |  | 955 / 477 | +1.6 (+0.7, +2.6) |
| boost 30 s away | send no flag | 1025 | 541 | 19.6 | 17.4 | -2.2 (-4.3, -0.0) | -0.7 (-2.7, +1.3) | -1.4 (-3.3, +0.8) | -1.1 (-3.2, +1.0) | -0.8 (-2.7, +0.9) |  | 812 / 213 | -1.6 (-2.8, -0.5) |
| numbers | stay and kill | 1668 | 748 | 74.2 | 77.9 | +3.7 (+2.1, +5.3) | +0.8 (-0.8, +2.2) | +0.9 (-0.5, +2.4) | +1.1 (-0.4, +2.4) | +0.6 (-0.7, +2.0) |  | 729 / 939 | -1.5 (-2.5, -0.7) |
| numbers | stay and fight | 1463 | 695 | 35.0 | 32.8 | -2.2 (-3.9, -0.5) | +0.5 (-1.1, +2.3) | +0.5 (-1.1, +2.2) | +0.3 (-1.3, +1.9) | +0.4 (-1.1, +1.9) |  | 714 / 749 | +2.7 (+1.6, +3.8) |
| numbers | fall to footmen | 414 | 321 | 33.0 | 30.7 | -2.3 (-4.9, +0.4) | +1.8 (-0.7, +4.2) | +0.8 (-1.7, +3.6) | -0.1 (-2.6, +2.5) | -0.9 (-3.3, +1.2) |  | 196 / 218 | +1.8 (-0.2, +3.9) |
| numbers | push into their base for NPCs | 388 | 311 | 85.7 | 89.7 | +4.0 (+1.7, +6.3) | +2.0 (-0.1, +3.9) | +2.2 (+0.2, +4.3) | +2.2 (+0.3, +4.3) | +1.8 (+0.1, +3.5) |  | 167 / 221 | -2.4 (-4.2, -0.8) |
| numbers | retreat to the pit | 217 | 197 | 12.1 | 9.2 | -2.8 (-5.6, +0.2) | -1.4 (-4.0, +1.2) | -1.5 (-4.2, +1.2) | -1.4 (-4.1, +1.3) | +0.0 (-2.1, +2.4) |  | 179 / 38 | +1.3 (-1.6, +3.9) |
| numbers | run a flag for a backup | 167 | 145 | 61.4 | 66.5 | +5.1 (+0.6, +9.7) | -0.0 (-4.6, +4.1) | -0.0 (-4.4, +4.7) | -0.1 (-4.6, +4.0) | +0.3 (-3.6, +4.4) |  | 79 / 88 | +2.3 (-0.8, +5.2) |
| numbers | fall back and reset | 131 | 124 | 74.8 | 72.5 | -2.2 (-6.6, +1.7) | -3.5 (-7.8, +1.1) | -4.0 (-7.8, -0.0) | -3.8 (-7.9, +0.3) | -3.5 (-7.5, +0.1) |  |  | too few |
| main fight, split out | stay and kill | 927 | 458 | 48.9 | 49.2 | +0.3 (-1.6, +2.4) | -1.5 (-3.5, +0.4) | -1.0 (-3.2, +1.0) | -0.6 (-2.6, +1.4) | -0.5 (-2.4, +1.4) |  | 338 / 589 | -0.1 (-1.3, +1.2) |
| main fight, split out | stay and fight | 922 | 458 | 52.5 | 53.1 | +0.7 (-1.5, +2.9) | +2.1 (-0.2, +4.3) | +2.0 (-0.2, +4.1) | +1.0 (-1.1, +3.3) | +1.4 (-0.3, +3.3) |  | 421 / 501 | +1.7 (+0.4, +3.0) |
| main fight, split out | collapse on the split | 433 | 288 | 52.4 | 49.9 | -2.5 (-5.7, +0.6) | -2.5 (-5.7, +0.6) | -2.8 (-5.9, +0.4) | -2.9 (-5.9, +0.0) | -2.3 (-5.2, +0.5) |  | 199 / 234 | -0.3 (-2.4, +1.8) |
| main fight, split out | bring players back from the split | 264 | 204 | 59.8 | 58.0 | -1.8 (-5.4, +1.7) | -2.1 (-5.4, +1.3) | -2.9 (-6.0, +0.5) | -2.9 (-6.3, +0.2) | -3.1 (-6.3, -0.3) |  | 105 / 159 | +3.0 (+1.0, +5.1) |
| main fight, split out | send more on the split | 257 | 198 | 50.7 | 54.1 | +3.4 (-1.1, +7.7) | +3.6 (-0.6, +8.0) | +3.0 (-0.8, +6.9) | +2.9 (-1.1, +6.7) | +1.9 (-1.9, +5.5) |  | 129 / 128 | +2.4 (-0.1, +5.1) |
| main fight, split out | fall to footmen | 244 | 180 | 52.1 | 49.2 | -2.9 (-6.9, +0.9) | -0.7 (-4.6, +3.0) | -1.1 (-4.7, +2.4) | -2.1 (-5.8, +1.7) | -1.2 (-5.1, +2.5) |  | 105 / 139 | +3.3 (+0.7, +6.0) |
| main fight, split out | pull a defender back to the main fight | 219 | 164 | 43.1 | 42.9 | -0.2 (-4.6, +4.4) | -1.2 (-5.2, +2.9) | -1.0 (-5.2, +3.3) | -0.4 (-4.6, +3.5) | -0.7 (-4.2, +3.0) |  | 99 / 120 | +0.8 (-1.9, +3.5) |
| main fight, split out | run a flag for a backup | 188 | 149 | 43.8 | 46.8 | +3.0 (-1.3, +7.0) | +2.9 (-1.4, +7.4) | +2.8 (-1.5, +7.4) | +3.9 (-0.0, +8.1) | +3.5 (-0.6, +7.7) |  | 51 / 137 | -1.9 (-5.0, +0.9) |
| main fight, split out | push into their base for NPCs | 144 | 122 | 68.2 | 68.1 | -0.2 (-5.4, +5.0) | -0.4 (-5.5, +4.8) | -0.5 (-5.8, +4.5) | +1.2 (-4.0, +6.0) | +1.8 (-2.5, +6.2) |  | 68 / 76 | -2.2 (-5.9, +1.4) |
| main fight, split out | fall back and reset | 132 | 114 | 53.3 | 53.0 | -0.2 (-5.8, +5.2) | +0.2 (-5.7, +5.2) | +0.7 (-4.8, +6.2) | +2.0 (-3.4, +6.9) | +0.6 (-4.0, +5.3) |  | 40 / 92 | +3.5 (-1.6, +8.5) |
| main fight, split out | retreat to the pit | 52 | 46 | 27.5 | 32.7 | +5.2 (-5.2, +15.6) | +6.1 (-4.7, +17.5) | +7.1 (-3.2, +17.6) | +6.2 (-3.4, +15.3) | +4.1 (-3.6, +12.2) |  |  | too few |
| answer to a split | a defender on his way | 518 | 353 | 59.4 | 59.3 | -0.1 (-2.9, +2.6) |  | -1.1 (-3.8, +1.4) | -1.0 (-3.9, +1.7) | -0.9 (-3.3, +1.2) |  | 195 / 323 | -1.1 (-2.7, +0.5) |
| answer to a split | mirror | 432 | 264 | 48.1 | 49.8 | +1.7 (-0.9, +4.5) |  | +0.1 (-2.5, +2.7) | +0.2 (-2.4, +3.0) | +0.5 (-1.9, +3.0) |  | 149 / 283 | -0.3 (-2.1, +1.1) |
| answer to a split | nobody coming | 416 | 296 | 55.3 | 50.2 | -5.1 (-8.2, -1.9) |  | -5.5 (-8.8, -2.4) | -4.5 (-7.1, -2.1) | -4.0 (-6.7, -1.3) |  | 179 / 237 | -0.5 (-2.5, +1.5) |
| answer to a split | one defender, not a monk | 378 | 239 | 53.9 | 56.3 | +2.4 (-1.1, +5.8) |  | +2.6 (-1.0, +5.6) | +2.3 (-1.0, +5.7) | +1.1 (-2.4, +4.2) |  | 164 / 214 | -1.1 (-2.6, +0.4) |
| answer to a split | fewer than the split | 355 | 230 | 51.2 | 52.7 | +1.4 (-2.1, +4.9) |  | -0.5 (-4.1, +3.0) | -0.2 (-3.5, +3.3) | -0.1 (-3.5, +3.2) |  | 152 / 203 | +0.7 (-1.0, +2.4) |
| answer to a split | one defender | 345 | 257 | 53.0 | 53.3 | +0.3 (-4.1, +4.6) |  | -1.0 (-5.2, +3.5) | -1.5 (-5.5, +2.6) | -1.8 (-5.3, +1.7) |  | 144 / 201 | -0.7 (-2.8, +1.3) |
| answer to a split | add one | 247 | 188 | 44.9 | 48.6 | +3.6 (+0.3, +7.3) |  | +3.4 (+0.1, +7.2) | +3.1 (-0.3, +6.6) | +2.8 (-0.3, +6.1) |  | 106 / 141 | +1.0 (-1.5, +3.3) |
| answer to a split | one defender, a monk | 232 | 181 | 51.0 | 49.1 | -1.9 (-5.7, +2.4) |  | -3.2 (-7.1, +0.8) | -2.6 (-6.6, +1.3) | -3.1 (-6.3, +0.1) |  | 96 / 136 | +1.0 (-1.1, +3.1) |
| answer to a split | the whole team | 114 | 87 | 50.2 | 42.1 | -8.1 (-15.0, -1.1) |  | -8.1 (-14.3, -1.0) | -8.0 (-15.1, -1.1) | -5.1 (-11.0, +0.7) |  | 42 / 72 | -1.3 (-4.4, +2.3) |
| answer to a split | a collapse | 110 | 94 | 47.3 | 43.6 | -3.6 (-8.9, +1.6) |  | -4.8 (-9.9, +0.3) | -4.4 (-9.9, +0.7) | -2.9 (-7.7, +1.9) |  | 43 / 67 | +0.6 (-2.3, +3.5) |
| answer to a split | two or more extra | 75 | 67 | 43.3 | 46.7 | +3.4 (-3.3, +10.0) |  | +1.7 (-5.1, +8.1) | +1.4 (-5.4, +7.8) | +3.3 (-3.6, +10.1) |  |  | too few |
| answer to a split | two monks | 40 | 36 | 39.5 | 45.0 | +5.5 (-2.8, +13.8) |  | +3.6 (-4.2, +11.0) | +2.4 (-6.0, +11.2) | +5.8 (-1.2, +12.9) |  |  | too few |
| before their base res | stayed through the res | 1815 | 806 | 84.3 | 85.1 | +0.8 (-0.4, +2.0) |  | +1.9 (+0.8, +3.0) | +1.7 (+0.7, +2.8) | +0.6 (-0.4, +1.5) |  | 957 / 858 | -0.1 (-0.8, +0.7) |
| before their base res | left before the res | 121 | 101 | 65.2 | 66.1 | +0.9 (-4.4, +5.7) |  | +0.7 (-4.6, +5.6) | +0.6 (-4.0, +5.2) | +0.0 (-4.6, +4.5) |  | 42 / 79 | -2.5 (-5.8, +1.0) |

Too few (under 30 matches): flag in hand: put down before theirs got in (11 decisions, 11 matches); flag in hand: in position, hold (3 decisions, 3 matches); numbers: trade with a split (28 decisions, 28 matches); numbers: push their flagger (13 decisions, 13 matches); main fight, split out: push their flagger (14 decisions, 14 matches); main fight, split out: trade with a split (13 decisions, 13 matches).

## (c) The pairs

20,530 decisions with a window read; 11,607 stacked (57%). Pairs (this kind ← a decision of that kind starting inside its window),
largest first: answer to a split ← main fight 841; flag run answered ← main fight 802; flag run answered ← answer to a split 720;
main fight ← main fight 675; numbers ← leaving before the res 661; flag run answered ← numbers 657; main fight ← flag run answered 577;
numbers ← answer to a split 550; flag run answered ← flag run answered 541; answer to a split ← flag run answered 526; numbers ← numbers
523; main fight ← answer to a split 503; numbers ← flag run answered 501; numbers ← boost 492; flag run answered ← boost 475; 47 further
pairs from 392 down to 4 (all in `m2.txt` beside the scripts).

## The worked case: MBP v Crew, 18:46 (https://gvg.report/report/b2611ae9-afb9-5829-a97a-a9b81a7afc56#map, MBP won)

MBP's chance (%) from Crew's runner setting off at 18:46; the decisions of both teams that start in the window:

| decision (team, kind, call) | at call | 30 s | 60 s | 90 s | 120 s | 150 s | 180 s | its report window |
|---|---|---|---|---|---|---|---|---|
| MBP, flag run answered, no runner by 15 s (read 15) | 71.8 | 83.0 | 39.5 | 28.7 | 35.9 | 39.1 | 72.2 | exchange's end +90 s (Crew's flag in, MBP's runner stopped): 28.7 |
| MBP, main fight, bring players back from the split | 71.8 | 83.0 | 39.5 | 28.7 | 35.9 | 39.1 | 72.2 | 90 s: -43.1 |
| Crew, main fight, stay and fight (Crew's chance) | 28.2 | 17.0 | 60.5 | 71.3 | 64.1 | 60.9 | 27.8 | 60 s: +32.3 |
| Crew, numbers 19:14, stay and kill (Crew's) | 24.7 | 54.6 | 67.7 | 60.8 | 55.1 | 16.4 | 0.0 | 60 s: +42.9 |
| Crew, flag run answered 19:29, no runner (Crew's) | 17.0 | 60.5 | 71.3 | 64.1 | 60.9 | 27.8 | 0.0 | exchange's end +60 s: 71.3 |

- MBP's flag answer and its main-fight call share one window and one result (-43.1); its report window holds Crew's numbers decision
  (19:14) and Crew's own flag answer (19:29); MBP lost four players and 1.0 flag of lead in it. Both of MBP's lines are stacked.
- Read at 60 or 90 s or at the exchange's end, the call stands at 29 to 40%; read at 180 s at 72%, the match won by MBP. The like
  spots' usual for the flag answer: no runner -2 (-5.1 to +1.1), a runner sent -2 (-5.0 to +0.2), "about the same".

## Five fresh: the five calls with the largest clear gap (one window each), two decisions of each

1. A flag in hand, "hold, not in position to overcap", at the call: -9.2 (-17.9 to -0.9), 56 decisions, 47 matches.
   MBP v chic, MBP at 4:05 (47%, lost): https://gvg.report/report/c778418a-3163-5ef9-a423-dbbe9d1421e2#map ·
   Book v Crew, Book at 12:18 (62%, won): https://gvg.report/report/6aaa0f6d-da4e-5666-a036-7527fc7bd9d4#map
2. The answer to a split, "the whole team", at the call: -8.1 (-15.0 to -1.1), 114 decisions, 87 matches.
   hook v Book, hook at 25:52 (11%, lost): https://gvg.report/report/1bfe590c-110e-5a8b-a7e2-aa4ac1b00abe#map ·
   GW크 v DUM, DUM at 2:58 (5%, lost): https://gvg.report/report/a69f8a0b-7826-5d31-a801-392ce171fae3#map
3. The answer to a split, "nobody coming", at 60 s: -5.5 (-8.8 to -2.4), 416 decisions, 296 matches.
   Book v Crew, Book at 3:22 (91%, won): https://gvg.report/report/9f2fdfc4-bd56-5d4f-ad53-3be3dce85955#map ·
   NwAy v push, NwAy at 4:30 (97%, won): https://gvg.report/report/01b33948-f343-5576-a691-0578c5554ac9#map
4. Numbers after kills, "run a flag for a backup", at the call: +5.1 (+0.6 to +9.7), 167 decisions, 145 matches.
   Apes v Crew, Crew at 0:58 (81%, won): https://gvg.report/report/be26222b-29e4-54f7-af6e-f37b6a277c34#map ·
   BcS v Men, Men at 0:10 (96%, won; a numbers decision at 0:10 is worth a look in itself): https://gvg.report/report/18c6363b-f37c-574c-aa78-ba86e6f72fdb#map
5. Numbers after kills, "fall back and reset", at 60 s: -4.0 (-7.8 to -0.0), 131 decisions, 124 matches.
   One v TFS, One at 10:30 (99%, won): https://gvg.report/report/a7f806a4-2905-5851-a82c-b306ca3dac97#map ·
   hold v Book, hold at 2:38 (66%, won): https://gvg.report/report/6e122b16-23f8-52d1-aee1-4e52ae9e6d03#map
(The time is the decision's second; for a split, the split's crossing.)
