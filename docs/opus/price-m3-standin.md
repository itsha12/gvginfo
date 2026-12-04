# Measurement 3: which change moved batch 18's family tests (Builder D, 3 December 2026)

The question (`docs/fable/measurements-1.md`, measurement 3): batch 18 read 10 family tests "worse" against round 1's 4. Two
things changed at once: the price (from the stand-in to the win model, R-981) and round 2's readings. Here batch 18's own
plays are priced by the stand-in, so the price is the only thing that differs between the last two columns, and the
readings (with the five matches fewer) are the only thing that differs between the first two.

## How it was done

- **Batch 18 on the stand-in (new):** the plays file of Train batch 47206431538 (artifact `families`, 1,007 counted
  matches, 58,362 plays) through the five families that carry held-out tests (`cases.py test | numbers | main-fight |
  splits | opening ... --prices stand-in`), run locally with batch 18's own engine (commit 9c3300a, the run's commit), no
  reading run, nothing on main changed. Each report said "Prices: the stand-in's". The stand-in is fitted as the engine
  always fits it: by fold, from those plays, without each match's group.
- **Batch 18 on the win model:** the report files batch 18 committed (9b4ac0a9; identical to the artifact's `famparts`
  files). The learning report's line "priced by the stand-in" is stale wording: the reports' logs say "the win model's
  held-out chance of winning (1007 trained matches)".
- **Round 1 on the stand-in:** the report files of round 1's Train batch (520e4085, 1,012 counted matches, engine
  d92859c), the 18/28/4/10 of `docs/opus/prices-compared-2026-12-01.md`.
- The tests are read out of the files with `learning.family_tests` (copied, unchanged); the published tallies of both
  committed runs come out exactly. Each cell: the effect in win points of matching the advice against not matching it,
  its 90% range from drawing whole matches again, and the verdict (n.c.d. = no clear difference; too few = under 30
  cases on a side). The last column: the cases where the advice was clear, with the matches they come from, in each
  column. Which cases count as "clear advice" depends on the price (the like spots are compared on it), so the counts
  differ between the prices too.

## The counts

| | better | no clear difference | worse | too few to call |
|---|---|---|---|---|
| Round 1, stand-in | 18 | 28 | 4 | 10 |
| Batch 18, stand-in | 18 | 28 | 4 | 10 |
| Batch 18, win model | 13 | 33 | 10 | 4 |

- **The readings (round 1 to batch 18, both on the stand-in):** 10 tests change their verdict, both ways, and the totals
  come out the same: 3 better to n.c.d., 3 n.c.d. to better, 2 n.c.d. to worse, 1 too few to n.c.d., 1 worse to n.c.d.,
  1 worse to too few. The eight that move between read verdicts have a range's end within 1.2 points of nought in both
  columns; the other two move with the count of cases on a side.
- **The price (batch 18, stand-in to win model):** 29 tests change their verdict: 8 better to n.c.d., 2 better to worse,
  3 n.c.d. to better, 7 n.c.d. to worse, 2 too few to better, 4 too few to n.c.d., 3 worse to n.c.d.
- **Batch 18's 10 worse tests on the win model, on the stand-in:** 2 better, 7 no clear difference, 1 worse. The one that
  stays worse is a split of three players, 60 s on (worse in all three columns: -2.2, -2.4, -2.9).
- **The flag tests named in the question** ("their run, our answer read at 30 s" and "run again"): on the stand-in none of
  the nine is worse in batch 18 (three are better: read at 30 s, 60 s on and 90 s on, +1.2 each; run again read 30 s
  after the cap, 90 s on, +2.4). On the win model seven of them are worse, from -1.9 to -16.0. The one flag test the readings moved is "run
  again read 15 s after our cap, 60 s on": +1.5 better in round 1, -0.2 no clear difference in batch 18 on the stand-in.
- **The stand-in's four worse in batch 18:** a split of three, 60 s on; down at the main fight with our split out, 180 s
  on (-4.7); up at the main fight with our split out, 180 s on (-5.7; worse in round 1 too); the opening's first flag,
  hand on or keep, at 8:00 (-7.5; -7.0 n.c.d. in round 1).
