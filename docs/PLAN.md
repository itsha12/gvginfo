# GvG Info: the plan from here

**Approved by Denning on 2026-11-30 (R-897 to R-905; round 2 reordered and the coverage grid, R-908 to R-920).** This is the plan: it takes the place of "Steps" and "Build
plan from here" in `docs/REDESIGN.md`, whose "Family 4" and "What waits" stand. It was drawn up after a review of the
whole project with him, from the handoff, the run reports, the learning report of the rebuild and the commit history.
Replaced in place as rounds finish: the state of each round is in `docs/HANDOFF.md`, never here.

## 1. The output is the match report
The match report is what GvG Info is for. Everything else (the families, the tests on unseen matches, the cards, the
review pages, the model page) is machinery, and it matters only where it makes a report better or more correct.

**The test of any job:** which part of a report does it add to or correct? A job with no answer is not built; if it
may matter later it goes under "What waits" (`docs/REDESIGN.md`).

Where the report stands today (521 counted matches, the rebuild of 2026-11-30):

| Part of a report | The engine reads it | In the report |
|---|---|---|
| Teams, builds, hall, line-up, the chance of winning from the start | yes | yes |
| Deaths: why, with the missed prot, heal or interrupt | yes | yes |
| Flags: the answer to their run, running again | yes | yes |
| Flags: a flag in hand, a double run from the sender's side | yes | no: held, too few cases (R-554) |
| The opening | yes | one line only, no account |
| Splits and the answer to them; the main fight while a split is out | yes | one line under "Other moments" |
| A push on a flagger; a team held in its base | yes | one line under "Other moments" |
| The base res in the danger zone (its sentence is written) | yes | one line under "Other moments" |
| The Lord push and the play for 28:00 | yes | one line under "Other moments" |
| The game plan: fight at main, split game, turtle, play for 28:00 | no (family 4) | no |

So most of what the report lacks is already read by the engine and has not been put into words. That is the
shortest road to a fuller report, and it comes before any new reading.

The table shows what is read of each part's decisions. Execution, for each team and each part, is in the coverage
grid (section 12), checked at every round's start (R-913).

**What a report says of a decision** (R-944, R-956; replaced on 2026-12-01). *What happened:* the chance of winning
before and after each key moment, always shown. *From round 3:* the team's result at that kind's measured time set
against the usual result of the same call in like spots, then either team's faults; the usual result is printed
only where the gate holds for that kind (does the usual result of a call hold on unseen matches: how far off, which
way) and like spots lie within the limit (R-945). Until round 3 a report says what the team did and what it cost.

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

## 8. The rounds after it (proposed; each round's list is put to him at its start)
**Round 1: splits, the opening and pushes into the report** (the three he named on 2026-11-29).
- Sentences: the account of a split and its answer, of the opening, and of a push on a flagger, each with the chance
  of winning before and after.
- Report: those parts on the page; his marking boxes.
- Reading: the known faults that were held for family 4: the flag tally that counts a following runner twice, the
  four faults in a death's lines, a missed heal judged at later starts too; and what followed each play recorded
  every 30 s, so that the times a card is read at (R-890) can be chosen from a record instead of argued.
- Checkpoint: trial, merge, Train batch (with the fetched matches, at his word), five reports for him to mark.

**Round 2: execution on the split and on flag runs, and the team report** (R-908 to R-912, R-914 to R-918, R-921 to R-924).
- Phase A (Opus): the specification and the lists, `docs/opus/execution-round2-draft.md` (checked and
  corrected by Fable, 2026-11-30). The lists are approved as six groups with his changes (R-921); the grid's question
  (3) gave his account of one flag run, worked into the specification (R-922), and question (4) took up the
  first-minute errands of Druid's Isle and Isle of Meditation (R-924), which Opus specifies next (3.8).
