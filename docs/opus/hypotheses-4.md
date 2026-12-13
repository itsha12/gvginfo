# Denning's hypotheses H29 to H34, tested on their direct results

## What is true today

- **H29, our flag has just landed and theirs is on its way (run again at once, or stay and kill): holds for running at once.**
  - Staying costs own deaths: about a quarter of a player more in the minute (-0.27 for running at once; -0.40 to -0.15; nothing-there
    ±0.16). This holds with a kill attempt on us in the 10 s before, and a death of ours in the 20 s before, both held alike.
  - The gain claimed for staying (kills) is not shown: -0.16 kills for running at once (-0.29 to +0.02). Only where a player of
    ours was at home does staying gain about a quarter of a kill.
  - Staying stops their flag a few times more (their flag in 8 points more often after a run at once). Running at once takes 0.20 of
    a boost from them in 3 minutes.
- **H30, their split is on our NPCs as their runner sets off (send our runner, or keep him home): no difference on our NPCs; a trade
  of flags.**
  - Keeping him home saves no NPCs. With us holding the stand: -0.06 NPCs lost for sending, no difference. Sending loses fewer
    overall.
  - Sending gets our flag in 52 points more often. Their flag gets in 34 points more often too.
  - Keeping him home gains kills: +0.35 in 90 s.
- **H31, they have just capped (send within 15 s, or later): holds for sending within 15 s. (13 Dec: within 15 s and 15 to 45 s show the same; no better call stored, fa49-read-1 section 2).**
  - Waiting costs own deaths: -0.25 in 90 s for sending (-0.32 to -0.17; nothing-there ±0.07). It holds with the same two moments
    held alike as in H29.
  - The gain claimed for waiting (kills) is not shown over 90 s (+0.01). In 45 s, waiting gains 0.06 kills.
  - Sending at 15 to 45 s is about the same as within 15 s. The loss is in waiting past 45 s: about 0.4 of a player in 90 s
    (-0.39).
  - When we are down at the moment, the cost does not show (54 cases on the sending side).
- **H32, our runner is pushed (send help with him, or let him run alone): holds for one or two helpers.**
  - With help, the runner dies 7 points less often and the flag gets in 8 points more often.
  - The help costs 0.06 helpers dead. The rest of the team loses no more players.
  - A second helper adds nothing seen. Three or more helpers lose a third of a helper, for no more flags.
- **H33, a dead player and a ready res in the fight (raise now, or wait for the base res): holds on kills, narrowly.**
  - Raising a player who is not a backline monk gains about a fifth of a kill in the minute with the base res over 60 s off (+0.21,
    +0.14 to +0.27).
  - With the base res 40 to 60 s off: not clear. With it 20 to 40 s off: no gain and no cost. The first reading's lean to a cost at
    20 to 40 s went with the mended stand-up second.
  - No difference on the team's deaths anywhere, and the raiser dies no more often.
  - Raising a backline monk shows nothing in the minute.
- **H34, up from kills at the stand (push into their base for NPCs, or hold the stand): holds on their NPCs from 30 s before their
  base res up, paid with our own flag.**
  - Before their next base res, pushing in kills about three quarters of an NPC more with the res 30 to 60 s off (+0.74), and one
    and a half more with it over 60 s off (+1.39). Their flag gets in 34 points less often.
  - The cost is our own flag: in 25 points less often in 90 s.
  - Kills are not shown inside one match.
  - **His line D5a holds:** a push in with their base res under 30 s off reaches almost none of their NPCs before the res (0.19 a
    push, not told apart from holding). From 30 s off it reaches most of one; over 60 s, one and a half more.

## How these were measured

Read only, on stored batch 18 data: the 1,007 counted matches; batch 18's plays file; and main's engine code. Nothing was fitted and
nothing was run on GitHub. The hypotheses were worded by Fable Analysis 13 from his marks (R-1040) and measured by Opus Builder C4
(R-1039). The verdicts are Fable Analysis 15's, read with Fable Analysis 14's. Each hypothesis is set out in paraphrase.

Scripts and raw outputs are kept beside the session notes (`hypotheses-kit/`, files `c4_*`), not in the repository. They list ten
random cases a side, each with its link and time.

