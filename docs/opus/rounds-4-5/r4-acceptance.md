# Round 4 acceptance: the joined state against Denning's 79 calls (piece 9, the joiner)

Engine: `engine-round-4` at 0861bc35, then Fable Analysis 26's mends to 58990c40 (section E). It holds pieces 1, 2, 5, 6, 7, 4 and 8 (rebuilt, r4-8 e2354d82), and piece 1's two fixes
(e55b0435). Piece 3 is held, with the weapon stand-in in place. The field and moment verdicts are the same at a3496205, at e55b0435 and
at 0861bc35, apart from the harness error, now mended in the harness. Piece 8 adds the chains and the holds of the stand (section D). Harness: a scratch script outside the repository (`accept.py`). Its kind map and field rules were fixed before the
count and have not been tuned to it. The three games: hdm v Men (H rows, Nomad's Isle, 2026-11-02); Men v HC (M rows, Corrupted Isle,
2026-11-02); Crew v hook (C rows, Isle of Weeping Stone, 2026-09-19). Nothing has been mended to fit a call (R-465). Every difference
below is traced to the reading that gives it.

## The count

Fields named in his calls, judged at his second against the joined state's stretch at that second:

| verdict | n |
|---|---|
| same | 57 |
| shown (the field is there; his word is not a value to compare, e.g. a cap, the numbers, a runner named) | 47 |
| differs | 37 |
| absent | 42 |
| not a state field (build, should act, skills, energy, res, kill threat and the like) | 83 |
| harness error | 1 |

State moments (his call is a state moment; a moment of the same kind within 15 s): **yes 59, yes but for the other team 7, no 5**.

Read by hand, the 80 "differs", "absent" and "harness error" verdicts sort as follows:
- 34 are the harness's limits: the engine holds what he said when read by eye (A below).
- 22 are events, not state fields (B).
- 4 are within a few seconds, or on his line, and so borderline: M2 and M7 lag 1 to 2 s; M9 and C9 are leads.
- **20 are real differences, in nine classes (C1 to C8, C10).**

Each is set out below with the reading it comes from. C9 is the five missed moments.

## A. Harness limits: the engine agrees when read by eye (34)

- **The carrier named with a description** (H6, H7, H9: "blocked", "crippled by Men Ranger", "goes round the end"). The engine has hdm's
  Mes/A carrying in each: the same flagger.
- **The flag at home where he names a slow or harried flagger** (H20, C19, M27 "Mesmer on the flag"). The engine has the flag at home,
  not picked up, which is his point at C19 ("slow to take the flag").
- **The defender** (M18 "usual defender carrying the flag": engine `by_build` HC Mes/A, carrying; M24 "nobody free": by_build carrying,
  second away; C6, C26 a list of names against the usual pair). The harness compares names only.
- **players_at reads only the group nearest the stand.** At H1 0:07 the engine has Men's seven at Men's front door and hdm's eight at
  hdm's front door, his counts exactly. The nearest group to the stand at that second is Men's lone Hammer B in Men's pit. At C1 the
  engine has Crew's eight at Crew's back door, his count.
- **Words that name no player** ("a player", "a split player", "a monk"). M27: HC's 8 Monk died 9:30, three seconds before the call. C14:
  hook's Air Ele died 3:38. M28: HC's 8 Monk died 9:30 and is up again by 9:49.
