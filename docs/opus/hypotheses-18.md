# Hypotheses, the stay (13 December): the hand-ins

Opus, the stay test (R-1151, R-1162). Three hand-ins, copied whole in the order they were made: the count, the second
count (as Fable's read of the first set it), and the trade (as Fable's read of the second set it). Only headings and
the place of the prints are changed. Nothing here is an engine reading; the verdict filed is Fable's read of the trade,
in `docs/fable/RESULTS.md` under "The stay", which corrects this page where they differ: **the price holds; the kills
lean, not hold; not filed as a trade (R-1045).** The prints and scratch scripts named below were kept outside the
repository.

## Part 1. The count (the first hand-in)

From Opus: the stay test. This is the count only, as the brief's "The count first" asks. The trade waits for Fable's read
and the co-ordinator's word. These are readings, not advice (R-904). There are no win points (R-1055), nothing sealed was
read, and nothing in the engine changed: the scripts are scratch scripts outside the repository, run on a scratch copy of
main (eadd6b2d). Prints and scripts were kept outside the repository (`stay-count/`).

### The play, in his words (R-1151)
Team A has the stand, a spare flag in hand or on the ground near the stand, and all eight at the stand. A keeps all eight
there through Team B's caps, giving up flag lead for kill time. The stay ends when A sends anyone home for a flag, or
when it stops being a solid eight against eight (or seven) at the stand: a split by either team, a Lord push, or
another play. A kill does not end it: the team res and it is the same play. A late cap over made with the spare does
not end it. It still counts when B also stays after its cap.

### Data
- The 1007 stored counted replays (`common.replay_ids()`, all taken in by a Train batch, `common.taken_in`). The
  tests-only games and the henchman games are out.
- The engine's own readings, unchanged since 68e7e391 (no diff in `tools/replay_analysis/` to main eadd6b2d):
  - every second of the stand's owner, each flag's standing and carrier, the scoreboard's flag lead and R-408's tally
    (batch 4's per-second extract);
  - the record of decisions' split plays;
  - deaths and res times;
  - new in this test, read with the engine's functions: for each of 598 matches with a candidate start, every second
    of both main teams (`Moments.main_alive`, R-335) and where each living player stands (`Moments.place_at`). The
    places are grouped as: the stand or greater stand; the field; own ground (base, doors, footies, pit); the other
    team's ground.

### Definitions (fixed before the ten cases were read; one mend after the push v chic check, see the end)
- **Start (team A at a second):**
  - the stand is A's;
  - A's flag is a spare at the stand: in hand within cap reach, carried by a player standing in the stand or greater
    stand area, or on the ground at the stand;
  - B's flag is at home or has been out 15 s or less;
  - both teams have eight alive and no split is out;
  - A's main team is at least six, every living A player is in it or stands at the stand or in the field (none on
    either base's ground but the spare's carrier), and A's main team is at the stand or in the field;
  - B's main team is not on A's ground;
  - from 0:40, with 130 s or more left.
- **End (the first of these):**
  - *sent home*: A takes its flag up at home. The stay is dated to the second that player left A's main team for it.
    Where he was dead and resed at home and took the flag there, it is dated to the pickup ("resed at home, takes it").
  - *split A* or *split B*: a split play of either team starts.
  - *push A* or *push B*: a main team stands on the other base's ground for 10 s. It is dated from the first of those
    seconds.
  - *back A*: A's main team stands on its own ground for 15 s.
  - *away A*: a living A player who is not the spare's carrier and is not walking back within 60 s of his res stands
    on either base's ground, out of A's main team, for 15 s.
  - *away B*: two such B players (their carrier not counted) do the same.
  - *over*: the match ends. *window*: 600 s.
  - A kill or a death ends nothing.
- **Attack** (R-1086): a main team less any player holding a flag.
- **B also stayed:** B capped inside the stay, B took no flag up at home within the 60 s after that cap, and the stay
  ran 60 s or more past it.

### The count
**404 stays in 206 of the 1007 matches. 233 lasted 30 s or more (144 matches), 127 lasted 60 s or more (94), and 29
lasted 120 s or more (27).** The ten cases read (below) say that a stay under 30 s is mostly not his play: a flag race, a
start that holds only a moment, or a cap over and a run at once. **The 30 s-or-more set is the one the rest of this page
gives**; every figure for all four sets is in `stay-count/count.txt`.

**Length, 30 s or more:** 66 s at the middle (a quarter 43 s or less, a quarter 90 s or more). 106 last 30 to 59 s, 98
last one to two minutes, 22 two to three, 6 three to five, and 1 over five (440 s).

**How each ended (233):**

| end | stays |
|---|---|
| A sends a player home for a flag | 71 |
| a player of A, resed at home, takes the flag there | 7 |
| A's main team pushes into B's base (Lord, pit or NPCs) | 46 |
| a player of A away on a base's ground (unrecorded split, a defender, a flag push) | 38 |
| B sends a split | 25 |
| A sends a split | 23 |
| A falls back to its own base | 12 |
| B's main team pushes into A's base | 8 |
| two of B away on a base's ground | 3 |

So **78 of 233 (a third) end the way he says the play ends by choice: someone goes home for a flag.** The other two
thirds end with the play turning into something else: a push into their base (54 with B's push), a split (48), a player
away (41), or a fall-back (12). Of the 29 stays of two minutes or more: 10 sent home, 8 A's push, 4 A's split, 3 B's
push, 2 back, 2 away.

**Caps spanned (A's, B's):**

| A's caps, B's caps | stays |
|---|---|
| none, none | 64 |
| none, one | 28 |
| one, one | 124 |
| one, two | 17 |

- B capped in 169 of 233 stays, twice in 17.
- A capped (the cap over with the spare) in 141.
- No stay holds two caps of A: once A has capped over, its next flag means a trip home, which ends the stay.

**The cap over** (A's cap after B's cap, 139 cases): 5 s after B's cap at the middle. In 109 it came at once (10 s or
less); in 30 A held it, up to 86 s (MBP v One, 6:31 to 7:57).

