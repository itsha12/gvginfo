# Changelog

Dated session log of the GvG Info analysis engine and portal, newest first. Entries were moved here from docs/HANDOFF.md and tools/replay_analysis/METHODS.md, which now hold current state only. Future sessions add at most ten lines each at the top. Decisions in these entries that are still in force are numbered in docs/RULINGS.md.

Entries before December 2026: `docs/archive/changelog-2026-11.md`. At each month's turn, the month before last moves
the same way (`docs/archive/changelog-YYYY-MM.md`).

## 2026-12-19 (Tolkano times corrected; documents and one guard, no engine or key file)
- Times given as Tolkano's since 18 December, and in some Fable reads of 11 and 12 December, were 7 to 13 s early: ours less `ours_less_tolkano_s`,
  which is the difference in the games' lengths. Each cited game's clock was set by its deaths; the times are corrected in place (ENGINE_NOTES, PLAN,
  RULINGS, HANDOFF, the Fable reads). Four games have no deaths on Tolkano and say "our clock".
- The rule stands in WORKFLOW 11, `tools/tolkano/tolkano_ids.py` and the `about` text of `data/tolkano_ids.json`.

## 2026-12-19 (Opus builders, push or split, not clear)
- His yes (R-1251); main 107696fa, the merge of `r12-unclear`: a split by the front door with somebody who has been on their live flagger and nobody gone for the NPCs yet is "push or split, not clear", no verdict for either team; a split again from the second one goes (jobs C6, A4; ENGINE_NOTES 86).
- Check 50520340643: 0 errors; 7,293 plays to 7,326; 70 splits in 23 games marked, 46 of them no splits by the builder's reading; six real splits lose their whole verdict.
- The key (750350d6): seven Classic rows and p3-2 ask for the new name; the gate passes with two owed, p8-7 off the list. RJT v RACK 0:30 is a known miss (PLAN 9).
- The report, its sentences and the Situations page pass over the new name until those lanes open.

## 2026-12-19 (Opus builders, the late splits' numbers)
- His yes (R-1249); main a39f9736, the merge of `r12-split-merged`: once a split's group is merged with the rest of its team in one fight (R-1094), its players and its defenders there count in that fight's numbers; the split is told as before (job A2; ENGINE_NOTES 85).
- Check 50506599716: 0 errors, the gate passes with the three owed; 7,279 plays to 7,293; 31 numbers entries in 23 games (9 new, 21 changed, 1 gone), one false and one doubtful. Ending the split itself by R-1094 was counted and is not built (job C5).
- The narrow push on the flagger failed twice (jobs A1, A3; R-1246, R-1247). After a count (job C6, R-1248) the mark "push or split, not clear" is being built in its place (job A4, R-1249).
- New known misses in PLAN 9.

## 2026-12-19 (Opus builders, leaving a fight; Isle of Solitude's halves)
- His yes; main ce0cfe61, the merge of `r12-land-22`: a player leaves his fight from when he walks away from its enemies and his team mates who stay (R-464), a capper's walk home ends when he is back with his team (R-1231), a death is filed under the fight that holds him (jobs F2 to F5; ENGINE_NOTES 84).
- Isle of Solitude: side A's Guild Lord label put right, and the halves of the field meet at the stand (R-1243; jobs S1, S2; ENGINE_NOTES 39).
- Check 50445351644: 0 errors, the gate passes with the three owed; 7,244 plays to 7,279 (Solitude's ten games 759 to 789, the rest 6,485 to 6,490). Of his marked rows p11-1 flips one open check each way.
- Ruled and not built: where a split begins on Solitude (R-1243 to R-1245; jobs S3, S4 tried, neither landed). The push on the flagger's whole form failed and is closed (R-1246).
- New known misses in PLAN 9. Being built: the narrow push on the flagger (job A1); being counted: splits that read too long, by R-1094 (job C5).

## 2026-12-19 (Opus builders, the numbers by the fight)
- Main a3d3b0dc, the merge of `r12-land-20` (jobs B2, B3, B4): every fight holding both teams has its numbers counted on its own (R-1234); R-519's answers from today's reading; a count standing through a split's readings told from the row's start. ENGINE_NOTES 83; DEFINITIONS, the numbers advantage.
- Check 50428854551: 0 errors, the gate passes; plays 7,185 to 7,244; 144 numbers plays changed, 98 gone, 152 new; nothing else changes what it says. f1-572c-62 re-dated (e81f0486).
- Known miss to count first (PLAN 9): a split's reading ends 4 to 8 s late at a merge (QenK v Fun 9:40's 7 v 4).

