# How concepts are measured in replay data

Reference for Claude: how each concept is detected in gvg.report replays, and the standard an answer must meet. Current
state only (the engine built on `bundle-4`, merged into main, with the old decision kinds, node models and causal map retired
after the one rebuild, R-894); history is in docs/CHANGELOG.md, the design in docs/SPEC.md, how each reading was built and tested in
docs/ENGINE_NOTES.md, every why of a kill or a death in docs/EXECUTION.md, Denning's definitions in docs/DEFINITIONS.md
and docs/RULINGS.md. The goal is not counting deaths: it is knowing what game state caused each fight, what the fight
caused, and what the best play was in that situation for those builds (tactics `W6`, `W7`).

## The framework (layers)
0. **Data integrity** (`integrity.py`, runs inside `Match()` on load): every replay is checked and repaired before any
   layer reads it; henchman games are out (R-476, R-477, `data/model/henchman_games.json`).
1. **Shared constants** (`common.py`): every threshold, radius, spike anchor and skill list in one place. The thresholds
   that define terms are confirmed by Denning (R-390, R-404 to R-407); `tools/golden/thresholds.py` shows what each
   yields and what a looser or tighter one would do (`GVG_TRY`, never set in a training run).
2. **The hall** (`hallmap.py`): Denning's labels as named zones (the smallest labelled area containing a point names
   it, R-306), the walked distance over the ground with teleporters as hops of no length (R-316), and the footmen
   reach by hall (R-320, R-326). A team is "at its footmen" within that reach while a footman lives (R-307, R-311).
3. **Game state every second** (`state.py`): positions and zones, who is alive and when the dead return, morale, groups
   and the main group, pit NPCs, flag carriers and the stand, each team's flag spawn.
4. **Scoreboard** (`scoreboard.py`): flag ETA and response, numbers, death penalty and spike threat, NPCs, Lord damage.
   Its `edge()` weights are first guesses from before the win model and are not used by the families.
5. **The file beside the replay** (`extras.py`): gvg.report's own records, read as they are and checked against the raw
   record on a sample before any reading is built on them (R-707): flag objects (returns, R-481), the Lord record
   (health and aggressiveness, R-632 to R-635), what each prot did, degen, interrupt attempts, recaps (R-636 to R-639),
   energy (R-664). `python3 extras.py cover` counts what every stored match holds.
6. **The records** (`moments.py`; R-362: the record is the work): see "The reading" below.
7. **The story** (`story.py`): the records printed the way Denning tells a match (R-341). It never reads a second time.
8. **Plays and jobs** (`jobs.py`): see "Calls, plays and jobs".
9. **Execution** (`execution.py`, with `energy.py`, `degen.py`, `casting.py`, `npcpower.py`): see "Execution".
10. **Similar cases and the advice test** (`cases.py`): see "Judging a call".
11. **Win probability** (`model.py`; structure in docs/SPEC.md): a glass-box model trained a few matches at a time. It
   prices results and decisions in win points. One of its inputs, who is winning the fight now, is read from the deaths
   model (`nodes.py`, through `fightstate.py`), the one node model still fitted.
The older layers (`episodes.py`, `fights.py`, `eventlayer.py`, `pressure.py`, `movepower.py`, `buildfeat.py`,
`forensics.py`) stay as sources the layers above read: runs, deaths with forensics, strips, Blind, hexes, kiting,
knockdowns, snare and speed power, build features.

### Requirements (Denning)
- **Learns like a neural network, but white box.** Non-linear effects and interactions are learned from data, but
  everything learned is readable: no hidden layers nobody can inspect.
- **Explains why.** Every judgement comes as a breakdown of contributions, not just a probability.
- **Human readable and amendable.** Denning can see what the model learned, correct it, and add variables; every
  correction is logged with its reason and tested.
- **Built structure first, trained slowly.** The model's structure is built and tested before any large pull. Training
  then proceeds a few matches at a time; after each batch Claude reports what was learned and what changed, in words.
