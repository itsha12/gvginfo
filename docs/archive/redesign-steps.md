# REDESIGN.md: the steps (history)

Moved word for word from `docs/REDESIGN.md` on 13 December 2026 (the documents clean-up, R-1146). The plan is
`docs/PLAN.md` since 30 November (R-897 to R-904). Headings kept as they were.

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