- Reading, from round 1's trial (not waiting for his marks), on the branch `round2-reading` cut from round 1's merge,
  in the order of the specification's section 6: saving the flag run; the execution row of a main fight of 6 v 6 or
  fewer while a split is out (R-914); the runner's defence when pushed and his speed skills; escapes from a split;
  target choice by attempt and NPC damage against the job; NPCs balled for a Dervish or warrior; the figures of a
  play (tier 3) and the setups of a failed spike (tier 1); the way the flag was run; healing NPCs (What waits 9);
  the base res offset (R-907). Its first step is each new record's shape, so the other lanes do not wait for it.
  Built last, and moved to round 3 if not done by the checkpoint (R-916): the pusher's and the collapse's snare
  ready and unused; the split's speed and escape skills kept for its escape; what became of each death; how fast
  NPCs fell against what those bars usually take; when a split left and defenders chasing it once it has.
- Sentences: each reading in words, by team and by play; the Lord push and the play for 28:00 (with the
  aggressiveness a team gave away on its own Lord, and Blind or Blurred Vision on a Lord's attackers, R-917), the
  base res, and the main fight while a split is out; from records the engine keeps already (R-916): the measures of
  each play as the team report's figures, and spikes saved, each team.
- Report: the team report (R-912) for the whole game, each team apart, with his marking on it. The form of a
  decision and the overall layout stay as they are now; the content may change (R-954): Execution and Figures in
  full; a decision says what the team did and the chance before and after, with the time read at printed, no new
  words of right or wrong, room left for round 3's result, usual result and time; decision lines not for marking.
- Three checks added on 2026-12-01 (R-952), each reading stored data and moving no play: Time X, the measured time
  each kind of decision takes to show on the chance of winning, first (R-943; Sentences, `cases.py times`); the
  checks of the price (calibration by stage and strength gap, lag, missing inputs: R-946; Reading); whether the
  faults found explain the gap between a result and the usual one for each kind of moment (R-947; Reading). The
  worked examples, one for each kind of moment, are proposed to him now (R-950; Sentences).
- Checkpoint: trial, merge, Train batch, five team reports for him to mark; with them the three checks' figures
  and a few of the largest moments with no fault found (R-947).

**Round 3: his model of the match report, alone** (R-955), put to him once the worked examples are approved
(R-950), in this order: the price decided at round 2's checkpoint (R-946); Time X and Time Y read again on it
(R-943); like spots' measured weights and distance limit (R-945); the gate (R-956); the join of a decision with its
faults (R-944); the ledger (R-948); the cards and the advice list written once, from those (R-959); the split spots
read again (R-953). Folded in (R-957): Discovery (the weights and R-947's check), the held flag cards' line (the
limit), death penalty (the price checks), and the numbers moments, a team held in its base and the boost as
execution events with a Time Y.

**Round 4: the reading of the game plan, and the decision to split at all** (R-955). Which plan each team is on
(fight at main, the split game, a turtle, the play for 28:00) and when it changes, built on the small set after
counting that set's games of each plan on each hall. Listed with it before, and not placed by him since (Claude's
reading: they go with it unless the model needs one sooner): the pusher's time away from his team, a flag dropped,
left lying or returned, the team that bases coming out together or one at a time, what round 2 did not finish of
its last items (R-916); positioning to play defensively and a runner dropping the flag to answer a split (R-923).

**Round 5: the game plan in the report.** Advice on a plan only where the matches allow it.

After the report holds every part: the query tool (`ask.py`) is rewired to the engine (R-845).

**Family 4 in three parts** (amending R-889, which held everything for one bundle and one rebuild; R-908 moves its
second part). It is three unrelated things: fixes to known wrong readings (round 1, since they show in reports now),
the reading of the game plan (round 3), and advice on game plans (when there are matches enough: a turtle is rare
and reads "too few to call" today). Its hall decisions and the rest of "Family 4: what it is to hold" stand as written.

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

## 12. The coverage grid (R-913)
Every part of a report, for each team: what is read of its decisions and of its execution, what is read of the other
team's side of the same play (the mirror: each team's own entry in the team report, R-912), and the unit it costs in.
A part is on the grid whether or not anything reads it: "not read" is an answer, a missing row is not. Checked at
every round's start (below). The rows that cite R-916 came from Fable's review of 2026-11-30 and were given their
rounds by him the same day. Round 2's questions (3) and (4) were answered on 2026-11-30, 21:46 (R-922 to R-924): his
account of one flag run widened two rows and added two for round 3, and the first-minute errands were taken up for
the two halls with matches stored.