- **Discovery matters most.** There will be many variables and interactions nobody is aware of; the engine must
  surface them, not only test what we already believe. (The old Discovery tested variables against the old node models
  and went with them, R-894; it is built again on the families once new training batches are in: REDESIGN.md, "What
  waits".)
- **Read before judged.** The engine must first read a game as he does (who is where, who runs, who splits, the
  numbers at each fight); only a reading he has said is ready is judged (R-496).

**Principle: nothing is a weight or a default unless it is measured or is a definition.** Thresholds that define
terms (what counts as a fight, a split, a run) come from Denning; anything that says how much something is worth, or
what the best play is, comes from the data, with its uncertainty.

## The reading (`moments.py`)
Every reading below is a record kept per match; the story, the plays and the cards print or read the records and never
measure again. Build notes and the games each was tested on: ENGINE_NOTES sections 11 to 29.
- **Who is in which fight.** A player counts in one fight only (R-464, R-519): the one whose players he hits or casts
  on, or who act on him, else the one he is moving to. Joins and leaves are read from movement: he has left from the second he walks
  away from every enemy in it and from his own team mates who stay; a team backing off together has left nobody (ENGINE_NOTES 84). A numbers reading that
  holds for only a few seconds is a flicker, not a change (ENGINE_NOTES section 12). The engine checks
  itself for a player in two fights at once for 12 s or more, and in two told numbers rows at any second (the self-check, R-488).
  A split's players and its defenders are in the split's fight until the split is merged with the rest of its team: a monk of either in
  casting range of a player of the other, in one fight, for 12 s (R-1094). From the start of that they count in the team's fight, for the
  numbers only; the split is told to its own end (R-1249, ENGINE_NOTES 85).
- **Numbers.** Each count of a fight is told from the second it begins, with its own reason read over its own seconds. A count made by a
  death is told however short; any other must last (R-488, R-585). Both teams' flag runners are counted back first: a fight that is
  level then is the flag run's and has no row, and one that opens on such a count starts where it ends (R-1230). Who is a runner is
  read from the stored flagger fact, not from where he stands; from his cap he is still the runner until he is next counted in a fight
  with a team mate in it, has been within casting range of a team mate for 12 s, or is counted on a split or a defence (R-1231, R-360).
  One who caps and then meets their flag carrier alone was holding the stand, set one for one against their runner until
  they cap; after that the fight is simply counted (R-1233, R-1234). The reason told is what is left when both teams' men
  away are set against each other, like with like, runners apart; both are said where two are left alike, and a kill always (R-1228).
  "On their way" is a man in neither fight who gets nearer to it over the count; one who does not is split elsewhere.
- **The main team** of a divided team is usually the larger group (R-487); at 4v4 in two areas the non-flag side
  is the split.
- **Departures** (R-296, R-325): a player leaves the main group, the res shrine or the base, and the leave is labelled
  afterwards by what it became within 60 s, or earlier on a pickup or on entering the enemy base: run, split,
  collapse, retreat, return. A player away under 12 s has not left (R-579).
- **Splits** (DEFINITIONS.md "Splits"): a split starts when its players are committed to it (R-562), told from the crossing to the
  enemy's side (the shorter walk to a Guild Lord; on Isle of Solitude the line through the stand, R-1243), stays a split until
  the rest of its team comes to the same fight (R-560), and a defence that crosses still fighting is told as a split
  from that fight (R-563). A collapse is defenders coming from the main fight to kill a split, then going back (R-429).
- **Flags** (DEFINITIONS.md "Flags"): the flag record keeps each flag's lives (picked up, handed off, capped or
  overcapped, dropped, returned from gvg.report's flag objects, R-481), the route and the door, a hold before the cap.
  A runner sets off when he goes for good (R-548). A double run starts only when a second player goes back while the
  first still carries (R-485, R-547, R-854). A part-run returns to defend base (R-536). A flag held at home with no
  attempt to run it is no run (R-534). The cap rule: a team cannot cap while its own flag is capped (R-482).
- **Flag lead** (R-408): a tally of flags that counts the stand as one flag; bands at 0.35, 0.8, 1.3 and 1.7 (half a
  flag up, a full flag up). Judge flag position with the lead, never from who holds the stand alone.
- **Pushing the flagger** (R-371, R-418, R-530): players on the enemy's flagger, told from a split by what they do once
  the flag has gone.
  Where a group told as a split by the front door has been on their live flagger and nobody in it has gone for the pit, a pit NPC
  or the back door yet, it is "push or split, not clear": neither team is judged until one of them goes (R-1249, R-1251, ENGINE_NOTES 86).
- **The opening** (R-520, R-541): who went where, who brought up the flag, who capped and when, then the first run
  decision, told as one description.
- **The stand-off** (R-405, R-411): main teams standing apart with little damage traded are not a fight.
- **A team held in its base** (R-478, R-621), **the base res**, **the play for 28:00** (R-640 to R-654; `Moments.end_play`).
- **When the match is over** (`Moments.over`, R-859; ENGINE_NOTES section 20): read from the replay's own result. The
  deaths recorded as a match ends are not deaths of the game.

## Calls, plays and jobs (`jobs.py`)
- A decision is read in six layers (SPEC.md section 4): family, scenario, call, shape, objective, mechanics.
- **The call** is where the players stand 20 to 30 s after the trigger (R-294): runners, where the rest are, defenders and their
  mix. Never read from damage or deaths; a death in the read window marks the read as forced.
- **A call is an allocation of plays** (R-425): each part (a run, a push on the flagger, a split, a defence, a collapse,
  the rest) is a play with a job and a success test read across the whole map, on its own clock to the event that ends
  it (R-424). Whether the job was met is a result: never a verdict on the call, never execution. What a play cost
  elsewhere is kept beside it (R-427).
- **Shape** (R-297, R-321): composition as properties, route by the labelled ways, timing with the gain-elsewhere test.
- **The consequence record** (R-412): hard results over the whole map at fixed seconds after the decision: 60, 90 and
  180 s for the flag answer (R-543, R-544; `cases.HORIZONS`).
- `python3 jobs.py <report id>` lists a match's plays; `jobs.py summary <plays file>` how often each job was met.

## Judging a call (`cases.py`)
- **Prices** (R-538, R-858, R-894): each hard result (flags, deaths as the death penalty they leave, morale boosts, NPCs, Lord
  health and aggressiveness) is priced by how much it moves the chance of winning: the stand-in (a mirrored logistic
  model of a position, fitted without the match's group) or the win model's own held-out chance every 5 s (`--prices
  model`). Both are kept: the cards and reports use the stand-in's, and the win model's are read beside them at every
  Train batch, to take their place only if the families' tests come to be no worse on them (R-894). A call's priced
  result is the change in win chance over the window, in win points.
- **Similar cases** (R-538 to R-544): the same scenario first, then the nearest cases of other matches on the variables
  he agreed, in equal weight; builds as properties, never labels (R-539). Floor: 30 plays from 15 matches (R-538).
- **Verdict**: right, wrong or no clear difference, against the best other call with enough cases, never by this
  match's result.
- **The held-out advice test** (R-274, R-451): where the advice is clear, did teams whose call matched it do better on
  matches the advice never saw, set against the same position, with a 90% range from drawing whole matches again; the
  minute before the decision is read as well, so a gain already there before the call is named.
- **Reading checks**: the timing ladder (`cases.py ladder`, R-545) and his given (R-542), both before anything is read
  from the advice.
- **The accounts** (R-903; `cases.py accounts`): a split and its answer, the opening and a push on a flagger as
  sentences, with the chance of winning before and 180 s after (the opening: at 3:00, 5:00 and 8:00). What the
  stand-in's change was made of (`_move_parts`, R-904): each priced quantity's step on the model's scale times the one
  slope that takes the whole step to the whole change, so the shares add up to the change; "any window"
  (`_series_moves`) is every stretch of that length of the same matches, to set a moment's move beside.
- **The card** (R-844): each family's own at its fourth stage, one sentence a match moment (`cases.py cards`: the Flag
  advice card). A verdict on a card is a reading, not advice, until its scenario's test shows a gain: say so whenever
  one is shown to him. The card gives its verdict at 180 s (R-886); the times it is to give in its place are chosen
  from a check on the data first (R-887, R-890: REDESIGN.md, "Family 4").

## Execution (`execution.py`; the catalogue and its rules: docs/EXECUTION.md)
- Both teams by the same measures over the whole play (R-299, R-710); the enemy's execution is scored and never offered
  as a fix. Read before the result: each kill attempt to its own outcome.
- **A death is a sum**: damage sent, less damage lost and stopped, against health at the start plus healing. Every kill
  attempt (a spike, or a pressure attempt, R-741, R-749) has its ledger; every missed chance what it would have stopped
  or added.
- **The sum on the row** (`say_sum`): his health at the last reading before the first hit, what landed by kind (Deep
  Wound takes its share as it lands and gives it back, up to 100, as it ends, R-885), what was stopped and healed. The
  last hit is counted whole: where every part is in the record the sum says how far it went past nought (overkill),
  which is what a save had to make up. Where the replay did not record a part the sum says so, and where the parts in
  the record leave him. Whether a prot, a heal or an interrupt would have saved him is told only where the parts
  explain the death to within `WOULD_BALANCE` (60 health); otherwise the line says it is not told, and why (R-460).
- **A spike thrown** (`thrown`, R-861): usual damage of 300 or more inside 3 s, read at its heaviest 3 s; a kill attempt
  stays 400 landed inside 3 s, or a burst on a hurt player; the interrupt faults stay on a spike of 400 or more.
- **A fault is a missed chance** (R-713) of a kind checked on unseen matches; a kind that fails or reads backwards is
  never told as a fault, and waits for family 4 (R-848, R-867). A missed Deep Wound removal is listed only where it,
  with what its skill heals or stops, would have saved him (R-860, R-862). A death's faults are its fault lines,
  counted the same in the rows, the head and the match report (R-883). The checked kinds and their evidence:
  EXECUTION.md and the latest run report (docs/OPUS.md).
- **Energy** (`energy.py`, R-664 to R-689): gvg.report's estimate, with bounds, on the double high set scale (R-667):
  what the player would have if he took up his double high set now. Read for the backline monks and the midline only.
  A match with no energy model reads blank (R-672).
- **Degen** (`degen.py`, R-638, R-649, R-655, R-661): the replays record degeneration as no damage, so gvg.report's
  totals are laid over the seconds the replay shows the condition or hex on the target.
- **Monk casting efficiency** (`casting.py`, R-689): useful healing and prevention per energy spent, against the same
  monk role; a backline monk is told by his bar (`common.monk_kind`, R-698).
- **NPC damage by bar** (`npcpower.py`, R-433): how fast a group of given classes of bar kills each kind of NPC.
- **A fight's parts, stored as events and read by no play** (R-1197, R-1213, R-496; ENGINE_NOTES 65 to 67): damage prevented hit by hit
  (`prevented.py`; a block at what that attack usually hits for times its odds of being a block, R-1215); interrupts, shutdown, cleans and reses
  (`parts.py`); spikes and their catch, damage, healing landed and monk energy (`parts2.py`). Each event has its second, player, target, skill and the
  linked group it happened in.
- **Lord damage on a play** (`lordfacts.py`, R-1185; ENGINE_NOTES 68): what its players did to the enemy Lord while it ran, and in the 30 s after, kept apart.
- `python3 execution.py deaths <report id>` says every death with the checked chances his team missed; `attempts`,
  `pressure`, `even` and `positions` the rest.

## Tests of the reading
- **The review key** (`tools/golden/review.py`, R-450, R-491 to R-497): every row he has marked on a whole game. A
  Classic row must go on passing (R-494); a failing one is fixed first, at its root (R-465). His marks go into the key
  the same session, in his words; an engine fault he points out is a check, not a ruling (R-452).
- **The development set** (`data/model/dev_set.json`, 82 matches): run after every change.
- **The known truths** (`tools/golden/truths.py`, R-533, R-534, R-542): obvious things asked of every counted match.
- **The plays digest** (`tools/golden/digest.py`, `compare.py`): the plays of a run against the run before; nothing may
  differ but the keys the change names.
- **Confidence** (`tools/golden/confidence.py`, R-492): how steady a situation's reading is as the reading numbers move.
- **Commentary and comms: the line-up** (`tools/golden/lineup.py`, R-368 to R-397): timestamped commentary and comms,
  filed as paraphrased statements in `data/lineup/`, checked against the story (the reading gate, passed).
- **The trial** (R-857): his "Trial" run of the Train batch from the engine branch is the full run on GitHub's
  machines: every gate, every report, the digest; its files are kept on the branch `trial-output`.
- **The readability test** (ENGINE_NOTES section 35): a fresh session reads the model page, the rows, a card and the
  report and must be able to say each as a player would; after a pass of words only it reads what is on main.

## Which matches count
- From 6 September 2026 (`common.TRAIN_FROM`, R-864: every stored match from that day has an energy record); new picks
  from 7 September (`common.PICK_FROM`). Three earlier games which hold rows he marked are tests only (R-866,
  `common.TESTS_ONLY`): a full run reads them (`common.read_ids()`) and the gates score them; they are in no case,
  figure or training set (`common.counted` takes them out of a plays file). Henchman games are out (R-476, R-477).
  So is a match that is not whole: its replay holds no end, with no result on gvg.report and no Lord's death
  (`integrity.whole`; listed with `not_whole` in `data/model/henchman_games.json`; today one, Men v hook a7d72fe7, observed 0:00 to 4:43).
  A stored replay counts only once a Train batch has taken it in (R-901: fetching a match is not training on it):
  `data/model/counted.json`, written by `batch.py add` alone (the Train batch with `add_batch` = yes) and read by
  `common.taken_in`; a replay fetched since is read by no run, a trial included, and is in no case, figure or benchmark. Strength and lineup ratings still use every stored result; today's Elo table never trains the model
  (`strength.py` rebuilds it in time order). Use `common.replay_ids()` for any new replay pool.

## Train batch on GitHub
- The workflow `.github/workflows/train-batch.yml`, started by Denning (never two at once): `fetch` (new replays when
  `add_batch` is yes), `shard`, `tables`, `prepare`, `part` (main, cands, nodes:deaths); beside them the families on
  several machines (`tools/golden/families.sh`; R-902, R-905): `read` (sixteen machines, `moments.py all --shard`),
  `plays` (the plays file joined, the gates), `reports` (six machines: the seventeen `cases.py` reports by group, the
  execution and the pressure report each alone), `families` (the files together, `families_run.json`; a report or a
  gate with no row there did not run and fails it); then `finish` (needs `part` and `families`: applies the families'
  files, writes the learning report). A failing gate fails `families`, so nothing is committed. One price is read, the
  stand-in's (R-904): `families.sh model` and `cases.py winmodel-series` stay in the code for a big batch.
- Inputs: `pick`, `months`, `add_batch` (its default is yes: no for a rebuild on the same matches), `note`,
  `rebuild_forensics`, `trial` (yes: the families' jobs alone, `read` to `families`, from the chosen branch, nothing fetched or committed; its
  words, files, win chance and the site's cards and rows in the artifact `families`, kept 7 days, and on the branch
  `trial-output`; "new readings": the same after a change that moves plays, the digest made again), `runner`. The
  per-match stage (`shard`) runs on sixteen machines.
- The same run in a chat: `tools/golden/families.sh run <work dir> <out dir> <main's review key> [workers]`
  (`FAMILIES_KEEP_PLAYS=1`, `FAMILIES_DEV=1`, `FAMILIES_PARALLEL=1` with 16 GB); `cases.py winchance` apart, for the
  match report. About 85 minutes on 2 cores as it was measured, with the machine to itself (less now: the range of a
  difference, which the execution report asks for some 12,000 times, is seven times faster to the same digits;
  `tools/golden/num_range_check.py` holds it against the way it was first written). The steps GitHub's machines run,
  for a chat that wants one of them: `families.sh read | plays | reports | finish` (the script's own head).

## A training round (from rulings to data)
- One bundled engine change, then one rebuild compared with the reading before it (R-322); no engine change between
  training chunks. No more matches are trained until the engine is ready (R-570); before the first training run after
  the engine is built, his list of R-398.
- After a batch: the learning report explained to him in words, with match moments: the honest test of the win model,
  every family's held-out test (on the stand-in's prices, R-904), and the execution reading's checks, across all of them and favouring the
  detailed ones. His corrections go in `data/model_corrections.json` with his reason.
- At every batch's report: what waits, and whether its line is crossed (R-867; REDESIGN.md, "What waits").

## Answer exemplars
These set the kind of answer the engine must produce: the event, the measured causes in order, and "why, in short".
1. **Behind on flags** (Book v TFS, a9fa1ae1, 4:05 to 5:15; TFS +78 s to -73 s): TFS held the stand with its runner
   waiting (correct); Book capped 5 s before TFS's boost and put 6 players on the stand within 6 s; TFS fought 8v8 at the
   stand to force the cap into double hammer. TFS's 8 Monk took 666 damage, all from attacks (Hammer B 630, 3
   knockdowns: Hammer Bash, Coward, Hammer Bash; Deep Wound twice); one prot was cast on him (7 Monk Guardian, interrupted
   by Power Spike) while the Prot's Guardian and Shielding Hands were ready and in range (the Prot was casting on the AoB
   dervish and itself); Aura of Stability had ended 12 s before the first knockdown and was not recast. TFS's damage was
   about 32 per second (below the median of 37) against Book's 120 (above the 90th percentile), so Book could stand on
   the stand freely. The Ritualist then died with the flag; the cascade lost three more and the flag lead.
