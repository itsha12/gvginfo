# The test queue (Fable Analysis; replaced in place)

State: 13 December 2026, after R-1144 and R-1145. Hypothesis testing has started again beside the build, led by one Opus builder (the
hypotheses lead, R-1039), with Fable Analysis reading each batch before he sees it (R-1144). The queue comes first; then new hypotheses
from a second commentary of his and/or a new blind set for him to mark (R-1145, amending R-1038). The queue had not been touched since 7
December (`docs/fable/fa46-read-2.md`, section 1). Every test owed or next, with where it came from. A test leaves this page only when its
result is filed (the page named) or it gets a permanent answer agreed with Denning. Fable Analysis keeps the order; the co-ordinator starts
the builders. Results already filed are in `docs/fable/RESULTS.md` and `docs/opus/hypotheses-*.md` (set 2's, H49 to H61, in
`hypotheses-12.md`).

**The checklist every hypothesis test carries** (moved here from `docs/WORKFLOW.md`, "Hypotheses (R-1039)", on 13 December
2026, R-1146; the hypotheses lead's page, R-1144):
- Count first: can each part be read (name the reading), how many cases a side, in how many matches.
- Stop and ask on any word of his that the engine has no reading for ("damage", "8 monk", "answered the split").
- The direct result first (a kill, deaths, the flag in, the runner dying). Win chance second.
- The fair comparison is the other choice in the same spot, not the average run or the average fight.
- Hold the fight alike (the deaths model's fight state in thirds, players alive each side, the minute); say what
  the gap was before and after.
- Inside one match where the data allows: the same team making both choices.
- No-information run: the label shuffled inside the held cells.
- Windows counted from the same moment on both sides; one event counted once; cases with under 90 s of the match
  left kept apart.
- Definitions fixed before the data is looked at; no cut-off tried until one passes.
- Ten random cases a side with link and time, and every case where there are few. Read them.
- Four verdicts only: holds, leans, no difference, too few.
- Say plainly where selection limits it: teams chose what they did.

**Rules of the queue.**
- Every test measures all the direct results it can see in its window, not one: kills, own deaths, our flag in, their flag or boost stopped,
  their NPCs, our NPCs kept, death penalty on them (R-1045). No win points until the price is fitted (R-1055): direct results only.
- Every test says what happens at the match's end: a resign and the 28:00 end are set apart, never counted as kills.
- A test is a prediction with a direct result. No test here builds a report line (R-1046).
- Tests are scripts outside the repository reading the engine's output; they hold no build up. A mend to a stored result is an engine change
  and goes on a branch that joins with the round (R-898, R-1144). Only counted matches are read (`common.replay_ids()`, `common.counted`).
- Every test carries the whole checklist of `docs/WORKFLOW.md`, "Hypotheses (R-1039)": count first, a fair comparison, the fight held alike,
  the shuffled-label run, ten cases a side with link and time, four verdicts only, selection said plainly.
- "His" marks a call or an ask of his own. Source ids: W, J, B, S, P, F, K, L, X, M, I, O, D, Q are `knowledge/tactics.md`; "key" is the
  review key; "set 1", "set 2" are his marks on the situations; H, M, C followed by a number in the commentary rows are his commentary calls
  (`fa24-commentary-extract.md`, notes folder local_10bad5d9, Part B).

**The column "can the record of decisions find its moment".** A test gives a report something only where the engine can find the moment in
a match where the call was made (fa46-read-2, section 4). The record of decisions (`decisions.py`, ENGINE_NOTES 51) is a stored record that
no play reads yet (R-496). Its kinds: **flag run** (set-off to the runner back or dead; the run again after our cap with both clocks; the flag
held in hand at the stand as a field, with the carrier and his kind); **double run** (R-1078); **after our cap** (the wait, from the cap to
our set-off, the lead gone, a boost, a death, our next cap); **flag on the ground** (our flag lying after our cap, nobody going); **split** and
**answer to a split** (the answer in halves: nobody, a monk, a damage dealer, more); **flag in a fight** (carried in, handed off, dropped).
Every decision carries the kills ahead, the bodies at each main team and every death with its side, each fight's damage-to-monk terms and
kills, NPCs taken and lost, boosts and caps, each side's lower backline monk's energy band at start and end, and whether the team could run
(R-1014). Known gaps: a sit past the team's own boost has no window after it; a double run and its flag run share one window; their monk's
band is not read on about a quarter; splits and answers rest on round 4's split records and today's groups. Round 4's state moments
(ENGINE_NOTES 49) add, each second: a job taken or lost, a flag moment, a team free, "nothing" (capped and nobody sent; the job held with no
kill attempt; free with the flag at home and no pickup; outnumbered and neither attacking nor leaving), and players on our ground.
"Yes" names the kind; "partly" says what is missing; "no" says why. The record holds **no** kind for a res, a fall back or move home, the
opening, the Lord, a reset, or whom a kill attempt picks (kill attempts are in the execution record, `execution.py`, not this one).

## 1. Running now
| test | what it asks, in GvG terms | source | state |
|---|---|---|---|
| Restart, batch 1 (a): five held results run again | Do results filed before the fights and the main team were rebuilt (11 December) still hold on today's main? The runner inside 10 s of their cap; running again after our cap; help for a pushed runner; the res in the fight against the base res; a spike on a target at -16% death penalty. Counts before and after | fa46-read-2 section 4 ("Not known"); the lead's brief | running (Opus hypotheses lead) |
| Restart, batch 1 (b): the five stored faults | The engine's stored words for five results disagree with the filed result: the res and fakes (a real cast after fakes is interrupted 8 points more, not less); the res on the Aegis monk (no difference per cast, not holds); the runner after their cap ("within 15 s"; within 15 s and 15 to 45 s show the same, so no better call is stored; his inside 10 s on flag lead is the call); dying again on death penalty (holds only at -1 to -15%, +0.15, not "-15% or worse"; fa49-read-1 section 2); the ratio at a split (holds, not leans). Mended on branch `r9-hyp-mend`, joining with the round | fa46-read-2 section 2; R-1144 | mended on `r9-hyp-mend` 518bdeb0, and d3a0fab1 (H31 stores no better call, fa49-read-1 section 2); merges into `round-8` with no conflict; dev set against round 8's join: only the mended keys differ, 317 and 5 the same; joins with the round |
| Restart, batch 1 (c): set 2's result pages | H49 to H61 filed from the surviving notes | fa46-read-2 section 2 | done: `docs/opus/hypotheses-12.md` (13 December) |
| Restart, batch 1 (d): this queue | Brought up to date with three columns per open test | fa46-read-2 section 4 | done (this page) |
| Restart, batch 1 (e): first tests that pair with the record | Up to five from section 2a below: the wait after our cap against running; which player runs, with H10; a snare on our side stops their flags (H16); who answers a split and with how many; the res in the fight against the base res | fa46-read-2 section 4, step 2 | running |
| Restart, batch 2 | Fable Analysis 49 section 4: TB finished; TA cut again; the ratio on today's fights; H10; H16; H31's count | fa49-read-1 section 4 | TB, H10 and H16 done (`docs/opus/hypotheses-13.md`, 13 December); TA, the ratio and H31's count done in batch 3 (`docs/opus/hypotheses-14.md`) |
| Restart, batch 3 | The cases of H10 and H16 read (70); TA cut again on fa49's terms; the ratio (T2) on round 7's numbers plays; H31's could-run count | fa49-read-1 sections 2 and 4 | done 13 December (`docs/opus/hypotheses-14.md`): TA holds on flags at two minutes and on fewer own deaths, H29's kills show with the fight held (-0.24); the ratio met +0.21 to +0.25 kills in the minute (holds), with +0.25 own deaths; H31's cost unchanged on the 86% that could run; three pushes in H16 (b) had no flag (a check for Reading); waiting for Fable's read |
| Restart, batch 4 | The back-up flag at the stand (his shape, R-1149); down a player, damage kept in or pulled out; TB without opening splits; H16 (b) on the run's time with row 15; T3, T4, T12; row 6 | fa51-read-1 section 3 | done 13 December (`docs/opus/hypotheses-15.md`): his shape sits at 1.3 to 1.7 on the tally, held against dropped no difference; damage pulled out no difference (+0.72 own deaths on half); TB nobody +0.52 pit NPCs holds, the rest leans; a landed snare slows their cap (fewer caps in 30 s, holds) but stops no flag; T3 holds as a trade (fewer kills, flag in faster); T4 no difference; T12 leans (a just-back runner is 15 to 20 s slower, from base); row 6 too few (arrival not read reliably); H10 not reached; three checks for Reading; waiting for Fable's read |
| Restart, batch 5 | His turn in the shape (stay, eight against seven); T3 narrowed to his call; T12's other half; H10 once more | fa53-read-1 section 3 | done 13 December (`docs/opus/hypotheses-16.md`): the count (our main team larger than theirs in 43 to 47% of the shapes, a full 8 against 7 in 15 to 20%, their runner mostly with their main team); the carrier in the main fight against away, no difference on kills, leans on flag lead; the shape against the seconds before, leans (not a fair comparison); T3 narrowed holds as measured but a real fight in 2 of 10 cases; T12 his gain not seen, a third of the 17 s is the hand-on; H10 too few (B 45); four checks for Reading; waiting for Fable's read |
| Restart, batch 6 | His turn counted by the second while their runner is out; T3 by a cut by place | fa54-read-1 section 3 | done 13 December (`docs/opus/hypotheses-17.md`): with their carrier out of their attack, ours larger in about 40% of their run in the flag game proper, a stretch of 11 s at the middle that almost never ends in a kill; kills leans at most (holds in cells only); their cap within 120 s 26 to 50 points less three ways in the flag game proper, but their "pickup" is a touch in 6 of 10 cases with our back-up at the stand; T3 by place holds as a trade (972 weapon carries) but mostly finds planned hand-ons (his call not isolated); two checks for Reading; waiting for Fable's read |
| The stay (R-1151, R-1162) | His stay: after our cap over, all eight kept at the stand for kill time against a player sent home for the next flag; the ledger of every stay; the cap over held back (H26) | the Fable talk session's reads of 13 December (the count, the second count, the trade) | done 13 December (`docs/opus/hypotheses-18.md`; RESULTS "The stay"): the price holds (flag lead -19 s, our caps -0.37 in 120 s; their boost never); the kills lean (+0.85 across games, not with the fight state or inside one match; the choice is made on the fight, his answer of 13 December); not a trade. **Off the queue** until the fetched games are trained or a commentary of his calls one; the stay as a stored play is being built in round 9 (R9-7) |
| Hypothesis lane 3 | q10 (a double run against a single), q9 (who runs on heavy death penalty), q27 (deaths around the base res), H6's two cuts (their monks pressed) | Fable Analysis 60's batch read 1, section 2 | done 13 December (`docs/opus/hypotheses-19.md`; RESULTS "Lane 3", Fable Analysis 60's batch read 2): q10 a trade (next cap 42 s sooner, flag lead +25 s at 60 s; about a tenth of a kill fewer in the minute after our cap; the seconds before our cap not measured); the late double's flag gain holds, no cost seen; q9 no difference (teams do not change who runs: 60% against 59%); q27-count holds as a count (more deaths in the 15 s before a base res, where somebody was already down); H6's cut holds (one of their monks at 28 or under against none, +0.38 kills), all of them low too few. Owed cuts in rows 10, 25, 27 and 31; four checks for the Reading lane's round 10 list (batch read 2, section 3) |

**Done since 5 December** (one line each; results in DIRECTION unless named):
- C27, C28, C29, C31 (three pages), C32, C33, J3: set 2's tests H49 to H61 and their checks, filed at `docs/opus/hypotheses-12.md`.
- The second engine round: merged on its passed trial (Fable Analysis 20, Decision 4). His kinds of build (C30): final on every team
  (`data/build_kinds.json`; R-1051, R-1054). The third engine round: merged 0370cee4 (fa23-trial-read.md).
- J1 to J7 read 6 December (fa23-jbatch-read.md); J8 to J10 read 6 December (fa23-set3-read.md).
- Set 3 (our own split): picker and site page done; he marked six on 10 December; those marks were read for engine faults, not turned into
  tests (fa46-read-2 section 1).
- C41, his 79 commentary calls as test rows: `data/commentary/denning_calls.json` and `tools/golden/accept_calls.py` (ENGINE_NOTES 49, f564b8dc).
- Engine round 4 joined (ENGINE_NOTES 49); round 5 built the record of decisions (ENGINE_NOTES 50, 51); rounds 6 and 7 rebuilt the fights and
  the main team (round 7 on main 427da29f); round 8 is open (HANDOFF).
- T1, T2, C40 read 7 December (fa25-read-t1-t2-c40.md). T2b, T2c, C42, C42b, T6, T10 read 7 December (fa26-tests.md, fa26-round4.md).
- T6b and T10b done 7 December on round 4's trial (`t6b-t10b.md`, notes folder local_ff49063f), read by Fable Analysis 27
  (`fa27-digest-batch2.md`, section 3): a runner within 20 s of a kill that puts us up, their res 30 s or more off, leaves the team about a
  third of a flag better two minutes on (holds), no difference at four minutes, at a cost of about 0.7 kills and 0.45 of their pit NPCs in
  90 s (holds); a split sent from behind on the tally loses more players than one from ahead (+0.29, holds), and "splits less when behind"
  leans at most.
- C40's seven traces: taken into round 4's join and the next round's list (ENGINE_NOTES 49); not checked one by one for this filing.

## 2. Open tests
Columns: **state** (never tested; tested, re-cut owed; waiting on what, named); **record** (can the record of decisions or the state moments
find its moment); **source**.

### 2a. Pairings of held results with the record (fa46-read-2 section 4, step 2; the restart's first tests)
| # | test | state | record | source |
|---|---|---|---|---|
| 1 | The wait after our cap against running again, on each stored wait (his HC v Men calls: "run" five times while Men waited) | held results (run again after our cap; the runner inside 10 s of their cap) not yet paired; in batch 1's pick list | **yes**: after our cap (the wait to our set-off, what ended it) and flag run with both clocks | fa46-read-2 section 4; H29, H31, R-1057 |
| 2 | Which player runs: the 8 Monk against a damage dealer, with H10 (row 13) | the 8 Monk's run holds (H1); not paired; in batch 1's pick list | **yes**: flag run (the runner, set-off; R-1014's "could run") | fa46-read-2 section 4; H1 |
| 3 | Help for a pushed runner, with H16 (row 14) | holds (H32); not paired | **partly**: their flag run is a decision; the push on a flagger is a play of `jobs.py`, not a decision kind | fa46-read-2 section 4; H32 |
| 4 | Who answers a split and with how many | holds and leans (H24, H25, H56); not paired; in batch 1's pick list | TB finished 13 December (`docs/opus/hypotheses-13.md`): fewer than came loses pit NPCs (holds); main-fight kills +0.28 nobody, +0.52 the 8 Monk alone (holds, numbers held; not inside one match); the 8 Monk alone against one other alone leans; cases read. Fable to read | fa46-read-2 section 4; hypotheses-12 H56 |
| 5 | The res in the fight against the base res (his HC v Men call at 1:26: pull back and res at once) | holds (H33; J8); not paired; in batch 1's pick list | **no**: the record has no decision for a res yet (fa46-read-2 section 4) | fa46-read-2 section 4; H33 |

### 2b. Never tested, waiting, or with a re-cut owed
| # | test | what it asks | state | record | source |
|---|---|---|---|---|---|
| 6 | When a split is answered | **His.** An answer within about 15 s against one at 60 s; and when the collapse comes. NPCs lost, the split's players dead, deaths at the main fight | never tested | **yes**: answer to a split, with its start (on the development set 28 of 498 answers have no start; Crew v hook 0:15 starts late; known gap 4); run in batch 4 (`hypotheses-15.md` 6): too few, the arrival second confirmed in 3 of 20 | S18; J7 |
| 7 | The collapser killed on his way | **His.** A split that kills the player coming to collapse before he joins: how often, and what it gains | never tested | **partly**: answer to a split and every death with its side; "killed before he joins" is not a field | key (his ask to measure it) |
| 8 | Set 3 of the situations, as tests | Our own split: when to send one, what the main team does while it is out. To carry: the main team playing safe while its four are away (his, set 2, situation 2); what marks a 4/4 build; split from the gates or all eight to the stand; a split held by monks staying or leaving by its monks' energy; split hard with the 8 monk against a build that out-damages us | written 13 December as S3a (marks 1 and 8), mark 2's "grow the split" case, S3b (mark 3, a named case only), A8 (mark 4) and H8 (mark 5); mended by batch read 3; in the queue at 2d | **yes**: split, with the main team's fights and bands over its window | coverage-1; R-1041; S6; set 3 |
| 9 | Who is sent to run | **His.** The usual flagger, or another player when the flagger is on heavy death penalty: the flag in, the runner dead, the cost at the fight. With H5's loose end: a boosted runner's flag gets in a little less often | tested 13 December (lane 3): **no difference** (teams do not change who runs; the flag in as often; below -30% too few). H5's loose end seen again inside one match (-7.7 points), not filed: owed with runs inside a stay apart once R9-8's stays are stored | **partly**: flag run names the runner; his death penalty band is not on the decision (H5's band is on the next round's list, DIRECTION) | his words, 4 December; hypotheses-1 |
| 10 | A double run against a single | **His.** A second player sent back before the first has capped: judged on flag advantage and on kills (his word); also before our own cap | tested 13 December (lane 3): **a trade** (early double); the late double's flag gain holds, no cost seen. Owed, in order: kills and own deaths from the second runner's set-off to our cap against the same seconds before a single's cap (two away against one); by who the second runner is (row 31); kills at the main fight only | **yes**: double run, `late` when after the cap (known gap 2: it shares its flag run's window) | key; F1, F58; R-1078 |
| 11 | The first flag, and a flag left lying | **His.** Bringing the first flag up with the team against sending a player back for it; a player sent for a flag lying on the ground. Judged on flag advantage and on kills | never tested | **partly**: flag on the ground is a kind; the first flag of the opening is not (the opening is no kind) | key (two marks) |
| 12 | After a clean cap | **His.** Pushing on to their door against resetting | never tested | **partly**: after our cap holds the wait; what the main team did (push or reset) is not a branch | key |
| 13 | H10 | **His.** Two of their damage dealers dead: stay about 45 s, then run on a damage dealer. Cut also by our own monks' energy and by their ready res | tested 13 December (`hypotheses-13.md`): stay then run on a damage dealer against at once: no difference in kills, leans worse on caps (-0.25 net); cases read in batch 3 (`hypotheses-14.md`: staying is mostly a base push); energy and their res not cut | **partly**: the run is a flag run with the bodies, deaths and bands before it; the stay itself is no decision (a wait is stored only after our cap); batch 5 (`hypotheses-16.md` 4) on fa51's narrowed spot: too few (B 45; mostly base pushes and waits, not his picture; his energy and res cuts not read) | set 1, situations 1 and 8 |
| 14 | H16 | **His.** A snare on our side stops their flags; and with a snare it matters less to be up on flags | tested 13 December (`hypotheses-13.md`): carried leans (-4 points their caps), holds when up a flag or more (-14.5); used at a push: runner dies +6 points, no difference on the flag; cases read in batch 3 (`hypotheses-14.md`: no snare seen on a runner in (a); 3 of 20 pushes in (b) on a player with no flag) | **partly**: their flag runs are decisions; a snare carried or landed is not a field | set 1, situations 1 and 9 |
| 15 | A push on their runner, by a snare landed | Every push on a flagger by whether a snare landed on him: his flag stopped, the runner dead, the pushers' deaths. With H9's own gain: the team kept together with no runner of ours sent; H9 by their runner's death penalty and our monks' energy | never tested | **partly**: as row 14; run in batch 4 (`hypotheses-15.md` 4): a landed snare slows their cap, stops no flag | his point 2; job 1 (b); set 1 |
| 16 | The 8 monk against another lone holder, in one line-up | The main team's kills and deaths when the same guild's same line-up held a lone attacker both ways | re-cut owed (H25 by who holds is a trade; "leans" until the line-up cut) | **yes**: answer to a split (a monk or a damage dealer); the line-up cut is outside the record | job 1 (c); S20 |
| 17 | H13 | The monk as the target when their backline is dry and they are deep in our ground (with: one backline monk alive) | never tested | **no**: whom a kill attempt picks is in the execution record, not a decision | set 1, situation 5 |
| 18 | H11, what is left | The res by where the dead player lies and by the res skill (Death Pact Signet against the others). The Aegis and ready interrupts (H42), fakes and waiting for the Aegis (H46) are read | tested in part, re-cut owed | **no**: no res decision | set 1, situation 8 |
| 19 | H15 | **His.** The opening: a flag held at the stand costs more on an attacker than on a caster | never tested | **partly**: flag run's `held_at_stand` names the carrier and his kind; the opening is no kind | set 1, situations 2 and 9; F44, F46 |
| 20 | H17 | **His.** Cap second and send a player back at once. With: on a split map, the free player kept free and not given the first flag; who caps first by the teams' strength; how often the player waiting back splits and does not run | never tested | **partly**: double run and after our cap; the opening is no kind | set 1, situations 2 and 9 |
| 21 | H26 | A flag held in hand and capped just before their boost | tested 13 December inside the stay (`hypotheses-18.md`, part 3 c): **too few** (31 held of any length, 5 past 45 s, against 118 capped over at once); one clean case, Apes v MBP 6:44 to 7:39 (https://tolkano.com/match/1794687473764300) | **partly**: `held_at_stand` on a flag run and the boost clocks; "just before their boost" is read from the clocks | F10 |
| 22 | H27 | Up on flags with the group behind the runner outnumbered | never tested | **partly**: flag run and flag in a fight with the bodies at each main team; "the group behind the runner" is not named | F6 |
| 23 | H28 | Pinned with our split taking NPCs: sit or run | never tested | **partly**: split (NPCs taken) and flag run; a held team (`jobs.pinned`) is a play, not a decision | F60 |
| 24 | H3b, with the snare on every player | **His.** A snared player at low health under heavy hexes dies with no spike (count first). With it, from H48: any player snared, by the second, his attempts faced and deaths against the same player free in the same match, and whether he was out of his monks' reach; then the team's habit while level | never tested | **no**: a death and its attempt are in the execution record; snares are not counted on every player | set 1, situation 3; hypotheses-11 |
| 25 | H6, two cuts | "Their monks pressed" as all of them low or one of them; the edges with their monks not pressed | first cut tested 13 December (lane 3): one of their monks at 28 or under against none **holds** (+0.38 kills); all of them low too few (23). Owed: the edge with their monks not pressed against what its terms usually give (R-1084) | **partly**: each side's lower monk's band on every decision; the numbers edge itself is a play (`jobs.numbers_plays`), not a decision | Fable Analysis 13 |
| 26 | A fall back that was chosen | Not followed by him as put on 5 December ("maybe lets wait to see if it comes up again or can be clarified later"): nothing built on it until it comes up again. As it stood: a reading that tells a chosen fall back from a driven one; then H7 and H19 again on it; two of his: falling back from an even 8v8 is cheap with our flag capped and costs a boost without; easing off to let our monks recover | waiting on his word; H61 at level (hypotheses-12) reads a move home with no cut | **no**: no move-home kind (DIRECTION lists one for a later round) | DIRECTION; his words; set 1, situation 8 |
| 27 | Kills around the base res | Kills in the 15 s before a base res against the 15 s after (his "timing" a player); why some teams caught at their base res die and others do not; a team dying before time on purpose, now that energy is read | the count tested 13 December (lane 3): **q27-count holds, as a count** (more deaths in the 15 s before a base res than after; with both teams at eight, leans). The other two parts never tested: where the res comes up and who waits there; the energy reading on the player who dies (Reading lane, low) | **no**: no kind; deaths and their seconds are on every decision, the base res clock is not | K2, K14; R-610 |
| 28 | A pit knight against a death | **His.** What a pit knight is worth beside a death; pit NPCs taken against the players needed at 28:00 | waiting on the price fit (R-1055: no win points before it) | **no**: needs the price | W12, R-144; W4 |
| 29 | After a wipe | **His.** A two-monk spike build presses death penalty and not NPCs; what a team stacking death penalty against a spike build should do; how rarely a team rushes their base to spike players as they are resed (a count) | never tested | **no**: no kind for a wipe or what follows | B23, D5, Q15, D6 |
| 30 | H20, H23 | Two numbers never written | never written | not known | fa46-read-2 section 1 |

### 2c. The commentary tests of 7 December (his three commentaries; `fa24-commentary-extract.md` Part C) and their follow-ups
Round 4's state landed on 7 December. No result was found for T3, T4, T5, T7, T9, T11 or T12: looked for in the notes folders local_10bad5d9,
local_ff49063f, local_6bcc234e and local_132540b2, in DIRECTION and in `docs/`. (A "T3", "T4" and "T7" there are the known truths of
`tools/golden/truths.py` or a round 8 builder's own labels, not these.)
| # | test | what it asks | state | record | source |
|---|---|---|---|---|---|
| 31 | T1b | T1's decision B (run again, counted from our own cap) cut by `runner_is_capper` in place of the double-run mark; and the double run by their boost clock (his H10, H15) if the pool allows | waited on his answer on the double run: given 7 December (R-1078); the double run itself tested 13 December (row 10, a trade); the cut by who the second runner is still owed | **yes**: double run and after our cap | fa25-read-t1-t2-c40.md Part 2 |
| 32 | T3 | A flag carried in by a weapon character against a caster or a monk: that side's kills during the carry, the flag's time | never run (no result found) | **yes**: flag in a fight (carried in, handed off, dropped; seconds with the carrier counted and out); run in batch 4 (`hypotheses-15.md` 5): holds as a trade; a narrower cut owed (picked up inside a fight); batch 5 (`hypotheses-16.md` 2) with a fight in reach at the pickup: the same trade holds three ways, but a real fight is in view in 2 of 10 weapon cases; his call still not cleanly tested; batch 6 (`hypotheses-17.md` 2) by place (picker in his main team, main teams in one fight, not from home; 972 weapon carries): the same trade holds three ways, but 7 of 10 weapon cases are planned hand-ons; his call not isolated by place | his calls H2, H12, M10, M23, C20; H1, R-344, R-1085 |
| 33 | T4 | The usual defender carrying the flag when a split comes: NPCs lost | never run | **yes**: a flag run and a split whose windows meet (`overlaps`), NPCs lost on each; run in batch 4 (`hypotheses-15.md` 5): no difference | M11, M18, M24, H23; R-590, R-624 |
| 34 | T5 | Pressure on a lone monk with the ratio met and the flag capped: their runner's delay, our boost | never run | **partly**: the other team's after-our-cap wait gives their runner's delay; each fight's terms give the ratio; "a lone monk" is not a field | C24, C28, M26; H6b, H9 |
| 35 | T7 | Our main team while our split is out: fall back until the flag is near, against standing | never run | **partly**: split, with the main fight's terms over its window; falling back is no kind | C5, C19; H7 |
| 36 | T8 | Our split's pace and leaving: following a collapsing main team too fast; leaving when a third damage arrives | waiting on set 3's marks: marked 10 December, read for engine faults only | **partly**: split (its `left`); its pace is not a field | C12, C22; set 3 |
| 37 | T9 | Monks on a side that faces less damage than they can hold while the other side loses a player | never run | **partly**: each fight's terms and each side's bands; a monk moving between fights is no decision | C14, M21, C25; H56 |
| 38 | T11 | A reset by a team behind on flags and a player down | never run | **no**: no reset kind; kills ahead and bodies would describe the spot | M28; H19, H61 |
| 39 | T12 | A player just base-resed or home from a split takes the next flag | never run | **yes**: flag run (its runner) with the split's end (R-472's exclusion stands in R-1078); run in batch 4 (`hypotheses-15.md` 5): leans (slower run, from base); batch 5 (`hypotheses-16.md` 3): the main team is the same size (his gain not seen); a third of the 17 s is the hand-on | M8, M22, C16; R-472, R-505 |
| 40 | Hypotheses from his HC v Men commentary | Each call of his in it as a hypothesis (his question of 11 December, "Are any hypothesis from the commentary going into round 7? Or ... round 8?") | written as W1 to W14 (lane W, 13 December), mended by Fable Analysis 65's batch read 3; in the queue at 2d | **partly**: the record was scored against that commentary (12 of his 33 calls held, 12 partly) | fa46-read-2; R-1145 |

**After the queue (R-1145):** new hypotheses from a second commentary of his (HANDOFF recommends RACK v MBP) and/or a new blind set to mark.

### 2d. Lane W: his HC v Men calls and set 3's marks as hypotheses (filed 14 December)
Written by lane W (13 December) and mended by Fable Analysis 65's batch read 3 (notes folder local_6bcc234e, `lane-w.md`
and `batch-read-3.md`, section 2). Nothing counted yet. His calls are `data/commentary/denning_calls_hc_v_men.json`
(HC v Men, https://tolkano.com/match/1793918450769290); his marks are set 3's in `data/situations/marks.json`. Gains and
gives up are his ticks (R-1045); direct results only (R-1055); a reading, not advice (R-904). Items are round 10's.
| # | hypothesis | his calls or marks | waits on |
|---|---|---|---|
| W1 | **His.** After our cap, a team in parts (a push team at each base): a player sets off at once for our next flag, or nobody does, in the after-our-cap window (R-546). Cut by the ratio at the fight the runner would leave (R-457): his reason in four of the ten. Not the stay (R-1151: no split out); a cut of H29 and TA | HM16, HM19, HM22, HM29, HM32, HM40, HM44, HM46, HM49, HM52 | items 4 and 7 |
| S3a | **His.** Our split answered by as many or fewer: the split stays and a main team player runs the flag, or a split player leaves to run or rejoin. Cut by the answer in players and backline monks | set 3 marks 1 and 8 (A); mark 5 the other side (H8) | items 1 and 3 |
| W9 | **His.** Our next runner placed within 10 s' walk of the flag at our cap, or setting off from the fight after it | HM40, HM46, HM33; plainest HM9 1:38 and HM3 0:15 if their kind allows | items 8 and 9 |
| W7 | **His.** The route of a run round the fight (over the top, the back door) or through it; a true either-or (15:48: out forty seconds, HC four on three) | HM18, HM25, HM42, HM44, HM47 | item 9; countable now from the groups' places (N5) |
| W3 | **His.** A flag handed on so the first carrier is free for what he is needed for (fight, defend, heal), or carried on. Cut by what the freed player then does | HM2, HM28, HM35, HM45; HM53 21:06 if its kind allows | items 8 and 9 |
| W12 | **His.** Our usual runner is also our split's defender: another runner sent at once, or nobody until he is free | HM38 | item 1 |
| W5 | **His.** A push on their runner with no monk, to keep our boost | HM51 | item 10 |

**Named cases only, no sides yet:** S3b, a free player joining the main team for a numbers edge rather than the split
for an even fight (mark 3; HM42 is not its mirror: a player added to a push, R-429, and a late rotation by the monks);
mark 2, growing the split when we hold their back side and they must answer or lose the boost.
**Folded into rows already here, as their named cases:** W2 (who runs: the build's own flagger, or another cut by speed
and damage) into T3, T12, q9; W4 into H9, H16b (item 10); W6 into the collapse row and H32; W8 (HM8 1:26) into H33 and
lane N3; W10 (HM24 5:04) into F2 and the back-up rows; W11 into A7 (item 6); W13 into H17, q11, q10; mark 4 into A8
(the page showed cope's Dervish in reach and its 8 Monk apart at its pit; he read the 8 Monk defending, the Dervish to
join); mark 5 into H8 (his tick "their flag or boost stopped" given up stands, beside his reason to run a flag out at
once). **W14** (HM54, HM57 to HM59, the Lord push) is written, not queued: round 11 (R-1180, R-1181, R-1184 to R-1187; R-1179 withdrawn).

## 3. Queued behind those, by kind of moment (nothing tested yet; each needs a count first)
His own lines from this table are rows in section 3b. Swing points as counted in `coverage-2.md` (5 December).
| moment | swing points a match with nothing tested | what is queued |
|---|---|---|
| numbers at the main fight | 13.4 | How long a numbers edge will last (not readable as asked: a permanent answer is owed to him). One up from a single kill: finish, then run. Down one because our runner is away: stay or fall back to the footmen. A lone player on his way back: wait or fight as seven. One dead with the base res 20 s off: fall back toward it or fight on. Two or more down and not held in base: run or not. A divided team that loses two monks: regroup or stay apart. The only player with a res dies; whether the res holder could reach the body. A res that gets off and a death inside 12 s. A player lost for good deep in their base. Coming out of our own res together or one at a time |
| our own split | 10.0 | set 3. A full collapse on a bigger split; the main team pushing a split out and taking a flag on the way back; up or down at main with their split in our base; the runner dropping the flag to answer; chasing a split that is leaving; what became of the split in H4b; H7 with a wipe as the result; H24's late joiners |
| the flag game otherwise | 4.7 | the flag decisions (held, section 4). Not held: the runner dies carrying and the team runs again; against a boosted team, run or fight; holding the stand level or ahead, hold or send; the runner's own defence under a push; control on a runner by where it lands (R-288); "we are boosting, so we can die for NPCs" (K18) |
| a team pinned | 2.7 | H4 (leans); H28 and the break out (rows 23, 3b) |
| their boost coming | 2.7 | H19, H21 filed; H26 (row 21); a spike build locked out by their boost: H52, filed (hypotheses-12) |
| the opening | 2.6 | H3 too few; H5; H15, H17 (rows 19, 20) |
| the base res | 2.3 | H18, H22 too few for good; H33; kills around the res (row 27) |
| the Lord and the pit | 1.5 | held (section 4) |
| a push on a flagger | 0.7 | H9, H32 filed; row 15; when to send help (Q7); help sent before or after the push began |
| Claude's lines on the tactics page | | Not his. Tested only where a hypothesis of his or a situation touches one: K9, K10, S10 to S13, S17, S37, J4, F13, F29 to F32, W9, P5, P8, L4, L8, L12, O2 |

### 3b. His lines in that queue
| # | his line | state | record | source |
|---|---|---|---|---|
| 41 | Breaking out of a held base: a break out counts only if nobody dies on the way, and four or five out is enough; when a main team defending its pit may step out (to stop a cap, to get a res) | never tested | **no**: no kind for a break out; a held team is a play (`jobs.pinned`) | key; Q1 |
| 42 | A 5v3 that fails (low damage against healing, shut down, bursts not together, nobody commits, the three kite into their pit) | never tested | **partly**: each fight's terms and kills on every decision; a failed edge is no kind | section 3 of 5 December (numbers) |
| 43 | Damage lost to interrupts, knockdowns, Blind, Weakness, kiting and peeling | tested in part (H48: a hindered damage dealer lands 0.59 times the big hits, holds; as a habit no difference) | **no**: kill attempts and hindrances are in the execution record | section 3 of 5 December; hypotheses-11 |
| 44 | A quick collapse that fails to kill costs twice | never tested | **yes**: answer to a split, with deaths each way | section 3 (our own split) |
| 45 | A Mes/A and a frontliner collapsing on a lone ranger; the 8 monk and two damage against ranger and hammer | never tested | **yes**: answer to a split (who answered) | section 3 (our own split) |
| 46 | A defender holding one against one who runs his flag partway (S27); an 8v8 build ignoring a three-man split with a snarer shadowing it (S41) | never tested | **yes**: answer to a split (nobody or one); a part-run is a flag run | S27, S41 |
| 47 | A backup flag (F2) | tested (the spare flag at a stand loss holds; by the stand too few, `hypotheses-11.md`) | **partly**: flag run's `held_at_stand`; a flag made ready is not a kind; batch 4 (`hypotheses-15.md` 1): his shape (R-1149) counted, held against dropped no difference; batch 5 (`hypotheses-16.md` 1): his turn counted: our main team larger in under half the shapes, 8 v 7 in about one in six; carrier in the main fight against away, no difference on kills, leans on flag lead; batch 6 (`hypotheses-17.md` 1) by the second with their carrier out: ours larger about 40% of their run in the flag game proper; kills leans at most; their cap within 120 s less, three ways, with a selection (their pickup a touch in 6 of 10) | F2 |
| 48 | The backside falls back once the runner caps alone (F7); the rest plays safe while the runner is out (F11) | never tested | **partly**: flag run and after our cap, with the bodies and deaths over the window; falling back is no kind | F7, F11 |
| 49 | An extra damage sent back to help the run (F12) | never tested | **partly**: a flag run with the team's other errands (`bodies.errands`); "help for the runner" is no kind | F12 |
| 50 | Losing the stand just before a boost (F26) | never tested | **partly**: boosts and caps on every decision; losing the stand is no kind | F26 |
| 51 | Winning on Lord damage at 28:00 while dying to a spike build (B6); a balanced build reaching 26:00 without losses against a two-monk hex build (L1); knights first, and a full pit is harder for monks (P9); two monks on the push side against a full pit (P10) | never tested; the Lord push is held (section 4) | **no**: no Lord kind | B6, L1, P9, P10 |
| 52 | Execution marks: attacking into Empathy, taking Bull's Strike, hit while moving; Cracked Armor on the target first; a benchmark for a good 7 monk's Infuse Health; the monk and mesmer lines M3 to M18; the whys marked "No" in `docs/EXECUTION.md` | never tested as hypotheses | **no**: the execution record (`execution.py`) is where these live | M3 to M18; EXECUTION.md |
| 53 | Builds: how hard each matchup is must come from data (J10); matchup skills (B2); spike and 8v8 builds want the 8v8 (B4); against Word of Censure split hard or survive the first spikes (B5); a spike build's first-minute spikes; spike answers carried only by the 8 monk while he is on a split (B21) | never tested | **no**: a line-up is not a decision; the kinds are stored per team (`data/build_kinds.json`) | J10, B2, B4, B5, B21 |

## 4. Held, with what releases each
| test | held by |
|---|---|
| The flag decisions (the flag's standings; a decision as an act or a pass; first runner; no flag sent while their boosts land; a held team's flag; what their boost would be worth; breaking from an even 8v8 to run) | R-1019; the proposal waits. With it: the flag reading's owed checks (Book v Apes 10:11 and 7:58; the 33 stopped boosts with nobody on the flag; the held flag cards at 30 cases a side) |
| The push on the Lord before 28:00; a Lord attacked with no play holding it; both teams in each other's bases; the Lord proposal's row faults | answered (R-1184 to R-1187, withdrawing R-1179): no push on the Lord before 28:00; one final Lord play with no clock, built in round 11; a Lord attacked earlier is the result of its ordinary play, which records the Lord damage and kill (R-1185); then his tell for 28:00 (R-1180) and the stops' record (R-1181) with W14's calls as named cases |
| H30, H19, H21, H4, H5, H6b, H9 as engine readings | the round after the first readings (each needs a spot the records do not mark) |
| H6b and H19's energy rows on the reliable reading; the yardstick's second version on R-1044's figure | only if a reading comes to need them |
| **The five stored faults** (res and fakes; res on the Aegis monk; the runner after their cap "within 15 s"; dying again on death penalty "-15% or worse"; the ratio at a split "leans") | being mended on `r9-hyp-mend` (section 1); nothing reads these words yet, so no report is wrong; they join with the round (R-898) |
| **Results filed before 11 December on today's engine** (the fights and the main team were rebuilt) | five run again in batch 1; the rest only as each test is next opened |
| **The 111 November and December games** (fetched, 8b84204f) | not taken in (R-901): no test reads them until a Train batch with add_batch = yes takes them in |
| **November's fades** (H33, H6, H12, H43's end bands, H32, H29, H2c, H40e: not the build mix, J2) | read again once the November and December games are taken in (fa46-read-2 section 4); December read once as unseen at the fit (R-1059) |
| F1 to F3: the fit's build behind a switch that is off (knocked down from the list, the pressure line, the deaths model's cut, the price's parts by rule) | his yes (fa25-parallel.md Part 2) |
| The proving trial of the price's jobs 1 and 2; the ledger's twenty random swings and the ten largest "flag and morale with no play" swings, read before the ledger's figure is used | R-1031 |
| For the next fit of the price: a monk lost with no res ready; a death with the base res 20 s or less away; a second death of the same player; an undefended split; a runner on his way home; "this Lord dies before help comes"; the certain boost read through pairs whose Lord half is blank | the next fit of record (R-1055) |
| R-1012's three triggers for the late step at a base res | his marking, a new fit, or the Lord push built |
| Whether the opening tells his three flag decisions | Reading's step 9 |
| The grid's rows not read (`docs/PLAN.md`, 12): the opening errands with the vine seed and the obelisk, NPCs balled, healing NPCs, the setups of a spike's skills, a play's figures, the way the flag is run, how fast NPCs fell, when a split left, a dropped flag, the game plan | their round or step |
| The last minutes' view (R-975, R-977) | parked by him |

## 4b. Data checks and reads owed (not GvG calls)
| check | what it asks | when |
|---|---|---|
| ~~Energy at a weapon swap~~ | Done: one pool (R-1050), every backline monk's single high 62 (R-1075); H43 re-cut on the pool, unchanged (`hypotheses-12.md`) | done |
| An Aegis recorded at 6 s | The skill gives 3 s; 4 s is the 20% mod rounded up (**Tested (2026-12-05)**, his, `knowledge/mechanics.md`); 6 s is not explained (89 effects) | small, when the effects record is next opened |
| Trebuchet on Warriors' Isle | Can the replays show trebuchet damage and the kills it makes? | taken up by round 8 (R-1135 to R-1143, from the recaps) |
| A Lord kill with no damage is a resign | No question to him on resigns; the guard that a resign is never read as a Lord kill | on each fetch |
| Deaths with no damage recorded | 723 of 16,876, not at a match's end: what they are | small |
| Coverage counted again | After each batch of results (R-1041) | each batch (last: `coverage-2.md`) |
| The findings page | Each finding marked held, faded or turned; finding 6 split by whether the runner set off within 30 s | each batch that adds matches |
| Whether the faults explain the gap to the usual result, for each kind of moment | Answered for deaths only (R-947) | with each family's readings |
| Every checkpoint's count of the seconds in each kind of play and in none | R-913, R-919 | each checkpoint |

## 5. Too few for good, or closed (a permanent answer, not a queue item)
H8 in his picture; H18; H22 as a comparison; H12 on heavier death penalty; H3; H9 by a snare carried (nearly every group has one); a runner
killed before he picks up his flag (not readable; owed to him as a permanent limit, not yet told). H50 within a kind (each kind has one side
only). H51 at exactly 7 v 8. H52 (b) for pure spike alone (85 boosts). H53's choice to stay or go home after a monk's death (30 stays). H58's
choice to step out from home (6 of 671; closed as not testable). The runner after their cap with our main team held in base (21 spots, none
ran inside 10 s). A backline monk away carrying the flag, by the other team's kind. Going home at level by kind, for every kind but balanced.
**Closed, answered:** H59 (monks hide because they are low); H60 (no difference in deaths; energy kept by habit holds); H52 (b) as read.

## 5b. Too few for now (run again when matches are added)
H24, the 8 monk alone against three, and one defender who is not a monk; H21's kills from keeping the runner in; H19 for a losing team low on
energy; H31 when the team is down; H7, three or more down and going home for the flag; H12 in close games only; H34 with six alive; H29's thin
side; H10's 8 monk row by our own monks' energy; the ratio at seven against seven by who is dead; H43: fast spikes with a monk at 12 or under
(10 and 15); both monks at 12 or under (26); pressure per attempt at 12 or under (93); one backline monk alive by band. H44: their monk at 12 or
under in level windows (67). The back-up flag by the stand in H1's pool (5); H46: waiting for the Aegis inside a losing fight (62 tries), and
by strength inside it; a fake that takes the interrupter's last interrupt (62 against 38). The spare flag lying by the stand at a stand loss
(28; 7 never in again). H48: Blind inside a team's level time (6 compared). H43b: the bands with one or no denial skill against them at 12 or
under (52 and 59). The runner after their cap when down players (30 early runs, 29 matches) and against a team at full morale (50). H54 (42
cases) and H55 (58 returns). H56, the monk's own part (17 answers of as many or more with no monk). H61 at level within guilds, together (F1
-3.2, not clear).

## 6. Cuts left on filed tests (small; taken when that test is next opened)
H29: whether the fight let the runner go. H30: whether the player kept home went to the NPCs. H33: where the res holder stood; the 40 to 60 s
band. H34: kills inside one match; a push told by position. H35: the second at which a save became open. H43b: whether the team with the quick
res was also killing in the 90 s after. H47b: test 3 again with the fight state held (only if a reading comes to need it). H6b: by whether the
player dead on the other team is a backline monk (his, set 2, situation 1: the team up will try for kills before it runs). F2: what became of
the 28 flags lying by the stand. H59 by the order of events (a monk's drain in the 20 s after he swaps down against staying up; not ordered).
H49 on the spikers alone (players carrying the build's signature skill). C28's per-case table re-cut by C30's kinds (H53 to H55).
~~Heals tied to their casts~~ (not needed: H60 closed).

## 7. His lines and marks that run against a filed result (kept; each is put to him only with the test that explains it)
- Set 1, situation 8 (no rush to run again just after our cap) against H29 (run again: holds).
- His note on two knights killed with 19 s to the base res against H34 (almost nothing reached under 30 s).
- O1 (a lone player dies) against H38b (the death that starts a fall is on a lone player half as often).
- F29 (boosts are the scoreboard) against H38 (the flag alone loses almost no level game; that share is under-read).
- O3 (players who drift from their monks are the easiest kills; Claude's line) against H47 and H47b: answered, nothing owed.
- K12, K13 (his: shutdown of the spikers stops a kill; a team must defend its offence) against H48: holds by the second for every hindrance;
  as a team's habit while level and for faster removal, no difference (Blind too few).
- His H53 (fall back after a backline monk's death away from home) against the timing count (moving home goes with more own deaths;
  `hypotheses-12.md`): the choice is closed as too few; the stays had their monk back sooner.

## 8. Still open with him (asked when the test that needs each is next)
Three readings of his marks on set 1; whose a kill is when a decision set the terms; what a lone player between fights usually is (R-1105 now
says a lone player gone onto two of theirs is a push team of one). ~~The rules for his kinds of build~~ (stored as final on every team since
the second engine round; R-1051, R-1054). H20 and H23 are rows in section 2b.
