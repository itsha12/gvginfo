# Fable Analysis 47, read 1: round 8's batch (steps A to G), the gate, what lands, and the next steps (13 Dec)

Nothing built, nothing on GitHub. Main at 6a1415b1. `round-8` at 94209039.

**The three things that matter most:**
1. **Round 8 is sound and can land once two things are done: the mend now running (step H) and the gate told the truth about five rows.** The join is clean on the 82 development games. The trial failed for two reasons that are both older than the join.
2. **The defence in the plays (step F) stopped, and the fault was the specification, not the builder.** Fable Analysis 45's words counted a player standing at home in the split's way as "coming". R-512 says he is defending. The next step on it is a count of four ways of reading it on all his examples. No build until that count is read.
3. **One question for him** (section 5): whether round 8 goes onto main while five of his marked rows on who defends a split are still read wrong. Only the landing waits on it. The trial and every next step go ahead.

## 1. Steps A to G: does each hold?

| Step | Asked of it (`fa45-read-1.md`, section 4) | Result | Holds? |
|---|---|---|---|
| A. The join, the trial, the readability test | Clean join; 82 games, 0 errors; 7,040 plays the same; 317 and 5; only the named new keys; then a trial | Join clean (six merges, no conflict). 0 errors, 7,040 the same once `came` and `defence_label` are set aside, 317 and 5. One key block more than listed (`figures`, from `r8-setups`' own job; no stray). **Trial 49060653224 failed** on two gates (section 2). Readability test not run, rightly. | **The join holds. The trial does not.** |
| B. The decision record beside his 33 calls in HC v Men | Call by call: team, kind, window, numbers | 12 held, 12 partly, 9 not held. Seven named faults in the record and four kinds it lacks. Run on main's engine (round 7). | **Yes, as a print.** Four calls where the record and his words disagree are not settled (section 4, step M). |
| C. The three unmet defender cards | Second by second; the candidate on all fifteen | The candidate meets the same 12 of 15 and gains none. Each of the three is lost on the 12 seconds a player needs to count (R-350). It also corrects two of Fable Analysis 45's own claims (card 3's Prot is in range for one second, 11:01, not nine; card 10's monk is not excluded, his stay is 8 s). | **Yes, as a print. The candidate is dropped.** Cards 3, 9 and 10 stay known misses. |
| D. The sentinels' three mends, the benchmark print | Three mends; the December print holds (18, 2, 15); plays the same | `r9-npc` 79ef63c7, `npcpower.py` only. Plays 0 changed, 317 and 5. 戦戦戦戦 v RACK's kill costs the main team 27.7 player-seconds, not 355.5. RACK v OG 0:27 reads "killed on the way out". 16 of 54 back-door splits killed the sentinel on the way, 35 found it cleared, 3 alive. | **Yes. Joins.** |
| E. The Death Pact Signet stop | Print who the caster's ally is, then mend | The ally is a henchman. The game is a henchman game, already on main's list, so no run ever reads it (R-476, R-477). No code change. | **Yes. Closed, nothing to join.** |
| F. Who defends a split, put into the plays | The five rows pass; no passing row fails; one build | **297 pass, 25 fail.** One of the five passes (Dz v Team). 21 rows that passed now fail. 2,387 plays changed, 1,191 gone, 1,551 new. The builder stopped and mended nothing, as told. | **No. Joins nothing.** `r9-defence` 809db62a kept as a stopped build. |
| G. Two counts: a team dividing; the Lord push | Counts on the 82 games, his five calls beside the print | A team is together 64% of its seconds. 473 stretches of 30 s or more divided; 146 hold no split of that team. Of 86 Lord pushes, 6 lie wholly under a long "split"; in about half, a player steps out of the enemy base and back; a flag lies on the ground a third of the time. His four Lord-push calls are all readable second by second and none is a decision in the record. | **Yes, as counts, with one gap** (below). |

**Three things the hand-ins leave open, and what each needs.**

- **F: why it failed.** Three of the 21 broken rows are R-512's own (Men v hold 0:48: "starts with 3 defending", Men's Hammer, Ranger and Ritualist 2 standing between the split and their pit). His words in R-512: "sometimes just standing (without fighting) between the split and their goal". Fable Analysis 45 wrote "`stood at home` before a stay is coming", from his set-5 words on two cards where players were *on their way* ("going back to defend but the split never engaged", "never got in range to defend because split died too fast"). Those are two different things in his words: a player who stands in the way is defending; a player still running home is coming. The specification merged them. This is DIRECTION's pattern again (a rule reasoned from his words and sent to be built without a count), and it is what checklist 12 now exists for: R-512's examples were not in the brief. The second cause is size: a split's stretches are cut by its numbers, so any change to who defends moves where every stretch starts and ends.
- **G: the 146 divided stretches with no split.** The ten longest are all five pushing and three at home with a monk or two. G read this as a team keeping three back on purpose. But G only looked for a split *of that team*. Three at home may be answering *the other team's* split, which the record does hold as an answer. The count is not usable until it is crossed with the other team's splits (step M).
- **D: which rate a play should read.** By kill stays. The unit a report compares is one kill against usual kills, and by kill the middle kill reads near 1 on every kind; by time every kind reads fast (0.74 to 0.96). Nothing reads the rebuilt benchmark yet. Before a play does, the smiting monk's rate is printed by length of kill, since his by-kill rate is 60% above his by-time rate. D's pairing of the two kills of a game to the two sentinel points is a sound technical choice; its test (each sentinel always lands on one point, 20 of 20) holds.