2. **8 Monk death** (RJT v RACK, eea5ba87, 4:01): alone as the only healer in a 3v3 split defence in his own base (allied
   healers 4,800 away; nearest enemy about 220, below the median 8 monk distance of about 500); the Ranger, 300 away,
   crippled him (3:43) and dazed him (3:45, Concussion Shot) while he was on his shield set; 7 of his 9 casts came while
   Dazed and 4 were interrupted (Concussion Shot, Power Spike, Complicate, Savage Shot), far above the 8 monk norm; half
   the damage ignored armor, so his Guardians could act on only about half of it; his own Dismiss Condition never
   removed the Daze; neither attacker was snared, blinded, interrupted or knocked down (the AoB dervish was beside the
   Ranger, hitting it); he died one second after the res.
3. **Power play without a kill** (True v One, f34cb3a9, 11:21): 7v3 at the stand for 50 s; One's group gave ground and
   joined its others; True dealt 18 damage per second (below the 20th percentile) spread over four targets; One healed
   56 per second and cast Aura of Stability three times against True's hammer.
4. **Spike survived** (Team v push, 2df9b7fd, 11:38): five Word of Censure over 1.5 s and Bane Signets 3 s later (spread
   3.0 s against a median 1.1 s for spikes that killed); Spirit Bond was up 1.2 s before the first hit; Blessed Light,
   Aegis and a 440 Infuse followed.

