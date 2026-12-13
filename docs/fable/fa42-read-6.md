# Fable Analysis 42, read 6: what to start now, in parallel (12 Dec)

Nothing built, nothing on GitHub. Read from main 1e4af0fd: PLAN section 12, the Lord record's code (`extras.py`, `replay_extras.mjs`, `jobs.py`), ENGINE_NOTES on the Lord push, `data/matches/` and the replays index. No engine run. No question for Denning.

## 1. Aggressiveness: he is right, nothing is to be built

**What gvg.report measures.** Its Lord damage record gives each team's aggressiveness score and the four parts it is made of: damage to the enemy Lord; 30 for each attack on him missed through Blind and for a Blind put on him; less 50 for each enchantment or weapon spell on the team's own Lord, 300 with Entourage up (R-634). It also gives every event behind the score with its second, its caster, its skill and its cost, and each Lord's health.

**What the engine already reads.** All of it, since 24 November (R-632, R-635): `Extras.lord_record()` gives aggressiveness by the second for each team; the score rebuilt from the events agrees with gvg.report's own within 5 in every stored match (the notes' figure; not rerun by me). The Lord push play carries both teams' aggressiveness when the push is sent and at the end; every position carries the aggressiveness lead and it is one of the seven prices.

**What the grid's row meant.** Not a score of our own. It asked for the score's parts to be laid on the Lord push play by player (who enchanted his own Lord and what it cost; which attackers were Blind) so a report sentence could say it (R-917). That is a copy of gvg.report's events onto a play, for wording, and wording is not built this round.

**The one thing gvg.report does not say:** who put the Blind or Blurred Vision on the attacker, and whether his team had a removal ready. That is the defence's good play in R-917's account. It is a small execution fact and it is only of use to the same sentence.

**So:** dropped from group 1. The grid's row should read "measured by gvg.report and read by the engine; the parts by player wait for the report's wording (group 3)". No builder.

## 2. What to start now

