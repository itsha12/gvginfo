# Fable Analysis 46, read 1: the name work, your marks, what was wasted, and the steps to a ready engine (12 Dec, night)

Nothing built, nothing on GitHub. Main at 584d1411.

## The short answer

- **Yes, it makes sense, and you are mostly right.** The last two days of round 8 were not a fair dead end on what the data can show. We built something you had told us four times did not matter, and the way we built it could not work.
- **"The name"** is the word for each part of a divided team: which part is "the main team" and which is "the split". **"The name step"** was the build that tried to make the engine give those words the way you do (the part with the 7 Monk is the main team).
- **"It leaves the plays"** means: the engine stops using that word to decide where a split starts, ends and who is in it. It keeps telling splits the way it does today, which agrees with 317 of your 322 marked rows. Your wording is kept as a label beside each play, for when the report's words are worked on.
- **Your marks matter.** They are the reason the bad builds were stopped and not put in. Most still test the engine every day. One group, your marks and rulings on which part is the main team (set 6 and thirteen rulings of 12 December), changes nothing in a report now. They are kept for the wording later.
- **The build work on the name: four branches are wasted** as engine code (kept, never going in). One piece survives in the build. Everything else from round 8 is being joined tonight.
- **The cost:** two days, about sixteen builder hand-ins, about a dozen Fable reads, thirteen rulings and one marking set from you.
- **Ready** is a report that tells the decisions you would call, says what teams usually get from each, and shows where a right call did not pay. The first real test of that was run tonight: of your 33 calls in HC v Men the engine holds 12, partly holds 12, and misses 9. The steps from here are in section 5. I cannot give a date, and I say why.
- **Nothing here needs an answer from you.**

## Are these the right questions?

Yes, all four. The fourth is the one that matters most: whether this is the old pattern. It is, and section 4 says which check should have caught it and when. The one thing I would add to your questions is "how would I know the engine is getting closer?", because for two weeks nothing we showed you answered that. Section 5 answers it with a count you can follow.

## What I read

The two reads you were shown tonight (Fable Analysis 44 and 45), your words of 12 December whole, the name step's hand-ins, the rulings R-1123 to R-1143, the wrong-turns list, the plan, and tonight's first print of the engine's decisions beside your commentary. I ran one check of my own: that the two Tolkano links below are the games I say they are. I ran no engine build.

## 1. What "the name step" was, and what "it leaves the plays" means

**The name.** When a team is all together there is nothing to name. When it divides, say five at the stand and three at the other team's back door, the engine has to call one part "the main team" and the other "the split". That word is the name.

**Why the word had so much weight in the engine.** This is an engine fault, not a GvG fact. The engine was built so that a player is "on a split" when he stands on the other team's ground **and is not in the main team**. So the engine decides the main team first, and a split is whatever is left over. Change the word at one second and a split appears, disappears, or starts a minute earlier. One game holds about 86 plays, and nearly half of them are pieces of splits, so a small change to the word moves thousands of plays that you have already marked.

**The name step.** On 12 December you gave us your guide: the 7 Monk is with the main team or a flag push, the 8 Monk with splits and defences. The name step swapped the engine's own way of choosing the main team for that guide, underneath the plays.

**An example from your own marks.** Dz v Team, https://tolkano.com/match/1788982635129939 at 3:35. Team's 7 Monk, Hammer and Ritualist stand at Dz's back door while the rest of Team is elsewhere. In November you marked those three as a split, and you were right. Your guide says the 7 Monk's part is the main team. So with the name step in, the engine called the three the main team, and the split you marked was gone from the game, with the plays that hang on it. Four of your rows failed in that one game.

