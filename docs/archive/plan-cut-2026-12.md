# PLAN.md: the parts cut on 15 December 2026 (history)

Moved word for word from `docs/PLAN.md` (main 8822acd4) on his yes, 15 Dec ("Cut to your recommendation"). What still binds
is kept in PLAN.md. Order: sections 1, 3, 5, 6, 7, 9 and 11 whole, then section 12's grid as it stood.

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

## 9. His answers (2026-11-30; R-903, R-904)
Standing: **the plan as a whole**, yes; **Family 4 in three parts** (section 8), yes, amending R-889; **no marking
again of the old pages**: the 45 Flag advice cards and the Execution rows that ask to be marked again are left, and
his earlier marks stay in the review key as tests; **the five games of a round**: Claude proposes them (different
halls, a split build among them, one decided at 28:00) and he swaps any. Done or superseded: the lanes' models (who
builds is `docs/WORKFLOW.md`, "Who does what"; Sentences and Report closed until he opens them, R-1046); round 1's
list; the fetched matches trained at round 1's checkpoint (R-901); one price, the stand-in's (R-904, replaced by
R-981: the win model's fit of record is the price).

## 11. Where the plan's rules stand in the other documents
- `docs/RULINGS.md`: R-897 to R-905; R-908 to R-920 (round 2 reordered and what it holds, the coverage grid and its questions).
- `CLAUDE.md`, "Working rules for the analysis engine": the rounds, the lanes, who decides what, his marks at a
  checkpoint, fetching apart from training. The short `CLAUDE.md` of round 0 carries them over.
- `docs/REDESIGN.md`: "Family 4" and "What waits" stand; "Steps" and "Build plan from here" are history, in
  `docs/archive/redesign-steps.md`.
- `docs/HANDOFF.md`: "Next" by lane, each round's state. `docs/OPUS.md` is Opus's to change.

## 12. The coverage grid's rows as they stood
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

## 8, round 11's list as it stood until it landed (moved word for word on 15 December 2026)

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

# Part 2: the parts cut on 17 December 2026 (history)

Moved word for word from `docs/PLAN.md` (main 227f89ae) on his yes, 17 Dec ("rewrite the plan with the dropped items taken out"): its head and
sections 1 to 11 whole. What still binds is kept in PLAN.md. "PLAN 8 round 12, item a" to "item o" in older notes are here.

# GvG Info: the plan from here

**Approved by Denning on 2026-11-30 (R-897 to R-905); the rounds from 10 on are his order of 14 December (R-1190 to R-1192).**
It takes the place of "Steps" and "Build plan from here" in `docs/REDESIGN.md`, whose "Family 4" and "What waits" stand.
Replaced in place as rounds finish: the state of each round is in `docs/HANDOFF.md`, never here. Finished parts are word for
word in `docs/archive/plan-rounds-2026-11.md` and `docs/archive/plan-cut-2026-12.md`.

## 1. The output is the match report
The match report is what GvG Info is for. Everything else (the families, the tests on unseen matches, the cards, the
review pages, the model page) is machinery, and it matters only where it makes a report better or more correct.

**The test of any job:** which part of a report does it add to or correct? A job with no answer is not built; if it
may matter later it goes under "What waits" (`docs/REDESIGN.md`).

What is read for each part of a report, and what is not, is the coverage grid (section 12).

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

## 3. Lanes
A lane is defined by the files it may change: a change to a measurement file moves what the engine reads from a replay; a
change to a report file or to the site moves nothing. The lanes, their files and who builds them are in `docs/WORKFLOW.md`,
"Who does what". The rules that make it safe:
- A lane changes only its own files. What it needs from another lane goes on that lane's list in the handoff, never built
  across the line. Each lane has its own branch, cut from the round's first commit.
- Only the Reading lane can move the plays, so the checkpoint's comparison of plays tests that lane alone; one piece a round
  moves plays (R-1070).
- A change to the foundation (who counts in which fight, the numbers record, the zones) moves every kind of play. It is the
  Reading lane's alone, and is named on the round's list.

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

## 5. The four remedies (now working rules in `CLAUDE.md`)
Every job names the part of the report it adds to; the small set for every check, a full pass only at a checkpoint; small
items decided by Claude and listed; marking and the polishing of words wait for the checkpoint.

## 6. In the background: new matches
Fetching stores a match's replay and changes no figure; training counts it. A stored replay counts only once a Train batch
with "add batch" = yes has taken it in (`data/model/counted.json`, `common.taken_in`; R-901); until then no run reads it, a
trial included. So a round's trial shows the round's changes alone, and the Train batch what the new matches move. "Fetch
replays" runs on GitHub, up to 500 a run, in the same queue as the Train batch; the henchman check follows each fetch.

## 7. Round 0
Done (the archive page above).

## 8. The rounds after it (each round's list is put to him at its start)
Rounds 1 to 11 are done (`docs/HANDOFF.md`). Their lists as set out on 30 November and
1 December, and his answers of 30 November in full, are in `docs/archive/plan-rounds-2026-11.md` (moved word for word
on 13 December 2026, R-1146). What still binds from them:

**Family 4 in three parts** (amending R-889, which held everything for one bundle and one rebuild; R-908 moves its
second part). It is three unrelated things: fixes to known wrong readings (round 1, since they show in reports now),
the reading of the game plan (round 4, R-955), and advice on game plans (round 5, when there are matches enough: a
turtle is rare and reads "too few to call" today). Its hall decisions and the rest of "Family 4: what it is to hold"
stand as written.

**The plan from round 10 on (R-1190 to R-1192; his order of 14 December 2026, agreed in the Fable talk on next
steps).** The rounds are an order, not walls: anything that can run in parallel does, and each item lands when it
passes. Round 11 is on main with no row owed.

*Round 11, the foundation: on main (15 December).* Its five items as set out, word for word: `docs/archive/plan-cut-2026-12.md`;
how each is built: `docs/ENGINE_NOTES.md` sections 59 to 64. What still binds:
- **1. The flag set-off** (R-1199, R-1210, R-1211): read as the act of leaving his team for home, never the pace of a walk. His 63
  flag rows keep their seconds.
- **2. Two groups** (R-1190, R-1202, R-1205): an added split is its own record; a play already told is not moved by it. A player
  home for his flag while a split is in his base is told as joining.
- **3. Doors and ways** (R-1195, R-1196, R-1198): where a team is going is identified only; comparisons are the hypotheses of
  item 13. Halls without a collapse route keep R-385's stand test.
- **4. NPCs balled** (R-1200, R-1201): Dervishes only, a knight or footman among the NPCs.
- **5. Flag records** (R-1207, R-1193): identified, no card and no verdict.

*Round 12, what decides games.* Building goes ahead, its leftovers from round 11 included (R-1214). One piece at a time moves plays
(R-1070); whatever only stores facts runs side by side. Items 6 and 7 are as settled in his talk of 15 December (R-1212, R-1213).
6. **Fights** (R-1197's ten parts, R-1213's fight). One fight for as long as the kind of game stays the same: both teams keeping
   eight; 7 v 7 with neither capping the first flag; a flag game at about 7 v 7, each run's figures kept underneath; 7 v 7 with a
   solo split and its defender. A new one when it changes: a split of several leaves, a collapse, a wipe and base res, the Lord
   push. Small split fights are stored and shown only where something happened. With it the terms it was fought on, the dying player's
   own play and all three kinds of kill attempt. In stages:
   - *The count is done* (15 December, batch read 25; notes `r12-fights-count-3.md`): his stated test, a death answered by a res does not
     end a fight (R-1204), holds. It failed on ends he never gave (the four stretches are the engine's own even rows, so they cannot
     test a fight's edge) and on two cuts not on his list (the flag game starting, a base res with no wipe). So no fight is stored and
     no fourth reading of its edge is built. Stored instead: the ten parts; who stands with whom each second and why the others are
     away; and the marks a cut could be made at, his four (a split of several leaves, a collapse, a wipe and base res, the Lord push).
     Falling back is a mark, not a cut: "keeps falling back, but other than that, it's a straight up 8v8". The default cut is his four
     only, untested; it is tested when the report opens, on about twenty stretches he has never been asked about, put to him with no cut shown.
   - *To count, then build:* a wipe as a stored fact (nobody of a team alive; today 4 of 5 are missed); the seconds a runner is truly
     away, in place of the flag run's window, wherever a reading asks whether somebody is out running.
   - *The ten parts stored as events* with their second, their player and the linked group he is in that second, one session a file, so any stretch is a sum. A part with too
     little in a short fight is told as events, not a rate. Where a fight is cut is the report's setting.
   - *Damage prevented by the second* (he needs it over each fight): first whether gvg.report gives it by event or time; if not, our
     estimate from the replay (the prot on the target, the hit that landed), checked against gvg.report's match totals and its
     recaps (R-707). A blocked attack counts as what that player's attack usually hits for, its 36 kept beside it (R-1215).
   - *The usual of the top third of players* by bar, by category of build faced where that matters, after every part is stored.
   Out: the runner's half of positioning. Left for now: R-1197's list.
7. **The Lord push** (R-1184 to R-1187 as amended by R-1212, R-1181). It replaces the last minutes' view and the 50 Lord lines in 31 games.
   - *Found loosely* (moves plays, takes its turn): a game still open late where a team sends players to stay in the other base; a
     late kill by a team already winning is none. "Still open" needs one reading, Claude's to settle. Checked on his twelve games as
     there or not there, never to the second. Dz v Crew 21:52 reads as one (Fable's reading, his to overrule).
   - *Stored on it* (moves no play): whom each team sends and keeps, counted from setting out, as a list of sends; pit NPCs up, death
     penalty, players alive, the Lord damage lead; the focus on Lord damage against trying to kill; the stops of R-1181; how it ended.
   - *Lord damage and the kill on the ordinary play that got them* (R-1185): small bookkeeping, checked on chic v DUM 17:40
     (https://tolkano.com/match/1794971825434860) and Fun v hold 11:33 to 11:37 (https://tolkano.com/match/1792258899531919).
   - The three pit figures measured again (R-873). End rows of the key (batch read 11 s2), changed when this is built and not before:
     p4-10, p4-11 and p4-12 to the play for 28:00; f1-d492-63, p4-4 and p4-8 get new checks from R-1187.
8. **The price fit's preparation**, so round 13 is the fit itself: DIRECTION's "for the next fit" lists (the faults,
   the inputs to try, the price's parts by rule), each row's Usual and Faults joining after the fit (R-1171).

*Round 12, the order of what moves plays* (batch read 26, 15 December; one piece at a time, R-1070; items g, h and o below sit under it):
- **On main, 16 December** (`r12-landing`; check 49936908483; ENGINE_NOTES 72 to 74): A2 below in its final form with M1, M2, N2, N4, S2 and the Mesmers' names. What follows on them is how they were reached.
- **What is left of round 12, in order:** (1) N5 below, done; (2) two stored facts, done (16 Dec, ENGINE_NOTES 76): when a runner was back, and each player's fight by the step,
  from which who left a fight can be counted (a Sonnet job, no run); (3) the Lord push, item 7, which the price fit waits for; (4) the rest of fights, item 6; (5) round 11's leftovers below (d, h, n, o and what the 16 December counts left of the rest; c, k and l are done, 17 Dec, ENGINE_NOTES 77, 78), with the owed rows p8-7, p8-11;
  (6) with (4), since they are how a fight's count opens and gives its reason: Men v NwAy 10:14 and the wrong wordings of ENGINE_NOTES 73 and 75, each tried alone on 16 Dec and dropped (notes `r12-numbers-faults.md`, read first: a kills stretch opened only by a counted man's death runs rows together, hold v RACK 0:20; a man dead for one reading gives his reason to the whole count, Men v Crew 5:58; a stored hold of 3 s is called a stay, NwAy v Men 0:12). **After (4), since they read which fight a player is in:** the collapse or join word (its meaning is settled, R-1222, R-1224, R-1225, R-1227, R-1229; no marks asked of him before a build; first the table of who left a fight, from the stored fight by the step), rows 149f-10, 427c-6, 149f-33, and item o (RJT v RACK 7:26, 11:54). The count of batch read 30 is in: 1 of 229 pushes is on a flagger who defends at home, dropped.
- **A2, the numbers mend** (`r12-numbers-second` 6bcbc27f; on main with the piece above): each told count carries its own reason, read over
  that count's seconds; a death is a death in the record, not one reading of 0% health; a wipe stays told as on main. Brief: the read's section 5.
  Batch read 27 (16 Dec): no part of it lands yet. Both teams' men away are set against each other and what is left over is the reason (R-1228); both teams' runners
  counted back is counted (notes, `r12-numbers-count-4.md`): a fight level then is the flag run's and no numbers row, the row he had marked correct included (R-1230). Anyone within 800 of his base spawn is read as a runner: a fault to mend first.
- **Next, the two moments under all three (batch read 28, 16 December; notes `batch-read-28.md`), stored as facts no play reads:** M1, who is each team's flagger by the
  second (`moments.py`, new branch); M2, when and from where a defender coming to a split set out, both teams by one reading, asked before "is he home" (`jobs.py`, on
  `r12-turn-second`). Beside them two counts, no code: A, the push again with a run in past their players only dating a turn for the pit, a pit NPC or the back door, never making
  a split itself; N, the runner fault and the numbers tables again. Then the collapse or join word is counted on M2; then the readers one at a time, all landing together on his yes.
  In (16 Dec): M1 `r12-flagger-second` 31add0d4 (HC v Men 20:00 starts 13 s late, R-1156), M2 `r12-turn-second` a7166ee0 (every example holds), A (against his split at Men v hold 17:01),
  N (Men v NwAy 10:14 starts 8 s late). His word on these issues alone, no standard for later builds: "let's not break the good to chase perfection"; the two big faults, mended first, are anyone near his own spawn read as a
  runner, and a player still a runner 60 s after his pickup though the flag has left his hand. The rest may stay as it is.
  **Batch read 29 (16 Dec; notes) sets what is left of the round:** the numbers rows ask M1's fact who is a runner, which closes both faults with no figure, and the cut between kills and players away reads
  R-1228's leftover (N3, a count in memory, then N2, the round's one piece that moves plays); M1b (an earlier start for a man home for his flag, R-1156) was counted and stopped: it breaks hold v RACK 10:52 (R-548) and makes flaggers of men defending at home, so M1's fact stays as it is, HC v Men 20:00 to 20:13 a listed miss. M2 lands as a stored fact. Not built this round:
  the push on the flagger (it would turn his four right rows at Men v hold 17:01) and the collapse or join word (its test is his marks on the next Situations set, comers to a split). A table of who really left a
  fight is owed for that. The round lands in one piece on his yes: M1, M2, N2.
  **Batch read 30 (16 Dec; notes):** N3 stopped (the cut on R-1228's leftover moved hold v RACK 16:18 and hook v hold 20:04), so N2 is the runner test on M1's fact alone, the cut untouched; Men v NwAy 10:14
  then starts 10:22 (owed, said at landing). Later, count first: a stretch from kills opens only on a death of a man counted there (R-557, R-552). Asked of him: whose is a team short only by its runner
  walking back from his cap. After N2, one count: main's pushes on a flagger who is defending at home.
  N2 is built (`r12-numbers-build` 70cdbfdc, with the Mesmers' names), and R-1230 was found built nowhere: of 18 new fights read, 10 are short only by a runner. N4 builds that rule and lands with it.
- **N5, the runner who stays to hold the stand** (R-1233; on main, 16 December, ENGINE_NOTES 75): three of the 38 walk backs are a man holding the stand against their flag; he is set one for one against their runner, and their flag run's record says he was met and held. After the hold a short-handed fight is a numbers row like any other (R-1234).
- **S2, when one player turned for a split** (on main, 16 December): from the second he leaves his team's fight for it; a team's turn (R-508) is untouched.
- **Collapse or join, by its aim (R-1222).** "Who turned first" goes (`jobs.split_plays`, the change rows; ENGINE_NOTES 13). Step 1, before any build: every
  collapse and join he has marked, with the numbers sent, defenders already there, the way taken, and whether they go at the split to kill or catch it or stand with the
  NPCs to hold the pit (R-1224: that is what tells them apart). The count is done (16 Dec; notes `r12-collapse-aim.md`): no measure alone tells his marks apart, but what was given up at the main team and whether the way
  taken cuts the split off were not measured as he now says them (R-1225): next, before any build. S2 is held and read again against this. After the push on the flagger.
- **A push or a split (R-1216), in place of S1a, S1b, K1 and K2 as they were set out.** S1a, the cut by place, failed and stopped (`r12-divide-count.md`): it was one more rule for a main
  team's name, tested on marks he says call some pushes splits. No further form of that rule is built. The next read starts from R-1216: what a group is doing (pushing along the flag path,
  or sent for NPCs or kills), with no main team needed. Fable first sorts his marked front-door rows against R-1216; only those it cannot sort go to him, on a page. He sees one
  table against his marks, set 7 and his rulings before any build. The table (15 Dec) failed as
  two one-second triggers: one back-door control row of 20 read as a push, and NwAy v hook 0:16 turned in both. No form of it is tuned. The unit is a whole visit, read
  by its way in, where it stood and what it threatens (the run, the pit, the players in front of it). His marks on Situations set 9 decide: **they confirm it** (marked
  15 Dec, R-1219): what is built is a push on the flagger against the rest (split or main team pushing for NPCs, not told apart further), over each visit. Set 9 holds only two pure
  pushes on a flagger in 18, so calling everything a split would pass 15. The engine today tells all 14 plain splits as splits
  (firm Classic rows now) and fails only the pushes on a flagger, which it calls splits; the build is that one mend and moves nothing else: thirteen more plays near a flagger are marked (set 10, R-1220): the engine has 3 right,
  5 in part, 5 wrong, nearly all a push told as a split. The build's test is first on all 31 marks: front door, their flag in play, until it goes for the pit NPCs, from inside or at range (R-1221). Step 0, the archers read
  pit or outer by their own number, is done and on main (16 Dec, R-1226; ENGINE_NOTES 39). The push on the flagger itself still waits: its test on the 31 marks held 27, missed HC v cope 4:25, Men v RACK 3:10 and NwAy v Men 13:17,
  and had HC v cope 1:40 in part (notes, `push-flagger-test.md`), so nothing of it is built; the two HC v cope plays are answered by R-1227, which the next design starts from. Who is on a split and who defends it come after. What the defence owes each kind is R-1218: none sent back for the pit NPCs against a push on the flagger. hold v Dz 18:04 (Dz's five by the back door, untold) stays its test.
- **Stored facts: on main, moving no play** (16 December, his yes; Development check 49828507058; ENGINE_NOTES 65 to 70): damage prevented; interrupts, cleans, reses; spikes,
  damage, healing, energy; the Lord damage and kill on each play; the added splits' ways (item b); a flag in hand (item a). Nothing reads them (R-496). Lord damage in the 30 s after a play
  is kept apart and never added; the team's turn is the clock (R-508; answers item n). The facts of a Lord push are a function nothing calls until the push is found (item 7).
- **The Mesmers' names (on main, 16 December):** the naming looks for "Dash" and the record says "Dash PvP", so two Mesmers are swapped in 10 of the 82 games; the mend renames 45 players
  in 30 games and goes with the next piece that moves plays.
- **The price fit's preparation** runs beside it and moves no play (`r13-fit-build` bf7cb4f6; the read's section 7): a plain error is mended even where the score is only
  "no better", both fits scored on the same readings, those before the result.

*From 17 December (ENGINE_NOTES 77, 78):* on main: a flag run told while the other team is held in, items c, k (the stored late double) and l. Left: a wrong stand-off record told by no play (hold v hook 8:32); 19 of 884 captured flags with no run told to their cap
(`r12-run-held-in.md`), three of them a held-in team's own run; **item d, counted:** 38 flags lay twice or more before they were run in, 12 told as one run, 25 by their last stretch alone (`r12-res-runs.md`); no build: a flag brought part way to the front door with no serious attempt to cap is no run
(R-505), which the count did not ask; cope's Warrior, cope v hold 8:06, reads the same (Claude's reading).

*Counted on 16 December, before any build* (notes `r12-split-back.md`, `r12-leftover-counts.md`; the items below stand corrected by this):
- **g, when a split player is back (R-502's clause): stays as it is.** R-1094's measure in its place breaks four Classic rows and his examples at HC v Team 13:20 and Men v hold 10:40, and does not give his two at RJT v RACK 12:26.
- **f, ohno v One: stays told from 11:54.** Keeping two players left behind as a split gets it right and adds four wrong plays of seven (Book v hook 13:06, https://tolkano.com/match/1793213287633406; NwAy v SKT 23:44, https://tolkano.com/match/1789675588805767).
- **p8-4, hold v Dz 18:04: closed** (R-1236): still the chase, and not critical. No further work on telling a chase from a split.
- **Spirits are counted as enemy NPCs: mended, on main 17 December (ENGINE_NOTES 77).** As found by him (R-1236): `Moments.npc_hits` takes a hit on a Ritualist's spirit for a hit on an NPC: 10,082 of 59,067 hits, in 51 of the 82 games. It feeds whether a lone player is splitting
  (R-381, "only when he hits NPCs or trades damage with a defender"), whether a player left alone on a split is busy, stand-offs, and "NPC damage in progress". To mend at its root: the hits are on the team's own NPCs only; a hit on a defender's
  spirit is not one. 22 base res plays moved.
- **p8-11** stays owed: its root is leaving their ground, and R-1134's half breaks nine more Classic rows.
- **c:** the story already tells the new door; only a decision moment's `way` in `moments.py` reads the old one (59 of 987 runs differ front for back). **j:** seven lone stays in 82 games: dropped. **i:** nothing wrong in the 82; the two known are outside them.
  **k:** 8 doubles name one man twice, all at 0:00, and `r1078` is still late at Men v Crew 11:32. **m:** 44 split plays name a door nobody stands at in their seconds: the door they came in by, kept on purpose (the
  phase's door, Men v hold 10:40); whether each entry door is right is not checked. 30 split starts have a player 12 s or more at home: read before any reader.

*Round 12, left from round 11* (counted or found, not built; notes `r12-from-r11.md`). Each is counted on the 82 first. Parts of
round 11 not done:
- **a. A flag in hand, nobody answering a cap, both flags up and nobody capping** (R-1207, R-1095): **done, stored** (ENGINE_NOTES 69). As first counted (414
  stretches of 10 s or more in 73 games; 78 caps unanswered; 81 stretches with both flags up). A record must tell a carrier held up by enemies
  from a team choosing to wait.
- **b. The added splits** (489 in 283 games): their way in and back and when they left are **stored** (ENGINE_NOTES 70); no judged job yet; 41 share a player with a split
  told at the same time. `cases.py` sets them aside (`_two_groups_split`) until then.
- **c. The door a run is told to leave by** is still the old field, wrong on 144 of 989 runs; the new record (`ways.run_ways`) is right.
  The ways on Wurms, Frozen, Warrior's and Burning have never been read on a counted game.
- **d. hdm v HC 3:46 to 4:38** (https://tolkano.com/match/1793741033246603) is told as one run, two by R-706. Two patches are in the
  notes (`r11-run-starts.patch`, `r11-run-starts-rest.patch`); cope's Warrior, cope v hold 8:06 to 9:27
  (https://tolkano.com/match/1792529820170126), may be his to answer first.
- **e. Men v NwAy 11:00** (g2-5061-missed-1, https://tolkano.com/match/1788820552239359): done, checked against the two-groups record
  (15 December). Left: the stored record has NwAy in two groups from 9:13 to 13:53, where R-1209's facts have it one group by 12:10.
- **f. ohno v One 11:26** (https://tolkano.com/match/1789837325566566) is told only from 11:54.

Found on the way:
- **g. RJT v RACK 12:26** (https://tolkano.com/match/1793779842649488): told as one player against three where he marked two. Two
  clauses are rebuilt: when a split player is back with his team (R-502's clause, by the one measure of R-1094 and R-1134), and which
  fight a player is in once he stops trading (R-519); the tests are in `batch-read-23.md` s3. Same game 4:56: the collapse he marked is told with
  nobody named, since R-488's 12 s has the Prot already there: on his marking page. With it Men v Apes 1:52
  (https://tolkano.com/match/1793999153370610), four of Apes he marked as a collapse: told as a collapse by three (Mesmer, Prot, 7 Monk), the
  Dervish as joining because he was home a few seconds before them ("a player already home joins" is Claude's reading). Both wait for the collapse or join build (R-1222, R-1224); set 8 was dropped unmarked.
- **h. 49 rows he marked right had drifted before round 11** (`r11-unchecked-rows.md` s7): sorted, then mended. The 245 rows he
  marked right that carry no check get one, in his words, never by a script.
- **i. Two pushes told wrong:** Book v hdm 3:18 "pushed by 8" (R-401, https://tolkano.com/match/1795208410997439); chic v meow 5:46 to
  12:11 "pushed by 1" for 385 s (https://tolkano.com/match/1795507320293677).
- **j. A lone pusher who stays** and is told by no split play (28 rows; count first).
- **k. Doubles that name one player as both runners:** 93, all but two in the opening. The stored `r1078` still calls Men v Crew 11:32
  late (https://tolkano.com/match/1790979575895112).
- **l. A base res read as a res where he fell** (`fell_rose`; count first); then the exception made for RJT v RACK 12:28 goes.
- **m. Doors:** a split's door name carried over from its last one (OG v cope 23:30, https://tolkano.com/match/1792268603691382); a
  teleporter step missed (옷옷옷옷 v RACK 8:15, https://tolkano.com/match/1792262302849712); 22 stored split starts at the players' own door.
- **n. When a split left:** whose turn starts the clock (the last defender's, as built, or the team's) is settled before anything
  reads it.
- **o. RJT v RACK 7:26 and 11:54:** he marked both the split and the player-down play right; only the split is told now. Set 8, which asked it, was dropped
  unmarked (his word, 15 December: "do it again after the next engine build"). The new set then asks this, and one fight or two (OG v Dz 2:30, Men v Apes 5:10),
  if still unclear, beside what the build changed.

*Round 13, the price.*
9. **The price fit and Train batch** (R-1055: one fit), taking in the fetched matches. First mend every input read off a bar seen over the whole match
   (a res in hand, `no_res_dead_diff`: they see the future; ENGINE_NOTES 71).
   Batch read 31 (`batch-read-31.md`), before round 12 lands, no engine change: the cut test as a script on GitHub (an input at t read from the record cut at t is the same; every input);
   three Sonnet counts (the share of `no_res_dead_diff` in the price of record; who carries a res, by line and second profession (R-1232, `res-carriers.md`), among those with the occasion; the price 30 s before the steps of 40+ points): **done 16 Dec** (`counts-1.md`). `no_res_dead_diff` is 33rd of 60 inputs (importance 0.037): a small fault, for the fit. With the occasion to res, a hard res is seen on 77% of mids with Ritualist second, 75% of Mesmer/Monks, 69% of fronts with Ritualist second, 39% of paragons, at most 1% of everyone else. Steps of 40+ with no death near are only 6; after the 450 of 15+ the gaining team is priced 59% and won 54%. Not done: who left a fight; it needs each player's fight by the second stored, which no file holds. Price faults' C1 is withdrawn.
   **The cut test, done 16 Dec** (`r13-cut-test` 146ab78c; `r13-cut-test.md`; batch read 32): besides the res, a pit's place is worked out from this match's hits on the Lord, so it knows at 0:00 whether he is hit later (in the price of record, through the fight state). Mend: the pit from the hall's learned place, for every reading, behind `FIT_BUILD`; first a Sonnet count of how far each match's pit lies from it. One Opus job after round 12 lands: the res with `no_res_dead_diff`, the pit, the Lord's health at the second's start, read 31 D's pairs, then the cut test again. Degen laid evenly goes at the deaths model's refit. Stored facts owed to the next Reading round: when a runner was back (the flag run's record), each player's fight by the step.
   After it lands: the res read by what is seen by t and that table; the three too-kind spots as candidates (the Lord's with the push); the candidates again; then the one fit.
10. **Held results stored beside their decisions** (R-1183).
11. **The win-rate coverage map:** where the win chance moves in an average match, by kind of spot; for each, whether
    a play names it, a tested hypothesis speaks to it, execution explains it. Not built before the fit.

*Round 14, what is missing.*
12. **What a build wants** (a split build, an eight on eight build), measured from the line-up, with his corrections;
    with it the decision to split at all, advice on game plans and answering a turtle (Family 4).
13. (When round 14 begins, remind him: he reviews the tested results, wrong, not tested and too few to tell, R-1162's note, with the new hypotheses; not raised before, his word, 16 Dec.) **Review of the coverage map and new hypotheses,** from the map's largest uncovered rows and from a new commentary
    or blind set of his (the held-out test); the fifteen old figures dropped from the tactics page (R-896) as
    hypotheses; the three blind situations left of the flag proposals (when to send the first runner, no flag sent
    while their boosts land, a held team's flag) in the blind set. With them, hypotheses for doors and flag paths
    (which door or way a run, a split or a collapse takes, and Druid's, Jade's and Imperial's flag-run choices, R-1196,
    R-1198), tested on the held-out set (his word, 14 Dec: "when it comes to hypotheses, we need some for doors and
    flag paths"), and for a flag in hand and double runs: were they the right decision (R-1207). With them, pushes and splits by what the other team does about them (R-1218):
    sending players back against a push on the flagger; a back-door split that pulls back when a flagger comes home. With them, his own review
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
Still standing: no marking again of the old pages (the Flag advice cards and the Execution rows); the five games of a round
are proposed by Claude (different halls, a split build among them, one decided at 28:00) and he swaps any.

## 10. Risks
- A bundle that fails takes longer to take apart than a single change.
- Some of Claude's small decisions will be wrong for one round, until he sees them in a report.
- Five reports a round will not show rare plays; picked moments top them up, as the Game review did.
- New matches move figures he has already seen, cards among them.
- Two Fable lanes at once spend the allowance twice as fast.

## 11. Where the rules stand
`CLAUDE.md`, `docs/WORKFLOW.md` and `docs/RULINGS.md` (R-897 to R-905, R-908 to R-920).

