# Decision engine redesign: plan

A plan, not the current state: `docs/SPEC.md` still describes the engine as built. This file is replaced as steps land
and removed once SPEC.md describes the new structure. Its rulings are R-292 to R-309 in `docs/RULINGS.md`.

**Since 2026-11-30 the plan is `docs/PLAN.md` (R-897 to R-904): "Steps" and "Build plan from here" below are history.
"Family 4" and "What waits" stand, family 4 now in three parts (R-903, amending R-889).**

Status (2026-11-30): steps 1 and 2 are built and on main. `bundle-4` was merged (R-892), the one rebuild ran and was read
(521 counted matches, 30,997 plays, 323 Classic rows, 15 of 15 truths), and the old decision kinds, the old node models,
the causal map and Discovery are retired (R-893, R-894: one copy on the branch `archive-old-engine`). Step 3 is dropped
(R-843 to R-845). Step 4, family 4, is ruled and not built ("Family 4"). What is held for more matches is under "What
waits".
The method changed on 2026-11-13 (R-450 to R-454, after his review of the first 35 cases found 7 of 24 read correctly):
his marks are kept as a test (the review key), the reading is checked on a development set after every change, reviews
are by whole games, the golden moments page is retired, and one family, the flag decision, is taken to the end goal's
test before the others are finished (see "Steps", "Build plan from here" and "Tests").

## Why
The two scored blind rounds showed the decision tier cannot say whether a call was right, whether it was executed, or
what it led to: the model's call equalled the usual play in 11 of 16 picks; 8 of 16 picks moved win chance by under
1 point; 9 of Denning's 16 calls were priced on fewer than 5 similar cases (3 on none); options were 5 second movement
labels ("pushed, fell back"), up to 16 a pick.

## Agreed with Denning
- A choice is read over 20 to 30 s; outcomes at 90 s and about 3 minutes, hard results beside win points.
- At most five options a pick, in a player's words, plus "Other".
- No blind tests (R-843): the test of the advice is the held-out advice test, with his sealed judgement lines as the
  test of verdicts.
- A call gets one of three verdicts: right, wrong, no clear difference. Execution is read before the result, and the
  enemy's execution is scored too.
- The decision card replaces the TQs. Round 3 is void.

## The structure: six layers
The first four are the decision (macro); the last two are execution (micro), scored for both teams.

| Layer | Question | Example |
|---|---|---|
| Family | Which decision is this? | Answer to a split |
| Scenario | Which version of it? | A three-player split enters the base, mains even at the stand |
| Call | What did the team choose? | Mirror with three |
| Shape of the call | Who went, when, which way? | Two damage and a monk, 12 s after the split left, by the front door |
| Objective | What was the play for, and was it played for that? | Hold the pit NPCs until the base res |
| Mechanics | How well was it carried out? | Interrupts, strips, kiting, damage against the usual |

### Families
| Family | Trigger | Scenario set by | Calls | Replaces |
|---|---|---|---|---|
| 1 Flag decision | an enemy player leaves main, the res shrine or the base to run; a boost is coming; own flag in hand | where both mains are, flag lead, enemy backup in hand, own flag in hand, seconds to boost, who holds on each side | runners (none, one, two: R-305) with where the rest go: stay at the stand, fall to footmen, retreat to the pit, push their flagger, push the flag through as a team | enemy_pickup, boost_clock, eight_v_eight_or_flag, runner_choice |
| 2 Answer to a split | an enemy group leaves main and turns out to be a split | split size and make-up, defenders home, flag state, numbers at main | no answer, one defender, mirror, two monks, add one, full collapse | split_in_base, who_defends |
| 3 Numbers advantage | numbers differ where the mains meet | source (runner away, split elsewhere, kills, wipe), how long it should last, res timer | up: stay and kill, push their flagger, run again for a backup, push the pit for NPCs, chase DP, take the flag and reset. Down: fight on, fall to footmen, retreat to the pit, trade with a split | power_play, after_wipe, npcs_or_dp |
| 4 Game plan | a slow clock, read when the state shifts | morale, NPCs, Lord damage, clock, fights so far, match-up, map | fight at main, split game (solo, two, three, 4v4), turtle, play for 28, push for the Lord | split_or_stay, play_for_28_or_lord, late_game |
| 5 Engage or wait (dropped, R-799) | a stand-off: mains apart, no damage traded, incl. the opening | who gains from what is ticking, builds, positions and NPC cover, map | advance to fight, take the flag first, hold position, split first | new |

Families 1 to 3 are step 2; 4 is step 4 (the old kinds it replaces keep running until then). Family 5 is dropped
(R-799, 2026-11-27): the opening is captured in the flag family (R-520, R-590, R-611).
Family 3 as a family of its own is withdrawn for numbers from kills (R-557, 2026-11-20): that is a state and a matter
of execution. The numbers a team chose to make belong to family 1 (a runner) and family 2 (a split, a collapse, and
the main fight while a split is out); big advantages (three or more kills, a wipe) stay with family 4.
offence_or_defence becomes part of the objective layer of a fight.

### Shape, objective, mechanics, map
- **Composition** (who): compared on properties (healing, NPC damage, speed and escapes, snares, self-defence), not
  class names. Always a decision. **Route** (which way): a named route from the labelled map, compared on route
  properties (length, passes footmen or archers, chokes, teleporters). Always a decision. **Timing** (when): a delay is
  a decision when something was being gained elsewhere (a live numbers advantage at main), execution otherwise; the
  card shows what the delay gained and cost either way. Intent is not in a replay: the timing rule is a proxy.
- **Objective**: each call in each scenario has a job with a success test read across the whole map (three players
  splitting into four defenders succeed by surviving and holding them while main plays 5v4; NPCs are not required).
  Playing for the wrong job is an execution fault of kind "objective", apart from mechanics. This builds the causal
  map's `A.jobs` node. The job table is a definition (Claude drafts, Denning rules); each job is then tested on
  held-out matches.
- **Mechanics**: the existing execution nodes and forensics, read before the result, for both teams.
- **Map**: moments are compared across halls, weighted by map features, never restricted to one hall; a single-hall
  reading is shown when the hall has enough cases. Labelled maps add entrances, door path lengths, the collapse path,
  NPC cover and teleporters to today's three numbers.
