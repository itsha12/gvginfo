# Fable Analysis 39, read 1: round 7's marks, the commentary counts, the readability gaps, round 8's list (11 December 2026)

**The answers.**
1. **The merge may go (steps 8 and 9 of `fa38-read-2.md`).** Nothing in his marks holds it. I set main's plays
   beside round 7's at every card he marked. Of the 21 cards he marked, eleven are right *because of* round 7 (the
   play he confirmed is not told on main at all, or is told wrongly there). One loss is round 7's own: card 6. The
   other "wrong" and "partly" marks are faults main has too, two of them told better by round 7 than by main.
   Section 1.
2. **None of the 14 readability gaps is round 7's own, and none holds the merge.** `modelpage.py` is the same file
   on main and on `round-7`; main's page has the same holes. But the reader was given one page and could not see
   what round 7 did to it: **19 of the 61 family tests changed their verdict** between main's page and round 7's,
   17 of them in the three families round 7 re-tells. And one glossary line is probably stale once round 7 lands
   (what "the main fight" is). Section 2.
3. **Round 8's list** is in section 4, eleven items, each with its GvG meaning, its coverage-grid row and whether
   it needs his ruling. Almost all of it is measurement first (R-465): his marks and the commentary say where the
   faults live, not yet what the rebuild is.
4. **Three questions for him**, section 5, each in full: card 15; what makes card 17 "not really a fight"; and
   the long one on one of card 1. One more (a smite monk who also heals, counted as a monk) is written out and
   may wait.
5. **Builders:** the merge builder (Opus) for steps 8 and 9 with three additions; a small key filing (Opus); two
   Opus measurement builders for round 8's first items; the model page's wording (Opus, Report lane). **No Fable
   builder:** nothing here is specified to build. Section 6.