Common rules as in `hypotheses-1.md`:
- Every figure gives its cases.
- Ranges are 90%, from drawing whole matches again.
- The no-information check shuffles the label inside the cells held alike (200 shuffles).
- Cases with under 90 s of the match left are kept apart.
- Held alike, unless a section says more:
  - fight state in thirds;
  - own alive and their alive (8, 7, 6 or fewer);
  - the minute in fives.
- Cut points are Claude's, fixed before reading.
- For each choice, what it is claimed to gain and to cost is named, with a verdict on each.
- A verdict is a reading of the data, not advice.

**The stand-up second, corrected (R-707).** H33 first showed 636 deaths that stood again within 3 s with no res cast read.
- 40 of them were checked against the raw record. All 40 are real deaths: health 0 on the track in every one, and morale fell where
  it could.
- The fault was the stand-up second. The track shows a player dead 1 to 2 s after the death record, so the first alive second after
  the record was being read as standing up. Of 20,505 deaths read, 2,608 (about 13%) were read as up within 3 s. Mended, 1,432 of them
  stand later in the fight, 1,176 are not up before their base res, and 273 still stand within 3 s (quick raises).
- The corrected second is the first alive second after the track first shows him dead. All six were run on it. Only H33 moves much:
  that row falls to 17.
- What it touched: H33's call groups; Job 0c's table by seconds down; and any players-alive count built on that second. Job 0c's
  table was run again on the mended second; its gap for a backline monk down 45 to 90 s moves from +5.0 to +3.7 points, over 90 s
  from +8.7 to +7.3. H12's second run counts from the death, not from standing, so it is unchanged. The usual-deaths yardstick
  counts deaths, not stand-ups, so it is not affected.
- *A backline monk's death, cut cumulative by time down (over 30, 60, 90 s) on 5 December: holds past 60 s on price, and from 30 s
  on the team's further deaths (`hypotheses-5.md`).*

**Two more held moments (asked by Fable Analysis 15).** H29, H31 and H33 were run again, also holding alike:
- a kill attempt on our team in the 10 s before (`execution.attempts`);
- a death of ours in the 20 s before (for H33, a death other than his).

If the own-deaths gap had gone, the verdict would have read "no difference on deaths". It stayed, in both H29 and H31.

## H29. Our flag has just landed and their flag is on its way: run again at once, or stay and kill

**The hypothesis.** When our capture lands while their run is out, staying to fight gains kills and may stop their flag; running
again at once gets our next flag in before their boost.

**Verdict: holds for running at once.** Staying costs own deaths. The gain claimed for staying (kills) is not shown.

**Count.**
- **The spot:** a capture of ours while a run of theirs is out. There are 2,909 in 849 matches.
  - 885 at the opening (before 2:00) are a different kind of moment, kept apart.
  - 54 with under 90 s left are apart.
  - That leaves 1,970.
- **The call:**
  - runs again at once = our next run leaves within 15 s (91 cases, 56 matches);
  - stays = no run of ours in 45 s (1,199 cases, 527 matches);
  - 15 to 45 s is kept apart (680).

| claimed | result | runs at once less stays, held alike (89 v 889) | no information | verdict |
|---|---|---|---|---|
| running at once gains our flag in before their boost | our next capture before their next boost | +27 points (+21 to +33) | ±8 | holds (mostly arithmetic) |
| running at once denies their boost | their boosts in 180 s | -0.20 (-0.25 to -0.15) | ±0.08 | holds |
| staying gains kills | kills in 60 s | -0.16 (-0.29 to +0.02) | ±0.15 | not shown |
| staying stops their flag | their flag in | +8 points (+4 to +12) after a run at once | ±6 | holds a little |
| staying kills their runner | their runner dead | -2 (-5 to +1) | ±3 | no difference |
| staying costs own deaths | own deaths in 60 s | -0.27 (-0.40 to -0.15) | ±0.16 | holds |