**B's boosts in the stay: none, in all 404.** B never holds the stand long enough: its longest hold inside a stay is
115 s, and only 3 stays hold 60 s or more. A takes the stand back before B's boost. A's own boosts: one in 36 stays,
two or more in 3.

**Flag lead and tally, start to end (30 s or more):**
- The scoreboard's flag lead goes from 39 s at the middle (a quarter 36 or less, a quarter 57 or more) to 31 s (5, 42).
  The change is -14 s at the middle, a quarter -36 s or worse, and a quarter none or better.
- R-408's tally goes from 1.12 at the middle (0.95, 1.40) to 0.81 (0.33, 1.06): -0.39 at the middle, a quarter -0.90
  or worse.
- In the 60-s-or-more set: -16 s of flag lead and -0.51 of the tally at the middle. In the 120-s-or-more set: -12 s and
  -0.88.

So the stay gives up flag lead as he describes. It is the price side of the trade, still unpriced.

**Attack seconds** (17,428 s of the 30-s-or-more stays; R-1086, a carrier is no attacker). Rows are A's attack, columns
B's:

| A \ B | 8 | 7 | 6 or fewer |
|---|---|---|---|
| **8** | 2,469 s (14%) | 2,447 s (14%) | 930 s (5%) |
| **7** | 2,050 s (12%) | 5,746 s (33%) | 1,698 s (10%) |
| **6 or fewer** | 402 s (2%) | 1,051 s (6%) | 635 s (4%) |

- **A full eight against seven or fewer is 19% of the stay's seconds.** A is the larger attack in 29%, level in 51%
  and smaller in 20%.
- A's attack is seven far more often than eight (55% of the seconds). The spare's carrier is out of A's attack while
  he holds it in hand, and the R-335 main team often leaves one player standing at the stand just outside it.
