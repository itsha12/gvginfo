# Review of the plan against his model of the match report (Fable, 1 December 2026)

Read-only. Read on `origin/main` at bcb6d26c: `docs/PLAN.md` (rounds, section 12), `docs/opus/execution-round2-draft.md`,
`docs/REDESIGN.md` ("What waits"), `docs/HANDOFF.md`, R-941 to R-952, and the flag-saves sample on `round2-reading`.
Nothing was run and nothing in the repository was edited. Where a line says "as far as I can see" a Reading session
should confirm it in the code.

His model, in one line (R-943 to R-950): a decision says the team's result at that kind's measured time (Time X), set
against the usual result of the same call in like spots, then either team's faults from that window; an execution
event with no decision (a death, a failed spike) has its faults and its own measured time (Time Y); every win point
of a match is given once (the ledger); the price under all of it is reviewed.

## 1. The short answer
- Round 2's Reading steps are still the right work. Nearly every one of them is a supplier of "we list out the
  faults", for a kind of play that has none today. None of them is built on 180 s or on advice chosen per time.
- What IS built on the things his model replaces is not in the Reading lane. It is in the Sentences and Report
  lanes: the Decisions part of the team report ("right" or "wrong" where the held-out test shows a gain, the chance
  after at 180 s), the Flag advice cards that are to be "written again" after his marks, and the advice list.
  Those should be held or kept thin until round 3.
- Round 3 as listed is now two rounds' work. The model should be round 3 alone, in a fixed order that starts with
  the price; the game plan follows it.
- The coverage grid stays, as the list of kinds; its checkpoint count should become the ledger.

## 2. Round 2's remaining steps (specification, section 6), one by one
"Feeds the faults" means: the step gives fault or good-play rows, each with its second, its team and its player,
that a decision's window can gather. The rows built so far do carry those (`flag_saves`: `t`, `team`, `who`,
`side`, `cost_s`), so the join of round 3 can gather them without a rebuild. KEEP THAT SHAPE for every step below:
a row for each fault at its own second, never only a total over the play. That is the one change to the Reading
steps, and it is a rule for the records, not new work.

| Step | Feeds the faults of his sentence? | Verdict |
|---|---|---|
| 2. Main fight of 6 v 6 or fewer while a split is out (R-914) | Yes: the faults of the "main fight while a split is out" decisions, which have none today | Needed as is |
| 3. The runner pushed, his speed skills (3.2) | Yes: the flag run's window, both teams (the pusher's side too) | Needed as is |
| 4. Escapes from a collapse (3.4) | Yes: the split's window, the split's faults and the defenders' good play | Needed as is |
| 5. Target choice by attempt; NPC damage against the job (3.4) | Yes: the split's window | Needed as is |
| 6. NPCs balled (3.4) | Partly: a label on how the NPC job was done, not a fault at a second | Needed as is; low in the order |
| 7. Tier 3 figures and the setup tables (3.5) | Not faults; figures. But they are the candidates R-947 tests (which figure goes with the gap) | Needed as is; the tables are needed by step 8 |
| 8. Tier 1 setups on a failed spike (3.5) | Yes: a failed spike is his own example of an execution event with a Time Y | Needed as is |
| 9. The vine seed (3.8); the obelisk waits on him | No: it is a new decision of the first minute, not a fault | Needed, but it can slip to round 3 without hurting the model; do it last |
| 10. The way the flag is run (3.3) | Yes: a wrong route with the seconds lost is a fault on the run | Needed as is (Druid's Isle needs step 9's seed state) |
| 11. Healing NPCs and the team (3.4) | A figure; a candidate for R-947 | Needed as is; low in the order |
| 12. The base res offset (R-907) | Not a fault, but MORE needed than before: "players dead now and the seconds to their return" is the first input the price is thought to lack (R-946) | Needed, moved up: before the price checks' "missing inputs" part |
| 13a. A snare ready and unused (the pusher, the collapse) | Yes, and it is the other team's fault: his fourth case ("wrong call, the other team's poor execution") needs exactly these | Needed, and no longer "last, may slip" |
| 13b. What became of each death (ressed, res stopped, seconds dead) | Yes: a death ressed in 5 s and a death that lies 90 s to the base res are not the same event for a Time Y or for the price | Needed, and no longer "last, may slip" (after 12) |
| 13c. The split's speed and escape skills kept | Yes, small | As planned (last) |
| 13d. How fast NPCs fell; 13e. When a split left and the chase | Figures; candidates for R-947 | As planned (last; to round 3 if not done) |

