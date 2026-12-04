# Measurement 9: the steady price and the ledger by cause (job 2 of the price call; Opus Builder, 4 December 2026)

Directions: `docs/fable/price-call-1.md` Part 1, section 3, job 2; R-1003, R-1009; the five calls the call left open were decided by Fable Analysis 3
(the steady price's pauses, filing by team, where a death was, returns and health, condition 1). Code: branch `price-ledger` (commit 3f351d9a, after Fable Analysis 3's read `docs/fable/price-m9-read.md`; first run 2e05d61b,
`tools/golden/ledger.py`, run by `tools/golden/coverage.py`), cut from `price-series-pass` (96b1fb42, job 1: the price's parts kept with the series).
Not merged: it lands with job 1.

**Pool:** batch 18 (Train batch 47206431538), stored state, locally, no fit: all **1,007 counted matches** of the series (the plays file's 1,010 less its
3 tests-only games). The ledger needs no winner, so none is left out (the verdict test's 998 are those with a winner and like spots). The series
with its parts was written by job 1's engine on batch 18's held-out models and tables (it gives back batch 18's series exactly, 0 of 333,178 readings
differing; the parts give it back within 0.020 points); calibration 970818d5.

**What the figures are.** The steady price is the middle value of the seven readings centred on each reading (15 s each side). A swing is a run of it
in one direction of 5 points or more, with pauses of up to 10 s allowed (flat or a little back; a new furthest point within 10 s carries the run on).
Each swing is shared among the seven causes of the price's parts (job 1), step by step through the calibration, so its shares add up to it; a cause
whose share runs against the swing is listed as against. Shares are filed on each team's side under that team's plays that concern the cause (the
narrow map of measurement 6), divided equally among them; a team with no such play has the share filed under the other team's play, as theirs; with
neither, it is unfiled, named by its cause. The kills share goes by its events, in equal parts: each death of the team the swing goes against (to the
plays that name the dead player, else to the main fight: numbers, the base res, the main team while a split is out) and each return of the gaining team
(to the plays its player died in). **Swing points** are the shares that moved with their swing, each counted once; coverage is the share of them filed
under a play that concerns their cause, on either team's side.

## The figures

1,007 matches; 6,090 swings; 106,732.9 swing points (106.0 a match; the swings' net size 91.0 a match).

**Coverage: 66.5%** of swing points filed under a play that concerns their cause (the narrow map): under plays of both teams 48.7%, under one team's only 17.8%.

Unfiled, by name: the fight with no play 10.3%; kills, death penalty and health with no play 8.5%; flag and morale with no play 5.1%; health and death penalty 4.5%; a return, death with no play 2.3%; the clock and strength with no play 1.3%; where players stand with no play 0.6%; the Lord and the 28:00 tiebreak with no play 0.4%; pit NPCs with no play 0.3%; could not be shared out 0.1%.

On each team's side: unfiled 33.5%; its own play 57.6%; the other team's play, as theirs 8.9%.

| Five minutes | Swing points | Coverage | Unfiled, by name |
|---|---|---|---|
| 0:00 to 5:00 | 38,494.8 | 62.3% | the fight with no play 11.8%; kills, death penalty and health with no play 11.2%; health and death penalty 5.1%; flag and morale with no play 4.9%; a return, death with no play 2.3%; the clock and strength with no play 1.6%; where players stand with no play 0.4%; pit NPCs with no play 0.3% |
| 5:00 to 10:00 | 25,730.3 | 64.2% | the fight with no play 10.7%; kills, death penalty and health with no play 9.3%; flag and morale with no play 5.0%; health and death penalty 4.7%; a return, death with no play 3.2%; the clock and strength with no play 1.4%; where players stand with no play 0.8%; pit NPCs with no play 0.4%; the Lord and the 28:00 tiebreak with no play 0.2%; could not be shared out 0.1% |
| 10:00 to 15:00 | 16,364.8 | 66.2% | the fight with no play 10.7%; kills, death penalty and health with no play 7.5%; health and death penalty 5.2%; flag and morale with no play 5.0%; a return, death with no play 2.7%; the clock and strength with no play 1.0%; where players stand with no play 0.8%; the Lord and the 28:00 tiebreak with no play 0.7%; pit NPCs with no play 0.3%; could not be shared out 0.1% |
| 15:00 to 20:00 | 11,727.7 | 68.7% | the fight with no play 10.0%; kills, death penalty and health with no play 5.7%; flag and morale with no play 5.7%; health and death penalty 4.5%; a return, death with no play 2.1%; the clock and strength with no play 1.3%; where players stand with no play 0.9%; the Lord and the 28:00 tiebreak with no play 0.6%; pit NPCs with no play 0.3%; could not be shared out 0.2% |
| 20:00 to 25:00 | 9,543.8 | 74.6% | the fight with no play 7.2%; flag and morale with no play 6.7%; kills, death penalty and health with no play 5.1%; health and death penalty 2.8%; the Lord and the 28:00 tiebreak with no play 1.4%; a return, death with no play 1.1%; where players stand with no play 0.4%; the clock and strength with no play 0.4%; pit NPCs with no play 0.2%; could not be shared out 0.1% |
| 25:00 to the end | 4,871.4 | 92.5% | flag and morale with no play 4.1%; the fight with no play 1.5%; health and death penalty 0.6%; a return, death with no play 0.3%; the Lord and the 28:00 tiebreak with no play 0.3%; where players stand with no play 0.3%; could not be shared out 0.1%; the clock and strength with no play 0.1%; kills, death penalty and health with no play 0.1% |

Filed, by kind of play (points; on both sides): split 47,469.2; numbers 45,290.9; flag 23,854.2; boost 6,077.7; pinned 5,950.9; base res 4,727.4; lord 3,095.0; opening 2,488.5; flagger pushed 1,542.2; push flagger 1,527.7.

Drift (steady price, outside swings): inside a play 17,601.8; outside any play 1,128.7.

### Condition 1 of R-1012 (a base res): not met

- Swings holding a base res at which a player returned: 1,387 (27.8% of swing points); returns in them: 1,459 (5.0%).
- 1. Returns unfiled: **1.3%** of all swing points (the line: about 5%).
- 2. Returns filed under a play whose window had ended before the res: 1.9%.
- 3. The Lord share of those swings, unfiled: 0.1%.

### The 20 largest unfiled swings

| Match | Time | Swing | Unfiled | By name | Link |
|---|---|---|---|---|---|
| hold v BcS | 5:00 to 6:50 | hold -63.0 | 64.1 | flag and morale with no play 12.5; a return, death with no play 18.4; kills, death penalty and health with no play 18.4; the fight with no play 15.4; where players stand with no play -0.9; the clock and strength with no play 0.3 | https://gvg.report/report/480337e8-5e25-5320-a7ff-45522d1bb4b2#map |
| BcS v Team | 5:05 to 5:40 | BcS -54.5 | 59.4 | flag and morale with no play 37.7; kills, death penalty and health with no play 20.7; the fight with no play 1.1; where players stand with no play 0.8; the clock and strength with no play -0.9 | https://gvg.report/report/0fb75f74-f5e5-5f52-acb0-1d363b6cbcb1#map |
| Fun v Crew | 2:00 to 3:10 | Fun +52.2 | 56.7 | kills, death penalty and health with no play 47.2; the fight with no play 9.4; the clock and strength with no play 0.2 | https://gvg.report/report/075cee4a-ce3f-5ea6-af34-31a500f6cb4e#map |
| げえええ v chic | 21:25 to 22:30 | げえええ +66.6 | 54.5 | kills, death penalty and health with no play 42.3; the fight with no play 9.6; where players stand with no play 2.4; the clock and strength with no play 0.2 | https://gvg.report/report/f42e3d5b-2071-56f5-a0b2-ddfbbaa5d47e#map |
| hold v cope | 2:10 to 3:00 | hold +62.4 | 52.9 | kills, death penalty and health with no play 47.4; the fight with no play 4.9; where players stand with no play 0.5 | https://gvg.report/report/a491d469-6397-5630-ae5f-c781f6a04caa#map |
| Men v Team | 0:15 to 2:25 | Men -70.9 | 52.5 | flag and morale with no play 4.3; a return, death with no play 10.8; kills, death penalty and health with no play 27.1; the fight with no play 8.6; where players stand with no play 0.6; the clock and strength with no play 1.1 | https://gvg.report/report/0f3c18b0-3123-5d2d-a09a-1930936ffbc7#map |
| BcS v Crew | 8:10 to 9:05 | BcS -96.7 | 51.6 | flag and morale with no play 52.0; where players stand with no play -0.1; the clock and strength with no play -0.4 | https://gvg.report/report/9058fd45-ae2a-565c-acd9-22836be9d45d#map |
| Dz v True | 3:15 to 5:40 | Dz +60.8 | 51.2 | kills, death penalty and health with no play 40.1; the fight with no play 12.5; pit NPCs with no play 0.6; where players stand with no play 0.1; the clock and strength with no play -2.1 | https://gvg.report/report/b0eb0bf2-0263-5425-ada3-4dc3bb12eefc#map |
| RV v DUM | 11:05 to 12:45 | RV -49.6 | 50.8 | a return, death with no play 14.0; the fight with no play 3.1; pit NPCs with no play 26.7; the Lord and the 28:00 tiebreak with no play 10.9; where players stand with no play -3.7; the clock and strength with no play -0.2 | https://gvg.report/report/ff36af3a-df6e-5df3-a14f-570897b7df1b#map |
| cope v Men | 4:00 to 5:15 | cope +53.9 | 50.8 | flag and morale with no play 47.8; the fight with no play 2.2; the clock and strength with no play 0.8 | https://gvg.report/report/8a3b4cf2-14f1-5d62-a313-2a78eb0b8c98#map |
| Apes v hook | 1:25 to 4:00 | Apes -56.2 | 49.2 | flag and morale with no play 11.4; kills, death penalty and health with no play 26.1; the fight with no play 9.5; pit NPCs with no play -0.2; where players stand with no play 1.4; the clock and strength with no play 0.8 | https://gvg.report/report/f73f66ef-3b62-5857-a032-a0db4c574d97#map |
| Book v hook | 11:30 to 13:05 | Book -67.5 | 46.0 | flag and morale with no play -1.7; a return, death with no play 29.9; kills, death penalty and health with no play 14.9; the fight with no play 3.1; the Lord and the 28:00 tiebreak with no play -0.7; the clock and strength with no play 0.4 | https://gvg.report/report/19f38ea6-59d3-5264-a5a1-8ae0fea2e640#map |
| Book v hook | 23:00 to 23:40 | Book +88.1 | 45.0 | the Lord and the 28:00 tiebreak with no play 44.8; the clock and strength with no play 0.1 | https://gvg.report/report/68400b6e-739a-59f6-aaa0-002a5c87cbd1#map |
| ohno v Dz | 3:10 to 4:10 | ohno -52.5 | 44.2 | flag and morale with no play 9.9; kills, death penalty and health with no play 38.2; the fight with no play -5.8; where players stand with no play -0.9; the clock and strength with no play 2.7 | https://gvg.report/report/0ac3b55c-5222-5954-acdb-c264654a916e#map |
| Fun v Apes | 5:20 to 7:30 | Fun -78.7 | 43.1 | flag and morale with no play 4.9; a return, death with no play 19.2; kills, death penalty and health with no play 12.8; the fight with no play 4.6; where players stand with no play 1.2; the clock and strength with no play 0.4 | https://gvg.report/report/3a2d3d65-d3d3-51c6-a041-b3dcee70fb13#map |
| One v True | 2:20 to 3:20 | One -42.6 | 42.8 | kills, death penalty and health with no play 31.8; the fight with no play 9.9; where players stand with no play 0.3; the clock and strength with no play 0.8 | https://gvg.report/report/00410f95-20a4-5dfe-a0f4-76e9df4b138f#map |
| Crew v TFS | 4:00 to 4:30 | Crew -36.6 | 42.2 | kills, death penalty and health with no play 33.4; the fight with no play 5.7; where players stand with no play 0.1; the clock and strength with no play 3.0 | https://gvg.report/report/218993a3-823a-5fdb-abb3-027acf7d264a#map |
| OG v 옷옷옷옷 | 1:10 to 2:35 | OG -69.9 | 42.0 | flag and morale with no play 35.0; kills, death penalty and health with no play 6.9; the fight with no play 1.0; where players stand with no play -0.4; the clock and strength with no play -0.5 | https://gvg.report/report/62a95800-b9e2-507d-afc7-d5989827ab04#map |
| hdm v Men | 5:35 to 7:15 | hdm +46.4 | 41.7 | flag and morale with no play -0.5; kills, death penalty and health with no play 31.9; the fight with no play 8.2; pit NPCs with no play -0.2; the Lord and the 28:00 tiebreak with no play 2.0; where players stand with no play 0.4 | https://gvg.report/report/910546b6-f76c-5018-ad4f-35e89cc07170#map |
| chic v Team | 1:15 to 2:50 | chic +54.1 | 41.5 | flag and morale with no play 5.7; kills, death penalty and health with no play 32.7; the fight with no play 2.4; the clock and strength with no play 0.7 | https://gvg.report/report/875fcdcf-c9c2-5dc9-aca7-b50b27c17974#map |

### The 10 longest stretches of unfiled drift

| Match | Time | Seconds | Moved | Steady price | Link |
|---|---|---|---|---|---|
| 옷옷옷옷 v Book | 6:05 to 9:00 | 175 | 9.5 | 옷옷옷옷 89 to 96 | https://gvg.report/report/321a221c-ea4a-5799-a0cc-eea320d2822e#map |
| Fun v BcS | 2:05 to 4:35 | 150 | 2.4 | Fun 3 to 2 | https://gvg.report/report/d743cea3-7d2a-5335-a809-8a68fdff8cef#map |
| Team v 옷옷옷옷 | 0:20 to 2:35 | 135 | 10.0 | Team 16 to 19 | https://gvg.report/report/838de574-f3e9-5399-ab07-fbc323bb1e3f#map |
| Team v 옷옷옷옷 | 5:15 to 7:20 | 125 | 12.3 | Team 12 to 15 | https://gvg.report/report/838de574-f3e9-5399-ab07-fbc323bb1e3f#map |
| 옷옷옷옷 v cope | 0:20 to 2:25 | 125 | 7.4 | 옷옷옷옷 90 to 94 | https://gvg.report/report/01c0b3c1-673c-5602-af1b-2a5b1ecc9c59#map |
| cope v Apes | 7:15 to 9:05 | 110 | 4.4 | cope 96 to 95 | https://gvg.report/report/dcc5d0a0-aabf-5d23-a875-8c0938c2c298#map |
| hold v MBP | 18:40 to 20:20 | 100 | 5.6 | hold 95 to 95 | https://gvg.report/report/11697e16-9117-530b-a293-e720a802001c#map |
| hold v hdm | 2:30 to 4:05 | 95 | 6.2 | hold 8 to 5 | https://gvg.report/report/d981d37e-b034-5279-a7d5-911ce5b93042#map |
| 옷옷옷옷 v cope | 2:05 to 3:35 | 90 | 8.0 | 옷옷옷옷 98 to 94 | https://gvg.report/report/d8276a6d-9841-5157-adda-1746808cce77#map |
| Men v One | 1:40 to 3:10 | 90 | 6.5 | Men 81 to 79 | https://gvg.report/report/70fad44b-559e-58ec-a8b8-c26386fcc533#map |

### The Lord's share under splits (until the push on the Lord is a play of its own, R-1010)

- The Lord's share filed: 7.7% of swing points; of it under a split (on either side): 6.9%.
- On a team's side, under the split's defender play (the misnamed side when a main team is on the Lord): 3.1% of side points.
- **Coverage quoted both ways: 66.5%** with the Lord under splits filed; **59.7%** with it unfiled.
- A last swing's kills share with no death, moved to the Lord: 0.5% of swing points.

### Coverage without each match's last swing: 65.2% (5,920 swings, 99,610.3 swing points)

### Flag and morale with no play: 5.1% of swing points; in a match's last swing 0.3%

The ten largest:

- **BcS v Crew, 8:10 to 9:05** (https://gvg.report/report/9058fd45-ae2a-565c-acd9-22836be9d45d#map; raw readings 7:55 to 9:15): BcS -96.7. Shares: flag and morale -81.1; kills, death penalty and health -15.0; the fight -1.2; where players stand +0.2; the clock and strength +0.4. Against: where players stand, the clock and strength.
  - BcS's side: Crew flag 8:29-9:00 (theirs) -29.4; BcS numbers (down) 8:30-10:10 -9.8; Crew base res 7:40-8:30 (theirs) -6.3; BcS boost 8:52-9:37 +0.3.
  - Crew's side: Crew flag 8:29-9:00 +29.4; Crew numbers (up) 8:30-10:34 +9.8; Crew base res 7:40-8:30 +6.3; BcS boost 8:52-9:37 (theirs) -0.4.
  - Unfiled: flag and morale with no play -52.0; where players stand with no play +0.1; the clock and strength with no play +0.4.
  - death: BcS Air Ele 1 (died 8:11), -2.5 under Crew base res 7:40-8:30.
  - death: BcS Mesmer (died 8:29), -2.5 under Crew base res 7:40-8:30.
  - death: BcS Dervish (died 8:37), -2.5 under BcS numbers (down) 8:30-10:10; Crew numbers (up) 8:30-10:34.
  - death: BcS Air Ele 1 (died 8:46), -2.5 under BcS numbers (down) 8:30-10:10; Crew numbers (up) 8:30-10:34.
  - death: BcS Water Ele (died 9:01), -2.5 under BcS numbers (down) 8:30-10:10; Crew numbers (up) 8:30-10:34.
  - death: BcS Air Ele 2 (died 9:12), -2.5 under BcS numbers (down) 8:30-10:10; Crew numbers (up) 8:30-10:34.
  - Flags in it: BcS's flag returned at 9:01.
- **cope v Men, 4:00 to 5:15** (https://gvg.report/report/8a3b4cf2-14f1-5d62-a313-2a78eb0b8c98#map; raw readings 4:05 to 5:15; the match's last swing, Men's Lord killed): cope +53.9. Shares: flag and morale +47.8; the fight +2.2; pit NPCs +0.3; where players stand +2.8; the clock and strength +0.8. Against: the Lord and the 28:00 tiebreak.
  - cope's side: cope split (attacker) 2:28-4:56 +3.0; Men pinned 4:00-5:08 (theirs) +0.1.
  - Men's side: Men pinned 4:00-5:08 -1.6; Men split (defender) 2:28-4:56 -1.5.
  - Unfiled: flag and morale with no play +47.8; the fight with no play +2.2; the clock and strength with no play +0.8.
- **BcS v Team, 5:05 to 5:40** (https://gvg.report/report/0fb75f74-f5e5-5f52-acb0-1d363b6cbcb1#map; raw readings 4:50 to 5:55): BcS -54.5. Shares: flag and morale -33.3; kills, death penalty and health -20.7; the fight -0.9; where players stand -0.4; the clock and strength +0.9. Against: the clock and strength.
  - BcS's side: BcS flag 4:21-5:29 +4.4; Team numbers (up) 4:52-5:12 (theirs) +0.6.
  - Team's side: BcS flag 4:21-5:29 (theirs) -4.4; Team numbers (up) 4:52-5:12 -0.6.
  - Unfiled: flag and morale with no play -37.7; kills, death penalty and health with no play -20.7; the fight with no play -1.1; where players stand with no play -0.8; the clock and strength with no play +0.9.
  - death: BcS Monk 5 (WoC) (died 5:34), -20.7 under no play.
  - Flags in it: Team's flag captured at 5:38; BcS's flag captured at 5:30.
- **Dz v Crew, 19:15 to 20:15** (https://gvg.report/report/1729daac-175f-50db-a0ee-ea543f3a22e0#map; raw readings 19:05 to 20:30): Dz +38.2. Shares: flag and morale +53.5; kills, death penalty and health -6.5; the fight -2.6; the Lord and the 28:00 tiebreak -1.0; where players stand -3.8; the clock and strength -1.3. Against: kills, death penalty and health, the fight, the Lord and the 28:00 tiebreak, where players stand, the clock and strength.
  - Dz's side: Crew base res 19:40-20:30 (theirs) +17.9; Crew flag 19:34-21:05 (theirs) +9.3; Dz flag 18:21-19:18 +7.3; Dz split (defender) 16:26-20:14 -2.1; Dz split (defender) 20:12-20:30 -1.6; Dz split (defender) 19:50-20:14 -1.4; Dz split (defender) 18:54-19:52 +0.3.
  - Crew's side: Crew base res 19:40-20:30 -17.9; Crew flag 19:34-21:05 -9.3; Crew flag 18:59-19:18 -7.3; Crew split (attacker) 16:26-20:14 +2.5; Crew split (attacker) 20:12-20:30 +2.3.
  - Unfiled: flag and morale with no play +36.9; health and death penalty -18.1; the fight with no play -9.0; the clock and strength with no play -1.3.
  - The gaining team's deaths in it (no share): Paragon 2 19:26, 7 Monk 19:34, Mesmer 19:41, Paragon 2 19:46, Warrior 19:50.
  - Flags in it: Dz's flag captured at 19:19.
- **OG v 옷옷옷옷, 1:10 to 2:35** (https://gvg.report/report/62a95800-b9e2-507d-afc7-d5989827ab04#map; raw readings 1:05 to 2:50): OG -69.9. Shares: flag and morale -43.5; kills, death penalty and health -24.2; the fight -2.6; where players stand -0.2; the clock and strength +0.5. Against: the clock and strength.
  - OG's side: OG numbers (weak side) 0:58-2:14 -19.5; OG flag 2:18-2:42 -7.9; OG opening 0:00-1:18 -0.6.
  - 옷옷옷옷's side: 옷옷옷옷 numbers (strong side) 0:58-2:14 +19.5; OG flag 2:18-2:42 (theirs) +7.9; OG opening 0:00-1:18 (theirs) +0.6.
  - Unfiled: flag and morale with no play -35.0; kills, death penalty and health with no play -6.9; the fight with no play -1.0; where players stand with no play +0.4; the clock and strength with no play +0.5.
  - death: OG Warrior 2 (died 1:13), -3.5 under OG numbers (weak side) 0:58-2:14; 옷옷옷옷 numbers (strong side) 0:58-2:14.
  - return: 옷옷옷옷 Air Ele 3 (died 1:14, back 1:17), -3.5 under OG numbers (weak side) 0:58-2:14; 옷옷옷옷 numbers (strong side) 0:58-2:14.
  - death: OG Warrior 3 (died 1:54), -3.5 under OG numbers (weak side) 0:58-2:14; 옷옷옷옷 numbers (strong side) 0:58-2:14.
  - death: OG Warrior 2 (died 1:54), -3.5 under OG numbers (weak side) 0:58-2:14; 옷옷옷옷 numbers (strong side) 0:58-2:14.
  - death: OG Ritualist 1 (died 1:54), -3.5 under OG numbers (weak side) 0:58-2:14; 옷옷옷옷 numbers (strong side) 0:58-2:14.
  - death: OG 7 Monk (died 2:27), -3.5 under no play.
  - death: OG Warrior 3 (died 2:38), -3.5 under no play.
  - The gaining team's deaths in it (no share): Air Ele 3 1:14.
  - Flags in it: OG's flag returned at 1:44.
- **One v ohno, 1:40 to 2:35** (https://gvg.report/report/1036f735-ead5-51d8-a1d5-51011f898559#map; raw readings 1:25 to 2:50): One +31.3. Shares: flag and morale +26.8; kills, death penalty and health +3.9; the fight -0.2; the clock and strength +0.8. Against: the fight.
  - One's side: nothing filed.
  - ohno's side: nothing filed.
  - Unfiled: flag and morale with no play +26.8; kills, death penalty and health with no play +3.9; the fight with no play -0.2; the clock and strength with no play +0.8.
  - death: ohno Necromancer 2 (died 2:25), +3.9 under no play.
- **BcS v Team, 2:45 to 3:25** (https://gvg.report/report/0fb75f74-f5e5-5f52-acb0-1d363b6cbcb1#map; raw readings 2:30 to 3:15): BcS +27.4. Shares: flag and morale +30.0; kills, death penalty and health -0.6; the fight -1.8; where players stand -0.5; the clock and strength +0.3. Against: kills, death penalty and health, the fight, where players stand.
  - BcS's side: Team flag 2:17-3:05 (theirs) +3.8.
  - Team's side: Team flag 2:17-3:05 -3.8.
  - Unfiled: flag and morale with no play +26.2; health and death penalty -0.6; the fight with no play -1.8; where players stand with no play -0.5; the clock and strength with no play +0.3.
  - Flags in it: BcS's flag captured at 2:57; Team's flag captured at 3:06.
- **옷옷옷옷 v Men, 6:35 to 7:05** (https://gvg.report/report/36a65ac6-e25a-5d66-a8ed-2bf1032f243a#map; raw readings 6:35 to 7:20): 옷옷옷옷 -13.3. Shares: flag and morale -24.2; kills, death penalty and health +11.0; the fight +0.1; where players stand -0.4; the clock and strength +0.1. Against: kills, death penalty and health, the fight, the clock and strength.
  - 옷옷옷옷's side: Men numbers (up) 4:44-7:52 (theirs) +10.8.
  - Men's side: Men numbers (up) 4:44-7:52 -10.8.
  - Unfiled: flag and morale with no play -24.2; the clock and strength with no play +0.1.
- **One v ohno, 3:25 to 4:10** (https://gvg.report/report/1036f735-ead5-51d8-a1d5-51011f898559#map; raw readings 3:20 to 4:25): One +35.3. Shares: flag and morale +22.7; kills, death penalty and health +0.9; the fight +8.0; where players stand +1.4; the clock and strength +2.3.
  - One's side: One numbers (up) 3:14-4:04 +8.9; One flag 4:10-5:04 -0.4.
  - ohno's side: ohno numbers (down) 3:14-4:04 -8.9; ohno flag 4:06-5:08 +0.4.
  - Unfiled: flag and morale with no play +23.1; the fight with no play +0.7; where players stand with no play +0.7; the clock and strength with no play +2.3.
  - death: ohno Necromancer 1 (died 3:31), +0.9 under One numbers (up) 3:14-4:04; ohno numbers (down) 3:14-4:04.
- **One v ohno, 2:50 to 3:15** (https://gvg.report/report/1036f735-ead5-51d8-a1d5-51011f898559#map; raw readings 2:50 to 3:20): One -27.7. Shares: flag and morale -22.9; kills, death penalty and health -0.8; the fight -3.6; where players stand -0.5; the clock and strength +0.1. Against: the clock and strength.
  - One's side: One numbers (up) 3:14-4:04 -0.7.
  - ohno's side: ohno numbers (down) 3:14-4:04 +0.7.
  - Unfiled: flag and morale with no play -22.9; kills, death penalty and health with no play -0.8; the fight with no play -2.9; where players stand with no play -0.5; the clock and strength with no play +0.1.
  - death: One Prot (died 3:07), -0.8 under no play.
  - The gaining team's deaths in it (no share): 7 Monk 2:59.

### The test moments

**RACK v OG, 6:35 to 6:40** (https://gvg.report/report/af756cd3-e7c6-5ef2-a156-826ef30ca698#map)
- **RACK v OG, 6:15 to 6:40** (https://gvg.report/report/af756cd3-e7c6-5ef2-a156-826ef30ca698#map; raw readings 6:20 to 6:50): RACK -44.2. Shares: flag and morale -44.4; kills, death penalty and health -1.4; the fight +1.9; where players stand -0.3; the clock and strength -0.1. Against: the fight.
  - RACK's side: RACK boost 6:27-7:02 -44.5; RACK numbers (strong side) 6:44-7:10 +2.5; OG base res 5:40-6:30 (theirs) -1.8; RACK split (defender) 6:04-6:44 -0.5; RACK split (defender) 6:22-6:44 -0.5; RACK split (defender) 6:42-7:56 +0.4; OG flag 5:50-7:00 (theirs) +0.1.
  - OG's side: OG flag 5:50-7:00 +44.4; OG numbers (weak side) 6:44-7:10 -2.5; OG base res 5:40-6:30 +1.8; OG split (attacker) 6:04-6:44 +1.0; OG split (attacker) 6:42-7:56 -0.4.
  - Unfiled: health and death penalty -1.2; the fight with no play +1.4; the clock and strength with no play -0.1.

**MBP v Crew, 18:46 to 19:46** (https://gvg.report/report/b2611ae9-afb9-5829-a97a-a9b81a7afc56#map)
- **MBP v Crew, 19:25 to 20:10** (https://gvg.report/report/b2611ae9-afb9-5829-a97a-a9b81a7afc56#map; raw readings 19:25 to 20:10): MBP -42.1. Shares: flag and morale -5.9; kills, death penalty and health -27.4; the fight -8.5; where players stand -0.4; the clock and strength +0.2. Against: the clock and strength.
  - MBP's side: MBP numbers (down) 19:14-20:10 -36.4; MBP flag 18:46-20:10 -5.9.
  - Crew's side: Crew numbers (up) 19:14-22:02 +36.4; Crew flag 19:29-20:10 +6.1; MBP flag 18:46-20:10 (theirs) -0.2.
  - Unfiled: the clock and strength with no play +0.2.
  - death: MBP 8 Monk (died 19:39), -9.1 under Crew numbers (up) 19:14-22:02; MBP numbers (down) 19:14-20:10.
  - death: MBP Stand Mes (died 19:44), -9.1 under Crew numbers (up) 19:14-22:02; MBP numbers (down) 19:14-20:10.
  - death: MBP 7 Monk (died 20:05), -9.1 under Crew numbers (up) 19:14-22:02; MBP numbers (down) 19:14-20:10.
  - Flags in it: Crew's flag captured at 19:21.

**One v Team, 22:55 to 23:15** (https://gvg.report/report/9fb1069f-7f28-563b-a567-81ad4186deaf#map)
- **One v Team, 22:50 to 23:15** (https://gvg.report/report/9fb1069f-7f28-563b-a567-81ad4186deaf#map; raw readings 22:45 to 23:20; the match's last swing, One's Lord killed): One -90.6. Shares: flag and morale -0.5; the fight +0.9; pit NPCs +6.5; the Lord and the 28:00 tiebreak -92.8; where players stand -4.9; the clock and strength +0.3. Against: the fight, pit NPCs, the clock and strength. Kills with no death moved to the Lord: -40.9.
  - One's side: One split (attacker) 22:26-23:16 -89.5; One numbers (down) 22:30-23:14 -2.1.
  - Team's side: Team split (defender) 22:26-23:16 +92.5; One numbers (down) 22:30-23:14 (theirs) -0.9.
  - Unfiled: flag and morale with no play -0.5; the Lord and the 28:00 tiebreak with no play +0.2; where players stand with no play +1.1; the clock and strength with no play +0.3.

**Book v Fun, 1:55 to 2:20** (https://gvg.report/report/3a0261fe-fdf0-5460-af56-05f37c5e3186#map)
- **Book v Fun, 1:40 to 2:50** (https://gvg.report/report/3a0261fe-fdf0-5460-af56-05f37c5e3186#map; raw readings 1:30 to 3:05): Book +90.2. Shares: flag and morale -4.1; kills, death penalty and health +43.4; the fight +6.8; pit NPCs -4.2; the Lord and the 28:00 tiebreak +53.2; where players stand -6.3; the clock and strength +1.3. Against: flag and morale, pit NPCs, where players stand.
  - Book's side: Book split (attacker) 1:04-2:42 +56.3; Fun numbers (up) 0:36-1:42 (theirs) +30.4; Book flag 0:00-2:40 -5.4; Book split (attacker) 2:22-2:46 +4.6; Book pinned 0:20-1:44 -1.7; Book flag 2:33-2:44 +1.5.
  - Fun's side: Fun split (defender) 1:04-2:42 -54.6; Fun numbers (up) 0:36-1:42 -30.6; Fun split (defender) 2:22-2:46 -9.0; Fun opening 0:00-2:20 +5.5; Fun boost 1:53-2:28 +4.0; Book flag 2:33-2:44 (theirs) -1.5; Fun flag 0:00-2:20 +1.0; Book flag 0:00-2:40 (theirs) -0.7.
  - Unfiled: flag and morale with no play -0.2; the fight with no play +2.4; where players stand with no play +0.8; the clock and strength with no play +1.3.
  - return: Book 7 Monk (died 1:09, back 1:59), +8.7 under Fun numbers (up) 0:36-1:42.
  - return: Book Mesmer (died 1:09, back 1:59), +8.7 under Fun numbers (up) 0:36-1:42.
  - return: Book 8 Monk (died 1:14, back 1:59), +8.7 under Fun numbers (up) 0:36-1:42.
  - death: Fun 8 Monk (died 2:02), +8.7 under Book split (attacker) 1:04-2:42; Fun split (defender) 1:04-2:42.
  - death: Fun 7 Monk (died 2:35), +8.7 under Book split (attacker) 1:04-2:42; Book split (attacker) 2:22-2:46; Fun split (defender) 2:22-2:46.
  - Flags in it: Fun's flag captured at 2:20; Book's flag captured at 2:45.

### Twenty swings drawn at random (for Fable Analysis to read; seed 20261204)

- **HC v Men, 2:25 to 2:50** (https://gvg.report/report/029c0e7c-f732-5f44-ab2d-b41a6cd0b2d7#map; raw readings 2:15 to 2:55): HC +5.2. Shares: flag and morale +1.2; kills, death penalty and health -2.1; the fight +3.9; where players stand +2.2. Against: kills, death penalty and health, the clock and strength.
  - HC's side: HC flag 1:55-2:28 +7.6; HC split (attacker's main team) 1:58-3:14 -1.9; HC split (defender) 2:30-3:12 +0.8; HC split (attacker) 2:22-2:46 +0.6; HC split (attacker) 2:44-3:14 +0.4; HC split (defender) 1:56-4:00 +0.1; HC split (attacker) 1:58-3:14 +0.1.
  - Men's side: HC flag 1:55-2:28 (theirs) -7.6; HC split (attacker's main team) 1:58-3:14 (theirs) +2.1; Men split (defender) 2:44-3:14 -0.6; Men split (attacker) 2:30-3:12 -0.6; Men split (attacker) 1:56-4:00 -0.5; Men split (defender) 1:58-3:14 -0.5.
  - Unfiled: flag and morale with no play -6.3; the fight with no play +3.9.
  - Flags in it: HC's flag captured at 2:29; Men's flag captured at 2:49.
- **BcS v RJT, 12:35 to 13:45** (https://gvg.report/report/064d60c1-c732-562b-a2e3-e0fd8cb3e3ff#map; raw readings 12:30 to 13:30): BcS -18.6. Shares: flag and morale -3.1; kills, death penalty and health -5.3; the fight -1.1; pit NPCs -9.4; the clock and strength +0.2. Against: the clock and strength.
  - BcS's side: BcS numbers (weak side) 12:04-14:34 -6.4; BcS split (attacker) 12:10-14:34 -4.7; BcS pinned 12:12-14:24 -4.7.
  - RJT's side: RJT split (defender) 12:10-14:34 +9.4; RJT numbers (strong side) 12:04-14:34 +6.4.
  - Unfiled: flag and morale with no play -3.1; the clock and strength with no play +0.2.
- **push v chic, 4:05 to 4:45** (https://gvg.report/report/1647abd6-80ea-5b33-a80e-8eb00e937da3#map; raw readings 3:50 to 4:45): push +13.9. Shares: flag and morale +3.6; kills, death penalty and health +2.0; the fight +6.3; where players stand +0.6; the clock and strength +1.3.
  - push's side: push numbers (strong side) 4:28-5:00 +4.8; push boost 3:55-4:30 +3.8; push numbers (strong side) 2:40-3:52 +2.0; push split (defender) 4:22-5:02 +0.6.
  - chic's side: chic numbers (weak side) 4:28-5:00 -4.8; chic flag 4:05-4:37 -3.8; chic numbers (weak side) 2:40-3:52 -2.0; chic split (attacker) 4:22-5:02 -0.6.
  - Unfiled: flag and morale with no play -0.2; the fight with no play +1.4; where players stand with no play +0.2; the clock and strength with no play +1.3.
  - return: push Monk 4 (WoC) (died 3:50, back 3:59), +2.0 under chic numbers (weak side) 2:40-3:52; push numbers (strong side) 2:40-3:52.
  - The gaining team's deaths in it (no share): Monk 4 (WoC) 3:50.
  - Flags in it: push's flag captured at 4:38.
- **ohno v One, 9:00 to 9:30** (https://gvg.report/report/18b0e3e7-f4e4-5464-a9d6-47e1ee2013dc#map; raw readings 9:05 to 9:40): ohno -5.4. Shares: flag and morale -0.8; kills, death penalty and health -1.1; the fight -3.2; where players stand -0.1; the clock and strength -0.1.
  - ohno's side: ohno numbers (up) 9:02-9:14 -4.1; ohno flag 8:11-10:11 -0.8.
  - One's side: One numbers (down) 9:02-9:14 +4.1; ohno flag 8:11-10:11 (theirs) +2.8; One flag 6:21-9:21 -2.0.
  - Unfiled: a return, death with no play -1.1; the fight with no play +0.1; where players stand with no play +0.7; the clock and strength with no play -0.1.
  - return: One Prot (died 8:30, back 9:13), -1.1 under no play.
- **OG v BcS, 8:30 to 9:15** (https://gvg.report/report/1daf140d-efb3-5b8d-aa20-14f36371b766#map; raw readings 8:30 to 9:25): OG -22.2. Shares: flag and morale -3.9; kills, death penalty and health -16.4; the fight -7.4; where players stand +4.5; the clock and strength +1.0. Against: where players stand, the clock and strength.
  - OG's side: OG numbers (weak side) 8:32-10:02 -21.6; BcS flag 8:50-13:10 (theirs) -3.1; OG split (attacker) 3:36-10:32 +2.2; OG flag 8:26-9:10 -0.7.
  - BcS's side: BcS numbers (strong side) 8:32-10:02 +14.7; BcS flag 8:50-13:10 +7.3; BcS split (defender's main team) 3:36-10:32 +7.3; BcS flag 7:37-9:01 -3.5; BcS split (defender) 3:36-10:32 -1.8; BcS split (defender) 5:56-9:32 -0.9.
  - Unfiled: the clock and strength with no play +1.0.
  - death: OG Prot (died 9:04), -16.4 under BcS numbers (strong side) 8:32-10:02; BcS split (defender's main team) 3:36-10:32; OG numbers (weak side) 8:32-10:02.
  - Flags in it: OG's flag captured at 8:47; BcS's flag captured at 8:50.
- **Book v Dz, 11:45 to 11:50** (https://gvg.report/report/35d3d325-ece5-5668-a130-07fd524c3978#map; raw readings 11:45 to 12:00): Book -16.6. Shares: flag and morale -0.1; kills, death penalty and health -16.8; the fight +0.9; where players stand -0.6. Against: the fight.
  - Book's side: Book numbers (up) 11:20-11:50 -9.6; Book push flagger 11:10-11:40 -4.2; Book base res 11:31-12:21 +1.2; Dz pinned 11:56-13:00 (theirs) +0.4.
  - Dz's side: Dz numbers (down) 11:20-11:50 +9.9; Dz flagger pushed 11:10-11:40 +4.2; Book base res 11:31-12:21 (theirs) -1.5; Dz pinned 11:56-13:00 -0.4.
  - Unfiled: flag and morale with no play -0.1; a return, death with no play -4.2; where players stand with no play -0.1.
  - return: Dz Prot (died 11:11, back 11:50), -4.2 under no play.
  - return: Dz 7 Monk (died 11:20, back 11:50), -4.2 under Book numbers (up) 11:20-11:50; Dz numbers (down) 11:20-11:50.
  - return: Dz Paragon 2 (died 11:29, back 11:50), -4.2 under Book numbers (up) 11:20-11:50; Dz numbers (down) 11:20-11:50.
  - return: Dz Mesmer (died 11:33, back 11:50), -4.2 under Book push flagger 11:10-11:40; Dz flagger pushed 11:10-11:40.
  - The gaining team's deaths in it (no share): Warrior 11:50.
- **Apes v fM, 12:00 to 12:50** (https://gvg.report/report/365bffbf-d72b-56fd-ae1a-6fdf2724a4d4#map; raw readings 12:00 to 12:40): Apes +9.1. Shares: flag and morale -4.4; kills, death penalty and health +2.2; the fight +1.7; the Lord and the 28:00 tiebreak +8.7; where players stand +0.2; the clock and strength +0.6. Against: flag and morale.
  - Apes's side: fM numbers (weak side) 11:58-12:26 (theirs) -4.5; Apes pinned 11:00-13:00 +4.5; Apes split (attacker) 11:28-12:10 +4.4; Apes split (attacker) 12:08-13:22 +0.1.
  - fM's side: fM split (defender) 11:28-12:10 -8.7; fM numbers (weak side) 11:58-12:26 +4.2; fM split (defender) 12:08-13:22 +0.1.
  - Unfiled: flag and morale with no play -4.4; health and death penalty +5.4; the fight with no play +3.1; the clock and strength with no play +0.6.
- **RACK v OG, 16:40 to 17:05** (https://gvg.report/report/3c3b8d0e-134a-5580-a75d-a2d6a3666371#map; raw readings 16:45 to 17:00): RACK +13.8. Shares: kills, death penalty and health +7.5; the fight +5.4; where players stand +1.0; the clock and strength -0.2. Against: the clock and strength.
  - RACK's side: RACK numbers (weak side) 16:50-17:52 +3.6.
  - OG's side: OG numbers (strong side) 16:50-17:52 -3.6.
  - Unfiled: kills, death penalty and health with no play +7.5; the fight with no play +1.8; where players stand with no play +1.0; the clock and strength with no play -0.2.
  - death: OG Monk 5 (WoC) (died 16:42), +7.5 under no play.
  - Flags in it: OG's flag captured at 16:34.
- **RACK v OG, 20:50 to 21:05** (https://gvg.report/report/3c3b8d0e-134a-5580-a75d-a2d6a3666371#map; raw readings 20:35 to 20:50): RACK -5.3. Shares: flag and morale +6.0; kills, death penalty and health -9.5; the fight -1.8. Against: flag and morale.
  - RACK's side: RACK flag 20:35-20:59 +6.3; RACK flag 20:45-22:14 -0.3.
  - OG's side: RACK flag 20:35-20:59 (theirs) -6.3; RACK flag 20:45-22:14 (theirs) +0.3.
  - Unfiled: health and death penalty -9.5; the fight with no play -1.8.
  - Flags in it: RACK's flag captured at 20:36; OG's flag captured at 20:59.
- **RACK v MBP, 3:10 to 4:15** (https://gvg.report/report/6c735341-b959-5a14-ace0-2dba21615bec#map; raw readings 3:20 to 4:20): RACK -6.1. Shares: flag and morale +0.3; kills, death penalty and health -1.0; the fight -4.6; where players stand +0.4; the clock and strength -1.2. Against: flag and morale, where players stand.
  - RACK's side: RACK flag 3:33-4:17 -3.0; RACK split (defender) 2:08-5:12 +0.3; RACK flag 2:55-4:01 -0.1.
  - MBP's side: MBP flag 4:07-4:17 +3.2; MBP split (attacker) 2:08-5:12 -0.3; MBP flag 3:22-4:07 -0.1.
  - Unfiled: flag and morale with no play +3.3; health and death penalty -1.0; the fight with no play -4.6; the clock and strength with no play -1.2.
  - Flags in it: MBP's flag captured at 3:41; RACK's flag captured at 3:47; MBP's flag captured at 4:08; RACK's flag captured at 4:18.
- **Men v Dz, 11:50 to 12:20** (https://gvg.report/report/725ca9c1-1c77-5c7b-a26f-d07e2af003a9#map; raw readings 11:45 to 12:35): Men +5.2. Shares: flag and morale -2.3; kills, death penalty and health +5.6; the fight +0.6; where players stand +1.5; the clock and strength -0.1. Against: flag and morale, the clock and strength.
  - Men's side: Men split (attacker's main team) 11:48-12:22 +6.1; Men flag 11:28-12:35 -2.3; Men split (attacker) 11:48-12:22 +0.5; Men split (defender) 11:50-12:20 +0.5.
  - Dz's side: Men split (attacker's main team) 11:48-12:22 (theirs) -5.5; Men flag 11:28-12:35 (theirs) +2.3; Dz split (defender) 11:48-12:22 -0.8; Dz split (attacker) 11:50-12:20 -0.8.
  - Unfiled: the fight with no play +0.6; the clock and strength with no play -0.1.
- **BcS v Book, 23:15 to 23:50** (https://gvg.report/report/773967ee-0700-53f9-a9eb-b80aa0e8ae05#map; raw readings 23:20 to 24:05): BcS -6.5. Shares: flag and morale -20.0; kills, death penalty and health +13.1; the fight -2.2; the Lord and the 28:00 tiebreak -4.2; where players stand +6.7. Against: kills, death penalty and health, where players stand, the clock and strength.
  - BcS's side: BcS flag 23:38-24:02 -7.5; Book split (defender's main team) 23:44-24:04 (theirs) +7.4; Book split (attacker's main team) 23:36-24:10 (theirs) +5.5; BcS split (attacker) 23:44-24:04 +1.2; BcS split (attacker) 23:22-23:46 +1.1; BcS split (defender) 23:00-23:38 +1.0; BcS split (attacker) 23:36-23:54 -0.8; BcS split (defender) 23:36-24:10 +0.6; BcS split (attacker) 24:02-24:22 -0.5; Book split (attacker's main team) 23:00-23:38 (theirs) +0.2.
  - Book's side: Book split (defender's main team) 23:44-24:04 -7.9; BcS flag 23:38-24:02 (theirs) +7.5; Book split (attacker's main team) 23:36-24:10 -5.6; Book split (attacker's main team) 23:00-23:38 -0.7; Book pinned 21:56-23:32 -0.6; Book split (defender) 23:22-23:46 -0.5; Book split (defender) 23:36-23:54 +0.5; Book split (defender) 23:44-24:04 -0.5; Book split (attacker) 23:00-23:38 -0.5; Book split (defender) 24:02-24:22 +0.3; Book split (attacker) 23:36-24:10 -0.2.
  - Unfiled: flag and morale with no play -12.5; the fight with no play -2.2.
- **BcS v Book, 25:40 to 27:00** (https://gvg.report/report/773967ee-0700-53f9-a9eb-b80aa0e8ae05#map; raw readings 25:25 to 27:00): BcS +66.8. Shares: flag and morale +1.6; kills, death penalty and health +35.8; the fight -7.0; the Lord and the 28:00 tiebreak +25.2; where players stand +11.2. Against: the fight, the clock and strength.
  - BcS's side: BcS lord 24:51-27:54 +18.5; BcS split (defender) 25:32-26:04 +14.4; BcS split (attacker) 24:38-27:30 +14.2; BcS split (defender) 25:14-26:24 +10.6; BcS split (attacker) 24:02-24:22 +6.0; BcS split (defender) 26:34-27:10 +4.8; Book base res 25:40-26:30 (theirs) -4.1; BcS boost 25:32-26:17 +3.8; BcS split (defender) 26:22-26:36 +2.7; BcS split (defender) 26:02-26:24 +2.1; BcS pinned 26:00-26:20 -1.9; BcS pinned 26:48-28:00 +0.9.
  - Book's side: Book lord 24:51-27:54 -21.5; Book split (defender) 24:38-27:30 -16.0; Book split (attacker) 25:14-26:24 -12.4; Book split (attacker's main team) 25:14-26:24 -9.4; Book split (defender) 24:02-24:22 -6.0; Book split (attacker) 26:34-27:10 -5.2; Book base res 25:40-26:30 +4.1; BcS boost 25:32-26:17 (theirs) -3.8; Book split (attacker) 26:22-26:36 -2.8; Book split (defender) 26:00-26:28 +0.8; Book split (attacker's main team) 26:22-26:36 +0.2.
  - Unfiled: flag and morale with no play -2.1; the fight with no play -2.9.
  - return: BcS Necromancer (died 24:19, back 26:00), +6.0 under BcS split (attacker) 24:02-24:22; Book split (defender) 24:02-24:22.
  - return: BcS Warrior (died 25:44, back 26:00), +6.0 under BcS split (attacker) 24:38-27:30; Book split (defender) 24:38-27:30.
  - death: Book Prot (died 26:20), +6.0 under BcS lord 24:51-27:54; BcS split (defender) 25:14-26:24; BcS split (defender) 26:02-26:24; Book lord 24:51-27:54; Book split (attacker) 25:14-26:24.
  - death: Book AoB Derv (died 26:31), +6.0 under BcS lord 24:51-27:54; BcS split (defender) 26:22-26:36; Book lord 24:51-27:54; Book split (attacker) 26:22-26:36.
  - death: Book Prot (died 26:34), +6.0 under BcS lord 24:51-27:54; Book lord 24:51-27:54.
  - death: Book Ranger (died 26:58), +6.0 under BcS lord 24:51-27:54; BcS split (defender) 26:34-27:10; Book lord 24:51-27:54; Book split (attacker) 26:34-27:10.
  - The gaining team's deaths in it (no share): Warrior 25:44, AoB Derv 26:25.
- **True v BcS, 14:15 to 15:00** (https://gvg.report/report/9eb1f93e-56a4-5026-ab72-71bb887c4e31#map; raw readings 14:00 to 14:50): True +7.3. Shares: flag and morale +16.4; kills, death penalty and health -14.1; the fight -0.5; pit NPCs +1.4; the Lord and the 28:00 tiebreak +3.4; where players stand +0.9; the clock and strength -0.2. Against: kills, death penalty and health, the fight, the clock and strength.
  - True's side: True numbers (weak side) 13:52-14:50 -14.2; True flag 13:04-14:11 -3.8; True split (defender) 14:22-15:46 +2.4; True split (attacker) 14:02-14:22 +2.0; True split (attacker) 13:50-14:04 +0.9; BcS flag 14:23-16:28 (theirs) +0.2.
  - BcS's side: BcS split (defender's main team) 14:02-14:22 +7.3; BcS numbers (strong side) 13:52-14:50 +7.3; True flag 13:04-14:11 (theirs) +3.8; BcS split (attacker's main team) 14:22-15:46 -2.6; BcS split (attacker) 14:22-15:46 -1.3; BcS split (defender) 14:02-14:22 -1.1; BcS split (defender) 13:50-14:04 -0.6; BcS flag 14:23-16:28 -0.2.
  - Unfiled: flag and morale with no play +20.1; the clock and strength with no play -0.2.
  - The gaining team's deaths in it (no share): Ritualist 14:01, 8 Monk 14:18.
  - Flags in it: BcS's flag captured at 14:12; True's flag captured at 14:11.
- **HC v hdm, 7:20 to 8:05** (https://gvg.report/report/af831111-a724-5a33-ad1d-e01bebeaac6e#map; raw readings 7:10 to 8:20): HC +33.8. Shares: flag and morale -0.6; kills, death penalty and health +21.1; the fight -0.5; pit NPCs +3.3; the Lord and the 28:00 tiebreak +11.2; where players stand +0.9; the clock and strength -1.6. Against: flag and morale, the fight, the clock and strength.
  - HC's side: HC numbers (down) 6:40-7:58 +28.0; HC pinned 7:24-8:00 +17.2; HC pinned 8:00-8:12 -6.6; hdm flag 8:01-9:21 (theirs) +2.9; hdm base res 7:40-8:30 (theirs) -2.8; hdm numbers (down) 7:58-8:10 (theirs) +0.1.
  - hdm's side: hdm numbers (up) 6:40-7:58 -22.9; HC pinned 7:24-8:00 (theirs) -15.9; hdm numbers (down) 7:58-8:10 +5.2; hdm base res 7:40-8:30 -3.6; hdm flag 8:01-9:21 -2.9; HC pinned 8:00-8:12 (theirs) +1.4.
  - Unfiled: flag and morale with no play -3.5; where players stand with no play +0.1; the clock and strength with no play -1.6.
  - return: HC Monk 4 (WoC) (died 6:41, back 7:58), +3.5 under HC numbers (down) 6:40-7:58; hdm numbers (up) 6:40-7:58.
  - return: HC Prot (died 6:58, back 7:58), +3.5 under HC numbers (down) 6:40-7:58; hdm numbers (up) 6:40-7:58.
  - return: HC Paragon 1 (died 7:04, back 7:58), +3.5 under HC numbers (down) 6:40-7:58; hdm numbers (up) 6:40-7:58.
  - return: HC 7 Monk (died 7:10, back 7:26), +3.5 under HC numbers (down) 6:40-7:58; hdm numbers (up) 6:40-7:58.
  - return: HC Mesmer (died 7:44, back 7:58), +3.5 under HC numbers (down) 6:40-7:58; hdm base res 7:40-8:30; hdm numbers (up) 6:40-7:58.
  - death: hdm Water Ele (died 7:48), +3.5 under HC numbers (down) 6:40-7:58; hdm base res 7:40-8:30; hdm numbers (up) 6:40-7:58.
  - The gaining team's deaths in it (no share): 7 Monk 7:10, Mesmer 7:44.
- **hdm v HC, 5:05 to 6:45** (https://gvg.report/report/bbef1904-cc55-54a4-aea4-ec0367e0d00b#map; raw readings 5:05 to 6:45): hdm -15.9. Shares: flag and morale -2.5; kills, death penalty and health -3.9; the fight -10.3; pit NPCs +0.4; where players stand +0.6; the clock and strength -0.3. Against: pit NPCs, where players stand.
  - hdm's side: hdm flag 4:28-5:19 +4.8; hdm flag 5:19-6:29 -4.7; hdm numbers (strong side) 6:06-6:34 -4.2; hdm flagger pushed 5:42-6:29 +2.4; hdm split (defender) 5:40-6:16 +0.9; hdm split (defender) 6:14-6:36 -0.1.
  - HC's side: HC numbers (weak side) 6:06-6:34 +4.2; HC push flagger 5:42-6:29 -2.4; HC split (attacker) 5:40-6:16 -1.0; HC flag 5:01-5:39 -0.7; HC flag 5:37-6:30 +0.6; HC split (attacker) 6:14-6:36 +0.1.
  - Unfiled: flag and morale with no play -4.9; health and death penalty -3.3; the fight with no play -6.8; pit NPCs with no play +0.4; the clock and strength with no play -0.3.
  - Flags in it: HC's flag captured at 5:04; hdm's flag captured at 5:20; HC's flag captured at 5:40; hdm's flag captured at 6:30; HC's flag captured at 6:30.
- **OG v cope, 6:15 to 6:40** (https://gvg.report/report/c06f6b5d-66e4-5023-aa03-3444f5ad5b57#map; raw readings 6:10 to 6:45): OG -8.8. Shares: flag and morale -9.7; the fight -2.0; where players stand +3.0; the clock and strength -0.1. Against: where players stand.
  - OG's side: OG flag 5:27-6:45 -5.6; OG flag 6:28-7:49 -4.1; OG split (defender) 5:46-9:04 +1.6; OG split (defender) 6:10-6:40 +1.4; OG split (defender) 6:38-7:02 +0.2.
  - cope's side: cope boost 6:16-6:51 +6.7; cope flag 6:28-7:05 +4.1; cope split (attacker) 5:46-9:04 -3.3; OG flag 5:27-6:45 (theirs) -1.1; cope numbers (strong side) 5:36-6:16 +0.1.
  - Unfiled: health and death penalty -0.7; the fight with no play -1.5; the clock and strength with no play -0.1.
  - Flags in it: cope's flag captured at 6:33.
- **Team v Apes, 20:45 to 21:10** (https://gvg.report/report/d48b3b17-3494-5f76-acd4-904db81d1d64#map; raw readings 20:30 to 21:15): Team -6.3. Shares: flag and morale +0.2; kills, death penalty and health +6.5; the fight +0.8; the Lord and the 28:00 tiebreak -6.8; where players stand -6.2; the clock and strength -0.7. Against: flag and morale, kills, death penalty and health, the fight.
  - Team's side: Team split (defender) 20:18-21:12 -9.7; Team numbers (strong side) 19:42-21:08 +7.1; Team split (defender) 21:10-21:38 -0.5.
  - Apes's side: Apes numbers (weak side) 19:42-21:08 -8.2; Apes split (attacker) 20:18-21:12 +7.4; Apes pinned 21:00-22:00 +3.7; Apes split (attacker) 21:10-21:38 +0.3.
  - Unfiled: flag and morale with no play +0.2; health and death penalty -2.5; the fight with no play -0.2; the clock and strength with no play -0.7.
  - The gaining team's deaths in it (no share): Mesmer 20:28, Warrior 21:09.
- **Crew v Rudi, 3:50 to 4:30** (https://gvg.report/report/d9099718-a6ea-56f2-a176-17e30b378dc3#map; raw readings 3:35 to 4:20): Crew -17.4. Shares: flag and morale -4.7; kills, death penalty and health -12.7; the fight -0.6; where players stand +0.3; the clock and strength +0.3. Against: where players stand, the clock and strength.
  - Crew's side: Crew numbers (up) 2:50-3:42 -6.5; Rudi flag 3:43-4:53 (theirs) -2.5; Crew flag 4:06-5:08 -2.1.
  - Rudi's side: Crew numbers (up) 2:50-3:42 (theirs) +6.5; Rudi flag 3:43-4:53 +4.7.
  - Unfiled: kills, death penalty and health with no play -6.3; the fight with no play -0.4; where players stand with no play +0.3; the clock and strength with no play +0.3.
  - return: Rudi Mes/A (died 2:58, back 3:59), -6.3 under Crew numbers (up) 2:50-3:42.
  - death: Crew Warrior (died 3:57), -6.3 under no play.
- **Men v HC, 6:15 to 7:05** (https://gvg.report/report/faec428a-5b92-54d1-a28c-b79c7f27cfcf#map; raw readings 6:10 to 7:10): Men -27.6. Shares: flag and morale -13.3; kills, death penalty and health -9.9; the fight -7.8; pit NPCs +0.8; where players stand +2.6. Against: pit NPCs, where players stand, the clock and strength.
  - Men's side: Men flag 6:43-8:55 -12.3; Men flag 4:51-6:23 -11.3; HC boost 6:21-6:56 (theirs) +9.7; Men numbers (weak side) 5:52-6:36 -8.7; Men split (defender) 5:34-7:12 -4.2; Men split (defender) 5:46-6:36 +1.2; Men split (attacker) 6:20-6:38 +1.0; Men flag 2:12-6:15 +0.9; Men split (attacker) 6:36-7:00 -0.5; Men push flagger 7:06-7:57 -0.3.
  - HC's side: Men flag 6:43-8:55 (theirs) +12.1; HC numbers (strong side) 5:52-6:36 +6.4; HC boost 6:21-6:56 -5.7; HC split (attacker's main team) 5:34-7:12 +3.4; HC flag 4:02-6:23 +3.2; HC flag 4:10-6:23 +3.2; HC split (attacker) 6:48-7:12 +1.7; HC split (attacker) 5:34-7:12 +1.0; HC split (attacker) 5:46-6:36 -0.9; HC split (defender) 6:20-6:38 -0.9; HC flagger pushed 7:06-7:57 +0.5; HC split (defender) 6:36-7:00 +0.2; HC split (attacker) 6:34-6:50 +0.2.
  - Unfiled: the fight with no play -3.2.
  - death: Men Monk 4 (WoC) (died 6:31), -4.9 under HC numbers (strong side) 5:52-6:36; HC split (attacker's main team) 5:34-7:12; Men numbers (weak side) 5:52-6:36.
  - death: Men 8 Monk (died 6:57), -4.9 under HC split (attacker's main team) 5:34-7:12; HC split (attacker) 5:34-7:12; HC split (attacker) 6:48-7:12; Men split (defender) 5:34-7:12.
  - Flags in it: HC's flag captured at 6:23; Men's flag captured at 6:29.

## What it found, against the call's expectations

(Figures after Fable Analysis 3's two changes, `docs/fable/price-m9-read.md` section 3: a last swing's kills share with no death goes to the Lord;
the Lord's share under splits is counted apart. The first run's figures were coverage 66.3%, health and death penalty 4.8%.)

- **Swing points a match: 106** (the swings' net size 91), against the call's "about half the 313 points a match". The steady price and the 5-point
  cut take out more than the flicker: drift is 18,731 points in all (19 a match), 94% of it inside a play.
- **Coverage: 66.5%**, against the expected 50 to 60%; **59.7%** if the Lord's share filed under a split is counted unfiled (6.9% of swing points
  sit there until the push on the Lord is a play of its own, R-1010; 3.1% of side points are on the split defender's side, the misnamed side when a
  main team is on the Lord). Filing by team lifts it: a share with a play of only one team is filed (17.8% of swing points). By five minutes it rises
  from 62.3% (0:00 to 5:00) to 92.5% (25:00 to the end). Without each match's last swing: 65.2%.
- **The largest unfiled kind** is not one: the fight with no play 10.3%, kills with no play 8.5% (deaths no covering play names, at no main-fight play),
  flag and morale 5.1%, health and death penalty 4.5%, a return whose death had no play 2.3%. Fable Analysis reads the first four as one hole, a
  fight breaking with no play, about a quarter of swing points through the first twenty minutes.
- **A match's last swing.** Where the match ends at a Lord kill, the kills part of the price swings in the last readings with no death recorded (the
  table's count of players alive changes as the match ends): Dz v hook 9:05 to 9:10, no death of Dz; One v Team 23:15, no death at all. That kills share
  now joins the Lord's (0.5% of swing points moved). Where the last swing holds a death or a return, its kills share is filed by them as before.
- **Flag and morale with no play** (5.1%): 0.3% is in a match's last swing; the ten largest are flag captures and returns with no flag play on either
  side (BcS v Crew 8:10 to 9:05 is not a match's end: BcS's flag returned at 9:01, with no flag play of either team then).
- **Swings that could not be shared out** (the raw move against the steady swing): 0.1% of swing points, under the 1% line.

**The test moments against the call:**
- RACK v OG 6:35 to 6:40: one swing (6:15 to 6:40 on the steady price), RACK -44.2, flag and morale -44.4. Filed under RACK's flag play (its boost
  play, which the narrow map counts with flag) on RACK's side and OG's flag play on OG's, not under the split it sits inside: **as expected.**
- MBP v Crew 18:46 to 19:46: the swing is 19:25 to 20:10, MBP -42.1 (no swing of 5 points on the steady price before it). MBP's flag answer carries
  the flag and morale share (-5.9); the kills share (-27.4, three deaths of MBP's) is filed under MBP's numbers (down) and Crew's numbers (up), the main
  fight then (MBP's "main team" play of the split ended at 18:54). **The two no longer carry the same -43: as expected**, with the kills under the
  numbers play rather than the main-team play, which had ended.
- One v Team 22:55 to 23:15: one swing, One -90.6, the match's last (One's Lord killed): the Lord -92.8, its kills share with no death now with the
  Lord. Filed under One's split (attacker) and Team's split (defender): the call expected it unfiled; Fable Analysis keeps it under the split, counted
  apart (above), until the push on the Lord is a play.
- Book v Fun 1:55 to 2:20: one swing (1:40 to 2:50), Book +90.2 (kills +43.4, the Lord +53.2). The kills share is filed by its events: Book's three
  who returned at 1:59 go under Fun's numbers (up) 0:36 to 1:42, the play in which they died (on Book's side as Fun's); Fun's two deaths under the
  split. **As expected.**

**Condition 1 of R-1012: not met.** Returns unfiled are 1.3% of swing points, against the line of about 5%; returns filed only because the rule
reaches back to a play whose window had ended are 1.9%; the Lord share unfiled in swings holding a base res is 0.1%.

## Checks (each stops the run, R-460)

A series without parts; a swing counted twice (no step in two swings: none); a swing's shares not adding up to it, or a team's side not adding up to
its own move (none); swings that could not be shared out over 1% of swing points (0.1%). The calibration must be the series' (970818d5). The old count
in coverage.py stopped on batch 18's split targets, whose time is a [start, end] pair; it now reads them at their start, as measurement 6 did.

## Decided by Claude (for Denning to overrule)

- The steady price at a match's first and last 15 s: the middle of as many readings as there are, the same number on each side.
- A swing's shares come from the reading its steady start is taken from to the one its steady end is taken from (the middle value is one of the seven
  readings), scaled by the little the parts' price differs from the series (under 0.02 points), so they add up to the swing exactly.
- Each step is shared through each team's calibration by the secant over the step (the calibration is monotone, so no share turns against its change);
  the calibration's change with the minute goes with the clock and strength.
- A death up to 5 s before a swing's first reading is the swing's (the price counts a death at its next reading). A return is a base res or a raise.
- A death named in a split play goes, on the other side, to the plays of the same split; one named in a push on a flagger, to the flagger pushed.
- Coverage's points are the shares that moved with their swing; a share against its swing is listed, not counted.
- A match's last swing is the one that runs to its last reading or the one before; "ends at a Lord kill" is the plays file's `end_play.lord_killed`.
- The twenty random swings are drawn with a fixed seed (20261204) from all 6,090, so the draw can be made again.