## Flag ETA and response (the scoreboard, Denning, tactics `F1` to `F4`)
- The scoreboard's reading, kept as a source; the families read flag position from the tally of "The reading"
  (R-408).
- Up on flags = the better position to get a boost and to run, not the team that capped last.
- ETA to capture: carrying = distance to the stand / 205 units per second; a dropped flag = the nearest runner's walk
  (270 u/s) plus the carry; at the spawn = the best runner's walk to the spawn (a dead runner waits for the res) plus Y
  (spawn to stand). Runners = players who carried in this match. Speeds measured on 24 matches (spawn to cap carries,
  median 41 s over ~8,400 units).
- Exchange: C (not holding) caps in ETA_C; holder H answers at max(ETA_H, ETA_C), so its response is the difference;
  C's next flag is Y away if a runner is waiting at its spawn (within 1,200, out of the main group, not trading damage
  for 10 s), else the walk back plus Y (2Y). Flag lead = enemy response minus own; up/down at 10 s.
- Accuracy on 279 real answers: median error -5 s, half within 15 s; the lead's sign matches the real exchange in
  152 of 200 clear cases. Answers 30 s+ slower than possible (56 of 279) are choices or obstruction, which is what
  `slower_than_possible_s` flags.
- Dropped flags are assumed to lie where they fell until the team picks one up again; a pickup far from the drop
  means it was returned to the spawn (taken as at once).