Four jobs, each on its own branch from `r8-label` c4f54856, each in one file that nothing running touches (step 5 is in `jobs.py`; the cut and the readers' step will be in `moments.py`, `jobs.py` and `story.py`).

| Job | Grid row (PLAN 12) | Builder | File | What is stored, read by nothing |
|---|---|---|---|---|
| **A. Spike setups** | "Kill attempts: the setups of the spike's skills (tier 1)", then "A play's figures: setups, Spell Breaker, interrupts (tier 3)" | one Fable builder, two steps on one branch `r8-setups` | `execution.py` only | step 1: on every kill attempt, each setup its spike wanted (on the target, or on the caster himself, R-918), and whether it was up when the spike's skills landed (R-911, R-915; Opus's draft `docs/opus/execution-round2-draft.md` is the specification). Step 2: each team's figures over a play: setups met of wanted, Spell Breaker up of the seconds it was wanted, interrupts landed of tried |
| **B. A flag dropped, handed on or left lying** | "A flag handed on, dropped or left lying" (its execution column) | one Opus builder, `r8-flagdrop` | `flagstate.py` only | per drop: whose flag, who dropped it and why (he died, he dropped it, he handed it on), the seconds it lay, who picked it up, whether the flag was lost (returned, or the other team capped in those seconds). From gvg.report's flag objects (R-481). The label "dropped to answer a split" is left out: it needs the cut |
| **C. NPCs killed fast or slow** | "A split or a push: how fast NPCs fell against what its bars usually take" | one Opus builder, `r8-npcpower` | `npcpower.py` only | first the benchmark rebuilt (the notes say it was not rebuilt after the monks' kinds changed: 57 monk-games moved). Then per NPC death: who damaged it, the seconds from its first hit to its death, the seconds those bars usually take, and the ratio. Stored by NPC death, not by play, so it does not wait on who is on a split |
| **D. Warrior's Isle and Burning Isle: what the record holds** | "The opening: the errands of Warrior's Isle and Burning Isle" | one Opus builder, print only | none in the repository | section 4 |

**What must hold for A, B and C, each:**
- the development set: 82 games, 0 errors;
- `compare.py` against r8-label: 7,040 plays, 0 changed, 0 gone, 0 new;
- `review.py score` with main's key: 322 pass, 0 fail;
- the record's key-by-key diff shows the job's new key and nothing else;
- for A also: `execution_rows.json` the same, and the execution reading's checks as before;
- a print with the hand-in: ten of the new facts, each with its replay link and time, for his eye at the checkpoint. I read them first.

**The stop, for each:** a play that moves, a Classic row that fails, or a need to touch `moments.py`, `jobs.py` or `story.py`: the builder stops and says which.

**Against R-900 (one Reading chat moves plays).** Only one chain moves plays, and it stays one at a time: step 5, then the readers' step, then the cut. A, B and C move no play by test, not by promise: the compare must show none. They are in the Reading lane's files, so they are built as its builder steps under one design (this read), and joined by the co-ordinator once, in one piece (R-898). Nothing reads the new keys until he has seen them (R-496).

**How the parallel branches stay safe:**
- one file each, and none is a file of the chain;
- no new `.py` in `tools/replay_analysis/`;
- builders write no section into `docs/ENGINE_NOTES.md`, `docs/DEFINITIONS.md` or CLAUDE.md's index on their branch: three branches taking "the next section number" would collide. Notes are handed in to the NOTES folder; the co-ordinator writes the sections at the join and gives the numbers then;
- the join is tested once more as a whole: the plays the same but for step 5's named keys, 322 and 0, every new key present.

**Spares used:** one Fable (A) and three Opus (B, C, D). With step 5 that is two Fable builders working; two Fable and two Opus stay free for the readers' step and the cut.

## 3. Group 2: its order after the cut, and what can be designed before

**A checkpoint comes first.** Every item of group 2 reads the new cut, and no kind of play is used downstream until he says it is ready (R-496). So the order is: the cut passes or stops; step 6; the checkpoint with the cut, step 5 and the facts of A to C on it; his marking; then group 2. If round 8 stays open through group 2 he would be building seven readings on a cut he has not seen on a report.

**The order after it, each reading what stands before it:**
1. **When a split left, and defenders chasing a split that has gone.** Reads the cut's end of a split and step 5's `came` ("the split left first").
2. **Step 6**, a fight that moves into a pit (before the checkpoint if the cut passes).
3. **NPCs balled** for a Dervish or warrior. Reads who is on the split and C's facts.
4. **The escape's path and half-running back.** Reads 1 and the stored space of a split (round 6, item 2b).
5. **A flag carried into a fight.** Reads the fights and B's facts.
6. **What each decision did to the numbers** (round 5, item 12; `decisions.py`, five known gaps). Reads everything above, the answer to a split from step 5, and the measured kill rate.
7. **Keeping eight.** Reads item 6's frame and the flag state by the second.

**Designed before the cut lands (by me, in the reads while the cut is built), so their builders start the day he has marked it:**
- item 1, once step 5 is handed in: step 5's function is fed the split's players, so the chase's design does not move with the cut;
- item 5, once B is handed in.
Not designed ahead: items 3, 4, 6 and 7. They rest on what the cut's records look like, and a design made on today's records would be made twice.

## 4. Warrior's Isle and Burning Isle

**What is stored today.** `data/matches/` holds 163 matches on Warrior's Isle (June and August) and 80 on Burning Isle (July), all before 6 September; 10 and 3 of them have a stored replay. None of these count (R-864). No match on either hall is in the files from September on, and there is no December file yet.

**How their matches are pulled, in order:**
1. "Update matches" brings the month's results into `data/matches/` (results only; strength and line-up ratings use every result).
2. The report ids on the two halls, played from 6 September on, go into `replays/requests.txt` on main; the "Fetch replays" workflow stores them on the `replays` branch with their extras file. This is fetching, not training (R-901): no run reads them, a trial included.
3. They count once a Train batch with `add_batch` = yes takes them in, at a checkpoint, at his word.
4. A game with a henchman is out (R-476, R-477: `integrity.py henchmen` after the fetch).

**Job D, now (print only):** on the 10 and 3 old stored replays, what the raw record holds of each errand (R-707: checked against the raw record before any reading is built on it). The old replays are used for the format only; no figure comes from them.
- Burning Isle (R-878: whether to kill the flame sentinels with most of the team at the start): are the sentinels agents in the replay, with places, health and deaths; who hits them and when; where the team's eight are in the first two minutes.
- Warrior's Isle (R-878: the repair kit decisions): is the kit an object in the record as flags are (the extras' flag objects, by type), who carries it, where it is used, and what in the record changes when it is used (a gate, an NPC).
- Both: whether the hall has its labels file in `data/maps/labels/` with the errand's places. Those files are his, saved from the site; a missing label goes on his list, it is not written by a builder.

**What the errands reading needs beyond that:** the hall's labels; Opus's specification (section 3.8 of his draft, written for Druid's Isle and Isle of Meditation, to be extended); new matches on the two halls fetched and then taken in; and, once D's print shows what a kit does in the record, his words on what the repair kit decisions are. That question waits for the print (every question is checked against one).

## 5. The standing check of earlier rulings

- **R-632, R-634, R-635, R-917:** aggressiveness is gvg.report's, read everywhere. Met. Only R-917's account by player is unbuilt, and it is wording.
- **R-900, R-898:** one chain moves plays; the rest are stored facts, joined in one piece. Kept by the tests in section 2.
- **R-496:** the reason a checkpoint stands between the cut and group 2.
- **R-897:** each job names its grid row (section 2's table).
- **R-901, R-864, R-476:** fetching the two halls' matches trains nothing; the old replays on them stay out of every figure.
- **R-924,** as amended by his word of 12 December (two halls now, two put off with the reminder filed).
- **R-923** gave the flag dropped or left lying to round 4 and **R-991** gave `npcpower` to round 3: both are taken up now as stored facts, which changes when, not what.
- **R-911, R-915, R-918:** the setups' rules, unchanged.
- **R-433:** `npcpower`'s kinds of bar; its benchmark is stale and is rebuilt first.
- **R-1135, R-1134:** round 8 open; the cut's chain as read 5 set it.

## 6. Not checked

- I ran nothing. The agreement of the rebuilt score with gvg.report's own is the notes' figure.
- I did not open `flagstate.py` or `npcpower.py`: that each job fits in its one file is the builder's first finding, and the stop covers it.
- Which month's rotation holds Warrior's Isle and Burning Isle, I did not look up.

## 7. Questions for Denning

None.