## 2. The trial's two gates

**Gate 2, the eleven stopped matches.** These are faults in `jobs.py` from before the join, and stopping loudly was right (R-460). Ten are plays that end before they start; main's round-7 engine already makes them and never checked. One is new with round 8's push work: at HC v Men 20:06 a push on a runner going back after his cap is joined to the next flag (R-577's case). Step H is mending both with the eleven matches and his examples of R-577, R-528 and R-530 as its test. That is the right step and the right test. The development set could not show any of them: none of its 82 games holds the shape. Nothing to add.

**Gate 1, the five rows. Is the question the right one? Half of it.** The question as put was "land with five known fails, or wait for a defence that passes them". Underneath it are two different things, and they have different owners.

What the five are:
- They are five of his Classic rows on splits. Until 12 December 19:42 all 322 Classic rows passed. His set-5 marks (who defends a split) were first filed as open checks, which block nothing. The same evening they were written as firm checks into the Classic rows whose defenders they correct, on the expectation that step F would pass them in the same round. F stopped.
- No change in round 8 causes them. The plays on `round-8` are the plays of `r8-label`; the engine reads those five splits' defenders as it did before his set-5 marks existed.

So:
- **The trial's gate is ours.** It exists so that no change lands that breaks a row he marked. Round 8 breaks none. A gate that fails on rows the change did not touch tells us nothing and stops everything. **Decided:** the trial's key gate is given a named list of the rows that are owed: each row, the step that owes it, the date. It fails on any Classic row failing that is not on the list. It prints the list in every run report. A row on the list that starts passing is said, and struck in the same step. The key itself is not touched: his words stay firm checks, and every score still reads "317 pass, 5 fail". I chose this over marking the five `open` again, because open checks have a way of staying open, and the headline would read 322.
- **Whether main may hold an engine with five Classic rows read wrong is his.** R-494: a Classic row not read as he reads it "is fixed first". No round has landed with a Classic row failing. Landing now does not make any row worse, and holding round 8 back fixes nothing sooner. But it is the first time, and it is his rule. It goes to him as one question (section 5). **Only the landing waits.** A trial puts nothing on main.

**What R-494 still binds, whatever he answers:** the defence is the first engine work on splits. Nothing else that moves a split play is built before it.

## 3. What lands, and when

1. **Now:** H finishes and merges into `round-8` if its five tests hold. `r9-npc` 79ef63c7 merges into `round-8` (one file, plays the same). The gate's list is built (step J) and merged.
2. **Then:** the 82 games again on the joined branch (0 errors; 317 and 5 on main's key, the commit named; `compare.py` against step A's run with only H's named plays moving). One trial, "new readings" as before.
3. **If the trial passes:** the readability test on that trial's model page, before and after.
4. **Then, at his answer to section 5:** round 8 lands on main in one piece (R-898), with the owed list. No Train batch, no marking asked.

Not in it: `r9-defence` (stopped), `r9-exec` (no commit; the local branch is deleted), the four name branches.

## 4. The next steps

**All Opus.** No step here needs a Fable builder: each is a merge, a print, or a mend with its test named. Whether the one build of the defence needs a Fable builder is decided at the next read, from K's print.

**At once, no two on one file:**

| Step | What | File | Branch | Cut from | Waits on |
|---|---|---|---|---|---|
| H | The two `jobs.py` faults (running) | `jobs.py` | `r9-jobs-mend` | `round-8` | nothing |
| I | Merge H and `r9-npc`, the 82 games, the trial, the readability test | merge only | `round-8` | | H and J |
| J | The gate's owed list; and the read of whether a Train batch can take games in without refitting the price (owed since Fable Analysis 45) | the Train batch gate and `tools/golden/review.py` as needed; a new `data/model/owed_rows.json` | `r9-gate` | `round-8` 94209039 | nothing |
| K | **Print: four ways of reading who defends, on all his examples** | none (scratch copy) | none | `round-8` once H is merged | H |
| L | The decision record's five mends | `decisions.py` | `r9-decisions` | `round-8` 94209039 | nothing |
| M | Three prints | none | none | step A's run; main's engine for HC v Men | nothing |

The hypotheses lead (R-1144) runs beside all of these and touches none of these files. If its mends of the five stored wordings touch `tested.py` or `facts.py`, no step above does.

**What each must show.**

- **J.** The list holds exactly: f1-45cf-11, f1-572c-23, f1-d492-64, f1-3d0f-13, f1-15a2-24, each "owed by the defence in the plays". On `round-8`'s run the gate passes and prints the five. With a sixth row made to fail by hand in a scratch copy, it fails. The builder names in its hand-in every place a workflow reads "FAIL classic".
- **K. The defence print.** No build and no branch. On the 82 games, four readings of a split's defenders, each scored whole:
  - *V0, today's:* in reach of the split, or standing on his own ground in its way (R-512 as built).
  - *V1, step F as built:* the label; a player standing at home or on his way is coming.
  - *V2:* the label, with a player standing on his own ground in the split's way counted as defending from when he stands there (R-512); only a player still on his way is coming.
  - *V3:* today's, less the players who were on their way and neither stood nor engaged before the split left or died (his set-5 cards 1 and 8). Nothing else changed.
  - For each: the five rows; the other 317; every example in R-512 (Men v hold 0:48 to about 5:30, three defending, two from 1:11; hdm v hook 7:12 and 7:52, four; RJT v RACK 8:00, four; 옷옷옷옷 v Men 7:20, two), R-464 (Book v One 19:31), R-517, R-519, R-579, R-582; the fifteen cards; `compare.py`'s counts by kind of play. For card 9's 8 Monk (Men v RACK 3:42), under each: is he given, and from which reading.
  - The brief lists these rulings whole, and any other on defending a split found by subject (checklist 12). The print chooses nothing.
- **L. The decision record** (`decisions.py`; stored, read by nothing, so plays must be the same and 317 and 5 kept). Each mend starts with a print of the code's present reason and the ruling behind it; if a ruling says what the code does, that mend stops and comes back.
  1. *A wait after a cap ends when the lead passes zero or on a death.* By R-1099 the wait runs from when a team stops running until its next run. The window runs to the team's next set-off; the lead passing zero and a death are stored inside it. Test: in HC v Men the waits from 2:28, 2:49, 6:17, 8:58 and 10:53 run to 3:25, 5:26, 8:08 and their next set-offs, and his calls at about 3:15, 3:45, 4:20 and 7:34 find a wait open.
  2. *"Late" is measured to the set-off only.* The pickup is stored beside the set-off, and the wait to each. R-546's clock is not changed. With it, a count over the 82 games of the gap from set-off to pickup: at 9:36 the record has Men's Monk 4 "setting off" 68 s before he picks up, while his commentary says nobody was running.
  3. *A hand-on one second apart is read as a drop* (7:12). Print it with the two players' places; mend at the root.
  4. *A run left open to the end of the match* (the Hammer's flag from 21:41).
  5. *A split's players are everyone who was ever on it.* Stored by stretch, from the groups.
  - Then step B's print again, and the count said: it was 12, 12 and 9. And each fault counted over the 82 games before and after, so that the mend is not fitted to one match. HC v Men has now been read by every session: it is a check, not a test. The test is his second commentary (R-1145).
- **M. Three prints.**
  1. G's 146 divided stretches crossed with the other team's splits and this team's answers: how many are three at home answering a split, and how many are left.
  2. At the four calls where the record and his words disagree (9:50 Monk 4 running or not; 17:00 nobody placed to run; 18:43 one HC monk or two in the four on four; 20:00 the 8 Monk in HC's push or not), what the raw positions and hits show at that second. Nobody says which is right before that.
  3. At every death in the 82 games with no monk in range, and the ten deaths he spoke of in HC v Men: what the nearest monk did in the ten seconds before (where he stood, whom he cast on, moving to or from, knocked down, snared, dead, his energy band). His rule of thumb of 12 December goes whole into the brief. This is the print the execution step (why the monk was not there) is specified from.

**Then one wake of Fable Analysis**, with H to M's hand-ins and the trial's result:
1. The defence: one build specified from K's print, or, for any of the five rows no reading meets without a new rule, that row put to him as a GvG question (is the check his reading).
2. The kinds the decision record lacks. Three are already plays or stored readings the record does not carry (a push on the other team's runner, a res in the field, a collapse): joining them is no new kind. The choices inside a Lord push are new (giving up the flags, who goes on the Lord, stepping out of the pit) and meet R-1030's waiting proposal. That list goes to him once, in GvG terms, before any is built.
3. What teams usually get, stored on each decision, with the hypotheses lead's first batch read beside it.
4. The execution step, specified from M's third print.

**Where this sits on Fable Analysis 46's eleven steps.** Step 1 (round 8 on main) is hours away once H and J are in, at his answer. Step 2 (the defence) is at a count, not a build. Step 3 (the record's faults) starts now. Steps 4 and 5 wait for M and the next read. Step 7 has started (R-1144). The measure he follows is unchanged this batch: 12, 12 and 9.

## 5. For Denning

**One question.**

**1. May round 8 go onto main while five of your marked rows on who defends a split are still read wrong?**

What it is. On 12 December you marked who defends each split on set 5. Five of those marks correct rows you had graded Classic:
- hold v RACK 24:54 to 25:16 (https://tolkano.com/match/1793560979593057 at 24:54): you say nobody of RACK defends; the 8 and the 6 were going back and never counted.
- HC v cope 1:58 to 2:28 (https://tolkano.com/match/1793739866203515 at 1:58): HC's Mes/A, Stand Mes and 8 Monk defend; the AoB Derv does not.
- Dz v Team 7:50 to 8:04 (https://tolkano.com/match/1788982635129939 at 7:50): four of Dz defend, not six; the rest were collapsing and the split died first.
- Men v RACK 3:42 to 4:12 (https://tolkano.com/match/1793648539626584 at 3:42): Men's Hammer, Mes/A and 8 Monk defend.
- Men v hold 4:58 to 5:28 (https://tolkano.com/match/1793564937212998 at 4:58): Men's Ranger, Ritualist 2 and Hammer, the Hammer only at the end.

What the data says. The engine reads these five as it did before you marked set 5. Nothing in round 8 made them worse. The one build that tried to put your set-5 marks into the plays fixed one of the five and broke 21 other rows of yours, so it was stopped. Your rule (R-494) says a Classic row read wrong is fixed first, and no round has gone onto main with one failing.

- a) Round 8 goes onto main now, with the five named as owed. Main gains what round 8 holds (the push and place faults you marked on set 4, the facts at a death, the setups of a spike that did not kill, flags handed on or left lying, how fast a group kills an NPC, the trebuchet, the sentinels). The defence stays the first work on splits.
- b) Nothing from round 8 goes onto main until the five read as you marked them. The work on them is the same either way; main waits for it.
- Recommendation: a. Holding round 8 back fixes none of the five sooner, and main today reads them the same wrong way.

**Said, yours to overrule:**
- The defence in the plays is not built again until a count of four ways of reading it has been run on all your examples, R-512's included. The first build went wrong because we read "standing at home in the split's way" (defending, by your R-512) and "still on his way home" (not defending, by your set-5 words) as one thing.
- Your calls in HC v Men held by the engine: still 12 held, 12 partly, 9 not. The first mends to that record start now.

## 6. Decided by Claude in this read (R-899)

- The trial's gate reads a named list of owed rows; the key is not changed and the five stay firm checks.
- The trial runs before his answer; only the landing waits.
- `r9-npc` joins `round-8` before the trial. `r9-defence` joins nothing. `r9-exec` is deleted.
- Fable Analysis 45's candidate for cards 3, 9 and 10 is dropped; the three stay known misses.
- The NPC benchmark is weighed by kill.
- The record's first five mends go to one Opus builder, each behind a print; the Lord push and the route of a run wait for the next read.
- Proposed line for the wrong-turns list: "77 | 12 Dec 2026 | Step F: who defends a split put into the plays from a specification that counted a player standing at home as coming, against R-512; 21 Classic rows broken, stopped | a rule reasoned from his words and sent to be built with no count, and R-512's examples not in the brief | A reading that replaces another is first counted against every example in the rulings on it (checklist 12)."

## 7. Not checked

- I ran no engine build and no print. Every count is a builder's hand-in, read by me.
- That main's own engine (round 7) fails the same five on main's key: reasoned from `r8-label` changing no split's defenders, not run. Step I's session can score main's engine once and say.
- Which of each row's checks fails. I read his words and the check, not the engine's play at that second. The engine's side of the five in section 5 is therefore left general.
- Where the trial's key gate lives in the workflow: step J's builder finds it. I found the development check's (`dev-check.yml`), not the Train batch's.
- Whether a ruling stands behind a wait ending on a death (R-1014 not traced). Step L's first print settles it.
- V2 and V3 were run on nothing. They are readings to count, not designs.
- The hypotheses lead's batch 1 and its brief: not read, as told.
- No cold read of this by a second Fable session.

## 8. Addendum: step H's question A (the nine backwards own flag plays)

**Answer: option 2, for all nine. Not option 3. Not a question for him.**

**What the nine are, in GvG terms.** In each, our flag was already in (or, at mddl v EDGE, already lost) before the other team's run is told by the hall's rule (R-461). The engine still files our flag as the answer to that run, so the play ends before it starts.

**Why option 2, and why it covers both shapes.**
- *The seven opening pairs.* R-546 settles it in his words: a team whose own runner was already out when theirs set off "does not answer a run: from its cap, with their flag still on its way, it decides whether to run again". Both first flags leave from the gates; ours is in before theirs is told. R-520 already holds both first flags in the one opening description. So our first flag is no answer, and the team's decision is "run again or not" from its cap (from the return, a flag lost, for EDGE at 0:27).
- *Men 1:25 (Dz v Men) and Crew 3:59 (Team v Crew).* The same state at the same moment: when their run is told (1:30, 4:16), our flag is in and theirs is on its way. That is again R-546's "run again or not" from our cap. The cap itself (a flag picked up by the stand and put in within 3 and 11 seconds) is a flag that was already made ready; the decision to have it there was made earlier and is not a run. R-498 is not bent: it says a run whose runner turned for home before their cap is the answer though its hall moment falls later. It does not say a flag already capped before their run is told is the answer.
- *The code's side.* The `earlier` branch already refuses a run that is over before their run is told. The `new` branch lacks the same test. One test on both is the root; it is no new rule or number (R-465).

**Why not option 3.** Rebuilding when a flag picked up near the stand "sets off" touches every flag play that has one, to mend two matches. It belongs with the flag decisions' own design (the flag made ready, DIRECTION's named item 2), not in a mend of a trial stop.

**What H must show for it.**
1. The nine read without a stop. For each, the plays as now made: the opening pairs with our first flag in the opening row only, and a "run again or not" from our cap; Men and Crew with their cap told and "run again or not" from 1:25 and 3:59. **Neither Men nor Crew may read as "stays" or as answering with their next flag.** If the code cannot give that without a second rule, that is the stop, and it comes back with the print.
2. Every development play that moves, listed with before and after. Each must be the same case: an answer that was over before their run is told. Any other play moving is the stop.
3. 317 and 5 on main's key. A Classic flag row failing is the stop.
4. His examples of R-498 (HC v Team 5:58: Team's single run at 6:33, not "Team stays"), R-546, R-520 and R-486 (RJT v RACK 2:23 to 2:56) holding, with the engine's output.

**On B and C (the co-ordinator's, for information).** Agreed. B at the root in `Moments._flagger` is right. On C, the builder's print overrules step A's reading and my section 2: HC v Men 20:06 is not R-577's case, since the Mes/A did not cap. Section 2's sentence on it is corrected by this line.

**Decided by Claude (R-899):** option 2 for all nine; option 3 left for the flag decisions' design.

**Not checked:** who held the stand when Men's Ritualist and Crew's Necro picked up; I read the builder's table, not the replay.