- gvg.report occasionally records a capture without the player (4 of 304 in 24 matches). Captures alternate, so it
  belongs to the team not holding; `Match._fix_flags` assigns it to that team's open carry. Before this fix the engine
  dropped those captures and misread who held the stand (e.g. [Men v HC C] 6:29 to 7:57).

## Death causes, the older reading (`fights.assess`, in order)
Kept as a description beside the forensics; the micro answer is the execution ledger and its checked kinds
(above). Distributions below are from the first 24 matches.
1. **Spike**: 450+ damage within 2 s on a target at 60%+ health (judged on prot timing, `X3`).
2. **Backline down**: a monk of the team is dead and the victim had no support in range (`K11`); "in a chain" when
   that monk died in the last 20 s.
3. **Outnumbered away from pit while up on flags**: enemy running, own team up on flags, own runner not carrying, the
   victim not on flag duty, no support, on the backside or stand (minor mistake, `F6`, `F7`).
4. **Fight during a forced flag run**: enemy running, own team not up on flags, no support (`F5`, `F11`).
5. **Positioning** (no support in range): caught away from its group (2,000+ from its main group), overextended
   (1,000+ nearer the enemy pit than its main group on the enemy side), chased down while retreating, or out of range
   of its monks.
6. **Coordinated enemy pressure**: support in range and 2+ live monks under attack or knocked down (`M1`).
7. **Lack of support**: support in range, a monk free, no prots cast on the victim.
8. **Out-pressured despite support**: prots cast, one monk tied up. **Out-damaged despite prots**: backline free.
- Support in range = at least 2 live monks (1 for a monk victim) within cast range for 60% of the seconds they were
  alive in the 15 s before. Dead monks are counted as dead, never as out of range. Healing monks = slots 6 to 8 plus
  any monk without Word of Censure.