- Deaths during the stay are in these seconds too (kills don't end it).

**Spare at the start:** in hand 206, on the ground 27. That fits his "usually in hand".

**B also stayed: 13 of 404** (all 30 s or more): Crew v Book 5:27, cope v hold 5:55, BcS v TFS 2:56, hold v MBP 8:15,
Men v Book 2:04, NwAy v Crew 0:49, One v Dz 4:04, One v Fun 1:01, Apes v MBP 6:14, hdm v HC 14:02, Rum v Dz 1:43, MBP v
chic 2:43, One v chic 5:12 (times are the stay's start; links in `stay-count/all_stays.txt`). A count only: too few to
cut anything by.

**The development games (the check):** 79 of the 82 are counted (the other three are the tests-only games). They hold
31 stays in 20 games; 20 of the 31 last 30 s or more. Their shape is the same as the whole:
- length 38 s at the middle;
- caps: one each 16, none 11;
- flag lead -6 s and tally -0.31 at the middle;
- eight against seven or fewer in 26% of the seconds;
- B also stayed in 2;
- ends: split B 8, A's push 7, sent home 6 plus 1 resed at home, away A 3, back A 2, split A 2, away B 2.

### Ten stays read against the replay (drawn across the ends, seed 1151; prints in `stay-count/read10.txt`)
Each was read from both teams' groups every 15 s, every carry, every death and every cap. Tolkano's clock is ours.

1. **げえええ v chic, 13:48 to 15:44, 116 s, ended sent home**
   (https://tolkano.com/match/1789648513884805 at 13:48). **His play.**
   - げえええ eight at the stand against chic's eight throughout.
   - chic capped 14:36 and げえええ capped over at once (14:39). Both stayed eight on eight.
   - げえええ sent a runner at 15:44. Flag lead 38 to 16 s; tally 1.05 to 0.53.
2. **MBP v One, 6:26 to 8:34, 128 s, ended push A** (https://tolkano.com/match/1789248606548688 at 6:26). **His play,
   with the cap over held.**
   - One capped 6:31. MBP's Mesmer held the spare from 6:12 and capped over only at 7:57, 86 s later, with One's next
     flag out since 6:33.
   - MBP eight at the stand until it pushed into One's base at 8:11.
3. **cope v Team, 5:51 to 7:00, 69 s, ended away A** (https://tolkano.com/match/1788721644046350 at 5:51). **His
   play.**
   - Caps traded 6:16 and 6:18. cope eight at the stand while Team ran again.
   - cope pushed toward Team's base at 6:51 and one player left at 7:00.
   - Scoreboard flag lead 62 to -42 s (Team's carries counted as runs under way).
4. **Men v Apes, 1:12 to 2:11, 59 s, ended push A** (https://tolkano.com/match/1790283017354395 at 1:12). **His play,
   ended by a push after kills.**
   - Men eight at the stand with the spare in hand; it was dropped at 1:26.
   - Men killed eight from 1:30 to 2:12 and pushed into Apes's base.
5. **push v chic (another game), 12:16 to 13:54, 98 s, ended away B** (https://tolkano.com/match/1791877271198392 at
   12:16). **Mostly his play.**
   - push seven or eight with the spare on the ground from 12:37.
   - chic in two groups (five and three) on its own side.
   - chic capped 13:37 and push capped over at 13:57.
6. **hold v chic, 9:33 to 10:31, 58 s, ended push A** (https://tolkano.com/match/1792957494061120 at 9:33). **Partly.**
   - hold's eight fought on chic's half of the field (spare on the ground) and killed three, then went into chic's
     base.
   - An eight-against-eight with the spare, but not at the stand: the field counts as at the stand here.
7. **Team v Crew, 19:01 to 19:24, 23 s, ended sent home** (https://tolkano.com/match/1789076456246415 at 19:01).
   **Not a stay: the other choice.** Crew capped 19:15, Team capped over 19:16 and sent a runner at once.
8. **cope v Book, 14:50 to 15:12, 22 s, ended split A** (https://tolkano.com/match/1791400057707719 at 14:50). **Short.**
   cope's Mes/A held the spare (14:47 to 16:29), and cope sent a split at 15:12.
9. **cope v Dz, 10:08 to 10:22, 14 s, ended split B** (https://tolkano.com/match/1789849685825774 at 10:08). **Not his
   play.** A flag race with both flags out, ended by Dz's split.
10. **hook v Apes, 8:03 to 8:09, 6 s, ended away A** (https://tolkano.com/match/1789164898255477 at 8:03). **Not his
    play.** Both flags out; a start that held a moment.

**What the reading tells and what it gets wrong:**
- His play is there in 4 of 10, partly in 2, and is not the play in 4. Those 4 are all under 30 s: that is why the
  count above is given on 30 s or more.
- Every end was read as the print shows it: the run, the split, the push, the player away.
- Two limits:
  - "Away A" can be a player who goes to stop their flag at their door; it is read as the play changing shape, not as a
    choice to run.
  - Fighting on the other team's half of the field counts as at the stand (case 6).

### The held-out check: push v chic (https://tolkano.com/match/1790172825541883), his shape at 14:32, 19:20, 20:38
**A mend, said plainly:** the first definition found none of the three. It asked for every A player to be inside the
R-335 main team and for B's main team to be at the stand or in the field. At 14:32 chic's Mes/A stood at the stand with
the flag just outside chic's main group, and push's main team had fallen back to its base. At 20:38 push's Mesmer stood
at the stand just outside push's group.

The rule was changed to where each player stands (at the stand or in the field counts as present; B's main team need
only be off A's ground). The resed-runner rule was fixed in the same pass (print `pvc_diag_first_definition.txt`).
**So push v chic is no longer a clean held-out check:** it found a fault in the definition, and the mend is general,
not set to his times. Read on the mended definition, all three of his shapes are found:

- **14:32 (chic stays): found as 14:20 to 15:01, 41 s, ended push A.**
  - chic's Mes/A brought the flag to the stand and dropped it at 14:31.
  - push had fallen back to its base; its Monk took their flag up at 14:34.
  - chic moved its team to push's base. push's carriers dropped three times (14:50, 15:13, 15:27) with no cap.
  - The reading ends the stay at 15:01, when chic's main team is on push's ground: the play becomes a flag push at
    their door.
- **19:20 (chic stays): found as 19:13 to 20:31, 78 s, ended when chic's Water Ele, resed at home, took chic's flag
  there.**
  - chic's Necromancer dropped the spare at the stand at 19:20.
  - chic's Water Ele died at 19:32 (no end: a kill).
  - push capped at 20:11 and chic did not cap over.
  - Flag lead 42 to -32 s; tally 1.79 to -1.13: the flag lead given up, as he describes.
- **20:38 (push stays): found as 20:38 to 22:18, 100 s, ended push A.**
  - push's Mesmer dropped push's spare at the stand at 20:38.
  - chic's Water Ele carried from 20:31 for 95 s and never capped: push's eight held the stand against him. He died at
    22:14.
  - push went into chic's base at 22:18. Attack mostly 6 or 7 against 7; 8 against 7 for 18 s.

The match has no cap after 20:11 through 28:01, and two more short stays by push (25:27).

### What the count says, plainly
- The play he describes is in the record: about 230 stays of 30 s or more in 144 of the 1007 counted matches. In the
  ones read it looks as he says: A holds eight with a spare, B caps, A caps over (usually at once, sometimes held), and
  A keeps eight.
- It is short more than long. The middle is about a minute; 29 last two minutes or more; one passes five. Most span
  one cap a side.
- It ends by a trip home in a third. Otherwise the play turns into a push into their base, a split or a player away.
- It gives up flag lead: -14 s of the scoreboard's lead and -0.39 of the tally at the middle, more in the longer stays.
  B gets no boost inside it.
- A full eight against seven or fewer is about a fifth of its seconds.
- B also staying is rare: 13.

### For the trade (not started; waits for Fable and the co-ordinator)
The other side of the choice is in the record: short "stays" that end in a run right after the cap over (case 7),
and the stays cut by how they ended. Not yet measured:
- kills and own deaths;
- the trade's held comparison.

## Part 2. The second count (three counts, no comparison)

From Opus: the stay test. This hands in the three counts that section 2 of Fable's read asks for, with no comparison and
no verdict. The trade waits for the read of these counts and the co-ordinator's word. These are readings, not advice
(R-904); there are no win points (R-1055) and nothing sealed was read. No engine change: scratch scripts outside the
repository, run on a scratch copy of main (eadd6b2d). Prints and scripts were kept outside the repository (`stay-count-2/`).

### What changed from stay-count.md
1. **No floor.** Every start is kept and sorted by what was chosen, never by length. The 30 s set is gone from every
   figure here.
2. **"A player of A away" is told in three kinds**, by the place and the engine's own push-on-the-flagger record
   (R-371, `Moments.flag_pushes`):
   - *out to push their runner*: he is one of A's pushers in a flag-push record at that second;
   - *gone home (a defender)*: he stands on his own ground;
   - *on their ground (a split not recorded)*: the rest.
3. **A mend found while building these counts, said plainly.** In the first run, 26 of the "ended by something else"
   after A's cap over were a player of A "gone home". He was in fact the next runner: he stood on his own ground for
   15 s before taking the flag up, so the away rule fired first.
   - Now a player away who takes A's flag up at home within 45 s is *sent home*, dated from when he left A's main team,
     as before.
   - This moves 32 ends from "away A" to "sent home" (84 to 116). It is a fault of the reading, not a new threshold:
     the rule "any trip home for a flag ends the stay" (R-1151) is unchanged.
4. **The field is told by half.** The engine's place reading names the half of the field a player stands on (by the
   Lords), so A's main team past the middle is marked.
5. **Four versions, so that his two answers only pick which stays are in.** The method is the same in all four.

| version | Q1: one player out to push their runner | Q2: the fight on their half of the field | stays | matches |
|---|---|---|---|---|
| **as built** | ends the stay | still the stay | **405** | 206 |
| q1no | still the stay | still the stay | 405 | 206 |
| q2yes | ends the stay | ends the stay (A's main team there 10 s) | 378 | 195 |
| both | still the stay | ends the stay | 378 | 195 |

Every figure below is the "as built" version unless a line says otherwise. Each version's whole count is in
`stay-count-2/count_<version>.txt` and `labels_<version>.txt`.

6. **push v chic is a development game** (counted with the 82; it is the 83rd). No game stands in as held out.

### Count 1: from A's cap over to the first player leaving for home (151 caps over made inside a stay)
Labelled at the cap-over second, on TA's clock. "Leaves for home" is the stay's *sent home* end: the second the runner
left A's main team.

| label | caps over |
|---|---|
| ran again: a player leaves for home inside 10 s | **19 (too few)** |
| between: leaves 10 to 45 s after | 58 |
| stayed: nobody leaves inside 45 s | 38 |
| ended inside 45 s by something else: no choice read | 36 |

- **The "ended" 36:** split B 12, split A 9, back A 5, a defender gone home 4, push A 3, push B 2, away B 1.
- **The other versions:**
  - q1no: 19, 58, 38, 37.
  - q2yes: 18, 57, 37, 37.
  - both: 18, 57, 38, 37.
- **"Ran again" is too few on the 10 s line**, and the line splits a cluster. The seconds from the cap over to the
  runner leaving (97 caps over ended by *sent home*), in 5 s bands:

  | seconds | 0-4 | 5-9 | 10-14 | 15-19 | 20-24 | 25-29 | 30-34 | 35-39 | 40-44 | 45-49 | 50-54 | 55-59 | 60+ |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
  | caps over | 3 | 16 | 17 | 12 | 6 | 7 | 4 | 8 | 4 | 2 | 6 | 2 | 8 |

  - Half leave inside 20 s. The three "between" cases read all left at 15 to 16 s, and the print shows each as the
    next run plainly sent (the runner picks the flag up 15 to 20 s later):
    - Team v Crew at 17:47 (https://tolkano.com/match/1789076456246415, left 18:02);
    - chic v 戦戦戦戦 at 5:14 (https://tolkano.com/match/1794468330814514, left 5:24);
    - Book v Free at 3:18 (https://tolkano.com/match/1788986416854711, left 3:34).
  - **Not settled by me (R-465):** whether "ran again" is told inside 10 s, as the read sets it, or by a line drawn
    from the dip in this table (about 20 s). It is a choice for the read; with 20 s the "ran again" side would be 48.
- **Cases read** (`stay-count-2/read2.txt`, 12 at this label):
  - *Ran again*, 3 of 3 runs:
    - Crew v Rudi 4:54 (https://tolkano.com/match/1788898509623547);
    - Team v Crew 19:16 (https://tolkano.com/match/1789076456246415);
    - TFS v Dz 8:09 (https://tolkano.com/match/1790026929922713).
  - *Stayed*, 2 of 3 his play:
    - HH v Men 12:39 (https://tolkano.com/match/1790352067958674): HH eight at the stand until 13:32.
    - hdm v HC 14:55 (https://tolkano.com/match/1792957780838472): hdm eight, HC lose five from 14:50 to 15:53.
    - RACK v chic 6:40 (https://tolkano.com/match/1794025541817445): RACK's eight on chic's half until chic's split
      at 7:28. This one is his question 2.
  - *Ended*, 3 of 3 not a choice: Men v Crew 3:39 (Crew push Men's base, Men lose four), Book v Men 8:18 (Book
    scattered), RACK v chic 22:19 (chic's split).

### Count 2: from B's cap, A's spare still at the stand, to A's cap over (169 of B's caps inside a stay)
Labelled at B's cap. 36 more of B's caps came with A's spare no longer at the stand (lost or taken up). They are not
labelled.

| label | B's caps |
|---|---|
| capped over at once (10 s or less) | 118 |
| held 10 to 45 s | **26 (too few)** |
| held: no cap over inside 45 s | **5 (too few)** |
| ended inside 45 s by something else: no choice read | **20 (too few)** |

- **The "ended" 20:** sent home 9 (the spare lost and a runner sent: One v DMG 12:39, the 8 Monk with the spare died at
  12:46), plus 1 resed at home; push A 2, split A 2, split B 2, a split not recorded 2, back A 1, away B 1.
- **Held, of any length: 31. Too few on this record** for the trade's c, as the read expected.
- **The other versions:** 119/26/5/20 (q1no), 117/25/5/20 (q2yes), 118/25/5/20 (both).
- **Cases read:**
  - *At once:* chic v 戦戦戦戦 6:14, HH v Men 12:39.
  - *Held 10 to 45 s:* Team v MBP 4:17 to 4:28 (https://tolkano.com/match/1795287934553461; 11 s, Team walking back
    to the stand); cope v hold 4:51 to 5:10 (https://tolkano.com/match/1792529820170126; cope spread in three
    groups). Neither is a deliberate hold.
  - *Held, none in 45 s:*
    - Apes v MBP 6:44 to 7:39 (https://tolkano.com/match/1794687473764300). Apes eight at the stand, the cap over
      55 s later. **His H26 picture.**
    - RV v ohno 6:09 (https://tolkano.com/match/1789314537149231). RV's spare on the ground; ohno pushes RV's base at
      7:04.
  - *Ended:* Book v True 5:22 (Book's main team at True's base: the play is a push); One v DMG 12:39.

### Count 3: "a player of A away", in its three kinds (30 stays end so, as built)

| kind | stays |
|---|---|
| gone home (a defender) | 15 |
| on their ground (a split not recorded) | 12 |
| out to push their runner | 3 |

- After the mend in point 3 above, only 3 of the stays ended by one player out to push their runner. **His question 1
  moves 3 stays, not 38.** q1no keeps all 405 stays; their ends move by one or two each.
- **The cases read, two of each kind:**
  - *Out to push their runner:*
    - Book v ohno 4:49 (https://tolkano.com/match/1788724656948394). One player on ohno's side while ohno's carriers
      dropped at 4:40 and 4:45: yes.
    - Crew v GW크 4:44 (https://tolkano.com/match/1795285962506346). Three of Crew went onto GW크's carrier: a flag push
      by three, not one.
  - *A split not recorded:*
    - RJT v Apes 5:05 (https://tolkano.com/match/1795281191489224). One player walks into Apes's base: yes.
    - Book v hook 5:22 (https://tolkano.com/match/1794607892584574). Book spread in five groups: unclear.
  - *A defender:*
    - DMG v Apes 4:09 (https://tolkano.com/match/1789332716332072). DMG scattered: unclear.
    - Fun v cope 12:43 (https://tolkano.com/match/1788734495857361). A stay of 1 s; one player home: yes, but no stay
      to speak of.

### His question 2 (the fight on their half of the field)
- **If it ends the stay** (q2yes), 18 stays end on "half A". The others that started there are not stays at all, which
  is 27 fewer stays.
- **In push v chic:**
  - push's stay from 20:38 ends at 21:59 instead of 22:18;
  - chic's 14:20 stay is cut in two (14:20 to 14:28, 14:40 to 14:50);
  - chic's 16:30 stay is not a stay.
- **The case:** hold v chic 9:33 (https://tolkano.com/match/1792957494061120) ends at once on q2yes.

### The no-floor count, as built (for the ledger; full in `count_built.txt`)
- **How many:** 405 stays in 206 matches.
- **Length:** 37 s at the middle (a quarter 10 s or less, a quarter 70 s or more). 172 last under 30 s, 108 last 30 to
  59 s, 98 one to two minutes, 20 two to three, 6 three to five, and 1 longer (440 s).
- **Ends:** sent home 116, resed at home and took it 7, push A 78, split B 59, split A 50, away B 40, away A 30,
  back A 16, push B 9.
- **Caps:** none 217, B only 37, one each 134, one of A's and two of B's 17.
- **Boosts:** B none in 405. A has 1 in 39, 2 in 2, 4 in 1.
- **Flag lead and tally**, start to end, at the middle:
  - the scoreboard's flag lead 42 s to 37 s: no change at the middle, a quarter -24 s or worse;
  - the tally 1.12 to 0.98, -0.16 at the middle, a quarter -0.63 or worse.
  - The read's filed row of -14 s and -0.39 is on the 30 s floor; with no floor the middle is 0 s and -0.16, because
    the short stays hold no cap.
- **Attack seconds** (18,967 s): A 8 against B 7 or fewer is 19%; level 51%; A smaller 19%.
- **The spare at the start:** in hand 323, on the ground 82.
- **B also stayed:** 13.

**Development games (the 82, with push v chic): 36 stays in 21 games.**
- Length 41 s at the middle.
- Ends: push A 10, split B 8, sent home 8 plus 2 resed at home, back A 2, split A 2, away A 2, away B 2.
- Flag lead -10 s and tally -0.31 at the middle.
- B never boosts. The cap over comes at once in 13 and is held in 3.

### For the read
- **Count 1's line.** At 10 s the "ran again" side is too few (19). The cases read at 15 to 16 s are plain runs. A line
  at about 20 s, from the dip in the table, gives 48 against 38 "stayed".
- **Count 2 is mostly "at once" (118).** "Held" of any length is 31, too few for the trade's c on this record.
- **Question 1 moves 3 stays; question 2 moves 27.**

## Part 3. The trade (the ledger, the comparison at the cap over, the held cap over)

From Opus: the stay test, run as `stay-count-2-read.md` sets it:
- (a) the ledger of every stay;
- (b) at A's cap over, a player home inside 45 s against nobody inside 45 s;
- (c) the held cap over, as counts only.

It is run on the "as built" version (405 stays), the table of record: Denning answered his question 2 on 13 Dec, "Still a stay" (the eight on eight on their half of the field, the spare back at the stand). The "q2yes" version, in which the fight on their half ended the stay, is kept only as a side print at the end. These are readings,
not advice (R-904): no held-out test has been run, and none can be until a commentary of his names a game no session has
opened. There are no win points (R-1055) and nothing sealed was read. No engine change: scratch scripts outside the
repository, on a scratch copy of main (eadd6b2d). Prints and scripts were kept outside the repository (`stay-trade/`).

**In short**
- **Kills (what the stay is said to buy):**
  - From A's cap over, keeping eight makes **+0.85 kills in 120 s** against sending a player home inside 45 s (holds
    across games, three-way held cells).
  - About 0.5 of that is made in the first 45 s, the same seconds that decide the label. In the 120 s after the label
    is settled it is **+0.67 (holds across games, at the edge)**.
  - **Not tested with the fight state** (too few) **or inside one match**: only 7 of 82 teams hold both labels.
- **Own deaths:** no difference.
- **The price:**
  - the scoreboard's flag lead, **-19 s at 120 s (holds)**;
  - A's own caps, **-0.37 (holds)**;
  - B's caps fall too, **-0.28 (holds)**;
  - neither side gets a boost.
  - After the label is settled (45 to 165 s), the price shows **no difference**: the flag lead given up is given up in
    the first 45 s.
- **The ledger:**
  - Over every stay, A makes **0.53 kills a minute against 0.65 usual on the same terms** (R-1084's cells), and loses
    0.39 a minute against 0.48 usual.
  - The stays that kept eight 45 s past their cap over make the usual rate (0.72 against 0.69).
  - The stays that ended in a trip home make half the usual (0.27 against 0.57).
- **The cases:**
  - Kept eight: his play in 6 of 10, partly in 4. The 4 are the fight moving onto their half or a team falling back.
  - Home inside 45 s: 10 of 10 a plain run.

### Data and how it is run
- **Stays:** stay-count-2's definitions, frozen, for 405 stays in 206 of 1007 counted games (as built, of record); the q2yes side print has 378 in 195.
- **The terms and their usual rates (R-1084):** the engine's own `killrate.record` stretches, as stored in round 7's
  trial plays file (today's engine, unchanged since 68e7e391). The main fight only, each side's C2 cell (`killrate.cell`:
  damage less their monks, their monks, the difference, their lower monk's band, the cause of the numbers, the size).
  - A side's usual rate is its kills a second in that cell over every counted game, **leaving the stay's own match
    out** (R-1089's rule, by one match rather than the ten folds; a cell with under 60 s left out is not read).
  - A stay's "usual" is the sum over its main-fight seconds of the usual rate of A's cell at each second; the same for
    B's kills (A's own deaths).
- **Kills and own deaths, all:** every death of either team (with its res time).
- **Caps, boosts, the scoreboard's flag lead and R-408's tally:** the engine's per-second readings.
- **b's figure:** batch 2's (the difference held alike inside cells, each cell weighted by its smaller side; the 90%
  range from drawing whole matches again, 200 times; "no-info" is the 95th percentile with the label shuffled inside
  the cells). Verdict words: holds, leans, no difference, too few (a side under 30).
  - Cells: alive each side, the minute (0-5, 5-10, 10-15, 15+), and the tally band at the cap over.
  - Plus the fight state (the deaths model's thirds), held on 554 cached games only ("on half").
  - Inside one match: the same team in the same game.

### (a) The ledger: every stay, no comparison
**All 405 (as built):**
- **Time:** 18,967 s; 18,312 s in the main fight, with a usual rate read on 18,001 s.
- **In the main fight:** A made **161 kills against 196.2 usual** on those terms (0.53 against 0.65 a minute). A lost
  **119 against 144.5 usual**.
- **Everywhere:** 172 kills (0.54 a minute), 117 own deaths (0.37 a minute).
- **Flag lead and tally:** the scoreboard's flag lead goes from 42 to 37 s at the middle; the change at the middle is
  none, a quarter -24 s or worse. The tally goes 1.12 to 0.98 (-0.16 at the middle).
- **Caps and boosts:** caps A 151, B 205. Boosts A 47, **B 0**.
- **The terms, in A's main-fight seconds:**

  | A's damage less B's monks, with B's monks | share of the seconds |
  |---|---|
  | 2 over three or more monks | 36% |
  | 1 over three or more | 18% |
  | 1.5 over three or more | 16% |
  | 2.5 or more over two | 10% |
  | the rest | 20% |

  - R-1083's label of A's side: "expected" 59%, "a chance" 17%, "not expected" 24%.
  - B's lower backline monk's band: 39 and over 6,818 s, 29 to 38 6,273 s, 13 to 28 4,022 s, 12 or under 413 s, not
    read 786 s.

**Cut by** (kills made in the main fight against usual; own deaths against usual; flag lead and tally change at the
middle):

| cut | stays | kills, actual against usual (a minute) | own deaths, actual against usual | flag lead | tally |
|---|---|---|---|---|---|
| **the spare in hand at the start** | 323 | 149 against 176.9 (0.54 against 0.65) | 104 against 125.6 | -2 s | -0.20 |
| **on the ground** | 82 | 12 against 19.3 (0.40 against 0.65) | 15 against 18.8 | 0 | 0.00 |
| **ended before any cap of B's** | 217 | 69 against 58.8 (**0.80 against 0.68**) | 23 against 38.8 | 0 | -0.02 |
| **held a cap of B's** | 188 | 92 against 137.4 (**0.42 against 0.64**) | 96 against 105.7 | **-20 s** (a quarter -45 or worse) | **-0.54** |
| at A's cap over: **home inside 45 s** | 77 | 21 against 49.2 (0.26 against 0.62) | 18 against 33.7 | -6 s | -0.20 |
| at A's cap over: **nobody inside 45 s** | 38 | 48 against 46.1 (**0.72 against 0.69**) | 21 against 33.2 | **-36 s** | **-0.70** |
| at A's cap over: ended otherwise | 36 | 10 against 21.8 (0.28 against 0.64) | 22 against 16.3 | -3 s | -0.17 |
| B also stayed (listed; too few to cut) | 13 | 27 against 26.0 | 21 against 21.2 | -26 s | -0.44 |

**By how it ended** (this cut holds its own result: a stay that kills is a stay that pushes; read as a description,
not a comparison):

| end | stays | kills, actual against usual (a minute) | own deaths, actual against usual |
|---|---|---|---|
| sent home | 116 | 34 against 72.4 (0.27 against 0.57) | 35 against 54.7 |
| push A | 78 | 98 against 62.7 (1.53 against 0.98) | 12 against 28.0 |
| split B | 59 | 6 against 14.0 | 9 against 13.5 |
| split A | 50 | 15 against 17.8 | 2 against 9.9 |
| away B | 40 | 3 against 4.0 | 0 against 0.4 |
| away A | 30 | 1 against 5.1 | 10 against 8.0 |
| back A | 16 | 2 against 10.6 | 23 against 12.7 |
| push B | 9 | 2 against 6.1 | 21 against 11.5 |
| resed at home, took it | 7 | 0 against 3.7 | 7 against 5.7 |

**What the ledger says:**
- **Kill time with the spare before B caps makes a little more than usual.** That stretch costs no flag lead (0 at the
  middle).
- **Once B has capped it makes two thirds of usual, and the flag lead falls 20 s.**
- **The stays that keep eight 45 s past the cap over make kills at the usual rate for their terms, not above it**,
  while giving up 36 s of flag lead and 0.70 of the tally at the middle.
- The extra kills of part (b) below are against the team that ran, which makes half the usual rate. They are not above
  what those terms usually give.

### (b) At A's cap over: nobody home inside 45 s (38) against a player home inside 45 s (77)
- **The groups:**
  - "Ended otherwise" (36) is kept apart. 120 s results need 120 s of match left (37 of the 38).
  - **Only 7 of 82 teams (match and team) hold both labels**, so "inside one match" stands on 7 team-games. It is
    printed and is not a test.
  - With the fight state, 18 against 30: too few.
  - "Free to choose" (both teams eight alive and no death in the 10 s before the cap over) is 31 against 70. It stands
    in for "under a kill attempt or a player just down": the engine's kill attempts are not read here.

| result (stayed less ran) | 120 s from the cap over | 240 s |
|---|---|---|
| **kills** | **+0.85 (+0.36 to +1.48; no-info 0.52), holds**; raw 1.49 against 0.57 | +0.95, leans |
| own deaths | -0.06, no difference; raw 0.73 against 0.68 | -0.18, no difference |
| **A's caps** | **-0.37 (-0.62 to -0.17; 0.29), holds**; raw 1.35 against 1.70 | -0.60, holds |
| **B's caps** | **-0.28 (-0.52 to -0.04; 0.27), holds**; raw 0.81 against 1.09 | -0.45, holds |
| boosts, either side | none in either group at 120 s; no difference | no difference |
| **scoreboard's flag lead change** | **-19 s (-30 to -11; 13), holds**; raw -15 against +6 | -15 s, leans |
| tally change | -0.15, no difference | -0.10, no difference |

**The label and the kills that make it.**
- Kills in the first 45 s (the seconds that decide the label): +0.51 (+0.27 to +0.84; 0.25), holds. Raw 0.63 against
  0.20.
- **From 45 s to 165 s, once the label is settled:**
  - kills **+0.67 (+0.09 to +1.48; 0.62), holds at the edge**; raw 1.17 against 0.60;
  - own deaths -0.32, no difference;
  - B's caps -0.21, no difference;
  - flag lead -3 s, no difference.
- So part of the 120 s gain is kills that kept the team from running. After the choice is settled about two thirds of
  a kill more is still made in two minutes, and the flag price is no longer seen.

**Free to choose (31 against 70):**
- kills in 120 s +0.94, holds;
- own deaths +0.03, no difference;
- A's caps -0.36, holds;
- B's caps -0.25, leans;
- flag lead -21 s, holds;
- kills 45 to 165 s +0.65, leans.

**The caution the read asked for** (raw, from the cap over, 120 s):

| group | kills | own deaths | B's caps | flag lead change |
|---|---|---|---|---|
| ran (home inside 45 s) | 0.57 | 0.68 | 1.09 | +6 s |
| stayed (nobody inside 45 s) | 1.49 | 0.73 | 0.81 | -15 s |
| ended otherwise | 0.60 | **0.89** | 1.14 | **-31 s** |

"Stayed" means no split, push or fall-back broke the stay inside 45 s. The stays that were broken make the fewest kills,
lose the most and give up the most flag lead. Counting from the cap over for all three shows it.

**The ladder inside "home inside 45 s"** (each too few; no verdict; raw at 120 s):

| left for home | caps over | kills | own deaths | A's caps | B's caps | flag lead change |
|---|---|---|---|---|---|---|
| inside 10 s | 19 | 0.47 | 0.58 | 1.68 | 1.00 | +15 s |
| 10 to 20 s | 29 | 0.45 | 0.69 | 1.69 | 1.10 | +10 s |
| 20 to 45 s | 29 | 0.76 | 0.72 | 1.72 | 1.14 | -5 s |

**Ten cases a side** (drawn fresh, seed 1153, none of the stays read before; `stay-trade/readb.txt`; Tolkano's clock is
ours):

*Nobody home inside 45 s:*
1. **Men v yM, 2:15** (no Tolkano; https://gvg.report/report/1796f9bc-b1cd-51a2-a7c2-7f3bb496a17a#map). **His play.**
   Men eight at the stand to 3:06, then a split. No kills.
2. **BcS v Team, 21:12** (https://tolkano.com/match/1795119813941399). **His play.** BcS eight to 21:58, one kill
   (21:54). Later lost five while running.
3. **Team v 옷옷옷옷, 1:17** (https://tolkano.com/match/1791057254459650). **His play.** Team's Monk 5 died at 1:32,
   옷옷옷옷 capped 1:45, and the resed monk took the flag at home 2:02.
4. **Men v cope, 7:01** (https://tolkano.com/match/1790719612804763). **His play.** Men eight at the stand to 8:28; one
   kill (7:10).
5. **One v chic, 6:46** (https://tolkano.com/match/1789058065756726; not free: a death just before). **Partly.** One's
   eight moved onto chic's half (his question 2).
6. **DUM v RV, 11:20** (https://tolkano.com/match/1790532041227366). **His play.** DUM eight to 12:22; no kills.
7. **MBP v chic, 3:24** (https://tolkano.com/match/1795594077797131). **Partly.** MBP eight at the stand, then fell back
   toward its base as chic came on; chic capped 4:42.
8. **True v hook, 2:40** (https://tolkano.com/match/1791496903065262). **Partly.** True's eight on hook's half: four
   kills, and hook's carriers dropped four times (his question 2).
9. **BcS v Book, 12:12** (https://tolkano.com/match/1794000338466519). **Partly.** BcS's eight back on its own side while
   Book pressed; Book capped 12:57.
10. **DUM v RV, 3:35** (https://tolkano.com/match/1794108803889746). **His play.** DUM eight at the stand to 4:42, then
    a split. Two kills at 5:00 and 5:18.

*A player home inside 45 s:*
1. Team v BcS, 5:38 (https://tolkano.com/match/1790536800768632; not free);
2. hold v hook, 8:22 (https://tolkano.com/match/1793916763025752);
3. Men v HC, 2:26 (https://tolkano.com/match/1793052054037869);
4. Team v cope, 8:12 (https://tolkano.com/match/1788721644046350);
5. hdm v MBP, 5:06 (https://tolkano.com/match/1795292458725341);
6. Crew v hook, 9:29 (https://tolkano.com/match/1789248994995870);
7. One v DMG, 3:01, left at 31 s (https://tolkano.com/match/1789581574332825);
8. NwAy v Men, 1:48 (https://tolkano.com/match/1789804082744405);
9. げえええ v push, 12:16 (https://tolkano.com/match/1789582118942154);
10. hook v DMG, 4:59 (https://tolkano.com/match/1788724436537530).

**All 10 are a player sent for the next flag**, and the print shows the run. In NwAy v Men it is a flag race with many
drops.

### (c) At B's cap: counts only
| B's caps with A's spare still at the stand (169) | count |
|---|---|
| capped over at once (10 s or less) | 118 |
| held 10 to 45 s | 26 |
| held, no cap over inside 45 s | 5 |
| ended inside 45 s by something else | 20 |

Held of any length is 31: too few, and not run. The one clean case of his hold is Apes v MBP, 6:44 to 7:39
(https://tolkano.com/match/1794687473764300): Apes kept eight at the stand and capped over 55 s after MBP's cap.

### Verdict words (R-1045: each result its own)
- **What staying is said to buy, kills: holds across games** (+0.85 in 120 s from the cap over; +0.67 after the label
  is settled, at the edge). **Not shown with the fight state (too few) or inside one match (7 team-games).**
- **What it gives up:**
  - **flag lead -19 s in 120 s, holds across games**;
  - **A's caps -0.37, holds**;
  - B's caps fall too (-0.28, holds). Keeping eight also slows their flags.
  - **Their boost: never** (0 of 405 stays; none in either group of b).
  - Own deaths: no difference.
- **So, across games, it reads as a trade: about 0.85 of a kill for about 19 s of flag lead and a third of a cap of
  ours in two minutes**, part of it decided by the kills of the first 45 s. Inside one match it is not tested on this
  record.
- **The ledger qualifies the gain.** Keeping eight 45 s past the cap over makes the usual kills for those terms
  (0.72 against 0.69 a minute), not more. Running makes half the usual. The gain in (b) is against a team that sends a
  player away, not above what eight usually make.
- A reading, not advice (R-904): no held-out test of his has been run.

### Notes for the read
- The usual rates leave out the stay's own match, not the ten folds of `cache.FOLDS`. A difference of method, said
  plainly.
- "Free to choose" stands in for the engine's kill attempts, which were not read: eight alive each side and no death in
  the 10 s before.
- Part (b) labels stay-count-2's 151 caps over unchanged: 77 home inside 45 s, 38 nobody, 36 ended otherwise. No 20 s
  line was drawn (R-465).

### Side print: the q2yes version (not of record; his answer was "Still a stay")
The fight on their half of the field ending the stay: 378 stays in 195 games (`ledger_q2yes.txt`, `partb_q2yes.txt`).
- **Ledger:**
  - all: 155 kills against 184.5 usual (0.54 against 0.66 a minute); own deaths 104 against 133.9;
  - before any cap of B's: 194 stays, 66 against 52.6;
  - held a cap of B's: 184 stays, 89 against 131.9;
  - home inside 45 s: 75 stays, 20 against 46.8;
  - nobody inside 45 s: 37 stays, 44 against 44.2;
  - ended otherwise: 37 stays, 12 against 22.3.
- **At A's cap over** (37 against 75; 7 of 80 teams hold both labels):
  - kills in 120 s +0.75, holds;
  - own deaths -0.02, no difference;
  - A's caps -0.38, holds;
  - B's caps -0.28, leans;
  - flag lead -20 s, holds;
  - tally -0.18, no difference;
  - kills 45 to 165 s +0.68, holds at the edge.
