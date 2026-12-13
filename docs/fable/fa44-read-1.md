# Fable Analysis 44, read 1: is the build on the right track, and does the plan need amending (12 Dec, late)

Nothing built, nothing on GitHub. Main at 2ea4cc14.

**The three things that matter most:**
1. **The builds are careful; what is being built has drifted.** For two days round 8 has been one question, which part of a divided team is called the main team. He has said four times that this word does not matter. It has stopped again tonight (`r8-name3`: 303 of his rows pass, 19 fail; `r8-label`, with the old name, passes 317). It should leave the plays for good and be kept as a word.
2. **The thing he asked for on 7 December, the decision as the unit, is built, stored, and has never been tested or read.** The engine holds 5,279 decisions over the 82 development games. In his commentated match it already holds a record at about 13 of the 20 choices the report's plays missed. Nothing reads it, it has no "what teams usually get", and nobody has scored it against his commentary. Rounds 6, 7 and 8 mended the older plays instead.
3. **The plan's own page no longer describes the work.** PLAN section 8 lists rounds as they were on 30 November. It needs replacing, not amending, with the road from here to the report (section 3).

## Is the question the right one?

Half. "Are we on the right track build-wise" has two parts and they have different answers.
- *How we build:* mostly sound. Every play-moving step had a stop, the stops were kept, nothing that failed his rows was joined, and stored facts read by nothing (the monks on a fight, the defence label, the setups, the flag drops) have each held at "plays the same". That part needs four reminders, not a new plan (section 4).
- *What we build, and what it is tested against:* this is where it has gone wrong, and no builder or read is placed to see it, because each is checked against the step before it and not against what he asked the engine to be.

## What I read and ran

