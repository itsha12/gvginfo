# The coverage count and the first ledger (1009 matches; 1006 with the win model's series)

## The count: the seconds each team spends in each kind of play, and in none (PLAN 12)

Seconds are summed over both teams of every match (1,659,880 team-seconds; a team can be in two kinds at once, so the kinds add to more than the whole).

| Kind of play | Team-seconds | Share | Plays | With an execution entry of its own (not a death) | With one of the other team's |
|---|---|---|---|---|---|
| split | 830,208 | 50.0% | 26,964 | 26,677 | 26,342 |
| flag | 569,083 | 34.3% | 8,907 | 8,320 | 8,351 |
| numbers | 565,131 | 34.1% | 12,213 | 11,235 | 11,212 |
| pinned | 177,240 | 10.7% | 2,642 | 2,270 | 2,435 |
| opening | 127,109 | 7.7% | 2,018 | 1,688 | 1,695 |
| boost | 104,747 | 6.3% | 2,692 | 2,439 | 2,479 |
| base res | 97,658 | 5.9% | 2,001 | 1,916 | 1,839 |
| push flagger | 57,482 | 3.5% | 1,639 | 1,456 | 1,639 |
| flagger pushed | 57,482 | 3.5% | 1,639 | 1,639 | 1,456 |
| lord | 28,846 | 1.7% | 222 | 221 | 221 |

- **In none, each team:** 219,532 team-seconds (13.2%): seconds in which no play of that team is read.
- **In none, both teams:** 49,775 of 829,940 match seconds (6.0%): seconds no part of a report speaks of.
- Execution records read: flag_saves (898 matches), runner_pushed (811 matches), triggers (829 matches), balled (943 matches), attempts (1008 matches), pressure (1009 matches), thrown (1006 matches), fails (1001 matches), caught (996 matches), snares (577 matches), split_targets (819 matches), escapes (384 matches), positions (187 matches).

## The decisions count: the seconds each team spends in each kind of decision, and in none (R-913; item 12's record)

1,009 matches with the record (0 without); 1,659,880 team-seconds. A team can be in two decisions at once (a run inside the wait after a cap, a split while a flag is out), so the kinds add to more than the whole. Read on the old groups.

| Kind of decision | Team-seconds | Share | Decisions |
|---|---|---|---|
| flag run | 862,574 | 52.0% | 10,648 |
| after our cap | 524,287 | 31.6% | 8,603 |
| split | 490,197 | 29.5% | 3,758 |
| answer to a split | 406,470 | 24.5% | 3,758 |
| flag in a fight | 309,800 | 18.7% | 12,445 |
| double run | 207,395 | 12.5% | 2,373 |
| flag on the ground | 144,675 | 8.7% | 2,224 |
| push on their runner | 57,482 | 3.5% | 1,639 |
| flag dropped to answer a split | 49,822 | 3.0% | 1,137 |
| collapse | 43,586 | 2.6% | 1,679 |
| res in the field | 18,089 | 1.1% | 4,796 |
| lone player out | 6,840 | 0.4% | 171 |
| flag carried at home | 6,623 | 0.4% | 270 |

By branch (after our cap: what ended the wait; flag in a fight: what the carrier did):

| Kind, branch | Team-seconds | Share | Decisions |
|---|---|---|---|
| after our cap: our set-off | 290,436 | 17.5% | 7,491 |
| after our cap: the match over | 232,665 | 14.0% | 1,103 |
| after our cap: our next cap | 1,186 | 0.1% | 9 |
| flag in a fight: carried in | 239,297 | 14.4% | 8,780 |
| flag in a fight: dropped | 45,128 | 2.7% | 1,949 |
| flag in a fight: handed off | 25,375 | 1.5% | 1,716 |

- **In no decision, each team:** 141,165 team-seconds (8.5%): seconds in which no decision of that team is read.
- **In no decision, both teams:** 16,338 of 829,940 match seconds (2.0%).
- Answers to a split with nobody sent (no window of their own, no seconds): 254.

## The first ledger: where the chance of winning moved (R-958), in win points

Each 5 s step's move of the chance, counted once a match, put inside one moment's window, inside more than one, or inside none.

| Where | Win points | Share | Steps |
|---|---|---|---|
| inside one | 36,593.9 | 11.6% | 20,394 |
| inside more than one | 261,761.5 | 82.9% | 135,079 |
| inside none | 17,387.8 | 5.5% | 9,953 |

Inside one window, by kind of play:

- flag: 21,294.2
- pinned: 5,779.3
- boost: 3,977.4
- opening: 2,714.5
- base res: 1,629.1
- numbers: 1,199.4