| call | cases (matches) | our next flag in before their boost | their flag in | kills in 60 s | own deaths in 60 s | their boosts in 180 s |
|---|---|---|---|---|---|---|
| runs again at once | 91 (56) | 95% | 98% | 0.22 | 0.15 | 0.04 |
| 15 to 45 s | 680 (275) | 91% | 95% | 0.21 | 0.33 | 0.08 |
| stays | 1,199 (527) | 64% | 87% | 0.41 | 0.55 | 0.26 |

- **Inside one match** (the same team making both calls, 44 team-matches):
  - after running at once: kills 0.25, own deaths 0.13;
  - after staying: kills 0.40, own deaths 0.61.
- **A player of ours at home at the capture**, so a run was possible (55 v 319):
  - own deaths -0.27 (-0.49 to -0.08), at the edge;
  - here staying does gain a quarter of a kill (-0.25 for running at once, -0.37 to -0.11).
- **Their runner 20 s or more from in:** the same shape. Even with their runner far out, staying stops his flag only about 13 points
  more often.

**Not checked.**
- A team that stays may be in a fight it cannot leave. "A player at home" says a run was possible, not that the fight let one go.
- Runs at once is the thin side: 91 cases.

## H30. Their split is on our NPCs as their runner sets off: send our runner, or keep him home

**The hypothesis.** Keeping our runner home saves our NPCs from their split; sending him gets our flag in.

**Verdict: no difference on our NPCs; a trade of flags.**

**Count.**
- **The spot:** batch 18's flag decision record "an enemy player leaves to run a flag", at a second when a split of theirs is in our
  ground. One of its players hit an NPC from 15 s before to 5 s after. There are 2,211 in 560 matches.
- **The call:** the record's own:
  - sends = one or more runners of ours;
  - keeps him home = none;
  - a run already under way is kept apart.
- **Results:** the record's 90 s window. Also held alike: who holds the stand.

| claimed | result | sends less keeps home (809 v 566) | no information | verdict |
|---|---|---|---|---|
| keeping him home saves our NPCs | our NPCs lost in 90 s | -0.26 (-0.41 to -0.06) | ±0.13 | no: sending loses fewer, not more |
| sending gets our flag in | our flag in | +52 points (+46 to +58) | ±5 | holds (arithmetic in part) |
| sending costs their flag stopped | their flag in | +34 (+26 to +39) | ±5 | holds |
| sending denies their boost | their boosts | -0.10 (-0.14 to -0.05) | ±0.03 | holds |
| keeping him home gains kills | kills | -0.35 (-0.46 to -0.21) | ±0.12 | holds for keeping him home |
| sending costs own deaths | own deaths | -0.19 (-0.34 to -0.08) | ±0.10 | no: sending loses fewer |

- **We hold the stand** (469 v 494): NPCs lost -0.06 (no difference), our flag in +48, their flag in +18, kills -0.44.
- **They hold the stand** (318 v 63): NPCs lost -0.60. Keeping him home is rare here.
- **Inside one match** (195 team-matches): NPCs lost 0.83 against 0.80; our flag in 74% against 19%.

**Not checked.**
- "Keeps him home" takes in teams whose main group turned on their flagger instead.
- Whether the player kept home went to the NPCs is not read.

## H31. They have just capped: send within 15 s, or later

**The hypothesis.** Waiting after their capture buys kills at the fight before our runner leaves.

**The test:** what the wait bought.

**Verdict: holds for sending within 15 s.** Waiting costs own deaths. The gain claimed for waiting (kills) is not shown over 90 s.

