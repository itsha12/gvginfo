# Engine notes: how each reading is built, and what it was tested against

Read the section for a reading before changing it, and keep it up to date the same session. The index below is the
only part read at a session's start (moved here from CLAUDE.md on 2026-12-13, R-1146). Sections no longer in force
keep a stub heading here and their text in `docs/engine_notes/archive.md`; no section number changes.

## Index (read the section before changing that reading)

- 1. One model family in tiers
- 2. Five kinds of input
- 3. Inputs capped by the data
- 4. No engine change between chunks (archived: `docs/engine_notes/archive.md`)
- 5. Discovery (retired, R-894; its two rules stay)
- 6. Macro and micro answers
- 7. Questions for Denning
- 8. The engine on the new trim: energy, degen, flag returns (stage E, step 2)
- 9. Checking the reading after every change
- 10. The fresh start of 2026-11-15 and his grades
- 11. Which part of a divided team is the main team
- 12. A player counts in one fight only; numbers flickers
- 13. When a split ends and what kills it (11 to 13: build log `docs/engine_notes/11-13-log.md`)
- 14. When a split starts
- 15. How flags are told on the page
- 16. A push on a flagger
- 17. A part-run
- 18. A flag handed on; a flag left lying
- 19. A flag held at home
- 20. When the match is over
- 21. The known truths
- 22. The similar cases and the flag family (cards, ladder, advice test)
- 23. The split family and the main fight while a split is out
- 24. The kinds that follow: pushes, holds, base res, opening, hand-offs
- 25. The Lord push and Lord damage; the Lord push as built (round 12, item 7; R-1212, R-1239, R-1187; `jobs.lord_push`, on main 18 December)
- 26. What each prot did, degen and interrupt attempts (summary data)
- 27. The measurements of R-572: execution, NPC damage, pair rule, split at all, stake
- 28. A numbers advantage from kills is not a family
- 29. The numbers record
- 30. No new rule to answer a wrong row
- 31. Fail loudly
- 32. His marks go into the review key
- 33. Game reviews by whole games
- 34. Documents
- 35. The readability test
- 36. The decision tier rebuild (REDESIGN.md) (archived: `docs/engine_notes/archive.md`)
- 37. Bundle 4 on its branch: story, records, line-up, gates, stage D, jobs (archived)
- 38. The Train batch: the read check, memory, henchman games (R-398's list archived)
- 39. Guild hall maps, which archer is which (R-1226; `state._by_labels`, `hallmap.measure_posts`), and Isle of Solitude's halves (R-1243; `Hall.field_side`)
- 40. The TQs (retired, R-894)
- 41. The causal map and the old node models (retired, R-894; the deaths model stays)
- 42. A backline monk, told by his bar (R-698)
- 43. Monk casting efficiency (R-689, piece 4)
- 44. Execution, the build (R-701 to R-856; the catalogue is `docs/EXECUTION.md`)
- 45. The price review (R-946, R-962 to R-968; notes `docs/engine_notes/45-price-review.md`)
- 46. The tested calls: the first readings from his hypotheses (Fable Analysis 16's round, `tested.py`)
- 47. The second round's facts: from the tested hypotheses (Fable Analysis 19's round, `facts.py`, `energy.py` pool)
- 48. The third round's facts: from the tested hypotheses (Fable Analysis 20's round, `facts3.py`; mendings in `execution.py` and `story.py`)
- 49. Round 4 joined: the state each second, its stretches, the moments found from it, and R-1064 in the kill ratios (`statemoments.py`; three moment kinds not ready, R-496)
- 50. The kill to make as a measured rate: the record (round 5, item 11; R-1084, R-1086, R-1088, R-1089; `killrate.py`)
- 51. Each decision read by what it did to the numbers: the record (round 5, item 12; R-1084, R-1014, R-1078, R-1081, R-1085 to R-1087; `decisions.py`; five known gaps)
- 52. The space of a split, in walked seconds (round 6, item 2b; `facts3.split_space`, stored with the fights switch off and on)
- 53. The monks on every fight of a divided team (round 8, step 1; R-1127; `Moments.fight_monks`, a stored fact), and the label: his order of the name (R-1129 to R-1133; `Moments.name_label`, a stored fact)
- 55. Who defends a split (round 8, steps 5 and 5b; R-512, R-519, R-1110; `jobs.defence`): stored as a label, read by nothing; round 9 (R9-1): the defenders named in the plays
- 56. The stay, stored (round 9, R9-8; R-1151, R-1162, R-546; `decisions.stays`): beside the record of decisions, read by no play
- 57. Giving ground: the main team goes home (round 10, item 6; R-1169; `facts3.giving_ground`): stored on the engine's own ground-back move, no label, read by nothing
- 58. Each fight's own state (round 10, item 7; `fightstate.py`): the fight state over each fight's own players, beside the whole team's, read by nothing
- 59. The flag set-off and second runners (round 11, item 1; R-1199, R-1210, R-1211): read from leaving his team for home; moves plays
- 60. A team in two groups (round 11, item 2; R-1093, R-1190; `Moments.two_groups`): the missed group told as a split play of its own
- 61. Who joins, who collapses, the defenders' record, and when a split left (round 11, item 2; R-441, R-1202, R-1193; `jobs.split_defenders`, `jobs.split_left`)
- 62. Doors and ways of runs, splits and collapses (round 11, item 3; R-1195, R-1196, R-1198; `ways.py`): stored, read by no play
- 63. NPCs balled by a Dervish (round 11, item 4; R-1200, R-1201; `execution.npc_balls`): stored, read by no play
- 64. Flag records (round 11, item 5; R-923, R-1085, R-1193): a flag dropped to answer a split, brought into a fight, what landed on a runner; stored
- 65. Damage prevented, hit by hit (round 12, item 6; R-1213, R-1215; `prevented.py`): stored, read by no play
- 66. Interrupts, shutdown, cleans and reses as events (round 12, item 6; R-1197; `parts.py`): stored, read by no play
- 67. Spikes and their catch, damage, healing landed, monk energy, who stands with whom (round 12, item 6; R-1197, R-1213; `parts2.py`): stored, read by no play
- 68. Lord damage and the kill on the plays that got them, and the facts of a Lord push (round 12, item 7; R-1185, R-1212; `lordfacts.py`): stored on the Lord push's rows
- 69. A flag in hand, a cap nobody answers, both flags up (round 12, item a; R-1207, R-1095; `flaghand.py`): stored, read by no play
- 70. The added splits' ways, and two facts on every told split (round 12, items b, c, m; `addedsplits.py`): stored, read by no play
- 71. The price fit's preparation (round 13, item 9; R-1049, R-1055; `common.FIT_BUILD`): on main, switched off
- 72. The flagger by the second (round 12, M1; `Moments.flagger_seconds`, `flagger_stretches`): stored; read by the numbers
- 73. The numbers' seconds and reasons, and the runner counted back (round 12, A, P, N2, N4, L13, L14, K3, M1, M2; R-1228, R-1230, R-1231, R-1240; `moments.py`)
- 74. When a comer to a split turned, and what he left (round 12, S2, M2; R-1199; `jobs.left_team`, `jobs.set_out`)
- 75. The runner who stays to hold the stand (round 12, N5; R-1233, R-1234; `Moments.stand_holds`, `moments.py`)
- 76. When a runner was back, and each player's fight by the step (round 12, F1; R-1231, R-1233, R-519; `moments.py`): stored, read by nothing
- 77. Spirits are no NPCs, the stored late double, a told run's door (round 12, F2; R-1236; `integrity.hall_npc`, `decisions.r1078`, `Moments.shape`)
- 78. A flag run while the other team is held in (round 12, R1; R-621, R-521; `jobs.flag_plays`); a base res is not a res where he fell (round 12, L4; `fell_rose`)
- 79. A flag run by a team held in its own base, and one begun as a hold ends (round 12, R2; R-621, R-521; `jobs.flag_plays`, `_left_base`); a flag's second leg, stored (job E; `secondleg.py`)
- 80. A runner's true seconds away, every wipe, and the fight as a record (round 12, item 6, job F; R-1213, R-1237, R-1241, R-496; `fightrecord.py`): stored, read by no play
- 81. The opening's errands: Druid's vine seed, read from the vine's crossings, and Meditation's top obelisk (round 12, jobs E and E2; R-928, R-931, R-970, R-971; `errands.py`): stored, read by no play
- 82. Five readings that let held results be stored: H57, T6b, H21-cost, the H6 cut, H34 (round 12, PLAN 8 item 15, job H; R-1183; `heldfacts.py`): stored, read by no play
- 83. The numbers by the fight (round 12, jobs N, B1 to B4; R-1234, R-519, R-350, R-483; `Moments._numbers_by_fight`, `common.NUMBERS_BY_FIGHT`): on main, moves plays
- 84. Leaving a fight by walking away, and the walk home that ends back with the team (round 12, jobs F2 to F5; R-464, R-1231; `Moments._followed`, `_after_caps`, `common.FIGHT_LEAVES`): on main, moves plays
- 85. A split back with its team, in the numbers only (round 12, jobs C5, A2; R-1094, R-519, R-1249; `Moments._split_merged`, `common.SPLIT_MERGED`): on main, moves numbers plays
- 86. Push or split, not clear: no verdict for either team (round 12, jobs C6, A4; R-1249, R-1251, R-1219; `jobs.unclear_span`, `jobs.not_clear`, `common.UNCLEAR_MARK`): on main, moves split plays

Moved word for word from CLAUDE.md on 2026-11-24 (Denning's approval, PR "slim CLAUDE.md") so that it is read when a task
needs it, not at the start of every session. CLAUDE.md keeps the rules every session needs.

## Working rules for the analysis engine (Denning, November 2026 review; RULINGS.md "2026-11 review")

### 1. One model family in tiers
- One model family in tiers (SPEC.md section 4): context, state, decision nodes, execution nodes, win model. Every
  fitted model answers one question and appears once. Don't add a second model for a question a node already answers;
  change the node.

### 2. Five kinds of input
- Every input is one of five kinds (context, state, decision, execution, concurrent response). Context and state are
  adjustment and never a fix. Concurrent response (what the enemy did during the window) is never an input; show it
  apart. Inputs are measured before the window or at a fixed early point in it.

### 3. Inputs capped by the data
- Inputs are capped by the data (one per 20 events); the cap and the pruning order are in SPEC.md section 5. Every
  decision and execution input carries the selection check ("marks the situation"); such inputs are never fixes.

### 4. No engine change between chunks
- Retired as written (chunks and the causal map's waiting list are gone; work goes in rounds, R-898): the section is
  in `docs/engine_notes/archive.md`. Its last sentence stands: a text-only change to a report section is not an engine
  change and must not invalidate prepared data (cache keys by layer).

### 5. Discovery
- Discovery offers Denning only decision and execution variables, and only after a candidate passes in two runs.
  State and build variables are never offered (they are already adjustment).
- The old Discovery is retired (R-894); the rest of this section is in `docs/engine_notes/archive.md`. It is built
  again on the families once new training batches are in, under the two rules above (REDESIGN.md, "What waits").

### 6. Macro and micro answers
- Answers are macro ("was it the right call": the decision tier) and micro ("what went wrong in carrying it out":
  the execution tier), kept apart, each with its evidence. Enemy response is described beside them.

### 7. Questions for Denning
- Questions for Denning come from the catalogue and cluster mechanisms (name this cluster, approve this candidate),
  not a list of Claude's ideas after each batch.

### 8. The engine on the new trim: energy, degen, flag returns (stage E, step 2)
- The engine on the new trim (stage E, step 2), on the branch. Built 2026-11-24: the reader (`extras.py`); flag returns
  (R-481); the Lord record (R-632 to R-635, described under "The Lord push and Lord damage"); degen as damage, the
  reading and the first figures that take it in (below). To build, in this order: the rest of the damage figures of
  R-649 (the death accounts, the nodes and the older layers), interrupt attempts (R-639), what each prot did and the
  death and spike-save recaps (R-636), who stripped which enchantment from our own replays (R-637), a hold told with
  what the holders went for (R-658); and energy, which he has settled (R-664 to R-689) and which is built beside these in the order of R-689 (below).
  Energy is one reading, `Match.energy()` (`energy.py`: read its top before using energy anywhere). gvg.report's
  estimate, the least and the most energy a player can have every two seconds, carried as `lo`, `hi` and `mid`; `ok`
  False and every figure blank where a match has none (18 counted matches, R-672). Whose: the backline monks
  (`kind` "monk"), the midline for energy (Ritualist, Mesmer, Elementalist, Necromancer, smite monk: "midline"),
  nobody else (R-665, R-670, R-675). The scale is what a player would have on his double high set now (R-668,
  R-686): shown + what the change of set would add. For everybody but an Elementalist that is the double high top
  less the maximum of the set held, the top 72 + 20 x morale / 100: death penalty and morale move a maximum by their
  share of the BASE 20 energy only (+2 at a full boost, -3 a death, -12 at 60%), the game's rule and what
  gvg.report's maximum does, so what a change of set adds never moves with morale. An Elementalist's maximum holds
  his Energy Storage and falls with Overcast, so his is read from the set he holds (the replay's weapon set of each
  sample, gvg.report's labels; `SET_HOLDS`: wand and focus 42, staff 40, single high 62, double high 72, anything
  else 30). Found in the review of 2026-11-24 and not to be undone: the top had been 72 x (1 + morale / 100), which
  read a monk on a boost 5 too high and one with death penalty 6 to 30 too low (43% of readings, against the team
  with deaths behind it), and an Elementalist's top had been his highest maximum in the match, which counted his
  Overcast as energy. A reading is the sample at or before its second, never the one after. `at(a, t)`, `group(ids, t)` (the average, the lowest player and how
  many, R-683), `out` (a monk under 20, a midline player under 15, R-681 and R-682: "yes" where even the most he can
  have is under it, "maybe" where only the least is). Those two lines are for the excuse only: at a decision no
  line is set and what followed is read across the range of energy there (R-669). `python3 energy.py cover` prints
  the checks of the record (2026-11-24, 546 matches, on the corrected scale: a team's monks lose 0.8 in 10 s under
  fire and regain 1.2 at rest; a death follows within 20 s 89% of the time where they average under 20 and 8% at 60
  or more; a monk is out for certain 0.5% of his time alive, a midline player 0.1%). Built (2): each fight's energy on every play, a record kept beside the plays
  (`energy.record`, `flag_cost[rid].energy`: no play reads it and none moves): at the second the decision arises
  (`energy.decision_second`: a flag play's `clock.anchor`, a base res 20 s before the res, else `t0`) and 60 s
  before, the backline monks and the midline of our side (a split play's own players, `who`; on every other play our
  main team, since a flag, boost or push play names its runners or pushers) and of theirs (enemy players `linked` to
  ours in the 4 s to it, else their main team, `their_from`), each as `group`, with `team` (every living backline
  monk of each team: what the answer to their split reads, the defenders being the call itself); the split ticks
  and base res spots carry the same. `cases.py energy <plays file>` (report `data/model/energy_cases.json`): for
  each decision of R-688 with a reader (their run, run again from our cap, their boost, down and up at the main
  fight, the answer to their split, our split, the danger zone base res, after a wipe) what followed each call by
  the fight's monk energy (average and lowest monk in thirds of that decision's own cases, R-669; how many monks
  apart), the minute before beside every row, and the danger zone read both ways (damage line and monk energy).
  Not read, at his word: pressing the fight or allowing a stand-off (no decision for now, R-691) and offensive or
  defensive play, which is execution (R-692). The danger zone says the monks' energy of the players in their base
  beside the 300 line, never in its place (R-690: `monk_energy` on `danger.calls`, in the sentence). Taken out at his word: our own monks at "our flag
  just in" (R-693), energy at their boost (R-694), and the send-or-not table of our split (R-695). A split already out staying to kill or falling back is
  `jobs.split_holds` (R-696; kept beside the plays as `flag_cost[rid].split_holds`, no play reads it): each stretch
  of a split's own plays that opens with defenders, a collapse or the whole team, the call 20 s on ("died there" where
  half or more died, else "fell back" where half or more of the living are off the enemy's ground by `_deep`, else
  "stayed"; the halves are Claude's), the position and what followed; `cases.py energy` reads it as decision 8 by the
  split's own monks (its energy is the play's own record). Energy is among what like spots are matched on (`cases._e_mean`, the average, R-683: it told a little more
  than the lowest monk at most decisions): their monks' energy in MORE for every flag play (the answer to their run and
  our flag just in, R-693), both teams' at the numbers and main fight like spots, our team's (`team`) in SPLIT_VARS,
  both teams' in DANGER_VARS; none at their boost (R-694); a match with no energy takes the scenario's middle. (2) is
  done. (3), the excuse, is built (2026-11-24; R-666 the second aspect, R-681, R-682, R-685, R-692), all of it in
  `energy.py` (read the section "the excuse" there before touching it). `denial(m)`: every time an enemy skill took
  energy from a player, with how much and how surely: Energy Surge and Energy Burn from their damage on the target
  over 7 and 9 (exact where a whole multiple, a lower bound where a prot cut it, nothing where no damage is seen: a
  player with no energy on the set he holds loses none); Mind Wrack 1 for every non-hex Mesmer skill its caster
  finishes on the hexed player; Power Leak, Shame and Guilt the skill's figure at the caster's Domination Magic and
  no more than the most the player can have (not sure); Malaise 1 every 3 s. `Energy.account(a, t0, t1)`: what he
  had, the listed cost of every cast he started (R-680: finished, interrupted or cancelled), what was taken, and what
  came back (the balance: regeneration, energy skills, a cost cut by a skill, and the error of the estimate; never
  call it regeneration). `excuse(M, plays)`, kept beside the plays as `flag_cost[rid].excuse` (no play reads it and
  none moves): at every death the backline monks in the dead player's fight a second before (`Moments.linked`), who
  was out and each one's account of the minute before; and for every play with the job to kill (`kill_job`: the test
  "more of theirs die"), met or not, the midline of the team in that fight, how long each was out, and his account.
  `energy.py <report id> excuse [m:ss]` says a match's in sentences (`say_death`, `say_no_kill`); the death accounts
  carry it as the answer "energy" (`forensics.death`); `execution.py` reads whom a team drains as two measures,
  `drain` and `drain_on_monks` (execution, R-692). `cases.py excuse <plays file>` (report
  `data/model/excuse_cases.json`): over 546 matches 7,432 deaths with a monk in the fight, every monk out at 1.1%
  and one or more at 5.0%; a monk out at a death spent 88 in the minute before and had 3.5 taken (4% had 20 or more
  taken, 76% under 5: a monk out is mostly a monk who spent it); about 440 energy a match is taken in all, 38% of
  it from backline monks; of 2,393 failures to kill, a midline player was out for half the stretch in 0.1%. An excuse says what was so, never why a player died, and is no fix. (4), monk
  casting efficiency, is built (2026-11-24, `casting.py`): section 43. With it energy is built in his order
  (R-689); who is a backline monk in all of it is `common.monk_kind` (R-698, section 42).
  Degen as damage (R-638, R-649, R-655, R-661) is one reading, `Match.degen()` (`degen.py`: read its top before
  touching a damage figure). The amounts are gvg.report's totals for the match (what each player took from each
  source, net of regen; what each player's degen did to each NPC and Lord); only the timing is ours: a total is laid
  evenly over the seconds the replay shows that condition or hex on that target, and for an NPC or a Lord over the
  stretches its caster, else his team, was hitting it. `rows[target]` is [(second, amount, source, kind)]; `taken`
  and `dealt` sum it; `account` says what became of every point (R-460), `python3 degen.py cover` over every stored
  match (run it after a fetch). Four things to hold to. A weapon's own upkeep (gvg.report's "Vampiric Weapon", 11%
  of all degen it records) is no damage and is left out. Degen gvg.report credits to nobody (its "Observed
  Burning", conditions drawn or passed on, its remainders: 12% of what players took) is in what a player or a team
  took and in no figure of what a player dealt. The Miasma of Isle of Meditation (577 thousand health in the stored
  matches) is ignored at his word: in the account, in no damage figure, never read from where a player stands
  (R-677, which confirms the two readings before it too). And degen never says who is where: who is in which fight, who is hitting a player or an
  NPC, a stand-off, a spike and who killed a player stay read from hits and casts (R-655). Against gvg.report's own
  recaps (the degen in the window before 285 deaths and saves) the timing agrees at a correlation of 0.6: good for a
  minute's damage, rough for the few seconds before a death, where the recap itself is the figure to read (R-636).
  What takes it in so far: the damage a player took (`jobs._dmg_on`, rows marked degen): a base res carries
  `taken_all` (hits and degen, the figure the danger spot is asked of at 300, R-676), `taken` (the hits in it),
  `taken_degen`, and `npc_dmg_all` beside `npc_dmg`; NPC damage by kind of bar (`npcpower.py`, its benchmark
  rebuilt: a ranger adds 10.5 a second on footmen against 4.4 on hits alone, and the damage to kill a knight is 657
  against 561); the execution measures (`execution.py`: damage on their players, the shares on their monks and on
  one player, damage on their NPCs, and `degen` itself in health; the damage against the roles' usual is still hits
  against a usual of hits, until `eventlayer.py` takes degen in); and `pressure.py`, whose degen intervals are
  gvg.report's amounts now (pip-seconds as landed), so the death accounts, the nodes and `lnrows` read them without
  a change (their benchmarks are of the old figure until the rebuild). Not yet: `forensics.py`, `events.py`, `nodes.py`,
  `eventlayer.py`, `fights.py`, `scoreboard.py`, `phases.py` and `episodes.py` wherever they sum damage from hits;
  the story and the reports. The aim of a Lord push counts hits, not amounts, and stays as it is; Lord damage is
  gvg.report's Lord record (R-632), and the degen on a Lord kept in `degen.py` is read by nothing.
  Flag returns as built: `Moments.flag_backs` reads every time a team's flag came back to its spawn from gvg.report's
  flag objects (an object on the spawn spot within `RETURN_CAP_S` of that team's capture is the capture, any other a
  return), and `flag_lives` is built on it: a pickup is the next flag only when the flag had gone back; any other
  pickup takes the same flag up from where it lay, however near the spawn (the inference from the next pickup read
  a return that never happened about one time in seven, and read real ones a median 6 s and up to 7 minutes late).
  A life that ends returned ends the second it went back, so the flag tally (R-408) no longer counts a returned flag
  as lying on the ground until the next pickup (Crew v cope 5:47 to 9:23: Crew read level, a flag down in truth).
  Who returned it is the living enemy player nearest where the object lay that second (`returned`; None where nobody
  stands within `RETURN_R`). A capture the observer recorded on no carry of the life (the capper took it up again
  unseen, or the capture was named on the player taking the next flag) ends the life captured (`cap_unseen`), and a
  flag put on the hall's other flag stand (the Obelisk flag stand, Isle of Meditation) goes back at once with nobody
  near (`other_stand`). Every run prints the count of each ending (`Moments.flag_ends`). With true lives one reading
  had to follow, `Moments.not_run_first` (R-505 on the carries before a put-down: a flag brought up with the team, put
  down and taken up again later is no run until that carry; 옷옷옷옷 v RACK 0:00 and 3:03, Classic, where the inferred
  return had made two lives of one flag): it is asked by `_flag_rows`, the opening, the other side's row, the moments
  and the runners. Change it against those rows and hold v Men 0:00 (Classic: a flag put down as the gates open was
  not brought anywhere), never by a count of seconds. Left: a flag lying on the field is told from its take-up, not
  from when its taker set off for it (옷옷옷옷 v RACK 6:15, Visible, now told at 6:27).
  `tools/golden/compare.py <before> <after> [--skip key,key]` compares the plays of two runs (what "compare the plays
  with the run before" means everywhere in this file). A full run needs the machine to itself: a second run beside
  it gets a worker killed for memory and the run then hangs without a word.
- **The holes in the flag record, mended in `Match._carries` (round 10, item 9; branch `r10-f`; fa58's part 6, R-460, R-707).**
  Checked first on the raw record of all 82 development games (every pickup, put-down and capture of every player against the
  carries): 2,069 pickups closed by the player's own put-down or capture and carried; 115 second pickups on a player still
  holding it; and the holes: 18 pickups no event of his ever closes (R9-4's 26, its "open carry"); 8 his own put-down closes after
  a team mate's pickup between, where the old joining kept only his second pickup (R9-4's 5 and its 9 "not traced": the same
  cause); 1 lost the same way to his death between; and 77 put-downs or captures with no open pickup of his (73 once a repeat by
  the same player inside a second is taken out; R9-4's 13 "missed pickup" stretches are among them). **The mend:** each
  player's pickups and closes are joined as the record has them; a pickup none of his events closes is closed by the next thing
  the replay shows: gvg.report's flag object lying where he stood (within `RETURN_R`; the observer lists one whenever a flag
  falls, so this is the put-down it did not record as an event), else the second he is seen dead, else his team mate's next
  event of the flag, else the match's end (`how` says which: "unseen put-down", "unseen death", "unseen hand-on", "in hand at
  the end"). A close with no pickup is a pickup the observer missed: it stays missing and is counted in `Match.flag_holes`
  (R-460). The flag objects are read at construction, so `load` and `from_branch` hand the replay's source to `Match()`; a match
  built from its record alone says in `flag_holes` that they were not read. **On the 82:** no carry of main is lost or moved, 31
  are added (19 unseen put-downs, 10 hand-ons, 2 in hand at the end), no role name changes on these 82 (over the pool two Mesmers' names swap in 7 matches: below); the flag runs with no carry at their
  stored pickup go from 17 to 2, and both are a hand-on at the stand with the capper's pickup missing (옷옷옷옷 v hdm 12:07, TFS
  v 옷옷옷옷 7:58). Plays: 169 changed (the seconds a flag was away and the flag's state in the plays' windows, read through
  `GameState.carries`), 9 new (four pushes on a flagger, each with its "flagger pushed" pair, on carries that were missing, and
  cope v Team's flag at 11:31), none gone; Classic rows 322 pass and 5 fail, as on main (all five owed). Checked by place: hold's
  Earth Ele in Men v hold 17:15 to 17:53 carries to within 359 of the stand while the Prot named as capper stands about 6,000
  away at home, so the new push on him is real; the capture is the observer's misnaming (a hole of another kind, not mended
  here). Named cases: ohno v Fun 25:50, the Water Ele's put-down, is a counted missed pickup; hold v OG 24:41 is no hole in the
  raw record (OG's 8 Monk picks up at 24:40.8 and puts down at 24:42.3, a carry on main too): P4b's "no pickup before it" is
  `flag_lives`' reading, not the carries'. **Not yet in the state by the second:** R9-4's measure (seconds in which
  `flagstate` names a carrier with no carry) goes from 1,826 s in 47 stretches to 1,308 s in 35, and 899 s of what is left come
  after one of the mended closes, because `Moments.flag_lives` builds its own carries from the raw events and keeps a carry open
  until the life ends (cope's Warrior 8:40 to 18:42); 227 s are missed pickups. `flag_lives` taking the same close is the
  next step (moments.py). Not checked: whether any of the 31 added carries is on a Shadow of Haste run (fa59:
  such a return is no hole and is not to be mended as one).
  **Over the pool (trial 49445126344, 1,008 matches):** 511 carries added in 270 matches (unseen put-down 327, hand-on 126, in hand at the
  end 36, death 22), none lost. **Role names do change, in 7 matches:** with two Mesmers and no running skill on either bar, `_role_names`
  calls "Mes/A" the one with more carries, so an added carry can swap the two names through the whole match. Each swap follows a pickup the
  record holds; it is a label (R-237), and no play is cut by it. Its known fault, a carry
  running on past a capture by his own team, is mended (next line).
- **Where such a carry ends (round 11, `Match._carries`, R-339):** a carry the record never closes also ends at his team's next capture at the
  latest (`objectives.flagstand_captures`, every capture by team): a team has one flag, and once it is capped he no longer holds it. `how` is
  "unseen capture" where he is at the stand, "unseen hand-on" where a team mate took it there. A pickup of his after a close the replay shows begins the
  next carry. Before, 100 of 516 such carries in 1,009 matches ran past their team's capture, 4,766 s in all. Tests: Book v hdm 0:08 ends 1:26
  (https://tolkano.com/match/1795208410997439); RV v DUM's Mes/A -0:34 ends 2:25 (https://tolkano.com/match/1794647235243035); hold v Men's
  Mesmer -0:12 to 7:31 stays (https://tolkano.com/match/1794343255461358).
- **Where any carry ends (round 11, `Moments.carry_end`, `carry_to`; the one reading, R-464):** the record's put-down or capture; else what the
  replay shows (`end_read`): the flag lying where he stood, his team's capture with him at the stand, his last one where he took the flag up again;
  else the latest second he can have had it (`end_not_known`, a limit and not a put-down, R-460): the first of his death, the flag's next pickup
  in the same life, the end of its life, the match's end. Asked by the split-defended reading (R-530, section 44), a run's end and the home
  carries. `flag_lives` leaves such a carry open, and five other readings still run it to the end of the flag's life.
- **`extras.py` (round 11):** a read of the replays branch that fails stops the run with git's exit code and its own message; it was one
  unnamed error.

### 9. Checking the reading after every change
- Check the reading after every change (R-453), on the branch: `moments.py all <file> --dev` (the development
  set, `data/model/dev_set.json`, about six minutes on two cores) then `tools/golden/review.py score <file> --key <main>/data/model/review_key.json`
  (the review key: every row Denning has marked, his words, and the checks read from them). Only a row he graded
  Classic is binding (R-494): a failing Classic row is fixed before anything else. Everything else is a report which
  Claude reads and tells him of only where it matters: the rows marked before 2026-11-15 (history, R-491), the Visible,
  Weak and No decision rows, the gate (`golden.py gate`) and the line-up (`lineup.py score`). Run every match
  (`moments.py all <file>`, about 10 minutes) only at a checkpoint: a benchmark rebuild, or counts a question needs. A
  full run applies the engine; it teaches it nothing.
- The usual way is on GitHub: the Development check (`gh workflow run dev-check.yml --ref <branch>`, about 12 minutes; the
  branch's and main's engines read the development set side by side, then `review.py score` with main's key and
  `compare.py`; `gh run view <run id>` for the summary). The engine runs on Python 3.14 with the libraries pinned in
  `.github/workflows/train-requirements.txt` (since 7 December 2026, Denning's yes; 3.13 before). `common.runtime()` (Python
  major.minor and the versions of numpy, pandas, scikit-learn, scipy and interpret-core) is hashed into every cache key and
  into `moments._engine_key`, so a change of Python or of those libraries rebuilds the cache once and a 3.13 entry is never
  read by 3.14; `cache.py info` shows it. Since `sync push` keeps only the current entries, runs on two Pythons must not
  alternate. Every multiprocessing pool is made by `common.pool` (fork on Linux, as 3.13 did; 3.14's Linux default is
  forkserver), except the two that ask for spawn (`moments.run_all`, `parallel.py`); `tools/golden/pressure_split.py`
  replaces `common.pool` to split the pressure report and stops if the report bypasses it. `GVG_SHOW_WARNINGS=1` shows the
  DeprecationWarning and FutureWarning lines that model.py, nodes.py, fightstate.py and learning.py otherwise hide (the
  switch's trial 47990368511 showed none). What the switch moved: Python 3.14's `sum()` keeps its compensated (exact)
  float addition through int items, where 3.12 and 3.13 dropped it, so sums over mixed int and float lists (Lord damage,
  NPC damage and healing, damage in a spike) differ in the last digits and a rounded number moves by one; the libraries
  moved nothing (dev check 47988928311). Plays moved in 4 of 1,010 matches, by one in a rounded figure; execution records
  in 5, execution measures in 21, and 42 spike entries in 14 matches, one spike kill becoming none (61d1642d). The digest
  was made again on 3.14 (trial 48128919043, "new readings"; the same as trial 48062274266 made).
  The plays file (3.3 GB of JSON) is never read whole on GitHub: whole, it took about 17 GB, the 16 GB runner's ceiling, and
  runners starved and lost contact (trials 47990368511, 48062274266, 48080881612, 48098110475) until each job added 16 GB of
  swap; the swap steps are gone since export-fix (8 December 2026), every job reading the file through its store. The
  reports, the gates, coverage.py and the pressure report read the plays file through a store
  (`tools/golden/plays_store.py`, since 8 December 2026; before, `lean_report.py` dropped three record parts as the file was
  parsed, 17.2 to 11.2 GiB a report). The store is one small index beside the plays file, `<plays file>.store` (19.5 MB for
  1,010 matches), holding no copy of the data: the byte span of each top-level value, of each match's record
  (`flag_cost[rid]`) and each of its parts, and of each moment record and each of its fields. A part is read by seeking to
  its span and parsing exactly those bytes, so it is the value a whole load gives, by construction. `plays_store.py write
  <plays file>` makes it in one pass (61 s for the 3.3 GB file; families.sh's `store` step, right after `moments.py all`); a
  `.gz` file is refused (gunzip first). The index records the file's size and digests of its first and last MiB and of the
  whole: a store that does not match its file stops the run (R-460), and `plays_store.py check <plays file>` checks the
  whole digest and that the store put back together equals a plain load, in the same order. `plays_store.load(path)` gives
  the usual `D`: `matches`, `plays`, `errors` read whole; `flag_cost` a mapping of light handles by match, each a mapping of
  that match's parts, a part read only when asked for; `records` a sequence of moment-record handles, each field read when
  asked for, and `plays_store.fields(records, names)` reads chosen fields of every moment record one record at a time (the
  price's four, cases.py `price_rows`). Handles are mappings, not dicts: `dict(h)` and `.items()` fetch every part, while
  `json.dumps`, `deepcopy` and pickling one stop with a TypeError, loud rather than wrong. Every part read is kept in one
  cache per process, sized by its span's bytes; past the budget (`GVG_STORE_BUDGET`, MB of JSON text, default 512, about
  2.5 GB in memory) the least recently used are dropped and read again when next asked for; `plays_store.clear()` empties
  it before a pool forks (the pressure report). The switches: no store beside the file, or `GVG_STORE=off`, is a plain
  `json.load` as before (chats, the development set, compare.py and old engines are untouched); `GVG_STORE=require` (set by every workflow job that reads the plays file) stops if the store is
  missing, so a lost artifact is never a silent whole load; `GVG_STORE_BUDGET=0 GVG_STORE_CHECK=1` reads every part again
  on every use, keeps every object handed out and compares each with its text at exit, stopping (exit 3) if a report
  changed one in place. The test: `tools/golden/store_test.py <plays file> <work dir>` (every report of families.sh and
  coverage.py against a `GVG_STORE=off` run, byte for byte, with the budget at nought and the check on; on the
  development set on Python 3.14, all 19 files byte-identical, 40 runs). Each load says on stderr which load it used. On
  the full file (trial 48154934632) every report peaked at 2.2 to 4.0 GB (11.2 before), the pressure parts and join at 2.2
  and 2.3 GB (8.5 and 8.6), most of them faster (execution 737 to 448 s); coverage.py byte-identical in 2 min. Who loads
  through it: cases.py (its six loads, through `_plays`), the three gates (`review.py score`, `truths.py`, `digest.py`;
  digest.py keeps each moment record as the text it is hashed by, so the records are never all held parsed),
  coverage.py, `review.py execution` and the exporter (through cases.py). `lean_report.py` (the reports' lean load) and
  `lean.py` (the gates') are retired (export-fix): a run on GitHub always has a store, families.sh writes one right after
  `moments.py all`, and chats read only the development set (380 MB), which loads whole. On the full file, trial
  48166805524 (export-fix): the gates 2.2 (key), 2.9 (truths) and 4.8 GB (digest; 8.5 each on lean.py), every report 2.3
  to 4.0 GB, coverage.py 4.2 GB, the store's writer 3.4 GB; the families job 4 min 19 s (6 min 14 s before); on the
  development set the gates' files byte-identical with the store (budget nought, the check on) and without.
  The tolerance (export-fix, the co-ordinator under R-899): any report may differ between two GitHub runs in the last float
  digits, about one part in 10^12, and is compared to within 1e-9; only the digest and every word and whole number must be
  identical. The noise follows the machine each report group lands on, not the report: in the store's trial 48154934632
  six differed from the run before (flag_cases, flag_ladder, numbers_cases, attempts, positions, opening_cases), in
  48166805524 those were identical again and account_cases, main_fight_cases, res_cases and split_cases differed (groups b
  and c, on Intel Xeon 6975P-C; at most 1.1e-12), with opening_cases. On one machine a run repeats byte for byte. The
  numpy pin (export-fix): on x64 runners OpenBLAS's kernel (`OPENBLAS_CORETYPE=Haswell`) and numpy's SIMD
  (`NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR"`) are held to the AVX2 path every runner has, and each job's
  Install step says its CPU and `numpy.show_runtime()`. In 48166805524 OpenBLAS held (Haswell everywhere) but numpy's pin,
  then `X86_V4` alone, left its AVX512_ICL and AVX512_SPR paths on (machines: AMD EPYC 9V45, 9V74 and 7763, Intel Xeon
  6975P-C). Round 6's trial (48212458658, 9 December) held the completed pin in every x64 job (numpy on X86_V3,
  AVX-512 off): 15 of the 18 report files byte-identical to 48166805524; 3 differ, all in group c (account_cases,
  opening_cases, res_cases; at most 4.7e-14). Group c ran pinned on an AMD EPYC 9V45 there and unpinned (Intel Xeon
  6975P-C, numpy's AVX-512 paths on) in 48166805524, so the trial could not tell the pin's own effect from a machine's:
  every group ran on 4 cores in both. Kept (the co-ordinator, R-899): the next trial judges it, by comparing group c's
  files with 48212458658's, group c pinned on two different machines; kept only if they then match exactly, otherwise
  dropped for good and the 1e-9 tolerance stays the rule.
- The rest of a full run (`tools/golden/trial_output.sh`, a trial's families job): the win chance (`cases.py winchance`, which
  the exporter needs) and main's Execution rows run side by side, each reading the plays file through its store (2.3 and
  2.2 GB, 84 and 17 s in 48166805524; one after the other before, 194 s with the cards). The Flag advice cards
  (`cases.py cards f1 --site`) are written only on demand: `TRIAL_OUTPUT_CARDS=1`, the Train batch's input `cards` (off by
  default; about 90 s; the exporter does not read them and the Game review page keeps the cards as last written; the 323
  review-key rows are scored every trial by the gates). Side by side the three would peak at most 3 x 4.0 = 12 GB by the
  reports' ceiling, about 7 GB as measured, on a 16 GB runner.
- The exporter's price (export-fix): `tools/report/export.py` prices by the win model's held-out series, the engine's
  default (R-981): `--series <file>`; `--prices stand-in` calls `cases.use_stand_in()` (before, its default said
  "stand-in" but never told cases.py, so a run with no series stopped). `export-reports.yml` takes the series where the
  Train batch keeps it: the branch `winmodel-series`, the file the batch's families artifact names in `series.txt` (a
  trial's, the one LATEST named then; a batch's, `winmodel_series_run<run id>.json.gz`), or its input `series`; none
  there stops the run (R-460); the win chance step reads the same price. With the stand-in forced, `example_build` stopped
  at cases.py 195 (`chance(beta, None)`): `exchange_cases` was the one caller of `priced` that let the stand-in price a
  position not read. Under the stand-in it now skips such a play as "flag lead not read", as every other family does; the
  win model prices it from its series and keeps it, so under the stand-in this family's case set lacks those plays. On the
  development set they are five, each 1 to 6 s before the match ends with one team wiped: its flag lies on the ground with
  no living player to walk to it, so its lead cannot be read (`moments._lead_values`), a legitimate blank, not a fault
  (15a20f7a 536 of 541 s, 3d0f3fc5 440 of 442, 427c825b 888 of 890, 617aa3df 1626 of 1627, eea5ba87 828 of 836).
- cases.py imports one file from the tooling folder: `tools/golden/plays_store.py`, by file path (`cases._store`,
  `importlib.util.spec_from_file_location`), so that tools/golden's `lineup.py` never shadows the engine's on `sys.path`. It
  is in no cache key: cases.py is a report module (`cache.REPORT_LAYER`) and plays_store.py lies outside
  `tools/replay_analysis/`, so a change to it rebuilds nothing. It changes how the plays file is read, never what is in
  it: a change to plays_store.py is tested by `store_test.py` (byte-identical reports), not by a Development check. The
  edit to cases.py moved `moments._engine_key` once (cases.py is in it), so a run stopped half way across the merge reads
  its matches again.
- A lane's own pass over many games (the Lane pass, `.github/workflows/lane-pass.yml`, 14 December 2026; his word: no run
  over many games on his PC). For engine output the Development check and the trial's files do not hold (a player's place
  each second, the main team, `jobs.pinned` at a wipe or a base res, over every counted game), the lane writes a short
  script under `tools/lane_scripts/<lane>/` (never `tools/replay_analysis/`, the cache key; contract in its README:
  `<script> <ids file> <out dir>`, one dict by game id, a failed game kept as `{"error": ...}`), pushes it on a branch and
  runs `gh workflow run lane-pass.yml --ref <branch> -f script=<path> -f games=counted` (or `read`, `dev`, `list` with
  `-f ids=`; `-f inputs=<paths in the branch>` or `-f inputs_run=<run id> -f inputs_artifact=<name>` for its input files;
  `-f engine=<ref>`, default main; `-f limit=` for a test). The games are chosen by the engine's `common` (counted.json at
  that ref), split over up to 20 machines, one worker a core; `gh run download <run id> -n lane-pass` gives `merged/` (each
  `.json` or `.pkl` joined across workers), `parts/`, `logs/` and `summary.md`. The run fails if a worker stops or a game of
  the set is missing (R-460). It reads only; the script is read from the branch, the engine from `engine`.
  A one-shard run once joined nothing and passed (lane N6, 14 December: download-artifact puts a single artifact flat, so
  the join found no shard); each shard now writes under `shard-<k>/` and the join finds it by name, and the run also fails
  if a planned shard, a worker or a game of the set is missing, or nothing is joined into `merged/` (R-460; tested with one
  shard, four shards, and a script that writes nothing).
- Running it locally (moved here from the handoff, R-920). `git fetch --depth 1 --no-filter origin
  +replays:refs/remotes/origin/replays`; `pip install -r .github/workflows/train-requirements.txt` (Python 3.14, the
  GitHub runs' setup; the PC's own Python is Denning's call, and its cache keys differ by `common.runtime()`). On 2 cores the development set and
  every report and gate take about 15 minutes (`FAMILIES_DEV=1 FAMILIES_NEW_DIGEST=1 tools/golden/families.sh run
  <work dir> <out dir> <main's review key>`; the reading alone: `moments.py all <file> --dev --jobs 2`).
  `PYTHONDONTWRITEBYTECODE=1`; never edit an engine file while a run is going: run from a second worktree, the
  "before" from a third at main. After a change: `tools/golden/review.py score <file> --key
  <main>/data/model/review_key.json`, then `tools/golden/compare.py <before> <after>` (`--skip
  lead,lead_change,flag_lead,lead_band,followed` shows what else moved).

### 10. The fresh start of 2026-11-15 and his grades
- A fresh start from 2026-11-15 (R-491 to R-497). The engine of that day is the starting point (`bundle-4` at fd2b30b, kept as
  the branch `baseline-2026-11-15`; its reading and figures in `data/model/baseline/`), and the engine does not have to fit the
  rows marked before. His grades on a fresh game say what each row is for: Classic, the engine must identify it and
  read it exactly as he does, and one such row is enough to build from; Visible, a rate to watch; Weak, the engine
  should trend towards not identifying it (it teaches the confidence to read low); No decision, it should stop being
  identified. For Visible, Weak and No decision a fault is built from only when it shows in two games or is plainly a
  bug (R-495). There is no pass mark (R-496): show him the marks after each game, and he says when the system is ready
  for bulk training. The engine checks itself (`jobs.selfcheck`: a player counted in two fights at once) and tells a
  situation with no clear decision as context, with no call (R-488).

### 11. Which part of a divided team is the main team
- **Both switches are on by default on main** (round 7's merge, 11 December 2026): the fights switch (`common.FIGHT_BUILD`) and the main-team switch
  (`common.MAIN_BUILD`); `GVG_FIGHT_BUILD=0 GVG_MAIN_BUILD=0` reads as before them. Tested by round 7's second trial, Train batch run 48820757728
  from `round-7` 2fb1547f (322 Classic pass, 0 fail; 15 truths hold; 0 errors in 1,010 games; its plays the first trial's, run 48808148065, play for
  play); the switch-off build differs from main's plays before the merge in `facts3.split_space` only (section 52).
- Which part of a divided team is its main team is read in one place, `Moments.main_team` on the branch. His guide of
  2026-11-17 is built there (`HOME_GUIDE`): a split is almost never in its own base, and a small group at home with
  its main team elsewhere is most likely a defence. It is a guide, not a ruling, and not to be applied strictly: it
  gives way to his marks, to an even divide (R-335) and to a held base (R-506), and it is never cited as a ruling.
- Item 14c (branch `r5-main-team`, 7 December), its build and hand checks: moved word for word to `docs/engine_notes/11-13-log.md`
  (R-1146); its readers as joined are the entry "The readers of the main team", below.

- **Which groups are which (round 6, item 2; R-335, R-1091 to R-1094; `Moments._team_groups`, `_named`, `named`, `group_names`; with the fights switch
  only, a stored fact, no play reads it; a first build, not ready, R-496).** Each team's groups are followed as the fights are: two of a team's
  living players are together when one is a monk (`_healers`) within CAST_R of the other, or when they stand within an aggro bubble (FIGHT_CLOSE;
  Claude's reading for players with no monk between them); two groups are one from the second the groups of the second hold most of each together,
  held JOIN_S (R-1094), and a part is its own group from the second they hold it apart, held JOIN_S. Names, every SPLIT_STEP: **main**, the group
  holding most of the main team of R-335 (`main_alive`); **split**, any other group most of whose players stand on the enemy's ground, and on its
  way off it until it is back with its team, dead or on its own ground (R-1093); its **answer**, the enemy players in its fight, and those who were
  and are in no fight since while it goes off their ground in front of them (R-1092); **in reach**, while it stands on their ground, the enemy
  players who are not its answer, are in no fight and stand on that ground (R-1093: its danger, not its answer; told without a distance, item 2b
  stores the walked seconds); **trade**, the other team has a split out too and the two are not fighting each other (R-1091); **answer** as a
  group's name, a group not the main team most of whose players are a split's answer, so too when it has followed it onto the enemy's ground
  (R-1092); **apart**, any other. The record `group_names` holds one row a stretch a group keeps its name.
  Tested against (Fable Analysis 28's list): Crew v hook fae27012, Crew's four a split from 4:48 (five with its Prot from 4:42), no answer and
  hook's five, then three, in reach to 5:16, the answer three (Ritualist, Monk 5, Prot) from 5:18 with Stand Mes and Warrior 1 in reach to 5:26,
  the answer two to four to 6:54, the two groups one at 7:10; Men v hold 10:40, a split of five with three its answer from 10:46 and the team one
  group at 11:08; Men v hold 19:38, the three at hold's door a split from 19:38; HC v cope 4:28, HC's three a split with three its answer, two
  from 5:04, one from 5:08, its Prot gone at 5:14. Not yet right: the main team's name moves between a team's groups wherever `main_team` does
  (hook 5:00 to 5:28 in situation 6; Men v hold 10:56; HC v Team 13:18); players with no monk near travel as groups of one (NwAy's four at NwAy v
  hook 0:04; HC's Hammer, Ranger and Prot at HC v Team 12:38), so a base trade reads as single players; a split is named only once it stands on
  the enemy's ground (hook's four at Crew v hook 07b6b99a are apart from 0:00 and a split from 0:38, his call 0:15). On the development set 2,990
  split stretches, 2,107 of them of one player and 1,264 under 12 s: the names are read each reading and not yet steadied.
  Steps 1 to 3 after Fable Analysis 28's read (5708bdf8). Players in casting range of none of their own monks are together within FIGHT_LINK,
  among such players only; a name changes only when it holds JOIN_S; a split is dated from its parting when it comes to stand on the enemy's
  ground in that life (Crew v hook 07b6b99a: hook's four a split from 0:00, his call 0:15). The main team's name is carried by a followed group
  (`_carry_main`): `main_team`'s judgement is read every SPLIT_STEP as before, on its own chain, and at a divide of the carrying group the part it
  names main at more readings of the whole stretch the two stay apart carries the name for that stretch (fed the followed groups instead, its
  tests of "together" and of the flags named a lone runner and then nobody). Split stretches 2,990 to 2,433 (of one player 2,107 to 1,712;
  under 12 s 1,264 to 698); main stretches 1,642 to 794 (under 12 s 650 to 93). **The carried main team is a stop:** it reads situation 6 (Crew's
  main team its front group all through; hook's one group from 5:00) and HC v Team 13:08 to 13:26, but it names the three of Men at hold's door
  the main team at Men v hold 19:38 (R-561 wants them the split) and part of the five at 10:40 (R-560 wants the three who come by the front), and
  through `main_team` it moves the plays: his Classic rows go from 314 passing to 303 (19 fail, twelve of them new, Men v hold 10:40 among
  them), and `jobs.selfcheck` reads 4. Hindsight over a whole stretch lets a part that is the main team later carry the name back to its parting.
  Still single players: NwAy's four at NwAy v hook 0:04 are never within FIGHT_LINK of one another as four (the Dervish is 1,900 to 6,000 from
  the others); HC's Hammer and Ranger are 3,300 apart until 12:48 at HC v Team. hold's Water Ele is 2,600 to 8,700 from hold's split of three
  from 10:02 to 11:30 at hold v RACK: by where he stands he is never on it.
  After Fable Analysis 28's fourth read (e17cb06e): **the plays read `main_team` as it was** (314 Classic pass, 8 fail, the same eight;
  `jobs.selfcheck` 0), and the carried main team is taken out. The names keep a main team of their own (`_names_main`): the followed group
  holding most of the players `main_team` names, moved only when the judgement has named another group for JOIN_S, dated from the second it
  began; no hindsight. With it: situation 6, Crew's main team its front group from 4:42 and hook's the pit five from 4:38, the front five from
  5:30; Men v hold 19:38, the three at hold's door the split from 19:38 (R-561); Men v hold 10:40, Men's main team the Ranger and the five in
  two groups, a split of three and a split of two, the answer three from 10:46 (R-560 wants the three who come by the front the main team: the
  judgement names the Ranger alone until 10:56); Men v HC 7:14 to 7:34, Men's Hammer A and Ranger named main and its five apart (not as his
  call has it). On the development set: main stretches 877 (97 under 12 s), split 2,541 (1,747 of one player, 736 under 12 s), answer 1,448,
  apart 4,069. The main team rebuilt on the followed groups, a split told from where it is going, and numbers in every fight a main team
  stands in (step 4, withdrawn: section 12; built again as step 7a, section 12's last entry) wait for one design.
  **The split record beside the names** (read only; `item2-d/split_record_beside_names.txt`): of the 960 split plays that name a defence, the
  names have the same players on the split in 765, no split there in 86 (47 times they call them the main team), more players in 63, fewer in
  46; the same answer in 510 of 874, fewer in 181, more in 152; the names' split starts more than 12 s earlier in 558 (the middle difference
  26 s: it is dated from the parting) and ends more than 12 s later in 435. At his 86 plays on marked Classic split rows: the same players in
  74, the same answer in 48 of 82.
- **The readers of the main team (round 5, item 14c, branch `r5-main-team`) are joined behind the fights switch** (`facts._by_main_team`): with it
  off, `facts.main_counts`, `facts.level_seconds`, `facts3.monk_move`, `facts3.home_moves` and `tested.res_facts` read the largest group as before,
  and every stored record equals main's (checked part by part on the development set); with it on they read `Moments.main_alive`.

- **The hold of the main team's name (the main-team rebuild, step 4 as it closed; `Moments.main_team` with `common.MAIN_BUILD`, `GVG_MAIN_BUILD=1`;
  on by default since round 7 (on main since its merge); Step 5 closed with the hold alone, section 13's last entry. He has answered on Apes v cope from 6:28 (R-1112) and hdm v Men 26:00
  (R-1113); the name's step N2, below, was built from those answers and accepted by Fable Analysis 37's read 1).** Off, the plays are those of the fights switch
  alone, byte for byte. On, the chain of nearness, the judgement's lines, their order and what they remember are untouched: only the name that is
  told changes. An answer is *a move* when it shares fewer than half of the larger of the two sets with the name as told (the test of count 0d).
  An answer that is no move is told as it is. A move is the new name, and it holds when answers that are no move from it run from that reading to
  JOIN_S on or more, a run of moves from it shorter than JOIN_S not counted (R-579, as `held` in `_followed`): the name then moves at that reading.
  It also moves when every answer for JOIN_S is a move from the told name though no one new name holds (A to B to C). Otherwise the told name stays,
  as its living players. An answer of nobody (R-392) is told as it is and is neutral in a wait. Every lasting move keeps the line that made it
  (`_mt_moves`; stored as `main_team_moves`, read by no play); the line that gave each reading's answer is kept with the switch off too (`_mt_why`).
  Development set at the switch: **322 Classic pass, 0 fail**, self-check 0; the name moves 620 times (972 with it off), 66 stretches under 12 s (279);
  68 plays gone and 74 new (split and numbers mostly), 1,091 changed (`rebuild-step4d.md`, with every gone and new play listed). Of eleven situations
  read against the replay (read 3): four gains (hdm v Men 20:40 to 25:08 one held-in-base play, not three; Dz v Team 2:56 a lone Hammer no main
  team; OG v cope 5:50; Men v HC 8:18), one small loss (NwAy v Men 10:34, a numbers play cut for ten seconds), three tellings neither better nor worse
  (Apes v cope 6:28 to 9:54, ohno v Book 14:34 to 18:08, ohno v One 24:40), three not called. A stricter hold ("a move at every reading for twelve
  seconds", read 1) failed one passing row, hold v Men 4:52 (f1-b870-14): Men's three at hold's front door, named for ten seconds, away two, back
  four, were dropped and told as a split (`rebuild-step4c.md`). The rule kept from it: a twelve-second clause is copied from how R-579 is already
  built, never worded afresh.
- **The name's step N2: his guide's "larger part away" does not take the name for a part round the back (round 7; Fable Analysis 36's read 4,
  section 1; R-1112, R-1113, R-506; `Moments.main_team`, the guide's second clause `g2`, with `common.MAIN_BUILD`, off; r6-rebuild 226f463d). ACCEPTED by
  Fable Analysis 37's read 1, from its moved plays read against positions; its tests carried, none mended.** With the switch off the line is as it
  was, byte for byte.
  - *What it is.* The guide of 17 November, read in two halves; its second half hands the name to a part away larger than everybody at home after
    JOIN_S. With the switch on it also asks `vote(aw) >= 0`, the part away is not round the back, as R-421's `big` on the line above already asks of
    its part (the clause copied, not worded). Why: with the switch off that half's answer lasted one reading and a split record, once made, never asks
    the name again; the hold of the name turned it into a name that stays, and handed it to five who went round the back while three stayed home
    (Apes v cope 6:46 to 8:30), to a split of four and then five (hdm v Men 26:24, 26:36), and to Book's split (ohno v Book 15:50 to 16:38). His
    answers on the first two (R-1112, R-1113) call those a split, as R-506, R-560 and R-502 did on the same shape.
  - *Named tests, all met.* Apes v cope ce7e957d from 6:20: "Apes's split by the back door: 5 players ... against 4 defending", 6:28 to 9:32, then
    "4 players ...; cope turns on it from 9:06 with 8", 9:10 to 10:10; "cope is held in its own base by Apes's main team" (9:04) and "cope pushes
    Apes's flagger with 4 players" (6:58) gone; Apes held in its base 6:04 to 7:28 (was to 7:00). hdm v Men 368cb5d2: one split 18:42 to 27:44,
    "Mesmer joins hdm's split by the back door at 26:10: 4 v 4 becomes 5 v 3"; "Men is held in its base by hdm's main team" at 26:24 gone, one new
    from 27:36 to 28:00; the split's pieces at 26:54, 27:14 and 27:44 no longer told. ohno v Book 9eb315c2: Book's split one play 14:34 to 18:08;
    "ohno pushes Book's flagger with its main team" (16:02 to 17:22) gone. Guards as at the tip, play for play: HC v Team 12:32 to 13:22, 옷옷옷옷 v
    RACK 9:52, hold v Men b870f84e 4:46 to 5:36 (no split of Men's three), Men v hold 572c2f95's split ending 11:08. It does not mend Men v hold
    10:40 (Fable Analysis 36's read 4, d): that is the `_numbers` item's named test.
  - *Measured* (development set, key at main 7a9f113b turned for the switch, 6 retired, 5 live): **322 Classic pass, 0 fail**, self-check 0, the
    score report line for line the tip's; switch off byte for byte (e9e958f5…). Against the tip's plays (`compare.py`): 7,047 and 7,039 plays; 31
    gone, 25 new, 188 changed; by play with names in one order, 40 gone, 30 new, 187 changed, in 10 games: Fable's nine (ohno v Book, hdm v Men,
    Apes v cope, hdm v HC, push v True, ohno v One, NwAy v Men 506102ee, Men v NwAy, Men v hold 572c2f95) and hdm v 옷옷옷옷 c71fdca0, whose 14 plays
    differ only in the stored records beside them (`after`, `followed`, `at_told`). His marked-correct Classic split rows beside the plays: as at
    the tip (64 the same). Known truth T3 turns from NOT CLEAR back to HOLDS: the main team 30% (33 pushes, 24 matches), one player 15% (96, 38),
    +16 points (90% range 0 to 32); the push that left is ohno v Book 16:02.
  - *Its moved plays read against positions* (Fable Analysis 37's read 1, section 1; `snap.py` for who stands with whom, `nm.py` for the name and
    the line that gave it). Right, and his shape where he answered: Apes v cope ce7e957d 6:20 (his b), 6:04 to 7:28 and Apes's call at 5:44 ("retreat
    to the pit"); hdm v Men 368cb5d2 12:08 and 26:00 (his a; the Mesmer's join told from when he sets off, 28 s before he is there); ohno v Book
    9eb315c2 14:30 (lost: ohno's Monk 4 joining the defence at 15:44, 16 s); hdm v HC 28447c4a 21:52 (five round the back, three at home); ohno v One
    c553716d 24:40 (one play, the tip cut it at 27:02); NwAy v Men 506102ee 9:34 (one play, the tip cut it in two at 10:34); Men v NwAy b5760ac4
    6:50 to 7:40 (NwAy held in its pit). Not called: Apes's call "push in" at Apes v cope 9:30 to 11:20 (the counts right; the name on Apes's
    Warrior alone from 10:08); hold's boost play at Men v hold 572c2f95 9:36 (hold's name on two, then three players). Wrong and not N2's: hdm v
    Men 27:36 to 28:00, 24 s, "Men is held in its own base or pit by hdm's main team" while hdm's last five die in Men's pit (the line "together:
    all but two of the living in one part"; the same play is in N1). False, and the older fault under N2: push v True 597fe160 9:10 to 9:58, five of
    push who stepped out of their back door after True's split and were back inside forty seconds are refused the name, which goes to two players,
    to the Ritualist alone at 9:34 and to three at 9:48; it tells a split of three where five went and one stayed, then "one player (Air Ele)
    against 5 defending; Mesmer, Fire Ele, 7 Monk collapse", where three of push stand at True's front door. Every play not called and the false
    one sit at seconds where a team is scattered and its main team's name is on one to three players: the `_numbers` item's ground, counted before
    any mend (R-465).
  - *Tests carried, none mended* (Fable Analysis 37's read 1, with section 13's list for Step 6e): push v True 597fe160 9:22 to 9:58 (no split of
    three, no lone Air Ele collapsed on); hdm v Men 368cb5d2 27:36 (Men is not held in its base by a team that is being wiped); Apes v cope
    ce7e957d 9:30, Apes's call; Men v hold 572c2f95 9:36, hold's boost play; ohno v Book 9eb315c2 15:44, the Monk 4's join.
- **A team's parts are not read from the told fights (two builds, withdrawn; in the branch's history at f4be9802 and 9d18a73b, out of the tip).**
  The design's steps 1 and 2 ("players of a team in the same fight are one part"; "errands come out first") were built twice as `Moments._parts`
  with `split_parts`: **295 pass, 27 fail**, then (parts outside a fight chained at FIGHT_LINK, a lone player counted with the part he returns to)
  **293 pass, 29 fail**. Why, from four traces (Fable Analysis 30's read 1): a told fight by his rule links player to player through the enemy too, and
  holds a split and the team it left while they are 2,000 to 3,000 apart (hold v RACK 2:16, his row f1-d492-5; Dz v Team 6:44, f1-15a2-17; HC v cope
  1:48 to 2:04); and at Men v hold 10:00 the players walking back from the base res, whom step 2 takes out or gives away, are his main team (R-560).
  Counted on the development set: in 14 of his 85 Classic split rows the split and its main team are in one told fight for half the play or more, and
  one told fight holds two of a team's chain groups for 12 s or more 99 times, in 47 of 82 matches (`rebuild-step4c.md`). R-1094 is not used inside
  the main team's reading; it is the merge of a split and its team (Step 5, `_over`). `run_starts` reads the split record, which reads the main team:
  nothing inside `main_team` may ask for a run.

### 12. A player counts in one fight only; numbers flickers
- **Both switches are on by default on main** (round 7's merge, 11 December 2026): the fights switch (`common.FIGHT_BUILD`) and the main-team switch
  (`common.MAIN_BUILD`); `GVG_FIGHT_BUILD=0 GVG_MAIN_BUILD=0` reads as before them. Tested by round 7's second trial, Train batch run 48820757728
  from `round-7` 2fb1547f (322 Classic pass, 0 fail; 15 truths hold; 0 errors in 1,010 games; its plays the first trial's, run 48808148065, play for
  play); the switch-off build differs from main's plays before the merge in `facts3.split_space` only (section 52).
- A player counts in one fight only (R-519): where the main fight and a split's fight stand within reach of one
  another, `Moments._numbers` gives each player both readings count to one of them (by whom he trades with, then whom
  he heals, then whom he stands with, then where he is moving), and `split_plays` asks through `fight_side`. Change it
  there, never in one reading alone; `M._side_log` says who was given to which fight and on what; the self-check
  (`jobs.selfcheck`) should stay near nothing. Who the question arises for (`Moments._split_candidates`) is read until it
  settles: the splits silent, then again with the sides given, twice at most, whoever they count then being a candidate
  too (TFS v DMG 22:10 to 23:10: the last player of a split whose others were given to the main fight was told as a lone
  split with eight defenders while the main fight counted them all). And a defence has a split to defend: a defender
  given to the split's fight where every enemy player on that split is given to the main fight is in the main fight
  too. Over every match the self-check went from 20 in 6 matches to 6 in 4, with rows moved in 17. A split a player or more down meets its job by losing nobody (R-517).
  A player away from his fight for less than JOIN_S has not left it (R-579, the mirror of R-350), read in `_numbers` (`M._stayed`:
  counted in the fight before and after, alive, carrying no flag, on no split's fight, the missed readings spanning JOIN_S or
  less) and only to close a difference: where the fight is level with those players counted, nobody is up. It never lengthens
  one: keeping them in the count joined rows through the flicker of Jade's portal (Men v Crew 24:34, Classic) and was taken out.
  The other half is R-583 (his "(a) No. It is level"; Men v Crew 20:10, Men v hook 2:20, Book v Crew 5:08), read in `_numbers`
  too (`level`, `M._level`): a stretch of JOIN_S or less every reading of which is level once the living players are counted who
  were counted in that fight within JOIN_S before it began or are within JOIN_S after it ends (no flag in hand, given to no
  split's fight) is a player coming or going, and a situation with no other moment in it is not told. It is read on the whole
  stretch and the whole situation and moves no other row: do not turn it into "no moment in its own right" (tried: it cut the
  lead-in or tail of twelve situations, Men v RACK 18:04, Visible and correct, among them). A kill is as before (R-552).
  And any numbers difference of JOIN_S or less that comes from players being elsewhere is not told (R-585, his answer;
  `jobs.numbers_plays`: the sources "split elsewhere" and "on the way"; a runner away is the flag decision's, R-431).

- **The fights by who is fighting whom (round 5, item 9, R-1084; round 6, item 1; `Moments._acts_raw`, `_followed`, `_groups_by_acts`).** Built beside
  the chain of nearness (`_groups_by_chain`) and read only with `common.FIGHT_BUILD` on (`GVG_FIGHT_BUILD=1`); it is off, and with it off the engine reads
  exactly as before (`compare.py` on the development set: 6,935 plays the same, none changed, gone or new). Nothing reads it downstream until he says the
  kind is ready (R-496); the switch goes on, if it does, at a round's trial. Rulings it stands on: R-350, R-464, R-488, R-579, R-1092, R-1093; his two rows
  (Men v RACK 15:20, Men v hold 10:40: "the way you read new is correct").
  - *The fights of one second* (`_acts_raw`): two players of the two teams are in one fight when one acts on the other within FIGHT_HOLD_S, within
    FIGHT_ACT then and now; a smaller core inside a larger one's reach joins it; a player acting on nobody stands in the fight of the nearest player within
    an aggro bubble (FIGHT_CLOSE); a heal joins a healer to the players he heals within FIGHT_LINK, and a backline monk to his nearest team mate in a
    fight within CAST_R. Nearness alone joins no two players of the two teams.
  - *The fights followed through time* (`_followed`; R-464, R-350, R-579 applied to the groups): a fight has a label; a player joins once and leaves once
    (out for JOIN_S, dated from the second he walked away); two fights merge, and one divides, when the raw fights hold them so for JOIN_S, breaks shorter
    than JOIN_S not counted (`held`); a group is the players of one label and nothing is chained after, so a player is in one fight or none (the self-check
    of R-488 reads 0 on the development set).
  - *Round 6, item 1, the mends (no new constant).* (i) A stand-off does not end a fight: an enemy player who holds the fight's label holds a player in
    it, within FIGHT_HOLD or acting on him within FIGHT_ACT, whether or not anybody is in a raw fight that second (batch 4's narrowing, "only while that
    enemy is himself in a raw fight", is taken out: it ended every fight that went quiet for 12 s, 66,512 player-seconds on the development set, of which
    58,316 are back). The far pair that narrowing was made for is answered by a second test, rule 1b: a part of a followed fight holding both teams, no
    player of it holding or held by a player of the rest for JOIN_S (`held`), is a fight of its own, though neither acts on the other (Book v Crew
    16:12: 6 v 6 at the stand 1,503 across and Crew's Dervish against Book's 8 Monk at Book's pit; Men v NwAy 12:44 to 13:32 the same). With it: a fight
    with one team left ends at once; a raw fight holds a player in his fight only when it holds an enemy player of that fight (two who walk to another
    fight together no longer hold each other in the one they left); and a player with no fight who stands within an aggro bubble of a player of a quiet
    fight (an enemy, or a team mate an enemy holds) joins it, as he would one that is not quiet. (iii) A group apart that hits nobody is one group of one
    team from `fights(t)`, the same players all through (situation 6, below): nothing was changed for it.
  - *Not built: mend (ii)'s second part* (a defender beyond FIGHT_HOLD has not left while an enemy of the fight is making for him, or he for them, by
    R-508's measure, TURN_CLOSE over TURN_S). Built as worded and taken out again: the measure has no reach, so every player moving the way of a player
    who left holds him. On the development set groups over 4,000 across went from 8,588 s to 37,328 s (the chain of nearness: 14,252), over 7,000 from
    168 s to 11,300 s; in situation 6 the field fight and the front-door fight were one 7 v 7 about 6,700 across from 4:38 to 5:16. Held only while
    unbroken since the two stood in reach, it changes two seconds of situation 6 and nothing else there. It needs a bound, which is a new constant or a
    new rule (R-465): with Fable Analysis 28.
  - *Tested against.* Situation 6 (Crew v hook fae27012, review key s3-6; R-1093, R-1094): the field fight 5 v 6 to 4:38, 5 v 5 to 4:46 (Crew's Prot
    stands with the four until then; the 7 Monk leaves at 4:38); from 4:48 to 6:54 Crew's four (Fire Ele, Air Ele, Ritualist, 8 Monk) are one group
    at every second, in no fight to 5:16 (hook's five have given ground beyond FIGHT_HOLD, 2,400 to 4,500 off, and are in no fight with them), then
    3 v 4 from 5:18 (hook's Ritualist, Monk 5, Prot), 2 v 4, 3 v 4 and 4 v 4 to 6:54; the two fights are one from 6:56. Open there: at 4:58 the raw
    fights chain hook's five at their pit into the front-door fight for one second (the Ritualist acts on Crew's Dervish, the other four stand within
    an aggro bubble of him), and a join is at once, so the front fight reads 7 v 2 about 4,600 to 5,100 across to 5:02 and three of them stay in it
    to 5:04 and 5:06: the build of round 5, not a mend of round 6. Fable Analysis 27's test
    seconds: Crew v hook 07b6b99a 7:41 to 7:56 two fights all through; hdm v Men 5:53 the Ranger against the 8 Monk at hdm's pit; hdm v Men 4:10 and
    4:15 two fights. On Isle of Jade and Nomad's Isle a group's straight width means nothing (the teleporters; `_reach`, R-575).
  - *Round 6, item 1, the three steps after the mends (Fable Analysis 28's reading of the hand-in; no new constant; all with the switch).*
    (Step 1 below, 4b, and the one-team reading were taken out in step 2 of the main-team rebuild: see the last entry of this section.)
    Step 1, one fight while the monks reach (`_acts_raw`, 4b; R-1093, R-1094): two raw fights are one when, for each team, a monk of that team in one
    stands within CAST_R of a player of his team in the other; a monk is a backline monk or a healing or protection Ritualist (`_healers`:
    `common.monk_kind`, `killrate.rit_kind` "heal"); a team with no monk alive in either joins nothing by it. `_followed` reads these fights, so rule 2's
    merge is dated by the same test. It keeps Men v RACK 15:10 (the chase its own fight: Men's Prot 1,449 from the nearest chaser, RACK's 7 Monk 2,943
    from his team), Men v hold 10:40 (three defending), the far pairs and situation 6. It does **not** join the knots it was meant for: there the
    monks do not reach (HC v cope 1:20, HC's Hammer 3,441 from his nearest monk, 1,970 at 1:30; Dz v Team 6:28, Dz's two smiters 3,256 from Dz's 8
    Monk; hold v RACK 1:58, hold's Fire Ele 2,758 from hold's Prot; HC v hdm 6:40 and 6:46, 1,589 and 2,110 for HC, 2,567 and 1,863 for hdm). By
    his rule a player who has dived that far past his monks is a fight of his own; whether that is how he reads a Hammer on a backline is the
    question put to him.
    Step 2, a join holds from the arrival only if he stays JOIN_S (`_followed`, `stays`; R-350, R-579, dated as merges and divisions are): a visit
    that ends sooner was never a join, unless it ends in his death or in the death of a player he was acting on (R-464). The quiet join asks the
    same. Situation 6 at 4:58 to 5:06: the front-door fight reads 4 v 2 (hook's Ritualist and Monk 5 walk to it and stay), and Warrior 1, Stand Mes
    and Prot are three at their pit in no fight.
    Step 3, a stretch from kills starts where kills become the reason (`_numbers`, `_short_why`; R-552, R-555, R-557): the reason the short side
    is short is read at every reading as the scenario of a numbers play reads it (the same code, moved into `_short_why`); where a difference from
    players away is running and kills become the reason, a new stretch starts there and is not joined to the one before. That second is a death
    (HC v hdm 6:40, Men v Crew 24:00), or the second the players away are back and only the dead are missing (Men v hold 15:22, 34 s after the
    death of 14:48): the reading of the brief's "at the death" is Claude's, for him to overrule. It adds 129 numbers plays on the development set.
  - *Round 6, item 2a (Fable Analysis 28's second read; no new constant; with the switch).* A join is dated from the raw second, and the raw
    second looks FIGHT_HOLD_S either side for an act: so hook's Ritualist and Monk 5 are dated into the front-door fight at 4:58 while still about
    4,300 from it (Crew v hook fae27012; the Ritualist's first act is 5:01). Rule 1 of `_followed` divides only parts the raw fights hold apart
    (`apart_raw`: most of each part in a raw fight, and not the same one): before, a part most of which was in no raw fight counted as apart, so
    at Dz v Team 4:34 seven of Dz were dated out of a fight when the one enemy they were all on, Team's Hammer, died while four enemies of the
    fight still stood (they were beyond FIGHT_HOLD of those four for four to six seconds). Whether a fight whose part has gone quiet has come
    apart is asked of where its players stand (1b). It makes fewer divisions everywhere: strict two fights in one group 664 to 976 s, groups over
    4,000 across 8,830 to 10,070, membership changes a match-minute 47.2 to 44.0, the median seconds the numbers hold 8 to 10; Book v Crew 16:12
    reads 7 v 7 at the stand, 3,700 across (Book's Monk 5 and Crew's Hammer, 2,163 apart and acting on nobody, are in it again), the pit 1 v 1
    kept. Step 3's change of reason must hold JOIN_S (R-350, R-488; `from_kills`): the stretch keeps the reason it starts with, as its scenario
    is told, and only the change to kills has to hold (built first with the start held too: a play worded "from kills" was then cut some seconds
    in, and three Classic rows read not clear). Numbers plays, switch on: 1,315 before step 3, 1,409 with it, 1,395 with the hold.
    The one-team reading of step 1 (`common.FIGHT_ONE_TEAM`, `GVG_FIGHT_ONE_TEAM=1`, off): two fights of a second are one when either team's
    monks reach across. A candidate to show him, no decision. It joins the dived team's knots (HC v cope 0:46 and 1:30 one fight, 7 v 8 at 1:30
    as he marked; hold v RACK 1:58), not HC v cope 1:20, and reads Men v RACK's chase its own fight from 15:12 (15:00 with both teams asked: at
    15:00 to 15:10 one team's monks still reach). Counts with it: two fights in one group 1,514 s, groups over 4,000 across 11,648, membership
    changes 41.9. His rows (322 Classic, main's key at 806e64f5): both teams asked 314 pass, 8 fail; one team 316 pass, 6 fail; off 322, 0.
  - *The count across the builds of round 6* (chain, the mends, steps 1 to 3): moved word for word to `docs/engine_notes/11-13-log.md` (R-1146).
  - *Numbers in every fight a main team stands in (round 6, item 2, step 4; R-351): built and withdrawn into the main team's design.* `_numbers`
    reads the fight holding half of team 1's main team and, only failing that, team 2's, as before. Reading the other fight too, where the two
    main teams stand in two different fights, by a second run of the same stretches added 32 numbers plays on the development set and broke no
    Classic row, but `jobs.selfcheck` read 3 (Book v Crew 18:32, Crew's Dervish and Book's 8 Monk; Men v HC 8:30, HC's Paragon): the second run
    did not ask which fight a player is given to (R-519), so a player was counted in two fights at once (R-488), which is a stop. Taken out
    (`_numbers_in` stays as the body of `_numbers`); with it out the self-check reads 0 again.
  - *A fight that ends by its teams drawing apart has ended* (step B, decided by Fable Analysis 28: no rule bridges the gap, R-464). After the
    steps 518 followed fights end so, 488 of them with their players in a fight with each other again later (the middle gap 41 s).
  - *His marked rows with the switch on* (`review.py score`, main's key at 806e64f5, where f1-45cf-32's check is written again and the withdrawn
    f1-5317-13 has left the Classic count: 322 rows; off: 322 pass, 0 fail). The mends 14 of 323 failing on the key before; step 1: 311 pass, 11
    fail; step 2: the same; step 3: **312 pass, 10 fail**, so it does not switch (R-494). Mended on the way: Men v hold 15:22 (f1-572c-48, step 1)
    and HC v hdm 6:46 (f1-af83-6, step 3). Left: two splits for item 2 (hold v RACK 10:04, HC v cope 4:28); knots the monks do not reach (HC v
    cope 1:30, Dz v Team 6:28, hold v RACK 0:16 with its 5 v 1 at 1:58, Men v RACK 16:50); starts and ends moved by seconds (Men v Crew 24:34 now
    from kills at 24:02, the death at 24:00; hold v Men 5:42 at 5:50; Dz v Team 4:04 ending 4:34); and hold v RACK 16:18, where no play starts
    (RACK's play is cut at 17:30). They are reported, not fixed (R-465).

  - **The fights of a second by his rule (the main-team rebuild, step 2; R-1110; `Moments._acts_raw`, `Moments.fights_now`; with the switch).**
    `_acts_raw` no longer reads a second from who has hit whom: every living player is linked to every living player of either team within casting
    range of him (CAST_R, by `_reach`), the links are followed player to player, a linked set holding both teams is a fight and a linked set of one
    team is a group in no fight. No act joins anybody, made or to come. Steps 1 to 4b above (the cores of acts, the aggro bubble, the heal, the
    monks' reach) and `GVG_FIGHT_ONE_TEAM` are taken out: his rule does their work. `_followed` is unchanged and reads these. What it was for:
    the reading by acts counted a player in a fight on an act up to FIGHT_HOLD_S ahead at up to FIGHT_ACT and chained his team mates in by a
    team mate's aggro bubble (Dz v Team 6:27: five of Dz in the stand fight 2,200 to 2,500 from anybody), and cut one fight in two where two
    knots of players hit different enemies (Dz v Team 6:17). Measured before it was built (hand-ins `rebuild-step0.md` to `rebuild-step2c.md` in
    the co-ordinator's notes folder): the bare second gives his three calls of 8 December to the player (HC v cope 1:20, the Hammer's fight
    apart, 1:17 to 1:27; Dz v Team 6:28, Team's six on Dz's Mesmer, Monk 2 and Monk 3 with the five in no fight; Men v RACK 15:10, 4 v 2 and
    3 v 5) and is over 4,000 across in 2,312 s of the development set (today's 9,946; the old chain 14,158).
    A new stored fact, **`fights_now`** (with the switch only, beside `group_names`; no play reads it): one row a stretch of seconds in which a
    fight of the second holds the same players, {"t0", "t1", "who": {team: [roles]}}. His calls of a moment are calls of this reading, and the
    faults of the following are traced against it.
    Checks (development set): switch off, the plays file is the same as r6-fights 83c34bf5's byte for byte; switch on, **319 Classic pass, 3
    fail** (f1-5168-31, f1-45cf-34, f1-d492-27; before: 314 and 8), no row that passed fails, `jobs.selfcheck` 0, `compare.py` against 83c34bf5
    switch on: 1,777 plays the same, 4,725 changed, 524 gone, 487 new.
    Tried in measurement and not built: leaving out only the acts to come (step 1: 311 pass, 11 fail; nearly every fight then begins 6 s later,
    at its first hit); a following rebuilt from R-350 and R-579 alone on the bare second (step 2c: 313 pass, 9 fail; it lets go 113,000 to
    160,000 player-seconds the following holds at 1,250 to 2,600); a hit landed at range as a link (fights 7,000 across again, 436 s against
    58). Known faults of `_followed` on this reading, traced and not mended (`rebuild-step2.md`): a fight kept alive on an enemy who has gone
    to another fight for under JOIN_S (Dz v Team 6:19 to 6:29); the players of a new fight of the second joining an old fight because one of
    them carries its label (situation 6, 5:19: one fight 6,000 across to 5:26); two followed fights within casting range of each other for
    12 s or more (62 episodes).

    Mend A (c9041439): the hold of rule 3 in `_followed` (`holds`, `acts_at`) reads acts made, up to the second, never acts to come; 319 and 3
    still, switch off unchanged. It does not free the five at Dz v Team 6:23 to 6:29 (Team's Warrior is out of their fight for eleven seconds,
    one short of leaving, and the fight lives on him): seven seconds, a fact of the second, read from `fights_now` and not mended (R-1111). The
    line from here (Fable Analysis 29's read 9): `_followed` is changed again only for a fault of 12 s or more that moves what a report tells.
    Measured and not built: a fight of the second most of whose players are in no fight as a new fight (mend B: 317 pass, 5 fail; where the
    free players are all of one team it leaves them in no fight, Dz v Team 6:18).
    `tools/golden/review.py` reads `fights_now` for a row's `fight_checks` (his calls of a second: f1-3d0f-9 at 1:20, f1-15a2-16 at 6:28; both
    hold); with the switch off they are not read and the score says so.

    Mend D (rule 3 of `_followed`): a player whom the fights of the second have in another followed fight, and who stays in that one for JOIN_S,
    has left his old fight from that second (R-488, a player is in one fight at a time; before, he left only by being out for JOIN_S). Dz v
    Team: Team's Warrior at the stand from 6:22, the fight on Team's 7 Monk ends at his death, the five of Dz in no fight from 6:23 to 6:29, and
    the numbers play reads Dz up 7 v 6 from kills from 6:30 (f1-15a2-16 passes). Development set, with the key as it will stand at the switch
    (main's at 9a5baaab): 321 Classic pass, 1 fail (f1-d492-27; before 320 and 2), no passing row fails, `jobs.selfcheck` 0, switch off unchanged;
    the episodes of two followed fights within casting range of each other for 12 s or more fall from 62 to 7. The line (Fable Analysis 29's
    read 11): the following is mended where it changes a told play (whether it is told, which side is up, its reason, its start by more than
    6 s). Measured and not built: a player out of his fight when the fights of the second hold a fight with most of its living players and he is
    not in it (mend C: 314 pass, 8 fail, six passing rows lost, the same rows the following from the bare reach lost in step 2c); the reason of
    a numbers difference read like for like on both teams' missing players (untells about a hundred numbers plays, and does not mend the row).

    **The fights switch is on by default on `r6-rebuild`** (9 December 2026; `common.FIGHT_BUILD`, `GVG_FIGHT_BUILD=0` reads as main does). With
    the key as it stands at the switch (main's at d339ec95, its `live_at` checks live and its `retires_at` checks retired): **322 Classic pass,
    0 fail**, `jobs.selfcheck` 0, his two calls of a second hold on `fights_now`; switch off the plays file is main's byte for byte. On main it is
    on by default since round 7's merge (11 December 2026, the key's `live_at` checks live and its `retires_at` checks retired). What the reading is now: the second by his rule (R-1110);
    `_followed` on it with mend A (the hold reads acts made, never acts to come) and mend D (a player who has joined another followed fight and
    stays there JOIN_S has left his old one). Measured and not built, each with its score at the time: acts to come left out of the reading by
    acts (step 1: 311 pass, 11 fail); a following from R-350 and R-579 alone on the bare second (the five principles: 313 and 9); a fight of the
    second most of whose players are in no fight as a new fight (mend B: 317 and 5); a player out when the fight goes on without him (mend C:
    314 and 8 at the switch; kept as a patch, to come back as moments for him to call). Known and listed, not gating: a single player beyond
    casting range of everybody in his fight for half a minute is still counted (hdm v One 11:02, Men v Crew 22:34, hold v RACK 13:52).
- **Step 7a: the second main-team fight read too, R-519 asked of it (the main-team rebuild; R-351, R-519, R-488, R-483; `Moments._numbers` with
  `common.MAIN_BUILD`, off; Fable Analysis 34's reads 1 and 2; hand-ins `rebuild-step7a.md`, `rebuild-step7b.md`). Nothing in it is ready (R-496)
  until he has marked its sixteen situations.** His ruling: "a numbers advantage is read in every fight on the map, not only where the main groups
  meet". `_numbers` reads one fight a reading: the told fight with players of both teams holding half or more of team 1's living main team, the
  largest, and only failing that team 2's. Counted on the development set (read 1): the two main teams stand in the same fight for 82% of the
  seconds, in two different fights for 4.7% (114 stretches of 12 s or longer, 40 games), and there the second was not read. With the switch,
  `_numbers` keeps the other main team's fight beside the first, chosen by the same line, and runs `_numbers_in` whole on it, R-519's reading
  included (round 6's build read it without and counted three players in two fights at once; withdrawn, above). A player stands in one fight of a
  second, so the two answers never meet and are joined: who is given to which fight (`_side`), the log, the players who have not left (R-579), the
  level stretches. A reading of the second fight is left out where half or more of its players are counted by the split's own silent reading at
  that second (`_cands`, on the split or defending it): that fight is the split's and is told there (his mark at RJT v RACK 11:08, "you called this
  fight and period a split already"; measured without this condition, hdm v Men 5:40 lost "collapse by Ritualist from the main fight" and three
  split plays became one of ten minutes). Each stretch of the second fight is marked `second`. With the switch off the loop stops at the first main
  team's fight and the reading is as before, byte for byte.
  - *Measured on Step 6b's commit (078ea4fd), the switch on:* **322 Classic pass, 0 fail**, self-check 0; no play gone; **31 numbers plays new, 16
    situations in 13 games** (`rebuild-step7a/sixteen.md`), the same sixteen as on 6a alone; 24 other plays change in the one key `moment` (each
    now hangs on the new numbers moment beside it; what reads `moment` is owed before the switch goes on). Five of the sixteen have a smaller side
    of three or more (Team v BcS 1:28, Book v One 10:08, Apes v cope 6:58, NwAy v Men 506102ee 4:32, Men v RACK 12:22); eleven are fights of one or
    two a side, "the main fight" only because the name sits on one or two players there (2,788 of 84,672 seconds read with five or more of that
    team alive): the name's to mend, no size limit is put on a fight to hide them (R-465). Book v Apes 22:24 is told from Book's side only: Apes is
    held in its base then and a team held in gets no numbers play, as in the first fight at that second.
  - *The two fights told apart on the play (`jobs.numbers_plays`, keys only, no word changed).* A numbers play of a second fight carries
    `fight: "second"`; a numbers play whose seconds overlap, by more than one reading, a numbers stretch of the other fight carries `other_fight`:
    that stretch's counts for the two teams at the play's first second, its place, its first and last second. In six of the sixteen situations
    the same team is told up in one fight and down in the other over the same seconds; in four the two fights add up to level teams (Men v RACK
    12:22 to 12:40, 4 v 3 and 3 v 4: a seven on seven at RACK's front door the told fights divide for eighteen seconds; Book v One 10:08; OG v cope
    11:40; Apes v cope 6:58). Whether those seconds are two fights or one is the fights' question; Men v RACK 12:22 is kept for his marking, and the
    count of such pairs is made before Step 8. Measured on 7a's plays: no play gone or new, 44 numbers plays changed, in `fight` (31) and `other_fight` (24) alone: the 22 plays of
    the six situations, and the two of Dz v Team 7:16 (Dz up 7 v 1), beside which a second fight of one against two at the stand runs ten seconds
    and is too short to be told. The one reader of a play's `moment` was `tools/golden/truths.py` (`_flag_answer`, flag plays only); it reads the
    play's own record now (section 21), so nothing reads `moment`.
  - *Two cautions for whoever reads `other_fight` (Fable Analysis 34's read 3, c).* (1) It can point at a stretch that is told as no play (Dz v
    Team 7:16: ten seconds, R-585); its `from` and `to` say how long that stretch lasted, and no play need carry `fight: "second"` beside it.
    (2) Its counts are those at this play's first second, not the other play's headline (Book v Apes 22:24: the first fight is told "5 v 2" and
    stands in the second's `other_fight` as "6v2"). A count that adds the two fights must not add these keys: it adds the two stretches' own
    counts second by second (`ns` of each).
  - *Not mended here:* Men v hold 10:40 (his answer: three defend; the branch reads two, then one). Traced to three things (read 1, section c): the
    twelve-second clause of R-519's reading is asked of the stretch since the question arose, not of the time the defender has been there; "one
    enemy walking up alone draws nobody off the defence" (in `_numbers_in` and in `blocks`, both written for his replaced mark of five); and hold's
    Mesmer, who trades with nobody and stands nearer the other door, whom no ruling places. Four candidate mends measured, none gives three. The
    check on f1-572c-37 stays open.

### 13. When a split ends and what kills it
- **A split by the front door may be told "push or split, not clear", whole or up to its turn** (R-1249, R-1251; section 86, on main 19 December): the split's record and its end, below, are unchanged; the seconds marked have no verdict.
- **In the numbers a split's players may be back before the split ends** (R-1094, R-1249; section 85, on main 19 December): the split's end below is unchanged. Ending the split itself by R-1094 was counted and not built, with its cases there.
- **Both switches are on by default on main** (round 7's merge, 11 December 2026): the fights switch (`common.FIGHT_BUILD`) and the main-team switch
  (`common.MAIN_BUILD`); `GVG_FIGHT_BUILD=0 GVG_MAIN_BUILD=0` reads as before them. Tested by round 7's second trial, Train batch run 48820757728
  from `round-7` 2fb1547f (322 Classic pass, 0 fail; 15 truths hold; 0 errors in 1,010 games; its plays the first trial's, run 48808148065, play for
  play); the switch-off build differs from main's plays before the merge in `facts3.split_space` only (section 52).
- When a split ends and what kills it (2026-11-20, `split_plays` on the branch). The rest of a split's team is read at
  the second, not from the record (R-439): a player who went home from it is of the rest when the main team comes to
  the split (R-487). A player left on the enemy's ground by the others of his split who neither hits NPCs nor trades
  damage while alone is not splitting on (R-381 asked of the moment); a lone player on his way in is read from the
  crossing as before. The seconds in which a split that had not been outnumbered is killed by players come from their
  main team's fight are a collapse however short (`killed_end`): who hit him in the 6 s before he died counts on him,
  unless he came by the base res (Team v BcS 18:11) or `fight_side` gives him to the main fight; a death after a turn
  belongs to that collapse alone. Tried the same day and taken out, not to be built again without his word: players
  read as the head of their main team's push when the team comes together round them within a minute (fails Men v
  hold 10:40, Classic); players who stay where their main team's push stood (Men v Apes 7:10 reads against it); a
  split ended when all the team but two stand in one group with it (340 rows moved on the development set for one
  fault, TFS v DMG 22:44, where the self-check still counts twelve).
- **A split record ends early at the nobody-left test, and the mend is not built (the main-team rebuild, Step 5; measured on the development set, 82
  games; R-1093, R-1094, R-560, R-511; hand-ins `rebuild-step0.md` 0e, `rebuild-step5a.md`, `rebuild-step5b.md`, Fable Analysis 31's reads 1 to 3).**
  Step 5 closed with the hold of the name alone (section 11): `_over`, `attempts` and `split_plays` are as they were, and 5a is taken with Step 6.
  - *What was found (count 0e, on the fights reading; again with the hold on).* A made record's telling never asks the name again: `split_plays`
    follows its players past the record's end. The record itself ends "main team joined" 151 times in 54 games (153 with the hold), and at 105 of
    them (79 with the hold: 60 with none of the split named, 19 with some) by one line of `_over`: when fewer than three of the living team are off
    the enemy's ground, everybody over there is read as the push ("nobody left to be a main team"). So a split at the back door stops being a split
    the second its main team steps up to the front door, against R-1093 ("4 at the backdoor and 3 at the front, that really is 2 different teams
    until they properly merge"). R-1094's merge measured directly (a monk, `_healers`, of either group within CAST_R by `_reach` of a player of the
    other, held JOIN_S as `held` in `_followed`) falls a middle of 23.5 s after the record's end, over 60 s after at 44 of the 126 that merge. OG v
    cope: OG's three at cope's back door and its four at the front, one split by R-1093 for the whole match, is four records cut wherever OG's
    Ranger is also over the line.
  - *How a record is made is sound and was not changed.* hold v Men 4:50 to 5:22: Men's three left at hold's front door are on a split for 14 s,
    under SPLIT_MIN_S, and no record is made; his numbers row there (f1-b870-14) stands on it. **It is a guard on every later change: no split
    record of Men's three.** 42% of records are made by players off the name for under 12 s (17 of the 42 records at his Classic split rows): that is
    how a real split begins (R-506, "from the second they leave"), not a fault, and no twelve-second clause is put on the making.
  - *5a, measured, not built* (`rebuild-step5a/step5a_measured.patch`, against 27dfb63b, with `GVG_MAIN_BUILD`): at the nobody-left test, where a
    named player is on the enemy's ground, a player there who is not named and whose running spell on the split is SPLIT_MIN_S or more (as
    `attempts` joins a spell, read at the reading before; `_over` reads a team's readings in order) stays on the split until the two groups merge
    (`_merged`: R-1094 as above; the un-named players on the enemy's ground and the named living players; once merged, so until the test has failed
    JOIN_S running). It keeps a split a record holds and makes none. **321 pass, 1 fail** at the switch: f1-3d0f-20, HC v cope 4:28 to 5:44. HC's
    Prot leaves the split at 5:08 and is named with his main team from 5:18 to 5:32; the name slips off him for six seconds at 5:34 and his spell,
    joined across SPLIT_GAP_S whatever he did meanwhile, put him back on the split he had left (the step told at 5:16, a second at 5:28).
  - *5a', measured, not built:* moved word for word to `docs/engine_notes/11-13-log.md` (R-1146); built as part of step 6b, below.
  - *Why it is not built though it passes (Fable Analysis 31's read 3, the gone and new plays of two games read against the replay).* The record 5a'
    makes is the right one; what fails is everything in `split_plays` that asks something of a whole record, written when records were short.
    OG v cope 2:24 to 3:30: OG's Hammer and 8 Monk leave the back door and stand, named, with their main team at the stand; the one long record
    lists five players over 24 minutes, "the rest of his team" (the players the record never lists) are then three, the test "he stands with three
    of the rest" no longer sees the Hammer with his main team, and the plays tell "two players (Ritualist, Hammer) against 6 defending" and **"cope
    turns on it from 2:58 with 8: full collapse", which did not happen**. NwAy v hook 3:04 (history row s1-20, his mark: wrong; his words beside
    the `chased` test, "the split is hook's, chased out"): the chase test asks of the whole record that it stayed in the field and took no NPC; the
    record now runs to 4:28, not 3:46, and **NwAy's four chasing hook's split out are told as a split again**. Five pairs of pushes on cope's
    flagger at OG v cope go untold because their player is listed on a record open at that second (`_split_on_carrier`). A scratch test of the
    cause (a record keeps each member's own spells and a play counts a player only inside one): with the hold alone 7 of 3,192 split plays differ,
    in one game; with 5a' the false collapse at OG v cope is gone. Evidence for Step 6, not a specification.
  - *Where 5a goes.* Into Step 6 (the answer to a split by R-1093, in `split_plays`), behind a by-the-second reading of a record's members: a
    record keeps each member's own spells and a play asks who is on it at this second (R-439); every test that asks something of a whole record
    (the chase; the push on a flagger, `_push_not_split` and `_split_on_carrier`; every other use of a record's `members`, `where`, `npcs`, `t_in`
    and `t1` in `jobs.py`) is asked of the stretch it is about; then 5a' as measured on top, with three named tests beside his rows: NwAy v hook
    3:04 (no split of NwAy's), OG v cope 2:58 (no collapse; one play to 22:56) and the five flagger pushes. The rule kept (WRONG-TURNS): before a
    change to a record is specified, every use of that record in the plays is read; 322 and 0 is the floor, and the gone and new plays are read
    before anything is built.
  - *Counted beside it, not mended (5b; `rebuild-step5a.md`, section 6).* The name leaves five or more whom the R-487 line named at the reading
    before, while they still stand in one chain, 6 times in 82 games (a death among them 3, one player's last door turned 2, a step off the enemy's
    ground 1; ohno v Book 16:16, Book's Mesmer walks past a front door inside ohno's base and the count of five "round the back" is four); "his
    guide of the base: the larger part away" is taken back at the next reading 7 times of 38, each time by the front-lane line. Both wait on his
    answer on Apes v cope from 6:28 (five out by the back, three held at home by four: the main team, or a split).
- **A split record read by each member's own spells (the main-team rebuild, step 6a; R-439; with `common.MAIN_BUILD`, on by default since round 7; Fable Analysis 32's reads 1
  and 2, Fable Analysis 33's read 1; hand-ins `rebuild-step6a.md`, `rebuild-step6b.md`, `rebuild-step6c.md`).** His sentence: "who is on a split is who
  is there at that moment, not everyone the split ever had". With the switch, `_attempt` keeps on the record each member's own spells (`spans`), each
  defender's and each went-home player's spells on the answer (`spells`), each went-home player's own first second at home (`went_back_at`) and when
  each NPC it took died (`npc_at`); nothing in how a record is made changes, and with the switch off the record and every play are as before, byte for
  byte. Read through `jobs._spans` (his spells; without them his first second to his last) and `jobs._on_rec` (inside one of them). What reads them:
  `split_plays`' `raw` (he is on it inside one of his spells, widened by SPLIT_GAP_S, and past his last one for as long as the following keeps him);
  `_K.died_main` (a death on a split, or defending one, is inside a spell); the second runner of a double run in `_flag_rows`; the split's stored
  `lord_damage`, and `own_split` on the bare spells (unchanged on every play of the development set; asked through the widened helper it turned 393
  plays from no to yes); and the stored facts `flagstate._splits`, `statemoments` (`cover`), `situation` (each spell an interval, an earlier spell's end
  filed "left"), `decisions` (`theirs`), `facts` (the stretches a split is out), `facts3` (members counted inside a spell) and `tested`
  (`split_in_base`). Development set at the switch, with the hold: **322 Classic pass, 0 fail**, self-check 0; against the hold's plays 4 gone and 4 new
  by `compare.py` (5 and 4 plays), 66 changed, in two games: push v True 11:46 (True's Hammer, off that split since 11:36 and at his own front door, no
  longer "joins True's split"; the fight he is in is told as push down 1 v 5) and hold v Dz 15:22 to 15:44 (a 22 s play of three against four on the
  half-way line goes, hold's 8 Monk between two spells; not called either way).
  - *Measured in the first 6a and withdrawn, not to be built again as worded there* (`rebuild-step6a.md`: 320 pass, 2 fail, self-check 1, 320 plays
    gone and 275 new). "The rest of his team by the second" dropped what the code's own comment states, that a player still to come to a split is
    coming with it (HC v cope 2:08, f1-3d0f-15; alone it moved 275 and 259 lines). The chase read by its own stretch from R-1092's words, without today's
    two conditions (in the field, no NPC taken), read Men's AoB Derv at hold's front door, killing three NPCs while the split he had answered was still
    at his own back door, as chasing for two and a half minutes (Men v hold 4:08, f1-572c-20; 62 chases in 82 games, 36 of them no chase by today's
    test). The rule kept: a list of changes is measured one item at a time before it is one build, and an item no named test needs is left out.
  - *Uses of a whole record still as they were, known and listed:* the NPCs and footmen a split is credited with (a member near, over his whole window);
    `moments.undefended`; the leave before a base res; the moment "split grows" (a member's first spell only); `situation`'s interval of a defender
    (the whole record); `was_defending` and `_push_not_split`; and, until step 6b below, `chased`, the went-home clause of a full collapse and `_split_on_carrier`.
- **Step 6b: a held split ends at the merge, with the chase, the push on a flagger and the went-home clause out (the main-team rebuild; with
  `common.MAIN_BUILD`, off). LAID IN, NOT YET ACCEPTED: the gone and new plays are not read against the replay (Fable Analysis 33's read 2, section d).**
  Fable Analysis 31's reads 1 to 3, Fable Analysis 33's reads 1 and 2; hand-ins `rebuild-step5b.md`, `rebuild-step6b.md`, `rebuild-step6c.md`,
  `rebuild-step6d.md`. Four things, one commit, all behind the one switch; with it off every play and record is as before, byte for byte.
  - *5a' (`Moments._over`, `_merged`; R-1093, R-1094, R-511, R-560).* Where a named player is on the enemy's ground, a player there who is not named and
    has been on the split SPLIT_MIN_S or more in his running spell (readings joined across SPLIT_GAP_S, as `attempts` joins them, not across his death)
    stays on it until the two groups properly merge: a monk of either within casting range (`_reach`, CAST_R) of a player of the other, held JOIN_S and
    dated from when it began, breaks shorter than JOIN_S not counted (R-579, as `held` in `_followed`). His running spell ends at any reading at which he
    is named (R-511: "a player who goes from a split back to his main team has left it"; the clause 5a lacked, HC v cope f1-3d0f-20). So a held split
    ends at the merge or when the name takes its players, whichever is first. It keeps a split; it makes none (the guard: no split record of Men's three
    at hold v Men 4:46 to 5:36). `_over` is read in order of time for it. Records 507 to 477 on the development set, none made, none lost; OG v cope's
    split at cope's back door is one record 0:16 to 24:16 where it was four.
  - *The chase (`split_plays`, `chase_to`; R-1092's second sentence).* Today's test of a chase (the whole record stood in the field and took no NPC; half
    its players of the enemy split's answer) stays and decides first. Where a record in the field fails it only because it took an NPC, its players
    were the answer (or gone home for) an enemy split out when they crossed, and no NPC was taken before that split's players were all dead, all named,
    or merged with their team (R-1094, as above), nobody is on the split until that second, and the record is read from there as any other: "if it then
    stays on their ground and hits their NPCs or their base, it is a split from that second". Named test: NwAy v hook 3:04 (history row s1-20), no split
    of NwAy's from 3:04 to 3:54, a split from 4:00. It also moves hold v Dz 1:28 to 3:48 (Dz's Dervish answering hold's lone Ritualist in the field: a
    split only from 3:58, when the Ritualist is dead and he goes on to hold's footmen); kept for his marking.
    **Taken out in round 8** (branch `r8-push-place`; Fable Analysis 40's read 1, section 3): on card 1 he chose hold v Dz 1:28 as Dz's split of one
    with hold's Ritualist defending (p5-1, met with it out). The older chase line above stays. Against the run before, the 82 games move exactly
    as r8-traces' `b3_moved.md` (7 plays back, 4 gone, 10 changed; hold v Dz and NwAy v hook only); 322 Classic pass; s1-20 (history, marked
    wrong) no longer holds. Read against positions, NwAy v hook 3:04 to 3:44 is hook's three walking home from NwAy's back door with NwAy's four
    behind them, at their own back footies only from 3:44 to 3:52: NwAy's split of four from 3:04 is a chase for its first forty seconds, so that
    row goes back to a Fable read.
  - *The push on a flagger (`_split_on_carrier`; R-430, R-439).* A push is a split's part-run only if, besides today's test (a record of that team open
    at that second lists the pushers), one of the pushers is on that record at that second (`_on_rec`). Brings back the six pushes 5a' hid (OG v cope
    2:44, 3:34, 4:30, 8:48, 10:00; NwAy v Men d6ef0b00 21:10) and tells ten that were hidden before any of this, each a lone player at the flag stand
    1,700 to 12,600 from the split he is listed on (`rebuild-step6c/pushes_6c.md`).
  - *The went-home clause is out (`split_plays`, `went_home`, read by `kind_of` and `full`).* "Five or more went home for it" told a full collapse by
    itself. Set against where the players stand (read 2), of the 17 plays it alone told, in 13 the defending team did not go home for the split (pushed
    home by the split's main team, or never home), in 2 it did, 2 not called; under 5a' it told one nobody made (Crew v hdm 6:36). With the switch it
    reads false: a full collapse is told by the turn (R-508) and by the numbers. **It is out on his pending answer on hold v RACK 7:00 to 7:46
    (f1-d492-19, marked Classic, correct, as "2 v 0, full collapse"): (a) confirms it, (b) brings the clause back as a named test.** The record keeps
    `went_back`, `went_back_ids`, `went_back_t` and `went_back_at` as they are; the stored facts and the moment's own call (`moments.py`, "full collapse"
    where five went back) are not touched. **BcS v hook 25a90723 6:34 is not a failing test of the turn** (corrected, Fable Analysis 35's read 3, e; this entry first said "the
    turn does not tell it"): hook's eight walk home from the stand for BcS's four at hook's back door and do not reach them, and the turn (R-508) is
    told there from 6:24 to 7:16 with the clause in and out alike, "BcS's split by the back door: one player (Air Ele); hook turns on it from 6:20
    with 8, and does not reach it", answer "met by a full collapse". What the clause's leaving changed is one line beside it, 6:34 to 6:50, "4 players
    against 0 defending": "met by a full collapse" before, "undefended" now. It stands beside the turn's play because a stretch with nobody defending
    is not taken into a turn. Two small faults are left, neither the turn's: the turn's play names one player where four are there from 6:40, and
    sixteen seconds are told twice. Nothing is built for it.
  - *What takes "whole team" from the clause, and what each does without it.* (1) `kind_of`, the kind of each phase, which cuts the told stretches: a
    phase the clause called "whole team" is "defended" now (or "nobody" with no defender) and joins a neighbouring defended stretch (BcS v hook 11:40:
    the stretch "3 v 2 defended" runs to 13:12, not 12:42; the play ends 13:16; its middle second moves, and there R-487's test of two even groups reads
    "BcS's push team at the front door (its defence team at home)" where it read "BcS's split"). (2) `absorb`: a turn takes into itself the "whole team"
    phases from JOIN_S before it is told; a phase that is "defended" now is told as its own short play before the turn (BcS v hook 0:52 to 1:14, QenK v
    Fun 0:24 to 0:50). (3) `full`, per told stretch: the attacker's answer "met by a full collapse" and the words "the whole team turns on it", the
    defender's call "full collapse", both jobs and their tests; it also bars "collapse" (`not full`). (4) Downstream of those, unchanged in code: the
    stored `split.stretches` kinds (`split_holds`, R-696, opens on "defended", "collapse" or "whole team" alike; `cases.py`), and the answers
    "collapsed on" and "met by a full collapse" read by `execution.py` (the escape, the collapse).
  - *Measured* (development set, key at main 19956c91 turned for the switch): **322 Classic pass, 0 fail**, self-check 0, 12 history rows not holding
    (the hold's twelve; s1-20 holds); switch off byte for byte. The clause out against 6b with it in: no play gone, 8 new (4 by `compare.py`'s key: the
    two short plays above with their other sides, and Men's main-team side of NwAy v Men 506102ee 16:14), 37 changed, in six games; nine plays lose
    "the whole team turns on it" (BcS v hook 6:34 and 9:58, Crew v hdm 6:36, NwAy v Men 506102ee 16:14 and 16:46, RACK v chic 8:22, push v True 1:20,
    3:32 and 10:06). All of step 6b against the hold with 6a: 6,331 plays the same, 530 changed, 124 gone and 133 new by key
    (`rebuild-step6d/gone_new_6b_hold.md`). His marked-correct Classic split rows beside the plays: 64 of 70 the same, 3 differ as before, and
    f1-d492-19 reads 2 v 0 with no collapse.
  - *Owed before it is accepted:* the gone and new plays against the hold read against positions (the ten longest of each, every play of OG v cope and
    NwAy v hook, the games nobody has read); NwAy v Men d6ef0b00 22:16 and hold v BcS 14:12; hold v Dz 15:22 (6a). Uses of a whole record still as they
    were: the NPCs and footmen credited to a split (`npc_ev`), `moments.undefended`, the leave before a base res, "split grows", `situation`'s defender
    interval, `was_defending`, `_push_not_split`.
- **Step 6e (`g2`): who is on a split is read against the rest of his team at that second (the main-team rebuild; R-439; `jobs.split_plays` with
  `common.MAIN_BUILD`, off; r6-rebuild 5fa66e27). ACCEPTED by Fable Analysis 37's read 1, from its moved plays in the 17 games not read before,
  against positions; its tests carried, none mended.** Fable Analysis 35's reads 1 and 2, Fable Analysis 36's read 3, Fable Analysis 37's read 1; hand-ins `rebuild-step6e.md`, `rebuild-step6f.md`. With the switch off every play and record is as before, byte for byte.
  - *What it is.* Under 5a' one record runs on where the hold had two, and a member of it can be between two of his own spells, standing with his main
    team. "The rest of his team" was read as those the record never lists (and, in the following past a record's end, those who have left it), so in a
    long record with most of the team as members no three of the rest could be found, and a member back with his main team was counted on the split with
    the enemy's main team as its defenders. Three edits, for who is on the split only: (1) in the loop that follows each player past his own end in the
    record, `rest` also holds a member who at that second is not past his last spell and is outside every spell of his (`inspan`, the spells widened by
    SPLIT_GAP_S: one still to come to it within that is coming with it, as before); (2) `mates_at(u, a)`, the team but for him and for those on the
    record at that second; (3) `raw`'s "not while he stands with three of the rest" (`M.with_rest`) asks `mates_at`. Not in it (read 1's `g1`, dropped
    on its measure): the same reading in `at_main` (an enemy at the main fight) and in `blocks` (a defender standing in the way).
  - *Named tests.* 옷옷옷옷 v Team c8e26dc9: no "three players against 6 defending" at 16:52 (the play before it runs 16:40 to 17:02, three against
    four); "two players (Air Ele, Fire Ele) against 2 defending (Ranger, 8 Monk)" from 17:00; the turn told at 18:04 is on "one player (Air Ele)" and
    ends 18:36 (it read "5 players" to 18:58); "one player (Air Ele) against 1 defending (8 Monk)" from 18:14, the Dervish's join at 18:48. HC v cope
    f1-3d0f-15 holds (the row that stopped the first 6a's "rest of his team by the second"). OG v cope 2:58 reads as before (one play 0:32 to 22:56).
  - *Men v hold 10:40 is not a test of it.* With g2 it reads four defending (Water Ele, Mesmer, Prot, 7 Monk) where it read two, then one, through
    R-519's twelve-second fold, tipped by one reading at the merge: g2 ends the split's silent reading one reading earlier (11:00 for Men's Mesmer and
    7 Monk, not 11:02), so the stretch R-519 is asked over loses its last reading and the fold between two runs each under twelve seconds goes the
    other way (Fable Analysis 36's read 3, a). It is a named test of the name's step, below.
  - *Not counted for or against it:* g2's moved plays at seconds where the main team's name is on one or two players (the games listed in
    `fa36-read-1/small_list.txt`; push v True 11:14 to 12:12 among them). They will move again with the name's step.
  - *Its moved plays in the 17 games read against positions* (Fable Analysis 37's read 1, section 2). Gains: Men v hold febccb6c 5:36 ("then 7 v 6
    from 5:54", was 6 v 3); ohno v Book 9eb315c2 20:44 (a false split and a four-second collapse gone, "Air Ele joins the defence at 20:52: 4 v 4", the
    join 4 s early); Crew v cope cd870ad3 17:16's numbers play; the first eight seconds of hold v RACK d492aa6c 9:34; the numbers play at BcS v hook
    9d84b1e6 20:40 (below). Small faults, 10 to 20 s: Crew v cope cd870ad3 17:22 to 17:42, a split of cope's three, the ones named its main team
    (20 s); hold v RACK d492aa6c 9:34 to 10:08, the three's play runs 14 s into a six on eight at RACK's back door and the next counts four where
    eight stand (his three rows there hold); xxx v Men b31ffe18 0:56, xxx's Monk 4 lost (10 s); Team v hook 90810e04 25:58 to 26:10, "Team up 4 v 2
    from a runner away" on a team that has just resed whole (12 s). No matter either way: hold v BcS 480337e8 13:26, QenK v Fun 7ff01864 9:40, HC v
    cope 3d0f3fc5 5:40. Held back: Men v hold 572c2f95 10:40 to 12:05 (the names on two or three players; the `_numbers` item's named test). Not
    g2's, the same with and without it: hold v BcS 480337e8 13:44 to 14:14 told "two players against 1 defending" while all eight of hold stand at
    BcS's front door, and BcS v hook 9d84b1e6's split play "5 players against 4 defending" running to 21:14, twenty seconds after those players are
    back at the stand.
  - *Measured* (development set, key at main 5b982f66 turned for the switch): **322 Classic pass, 0 fail**, self-check 0, the score report line for
    line the one before it; switch off byte for byte. Against the plays before it, names put in one order: 46 plays gone, 51 new, 234 changed, in 19
    games (20 more differ only in the order names are listed; `compare.py`'s own key: 38 gone, 41 new, 254 changed); 옷옷옷옷 v Team and push v True
    carry over half. His marked-correct Classic split rows beside the plays: 64 of 70 the same, as before; three rows of hold v RACK keep size and
    defenders and move 2 to 10 s (f1-d492-23, 24, 27).
  - *The name's step's named tests at Men v hold 572c2f95, 10:40 to 11:04, as they stand on this base* (Fable Analysis 36's read 3, d): the split's
    size (his line: five, with Men's AoB Derv; it reads four); the defenders (his answer: three, Water Ele, Prot, 7 Monk; it reads four; the open check
    on f1-572c-37 stays open); **no numbers play "2 v 1 at hold's back door" at 10:48** (with g2 one is told: "Men up on numbers in the main fight
    (2 v 1, hold's back door; then 8 v 5 from 11:08 ...), from kills", Men's Ranger and AoB Derv against hold's Earth Ele, nobody dead: the name on
    the lone Ranger showing through); the split's end at 11:08 kept (R-560, his confirmed end).
  - *Step 6b's cuts are accepted with g2 laid on them (Fable Analysis 35's read 3), and g2 with them (Fable Analysis 37's read 1). Carried as named
    tests, not mended: Fable Analysis 35's list, less the one withdrawn, and Fable Analysis 37's for g2.* **BcS v hook 25a90723 4:32** reads four
    against five (BcS's four in hook's pit with five of hook from 4:32 to 4:40; with g2 it reads 4 v 4 and the play "four collapse from the main
    fight" is gone: a loss of about ten seconds). **Crew v cope cd870ad3 17:22**: no split of cope's three. **Team v hook 90810e04 25:58**: no numbers
    play on a team just resed. **hold v RACK d492aa6c 9:42 to 9:58**: six of hold on eight of RACK at RACK's back door. **xxx v Men b31ffe18 0:56**:
    xxx's Monk 4 on the split. **The stale split plays** at hold v BcS 480337e8 13:44 and BcS v hook 9d84b1e6 20:56 (not g2's).
    **Closed: the numbers play at BcS v hook 9d84b1e6 20:40 is right** (Fable Analysis 37's read 1; with g2, "BcS down 3 v 4, the greater stand
    area; then 7 v 8 from 20:56", 20:40 to 21:08): nobody is dead on either side, three of BcS stand on four of hook at the stand to 20:48 and seven
    on eight there from 20:52, BcS's Mesmer away. The finding against it ("three of BcS dead throughout", Fable Analysis 35's read 3) was read from
    positions printed for the other game of the same name, BcS v hook 25a90723, not from 9d84b1e6, where the play is; builder 5's trace by the
    engine's record of who is alive (all sixteen alive 20:40 to 21:06) was right. The named test "no numbers play counts more of BcS than are alive"
    is withdrawn. What g2 changes there: before it the stretch is 3 v 4 from 20:40 to 20:52, twelve seconds, left untold as a brief difference
    (R-585); with it the reading counts 7 v 8 from 20:56 and the stretch runs 26 s and is told.
    **The door**: Team v BcS 2c764dac 6:38 and 옷옷옷옷 v Team c8e26dc9 20:34 read "back door" (a play keeps the door its record came in by, and
    under 5a' one record runs on; they read "front door" with the split at the back door and in the pit). **NwAy v hook 4:50** to 5:10: NwAy's Dervish
    is answering hook's split, not on one of his own. **NwAy v Men d6ef0b00 2:26** to 2:50: Men's Hammer is defending NwAy's split, not on one. **The
    lost collapse at xxx v ohno 29aad8d4 24:28** to 24:44: ohno's Prot, back with his main team since 22:24, comes as the fifth defender for 12 s; the
    hold told "Prot collapse from the main fight" (R-429) and 6b does not, "who came" being read against the defenders of the stretch before, which
    now runs from 18:08 and lists him.
- **Round 11 (R-1134): the main team's name ends no split.** Round 10's end "main team" (the split has become the main team) and the cut made
  where the name moved between two parts are taken out of `split_plays`; a split ends when its players leave it, die or are reached by the rest
  of their team, and the record of decisions closes on the same second. What the next line says of the name holding a player no longer stands,
  nor its test on hdm v Men. Tests: hdm v Men 16:22 runs to 24:58 again (https://tolkano.com/match/1792268622438647; 259 readings, the two
  groups never merged) and its 11:44; Crew v cope 17:42; QenK v Fun 9:54; push v True 24:12. A gate split's stored start is 0:04 to 0:08, the
  seconds its players leave.
- Round 10, item 3 (`split_plays`, and the record of decisions; R-560, R-487, R-363, R-392): a split ends when its players leave it. A split
  player followed past his record's end stops when he is merged with the rest of his team, or when the main team's name holds him and none of the
  rest (the split has become the main team): the record's own "main team joined" end, read once. The end and the told stretches are kept on
  `M._split_end`, and the split record of `decisions.py` closes on the same second, its `end` saying by what (left, joined, main team, next
  record, record end, match over); an attempt no split play is told for keeps its window and says why. The numbers along the way stop when all
  its players have left. Tests: hdm v Men 16:22 told to 18:08 (was 24:58), its record to 18:04. Over the pool 150 of 3,479 splits end earlier,
  none later, 37 by a minute or more. With a split's end moved, a carry that was a part-run on the defence (`_part_carries`, R-535) can be a
  run again (6 matches; ohno v Book 14:17).
- Round 10, item 5 (`split_plays`, the change rows; R-429, R-441, R-508, R-511, R-1124): who came to a split fight, and who turned first.
  - Each add's turn is read by place (distance to the split as it stood, read back 45 s to where he was walking away), and the earlier add is
    judged against the other side as it stood before either add. The judged split counts leavers still on it when the defender is first on the fight.
  - Not a joiner: a player back with the other side; one resed where he fell, however long before he died, the rise in the `SPLIT_GAP_S` before the
    change (hold v OG 7:50); one off the split's ground; one the engine's groups hold in another fight who never comes into a group with, or within
    `FIGHT_LINK` of, the fight's players in that part (NwAy v Men 3:30). One not named is out of the part, so no leave is told for him.
  - A split joiner by the split's own door is not held in another fight; one who reaches its door while a team mate stands there is of the split
    from the told second (f1-c19f-10, Men v NwAy 6:10). A defender told with a full collapse has no row of his own.
  - Change rows and the numbers along the way read one count, the membership.
  - Round 11 (section 61): who joins and who collapses is read on the whole defence, so NwAy v Men 11:48 is told as a join (R-1202), and a
    defender up from the base res is counted from when he is with the defenders (hdm v hook 10:10).

### 14. When a split starts
- When a split starts (R-562, `split_plays` on the branch): when its players are committed, and the enemy can know they
  are going for nothing else. A player who was not defending is read as before (from the crossing, or 4 s after he
  leaves when he goes straight across; from his own doors out of a held base). Players who had come to the defence of
  an enemy split before they joined the record (`was_defending`, from the answer of that split's record) are a defence
  turning into a split: while they are half or more of those on the enemy's ground nobody is on the split until one of
  its players has no way off to mid left ahead (`Hall.past_turnoff`: the walk to the stand along the rest of his way
  to the enemy's nearest door has no low point still to come; on a back path without one he is past it at once), and
  it then takes the door it comes to. It is told too from when enemy players have been on it for JOIN_S on the
  enemy's ground (`fought`: a split fight of its own, R-365; without it 4 v 4 fights on a back path were told nowhere; his word on it, R-563: leave it as built).
  He does not want this made more specific: change it against Men v hold 10:24 (No decision) and 10:40 (Classic), and
  bring him what it gets wrong rather than adding a test. A split ends, and the main team's push begins, when the rest
  come to the same fight by whichever door (R-560); players left at the enemy's door when the larger part forms
  elsewhere are a split (R-561): both are what was already built, and the first two readings "tried and taken out"
  above stay out.
- Round 10, item 2b (R-1174, R-496; Fable Analysis 69's ruling): a split record carries three seconds. `t0` is round 9's
  leaving of its first member (round 9's walk, at most 89 s back), and each member's `left` is his leaving read the same
  way: every reader that asks "was the split out yet", "who was home before it" or "did it set out in the opening" reads
  these, as in round 9. `start` is the split's start (the earliest leaving of the players on it at its told second, by the
  walk back with no limit: a) an earlier record or a defence apart, b) with his main team held JOIN_S, c) his res,
  d) at home unless the team is in two parts), each member's own under `start` and why the walk stopped under
  `left_by`. Only the play's `split.left` (and from it the split ticks, the case sentence "Leaves at" and decisions'
  tested-answer key) and decisions' split record read `start`; no play's time moves on it. `set_out` is the told rule's
  straight-across leaving (R-510), read over at most `SPLIT_GAP_S` before the crossing (0:00 for a gate split walked there unstopped), equal to
  round 9's on all 469 splits of the development set. Over the pool 2,245 of 3,479 splits' starts move, 767 earlier and 1,478 later. The readers are switched to
  `start` one by one after item 4 (the main team by the 7 Monk's part), when the start is ready.
- The arrival (round 10, item 1; `Moments._arrival`, the attempt's `arrival`, decisions' `arrival` and `split_arrival`): the presence of the
  split's players on the defender's doors, footmen, pit or base (R-440) that holds the told second, walked back through gaps under 20 s (R-363) to
  no earlier than the split's start (R-1174), or the first second after the told second; a player counts from his own joining (on it at the told
  second: his own start; a later joiner: his `from`), so a later joiner never moves the arrival. With it: the players there, the most in the
  next 30 s, the defenders on their own ground at it, 30 s and 60 s on and those of them in the split's fight by `fights`, and the seconds stood
  in all and the longest unbroken. "Never stood there" is a stored outcome (270 of 3,746 over the pool). Read by no play (R-496). Whether a
  split never 12 s on their ground (R-350) is a split is not decided.
- Round 11: Men v NwAy's split told at 13:00 is stored as starting 11:55 (https://tolkano.com/match/1788820552239359; its Fire Ele, the Air Ele
  at 12:38). The trace behind R-1209 has NwAy one group by about 12:10; the two-groups record has it in two from 9:13 to 13:53 (not settled). R-1174's figure is 10:43; R-1209 reads the stretch before as defending the back. The
  two are set out in DEFINITIONS, not settled.

### 15. How flags are told on the page
- How flags are told on the page (R-520, R-521): the opening is one row, `jobs.opening` (who went where from the
  gates, who brought the first flag up, who capped first and who capped over it), with each team's first-flag job
  under it and nothing else (R-565: a team that runs no first flag has no stay play at the opening); after it every run is told once, a run and the run that answers it in one row (`review.py flag_rows`,
  from `run_id`, `answer_id` and `said` on the flag plays). The flag plays themselves, their jobs and their tests
  are as before: change what a row says in `flag_rows`, and what a play is in `flag_plays`.

### 16. A push on a flagger
- A push on a flagger is one reading, `Moments.flag_pushes` on the branch: two flaggers on one another are one push,
  the one who lands more on the other the pusher, and the flagger pushed is never counted among the players pushing
  (`M._fpush_answers` keeps what was set aside). Who pushes is R-573, his four points, read there and nowhere else: a
  player who hits or casts on the flagger and is on him (inside an aggro bubble of him for PUSHFLAG_S, or having left
  his own main team for him, or from range landing more on him than on the rest of his team; the caster at range is
  the push only when nobody is nearer); a player who travels with those players (goes with the flagger inside the
  bubble trading with nobody else, or has left his main team and comes to the flagger with them); never a player of
  the main team who stands off him or trades with his helpers, nor a monk healing the pushers across from the main
  fight; and the whole main team when it moves onto him (a push begun on him on his own goes on while their main team
  stands on him on his own ground; a holder who stands in his team when the fight is walked onto him stays R-401's
  push onto the flag). A carrier whose flag has stood in hand at the stand for HOLD_S has arrived and is not pushed.
  Change it against HC v Team 1:30, 5:26 and 8:18, Men v RACK 1:08 and hold v RACK 12:42 (Classic), never by a new
  exception; a runner who has just capped is the flagger only from when he is on his way home (R-577). On Isle of
  Jade, Warrior's Isle, Weeping Stone, Meditation, Wurms and Solitude a team at the footmen is not in the base for the
  base res (R-574, R-578: `base_res` in `hall_features.json`, read by `Moments.caught`).
  Players walking through a portal are of the main fight on either side (R-575): `Moments._reach`, asked by `_near`
  and `linked`, takes the two ends of a teleporter that works both ways (the hall's `teleporters.two_way`: Jade,
  Nomad's) as one step apart; change who is in which fight there. A numbers stretch every second of which lies in a
  stand-off (R-405, `standoff_at`) is no numbers advantage and is not told (`jobs.numbers_plays`; Men v Crew 14:24). A split's door is read phase by phase in `split_plays` (only a phase
  whose players all start it in the field takes a new door), and a split out of a base its team is held in is told
  from when its player goes out past his doors (`out_at`). The first is R-528; the other two are from his marks.
  A split record whose players all came for a flagger already on his run and left when the flag had gone is the push
  on the flagger and no split (R-530): one test, `jobs._push_not_split`, asked by `push_plays` and by `split_plays`.
  Where a split is still told and it is not clear which of the two it is, section 86's mark takes its verdict away; no push is told in its place.
  Round 8, list A 1 and 2 (branch `r8-push-place`): the flag a push is on is the one in the flagger's hands when he
  carries, else the one he goes for (picked up at or after the push begins); a flagger who had just capped and turned
  back was matched to the flag he had capped, and the play ended before it began (Team v BcS 1:28, RACK v chic 9:36).
  Round 9, step H (branch `r9-jobs-mend`): for the push on a flagger, a player is "going back" only for a flag that lies at
  his own flag spawn (`Moments._flagger(..., pushed=True)`, R-577: on his way home for the flag); a runner who has just capped
  and next takes up a flag lying elsewhere is no flagger (Crew v hook 8:46). The flag lead and the away counts read the leg as
  before. Each push play holds its own push records (`pushes`: flagger, from, to), and `execution._push_spans` reads those,
  never a time window (HC v Men 20:06: one play on the 20:37 flag holds the Mes/A's push and the Stand Mes's).
  `jobs.plays` now stops the match on any play that ends before it starts (R-460). `_push_not_split` asks that the
  push is on him when he crosses (or begins within SPLIT_GAP_S after), whenever it began: the old window wanted it begun
  at most JOIN_S before the crossing, and card 20's Hammer (on him from 1:28, crossing 1:46) was told as a split of one.
  Development set: 14 plays moved, all named in the hand-in; 322 Classic pass; p5-20's two checks pass.
  Round 9, steps H2 and I (branch `r9-jobs-mend-h2`; Fable Analysis 52's read 1, section 2): in `jobs.flag_plays` the `new`
  branch takes no run of ours that ended (capped or lost) before theirs is told (`g["e"] > w0`, the strict test); the
  `earlier` branch keeps its `g["e"] > w0 + 5`. The nine opening flag plays that ended before they began (Dz v Men 1:30,
  Team v Crew 4:16, mddl v EDGE 0:41, Free v Book 0:22, Book v mddl 0:24, One v DUM 0:46, One v Chew 0:21, Team v BcS
  0:33, げえええ v OG 0:42) now tell our first flag in the opening row only, then a stay or our next run from their run's moment.
  Known gaps, for the flag decisions' design (round 9): the nine are counted from their run, not from our cap (R-546), so
  the wait is undercounted by 1 to 16 s; a flag made ready and capped within 5 s after their run is told still reads as a
  run in answer (NwAy v Men 4:27, the same shape as Dz v Men 1:25 one second the other side of the line); a runner who
  waits to be handed the flag is no flagger until he has it (xxx v ohno 14:28, put to him); "at his own flag spawn" is
  read as within 800 of it (push v True 14:30: his next flag lay in his pit, 900 off); a push play can be of no length
  (TFS v 옷옷옷옷 9:10 to 9:10).

### 17. A part-run
- A part-run is not a flag run (R-535, R-536): a player back at home for a split who carries his flag some of the
  way on his own ground, puts it down and goes back to his base (always: it is what tells it from a run or a hand-off;
  the player who hands it on and joins his main team has run it). One reading, `Moments._part_carries` on the branch (built by `run_starts`, asked through
  `part_run_at`): such a carry is not under way and has not travelled, so `flag_rows`, the runners of a call, the
  boost and the moments all leave it out, and `split_plays` tells it on the split he defends. It is read from the
  split's own candidates (`_split_candidates`), so it is silent while those are being taken. Six forms were built on
  2026-11-18 before this one held his eleven rulings and every Classic row: change it against the set p2 rows and the
  HC v cope and hold v Men rows of the key, never by a new exception.

### 18. A flag handed on; a flag left lying
- A flag handed on is the same run (R-580), one reading, `Moments.handed_on` on the branch (asked by `run_starts` for the
  chain of a flag's carries and by `_held_carries`): put down and taken up by a team mate within HANDOFF_GAP_S, or, however
  long it takes, while the team mate who takes it stands by it (FIGHT_CLOSE from where it lies, every second from the
  put-down to the take-up). Any other flag taken up again is a run from where it is taken up, as before. Change it against
  Men v Crew 4:53 and 12:26 (one run, the Ranger handing it to the AoB Derv), Men v NwAy 8:19 (Classic: the Hammer who walks
  31 s to a flag left at his door runs it) and Men v hold 6:18 and hold v RACK 16:43 (Classic: the carrier who takes his own
  flag up again runs it from there), never by a count of seconds; three wider forms failed those rows on 2026-11-22 (a player
  coming straight for it, the carrier himself, a taker never away for JOIN_S).
  A player sent for a flag left on the field is a flag decision (R-581). A later flag left lying was already told from where
  it is taken up. A first flag is left when it has lain longer than FLAG_LEFT_S, two minutes (R-586, his length), read in
  `jobs._flag_rows` (`left`, `left_at` on the row) and, for a flag held before the gates that nobody carried for as long,
  in `run_starts` (`left_spawn`): the opening says what was brought up and put down, or that no flag was brought up, and
  the take-up is a run of its own, said as "sent for the flag left lying since ...", with no "The opening." before it
  (HC v hdm 5:56, 옷옷옷옷 v cope 4:55, 옷옷옷옷 v hdm 3:15). It is read from where the flag was first left that long, though it
  was put down again later for less (cope v Team: left 0:11 to 2:58, capped 3:16), and whether it is capped in the end or
  not. A first flag put down for less and then capped stays the opening's run (옷옷옷옷 v RACK 0:21, Classic; Men v Crew 0:22
  to 1:23, his "Men holds for 1:47ish before deciding to cap"), and the opening names every player who carried it in the
  match, in the order they first carried it (R-587: "brought up by Mes/A, handed to 8 Monk"; who held it before the gates
  or put it down as they opened is not one). Do not test where the flag lay or who stood by it (the taker by it, and any
  team mate by it, each fail a row he has marked). Not built: a flag whose first pickup is not at its spawn in the replay
  has no run record at all (Book v OG 7:16 and 10:56). A first flag neither capped nor returned is said as "put down at
  ..." in the opening's row, and the two first flags are "neither before the other" only when both set off by OPEN_BY_S
  (`gates` in `flag_plays`). Seen and left: a first flag put down for less than two minutes and never capped is still
  told from where it is taken up, under "The opening." and named for the player who took it up (One v Crew 6:37; read as
  one opening run it stood "under way" for five minutes in cope v Team and took the other team's runs as its answers:
  tried and taken out); and where a player goes back for the next flag before the player sent for a left flag has taken
  it up, the double run names its two runners the wrong way round (cope v Team 2:43).

### 19. A flag held at home
- A flag held at home is no flag run (R-576), one reading, `Moments._held_carries` on the branch (built by `run_starts`
  beside the part-carries, asked through `held_at`): a carry in which the flag does not leave its own ground (nor by a
  hand-off within HANDOFF_GAP_S) while his team, all but one at most, is on that ground with him and MAIN_BIG or more
  of the enemy are in his base. Such a carry is not under way and has not travelled, sends no runner (`_runners`,
  `_runner_runs`) and is no flag on its way at a boost. Change it against cope v hold 14:09, Men v hold 7:46 and 8:12
  and Men v Crew 18:21 (no run), and HC v cope 2:53, Men v Crew 5:05 and 19:31 (Classic: runs), never by a new
  exception.

### 20. When the match is over
- The match is over at `Moments.over`: the second the losing team is recorded dying all at once, some 12 s before the
  replay stops. Those deaths are taken out of the deaths the reading counts, and no play starts from that second on.
- **A fault found at the close (2026-11-28, night; found in the review of the match report's files) and fixed at
  his word (2026-11-29; `bundle-4` ab67d1e; a reading change).** Until then the second was read as five or more of one team dead within 2 s in the last 20 s of the replay. An end at
  which four or fewer of the losing team are still alive is missed (so is one whose replay runs on more than 20 s),
  and those deaths are read as deaths of the game: 687 of the 10,179 deaths in the match report's files, in 291 of
  562 matches (chic v DMG 13:22: four of chic "die with no spike on them" as DMG kills the Lord). The root (R-465):
  the replay holds the result itself (`objectives.match_results`, a decoded packet) in 561 of the 562 matches, and
  checked on the raw record (R-707) every player still alive is recorded dying at that very tenth of a second (1,928
  deaths, one a tenth later), while the deaths in the 3 s before it are single ones with a recap of who killed them.
  The fix reads `over` as the second the result falls in; the old rule stays for a replay with no result (one
  counted match). On the development set (82 matches): 471 of 6,937 plays move (the deaths counted after and beside
  a play in a match's last three minutes), 4 plays go (two splits told in the last seconds, from both sides), 108 of
  1,619 deaths go, and 2 real deaths a second before the result come back that the old rule cut with the rest; 323
  Classic rows pass as before. It needs a full run: the digest, the cards, the execution rows and the report's files
  made again, then a second trial.

### 21. The known truths
- The known truths (R-533), on the branch: `tools/golden/truths.py <plays file from moments.py all>` at every checkpoint
  (a run over every match; the development set is too small for most). A short list of things any player knows (an
  undefended split takes more NPCs than a defended one; answering a run with a run is better in flags than staying),
  each a comparison of two groups of plays with a 90% range over whole matches: HOLDS, FAILS (the run exits 1), NOT
  CLEAR, TOO FEW. A truth that does not hold is looked into the same session and what was found is written in `NOTES`
  there; it is a reason to look, never proof. The truths are tests only and feed nothing in the engine. Only his
  truths and those he has approved can fail a run; Claude's proposals are reported apart. Compare calls on the fixed
  90 and 180 s record (`after` on a moment), never on a play's own end: a stay row ends at their cap, a run row at ours.
- **T7 reads the flag play's own fixed record, its start and its change from one reading of the lead, the opening's flag plays left out**
  (r6-rebuild 92f9c7b8, `tools/golden/truths.py` only; Fable Analysis 34's read 3, Fable Analysis 36's reads 1 and 2; hand-ins `rebuild-step7c.md`,
  `t7-fix.md`). `_flag_answer` once read each flag play's figures through `moment`, the moment of its team nearest the play's start, of any kind: a
  numbers or split moment added beside a flag play moved the truth's row (found when Step 7a's new numbers moment took BcS v hook 9d84b1e6 6:34).
  It reads the play's own record, counted from the play's `clock.anchor` (their runner's set-off, or our cap where the decision is ours from it):
  the start is `state.flag_lead` and the change `after["90"]["lead"][1] - state.flag_lead`, both from the state's reading of the lead, which holds
  the cap of its own second (his check on Men v RACK 0:51). `after.90.lead_change` is not read: it counts from before that cap, so in 103 plays
  (86 of them ours from our own cap, `from_cap`) it counted our own cap, made before the decision, as a gain of it. The opening's flag plays are
  left out (`p.get("opening")`: R-500 and R-541, the flag plays before the first cap, the same 43 `cases.py` leaves out by the same key; 36 told
  from 0:00 to 0:07, seven later, up to 6:37, where nobody had capped). A play without `after.90.lead` stops the run (R-460); a blank start or a
  blank `lead[1]` is not read. On the development set, switch off and on alike: 503 plays read before, 460 after (43 opening plays leave, none
  enter; no start moves). T7 HOLDS: +0.46 (90% range 0.32 to 0.58), a single run in answer -0.04 (232 plays in 55 matches) against a stay -0.50
  (228 in 66); +0.36 before (one reading alone +0.46, the opening out alone +0.39). The thin cell is "a stay, behind", 19 rows. **Known, not
  mended, outside T7:** a play's `state` reads the lead with the cap of its own second and `consequence` without it, so where the anchor is a cap's
  second the cap is in the start and again in the 90 s change: 165 of 245 flag plays ours from our own cap, every other kind 0 to 5%. In the "Our
  flag just in" scenarios every arm carries it but the double run's, which is anchored before our cap (Fable Analysis 36's read 2, b: a fault of
  the flag family's clock, for a round's list; reading `consequence`'s first lead as `_state` does would be the wrong mend).

### 22. The similar cases and the flag family (cards, ladder, advice test)
- The similar cases (R-538), on the branch: `cases.py test <plays file from moments.py all>` at a checkpoint (about two
  minutes; a report module, in no cache key; the report is kept in `data/model/flag_cases.json`). Three parts: the price
  of a result (a small model of a position fitted on every moment, mirrored, held out by `cache.fold_of`: strength gap,
  flag lead, death penalty, morale boost, pit NPCs, Lord health; a stand-in for the win model until stage E; footmen are
  not priced, their price runs backwards, and each run prints that check), the nearest cases (the same scenario, then
  the variables of R-538 in standard units, equal weight, and for the answer to their run also the res clock, each main
  team's place, their runner, each team's snares, how long their flag should take and whether the flag can beat the
  boost, R-539, R-540 and R-544: a build comes in as properties, never as a label; K chosen by the data; the floor of 30
  plays and 15 matches), and the held-out advice test (the boost read with and without the flag only held at home). The
  answer to their run is read at fixed seconds, 15 and 30 s after their runner set off, and judged 60, 90 and 180 s on
  (R-543, R-544), never to the end of their run, which takes in every run of theirs that came to nothing (R-542); his
  given is printed as a check (its half on flags is T12). Dropped at his word, not to be brought back without it:
  measured weights, the short list of six variables, the 45 s read (kept in the ladder only, R-545), the 120 s window.
  One clock (R-546): reads, windows (`after`) and position (`state`) of a flag play are counted from `clock.anchor`,
  their runner's set-off; the play's own `t0` stays the second the page tells the run (R-461). Where our runner was
  already out when theirs set off (`clock.from_cap`) the decision is another one, run again or not, counted from our
  cap, with scenarios of its own: never fold it back into the answer to a run. A runner sets off when he goes for
  good (R-548; `run_starts`, `for_good`: he came back when he had left, an aggro bubble or more nearer home, and gave
  up more than half that ground; a short step toward home and back is no leaving: test any change against HC v Team
  11:18, Classic, and hold v RACK 10:52). Whoever set off first is sending, by however little (`first` in
  `flag_plays`; the two first flags are the opening's): a pair of runs is told once, and a play or card whose answer
  is before its run stops the run (R-460). A flag play also carries what a card says beside the run: their runner
  waited back at his spawn from the gates (`clock.their_waited_back`, `their_pick`; the run record itself is left as
  graded), our first flag capped over theirs (`clock.cap_over`), and our own flag already up the field
  (`our_flag_up`, `Moments.flag_up`, read from the flag's life, carried or lying; the play stays what he graded). `Moments._state` reads the stand with
  the cap of its own second (caps are kept to the tenth of a second; `st.stand_owner` on a whole second misses one
  recorded within it, and the other readers of it are not yet changed: for the clean-up, R-398).
  The timing ladder (R-545): `cases.py ladder <plays file>` at every checkpoint, before the advice is read (a report,
  kept in `data/model/flag_ladder.json`; it can fail no run). It checks the readings themselves: is a runner sent
  sooner better off in flags, in the engine's tally and, apart, in the replay's own caps and boosts (the tally counts
  a flag on its way, so it rises with a runner by its own making); are the windows on the one clock; is the stand
  read right; is the tally flag advantage (whose boost lands next). Its raw record is `track` on every flag play. What
  followed an answer is put to him as section 8 of `cases.py test`, "as it fell" (by how soon our runner set off, and
  for no runner by whether their flag got in, with the chance of winning each row started from): the form he reads;
  never the test's counts alone, and never a mean over "no runner" without that split (2026-11-19: +1.1 was -4.4
  where their flag got in and +7.0 where it did not, teams already at 76%). The nearest cases are set level with the
  case read (`Scenario.level`; the chance of winning is matched on), and each scenario prints `level_check`: the two
  answers in the 60 s before the decision (`before` on the flag plays). Not level there means the answer marks the
  situation (SPEC 5, rule 4): say so and give no advice from it. The flag family goes through his four stages
  (2026-11-19): the readings (the ladder), the general table (section 8), the other factors (section 9, `factors`:
  what holding off is worth by what a team can see, where to look and never advice), and the sentence for one moment
  (`cases.py cards <plays file> [f1 | <report id>]`: the spot, the answer, what followed, what similar spots got; a
  verdict only where like cases stand round the case). Each later family takes the same stages. Settle the
  technical choices yourself; bring him GvG questions only. He marks the sentences on the site, Model > Game review,
  the view "Flag advice" (`assets/js/pages/review.js`; rows `data/model/flag_cards.json` on main, written by
  `cases.py cards <plays file> f1 --site <main>/data/model/flag_cards.json`; a card's id is its play's id): for each
  card whether what happened is told correctly, whether the reading makes sense to him, and what he would have done.
  His marks are in `data/model/flag_card_marks.json` (only what he marked, with the text he saw): read them the same
  session, set them out for him, and never write the cards again over a game he has marked without saying so. When
  they are written again, `--site` keeps each card's id (`play` is its play now), never touches his marks file, and
  marks a card `changed` only where it says something else than the card he marked (what happened told differently,
  or another reading at the first look; figures that only moved with the fit do not count): the page asks for those
  again with his earlier marks beside them (kept under `was`), and lists marked cards no longer written (`gone`).
  Tell him how many wait. His own call is send (at once), wait (look for a kill first, then send; R-549), hold,
  nodiff, unknown. The cards he corrected are set c1 of the review key, each with a check on the play it is written
  from (a dotted name such as `clock.cap_over` reads inside a play). The report also says what the
  advice was (section 5: the spots where it says hold off or send, with moments to look at; show him this whenever
  a test result is put to him, never the counts alone), what a team that holds off goes on to do (6), and the run in
  answer by who was sent and their snares (7: as it fell, where to look, never who to send). Every flag and boost play
  carries `state` and `after`, the position and the fixed 90 and 180 s record at the second the decision arises: judge
  calls from those, never from a play's own end. `cases.py case <plays file> <report id> <m:ss>` prints one decision
  with its nearest cases and their replay links. A verdict is a reading, not advice, until the held-out test shows a
  gain for its scenario: say so whenever one is shown to him.
- **A runner gone before his team's flag is in (2026-11-28, built on `bundle-4` 04310c3; R-854, his word on R-472, R-485 and R-547: "My earlier
  rulings are correct so proceed with those").** Found: `cases.py cards <full run> f1 --site` stopped (R-460) on hold v RACK at 2:16 (d492aa6c),
  a play asking hold "run again, or not?" from its cap with its Earth Ele "set off" 5 s before it; on the 564, 41 of 1,107 such plays had the
  runner off before the cap (the longest 33 s). Three roots, each put right where it lay, with no new threshold:
  **(1) One player's own cap** (`moments.run_starts`): hold's Earth Ele put his first flag down at 0:33 and capped it at 2:16, a capture the
  observer recorded on no carry; his walk to the stand to cap was read as setting off for the next flag. A set-off is now never before a
  capture of the runner's own, read from the flag's life (`flag_lives` closes that carry at the capture; `self.carry` does not hold it): a capper
  who goes back himself is a single run (R-472).
  **(2) A second player gone back by the cap** (`jobs._flag_rows`): the pair was a double run only where the flag's own record said so, and that
  record asks where the next runner stood at the capture (nearer his spawn than the stand, R-340), so a player who turned for home a few
  seconds before the cap was no second runner. Now a team mate of the capper who walked back for the next flag (`set_off`: more than 1,500 to
  his spawn, going for good, his team not held in its base, not home from a split) by the cap is the second runner, whatever the form says; a
  player already at home who takes the next flag is told by the form as before (`DOUBLE_NEXT_S`). `first_leg` names the two runners in the
  words; `from_start` marks a pair that is a double run from its start.
  **(3) The play's own second** (`jobs.flag_plays`, the branch "once ours is in, with theirs still on its way"): where our next runner had
  turned for home before our cap, (a) a double run from its start is one run told when it starts, its second runner no new decision, and the
  play from our cap is as it was without him as its answer (HC v cope 0:30, Classic: "HC stays"; the first try told him again and failed that
  row); (b) gone after their runner set off, the play is told from the second he went back (`clock.before_cap` holds the cap that follows; its
  position, windows and reads are on that second, and the card says the stand's holder then and the cap about to land, R-547); (c) gone before
  their runner set off, he was sent first too, their run answers both flags, and we decide nothing until that next flag is in (MBP v Team
  1:07: the play is no longer told). A from-cap play whose runner is off before its own second now stops the run (R-460), as an answer does.
  **Runs**: the development set against the run before: 323 Classic rows pass; only flag plays move (67 gone, 69 new, 85 changed of 6,935; every
  flag play gains `clock.before_cap`), with the two opening plays of hold v RACK (the next flag's set-off) and each moment's `alloc` (it names
  plays); our double runs 57 to 133 of 1,028 flag plays, their double runs 168 to 235, stays 364 to 314, 60 plays told before the cap. Two
  history rows no longer hold (RJT v RACK 1:41 and 2:23, both marked wrong). The full run (564, no errors, 25 minutes): 33,106 plays (33,089),
  5,269 flag plays, 1,190 told from our cap or before it, 228 of those from the second runner's going back (214 double runs; the middle one 13
  s before the cap, half of them 8 to 20 s, 18 under 3 s, the longest 54); no play has a runner off before its second but the 21 pairs of first
  flags from the gates, which are the opening's (R-541); our double runs 671 and theirs 1,184 of the 5,269.
  **The reports on it**: every known truth holds; the held-out advice test of `cases.py test`: their boost as before (+6.4 at 90 s); the
  answer to their run at 15 s, 60 s on +0.9 (+0.1 to +1.7; was +1.6), 90 s on +0.6, no clear difference (was +1.5, better); run again, read
  15 s on, with the double runs now told as such: 90 s on +2.0 (+0.4 to +3.7) and 180 s on +3.3 (+0.5 to +6.2), both better (were +0.8 and
  +0.1, no clear difference), 60 s on +1.3 (-0.2 to +2.4) with the 60 s before reading the other way (-1.6: it marks the situation there).
  **The cards written again** (R-852; main's `flag_cards.json` at 04310c3, 63 cards): by this change alone, on the twelve graded games the
  engine before it could write, 47 cards are the same, 4 are told differently (a run now a double run at HC v Team 8:53 and 10:23 and Dz v
  Team 4:37; Men v RACK told from 1:08, 19 s before Men's cap) and 2 are no longer written (옷옷옷옷 v hdm 3:21 and HC v Team 11:35: the
  next runner had gone before theirs set off); hold v RACK's are written again. Against the cards he marked on 2026-11-22 (written at
  e480706, six days of engine changes before): 40 of his 55 marked cards carry `changed` (18 told differently, 12 that and the first look, 10
  the first look alone; most of the tellings a figure a second or two apart) and 6 are under `gone`. Set out to him; no marking round.

- **The cards' words at the close (2026-11-29, `bundle-4` 7d91def; the readability test of 2026-11-28).** Every figure carries its unit: "ahead by
  1.0 flags" (the tally of R-408), "flag lead change -1.59 flags for Team" (what followed is the change over the window, not the lead), and the
  similar-spots line says what its figures are ("the change in win chance (points) with each answer"; "no clear difference (3.8 win points, ...)"). The
  site's card carries the second look's own verdict (`verdict_second`): a card's `verdict` is the first look's only, and the two can part (the report
  showed "no clear difference" over a second look that went against the team). The words alone do not make a card he marked read as changed:
  `_substance` reads a card marked in the earlier words in the new ones before it compares. A card in a match's last three minutes can still read as
  told differently after the full run: its deaths in "what followed" no longer count the deaths recorded as the match ends (section 20). The play
  record also carries `flags_up_after` (`Moments.flag_up` for both teams at the end of the 180 s; None when the match is over by then; the case's
  `up_after`), for the match report's line on the flag lead in place of a rule of the exporter's own: on the development set no play moves but by
  that key. The exporter read "flag lead" and the deaths and boosts from the sentence: it must take them from the case (`c["hard"]["180"]`).
- **The cards' words after the second trial** (2026-11-29, the readability test again; `bundle-4` b20a65c; words only). "What followed, 180 s on" said a
  flag's end wherever it fell (Men v Crew 4:53: "Men's flag in at 11:36"): a flag whose end lies after `anchor + 180` is now "still out at the end of the 180 s
  (it goes in later, at 11:36)" or "(it does not get in: returned, 17:14)", theirs and ours. The second look said "still nobody sent" where the runner went at
  its own second (the look is taken where nobody was sent by the first, `read_cases`): now "Second look, 30 s in (nobody sent by 15 s)". `_substance` reads the
  new words as the old before a marked card is compared, so the words ask for no card again (the 63 cards written by the old code and the new from one plays
  file: the same substance on all 63, the same cards `changed`). The match report's exporter keeps the flag sentences as they stand (`export.py`, no "; " inside
  them). Not changed: "does not get in" for our own flag carries no time.
- The words after the third trial's readability test (2026-11-29, afternoon; his word: the pass of words before the merge; no reading moves). **Morale against
  deaths** was no fault of the reading: `state.morale` is the replay's own record (`mo` events), and the record gives no penalty to a death by one's own Death Pact
  Signet (R-884; `knowledge/gvg-rules.md`). Checked against the raw record (R-707) on 280 stored matches: of 236 such deaths (the signet's cast on a player who
  dies inside 120 s, the caster dying with him) 233 carry no `mo` event; of 4,085 other deaths away from the match's end 42 carry none. Men v Crew 4:01: five
  deaths and "Men -60", the Derv's pact death at 3:41 among them. The spot's note is now `cases.MORALE_NOTE` (the card and the numbers family's row). **The
  verdict beside its own figures** (Men v Crew 12:23): the first figure is the gap of the two best answers and says so ("between the two best answers", "over
  the next best"); the team's own verdict is its answer against the best of the others (`read`: `mine`, `against`), and where its answer is neither of the two
  best the gap is said with it ("5.3 win points under the best answer (...)"). What "(120 cases)" counts, that ranges are 90%, and that the main fight's
  numbers are each main group at the decision's second (옷옷옷옷 v RACK 2:13, "RACK 3 v 옷옷옷옷 8": 옷옷옷옷's 8 Monk sets off from its own pit, where its
  eight stand, and RACK's three are at the stand; `st["main"]`, no fault) are said once, in the cards file's `about` and the page's guide, not on every card.
  `_substance` reads the new note as the old. A full read in the chat at de6fae0 (524 matches, 0 errors, the digest the same on all 524, 323 Classic rows; 26
  minutes on 2 cores) wrote the 63 cards for main: every figure, id, `changed` (45) and `gone` (6) as the third trial's, the similar-spots words alone
  differing (62 cards; 4 with the team's answer neither of the two best, Men v Crew 12:23 among them: "Crew held off: 5.3 win points under the best answer
  (+2.2 to +8.5), against what the data favours"); all 8,913 deaths went through `death_lines` with the head agreeing with its lines. The exporter's patterns still match (`cases\): (no clear difference \(...\)|the data favours ... win points \(...\))`).
- The words of the readability test of 2026-11-29, evening (`bundle-4` fd84362; no reading moved): (a) the spot's chance of winning carries the team's chance
  at 0:00 in brackets (`cases._began`: the first row of the match's position series by the card's own prices, the figure the match report starts from;
  Men v Crew 4:01, "Crew's chance of winning 32% (16% at 0:00)": team strength, which the card did not say). The series' first row holds the flag tally at
  0:00 as well as the strength (Men v Crew: -0.55 flags for Men before the gates, 84.3% where strength alone gives 86.0%): one figure with the report was
  preferred to strength alone. (b) A card with no second look says why where the team had still sent nobody: their run was over by 30 s (`no_second` on the
  card's record, the site card's `second`; 6 of the 63). (c) "sends a runner 47 s later": a runner who set off after their run was over is no answer to
  it, so the play names none; his name is taken from the other team's card of his run (`cases.runners`; 6 of 11 named, the other five have no such card
  and the record does not name them). `_keep_marks` reads a marked "a runner" and the same card naming him as one thing. (d) The flag lead that moves
  with no cap (4:01, -0.58 for Crew) was checked and is the tally of R-408 as ruled: Crew holds the stand throughout (1), Men's next flag is 0.48 of its
  run at 4:01 and 0.81 at 7:01 with the runner for the flag after it already back (0.25): +0.52 to -0.06. The `about` and the page's guide say what the
  tally counts; the card's own line is as it was. (e) The `about` says the role labels. Not changed, at his word (R-886): the verdict at 180 s with no "a
  reading, not advice" on the card. His wish for 60 s and 120 s in place of 180 s is R-887, a reading change, not built. Checked: the development set's
  plays byte for byte and every report file against de6fae0; the full read (524 matches, 0 errors, the digest the same on all 524, 323 Classic rows);
  the 63 cards on main: every figure, id, `changed` (45) and `gone` (6) as before; 63 spots with the bracket, 6 answers naming the runner, 6 notes.
- The words of the readability test of 2026-11-29, night (`bundle-4` 6de1048; no reading moved). (a) A boost that a cap about to land takes away is said
  so: "옷옷옷옷 holds the stand (RACK caps 2 s later), boost in 32 s (lost to that cap)" (옷옷옷옷 v RACK 2:13; the figure stays, R-547: it is what the card is
  matched on). (b) **The comparison with the card he marked** (`cases._substance`) read which answer the first look favours with a pattern that knew
  "holding off by" only, so "holding off (no runner out at 15 s) by 5.6 win points" and "a double run started by 15 s by ..." were "no reading": 19 of
  the 63 cards were read so, and 18 `changed` notes said "is now 'no reading'" or "was 'no reading'" of a card with a reading. The answer alone is kept
  now, whatever the words round it. Tried on main's cards against his marks: the same 45 ask to be marked again, 18 of the notes in other words.
  **After any change to a card's words, run `_substance` over main's cards and his marks: no "no reading" where the similar-spots line favours an
  answer.** (c) "Flags level" at 2:13 is the tally as ruled (RACK's flag 0.95 of its run against 옷옷옷옷's held stand; RACK ahead by 0.6 once it is in).
  The full read at 6de1048 (524 matches, 0 errors, the digest the same on all 524: 30,997 plays; 323 Classic rows) and the 63 cards on main from it:
  every figure and id as before, 9 heads with "(lost to that cap)", `changed` on 45 (18 in corrected words, none saying "no reading" of a card with a
  reading), `gone` 6. Both views opened in a browser.
- **The following runner counted twice (found 2026-11-29, night, on the test's "flags level" at 옷옷옷옷 v RACK 1:41; measured; in place on
  `round1-reading` since 2026-11-30, round 1's list, R-903: it had waited for family 4's bundled change, R-889).** `Moments._lead_values` gives up to half a flag for "the following runner already back at the spawn" (R-408) and
  leaves out the player who carries the flag now (`x[4] != x[2]`), but a flag lying on the ground has no carrier, so the player who is about to take
  that same flag up counts as the following runner when he stands near his flag spawn: RACK's flag lay by its spawn from 0:24 with the Hammer beside
  it, and RACK's tally read 0.51 + 0.46 against 옷옷옷옷's held stand ("flags level"; with him counted once, "옷옷옷옷 ahead by 0.5 flags"). The fix at the
  root, two lines: a lying stretch keeps who takes that flag up next (`ser[k + 1][0]`, a sixth field of its span) and the bonus is not given where the
  following runner is that player. On the development set against fd84362: no play gone or new; the flag lead at the decision moves on 86 of 2,628
  decisions with a state (43 of 1,028 flag plays, 33 numbers, 10 boost) in 34 of 82 matches, by 0.31 at the middle and 0.49 at most; 636 of 6,933
  plays hold some flag-lead figure that moves; beside those, 5 plays change a test on the flag lead (4 of them `met`); 323 Classic rows pass. It moves
  the cards' matching, so it needs a trial and the cards written again.
- The card's head, the sixth pass of words (2026-11-29, toward midnight; `bundle-4` 13e7c21; R-891). A boost a cap about to land takes away names the team
  whose cap it is, "(lost to Team's cap)": with two caps about to land "that cap" read as the last named, the holder's own (HC v Team 10:23, "Team caps
  1 s later, HC caps 4 s later": Opus's late test). `_substance` reads both forms as the words before, so no card asks to be marked again for it. On
  main: the nine heads that carried the clause, taken from `cases.py cards` on the development set's read (a head holds nothing of the similar spots);
  every figure, id, `changed` and `gone` of the file as the full read at 6de1048 wrote them.
- **The flag tally's fix built (2026-11-30, `round1-reading`; `Moments._lead_values`).** As measured above: a lying stretch keeps who takes that flag up
  next (the sixth field of its span) and the half flag for the following runner is not given where he is that player. Development set against main
  4af4af9: no play gone or new; 636 of 6,933 plays hold a flag-lead figure that moves (flag 218, split 179, numbers 121, opening 26, boost 23, pinned
  19, base res 18, push flagger and flagger pushed 16 each); five change a test on the flag lead, four of them `met` (옷옷옷옷 v Team 8:24, 10:58, 11:16
  and meow v One 1:40, splits; NwAy v Men 9:39, a flag play); 323 Classic rows pass. The cards' matching moves with it: the cards are written again
  at round 1's checkpoint, not before.
- **What followed each play, every 30 s (R-890; 2026-11-30, `round1-reading`; `jobs.FOLLOWED_S`, `jobs._followed`).** Beside a play's `after` (60, 90
  and 180 s; a boost 90 and 180 s), which every reading of it finds as it was, `followed` holds `Moments.consequence` at the other times of 30 to 180 s
  (30, 120 and 150 s; a boost 30, 60, 120 and 150 s), read from the same second. A record: no card, verdict or price reads it. On the set all 4,778
  plays that hold an `after` hold all six times (the Lord line's 36 rows and the 2,119 split rows with no position told hold none, as before); no
  later time holds fewer deaths or caps than an earlier one. The check of REDESIGN.md, "The times a card is read at are not settled", is the Sentences
  lane's to run on it (steps 2 to 5), after round 1's trial has written it for every match.
- **The times a card is read at: the check's report (R-890; REDESIGN.md's steps 2 to 5; 2026-11-30, `round2-sentences`; `cases.py times <plays file>`,
  `TIMES`).** A report on `followed` (step 1, the record): the cases, prices, scenarios and held-out test of `cases.py test`, read at 30, 60, 90, 120, 150
  and 180 s by joining a play's `after` and `followed` (a plays file without `followed` stops, R-460). For each decision a card is written for (our answer
  to their run read at 15 and 30 s; running again from our cap at 15 and 30 s; their boost 30 s away), time by time: how far the chance of winning has
  moved, the two answers apart as they fell (win points, flags), the share of their runs and of ours that are over (step 2); the held-out gain with its
  range (step 3); how often the better answer differs between two times among the decisions clear at both, and which answer it is (step 4, read as a
  card reads it, over at most `TIMES_PAIRS` decisions of a kind, said when it is a sample); the answers apart for windows with a base res inside and
  without, and with a boost due inside and without, both clocks known at the decision (step 5), with the hall's full run beside it. A time at or before
  the read (30 s on for an answer read at 30 s) is left out: nothing has followed the answer yet. It chooses no time and no card, verdict or price reads
  it; `cases.py test` is the same byte for byte with it in place. On the development set (79 counted matches): their run answered at 15 s, the runs are
  over in 56% (theirs) and 40% (ours) of cases at 60 s, 87% and 80% at 90 s, 95% and 93% at 120 s; the held-out range grows from about 3 points either
  side at 60 s to 4.5 at 90 s, 7.6 at 120 s and 11 at 180 s; the better answer differs between two times in 0 to 4 of the 40 to 89 decisions clear at
  both. Their boost: better at every time, tightest at 60 s (+8.7, +6.3 to +11.3). The set is too small for the other held-out tests: the full figures
  come from the next run on GitHub, where the report is to be a step of `tools/golden/families.sh` (the handoff, for the checkpoint).

- **Time X, kind of decision by kind (his model of the match report, 1 December 2026; `cases.py timex <plays file>`, report `data/model/timex_cases.json`;
  `round2-sentences`).** His model: each kind of decision has a Time X, the time before its effect has shown on the chance of winning, and the report reads
  the team's result and the usual result of its call at that time. Built as a report beside `cases.py times` (no card, verdict or price reads it; it
  chooses no time). The effect of a decision is the gap between two answers to the same spot (the mean change in the chance of winning after one, less the
  mean after the other, as it fell, the stand-in's price); "fully shown" (Claude's, R-899) is the earliest time the gap has reached 90% of the largest it
  gets in the record (`TIMEX_SHOWN`; 75% beside it): not the largest itself, which on a flat curve falls on whichever late time the noise favours, and not
  the last time, since a flag gap closes again when the late flag gets in. How sure: the matches drawn again 300 times, the share of draws at each time;
  a gap whose range at its largest holds zero has "no effect to time". The same gap over the 60 s before the decision stands beside it (a gap already
  there is not the decision's). Flag, boost and numbers plays (the main fight while a split is out among them) hold the every-30-s record; a split's
  answer and a base res hold 60, 90 and 180 s only; the opening, a push on a flagger and a hold at home are not read (no two answers, or its own times).
  On round 1's plays (run 46674645824, 1,012 counted matches, read on his computer): of 47 pairs of answers 19 have a clear effect, 17 none, 11 too few.
  Flag decisions show fast and then fade: our answer to their run read at 15 s, 60 s (96% of draws; +2.2 win points at 60 s, +1.6 at 180 s, 73% left);
  run again after our cap, 90 s (82%; 39% left at 180 s); a flag in hand overcapped at once, 90 s (97%). Their boost 30 s away: three quarters shown at
  60 s, then creeping up to 180 s (150 s by the rule, the draws split between 60 and 150 s). Numbers: down after kills, falling to footmen against
  staying, 90 s (84%); up after kills, pushing their base for NPCs, 60 s (weak, draws spread), running a backup flag 120 s and not fading (+4.7 at 180 s).
  The main fight while a split is out is the slow kind: 120 to 180 s, and two pairs still growing at 180 s (down with their split in our base, falling to
  footmen; up with our split out, falling back), so 180 s may be too short there. The answer to a split shows no clear gap at any of its three times
  for a split of one, two or three; leaving before their base res shows at 60 s and is gone by 180 s. Against today's fixed 180 s (R-886): for the flag
  decisions 180 s reads a third to three fifths less effect than was there, inside twice the range. Time Y (a death, a failed spike) is not measured: no
  play is told at a death, so no position is recorded at its second; it could be read the same way from a record of the position at each such event
  and every 30 s after (the measurement lane's to add, as `followed` was), each event set against like seconds with none.

- **Time Y, and both times on the two prices (R-943; the coordinator's addition, R-899; `cases.py timey <folder of the stored reports>`; `--prices model
  --series <file>` on either report; `data/model/timey_cases.json`, `timex_cases_model.json`, `timey_cases_model.json`).** Time Y is read for the one
  execution event the stored record tells by the second, a death (the `reports` branch: every death with its kind, and the stand-in's chance every 10 s).
  The effect is the dying team's chance from the grid second just before the death, less the same from like seconds with no death of the team in the next
  20 s (like: the same tenth of the chance, the same five minutes of the match, the same drift over the 30 s before); deaths that follow in the window
  stay in (what a death usually leads to); a pact death is no event. Like seconds are matched on those three things only: a death marks a fight being
  lost, so part of the later growth is the fight's. The win model's series (every 5 s, held out) was built on his computer from the batch's `prep`
  artifact (kept one day) at d92859c with Unix line endings (the cache keys are of the files' bytes); a copy is in the sessions' shared notes folder.
  **Deaths (16,268 in 1,011 matches).** Stand-in: -2.8 win points at 20 s, -4.9 at 60 s, -6.7 at 180 s; Time Y 120 s (93% of draws 70 to 120 s), by
  kind 110 to 130 s. Win model: -4.1 at 20 s, -4.2 at 60 s, -5.0 at 180 s: four fifths there by 20 s; a death to a spike 20 s (93% of draws), the first
  death of a fight 20 s (65%); "any death" 120 s by the rule only because the last fifth creeps in. The win model sees a death about 100 s sooner.
  **Decisions on the win model's price** (20 clear, 16 none, of the same 47): it agrees on run again (90 s), a flag in hand overcapped (90 s), a backup
  flag when up after kills (120 s), their boost (120 s against 150 s), and the main fight while a split is out (120 to 150 s). It disagrees on the
  answer to their run read at 15 s: +2.2 at 60 s on the stand-in, no clear gap at any time on the win model (largest +0.4): the stand-in's gap there is
  the flag lead it prices by rule. Down after kills, falling to footmen shows at 30 s on the win model (90 s on the stand-in) and is gone by 180 s.
  A failed spike is in no stored record by the second (the reports hold deaths, the attempts file counts): the measurement lane's to write.

- **The worked examples (R-950): what he has said so far (1 December 2026, evening; nothing built).** Eight were proposed (a flag run, run again, their
  boost, down and up on numbers after kills, the main fight while a split is out, the answer to a split, a death). His word on the first, the flag run:
  it "generally reads the way", with two corrections, and he will review again later. (1) Never "you": the guild is named ("MBP held off: no runner out
  15 s later"). (2) The why is missing, and a decision's sentence must carry it: "we need to be looking for the why always, and we need to make sure we
  are building toward the correct output." A reader must come away knowing why the call is usually the better one and why this team's result differed:
  his own summary of what the sentence should let him say, "MBP was up on flags, the data says they should stay and kill. They failed to kill so they
  lost flag advantage and on top of that, they took deaths whilst down on players. Looks like a decent call but terrible execution." So the form is:
  the spot (flags, players at the fight, who holds the stand); the call; the result at the kind's time; what teams in like spots who made the same
  call usually got for it, in its parts (kills, deaths, flag lead, NPCs, boost: `hard` on the like cases, read at the same time), and what this team
  got in the same parts; the usual result of the call and of the other answer; then the faults. The first example as it stands with the parts read from
  the data (MBP v Crew 18:46, https://gvg.report/report/b2611ae9-afb9-5829-a97a-a9b81a7afc56#map; stand-in price, 60 nearest like spots, a scratch
  pass): "Crew's Air Ele 1 set off for a flag at 18:46. MBP held the stand, was 0.3 flags ahead and had 5 at the stand against Crew's 3. MBP held off:
  no runner out 15 s later. 60 s on it had cost MBP 14.5% WR (82% to 67%). Teams in like spots who held off usually gave up 0.7 flags of lead and got
  kills for it: 0.47 kills against 0.25 deaths of their own, a kill with no death in one case in four. MBP gave up 0.8 flags and got no kill: it lost
  three players and was the side down at the stand for 34 of the 60 s. Teams who held off usually lost 0.8% WR; those who sent a runner at once lost
  4.1%. The call was the usual better one; the 13.7 points beyond the usual are execution. MBP's faults in that minute: the Hammer dies to a spike at
  19:13 (no prot, cast into an interrupt); the 8 Monk dies at 19:39 (no shield set, no heal); the Stand Mes dies at 19:44 (no shield set, Deep Wound
  left on, no prot, no heal)." Not approved: he reviews it again. The times are held: he rules on no Time X or Time Y until the price has been reviewed
  (R-946), since both move with the price (the item above); the examples' figures are redone then.

- **A flag call read at the end of its exchange, and like spots level at the start (R-967, notes 45; 1 December 2026, late night; `cases.py exchange
  <plays file>`; nothing rests on a price).** Built on the stored plays of round 1's Train batch (1,012 matches, 5,097 flag plays that answer their
  run, 7,690 reads at 15 and 30 s); a report, no card or verdict reads it, and the worked examples, Time X and Time Y stay held (R-946, R-963).
  - *The end* (`exchange_end`). A flag is in where its run ends captured; any other end (returned, put down, no way recorded) is a runner stopped.
    Both in: the later arrival. Otherwise: the first boost of either team after the play's clock, never before a flag that did get in. Read at the
    first second of the every-30-s record at or after the end. An end the record does not reach is counted with its reason, never read elsewhere.
    The play's `track` (caps, boosts) is on their runner's set-off and `after`/`followed` on the play's clock (`anchor`): they differ on the 1,493
    plays read from our own cap, and the track is shifted (as `runners` does). Checked: 7,289 of 7,420 captured runs have a cap of their side on
    the track within 3 s of the run's end (101 end past the track's 290 s, 30 are off by more than 15 s: not looked into).
  - *What the record reaches.* Both flags in 3,023 plays (ends at 73 / 96 / 126 s, quarter / middle / three quarters; 93% read). Their flag in and
    our runner stopped 558 (48% read) or no answer 291 (46%); their runner stopped and our flag in 504 (22%), both stopped 327 (90%), no answer
    394 (78%). In all 77% read: 627 end after 180 s, 494 have no boost in the track, 42 matches end first. By answer at 15 s: held off 73% read,
    a runner sent 83%. So what is left out leans to the held-off exchanges that run to a late boost.
  - *Is the 30 s record too coarse? Yes, and too short.* The read falls 13.8 s after the end on average; another cap falls in those seconds in
    8.3% of plays; about 0.22 of the 1.64 deaths a read counts (13%) fall after the end. And a quarter of the exchanges are not reached at all.
    Asked of the Reading lane, at a checkpoint (HANDOFF "Next 1" already holds it): the result at the exact second of the end on the play
    (`moments.py`), out to the 290 s the track covers, with the run's end and how it ended for both runs.
  - *The parts* (`_exch_parts`): kills, deaths, net kills, flag lead change, boosts and pit NPCs lost of each team, the share of the time up and down
    in players at the main fight (`numbers` on the record; the count at the stand at one second is not stored), the seconds read. A count of one
    side's grows with the seconds read and the two answers' exchanges are not the same length (held off 129 s, sent 103 s among like spots), so two
    answers are set side by side on net kills and flag lead change only. As it fell, their run answered at 15 s: held off, flag lead -0.61 at 60 s
    and -0.22 at the end of the exchange; a runner sent, -0.02 and +0.01 (his expectation of R-967: two teams who run at the same time keep the
    same flag advantage).
  - *Like spots level at the start* (`LikeSpots`). For every spot the 60 nearest of other matches that held off and the 60 nearest that sent a
    runner, among the read spots, on the flag family's matching variables without the chance of winning. How far apart the two groups stand: the
    largest difference on any of thirteen parts of the start (flag lead, players at the main fight and alive, morale, pit NPCs lost, strength gap;
    and the 60 s before: flag lead change, each team's deaths, seconds up less down at the main fight), in the part's spread over the scenario. The
    cut is measured, not set: the same 120 spots dealt into two halves at random stand no further apart than 0.48 in 95% of spots (`LEVEL_SHARE`,
    Claude's, R-899). Level: 4,653 of 7,690 spots (61%; random halves 95%, so the selection fault of notes 45 is real: the middle spot's groups
    stand 0.43 apart, random halves 0.29). Level and "stood round" (the spot's own start inside nine in ten of each group's on every part): 1,583
    (21%). 147 spots are under the floor of R-538. Finding like spots on the 60 s before as well was tried: 56% level, so it is left out. Thinnest:
    our flag just in, 30 s after our cap (98 of 395 level); their double run with us holding the stand, 15 s (108 of 304).
  - *The plain results over the level spots* (held off less sent, at the end of the exchange): net kills +0.24, flag lead change -0.12; up in
    players at the main fight 4 points more of the time. The ranges printed are too narrow (neighbouring spots share like spots). No price in it.
  - *Where the price plugs in:* `LikeSpots(price=...)`, one more variable to be near on and one more part to be level on (the chance of winning
    at the call); the priced result beside the parts in `exchange_cases`. First check then: whether the level spots are level on that chance too.
  - *Not built:* their boost 30 s away (the boost play carries no run record: the arrival of a flag run in answer is not on it; asked of Reading);
    sentences in R-962's form (they wait on the price for the usual result).

- **Time X, Time Y and the worked examples on the wide set (R-981; 2 December 2026; `cases.py timex`, `timey`, `example`, all with `--prices model
  --series wide_set_mirrored_run46888539663.json.gz` of `winmodel-series`; figures `data/model/timex_cases_model.json`, `timey_cases_model.json`).**
  Put to him, none ruled on. *Time X:* of the 47 pairs of answers 16 are clear, 20 show no effect to time, 11 are too few; the clear gaps are 2 to 4
  win points. Their boost 30 s away: +3.0 at 150 s, Time X 150 s (78% of draws). A flag in hand overcapped: 90 s (+4.0 at 120 s; a gap of +3.5 already
  there before the call). Their run answered at 15 s: +1.1 at 180 s and still growing (the stand-in's +2.2 at 60 s is gone: it was the flag lead priced
  by rule); at 30 s, run again, a split's answer (any size), the base res and "down with their split in our base": no effect to time. After kills: down,
  retreat to the pit 60 s (+1.9, gone by 150 s), fall to footmen unsettled (30 or 180 s); up, push for NPCs 60 s (-1.9, the worse answer), a backup flag
  30 s (+2.6, flat to 120 s). The main fight with a split out: 60 to 150 s by the pair. *Time Y* (16,245 deaths): -2.5 at 10 s, -4.0 at 20 s, -4.4 at
  60 s, -4.8 at 180 s; any death 40 s (draws spread), a spike 20 s (91%), the first death of a fight 20 s (100%), a burst on a hurt player 50 s, no spike
  on him 120 s. *The price on the exchange read:* `exchange_cases(D, M, B)` prices each case (`p0`, `v` at every time of the record, `pre`) and
  `LikeSpots(price=...)` is used by the examples (the chance at the call one more thing to be near on and level on); `cases.py exchange` itself is as it
  was (no price). *`cases.py example`* (`example_build`, `example_facts`): one decision's facts for a sentence in R-962's form: the spot, the call, the
  team's parts and win points, the 60 nearest like spots' parts and win points for each answer with a 90% range (a match one draw), the largest part the
  two groups stand apart on, and the window's deaths with their faults from the stored report. A flag call that answers a run is read at the end of its
  own exchange, each like spot at its own (among the read spots); every other family at the seconds given. Eight examples were written from it by hand
  (a flag run MBP v Crew 18:46; run again BcS v Book 1:47; their boost One v Crew 12:50; down after kills MBP v Crew 12:56; up after kills BcS v Book
  19:18; the main fight with a split out MBP v Crew 10:38; the answer to a split One v Crew 3:08; a death MBP v Crew 19:13). Found on the way: (1)
  where a runner is stopped the exchange ends at the next boost, which in the first example is 155 s on, past a second fight and a Lord push (-8 at the
  read, -47 at 90 s): put to him whether it should end when the last runner is in or stopped; (2) a window of 150 s runs into the next decision (the
  main fight example's whole fall is the deaths the next numbers moment is told for); (3) in three of the examples the team's chance at the call lies
  9 to 20 points off its like spots' (they do not stand round it): `Scenario` and `LikeSpots` carry the chance as one variable among many. Not built:
  the sentences themselves in `cases.py` (they wait on his word on the examples); like spots level at the start as a gate on a card.

- **R-962's form at his times; like spots with the chance weighted more (R-984 to R-988; 2 December 2026, night; `cases.py usual`, `level`).**
  His answers to the five questions are filed (R-984 the time of each kind, R-985 Time Y 20 s, R-986 the end of an exchange, R-987 the examples
  right, R-988 the usual result given and the gap not said). *Built:* `his_time` (FAMILY_TIMES, CALL_TIMES, SCEN_TIMES: his times; a flag run
  answered has none, it is read at the end of its exchange; "stay and kill" and "stay and fight" have none either and are read at the time of
  the best other answer, each other answer at its own). `exchange_end`: the last runner in or stopped, `boost_after` a fact beside it; read at
  the first every-30-s record at or after the end (on round 1's plays, the 15 s read: 143 exchanges with both flags in and 151 with their runner
  stopped and ours in end past the 180 s the record holds and are not read). `usual_sentence` writes a decision's sentence from `example_facts`:
  the guild's call, what it got in its parts and on the chance at the time, the usual for the same call, the best other answer only (R-982, 5),
  whether the two stand apart (their 90% ranges do not touch) and how the guild's result stands to the usual (inside the usual's range or within
  1 point: "about the usual"), then the deaths of either team in the window with the faults of the stored report; "a result worse than usual with
  no fault of X's found" where its result is under the usual and no death of its own carries a fault. `usual_lines(X, reports, rids)` gives every
  decision of a match its record (`line` and the facts); `cases.py usual <plays> <reports | -> [f1 | id ...]` prints them. Run on round 1's plays
  and the wide set's series for MBP v Crew, BcS v Book, One v Crew and f1 (465 lines); a sample of every 25th case of each family writes with no
  failure. *The weight* (`cases.py level`; CHANCE_WEIGHT 3, Claude's): the chance of winning at the call counts three times a variable where a
  usual result's like spots are found (`Scenario(chance_weight=)`, `LikeSpots(weight=)`; the cards' and the tests' like spots are as they were).
  How far a spot's own chance lies from its same-call like spots' mean, the middle spot, at weight 0 / 3 / 8, and how much further the like spots
  then stand on the other variables at 3: a flag run answered 21.9 / 6.6 / 3.1 points (7% further); run again 23.2 / 5.4 / 1.5 (11%); their boost
  5.1 / 2.0 / 0.7 (9%); numbers 7.8 / 2.9 / 1.3 (6%); the main fight 16.1 / 6.2 / 3.4 (6%); a split 20.4 / 7.9 / 4.5 (6%); the base res 3.0 /
  1.6 / 0.7 (8%); a flag in hand 26.3 / 22.5 / 20.9 (it does not close: 192 spots, few of each call). *Not built, and whose:* the base res at
  30 s (its plays hold 60, 90 and 180 s: read at 60 s and said so, HELD_TIMES; Reading's record); the result at the exact second an exchange
  ends (Reading's); the lines on the page (Report: `cases.usual_lines`); a death's line at 20 s (the death lines are `execution.py`'s and the
  exporter's `chance`: Reading and Report); the accounts' own "similar spots" line still reads 180 s (the page reads it by name: changed with
  Report, once). *Checked:* no play can move (cases.py builds none; `Scenario` and `LikeSpots` are unchanged at their defaults, and no other
  module calls `exchange_end`). The development set at a724ab8a against 43be880a (`compare.py`): 82 matches, 6,933 plays, none changed, none gone,
  none new. `review.py score` with main's key: 321 Classic rows pass, 2 fail, the two RACK double runs every run fails until round 2's
  second-runner reading (Men v RACK 0:51, hold v RACK 3:04; R-983). Every decision of the run written (21,663 sentences, no failure): 534 flag
  answers not read (the exchange or the match ends past the record), 437 with too few like spots of the same call (a split 234, a flag in hand
  89, numbers 59, the main fight 55). After it: a usual result that rounds to nought is said "level"; a fixed read the match ends before says so.

- **The account sentences made clearer (his 13 points on the match report, 2 December 2026; words only: no play, figure or reading changed).** In
  `cases.py`, the accounts of a split, a push on a flagger and the opening (`split_account`, `push_account`, `_answer_words`, `_followed_words`).
  By the Report lane's map the page does points 1, 2, 4 to 8 and the rows of 3, from sentences left in their form; `cases.py` does: 3 no base res
  in a split's or a push's spot; 9 "crosses to One's side at 0:46, reaches at 1:22"; 10 the answer by name ("Monk 1 is undefended, with nobody
  coming", "Ritualist and Hammer are defended by Crew's 8 Monk"; the answer's own name is said in the similar spots only; where the players
  there are not the whole split it is still "1 of the split"); 11 the split's own line shorter ("Defended for 32 s, by 3 of One's players at
  most"); 12 "Crew flagging on Air Ele 1" in a split's spot, the runner looked up from the match's flag plays ("Crew flagging" where none is
  found); 13 colons in what followed ("deaths: One 0, Crew 5"). For point 1 the opening's record gains the read at 60 s (`chance.after`, `moved`,
  `hard`); its sentences are as they were. Every split's head line changes (9); no other head does. Not `cases.py`'s: the flag cards' sentences
  (`card`: read by the exporter by their form, written once in round 3, R-903; they still say the base res), the Other moments lines (a play's
  `scenario`, `jobs.py`, and `tools/golden/review.py`) and the death lines (`execution.py`): points 12 and 13 there are the Reading lane's.
  Checked on One v Crew cd45824c and MBP v Crew b2611ae9 from round 1's plays.
  The split's defence lines, his word (2 December, confirmed by him the same day; it replaces the form noted at 56cc50b2, "8 Monk is defending
  Book's split (Ranger)"): "Mes/A is defended by Crew's Ritualist." So: "20 s in, Book's Ranger is undefended; BcS's 8 Monk on the way. 40 s in,
  Ranger is defended by BcS's 8 Monk." The split's players are the subject at both; a defender is always said with his team. The defenders at
  each read and those on the way are named from the defending team's own plays of the split (the stretch that holds that second, where it
  names as many as are counted there; else "one of BcS's players", "3 of BcS's players"); where not all of the split is there, "1 of Crew's
  split of 3 is defended by ..."; the same at both reads is said once ("20 and 40 s in, ..."). A collapse and the whole team's turn keep their
  words. His point 12 ("Crew flagging on Mes/A") is in the spot's sentence since 55d9fa44; the page shows no flag situation on a split's card.
  His changes from MBP v Crew (2 December): a split's first sentence is the card's title and no longer says "sent against Crew" (the category,
  "Split:", is the page's, from `kind`); a flag card's first sentence is its title as it stands. The opening's description is the Reading
  lane's (`story.py`, `jobs.py`), and `opening_account` rewords two things in what it prints until the root is changed there: "waits back for
  the next flag" (no "at the flag spawn"; the flag cards' "who waits back from 0:04" the same) and no "; Crew caps over it at 9:05" (the second
  team's opening flag is over when it is returned, which its own sentence says). "In other matches" in his form is composed by the page from
  the similar-spots line, which is unchanged.
  His words on two lines he could not read (2 December). A read at which none of the split stands on their ground says which: "20 s in,
  MBP's split is already over (it ended at 9:20)." or "20 s in, none of MBP's split has crossed yet."; a split is told once it has crossed, so
  where it is still out and stands off their ground at that second it is said "none of MBP's split is on Crew's side at that second". The
  test on unseen matches comes off the card and is said once at the report's foot for each kind: a split's `lines` end with `foot`, "A split
  of one player: checked on matches the engine had not seen: holds as advice." or "...: not proven on unseen matches: a description, not
  advice."; `tested` (line and record) stays, the figures behind it. The page places it; flag cards carry no such line yet.

- **The switch in `cases.py`: the win model's price the default (R-981, R-983; 2 December 2026, late; step 1 of the switch's Sentences part, notes 45).**
  *Built.* Every report of `cases.py` is priced by the win model's held-out series unless the stand-in is asked for by name: `default_prices`, called
  from `prices(D, M)`, which every report and every importer (`tools/report/export.py`) passes through; the file is `--series <file>`, or
  `GVG_WINMODEL_SERIES`, or `/tmp/winmodel_series.json.gz`, and none at hand stops the run (R-460). `--prices stand-in` (`use_stand_in`) is the price
  before the switch, for comparison. A match the series does not hold keeps the stand-in and the run says how many, as before. The series is read
  mirrored: `use_model_prices` stops on a file whose two teams do not add to 100, and `winmodel_series` writes them so (`_mirror`, the formula of
  `model.mirrored`: each side's log odds less the other's, halved). *The win chance line* (`winchance`): `series` and `start` are the win model's where
  it has the match, and `price` on the match says which; `deaths` keeps the stand-in's price of that death alone (a position that never happened, so
  no series holds it; its before and after do not lie on the win model's line); beside it `deaths_model`, [second, team, role, his team's chance at
  the death, 20 s on, the change], what the win model read over Time Y (R-985): everything that happened in the 20 s, not the death alone. Which of
  the two the page shows is Report's. *Words:* a usual result that does not move reads "the flag lead unchanged: the chance of winning unmoved
  (-0.3 to +0.4)" (was "the flag lead level: level").
  *Not built.* (1) The account's parts from the win model: `_acct_price` gives no parts where the win model priced and the price line is left out
  (the stand-in's seven parts were its own). The win model's parts need each reading's contributions (`WPModel._terms`) in the series; the series
  of run 46888539663 holds chances only and no held-out wide-set model is on the chat's machine. The way: `winmodel_series` writes, per team and
  reading, the log odds of a few groups of terms named in GvG words; a change's parts are (the team's step less the other's) / 2, scaled by one
  slope to the change, as `_move_parts`. Testable only where the held-out models are (the workflow, or after the fit of record). (2) `winmodel_series`
  itself is not run here (this branch holds the old `model.py`): its first run is the checkpoint's. (3) The accounts' similar-spots line in
  R-962's form, the gate (R-956), the Lord push with aggressiveness and spikes saved: the next session's.
  *For Report and Opus:* `export.py` now needs the series (`GVG_WINMODEL_SERIES` or `--series`) or stops; the Train batch and the export workflow
  write or fetch the series before any `cases.py` report (notes 45, the switch, item 3).
  *Checked:* no module that builds a play or scores the review key imports `cases.py` (only `learning.py`, `tools/report/export.py`,
  `tools/golden/num_range_check.py` and `readcheck.py`), so no play and no Classic row can move; the development set and `review.py score` were not
  run again for that reason (as at 4c6a52d9: 321 Classic rows pass, the 2 RACK double-run rows fail until this branch takes in `round2-reading`).
  Run on round 1's plays and the series of `winmodel-series` with no `--prices`: `cases.py usual` for MBP v Crew b2611ae9 (44 sentences, the win model
  on 26,619 of 26,649 positions); `winchance` (1,012 matches: the line the win model's in 1,011, the stand-in's in 1; 16,953 deaths); `accounts`
  (6,927 of 6,937 positions). With no series at hand the run stops and says how to give one.

- **His wording on a result under the usual; the gate; the split account's like-spots line (R-956, R-947, R-962; 2 December 2026, afternoon).**
  *His word (2 December):* a loss is put on execution only where a fault was found in the decision's window. `usual_sentence` ends a result under
  the usual with one of: "A fair call, lost on execution." (the call no worse than the best other answer, a death of its own with a fault in the
  window); "A fair call, but no fault found."; where the call is the usual worse one, "Lost on the call and on execution: ..." or "Lost on the
  call: the usual worse call, with no fault of X's found."; with no other answer to set it against, "Lost on execution." or "A result worse than
  usual, but no fault found." (the last four wordings Claude's). The record carries it as `verdict`. A fault is a death of the team's own in the
  window that the stored report tells a fault for; with no stored report nothing is said. On round 1's plays and the series of `winmodel-series`
  (21,129 decisions of 1,003 matches; 534 flag answers not read): 6,247 results under the usual, of them a fair call with no fault found 4,030, a
  fair call lost on execution 2,047, the worse call 154, no other answer 16 (R-947's check: the faults found go with about 8% of the spread).
  *For R-947's check at the checkpoint:* `usual_lines` records carry `foe`, `window`, `chance_at_call` and `verdict`; `cases.py usual <plays>
  <reports | -> all --json out --quiet` runs over every match (about 6 minutes here). The file also holds `priced_by`, not a match.
  *The gate (R-956; `cases.py gate <that file>`):* by kind, the result of each decision against the usual result of its call, which is built from
  other matches' like spots and priced by a win model fitted without the match's group. How far off (the middle distance, win points, usual / the
  plain mean of the same call in the same kind of spot from other matches), the lean (result less usual, 90% range over whole matches), the
  slope of result on usual (1 right, 0 no information): their flag run answered 4.5 / 4.6, +0.12 (-0.2 to +0.5), 0.51 (0.13 to 0.89); run again
  after our cap 5.2 / 5.0, +0.24 (-0.2 to +0.7), 0.26 (-0.03 to 0.54); a flag in hand 5.7 / 5.9, -0.10 (-1.4 to +1.2), 0.56; their boost 2.2 /
  2.3, -0.23 (-0.5 to +0.1), 0.76; numbers 2.9 / 3.4, +0.21 (+0.1 to +0.4), 1.00 (0.89 to 1.11); the main fight 4.2 / 4.1, +0.03, 0.65 (0.31 to
  1.00); the answer to a split 3.6 / 3.4, -0.03, 0.40 (0.24 to 0.56); leaving before their base res 1.9 / 1.9, -0.05, 0.99. In kills and deaths
  no kind leans by more than 0.08 of a player. Read: no kind's usual leans (all under GATE_LEAN, 1 point; Claude's); in five kinds it is as near
  a team's result as the plain mean or nearer ("holds"); in three (run again, the main fight, the answer to a split) the like spots bring it no
  nearer than the plain mean of the call, and for run again the slope's range holds nought: there the usual is an honest average of the call,
  not a reading of the spot. Not built: the gate's result on the record of a line (Report reads `gate --json`); a stricter gate with like spots
  from other groups of matches only.
  *The split account (step 2):* `lines.usual` and the record's `usual`, the answer's sentence in R-962's form at 60 s (`usual_facts` on the
  account's own cases), beside `similar`, which stays at 180 s because the page reads it by name: Report takes `usual` in its place, then
  `similar` goes. *Not done, the next session's:* R-982's point 4 (the base res timing in the held-in-base, numbers, death and base res lines;
  points 10 and 11 are in since 55d9fa44, see above), the Lord push with aggressiveness (R-917: from the hex and the condition, Opus's
  groundwork A) and spikes saved (R-916), the account's parts from the win model. *Checked:* `cases.py` builds no play (no play or Classic row
  can move; the development set and `review.py score` not run again for that reason: 321 pass, the 2 RACK rows fail until this branch takes in
  `round2-reading`); every `usual` line written again with no failure.
- **The base res clock on the four kinds that show it (R-982, point 4), and spikes saved, each team (R-916); 2 December 2026, words only: no play,
  figure or reading changed.** `res_timing(t, length)` is the one clock: the next base res (every two minutes, `common.RES_EVERY`) and the seconds to
  it; where the match is over first it says so. It is said in four places and nowhere else (a split, a push on a flagger and the flag calls carry
  none; the old flag cards still say it, R-903). (1) A numbers call's sentence (`usual_sentence`, the family `numbers`): "At the call the base res
  was 34 s away (6:00): Crew had two players dead", the dead of each side from the play's clock. (2) A base res call's: "The base res was at 16:00,
  20 s after the call was read, with 3 of Team's dead coming back at it". (3) A death in a decision's window: "dies at 15:03, 56 s before the base
  res". (4) A team held in its base has no decision sentence, so `res_lines(D, M, rids)` writes a line a hold ("Team is held in its base from
  15:28: the base res 32 s away (16:00). It is held 48 s, through that base res."; "to within a few seconds of" inside 12 s, as `HELD_ENDS`), and the
  same clock as a line for every numbers play, base res play and death, for the page's rows: {report id: {held, numbers, res, deaths}}, each record
  with `id` (a death: `t`, `team`, `who`), `res` and `line`. `usual_lines` records carry `res` on the two kinds.
  *Spikes saved (`spikes_saved`):* from the kill attempts kept on the plays file (`flag_cost[rid].attempts`, kind `spike`, a pact's own death left
  out): how many of the spikes thrown at a team its target lived through, and by the prots that landed on him (`landed`, seconds from the first big
  hit) one of three: a prot already on him (one up at the first big hit, or landed in the 3 s before it, `SAVE_PRE`, Claude's); the saving prot
  after the first big hit, with its seconds (the first prot to land; the team's middle is said, beside the middle of every such spike in the file,
  1.2 s on round 1's plays); no prot (healed through, or the spike fell short). Both are printed and written by `cases.py res-clock <plays file>
  [<report id> ...] [--json out]`. Checked on 27 matches of round 1's plays (the set f1 and six with a play for 28:00) and `usual ... all` written
  again. **Not built: the Lord push with aggressiveness (R-917).** The plays file holds each team's aggressiveness as a total only
  (`beside.aggressiveness`): the enchantments and weapon spells on a team's own Lord are in gvg.report's Lord record (`LordRecord.events`, kind `e`
  with its cost, 50 or 300 under Entourage, the caster and the skill) and Blind and Blurred Vision on a Lord's attackers in the effects record
  (Opus's groundwork A), neither on a play. Wanted from Reading on the `lord` play and on a hold's `lord` line: `own_lord_spells` [[second, caster's
  role, skill, cost, under Entourage]] and `attackers_blinded` [{attacker's role, state (Blind or Blurred Vision), caster's role or None ("not
  recorded"), attacks begun on the Lord in that state, seconds it stayed, a removal ready on a team mate in reach (`execution._first_free`)}]; no
  miss is said as fact. The snares of step 13a: `cases.py` says no snare "landed" anywhere (its snares are counts of a bar's skills).

### 23. The split family and the main fight while a split is out
- The split family (R-558; the split plays are ready, R-564), the answer to a split, on the branch. Every split play carries `split`, the record of its
  split on the clock of the second it is told (R-562): when it left, crossed, could first do something and was first defended; at `SPLIT_TRACK_S` from
  the telling its numbers (players on the enemy's ground, defenders, defending monks, its own monks) and what its players can do (`props`); every
  stretch it is told in with the kind of answer; each side's dead and each main team's place when it is told; its own deaths, its defenders', the
  NPCs it took and its damage to the Lord, by the second. The plays of its first told stretch carry `at_told`: the position each team chose from, the
  60, 90 and 180 s record and the 60 s before. It is not named `state`, which the prices are fitted on: a new family must not move the prices the flag
  readings were shown on. None of it changes a play. `cases.py splits <plays file>` (report `data/model/split_cases.json`): the clock of a split; the
  readings S1 to S7 (what any player knows); what followed each answer by the size of the split, as it fell; how the answer moves between the reads;
  and like spots (section E: matched on `SPLIT_VARS`, R-566 and R-568; each answer against the commonest at the same spot, then the test on unseen
  matches with the same test on the 60 s before; section F, `split_factors`: what matching the split or more is worth against fewer, by what the
  defending team can see, R-568: where to look, never advice). The answer is the first answer, read 20 s after the split is told and again at 40 s
  (R-567), in the names of R-566 with "no answer" told apart (R-569: a defender on his way, there within 20 s more, and nobody coming; told from what
  the defending team did alone) (`SPLIT_ANSWERS`). No row of the report is advice until the held-out test shows a gain for that size of split: say so whenever it is
  shown to him. The range of an answer's worth at a spot is the range at one spot: never narrow it by drawing matches again over spots, which share
  their nearest cases. Never ask for `_flag_rows` or `run_starts` from inside `split_plays`: it is entered while `run_starts` is being built (the part-carries),
  and the half-built runs are kept (2026-11-21: 30 flag plays moved; `runner_out` is put on the record in `plays`). After any change to the record
  compare the development set's plays with the run before, the keys `split` and `at_told` left out: nothing may differ. The split's damage against NPCs is not measured (`Moments._props`); players who res at the base onto a split are read as
  a collapse (to separate before the base res is judged against collapses). The other half, the main fight while a split is out (R-570): every numbers play carries `track.splits`, at each second of
  `NUMBERS_TRACK_S` [players on a split of ours, their defenders on it, players on a split of theirs, our defenders on it], from `M._split_at`
  (`jobs._numbers_at`; no play changes). `cases.py main-fight <plays file>` (report `data/model/main_fight_cases.json`) reads the numbers rows "from
  a split elsewhere" in four scenarios (up or down at the main fight; their split in our base or ours out; a split of each team out at once and
  rows with no told split on the ground are set aside): the readings M1 to M6, the trade (the side up at the main fight against the side down, with
  the same comparison on the 60 s before), what followed each call as it fell, like spots and the test on unseen matches. The call is read 20 s in
  (`_main_call`): a change to a split already there first (collapse on it, a defender pulled back, more sent, players brought back; a player who died
  there is no call, R-571), else his calls of R-551 (`_num_call`). No more matches are trained for either half until the engine is ready (R-570): never propose it again as the next step. The split's account for the match report (its sentences, round 1): section 24, last item.

### 24. The kinds that follow: pushes, holds, base res, opening, hand-offs
- The kinds that follow (R-572), on the branch. The push flagger, flagger pushed, pinned, base res and opening plays carry
  `at_told` (the position they are told at, the fixed 60, 90 and 180 s record and the 60 s before, as on a split; set in
  `jobs.plays`, `AT_TOLD_KINDS`; it changes no play, and the development set's plays must be the same but for that key); a
  base res play carries `res` (attackers, defenders, coming back, who stayed) and an opening play `open` (players to the
  stand, on a split, back at home, waiting for the next flag). Stage 1 of each is a report in `cases.py`, kept with
  `--json`: `pushes` (`push_cases.json`: who pushes, where the flagger was, the readings U1 to U5, and what followed as it
  fell by who pushes and whether his team sent help), `held` (`held_cases.json`: a team held in its base, by how the hold
  ended and the players alive when it began, H1 to H5), `res` (`res_cases.json`: stayed through the base res or left
  before it, B1 to B6, and the stays by the health of the players in the base as the res lands) and `opening`
  (`opening_cases.json`: set out by his four points, R-590, N1 to N14). Help sent, the break-out, staying against leaving
  and who wins mark the spot and are never read as causes (staying against leaving is not one of his truths, R-534). He
  has passed the general tables of pushes and holds (stage 2, R-588); like spots and the test on unseen matches are not
  begun for any of the four. From his answers of 2026-11-22: a one-player push is read on their runs (`their_runs`,
  section D of `pushes`: who pushed their flagger and whether the pushing team sent a runner of its own, each set level
  on the flag lead held, since a team ahead loses lead as their flag gets in whatever it does; a reading, never advice).
  The danger of a base res is dying to it (R-589): a stay carries `res.health`, `low`, `inside` and `pit_npcs` (energy is
  not in the replay; `RES_LOW_HP` in `jobs.py` and `RES_LOW` in `cases.py` are Claude's drafts and no play reads them),
  and "base" is not made smaller until he says where the line goes. The opening play carries what the other team showed
  (`open.their`, `their_flag`, `their_first_cap`), the line of the first carrier (`beside.flag.line`, `common.line`) and
  the record 5 and 8 minutes from the gates (`open.later`, `OPEN_LATER_S`, R-599, with what the price of a position reads). The hand-off and the flag
  returned (R-620 to R-625): `jobs.flag_hands`, a record kept beside the plays as `flag_cost[rid].flag_hands` (it tells no
  play and changes none): `lives`, one a flag life (who ran it and of which line, every carrier, when it first stood in
  hand at the stand and on whom, how long it was held and by whom, how it ended, the position at the pickup and at the
  start of a hold), and `put_downs`, one a carry that ended on the ground (who and of which line, dead or not, where, the
  living enemy players within an aggro bubble of it, `enemy_near`, R-623, and what became of it: a team mate took it up,
  its carrier took it up again, returned, left lying). A flag goes back only when an enemy player picks it up (R-622).
  The second of a return is gvg.report's flag object at the spawn (R-481, `Moments.flag_backs`): the put-down carries
  `return_by_s`, the seconds from the put-down to the return, `returned_by`, and `returned_soon` (back within 15 s,
  `RETURN_SOON_S`, his window, R-629); `first_enemy_s`, the first enemy to stand on it, is kept beside them. A hand-off (`handoff`) is a living player putting the flag down with a team mate within an aggro
  bubble of it (his reading of the word, R-630), read before the result. `cases.py handoff <plays file>` (report
  `data/model/handoff_cases.json`): A, the record, with X1 and X2 (in range a flag is returned more often: both hold);
  B, a hand-off returned against a flag that lay and was returned later (R-626, "contested v uncontested"), and what
  a returned hand-off costs in flags against one a team mate took up in the same range (a third of a flag a minute
  on, made up by three minutes, which he has passed as the cost of one run, R-631; the two do not start level), with his truth T13 (R-629, in
  `tools/golden/truths.py`: it reads `flag_cost[rid].flag_hands`, not a play) at 1.5 and at 2 bubbles; C, his first
  point (F52), a later flag run by a frontliner with the stand held at the pickup (R-627: that is his case), run to
  the stand on him against handed on before it; D, his second
  (F53), a first flag on a frontliner at eight against seven, kept or handed on; E, his third (F54), who holds a held
  flag, the holder named by build (R-624; the groups are Claude's, and which builds are the primary defender or the flag
  runner is left to the data, R-628: do not ask him again); F, moments to look at. How a flag is carried follows the spot a team is in:
  none of it is advice. D and E are under the floor at 564 matches. A team held in its base is no decision family and
  is read as execution with the measurements of R-572 (R-619, R-621): no stage 3 for it. What the held team heals, its
  NPCs or its players, mostly follows what the holders hit (R-658): a reaction, never a call or a fix; a hold is to be
  told with what the holders went for, NPCs or players (not built).
  After any change to these records compare the plays with the run before, `open`, `res` and `beside.flag.line` left
  out: nothing may differ (`flag_hands` is in `flag_cost`, not in the plays).
  From his answers of 2026-11-22 and 23 (R-591 to R-614), as built now.
  The base res is a call only in the danger zone (R-592, R-609, R-610, R-614): the main team, three or more of it in their
  base, with his three factors on 20 s before the res: half or more of them past their res shrine, two or more enemy NPCs
  hitting them, and 300 or more damage a player in the minute before, hits and degen (`RES_WORN`, his number, R-676; 250 on hits alone before it, R-615). One
  reading, in the engine: `jobs._res_stand` (`marks`, `danger`), on every base res play as `res.early` (20 s before, when
  staying or leaving is still the team's) and `res.at_res`, and on the res spots. Low health is not a factor (R-602). Every
  other base res is context with no call (`jobs._res_context`: `clear` false, `unclear` saying which part of the danger spot
  is missing, R-488); the Classic base res rows outside the zone check that in the key, his words under `later` (R-614,
  R-615: 18 of his 25). The call carries his two factors (R-616, amending R-613: `jobs.res_factors`, `res.factors`, said on
  the row): morale `RES_MORALE_BEHIND` (30, confirmed by him) or more under theirs over the eight, and the stand not held;
  `against` counts the two, and the res of 12:00 or later is kept as `late` and counts for nothing. No verdict is built and
  none is to be (R-617): whether a stay there is a mistake is not known, his assumption is that staying is usually correct,
  and what the engine says is the sentence (`cases.res_sentence`, kept as `danger.calls[].sentence`): the chance of winning
  the team had, what stood against the stay, the deaths it took and the points it lost or gained. Never tell him a stay
  was a mistake or the right call. The chance of winning and health are not factors of the call (R-613), though like
  spots are still set level on them. `cases.py res` (`danger_report`): D, where the danger zone is, with his eight games
  (`HIS_RES`; Men v BcS 6:00 and DUM v ohno 8:00 are outside it and stay out, R-618: never an exception for them; hook v
  Men 6:00 is left as read, R-607); E, the two factors, each and together, with the clock beside them (`his_factors`, E1 to
  E10); F, what a death costs there (`death_cost`: as it fell by how many died, raw and set level on where the team
  started, and as the price of a position reads one more death, a kill and a pit NPC at that position); G, what else
  separates the stays that take deaths (thirds of the zone's own stays, D1 to D8); H, like spots among the stays with the
  test on unseen matches (T1 to T3), set against holding what the team had, since almost nobody falls out
  (`jobs.res_spots`, the record 40 s before the res kept beside the plays in `flag_cost[rid]`, R-601, R-605; the prices
  are not fitted on it); I, every danger zone base res as its sentence (`danger.calls` in the report's file). On
  2026-11-23, at 250, 156 stays: T1 to T3 are not clear, and the factors' groups are under the floor of 30 (27 stays with
  one or both against). A fitted input needs 20 events each (SPEC 5, rule 3): 27 stays with a death carry one at most.
  The opening is set out on his seven decisions (R-611; `cases.py opening`): from the gates (`GATES`), the first flag and on
  whom, cap or hold at the stand, hand the flag on, send a player back before a cap (`open.next`), a split in the first
  3:00, and a flag against none. Each is judged on flags and kills first, then the boosts and the chance of winning at 5:00
  and 8:00, with the NPCs (R-596, R-599), from the side of the team that makes it and set level on strength alone, since an
  opening has no minute before it (`_open_cmp`; under the floor a call is shown as it fell); like spots and the unseen test
  where teams divide (`_open_scenario`, `OPEN_VARS`). Who caps first, and whether anybody caps, is what two teams' choices
  come to and is never a call (R-608): N1 to N4 only say what follows it. In control of the stand is having the flag stand
  captured (R-604): a hold by a team that has capped is the flag in hand (R-553), not the opening's. Tried and taken out at
  his word, never to be built again: a team "having the stand" because its main team stands nearer it; and the first-flag
  holds told by what the other team's flag did meanwhile. A difference between two calls counts the opponents among the
  others, who lose what the callers gain: say so whenever a size is quoted. The usual split response is the player other
  than a monk a guild most often sends first, the match's runners left out (R-593, R-598, `usual_responder(D,
  monks=False)`). Pushing the flagger is a decision of its own and no answer to their run (R-591), and no family (R-597):
  its readings (`cases.py pushes`, section E, his five questions on `their_runs`) stay a report. No verdict of any of
  these is advice.
- **The opening's "hand it on or keep it", the reading checked (2026-11-30, `round1-reading`; nothing changed).** It is the one held-out test that read
  worse on the last Train batch (at 8:00: -10.2 points, 90% range -19.5 to -1.3, 92 openings), so the reading was checked before a card is built on
  it. A first flag is "handed on" where more than one player carried it once the gates were open (`jobs.py`, the opening's `flag.by`; `cases.py`
  `handed`). Development set: 132 first flags came up with the team in 72 matches; 48 are handed on, 84 kept. Of the 48, 42 are a hand-off as R-580
  reads one (`Moments.handed_on`: taken up within HANDOFF_GAP_S, or never left); none is a carrier dying with it; every one is before the team's own
  first cap, the middle one 17 s in. Six are a flag put down and taken up later: four within 11 s (OG v cope, cope's Hammer to the AoB Derv, 10.7 s),
  and two that are no decision to hand it on: Men v Crew, Men's flag put down by the AoB Derv at 0:22 and taken up by the 8 Monk at 1:23; Team v BcS,
  BcS's put down by the Mesmer at 0:13 and taken up by the Water Ele at 0:41. So the reading holds (2 of 48 doubtful) and is not what makes the test
  read worse. What is left is the question itself: a choice made 17 s in, priced 8 minutes on, by teams whose builds differ with the choice (a
  frontliner bringing it up means to cap first with a player back). A reading, not advice; for the Sentences lane before any card.
- **The base res is not on the two-minute mark of the stored clock in every match (found 2026-11-30 while reading resurrections; R-907: counted on
  every match at round 1's trial, the fix on round 2's list).** The dead who come back with no resurrection skill cast on them do so at the same point
  of the two minutes within a match: 1 or 2 s before the mark, or on it, in 78 of the development set's 81 matches with such a return, and 13, 12 and
  10 s before it in three (Men v Apes 149fbdc6, 옷옷옷옷 v Men 36a65ac6, QenK v Fun 7ff01864, a game kept as a test only). His word: no fault of the
  engine, the clock diverges like this in matches he has reviewed, and an offset for those matches may be all it needs. Until then every reading on
  `RES_EVERY` (the base res plays, `res_spots`, `LEAVE_RES_S`, a state's `res_in`) is that far out in them. **Built for the count**
  (`execution.res_clock`, `_back`; each match's `res_clock` beside its plays): `n` the returns at a base res (no resurrection skill: `raised` None),
  `phase` the middle of their seconds against the nearest mark, `away` those more than RES_CLOCK_OFF_S (3 s) from that middle; `moments.py all` ends
  with one line naming every match 3 s or more off the mark. On the set: 81 matches, 3 off as above, 6 returns in 6 matches away from their own
  match's res (something the record does not show brought him back). Nothing reads it: against the read before, the plays and the moments are the
  same and `res_clock` is the one key beside them that differs. The offset itself is round 2's, named on its list.
- The accounts (round 1 of `docs/PLAN.md`, R-903; the Sentences lane, branch `round1-sentences`, 2026-11-30): a split
  and its answer, the opening and a push on a flagger put into sentences for the match report, each with the chance of
  winning before and after. `cases.py accounts <plays file> [f1 | <report id>] [--json <out>]` prints them for the
  graded games or one match; the exporter calls `cases.accounts(D, M, B)` (its docstring names every field of a
  record). They read `split_cases`, `push_cases` and `opening_cases` as the reports do and change no play, case or
  price: after any change here, `cases.py splits`, `pushes`, `opening` and `cards` must print what they printed before
  (checked on the development set: the same to the byte).
  A split is one account, told once for both teams, with the chance of the team it is sent against (the answer is
  theirs): its name, players and clock from the splitting team's first play and the split record; the spot (what
  `SPLIT_VARS` holds that a player would say); the answer 20 and 40 s in, in his names (R-566, R-569), with the numbers
  it is read from; the split itself from its record (each stretch by the numbers it had for longest, NPCs of the pit
  and outside it, Lord damage, deaths on it and among its defenders, how many players it held and for how long,
  `_held_on`); what followed over the whole map 180 s on; the price line; and its similar spots, each answer at the
  same position as the flag cards read theirs (`Scenario.read`, by the size on their ground 20 s in). The test on
  unseen matches (`advice_test` at 180 s, a size at a time) is said only beside a reading, and a gain counts only where
  the same test on the 60 s before is level. A push team and its defence team (R-487) is no split and has no account.
  A push on a flagger is told from the pushers' side: who pushed whom, the help sent, what became of the flag against
  the hall's usual run, what followed. No verdict and no like spots (R-591, R-597); Shadow of Haste runs are set aside
  (R-456). Its end is the end of that flag's run, as the play has it.
  The opening is one account a match: the engine's one description (R-520), what stood at 3:00, 5:00 and 8:00, and
  the first team's chance from 0:00. No verdict (R-608), and nothing is built on "hand it on or keep it" until the
  Reading lane has read it again.
  The price line (`_move_parts`, his concern of R-904): the stand-in is a logistic of seven quantities, so between two
  positions each quantity's share of the change is its step on the model's scale times the one slope that takes the
  whole step to the whole change; the shares add up to the change exactly, and a run stops if they do not (R-460).
  `still` is none of its quantities changing; a price near 0 or 100 can hardly move though they did, and that is said
  apart. On the win model's prices (`--prices model`) there are no parts and no price line.
  Section 2 of the report, how far the stand-in moved on every split and push of the run: the size of its change 60,
  90 and 180 s on beside any window of that length of the same matches (`_series_moves`, from the position kept
  every 10 s); what its moves were made of; and which way it moved by what the moment itself did, with the 60 s
  before beside it. On the development set (79 counted matches, 411 splits, 183 pushes): 180 s on the middle move is
  5.4 points over any window, 5.0 on a split and 4.9 on a push, and a split that took and lost nothing moves it 4.8;
  under one point 17%, 16% and 17%. Flags are in 93% of a split's moves (4.1 points on average), death penalty in
  78% (4.0), boosts in 35% (2.1), pit NPCs in 54% (1.1). For the team a split is sent against: +3.2 (-0.2 to +6.7,
  not clear) where the split took a pit NPC in those 180 s, +6.1 (+4.1 to +8.4) where it took none and lost a
  player, +1.6 (-0.3 to +3.9) where nobody died on it. For the team that pushes: +4.6 (+0.4 to +8.4) where the flag
  was stopped, -4.0 (-6.8 to -1.7) where it got in less than 30% late. As it reads there: the stand-in does not see
  a split or a push as such (their windows move it no more than any window does); it prices what happened over the
  whole map in those seconds, registers a split's deaths and a stopped flag, and does not show a pit NPC taken as a
  loss to the team that lost it. The full set is read at round 1's checkpoint; none of it is advice.
  A split as a trade (his reading of 2026-11-30, 14:29, to the question whether a team that loses a pit NPC to a
  split is on average no worse off: "It does not match my sense of the game in the aspect that it is very
  generalized. It depends who splits, for how long, who defends"; a split 3 v 2 he expects to take NPCs or kills "at
  the cost of flags/deaths elsewhere"; for 3 v 3 "a truly optimal split would be one that takes NPCs/kills whilst
  losing nothing (e.g. flags, boosts, deaths) elsewhere"; his words are tactics line `S42`; no ruling number was
  taken on this lane's branch, the register being open on other branches). Built as `_trade`, the account's trade
  line and section 3 of the report, from the side of the team that sends the split, inside the 180 s the chance is
  read over: the numbers on it 20 s in (nobody on it, up on its defenders, even, outnumbered), what it took and
  lost on the split, and what each team lost away from it (deaths that are neither the split's nor its
  defenders', the flag lead, boosts); "took and lost nothing away" is an NPC or a kill with no death away, the flag
  lead not down `TRADE_FLAGS` (0.35) or more and no more boosts to the other team. On the development set, two or
  more on their ground: up on its defenders (107 splits, 46 matches) took an NPC or a kill in 57% (a pit NPC in
  28%), lost one on it in 31%, deaths away 0.83 of its own to 0.93 of theirs, flags +0.05, took and lost nothing
  away 22%, win points -1.3 (-4.6 to +1.6); even (75, 34): 45% (13%), 16%, 0.55 to 0.79, flags -0.28, 17%, -2.7
  (-6.0 to +0.2); outnumbered (35, 26): 31%, 40% lost one, +1.5 (-1.7 to +5.7). As it reads there: a split a
  player up does take more than an even one, as he expects; the cost elsewhere he expects of it does not show on
  average, and it is the even split that is behind on flags. A description on 79 matches, set level on nothing
  (who splits, and into what, follows the spot): the full set at the checkpoint, and no verdict is built on it.
  Claude's drafts, his to overrule: `ACCT_H` 180 s, as the flag cards (60 and 90 s ride along on the record);
  `MOVE_MIN` 0.05 (a smaller share is not said); `QUIET` one point; `ALONG_MAX` six stretches said one by one; the
  morale note said short on every account. Not built here (other lanes' files): the page is the Report lane's. Since round 1's
  checkpoint (2026-11-30, `round1`) `accounts` is a report of `tools/golden/families.sh` (`accounts:accounts:account_cases`,
  after `handoff`; group c of the workflow's reports; 15 s on the development set): a run that cannot tell them fails (R-460). Their words get the round's one pass, and the readability test, at the checkpoint.

### 25. The Lord push and Lord damage
- The Lord push and Lord damage (R-632, R-633). Lord damage is gvg.report's to say, everywhere: what decides 28:00 is
  aggressiveness, and raw damage matters only for killing the Lord. gvg.report's own record
  (`summary.objectives.guild_lord_damage`: team scores with `lord_damage_equivalent`, every hit, heal and effect on a
  Lord by the second with Entourage and the Amulet's limit, the pit NPCs' deaths, each Lord's health once a second) is
  dropped by the trim, which keeps only each Lord's total (`lords[].taken`, flux damage in it); it leaves life steal
  out, and the engine's sum of the recorded hits (`Moments.lord_hits`) does not. Aggressiveness (R-634) is each point
  of damage to the enemy Lord, 30 for an attack missed through Blind, less 50 for an enchantment or weapon spell on a
  team's own Lord, 300 with Entourage up; it rebuilds exactly from the record's event list, a hit counted for the team
  that dealt it (source "map" is the flux, nobody's). gvg.report's record also scores each Blind put on the enemy Lord at
  30 for the team that put it there (events of kind `condition`; 176 of them in 53 of the 658 matches): with it every
  team score rebuilds. Built on the branch (2026-11-24): the record is in the file beside each replay and the engine
  reads it, `Moments.lord_record()` (`extras.LordRecord`: `hits`, `damage`, `aggressiveness`, `health`). Every Lord
  damage figure is gvg.report's (`on_lord`, the split's `lord_damage`, the Lord play and the Lord line, the end
  record's `lord_damage_by`); each position carries both teams' aggressiveness (`aggr` in `consequence`, R-634) and each
  Lord's health as gvg.report estimates it (`lord`, in place of the health rebuilt by `lord.py`), and the price of a
  position reads both (R-635: `cases.position`, the seventh price "aggressiveness lead (per 500)"; one price for the
  whole match though the lead decides only at the end, a stand-in until the win model takes the prices' place). Who is
  on a Lord and when stays read from the replay's own hits (`Moments.lord_hits`, the count of hits behind `aim`), as
  who is in which fight is (R-655). A team whose Lord damage the observer did not see keeps its blank
  (`Moments.lord_unseen`). `data/model/lord_gvg.json` and `review.py lord-record` are no longer needed (for the
  clean-up, R-398). Never give him the health rebuilt by `lord.py` as gvg.report's. A fetch downloads about 180 MB of
  replay and 65 to 110 MB of summary a match, and gvg.report serves no smaller Lord damage payload. Picked Lord pushes
  are marked on the site, Model > Game review, the view "Lord push" (`review.js`; rows `data/model/lord_rows.json`,
  written on the branch by `tools/golden/review.py lord <main>/data/model/lord_rows.json <report id>:<m:ss> ... --gvg
  <main>/data/model/lord_gvg.json`, which reads the matches itself; his marks `data/model/lord_row_marks.json`, to be
  filed as set p4 of the key). Never put Lord push rows to him in the chat for marking, and never write the rows
  again over rows he has marked without saying so.
  **The Lord push as built** (round 12, item 7, jobs L4, L5, L7; on main 18 December, dd6c01c0; R-1184 to R-1187, R-1212, R-1239;
  `jobs.lord_push`, `jobs.lord_plays`). At most one a game: the play for 28:00, one play of both teams, told once as a row a team with
  the same sentence, start and end (R-640; "28" is the end of the match, not the clock, R-642). Read over `Moments.end_play`'s stretch,
  from 20:00 (`END_LOOK_FROM`) to the Lord's death or the match's end (none in a match over before 21:00; R-653's 25:00 line is not read,
  R-1184), on `lordfacts.settled`'s sent and kept: a player is sent when his last going into the other base is still on, or ended by his
  death there or on his way (R-1187). A team has a send when two or more of its players are settled as sent (`LORD_PUSH_SENT`, R-1239:
  one player in the other base is the play he is in) and one of them set out inside the stretch (one already out as it began is no send,
  R-1185); in a match ended by a Lord kill, one who set out less than JOIN_S before the kill is not yet sent.
  - Match to its end: a Lord push when either team sends (keeping all eight is a choice inside it: hold v OG, https://tolkano.com/match/1790539544338512).
    A Lord killed: a push when the team that lost its Lord has a send and the killers have two or more sent; a Lord who dies while his team
    is at home or dead is the result of the play that beat them (R-1185). `why` on the end record says why a game has none.
  - Start: the later team's middle set-out of its sent that count (both have chosen; loose, never tested to the second, R-1212); `by` the
    earlier team. Then the choices can change inside the one play (R-1187): the start walks back to any send of two or more, ended still out
    or by death, that set out before the play's first player and was still in the other base when he set out; kept as `beside.earlier`
    {by, sent, their_kept, middle}. Team v hook (https://tolkano.com/match/1792005977599357): hook's eight from 22:47 (ours; 22:36 on Tolkano), Team keeping
    eight, then after the wipe Team's eight from 25:43. The walk moves only to a send set out before the edge (a first build stood still).
  - There is no Lord line and no push on the Lord before it (R-1187 withdraws R-644's and R-650's lines): a team on a Lord earlier is told as
    the play its players are in, which gets the Lord damage and the kill (section 68). `aim`: "killing the defenders" where more of the send's
    hits in their base land on players than on the Lord (Crew v cope 24:44), else "the kill" where it kills him (ohno v Book 25:04), else
    "Lord damage". `lordfacts.push_facts` is stored on both rows as `lord_push` (`jobs.lord_push_facts`, in `moments.match_records`).
  - His games, all holding: Crew v cope 24:28, hold v RACK 24:43, Team v hook, HC v Men 21:16, Dz v Crew 21:42 ("genuine lord push",
    https://tolkano.com/match/1792704780630869), cope v Men, BcS v hook (Meditation), Apes v BcS, ohno v Book, hold v Dz 26:15, hold v OG, OG v cope; none in
    cope v hold, hdm v One, BcS v hook (Weeping Stone) (R-1238), Book v Crew (https://tolkano.com/match/1791497697865084) and Book v hook (Meditation) (R-1239),
    hdm v 옷옷옷옷 ("that reading is fine"); Book v Apes 22:46 and xxx v NwAy 20:53 are pushes (R-1239); Men v hold 20:14 either way.
  - Checks: 50342487074 (L5): 7,152 plays to 7,176, 34 Lord rows gone and 58 new, 30 Lord pushes; no flag, opening or first-flag play changed.
    50412285437 (L7): only Team v hook's Lord play moves. The key holds his rows of 18 December (set g2 for the seven games he ruled in words,
    91915ed7); the gate passes with the three owed rows. The three pit figures stand as job L measured them (P9 +2.0, P10 not clear, P11 -36;
    R-873), not measured again inside the stored push.
  The end record (`moments.py <report id> end`, kept beside the plays as `flag_cost[rid].end_play`) still reads each player sent, kept or
  in the field at the end of play, and now carries `lord_push` (start, by, why). After a change compare the plays with the run before, each
  id without its running number (a play's id ends in its place in the match, which moves when a Lord play comes or goes). Rows of the play
  for the page are written by `endplay.py rows <main>/data/model/lord_rows.json <report id>=<why picked>` (ids `e:<report>-end`, added and
  never rewritten). The p4 games are in the development set. A check in the key may read a record kept beside the plays (`"record":
  "end_play"`, dotted names). The Lord play of 2026-11-23 (R-640 to R-646, R-650 to R-654: the Lord lines) is in git history before dd6c01c0.

### 26. What each prot did, degen and interrupt attempts (summary data)
- What each prot did, degen and interrupt attempts (R-636 to R-639). Not built: at the next rebuild, with R-481 and R-632, GvG Info keeps from gvg.report's
  summary, in its own file a match (filled from the summary; only summaries are fetched again, not replays): per skill
  blocks, knockdowns prevented, overhealing and Divine Favor apart; healing and prevented by target for healing and prot
  skills (the Lord too); what each player received from each ally by skill; the enchantments on each Lord; and for every
  death and spike save the healing and prevention by source and skill, the prots up, knockdowns and interrupts on the
  target, blocks, health at the start and end and condition uptime. Crits and cast timing stay out (the event log has the
  timing). Blocks and knockdowns prevented are gvg.report's estimates, per caster and skill, with no time or target.
  Who stripped which enchantment is read from our replays, never from gvg.report's `removed_by_*` (in reports read
  from early November 2026 only; a check there): a strip's cast start naming its target, the stripper's next cast
  finish, and an enchantment on that target ending within 0.4 s of it (R-637; Gaze of Contempt takes every one that ends).
  Degen and regen too (R-638): degen dealt and taken by each player net of regen, regen received, degen by condition and
  source skill, and in deaths and spike saves the regen and degen on the target, Deep Wound and the pressure split; the
  engine's degen (`pressure.py`) then reads gvg.report's figures, since the replays record degen as no damage and most
  burning in them has no caster.
  Interrupt attempts too (R-639): every targeted interrupt attempt, hit or missed, with its target, and likely fake
  casts by player; until then only landed interrupts are kept, and forensics and `pressure.py` read the attempts once kept.
  Degen in every damage figure (R-649): once R-638 is built, NPC damage accounts for degen and so does every other
  place damage shows up; the list of places is in the ruling (NPC damage by kind of bar, the execution measures,
  the danger zone's damage line of R-615, which is put to him again on the new figure, the aim of a Lord push, the
  death accounts and nodes). Amounts take degen in; who is in which fight, a stand-off and who killed a player
  stay read from hits and casts (R-655). Degen on NPCs and on a Lord is read from gvg.report too (R-661, in place of the
  estimate of R-657): its summary credits it to the player, the condition, the skill and the target, as totals for the
  match with no time (the `targets` rows of list `d` in the file beside each replay), so it is shared out over the
  stretches a player is on an NPC. The engine is to read gvg.report's energy estimate (R-664, turning R-662 round and in place of R-177): not built; where it bears (pressure, the boost clock, the base res, execution, the death accounts) is listed in the ruling and gone through with him first.

### 27. The measurements of R-572: execution, NPC damage, pair rule, split at all, stake
- The measurements of R-572, on the branch (built 2026-11-23; each is a record or a report and moves no play: after any
  change to them compare the plays with the run before, the key `npc` left out wherever it stands).
  Execution, both teams by the same measures (2.12, R-299): `execution.py`. Over the whole play (R-710, 2026-11-24;
  it was the first 20 s before; a hold keeps its first 20 s as `first`, for R-621) of every play, the players the play names (`who`), else the team's main team, and the enemy players in the same
  fight as one of them (`Moments.linked`): `MEASURES`, each with the direction a player expects and its words (damage a
  living player, damage against the roles' usual, the share on their backline monks, the share on the one player hit
  most, spikes, interrupts, knockdowns, disables, cast prevention, degen, kiting, baits, useful and wasted strips, time
  their attackers spent Blind, hexes kept up and removed, damage on their NPCs, healing of our own, and the three
  measures of a team's own care named below). Kept beside the
  plays as `flag_cost[rid].execution`, one entry a play id with `own` and `their`; `python3 execution.py <report id>
  [m:ss]` prints a match. It reads `pressure.py` and the event layer, so the first run over every match builds those
  (about 3 s a match). `cases.py execution <plays file>` (report `data/model/execution_cases.json`): A, the record and
  what each kind of play is placed against (`bench`, `exec_place`: low, usual or high among plays of the same kind);
  B, each measure against what followed (the upper third of plays against the lower), with the same comparison on the
  60 s before and how far apart the two groups already stood; D, a team held in its base (R-621: the first 20 s of a
  hold against what the team then loses, only between holds alike in players down, the base res clock and pit NPCs
  already lost). The enemy's execution is scored and never offered as a fix (R-299); a measure that tells the minute
  before marks the situation, one against the expected direction is likely a reaction (SPEC 5, rules 4 and 4c); a
  clear line is a place to look, never a finding or advice. Execution said on a row in words: `cases.exec_sentence`
  (`cases.py execution-say <plays file> <report id> [m:ss]`): for the team making the play and, apart, the enemy it
  meets, the measures that stand out among plays of the same kind (`exec_out`: outside nine plays in ten, where
  `exec_place` reads the outer quarters), each with its value and what the middle half of such plays had; what stood
  out, never why, and no verdict. It is on no page yet. The team's own care is read with `forensics.py` on the
  play's window (2026-11-23): casts started into a ready interrupt (`into_ready`), attacks made while Blind
  (`blind_attacks`: Blind is named in few replays, about one side in a hundred, so it says little until the
  rebuild) and the share of damage taken off a shield set while not casting (`off_shield`). A boost play (no 60 s
  record) and the later stretches of a split (no position) are not in the report.
  NPC damage by kind of bar (R-433): `npcpower.py`. `bar_class` is the rough class (a warrior by weapon, an
  elementalist by attunement, a monk by whether he heals, else the profession); `python3 npcpower.py bench` writes
  `data/benchmarks/npc_damage.json` over every match that counts (run it again at a checkpoint when matches are added;
  about 15 s): the damage a second one player of a class adds to a group that is on a kind of NPC (he is in the group
  for the whole stretch whether he hits or not: a monk on a split adds almost nothing), and the damage it takes to kill
  one. `Moments._props` carries it as `npc` on every group; the like spots of a split are matched on it (its damage
  a second on archers, knights and the Bodyguard, in `SPLIT_VARS`, 2026-11-23); no play reads it.
  The pair rule (2.13): `model.steady_pairs`, run by `cache.py warm` before the cap tests: the `SCREEN_TOP` strongest
  pairs are screened on each half of the matches (halved by `cache.fold_of`), on what team strength and each
  variable's own curve leave, and only a pair in both lists enters the win model, the same pairs in every fit of the
  run (`steady_pairs` in `cap_choices.json`; his `interaction` and `no_interaction` corrections still act). Until the
  choice exists a fit picks its own eight and says so. It was tried on made-up data only: read its first real choice
  and the held-out score at the rebuild.
  The decision to split at all (R-558), stage 1: `jobs.split_ticks` (kept beside the plays as
  `flag_cost[rid].split_ticks`: every 30 s from 1:00, a team with six or more alive and no split of its own out, his
  definition of the old kind, SPEC 6; the position, the fixed record, and the split it sends in the next 30 s, read
  from the split records of the plays) and `cases.py split-at-all <plays file>` (report
  `data/model/split_at_all_cases.json`): what is sent, when teams send one, as it fell by the chance of winning stood
  at, and a split against none from the same standing with the 60 s before. Stages 2 to 4 wait for matches (R-570).
  What is at stake (R-509): `tools/golden/stake.py <plays file> --key <main key>` tests length, damage traded, players
  met and what followed against his grades, each game from the others. On thirteen games nothing tells his Weak and No
  decision rows apart (only 10 of them are still read by the engine): nothing is added to the confidence band, and
  none is to be guessed. Run it again when more games are graded.

### 28. A numbers advantage from kills is not a family
- A numbers advantage from kills is not a decision family (R-557: the team up keeps killing and follows the team down,
  whose own choices read as near forced; the numbers that are decisions are those a team chose to make, a runner, a
  split or a collapse). Its cards are not marked and its view is off the page (the `ADVICE.numbers` entry in
  `review.js` stays for the split family to copy); do not put numbers cards to him again. The res (how soon it is
  tried, what stops it), giving ground a player down and fights in general are on the execution list. What was built
  stays and is described next, for the split family and for execution to use.

### 29. The numbers record
- The numbers record (R-550 to R-556), on the branch. Scope as built: numbers at
  the main fight from kills, a runner away and players on their way; the main fight while a split is out waits for the
  split family. Every numbers play carries `state`, `after`, `before`, a `clock` (when the numbers arose and ended,
  the base res, each side's dead, every res in the fight over three minutes: `jobs._hard_res`, a dead player alive
  again more than 3 s off the base res; a res that gets off ends an advantage from kills, R-552) and a `track` (each
  main team's step 0, 15, 30 and 60 s in, and a runner of ours gone): `jobs._numbers_at`, which changes no play.
  `cases.py numbers <plays file>` (report `data/model/numbers_cases.json`) is stage 1: the readings (a larger
  advantage, and one with the base res further off, kills more and lasts longer) and what followed each call, as it
  fell, then like spots and the test on unseen matches by scenario (section D), each with the same test on the 60 s
  before. `cases.py numbers-cards <plays file> f1 --site <main>/data/model/numbers_cards.json` writes the cards he
  marks on Model > Game review > Numbers advice (marks in `data/model/numbers_card_marks.json`; ids, `changed` and
  `gone` as for the flag cards; a situation he graded Weak or No decision has no card). A res that levels the fight
  ends the advantage unless that team dies again within 12 s (R-555: already how the stretches are read).
  The call is read 20 s in and told again at 60 s (R-556; `cases._num_call`), in his options (R-551: up, stay and kill, push into their base
  for NPCs, push their flagger, run a flag for a backup, fall back and reset; down, stay and fight, fall to footmen,
  retreat to the pit, trade with a split), never from the whole situation, which marks a team already winning. Never
  set cases with a res against cases without: a res comes where players are dying. A flag in hand (with
  R-553) and a double run from the sender's side get no card: identified only, judged by hypotheses (R-1207).

### 30. No new rule to answer a wrong row
- No new rule or threshold to answer a wrong row (R-465): rebuild the reading under it at the root, with his marked
  rows as the test. Who is in which fight is one reading on the branch (`Moments.linked`, `engaged_in`, `visits`; R-464),
  used by the numbers of the main fight and by a split's defenders: change it there, never beside it. His words on a
  row become checks in the review key, open until they hold; `review.py score` counts the open checks that hold now.
  Every match moment put to him carries its replay link and time: the time of the thing he is to look at (the carry,
  the death, the turn), never the start of the row it is told in (True v One, 2026-11-18: given 0:45, the row's start,
  for a carry at 1:48, he saw no pickup).

### 31. Fail loudly
- A reading which fails must fail loudly, never be turned into a blank (R-460). A blank that means "not in the replay"
  (unobserved Lord damage) stays a blank; a blank from a fault stops the run or is counted in the output, so that a
  field blank on every row is seen the same day.
- Round 9 (R9-2b): the two silent skips in `execution.deaths` (a player's death with no time, or on no team) raise.

### 32. His marks go into the review key
- His marks go into the review key the same session, with his words kept as he wrote them. An engine fault he points
  out is a check in the key, not a ruling; only his definitions and his decisions on process are rulings (R-452). A
  kind of play is used downstream only once he says the system is ready (R-496).

### 33. Game reviews by whole games
- Reviews are by whole games, one at a time (R-454, R-492), marked on the site, Model > Game review
  (`assets/js/pages/review.js`). On the branch: `tools/golden/confidence.py run <conf.json> <report id>` (the engine's
  confidence, R-497: the game read again with every draft number of the reading moved a quarter and to half and
  double, about twelve minutes a game; one band a situation, high, medium or low, fitted to his grades of the first five games on
  2026-11-17 (R-515), the fit written at the top of `confidence.py`; `confidence.py reband <file>` after a new fit), then `tools/golden/review.py export <plays file> <main>/data/model/game_reviews.json --set f1
  --part N --confidence <conf.json>` writes the rows: every situation the engine reads with its confidence, and under
  it each side's call. He grades each situation (Classic, Visible, Weak, No decision, Repeat), says whether the engine
  read a decision Correct, Partly or Incorrect with ticks for what is off and his words, marks the calls where they are
  asked for, and adds the decisions the engine did not read; saved to `data/model/game_review_marks.json` on main, which
  holds only his marks and the text of each row as he saw it. Read his marks from that file and file them in the
  review key the same session (`review.py file <id> <rows> <marks> --set f1 --key <main key>`, which prints his grades
  against the engine's confidence and the Classic rows to fix first, and writes the plain checks; then write by hand
  the checks for what a Partly or an Incorrect means). Set every result out for him in the chat (R-329). The queue is
  set f1 in `dev_set.json` (thirteen games graded: HC v Team, Men v Crew, 옷옷옷옷 v RACK, Men v RACK, Men v hold, hold v Men, HC v hdm, RACK v hdm, hold v RACK, HC v cope, as far as 9:40 and no further (R-532) 옷옷옷옷 v hdm, whose clock on the replay page runs ahead, R-527, and game 14, Dz v Team on Druid's Isle; game 6, hdm v HC, taken out unmarked, R-522, and game 13, Men v NwAy on Corrupted Isle, taken out unmarked, R-537: game 6 is not on the page or in the development set; game 13 came back on the page as game 15, R-559, and is graded, 2026-11-21; no game
  is kept hidden, R-497); pick further games from unused October and November games of top guilds, never a henchman
  game (R-476). Export the next game only when the last one is marked and its Classic faults are fixed, unless he asks
  for more at once; never fix against a game he has not marked, and never re-export a game he has marked. Games without `scheme` 2 are history, shown read only. The golden
  moments page is retired: label nothing new there; the 15 golden moments and their key stay as part one of the gate.

### 34. Documents
- Documents: SPEC.md and METHODS.md are replaced in place; the CHANGELOG gets at most ten lines per session; HANDOFF.md
  stays under 80 lines below its "Start a new chat" block, which every rewrite keeps at the top. Don't write session narrative into any other file.
- **Cheaper reads (R-871; ruled 2026-11-29, nothing built).** Opus drafts into `docs/opus/`, Fable checks and puts in place; no document is
  changed in place before the check. In this order (the first pays on every chat); none waits on the trial or the merge, none touches the branch:
  1. **`CLAUDE.md` short**: at most 8,000 characters (23,753 on 2026-11-29; it is loaded once for each checkout a chat opens). Stays: the two
     lines at its head, every line of "Working rules for the analysis engine", the writing rule of R-329, the list of the engine's documents at
     one line each, "Rules", "Working alongside Opus", "Layout". Moves word for word to a new `docs/DATA_REFERENCE.md`, named in `CLAUDE.md` in
     one line which says what it holds: the rest of "Answering questions" (the skill and match data fields, gvg.report, the replays and their
     extras, the old engine's tools, schedule, builds, runes, people, tracking, the cache). The index of these notes moves to the head of this
     file (a chat lists it: `grep -n "^### " docs/ENGINE_NOTES.md`). The lines on `knowledge/` are reworded for R-873 in the same draft. Check: a
     script finds every line of today's file in one of the three; the draft lists each line it rewords, and why. Drafts:
     `docs/opus/claude-md-draft.md`, `docs/opus/data-reference-draft.md`.
  2. **The register's long lines**: the 35 rulings over 1,500 characters (70,080 characters between them): R-416, R-417, R-421, R-492, R-505,
     R-512, R-535, R-536, R-557, R-562, R-573, R-575, R-576, R-579, R-580, R-583, R-590, R-591, R-595, R-596, R-601, R-610, R-620, R-625,
     R-626, R-632, R-636, R-638, R-640, R-646, R-649, R-667, R-791, R-804, R-835. A line keeps what he ruled, his words and every quote, the
     date, the figures put to him, and its marks (amended by, withdrawn by, settles); it ends "(Built: notes, section N.)". What is cut (how it
     was built, the counts found while building, commits, tests) goes word for word to that reading's section here, unless the section says the
     same already. No ruling is renumbered and no quote changed. Draft: `docs/opus/register-draft.md`, for each ruling the line as it would
     stand, the words cut, and where they go or where they are said already.
  3. **Section 44 by reading**: `#### 44.n` headings inside the section (not files of their own: a chat finds a part with
     `grep -n "^#### 44" docs/ENGINE_NOTES.md` and reads those lines), each part at most about 16,000 characters (the section is 100,254,
     in 25 items by session), the parts in the order of the catalogue's groups in `docs/EXECUTION.md`, and at the section's head an index: for
     each part its readings, the functions and files it covers (a part is found from a function's name) and its rulings. Inside a part the
     items stay word for word and in date order, newest last, so that a later statement still stands over an earlier one; an item which
     covers several readings is cut between sentences, each piece under the item's own date and commit. Nothing is condensed or dropped in this
     pass. Check: a script finds the same sentences in the old section and the new, the headings and the repeated date heads aside. Draft:
     `docs/opus/notes-44-draft.md`, naming main's commit it was cut from; an item added to the section after that commit Fable places.
- **The Mechanics tab off the site (R-873; ruled 2026-11-29, nothing built; the site is Opus's, on main).**
  - The tab goes (`index.html`'s link, the route `#/knowledge`, `assets/js/pages/knowledge.js`, and any link to it from another page). The
    Model tab and its structure page, `knowledge/model.md`, stay as they are.
  - `knowledge/mechanics.md`, new, with a contents list: the 23 pages of the groups Character, Damage, Skills and timing, Creatures, Testing,
    Reference and Misc (health, energy, attributes, armor, conditions; damage, critical-hits, weapons, weapon-mods, caps; attack-timing,
    adrenaline, casting, defense, ranges; spirits, minions, pets; master-of-damage, test-scenarios; template-codes, skill-data-format; misc),
    each under a heading of its title, its text word for word (nine **Tested** lines among them), and the 23 files deleted. Check: a script
    finds every line of the 23 pages in the one document.
  - `knowledge/README.md`, new (GitHub shows it on the folder): each document and what it holds, and for each old page name its heading now.
  - Left as documents of their own: `tactics.md`, `match-reviews.md`, `guild-halls.md`, `gvg-rules.md`, `guild-lord.md` (the branch changes the
    last two and `lord.py` cites `guild-lord.md`: left alone they ask nothing at the merge), `model.md` and the pages a run writes.
  - `knowledge/index.json` is NOT changed on main before the merge: the branch's copy differs (the pages its runs write), the engine writes
    into it (`modelpage.py`, `behaviour.py`) and `core.js` loads it. After the merge it is cut to what the Model tab and the engine use.
  - No engine file is touched: its comments cite six old page names (`common.py` ranges.md; `execution.py` attack-timing.md and weapons.md;
    `forensics.py` armor.md, casting.md, conditions.md). They are corrected with an engine change that moves the measurement key anyway (the
    retirement at (c)); the README's list of old names serves until then.
  - At (c), with the old kinds: the old engine's measurements come off `knowledge/tactics.md` (the **Claude:** lines and figures measured by
    the old engine, such as "measured on 133 matches"); every **Denning:** line is untouched, a lesson of a match review with its match tags
    stays, and a line id (`F1`, `S18`) which a kept module or a kept card still cites is kept. He is told how many lines go, before they go.
- **SPEC.md and METHODS.md replaced before the merge (R-891, 2026-11-29; Opus's drafts of 2026-11-28, checked by Fable).** They describe the engine of
  `bundle-4`; "[until (c)]" marks what goes when the old kinds are retired. The check: every file and command named exists on the branch; every ruling
  cited is in the register and says what it is cited for (two moved: the call's 20 to 30 s is R-294, the confidence R-497); the counts against the
  third trial's files (sixty held-out tests, seventeen reports, 82 development matches). Brought up to date, the drafts being older than R-859 to R-890:
  the counting line at 6 September with three games as tests only (they said 1 September, 564 counted and 471 fitted), when the match is over, a spike
  thrown at 300, Deep Wound in the sum and its removal, one count of faults, the Sum's words, the trial as the full run, `add_batch`'s default, family
  4 as ruled, the cards' times (R-886, R-890). The two "[Fable: check]" points are settled as "at (c)": which old models stay, whether Discovery
  resumes. METHODS keeps "Answer exemplars", "Roles and positions", "Kills and timing" and "Monks, mesmers and comms" word for word (compared).
  Neither file is changed on the branch, so the merge takes main's; a `.md` is in no cache key.
- Section 44 is split into `docs/engine_notes/` and section 37 is archived there (1 December, Denning's yes on document sizes).

### 35. The readability test
- Before an engine change ships, a fresh session that has not seen the build reads `knowledge/model.md` alone and must
  be able to explain each node in GvG terms (the readability test). The same test covers anything Denning answers or
  reads a verdict on (the blind test page, a decision card): the fresh session must be able to say each option and
  each verdict as a sentence a player would use.
- After a pass of words only (the plays byte for byte), the test reads what Fable wrote to main, the rows and the cards, and no chat runs the engine
  for it: the report's file is read again only where the exporter itself changed (its death lines are the rows word for word, its cards main's cards).
  The night test of 2026-11-29 cost Opus a read of all 524 matches for a file whose words were already on main (his question, the same night).
- Round 9 (R9-5, the readability test's two gaps of round 8): the page prints the stand-in's seven weights in win
  points with their spreads, what "one unit ahead" means for the death penalty and a pit NPC, and the stand-in's own
  held-out test (`stand_in_weights`, from `flag_cases.json` `prices`); the Classic line names each failing row, owed
  or not (`classic_fails`, from `families_run.json` `key`), and says so if a run file does not name them (R-460).
- Round 10 (the fresh read of 13 December): the page's four gaps and nine smaller guesses are mended in `modelpage.py`'s words, except
  the opening's row labels (`cases.py`, the Sentences lane) and the Classic fails' "owed by" text (the owed list's). No figure rests on it.

### 36. The decision tier rebuild (REDESIGN.md)
- Retired: it named files that are gone (`usual.py`, `advice.py`, `tq.py`). The text is in `docs/engine_notes/archive.md`;
  the decision tier's design is `docs/REDESIGN.md`.

### 37. Bundle 4 on its branch: story, records, line-up, gates, stage D, jobs
- Archived (history; bundle 4 was merged into main on 2026-11-30, R-892): the body of this section is in `docs/engine_notes/archive.md`.
- The plays-file store (8 December 2026): the reports read the plays file by match and part on demand, through
  `tools/golden/plays_store.py`; how it is built and switched, section 9.

### 38. The Train batch: the read check, memory, henchman games (was "Before the next training run (R-398)")
- R-398's list (gone through with him on 2026-11-29) and "Decided by Claude in round 1" are in
  `docs/engine_notes/archive.md`. What follows is how a Train batch is run safely: the counting line, the read of
  the fetched matches for errors, the memory stops and their fixes, henchman games.

- **The counting line at 6 September, with three games kept as tests only** (R-864, R-866; `bundle-4` 0ed4b7f, 2026-11-29). `common.TRAIN_FROM`
  2026-09-06 and `PICK_FROM` 2026-09-07: every pool that asks which matches count follows (`replay_ids`, `replay_index`, `counts`; the old engine's
  `model.batches()` drops a trained match that no longer counts). 43 of the 564 go, 521 count; of the trained 475 are left (31 go, no batch is emptied).
  The three early games which hold a row he marked (`common.TESTS_ONLY`: xxx v NwAy 62c3fad6, Men v NwAy b5760ac4, QenK v Fun 7ff01864) are read by a
  full run and by the development set (`common.read_ids()`, 524), marked `tests_only` in the plays file's `matches`, and taken out by `common.counted`
  wherever the file is counted, compared or fitted: every `cases.py` report (its `load` and its five other loaders), `truths.py`. The review key, the
  digest, `compare.py` and `cases.py execution-say` read the file whole. A tests-only game missing from the store stops the run (R-460).
  `families_run.json` carries `tests_only`; the families section says "521 counted matches read and 3 games kept as tests only". Development set
  against b20a65c: plays, records and every record beside them identical on all 82 matches (the mark on three, nothing else), 323 Classic rows pass, the
  digest holds on 82, every report ran on 79 matches (every report file moves, as it must). On a full run the digest on the branch still lists the 40
  matches that left: said as "in the digest and not in this run", failing nothing. Not run here: the old engine's own stages (they need main's cache).
- **Round 1's Train batch, the first read of the fetched matches (2026-11-30, night; run 46565425221 failed and committed nothing; fixed on
  `round1-fix` at his word, R-925 to R-927).** A trial reads the counted matches alone (R-901), so the 491 matches the batch takes in were read for
  the first time by the batch itself: six of them stopped, and one report ran out of memory. The gate on a batch run held as built (notes 44, last
  item): on the 524 matches read before no play and no moment differed, 386 moved their execution records with the usual rank, 323 Classic rows
  passed and 15 truths held on 1,009 matches.
  **A hall NPC with no team in gvg.report's record** (`integrity.npc_teams`, inside `repair`; four matches stopped: Team v Men 1b957e91, hdm v Crew
  76820baf, RACK v chic 9d11070d, RJT v RACK 6f7cea8f, each when such an archer or knight died and the old analysis had no side to book it to). 15
  NPCs in 12 of the 1,012 matches (8 footmen, 5 archers, 2 knights; ten of the twelve matches are new, from 24 October on). Until now such an NPC was
  nobody's: left out of its team's pit, a roster stand-in that never dies in its place. Its team is the one the players it fought are not on (the
  players who hit it, the players it hit). Checked on the raw record (R-707), 139 matches: of 1,976 hall NPCs with a team and a fight the reading
  agrees on 1,975 (one archer, two thirds of its fights against its own record), and each of the 15 fought players of one team only. One that
  fought nobody stays as it was (`untold`); under nine tenths with one team stops the match (R-460). Two matches read before hold such a footman
  (Crew v BcS 3ee18c0c, chic v aloo bad498e0): their plays move (the footman's death is now its team's: 46 and 91 values of their plays, NPC counts
  and NPC damage), which is why the fix has a "new readings" trial of its own before the second batch. No other match read before moves.
  **Three Hammer warriors on a team** (`replaylib._role_names`; Apes v hdm 2e2e0505): Hammer A and Hammer B were all the names there were; now C
  and on by party slot. No match read before has three.
  **A Monk of whose bar the observer saw nothing that tells** (`common.monk_kind`, notes 42; cope v Men 8a3b4cf2, Men's Boon Kai: Dash alone, two
  casts, no heal): his ruling, R-925.
  **The pressure report's memory** (`cases.pressure_report`; the Sentences lane's file, changed here at his word): every worker loaded the whole
  plays file, 7.4 GB in memory at 1,009 matches, four of them on a machine of 16 GB, which stopped the job. The parent reads the file once and
  hands each match its spikes and deaths; the table and the file are the same to the byte on the development set. For the same reason the trial's
  extra steps (the win chance, the cards, the rows) then ran one at a time (`TRIAL_OUTPUT_SERIAL=1`; side by side again since export-fix, through the store, section 9).
  **Checked in the chat:** the six matches and the eight others with such an NPC read to the end, the old analysis too; the development set on
  `round1-fix` against main: 82 matches, no error, plays, moments and execution records the same in all 82, 323 Classic rows.
  **Still to build (put to him as a set-up item):** a read of the fetched matches for errors before a batch is started, so that a batch is not the
  first thing to read them.

- **The read of the fetched matches for errors (R-934; 2026-11-30, late night; `tools/golden/readcheck.py`, the workflow "Read fetched matches").**
  Run before any Train batch that takes matches in, from the branch the batch will run from. It reads every stored replay the batch would take in
  (not in `counted.json`, from the counting line on, no henchman), each through every step of a batch that reads one match by itself, every step
  tried even when an earlier one stopped: `read` (`moments.match_records`: the replay, the plays, the execution records, energy, casting),
  `analysis` (`analyze.analyze`), `rows` (the deaths model's rows), `eventlayer`, `pressure` (the forensics the pressure report reads from the
  replay). Sixteen machines, six minutes for 491 matches; `result` names every match that stopped, by fault, with its teams and address, and
  fails if there is one. It takes nothing in and commits nothing (R-901). It lives in `tools/golden/`, outside the cache key.
  Checked: at main's engine before the merge, on the six matches round 1's batch died on (run 46575383376), it named all six with the faults
  found by hand (four `KeyError: None` in `rules.ledger`, the third Hammer warrior in `_role_names`, the Monk `monk_kind` stops on); its
  `pressure` step also stopped on all six there, a fault of the check and not of the matches (it calls `_pressure_one` as `round1-fix` has it).
  At `round1-fix`'s engine (run 46575386468, branch `read-check`) all 491 fetched matches read to the end of every step, none with a hall the
  engine does not read. What it cannot see: the steps that are not one match's own (`tables`' fight state and win-model tables, `prepare`,
  `part`, `finish`, the reports on the whole plays file), whose memory and time grow with the number of matches.
- **The two faults below, 2026-12-01 (notes 44, round 2, "His answers on step 1 ... and the two faults"):** (ii) is fixed on `round2-reading`
  (fa3aca7; 291 plays move, in the lead beside a position alone). (i) is built on `round2-second-runner` and not landed: it meets two rows he
  graded Classic (hold v RACK 3:04, Men v hold 10:12) and waits on his word and a rebuild; it moves 179 plays as built, not 18.
- **Reading faults that wait for round 2 (from the check on Men v RACK 0:51, https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map;
  moved here from the handoff).** He amended his Classic row f1-45cf-4 to a RACK double run told from 0:32 (an open check in the review key).
  (i) A second runner who stops short of his spawn has neither a set-off nor a wait in `run_starts` (RACK's Mes/A turns back at 0:32 and fights
  Men's Ranger 2,000 from his spawn from 0:42), so `_flag_rows` takes his pickup, 0:57, which can never be before the cap, and the play says a
  single run sent 6 s after it, though the flag's own record says "double run, full" and the tally counts him as going back from 0:34.
  Development set: 15 such runs in 13 matches, named by 18 flag plays. The fix moves that play's start, so the row's auto check on a start in
  [45, 57] is retired with it. (ii) `_state` reads the stand with the cap of its own second and the flag lead without it (notes 22): "flags
  level" on a card that announces a cap; 224 of the set's 2,628 plays with a position (216 flag plays, 179 at a team's own cap).
- **Round 1's second Train batch (46577496690, 2026-12-01; failed in `prepare`, nothing committed; the fix on `batch-prepare-memory`, not
  merged, not run).** Every job that reads a match passed on 1,015 matches (no match stopped; plays and moments of the 524 old matches the same;
  323 Classic rows; 15 truths; every report). `prepare`'s step "Held-out models and fight-state predictions" (`cache.py warm`) ran 58 minutes,
  against 5 at 475 trained matches, and GitHub's machine then stopped answering; its log went with it, so the cause is read from the code and
  is not proven. The batch took the trained matches from 475 to about 1,113 (its `tables` jobs: 186 matches a sixth). `model.match_table`
  held every table it read for the life of the process (`_TABLES`): a row every 5 s for each team with every variable, as Python dicts, by
  estimate 3 MB a match, so 1.4 GB a process at 475 matches and over 3 GB at 1,113. `model._frame` reads every trained match's table to keep one
  row in three, and `warm` fits the ten held-out models in four processes, each building its own frame, beside a parent that has built one too:
  some 7 GB before, 16 GB or more now, on a machine of 16 GB. The same fault as the pressure report's in the first batch (every worker holding
  everything). The fix: `match_table(rid, keep=False)` hands a table over without holding it; `_frame`, `calibrate` and the tables' own build
  (`cache._table_one`) read one table at a time and keep only the rows they use. The same rows in the same order, so the same frame, fits and
  figures; no play, moment or record can move (no reading imports `model.py`). And so that such a stop is never silent again (R-460):
  `tools/golden/memwatch.sh`, beside `prepare`, `part` and `finish`, says the free memory each minute and, under 700 MB, names the largest
  processes and ends the step with its log kept. Not checked by a run (none may be started until his word; no Python on his machine): read only.
  Still unknown at this size: `part` and `finish`.

- **The third Train batch's stop in `prepare` (46644371210; 2026-12-01) and its fix (branch `batch-fightstate-memory`).** The memory watch
  kept the log this time: the held-out models (10 in 381 s) and the calibration passed with 12 GB or more free, so the second batch's fix held;
  then `learning.fightstate_extra` took 12.7 GB in 346 s and was stopped. The cause, read from the code and the log: the folder of the
  fight-state predictions (`fightstate._dir`) is named by `cache.fit_key("node")`, and that key held `data/model/cap_choices.json`, which the
  deaths model never reads and which `cache.py warm` writes again at every new set of matches. So the folder the seven `tables` jobs had
  filled was no longer the one looked in, and `fightstate.build` fitted all six groups again in one process: every trained match's deaths rows
  held as dicts (measured on the run's own shard: 1,950 rows of 53 values a match, about 6 MB each in memory, 7 GB at 1,111) and six tables of
  five sixths of them at once. Every batch that took matches in has done this work twice; at 475 matches it fitted in memory (the step's 5 to 23
  minutes). Fixed four ways, none of which changes a row or a fit: (1) `cache.FIT_DEPS_OF`: the two win-model files are in the win model's key
  only, so the folder holds still and `prepare` finds the predictions built; (2) `fightstate.build` goes one group at a time (`build_group`,
  `build_extra`), should it ever have to fit; (3) `nodes._frame` reads one match at a time and keeps the match, the result, the weight and the
  variables as numbers (the callers read nothing else of it), and `node_rows(keep=False)` holds no match's rows; (4) the deaths model's seven
  fits in the `part` job (`nodes.fit_nodes`) are handed to the workers one as each is taken (`parallel.run_lazy`) instead of seven copies of
  most of the table made first: by the same arithmetic that job would have been the next to stop (7 GB of dicts, the table, seven copies,
  four workers). Looked over for the same pattern at 1,111 matches and left as they are: the win model's fits in `part` (the same tables and
  folds `prepare` ran with 12 GB free), the integrity text (one match at a time, 20 s at 475), the event-layer values (one match's records at a
  time, 0.13 MB each), `finish` (the families' files, already written at 1,015 matches by the families job). Plays moved: none (the rows, the
  fits and the predictions are the same; no reading reads the frame). NOT RUN: no Python on his machine; `nodes.py` is a measurement module, so
  the prepared data is built again by the batch's own shard jobs, as it was for the second fix.

- **The fourth Train batch's stop in `part` (46665843331; 2026-12-01) and its fix (branch `batch-henchman-values`).** `prepare` passed, so
  both memory fixes held. `learning.s_eventlayer` then stopped on the analysis of DUM v EDGE 9deed29a (2026-11-29,
  https://gvg.report/report/9deed29a-3c7e-514a-aea4-5c8ea14343e5), a game in which a team fields a henchman: `fights.engagements` asks for the
  numbers where the losing side's first death fell, and that player has no position 3 s before it. The root is not that line. The batches list
  holds every stored game from the counting line on, henchman games among them (35 of the 475 trained before, 64 of the 636 this batch adds:
  1,111 listed, 1,012 without them); the fits leave them out (`integrity.usable`) and every replay pool leaves them out (`common.replay_index`),
  so no shard, no `read` job and no step of the read of fetched matches analyses one. The event-layer values (what an enchantment and a hex are
  worth, each role's usual damage) were measured on the batches list as it stands, so that section alone analysed henchman games, and measured
  them into `data/benchmarks/eventlayer_values.json` against R-477 ("out of every benchmark built from replays"). Fixed in `learning.py` (the
  report layer, in no cache key): the values and the measures page leave henchman games out. No play or moment of any match changes; the values
  file no longer holds the 35 old henchman games, so the execution records read from it at the next read of the plays may differ by that much
  beside the 491 new matches (R-926). Nothing was added to `fights.engagements`: no run analyses a henchman game now (R-476: the engine is not
  changed for them). The read of fetched matches now reads what a batch takes in, henchman games too, each through the steps a batch runs on
  it: `rows` and the new step `table` (the win model's table, which the `tables` jobs build for every listed game) for a henchman game, every
  step and `table` for the others. Checked on main's engine with the read as it was (46672357028, the 99 henchman games by id): the analysis
  stops on 9deed29a alone; `rows` passes on all 99 (five others stop in the plays' read, which no run does on them).
- **A match that is not whole (round 10, item 13; branch `r10-f`; `integrity.whole`).** A match is whole when its replay holds its end:
  gvg.report's result (the match_results objective), else a Lord's death. Read on every stored replay (1,323 on 13 December): 1,321 hold a
  result, and the two that do not are the two of fa58's read. **Fun v Dz 45dce220 is whole:** observed 0:00 to 18:01, both Lords die 0.4 s
  apart at 17:47 (Fun's at 17:47.3, Dz's at 17:47.7, each team on the other's Lord from 17:37), the hall cleared at 17:49; who won is not in
  the record, so it stays in the pool with no winner (nothing is guessed). **Men v hook a7d72fe7 is not:** the observer's window is 0:00 to
  4:43, its players are tracked to 5:26, no Lord dies, and four stray events at 13:05 had stretched its length (integrity's length repair
  read 785 s from them). It leaves the counted pool as a henchman game does (R-476): `EXCLUDE_IF` gives "not a whole match", and
  `integrity.py henchmen` lists it in `henchman_games.json` with `not_whole` (so `common.replay_index`, the read check's steps and the
  event-layer values treat it as they treat a henchman game; the file keeps its name, no other module changed). Checked: none of the 82
  development games changes (both are outside it); the 6 replays whose observed window ends early all hold a result with their players
  tracked to it, so the window alone is not the test.

### 39. Guild hall maps
- Guild hall maps: `tools/maps/build_maps.py` builds the site's map data from the replays branch
  (`data/maps/index.json`, `outline/<map id>.json`, `auto/<map id>.json`); Denning's labels (points, areas, routes) are
  saved by the site's Model > Guild hall maps page to `data/maps/labels/<map id>.json` and override estimates. The
  engine does not read outlines or labels yet (REDESIGN.md step 2). `tools/maps/draft_labels.py` drafts labels from
  the replays for Denning to accept (`data/maps/draft/<map id>.json`; `--score <ids>` compares drafts with his labels);
  it never reads or writes his labels, and he keeps choke points, NPCs, gates and hazards for himself. The page draws
  drafts dashed; accepting one copies it into his labels with `from_draft`, removing one adds its id to `dismissed` in
  his labels file, and draft ids are stable so rebuilding the drafts never brings back one he dealt with. gvg.report serves some halls' geometry only by the
  game's map file id (`replays.mjs` MAP_FILE_IDS); to look at any gvg.report endpoint, run the "Probe gvg.report"
  workflow with the endpoint in `pages` (optional `pick` = parts to keep, `grep` = pattern to find in its scripts) and
  read the `probe` branch. `data/maps/<map id>.json` (no subfolder) is the
  engine's own NPC store and is not touched by either. `tools/maps/audit_labels.py` checks his labels against R-310 (pit roster, one res shrine and flag
  spawn a side, equal NPCs, doubles, mirror partners) and never writes them; run it after he labels. What each hall adds to
  decisions (footmen or none, fall-back zones, effects, objects and flag routes by label id, its decisions) is in
  `data/maps/hall_features.json` and `knowledge/guild-halls.md` (R-310 to R-317). A route drawn through a teleporter
  overstates the walk: use its walked length (`audit_labels.py --routes`, R-316). Never add a `.py` file to `tools/replay_analysis/` for site or
  tooling work: every file there is part of the measurement cache key and would force a full rebuild.
- **The vine seed on Druid's Isle, read from the bridge (2026-11-29; a check on main's labels and the stored replays, nothing built).** The
  replays carry no object events and the seed's two points tell nothing by themselves: every player passes the spawn inside the base before
  the gates open, and the drop point outside lies on the ordinary way from the front door to the stand. What tells the cap is the vine way
  itself, which does not exist before it: the first second a living player stands on the middle third (by its length) of a base's `Bridge`
  area. The whole area must not be used: its ends take in ground walked without the bridge, and read whole it gives "crossings" at 0:16 to
  0:20 that are players passing its foot. It is a latest time for the cap, not the cap: a seed capped and a bridge nobody walked is not seen.
  Who carried it is read from the detour: at the spawn before the gates, then first at the drop point (NwAy v ohno: NwAy's Dervish at the
  drop point 0:30, over the bridge into the base 0:35 to 0:40, at the flag spawn 0:45; One v Men: One's Dervish past the drop point 0:27 and
  on into Men's base as a split, One's Hammer over the bridge for the flag 0:53, and the same Dervish first over Men's bridge at 2:28).
  Counts on the 75 counted matches (150 bases): by 1:00 at 18, by 1:30 at 21 (21 matches, never both bases), by 5:00 at 47, ever at 65;
  first across is the base's own team at 45, the enemy at 20. As built the engine names the errand a runner away or a split and says
  nothing of the seed (R-878 makes it a decision of the opening). The scratch script is outside the repository (no file is added to `tools/replay_analysis/`).
- **The vine seed, what Opus's draft of 3.8 found and his answers of 2026-11-30, 22:25 (R-928 to R-931; not yet checked by Fable, R-707; nothing
  built).** Opus's counts on the 75 counted matches of Druid's Isle, for the Reading lane to check before 3.8 is built: the two seeds are objects in
  gvg.report's carrier inferences, which the engine does not read; the item above reads a player on the middle third of a Bridge area, and base B's
  Bridge has its middle 155 from its capping circle, so a player standing on base B's circle reads as on its bridge (the draft reads the third at
  the base's end instead); of 41 seeds at a circle by 1:30, 12 were a team's own seed taken to the enemy's circle. His answers: a vine stays up all
  match, either team can take either seed, a dropped seed is no weapon. On Isle of Meditation `Moments.other_stand` ends a flag's life "back from
  the hall's other flag stand" on a put-down near the obelisk, which likely reads Fun v hook's three drops (0:58, 2:30, 3:45) as caps where he
  reads none (R-931): to be counted, with how many plays it moves, at step 0 of 3.8.
- The walk's cover (round 6 item 2b's count, 8 December, read only, all 1,207 stored replays, 100 s a match, every pair of
  living players): `hallmap.walk` gives a walked distance for 99.9999% of pairs; every hall has outline and labels;
  teleporters never cause a miss. The 15 misses are on Nomad's Isle, a point snapping to a one-cell piece of outline
  cut off from the rest: they read "not read" with the reason (R-460). Outline holes (a one-second run step of 150 to 500
  that the outline walks as more than 700) are under 1 in 10,000 steps, at fixed places met by several matches: Imperial
  Isle (3500 to 4000, 7000 to 8000), Meditation at two mirrored places ((-1500..-1000, 7000) and (-1500..-500,
  -5000..-4000)), Nomad's (1500, -3500..-2500), Solitude (2500 to 3000, 3500 to 4000). Not mended this round. Walked over
  straight line: median 1.06 to 1.13 by hall; detours over twice on pairs 1,000+ apart are real walls and water (Isle of
  the Dead 6.3%, Meditation 4.1%, Burning 3.5%), so any distance put to him is walked, never straight-line.
- **Which archer is which (round 12, 16 December; R-1226; commits 8c97c61c, ede98293).** `state.MapGeo._by_labels` tells a pit archer from an
  outer one. *What is read:* the game numbers a hall's NPCs the same way in every match, so an archer's number (`hallmap.npc_number`) gives the
  Archer label he stands at (`Hall.archer_posts`), and he is a pit archer when that label lies in the drawn pit. Only an archer whose number has
  not been met on the hall falls back to the old way, the nearest label left. *Why:* an archer is seen only once he is hit, so a pit archer nobody
  had touched left his label free and an outer archer took it, at any distance (BcS v hook 17:32, his catch, R-1220).
  *The table:* `data/benchmarks/archer_posts.json`, made by `hallmap.py posts --write` from every replay that counts (1,006; the 10 labelled halls
  played): each number's distance to each label from where his attackers stood, the middle of a match's hits and then of the matches, paired one to
  one at the least distance in all. No figure is chosen. Measure it again when a hall's Archer labels change. It is in the cache key (`DATA_DEPS`).
  *Isle of Solitude:* the archer by the bridge (`Hall.bridge_post`: the Archer label nearest a Bridge area, number 35 on side A, 38 on side B) is
  outside the drawn pit and is one of the pit's three (R-140, R-435), so `pit` is true of him and he is dead when he dies; before, a third archer
  who could not die was added for him. `by_bridge` marks him apart, since taking him does not turn a push into a split (R-1217); nothing reads it yet,
  and the push on the flagger must.
  *Tested:* on the 82 games 40 of 522 archers in 25 games change (20 to pit, 20 to outer); the pit count was traced in all 13 games where it moved;
  the bridge archer's 14 deaths each take one from the count (main took 2 of the 14). Development check 49813267554 against main 5da689b6: 7,220 plays
  on both, none gone, new or moved, 447 with a changed NPC fact; every mark reads as before. Eleven verdicts change, all a split's defence: BcS v hook
  17:16 and hdm v HC 14:22 to done (the archer lost was an outer one), nine in four Solitude games to not done (Men v OG 0:04, cope v One 10:32,
  ohno v One 0:16, Dz v Crew 0:04: the bridge archer fell to the split).
  *Known:* Imperial Isle and Isle of Meditation have an archer more each side with no label; he is read as outer. The win model counts pit archers
  from the same list and was not refitted: the next fit sees the mended counts.
- **Isle of Solitude's halves, and side A's Guild Lord (round 12, jobs S1 and S2; R-1243; on main 19 December, ce0cfe61).** *The label:* side A's Guild Lord (bottom left) is moved to where 72 matches put him, between his two knights
  ((-3917, -4120); it was 755 off, beside the Bodyguard). *The halves:* whose half of the open field a point is on was the shorter walk to a Guild Lord (`Hall.place`, kind "field"), and with the true Lord that line bends into side A's own ground, as the stand lies
  nearer A's front door (4,131 walked) than B's (5,063). His answer: each team's half ends "at the stand". `hall_features.json` gives the hall `halves: at stand`; `Hall.half_line` is then a straight line through the flag stand, square to the line joining the two
  front doors, and `Hall.field_side` asks it. Every other hall keeps the shorter walk (none of the others was checked for the same fault). Read through `place` by `_deep`, the crossing a split is told from. Not read by `Hall.zone` (backside or push side), which
  still goes by the shorter walk, so on Solitude the two draw the halves differently (Claude's decision, his to overrule: zone moves more plays and needs a check of its own).
  *Check 50430176635* (this alone): 0 errors, the gate passes, 7,185 plays to 7,209, the 72 games on other halls identical. On the landing check Solitude's ten games go from 759 plays to 789 (section 84's changes among them).
  *Read on the positions and judged by R-1243 to R-1245:* of 15 moved rows the new reading has 10 right and the old 7; of ten more, 6 and 1. Six of the old one's misses are a crossing 2 s off, one reading; let those pass and the 15 are level at 10 each.
  Come right: 옷옷옷옷 v cope, cope's Ritualist crosses at 0:38 (R-1244's example, https://tolkano.com/match/1791749447499169); cope v One, One's Dervish told on a split from 0:06, to 0:30 only (R-1245 has him on it to 0:56, https://tolkano.com/match/1792261424883760);
  Dz v Crew 16:26, the main fight no longer a split (https://tolkano.com/match/1792704780630869). Told worse than before: five rows, PLAN 9.
  **Not built: where a split begins (R-1243 "past the main fight", R-1244, R-1245).** A player in the main fight a few hundred past the stand still counts as on the enemy's ground. Two forms, neither on main (branch `r12-solitude-halves`): S3 (past the stand, out of
  the main fight and deeper than everyone in it) had 6 of the 15 right against main's 8, and the third test is not his words (R-1244); S4 (without that test) fails R-1245: the followed fight gives One's Dervish and the man he duels the main fight's label, so he drops
  off the split at 0:24. "In the main fight" by the followed label is wider than he means by it; that is the root to mend.


### 42. A backline monk, told by his bar (R-698)
- Who is a backline monk is one reading, `common.monk_kind(m, a)` ("backline", "smite", or None for any other
  profession), with `common.backline_monk` and, for a record that holds role names and no agent numbers,
  `common.backline_roles(m, tm)`. Every count of monks asks it: never tell a backline monk by his party slot, by his
  role name or by Word of Censure on his bar. His elite tells: a Smiting Prayers elite (Word of Censure, Ray of
  Judgment) is a smite monk whatever else he carries; any other Monk elite a backline monk. Where the observer saw no
  Monk elite, the skills seen tell (more Smiting Prayers than Healing Prayers, Protection Prayers and Divine Favor is
  a smite monk; more of those a backline monk); a bar that tells neither stops the reading (R-460: none in the 564
  counted matches, one monk told by his skills). `common.skill_row` finds a bar's skill by its id, then by its name as
  the replay spells it ("Shield Guardian PvP" for "Shield Guardian (PvP)").
  Why it was built (2026-11-24): a monk was told by slot in a dozen places and not alike. `jobs.py` and `energy.py`
  read a Monk outside slots 6 to 8 as a smiter (26 heal or prot monk-games of 3,628, in 23 team-games: hook, chic and
  hdm with monks in slots 4 and 8, EDGE, One, meow and True with monks in 5, 6 and 7); `moments.py` and `story.py`
  read a Word of Censure monk in slot 6 to 8 as a backline monk (57 monk-games), as did `phases.healer`, and through
  it the death accounts, the nodes, `npcpower.py` (a smiter's NPC damage read as a backline monk's: 1.0 a second on
  footmen for 10.7) and the execution measures. Over the 564 counted matches now: 3,139 backline monk-games, 489
  smite (461 Word of Censure, 27 Ray of Judgment, 1 with no elite seen).
  What asks it: `jobs.py` (the split's monks, the ratios of R-457 at the main fight, the base res), `moments.py` (the
  monks of an attempt and its answer, `_mk`, `monk_counts`, the call keys "two monks"), `energy.py`
  (`backline_monk`), `story.py`, `phases.healer` (a backline monk, or a healing Ritualist in the 8 slot: the older
  "healer", which the death accounts, the nodes, `eventlayer.py`, `npcpower.py` and `execution.py` read),
  `fights._monks`, `scoreboard.py`, `lnrows.py`, and `common.line` (a smite monk is midline, R-670; a backline monk
  backline). `execution.py`'s `drain_on_monks` reads the backline monks alone (R-699: a healing Ritualist is no monk
  for energy); its other "healer" shares keep the older healer. Role names are unchanged (his names by slot: Prot, 7
  Monk, 8 Monk, "Monk N" elsewhere, "(WoC)" beside a Word of Censure monk): a name no longer says what a monk is.
  Still by name, and left: `cases.py` `_usual_response` ("Monk" or "Prot" in a role name), `tq.HEALER_ROLES`,
  `behaviour._line_of`, `forensics.role_group` (the role a death account is placed against: Prot, 7 Monk, 8 Monk by
  name, else healer).
  A monk with Word of Censure and four or more heal and prot skills (25 of 461 Word of Censure monk-games) is a smite
  monk by his elite, and plays as one: a median 108 healing a minute against a backline monk's 641, and 249 damage a
  minute against 4.
  Checked (R-453): the development set, 323 Classic rows pass and the review key reads as before; 234 of 6,933 plays
  moved, none gone, one new (hdm v hook 13:02: with hook's Monk 4 a backline monk its main fight is two damage and
  two monks against hdm's three damage and one monk, so hook's main team has the job to kill, R-457). The keys that
  moved: the monks of a split, of its defence and of the main fight beside it (`split.monks`, `split.numbers`,
  `defending_monks`, `beside.defence`, `beside.main`, `beside.main_can_kill`, `split_damage`), a runner's line
  (`line` on an opening's flags: 70 values, a smite monk backline to midline), and NPC damage by kind of bar
  (`props.npc`, `our_runner.npc`, `their_runner.npc`: a Word of Censure monk in slot 6 to 8 read as a smiting monk).
  The full run (2bebbc6, 29 minutes, against a full run of 7bce16e the same evening): 33,062 plays against 33,094;
  1,935 changed in 196 matches, on the keys above; 44 gone and 12 new, every one the main fight's job to kill beside
  a split (R-457): gone where "they have no monk there" was a heal monk in slot 4 or 5 unread (cope v Book nine
  times, RACK v hdm fourteen), new where a team's own monks are counted now. The truths hold as before (15 of 15).
  Every `cases.py` report rebuilt on both runs: the flag ladder, pushes and held teams read the same to the line; no
  verdict of the flag test, the base res, the hand-offs or the energy tables moved; at the margin, a split of one
  player 90 s on reads better again (+5.0, +1.6 to +8.3; it was no clear difference), an opening hold at 5:00 better
  (+4.9, +0.1 to +9.8), and three numbers and main-fight lines fell to too few to call.
  Not rebuilt: `npcpower.py bench` (57 monk-games moved from its backline kind to its smiting monk kind: rebuild it
  before the next full run, since the plays read it) and the forensics benchmark (its healers moved the same way).
- **A Monk with no heal or prot skill seen and no healing in the match is a smite monk (R-925, amending R-698; 2026-11-30).** Where no Monk elite
  was seen and the skills seen tell neither way, `monk_kind` now asks two things before it stops the reading: was any Healing Prayers, Protection
  Prayers or Divine Favor skill seen on his bar, and does the replay hold a heal of his (`hl` rows with him as the actor). Neither: a smite monk.
  Either: the reading stops as before (R-460), and no slot stands in. Found on cope v Men 8a3b4cf2 (20 October), the one match of 1,012 it bears on.

### 43. Monk casting efficiency (R-689, piece 4)
- Monk casting efficiency (R-666 the first aspect; R-678 to R-680, R-687; against the same monk role, R-671) is one
  reading, `casting.py` (read its top before changing it): `record(m)` gives every backline monk's row for a match,
  `python3 casting.py report` the usual of each role over every counted match (`data/model/casting_cases.json`, about
  20 s), `casting.py <report id>` a match's monks in sentences, each placed low, usual or high for his role (under
  the 20th percentile, over the 80th), `casting.py cover` the checks of the record. It needs no energy record, so it
  reads all 564 counted matches. No play reads it and none moves; it is not yet in the death accounts or among the
  execution measures (`execution.py`), where it belongs once he has ruled on the questions below.
  What is read: energy spent is the listed cost of every cast a backline monk started from 0:00, whatever became of
  it (R-680), from the replay's own casts (`forensics.Forensics.casts`, the one reading of how a cast ended). Useful
  points are healing that landed, Divine Favor's counted, plus damage prevented, point for point (R-678), from
  gvg.report's totals for every skill he cast (the file beside the replay, `skills`: match totals with no time, so the
  measure is a monk's whole game, never a fight). Removals (the replay's own credit, `outcomes`) and knockdowns
  prevented are counts apart. No cast is marked "not needed" (R-679): a prot that prevented nothing adds its energy
  and no points. A cancelled cast is a bait where gvg.report reads an enemy interrupt on him as missed because he
  cancelled (the attempts of R-639, its read "cancel"), begun inside the cast or within a second of its end; any
  other cancel is energy burned, or an interrupter scared off unseen.
  Checked against the raw record (2026-11-24, `casting.py cover`): gvg.report's `uses` are casts started (469,754
  against 472,687 in the replays, 99.4%), so its figures and our energy cover the same casts; a blocked attack is in
  `prevented` already, at 36 damage a block on all 4,449 rows with a block, so any blocking skill is credited (R-687)
  and nothing is added; of 1,219 interrupt attempts read as missed on a cancel, 741 match a cancelled cast in the
  replay (the rest fall on a cast another interrupt took). The 39,976 targeted attempts of the counted matches: 25,412
  hit; missed, 7,926 the cast finished first, 2,650 "random", 2,592 a cancel, 1,063 "likely", 333 "ineligible".
  What gvg.report's figures do not hold, to say with every figure: Aegis (PvP: for 1 to 3 s attacks on its
  target fail and no hostile spell can be cast on him, the spike save R-679 names as the exception) is credited with
  almost nothing (122 blocks in 6,753 casts; Guardian 52,931 in 63,095), since a failed attack is no block in its
  record and a spell that could not be cast leaves nothing, so it reads as nearly worthless (2.8 points a point of
  energy against Guardian's 10.8);
  Protective Spirit prevents nothing in its figures (1.6) and Aura of Stability only heals through Divine Favor
  (4.5); Healer's Covenant cuts a cost the listed cost does not know. Nor do the recaps measure Aegis: 211 of 4,054
  survived spikes and 101 of 9,144 deaths had an Aegis up, but a spike it stops outright leaves no recap. Put to him
  (recommended: the energy of the three out of the points, their casts shown apart as counts).
  Found over 3,116 monk-games with 100 energy or more (`MIN_SPENT`, a draft): the middle monk makes 15.6 useful
  points a point of energy (three in five between 11.7 and 20.6), overheals 31% of his healing (20% to 42%), spends
  61 energy a minute alive, 1.7% of it on cancelled casts and 2.8% on casts an interrupt took; 741 of 10,782
  cancelled casts (7%) drew an interrupt. By role: Prot 12.4 (9.8 to 15.5), 7 Monk 20.2 (16.2 to 24.3), 8 Monk 15.0
  (12.0 to 18.3); by elite: Healing Burst 21.2, Word of Healing 16.0, Blessed Light 15.3, Aura of Faith 13.8, Life
  Sheath 11.7: what a bar is built on moves the figure more than how it is played, and a slot does not say the bar
  (slot 6 is Life Sheath or Aura of Faith in 77% of games and Blessed Light in 16%; slot 7 Healing Burst in 66%;
  slot 8 Blessed Light in 74%). And the figure rises with how hard a team is hit: 14.6 for the third of teams hit
  least, 16.4 for the third hit hardest, overhealing 34% against 29%; losers 16.0 against winners' 15.0, overhealing
  26% against 36%. So against the same role alone it rewards being hit: put to him (place by bar, and beside monks
  hit as hard).
  Built on his answers (R-704, 2026-11-24): `role_of` is his elite; a bar with fewer than `MIN_GROUP` (40) placed
  monk-games is pooled as "another bar" (98 monk-games); within a bar he is placed among the third of teams hit about
  as hard (`team_taken_min`, thirds at 1,991 and 2,563 a minute) where that group holds 40, else within the bar alone,
  and the sentence says which (`group_of`, `place`). Aegis, Protective Spirit and Aura of Stability (`APART`) are out
  of `spent` and every figure from it (21,845 casts, 120,570 energy, 5.0% of what monks spend), counted apart
  (`apart_casts`, `apart_energy`; `spent_all` keeps all). His name by slot is said only (`slot_name`). Middle points a
  point of energy now: Healing Burst 21.2, Word of Healing 16.9, Blessed Light 15.8, Aura of Faith 15.0, Healer's
  Covenant 14.2, Life Sheath 12.5; hit hardest against hit least, Blessed Light 16.5 against 15.1, Healing Burst 23.1
  against 19.9. Still to do (stage X2): into the execution measures and the death accounts.

### 44. Execution, the build (R-701 to R-856; plan: REDESIGN.md "Execution"; every why and its rule: `docs/EXECUTION.md`)
- Split into `docs/engine_notes/` (1 December, Denning's yes on document sizes); read the file that holds the part needed, in the original order:
  - `docs/engine_notes/44-stages-x1-x4.md`: Stages X1 to X5 as planned: the window, the kill attempt record, stage X3's cases, stage X4's death lines (R-701 to R-715).
  - `docs/engine_notes/44-catalogue-stages-1-and-4.md`: The catalogue's stage 1 (a monk's chance), the skill tags, the stage 1 remainder, stage 4 (the ledger, pressure) (R-716 to R-766).
  - `docs/engine_notes/44-catalogue-stage-3-and-chances.md`: His answers on stage 4, the catalogue's stage 3, what a missed prot would have stopped, a monk's own chance, too late (R-767 to R-802).
  - `docs/engine_notes/44-stage-5-and-report-readings.md`: Stage 5, the readings from positions; the bundled change after the full run and the match report's readings (R-803 to R-810).
  - `docs/engine_notes/44-marks-actioned.md`: His marks actioned: Men v Crew, RACK v hdm and Men v NwAy, R-839 to R-842, balling, Shadow Shroud, the sum, his two reading changes (R-811 to R-862).
  - `docs/engine_notes/44-round-2.md`: Round 2 on `round2-reading`: running the engine on his computer, the checks of the data, the lists file, saving a flag run, the obelisk's check (R-908 to R-937).
  - `docs/engine_notes/44-readability-tests-and-usual-rank.md`: The words of the readability tests of 2026-11-29, the Execution view's rows, and the usual rank with the digest, round 1 (R-860 to R-906).
- Round 8, items A4 and A5 (fa39-read-2 section 3; branch `r8-death-facts`). Each death of `deaths` now also carries `npc_20`: what the enemy landed on him over the
  death's own 20 s (R-985, `DEATH_Y_S`), by their players and by their NPCs (`Forensics.taken`, degen apart as in the ledger), beside the ledger's window, which runs from
  the start of the damage (a median of 3.7 s); and `reach_at_hit`: each monk in reach who was out of range at the first big hit, his distance then and the
  seconds after it at which he was first in range (a monk in reach never found in range stops the run, R-460). The death's lines say both: "NPC damage: ...
  in the 20 s before his death ...; N of it in the sum" and "In range: X was D away at the first big hit, in range S s after it". The ledger, the sum,
  the faults and "heal ready and not cast" are unchanged. Development set: 1,458 deaths carry both keys and nothing else in a death moved; 47 deaths' NPC
  share crosses a tenth over the 20 s (16 fall below); 129 had a monk in reach out of range at the hit (71 every one), back in a median 1.6 s. HC v Men
  4:12 (Prot 1,380, +2.0 s), 7:50 (7 Monk 2,160, +3.1 s), 9:56 (211 of 472 from NPCs over 20 s, 10 in the sum).
- Round 8, Job 4 (fa40-read-1 section 5; R-1122: measured and stated, no fault). A death with no backline monk in range (`in_reach` empty)
  carries `no_monk` (`no_monk_facts`), said by `no_monk_lines` in his order with no fault word: "Where he was:" (in the main team or the
  away reason of `situation.away_at` at the first big hit's second, with his group's numbers and place from `situation.groups_at`);
  "Nearest monk:" (the death's `nearest`, his distance at the first big hit and what he was doing from 10 s before it to the death:
  measurement B item 9's reading, a walk under 300 with no cast "standing still"); "Monk in range before:" (that monk within 1,250
  at any tenth of the 10 s before, and who moved out, each one's step along the line between them: under 100 neither, two thirds or
  more one of them, else both; the trace's reading in r8-traces section 4, the count R-1122 cites). Stored only: `alive` (each team's
  living players) and `flags` (each team's carrier, the stand's holder). Development set: 581 deaths (86 with no monk alive); 406
  never in range in the 10 s, 89 in range (monk 57, victim 21, both 8, neither 3); all 495 the trace read agree on both readings.
- Round 9, R9-2 (Fable Analysis 57's read 1, section 8; step M's reading; R-1122: measured, no fault word).
  `nearest_did` stores, on every death with nobody in `in_reach` and a nearest backline monk stored,
  `no_monk.nearest_did`: `who`; `label`, one of M's in M's order (dead in the window; carrying a flag; knocked down 2 s
  or more; snared, crippled 2 s or more or a slowing hex in the 18 s before; casting on an NPC of his team; on a team
  mate elsewhere; near the victim or on himself; on an enemy or with no target; moving with no cast, 300 or more;
  standing with no cast); `gap` at -10 s and at the death, its `change` (by 300) and `whose` (each one's step along
  the line between them, two thirds his); `energy` band at -10 s and at the death; the facts the label is read from;
  and `rule`, his rule of thumb's parts each as its own field (team up, even or down at the first big hit; the victim's
  own fight; own flag carried and by whom; monk carrying; a push on their flagger running; the 8 Monk in that push).
  `nearest_push` fills the two push fields at the head of `execution.record` (`deaths()` alone, as `ask.py` calls it,
  leaves them None). Constants, M's: NEAREST_LOOK_S 10, NEAREST_GAP 300, NEAREST_HELD_S 2, NEAREST_CRIP_CAP_S 10,
  NEAREST_HEX_S 18. Development set: 581 deaths with no monk in reach, 495 read; labels the same as M's on all 489 both
  read (moving with no cast 191, on a team mate elsewhere 125, on an NPC 54); team and fight differ on 3 and own flag
  on 4, read at the hit's own second rather than at the round-4 stretch's first; the 8 Monk in his team's push on their
  flagger: 1. No play moved; the one new path in the run file is `deaths[].no_monk.nearest_did`.
- Round 9, R9-2b (fa58 section 9; R-460): in `deaths()` a player's death with no time, or on a team neither 1 nor 2,
  raises `ValueError` naming the player; they were silent skips. An NPC's death and a death at or after the match's end
  stay skips by rule. r9-4b counted both at 0 in 1,007 replays; trial 49157416305 read all 1,010 with none stopped.
- (On a play marked by section 86 the row `split defended` is named "push or split, not clear"; still nobody's fault.)
- Round 10, item 10, the execution half (builder C; R-530 as written, Fable Analysis 61's read): `runner_pushed` asks R-530 of every push
  span (`_split_defended`). A pusher crossed for the runner unless he crossed onto the runner's own ground (`HOME_GROUND`, his side) before the
  run began; if he also stays SPLIT_GAP_S after the flag has gone (the runner off his own ground with it, else the carry's end), or dies there,
  the span is a split whose defender carries his flag: one row `split defended` (context, `r530`), no defence or help row. Every other span's
  help row carries `r530`. The run began at the set-off of its first runner (`run_starts`) where read, else at his pickup; a carrier who took
  the flag over (`Moments.handed_on`) is on the run begun by the first of those hands (HC v Men 21:34 stays a push; the whole flag life was
  tried and taken out: a flag left and taken up again much later made hold v BcS 8:06 and four others pushes). Crossed: the first second of
  the pusher's unbroken stretch on that ground holding his first second there inside the span. Development set: 292 spans; 40 split
  defended (41 on before, stays or dies; one where it is not the same pusher), 19 stay but crossed after the run began (printed, not moved),
  37 on before and leave, 195 neither. Book v True 14:48, RACK v chic 9:38, MBP v chic 13:26 (the Necromancer) split; Men v RACK 0:36 and
  1:32, HC v Team 4:24, HC v cope 3:24, R-1156's HC v Men 20:06 pushes. No play moved (`compare.py`: 7,094 the same); the `pushed` places
  of `execution.record` shift where rows went. The play half (a push play told beside the split) is `moments.py`'s, builder A's.
  A runner's carries are sorted by when each began: two can begin on the same tenth of a second, one with no recorded end (chic v ohno
  e796707f, 10:37). Over the pool: 444 spans split defended, in 264 matches. A carry with no
  recorded end is read to `Moments.carry_end` (round 11, section 8). Round 11 also: a pushed span inside a told split takes that split play's
  answer; else R-530 is asked (20 s after the flag has gone), but not of a main team's push (R-573) or of a push play already told. Stored beside the plays, read by none.

### 40. The TQs
- Retired (R-843 to R-845, R-894): `tq.py` is gone. How they worked is in `docs/engine_notes/archive.md`.

### 41. The causal map and the old node models
- Retired (R-893, R-894): how they worked is in `docs/engine_notes/archive.md`. Of the node models the deaths model
  alone stays (`nodes.py`, read by `fightstate.py` for the win model).

### 45. The price review (R-946, R-963, R-964)
- In `docs/engine_notes/45-price-review.md`: the logic pass on the price, the two walks (Men v HC, hdm v Men), the checks of the win model across all matches and what follows for the price.

### 46. The tested calls: the first readings from his hypotheses (Fable Analysis 16's round, R-1038; `tested.py`)
- What it is. Eight readings, each at the spot of one of his hypotheses that holds, read on every match and stored on a record the
  engine already keeps as `tested_call` (reading 4 as `tested_dp`; reading 8 on the match's record as `tested_after_cap`): the spot,
  the team's choice, every direct result, and `hyp` (the hypothesis, its verdict and size, and `better` with `matched` only where
  his hypothesis held, R-1038 with R-1008). No new kind of play, no play moves, no play or card reads them; no wording is made
  (R-1046; his word of 5 December, engine only). Called once from `moments.match_records` (`tested.add`); the spots no play tells
  are the match's `tested_unplaced`. Order of building: 1, 3, 4, 2, 5, 8, 6, 7 (the co-ordinator's, from Fable Analysis 17).
- Every direct result (Fable Analysis 17's part 1, R-1045's list): each reading stores `results`, counted from its spot's second on
  both teams, over its window and at 60 s and 90 s: kills and own deaths; flags in each way and whether ours is in before their next
  boost; boosts each way; pit NPCs, NPCs and the Lord taken and lost; the death penalty put on each side. The captures are the flag
  record's (`flag_runs`; a capture with no player is not one, R-969), the boosts every BOOST_EVERY the stand is held from them. A
  window that runs past the match's end is None, never nought (R-460). Deaths are those before the result's second (Moments cuts
  every death at or after it), so no end-death flag is kept (Fable Analysis 17, answer c).
- The spots are the hypotheses kit's own definitions, one script each, so that the engine gives back each builder's pool:
  1 the answer to a split, on the defender's first play of each split (`c3_split.py`; H24 as a lean, H25, and H25 by who holds, a
  trade with no better call, hypotheses-5): who went in H24's words with numbers sent and come, the 8 Monk, a snare among them, a
  collapse within 60 s and who held a lone attacker, and the 90 s result. The 8 Monk kept is the slot-8 player (data/matches, by
  team and name: party slots are not in the replays) who is a backline monk by his bar (`monk8`, R-698); the kit's role name stays
  the test's key (`monk8_role`, `went`), with `went_by_bar` beside it (Fable Analysis 17, answer b). 3 a death at the main fight and
  the res, on each death of `execution.deaths` (`c4_res_ex.py`, `c4_h33.py`; H33): a res ready on a living team mate, seconds to the
  base res and its band, every res cast begun on him, C4's corrected stand-up second, the call and the 60 s after. 4 whom they
  spiked, on each kill attempt and each death (`h2_ex.py`, `j0_ex.py`, `c1_h12b.py`; H2, H12), to Fable Analysis 17's answer a:
  the target's death penalty and the heaviest among his team mates in reach; for each living team mate with that fight (linked to
  the target or to an attacker, `Moments.linked`; dead or with his own group elsewhere is not in reach) on a heavier H2 band than
  the target's (0 or above; -1 to -15; -16 to -30; below -30), how many of the attempt's attackers have him within CAST_R at its
  first second; two flags, in range of one attacker and of at least half, the hypothesis keyed on the second; and the victim's
  death penalty, deaths so far and in 3 minutes. 2 up from kills at the stand, on the numbers record "up|kills" at the flag stand
  or the greater stand area (`c4_h34.py`, `c4_h34b.py`; H34, his line D5a): their base res in his bands, the record's own call,
  what happened up to that res. 5 our flag in with theirs on its way, on the flag play (`c4_h29.py`; H29): the runs as `h4_ex.py`
  tells them (the second a carrier leaves his base), seconds to our next run, their flag, our next cap before their boost.
  8 after their cap with no run of ours out (`c4_h31.py`; H31; Fable Analysis 17's spec): one row per capture of B with no run of
  A's out, for A, pinned teams (R-434) kept and marked; seconds to A's next run on the leave clock (the kit's, banded within 15 s,
  15 to 45 s, over 45 s, none), the pickup and the off clock (R-498; not read where the flag record tells no run for that flag life:
  585 of 5,678, said in `off_not_read`); results in 45, 60, 90 and 180 s; the state at the cap (alive each side, down, an attempt
  on A in 10 s, a death of A's in 20 s, A's players at home). H31 stores its three bands as facts and no better call (13 December,
  below); his line R-1057 (inside 10 s, on flag lead) is stored beside it and is the one that names a call, never in the opening
  or under 90 s left.
  6 help for a pushed runner, on the flagger-pushed play (`c4_h32.py`; H32). 7 a numbers edge with their monks' energy, on the
  numbers play of the team up (`c7_h6r.py`; H6): their backline monks in the fight, each one's R-1044 figure only from the last
  sample in the 15 s before that lies within 3 s after his own cast (C7's rule), denial in the 20 s before beside it.
- Not read on reading 8 (Claude's choices, R-899, put to Fable Analysis 17): the fight state (fightstate.py's predictions are
  built after the records and nothing in the moments layer reads them; a later test joins `fightstate.diff` on the stored cap
  second), and R-1014's three tests (the engine has no function for them; building one is a new reading). Both are stored as
  "not read" with the reason.
- Where reading 5 stands (Claude's choice, R-899): on our flag play against their run; where the pair of runs is told once from
  their side (our runner set off first, R-521), on their play that tells our run, with `tm` saying whose call it is; a cap at the
  opening on the opening's play. A pair of runs no flag play tells goes to `tested_unplaced`, counted, never dropped: 75 caps on
  batch 18, 45 of them in the opening, 28 in H29's analysed pool. Reading 8 has no play anchored at its spot (every flag play opens
  on the other team's run), so it stands on the match's record.
- Tested (5 December, R-453, R-465): each reading run on batch 18's 1,007 counted matches, on the stored plays and records and the
  engine of this branch, against the kit's own rows. Every pool comes back whole, no spot and no choice differing: 3,609 split
  answers (3,382 with 90 s left); 16,876 deaths with 5,886 res spots and the same call on each; 31,667 kill attempts with the
  target's death penalty and the kill the same, and 16,876 deaths with the victim's; 795 stand records (753 bound by the res);
  2,909 caps; 5,678 caps of theirs in 918 matches (1,000 at the opening, 235 under 90 s left, 4,443 analysed; 863, 1,644, 1,936 by
  band); 1,565 pushed runners; 5,119 numbers edges, 4,444 with a reliable energy reading. Reading 8's results differ from the kit's
  only where a window runs past the match's end (the kit counts the part it sees; the engine does not read it, R-460). The 8 Monk by
  his bar differs from the role name on 1 answer of 3,609 (the slot-8 player of one team at 0:08 is not a backline monk by his bar),
  and H24's and H25's counts are the same on either. The two reach flags differ on 677 of 31,667 attempts. The direct results agree
  with each reading's own result fields except one stand record (a pit NPC killed in the res's own second: the reading counts it up
  to the res, the window up to the second before). H33's page counts its calls on the kit's own match end, 8 spots fewer at the
  90 s cut than `Moments.over` gives. One difference found and mended in reading 6: deaths recorded as the match ends counted.
- Checked (5 December, R-453, R-494): the development set (82 matches) on this branch against main's engine, `review.py score`
  with main's review key: 323 Classic rows pass, none fail, and the score is the same line for line as main's run. `compare.py`:
  6,936 plays on each side, none gone or new; 1,624 differ, in the key `tested_call` alone. Every other part of the output
  (records, kill attempts, deaths, the match's record) differs in nothing but the new keys: `tested_call` on 79 records and 1,511
  deaths, `tested_dp` on 2,978 attempts and 1,511 deaths, `tested_after_cap` and `tested_unplaced` on all 82 matches.
- Mended (13 December, Fable Analysis 46's read 2 section 2 and 49's read 1 section 2; branch `r9-hyp-mend` 518bdeb0 and
  d3a0fab1, joining with round 8): five stored results whose words disagreed with the filed verdict. Only verdict, words and
  source change; every size stays. H46 (`facts.py`, the res and fakes): an Aegis on the player resing at the cast's start, about 26
  points fewer interrupted (holds); a real cast after fakes is interrupted about 8 points more often (his prediction not shown);
  a fake that took the interrupter's last interrupt, too few. H42 (`facts.py`, the res on the Aegis monk): no difference per cast
  (41 against 43%); on no record. H41 (`facts.py`, the ratio at a split): holds at our split (+0.22 kills a minute) and defending
  (+0.39), not leans. H12 (reading 4, dying again on death penalty): holds at -1 to -15% only, +0.15 (+0.06 to +0.23); -16 to
  -30% +0.06 on 67 against, too few. H31 (reading 8): a runner out within 15 s and one at 15 to 45 s show the same (our flag in
  before their boost 93 and 92%); the cost sits with teams that had nobody out by 45 s, and whether those could run is not read,
  so H31 stores no better call (R-1014, R-1017: 'could have' is not 'should have'); `better` and `matched` are gone from it.
  Before H31 names a call again: of the caps with nobody out by 45 s, how many pass R-1014's three tests (someone to run, a flag
  to run, time), and H31 cut again on those. Checked on the development set (82 games) against round 8's join (94209039): the
  plays differ only in `facts.ratio.hyp` (3,806 of 7,040, none gone or new); outside the plays only H46's, H12's and H31's words
  and H31's two fields (496); `review.py score` on main's key the same line for line, 317 Classic pass and 5 fail (the five split
  rows owed by the defence).
- Found in the kit: `c7_h6r.py`'s denial variant divides `energy.denial`'s seconds by 10 a second time, so its "monks under denial
  left out" figures rest on the wrong seconds; the main figure is unaffected. The engine reads the seconds as they are.
- Round 9 (R9-3): H29's stored words mended to RESULTS' TA ("staying buys about a quarter of a kill in the minute and
  costs about half a player"); on the full pool 1,295 flag plays in 551 matches change in `tested_call.caps` only.

### 47. The second round's facts: from the tested hypotheses (Fable Analysis 19's specification, R-1049 to R-1051; `facts.py`, `energy.py`)
- What it is. Facts only, read on every match from the hypotheses that held, each stored beside a record the engine already keeps; no
  play moves, no new kind of play, nothing reads them (R-496), no wording; the price does not move (no win-model input changes; the
  fit follows at his word, R-1049). Called once from `moments.match_records`, after `tested.add`: `energy.pool_record` (head 3) and
  `facts.add` (the rest). Each fact names its hypothesis in `hyp` (id, verdict, words, source, the case), and names no better call.
  Each is the kit's own definition, script by script, so that the engine gives back the builder's pool; where a fact cannot be read
  it says so (`..._not_read` with the reason), never a blank (R-460). Order of building: 3, 4, 1a, 5, 6, 2, 7, 8, 9, then 1b (the kind
  of build), from C33's rules and his final labels (R-1051).
- Head 3, monk energy by the pool (R-1050, R-1044; `energy.py`, beside the scale of R-667 and the excuse of R-681, which keep their
  figures): the pool is what a backline monk shows plus the gap to his single high set's maximum (62 less the set held, death penalty
  and morale as the scale moves them, less 10); a sample showing 0 on a lower set is carried from his last sample showing more than 0
  or on his high set, plus his regeneration since at the set held (pips/3 a second), never past the gap, within 20 s; otherwise a
  range (0 to the gap), not read. The reading at an edge is C7's (the last sample in the 15 s before, within 3 s after his own cast).
  Bands: 12 or under, 13 to 28, 29 to 38, 39 and over. Stored on the match's `energy_pool`: each monk's pool a sample with its flags,
  each team's lower monk's band each second (`track`) and the monks alive, the seconds in each band (all and level with eight
  alive), denial (what a landing took, at most what he showed; a landing on a monk showing 0 on a lower set as energy hidden); on
  every kill attempt and death `energy_pool` (the defending team's bands); the pool's "out" beside the excuse's.
- Head 4, the target and the saves, on every kill attempt (`facts`): his health before the first big hit (C17's track rule) and in
  points, knocked down then, half his health gone by 0.5 s, a backline monk of his in cast range, C23's state the second before
  (where, cut off, no other monk, -16% or worse with two or more of their damage dealers in their own range, a mate at 0 further
  back) and C26's nearest monk band and front; the saves (prots up, prots landed by 2 s on the cast's finish, Infuse carried, ready
  and landed by 1 and 2 s, interrupts on the attackers landed and open, heals); the attack (a second attempt within 5 s before or
  after, each attacker hindered and by what, C26's cover rule: an interval covers the seconds from its start's to the one before its
  end's ceiling; knockdown and interrupt 2 s, an untimed effect 8 s, Dazed not on a frontliner); H35, H47, H48 where they speak.
  Each death carries the state the second before; the match's `easy_target_seconds` counts each team's seconds in S2 and in S1 with
  reach, at the main fight apart.
- Head 1a, how the damage landed (no label; Claude's choice to build it with head 4, R-899): the big hits inside 0.5 s, the damage by
  then and its share of his health; at the first big hit the attacking team's living damage dealers (R-1036), those in range (a
  frontliner within 300, others CAST_R) and of those the ones not hindered (C21's own reading for H45: knocked down in the 2 s
  before, interrupted in the 3 s before; head 4's H48 reads an interrupt for 2 s); each team's attempts and those with two and
  three big hits (`attempts_by_team`); every second with sixteen alive and a main fight, each team's damage dealers in range, its
  main group's damage dealers and monks, and its ratio met (`level_seconds`). The level windows of `c21_h44.py` are cut on the
  steady price's 40 to 60 band, which is built after the records: not cut here, joined on the second (stored as not read).
- Head 5, every res cast, on each death (`facts["res"]`, C20's record): kind (finished, interrupted, broken by death, stopped as he
  was up, a fake, gave up), the Aegis on the player resing (up at the start, landed in its first second), his team's Aegis
  carriers and the wait (waited, did not wait, could not and why), their ready interrupts in reach that stop that skill, their
  interrupt skills thrown and landed, the fakes before and whether each drew one; the player resed a backline monk or not; and
  after a fast-spike kill (two or more big hits inside 0.5 s), the team back to eight at 30 and 60 s.
- Head 6, every flag run (`flag_run_dp`): the runner's death penalty at the leave and its H5 band.
- Head 2, the 8 monk's run and the flag made ready (`h1_spot`, `stand_losses`): at H1's spot (two or more of their damage dealers
  dead, R-1036, R-1037) who took the flag in 30 s (the 8 monk: slot 8 and a backline monk by his bar; a damage dealer, the usual
  flagger among them; nobody; other), the flag's state, who held the stand at the pickup and every direct result in 90 s; a pickup
  with the stand not the running team's is a run, with it the running team's a flag made ready, stored with where it was put down
  or carried at 90 s (C25's groups; in hands by the stand is the stand fight, marked) and the seconds from the pickup. At every
  stand loss, the losing team's spare flag in C25's seven groups and the seconds to its flag in again. ENGINE_NOTES 19's "a flag held
  at home" is left as it is.
- Head 7, the ratio (R-457 with R-462): on every split play the job at the split (this side's damage against the other side's monks
  there) and at the main fight (jobs.py's own counts), and their monks drawn (the defence's monks on the split more than the
  split's own); on every numbers play the job at the main fight at its start (Moments.MAIN). `facts["ratio"]`.
- Head 8, in their base at their base res (H22's pool, `c12_h22.py`): stayed or stepped out, and kills, own deaths, their NPCs and
  pit NPCs in the 60 s after; on the match (`base_res_in_their_base`) and on the team up's numbers play covering the res. No call.
- Head 9: (a) a resign by mark B (no damage on the Lord in the 5 s before his death, the 28:00 ends apart) on the match's `resign`;
  the direct results (`tested._Ctx`) no longer count a resigning team's Lord as taken. (b) Death times read the same everywhere:
  not built, stopped and reported (it moves the price): the deaths model (`nodes.py`) builds its own GameState and labels deaths up
  to the match length less 1 s, a median 12 s past the result, so 3,519 end deaths in 847 of batch 18's 1,007 matches lie in its
  label window; cutting them refits the deaths model and moves the fight state the win model reads: it belongs to the fit.
  His word since (the co-ordinator, 5 December): at a resign every player of the resigning team dies, and those deaths are not to be
  counted. In this round they are in no record: `Moments.over` already cuts every death from the result's second on (the losing
  team dying at once as the match ends, ENGINE_NOTES 20), and the resign's deaths fall in it. Checked on batch 18's 98 resigns: 427
  players of the resigning team recorded dying 0.2 or 0.3 s before their Lord in 95 of them (in the other three none was left
  alive), every one cut, none in a death, kill attempt, run, res cast, direct result or fact of this round (the one death of a
  resigning team in the last second before its Lord kept in the state is a kill at -0.9 s). Eight more deaths fall in the cut
  second 0.0 to 0.6 s past the result's second (a kill in the last fraction of a second is cut with the end; as before).
  What the fit must change (R-1052; not in this round's trial, which must equal batch 18's): the deaths model (`nodes.py`) builds its
  own GameState without `Moments`, so its labels count deaths up to the match length less 1 s; it must cut at `Moments.over`, which
  leaves out both the resign deaths (427 in batch 18) and the wipe of the losing team after the Lord is killed or at 28:00 (C16
  counted 3,629 losing-team deaths at the match's end; 3,519 of all end deaths lie in its label window in 847 matches); then the
  deaths model is refitted and the fight state and the price move with it, in the fit.
  (c) `model.part_of`: a listed term keeps its part; an unlisted pair goes by the rule (a game input with the minute, a hall input or
  the strength gap: the game input's part; else with a Lord input: the Lord; else the first of flag, kills, fight, NPCs, where); a
  single term in no part stops the reading. Every term of today's model is listed, so no part moves.
- Tested (5 December, R-453, R-707): each head run on batch 18's 1,007 counted matches against the kit's own rows. Head 3: C19's
  60,280 uncarried readings the same; C23's band track 1,176,781 of 1,176,783 seconds; the carried pool within 5 of gvg.report's
  first figure on the higher set at 70% of 52,175 swaps up (median -2), so a carried figure is kept as a reading, the range as not.
  Head 4: 31,667 attempts the same on every field (80,974 hindrance rows), 1,460,518 team-seconds the same; 188 of C13's save rows
  are ambiguous by the second and not compared. Head 1a: 31,667 attempts and 930,916 level seconds the same. Heads 5 and 6: 16,876
  deaths, 9,670 res casts, 10,307 runs the same, but back to eight after a fast-spike kill (20 of 1,363 at 30 s, 26 at 60 s, kit no,
  engine yes): the kit counts the living on C4's corrected stand-up seconds, the engine on its track (the same gap as head 3's 8,259
  team-seconds with other alive counts). Head 2: 2,503 spots, 400 pickups (105 flags made ready), 7,599 stand losses the same.
  Head 7: 9,355 split phases and 152,314 main-group samples the same. Head 8: 214 spots (201 stayed, 13 stepped out) the same.
  Head 9a: the same 98 resigns as C15, match for match.
- Amendment B (Fable Analysis 19's Part 2 B): head 4's facts are on `execution.pressure` too, each attempt's `facts["kind"]` the
  engine's own (spike; burst on a hurt player, `hurt` set, R-780; pressure, R-741, R-749); on a pressure attempt head 1a's landing
  is not read (it reads spikes and bursts) and so are the interrupts on the attackers (the pressure record defines no interrupt
  chance); each death's `facts["attempt"]` is the attempt the death account found (execution.deaths: a killed spike or burst ending
  within 0.3 s, else a killed pressure attempt, else none, the engine's fallback); the pool (head 3) reads pressure attempts too.
  Tested on batch 18: the deaths by kind equal C16's account (spike or burst 10,388: 3,540 and 6,848; pressure 4,242; neither 2,246;
  16,876); all 28,828 pressure attempts carry the facts (182 with no state the second before their target, stored as not read).
- Head 1a's level windows (Claude's choice, accepted by the co-ordinator): C21's windows (`c21_h44.py`: 20 s windows over stretches
  of seconds with eight alive each side at the main fight, a gap of 2 s or less with no death kept, a window ending at a kill kept at
  any length, others under 10 s dropped, under 90 s left marked) each with its start second; the price band is not read (the price
  is built after the records) and the window is joined to it on its second. Tested: all 4,958 of C21's window rows the same, joined
  by second (in range, ratio met, attempts, those with two big hits or more, kills, own deaths).
- Head 1b, the kind of build (Part 2 A, R-1051; his labels final, 5 December): `data/build_kinds.json` is C33's kit copied as data
  (`hypotheses-kit/c33`: rules_c.json, labels4.json; c33-build-kinds-5.md), read by `facts.build_kinds` alone onto the match's
  `build_kind` by team. In order: his team label (rounds 1, 2, 4 and 5); his line-up label (round 3: the profession and elite of each
  player not on a backline monk bar, sorted, and the backline count); his group label (round 4: the members listed, the first group
  wins); the same line-up as a team he labelled (same guild and month, same backline count and professions, 60% or more of those
  players' skills shared); else rule C in order, with whether he backed the alternative that held; a team rule C calls balanced only
  because nothing else fits is balanced by his yes, fairly sure; a team no rule names is not placed (a value, counted, never
  defaulted, R-460; none in batch 18). Bars are gvg.report's (`data/matches`), by skill name (rule C's own form), a split skill's
  original id read as its PvP id; backline monks by `common.monk_kind` on the replay's player of the same name (a player of the
  record not in the replay stops the reading). Each team: kind, variant, eight_v_eight (his grouping: pure spike and 8v8 pressure
  yes; balanced spike, balanced and split no; Singust and other not said), backline_monks, told_from, bars_seen_whole, the line-up
  key, rule C's own reading, and `check`: C30's rule B on what the team did, with its measures, which never changes the kind. C33's
  sub-builds (a clustering across matches) say how sure a balanced team is, not its kind, and are not read. Tested on batch 18's
  2,014 teams: kind and variant the same as C33's final rows on every team (balanced 1,053, 70 of them his classic balanced;
  balanced spike 234; 8v8 pressure 213, AoD train 110 and hexway 103; pure spike 203, invoke 136, Word of Censure 60, Rangerspike 6,
  his Rit/Para spike 1; split 188, dual ele 156 and 4/4 32; other 112; Singust 11; not placed 0); his 102 labelled teams in it give
  back his kind; 416 teams in the 8v8 grouping. The earlier passes were tested the same way before each was replaced (C30's rule A
  and 57 labels; C30's fourth pass, all 2,014 the same): rule A, its backline monks, bars partly seen and rule B the same on every
  team, rule B's table given back. His two loosenings of rule C (R-1054: balanced spike by Decapitate or Glass Arrows with a Word of
  Censure with two backline monks or more, 4/4 by two support Ritualists with one or two) are in the file; tested again on batch 18,
  every team the same as C33's final rows, no kind or tier changed. The specification's rule that a team with a bar partly seen and no signature is not placed
  (`partly_seen_without_signature`, off as C33 reads it) would move 387 of the 460 teams told by no signature found (265 leftover
  balanced and 195 of the same sub-build as teams he labelled) to not placed: Fable Analysis 20's to settle (C30's third job: a team
  not seen whole misses about 3.5 of 64 skills; hiding as many from whole teams changed the kind of 1%).
- The readability test (5 December, a fresh reader of `knowledge/model.md` alone, before the trial): 28 parts, 18 explained in GvG
  terms, 10 not. This round changes neither the page nor `modelpage.py`; the ten are main's page as it stands, not fixed in this
  round and not holding its merge (Fable Analysis 20): Reading mends them in `modelpage.py` in one pass with the price fit: the flag family's "a double
  run" and "only held at home"; the numbers family's call "fall to footmen"; in the execution reading Deep Wound "carried" and the
  Standing labels "a why of the attack's" and "context: the attack's good play", "a monk of his stopped" (interrupted, knocked down
  or dead), "an interrupt ready and the skill went off" (whose, and its with and without), and "kept in danger" (three rows); in the
  deaths model no unit on the counts of interrupt, condition removal and prot skills, and "context (fixed for the match)"; in the
  win model `pit_pressure_diff` and `features.table`, "strength.py blend", two "aggressiveness" lines told apart by nothing, pit
  knights and archers not explained.
- The trial (5 December, R-899): run 47580328833 on the branch at eb715782, trial = new readings (the first, 47577262932, was
  started as yes and stopped at the digest alone). Every gate holds (the review key's 323 Classic rows; 15 approved truths); the
  plays differ from the last digest in 1,008 matches and the execution records in all 1,010, the play counts and every execution
  measure the same (the round's new facts alone), and the digest is made again; every report priced from batch 18's stored
  held-out series (run 47206431538, nothing fitted); ten report files differ beyond the sixth digit of a fraction only. Merged on it
  (Fable Analysis 20), with no Train batch: the price fit is not yet good to go.
- Found and mended in head 4: a distance of 0 (an enemy on the player's own track sample) was read as no position (`or 1e9`), seven
  team-seconds of S1 with reach lost; `facts._far_d` reads it as a distance. `execution.py` has the same form in 15 places: not
  touched (it would move execution rows), put to the co-ordinator.
- Checked (5 December, R-453, R-494): the development set (82 matches) on this branch against main's engine. `review.py score` with
  main's review key: 323 Classic rows pass, none fail, the score the same line for line. `compare.py`: 6,936 plays each side, none
  gone or new; 3,724 differ, in the key `facts` alone (1,273 numbers, 2,451 split). Every other part of the output is the same but
  the new keys: 5,428 records the same; `facts` and `energy_pool` on 2,978 attempts and 1,511 deaths; the pool beside the excuse
  (`pool`, `pool_carry`, `pool_out`) in 80 matches; the match's new keys in all 82. `tested_call` does not change.
### 48. The third round's facts: from the tested hypotheses (Fable Analysis 20's specification with Fable Analysis 22's amendments, R-1056; `facts3.py`)
- What it is. Facts only, as in 47: no play moves, no new kind of play, nothing reads them (R-496), no wording, and the price does not move
  (no win-model input changes; no fit now, R-1055). Called once from `moments.match_records`, after `facts.add`: `facts3.add`. Each head
  is the kit's own script (c29_ex.py and c29.py for heads 1 to 3, c28_ex.py, c28.py and c31_stay.py for head 4, c32_ex.py and
  c32_h40.py for head 5), so that the engine gives back the builder's pool row by row; a builder's cut is a flag beside the fact
  (`pool` names each condition, `in_pool` all met), never a cut; a fact that cannot be read says so with its reason (R-460). Each names
  its hypothesis in `hyp`. Where kept: the match's record `facts3` (`held`, `four_or_fewer`, `split_answer`); `facts3` on each kill
  attempt, pressure record, backline monk's death (`monk_move`) and numbers play covering a fall to four (`four_or_fewer`, a list).
- Head 1, H57, a held team's run (`held_runs`): every held stretch of `jobs.pinned` (R-434, read every 4 s) with the base res, their
  leaving (three 2 s readings in a row with their main team above our doors on the ladder, read from the res up to 180 s past the res or
  the stretch's end; else `they_left_not_read` with the reason), the next run and its seconds from their leaving, the living before
  the res, the runs inside it and the direct results from the res over 120 s; every flag run (`tested.flag_runs`) with held at the
  leave, the runner's death and the capture, the stretch, the seconds into it and whether they had left. The 158 runs C29 did not
  read are the runs that leave in the match's last 60 s (its cut): flagged (`pool`: 60 s or more left), so 10,307 runs less 158 give
  C29's 10,149.
- Head 2, H58, four or fewer alive (`four_or_fewer`): every second a team falls to four or fewer alive from five or more (`Moments.AL`),
  where the survivors stand in the next 15 s (among own pit NPCs, in own base not the pit, outside) and up to the res, their pit NPCs
  standing and its band, the other team's count, the base res and the seconds to it, wiped or the match lost before the res, the
  living 3 s before the res, the come back (seven or more alive within 120 s of the res with no own death from the fall; the stricter
  one also none in the 60 s after the res), pit NPCs and the Lord lost, a resign (mark B, `facts.resign_mark`) and the match lost by
  play within 180 s, the match won (the replay's winner; `match_won_not_read` where it names none), the direct results.
  Pool flags: not a wipe, the res 20 s off or more, 15 s or more to the end.
- Head 3, H56, the answer to their split (`split_answer`), from the defending side: every split record of `Moments.attempts` that
  reaches the other team's base or pit: its arrival, its size on our ground (members there within 20 s of the first second two are),
  a backline monk on it (any member of the record), the answerers (ours within 1,250 of a split player on our ground for 3 s or more
  of the 30 s from the arrival), our main team at home, C29's six classes, the split's leaving (none on our ground for 10 s), the
  direct results at 90 and 180 s, and the follow (answerers on their side for 3 s within 60 s of the leaving; read only with 90 s
  left, else `followed_not_read`). Pool flags: no backline monk on the split, two to four on our ground, 90 s or more left.
- Head 4, H53 and H61, the move home after a backline monk dies away from home (`monk_move`, with Fable Analysis 22's amendment 1):
  on every backline monk's death (R-698), the group that was with him, its place (C28's kinds), the move home by `home_move` (one
  function of a group and a second: the group in its footmen, own base or own pit for 3 s running from a second within 60 s; "group
  dead first" or "not inside 60 s"; none where the match ends first), its seconds and band, own deaths before the move (after the death,
  up to and with the move's second: C28's table), the base res and its band, a res skill ready (in reach, out of reach, none), up again
  and how, `monk_back_fast` (up by a res skill inside 60 s or by the base res inside 20 s), the other team's main group at +15 s and
  +30 s (its place read from its side; on our side of the stand; in our base or pit) and C31's results at 60, 90 and 180 s. Pool flags
  in C28's order: at the main fight, seven others alive (the track's and C4's corrected stand-up count), all their backline monks
  alive, not up by a res skill inside 15 s, the group not at home, not already at its footmen, 60 s left.
- Head 5, H40 with pressure (`standing`, `second_and_monks`): each pressure record's standing (the spike going on; its death a killed
  spike's, a killed spike on him ending within 0.3 s; an attempt of its own); on every spike, burst and pressure record a second attempt
  of any kind on the same team in the 5 s before (spikes, bursts, and pressure records not after a spike, credited ones too, as c32_ex.py
  counts them) and each defending backline monk under his own attempt from 5 s before to 2 s after; on spikes and bursts whether a
  pressure record continuing it killed and when. Amendment 2: round 2 stores the target's morale as a figure (`tested_dp.target_dp`,
  with "boosted" above 0 apart from 0) on spikes and bursts only; pressure records carry none: noted, not added.
- Tested (5 December, R-453, R-707) on batch 18's 1,007 counted matches against the kit's own rows. Head 1: 2,073 stretches and 10,149
  runs the same field for field (193 runs through a held stretch in 159 matches: captured 135, returned 49, still out 9). Head 2: 1,505
  falls, 1,119 in the pool, the same falls and C29's cross-table (home 459, 206, 6; outside 21, 99, 328); differences, each from a newer
  reading: the resign and the loss by play within 180 s on 25 and 23 rows (mark B against C15's older mark), the match lost before the
  res on 2 (6e97ceeb, 75a2d31d: Lord deaths C15 set apart as "undamaged near-misses"; their come back, Lord and pit NPC rows with them),
  the match won on 1 (45dce220: both Lords died, the replay names no winner, stored as not read). Head 3: 2,282 splits reach the base,
  607 in the pool, C29's classes 161, 17, 146, 75, 106, 102, every row the same; by size 431, 130, 46 (the specification's 444 for two
  is a slip: the rows sum to 607 as 431). Head 4: 5,650 backline monk deaths, pool 483, timing 461; every field the same but own deaths
  at 180 s on one row (c17ac69f at 960.5: the kit set a death at 1128.9 apart as an end death, `Moments.over` is 1129); the band table
  (61, 69, 119, 53, 138, 21), footmen and base (18/43, 23/46, 27/92, 13/40), the before-move table and C31's 461 stay rows the same
  but that row. Head 5: 28,828 pressure records (11,987 the spike going on, 1,133 a death credited to a spike, 15,708 of their own
  with 3,899 kills, plus 343 continuations killed that no killed spike claims: 4,242); `c32_pool.json` (2,162 rows) and
  `c32_pool_wide.json` (6,497) the same row for row; agents joined on role names (the kit's engine numbered them differently).
- Head 3's two counts (no change made). (1) 877 split records have the 8 Monk as their only monk: in none is he carrying a flag at the
  arrival, in 22 at some time in the record. (2) Of 3,875 split records, 1 is made wholly of answerers to their split in the 60 s
  before and 2 are half or more (b57ab90a at 568, c9ab854e at 806), none of them among the 2,282 that reach the base. His example
  (32882ec3 at 17:41) is no split record: hook's three there are players away from the main team, which the situation page reads.
- Head 6, mending 2 (`story.py`): the match story's own resign rule is replaced by `facts.resign_mark` (mark B). Counted first on
  batch 18: the story's rule and the mark agree on no match; the mark names 98 resigns the story called Lord kills (its rule never
  fired on a real resign: the resigning team's last deaths are not in `st.death_times`, `Moments.over` cuts them), and the story named
  9 "resigns" with damage on the Lord in the last 5 s (146 to 776: 30a7c2a8, 81c3fba6, 899b9032, 953160c4, a327ac56, ad5a505f,
  cb4a420d, ddf077e9, eb6aae96). Mended: `story.py` is a report module (`cache.REPORT_LAYER`) read by the analyze, golden and
  report tools alone; no play, card or price reads it (0a683b06 now reads "hold resigns", 30a7c2a8 a Lord kill).
- Head 6, amendment 3 (count only, no change): the track's 'k' state where the engine reads it as knocked down, against the
  knockdown list (a read is unlisted when no listed knockdown lies on that player from 3.5 s before to 0.5 s after, C32's rule).
  nodes.py:111 (the deaths model's `knocked_down_now`, every living player every 5 s): 31,123 'k' reads, 3,569 unlisted; it is a
  deaths-model input, so a change moves the price: the fit's list. phases.py:162 (capacities, not healers) 88,707 player-seconds,
  11,366 unlisted; phases.py:174 (healers) 65,371, 6,375 unlisted; fights.py:165 (each death's live monks pressured by 'k' alone)
  384 of 4,662 monks with a 'k', 143 unlisted; phases.capacities and fights.assess are read by `analyze.py` alone. C32's census on
  backline monks' raw track: 27,498 runs, 21,558 listed, 5,940 not (C32: 27,483, 21,544, 5,939; the 15 runs' gap is the track's
  edge on matches the kit's older engine read).
- Head 6, amendment 4 (count only, no change): the pressure line as 225/480 of his maximum health (C32's `LINE=share`: only
  `Forensics.danger`'s line replaced, `death_start` keeps its 225). On batch 18: 28,828 pressure records become 30,361; 13,826 the
  same, 8,891 change their start, 2,404 only their end, 3,707 vanish, 5,418 appear (own kills 5,032 to 5,029). Of 16,876 deaths
  (10,388 by a spike or burst, unchanged) 383 change their kind of attempt (231 kept in danger to not kept, 152 the other way) and
  1,914 more keep their kind with another first second. Execution rows: 3 of the 44 rows in the three games of Model > Game review >
  Execution are touched, all 3 among his 37 marked rows (51683de9 at 27:12, Men's Paragon; c19f13e3 at 4:35, NwAy's Stand Mes, and
  9:43, NwAy's 8 Monk). No play reads pressure records; they are no win-model input, but the deaths' first second feeds the death
  rows he marks: the fit's list.
- Head 6, mending 1 (`execution.py`, `_far`): `F.dist(...) or 1e9` read a distance of 0 (one player on another's track sample) as no
  position, very far, in 15 places. Counted first on batch 18 (each place numbered in file order): 23,910 zeros, 23,906 at place 1
  (`attempts`' `near`, a monk within cast range of the target) in 935 matches and 4 at place 5 (`attempts`' attackers near the target,
  for Deep Wound carried); none at the other 13. Every zero at place 1 is the target measured against himself (a sample of 15
  matches: 298 zeros, all the target, none between two players): read as 0, the target would join his own list of monks near him
  and the attempts' missed chances ("pressure" on a monk near him, the interrupts' "by") would change on 831 matches. That is no
  distance mended but a change of what the list means, so the target is kept out of it as before (`a != tgt`, Claude's choice).
  Mended: `_far` reads None as very far and 0 as 0 in all 15 places. On batch 18 this moves Deep Wound carried on 2 kill attempts
  (10ee28cd, 7705f6af) and the same two fail rows, nothing else (checked on those and 8 other matches, the whole record compared);
  no play, Classic row or win-model input moves.
- Checked (6 December, R-453, R-494): the development set (82 matches) on this branch against main's engine (c8977b94).
  `review.py score` with main's review key: 323 Classic rows pass, none fail, the score the same line for line. `compare.py`: 6,936
  plays each side, none gone or new; 56 differ, in the key `facts3` alone (numbers plays covering a fall to four). The records, the
  matches and the errors the same; the execution part (`flag_cost`) the same but the `facts3` keys. With the mend on (2d901626): the score the same, and
  the whole output the same as without it (neither moved match is in the development set).
- The trial (6 December, R-899): run 47612590887 on the branch at 19ab841d, trial = new readings, add_batch = no. Every gate holds
  (the review key's 323 Classic rows pass; 15 truths hold, none fail); the plays differ from the last digest in 1,008 of 1,010
  matches with the same count in each (the `facts3` keys), moments in none, the execution records in all 1,010 and every execution
  measure in none; the digest is made again. Priced from batch 18's stored series (`winmodel_series_run47206431538`, 7,861 of 7,861
  positions, nothing fitted); three report files differ from the branch's in the far digits of a fraction only. The families job's
  coverage step stops on round 1's `tested_after_cap` (an entry with no time or team; the same in round 2's trial 47580328833): not
  this round's, left to the lane that owns `tools/golden/coverage.py`. Fable Analysis reads it before any merge; no Train batch.
- Decided by Claude this round (R-899; for him to overrule): the facts in a new module `facts3.py`, under a `facts3` key everywhere;
  a pressure record whose death is credited to a spike still counts as an attempt for a second attempt and a monk under attempt
  (c32_ex.py's own count); the match's winner read from the replay's meta (none named: not read); resigns by mark B in head 2 (C15's
  older mark differs on 25 rows); own deaths before the move counted after the death up to and with the move's second (C28's table);
  the other team's place at +15 and +30 s read from its own side (C31); the target kept out of his own "near" in mending 1;
  amendment 4 counted with C32's patch (only `Forensics.danger`'s line).
- For the fit's list (R-1055): amendment 3's `knocked_down_now` in the deaths model (3,569 unlisted 'k' reads), amendment 4's share
  line (it moves death rows he marked), and 47's end-death cut.
- Round 8, item A6 (fa39-read-2 section 3; card 17; branch `r8-death-facts`): `second_fight(M, plays, attempts, pressure)` sets `facts3["second_fight"]` on every
  numbers play of the second fight (`fight` "second"): over the play's seconds, with the players the engine counts in that stretch at each reading, each pair
  [this play's team, the other]: damage, skills and attacks started on a counted player of the other side, players, damage dealers (not a backline monk,
  R-698), the smaller side by the play's own numbers and whether it has a damage dealer, kill attempts (spike, pressure) on a counted player and deaths.
  No play reads it and none moved (R-496); a stretch not found stops the run (R-460). Development set: 29 plays, `facts3` alone changed (`compare.py`);
  9 with no damage dealer on the smaller side, 13 with a kill attempt, 2 with a death. Its figures equal r8-measure-B item 3's at HC v Men 17:26.

### 49. Round 4 joined: the state each second, its stretches, the moments found from it, and R-1064 in the kill ratios (R-1070 to R-1085; branch `engine-round-4`)
- What is joined (branch `engine-round-4`, from c8fb1857). Each piece was joined from its own branch and checked before the next:

| commit | piece | what it brings |
|---|---|---|
| 08b5c066 | 1 | `situation.py` from r4-1 f4a7eccb, with a marked spot `R4-JOIN WEAPON SWAP` |
| 22738272 | 2 | `flagstate.py` from r4-2 d27fc196, and the joiner's state |
| f1641bab | 5 | `jobstretch.py` from r4-5 37375768 |
| 0447d0bb | 6 | `tested.py` from r4-6 f4dfc837 |
| 84836627 | 7 | `facts3.py` and `energy.py` from r4-7 75093737 |
| a3496205 | 4 | `statemoments.py` from r4-4 c0ca4a5b |
| e55b0435 | | piece 1's two boundary fixes |
| 0861bc35 | 8 | `flagchain.py` from r4-8 e2354d82, rebuilt to read level on the holds of the stand |
| 3e96d778, 58990c40 | | Fable Analysis 26's mend 1: away, split and defending judged against `main_team` (R-335); a player dead at t is never main |
| 19c25e60 | | mend 2: "going back" from the engine's set-off |
| 1aca313a | | mend 3: a split from `members[].left` |
| 17710987 | | mend 4: `waiting_at_stand` from the flag's own standing, `scoreboard_backup_flag` beside it |
| 806b22f7 | | mend 5: a late next flag sized on the wait beyond 10 s plus the walk lost; `own_stand_s`, `boosts` |
| 561c4974 | | mend 6: a link's moments over its span for a late next flag and a flag held in hand |
| 3394f775 | | fault A: a player's place against the main team read at a second where he is alive or dead as at t |
| 369bcc46 | | fault B stored only: `split_end` and `in_main_team_at_end` on "back from a split" |
| 63cb968a | | the day review: every backline monk's pool is 62 (R-1075); piece 7's "own single high" dropped |
| d77be0ad | | the day review: `in_main_team_at_end` read at the first main team kept after the split span ends |
| b18af784 | | the day review: no "next flag late" link while a team holds its own stand through its own boost; a chain read back to an earlier chain's reset stores only the links after it |
| be73a63f | | the day review: a job taken or lost, and players on our ground, hold 20 s before they are a moment (R-1080) |
| f564b8dc | | his 79 commentary calls as test rows (`data/commentary/denning_calls.json`) and `tools/golden/accept_calls.py` |
| 4c481df8 | 3 | r4-3 cd815353: R-1064 in the kill ratios, by the second (R-1077); `common.weapon_character` with the caster assassin (R-1072) |
| 413e9885 | | the weapon swap: `situation.WEAPON` is `common.weapon_character`; the stand-in `weapon_standin` is gone |

- How the state is kept (`moments.py`: `round4_state`, `round4`, called from `match_records` after `facts3.add`, into the match's EXTRA).
  Every second from 0 to `Moments.over` the joiner reads `situation.groups_at` and `away_at` (piece 1) and `flagstate.flag_at` and
  `defender_at` (piece 2). A stretch is a run of seconds over which no discrete field changes (`_r4_key`): each group's players, job and
  two-more job; each away player's why and running phase; each flag's standing and carrier; the stand's owner; who may cap; the defenders
  and their states. Places, the lead and the clocks are left out of the key, because they move every second. ENGINE_NOTES 12's flicker rule
  (JOIN_S = 12) is applied to the stretches: a run shorter than 12 s whose neighbours carry the same key is absorbed into them. The lead
  and the boost clocks are kept every 5 s (`R4_CLOCK_S`). Agent numbers are turned into "TAG Role" names at storage (`_r4_names`,
  `R4_AGENT_KEYS`, `R4_AGENT_MAPS`); the defenders' long "how" strings are stored once, beside the stretches. Switches (`R4_JOINED`):
  state, job_stretch, state_moments and flag_chain all on. job_stretch: `jobstretch.stretch_facts` on every stretch in which a side holds
  the job with its weapon carrier out (`round4_job_stretches` follows a group by the players it keeps). state_moments: `statemoments.find`,
  with `tested_after_cap` from piece 6. Size and time: Men v HC about 870 kB of state, about 18 s a match in all.
- R-1064 in the kill ratios (piece 3). `common.weapon_character(m, a)`: primary Warrior, Ranger, Dervish or Paragon (R-344), or an
  Assassin with two or more attack skills of any kind on his bar (R-1072: axe and dagger assassins alike; fewer is a caster assassin,
  his words "primarily NOT having dagger attacks"). The any-attack cut was decided by Claude for him to overrule: on the dagger types
  alone, 20 A/W melee bars (Decapitate, Bull's Strike) read as casters. Counted on the 1,007 counted matches: 173 whole Assassin bars,
  0 at exactly two dagger attacks, 20 at exactly two attacks of any kind (all A/W melee), 12 caster bars. A bar not seen whole with
  fewer than two is read as a weapon character and listed (`weapon_not_read`, 1 bar: R-460, said, never silent). The state
  (`situation.WEAPON`) and the plays tell a weapon character by this one function since 413e9885; on the development set the swap moves
  no stretch (the stand-in read the same carriers), only the stored name `state.weapon`.
- By the second (R-1077): `common.carriers_out_over(m, st, ids, t0, t1)` counts the weapon carriers in a group who carry for the greater
  part of a play's seconds (a tie counts the fewer out); they are out of their team's damage in `jobs.split_plays` (the split, the
  defence and both main fights, over a phase p0 to p1), in `jobs.numbers_plays`' `kill_on` (from the play's start to `numbers_end`) and
  in `facts.ratio_plays` on a numbers play. `facts.level_seconds` is read each second. The count before is kept beside as
  `main_damage_all` and `ratio_met_all`. `common.line` is not changed. Decided by Claude: the greater part of the seconds, over "the
  job is kill when the ratio is met on most seconds", so that the stored counts and the scenario's text stay one number the job agrees
  with; with one carrier, nearly every case, the two give the same job. Traced: Men v NwAy 4:22 to 11:12, NwAy's Dervish carries 24 s
  of 410 and counts back in, so the play he marked correct (f1-c19f-10) reads as before.
- **R-1077 is not finished here** (Fable Analysis 27). A play has one job, so any one job for a play rounds the seconds off: a Warrior
  who carries 60% of a two-minute numbers edge leaves his team the ratio for nearly 50 s, and the play reads "keep them busy, a kill is
  not expected of it: met". It is finished by the next round's item 11, where the kill to make is a level read each second and a play
  carries the seconds at each level, and the plays move once. Until then nothing reads those "met" as a team doing its job (R-496).
  By R-1085 such a carry may be the mistake itself (the flag carried in on a weapon character where a hand-off or a drop was open), so
  **the 14 plays whose job moved below are the first pool for R-1085's new kind of moment**, not credit to the team.
- **The group itself is still read at one second** (a split phase's middle, a numbers play's start): only who carries is read over the
  play. That is the handover's caution 4; the next round's items 9 (the joining of players into fights) and 11 cure it.
- The day review's mends (R-1075, R-1080; no play moved by any of them):
  - Every backline monk's pool is 62 (R-1075). Piece 7's own single high (read on three or more samples) is dropped with its records.
  - `in_main_team_at_end` is read at the first main team kept (every 2 s) after the split span ends; at the step holding the span's last
    second he was still on the split, which is why it was False on all 968. On the development set, by "back from a split" entry, ended
    by the main team joining: 119 in the main team, 237 not (fault B as Fable Analysis 26 defined it, down from 356); left 90/317;
    routed 20/150; killed 4/30; match ended 0/1. Still stored only; fault B itself waits for the next round.
  - The chains: no "next flag late" link while a team holds its own stand through its own boost (a loss later counts the wait from the
    loss, `needed_from`); a chain read back to the same reset as an earlier chain that ends no later stores only the links after it
    (`continues`, `to`). Links 4,661 to 2,770, "next flag late" links 1,011 to 579, chains 586 unchanged. Left: a chain can still share
    links with a stretch behind that ends after it (hdm v Men, the boost at 5:54 inside hdm's stretch behind 0:29 to 10:11), because
    stopping it means choosing one story over the other.
  - Lengths at 20 s (R-1080), measured in his three commentary games: the stays on our ground he called lasted 20 to 332 s (9 stays,
    shortest 20, lower quartile 21, median 47); the job he called held unbroken in the stored state 4 to 58 s (13 of his 15 RATIO calls,
    median 14; joined over gaps of 12 s or less, 6 to 210 s, median 44). Nothing points above 20 s, so both go to the floor of 20 s.
    "Nothing done" after a cap stays at his 10 s (R-1057). The stored job flickers far faster than he reads it: that is the joining of
    players into fights (item 9), and no length mends it.
- Piece 1's boundary fixes (e55b0435, off by one, not a new rule, R-465): a carry that begins within second t counts in t, and a death
  within second t counts in t. Found by the acceptance harness; plays unchanged.
- What the development set holds now (82 matches, at 413e9885): 6,297 state moments, 4.10 a match-minute (7,416 and 4.82 at 369bcc46,
  before the 20 s lengths): job 2,296, flag 1,392, free 719, nothing 1,520 (c, free with the flag at home and no pickup 493; b, the job
  held with no kill attempt 483; a, capped and nobody sent 371; d, outnumbered and neither attacking nor leaving 173), on our ground 370.
  24,201 stretches; 586 chains. The engine still stores about twice as many moments as he calls (in his span: hdm v Men 4.14 a minute
  against his 3.97; Men v HC 5.51 against 2.86; Crew v hook 5.77 against 2.89).
- Tested against his 79 calls (`data/commentary/denning_calls.json`; `tools/golden/accept_calls.py`, about 5 minutes on the three
  games). At f564b8dc: a moment of his kind found for his team at his second 79%, for the other team 11%, none 10% (71 tries); with his
  calls moved 45 to 150 s each way, 68% / 14% / 18% (617 tries), the rate at seconds where he made no call. Fields: 67 same, 38 differ,
  51 shown, 42 absent, 83 not state fields. (At 58990c40, before the 20 s lengths and the moved-seconds line: moments 60 yes, 7 for the
  other team, 4 no.) Read by hand at 58990c40, **12 real differences** from his calls are left: C17, C18, C23, C25 (fight linking holds a
  player who has left, or which part is the main team), H19, H23 (a flag held at home), M26, C26, H16 (who splits and who answers, and
  a split dated), C5 (the opening count), and M28, C15 (his flag words against the tally, R-408: the team he calls ahead does not hold the
  stand and has its next flag nearer); and **four missed moments** as a class of their own (H21, C2, C13, C19: no state moment of their
  kind within 15 s). Four of the seven wrong-group calls the state was built for still differ because `Moments.fights` joins players who
  stand a walk apart into one fight (item 9).
- Checked after every commit: the development set, 0 errors; `review.py score` with main's key, 323 Classic pass; `compare.py` against
  the run before. Plays unchanged by pieces 1, 2, 4, 5, 7, 8 and every mend; piece 6 changes 1,624 plays, all under `tested_call`.
  Piece 3 with the swap, against f564b8dc: 6,936 plays to 6,935, 1,560 changed (1,273 numbers, 287 split), nearly all through the new
  `facts.ratio.main_damage_all`. Matched on call and side: 10 split plays gone and 9 new ("the main fight can kill" and "attacker's main
  team" plays), and 14 plays whose verdict moved, every one a team whose weapon character carries for most of the play, from "Kill with
  the numbers while their players are away" (or "Kill or take NPCs", "Take NPCs or kills") to "Keep them busy and lose nobody (a kill is
  not expected of it)", met False to True in 12 of them, ruled True to False in all 14: hold v BcS 18:38, OG v cope 5:50, BcS v hook 0:48
  and 2:14, Men v NwAy 4:50, RACK v chic 5:14 and 13:42, hdm v 옷옷옷옷 5:06 and 13:56, 옷옷옷옷 v Team 22:58, NwAy v hook 2:10,
  Crew v Team 1:10, True v One 4:20 and 12:32. **None of his marked rows moves** (no review-key row sits on a play whose job, met,
  ruled, answer or presence changed; the four that moved under piece 3 as first built read as before again). Keys that moved on the
  plays: the `facts.ratio` counts (`main`, `main_damage_all`, `defence`, `split`, `at_main`, `at_split`, `at_main_not_read`, `hyp`),
  `beside` (`main`, `main_can_kill`, `defence`, `split`, and on a split play whose neighbour came or went `carried_s`, `chased_until`,
  `flag_lead`, `gained_elsewhere`, `lost`, `phase`), `scenario`, `split_damage`, `defenders`, `defending_monks`, `job`, `met`, `ruled`,
  `tests.*`, `any_of.*`, `answer`, `call`, `side`, `who`. On the match record: `level_seconds`, `level_windows`, and, downstream of the
  moved plays (play ids and the jobs they follow), `execution`, `excuse.kill_jobs`, `split_targets`, `split_holds`, `escapes`, `snares`,
  `even`, `energy.plays`, the moments' `alloc` and the state moments' `tested` links; `state.weapon` names the function.
- The trial (one, on GitHub, R-899; nothing taken in, R-1055): run 47874706915 on engine-round-4 413e9885, `trial` = new readings,
  `add_batch` = no, `pick` = 0; success, 2026-12-07 17:40 UTC; output on the branch `trial-output` (864eff74). 1,010 matches read (3
  kept as tests only, R-866), 0 errors, 58,326 plays, 45,977 moments; the digest made again (77,581 execution records). The gates: 323
  Classic pass, 0 fail (9 history rows do not hold, reported, blocking nothing; 129 hold); the known truths 15 hold, 0 fail; no gate
  failed. The self-check (R-488): 11 times a player is counted in two fights at once for 12 s or longer, in 8 of the 1,010 matches (0 on
  the development set; not traced, and no earlier trial's figure is kept to set it against). Against the commit's report files, 2 hold a different reading:
  `excuse_cases.json`, the kill jobs (did not kill 4,482 plays to 4,386, killed 1,761 to 1,765: piece 3's jobs moved from a kill to
  "keep them busy" over the 1,010 matches); `execution_cases.json`, the split's side readings (531 counts and 1,680 fractions; one verdict,
  their strips against net kills 90 s on, "reads backwards" to "fails"), downstream of the split plays that came and went.
  `main_fight_cases.json` and `split_cases.json` differ beyond the sixth digit only. The price used is the stand-in's (R-904); the win
  model's held-out test: 83% right, log loss 0.3813 against 0.494 from the strength gap alone.

- Round 6, item 4 (branch `r6-flags`; R-1081, R-1095; brief `docs/fable/round6-item1-brief.md` section 6; mends from Fable Analysis 28's
  read, 8 December): `flagstate.py` gains stored readings, judged by nothing (R-496).
  - `run_at(M, t)`: each team's flag in the four words of `flag_at` and, while it is out (carried, or in hand at the stand), the carrier's
    running seconds to the stand (`run_s`, his distance over CARRY_SPEED; 0 in hand at the stand), the distance's source each second
    (`dist_how`: "walked", `hallmap.walk` to the stand, else "straight line: no walk from here") and `towards`; `diff_s`, team 1's less
    team 2's while both flags are out; `next_s`, each team's seconds to its next cap from wherever its flag is (out: `run_s`; at home or on
    the ground: the nearest living player's walk to it at RUN_SPEED and the flag's walk on to the stand at CARRY_SPEED), `next_diff_s`;
    `lies_in` for a flag on the ground (own base, field, stand, enemy base); and `gaining` (R-1081), the team nearer its next cap on
    `next_s` while it is not ahead on the tally, read only while a flag is out on one side at least. Speed skills are not read: every
    carrier walks at CARRY_SPEED and every walk to a flag is at RUN_SPEED.
  - "In hand at the stand" (the standing of `flag_at`, and so the stored state) reads the capture's own reach: the carrier stands within
    CAP_REACH = 250 (straight line) of the stand (`hallmap.stand`), not in the labelled stand or greater stand areas as first built
    (`IN_HAND_BY` = "area" keeps the old reading for counts; without a labelled hall there is no stand point and the area reading is used).
    Measured: the capper's distance to the stand at the second of the capture (the nearer of the two whole seconds around it), at all
    1,020 captures of the development set: median 69, 90% within 154, 99% within 237, 8 beyond 250 (six runners still moving, 255 to 316,
    and two data faults of 6,461 and 9,085). The rest of the rule is unchanged (R-482: always for the stand's holder; for the other team,
    kept there HOLD_S, or left without capping, or capped BOOST_LATE_S or less before the holder's boost). Under the area reading, 607 of
    the 1,020 captures, and 87 of the 119 that moved the lead by less than PART_RUN_GAIN, had seconds "in hand at the stand" further out
    than reach (11,464 of 12,566 such seconds on captured flags): the labelled areas reach far past where a capper stands. Flag-seconds in
    hand at the stand on the development set: 14,715 under the areas, 623 within reach; the rest now read "carried", most of it a backup
    waiting a second or two from the stand. `jobs.flag_plays` keeps its own reading (not this lane's file). One v ohno 0:41 to 0:52: One's
    Mesmer stands 1.2 to 1.9 s from the stand and the standing turns between "in hand at the stand" and "carried" as he moves.
  - `lying(M, tm, t)`: where a flag on the ground lies, from its last carrier's last position, or, for a flag put down before the match
    clock (no positions then), from gvg.report's flag object recorded at the put-down (`Match.extras().flag_objects`, R-481). Checked
    first (R-707): at 943 put-downs of the development set (captures left out, where the object reappears at a spawn), the flag object
    within 1.5 s against the carrier's position: median 119 apart, 645 within 200, 824 within 300, 925 within 1,000 (the far ones match the
    other team's flag object). Read so on 1,108 team-seconds; 1 put-down with two objects at once is not read, said. The place: own base,
    field, stand (stand or greater stand area), enemy base, by `hallmap.place`. Flag-seconds on the ground: own base 31,840, stand 6,423,
    field 1,955, enemy base 495. A flag lying in its own base reads "on the ground" (where it is) and counts as at home for whether a team
    can run (`decisions.could_run`, R-1014) and for keeping eight (C1b in `decisions`), by `home_for_run` (Fable Analysis 28).
  - `cap_links(M)`: every capture with the capping team's lead just before and with the cap landed (sized as `flagchain` sizes a cap link),
    `held_s` (the seconds the stand had been held by the other team when it was taken, from `flagchain.holds`; None on a free stand: read on
    933 of 1,017; stored for "gaining across exchanges", which is asked of him, and called nothing), and every chain whose span (reset to
    `to`) holds it, with its place in that chain's story. Every capture in a chain's span is a link (Fable Analysis 28, mend 2): one that
    moved the lead by less than PART_RUN_GAIN (a flag already in hand counts a full flag, R-408, unchanged) is marked `small` and has
    `stored_in` None, because `flagchain`'s own stored links still leave it out (that file is not this lane's). 1,002 of 1,017 captures are
    links (114 of the 119 small ones); 15 lie in no chain's span.
  - `record(M, over, nm)`: the per-second block stored as `decisions.bodies["flags"]` (standing and carrier, the stand's owner, `run_s`,
    `towards`, `dist_how`, `next_s`, `next_how`, `lies_in`, `diff_s`, `next_diff_s`, `gaining`, `caps`; about 15 to 50 kB a match).
  - TOWARDS_S = 3 s (decided by Claude, accepted by Fable Analysis 28 as a smoothing that judges nothing): "towards" when the carrier is
    nearer the stand than TOWARDS_S before (or than at the carry's first second, if it began since; not read at that second). On the
    development set, of the carried seconds with a distance: at 2 s, towards 42,351, not 14,039, not read 3,571; at 3 s, 43,515, 12,880,
    3,566; at 5 s, 44,731, 11,675, 3,555. The choice moves about 1,200 seconds each way in 60,000; nothing reads it.
  - Decided by Claude (accepted by Fable Analysis 28): `next_s` and gaining read a flag at home or on the ground too (on "both flags out"
    alone his Men v HC 9:49 gaining call is not held: HC's flag is at home); gaining needs a flag out on one side at least (with both at
    home, SKT v Team 0:50 to 5:19, `next_s` alone read a team "gaining" with no run under way).
  - The development set (82 matches, 92,250 match seconds), at the mends: flag-seconds at home 83,121, carried 60,042, in hand at the stand
    623, on the ground 40,714; every carried second with a living carrier has a walked distance (no straight line used); `next_s` not read
    on 215 team-seconds (133 no living player with a place, 81 a dead carrier, 1 two flag objects); gaining 30,496 s.
  - The checks of the brief (in the hand-in): Men v HC 9:49 gaining Men; Crew v hook 3:45 gaining hook in both games of that name,
    fae27012 and 07b6b99a; hdm v Men's chain calls (H18 3:53 reads Men gaining second by second, where he called hdm; his sense across
    exchanges is the `held_s` trend: Men's holds 68, 66, 30 s, hdm's 10, 13, 18 s); One v ohno, ohno's flag lies in its own base from
    before the clock to 4:10 (placed from the flag object, `next_s` read), One's flag in hand at the stand from 0:32 with nothing capped,
    returned at 0:53.6, and ohno's first capture at 5:08 a small link; SKT v Team, SKT's flag carried to 0:11 (not in hand: 2,828 from the
    stand), put down and returned at 0:23.5. The two facts first filed wrong in R-1095 were Fable Analysis 28's, corrected on main
    aa3cb71b; the reading was left as the replay shows it.

### 50. The kill to make as a measured rate: the record (round 5, item 11; R-1084, R-1086, R-1088, R-1089; `killrate.py`, branch `r5-ratio`)
- What it is. A stored record only (`moments.R5_RECORDS["kill_terms"]`, stored as `kill_terms` beside round 4's records); no play, job, call or
  result reads it (R-496). The reading's own module is `killrate.py`. For every second to `Moments.over`, every fight holding both teams
  (`situation.groups_at`), each side: bodies, attackers (`attackers_n`), damage, monks and hybrids in halves, its lower backline monk's band,
  who is away and why, its cause class and the other side's, the player difference for its own kill, the terms and R-1083's label as ruled.
  Each fight-second also carries `traded`, `main` and `sound`. Stored as exact stretches (no flicker rule): a run of seconds with the same players
  and every field the same.
- Built on Builder C2's definitions (r5-C2, the co-ordinator's answer 1), not redefined: bodies leave out any player `away_at` calls running; the
  Ritualist is told by T2b's rule (`rit_class`); a weapon character for R-1064 is `common.weapon_character` or a spear Ritualist; the terms read
  their monks as backline monks and healing Ritualists plus half the hybrids (his words, R-1074), with the hybrids kept beside so R-1088's
  small-fight reading can be made; C2's bins; C2's sound rule and main fight; the cause over both sides named as C2 named it, counted in players.
- The main fight is read from who is away (Fable Analysis 27, digest 2, section 2: the "one group" test is not needed for the main team at
  eight on eight): `main` is the group holding most of each team's main team (its living players `away_at` does not name), the same group
  for both; `sound` is the main fight with nobody on a split or answering one. C2's own rule is kept as `c2_sound`. On the development set:
  76,775 main fight-seconds; 33,969 sound against 20,768 by C2's rule. Small-fight rows wait for item 9's groups.
- The state of a side (digest 2): the same players on both sides with the same attackers. `state_t0` is its first second; the terms carry the
  seconds into it (10 or under, 11 to 20, 21 to 40, over 40, digest 2's bands) and both sides' lower monk bands at its start; the bands at
  its end are stored beside and are never a term, since a term read at a second cannot know the state's end.
- Kills ahead so far (Fable Analysis 27, digest 3, point 1): each side's `kills_ahead`, its team's kills less its deaths, both read from the
  deaths before the second (never that second's), with `kills_ahead_band` (behind or level, 1 to 3 up, 4 or more up). A field and a cut of
  every table, never a term of the lookup.
- The name (R-1090): once the table exists, a side's name is read from the edge of its held-out cell: "expected" where the edge's 90% range
  lies above nought, "even: kills both ways" where it holds nought, "not expected" where it lies below; `label_ruled` stays beside only to count
  where the two disagree (one says "expected" and the other not). On the development set: five on three at eight on eight reads even from the
  edge and expected by `label_ruled` on every second.
- Dealers on a backline monk (item 14a's fields, digest 2, section 6): `kill_terms.on_monks`, for each backline monk each second, the enemy
  dealers on him by attacks and damage (attack starts and damage rows) and by any act (also cast starts and skills landed): a living dealer
  is on the living enemy player his last such act was aimed at, for 3 s; lengths not cut. Stored as runs by the monk, not in the fight's
  stretches (inside them a match's record was 1.95 MB; beside them the runs are about 10 kB).
- The table (made from the checkpoint's run, never in a chat): each cell stores our kills a minute, theirs on us in the same seconds and
  the edge, each with its range by drawing whole matches again. Fall-back: the cause; then every band; then the seconds into the state;
  then the difference; then the size. With nine terms the full cells are thin (on the development set most seconds read at "no band").
- The size of the fight is a term (R-1089): the larger side's bodies, four or fewer, five or six, seven or eight.
- Kills: a death at second t is credited to the other side of the fight the dead player was in at t - 1.
- The rates (each side's usual kills a minute on its terms, the other side's, the edge) are not in the record: they need the table over the
  counted matches, read for a match from the folds that do not hold it (`cache.fold_of`). The fall-back for a cell under 30 matches: drop the
  cause, then the band, then the difference, then the size. No `label_rate` until he rules (R-1089).
- Stand-in: R-1083's "low on energy" has no figure; the lowest band (12 or under) stands in (`LOW_BANDS`) until he gives one.
- Known: `situation.away_at` marks a team's players "other" when its main team is a split group (Crew v hook 7:24: Crew's main team is the five
  on the split, the three at the stand are "other"); the cause then reads "other". Not classed here (round 4's reading).
- Checked (7 December, development set, 82 matches): the record off against on, 0 errors either way; `review.py score` with main's key, 323
  Classic rows pass, the score the same line for line; `compare.py`, 6,935 plays the same, none changed, gone or new; every stored key the same
  but `kill_terms`. The record: 1,463 kills credited, 256,032 side-seconds, about 0.53 MB a match as written (first form); a side's band not read on 11% of
  side-seconds (a monk with no sample in the 15 s window); 1,400 side-seconds hold a Ritualist that T2b's rule tells no kind of. On the dev set
  his examples read as C2's on the counted pool (five on three a player up 0.67 a minute against C2's 0.69; two damage on one monk three on two
  0.37 against 0.32): a check that the record carries C2's cuts, not a result.
- Checked again (7 December, after the state, bands, main and dealers): development set 0 errors; `review.py score` with main's key, 323
  Classic rows pass, the same line for line; `compare.py`, 6,935 plays the same; every stored key the same but `kill_terms`; the record
  about 0.78 MB a match as written (0.84 MB with kills ahead so far, checked the same way).
- Runs on this machine: run them with `py -3.14` and `PYTHONUTF8=1` (the default 3.12 has no scipy, and every game fails as if the pool hung).
  `moments.py all` stops after each worker's fourth match (the pool's `max_tasks_per_child` on Windows); the run is taken up again where it
  stopped (`docs/engine_notes/44-round-2.md`).
- Round 6, item 3 (branch `r6-killrate`; brief `docs/fable/round6-item1-brief.md`, section 6): two more stored fields on each side of each
  fight, read by no play, term, label or table, and no win chance anywhere. `strength_gap`: the team's strength gap before the match from its own
  side, `strength.strength_gap`'s blended gap read as `nodes.py` reads it (each gap from results before the match; read once a match, never
  refitted here), the same on every second; `strength_gap_not_read` says why where there is none. `monks_dp`: {backline monk: death penalty %}
  for the side's backline monks in the fight at that second (negative, the part of his morale below nought, as `features._dp_monks`; a boost
  counts nought, R-966); {} with no backline monk in the fight; a monk who has died before the second with no morale row at or before it is not
  read and is named in `monks_dp_not_read` (R-460). Monks are stored by name (`moments._r4_name`, read, not changed), since `monks_dp` is not
  among `moments.R4_AGENT_MAPS`; both fields are in the stretch key, so a stretch ends where either changes.
- Checked (8 December, development set, 82 matches, Python 3.14, against main f7a4cae6's own run): 0 errors; `compare.py`, 6,935 plays the same,
  none changed, gone or new; every stored key the same but `kill_terms`, whose seconds are the same but for the two fields; `review.py score`
  with main's key, 323 Classic rows pass, the score the same line for line. On 256,032 side-seconds: neither field unread anywhere; a monk
  with some death penalty on 50,891; no backline monk in the fight on 40,157. The record 0.91 MB a match as written (0.84 before).
- The monk ratio table made again from this record (a scratch script outside the repository, the co-ordinator's notes `r6-killrate/`): by
  kills ahead, by the strength gap alone, by their monks' death penalty alone, and the two together, each cut cell with its seconds and
  matches so thin cells are seen. Its cuts are the table's, not the engine's; on the development set it is no finding.

### 51. Each decision read by what it did to the numbers: the record (round 5, item 12; R-1084, R-1014, R-1078, R-1081, R-1085 to R-1087; `decisions.py`, branch `r5-decisions`)
- What it is. A stored record only (`moments.R5_RECORDS["decisions"]`, stored as `decisions` beside `kill_terms`); no play, job, call or result reads it
  (R-496). The reading's own module is `decisions.py`, built on item 11's branch (`r5-ratio` 573a47b3). His words: "we just need to make sure the decisions
  that create these situations (flags, splits, etc.) are shown"; so the unit is the decision, not the moment.
- The kinds, each with its window (Fable Analysis 27's four answers, digest of the second batch, section 5):
  - flag run: set-off (R-546; the pickup where none is read, `set_off_read`) to the last serious carrier back with his main team for R-350's 12 s, or dead;
    a runner who sets off again first ends it there. The run again after our cap is this record with both clocks (`our_cap_before`, `wait_from_our_cap_s`).
    The flag held in hand at the stand by the stand's holder is a field on it (`held_at_stand`: carrier, his kind, seconds), not a kind.
  - double run (R-1078): the second runner's set-off to both back; `late` when he set off after the cap; told by the life's form or a set-off before our cap.
  - after our cap: one decision a cap, with no class cut by a label (Fable Analysis 27, digest 3, section 4): from the cap to what ended the wait (our
    set-off, the lead gone once it was ahead, a boost, a death on its side, our next cap, the match over); the wait to our set-off in seconds (negative for a
    double run); `held_s`, the seconds in it meeting C1b of brief-r5-counts, kept as seconds; R-1014 at the cap (`could_not`, with why); each team's away at
    the cap by why (R-557: a wait with the other team already down stays in, its cause beside). Readings choose their lengths and show the spread.
  - flag on the ground: our flag lying after our cap, ahead, nobody of ours going for it; where it lies (`place_at` and position) and who dropped it, how.
  - split and answer to a split: as round 4's split records give them (`Moments.attempts`, its `left`: on the old groups); the answer in halves (nobody, a monk,
    a damage dealer, more). Where both teams have players out, the other team's splits are named with item 10's three tells (`both_out`) and nothing is called.
    Round 10, item 2a: the answer's start is the first second a named answerer is defending **this** split (this record's answer from its told second,
    `facts3.split_answer`'s answerers from its arrival for this split); `situation`'s "defending" pools every split of the other team, and 55 of the 72
    answers that started before their told second (builder A's step 0 trace) started on an earlier split's defence that had ended before this one was told
    (Men v hold: Men's Ranger from 18:51 on hold's split of 17:38 to 19:14, for hold's split told 20:20; now 20:20). Tested on the 82: of the 72, 30 start
    at the told second, 18 after it, 1 not read, 23 before it by 1 to 10 s, each with `stood_on_their_ground_before_told` (seconds, `facts3`'s arrival;
    no clamp: the split stood there, and `facts3`'s window reads from 10 s before the told second, so ten sit on its edge: item 1's arrival is to replace
    it, in `facts3.py`). Answerers never read defending this split are `not_read` "answerers named, none read defending this split" (Dz v Team 6:38, the
    one, a test of item 3). No other answer and no play moves; the other kinds differ only in `overlaps`, and the ids and `cells` indices renumber.
  - flag in a fight (R-1085): a carrier whose flag is "carried" in a group holding enemy players, to the cap, the hand-off, the drop or his leaving. Branches
    carried in, handed off, dropped (no fault, a trade each); the flag's fate after; seconds his team's terms read with him counted and without
    (`carrier_counted_label_s`, `carrier_out_s`).
- Every decision: `kills_ahead` at its start (their deaths less ours before it; behind or level, 1 to 3 up, 4 or more up: digest 3, section 1); `numbers`
  and `before` (the 30 s before) from who is away in the stored state, final, with a runner away only once he has left his team (r5-runs' item 4: from the
  first second of his errand at which he stands more than `common.FIGHT_RANGE`, 1,300, from every living team mate not on an errand, to the errand's end):
  seconds at each body difference at the main teams,
  seconds a body down and up, every death with its side, whether at the main team, the difference then and the seconds into that difference (`s_into`,
  `s_into_cut` where it began before the window), the first death (its side, when, the seconds a body down and up before it) and the deaths each way
  after it (an end rule that stops on a death biases what follows); `fights` and `fights_before`, item 11's terms by fight (main fight, a fight with its players, another),
  each side's seconds by label and by terms cell and its kills, marked on the old groups; `elsewhere` (the tally, its parts and gaining, R-1081, at start
  and end; NPCs taken and lost; boosts and caps); `band` (each side's lower backline monk in its main team at start and end, read as item 11 reads it, `killrate._band`); `could_run` (R-1014 at the start; at the cap
  for "after our cap"); `prev`; `overlaps` (every other decision of the team whose window meets it: each carries its whole window, nothing shared out);
  `no_kill` (the job-stretch records over the window; the link only, no cut-off for "well above").
- The usual kills on those terms are not in the record: they need item 11's table over the counted matches, read by folds. The terms seconds are stored
  so that pass can price them.
- R-1014 is an engine function here (`decisions.could_run`), read with no hindsight: the runner is the player who has carried most so far; the pace is the
  team's captured runs so far (his own first), over the walk from where he set off to the spawn and on to the stand; the time test reads the walk from where
  the player stands now. With no captured run yet the time test is "not read", said.
- Each terms cell of item 11 is stored once a match (`cells`); a fight's `terms_s` keys are its indices.
- `bodies`, one block a match beside `decisions` and `cells`, for the flag-run page to read from a trial (r5-runs' field list, the co-ordinator's choice
  (a)): whole seconds 0 to `over`, windows [t0, t1) by stored name: `team`, `kind` (backline monk first, then weapon character, then other), `dead`,
  `deaths`, `split_s` (any player of either team on a split or answering one), `no_state_s`, `errands` ([start, the second he left his team by item 4 or
  null, end]), `band` (each team's main-team monk band a character a second: 0 to 3 his bands, "-" not read, "x" none in the main team) and `damage`
  (damage taken each second by the team's players not away by item 4, from gvg.report's damage events). About 16 KB a match. Each "after our cap" also
  stores `held_t0`, the first second of its wait that meets C1b.
- Decided by Claude (for him to overrule): "the lead gone" ends a wait only once the team was ahead in it. The fight classes (main fight, with its players, another). "Gaining" as the
  team whose next run (its flag part plus the following runner's) is further along while it is not ahead.
- Checked (7 December, development set, 82 matches, rebased on `r5-ratio` e239a50a, against that commit's own run): 0 errors; `compare.py`, 6,935 plays
  the same, none changed, gone or new; every stored key the same but `decisions`; `review.py score` with main's key, 323 Classic rows pass, the score the
  same line for line. About 0.65 MB a match as written (Men v HC).
- What the development set holds: 5,571 decisions. Flag runs 1,273 (set-off read on 888; 855 after our cap; 230 with the flag held at the stand); double
  runs 307; after our cap 1,017 (ended by our set-off 665, the lead gone 181, a death on its side 117, a boost 43, the match over 11; the wait to our
  set-off: before the cap 231, under 10 s 241, 10 to 45 s 239, 45 s or more 227, no set-off 79, middle 9.7 s; 195 hold C1b seconds, 53 of them 40 s or
  more, in 32 matches; R-1014 fails at the cap 4); flag on the ground 272; splits 498 (237 with the other team's split overlapping); answers 498 (28 with
  no start); flag in a fight 1,706 (carried in 1,311, dropped 340, handed off 55). Kills ahead at the start: behind or level 3,845, 1 to 3 up 1,181, 4 or
  more up 545.
- Not read: their lower monk's band at the start on about a quarter of decisions (a monk with no pool sample, or a match with no energy); R-1014's time test
  on 2% (no captured run yet).
- Read against his commentary (the three games' first ten minutes): every one of his calls of a decision kind is held by a decision of that kind and team
  but two, both round 4's split records (items 9 and 10): Crew v hook 0:15, Crew's answer to hook's opening split starts only at 0:54, its first
  "defending" second; Men v HC 7:25, no Men split is stored there.
- Known gaps (Fable Analysis 27, digest of batch 4, 1; none stops the trial, since nothing reads the record):
  1. A sit that goes on past the team's own boost has no window after the boost (hdm v Men: Men's sit runs to 9:19, the window ends at 5:54 on the
     boost). The wait to the set-off (311 s there) is stored, so it can be read; a later round gives it a window.
  2. A double run and its flag run are two decisions with one window and the same figures: any count must take one of them.
  3. Their lower monk's band is not read at the start on about a quarter of decisions.
  4. Splits and answers rest on round 4's split records and today's groups (items 9 and 10).
  5. Some "after our cap" entries of the hand-in printed "team 2 (team 2)". Checked at the join (r5-checkpoint): the record stores the team on every
     decision as `tm` and the match's tags in `bodies.tags`; the hand-in script (`r5-12/step3/handin.py`) took the tag from the first player's name,
     and a wait with no set-off has no players. The script's fault only; the record is left as it is.
- The checkpoint's count (R-913) reads this record: `tools/golden/coverage.py`, "The decisions count", seconds each team spends in each kind (and
  "after our cap" by what ended the wait, "flag in a fight" by branch) and in none; an answer with nobody sent adds no seconds.
- Checked on `engine-round-5` (7 December, r5-checkpoint; items 11, 12 and 15 joined, development set, 82 matches): 0 errors; `review.py score`
  with main's key, 323 Classic rows pass and the score is the same line for line as main's engine (r5-11b's run with the records off, whose engine
  differs from main's only by `statemoments.NOT_READY`); `compare.py` against it, 6,935 plays the same, none changed, gone or new; every stored
  record of every match and every moment the same but `kill_terms` and `decisions` (both in all 82). The count on it: team-seconds in flag runs
  62.4%, splits 34.6%, answers 27.4%, double runs 16.8%, flag in a fight 13.4%, after our cap 11.8%, flag on the ground 11.0%; in no decision
  14.4% of team-seconds, 6.1% of match seconds for both teams.
- The checkpoint's machines (r5-checkpoint, 8 December). Round 5's plays file (3.3 GB, 373 MB packed; the two records are about a third of every
  match's record) took 17.2 GB at its peak when loaded whole, on 15 GB machines: trial 47943394489's gates machine was shut down (exit code 143),
  and trial 47953810332's pressure join stopped answering after 45 minutes. `tools/golden/lean.py` loads the file for the gates and the pressure
  report with only the six parts of the record they read (`end_play`, `flag_hands`, `attempts`, `pressure`, `deaths`, `execution`; found by
  tracking every read of every gate on the development set), and a gate that asks for another part stops by name (R-460). Peak 8.5 GB; on the
  development set the score, the known truths and the digest are the same line for line, and on the full file the pressure report's tasks are
  the same (1,007 matches, same hash). (Retired with export-fix: the gates read the store, section 9.)
- A cache that passed from one match to the next (R-494, found by the digest of trial 47953810332). `tested.py`'s `monk_energy` (the tested call's
  monk energy) and `_snare` kept their caches in a default dict keyed by `(id(m), player)` and never cleared them. In a worker that reads several
  matches, a new match can take the memory, and so the id, of one already freed, and was then given the old match's casts: which matches share a
  worker changes from run to run, so the plays did too. Round 4's trial and trial 47943394489 read 8ba7170e's numbers play `8ba7170e-numbers-1-92-4`
  alike (its monk's energy read at 92 s, 50); trial 47953810332, on the same engine and the same replay, read it at 90 s, 47. Fixed at the root:
  both keyed by the match's own id (`m.o["meta"]["id"]`, as `movepower.py` already did). The same fault, inside one match, in `moments.py`'s
  split answer: each defender's last second on a split was kept on the match object keyed by `id(g)`, and a later split's group could take a freed
  group's id; it is now a local of that split's reading.
- The audit of every cache in `tools/replay_analysis/` that outlives one call. Keyed by the match's own id or by nothing a match changes, and safe:
  `facts.resign_mark`, `facts._bk_rec`, `tested._slots`, `movepower._PP` and `_SB`, `model._TABLES`, `nodes._ROWS`, `fightstate._C`,
  `strength._CACHE`, `lineup._C`, `context._W`, `facts._BK`, `integrity._USABLE`, `forensics._AFTER` (by skill name), `execution`'s `_WORTH`,
  `_TAGS`, `_USUAL`, `_AREA`, `_CHECK`, `_LISTS`, `_WHEN`, `_FIGURES` (data files), `cache._KEYS` and `_FOLD`, the `lru_cache`s of `movepower` and
  `pressure`, and the caches held on the match object (`situation._cache`, `Scoreboard._cache`, `Moments._bu`, whose run records `run_starts`
  keeps for the match's life). The other `id()` uses compare objects that live through the one call that makes them (`cases.py` 1898, 4656,
  5472, 5481; `execution.py` 172, 3965; `eventlayer.py` 303 to 319; `jobs.py` 703; `moments.py` 733 to 744 and 2045). Checked on GitHub
  (development check, runs 47967383610 against 861c3bc8 and 47967400634 against itself): 0 errors, 323 Classic rows pass, 6,935 plays the same
  in both (the fault did not strike on the development set in either run).
- The trial at the fix (run 47969441591, d5bd342d, trial = yes; `trial-output` ff9b30f6): every job passed, the pressure join included.
  Gates: 323 Classic rows pass, 15 approved truths hold, and the digest finds no difference from round 4's in any of the 1,010 matches (plays,
  moments, execution records and measures, the valued measures). 8ba7170e's numbers play reads as round 4 and run 47943394489 had it, so the
  one spoiled run was 47953810332, and round 4's stored digest needs no making again. The report files that differ from the branch's (made
  5 December, before rounds 2 to 4) give the same figures as run 47943394489, made before the fix.
- Round 6, item 4 (branch `r6-flags`, ENGINE_NOTES 49 for the readings): `elsewhere`'s `gaining` at a decision's start and end is now
  `flagstate.run_at`, the same function as `bodies["flags"]` each second, so the two cannot disagree; the reading before it (flag part
  plus the following runner's, while not ahead) is kept beside as `gaining_parts`, and `run` holds each team's `run_s`, `next_s`,
  `diff_s`, `next_diff_s` and `nearer`. Each "after our cap" carries `chain_at_cap` (`flagstate.cap_links`: the lead before and after,
  `held_s`, the chains whose span holds the cap and its place in each, a small one marked). R-1014's flag test (`could_run`) and C1b
  (`held`, keeping eight) count a flag lying in its own base as at home (`flagstate.home_for_run`). The flag's standing every decision
  reads comes from the stored state, so "in hand at the stand" there is now within capture reach (ENGINE_NOTES 49): `held_at_stand`
  on a flag run and the "flag in a fight" branches move with it. `bodies["flags"]` is the per-second block of item 4. No play reads any
  of it (R-496).
- Round 9, step L (Fable Analysis 47's read 1, section 4; branch `r9-decisions` a12b2701). Five mends, the plays the same:
  1. "after our cap" runs from the cap to the team's next set-off (else its next cap, else the match's end): R-1099, the
     wait runs until the next run. The lead passing zero, its own deaths and boosts are stored in `inside` and end
     nothing. This closes known gap 1.
  2. The pickup is stored beside the set-off: `set_off_to_pickup_s` and `pickup_from_our_cap_s` on a flag run, `pickup`
     on a double run, `run_pickup` and `wait_to_pickup_s` on "after our cap". R-546's clock is not moved.
  3. A flag in a fight put down and taken up by a team mate as the same run (`Moments.handed_on`) is "handed off",
     however short the lie.
  4. A run ends when the runner is back with his main team, or on a split or defending (the stored state), for R-350's
     12 s, or dead (a death up to a second before the carry's recorded end counts). A carry with no end in the flag's
     record ends at the carrier's death in the life, else at the life's end.
  5. A split's `stretches`: who was on it when, from the groups, with `parts_players` by group; `players` stays everyone
     ever on it.

  Development set: 0 errors; 7,040 plays the same; 317 and 5 on main's key, line for line. Counts before and after:
  waits closed before the set-off 273 → 0; drops 405 → 247 (158 hand-ons); runs open to the end 40 → 17 (16 of them
  right); 434 of 469 splits have fewer on them at some second than `players`. HC v Men against his 33 calls: 12, 12, 9 →
  20, 7, 6. Left as built (Fable Analysis 52, section 3): a runner who caps and then stands alone at the stand to the
  match's end is still on his run (hold's Air Ele, 0ab1d6cd 23:05 to 23:41; one run in 1,273).
- Round 9, R9-3 (Fable Analysis 57's read 1, section 8; branch `r9-decisions-2`). Stored, read by no play:
  - H29's stored words (`tested.py`): "staying buys about a quarter of a kill in the minute and costs about half a
    player" (RESULTS, TA); the verdict, size, unit and source unchanged.
  - `usual` on every "after our cap": TA's sizes in its cell (their flag on its way by H29's spot, `tested.flag_runs`,
    or not), with TA's choice and pool. On every answer to a split of two or three past 0:40: TB's size by the answer,
    with its verdict. Sizes quoted from RESULTS.md, never recomputed (`usual.quote`).
  - At the join, TB's class is taken from the tested reading on the same split attempt (`split.left` = the attempt's
    t0), by TB's own rule (came 0 nobody; came 1 with the slot-8 backline monk by bar the 8 Monk alone; came 1
    otherwise one other alone; fewer than sent fewer; else as many or more), stored with `class_from` and
    `tested_sent`. The record's own answerers had differed on 64 of 144 (often the main team arriving later). Where the
    tested reading holds no answer on the split (14) there is no class, the reason in `outside_pool`; a split of one by
    the tested reading (34) keeps its class, flagged there. Classes on the development set: as many or more 45, nobody
    42, one other alone 22, the 8 Monk alone 18, fewer 17, none 14.
  - Three kinds joined to the record as they are (`_joined`): "push on their runner" from the push flagger play (who
    went, `monk_went` by `monk_kind`, `main_team`); "res in the field" from H33's res facts (who, by whom, when,
    `s_to_base_res`); "collapse" from the defender's split play called collapse or full collapse. Ids after the old
    kinds'; the plays and deaths handed on by `tested.add` (`M._decision_inputs`).
  - Development set: 0 errors; plays the same but H29's words; on the join 252 collapses (5 more from R9-1's split
    plays), 210 pushes, 440 res in the field. HC v Men against his 33 calls: 20, 7, 6 → 22, 8, 3. Men v RACK 12:48 (his
    "very clear and important collapse", f1-45cf-missed-2) is not read: the split reading, not the record.
- Round 9, R9-8: the stay, stored beside the record (section 56); "after our cap" decisions inside a stay carry its id
  (R-546).
- Round 10, item 8a (`decisions.py`; R-535, R-576, R-505): a flag life whose every serious carry is read part-run or held at home is no `flag run`
  and opens no `double run`. It is stored as `flag carried at home`: why, each serious carry with its carrier and seconds, how the life ended. No
  "after our cap" wait ends on it. A flag run still ends at its runner's next set-off, a flag carried at home included, and that end is named
  "left for a flag carried at home" (HC v cope 1:44, Book v Crew 21:17, NwAy v Men 11:31). A run that stays a run carries its part-run or held
  carries as `home_carries` (first, middle or last). Development set: 24 part-run and 13 held; over the pool 271 in 221 matches. Known: 옷옷옷옷 v
  hdm 12:07, a second life `flag_lives` makes from the Necromancer's capture, is stored as one.
- Round 10, item 8a (R-381): a split record of one player who hits no NPC and trades no damage is off the split list and opens no "answer to a
  split"; stored as `lone player out` with its reason and who went to meet him. Development set 19; over the pool 171.
- Round 10, item 8c (R-460): blanks are reasons. A run or double run with no set-off read stores `no_set_off` (already near his spawn; took it on
  from a team mate; took the flag up where it lay; picked up before the gates opened); a flag run with no end stores `no_end` (the match ended
  with it, the other team still caps, a missed pickup), where the flag was and whether in hand. A blank that fits none stops the match.
- Round 10, item 12 (R-1183): five held results stored as sizes only beside their decisions (`held_results`): H9 and H32 on every push on their
  runner, H30 on every flag run, H56 on every answer to a split, T10 on every split (a cost, not a choice). They sit on every entry of the kind,
  not only where the test's situation holds; read by nothing (R-496).
- A push on their runner has no arrival where the pushed flag was never captured on the record (about 31% of rows).
- Round 11: the set-off and second runners (section 59); ways on runs and splits (section 62); a flag dropped to answer a split and the flag
  brought into a fight (section 64); `split_stretches` fills the stretches of a split that held no reading (`read_from`, or `nobody` on it).

### 52. The space of a split, in walked seconds (round 6, item 2b; R-441, R-508, R-316, R-460, R-496; `facts3.split_space`, branch `r6-split-space`)
- What it is. A stored fact only: the key `facts3.split_space` of the match's record, through `facts3.add`; the one key this work adds. No play, job, call or result reads it
  (R-496). Spec: Fable Analysis 28, `r6-walk-cover/fa28-read.md`, "When 2b's storing is built", with its read 5: the split is the split record's,
  its players and its seconds; the names of round 6, item 2 (`Moments._named`, not ready) give only the groups it travels in, because they date a
  split about 26 s early.
- Which splits, which seconds. Every split record of `Moments.attempts` (kind "split", not a lone "other", not left behind, as `situation` reads
  it), at every reading (`SPLIT_STEP`, 2 s) from its crossing (`t_in`) to its end (`t1`) at which one of its members is inside his own span on it
  (`from` to `to`: his spells on the enemy's ground) and alive. Those are its players at that second.
- Past "main team joined" (Fable Analysis 29, read 2 (b); R-1093, R-1094: two groups are two teams until they properly merge). A record that ends
  "main team joined" is read on past its end with the players it had at its last reading, until they are merged with their team by R-1094,
  read directly (Fable Analysis 29, read 4 (b)): a monk of either group (`Moments._healers`) within CAST_R of a player of the other, held JOIN_S
  (12 s) as `_followed` holds (breaks shorter than JOIN_S not counted), the other group being its team's main team at its last reading less its
  own players; the second the hold begins is the record's `merged_at`. Read alike with the switch on or off. Or until they are dead,
  or none of them stands on the enemy's ground; those readings carry `after_record_end`, and the record's `after_end` says why they stop. No play
  moves: the split record still ends where it did (the mend at the root, `_over` asking R-1094's merge, is the main-team rebuild's).
- Each reading. `who` and `n`; `in_fight` (enemy players in its fight: the followed fight of `_followed` holding most of its players, read alike
  with the switch on or off); `enemies`, every living enemy player not in its fight, `[role, walked, s]` from where he stands to the nearest of
  its players, and each one's walk to the place `out` walks to (`to_out_walked`, `to_out_s`: whether the defenders can cut it off); `dead`,
  every dead enemy player with the seconds to his base res (`GameState.next_res`), apart from the living and not counted in `outnumbered_s`;
  `own_monk`, its team's nearest monk not on it (a monk as R-1094 and `killrate` read him, `Moments._healers`), his walked seconds to come within
  CAST_R of one of its players, 0 when he is; `outnumbered_s`, if they turned now, the seconds until the enemy in its fight is one more than its players (R-441): those in its
  fight count at 0, the others by their running seconds, 0 when it already is; `own_nearest`, its own seconds to its team; `out`, its seconds out
  the way it came: each player's walk back to where he last stood off the enemy's side before his span on it began, the slowest of them.
- With the switch off and on. Stored both ways (`SPACE_SWITCH_OFF`). With the fights switch off, from the split record alone: `own_nearest` is the
  nearest team mate not on it. With it on, two parts more from the names: `groups`, the named groups its players travel in, and `own_nearest` is
  the nearest named group of its team holding none of its players. Every other figure is the same both ways (checked on fae27012: equal but for
  those two parts).
- The turn (R-508). Read on the split as `jobs` reads a full collapse on the split record: an enemy is making for it when he is TURN_CLOSE
  nearer, over 4 s, to where its players stood 4 s before; the team has turned when five or more make for it, or all but one are on it or making
  for it, held TURN_S, one missed reading inside no break. From the turn: `split_moving` (its slowest player's walk out TURN_CLOSE shorter than
  4 s before, the mirror of an enemy making for it, or the record's end with a player of it alive), `defenders` (the enemy in its fight one more
  than its players, R-441), `help` (a player of its team not on it at the turn in its fight: the first team mate in its fight), `monk_in_range`
  (the first reading at which `own_monk` reads 0: its team's monk within casting range of it). Each with a `_why` when None.
- Two things that move it (Fable Analysis 29). "The enemy in its fight" is `_followed`'s: if his answer on small groups changes `_followed`, it
  moves with it. Seconds are an unboosted run: speed skills and snares are not read.
- Walked, never straight. `Hall.to_any` and `Hall.frm_any` give the walk to or from the nearest of several points: the same cells, steps and
  teleporter hops as `Hall.walk` (R-316), run by scipy's shortest paths (the pure walk took 68 s a match; this takes about 4). Checked against
  `Hall.walk`: 6,000 of 6,000 random cell pairs on five halls, teleporter halls included, within a unit, and the same 18 that cannot be walked.
  Seconds are the walk at RUN_SPEED, as `flagchain` and `jobs` read a walk: a free run, unboosted.
- Not read, and why (R-460). An enemy with no place at that second; a place that snaps to a piece of the outline cut off from the rest
  (section 39); no team mate or group off it alive; a player with no second off the enemy's side before his span. `outnumbered_s` is None when the
  enemy alive cannot make one more than it, with the count. A turn's figure is None, with why, when it does not happen by the record's end.
- Decided by Claude, for him or Fable Analysis 28 to overrule. "Per second" is per reading (2 s), the split record's own step. "The way it came" is
  the walk back to where each player stood last off the enemy's side, not the route he walked in. "From the enemy's turn" is the turn as it
  happened, read by R-508's built test; "if they turned now" is `outnumbered_s`. Its fight is `_followed`'s, not `Moments.fights`, so that the
  switch off does not read the chain of nearness (at fae27012 5:06 the chain puts seven of hook in the four's fight, `_followed` none). Dead
  enemies are listed apart with their seconds to the res (Fable Analysis 29). For the reading on past "main team joined": the other group of R-1094's
  merge is the main team (`M.main_team`) at the record's last reading, kept fixed; a team mate who is not in it then is not looked for. Its way out, for each enemy's walk to it, is the
  place the slowest of its players walks back to. A monk "within casting range" is within CAST_R in a straight line of one of its players.
- Tested against. Crew v hook fae27012 (situation 6; https://gvg.report/report/fae27012-dd9a-5d52-a821-89a22a89d957#map). The split record has
  Crew's four (Fire Ele, Air Ele, Ritualist, 8 Monk) leaving at 3:29, across at 4:58 and ending at 6:38 ("main team joined"). At 5:06: nobody of
  hook in its fight; the walks from hook's nearest three to the nearest of the four are those of the count (Stand Mes 1,656, Prot 1,938, Warrior 1
  2,114 walked: 6.1, 7.2, 7.8 s); outnumbered in 16.4 s if hook turned then; out the way they came 21.8 s; Crew's main team 22.4 s away (switch on;
  off, Crew's Prot, the nearest team mate, the same 22.4 s); Crew's nearest monk (its Prot) 18.1 s from casting range; hook's Stand Mes and Prot
  16.5 and 16.9 s from the four's way out; hook's Mes/A dead, 54 s to the res. The split record ends at 6:38 ("main team joined": from 6:40 `_over`
  reads all eight of Crew as one main team push, R-364); read on past it: the four stay their own R-1094 group to 7:08 and are merged with Crew's
  team at 7:10, where the readings stop. 6:40 (after the record's end): three of hook on them, outnumbered in 20.5 s, Crew's main team 19.8 s,
  Crew's 7 Monk 14.3 s from casting range. 7:04: seven of hook on them (from 6:56), Crew's main team 8.1 s, its Prot 7.1 s from casting range;
  7:06: 5.9 s and 4.8 s. hook's turn began 6:32: the four start out 12 s later (6:44); hook one more than them and Crew's help both at 6:56.
- The count behind the reading on (superseded by the direct test below: it read the merge by the stored groups, which ran late, HC v Team
  9b5cdf62 at 15:16 for 13:19; read only, development set, switch on; `r6-split-space/mtj_count.txt`): 151 split records end "main team
  joined", in 54 matches; at the record's last second 150 are not merged by R-1094. Of those, 121 merge later (median 40 s; 15 within 6 s, 12 in
  8 to 12, 27 in 14 to 30, 10 in 32 to 60, 57 after more than 60), 13 die first, 15 never merge; in 49 its players have all left the enemy's
  ground before any merge. 17 of the records fall on 44 of his marked split rows (same match, the times overlapping), all 17 not merged at the end.
- Checked (development set, Python 3.14, against `r6-fights` 83c34bf5, `tools/golden/compare.py` and `review.py score` with main's key at 38c41940).
  Switch off: 6,935 plays the same, 0 changed, gone or new; in the records only `facts3.split_space` differs (82 of 82 matches); 322 Classic pass, 0
  fail. Switch on: 7,049 plays the same, 0 changed, gone or new; only `facts3.split_space` differs; 314 Classic pass, 8 fail, the same eight as
  `r6-fights`; `jobs.selfcheck` 0 both ways. Both ways: 474 split records, 30,238 readings (4,509 after a record's end), 172,428 enemy entries (none
  not read, nor their walk to its way out), 5,766 dead entries; `outnumbered_s` not read at 140 readings, `own_monk` at 409, `own_nearest` at 71
  off and 479 on (no named group of its team holding none of its players). Of the 145 records ending "main team joined" with readings, the readings
  past the end stop at R-1094's merge 93 times, off the enemy's ground 34, the players' deaths 9, the match's end 9. Seconds from the record's end
  to the merge: median 13 (quartiles 6 and 37); 24 within 6 s, 21 in 8 to 12, 22 in 14 to 30, 7 in 32 to 60, 19 after more than 60. The longest:
  OG's Monk, Hammer and Ritualist in 84586253, three records (ending 5:36, 7:56, 11:58) read on to 20:30 (894 s), the three on the enemy's ground
  and away from OG's main team throughout. Spot checks: Crew v hook fae27012 merged at 7:10 (the same as Step 0); HC v Team 9b5cdf62, 9:52 to
  13:14, merged at 13:19 (Step 0: 13:19); Men v hold 572c2f95, 9:18 to 10:40, merged at 11:04 (Step 0: 11:07; Men's main team at 10:40 is its
  Ranger alone, so the other group is that one player; reported, not tuned, R-465). 348 turns: `split_moving` read at 334, `defenders` at 261,
  `help` at 182, `monk_in_range` at 133 (fae27012: not by its last reading, 7:08).
- With both switches off, after round 7's join (11 December 2026, the merge builder's step 2). The joined tree's plays file with
  `GVG_FIGHT_BUILD=0 GVG_MAIN_BUILD=0` is not main's of before the merge byte for byte: it differs in `facts3.split_space` alone, in 71 of the 82
  development games (its per-second `readings`, `in_fight`, `in_fight_n`, `enemies`, `outnumbered_s`, and some `turns`); every play, record and
  error is the same. Why: `split_space` reads `M._followed()`, and round 7 rebuilt `_acts_raw` (the fights of a second by his rule, R-1110) and
  `_followed` (mend D), neither behind the fights switch (it chooses only `_groups_by_acts` or `_groups_by_chain`). So its docstring's "the same with the switch on
  or off" holds for which fight is read, not for the reading of it. A stored fact no play reads (R-496); the co-ordinator counted the check
  as met (11 December). With both switches on, as main runs, `split_space` is new beside every play and the plays are unchanged.

### 53. The monks on every fight of a divided team (round 8, step 1; R-1127, R-698; `Moments.fight_monks`, branch `r8-monks`)
- What it is. A stored fact only: the key `fight_monks` of the match's record, beside `fights_now`, stored with the fights switch. No play, job,
  call or result reads it (R-496). Spec: Fable Analysis 42's read 1, sections 2 and 4 (step 1): for each fight of a divided team, each second,
  which backline monks each side has in it, none where none. It is his guide of R-1127 (the 7 Monk with the main team or flag pushes, the 8 Monk
  with splits and defences, the Prot following damage) laid on the fights as a fact, for the name's later tests and for the report's "with the 8
  Monk"; it tells no fight and names no part.
- Which seconds. Every second of the match. A team is divided at a second when it has five or more alive and its largest part holds fewer than
  all but two of them (Fable Analysis 42's count; the line of "together" in `main_team`). The parts are `fights(t)`, the groups the plays read
  (with the fights switch, `_groups_by_acts`: the followed fights, then each team's rest near one another).
- Which rows. Every part of a divided team at that second, with whoever of the other team is in it (a part with nobody of the other team is a row
  too: its other side is empty). One row a stretch of seconds in which the part holds the same players and the same monks: {"t0", "t1",
  "divided": [the teams divided then], "who": {team: [roles]}, "monks": {team: [backline monks]}}.
- Who is a monk. A backline monk by his bar (`common.backline_monk`, R-698; a smite monk is not one), named by his party slot: 6 the Prot, the
  7 Monk, the 8 Monk; a backline monk in another slot by his role name. Dead players are in no part, so a dead monk is in none.
- Tested against. NwAy v hook 3:04 to 3:54 (s1-20): NwAy's four at hook's back door carry the 8 Monk and the Prot, hook's three there none; at
  3:49 the main fight carries NwAy's 7 Monk and hook's 7 Monk, 8 Monk and Prot. The development set: below.
- The development set (82 games, py 3.14, 0 errors; Sp8-ob-3, 12 December). `review.py score` with main's key (fbb3d4ed): 322 Classic pass, 0 fail.
  `compare.py` against `r8-join` 94969d5e: 7,040 plays the same, none changed, gone or new. Every other key of the records is the same: `fight_monks` is
  the one new key. 11,591 rows in 78 games (four games have no second with a team divided by this line). Of 190,776 seconds of a divided team's
  parts, 58,330 (31%) have no backline monk of that team in them. The 8 Monk is in a part for 64,078 of those seconds, the 7 Monk for 63,397, the
  Prot for 61,159, and a backline monk in slot 4 for 787.
- The label: his order of the name, stored beside the plays (round 8, the label step; R-1129 to R-1133; Fable Analysis 42's read 4, section 1;
  `Moments.name_label` and `name_labels`, the record's key `name_label`; branch `r8-label`). The code is `main_team` as `r8-cut` 044d6e02 has it with
  his order on (`common.NAME_BUILD` "Y2" there), copied beside `main_team` with the order always on and its own store; `main_team` is untouched and
  the plays still read round 7's name. His order at each reading: together (all but two of the team, the dead counted as apart); round the back
  (R-1123, R-1130: a part most of which stands on the other team's ground by the back lane is the split, unless the whole team came round the back
  together); the part with the 7 Monk, the Prot's where there is no 7 Monk or he is dead (R-1131, a part of two or more); the flags; size last
  (R-1133); no rule of a base held in (R-1132); when every part of two or more is round the back, the players who are not hold the name. R-392 and
  the hold of the told name as in `main_team`. Stored: for each team, stretches with one told name and one test, {"team", "t0", "t1", "who" (the
  living players' roles), "test"}, the test "the hold: the name as told is kept" where the hold kept a name the reading's answer had left. Read by
  nothing (R-496). Coverage-grid row: "The main fight while a split is out".
- The label on the development set (82 games, py 3.14, 0 errors; Sp8-ob-3, 12 December). `review.py score` with main's key (d2015568): 322 Classic
  pass, 0 fail. `compare.py` against `r8-monks` 4aa25dca: 7,040 plays the same, none changed, gone or new; `name_label` is the one new key of the
  records. 13,226 rows in 82 games. The 7 Monk check on the label (r8-cut's: of the divided seconds with the 7 Monk alive, he is in the name for
  63,294 of 67,604, 93%; stretches of 12 s or more outside it) gives 93 stretches in 36 games, 3,138 s, as `r8-cut`'s run 2 gave. Of 71,236
  divided team-seconds the label and round 7's name differ in 10,574 (14%), in 656 stretches, 256 of them 12 s or more; the longest are the part
  with the 7 Monk against a larger part round 7 named (hdm v Men, Men 12:38 to 18:04; NwAy v SKT, SKT 14:50 to 18:20 and 9:02 to 11:36).

### 55. Who defends a split (round 8, steps 5 and 5b; Fable Analysis 42's read 5, section 2, and read 7, section 1; R-512, R-519, R-1110; `jobs.defence`, branch `r8-defend`): stored as a label, read by nothing

**Round 9 (R9-1, R9-1b, R9-1c; Fable Analysis 57's read 1, section 1, and 58; R-511, R-512, R-536, R-1110, R-1138; on
main with round 9): who defends a split, put into the plays.** The label below (step 5b) stays stored and read by
nothing (R-496); the plays now name the defenders by these edits in `split_plays` (`jobs.py` only), no new constant:
1. A told play's stretch of constant numbers is cut again where its players change (the same readings `Ss`, `Ds`, the
   same joining under `JOIN_S`, R-488). Only the parts are cut: no play's start, end, kind or numbers move.
2. A play is named by the players of the first part that has the play's numbers: who met the split when the fight was
   set up (in their order by seconds over the play), with Fable Analysis 58's edits (R9-1b).
3. R-511's rows are made at every part boundary, not only where the numbers change: a swap among defenders is a leave
   and a join, each its own row (R-511; no ruling needed).
4. A part-run's sentence names the carrier alone (R9-1c, R-536): with a lone defender "1 (Monk 4 (WoC)) against one
   player: the lone defender carries his flag for 6 s"; with several, the count without names, then the carrier ("3
   against three players ...: Mes/A carries his flag for N s while defending"). The figures are still read from main's
   list (`Dp`).
- **Test, the development set:** 0 errors, 5,507 moments, self-check 0. Main's key 322 pass, 5 fail, all owed (set g2's
  five missed splits); f1-3d0f-13 (HC v cope 1:58, R-1110) passes and leaves the owed list; p2-10 (Men v HC 0:25,
  R-536) passes. Against main: 334 plays changed (115 sentences only, 149 H29's words, the rest the defenders re-read),
  4 change rows gone and 47 new. His cards: 10 of 15.
- **The full pool** (trial 49157416305 against round 8's trial 49121425377): 1,416 split plays changed in 371 matches (507 of
  them part-run sentences only), 30 change rows gone and 376 new (joins 316, collapses 53, leaves 7); no play of another kind
  moved but H29's words on flag plays; no play's start moved outside the change rows.
- **Not mended (for the next read):** `Dp` holds a player who is not defending (HC's AoB Derv at HC v cope 1:58 to
  2:20, at cope's front door until about 2:22 to 2:28 by his words), so a part-run's figures are still read from that
  list; 19 plays whose named players hold a different number of backline monks than the play's figure
  (`defending_monks`); 9 phases with no standing group of the play's size keep main's names.

**Step 5b (12 December): the defence stored as a label. This is the state of the branch; step 5, below it, is kept as what was tried.**

- **Report part / grid row:** "Splits and their answer". No play reads the label (R-496): it becomes the play's defence when the cut is built,
  because a split's phases are cut by its defenders (step 5 moved 2,453 plays for that reason).
- **Built (`jobs.py` only):** `split_plays` is r8-label's text again: `defends`, every phase, `t1`, job, answer, call and head as there. After a
  split's record is built, `defence(M, team, Ss, times, ids, others)` is called once, fed the record's players by the 2 s reading over the
  record's whole life, and two keys are put on the record (`split` on every play of it): `defence_label`, a list of `{who, stretches: [[from,
  to, kind]]}` for each player with a stay; and `came` (`ready: false`).
- **The kinds of a reading:** `engaged` (within `CAST_R` of a living split player, outside the one-fight exclusion); `hit` (inside the
  exclusion, among three or more of the attackers' other players or given to the main fight by the R-519 sorting, his own hit or cast,
  `Moments.acts`, lands on a split player in the reading's two seconds; and, as before, the player from his main fight who hit a split player
  in the seconds before it died there, `_split_killers`); `healed` (a heal or prot on a team mate engaged or hitting then or in the last 6 s);
  `with` (within `CAST_R` of a team mate engaged or hitting at that reading and of none of the attackers' other players, himself outside the
  exclusion: the defenders' group); `stay` (a bridged reading inside his stay); and before the stay, with no gap, `set out` and `stood at
  home` (as in step 5). **A stay begins with an `engaged` or `hit` reading** (2427ac66, Fable Analysis 43's read 1, section 3; his cards 8 and
  10: "exactly those within casting range"): `healed` and `with` carry a stay on and start none. Readings `FIGHT_HOLD_S` apart are one run; it
  is a stay if it lasts `JOIN_S` from its first `engaged` or `hit` reading, or at once if he or a split player dies in it, or the game ends in
  it. (Before 2427ac66 the stay was `Moments.visits` over all four kinds.)
- **`came`, not ready:** the runs of `TURN_S` or more of a player with no stay who stood at home (R-512's reading), or set out having left a
  fight with the attackers' other players (linked with one of them, `Moments.linked`, in the `JOIN_S` before the run). 1,312 entries on 307 of
  416 records (2,034 in step 5): 1,212 set out, 100 stood; 1,030 turned back, 257 the split left first, 25 the split died first.
- **Test, the development set** (82 games, 0 errors, the self-check 0; against the previous builder's r8-label run): 7,040 plays, **0 changed,
  0 gone, 0 new** with `--skip defence_label,came`; without the skip the only keys that differ are `split.defence_label` and `split.came`, on
  the 3,158 plays that carry a split record. **Classic 317 pass, 5 fail** with main's key at 5affb913, the same five as r8-label
  (f1-45cf-11, f1-572c-23, f1-d492-64, f1-3d0f-13, f1-15a2-24: his set-5 words, which only the cut can pass).
- **After the mend (2427ac66): 12 of 15 met** (1, 2, 4, 5, 6, 7, 8, 11, 12, 13, 14, 15), **3 not** (3, 9, 10); plays as `r8-label` (0
  changed, gone or new but the two keys), Classic 317 pass, 5 fail with main's key 2ea4cc14. Card 3: hold's Prot is within casting range of
  Men's split from 11:02 for 9 s, but the split's record ends 11:04, so no stay of 12 s; card 9: the 8 Monk is in range one odd second (3:57);
  card 10: cope's 7 Monk is in range at 0:50 and 0:52 among three of HC's others (Fable Analysis 45's read 1, section 2). What follows is the
  count before the mend.
- **His fifteen cards read from the label over each card's window, before the mend: 11 met** (1, 2, 3, 4, 5, 6, 7, 12, 13, 14, 15), **4 not** (8, 9, 10, 11).
  Card 8 (Dz v Team 7:50): Monk 1 is in, by the killer clause from 7:52 and by range from 7:58, but Monks 3 and 5 are counted `with` him from
  7:52 (within casting range of him, about 2,000 to 3,500 from the Warrior), the stay granted at once by the Warrior's death. Card 9 (Men v
  RACK 3:42): the 8 Monk has one of RACK's other players within casting range until 3:50 (the nearest at 477 to 1,053), and from 3:52 the
  engaged Hammer B is 1,219 to 1,482 from him: no `with` reading but 3:58. Card 10 (HC v cope 0:46): Hammer A and the Mes/A are met; the 7
  Monk stands among three of HC's others throughout and casts nothing on the Ranger; the 8 Monk is counted (`with`, `healed`, 0:50 to 1:02)
  because the record (0:20 to 3:22) holds five of HC, so those at the stand are not "the attackers' other players" to it. Card 11 (Men v RACK
  18:14): Hammer A and the Ranger are counted from 18:36 and 18:34, when they set out, and are first within range at 18:52, after the window.
  Card 12 is met, but its Hammer is counted from 5:02 (set out), against his "not before 5:20". Nothing mended (R-465).
- **Over the set:** 416 split records; 51 with nobody on the label. Readings by kind: engaged 35,453, set out 8,456, with 4,357, stood at home
  4,326, healed 2,032, stay 2,030, hit 111.

**Step 5 (12 December, bc5817d9): the defence put into the plays; the stop met, not accepted, taken out again by step 5b.**


- **Report part / grid row:** "Splits and their answer" (who answers a split, and with how many). `came` is stored and read by nothing (R-496).
- **Built (`jobs.py` only):** `defence(M, team, Ss, times, ids, others)`, fed the players on the split by the 2 s reading; it asks neither the name
  nor the record. A player of the defending team is *engaged* when he is alive and within casting range (`CAST_R`, 1,250) of a living split player,
  or lands a heal or a prot (`Moments.aid`, in that reading's two seconds) on a team mate who is so engaged then or was in the last 6 s. The
  exclusions are as they were: never among three or more of the attackers' other players (`with_rest`), never where the R-519 sorting gave him to
  the main fight (`fight_side`); the player who came from his main fight and hit a split player in the seconds before it died there still counts
  (`_split_killers`, the old code moved, still asking `main_team`). A *stay* is `Moments.visits` as before (12 s, gaps of 6 s bridged, or at once at
  his death or a split player's, or at the game's end). He is counted from his stay, and before it, reading back without a gap, from the readings
  in which he had *set out* (no other player of the attackers within casting range, and inside 4 s over which he came `TURN_CLOSE` nearer to where
  the split stood, R-508's reading of a turn) or *stood* at home between the split and his Lord (R-512's reading as it was). A player with no stay
  is no defender; his runs of set-out or stood readings of `TURN_S` or more are kept in the play's new key `came` (`players`: who, from, to, how,
  where, from_main, why: "the split died first", "the split left first", "turned back"; `collapse`: those from the main fight; `full`: every
  living player on the defence or coming at one reading of the phase).
- **The head** of a phase names everyone counted in it, later comers with " from m:ss"; `who` on the defenders' play is all of them. The numbers
  and the arithmetic (monks, damage, the job) stay on the n there most.
- **Test 1, his fifteen cards, the function fed the card's own split players over the card's window: 9 met, 6 not** (3, 8, 9, 10, 12, 14). With 18 s
  fed either side so that a stay cut by the window's edge can be read: 8 met (12 and 14 met; 5, 6 and 11 lost to players fed as a split before
  they were one). What the data say of the failing cards: card 8, Dz's Monk 1 is within casting range from 7:58 to 8:00 but the R-519 sorting gives
  him to the main fight; card 9, Men's 8 Monk lands no heal in the window and is in range one odd second; card 10, cope's Hammer A and Mes/A stand
  among three or more of HC's other players (the stand is beside the door) for part of their time in range and reach 10 s and 6 s, the 7 Monk for
  all of it; card 12, the Hammer is in range from 5:28, the window's last second (in the plays he is counted from 5:02, setting out); card 14,
  cope's 8 Monk is in range 8 s of the window (in the plays, from 13:26); card 3, hold's Mesmer has a stay (10:56 to 11:06) and the 7 Monk's is
  cut by the window (in the plays only the Water Ele is told).
- **Test 2, the development set** (82 games, 0 errors; main's key 75261d1e): **297 Classic pass, 25 fail** (r8-label, my run: 317 and 5). Of the
  six rows: f1-45cf-11 and f1-a8ba-15 pass; f1-d492-64 (nobody defends, as marked, but the play now starts at 24:40), f1-3d0f-13 (the AoB Derv is
  named "from 2:30" in a play that begins 1:58), f1-572c-23 (five named over 3:02 to 7:02) and f1-15a2-24 (three, and the turn's eight) fail.
  Twenty-one rows outside the six fail, most by a play's start moved or by "n v n from" words. Split rows 64 of 87, collapse 4 of 6. The self-check
  (R-488) counts 4 players in two fights at once (0 before). p5 6 of 13, p6 4 of 8.
- **Test 3, `compare.py` against r8-label (my run, 7,040 plays):** 6,838 plays; 3,131 the same, 2,453 changed, 1,218 gone, 1,084 new. The keys
  that moved are not only the defence keys and `came`: `t1`, `job`, `met`, `answer`, `call`, `size`, `track.splits`, `facts.ratio.*` and
  numbers plays (612 changed) move with the phases, since a split's phases are cut by its defenders.
- **The stop of read 5, section 2 applies. Nothing was mended.** `came`: 2,034 entries on 2,086 plays (1,909 set out, 125 stood; 1,561 turned
  back, 435 the split left first, 38 the split died first; 1,477 from the main fight); `full` on 279 plays.

### 56. The stay, stored (round 9, R9-8; Fable Analysis 60's batch read 1, section 1.4; R-1149, R-1151, R-1162, R-350, R-546; `decisions.stays`): stored beside the record of decisions, read by no play

- **Report part / grid row:** "The stay" (the flag family's third answer, R-1151): one decision over two or three caps
  where a team keeps all eight at the stand to kill. Stored only; no play reads it (R-496).
- **Built (`decisions.py`, one line in `moments.round4`, one constant in `common.py`):** `decisions.stays(M, plays,
  deaths)`, the count's `stay2.py` as built, read from the engine's own functions (`flagstate.flag_at` and `lying`, the
  scoreboard's flag lead, `st.caps`, `Moments._boosts`, `main_alive` (R-335), `place_at`, `flag_pushes` (R-371), the
  deaths record's `after.back`, the defender's first play of each split). Stored at
  `flag_cost[rid].decisions.stays`, ids `s0`, `s1` ..., its own, so no decision's id moves.
- **The start, as decided at his word** (left to Fable, 13 Dec): no limit on their flag (`STAY_THEIR_FLAG_S = None`);
  a flicker is not a stay: one ended by a clocked end inside that clock's own seconds (already under way), or held under
  `JOIN_S` (R-350, `STAY_HOLD_S`). Flickers are kept apart under `decisions.stay_flickers` with no id, for the checks
  only. Each stay stores `ends_at_start`, the ends already true at its first second but for their clocks.
- **The ends** (R-1151): any player sent home for a flag (also after a res at home); a split by either team (stored
  plainly by who sent it: the count's "split A" is a split by B); a push by either team, with a Lord-or-pit mark; back
  on its own ground; players away (A or B); the match over; 600 s read. A kill does not end it; one player out to push
  their runner does not; a fight on their half with the spare at the stand is still the stay (R-1162).
- **What each stay stores:** `ended` (`how`, `by`); `caps` and `boosts` of each side inside it; `flag_lead` and
  `tally` at start and end; `spare_by_second` in runs (in hand, on the ground, its carrier, none; no attacker counted,
  R-1086; no weapon sets, R-1100); `terms.pairs` (seconds on each pairing of attackers, kills and own deaths in the
  main fight apart, R-1101) and `terms.deaths_anywhere`; `kill_terms.cells` (the main fight's seconds by killrate's
  cell, with A's kills and deaths there; the usual kills on those terms are not stored, they need the table over the
  counted games, R-1084, R-1089, as `decisions.NOTE` says); `B_stayed` (R-1151) with B's pickups at home; `at_end`
  (who holds the stand, each team's seconds to its boost, A's spare at the stand, seconds since each team's last
  cap); the two choice points `at_cap_over` (at each A cap, the seconds to the first player leaving for home or what
  ended the stay first, with the linked decision) and `at_their_cap` (at each B cap, the spare at the stand and the
  seconds to A's cap over, H26); `at_caps`; `soh` (R-456: before 22 October, either flag carried by a player with
  Shadow of Haste on his bar).
- **Where it meets R-546:** an "after our cap" decision whose cap is A's cap over inside a stay carries `stay` (the
  stay's id) and `counted` ("in the stay: its choice at the cap over"); the stay's `at_cap_over` names it. Outside a
  stay nothing changes.
- **Test, the development set** (on `round-9` after the join): 0 errors, self-check 0; plays 7,094 the same, 0 changed;
  the record of decisions 6,181 compared, 36 changed, only in `stay` and `counted`; main's key 322 pass, 5 fail, all
  owed. The engine's stays against the count's, stay for stay: 31 of 31 on the as-counted start; on the decided start
  57 of 58 on the 82 games (the one apart is upstream: hold v Dz 3:23, a split read from 1:28 today against 3:58 in
  round 7's plays) and 42 of 42 on 15 games read for the named cases; flickers 21 of 21 and 102 of 102. His examples
  all hold: R-1151's push v chic (chic 14:20 to 15:01, 16:30 to 17:34, 19:13 to 20:31; push 20:38 to 22:18), R-1162's
  hold v chic 9:26 to 10:31, hdm v HC 14:02 to 16:26 ("a kill does not end it"), Team v Crew 17:09 to 18:02 (sent
  home), RACK v chic 6:21 to 7:28 (RACK's own split), Apes v MBP 6:14 to 8:07 (held until nearly boosted).
- **On the full pool (trial 49157416305, round 9's checkpoint):** 0 of 1,010 stopped; the stay moves no play (on the 82
  games the trial's plays equal the join's run without it, play for play); stays and flickers are stored in all 1,010.
- **Count 6 again from the stored fields** (97 games): 56 stays end with a runner sent home, the spare spent in 53; where
  B holds the stand when he leaves, B's boost is 91 to 120 s away in all 16; kills in the main fight 14 made against
  37.9 usual. The stays called off are those where the kills are not coming (his "both", R-1151's answer 3).
- **Not built:** the usual kills on the stay's terms (the table pass prices them); R-1161's cut of "a flag already in
  hand" by the stand theirs (needs the stand by the second: the flag design).

### 57. Giving ground: the main team goes home (round 10, item 6; R-1169, R-496, R-384, R-1176; Fable Analysis 61's read, items 6 and 7 and section 6.5; print P3; `facts3.giving_ground`)

- **Report part / grid row:** R-1169's new row "Giving ground: the main team goes home" (decision: stored as fields, no
  call; execution: n/a; the other team's side: whether it follows; costs in ground, NPCs, flag seconds, deaths). His
  answer on falling back (R-1169 and section 6.5): the description stands and it is not a huge decision usually, so no
  label of chosen or driven is drawn. Nothing reads these records (R-496).
- **Built on the engine's own move, not beside it** (the read: the engine already held a ground-back move at 401 of
  P3's 523 moves home). `Moments.ground()` is read as it stands (no change to `moments.py`, builder A's file). One
  record per main-group move with `way` "back" that ends on its own ground (footmen, a door, the pit, the base:
  `to_own_ground`), or whose main team (R-335, `main_alive`) is more than half on its own ground within 20 s of the
  move's end (`home_at`; P3's own window: ground() ends a move where the walk slows, and the team walks on in). A door
  is its whole area (R-384, R-1176): the kinds are `place_at`'s.
- **Fields** (P3's, as `GIVE_NOTE` says): t0 and t1 of the walk, from, to, distance, who and how many; `pressed` and
  `followed` (ground()'s own); the stay on own ground from `home_at` (gaps of 3 s, P3) with its length, how deep in the
  first 30 s, and how it ends (comes out, wiped, main team down to one or none, the match's end, a break then home
  again, mixed); own and their deaths and the kill attempts on the team from 20 s before t0 to t1 (each attempt with
  whether its target was of the walk); the other main team within casting range (`_reach` < CAST_R) at the start and
  arrival, its seconds in range over the stay and the longest run; their split records on its ground at the arrival,
  their players in its base, the players of the walk standing with their split at the arrival, and `on_their_split_s`
  (seconds from t0 to the stay's end a player of the walk is within FIGHT_LINK of one of their split on its ground);
  its own split under way at t0; seconds to its base res; its runner away (a flag run under way whose runner is not of
  the walk). Kill attempts not given: stored as not read with the reason (R-460).
- **Test (Development check 49181097584 on 8643a4a1, against main):** 82 matches, 0 errors; plays 7,094, 0 changed;
  main's key 322 Classic pass, 5 fail, all five owed (as main); every part of every match's record the same as main's
  but the new `facts3.giving_ground` (read locally, the run before the last field). 666 records in 82 games.
- **Against print P3:** all 401 of P3's moves home that the engine held are held; the 122 it did not hold are the same
  122, each with the reason read from ground() (42 walked less than GROUND_MOVE; 24 held by a record outside P3's
  window; 24 a long walk ground() does not read as one move of the same players within GROUND_S; 16 the depth jumps,
  the main team changing or a res; 9 a back move ending short of its own ground with no arrival within 20 s; 7 under
  three in the main team). The 523 seconds and the 122 with their links: the hand-in's folder (`r10-build-E/the122.txt`).
  P3's ten: nine held; Men v Crew 4:15 is one of the 122 (walked 1,875).
- **The full collapses told apart** (R-508; the 93 told on the 82 games): every one is still told as before (no play
  moved). 58 have a record of this reading within 15 s; of the 74 records beside them 46 stand on the split
  (`on_their_split_s` > 0) and 28 never do (another part of the team went). Of the 595 records at no collapse, 444 never
  stand on a split of theirs: the move home as Fable described it, a stay on its own ground. The 151 that do are answers
  to a split at home that are not a whole-team collapse. The field tells landing on the split from staying home; no
  label is drawn from it.
- **Not built:** a chosen or driven label (section 6.5: none in round 10); the fight state at the move (item 7,
  `fightstate.py`, builder D). The 666 records are the same with
  round 10's split starts joined; to be run again now that round 11's two groups are in: ground() reads the main team and the split records.

### 58. Each fight's own state (round 10, item 7; Fable Analysis 61's read, section 1, items 6 and 7; R-496, R-460; `fightstate.py`): stored beside the whole team's figure, read by nothing

- **Report part / grid row:** "The main fight while a split is out" and "Splits and their answer" (who is winning each
  fight). The whole-team figure (the win model's `fight_state`) sums every player, so a team whose split stands in the
  enemy's pit reads as losing its main fight (P3: with its own split out the whole team reads in the lowest third in 43%
  of readings against 33% for the main fight).
- **Built (`fightstate.py` only):** the same held-out predictions as before, kept per player as well as summed.
  `_save` writes the team sums exactly as before (`<rid>.json`, the old figure: unchanged, so the win model's tables are
  unchanged) and beside it `<rid>.players.json`: each player's risk of dying in the next 10 s every 5 s, by his role name
  within his team (unique in a match; two rows of one player at one second stop the build, R-460). `fight_states(rid, M)`
  writes `<rid>.fights.json`: every 5 s, every group `Moments.fights` names (as the engine reads them, with the fights
  switch as it stands), with its numbers, players, place, and for each team in it the other side's expected deaths less
  its own over that group's players only; `main` names the team(s) whose main fight it is (the group holding most of
  that team's living main team, `Moments.main_team`; none while it has none alive). A fight's player with no prediction
  is named under `unread`, never counted as nought silently. `fight_diff(rid, t, tag, ids, m)` gives the figure for any
  set of players. No cut for "losing" is drawn (P3: the asked cut .02 sits near the 67th percentile; the cut is the
  fight state's own matter).
- **When it is written:** `players.json` with the predictions (`build`, `build_group`, `build_extra`: the Train batch's
  prepare job, `learning.fightstate_extra`). `fights.json` needs each match's `Moments` (about 6 s a match): it is a
  separate step, `fightstate.py fights [--jobs N]` or `build_fights(ids)`, or on first asking (`fight_states`). Its
  folder is the predictions' (`_dir`, keyed by the measurement layer and the training set), so a stale record is never
  read. Decided by the co-ordinator (13 Dec): it is built on first asking (`fight_states`, by the hypothesis lanes), not
  in the Train batch's prepare job; no play reads it yet (R-496), so the checkpoint needs nothing from it and the
  workflows are unchanged.
- **The cost in prepared data** (115 games): the team sums 9.2 KiB a match (1.4 gzipped); the per-player figure 31.4
  KiB (6.3 gzipped); the fights record 114 KiB (4.8 gzipped). At 1,106 trained matches about 35 MB and 125 MB on disk,
  7 MB and 5 MB in the `cache` branch's gzipped tar.
- **Tested** on a scratch training set (P3's: the 82 development games and the named games, six groups, a scratch
  cache): the per-player figures equal P3's scratch fit at all 414,111 readings; the team sums equal the per-player sums
  to rounding (largest gap 0.0008 over 53,636 readings); 0 fight players unread. Team v TFS 7:10 to 7:50 for Team: whole
  +0.08 (4v4 at TFS's front door +0.03, the main fight; 3v4 at TFS's pit +0.05), 7:20 -0.01 (3v4 at the pit -0.04, 3v3
  on the field +0.02), 7:30 +0.07, 7:40 +0.14 (5v4 at the flag stand +0.13), 7:50 +0.54 (5v3 at the flag stand +0.52):
  the turn is the flag-stand fight, as P3 had it. Book v hold 17:38: whole -0.67, 2v7 at Book's pit -0.65 (17:28: -0.31,
  3v7 -0.30). Lane 2's forty printed (`r10-build-d.md`). On the 82, whole against main fight every 5 s from 0:40:
  178,360 team-seconds, thirds differ 25,920 s, one losing and the other winning 1,855 s, correlation 0.903 (P3 23,625,
  1,775, 0.928: P3 added their main team's group when the main fight held none of them; the stored record keeps the
  engine's groups as they are).
- **Plays:** none move (`compare.py`, the development set against main d2fb1327): nothing in the moments layer reads
  the fight state.

### 59. The flag set-off and second runners (round 11, item 1; R-1199, R-1210, R-1211, R-472, R-1078, R-1018, R-1193; `moments.py`, `decisions.py`): moves plays

- **Report part / grid row:** "Flag runs: their run, run again" and "Flag runs: in hand, double run".
- **The set-off** is the act of leaving his team for home, not the pace of a walk (R-1199). `left_team` is read on every run beside the old walk
  back (`walk_from`). It is the set-off only for a player other than the one who capped, whose walk starts by the cap and who had not left his team
  before it; every other run keeps the walk. His 63 flag rows keep their seconds.
- **Who can be a second runner.** A player home from a split or resed at his base (`home_from`, `home_second_runner`; R-1210), and one who
  was home all along (`home_all_along`, the switch `HOME_ALL_ALONG_DOUBLE`; R-1211: on his own ground every second of the capper's carry, and not
  with the main team at the cap). He is one when he picks up the next flag sooner than the capper could have (`picked_up_sooner`: the hall's
  walk home at the capper's own usual pace), unless he hands it to the capper (`to_capper`: a single run; not asked of R-1210's players). The first
  runner is the stored capper of the flag before. The second runner named is who carries it out.
- **Stored, read by no play:** the last second anybody could still set off (`_last_set_off`, R-1018); the run's legs and who took the flag out
  (`legs`, `taken_out_by`); which of R-472's tests kept a player out (`r472_exclusion`); `r1078`, whether the double was late.
- **Tests.** Single runs: HC v Team 10:24 (https://tolkano.com/match/1793916787231830), Book v Crew 12:18
  (https://tolkano.com/match/1791497697865084), ohno v Fun 2:41, Men v Crew 11:32 (https://tolkano.com/match/1790979575895112), hook v hold 4:39.
  Double runs: hdm v 옷옷옷옷 6:38 and 18:21 (https://tolkano.com/match/1790539516660729), hdm v hook 6:38 (https://tolkano.com/match/1791318826736662),
  Dz v Team 6:08, hook v hold 14:55 (https://tolkano.com/match/1793562839928070).
- **Over the pool** (trial 49512618160, 1,009 matches, before R-1211's change): double runs 1,976 to 2,146, of which 168 by a resed
  player, in 141 matches.
- **Known:** 93 doubles name one player as both runners, all but two in the opening; `r1078` calls Men v Crew 11:32 late; hdm v HC 3:46
  is one run where R-706 has two (PLAN 8 round 12, items d and k).

### 60. A team in two groups (round 11, item 2; R-1093, R-1094, R-1134, R-1189, R-1190, R-1205; `Moments.two_groups`, `two_group_splits`, `two_group_plays`): adds plays, moves none

- **Report part / grid row:** "Splits and their answer". A team on the enemy's side in two groups had its bigger fight told and the other missed.
- **The record:** one row for every spell in which a team stands in two or more groups of two or more living players, apart by R-1094's test (no
  monk of either in casting range of the other, held 12 s). Each group: who was in it and when, the ground it stood on and by which door, its
  arrival, the enemies on it, what it did, the flag, and whether a told play counts it (`told`). No group is named main or split (R-1134).
- **The plays:** a group of two or more on the enemy's ground that no told split counts is told as a split play of its own, an attacker's
  row and a defender's, marked `two_groups`. Parts at one door are one part (R-1124). A stretch under 12 s is not told (R-350), but one that ends under 12 s before a told
  split begins is the start of that split. A group defending against an enemy split is the answer and no split (R-1092). After its own
  told split has ended a group is a new play. An even divide is told with no main team named. Its defenders are read by
  `jobs.stretch_defence`, the told splits' own readings. It is not judged (`judged` False), and `cases.py` leaves it out (`_two_groups_split`).
- **Tests:** Men v NwAy 3:50 (told from 3:56, https://tolkano.com/match/1789851043710915); SKT v NwAy 12:30 and NwAy v SKT 15:28 to 16:32
  (https://tolkano.com/match/1789675588805767); Team v BcS 12:12 (https://tolkano.com/match/1792261725927552); Men v hold 13:58
  (https://tolkano.com/match/1793564937212998); ohno v One 11:54 (https://tolkano.com/match/1789837325566566). None told: Men v NwAy 11:00
  (R-1209; its two groups, three and four, are in the record: the key's row g2-5061-missed-1, `review.py`'s `two_groups` check) and his four stretches of R-1204.
- **Over the pool** (trial 49512618160): 489 splits added in 283 matches; the seconds in no play of either team 6.2% to 6.0%.
- **Known:** 41 of the 489 share a player with a split told at the same time; no way in or back, no "when it left" and no job on an added split
  (PLAN 8 round 12, item b); ohno v One is told from 11:54, his 11:26 (item f).

### 61. Who joins, who collapses, the defenders' record, and when a split left (round 11, item 2; R-441, R-429, R-1202, R-512, R-1110, R-508, R-1193, R-1092; `jobs.py`)

- **Report part / grid row:** "Splits and their answer" and "Split: when it left".
- **How a defender comes** (`comes_as`; moves plays): home for his flag, up from the base res, or home already when he turned: he joins, whatever the
  numbers (R-1202; "home already" is Claude's reading). Every other comer follows R-441: a collapse where the whole defence, those there with
  those who come, is at least one more than the split, else a join. Both in one change are two rows (R-514). A defender away under 12 s has not left and is
  not named as coming (R-488).
- **When a resed defender counts** (`res_waits`): once he has stood within casting range of a counted defender 12 s unbroken, or is in casting
  range of a split player himself (hdm v hook 8:17 and about 10:31, his two moments, https://tolkano.com/match/1791318826736662).
- **A full collapse with no turn read** needs players met who did not come up from the base res (Team v BcS 18:11). One exception stands, RJT v RACK
  12:28, until a res at the base is told from a res where he fell (PLAN 8 round 12, item l).
- **The defenders' record** (`split_defenders`, stored, read by no play): for every told split, each defender's acts with their seconds: in the split's
  way (R-512), in casting range (R-1110), trading, coming for it (R-508), home for his flag (R-577, R-1202), in another fight; and each change of
  the defence with who came, as what, and how it is told.
- **When a split left** (`split_left`, stored, read by nothing): each split player's last walk out, when he was gone and how (home, back with his
  team, caught on his way out, killed where he stood); the split's own (`out` its last living player's, `out_first`, `out_any`), the stretches it
  stood again (`stood`), every enemy's turn for it (`turns`) and who was still after it (`after`). A chase runs to R-1092's end.
- **Tests:** NwAy v Men 11:48, a join (https://tolkano.com/match/1789804082744405); hdm v hook 6:24 and 7:16; RJT v RACK's last split player
  leaving at 7:04 (https://tolkano.com/match/1793779842649488).
- **Over the pool** (trial 49512618160): collapses 1,508 to 1,094 (of 550 no longer told, 427 are now joins), full collapses 599 to 582.
- **Known:** a defender who turns late restarts the clock of `split_left`; `stood` misses a fight that moves; RJT v RACK 4:56 is no longer told
  as the collapse he marked (PLAN 8 round 12, items g and n).

### 62. Doors and ways of runs, splits and collapses (round 11, item 3; R-1195, R-1196, R-1198, R-309, R-312, R-315, R-388; `ways.py`): stored, read by no play

- **Report part / grid row:** "The way the flag is run; the route of a run" and "Splits and their answer". Where a team was going is identified
  only; whether it was the better way is a hypothesis (PLAN 8 item 13).
- **A run** (`run_ways`, on each flag run): the door the flag left by, with who carried it; the capper's walk home and the door he came in by; the hall's
  choice where it has one: Druid's (over the vine or the front door way), Jade (portal or bridge), Imperial (the short way or the long way; no door
  told there). A step back by Shadow of Haste is no way walked (R-456).
- **A split** (`split_ways`, on each split): each player's way in and door, the players who set out on it told from those who came to add to
  it, and his way back to his main team; one way for the split only where they all took it.
- **A collapse** (`collapse_way`, in the defenders' record): each collapser's way, and each joiner's, from his turn until he stands with a split
  player: the door he left by, the collapse route, the gate or the teleporter. None walked says which: already at the split, already at home, or the main
  fight was at his own door.
- A collapse route is read on the eight halls of R-1196. A teleporter is read in its drawn direction only; Solitude's goes out, never in
  (R-309). Gates are read on Weeping Stone alone. Isle of the Dead's doors are marked as not mattering (R-1198). A way not read says why (R-460).
  No cut was set.
- **Counted on the development set:** 450 splits and 1,235 runs. No counted game was played on Wurms, Frozen, Warrior's or Burning: their ways
  are unread.
- **Known:** the door the plays tell is still the old field, wrong on 144 of 989 runs where this record is right; the teleporter step
  once missed at 옷옷옷옷 v RACK 8:15 (https://tolkano.com/match/1792262302849712) is read since section 70 (PLAN 8 round 12, items c and m).

### 63. NPCs balled by a Dervish (round 11, item 4; R-995, R-1200, R-1201; `execution.npc_balls`): stored, read by no play

- **Report part / grid row:** "Split: NPCs balled for a Dervish".
- **The reading:** a ball is one swing that landed on two NPCs or more, a knight or footman among them. Swings on NPCs 8 s apart or less are one
  stretch. Each stretch: his swings on knights and on footmen, how many balled, what with, the damage they did and how much of it
  by the balls. Swings that missed, and those on archers, the Bodyguard or the Guild Lord alone, are kept apart and never counted against him.
- On each play's execution record (`npc_balls`) and for the whole match; `python3 execution.py npcballs <id>` prints a match's.
- **Over the pool** (trial 49512618160): 2,562 stretches in 625 matches; 48% of swings balled (knights 50%, footmen 46%); the usual over stretches of five
  swings or more is 50%, from 0 to 78%; 40 damage a swing. The usual is not stored in the engine.
- **The limit, permanent:** the replays hold no NPC's place, so nothing says a second NPC was in reach. No line between good and bad is set (R-465).

### 64. Flag records (round 11, item 5; R-923, R-535, R-1085, R-1193, R-288, R-496; `decisions.py`, `execution.landed_on_runner`): stored, read by no play

- **Report part / grid row:** "A flag handed on, dropped or left lying", "The flag brought into a fight", "Saving a flag run".
- **A flag dropped to answer a split** (`_dropped_for_split`, the kind "flag dropped to answer a split"): whose drop, how long the flag lay, and whether
  it was lost. 158 on the development set. A part-run put down to defend is one act with both facts stored.
- **The flag in a fight** gains who brought it (`brought`), whether a hand-off was open (`handoff_open`) and where it was put down (`put_down`).
- **Landed on a runner** (`landed`, on each flag run): every snare and knockdown that landed on him, by whom and how long. No verdict, and R-288's
  signs are not used.
- A flag in hand, nobody answering a cap, and both flags up with nobody capping: section 69.

### 65. Damage prevented, hit by hit (round 12, item 6; R-1213, R-1215, R-496; `prevented.py`, `facts3.prevented`): stored, read by no play

- **Report part / grid row:** the fights, round 12, item 6. Sections 65 to 70 landed together: Development check 49828507058, no play gone, new or moved.
- **The shape, shared by 65 to 67 and 69:** `t`, `team`, `who`, `on`, `skill`, `what`, `n`, and (65 to 67) `grp`, the linked group of that second, whose
  rosters are in `parts2.groups`. Players are agent numbers. Each module's opening text gives every `what`.
- **The reading:** every hit a prot made smaller, took to nothing or blocked: its second, who cast the prot, who was saved, and who swung where the replay
  shows it. A blocked attack counts as what that attacker's attack usually hits for (R-1215); `flat` keeps gvg.report's 36.
- **A sum counts a block at `n` x `odds`** (`prevented.total`): an attack with no damage may be an ordinary miss, so `n` alone counts misses as blocks.
- **Beside gvg.report** (25 games built on, 25 fresh): Shield Guardian exact (1,025 of 1,028; 827 of 829); Guardian within 18% for half of the fresh
  teams; Shielding Hands 53,391 against 62,625, as gvg.report also holds the prot on a team's own knights, archers and footmen, which no replay stores.
- **His example:** cope v Men (https://tolkano.com/match/1790719612804763) 13:38 to 13:41, cope's Prot: 175.5 prevented, gvg.report's own figure.

### 66. Interrupts, shutdown, cleans and reses as events (round 12, item 6; R-1197, R-1213, R-496; `parts.py`, `facts3.parts`): stored, read by no play

- **Interrupts:** every one thrown, landed, missed or not made, by whom, at whom, on what cast and how far in. Landed ones equal gvg.report's for every
  skill but two, each one short. A cast stopped by something else (a knockdown, Shame) is kept apart. A Ranger's shot at somebody casting nothing has `of` empty.
- **Cleans:** `clean` holds only what he counts (R-1197: Cripple and Blind on those they hurt, Daze, hexes that shut down); everything else, Weakness among
  it, is `clean, other` (2,353 and 20,302 on the 82 games). Weakness put on an enemy is still under shutdown.
- **Reses:** begun, done, interrupted, faked, given up, stopped as he was up, or broken by the caster's death.
- **Examples:** hdm v Men (https://tolkano.com/match/1792268622438647) 9:18.5, Men's Ranger's Savage Shot lands; cope v hold (https://tolkano.com/match/1792529820170126) 18:24.7, cope's
  Mesmer's res of the Warrior interrupted.

### 67. Spikes and their catch, damage, healing landed, monk energy, who stands with whom (round 12, item 6; R-1197, R-1213, R-496; `parts2.py`, `facts3.parts2`): stored, read by no play

- **Spikes** are `execution.attempts`, `pressure` and `thrown` as they are, no new definition: who landed first, who joined and for how much, each prot,
  heal and interrupt for the target, and how it ended. `of` is the attempt's number.
- **Healing** is what landed, the overhealing apart (`over`): worked out from the target's health between readings. Shield Guardian's heal as it blocks is added
  by rule, `mark`ed. Regeneration is not in the replay as healing, so a Shield of Regeneration 8 Monk reads up to half low.
- **Beside gvg.report:** damage, half of the players exact and four in five within 4%; healing, half of the backline monks within 3%, four in five within 8%.
- **Summing:** `heal for him` and `prot for him` repeat `heal`, and `joined` repeats `damage`; one death can end a spike and a pressure both, so deaths are counted from the deaths.
- **Monk energy:** gvg.report's least and most every 2 s, with its bounds. `parts2.with_groups` puts `grp` on any list in the shared shape.
- **Size:** 65 to 70 make a stored match 20% larger (5,372 to 6,431 KB), most of it these events; about 1 s more a match to read.

### 68. Lord damage and the kill on the plays that got them, and the facts of a Lord push (round 12, item 7; R-1185, R-1212, R-1181, R-1187, R-632, R-496; `lordfacts.py`)

- **On every ordinary play, `lord_got`:** the Lord damage its players did, and the Lord kill it won; None where they did none. A hit within 30 s (`LORD_GAP_S`) after the
  play, by players who stay on him, is its result, kept apart as `after_its_end` and never added to another count. A hit under two plays is on both, `shared`: never add it
  across plays. No play reads it. On the 82 games 98% of Lord damage is on a play; where the observer did not see the Lord it says `unseen`, never a nought.
- **Examples:** chic v DUM (https://tolkano.com/match/1794971825434860) 17:30 and 19:16, chic's split: 2,015 and 1,458 with the kill at 19:28. Fun v hold
  (https://tolkano.com/match/1792258899531919), hold's 10:12 to 11:30 numbers play: 1,586, of it 997 after its end, the kill at 11:37.
- **`push_facts(M, EX, t0, t1)`, stored on both rows of the Lord push as `lord_push`** (`jobs.lord_push_facts`; on main 18 December, section 25): the sends from setting out, whom each team
  sent and kept, what both had then, Lord damage against trying to kill, when a team came off the Lord, and how it ended. His seven R-1187 and R-1212 games hold.
- **The archers (R-1226):** its pit NPC counts read the pit by the archer's own number. Nothing stored changed by it; in the facts of a push only the NPCs up move (ohno v One
  (https://tolkano.com/match/1789837325566566) 21:00: One has 3 up, not 4). Hits on Solitude's archer by the bridge count there as on a pit NPC.

### 69. A flag in hand, a cap nobody answers, both flags up (round 12, item a; R-1207, R-1095, R-553, R-1085, R-486, R-496; `flaghand.py`, `facts3.flag_hand`): stored, read by no play

- **Four kinds:** a flag in hand 10 s or more, a flag lying up the field, a cap nobody answers, both flags up and nobody capping. No verdict: whether it was right is a hypothesis (R-1207).
- **The reason, second by second:** he waits, is held up, is in his team's fight, or it cannot be told. A stretch is cut where its reason changes; `whole` holds the stretch it was cut
  from, so **stretches are counted by `whole`, never by row** (534 flags in hand are 1,271 rows).
- **On the 82 games,** by carried seconds: waits 64%, in his team's fight 22%, held up 10%, cannot tell 5%.
- **Examples:** One v ohno (https://tolkano.com/match/1789648094522826) 0:39 to 0:53, One's Mesmer waits, his to cap; RJT v RACK (https://tolkano.com/match/1793779842649488) 2:31 to 2:57,
  RACK's Stand Mes stays for the extra time.
- **Known:** 43 carries in 20 games have no recorded end and are run on to the end of the flag's life.

### 70. The added splits' ways, and two facts on every told split (round 12, items b, c, m; R-1190, R-1195, R-496; `addedsplits.py`, `ways.py`): stored, read by no play

- **`added_splits`:** each split added by section 60 gets its set-off, way in, way back, when it left and how it ended, with the told splits that share a player with it (69 in 34 of the 82 games).
- **`told_split_facts`:** who set out before the told start, and the door each player used. **`carried`:** the told door is one no player of that stretch used, kept from an earlier stretch (OG v cope
  (https://tolkano.com/match/1792268603691382) 23:30, told back door, OG's Hammer at the front 34 s). 44 plays of 24 splits; the play's words are not mended, as that moves them.
- **A teleporter** is read by where the player lands: 옷옷옷옷 v RACK (https://tolkano.com/match/1792262302849712) 8:15, Monk 5 is out of RACK's base by it.

### 71. The price fit's preparation (round 13, item 9; R-1049, R-1055; `common.FIT_BUILD`, `features.py`, `nodes.py`, `model.py`): on main 16 December 2026, switched off

- **Off, nothing changes:** Development check 49864895335, 82 games, 7,220 plays the same. The switch goes on only for the one fit (R-1055), never on main before it.
- **On, the mends:** no reading from the result on is fitted or scored; a player is dead from his death's second; a player read at 0% health with no death recorded is alive (70 stretches in 37 of the 82 games;
  hold v BcS 4:24, BcS's Monk 2, https://tolkano.com/match/1792529290970243); monk energy is one pool of 62.
- **On, inputs to try, each a candidate alone:** a res in hand, his four energy bands, a spare flag while the stand is not ours, a player at -16% or worse in their reach, a certain boost quiet where a Lord's
  damage was never seen (the 46-point jump's cause).
- **Not to be fitted as it stands: a res in hand** (`_res_in_hand`) reads bars seen over the whole match, so it knows the future: at 0:00 the team blank against an enemy with one won 95% of 456 matches.
  `no_res_dead_diff`, in the price of record, rests on the same bars (`_res_index`); its effect on the price is not measured. The other candidates gave no gain (run 49869584410).
  **The way to know it without the future: his R-1232, held on 1,005 matches.** In teams with 12+ deaths a hard res is seen on 78% of front players with Ritualist second and 0% of the others, 88% of Mesmer/Ritualists,
  82% of Mesmer/Monks (Resurrect), 0.3% of backline monks; of teams with two, 89% have one front and one mid.
- **Known with it on:** four plays' "kill attempts by pressure" differ (NwAy v Men 4:32, https://tolkano.com/match/1788820552239359; RJT v RACK 11:08, https://tolkano.com/match/1793779842649488), put down to R-1076's 55% line, not held apart.
- **Tools:** workflows "Price faults" (a price at each known fault; fits nothing), "Price unseen games" (names them; pricing is spent once), "Price candidates"; `tools/golden/price_faults.py`, `price_unseen.py`.

- **The last preparation (18 December 2026, job P, switch on only; Development check 50308142511: 7,152 plays the same):** a res in hand is read from casts seen by that
  second, and one not yet seen from a carry chance by professions (`data/model/res_carry.json`, 1,006 matches, each match's own players taken out; R-1232's examples hold); the
  pit from the hall's learned place (`data/model/lord_places.json`, the middle of the other matches' melee estimates), or where no counted match has learned the hall, the Lord he
  placed, said loudly in the record (`integrity.pit_from`); the Lord's health at the second's start; who is alive only from what the record holds by that second.
  **Cut test again** (Lane pass 50308146666): no input tells the winner. Left differing, none telling it: the spare flag 0.9% of cuts, the Lord's health 5.7% (whether his damage
  was seen). The harness's "FAILED: no_res_dead_diff not caught (switch on)" is its old expectation, not a fault.

### 72. The flagger by the second (round 12, job M1; R-1148, R-1156; `moments.py`)
For each team and second, who its flagger is and what he is doing: carrying (pickup to put-down or capture, however short), going back
(the whole walk home for a fresh flag, from the second the run record has him set off) or at the spawn (waiting for the flag he then
takes; from the gates where he has waited in his base since). No test of its own and no figure: a player is no flagger for where he
stands. Stored as `flagger`. Known misses, all late starts and none a wrong man: HC v Men 20:00 to 20:13; hold v BcS 0:00 and NwAy v
Men 0:00 (the first part of the wait); Book v Apes 11:38. A player who went home for a flag and never took it has no pickup and is not
seen. The push on a flagger still reads `_flagger`.

### 73. The numbers' seconds and reasons, and the runner counted back (round 12, jobs A, P, N2, N4, L13, L14, K3, M1, M2; R-431, R-488, R-552, R-585, R-1228, R-1230, R-1231, R-1240; `moments.py`)
Seconds (A): a count is told from the second it begins and the row keeps the second the difference begins; a death's count is told
however short. Reasons (P, `_count_why`): each count says its own, read over its own seconds and where the numbers were that count; a
death is one in the record; runners and splits are weighed in whole players over the count; a death beside a runner stays a kill's.
Who is a runner (N2, `_running`): the flagger fact of section 72, on a pickup that was a run. The old figures for standing near the
spawn and for the seconds after a pickup are gone.
Runners counted back (N4, `_runners_only`, in `_numbers_in`): counts that are level with both teams' runners back are dropped from the
front of a fight; all level, no row; what is left must pass the same tests as any fight. The walk back (`walk_backs`): from a cap until
he is next counted in a fight with a team mate in it, or has come within casting range of a team mate and stays JOIN_S, in a fight or not
(R-1231, "until he is back with his team"; since 19 December, section 84), his death, his next pickup or the end; `_split_candidates` ends it when he is
counted on a split or a defence. A runner who lost his flag and walks back is not covered (settled 16 December, batch read 32).
The reason told (L13, `_left_over`, `_reasons_told`; R-1228): dead against dead, split against split, on the way against on the way, then
split against on the way; the most of what is left of the short side, both where two are left alike, as most of the count's readings have
it; a death that opens the row is always among them, one inside it says kills alone. "A runner away" only where nothing else is left for
most readings. Each count stores "reasons", "left" and "because_up" (the other side's men away). The words only: `_count_why` (the short
side alone) still decides what is told and for how long it is judged (`source_cut`), as batch read 30 withdrew what is left as a cut.
Twelve changed reasons read on the record: 8 right, 2 wrong, 2 either. A kill left is said even where more splits are (L14).
"On their way" is said only of a man who is nearer to the fight's middle at the end of the count than at its start (`_coming`, L14); ten more read: 7, 1, 2.
Tried and replaced: a walk back that ended at any fight, a duel of his own included.
Numbers fights in the 82 games at the last step (N4): 829 to 714. Known limits: 144 s in the 82 games are under no play, the walk after a cap among them
(owed next round: the run's record stores when its runner was back); Men v NwAy 10:14 starts 8 s late (owed). A runner who caps and stays at the stand: section 75.
**The reason told where it changes (K3, on main 18 December, 13f127b0; R-1240: "from kills" is not to stay a known fault).** `_reasons_told` takes a count's
readings in order as runs of one left-over reason, each measured from where that reason began in the row (back through earlier counts), steadied as counts are
(R-488: the shortest run under JOIN_S goes first, stood through by the run before it; a first one with none before it is left out). A death-made count keeps its
first run as kills (R-585, R-1228). The first run is the count's `reasons`; `why`, which makes the job, stays the most of the count's readings, so no start, end,
count or job moves by it. Later runs are stored as `counts[i]["then"]` [{from, reasons}] and told ", then from m:ss from ...". By R-552 kills is told while the man
is dead and the res ends it. A reading with only the flag's men left at the count's numbers is a run of its own, the flag run's (R-1230: "from a runner away", or
"from a player holding the stand"), no longer stood through (M2). Tests hold: RACK v hdm 5:22 and Men v NwAy 4:36 (R-1228); hook v hold 20:04, split then kills
from 20:18 (his choice of Fable's (a), https://tolkano.com/match/1793562839928070); hold v BcS 26:26, split then kills from 26:40 (https://tolkano.com/match/1792529290970243); Men v Crew 5:58 (his f1-5168-8);
hdm v One 8:00, kills to the runner's run (https://tolkano.com/match/1792187926837987). hdm v hook 9:44 is "kills, then from 10:00 split elsewhere" (https://tolkano.com/match/1791318826736662): hook's
Dervish, up at the res, walks out by the pit to hook's other fight at the back door, so for the front-door fight he is split elsewhere by `_coming` (the raw record;
Claude's decision, his to overrule). push v True 1:58, 옷옷옷옷 v cope 5:46 and Apes v cope 15:56 now say kills first, against batch read 37's hand table: measured
from the row, the dead man is dead 12 s or more when the count opens.
**On their way from walking, not casting (M1, `Moments.moving`, `_step_len`).** On his way: alive, in no group with an enemy, carrying no flag, and walking (a
step of about half a run or more: `engaged_in`'s own figure turned round, no new figure) at some second from JOIN_S before to JOIN_S after. It was "starting no cast
or attack" in that window, so a player who re-enchants as he walks, or whose res is logged as a cast while he is still dead, read as standing. Read only by
`_short_because`, and through it `_short_why`, `_left_over`, `_reasons_told` and the call. Of 444 readings that differ, every one is a player casting as he walks.
Apes v cope 15:56's "then" now falls at the 16:00 res (https://tolkano.com/match/1792700243996287).
**Both teams' runners counted back in a count's reason (M2, `_count_why`, R-1230),** as `_runners_only` already did: a short side level with its runners back no
longer makes the whole reason "runner away" from its own runners alone. Dz v Crew 10:38 (https://tolkano.com/match/1792704780630869) and NwAy v Men 8:18 (https://tolkano.com/match/1790011069779555) are told again.
**Check 50417387363** (the landing, against main): 0 errors, the gate passes; 674 plays changed (640 numbers), 20 numbers plays gone, 29 new. Guards f1-5168-8 and
w2-4629-28 follow the reason told where it changes (0703f688). Read on the raw readings: K3 15 rows, 14 right and 1 wrong in part (mended by M2); M1 about 24 rows,
19 right, 1 unsure, 1 wrong in part, 2 wrong (mended by M2); M2 8 of 8 right.
**Known miss, left (R-465):** xxx v NwAy 10:32 (https://tolkano.com/match/1788543911864579): xxx's Dervish walks away from the fight 10:34 to 10:44 and back from 10:46, but `_coming` gives
one answer a player a count, so he is "on their way" throughout; a direction for each reading would need a new horizon and reaches his `_coming` examples (hold v
Men 6:38, TFS v 옷옷옷옷 0:20). Apes v BcS 17:52 is unsure. The event that began each run (a death, a res, a leaving) is not stored.
`common.RUN_SKILLS` reads Dash under the record's own name, "Dash PvP"; 30 games' Mesmers are named anew.

### 74. When a comer to a split turned, and what he left (round 12, jobs S2, M2; R-1199, R-429, R-1202; `jobs.py`)
He has turned when he leaves his team for the split, not when he first shifts that way among them (`left_team`): no team mate who does
not come is within 1,000 of him, and still so 4 s on. It moved 76 split rows, 62 of them in words, almost all the second alone; two go
from collapse to join (OG v cope 1:32, his mark on p8-6; RACK v chic 20:02). `set_out` stores when he left what he was doing and what
that was (flag, base res, main, fight, home, other), and his next flag; no play reads it. Collapse or join is not decided from it.

### 75. The runner who stays to hold the stand (round 12, job N5; R-1233, R-1234, R-1228; `moments.py`)
After a cap the first fight he is counted in says what he did (`_after_caps`, `_hold_of`): alone in it with their flag's carrier, he was holding the stand, from his cap to the first of their cap, that fight's
end, his death and his next pickup; otherwise the walk back of section 73. One whom the split's reading has before they meet went to that split. No figure. He is set against their runner, one for one
(`_holding`, `_at_flag`, `_left_over`); "a player holding the stand" is said only if he alone is left. After the hold a short-handed fight is a numbers row like any other (R-1234).
Stored as `stand_holds`: "told_by" points to the push on their flagger where one is told (OG v cope 9:40, https://tolkano.com/match/1792268603691382; NwAy v Men 1:42, https://tolkano.com/match/1790011069779555), else how long
their runner was met (Men v OG 1:16, https://tolkano.com/match/1792260051043389). Check 49942216736: two fights new (push v True 4:26, NwAy v Men 20:54), none gone, 15 numbers rows' stored counts changed, no word.
Known: "met" is the second their fight begins, not the second he brings the flag (Men v OG 1:18, the 8 Monk there with it from 1:30). Both new rows say "players split elsewhere" of a man at the stand or just leaving it.
Three walk backs are none, read on the record and left as built: Men v Apes 5:12 and OG v cope 23:06 go to a split or a duel, hdm v One 18:56 to a back door and a pit; the split's reading has each only later.

### 76. When a runner was back, and each player's fight by the step (round 12, job F1; R-1231, R-1233, R-519; `moments.py`)
**On each flag's record** (`flag_hands.lives`; `keep_walk_backs`): `walk_back`, from the second the flag left the capper's hand to the second he is back, and how it ended: back in a fight (a team mate in it; since section 84 also "back with his team", stored under the same words), next pickup, on a
split, on a defence, died, match over; or `stand_hold` for one who stayed to hold the stand (R-1233), never both. The flag's own times do not move. "Next pickup" is usually a man going straight home for the next flag.
82 games: 972 walks, 43 holds, 3 captures with neither (not traced). Batch read 32's 144 s under no play: 85 are walks; the 59 left fall before anybody sets off, or after a lost flag, which has no walk back.
**On the match** (`fight_by_step`): which fight each player is counted in, every 2 s, as stretches [t0, t1, fight], "split" added where he is given to the split's side of one fight (R-519). Fights are the followed ones by number; he counts by
`engaged_in` and `visits`, asked of each fight apart. Who left a fight is the end of his stretch while both teams' stretches in it go on; his deaths are in `series`. 185 KB over the 82 games.
`_after_caps` still works its own out: reading this instead would move 14 of 830 walks. Read by nothing (R-496). Development check 49954349732: no play changed. Read on positions: ten walks (9 right, 1 either way), ten leavers (10 right).
Example: hook v hold 0:38 (https://tolkano.com/match/1793562839928070), hold's Air Ele walks back 0:44 to 0:56.

### 77. Spirits are no NPCs, the stored late double, a told run's door (round 12, job F2; R-1236, R-460, R-504, R-1078)
**Spirits.** The record gives a spirit a kind, and the readers asked only whether an agent has one. One test now, `integrity.hall_npc`: the five kinds of `HALL_NPCS` by name are NPCs; a spirit, a player and an agent with no kind are not;
any other kind is an error (none in the 1,006 stored replays). Asked by `Moments.npc_hits` (R-381's lone splitter, stand-offs, ground gained elsewhere), `execution` (damage on their NPCs, healing on ours, the split's targets, NPCs on a split's
players), `jobs._dmg_on` (NPCs on a player at a base res), `episodes`, `phases`. hold v Dz 18:51 (https://tolkano.com/match/1791663966877101): Dz's Hammer and Dervish hit the Ritualist's Bloodsong, no NPC. On the 82: 22 base res plays' NPC count and
damage fall, all read right; no call changes; no input of the price reads it. The usual of the two NPC measures, in files built before, holds the spirits until rebuilt.
Known: the stand-off test asks only for quiet between its two groups, so hold v hook 8:32 (https://tolkano.com/match/1793562839928070) is now a wrong stand-off record (hook's two are fighting hold's main group); no play is told from it.
**Late double.** `decisions.r1078` asks the plays' own reading, so a flag handed on to the capper of the one before is his half run, a single: 8 of 638 stored runs, Men v Crew 11:32's among them. Not touched: the decision record's own "double run" entry (`by_form`) still stands for some.
**Door.** A told run's door on a moment is `ways.run_door`, as in the story, no longer the first door he is near: 272 moment records, fifteen read at random, all right; no play moves.

### 78. A flag run while the other team is held in, and a base res near where he fell (round 12, jobs R1 and L4; R-621, R-521, R-520; `jobs.py`)
**The run.** A team held in its base has no flag decision (R-621), and skipping it lost the other team's run as well. The run is now told once, from the side that runs: `play` flag, `side` "run" ("Men single run (AoB Derv); Apes is held in its own base
or pit", Men v Apes 5:45, https://tolkano.com/match/1793999153370610, his row of 6:17), not where another play tells it and never the first flag from the gates. It has no `state`, `clock` or `after`, so by the code no reader of the flag answers takes it in. Its job, "Get the flag in", is a
draft. 14 new plays on the 82, the named runner the carrier in each. "Held in" is true at the second it is told, not all the run. Men v HC 15:58 (https://tolkano.com/match/1793648539626586) is the second leg of one carry: the flag lay 7 s, which the run record holds as two runs.
Captured flags told by no play that ends at their cap: 28 of 884, now 19: 12 overlap another told run of the same team; 3 are the held-in team's own run (Book v hook 6:54, hold v OG 4:42, 옷옷옷옷 v cope 5:51). Not yet looked at in a match report.
**Resed where he fell.** `fell_rose` refuses a player whose last return was the base res (`base_res_up`), however near it stands him up; the exception for RJT v RACK 12:28 is gone. Two of the ten players it named were wrong: RJT v RACK 12:12
(https://tolkano.com/match/1793779842649488), Men v hold 20:06 (https://tolkano.com/match/1793564937212998). Tried and taken off: also reading his rising only once he has lain dead, which finds one more real res (옷옷옷옷 v RACK 14:47) but then tells him leaving a split he was never on (15:20).
Combined check of 77 and 78, 49974879282: 7,132 plays to 7,147, 26 changed, none gone, no marked row moved.

### 79. A flag run by a team held in its own base, and one begun as a hold ends (round 12, job R2; R-621, R-521, R-520; `jobs.py`, `_left_base`): on main 17 December 2026
Such a run was lost only when the other team's flag went out first (35 others are told as the run the other team answers).
- **The hold still on as the flag leaves the base:** told as a fact from the side that runs: `side` "run", `held_in`, who, by which door, capped or not, whose flag is out beside it. No job, `met` None, no `state`, `clock` or `after` (R-621). Four: Book v hook 6:54
  (https://tolkano.com/match/1793213287633406), 옷옷옷옷 v cope 5:51 (https://tolkano.com/match/1791749447499169), cope v hold 18:19 (https://tolkano.com/match/1792529820170126), Crew v Team 11:43, not capped (https://tolkano.com/match/1790199037088152).
- **The hold over before it leaves:** an ordinary flag play judged from the hold's end (`after_hold`), never part of the opening. One: hold v OG 4:44 (https://tolkano.com/match/1790539544338512). It carries no `state`, `clock` or `after` either, so the flag-answer readings do not count it.
- hold v OG 17:19, 6 s past the door, is under the engine's 10 s floor. `review.py` prints no verdict beside a play with no job.
- **Check 50121523839:** 7,147 plays the same, 5 new, none gone; flag 67/67, held-in 38/38. Runners read on the raw positions; not watched on Tolkano, not looked at in a match report.
- **Looked at, not built:** (1) in a double run `clock.our_end` can hold the other leg's cap, the play itself being right (xxx v ohno 6:20, xxx v NwAy 0:40, hdm v 옷옷옷옷 22:11, NwAy v Men d6ef0b00 8:33): the flag-answer readings take it in; (2) a flag put down and
  taken up again is two runs, the first alone told as the answer; (3) an uncapped run whose first pickup was not at the spawn ends at the flag's return, not its put-down (NwAy v Men 8:15). 2 and 3 can move marked flag plays (how many: not counted). Left (PLAN 9).
- **(2) is now stored, the second leg** (round 12's added list, job E; `secondleg.py`, `facts3["second_leg"]` on the first leg's play; on main 18 December): read by nothing, the
  plays as they were (R-496). On each flag play whose run or answer is a first leg (`jobs._flag_rows`' "put down" row, from `run_starts`' chain): put down and by whom, taken up and
  by whom, set off (R-706), seconds lying, carriers, capped (when, by whom) or returned or open, and the plays that tell the second leg. A run with no flag life holding both legs
  stops the run (R-460). His four hold: cope v hold, 6:47 to 7:13 (https://tolkano.com/match/1792529820170126); Dz v Team, 5:24 to 6:10 (https://tolkano.com/match/1788982635129939); hdm v HC, HC 6:00 to 6:44 and hdm
  5:31 to 6:35 (https://tolkano.com/match/1793741033246603); hdm v Men, 12:43 to 13:32 (https://tolkano.com/match/1792268622438647). On the 82: 97 plays, 100 second legs; 85 capped, 12 returned, 3 open; 91 told by another
  play, 9 by none (his four among them); middle lie 37 s. Read only where `run_starts` holds the take-up: NwAy v Men 7:48 has none. Check 50335154001: 97 flag plays changed, only in `facts3`.

### 80. A runner's true seconds away, every wipe, and the fight as a record (round 12, item 6, job F; R-1213, R-1237, R-1204, R-1111, R-1110, R-1241, R-496; `fightrecord.py`, `facts3["fight_record"]`): stored, read by no play
- **`away`:** each stretch a player is away running as the numbers count him (`Moments._running`): going back for the flag, at the spawn, carrying, walking back after the cap
  until he is back in a fight (section 76), with how it ended. 82 games: 1,658 stretches, middle 43 s, 36 over 3 minutes (the flag run's own window had 105).
- **`wipes`:** every stretch with nobody of a team alive: its first second, the second one is up again, the seconds of match left. All five that the engine's "after a wipe" play
  missed are there: cope v hold 13:49 and 23:17 (https://tolkano.com/match/1792529820170126), Men 21:06, hook 25:39, NwAy 13:31.
- **Check 50303009123** (with the price preparation, 50321576151): no play moved. The stretches were not read on the raw positions.
- **`kinds` and `fights`, the third form** (on main 18 December; written down before it ran, not tuned): the kind of game each second, the first that applies: the Lord push;
  a wipe; a told collapse or a told split of several out, each only while its players fight apart from the rest of their team by `fight_by_step` (section 76); else "the flag
  game" where a runner of `away` is in no fight, else "both keeping eight". A carrier inside the fight and a capper walking back into it are in it (R-1237, R-1241: NwAy v Men
  21:16, https://tolkano.com/match/1789804082744405). A stretch of one kind under JOIN_S (12 s, R-1111) takes the kind before it, but a wipe and the Lord push cut however short. A death is
  filed under the fight whose group holds him as he dies (section 84); one in a wipe goes to the fight before it. One fight is one stretch of one kind, its main part over R-1110's largest linked group holding both teams; one split fight a split of several.
  Each: start, end, players, deaths, and the marks a report could cut at (runs, solo splits, falling back, base res), never cuts (R-1213).
- **His tests hold** (R-1204, R-1237): cope v hold, one fight 0:13 to 5:20 (https://tolkano.com/match/1792529820170126); 옷옷옷옷 v cope 0:00 to 4:55 (https://tolkano.com/match/1792002004584965); NwAy v Men 15:59 to
  22:33, cut at Men's Ritualist's run; Crew v cope from 4:04, as he said (https://tolkano.com/match/1792005815733364). His four short fights hold: Men v RACK 2:42, BcS v hook 13:28, hold v RACK's
  collapse 20:46, ohno v Book 13:50 (his 13:52, on the 2 s step; https://tolkano.com/match/1789331959569411).
- **Check 50329635270:** 7,152 plays the same. 1,179 main fights, 13 in the middle game (1 to 40), middle 44 s, longest 13:12 (25% of its game); both keeping eight 416, the
  flag game 377, a split of several 301, a collapse 85; 317 split fights; no death in no fight (5 before). 51 fights under 12 s, 392 under 30 s.
- **Known:** of 30 short fights read on the positions, 6 are cuts he would not make (1 in 5: at the line). Four are told splits or collapses whose players are apart both
  before and after, so the seam still cuts (rule 1 tests "apart", not a change of who is apart): Men v hook 1:23 (https://tolkano.com/match/1794001032415895), RJT v RACK 4:06 and 11:42
  (https://tolkano.com/match/1793779842649488), hold v BcS 15:52 (https://tolkano.com/match/1792529290970243). Two are run starts inside a fight that goes on: hdm v One 19:40 (https://tolkano.com/match/1792187926837987), hdm v Men 12:01
  (https://tolkano.com/match/1792268622438647). The Lord push's spans are not handed in yet (`lord=()`, `LORD_SEAM`): no second is "the Lord push" though `jobs.lord_push` is built (section 25).
  Where a report cuts is the report's setting, tested when the report opens (PLAN 8 item 6).

### 81. The opening's errands: Druid's vine seed and Meditation's top obelisk (round 12's added list, jobs E and E2; R-878, R-928, R-930, R-931, R-937, R-970, R-971, R-992, R-465, R-460, R-496; `errands.py`, `facts3["opening_errands"]`): stored, read by no play
On main 18 December. One entry a team's errand: `errand`, `team`, `who` (the doer, then team mates within `common.CAST_R`), `went`, `done`, `at` (to the tenth), `by`, `stopped`
({t, how, by}), `opening`, and the errand's own fields. Halls are rows of `ERRANDS`; Warrior's Isle and Burning Isle join as one line each after the Train batch (PLAN 8 item 14).
No input of the win model reads it (R-971: for the fit to try).
- **The vine seed, read from the vine's crossings** (job E2; his word, 18 Dec: "Can't we see this from the data of when people are able to cross the vine bridge?"). Each base's
  vine is a straight bridge about 1,450 long from its circle (the hall's outer "Vine seed" label; one more than 300 from the measured circle fails loudly). Its ground is 9
  cells of 100 on the north vine and 6 on the south, stood on only after that circle's cap (measured on 159 games, stored as constants; no label drawn). A crossing: a living
  player within 250 of the circle and then of the far end within 8 s, no death between (the long way round takes 54 s or more), stored with its direction. The vine is up from
  the first second a living player stands on its ground. A seed at a circle is capped there, at its last circle record, when the vine is up after it and no other object came
  between; a vine never up is "not told", never "kept home" or "capped". The chain starts from the first object at each seed's place in the pregame; a record at a circle
  that no chain holds is a seed put down there, whose by its carrier. Answers: own circle, their circle by 1:30, capped later, kept home, not told.
- **On 159 Druid's Isle games since 6 September:** 321 seeds: kept home 184, own circle 56, their circle 38, capped later 41, not told 2. All 104 of job E's caps hold; of the
  20 "seen again" 18 are capped and 2 not told; the 13 caps the chain lost are read. Steals: One v push 14:30 (https://tolkano.com/match/1789838462406044), Book v hook 4:48 (https://tolkano.com/match/1789072250586381).
  Example: mddl v Team, Team's Ritualist puts Team's seed on mddl's circle 0:32.2, the vine up 0:48 (https://tolkano.com/match/1796932262172341).
- **The top obelisk:** a cap is the team's flag back at its spawn with no capture of the stand while a living player of that team stands within 400 of the obelisk; the capper
  the life's last carrier where he is there. Each cap: told second, put down and lag, with whom, held to, Fireballs on the other team while held. Every other carry that reached
  it is stopped, with how ("put down, not capped" for R-931's drops: Fun v hook 0:58, 2:30, 3:45, https://tolkano.com/match/1793913859007424). 153 games: 118 caps in 79 games, 66 in the first minute.
  Times are kept to the tenth and rounded where told (R-970: chic v True 0:28.9 is 0:29, his 0:30); his seconds sit 1 to 5 s later and nothing in the record is there, so no
  lag is added (R-465). Two more timed by him are right as told (R-1250: True v push 4:13.5, Book v True 0:39.7); two in One v Men wait (HANDOFF).
- **Known:** three caps' seed is "not settled" (Dz v TFS 21:00, Book v Apes 15:01, TFS v One 5:52: the carrier never near a seed's last record); Team v Book 20:35 is not told
  (https://tolkano.com/match/1790199742002124); the south seed's place lies 566 from its label. Tried and taken out, with its case: "no player within 300" took caps from 99 to 80 (Book v Men
  0:23.8 and 0:36.8). Mended: the hall cleared at the Lord's death is no seed seen again (Fun v Free 5:42.8). Checks 50335154001 and 50349393101: no play moved.

### 82. Five readings that let held results be stored: H57, T6b, H21-cost, the H6 cut, H34 (round 12's added list, PLAN 8 item 15, job H; R-1183, R-546, R-1162, R-496; `heldfacts.py`): stored, read by no play
On main 18 December. Each is the measurement its held result was filed on, so the stored fact is the filed pool's spot; no verdict, nothing on a play. `heldfacts.on_decisions`
(in `decisions.record`) writes `held_reading` on every flag run and double run decision; `heldfacts.numbers_plays` (in `facts3.add`, `held_numbers`) writes on every numbers play of
the team up, not after a wipe, matched by team and first second (a play's id can move). `tested.add` now hands the moment records on (`_decision_inputs["recs"]`) for H34.
- **H57, "held in base" on a run:** at the runner's leaving his base, was his team held in it (`jobs.pinned`); the stretch, seconds into it, the base res, whether and when the
  holders pulled out; the runner dead, the flag in. Book v hook 7:15 (https://tolkano.com/match/1793213287633406): held 51 s into hook's hold from 6:24; Book cap 7:41.
- **T6b, a run sent after a kill that put the team up:** the kill (second, who, last hit, alive each side, their res) where the team then has more alive, their res is 30 s or
  more off and our flag is at the spawn; one event counted once in 60 s; bands within 20 s, 20 to 60 s, after none; measured from the set-off (R-546). Men v HC 6:31
  (https://tolkano.com/match/1793648539626586): HC's Mes/A sent 0.3 s after Men's Monk 4 dies, 8 v 7, Men's res 89 s off.
- **H21-cost, the runner's usual run time:** his middle run time in this match (else his team's), the boost their stand hold builds to, the last second a run fits, the leave in
  H21's bands, and whether the run is in H21's spot. Within the match only (nothing across matches, so R-901 is untouched). Men v Apes 5:14 (https://tolkano.com/match/1793999153370610): Apes'
  Warrior leaves 16.3 s before the last fit, in H21's spot.
- **The H6 cut, their monks' energy on a numbers play:** at its first second, each living backline monk of theirs on the pool (his four bands, `energy.pool_side`), in the fight
  or not, the lower band, one at 28 or under, all at 28 or under; "not read" with its reason. cope v hold 7:52 (https://tolkano.com/match/1792529820170126): cope's 7 Monk at 9, 8 Monk 30.
- **H34, push in from the stand:** on a numbers play up from kills at the stand or the greater stand area, the record's own call (pushes in, holds the stand, pushes up; read
  20 s in, `tested.push_in`), the res band and what came before the res; the old "better" call is not carried. Men v HC 18:56: pushes in, HC's res over 60 s off.
- Mended after the first trace, to the filed definitions: T6b read from the set-off, not the leave from the base; H21's boost the one the current hold builds to. Check
  50335448471: 7,152 plays the same. Not counted over the 82; H6's filed pool may have read only the monks in the fight (both are stored).

### 83. The numbers by the fight (round 12, jobs N, B1 to B4; R-1234, R-1216, R-1111, R-350, R-488, R-519, R-483, R-1241; `Moments._numbers_by_fight`, `_numbers_in`, `common.NUMBERS_BY_FIGHT`): on main 19 December 2026 (a3d3b0dc)
**Why.** The numbers were read in the fight holding half the main team and its second fight, so where the main team's name moved a numbers play opened 10 to 20 s late (job N's trace). R-1234: "just count the number of players in each fight".
**As built.** `common.NUMBERS_BY_FIGHT` (on; `GVG_NUMBERS_BY_FIGHT=0` reads as before, byte for byte; needs the fights switch). `_numbers` runs today's reading first, unchanged, for R-519's answers alone (`_side`, `_side_log`, `_stayed`, `_level`), which the split's reading
asks through `fight_side`, so no split play moves by it. Once `_split_candidates` has found every candidate (`_cands_done`), `_numbers_by_fight` gives the stretches: every numbered fight of `_followed` (the fights `fight_by_step` stores, section 76) that holds both teams for
NUMBERS_MIN_S is read whole by `_numbers_in` over its own seconds and 2 x JOIN_S either side, with R-350, R-579, R-583, R-488, R-1228 and R-1230 as before. `main_team` is not asked. The kept states are put back after each fight.
- *A split's reading* (half or more of the fight's players counted by the split's reading, `_cands`, on a split or defending it) is the split's: left out of the told rows (`F`), kept in `arrive` for when a player arrived and left (R-350; job B3: without it the players standing there
  counted only 12 s after the cut, BcS v hook 20:24, hook's six never counted).
- *R-519 inside a fight:* today's answers (`sides=_side`), not asked again in each fight (B4, commit 1). Asked again, the question goes to fewer players and the same player gets a second answer for the same seconds; every count told from it was false on the positions (batch read 40:
  BcS v hold 16:04, Team v BcS 17:48, NwAy v hook 8:20, hold v RACK 9:42). One answer a player a second (R-519, R-488).
- *`stood`* (B4, commit 2): the split's readings straight before a stretch's start where the players counted by their stay (`counted0`, before R-519) already make its first count; `_counts_told` adds them to that count's readings for R-488's 12 s only, never to its `from`,
  `readings`, `clear` or the row's start. So a count that stood through a split's readings is told from the row's start (Men v Apes 2:06, 5 v 3).
- Each stretch carries `fight_no`. Two that overlap by more than one reading: the one whose fight holds more players over the overlap is first, the other `second` (a tie: the lower fight number first), so `jobs.numbers_plays`, `facts3` and `lordfacts` read what they read before.
**Tests.** Men v Apes 0:54 (Tolkano 0:43, https://tolkano.com/match/1793999153370610): one row 1:00 to 1:52, Apes up 4 v 3, 4 v 2 from 1:12, nothing opens at 1:14. Men v Apes 2:10 (Tolkano 1:59; w1p1-149f-12): 5 v 3 from 2:06. 옷옷옷옷 v RACK 14:08 (Tolkano 13:55,
https://tolkano.com/match/1792262302849712; f1-a8ba-31): RACK up 6 v 5 from 14:02. OG v cope 26:00 (Tolkano 25:48, https://tolkano.com/match/1792268603691382): cope up from 26:00, marked `second`. hold v RACK 9:38 (Tolkano 9:27, https://tolkano.com/match/1793560979593057;
f1-d492-26, Classic): hold down 6 v 8 at RACK's back door from 9:42. His words of 18 December: two or three on a lone split player or flagger is a numbers fight (Men v HC 12:52, https://tolkano.com/match/1793648539626586, new).
**Check 50428854551** (the landing): 0 errors, the gate passes; 7,185 plays to 7,244; 144 numbers plays changed, 98 gone, 152 new; no other play changes what it says (`compare.py --skip moment,told_by,shared`: those keys are play and moment ids renumbered). Right-marked rows moved:
w1p2-8bf4-10, p5-9, p5-10, p5-18, p5-21 (foreseen); w1p2-8bf4-26 holds again; f1-572c-62 (Men v hold 19:36, an auto window) re-dated to 19:44 (e81f0486). Batch read 40 read B3 to B4's 20 moved stretches on the positions: 13 right, none wrong, 1 half right, 6 the same row 2 to 8 s apart.
**By design:** a fight that is a split's defence throughout is told once, as the split (R-483): Men v hold 10:48, 옷옷옷옷 v Team 4:10 and 18:00, Men v HC 13:24 among the rows gone. BcS v hook 20:22, xxx v Men 1:10 and 5:06, Team v BcS 18:02 and ohno v One 19:52 are the split's own fight;
the part after its readings is under 12 s.
**Tried, not built:** B3 alone (R-519 asked again in each fight) fails f1-d492-26; the plain count (nobody given to a split inside a fight) moves 30 or more stretches elsewhere (batch read 40).
**Splits that read too long, counted 19 December (jobs C3, C4):** 131 of 632 told splits go on after their players are back in their team's fight, 8 s in the middle, 62 at most. It hid six numbers plays and told six level fights as an advantage, of 754 rows.
**Mended in the numbers only, section 85** (R-1249): a split's players and defenders count here once the split is merged with its team; the split is still told as long. QenK v Fun 9:40 (Tolkano 9:29, https://tolkano.com/match/1788641905999035), which began it, is another thing: the seven stand together about 8 s before Fun's base res, too short to tell (R-1240; batch read 41).
Words, for the Sentences lane (closed): a side fight still says "in the main fight" (OG v cope 26:00; a lone player's row, Men v HC 12:52, RACK v RJT 11:08).

### 84. Leaving a fight by walking away (round 12, jobs F2 to F5; R-464, R-350, R-488, R-1110, R-1230, R-1231, R-465; `Moments._followed`, `_after_caps`, `fightrecord.record`, `common.FIGHT_LEAVES`): on main 19 December 2026 (ce0cfe61)
**Why.** A player was held in his fight by reach alone, so one who had turned and walked off counted for seconds more: ohno v Book 13:34 (Tolkano 13:23, https://tolkano.com/match/1789331959569411), his p5-21, "4 v 2", was told by no row.
R-464: joining and leaving are read from movement, not from reach alone.
**As built.** `common.FIGHT_LEAVES` (on; `GVG_FIGHT_LEAVES=0` reads as before, byte for byte). No new figure (R-465). Three parts:
- *The leave* (`out_of`, `walks_away`, `gives_ground`, inside `_followed`). He gives ground when he is walking (a step of about half a run or more, section 73's test), every enemy player of his fight is farther from him than a step (2 s)
  before, and no act passes between him and any of them within FIGHT_HOLD_S (a man chased and hit is still fought). He walks away when he gives ground, at least one living team mate in the fight does not, and he is farther from every one who stays.
  That is asked before any reach. A team that gives ground together has left nobody and is still fought (hold v RACK 9:46). A man who stands is held by reach as before (a monk behind his line). He has left after JOIN_S out, as before; where he
  leaves for another fight sooner, the leave is dated back to the second he walked away (`walked_away`), and a fight his going leaves with one team has ended from then.
- *The walk home ends* (`_after_caps`, `with_team`): section 73's walk back ends too when the capper comes within casting range of a team mate himself and stays JOIN_S (R-350's test, by `visits`, one gap of FIGHT_HOLD_S allowed), dated from his arrival,
  in a fight or not. The stay must begin after the flag has left his hand. A chain through an enemy, or one reading passing a team mate, is not being back. Needed because the leave is now true: at Apes v cope 13:22 cope's Necromancer passes 8 s through
  his team's attack on Apes's pit, never joins it by R-350, and his walk ran on to 14:30.
- *A death's fight* (`fightrecord.record`, read by no play): a death is filed under the fight whose group holds him as he dies; a split he was named on is asked only when no fight's group holds him (RACK v hdm 5:20, Tolkano 5:09,
  https://tolkano.com/match/1792265112232799: RACK's 8 Monk). 222 of 1,511 deaths changed fight in job F4's count.
**Tests.** p5-13, Apes v cope 13:22 (Tolkano 13:10, https://tolkano.com/match/1792700243996287): Apes up 4 v 3 in cope's pit from 13:32. Classic f1-d492-26, hold v RACK 9:42 (Tolkano 9:31, https://tolkano.com/match/1793560979593057): 6 v 8, 9:42 to 9:56.
hold v hook 0:18 (Tolkano 0:06, https://tolkano.com/match/1793916763025752): 4 v 7 from 0:30. f1-5317-5, 옷옷옷옷 v hdm 4:00 (https://tolkano.com/match/1790981553240418): 7 v 8. R-1231's own two keep their walks: hook v hold, hold's Air Ele 0:44 to 0:56; NwAy v Men, Men's Ritualist
22:37 to 22:54. Men v hold 8:06 (Tolkano 7:54, https://tolkano.com/match/1793564937212998): Men's Ritualist leaves two team mates at the stand and is back at 8:38, not at the cap. hdm v hook 4:26 (Tolkano 4:15, https://tolkano.com/match/1791318826736662) is told new, 2 v 3.
**Not mended for the key:** p5-21. "4 v 2 from 13:38" is now told, his count, but at "the field on ohno's side" where his row wants the greater stand area, and "from kills" where the first death is at 13:40.
**Check 50440866114** (this alone, against main 291cac1d): 0 errors, no Classic row newly fails; 449 plays in 66 games told differently (408 numbers, 41 split): 241 changed in place, 70 only their start moved by 12 s or less, 25 gone, 43 new.
Fifteen read on the positions: 13 right, 2 wrong. Two marked rows are now cut in two, both right: Men v hold 13:08 (f1-572c-44) and hold v RACK 16:18 (f1-d492-41).
**Check 50445351644** (the landing, with section 39's halves): 0 errors, the gate passes with the three owed; 7,244 plays to 7,279. Off Isle of Solitude, where only this section acts, 6,485 to 6,490. One marked row changes: p11-1, RJT v RACK 2:16
(Tolkano 2:04, https://tolkano.com/match/1793779842649488): "turned into going for NPCs" at 3:23 now passes, "no split before it turns" no longer does (RACK's Ranger is told a split from 2:54; he fights at RJT's front door to about 3:18). Both are open checks.
**Known misses (PLAN 9).** BcS v hook 6:30 (Tolkano 6:19, https://tolkano.com/match/1791495963268476; p5-14, partly right) is gone: 2 v 3 from 6:30 to 6:48, 6 casts or attacks where FOUGHT asks more than 6.3; main told it before only because a third man, in that fight for
one reading, brought his attacks from elsewhere. Apes v cope 4:52 (Tolkano 4:40, https://tolkano.com/match/1792700243996287): cope's 7 Monk is named a fourth defender, but he leaves the front door at 4:50. Book v Apes 16:48 (Tolkano 16:37,
https://tolkano.com/match/1789592781369528): Apes's resed Dervish is not counted for his 10 to 12 s among them. A capper who sets off with team mates to a split stays a runner until the split's reading has him (BcS v hook 15:05, Tolkano 14:54, https://tolkano.com/match/1789076134458009): no word moves by it.
**Tried and replaced.** Walking away from the enemies alone (F3): a team backing off together read as leaving, f1-d492-26 lost, 622 plays moved. Back at the first reading he stands in a fight with a team mate (F5, first form): hold v BcS 2:52 and
OG v cope 11:40 wrong. The stay begun before the cap allowed (second form): Men v hold 8:00 wrong.
**Dropped as a test row** (the co-ordinator's decision): NwAy v Men 8:18 (Tolkano 8:07, https://tolkano.com/match/1790011069779555), gone: Men are up 5 v 3 for about 4 s before their 7 Monk walks off.

### 85. A split back with its team, in the numbers only (round 12, jobs C5 and A2; R-1094, R-519, R-439, R-350, R-465, R-1246, R-1249; `Moments._split_merged`, `common.SPLIT_MERGED`): on main 19 December 2026 (a39f9736)
**Why.** R-519 keeps a split player and his defender out of the main fight by whom they trade with, and they trade with each other. So a split that had run into its team's fight stayed a fight of its own inside it: hdm v HC 18:50 (Tolkano 18:37,
https://tolkano.com/match/1793741033246603) was told HC up 5 v 4 and is level on the map. Six numbers plays were hidden so and six level fights told as an advantage (section 83's count).
**As built.** `common.SPLIT_MERGED` (on; `GVG_SPLIT_MERGED=0` reads as before). No new figure (R-465). `_split_merged` gives, every 2 s, the players who are back (`_back`); `_numbers_by_fight` counts them in their fight, and `jobs.numbers_plays` does not take them as on the split.
- *The group:* the players the split's reading counts on it at that second, less those R-519 gives to the main fight, who are in one followed fight.
- *The rest of the team:* its other living players, but not one who has dropped off the split and not yet left it: he counts on neither side of the test. He has left once he has stood more than FIGHT_LINK (1,600) from every player still on
  it for JOIN_S (12 s) running (R-350), or has died; from then he is of the rest (R-439).
- *Merged (R-1094):* a monk (`_healers`: backline monk, healing or protection Ritualist) of either within casting range of a player of the other, both in the same followed fight, held JOIN_S, breaks under JOIN_S not counted, dated from its start, until the test has failed for JOIN_S.
- *They must have parted first:* a player in range of the rest at his first reading on the split is left as he was until out of range for JOIN_S.
- *Its defenders* in that same followed fight count there too, where no player of that split's team is still out on it in that fight.
- **What does not move:** the split's record, its end, its plays and their verdicts. So a split may still be told for seconds after its players count in the team's fight.
- *Stored:* `split_merged` (who, as split player or defender, from the merge's start, over which seconds), read by nothing (R-496). *The self-check* (`jobs.selfcheck`) leaves those seconds out, and now also asks every told numbers row against every other: no player in two at one second.
**Tests.** Must hold, and do: BcS v hook 13:28 (Tolkano 13:17, https://tolkano.com/match/1791495963268476), hook 5 v 4; hold v RACK 9:42 (Tolkano 9:31, https://tolkano.com/match/1793560979593057; f1-d492-26, Classic), 6 v 8, and 2:18; Team v BcS 8:42;
RACK v chic 18:42 (Tolkano 18:31, https://tolkano.com/match/1794025541817445), 8 v 7; Men v Apes 2:06; Men v hold 10:48 to 11:00 still a split. Put right: hdm v HC 18:50 and hdm v Men 24:30 (Tolkano 24:16, https://tolkano.com/match/1793781305544564) gone, both level;
RACK v chic 8 v 6 from 10:58 and 7 v 6 from 18:28; Men v HC 8 v 7 from 7:36 (Tolkano 7:29, https://tolkano.com/match/1793648539626586); Apes v BcS 4 v 3 from 10:18 (Tolkano 10:07, https://tolkano.com/match/1791318307634595); NwAy v Men 3 v 2 at 22:14 (Tolkano 22:03,
https://tolkano.com/match/1790011069779555); hold v OG 3 v 1 at 7:02 (Tolkano 6:51, https://tolkano.com/match/1790539544338512).
**Check 50506599716** (7c222ac3 against main eadba728): 0 errors, the gate passes with the three owed; 7,279 plays to 7,293. Told numbers rows 722 to 728: 31 entries in 23 games (9 new, 21 changed, 1 gone). No other play changes but for play and moment ids and the stored facts that read numbers rows.
Switch off was shown equal to main in two games only, not over the 82.
**On positions:** three of the 31 read at the build, the rest resting on job C5's reading of the same entries; Claude's readings, not his marks. One false, one doubtful, both told to him before his yes (R-1249):
- *hdm v HC 18:34* (Tolkano 18:21): HC 2 v 1 to 18:48. HC's Prot and Ranger on hdm's Mes/A are followed as a fight of their own for 14 s before they join the 7 v 7: a corner of the fight. No rule made for it (R-465).
- *push v True 9:14* (Tolkano 9:03, https://tolkano.com/match/1791877090887527): push 5 v 3 to 9:20, after True's 8 Monk dies at 9:12. The teams stand 1,200 to 2,200 apart and most of push's five stop acting by 9:20.
**What it costs: not told, though job C5 read them as true.** Men v Apes 8:04 (Tolkano 7:53, https://tolkano.com/match/1793999153370610), Apes 5 v 4 to 8:18, and NwAy v Men 5:52 (Tolkano 5:40, https://tolkano.com/match/1788820552239359), Men 7 v 5 to 6:06. Two later counts of told rows are not told either:
hdm v Men 11:10, 8 v 7, and BcS v hook 5:44, 8 v 7. Five rows start 2 s late, and Book v Crew 13:40 (https://tolkano.com/match/1791497697865084) keeps 4 to 6 s at its end that are false. The likely cause, not traced for each: the first monk met was one of the split's own who had not yet left it.
**Tried and replaced.** *Any team mate, the split's own included* (job C5, check 50499245448): a split counted as back for meeting its own monk, dropped off it a second before (hold v Dz 18:52; five of 41 entries). *One who dropped off counted with the group* (37b96c31):
BcS v hook 13:28 read BcS 8 v 6, because hook's Hammer, back with the team, carried hook's Ritualist, 1,600 to 2,800 off, with him.
**Ending the split itself by R-1094: counted, not built** (job C5's second arm). It loses four Classic rows (f1-45cf-11, f1-3d0f-7, f1-3d0f-13, f1-c19f-10) and moves 103 of 421 split ends, 6 s earlier in the middle; of twenty read, nine had met only the split's own player, and most of the rest one
team mate, not the team. By the same count 23 of the 119 splits told as ending on a collapse end on one that is none, the split being merged for half the collapse or more. The count still had its own-player fault, so 23 may be too high (PLAN 9).

### 86. Push or split, not clear (round 12, jobs C6 and A4; R-1248, R-1249, R-1251, R-1219, R-1217, R-1221, R-1227, R-535, R-465; `jobs.front_stays`, `jobs.unclear_span`, `jobs.not_clear`, `common.UNCLEAR_MARK`): on main 19 December 2026 (107696fa; the key 750350d6)
**Why.** A push on the flagger told as a split has both teams judged on the wrong goal, and that is what has to be right (R-1219). Telling it as a push failed whole (R-1246) and twice in its narrow part (R-1247). So where the engine cannot say which it is, it says so and judges nobody.
**The test.** `common.UNCLEAR_MARK` (on; `GVG_UNCLEAR_MARK=0` reads as before). No new figure (R-465). Asked of every told stretch of a split by the front door, of the players its row names; by the back door, or with no door told, never.
- *A stay* (`front_stays`): a player's time on the enemy's ground, off it SPLIT_GAP_S (20 s) at most, alive throughout. Every stay that overlaps the row is read from its own start to the row's end; nothing after the row is used.
- *On a live flagger:* he hits the flagger or stands within FIGHT_CLOSE (1,000) of him. The flagger is `Moments.flagger_seconds`' (carrying, going back, at the spawn). A defender's part-run (R-535) counts only where somebody of the attackers' front-door group was on or near him (PUSHFLAG_R) before he had that flag.
- *Gone for the NPCs:* he stands in the pit, hits a pit NPC from anywhere, or stands at the back door or its footmen. Front footmen and outer archers are not it (R-1217). A run at the pit held up before it (R-1227) is not read.
- *The mark* (`unclear_span`): somebody named has been on a live flagger, and nobody named had gone for the NPCs by then. Not clear from the row's start to the second before one goes, or to the row's end. From that second it is a split for good, whoever goes back to the flagger.
**What is told.** The stretch is read whole first, and its records kept as they were. Then:
- *All of it not clear:* every row of the stretch (attackers, defenders, joins, leaves, collapses, the part-run, both main teams) keeps its players and times under the play name "push or split, not clear" (`common.UNCLEAR`): no job, no test, no verdict. What it was told as is in `not_clear.told_as`.
- *Part of it:* told twice, not clear up to the turn, then a split by the split's own job table, its numbers, deaths, NPCs and flag lead counted from the turn. The kind of answer it met (a collapse, the whole team) is the whole stretch's.
- *A rest under JOIN_S* (12 s, the least a stretch of a split is told for) is not told apart, and the row is not clear to its end; but a rest in which the game ends is told. A short marked part before the turn keeps its own row.
**What each reader does with a marked play.** A reader that asks only who is away, or who defends, reads both names (`common.SPLIT_KINDS`); one that judges the split reads "split" alone and is silent.
| Reader | With a marked play |
|---|---|
| The pushes (`push_plays`, `_split_on_carrier`) | Unchanged: no push is told there; both teams' rows are still in the record under the mark |
| Flags, part-runs, numbers (with section 85's merge), the opening, the Lord push | Unchanged: they ask who is away, or whose hits they are |
| A split added from two groups (`two_group_plays`, `addedsplits.py`) | Takes the name where the whole of it is not clear; it had no verdict |
| Execution | Silent on escapes, snares at a collapse and the split's targets. A runner pushed is a context row named "push or split, not clear", nobody's fault. A play's own measures are kept, read against no goal |
| Split decisions every 30 s (`split_ticks`) | Whether a split is out: unchanged. Sending one is not recorded where the split sent begins not clear |
| The hold (`split_holds`), the tested answer (`tested`), the collapses in the decision and fight records, the job at the split (`facts.ratio_plays`) | Silent; a rest after the turn opens its own hold, and the tested answer is read on the split's first clear stretch |
| `split_defenders`, `split_left`, `two_groups`, `_split_end` | Unchanged |
| `cases.py`, `tools/report/export.py`, the site's Situations page | Not changed: they pass over the new name, so a report or a page says nothing of those seconds (HANDOFF, the closed lanes' lists) |
**Check 50520340643** (34b071ee against main 76867192): 0 errors; 7,293 plays to 7,326. 70 of the attackers' own rows in 23 games are marked (53 whole, 17 in part by the count before the build), 208 rows in all (106 the attackers', 102 the defenders'); 41 rows are judged again from the turn; split rows 3,371 to 3,196.
No numbers, base res, opening or push play changes. Else: 20 joins, leaves and collapses point to another row, 4 flag plays have a new id, 3 defenders' rows a new tested answer beside an unchanged verdict (Men v Apes 6:20, Men v HC 5:54, Men v RACK 3:42), 453 moments another list of plays. Two verdicts after the turn go from not met to met, none the other way.
The run shows red: seven Classic rows still asked for a split (HC v cope f1-3d0f-3, -5, -7, -8, -12, -13; cope v One g2-78c5-split-1). With the checks of R-1251 the gate passes with two owed, p8-11 and f1-c19f-22: p8-7 holds.
**The seventy read on positions** (the builder's reading, not his marks, and not blind): 46 are no splits (pushes on the flagger, team pushes, fights), 7 truly not clear, 17 real splits, of which 11 lose only the part before the turn. The count's own bar (R-1245 keeps its whole verdict) was missed on cope v One 0:44; he accepted it (R-1249).
**What it costs: six real splits lose their whole verdict,** all told to him before his yes (R-1251):
- Crew v Team 11:12 and 12:20 (Tolkano 11:01 and 12:09, https://tolkano.com/match/1790199037088152): Monk 1 is near the flagger for about 4 s.
- RJT v RACK 0:26 (Tolkano 0:14, https://tolkano.com/match/1793779842649488), RACK's Ranger: his November mark says split (w2-eea5-4, at 0:30), kept, and shown as a miss.
- cope v One 0:44 to 0:58 (Tolkano 0:32, https://tolkano.com/match/1792261424883760), One's Dervish; 0:06 to 0:30 is still a split.
- Men v RACK 3:08 (Tolkano 2:57, https://tolkano.com/match/1793648539626584) and hdm v Men 13:42 (Tolkano 13:29, https://tolkano.com/match/1792268622438647): the rest after the turn is under 12 s; the next row tells the split, from 3:42 and 14:04.
**p10-11, the short rest** (Men v RACK 3:08): RACK's Hammer is on the flagger from 3:21 and their Ranger at the back door at 3:37 (Tolkano 3:26). The row ends at 3:44, 8 s later, so it is not clear to its end, and the split is judged again from 3:42, five seconds after the turn. The mark's own check passes.
**His marks** (set 9): PLAN 9 has which are right, which are only no longer a split, and which stay wrong. **Must hold, and do:** Men v hold 17:01 (Tolkano 16:49, https://tolkano.com/match/1793564937212998), NwAy v Men 11:48 (Tolkano 11:37, https://tolkano.com/match/1789804082744405) and RJT v RACK 8:00 (Tolkano 7:48), as before;
HC v cope 0:20 (Tolkano 0:09, https://tolkano.com/match/1793739866203515) a split from 1:22 (he said about 1:15); NwAy v hook 0:16 (Tolkano 0:05, https://tolkano.com/match/1789839560627151) a split from 1:30 (he said about 1:27).