- Smaller mistakes graded basic, minor or acceptable (Daze beside a ranger, Aura of Stability not used, no defensive
  interrupts, peel on monks only); luck notes (quarter-second interrupts); a DP-stacking note when the victim's
  health was within one enemy spike.
- Verdicts follow the cause: great enemy play; mistake for positioning, lack of support and outnumbered while up on
  flags; note for the rest (a basic mistake makes it a mistake).
- Distribution on 24 matches (376 deaths): backline down 96, caught away from its group 58, out-pressured despite
  support 45, coordinated enemy pressure 45, spike 31, out of range of its monks 24, out-damaged despite prots 21,
  chased down while retreating 20, lack of support 19, forced flag run 12, outnumbered while up on flags 3,
  overextended 2. Fights: 176, of which 45 wipes.

## Where things are stored
- **Process = code** in `tools/replay_analysis/` (the engine; every file there is in the measurement cache key) and
  `tools/golden/` (the tests and report tools; no cache key). Thresholds live in `common.py`.
- **The hall**: `data/maps/labels/<map id>.json` (Denning's, saved by the site), `data/maps/outline/`, 
  `data/maps/hall_features.json`, `data/benchmarks/footmen_reach.json`,
  `data/benchmarks/archer_posts.json` (which labelled post each archer stands at, by the game's own number of him, R-1226).
- **A full run's plays** (`moments.py all`): near a gigabyte, not kept; its digest is `data/model/plays_digest.json`.
- **The reports of a full run** (`data/model/*_cases.json`, `flag_ladder.json`, `families_run.json`): on the engine
  branch until the merge, then main.
- **His marks**: `data/model/review_key.json`, `dev_set.json`, `game_reviews.json`, the Game review's other views
  (`flag_cards.json`, `execution_rows.json`, `lord_rows.json`): written on main only.
- **The execution lists**: `data/model/interrupt_worth.json` and `skill_tags.json`, one list with EXECUTION.md's.
- **The match report**: one file a counted match on the `reports` branch (`tools/report/export.py`).
- **Principles**: `knowledge/tactics.md`, ids cited by findings and cards. **Commentary**: `data/lineup/` (paraphrased
  statements only).

## Known limits
- Fits from the model library (interpret) can differ in the last digits between processor types: read differences of
  that size between reports as noise (`tools/golden/reports_differ.py` measures it); `data/model/reports/timings.json`
  records the processor.
- Energy is gvg.report's estimate with bounds, not a record; every counted match has one since the line moved to
  6 September (R-864), and a stored match without one reads blank (R-672). Positions
  about once a second. No NPC positions or health beyond gvg.report's Lord record. Intent and what a player is looking
  at are never in the data: a call is read from where players go, and a run or split is told once committed (R-562).
- The win model is fitted on the trained matches that are usable (each run's report gives the count): a match with no
  held-out win model keeps the stand-in's price, and every run says how many positions that is.
- A reading is a reading, not advice, until its scenario's held-out test shows a gain; many tests read "too few" at
  today's 521 matches.
- Builds come in only as properties (R-539): a matchup effect not carried by those properties is not seen.

## Roles and positions
- Roles come from each player's build and party slot (`replaylib.Match.roles`). Positions are labelled relative to the
  player's own team: backside, push side, base, enemy base, stand.
- Position jumps from Aura of Displacement are real: the caster Shadow Steps to the target, then returns when they stop
  maintaining it.
- Pit position comes from players hitting the Lord, else the knights and Bodyguard, else the res shrine.

## Kills and timing
- "After time": within 15 s after an even 2-minute mark.
- Spike anchors (`X1`, `X2`): 550 armor ignoring in 0.35 s or more than the target's health in 0.35 s is not saveable;
  400 armor respecting in 0.6 s on a shield set should be survivable (`report.py spikes`).
- Spike catching per team (`report.py catches`): enemy bursts (3+ attackers, 250+ in 2 s) killed, saved with a prot,
  or survived without one, with prot timing.

## Monks, mesmers and comms
- Monk spacing, fakes (cancelled casts not caused by an interrupt), time dazed, peel, weapon sets as before
  (`fights.monks`, `report.py`).
- Comms and commentary: line up transcript times with match time using two or three anchors (kills, caps, boosts);
  check every claim against the data; store paraphrased events only, never transcripts (public repo).