- **A split named with no players** (C1 `route`: the engine's attempt is hook's four by the back door, 0:03 to 3:36; M19, M21, M25 "monks
  0", "damage 2"; C6, C10, C17, C18 "a knight", "stalemate", "falls back").
- **M13** "Ranger split dropped": the engine has Men's Ranger back 3:53 and in the largest group from 3:56, which is his word. The
  harness wanted "split".
- **C10 harness error** (`monks_alone` keyed "main", which is a place, not a team): the fault was in the harness, now mended. The field
  now reads "shown". The stand group at 2:10 holds one Crew monk, his "a lone monk".

## B. Events, not state fields (22)

`runner`, `double_run`, `hand_off`, `back_for_next_flag` (H4, H14, H15, H19, H23, M9, M10, M13, M14, M15, M23, C11, C18, C20, C21, C24).
The state holds each player's running phase ("carrying", "going back"). A runner sent, a double run, and a flag handed to a Warrior are
events: they live in `Moments.run_starts` and the flag rows (`set_off_from_own_cap` in piece 2 marks a double run as negative). The
stretches do not carry them as fields. The joiner left this as it is. Whether the state should carry "a double run under way" is a
question for the next round's list, not a mend.

## C. Real differences, traced

**C1. A player who has left is still counted in the fight he left** (`Moments.fights` linking players near each other, ENGINE_NOTES 12's
12-second flicker rule; piece 1's "away" is "not in the largest group"):
- H2: hdm's Mes/A sets off at 0:23 (`run_starts`) but is "going back" only from 0:34. He is held in the stand fight 11 s.
- M2: HC's Mes/A is "going back" from 0:12, 2 s after the call (in tolerance by eye).
- H19, H23: Men's Ranger on hdm's pit. All sixteen players are one group at hdm's front door from 3:59 to 5:46. `Moments.attempts`
  records no Men Ranger split there, so he is never "split".
- C23: Crew's Prot "elsewhere" is in the largest group from 7:10 to 7:30.
- C25: hook's Prot on the split goes between "largest" and "other" from 8:04 to 8:20.
- C24, already reported in r4-1.md: all of Crew linked into the stand group from 7:41.

**C2. Which part of a divided team is its "largest group"** (piece 1's `largest`: the most living players, ties by the order of
`fights`):
- M28 9:49: both teams are split 4/4. Men's four at HC's front door are Men's largest group, so his "split, count 4" reads as Men's main
  team, and Men's four at home read "defending".
- C13 2:57: hook's split of four at Crew's back door is hook's largest group (four against three at the stand). hook's main team reads
  "other", and the split players are not "split".

This is the question ENGINE_NOTES 11 answers for `main_team`. Piece 1 uses the plain count, as its specification says.

**C3. Who is splitting and who answers** (`Moments.attempts`): C17 4:36, C18 5:00. The engine records Crew's five as a split from 3:35 to
6:34 (they stand at hook's back door) and hook's four as its own split from 4:09. He calls hook the splitting team and Crew the
defenders.

**C4. Piece 1's boundaries, the joiner's own piece. Fixed in e55b0435 on the co-ordinator's word** (off-by-one faults in the code, not a
new rule):
- The pickup second reads "other": "going back" runs to the pickup second and "carrying" starts at the carry's tenth of a second (H2
  0:39, M2 0:21).
- A death within the second reads "other, `dead_before_clock`": M20 6:56, Men's 8 Monk died at 6:56 and some tenths. The note says "a
  death before the match clock", which is wrong.

Both are now read with the second's tenths: H2's Mes/A carries from 0:39, HC's from 0:21, and Men's 8 Monk is dead at 6:56.

**C5. The flag lead against his reading** (`Moments.lead_value`, R-408):
- M28 9:49: HC +0.59, and he says HC is behind. HC holds the stand since its cap at 9:11.
- C15 3:45: Crew +0.43 after hook's overcap, and he says hook is a little ahead. Caps: hook 3:21, Crew 3:30.
- M9 2:50: Men +0.47, his "well up" (the harness's line is 0.5).
- C9 1:55: hook +0.02, his "giving up its advantage" (a potential edge, not a tally).

M28 and C15 are real.

The holds of the stand beside the tally, now from piece 8 itself (`flagchain.holds`; the figures equal the raw caps to the tenth):
- **M9 2:50:**
  - Men held the stand 131.6 s over 3 holds, HC 19.1 s over 3.
  - The hold now is Men's, since 2:37, against HC's 5.0 s before it, so piece 8 reads **HC behind**.
  - Holds, the exchange and his "well up" agree; the tally reads only +0.47.
- **M28 9:49:**
  - Men held it 373.1 s over 7 holds, HC 196.6 s over 8.
  - The hold now is HC's, since 9:11: 51.6 s once it ends at 10:03, and 37.6 s by 9:49. Men's hold before it was 16.1 s, so piece 8 reads
    **Men behind** (Men's stretch behind runs 8:55 to 10:03).
  - **His "HC behind" agrees with the running totals of the holds, not with piece 8's exchange, nor with the tally (HC +0.59).** This is a
    difference in piece 8's reading of level, for Fable Analysis.
- **C15 3:45:**
  - Crew held it 131.1 s, hook 74.7 s.
  - The hold now is Crew's, 34.1 s, against hook's 9.0 s before it, so piece 8 reads **hook behind** (hook's stretch behind runs 2:18 to
    4:04).
  - Neither the exchange, the totals nor the tally give his "hook a little ahead".

**C6. Damage counted by group, not on a target**:
- M26 9:09: his three HC damage on Men's 7 Monk. The engine has two in that group (Paragon, Stand Mes), and HC's Mes/A apart in a group of
  his own at the stand.
- C26 8:37: his three hook damage on Crew's 7 Monk. The stand group holds two.
- H16: his "two damage on him" is damage on a target, which no stretch carries.

**C7. The backup flag** (piece 2's `waiting_at_stand` = the scoreboard's `backup_flag`), H10 1:32. Piece 2's own `standing` has Men's flag
in hand at the stand (8 Monk, since 1:13). The scoreboard's `backup_flag` turns true only at 1:35, and its `flag_how` still names the
Mesmer. Two fields of piece 2 disagree for 19 s.

**C8. The opening count**: C5 0:52 "hook's main 3 v 5". The engine has Crew's eight at the stand against hook's three. Crew's damage
there is 5, so he may mean damage.

**C9. The five calls with no state moment of their kind within 15 s:**
- H21 4:52, H23 5:53: one stretch, 4:29 to 5:56 (87 s), with all sixteen in one group at hdm's front door and nothing discrete
  changing. hdm holds its flag at home. No moment kind covers a flag held at home: "hand" is at the stand, R-482.
- C2 0:15: Crew pushes hook's split out. The first moment is hook's cap at 0:19 (flag); no `on_our_ground` while the split is still on
  hook's side of the back door.
- C13 2:57 "the Warrior should double run": no cap or set-off then, so neither flag kind fires.
- C19 5:20: no job change within 15 s.

**C10. A split is dated from the player's arrival, not from when he left** (piece 1 reads `members[].from` of `Moments.attempts`; the
record also has `left`): M1 0:00, M2 and M3 0:10. HC's solo Ranger leaves at 0:00 and arrives at 0:14. He is "other" until 0:14, where
Denning calls him a split from the start. Reading `left` would be a change to piece 1's specification, so it is put to the co-ordinator,
not made.

**Fable's `at_stand_dist` (Fable Analysis 26, C42)** is piece 1's `stand_d`. It is stored on every group: the distance of that group's
player nearest the stand, with no cut-off. The group with `at_stand` true carries the at_stand distance (co-ordinator: not copied to
the stretch).

## D. Piece 8's chains against his chain calls (from 0861bc35)

| call | his words | piece 8 | verdict |
|---|---|---|---|
| H13 2:36 | all still from being a flag down after the first cap | hdm's stretch behind from 0:29 to 10:11, reset at the first cap, 0:24 | same |
| H18 3:53 | Men's Monk stayed for the kill and gave up a little flag edge | a "held in hand" link: Men's Monk 4, 3:39, 15 s, size -0.20 | same |
| H21 4:52 | a flag through the choke is costly; Men boosts in a minute | in hdm's stretch behind, and in Men's boost chain ending 5:54 (reset 0:24) | same (no link within 20 s) |
| H22 5:28 | Men will boost, from the first cap and the Warrior's death delaying the flag | the boost chain at 5:54, reset at the first cap, 0:24 | the death's delay is not a link: the builder's hdm 4:28 difference, sized -0.10, under 0.15 |
| M26 9:09 | HC had to run the flag in, or Men boosts | HC's cap at 9:11 is a link (`held_s` 16.1) in Men's stretch behind | same, but the stretch starts at 8:55, not 7:57 (the builder's difference) |
| C11 2:14 | hook runs late | hook's stretch behind from 2:18 (reset 1:29); the "next flag late" link at the 2:35 pick-up, size -0.31 | same |
| C12 2:35 | (the same stretch) | the same link at 2:35 | same |

Each link carries the indices of the state moments within 5 s of it (`R4_LINK_S`, decided by Claude: one clock step).


## E. After Fable Analysis 26's mends (fa26-round4.md, Part 2, "Before the trial"; engine-round-4 at 58990c40)

Each mend is its own commit. After each one: the development set, `review.py score` with main's key, and `compare.py` against
e55b0435. Every run had 0 errors and 323 Classic rows passing, and **no play moved** (6,936 the same).

| commit | mend | on the rows named | outside the plays (development set) |
|---|---|---|---|
| 3e96d778 | 1. away, split and defending judged against `main_team` (R-335) | **same.** M28: Men's four at home are the main team; the four at HC's front door are "split". C13: hook's three at the stand are the main team; the four at Crew's back door are "split". | 34,717 of 92,250 stretch-seconds change who is away or why (37.6%). Stretches go from 17,288 to 24,800. By player-seconds: main to split 39,558, main to other 38,833, other to main 30,541, main to defending 19,484, defending to main 10,946. |
| 58990c40 | 1, completed: a player dead at t is "dead", never main | H16 3:33: hdm's Hammer A is dead from 3:33 (`main_team` is read every 2 s and still held him) | 702 seconds more (0.8%) |
| 19c25e60 | 2. "going back" from the engine's set-off | **same.** H2: hdm's Mes/A going back from 0:23. M2: HC's Mes/A from 0:07. | 9,356 seconds change (10.1%) |
| 1aca313a | 3. a split from `members[].left` | **same.** M1 to M3: HC's Ranger "split" from 0:00 | 11,261 seconds change (12.2%) |
| 17710987 | 4. `waiting_at_stand` from the flag's own standing; `scoreboard_backup_flag` beside it | **differs by a second.** H10: Men's backup flag from 1:12, not 1:13. At 1:13 itself it is off, while the flag passes from the Mesmer (to 1:12.8) to the 8 Monk (from 1:13.3). | `waiting_at_stand` changed on 1,888 stretches; `scoreboard_backup_flag` new |
| 806b22f7 | 5. a late next flag sized on (wait less 10 s, not under 0) + walk lost; detail gains `own_stand_s`, `boosts`, `late_s`, `sized_on` | **same.** hdm 4:28: -0.22, a link, with the 3:33 death on it. hook 2:35: -0.40. Men 9:19: still -1.00, now with 325 s of its own stand held and boosts at 5:54 and 7:54. | link sizes changed on 343 links; 194 chains change their links |
| 561c4974 | 6. link moments over the span, for "next flag late" and "held in hand" | the hdm 4:28 link carries the six state moments from 3:36 to 4:28 | link moments changed on 1,170 links |

All mends together, against e55b0435: 44,458 seconds (48.2%) change who is away or why, and stretches go from 17,288 to 24,553. State
moments are 7,688, **5.00 a match-minute** (they were 4.53); "free" rises from 484 to 878 and nothing (c) from 326 to 587, both read
from the new "back" and main team. 50% of fighting seconds are inside a job stretch.

**Decided by Claude, for overruling:**
- Mend 5: where a row has no set-off, or no walk from it (the runner was at the spawn already), the late next flag keeps its first
  sizing, and `sized_on` says which was used. A walk lost under 0 counts as 0.
- Mend 7: the harness's line for the next flags agreeing with "up" or "behind" is a quarter of a flag. It is a harness judgement only.
- `situation.largest` is kept in the file, though nothing reads it now.

**The acceptance at 58990c40:**
- Fields: 64 same, 48 shown, **30 differ** (from 37), 42 absent, 83 not state fields.
- Moments: **60 yes** (H23 now meets hdm losing the job at 5:52), 7 for the other team, **4 no** (H21, C2, C13, C19).
- **Mend 7, the next flags with the stand left out**, on the 14 flag-lead words:
  - They agree with Denning at **M28** (HC -0.39) and **C15** (hook +0.57), as Fable Analysis 26 said, and at H18.
  - In **8 calls his words agree with the whole tally instead**: H4, H10, H13, M4, M6, M9, M11, C9. For example, M6 "about a flag and
    a third behind": the tally is -1.16, the next flags -0.16.
  - 3 are shown, with no direction in his words.
  - Fable Analysis 26 has withdrawn the stand-left-out reading of his words (fa26-flagwords.md). M28 and C15 count as real
    differences, class C5.

**Real differences left: 12 of the 19.**
- Mended: C2 (M28, C13), C10 (M1 to M3), C7 (H10), and C1's H2.
- Left, 12:
  - C1, players joined into one fight: H19, H23, C23, C25 (C24 as before);
  - C3, who splits: C17, C18;
  - C5, his flag words: M28, C15. Of his eleven flag-lead words with a direction, eight agree with the tally (R-408) and one either
    way. These two differ with no cause found: the team he calls ahead does not hold the stand and has its next flag nearer. The next
    flags are shown beside the tally for the record; they are not a reading of his words (Fable Analysis 26, fa26-flagwords.md);
  - C6, damage on a target: M26, C26, H16;
  - C8, the opening count: C5.
- The four missed moments are their own class (H21, C13 and C2, C19).

## F. Ten of the new "free" moments, read against the replay positions (the co-ordinator's check after mend 1; read only, nothing mended)

Mend 1 raised the "free" moments from 484 to 878. Ten of the new ones (in the development set at 58990c40, not at e55b0435) were drawn
at random, one in each of ten matches. Each is read against the players' positions 6 s before, at, and 10 s after its second. The
question each time: is the player read "back" really apart from his main team (R-335)?

| # | match, replay, time | player: from, to | where he is, against his main team | verdict |
|---|---|---|---|---|
| 1 | BcS v hook, https://gvg.report/report/9d84b1e6-6aef-5d0c-a417-fb87875add27#map, 25:59 | hook Mesmer: dead, then back (base res) | at hook's front door, 1,084 from the main team in hook's pit; in the main team from 26:00 | **wrong**: a one-second artefact (A) |
| 2 | Men v RACK, https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map, 5:59 | RACK Ranger: dead, then back | in RACK's pit, 1,815 from the main team at RACK's front door; in the main team from 6:00 | **wrong** (A) |
| 3 | ohno v One, https://gvg.report/report/c553716d-a00b-5bff-ac49-6bfc480c5ca9#map, 7:59 | One Warrior: dead, then back | at One's front door, 1,360 from the main team in One's pit; in the main team from 8:00; picks up One's flag by 8:09 | **wrong** (A). He does go for the flag, but the moment comes from the artefact, not from that |
| 4 | Men v hold, https://gvg.report/report/febccb6c-2397-5d46-abe2-e1c3bcfbeaef#map, 5:39 | Men Hammer: split, then back | at hold's front door, 2,780 from the main team in the greater stand area; the main team comes to him by 5:49 | **holds** |
| 5 | Dz v Crew, https://gvg.report/report/1729daac-175f-50db-a0ee-ea543f3a22e0#map, 16:05 | Crew Monk 1: split, then back | in Dz's pit, 3,426 from the main team on the field on Crew's side; by 16:15 the main team is the group he is in | **holds** |
| 6 | Book v hook, https://gvg.report/report/19f38ea6-59d3-5264-a5a1-8ae0fea2e640#map, 11:59 | hook Hammer: dead, then back | at hook's base, 1,641 from the main team (the Ranger alone, its one survivor, R-392) in hook's pit; the whole team is resed together and in the main team from 12:00 | **wrong** (A) |
| 7 | 옷옷옷옷 v Team, https://gvg.report/report/c8e26dc9-8cfb-5a36-aa1a-38f8c416753d#map, 18:13 | 옷옷옷옷 8 Monk: split, then back | on the field on his own side, 4,000 from the main team (Dervish, Ritualist) at the flag stand | **holds** |
| 8 | QenK v Fun, https://gvg.report/report/7ff01864-64ea-5d6a-a396-a959c9673701#map, 8:55 | Fun Air Ele 4: split, then back | still in QenK's base with four of his team; 5,744 from the main team (Air Ele 1, 7 Monk); dead in QenK's pit at 9:05 | **wrong** (B): he is not back, he is still on the split |
| 9 | BcS v hook, https://gvg.report/report/25a90723-16b6-533d-a15d-570d9901c8a7#map, 7:03 | BcS 8 Monk: split, then back | walking home through the field on hook's side with the split, 4,739 from the main team at the stand | **holds** |
| 10 | 옷옷옷옷 v hdm, https://gvg.report/report/53175808-daeb-5e11-a57e-f5b96124d398#map, 9:59 | 옷옷옷옷 Warrior: dead, then back | in his own pit, **330** from the main team (the Prot alone, its one survivor); in the main team from 10:00 | **wrong** (A) |

**4 hold, 6 are wrong.** All four that hold are players back from a split, 2,780 to 4,739 units from their main team. The six wrong ones
are two faults, traced and not mended:

- **A. A one-second artefact of the 2-second step (cases 1, 2, 3, 6, 10).**
  - `Moments.main_team` is kept every SPLIT_STEP (2 s) and read at the even second at or before t.
  - A player who stands up at a base res on an odd second is checked against the main team of the second before, when he was dead.
    So he is not in it: he reads "back" for that one second and joins the main team at the next.
  - "back with the flag at home" fires on that one second. ENGINE_NOTES 12's flicker rule does not absorb it, because the stretch
    before (dead) and the stretch after (main) carry different keys.
  - Before mend 1, the same players stood in the largest group of `fights` at once, so the moment did not appear.
  - It is the same root as the H16 fault mended in 58990c40, from the other side.
- **B. Two readings of the main team disagree (case 8).**
  - Fun's split of five into QenK's base (`Moments.attempts`, 7:37 to 8:54) ends with "main team joined": the attempts reading takes
    the five as the main team come to the split. So Air Ele 4's span ends and piece 1 reads him "back from a split".
  - `main_team` (R-335) still has Fun's main team as Air Ele 1 and the 7 Monk until 9:52 (57 s later), and he is still in QenK's
    base.
  - Piece 1's "back from a split" does not ask that he be at home: it asks only that his span on the split ended in the last 20 s.

**How many of the new free moments these could be.** In the stored state, 528 free moments are new after the mends (the count of 512
used to draw the ten keyed them without the player).
- **277 have the player inside the main team 2 s later**: 150 from a base res, 107 from a split, 20 others. These are the candidates
  for fault A.
- **251 still have him apart 2 s later**: 35 from a base res, 167 from a split, 47 from inside a group.

Fault B cannot be counted from the stored state: it needs the attempts' ends beside the main team.

Neither is mended (the co-ordinator's word). For the next round:
- A is a reading of `main_team` at the second itself, or of the even second after it for a player who has just stood up;
- B is the attempts' "main team joined" end against R-335's main team, which is the next round's first item (players joined into one
  fight) seen from the other side.

## G. Fault A mended; fault B stored; ten more free moments read (Fable Analysis 26, fa26-free.md)

**Fault A, mended (3394f775).**
- A player's place against the main team at second t is read at a second where he is alive or dead as he is at t. Dead at t: "dead".
  Alive at t but dead at the even second before: the main team of the next even second.
- **Chosen by Claude: the next even second, not `main_team` at t itself.** `main_team` is built every 2 s and the plays read it. A
  second build at every second would cost run time and risk moving plays; the next even second is already built.
- No stretch is dropped for being short.

As built:
- **Cases 1, 2, 3, 6 and 10 of section F are gone.** Each of those players is in his main team at his second. The four that held, and
  case 8 (fault B), still read "back".
- **Free moments:** 878 before, **719** after (e55b0435 had 484).
- **Of the 277 candidates, 146 are gone:** 145 from a base res, 1 other.
- **131 remain:** 107 from a split, 5 from a base res, 19 others. So the 107 "from a split" are players who really rejoined within 2 s,
  not the step fault.
- **Stretches under 3 s that read "back":** 1,987, counted only.
- 0 errors, 323 Classic pass, plays unchanged (6,936 the same against e55b0435).
- State moments: 4.82 a match-minute.

**Fault B, stored only (369bcc46).** "back from a split" carries `split_end` (the attempt's own end reason) and `in_main_team_at_end`,
with no test on either. 0 errors, 323 Classic pass, plays unchanged; nothing else changes. On the development set, by distinct "back
from a split" entry:

| split_end | entries | in_main_team_at_end |
|---|---|---|
| left | 407 | False on all |
| main team joined | 356 | False on all |
| routed | 170 | False on all |
| killed | 34 | False on all |
| match ended | 1 | False on all |

**As built, `in_main_team_at_end` is False on every entry.** At the second his span ends the player is never in `main_team`, so the
field does not divide anything. B, as Fable Analysis 26 defined it, is then every "main team joined" entry: 356. Of the read cases,
section F's case 4 (Men v hold 5:39, which held) and section G's case 6 below (which holds) both end "main team joined" with the
player not in the main team. So that test also takes players who really were apart. It is for the next round to read, not to mend now.

**Ten more free moments**, drawn at random from the 719 at 369bcc46, one each from ten matches not used in section F:

| # | match, replay, time | player: from, to [how the split ended] | where he is, against his main team | verdict |
|---|---|---|---|---|
| 1 | RACK v hdm, https://gvg.report/report/d06ef3c7-521d-5de4-a453-5fdb82c7c467#map, 3:35 | RACK 8 Monk: split, back [left] | on the field on hdm's side walking home, 7,920 from the main team in RACK's pit | **holds** |
| 2 | NwAy v Men, https://gvg.report/report/d6ef0b00-a841-55ac-a976-4eca9f15c175#map, 11:33 | NwAy Fire Ele: split, back [left] | on the field on Men's side, 2,353 from the main team (Mesmer, 7 Monk); all seven together at NwAy's back door by 11:43 | **holds** (apart at the second, rejoining) |
| 3 | hold v hook, https://gvg.report/report/fe0bdc51-c534-5b26-ae81-159809f5b3b7#map, 12:11 | hook AoB Derv: split, back [left] | in the greater stand area, 7,759 from the main team at hook's front door | **holds** |
| 4 | Men v hold, https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map, 8:19 | Men Prot: split, back [main team joined] | on the field on hold's side with six of Men; R-335's main team is the Mesmer and the 7 Monk, 5,293 away | **wrong: fault B** |
| 5 | Men v Crew, https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map, 3:59 | Men AoB Derv: dead, back (base res) | in Men's pit, 8,189 from the main team at the stand; carrying Men's flag by 4:09 | **holds** |
| 6 | Men v NwAy, https://gvg.report/report/c19f13e3-7c93-5ea8-ae4c-16f2d75104da#map, 2:09 | NwAy Hammer: split, back [main team joined] | on the field on Men's side walking home, 6,820 from the main team at NwAy's front door; 1,524 by 2:19 | **holds** (tagged B, but he is apart) |
| 7 | Book v One, https://gvg.report/report/7761aa5f-0ff1-5724-a537-f257af86b9a5#map, 10:53 | Book Dervish: split, back [left] | in the greater stand area, 2,329 from the main team on the field on Book's side | **holds** |
| 8 | xxx v NwAy, https://gvg.report/report/62c3fad6-2ebb-5a65-ae51-186c08822dc4#map, 20:45 | xxx Fire Ele: split, back [routed] | still at NwAy's back door, 9,910 from the main team in xxx's pit; dead there at 20:55 | **wrong, not B**: "back from a split" asks only that his span ended (routed), not that he has left |
| 9 | ohno v Book, https://gvg.report/report/9eb315c2-bb0f-54aa-ae59-20db911cdbed#map, 20:59 | ohno 7 Monk: split, back [left] | at Book's front door, 4,044 from the nearest main team player; all eight together in the greater stand area by 21:09 | **holds** (`fights` has all eight as one group: C1's fault, not this one) |
| 10 | One v Men, https://gvg.report/report/9c9f7436-11d7-5283-a5aa-cbcc5f68bb77#map, 6:47 | One AoB Derv: dead, back (base res) | at One's front door, 5,303 from the main team in the greater stand area; carrying One's flag by 6:57 | **holds** |

**8 hold, 2 are wrong.** One is B. The other (case 8) is the part Fable Analysis 26 listed beside B for the next round: "back from a
split" asking that the player has left the split's group, not only that his span ended. That is one wrong for a cause other than B,
under the line of two, so the check does not stop. Neither is mended.

## Part 1 section 3 rows

These are unchanged from r4-1.md: situation.py is the same file as r4-1 f4a7eccb, apart from the weapon swap marker, which changes
nothing while the stand-in is in place.

## The development set (82 matches)

Each join was run from its own commit, in a detached worktree, with the scratch driver. Checks: `review.py score` with main's key,
`compare.py` against main's run (e6b9e3cd, the same tools as c8fb1857), and a scratch diff of everything outside the plays against the
run before.

| commit | piece | Classic | plays (compare.py) | outside the plays |
|---|---|---|---|---|
| 22738272 | 2, with the joiner's state | 323 pass | 0 changed | only `state` new |
| f1641bab | 5 | 323 pass | 0 changed | only `job_stretch` new |
| 0447d0bb | 6 | 323 pass | 1,624 changed, all under `tested_call`, the keys and counts r4-6.md names | r4-6's new death and after-cap keys; `hyp` changed on 569 after-cap rows and 1 unplaced (its named amendment) |
| 84836627 | 7 | 323 pass | as piece 6 (0 changed beyond it) | only facts3 and energy keys new, 0 changed |
| a3496205 | 4 | 323 pass | as piece 6 | only `state_moments` new |
| e55b0435 | piece 1 fixes | 323 pass | 0 changed against a3496205 | only the state's own keys: 17,194 to 17,288 stretches, 6,975 to 6,971 state moments |
| 0861bc35 | 8 (rebuilt) | 323 pass | 0 changed against e55b0435 | only `flag_holds` and `flag_chain` new: 586 chains (7.1 a match), 7.5 links a chain, 0 not read |

Errors: 0 in every run (82 matches, 5,428 moments). The development set at e55b0435:
- **State moments:** 6,971 in 1,537 match-minutes, **4.53 a match-minute**. By kind: job 3,262, flag 1,388, nothing (b) 490, free 484,
  on our ground 467, nothing (a) 371, nothing (c) 326, nothing (d) 183.
- **Fighting seconds** (a group holding both teams): 86,526, of which 42,807, **49%**, are inside a job stretch.
- **Batch 18:** not run here. No stored replay outside the development set is read before a Train batch takes it in (R-901), so its
  rate waits for the trial.
