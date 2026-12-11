# The coverage count and the first ledger (1010 matches; 1007 with the win model's series)

## The count: the seconds each team spends in each kind of play, and in none (PLAN 12)

Seconds are summed over both teams of every match (1,661,440 team-seconds; a team can be in two kinds at once, so the kinds add to more than the whole).

| Kind of play | Team-seconds | Share | Plays | With an execution entry of its own (not a death) | With one of the other team's |
|---|---|---|---|---|---|
| split | 809,124 | 48.7% | 25,643 | 25,635 | 25,379 |
| flag | 567,269 | 34.1% | 8,884 | 8,280 | 8,314 |
| numbers | 565,165 | 34.0% | 12,223 | 11,245 | 11,220 |
| pinned | 177,332 | 10.7% | 2,643 | 2,274 | 2,438 |
| opening | 127,668 | 7.7% | 2,020 | 1,688 | 1,696 |
| boost | 104,862 | 6.3% | 2,695 | 2,442 | 2,477 |
| base res | 97,708 | 5.9% | 2,002 | 1,917 | 1,841 |
| flagger pushed | 56,430 | 3.4% | 1,598 | 1,590 | 1,409 |
| push flagger | 56,430 | 3.4% | 1,598 | 1,409 | 1,590 |
| lord | 28,846 | 1.7% | 222 | 221 | 221 |

- **In none, each team:** 226,407 team-seconds (13.6%): seconds in which no play of that team is read.
- **In none, both teams:** 51,402 of 830,720 match seconds (6.2%): seconds no part of a report speaks of.
- Execution records read: flag_saves (903 matches), runner_pushed (805 matches), triggers (830 matches), balled (944 matches), attempts (1009 matches), pressure (1010 matches), thrown (1007 matches), fails (1002 matches), caught (997 matches), snares (579 matches), split_targets (820 matches), escapes (429 matches), positions (187 matches).

## The decisions count: the seconds each team spends in each kind of decision, and in none (R-913; item 12's record)

1,010 matches with the record (0 without); 1,661,440 team-seconds. A team can be in two decisions at once (a run inside the wait after a cap, a split while a flag is out), so the kinds add to more than the whole. Read on the old groups.

| Kind of decision | Team-seconds | Share | Decisions |
|---|---|---|---|
| flag run | 1,010,824 | 60.8% | 10,966 |
| split | 508,409 | 30.6% | 3,931 |
| answer to a split | 398,722 | 24.0% | 3,931 |
| flag in a fight | 310,428 | 18.7% | 12,479 |
| double run | 248,158 | 14.9% | 2,360 |
| after our cap | 214,978 | 12.9% | 8,608 |
| flag on the ground | 144,753 | 8.7% | 2,223 |

By branch (after our cap: what ended the wait; flag in a fight: what the carrier did):

| Kind, branch | Team-seconds | Share | Decisions |
|---|---|---|---|
| after our cap: our set-off | 61,141 | 3.7% | 5,181 |
| after our cap: a boost | 60,347 | 3.6% | 506 |
| after our cap: the lead gone | 54,135 | 3.3% | 1,656 |
| after our cap: a death on its side | 29,396 | 1.8% | 1,088 |
| after our cap: the match over | 9,960 | 0.6% | 177 |
| flag in a fight: carried in | 239,813 | 14.4% | 8,804 |
| flag in a fight: dropped | 61,677 | 3.7% | 3,103 |
| flag in a fight: handed off | 8,938 | 0.5% | 572 |

- **In no decision, each team:** 275,877 team-seconds (16.6%): seconds in which no decision of that team is read.
- **In no decision, both teams:** 62,843 of 830,720 match seconds (7.6%).
- Answers to a split with nobody sent (no window of their own, no seconds): 268.

## The first ledger: where the chance of winning moved (R-958), in win points

Each 5 s step's move of the chance, counted once a match, put inside one moment's window, inside more than one, or inside none.

| Where | Win points | Share | Steps |
|---|---|---|---|
| inside one | 37,402.0 | 11.8% | 21,087 |
| inside more than one | 260,563.5 | 82.5% | 134,219 |
| inside none | 17,790.4 | 5.6% | 10,276 |

Inside one window, by kind of play:

- flag: 21,696.3
- pinned: 5,917.3
- boost: 4,094.4
- opening: 2,798.3
- base res: 1,691.1
- numbers: 1,204.6

Inside more than one, by the kinds together (the 20 largest):

- flag + split: 39,820.7
- flag + numbers + split: 22,926.2
- split: 18,439.9
- flag + numbers: 14,024.0
- flag: 12,967.9
- numbers + split: 12,961.4
- flag + opening: 9,015.8
- numbers: 8,483.6
- numbers + pinned + split: 8,111.4
- flag + flagger pushed + push flagger + split: 5,858.6
- pinned + split: 5,708.5
- boost + flag + split: 5,545.1
- boost + flag: 5,319.7
- numbers + pinned: 4,733.2
- flag + flagger pushed + push flagger: 4,397.5
- boost + split: 4,000.2
- flag + opening + split: 3,838.9
- boost + flag + numbers + split: 3,532.1
- flag + numbers + opening: 2,966.3
- boost + numbers + split: 2,901.2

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
| 7705f6af | Men v HH | 10:55 | 11:25 | 47.6 | Men -12.7 | https://gvg.report/report/7705f6af-cdaf-58ca-a8e7-aae663f5168d#map |
| 99d9b260 | Fun v hold | 5:00 | 5:20 | 46.2 | Fun -17.4 | https://gvg.report/report/99d9b260-fc3f-5305-af78-06ad28699323#map |

Said: plays with no window (t0, t1): 0; plays shorter than one step (5 s), which cover a step only where its middle falls inside them: 222; matches with no series (read to their last play's end; no ledger): 3.

## The ledger by cause

**Not run.** coverage: the ledger by cause was not run: the series winmodel_series.json.gz holds no parts (write it with job 1's engine, cases.py winmodel-series on model.price_parts); the count and the first ledger were written (R-460)