Two small things in the specification that touch his model:
- "A death if he died within 10 s of the chance" (3.1, a death "fed" by a fault, Claude's cut-off). It is a time set
  by hand that ties a fault to a death. It is not Time Y (that is read on the chance of winning), and it can stay
  for round 2; but R-943's rule ("never set by hand") and R-741 say it should be read from the data when Time Y is.
- The check of each new kind is "in the play's own unit" (does taking the chance go with the flag arriving sooner),
  at round 2's trial. That stays: it says a fault is real. R-947 is the second test, in win points: what the fault
  is worth. A kind can pass the first and carry nothing in the second (a real fault that costs little); both
  results are worth showing him.

## 3. What in round 2 is built on what his model replaces (Sentences, Report, the cards)
1. **The team report's Decisions part** (specification 4): each play "with what it cost or gained in the chance of
   winning (the stand-in's price), and right or wrong only where its scenario's held-out test shows a gain". The
   chance after is read at 180 s (`ACCT_H`), the alternative is chosen at 180 s, and "right/wrong" is the label his
   sentence does without. NEEDED BUT CHANGED: build the team report's layout and its Execution and Figures parts as
   planned (they are the faults, and they are what round 2 is for). In the Decisions part say what the team did and
   the chance before and after, with the time it was read at printed beside it; write no new "right/wrong" words and
   polish none; leave three places in the entry (result, usual result of the same call, the time read at) for
   round 3 to fill. Then round 3 changes figures, not the page.
2. **His marking at round 2's checkpoint.** The five team reports should be marked on their execution entries and on
   what is missing. He should be told plainly that the decision lines are in the old form and are not for marking
   (as R-903 did for the old cards), or he marks sentences that are rewritten a round later.
3. **"After his marks: the cards and rows written again"** (HANDOFF, Next 4), with the count of how many of his 61
   marked cards change. NO LONGER NEEDED NOW: the cards are chosen and read at 180 s with equal weights on the
   stand-in, and Time X, the weights, the limit and perhaps the price all change them in round 3. Writing them again
   now is work done twice and a second round of "which of your marked cards moved". His marks go into the review
   key as tests now (that part stands); the cards are written again once, in round 3.
4. **The advice list** (`knowledge/advice.md`). NEEDED BUT CHANGED: it is the gate's page, not the product. Until
   round 3: a wording change only (the 180 s rows are the ones a report uses; the other rows are separate
   questions). In round 3 it becomes one row for each kind of decision, at that kind's Time X. No engine work on it
   in round 2.
5. **The Sentences lane's round 2 accounts** (the Lord push and 28:00, the base res, the main fight while a split
   is out). Needed as is for what happened and for the faults; the same care as item 1 for any like-spots line.
6. **The held-out advice test as "the rule as it stands"** (PLAN.md section 1, "What advice is in a report": the
   alternative is shown only where the test on unseen matches shows a gain). That paragraph is now out of date
   against R-944 and should be replaced in place when round 3's list is put to him. See 5.3 for what the gate
   should become.

## 4. The three checks added to round 2, and what I would add to them
- **Time X first (R-943), as planned, with one change: measure it on both prices.** R-946 says a better price
  shortens Time X. If the price switches in round 3, every Time X measured on the stand-in is measured again. Read
  side by side on the stand-in and the win model, Time X is also one of the best checks of the price itself: the
  price on which a kind of decision shows sooner sees more of it. (As far as I can see the win model's series can be
  read by `cases.py` with `--prices model`; if the stored run does not hold them, this needs the next run on GitHub.)
- **MISSING: Time Y measured in round 2 too.** R-952 puts Time Y in round 3, but measuring it reads stored data
  exactly as Time X does (deaths and kill attempts are read already), moves no play, and the worked examples of a
  death and of a failed spike cannot be written honestly without a time to quote. It also tests the price: the
  stand-in prices a death at once through death penalty, so a long Time Y for a death means the price is missing what
  a death leads to (fewer at the fight, the next death). Recommend it as a fourth check, with Time X, same lane.
- **The price checks (R-946), as planned**, with the base res offset (step 12) done before the "missing inputs" part.
- **Whether the faults explain the gap (R-947), as planned, but it can only be as good as the faults built by
  then.** Run it at round 2's checkpoint on the kinds whose faults exist (deaths and kill attempts, the flag run
  after steps 1 and 3), and say for each other kind "no faults read yet". Its "no fault found" share is expected to
  be large this first time; that is the finding, not a failure.