**Since (13 December, Fable Analysis 49's read 1, section 2).** The bands table shows a runner out within 15 s and one out at 15
to 45 s the same (93 and 92% our flag in before their boost). The cost sits with teams that had nobody out by 45 s, and whether
those could run is not read, so the engine stores no better call for H31 (R-1014, R-1017). His line R-1057 (inside 10 s, on flag
lead) is the one that names a call.

**Count.**
- **The spot:** a capture of theirs, with no run of ours out at that second. There are 5,678 in 918 matches.
  - 1,000 at the opening are kept apart.
  - 235 with under 90 s left are apart.
  - That leaves 4,443.
- **The call:**
  - within 15 s = our next run leaves within 15 s (863 cases, 378 matches);
  - later = 15 to 45 s (1,644) or over 45 s (1,936), pooled and also apart.

| claimed | result | within 15 s less later (851 v 3,176) | no information | verdict |
|---|---|---|---|---|
| sending gets our flag in before their boost | our next capture before their next boost | +20 points (+17 to +22) | ±2 | holds (arithmetic) |
| sending denies their boost | their boosts in 180 s | -0.16 (-0.18 to -0.13) | ±0.03 | holds |
| the wait gains kills | kills in 45 s | -0.06 (-0.09 to -0.01) | ±0.05 | a little, for the wait |
| (over a longer window) | kills in 90 s | +0.01 (-0.06 to +0.10) | ±0.08 | not shown |
| the wait costs own deaths | own deaths in 45 s | -0.13 (-0.16 to -0.08) | ±0.05 | holds |
| (over a longer window) | own deaths in 90 s | -0.25 (-0.32 to -0.17) | ±0.07 | holds |

| call | cases (matches) | our flag in before their boost | their boosts in 180 s | kills in 45 s | own deaths in 45 s | kills in 90 s | own deaths in 90 s |
|---|---|---|---|---|---|---|---|
| within 15 s | 863 (378) | 93% | 0.10 | 0.20 | 0.21 | 0.54 | 0.51 |
| 15 to 45 s | 1,644 (519) | 92% | 0.09 | 0.26 | 0.24 | 0.52 | 0.56 |
| over 45 s | 1,936 (690) | 54% | 0.44 | 0.31 | 0.47 | 0.62 | 1.03 |

- **Within 15 s against over 45 s** (844 v 1,663): own deaths in 90 s -0.39 (-0.48 to -0.29); kills in 90 s -0.05 (no difference).
- **A player of ours at home** (747 v 1,753): own deaths in 90 s -0.24; kills in 90 s +0.04.
- **We are down at the moment** (54 sends): the deaths gap does not show. This is the one condition where it does not, and its send side
  is thin.

**Not checked.** A team that waits past 45 s is often in a fight it cannot leave.

## H32. Our runner is pushed: send help with him, or let him run alone

**The hypothesis.** Sending help with a pushed runner saves him and his flag, at a cost at the main fight.

**Verdict: holds for one or two helpers.**

**Count.**
- **The spot:** batch 18's "flagger pushed" play: our flagger, on his way to the flag or carrying it, with players of theirs on him.
  There are 1,566 in 577 matches; 66 with under 90 s left are apart.
- **Help sent:** the play's `helped`, which Fable Analysis 14 confirmed. That is team mates not near him when the push began who came
  within 1,000 of him during it.
- **The call:**
  - help of one or two (390);
  - help of three or more (203; most often the main group coming his way);
  - no help (973).
- **Results:** over the push and the 20 s after. Also held alike: the push's size (one, two, three or more pushers).

| claimed | result | one or two helpers less none (372 v 755) | no information | verdict |
|---|---|---|---|---|
| help saves the runner | runner dead | -7 points (-9 to -4) | ±2 | holds |
| help gets the flag in | flag in | +8 (+3 to +13) | ±4 | holds |
| (and not returned) | flag returned | -6 (-11 to -2) | ±4 | holds |
| help gains time | arrival against his usual | +0.03 | ±0.24 | no difference |
| help costs the helpers | helpers dead | +0.06 (+0.03 to +0.08) | ±0.02 | holds (a small cost) |
| help costs the main fight | rest of the team dead meanwhile | -0.03 (-0.12 to +0.03) | ±0.07 | no difference |

- **By the push's size:** the help is worth more the bigger the push. The runner dies -3 points less often when pushed by one, -8 by
  two, and -14 by three or more.
- **One helper against two:** the same. With one, the runner dies -7 points less often and the flag gets in +8; with two, -6 and +8
  (-2 to +16).
- **Three or more helpers:** runner dead -10, flag in +4 (-4 to +14), helpers dead +0.33. A third of a helper lost, for no more flags.
- **A backline monk among the one or two helpers** (241 cases): runner dead -7, flag in +9, rest of the team dead -0.11 (-0.19 to -0.05).
  With no monk among them (131): helpers dead +0.09, and the rest of the team dead +0.11 (-0.03 to +0.22).
- **Inside one match** (157 team-matches): helped, runner dead 2%, flag in 87%; alone, 8% and 83%.

**Not checked.**
- "Helped" can take in a player who comes near him on his own business, such as a monk at home.
- Whether help was sent before or after the push began is not told apart.

## H33. A dead player and a ready res in the fight: raise now, or wait for the base res

**The hypothesis.** Raising now gets the player back; waiting for the base res saves the res holder and the team from dying on the cast.

**Verdict: holds on kills, narrowly.** Raising a player who is not a backline monk gains about a fifth of a kill in the minute with
the base res over 60 s off. With it 40 to 60 s off the gain is not clear; 20 to 40 s off, no gain and no cost (the first reading's lean
to a cost there went with the mended stand-up second). No difference on the team's deaths anywhere. Raising a backline monk shows
nothing in the minute.

**Count.**
- **The spot:** a death in the main group, with a living team mate holding a ready res (a res skill recharged, or a Res Signet not
  used), and 20 s or more to the base res.
  - There are 5,886 in 935 matches, of 16,876 deaths.
  - 1,719 with under 90 s left are apart.
- **The call:**
  - raise now = a res cast on him begun within 20 s of his death (2,619);
  - waits = no res cast on him before his base res (1,230);
  - a first cast after 20 s (189) is apart;
  - so are 114 who stood before the base res with no res cast read (a way of raising not read).
- **Raise now itself:**
  - the first cast got off: 69%;
  - interrupted: 32%;
  - cast by a backline monk: 1%;
  - the raised player dead again within 30 s: 18%.
- **Also held alike:** the base res band (20 to 40, 40 to 60, over 60 s), and the two moments set out above.

| claimed | result | raise now less waits (2,372 v 1,083) | no information | verdict |
|---|---|---|---|---|
| raising gets the player back | seconds down | -50 s (-52 to -48) | ±3 | holds (arithmetic when it lands) |
| raising gains kills | kills in 60 s from the death | +0.17 (+0.11 to +0.22) | ±0.11 | holds |
| raising costs the raiser | res holder dead within 20 s | +2 points (-1 to +5) | ±3 | no difference |
| raising costs the team | team deaths (others) in 60 s | -0.09 (-0.22 to +0.10) | ±0.17 | no difference |

| base res off | cases | seconds down | kills | team deaths | raiser dead |
|---|---|---|---|---|---|
| 20 to 40 s | 378 v 337 | -14 | +0.05 (-0.07 to +0.17) | +0.10 (-0.17 to +0.38; ±0.35) | +3 (-2 to +9) |
| 40 to 60 s | 451 v 322 | -28 | +0.10 (-0.06 to +0.26) | -0.37 (-0.61 to +0.16) | +2 |
| over 60 s | 1,543 v 424 | -65 | +0.21 (+0.14 to +0.27) | -0.06 | +2 |

- **Who died:**
  - a backline monk (575 v 250): kills +0.04, no difference;
  - anyone else (1,579 v 730): kills +0.19 (+0.13 to +0.24).
- **Inside one match** (499 team-matches): raise now 25.5 s down, kills 0.17; waits 56.1 s down, kills 0.09.

**Not checked.**
- A team waits when its res holder is far off or under pressure. Where he stood is not read.
- Aegis on the raiser, and the other team's ready interrupts, are not read.

## H34. Up from kills at the stand: push into their base for NPCs, or hold the stand

**The hypothesis.** Up from kills at the stand, pushing into their base kills NPCs, but not when their base res is near (his line D5a: a
wipe at the stand seldom reaches their NPCs in the 30 s before their res).

**Verdict: holds on their NPCs from 30 s before their base res up (about three quarters of an NPC at 30 to 60 s, one and a half over
60 s), paid with our own flag. His line D5a holds.** Kills are not clear inside one match.

**Count.**
- **The spot:** batch 18's numbers record "up on numbers in the main fight, from kills", at the flag stand or the greater stand area.
  There are 795 in 485 matches.
- **The call:** the record's own, read 20 s in (R-556):
  - pushes in (231);
  - holds the stand (319);
  - pushes up the ladder, short of their base (199), apart.
- **Results:**
  - their NPCs, kills and own deaths are counted up to their next base res (the NPC death seconds from the replay, with the match's
    base res clock; spots where the match ends first are dropped: 737 analysed);
  - the flags are counted over the record's 90 s window.
- **Also held alike:** the base res band, and their players alive held finer (5 or fewer, 6, 7, 8).

| claimed | result | pushes in less holds | no information | verdict |
|---|---|---|---|---|
| pushing gains their NPCs | their NPCs killed before their base res (144 v 263) | +0.84 (+0.57 to +1.16) | ±0.27 | holds |
| (of them pit NPCs) | knights, archers, Bodyguard | +0.52 (+0.36 to +0.80) | ±0.21 | holds |
| pushing gains kills | kills before their base res | +1.20 (+0.80 to +1.49) | ±0.35 | not shown inside one match (1.78 against 1.47) |
| pushing costs own deaths | own deaths before their base res | -0.08 (-0.18 to 0.00) | ±0.08 | no: pushing loses no more |
| pushing stops their flag | their flag in, 90 s (155 v 269) | -34 points (-42 to -24) | ±8 | holds |
| pushing costs our flag | our flag in, 90 s | -25 points (-35 to -16) | ±9 | holds: the cost |
| holding keeps the stand | the stand ours 90 s on | +17 for pushing (+9 to +27) | ±10 | the other way |

**His line D5a, by the seconds to their base res:**

| base res off | cases | their NPCs before the res, pushes in / holds | difference, held alike | no information | kills before the res |
|---|---|---|---|---|---|
| under 30 s | 36 v 86 | 0.19 / 0.04 | +0.14 (-0.03 to +0.33) | ±0.16 | +0.31 (-0.05 to +0.62) |
| 30 to 60 s | 53 v 74 | 0.88 / 0.10 | +0.74 (+0.52 to +1.08) | ±0.35 | +1.31 (+0.61 to +1.94) |
| over 60 s | 55 v 103 | 1.99 / 0.45 | +1.39 (+0.94 to +2.12) | ±0.57 | +1.68 (+1.03 to +2.29) |

- **Under 30 s off:** a push in reaches 0.19 of their NPCs before the res (0.12 pit NPCs), not told apart from holding.
- **Their players alive:**
  - 7 alive: +0.99 NPCs (+0.75 to +1.31), 112 v 241;
  - 6 alive: +0.35 (-0.20 to +0.91), 30 v 20, too few to tell;
  - 5 or fewer: 2 v 2.
- **Inside one match** (30 team-matches): NPCs before the res 1.18 against 0.22.

**Not checked.**
- "Pushes in" is read from where the group is 20 s in, so a team winning harder that follows the dead into the base reads as pushing
  in. The kill gain is most open to that; the NPC gain and their flag stopped are less so.
- Our flag's cost is read over the 90 s window only.

## The six together

| | verdict | the direct result that tells it |
|---|---|---|
| H29 run again at once after our cap | holds for running at once | staying: own deaths +0.27; kills not shown |
| H30 their split on our NPCs as their runner leaves | no difference on our NPCs; a trade of flags | NPCs lost: sending -0.26, not more |
| H31 they just capped: send within 15 s | holds for sending; no better call stored since 13 Dec (15 to 45 s the same) | waiting: own deaths +0.25 in 90 s; kills not shown |
| H32 our runner pushed: help | holds for one or two helpers | runner dead -7, flag in +8, helpers dead +0.06 |
| H33 raise now or wait for the base res | holds on kills, narrowly: not a backline monk, base res over 60 s off | kills +0.21 there; team deaths no difference anywhere |
| H34 up from kills at the stand: push in | holds on their NPCs from 30 s before their res up, paid with our flag; D5a holds | NPCs before their res +0.74 at 30 to 60 s, +1.39 over 60 s; under 30 s off +0.14, not told apart |

In H29, H31 and H33, the choice that wins on the direct result is the one that does something at once. The other choice is often the
one a team makes when it is caught in a fight. That selection is the main thing not held. Whether the team could leave the fight is not
read.