- For reference, round 1's plays on the win model (the old code's models, run 46704346309): 10 better, 41 no clear
  difference, 4 worse, 5 too few.

## The 60 tests

| Test | Round 1, stand-in | Batch 18, stand-in | Batch 18, win model | clear cases (matches): r1 / b18 stand-in / b18 win model |
|---|---|---|---|---|
| **Flag** | | | | |
| their boost 30 s away, every case, 90 s on | +6.4 (+5.0 to +7.7) better | +6.4 (+5.1 to +7.8) better | +3.0 (+1.0 to +4.9) better | 1529 (669) / 1652 (689) / 1044 (527) |
| their boost 30 s away, without the flag only held at home, 90 s on | +7.6 (+6.3 to +8.9) better | +7.6 (+6.1 to +8.6) better | +4.2 (+2.0 to +6.3) better | 1333 (623) / 1442 (645) / 926 (489) |
| their boost 30 s away, every case, 180 s on | +7.8 (+5.7 to +10.3) better | +8.3 (+6.0 to +10.5) better | +4.5 (+1.6 to +7.4) better | 1217 (561) / 1353 (589) / 964 (493) |
| their boost 30 s away, without the flag only held at home, 180 s on | +9.7 (+7.0 to +12.2) better | +10.0 (+7.3 to +12.2) better | +5.8 (+2.5 to +8.9) better | 1062 (521) / 1185 (547) / 865 (467) |
| their run, our answer read at 15 s, 60 s on | +1.3 (+0.5 to +1.9) better | +1.0 (+0.2 to +1.7) better | +0.8 (-0.5 to +1.9) n.c.d. | 1274 (524) / 1463 (556) / 1348 (477) |
| their run, our answer read at 15 s, 90 s on | +1.0 (-0.1 to +1.9) n.c.d. | +0.9 (+0.0 to +1.9) better | +0.7 (-1.0 to +2.5) n.c.d. | 1209 (514) / 1397 (547) / 1229 (461) |
| their run, our answer read at 15 s, 180 s on | +1.7 (-0.3 to +3.5) n.c.d. | +1.5 (-0.1 to +3.1) n.c.d. | +2.5 (+0.6 to +4.4) better | 1091 (482) / 1299 (529) / 1309 (490) |
| their run, our answer read at 30 s, 60 s on | +0.8 (+0.0 to +1.7) better | +1.2 (+0.4 to +1.9) better | +0.8 (-0.6 to +2.2) n.c.d. | 944 (448) / 1078 (502) / 1019 (465) |
| their run, our answer read at 30 s, 90 s on | +0.9 (-0.2 to +2.0) n.c.d. | +1.2 (+0.0 to +2.3) better | -2.0 (-3.5 to -0.5) WORSE | 908 (446) / 1063 (489) / 942 (446) |
| their run, our answer read at 30 s, 180 s on | +2.3 (+0.5 to +4.1) better | +1.1 (-0.5 to +2.7) n.c.d. | -1.9 (-3.8 to -0.1) WORSE | 928 (462) / 1044 (483) / 921 (438) |
| our flag just in, theirs still coming: run again, read 15 s after our cap, 60 s on | +1.5 (+0.3 to +2.6) better | -0.2 (-1.2 to +0.6) n.c.d. | -3.4 (-5.8 to -0.7) WORSE | 643 (282) / 583 (279) / 543 (256) |
| our flag just in, theirs still coming: run again, read 15 s after our cap, 90 s on | +0.5 (-1.3 to +2.1) n.c.d. | +0.7 (-0.8 to +2.0) n.c.d. | -2.5 (-5.0 to -0.2) WORSE | 500 (242) / 578 (269) / 591 (271) |
| our flag just in, theirs still coming: run again, read 15 s after our cap, 180 s on | -0.9 (-3.8 to +1.4) n.c.d. | -1.6 (-4.2 to +1.2) n.c.d. | -0.6 (-3.6 to +1.9) n.c.d. | 384 (217) / 479 (243) / 592 (260) |
| our flag just in, theirs still coming: run again, read 30 s after our cap, 60 s on | -1.1 (-2.8 to +0.7) n.c.d. | +0.3 (-1.7 to +2.5) n.c.d. | -12.6 (-19.9 to -1.9) WORSE | 181 (133) / 191 (136) / 120 (95) |
| our flag just in, theirs still coming: run again, read 30 s after our cap, 90 s on | +0.8 (-1.2 to +3.3) n.c.d. | +2.4 (+0.0 to +5.1) better | -9.3 (-17.2 to -1.9) WORSE | 204 (149) / 194 (141) / 110 (88) |
| our flag just in, theirs still coming: run again, read 30 s after our cap, 180 s on | -3.5 (-8.9 to +1.2) n.c.d. | -3.7 (-10.8 to +2.3) n.c.d. | -16.0 (-27.0 to -4.5) WORSE | 147 (114) / 160 (128) / 107 (85) |
| **Numbers** | | | | |
| Down on numbers from a runner away or players on the way, 60 s on | -1.9 (-4.8 to +1.3) n.c.d. | -2.3 (-6.3 to +0.9) n.c.d. | -3.3 (-6.7 to -0.2) WORSE | 180 (156) / 172 (151) / 153 (133) |
| Down on numbers from a runner away or players on the way, 90 s on | +0.1 (-2.8 to +3.3) n.c.d. | -1.3 (-4.4 to +1.9) n.c.d. | -1.5 (-6.1 to +3.2) n.c.d. | 165 (149) / 168 (152) / 143 (135) |
| Down on numbers from a runner away or players on the way, 180 s on | +0.4 (-5.9 to +7.2) n.c.d. | +0.5 (-6.9 to +7.1) n.c.d. | -3.0 (-10.9 to +3.6) n.c.d. | 139 (129) / 124 (115) / 133 (121) |
| Down on numbers from kills, 60 s on | +2.0 (+0.4 to +3.2) better | +1.6 (+0.2 to +3.1) better | -0.9 (-3.2 to +1.4) n.c.d. | 699 (448) / 677 (430) / 414 (308) |
| Down on numbers from kills, 90 s on | +2.3 (+0.7 to +3.9) better | +2.9 (+1.1 to +4.5) better | -1.8 (-4.3 to +0.5) n.c.d. | 631 (414) / 613 (406) / 358 (286) |
| Down on numbers from kills, 180 s on | -0.0 (-2.4 to +2.2) n.c.d. | +0.9 (-2.2 to +3.4) n.c.d. | -1.2 (-3.9 to +2.1) n.c.d. | 517 (368) / 507 (366) / 437 (336) |
| Up on numbers from a runner away or players on the way, 60 s on | too few | too few | too few | 31 (?) / 29 (?) / 48 (?) |
| Up on numbers from a runner away or players on the way, 90 s on | too few | too few | too few | 35 (?) / 34 (?) / 20 (?) |
| Up on numbers from a runner away or players on the way, 180 s on | too few | too few | too few | 32 (?) / 30 (?) / 28 (?) |
| Up on numbers from kills, 60 s on | +3.0 (+1.9 to +4.1) better | +2.6 (+1.5 to +3.8) better | +3.7 (+2.1 to +5.0) better | 733 (480) / 735 (477) / 627 (431) |
| Up on numbers from kills, 90 s on | +2.5 (+1.2 to +3.8) better | +2.6 (+1.2 to +4.0) better | +4.0 (+1.6 to +6.6) better | 699 (474) / 665 (455) / 505 (376) |
| Up on numbers from kills, 180 s on | +2.4 (+0.2 to +4.5) better | +2.8 (+0.3 to +5.2) better | +1.2 (-1.3 to +4.0) n.c.d. | 585 (437) / 571 (421) / 563 (419) |
| **Split** | | | | |
| A split of one player, 60 s on | too few | too few | +4.4 (+0.6 to +8.0) better | 142 (?) / 133 (?) / 243 (176) |
| A split of one player, 90 s on | too few | too few | +5.2 (-2.3 to +11.8) n.c.d. | 121 (?) / 117 (?) / 161 (119) |
| A split of one player, 180 s on | +7.1 (+2.0 to +12.7) better | +6.2 (+1.0 to +11.2) better | -1.4 (-6.7 to +3.1) n.c.d. | 283 (210) / 270 (201) / 352 (244) |
| A split of two players, 60 s on | too few | too few | too few | 118 (?) / 111 (?) / 128 (?) |
| A split of two players, 90 s on | too few | +1.3 (-2.1 to +5.5) n.c.d. | +3.7 (+0.4 to +7.2) better | 119 (?) / 129 (104) / 213 (165) |
| A split of two players, 180 s on | +0.3 (-4.8 to +6.0) n.c.d. | +2.8 (-2.0 to +8.1) n.c.d. | +3.8 (-3.1 to +9.3) n.c.d. | 158 (131) / 188 (155) / 187 (147) |
| A split of three players, 60 s on | -2.2 (-3.9 to -0.5) WORSE | -2.4 (-3.9 to -0.8) WORSE | -2.9 (-5.7 to -0.3) WORSE | 198 (148) / 207 (151) / 325 (201) |
| A split of three players, 90 s on | -2.8 (-4.9 to -0.4) WORSE | -2.5 (-4.5 to +0.0) n.c.d. | -5.2 (-9.2 to -0.5) WORSE | 217 (162) / 215 (164) / 259 (181) |
| A split of three players, 180 s on | +0.9 (-5.8 to +5.0) n.c.d. | +1.3 (-4.9 to +5.1) n.c.d. | -4.0 (-8.7 to +0.6) n.c.d. | 262 (191) / 274 (192) / 249 (175) |
| A split of four or more, 60 s on | +3.6 (-0.1 to +6.6) n.c.d. | +2.7 (-0.4 to +6.3) n.c.d. | +5.1 (+1.4 to +8.5) better | 129 (90) / 140 (97) / 192 (130) |
| A split of four or more, 90 s on | too few | too few | +5.0 (+0.4 to +9.7) better | 76 (?) / 79 (?) / 185 (123) |
| A split of four or more, 180 s on | too few | too few | +7.3 (-2.5 to +16.3) n.c.d. | 83 (?) / 88 (?) / 122 (91) |
| **Main fight, split out** | | | | |
| Up at the main fight, their split in our base, 60 s on | +0.2 (-2.2 to +2.6) n.c.d. | -0.9 (-3.4 to +1.8) n.c.d. | -1.1 (-3.9 to +2.1) n.c.d. | 546 (332) / 544 (324) / 481 (298) |
| Up at the main fight, their split in our base, 90 s on | +1.3 (-1.4 to +4.0) n.c.d. | +1.2 (-1.6 to +3.6) n.c.d. | +2.1 (-1.5 to +5.9) n.c.d. | 477 (302) / 439 (283) / 428 (257) |
| Up at the main fight, their split in our base, 180 s on | -3.1 (-9.1 to +2.5) n.c.d. | -4.0 (-9.2 to +1.0) n.c.d. | -0.4 (-6.0 to +5.5) n.c.d. | 445 (299) / 435 (296) / 415 (268) |
| Down at the main fight, our split out, 60 s on | +2.3 (+0.9 to +3.8) better | +2.8 (+1.3 to +4.3) better | +3.9 (+0.6 to +6.9) better | 425 (271) / 416 (271) / 465 (265) |
| Down at the main fight, our split out, 90 s on | +1.0 (-1.0 to +3.0) n.c.d. | +0.7 (-1.7 to +2.8) n.c.d. | +1.3 (-1.9 to +4.6) n.c.d. | 381 (264) / 388 (265) / 372 (255) |
| Down at the main fight, our split out, 180 s on | -4.4 (-9.1 to +0.0) n.c.d. | -4.7 (-9.1 to -0.7) WORSE | -1.3 (-8.0 to +6.2) n.c.d. | 317 (218) / 305 (215) / 147 (121) |
| Down at the main fight, their split in our base, 60 s on | +1.4 (+0.2 to +2.6) better | +0.9 (-0.6 to +2.3) n.c.d. | -2.1 (-5.1 to +1.3) n.c.d. | 257 (186) / 252 (182) / 242 (174) |
| Down at the main fight, their split in our base, 90 s on | +0.4 (-2.0 to +2.9) n.c.d. | +0.3 (-2.0 to +2.5) n.c.d. | -2.5 (-6.1 to +0.9) n.c.d. | 271 (200) / 265 (200) / 239 (166) |
| Down at the main fight, their split in our base, 180 s on | -0.2 (-3.1 to +2.8) n.c.d. | -0.8 (-4.1 to +2.3) n.c.d. | -2.4 (-6.4 to +1.1) n.c.d. | 238 (185) / 231 (183) / 217 (152) |
| Up at the main fight, our split out, 60 s on | too few | too few | +0.7 (-1.8 to +2.9) n.c.d. | 82 (?) / 80 (?) / 150 (125) |
| Up at the main fight, our split out, 90 s on | -3.6 (-7.1 to -0.1) WORSE | too few | +1.9 (-2.2 to +5.4) n.c.d. | 106 (91) / 94 (?) / 177 (137) |
| Up at the main fight, our split out, 180 s on | -6.3 (-11.8 to -1.0) WORSE | -5.7 (-11.2 to -0.5) WORSE | +3.9 (-0.4 to +8.0) n.c.d. | 127 (101) / 126 (101) / 247 (177) |
| **Opening** | | | | |
| at the stand with a flag, no split: hold it 15 s or more, or cap without holding, at 5:00 on the match clock | +5.2 (+1.4 to +8.8) better | +6.1 (+2.6 to +9.4) better | +5.6 (+1.6 to +9.8) better | 399 (263) / 386 (252) / 370 (246) |
| at the stand with a flag, no split: hold it 15 s or more, or cap without holding, at 8:00 on the match clock | +2.0 (-2.5 to +7.0) n.c.d. | +2.9 (-2.3 to +8.5) n.c.d. | -5.5 (-12.3 to +0.3) n.c.d. | 362 (259) / 364 (262) / 186 (138) |
| eight at the stand with a flag: hold, or cap without holding, at 5:00 on the match clock | +5.5 (+2.0 to +8.8) better | +7.7 (+1.5 to +13.2) better | +4.0 (-4.1 to +11.6) n.c.d. | 344 (239) / 193 (168) / 155 (122) |
| eight at the stand with a flag: hold, or cap without holding, at 8:00 on the match clock | -0.9 (-7.2 to +5.8) n.c.d. | -5.1 (-15.9 to +6.1) n.c.d. | +0.5 (-11.6 to +11.6) n.c.d. | 227 (171) / 105 (86) / 100 (81) |
| a first flag brought up, no split: hand it on or keep it, at 5:00 on the match clock | -4.6 (-9.8 to +0.3) n.c.d. | -5.3 (-10.5 to +0.1) n.c.d. | -1.2 (-5.9 to +3.7) n.c.d. | 205 (164) / 202 (163) / 291 (242) |
| a first flag brought up, no split: hand it on or keep it, at 8:00 on the match clock | -7.0 (-12.8 to +0.4) n.c.d. | -7.5 (-13.6 to -0.4) WORSE | -1.2 (-8.0 to +5.7) n.c.d. | 231 (192) / 217 (180) / 275 (207) |
| from the gates: a split, or all eight to the stand, at 5:00 on the match clock | -1.3 (-4.9 to +2.9) n.c.d. | -1.9 (-5.6 to +1.5) n.c.d. | -1.7 (-7.8 to +5.6) n.c.d. | 272 (201) / 292 (218) / 166 (148) |
| from the gates: a split, or all eight to the stand, at 8:00 on the match clock | -4.1 (-8.2 to +0.1) n.c.d. | -3.0 (-7.5 to +1.2) n.c.d. | -0.3 (-5.5 to +5.1) n.c.d. | 270 (197) / 280 (204) / 301 (243) |

Files kept locally (not in git): the four stand-in report files and their logs in `.claude/discussion/measure-scripts/m3out/`;
the comparison script and its table in the session scratchpad (`m3_compare.py <round 1 dir> <b18 stand-in dir> <b18 win model dir>`).