**Is the question right?** In three places, not quite.
- *"A wrong that round 7 caused, versus one carried."* Right test, but the three "wrong" cards are not the only
  candidates. Two "partly" cards (15, 17) hold plays that only round 7 tells, so they had to be looked at too.
  And "caused" cannot be read from the marks or the cards: it needs main's plays of the same seconds. I made that
  comparison (one small script over the merge builder's two plays files; no engine run).
- *"Which readability gaps are round 7's own."* The gaps are in the page's words, and round 7 did not touch the
  page's code. Where round 7 shows on the page is in its figures, which the reader could not compare.
- *"The commentary findings."* One match. The counts are good for choosing what to measure in every match and as
  named tests; none of them is a mend (Fable Analysis 36's trap stands, and R-465).

**Read whole:** the brief; `fa38-handover.md`, `fa38-read-1.md`, `fa38-read-2.md`; `commentary-counts.md`;
`round7-readability.md`; `round7-merge.md`; `fa36-handover.md`; `coord-pending.md`; `docs/HANDOFF.md` at main
a5f5f1be; his set-4 marks (`data/situations/marks.json`), all 24 cards with their lines and the `detail` of the
eleven he did not mark plainly right; the 30 p5 rows of main's key with every check; `docs/PLAN.md` section 12;
WORKFLOW "Holding these rules"; `fa36-read-2.md` (b) and `fa36-read-4.md` section 4.
**Run by me** (scratch scripts in `C:\Users\jhenr\AppData\Local\Temp\claude\s\348842186451\scratchpad\`: `win.py`,
`win2.py`, `show.py`; no engine run): main's development plays (`main.json`, main b61d3959) beside round 7's
(`on.json`, the frozen development plays) at every marked card's seconds; main's `knowledge/model.md` beside the
round 7 page, row by row; `git diff origin/main origin/round-7` on `modelpage.py` (empty); the bars of the monks
of HC v Men from `data/matches/2026-11.json`.
**Not read or run:** `fa36-read-4-commentary.md` and anything in `.claude/discussion/` (as told); `fa37-read-1.md`
and `round7-trial.md` beyond its headings and its defenders table; WRONG-TURNS; any replay against positions (so
"round 7's own" below means *main told it otherwise*, not *I saw who stood where*); the 19 changed family rows'
cases; the code behind any reading.

## 1. His marks: what is round 7's, what is carried

Times are ours; Tolkano's clock is ours within 2 s (card 1's 1:00 is Tolkano 1:01) [corrected 19 December: it was given as 11 s behind, which is the
difference in the games' lengths].

**Right, and round 7's gain (11 cards).** Main does not tell these, or tells them wrongly:
- Card 2, six games: a lone player pushing the flagger. Main has **no push play at all** in Apes v BcS 1:46, HC v
  cope 1:04, OG v cope 13:42 or push v True 16:40; round 7 tells each as a push by one player.
- Card 5 (hold v BcS 13:26): the four at BcS's back door a split. Main tells no split there until 14:04.
- Cards 9, 10, 13, 16, 18, 19, 21, 22: a second fight while players are split elsewhere. Every one of these
  numbers plays is new in round 7 (main tells none of them, or, at card 13, a 3 v 2 where he confirms 4 v 3).
- Card 1 (hold v Dz): main told the one on one as "Dz's split by the back door, one against one defending" for
  two minutes; round 7 tells nothing there. He marked it right, with a question (section 5, question 3).
Card 4 (hook's full collapse) reads the same on both. Card 20's "7 v 4 is correct" is also a play only round 7 has.

**Wrong or partly, one by one.**

| Card, game, time, replay | He says | Main told | Round 7 tells | Whose fault |
|---|---|---|---|---|
| 6, 옷옷옷옷 v Team c8e26dc9, 17:28 (Tolkano 17:28), https://gvg.report/report/c8e26dc9-8cfb-5a36-aa1a-38f8c416753d#map | two defend (Ranger, 8 Monk); Team's Hammer and 7 Monk are in the field fight | **two defending (Ranger, 8 Monk)**, 17:26 to 17:52: what he chose | four defending (Hammer, 7 Monk, Ranger, 8 Monk); the split named as Fire Ele and Prot | **round 7's own** |
| 7, same game, 17:50 (Tolkano 17:50) | four and one, two groups | one split of five | one split of five | carried |
| 8, Men v hold 572c2f95, 10:40 (Tolkano 10:40), https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map | three defend; hold's Mesmer is in the main fight | five defending, the Mesmer and the Earth Ele among them | four defending, the Mesmer among them | carried; round 7 is nearer |
| 11, Apes v BcS 617aa3df, 20:58 (Tolkano 20:59), https://gvg.report/report/617aa3df-f264-553b-afe2-b9f5cb7068c2#map | BcS's four at Apes's front door are its main team | "BcS's split by the front door: 4 players" | the same split; and new, "BcS up 2 v 1 in the main fight" at the stand | carried (the name); the 2 v 1 he did not dispute |
| 12, Apes v cope ce7e957d, 6:58 (Tolkano 6:58), https://gvg.report/report/ce7e957d-b8a2-5c04-a7cf-b0e4f3fa5816#map | the four of cope fight in Apes's pit | "4 v 3, Apes's front door" | the same place name | carried |
| 14, BcS v hook 9d84b1e6, 6:30 (Tolkano 6:31), https://gvg.report/report/9d84b1e6-6aef-5d0c-a417-fb87875add27#map | BcS has five defending (party slots 3, 2, 5, 6, 8) | four defending | four defending; and new, "hook up 3 v 2" at the stand | carried |
| 15, Book v Apes 27d03c34, 22:24 (Tolkano 22:25), https://gvg.report/report/27d03c34-b283-5a83-a5dd-70a02424523d#map | partly, no words | "Book up 5 v 1, Apes's pit" from 22:26 | "5 v 2, then 5 v 1 from 22:46"; and new, "Book down 1 v 3, Apes's front door" | not known: both plays differ from main's. Question 1 |
| 17, OG v cope 84586253, 11:40 (Tolkano 11:40), https://gvg.report/report/84586253-61c8-5848-ad75-1bfda24302ba#map | "Just too messy, not really a fight or important moment" | "OG up 4 v 2, OG's front footmen" only | the same; and new, "cope up 3 v 1 (then 2 v 1) at the greater stand area" | the stand-area play is round 7's; the footmen play is carried. Question 2 |
| 20, Team v BcS 2c764dac, 1:30 (Tolkano 1:31), https://gvg.report/report/2c764dac-d2cb-50e3-a072-6b5b3bb9b633#map | Team's Hammer is pushing BcS's flagger (the Mesmer) | "Team's split, one player (Hammer) against 1 defending (Mesmer)", and a push play that ends a second before it starts (1:28 to 1:27) | the same two plays | carried |
| 22, ohno v NwAy a0d60daa, 1:26 (Tolkano 1:27), https://gvg.report/report/a0d60daa-0700-5a31-a1f5-495c0db986df#map | right; "leaves out: 5 v 4 split back door" | no split told before 1:52 | no split told before 1:52 | carried |

**What this says.**
- **Card 6 is the one place where a moment he marked reads worse on round 7 than on main.** It is the same fault
  as card 7, twenty seconds earlier: 옷옷옷옷 has players away in two places (two Eles at Team's back door, four out
  on the field going to Team's front door) and the engine joins them into one split, so the field fight's players
  become the split's defenders. Main had that fault from 17:50; round 7 has it from 17:28.
- It does not hold the merge, for four reasons. It is an open check, not a failing row he marked before (R-494 is
  about those; the key reads 322 and 0). It was known going in: it was put on his card because a Fable read
  doubted it. It cannot be mended without the rebuild of who defends a split, which was withdrawn twice in round
  7 as too large, and a rule written to save one row is not allowed (R-465). And on his own marks round 7 is far
  ahead: eleven right through it, one lost.
- **The defenders of a split are the weak reading.** On the older marked split rows the size and defenders are as
  he marked them at 64 of 70 (`round7-trial.md`, section 4). On this set, three of the five cards that ask who
  defends are not as he says (6: four for two; 8: four for three; 14: four for five).
- **Two of his marks are new tests for the main team's name** (Fable Analysis 38's first item): card 11 (the name
  sits on BcS's two at the stand; he says the four at Apes's front door are the main team) and card 22 (ohno's
  name sits on two at the stand while five of one team are at a back door against four, told as no split at all).

**Four things about the filing (for a small key filing, section 6; none holds the merge).**
- p5-1's middle check ("no split play told from 1:32 to 3:56") is Claude's reading of "right as told". His words
  were "What is the chase? I confirm it's a 1v1 on hold's side": he confirmed the fact, and did not say that two
  and a half minutes of it should be told as nothing. The check should say so in its `why` until he answers
  question 3.
- p5-6 should say that main told this as he chose, so round 8 knows it is round 7's own.
- p5-14 names the player of party slot 6 by a guess; the slots are in `data/matches/` and it should be looked up.
- p5-10 [corrected 19 December: Tolkano's clock is 1 s ahead in this game, so his 10:08 is 10:07 ours, with the engine; the 11 s below, and the
  test made of them, came from the wrong clock]: his "from 10:08 (tolkano time)" is 10:19 ours; the engine's two fights start at 10:08 ours. Marked right
  and rightly not a fault, but 10:08 to 10:19 goes to round 8 as a named test of when a second fight starts.

## 2. The readability gaps

**None is round 7's own.** `git diff origin/main origin/round-7 -- tools/replay_analysis/modelpage.py` is empty,
and main's page (made 7 December) has the same sentences: "seven weights, below" with no weights below, the same
row labels, the same curves. **None holds the merge**: the reader explained every part of the engine in GvG
terms; what he could not explain is what the page leaves unsaid.

| Gap | What it is | Goes to |
|---|---|---|
| 1 | the stand-in's seven weights and its own test are not on the page | round 8, Report lane; it matters most, since every family row is priced on it (and the price is under review, R-1055) |
| 2 | why the "worse" tests are worse | round 8, Reading: item 10 of section 4 answers part of it (the three worst rows are the "from our cap" rows with the known clock fault) |
| 3, 4, 5, 6, 7, 8, 9, 10, 12, 13 | wording: one-call rows without their alternatives; the two stand rows; "Difference" and "without" on the execution rows; two labels; the deaths curves' terms; the deaths reading's weight in the win model; overlapping Lord measures; glossary; "What waits" | Report lane, an Opus builder, any time (a report module: no cache moves) |
| 11 | the kill to make and the decision records show no figures | round 8, Report lane, when those records are read by something (R-496) |
| 14 | the page does not say which run fitted the two models; and the trial did not write the page at all | round 8, tooling: a trial should make `model.md` and keep it with its output |

**What the reader could not see, and is round 7's.**
- **19 of 61 family tests changed verdict** from main's page to round 7's (1,007 matches both; 58,362 plays
  against 59,528). By family: numbers advantage 5 of 12, the answer to a split 7 of 12, the main fight while a
  split is out 5 of 12 (three of them to "too few to call"), the flag family 1 of 16, the opening 1 of 8. In all 13
  better, 33 not clear, 10 worse became 11, 37, 9. Examples, main then round 7:
  - "Up on numbers from a runner away, 180 s on": too few to call (28 cases) → stay and kill, +16.5 points (97 cases): better.
  - "A split of one player, 60 s on": +4.4, better → +2.2, no clear difference.
  - "A split of three, one defender, 60 s on": −2.9, worse → −1.2, no clear difference (90 s stays worse, −5.8).
  - "A split of four or more": better at 60 and 90 s → better only at 180 s (+10.8), and the advice moved from a mirror to fewer than the split.
  - "Down in players, our split out, 60 s on": +3.9, better → +1.6, no clear difference.
  - "Up on numbers from kills": still better, but the leading advice moved from "run a flag for a backup" to "stay and kill".
  No verdict is advice and none is used, so this holds nothing. But it is the plainest thing the page shows this
  round: **a family row that reads "better" does not survive a re-telling of the same matches' plays.** For him,
  in words, with the snapshot of this batch; and for the price talk: a row should not be called advice on one
  telling.
- **The glossary's "main" and "the main fight" are probably stale.** The page says the families, the win model
  and the truths read the main fight "as the older readings do: the two main groups within 2,500 units". Round 7
  re-tells the numbers plays (1,166 more plays, their scenario "in the main fight"), so for the families at least
  that sentence is likely no longer true. I have not read the code: the merge builder checks which readers now
  take round 7's main team, and the two glossary lines are rewritten at step 9 with ENGINE_NOTES 11 to 13.

## 3. The commentary counts (HC v Men 029c0e7c, one match)

Replay for every time below: https://gvg.report/report/029c0e7c-f732-5f44-ab2d-b41a6cd0b2d7#map

**Count 1, decisions told: 15 of 33.** The rule was strict (a play of the right kind and team *starting* within
20 s). What the 20 misses are:
- **14 are decisions he calls in the middle of a play that is already running.** Nine inside a flag play (a stay
  that goes on 90 s: 6:45, 7:34, 11:16, 12:37, 15:48; a hand-off or a route inside a run: 7:17, 16:30, 17:53; a
  push on the runner still on at 3:58) and **five inside the one Lord play of 21:36 to 27:54**: giving up the
  flags (22:11), who goes on the Lord (24:19), HC stepping out of its pit and Men falling out of HC's base
  (25:24), farming Lord damage with the knight balled on the Lord (26:32). The engine tells a play by where it
  starts; he judges choices along it.
- **Three are a team's own run told only inside the other team's flag play** (1:58, 5:26, 9:50).
- **Two are a flag left part-way or a player sent back after a cap** with no play of that team near (2:38, 5:04).
- **One has no kind at all**: pulling back to res a monk at once and not waiting for the base res (1:26).

**Count 2, the state as he counts it: 5 same, 2 partly, 3 a player out, 2 differ, of 12.** Where the two sides of
the map are plain the engine's count is his, player for player (0:02, 9:11, 18:13, 19:30). Every difference is one
player at the edge of a fight: a runner or carrier counted where he stands (Monk 4 setting off at 5:26; Men's
Ranger carrying at 8:27; HC's Mes/A away at 12:08), a monk at the seam of two groups (0:52, 6:14), and once who is
a monk (12:08: he counts Men's Monk 4, a Word of Censure smiter, as a monk; R-457 counts a smiter as damage; in
this match that player dealt 24,169 and healed 8,188, where the backline monks healed 24,000 to 48,000). At about
14:00 his clock is some 15 s early; that is not the engine's.

**Count 3, why a player died: all 10 deaths found; agree 1, partly 4, disagree 4.** The pattern is one thing:
- **His whys are about where the monk was and why.** The 8 Monk had gone back to defend or heal a knight (3:05,
  9:50); the Prot was walking home out of range (4:09); the 8 Monk was late, standing at the gate (14:25); the
  monk stood too far out with nothing to protect (22:18), or was drawn in to infuse a Dervish who was too far in
  (27:27).
- **The engine's whys are about the skill bar in the last seconds**: a heal ready and not cast, a late prot, a
  cast into a ready interrupt, "too fast". Where no monk was in range it says so as a fact and calls no fault,
  and never says what the monk was doing instead.
- **Its "too deep" measure does not agree with him once in the three deaths where either speaks of depth** (9:50
  the engine says too deep, he says the monk was away; 22:18 and 27:27 he says too far out or too far in, the
  engine says not too deep).
- **Two readings contradict him on a fact and are checks, not opinions (R-452):** at 4:09 the engine says the 7
  Monk had a heal ready that would have saved the Dervish and that the Prot cast in the window, where he says the
  Prot was out of range; at 9:58 the engine has 10 of 250 damage from NPCs, where he says NPC damage and one
  damage dealer. Each needs one print of distances and damage before anything is said.

## 4. Round 8's list, for him (each item: what it is, its row on the coverage grid, whether it needs his ruling)

Items 1 to 5 come from his marks and the tests carried; 6 to 9 from the commentary; 10 and 11 are the clock
faults. **Only items 3, 4 and 10 need a word from him**, and only after a count; the rest are measurements or
faults he has already marked.

1. **Which part of a divided team is the main team, where the name sits on three or fewer.** In GvG terms: a
   group that never broke up and stepped out of its own back door for forty seconds is told as a split (push v
   True 597fe160, 9:10 to 9:58, https://gvg.report/report/597fe160-569e-5180-ae19-0f1b1ce79e10#map), by the same
   line that rightly tells five going round the back for three minutes as a split (Apes v cope ce7e957d, 6:26).
   A measurement only (`fa38-read-1.md`, section 2): for every such stretch, who held the name in the 30 s
   before, where the larger part stands, how long it is away. The two games must fall in different cells. New
   tests from his marks: Apes v BcS 20:58 (card 11) and ohno v NwAy 1:26 (card 22). Four of the seven tests
   carried sit here too. *Row:* splits and their answer; the main fight while a split is out. *His ruling:* none
   now.
2. **Who defends a split, and two groups away told as one split.** The defenders are the players fighting the
   split, not team mates in another fight near it; players away in two places are two splits. His marks: cards 6
   and 7 (옷옷옷옷 v Team 17:28 and 17:50), card 8 (Men v hold 10:40, three defend), card 14 (BcS v hook 6:30,
   five defend). Card 6 is round 7's own and is this item's first test. A measurement first: at every split
   play, the defenders the engine names against the players of that team who trade skills and damage with the
   split's players over it; printed at his 75 marked split rows. Then one Fable read and a design; the rebuild
   was withdrawn twice in round 7 for want of exactly this measure. *Row:* splits and their answer (the answer
   and the collapse). *His ruling:* none: his marks and R-1105 say it.
3. **Which small second fights are fights.** Round 7 tells 1,166 more plays, most of them a second fight "from
   players split elsewhere". He marked eight right (4 v 3, 4 v 2, 3 v 1, 2 v 1 among them) and one "too messy,
   not really a fight or important moment" (card 17, one against three). A count over every game: these plays by
   the size of the smaller side, their length, and the damage dealt in them each way. *Row:* the main fight while
   a split is out. *His ruling:* yes, after his answer to question 2 and the count: what is told and what is not.
4. **A long one on one away from both teams.** hold v Dz efb56ec6, 1:30 to 3:50 (Tolkano 1:31 to 3:51),
   https://gvg.report/report/efb56ec6-4ef7-57bd-a53b-cc0ba78e84a6#map: hold's Ritualist and Dz's Dervish fight
   alone on hold's side until the Ritualist dies; round 7 tells nothing for those minutes. An even fight is no
   numbers advantage and not a split as he reads it, so no kind of play holds it. *Row:* none: it would be a new
   one. *His ruling:* yes (question 3): a new kind of play is his to allow.
5. **Three faults he has marked, each small, each counted over every game before it is touched.**
   (a) A lone player on a flagger who is not carrying is told as a split of one against one defender (card 20;
   round 7 mended it only where the flagger carries), and that game holds a push play whose end is before its
   start: counted everywhere and made a self-check that stops the run (R-460). *Row:* a push on a flagger.
   (b) The place a fight is named at: "Apes's front door" where he says Apes's pit (card 12). *Row:* every
   play's place; a team held in its base. (c) When a second fight starts: Book v One 10:08 against his 10:19.
   *His ruling:* none.
6. **Choices made inside a long play.** From the commentary: he calls nine decisions inside flag plays and five
   inside one Lord play, and the engine tells one play for each. A count over every game first: how long flag
   stays and Lord plays run, and what changes inside them (a run begun late, a player leaving the pit, the flags
   given up). *Rows:* flag runs: in hand, double run; keeping eight; the Lord push, the play for 28:00. *His
   ruling:* later, as a design: the inner decisions of a Lord push would be new kinds of play.
7. **A team's own run told only in the other team's play.** Three of his calls. A count: runs with no play of the
   running team within 20 s. *Row:* flag runs, the other team's side. *His ruling:* none.
8. **The count of a fight at its edges.** A runner or a carrier counted in the fight he stands in, a monk at the
   seam of two groups, a smiter who also heals. One print of positions at each of the five seconds of count 2
   that differ, before anything is asked. *Row:* who has the job to kill, on each side of the map. *His ruling:*
   perhaps one (question 4), after the print.
9. **Why the monk was not there.** At a death with no monk in range, what the nearest monk did in the ten
   seconds before: whom he cast on (an NPC, a team mate elsewhere), whether he moved toward or away, whether he
   stood. Over every death in every game; and "too deep" printed against his three depth calls, with the two
   fact checks of count 3. *Rows:* positioning to play defensively (not read today); healing NPCs and the team;
   deaths: why. *His ruling:* none now. A hypothesis from one match until the count is in.
10. **The clock of the "from our cap" flag scenarios** (`fa36-read-2.md`, b). In "our flag just in, theirs still
    coming", the stay and the single run are read from our cap, the double run from fourteen seconds before it,
    and their starts are a flag apart. The model page's three worst rows are these scenarios (−12.6, −9.3 and
    −16.0 points on about 110 cases each), so part of "why the worse are worse" is this fault (likely; not
    measured). *Row:* flag runs: their run, run again. *His ruling:* yes: whether a double run is decided when
    the second player goes back or at the cap, put to him with moments (his words of 4 December speak to it).
11. **A second that holds a cap, read on both sides of it by the situations page** (`fa36-read-4.md`, section 4;
    his note on set 3's situation 2 was right). Report lane, small, when another set is drawn. *His ruling:* none.

The seven tests not met and the five small losses of `fa38-read-2.md`, section 3, stay on the list as tests of
items 1 and 2. S2 (the first fight left to the split) comes only after item 1's read, with its four tests.

## 5. For Denning

**Question 1. Set 4, card 15: what is partly wrong?** Book v Apes, Druid's Isle, 16 September, Tolkano
https://tolkano.com/match/1789592781369528 at 22:13 to 22:33 (gvg.report
https://gvg.report/report/27d03c34-b283-5a83-a5dd-70a02424523d#map at 22:24 to 22:44). The card said: with Apes
held in its base, five of Book fight two of Apes at Apes's pit, and one of Book is against three of Apes at
Apes's front door. You marked it partly right and wrote nothing. The parts it could be:
(a) the one of Book against three at the front door is not a fight (he is running, or passing, or it is the same
fight as the pit's);
(b) the count at the pit is wrong (the older reading said five against one, from 22:26);
(c) Apes is not held in its base then;
(d) something else.
*What the data says:* both plays are new or changed in round 7, so either may be the fault. *Recommendation:*
none; this is yours to say. One letter is enough.

**Question 2. Set 4, card 17: what makes it "not really a fight"?** OG v cope, Uncharted Isle, 17 October, Tolkano
https://tolkano.com/match/1792268603691382 at 11:29 to 12:01 (gvg.report
https://gvg.report/report/84586253-61c8-5848-ad75-1bfda24302ba#map at 11:40 to 12:12). The card told two fights
beside OG's split: four of OG against two, then three, of cope at OG's front footmen; and three, then two, of cope
against one of OG at the greater stand area. You wrote "Just too messy, not really a fight or important moment."
On the same set you marked right a two against one at the stand for forty seconds (RJT v RACK, card 19) and a
three against one at Apes's pit (Apes v cope, card 13). So a lone player against several is sometimes a fight to
tell. Which is it here:
(a) both fights at card 17 are not worth telling, or only the one against three at the stand;
(b) and why: nobody is really attacking (players passing through or holding ground); or it is too short or moves
too much to be one fight; or nothing is at stake there.
*Why it matters:* round 7 tells about 1,100 more of these second fights; your eight "right" marks say most are
real. Your answer sets what the count of item 3 looks for. *Recommendation:* none before the count.

**Question 3. Set 4, card 1: should a long one on one be told, and as what?** hold v Dz, Uncharted Isle, 10
October, Tolkano https://tolkano.com/match/1791663966877101 at 1:31 to 3:51 (gvg.report
https://gvg.report/report/efb56ec6-4ef7-57bd-a53b-cc0ba78e84a6#map at 1:30 to 3:50). You asked "What is the
chase?": the card's word for the two and a half minutes in which hold's Ritualist and Dz's Dervish fight alone
on hold's side, which you confirmed is a one on one. It ends with the Ritualist dead at about 3:50, and the
Dervish then kills a footman (4:26) and an archer (4:57) at hold's back. The engine tells hold's Ritualist as a
split of one from 1:02 to 1:30, then nothing until the Dervish is told as Dz's split of one from 3:58. Before
round 7 it told those minutes as Dz's split of one with one defender. The options:
(a) nothing, as now: a one on one is not a play;
(b) a fight of its own, one on one, told once with how it ended (R-1105: a small group fighting apart from the
rest is a fight of its own);
(c) Dz's split of one from the moment the Dervish is on hold's side, with the Ritualist defending.
*Recommendation:* (b). Two players are out of both teams' fights for two and a half minutes, it ends in a death
and two NPCs, and under (a) no part of a report speaks of it; (c) is what you seemed not to read it as. It
would be a new kind of play, which is why it is asked.

**Question 4 (may wait for a print). A smite monk who also heals: a monk, damage, or half?** HC v Men, Isle of
Meditation, 5 November, https://gvg.report/report/029c0e7c-f732-5f44-ab2d-b41a6cd0b2d7#map at 12:08. In your
commentary you counted Men's push at HC's side as two damage and two monks, with Men's Monk 4 (Word of Censure,
Smiting 16) as one of the monks. Your ruling R-457 counts a smiter as damage. In that match he dealt 24,169 and
healed 8,188 (Men's two backline monks healed about 24,000 and 39,000 to 48,000). (a) damage, as R-457; (b) a
monk when he is healing; (c) half and half, as the hybrid Ritualist (R-1088). *Recommendation:* (c) if his bar
carries real heals, else (a); a builder prints the bar's heals first, so this may go to him with item 8.

**For him to know, no answer needed:** card 6 reads worse on round 7 than before (above); 19 of 61 family tests
changed verdict on the same matches (section 2).

## 6. Builders

All Opus. **No Fable builder**: no step here is a build with a design behind it. Item 2 (who defends a split)
will likely need one in round 8, after its measurement and a read; it is flagged then, not now.

1. **The merge builder: steps 8 and 9 as written, with three additions.** (a) At step 8 the development score
   prints set p5 check by check: the 12 open checks not met and every other p5 check met, nothing else. (b) At
   step 9, check which readers (the families' numbers and split plays, the win model, the truths) now take round
   7's main team and main fight, and rewrite the model page's two glossary lines to match; make `model.md` again
   from the second trial's files and commit it. (c) HANDOFF's "Decided by Claude" carries the first two lines
   below.
2. **A small key filing on main (data only):** p5-1's middle check labelled as Claude's reading; p5-6 noted as
   round 7's own (main told two defending); p5-14's slot 6 looked up in `data/matches/`; p5-22's five against
   four read from positions (which team, which door) at 1:26 to 1:50; Book v One 10:08 to 10:19 written beside
   p5-10 as a named test. No check added or removed.
3. **Measurement builder A (the name and the splits), may start now, changes no answer:** item 1 as specified in
   `fa38-read-1.md` section 2, with cards 11 and 22 as two more named tests; item 2's print at the 75 marked
   split rows; item 5's three counts.
4. **Measurement builder B (the commentary's), may start now, changes no answer:** item 3's count of second
   fights; item 7's count; item 8's five prints and Monk 4's bar; item 9's measure over every death, with the
   distances at 4:09 and the damage by source at 9:58 of HC v Men, and "too deep" at 9:50, 22:18 and 27:27.
   Item 6's count if there is room.
5. **Report lane, any time:** the model page's wording gaps (3 to 10, 12, 13), the weights of the stand-in and
   its test on the page (1), which run fitted the models (14); and a trial that writes the page.
One Fable read takes 3 and 4 together when both are in.

## Decided by Claude (his to overrule)

- Round 7 merges with card 6 as an open check. It is the one moment he marked that round 7 tells worse than
  main; it is round 8's item 2, first test.
- The 14 readability gaps do not hold the merge; the two glossary lines are corrected at step 9.
- p5-1's "nothing told" check is kept and labelled as Claude's reading until he answers question 3.
- Nothing is mended from HC v Men; every commentary finding goes to round 8 as a measurement over every game,
  with that match as its named test.
- Round 8's order: items 1 and 2 first (measured at once), 3 to 5 with his answers, 6 to 9 measured beside them,
  10 and 11 when the flag family is next opened.

**For WRONG-TURNS, one line (the project's):** "11 Dec 2026. The readability test was given one page, so it could
find what the page leaves unsaid and not what the round changed on it: 19 of 61 family tests changed verdict from
main's page to round 7's and nobody was asked to compare. Found by Fable Analysis 39 setting the two pages side by
side. The rule: at a checkpoint the reader gets the page before and the page after, and the hand-in lists every
row whose verdict or leading advice moved."
