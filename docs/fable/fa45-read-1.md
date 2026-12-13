# Fable Analysis 45, read 1: round 8's batch of five steps, what goes into the build now, and the next steps (12 Dec, night)

Nothing built, nothing on GitHub. Main at dec03f5b.

**The three things that matter most:**
1. **Four of the five steps hold, and everything that holds can be joined tonight.** Every branch that holds sits on one base (`r8-label`), each changes a different file, and main's engine has not moved since they were cut. So the join is one clean step, and the round's trial can follow it at once. That is the answer to "not many things have gone into the build recently": he is right, and nothing has been stopping it but the wait for the name.
2. **The name step did not hold, for the second time, and is not built a third time.** The engine's splits stay as they are on `r8-label`, which agrees with 317 of his 322 marked rows. His order of the name is kept as a stored word. This is Fable Analysis 44's finding and I checked it against the hand-in: it stands.
3. **Nothing in this read needs an answer from him.** Three things are said to him (section 6), each his to overrule. The two questions of Fable Analysis 44 were ours to settle, not his.

## 0. Was the question to him the right one?

**No.** His answer: "I have no idea what is best approach. I have no need to use the engine so I don't see why we shouldn't keep building some more steps. I feels like not many things have gone into the build recently."

- **"I have no idea what is best approach."** Both questions asked him to choose how the work is run: when a round ends, and which of the engine's two stores of a game (its plays, or its record of decisions) the next round works on. Neither is a question about Guild Wars. By his own rule (R-899) the order of work is Claude's to decide and list; what goes to him is GvG. Question 1 also repeated a question he had answered the same day (R-1135: "I don't really see a need to close it yet").
- **What he did say, twice now, is one thing:** do not stop the building to close a round on his account. He does not use the engine yet, so there is no reason to pause for his marking.
- **And one fair complaint:** nothing from round 8 is in the build. Every step is on its own branch, read by nothing, or stopped. Fourteen `r8-` branches are on GitHub and main's engine is still round 7.