- **MISSING: a first ledger, by hand of the data, at round 2's checkpoint.** Opus's count at the checkpoint
  (seconds in each kind of play and in none) can count win points beside the seconds from what the run already
  holds: for each report, the movement of the chance of winning that falls inside one moment's window, inside more
  than one (the overlap R-948 forbids counting twice), and inside none. No build, no play moves. It tells him and
  us, before round 3 is designed, how big "not explained" and "counted twice" really are.

## 5. Round 3
### 5.1 It is too big as listed: split it
Round 3 now holds the model (five pieces), the reading of the game plan, the R-916 items (energy as an input, the
pusher's time away, a flag dropped or returned, how a basing team comes out), R-923 (positioning, a drop to answer
a split), round 2's leftovers, the numbers moments, a team held in its base and the boost as cards (R-932, R-935),
split at all and Discovery (R-940). Recommend: **round 3 is his model and nothing that does not serve it; the game
plan's reading moves to round 4 and the game plan in the report to round 5.** Reason in GvG terms: a game plan is a
decision like any other in his model (a call, a time it takes to show, a usual result). Built before the model it
would be built in the old form and then built again.

### 5.2 The order inside round 3 (each step rests on the one before)
1. **The price is decided** (at round 2's checkpoint, his word, on the checks). Everything after it is in win points
   on that price.
2. **Time X and Time Y read again on that price**, one for each kind.
3. **Like spots: the measured weights and the distance limit (R-945)**, checked on his marked cards. This is what
   makes "teams making this call here usually got +10%" a figure that can be printed.
4. **The gate, redefined (5.3).**
5. **The join (R-944):** the result against the usual result of the same call, then either team's faults from the
   window. Round 2's fault rows are gathered here.
6. **The ledger (R-948)**, last: it needs the windows (2), the usual results (3) and the faults (5) to give each
   win point once.
7. The cards and the advice list are written once, from the above. The split spots are read again here (agreed).
The worked examples (R-950) come before all of it and are the test of each step: a phrase in an approved example
with no reading behind it is a gap.

### 5.3 MISSING: what the gate tests under his model
Today the test on unseen matches asks "did teams that matched the advice do better than teams that did not". His
sentence does not give advice; it prints the usual result of the call the team made. What has to be trusted is that
figure. So the gate for a kind of decision should ask, on matches the like spots never saw: does the usual result
of a call say what teams making that call went on to get (how far off it is, and whether it leans)? The engine
already measures this miss when it picks how many nearest cases to use (`choose_k`), so the pieces are there. The
old test can stay beside it for the question "is the other call better". This needs his yes as part of round 3's
list (it changes what "the rule as it stands" is).

### 5.4 Items that change or fold in
- **Discovery on the families (What waits 8; R-940 put it on round 3's list).** Its first half ("each variable
  tried as one more thing the nearest cases are matched on") is R-945's measured weights; its second half ("as one
  more execution measure: does it go with kills or deaths") is R-947. FOLD IT IN: no separate Discovery. What waits
  12 (the fifteen old figures) follows it into R-947.
- **Split at all (What waits 4; R-940).** A decision with no trigger (R-944 leaves these on round 3's list). It
  belongs with the game plan: round 4. In the ledger it will show first, as win points not explained.
- **The held flag cards (What waits 1).** The line "30 cases on each side" becomes R-945's limit ("no like spots").
  Changed, not dropped.
- **Run again's gain spot by spot (What waits 5).** Overtaken: run again is one kind with one Time X; it is shown
  to him as a worked example.
- **Death penalty as context or execution of a spike (What waits 7).** Death penalty is an input of the price: taken
  up in the price checks, not with family 4.
- **The kinds that fail their check (What waits 2).** Stands; R-947 gives each a second reading in win points.
- **R-916's "energy as an input to decisions".** It is now two things: an input the price may lack (R-946) and a
  variable like spots are matched on (R-945). Both are in the model; it is no longer a separate item.
- **The numbers moments, a team held in its base, the boost as decision cards "with no alternatives" (R-932).** In
  his model a moment with no decision is an execution event with a Time Y. They fit there better than as cards;
  put to him with round 3's list.

## 6. The coverage grid, or the ledger?
Both, for different jobs.
- **The grid stays as the list of kinds.** It is the only place that says what could be read and is not, and his
  model needs such a list more than before: every row now needs its measured time, its worked example, its usual
  result and its faults. Recommend four columns in place of "Where it stands" being the only state: time measured
  (X or Y); worked example approved; usual result printable (like spots within the limit, the gate passed); faults
  joined. A row is done when all four are.
- **The grid's checkpoint count becomes the ledger.** Seconds in each kind of play and in none says how much of the
  clock is covered; win points says how much of the result is. A quiet minute nothing reads costs nothing; ten
  seconds nothing reads can be the match. Question (2) of the grid (the five largest moves no moment covers) is the
  ledger done by hand: the ledger replaces it, and the largest "not explained" items go to him with their links.
- **"Costs in" stays.** A fault is still measured in its own unit (seconds of flag time, an NPC, a death); the price
  turns it into win points. Both are said.

## 7. The order of work I recommend, from today
1. The worked examples proposed to him (Sentences; under way). They fix the target before anything else is built.
2. Time X, and Time Y with it, on both prices (Sentences; stored data).
3. Reading goes on with round 2 in this order: 2 (main fight), 3 (runner pushed), 12 (base res offset, moved up),
   13b (what became of each death, moved up), 4 and 5 (the split), 13a (a snare ready and unused, moved up),
   7 then 8 (figures, then setups on a failed spike), 10 with 9's seed state, 6, 11, the rest of 13. The second
   runner fix stays where it is (it waits on him).
4. The price checks (Reading; after 12), and the faults against the gap on the kinds that have faults.
5. Round 2's checkpoint: the trial and the Train batch as planned; the team reports with the Decisions part thin;
   the checks' figures, the first ledger by hand, a few of the largest moments with no fault found; his word on the
   price.
6. Round 3: the model, in the order of 5.2. Round 4: the game plan and split at all. Round 5: the game plan in the
   report.

## 8. For Denning to decide (none of this is built until he says)
1. Hold the cards: do not write the Flag advice cards again until round 3 (his marks still go into the review key).
2. The team report in round 2: execution in full, decisions as "what the team did, the chance before and after",
   no right or wrong, and he does not mark the decision lines this round.
3. Measure Time Y now with Time X, and both on the two prices.
4. A first ledger at round 2's checkpoint, counted from the run, in place of the seconds-only count.
5. Round 3 is the model alone; the game plan and split at all move to round 4.
6. The gate becomes "does the usual result of a call hold on unseen matches".
7. Discovery is folded into the measured weights and the faults-against-the-gap check; no separate Discovery.
8. Move up three of round 2's steps (the base res offset, what became of each death, a snare ready and unused).
Items 1, 3, 4 and 8 are small and I would treat them as Claude's to decide and list (R-899) if he prefers; 2, 5, 6
and 7 change what a round holds or what a rule is, so they are his.
