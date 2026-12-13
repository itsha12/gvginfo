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
| Flags: a flag in hand, a double run from the sender's side | yes | no: held, too few cases (R-554) |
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
**Round 1: splits, the opening and pushes into the report** (done: its checkpoint is Train batch run 46674645824; his
marks on its five reports are still to come, R-938, and go into round 3's list).

**Round 2: execution on the split and on flag runs, the team report, the price** (R-908 to R-912, R-914 to R-918,
R-921 to R-924, R-952, R-981 to R-991). The specification is `docs/opus/execution-round2-draft.md` (Phase A; the
lists approved as six groups, R-921); the order of Phase B is its section 6.
- **Reading, done** (on `round2-reading`; notes 44 round 2): step 0, the checks of the data; 1, saving a flag run;
  2, the main fight of 6 v 6 or fewer while a split is out (R-914); 3, the runner pushed and his speed skills; 4,
  escapes from a collapse; 5, target choice on the split and NPC damage against the job; 12, the base res at each
  match's own second (R-907); 13b, what became of each death. With them: instant skills' uses read (a check); the
  second runner who stops short of his spawn (R-960, which mends the two RACK Classic rows); the five matches whose
  clock cannot be trusted left out (R-989).
- **Reading, to do, in this order, then the checkpoint (R-991):** R-947's check (do the faults found explain the gap between a team's result and
  the usual one, by kind of moment; which faults carry most; the largest moments with no fault found, for the
  checkpoint), reading `cases.py usual` from `round2-sentences`; 13a, a snare ready and unused; 7, a play's figures
  (tier 3); 8, the setups of a failed spike (tier 1); 9 with 10, the vine seed and the obelisk (on Opus's 3.8, once
  Fable has checked it) and the way the flag is run; 6, NPCs balled; 11, healing NPCs. The rest of 13 (the split's
  speed and escape skills kept for its escape, how fast NPCs fell, when a split left and the chase) is round 3's
  (R-991, under R-916). With them: a cap with no player given a team (R-969); the obelisk's caps read
  2 to 3 s early (R-970); no vine seed in the win model (R-971); the records Sentences reads: the result at the exact
  second a flag exchange ends (R-986), the base res play's record at 30 s, a death's chance 20 s on (R-985), the
  opening's two rewordings.
- **Sentences, done** (on `round2-sentences`; notes 22): Time X and Time Y read on the wide set's series, then his
  own time for each kind (R-984) and 20 s for a death (R-985); the eight worked examples, approved (R-987); every
  decision's sentence in R-962's form at his times (`cases.py usual`); a flag exchange ends when the last runner is
  in or stopped (R-986); like spots with the chance weighted more (R-988).
- **Sentences, to do:** the win model's price the default in the words; the accounts' similar-spots line in R-962's
  form; the gate (R-956) on the usual results; each round 2 reading in words, by team and by play; the measures of
  each play as the team report's figures; then, movable to round 3 (R-916): the Lord push with aggressiveness (R-917;
  first whether the Lord record's misses through Blind include Blurred Vision, R-707) and spikes saved, each team.
- **Report:** the team report (R-912, on `round2-team-report`) made shorter by his 13 points (R-982); its decisions
  in R-962's form with a marking box each, shown at R-990's condition.
- **Opus:** 3.8's specification (the first-minute errands of Druid's Isle and Isle of Meditation, R-924), checked by
  Fable before step 9; the Train batch keeps the price's series and runs the reports on it, and its digest gains a
  hash of the per-play execution measures; the script of the checkpoint's count and first ledger (R-958).
- **The price, done** (R-946, closed by R-981): the wide set, mirrored; its fit of record is the checkpoint's Train
  batch (R-983).
- **Checkpoint:** the lanes merged; one trial; the merge into main; one Train batch, the price's fit of record, the
  five matches of R-989 out; five team reports for him to mark, the decisions among them (R-990); the grid's count
  and a first ledger (R-958); a few of the largest moments with no fault found (R-947); Time X and Time Y checked on
  the fit of record, put to him only if they move; the readability test. After it: the last minutes' view (R-975,
  R-977).