- **Read whole:** the brief; DIRECTION's head; his words of 9 to 12 December; PLAN; WORKFLOW; HANDOFF; WRONG-TURNS; `fa43-read-1.md`; `fa42-read-8.md`; `fa42-handover.md`; `coord-handover-4.md`; tonight's two hand-ins, `r8-s1-name3.md` and `r8-s2-defend.md` (both arrived after the brief was written).
- **Read in part:** `fa39-read-1.md` (the commentary counts, round 8's first list), `fa42-read-1.md` (sections 1 and 4), `fa42-read-2.md` (section 1), `fa42-read-4.md` (sections 4 to 6), `r8-label.md`; rulings R-1055, R-1123 to R-1143 by their first lines; `decisions.py`'s head.
- **Run by me** (read-only, scripts in my scratchpad, on files the builders left):
  - on `r8-label`'s development run (`r8def/base.json`, 82 games): the plays by kind and the seconds each kind covers; the stored decisions by kind;
  - on the frozen run of his commentated match (HC v Men, Isle of Meditation, 5 November, https://gvg.report/report/029c0e7c-f732-5f44-ab2d-b41a6cd0b2d7#map): every stored decision with its time, set beside the times of the choices he called.

## 1. Is round 8 building toward what he asked for?

**It started there.** Round 8's first list (`fa39-read-1.md`, section 4) was drawn from his set-4 marks and from his commentary, eleven items, almost all "measure first". Three of them are done and serve a report directly: the push and place faults he marked, the facts at a death (NPC damage over its 20 s; a monk out of range at the first hit; what the report can state when no monk was there), and who defends a split (stored tonight as a label that meets 12 of his 15 cards).

**Then one item took the round.** Item 1 was "a measurement only", with "his ruling: none now". Since then:

| What | The count |
|---|---|
| Forms of the name built or measured, none joined | at least nine: four on `r8-name`; his order two ways; the cut by place twice (`r8-cut`); runs A and B (`r8-name2`); the join (`r8-name3`) |
| His rows passing, each step | `r8-label` 317 of 322; `r8-name2` 309; `r8-name3` 303, with 2,869 plays changed, 690 gone and 687 new |
| Lines of his marks on who is away (the test table, 275) | `r8-label` meets 253; `r8-name2` and `r8-name3` each 248 |
| Rulings asked of him on 12 December | 21 (R-1123 to R-1143); 13 of them on which part is the main team or the split |
| Of those 13 | one reversed the same day (R-1130 by R-1140); one amended because our question described the positions wrongly (R-1125 by R-1129); one amended by a card (R-1131 by R-1136); one given an exception (R-1139) that tonight's build shows turns two main-team pushes into splits |

**His words on it, four times.** 17 November: "doesn't really matter in this circumstance". 8 December: "The wording doesn't matter in particular". 12 December: "we are really getting stuck up on this mainteam thing when the important thing is recognizing the different fights." And on set 6 he twice declined to name one at all: cope has no clear main team (card 5), BcS's is named only "if there is one" (card 10).

**How much of a game the word is in dispute.** From `r8-label`'s own counts: a team is together (all but two in one part) for 104,606 of 186,524 team-seconds, 56%. The old name and his order disagree for 10,574 team-seconds: 14% of the divided time, **under 6% of a game**, in 256 stretches of 12 s or more across 82 games, about three a game. In those stretches the players, the places and the fights are the same; the word differs.

**Why it keeps failing, in GvG terms.** Fable Analysis 42's read 1 had it right: in the engine a player is "on a split" when he is on the other team's ground and not in the main team, so every split's first and last second hang on the name, and a better name moves hundreds of plays he has already marked. Each ruling he gives is true of the play he watched. Turned into a rule it meets other plays he has also marked, and loses them. Tonight: the join he confirmed at Men v RACK 12:32 also fires where five of hdm with the 7 Monk push into RACK's base with the Prot and 8 Monk behind them as their back line, which he marked as a main team holding RACK in. That is not a rule nearly right. It is a word he gives by eye being asked to do a job (cutting plays) that it was never needed for.

**And the route was closed twice before it was taken again.** Read 1 of Fable Analysis 42: "No fifth mend of it." Read 4: the name as a label works; the cut is round 9's, in the order a test table, the readers, the cut. He agreed to that order (R-1135). Read 8 then dropped the readers and made his order "the name the plays read", as "a technical route, decided by Claude". That is the step that has now stopped twice.

**What his commentary said was missing, and round 8 did not take.** The one held-out test of the whole engine against his eye (HC v Men, `fa39-read-1.md`, section 3):
- *Decisions told: 15 of 33.* Fourteen of the twenty misses are choices he calls inside a play already running (a stay that goes on, a hand-off, who goes on the Lord); three are a team's own run told only inside the other team's play.
- *Why a player died: agree 1, partly 4, disagree 4, of 10.* His whys are where the monk was and why; the engine's are the skill bar in the last seconds.
- Round 8 took a first step on the deaths. The decisions (items 6, 7 and 10 of that list) were "left for a round of their own".

**What I found in the engine's stored output on that.** The count of 15 in 33 was made against the report's *plays*. The engine also stores the decision record he asked for on 7 December (DIRECTION: "The unit is the decision, not the moment"). Nobody has set it beside the commentary. I did, by time and kind only:

| His call that no play told (time) | In the stored decision record |
|---|---|
| A stay going on: 6:45, 11:16, 15:48 | yes: an "after our cap" record covers each (6:17 to 7:18; 10:53 to 11:44; 15:47 to 16:01) |
| A stay going on: 7:34, 12:37 | partly: stored as the wait on the next run (110 s; 52 s), not as a record of its own |
| A hand-off or pick-up inside a run: 7:17, 16:30, 17:53 | yes: "flag in a fight", dropped then carried in at 7:13; handed off at 16:30; dropped at 17:56 and carried in at 18:00 |
| A team's own run: 1:58, 5:26, 9:50 | yes: a flag run of that minute at 1:51, 5:26 and 9:36 |
| A flag left part-way: 5:04 | yes: "flag on the ground" from 4:57 |
| Giving up the flags in the Lord push: 22:11 | as a fact only: both flags on the ground from 22:00 and 22:10 to the end |
| Inside the Lord push: 24:19, 25:24, 26:32 | no. The only record over it is a "split" of four of HC with the 7 Monk from 17:01 to 28:01, eleven minutes |
| A push on the runner still on: 3:58; a player sent back: 2:38; pulling back to res a monk: 1:26 | no kind |

So about 13 of the 20 have a record of the right kind at his second. This is a count by time and kind: I did not check that each is the team he meant or reads the choice as he judged it. That check is the test this project has been missing.

**The shape of the output today.** The 82 games hold 7,040 plays, 86 a game, of which 3,158 are split plays made from 416 split records: 7.6 plays for each split, because a split is cut into phases by the name and by its defenders. His commentated match has 192 plays, 123 of them split plays, about one every 14 seconds. That is why a change to the name or to the defenders moves thousands of plays, and it is not the unit he described. The decision record holds 5,279 decisions (1,273 flag runs, 1,017 after our cap, 1,473 flag in a fight, 307 double runs, 271 flag on the ground, 469 splits and 469 answers): 64 a game, 5.7 splits a game. That is the scale of a game as he talks about it.

**Verdict.** Round 8 is partly on what he asked (the deaths, the defenders, the small faults) and has otherwise drifted into the old pattern DIRECTION names as not to be repeated: "a fault kept under a new name" and "a large round that changes no report line". His own line on 12 December says it: "I am sort of lost with how this all fits into actual reports."

## 2. The order to the checkpoint

**Not the order of `fa43-read-1.md` section 5.** Its first two steps ("the name joins `r8-label`", "the defence on the joined name") rest on the name step holding, and it has not.

**What I would do with the name (Claude's to decide, his to overrule; it is his own position).**
- No `r8-name4`. `r8-name`, `r8-name2`, `r8-name3` and `r8-cut` are kept and join nothing.
- The plays keep the name they have on `r8-label`, which meets 317 of his 322 rows and 253 of 275 lines of his marks.
- His order (R-1127, R-1131 to R-1133, R-1136, R-1138 to R-1140, R-1142) stays what it is on `r8-label` already: a stored word beside the plays, `name_label`, read by nothing. Mends to it (the join, the lone 7 Monk) are mends to a word, move no play, and wait until words are worked on.
- His marks on the name stay in the key and the table as tests of the word, not of the plays. Where a row was rewritten so that a play must move to pass, it is marked "the word" by an Opus builder, each named.
- R-1134 (the cut by place) is not met and is not round 8's. Section 3 says where its purpose goes.

**The order.**

| Step | What | File | Who | Runs beside |
|---|---|---|---|---|
| A | The setups (R-1141), then the trebuchet. Running. | `execution.py` | the Fable builder on it | B, C, D, E |
| B | The NPC group mend, then the sentinels. Running. | `npcpower.py` | Opus | A, C, D, E |
| C | Fable Analysis 43's one wake on the batch (hand-ins 1 to 5). It settles card 3 of set 5 against cards 8 and 10 (below) and briefs the defence step. | none | Fable Analysis 43 | A, B, D, E |
| D | The decision record scored against his commentary, properly (section 3, item 1). Print only, outside the repository. | none | Opus | all |
| E | PLAN section 8, HANDOFF's State and DIRECTION's State rewritten to what is true; WRONG-TURNS brought up to date (section 4). | documents | Opus, from Fable's text | all |
| F | The defence into a split's phases: `defence_label` becomes the play's defence. The one play-moving step left. One build, with the stop. | the file `split_plays` is in, and `jobs.py` | one Fable builder, after A's builder has handed in | B, D, E |
| G | The join on the round's branch: `r8-label`, `r8-defend` (F if it held, the label if not), `r8-setups`, `r8-flagdrop`, `r8-npcpower`. Main merged in first (WRONG-TURNS 73). | merge | Opus | none |
| H | The readability test with the page before and after (WRONG-TURNS 74); one trial. | GitHub | Opus | none |
| I | He marks. | | him | |

**On step F.** It is worth doing in this round for three reasons: five of his Classic rows fail until it is in, and a failing Classic row comes first (R-494); its test is his fifteen freshest cards; and "who answered the split" is a real line of a report. It will move about 2,400 plays, because a split's phases are cut by its defenders. So: one build. If it holds his rows it joins. If it stops, the label joins in its place, the five rows are named in the trial as known, and the round still closes. No second build in round 8.

**One thing F waits on, which is Fable Analysis 43's to put, not mine.** After tonight's mend, card 3 of set 5 (Men v hold 10:40) loses hold's Prot, whom he named among the three defenders, because the Prot heals the defenders and never comes within casting range of Men's split; the same mend is what makes cards 8 and 10 right, where his mark is "exactly those within casting range". Two of his marks read one shape two ways, so by R-1128 it goes to him as an a or b with a print. The print I read (`cards3_label.txt`) shows no reading for the Prot in the card's window at all, which does not match the hand-in's words, so I have not worded the question: it needs the Prot's distances second by second first.

**Cut from round 8, to round 9 or later:** the name in the plays; the cut by place; step 6 (a fight that moves into a pit, which was to be asked "once the fights are cut right"); two doors, two splits (R-1124 (1)).

**The Train batch is not in my order, and should not be promised yet.** `fa43-read-1.md` puts "the Train batch, at his word, takes in the November and December games" after the trial. HANDOFF says "no Train batch until the price fit (R-1055)", and R-1055 says the price of record is untouched until the one fit. I did not find which is right. Before his word is asked, an Opus builder says whether a batch that adds matches refits the price of record. If it does, the 111 games wait, and Burning Isle's and Warrior's Isle's readers stay checked by print only.

**In parallel now.** Yes where files differ: A, B, D and E run at once with C. What is not running and could be: D and E. What should not run in parallel: a second Fable builder. WORKFLOW says one Fable builder at a time, and three ran today. The reason for that rule is the spend, not safety (9 December: a week's Fable in a day). R-1141's mend and the trebuchet are specified to the line and could have been Opus. Step F is the only step left that needs a Fable builder.

## 3. The plan: one amendment, as a proposal

**What is proposed.** PLAN section 8 is replaced by the road below, and round 9 is its first leg. The coverage grid gains one column.

**The road from here to the report** (the four parts are his words of 7 December, DIRECTION's head):

| Leg | What it is, in GvG terms | Where it stands | His part |
|---|---|---|---|
| 1. The engine sees the decisions he sees | Every flag run, run again, double run, stay, split, answer to a split and flag brought into a fight, each with its own window, the numbers in each fight and what it bought elsewhere | Stored (round 5), 5,279 in 82 games. Never tested against him. The Lord push has no decisions in it. | One more commentary, when the first has been scored |
| 2. What teams usually get from each call | For each decision's terms: the kills a minute, the flag advantage, the NPCs teams usually get | The kill rate is built (`killrate.py`); the decision record says of itself "the usual kills on those terms are not stored here" | None until figures exist |
| 3. The one fit of the price | Each side of a trade in win points | Waits by his ruling (R-1055) for the split, the flag decisions and the Lord push to have their readings | His word, once |
| 4. Does the advice hold on games it has not seen | The gate | Not started for decisions | None |
| 5. Execution | Where a right call did not end with the advantage expected, why | Deaths and kill attempts read; the commentary's deaths agree 1 in 10 | Marks on deaths, at checkpoints |
| 6. The report's form and words | | Suspended by him until the engine is better | Opens it |

**Round 9's list, for his yes** (each names its row of the grid):
1. **The decision record scored against his commentary, decision by decision**: for each of his 33 calls, the stored decision of that team at that second, whether its window and its numbers in each fight are what he says, and what is missing. Row: "What a decision did to the numbers in each fight". Opus print, Fable read. No engine change.
2. **The decisions inside a Lord push**, from the commentary's five (the flags given up, who goes on the Lord, stepping out of the pit, farming Lord damage). A count over every game first, then a design put to him: new kinds of decision are his to allow. Row: "The Lord push, the play for 28:00".
3. **A team dividing, read as a decision by its parts and places, in the decision record only.** This is where R-1134's purpose goes: each part of a divided team with where it is, which monks it has, and its fight, from the second the team stops being together until it is together again. It is the same sum whichever part is called the main team, and it moves no play because nothing reads the decision record. A count first: how many of the 469 stored splits sit inside one such stretch, and how many divided stretches of 30 s or more hold no stored split. Row: "Splits and their answer".
4. **The answer to a split read from the defence label** (his set-5 marks) in the decision record. Row: "Splits and their answer, the other team's side".
5. **The usual result stored on each decision** (leg 2), from the last full run's table. Row: "Who has the job to kill".
6. **Why the monk was not there** (item 9 of round 8's first list): what the nearest monk did in the ten seconds before a death with no monk in range. Row: "Deaths: why"; "Positioning to play defensively".

**The grid's new column: "read by".** Every stored fact says what reads it: a play, the decision record, the report, or nothing. At each checkpoint the count of facts read by nothing is printed with the run. His standing word is that nothing is interim; today the monks on a fight, the name label, the defence label, the state by the second, the kill terms, the decisions, the space of a split, the setups, the flag drops and the NPC kill speed are all read by nothing.

**Checked against.**
- *His rulings.* R-897 (the report is the output), R-898 and R-899 (rounds; the round's list put to him once), R-913 and R-919 (the grid), R-1055 (the one fit waits for the split, the flag decisions and the Lord push), R-1082 and R-1084 (the unit is the decision, read by what it did to the numbers), R-1104 (a decision is a trade), R-1134 (the name is a label and cuts no play), R-1135 (round 8 stays open, with the cut taken up in the order table, readers, cut), R-496 (no kind used downstream until he says it is ready), R-465, R-494. The proposal amends none. It sets aside read 8's route, which was Claude's, and it moves R-1134's build to the decision record, which is a change to how his yes is met and is said to him below.
- *His marks.* The 322 Classic rows and the 275 table lines are untouched as tests of the plays. His 33 commentary calls become the test of the decision record (item 1). His set-5 cards test item 4. Not checked: how many of his set-3 to set-6 marks are on decisions and not on plays.
- *The engine as it is.* Read by me from its output: the two counts above (`r8-label`'s run; the frozen run of HC v Men). `decisions.py`'s own note says its fights are "on the old groups" and its usual is not stored. I did not trace whether, with round 7's switch on, it now reads the rebuilt fights; the note may be stale.
- *His examples.* The table in section 1: of the 20 calls the plays missed, 13 have a record of the right kind and time, 7 do not. One counter-example found: the eleven-minute "split" of HC's four with the 7 Monk over the Lord push is a wrong record, of the kind item 3 is for.
- *For a decision, where the price is read.* Nowhere yet: no win-chance figure is proposed (R-1055; DIRECTION, "Win points come last").
- *Not checked.* Whether item 5's table exists from round 7's trial or needs the next full run. Whether one commentated match is enough to order a round by: it is one game on one hall, which is why item 1 is a print and a read before anything is built. No cold read by a second Fable session has been made of this proposal; WORKFLOW asks for one before it reaches him.

## 4. What we keep forgetting

Each is already a rule or a wrong turn on file. The fix is where it is checked.
1. **His repeated words are checked first.** The name is WRONG-TURNS 7 again: a ruling filed, his repeated words missed. Every brief to a Fable Analysis session opens with "what he has said more than once on this subject", quoted.
2. **A reading that has stopped twice in a round leaves the round.** R-1128 (3) sends a ruling back to him after two failures; nothing sends the *design* out. After a second stop the next read may not specify a third build; it counts what a report loses if the reading is left as it is.
3. **A route a read closed is not reopened as "a technical route, decided by Claude".** It is reopened only with the count that changed, and said to him as a reversal of what he was told.
4. **Every step says what a report gains and how he would know** (DIRECTION's test, PLAN 1). The five steps of `fa43-read-1.md` name a file and a branch; none says it. His "I am sort of lost" was answered once (read 2 of Fable Analysis 42) and not carried forward. Each read that goes to him opens with two lines: what this changes in a report.
5. **One Fable builder at a time; one wake a batch; hand over by size** (WORKFLOW, his yes of 9 December). Three Fable builders ran today; Fable Analysis 42 wrote eight reads in one session; he had to tell the co-ordinator it was too big.
6. **The three pages every session starts from are kept true.** HANDOFF's State says rulings run to R-1116 (they run to R-1143) and describes Fable Analysis 40. PLAN section 8 is of 30 November. DIRECTION's State is of 8 December.
7. **A withdrawn thing gets its WRONG-TURNS line the same session.** The list stops at 75. Missing from 12 December: the cut by place, built twice; the name's later forms; the defenders' first build (2,453 plays moved by a fact assumed to sit beside the plays); R-1125's question, which described the positions wrongly; the Tolkano clock taken as 11 s behind, and 66 card times rewritten for it.
8. **Main merged into the round's branch before the trial; the model page before and after** (WRONG-TURNS 73, 74). Fourteen `r8-` branches are on GitHub.
9. **Every moment put to him carries its Tolkano link and time** (his word, 12 December), and positions in a question are printed first (R-1128 (4)).
10. **Local runs on Python 3.14** (WRONG-TURNS 75).

## 5. For Denning

**Said to him, not asked (his to overrule).** The work on which part of a team is "the main team" stops here. The engine keeps telling splits as it does on round 8's base, which agrees with 317 of his 322 marked rows. His order of the name (the 7 Monk's part, and the rest) is kept as a word stored beside each play. Where that word and the play's own word differ, about three stretches a game, the players, places and fights are the same, and it is mended when the report's words are worked on. This is what he said on 12 December; the last two builds went the other way and both failed his rows.

**Question 1. How round 8 ends.** He asked on 12 December what the purpose of closing it is, and was not answered. The purpose: only the full run at a close reads all 1,007 counted games, which is where "what teams usually get" comes from; his marks on that run are the only test of the engine that we did not write ourselves; and fourteen branches are waiting to be joined, each day harder to join.
- a) One more build, who defends a split put into the plays (his set-5 marks). If it holds his rows it goes in; if not it stays stored beside the plays. Then the join, the trial and his marking. Nothing else is added to round 8.
- b) Close now on what holds, with the defence stored beside the plays.
- c) Keep round 8 open and keep adding steps.
- Recommendation: a.

**Question 2. What round 9 is for.** Since 7 December the engine has stored every decision of a match in the form he described (each flag run, stay, split and answer, with the numbers in each fight). It has never been set against his eye. In his commentated match it has a record at about 13 of the 20 choices the report missed.
- a) Round 9 is the decision record: scored against his commentary call by call; the choices inside a Lord push added; a team dividing read by its parts and places there, whatever each part is called; and "what teams usually get" stored on each decision (section 3's list).
- b) Round 9 goes on with the plays as they are: the cut of a split by place, then the name.
- Recommendation: a. It is the unit he asked for, it can be changed without moving a play he has marked, and it is on the road to win points (R-1055).

## 6. Not checked

- The 13 of 20 is by time and kind, from one frozen run made on 11 December. Team, window and numbers were not checked against his words; I did not open his commentary.
- I ran no engine build and read no code beyond `decisions.py`'s head and the two switches in `common.py`.
- Which file `split_plays` is in, and so whether step F shares a file with any running step.
- Whether the Train batch moves the price of record (section 2).
- The setups' and the NPC step's hand-ins are not in; nothing here rests on them.
- The share "under 6% of a game" is `r8-label`'s count of where the two names differ in living players. It is not a count of plays that would differ.
- That the name can stay a word everywhere: Fable Analysis 42's table (read 1, section 1) says two rows of the grid use it a little (a team held in its base: "all of them but two"; the base res: which fight the resed walk to). I did not test those two.
