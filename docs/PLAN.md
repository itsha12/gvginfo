# GvG Info: the plan from here

**Approved by Denning on 2026-11-30 (R-897 to R-905; round 2 reordered and the coverage grid, R-908 to R-920; sections 1, 8 and 12 brought up to what has been done and ruled, R-990).** This is the plan: it takes the place of "Steps" and "Build
plan from here" in `docs/REDESIGN.md`, whose "Family 4" and "What waits" stand. It was drawn up after a review of the
whole project with him, from the handoff, the run reports, the learning report of the rebuild and the commit history.
Replaced in place as rounds finish: the state of each round is in `docs/HANDOFF.md`, never here.

## 1. The output is the match report
The match report is what GvG Info is for. Everything else (the families, the tests on unseen matches, the cards, the
review pages, the model page) is machinery, and it matters only where it makes a report better or more correct.

**The test of any job:** which part of a report does it add to or correct? A job with no answer is not built; if it
may matter later it goes under "What waits" (`docs/REDESIGN.md`).

Where the report stands (1,007 counted matches after R-989; round 1's checkpoint, Train batch run 46674645824):

| Part of a report | The engine reads it | In the report |
|---|---|---|
| Teams, builds, hall, line-up, the chance of winning from the start | yes | yes |
| Deaths: why, with the missed prot, heal or interrupt | yes | yes |
| Flags: the answer to their run, running again | yes | yes |
| Flags: a flag in hand, a double run from the sender's side | yes | identified in round 11 (PLAN 8 item 5); no card, hypotheses test whether it was right (R-1207) |
| The opening | yes | an account (round 1) |
| Splits and the answer to them | yes | an account and a trade line (round 1) |
| A push on a flagger | yes | an account (round 1) |
| The main fight while a split is out; the base res in the danger zone | yes | one line; sentences in round 2 |
| The Lord push and the play for 28:00 | yes | one line; the account with aggressiveness in round 2 (R-917); the last minutes' view after the fit of record (R-977) |
| A team held in its base, the numbers moments, the morale boost | yes | one line; execution events with their own time in round 3 (R-957) |
| Execution beyond kills and deaths (flag runs, the split, the runner pushed, what became of a death) | round 2 | the team report (R-912), round 2 |
| The game plan: fight at main, split game, turtle, play for 28:00 | round 4 | round 5 |

Execution, for each team and each part, is in the coverage grid (section 12), checked at every round's start (R-913).

**What a report says of a decision** (R-944, R-956, R-962, R-984 to R-988, R-990). *What happened:* the chance of
winning before and after each key moment, always shown. *From round 2's checkpoint* (R-990): each decision is told in
R-962's form, read at the time he set for its kind (R-984): the guild's result, the usual result of the same call in
like spots, the best other answer, then either team's faults; he marks them on the team report. They are shown only
once R-947's check (do the faults found explain the gap between a result and the usual one) and the gate (R-956: does
the usual result of a call hold on unseen matches, how far off, which way) have landed. Where like spots do not stand
round the spot the usual result is still given and the gap is not said (R-988). Round 3 measures the like spots'
weights and their limit (R-945).

## 2. Work goes in rounds
A round is one bundle of changes, one checkpoint and one marking. It replaces the loop of a question, a ruling, a
build and a run for each small item.

1. **The round's list.** What the round adds to or corrects in the report, put to Denning once, as one list.
2. **Building, in lanes** (section 3). Every change is checked on the small set of games (82 matches, about 7 minutes)
   with the review key. No lane reads every match.
3. **The checkpoint.** The lanes are merged on the round's branch. One trial on GitHub reads every match; if the gates
   hold (his Classic rows, the known truths, the plays as expected) the round is merged into main and one Train batch
   runs, which also adds the fetched matches once he has given the word (section 6). At most two full passes a round,
   both on GitHub, none in a chat, none between checkpoints.
4. **The reports.** Five games, chosen for variety, are exported from the checkpoint's run.
5. **He marks once, on the report itself:** each moment right, wrong or missing, with his words, and any moment the
   report left out.
6. **His marks are the next round's list.** A Classic mark goes into the review key as now, and stays a test.

If the merged trial fails, each lane's branch is tried alone on the small set to find the change at fault. That is
the cost of bundling, and it is paid only when something breaks.

## 3. Lanes: two or three chats building at once
A lane is defined by the files it may change. The split follows how the engine is already layered: a change to a
measurement file moves what the engine reads from a replay; a change to a report file or to the site moves nothing.

| Lane | What it does | Its files | Moves the reading | Chats at once |
|---|---|---|---|---|
| Reading | What the engine reads from a replay: fixes to a wrong reading, new readings | `moments.py`, `jobs.py`, `execution.py` and the other measurement modules | yes | one |
| Sentences | Turns a reading into the account of one moment and its like spots | `cases.py` | no | one |
| Report | The exporter, the report page, marking on the report | `tools/report/`, `assets/` | no | one |
| Background | Fetching matches, the checkpoint's runs and their reading, documents | workflows, `docs/opus/` | no | as needed |

The rules that make this safe:
- A lane changes only its own files. What it needs from another lane is written on that lane's list in the handoff,
  never built across the line.
- Each lane has its own branch, cut from the round's first commit, and its own part of the handoff.
- The Sentences and Report lanes build on the plays of the last checkpoint, so they never wait on the Reading lane.
  A reading built in one round is usually put into words in the next; a small one may be both in the same round.
