# The price: the call, what to build, and a faster Train batch (Fable Analysis, 4 December 2026)

**The call: the price is settled. It is the win model of batch 18, left as it is. Nothing is built into the win model now: not the forward part I proposed, not the two narrow readings, not the roll. The work moves to how the price is read (steadied, and shared out by cause) and to the verdicts, which the measurements show are the weak link.**

I read the seven measurement notes, the direction note, the rankings and notes 45. I ran no measurement of my own. Every figure below is from those notes (batch 18, Train batch 47206431538, 1,007 counted matches) unless I say it is my reasoning. Where a verdict is mentioned it is a reading, not advice: no held-out test has shown a gain for it.

## Part 1. The price

### 1. What the six measurements found, in order of weight

**a. The price is not late in any way that harms the report (measurement 1).** I expected the price to be foretellable at the base res and at a Lord kill, by 10 to 40 points in the worst cases, and gave a forward part a 60% chance of a clear gain. That was wrong.
- Everything known at a reading foretells 2.2% of the price's move over the next minute (range 1.8 to 2.5). Over half of that is the price taking back its own jumps. Dead players about to return at the res foretell +1.3 points at most. A Lord whose help is later than his seconds left foretells -2.4 to -3.0.
- When the step does come late, it is nearly always filed under the right play already. Of 313 win points of movement in an average match, 2.0 are filed under the wrong play at a base res, 1.4 at a boost landing and 0.2 at a Lord kill.
- The six moments I gave as the fault are real, and they are rare. Book v Fun, 1:50 to 2:20 (https://gvg.report/report/3a0261fe-fdf0-5460-af56-05f37c5e3186#map): Fun is shown at 98% at 1:55 and 14% at 2:20, after three of Book return at the 2:00 res with four of Book on Fun's Lord. One v Team, 22:40 to 23:15 (https://gvg.report/report/9fb1069f-7f28-563b-a567-81ad4186deaf#map): One at 96% to 22:55 with Team at its Lord, 4% at 23:15. Dz v hook, 8:20 to 9:05 (https://gvg.report/report/dbdba26a-4c69-520b-a026-21016b590aa5#map): Dz at 95 to 97% until its Lord dies. In the last two the engine's own reading said "help in time" throughout: the fault there is the reading of who can reach the Lord, not the win model.

**b. Half of the price's movement is flicker (measurement 6).** 52% of all movement is undone within 15 s. I expected a fifth to a quarter. It comes from the fight state (who is winning the fight, from the deaths model) and from health: a spike that takes a player low and is healed moves the chance down and back. An average match moves 313 points to travel about 50.
- This does not bend a verdict, which is read over 60 s or more. It does make every verdict noisier, and it makes a ledger counted step by step meaningless.
- Smoothing the fight state inside the win model was tried (notes 45): it mends the flicker and tests clearly worse. So the cure is in how the price is read, not in the model.

**c. Four fifths of the movement falls inside more than one play at once (measurements 2 and 6).** 82% of movement is inside two or more play windows; 57% of decisions have another decision of the same team inside their window. Today each of those plays is given the whole swing.
- MBP v Crew, 18:46 (https://gvg.report/report/b2611ae9-afb9-5829-a97a-a9b81a7afc56#map): MBP's flag answer and MBP's main-fight call share one window and are each charged the same -43 points, while MBP lost four players and a flag of lead in it.
- The good news: 77% of that stacked movement comes from more than one cause (flag and morale, kills, the Lord, where players stand), and the win model can say how much each cause moved the chance. So it can be shared out. This is your second answer (a split sent and a flag run 10 s later must get their own shares), and it is buildable on stored data.

**d. The price is fair to most calls, with five exceptions (measurement 2).** Of 195 cells, the price and the share that won agree within 2 points in most. Clear gaps:
- The answer to a split, "nobody coming": those teams win 5 points less than the price says, from the call to 180 s on (416 decisions, 296 matches). The price does not see what an undefended split costs.
- The answer to a split, "the whole team": 8 less (87 matches).
- Run again after our cap, "no runner yet": 3.5 less at 30 s; "a runner sent": 2.5 more at the call. The price leans against running again by 2 to 4 points, and it does not close by the exchange's end. I guessed this lean and guessed it would close; it does not.
- A flag in hand, "hold, not in position to overcap": 9 less (47 matches, a wide range).
- Numbers after kills: 2 to 5 points off at the call, gone by 30 s (the price takes a few seconds to count a kill).

**e. The switch of price is what moved batch 18's family tests, not round 2's readings (measurement 3).** On the stand-in, batch 18 scores the same as round 1: 18 better, 28 no clear difference, 4 worse, 10 too few. On the win model: 13, 33, 10, 4. Seven of the ten "worse" are flag tests ("run again", and "our answer read at 30 s"), which is one finding counted seven times, and it matches the lean in (d). This answers the question left open under "Batch 18's family tests": round 2's readings are cleared.

**f. The verdicts cannot tell most calls apart (measurement 4).**
- In 95% of 20,041 decisions the two calls' usual results overlap: the report's own rule would say "about the same". By the stricter count, 84%.
- In five of the eight kinds the like spots are no nearer to what a team got than the plain average for that call (the gate). Only numbers after kills, a flag in hand and leaving before their base res hold.
- **A fault in my own measurement.** In 4(b) I had "found" computed as the team's result less the other call's usual, and "said" as the team's own usual less the other call's usual. The other call's usual sits in both, so the two rise and fall together even if the like spots know nothing: a slope of about 0.5 is what no information gives. Six kinds came out at 0.58 to 0.67. Only their boost 30 s away (0.98) and numbers after kills (0.83) show real information. The note's slopes should not be quoted; job 3 below measures it properly.

**g. The price orders moments roughly as you do, and is blind to who dies (measurements 5 and 5b).** Of twenty steps of your orders, 6 agree, 2 disagree, 12 cannot be told. It agrees that a monk's death just before the res costs less than just after, that a footman costs least, that a full pit is the worst to push into, and on a team held in its base by Lord damage. It charges about 4 points for any death that lasts 60 s, whoever dies: monk, mesmer or frontliner. It charges a knight more at 6:00 than at 18:00, against your order. Readings it lacks for your "depends on": energy near the floor, where a snarer stands, a flag truly returned, whether a res can be interrupted.

### 2. Why this is the call

Your three answers set the test: the chance is what teams usually get from there; the price must tie a swing to the play that caused it, stacked plays included; coverage is the share of the movement given a named play.

- **Accuracy is not the weak link.** Held-out log loss 0.347 against 0.393 for batch 17 and 0.360 for the stand-in. No candidate input beat it clear of nought in six runs.
- **Timing is not the weak link.** 3.6 points of 313 a match are filed under the wrong play at the three kinds of event measured.
- **The stand-in is not the answer either.** It is calm, and the flag tests read better on it, but it does not price a player being down (3.7 points off in the 20 s after a death), is blind to a fight being lost (4 points) and undersells a favourite by 6. It also has no parts by cause, so it cannot share out stacked plays.
- **What the report needs is in the reading of the price, not in the price:** take the flicker out before anything is counted, and share each swing by what caused it. Both are done on stored data with the model as it stands.
- **The verdicts need honesty more than a better price.** With about 1,000 matches, most calls cannot be told apart in most spots. No price changes that.

What stays known and unmended: the six blind-spot moments above; the lean against running again; an undefended split priced 5 too kindly; the tiebreak in the last minute (notes 45). Each is said in the report where it bears on a line (job 5), and the split and the flag lean are the first candidates the next time the win model is fitted of record. I am about 85% sure of leaving the model alone now, and about 70% that the steadied, shared-out ledger gives you the tie between swing and play that you asked for.

### 3. What to build next, in order

Jobs 1 to 3 are on stored data, move no play and can run at once. Job 4 moves plays and needs a round and your word.

**Job 1. The price's parts, kept with the series.** (Opus; `cases.py winmodel-series`; no play moves.)
- Definition: at every reading, for each team, how much each of seven causes holds of the win model's held-out chance: flag and morale; kills, death penalty and health; the fight; pit NPCs; the Lord and the 28:00 tiebreak; where players stand; the clock and strength. The inputs go into groups as measurement 6 lists them, which I have checked and accept. A pair of inputs goes to the one that changed; both changed, half each.
- Test: the parts added up, calibrated and mirrored, give back the stored chance within 0.06 points at every reading of every match, or the run stops (R-460).
- Expected on the test moments: RACK v OG, 6:35 to 6:40 (https://gvg.report/report/af756cd3-e7c6-5ef2-a156-826ef30ca698#map), RACK 62 to 16: flag and morale holds about 43 of the 46 points. One v Team, 22:55 to 23:10: the Lord group 12.5, 15.9 and 10.5 in the three steps, then kills 30 at 23:15.
- Wrong: parts that do not give back the chance; a reading written without its parts.

**Job 2. The steady price and the ledger by cause.** (Opus; `tools/golden/coverage.py`, outside the engine's folder.)
- The steady price: at each reading, the middle value of the seven readings centred on it (15 s each side). A dip that is undone within 15 s vanishes; a real step stays at its own second.
- A swing: a run of the steady price in one direction, pauses up to 10 s allowed, of 5 points or more. What is smaller is drift, summed over each play window and each stretch outside any play.
- Its causes: each group's net change over the swing (job 1), as shares that add up to the swing. A group that moved against the swing is listed as "against".
- Filing: each share goes to the play that concerns that cause, by the narrow map of measurement 6 (a flag play holds flag and morale; a split or a team held in its base holds where players stand, pit NPCs and the Lord; numbers and the base res hold kills and the fight). The kills share goes to the play of the fight the deaths happened in, told by where each death was: at the split, or at the main fight. A share with no such play is unfiled, and is named by its cause.
- Coverage, your definition: the share of all swing points filed under a named play that concerns their cause. Reported whole and by five minutes, with the 20 largest unfiled swings and the 10 longest stretches of unfiled drift, each with link and time.
- Expected: about half the 313 points a match is left once the flicker is out. Coverage between 50 and 60% (the narrow map gave 54% step by step; the broad map's 69% counts a kill as explained by any play that was running). The largest unfiled kind is the even fight at the stand in the first five minutes, before any play exists: 17 of the 20 largest unfiled items are before 6:00, such as SKT v Team, 0:35 to 1:05 (https://gvg.report/report/ca9fff05-75ee-5560-ac55-aaf38e196ff0#map), SKT 79 to 28 on kills and the fight. I do not know the coverage figure: that is the finding.
- On the test moments: RACK v OG 6:35 to 6:40 is one swing, filed under RACK's flag play and not under the split it sits inside. MBP v Crew 18:46 to 19:46: MBP's flag answer is charged the flag and morale share and MBP's main fight the kills share; the two no longer carry the same -43. One v Team 22:55 to 23:15: the Lord share is unfiled, because the engine has no play for a push on the Lord before 28:00 (job 4). Book v Fun 1:55 to 2:20: the kills share is filed under the play in which Book's three died.
- Wrong: a swing counted twice; shares that do not add up to the swing; a match read without parts; coverage quoted on the broad map; the steady price used for anything but the ledger and the shown curve (verdict windows keep the price as it is).

**Job 3. The verdict test, done properly.** (Opus; scratch scripts on the stored decision records.)
- (i) For each kind and each pair of calls A and B: in bands of what the like spots said A gains over B (from other matches only), what teams that made A got less what teams that made B got. Both sides are real results. Slope and 90% ranges from drawing whole matches again.
- (ii) The same two groups in wins: how often each won, less the chance at the call.
- (iii) The ruler of measurement 2 again for "run again" and "our answer read at 30 s", on the steady price and on the stand-in, at the call, 30, 60, 90 and 180 s.
- Expected: numbers after kills and their boost 30 s away keep a slope of 0.7 to 1. Their flag run answered, the main fight with a split out and the answer to a split fall to between 0 and 0.3. Run again is at or below nought on the win model at the 30 s read.
- A surprise: the three stay at 0.5 or more (the verdicts are sounder than I think); or the lean against running again goes away on the steady price (it was flicker, not a lean).
- Wrong: a decision's own match among its like spots; a band under 30 matches read as a finding.
- The rule this sets, decided now: a kind's lines name a better call only where its slope is clear of nought and neither call's ruler gap is clear of nought at that window. Every other kind gets facts and its own usual only.

**Job 4. The plays the ledger will ask for.** (Reading; a round; moves plays, so it goes on the round's list to you.) In the order I recommend:
1. A push on the Lord before 28:00 as a play of its own, with who went home, when they set off and their seconds to spare. Measurement 1 found 4,581 such pushes in 988 matches. It already gives the base of "leave 20 s sooner": the Lord died in 17% of pushes where the defenders set off with 40 s or more to spare, 25% with 20 to 40 s, 38% with under 20 s.
2. The even fight at the stand with no split out and no numbers gap, so that its kills and deaths have a play to be filed under.
3. Every death tied to the fight it happened in (the plays carry no such link today).

**Job 5. The lines.** (Sentences, then Report; after job 3.) Each decision's line leads with what happened (kills, deaths, flag lead) and what the team got against the usual for its own call. A better call is named only under job 3's rule. A line that rests on a known blind spot says so in a clause. The shown curve is the steady price.

**Not built.** The forward part; "this Lord dies before help comes" and the numbers after the res as price inputs; the roll; any new fit of the win model. Reading's steps 7, 8, 10 with 9, 6 and 11 stay where they are until job 2 says which of them the ledger needs first.

### 4. Does any build need a Fable builder?

- **Jobs 1, 2, 3 and 5: no.** They are specified above to the test moment, and nothing in them is a GvG judgement left open. A builder who meets one stops and asks.
- **Job 4, item 1 (the push on the Lord and leaving late): yes, one Fable builder.** Who counts as having gone home, when a run home starts, whether a defender could have arrived, and what "help" means with a split out are GvG calls at every line, and the engine's present reading got the two hardest moments wrong (One v Team and Dz v hook read "help in time" throughout). Items 2 and 3 are Opus jobs to a specification I write after job 2's results.
- **No Fable builder for the win model.** Nothing in it changes.

### 5. Questions only you can answer

**1. What a decision's line says when the calls cannot be told apart, which is 19 decisions in 20.**
- (a) What happened and what the team got against the usual for its own call. A better call is named only where the data is clear, about 1 line in 20, and only in kinds that pass job 3.
- (b) Always name the call that usually does better, with its range.
- (c) Hold every decision line back until there are more matches.
- Recommended: (a). It is true to the data. (b) would name a "better" call that unseen matches do not bear out in five kinds of eight.

**2. Does a spike that is healed count as movement the report must explain?** A monk taken to 20% and healed within 15 s moves the chance down and back. Half of all movement is of this kind.
- (a) No: coverage is counted on the steady price, and saved spikes stay where they are, as execution rows.
- (b) Yes: every dip is to be given a play and a cause.
- Recommended: (a).

**3. The rare late step.** Book v Fun at 1:55 shows Fun at 98% five seconds before three of Book stand up at the res.
- (a) Accept it, and have the report say it in a clause where it happens ("three of Book return at 2:00; the chance does not count them until they stand").
- (b) Mend it in the win model before anything else.
- Recommended: (a). It is 2 points a match, two builds have already failed to mend it, and the swing is filed under the right play in four cases of five.

**4. Which missing play first.**
- (a) The push on the Lord before 28:00, with leaving late.
- (b) The even fight at the stand in the first five minutes.
- Recommended: (a). It is where your examples were and where the engine's reading is plainly wrong; (b) holds more of the unexplained movement, but most of it is execution the engine already reads death by death.

**No question, but you should know:** "about the same" is cured only by more matches, and the 30 that wait would change nothing you could see. A real change needs several hundred. Your "no new matches for now" stands.

## Part 2. A faster Train batch and a faster trial

I read run 47206431538 (71 min), the trial before it (47197235776, 32 min, not the 17 the workflow page says), the workflow file and the code each long step runs.

**Where the 71 minutes go.** The path that sets the length is: fetch 1 min, shards 6, tables 9, prepare 30, the deaths-model part 22.5, finish 2. Inside prepare: setting up 1; prepared data 2; the cap and pair tests 4.5; the ten held-out win models 6.6; calibration by minute 4.7; the series 11.9.

**The main finding.** The calibration and the series do the same work twice, each the slow way. Both walk the 1,007 matches, load that match's held-out model from disk again for every match (ten models, loaded about 2,000 times in all), and price its table. The calibration prices one row at a time; the series holds every table in memory (over 3 GB). Priced once, group by group with each model loaded once, it is about two minutes.

| # | Change | Saves, Train batch | Saves, trial | Moves a play or a figure? | Who |
|---|---|---|---|---|---|
| 1 | One pass for the held-out chances: each group's model loaded once, every match priced once every 5 s, the calibration taken from every third row and the series from all; tables not held | about 14 min | nothing (a trial fits nothing) | No play. No figure if done right: the test is that batch 18's stored state gives back the same calibration (key 970818d5) and the same series, checked locally before it is merged, with no fit | Opus |
| 2 | The deaths-model part starts when the shards finish, not after prepare. It reads only the rows the shards built | about 6.5 min | nothing | Neither: the same code on the same rows | Opus (workflow file) |
| 3 | The shards take their machines before the reads. GitHub runs 20 jobs at once and the run starts 32, so six shards waited three minutes behind reads that nothing was waiting for | about 3 min | nothing | Neither | Opus (workflow file) |
| 4 | The pressure report shared over four machines by match (the code says its counts are sums over matches, the same on any number of workers), or started straight after the plays if it reads no price | about 1.5 min | about 4 min | Neither, if the joined counts equal today's file: that is the test | Opus |
| 5 | The gates (review key, truths, digest: 2.4 min) in a job beside the reports, not ahead of them. A failing gate still fails the run | nothing | about 2.5 min | Neither | Opus (workflow file) |
| 6 | The ten held-out fits on ten machines | about 3 min | nothing | Neither | Opus, later; small gain for the trouble |
| 7 | Every long step prints its laps (report group c takes 12 min, the join of the plays 2 min with nothing to read, the trial's last step 5 min, and the logs do not say where) | none by itself | none by itself | Neither | Opus |

**Totals.** Changes 1 to 4: a Train batch of about 46 minutes for 71. Changes 4 and 5: a trial of about 25 minutes for 32. After that the longest pieces are the tables (9 min), the fits with their cap tests (11 min) and report group c (13 min), and change 7 is how the next cut is found.

**Under the standing yes.** All seven change only time and memory and move no play, so they are merged without asking you, each once its test passes. Change 1 is the one to watch: it touches `model.py` and `cases.py`, which are two lanes' files, so the coordinator gives it to one Opus builder between rounds, and it is merged only when the calibration key and the series come out identical. If either differs by anything at all, it comes to you first. None of the seven is a Fable job.

**What I did not check.** Which reports besides pressure never read the price (change 4's second form); why two of the six tables jobs took 9 min and four took 5 to 6.
