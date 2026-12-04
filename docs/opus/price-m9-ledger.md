# Measurement 9: the steady price and the ledger by cause (job 2 of the price call; Opus Builder, 4 December 2026)

Directions: `docs/fable/price-call-1.md` Part 1, section 3, job 2; R-1003, R-1009; the five calls the call left open were decided by Fable Analysis 3
(the steady price's pauses, filing by team, where a death was, returns and health, condition 1). Code: branch `price-ledger` (commit 2e05d61b,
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

1,007 matches; 6,090 swings; 106,805.6 swing points (106.1 a match; the swings' net size 91.0 a match).

**Coverage: 66.3%** of swing points filed under a play that concerns their cause (the narrow map): under plays of both teams 48.4%, under one team's only 17.9%.

Unfiled, by name: the fight with no play 10.3%; kills, death penalty and health with no play 8.5%; flag and morale with no play 5.1%; health and death penalty 4.8%; a return, death with no play 2.3%; the clock and strength with no play 1.3%; where players stand with no play 0.6%; the Lord and the 28:00 tiebreak with no play 0.4%; pit NPCs with no play 0.3%; could not be shared out 0.1%.

On each team's side: unfiled 33.7%; its own play 57.3%; the other team's play, as theirs 8.9%.

| Five minutes | Swing points | Coverage | Unfiled, by name |
|---|---|---|---|
| 0:00 to 5:00 | 38,495.5 | 62.3% | the fight with no play 11.8%; kills, death penalty and health with no play 11.2%; health and death penalty 5.1%; flag and morale with no play 4.9%; a return, death with no play 2.3%; the clock and strength with no play 1.6%; where players stand with no play 0.4%; pit NPCs with no play 0.3% |
| 5:00 to 10:00 | 25,739.6 | 63.9% | the fight with no play 10.7%; kills, death penalty and health with no play 9.3%; health and death penalty 5.0%; flag and morale with no play 5.0%; a return, death with no play 3.2%; the clock and strength with no play 1.4%; where players stand with no play 0.8%; pit NPCs with no play 0.4%; the Lord and the 28:00 tiebreak with no play 0.2%; could not be shared out 0.1% |
| 10:00 to 15:00 | 16,364.8 | 65.6% | the fight with no play 10.7%; kills, death penalty and health with no play 7.5%; health and death penalty 5.8%; flag and morale with no play 5.0%; a return, death with no play 2.7%; the clock and strength with no play 1.0%; where players stand with no play 0.8%; the Lord and the 28:00 tiebreak with no play 0.7%; pit NPCs with no play 0.3%; could not be shared out 0.1% |
| 15:00 to 20:00 | 11,735.1 | 68.0% | the fight with no play 10.0%; kills, death penalty and health with no play 5.7%; flag and morale with no play 5.7%; health and death penalty 5.3%; a return, death with no play 2.1%; the clock and strength with no play 1.3%; where players stand with no play 0.9%; the Lord and the 28:00 tiebreak with no play 0.5%; pit NPCs with no play 0.3%; could not be shared out 0.2% |
| 20:00 to 25:00 | 9,543.8 | 74.6% | the fight with no play 7.2%; flag and morale with no play 6.7%; kills, death penalty and health with no play 5.1%; health and death penalty 2.8%; the Lord and the 28:00 tiebreak with no play 1.4%; a return, death with no play 1.1%; where players stand with no play 0.4%; the clock and strength with no play 0.4%; pit NPCs with no play 0.2%; could not be shared out 0.1% |
| 25:00 to the end | 4,926.7 | 91.7% | flag and morale with no play 4.1%; health and death penalty 1.6%; the fight with no play 1.4%; a return, death with no play 0.3%; the Lord and the 28:00 tiebreak with no play 0.3%; where players stand with no play 0.3%; could not be shared out 0.1%; the clock and strength with no play 0.1%; kills, death penalty and health with no play 0.1% |

Filed, by kind of play (points; on both sides): split 46,958.7; numbers 45,400.2; flag 23,854.2; boost 6,077.7; pinned 5,835.7; base res 4,728.6; lord 3,142.1; opening 2,488.5; flagger pushed 1,542.2; push flagger 1,527.7.

Drift (steady price, outside swings): inside a play 17,601.8; outside any play 1,128.7.

### Condition 1 of R-1012 (a base res): not met

- Swings holding a base res at which a player returned: 1,387 (27.8% of swing points); returns in them: 1,459 (5.0%).
- 1. Returns unfiled: **1.3%** of all swing points (the line: about 5%).
- 2. Returns filed under a play whose window had ended before the res: 1.9%.
- 3. The Lord share of those swings, unfiled: 0.1%.

### The 20 largest unfiled swings

| Match | Time | Swing | Unfiled | By name | Link |
|---|---|---|---|---|---|
| Team v RACK | 15:20 to 16:00 | Team +82.2 | 67.9 | flag and morale with no play 6.7; health and death penalty 53.6; the fight with no play 6.5; where players stand with no play 1.2 | https://gvg.report/report/2966a590-a5ee-5ced-a212-686c4e56aa06#map |
| Dz v hook | 8:45 to 9:10 | Dz -76.4 | 64.8 | health and death penalty 58.1; the fight with no play 6.6; the clock and strength with no play 0.2 | https://gvg.report/report/dbdba26a-4c69-520b-a026-21016b590aa5#map |
| hold v BcS | 5:00 to 6:50 | hold -63.0 | 64.1 | flag and morale with no play 12.5; a return, death with no play 18.4; kills, death penalty and health with no play 18.4; the fight with no play 15.4; where players stand with no play -0.9; the clock and strength with no play 0.3 | https://gvg.report/report/480337e8-5e25-5320-a7ff-45522d1bb4b2#map |
| BcS v RJT | 14:40 to 15:00 | BcS +80.0 | 63.0 | flag and morale with no play 7.4; health and death penalty 52.7; the fight with no play 4.4; where players stand with no play -1.6; the clock and strength with no play 0.1 | https://gvg.report/report/064d60c1-c732-562b-a2e3-e0fd8cb3e3ff#map |
| BcS v Team | 5:05 to 5:40 | BcS -54.5 | 59.4 | flag and morale with no play 37.7; kills, death penalty and health with no play 20.7; the fight with no play 1.1; where players stand with no play 0.8; the clock and strength with no play -0.9 | https://gvg.report/report/0fb75f74-f5e5-5f52-acb0-1d363b6cbcb1#map |
| Fun v Crew | 2:00 to 3:10 | Fun +52.2 | 56.7 | kills, death penalty and health with no play 47.2; the fight with no play 9.4; the clock and strength with no play 0.2 | https://gvg.report/report/075cee4a-ce3f-5ea6-af34-31a500f6cb4e#map |
| げえええ v chic | 21:25 to 22:30 | げえええ +66.6 | 54.5 | kills, death penalty and health with no play 42.3; the fight with no play 9.6; where players stand with no play 2.4; the clock and strength with no play 0.2 | https://gvg.report/report/f42e3d5b-2071-56f5-a0b2-ddfbbaa5d47e#map |
| hold v cope | 2:10 to 3:00 | hold +62.4 | 52.9 | kills, death penalty and health with no play 47.4; the fight with no play 4.9; where players stand with no play 0.5 | https://gvg.report/report/a491d469-6397-5630-ae5f-c781f6a04caa#map |
| Men v Team | 0:15 to 2:25 | Men -70.9 | 52.5 | flag and morale with no play 4.3; a return, death with no play 10.8; kills, death penalty and health with no play 27.1; the fight with no play 8.6; where players stand with no play 0.6; the clock and strength with no play 1.1 | https://gvg.report/report/0f3c18b0-3123-5d2d-a09a-1930936ffbc7#map |
| BcS v Crew | 8:10 to 9:05 | BcS -96.7 | 51.6 | flag and morale with no play 52.0; where players stand with no play -0.1; the clock and strength with no play -0.4 | https://gvg.report/report/9058fd45-ae2a-565c-acd9-22836be9d45d#map |
| Dz v True | 3:15 to 5:40 | Dz +60.8 | 51.2 | kills, death penalty and health with no play 40.1; the fight with no play 12.5; pit NPCs with no play 0.6; where players stand with no play 0.1; the clock and strength with no play -2.1 | https://gvg.report/report/b0eb0bf2-0263-5425-ada3-4dc3bb12eefc#map |
| RV v DUM | 11:05 to 12:45 | RV -49.6 | 50.8 | a return, death with no play 14.0; the fight with no play 3.1; pit NPCs with no play 26.7; the Lord and the 28:00 tiebreak with no play 10.9; where players stand with no play -3.7; the clock and strength with no play -0.2 | https://gvg.report/report/ff36af3a-df6e-5df3-a14f-570897b7df1b#map |
| cope v Men | 4:00 to 5:15 | cope +53.9 | 50.7 | flag and morale with no play 47.8; the fight with no play 2.2; the clock and strength with no play 0.8 | https://gvg.report/report/8a3b4cf2-14f1-5d62-a313-2a78eb0b8c98#map |
| Crew v hook | 25:25 to 25:35 | Crew -60.3 | 49.6 | health and death penalty 44.9; the fight with no play 4.8 | https://gvg.report/report/07b6b99a-d32b-5ab2-a6a0-542a1045f980#map |
| Apes v hook | 1:25 to 4:00 | Apes -56.2 | 49.2 | flag and morale with no play 11.4; kills, death penalty and health with no play 26.1; the fight with no play 9.5; pit NPCs with no play -0.2; where players stand with no play 1.4; the clock and strength with no play 0.8 | https://gvg.report/report/f73f66ef-3b62-5857-a032-a0db4c574d97#map |
| Book v hook | 11:30 to 13:05 | Book -67.5 | 46.0 | flag and morale with no play -1.7; a return, death with no play 29.9; kills, death penalty and health with no play 14.9; the fight with no play 3.1; the Lord and the 28:00 tiebreak with no play -0.7; the clock and strength with no play 0.4 | https://gvg.report/report/19f38ea6-59d3-5264-a5a1-8ae0fea2e640#map |
| Book v hook | 23:00 to 23:40 | Book +88.1 | 45.0 | the Lord and the 28:00 tiebreak with no play 44.8; the clock and strength with no play 0.1 | https://gvg.report/report/68400b6e-739a-59f6-aaa0-002a5c87cbd1#map |
| Apes v Book | 15:20 to 15:40 | Apes -28.9 | 44.5 | health and death penalty 43.7; the fight with no play 0.9; the clock and strength with no play -0.1 | https://gvg.report/report/21e6fea5-a7d3-514e-ad9b-d5227f29db62#map |
| ohno v Dz | 3:10 to 4:10 | ohno -52.5 | 44.2 | flag and morale with no play 9.9; kills, death penalty and health with no play 38.2; the fight with no play -5.8; where players stand with no play -0.9; the clock and strength with no play 2.7 | https://gvg.report/report/0ac3b55c-5222-5954-acdb-c264654a916e#map |
| Fun v Apes | 5:20 to 7:30 | Fun -78.7 | 43.1 | flag and morale with no play 4.9; a return, death with no play 19.2; kills, death penalty and health with no play 12.8; the fight with no play 4.6; where players stand with no play 1.2; the clock and strength with no play 0.4 | https://gvg.report/report/3a2d3d65-d3d3-51c6-a041-b3dcee70fb13#map |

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

### The four test moments (shares in win points of the team named first; each team's side in its own sign)

**RACK v OG, 6:35 to 6:40** (https://gvg.report/report/af756cd3-e7c6-5ef2-a156-826ef30ca698#map)
- Swing 6:15 to 6:40 (raw readings 6:20 to 6:50): RACK -44.2. Shares: flag and morale -44.4; kills, death penalty and health -1.4; the fight +1.9; where players stand -0.3; the clock and strength -0.1. Against: the fight.
  - RACK's side: RACK boost 6:27-7:02 -44.5; RACK numbers (strong side) 6:44-7:10 +2.5; OG base res 5:40-6:30 (theirs) -1.8; RACK split (defender) 6:04-6:44 -0.5; RACK split (defender) 6:22-6:44 -0.5; RACK split (defender) 6:42-7:56 +0.4; OG flag 5:50-7:00 (theirs) +0.1.
  - OG's side: OG flag 5:50-7:00 +44.4; OG numbers (weak side) 6:44-7:10 -2.5; OG base res 5:40-6:30 +1.8; OG split (attacker) 6:04-6:44 +1.0; OG split (attacker) 6:42-7:56 -0.4.
  - Unfiled: health and death penalty -1.2; the fight with no play +1.4; the clock and strength with no play -0.1.

**MBP v Crew, 18:46 to 19:46** (https://gvg.report/report/b2611ae9-afb9-5829-a97a-a9b81a7afc56#map)
- Swing 19:25 to 20:10 (raw readings 19:25 to 20:10): MBP -42.1. Shares: flag and morale -5.9; kills, death penalty and health -27.4; the fight -8.5; where players stand -0.4; the clock and strength +0.2. Against: the clock and strength.
  - MBP's side: MBP numbers (down) 19:14-20:10 -36.4; MBP flag 18:46-20:10 -5.9.
  - Crew's side: Crew numbers (up) 19:14-22:02 +36.4; Crew flag 19:29-20:10 +6.1; MBP flag 18:46-20:10 (theirs) -0.2.
  - Unfiled: the clock and strength with no play +0.2.
  - death: MBP 8 Monk (died 19:39), -9.1 under Crew numbers (up) 19:14-22:02; MBP numbers (down) 19:14-20:10.
  - death: MBP Stand Mes (died 19:44), -9.1 under Crew numbers (up) 19:14-22:02; MBP numbers (down) 19:14-20:10.
  - death: MBP 7 Monk (died 20:05), -9.1 under Crew numbers (up) 19:14-22:02; MBP numbers (down) 19:14-20:10.

**One v Team, 22:55 to 23:15** (https://gvg.report/report/9fb1069f-7f28-563b-a567-81ad4186deaf#map)
- Swing 22:50 to 23:15 (raw readings 22:45 to 23:20): One -90.6. Shares: flag and morale -0.5; kills, death penalty and health -40.9; the fight +0.9; pit NPCs +6.5; the Lord and the 28:00 tiebreak -51.8; where players stand -4.9; the clock and strength +0.3. Against: the fight, pit NPCs, the clock and strength.
  - One's side: One split (attacker) 22:26-23:16 -48.3; One numbers (down) 22:30-23:14 -43.3.
  - Team's side: Team split (defender) 22:26-23:16 +51.3; One numbers (down) 22:30-23:14 (theirs) +40.3.
  - Unfiled: flag and morale with no play -0.5; health and death penalty +0.2; where players stand with no play +1.1; the clock and strength with no play +0.3.

**Book v Fun, 1:55 to 2:20** (https://gvg.report/report/3a0261fe-fdf0-5460-af56-05f37c5e3186#map)
- Swing 1:40 to 2:50 (raw readings 1:30 to 3:05): Book +90.2. Shares: flag and morale -4.1; kills, death penalty and health +43.4; the fight +6.8; pit NPCs -4.2; the Lord and the 28:00 tiebreak +53.2; where players stand -6.3; the clock and strength +1.3. Against: flag and morale, pit NPCs, where players stand.
  - Book's side: Book split (attacker) 1:04-2:42 +56.3; Fun numbers (up) 0:36-1:42 (theirs) +30.4; Book flag 0:00-2:40 -5.4; Book split (attacker) 2:22-2:46 +4.6; Book pinned 0:20-1:44 -1.7; Book flag 2:33-2:44 +1.5.
  - Fun's side: Fun split (defender) 1:04-2:42 -54.6; Fun numbers (up) 0:36-1:42 -30.6; Fun split (defender) 2:22-2:46 -9.0; Fun opening 0:00-2:20 +5.5; Fun boost 1:53-2:28 +4.0; Book flag 2:33-2:44 (theirs) -1.5; Fun flag 0:00-2:20 +1.0; Book flag 0:00-2:40 (theirs) -0.7.
  - Unfiled: flag and morale with no play -0.2; the fight with no play +2.4; where players stand with no play +0.8; the clock and strength with no play +1.3.
  - return: Book 7 Monk (died 1:09, back 1:59), +8.7 under Fun numbers (up) 0:36-1:42.
  - return: Book Mesmer (died 1:09, back 1:59), +8.7 under Fun numbers (up) 0:36-1:42.
  - return: Book 8 Monk (died 1:14, back 1:59), +8.7 under Fun numbers (up) 0:36-1:42.
  - death: Fun 8 Monk (died 2:02), +8.7 under Book split (attacker) 1:04-2:42; Fun split (defender) 1:04-2:42.
  - death: Fun 7 Monk (died 2:35), +8.7 under Book split (attacker) 1:04-2:42; Book split (attacker) 2:22-2:46; Fun split (defender) 2:22-2:46.


## What it found, against the call's expectations

- **Swing points a match: 106** (the swings' net size 91), against the call's "about half the 313 points a match". The steady price and the 5-point
  cut take out more than the flicker: drift is 18,731 points in all (19 a match), 94% of it inside a play.
- **Coverage: 66.3%**, against the expected 50 to 60%. Filing by team lifts it: a share with a play of only one team is filed (17.9% of swing points,
  under one team's play only). By five minutes it rises from 62.3% (0:00 to 5:00) to 91.7% (25:00 to the end).
- **The largest unfiled kind** is not one: the fight with no play 10.3%, kills with no play 8.5% (deaths no covering play names, at no main-fight play),
  flag and morale 5.1%, health and death penalty 4.8%, a return whose death had no play 2.3%. As the call said, it is heaviest in the first five
  minutes (the fight 11.8%, kills 11.2%), before most plays exist.
- **A match's last swing.** Where the match ends at a Lord kill, the kills part of the price swings in the last readings with no death recorded (the
  table's count of players alive changes as the match ends): Dz v hook 9:05 to 9:10, no death of Dz; One v Team 23:15, no death at all. Such swings,
  170 of 6,090, hold 1.1% of swing points unfiled; they fill several of the 20 largest unfiled rows (Team v RACK 15:20, Dz v hook 8:45, BcS v RJT 14:40,
  Crew v hook 25:25), named "health and death penalty". A reading of the price at the match's end, not of the ledger; noted for Fable Analysis.
- **Swings that could not be shared out** (the raw move against the steady swing): 0.1% of swing points, under the 1% line.

**The test moments against the call:**
- RACK v OG 6:35 to 6:40: one swing (6:15 to 6:40 on the steady price), RACK -44.2, flag and morale -44.4. Filed under RACK's flag play (its boost
  play, which the narrow map counts with flag) on RACK's side and OG's flag play on OG's, not under the split it sits inside: **as expected.**
- MBP v Crew 18:46 to 19:46: the swing is 19:25 to 20:10, MBP -42.1 (no swing of 5 points on the steady price before it). MBP's flag answer carries
  the flag and morale share (-5.9); the kills share (-27.4, three deaths of MBP's) is filed under MBP's numbers (down) and Crew's numbers (up), the main
  fight then (MBP's "main team" play of the split ended at 18:54). **The two no longer carry the same -43: as expected**, with the kills under the
  numbers play rather than the main-team play, which had ended.
- One v Team 22:55 to 23:15: one swing, One -90.6: the Lord and the 28:00 -51.8, kills -40.9. **Not as expected:** the call expected the Lord share
  unfiled (no play for a push on the Lord before 28:00); it is filed under One's split (attacker) and Team's split (defender), because the narrow map
  gives the split play the Lord. The kills share has no death in it (the match's end, above) and is filed step by step under One's numbers (down).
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

## For Fable Analysis

1. One v Team: the narrow map files the Lord share of a push on the Lord under the split it happens in. The call expected it unfiled. Does the split
   play hold the Lord share until the push on the Lord is a play of its own (R-1010), or should a Lord share at a push before 28:00 be unfiled now?
2. The match's last swing: the kills part moves at a Lord kill with no death. Leave it as "health and death penalty", or file it with the Lord?