**So the two questions are settled here, as his words allow:**
- *How round 8 ends:* it is joined and tried now, on what holds, and lands on main. Nothing is asked of him for it: no marking, no Train batch. Building goes on the same hour. (This is none of Fable Analysis 44's a, b or c: it is b's join without b's stop.)
- *What comes next:* more steps, as he says. Section 4 lists them, and section 6 says in GvG terms what they are for, so that he can strike any.

## 1. The five steps: does each hold?

| Step | Asked of it (`fa43-read-1.md`) | Result | Holds? |
|---|---|---|---|
| 1. The name with the join (`moments.py`, `r8-name3` 84260e71) | The four Dz v Team rows and Men v RACK 12:48 pass again; no passing row fails; the lost table lines come back | 303 pass, 19 fail (`r8-label`: 317 and 5). None of the five rows came back. Six rows that passed now fail. 248 of 275 table lines (`r8-label`: 253). Set 6 card 9 lost (12 of 16). The builder stopped and mended nothing, as told. | **No.** Joins nothing. |
| 2. The defence label's two mends (`jobs.py`, `r8-defend` 2427ac66) | Plays as `r8-label`; cards 8, 10, 11 and 12's Hammer met; the eleven met before stay met; a print for card 9 | Plays the same (0 changed). 317 and 5. Twelve of fifteen cards met. Cards 8, 11, 12 now met. Card 3, met before, is lost; cards 9 and 10 still not met. Card 9's print is in: the two measures agree. | **Yes, as a stored label.** Three cards named (section 2). |
| 3. The setups, the Mind line, the trebuchet (`execution.py`, `r8-setups` 434fd1d9) | Plays the same; Chest Thumper's 34 become "on, by Sundering Weapon" or are printed; `missed` hardly moves; the two other shapes printed; the trebuchet by print | Plays the same. 317 and 5. His words hold in the data: with Sundering Weapon on the attacker, 96 Deep Wounds against 11 none. "Not told" fell from 96 to 5. `missed` 51 to 47. No game holds the other two shapes. Work v meow gives 2:42.6 and 7:50.9; 33 deaths in 15 games. | **Yes.** |
| 4. The NPC group mend, the sentinels (`npcpower.py`, `r8-npcpower` 757a4ce6) | Plays the same; facts 2 and 8 no longer read slow; the middle ratio near 1; the sentinel table by print; the raw-record check | Plays the same. 317 and 5. Fact 2 from 1.97 to 1.13, fact 8 from 2.17 to 1.40. Middle ratio 0.92 to 1.03 by kind. The print agrees game by game (18, 2, 15). The four never-hit casters are not fighting sentinels. | **Yes for the group mend. The sentinels hold as a print with one named fault** (section 2). |
| 5. The key (data on main, 2ea4cc14) | Four checks trimmed; card 5 in his words; the four unwatchable games looked at | Done. 317 and 5 kept. Tolkano has no replay for the four games. His word since: treat them as normal, he just cannot mark them. | **Yes.** Closed. |

**Two things the hand-ins did out of order, and whether it matters.** Steps 3 and 4 each held two jobs in one file, and both builders built the second before handing in the first. In both, the checks on the 82 games cover both jobs together and no play moved, and neither second job can touch a development game (none is on Warrior's Isle or Burning Isle). So the first job is proven. It is still a fault of how the step was run: one commit holds three things in step 3.

## 2. What each fault needs

**The name (step 1). Not a builder's mend, and no new design. It leaves the plays.**

What the two failures are, in GvG terms:
- *Dz v Team 3:34* (Tolkano https://tolkano.com/match/1788982635129939 at 3:35): Team's 7 Monk, Hammer and Ritualist stand at Dz's back door for 10 seconds, then the 7 Monk steps off the door and dies. The join is right for those 10 seconds. The engine only changes who it calls the main team when the new answer lasts 12 seconds, so nothing changes.
- *RACK v hdm from 1:08 and Men v NwAy from 1:06* (replay https://gvg.report/report/c19f13e3-7c93-5ea8-ae4c-16f2d75104da#map at 1:06): five players with the 7 Monk push into the enemy's base while the Prot and 8 Monk stand behind them as their back line. He marked both as a main team holding the other team in its base. The join's two conditions are both met, so the engine calls the five a split.

Why no fourth build:
- **Each failure asks for another clause** (how long a join lasts once the monk steps off the door; how many players may go with him). The second is easy to write: "fewer go with the 7 Monk than stay with the Prot and 8 Monk". I did not send it to be built, because it is the same move as the last three: a rule drawn from the plays in front of us, which then meets plays he has also marked. DIRECTION names this as the pattern not to repeat, and it has now stopped twice in one round.
- **His own words, four times:** it "doesn't really matter" (17 November); "The wording doesn't matter in particular" (8 December); "we are really getting stuck up on this mainteam thing when the important thing is recognizing the different fights" (12 December); and on set 6 he twice declined to name a main team at all.
- **What a report loses if it is left:** in about three stretches a game, under 6% of a game, the engine's word for "the main team" differs from his order. The players, the places and the fights are the same in both.
- **His rulings on the name are not lost.** R-1127, R-1131 to R-1133, R-1136, R-1138 to R-1140 and R-1142 stay in the key and the table as tests of the word. The rewritten HC v cope rows (R-1138) and Men v RACK 12:48 pass on `r8-label` as it is; it is the name step that fails them.

What is done with it: `r8-name`, `r8-name2`, `r8-name3` and `r8-cut` are kept on GitHub and join nothing. The hand-in's undone prints (the slot check of cards 4 and 9, L092's "none", the HC v cope rows) are dropped with it: they explain a build that is not going in.

**The defence label's three cards (step 2). One print first; the label joins as it is.**

Fable Analysis 44 feared two of his marks read one shape two ways (card 3 against cards 8 and 10) and that it must go back to him. I checked the cards' own lists against the label's print. It need not go to him:
- **Card 3** (Men v hold 10:40 to 11:10, replay https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map at 10:40). His mark is not a set-5 mark: it comes from set 4 card 8, where he named hold's 7 Monk, Prot and Water Ele. The card's own list has the Prot within casting range of Men's split from **11:02**, for 9 seconds. The engine's record of that split ends at **11:04**. So the Prot gets two readings, a stay needs 12 seconds, and he is dropped. He does come into range; the engine stops looking too early. (The hand-in's "never within casting range" is true only up to 11:00.) The same list has hold's Earth Ele and Mesmer in range for 12 and 15 seconds, and he did not name them, so "everyone in range" is not his rule either.
- **Card 9** (Men v RACK 3:42, Tolkano https://tolkano.com/match/1793648539626584 at 3:42): Men's 8 Monk is within casting range of RACK's Ranger for one second, 3:57, an odd second; the label reads even seconds.
- **Card 10** (HC v cope 0:46, replay https://gvg.report/report/3d0f3fc5-d078-50f8-adfa-ba7becc95a8a#map at 0:46): cope's 7 Monk is within casting range of HC's Ranger at 0:50 and 0:52, standing among three of HC's other players, and never hits or casts on him.
- **What the three share:** a monk who supports the defenders and himself comes within casting range of the split only briefly (1 to 9 seconds). What the two extra monks of card 8 and the 8 Monk of card 10 share, whom he did not name: they never come within casting range at all. That is a candidate reading ("a monk standing with or healing the defenders counts once he has himself been within casting range of the split, at any second"). **It is a candidate, not a design: nothing is built from it until a print shows what it does on all fifteen cards** (section 4, step C).
- The label joins now as a stored fact, twelve of fifteen, with the three named.

**The setups (step 3). Nothing to mend in the step. One fault found in passing, a builder's mend.**
- `execution.deaths` stops on a December game (RV v GW크, cb05c240): a Death Pact Signet whose caster is not among the players the engine knows. It is in code older than this round. No run reads that game yet (R-901), so it stops nothing today; it would stop the first run after a Train batch takes the game in. **Opus builder, `execution.py`:** print who that caster is in the raw record first (a henchman, a player seen late, or a fault in the roles), then mend at that root. It must not become a silent skip (R-460).
- The 23 Chest Thumpers left as "setup off, Deep Wound came": on teams whose Cracked Armor comes from Weaken Armor, another attacker's Deep Wound lands 0.1 to 0.2 s before the Paragon's hit. The builder added no rule, rightly. They stay printed, not mended.
- "The last hit" of a trebuchet death rests on the lever's row, not the death's recap, and is "not told" where there is none (4 of 33). Sound as built; `alone` and `enough` are stored beside it.

**The NPC group and the sentinels (step 4). Three builder's mends in `npcpower.py`, none a design question for him.**
1. *A sentinel's start.* Its start is read as the killing team's first hit on it in the whole match. At 戦戦戦戦 v RACK a sentinel is first hit at 2:18 and dies at 4:17, so three players are charged 355 seconds "away from the main team" though they were not on it throughout. **The mend:** the kill is read in stretches by the rule the other NPC kills already use (hits no more than 5 s apart). The time it cost the main team (R-1143: "looses a bit of time from mainteam") is the seconds of those stretches, summed. The first hit of the match is kept beside it. A finish just before 8:00 keeps its own test. No new threshold (R-465).
2. *Which sentinel guards whose back path.* Not read: the count is "of two, how many are dead". The two fighting sentinels' places are in his own hall labels (`data/maps/labels/167.json`, the two "Flame sentinel" points). **The mend:** each kill is given its point from where its hitters stood, and each point its base from the label. A split out the back door is then read against the sentinel on its own path.
3. *The kill and the split as one movement.* At RACK v OG 0:27 the four players who "split by the back door" are the four who kill the sentinel on the way. **The mend:** where a back-door split's own players killed the sentinel inside that split, the row says so ("killed it on the way out"), apart from a split that left after another group had cleared the path.
- *Also, before any play reads the rebuilt benchmark:* each kill weighs the same in a class's usual rate, so a smiting monk alone on an NPC reads 38 to 49 damage a second from many short kills. **A print, not a mend yet:** each class's rate by kill (as now) beside its rate by time (all damage over all seconds), with the middle ratio by kind for both. The plays still read the old benchmark, so nothing moves meanwhile.

## 3. What goes into the build, and when

**Now, in one step (Opus, no Fable needed): the join.** Branch `round-8`, cut from `r8-label` c4f54856, with main merged in first.

| Joined | Commit | File | What a report gains from it |
|---|---|---|---|
| `r8-label` (holds `r8-join`: the push and place faults he marked, the facts at a death; and the monks on a fight, the name as a stored word) | c4f54856 | several | The push on a flagger and the place of a fight as he marked them on set 4; at a death, NPC damage over its 20 s and whether a monk was in range |
| `r8-defend` | 2427ac66 | `jobs.py` | Who answered a split, by his set-5 marks (stored; twelve of fifteen cards) |
| `r8-setups` | 434fd1d9 | `execution.py` | On a spike that did not kill: which skill's setup was missing (Chest Thumper by Sundering Weapon, the Mind skills); on Warrior's Isle, a death the trebuchet made or helped |
| `r8-flagdrop` | 9f3e8b3c | `flagstate.py` | A flag put down: handed on, or left lying, and for how long |
| `r8-npcpower` | 757a4ce6 | `npcpower.py`, one line of `moments.py` | An NPC kill against how fast such a group usually kills one; on Burning Isle, the sentinel kills |
| `r8-table` | bd417a58 | `data/model/cut_table.json`, `tools/golden/cut_table.py` | The 275 lines of his marks on who is away, as a standing test |

Checked by me from git: every branch above has `r8-label` as an ancestor; no two change the same file but for the one hook line in `moments.py`; and main has changed nothing under `tools/` or `assets/` since the branches' base (76d55230). So no merge should conflict.

**The join must show:** the 82 games with 0 errors (Python 3.14); `compare.py` against `r8-label`'s run: 7,040 plays, 0 changed, gone or new; 317 Classic pass and the same five fail, on main's key at its newest commit, named; the record's only new keys are `defence_label`, `came`, `setups`, `figures.setups`, `trebuchet`, `npc_deaths` and the flag drop's. `r8-defend` carries two document files that describe the stay before tonight's mend: the joiner corrects that paragraph ("a stay begins with an `engaged` or `hit` reading") in the same step.

**Then, the same session or the next (Opus):** the readability test with the model page before and after; one trial on GitHub, from `round-8`. If it passes, round 8 lands on main in one piece (R-898).

**What is not in it, and why:**
- *No Train batch.* HANDOFF and R-1055 say the price of record is untouched until the one fit. I read the workflow's own notes: a trial fits nothing; a run that takes matches in is a kept run. I did not trace whether such a run can leave the price as it is, so it is not promised here. The 111 fetched games wait, and the readers for Warrior's Isle and Burning Isle stay checked by print.
- *No marking asked of him.* The checkpoint's short lists (five setups, five flag drops, five NPC kills after the mend) are kept for when he wants them.
- *The defence put into the plays.* It moves plays, so it is tried on its own branch after the join (section 4, step F), and lands with the next piece if it holds.

**When things go in from here on.** Each batch of steps is joined as soon as it holds, onto one branch, and that branch is tried and landed when it has something a report gains. No step waits for another that has stopped.

## 4. The next steps: what, in which order, on which file, by whom

**All Opus. No Fable builder is needed for any of them:** each is specified to the line, is a print, or moves no play. Step F moves plays but is one named swap with a stop; if it stops it comes back, it is not mended.

**At once, seven sessions, no two on one file:**

| Step | What | File | Branch | Cut from | Waits on |
|---|---|---|---|---|---|
| A | The join of section 3, then the readability test and the trial | merge only | `round-8` | `r8-label` c4f54856 | nothing |
| B | Print: the engine's stored decisions set beside his 33 commentary calls in HC v Men | none (outside the repository) | none | the frozen run of that game | nothing |
| C | Print: the three unmet defender cards second by second, and the candidate of section 2 on all fifteen | none | none | `r8-defend`'s run | nothing |
| D | The sentinels' three mends and the benchmark print | `npcpower.py` | `r9-npc` | `r8-npcpower` 757a4ce6 | nothing |
| E | The Death Pact Signet stop | `execution.py` | `r9-exec` | `r8-setups` 434fd1d9 | nothing |
| F | Who defends a split, put into the plays | `jobs.py` | `r9-defence` | `r8-defend` 2427ac66 | nothing; uses C's print if it is in first |
| G | Two counts: a team dividing; the Lord push | none | none | `r8-label`'s run | nothing |

**What each must show.**

- **B. The decision record against his commentary** (https://gvg.report/report/029c0e7c-f732-5f44-ab2d-b41a6cd0b2d7#map; his calls are in `data/commentary/denning_calls_hc_v_men.json`). For each of his 33 calls: the stored decision of that team nearest that second, its kind and window; whether the team is the one he meant; whether its window covers what he described; the numbers it stores in each fight beside what he said of them; and, where there is none, what kind would have held it. Fable Analysis 44 counted 13 of the 20 calls the report missed by time and kind only. This print is the first test of the thing he asked for on 7 December ("the decisions that create these situations ... are shown"). What a report gains: it says which of his calls the engine can already tell as a decision, and which kinds are missing.
- **C. The defender cards.** For card 3's Prot (10:40 to 11:10), card 9's 8 Monk (3:42 to 4:12) and card 10's 7 Monk (0:46 to 1:16), every second: distance to the nearest living split player, whether he stands among three or more of the attackers' other players, the label's kind, and where the split's record ends. Then for all fifteen cards, the defenders given by the candidate ("a run of readings is a stay if the player himself is within casting range of a split player at any second of it") beside his marks and beside tonight's label. Count only. If it meets more than twelve and loses none, it comes to the next read as a mend; if not, the three stay known misses.
- **D.** Section 2's three mends, the print over the 35 December games again (18 in the opening, 2 mid-game, 15 none must hold; 戦戦戦戦 v RACK's long kill read in stretches), and the benchmark's two rates side by side. Plays the same on the 82 games.
- **E.** The print of who the caster is, then the mend; that game read through `execution.deaths` without a stop; plays the same on the 82 games.
- **F. The defence into the plays.** In `split_plays`, a split's defenders at each reading are the label's (`defence(...)["on"]`), in place of its own reading; `set out` and `stood at home` before a stay are "coming", as the card test reads them. Everything else as it is. **Must hold:** the five failing Classic rows (f1-45cf-11, f1-572c-23, f1-d492-64, f1-3d0f-13, f1-15a2-24) pass; no row that passes on `r8-label` fails; no table line `r8-label` meets is lost; the twelve cards stay met. **The stop:** any other Classic row failing or a table line lost: nothing mended, back with its print and with `compare.py`'s counts by kind of play. **One build.** If it stops, the label stays stored beside the plays and the five rows are named as known. I have not read `split_plays` past the label; the builder says in its hand-in every place the old reading of defenders is used. What a report gains: "who answered the split" told as he marks it, and the count of defenders a split's fight is judged on.
- **G. Two counts on the 82 games, read-only.**
  - *A team dividing:* every stretch of 30 s or more in which a team is not together (all but two in one part), with its parts, their places and their monks. How many of the 469 stored splits lie inside one such stretch; how many such stretches hold no stored split; the ten longest of those, with link and time.
  - *The Lord push:* every stored push on a Lord, with its start and end; for each team, second by second, where its flag is (run, held, on the ground), who hits the Lord and who hits players, and who leaves the pit and comes back. How many pushes lie under a "split" record longer than three minutes (in HC v Men, HC's four with the 7 Monk are one "split" from 17:01 to 28:01). His five calls there (22:11, 24:19, 25:24, 26:32 and the flags given up) beside the print.

**Then, one wake of Fable Analysis** (this session if its size allows, else a fresh one from this file), with B to G's hand-ins and the trial's result together. From it:
1. F joins if it held; C's mend if it counted out; D and E join. That is the second piece into the build.
2. From B and G: the design of what the decision record lacks (the choices inside a Lord push; a team dividing told by its parts and places, whatever each part is called). New kinds of decision are his to allow (R-899), so that design goes to him once, in GvG terms, before any is built. One file, `decisions.py`, one builder at a time.
3. "What teams usually get" stored on each decision, from the trial's tables (`killrate.py` holds the rate; the decision record does not store it yet).
4. Why the monk was not there, at a death with no monk in range: what the nearest monk did in the ten seconds before (his rule of thumb of 12 December is the test). `execution.py`, after E.

**Not in the order, with the reason:**
- The name in the plays; the cut of a split by place (R-1134); two doors, two splits (R-1124 (1)); a fight that moves into a pit. None is dropped for good by this read. Each comes back only with a count that shows what a report loses without it. The purpose of R-1134 (a divided team told by where its parts are) is met in the decision record, step 2 above, where it moves no play he has marked.
- A second commentary from him: after B is read, as HANDOFF already says.

## 5. Decided by Claude in this read (his to overrule, R-899)

- The name step is not built again; the plays keep `r8-label`'s reading; his order stays a stored word.
- Round 8 is joined and tried now and lands on what holds. No marking is asked and no Train batch is run for it. R-1135 ("keep working on this round, I don't really see a need to close it yet") is read as "do not stop the building", which this keeps: steps B to G start beside the join, not after it.
- The steps after the join carry `r9-` branch names. Whether they are called round 8's second piece or round 9 changes nothing in the work. His standing word to build was renewed for round 8; his answer of 12 December ("I don't see why we shouldn't keep building some more steps") is read as covering the steps of section 4. The co-ordinator says so when it relays this.
- Every step in section 4 goes to Opus. The three Fable builders of this batch were not needed for steps 2 and 3, which were specified to the line.
- Card 3 against cards 8 and 10 does not go to him: the print shows a split record that ends early, not two marks that disagree.
- The unwatchable games' cards are closed by his word; nothing more is looked at.
- The undone prints of the name step are dropped.

## 6. For Denning

**Nothing to answer.** Three things said, each his to overrule in a line.

**1. What goes into the build tonight.** Everything from round 8 that holds is joined and tried: the push and place faults he marked on set 4; the facts at a death (NPC damage, a monk out of range); who answers a split, by his set-5 marks, stored beside each split; which skill's setup was missing on a spike that did not kill, with Chest Thumper read by Sundering Weapon as he said; flags handed on or left lying; how fast a group kills an NPC against what is usual; and, for when those games are taken in, the trebuchet's kills on Warrior's Isle and the sentinel kills on Burning Isle. No marking is asked of him for it.

**2. The main team.** The work on which part of a divided team is "the main team" stops. The last build (the 7 Monk joining a split, R-1139) was right at Men v RACK 12:32 and wrong in two games where five players with the 7 Monk push into the enemy's base with the Prot and 8 Monk behind them, which he marked as a main team holding the other team in. The engine keeps telling splits as it does now (317 of his 322 rows). His order of the name is kept as a word beside each play, for when the report's words are worked on.

**3. What is built next, and what each is for.**
- Who answers a split goes from a stored fact into the plays themselves, tested on his fifteen cards and the five rows that still fail.
- The engine's record of each decision (every flag run, stay, split and answer, with the numbers in each fight) is set beside his commentary of HC v Men, call by call. That record is the thing he asked for on 7 December, and it has never been checked against him.
- Two counts for what that record lacks: the choices inside a Lord push (giving up the flags, who goes on the Lord, stepping out of the pit), and a team dividing told by where its parts are. If these need new kinds of decision, that list comes to him once before it is built.
- The Burning Isle sentinels by his words (R-1143): what a kill cost the main team in seconds, and whether a split then went out the back before 8:00, on the path that sentinel guards.

## 7. Not checked

- I ran no engine build and no print of my own. The card 3 finding is from the card's own list (`r8-defenders-set/rows.json`: the Prot first in range at 11:02, 9 s) set beside the label's print (the record ends 11:04) and the label's code (a stay needs 12 s). Step C's print is what proves it.
- That the join has no conflict is from the list of files each branch changes, not from a merge.
- Whether a Train batch that takes matches in can leave the price of record as it is (R-1055). An Opus builder reads `batch.py` and the workflow and says, before his word for a batch is ever asked.
- The candidate reading for the three cards was run on nothing. It is drawn from five players on three cards.
- `split_plays` beyond the label's own function: not read. Step F's size (Fable Analysis 44: about 2,400 plays moved) is not my count.
- His commentary itself: not opened. Step B's builder reads the stored calls.
- Tolkano links are given where a hand-in or read held one; RACK v hdm, Men v NwAy, Men v hold and HC v cope carry the gvg.report replay only. None of these moments is put to him to judge here.
- Fable Analysis 44's proposed new column of the grid ("read by") and the rewrite of PLAN section 8 and DIRECTION's State: not written in this read. They want the trial's result first, so that the page describes what is on main.
- No cold read of this by a second Fable session.