- A change to the foundation (who counts in which fight, the numbers record, the zones) moves every kind of play.
  It is the Reading lane's alone, and is named on the round's list.
- Only the Reading lane can move the plays, so the checkpoint's comparison of plays tests that lane alone.

The limit is usage, not the engine: two Fable chats at once spend the allowance twice as fast. His choice (R-900):
Reading on Fable, Sentences on a second Fable chat, Report on Opus.

## 4. Who decides what
- **Claude decides the small items and lists them:** cut-offs and thresholds, wording, technical choices, the order of
  work inside a round. Each is one line under "Decided by Claude this round" in the handoff, shown to him with the
  reports. He overrules any of them by saying so, and what he says is a ruling.
- **Put to him before it is built, on the round's one list:** what the round holds; a new kind of play or a change to
  a definition he has ruled on; anything that cannot be undone (data removed, his marks written over); anything that
  spends much (a full pass outside a checkpoint, another Fable lane).
- **His rulings stand.** The register (`docs/RULINGS.md`) goes on, for his rulings only. A ruling still overrides
  Claude's reasoning.
- **He marks only at a checkpoint, and only on the report.** Nothing he has marked is reworded or read again between
  checkpoints.

## 5. The four remedies, as working rules
1. **Every job names the part of the report it adds to or corrects.** The retired work (the TQs, the blind tests, the
   golden moments page, Discovery on the old models) was built towards pages that were not the product.
2. **The small set for every check; a full pass only at a checkpoint.** Between 27 and 30 November every match was
   read at least nine times, five of them on one day, each after a handful of rulings.
3. **Small items are decided by Claude and listed; questions come once a round.** About 600 rulings were asked for in
   three weeks, most of them on single cut-offs and words.
4. **Marking and the polishing of words wait for the checkpoint.** Of his 61 marked Flag advice cards 45 now ask to
   be marked again, and 34 of his 37 marked Execution rows read differently, because the reading and the words kept
   moving after he marked them. One pass of words a round, after his marks; one readability test a round.

## 6. In the background: new matches
Fetching a match and training on it are two things. Fetching stores its replay and changes no figure; training
counts it. Fetching starts now; training happens at a checkpoint, in the Train batch that runs anyway.

- The list of matches was last brought up to date on 9 November. "Update matches" brings it to today.
- 343 matches listed since 6 September have no stored replay (counted from the list and the replay index). Those
  played since 9 November come on top: perhaps 250, an estimate from the first week of November.
- "Fetch replays" runs on GitHub, up to 500 a run, about 35 minutes; a chat only starts it and checks it. It shares a
  queue with the Train batch and waits its turn. The henchman check follows each fetch.
- No fetched match is counted between checkpoints. His word is given for round 1's checkpoint (R-901, amending R-570).
  What holds this in the engine: a stored replay counts only once a Train batch with "add batch" = yes has taken it in
  (`data/model/counted.json`, `common.taken_in`); until then no run reads it, a trial included.
- The trial of a round reads the matches already counted, so it shows the round's changes alone; the Train batch then
  adds the new matches, so what they move is seen apart.
- More matches make the two full passes of a round longer on GitHub's machines. They cost no chat time, and with
  every check on the small set they slow no building.