**Round 3: what is left of his model of the match report** (R-955, less what round 2 did): like spots' measured
weights and limit (R-945; R-988 gives a usual result where like spots do not stand round a spot, so the limit decides
where "no like spots" is said); the ledger in full (R-948); the cards and the advice list written once, from those
(R-959); the split spots read again (R-953); the numbers moments, a team held in its base and the boost as execution
events with their own time (R-957; only a death's is set, R-985); the round 2 readings not done by its checkpoint
(R-916): the rest of step 13 (R-991); his marks on round 1's and round 2's reports into the review key, cards and rows written once.

**Round 4: the reading of the game plan, and the decision to split at all** (R-955). Which plan each team is on
(fight at main, the split game, a turtle, the play for 28:00) and when it changes, built on the small set after
counting that set's games of each plan on each hall. Listed with it before, and not placed by him since (Claude's
reading: they go with it unless the model needs one sooner): the pusher's time away from his team, a flag dropped,
left lying or returned, the team that bases coming out together or one at a time; positioning to play defensively
and a runner dropping the flag to answer a split (R-923).

**Round 5: the game plan in the report.** Advice on a plan only where the matches allow it.

After the report holds every part: the query tool (`ask.py`) is rewired to the engine (R-845).

**Family 4 in three parts** (amending R-889, which held everything for one bundle and one rebuild; R-908 moves its
second part). It is three unrelated things: fixes to known wrong readings (round 1, since they show in reports now),
the reading of the game plan (round 4, R-955), and advice on game plans (round 5, when there are matches enough: a
turtle is rare and reads "too few to call" today). Its hall decisions and the rest of "Family 4: what it is to hold"
stand as written.

## 9. His answers (2026-11-30; R-903, R-904)
1. **The plan as a whole:** yes.
2. **Family 4 in three parts** (section 8): yes. Amends R-889.
3. **No marking again of the old pages:** yes. The 45 Flag advice cards and the Execution rows that ask to be marked
   again are left; the same moments come to him in round 1's reports. His earlier marks stay in the review key as tests.
4. **The lanes' chats:** Reading on Fable, Sentences on a second Fable chat, Report on Opus (R-900).
5. **Round 1's list** (section 8): as written.
6. **The five games of a round:** Claude proposes them (different halls, a split build among them, one decided at
   28:00) and he swaps any.
7. **The fetched matches are trained at round 1's checkpoint:** yes (R-901).
8. **One price now, the other saved for a big batch** (R-904, amending R-894). As Claude reads it: the cards and
   reports go on with the stand-in's prices alone (the small model of a position: strength gap, flag lead, death
   penalty, morale boost, pit NPCs lost, Lord health, aggressiveness lead); the win model's pricing stays in the code,
   is no longer run or reported at every Train batch, and is run again on the first big batch of new matches, the two
   set side by side then. His concern stands as a check: the stand-in knows nothing of who is where, so a split that
   ties up defenders, or a turtle, may move it little until an NPC or a player dies. Round 1's Sentences lane says,
   for the split and push moments it writes, how far the stand-in moved on them. **Confirmed by him (12:23): the
   stand-in is the price used now.** Amended on 2026-12-01 (R-946): the price is reviewed in round 2 with the win
   model as the candidate; the stand-in stays until the checks are shown to him.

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
- `docs/REDESIGN.md`: "Steps" and "Build plan from here" are history; "Family 4" and "What waits" stand.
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
(`cases.py usual`), which waits on R-947's check (do the faults explain the gap).