Inside more than one, by the kinds together (the 20 largest):

- flag + split: 40,446.0
- flag + numbers + split: 23,401.1
- split: 18,612.2
- flag + numbers: 13,656.4
- numbers + split: 13,039.9
- flag: 12,869.0
- flag + opening: 9,036.1
- numbers + pinned + split: 8,287.9
- numbers: 8,137.1
- pinned + split: 5,937.6
- flag + flagger pushed + push flagger + split: 5,857.3
- boost + flag + split: 5,617.6
- boost + flag: 5,154.1
- numbers + pinned: 4,542.7
- flag + flagger pushed + push flagger: 4,434.1
- boost + split: 4,143.1
- flag + opening + split: 3,866.8
- boost + flag + numbers + split: 3,615.0
- boost + numbers + split: 2,971.5
- flag + numbers + opening: 2,903.3

## The largest "not explained" items (inside no moment's window; for the grid's question (2), R-958)

| Match | Teams | From | To | Moved | Net | Link |
|---|---|---|---|---|---|---|
| ca9fff05 | SKT v Team | 0:35 | 1:05 | 79.1 | SKT -50.7 | https://gvg.report/report/ca9fff05-75ee-5560-ac55-aaf38e196ff0#map |
| 1036f735 | One v ohno | 2:50 | 3:15 | 77.6 | One -26.7 | https://gvg.report/report/1036f735-ead5-51d8-a1d5-51011f898559#map |
| 0fb75f74 | BcS v Team | 3:05 | 3:15 | 61.6 | BcS +21.2 | https://gvg.report/report/0fb75f74-f5e5-5f52-acb0-1d363b6cbcb1#map |
| eaf05d44 | DUM v RV | 2:25 | 2:50 | 61.0 | DUM -37.9 | https://gvg.report/report/eaf05d44-9eb8-558c-a324-253f43a11041#map |
| f30bb176 | cope v One | 9:20 | 9:50 | 59.7 | cope -7.6 | https://gvg.report/report/f30bb176-a527-508c-acd5-f289b304ee79#map |
| 875fcdcf | chic v Team | 2:10 | 2:40 | 58.4 | chic +33.1 | https://gvg.report/report/875fcdcf-c9c2-5dc9-aca7-b50b27c17974#map |
| 5e048e82 | Book v hold | 5:15 | 5:45 | 56.7 | Book +25.9 | https://gvg.report/report/5e048e82-5096-54d7-a22b-bba4f491614d#map |
| 0fb75f74 | BcS v Team | 5:30 | 5:45 | 53.0 | BcS -46.8 | https://gvg.report/report/0fb75f74-f5e5-5f52-acb0-1d363b6cbcb1#map |
| 39ef76be | chic v push | 1:20 | 1:50 | 52.6 | chic +30.0 | https://gvg.report/report/39ef76be-daa4-5af8-a2cf-f22ede916ffd#map |
| cfb210c6 | chic v MBP | 3:50 | 4:15 | 52.6 | chic +29.7 | https://gvg.report/report/cfb210c6-5d21-583b-af16-60549f24c666#map |
| 36a65ac6 | 옷옷옷옷 v Men | 15:50 | 16:20 | 52.2 | 옷옷옷옷 -22.8 | https://gvg.report/report/36a65ac6-e25a-5d66-a8ed-2bf1032f243a#map |
| 7705f6af | Men v HH | 7:45 | 8:15 | 50.6 | Men +0.4 | https://gvg.report/report/7705f6af-cdaf-58ca-a8e7-aae663f5168d#map |
| 799ca1a5 | Dz v DMG | 0:40 | 0:50 | 49.1 | Dz -49.1 | https://gvg.report/report/799ca1a5-3c22-51c7-a654-f3b25368173a#map |
| 68400b6e | Book v hook | 23:35 | 23:45 | 48.8 | Book +48.0 | https://gvg.report/report/68400b6e-739a-59f6-aaa0-002a5c87cbd1#map |
| 7705f6af | Men v HH | 10:55 | 11:25 | 47.6 | Men -12.7 | https://gvg.report/report/7705f6af-cdaf-58ca-a8e7-aae663f5168d#map |

Said: plays with no window (t0, t1): 0; plays shorter than one step (5 s), which cover a step only where its middle falls inside them: 206; matches with no series (read to their last play's end; no ledger): 3.

## The ledger by cause

**Not run.** coverage: the ledger by cause was not run: the series winmodel_series.json.gz holds no parts (write it with job 1's engine, cases.py winmodel-series on model.price_parts); the count and the first ledger were written (R-460)