- **Hall features** (R-310 to R-314; `data/maps/hall_features.json`, `knowledge/guild-halls.md`): a hall can add
  options to a scenario or a scenario of its own. Flag route choice (Druid's Isle, Isle of Jade, Imperial Isle) is
  read from which labelled flag run the carrier followed, and is execution of the flag run on all three, not a
  decision (R-879, R-882, amending R-312); the vine seed itself is a decision (R-878). Object control (vine seed, gate
  lock and levers, repair kit and trebuchet, health shrine, flame sentinels) is a family 4 decision with its own state
  (seed capped, gate open, kit position, shrine holder, sentinels alive), read from positions since the replays carry
  no object events. The fall-back zones of a retreat are footmen, front door, pit, or front door and pit alone on the
  five halls without footmen (R-311). Environment areas (healing water, coral, acid, quicksand, tar, ice, lava, spores,
  miasma) are execution inputs: time spent in them, by role.
- Path distance must treat a teleporter as a hop of no length (R-316): a route drawn through one shows the full drawn
  distance (Isle of Jade's coral flag runs: 11,500 to 12,000 drawn, 6,700 to 7,300 walked; its back doors and Nomad's
  Isle's too). One-way and two-way teleporters are edges of no length in the walk graph; a labelled route's length is
  its walked length (`tools/maps/audit_labels.py` `walked`, the rule to carry into the engine). Today's three map
  numbers are straight lines and know no teleporters; this is fixed with the step 2 rebuild, not before.

## The decision card
(R-844: there is no one card built everywhere. The card is each family's own, at its fourth stage, the Flag advice card
the first; the match report is the match review; the query tool is rewired at the close, R-845. What follows is the form
those keep to.)
One format for match review and the query tool:
1. Situation (family, scenario, positions by named zone, flags and holders, stand and boost, morale, NPCs, Lord damage,
   builds, map, replay link). 2. Options (at most five). 3. What the team did (call
   and shape). 4. What followed (the consequence record at 90 s and about 3 min for the whole map, then win points with
   their range). 5. Verdict on the call, with evidence as rates; the shape is judged where the call was right.
6. Own execution: objective, then mechanics against the role benchmark and as a percentile among teams that made the
   same call. 7. Enemy execution, scored the same way. 8. Cases behind each number, with links to two or three.

Verdict rules: right or wrong is judged against the best alternative with enough cases in the same scenario, never by
this match's result; "no clear difference" when the range includes zero or cases are too few; execution is read before
the result; whether the job was achieved is a result, not an input; enemy execution is scored and never offered as a
fix; no number without its cases.

## Steps
| Step | Rebuild | Delivers | Gate |
|---|---|---|---|
| 1 (done) | none | round 3 void, rounds paused, blind page fixes, the map page | Denning labels the most played halls |
| 2 | one (bundle 4) | zones and path distance, the reading (records and story), families 1 to 3, calls read as allocations, the consequence record, the plays and their jobs | the reading gate (R-380, R-383, R-396); the decision gate (R-394); the review key, each kind of play at the mark he sets (R-450); advice test no worse |
| 2, within it (R-451) | none (on the branch) | the flag decision taken to the end first: its plays through similar cases to the held-out advice test, before splits, numbers and the Lord push are finished | the flag plays pass the review key; the advice test on unseen matches is read with him, whatever it shows |
| 3 (dropped, R-843, R-844) | none | no blind test and no card built everywhere: each family's card at its fourth stage; the query tool rewired at the close (R-845); TQs retired at the close | |
| with the close (R-846) | none | the one-click match report (R-800): its page lands with the close's merge, before or with the first Train batch | Denning approves the layout (agreed on the prototype, 2026-11-27) |
| 4 | one (bundle 5) | family 4 (family 5 dropped, R-799), win model stability, speed | as step 2 |

### Step 2 items (build order)
2.1 named zones from labelled areas (all 14 halls are labelled); 2.2 path distance along the walkable outline, with
teleporters as hops of no length (R-316), replacing the three straight-line map numbers;
2.3 departures (every leave from a main group, the res shrine or the base, labelled afterwards as run, split, collapse, retreat
or return); 2.4 event triggers instead of polls, one record a moment; 2.5 scenario from the state at the trigger;
2.6 the call as an allocation over 20 to 30 s (runners, where the rest are, defenders and their mix; never from damage
or deaths); 2.7 "forced" reads (a death in the read window) kept apart; 2.8 shape (composition properties, timing with
the gain-elsewhere test, route); 2.9 the consequence record, both theatres, 90 s and about 3 min; 2.10 similar cases =
same scenario first, then nearest on continuous variables, with a count that depends on the scenario's size; 2.11 jobs
and success tests; 2.12 enemy execution against the same role benchmarks; 2.13 an interaction pair must pass twice
before entering the win model; 2.14 retire replaced kinds, clean the causal map (202 hypothesis links and 12 duplicate
pairs today), rewrite SPEC.md.

Items 2.3 to 2.7 were drafted before the records existed and are rebuilt on them (R-351, R-362): a trigger is any
change the enemy makes to the map that the records hold, not only a leave or a numbers difference.

Adoption: kept only if the reading gate and the decision gate pass (see "Tests"), every Classic decision he has graded is read as he reads it and he says
the reading is ready (R-494, R-496), the held-out advice test is no worse than before (6 of 13 kinds clear at 506 matches), and the
readability test passes. The end goal has not been measured since the redesign began; R-451 brings that test forward
for one family so that the approach is checked before the whole of step 2 is built.

### Step 3 (dropped, R-843 to R-845)
No blind tests and no `card.py`: a family's card is its own, at its fourth stage (the sentence for one match moment;
the Flag advice card is the first), and the match report is the match review. `ask.py` is rewired to the new engine at
the close (a match and a moment in); its form for a situation with no match is decided after family 4. The TQ section
leaves the report at the close; forensics stay as the mechanics evidence.

### The match report (R-800, R-846: with the close's merge, before or with the first Train batch)
One click on the site makes a report on one match: the teams, the builds with skill images (as gvg.report shows
them), the map, the line-up, each team's chance of winning at the start, then the significant moments, decisions or
executions, that changed the win chance: what was done, the alternatives, how much the win chance moved, and what
the alternative would have looked like. Nothing of it is saved to the repository and there is no public store of
reports; it does not have to be a PDF. The engine may write a per-match moments file (unlisted engine output) after a
full run, and the button turns that file into the report in the browser. It starts with the families already built.
The layout is worked out with him in Opus chats; Opus builds it (`docs/OPUS.md`, "Scheduled") and Fable reviews the
exporter once, at the close.

### Step 2: where it stands (branch `bundle-4`, R-322)
| Stage | Items | State |
|---|---|---|
| A Map foundation | 2.1, 2.2 | built: `hallmap.py` (zones R-306, walked distance R-316, footmen reach R-320); `state.zone` and the three map numbers read it |
| R The reading (added; R-341, R-362) | the records, the story, the line-up | reading step 1 built and its 17 thresholds confirmed (R-390): `moments.py` keeps split attempts and main team pushes, split fights, joins, leaves and swaps, ground moves, the flag record, who is on the pit NPCs, undefended splits; `story.py` prints from them. Reading step 2 built (the words of R-373, R-375 to R-378, each its own record: `flag_pushes`, the flag route in `flags_record`, `flag_lead`, `pregame`, `posture`, `timing`, `monk_counts`, `on_lord`); ruled on in R-399 to R-412 (a fifth timing choice, `onto_flag` on a main team push, thresholds confirmed, the stand-off record in place of posture, R-405 and R-411, and flag lead as a tally that counts the stand, R-408). Reading step 3 (the check) is next |
| B Decision moments | 2.3 to 2.7 | rebuilt on the records (R-351, R-362): family 1 from `run_starts` (when a runner goes to run, when the flag is under way, the boost), family 2 from `attempts` (a split sets out or grows; the call from its answer), family 3 from the numbers in the fight each main team stands in (R-351); the call read from the records in the window (runners, a split, a push in, pushing the flagger, `way_out`, `ground`), with every verb the team used kept beside it (`verbs`) |
| C The decision gate | test | passed 2026-11-12 after R-421 (`golden.py gate`): part one on his notes (`data/model/golden_key.json`, Claude's reading of them, two moments not scored, one accepted miss and one accepted call, Crew v One 8:02, R-422): 12 of 12 found, every part of the scenario and the call passes; part two, comms: 65 of 105 read the same call (61%; his mark 60%) |
| D Depth | 2.8 to 2.13 | under way. Built: the shape of the call (2.8: `shape()`); the consequence record (2.9: `consequence()` at 90 and 180 s, R-412); the plays and their jobs (2.11: `jobs.py`, R-423 to R-449: the call as an allocation, each play with its job, its test and its own clock; a split read phase by phase from when it reaches; Shadow of Haste runs set aside); the review key and its scorer (R-450: `data/model/review_key.json`, `tools/golden/review.py`; set 1 = his 35 rows, 28 checked, all passing, three checks open) and the development set (R-453: 37 matches, under a minute). Next: the whole-game review (R-454), then the flag family to the end (R-451: similar cases 2.10 for the flag plays, with strength R-432 and the hall R-436, then the advice test). After that, as each kind passes the key: similar cases for the other plays, enemy execution (2.12), the interaction rule (2.13), NPC damage by class of bar (R-433), win points in the record, the four proposals left of R-324, the radius checks |
| E Close | 2.14 | under way, in the order agreed 2026-11-23: the new trim part (done, on main: the file beside each replay); the engine on it (begun 2026-11-24: the reader, flag returns R-481, the Lord record R-632 to R-635; then degen, attempts, prots and recaps, strips, the hold, energy on his word); then the close (side by side for one rebuild R-323, retire, causal map, SPEC and METHODS, readability, the list of R-398, merge, rebuild on the same matches): done 2026-11-30 (merge R-892, the rebuild, the old kinds retired R-894) |

Scenarios as first drafted (the key the cases are grouped by; the rest of the state rides along for similar cases):
family 1 = what set it off (an enemy player leaves to run, the enemy's boost is 30 s away, an own player picks up a
fresh flag) x who holds the stand (7 in use, 39 to 2,630 cases); family 2 = split size (1, 2, 3, 4+) x who is home
(nobody, a defender, the main group) (12, 25 to 787 cases); family 3 = up or down x why the short side is short
(kills, a runner away, players split elsewhere, a wipe) (8, 33 to 2,562 cases).

What that draft showed: the family 1 call list has no option for a main group fighting in the field (39% of flag
decisions: backside 14%, push side 14%, enemy base 9%), and the family 2 list none for three or more defenders against
a solo split or other uneven counts (27%). The rebuild on the records takes its words from his notes and commentary.

### Build plan from here
1. **Reading step 2: the words** (R-373, R-375 to R-378): built. Pushing the flagger (its own record, R-371); flag
   route and flag lead (a full flag and half a flag up, R-375); the pre-game flag; posture (R-376; family 5 itself
   was to stay in step 4 and is dropped, R-799), the four timing choices (R-377), monk counts in the main fight and who is on the Guild Lord
   (R-378). Ruled on in R-399 to R-412: posture gave way to the stand-off (R-405, R-411), flag lead is a tally that
   counts the stand (R-408); posture and timing statements outside those are set aside in the line-up (R-414).
2. **Reading step 3: the check.** The golden stories are regenerated (draft 6), compared with the 13 blind notes, and
   the line-up rescored. Denning's one review of the held-out misses is done (R-416): the reading gate is passed
   (171 of 188 things seen, 91%, on the engine as reviewed; 186 of 186 after the fixes of R-417 and the rulings of R-418, draft 8 of the stories).
3. **Denning approves the story's form** on golden game 1 (R-395).
4. **Stage B rebuilt on the records**: triggers, scenarios and calls for families 1 to 3.
5. **Stage C: the decision gate** (R-394).
6. **Stage D: depth**, in this order since R-450 to R-454:
   a. Built: shape, the consequence record, the plays and their jobs (R-423 to R-449), the review key and the
      development set.
   b. **The whole-game review** (R-454, R-491 to R-497): one fresh game at a time, every situation put to him with
      the engine's confidence that it is a decision; he grades it (Classic, Visible, Weak, No decision), says whether
      the engine read it as he does, marks the calls and adds what the engine missed. A Classic decision not read as he
      reads it is fixed first, at the root (R-465); the other grades are watched and built from only when a fault shows
      in two games. The games marked before 2026-11-15 are history and the engine of that day is the baseline. After
      about three games the confidence bands are fitted to his grades. There is no pass mark: he says when the reading
      is ready (R-496). Rare plays that a few games cannot show (the Lord push, the part-run, leaving before a res)
      are topped up with picked rows.
   c. **The flag family to the end** (R-451), once he says the flag plays are ready (R-496): similar cases for the flag plays (2.10: the
      same scenario first, then nearest on the continuous variables, with strength, R-432, and the hall, R-436), the
      better call by the consequence record, and the held-out advice test on the branch (does a team that made the
      better call do better on unseen matches). Read with him whatever it shows: it is the first evidence on the end
      goal since the redesign began, and it decides whether the rest is built the same way.
      Built 2026-11-18 (R-538; `cases.py` on the branch, report in `data/model/flag_cases.json`): the price of a result
      (a small stand-in for the win model until stage E: strength gap, flag lead, death penalty, morale boost, pit
      NPCs, Lord health), the nearest cases, the verdict, the held-out test. First reading: for the answer to their
      run no call is clearly better in four cases of five, and following the advice shows no gain on unseen matches;
      at their boost, running a flag is clearly better in a third of cases and holds on unseen matches in the priced
      result, not yet in how matches end. Read with him; what follows from it is his to say.
      Since (R-539 to R-544): the answer to their run is read at fixed seconds after their runner set off (15 and
      30 s) and judged 60, 90 and 180 s on, the reading to the end of their run having taken in every run of theirs
      that came to nothing; builds come in as properties; the opening is a different decision. Read at 15 s the
      advice (mostly "no runner yet") holds on unseen matches at 180 s and in how matches end: a lead to follow.
   d. The other kinds as he says each is ready: similar cases, enemy execution (2.12), the interaction rule (2.13), NPC
      damage by class of bar (R-433).
      Built 2026-11-23 (R-572), each a record or a report that moves no play: execution for both teams by the same
      measures (`execution.py`, `cases.py execution`, with a team held in its base, R-621); NPC damage by kind of
      bar (`npcpower.py`); the pair rule (`model.steady_pairs`: a pair passes on two halves of the matches); stage 1
      of the decision to split at all (`jobs.split_ticks`, `cases.py split-at-all`); what is at stake tested against
      his grades and not kept (`tools/golden/stake.py`).
7. **Stage E: close**: old and new decision kinds side by side, SPEC.md and METHODS.md rewritten, the readability
   test, the list below, the merge, then one rebuild.
8. Training chunks and Discovery resume; then the sealed judgement lines as the test of verdicts (step 3 is dropped,
   R-843, R-844) and step 4 (family 4; family 5 is dropped, R-799). At every batch's report: "What waits, and when
   each is taken up", below (R-867).

### Before the next training run (R-398)
After the engine is built and before the rebuild, Claude goes through this with Denning:
1. Check that this file and SPEC.md are accurate or need updating. (Done at the close: SPEC replaced before the merge,
   R-891, and brought to the retired state with this file's status line, R-894.)
2. Review the rulings: condense what can be, move "rules" that belong elsewhere, drop those no longer needed, add or
   amend. (Begun, R-452: `docs/DEFINITIONS.md` holds the current definitions for counting players, flags, splits,
   collapse and the Lord push; the other topics remain.)
3. Review the repository for old, outdated or unneeded files. (Done 2026-11-24, PR #6: `tools/wiki_scraper.js` and
   `exports/gw1_gvg_reference.md` deleted, the four merged map branches deleted. Left for the close, with the merge of
   `bundle-4`: the old engine's data files (`data/model/lord_gvg.json`, `usual_play.json`, `advice_test.json`,
   `discovery*.json`, `behaviour.json`, `link_log.json`, `blind_tests.json`, `golden_stories.json`) as their modules
   are retired.)
4. Remove the Templates tab from the site (R-526: "No, remove", asked because he had saved a template there). (Done
   2026-11-24, PR #6, the save buttons with it.)
5. Remove the Meta tab from the site (not used); and the Golden moments page (R-454), keeping
   `golden_moments.json`, `golden_key.json` and the gate. (Done 2026-11-24, PR #6: the Meta tab removed; Golden
   moments and Blind test hidden from the Model tab's list, still reached by direct link, their data untouched.)
6. See whether the skills need updating from the wiki. (Done 2026-11-29: he ran the button, 1,235 skills pulled
   (main 4e56a37). No cast time, recharge, energy or id changed: Revive Animal's wording, the progression tables of
   Caltrops and Balthazar's Pendulum, three wiki bug notes (Diversion on Dash (PvP), Animate Flesh Golem). The engine's
   own tags, `data/model/skill_tags.json`, are not written by the sync. The sync's missing cast times stay for later,
   R-765.)
7. See whether the model pages (structure, results and the rest) need amending to match the approach taken. (For the
   close: the Model pages and the Mechanics pages Structure, Results and Finding new variables describe the old
   engine.)
8. Any other outstanding items, questions or rulings he has not addressed.
9. Cut the repository's README down to a link to the site and the Data sources section (R-524). (Done 2026-11-24,
   PR #6.)
10. Remind him of the held flag cards (R-554: "make sure you remember to write them as I will probably forget"): the
    flag in hand, with R-553 built (no runner while the next flag is already up is a flag-in-hand decision), and the
    double run from the side of the team that sends its second runner. Write them once more matches are trained.
    (Done 2026-11-29: put to him; they stay held until the first new training batches, R-867, and their step is
    "What waits, and when each is taken up", below.)

### What waits, and when each is taken up (R-867; checked at every batch's report)
Nothing here is built before its line is crossed. After the rebuild, at every Train batch's report, Claude reads the count or the check named beside each item and brings him the
ones that have crossed it, with what the data says; he does not have to remember them.
1. **The held flag cards** (R-554, R-867): a flag in hand (R-553 is built first: no runner sent while the next flag is
   already up is a flag-in-hand decision) and a double run from the side of the team that sends its second runner.
   About 220 cases on 2026-11-20, fewer with the line at 6 September (R-864). The line: the first new training
   batches are in, and the scenario's held-out test has 30 cases on each side (`cases.MIN_PLAYS`), so that it no longer
   reads "too few to call". Then the card is written and put to him as the other flag cards were. (R-957: the
   line becomes R-945's limit on how far a like spot may be; the cards are written once, in round 3.)
2. **The kinds of missed chance and good play that fail their check** (R-848): an interrupt ready on their monks and
   none landed; a strip before a burst; spell immunity on the target; too deep and a monk following (R-834); Aegis
   already on him as the first skill lands (the second trial, at R-861's 300). Each is read again on every full run
   (`cases.py attempts`, `cases.py positions`). The line: family 4's bundle, where each one that passes on unseen
   matches is built; one that passes on two runs before then is brought to him at once.
3. **An even main fight of 6 v 6 or fewer** had no execution row (R-868): taken up, round 2 (R-914).
4. **The decision to split at all, stages 2 to 4** (section 27 of the notes): round 4, with the game plan (R-955).
5. **Run again's gain on unseen matches** (R-856): overtaken by its worked example (R-957, R-950).
6. **The halls with an object and no match since 6 September** (Warrior's Isle, Isle of Wurms, Frozen Isle, Burning
   Isle: R-878, R-879): their matches are counted at every batch's report; a hall is taken up at 30 counted matches.
7. **Death penalty as context or execution of a spike** (R-875): taken up with the checks of the price (R-957, R-946). (The obelisk
   on Isle of Meditation, R-880, no longer waits: round 2, R-924.)
8. **Discovery on the families** (R-894): folded into his model of the report (R-957), no longer built apart: a
   variable tried as one more thing matched on is R-945's measured weights, and as one more execution measure
   R-947's check; item 12 follows it there. As it stood: The old Discovery tested every variable of a catalogue against the old node
   models and went with them. It is built again on what the engine is now: a catalogue of variables from the replay
   and the file beside it, each tried as one more thing the nearest cases are matched on (does a family's held-out test
   read better with it) and as one more execution measure (does it go with kills or deaths on matches drawn again),
   only decision and execution variables offered, each after passing on two runs, and held for his approval. The line:
   the first new training batches are in; the design is put to him before anything is built.
9. **Healing on the pit NPCs, by which NPC and what kind of heal** (R-291: under area damage on balled NPCs common
   wisdom heals an archer over a knight, and the Bodyguard over the Lord while both are up; whether an enchantment on
   the Lord costs more than it gives, R-634). The old engine never built it and the new one reads healing on a team's
   own NPCs as one figure (`execution.py`, `npc_heal`). Taken up as a figure, round 2 (R-909); what is wrong in it is still his to rule.
10. **Three figures of the old Lord damage and pit nodes that left the tactics page** (R-873): a pit with four or more
   archers alive loses an NPC more readily (`P9`), two healers in the pit go with more Lord damage (`P10`), Lord damage
   is highest 20 to 60 s before the defenders' res and low in its last 10 s (`P11`). His lines stand; the figures are
   measured again from the Lord push record with family 4, and put back beside them if they hold.
11. **Control on a flag runner by where it lands** (R-288: far from the stand against near it). The execution readings
   carry the time a runner spent Crippled and the push on a flagger as one figure a play, not by distance. Round 2
   reads each snare on a runner with the seconds it cost (R-910); where it landed is kept on that record.
12. **Fifteen figures of the old matches that left the tactics page** (R-896): the commentary tool's thirteen on the
   old 144 matches (`comms_vars.py`), each beside a lesson which stands: a snare carrier among the defenders who
   collapse on a split (`S33`), a 3-player against a 4-player split (`S38`), a group with no healer (`P12`), the whole
   team merged before a push on the pit or base (`P13`), footmen lost (`P14`), a capture overcapped at once (`F36`), the
   player with a big death penalty (`K17`), damage put on the healers (`K6`, which read against its lesson), a turtle's
   record (`L11`), Cracked Armor on a spike's target (`X8`, which read against its lesson), a hexed spiker (`X9`), an
   interrupt before the spike (`X10`), a healer with no other healer in range (`M19`, his line); and Claude's two on
   24 matches: deaths in chains (`K11`, about 7 in 10 within 20 s of a teammate's) and Lord damage a second by
   profession (`L10`, the line itself gone). The line: with Discovery on the families (8), each measured again on the
   counted matches with the readings as they are now, and put back beside its lesson if it holds; `X8` to `X10` and
   `M19` first.

### Family 4: what it is to hold (gathered 2026-11-29 from this page, the rulings, `knowledge/guild-halls.md`, `gvg-rules.md`, `guild-lord.md` and the tactics page)
**Ruled already.** The calls of the table above (fight at main, the split game, turtle, play for 28:00, push for the
Lord); the big advantages (three or more kills, a wipe: R-557); object control on the halls (R-312, R-315); the kinds
of missed chance and good play which fail their check (R-848); an even main fight of 6 v 6 or fewer (R-868); the form
of the query tool for a situation with no match (R-845); the definitions of a stand-off and a turtle ("Definitions").

**The readings held over (R-889) are no longer held for one bundled change (R-903; `docs/PLAN.md`, 8):** the fixes go
in round 1, the reading of the game plan in round 3 (R-908), advice on game plans when the matches allow. As first ruled:
with family 4, in one change and one rebuild: the fix
to the flag tally (the following runner counted twice where his flag lies on the ground: notes section 22, its last
item, with the two lines and what they move); the cards at 60 s and 120 s in place of 180 s (R-887); who began a cast
under "Attempted, failed", a line for a player brought back by a resurrection skill, a flag on the record for a sum
whose parts reach nought before the death, Deep Wound left on him where no removal was a chance, and a missed heal judged
at later starts too where the first chance finds him with no health missing (found 2026-11-29: notes section 44, its last
item). It is built and
checked on a small set of games (the development set, 82 matches in 7 minutes; first count that set's games of each
plan on each hall and add games where a plan is thin), full reads only at its checkpoints, and it has a readability
test of its own, which takes up what the tests of 2026-11-29 left.

**The times a card is read at are not settled (R-890, amending R-887).** He asked for 60 s and 120 s in place of 180 s,
then said he is not sure those are the right times and that another, 90 s for one, may be needed. So the times are
chosen from a check and put to him before any card is written at them. What the third trial's files already show
(`flag_cases.json` at `bundle-4` cd0fbc4, 521 matches: the gain on unseen matches from following the advice, in win
points, with its 90% range; 120 s has no figure, its window having been dropped by R-544):
| The decision | 60 s on | 90 s on | 180 s on |
|---|---|---|---|
| Their run, our answer read 15 s after their runner set off | +1.3 (0.5 to 2.2), better | +1.1 (-0.1 to 2.2), no clear difference | +0.5 (-1.5 to 2.3), no clear difference |
| The same, read at 30 s | +0.6 (-0.7 to 2.1), no clear difference | +1.7 (-0.3 to 3.5), no clear difference | +0.8 (-1.6 to 3.3), no clear difference |
| Run again, read 15 s after our cap | +1.6 (0.1 to 3.1), better | +2.9 (1.4 to 4.4), better | +3.2 (-0.3 to 6.4), no clear difference |
| Their boost 30 s away | not read | +5.7 (4.2 to 7.3), better | +6.6 (3.2 to 10.6), better |

Three things show already. The range about doubles from 90 s to 180 s (more of the match has happened that the
decision did not cause), so 180 s is the weak one, as he felt. 90 s is no worse than 60 s, and for Run again it is the
clearest of the three. And the better answer itself moves with the time (their run read at 15 s: "a runner sent by
now" in 800 of 978 clear cases at 60 s, in 488 of 833 at 180 s), so the time chosen changes what a card says, not
only how sure it is. The check, in family 4's bundled change, on the small set first (Claude's, his to correct):
1. **Record, do not choose.** What followed is recorded every 30 s from 30 s to 180 s, a record beside the play with no
   card changed, so that 60, 90, 120 and 150 s can all be set side by side.
2. **Has the result played out?** For each decision, the priced result over those times: the time after which it
   stops moving is the earliest settled reading; a time before it shows only the start (the kill a stay was for has
   not come, their flag is not in yet).
3. **Is it still the decision's own result?** The held-out test at each time, the gain and its range: a time whose
   range is so wide that no answer reads better or worse is too late for that decision.
4. **Does the time change the advice?** The cards whose better answer differs between one time and the next are
   counted. Where two times agree on nearly every card one of them is spare; where they differ both tell something
   (the quick gain against the settled one).
5. **The game's own clocks.** The base res and the boost both run on two minutes (`knowledge/gvg-rules.md`): a window
   of 120 s holds exactly one base res wherever it starts, and one boost where the stand is held throughout; a window
   of 60 s or 90 s holds one or none by the second it starts on. Each time is read apart for windows with a base res in
   them and without: where the answer turns on that, the card says so or the time gives way to 120 s. The flag run's
   length on the hall (R-436) is read the same way: a time shorter than the run cannot show whether their flag got in.
6. **His eye.** Six to ten cards he has marked, each with what followed at every time side by side: he says which
   times tell the play as he saw it.

The rule, set before the figures are seen (a draft, his to correct): a card keeps two times at most, a quick one (the
earliest at which the held-out test tells the answers apart) and a settled one (the earliest after which the better
answer no longer changes on nearly every card). 60 s and 120 s stand if they pass; 90 s takes a place if it does
better. Each family is checked on its own: a plan of family 4 (a turtle, the play for 28:00) is a slower decision than
the answer to a run, and its times may well be longer.

**The halls with an object have almost no matches.** Recorded matches since 6 September, by hall (903 in
`data/matches/`; the counted replays are among them): Isle of Solitude 156, Corrupted Isle 144, Isle of Meditation 136,
Druid's Isle 124, Uncharted Isle 114, Isle of Jade 108, Isle of Weeping Stone 60, Nomad's Isle 27, Imperial Isle 25,
Isle of the Dead 9; Warrior's Isle, Isle of Wurms, Frozen Isle and Burning Isle none. Of R-312's object decisions
only the vine seed (Druid's Isle) and the gate (Isle of Weeping Stone) can be read and tested; the trebuchet, the
health shrine, the levers and the flame sentinels wait until the rotation brings their halls, and are not built before.

**Added by him, 2026-11-29** (of ten decision points Claude found no place for):
- **The answer to a turtle, and stepping out of one** (R-874). The team outside: hold the stand, boost and wait for
  28:00; push in; send a few a second way for NPCs (L11). The team inside: when it may step out, to stop a cap or to
  meet a res (Q1). Few matches, as he said: it reads "too few to call" until there are enough.
- **Footmen as a target** (R-876): a team fallen to its footmen (R-307) stands on ground the enemy can take away for
  the rest of the match by killing them; teams choose it deliberately. Four a side on Corrupted Isle and Uncharted Isle.
- **Isle of Solitude's teleporter is a route choice** (R-877): out from beside the Lord to the main field (R-309).
- **Covered already, withdrawn by Claude** (his questions were right): the answer to a Lord push and how many go to
  the Lord are the play for 28:00 and the push before it, with the attackers counted against the pit NPCs alive
  (DEFINITIONS.md, "The Lord push": R-640, R-641, R-446, R-148; the Lord's own enchantments are in the aggressiveness,
  R-634); the res clock is the base res as a decision (R-592 on) with the NPC job after kills (R-445).
- **Not added** (R-875): the last flag; Resurrection Signet now or kept; firing the trebuchet; death penalty as a plan
  (later, perhaps, as context or execution of a spike: a burst is most effective on a player who already carries it).

**The halls: the first-minute errands are decisions, and very important ones (R-878), with the rest he named (R-879,
R-880).** Each is read from positions, the replays carrying no object events, and none is built before its hall has
matches (the counts above).
| Hall | The decision | Where it sits | Matches since 6 September |
|---|---|---|---|
| Druid's Isle | The vine seed, one decision with four answers: kept home, put on its own circle, put on their circle, capped later (R-928); either team can take either seed, a vine stays up all match (R-930); both costs said as figures (R-929) | The opening (R-878); taken up in round 2 (R-924), specified by Opus (3.8 of `docs/opus/execution-round2-draft.md`), to be checked against the data before it is built | 124 recorded, 75 counted |
| Burning Isle | Kill the flame sentinels with the majority of the team at the start, or not | The opening (R-878) | none |
| Warrior's Isle | The repair kits: take one's own home, take it to their trebuchet, push for theirs | The opening and after (R-878) | none |
| Frozen Isle | Fight for the gate locks, or go back door | The split, its route (R-879: Claude's to settle; a decision, since the levers take players from the fight) | none |
| Isle of Wurms | Fight for the health shrine or not | With the split decision (R-879) | none |
| Isle of Jade, Imperial Isle, Druid's Isle | The flag the short way or the long (on Druid's Isle: over the vine bridge once the seed is capped, or the long way) | Execution of the flag run (R-879, R-882, amending R-312) | 108, 25, 124 recorded |
| Isle of Solitude | The teleporter as a route | The route of a split and of its answer (R-877) | 156 recorded |
| Isle of Meditation | Cap the top obelisk or not | Taken up in round 2 with the vine seed (R-924, amending R-880). A cap is one line with no price or verdict; a flag dropped there and picked up again is no cap (R-931): two caps in 80 counted matches by his reading (MBP v Dz 0:40, True v Apes 1:27), where "no capture in 40 replays" stood here before. The reading's first check is `other_stand`, which likely takes a put-down there for a cap (R-452) | 136 recorded, 80 counted |
| Isle of Weeping Stone | Gate control and the collapse through the gate | Object control (R-312, R-315) | 60 recorded |

**The vine seed can be read (found 2026-11-29; notes, section 39).** The vine way does not exist until the seed is
capped, so the first second any player stands on the middle of a base's vine bridge says its seed was capped by
then. On the 75 counted matches of Druid's Isle (150 bases): crossed by 1:00 at 18 bases, by 1:30 at 21 (in 21
matches, never both bases), by 5:00 at 47, in the whole match at 65; the first across is of the base's own team at
45 and of the enemy at 20. The engine as built says nothing of the seed: the player on the errand is counted as a
runner away or as a split (NwAy v ohno 0:20, One v Men 0:30), which in both he then was.

### The story so far (R-341; from Denning's notes on 14 golden moments)
His notes tell a match as a chain, and the engine is being rebuilt to read it the same way. What the notes use:
- **The map at any second** is a set of fights, each with its place, its numbers and who is in it: the main fight,
  a split fight, a solo split and its defender, a flag run being pushed, two groups posturing without engaging.
  Numbers are per fight ("2v3 back door, but main 5v4"); a player who casts a few skills from between two fights is
  support, not a player more.
- **Places, a ladder a fight moves along**: greater stand area, footies (front and back), front door, base, pit; a
  fight moving down a team's ladder is that team under pressure. **Routes**: through mid, through the pit, front
  door, back door, the portal, the short and the long flag way; route length decides who arrives first.
- **Flag verbs**: run, wait back for the second flag, hand off (to cap, to hold), cap first when a player down,
  overcap, match, double run (half, full), hold, push the flagger, support the runner, time taken to cap once at
  the fight.
- **Split verbs**: split (who, which door), defend (who; 1v1, 2v3), collapse, match or mirror (instantly, on time,
  late), swap who is in it, fall out or pull out, threaten, abandon, rejoin; undefended and taking NPCs. A split can
  be the build's plan from 0:00 (4-4), not a leave from main.
- **Main verbs**: fight N v N at a place, take deaths, retreat down the ladder, push in, fall out, full collapse.
- **Clocks and stocks**: the base res ("time": a kill before it, a death right after it), death penalty and boosts,
  NPCs (he often cannot see them; the engine can), builds (4-4 split build, spike, Lyssa dervish, WoC).
- Some movement has no purpose he can name ("not sure what this play is"); the engine may say so too.
Decisions are then the points where a team chose one of these verbs in a given map state; the three families remain as
groupings, but a trigger is any change the enemy makes to the map, not only a leave or a numbers difference.
Built on the branch as records (R-362: the record is the work, the story only prints it): the flag's lives and the
flag record, every fight with its place and numbers, split attempts and main team pushes, the split fight kept as one
record (R-365), joins, leaves and swaps, ground moves, who is on the pit NPCs, undefended splits, and (reading step 2)
pushing the flagger, the flag route, flag lead, the pre-game flag, the stand-off, the timing choices, monk counts,
who is on the Guild Lord. Not yet in the records: a threat, the hand-off to hold, a flag pushed while it is held inside its
team.

## Execution (the micro answer; R-701 to R-752; the catalogue of every why is `docs/EXECUTION.md`)
Built on `bundle-4` before the close, so it lands in the same rebuild (R-322) and nothing the old engine knew about
execution is lost when its nodes and the TQ code retire. It takes in the handoff's earlier items on the rest of
degen (R-649), interrupt attempts (R-639), what each prot did and the recaps (R-636) and who stripped what (R-637).
What a fault is (R-713): a missed chance, something there to be done that was not done, or done out of time. No
cost model a fault and no ranking: each kind of fault is checked once, on unseen matches, that teams who take the
chance do better (a kind that fails, or reads backwards, R-285, is never told as a fault); every missed chance of a
checked kind is then listed. Execution is read over the whole play, each kill attempt to its own outcome (R-710).

| Stage | What | Done when |
|---|---|---|
| X1 Carry over | Into `execution.py`, what the old nodes measured: spike spread (supported in fight outcome and power play), spikes on healers, casts while Dazed, Blind on their frontline apart from defensive Blind, the right hex removed, strip value and strips on the best target, control on a runner (Cripple, knockdowns, pushers, snares near), a split's escapes in a collapse, and the burst inputs of kill conversion (healers in range, a prot on the target, health ceiling, hexes, distance from his group). The old row builders and chains no longer need `tq.py`. The window becomes the whole play (R-710). | every old execution input has a home; development set and key pass; plays unchanged (`compare.py`) |
| X2 New measures | The spike package (R-708: damage, strip, pressure on his monks; the together window measured); target choice against the job (R-702, R-709; knockdown, interrupt, damage and strip targets); healing available at a death (R-703, R-711: monks in reach, energy over the excuse line, heal or prot off recharge, not busy); res attempts and what stopped them, giving ground, converting an advantage, environment areas (R-712); gvg.report's attempts, prot records and recaps read (R-636 to R-639, checked first, R-707); casting efficiency into the measures and the death accounts (R-704). | each measure checked against the raw record; development set and key pass |
| X3 Which chances matter | Each kind of missed chance tested on unseen matches against its outcome: the kill attempt (did the spike kill), the death, the numbers advantage converted, the split holding, the run capped or stopped, a held team's losses; against the same role and the same kind of play. | a list of checked kinds, each with its evidence, and the kinds that failed |
| X4 Said on the row | Each play: own team's missed chances, then the enemy's apart; each with what was there (the skill ready, the monk in reach), the replay time, and nothing ranked. In the death accounts the same. On the Game review as an Execution view. | the sentence reads in his words |
| The catalogue (R-716 to R-752) | Between X4 and X5: every why of `docs/EXECUTION.md`, in its five stages (the built kinds on the new rules; the skill data and its tags; what the records already show; the ledger and the pressure attempt; the readings from positions), then X4's sentences again on the full list. | each stage's own line in `docs/EXECUTION.md`, "Order of work" |
| X5 Check | After the catalogue is built (R-752): he marks execution on two or three graded games (R-713); his marks go in the key; full run, truths, `npcpower.py bench`, forensics benchmark. | his Classic execution rows read as he reads them |

## Tests
- **The reading gate: the line-up** (R-368 to R-397). Denning's timestamped commentary on 7 games and Maga's comms on
  9, filed as paraphrased statements (`data/lineup/`; 16 transcripts, 1,121 statements) and checked against the story
  by `tools/golden/lineup.py`. Twelve transcripts are for building; four are held out (`data/lineup/held/`, R-370,
  R-397) and never read line by line before the gate. The gate is 90% agreement on things seen happening in the
  held-out games (R-380, R-383). He reviews their misses once; after that review only the engine's own misses count,
  and if it still fails they are fixed, the four games become building games and two new timestamped games are needed
  (R-396). Reviewed on 2026-11-12 (R-416): 7 confirmed, 8 withdrawn, 18 stand; 171 of 188 (91%) on the engine as
  it stood, so the gate is passed and the four games are spent. Before the review, with R-399 to R-404 built:
  building 422 of 426 (99%), held-out 163 of 196 (83%), not yet reviewed. The statements checked before are unchanged
  (365 of 365, 136 of 162); posture and timing statements that are not a true stand-off or a deliberate hold are set
  aside (R-414: 7 building, 15 held out).
- **The review key and his grades** (R-450, R-491 to R-497): every row he has marked, with his words and the checks
  read from them (`data/model/review_key.json`), scored by `tools/golden/review.py` on the development set (R-453)
  after every change to the reading. From 2026-11-15 a game is graded his new way on Model > Game review: each
  situation is shown with the engine's confidence that it is a decision (`tools/golden/confidence.py`: how steady the
  reading is when every draft number is moved a quarter and to half and double), he grades it Classic, Visible, Weak
  or No decision, says whether a decision was read Correct, Partly or Incorrect, marks the calls, and adds what the
  engine did not read. Only a Classic row binds: the engine must read it exactly as he does, and it is fixed first.
  Visible is a rate to watch, Weak teaches the confidence to read low, No decision should stop being read; for these
  a fault is built from only when it shows in two games. The rows marked before that day (317, of which 120 carry
  passing checks) are history: reported, never blocking. There is no pass mark: he sees the marks after each game and
  says when the system is ready for bulk training. The baseline engine is the branch `baseline-2026-11-15`.
- **The blind check**: the 13 notes Denning wrote before seeing any engine story; Claude compares each rewritten
  story with them (R-354). He marks the story of game 1 only, for its form (R-395).
- **The decision gate** (R-394, replacing how R-327 is scored; the golden moments page is retired, R-454, and no
  more moments are labelled there, but these 15 and their key stay as this gate): on the 15 golden moments (R-382), the scenario and
  the call read from his notes, not the drop-downs (R-341): the moment found in 9 of 10, each part of the scenario
  and the call in 8 of 10. And on the comms: where a team says what it means to do, the engine finds a decision there
  and reads the same call (228 such calls filed; the pass rate is set when first measured).
- **Verdicts**: his sealed judgement lines (R-372; 65 filed) test the decision card's verdicts in step 3. Never fed
  in as rules.
- Held-out advice test; readability test (also the cards). No blind test (R-843).

## Rulings
Confirmed by Denning on 2026-11-09 and appended to `docs/RULINGS.md` as R-292 to R-305 (R-296 widened to a player
leaving base; R-304 offence or defence in the objective layer; R-305 the double run). His answers to the open
questions: the timing rule is right (R-297); a blind pick says what a leave became, because players can usually tell
(R-296); the down side of a numbers advantage is its own decision (R-301). Later rulings that changed this plan:
R-341 (think as his notes do), R-354 and R-395 (the golden test), R-362 (the record is the work), R-368 to R-389 (the
line-up), R-390 to R-393 (thresholds, own footies, a split whose main team is dead), R-394 to R-398 (the gates, the
held-out folder, the list before the next training run), R-423 to R-449 (the jobs and his review of them: per-job clocks, the call as an
allocation, the flag grid, both sides of a split, collapse, the nine added calls, the Lord push as a moment),
R-450 to R-454 (the method: the review key, one family to the end first, the definitions page, the development set,
reviews by whole games in place of the golden moments page). The current definitions are in `docs/DEFINITIONS.md`.

## Definitions
Ruled 2026-11-10: at a place = more than half of the group's living players inside the labelled area (R-319); fell to
footmen from the Footman labels and the measured reach (R-320); something gained elsewhere = a live numbers advantage
at main, NPC damage in progress or a boost about to land (R-321); a departure's purpose is fixed 60 s after the
leave, or earlier on a pickup or on entering the enemy base (R-325). Still needed: the job table (Claude drafts in
stage D). For step 4: a stand-off, a turtle. The thresholds are in `common.py` on the branch; those of the reading are
confirmed (R-390).

### Reading the flag (R-305, R-339, R-340)
A team has one flag. Its life runs from the pickup at the spawn to the capture or to its return to the spawn (not
recorded; read from the next pickup being at the spawn). A pickup dropped within about 5 s without a capture is not a
carry. Each life is labelled afterwards by what the players went on to do: single run; hand-off to cap; hand-off to
hold; double run with each player half running; double run with each player full running (R-340's four forms). Drafted
as `Moments.flag_lives` on the branch (`python3 moments.py flags`): of 5,977 lives in 506 matches, single run 36%,
returned 19%, hand-off to cap 15%, double run full 14%, double run half 7%, open at the end 9%. Not yet read: the
hand-off to hold. A capture gvg.report recorded with no pickup is given its pickup (69 of 5,245 captures); a return
the observer missed is read from the flag being back at the spawn (R-389).

## What the labelled halls show (all 14 labelled; the first three in detail)
- The labels read cleanly: equal rosters on both sides, flag runs that start at the replay-derived spawn and end at
  the stand, routes wholly on walkable ground. Sides are assigned by the nearer Guild Lord.
- Areas overlap by design (a pit and its choke points sit inside the base hull): the zone of a point is the smallest
  labelled area containing it, cut to the walkable ground (R-306).
- "Fell to footmen" is not an area on the map: it is the team standing where its footmen are engaged in the fight
  (R-307). Read it from the footmen themselves: the team's fight is within reach of its living footmen (they deal or
  take damage, or the main group is close enough that they would).
- Isle of Meditation has two stands. All 279 recorded captures in 40 replays are at the tower stand (morale); none at
  the obelisk, so obelisk control and the fireballs it turns on are not in the replay data; it is almost never used
  (R-308), so it is not modelled. The gate nearest neither
  base opens from outside; the two nearest the bases open from the lever inside; the paths to the outer gate carry
  Miasma (5 pips of degeneration, not removable, spreads to adjacent players).
- Isle of Solitude has a one-way teleporter in each base near the Guild Lord, out to the main field: a split's escape
  route and a path that bypasses both doors. Direction confirmed (R-309): in beside the Lord, out on the field.
- Route direction: front and back doors are drawn from inside the base outward; flag runs from the spawn to the stand.
- All 14 halls are labelled (43 to 60 labels each). `tools/maps/audit_labels.py` checks them against R-310 (pit
  roster, one res shrine and flag spawn a side, equal NPCs, mirror partners, doubles); step 2 starts only when it reads
  clean. Isle of Solitude's two flag spawns and Isle of Weeping Stone's outer archer are settled (R-318).

## Risks
Thin cells at 506 matches (many cards will read "no clear difference"); intent is not recorded; hindsight labels suit
analysis but not the blind test's question; longer reads risk recording the fight's result (positions and commitments
only, forced reads apart, the pre-trend check stays); the win model prices every decision (hard results do not depend on
it); stronger teams choose differently (strength stays in the adjustment); the replays lack energy and line of sight.
A threshold's effect can be tried without editing the engine: `thresholds.py sweep` (records added or removed over the
matches, statements gained or lost on the building games). Added 2026-11-11: the line-up checks that what was said is in the story, not that the story is free of extra lines, so
a change that adds lines can look like a gain (count the records over all matches beside every score:
`tools/golden/thresholds.py`); the held-out set is four games, and once reviewed it is spent; the decision gate's
golden part rests on 15 moments, so the comms calls carry most of its weight; main's engine is frozen at 506 of 606
matches until the bundle lands.