| Part | Decision | Execution | The other team's side | Costs in | Where it stands | Time | Example | Usual | Faults |
|---|---|---|---|---|---|---|---|---|---|
| Start: builds, line-up, chance | n/a | n/a | n/a | win points | in the report | n/a | n/a | n/a | n/a |
| The opening | read; account (round 1) | deaths only; its first flag as any run | read for each team | win points, flags | in the report | not set | no | no | no |
| The opening: the halls' first-minute errands (R-878): Druid's Isle's vine seed, Isle of Meditation's top obelisk (R-880) | not read | n/a | the same errand | flags, NPCs | round 2, step 9, on Opus's 3.8 (R-924); the obelisk's caps 2 to 3 s early (R-970); no vine seed in the win model (R-971) | n/a | no | no | no |
| The opening: the errands of Warrior's Isle and Burning Isle (R-878, R-879) | not read | n/a | the same errand | flags, NPCs | their matches can be pulled now (his word, 12 Dec): none stored since 6 September (What waits 6; R-924) |
| The opening: the errands of Frozen Isle and Isle of Wurms (R-878, R-879) | not read | n/a | the same errand | flags, NPCs | put off: not played until February or March 2027 (his word, 12 Dec). **Reminder: a Train batch run in February or March 2027 brings this row back** (What waits 6; R-924) | n/a | n/a | n/a | n/a |
| Flag runs: their run, run again | read; cards | deaths; saving a run (step 1) | the answer is their decision | flag seconds, flags | in the report; read at the end of its exchange (R-986) | his | yes | waits gate | built; waits R-947 |
| Flag runs: in hand, double run | read; held (R-554) | as above | as above | flags | What waits 1 (asked 2026-11-30 and given no round, R-924) | his (overcap 90 s) | no | no | no |
| Saving a flag run: a snare, a knockdown or a spell at the runner interrupted, by a team mate or by the runner himself (a player's Pin Down among them); snare or Cripple removed, and which condition the removal took; knockdown prevented | n/a | read (step 1) | the snare or knockdown landed: their good play | flag seconds | round 2, built | not set | n/a | n/a | n/a |
| The runner pushed: his own defence on the pusher, each time it is ready over the push; his team's help (a team mate on the pusher, a hex or Energy Surge on the pushers: good play; none: a fault); his speed skills | n/a | read (step 3) | the pusher: a snare ready and unused while the runner got away; his time away from his team | flag seconds, deaths | round 2, built; the pusher's snare round 2, step 13a; his time away round 4 | not set | n/a | n/a | n/a |
| Positioning to play defensively: a runner or a monk who could have stood in range and did not | n/a | not read | n/a | flag seconds, deaths | round 4 (R-923: needs a reading of where he could have been) | n/a | n/a | n/a | n/a |
| The way the flag is run | n/a (R-879, R-882) | route recorded, not judged | n/a | deaths, flag seconds | round 2, step 10 | n/a | n/a | n/a | n/a |
| A flag handed on, dropped or left lying; a flag returned; a runner dropping it to answer a split (R-923) | read (notes 17 to 19); the drop to answer a split not read | not read: whose drop, the seconds it lay, the flag lost | who came for it | flag seconds, a flag | round 4 (R-916, R-923) | not set | no | no | no |
| A push on a flagger | read; account (round 1) | deaths; the runner pushed (step 3) | the two rows above | flag seconds, deaths | in the report | Claude's (60 s) | no | waits gate | built; waits R-947 |
| Splits and their answer | read; account and trade line (round 1) | deaths; target choice (step 5); escapes (step 4) | the answer and the collapse: read as decisions | NPCs, kills, flags | in the report | his (60 s) | yes | waits gate | built; waits R-947 |
| Split: target choice by attempt, NPCs among them | n/a | read (step 5) | the defenders' targets on it, the same way | NPCs, kills | round 2, built | not set | n/a | n/a | n/a |
| A split or a push: how fast NPCs fell against what its bars usually take (`npcpower`, R-433) | n/a | not read | the defender keeping them up | NPCs | round 3 (R-991) | not set | n/a | n/a | n/a |
| Split: NPC damage taken against the job | n/a | read (step 5) | n/a | deaths, the job | round 2, built | not set | n/a | n/a | n/a |
| Split: NPCs balled for a Dervish or warrior | n/a | not read | n/a | NPCs | round 2, step 6 | not set | n/a | n/a | n/a |
| Split: escapes (snare or Cripple stoppable; archers' Pin Down) | n/a | read (step 4) | the collapse: its snares landed (good play); a snare ready and unused while he got away | deaths | round 2, built; the collapse's missed snare step 13a; the split's speed and escape skills kept for the escape, round 3 (R-991) | not set | n/a | n/a | n/a |
| Split: when it left (the seconds from the defenders turning for it to its leaving) | n/a | not read | defenders chasing a split that has left: their seconds away from their main fight | deaths, player-seconds | round 3 (R-991) | not set | n/a | n/a | n/a |
| Split: the escape's path (the space of a split); half-running back | n/a | not read | the defenders in reach: their walked seconds to it (R-1093) | deaths, NPCs | the space stored, judged by nothing: round 6, item 2b; half-running back waits on it (R-909, R-924) | n/a | n/a | n/a | n/a |
| Healing NPCs and the team | n/a | one figure a team | their heals on an NPC stopped | NPCs, Lord health | round 2, step 11 (What waits 9) | not set | n/a | n/a | n/a |
| The main fight while a split is out | read | read at 6 v 6 or fewer (step 2, R-914) | the one row reads both teams | kills | round 2, built; its sentences round 2 | his (60 to 90 s) | yes | waits gate | built; waits R-947 |
| Kill attempts: timing, strips, Deep Wound, pressure on monks | n/a | read | the defence's side is the death's | kills, deaths | in the report | not set | n/a | n/a | n/a |
| Kill attempts: the setups of the spike's skills (tier 1), on the target or on the caster himself | n/a | not read | n/a | kills | round 2, step 8 (R-911, R-915, R-918) | not set | n/a | n/a | n/a |
| A play's figures: setups, Spell Breaker, interrupts (tier 3) | n/a | not read | each team's own | energy, kills | round 2, step 7 (R-911) | n/a | n/a | n/a | n/a |
| A play's figures the engine keeps already (some fifty measures a side, `execution.MEASURES`, worded in `cases.py`) | n/a | read; in no report | each team's own | by measure | round 2 (R-916: Sentences, Report) | n/a | n/a | n/a | n/a |
| Spikes saved: caught of thrown, how soon the prot landed (tactics `X4`, `X5`) | n/a | read on every attempt; told only at a death | their spikes that did not kill | deaths not taken | round 2, Sentences, movable to round 3 (R-916) | not set | n/a | n/a | n/a |
| Deaths: why, missed prot, heal, interrupt | n/a | read | the attack's good play | deaths | in the report | 20 s (R-985) | yes | n/a | read |
| What became of a death: ressed when and by whom, the res stopped, or the seconds dead to the base res | n/a | read (step 13b) | their interrupt on the res | player-seconds dead | round 2, built | not set | n/a | n/a | n/a |
| Energy over a fight: taken, the monks' lowest | in the price: the monks' energy (R-974, R-981) | an excuse at a death only (R-666, 2) | the energy they took | energy | figures in round 2 (among the measures) | n/a | n/a | n/a | n/a |
| A numbers advantage from kills (no family, R-557) | n/a | read (question 3, R-732) | holding a player down | kills, NPCs, ground | one line in the report; an execution event with its own time: round 6, item 3b, after item 3 (R-957) | not set | no | n/a | no |
| A team held in its base (R-621; tactics `P20`) | no decision | read (the hold and its first 20 s) | the team holding it in | players, NPCs | one line in the report; an execution event with its own time: round 6, item 3b (R-957) | not set | no | n/a | no |
| The morale boost (taken, or given up) | read (the boost plays) | n/a | the team that denies it or takes its own | morale, kills | one line in the report; an execution event with its own time, round 3 (R-957) | his (their boost 30 s) | yes | waits gate | built; waits R-947 |
| Base res in the danger zone | read | at its own second (step 12, R-907) | the team that bases: its kill attempts; whether it comes out together or one at a time (tactics `P2`) | deaths, flags | round 2 (sentences); how the basing team comes out, round 4 (R-916) | his (leaving before it 30 s) | no | waits gate | built; waits R-947 |
| The Lord push, the play for 28:00 | read | Lord damage, NPC healing one figure | the defence, in the same units | aggressiveness at 28:00 (R-632, R-635); Lord health for a Lord kill | round 2 (sentences, R-917); the last minutes' view after the fit of record (R-975, R-977) | not set | no | no | no |
| Aggressiveness: enchantments and weapon spells on a team's own Lord (50 each, 300 under Entourage, R-634); Blind or Blurred Vision on the players attacking a Lord (a miss counts 30; R-917) | n/a | in the score; said nowhere | the defence that Blinds a Lord's attackers; the team that leaves it on them | aggressiveness | round 2, Sentences, movable to round 3 (R-916) | n/a | n/a | n/a | n/a |
| The game plan | rounds 4 and 5; its first piece, what a build wants (an eight on eight build, a split build), measured from what the line-up does, with his confirmation or corrections (his word, 8 December) | n/a | each team's own plan | win points | rounds 4 and 5 (R-955); what a build wants after round 6, item 5 | n/a | n/a | n/a | n/a |
| Each team's decisions and execution together | n/a | n/a | n/a | | round 2: the team report (R-912) | n/a | n/a | n/a | n/a |
| Who has the job to kill, on each side of the map | read as a state (round 4): the ratios of R-457 with a weapon carrier out (R-1064); round 5, item 11: the kill to make as the measured kills a minute on the fight's terms (bodies and attackers, R-1086; halves, R-1074, R-1088; the monks' energy; why the numbers are what they are), with R-1083's names as its label | why no kill came: attempts, attackers hindered, interrupts on their monks (round 4) | the same record reads both teams | kills | round 4, stored; round 5, item 11 (`brief-r5-11.md`); its groups rebuilt in item 9 | not set | no | no | no |
| Nothing done where a choice was open (the job to kill and no attempt; capped and nobody sent where nobody could run or there was no lead: with a lead and a player free it is a stay, and the team behind with a flag at home and a free player is keeping eight, the row below, R-1095) | read as moments (round 4) | n/a | the other team's same moments | flags, kills | round 4, stored; split by the lead in round 5, item 12 | not set | no | no | no |
| Chains along the flag lead | n/a | n/a | n/a | flags, a boost | round 4 on his yes | n/a | no | no | no |
| What a decision did to the numbers in each fight: a flag run, run again, a double run, a split, the answer to a split (R-1082, R-1084) | not read; round 5, item 12: for each decision, the bodies, attackers and ratio in each fight over its own window, what teams usually kill on those terms, what it bought elsewhere | where the terms gave a kill to make and none came: why no kill came (round 4's record) | the same decision on the other side of each fight | kills, deaths, flag advantage, NPCs | round 5, item 12 (`brief-r5-12.md`); waits on items 9 and 11 | the decision's own window | no | no | no |
| Keeping eight: the flag given up for the fight (R-1095, R-1087), in three forms: the team ahead stays (eight against seven); the team behind does not run; nobody caps first (zugzwang needs both flags ready to cap) | not read; round 6, item 5's design; the flag state each second stored in item 4; counted first for the stay (`brief-r5-counts.md`, C1b) | kills made against the usual on those terms; their monks' energy at its start and end | the team that runs seven on eight, or gives up the boost | flag advantage, kills, a boost | round 5, item 12 | its own length | no | no | no |
| The flag brought into a fight: carried in on a weapon character, handed off, or dropped (R-1085; R-1086, his working view) | not read; round 5, item 12: three branches, each a trade, none a fault | no fault for the kill not made while he carries (R-1085) | the kill to make it gives or takes from the other side | kills, flag advantage, a flag | round 5, item 12 | to the cap, the hand-off or the drop | no | no | no |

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