## 2026-12-18 (Opus builders, the reason told)
- His yes; main 13f127b0, the merge of `r12-land-19`: "from kills" told where the reason changes, by runs (K3); "on their way" read from walking, not casting (M1); both teams' runners counted back in a count's reason, and the flag's men a run of their own (M2). ENGINE_NOTES 73.
- Check 50417387363: 0 errors, the gate passes; 674 plays changed (640 numbers), 20 numbers plays gone, 29 new. Guards f1-5168-8 and w2-4629-28 follow the new words.
- Known miss: xxx v NwAy 10:32 (`_coming` gives one answer a count). hdm v hook 9:44 reads "split elsewhere" from 10:00, on the raw record (Claude's decision).

## 2026-12-18 (Opus builders, round 12 lands in part)
- His yes; main dd6c01c0, the merge of `r12-lord-push-6`: the Lord push (ENGINE_NOTES 25, 68), the fight as a record (80), a flag's second leg (79), the opening's errands (81), the five held readings (82).
- Plays 7,152 to 7,176, Lord plays only (checks 50342487074, 50412285437): 30 Lord pushes; the 50 Lord lines gone; Team v hook from hook's send of 22:47 (R-1187). No flag, opening or first-flag play changed.
- R-1239 (more than one out), R-1240, R-1241; the key holds his Lord rows of 18 Dec (set g2 for seven games in words); the gate passes with the three owed.
- The fight record: 6 of 30 short fights are cuts he would not make, at the 1 in 5 line; the Lord push's spans are not yet handed to it.

## 2026-12-18 (Opus builders, the co-ordinator)
- His yes; Development check 50321576151: 7,152 plays the same. The price fit's last preparation, switched off (ENGINE_NOTES 71); a runner's true seconds away and every wipe, stored (ENGINE_NOTES 80).
- Guards on 160 rows he marked right (207 checks), written by hand from his marks; the gate unchanged. 29 right-marked rows no longer match his mark, sorted by cause (notes `r12-drift-roots.md`).
- R-1237 (a fight after a cap runs from when the capper is back), R-1238 (five late games, Lord push or not). The Lord push's three forms stopped; Fable's reading (batch read 36) is being built.

## 2026-12-17 (Opus, the missing flag runs of a held-in team)
- His yes; Development check 50121523839: 7,147 plays the same, 5 new (ENGINE_NOTES 79). A held-in team's own run out of its base is told as a fact with no verdict (four); a run begun as a hold ends is an ordinary flag play (one).

## 2026-12-17 (Opus, the plan cut; batch reads 34 and 35)
- His yes. PLAN.md rewritten short: what is left in order (8), closed for good (7), known misses left as they are (9); section and item numbers kept; the old sections 1 to 11 word for word in `docs/archive/plan-cut-2026-12.md`, part 2.
- Dropped: the three small numbers faults, the player-down play beside a told split, hdm v Men's split end, one stored stand-off. Struck: Men v NwAy's two groups to 13:53, which is right. To mend: three missing flag runs of a held-in team.

## 2026-12-17 (Opus, round 12's last small pieces before the Lord push and fights)
- His yes; Development check 49974879282 on `r12-small`: 7,132 plays to 7,147, 26 changed, none gone, no marked row moved (ENGINE_NOTES 77, 78).
- Spirits are no NPCs (R-1236); a flag run is told while the other team is held in (14 plays); a base res near where he fell is not a res where he fell; the stored late double and a told run's door agree with the plays.
- Tried once and dropped, each for wrong fights beside its own: Men v NwAy 10:14's start, "kills" said or lost, "players split elsewhere" of a man at the stand. They go with the rest of fights (PLAN 8).

## 2026-12-16 (Opus, two stored facts; round 11's leftovers counted)
- His yes; Development check 49954349732: 7,132 plays the same. When a runner was back with his team after his cap, and each player's fight every 2 s, are stored (ENGINE_NOTES 76); nothing reads them.
- Counted, none built: "back with his team" by R-1094's measure (4 Classic rows break), two left behind (4 of 7 new plays wrong), a chase that ends (his word: Crew v hook 3:46 is still the chase, R-1235), and items c, i, j, k, m (PLAN 8).

## 2026-12-16 (Opus, the runner who holds the stand; R-1233, R-1234)
- His yes; Development check 49942216736: 7,128 plays to 7,132, the two fights of R-1234 alone; the gate passes. `stand_holds` stored on every match (ENGINE_NOTES 75, METHODS, DEFINITIONS, PLAN 8).

## 2026-12-16 (Opus, round 12's reading: numbers, the runner and the turn for a split)
- His yes; Development check 49930220759 on `r12-landing`: 7,220 plays to 7,128, every change put to its job (ENGINE_NOTES 72 to 74).
- Numbers: each count from its own second and with its own reason, which is what is left when both teams' men away are set against each other (R-1228); a death's count told however short; an advantage that is only a runner away, or walking back from his cap, has no row (R-1230, R-1231).
- The flagger by the second, and when and from what a comer to a split left, are stored facts. A player turned for a split when he left his team for it (R-1199).
- A Mesmer with Dash is known for a Mes/A again. f1-572c-4 turned round; f1-c19f-22 owed; p8-6 struck from the owed list.
- A numbers row says "on their way" only of a man coming nearer, and always a kill that is left over (R-1228). Two known wrong wordings: a row that opens on a man already dead can drop "kills" once he is up (hdm v hook 9:44); one can say "kills" before the first death (hold v BcS 26:26).
- The cut test (`tools/golden/price_cut.py`, `tools/lane_scripts/r13_cut/`): every price input read on the whole record and on the record cut at that second; a tool, the proof for the next price job.

## 2026-12-16 (Opus, the price fit's preparation on main, switched off)
- His yes; Development check 49864895335: 7,220 plays the same, the gate passes. ENGINE_NOTES 71. No fit, no price changed. "Price faults" (49869527116) and "Price candidates" (49869584410) ran, reading only: no new input helps;
  "a res in hand" looked a large gain and is void, as it sees the future (ENGINE_NOTES 71).

## 2026-12-16 (Opus, batch read 28 in the plan)
- "Update matches" added 35 matches, the three missing results of 13 December among them. Batch read 28: round 12's next build is two stored facts (the flagger by the second; where a comer set out from), with two counts beside them; PLAN 8, HANDOFF (documents only).

## 2026-12-16 (Opus, R-1228 to R-1230 filed)
- R-1230: an advantage that is only their runner away is the flag run's, no numbers row (Men v hold 0:52, key f1-572c-4; R-431 upheld).
- R-1228: when a numbers advantage opens, both teams' men away are set against each other and what is left over is where it comes from (key f1-d06e-6, f1-c19f-11). R-1229: NwAy v Men 11:48 passes either way (key s1-21, s1-21-join: the check that asked for a collapse taken out). R-431, R-441, R-1225 marked; DEFINITIONS, PLAN 8, HANDOFF (documents and the review key only).

## 2026-12-16 (Opus, round 12's stored facts on main)
- Stored on every match, read by no play (R-496): damage prevented (`prevented.py`), interrupts, shutdown, cleans and reses (`parts.py`), spikes, damage, healing, monk energy (`parts2.py`), a flag in hand (`flaghand.py`), the added splits' ways (`addedsplits.py`), and `lord_got` on every play (`lordfacts.py`, R-1185).
- Development check 49828507058 against 1ab3955a: 82 games, 0 errors, 7,220 plays, none gone, new or moved; the gate passes (four rows owed). One old row differs: 옷옷옷옷 v RACK 8:15, Monk 5 out by the teleporter.
- A stored match is 20% larger. Prepared data is rebuilt; no trial, no fit. ENGINE_NOTES 65 to 70, METHODS, PLAN 8 and 12, SPEC, DEFINITIONS, HANDOFF.

## 2026-12-16 (Opus, the archer mend on main, R-1226)
- An archer is told pit or outer by his own number in the hall (`data/benchmarks/archer_posts.json`, `hallmap.py posts`; `state._by_labels`); Isle of Solitude's archer by the bridge is the third of its pit's count and is dead when he dies.
- Development check 49813267554: 7,220 plays, none gone, new or moved; 447 with a changed NPC fact; 11 split defence verdicts change; the gate passes, also on R-1225's key. Prepared data is rebuilt; no trial, no fit.
- ENGINE_NOTES 39, METHODS, DEFINITIONS, PLAN 8, HANDOFF. The push on the flagger is not built (27 of its 31 marks held).

## 2026-12-16 (Opus, R-1225 and R-1226 filed)
- R-1225: a collapse gives something up to send one more than the split and kill it; NwAy v Men 11:48 is a collapse (key s1-21, s1-21-join; open until the build). R-441, R-1224 marked; DEFINITIONS, PLAN 8, HANDOFF.
- R-1227: after their flag has gone back, waiting on the flagger is a push, going straight for the pit a split (key p10-3, p10-18); Men v hold 14:18 a collapse or a join, either accepted.
- R-1226: the archer mend has his yes (documents and the review key only).

## 2026-12-15 (Opus, set 11 marked, R-1222 to R-1224)
- Situations set 8 dropped unmarked; a new set after the next engine build (HANDOFF, PLAN 8 items g and o).
- R-1224: a join makes no attempt to kill or catch the split; push v True 22:46 and Crew v cope 10:52 are joins (key p12-6, p12-16).
- R-1222 (a collapse is told by its aim; "who turned first" was Claude's, withdrawn, still in the engine); R-1223 (set 11, key p12-1 to p12-20; five checks firm, five open; R-1174 stands, R-1209 withdrawn).
- The `none` checks of sets 9 to 11 had their words outside the filter and failed wrongly: put right. DEFINITIONS, PLAN 8, HANDOFF (documents and the review key only).

## 2026-12-15 (Opus, an archer read wrong)
- BcS v hook 17:32 is an outer archer, not a pit archer (his catch; `state._by_labels` takes the nearest free label at any distance): R-1220, R-1221, key p11-8 and p10-12 corrected; the mend is in the push on the flagger job, PLAN 8 (documents and the review key only).

## 2026-12-15 (Opus, R-1221 filed)
- R-1221 (a push turns when it goes for the pit NPCs, from inside the pit or at range; it generally hits the flagger); R-1220 marked, DEFINITIONS, PLAN 8, HANDOFF (documents only).

## 2026-12-15 (Opus, set 10 marked, R-1220)
- His 13 marks of set 10 in the review key (p11-1 to p11-13; three told right are firm, the rest open until the build); R-1220; DEFINITIONS, PLAN 8, HANDOFF (documents and the review key only).

## 2026-12-15 (Opus, Situations set 11 up)
- Situations set 11, "Where we were confused" (20 moments, two questions each: main team in parts, untold splits, when a split ended, collapse or join, a flag in hand), checked against the replays; HANDOFF (no engine file).

## 2026-12-15 (Opus, Situations set 10 up)
- Situations set 10, "A push on the flagger, or not" (13 moments, two questions each, checked against the replays); the page shows the gain and give-up prompts only for a set that has them; HANDOFF (no engine file).

## 2026-12-15 (Opus, set 9 marked, R-1219)
- His 18 marks of set 9 in the review key (p10-1 to p10-18, the 14 plain splits firm, as the engine tells them right today; the pushes open until the build; six older front-door rows noted); R-1219 (a push on the flagger against the rest is what has to be right); R-530, R-1216, R-1218 marked; DEFINITIONS, PLAN 8, HANDOFF (documents and the review key only).

## 2026-12-15 (Opus, Situations set 9 up)
- Situations set 9, "A push or a split" (18 moments, every line checked against the replay, clocks measured by the deaths); PLAN 8 (the first table failed, what his marks decide); R-1205's clock corrected; HANDOFF (documents and data/situations only).

## 2026-12-15 (Opus, R-1218 filed)
- R-1218 (why a push and a split are told apart: what each can do and what the defence owes it): R-1202 marked, DEFINITIONS, PLAN 8 (the split piece; hypotheses, item 13), HANDOFF (next ruling R-1219) (documents only).

## 2026-12-15 (Opus, R-1217 filed)
- R-1217 (the NPCs that turn a push into a split are the pit NPCs; footmen and the outside archer are part of a push): R-1216 marked, DEFINITIONS, HANDOFF (next ruling R-1218) (documents only).

## 2026-12-15 (Opus, R-1216 filed)
- R-1216 (a push side is not a split; a split is a deliberate play; there need not be a main team), his own words: R-487, R-1131, R-1134 and R-1138 marked, DEFINITIONS, HANDOFF (next ruling R-1217). PLAN 8: the cut by place (S1a) failed and no further form of the main team rule is built; the next read starts from R-1216 (documents only).

## 2026-12-15 (Opus, batch read 26 filed)
- His set 7 answers read: the splits' progress stands (964 of 1,022 told the same); two faults found, a main team's push told as a split, and one player's turn read too early. PLAN 8 gains round 12's order of what moves plays; DEFINITIONS, HANDOFF, the archive, WRONG-TURNS rows 90 to 92, WORKFLOW checklist 11 (a marking page is checked against that day's plays).
- Review key p8-12 (Crew v hook 7:35) follows his word: right as told, carrying the flag while defending; only the Mesmer's name is open (documents and the review key).

## 2026-12-15 (Opus, batch read 25 filed)
- Fights: no fight is stored and no edge reading is built; the ten parts, who stands with whom and the marks a cut could be made at are. PLAN 8 item 6, DEFINITIONS, HANDOFF, WRONG-TURNS row 89 (documents only).

## 2026-12-15 (Opus, R-1215 filed)
- R-1215 (a blocked attack counts in damage prevented as what that player's attack usually hits for; gvg.report's 36 kept beside it): R-1213 marked, PLAN 8 item 6, DEFINITIONS, HANDOFF (next ruling R-1216) (documents only).

## 2026-12-15 (Opus, R-1212 to R-1214 filed)
- His talk with Fable on the final Lord play and fights: R-1212 (the Lord push found loosely, only in a game still open late), R-1213 (one fight for as long as the kind of game stays the same; the ten parts as events; damage prevented over each fight), R-1214 (round 12 and round 11's leftovers go ahead).
- R-1105, R-1110, R-1111, R-1180, R-1184, R-1194, R-1197 and R-1204 marked; PLAN 8 items 6 and 7 and the grid's Lord row, DEFINITIONS, WRONG-TURNS rows 87 and 88, HANDOFF (next ruling R-1215) (documents only).

## 2026-12-15 (Opus, round 11 on main)
- Round 11 into main in one piece (`r11-landing` bf8865b1) on his word; Development check 49544391833 green, 332 Classic pass, none owed; trial 49544454678 green, 1,009 matches, 60,937 plays (round 10: 59,630).
- R-1211 filed (hook v hold 14:55 is a double run: a player home all along can be a second runner); R-472, R-1078, R-1210 marked; review key w2-4629-37 gains his words and a check; the eleven owed rows struck, Men v NwAy 11:00 by a new check form in `review.py` (a team in two groups).
- Moves plays: the flag set-off and second runners; a team's second group told as a split; joins and collapses on the whole defence; the main team's name ends no split. Stored only: the defenders' record, when a split left, doors and ways, NPCs balled, flag records.
- A match that is not whole is out (METHODS). ENGINE_NOTES 8, 13, 14, 44, 51 and new sections 59 to 64; SPEC; EXECUTION; DEFINITIONS as built; R-1174 against R-1209 set out, not settled.
- PLAN 8: round 11 cut to what binds (archive), its leftovers are round 12's items a to o; the Lord build's notes moved there from HANDOFF. WRONG-TURNS rows 84 to 86.

## 2026-12-15 (Opus, R-1210 filed)
- R-1210 (a player home from a split or resed at his base is a second runner when he picks up the next flag sooner than the first runner could have; the exclusion was Claude's reading): R-472, R-1078 and R-1021 marked, DEFINITIONS, PLAN 8 item 1, HANDOFF (next ruling R-1211) (documents only).

## 2026-12-15 (Opus, R-1209 filed)
- R-1209 (Men v NwAy 11:00: NwAy's four are read as defending the back, not firm; the wording waits, R-1046): R-1159 and R-1190 marked, DEFINITIONS, PLAN 8 item 2, HANDOFF (next ruling R-1210); owed row g2-5061-missed-1 says it is met by the two-groups record (the owed list's text and documents only; the review key unchanged).

## 2026-12-15 (Opus, round 10 on main)
- Round 10 into main in one piece (25a056c8) on his word; Development check 49456718667 against `round-10`: 0 of 7,034 plays changed, 11 Classic rows fail, all owed.
- Trial 49445126344 read against round 9's trial play by play: 60,017 plays to 59,630 over 1,009 matches (e796707f read alone), 761 matches moved, each with its cause.
- `knowledge/model.md` from the trial's files (1,008 matches, so it says one match stopped: the mend came after); the plays digest is the one made over all 1,009.
- ENGINE_NOTES 8, 13, 14, 35, 38, 44, 51 (round 10 parts), 57 (giving ground), 58 (each fight's own state); SPEC; DEFINITIONS as built. Role names do change in 7 matches (two Mesmers), corrected in 8.
- RESULTS: q10, q10-late, another runner, q9 and H5's loose end read again, all held; q9's -16% to -30% line weaker. PLAN 8 item 5 gains the carry past a team's own capture (75 of 510). HANDOFF State.

## 2026-12-15 (Opus, R-1208 filed)
- R-1208 (one flag up with no next flag up is not a stay; Crew v cope 3:41, a test for the stay): R-1204 marked, DEFINITIONS, PLAN 8 item 6, HANDOFF (the question off Open; next ruling R-1209) (documents only).

## 2026-12-15 (Opus, round 11's grid answers filed)
- R-1203 to R-1207: no new kind of play; four stretches are 8 v 8, told with fights, and a death answered by a res does not end a fight (옷옷옷옷 v cope 0:20, round 12's test); NwAy v SKT 14:56 is SKT's split of three with NwAy's three answering (round 11's two groups' test); questions 3 and 4 nothing added, all as placed; a flag in hand and double runs identified only, hypotheses judge them (R-553, R-554, R-867, R-1161 marked).
- PLAN (the report table, 8 items 2, 5, 6, 13, the grid row), DEFINITIONS, SPEC, ENGINE_NOTES, REDESIGN What waits 1; HANDOFF State (round 10 f778032f, round 11's branches) and Open (Crew v cope: a stay?), older text archived; next ruling R-1208 (documents only).

## 2026-12-15 (Opus, round 11's start filed)
- Round 11's start (Fable Analysis 80): HANDOFF State (round 10 joined, its trial stopped on one match; round 11's branches) and Decided, older text archived; PLAN 8 item 5 and PLAN 12 cite R-1193, not the retired R-288 (documents only).

## 2026-12-15 (Opus, R-1202 filed)
- R-1202 (a player home for his flag while a split is in his base is never a collapse, told as joining; NwAy v Men 11:48 (a)): DEFINITIONS, PLAN 8 item 2's tests, HANDOFF next ruling R-1203 (documents only).

## 2026-12-15 (Opus, batch read 18 filed)
- Batch read 18 (Fable Analysis 80): review key and owed list gain s1-21-join (R-441, round 11's defenders record) and w1p2-8bf4-638-double (R-472, round 11's set-off), firm; HANDOFF round 10's Decided (main and section 8), full text archived (documents and the review key).

## 2026-12-15 (Opus, round 10's cold audit filed)
- R-1201 (NPCs balled on Dervishes only, his 15 Dec answer): PLAN 12's row and item 4, DEFINITIONS, HANDOFF next ruling R-1202 (documents only).
- Cold audit fixes: R-1170 marked (the Water Ele, his 13 Dec words); the Lord build round 12 in R-1180, DEFINITIONS, HANDOFF; owed g2 rows to round 11's two groups; WORKFLOW 1 the spare rule; HANDOFF Open his later review of the tested results; batch read 17 archived (documents and the owed list).

## 2026-12-15 (Opus, PLAN 12 rounds filed)
- PLAN 12's grid rows moved to R-1191's rounds 11 to 16 (put off, parked, dropped per R-1192, R-1193; fights R-1197, doors R-1195, R-1196, R-1198, NPCs balled R-1200); DEFINITIONS gains the fights line (R-1197); HANDOFF's Lord play rows to round 12 (documents only).

## 2026-12-15 (Opus, R-1200 filed)
- R-1200 (NPCs balled: more than one NPC on a swing, a knight or footman among them; archers and the Lord's room not ballable): DEFINITIONS, PLAN 8 round 11 item 4, HANDOFF next ruling R-1201 (documents only).

## 2026-12-15 (Opus, doors hypotheses noted)
- PLAN 8 round 14 item 13: hypotheses for doors and flag paths (his word, 14 Dec), round 11 item 3 points to it; HANDOFF: R-1199's checks firm and owed (7629422d) (documents only).

## 2026-12-15 (Opus, R-1199 filed)
- R-1199: HC v Team 10:24, Book v Crew 12:18, ohno v Fun 2:41 are single runs (a second runner is gone from when he leaves his team for home); R-856 item 1's example taken back. Review key: f1-9b5c-29 gains a name check, two rows added (open, owed by round 11's set-off); DEFINITIONS, PLAN 8 item 1, HANDOFF (Book v hook answered; next ruling R-1200).

## 2026-12-15 (Opus, R-1198 filed)
- R-1198: Jade's portal is R-312's coral way (R-312 marked); on Isle of the Dead front v back door does not really matter (R-1196's list stands without it). DEFINITIONS' halls' ways line and HANDOFF (the Dead question answered; next ruling R-1199) (documents only).

## 2026-12-15 (Fable, the talk on fights filed)
- R-1197: fights are told as one account a fight, in his ten parts, each against the usual of the top third of players; data first, the report's form after; no build now. PLAN 8 item 6 rewritten; HANDOFF "Open for Denning" and the next ruling number (documents only).

## 2026-12-15 (Opus, batch read 17 filed)
- HANDOFF: batch read 17's Decided lines (A12's step 2; the set-off from the walk failed its count, round 11 stores it; B11's rule withdrawn by R-512; R-441's example on `r10-b4` mended by B12 before the landing or said); State (A12, B12 running; `r10-b4-count`, `r10-psetoff` deleted); Open: Book v hook 18:38; batch read 16 moved to the archive.
- WORKFLOW checklist 12: examples shown against his ruling, never "unchanged from the base"; WRONG-TURNS row 83 (D) (documents only).

## 2026-12-15 (Opus, the halls' ways filed)
- R-1195 (a collapse route is the other way to catch a split during a collapse or to add to one, and works both ways; none on Corrupted, Druid's, Isle of the Dead, Isle of Jade: nothing to draw, R-385's stand test there) and R-1196 (his three hall lists: front v back door, collapse routes, the three flag-run choices; on Imperial the runner's door is not told).
- DEFINITIONS (Collapse) two lines; PLAN 8 item 3 reworded (no routes for him to draw; Imperial's blank flag door a reader fault) and PLAN 12's route row pointed at them; HANDOFF: the doors check answered, Isle of the Dead's door put to him.

## 2026-12-15 (Fable, the talk on next steps filed)
- R-1190 (round 10 may land with the six two-group rows owed; they are round 11's two-groups tests), R-1191 (the plan after round 10, rounds 11 to 16, in his order) and R-1192 (put off, parked, dropped, replaced). PLAN section 8 carries the plan and the list; HANDOFF's Open for Denning and next ruling (R-1193). Owed: PLAN 12's rows still carry their old rounds. Documents only.
- R-1193: the sweep for more put-off items, nine placed by him (four put off, chains along the flag lead dropped, four in the plan); the sweep's other finds folded into PLAN 8's items by Claude. HANDOFF next ruling R-1195. R-1194: fights and the final Lord play are each put to him, item by item, before they are built.

## 2026-12-15 (Opus, batch read 16 filed)
- HANDOFF: batch read 16's Decided lines (item 8a as worded withdrawn, the record follows the part-run and held-at-home readings; 8b a print first; the set-off fault a print first; 8c stands; a defender counted from the second he is in the split's fight, a trial); State: 8c on `r10-a-8`, item 6 re-run on `r10-e2`, A11, B11, P-setoff running; batch read 15 moved to the archive (documents only).

## 2026-12-15 (Opus, batch read 15 filed)
- HANDOFF: batch read 15's Decided lines (step 4b with 4c and 4d round 11's first piece, a print first; batch read 14's no-numbers rule withdrawn; B9's calls stand; Apes v cope listed, counted by B10); State and the landing text; batch read 14 and B9 moved to the archive. Review key: g2-572c-missed-1's open "no push on the flagger" check retired (his f1-572c-46 mark is correct). WRONG-TURNS row 82 (D).

## 2026-12-14 (Opus, batch read 14 and builder B9 filed)
- HANDOFF: batch read 14's Decided lines (step 4b part 2 not kept; step 4b's build asks no name, a count first, outside round 10's landing) and B9's (a split's numbers stop when its players have left; res-where-fell join pending Fable Analysis); State: item 5 done on `r10-b4` ad729830, part 2 kept on `r10-a-4b2-wip`; batch read 13 and B7 moved to the archive; WRONG-TURNS rows 80 (A) and 81 (D) (documents only).

## 2026-12-14 (Opus, Development check fix)
- `dev-check.yml`: one reading alone (the comparison's checkout or read failed) is put back under its side instead of stopping "Score and compare" at its `cp`; the summary says "a reading is missing: <side>" and the run fails (R-460).
- `dev-check.yml` "Score and compare": a failing gate (`review.py score` exits 1) no longer stops the step under `bash -e` before the comparison's score, `compare.py` and `summary.md` (run 49216157576 had none); the rc files still carry it, so the gate still fails.

## 2026-12-14 (Opus, batch read 11 filed)
- HANDOFF, from Fable Analysis 73's batch read 11: eight Decided lines (a split player in by the split's own door has joined; Book v Crew 13:50 and hdm v Men 24:08 back, batch read 10's 24:08 reversed and marked; one count of a split fight); item 5: `r10-b4` does not join, Opus builder B5 in two steps (a print, then `split_plays` only); f1-a8ba-34 said to him at the checkpoint.
- Round 11's Lord line: p4-10 to p4-12 to the play for 28:00 (seconds kept), the three Lord-line rows' new checks, R-1180's three candidates printed first, L-1 and L-2 held. Batch read 9's Decided lines moved word for word to the archive. No RULINGS or key change (documents only).

## 2026-12-14 (Opus, round 11's Lord build asks filed)
- HANDOFF State and PLAN 12's Lord row: the Fable Lord talk's asks of the round 11 build (Lord damage and a kill's last seconds credited to the play, the final play's start tested on HC v Men 22:37 and his eight end rows, R-650's rows listed first; end rows in hand with Opus spare 16). HANDOFF: his word of 14 Dec, keep building round 10, a spare Fable may serve as an Opus builder (documents only).

## 2026-12-14 (Opus, D-1 filed: R-1189)
- RULINGS R-1189 (his D-1 answer, option c, his words): Dz v Team 3:24 to 3:46 and RACK v chic 25:20 to 26:54 are both splits joined by the 7 Monk, the main team the players at home; R-1140 marked amended in part (his card 9 correction replaced); restates R-1134 and R-1093: the name is a label, item 4's work goes to the parts. DEFINITIONS main-team line carries it.
- Review key p7-9: name check turned (RACK's 7 Monk, Hammer A, Ranger the split; Prot, 8 Monk, Mes/A at home the main team), the old under `retired_checks`. HANDOFF: D-1 answered, 4a re-scoped to the parts, 4b to take out any play the name cuts; next ruling R-1190.

## 2026-12-14 (Opus, batch read 10 filed)
- HANDOFF, from Fable Analysis 72's batch read 10: D-1 re-asked reworded (Dz v Team 3:28 against RACK v chic 26:48, options a, b, c, recommended a); batch read 9's "two of the three backline monks" withdrawn; item 4a again as a Fable builder from `r10-a-4a-wip` d90e48a2, 4b waits on D-1; B4's departure accepted, three checks owed; nine Decided lines. Batch reads 6 to 8's Decided lines moved word for word to `docs/archive/handoff-decided-2026-12.md`.
- Review key: name checks p7-1 trimmed to 5:55 and p7-9 to 27:07, what he watched (as cards 2 and 5), each with "trimmed". No RULINGS change; next ruling R-1189.

## 2026-12-14 (Opus, WORKFLOW's five stale items and D-2 filed: R-1188)
- WORKFLOW, his yes of 14 Dec to trim-recommendation section 6: hand-over at about 200k tokens (the 100k lines go); spares by kind, not lane; a lane session works from a brief and hands in ("rewrites HANDOFF", "Next" as its brief go); R-1028 and the rule of thumb standing rules ("a trial" and the round 2 comparison go); end-state page and mock report marked suspended with the report sentences. Old text in `docs/archive/workflow-cut-2026-12.md`.
- RULINGS R-1188 (D-2, his words): Men v NwAy, NwAy's four at Men's back door a split from about 3:50 (R-1093); review key f1-c19f-10's split start 4:22 -> about 3:50 (3:44 to 4:08), old checks retired, no other row touched; DEFINITIONS Splits cites it.
- Marks only (Decided by Claude): R-1010, R-1030 (R-1179 withdrawn), R-647 (25:00 line replaced by R-1184), R-1180 (built with R-1184 to R-1187). HANDOFF: D-2 answered, next ruling R-1189, H34's line reworded.

## 2026-12-14 (Opus, his Lord rulings filed: R-1184 to R-1187)
- RULINGS: R-1184 (one Lord play, the final one, no clock), R-1185 (everything else on a Lord the result of its ordinary play, which gets the credit; answers the question of before 21:00), R-1186 ("hit the Lord or hit players" in a base fight not a call), R-1187 (the in-between kind goes: Crew v cope, hold v RACK, Team v hook are the final play), on his "Yes, file them" (Fable Analysis, notes `lord-talk-answers.md`).
- Marked where they stand: R-1179 withdrawn; R-641, R-646, R-653 replaced; R-644, R-650 replaced (as amended); R-652, R-656 restated by R-1185.
- DEFINITIONS "The Lord push" replaced in place (first bullet and As built), its line in the uncited section; PLAN 12's Lord row; TEST-QUEUE W14 and section 4's Lord row; HANDOFF: the Lord question answered, next ruling R-1188. No review key change; his eight marked end rows not checked.

## 2026-12-14 (Opus, batch read 9 filed; WORKFLOW trim)
- HANDOFF, from Fable Analysis 71's batch read 9 (builder A's stops on items 2b, 1 and 4): D-1 (Dz v Team 3:28, Team's 7 Monk at Dz's back door: a split, recommended a) and D-2 (Men v NwAy 3:50 to 4:22, when the four at the back door become a split, recommended a) under Open for Denning; neither stops the build.
- HANDOFF State: round 10's branches (`r10-a` bf679561, `r10-b4` 90ce87bf on `r10-b4-base` e2d2ee8e, WIP `r10-a-4-wip` 2ca1daf3); item 4 re-cut into 4a (a Fable builder, its reason written) and 4b, 4c, 4d (Opus); batch read 9's nine "Decided by Claude" lines.
- HANDOFF kept under 80 lines: round 9's stale "Next" cut to its three open items (fa53 and fa54 checks, fa48 s3-s4, the `round-8` branches); older Decided lines packed; Cautions lines held in CLAUDE.md and WORKFLOW dropped.
- WORKFLOW trimmed on Fable spare 3's recommendation (6f7929c1, 37390999): repeats held once, checklist numbers unchanged, history to `docs/archive/workflow-cut-2026-12.md`.

## 2026-12-14 (Opus, RESULTS batch read 8)
- RESULTS "Batch 11" (Fable Analysis 70's batch read 8, sections 1 to 3): N6c filed as a count on his TFS count (the whole living team past its own doors); batch read 7's base-stander rule withdrawn; his cell 9, too few; waits on round 10's split and main-team items. N6b's 22 read: mostly deaths of a base fight already on; a waiter in range died in 16 of 540. W7 too few (85 back-door runs against 268 front; raw lean only).
- RESULTS "Batch 10", H34: ten a side read (section 4), the kills line holds and is filed (one more kill in two pushes, nearly all in their base, up again within 30 s); the window fault named, the figure not re-cut.
- Results list: H34, q27, breakout changed; W7 moved to too few. knowledge/results.md regenerated.
- PLAN 12: a break-out, who waits at a base res, the route of a run, the Lord push's count (its question open). HANDOFF: batch read 8's eight "Decided by Claude" lines; the Lord question waits on a cold read.

## 2026-12-14 (Opus, Lane pass fix)
- Lane pass: a one-shard run joined nothing and still passed (lane N6). Each shard's files now sit under `shard-<k>/`, found by name; the run fails if a shard, a worker or a game is missing or `merged/` is empty (R-460). Tested on GitHub: one shard 3 of 3 joined, four shards 12 of 12, a script writing nothing failed. ENGINE_NOTES s9.

## 2026-12-14 (Opus, RESULTS batches 10 and 11)
- RESULTS "Batch 10" (Fable Analysis 69's batch read 7, section 1; lanes 4b, 4c, 4d): the held rows run again on round 9's engine, the filed scripts unchanged; every row stands (24 within the filed range, 11 identical, H47-reach still wrong) but H34, changed (pool 795 to 1,085; new: kills before a res under 30 s off +0.52, not said to him until ten a side are read). T2c stands too (-0.193 kills a minute held; filed later the same day).
- RESULTS "Batch 11" (sections 3 to 5; lanes N2b, N5d, N6, N6c, W7): H3b's choice held, small (+1.3 points); H21-cost's added line (+9.5 points of their boost stopped per 10 s of slack into their hold); N6c's ten a side failed (3 of 10), its rule mended to his meaning and run again; N6b's 22 owed as a print; W7 read by the door taken, the casting-range label dropped, one comparison named.
- Results list: the rerun rows carry round 9's sizes with the filed beside them; H34 rewritten with both; H3b, H21-cost, H21-kills, breakout, q27 changed; W7 added. knowledge/results.md regenerated.
- R-652 marked amended in part by R-1179 (a Lord visit from 21:00 on that ends before the play for 28:00 is set); DEFINITIONS "The Lord push" gains the line. PLAN 12: the route of a run, a break-out, who waits at a base res, the Lord push print's figures.
- HANDOFF: round 10's "Decided by Claude" lines from batch read 7; the Lord question before 21:00 waits on one count, not on him.

## 2026-12-14 (Opus, RESULTS batch 9)
- RESULTS "Batch 9" (Fable Analysis 68's batch read 6; lanes N2, N3a, N5d, N7 on round 9's engine): N2c holds (+0.19 kills a spike on the player at -16% or worse); H13 held in part (+0.39 further kills, pit or base); H3b a rate held (about five times), the choice waits on the removal-cast read; H11 no difference for the res itself; H21-kills no difference on the named window, H21-cost unchanged until the slack check; N7 items 1, 2, 4 held, item 5 a count with no benchmark mark.
- Results list: four rows changed (H13, H3b, H11, H21-kills), five added (N2c, N7-1, N7-2, N7-4, N7-5); knowledge/results.md regenerated.
- HANDOFF: round 10's "Decided by Claude" lines from builder A2's step 2b read; nothing new waits on him. ENGINE_NOTES 14 waits for item 2.

## 2026-12-14 (Opus, ruling R-1183 and batch 8)
- R-1183: five held results (H9, H32, H30, H56, T10) stored as facts beside their decisions in round 10, his "Round 10"; PLAN 12 gains the row, with the six that need a new reading for a later round.
- RESULTS "Batch 8" (Fable Analysis 67's batch read 5): N1 (H6-cuts holds as an edge just won; H6-lasts no difference at the same size; row 42), N5 (N5a, N5b, F26 counts; H4's line), N6 (q29, q27, the break-out as counts), N7 item 3 (R-1141), lane 4b's rows on round 9 and the owed counts; results list rows and `knowledge/results.md` regenerated.
- Checks before filing, scripts over downloaded files and 20 replays: N1a's own deaths counted from the kill's second (-0.56, unchanged); N1c's bursts held inside the build kind (-0.08, holds); H34's ten spots a side read against the replay (all fit). HANDOFF: next ruling R-1184.

## 2026-12-14 (Opus, rulings R-1179 to R-1182)
- His Lord push answers: the push before the play for 28:00 a play of its own, the earlier play ending where it begins (R-1179; R-644, R-650 amended, R-1030 closed; round 11); his tell for 28:00 (R-1180); coming off a Lord to limit pressure, not base res (R-1181). DEFINITIONS "The Lord push", PLAN 12's row.
- The runner's half parked (R-1182, amends R-1171): his own range to Men's Stand Mesmer at Men v RACK 3:37; P8's print dropped; PLAN 12 and DEFINITIONS execution corrected.
- Lane W mended as batch read 3 set out and queued in TEST-QUEUE 2d (rows 8 and 40 written). HANDOFF: next ruling R-1183.

## 2026-12-13 (Opus, rulings R-1176 to R-1178)
- His answers to P10 (Meditation's places): a door is the whole area, R-384 stands (R-1176); Meditation's front door is the flag run side, no swap (R-1177); its collapse routes typed "Collapse route", builder F (R-1178). Commentary HM56 corrected: Men's Dervish takes HC's knight at 23:28. Next ruling R-1179.

## 2026-12-13 (Opus, rulings R-1164 to R-1173)
- R-1174 (Men v NwAy's split starts at about 10:43, closes R-1172) and R-1175 (R-546's clock from a returned first flag); review key g2-572c: his "number 3 ele (water ele)", the "three Eles" print note dropped; next ruling R-1176.
- Filed his words: why a stay is called off and its start (R-1164, R-1165, into DEFINITIONS' stay line); "add" = the stay, no Train batch; round 9 waits; the win model after the readings (R-1166 to R-1168); round 10's five answers (R-1169 to R-1173).
- PLAN 12: new row "Giving ground: the main team falls back by choice"; the six waiting rows placed (R-1171). Review key g2-572c: his Men v hold account, three open checks. HANDOFF: next ruling R-1174.

## 2026-12-13 (Opus, round 9 on main)
- Trial 49157416305 read against round 8's trial play by play (all 1,010): plays differ in 659 matches, all by round 9: H29's words on 1,295 flag plays; 1,416 split plays re-read for their defenders (507 part-run sentences only) and 376 change rows new, 30 gone; nothing else moved. The digest's "1,010 differ" was main's digest of 561fbd35 (rounds 6 to 8).
- Records: deaths' `no_monk.nearest_did` (892 matches), the stay and its flickers (all 1,010), decisions' `usual` and three joined kinds; moment records only in their play allocations. Score 322 Classic pass, 5 fail, all owed.
- Round 9 into main in one piece (b1c8aec1); model page, plays digest and coverage.py (`fight_monks`, `name_label`) 7540495f; the checkpoint's seconds count run locally from the trial's plays (6.2% of match seconds in no play).
- ENGINE_NOTES 31, 35, 44, 46, 51, 55 (round 9 parts) and 56 (the stay); SPEC's split row; DEFINITIONS: the defenders and the stay as built, R-1122 as built, R-1147 spent. HANDOFF State.

## 2026-12-13 (Opus, R-1162 and R-1163 filed)
- R-1162 the fight on their half of the field is still the stay (amends R-1151; table of record "as built"); R-1163 ohno v One 11:26 to 13:16, two left behind after a push are a split (DEFINITIONS both lines).
- Review key g2-c553-missed-1 (ohno's Ranger and Ritualist, named from the replay), owed; main's key 321 Classic pass, 6 fail, all owed; next R-1164.

## 2026-12-13 (Opus, R-1158 to R-1161 filed: the coverage grid's four answers)
- R-1158 no new grid row (HC v Men calls widen rows); R-1159 four stretches are missed splits; R-1160 question 3 fine for now; R-1161 the waiting rows as recommended (PLAN 12 replaced in place).
- Review key set g2: four missed Classic split rows (players named from the replay), all owed; main's key 321 Classic pass, 5 fail, all owed; next R-1162.

## 2026-12-13 (Opus, R-1151 to R-1157 filed from the Fable talk and his evening answers)
- R-1151 the stay (refines R-1149, marked amended), R-1152 the advice list folded into the results list, R-1153 its page dropped.
- DEFINITIONS Flags line is now the stay; RESULTS batch 6 notes its "not testable" was of the first leg only.
- R-1154 Lord push choices to round 10, R-1155 no Train batch at round 9, R-1156 runner home for his flag pushed, R-1157 the sort; next R-1158.

## 2026-12-13 (round 8 merged into main: round-8 a6add43f, main 123c0c94; trial 49121425377; R-1147)
- round-8 = 94209039 + r9-jobs-mend-h2 (H's push mends, the strict flag test), r9-npc, r9-gate (the owed list), r9-hyp-mend,
  r9-decisions (step I); main's six documents-only commits since 68e7e391 merged in with no conflict.
- Trial 49121425377 (new readings, trial-output 75f8eb61): 0 of 1,010 matches stopped, 59,472 plays; the key gate passes.
- On main's key: 321 Classic pass, 1 fail, f1-3d0f-13 (HC v cope 1:58), owed (R-1147); development check run 49125228242.
- `knowledge/model.md` made again from the trial's files (160d518d); the readability test passed with two gaps, on round 9's list.
- HANDOFF State and Next: round 9's list from fa52 s4, fa51 s2 items 1-3, fa53 s2 items 4-5 and the Reading checks.
- Clean-up's last two (R-1146): 11 to 13's three dated entries to `docs/engine_notes/11-13-log.md`; DEFINITIONS' 6 safe sections (5 clauses).

## 2026-12-13 (Opus, the documents clean-up applied, R-1146)
- R-1146 (the clean-up) and R-1147 (round 8 lands with HC v cope 1:58 owed) filed; DEFINITIONS' last section names both.
- CLAUDE.md cut from 29k to 14k characters, every rule kept with Fable Analysis 48's corrections; `docs/DATA.md` new.
- ENGINE_NOTES: index on top; 4, 5, 36, 40, 41 archived with stubs; 38 kept as the Train batch's notes.
- RULINGS: 220 status marks at rulings' starts, no wording changed. CHANGELOG before December to `docs/archive/`.
- DIRECTION trimmed; results to the live `docs/fable/RESULTS.md`, history to DIRECTION-archive. WRONG-TURNS as nine
  patterns, rows in WRONG-TURNS-rows. WORKFLOW merged, hypothesis checklist to TEST-QUEUE. OPUS.md rewritten.
- REDESIGN Steps, PLAN 8 and 9, EXECUTION's order of work archived; 58 uncited notes to `docs/{fable,opus}/archive/`.
- Left until round 8 lands: ENGINE_NOTES' now/log splits; DEFINITIONS line by line.

## 2026-12-13 (H31 stores no better call; the five mended words in documents; gvg.report to Tolkano ids)
- `r9-hyp-mend` d3a0fab1: H31 stores its three bands as facts and no better call (R-1014, R-1017); R-1057 beside it names the call.
  Merges into round-8 94209039 with no conflict; dev set against the join: only the mended keys differ; 317 and 5 the same.
- ENGINE_NOTES 46 (the five mended wordings), TEST-QUEUE's row (H12 +0.15, not about +0.06), hypotheses-4 and coverage-1 (H31).
- `data/tolkano_ids.json` (`tools/tolkano/tolkano_ids.py`): every stored replay's Tolkano game, from Tolkano's match list by map,
  date, both guild tags, winner and length: 1,210 confirmed, 67 unconfirmed (lengths disagree, or one Tolkano game for two replays), 41 none.

## 2026-12-12 (documents: HANDOFF State to round 8's five steps)
- HANDOFF State, Next and Cautions rewritten from fa43-read-1 section 5 and the coordinator's handover: rulings to R-1143 (next R-1144),
  steps 1 to 4 running on r8-name3, r8-defend, r8-setups, r8-npcpower, step 5 done on main 2ea4cc14; 111 replays fetched, not trained.
- ENGINE_NOTES 44's run line: `py -3.14` with `PYTHONUTF8=1` (it named the 3.12 pool); PLAN 12's check of earlier rulings (R-1128) already on main (9964703b).

## 2026-12-11 (round 7 merged into main: round-7 40485f9b, main 427da29f; trials 48808148065 and 48820757728)
- round-7 = r6-rebuild 40630f47 + main (twice more: set p5 and the documents; no conflict after the first). Both switches on by default
  on main: the fights switch (`common.FIGHT_BUILD`) and the main-team switch (`common.MAIN_BUILD`); `GVG_FIGHT_BUILD=0 GVG_MAIN_BUILD=0` reads as before.
- Second trial 48820757728 (round-7 2fb1547f): 322 Classic pass, 0 fail; 15 truths; 0 errors in 1,010 games; plays equal to the first trial's.
- Development set on round-7 40485f9b, main's key 843daa27: 0 errors, self-check 0, 322 pass, 0 fail; set p5: its 12 open checks not met
  (round 8), its 24 other checks met. Development check on main: run 48925201573.
- ENGINE_NOTES 11 to 13: both switches on, the trial named; 52: with both off, `facts3.split_space` differs from main's in 71 of 82 games.
- Model page: the glossary's "main" and "the main fight" say which readers take round 7's (the plays, facts, families, truths) and that the
  win model alone reads the older main group; `knowledge/model.md` made again from the second trial's files.

## 2026-12-11 (R-1116 filed: R-1028 as he accepted it; documents only)
- R-1116: Fable reads output an Opus session produced; it runs a check itself only for one game or one count, in
  minutes, when its next line depends on it; runs over all the development games go to an Opus builder unless that
  means a second Fable wake (his words "I accept Fable's answers on R-1028."; fa36-read-4 section 3). R-1028 marked
  amended. DEFINITIONS: R-1028 and R-1116 under process. HANDOFF: next ruling R-1117. WORKFLOW unchanged (4712b4c1).

## 2026-12-11 (R-1112 to R-1115 filed: his answers of 10 December; documents and data)
- R-1112 Apes v cope 6:28 (b: the five a split, cope's return a full collapse); R-1113 hdm v Men 26:00 (a: a split that
  grows stays the split); R-1114 hold v RACK 7:00 (a: an undefended split of two, the went-home clause out); R-1115 round 7
  drops Step 8. R-506 and R-1108 marked where they stand.
- DEFINITIONS: splits (the held-in base, the split that grows, size's exceptions), collapse (the went-home clause), the
  standings section. Review key f1-d492-19: his answer under `answered`, no new check (written with round 7's build).
- HANDOFF: Open for Denning says they are filed; next ruling R-1116. No engine change.

## 2026-12-09 (round 6 merged into main: round-6 0ac5f4e3; trial 48212458658)
- Joined: r6-fights 83c34bf5 (fights by who fights whom, behind GVG_FIGHT_BUILD, off), r6-flags d0b1bb42 (stored flag facts), r6-killrate
  7dae97a0 (strength gap and monks' death penalty in kill_terms), r6-split-space c6d4bdd9 (`facts3.split_space`, ENGINE_NOTES 52). One conflict,
  ENGINE_NOTES only (section 51's last bullet and section 52 both kept).
- Development check 48210096484 (switch off): 6,935 plays the same as main, 322 Classic pass, selfcheck 0; the record differs from main only in
  kill_terms, decisions, state, state_moments, job_stretch, flag_chain, facts3.split_space. Switch on (local): 314/8, selfcheck 0.
- Trial 48212458658 green: 322 Classic, 15 truths, digest with no difference in any of 1,010 matches; 322 Classic again on main's key 7025f318.
- The numpy pin: all x64 jobs on X86_V3; 3 of 18 report files differ from 48166805524 (group c, at most 4.7e-14; pinned EPYC 9V45 against an
  unpinned Xeon 6975P-C). Kept: the next trial judges it, group c pinned on two machines against 48212458658's files (ENGINE_NOTES 9).
- Denning's tables from the trial's record written outside the repository (round6-tables.md); the 7 on 8 rates (item 3b) are not built.

## 2026-12-08 (branch r6-rebuild: the fights of a second by his rule, R-1110; the main-team rebuild, step 2)
- `Moments._acts_raw` reads a second by who can cast on whom, linked player to player (CAST_R by `_reach`); no act joins anybody. The cores of
  acts, the aggro bubble, the heal, step 4b's monk reach and `GVG_FIGHT_ONE_TEAM` are out. `_followed` unchanged. Behind `GVG_FIGHT_BUILD`.
- New stored fact `fights_now` (with the switch; no play reads it): the fights of each second with nothing laid on them.
- Development set: switch off the same as 83c34bf5 byte for byte; switch on 319 Classic pass, 3 fail (was 314 and 8), `jobs.selfcheck` 0.
- Measured and not built: step 1 (acts to come left out), step 2c (a following from R-350 and R-579 alone), a hit at range as a link.
  ENGINE_NOTES 12.

## 2026-12-08 (export-fix merged into main: the exporter's price, the store's leftovers; trial 48166805524)
- export.py prices by the win model's series by default (R-981); `--prices stand-in` now calls `cases.use_stand_in()`. export-reports.yml takes
  the batch's series from the branch winmodel-series (the families artifact names it in series.txt); input `prices` for the stand-in.
- cases.py `exchange_cases`: under the stand-in a play whose end has no flag lead is skipped as every other family does (cases.py 195's None);
  the five on the development set are a team wiped in the match's last seconds, a legitimate blank. Win-model runs unchanged.
- The gates read the plays file through the store: 2.2 / 2.9 / 4.8 GB (8.5 each); lean.py and lean_report.py retired. Swap steps removed.
- trial_output.sh: the win chance and the Execution rows side by side (194 to 84 s); the Flag advice cards on demand (input `cards`, off).
- Peaks in 48166805524: reports 2.3-4.0 GB, coverage 4.2, highest 4.8; families job 4 min 19 s (6 min 14). Digest the same; 14 reports
  byte-identical to 48154934632, five within 1.1e-12 (groups b and c): the 1e-9 tolerance now covers any report (noise follows the machine).
- numpy pin on x64 runners (OPENBLAS_CORETYPE=Haswell; NPY_DISABLE_CPU_FEATURES, completed after the trial); each job logs its CPU.
  Round 6's first trial judges it: kept only if reports match exactly across machines, else dropped.

## 2026-12-08 (the plays-file store merged into main, store 4942bd76; Denning's yes to build it)
- `tools/golden/plays_store.py`: an index of byte spans beside the plays file (19.5 MB, written in 61 s); each match's record and each moment
  record read part by part on demand, under a 512 MB budget (least recently used dropped). No copy of the data; the plays file stays the archive.
- Read through it: cases.py's six loads and the price's records line (`_plays`, `fields`), lean_report.py, coverage.py, `review.py execution`,
  the pressure report (its lean shim removed). The gates stay on lean.py. Workflows carry the store; `GVG_STORE=require` stops a job without it.
- Tests: `store_test.py` on the development set (Python 3.14): the store equals a plain load; 19 files byte-identical at budget 0, nothing changed in place.
- Trial 48154934632 green: 14 reports byte-identical to 48128919043, three within 1.5e-13, opening_cases by 8.6e-16 (runner noise: identical
  to whole-load runs 48080881612 and 48062274266; now a sixth such report, ENGINE_NOTES 9); digest the same; coverage byte-identical.
- Peaks: every report 2.2-4.0 GB (11.2 before), pressure parts and join 2.2-2.3 GB (8.5-8.6); execution 737 to 448 s. Swap steps kept for now.

## 2026-12-08 (Python 3.14 merged into main, py314-switch 561fbd35)
- The engine runs on Python 3.14 with the newest pinned libraries (train-requirements.txt), Denning's yes; every workflow on 3.14.
- `common.runtime()` in every cache key and in `moments._engine_key`; every pool made by `common.pool` (fork on Linux); pressure_split replaces it.
- What moved: 3.14's `sum()` keeps exact float addition through int items, so plays moved in 4 of 1,010 matches (a rounded number by one),
  execution records in 5, measures in 21, one spike kill fewer (61d1642d); digest made again (trial 48128919043, "new readings").
- Runners' memory, 3.13 and 3.14 alike: every job reading the plays file adds 16 GB of swap; the reports load it without state, kill_terms and
  decisions (`tools/golden/lean_report.py`, cases.py unchanged): 15 to 11.2 GB a report, 2.5 to 4 times faster. The store by match is next.
- Five reports' fitted figures differ in the last float digits between GitHub runs, by the runner's CPU (ENGINE_NOTES 9).
- Trials 47990368511, 48062274266, 48080881612, 48098110475 failed (digest, then runners lost); 48128919043 green: 323 Classic, 15 truths.

## 2026-12-08 (Python 3.14 trial; batch 6; hand-off)
- Python 3.14 switch on branch py314-switch 75701069: Development check 47988928311 passed; trial 47990368511 failed its digest gate (a rounded number by one in 4 of 1,010 matches, one spike no longer a kill; 3.14's more exact sums). Not merged; put to him.
- Fable Analysis 27's batch 6 (docs/fable/archive/fa27-digest-batch6.md): set 3 situation 6 put as a question, round 6's list, the grid's four questions. HANDOFF rewritten with them.
- Back-ups for 8 December set up (bk3-*, bk4-*).

## 2026-12-07 (round 5 merged into main, engine-round-5 3659a8a8)
- Round 5 (the kill to make and each decision stored beside the plays, nothing reads them, R-496) merged with his yes, no conflict.
- Trial 47969441591 at d5bd342d: 323 Classic, 15 truths, plays the same as round 4's in all 1,010 matches; pressure join and trial-output ff9b30f6.
- Gates on GitHub's runners: `tools/golden/lean.py` loads the plays without the records no gate reads (memory 17.2 to 8.5 GB); pressure join the same.
- Cache fault fixed: `tested.py` keyed by the match's id, not `id(m)`; `moments.py`'s split answer kept per split (ENGINE_NOTES 51, with the audit).
- Development check 47985213950 (engine-round-5 against main 499592f8): 82 matches, 0 errors, 323 Classic pass, 6,935 plays the same.
- Readability test 7 passed; its eleven wording items in `modelpage.py`. His one-fight answer on two review key rows (open checks; 323 Classic).
- R-1091 (a base trade: both splits) and R-1092 (an answer that follows a split home stays the answer); DEFINITIONS (splits). docs/fable/archive/fa27-digest-batch5.md.
- HANDOFF: batch 5's eight items answered (8: nothing to overrule); the r5-* branches merged into round 5 deleted; five with work not on main kept.

## 2026-12-07 (round 4 merged into main, engine-round-4 c43cd227)
- Round 4 (the state each second, its stretches, the state moments, job stretches, flag chains; R-1064 by the second) merged, no conflict; trial 47874706915.
- Three moment kinds not ready (R-496; Fable Analysis 27): capped and nobody sent, their runner set off with none of ours out, free with no pickup; `statemoments.NOT_READY` marks them, nothing reads them.
- `review.py score` with main's key on the development set's plays at 413e9885 (the same engine code): 323 Classic pass.
- docs/fable/fa27-digest-batch2.md; WRONG-TURNS 41 to 43; CLAUDE.md index line 49; HANDOFF.

## 2026-12-06 (Reading lane: the third round's facts, branch `engine-round-3`, merged)
- `facts3.py` (Fable Analysis 20's specification, Fable Analysis 22's amendments; R-1056): H57 held run, H58 four or fewer, H56 the answer to their split, H53/H61 the move home after a backline monk dies (amendment 1), H40 with pressure; kept beside the plays, nothing reads them.
- Each head gives back its kit pool on batch 18 row by row (differences each from a newer reading, ENGINE_NOTES 48); the 158 runs are the last minute's.
- Mending 1 (`execution.py`, `_far`): moves Deep Wound carried on 2 attempts; mending 2 (`story.py`'s resign by mark B). Amendments 2 to 4 reported only.
- Dev set, review score (323 Classic pass) and compare (only `facts3`) passed; trial 47612590887 passed.

## 2026-12-05 (Reading lane C12: the second round's facts, branch `engine-round-2`, merged)
- `facts.py` (heads 4, 1a, 5, 6, 2, 7, 8, 9a, 9c, 1b) and `energy.py`'s pool (head 3), from Fable Analysis 19's specification: facts on attempts (pressure ones too), deaths, res casts, runs, stand losses, split and numbers plays and the match; nothing reads them (R-496); 9b stopped (it moves the price).
- Head 1b: `data/build_kinds.json`, C33's rules and his final labels (R-1054's loosenings in), the same as C33's final rows on all 2,014 teams of batch 18.
- Each head gives back its kit pool on batch 18; dev set, review score (323 Classic pass) and compare (only the new keys) passed; trial 47580328833 passed (the first, 47577262932, failed on its input). ENGINE_NOTES 47.
- Resign deaths (R-1053): already in no record; the deaths model's cut and the model page's ten terms go with the price fit.

## 2026-12-05 (Reading lane C11: the first readings from his hypotheses, branch `round-first-readings`)
- `tested.py`: eight readings from his tested hypotheses (Fable Analysis 16 and 17), stored as `tested_call`, `tested_dp`, `tested_after_cap` and `tested_unplaced`: the spot, the choice, the direct results (R-1045's list, a window past the match's end not read) and the tested hypothesis with its verdict and size; a better call only where it held.
- Readings 1 split answers (the 8 Monk by his bar, H24, H25 and H25 by who holds), 3 res chances, 4 death penalty in reach (H2), 2 push into their res, 5 run again, 8 after their cap (H31), 6 pushed runner, 7 numbers edge with their monks' energy (H6).
- Each gives back the kit's pool on batch 18 whole; dev set, `review.py score` with main's key (323 Classic pass) and `compare.py` (only the new keys) passed. ENGINE_NOTES 46, CLAUDE.md index line.

## 2026-12-05 (Opus builder: his answers of 5 December filed, documents only)
- R-1044 energy counted with his single high set, one total; R-1045 situations tick gains and costs, hypotheses verdict each; R-1046 usual deaths for any team, report-form questions wait for the final form; R-1047 set 2 leads with numbers down from deaths, Lord situations later, tactics lines sorted by moment; R-1048 H18 to H25 then H29 to H34 tested.
- DEFINITIONS (Energy; Similar cases), HANDOFF (answered line, next ruling R-1049).

## 2026-12-04, late night (Opus builder: Fable Analysis 12's questions answered, documents only)
- R-1041: Fable Analysis 12's four plan changes (count decisions spoken to after each batch; situations at the commonest moments; the usual-deaths yardstick next; one H1 moment in final form). R-1042: a call judged in a tilted game, in points. R-1043: execution lacking = deaths against the usual on those terms.
- R-1036 noted: reach H1 only, R-457 and R-699 stand. His spike answer is no ruling (Fable Analysis 12 makes it a hypothesis).
- HANDOFF: the Lord and flag questions moved to "waiting for later"; the ten situations marked; next ruling R-1044.

## 2026-12-04, Fable Analysis 11 (Opus builder: five rulings, documents only)
- R-1040: blind situations are marked on a portal page (his choice and reason saved to the repository), never in chat, never with the sealed answers (page on `situations-page`); a line in WORKFLOW's Hypotheses. HANDOFF: next ruling R-1041.
- R-1039: one Opus builder leads the hypotheses from the checklist (now in WORKFLOW "Fable Analysis"); Fable Analysis frames unclear reasons, reads each batch before he sees it, decides what becomes a reading (adds to R-1038). HANDOFF: next ruling R-1040.
- R-1038: the better call is found by testing his hypotheses on their direct results, each priced; too few cases is a result; new hypotheses from the blind situations he judges (adds to R-1032; Fable Analysis 9's five-conditions question overtaken). HANDOFF: next ruling R-1039, Fable Analysis's Next.
- R-1037: in H1, the usual flagger taking the flag is running on a damage when he is a damage dealer by R-1036.
- R-1036: in his hypothesis H1, "damage" is every player who is not a healer, Ritualists left out for now; DEFINITIONS "Counting players"; HANDOFF: the next ruling R-1037 (now R-1038), and "the 8 monk" (slot 8 only when a backline monk by his bar) under "Decided by Claude".

## 2026-12-04, late night (Opus builder: the even fight, documents only)
- R-1034: the even fight is no play to build; a decision sets the terms of a fight, the fight is where it is carried out (audit Q5, with Fable Analysis 9). Amends R-1015 (its conditions fall away) and R-1016 (off the next round's list); R-731, R-781 stand as execution; the push on the Lord untouched.
- R-1035: the status-quo measurement is to be made (Opus, read only, `docs/opus/status-quo-measurement.md`).
- R-1015 and R-1016 marked; DEFINITIONS' even 8v8 line; HANDOFF: the Lord push and the flag proposal each wait on him with four questions.

## 2026-12-04, night (Opus builder: his answers to the plan audit filed, documents only)
- R-1025 to R-1031: rulings quote his short answer again, full messages private (D(i)); messages kept verbatim on his PC (audit Q8); he answers Fable in any Fable chat, the co-ordinator tracks the lanes (Q6); more Fable usage for self-checks and cold reads, a trial (Q7); one mock finished report when Fable judges right (Q3); the push on the Lord: Fable Analysis reads first, R-1010 held (Q4, (c)); the proving trial held (D(ii)).
- R-1032: naming the better call is a goal; the engine's favoured call tested first on his 67 marked flag cards (audit Q1, (c)); R-1008 stands meanwhile.
- R-1033: new matches wait until there are more than the 24 of 1 to 3 December to fetch (audit Q2; Opus's count: all 1,111 to November taken in).
- R-1010 and R-1016 marked held where they stand; DEFINITIONS' Lord push line says R-644 stands meanwhile.
- WORKFLOW.md: the audit's six changes written in (his words whole; the brief to Fable; "Checked against", count first, cold read; builds tested on sentences; the end-state page, the mock report, one screen a proposal, a wrong-turn list); the coordinator's row, talking with him and the questions' rule replaced.
- HANDOFF: Open for Denning holds only audit Q1, Q2, Q5, the flag proposal, the marking list, the last minutes' view and the 13 points; the rest trimmed to state.

## 2026-12-04 (Opus builder: his answers filed as rulings, documents only)
- R-1001 to R-1007: his seven answers of 3 December to Fable's fresh look at the price (the chance is what teams usually get; the price ties a change to the play that caused it, stacked plays each their share; coverage defined; "about the same" with the range behind a click; the roll dropped, its draft kept, amending R-998; no new matches for now; he marks rankings, `docs/fable/rankings-1.md`).
- R-1008 to R-1011: his answers of 4 December to the price call's questions 1, 2 and 4 (a better call named only where the data is clear, amending R-990 and R-982's point 5; a healed spike is no movement, coverage on the steady price, amending R-948; the push on the Lord before 28:00 first) and his go for jobs 1 to 3 and the seven speed changes. Question 3 followed the same day: R-1012, the late step at a base res accepted and said in a clause, looked at again when jobs 2 and 3 report.
- R-1013, R-1014: his answers on the verdict test (`docs/fable/price-m7-read.md`, 5): a general fact about a pair of calls is said neither on the line nor on the tactics page, kept as a finding to check as matches come in; "send no flag" is a choice only on three tests, else "could not run" with why. DEFINITIONS' decision line also records Fable's rule by pair of calls (not a ruling).
- R-1014's first test set right to the proposal he agreed (filing fault, not a new ruling): the runner need only be alive; "not in the fight" applies to another player who has carried a flag.
- DEFINITIONS: what the price is, the decision line, the ledger and coverage replaced; R-948, R-982, R-990 and R-998 marked where they stand. HANDOFF: the next ruling and Open for Denning only.

## 2026-12-03, afternoon (Opus, coordinator; a one-time exception at his word: Opus ran round 2's checkpoint, not Fable)
- His word (2026-12-03): the checkpoint now, cut down (no reports put to him, no fetched matches taken in); R-991 and R-996 amended (Reading's steps 7, 8, 10 with 9, 6 and 11 and the two blind spots not mended, the res and a Lord kill under way, move to the roll's round); the two kept of the sixth run go into the fit of record. To be filed as rulings by the next Reading session (the next is R-998).
- `round2`: main with `round2-reading` 58b5bfdf, `round2-sentences` e47ce0ed, `round2-team-report-3`, `opus-spec38` merged (clashes in notes 44 and this file only, both sides kept); `model.RECORD` = the wide set with "the numbers after the res" and "a certain boost counted" (not fitted together before: the Train batch is their first fit as one).
- Trial 47197235776 (new readings): 1,010 matches, 58,362 plays, 0 errors; 323 Classic rows pass (the two RACK rows of R-960 among them), 15 known truths hold, no gate failed. The digest made again; plays differ in 655 matches, as expected.
- Development set, main against `round2` (`compare.py`): 573 changed, 35 gone, 37 new of 6,936, all in what notes 44 names: the flag lead read with the cap landed (fault ii), the base res at the match's own second (step 12), the second runner (R-960), a play's place in the match. Note for Reading: HANDOFF's "no step moved a play" was not so against main.
- Merged into main; the Train batch started (add_batch no): the fit of record.

## 2026-12-02, evening (Fable, Sentences lane): the base res clock and spikes saved
- `round2-sentences` e47ce0ed (`cases.py` and notes 22 only; no play, figure or reading changed).
- R-982's point 4: the base res clock (`res_timing`) said on a numbers call, a base res call and each death of a decision's window; `res_lines`
  writes it for every hold, numbers play, base res play and death, for the page's rows.
- R-916: `spikes_saved`, each team: spikes lived through of those thrown at it, the saving prot's seconds from the first big hit, a prot
  already on the target, none. Both by `cases.py res-clock`. `usual ... all` written again: 21,129 decisions of 1,003 matches.
- Not built: the Lord push with aggressiveness (R-917); the plays file holds no enchantment on a Lord and no Blind on his attackers
  (wanted from Reading, notes 22). Development set and `review.py score` not run: only `cases.py` changed, which builds no play.

## 2026-12-02, late night (Fable, Reading lane; documents only): the sixth run of the price candidates read (46977256024)
- Each of the six blind-spot candidates against the wide set, whole, to 26:00, 26 to 28 and in the 60 s before a Lord kill, a monk's death, a base res and a boost; lurches of 30+ points counted (notes 45, "The sixth run").
- Kept for his word: a certain boost counted (+0.0006 whole, +0.0017 before a boost, both clear); the numbers after the res for the last two minutes (+0.0135, clear). The res fault and the Lord kill under way are not mended at their six moments; the next build is written, not started.

## 2026-12-02, late night (Fable, Reading lane): the price's blind spots as candidates (`round2-reading` 58b5bfdf; run 46977256024 started)
- R-996 (his "(a)": the blind spots mended before round 2's checkpoint) and R-997 (a Lord under threat read from position, his words) filed; DEFINITIONS "Similar cases".
- `features.py`: `alive_after_res_diff`, `morale_certain_diff`, `lord_kill_s_diff`, `lord_help_s_diff`, `lord_att_monks_diff`; `blind-cover` (R-707). `model.py`: `_SIXTH`, six variants on the wide set. No play moved; the record untouched.
- Checked first: the Lord's health was not blank at One v Team 22:30 or Dz v hook 8:32 (rebuilt from damage; the Lord died from full in 20 s in the first, the low value carried little in the second).
- Development set, against the raw record: 90% of the dead said back are up 5 s after the res; a boost read certain landed in 97 to 99%, one that can be stopped in 37 to 60%; a Lord with help later than his seconds left and his guard dead died within 60 s in 38 to 55% of readings, with help in time in 1 to 12%.
- Notes 45 "The blind spots"; the run (7 candidates, 70 fits) is to be read by stage against the wide set and the stand-in.

## 2026-12-02, night (Fable, Reading lane): round 2's step 13a on `round2-reading` f612fead
- `execution.snare_chances`, `say_snare`, `execution.py snares <id>`: a snare ready and unused, for the team holding it, on a pusher of the runner and on a defender at a collapse (`flag_cost[rid].snares`; `round2_lists.json` group 7). A fault where none was begun on the target in the whole span and he got away (the flag in; the split player alive).
- Development set: 451 rows in 64 matches (push 159 used, 25 faults, 16 context; collapse 168 used, 40 faults, 43 context). No play differs (6,936), no other record differs, 323 Classic rows pass.
- Found (R-707, not mended): the effects record names no caster for a Cripple under Harrier's Grasp and writes Caltrops' Cripple with no kind; `landed` is "not recorded" for 240 of 474 uses, and a Caltrops Cripple is not read as slowed by `flag_saves` or `escapes`. Notes 44, step 13a.

## 2026-12-02, evening (Opus, documents only): R-947's ten largest no-fault moments looked at
- `docs/opus/r947-moments.md`: six real (One v Team 22:30, Dz v hook 8:32, One v cope 26:33, Book v Fun 6:12, DMG v chic 20:26, NwAy v Men 8:30), four faults of the price (the res and a boost priced only when they land; Book v Fun 1:53, RACK v OG 6:04, MBP v Dz 5:14, cope v Fun 1:05), none of the match end; the price also misses a Lord being killed until he dies.

## 2026-12-02, afternoon (Fable, Sentences lane): the gate; "a fair call, but no fault found" (`round2-sentences` fcb5cfb7)
- `cases.py usual`: a result under the usual ends "A fair call, lost on execution." only where a death of the team's own in the window carries a fault, else "A fair call, but no fault found." (R-993); of 6,247 such results on round 1's plays, 4,030 have no fault found.
- `cases.py gate` (R-956): by kind, no usual result leans on unseen matches (the largest +0.24 win points); in run again, the main fight and the answer to a split it is no nearer a team's result than the plain average of the call.
- `usual_lines` records carry `foe`, `window`, `verdict`; `usual ... all` runs over every match (R-947's check); a split's account carries `lines.usual` at 60 s beside `similar`. No play can move. Not done: R-982's point 4, the Lord push with aggressiveness, spikes saved.

## 2026-12-02, night (Fable, Reading lane; documents only): R-992 to R-995 filed
- R-992: the first-minute cap of Isle of Meditation's top obelisk is a decision of the opening, like the vine seed (amends R-937, R-936); built with step 9 after spec 3.8 is checked. R-993: "a fair call, but no fault found" where no fault is in the window (amends R-987; Sentences words it). R-994: Wounding Strike not checked, out of tier 1 (amends R-918). R-995: NPCs balled on Dervishes only.
- DEFINITIONS (the errands, the worked examples, execution), HANDOFF (Open for Denning 2 answered; Reading's and Sentences' lists).

## 2026-12-02, night (Opus, documents only): groundwork for round 2's steps 7, 8, 6 and 11
- `docs/opus/groundwork-round2.md`: data checks (R-707) on 60 to 940 counted matches outside the development set, against `round2-reading` d5f7292c, and a specification for each step and the Lord record's Blind misses (none through Blurred Vision; said from the effects record); OPUS.md "For Fable".

## 2026-12-02, night (Opus background lane): specification 3.8; the Train batch's series, digest and coverage count on `opus-spec38` 4a41f1b
- `docs/opus/spec-3.8-vine-obelisk.md` replaces 3.8 of the round 2 draft, checked on all 124 Druid's Isle and 153 Isle of Meditation matches since 6 September. Seed: type id follows the seed by a chain rule (carrier of the seed's own team in 75 of 75 early caps); 137 kept home, 48 own circle and 27 theirs by 1:30, 34 later; the vine's path is not in the labels (a cell method given; no crossing read before it is drawn).
- Obelisk at (4283, 1522): a cap is a spawn flag with no stand capture and a player within 400 of it: 120 caps in 79 matches, 67 in the first minute; the Fireballs (skill 1318 hints) hit only the team without it, 935 of 935. R-970's early second: the tenth dropped, plus 1.1 to 1.7 s before the game's message; no fixed lag added (R-465).
- Train batch (`opus-spec38`, not on main): `prepare` writes `cases.py winmodel-series`; the reports wait for it (GVG_WINMODEL_SERIES); `finish` keeps it on `winmodel-series` and names it in LATEST; a trial reads LATEST.
- `digest.py` fourth hash: per-play execution measures, with `dmg_v_usual`, `strip_value`, `strip_right` and `hex_right` apart (they fail only if `eventlayer_values.json` is unchanged); per-measure hashes say which moved.
- `tools/golden/coverage.py <plays> <series>`: seconds per kind of play and in none, plays with an execution entry, the first ledger (inside one window, more than one, none) and the largest "not explained" 30 s items; run in the families job. Tested on synthetic files only; no Train batch started.

## 2026-12-02, night (Fable, Reading lane): R-947's check on `round2-reading` 48719f28
- `execution.gap_check`, `say_gap`, `execution.py gap <decisions> <plays>`: each decision's gap (its result less the usual one of the same call, win points) set against the faults in its window, by kind of moment; the largest moments under the usual with no fault found. Decisions from `cases.usual_facts` of `round2-sentences` 4c6a52d9, read only.
- Round 1's plays (20,158 decisions read): a fault on a death of its own, 16% of decisions and 36% of the shortfall; other faults only 48% and 39%; none found 36% and 26%. The counts of faults account for 8% of the spread of the gaps (8% unseen). Development set with round 2's faults: 15%, 10% unseen.
- No play moved (6,936 the same); 323 Classic rows pass. Notes 44 round 2; outputs in the sessions' notes folder (`r947/`).

## 2026-12-02, night (Sentences lane): the win model's price the default, on `round2-sentences` 8d10fbab
- `cases.py`: every report priced by the win model's series unless `--prices stand-in` is given by name (`default_prices`); no series at hand stops the run (R-460). The series is read and written mirrored.
- `winchance`: the line is the win model's (`price`); `deaths` stays the stand-in's price of the death alone; `deaths_model` is the win model's read 20 s on (R-985). "The flag lead unchanged: the chance of winning unmoved."
- Not done: the account's parts from the win model (the series holds no contributions), the similar-spots line in R-962's form, the gate (R-956), the Lord push, spikes saved. No play can move (no play's module imports `cases.py`).

## 2026-12-02, night (Opus, documents only): R-991 filed; his marking list in the handoff
- R-991 ("yes, let's stop after step 11 to bring the checkpoint forward."): Reading's order to the checkpoint is R-947's check, 13a, 7, 8, 10 with 9, 6, 11; the rest of step 13 is round 3's (under R-916). PLAN 8 and 12 and HANDOFF to match.
- His word: Opus's groundwork for steps 7, 8, 6 and 11 and the Lord record's Blind and Blurred Vision misses goes on now, while Fable's usage runs short: data checks and specifications in `docs/opus/groundwork-round2.md`, nothing built; Reading's and Sentences' lines in HANDOFF and OPUS.md "For Fable" point Fable to it.
- HANDOFF "Open for Denning" 1: his marking list for later (round 1's five reports; steps 12, 13b, 4 and 5's moments with their links; Reading's two questions: a frontliner as the target of a collapse on a split, R-702, and the NPC damage that makes a death "fed by NPCs").

## 2026-12-02, night (Opus, Report lane): the team report on `round2-team-report-3` fbaf7b0
- Branch from `round2-team-report` with main's pages; the exporter's round 2 code (5d7630c9: two-minute tallies, execution entries), kept off main by 4a183e9e, put back on main's exporter.
- R-982: the page's share was on main already (d8f3be45, 683ee263, 22a6e722); point 6 finished (a push's answer in bold). Sentences': point 4's base res words in the held, numbers, death and base res lines, 10 ("reaches at X"), 11 ("is defended by", "flagging on").
- R-990: the exporter writes each match's `usual` (cases.usual_lines: id, kind, scenario, t, team, call, his time, second read, line) from an engine that has it. The team report puts each sentence on the card of the same team and second, in place of round 3's three places, else as its own entry in the team's Decisions; a marking box each (as a decision; id `u-<play id>`). `LINES_ON` stays false; `#/report/<id>/lines` shows them.
- Checked locally on the five round 1 reports, both views, switch on and off (Sentences' scratch output for Men v RACK and cd45824c: 29 and 34 sentences, each once). The exporter's new step not run (no full run in a chat).

## 2026-12-02, night (Opus, documents only): R-990 filed; PLAN sections 1, 8 and 12 brought up to date
- His three "Yes." to the plan read against what had been done. R-990: round 2's team reports carry the decision sentences of R-962's form for him to mark, shown once R-947's check and the gate (R-956) have landed; amends R-954 (marked where it stands); DEFINITIONS to match.
- Back on round 2's lists: R-947's check (Reading, next, reading `cases.py usual` from `round2-sentences`); the Lord push with aggressiveness (R-917) and spikes saved (Sentences, after the gate, movable to round 3).
- PLAN 1: 1,007 counted matches; the decision's form from round 2's checkpoint. PLAN 8: round 2 as done and to do by lane (R-969 to R-971, R-975/R-977, R-982, R-989, R-990); round 3 cut to what is left (like spots' weights and limit, the ledger, cards once, split spots, execution events' times); the game plan rounds 4 and 5. PLAN 12: rounds fixed, R-958's four states a row.
- HANDOFF: lanes' lists; his item 4 (may Reading stop after step 11); 79 lines below the starter block.

## 2026-12-02, night (Fable, Reading lane): round 2's steps 4 and 5 on `round2-reading` d5f7292c
- Step 4, escapes from a collapse (`execution.escapes`): `flag_saves`' reading (moved whole into `_slow_rows`) on each split player over the play his split is collapsed on: a snare not interrupted, a Cripple or slowing hex with a removal ready, an archer's Pin Down, the defenders' snares and interrupts as their good play. Development set: 452 rows in 48 matches, 87 faults, 15 with his death inside 10 s.
- With it a chance says the removal its holder began and had interrupted (`stopped`); three `flag_saves` rows gain it.
- Step 5, target choice on the split (`execution.split_targets`): each kill attempt against the play's job (227 of the split's on a job to kill: 91 right, 30 wrong, 106 neither), the NPCs damaged in the order the damage went in with no verdict, NPC damage taken on a job to hold (a death fed in 38 of 507 rows).
- Checks after each step: no play differs (6,936 the same), no other record differs, 323 Classic rows pass. Notes 44; documents only on main.

## 2026-12-02, late night (Fable, Reading lane): R-989, the five broken-clock matches out; round 2's step 13b
- R-989 filed ("(a) Leave them out"): `data/model/clock_games.json`, `common.clock_games`; `replay_index` and `counts` take the five out of every pool and batch. Counted matches 1,012 to 1,007 (five fewer in the fits at round 2's checkpoint). DEFINITIONS.
- Step 13b on `round2-reading` ae7b4202 (`execution.death_after`, `say_after`): each death's `after`: raised, lay dead to the base res (at the match's own second), to the end, or not recorded; the resurrections stopped on him and by whom. 1,511 deaths of the development set: base res 769 (middle 40.5 s dead), raised 402, to the end 337, not recorded 3 (named at the end of a run).
- Checks, both changes: development set 82 matches, 6,936 plays, none changed; 323 Classic rows pass; the review key's other counts the same. Notes 44 round 2.
- HANDOFF rewritten under its limit; the older "Decided by Claude" lines stand in the handoff of main ade047f9 and in notes 44, 45 and 22.

## 2026-12-02, night (Fable, Reading lane): round 2's step 12, the base res at the match's own second
- `round2-reading` f8f99f40 (`execution.res_offset`; R-907, R-940): each match's offset from its own base res (the returns with no resurrection skill, two or more agreeing, more than half), read by every reading of the base res through `GameState.next_res`, `res_marks`, `res_phase`. 25 of 1,015 matches lie off the mark, all early, by 3 to 12 s, each borne out by gvg.report's recorded length.
- Found: a player dead when the Lord dies is stood up at the end of the match; about 150 such returns were counted as base res by round 1's count of 47 matches. Six matches hold no one base res; five of them have a broken clock (put to him, HANDOFF item 5).
- Development set: 151 plays change (`res_in`, the hard res), 4 pinned plays go, 3 pinned and 11 base res plays come, all in Men v Apes, 옷옷옷옷 v Men and QenK v Fun; the other 79 matches the same; 323 Classic rows pass. `res_in` feeds the win and deaths models: their fits move at the checkpoint. Not covered: the result at the second an exchange ends (still on Reading's list).

## 2026-12-02, night (Fable, Sentences lane): his five answers filed; R-962's form at his times
- R-984 (his time for each kind of decision), R-985 (Time Y of a death 20 s), R-986 (an exchange ends when the last runner is in or stopped, amending R-967), R-987 (the eight examples right), R-988 (the usual result given, the gap not said; the chance weighted more) filed; DEFINITIONS replaced.
- `round2-sentences` a724ab8a: `cases.py usual` (every decision's sentence: the guild's result at its kind's time, the usual for the same call, the best other answer, the faults), `his_time`, `exchange_end` by R-986, `cases.py level` and CHANCE_WEIGHT 3 (a spot's chance lies 2 to 8 points from its like spots' in place of 3 to 23, the like spots 6 to 11% further on the rest). No play can move; the development set was not run.
- The checks, run after (`round2-sentences` 4c6a52d9): development set 82 matches, 6,933 plays, none changed against 43be880a; 321 Classic rows pass, the 2 known RACK double-run rows fail (R-983); 21,663 sentences written with no failure.
- Wanted of Reading: the base res record at 30 s, the result at the exact second an exchange ends, a death's chance 20 s on. Of Report: the lines on the page (`cases.usual_lines`).

## 2026-12-02, night (Fable, Reading lane): instant skills' uses; round 2's step 3, the runner pushed
- A check (R-452, R-707): gvg.report records a stance, a shout or a flash enchantment as `skill.activated` and no module read it, so every instant skill read as always off recharge. `Forensics.casts` takes those rows in as uses (the record checked on eight matches first: 3,478 rows, all instants). Development set: no play and no execution record moves; one flag-save row loses a false chance; step 1's 61 knockdown faults all stand.
- Step 3 (`execution.runner_pushed`; R-910, R-922): his speed, his defence on the players pushing him and his team's help, read over the play's span (RACK's Mes/A 1:08 to 3:53, not the push record's 1:54); the usual wait measured, 1.5 s (81 defences used). 827 rows on the development set, no play moved, 323 Classic rows pass. `round2-reading` c286a29a; notes 44.

## 2026-12-02, evening (Fable, Reading lane, a new session): R-983 filed
- His word "(a)": the fit of record lands with round 2 at its checkpoint, not before; until then the reports and Sentences use the wide set's held-out series of run 46888539663 (`winmodel-series` 120da00). DEFINITIONS, HANDOFF to match; documents only.
- Round 2 on `round2-reading`: `price-switch` and main merged in (no play differs on the development set); step 2 built, the main fight while a split is out (R-914; `execution.main_even_rows`): 114 rows in 42 of 82 matches, no play moved, 323 Classic rows pass (2310a33e; notes 44).
## 2026-12-02, afternoon (Fable, Sentences lane, session 2): Time X, Time Y and the worked examples on the wide set
- On the wide set's held-out series (run 46888539663, `winmodel-series`), round 1's plays and the stored reports; `round2-sentences`. Put to him, none ruled on.
- Time X: 16 of 47 pairs of answers clear, 20 with no effect to time; the clear gaps are 2 to 4 win points. Their boost 150 s; numbers after kills 60 s; flag answers weak or none; a split's answer and the base res none.
- Time Y: a death costs 4 to 5 win points, four fifths of it by 20 s; a spike and the first death of a fight 20 s, any death 40 s.
- `cases.py example` (new): one decision's facts in R-962's form on the price in use; the exchange cases carry the price. Eight examples written from it, one a kind of moment.
- Found: a stopped runner's exchange ends at the next boost, too late in the first example; a 150 s window runs into the next decision; like spots often do not stand round the spot on the chance of winning.
- Notes: section 22 of `docs/ENGINE_NOTES.md`. No play, card or stored row changed.

## 2026-12-02, afternoon (Fable, Sentences lane): his words on the two lines he could not read
- His word, (a): a read at which none of the split is on their ground says which. Before: "20 and 40 s in, MBP's split is not on Crew's ground (over, or not there yet)."; after: "20 and 40 s in, MBP's split is already over (it ended at 9:20)." or "none of MBP's split has crossed yet". A split is told once it has crossed, so one still out and off their ground at that second is said "none of MBP's split is on Crew's side at that second" (3 of 20 in the five reports).
- His word, (b): the "Tested on unseen matches" line comes off the card and is said once at the report's foot for each kind of moment. A split's `lines` end with `foot`, the sentence for its size: "A split of one player: checked on matches the engine had not seen: holds as advice." or "...: not proven on unseen matches: a description, not advice." The page places it (Report); `tested` stays.
- `cases.py`, words only. `round2-sentences` 9e666a7b (notes 22). The five reports exported again: run 46919039794, queued behind Report's 46918173719. No card's first line changes, so none of his marks is flagged anew.

## 2026-12-02, midday (Fable, Sentences lane): his changes from MBP v Crew in the words; the defender form his word
- His word: the defender form stands ("Mes/A is defended by Crew's Ritualist"); notes 22 records it in place of 56cc50b2's note.
- `cases.py`, words only (no play, figure or reading changed). The opening: "Mes/A waits back for the next flag" (was "waits back at the flag spawn for the next flag"); the last sentence ends "MBP caps first at 0:20." (was "...; Crew caps over it at 9:05."). Done where `opening_account` prints the description; its root is the Reading lane's (`story.py`, `jobs.py`). The flag cards' "who waits back at his flag spawn from" the same.
- A split's first sentence is the card's title: "MBP's split by the back door: one player (Ritualist). Leaves at 0:04, crosses to Crew's side at 0:48, reaches at 1:10." (was "..., sent against Crew. Leaves ..."). A flag card's first sentence already is its title ("Crew's Mesmer sets off for a flag (single run)."). The category before it ("Flag:", "Split:") is the page's.
- Not `cases.py`'s: "In other matches" in his form (the page composes it from the similar-spots line, unchanged), morale and "Additional context".
- Proposed, not built (HANDOFF, Open for Denning 5): the "Tested on unseen matches" line and "(over, or not there yet)". In the five reports the second is a split already over 17 times of 20, and 3 times one whose players are not across at that second.
- `round2-sentences` 66440a1a. The five reports exported again: run 46916006658. Of his nine marked cards on MBP v Crew, the opening is reworded and asks to be marked again (new); the five splits, already flagged, are reworded again; the three flag cards are not touched.

## 2026-12-02, morning (Fable, Sentences lane): a defended split in his form (points 10 and 12 of his 13)
- His point 10, as he wrote it: "Mes/A is defended by Crew's Ritualist." `cases.py` `_answer_words`, words only (no play, figure or reading changed): the split's players are the subject, as when undefended; a defender is always said with his team. Before: "20 s in, Crew's 8 Monk is defending MBP's split (Ritualist, Hammer)."; after: "20 s in, Ritualist and Hammer are defended by Crew's 8 Monk."
- Where not all of the split is there: "1 of Crew's split of 3 is defended by One's Dervish, Hammer and 8 Monk". A collapse and the whole team's turn keep their words.
- His point 12 ("Crew flagging on Mes/A") was already in a split's spot sentence (55d9fa44) and in the live reports; the page shows no flag situation on a split's card (6b81032b). Two runs of the five reports are said without the runner ("MBP flagging", "Book flagging"): no flag play tells that run, so its runner is not in the plays (the Reading lane's to give).
- `round2-sentences` 141f69af (notes 22). The five round 1 reports exported again with it: run 46900682161. Of his nine marked cards on MBP v Crew, five (the splits) already ask to be marked again since the 2 December rewording of their first line; this change rewords the Decision row of four of them and flags none anew (a mark is tied to a card's first line).
- Nothing that reads the win chance was touched (the price is being switched, R-981): Time X, Time Y and the worked examples wait.

## 2026-12-02, afternoon (Fable, Reading lane): the switch's trial read (run 46921147583): no play moves; the key's failure is not the price
- Digest: 1,015 matches, 58,719 plays; plays differ in 0 matches, moments in 0, execution records in 0.
- The families step failed at the review key: f1-45cf-4 (Men v RACK 0:51) and f1-d492-9 (hold v RACK 3:04), both amended on main to a RACK double run after round 1's Train batch (R-960); the reading that gives them is round 2's second-runner rebuild, not on main. Main's own engine fails them today.
- `execution_cases.json` differs in the four measures that rest on `eventlayer_values.json`, which the Train batch wrote after its own read; not the price. The per-play execution measures are in no hash of the digest (for Opus).
- The fit of record (a Train batch on main) cannot pass the key until the second-runner reading lands: with round 2, or early at his word.
- The wide set's held-out series, mirrored, kept on `winmodel-series` (120da00) so Sentences can build on it now. Nothing landed on main but documents.

## 2026-12-02, midday (Fable, Reading lane): R-981 ("Go with wide.") and R-982 filed; the switch built; trial 46921147583 started
- R-981: the price is the win model's wide set, mirrored, no blend; the blend's gain kept as a lead. R-982: his 13 points on the team report (amending R-954's form). DEFINITIONS to match.
- `model.RECORD`: the wide set is the win model of record, the default of every fit; tested equal to the candidate's fit on 60 matches (difference 0.0).
- Found: `reading-price` carries round 2's reading changes (two marked NOT FOR MERGE), so it cannot land. `price-switch` = main with the price's four files alone (54ac24e); the win model's table is the same on it.
- Trial 46921147583 on `price-switch` started to count the plays that move (none expected: no file a play is read by changes but three lines of `cache.py`); not read. Nothing landed on main but documents.
- Left for their lanes: the mirrored series and the default price in `cases.py` (Sentences); the series in the Train batch (Opus).

## 2026-12-02, mid-morning (Fable, Reading lane): the fifth run read (run 46888539663, the last); the rule picks the wide set
- Five candidates on the same 111,246 readings; the base 0.3448 again (0.3461 to 26:00, 0.2614 in the last two minutes); notes 45, "The fifth run".
- Narrow 0.3449 | 0.3464 | 0.2458; mid 0.3443 | 0.3459 | 0.2411; wide 0.3445 | 0.3461 | 0.2411; wide blended with the stand-in 0.3422 | 0.3437 | 0.2477 (the stand-in's weight 0.23 to 0.35).
- All four gain in the last two minutes over the base (+0.0155*, +0.0202*, +0.0202*, +0.0136 not clear); none is told apart from it whole. Narrow is worse to 26:00 by 0.0003, clear by a hair.
- R-980's rule: of the three sets, the wide set. The blend clears on the ranges, not on the figures of the last two minutes; its gain over the wide set (+0.0023) is not clear of nought. It is not calm alone: the wide set shrunk by the same weight scores 0.3604.
- Put to him: the wide set (recommended) or the blend. No price switched, no play moved.

## 2026-12-02, morning (Fable, Reading lane): R-980 filed; the fifth set built; run 46888539663 started (the last)
- His word after the fourth run: one more run, the base as the line, four options. R-980 filed (amending R-979's one combination); DEFINITIONS.
- Narrow: the base with the tiebreak on aggressiveness and a boost that cannot be stopped (he dropped the clock's steps). Mid: narrow with the main fight on the enemy half, counts smoothed, NPCs killed late, aggressiveness and the Lord's health. Wide: mid with an enemy dead with no res left and a dead monk. Wide blended with the stand-in (his question).
- The blend (`model._blend`): both prices mirrored, averaged in log odds, the weight for each group of matches chosen on the other nine. The rule for the switch is set before the run.
- Tested as code only (made-up data; the whole path on 40 matches). A caution kept for the reading: a blend can gain from calm alone, so it is set against the wide set shrunk by the same weight.
- Run 46888539663 (`reading-price` 2b0eef3, 5 candidates) started; not read. No price switched, no play moved.

## 2026-12-02, dawn (Fable, Reading lane): the fourth run read (run 46814275927); three combinations proposed
- Twenty-one inputs each alone on the base (the four with the tiebreak reached, 0.3448 again); notes 45, "The fourth run".
- No single input beats the base clear of nought. Cost nothing: the main fight on the enemy half, counts smoothed, the clock in two-minute steps, a boost that cannot be stopped, NPCs killed late, aggressiveness and the Lord's health. The tiebreak on aggressiveness gains in the last two minutes (0.2477 for 0.2614, clear).
- Level: an enemy dead with no res left (a hair worse late), a dead monk, the base fitted steadier. Cost: positioning, the fight state before, fight in a base, morale in two; worse late: the Bodyguard killed, usual time down, NPCs by the clock.
- The blending look on its series: the inputs neither add to each other nor cost; the stand-in's blend gain (+0.0027) is not taken by its two inputs.
- Proposed for a last fit: a narrow, a wide and a widest combination with the base as the line. No price switched, no play moved.

## 2026-12-02, before dawn (Fable, Reading lane): the blending look; the fourth set built (R-979); run 46814275927 started
- The blending look on the three runs' held-out series (no fit): no candidate adds to the four with the tiebreak reached; the stand-in does (+0.0028 at a weight of 0.2, clear; +0.0081 at 18:00 to 26:00). It reads gvg.report's aggressiveness (what decides 28:00, R-634) and Lord health; the win model read neither.
- R-979 filed: more inputs where they do not cost, each alone on the base first; his definition of an enemy killed with no res left.
- Eleven columns, 21 candidates, each alone on the base: an enemy dead with no res left, NPCs killed late, the Bodyguard killed, a monk killed, positioning, the main fight on the enemy half, a damage lead, aggressiveness and the Lord's health, the tiebreak on aggressiveness; eleven earlier candidates again; the base fitted steadier.
- R-707 for the res reading: 366 of 367 res casts are of a skill on the caster's observed bar. Tested as code only on all 1,111 matches. Run 46814275927 (`reading-price` 68e808c, 23 candidates) started; not read yet. No play moved.

## 2026-12-02, small hours (Fable, Reading lane): the third set's run read (run 46802344891); one price named
- Twelve candidates read mirrored on the same 111,246 readings, by stage with the split at 26:00, each paired by match against the four together; notes 45, "The third run".
- The tiebreak reached mends the tiebreak: a Lord damage lead of 1,000+ from 27:00 said 92.8 for 82.0, won 97.6; the last two minutes 0.2614 for 0.3040 (+0.0427, clear), nothing lost before 26:00; whole 0.3448. hdm v HC at 27:00: hdm 74% for 37%, won.
- Small or nil: the clock in two-minute steps (+0.0077 in the last two minutes), a boost that cannot be stopped (its check mended, the test level), the monks under pressure (level, jumps most), deaths that last to the end. Hurt: pinned in its base, the fight state before, strength learned from the match (-0.0055), all together (-0.0083).
- Named for his word: the four together with the tiebreak reached. No price switched, no play moved.

## 2026-12-02, late night (Fable, Reading lane): the third set of fixes to the price built (R-978); run 46802344891 started
- His words to the price question: "(d) anything else we can fix?", then "Let's go with everything except for items 8 and 9". R-978 filed: seven fixes tried in one run before any switch; out, the health lead by hall and more matches.
- R-707 first (`features.py monk-cover`, 40 matches): gvg.report's interrupts of monks pass (1,109 of 1,109 with the raw interrupt or stopped cast), hexes on monks pass as hexes put on (97% with the caster's cast at the monk), enchantments pass as an estimate (ends modelled in half); its knock-down list fails (270 of 1,060 knock-downs in the raw track have no row), so that input reads the track.
- The root of the tiebreak's miss found: the fit cuts an input into 16 steps of equal count and joins a rare value to its neighbour (a state worth 2.5 on 0.3% of rows learned as 0.3 on made-up data; 1.4 to 1.6 with its own step). A candidate may now give the fit an input's steps.
- Thirteen columns and ten candidates on the four together: the monks under pressure, the tiebreak reached (the lead over what the team behind can still do before 28:00, and the leader's Lord guard), strength learned from the match (kills and boosts so far with the strength gap; also without the clock), pinned in its base, a boost that cannot be stopped, the clock in two-minute steps, deaths that last to the end, the fight state before, all together. Five checks added.
- Tested as code only: all 1,111 counted matches, every reading mirrored; the whole path on 50 matches. Run 46802344891 ("Price candidates", `reading-price` aff444f, 12 candidates, 120 fits) started; not read yet. No play moved; `model.py`, `features.py` only.

## 2026-12-02, night (Fable, Reading lane): the candidates' run read (run 46780326317); the price put to him
- All 22 candidates of the price review fitted on GitHub (47 of 47 jobs) and read mirrored on the same 111,246 held-out readings of 1,009 matches; notes 45, "The candidates' run".
- Log loss: the stand-in 0.3604, the win model as it is 0.3481 (+0.0122, clear). No candidate beats "as it is" clear of nought; nearest death penalty by player (0.3462), a health lead (0.3465), the monks' energy (0.3471). Nineteen of 22 beat the stand-in clear.
- Strength with the clock (R-972) scores level (0.3479) and mends the largest fault: the stronger team behind on the field -2.9, -8.0, -8.9 by stage for -8.7, -17.4, -19.9; the stronger side priced right at every stage. Costs: the first five minutes a little worse, more jumps.
- Do nothing: a carrier near the stand, a full pit, fight in a base, held in its base, a dead monk, the boost's gain, counts smoothed, the 28:00 cut, NPCs by the clock, the tiebreak's clock. Hurt: finer curves, fight state smoothed (it mends the flicker), usual time down. All together is worse than each alone.
- Still wrong: the tiebreak in the last minute (said 82, wins 98), the stronger team behind from minute 10 (8 to 9 points), a boost's last 30 s, the over-reaction.
- His answers filed: R-974 ((a), one more fit of the kept together, nothing discarded) and R-975 (the last minutes are not mended by a rule; how they are shown is proposed first). Two candidates added (`the four together`, `the three inputs together`; reading-price 6aabc93, code only); run 46791543745 started. By stage with a split at 26:00: every price foretells the last minute best (as it is 0.2377 from 27:00, 0.3489 before 26:00).
- The second run (46791543745) read: the three inputs together 0.3440, the first to beat "as it is" clear of nought (+0.0041), the strength fault left in; the four together 0.3451, the fault mended and the first ten minutes gained, its lead over strength with the clock alone (+0.0029) not clear. Proposed to him: the four together. R-976 (the opening's chance at 1:00) and R-977 (the last minutes' view, after the switch) filed. No price switched, no play moved.

## 2026-12-02 (Fable, Sentences lane): the account sentences made clearer (his 13 points on the match report)
- `cases.py`, words only (no play, figure or reading changed), by the Report lane's map of the points: no base res in a split's or a push's spot; "reaches at X"; the answer by name ("Mes/A is defended by Crew's Ritualist"); the split's line shorter; "Crew flagging on Mes/A"; colons in what followed. The opening's record gains the read at 60 s for the page's 1:00 line. The page does points 1, 2, 4 to 8. Not `cases.py`'s: the flag cards (R-903), the Other moments lines and the death lines (the Reading lane's files). Notes: section 22.

## 2026-12-02, later (Fable, Reading lane): the audit of the win model before the candidates' run; R-969 filed
- His words: "I feel like there are probably other fixes to the win model that have to happen." Every input set against how often the team won (1,009 matches, the held-out chance mirrored), whole, by stage and in even games; notes 45, "The audit".
- Found, largest first: strength keeps its full weight when the field says otherwise (a team 100+ stronger and behind on two of five edges from minute 20: said 37, won 17.5; the stand-in has it too; the late faults of the first pass are this one); the tiebreak in the last minute (a Lord damage lead of 1,000+ from 27:00: said 80.5, won 97.6); the monks' energy missing (20+ behind: -8.7); a boost coming by what it adds (+3.5 with room, +1.3 on a full boost); a team held in its base (-2.5, -6.7 late); the counts of who stands where flicker (the main groups' 11,784 times, the fight state's 735); step curves; players in a full pit (-4.6 mid-game).
- Not faults: a dead monk against another dead player (-1.8, not clear), the flag lead, the stand, splits, NPCs (by the clock too), time down in even games.
- Built, not fitted: eight columns (`boost_gain`, `lord_catchup`, `monks_alive_diff`, `monk_energy_diff`, four `_smooth` counts), twelve variants beside the seven (190 fits in all), the strength gap allowed into named pairs with no curve of its own, four checks added to `model.py checks`. Tested as code only (every earlier figure of `checks` the same to the decimal).
- After his questions and the Opus measurement (`docs/opus/unpriced-actions.md`): a ninth fault (death penalty on one player, weak) and candidates for a health lead, a carrier near the stand and the lowest monk's energy; 22 variants, 220 fits, 18 columns. Not built: hexes, enchantments, monks knocked down or interrupted (R-707 first), the halls' objects.
- R-970 (the obelisk's caps are caps, read 2 to 3 s early), R-971 (no vine seed in the win model for now), R-972 (strength counts for less as the clock runs and the field speaks, amending R-946), R-973 (all 22 in one run).
- R-969: a cap with no player is given a team, built with round 2's Phase B. Engine files changed on `reading-price`: `model.py`, `features.py`: nothing a play is built from.

## 2026-12-02 (Fable, Reading lane): the price review: both prices through one checks command; the candidates built
- `model.py checks`: every price through the same checks, the calibration by stage and strength gap and the held-out test, one command (it gives the first pass's figures back with `--exact`). `model.py standin-series` puts the stand-in on the same 5 s grid; its series of run 46674645824 is on `winmodel-series` beside the win model's.
- Found, 1,009 matches: the win model as it stands beats the stand-in on the held-out test (log loss 0.3487 against 0.3604; gain +0.0117, 90% range +0.0011 to +0.0217), at every stage; mirrored 0.3483. The stand-in does not price a player being down (gap -3.7 in the 20 s after a death) nor a fight being lost (-4.0). Both say 2 to 4 points too much for the stronger team from minute 10.
- The missed opening cap, at its root: 141 of 8,787 caps are recorded with no player (76 matches, 122 in the first five minutes) and `state._flag` drops them. The fix is set out in notes 45 and not built: it moves plays.
- The candidates, built and not fitted: five new columns of the win model's table (`dp_diff`, `boost_diff`, `down_usual_diff_s`, `fight_state_smooth`, `fight_base`), seven variants (`model.py candidates`), `data/benchmarks/time_down.json` (`features.py time-down`). The run is a checkpoint's, on GitHub.
- Engine files changed on `reading-price`: `model.py`, `features.py`, `cache.py`: nothing a play is built from. Notes 45 rewritten.
## 2026-12-01, late night (Fable, Sentences lane): a flag call read at the end of its exchange; like spots level at the start
- `cases.py exchange <plays file>` (R-967, notes 45): the end of a flag exchange (the later flag in; the boost that follows where a runner is stopped or no answer is sent), the plain results in their parts at that read, and like spots whose two groups are level on thirteen parts of the start. No price in any figure; `cases.py` only, no play moved.
- On round 1's plays (1,012 matches, 5,097 plays, 7,690 reads): 77% of exchanges are reached by the stored record; the 30 s record is too coarse (the read is 13.8 s late, 13% of the deaths counted fall after the end) and too short (a quarter not reached, mostly held-off exchanges): the exact-second read is asked of Reading at a checkpoint.
- Level spots: 4,653 of 7,690 (61%) at a cut measured from random halves (0.48); 1,583 also stood round. Held off less sent over them: net kills +0.24, flag lead -0.12.
- Notes: section 22 of `docs/ENGINE_NOTES.md`. Held: worked examples, Time X, Time Y (R-946, R-963).

## 2026-12-01, late night (Fable, Reading lane): the price review's logic pass; R-962 to R-968 filed
- R-962 (a sentence names the guild and carries the why), R-963 (the price review first: a win model that beats the stand-in), R-964 (the logic pass), R-965 (a death and a quick res), R-966 (a flag lead's worth, a boost), R-967 (a flag call judged at the end of its exchange), R-968 (NPCs late: a check).
- Notes 45 (`docs/engine_notes/45-price-review.md`): the first worked example in parts (the runners are not down flags; the 60 s read is mid-exchange), the walks of Men v HC and hdm v Men, twelve checks of the win model on 1,011 matches.
- Found: the win model over-reacts and does not lag; its chances do not mirror; a quick res is taken back a point too much; the chance should rise about 2.5 points in the last minute before a boost; a cap missed in the opening in some 22 matches (not root-caused).
- Stored data only: no play moved, no engine file changed. The checks ran from scratch scripts, to be made a `model.py` command when the price is rebuilt.

## 2026-12-01, night (Fable, Reading lane): R-960 and R-961 filed; the second-runner fix landed on `round2-reading`
- R-960: hold v RACK 3:04 is a RACK double run told from 2:28, as Men v RACK 0:51. R-961: his removal at 2:11 in Men v RACK is late, as built (R-941 stands; a monk busy protting is no excuse).
- Main's review key: f1-d492-9 amended in his words (first check retired, a new one on the double run); f1-45cf-4's old auto check retired, its open check closed.
- `round2-second-runner` (a0dad23) merged into `round2-reading`. Development set: 323 Classic rows pass, none fails; 140 plays move in 20 of 82 matches (86 changed, 31 gone, 23 new), as measured before.
- The engine tells hold v RACK's double run from 2:14 (the first second of the Air Ele 2's walk home), where his word is 2:28 (clear of his team): Decided by Claude, his to overrule.

## 2026-12-01, evening (Fable, Reading lane): his model of the match report filed; the second-runner fix rebuilt
- R-943 to R-952 filed from his discussion with Fable and his answers to the coordinator: Time X and Time Y measured for each kind (amends R-886, R-887); the sentence a decision says and the faults after it; measured weights and a distance limit for like spots (amends R-544); the price reviewed with the win model as candidate (amends R-904); the faults-against-gap check; the ledger; no guild filtered; worked examples first; the round plan. R-951 settles R-942: the runner's team's fault whoever had the interrupt.
- R-953 to R-959 filed from his answers to Fable's review of the plan: the split spots read again in round 3; the team report keeps its form and layout; round 3 the model alone, the game plan round 4 and 5; the gate asks whether a call's usual result holds; Discovery folded in; the grid's count becomes the ledger; the advice list waits for Time X. PLAN 1, 8 and 12, REDESIGN "What waits" and DEFINITIONS follow; the review's note is deleted.
- DEFINITIONS gains "The match report's model"; PLAN's rounds 2 and 3 carry the three checks and the model; the pending note is deleted.
- The second runner rebuilt at its root on `round2-second-runner` (a0dad23): a stop is passed over only where the walk before it left the field. Men v hold 10:12 passes; hold v RACK 3:04 fails and waits on him; 140 plays move in 20 of 82 matches (177 as first built). Not landed (R-494).

## 2026-12-01, afternoon (Fable, Sentences lane): Time X, kind of decision by kind
- `cases.py timex` (a report; no play, card or price moves): when the gap between two answers has reached 90% of the largest it gets, with the share of redrawn matches at each time. `data/model/timex_cases.json`.
- On round 1's plays (1,012 matches): flag answers show by 60 to 90 s and fade by 180 s; numbers calls 60 to 120 s; the main fight while a split is out 120 to 180 s or later; 17 of 47 pairs show no effect to time.
- `cases.py timey`: Time Y for deaths from the stored reports; both times on both prices. A death shows by 20 s on the win model, about 120 s on the stand-in; the answer to a run shows on the stand-in only.
- Main merged into `round2-sentences`. Notes: ENGINE_NOTES 22, last two items.

## 2026-12-01, afternoon (Fable, Reading lane, a second session): his two answers on the flag run, and the two faults from Men v RACK 0:51
- R-941 filed and built: a removal on a slowed runner is late, and a fault, more than 50% slower than the usual wait (2.1 s; 33 of 111 on the development set); the row says how much slower.
- R-942 filed and built: a snare or knockdown not interrupted is a fault, any other listed spell a count (613 rows). Whose fault it is ("runner's fault") is put back to him.
- The flag lead beside a position is read with the cap of its own second (`_state`): 291 of 6,933 plays move, in the lead alone; 323 Classic rows pass. `round2-reading` fa3aca7.
- The second runner who stops short: built on `round2-second-runner` (5786a28), not landed. It makes his amended row hold, meets two Classic rows (hold v RACK 3:04, put to him; Men v hold 10:12, a misreading to rebuild) and moves 179 plays, not 18.

## 2026-12-01, afternoon (Fable, Reading lane, the same session): round 2's steps 0 and 1 on `round2-reading`
- Python 3.12.10 on his computer (his yes); the engine runs there (the development set in two minutes; a Windows fault of the worker pool worked round, notes 44, round 2).
- R-937 filed (each cap of the top obelisk one line for now).
- Step 0: round 2's checks of the data counted by every run (`execution.round2_checks`), four of them faults that stop it; the lists file `data/model/round2_lists.json` (groups 2 and 3).
- Step 1: saving a flag run (`execution.flag_saves`), tested on Men v RACK 45cf6756, 0:57 to 3:53, against his account. No play moves (6,933 the same on 82 matches; 323 Classic rows pass).
- The obelisk: `other_stand` reads his two caps and not Fun's drops; on 130 counted matches it reads 84 caps in 61 matches, not 2 in 80 (put to him).
- Not done: the two Reading faults from Men v RACK 0:51 (notes 38); what counts as a late removal (put to him).

## 2026-12-01, midday (Fable, Reading lane, a new session): his word of 1 December filed
- R-935 (the numbers moments, a team held in its base and the boost stay on round 3's list) and R-936 (the top obelisk of Isle of Meditation is not a first-minute errand; amends R-924). DEFINITIONS.md gains the errands' line; 3.8 of the round 2 specification is marked: the vine seed alone.

## 2026-12-01 (Fable, Reading lane, the same Claude Code session): three failed Train batches, their fixes, the batch landed
- The Train batch failed three times here and committed nothing each time (46577496690 and 46644371210 in `prepare`, memory; 46665843331 in `part`, a henchman game). Each stop and its fix: ENGINE_NOTES.md 38, last items.
- Memory fixes, no play moved: the win model's tables read one at a time (625d890); the fight-state predictions no longer built twice, the deaths model's jobs made one at a time (26cf98c); a memory watch beside `prepare`, `part` and `finish` (`tools/golden/memwatch.sh`).
- `batch-henchman-values` (d92859c, at Denning's word): the event-layer values leave out the games with a henchman (R-477); the read of fetched matches reads what a batch takes in, henchman games through their two steps, with the win model's table as a step (549 matches clean, 46672972828).
- Denning's standing yes (in `docs/WORKFLOW.md`): a fix of memory or time alone which moves no play may be merged and the batch run again without asking him.
- The fifth batch landed (46674645824, main 520e408, batch 18): 636 matches added, 1,015 read, 58,719 plays; the 524 matches read before differ in 0 plays and 0 moments, execution records in 386 (the usual rank and the values move, R-926); 323 Classic rows, 15 truths; the win model 85% on unseen matches against 77% for strength alone (log loss 0.361 v 0.482).