We then asked you about the same shape at Men v RACK (https://tolkano.com/match/1793648539626584 at 12:32: RACK's 7 Monk and Hammer join their Ranger at Men's front door). You said they are a split. We built that as an exception. It did not bring the Dz v Team rows back, and it broke two other games, where five players with the 7 Monk push into the enemy's base with the Prot and 8 Monk behind them. You had marked those as a main team holding the other team in. That was the second stop.

**"It leaves the plays."** The engine stops trying. Its splits stay as they are today, on the engine's own older way of choosing the main team, which round 7 rebuilt and which passes 317 of your 322 rows. Your guide is still worked out every second and stored beside each play as a label. Nothing reads that label yet. Where the label and the engine's word differ, about three stretches a game and under 6% of a game, the players, the places and the fights are the same. Only the word differs.

**The honest summary.** Each answer you gave was right for the play you watched. The fault was ours: we turned each answer into a rule, and a word you give by eye does not reduce to a rule. You showed that yourself on set 6, where twice you would not name a main team at all.

## 2. Do your marks still matter?

| Your marks | What they test now | What they change, and when |
|---|---|---|
| **The 322 Classic rows** | Every build, every time. They are the floor. | They stopped three wrong builds of the name from going in this week. They decide tonight whether "who defends a split" goes into the plays. Nothing about them has changed. |
| **The table of who is away** (275 lines, made from your marks) | Any change to how splits are told. The engine meets 253 today. | It is joined into the build tonight as a standing test. The 22 lines not met are known misses. Nothing planned mends them directly; the work on a team dividing (section 5, step 4) is where they are tested next. |
| **Set 4 cards** | Pushes on a flagger, where a fight is, the facts at a death. | Already built from them, and in tonight's join: the push and place faults you marked, NPC damage at a death, whether a monk was in range. |
| **Set 5 cards** (who defends a split) | The defenders of a split. Twelve of your fifteen cards are met. | Stored in tonight's join. One build tonight tries to put it into the plays themselves, with your fifteen cards and five failing rows as its test. |
| **Set 6 cards** (which part is the main team) | Only the stored label. | **Nothing in a report today.** They will decide the word a sentence uses ("Men's split of three" or "Men's main team") when the report's words are worked on. |
| **The thirteen rulings on the name** (R-1123, R-1125, R-1126, R-1129 to R-1133, R-1136, R-1138 to R-1140, R-1142) | Only the stored label. One (R-1130) you reversed yourself. | The same: nothing now, the wording later. |
| **R-1127, your guide to the monks** | | Used now. Every fight of a divided team stores which monks it has. That is a real line of a report: a part with the 7 Monk can stay in a long fight, a part with no monk is on a clock. |
| **R-1134** (a split told by where it is, the word put on last) | | Not met. Built twice, failed your rows both times. Its purpose moves to the record of decisions (step 4), where it moves no play you have marked. |
| **The other rulings of 12 December** (the trebuchet, Chest Thumper with Sundering Weapon, the Burning Isle sentinels, set 4 over earlier rulings) | | All built, and in tonight's join or running. None was touched by the name. |

So the plain answer: your marks did their job. The set 6 marking and the thirteen name rulings are the part that bought nothing for a report yet. They did buy one thing: they are the evidence that the word cannot be made a rule, which is why the work stopped.

## 3. Was the build work wasted?

Branch by branch. A branch is a separate copy of the engine where a change is tried before it goes in.

| Branch | What it was | What happens to it |
|---|---|---|
| `r8-name` | The name rebuilt as a longer list of tests, four forms. 307 of your rows passed, 15 failed. | **Wasted.** Kept on GitHub, never going in. |
| `r8-cut` | Splits told by where the players are, the word put on last (R-1134). Built twice. 308 passed, 14 failed. | **Mostly wasted.** Two things survive: its way of working out your order of the name was copied into the stored label, and the 275-line test table came out of it. |
| `r8-name2` | Your guide put under the plays, two ways. 309 passed, 13 failed. | **Wasted.** |
| `r8-name3` | The same with the Men v RACK exception. 303 passed, 19 failed. | **Wasted.** |
| `r8-label` | Round 8's base: the push and place faults, the facts at a death, the monks on each fight, and your order as a stored label. 317 pass, and the 5 that fail are about who defends, not the name. | **Goes in as built**, tonight. |

**The rest of round 8 is not waste and goes in tonight:** who defends a split (stored), the setups of a spike that did not kill, flags handed on or left lying, how fast a group kills an NPC, the trebuchet and the sentinels. At the time of writing the joined branch is not yet on GitHub and its trial has not run. I checked. So "goes in tonight" is the plan, not yet a result.

**The cost, counted from the notes folder's file list, not from a ledger:**
- **Days:** two, 11 and 12 December, in which the name was round 8's main work.
- **Builder hand-ins on the name:** about sixteen, several of them Fable builders.
- **Fable reads:** about a dozen across six sessions (Fable Analysis 40 to 45), one of which wrote eight reads.
- **From you:** thirteen rulings in one day, one of them reversed and two amended because our questions were poor, and the set 6 marking.

**Further back, to be fair to the count.** Rounds 6 and 7 (8 to 11 December) also worked on the main team. That work is different: it is on main, in use, and it is why the engine agrees with your rows today. But it took about twenty of the wrong turns on our list to get there. So in all, the question "which part is the main team" has taken most of this week.

## 4. Is this the old pattern? Yes.

**It was not a fair question that came back empty.** The data shows who stands where, who fights whom and which monks are with them. That was never in doubt, and the engine reads it. What failed was a word.

**It was both of the things you name.**
- *We did not need it.* You said so on 17 November ("doesn't really matter in this circumstance"), on 8 December ("The wording doesn't matter in particular"), and on 12 December ("we are really getting stuck up on this mainteam thing when the important thing is recognizing the different fights"). A report needs the fights. It needs the word only inside a sentence, and sentences are not being worked on.
- *We built it incorrectly.* Because the engine's splits are "whoever is left over after the main team is chosen", no better name could go in without moving plays you had marked. Fable Analysis 42 said this on the morning of 12 December. The right move was to leave the name alone and store your guide as a label. That was done. Then a later read the same day reopened it.

**The three checks that should have caught it, in order.**
1. **11 December.** Round 8's first list had the name as "a measurement only, his ruling: none now". It became a build without anyone asking what a report gains from it. The plan's own test ("which part of a report does it add to or correct?") was not applied.
2. **12 December, morning.** Fable Analysis 42's first read said "No fifth mend of it", and its fourth read said the name works as a label. You agreed to that order. Its eighth read then made your order "the name the plays read" and called it "a technical route, decided by Claude". That was the moment to stop. A route that a read has closed must not be reopened as a technical choice.
3. **Wrong turn 7 (5 December) already had the rule:** proposals are checked against your repeated words, not only against your rulings. It was on file and it was missed again.

**One thing that is not the old pattern.** Every one of these builds had a stop, the stops were kept, and nothing that failed your rows went into the engine. In the earlier cases (the roll, the flag cards) the wrong thing was built in and had to be taken out. Here the waste is time and your attention, not a damaged engine.

**The line for the wrong-turns list** (to be filed by a builder; I do not commit):

> 76 | 12 Dec 2026 | Round 8's name step: his order of which part is the main team put under the plays, in at least nine forms on four branches (`r8-name`, `r8-cut`, `r8-name2`, `r8-name3`), none joined; thirteen rulings and set 6 asked of him for it | a need of his not delivered: built though he had said four times the word does not matter, and built where it could not work (a split is what is left after the name, so a new name moves marked plays) | The round's item was "a measurement only" and became a build with no line on what a report gains; a route closed by one read was reopened by a later one as "a technical route, decided by Claude". Rules: a reading that stops twice in a round leaves the round, and the next read counts what a report loses without it instead of specifying a third build; a route a read has closed is reopened only with the count that changed, and said to him as a reversal; when more than three questions on one word go to him in a day, the work stops and the word's use is checked first.

## 5. The steps before the engine is ready

**What "ready" means, in your words of 7 December:** "a final report that sees games like I do ... but replaces my own intuition on what is right with data telling us what the actual numbers say about what the right play is; with execution showing when right calls don't end with the advantage expected".

That is four things, and each has a test you could follow:
1. **It sees the decisions you see.** Test: your commentary of a match, call by call.
2. **It knows what teams usually get from each call.** Test: figures on each decision, from all the counted games.
3. **Its advice holds on games it has not seen.** Test: the held-out test. This is the one place where the data may fairly say no.
4. **It shows why a right call did not pay.** Test: your marks on deaths and failed kills.

**Where it stands tonight on the first test.** Since 7 December the engine has stored a record of every decision in a match: each flag run, each wait after a cap, each split and its answer, each flag carried into a fight, with the numbers in each fight. Until tonight nobody had set it beside your eye. An Opus builder did, on HC v Men (https://gvg.report/report/029c0e7c-f732-5f44-ab2d-b41a6cd0b2d7#map), against your 33 calls:

| | Calls |
|---|---|
| The engine holds your call (right team, right kind, right time) | 12 |
| Partly (the choice is there, with the wrong window, players or kind) | 12 |
| Not held | 9 |

Where you gave numbers for a fight, the engine had the same numbers at five calls, was off by one player at two, and did not find the fight at two. This is one match on one hall, so it is a first reading and not a score.

**The steps.** "Size" is a guess; a round this week has taken two to three days.

| # | Step | What it gives a report | Needs you? | Size | State |
|---|---|---|---|---|---|
| 1 | Round 8 joined, tried and put on main | Everything in section 3's last paragraph | No | Hours | **Running now** |
| 2 | Who defends a split, put into the plays | "Who answered the split" as you mark it | No | One build | **Running now** |
| 3 | Mend the seven named faults in the record of decisions. The main ones: a wait after a cap is closed too early (when the flag lead passes zero, or on a death), which loses Men's long stay from 3:02 to 5:26; "late" is measured to when the runner sets off, not to when he picks up the flag; a hand-off one second apart is read as a drop | Most of the 12 "partly" calls become "held" | No, or one a/b at most | One round | Not started; tonight's print is its list |
| 4 | A team dividing, told by its parts and where they are, in the record of decisions | Splits told the same way whatever each part is called. This is where the name's purpose goes | No | One round, with step 3 | **A count is running now** |
| 5 | The kinds of decision the engine does not have: a push on the other team's runner; a res in the field instead of waiting for the base res; a collapse onto one fight; and inside a Lord push, who hits the Lord, giving up the flags, stepping out of the pit | Most of the 9 calls not held. In HC v Men the whole Lord push is one eleven-minute "split" today | **Yes, once:** the list of new kinds, in GvG terms, before any is built | One round | **A count is running now** |
| 6 | A second commentary from you, on a different match, set beside the record | The real test of step 3 to 5: a match the work was not built on | **Yes:** one commentary. You have already said yes, later | Your time, then a print | After step 5 |
| 7 | What teams usually get, stored on each decision (kills a minute, flag advantage, NPCs) | "Teams in that spot usually get X; this team got Y" | Your word for the Train batch that takes in the 111 November and December games | A full run on GitHub | Not started. The kill rate is built; the rest is not |
| 8 | The one fit of the price (each side of a trade in win points) | A decision that cost more than it gained can be said to be wrong | **Yes:** your word, once (R-1055) | One fit, then a read | Waits for steps 3 to 5 and 7 |
| 9 | The held-out test on decisions | Whether the advice is advice or only a reading | No | One round | Not started |
| 10 | Execution: why a player died as you see it (where the monk was and why) | "The right call, and here is why it did not pay" | Your marks on a short list of deaths | One to two rounds | A first step is in round 8. Against your commentary the engine's why agreed at 1 death of 10, partly at 4 |
| 11 | The report's form and words | The report itself | **Yes:** you open it | Not sized | Suspended by you until the engine is better |

**What is not known, said plainly.**
- **A date.** Steps 3 to 6 are perhaps two or three rounds. Steps 7 to 9 hang on a full run and a fit, and step 9 can fail. I will not give a date I cannot stand behind.
- **Whether step 9 passes.** It is the fair data question in this project. For some kinds of decision the games may be too few or too different for the usual result to hold. If so that kind stays a reading and is said so.
- **What pass mark on your commentary means "it sees games like I do".** Twelve of 33 is plainly not it. I would call step 6 the test, and not set a number before the second match is read.
- **Whether the report will be built from the plays or from the record of decisions.** Today the report reads the plays (about 86 a game). The record of decisions (about 64 a game) is the unit you asked for and reads nothing into a report yet. If the report moves onto it, some of the plays' machinery, the name included, matters less still. That design is not made. It should be made after step 6, with the count in hand.
- **Whether a Train batch can take in the new games without refitting the price.** Nobody has traced it. An Opus builder is to say before your word is asked.
- **Step 10's size.** You said yourself the engine will not be great at the monk's part of a death. It may stay partly a fact stated ("no monk in range; the nearest was at the stand") and not a verdict.

## 6. For you

**Nothing to answer.** Three things said, each yours to overrule in a line.
1. The name work is finished as engine work. Your thirteen rulings and set 6 are kept as tests of a label and are not lost, but nothing more will be asked of you about which part is the main team until the report's words are worked on.
2. From now, each thing sent to you opens with what it changes in a report. If it changes nothing, it is not sent.
3. The measure you can follow from here is the count in section 5: your calls held, partly held and not held. It was 12, 12 and 9 tonight. Each round should say what it is now.

## 7. Not checked

- I ran no engine build. The counts of rows passing and failing are the builders' hand-ins, read by me.
- The cost in section 3 is counted from file names in the notes folder. It is not a count of tokens or hours, and I may be a few out either way.
- The 12, 12 and 9 is one builder's print of one match, read by me but not checked against the replay or against your commentary's own words.
- That the join has landed: it had not when I looked (no `round-8` branch on GitHub, no trial run listed).
- Whether set 6 card 5 (cope's Necromancer as a split of one, R-1142) is met by the engine as it stands today. On the failed build it was not; on the base I did not find the figure.
- Step sizes are guesses from this week's pace.
- No second Fable session has read this cold.