| Part | Decision | Execution | The other team's side | Costs in | Where it stands |
|---|---|---|---|---|---|
| Start: builds, line-up, chance | n/a | n/a | n/a | win points | in the report |
| The opening | read; account (round 1) | deaths only; its first flag as any run | read for each team | win points, flags | round 1 |
| The opening: the halls' first-minute errands (R-878): Druid's Isle's vine seed, Isle of Meditation's top obelisk (R-880) | not read | n/a | the same errand | flags, NPCs | round 2 (R-924; specified by Opus as 3.8, checked before it is built) |
| The opening: the errands of Warrior's Isle, Frozen Isle, Isle of Wurms and Burning Isle (R-878, R-879) | not read | n/a | the same errand | flags, NPCs | waits for each hall's matches: none stored since 6 September (What waits 6; R-924) |
| Flag runs: their run, run again | read; cards | deaths only | the answer is their decision | flag seconds, flags | in the report |
| Flag runs: in hand, double run | read; held (R-554) | as above | as above | flags | What waits 1 (asked 2026-11-30 and given no round, R-924) |
| Saving a flag run: a snare, a knockdown or a spell at the runner interrupted, by a team mate or by the runner himself (a player's Pin Down among them); snare or Cripple removed, and which condition the removal took; knockdown prevented | n/a | not read | the snare or knockdown landed: their good play | flag seconds | round 2 (R-910, R-922) |
| The runner pushed: his own defence on the pusher, each time it is ready over the push; his team's help (a team mate on the pusher, a hex or Energy Surge on the pushers: good play; none: a fault); his speed skills | n/a | not read | the pusher: a snare ready and unused while the runner got away; his time away from his team | flag seconds, deaths | round 2 (R-910, R-922); the pusher's snare round 2, last (R-916); his time away round 3 |
| Positioning to play defensively: a runner or a monk who could have stood in range and did not | n/a | not read | n/a | flag seconds, deaths | round 3 (R-923: needs a reading of where he could have been) |
| The way the flag is run | n/a (R-879, R-882) | route recorded, not judged | n/a | deaths, flag seconds | round 2 (R-910) |
| A flag handed on, dropped or left lying; a flag returned; a runner dropping it to answer a split (R-923) | read (notes 17 to 19); the drop to answer a split not read | not read: whose drop, the seconds it lay, the flag lost | who came for it | flag seconds, a flag | round 3 (R-916, R-923) |
| A push on a flagger | read; account (round 1) | deaths only | the two rows above | flag seconds, deaths | round 1, then round 2 |
| Splits and their answer | read; account and trade line (round 1) | deaths; target choice over the play | the answer and the collapse: read as decisions | NPCs, kills, flags | round 1 |
| Split: target choice by attempt, NPCs among them | n/a | over the play only | the defenders' targets on it, the same way | NPCs, kills | round 2 (R-909) |
| A split or a push: how fast NPCs fell against what its bars usually take (`npcpower`, R-433) | n/a | not read | the defender keeping them up | NPCs | round 2, last (R-916) |
| Split: NPC damage taken against the job | n/a | not read | n/a | deaths, the job | round 2 (R-909) |
| Split: NPCs balled for a Dervish or warrior | n/a | not read | n/a | NPCs | round 2 (R-909) |
| Split: escapes (snare or Cripple stoppable; archers' Pin Down) | n/a | not read | the collapse: its snares landed (good play); a snare ready and unused while he got away | deaths | round 2 (R-909); the collapse's missed snare, and the split's speed and escape skills kept for the escape, round 2, last (R-916) |
| Split: when it left (the seconds from the defenders turning for it to its leaving) | n/a | not read | defenders chasing a split that has left: their seconds away from their main fight | deaths, player-seconds | round 2, last (R-916) |
| Split: the escape's path; half-running back | n/a | not read | n/a | | not for now (R-909; asked 2026-11-30 and given no round, R-924) |
| Healing NPCs and the team | n/a | one figure a team | their heals on an NPC stopped | NPCs, Lord health | round 2 (What waits 9) |
| The main fight while a split is out | read | no row at 6 v 6 or fewer (R-868) | the one row reads both teams | kills | round 2 (R-914) |
| Kill attempts: timing, strips, Deep Wound, pressure on monks | n/a | read | the defence's side is the death's | kills, deaths | in the report |
| Kill attempts: the setups of the spike's skills (tier 1), on the target or on the caster himself | n/a | not read | n/a | kills | round 2 (R-911, R-915, R-918) |
| A play's figures: setups, Spell Breaker, interrupts (tier 3) | n/a | not read | each team's own | energy, kills | round 2 (R-911) |
| A play's figures the engine keeps already (some fifty measures a side, `execution.MEASURES`, worded in `cases.py`) | n/a | read; in no report | each team's own | by measure | round 2 (R-916: Sentences, Report) |
| Spikes saved: caught of thrown, how soon the prot landed (tactics `X4`, `X5`) | n/a | read on every attempt; told only at a death | their spikes that did not kill | deaths not taken | round 2 (R-916: Sentences, Report) |
| Deaths: why, missed prot, heal, interrupt | n/a | read | the attack's good play | deaths | in the report |
| What became of a death: ressed when and by whom, the res stopped, or the seconds dead to the base res | n/a | measures over a play only | their interrupt on the res | player-seconds dead | round 2, last (R-916; after R-907's offset) |
| Energy over a fight: taken, the monks' lowest | an input (R-666, 3): not read | an excuse at a death only (R-666, 2) | the energy they took | energy | figures in round 2 (among the measures), the input in round 3 (R-916) |
| A numbers advantage from kills (no family, R-557) | n/a | read (question 3, R-732) | holding a player down | kills, NPCs, ground | one line in the report; an account as a decision card, no alternatives, round 3 (R-932) |
| A team held in its base (R-621; tactics `P20`) | no decision | read (the hold and its first 20 s) | the team holding it in | players, NPCs | one line in the report; an account as a decision card, no alternatives, round 3 (R-932) |
| The morale boost (taken, or given up) | read (the boost plays) | n/a | the team that denies it or takes its own | morale, kills | one line in the report; an account as a decision card, round 3 (R-932) |
| Base res in the danger zone | read | n/a | the team that bases: its kill attempts; whether it comes out together or one at a time (tactics `P2`) | deaths, flags | round 2 (sentences); how the basing team comes out, round 3 (R-916) |
| The Lord push, the play for 28:00 | read | Lord damage, NPC healing one figure | the defence, in the same units | aggressiveness at 28:00 (R-632, R-635); Lord health for a Lord kill | round 2 (sentences) |
| Aggressiveness: enchantments and weapon spells on a team's own Lord (50 each, 300 under Entourage, R-634); Blind or Blurred Vision on the players attacking a Lord (a miss counts 30; R-917) | n/a | in the score; said nowhere | the defence that Blinds a Lord's attackers; the team that leaves it on them | aggressiveness | round 2 (R-916: Sentences) |
| The game plan | round 3 | n/a | each team's own plan | win points | rounds 3 and 4 |
| Each team's decisions and execution together | n/a | n/a | n/a | | round 2: the team report (R-912) |

**Amended on 2026-12-01 (R-958):** the grid stays the list of kinds, each row with four states (its time measured, X
or Y; its worked example approved; its usual result printable; its faults joined), a row done when it has all four.
Its count at a checkpoint becomes the ledger, in win points (a first one at round 2's checkpoint, counted from the
run: the movement of the chance of winning inside one moment's window, inside more than one, inside none), and
question (2) below is replaced by the ledger's largest "not explained" items. The table's rounds are as R-955 has them.

**How the grid is checked** (R-919, amending R-913's one question, which he found too vague). At a round's start,
four questions, each with its material in the chat: (1) the moments he added on the last round's reports as left
out, each with the row it falls under or "no row": a new row, or a one-off? (2) the five largest moves of the chance
of winning in those reports that no moment of the report covers, each with its link and time: what happened there?
(3) one play of the kind the round works on, told as the report tells it for each team: what did a player on either
side do well or badly that is not in it? (4) the rows marked "not for now" or "waits": for each, a round, or still
no. And at each checkpoint a count printed with the run's report: the seconds each team spends in each kind of play
and in none (a stand-off, a stretch nothing was called in: seconds no part of a report speaks of), and how many plays
of each kind carry an execution entry other than a death.