## 7. Round 0: setting up (no reading changes)
1. This morning's Train batch read (done: run 46456134219, every job passed, the plays the same on every match).
2. **The faster runs, in one change and one trial** (amending R-872, which tried them one at a time). Two of the
   four parts are built (R-905): every match read on sixteen machines, and the reports on six with a faster execution
   report. A reading kept between runs and the held-out models on ten machines are left out: the first would now save
   2 to 3 minutes and could make a run wrong unseen, the second is no longer what a run waits for. The check is exact:
   every match's plays must be the same as in the run before. Done: the one trial (run 46480866559) took 17 minutes
   against 42 to 55, with the plays the same on every match, and the branch is merged. A Train batch should take
   about 30 minutes against 66 (first seen at round 1's checkpoint).
3. The short `CLAUDE.md` placed (drafted in `docs/opus/`), carrying the rules of sections 2 to 5: every chat after it
   starts cheaper.
4. Fetching started (section 6).
5. Marking on the report page built (Report lane).
6. This plan's edits to the other documents (done with its approval: last section).

## 8. The rounds after it (each round's list is put to him at its start)
Rounds 1 to 7 are done and round 8 is landing (`docs/HANDOFF.md`). Their lists as set out on 30 November and
1 December, and his answers of 30 November in full, are in `docs/archive/plan-rounds-2026-11.md` (moved word for word
on 13 December 2026, R-1146). What still binds from them:

**Family 4 in three parts** (amending R-889, which held everything for one bundle and one rebuild; R-908 moves its
second part). It is three unrelated things: fixes to known wrong readings (round 1, since they show in reports now),
the reading of the game plan (round 4, R-955), and advice on game plans (round 5, when there are matches enough: a
turtle is rare and reads "too few to call" today). Its hall decisions and the rest of "Family 4: what it is to hold"
stand as written.

**The plan from round 10 on (R-1190 to R-1192; his order of 14 December 2026, agreed in the Fable talk on next
steps).** The rounds are an order, not walls: anything that can run in parallel does, and each item lands when it
passes. Round 10 is on main with eleven rows owed, all to round 11 (R-1190; HANDOFF State).

*Round 11, the foundation (four items and the flag records, landed separately).*
1. **The flag set-off:** the second a player leaves the fight to go home for a flag. A player drifting with his team
   is read as already gone, so a single run is told as an early double (R-1199: HC v Team 10:24, Book v Crew 12:18,
   ohno v Fun 2:41, all single runs; Dz v Team 6:08 a double). Built by reading the act as leaving his team for home
   (R-1199), not the pace of a walk; no "main group" asked. Counted on all 82 first; the print's 35 early set-offs are
   candidates, each traced, not cases. Test: his 63 flag rows keep their seconds; the three open checks of R-1199 pass, and
   Men v Crew 11:32 stays as it is. Who can be a second runner (R-1210): a player home from a split, or resed at his base, is one when he
   picks up the next flag sooner than the first runner could have; tests: hdm v 옷옷옷옷 6:38 and 18:21 are double runs
   (https://tolkano.com/match/1790539516660729 at 6:38 and 18:21). With it (R-1193): the last second anybody could still set off for a run (R-1018's
   replacement for the 30 s question).
2. **Two groups:** a team on the enemy's side in two groups, the bigger fight told and the other group missed (Men v
   hold 14:13, https://tolkano.com/match/1793564937212998); with it, who counts as on a split or defending it when he
   arrives late from home or the base res (the rows that failed the most builds, `stopped-builds-count.md`). Built by
   adding the missed group as its own split record, the rows already told left untouched (R-1134's unit). Test: the
   six owed rows (R-1190; Men v NwAy 11:00 is met by the record holding its two groups, not by a split play, R-1209); a player home for his flag while a split is in his base is never a collapse, told as joining
   (R-1202: NwAy v Men 11:48, the owed row s1-21-join; hdm v hook 6:24 and 7:16); NwAy v SKT, 14:56 to
   16:21 on Tolkano (14:48 to 16:13 on our clock, https://tolkano.com/match/1789675588805767 at 14:56): SKT's split of
   three with NwAy's three answering it, beside the five against five (R-1205); no row he marked correct moves; a row it cannot meet goes to him as a GvG question. With
   it (R-1193): when a split left (the seconds from the defenders turning for it until it pulls out; defenders who
   keep chasing a split that has gone).
3. **Doors and ways:** where a team is going, identified only (comparisons are hypotheses), on the halls of R-1196:
   front door against back door for a split and a run on the thirteen halls where it matters; the collapse route (R-1195:
   the other way to catch a split during a collapse, or to add to one, and a split's way back to its main team) on the
   eight halls that have one; the three flag-run choices (Druid's vine seed or front door, Jade's portal or bridge,
   Imperial's short way or long way). A run's door out and back; a split's route to the enemy base (through mid, a
   teleporter). Three builds, with Isle of Solitude's teleporter (R-877) and Isle of Weeping Stone's gate (R-312, R-315).
   Nothing for him to draw (R-1195): halls without a collapse route keep R-385's stand test. Imperial Isle's blank flag
   door is a reader fault (the door is read only from the pick-up, and Imperial's flags spawn outside the base); there
   the run is told as short way or long way, not a door (R-1196).
   The ways it reads are the inputs of round 14's door and flag-path hypotheses (item 13).
4. **NPCs balled:** when a team with a Dervish is taking NPCs, did they ball them (R-995, R-1200; Dervishes only, R-1201), read from one swing
   landing on two or more NPCs. The count is in (`npc-ball-count.md`, notes folder). The build counts swings on two or
   more NPCs in stretches where a knight or footman was being fought, and leaves out archer-only swings and the Lord's
   room (the bodyguard with the Guild Lord), which cannot be balled. A small execution build.
5. **Flag records:** a flag dropped to answer a split (whose drop, how long it lay, whether it was lost); double runs
   and a flag held in hand, identified only (R-1207, R-553): whether either was right is for hypotheses (item 13), no
   card; the flag brought into a fight (R-1085) and the two unread forms of
   keeping eight (the team behind does not run; nobody caps first; R-1095); snares and knockdowns on a runner:
   only where each landed is stored (R-1193). After the set-off mend, which names a double. With them, a carry with no
   put-down recorded, read too long in two ways: first, one the engine closes itself runs on past a capture by the
   carrier's own team (75 of the 510 round 10 added, 48 matches; the team's next capture also bounds it; tests: Book v
   hdm 0:08 ends 1:26, https://tolkano.com/match/1795208410997439, RV v DUM's Mes/A -0:34 ends 2:25,
   https://tolkano.com/match/1794647235243035, hold v Men's Mesmer -0:12 to 7:31 stays,
   https://tolkano.com/match/1794343255461358; count first a flag object on his own spawn inside an open carry, 4 of the 44
   long ones, no rule yet); then one read to the end of the flag's life though he died or a team mate took the flag up
   (R-530's rows, 207 pushes at most in 95 matches). The six flag runs a split's new end moves (Crew v hook 7:41 among
   them) are tests of item 2's "when a split left".

*Round 12, what decides games.* Items 6 and 7 are each put to him before they are built: the list of contents, each
explained in GvG terms, and he says what is in (R-1194).
6. **Fights** (his design, R-1197): every fight, whatever its size, told as one account of how it was won or lost, in
   his ten parts (spikes offensively, spikes defensively, interrupts by the team's need, shutdown defensive, shutdown
   offensive, cleans, reses, monk output, damage output, monk energy), with the terms it was fought on, the dying
   player's own play and all three kinds of kill attempt; each part set against the usual of the top third of players
   by bar, by category of build faced where that matters. The data is pulled first; what a report shows (the major
   items, the fights that move the win chance) is settled with him after. A count of fights on the 82 games first.
   Tests (R-1204): a death answered by a res does not end a fight, so 옷옷옷옷 v cope 0:20 until cope falls back is
   one fight, not two with a twelve-second 8 v 7 between (https://tolkano.com/match/1792002004584965 at 0:20); cope v
   hold 0:28 (https://tolkano.com/match/1792529820170126; cope falls back about 3:04, hold engages the footmen about
   3:34), NwAy v Men 20:48 (https://tolkano.com/match/1789804082744405; NwAy falling back, 8 v 8 until Men's Ritualist
   runs the flag) and Crew v cope 3:41 (https://tolkano.com/match/1792005815733364; not a stay, R-1208) are each told as an 8 v 8.
   Out: the runner's half of positioning. Left for now: R-1197's list.
7. **The final Lord play** (R-1184 to R-1187, R-1180, R-1181). It replaces the last minutes' view. With it: L-1 and
   L-2 (HANDOFF) and the three pit figures measured again (R-873).
8. **The price fit's preparation**, so round 13 is the fit itself: DIRECTION's "for the next fit" lists (the faults,
   the inputs to try, the price's parts by rule), each row's Usual and Faults joining after the fit (R-1171).

*Round 13, the price.*
9. **The price fit and Train batch** (R-1055: one fit), taking in the fetched matches.
10. **Held results stored beside their decisions** (R-1183).
11. **The win-rate coverage map:** where the win chance moves in an average match, by kind of spot; for each, whether
    a play names it, a tested hypothesis speaks to it, execution explains it. Not built before the fit.

*Round 14, what is missing.*
12. **What a build wants** (a split build, an eight on eight build), measured from the line-up, with his corrections;
    with it the decision to split at all, advice on game plans and answering a turtle (Family 4).
13. **Review of the coverage map and new hypotheses,** from the map's largest uncovered rows and from a new commentary
    or blind set of his (the held-out test); the fifteen old figures dropped from the tactics page (R-896) as
    hypotheses; the three blind situations left of the flag proposals (when to send the first runner, no flag sent
    while their boosts land, a held team's flag) in the blind set. With them, hypotheses for doors and flag paths
    (which door or way a run, a split or a collapse takes, and Druid's, Jade's and Imperial's flag-run choices, R-1196,
    R-1198), tested on the held-out set (his word, 14 Dec: "when it comes to hypotheses, we need some for doors and
    flag paths"), and for a flag in hand and double runs: were they the right decision (R-1207). With them, his own review
    of the tested results: the wrong, the not tested and the too few to tell (R-1162's note; his word, 15 Dec: "I will
    review the tested results with the new hypotheses").
14. **The opening on Warrior's Isle and Burning Isle;** Druid's Isle's vine seed and Isle of Meditation's top obelisk.
15. **Five readings that let held results be stored:** T6b (a run sent after a kill that puts the team up), H21-cost
    (the runner's usual run time), H57 ("held in base" on a run), the H6 cut (the monks' energy band on a numbers
    play), H34 ("push in from the stand" as a decision).

*Round 15, the report.* 16. **Report wording.** 17. **The graphs** (flag advantage and death penalty over the win-rate
graph) and the filter for the most impactful decisions.

*Round 16, the close.* 18. Fetch of remaining matches; final training if necessary. 19. Clean-up of GitHub and Claude
files; clean-up of the site. 20. The engine to a private repository, the site to a public one (GitHub's free run
minutes for a private repository checked first).

**Put off, parked, dropped, replaced (R-1192; the sweep's nine, R-1193).** Put off: the fall back (giving ground) and
with it H19; who waits at the res shrine; the openings on Frozen Isle and Isle of Wurms; breaking out of a team held
in its base (looked at again once the fetched matches are trained); footmen as a target; healing on pit NPCs by which
NPC; half-running back on a split. Parked: the query tool (`ask.py`, R-845). Dropped: how a team comes out after a
base res; the morale boost as its own execution event; chains along the flag lead (a hypothesis if he wants it).
A permanent limit: a runner killed before he picks up his flag cannot be read. Replaced: the last minutes' view, by the final Lord play. Maybe left out: the runner's half of
positioning.

## 9. His answers (2026-11-30; R-903, R-904)
Standing: **the plan as a whole**, yes; **Family 4 in three parts** (section 8), yes, amending R-889; **no marking
again of the old pages**: the 45 Flag advice cards and the Execution rows that ask to be marked again are left, and
his earlier marks stay in the review key as tests; **the five games of a round**: Claude proposes them (different
halls, a split build among them, one decided at 28:00) and he swaps any. Done or superseded: the lanes' models (who
builds is `docs/WORKFLOW.md`, "Who does what"; Sentences and Report closed until he opens them, R-1046); round 1's
list; the fetched matches trained at round 1's checkpoint (R-901); one price, the stand-in's (R-904, replaced by
R-981: the win model's fit of record is the price).

## 10. Risks
- A bundle that fails takes longer to take apart than a single change.
- Some of Claude's small decisions will be wrong for one round, until he sees them in a report.
- Five reports a round will not show rare plays; picked moments top them up, as the Game review did.
- New matches move figures he has already seen, cards among them.
- Two Fable lanes at once spend the allowance twice as fast.

## 11. Where the plan's rules stand in the other documents
- `docs/RULINGS.md`: R-897 to R-905; R-908 to R-920 (round 2 reordered and what it holds, the coverage grid and its questions).
- `CLAUDE.md`, "Working rules for the analysis engine": the rounds, the lanes, who decides what, his marks at a
  checkpoint, fetching apart from training. The short `CLAUDE.md` of round 0 carries them over.
- `docs/REDESIGN.md`: "Family 4" and "What waits" stand; "Steps" and "Build plan from here" are history, in
  `docs/archive/redesign-steps.md`.
- `docs/HANDOFF.md`: "Next" by lane, each round's state. `docs/OPUS.md` is Opus's to change.

## 12. The coverage grid (R-913, R-958)
Every part of a report, for each team: what is read of its decisions and of its execution, what is read of the other
team's side of the same play (the mirror: each team's own entry in the team report, R-912), and the unit it costs in.
A part is on the grid whether or not anything reads it: "not read" is an answer, a missing row is not. Checked at
every round's start (below). The rows that cite R-916 came from Fable's review of 2026-11-30 and were given their
rounds by him the same day; R-922 to R-924 widened two rows and added the first-minute errands.

Each row carries R-958's four states, and a row is done when it has all four. **Time:** the time its result is read
at (his for each kind of decision, R-984, "his"; Claude's for a kind he did not name, R-984, "Claude's"; a death's
20 s, R-985; "not set" for the other execution events). **Example:** its worked example approved (R-987). **Usual:**
its usual result printable, which waits on the gate (R-956). **Faults:** its faults joined to the decision
(`cases.py usual`), which waits on R-947's check (do the faults explain the gap). Both still wait on the gate and the
price (R-1161); they join the round after the price is fitted (R-1171).

| Part | Decision | Execution | The other team's side | Costs in | Where it stands | Time | Example | Usual | Faults |
|---|---|---|---|---|---|---|---|---|---|
| Start: builds, line-up, chance | n/a | n/a | n/a | win points | in the report | n/a | n/a | n/a | n/a |
| The opening | read; account (round 1) | deaths only; its first flag as any run | read for each team | win points, flags | in the report | not set | no | no | no |
| The opening: the halls' first-minute errands (R-878): Druid's Isle's vine seed, Isle of Meditation's top obelisk (R-880) | not read | n/a | the same errand | flags, NPCs | round 14, item 14 (R-1191); round 2, step 9, on Opus's 3.8 (R-924); the obelisk's caps 2 to 3 s early (R-970); no vine seed in the win model (R-971) | n/a | no | no | no |
| The opening: the errands of Warrior's Isle and Burning Isle (R-878, R-879); what killing the Burning Isle sentinels is for (R-1143) | not read | n/a | the same errand | flags, NPCs | round 14, item 14 (R-1191): the matches fetched now (R-901), a print when they are in, the build in round 14; none stored since 6 September until then (What waits 6; R-924) | n/a | no | no | no |
| The opening: the errands of Frozen Isle and Isle of Wurms (R-878, R-879) | not read | n/a | the same errand | flags, NPCs | put off (R-1192): not played until February or March 2027 (his word, 12 Dec). **Reminder: a Train batch run in February or March 2027 brings this row back** (What waits 6; R-924) | n/a | n/a | n/a | n/a |
| Flag runs: their run, run again | read; cards | deaths; saving a run (step 1) | the answer is their decision | flag seconds, flags | in the report; read at the end of its exchange (R-986); the set-off mend and the last second anybody could still set off, round 11, item 1 (R-1199, R-1193) | his | yes | waits gate | built; waits R-947 |
| Flag runs: in hand, double run | read; identified, not judged (R-1207) | as above | as above | flags | round 11, item 5, the flag records (R-1191), after the set-off mend; whether it was right is a hypothesis, no card (R-1207, amending R-554) | his (overcap 90 s) | no | no | no |
| Saving a flag run: a snare, a knockdown or a spell at the runner interrupted, by a team mate or by the runner himself (a player's Pin Down among them); snare or Cripple removed, and which condition the removal took; knockdown prevented | n/a | read (step 1) | the snare or knockdown landed: their good play | flag seconds | round 2, built; where each snare or knockdown on a runner landed, stored only, round 11, item 5 (R-1193) | not set | n/a | n/a | n/a |
| The runner pushed: his own defence on the pusher, each time it is ready over the push; his team's help (a team mate on the pusher, a hex or Energy Surge on the pushers: good play; none: a fault); his speed skills | n/a | read (step 3) | the pusher: a snare ready and unused while the runner got away; his time away from his team | flag seconds, deaths | round 2, built; the pusher's snare round 2, step 13a; his time away round 4 | not set | n/a | n/a | n/a |
| Positioning to play defensively: a runner or a monk who could have stood in range and did not | n/a | the monk's half: round 9, item 2 (deaths with no monk in reach); the runner's half not read | n/a | flag seconds, deaths | the monk's half round 9, item 2; the runner's half out (R-1197, R-1192; R-1182): it is a player out of his own casting range of the enemy his defensive skills were needed on (Men v RACK 3:37), a stored fact in `execution.py` when taken up; round 10's between-runs print (his seconds in his monks' casting range) is dropped | n/a | n/a | n/a | n/a |
| The way the flag is run; the route of a run (W7) | n/a (R-879, R-882); the route of a run not read: the door the run leaves its own base by is its first measure, read on three halls (Isle of Jade, Isle of Meditation, Druid's Isle); its comparison (the back door against the front with their push in our base, 85 runs against 268) too few, not run again before item 9 (batch read 8) | route recorded, not judged | n/a | deaths, flag seconds | round 2, step 10; the route of a run, round 10, item 9 (the route field); the halls' ways, round 11, item 3 (R-1195, R-1196, R-1198); their hypotheses, round 14, item 13 | n/a | n/a | n/a | n/a |
| A flag handed on, dropped or left lying; a flag returned; a runner dropping it to answer a split (R-923) | read (notes 17 to 19); the drop to answer a split not read | not read: whose drop, the seconds it lay, the flag lost | who came for it | flag seconds, a flag | round 4 (R-916, R-923); the drop to answer a split, round 11, item 5, the flag records (R-1191), after the set-off mend; round 10's print (every drop: who, where, a split on, the seconds it lay, who lifted it next) | not set | no | no | no |
| A push on a flagger | read; account (round 1) | deaths; the runner pushed (step 3) | the two rows above | flag seconds, deaths | in the report | Claude's (60 s) | no | waits gate | built; waits R-947 |
| Splits and their answer | read; account and trade line (round 1) | deaths; target choice (step 5); escapes (step 4) | the answer and the collapse: read as decisions | NPCs, kills, flags | in the report; two groups, round 11, item 2 (R-1190, R-1191) | his (60 s) | yes | waits gate | built; waits R-947 |
| Split: target choice by attempt, NPCs among them | n/a | read (step 5) | the defenders' targets on it, the same way | NPCs, kills | round 2, built; footmen as a target put off (R-1193) | not set | n/a | n/a | n/a |
| A split or a push: how fast NPCs fell against what its bars usually take (`npcpower`, R-433) | n/a | built and stored (round 8), read by nothing | the defender keeping them up | NPCs | still no, until a play needs it (R-1161) | not set | n/a | n/a | n/a |
| Split: NPC damage taken against the job | n/a | read (step 5) | n/a | deaths, the job | round 2, built | not set | n/a | n/a | n/a |
| Split: NPCs balled for a Dervish (Dervishes only, R-1201) | n/a | not read | n/a | NPCs | round 11, item 4 (R-1191, R-1200, R-1201): round 10's print, read from hits only (the replays hold no NPC positions); a ball is one swing on two or more NPCs, a knight or footman among them | not set | n/a | n/a | n/a |
| Split: escapes (snare or Cripple stoppable; archers' Pin Down) | n/a | read (step 4) | the collapse: its snares landed (good play); a snare ready and unused while he got away | deaths | round 2, built; the collapse's missed snare step 13a; the split's speed and escape skills kept for the escape, round 3 (R-991) | not set | n/a | n/a | n/a |
| Split: when it left (the seconds from the defenders turning for it to its leaving) | n/a | not read | defenders chasing a split that has left: their seconds away from their main fight | deaths, player-seconds | round 11, item 2, with two groups (R-1193) | not set | n/a | n/a | n/a |
| Split: the escape's path (the space of a split); half-running back | n/a | not read | the defenders in reach: their walked seconds to it (R-1093) | deaths, NPCs | the space stored, judged by nothing: round 6, item 2b; half-running back put off (R-1193; R-909, R-924) | n/a | n/a | n/a | n/a |
| Healing NPCs and the team | n/a | one figure a team | their heals on an NPC stopped | NPCs, Lord health | round 2, step 11 (What waits 9); healing on pit NPCs by which NPC put off (R-1193) | not set | n/a | n/a | n/a |
| The main fight while a split is out | read | read at 6 v 6 or fewer (step 2, R-914) | the one row reads both teams | kills | round 2, built; its sentences round 2 | his (60 to 90 s) | yes | waits gate | built; waits R-947 |
| Giving ground: the main team falls back by choice (R-1169, R-1173) | stored as fields, no call: each time a main team goes from the stand or the field onto its own ground and stays 12 s or more, from where, where it stops, how many go, deaths of its own in the 20 s before, who follows, a split out, the base res, its runner | n/a | whether the other team follows | ground, NPCs, flag seconds, deaths | put off, with H19 (R-1192; R-1173: low priority); an engine reading, no sentence (R-1169) | not set | no | no | no |
| Kill attempts: timing, strips, Deep Wound, pressure on monks | n/a | read | the defence's side is the death's | kills, deaths | in the report; round 12, item 6, the fights (R-1197, parts 1 and 2) | not set | n/a | n/a | n/a |
| Kill attempts: the setups of the spike's skills (tier 1), on the target or on the caster himself | n/a | read (round 8; R-1141) | n/a | kills | done (R-1161; R-911, R-915, R-918, R-1141) | not set | n/a | n/a | n/a |
| A play's figures: setups, Spell Breaker, interrupts (tier 3) | n/a | not read | each team's own | energy, kills | round 12, item 6, the fights (R-1197, parts 1 and 3; R-1193); round 2, step 7 (R-911) | n/a | n/a | n/a | n/a |
| A play's figures the engine keeps already (some fifty measures a side, `execution.MEASURES`, worded in `cases.py`) | n/a | read; in no report | each team's own | by measure | the fights' parts, round 12, item 6 (R-1197); their wording round 15, item 16 (R-1191) | n/a | n/a | n/a | n/a |
| Spikes saved: caught of thrown, how soon the prot landed (tactics `X4`, `X5`) | n/a | read on every attempt; told only at a death | their spikes that did not kill | deaths not taken | round 12, item 6, the fights (R-1197, part 2, with the prot by name and Infuse Health; R-1193) | not set | n/a | n/a | n/a |
| Deaths: why, missed prot, heal, interrupt | n/a | read | the attack's good play | deaths | in the report; the dying player's own play, round 12, item 6, the fights (R-1197) | 20 s (R-985) | yes | n/a | read |
| What became of a death: ressed when and by whom, the res stopped, or the seconds dead to the base res | n/a | read (step 13b) | their interrupt on the res | player-seconds dead | round 2, built; the res cast in detail, round 12, item 6, the fights (R-1197, part 7) | not set | n/a | n/a | n/a |
| Energy over a fight: taken, the monks' lowest | in the price: the monks' energy (R-974, R-981) | an excuse at a death only (R-666, 2) | the energy they took | energy | round 12, item 6, the fights (R-1197, part 10; R-1193) | n/a | n/a | n/a | n/a |
| A numbers advantage from kills (no family, R-557) | n/a | read (question 3, R-732) | holding a player down | kills, NPCs, ground | one line in the report; an execution event with its own time: round 6, item 3b, after item 3 (R-957); the terms a fight is fought on, round 12, item 6 (R-1197) | not set | no | n/a | no |
| A team held in its base (R-621; tactics `P20`); breaking out of it | no decision; the break-out not read (N6c's count on his TFS count, the whole living team past its own doors; his cell 9, too few; put off, R-1193; batch read 8) | read (the hold and its first 20 s) | the team holding it in | players, NPCs | one line in the report; an execution event with its own time: round 6, item 3b (R-957); breaking out put off, looked at again once the fetched matches are trained (R-1193) | not set | no | n/a | no |
| The morale boost (taken, or given up) | read (the boost plays) | n/a | the team that denies it or takes its own | morale, kills | one line in the report; its own execution event dropped (R-1192) | his (their boost 30 s) | yes | waits gate | built; waits R-947 |
| Base res in the danger zone; who waits at the shrine | read; who waits not read (N6b's 22 res moments read: mostly deaths of a base fight already on; a waiter in casting range died in 16 of 540; item 14; batch read 8) | at its own second (step 12, R-907) | the team that bases: its kill attempts; whether it comes out together or one at a time (tactics `P2`) | deaths, flags | round 2 (sentences); who waits at the shrine put off, how the basing team comes out dropped (R-1192) | his (leaving before it 30 s) | no | waits gate | built; waits R-947 |
| The Lord push, the play for 28:00 | read | Lord damage, NPC healing one figure | the defence, in the same units | aggressiveness at 28:00 (R-632, R-635); Lord health for a Lord kill | round 2 (sentences, R-917); one Lord play only, the final one (the play for 28:00), with no clock, its start read from its shape and his tell, with the choices inside it (who goes and who stays, coming off the Lord and why, who comes home): round 12, item 7, its contents put to him first (R-1191, R-1194; R-1184, R-1187, R-1180, R-1181; R-1179's push before it withdrawn); everything else on a Lord is the result of the ordinary play its players are in, whose record carries the Lord damage and the kill (R-1185; the print, batch read 7: under no play 3.4% of the Lord seconds, under a play of another name 74%); the build credits the Lord damage to the play whose players hit the Lord and a kill's last seconds to the play that won it (2,183 s under no play, e.g. Fun v hold 11:33 to 11:37), and tests the final play's start on his seconds (HC v Men 22:37 and his eight marked end rows; one earlier than 22:37 goes to him), his rows resting on R-650's Lord lines listed first (Fable, `lord-talk-answers.md`), and "hit the Lord or hit players" in a base fight is no call (R-1186); the question of before 21:00 answered by them; the last minutes' view replaced by the final Lord play (R-1192; R-975, R-977, R-1168) | not set | no | no | no |
| Aggressiveness: enchantments and weapon spells on a team's own Lord (50 each, 300 under Entourage, R-634); Blind or Blurred Vision on the players attacking a Lord (a miss counts 30; R-917) | n/a | in the score; said nowhere | the defence that Blinds a Lord's attackers; the team that leaves it on them | aggressiveness | round 15, item 16, the report wording (R-1191; R-916) | n/a | n/a | n/a | n/a |
| The game plan | rounds 4 and 5; its first piece, what a build wants (an eight on eight build, a split build), measured from what the line-up does, with his confirmation or corrections (his word, 8 December) | n/a | each team's own plan | win points | round 14, item 12, what a build wants with the decision to split, advice on game plans and answering a turtle (R-1191; R-955) | n/a | n/a | n/a | n/a |
| Each team's decisions and execution together | n/a | n/a | n/a | | round 2: the team report (R-912) | n/a | n/a | n/a | n/a |
| Who has the job to kill, on each side of the map | read as a state (round 4): the ratios of R-457 with a weapon carrier out (R-1064); round 5, item 11: the kill to make as the measured kills a minute on the fight's terms (bodies and attackers, R-1086; halves, R-1074, R-1088; the monks' energy; why the numbers are what they are), with R-1083's names as its label | why no kill came: attempts, attackers hindered, interrupts on their monks (round 4) | the same record reads both teams | kills | round 4, stored; round 5, item 11 (`brief-r5-11.md`); its groups rebuilt in item 9 | not set | no | no | no |
| Nothing done where a choice was open (the job to kill and no attempt; capped and nobody sent where nobody could run or there was no lead: with a lead and a player free it is a stay, and the team behind with a flag at home and a free player is keeping eight, the row below, R-1095) | read as moments (round 4) | n/a | the other team's same moments | flags, kills | round 4, stored; split by the lead in round 5, item 12 | not set | no | no | no |
| Chains along the flag lead | n/a | n/a | n/a | flags, a boost | dropped as a reading, a hypothesis if he wants it (R-1193) | n/a | no | no | no |
| What a decision did to the numbers in each fight: a flag run, run again, a double run, a split, the answer to a split (R-1082, R-1084) | not read; round 5, item 12: for each decision, the bodies, attackers and ratio in each fight over its own window, what teams usually kill on those terms, what it bought elsewhere | where the terms gave a kill to make and none came: why no kill came (round 4's record) | the same decision on the other side of each fight | kills, deaths, flag advantage, NPCs | round 5, item 12 (`brief-r5-12.md`); waits on items 9 and 11 | the decision's own window | no | no | no |
| Keeping eight: the flag given up for the fight (R-1095, R-1087), in three forms: the team ahead stays (eight against seven); the team behind does not run; nobody caps first (zugzwang needs both flags ready to cap) | not read; round 6, item 5's design; the flag state each second stored in item 4; counted first for the stay (`brief-r5-counts.md`, C1b) | kills made against the usual on those terms; their monks' energy at its start and end | the team that runs seven on eight, or gives up the boost | flag advantage, kills, a boost | round 5, item 12; the two unread forms (the team behind does not run; nobody caps first), round 11, item 5 (R-1095, R-1191) | its own length | no | no | no |
| The flag brought into a fight: carried in on a weapon character, handed off, or dropped (R-1085; R-1086, his working view) | not read; round 5, item 12: three branches, each a trade, none a fault | no fault for the kill not made while he carries (R-1085) | the kill to make it gives or takes from the other side | kills, flag advantage, a flag | round 11, item 5, the flag records (R-1085, R-1191) | to the cap, the hand-off or the drop | no | no | no |
| His held results stored as facts beside their decisions (R-1183): no wording, no verdict, no win chance, read by nothing until he says the kind is ready (R-496) | stored as sizes only: round 10 for five whose spot the record already tells (H9 and H32 beside "push on their runner", H30 beside "flag run", H56 beside "answer to a split", T10 beside "split" as a cost); six need a new reading first: T6b (the kill that made the edge, linked to the run), H21-cost (the runner's usual run time), H57 ("held at its base" on a run), H6 cut (a numbers-edge decision, or the monk band on the numbers play), H34 (a "push in from the stand" decision), H19 (the fall back, round 10's item 6) | n/a | each result's other side as filed (RESULTS) | as each result: flags, deaths, kills, NPCs | round 13, item 10 (R-1183, R-1191); the five readings T6b, H21-cost, H57, H6 cut and H34, round 14, item 15; H19 put off with the fall back (R-1192) | n/a | n/a | n/a | n/a |

Its count at a checkpoint is the ledger, in win points (R-958): a first one at round 2's checkpoint, counted from the
run (the movement of the chance of winning inside one moment's window, inside more than one, inside none); round 3
makes it add up (R-948).

**How the grid is checked** (R-919, amending R-913's one question, which he found too vague; R-958 replaces its
question (2)). At a round's start, four questions, each with its material in the chat: (1) the moments he added on
the last round's reports as left out, each with the row it falls under or "no row": a new row, or a one-off? (2) the
ledger's largest "not explained" items, each with its link and time: what happened there? (3) one play of the kind
the round works on, told as the report tells it for each team: what did a player on either side do well or badly
that is not in it? (4) the rows marked "not for now" or "waits": for each, a round, or still no. And at each
checkpoint a count printed with the run's report: the seconds each team spends in each kind of play and in none (a
stand-off, a stretch nothing was called in: seconds no part of a report speaks of), and how many plays of each kind
carry an execution entry other than a death.

**The check of earlier rulings** (R-1128, standing: part of every round's start, beside the four questions; the
practice is Fable Analysis 42's read 1, section 5). At each round's start Fable checks whether any earlier ruling is
holding the work back: (1) it lists the rulings the round's readings rest on, by number; (2) it sets each against what
he has said since (his latest marks and guide), and where a ruling names a play, against a print of who stands where
at that play; (3) a ruling goes to him as a or b, before anything is built on it, when a later mark of his reads the
same shape the other way, when a build that follows it has failed his rows twice, or when the print shows the play was
not as the ruling's question described it, each with the play, its replay link and time, what changes in a report,
and a recommendation; (4) every question that describes positions is checked against a print before it reaches him.
A ruling stands until he answers, and an answer is not re-asked in the same round unless the question itself was
wrong. A builder's row that fails because an earlier ruling and a later one disagree is not mended: it comes back
named, for an a or b.
