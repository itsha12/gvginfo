# Changelog

Dated session log of the GvG Info analysis engine and portal, newest first. Entries were moved here from docs/HANDOFF.md and tools/replay_analysis/METHODS.md, which now hold current state only. Future sessions add at most ten lines each at the top. Decisions in these entries that are still in force are numbered in docs/RULINGS.md.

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
- Fable Analysis 27's batch 6 (docs/fable/fa27-digest-batch6.md): set 3 situation 6 put as a question, round 6's list, the grid's four questions. HANDOFF rewritten with them.
- Back-ups for 8 December set up (bk3-*, bk4-*).

## 2026-12-07 (round 5 merged into main, engine-round-5 3659a8a8)
- Round 5 (the kill to make and each decision stored beside the plays, nothing reads them, R-496) merged with his yes, no conflict.
- Trial 47969441591 at d5bd342d: 323 Classic, 15 truths, plays the same as round 4's in all 1,010 matches; pressure join and trial-output ff9b30f6.
- Gates on GitHub's runners: `tools/golden/lean.py` loads the plays without the records no gate reads (memory 17.2 to 8.5 GB); pressure join the same.
- Cache fault fixed: `tested.py` keyed by the match's id, not `id(m)`; `moments.py`'s split answer kept per split (ENGINE_NOTES 51, with the audit).
- Development check 47985213950 (engine-round-5 against main 499592f8): 82 matches, 0 errors, 323 Classic pass, 6,935 plays the same.
- Readability test 7 passed; its eleven wording items in `modelpage.py`. His one-fight answer on two review key rows (open checks; 323 Classic).
- R-1091 (a base trade: both splits) and R-1092 (an answer that follows a split home stays the answer); DEFINITIONS (splits). docs/fable/fa27-digest-batch5.md.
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

## 2026-11-30, late night (Fable, Reading lane, a Claude Code session): the checkpoint resumed, the read of fetched matches
- Documents only (1 December, Denning's yes on document sizes): ENGINE_NOTES.md section 44 split word for word into six files in `docs/engine_notes/` (index under its heading) and section 37 moved to `docs/engine_notes/archive.md`.
- Rulings R-932 (the one-line moments become accounts as decision cards; a push on a flagger keeps no alternatives), R-933 (the resumption: trial, merge, one batch; `round1-fix`'s pressure fix kept), R-934 (the fetched matches are read for errors before any batch).
- The read of the fetched matches built (`tools/golden/readcheck.py`, the workflow "Read fetched matches"; main fd5ade6): on main's engine it names the six matches of the failed batch with their faults (46575383376); on `round1-fix`'s engine all 491 fetched matches read clean (46575386468). Notes 38, last items.
- The "new readings" trial of `round1-fix` (46575105957): 524 matches, 30,997 plays; plays and moments differ in 3ee18c0c and bad498e0 and no other match, execution records in none; 323 Classic rows, 15 truths. Seven report files move a few figures, all counts of hall NPCs (the two footmen now their team's).
- `round1-fix` merged into main (e0482c8) with the trial's files (0b7471b); the Train batch with `add_batch` = yes started on it (46577496690).
- PLAN.md 12: the rows of the numbers moments and a team held in its base amended, a row for the boost added (R-932). The handoff cut to its new size; what left it is in notes 38.

## 2026-11-30, late night, a new chat (Fable, Sentences lane): his check on Men v RACK 0:51, the failed Train batch read, the times report
- His check (R-922, end; Men v RACK 45cf6756, 0:51): the flag tally is right (it counts RACK's Mes/A as going back from 0:34) and the card's words repeat the play; the play is wrong. `run_starts` reads no set-off and no wait for a second runner who stops short of his spawn, `_flag_rows` then takes his pickup (0:57, after the cap at 0:51), and RACK's double run is told as a single run sent 6 s later. Development set: 15 such runs, 18 flag plays. Reading's (the handoff, Next 2).
- Beside it: the card's "flags level" is the tally of the second before the cap it announces (`_state` reads the stand with the cap and the flag lead without it; notes 22, R-398): 224 of the set's 2,628 plays with a position.
- At his word ("1. Yes"): his Classic row f1-45cf-4, marked correct as "RACK single run (Mes/A)", is amended to a RACK double run told from 0:32; in the review key as a later answer with an open check, and on the card's row c1-2. 323 Classic rows pass.
- The Train batch 46565425221 failed and committed nothing, read here: one new match with three Hammer warriors on a team stops `Match()` (Apes v hdm 2e2e0505; Reading's), and `cases.py pressure` was ended for memory (each worker read the whole plays file).
- `batch-pressure-memory` (ebe8bfc, `cases.py` only, not merged): the plays file read once, a worker handed its match's spikes and deaths; the same words and file on the development set, 1.88 GB to 0.89 GB.
- `round2-sentences` (d4b2dba, `cases.py` and notes 22): `cases.py times`, the check of the times a card is read at (R-890, REDESIGN.md's steps 2 to 5) on `followed`, a report that chooses no time; `cases.py test` the same byte for byte. Development set only: the full figures at the next run on GitHub.

## 2026-11-30, night, a new chat (Fable, Reading lane): round 1 merged, its Train batch started, his answers of 21:46 filed (R-921 to R-924)
- At his word: `round1` (9d8d6ed; the trialled 8ca88fb and a changelog entry) merged into main (3181213), the code, data and site byte for byte the trial's; the trial's digest (524 matches, with the execution records' hash) and report files from `trial-output` with it (921d8ff).
- Found before the batch was started: it would have failed its digest gate and committed nothing. The batch brings the counted matches from 521 to 1,012 and moves the usual rank of a prot with them (R-906a: Guardian 12 to 14; 191 of 532 ranked skills move or are new), so the old matches' death, kill-attempt and pressure records differ, and R-906b's third hash fails on any such difference when the run is no trial.
- Put to him, and at his word fixed at the gate (9a17517; notes 44, last item): on a run that takes a batch in, plays and moments are held as always, the execution records' move is said and fails nothing, the digest is made again with the new matches; a call `digest.py` cannot read now ends with an error. Tried on made-up runs; the workflow's own step is first run by this batch.
- The Train batch started: run 46565425221, main 9a17517, `add_batch` = yes, benchmarks not rebuilt; its first job added the batch.
- Not written again: main's Flag advice cards and Execution rows (the trial's version: 45 of his 61 marked cards ask to be marked again, 6 are no longer written; they would be stale once the batch lands).
- His answers of 21:46 filed from `docs/OPUS.md`: R-921 (round 2's lists as six groups, his changes: Spotless Soul and Mind out, Holy Veil in, Ward of Stability out, Oppressive Gaze in, Chest Thumper stays tier 1, the moving-foe knockdowns as figures); R-922 (his account of Men v RACK's flag run: a player's Pin Down can be interrupted, the runner's own interrupts, which condition a removal took, the defence read over the whole push, the good play to say); R-923 (positioning and a flag dropped for a split, round 3); R-924 (the errands of Druid's Isle and Isle of Meditation taken up; R-880 amended).
- In place: RULINGS.md; PLAN.md 8 and 12; the specification's head, 3.1, 3.2, 3.5, 3.6, 5, 6 and 7 (the lists named by group); DEFINITIONS.md; EXECUTION.md; REDESIGN.md (the halls' table, "What waits" 7); HANDOFF.md.

## 2026-11-30, evening, a new chat (Fable, Reading lane): round 1's checkpoint as far as its trial (branch `round1`; nothing on main)
- At his word: `round1-reading`, `round1-sentences` and `round1-report` merged on `round1` from main 9b3faec (the changelog and notes 24 keep both sides; the handoff and the rulings are main's); no conflict in code.
- `cases.py accounts` is a report of `tools/golden/families.sh` (`account_cases.json`, after `handoff`, group c of the workflow's reports: 79 s on the full run, the group 380 s).
- Development set on `round1` (82 matches, 6,933 plays): 323 Classic rows pass, 13 truths hold and none fails, every report ran. Against main's read: no play gone or new; 636 plays move a flag-lead figure, five a test; the rest is `followed`, the death's record, the usual rank and `res_clock`, as the notes name.
- The exporter runs on the merged engine (79 matches of the set written; 55 split or push lines have no account and stay under Other moments: for the Sentences and Report lanes).
- The one trial, "new readings" (run 46525602942 at 8ca88fb, 17 minutes): 524 matches, 30,997 plays, no error; 323 Classic rows pass; 15 truths hold; every match has as many plays and moments as it had, the moments differ in 197; the digest made again (it holds the execution records now).
- What moved: of 60 held-out tests 14 better, 29 no clear difference, 17 too few (main: 14, 25, 20, and one worse). A split of two at 180 s reads better (+7.6, +2.0 to +14.0; too few before); a split of four or more at 90 s no longer (+4.2, -0.2 to +7.6); the opening's hand-on at 8:00 no longer reads worse (-7.5, -15.3 to +1.1). The number of similar cases the engine picks (`choose_k`) moved with the flag-lead figures (the split family 30 to 45, two opening scenarios to 120): most of those moves come from it.
- The base res on the stored clock (R-907): 502 matches with a return at a base res, 26 of them 3 s or more off the mark (20 early by 3 to 46 s, 6 late by 3 to 41 s; six of the 26 rest on one or two returns); 73 returns in 39 matches lie away from their own match's res.
- Waits on his word: the merge into main (the trial's digest and report files go with it, or the Train batch's digest gate fails) and the Train batch with `add_batch` = yes.

## 2026-11-30, evening, a new chat (Fable, a review and documents chat): round 2's drafts checked and put in place, his answers filed (R-908 to R-920; documents only)
- Opus's two drafts (`docs/opus/round2-plan-draft.md`, `execution-round2-draft.md`) checked against the data and the code, on 30 to 141 counted matches where Opus had one. Held: no NPC has a position (5,181 NPC agents, no track but henchmen's); every knight's attack and hit names its target; gvg.report's maximum moves by 30 from a wand and focus to a double high set.
- Wrong, and corrected in the specification: not every condition names its skill (every Cripple, Cracked Armor and Weakness; 86% of Deep Wounds, 60% of Burning, 42% of Blind); a condition on an NPC is in the condition rows alone; an archer's Pin Down is a caster who is no player (393 of 1,410 by an NPC with no label); the 30 does not show in the model's most energy.
- New in it: each setup is checked against the skill's own outcome first (R-707; the table in its section 2), and a why needs the setup off and no effect; Body Blow never met Cracked Armor in 26 casts; a Mind skill's bonus is read from the record (the model is right 94% of the time where it has the caster above the target, half where it has not); 15 of 26 Mind Elementalists showed no high set.
- The lists: the speed list lacked Dash (6,921 bars) and sixteen more of the 32 skills tagged as a speed boost; L3 to L5 follow the skill tags he has reviewed; the form they go to him in is in the handoff, "For Opus" (six groups, a rule each, only the exceptions shown).
- In place: RULINGS.md (R-908 to R-914; R-903 and R-868 marked amended); PLAN.md 1, 8 and the new 12, the coverage grid, with a column for the other team's side and aggressiveness as the unit at 28:00; DEFINITIONS.md; EXECUTION.md (Rule 16, the limit on conditions, a pointer to round 2); REDESIGN.md ("What waits" 3, 9, 11); HANDOFF.md.
- Looked for gaps of the same kind; each is a row of the grid marked "put to him": some fifty measures a side kept on every play and shown in no report; aggressiveness given away on a team's own Lord (Book v One, 2026-10-04: One did more Lord damage and lost at 28:00 by 241, after 950 for enchantments on its own Lord); spikes saved; what became of a death; energy over a fight; how fast NPCs fell.
- Put to him, four items, and answered at 16:45 (R-915 to R-920): a Mind skill's fault by the engine's energy scale, whoever the target and whether or not the caster showed a high set; more into round 2 (words only: a play's kept measures, the Lord push account, spikes saved; small readings last: a snare ready and unused, the split's speed skills, what became of a death, how fast NPCs fell, and by his amendment when a split left and the chase); for aggressiveness it is Blind or Blurred Vision on a Lord's attackers, not Blind on a Lord (R-917); a setup on the caster himself (Wearying Strike, Wounding Strike, Golden Fang Strike); the grid's question as four, with a count at each checkpoint.
- With them: the grid's rule in `CLAUDE.md`; "Running it" moved from the handoff to ENGINE_NOTES 9 (R-920); the specification's 3.5, 3.7 and order; PLAN.md 8 and 12; round 0's fetching found done (1,207 stored, the henchman check committed by Opus) and the handoff corrected. No engine file, workflow or data file changed; nothing run on GitHub.

## 2026-11-30, afternoon, a new chat (Fable, Reading lane): round 1's Reading list built on `round1-reading` (R-903, R-906, R-907); on main the handoff and R-907 alone
- Checked first, at his word: the Reading lane and Opus's fetch do not touch each other (the fetch writes the `replays` branch alone; every pool of matches is the counted list; the henchman check writes one file on main; no run was started on GitHub).
- The usual rank of a prot over the matches that count (`common.replay_ids()`, R-906a): Guardian and Reversal of Fortune 13 to 12; no save verdict moves.
- The flag tally no longer counts the player about to take a lying flag up as the following runner too (R-408; notes 22): 636 of 6,933 plays hold a flag-lead figure that moves, five change a test, none gone or new.
- A death's record: who began a cast under "Attempted, failed"; a player brought back by a resurrection skill (402 of 1,511 deaths); the walk of the sum kept, so "not told" gives its reason from the record; why Deep Wound left on him was no fault (467 deaths); a missed heal tried at later starts (seven heals).
- What followed each play at every 30 s from 30 s to 180 s (`followed`, beside `after`; R-890): a record, no card reads it.
- The digest holds a third hash, of a match's kill attempts, pressure attempts and deaths (R-906b).
- Checked and left: the opening's "hand it on or keep it" (42 of 48 are hand-offs as R-580 reads them, 2 doubtful): the reading is not what makes its test read worse at 8:00.
- Found: in 3 of the set's 82 matches the dead come back at the base res 10 to 13 s before the two-minute mark of the stored clock. His word (R-907): not the engine, count it on every match at round 1's trial, the fix (an offset) on round 2's list. Built for the count: each match's `res_clock`, and a line at the end of every run (notes 24).
- Development set against main 4af4af9: 323 Classic rows; every gate and report of `families.sh` run on it; notes 22, 24 and 44 (whose last items sat under the old engine's heading: the heading moved down).

## 2026-11-30, afternoon, a new chat (Fable, Sentences lane): round 1, the accounts (branch `round1-sentences`; `cases.py` only, no reading changes)
- Round 1's Sentences item as ruled (R-903): a split and its answer, the opening and a push on a flagger as sentences, each with the chance of winning before and after: `cases.py accounts`, and `cases.accounts(D, M, B)` for the exporter (notes 24, last item).
- Built on `split_cases`, `push_cases` and `opening_cases` as they are; one account a split (the chance of the team it is sent against, its similar spots a reading), one a push (the pushers' chance, no verdict, R-597), one a match for the opening (no verdict, R-608; nothing on "hand it on or keep it").
- The price line (R-904): what the stand-in's change was made of, by priced quantity (`_move_parts`: the shares add up to the change, checked on every account, R-460); a price that is all but 0 or 100 is told apart from one where nothing priced changed.
- How far the stand-in moved (the report's section 2), development set, 79 counted matches, 411 splits and 183 pushes: 180 s on a split's window moves it 5.0 points in the middle and a push's 4.9, against 5.4 for any window of a match; a split that took and lost nothing 4.8. It does not see a split or a push as such; it registers a split's deaths (+6.1, +4.1 to +8.4, for the defending team) and a stopped flag (+4.6 for the pushers), and a pit NPC taken does not show as a loss (+3.2, -0.2 to +6.7).
- Checked on the development set (read here at main 4af4af9: 82 matches, 6,933 plays, 323 Classic rows pass): `splits`, `pushes`, `opening` and `cards` print the same to the byte before and after; the accounts run on every counted match of it, and on a made-up win model series for `--prices model`.
- His reading of a split's trade (14:29: it depends who splits, for how long and who defends; 3 v 2 should take NPCs or kills at a cost elsewhere; the best 3 v 3 takes them and loses nothing elsewhere): tactics `S42`; `_trade`, a trade line on every split's account and the report's section 3, by the numbers on the split 20 s in. Development set, two or more on their ground: a player up took an NPC or a kill in 57% against 45% even; the cost elsewhere does not show on average (deaths away 0.83 to 0.93, flags +0.05); took and lost nothing away 22% and 17%.
- Not run: a full pass (the checkpoint's). Not touched: any measurement module, the exporter, the site, `families.sh`, main. Nothing started on GitHub.

## 2026-11-30, afternoon, a new chat (Fable, Reading lane): round 0, the faster runs built, tried and merged (R-905; R-904 confirmed)
- His word: two of the four parts (R-905: a kept reading and the held-out models on ten machines left out); the stand-in is the price used now (R-904 confirmed).
- The reading on sixteen machines: `moments.py all --shard K N` leaves its parts, the plain command joins them. Three shards of the development set joined: the plays file byte for byte main's.
- The reports on six machines: `families.sh` as `read`, `plays`, `reports <group>`, `finish` (`run` unchanged for a chat); the workflow's jobs `read`, `plays`, `reports`, `families`. `finish` fails for a gate or report with no row (R-460).
- The execution report: `cases._num_range` draws the same matches and takes the same numbers in the same order from one array (116 ms to 16 ms a call at a full run's size; `tools/golden/num_range_check.py`); `cache.fold_of` kept once worked out; `pressure --jobs`. Development set: 248 s to 103 s, all seventeen report files byte for byte main's.
- The second price out of the Train batch (`families_model`, the series step), kept in the code; `data/model/prices_model/` removed; the report's and the model page's words for one price.
- A stored replay counts only once a Train batch has taken it in (`data/model/counted.json`, `common.taken_in`, `batch.py add`; R-901): 521 counted and 3 tests, as before. Opus had held the fetching for exactly this.
- The one trial, at his word (run 46480866559, `round0-reading` 0ff9cb2): 17 min 6 s against 42 to 55; 524 matches, 30,997 plays, plays differ in 0 matches, 323 Classic rows, 15 truths; eight report files differ in far digits of fractions only. Merged into main at his word; nothing copied from the trial.
- Found at the merge: "Update matches" moved the usual rank of three prots by one with no training, unseen by the digest (notes 44, last item). His yes to both fixes on round 1's Reading list (R-906).

## 2026-11-30, midday, a new chat (Fable): his review of the whole project; the plan `docs/PLAN.md` (R-897 to R-904; documents only)
- At his word a step back from the build: what is built, whether the time was well used, why the work is sequential. Found: the reading is sound (323 Classic rows, 15 truths) and is what he liked in the match reports; of sixty held-out tests 14 read better and 45 are not clear or too few; splits, pushes, the base res, the Lord push and the opening are read and stand in a report as one line each; since 27 November every match was read at least nine times, five on one day; 45 of his 61 marked cards ask to be marked again; 343 listed matches since 6 September have no stored replay.
- His rulings: the match report is the output (R-897); rounds, with one checkpoint and one marking on the report (R-898); the four remedies, Claude deciding the small items and listing them (R-899); lanes by the files a chat may change, Sentences a second Fable chat (R-900); fetching apart from training, the fetched matches trained at round 1's checkpoint (R-901, amending R-570); the faster runs in one change with one trial (R-902); the plan approved with family 4 in three parts, no marking again of the old cards and rows, round 1 as written, Claude proposing the five games (R-903, amending R-889); one price now and the other saved for a big batch (R-904, amending R-894: read as the stand-in now, put back to him to confirm).
- In place: `docs/PLAN.md` (new; drafted on the branch `plan-report-first`, then approved); `CLAUDE.md`'s working rules (rounds, lanes, who decides, fetching); REDESIGN.md's head and its "Family 4" (its "Steps" and "Build plan from here" are history); the handoff by lane. No engine file, workflow or data file changed; nothing run.

## 2026-11-30, late morning, a new chat (Fable): the Node 24 actions on the five small workflows (no engine change)
- The versions checked at each tag's `action.yml`: Node 24 from `checkout@v5`, `setup-node@v5`, `setup-python@v6`, `upload-artifact@v6`, `download-artifact@v7`. Taken: the newest majors (`checkout@v7`, `setup-node@v7`; for the Train batch later `setup-python@v7`, `upload-artifact@v7`, `download-artifact@v8`). Notes 37, "The Node 24 actions": what each major changed and why it does not touch us.
- In place (main 5473043): "Fetch replays", "Sync", "Update matches", "Probe", "Update skills". The one small run: "Fetch replays" with nothing requested, run 46454032929, 24 s, nothing stored, no Node 20 warning.
- `train-batch.yml`: put to him, one full run for each change or one for both; his word (R-895): both in one run. Changed the same way (with `setup-python@v7`, `upload-artifact@v7`, `download-artifact@v8`), NOT RUN: the next full Train batch ("add batch" = no) tries it and the retirement's change together.
- The tactics page (R-896, extending R-873): the commentary tool's thirteen figures on the old 144 matches and Claude's two on 24 came off; every lesson, tag and all 142 **Denning:** passages kept (script); `K11` keeps its lesson and id (cited by `rules.py`), `L10` is gone (239 ids), `X10` keeps its one match observation. Listed to be measured again: REDESIGN.md, "What waits" (12).
- The full Train batch started by Claude at his word (R-896): run 46456134219 on main c225144, "add batch" = no, 66 min, all 31 jobs passed (commit 0cbc700): the retirement's `shard` to `finish` and the Node 24 actions together, no Node 20 warning; 524 matches, 30,997 plays, plays differ in 0 matches, 323 Classic rows, 15 truths, the sixty tests' tally as at the rebuild on both prices. Timings in notes 37.

## 2026-11-30, a new chat: (c), the old decision kinds retired (branch `retire-old-kinds`, merged into main; R-894; no reading changes)
- His word (R-894): proceed as recommended, but both prices of the families stay (amends R-858); Claude merges once the gates hold. Discovery retires and is built again on the families later (REDESIGN.md, "What waits", 8).
- Removed, with one copy on the branch `archive-old-engine` (bf9d490, R-865): fifteen modules (`decisions`, `usual`, `advice`, `tq`, `causalchain`, `why`, `causal_map`, `discover`, `catalogue`, `behaviour`, `learnednodes`, `lnrows`, `values`, `snapshot`, `library`), three node models of `nodes.py`, the Discovery workflow, `pages_off.py`, the Train batch's `rows` jobs, `tqs` and `blind`, the old data files, `meta.js`, `templates.js`.
- Kept: the deaths model (the win model reads it), `families_model` and the win model's series. The analysis lost its decision points and the event layer its power play record; the event-layer values are measured in the report's main part.
- `learning.py` cut to what is fitted now; `modelpage.py` rewritten (families and tests on both prices, execution checks, deaths model, win model); `families.sh` names the run's own commit.
- Checked on the development set before and after: plays byte for byte (6,933), 323 Classic rows, the digest, every gate, all seventeen report files the same; deaths rows the same on four matches; every counted match read once (524, 30,997 plays, 0 errors): 0 matches differ from the rebuild's digest, 15 of 15 truths; the Train batch's stages run in the chat on 18 matches. Not tested: the workflow on GitHub.
- Documents: SPEC and METHODS without "[until (c)]"; DEFINITIONS' two lists (33 kept, 47 retired); REDESIGN's status and "What waits" 8 to 11; CLAUDE.md's untrue lines; notes 5, 37, 40, 41; fifteen old figures off the tactics page (R-873), his lines and ids untouched.

## 2026-11-30, morning (the same chat): the rebuild read; documents only
- The one rebuild (run 46361709889 on main 4c43b69, his start, 1 h 22 min): every job passed, the old stages on the new code for the first time; Opus read it and ran the exporter (`reports` 5829bcf). Families' sixty held-out tests: stand-in 14 better, 25 no clear difference, 1 worse, 20 too few; win model's prices 11, 28, 1, 20: the stand-in stays (R-858). The one worse: the opening's "hand it on or keep it" at 8:00. Old kinds 3 of 13 better against 6, on 440 trained matches against 506.
- Put to him in the chat with the next steps; his answers filed (R-893): (c) in a new chat, not waiting for his marks; the old map's items go with the old kinds. The handoff rewritten for it.

## 2026-11-29, midnight, to 2026-11-30 (one chat): Fable's review of what the merge needs; R-890 to R-892; the sixth pass of words (`bundle-4` 13e7c21; no reading changes); SPEC and METHODS in place; BUNDLE 4 MERGED INTO MAIN (82b4fad)
- Opus's late readability test passes on the fifth pass's words. The merge tried on paper (main 7cd5096 with `bundle-4` 6de1048): the two known conflicts only; `docs/`, `knowledge/` and the site come out as main's; the review key, the development set and the hall labels are the same on both; main's `data/skills.json` (the pull of 29 November) moves no play.
- Found by the review: `match-report` (fae6b19) no longer merges into main cleanly (the routes line of `assets/js/app.js`, since the Mechanics tab came off): a note for Opus given to him in the chat. The Train batch's `add_batch` defaults to yes: the rebuild needs no. Leftovers named for (c) (HANDOFF "Next" 4).
- R-890 (amends R-887): he is not sure 60 s and 120 s are the right times for a card; they are chosen from a check, set out in REDESIGN.md ("Family 4") with what the third trial's files already show (the range about doubles from 90 s to 180 s; 90 s no worse than 60 s). R-891: SPEC and METHODS before the merge; the four small word faults fixed now.
- `execution.py` (`death_lines`, `_unseen_parts`): a Sum with parts the replay did not record says where the parts in the record leave him and what a save is counted against (RACK v hdm 5:20 "20 above nought", 6:15 "17 under nought: a save had to make up more than 17"); a line's reason names the health its Sum names (Men v Crew 27:20); the damage not recorded is said from the parts as said (Men v NwAy 12:06: 42). `cases.py` (`card`): "(lost to Team's cap)" (HC v Team 10:23).
- Two faults of the words found on the way and put right: a walk ending at 60 rounded said "at nought before he died" beside a Sum of 60 not recorded (BcS's 7 Monk, 2c764dac 11:16); a Sum whose walk stood at nought before the death said nothing of it (Fun's 8 Monk, 94d74d87 7:28). The first wording of the new sentence was wrong on five deaths of the full set and was replaced (notes 44, its last item).
- Checked: the development set's plays byte for byte against 6de1048 (three times, the last on the final wording), 323 Classic rows; 281 of its 1,511 deaths change in words. Every death of all 524 matches through the new words in the chat: 8,913, no error, each of the 4,939 "not told" reasons agreeing with its Sum, 8,276 Sums adding up exactly (8 a point out). No trial and no full plays file at 13e7c21 (words only).
- On main: the three games' rows (6 of 44 in new words, the same deaths and fault counts, engine 13e7c21), nine card heads from `cases.py cards` on the development set's read (the file's figures the full read's at 6de1048), the rows' `about` and the Game review's guide; both views opened in a browser.
- Found, a reading, not changed: a missed heal is judged at the monk's first chance only (hook's Ranger, 9d84b1e6 21:07); it joins the flag tally in family 4's change (REDESIGN.md).
- SPEC.md and METHODS.md: Opus's drafts checked against the branch's files, the register and the third trial's reports, brought up to R-890 (they said 1 September, 564 counted and 471 fitted) and placed; the two "[Fable: check]" points settled as "at (c)" (notes 34). `CLAUDE.md` says what SPEC describes.
- **The merge, at his word (R-892; 2026-11-30, 00:27): `bundle-4` 13e7c21 into main in one piece (82b4fad; `CLAUDE.md` and `flag_cards.json` main's), then `match-report` 5d9771f (35d1837, R-846).** Before the push, on the merged tree with main's data: every engine file the branch's, the development set's plays byte for byte the branch's, 323 Classic rows, the digest agreed, the site and the report page opened. Not tested: the Train batch's old stages on the new code. The rebuild is his to start: `add_batch` no, `tqs` no, `rebuild_forensics` no (notes 37, its last item).

## 2026-11-29, night (a new chat): the fifth pass of words, after Opus's night readability test, and a fault in the flag tally found (`bundle-4` 6de1048; no reading changes)
- The night test does not pass (three quarters clean, words only). His answers: a fifth pass; another Opus test after it; R-888 (a prot that landed and blocked nothing stays under "Success").
- The two faults the test had not checked, checked first. **A reading fault found: the following runner counted twice in the flag tally** (R-408): a flag lying on the ground has no carrier, so the player about to take it up counted as the following runner too (옷옷옷옷 v RACK 1:41: "flags level" where 옷옷옷옷 is half a flag ahead). Measured with the two-line fix on the development set: the flag lead moves on 86 of 2,628 decisions in 34 of 82 matches, no play gone or new, 5 plays change a test, 323 Classic rows pass. NOT in place (R-889, below).
- Not faults: "flags level" at 2:13 (the tally as ruled); "keeps 4" at 27:11 (the Prot is alive again from 26:54); the Prot's death under the split's seconds (the `about` says how a death is placed).
- Rows: overkill said on the Sum ("the last damage went 15 past nought (overkill)"); why a save is not told in the line's own terms (damage the replay did not record, or the parts reaching nought before he died) in place of "the sum does not balance"; a burst "against the 186 health he had as it began"; "Crew's Mesmer's Shadow Shroud was on him"; "a Blessed Light begun ..."; "the start of the damage"; the head's damage "in those 3.9 s".
- Cards: a boost a cap about to land takes away says "(lost to that cap)"; the comparison with the card he marked read "holding off (no runner out at 15 s) by ..." as "no reading" (19 of 63 cards, 18 wrong notes): the answer alone is kept now; the same 45 cards ask to be marked again.
- Checked on the development set against fd84362: the plays file the same byte for byte, 323 Classic rows, 1,431 sums adding up within 2. The three games' rows on main (44 rows, the same deaths and fault counts, 39 in new words) and the Game review's guide. 
- ENGINE_NOTES section 35: after a pass of words only, the readability test reads what is on main and no chat runs the engine for it.
- His word on the tally (R-889): the fix waits with the other readings held over until family 4, one bundled change, built on a small set of games, with a readability test of its own (REDESIGN.md, "Family 4").
- The full read at 6de1048 in the chat: 524 matches, 0 errors, the digest the same on all 524 (30,997 plays), 323 Classic rows, 8,913 deaths through the new words (8,294 sums adding up). The 63 Flag advice cards on main from it: every figure and id as before, 9 heads with "(lost to that cap)", `changed` 45 (18 in corrected words), `gone` 6. Both views opened in a browser.

## 2026-11-29, evening (a new chat): the fourth pass of words, after Opus's evening readability test (`bundle-4` fd84362; no reading changes)
- The evening test does not pass (three quarters clean; the families section whole). His answers: R-885 (Deep Wound gives back up to 100 health as it ends: the engine's sum is right), R-886 (the cards' verdict at 180 s stays as written, with no "a reading, not advice" on the card, for now; the merge is his to call after the next test), R-887 (the cards to read at 60 s and 120 s in place of 180 s at some point, possibly after the merge: a reading change, not built).
- Cards: the chance of winning with the team's chance at 0:00 beside it, the match report's own start (Men v Crew 4:01: "Crew's chance of winning 32% (16% at 0:00)"); why a card has no second look where the team had sent nobody (6); the runner named from the other team's card where the play names none (6 of 11); the `about` and the guide say what the flag tally counts and the role labels.
- The flag lead that moves with no cap (Men v Crew 4:01, -0.58 for Crew) was checked: the tally of R-408 as ruled (Men's next flag 0.48 of its run, then 0.81 with the next runner already back; Crew holding the stand throughout). No reading fault.
- Death rows: the other team's player with his team on "Enemy good play"; the sum's leftover as what the replay did not record, so the line adds up (27:20: 37 of the health he got back and 49 of the damage he took), with what Deep Wound gave back; "too fast" on a monk's own line with its seconds; "per living player of its own, per 10 s"; the rows' `about` on Deep Wound, the roles, the sum's order, overlapping situations.
- Not built (the record does not hold it): who began a cast under "Attempted, failed"; a line for a player brought back by a resurrection skill. Left, his wording: a prot that "blocked nothing" under "Success". The model page: "side" only; the rest waits for (c).
- Checked on the development set against de6fae0: plays the same byte for byte (6,933), every report file the same, 323 Classic rows, the digest on 82 matches. A full read in the chat at the pass: 524 matches, 0 errors, the digest the same on all 524 (30,997 plays), 323 Classic rows; all 8,913 deaths through the new words, every head agreeing with its lines, every sum adding up within 2.
- On main from the full read: the 63 Flag advice cards (every figure, id, `changed` (45) and `gone` (6) as before) and the three games' execution rows (44 rows, the same deaths and fault counts, 23 with new words); the Game review's two guides (`review.js`), checked in a browser.
- Fable's check of the exporter's changes (`match-report` 72a0e08, 52e354f): no fault found; its patterns still match the new words. Opus's drafts in `docs/opus/` not checked this session.

## 2026-11-29, afternoon (later): the pass of words before the merge, at his word (`bundle-4` de6fae0; no reading changes)
- The third trial held (Opus's report); the readability test after it does not pass (two thirds clean). His three answers: the pass of words first; R-883 (a death's faults are every fault line, counted the same in the rows, the engine's head and the report); R-884 (a death by one's own Death Pact Signet carries no death penalty).
- Morale against deaths was no fault of the reading: the replay's own morale record gives no penalty to 233 of 236 pact deaths on 280 stored matches (R-707). The card's morale note says it.
- Cards: the verdict says which answers each figure compares (the two best; the team's own answer against the best where it is neither); the cards file's `about` and the page's guide say what "(120 cases)" counts, that ranges are 90%, and what the main fight's numbers are (옷옷옷옷 v RACK 2:13: no fault, each main group at that second).
- Death rows: the head names every kind of fault line (Men v Crew 0:42: 4 to 6; deaths with a fault 10 to 11, as the report); the other team's player with his team on a trigger; "himself"; energy as one figure or "between"; the sum's second and "taken in the order they landed".
- Families section: "90% range", no "+0.0" beside "better", "points", the opening's tests without their list number.
- Checked on the development set against cd0fbc4: plays the same byte for byte (6,933), 323 Classic rows, the digest on 82 matches, every report file the same; 1,511 deaths through the new words; the 63 graded cards the same in substance. The three games' execution rows written again on main (words only: 40 of 44 rows); the Game review's guides brought in line (`review.js`).
- A full read in the chat at de6fae0 in place of a fourth trial: 524 matches, 0 errors, the digest the same on all 524, 323 Classic rows, 8,913 deaths through the new words. The 63 Flag advice cards written again on main from it (every figure as the third trial's; the similar-spots words only).
- Not done (a reading, not words): why Deep Wound left on him is no fault where no removal was a chance (Men v Crew 2:04). The model page's faults (3, 7) wait for (c).

## 2026-11-29, afternoon (a new chat): his five answers on the clean-up filed (R-871 to R-873); documents only
- R-871: the three document changes for cheaper reads go ahead, Opus drafting and Fable checking (a short `CLAUDE.md` with `docs/DATA_REFERENCE.md`; the register's 35 long lines; section 44 by reading). R-872: the faster runs after the rebuild. R-873: the Mechanics tab off the site, the 23 small pages as one `knowledge/mechanics.md`, the old engine's measurements off the tactics page at (c), the Model tab kept.
- The specification and the checks of each are in the notes (section 34; the faster runs in section 37). Found while writing them: the engine's comments cite six of the small pages by name (left until (c): no engine file is touched), and `knowledge/index.json` differs on the branch and is written by the engine (left alone on main until the merge).
- The handoff's own rule, at his word: every question that waits on him is written there with its number and enough words to match "3. Yes". Family 4 reviewed against the halls, rules and Guild Lord pages and the tactics page: ten decision points with no place yet put to him (REDESIGN.md, "Family 4: what it is to hold"; none ruled); found: no match since 6 September on Warrior's Isle, Isle of Wurms, Frozen Isle or Burning Isle, so four of the halls' object decisions cannot be built yet.
- His answers on the ten filed (R-874 to R-880): the answer to a turtle, footmen as a target and Isle of Solitude's teleporter as a route are added; three were covered already (the Lord push, the base res) and withdrawn; four are not added. The halls' first-minute errands are decisions (the vine seed, the flame sentinels, the repair kits); the flag's way on Isle of Jade and Imperial Isle is execution; the obelisk may become a decision. The halls page carries his new lines.
- The check of the errands on Druid's Isle: the seed is read from the first crossing of the middle of the vine bridge (75 counted matches: by 1:30 at 21 of 150 bases, ever at 65); the engine as built says nothing of the seed and names the carrier a runner or a split (notes, section 39). Nothing built; no engine file changed.
- R-882 (R-881 withdrawn, he misspoke): on Druid's Isle the flag's way (the long way, or over the vine bridge) is execution of the flag run, as on Isle of Jade and Imperial Isle; the seed stays a decision.
- His third trial was started at 13:18 (run 46294479726 at `bundle-4` 0ed4b7f); not read in this session. No engine file changed.

## 2026-11-29, midday (a new chat): the words of the second readability test; his list of R-398 gone through (R-863 to R-870)
- The second trial held (Opus read it); he ran the wiki pull (main 4e56a37: 1,235 skills, no cast time, recharge, energy or id changed; nothing for the engine).
- `bundle-4` b20a65c, words only: the cards' "What followed" (a flag whose end is after the 180 s is "still out at the end of the 180 s", with what became of it) and second look ("nobody sent by 15 s"); `_substance` reads the new words as the old.
- `review.py execution`: a situation's context from the replay over its own seconds, the whole field (the first play's record held its runners only: Men v Crew's opening "Men 82, Crew 17" was two of Men and one of Crew); kills by the death; `faults` = the fault lines. `execution.py`: "more than the N health he had".
- `learning.py` families: the floor under "too few to call", Denning named, a family's count against its tests', a flag in hand held, the old kinds in the section's own words.
- Checked on the development set against cf2e024: the plays file identical to the last record (6,933 plays), 323 Classic rows pass, the digest holds, every report file the same; the same cards and rows ask to be marked again as before.
- R-863 to R-865 filed from Opus's notes (R-283 withdrawn, R-215 kept, R-254 closed; the counting line to 6 September; the archive branch). R-866 to R-870, his answers today: three early games kept as tests only; the held flag cards and the failing execution kinds wait, with a step (REDESIGN.md, "What waits, and when each is taken up"); an even 6 v 6 waits for family 4; a flag held at home stands; the register's review is Claude's to judge.
- The register's review (R-398 item 2): every ruling no other page cites is named once in DEFINITIONS.md with where it stands (223: his GvG knowledge on the tactics page, which matches count, the old engine's rules until (c), process, closed, twenty definitions still to write under their topics).
- `bundle-4` 0ed4b7f, at his word: the counting line at 6 September with three early games kept as tests only (`common.TESTS_ONLY`, `read_ids`, `counted`): 521 count, 524 are read, 475 trained are left. Development set: plays identical on all 82, 323 Classic rows pass, every report ran on 79 matches. Both commits pushed.
- Next: his third trial (Trial = yes); Opus reads it; the merge at his word. His three clean-up questions (reads, speed, the Mechanics tab) answered with proposals, none built.

## 2026-11-29, after 01:00 (a new chat): R-860 and R-861 filed; his two reading changes built on `bundle-4` (development set)
- His word on Claude's readings R-811 to R-849 filed: all stand but two (R-860 amends R-823, R-861 amends R-837); EXECUTION.md rules 53 and 66 replaced.
- `execution.py` (`death_rulings`): on a death a monk's missed Deep Wound removal is listed only where it, with what its skill heals, would have saved him; each removal alone; one not told stays and says so; what goes is kept in `short`. The attempts' own records and the line on a survived spike are untouched.
- `prot_would(dw_off=True)`, `removal_saves`: a removal that is a prot (Life Sheath, 48 of the set's 213 removals) is read with what the prot stops and heals and with its Divine Favor, the Deep Wound off as it lands.
- `thrown`: `THROWN_DMG` 300 (a kill attempt stays 400 landed); read at its heaviest 3 s, the heaviest taken first and no two at one player inside 6 s (in the order of time the lower line cut 368 of 1,196 spikes short).
- The development set against 42400c7: no play or moment moves (the plays digest holds), 323 Classic rows pass, every report and gate of `families.sh` ran. Thrown 1,196 to 2,825; into Aegis 64 to 168; section J's rows all pass (Aegis during a spike -19.1, 10/10; a block -6.5, 9/10). Deaths: 5 of 213 removals go, 2 deaths lose the line, 60 not told stay; BcS v hook 25:03 Life Sheath now saves.
- The first trial as the full run finished (run 46230542465, 42400c7, every gate held; Opus read it: no failures). At his word ("Proceed to push") `bundle-4` 54c56b5 (the two changes) and bb9116d (the first trial's report files and digest from `trial-output`, which Opus had not yet put on; its `site/` files left). R-862: a removal not told stays listed.
- Next: his second trial with "Trial" = yes; Opus reads it and takes its files.

## 2026-11-28, late night, to 2026-11-29 (one chat): the trial read; R-859; the last bundled change before the merge on `bundle-4` (42400c7); a trial made the full run
- The trial he started (run 46221885494, f563834, 42 minutes): every gate held on GitHub's machine; twelve of seventeen report files differ from the branch's in the far digits of fractions only (largest 1.1e-10 of a value; measured once the storage host was allowed). `tools/golden/reports_differ.py` says it in a trial's own summary from now on.
- `.github/workflows/pages_off.py`: both workflows remove the seven knowledge pages taken off main before they commit; no engine file changes. The merge tried on paper: one conflict, `CLAUDE.md` (main's is kept).
- The one review of Opus's exporter (`match-report` 2f68d33): sound, no blank from the cards' sentences; six changes for Opus (HANDOFF "For Opus").
- Found in that review and fixed at his word (R-859): the deaths recorded as a match ends were read as deaths of the game when four or fewer of the losing team were alive (687 of 10,179 deaths, 291 of 562 matches). `Moments.over` is now read from the replay's own result (ENGINE_NOTES section 20). Development set: 471 of 6,937 plays move, 4 go, 108 of 1,619 deaths go, 2 real deaths come back.
- `execution.py`: the sum of a death starts at his last sample before the first hit (a first hit at a sample's own tenth was left out; head and sum gave two health figures): Men v Crew 2:04 balances. Development set: 479 of 1,511 death records move, the list of faults in 4. `jobs.py`: `flags_up_after` on a flag play, for the match report.
- Words (the readability test): the cards' units and `verdict_second` (his marked cards not read as changed by the words alone); the families section says what the advice was; the model page's runner classes, the Lord damage node's side, footmen a reaction; the Execution view's situation line and its help text (`review.js`, main); a late cast said once. The rest of the model page waits for (c).
- Opus's two proposals reviewed and built (42400c7): a trial is the full run (`tools/golden/trial_output.sh`: the win chance, main's cards and rows, kept with the report files on the branch `trial-output`; the trial's choice "new readings" makes the digest again); the two per-match stages of the Train batch on sixteen machines. Not yet run on GitHub.
- Checked at each step on the development set (the plays compared; 323 Classic rows pass). The branch `match-over` is spent (the chat's proxy refuses to delete a branch: his to delete).
- Next: he starts a trial with "new readings"; an Opus chat reads `trial-output` (no run), makes the exporter's changes and the readability test; his list of R-398; the merge at his word.

## 2026-11-28, night (a new chat): R-857 and R-858 filed; Fable's part of the close built and tried on `bundle-4` (f563834)
- His two answers filed: R-857 (a trial of the new families job alone on GitHub from `bundle-4` before the merge; he starts it), R-858 (the families priced both ways at the one rebuild, the win model's prices kept if their tests are no worse; a technical choice, Claude's to settle, not to be put to him again as a question).
- `tools/golden/families.sh` (new, outside the engine folder): the families job's commands in one file for the workflow and a chat: `moments.py all`, the gates (no errors, the review key, the truths, the digest), the seventeen `cases.py` reports, `families_run.json`; `model` reads the five families with a held-out test again on the win model's prices.
- `train-batch.yml` (branch): the jobs `families` (beside the shards) and `families_model` (after prepare), the win model's held-out chance every 5 s from `prepare` (`cases.py winmodel-series`, an artifact), both carried into `finish`; the `trial` input runs `families` alone from the chosen branch and commits nothing.
- `learning.py`: the section "The new families beside the old kinds" (the run's gates, sixty held-out tests in five families, both prices where both were read, the old kinds beside `advice_test_before.json`: 6 of 13 clear at batch 17); `learning.py families` prints it alone.
- `cases.py`: one function prices a decision (`priced`); `--prices model [--series <file>]` reads the win model's chance at the decision's own second in the stand-in's place; a match with no held-out model keeps the stand-in and the run says how many.
- No reading moved: the measurement key is unchanged (7cd7dbb657bc); twelve priced reports byte for byte the same on the development set, old file against new; the script on every counted match (84 minutes): 564 matches, no errors, 33,106 plays, 323 Classic rows pass, 15 truths hold, the digest the same, all seventeen report files those of 130e76f.
- The win model's prices tried with main's cache (the old code's models: plumbing only, nothing kept): the series agrees with `WPModel.explain`; the sixty tests read 8 better, 33 no clear difference, 4 worse, 15 too few, against the stand-in's 14, 32, 0, 14.
- Found: the new code fits the win model on 471 of the 506 trained matches (35 henchman games out, R-477), so 93 of the 564 counted matches have no held-out win model (the notes had said 58), and the rebuild reads the old kinds on 471 where "before" read 506.
- Next: he starts the trial; Opus's part (SPEC, METHODS, the readability test) can begin; his list of R-398; the merge at his word.

## 2026-11-28, evening (a new chat): R-852 to R-855 filed; the last bundled change built; a full run at 04310c3; the cards written again; the close begun
- His four answers filed: R-852 (the flag cards written again once, no marking round), R-853 (what counts as let through: his four points), R-854 (a player gone back before his team's flag is in is the second runner of a double run: R-472, R-485 and R-547 stand), R-855 (Fable's part of the close in this chat, then word to him for Opus's).
- `bundle-4` 04310c3, one bundled change. Shadow Shroud into `BY_NAME`, said on a death as the attack's good play with who cast it. A new ruled kind of the attack's, `let through`: a prot or heal for the target on the list that landed on a spike with an interrupt ready, in reach and with time to react; listed on the spike that did not kill.
- The runner gone before his team's flag is in, at three roots: `run_starts` never reads a set-off before a capture of the runner's own (hold v RACK 2:16: the capture was on no carry); `_flag_rows` tells a double run from the second player's going back, whatever the flag record's form; `flag_plays` tells the play from that second (`clock.before_cap`), keeps a double run from its start as one run (HC v cope 0:30, Classic) and gives no decision where the next runner went before theirs set off.
- Development set: 323 Classic rows pass; only flag plays move (67 gone, 69 new, 85 changed of 6,935); our double runs 57 to 133, stays 364 to 314.
- Full run at 04310c3 (25 minutes) with every report (about an hour): 564 matches, no errors, 33,106 plays; every truth holds; nothing newly reads backwards. Let through: a prot or heal stopped 37.6% killed of 295 spikes against 16.9% of 545 let through, +12.2 (+6.7 to +16.7), 9/10: it passes on its own. The digest made again (130e76f).
- Flags on it: 5,269 flag plays, 228 told before the cap; run again, the double runs told as such, read 15 s on: +2.0 at 90 s and +3.3 at 180 s on unseen matches (were no clear difference); the answer to their run at 90 s on no longer clear (+0.6, was +1.5).
- The Flag advice cards written again (main's `flag_cards.json`, 63 cards): by today's change 4 told differently and 2 gone of the 53 the old engine could write; against his marks of 22 November 40 of 55 carry `changed`, 6 `gone`. Main's `execution_rows.json` again: four rows gain a Shadow Shroud line.
- The close begun: `ask.py` rewired to the new engine (R-845; `bundle-4` 5db24a4). The win chance file of the run sent to him for Opus's exporter.
- R-856 filed (no minimum lead for a second runner; run again's gain noted as a reading; the readings of R-853 and R-854 confirmed). The approach to the rest of Fable's part of the close set out to him (ENGINE_NOTES section 37): the `families` job and the report section for the one rebuild, the win model's prices beside the stand-in, the old kinds retired only after the rebuild is read; two questions put to him. Opus started on the match report and the pages.

## 2026-11-28, later (a new chat): R-843 to R-851 filed; balling reads Invoke Lightning; a full run at 4d3866c
- Rulings filed: R-843 (no blind tests), R-844 (REDESIGN's step 3 dropped: each family's own card, the match report is the match review), R-845 (`ask.py` rewired at the close), R-846 (the match report with the close's merge, before or with the first Train batch), all from `docs/OPUS.md`; R-847 (balling reads Invoke Lightning, his word to build it). R-274, R-284 and R-800 marked; REDESIGN.md amended.
- Measured on the development set: the record sets the hits of Invoke Lightning and Chain Lightning on their other foes half a second apart each (314 at 0.4 to 0.6 s, 111 at 0.9 to 1.1 s), every other area skill in the target's own tenth.
- `bundle-4` 4d3866c: `balling` reads a cast whose text strikes "up to N other foes" at each step (`CHAIN_STEP_S`); `BALL_S` unchanged. Development set against the run before: only `balled` and each play's places in it differ (1,838 rows to 2,164).
- `cases.py attempts`, section I: a part landing after the first big hit is set against the attempts whose target was still alive when it landed (`_x3_diff_alive`); the old figure kept beside it.
- Full run at 4d3866c (Fable, in the chat): 564 matches, no errors, the digest agrees on all 564, 323 Classic rows pass; balling 11,947 rows (Invoke Lightning 1,127, Chain Lightning 451). Section I no longer reads backwards: the strip at 3 s or later +9.4 (was -6.2), the interrupt on his monks at 1.5 to 3 s +8.0 (was -5.1) and later +1.5 (was -22.0). `attempts_cases.json` on `bundle-4` 16935c2.
- Main's `execution_rows.json` written again: the same row for row, its engine stamp alone moved.
- His answers filed: R-848 (a kind that fails its check waits until family 4; a wrong reading, one that reads backwards and a ruling by name never wait), R-849 (Shadow Shroud kept by name), R-850 (a prot or heal let through with an interrupt ready is the attack's fault, by name), R-851 (execution marking done for now). R-849 and R-850 are not built yet.
- Found, not fixed: `cases.py cards` stops on hold v RACK 2:16, a runner who set off before his team's flag went in told as answering that cap (62 flag plays of 5,252 on the 564). The approach to the next bundled change and the close set out to him; his answers come first.

## 2026-11-28, afternoon (a new chat): R-839 to R-842 filed and built; a full run wanted at f7165b1
- Rulings filed: R-839 (a strip dealing no damage counts during a spike where it takes a prot or heal), R-840 (a damaging strip that took neither is damage like any other, no strip), R-841 (the spike thrown said on the play's row), R-842 (the strip before the first big hit on a spike and a monk down as the spike lands kept by name; the bar stays 9 of 10; a strip before a burst not kept). R-835's broken sentence: nothing to add.
- `bundle-4` f7165b1, one bundled change: `strip_effective` by what the strip took; `BY_NAME` and its line in `cases.py attempts` section H; `record` and `say_faults` say the spikes thrown on the play's row; `thrown` keeps `died` and section J sets Aegis against targets still alive; `good` on a pressure attempt and on a death by pressure.
- A slip of 59c47b0 put right: a loose `else` in `deaths` read most deaths twice, which is what moved the order of the casts in "Success:"; `landed_casts` now gives them in the order cast.
- Development set: plays and moments identical to the run before and to the digest, 323 Classic rows pass. 64 spikes and 117 bursts lose the strip, 40 spikes gain it; 80 deaths gain "Enemy good play:"; 67 rows change in the order of casts alone.
- Main's `execution_rows.json` written again from f7165b1 (eight rows: seven in the order of casts, one gains "Enemy good play:"; written over rows he marked, said to him).
- No full run yet: the strip's checks, the rows kept by name and section J are to be read on it.

## 2026-11-28, midday (the same chat): R-835 to R-838 filed; the strip that matters, the attack's good play on their monks, the spike thrown and Aegis built
- Rulings filed: R-835 (his definition of a strip that matters, on a spike and on a burst), R-836 (a monk's prot or heal stopped and a monk knocked down are the attack's good play; the knockdown casting or not), R-837 (Aegis built from the spike thrown), R-838 (Shadow Shroud stays context, read again with more matches).
- `bundle-4` 59c47b0, one bundled change: `strip.rows` and `strip_effective`; `good` and `down_by`, said as "Enemy good play:" on a death; `execution.thrown` (every spike thrown, whatever landed), `say_thrown`, `execution.py thrown`; `cases.py attempts` sections G (the strip's own row), H and J.
- Fable's full run at it (30 min): plays and moments identical to the digest on all 564; 323 Classic rows pass on the development set. `attempts_cases.json` from it.
- The strip: before the first big hit +5.8 (+2.1 to +9.4), 7/10 (spikes +9.4, 8/10). During the spike, against an enchantment that landed and stayed: spikes +8.3, bursts +3.7, both 9/10; a strip dealing no damage +14.5. Against the wrong like it had read nought and backwards.
- Their monks: a prot or heal for the target stopped +10.0, 10/10; a monk in reach down as the spike lands +8.1, 7/10.
- The spike thrown: 6,478 in 508 matches. Aegis coming during it: 347, 1.7% died against 22.4% of plain spikes whose target was still alive then; 315 spells stopped on Aegis. A block at its start -10.3, 10/10. The raw record checked first: a spell on a player under Aegis is a cast that stops (46 of 56 against 13 of 320).
- Main's `execution_rows.json` written again from 59c47b0: four rows gained an "Enemy good play" line; five changed only in the order of casts in a line (found: the order is not the same from run to run).

## 2026-11-28, late morning (the same chat): R-831 to R-834 filed and built; why the strip, their monks, Shadow Shroud and spell immunity fail
- Rulings filed: R-831 (a block said only where more than a third of the spike is attacks, his cut-off), R-832 (Frenzied Defense a fault only where spells landed), R-833 (a dying monk's own spell lost to Shame is a Trigger Fault on his row: as built), R-834 (too deep and monk following paused: kept on the records, said nowhere, no work).
- `bundle-4` 9ff24ab, one bundled change: `into_block`, `stance_words` and a blocking stance's `spells`, `POSITIONS_PAUSED`; `cases.py attempts` section H gains evidence rows. Development set: plays and moments identical to the digest, 323 Classic rows pass; a block line on 305 spikes (389); 9 of 10 Frenzied Defense rows still faults.
- Main's `execution_rows.json` written again from 9ff24ab (four rows lost a Positioning line; written over rows he marked).
- The strip (+0.1): the test left out 395 strips that left no prot and held level a count the strip had lowered. Before the first big hit +6.8 (+2.8 to +11.0), 7/10; in the 1.5 s after it +0.3; a prot lands again after 60% of strips.
- Pressure on their monks (-1.1): an interrupt cannot land where the monks cast nothing (4,582 spikes, 63.2% killed). A prot or heal for the target interrupted +10.0, 10/10; a monk knocked down +6.0, 10/10.
- Shadow Shroud: +10.1 (+5.5 to +15.6), 8/10 against the same teams' other spikes with no prots held level; 38 teams, too few for the groups bar. Spell immunity: all Aegis; 41 attempts against 7,065 casts: a spike Aegis stops is no attempt.
- Put to him: the strip's "or during it" (R-729), their monks as good play and as a fault, the spike thrown for Aegis.

## 2026-11-28, morning (a new chat): the full run at 90223ed read; a block and the stance pass once their tests are set right
- Opus's full run at 90223ed read (plays and moments identical on all 564; the interrupt on spikes passes, 168 taken, -16.1, 10/10). Fable ran its own full run at the same engine (29 min, two workers; identical to the digest) to find why a block read backwards and the stance failed.
- A block: the situation the test holds level counted the block itself among the prots on him, so Guardian was set against Spirit Bond and Shielding Hands, not against no block. Left out of the count: 22.1% killed against 33.8%, -5.2 (-6.8 to -3.5), 10/10. Nothing where a third or less of the spike is attacks (-0.9), -8.5 where two thirds or more.
- The stance: a warrior in Frenzy was set against every player who is no monk. Against the same players in the same matches out of a stance: 24.1% against 19.1%, +11.8 (+7.0 to +17.1), 10/10. Of 68 deaths with one up the skill's own share was 100 or more on 48.
- `bundle-4` d019748: `cases.py` (section H: `leave`, `same`, the plain test's figure kept beside each) and `attempts_cases.json` made again; only the stance, block and immunity rows differ. No engine reading changed.
- Tried the same way and left alone: too deep and monk following (not steady). Put to him: a block against a spike mostly of spells; Frenzied Defense on a monk.

## 2026-11-28, after midnight (a new chat): his marks of RACK v hdm and Men v NwAy actioned; R-822 to R-830 filed
- His marks read and filed in the review key (set x1, his words): RACK v hdm 10 of 10 deaths (7 correct, 2 partly, 1 incorrect), Men v NwAy 12 of 21 (7, 3, 2).
- `bundle-4` 805b894, one bundled change (ENGINE_NOTES section 44, last item): cast times from the tag file where the skill data has none (Shield Guardian 1.5 s); a heal that comes as its enchantment ends counted only inside the window, and counted in what a cast that landed gave (Patient Spirit's 114); a spell lost to Shame told from the interrupt record; Deep Wound left in the form of the other missed chances, with whether its removal would have saved him; what a prot that landed stopped or blocked (Aura of Faith by its own rule).
- The sentences: no ruling numbers; "Trigger Fault:", "Positioning:", "Context:", each on its own line; a burst's head with the damage inside 3 s; successes one line a player.
- Each new join checked against the raw record or gvg.report's recaps first (R-707): Shield Guardian's casts, Patient Spirit's heal 2 s after the cast, the end heals against the recaps, Shame in the interrupt record (126 of 126 the hex told, and 47 more).
- Development set (82 matches): plays and moments identical to the digest of ccd0a55, 323 Classic rows pass. A prot fault on 413 deaths (455), a heal 354 (358), an interrupt 147, Deep Wound 159; too fast 67 (57); Shame rows 173 (126).
- Main's `execution_rows.json` written again from 805b894 (46 deaths); the rows of all three games are written over ones he marked (29 of them changed in words); his marks keep the text he saw.
- Put to him and ruled the same night: R-828 (on a death a prot or heal a team mate landed excuses no other monk, amending R-715), R-829 (the front line stays the most forward team mate who is no backline monk), R-830 (a spell lost to Shame is a fault only where the monk could have cancelled with 0.2 s to react).
- `bundle-4` 90223ed (R-828, R-830): plays and moments identical again, 323 Classic rows pass; only the deaths and the trigger rows differ from 805b894. A prot line on 512 deaths (413), a heal line on 390 (354); Shame faults 142 of 173. The rows written again (17 changed; three he had marked correct gain a line); the page's guide line on a team mate's cast changed.
- Full run wanted from Opus at 90223ed (HANDOFF "Next").

## 2026-11-27, late night (a new chat): his marks of Men v Crew actioned; R-811 to R-820 filed
- His 15 marks on Men v Crew (Execution view) read and filed in the review key (set x1, his words); rulings R-811 to R-820 from them and from the chat.
- `bundle-4` c477e8c, one bundled change (ENGINE_NOTES section 44, last item): prots listed only where they would have saved, heals the same on spikes; Divine Favor only with a heal of the skill's own; Shield Guardian not counted under Shadow Shroud; the other disables; arrow flight 0.2 s; no monk in range and too fast before the hexes; one interrupt of a player on one spike; strips, area damage before a burst and the shield on a death; the sentences in the match report's wording.
- Development set (82 matches): plays and moments identical to the digest of ccd0a55, 323 Classic rows pass. A prot fault on 455 deaths (524), a heal 358 (368), an interrupt 147 (155).
- Main's `execution_rows.json` written again from c477e8c (Men v Crew, RACK v hdm, Men v NwAy: 46 deaths). Men v Crew's rows are written over the ones he marked; his marks keep the text he saw.
- Opus's full run at ccd0a55 read (the interrupt on spikes fails one group short; a block reads backwards; stance fails): superseded by this change, to be read again on the next run.
- Found, not built: balling misses Invoke Lightning's hits on its other targets (the record sets them half a second apart).
- R-821 (`bundle-4` 92de38e, words only): a cast begun too late reads "Late Heal:" or "Late Prot:"; the rows written again from the same run's records (6 late heals in the three games).

## 2026-11-27, night (a new chat): both Opus chats reviewed; R-805 to R-810 filed; the bundled change, the match report's readings and the sentences built
- Reviewed: Opus's full run at f2b8796 (its report matches the pushed files; data files only) and the site merge 4c54818 to 2fdf15e (every page loads; the guild page overflows at phone width, the "Most played full lineups" block). R-799 and R-800 were already filed.
- Rulings filed: R-805 (the interrupt on a spike skill is a fault on a spike only, never on a burst on a hurt player), R-806 (should have kited withdrawn), R-807 (standing in area damage set aside), R-808 (a monk past his front line told only where he followed a too-deep player), R-809 (an attacker on another target dropped), R-810 (the order: the bundle, the match report's readings, the sentences, one full run by Opus, the close).
- `bundle-4` 0a8cca9, one bundled change: cut-offs from the 564 matches (too deep 1,000, monk following 450); the three readings out; spikes and bursts told apart; a disabled skill is not ready, no enchantment under Shadow Shroud, no spell under Shame (`Forensics.disabled`, `barred`); on every attempt the set held, Shadow Shroud, his monks stopped, what landed; on every death what each missed prot, heal and interrupt would have done and the latest start that still saves him (`saves`); `death_lines` in the match report's wording.
- `cases.py`: the stage 3 and 4 kinds checked once in the engine's own report (attempts, section H); `winchance` (the win chance every 10 s, at 0:00 and each death's change, from `Moments.position_series`); the positions report without the two kinds.
- `moments.py all`: a match at a time to disk, taken up where it stopped, a dead worker stops it aloud; `tools/golden/digest.py` and `data/model/plays_digest.json` (ccd0a55) so a run is compared without reading the old commit again.
- Development set (82 matches): 6,935 plays and 5,420 records identical to f2b8796, 323 Classic rows pass. Deaths by damage inside 3 s: 344 spikes, 596 bursts; an interrupt fault on 155 deaths (371); a prot fault 524 (539), a heal fault 368 (389); too deep 195 (158); 66 chances barred by a hex, 40 disabled; Shadow Shroud on 25 deaths.
- Main's `execution_rows.json` written again from 0a8cca9 (Men v Crew, RACK v hdm, Men v NwAy: 46 deaths; no mark of his exists yet). The Next MAT tile's source noted in CLAUDE.md.
- Full run wanted from Opus at ccd0a55 (HANDOFF "Next"). Put to Denning: whether Shield Guardian lands on a player under Shadow Shroud.

## 2026-11-27, evening (a new chat): R-803 and R-804 filed; stage 5 of the catalogue built (the readings from positions)
- Rulings filed: R-803 (standing in area damage is a fault from the third hit; a knockdown or snare is context) and R-804 (Claude's readings of too deep, monk following, the snared frontline, should have kited and Flail's reach confirmed).
- `bundle-4` f2b8796, one bundled change: `execution.positions` (Flail lock, standing in area damage, should have kited: rows on the play, R-745), `position_parts` (on every kill attempt and death: `place`, `followed`, `stood`, `snared`, `crits_moving`), `cases.py positions` (the cut-offs from the data, each kind checked once).
- Cut-offs by the rule (the one distance that best tells the attempts that kill from those that do not): too deep 1,200 past his own front line (47.6% killed at or past it, 22.4% short), the monk in monk following 400 (50.8%, 24.4%); melee reach 250.
- Development set (82 matches): 6,935 plays identical to 6ebb141, 323 Classic rows pass, no record differs but the new keys. 163 Flail locks (840 s, 5 matches), 44 area rows (Symbol of Wrath 35), 878 should-have-kited rows; 158 of 1,619 deaths too deep, 108 of them with no prot or heal fault; 71 attempts on a monk who followed; 305 attempts with the attack's frontline snared.
- Checked once on the set: too deep +5.2 points like with like (-0.2 to +10.2), fails, so a why and no fault yet; monk following fails; should have kited reads backwards (-9.4; 19.6% killed with it, 29.8% without): put to him (R-744); the snared frontline passes as a why.
- Found on the way: gvg.report's recaps put a smiter's other spells under Symbol of Wrath, so they cannot check the area join (checked on the raw rows: 40 or 42 a second at the cast's end plus 1, 2, 3 s).
- No full run: wanted from Opus at f2b8796 (HANDOFF "Next"). Put to Denning: should have kited as it reads; a monk past his own front line as a why of its own.

## 2026-11-27, late afternoon (a new chat): R-794 to R-802 filed; a monk's own chance on himself; taken means landed; too late
- Rulings filed: R-794 (a block stays at the average attack), R-795 ("would he have lived" stays literal), R-796 (a monk's own prot or heal on himself is a chance), R-797 (taken only if it landed before the death; amends R-715), R-798 (Divine Favor's heal stays counted), and from an Opus chat R-799 (family 5 dropped) and R-800 (the one-click match report planned after step 3; REDESIGN.md).
- Found on his question about Men v Crew 4:05: a monk's distance to himself, nought, was read as unknown, so no monk's own skill on himself was ever a chance; the Prot's own Spirit Bond, 0.45 s after the first big hit, was the answer there, not the 8 Monk's Guardian.
- `bundle-4` 3111449, one bundled change: `Forensics.chances` reads the dying monk himself (`self`, `can_self`); `outcome`, `landed`, `taken_in_time(.., end)`, `begun`; `chance_tests` and X3's `taken` want a finished cast; `prot_would` counts Divine Favor on a monk's own cast; a death's `begun` and its sentence.
- Development set (82 matches): 6,935 plays identical to 97bac17, 323 Classic rows pass. Deaths with a prot fault 525 (387), a heal fault 344 (245); 209 deaths carry a row on the dying monk himself; 192 have a cast begun that never landed. Spikes killed 15.3% where a prot landed, 50.5% where it was missed (19.1% and 47.5% before).
- No full run: Opus's run at 97bac17 does not hold the change; prot, heal and the Deep Wound left are read again at stage 5's full run.
- His answers the same hour: R-801 (the reaction stays 200 ms) and R-802 (a prot or heal that came too late is its caster's fault where he had an earlier moment). `bundle-4` 6ebb141: `chances(.., died)`, `too_late`; 99 rows on 87 deaths; deaths with a prot fault 539, a heal fault 389; plays identical, 323 Classic rows pass.

## 2026-11-27, afternoon (a new chat): his answers filed (R-785 to R-793); what a missed prot would have stopped, built
- Rulings filed: R-785 (the prot plan approved), R-786 (the burst stays at two thirds and 200), R-787 (balling by adjacent, nearby and in-the-area casts), R-788 (Aggressive Refrain is context), R-789 (a cast caught is a fault only at a death; elsewhere context, every player counted), R-790 (a monk under R-711's pressure is not available), R-791 (the rule for each prot, and the five recommendations), R-792 and R-793 (Claude's readings of R-746, R-787, R-789 and R-790 confirmed).
- `bundle-4` 97bac17, one bundled change: `Forensics.hits_on` (the rows of one source on a player in one tenth are one hit, told as an attack, a spell or neither; within 10 points of gvg.report's recaps on 77% of 2,056); `forensics.PROT_RULES` and `is_prot` (Aegis, Life Sheath, Aura of Faith, Spell Breaker, Shield Guardian in; Spirit Bond a prot, no longer a heal); `execution.prot_would` (the sum walked again with the prot on him: stopped, healed, would he have lived).
- With it: a monk with 250 or more on him in 2 s is not available (9 rows); a nearby cast that hits two is balling (1,065 more: Energy Surge 795, Lamentation 266); casts caught are every player's as context (3,555; `caught_by_player`) and a fault only inside the kill attempt of a death (114 on 113 deaths).
- Found on the way: an attack skill is a cast in the record and starts no attack, and its added damage is a row of its own; 1,847 of the 2,716 old missed heals were Spirit Bond alone; a third of the monks have no Protection Prayers rank in gvg.report's record (the usual rank is read, and said).
- Development set (82 matches): 6,935 plays identical to f93fd2c, 323 Classic rows pass. Deaths with a prot fault 387 (426), a heal fault 245 (337); on 251 of the 286 told a missed prot would have outlasted what landed. No full run (R-766).
- Put to Denning: a block by the attacker's average attack or on the hits that landed; whether "would he have lived" wants a margin; Divine Favor's heal with a missed Monk prot.

## 2026-11-27, midday (a new chat): his answers on stage 4 built; stage 3 of the catalogue built with the tag file (R-769 to R-784)
- Rulings filed: R-769 to R-778 (his review of the stage 3 tags, as the tag file lists them) and R-779 to R-784 (his answers to the six questions of stage 4).
- `bundle-4` 25047ff: the pressure line at 225 (R-779); a burst that takes most of a player's health is a spike (R-780: two thirds and 200 or more, from the data); the even 7v7's row (R-781); pact kills and no fault where nothing landed (R-783).
- `bundle-4` 116ef1a, stage 3: the tags read (interrupt reach and on demand, strips on demand, removals, untagged skills listed); triggers walked into (Bull's Strike, Harrier's Grasp, Empathy, Backfire, Shame, Diversion, Clumsiness, Ineptitude, Daze left on a monk); balling; on every kill attempt the target's damage-raising skills, Deep Wound left on him, what a spike went into, Deep Wound against the first big hit, an attacker on another player. Each join checked against the raw record first (R-707).
- Corrected the same session (`bundle-4` f93fd2c): Death Pact Signet kills its caster, not the player it resurrects; found on 옷옷옷옷 v cope 4:34. 37 of the 111 deaths with nothing landed are pact kills.
- Found on the way: `Forensics.sdata` missed eleven skills the replays spell without punctuation (2% of casts); a hex's own damage is told by its amounts and makes no burst; the engine's test of what is a prot misses Aegis and seven more (left for R-784's build).
- Development set (82 matches): 6,935 plays identical, 323 Classic rows pass. 1,034 spikes of 400 and 1,944 bursts; 1,707 pressure attempts; 54 pact kills; 877 trigger rows; 773 times balled by adjacent damage. No full run (R-766).
- Put to Denning: the plan for what a missed prot would have stopped (R-784); whether a cast that reaches nearby foes is balling; Aggressive Refrain; the burst's share and floor; the earlier open items.

## 2026-11-27, afternoon (a new chat): stage 4 of the catalogue built (the ledger, the pressure attempt, question 3, the even 8v8)
- `bundle-4` (c43c85a, on the tag file's d345505 from the other chat: 608 skills). The ledger: every kill attempt, death and failed spike carries the sum as amounts (health at the start in points, what landed by kind, what was healed as it landed, the end, what the parts leave over; what was stopped from gvg.report's recap), and each missed chance what a cast of that skill gave that player this match (R-734).
- Found on the way: health in points is the weapon set in hand plus 4.8 a point of morale less Deep Wound (within a point of gvg.report's recaps at 84%); healing rows are heals as cast, so what landed is read by walking hits and heals in order; Deep Wound gives its health back as it ends. The sum then balances within 60 points on 88% of spikes.
- The pressure attempt beside the spike (R-741, R-749): at or under 175 health for 1 s or longer with 90 landed in 3 s, hits and degen; the cut-offs from the data by Claude's rule (as dangerous as a spike: 34.9% dead within 8 s against a spike's 33.3%), `cases.py pressure`, kept in `data/model/pressure_cases.json`. It reads the deaths with no spike; the heaviest 2 s is gone.
- Question 3 on every play to kill and every numbers advantage, attempt by attempt, the enemy's credit apart (R-732, R-733). The even 8v8's execution-only rows (R-731): all sixteen in one fight, no stand-off, 12 s or longer, the seconds no play covers.
- Development set (82 matches): 6,935 plays identical, 323 Classic rows pass. 1,778 pressure attempts (612 of the 1,601 of their own killed); of 1,619 deaths 344 by spike, 613 kept in danger, 662 neither (a hurt player finished inside a second under the line); 74 even 8v8 rows in 32 matches; of 2,166 plays with the job to kill, 664 made a kill attempt. No full run (R-766).
- Put to Denning: the pressure line; whether a burst that takes most of a hurt player's health is a spike; "8v8" to the letter; a job to kill with no attempt made; deaths with nothing landed in the record. Main: ENGINE_NOTES section 44, `docs/EXECUTION.md` (stage 4 built, the limits), DEFINITIONS, the handoff.

## 2026-11-27, morning (a new chat): the skill audit filed and checked; stage 1 of the catalogue finished (R-753 to R-768)
- Filed on main: his twelve rulings from the review of the skill tags (R-753 to R-764: cuts healing and stops disables as parts of the sum, expiring faster as removing, "more energy" as a trigger, the punishing hexes, the skills that are not interrupts, speed boosts, resurrection and energy skills as context, the eight 1.5 s casts); the audit's scope and the wiki sync left for later (R-765); the order 1's remainder, 4, 3 with one full run for stages 1 to 4 and stage 5's own (R-766). EXECUTION.md, DEFINITIONS.md and the handoff follow.
- The tag file (`bundle-4` 37f10b4, made in another chat) checked against the skill data, the bars and the catalogue (ENGINE_NOTES section 44): ids, names, cast times, scope and vocabulary hold; Twisting Fangs lacks "cuts healing"; the reach of interrupts agrees with the engine and catches Disrupting Chop. The path stands. Wanted before stage 3 reads it: who each skill lands on, a mark for damage-raising stances, R-738's snares marked, seven skills the catalogue names. Put to him.
- Ruled the same morning: the skills to tag beyond the 577 and the additions to the file, made in the other chat (R-767); Primal Rage read as Frenzy, Healing Signet's armour penalty context (R-768). The tag file's commit made again (da11306) with Twisting Fangs corrected.
- `bundle-4` (4af6a49): stage 1's remainder. Every spike that did not kill is listed with the strip missed (a fault by his ruling, the check beside it; a strip in time as good play); casting into a ready interrupt counts only a backline monk's listed skill stopped by an interrupt ready when the cast began, and is listed on the play's row; a strip is told from the reviewed tags (a Dervish spending his own enchantment is none).
- Development set: 6,935 plays identical, 323 Classic rows pass; 690 failed spikes, a strip missed at 7 (in time at 47); 1,375 casts caught, 13 a match. No full run (R-766).

## 2026-11-25, midday (a new chat): the execution catalogue reviewed, filed and begun (R-716 to R-752)
- The catalogue of every why of a kill or a death, worked through by Denning in another chat, reviewed against the skill data, the replays and the branch: corrections of fact (an attack skill lands halfway through its swing; damage rows carry no skill; no block or miss is recorded per attack; 41 skills lack a cast time), three whys added, five points ruled.
- Main: `docs/EXECUTION.md` (the catalogue as amended: the rules, sections A to D, the skills worth interrupting, the limits of the data, the order of work in five stages); RULINGS R-716 to R-743 (his 28 standing rules) and R-744 to R-752 (his answers); DEFINITIONS "Execution"; REDESIGN's stage table; CLAUDE.md's document list.
- Ruled: a fault he names stands whatever the check shows (R-744); play-level faults always listed (R-745); Bull's knockdown and Harrier's Cripple faults, kiting otherwise none, should have kited a fault (R-746); a monk under a spike not available (R-747); the clock of the time to react (R-748); the pressure attempt replaces the heaviest 2 s (R-749); an interrupt's own time (R-750); built before he checks (R-752).
- `bundle-4` (45ad7cf): stage 1's first piece. A monk's chance from 0.2 s after the first big hit, Daze and aftercast read, a monk under a spike no chance; an interrupt only on an approved skill (`data/model/interrupt_worth.json`), catchable by the cast's recorded length and the interrupt's own time.
- Development set: 6,935 plays identical, 323 Classic rows pass; interrupt faults at deaths 637 to 383, prot 788 to 746, heal 617 to 565. No full run: the check on unseen matches waits for the checkpoint.

## 2026-11-25, morning (a new chat): execution stage X3's remainder and stage X4; the Execution view
- `bundle-4` (7d1f0ab, d7aacfe): a play's own outcome tested on unseen matches (`cases.exec_own`, `cases.py execution` C2): a split holding, the defence killing a split player, a push stopping their flag, the flagger's team getting it in. 30 readings pass against 5, 2 and 3 on shuffled records; the two general outcomes as before (132).
- A split holds in 86% of 1,707 plays: of its own doing only not casting into a ready interrupt passes; its own damage and control read backwards (never faults); what the defence does to it passes (damage, interrupts on its healers, knockdowns on casting, Cripple).
- `bundle-4`: stage X4. `execution.deaths` keeps every death of a player with the checked chances his team missed (a prot, a heal, an interrupt on a spike skill; taken by a team mate is no fault; busy and out of energy are no chance); each play's record names the deaths inside it, own and the enemy's apart; `say_death`, `say_faults`; `chance_tests` the one reading of taken and missed; the death account follows R-715.
- Found: the losing team recorded dying as the match ends was read as deaths and a spike in the last 8 s as a kill; both left out (2 of 1,836 kills; X3's verdicts unchanged).
- Full run: 33,089 plays identical, execution records identical but for `deaths`; 323 Classic rows pass. 10,218 deaths, 4,978 with a missed chance (1,397 of 1,834 spike deaths). `attempts_cases.json` and `execution_cases.json` rebuilt.
- Main: Model > Game review > Execution (`review.js`, `data/model/execution_rows.json`): Men v Crew, RACK v hdm, Men v NwAy, 46 deaths for his marks (stage X5). ENGINE_NOTES section 44, DEFINITIONS "Execution", CLAUDE.md (the views' rows are written on main), handoff.
- Put to him: interrupts on quarter-second casts and attack skills; a monk himself being killed; the chance on a death with no spike (untested on its own).

## 2026-11-24 to 25, late night (a new chat): R-714, R-715; execution stage X3
- R-714 (defence misses listed only on a spike that killed and in death accounts; attack misses only on a spike that failed) and R-715 (a chance taken by a team mate is no fault) filed; DEFINITIONS "Execution" updated.
- `bundle-4`: the kill attempt record keeps each strip's, interrupt's and knockdown's time, so taken and missed are read over the same 1.5 s (a spike that fails was read 8 s, one that kills to the death). Full run twice: plays identical (33,089), only `attempts` moved; 323 Classic rows pass.
- `bundle-4`: stage X3 in `cases.py` (attempts G, H; execution C): prot, heal and interrupt on a spike skill pass on unseen matches, like with like; strip reads backwards, pressure on the monks fails; no together window shows a gain yet (R-708).
- The bar set against shuffled records (every group but one): 132 measure readings pass against 2, 13 and 9 by chance; backwards readings are about as many as chance gives. 78 matches have no spike at the 400 line (deaths by pressure), not a failed reading.

## 2026-11-24, later night (a new chat): R-701 to R-713, execution planned; casting efficiency on his answers; execution stage X1
- What the old engine reads of execution and the branch does not, set out to him: spike spread, kill conversion, target choice judged, which faults matter, and `tq.py` under the old nodes.
- R-701 to R-713 filed (off-timed spikes, wrong target, healing at a death; casting efficiency; the flag lying; the gvg.report check rule in CLAUDE.md; the spike package; the objective from the job; the whole play; a busy monk; R-557's list now; his execution marks, faults as missed chances, no cost model). DEFINITIONS "Execution"; REDESIGN "Execution" (stages X1 to X5); ENGINE_NOTES section 44.
- `bundle-4`: `casting.py` placed by bar and pressure, Aegis, Protective Spirit and Aura of Stability apart (R-704); report rebuilt.
- `bundle-4`: stage X2 completed: attempts carry the target's state; one reading of a monk's chance in attempts and deaths; death accounts with healed, recap, monk casting; interrupt attempts, target choice by objective, res, ground, conversion, water in the measures; gvg.report's attempts, recaps and strip links checked (R-707); the flag left lying from its taker's set-off (R-706), rebuilt after five Classic rows failed; 323 Classic rows pass.
- `bundle-4`: stage X2 begun, the kill attempt record (every spike to its own outcome: package, missed chances of both sides, none ranked) and `cases.py attempts`; plays identical.
- `bundle-4`: stage X1, `execution.py` over the whole play with ten measures carried from the old nodes; `tq.py` no longer under lnrows, eventlayer, causalchain. Development set: plays identical, 323 Classic rows pass.

## 2026-11-24, night (a new chat): R-697 to R-700; a backline monk told by his bar; casting efficiency (R-689, piece 4)
- Main after PR #6 and PR #7: R-398 items 3, 4, 5 and 9 marked done in REDESIGN.md, item 6 open (he runs "Update skills from the wiki" between sessions), the close's leftovers listed there; CLAUDE.md's short list gained the rules that lived only in HANDOFF.md (where build notes go, the files written on main and saved by the site, a monk told by his bar); HANDOFF.md's starter message and section references rewritten for `docs/ENGINE_NOTES.md` (sections 42 and 43 new).
- R-697: Elementalists carry a double high set. R-698: a backline monk is told by his bar, as its own step. R-699: a healing Ritualist stays no monk for energy. R-700: a monk out of energy is mostly a monk who spent it.
- Built on `bundle-4` at 2e89e38: `common.monk_kind`, the one reading of who is a backline monk (his elite: a Smiting Prayers elite is a smite monk, any other Monk elite a backline monk; no slot, no role name). Over 564 matches, 3,628 monk-games: 3,139 backline, 489 smite; 26 heal or prot monks outside slots 6 to 8 were read as smiters by `jobs.py` and `energy.py`, and 57 Word of Censure monks in slots 6 to 8 as backline monks by `moments.py`, `story.py` and the older healer reading (through it NPC damage by kind of bar, the death accounts, the nodes). `common.line` reads a smite monk as midline.
- Checked: development set, 323 Classic rows pass, the key reads as before; 234 of 6,933 plays moved. Full run against a full run of 7bce16e: 33,062 plays against 33,094, 1,935 changed in 196 matches, 44 gone and 12 new, all the main fight's job to kill (R-457: "they have no monk there" where a heal monk in slot 4 or 5 went unread, cope v Book nine times, RACK v hdm fourteen). The truths hold (15 of 15).
- Every `cases.py` report rebuilt on both runs: no verdict of the flag test, base res, hand-offs or energy tables moved; a split of one player 90 s on reads better again (+5.0, +1.6 to +8.3), an opening hold at 5:00 better (+4.9, +0.1 to +9.8); three numbers and main-fight lines fell to too few to call. Not rebuilt: `npcpower.py bench` and the forensics benchmark.
- Piece (4) built at 2bebbc6, `casting.py`: every backline monk's game, the listed energy of every cast started against healing landed and damage prevented (gvg.report's totals by skill), removals and knockdowns prevented apart, cancelled casts as a bait (an interrupt gvg.report reads as missed on his cancel) or energy burned; `casting.py report`, `cover`, and a match in sentences placed against the same role. No play reads it.
- Checked against the raw record: gvg.report's uses are casts started (99.4% of the replays' own); a block is in its prevented at 36 damage on every row; 39,976 targeted interrupt attempts, 25,412 hit, 2,592 missed on a cancel.
- Read over 3,116 monk-games: 15.6 useful points a point of energy (three in five between 11.7 and 20.6), 31% of healing overhealing, 61 energy a minute alive, 1.7% of it on cancelled casts (741 of 10,782 drew an interrupt) and 2.8% on casts an interrupt took. Prot 12.4, 7 Monk 20.2, 8 Monk 15.0; Healing Burst 21.2, Blessed Light 15.3, Life Sheath 11.7.
- Found and put to him: the bar moves the figure more than the play and a slot does not say the bar; the figure rises with how hard a team is hit (14.6 to 16.4; losers 16.0 against winners 15.0, overhealing 26% against 36%); gvg.report credits Aegis with almost nothing (122 blocks in 6,753 casts: an attack that fails is no block in its record) and Protective Spirit and Aura of Stability with no prevention.

## 2026-11-24, late (a new chat): the energy build reviewed and its scale corrected; the excuse built (R-689, piece 3)
- Review of the energy build against R-664 to R-696 and against gvg.report's raw record (546 matches). Sound: gvg.report moves a player's energy with his set on a swap (33,540 set changes read: the energy shown moves by what the maximum does), so the double high scale runs unbroken across swaps; where Mind Wrack ends with its damage (energy at zero) gvg.report reads zero 2 s on; the tables read the monks R-688 names, as amended by R-691 to R-696.
- Fault found and fixed on `bundle-4`: the top of the scale was 72 x (1 + morale). Death penalty and morale act on the base 20 energy only (+2 at a full boost, -3 a death, -12 at 60%: the game's rule, and what gvg.report's maximum does: a shield set reads 25, 27 on a boost, 22 after a death). A monk on a boost read 5 too high, at 15% 6 too low, at 60% as having no high set: 43% of monk readings, against the team with deaths behind it. Now the top is 72 + 20 x morale / 100.
- Elementalists are read from the set they hold (the replay's weapon sets), not from the highest maximum of the match, which counted Overcast as energy to call on. A reading is the sample at or before its second, never the one after.
- On the corrected scale (full run, 23 minutes: 33,094 plays identical; development set 6,933 identical, 323 Classic rows pass): a monk is out for certain 0.5% of his time (was 0.8%), a midline player 0.1%; the checks hold (monks lose 0.8 in 10 s under fire, regain 1.2 at rest; a death within 20 s 89% under 20, 8% at 60 or more).
- The energy tables again (`energy_cases.json`): lowest third against highest, the answer to their run +2.4 win points (was +3.4), run again +1.1 (+2.7), up at the main fight by our monks +2.7 (+4.5) and by theirs +3.0 (+1.0), down by our monks -4.8 (-5.2). The danger zone (R-690): 0.26 deaths after the res with our monks under 57, 0.11 to 0.15 above, 0.05 to 0.09 outside the zone (was 0.31; 0.10 to 0.14; 0.04 to 0.09): his ruling stands on the same picture.
- Like spots rerun with it (ladder, flag test, numbers, main fight, splits, base res): the ladder and the base res unchanged in every verdict; the answer to their run at 15 s still better 60 and 90 s on (+1.6), its minute before level now; a split of one player 90 s on better to no clear difference; four main-fight verdicts moved at the margin.
- Piece (3), the excuse, built in `energy.py` (R-666 the second aspect, R-681, R-682, R-685, R-692): `denial` (energy taken by Energy Surge and Energy Burn from their damage, Mind Wrack a point a skill, Power Leak, Shame, Guilt and Malaise from the skill's figure, not sure), `Energy.account` (had, spent, taken, came back), `excuse` kept beside the plays (`flag_cost[rid].excuse`); in the death accounts (`forensics.death`, "energy"); two execution measures, `drain` and `drain_on_monks`; `cases.py excuse` (report `excuse_cases.json`).
- Read over 546 matches: 9,833 deaths, 7,432 with a backline monk in the dead player's fight; every monk there out at 1.1% (79 deaths in 62 matches), one or more at 5.0%. A monk out at a death went from 43 to 11 in the minute before, spent 88 and had 3.5 taken; one not out spent 71 and had 3.3 taken; 4% of the monks out had 20 or more taken and 76% under 5. About 440 energy a match is taken in all (Energy Surge 179, Energy Burn 120, Power Leak 74, Mind Wrack 44, Shame 17), 38% of it from backline monks, 42% from the midline, 21% from players whose energy is not read. Of 2,393 failures to kill, a midline player was out for half the stretch in 0.1%.
- Found beside it and held for him: a heal or prot monk in party slot 1 to 5 is read as a smite monk by the whole engine (about 30 of 3,100 monk-games; a backline monk is told by slot in twelve places); a team with a Ritualist backline has no monk energy (R-457, R-670: of 300 team-games sampled, 2 with no backline monk and 15 with one).

## 2026-11-24, evening (a new chat): energy on every play and its tables (R-689, piece 2)
- Built on `bundle-4` at e7fcad1: `energy.record` (each fight's backline monks and midline, own and enemy, at the decision second and 60 s before; every living monk of each team beside it), kept beside the plays as `flag_cost[rid].energy` with the split ticks and base res spots. Development set: 6,933 plays identical; 323 Classic rows pass.
- `cases.py energy`: what followed each call by monk energy for nine decisions of R-688 (report `data/model/energy_cases.json`, 564 matches, 546 with energy). Not readable yet: pressing or allowing a stand-off, offensive or defensive play.
- Read over all matches: where their monks were in the lowest third (under 52) a team that held off their run did +1.5 win points against -2.1 in the highest (it started at 65% against 45%); up at the main fight against their monks under 45, staying to kill took +6.2 net kills against +1.8; at their boost, sending no flag did -7.8 where their monks were low, running +0.5; the answer to their split barely moves with our monks (+0.7).
- Energy among what like spots are matched on (piece 2 done): their monks at the flag answers, both teams at the main fight and the danger zone, our team's at the answer to their split, none at their boost. On the full run: the answer to their run read at 15 s became clearer (90 s on, +1.0 not clear to +1.5, +0.5 to +2.5, better; read at 30 s, 180 s on, -2.4 worse to -0.7 not clear); splits of four or more stay better; the base res test T1 holds as before; numbers, main fight and running again unchanged in their verdicts. Ladder and reports rebuilt.
- R-696 and its build: a split already out, each time defenders reach it, stays, falls back (off the enemy's ground, joining its main team included) or dies there, read 20 s on (`jobs.split_holds`); over 564 matches 1,825 such moments with a monk on the split (stayed 1,289, fell back 392, died 38). With the split's monks in the lowest third, staying +0.3 win points against falling back -3.7 (started 44% against 32%). 33,094 plays identical; 323 Classic rows pass.
- R-693 to R-695: their monks only at "our flag just in"; no energy at their boost; our split is stay and kill or fall back once out, by the split's own monks (not built: the definition of falling back put to him). The report rerun without the three.
- R-690 to R-692: monk energy beside the 300 line (built: the danger zone sentence says the monks' energy, `monk_energy` on `danger.calls`); no stand-off decision for now; offensive or defensive play is execution (amends R-688 and R-279).
- The danger zone both ways: in the zone with our monks under 58, 0.31 deaths after the res; 58 or more, 0.10 to 0.14; outside it 0.04 to 0.09. 156 stays and 1 leave in the zone: the two calls cannot be set side by side.

## 2026-11-24, afternoon (the same chat): R-674 to R-677; the danger zone's line at 300 with degen; the energy plan put to him
- R-674: energy is not final and is worked through with him next. R-675: the Ranger and the Paragon are not read for energy. R-676: the danger zone's damage line is 300 a player in the minute before, hits and degen (amends R-615). R-677: a Vampiric weapon's upkeep left out, degen credited to nobody counts in what a team took, the Miasma ignored.
- Built on `bundle-4` at f865fa3: `jobs.RES_WORN` 300, asked of `taken_all`. Development set: 30 base res in the danger zone against 25 (joined: 옷옷옷옷 v cope 3:40, RACK v hdm 7:40, meow v One 13:40, 17:40 and 19:40; none left); 129 base res rows reworded, no play gone or new.
- The key: RACK v hdm 7:40 (243 of hits, 318 with degen) is in the zone again and is told with its call, as he graded it Classic and correct before R-615; its check of R-615 is retired (`later_2` on the row). 323 Classic rows pass.
- His answers to the plan's eight questions filed as R-678 to R-685 (a useful cast; no "not needed" measure, blocks excepted; cancelled casts cost energy and are shown apart; a monk out under 20, a midline player under 15; the fight's monk energy as average, lowest and number; every decision at once; energy denial read), and the decisions energy is likely to move set out for him. Nothing built.
- R-686 to R-689: the midline on the double high scale too; blocks credited to any blocking skill; energy read at eleven decisions (not the Lord push or a held team; the answer to their run by the enemy's monks only, the answer to their split by our own only); the build goes ahead in his order.
- The energy reading built on `bundle-4`: `energy.py`, `Match.energy()` (bounds, the double high scale with death penalty and morale on the top, who is read, `group`, `out`). Checks over 546 counted matches with energy (18 blank): a team's monks average 57.4, the lowest monk 50.1; they lose 0.7 in 10 s under fire and regain 1.3 at rest; a death within 20 s follows 78% of readings where they average under 20, 39% at 30 to 40, 7% at 60 or more (by the lowest monk 45% to 7%); a monk is out for certain 0.8% of his time alive, a midline player 0.2%. Nothing reads it; no play moves.
- The energy plan put to him in the chat (the three aspects of R-666 as five pieces of building, with the rulings each needs); gvg.report's bounds lie within 2 of one another 92% of the time for a backline monk, 97% a smite monk, 88% a Mesmer, 87% an Elementalist, 82% a Ritualist, 47% a Necromancer (36 matches).

## 2026-11-24, midday (a new chat): his answers on energy, R-668 to R-673; degen as damage, the reading and the first figures
- His five answers on energy filed (R-668 to R-672): every monk carries a double high; low is read from the data, decision by decision; the midline for energy is Rit, Mesmer, Ele, Necro and smite monk; monk casting efficiency against the same monk role across all matches; matches with no energy record keep their place, energy blank. Nothing of energy is built: he has not said his thoughts are final.
- R-673: whether the matches before 5 September, or the stored ones before 1 September, are removed is to be raised when it is appropriate. Counted: 52 stored before 1 September (none counts); 43 counted of 1 to 5 September, 18 of them with no energy record; a line at 6 September leaves 521, all with energy.
- Degen as damage (R-638, R-649, R-655, R-661), on `bundle-4` at dba9744: `degen.py`, `Match.degen()`. gvg.report's totals (a player's degen from each source, net of regen; a player's degen on each NPC and Lord) laid evenly over the seconds the replay shows that condition or hex on the target, for an NPC over the stretches its caster or his team was hitting it.
- The account over 658 matches (`degen.py cover`): 9.65 million health of degen on players laid on its seconds, beside 35.6 million of recorded hits (so damage on players was understated by about a fifth); 1.34 million on NPCs beside 9.4 million of hits; 1.27 million is Vampiric weapon upkeep, left out as no damage; 1.19 million gvg.report credits to nobody (taken, dealt by no player); 577 thousand is the Miasma of Isle of Meditation, untimed; 35 thousand else untimed.
- Against gvg.report's recaps (285 deaths and saves in 24 matches) the timing correlates at 0.6 with its degen in the window before: good for a minute, rough for seconds.
- Taken in by: the damage a player took (`jobs._dmg_on`); NPC damage by kind of bar, benchmark rebuilt (Ranger on footmen 4.4 to 10.5 a second, on archers 11.3 to 19.5; Fire elementalist on knights 17.6 to 25.2; Dervish on footmen 16.3 to 22.9; damage to kill a knight 561 to 657, an archer 471 to 524); the execution measures (damage on their players a living player a 10 s, mean 32.2 to 38.6); `pressure.py`'s degen intervals.
- The danger zone's line (R-615) is still asked of the hits it was set on: on the development set 250 on hits and degen takes in 36 base res against 25, his Classic rows RACK v hdm 7:40 (243 of hits, 318 with degen) and Men v NwAy 3:40 (210, 287) among the eleven; at 325 the zone is 25 again, 23 of them the same. Put to him.
- Development set: 6,933 plays, none moved (new keys only); 323 Classic rows pass, none fail. No full run: it is due when step 2's pieces are all in.

## 2026-11-24, morning (a new chat): the engine on the new trim begun (the reader, flag returns, the Lord record); his thoughts on energy, R-665 to R-667
- The reader, on `bundle-4`: `extras.py` and `Match.extras()` read the file beside each stored replay; a match without one stops the reading (R-460). All 658 have theirs.
- Flag returns from gvg.report's flag objects (R-481): `Moments.flag_backs`, and `flag_lives` rebuilt on it (a pickup is the next flag only when the flag had gone back). On the development set, 82 matches, the inference had read 221 returns: 32 never happened (22 flags taken up again where they lay, 10 captured), 29 it could not see, and the 189 it had were a median 6 s and up to 7 minutes late. Of 218 returns now read, 201 have an enemy player on the flag that second; ten of the other seventeen are flags put on the Obelisk flag stand of Isle of Meditation, which sends them back at once.
- What moved with it: the flag tally (R-408) on 15% of the positions read, by a flag or more on a third of those (a returned flag had counted as lying on the ground until the next pickup: Crew v cope 5:47 to 9:23, Crew read level and was a flag down); 27 flag rows gone and 18 new of 6,942 plays, where one flag had been read as two or two as one.
- Three Classic rows failed and were fixed at the root (R-465): 옷옷옷옷 v RACK 0:00, 1:41 and 3:03. The inferred return had split RACK's flags in two, and R-505 ("brings flag up ... but DOES NOT run") had held by that accident; it is read now on the carries before a put-down (`Moments.not_run_first`), with hold v Men 0:00 (Classic) as its other test.
- The Lord record (R-632 to R-635): `Moments.lord_record`; every Lord damage figure gvg.report's; aggressiveness and gvg.report's Lord health on every position; the aggressiveness lead a seventh price. Who is on a Lord and when stays read from the replay's hits (R-655). Team v hook: Team 52 dealt and hook 3,384 at 26:32, ending 3,675 against 184 in aggressiveness.
- Development set after it all: 323 Classic rows pass, none fail; the five history rows that did not hold are the same five; one Visible row moved (옷옷옷옷 v RACK 6:15, told at 6:27 now, from the take-up of a flag lying at the door); self-check 0.
- Tools: `tools/golden/compare.py` (the plays of two runs compared); a full run replaces its workers every 32 matches (on a 2-core, 6 GB machine two workers kept for a whole run are killed for memory and the run hangs; a full run takes about 40 minutes there, the development set 6).
- His thoughts on energy filed as R-665 to R-667 (monks first, midline too, frontline not; casting efficiency, an excuse for execution, an input to decisions by the monks in that fight; 40, 42, 62 and 72 by set, low about 15 in single high), not built until he says they are final. First look, 136 matches: gvg.report's model follows the set held, so energy is put on the double high scale (shown + 72 − the set's maximum); a death follows 8% of the moments a team's monks average 65 or more there, 23% at 35 to 45, 41% at 25 to 35.
- Checkpoint (every counted match, on the branch at 9022ffe): 564 matches, 33,094 plays (33,111 before), no errors; fifteen truths hold (T13 on the exact second: 26% of hand-offs with an enemy player in the bubble returned within 15 s against 3% at 1.5 bubbles or more, +23%, 20 to 26); 323 Classic rows pass, none fail; self-check 6 in 4; no push before the play for 28:00 without a row. Flag lives: 5,181 captured (84 with the capture on no carry of the life), 1,043 returned (933 with the returner found, 55 back from the other flag stand, 55 with no enemy player on the flag), 385 open. Not run: `cases.py ladder` and `test` on the new prices and tally.

## 2026-11-24, early morning (the same chat, the reminder he asked for): the refetch verified, R-663 carried out, energy set out
- The refetch finished in 98 minutes: all 660 stored matches have their file beside the replay (version 2, 13 MB in all), none missing, no stored replay or index entry changed apart from the new fields.
- 34 matches were flagged because a Lord score did not rebuild from its events: gvg.report scores each Blind put on the enemy Lord at 30 for the team that put it there (events of kind `condition`, 176 in 53 matches). With it all 1,320 team scores rebuild within 5; the check in `replay_extras.mjs` counts it now and the flags are cleared.
- R-663 carried out: chic v DUM and HC v hdm taken out of the `replays` branch (658 stored), `latest:2` out of `replays/requests.txt`.
- Energy (R-664) set out for him in the chat, where it bears and what would be built first; nothing built. The files hold it for 593 of 658 matches (65 without, 19 of them from 1 September on); a monk's two bounds lie within 2 of one another 90% of the time (median energy 22; at 10 or less for certain 22% of the time), a necromancer's half the time.
- The push of the request list started a Fetch run, as expected: nothing fetched, 658 stored, every file at version 2.

## 2026-11-23, late night (a new chat): his answers to the open items, R-656 to R-664; the new trim part built and its refetch started
- The open items set out for him in the chat. No engine change and no play moved; the build is the new trim part, on main.
- R-656: a Lord kill before 21:00 is left told nowhere as a Lord row; ohno v Book at 5 against 3 and "the kill" read from the result stand.
- R-657: the probe of gvg.report for degen on NPCs and Lords is saved for later and is no condition of the rebuild: degen on players is gvg.report's, on a Lord not needed, on NPCs estimated (it moves the NPC damage of some kinds of bar). Amends R-649.
- R-658: what a held team heals mostly follows what the holders hit (a reaction, never a call or a fix); a hold is to be told with what the holders went for, NPCs or players. Not built.
- R-659: the NPC damage table passes for now. R-660: no Lord rows on the page before stage E; on to stage E.
- His question on the lone player ("Don't we already have a reading on what is a split?"): yes. The split-at-all record reads the split records of the plays (R-562), so the item is withdrawn; the reading waits for matches (R-570).
- The stage E plan put to him and agreed: the new trim first, then the engine on it, then the close; Claude starts the refetch once the trim is tested.
- The new trim part built on main, as a file of its own beside each replay (`replay_extras.mjs`, `<id>.x.json.gz`, version 2): flag objects (R-481), the Lord record (R-632), prots, degen, attempts and recaps (R-636 to R-639), energy. The stored replays are not written again. `probe.mjs` learned `shape:` picks (two probe runs for the layouts).
- Tested on five matches: RJT v RACK's four returns are the four flag objects at a spawn that no cap explains; Lord scores equal the stored ones; hdm v Men 210 attempts, 128 hit; Blazing Finale 4,183 and Jagged Strike 2,061 of degen. Found: degen on NPCs and Lords is in the summary by player, skill and target; BcS v Apes' Lord score is 30 off its events. The full refetch started (about 21 to 40 KB a match); the test also stored two new matches (660).
- His word on what was found: R-661, degen on NPCs and Lords is read from gvg.report (in place of R-657's estimate); R-662 then R-664, the engine reads gvg.report's energy estimate after all ("If they are that small, we should use them"); R-663, the two matches the test stored come out once the run has saved, with the `latest:2` line.

## 2026-11-23, night (a new chat): his marks filed; his word R-649 to R-655; the Lord play rebuilt from the end record; what was left of the measurements
- His marks on the eight draft rows of the play for 28:00 filed as p4-9 to p4-16 (seven Classic, six correct; one Visible), and the eleven flag cards (all told correctly and agreed with; his calls wait 5, send 4, hold 2). His question on Dz v Crew answered: Dz's three pit NPCs at 21:52 are its pit archers.
- The Classic fault (hold v Dz: "hold sends 3 but they die before reaching base"), fixed at the root in `Moments.end_play`: a player who dies on his way into their base was sent (`_end_way`, past the last turn-off to mid, R-562). Tried and left: every door zone, and his labelled Base area, as "sent".
- His word: R-650 (the three Classic rows become Lord lines on their held rows), R-651 (Men v Crew one play), R-652 (earlier visits not told as Lord rows), R-653 (the line is 25:00), R-654 (a send is read while the play is on), R-649 and R-655 (degen in every damage figure once R-638 is built; who is in which fight stays on hits and casts).
- R-654 built on R-579: a living player who left their base or his home less than 12 s before the end counts where he stood. ohno v Book reads ohno 5 against Book 3 (Claude had told him 4: the 8 Monk left 17 s before); cope v Men, Men keeps 3 not 2. "Left after the play was set" was tried and left: it read Book as pushing in return in Book v hook.
- The Lord play: `jobs.lord_plays` reads the end record, never hits on a Lord. The play for 28:00 is one row a match, both teams in it, with whom each sends and keeps and what each send plays for (killing the defenders, the kill, Lord damage). A push before it is a Lord line (`lord`, `lord_line`) on the row it grew out of: the held team's rows, else the killers' split, else the fight they won before walking in.
- Over 564 matches: 191 Lord rows in 98 matches become 61 plays for 28:00 and Lord lines on 152 rows in 115 matches (80 pushes before it, 37 of them Lord kills between 21:00 and 23:30 that were told nowhere; 36 matches with a line before their play). The other 32,989 plays are identical.
- The key: the Lord rows' checks written again with his word (first checks under `retired_checks`), a check may read a record (`"record": "end_play"`), the p4 games in the development set (82 games). `review.py lord` retired.
- The measurements: execution said in words (`cases.exec_sentence`, `cases.py execution-say`: what stands out among plays of the same kind, both teams apart, no verdict); the three old execution inputs carried (`into_ready`, `blind_attacks`, `off_shield`; Blind is named in few replays); the split's damage on archers, knights and the Bodyguard in what like spots are matched on.
- With the split's NPC damage matched on, the test on unseen matches reads clearer: one player better at 60 and 90 s (+4.3, +4.8 win points), two players callable and better at 60 s (+3.8), four or more better at 60 and 180 s (+5.4, +8.0); three players still too few; the 60 s before level everywhere. Readings, not advice.
- Found for R-649: gvg.report's condition intervals name players only (no degen interval on an NPC or a Lord in 40 matches): probe before the rebuild. Checkpoint: 564 matches, 33,111 plays, no errors; 323 Classic rows pass, none fail; fifteen truths hold; self-check 6 in 4.

## 2026-11-23, evening (a new chat): the measurements of R-572 built on the branch while he marks the Lord push rows
- His word: proceed with what can be done before his marks on the eight draft rows. No ruling this chat; no play moved (33,371 plays identical to the run before, the new key `npc` aside).
- Execution, both teams by the same measures (2.12, R-299): `execution.py`, a record beside the plays (`flag_cost[rid].execution`) for the first 20 s of each play: 21 measures for the team making the play and for the enemy players it meets (damage against the roles' usual, share on their monks, interrupts, knockdowns, disables, degen, kiting, strips, Blind, hexes, damage on NPCs, healing of NPCs). `cases.py execution` (report `execution_cases.json`): 13,762 plays; what each kind of play is placed against, each measure against what followed with the 60 s before.
- What it says: up on numbers, damage, interrupts on their monks, knockdowns and degen in the first 20 s go with a better 90 s (the upper third of damage +4.2 win points, +2.3 net kills); a player down, the enemy's execution tells far more than the team's own. 260 of 592 readings clear, about 59 by chance.
- A team held in its base (R-621), 1,399 holds compared only between holds that start alike (players down, base res clock, pit NPCs lost): healing its own NPCs goes with a held player dying 8 points less often and +2.2 win points; the holders' damage on players with a death 22 points more often, on NPCs with a pit NPC lost 24 points more often. Read as what the holders went for; put to him.
- NPC damage by kind of bar (R-433): `npcpower.py`, `data/benchmarks/npc_damage.json`: damage a second a player of each rough class adds to a group on footmen, archers, knights, the Bodyguard and the Lord (he counts in the group whether he hits or not), and the damage to kill one. Dervishes and elementalists about 13 to 20 a second on knights and archers, a ranger 6 on a knight, a backline monk 2. On every group's properties as `npc`.
- The pair rule (2.13): `model.steady_pairs` (run by `cache.py warm`): the eight strongest pairs are screened on each half of the matches, on what each variable's own curve leaves, and only a pair in both lists enters, the same in every fit of the run. On made-up data it kept the one true pair and none without one. The fit itself is not run here: at the rebuild.
- The decision to split at all, stage 1 (R-558): `jobs.split_ticks` (every 30 s from 1:00, six or more alive, no split of its own out; 18,939 kept beside the plays), `cases.py split-at-all` (`split_at_all_cases.json`). A split is sent 6.0% of the times asked (1,019): 9.6% a player down against 2.8% a player up, 9.3% with morale 30 under against 3.8% with it 30 over, 8.8% from 20:00 against 5.0% before 4:00. From the same standing, one or two players sent are followed by a worse 180 s than no split (level teams -7.6 win points, -11.1 to -4.0); three or more by no clear difference.
- What is at stake (R-509): `tools/golden/stake.py` (length, damage traded, players met, what followed) against his grades. Of his 50 Weak and No decision rows the engine still reads 10; no cut on any measure tells those from his Classic and Visible rows on a game left out. Nothing is added to the band; the tool stays for when more games are graded.
- Checkpoint: 564 matches, no errors; 316 Classic rows pass (the three Classic p4 rows are scored now), none fail; the Visible p4 row (Book v hook, when) does not hold, as he marked it; fifteen truths hold; self-check 6 in 4.

## 2026-11-23, late afternoon (a new chat, docs and the key only): his Lord push marks; R-640 to R-643, the play for 28:00
- His marks on four of the eight Lord push rows filed as set p4 of the key, his words kept: Crew v cope 24:44, hold v BcS 26:59 and Team v hook 24:02 Classic and correct; Book v hook Visible, partly (when: his start is 23:11 against four defending, the engine's 24:57). The checks are not scored (no replays fetched); they are written from the rows as he saw them.
- His description, R-640: the play for 28:00 is one play of both teams, whom each sends and whom it keeps, by the Lord damage held, DP and the pit NPCs. R-641: a push before it by a team already in a situation is another kind; the rows sorted and confirmed. R-642: often set before 26:00, about 24:30 his estimate of the earliest; "28" is the end of the match, and a play for 28:00 may end in a kill.
- From `lord_gvg.json`: in the five picked games that ran to the end the deciding Lord damage began between 26:00 and 27:00, and four of the rows picked from them sat elsewhere; the engine reads hits on a Lord, one row a team, and so cannot tell this play.
- R-643, R-645: the unmarked rows of BcS v hold, Apes v Crew and hdm v Men (which he cannot review) taken off the page; four remain, all marked. R-644: a push before 28:00 is told with its situation, not as a row of its own.
- R-648, begun while he marks: the draft is a record in the engine, `Moments.end_play` (no play reads it; development set identical, 313 Classic pass). For the Lord play: of 191 Lord rows told now, 109 lie inside a play for 28:00, 38 inside a push before it, 27 are earlier visits; all 25 pushes before it have a pinned row; three Classic rows are such pushes.
- Built on the branch, a tool only: `tools/golden/endplay.py`, a draft reading of the play for 28:00 from where the players stand (each player's last place alive at the end, sent or kept, and since when; a team's send the middle of its sent players; set at the later team's send). Report `data/model/end_play_draft.json`.
- What it says, 564 matches: 88 end at 24:30 or later, 42 run out and 46 by a Lord kill. Run out: both teams send in 39, commonest 5 v 4 and 6 v 4; set by 25:51 in a quarter, 26:27 in half, 26:56 in three quarters; 1 before 24:30, 30 at 26:00 or later. By a kill: half set by 24:55, 18 before 24:30. It cannot tell a play for 28:00 from a push before it: put to him.
- His answer, R-646: three signs together (early, one team already in the base, no push in return), 25:00 his "maybe" for the cut. His "NO corresponding push" was right: three of Crew's four never came within 4,000 of cope's Lord. The tool now reads sent within the base of their Lord (R-446) and a kill on the killing team's send.
- Read again: 42 run out (37 both send; 36 set at 26:00 or later), 44 by a kill from 25:00 (19 a play for 28:00, 25 a push before it; in 9 of the 25 the other team sent two or more in return). All five sorted rows read as he sorted them.
- His word, R-647: eight rows of the draft on the Lord push page (`endplay.py rows`; three where the signs disagree, two either side of 25:00, three shapes not yet seen), the 25:00 line decided later. The page explains the new rows; twelve rows render, four marked (checked in a browser).

## 2026-11-23, later (a new chat, docs only): R-636; gvg.report's prot, knockdown and death-recap data probed
- No build (his word: things are being built). Probed from the site in the chat, hdm v Men (0f1fd794) and BcS v Apes (04befe7e). The summary holds per skill blocks, knockdowns prevented, overhealing and Divine Favor apart; healing and prevented by target (the Lord too); what each player received from whom; who stripped each enchantment; and in every death and spike save the healing, prevention, prots up, knockdowns and interrupts on the target. The trim and `extract.mjs` keep none of it.
- His word, R-636: keep it all at the rebuild with R-481 and R-632 (about 5 to 6 KB gzipped a match, its own file, summaries only fetched again); crits and cast timing stay out.
- gvg.report links strips to enchantments only in reports it read from early November (none on 2 November or before, in six games checked); our replays link them (his two hdm v Men strips found). Open for him; then his word, R-637: our replays are the source, built at the rebuild.
- Later, R-638: degen and regen kept with R-636 (the replays record degen as no damage; in hdm v Men about 14,600 of burning has no caster in our replay, and the engine's bleeding is not netted off regen).
- Then R-639: interrupt attempts, hit or missed, and likely fake casts kept too (found in a field-by-field check of the summary; nothing else needed).

## 2026-11-23, later (a new chat): R-632 and R-633; the Lord push page; gvg.report's Lord damage record probed
- His word. R-632: Lord damage is read from gvg.report everywhere; aggressiveness decides 28:00, raw damage matters only for the kill; stored figures for now, the refetch at the rebuild. R-633: the Lord push rows go on a page, the eight only; the three reading questions are dropped.
- One probe run (Book v hook, 19f38ea6). gvg.report's Lord damage record holds its aggressiveness score for each team, every hit on a Lord by the second with Entourage and the Amulet's limit, the pit NPCs' deaths and each Lord's health once a second; the trim keeps only the two totals. It leaves life steal out, which is the whole of the difference from the engine's summed hits there (90 and 185).
- Stored replays (658): the engine's sum and gvg.report's total differ by more than 5 on 230 of 1,316 Lords; who is ahead at 28:00 is the same by both in all 45 matches that get there.
- Built on main: Model > Game review, a third view "Lord push" (`review.js`), the eight rows in `data/model/lord_rows.json`, each with gvg.report's match total beside the engine's sum for the push and the match; marks to `data/model/lord_row_marks.json`. On the branch: `tools/golden/review.py lord`. No engine change: no play moves.
- Seen in the eight rows: in four the push's summed hits exceed gvg.report's total for the whole match; BcS's "push" in hold v BcS 26:59 rests on 5 points gvg.report does not count at all.
- Later, R-634 and R-635. Two more probe runs (`probe.mjs` now writes where the bytes are): a fetch downloads about 178 MB of replay (135 MB of it energy) and 64 to 107 MB of summary a match, of which the Lord record is 0.7 MB; no smaller Lord damage payload is served. The record of the seven games kept in `data/model/lord_gvg.json` (`review.py lord-record`, 3 KB a match); each team's aggressiveness rebuilds exactly from its events.
- The eight rows written again with gvg.report's own figures (`review.py lord --gvg`): Lord damage in the push, hits under Entourage, casts on a team's own Lord, each team's aggressiveness going in, coming out and at the end, the Lord's health. He had marked none. Seen: Team v hook, hook 184 against 3,675 after 3,200 of penalties; flux damage (Minion Apocalypse) is in a Lord's stored total and in no team's score; the engine's push window drops the last fraction of a second.

## 2026-11-23, afternoon (the same chat): R-630 and R-631; eight Lord push rows picked
- His word: a hand-off is as read (R-630); a returned hand-off costs a third of a flag for a minute, the cost of one run (R-631).
- The Lord push over every match: 191 pushes in 98 of the 105 matches that reach 23:30; more attackers than pit NPCs 153, as many 18, fewer 20; the aim reads "Lord damage" in 179; 55 kill the Lord; 21 last under 15 s; 16 start before 23:30. He has graded three (two Classic, one Visible).
- Eight rows picked from October and November games and put to him in the chat for his marks (to be set p4 of the key): Book v hook 24:57, hdm v Men 26:23 and 26:42, Crew v cope 24:44, hold v BcS 26:59, BcS v hold 25:25, Apes v Crew 23:26, Team v hook 24:02. No engine change.

## 2026-11-23, early afternoon (the same chat): R-626 to R-629; the hand-off returned, his known truth T13
- His word. R-626: a return costs "all of the above", "contested v uncontested" told apart, and "we just need to measure the flag difference that results from a returned hand-off flag". R-627: the held stand is his case. R-628: the builds are left to the data. R-629: one known truth, in his words.
- Built (branch): on every put-down `handoff`, `first_enemy_s`, `return_by_s`, `returned_soon` (`RETURN_SOON_S` 15); `cases.py handoff`, B, rewritten; T13 in `truths.py`. 33,371 plays and the records the same as the run before; fifteen truths hold.
- The return's second: the first enemy to stand on the flag reads 3, 0, 0 and 0 s on RJT v RACK's four known returns (3, 2, 1 and 9 s in truth), the last enemy 19, 19, 4 and 78 s. All four are returned within 15 s by it.
- T13: a hand-off with an enemy player in the bubble is returned within 15 s in 27% (1,029), at 1.5 bubbles or more in 1% (1,699): +26% (23 to 29), holds; the same at 2 bubbles.
- A returned hand-off against one a team mate took up, both in range (277 against 537): -0.32 of a flag at 60 s (-0.39 to -0.25), -0.19 at 90 s, -0.06 at 180 s (not clear); -4.2 points, from 30% against 45%. A flag that lay two minutes or longer first (199): +0.06 at 60 s.
- Filed: R-626 to R-629, DEFINITIONS, CLAUDE.md, tactics F52.

## 2026-11-23, midday (the same chat): R-621 to R-625; the hand-off record and his three points
- His word: a team held in its base is read as execution, no family (R-621); a flag goes back "only when an enemy picks it up" (R-622); out of range is "about an aggro bubble" (R-623); the primary defender goes "by built" (R-624); build the record and the readings (R-625).
- Built (branch): `jobs.flag_hands`, one record a flag life and one a put-down, kept in `flag_cost`; `cases.py handoff` (`handoff_cases.json`). Every counted match: 33,371 plays and the records the same as the run before, no errors.
- The record: 4,506 put-downs, 182 a carrier dying with it. By a living player: a team mate took it up 2,659, the carrier again 480, returned 800, left lying 385. Returned 13% out of range, 24% with one in range, 41% with two or more (X1 +21%, +19 to +23, holds; X2 holds).
- A return against a flag a team mate took up: -0.16 of a flag 90 s on (-0.22 to -0.11), -2.8 points three minutes on; not level at the start (37% against 49%). Short of his "nearly a whole flag".
- His first point (the stand held at the pickup, 711 later flags run by a frontliner): run to the stand on him 416, handed on before it 185; returned 6% each; no clear difference in deaths, flags or the chance of winning. A frontliner's hand-off: returned 24% out of range, 50% in range before the stand.
- His second: 23 openings of eight against seven with the first flag on a frontliner (kept 8, three returned; handed on 15, one returned). His third: 79 held flags, three on a stand mesmer, six on a Mes/A. Both too few.
- RJT v RACK: four returned flags in the record, as in gvg.report's list; the second of a return is not kept (R-481).
- Filed: R-621 to R-625, DEFINITIONS, CLAUDE.md, tactics F52 to F54, gvg-rules.

## 2026-11-23, late morning (a new chat): R-615 to R-620; the danger zone at 250, two factors, the sentence
- His word. R-615: "Let's go with 250." R-616: "morale and stand only", and 30 under is fine. R-617: "We have no idea if it's a mistake or not"; the engine is to say what the team stood at, what stood against the stay and what followed. R-618: Men v BcS and DUM v ohno stay out, "they look distinct (low NPCs in particular)".
- Built (branch): `RES_WORN` 250; `res_factors` counts morale and the stand, the clock kept as `late`; `cases.res_sentence`, one sentence a danger zone base res (section I, `danger.calls[].sentence`). Development set: 5,620 plays the same but for 104 base res plays (`res`, `unclear`, `scenario`, `clear`).
- Checkpoint (every counted match): 564 matches, 33,371 plays, no errors; fourteen truths hold; self-check 6 in 4. The key: four more Classic base res rows outside the zone check for context (18 of 25); 313 Classic rows pass.
- The danger zone at 250 (`cases.py res`): 157 base res in 135 of 564 matches, 156 stayed; one dies in 13% (9 to 18), two or more within 60 s in 8%, against 4 to 8% and 2 to 5% with fewer of the three factors on: now the deadlier spot.
- The two factors (E): one or both against, 27 stays, one dies 22% and two or more 19%, -4.1 points three minutes on, started at 71%; neither, 129 stays, 11% and 5%, +1.0, started at 95%. The stand not held 24 stays (21%, 17%); morale behind 6. All under the floor of 30.
- A death (F): two or more die in 12 stays, 14.7 points lower than like stays without (-23.4 to -5.1); one death 2.8 lower, not clear (15). As priced: -0.6 for a team at 90% or more (125 of 156 stays), -5.6 at 50 to 75%. Like spots (H): T1 to T3 not clear at 250.
- Asked by him and answered in the chat, not built: how a team held in its base is to be read (R-619: probably no decision, wanted for execution), and what the hand-off is built into (R-620: his three points and the rule that a flag put down is returned when an enemy picks it up).
- Filed: R-615 to R-620, DEFINITIONS, CLAUDE.md, tactics P17 to P20 and F52 to F54, gvg-rules.

## 2026-11-23, mid-morning (the same chat): R-612 to R-614; the base res a call only in the danger zone, his three factors, what a death costs
- His word. R-612: heavy damage is "150 damage per player in the minute before". R-613: the factors of the call are "morale difference; whether the stand is capped; and 12 minute breakpoint", ahead of the data; not the chance of winning, not health. R-614: "I would want to see the base res call just for every danger zone base res", the rest "as context".
- Built (branch): `RES_WORN` 150; a base res outside the danger spot is context with no call (`_res_context`), in it the call carries `res.factors` and says them (`res_factors`). 33,371 plays the same but for base res plays (`clear`, `unclear`, `res`, `scenario`); fourteen truths hold; self-check 6 in 4.
- The key: 14 of his 25 Classic base res rows are outside the zone and now check for context (his words under `later`, first checks retired); 313 Classic rows pass.
- The danger zone at 150 (`cases.py res`): 243 base res in 192 of 564 matches, 242 stayed; one dies in 10% (6 to 13), two or more within 60 s in 5%: no more deadly than a base res with one or two of the three factors on (8% and 6%), and no longer rare. Men v BcS 6:00 and DUM v ohno 8:00 are still outside it.
- His three factors (E): morale behind, 9 stays, a death in 4 and two or more in 3 (8% and 4% otherwise); the stand not held, 15% against 8%, not clear (39); 12:00 or later, 8% against 10%. With one or more against, two or more die in 8% against 3% (+0 to +11, holds); two against, 14% (21).
- A death (F): as the price of a position reads it, -1.4 points on average (190 of 242 stays stand at 90% or more, where it is -0.6), -5.6 for a team at 50 to 75% and -11.4 for two; a kill there +5.2, a pit NPC +4.1. As it fell and set level on where the team started: one death -4.5 (-7.9 to -1.5; 20 stays), two or more -16.5 (-24.0 to -6.9; 13).
- Like spots (H): T1 holds for the first time (the stays read worst end 3.6 points lower, -7.9 to -0.5), T2 and T3 (the deaths) do not; stays against stays, so no verdict.
- Filed: R-612 to R-614, DEFINITIONS, CLAUDE.md, tactics P17 to P19.

## 2026-11-23, later (the same chat): R-610 and R-611; the opening on seven decisions, the base res on the danger spot
- His answers. R-611: "Proceed with those 7." R-610: the danger spot is his three factors ("Half of team past res shrine, 2 or more NPCs attacking them, heavy damage taken in the minute before"), and the engine is to say "when that is the correct/incorrect call".
- Built (branch): the danger spot as one reading in the engine (`jobs._res_stand`: `marks`, `danger`, on every base res play and res spot; `RES_WORN` 300). Records only: 33,371 plays the same but for `res`; 313 Classic rows pass; fourteen truths hold; self-check 6 in 4.
- The base res (`cases.py res`, D to F): 118 danger spots in 104 of 564 matches, 117 stayed; one dies in 13% (7 to 18), two or more within 60 s in 9%. Deaths go with a team not far ahead (two or more die 23% against 1%) and with their morale high (17% against 4%); low health is -5.7 points three minutes on. The reading of each stay from like stays fails on unseen matches (T1 -1.8, -7.9 to +3.6): no correct or incorrect call yet.
- Four of his six greedy stays are in the danger spot (not Men v BcS 6:00, DUM v ohno 8:00); 19 of his 25 Classic base res rows are outside it: no play taken out, put to him.
- The opening (`cases.py opening`) on the seven decisions; who caps first is no call (R-608), the holds by what the other team did are out. A split from the gates: +1.47 NPCs, -1.02 kills, winning level. Holding: +4.1 points at 5:00 as it fell (+1.0 to +7.2), not clear on unseen matches. On whom the flag comes up, handing it on, a player sent back before a cap: nothing.
- Filed: R-610, R-611, DEFINITIONS, CLAUDE.md, tactics P17, P18, F51.

## 2026-11-23 (the same chat): R-608 and R-609; nothing built
- His word: "Nobody capping is no one's decision" (R-608: who caps first is what two teams' choices come to, never a call); the base res is shown and assessed "only ... if teams are in the danger position", a rare family in which teams are not pushed out (R-609).
- Set out for him in the chat: the opening's decisions as a list with what teams do, what is built for the base res, and the next steps. Found while doing it: two or more of the three marks are on in 294 of 582 spots (208 matches), so the marks are not yet his danger position.

## 2026-11-22, towards midnight (the same chat): R-603 to R-607; the holds read by who had capped, the clock at 12:00, the morale difference
- His answers. R-603: for the Amulet of Protection "12 minutes is the breakpoint". R-604: in control of the stand is "having the flag stand captured", "There isn't really a concept of "in control of stand" being closer to stand". R-605: a team gone a middle 12 s before the res has fallen out. R-606: the circumstances are good, "morale difference would be helpful". R-607: hook v Men 6:00, "leave it, it's good".
- Taken out (branch): the reading of who stands nearer the flag stand and the record under it (`open.stand_d`). The development set's plays are the same but for that key; 313 Classic rows pass.
- The holds (`cases.py opening`, 3b), 107: nobody capped while it held 50, they capped while it held 43, their flag already up 14. The gain is in the second: +0.27 flags at 5:00 (+0.05 to +0.50), +8.6 points at 5:00 (+4.1 to +13.8), +9.7 at 8:00 (+3.1 to +16.2); nobody capping, +5.6 at 5:00 and nothing else.
- The gamble (`cases.py res`, E): the clock on either side of 12:00, staying against falling out +3.9 (-0.4 to +8.7) and +4.4 (-3.4 to +12.0); morale no higher than theirs, a stay takes 0.53 deaths against 0.27 (+0.03 to +0.51) and fewer NPCs and kills (3.41 against 4.56), yet still reads ahead of falling out there (+18.0, 23 fell out, not level in the minute before).
- No full run: the reports are written on the run of late night, whose plays this engine gives again. Filed: R-603 to R-607, DEFINITIONS, CLAUDE.md, tactics F51 and P19.

## 2026-11-22, late night (the same chat): R-597 to R-602; the gamble of the base res and the two kinds of hold built
- His answers. R-597: no push family. R-598: the split response is "a player other than a monk". R-599: 5:00 and 8:00 are fine. R-600: a team holds "because they are already in control of the stand or sometimes they just want to 8v8 without the flag game". R-601: the base res is a gamble, "we want to see which is better", his guess "usually better to stay and risk it", with the circumstances. R-602: "drop the 85% health".
- Built (branch, records only: 33,371 plays the same but for `open` and `res`; a new record beside the plays, `res_spots`, 748): a team with three or more in their base 40 s before the res and enemy dead to come back; the opening play carries how far each main team stands from the flag stand.
- The gamble (`cases.py res`, section E, 582 spots of a main team: 524 stayed, 58 fell out, the middle one gone 12 s before the res). Staying: +1.00 NPCs (+0.73 to +1.26) and +1.36 kills (+0.97 to +1.71) by a minute after the res, no more deaths; chance of winning three minutes after +4.1 as it fell (-0.1 to +8.2), +3.9 at like spots (-2.5 to +10.4), +4.8 on unseen matches (-3.6 to +13.3): leans to staying, not clear.
- By circumstance: staying clearly ahead holding the stand (+6.9), with one dead to come back (+7.7), with one or none of the three marks (+7.2); no gain with two or three marks (-1.8, -5.2 to +1.0; 16 fell out) or at 12:00 to 20:00 (-3.3; 18), both under the floor.
- Three marks (R-602): two or more, two or more die in 2% against 0% (+1% to +3%); all three, one dies 12%, two or more 4% (136). 7 of his 8 games as before.
- The holds (`cases.py opening`, 3b): 24 of 107 by a team with the stand already its own, held no more often with it (23% against 30%); the stand pays without a hold (+7.3 at 5:00, +1.8 to +12.6); holding without it +6.7 at 5:00 (+2.2 to +10.5). Both hold, 33 in 19 matches: nothing to read. Unseen matches unchanged: no advice.
- Said in the report and to him: a difference between two calls at the opening counts the opponents among the others (cap first against second is the gap between the two teams of a match; holding is overstated by about a quarter).
- Checks: development set, 313 Classic rows pass, self-check 0; every counted match, 564, no errors, self-check 6 in 4, fourteen truths hold. Opening, base res and push reports written again.
- Filed: R-597 to R-602, DEFINITIONS, CLAUDE.md, tactics F48, F51, P17, P18.

## 2026-11-22, night (a new chat): his answers on the push, the base res, the split response and the opening, R-591 to R-596; built
- His answers. R-591: pushing their flagger is "an independent decision", read on five questions (flag advantage, kills, NPCs, open to a split, own deaths), and "it may not be worth making a family". R-592: the base res is a decision, by the place round the res shrine, the NPCs and the party's health. R-593: the usual split response is "the player most often sent from the main team, leaving out the runner". R-594: the boost of a team that leaves a player back does not surprise him. R-595: his reading of eight of the costly stays (six the greedy stay, two a res onto a split). R-596: an opening is judged on "flag advantage and kills; then to smaller extent boost and winning at 5:00 and 8:00", with the NPCs lost to a split.
- Built (branch, records only: 33,371 plays the same but for the new keys of `open` and `res`): a base res play carries how the players in their base stand 20 s before the res and as it lands (distance from their res shrine, NPC damage, damage taken, of the main team); the opening play carries 8:00, each team's next runner, who ran its flags and the first death.
- The opening (`cases.py opening`, sections D and E, 1,122). 8 v 8, both bring a flag: capping first against second, flags at 5:00 +0.09 (-0.16 to +0.33), the chance of winning -2.1 at 5:00 and -5.2 at 8:00, neither clear; the team that caps second is ahead in kills at 5:00 in 48% against 36% (the mean gap, 3.0 kills, is mostly wipes). Like spots and the unseen test: no clear difference.
- Holding the flag 15 s or more at the stand reads better on every count as it fell (8 v 8: +0.19 flags, +8.9 points at 5:00) and at like spots (+4.7 at 5:00), but not on unseen matches (+3.8, -1.3 to +9.4; how the match ended -8.1): no advice. Eight against seven: 61 hold and cap second, 9 cap first, 6 send a player back: under the floor. Leaving a player back against eight: +0.24 boosts (+0.07 to +0.41), nothing else clear.
- The usual split response by his definition is the 8 Monk for 21 of 22 guilds; with the monks left out, a Ritualist for 8 of 14. A first flag came up on it 20 times in 361: his fourth point cannot be read on it yet.
- The base res (`cases.py res`, section D): 806 stays and leaves of a main team, 213 set aside. Two or more of four marks 20 s before the res: two or more die in 3% against 0% (+1% to +4%); three or four marks, one dies 13%, two or more 4% (134). 3 of 391 leave with the marks on. The marks agree with him on 7 of his 8 games (hook v Men 6:00 against).
- The push (`cases.py pushes`, section E, 2,143 of their runs): +0.14 flags for players sent against no push (+0.05 to +0.21), all from two or more; kills, NPCs taken and a split against the pusher show nothing; fewer NPCs lost and no more deaths, but fewer deaths already in the minute before.
- Checks: development set, 313 Classic rows pass, self-check 0; every counted match, 564, no errors, self-check 6 in 4, fourteen truths hold. The three reports are written again; the other six are unchanged (no play moved).
- Filed: R-591 to R-596, DEFINITIONS, CLAUDE.md, tactics F47 to F50 and P17.

## 2026-11-22, evening (the same chat): his answers on the tables, the base res and the opening, R-588 to R-590; the three reports built on them
- His answers. R-588: the push and hold tables "look fine" (stage 2 passed), and his suspicion that a one-player push "just isn't that effective at stopping a flag". R-589: the danger of a base res "is just dying to base res", for a team already heavily favoured that gets greedy. R-590: what a team reads at the opening, in four points (players at the main team, a split, no flag, on whom the flag came up).
- Built (branch, records only, no play changes: 33,371 plays the same but for the new keys): the opening play carries what the other team showed, the line of the first carrier and a 5 and 7 minute record; a base res stay carries the health of the players in the base, how many stand right inside and the pit NPCs alive.
- The solo push (`cases.py pushes`, section D, on 2,143 of their runs): with no runner of ours sent their flag gets in 73% against one player pushing (55) and 65% with nobody pushing (984), the same in flags 90 s on once level on the lead held (-0.18, -0.15); two or more stop it more than half the time (+0.26); one player pushing with a runner of ours sent is 0.33 of a flag better than without (+0.12 to +0.59). His suspicion holds.
- The base res (`cases.py res`, 945 stays): one of the players in the base dies in the 30 s after in 7%, two or more in 1% (13 stays). Under 85% of their health between them: 21% and 13% (67 stays) against 6% and 0%. Right inside, how many come back and the pit NPCs alive show nothing on their own.
- The opening (`cases.py opening`, 1,122): what teams do is as he says (eight against seven cap second 86% v 52%; a frontliner with a player back caps first 78% v 44%; eight with the flag on a midline cap second 64% v 44%; a frontliner hands it on 50% v 21%). What it is worth does not show: capping second is no better in flags at 3:00, 5:00 or 7:00; seven against eight take +0.37 more of the first three boosts and lose a player no more often.
- Not read: the usual split response (measured from who defends first it names the flag runner for 10 of 14 guilds) and a flag returned at the hand-off (a first flag on a frontliner is lost less often than one on a midline, 13% v 27%, which is not his claim: a held flag is the one that gets lost).
- Checks: development set, 313 Classic rows pass; every counted match, 564, no errors, self-check 6 in 4, fourteen truths hold. The three reports are written again; the other six are unchanged (no play moved).
- Filed: R-588 to R-590, DEFINITIONS, CLAUDE.md, tactics F41 to F46 and P16 (his lines).

## 2026-11-22, afternoon (the same chat): his four answers, R-584 to R-587, built; the base res and the opening, stage 1
- His answers. R-584: a player leaving and the other team's player leaving about 12 s later is level ("(a) is the right approach"; Men v Crew 23:30, Men v hold 12:46). R-585: no numbers difference of 12 s or less from players being elsewhere is told ("proceed with your recommendation (a)"). R-586: a first flag is left after 2 minutes ("the right idea but shorter time window. Let's go with 2 minutes for now"). R-587: the opening names every player who carried the first flag ("new working is right").
- Built R-585 (branch, `jobs.numbers_plays`): a situation of 12 s or less "from players split elsewhere" or "on their way" is not told; a runner away is left to the flag decision, kills as before.
- Built R-586 (branch, `FLAG_LEFT_S` = 120; `jobs._flag_rows`, `run_starts`): a first flag is read from where it was first left that long, though it was put down again later for less (cope v Team: left 0:11 to 2:58), and whether it is capped in the end or not (hdm v One 6:20). Tried and taken out: a first flag put down for less and never capped as one opening run (it stood "under way" for five minutes in cope v Team and took the other team's runs as its answers); it is told from where it is taken up, as before.
- Built R-587 (branch, `jobs._flag_rows`): the players who carried the first flag in the match, in the order they first carried it. Men v Crew's opening: "brought up by AoB Derv, handed to 8 Monk, held at the stand for 24 s and capped at 1:47".
- Stage 1 of the base res and the opening (branch): `res` on the base res plays, `open` and `at_told` on the opening plays (no play changes), `cases.py res` and `cases.py opening`. The base res, 1,019: a player of those who stay dies in the 30 s after it in 7 to 9%; outnumbered against not (9% to 7%) and three coming back against one are not clear. The opening, 1,122: caps first, better off in flags at 3:00 holds; bringing a flag up against none, and a player left back, are not clear; a player left back loses a player in the first 90 s less often (17% to 28%), against Claude's guess.
- Development set: 313 Classic rows pass after each step; self-check 0. One more history row does not hold (Men v Apes 6:12, a brief row no longer told).
- Checkpoint (every counted match, against the run before): 564 matches, no errors; 33,892 plays to 33,371; self-check 6 in 4 as before; 313 Classic rows pass; fourteen truths hold. Numbers situations 4,110 to 3,832: 278 gone, all of 12 s or less from players elsewhere, none left. Flag or opening rows changed in 71 matches, most an opening naming its carriers; rows "sent for the flag left lying", 8 to 21 in 20 matches. The main fight while a split is out: 2,821 situations to 2,332.
- The nine reports are written again on it. Flag cards written again (`--site`, 63): the same eleven wait (six to mark again, five unmarked).
- Filed: R-584 to R-587, DEFINITIONS, CLAUDE.md, the key (his answers on the rows they were put with; the checks of the rows no longer told turned round; a check for Men v NwAy's opening).
- Seen and left: where a player goes back for the next flag before the player sent for a left flag has taken it up, the double run names its two runners the wrong way round (cope v Team 2:43).

## 2026-11-22 (a new chat): his answer on the player arriving (R-583); R-580, R-581 and R-583 built; the double count; pushes and holds, stage 1
- His answer, R-583: "(a) No. It is level, as you said of 20:10 ("this is a 7v7"). The engine would stop telling these rows": a numbers difference that only a player's coming or going makes, for 12 s or less, is level.
- Built R-583 (branch, `Moments._numbers`, `level`): a stretch of 12 s or less, level once the living players counted in that fight within 12 s either side of it are counted; a situation with nothing else in it is not told. A first form ("no moment in its own right") cut the lead-in or tail of twelve situations (Men v RACK 18:04, Visible and correct) and was taken out. Men v Crew 20:10, Men v hook 2:20 and Book v Crew 5:08 are no longer told.
- Built R-580 (branch, `Moments.handed_on`, asked by `run_starts` and `_held_carries`): a flag is the same run while the team mate who takes it stands by it from the put-down to the take-up. Three wider forms failed Classic rows and were taken out (a player coming straight for it: Men v NwAy 8:19; the carrier himself, and a taker never away 12 s: Men v hold 6:18, hold v RACK 16:43). Men v Crew 4:53 to 11:36 is one run and "Crew stays"; the row of 12:26 is gone.
- Built R-581 (branch, `jobs._flag_rows`): a first flag brought up, put down and left lying longer than a flag play runs (180 s) and then capped, and a first flag held before the gates and carried by nobody for as long, are run by the player sent for them ("sent for the flag left lying since ..."); the opening says what was brought up and put down. HC v hdm 5:56 and 옷옷옷옷 v cope 4:55 are told. Two tests of who stood by the flag failed rows he has marked (Men v Crew 0:22, "Men holds for 1:47ish"; 옷옷옷옷 v RACK 0:21). Book v OG 10:56 not built: that flag's first pickup is not at its spawn in the replay.
- First checkpoint (R-583, R-580, R-581 against the engine before the session, 01b18c7): 34,164 plays to 33,911; numbers situations 4,254 to 4,114 (143 gone, 118 of them "from players split elsewhere" of 10 or 12 s; the brief rows from players elsewhere 386 to 268); 373 flag and opening plays told otherwise in 127 matches, nearly all a hand-on named; eight rows "sent for the flag left lying". Flag cards written again on it (`--site`, 63): six ask to be marked again, five are unmarked, two of Men v Crew are gone.
- Rows he had graded that change, put to him as four questions: no longer told, Men v Crew 23:30 and Men v hold 12:46 (Visible, correct), HC v Team 11:34 (Weak), hdm v hook 6:52 (history); told otherwise, the openings of Men v NwAy (Classic: "brought up by Mes/A, handed to 8 Monk") and 옷옷옷옷 v hdm (Visible: the flag put down at 0:03, the Warrior sent for it at 3:15); hook v hold 4:10 (history) says a flag in hand again.
- TFS v DMG 22:44, built (branch, `Moments._split_candidates`, `_numbers`). Nobody of DMG is dead there (the earlier note was wrong): the last player of a split whose others were given to the main fight was told as a lone split with eight defenders while the main fight counted them all. The candidates are read again with the sides given until they settle, and a defender with no split player left to defend is in the main fight. The game now reads DMG's run of 22:21 with its main team a player down in TFS's pit.
- Two small flag faults (branch, `jobs`): "put down" for a first flag neither capped nor returned (it read "None at 6:53"), and two first flags are "neither before the other" only when both set off by 0:46 (One v Crew: a play of 6:37 that ended at 1:14).
- The kinds that follow, stage 1 (branch): `at_told` on the push, held-in-base and base res plays (no play changes), `cases.py pushes` and `cases.py held`. Pushes, 709: U1 to U3 and U5 hold (two or more stop the flag more than one, 31% to 14%; the main team more than players; a dead flagger; a stopped flag is +0.45 flags), U4 not clear. Holds, 1,415: H1 to H5 hold (longer, more NPCs; a player down, more NPCs; two down, more deaths; the res near, a shorter hold and fewer NPCs).
- Last checkpoint (every counted match, c6d5a06 and the position record): 564 matches, 33,892 plays, no errors; self-check 20 in 6 to 6 in 4; split or numbers rows moved in 17 matches, flag or opening rows in 48, none in a graded game; 313 Classic rows pass, fourteen truths hold. The seven reports are written on it; the flag cards are those of the first checkpoint. Filed: R-583, DEFINITIONS, CLAUDE.md, the key.

## 2026-11-21, night (a new chat): the picked rows of R-572 put to him; no engine change
- A full run of the branch as it stood (ab1d7fe): 564 matches, 34,272 plays, no errors, self-check 21 in 7, as at the last checkpoint. Nothing built; nothing changed on `bundle-4`.
- Like moments searched over every match for the five faults seen in one game, from the plays, the flag lives and the push records (two passes of about a minute each: `Moments` without the plays is cheap). Put to him in the chat with date, guilds, hall, length, time and link; listed in HANDOFF "Open for Denning" until he answers (then set p3 of the key).
- Men v hold 18:06 and 6:48 are rare shapes: six rows and one row like them in 564 matches. Men v RACK 12:06 and Men v Crew 8:18 and 20:10 are one shape, numbers "from players split elsewhere" for 10 to 12 s: 409 of 2,083 such situations; of the 11 he has graded none is Classic (4 No decision, 2 Weak, 5 Visible), against 5 Classic of 10 at 13 to 20 s.
- HC v hdm 5:56: the flag lay from 1:37 to 5:57 and was taken up by the same Water Ele (not another player, as the key's reading said) and capped at 6:17; 32 caps in 29 matches follow a flag left lying 30 s or more with no flag play told at all.
- Men v Crew 12:26: Crew's Water Ele capped at 12:23 (the run from 11:32) and set off again at 13:17; the row pairs that later run with Men's Derv taking up at 12:26 the flag the Ranger put down 6 s before and holding it back 1:51. Asked which he meant.
- TFS v DMG 22:44 diagnosed (twelve of the 21 self-check counts): a lone player whose team is dead is told as a split under a full collapse and at once as the main fight's "1 v 8". Not built this session.
- His answers the same night, R-579 to R-582: a player away from his fight under 12 s has not left it ("Yes, I agree"); the Derv taking up the Ranger's flag is the same run ("b)"); a player sent for a flag left on the field is a flag decision; Men v hold 6:48 dropped, 18:06 held ("players on the way to collapse ... but I'm not sure. This seems rare"). Filed: set p3 of the key (nine rows, four open checks), the checks of f1-572c-26 retired, five games added to the development set (69).
- R-579 tried and taken out (branch unchanged): a stay through a gap of 12 s or less in `_numbers` removed Men v RACK 12:06 and Men v Crew 8:22, but changed 61 numbers situations on the development set (49 moved or joined, 12 gone), joined Men v Crew 24:34 (Classic) to 23:30 and raised the self-check from 0 to 4. Development set as it stands: 313 Classic rows pass, none fail.
- R-579 built (branch, `Moments._numbers`, `M._stayed`), to close a difference only: where the fight is level with the players who have not left counted, nobody is up. Development set: 5,760 plays to 5,740, numbers only. Every match: 34,272 to 34,164 plays (54 numbers situations fewer, no other play changed), no errors, 313 Classic rows pass, fourteen truths hold, self-check 21 in 7 to 20 in 6. Men v RACK 12:06, Men v Crew 8:18 and hold v hook 12:56 closed in the key. The brief rows, 409 to 365: most are a player arriving, not one who stepped away (Men v Crew 20:10, Men v hook 2:20, Book v Crew 5:08 still told).

## 2026-11-21, evening (a new chat): who pushes a flagger rebuilt; the flag held at home; the base res at the footmen; R-573 to R-578
- His answers. R-573, "I agree with your four corrections": a player who hits or casts on the flagger pushes him; so does a player who travels with those players, such as the monk healing them; not a player who is only nearby because a fight with the flagger's helpers is there; the main team moving onto him is the whole team's push. R-574: on Isle of Jade a team at the footmen is not in the base at a base res. R-575: players walking through Jade's portal during the fight are part of the main fight on either side.
- Built R-573 at the root (branch, `Moments.flag_pushes`; `jobs._push_not_split` asks that every split player is on the flagger, no longer that nobody else is). On him: inside an aggro bubble for 6 s, or having left his own main team for him, or from range landing more on him than on the rest of his team (the caster at range is the push when nobody is nearer: hold v RACK 12:42, Classic); travelling with them: inside the bubble trading with nobody else, or having left his main team and coming to the flagger; a flag held in hand at the stand for 15 s is not pushed; a push begun on him on his own goes on while their main team stands on him on his own ground.
- His rows: HC v Team 1:30 no push; 5:26 Hammer and Stand Mes; 8:18 Hammer and 8 Monk; Men v RACK 1:08 the main team; the numbers row HC v Team 1:28 with them. Three rows he had graded correct say another number (HC v Team 0:40 two, Men v hold 3:04 two, HC v hdm 14:24 one): "Yes". HC v Team 6:04, his "from about 5:25, three players", withdrawn (R-577: a runner who has just capped and is hit leaving the stand is not yet the flagger; "he is flagger only from 5:48").
- Built R-574 and R-578 ("Yes, it applies to all of the halls you mentioned"): `base_res.footmen_in_base` false in `hall_features.json` for Jade, Warrior's Isle, Weeping Stone, Meditation, Wurms and Solitude (footmen 5,600 to 7,100 walked from the res shrine), read by `Moments.caught`. 1,084 base res rows to 1,072 over every match.
- Built R-575 (branch, `Moments._reach` in `_near` and `linked`): on a hall whose teleporters work both ways (Jade, Nomad's) the two ends of one are a step apart. A first try was taken out for moving Men v Crew 24:34 (Classic) to 24:26 and breaking cope v Team 13:34 to 14:46; looked into, both are his ruling at work (Crew's first players through the portal onto Men's seven; cope walking through it, a player down only from 13:52), so that row's check starts 6 s sooner and two history checks are retired. With it, a numbers stretch that lies wholly in a stand-off (R-405, `standoff_at`) is no numbers advantage (`jobs.numbers_plays`): Men v Crew 14:24, where nobody is through the portal. Men v Crew 15:10, cope v Team 6:04 and 11:56 no longer told; 7,263 numbers plays to 7,222.
- The flag held at home. First not built: "a carrier who stays with his team is no runner" would have undone Men v hold 8:06, which he had called an unsuccessful flag run; put to him with cope v hold 14:09 and Men v Crew 18:21. R-576: "I think Men v Hold should also be no flag run."
- Built R-576 (branch, `Moments._held_carries`, `held_at`; `_runners`, `_runner_runs`, `travelled`, the boost's flag on its way): a carry in which the flag does not leave its own ground, nor by a hand-off, while all his team but one at most is on that ground with him and five or more of the enemy are in his base. Two forms dropped on the way: "with three of his team" alone lost HC v cope 2:53 (Classic: cope's Hammer A back from the fight, stopped at his door) and "his team at home" without the enemy in the base lost Men v Crew 4:53 (Classic: the Ranger brings it to his footmen, the Derv takes it on).
- Development set, first reading to last: 5,219 plays to 5,184. Push plays 167 to 164 (main team 38 to 28); seven flag rows gone and one new, four boosts "no runner"; four base res rows gone; on Jade and Nomad's 45 numbers rows gone and 38 new with the portal, then seven situations gone as stand-offs; one split new (cope v Team 2:44). The key: twelve open checks closed, one withdrawn, two history checks retired, p2-4 turned round at his word (f1: 30 open to 18).
- Checkpoint (every counted match, this engine): 564 matches, 34,272 plays (34,376), no errors; self-check 21 in 7 as before; 313 Classic rows pass, none fail; 130 history rows hold, the same 3 do not; fourteen truths hold; gate 12 of 12 and 63 of 105. Reports written again on it (`flag_ladder`, `flag_cases`, `split_cases`, `main_fight_cases`, `numbers_cases`): splits 1,932, six of seven readings hold; the main fight 2,821 situations, four of six hold, the side up +2.5 win points 180 s on with their split in its base and +0.8 the minute before; the flag advice test all but unmoved. Flag cards written again (`--site`, 63): two ask to be marked again (HC v Team 3:42, HC v cope 0:30: "the data favours holding off" back to "no clear difference", the range's edge crossing zero) and three are new, game 15.

## 2026-11-21, later (a new chat): game 15, Men v NwAy, graded and filed; splits ready; no stay job at the opening; the split family read in both halves; R-563 to R-572
- His three answers. Men v hold 19:38 (R-561) is graded Visible (key f1-572c-63). R-563: a defence that crosses still fighting is told from that fight on the enemy's ground: "Leave it as built"; the fight clause of R-562 is his now. The engine's 10:40 stands for his "around 10:36" for Men's five ("Yes").
- Game 15 (c19f13e3, 19 September, 15:59; rows of engine 7e54f33) filed in the key, set f1: 36 situations, 32 Classic and 2 Visible, every one read Correct; none added as missed; two left without a grade (12:11, Men single run (Mes/A) and NwAy stays; 12:12, the boost row of the same run). His grade against the confidence: Classic 23 high and 9 medium, Visible 1 and 1. All eight split rows Correct (seven Classic, 10:40 Visible). Calls under them: 52 correct, 1 incorrect, 16 not marked (most of them the draft calls of who came and went).
- The one call marked incorrect, 0:00, "NwAy [the first flag: stay]: Kill with the two extra players before their flag is in": "they don't have 2 extra players" (put to him, then R-565). The reading of the game at 26116a5 was the rows he marked: the same 71 plays at the same seconds.
- The other half, the main fight while a split is out (R-570; branch: `track.splits` on every numbers play, `cases.py main-fight`, `data/model/main_fight_cases.json`; no play changed on every match). 2,813 situations in four scenarios (up, their split in our base 1,003; down, ours out 893; down, theirs in our base 471; up, ours out 446); 622 with no told split on the ground and 252 trades set aside. Four of six readings hold (the side up kills more often, 33% against 21%; under-defending costs pit NPCs, 0.98 against 0.82 in 3 min). The trade: the side up at the main fight is ahead by +2.8 win points 180 s on (1.4 to 4.1) with their split in its base, +2.4 (1.1 to 4.0) with its own out, but was already +0.9 and +0.8 ahead in the 60 s before: partly who is up. R-571: a player who died on a split is no call (41 of 266 "fewer on the split" rows, teams at 30% and 2.3 kills down); told apart, like spots: two calls of fourteen clear, both worse (down with their split in our base, falling to footmen -5.2 against staying, -9.2 to -1.2; up with our split out, falling back -12.7, 30 cases); held out, one of twelve. No advice. No more matches until the engine is ready (his); next, what is left before training (R-571), the engine substantially finished before the merge (R-572: the two faults seen in two games, picked rows for those seen in one, the other kinds of play, the measurements).
- His answers the same morning. R-564: the split plays are ready; the two rows without a grade stay so. R-565, "Option A": a team that runs no first flag carries no stay job at the opening, only "Get the first flag in".
- Built R-565 (branch, `flag_plays`): no flag play for a team that stays while their first flag comes up from the gates. On the development set 11 plays gone, each that call, nothing else moved; on every match 34,456 plays to 34,376. Three opening rows of the key asked for the play that is gone (Men v NwAy, RACK v hdm, 옷옷옷옷 v RACK): their checks retired with the reason and written on the opening play; `review.py file` no longer writes a retired plain check again.
- The split family, the answer to a split (branch). Every split play carries `split`: its clock from the second it is told, its numbers and what its players can do at 0, 15, 20, 30, 40, 45, 60 and 90 s, each stretch with the kind of answer, each side's dead, each main team's place, its own deaths, its defenders', the NPCs it took and its damage to the Lord; and, in its first told stretch, `at_told` (position, the 60, 90 and 180 s record, the 60 s before). No play changed (every match: 34,376 plays the same). `cases.py splits`, report `data/model/split_cases.json`.
- R-566 to R-568: the answers told apart; the first answer read 20 s after the split is told and again at 40 s (his; at 20 s 94% of 1,936 splits are still on their ground and 73% of those defended, at 30 s 88% and 81%, at 60 s 65% and 89%); like spots matched on the list put to him with each side's dead and the split's properties; the game clock (the Amulet's cap does not change from 12:00, his), a split or runner of the defending team at home and which NPCs are left wait as factors. Read at 20 s, six of seven readings hold (undefended takes more pit NPCs, 0.70 against 0.28 in 3 min; a defender within 15 s, 0.28 against 1.00; the whole team kills a split player in 30% against 17% for a mirror); undefended pairs against one player is not clear.
- Checkpoint (every counted match, this engine): no errors; self-check 21 in 7 as before; 313 Classic rows pass, none fail; 132 history rows hold, the same 3 do not; fourteen truths hold; gate 12 of 12 and 63 of 105. The flag and numbers reports were not run again (80 opening positions fewer under the prices; no card changes by that, R-541).
- Like spots and the other factors (sections E and F; R-569: "no answer" told apart as a defender on his way, 275, and nobody coming, 202). No answer differs clearly from the commonest at any size of split (one player against a damage player defending: on his way +2.4, -2.0 to +6.8; nobody coming -0.2; three: one defender +3.7 against a mirror, -2 to +9). Held out, one test of twelve shows a gain (four or more, 60 s, +4.5, 1.6 to 8.0): no advice. Factors, matching the split or more against fewer, 55 rows: one beyond 1 in 100 (a split of four or more without a monk, 46 cases), ten beyond 1 in 20, none the same way at two sizes; the game clock only for four or more, the base res nowhere. Two faults caught and taken out: a table that drew matches again over spots sharing their nearest cases (ranges a tenth as wide), and `_flag_rows` asked from inside `split_plays`, which kept half-built runs and moved 30 flag plays of the development set (now asked in `plays`). Every match: 34,376 plays the same.

## 2026-11-21 (a new chat): his answers on the three split readings; when a split starts; R-560 to R-562
- His answers to the three readings put to him on 2026-11-20. R-560: a split stays a split until the rest of its team comes to the same fight, by whichever door, and is the main team's push from there (HC v Team 12:32 is a split of three joined by the 7 Monk, his "full mainteam push of 6" replaced; Men v hold 10:40 a split until the others come in by the front, a pincer). R-561: players left at the enemy's door when the larger part of their team forms elsewhere are a split (Men v hold 19:38, his No decision mark withdrawn; Men v Apes 7:10 the same); the engine's collapse stands. Neither needed building: both are what `split_plays` read. Three rows amended in the review key (f1-9b5c-38, f1-572c-63, f1-572c-36); six open checks closed.
- R-562: a split starts when its players are committed and the enemy can know they are going for nothing else. A player who was not defending is committed as he sets out (the Ranger of Men v RACK 13:52); a defence that goes out after the split it defended, still fighting it or not, only once its most forward player has passed the last way off to mid (Men v hold: "from around 10:36", not the crossing at 10:24). Claude's guess of 2026-11-20 (a split from home is told at the enemy's door) was wrong.
- What the replay shows at Men v hold 10:24: four of the five had defended hold's split and chased it out by the back, killing its Fire Ele on the half-way line at 10:28, then ran in; the Hammer passes hold's labelled collapse route at about 10:38 and the walk says 10:40.
- Built (branch 26116a5). `Hall.past_turnoff`: no way off to mid is left ahead of a player when the walk to the stand, along the rest of his way to the enemy's nearest door, has no low point still to come (read on every hall from the walked distances; the collapse routes are labelled on 8 of 14). `split_plays`: the players of a record who had come to the defence of an enemy split before they joined it (`was_defending`) are told from the first of them past it, or from when enemy players have been on them for 12 s on the enemy's ground (a split fight of its own, R-365), and take the door they then come to; everyone else as before.
- Two forms were dropped on the way. "The stand is nowhere nearer on the rest of his way" lost every split on a back path with no way off (Corrupted Isle: the stand is nearest at the door itself). Without the fight clause, fights of a minute and more on a back path were told nowhere (Crew v True 1:00, 4 v 4 for 88 s; RACK v OG 15:54; Book v One 22:48): 12 rows lost, now 4, each a lone player who never got there.
- Checkpoint (every counted match, engine 26116a5 against 6048fde): 564 matches, no errors; plays 34,461 to 34,456; of 4,956 split rows 100 start later (middle 10 s, 2 to 26 s; Uncharted 47, Corrupted 25, where a defence gone out is now told from the crossing and not from 4 s after it left) and 4 are gone, in 65 matches; no flag, numbers or other play moved. 281 Classic rows pass, none fail; 132 history rows hold, the same 3 do not; fourteen truths hold; gate 12 of 12 and 63 of 105; self-check 21 in 7 as before. The flag and numbers reports were not run again (no such play changed).
- His Solitude case (a defence that turns the fight and goes out still engaged) is told: Book v Crew, 16 September, Crew's four at Book's base 3:18 to 6:56 and Book's four out as a split against five at 7:04; True v Crew, 6 October, 4:18.
- Open with him: the grade of Men v hold 19:38 (he said only that it is correct); whether a defence that crosses still fighting should wait for the way off (as he put it) or be told from the fight (as built).

## 2026-11-20 (a new chat): the flag advice cards marked; four faults in the flag reading fixed; numbers from kills withdrawn; the split readings; R-548 to R-559
- His marks on the 61 cards of the twelve f1 games (engine cb7c78a): told correctly 58, partly 2, incorrect 1; the reading makes sense 59, unsure 1; his own call send 32, hold 24, no difference 2, does not know 1. Against the reading at 15 s where it was clear and he chose send or hold: the same answer in 27 of 33 (the data for holding off and he would send: HC v Team 11:18, Men v Crew 12:26, 옷옷옷옷 v RACK 1:41, HC v hdm 10:04, Dz v Team 4:37; the other way: Men v hold 3:54). The three corrected cards are set c1 of the review key.
- R-548: a runner who turns for home, comes back to the fight and then goes sets off when he goes for good. R-549: his own call has two ways to send (at once; look for a kill first, then send), and a card that says something else is marked again with his earlier marks kept.
- Built (branch e60a56d). `run_starts`: a reading the walk home passed over is asked what the player did; he came back when he had left (an aggro bubble nearer home, R-464) and gave up more than half that ground. 43 of 4,252 runs set off later, by 1 to 46 s; hold v RACK 10:52 is now RACK's Air Ele 2 at 11:00 and hold's Earth Ele 5 s later (the Visible row f1-d492-29 holds now). A first form by the half alone moved Team's Monk 5 at HC v Team 11:18 (a Classic row) and hold's Earth Ele at hold v RACK 3:58, steps of some 400 toward home and back: those are read as before.
- `flag_plays`: runners ordered strictly (the 2 s of grace told a pair of runs from both sides: 110 answers had a runner gone before the run he answered, none now; flag plays 5,437 to 5,371); the two first flags stay the opening's; an answer before its run stops the run (R-460). On the play and the card: their runner waited back at his spawn from the gates (Men v RACK 0:51; the run record itself unchanged, it is a Classic row), a team's first flag capped over theirs, and a team's own flag already up the field (`Moments.flag_up`, from the flag's life: 124 of 3,056 flag plays; Men v hold 2:07 and 3:54). The stay he graded Classic at 2:07 is still a stay: whether such a spot is the flag-in-hand decision is put to him (they are 70 of the 1,260 cases with us holding the stand, and section 8 reads the same without them).
- Checked on every match (564, no errors, self-check 7 in 5 as before): 281 Classic rows pass, none fail; 132 history rows hold, the same three do not; fourteen truths hold (T7 +0.30, T12 +0.43); gate 12 of 12 and 63 of 105; line-up not run. Outside flags the later set-offs move 93 split plays and add 14 numbers plays.
- The ladder: the rung "ours set off before theirs" is gone, the others within 0.03 of a flag. Section 8, us holding the stand (1,260): a runner within 15 s -2.0 win points, 15 to 90 s -1.3, none for 90 s +1.1 (-4.3 where their flag got in, +6.9 where it did not); them holding it (533): +1.7, 0.0, -0.2. Held out, the answer read at 15 s: better at 60 s (+1.3, 0.6 to 2.2), 90 s (+1.2, 0.1 to 2.4) and 180 s (+2.6, 0.8 to 4.5); one build, three of some eighteen tests, not yet a gain to call. Read at 30 s: nothing. Run again or not, 180 s on: +1.5 (-2.0 to +4.6). Their boost: +7.0 (3.3 to 10.6).
- The cards written again (60: the mirror card at hold v RACK 3:58 and the 10:52 card gone, the 11:00 card new). The reading at the first look changed on 11 of the 59 others, each between clear and no clear difference, none from one answer to the other: near the line a reading moves with the fit. `cases.py cards --site` now keeps a card's id and his marks, and marks a card `changed` only where it says something else: 13, and one new, wait for him; 46 keep his marks.
- Later the same day he marked the 14 cards that waited (all told correctly; "look for a kill first, then send" on 3) and his notes on three games, missed at the first reading, were filed (key c1-4 to c1-6: hold v RACK 2:34, 4:42, 7:29 are read and have no card; HC v hdm 5:56 is not read as a run). R-550 to R-554: numbers next and its scope; the calls of a team up and down; a res that gets off ends an advantage from kills; no runner with the next flag already up is a flag-in-hand decision (not built); the flag-in-hand and double-run cards held, to be raised by Claude.
- The numbers family, all four stages in first form (branch eca99d4; every other play as before on all 564 matches; 281 Classic rows pass, fourteen truths hold). Every numbers play carries the position, the 60, 90 and 180 s record, its clock with every res in the fight (`_hard_res`), and each main team's step 0, 15, 20, 30 and 60 s in. `cases.py numbers`: 2,417 situations in scope. The readings hold: up by two or more kills more often than up by one (79% against 66%); the base res 60 s or more away against under 30 s, 74% against 60%, and 62 s against 44 s. R-555 (a res that levels the fight ends the advantage unless that team dies again within 12 s; 1,613 res measured: a death again within 12 s in 28%, then 2.23 deaths in the next minute against 1.26) needed no engine change: what Claude had told him was a fault was teams still down after the res. R-556: the call is read 20 s in and told again at 60 s; a call is judged only against like spots (his point that teams retreat to the pit because they are already losing: they start at 13% to win). Like spots, on matches the advice never saw: down from kills better at 60 s (+3.0, 0.3 to 5.6) and not clear at 90 and 180 s; up from kills too few on one side to call; a runner away or players on the way, nothing. No gain to call. Cards: 63 in the twelve games (7 situations he graded Weak or No decision left out; no clear difference 38, against the data 14, with it 2, no reading 9), on a new view, Model > Game review > Numbers advice. Then, at his challenge, R-557: a numbers advantage from kills is no decision family (the team up keeps killing and follows: 70% unmoved at 20 s, 78% of advances behind a team that fell back; the team down's choices read as near forced: a res comes early or mostly not at all, 23% by 20 s, and falling back changes the next 40 s by nothing the data can tell). The cards are not marked, the view and `numbers_cards.json` are off main, the record under them stays; the res, giving ground and fights in general go on the execution list. Splits next.
- The split readings he approved fixing (branch 7e54f33; R-558 the family's scope, R-559 one fresh game graded before he says splits are ready). Built: the rest of a split's team read at the second (R-439), so a main team that comes to its split ends it (Men v hold 11:10; xxx v NwAy 12:20); a player left on the enemy's ground by the others of his split who trades no damage while alone is not splitting on (R-381; Men v hold 9:56); a collapse that kills within seconds is told, by players come from their main team's fight and not by the base res (NwAy v ohno 5:24; Team v BcS 18:11 stays no collapse); a death after a turn belongs to the collapse alone (QenK v Fun 6:37). Every match: 564, no errors, split plays 14,925 to 14,557, 281 Classic rows pass, the same 132 and 3 history rows, fourteen truths, gate 12 of 12 and 63 of 105; self-check 21 in 7, twelve of them one stretch (TFS v DMG 22:44); flag cases 4,277, the flag cards not written again. Nine open checks closed. Tried and taken out: the head of a push read a minute ahead (fails Men v hold 10:40, Classic), players who stay where their push stood (Men v Apes 7:10 reads against it), a split ended when the team stands together round it (340 rows moved on the development set). Held and put to him: HC v Team 12:32, Men v hold 10:24, 18:06, 19:38 and 6:48. hold v RACK 2:42: the split of three is the rows beside it, graded Classic. Men v NwAy on Corrupted Isle is back on the page as game 15 for him to grade.

## 2026-11-19, later morning (a new chat): the timing ladder, a check of the flag readings (R-545); three faults found and fixed (R-546)
- R-545: before more is built, check that the run, stay and timing readings go with flag advantage; a report only; the 45 s read back for this check alone. Built (branch 08a1a3e): `cases.py ladder`, and on every flag play the raw record from their runner's set-off (`track`: flag lead and holder of the stand every 15 s, the second of every cap and boost). Every play otherwise the same on all 564 matches.
- What holds (2,934 runs of theirs, 453 matches). With us holding the stand and their flag in, the tally 90 s on falls rung by rung (within 15 s -0.33, 15 to 30 s -0.52, 30 to 45 s -0.53, 45 to 90 s -0.99, later or never -1.19), and from the caps their flag holds the stand 47, 51, 54, 64 and 105 of the next 180 s; their boost lands in 16 to 19% for any answer within 90 s and 53% after. With them holding it their boost lands in 26, 29, 40, 44 and 62%. Each second later our runner sets off, our flag goes in 0.80 s later (0.75 to 0.85). A flag of lead is worth +0.41 boosts in the next 300 s (0.35 to 0.48).
- The faults. (1) The stand read on the whole second missed a cap recorded within it: 839 positions said they held the stand we had just taken, 66% of the 1,269 filed under "they hold the stand". (2) In 793 cases our runner was already out when theirs set off; the decision exists only from our cap, a middle 29 s later, yet 649 of the 2,342 "no runner yet" reads at 15 s were these. (3) Reads counted from the set-off, windows and position from the second the run is told: 5 s or more apart in 41%.
- Smaller. The 60 s window from the set-off is arithmetic for the later reads (a flag sent by 30 s could be in by then in 9%, by 45 s in none); counted from the read every cell points the right way but 45 s at 180 s. How long their flag should take is foretold within 10 s in 44% (middle 5 s over). Over every case "later or never" looks better than "45 to 90 s" only because half those runs of theirs never got in (R-542's effect).
- R-546, at his word ("Yes" to each): one clock, their runner's set-off, for reads, windows and position; a team whose runner was already out decides from its cap whether to run again, another decision; the stand read with the cap of its own second. Built (branch b3ecdc8): `clock.anchor` and `from_cap` on the flag plays, `_state`, `cases.py` (scenarios "our flag just in, theirs still on its way"), T12 without the other decision.
- Checked after R-546 (branch b3ecdc8): every play as before outside `state`, `after` and `clock` of the flag plays; 281 Classic rows pass; fourteen truths hold (T12 +0.45, from +0.29); gate 12 of 12 and 63 of 105; line-up not run again. His given holds in both halves (no kill, no boost: a runner sent +1.1 win points us holding the stand, 0.0 to 2.2; +2.6 them holding it). The advice on those reads still said "hold off" in 862 of 1,308 with us holding the stand, and he asked how that squares with the ladder.
- It does not, as first told: with no runner for 90 s (499) their flag got in in 258 (flags -0.96, win points -4.4, the worst answer) and did not in 241, teams that started at 76% to win with their morale at -53 (+7.0). The nearest cases were not near: "none" neighbours started 6 points of win chance above "sent" ones. Built (branch, this commit's parent to head): the chance of winning matched on; a call's nearest cases set level with the case read; `before`, the position 60 s earlier, on every flag play; `level_check`; section 8, what followed each answer as it fell (the form he found clear). Every play as before.
- On that footing. The 60 s before is level between the answers in every scenario. Us holding the stand, no runner at 15 s less a runner, 180 s on, at the same position: +2.1 win points (0.4 to 3.8); them holding it -0.8 (-2.7 to +0.8); at 30 s and for "run again or not" nothing. As it fell with them holding it: a runner within 15 s flags +0.52 and +2.0 win points, none for 90 s -0.03 and -0.1 (their boost 0.51 against 0.16). Held out, the spot-by-spot advice: better at 60 s (+1.2, 0.7 to 1.8), not clear at 180 s (+1.2, -0.2 to +2.7); their boost +5.9 (2.5 to 9.9). Then, at his word (the four stages: readings, the general table, the other factors, the sentence for one moment): section 9, what holding off is worth by what a team can see (us holding the stand: up on numbers +4.0, 1.5 to 6.8, even +1.1, down +0.4; the weaker team +5.1 against -0.9 for the stronger; little else separates), and `cases.py cards`, every flag decision of the twelve graded games as sentences (60 at the first look: the favoured answer 28, no clear difference 20, against 11, an unusual spot 1; branch 5d6c0e3 to head). A verdict only where like cases stand round the case; held out at 180 s still not clear (+1.0, -0.6 to +2.7). At his word the sentences are on the site: Model > Game review has a second view, Flag advice (`review.js`; `flag_cards.json`, `flag_card_marks.json`), where he marks each card (what happened, the reading, his own call); checked in a browser, saving included. From his first look (afternoon): who ran first is now read by the set-off (hold v RACK 11:00: 130 answer plays had our runner setting off before theirs; branch 26b0fde, 214 flag plays gone and 163 new by content, 281 Classic rows pass, fourteen truths hold); every number on a card is said with whose it is, and a cap landing seconds after is said; his own call has "It makes no difference here" and "I don't know" apart. On that run: no runner at 15 s less a runner, us holding the stand, +1.8 (0.2 to 3.2); the numbers factor no longer separates (up +3.0, -0.2 to +6.2). R-547 (the stand is read at the moment, a cap about to land said with it). A runner's set-off is no earlier than he lets go of the flag before (branch cb7c78a; the Earth Ele of hold v RACK was read turning for home while carrying his flag to the stand; 86 flag plays gone and 100 new, the Classic 9:19 row now starts at 9:34): on that run +1.7 (-0.1 to +3.3) us holding the stand and -1.7 (-3.6 to -0.2) them holding it.

## 2026-11-19, morning (the same chat): R-544; `cases.py` cut down to what is kept; whether the flag can beat the boost
- R-544: dropped at his word, the measured weights and the six-variable list, the 45 s read, the 120 s window and the reading to the end of their run; kept, the double run. Built (branch bf84adb): `cases.py` rewritten to that (reads at 15 and 30 s, windows at 60, 90 and 180 s, equal weight; our double run its own call), and matched also on whether the flag can beat the boost (their flag in before our boost with us holding the stand; a run of ours in before theirs with them holding it). Every play the same on all 564 matches, the 120 s window apart; fourteen truths hold; 281 Classic rows pass. The report runs in a minute.
- Held out (4,332 cases; the opening, 868, and 1,606 Shadow of Haste plays set aside). Their boost: +9.1 win points 180 s on (4.8 to 13.8). Their run, read at 15 s (2,808): matching the advice better at 60 s (+2.9, 1.9 to 4.2) and at 180 s (+4.8, 1.9 to 7.7, the advice "no runner yet" in 654 of 756; in how the match ended +8.5, 2.1 to 16.4), not clear at 90 s (+0.5); read at 30 s (2,015): nothing clear. The 180 s reading has now held on two builds of the matching; it is still one of ten tests, and held-out is not cause.
- His given again. Flags: +0.29 (0.22 to 0.36). The other half, a runner sent by 30 s less none, 90 s on, with nobody and no NPC dying: us holding the stand -0.3 (-1.4 to +0.7), and +0.2 where their flag should be in before our boost (the gap in own boosts landed halves, 0.19 to 0.10); with no boost landing for either side either, +1.0 (-0.1 to +2.0) with us holding the stand and +0.7 (-0.2 to +1.6) with them holding it: his way, not clear. With them holding the stand a runner sent is ahead 180 s on (+2.4, 0.7 to 4.2).
- At his word ("Let's do both. I also don't see what the advice actually was"), three sections added to the report (branch b8d6dd9; no change to the reading). What the advice was, read at 15 s and judged 180 s on: with us holding the stand, hold off in 650 of 1,417, where we are winning the fight (up on numbers 46% against 35% where nothing is clear; on their side of the stand 41% against 18%; their morale -40 against -9; their runner a backline monk 2% against 16%); 570 held off (+1.9, 0.9 to 2.8) and 80 sent (-1.8). With them holding the stand, send a runner in 81 of 1,036 (their boost 50 s away against 81; our morale -44 against -8); 10 did. What teams with no runner at 15 s go on to do (us holding the stand, 1,191): a runner by 30 s 12%, later with their flag still out 19%, once their run had ended 25%, none in 90 s 41% (their flag in 50%, a kill within 60 s 44%); a push on their flagger in 17 to 20% whatever the path. Where the advice says hold off, holding off less sending is +3.6 (0.9 to 6.4), and +1.9 (-1.2 to +4.9) where their flag got in: their flag got in after 69% of the holds and 94% of the sends.
- The run in answer, as it fell (1,416 runs set off while their flag was out): our flag in 81%, taking 1.26 times a clean run. Their team's snares: 1.19 times with the fewest third, 1.35 with the most, whoever holds the stand; flag in 87% against 77% with them holding it. Our runner's speed skills show nothing. By who was sent, 180 s on: an 8 Monk +3.2 (1.1 to 5.2; flag in 70%), a Warrior -2.7, a Hammer -2.2, a Dervish -1.4, an Air Ele -2.8 (flag in 67%); self-defence on his bar +0.8 against -0.8 without. Who is sent follows the spot, so these say where to look.

## 2026-11-19, after midnight (the same chat): the weighting options, R-541, R-542, and the fault in the call's timing
- R-541: the opening is a different decision (bring a flag or not, leave a player back, who): out of the cases. R-542: his given, that a stay leaves a team further behind on flags and, with no kill or other gain, worse off.
- The answer to their run, held out, by how the matching counts (branch 9ba6fe7): the first eight variables -0.1 win points 180 s on (-2.1 to +2.1); all fifteen at equal weight +1.0 (-0.7 to +2.7); measured weights +0.8 (-0.7 to +2.5); six chosen +0.7 (-1.3 to +2.6). None shows a gain; the weights are not the fault.
- His check found it. 90 s on, a stay is 0.25 of a flag further behind than a single run in answer (-0.32 to -0.17 with us holding the stand, the same with them holding it); by 180 s 0.06. Yet over every case a stay looked 1.9 win points ahead, because their flag does not get in after 35% of stays (305 of 863, us holding the stand) against 9% of runs (51 of 599): a "stay" is read from having sent nobody before their run ended, so their runs that came to nothing fall to it. Where their flag got in, a stay is 0.50 of a flag and 1.0 win point worse 90 s on (-1.9 to -0.0), 1.3 worse at 180 s (-2.7 to +0.1), and the advice turns from "stay" to "single run" (94 to 173 of the clear cases). Our runs set off a median 17 s after theirs, 71% within 30 s; 38% of their runs we "stayed" for were over within 30 s. To build at his word: the call read at a fixed second, how long their run will take as a matching variable, 90 s beside 180 s.
- R-543, built (branch f1ac7f4): the answer to their run read 15, 30 and 45 s after their runner set off (their run still under way, nobody sent by the read before; a runner sent by now against none yet), judged at 60, 90, 120 and 180 s; every flag play carries the clock of both runs and how long their flag should take. The four windows cost nothing to read (the run over every match takes as long as before; the report 1.5 minutes). Every play otherwise the same on all 564 matches. T12, his given on flags (R-542), added to the known truths: fourteen, all hold (a runner sent by 30 s is 0.28 of a flag ahead 90 s on, 0.22 to 0.33).
- What it shows. In flags a runner sent by 15 s is ahead by 0.24, 0.39, 0.27 and 0.19 at the four windows with us holding the stand (0.23, 0.15, 0.05, 0.19 with them holding it); in win points the two calls are level (+0.1 at 90 s, 0.0 at 180 s over 2,457 cases). The second half of his given, with nobody dying, is not clear (-0.1, -0.7 to +0.5): the flag part is there (2.2 win points with us holding the stand) and is offset by own morale boosts, which land more where nobody was sent (0.23 against 0.04 in 90 s; their flag fails more there, 21% against 12%). Held out: read at 15 s, matching the advice is better at 60 s (+3.1, 2.0 to 4.1) and at 180 s (+4.6, 2.1 to 7.5; advice "no runner yet" in 608 of 693), not clear at 90 and 120 s; read at 30 s, better at 60 s only; read at 45 s, nothing clear. Thirty-six tests were run, so one or two would read "better" by chance. The three weightings agree in all but three cells.

## 2026-11-18, fourth session (night): game 14 filed; game 13 taken out (R-537); the checkpoint run with the part-run; no engine change
- Dz v Team on Druid's Isle filed (game 14; rows from engine 5dd5a09): Classic 22 (confidence high 8, medium 12, low 2), Visible 2 (both medium: Team's back door splits at 6:22, "no real fight" and unclear, and 7:38, too brief and unclear); all 24 read correct; calls 48 of 48; the 7:16 numbers row told as context left as it stood; no missed decision; nothing to fix. By kind: flag 7 of 7, numbers 3 of 3, opening 1, push flagger 1, split 12 of 12. The first game on a hall not graded his new way before.
- R-537: Men v NwAy on Corrupted Isle (game 13, c19f13e3) taken out unmarked at his word ("I don't think we need to at this point"; "remove Men v NwAy from page"): off the page, out of set f1 and the development set (63 games), nothing built against it. Corrupted Isle, Weeping Stone and Isle of the Dead stay ungraded his new way.
- Checkpoint run (every counted match, engine 5dd5a09, the first with the part-run): 564 matches, 34,913 plays (34,698 before), no errors, self-check 7 in 5 matches (as before). Flag plays 5,474 (5,575), 1,491 set aside for Shadow of Haste, 3,983 usable (4,058): their single run answered by a single 1,564 (366 of them the first flag), a stay 1,445, a double 172, a flag in hand 153; their double run answered by a single 329, a stay 158, a double 93, a flag in hand 69. Split plays 14,925.
- The known truths on that run: thirteen, all hold (T7, a single run in answer against a stay 90 s on: +0.29 of a flag, 90% range 0.24 to 0.34; it was +0.31 before the part-run).
- Now (development set, 63 games): 281 Classic rows pass, none fail (259 and the 22 of game 14); 129 history rows hold and three do not, as before; set f1 15 of 50 open checks hold, p2 0 of 3; self-check 0; gate 12 of 12 and 63 of 105; line-up and comms 530 of 583 (91%): each as before the part-run.
- R-538, his answers on the design of the similar cases (the list of what makes cases similar, halls matched by the length of the flag run; the better call by hard results priced in the chance of winning; a floor of 30 plays and 15 matches). Built on the branch (76df8c0): `cases.py`; every flag and boost play now carries the position and the fixed 90 and 180 s record at the second its decision arises; the state holds the NPCs lost so far; the record holds death penalty and morale boost apart. Every play is otherwise the same as before (checked play by play on all 564 matches); 281 Classic rows pass; the thirteen truths hold.
- The prices (win points from an even position, fitted without the match priced; 95,024 positions; who wins foretold 82% on unseen matches, log loss 0.410 against 0.520 from strength alone, well calibrated): a flag of lead 6.8, a death's penalty 6.0, a morale boost on all eight 11.1, a pit NPC 4.7, 10% of Lord health 9.5, 100 points of strength 8.7. A footman is left unpriced: worth 0.1 on its own and -6.5 beside the pit NPCs (backwards). With morale as one sum a boost came out worth some 23 points; priced apart it is 11.
- The first held-out advice test, 5,195 cases (1,606 Shadow of Haste plays set aside). Their run and our answer (2,898): no clear difference between calls in about four of five (75 to 100% by scenario); where clear, "stay" (536 of 541); teams that matched against those that did not, 180 s on: -0.1 win points (90% range -2.1 to +2.1): no gain. Their boost 30 s away (1,316): "run a flag" clearly better in 34%; matched +8.4 (3.6 to 13.0) at 180 s, +10.5 (5.7 to 15.6) without the 203 flags only held at home; in how the match ended +4.5 (-4.8 to +13.8), not clear. The opening (804, apart): not clear at 180 s. The double run in answer and the flag in hand are under the floor nearly everywhere. Put to him with three questions.
- R-539 (a build is a fixed state, never a call, but it bears on which call is right in every family: matched on as properties, amending "builds stay out" in R-538) and R-540 (his view of the answer to their run: a run mirrors and should hold even, a stay is a bet on the extra player; the question is what makes a stay pay). Checked on the cases in hand, we hold the stand: a single run in answer -2.1 win points with a narrow spread; a stay -0.2 with a wide one: +7.6 when more of theirs die at the main fight (24% of stays), -0.5 when deaths are even (61%), -11.6 when more of ours die (14%).
- Built (branch df82125): every flag play carries their runner and ours as properties, each main team's place and each team's snares; `cases.py` matches the answer to their run on those and the res clock as well, and prints what tips a stay. Every play otherwise the same (checked on all 564 matches). Held out again: clear advice in 893 of 2,898 ("stay" in 884); matched against not matched +1.0 win points 180 s on (90% range -0.7 to +2.7), against -0.1 on the first eight variables: still no gain shown. As it fell, a stay less a single run with us holding the stand: +1.9 (0.7 to 3.1) over all; +3.7 when up on numbers at the main fight and -0.8 when down; +2.2 at the stand and -0.8 on our own side; their runner a backline monk -1.4 (not clear, 114 stays and 47 runs); with them holding the stand and us on our own side a run is ahead by 2.7 (0.2 to 5.3).

## 2026-11-18, third session (evening): his four answers filed; R-530; a checkpoint run; no engine change
- Men v RACK 18:25: "I was wrong, prot is actually not part of the collapse at all": the open check for the Prot is retired and the engine's reading (the Hammer joins at 18:28, no Prot) binds. Men v hold 17:01: "that timing looks about right for the fire ele split" (told from 17:02): confirmed, binds.
- R-530: a push on a flagger or a split is told by what the players do once the flag has gone (they leave with the flagger or once he has gone: the push; they stay on, "try to take NPCs", or die there: a split). `jobs._push_not_split` as built is his distinction; DEFINITIONS amended; the four rows it was built from carry his answer.
- 옷옷옷옷 v hdm 9:00 and 9:32: "both just artifacts with the clock and both are correct" (R-527). Both marks withdrawn in the key; 9:00 (Classic) binds, 9:32 (Visible) is reported.
- `review.py file` (branch): a refiled game keeps `later` on its rows and missed rows, and lists rows he answered afterwards apart from "to fix first" (game 12 will be refiled when he marks its last six rows; tested: refiling it changes nothing in the key).
- Checkpoint run (every counted match, engine 8882861, counts for his question on going on): 564 matches, 34,698 plays, no errors, self-check 7 in 5 matches. Flag plays 5,575, of which 1,517 set aside for Shadow of Haste; 4,058 usable (single run answered by a single 1,637, a stay 1,412, a double 177, a flag in hand 155; double run answered by a single 339, a stay 166, a double 96, a flag in hand 76).
- Measured for him: the six games graded since the fifth have 153 Classic and Visible rows, 143 read correct as marked and 152 with his withdrawals and the fixes (open: hold v Men 2:34), no decision he had to add. The confidence there: Classic high 82, medium 49, low 4; Visible high 10, medium 7, low 1; no Weak row. Halls never graded his new way: Corrupted, Druid's, Weeping Stone, Isle of the Dead (230 of 564 matches).
- Now (53 games, 4,597 plays; the reading is unchanged): 259 Classic rows pass, none fail; 117 of 120 history rows hold; set f1 15 of 51 open checks hold (three open checks closed by his answers); self-check 0.
- Later the same evening. R-531: the flag plays are ready, the flag family goes to the end. R-532: game 12 stays graded to 9:40; the Jade base res question held open. R-533, built: the known truths, `tools/golden/truths.py` on the branch: eleven truths (his own two and nine of Claude's he approved) and six proposals, each two groups of plays compared with a 90% range over whole matches. Nine hold, none fails. Not clear: leaving before a base res (75 rows) and his own, a solo split defended by a monk dying less often than one defended by a damage player (18% against 15% of phases): killed by the one defender it is 3% against 6%, as he expects; the rest are the pit NPCs and 19 phases where two to five players not counted as defenders kill him in the last seconds, a collapse never told (put to him; not built). The flag truth holds only on the fixed 90 s record (a run in answer 0.31 of a flag better than a stay); on the plays' own ends a stay had looked no worse, because a stay row ends at their cap.
- The two held flag shapes counted over every match (upper bounds): a failed single run in answer by a player defending a split as it starts, 50 of 1,976; a boost "run" not denied while the rest fall back, 207 of 948: both flagged for the leave-out test, examples put to him. Games 13 and 14 exported at his word (engine 9223e30): Men v NwAy on Corrupted Isle (c19f13e3; 35 situations, 68 calls; high 25, medium 10) and Dz v Team on Druid's Isle (15a20f7a; 25 situations, 48 calls; high 8, medium 14, low 2, one context); the page checked in a browser. Development set 55 games: 259 Classic rows pass, none fail; self-check 0.
- Night. R-534: the truths amended at his word (three dropped, five of Claude's added; thirteen, all hold). His marks on nine picked rows filed (set p2; their games in the development set, 64). R-535 and R-536, built after six forms: a part-run is not a flag run (`Moments._part_carries`): a player back at home for a split who carries his flag some of the way on his own ground and goes back to his base (his test, "always true"; Men v HC 0:25, where Hammer B hands it on and joins his main team, is a run); he reversed two of his own marks for it (HC v cope 1:58, Classic; hold v Men 1:06) and confirmed three more part-runs. On 64 games flag rows 805 to 788, part-run rows on splits 22 to 68; 259 Classic rows pass, none fail; 126 of 129 history rows hold; self-check 0; games 13 and 14 exported again with it (unmarked). Held: cope v hold 14:33 (a flag held at home read as a boost runner); QenK v Fun 6:37 and NwAy v ohno 5:24, main team collapses, and Team v BcS 18:11, a base res, each death also left on the 1 v 1 row (for the split family, at his word). Tolkano: no build; its match ids are not derivable. No run over every match since the part-run: the truths are to be run again before the similar cases.

## 2026-11-18, second session: games 10 to 12 graded; R-527; nothing built
- hold v RACK filed (game 10; rows from engine a552659): Classic 57 (read correct 55, partly 1, incorrect 1), Visible 5 (4, partly 1), No decision 1, one context row left; calls 111 of 111; no missed decision; all 27 split rows read correct. HC v cope filed (game 11): Classic 21, all read correct; Visible 3 (2, incorrect 1); calls 46 of 46. 옷옷옷옷 v hdm filed (game 12, graded as far as 9:40; six rows unmarked): Classic 12 (10, incorrect 2), Visible 3 (2, incorrect 1); calls 17 of 17.
- R-527: the replay page's clock ran ahead in game 12 (base res at 4:14 on it); the replay has every base res within a second of the two-minute mark, so the engine's times are the game's. His three Incorrect rows there (9:00 numbers, 9:32 held in base, 9:40 base res) sit where his clock is about 30 s late: held, with both clocks set out for him.
- Classic, put to him and not built: hold v RACK 4:40, "I don't see the double run on RACK" (Air Ele 2 turns back at 4:43 while Air Ele 3 carries the flag before; the same shape as 7:28, graded correct); 9:19, "a borderline double run" (the second runner sets off 12 s after the cap and takes the next flag about 30 s after it, the limit of `DOUBLE_NEXT_S`).
- Three games now (R-495) and still not built: a split read where he sees a push on a flagger (HC v cope 3:24, with Men v RACK 0:36, 1:32 and HC v Team 4:24). The push is in the record each time and is left off the page because its players are in a split record (R-430). A build that told every split which comes to a flagger already on his run as the push gave 43 new pushes, took 88 split rows off and failed four Classic rows (HC v cope 0:20 and 0:32, the lone defender carrying his flag): dropped, and the difference put to him.
- Second Jade game for a base res counted with the attackers not deep in the base (옷옷옷옷 v hdm 9:40, with HC v hdm 1:40): waits on the clock and on where the portal side of the pit ends.
- His answers the same evening: hold v RACK 4:40 "I was wrong, you are correct" and 옷옷옷옷 v hdm 9:40 "a problem with the clock, not the reading" (both marks withdrawn in the key, the readings now binding); R-528 (two flaggers trading: the one who lands more is the push); R-529 (9:19 stays a single run).
- Then built (three games, R-495): players who cross for a flagger already on his run, are all on him within 20 s of crossing and leave within 20 s of the push ending are the push on the flagger and no split (`jobs._push_not_split`, asked by `push_plays` and `split_plays`). The four rows he called flag pushes are told so; HC v cope 0:20 and 0:32 stay splits (their players stay on, or die there). Six pushes new and 25 split rows gone in 53 games; three of the pushes in games he has not graded.
- Now (53 games, 4,597 plays): 259 Classic rows pass, none fail; 117 of 120 history rows hold (one more history split row is now told as a push); set f1 19 of 58 open checks hold; self-check 0.

## 2026-11-18: games 8 and 9 graded; R-523, R-524; the match over; a numbers call read for as long as the numbers last
- HC v hdm filed (game 8; rows from engine 7d00efe): Classic 19 (read correct 17, partly 2), Visible 2 (2), No decision 2, Repeat 2, two context rows left; calls 25 of 28; no missed decision. RACK v hdm filed (game 9): Classic 11, all read correct; calls 19 of 20; no missed decision.
- Classic, fixed: HC v hdm 1:00, "hdm retreats to footies": a numbers call was read in its first 30 s only; it is read for as long as the numbers last (`_rest` `until`); Men v Crew 3:38, an open check of the same kind, holds too. 5:46, "they lose player advantage a bit sooner (around 6:03)": the numbers ended at 6:02 and the row ran through the 10 s the job is judged for (R-424); the row now ends with the numbers (`judged_to` keeps the tail).
- Calls, fixed: the opening's first flag is a job for both teams (`opening_plays`; "this should be the same goal for both teams, no?"). RACK v hdm 0:22, "no one dies whilst they are part of split": the losing team is recorded dying all at once as the game is decided, 12 s before the replay stops (21 of 50 development games); `Moments.over` reads that second, those deaths are not deaths, and nothing is told from it on. That closes Men v RACK 19:06 and Men v Crew 27:40, held for a second game.
- R-523, built: a split collapsed on meets its job by losing nobody. R-524: the README cut down at the clean-up (REDESIGN.md, item 9).
- Held (R-495): a base res counted with the attackers at the footmen, not in the base (HC v hdm 1:40, No decision); a push on a flagger where he sees none (HC v hdm 8:34; with Men v hold 3:12 and 6:48 that is two games: to be built next); a boost row that repeats a single run (10:51, 14:13: put to him).
- Now (50 games, 4,424 plays): 169 Classic rows pass, none fail; 118 of 120 history rows hold (two history checks' end times widened for the numbers rows' new end); set f1 11 of 53 open checks hold; gate 12 of 12 and 63 of 105; line-up 420 of 426 (the one lost is "they are done", said of the game ending); comms 110 of 157; self-check 0. Nothing exported; no run over every match.
- The repository searched for TargetWatch, .au3, AutoIt, BotsHub and GWA2: nothing in any of the eleven branches' files or file names, nor in commit messages.
- Later the same day. R-525 (a boost row that repeats a single run stays its own row), R-526 (the Templates tab is removed at the clean-up). Built, two games (R-495): two flaggers on one another are one push, the one who lands more on the other the pusher, the flagger pushed not counted among the players pushing (`flag_pushes`; Men v hold 3:12 and HC v hdm 8:34, both No decision; a first build by who was there first took out HC v hdm 14:28, a Classic push, and was dropped). Men v hold 6:48 is a different fault (hold's main part following Men's three with the flag) and is held.
- Classic, built: Men v hold 10:40, "a split through the backdoor not front": the door of a split phase whose players all start it in the field is the door they come to then (`split_plays`; a first build that re-read every phase flipped 103 rows and was narrowed; it now changes four splits in 50 games). Men v hold 17:01, "fire ele splits front door": a split out of a base its team is held in is told from 4 s after its player goes out past his doors (now 17:02; it was 17:38, the crossing). Open, put to him: Men v RACK 18:25, the Prot turns toward the split for 8 s and goes back to RACK's front door.
- Games 10 to 12 exported (hold v RACK d492aa6c, HC v cope 3d0f3fc5, 옷옷옷옷 v hdm 53175808). Now (53 games, 4,611 plays): 169 Classic rows pass, none fail; 118 of 120 history rows hold; set f1 15 of 51 open checks hold; gate 12 of 12 and 63 of 105; line-up 420 of 426; comms 110 of 157; self-check 0.

## 2026-11-17, fourth session (evening): hold v Men graded; the opening (R-520); runs told once (R-521); hdm v HC out (R-522); games 8 and 9 exported
- hold v Men filed (set f1, game 7; rows from engine a8b77a7): Classic 15 (confidence high 11, medium 3, low 1), Visible 5 (4, 1, 0), one row told as context left as it stood; read correct Classic 15 of 15, Visible 4 of 5; calls 36 of 37; no missed decision.
- His Classic row at 4:52 (hold up 4 v 3 at its front door, the one low-confidence row) had been lost by R-519 as first built: three of Men left at hold's door were "on a split" by where they stood, taken out of the main fight's numbers, and told nowhere. The one-fight question now arises only for players the split's reading counts. Self-check 1 to 0; HC v Team 12:16 holds again; hook v hold 13:04 is open again.
- His call mark at 4:00 ("ranger dies on split, not because of base res"): the base res test counts the players in the base at the res; deaths elsewhere are beside it.
- Held for a second game (R-495): Men's Ranger, defending a split, carries a flag for 7 s and is read as a single run (2:34, Visible, incorrect: "just brings the flag up").
- R-520, `jobs.opening`: one description of the opening (who went to the stand, on a split, back at home or waiting for the next flag; who brought the first flag up and what became of it; who capped first and who capped over it), in place of two rows of single runs; each team's first flag keeps its job under it.
- R-521, `review.py flag_rows`: every flag run told once (a run and its answer in one row; a stay that follows in the same row; the legs of a double run one run, its runners named in cap order). Flag rows on 50 development games 682 to 482; hold v Men 8 to 5. Plays, jobs and tests unchanged.
- R-522: hdm v HC (game 6) off the page and out of the development set, unmarked. Games 8 and 9 exported (engine 7d00efe): HC v hdm on Isle of Jade (af831111; 27 situations, 33 calls; high 20, medium 5, two context) and RACK v hdm on Isle of Meditation (d06ef3c7; 11 situations, 20 calls; high 9, medium 2). The page checked in a browser.
- Now (50 games, 4,346 plays): 139 Classic rows pass, none fail; 118 of 120 history rows hold; set f1 50 open checks; gate 12 of 12 and 63 of 105; line-up 421 of 426; comms 110 of 157; self-check 0.

## 2026-11-17, third session: R-516; his guide on splits v main team built; games 6 and 7 exported
- R-516: a defender who comes from the main fight and makes a split fight even stays a join for now (R-441 stands; Men v hold 5:18 and 6:11). Nothing to build.
- His guide, not a ruling and not to be applied strictly: a split is almost never in its own base, and a small group at home with its main team elsewhere is most likely a defence. Measured first on the 47 development games: the engine reads a split player in his own base for 12 s in all; but for 12 s or longer it reads the main team as the smaller part at home with a larger part away 34 times in 17 games (17 more are R-506's held base, left alone), and as a part away with a larger part at home 22 times in 10.
- Built in `main_team` (switch `HOME_GUIDE`; GVG_HOME_GUIDE=0 reads without it; not among the numbers the confidence moves): more of a team at home than in any part away, with the engine's main team a part away: the part at home is the main team (R-513, read until now only against a part on the front lane); the engine's main team a part at home and a part away bigger than all at home: that part is the main team and those at home defend; each after 12 s. Those counts fall to 20 and 9; ten games change (hdm v Men 13:04 to 15:28: Men's three in hdm's base are a split against three defenders, where hdm had been read as held in by Men's main team).
- Tried and not kept: by groups with no wait (it turned RJT v RACK 6:10 over, the push team and defence team of R-487, when one player stood a step apart); and only for a part two bigger than all the rest of the team (it changed almost nothing).
- Unchanged by it: 124 Classic rows pass, none fail; 118 of 120 history rows hold; set f1 49 open checks; gate 12 of 12 and 63 of 105; line-up 421 of 426; comms 110 of 157; self-check 205. No run over every match, no `thresholds.py`.
- Set f1 games 6 and 7 exported at his word (engine a8b77a7): hdm v HC on Imperial Isle (bbef1904; 35 situations, 55 calls; high 17, medium 14, low 4) and hold v Men on Uncharted Isle (b870f84e; 21 situations, 38 calls; high 15, medium 4, low 1, one context). Picked from the unused games since 1 October between top-fourteen guilds, one top eight, no Shadow of Haste bar, no henchman, eight minutes or longer: the most varied calls, and a hall not yet graded his new way. The page checked in a browser. Development set 49 games, 4,275 plays.
- Set out for him in full, with data (R-329), where else R-512 applies; his answers the same afternoon are R-517 to R-519. The three open Classic items of Men v hold and Men v RACK are still open.
- R-517, built: a split holding more defenders than its own number has done its job when it loses nobody; what its team gained elsewhere is beside the row (`gained_elsewhere`). 67 of 87 such rows met, where 19 of 93 were. R-518: pushing a flagger by position alone is not built; he adds the pushes the engine misses.
- R-519, built in `_numbers` and asked for by `split_plays` (`fight_side`): a player the main fight's numbers and a split's reading both count is given to one of them by whom he trades with, then whom he heals, then whom he stands with, then where he is moving; second by second, a turn of under 12 s no turn. The split's reading is run once beforehand so that both are asked about the same players. Self-check 205 to 1. Numbers rows 880 to 926, those told as context 171 to 118; split rows 1,870 to 1,877; 35 of 49 games change in some row; 4,328 plays.
- With it: 124 Classic rows pass, none fail (four forms failed one to three on the way: Men v hold 10:40, "5 players defending", 6:11 and 4:58; 옷옷옷옷 v RACK 8:11); 118 of 120 history rows hold. Open checks that now hold: Men v hold 19:36 (his Visible 5 v 4, told as context before) and hook v hold 13:04; open again: HC v Team 12:16 (a continuation told as a second row). Gate and line-up unchanged. Games 6 and 7 stay as exported (engine a8b77a7).

## 2026-11-17, second session: his answers built (R-512 to R-515); all 22 Classic faults of games 4 and 5 but three hold
- R-512, defending a split is keeping it from its objective: a player on his own ground between the split and his pit counts though nobody fights, unless a group of the attackers' other players is nearer to him than the split. Men v hold reads 3 v 3 from 0:32, 3 v 2 from 1:10, 3 v 3 from 2:26 (his words: three, then two from 1:11 to 2:27); hdm v hook 7:12 four; RJT v RACK 8:00 four; 옷옷옷옷 v Men 7:20 two. Undefended split rows 261 of 714 to 110 of 614.
- R-513, the main team at home: the stand-side rule of R-335 was being applied to an uneven divide and a team in its own pit read as gone round the back, so hold's two at Men's front door were its main team (18:20). A larger part at home is now the main team (R-487). Rows 59 and 60 and the missed 17:59 read as he marked them. A first form (a base "held in" by three or four of the enemy) was dropped: it turned even 4 v 4 games over (hdm v Men).
- R-514: joins, collapses and leaves carry the split they belong to (`of`, `at`) and are shown in its row, with a call each; no change-only situations remain on the two games.
- R-515: one confidence band (`band_of`), fitted to five games: his grade on 128 of 228, far off on 10 (before 123 and 16). Length and a table by kind did no better out of sample and were not kept.
- Review key: six Classic checks that asked for a start within 6 s rewritten to ask for the split and its numbers; nine open checks made firm; his readings of today recorded on the rows he asked about (answered fields); Book v One's Hammer a split from about 18:55 (R-510 confirmed).
- Now: 124 Classic rows pass, none fail; 118 of 120 history rows hold; gate 12 of 12 and 63 of 105; line-up 421 of 426; comms 110 of 157; self-check 205; 4,146 plays on 47 games.

## 2026-11-17: Men v RACK and Men v hold graded (set f1, games 4 and 5); R-510, R-511; the page shows the rows not marked
- Men v RACK filed: Classic 23 (confidence high 9, medium 10, low 4), Visible 15 (3, 5, 7), Weak 1, No decision 1; read correct Classic 18 of 23, Visible 9 of 15; calls 46 of 46; four missed decisions. Men v hold filed: Classic 37 (19, 12, 6), Visible 17 (2, 8, 6, 1 folded), Weak 3, No decision 8, 2 repeats; read correct Classic 29 of 37, Visible 14 of 17; calls 72 of 72; five missed. 22 Classic faults between them.
- Fixed at the root, 12 of the 22: pit archers matched to his labels by where their attackers stood at each hit, not by the one estimated position pulled toward the base (Men v RACK 6:00 to 8:24, "both archers are alive"; 옷옷옷옷 v RACK's counts unchanged; a distance cap was tried first and not kept); a capture recorded on a player away from the stand given to the carrier at it (Men v hold 17:36, "hold's prot does not run"), and a carrier who caps inside a boost's window named as its runner; the opening a double run when the second player turns back before the first cap (Men v RACK 0:00), and said when a team brought no flag up (Men v hold 0:00).
- R-510: a split is told from when the other team would see it: its crossing, or 4 s after its players set out when they go straight across (10:46, 13:48, 16:44 against his 10:44, 13:52, 16:51); the row says when it reaches their base or a defender. hook v hold 14:09, an open check from an earlier game, holds too. Against it: his note on Book v One 18:54.
- A split's door is the enemy's door its first players come to (Men v hold: "split is by backdoor"; it had been read from a player who joined six minutes later).
- R-511: who comes to a split fight and who leaves it are rows of their own beside it (join, collapse by R-441, leave): his 12:48 and 18:25 in Men v RACK and 6:11 in Men v hold read at 12:48, 18:24 and 6:22. 374 such rows on 47 games (join 227, leave 141, collapse 6); split rows 1,404 to 1,964.
- Tried and not kept: counting a player who stands off a split on his own ground as defending it, in two forms. It read Men v hold's defence as he does (0:48, 2:46, 4:20) and broke four earlier rows on players hovering near (옷옷옷옷 v Men 6:50, hdm v hook 7:12 and 7:52, RJT v RACK 8:00); self-check 218 to 272. Put to him.
- Still open, Classic, 10: the defenders standing off in Men v hold (rows 5, 11, 21, 37 and missed 1 and 2), hold's three read as a main team push (rows 59, 60), and its solo splits at 17:01 and 17:59.
- The confidence on the two new games, which the fit never saw: high 28 Classic, 5 Visible, 1, 1; medium 22, 13, 1, 3; low 10, 13, 2, 4. Length as a second part does not help out of sample (agreement 121 of 228 against 123). Found instead, put to him and not applied: whether the situation vanishes when a setting moves (never: 103 Classic, 53 Visible, 5, 11; at any move: 7 Classic of 56) apart from whether its details move (read correct 81% against 68%).
- Game review page: a button shows every row not marked yet in red with a count, and goes to the next one.
- Review key: checks written for 32 rows of the two games; two Classic checks and one history check reworded where the same reading starts earlier under R-510. 124 Classic rows pass; 118 of 120 history rows hold (Book v One 18:54; hdm v hook 10:23); gate 12 of 12 and 63 of 105; line-up 421 of 426; comms 110 of 157; self-check 218; 4,339 plays on 47 games.

## 2026-11-16 (evening): his four answers built (R-505 to R-507); the bands fitted; games 4 and 5 exported at 8e8e9ea; R-508 and R-509 built after
- R-505, a flag brought up with the team is no run (`Moments.brought_up`, `not_run`): the team on its own ground at the pickup, the carrier never 12 s without it, the enemy's main team not in the base, the flag never capped or at the stand. No run, no runner at a boost, no moment; the other side's row says "brings a flag up with its team (who) but does not run it". 10 of 653 flag rows go on the development set. 옷옷옷옷 v RACK rows 1, 9 (Classic) and 13 hold; one earlier row moves (hdm v hook 10:23, history: the same kind of carry).
- With it: the opening's first flag is one run from 0:00 though put down on the way (옷옷옷옷 v RACK's opening run is now read; Men v Crew row 2 holds); a flag answer is read inside the play's own 180 s (Men v Crew 5:52, Classic: "crew does not run a flag").
- R-506, players who leave a base that is held in are a split from the second they leave (`main_team`, `_over`, `held_out`), when as many as those who stay or more, whether or not the team reads as divided: 옷옷옷옷 v RACK 4:20, 8:10 and 10:00 read as five-player splits (his three missed splits hold). Tried and not kept: "held in" looking back 12 s (36 doubtful splits, self-check 225 to 242).
- R-507, the base res (`caught`): no row for a team in the base and then all out within the 30 s before the res, or all out and alive 6 s after it; a player left at a door on his own has not stayed. 옷옷옷옷 v RACK 9:40 and 16:00 (Classic) hold; base res rows 119 to 98 on 45 matches.
- His check of the replay filed: the three archers lost on Men's side on Isle of Jade are outside archers; the pit count stands.
- The bands fitted to his 125 grades (top of `confidence.py`; `reband`): low = two or more settings move the reading at a quarter; one setting at a quarter joins medium. His grades by band (Classic, Visible, Weak, No decision): high 43, 19, 1, 2; medium 6, 19, 2, 4; low 1, 14, 7, 7 (the draft had low 2, 25, 8, 9). Steadiness tells Classic from the rest; it does not tell Visible from Weak. The export bands a situation from its plays together.
- R-508, his ruling the same evening, built in `split_plays`: a full collapse counts from the turn, told 4 s on, whether or not the team reaches the split; a situation of its own beside the split's rows, with the team's arrival told in it. His four Classic rows of 옷옷옷옷 v RACK hold (told 1:44, 4:30, 6:06, 8:18 against his 1:51, 4:39, 6:01, 8:16), the two rows he graded No decision at 2:06 and 6:28 are gone, and three collapses he had noted in TFS v 옷옷옷옷 (1:14, 4:15, 9:26) are read. Full collapses 22 to 49 on 47 games, 18 not reaching; without the 12 s for those it was 82.
- Review key: 31 open checks closed as holding, two firm checks and notes added. 55 Classic rows pass; 119 of 120 history rows hold; set f1 has 22 open checks. Gate 12 of 12 and 63 of 105; line-up 421 of 426; comms 110 of 157; self-check 218 on 47 matches (229 before R-508).
- Exported at his word (set f1): game 4, Men v RACK on Nomad's Isle (45cf6756; 40 situations, 64 calls; high 12, medium 16, low 12), and game 5, Men v hold on Isle of Meditation (572c2f95; 67 situations, 111 calls; high 24, medium 23, low 18, 2 folded). The only unused games since 1 October between top-fourteen guilds, one of them top eight, on a hall not yet graded, with no Shadow of Haste bar and no henchman.
- R-509, his four reasons for a Weak or No decision grade as ticks on Game review (too brief; impact too small to make a difference; no real fight, nothing at stake; weak or unclear small edge in real game), kept on the mark and in the key. For the next fit: steadiness does not tell Visible from Weak (every graded row reads the same in 93% or more of the re-readings), length does (unsteady and under 30 s: no Classic of 20).

## 2026-11-16: Men v Crew and 옷옷옷옷 v RACK graded (set f1, games 2 and 3); R-503, R-504 (`bundle-4`)
- Men v Crew filed: Classic 16 (confidence high 16), Visible 15 (8, 1, 6), Weak 2 (0, 0, 2), No decision 6 (2, 1, 3), 1 repeat. Read correct: Classic 13 of 16, Visible 11 of 15; calls 34 of 36. No missed decision.
- 옷옷옷옷 v RACK filed: Classic 12 (8, 3, 1), Visible 18 (10, 1, 7), Weak 2 (1, 0, 1), No decision 2 and the 2 folded rows, 1 repeat. Read correct: Classic 7 of 12, Visible 13 of 18; calls 33 of 35. Seven Classic decisions added as missed: three five-player splits by RACK out of its back door and four full-team collapses by 옷옷옷옷.
- Three games together: of 67 high rows he graded 43 Classic, 19 Visible, 1 Weak, 2 No decision and 2 repeats; of 16 medium rows 5, 8, 1 and 2; of 44 low rows 2 Classic, 25 Visible, 8 Weak, 9 No decision. High is close to Classic; Low still does not tell Visible from Weak. Not fitted yet.
- His wording (R-503): boost rows name their runners, double runs name both runners, a handed-on flag names its carriers; pinned rows write out the pit NPCs with the hall's roster and what was lost while held (his four "check NPC counts": the replay agrees with the counts; Isle of Solitude has three pit archers).
- R-504: a flag handed on is one runner (108 of 263 "two runners" calls on the development set become one); a double run needs its second player gone back by the cap (R-472 as worded; flag rows with a double run 152 to 123). 옷옷옷옷 v RACK row 18 (Classic) and row 16, Men v Crew row 15: checks firm or holding.
- Checks written for 13 rows and the 7 missed decisions, notes on 6 more. Review key: 55 Classic rows pass, 120 history rows hold; gate 12 of 12 and 63 of 105; line-up 421 of 426; comms 110 of 157.
- Classic faults not built, put to him: a flag carried with the team read as a run (the opening, a held flag); five players leaving a base that is held in, read as its main team (R-487, R-502) where he sees a split, and the full collapses on them; "stays" at the base res for a team standing in front of the door or leaving as the res comes; which archers are pit archers on Isle of Jade.
- Seen in one game, held (R-495): numbers read through the portal on Isle of Jade (4 rows, No decision); Men v Crew 17:53, a carrier falling back with his team read as a runner.

## 2026-11-15 (night): HC v Team graded (set f1, game 1); his rulings R-498 to R-502 built; games 2 and 3 exported (`bundle-4` e2197e4)
- His marks filed: 52 situations graded, 2 folded rows left as they are. Classic 22 (engine's confidence high 19, medium 2, low 1), Visible 19 (1, 6, 12), Weak 6 (0, 1, 5), No decision 5 (0, 1, 4). Read correct: Classic 20 of 22, Visible 15 of 19, Weak 3 of 6; calls correct 53 of 56. Every high row is Classic or Visible; Low does not yet tell Visible from Weak. One game, and he saw the band first: nothing is fitted.
- His wording (R-501), text only (1,561 play texts on the development set): a flag row names each side and its runner, a numbers row names the team, a split names a door only where one is read. Five history checks that quoted the old words reworded.
- Classic row 7 (2:57): a stay ends at their cap; the 10 s tail was Claude's (202 stays end sooner, 4 results change). Classic row 18 (5:58), R-498: a run answers theirs when its runner turned for home before their cap (19 of 232 stays become a run in answer). Both checks firm.
- R-499: a death defending an enemy split is the split's own in a flag job (`died_main`). R-500: the first flags, single against single, carry only "get the first flag in" (42 plays).
- "Fix back door" (R-502), in `main_team` and `split_plays`: a main team that stood together and spreads out is one of its own parts, not the runner and the player with him; five or more of its players on the enemy's ground round the back stay the main team; a split is over once two or more of the rest of its team stand with it in a group of five or more. HC v Team 13:12 to 14:14 reads as HC's main fight at Team's pit and back door; the split of 14:56 ends at 15:18. 23 of 45 development games touched: splits 1,232 to 1,203, numbers 848 to 863.
- Tried and not kept, each breaking four-player splits he had described (xxx v Men 2:36, hdm v hook 7:12 to 10:30, RJT v RACK 6:10): four as the size of a main team; five round the back as a main team whatever it was before; ending a split by the engine's own main team label (which also halved the self-check's count, 222 to 119, for the wrong reason).
- After all of it: 22 Classic rows pass, all 120 history rows hold, 9 of HC v Team's 19 open checks hold; gate 12 of 12 and 63 of 105; line-up 421 of 426; comms 110 of 157; self-check 212 (was 222).
- Exported for him, two at once at his word: Men v Crew (game 2; 40 situations, 56 calls; confidence high 27, medium 2, low 11) and 옷옷옷옷 v RACK (game 3; 37 situations, 47 calls; high 20, medium 4, low 11, 2 folded). Men v Crew's opening flag is set aside as a Shadow of Haste run.
- Not done: the faults seen in HC v Team only (who and how many push a flagger; a split read on top of a push on the flagger; a continuation read as a new split); the fit of the bands.

## 2026-11-15 (evening): a fresh start (R-491 to R-497); the engine itself unchanged (fd2b30b)
- His proposal, agreed with six changes of Claude's: the games marked so far are history and the engine as it stands is the starting point; each situation of a fresh game is graded Classic, Visible, Weak or No decision (and Repeat), then Correct, Partly or Incorrect; the engine shows its confidence first; no pass mark; no hidden game. The five open items are dropped until a new game raises them.
- Baseline: `bundle-4` at fd2b30b, kept as the branch `baseline-2026-11-15`; `data/model/baseline/` on main holds its reading of the development set (45 matches, 3,094 moments, 3,524 plays) and its figures (review key 120 passing, 40 open; gate 12 of 12 and 63 of 105; line-up 421 of 426, 185 of 186; comms 110 of 157, 62 of 80).
- The confidence (`tools/golden/confidence.py`, new, outside the engine folder): a game read again with each of the 62 draft numbers a quarter either way and at half and double (246 readings, about six minutes); high, medium, low by where the reading first moves; the number that moves it said in a player's words. HC v Team: 91 plays, 23 high, 16 medium, 48 low, 4 context; by situation 20, 10, 22 and 2. `FIGHT_LINK` moves 40 plays and `JOIN_S` 20; flag runs, base res and pinned are steady, splits (22 of 28 plays low) and pushes on a flagger (16 of 24) are not.
- `review.py`: `export --confidence` (scheme 2 rows with the band and its reason); `file` for the graded marks (his grades against the bands, the Classic rows to fix first, plain checks written); `score` binds on Classic rows only and reports the earlier rows as history.
- The page (Model > Game review): the four grade boxes and Repeat, the three reading boxes, ticks for what is off, calls asked only under a Classic or Visible decision read Correct or Partly, folded rows for the engine's no decision, missed decisions, a table of his grades against the confidence, earlier games read only. Driven in a browser with a mocked save; the saved file filed into a copy of the key and scored.
- HC v Team exported again as set f1, game 1 (54 situations, 87 calls); Men v Crew and 옷옷옷옷 v RACK queued behind it. CLAUDE.md, REDESIGN.md ("Tests", build plan 6b) and the handoff rewritten for the new rules; rulings R-450, R-467, R-473, R-475 and R-490 marked as amended.
- Readability test of the page by a fresh session (first 8 rows and the guide): it could say every grade, mark and band as a player would; from what it could not, built: what Correct, Partly and Incorrect mean on a call, Partly against Incorrect, tests written "statement: yes or no", "settings" for the engine's draft numbers (not "numbers", which are player counts), folded rows out of the count. Left as they are: the engine's own wording of a flag row ("They single run"), which is engine text.
- Not done: any change to the reading; the fit of the bands to his grades (needs about three graded games); the confidence inside the engine.

## 2026-11-15 (later): how the engine reads a game (R-486 to R-490; `bundle-4`, engine fd2b30b); two tiers
- His answers: the flag in hand is a timing choice (R-486); the main team is usually the larger group, push team and defence team at an even divide on the flag path (R-487); a player is in one fight or none, numbers are fluid, "no clear decision" is an answer (R-488); the three answers to a flag run (R-489); the process (R-490).
- Flags: a flag in hand read as overcap at once (10 on the development set), held not in position (19), capped before theirs got in (23), put down (2); RJT v RACK 2:27 reads "held, its carrier not in position to overcap (capped 25 s after theirs)". A flag picked up at home is a run from when it leaves the base, with no waiting time.
- Numbers: changes told only when they last 12 s ("then" lines 979 to 473); no smoothing of a split's counts; the source "on the way" for players in neither fight (39 plays). Tried and taken out: telling numbers only from their first true second (failed Men v Apes 1:02 and hook v hold 12:47, firm rows).
- Self-check: 222 times a player is counted in two fights at once for 12 s (22 of 45 matches). Numbers stretches that are mostly a split's fight fold into it (numbers plays 888 to 848); 70 faulted by the check and 95 that never held 12 s are told as context, with no call.
- Review key: two tiers (`tier`; `review.py score` reports a borderline row and never fails on it); six rows proposed as borderline, his to confirm; one check reworded (TFS v 옷옷옷옷 5:28, "3 v 7" now the stretch's own numbers). 120 rows pass. Gate 12 of 12 and 63 of 105; line-up 421 of 426, 185 of 186; comms 110 of 157, 62 of 80: all unchanged.
- Page: the mark No clear decision; context rows; the engine's own check listed for each game. HC v Team exported again (unmarked; 54 situations, 87 calls); the marked games' rows untouched. Export fault fixed: the other side's call on a numbers row was cut at the first "; then".
- Not done: a measure of how spread out a fight is; the self-check's faults at their root; a run over every match; the numbers test.

## 2026-11-15: rebuilt from RJT v RACK (R-482 to R-485; branch `bundle-4`, engine 9d3a679); round 4 on the page
- His answers to the seven open items filed in the review key; rulings R-482 (a team cannot cap while it holds the stand), R-483 (the main team is the flag group; a split's fight told once), R-484 (a split's back line is on it; brief support is not), R-485 (a double run is told from its second player). The cap rule added to tactics (F38), gvg-rules and DEFINITIONS.
- Who is on a split (`_over`, `split_plays`): on the enemy's ground, or within the joining distance of a split player who is, with a hold only through a mate; only main team players off the enemy's ground take a player off a split. RJT's split of 2:56 is one three-person split to 5:40; RACK's 7 Monk counts at 6:10 and 8:00 and not at 5:30. A hold for a player on his own was tried and taken out (it made Apes's Prot a defender at Men v Apes 2:30, a firm row).
- "The flag group at any size" (R-483) was tried by taking out the rule for a part of five (R-421): three firm rows of Men v Apes failed (his marks: the five on Apes's ground are the main fight), so the rule is back and the question is with him.
- Whose flag decision (`run_starts`, `_flag_rows`, `flag_plays`): a runner's set-off passes over jumps in the walked distance (RACK's Mes/A, read as never setting off, sets off at 1:20); the flag is under way from its last unbroken chain of carries, not from who capped it; a flag that lay on the ground is two runs, the first only if its runner went back for it (cope v Team 2:43, TFS v 옷옷옷옷 1:20 and 11:01, RJT v RACK 4:37); a flag in hand by the cap rule; the answer to a run restructured (a gap had read a run set off 3 to 15 s before theirs, and not yet picked up, as "stay"); each run answered in turn.
- A numbers moment that is a split's fight from its first reading to its last folds into the split (8 stretches of 441 on the development set).
- Development set (44 matches): flag plays 513 to 640, splits of one 189 to 158, numbers plays 878 to 867. Review key 120 rows pass throughout; 18 open checks made firm (13 of RJT v RACK's 14, the last retired on his answer; three older ones), 40 open. One firm check reworded: TFS v 옷옷옷옷 2:09 is now told from TFS's side (put to him). Gate 12 of 12 and 63 of 105; line-up 421 of 426 and 185 of 186; comms 110 of 157 and 62 of 80.
- `review.py compare` on RJT v RACK: 87 calls now against the 98 he was shown; 39 are calls he marked right, 35 he was never shown; it says 41 of his 52 right calls. On a marked game that is no measure of better: round 4 is.
- Round 4 (set w3): HC v Team on Imperial Isle (9b5cdf62), 55 situations and 93 calls, exported to Model > Game review; the earlier games' rows untouched. No numbers test, no run over every match.
- Later the same day, his answers (R-486 to R-489, none built) and Claude's proposal on his process question, put to him: keep the review key as a test, but in two tiers (clear rows must pass; borderline rows are reported and never block a change); a fourth mark on the page, "no clear decision"; a fault is built from only when it shows in two games or is plainly a bug; accuracy only ever from fresh games.

## 2026-11-14 (late): RJT v RACK marked and filed; nothing built
- His marks on round 3's third game, RJT v RACK on Nomad's (eea5ba87, engine b09a26a), filed as set w2: situations right 33, partly 2, wrong 10 of 45 judged (73%; hook v hold 59%, cope v Team 62%), 9 repeats. By kind: flag 6 of 10, split 12 of 19, numbers 4 of 5, push flagger 5 of 5, boost 3 of 3, base res 2 of 2, pinned 1 of 1. All 52 calls he judged under a right situation right. Under the 80% of R-473: the hidden games stay hidden.
- 14 checks written from his words, all open (review key 120 rows pass, 56 checks open). Nothing built: the two faults under 11 of the 12 rows not right are put to him first.
- Who is on a split (7 rows, and one fight told twice): a split player is counted only while he stands on the enemy's ground, so a monk or mesmer just behind the split in the greater stand area drops out (RACK's 7 Monk at 8:00 is 350 to 700 units from his three and 460 to 590 from a defender, and is not counted); and the split record hangs on the bigger group as the main team, which flips when each team is in two groups (RACK's Hammer and Prot, at RJT's front door from 2:58, join the record at 4:40).
- Whose flag decision (4 rows): `run_starts` takes the runner and the moment the flag is under way from the capper, so RJT's run of 9:52 starts at the hand-off at 10:18 and is told as the answer to RACK's 10:10; RJT's runner walking through the greater stand area at 6:32, 17 s from his cap, is read as a flag in hand; the Dervish's run of 1:41 is labelled a double run for a second player who goes back at 2:27.
- The return at the opening: he saw it at 0:18; the replay agrees (RACK's AoB Derv 200 units from the dropped flag at 0:18, RJT's Dervish turning home at 0:20); the engine's record says 0:34, by the Prot.
- Data, at his request (two probe runs; nothing built): gvg.report's replay payload carries `object_transitions` (each appearance of a flag object with its position), dropped by our trim; a flag appearing at its spawn with no cap before it is a return, and on RJT v RACK the four fall within 0.5 s of the game's return messages (the engine's inferred returns: 16, 17, 3 and 69 s late). The Lord damage page's payload adds nothing we cannot derive from stored casts and deaths. No payload probed serves NPC positions or health.
- GW Observer (MC92-hash/GuildWarsObserver) and one match cache he downloaded: the same recording as gvg.report's (agent numbers and clock match; positions agree to a median 34 units), kept fuller (NPC tracks and health, returns, gates, 10 samples a second); plain text, 175,006 rows read in under a second. Its licence restricts the code and the match data; nothing from it is in the repo.
- TFS v 옷옷옷옷 0:36: he confirmed a break-out with the job not met (R-478 stands; review key w1p1-bdaa-3 checks both).

## 2026-11-14: hdm v hook marked and built from (R-467, R-468; branch `bundle-4`)
- His marks on hdm v hook, the first measure of the rebuilt reading: situations right 35, partly 7, wrong 16 of 58 judged (part 1 before the rebuild: 45 right, 3 partly, 37 wrong of 85); calls right 50 of 54 where the situation was right. Filed as set w1p2 with 20 checks from his words (3 held).
- Built: `FOUGHT` (a numbers moment needs casts and attacks: damage is thinly recorded in some replays, 372 hits in all of TFS v 옷옷옷옷); the monk ratio in the main fight's kill job; `travelled` (a flag never out of its base is no run, and no second runner); the flag decision told from the side that ran second (flag plays 590 to 424 on the development set); staying met when their flag fails; a kill at a phase boundary; the pinned clock; numbers rows grouped by start. 7 of 20 hold; no earlier row broken; gate 12 of 12 and 63 of 105; line-up unchanged.
- Not solved: the defender counts in a long 4 v 4 split fight (two attempts taken out); put to him as how a split fight is told.
- The before-and-after test (`review.py compare`), on hdm v hook: the engine of the start of the session (2c70ac9) makes 125 calls, of which 39 match calls he marked right, 8 partly, 16 wrong and 54 he was never shown (46 of them split calls); it says 41 of his 50 right calls and 7 of his 20 corrections hold on it. The engine he marked: 115 calls, 50 right, 14 partly, 36 wrong, 3 of 20. Now: 106 calls, 48, 12, 34, 7 of 20. On this game the rebuild is not shown to be better: the two differ mostly in how the long split fight is cut up, which he marks wrong in both.
- He agreed a split fight is told once (R-469): built in `split_plays` (split calls 1,726 to 1,161 on the development set; hdm v hook's long fight one 4 v 4 from 5:26 to 10:30); three more of his corrections hold, none broken; two checks that had held only by their windows reopened. The draft numbers tested at half and double against his 80 marked rows (R-470): reach, the 12 s, hold time and acting distance matter; the other five hardly or not at all.
- His answers (R-471 to R-473): a flag run is judged from the decision to run to its cap; a double run takes a second player who goes back for the next flag (a player home from a split is not one); no baseline marking; round 3 is three games and the mark is 80% of situations right. Built in `jobs.py`; his rows 10 of TFS v 옷옷옷옷 and 19 of hdm v hook hold and are firm (80 rows pass, 26 checks open). Gate and line-up rerun, unchanged (12 of 12, 63 of 105; 421 of 426, 185 of 186; comms 108 of 157, 62 of 80).
- Round 3 set out on the page (set w2); the hidden game's rows taken off it unread, its misclicked marks out; the export refuses out-of-date hall labels and never shows a hidden or spare game. R-474 (a run is not blamed for a deficit already there), R-475 (the 80% leaves Repeats out). The numbers test is `review.py numbers`: at 75% and 125% reach and hold time sit at an edge on the short side, the 12 s breaks rows both ways, three numbers change nothing; no value moved.
- Round 3 marked (set w2, engine b025445): hook v hold 24 of 41 situations right, cope v Team 15 of 24; no better on a fresh game than hdm v hook's 35 of 58. Built from them at the root (7244f5b): pit archers by his hall labels, the boost's own clock, results counted on the fight's players, numbers told once, one fight at a time (`with_rest`), the double run as a pair, held in at its own door. Review key 109 rows pass, 44 checks open; gate 12 of 12 and 62 of 105; line-up unchanged.
- `review.py file` (his marks into the key, with the score); R-476 (henchman games not reviewed); RJT v RACK on the page as round 3's third game.
- His rulings R-477 to R-480, built (b09a26a): henchman games out of every replay pool and of training (45 stored, 606 that count to 564; `integrity.py henchmen`); a break-out meets the pinned job only if nothing was lost first; the opening flags are runs, with who is left back; a draft number moves only on a fresh game. Review key 108 rows pass (s1-26 set aside, a henchman game), 42 checks open; gate 12 of 12 and 62 of 105; line-up unchanged.

## 2026-11-13 (late): his answers to the open items (R-455 to R-460); recorded, none built
- R-455: the whole-game review is four games, two and two. R-456: Shadow of Haste was removed on 22 October; its runs stay in the flag lead and are out of what teaches or scores the flag decision, with the other team's answers (the skill is on a bar in 297 of 840 matches before that date and 6 of 160 since). R-457: damage against monks by his ratios (2+ against one, 4+ against two, 5+ against three; backline monks only), the main team's kill job from the same ratios. R-458: a split's moment is the crossing. R-459: the 12 s rule for main-fight numbers, from arrival; a defender there at game end counts. R-460: a failed reading fails loudly (also in CLAUDE.md).
- Review key: s1-26 is a join, not a collapse (R-441 stands), s1-23 is met (R-443 stands); his later answers kept under `answered`. 28 rows pass on the development set, three checks open (s1-15 and s1-31 until R-459 is built; s1-26: the player already defending at 4:06 is not counted). DEFINITIONS.md and REDESIGN.md brought into line; six open lines closed.
- He then confirmed R-457 (three monks; the kill job only to a side that meets its ratio while the other does not), chose a site page for the review with every call marked on its own, and ruled the flag run's moment by hall (R-461; Uncharted named in both lists, open).
- Built on `bundle-4`: `can_kill` and the play "the main fight can kill" for either side of a defended split (1,287 and 846 over 606 matches; "monks drawn to the split" is gone); `SOH_REMOVED` (2,004 plays set aside); a split's moment at `t_in` (family 2 moments 616 to 444 on the development set: the crossing had been read again as a split that grows); `moment` in `run_starts()` (805 runs by the greater stand area, 656 by the stand area, 2,515 set off elsewhere, 255 on Uncharted); 12 s for main-fight numbers from arrival in `_numbers`; a defender there at game end; `blanks` (R-460) in `moments.py all`.
- Checks: review key 28 pass, four open (s1-18 new: by the confirmed rule nobody has the kill job at ohno v Fun 11:10, where he said ohno's main team should have killed; s1-15, s1-26 and s1-31 are not settled by R-459, reasons in the key). He redrew the Greater stand area on Meditation, Corrupted and Weeping Stone meanwhile; labels copied to the branch and everything rerun on them: s1-24 (OG v Dz 2:34) is no longer read as a split and its checks are open for him; gate part one 12 of 12, part two 65 of 105; line-up 422 of 426 and 186 of 186, comms 109 of 157 and 62 of 80; full run 30,490 moments (32,074 before), 40,866 plays, no errors, no field blank on every row. `thresholds.py` not rerun.
- The Game review page (main: `assets/js/pages/review.js`, Model > Game review): rows from `review.py export`, his marks to `data/model/game_review_marks.json`, a draft kept in the browser until saved. Part 1 written (TFS v 옷옷옷옷, Men v Apes: 85 situations, 230 rows). Tested in a browser with a mocked save; not yet read by a fresh session (the readability test).

- Night: he ruled R-462 (a side facing no monk at main always has the kill job; s1-18 passes), R-463 (Uncharted by the stand area) and R-464 (joining and leaving from movement; a defender on a split player who dies: not built), and marked part 1 on the site. Filed in the review key as set w1p1 (85 situations with their calls, two `missed` rows). Situations right 45 of 85 (pinned 9 of 9, boost 4 of 5, flag 8 of 15, numbers 9 of 19, split 11 of 31); calls right 62 of 68 where the situation was right. Three faults under most wrong rows (who is in which fight; a split kept after it has become the main fight; the flag run's window): HANDOFF "State". Nothing fixed against them yet; the approach is with him.
- He agreed the approach (R-465: no new rules for single rows; rebuild the reading at the root; the development set, not every match). 36 checks written from his words on part 1 (5 held). Rebuilt on `bundle-4`: `Moments.linked`, `engaged_in`, `visits` (who is in which fight: reach with a hold, hits and casts across teams, joining and leaving from movement), used by `_numbers` and a split's defenders; a split ends when the rest of its team is with it (Men v Apes: 85 plays to 56, the "not a split" rows gone); the flag run's start, in hand, the answer, the double run; break-out; a part-run is no push on a flagger; WoC monks are damage. 18 of 36 hold; s1-31 holds; no earlier row broken. Gate 12 of 12 and 64 of 105; line-up 421 of 426, 185 of 186. Page: calls under a wrong situation not asked for; Repeat. Development set only.
- His answers: R-466 (a flag run is held to deaths at the main fight only; `died_main`), the Obelisk flag stand (a flag put down for good ends its run; at a hall's second flag stand it is a cap), Men v Apes 6:12 is 5 v 4 (his mark withdrawn), hdm v 옷옷옷옷 4:06 is 3 v 2 (s1-26 holds), OG v Dz 2:34 no split (s1-24 closed). A break-out is half the living players, four at least, out of the base by any door. Checks that held made firm: 60 rows pass, 16 checks open. A full collapse counted from the main team closing on the split was tried and taken out (it broke his row 28).

## 2026-11-13: stage D: shape, consequences, the plays and their jobs, then the method (R-422 to R-454; branch `bundle-4`)
- R-422: Crew v One 8:02 accepted as a miss, the read window stays 20 to 30 s; the gate leaves out that moment's call only (`accepted_parts`, key v3): part one 12 of 12, every part passes; part two 65 of 105 (61%). Fixed on the way: a moment's state never carried the flag lead (None on all 32,117). 35 cases, one a job, were put to him in the chat with gvg.report links (R-437).
- `Moments.shape()` (2.8, R-297): who as properties, which way, when (a delay is a decision when `gained_elsewhere()` finds something, R-321): 11,522 calls with a first move read, 5,350 delayed, half each way. `Moments.consequence()` (2.9, R-294, R-412) at 90 and 180 s over the whole map, the flag lead beside the numbers meanwhile (`_tl()`); `moments.py after`.
- The runner's cost measured (`runner_cost()`, `moments.py runner`): a carrier missing 0.56 of the fought seconds of a single run, 41 of 64 s on a captured flag, 0.22 of a player over a whole match. He ruled it no fixed figure (R-423).
- His rulings on the first job draft, R-423 to R-437: per-job clocks; the call as an allocation; the flag grid (their run against ours, flag advantage 0.35); pushing the flagger (stopped or 30% late); a split from both sides, the attacker's job set by the answer; collapse its own call; the part-run (0.15); the merge of "numbers from a runner away" into the flag decision; nine calls that had no job; the Lord push from 23:30 as a moment, its result the match; map through similar cases; his review in the chat.
- Measured for those rulings (606 matches): a pushed single run arrives 1.35 times the usual (53% are 30% late, 21% unpushed); staying against a double run gave fewer kills than against a single run (0.35 against 1.26 a run, the main fight 0.2 of a player up); 84% of wipes and pit NPC losses and 66% of Lord kills had a decision moment of the losing team in the minute before, the rest mostly a team already in its own pit; a Lord push with fewer attackers than pit NPCs alive does 76 damage in 10 s against 597.
- `jobs.py` (new, 2.11): `plays(M, recs)`, one record a play with its job, tests, clock and what it cost beside it: flag, push flagger, flagger pushed, split (attacker, defender, collapse, full collapse, part-run, race back), numbers (strong and weak side, after a wipe), boost, pinned, base res, lord. `allocation()` gives every moment its plays. `data/benchmarks/flag_arrival.json` (usual pickup to stand by hall and side, 18 hall sides). The draft `JOBS` table in `moments.py` is gone.
- Over 606 matches: 27,954 plays, 26,980 with a decision moment of the team within 30 s; 2,453 numbers moments merged into the flag decision; 1,723 moments read while pinned. Moments whose call holds a push on the flagger: 141 to 1,954; a split: 277 to 9,734. Jobs met from 11% (concede the boost for kills) to 91% (in their base at the res: the test is too easy).
- His review of them the same evening (R-438 to R-449), built: a split is read phase by phase (who is on their ground and who defends, each counted after 12 s there, R-350), from when it reaches a defender, the footies, the base or the pit; its players are followed past the record's end and while chased out; a collapse needs the defence one up and players from the main fight; pit NPCs for the defence, any NPC for the split, only what its own players stood by; damage against monks kept with every phase (draft rule KILL_RATIO 2); the left-behind survivor of a wiped push is no split (`attempts()`), who left before the res is who was there (`timing()`); a Lord push counts the players in the base; after a wipe the NPC job needs the walk to their pit plus 20 s; a flag run starts when the runner sets off (`run_starts`); the race back is taken out.
- Shadow of Haste runs (R-438: 1,125 of 5,689 flags, all but 11 in September and October, arriving in a median of 14 s against 29 s) are marked, out of `flag_arrival.json` and set aside in the flag counts. After: 39,399 plays (16,800 split plays, 4.1 phases a split), 32,074 moments (43 splits fewer); the gate, the line-up (422 of 426, 186 of 186; comms 110 of 157, 62 of 80) and the golden stories unchanged; `thresholds.py` not rerun.
- The method, the same night (R-450 to R-454, after 7 of his 24 marked rows proved right): his marks kept as the review key (`data/model/review_key.json`, `tools/golden/review.py`; set 1 = his 35 rows, 28 checked and passing, three checks open), run on a development set of 42 matches in under a minute (`moments.py all <file> --dev`); every match only at a checkpoint. On its first run the key found two rows he had approved that the rebuild had lost (a split read as a chase, a part-run): both restored. `docs/DEFINITIONS.md` consolidates the rulings on counting players, flags, splits, collapse and the Lord push; six amended rulings marked. REDESIGN.md: the flag family goes through similar cases to the advice test first (R-451); reviews by whole games (`review.py game`; five picked, two to mark first), the golden moments page retired.

## 2026-11-12 (night): game 1's marks, the decision moments rebuilt on the records, the decision gate first run (R-419, R-420; branch `bundle-4`)
- His answers to the gate review's three points (R-419: the front door rule, WAY_OUT_GAP_S and the 3 s drop kept, hdm v HC 2:56 untold, 983a47db dropped). His marks on game 1 (R-420): a push in is told with its fight's numbers over its first 12 s; a leave needs the player to go further than the enemy he faced; a join or a leave only at a fight (damage within 30 s, or within 1,000: JOIN_ENGAGE, JOIN_ENGAGE_S). Game 1's replay has one damage event from 6:10 to 8:30; 7 of 606 replays have two or more whole minutes of casts with no damage recorded.
- All-match counts: joins 10,699 to 10,496, leaves 9,454 to 9,103; every other count unchanged. Line-up unchanged: building 422 of 426, held-out 186 of 186; comms 109 of 157 and 62 of 80. Golden stories draft 9 (64 lines differ from draft 8: push numbers, and joins and leaves at no fight).
- `Moments.run_starts()` (when a runner goes to run, when the flag is under way; the story's go-back lines print from it). Stage B rebuilt on the records: family 1 from `run_starts` and the boost; family 2 from `attempts` (a split sets out or grows; the call from its answer); family 3 from the numbers in each main team's fight (R-351); the call from the records in the window, with every verb kept (`verbs`).
- The decision gate (R-394), first run: `golden.py gate`, part one against `data/model/golden_key.json` (Claude's reading of his notes): 11 of 14 moments found; trigger 5/5, stand 5/5, runners 5/5, rest 4/5, forced 6/6, home 2/2, side 4/4, source 4/4; size 1/2, call 3/6. Part two, comms: 91 of 105 calls with a decision of that team within 30 s, 64 of 105 the same call.
- His rulings on the first run (R-421), built: split moments when a split changes door or divides (a player leaving it through mid counts) and at a stand-off of split groups; in an uneven divide the part of five or more is the main team (MAIN_BIG); a main team's step along the ladder by the read window is a push up or a fall back. Key v2 (two moments not scored, one accepted miss). The gate passes: part one 12 of 12 found, every part 80% or better (call 6 of 7, Crew v One 8:02 open); part two 65 of 105 (61%, his mark 60%).
- All-match counts after: split attempts 2,314 to 2,238, main team pushes 1,895 to 1,917, pushes on a flagger 1,287 to 1,331, monk count changes 4,933 to 5,067, the rest under 2%; captures unchanged. Line-up: building 422 of 426, held-out 186 of 186, comms 110 of 157 and 62 of 80. Golden stories draft 10 (Nomad's Isle on his redrawn labels).

## 2026-11-12: reading step 2, the words of R-373 and R-375 to R-378 as records, and rulings R-399 to R-415 (branch `bundle-4`, d59ea1a to 5f43768)
- `moments.py`: `flag_pushes()` (R-371: players on a flagger who is on his own, with who helped, died, dropped, the pickup delayed), the flag route, door, hold and boost distance in `flags_record()`, `flag_lead()` (R-375), `pregame()`, `posture()` (R-376), `timing()` (R-377), `monk_counts()` and `on_lord()` (R-378). `story.py` prints each from its record.
- 22 draft thresholds in `common.py` (PUSHFLAG_R to LORD_GAP_S), to confirm. Over 606 matches: 1,181 pushes on a flagger (1.9 a match), 1,324 flag routes read to the stand, 987 full-flag and 738 half-flag stretches, 1,006 postures, 293 timing choices (114 delayed pickups, 80 held to the boost, 35 stayed to help, 64 left before the res), 4,933 monk count changes, 1,061 stretches on a Guild Lord told. The story's median length is 164 lines a match.
- The line-up now checks the seven kinds it used to set aside (first reading: building 419 of 434 seen events, held-out 164 of 208); lead, route, monks, the Lord and pushing the flagger read well, posture and timing did not, which led to R-405 and R-414.
- Fixed on the way: a flag dropped at the spawn and taken again by the same player was read as returned (hdm v HC 2:56: the missed pickup was placed before the drop); captures 5,245 to 5,249, pickups given 69 to 72. `story.py` stopped on 8 of 606 matches (a player dead 10 s after a fight ended had no place). Every other all-match count is identical to the count before the change.
- Denning ruled R-399 to R-404 the same night, built on the branch (4dc4347): posture on either side with a small damage allowance; a fifth timing choice (a flag held back in hand, or left at the spawn); a main team push keeps `onto_flag`; flag lead as timing (how much of its run each next flag has done: a full flag = the backup at the stand, half a flag = 0.3 of a run ahead); the delayed pickup at 12 s; the other thresholds as they stand.
- After the rulings: seen events 421 of 433 (97%) building, 167 of 208 (80%) held out; calls 109 of 157 and 61 of 83. Over 606 matches: 600 full-flag and 664 half-flag stretches, 3,205 postures (1,367 on the enemy's ground, 1,838 on a team's own), 780 pushes walked onto a held flag, 91 delayed pickups, 2,120 flags held back, 1,460 left at the spawn. Posture gained one statement in each set for 2,199 more records: still the weak word.
- `thresholds.py sweep NAME values [--data ...]` (with `GVG_TRY` in `common.py`): what a looser or tighter threshold does to the records and to the building games' line-up, without editing the engine. One comms statement retyped as a plan (R-400).
- Next morning, R-405 to R-415 (5f43768). Posture dropped as a word of its own; `standoffs()` records the disengage, framed on OG v hdm (R-411, R-413: the two main teams, five or more each, within 4,000, no more than 0.4 hits a player in any 10 s, for 35 s): 146 over 606 matches (0.24 a match), and the story stops telling one as a fight. Flag lead is a tally (R-408: 1 for the stand, plus the share of the next flag run done, plus up to half for the following runner back at the spawn; his bands at 0.35, 0.8, 1.3, 1.7). The delayed pickup is 10 s; a held flag is 45 s around the stand, and a flag left at the spawn is told, only while the enemy holds the stand (121 each). R-412 records what the flag readings are for.
- Reading step 3 begun: golden stories regenerated (draft 6, 15 games, 2,199 lines); the blind check against his 13 notes (the opening and the last two to three minutes before each moment) found the new lines in agreement in eight games and one fault, fixed: a hand-off under a push was told as a dropped flag. Line-up with posture and timing statements set aside when not a true stand-off or a deliberate hold (R-414): seen events 422 of 426 (99%) building, 163 of 196 (83%) held out; calls 108 of 157 and 61 of 80. A stand-off on a split was added (R-415: 60 over 606 matches), and the gate review of the 33 held-out misses was opened at his direction.
- Evening: the gate review (R-416 to R-418; 7837d95). His answers on the 33 held-out misses: 7 confirmed, 8 withdrawn, 18 stand. The engine as reviewed agrees with 171 of 188 things seen (91%): the reading gate is passed. His question on Weeping Stone's doors found door routes cut at the first cell off the walkable ground (13 doors, seven halls). Built from the misses: `way_out()`, splits told by who set out together, a main team going home as an answer, swaps in an answer, drops told where they lay, repeated pickups and unattributed captures repaired (captures 5,249 to 5,257), the flag route to the stand, left-before-res at every res, Lord damage in the state line. He then withdrew two of the three left and ruled a push on a flagger counts from 4 s when he reaches his team with them on him (R-418; 1,179 pushes to 1,287). After them: held-out 186 of 186, building 422 of 426; 1,607 door lines (2.7 a match), 104 answer swaps, left before res 64 to 79; golden stories draft 8.

## 2026-11-11 (sixth): rulings R-390 to R-398; R-391 and R-392 built (branch `bundle-4`, aa39a29)
- Denning confirmed the 17 draft thresholds (R-390), ruled own footies (R-391), a split whose main team is dead (R-392) and no Shadow Step input (R-393).
- R-391: `place_at` names a team's own footies within reach of its own living footmen, by front or back group (a dead footman's group is read from where his killers stood); a fall back that comes to rest there is told as falling to them.
- R-392: `main_team()` keeps the main team as its survivors, or nobody, while its dead are down; 88 fewer main team pushes over 606 matches (1,993 to 1,905), 16 more split attempts. Apes v hold is one split from 0:24 to 5:00.
- The line-up takes a split's end from its split fight record. Seen events 365 of 365 (building), 136 of 162 (84%, held out; the one gained came from that change to the check); comms calls 106 of 152 and 59 of 76.
- He then ruled R-394 to R-398: the decision gate (his notes on the 15 golden moments, and the calls on comms); he marks game 1's story only; after his review the reading gate counts only the engine's misses, with two new games if it fails; the held-out files moved to `data/lineup/held/` (`lineup.py` prints their lines only with `--gate`; branch at 0c46762); his list before the next training run. REDESIGN.md rewritten to match (the reading stage, both gates, the build plan, that list).

## 2026-11-11 (fifth): the reading's open items, and the thresholds counted (branch `bundle-4`, 9fca5f5)
- Men's hand-off at 2:17 (hdm v Men): gvg.report recorded the dervish's capture with no pickup. `Moments.flag_ev` now gives such a capture its pickup (where a team mate dropped the flag, else at the spawn): 69 of 5,245 captures in 58 of 606 matches. The story had been missing that capture altogether.
- The xxx air elementalist at 12:52: the split fight fell back into the main fight for a moment, so no join was seen. A split fight's record now keeps `pulled` (a player taken off it onto the main fight, 231 in 111 matches) and the story tells it. Reading every player's company against 16 s earlier was tried first and dropped: it added a third more joins, most of them a leave and a join two seconds apart.
- Line-up: seen events 364 of 365 on the building games, 135 of 162 (83%) held out, unchanged; comms calls 104 of 152 and 59 of 76. The statement for 12:52 is retyped to the air elementalist alone (it had named both).
- Shadow Step: 24 casts by a flag carrier in 658 replays; in all 19 where he steps the flag drops 0.3 s after the cast starts (first 20 August 2026), and none shows the flag kept. The change predates every stored case, so no date is needed.
- `tools/golden/thresholds.py`: the all-match counts beside the 17 draft thresholds (606 matches: 10,699 joins, 887 split fights, 199 swaps, 24.8 ground moves a match of which 11.9 told, 1,546 undefended stretches, 2,581 stretches on pit NPCs).

## 2026-11-11 (fourth): timestamped commentary and comms lined up with the record
- Denning sent 17 timestamped transcripts (7 of his own on golden games, 10 of Maga's comms) and ruled R-368 to R-372.
- `tools/golden/lineup.py` (branch `bundle-4`): paraphrased statements a line (`data/lineup/`, on main) checked against the story and the fight numbers; kinds the story has no word for are counted.
- 16 transcripts filed (12 for building, 4 held out, R-370): 1,126 statements; of 761 checked, 555 agree (73%; held-out 74%), 206 differ.
- Reads well: caps, deaths, who goes back for the flag, fight numbers, NPCs. Reads badly: collapses (25 of 66), swaps (0 of 5), falling back, pushes, answers, a split's later joiners listed from the opening, pre-game flag events, a half run (hdm v Men 2:01).
- Denning ruled the scope (R-373): build flag route, pushing the flagger, flag lead, posture, timing; plans, options, reasons, micro calls and build labels stay out; what reads badly is fixed in the engine's rules (R-374).
- Built on `bundle-4`: the split fight record (R-365) and joins, leaves and swaps read player by player (`moves()`, `split_fights()`); xxx v ohno's back side is one record 0:30 to 14:14 where six split attempts stood; joins agree 35 of 66 (from 25), swaps 3 of 5. Six draft thresholds in `common.py` to confirm; all-match counts and the golden stories not yet rerun.
- Then on the branch: answers (a defender who traded damage; later defenders told), split openings, retreats told with both teams, the flag at the gates; all 516 matches run clean (711 split fights, median 92 s; 12.9 joins per 10 minutes; 507 swaps, a count not yet trusted). Line-up 76%, held-out 77%; gate 90% and golden set of 15 (R-380).
- Replays queued: 453bd7a0 (Men v OG), cc1e770d (NwAy v ohno, stored as 11:49; the comms run 28 minutes), ee3a719f.
- Denning ruled R-379 to R-382 (vine seed transcript dropped; gate 90% on held-out games; solo split; golden set of 15, the other 15 parked). 90 random matches from 2 September on fetched (606 replays; the records read all of them).
- Then on the branch: solo split, swaps from each stay, the ground record `ground()` (main team and each side of a split fight), 'through mid' from his collapse route, the pit by its NPCs, side fights cut from a bigger fight, `undefended()`, `on_pit()`, hand-off by a brief carrier. R-383 to R-389. He reviewed the 61 seen misses of the building games: 12 were the engine's (10 fixed), 5 calls withdrawn, 36 confirmed. Seen events 99% (building), 83% (held-out, not reviewed); comms calls 68% and 78%. About 17 draft thresholds to confirm.

## 2026-11-11 (third): the engine's split, push and flag records (branch `bundle-4`; stories draft 5)
- Denning ruled R-355 to R-364 and directed that the record, not the description, is the work (R-362).
- `moments.py`: `attempts()` (split attempts and main team pushes, one record each), `caught()`, `flags_record()`, `main_team()` (the part that carries the flags and stays; the part on the front lane when the other went round the back), `lane()`; `common.flux_at`. `story.py` prints from these; the old "go to split" and "go back to defend" lines are gone.
- Checked against Nick's three games (12 of 13 attempts, composition and answers right) and four of the blind notes (opening and solo splits agree; an even 4v4 split fight that crosses the middle does not).
- 513 matches run in 2.5 minutes: 1,909 splits, 1,681 pushes, 22 flags carried with a split, 226 splits back ahead of or behind their defenders.
- He then ruled R-365 (an even split fight is one record while the same groups stay engaged), R-366 (back cap as built) and R-367 (solo splits parked). R-365 is not built.

## 2026-11-11 (second): Nick's commentary lined up with the story (stories draft 4)
- Denning attached eight of Nick's transcripts and nine report links. The transcripts carry no timestamps; five reports were not stored and were fetched (`replays/requests.txt`). One link (00cb0759, xxx v Apes) has no transcript.
- Lining up works without timestamps: deaths, caps, splits and NPC kills in the commentary fall in the story's order, an anchor every 30 to 60 s. Four games added to `data/commentary/nick.json` (now 9 games, 81 claims, each with the story's check). One game (983a47db) still to do.
- The commentary found four plain errors in `story.py`, fixed on `bundle-4`: deaths in different places merged into one line; "N s before the base res" read from the replay clock, which is off by up to 2 s (it now reads whether the res took the player: "just too late for the base res"); no line for the Lord's death (the story now ends there); a resignation shown as a Lord kill and a list of deaths.
- Stories regenerated (2,342 lines); only death, Lord and resignation lines changed; none of his marked lines; blind notes agree ("before time", "right after time", "gets based").
- "Boss" in the transcripts is September's flux (Like a Boss), not the morale boost: the file's vocabulary note and three older claims corrected. The engine has no reading of any flux.
- Waiting list for his ruling (nothing built): the flux and its holder, opening splits, main team in a 4-4 (R-335 against the monks rule), returning defender, arriving ahead after a collapse, caught out of position, runner-seconds away, inverted position, map objects, minions, pushing in before the defenders' base res.
- He ruled the same night (R-355 to R-362): six items yes, Druid's Isle items not yet, and the record is the work, not the description. `moments.py` checked against Nick's splits: about 11 of 15 attempts found, about half its split records repeats or not splits.

## 2026-11-11: the story rewritten from Denning's first marks (branch `bundle-4`; stories draft 3)
- He marked game 1 (BcS v hook): 7 lines wrong and a note asking for the game state (who is where, what they are doing) and for when players go to run, not only pickups. `story.py` now writes STATE lines at the opening and each minute, who leaves to go back for the flag, a dropped flag that stays where it falls and its return, resurrections, footmen taken, where the next runner came from; fights are told only once damage is traded, and a fight's place and numbers are followed apart.
- Places: footies only where the footmen are engaged (R-307), a door is its drawn route out to 1,500 past the base, his greater stand areas (all 14 halls) come before doors. Low team health under 85% (R-352); no energy estimate for now (R-353); golden page shows the story first (R-354).

## 2026-11-10 (evening): the engine starts to read a match as Denning's notes do (branch `bundle-4`)
- Denning set the first drop-down labels aside and wrote notes on 14 golden moments; rulings R-334 to R-347 (greater stand area; main team in a 4v4; flag position and stand holder both; pinned teams; one flag a team and the four hand-off and double run forms; the model thinks as his notes do, R-341; golden test in two parts).
- Drafted on the branch: the flag ledger (`Moments.flag_lives`: 5,977 flag lives; single run 36%, returned 19%, hand-off to cap 15%, double run full 13%, half 7%), every fight with its numbers (`Moments.fights`), places in his words (`Hall.place`: doors, front and back footies, greater stand area), and `story.py`, which prints the chain. Against his notes on three games the numbers, places, swaps, deaths and flag forms agree; the "why" words and routes are not written yet.
- Map page: area type "Greater stand area", drafted for 9 halls from where fights of 3+ a side stand around the stand (`tools/maps/draft_greater_stand.py`); the engine reads his drawn area where one exists.
- Later: rulings R-348 to R-351 (on time; under pressure is health, energy and deaths, position the result; 12 s to count in a fight; numbers advantage in every fight). The story now says how a player came (through mid, through the pit, by a door), whether an answer was on time, swaps, who falls back and whether under pressure, who falls out. Golden page rebuilt in two parts (R-345): his note, then the engine's story of the game to mark; stories written for all 30 moments.
- Night: R-352 to R-354. Low team health under 85%; energy left out for now. The golden page now shows the engine's story first for him to mark, with his 13 earlier notes kept as the blind check; stories regenerated (draft 2) on his 14 Greater stand area labels.
- Also in the branch from his rulings: cast prevention by casts punished (R-330), spikes signed (R-331), play for 28 on pit NPCs from 12:00 (R-332), the worth of each team's next boost in every moment (R-333).

## 2026-11-10 (second session): redesign step 2 started on branch `bundle-4`; golden moments page
- Denning accepted Isle of Solitude's flag spawns and ruled Weeping Stone's unmirrored outer archer as in the game (R-318); the audit reads clean, so step 2 began. Rulings R-318 to R-324 (more than half = at a place; footmen from the labels; gained elsewhere; the branch; pass rates left to Claude; all five proposals in the bundle).
- Branch `bundle-4` (not on main: one bundled engine change, one rebuild). `hallmap.py`: zones from the labelled areas (R-306), walked distance over the outline with teleporters as hops of no length (R-316), footmen reach measured around the Footman labels (1,190 to 1,620 units by hall; `data/benchmarks/footmen_reach.json`). `state.zone` and the three map numbers read it; the labels and outlines join the cache key.
- Read against the old circles on one match a hall: 35% of player-seconds change zone, mostly backside to own base and push side to enemy base (the labelled bases are far larger than a 2,500 circle). Walked map numbers against straight lines: Nomad's Isle flag run 4,330 to 8,964, Isle of Jade 9,232 to 6,998 (teleporter), bases apart on Nomad's 5,334 to 17,050.
- `moments.py` (draft, REDESIGN 2.3 to 2.7): departures labelled by what they became, triggers for families 1 to 3, scenario, the call read 20 to 30 s later as an allocation, forced reads. 506 matches: 23,041 moments (9,135 flag decisions, 3,570 split answers, 10,336 numbers moments), 19% forced, 70 s on 4 cores.
- Found by the draft: in 39% of flag decisions the main group stands in no named place (on the backside 14%, on the push side 14%, in the enemy base 9%), and 27% of split answers are a count no named call covers (most often three or more against a solo split). The call lists need options for these, in Denning's words, from the golden moments.
- Site: Model > Golden moments (`assets/js/pages/golden.js`, `data/model/golden_moments.json`): 30 moments (one for each of the 27 scenarios of families 1 to 3, plus a double run and two forced reads), each labelled by hand: real or not, what the leave became, scenario, call, shape, forced, and an optional sealed "should have done". The file never holds the engine's reading. `tools/golden/golden.py` (on the branch) picks and scores.
- Later the same day: rulings R-325 to R-333 (definitions confirmed; how to write to Denning; cast prevention by casts punished; spikes signed; play for 28 on pit NPCs from 12:00; enemy boost worth), the last four in the branch. First six golden labels scored (found 5 of 6; trigger, runners and rest 2 of 5 each); his notes read for what the design misses (HANDOFF "Open rulings", items 1 to 7).
- Label notes for Denning: Warrior's Isle has no Flag stand point (the engine uses the replays' stand); Isle of Meditation has two (the one in the Flag stand area is used, R-308).

## 2026-11-10: all 14 halls labelled; label audit and hall features
- Denning labelled the other 11 halls (43 to 59 labels each) and gave each hall's specifics. New `tools/maps/audit_labels.py` checks labels against R-310: pit roster, one res shrine and flag spawn a side, equal NPCs, doubled labels, and mirror partners (the hall's symmetry is fitted from labels that come one a side; used only where 90% of the outline maps onto itself).
- Found: no flag spawns on Corrupted Isle, Isle of Meditation, Isle of Solitude; no res shrines on Isle of the Dead; Nomad's Isle has no Knights and four Footman labels inside the pits (17 replays: two knights a team, no footman); Warrior's Isle top right pit has no archers (7 v 5); Isle of Weeping Stone has doubled flag spawn and flag stand labels. Looser: Isle of Meditation's north res shrine sits about 1,000 units from where replays and the mirror put it; a Frozen Isle bridge and a few choke points have no partner.
- NPC counts per team in every replay agree with the labels wherever enough NPCs were attacked; per-team counts above the labelled number (Imperial Isle 7, Isle of Meditation 6) are team mix-ups in the replay, since both teams together never exceed twice the labelled count.
- `draft_labels.py --only=<types>` drafts just the missing types on a hall already labelled by hand: flag spawns (and stands) for the first three halls and Isle of Meditation's north res shrine are now offered on the map page. The page hides a drafted point where a label of its type already sits, and gains the point types Trebuchet, Repair kit, Health shrine, Flame sentinel.
- Hall specifics saved: `knowledge/guild-halls.md` (wiki facts and Denning's lines per hall), `data/maps/hall_features.json` (footmen, fall-back zones, environment effects, objects and flag routes by label id, each hall's decisions with their family), RULINGS R-310 to R-314, REDESIGN.md (hall features in the layers; teleporters as hops of no length in path distance). Five halls have no footmen.
- Follow-up the same day: Denning corrected the gaps (Nomad's Isle has knights and no footmen; res shrines on Isle of the Dead; pit archers on Warrior's Isle; doubles removed). Left: Isle of Solitude's two flag spawns (drafted) and one unmirrored outer archer a side on Isle of Weeping Stone. Seven labels retyped with his approval (Trebuchet, Repair kit, Health shrine, Flame sentinel).
- R-315 (Weeping Stone's gate lock only from the back side), R-316 (a route drawn through a teleporter overstates the walk; the hop counts as no length), R-317 (label readings confirmed). `audit_labels.py --routes` gives drawn and walked lengths (Isle of Jade coral flag runs 11,500 to 12,000 drawn, 6,700 to 7,300 walked). The engine fix waits for the step 2 rebuild: waiting list in causal_map.json, REDESIGN item 2.2.
- Wiki map images could not be opened from the workspace (text only). Not an engine change: nothing in tools/replay_analysis changed.

## 2026-11-09 (late): decision redesign planned, step 1 built (no rebuild)
- Denning's review of blind rounds 1 and 2: the picks did not get to the point and the options were unreadable. Plan in docs/REDESIGN.md: five decision families with scenarios, calls read as allocations over 20 to 30 s, shape (who, when, which way), objective and mechanics, one decision card with three verdicts, enemy execution scored, the TQs replaced by the card. Rulings R-292 to R-305 confirmed the same evening (R-296 widened to a player leaving base; R-304 offence or defence as objective; R-305 the double run).
- Blind test: round 3 void (unanswered, sealed parts never opened); rounds 1 and 2 marked first design; Train batch input `blind` defaults to no. advice.py and blindtest.js: a call is priced only with 5+ similar cases, "matched the team" is no longer a score, one cumulative total with a 90% range, a reason asked for whenever Denning differs from the model. Checked with a mock round: site and advice.py give the same figures.
- Site fix (core.js): saving a file over about 120 KB failed with "Maximum call stack size exceeded"; blind_tests.json was at 107 KB, so the next round's saves would have failed.
- Guild hall maps (Model > Guild hall maps, assets/js/pages/maps.js; tools/maps/build_maps.py): all 14 halls drawn from gvg.report's walkable outline, with flag stand, team starts, flag spawns and estimated NPC spots; Denning adds points, areas and routes, saved to data/maps/labels/. The engine does not read them until bundle 4. Five halls (Burning, Druid's, Frozen, Nomad's, Isle of the Dead) had no stored outline because gvg.report serves them only by map file id; found with the probe workflow (now takes named endpoints, `pick` and `grep`) from five reports Denning linked, added to the replays branch, and replays.mjs now asks by file id too. A walked-area outline remains as the fallback for a hall with none.
- Denning labelled Corrupted Isle, Isle of Meditation and Isle of Solitude (45 to 52 labels each). Checked as the engine would read them: both sides carry the same roster on every hall, every flag run starts within about 200 units of the replay-derived flag spawn and ends at the stand, and no route point is off the walkable area. The map page now draws areas cut to the walkable ground in a colour per type (smaller area on top), routes by type with a start dot and an arrow, points by shape, a key built from what the hall shows, and layer toggles; new label types (Miasma, Fireball zone, Footmen area, Obelisk flag stand, Gate lever, Teleporter entrance and exit, Collapse route, Teleporter one way). Findings for step 2 are in REDESIGN.md "What the first labelled halls show".
- Draft labels from replays (tools/maps/draft_labels.py; data/maps/draft/): flag stand and its area, flag spawns, res shrines, pits, bases, flag runs, front and back doors, teleporters with direction; Denning keeps choke points, NPCs, gates and hazards. Scored blind against his three halls: flag runs 69 to 177 units from his lines, front doors 72 to 245, back doors 59 to 211 (617 and 635 on Isle of Solitude, where the draft stops short), res shrines 130 to 220 (one at 1,066 on Isle of Meditation), both Solitude teleporters found and none invented elsewhere, bases 75 to 91% overlap, flag stand areas 56 to 77%, pits 45 to 57%. The door ring and the base rule were set on these same halls, so expect less on new ones. Map page: buttons for Vine seed, Hazard, Lava, Tar, Ice, Water. Rulings R-306 to R-309 appended.
- Draft layer on the map page: drafts for the 11 unlabelled halls (166 in all) are drawn dashed and listed with their evidence; Denning accepts each (copied into his labels with `from_draft`) or removes it (`dismissed` in his labels file); draft ids are stable across rebuilds. Not drafted where the replays are thin: some back doors (Jade, Nomad's, Druid's, Warrior's, Burning), flag runs on Isle of the Dead, several res shrines. Teleporters drafted on Jade (4), Nomad's (4), Imperial (2) and Weeping Stone (1), for Denning to confirm.
- Docs: REDESIGN.md added; SPEC section 1, METHODS "The blind test", CLAUDE.md (readability test covers what Denning answers; maps; never add a .py to tools/replay_analysis for tooling) and HANDOFF updated. RULINGS R-292 to R-305 appended.

## 2026-11-09 (night): batches 16 (90 matches) and 17 (60)
- Four Train batch runs failed on GitHub's side (matrix jobs never created, then runs with no jobs) after two runs were queued at once; chunk 6's 45 replays stayed stored.
- Denning chose to train them with 45 new picks as one batch (run 42675808241): 446 matches, 0.355 v 0.47 (+0.115), advice test 4 of 13 clear (power_play joins), P.26 cast prevention -> power play rejected, blind round 2 written, TQs ran.
- Batch 17 (run 42689196937): 506 matches, 0.382 v 0.475 (+0.094; worse by 0.027, interaction pairs swapped), advice test 6 of 13 clear; round 2 scored (Denning ahead), round 3 written.

## 2026-11-09 (evening): bundle 3 from Denning's rulings R-278 to R-287, the Model tab and the blind test page
- Site: a Model tab (`#/model`) holds the engine's pages (discovery now listed); Mechanics keeps the game pages. Blind test page (Model > Blind test): sealed rounds in `data/model/blind_tests.json`, 8 picks (6 random, 2 specific), calls saved with a reason, model call revealed after saving, scored in the browser; Train batch adds a round per chunk (input `blind`).
- Decisions (decisions.py; R-279 to R-281): offence/defence window 15 s; NPCs or DP fires on 3+ kills at or past the enemy footmen; play for 28 or the Lord redefined (from 10:00, a team that has taken enemy NPCs, push for the kill = 3+ at the enemy pit). Measurement layer: all prepared data rebuilt.
- Learned nodes (learnednodes.py): kinds fixed per node by perspective (NODE_KINDS); allocation decisions may be fixes despite the selection flag (ALLOCATION, R-282); pruning order adds Denning's not-clear links last, `denning_keep` never pruned (R-278); P.21 kiting kept by ruling, P.27 pre-kiting split off and P.19 let go by the data (R-283); expected directions and "reads backwards" labels on execution inputs (EXPECTED, direction_check, R-285), honoured in causalchain.py and tq.py.
- Discovery (discover.py; R-286): own_ and diff_ offered, enemy_ shown beside as what the enemy did. Fixed: the two-run history (`discovery_history.json`) was never committed by the workflow, so nothing could pass twice; now committed.
- Model page (modelpage.py): perspective line per node, Importance and Direction defined on the win model, lord damage in damage units with its two parts named, plain baseline names, glossary for boost clock, time down (sign corrected), arrival seconds, runner class and escorts, curve-shape notes, legend for allocation, reads-backwards and the pruning order.
- Docs: RULINGS R-278 to R-287; SPEC sections 1, 5, 6, 8 replaced; METHODS "The blind test".
- Direction signs ruled (R-288 to R-291): fight-outcome list as Denning gave it (no sign yet for pre-kiting, peel, spikes, healer focus); runner_escapes retired (a Shadow Step drops the flag now); four measurement proposals on the waiting list (control by distance to the stand, flag dropped by Shadow Step, hex value incl. trigger damage, NPC healing by target and kind). Fit layer only; carried by the next chunk.
- Blind test picks carry their context (both teams by zone, flags, stand, morale, pit NPCs, Lord damage, builds, the split in play), the question in words, a terms list and the gvg.report replay link (`/report/<id>#map`).
- Rebuild (run 42645700361, 56 min): 0.354 v 0.471 (+0.117), the same within noise; advice test 3 of 13 clear; collapse at its cap; round 1 of the blind test written. Then (report layer) the direction rule applied at the row too: a team that did more of a good thing than usual is never shown a fault or a fix for it (tq.py, causalchain.py).

## 2026-11-09 (later): outstanding items after the review, no chunk
- Update matches (run 42618614199): the last 20 listed matches stored, 0 remaining.
- Discovery run 1 on the variable catalogue (run 42618611013, 4.5 min): 1,633 tests, 137 passed the screen, 27 passed once, nothing offered yet (two-run rule). Enemy_* variables among them; ruling asked (HANDOFF.md).
- Blind test sealed (`data/model/blind_test.json`, seed 12): sealed fields base64 and never printed; `advice.py blind_score` added (refuses until every denning_call is filled; scores each call by the mean win-chance change of that choice among the 15 most similar decisions, and against what happened); `--blind-only` flag. The first pick (seed 11) printed its sealed fields and was discarded. Report layer only, nothing rebuilt.
- Readability test 2 filed (docs/tests/readability-2026-11-09b.md): verdict no; ten ranked blockers, five page-text only (queued, HANDOFF.md Next 2), the rest for the next bundle.
- Noted: workflow artifacts can't be downloaded from the chat workspace; the local route (cache pull, `analyze.py --all`) takes seconds.

## 2026-11-09: chunk 6 and the engine review
- Chunk 6 rebuild (Train batch run 42560128096, 50 min) landed with the footmen fix (footmen counted as losses in the win model): 356 matches trained. Honest test clear: glass box log loss 0.358 against 0.472 for strength alone (gain +0.114, 90% range +0.064 to +0.161); 84% of winners picked against 77%; matches even on strength 76% against 59%.
- Review of the engine against its goal (Denning's rulings in docs/RULINGS.md, "Rulings of the 2026-11 review", R-260 to R-277): one model family in four tiers, duplicates retired, strict time order in execution nodes with the enemy's response shown apart, inputs pruned, a standing selection check, discovery limited to decision and execution variables with a two-run rule, one bundled engine change per run of chunks, diff-style reports, a generated model page, a readability test, macro and micro answers kept apart, five new decisions, a variable catalogue and behaviour clusters, the query as the end product, period and strength-band checks, and the held-out advice test plus a sealed blind test as the goal test.
- Documents split: docs/SPEC.md (current state), docs/RULINGS.md (numbered register), docs/CHANGELOG.md (this file), docs/HANDOFF.md (short); session narrative removed from METHODS.md.
- Engine bundle 1 built the same night (one engine change): every learned-node input has a kind (learnednodes.KIND_BY_GROUP, kind_of); the enemy's concurrent response left out of the power-play and pit NPC loss fits and shown beside them (CONCURRENT; links K.5, P.21, P.23 -> K.4 and K.1 -> R.5 status "concurrent"); inputs capped at one per 20 events with the pruning order and a waiting list in causal_map.json (prune_plan); the selection check on decision and execution inputs ("marks the situation", selection_check; such inputs are never fixes in causalchain.py); nodes.py npc_loss and lord_kill retired as fitted nodes (TQ 4 and values read pit_npc_loss); five decision kinds added (decisions.py offence_or_defence, eight_v_eight_or_flag, who_defends, npcs_or_dp, play_for_28_or_lord; KINDS table); TQ 3 and TQ 4 answer macro, micro and "what the enemy did" apart (tq.execution_lines); cache keys by layer (cache.REPORT_LAYER, FIT_ONLY: report edits rebuild nothing); the generated structure page (modelpage.py -> knowledge/model.md); the report's "What changed since the last batch" diff; the TQs and snapshot every other chunk (workflow input tqs, GVG_TQS); candidate tests skipped when none are queued; the honest test by month and by strength band (common.period, strength_band); questions for Denning from the mechanisms (learning.questions_lines); usual_play.json refreshed each run.
- Rebuild after the bundles (run 42569970450, 29 min, no new matches): win model unchanged (0.358 against 0.472); all 11 learned nodes beat their baselines without the concurrent measures; by month September 0.443 v 0.577, October 0.282 v 0.395, November 0.317 v 0.363; by strength band even 0.525 v 0.65, moderate 0.33 v 0.469, uneven 0.083 v 0.078; advice test 2 of 13 kinds clear (runner_choice +1.1, split_or_stay +0.5), advice differs from the usual play in 1 to 5% of cases for most kinds; 5 collapse inputs pruned; 24 inputs flagged as marking the situation. Found: reactive execution inputs (disables, healing on own NPCs) read as faults in TQ 3 and 4 (open ruling in HANDOFF.md); flag-model readings in P.10 reclassified as state (STATE_FEATURES, takes effect at the next fit).
- Bundle 2 built: the variable catalogue (catalogue.py, 180 play variables per team-moment from the replay schema, prepared kind "catalogue") as discovery's only pool, with the two-run rule (discover.py, data/model/discovery_history.json); behaviour clusters with example moments and a page (behaviour.py, formerly discovery.py, knowledge/behaviour.md); the goal test (advice.py: held-out advice test in the report, the sealed blind test file); the query tool (ask.py: a match and a moment in; state, macro, micro, enemy response out).


## Session 4u (2026-11-08/09): the 1 September cutoff, chunks 3 to 5, pressure beyond damage

- Denning: matches before 1 September 2026 don't count in the model; new picks from 2 September on. Strength and lineup
  ratings keep every result (his ruling: replays only). Built as common.TRAIN_FROM / PICK_FROM, common.replay_ids(),
  model.batches() filtered (batches.json unchanged as a record), batch.py picks and adds filtered. Map flag spawns and
  Lord regeneration (game facts) keep every replay. Benchmarks rebuilt on the 176 counting matches before chunk 3
  (forensics, spikes, snare, Lord damage, carry capture, commentary variables; collapse_snare unclear -> supported).
- Chunk 3 (batch 12, run 42533187828, 42 min, full rebuild): 221 matches. Honest test clear: 0.344 against 0.421
  (gain +0.076, +0.008 to +0.141). Cap test chose a 10-point cap; pair test blocked morale x map pairs.
- Chunk 4 (batch 13, run 42536700459, 52 min): 266 matches. Honest test not clear: 0.384 against 0.455 (gain +0.071,
  -0.001 to +0.134); both got worse on the new matches (harder for strength too). Cap test back to no cap; pairs still
  blocked. footmen_diff candidate now improves the win model (0.384 -> 0.371): asked Denning whether to move it in.
  spike_killable_diff rose to 5th (0.213). split_diff: more own players splitting reads worse (-20 points at 4+).
- Clear in both chunks: at the boost clock, running (advanced +2.0, fought +3.2, held +3.7, fell back +3.2 against
  not running and fighting); collapsing on a split -4.8 / -3.2; late game 0 to 1 at the enemy Lord -18 / -20 (clear in
  chunk 4). No longer clear after the cutoff: after a wipe taking the flag (-2.8), boost clock not running and falling
  back, assassin runner. Runner choice usual is now the monk; warrior -1.7 and paragon -2.9 clear in chunk 4.
  Values (chunk 4): death -8.6, knight -8.4, Bodyguard -5.6, archer -4.2, footman -1.7 (now clear), capture +2.2,
  boost +5.7. Links: 34 of 88 supported; newly supported in chunk 4: P.1 -> power play (healer focus), K.11 ->
  collapse (defender snare present), C.strength -> fight outcome.
- Found (not fixed): TQ 4 of chunk 3 (cope v BcS 18:40): the knight died to BcS's Dervish inside the base with both
  Air Eles hitting from outside it; the NPC node counts only attackers in the base (read 1 v 4, 2% chance), and the
  team-position line showed all of cope "backside (contest)". Proposed: count ranged attackers hitting the pit from
  outside, and check the position labels in TQ 4.
- Discovery after chunk 4 (run 42544583826, about 3 min; pit NPC loss node added to the workflow): 958 tests, 56 passed
  the screen (about 22 by chance), 18 discoveries held for Denning (knowledge/discovery.md). Tactical/build ones: more
  hexes or heals on own bars -> fewer fights won; enemy energy denial against own heals and enemy strips against own
  prots (matchup terms); spike and knockdown builds split less; splitters' escape power -> split effect; own area
  damage -> split answer and run defence; enemy snares against own speed and own healing monks -> run defence; enemy
  healing monks -> fewer collapse kills. State ones: morale_total (fights), morale_diff (power play), down_diff_s
  (runs), main_diff (split answer), turtle_diff (split effect), map_flag_run (split chance). Nothing on capture speed
  or pit NPC loss. Awaiting Denning's rulings.
- Engine change after chunk 4 (Denning): 11 discoveries approved, footmen_diff in the win model, ranged attackers on the
  pit (attackers_outside), TQ 4 positions per player, and pressure.py (kiting and pre-kiting vs warriors, dervishes and
  assassins only; degen; baited interrupts; offensive knockdowns; disables; cast prevention) as map nodes P.21 to P.26
  into fight outcome and power play, plus the deaths and kill-conversion nodes, forensics and the snapshot. Snares: area
  = one target, measured Crippled where recorded on half the uses (METHODS.md "After chunk 4").
- Chunk 5 (batch 14, run 42555058885, 50 min, rebuild_forensics yes): 311 matches. Honest test clear again: 0.367 against
  0.452 (gain +0.085, +0.026 to +0.136). New links supported: power play <- enemy kiting, own knockdowns, disables, degen;
  fight outcome <- knockdowns (and the approved own hexes and heals); split answer <- own area damage. Not clear yet:
  baits, cast prevention, kiting and degen on fights. Deaths node: kiting lowers death risk (about -6 points at 3.5 s+
  in 10 s), degen on the player raises it (+10 at 7 to 10 pips), healers disabled raise it (+8.5); pre-kiting reads
  higher risk (+8, likely selection: players being chased). Power play: 1+ knockdowns per 10 s +15 to +20; the enemy
  kiting the power play's melee -9; heavy degen +12; disables read non-monotonic (-14 in the middle).
- Found: footmen_diff reads backwards (-42 points at +4) and values price a lost footman at +1.0: footmen only enter the
  replay's agent list once seen, so 'more own footmen alive' marks a base that was visited. Proposed: count footmen
  lost (deaths), or add the standard footman roster like the pit NPCs. Not built; ask Denning.
- TQ confidence was low on 5 of 8 answers: most fixes carried to the result price under half a win point.

### From METHODS.md: which matches count
- Replays played before `common.TRAIN_FROM` (2026-09-01, the replay index's UTC date) are left out of training and of
  every benchmark built from replays. `model.batches()` drops them from each batch (batches.json keeps the record, so
  batch numbers don't change), and `common.replay_ids()` is the replay pool for analyze.py --all, the shards, fight
  state, forensics, spikes, snare power, Lord damage, carry capture and the commentary variables. 52 of the 228 trained
  matches were before the cutoff (June 1, July 17, August 34), leaving 176.
- New picks come only from matches played on or after `common.PICK_FROM` (2026-09-02); `batch.py add` never adds a
  replay before the cutoff.
- Not cut (Denning): team strength and lineup ratings (strength.py, lineup.py, context.py) still use every stored
  result, since they only rate who is good. Game facts measured from replays also keep every date: each map's flag
  spawns and stand (benchmarks.py spawns) and Lord regeneration (benchmarks.py regen).
- Benchmarks rebuilt on the 176 matches before chunk 3: forensics.json, spikes.json, snare_measured.json,
  lord_damage.json, carry_capture.json, comms_variables.json (collapse_snare moved from unclear to supported).

### From METHODS.md: after chunk 4, rulings and pressure beyond damage
- **Discoveries approved** (chunk 4's discovery; the tactical and build findings, the state ones left out, enemy energy
  denial against own heals held for another run): fight outcome own_hexes, own_heals; power play
  enemy_strips_v_own_prots; split chance spike_build_own, own_knockdowns; split effect own_escapes_power; collapse
  healing_monks_enemy; run defence own_area_damage, enemy_snares_v_own_speed, healing_monks_own; split answer
  own_area_damage (lnrows.APPROVED).
- **footmen_diff** moved into the win model (held-out log loss 0.384 to 0.371 at chunk 4).
- **Ranged attackers on the pit**: the NPC nodes (npc_loss, lord_damage, lord_kill and the learned pit_npc_loss) read
  `attackers_outside`, enemy players hitting the pit NPCs from outside the pit in the last 5 s. TQ 4 lists each player's
  own zone at the second (the phase group's zone had put a whole team "backside").
- **Pressure beyond damage** (`pressure.py`, cache kind "pressure"), per player, measured from the replays:
  kiting and pre-kiting (enemy warriors, dervishes and assassins only), degen (conditions and degen hexes; pip sizes are
  game values, uptime measured; the replays record degen as no damage), baited interrupts (only the provable ones; the
  replays record an interrupt's target only when it lands, so a miss is matched to the enemy within casting range who
  had just cancelled), offensive knockdowns (and on casting targets), disables (Complicate, Power Lock, Power Block,
  Blackout; whether they landed is measured, how long the skills stay disabled comes from the skill text at the caster's
  rank, the one partly rule-based measure; Blackout's target, unrecorded, is the nearest enemy within touch range) and
  cast prevention (Shame, Guilt, Diversion: seconds up, and triggered = ended early right after the target started a
  cast). Thresholds (250 to 1,300 apart for a chase, 200 travel over 2 s and about 37 degrees for pre-kiting, 2 s for a
  bait's cancel) are definitions, not values; what each is worth comes from the nodes.
- Where they go: new map nodes P.21 Kiting, P.22 Degen pressure, P.23 Baited interrupts, P.24 Offensive knockdowns,
  P.25 Disables, P.26 Cast prevention, each linked into fight outcome (own minus enemy per 10 s) and power play (own per
  10 s, and the enemy's kiting and baits against it), all from Denning. The deaths node reads the player's degen, its
  kiting and pre-kiting, and its healers' disables and cast prevention; kill conversion the same for the target. Death
  forensics answer "Pressure beyond damage?", placed against the same role in every stored match (forensics.json
  degen_pip_secs, kited_s, healers_disabled_skill_secs, healers_castprev_secs); "why, in short" names one only above the
  usual band. The snapshot has a per-role table per minute played.
- **Snares** (movepower.py): area snares count one target in the formula (Denning: rarely more than one player is
  snared); uptime stays limited by recharge; the measured figure (hexes, and now Crippled where the replays record it on
  at least half the skill's uses, e.g. Mantis Touch, Signet of Pious Restraint, Earthen Shackles) replaces the formula
  once a skill has 15+ uses, capped at the recharge. Crippled from Hamstring, Caltrops, Pin Down and other attack skills
  is rarely recorded with its skill, so those keep the formula.
- **Footmen** (Denning, after chunk 5): the win model reads `footmen_lost_diff` (own minus enemy footmen lost so far)
  instead of footmen alive. A footman only enters the replay once something touches it, so "own footmen alive" marked a
  base that had been visited and read backwards (-42 points at +4; values priced a lost footman at +1.0). Deaths are
  always recorded. Readings that ran against expectation at chunk 5 (knockdowns on casting targets in fights,
  pre-kiting on deaths) are held for more data (Denning).

## Session 4t (2026-11-08): transcripts, snare and speed power, steps 3 and 4, the sharded workflow, chunks 1 and 2

- Agreed order (Denning): 1) Bounty's and Nick's transcripts, then one engine change and one rebuild; 2) build and test
  steps 3 (discovery) and 4 (chains from the node models) on the current matches; 3) speed-up (spread prepare and the
  event records across machines); 4) the large pull (450+), then discovery and step 4 on the full set. Whether to
  train the large pull in chunks of 50 to 100 is still to decide.
- Dropped by Denning: the two OG comms matches whose claims were never filed (OG v chic, OG v cope U); status
  "dropped".
- Bounty done (7 matches, 57 claims, data/commentary/bounty.json; METHODS.md "Commentary and comms"). BcS v Crew
  (3dd84ec7) was added to the replays; it isn't in a training batch yet: include it in the next batch.
- New measured variables (comms_vars.py; no engine change, comms_vars isn't part of the engine fingerprint):
  scattered (supported), monk_focus (contradicted), collapse_snare (unclear). Awaiting Denning's ruling on which become
  model variables.
- Nick done (5 matches, 47 claims, data/commentary/nick.json): Men v Team, NwAy v SKT, xxx v Men, NwAy v Men, cope v
  Book. Four replays fetched (457b3a21, b31ffe18, 506102ee, 8de08cc4) and BcS v Crew: none in a training batch yet;
  include all five in the next batch.
- Denning's rulings this session: drop open questions Q2, Q3, Q4, Q8, Q9, Q11, Q12, Q13 (done); K19 removed (Bounty spoke
  metaphorically about "one unit"); Return is not a snare; measure the cost of an instant overcap (done:
  `instant_overcap`); add healer focus to the model.
- Engine change built (Denning said go): snare and speed power (movepower.py) in the run, collapse, split effect and
  split chance nodes and in the run or hold decisions; the new split_or_stay decision; healer focus in the power-play
  and fight nodes; instant overcaps priced; Return not a snare (METHODS.md "Commentary and comms", "Built"). Rebuild
  run on GitHub (Train batch, add_batch no; run 42454350473, all jobs passed, about 30 min). The 11 replays not yet in a
  batch (BcS v Crew, Nick's four and others) go into the next batch.
- Rebuild readings (133 matches): glass box 0.375 against 0.463 (unchanged). Collapse node: defenders' snare power is
  its strongest input (splitters die about 5 points less often with weak snares, about 21 more with the strongest),
  link K.11 -> R.1 +0.0066 +/- 0.0036, just short of clear. Runner speed reads backwards (fast runners captured less,
  about -13 points at the top; capture slower by about 7 s): to check (selection, or speed skills used to escape rather
  than run). Healer focus: not clear in fights or power plays. Snare matchup in the decisions (raw, thirds): against a
  lot of enemy snare, not running and falling back at the boost clock -5.9, holding and fighting at an enemy pickup -6.0,
  running and falling back -5.0. split_or_stay: splitting +0.3 overall (not clear); +0.7 against little enemy snare,
  -0.8 against a lot; by map Solitude +2.7, Corrupted +1.9, Weeping Stone -1.8, Druid's -2.2. Captures overcapped
  within 10 s -3.6 (not clear) against +2.4 for captures held longer (clear).
- Step 2 of the agreed order, built (METHODS.md "Steps 3 and 4"): causalchain.py (chains from the node models, fixes
  carried forward; shown in every TQ beside chain.py for comparison) and discover.py with the "Discovery" workflow.
  Tested here on the current matches (all four TQs produce a node-model chain; discovery on the collapse node). Then a
  Train batch rebuild (add_batch no) and the Discovery workflow were started on GitHub.
- Results: rebuild run 42485467768 passed; every TQ shows a node-model chain (e.g. TQ 2: the 26:42 fight read from
  NwAy's side, followed back to Men's 24:07 fight with 1 player in it; fix priced +1.1 win points). Discovery run
  42486486170 passed: 915 variable-by-node tests, 92 passed the screen (about 21 by chance), 27 discoveries held for
  Denning (knowledge/discovery.md). Most are state (morale, numbers, stand, boost clock, flag lead) on the fight, flag
  swing and run defence nodes; the tactical ones: snare skill counts on runs (enemy snares -> fewer captures, run
  outcome; own snares -> fewer enemy captures, run defence), enemy prots and own Deep Wound on split effect, the enemy
  carrying a flag on power plays.
- Known limits of step 4: carries through a fight to a later node shrink a lot (only a share of a lost fight's
  deaths), so most fixes price small at the result; NPC-loss chains stop at the fight before (the NPC node is not a
  learned node yet); "diff" variables have sharp steps near 0 (a -0.01 ready-interrupt difference pushed 16 points).
- Denning's rulings (yes to all): node-model chains replace chain.py; discoveries approved as suggested; minimum-change
  rule added. Plus: runner speed now sets the minimum time to capture; who carries is a variable and a decision
  (runner_choice). Speed-up built (shards). METHODS.md "Runner speed, who carries ...". Rebuild started to test.
- Readings (rebuild 42494559984, same in 42497408038): minimum capture time (runner speed) is now a strongly supported
  link in run outcome, run defence and capture speed (the old raw runner_speed read backwards); part of it is where the
  runner is, not only its speed (read at 5, 15, 30 s into the run). Snare skill counts supported on both run nodes;
  the approved state variables supported on the fight node. Who carries (runner_choice, against the Mes/A-type
  mesmer, the usual): warrior -2.7, elementalist -2.1, paragon -2.7 (clear), assassin -8.9 (clear but partly who
  chooses it), monk -0.8, dervish -1.0 (not clear), ritualist +0.1, necromancer +1.1. runner_class inside the run nodes:
  not clear yet.
- Speed-up result (full rebuilds): shards 3 to 4 min, prepare 11 to 16 min, rows shards 2 min, parts 4 to 5 min (the
  learned part fell from 13 to 4), finish 4: about 32 min either way, because prepare is now the long pole: the win
  model's tables (5 min), cap tests, held-out fits and calibration (4 min) and the fight-state predictions for every
  stored replay (5 min) all run on one machine. Proposed: a third shard round for the tables and fight-state, and 8
  shards for the large pull.
- Denning: build the speed-ups (done: 8 shards, a tables round for fight state and win-model tables, 8 rows jobs);
  train the large pull in chunks of 40 to 50 matches, each with a learning report and the TQs.
- Large pull, chunk 1 started: Train batch with pick 35 (any month) plus the 11 stored replays not yet trained (BcS v
  Crew, Nick's four, others) = about 46 matches; also the first run of the full sharded workflow.
- Chunk 1 done (run 42513495642, about 33 min for 48 new matches; batch 10, 181 matches trained). The win model now
  beats strength alone clearly for the first time (log loss 0.314 against 0.433, gain +0.119, range +0.017 to +0.214);
  every learned node adds to its baseline (flag swing, capture speed and split effect did not before). split_diff
  candidate improves the win model (0.314 -> 0.307): asked Denning whether to move it in. TQ 3 crashed on a phase with
  no group for the team (events.power, fixed; answered in the chat and written into the report).
- Denning's answers on chunk 1 built (METHODS.md "After batch 10"): split_diff into the win model; holds (an 8 Monk
  holding without trying to cap) kept out of run measures; pit_npc_loss learned node (NPC chains price fixes); collapse
  context (split NPC damage, defending NPCs alive, split DP, split healers and self-defence, defenders' damage). Runner
  choice penalties (assassin, paragon): not addressed for now (Denning).
- Chunk 2 done (run 42520678255, about 45 min; batch 11, 228 matches, 47 new). Honest test still clear but smaller
  (0.345 against 0.439; gain +0.094, range +0.02 to +0.158; batch 10 was 0.314). pit_npc_loss node works (0.370 against
  0.515; TQ 4 now has a chain). Collapse node: def_dps and split_dp supported. Runner choice: only assassin still clear.
  Collapsing still -4.2 clear. Raised with Denning: npc_damage_5s is the loss happening, not a fix (move to context?),
  and defenders_elsewhere should chain back to the fight before; test whether split_diff hurt the honest test.
- Denning on chunk 2: disregard the three engine questions (npc_damage_5s as context, chaining defenders back to the
  fight, testing split_diff), so TQ 4 will keep listing "no damage on the NPCs" as its top fix: read past it. Asked
  what discovery is and what is left; told him the issues: single-batch findings move (act on results clear across 2
  or 3 chunks; offered to mark them in the report), "partly who chooses it" readings are hints, the honest test dipped
  once, the hold and collapse thresholds are Claude's definitions, NPC and Lord data gaps, mixed seasons, run time
  growing (about 45 min a chunk). Open: whether to run discovery now or after chunk 3; whether to mark findings that
  stay clear across chunks.
- Next: discovery (Discovery workflow; held for Denning's approval), chunk 3 (Train batch, pick about 45, add_batch
  yes), explain it (snapshot, TQs, questions), update this file.
- Found: data/model/usual_play.json still holds the 30-match readings; the current ones are only in
  data/model/reports/latest.md (check whether the Train batch finish step should rewrite it).

### From METHODS.md: Bounty's and Nick's matches, new measures, the engine change
- Bounty's seven matches (session 4t, 2026-11-08): Apes v cope, 옷옷옷옷 v Book, OG v hold, Team v push, cope v hdm, True v
  One and BcS v Crew (replay fetched for it). 57 claims in `data/commentary/bounty.json`, each checked. Nick's five
  (same session): Men v Team, NwAy v SKT, xxx v Men, NwAy v Men, cope v Book (four replays fetched). 47 claims in
  `data/commentary/nick.json`.
- New measures in `comms_vars.py` (144 matches): `monk_focus` (groups hitting mostly healers kill in 19% of phases
  against 13%: contradicts "don't go after the monks", partly selection, tactics `K6`); `collapse_snare` (a snare carrier
  among 2+ defenders, Return not counted: a splitter dies 20% against 11%, supported, `S33`); `instant_overcap` (16% of
  captures are overcapped within 10 s; the capturing team lost more than it killed from the run's start to 30 s after,
  22% against 16%, supported, `F36`; partly the situation); `split_size` (3-player against 4-player splits into the
  base: a pit NPC taken 36% against 35%, unclear, `S38`); `scattered` kept as a measure only (Denning: Bounty spoke
  metaphorically). New lines `F36`, `F37`, `P15`, `S38`, `S39`, `O4`, "cycle" and "inaccuracies" under Language.
- Built (Denning's go-ahead, session 4t), one engine change and one rebuild:
  - `movepower.py`: snare power and speed power per player, from the skill data at the player's attribute rank
    (match data attrs, rank 12 when unknown): snare = slow fraction x seconds per use (capped at the recharge) x
    targets (adjacent 1.5, nearby or area 2) x uses per minute; speed = speed bonus x seconds per use x uses per
    minute; escapes = Shadow Step skills. Return is an escape, never a snare. Hex snares are checked against the
    replays (`movepower.py bench`, data/benchmarks/snare_measured.json, in the cache fingerprint): with 15+ uses the
    measured slowed seconds per use replace the formula (e.g. Siphon Speed 6.2 s per use against 13 by formula: hex
    removal). Crippled can't be measured (the replays record it only now and then), so condition snares keep the
    formula.
  - Learned nodes: run outcome (runner speed and escapes, enemy snare power within 1,300 of the runner), run defence and
    capture speed (runner speed, defenders' snare power near the runner), collapse and split effect (snare power of the
    defenders who actually came; splitters' speed and escapes), split chance (team snare, speed and escape power
    replace the skill counts), power play and fight outcome (healer focus: share of damage on enemy healers, P.1).
    New groups K.13 (mobility) and K.11 (control) in those nodes; the collapse node's old C.builds counts are gone.
  - Decisions: every decision record carries the snare matchup (own and enemy snare power of the live players, own
    speed power); the boost clock, enemy pickup and the new split_or_stay decision are adjusted for it and broken down
    by it in thirds (report "By snare matchup"); split in base carries the defenders' snare power. split_or_stay: every
    30 s from 1:00, a team not already splitting with 6+ alive either starts a split in the next 30 s or stays.
  - values.py prices captures overcapped within 10 s apart from those held longer (`F36`).
  - `buildfeat.FEATURES["snares"]` no longer counts Return.

### From METHODS.md: steps 3 and 4 of the learned causal map
- **Step 4, chains from the node models** (`causalchain.py`): a result is traced back through the learned nodes. The
  result's node reads the moment with a held-out model (learnednodes.py now keeps each node's six fold models of the
  "all" variant and which fold each match was held out in; data in the cache under fits/lnode, keyed by
  learnednodes.py alone). Each variable's push = its curve at this moment minus its curve at its usual value (the
  median over every trained row of the node; the nodes are additive, so the pushes separate). A variable that is
  another node's result is followed back (flag lead -> the flag swing before; own deaths and numbers -> the fight
  before; a split answer's latency -> the split-answer node) when it sits on the bad side of its usual value, the two
  biggest groups at each link, back to the last reset or 3 min, at most 4 links deep; a fight read from the enemy's
  side has its "enemy_" numbers read as this team's own. Fixes: any play variable (P, K, A.mesa_free groups) among the
  pushes, set to its usual value; the node is read again and the change carried link by link (seconds carry as they
  are, and a flag swing keeps a carried lead; a fight's chance carries as that share of a lost fight's deaths, the
  median over every trained fight, read at full size and scaled because the curves are in steps) to the result's
  node, priced with values.py (a fight = the deaths of its losing side; flag seconds through the held-out win model).
  Shown in each TQ beside the rule-based chain (chain.py) while the two are compared; it replaces the rules once
  Denning approves. Context (strength, builds, clock, map) is never a fix.
- **Step 3, discovery** (`discover.py`, workflow "Discovery", one node per machine): every variable the engine measures
  about a team at a moment (the win model's state table, prefix s., and the build and matchup features with snare,
  speed and escape power, prefix b.) is joined to each node row (same team, the 5 s state at or before the row) and
  tested on unseen matches with the node's own 6 folds. Screen: a one-variable glass-box curve fitted on top of the
  node's held-out readings (its starting score), gain = held-out loss without minus with. Confirm: the best 6
  screen gainers per node refitted as a link test (the node plus the variable against the node). A discovery =
  confirmed gain more than twice its spread and up in at least 5 of 6 folds; held for Denning's approval
  (data/model/discovery.json, knowledge/discovery.md), never added automatically. The page states how many screen
  passes chance alone would give. Tested here on the collapse node (92 variables, 49 s): no discovery yet; closest
  morale difference and fight state (not clear).

### From METHODS.md: runner speed, who carries, approved discoveries, the speed-up
- Runner speed (Denning): the runner's speed skills set the minimum time required to capture. scoreboard.py's carry
  speed per player = the faster of its measured full carries and the average carry speed (205) times one plus its bar's
  speed bonus (movepower.speed_bonus: speed power / 60, capped at the bar's biggest single bonus, since boosts don't add
  up). Every flag ETA, response, flag lead and "slower than possible" follows. The run nodes' raw runner_speed is
  replaced by min_capture_s: seconds the carrier needs at least from where it is, at that speed.
- Who carries (Denning: capping on a warrior, a midline, a dervish or a monk is a strategic decision): runner_class
  (common.runner_class, the carrier's primary profession, coded 0 to 9) in the run outcome, run defence and capture
  speed nodes (P.10), and a new decision, runner_choice (every fresh run from the spawn; the usual play compares
  carriers in similar situations and by snare matchup).
- Approved discoveries (Denning, all as suggested): state variables as context (S.scoreboard) in the fight, flag
  swing, run, power-play and split nodes; snare skill counts on the run nodes (enemy snares on run outcome, own snares
  on run defence) and the defenders' prots on split effect (C.builds); Deep Wound on split effect left for more
  matches. Joined onto the rows from the state table and build features (lnrows.APPROVED).
- Chains: the node-model chain (causalchain.py) replaces chain.py in the TQs. A cause or fix must sit at least a
  quarter of the variable's spread (interquartile range over the node's rows) from its usual value.
- Speed-up: Train batch now runs fetch -> four shard jobs (cache.py shard k 4: analysis, node rows and event-layer
  records for every 4th match) -> prepare (merges the shards' cache files; analysis then takes 15 s) -> four rows jobs
  (cache.py shard_rows k 4: the learned nodes' rows, which need the event-layer values from every match) -> parts ->
  finish. First sharded run (full rebuild, before the rows shards): shards 2 to 4 min, prepare 11 min (9 of them the
  win model's tables, held-out fits and calibration), the learned part 13 min (rebuilding every node's rows on one
  machine, slowed by recomputing each bar's powers per row: now memoized), finish 3 min; 32 min in all.
  Second run (with the rows shards): learned part 13 -> 4 min, but prepare 16 min (tables 5, cap tests, held-out fits
  and calibration 4, fight-state predictions for every stored replay 5) became the long pole. Third round (Denning,
  before the large pull): seven "tables" jobs (cache.py shard_tables: the fight-state predictions for one of the six
  groups and that group's win-model tables and value events; "extra" = the stored replays outside the training set,
  fightstate.build_group / build_extra, the same fits as build) between the shards and prepare; shards and rows jobs
  now 8 machines each.

### From METHODS.md: after batch 10 (Denning's answers)
- **split_diff moved into the win model** (features.py VARIABLES; it was a candidate since batch 1). Held-out log loss
  0.314 to 0.307 in batch 10's candidate test.
- **Holds** (`common.is_hold`, `carry_progress`): Denning, an 8 Monk sometimes holds the flag without trying to cap. A
  carry of 10 s+ that does not end in a capture and never closes a quarter of the way to the stand is a hold. Holds are
  marked on every flag run (`hold`, `progress`) and kept out of run_outcome, run_defence, the runner choice and the
  runners table's capture rates (the table shows them as a column).
- **pit_npc_loss learned node** (R.5): the node model's npc_loss moments (nodes.py) read for the defending team, with
  defenders in the pit as play (P.11), healing on the NPCs (K.6) and damage on them (K.1). causalchain.start_npc starts
  from it (the last moment in the 15 s before the loss), so TQ 4 can price fixes.
- **Collapse context** (`common.split_context`): Denning, collapsing on a split depends on what the split can get
  NPC-wise, the death penalty on the split character and whether it can be killed. The collapse node gains split_dp
  (K.9), split_healers and split_self_defence (K.5), def_dps (K.1), def_npc_value (S.scoreboard) and split_npc_dps
  (C.builds); split-in-base decisions carry the same in their situation, so the usual play compares collapses in like
  situations.

## Session 4s (2026-11-07): the batch 9 rulings built, five rebuilds, calibration

- Built 16 of the 17 batch 9 proposals (all but 10) in one engine change; details in METHODS.md "Rulings after batch 9".
  Notable: the data picks the `spike_killable_diff` cap (10 to 25 points, or none; data/model/cap_choices.json); win
  chances go through a calibration by minute (data/model/calibration.json); forensics position uses the last 3, 5 or
  8 s, whichever best separates deaths from other fight moments (forensics.json "position_window"); the Lord damage
  node is fitted in two parts; values are against matched moments.
- Tested here on 12 matches end to end (every report section and TQ ran). Fixed on the way: a direction correction
  leaves no spread on its curve; the robust loss diverged until centred and scaled.
- Train batch: `timeout-minutes` 180 for every job; new input `rebuild_forensics` (run `forensics.py bench` first).
- Rebuild done (27 min whole run on GitHub; a first try failed on a report line, fixed). Readings at 133 matches:
  glass box log loss 0.375 against 0.463 for strength alone (not yet clear); cap test chose no cap on
  `spike_killable_diff` (none 0.3758, 25 points 0.3761, 10 points 0.3869); calibration's biggest correction is 6 to 12
  min, where teams given about 3.5% won 21%; position window chosen 3 s (AUC 0.632 against 0.624 for 5 s and 0.611 for
  8 s, so the windows differ little); Lord damage node now honestly adds (typical error 71 against 92); flag swing and
  split effect now narrowly beat their baselines, capture speed still doesn't; values against matched moments: a death
  -8.9, a knight -9.0, a capture +1.5.
- Denning on the rebuild: mid-game comebacks about one in five match what he sees (tactics W13); a knight is worth
  about a death (W12); the 3 s position window is acceptable.
- Found reading the rebuild's report, proposed to Denning (not built; each is an engine change, so bundle them before
  the next run): (a) calibration's pooled flat stretches erase small changes (TQ 1 read 22 s of flag lead as +0.0
  points): a per-band logistic recalibration (a shift and a slope per minute band) never goes flat; (b) morale x map
  geometry pairs are now the model's top terms (morale x pit-to-stand 0.717) and drive the biggest surprises (-45.5):
  test blocking them on held-out matches, the data to decide, like the cap test; (c) TQ 4's NPC-loss what-ifs read
  more defenders as more loss (27.5% -> 31.1% -> 34.3%) against the node's own defenders curve: mark a what-if that
  runs against the variable's main curve as coming from a pairing; (d) TQ 4 text says "after it entered the base" for
  a split that never entered.
- Denning approved (a) to (d), built (METHODS.md "After the batch 9 rebuild"), plus his split-depth variable for the
  collapse node (P.20); answers recorded on tactics K14 (energy isn't tracked, so deliberate deaths can't be told
  apart) and S32 (a quick collapse that fails to kill fails twice). Second rebuild started (add_batch no).
- Second rebuild done (all sections ran): pair test kept the morale x map pairs (allowed 0.3752, blocked 0.3937);
  cap test again no cap; split depth not clear yet (gain -0.0004 +/- 0.0038, each reading alone not clear); the
  collapse timing readings alone moved from supported to not clear between the two rebuilds (near the line; the
  group P.9 stays supported); TQ 4's backwards what-ifs now marked "from a pairing"; values: death -9.5, knight -9.1,
  boost +5.8, possibly deliberate healer death -8.0.
- Found, proposed to Denning: (e) TQ 1 still reads 22 s of flag lead as +0.0, because the win model's flag_lead curve is
  small (at most 2.6 points) and runs backwards at both ends (-129 to -67.5 s reads +0.4, +67.5 to +129 s reads -1.6):
  force its direction upward; (f) the shift-and-slope calibration misses some cells (12 to 18 min: predicted 93%, won
  92%, calibrated 77%; 6 to 12 min: 3.5%, won 21%, calibrated 12.7%): a pooled lookup joined by straight lines between
  the pooled blocks' middles would be as accurate as the first form and never flat.
- Denning approved (e) and (f), built (METHODS.md "After the batch 9 rebuild"). Third rebuild: calibration followed
  the data except at the ends (lines to 0 and 100 overrode the most common cells); carrying the end segments on
  helped (12 to 18 min) but not after 18:00 (0.4% predicted, 7.6% won, read 0.5%); the outer knots' values now hold
  beyond them. Fifth rebuild done: calibration follows the data across every band (where neighbouring cells run
  backwards they are pooled, e.g. after 18:00 0.4% won 7.6% and 3.4% won 1.0%, both read about 4%); glass box 0.374;
  values: death -9.2, knight -9.2, boost +5.4, capture +1.5; after a wipe taking the flag -4.5 and collapsing on a
  split -4.2 (both clear). Forced flag_lead is flat across deficits of about 30 to 129 s, so TQ 1 still prices 22 s
  saved at +0.0 (an honest reading; step 4 prices saved seconds through the chain).
- Next: the commentary transcripts (Bounty's six, then Nick's one; Denning attaches them), then more batches.

### From METHODS.md: rulings after batch 9
Sixteen of the seventeen proposals from the batch 9 review approved and built as one engine change (item 10, links
changing status only after two batches in a row, declined: links keep changing status batch by batch).
- **Win model** (`model.py`, `data/model_corrections.json`): `lord_damage_diff` has no curve of its own (`main_drop`;
  its pair with the clock stays); build-fixed values (Lord damage per second, spike build) never pair with morale
  (`no_interaction`); `down_diff_s` can only rise (`direction`); `spike_killable_diff` gets the cap the data picks
  (`cap_test`, options 10, 15, 20, 25 points or none: `model.cap_test`, run by `cache.py warm` before the held-out
  models, the choice and every option's held-out log loss in `data/model/cap_choices.json`, a hash input of the
  held-out models).
- **Calibration by minute** (`model.calibrate`, run by `cache.py warm` after the held-out models): every training match
  predicted by its group's held-out model every 15 s, grouped by minute band (0-6, 6-12, 12-18, 18+) and predicted
  chance, against how often those teams won; thin cells lean on the model's number (5 matches' worth) and each band is
  made to rise with the prediction. `WPModel.explain` reports the calibrated chance (the contributions stay as
  learned), so values, the usual play, why chains and the TQs all use it; `raw_chance` gives the model's own number.
  Pooled cells give flat stretches, where small changes read as none.
- **Usual play** (`decisions.py`, `usual.py`): the choice is what the team did in its first 5 s (`first_actions`,
  movement threshold scaled to the window); the 20 s actions stay as context.
- **Power plays** (`fights.windows`, `decisions.py`, `lnrows.py`): pushing, pressure and the power-play node's damage,
  enemy prots and healing, spikes and Blind are read up to the first kill (the whole window without a kill);
  `window_s` stays the whole window.
- **Values** (`values.py`): each event against matched moments without it (same 2-minute band and 10-point win chance
  band, no event of that kind in the window; the band alone when a cell has under 20 moments). Context (strength, build
  skill counts, flag lead, morale, the clock, the res timer) is never priced as a cause (`context_only`).
- **Snapshot** (`snapshot.py`): winners against losers compared at moments when a held-out model gave the team 35 to
  65%, with every moment beside it, labelled as including who was ahead.
- **Lord damage node** (`nodes.py` `TwoPart`): chance of any Lord damage in the window (classifier) and the amount when
  there is some (regressor on log(1 + damage)); typical error from the middle of the predicted spread against the
  median, spread explained from its average against the average. Number nodes now "add" only if no worse on typical
  error and better on the spread explained (flag answer too).
- **Kill-conversion node**: `attackers_blinded` is seconds the burst's physical attackers spent Blind, 3 s before to
  3 s after the burst.
- **Reworked learned nodes**: flag swing gets the flag model's readings (each team's ETA, carrying now, can capture
  before the boost); capture speed gets control on the runner in the first 10 s (K.11); split effect gets the
  defenders' pit NPC value and free defenders at entry (S.scoreboard -> R.5, a Claude hypothesis). Flag swing and
  capture speed use a robust loss (pseudo-Huber, delta = the rows' median absolute deviation, fitted on the result
  less its median: the library's default diverges); split effect uses fewer bins, larger leaves and more smoothing.
- **Forensics position** (`forensics.py`): judged on the last N s before the death (nearest healer, nearest enemy,
  allies and enemies in casting range, front share), N chosen by `forensics.py bench` from 3, 5 and 8 s as the window
  whose nearest enemy and enemies in range best separate deaths from fight moments without one (AUC; in
  `forensics.json` "position_window"); the window's medians stay as context. The shortest window partly measures the
  kill itself (attackers close in on a dying player); read the AUCs with that in mind. Rebuild with the Train batch
  input `rebuild_forensics`.
- **TQs** (`tq.py`): a what-if is marked unreliable when a change takes a variable outside the node's training range,
  or when a ladder (one more, two more defenders) stops moving the same way; unreliable readings are shown but kept
  out of the confidence and the fixes. TQ 4 tells a split's own NPC kill from a wipe's conversion and judges the
  split's answer only on the split's kills.
- **Train batch**: every job may run 3 hours.

### From METHODS.md: after the batch 9 rebuild
- **Calibration, third form** (after the second rebuild): per minute band, cells shrunk toward the model's number in
  thin cells and pooled where they run backwards, then joined by straight lines between the pooled blocks' middles
  ("knots"), blended by minute between band middles; beyond the outer knots, the outer knot's value (each is a
  pooled block's middle, so only predictions more extreme than that block's average read flat; lines to 0 and 100, and
  then carrying the end segments on, overrode the ends where most rows sit). As accurate as the first (pooled lookup) form, never flat, no jump at a band edge. (The second form, a shift and a slope per band, missed some ranges: 12 to 18 min, 93% predicted,
  92% won, calibrated 77%.)
- **flag_lead** forced to rise (Denning): the curve was small and ran backwards at both ends. Forced, its deficit end is
  flat from about -129 to -30 s (-3.3 points), so TQ 1 still reads 22 s saved at -78 s as +0.0: the win model credits
  flag position there through the stand, knights and morale, not the lead itself. Pricing saved seconds needs the
  chain through the flag-swing and run nodes (step 4).
- **Pair test** (`pair_test` corrections, tested together with the cap tests by `model.cap_test`): morale (difference
  and total) with the map's geometry, allowed against blocked on held-out matches; blocked only if that predicts
  better (`cap_choices.json` "pairs").
- **What-ifs from a pairing** (`tq.what_if`): a reading that runs against the changed variables' own curves is marked
  "[from a pairing" and kept out of the fixes and the confidence, like unreliable readings.
- **TQ 4**: a split that never entered the base has its first defender counted from the split's start, without the
  base benchmark.
- **Split depth** (Denning's hypothesis, map node P.20 -> R.1, collapse node, each reading also tested alone): the
  split's nearest member's distance to the defending pit at the first defender's arrival, and its median over the split.
- **K14, S32** (tactics): a monk's death before the res may be deliberate, but that turns on energy, which the replays
  don't record; a quick collapse that fails to kill fails twice (no kill, and the split stays in the base).

## Session 4r (2026-11-07): the Train batch split, batch 9, the 17 proposals

- Train batch split (`.github/workflows/train-batch.yml`, METHODS.md "Train batch on GitHub"): prepare -> six parts at
  once (main, learned, cands, nodes:deaths, nodes:lord_kill,npc_loss, nodes:kill_conversion,lord_damage,flag_answer) ->
  finish (values priced, TQs, snapshot, cache push, commit). `learning.py part <name>` / `learning.py finish`;
  `learning.py` alone still runs everything on one machine. Checked: a rebuild of batch 8 through the split gave the
  same report apart from processor noise.
- Run times: rebuild with no new matches 11 min whole run (prepare 3, longest part 3, finish 4). Batch 9 (20 new
  matches) 27 min: prepare 12 (fetching 20 replays 3.3 min at gvg.report's 4 s spacing; preparing the new matches'
  data 7 min), main part 12 (learned nodes 6.7 min building the new matches' event records, values 2.3), finish 2.5.
  After batch 9 the learned nodes got their own part (`learned`; not yet run on GitHub, first use next batch), which
  should take the main part to about 5 min. Further speed-up if wanted: spread prepare's per-match data across machines.
- Batch 9 report: glass box log loss 0.377 against 0.463 for strength alone (gain +0.086, range -0.035 to +0.196, ahead
  but not yet clear; the new matches were harder for strength alone, 0.412 -> 0.463). Morale now leads (0.691), with
  new morale x Lord-damage-rate interactions. Learned-node links supported: 17 of 50 (13 before). Newly supported:
  damage against the usual -> kill conversion; commitment (pushed) -> kill conversion; split size and free defenders
  -> split answer; defender snares and split speed -> collapse deaths; split-answer latency -> deaths. Flipped to not
  clear: split size and main numbers -> collapse deaths. Rejected by data: Blind on own players in the last 10 s ->
  kill conversion (Claude's link, tiny either way, -0.0007; it was supported at +0.0011 in batch 8, a near-line
  flip). Denning's held link (Blind on the enemy frontline -> fights) moved from rejected to not clear yet.
  Usual play: split in base, collapsing -4.3 against defending without a collapse (clear); after a wipe, taking the
  flag -4.6 against pushing the pit (clear, smaller than at 53 matches); boost clock, not running and falling back
  -4.0 (clear). Values: a death -5.0, a death while the team is boosted -19.8, a knight -4.8, the Bodyguard -3.8, a
  capture +1.7.
- After batch 9, from Denning (engine changed, not yet rebuilt):
  - Blind is measured as time spent Blind, not the number of Blinds (eventlayer.py keeps each Blind's end and whether
    the target is a physical attacker; lnrows.py `_blind_secs`). Every Blind now counts: the replays leave the caster
    blank on 56% of Blinds (799 on players in 133 matches, 353 with a caster), and the old code dropped those.
    Features: `blind_secs_on_own_10s` (K.11 -> K.4, own attackers only), `blind_front_secs_diff` and
    `blind_defensive_secs_diff` (P.19 -> R.2). K.11 -> K.4 reset from rejected to hypothesis.
  - No boosted-death variable. The boosted / not boosted death split is gone from values.py: it measured position
    (later in the match, already winning), not the death (tactics K18 revised with the matched comparison).
  - The event-layer, learned-node and value data for all 133 matches rebuild on the next Train batch run. Expect the
    `learned` part to be much slower that one time (perhaps 30 to 40 min). Make the forensics position fix first if
    Denning approves it, so there is only one rebuild.
- **Proposed after batch 9, with Denning's rulings** (numbers from 133 matches). All approved except 10; built in
  session 4s as one engine change (METHODS.md "Rulings after batch 9"), then a full rebuild of the 133 matches:
  1. **Approved.** Win model: drop the `lord_damage_diff` main term, keep only its pairing with the clock (curve is a sign marker:
     +-7 to 9 points once any Lord damage exists; the most negative band reads +31.6, backwards; teams ahead on Lord
     damage won 88%, with alive +0.94 and morale +78: it marks who got into the pit, not the tiebreak).
  2. **Approved.** Win model: cap or block pairings of build-fixed values (Lord damage per second, spike build) with morale. The batch
     7 cap covers the main terms only; morale x Lord damage per second came back 3rd and 4th (0.42 each).
  3. **Approved (after an explanation).** Win model: test caps on `spike_killable_diff` (step of 35 points at one player; at the same morale the real gap is
     about 13: 64% / 50% / 37% won at morale -20..20).
  4. **Approved: force the direction (more enemy time down can only help); don't drop it.** Win model: `down_diff_s` direction forced (more enemy time down can only help) or dropped (backwards for 7 to 38 s;
     mirrors alive_diff).
  5. **Approved.** Win model: calibration by minute from held-out predictions (a readable lookup). At 6 to 12 min teams given 1% won
     4.7% and 99% won 94.9%; from 12 min 0.9% won 6.4%. Every win-point value and choice effect uses these numbers.
  6. **Approved.** Usual play: a choice is what the team did in its first seconds, not over the next 20 s (advancing over 20 s is
     partly the fight's result: held, advanced +5.5 and held, fell back -4.1, both clear).
  7. **Approved.** Power-play node: damage, pushing and control measured only up to the first kill (as the fight node does).
  8. **Approved.** Context-only variables (strength, build skill counts, flag lead, morale, minute) never priced as causes or offered as
     fixes (values.py prices strength_gap and the enemy's strip-skill count as causes now).
  9. **Approved.** Snapshot: winners-against-losers comparisons replaced by comparisons at the same win chance, or labelled.
  10. **Declined: links keep changing status batch by batch.** Learned links change status only after two batches in a row (stops near-line flips).
  11. **Approved (after an explanation).** Lord damage node: verdict rule fixed (typical error 125 against 92 for the median, still labelled "adds") and a
      form suited to its skew.
  12. **Approved.** Rework the three learned nodes still no better than the baseline (flag swing, capture speed, split effect).
  13. **Approved.** Kill-conversion node: attackers' Blind in seconds, like the new Blind measure.
  14. **Approved (after an explanation).** Forensics position judged on the last 5 s (TQ 1 fault).
  15. **Approved.** Values against matched moments without the event (same minute, same win chance).
  16. **Approved.** TQ what-ifs that aren't monotonic marked unreliable (TQ 4).
  17. **Approved.** TQ 4 text separates a wipe's NPC loss from a split's.
- Other batch 9 questions, Denning's answers:
  - BcS v Crew 15:11 (all five living BcS players went backside to convert with their pit empty and 3 dead): Denning
    doesn't know; let the data decide. Step 3 (discovery) and step 4 (chains priced from the node models) should
    measure going backside to convert against the alternatives in that state.
  - Crippled runners captured more (+16 points, even at the same point of the run): leave for now.
- Faults found in batch 9's TQs (not fixed yet):
  1. forensics.position uses the median over the whole window before a death, so a ranged spike that closes in for the
     last seconds reads "not in position" (TQ 1: Apes Necromancer at 1:54 in d9d75e55 shown 1,648 from the nearest
     enemy; the replay has Fun's Water and Air Eles at 701 and 739 for the last 4 s). Proposed fix: judge position on
     the last 5 s (as the healer distance already is), keep the window median as context; then rebuild
     `data/benchmarks/forensics.json`. Engine change (cache rebuilds): ask Denning first.
  2. TQ 1's chain stops at "already behind on flags at 4:15" although the swing began at 1:45 (chain.py's hand rules;
     step 4 replaces them).
  3. TQ 4's NPC-loss what-ifs aren't monotonic (two more defenders 74.0% to lose, one more 72.3%): the node read
     outside its data; show such readings as unreliable or cap them.
  4. TQ 4 says the split was answered on time while the first knight fell at 15:11 with 0 defenders (it was the wipe's
     conversion, not the split's); the text should separate the two losses.

## Sessions 4m to 4q (2026-11-06/07): ENGINE 17, forensics, the cache, batches 6 to 8, the event layer and learned nodes

### Decisions made (session 4q)
Denning: the right strip target and the right hexes to remove are valued from data, not a list; steps 2a and 2b
first, then the transcripts (in a new chat). Data can't reject a link that came from Denning without his ruling
(held as `pending_rejection`; if he approves, `override_approved: true` and the link then follows the data both ways,
back to supported if more data says so). Rulings so far: Blind on the enemy frontline -> fight outcome: keep, wait for
more matches; defenders pushing the runner: Claude's measurement error (captures only), fixed with the run defence
node, not clear yet. Collapse = defenders collapsing on a split; collapse timing read five ways (his list approved:
arrival spread, numbers at contact, time from the split's first NPC hit, res timer, escape skills off recharge), the
data to pick. A plain-English page of the model, rebuilt each batch: knowledge/learned-model.md.

### Decisions made (session 4p)
Confirmed by Denning: Lord curves capped at 5 points; carrier ETA discounted by measured capture chance; healing-monk
curves dropped; a power play is any numbers advantage at main (an 8v7 while the enemy runs counts); chains go back to
the last reset or 3 minutes, follow the biggest few causes, and show fixes only where they mattered most; defensive
Mesmer play = interrupting offensive skills and casting on the enemy midline and frontline (offensive = interrupting
the enemy monks); frontline defensive peel = hitting or snaring enemies on its own backline; links found by discovery
are held for his approval; discovery split across several machines.

### Recent changes (as recorded in the handoff)
- Session 4q: step 2a (eventlayer.py: strips against every enchantment in range, hex removals against every hex in
  range, damage against the role's usual; values from data with differences in differences) and step 2b
  (learnednodes.py and lnrows.py: nine learned nodes, each link's held-out strength written into causal_map.json and
  link_log.json; new map nodes P.17 to P.19; the map page shows the measurements). Fixed in the session: fights.py
  stores fights from the losing side (the fight node reads alternate sides); capture speed leaked its answer (seconds
  to the first push defaulted to the run's length; now read 10 s into the run). The learning report rebuilds
  measures.md and eventlayer_values.json; the workflow commits data/benchmarks.
- Session 4p (2026-11-07): batches 7 (30 matches) and 8 (22) from October and November; Train batch `months` input.
  Fixed: phantom flag swings (lone carrier read as a sure capture; carrier ETA now discounted by measured capture
  chance), flag spawns and stands per map (Imperial, Nomad's and Druid's had double-length flag runs), TQ 3 uptime, dead
  defenders listed as present at NPC kills, TQ 1 citing the wrong capture. Added: map geometry and per-map splits in the
  usual play, the causal chain (chain.py) in TQs 1, 2 and 4, the defensive-play measure, step 1 of the learned causal map
  (eventlayer.py, measures.md), TQ 3 for every power-play size. Corrections: Lord curves capped, healing-monk curves
  dropped. Model ahead of strength alone for the first time (0.367 against 0.412).
- Session 4o: the TQ section of the learning report (`tq.py`; replaces the five whys); speed-ups, each checked to give
  identical results: candidate tests pool every fold and reuse the honest test as the baseline (`model.test_candidates`),
  node models pool all their fits (`nodes.fit_nodes`), fight-state fits run side by side and only where a match is
  missing (`fightstate.build`), fight-state predictions are kept on the `cache` branch, the usual-play records are built
  once per report. Fixed `nodes._aoe_skills` (counts leaked between matches; lord_damage and lord_kill changed slightly).
  Found: the model library's fits differ in the last digits between processor types (log loss 0.554 against 0.550 on
  identical tables); `timings.json` now records the processor.
- Session 4n (end): Train batch workflow (.github/workflows/train-batch.yml, pinned libraries), fits side by side
  (parallel.py), held-out models from 10 groups of matches (cache.FOLDS), deaths models fitted only when needed,
  learning report section timers; Denning's TQs replace the five random whys (to build into learning.py next).
- Session 4n: Denning asked for the why of smaller events and every question answered with data. Built `forensics.py`
  (death questions with benchmarks by role), `events.py` (flag swings, power plays without a kill, survived spikes, pit
  NPC losses, splits; spike landing benchmarks), wired into `why.py` and the learning report (five events across kinds).
  Built `cache.py` (held-out models fitted once per batch and shared; prepared data saved by engine code, kept on the
  `cache` branch; parallel warm-up; analyze.py reuses saved analyses) and `status.py` (per-match tracking). Timing before:
  a why chain 82 s, the learning report over 11 minutes (stopped). Batches paused for the transcripts.
- Session 4m (continued): gvg.report players and Elo synced and merged; Lord regeneration per Denning; refit of batches
  0 and 1; batches 2 to 5; fight-state split by thirds; Lord-damage correction; `snapshot.py`; `why.py` and the first
  why chains with the fixes they showed are needed (see "Next session: fixes to do"); hand-off loop fixed.

### From METHODS.md: changes 2026-11-07 (session 4p, after batch 7)
- Flag swings count only real deficits (`events._real_low`): the lead stays below -15 s for 15 s or more, or the enemy
  takes the stand within 30 s. The scoreboard counts any carrier as a capture in its carry time, so a lone carrier next
  to eight enemies read as a sure capture ([Team v Men] 3:30). Measured: runs with 3 to 5 own alive against an enemy
  holding the stand with 6+ captured 2 of 14.
- How it got there (`tq.lead_up`): monk-death, NPC-loss and flag answers trace back up to 120 s to when the team's main
  was first outnumbered by 3+, list who was away and doing what (dead, carrying, escorting, elsewhere), and price the
  team's flag runs in that window against every stored run made while the enemy held the stand (`tq.run_bench`: capture
  rate, own deaths in 40 s, held-out win change, by main numbers and escort size), plus the decisions in the window.
  First reading (91 matches): main outnumbered by 3+, escort 2+: captured 0 of 6; escort 0 to 1: 10 of 21.
- NPC losses with dead defenders explain each defender's death (forensics key causes).
- Power-play "why, in short": damage uptime over the whole power play in contact with an enemy group (was the phase at
  its start, often the walk in); each measure is named a cause only if it sits on the non-killing side of the midpoint
  between the killing and non-killing medians (direction from the data).
- `defenders_present` at an NPC kill (episodes.py) = defenders alive in their own base or pit at the kill (was anyone
  who had defended before it, dead or not).
- Each TQ prefers a match not used by an earlier TQ in the same report.
- Flag ETA of a carrier behind on players alive (scoreboard.py `eta`, `carry_chance`; data/benchmarks/carry_capture.json
  from `benchmarks.py carry`, Denning approved 2026-11-07): carry time plus (1 - chance / chance at even numbers) times a
  fresh run from the spawn. Measured on 91 matches, capture chance by alive difference: +2 or more 64% (107 carries),
  -1 to +1 49% (1381), -3 to -2 35% (88), -4 or less 25% (20). Even or better keeps the plain carry time. Rebuild the
  benchmark after new replays (`benchmarks.py carry`).
- Flag spawns and stands per map (state.py `_flag_spawns`, replaylib.py; data/benchmarks/flag_spawns.json from
  `benchmarks.py spawns`, 2026-11-07): each map's two spawns are the densest clusters of flag pickups pooled over every
  replay of the map, and a match uses the one nearest each team's base. The old rule (pickups 6,000+ from the stand)
  missed short flag runs: Imperial, Nomad's and Druid's Isles (spawns about 4,200 to 4,900 from the stand) fell back to
  the bases, doubling their flag run, every flag ETA and lead on them, and map_flag_run; other single matches caught a
  choke where dropped flags were picked up. Four replays with no located stand (0, 0) now use the map's median stand.
  Rebuild the table after new replays (`benchmarks.py spawns`), before `benchmarks.py carry`.
- The causal chain (`chain.py`, Denning 2026-11-07; replaces `tq.lead_up`): TQs 1, 2 and 4 trace how the game state
  came about, as a chain of states each caused by the one before (pit lost <- defenders dead or away <- the deaths and
  their measured causes <- the fight's numbers <- flag duty <- the flag deficit <- what turned it; plus an enemy split in
  the base and an isolated player). Back to the last reset (both teams 8 alive, flag lead within 10 s) or 3 minutes;
  the 2 biggest causes followed at each link (by held-out win change); ongoing states that began before the reset (a
  split, a player away, flag duty) stay in. Fixes: only the 2 that would have mattered most, priced in win points from
  measurement (usual play, deaths node read again, run benchmark).
- Defensive play by a disrupting player (`forensics.disruption`; Denning: for a Mesmer, defensive = interrupting
  offensive skills and casting on the enemy midline and frontline; offensive = interrupting the enemy monks): share of
  its interrupts and enemy-targeted casts on the midline or frontline, against every stored own-healer death
  (`chain.mes_benchmark`; first reading: median 86%, 493 cases).
- The event layer (`eventlayer.py`, step 1 of the learned causal map, 2026-11-07): strips (useful = a prot off a target
  under attack, or an enchantment off a midline/frontline player) and wasted removal casts, Blinds on enemies (frontline,
  defensive), hexes (time on, removed), frontline peel (damage on attackers of own backline / on enemy healers), wrong
  casts for every role (interrupted after casting into a ready interrupt, while Dazed, attacks while Blind), spike
  timing, run timing (enemy boost clock, enemy power play), splits (answer latency, effect, enemies drawn, cost at
  main), power plays of every size with why the enemy was short, and enemy captures from the defending side. Cached per
  match; `eventlayer.py report [--all]` writes data/model/reports/measures.md. Power plays: every size counts (Denning:
  an 8v7 while the enemy runs is a power play); TQ 3 picks the one that cost the most win chance and benchmarks it
  against power plays of the same size.
- Step 2a of the learned causal map (`eventlayer.py`, Denning 2026-11-07: what counts as right comes from data): every
  strip is judged against every enchantment on an enemy in the stripper's cast range at that moment; every hex-removal
  cast against every hex on an ally in the remover's range (and how long the removed hex had been on); every player's
  fight damage against its role's usual (median damage per second on enemy players per player per fight; class median
  under 20 cases). Values (`eventlayer.py values` -> data/benchmarks/eventlayer_values.json, rebuilt each batch): an
  enchantment = its recorded output (gvg.report damage + healing + prevented) per second up, plus the drop in the
  bearer's output in the 10 s after a strip (attunements record no output of their own); a hex = its recorded damage per
  second on, plus the drop in the hexed player's output while it was on. Both drops are differences in differences
  (the same change for allies of the same class over the same seconds is subtracted, so the fight's own rise is taken
  out); 5+ cases needed; negative values read as no measurable cost. Limits: the values include every trained match
  (not time ordered); output means damage and healing only (energy, speed and armor show only through them).
- Step 2b of the learned causal map (`learnednodes.py`): nine node models built from the event layer, each using only
  the causal-map links into it, glass box (main effects only), held out by match (6 folds): run outcome (R.3; control
  and damage on the runner read at 5, 15 and 30 s into every run), flag swing (R.3; flag lead change over the next
  60 s), run defence (R.3; every enemy run from the defending side at 5, 15 and 30 s in: free defenders, pushers,
  control and damage on the runner so far; added after capture speed, which sees captures only, could not show what
  pushing stops), capture speed (R.3; seconds of an enemy capture, the defence read 10 s into the run: pushers, control and
  damage on the runner so far; counts over the whole run grow with its length, and "seconds to the first push"
  defaulting to the run's length leaked the answer in the first build), power play (K.4; any size kills), fight outcome (R.2; play
  before the fight's first death; fights.py stores fights from the losing side, so the side read alternates), split
  chance (A.allocation; a split starts in the next 30 s), split answer (P.11; seconds to the first defender, 60 =
  never), split effect (R.5; a pit NPC killed), collapse (R.1; a split member dies; collapse timing read five ways,
  each also tested alone, since Denning left the right reading to the data: arrival spread, numbers at contact, time
  from the split's first NPC hit to the first defender, res timer at arrival, and split members' speed skills off
  recharge at arrival under K.13). A link's strength = the held-out
  loss without the link's features minus with them (same folds); supported above twice its spread across folds,
  rejected when dropping it helps by more than that, else not clear yet (link tests fit 2 bags per variant, the final
  readable model 4). Written into causal_map.json (`measured`, per node). A link's status follows the data only if it
  was a hypothesis or the data set it (`status_by: data`): supported if any node supports it, rejected if every node
  that measured it rejects it, else back to hypothesis; Denning's and formula statuses never change, and a link from Denning is never rejected without his ruling (held with `pending_rejection`; `override_approved: true` lets the data reject it and then follow the data both ways). Appended to data/model/link_log.json each run; links a node needed and
  the map lacked were added as hypotheses (logged, with source). Rows are built in `lnrows.py` (cache kind "lrows",
  keyed by that file and the values' hash), so a change to the fitting never rebuilds them. Each batch also writes
  knowledge/learned-model.md ("What the model has learned" on the site): every learned node and cause in words. New map nodes: P.17 wrong casts, P.18 enchantment
  strips, P.19 Blind on enemies; P.5 now covers hex removal. `whatif(node, row, changes)` reads a node again with
  features changed (for step 4). The power-play node keeps the window's length as exposure (a longer power play has
  more time to kill).
- Correction (Denning, batch 7): lord_dps_own and lord_dps_enemy capped at 5 points (data/model_corrections.json).
- Usual play includes the map (usual.py `MAP_COLS`): geometry in the similarity and, with the build axes, the adjustment;
  choice effects split by map name once a map has 10+ cases of the choice and of the usual one.

### From METHODS.md: forensics, event explanations, the cache and match status (2026-11-06)
- **The standard for an answer** (Denning): every "why" question is answered with a measurement, placed against the
  same role or situation in every stored match, never with a guess. The four examples that set the standard are below
  ("Answer exemplars"); new event kinds are built to answer questions of that kind and depth.
- **Forensics** (`forensics.py`; benchmarks `data/benchmarks/forensics.json`, rebuilt with `forensics.py bench`): the
  questions behind a death, over the 20 s before it: position (nearest allied healer, allies and enemies in casting
  range, nearest enemy, front of its team), prots (every prot and heal cast on it with timing against the burst: pre-prot,
  reaction, late; landed, interrupted, cancelled; what each prot can act on from the skill data: blocks act on attacks
  only, damage reduction and heal-on-hit on all damage, knockdown immunity on knockdowns; allied prots ready and in range
  but unused, with what those healers were casting instead; each knockdown with whether immunity was up and who had it
  ready), healers under interrupt pressure (interrupts, knockdowns, Daze, hexes on the team's healers), damage off
  shield sets (damage taken while holding a set with no shield and not casting; a shield's 16 armor stops about 24% of
  armor-respecting damage, `knowledge/armor.md`), both teams' damage output (per second, concentration, armor-ignoring
  share, spikes), peel (snares, Blind, Weakness, interrupts, knockdowns or hexes the victim's team put on its attackers,
  and the longest each attacker was left free; damage on the attacker is reported but is not peel), casting (each cast:
  finished, interrupted, "hit while Dazed", cancelled; enemy interrupts off recharge and in range, bow range from the
  bow type; Daze), conditions (who, from how far, the attacker's pressure, the victim's set, removal and removal on its
  own bar). Verdicts come from the benchmark's 20th and 80th percentiles for the role (`BENCH_CUT`), provisional until
  rulings calibrate them. Hits recorded without a skill are named from the attacker's cast finished within 1.5 s.
- **Event kinds** (`events.py`): `flag` (a team going from up to down on flags: captures against the fastest possible,
  every run with the control put on the runner, the stand fight's output on both sides, the forensics of the first
  deaths, the cascade), `power` (a power play without a kill: the fight's shape every 5 s, the enemy group's distance to
  its others, own damage and uptime against the benchmark, the enemy's healing, prots and knockdown immunity, pressure
  on its healers, snares put on retreating players), `spike` (a spike the target survived: every hit with its skill and
  time, landing spread and share inside 1 s against spikes that killed and spikes survived, `data/benchmarks/spikes.json`
  from `events.py bench`, pre-prots up, everything cast on the target, control on the spikers, the target's set and
  health line), `npc` (pit NPCs lost: the split, the defenders and their latency, where the rest of the team was), and
  `split` (a split and its answer). `events.py find <kind>` lists the biggest events of a kind. Why chains (`why.py`)
  now explain what dropped the health with the forensics, and "why, in short" names the findings that stand out. The
  learning report answers the TQs (below) with these; why.py and `events.py <kind>` stay available for any other event.
- **Cache** (`cache.py`): every "without this match" model (win model, node models) is fitted once per training set
  and engine code, saved, and shared by the learning report, values, usual play and why chains (before: each layer
  refitted its own, so a report refitted the same 53 models several times). Each match's prepared data (analysis,
  match tables, node rows, value events) is saved keyed by the engine code it was built from (found automatically from
  the imports) and the data files it reads, so a stale entry can't be read; tables are also keyed by the fight-state
  predictions they read. `cache.py warm` builds everything for the current batches in parallel; `cache.py sync
  pull|push` keeps prepared data on the `cache` branch between sessions. Held-out models stay in the session.
- **Speed, measured 2026-11-06 (61 matches, 2 cores):** a win-model fit 12 s, a deaths-model fit 42 s, one win-model
  validation 70 s. A batch used to cost: rebuild prepared data after an engine change (about 4.5 min), one held-out win
  model and one deaths model per match (122 fits, 27 min), then the learning report (16 min, of which about 7 min was
  the candidate-variable tests, one full validation each). Changes: held-out models now come from 10 fixed groups of
  matches (`cache.FOLDS`; each match is still explained by a model that never saw it; leave-one-out 78.2% accuracy and
  log loss 0.601 against 10 groups 77.6% and 0.546 on the same matches, so accuracy holds), deaths models are fitted
  only when a why chain needs them, and candidate tests run side by side. Cache rebuild after an engine change: 32 min
  down to 5 min. Set `FOLDS = 0` to go back to leave-one-out.
- **Side by side** (`parallel.py`): each node's held-out folds and final fit, and the win model's honest-test folds,
  run on every core in fresh processes (identical results, checked on all six nodes). On 2 cores: node step 6.1 to 4.9
  min, the win model's honest test 70 to 38 s.
- **Train batch on GitHub** (`.github/workflows/train-batch.yml`, 4 cores, pinned library versions in
  `train-requirements.txt`): optionally picks and fetches random matches, adds the batch, analyses, builds the
  held-out models, writes the learning report, saves the cache and commits the results to main. Start it from the
  Actions tab or with `gh api -X POST repos/itsha12/gvginfo/actions/workflows/train-batch.yml/dispatches -f ref=main -f
  'inputs[pick]=6' -f 'inputs[add_batch]=yes' -f 'inputs[note]=...'`; then pull main and read
  `data/model/reports/latest.md`. Runs on GitHub, so it doesn't use the chat's time or usage.
  Split across machines (session 4r): job "prepare" (pick, fetch, add the batch, analyse, held-out win models,
  fight-state predictions) hands a git patch and its cache files to six "part" jobs that run side by side
  (`learning.py part main` = honest test, curves, discovery screen, surprises, rulings, usual play, values measured;
  `part learned` = event layer and learned nodes (the causal map); `part cands` = candidate variables; `part nodes:<list>` = the node models over three machines),
  then "finish" joins them and runs what reads the node models' files (values priced, the TQs, the snapshot) with
  `learning.py finish`, saves the cache and commits. `learning.py` with no argument still runs the whole report on one
  machine, same text. timings.json keeps each part's wall time under "split". A section added to the report must be put
  in one part (PART_SECTIONS, or finish if it reads files another part writes) and in ORDER.
- **Match status** (`status.py`, `data/model/match_status.json`): per match, its batch, engine version, review entry,
  commentary sources and their state (pending, checked, done), Denning's rulings, the events whose why was walked
  through, and notes. `status.py sync` rebuilds the derived fields; `status.py mark` records the rest.

### From METHODS.md: training batches 2 to 5 and why chains (2026-11-06)
- Batches of 6 random replays (Denning); 53 matches after batch 5. Learning reports gained: a data-integrity section,
  the placebo (pre-trend) check, choice effects split by fight-state thirds (`usual.FIGHT_SPLIT`, thirds from the data),
  close-game and resampled accuracy, leverage and behaviour clusters, a detailed snapshot (`snapshot.py`) and why
  chains (`why.py`).
- Correction logged by Denning: `lord_damage_diff & minute` (Lord damage only decides at 28:00). Tested each batch.
- Why chains (`why.py <id> <m:ss>` or `why.py top N`): result and worth (win model without the match, with the
  variables that moved it), mechanics per death (deaths node without the match, the contributions that raised risk most,
  a few seconds before), setup (the phase before: groups, jobs, numbers, capacities where the deaths came), the decision
  before (with the usual play's value), context. First test (batch 5) showed the mechanics step stops at "health was
  low" (a symptom), fight consequences overlap the next fight, and the decision step is too coarse; the fixes are listed
  in docs/HANDOFF.md ("Next session: fixes to do").
- Fixed: `episodes.flag_cycles` could loop forever on two carriers passing the flag back and forth in one recorded
  second (BcS v yM b88983e3).

### From METHODS.md: data integrity, the Lord, strength and the review of 2026-11-06 (ENGINE 17)
A review of the engine against its goal found three measurement problems and several missing steps; all were built
before any refit (Denning).

**Data integrity** (`integrity.py`; `python3 integrity.py` lists every match, `data/model/integrity.json`):
- Length: the match ends at the first Lord death, else at the later of the recorded length and the last event.
  RACK v hdm (1f65fd3b) was stored as 2:30 but runs to 17:18; the engine had cut it there and learned a "stomp".
- Pit roster: NPCs only appear in a replay once something touches them, so an untouched pit looked empty. Winners
  "lost" their Bodyguard in 19 of 30 matches (losers 1) and showed fewer than 2 knights in 13 (losers 2): the
  backwards knights and Bodyguard curves of batches 0 and 1 measured whose pit was attacked, not tactics. Every pit
  now starts with the standard roster (Denning: 2 knights, 2 archers, 1 Bodyguard, 1 Guild Lord; a third archer on Isle
  of Solitude, map 542); NPCs never seen are added as alive all match (`state.MapGeo._fill_roster`). Archers beyond the
  roster near a pit count as outside archers.
- Lord damage: a Lord that died with no recorded damage means the attackers' Lord damage wasn't observed (OG v cope
  29b7eca0, Men v RACK 45cf6756); that team's Lord damage and the Lord nodes are left blank, not zero.
- Exclusion: matches with problems that can't be repaired leave training (`integrity.usable`, used by the win model and
  the node models); none so far. The learning report opens with a data-integrity section.

**The Lord** (`lord.py`): 28 of the first 30 matches ended with a Lord kill, only 2 at 28:00. Health is rebuilt second by
second from damage and healing on the Lord, max health +1% per boost, and regeneration as Denning gave it: 10 per
second always, plus an out-of-combat part once he hasn't been hit for a few seconds, +2 rising to +10 per second. The
delay and the rise are measured (`benchmarks.py regen`, `data/benchmarks/lord_regen.json`: the pair that best puts
the rebuilt health at 0 when Lords die, with no surviving Lord reaching 0), and so is whether the Amulet of
Protection's cap still has to be applied to gvg.report's recorded damage: applying it made the rebuilt health at death
much worse (median 629 against 332), so the recorded damage is taken as already capped. First reading: delay about
10 s, +2 every 3 s (many nearby pairs fit equally; the median error at death, 332 health, says some Lord damage is
not recorded). Scoreboard: `lord_health`, `lord_exposed` (Bodyguard and both knights dead), `lord_damage_taken_60s`.
Node `lord_kill` (nodes.py): while enemies are in a pit, the Lord dies within 30 s. Win-model variables
`lord_health_diff`, `lord_exposed_diff`.

**Strength** (`strength.py`, `lineup.py`, `context.py`): three measures, each time ordered (only results before the
match), blended by how well they predict later results (`strength.json` "blend": logistic fits of every combination on
the earlier two thirds of the matches after the first 300, tested on the latest third; replays left out):
- ladder: the in-game ladder rating gvg.report recorded with each match;
- elo: gvg.report's own guild Elo (Denning: far better than the ladder), rebuilt in time order from the stored results
  with its published rules (tournament-elo.v2: start 1500, K 32, 21 days idle then -50 a week to 1500; tournaments
  only). Checked against gvg.report's current table (`data/gvgreport/elo.json`): mean difference 23.5 points over 68
  guilds. Today's table itself is never used for training (it includes later results);
- fitted: the Bradley-Terry guild rating;
- lineup (Denning): the eight players who played, characters grouped into people by `data/aliases.json` (Denning's
  assignments plus gvg.report's player directory, merged by `tools/gvgreport/merge_players.py`). Two measures
  tried, an opponent-adjusted rating and a shrunk win rate, each with MAT results counting 1 to 8 times as much; step
  size, MAT weight and scale chosen by log loss on later matches (`lineup.json` keeps the grid). First reading: the
  shrunk win rate predicts best (log loss 0.418 against 0.433 for the rating); extra MAT weight barely helps (x1.5 best,
  x1 equal) and more than x2 hurts, even when tested on MAT matches alone.
- Blend reading with gvg.report's player groupings and the rebuilt Elo: fitted + lineup predicts the latest third
  best (log loss 0.3115, 89%), lineup alone 0.313, Elo alone 0.399 (better than the ladder, 0.437, worse than the
  fitted rating, 0.346); adding the Elo to fitted + lineup changes nothing (0.3115), so its weight is 0 for now and it
  is retested at every run. With gvg.report's groupings the lineup measure improved (0.418 to 0.403 on all later
  matches) and MAT x2 is best, though x1 to x3 are within 0.001. The model's `strength_gap` is this blend.
- Context priors (`context.py`): build-archetype matchups, archetype by map and archetype by flux, measured on every
  stored result with strength as a fixed offset (antisymmetric features, ridge penalty chosen on later matches). First
  reading: no penalty beats strength alone on the latest third (0.3806 at best against 0.3802), so the prior is off
  (0 points) and retested whenever results are added.

**Fight state** (`fightstate.py`): expected deaths per team in the next 10 s, the sum of every live player's death
risk from the deaths node, always from a model fitted without the match (6 groups). Win-model variable `fight_state`
(enemy minus own) and a situation control in every usual-play comparison (Denning `D4`). Built by `learning.py` before
the tables.

**Other new variables**: hexes on a player and on its team's live healers (deaths and kill_conversion nodes; replay
hex intervals); map shape (`map_flag_run` = Y, `map_pit_to_stand`, `map_bases_apart`) and flux flags in the win model,
staged with the build variables (fixed for a match).

**Checks on the comparisons**:
- Pre-trend (placebo) test in `usual.py`: each choice's comparison is repeated on the win-chance change in the 30 s
  BEFORE the decision; a clear difference there means teams making that choice were already sliding or rising, so its
  effect is partly who chooses it ("ALREADY DIFFERENT BEFORE" in the report).
- The honest test reports matches lasting 15 minutes or more and matches even on strength (gap under 200) apart, and
  the gain over strength alone with a 90% range from resampling whole matches.

**Discovery built** (`discovery.py`, learning report section 7): leverage (how much of the spread in win-chance change
the choice explains beyond the situation, per decision kind) and behaviour clusters (each decision's response, the share
of players by line in each action, grouped by k-means with the clearest k; groups no named choice covers are marked
UNNAMED for Denning to name or reject).

**First effect of the fixes on the node models** (checked, not saved): with the full roster, `npc_loss` still ranks
moments better than attackers and defenders alone (AUC 0.786 against 0.755) but no longer beats them on log loss;
`lord_damage` still adds (36% of the spread explained); `lord_kill` is no better than attackers and defenders yet
(AUC 0.96 for both: who is in the pit nearly decides it).

### From METHODS.md: commentary and comms, the first OG comms matches
- Transcripts are never stored (public repo). Each is matched to its match (players' names in the transcript against the
  rosters), lined up by anchors (kills, captures, boosts, NPC losses: `timeline.py <id> --people` lists them with each
  character's person), and turned into paraphrased claims in `data/commentary/<source>.json`: approximate time, kind
  (plan, read, call, reason, prediction, diagnosis, technique), speaker's role, tactics ids, the variable it suggests,
  and the engine's check (agrees, disagrees, partly, can't measure) with evidence.
- Denning: the variables the comms point to are the most important thing they give. `comms_vars.py` measures each one in
  every stored replay against the outcome the speaker said it drives, within strata (local numbers, number of spikers),
  with 90% intervals from resampling whole matches (`data/benchmarks/comms_variables.json`). Supported variables go into
  the model they belong to (win model candidates in `features.CANDIDATES`, node variables) and onto tactics as
  **OG comms:** lines with the data; contradicted or unclear ones stay recorded there so they aren't re-proposed without
  new evidence, and become open questions.
- First six OG matches (batch 6): supported: a group with no healer loses players twice as often (`P12`), merging 7+ for
  a pit push kills 2.5 times as often (`P13`), hexed spikers halve spike kills (`X9`), players with 15%+ death penalty
  die about 4 times as often in fights (`K17`, partly selection), turtling teams usually lose (`L11`, win-model candidate
  `turtle_diff`). Not supported or unclear: "solo monk" alone (`Q16`), Shell Shock and enchantment strips on the spike
  target, tight groups dying more (deaths are the wrong outcome: area damage taken is the right one, to build).
  Can't measure: gate control, terrain and line of sight, energy, call timing.
- Made into model variables (Denning, after the first six): deaths node `solo_healer` (a healer with no other own healer
  in casting range: Denning's reading of "solo monk"; measured on the monk's own death, 3.4% against 1.1% per 10 s),
  `group_no_healer`, `own_morale` (the player's own death penalty or boost), `allies_in_area` (allies within 322) and
  `healers_in_range` now excludes the player; NPC nodes `attackers_share` (share of the attacking team in the pit:
  merging); win-model candidates `footmen_diff`, `no_healer_groups_diff`, `solo_healers_diff` (and `turtle_diff`);
  values.py prices a footman lost and splits deaths by whether the team was boosted ("we can die for NPCs"); footmen
  are read from the replay's agents (`features.footmen`). Measured in comms_vars.py: area damage against spacing
  (unclear), spikes by weapon set (unclear), interrupts on the spikers before a spike (supported: 23% against 40% kills).
- Power play fix: a numbers advantage held in the own base or pit is a defence, not a power play (`fights.windows`
  records `where` and `at_home`; `decisions.power_plays` skips those). Found when batch 6's "power play without a kill"
  was One holding 8v3 in its own pit while turtling.
- Last three OG matches: OG v hdm (OG's spikes killed 0 of 15: hdm's healing and interrupts, `X10`), OG v Dz (footmen,
  out of heal range), OG v hold (a base race won by 0.3 s after OG healed its own Lord for 1,390, `L12`). Engine issue
  found there: the rebuilt Lord health had hold ahead, the reverse of the result (lord.py to check).

## Up to batch 5 (early November 2026): the first structure

### Fixes from the first why chains (batch 5): state
1. Done: mechanics stop at a symptom. Why chains now explain what dropped the health with forensics (`forensics.py`),
   and "why, in short" names the measured causes.
2. Partly: why damage uptime was low. Power plays now show the enemy group giving ground and joining its others, and
   own damage against the benchmark; "moving" is still not split into kiting, chasing, repositioning and running.
3. Open: fight windows overlap (a fight's consequence should end at the next fight's start).
4. Open: decisions too coarse (use the refined choice and the 15 nearest similar decisions; pick the decision that set
   up the fight).
5. Open: recording gaps (deaths with almost no recorded damage should be flagged "not recorded").
6. Done with 1: "why, in short" built from the measured causes.
Smaller: the regeneration fit is flat (delay 10 to 20 s fit equally); lord_damage_diff and flag_lead still bend at the
extremes; fight-state thirds give small cells in the boost-clock split.
Forensics limits to know: no line of sight or facing in the data (a ranger's bow reaches 1,498, so standing closer does
not by itself allow a shot); "ready interrupt" assumes base recharge; armor per set is estimated from a shield's base
16 armor; peel counts control only (snares, Blind, Weakness, interrupts, knockdowns, hexes), not body blocks.

### Current state after batch 5 (53 matches)
- Batches: 0 (24), 1 (6), 2 (4), 3 (6), 4 (6), 5 (7 incl. one "latest" request); reports `data/model/reports/
  batch_00.md` to `batch_05.md` (batches 0 and 1 refitted with ENGINE 17). Older numbers in earlier handoffs were
  measured before the ENGINE 17 fixes (NPC roster leak, truncated RACK v hdm) and are superseded.
- Win model: not yet better than team strength alone (held-out log loss 0.530 against 0.439; accuracy 77% against
  73%; gain -0.09, 90% range -0.28 to +0.06). It ranks winners better but is overconfident; the gap narrowed from
  batch 1 to 4 and held in batch 5. Interactions on since 40 matches (morale with archers, with total DP, with the
  clock). Leans on morale, players within one spike, the stand, main-group numbers, flag lead. Correction logged:
  Lord damage read with the clock (Denning; tested, about neutral).
- Strength: blend of fitted guild rating and lineup (players who played, MAT x2 by measurement) predicts the latest
  third of stored results at log loss 0.31 (89%); gvg.report's Elo, rebuilt in time order, beats the in-game ladder
  but adds nothing on top. Context priors (matchup, map, flux) off: no gain yet.
- Node models (53 matches, unseen matches): deaths AUC 0.917 (baseline 0.804); kill conversion 0.802 (0.68); flag
  answer typical error 17 s (27 s; 68% of spread); pit NPC loss 0.826 (0.759); Lord damage 37% of spread; Lord kill
  0.968 (0.953).
- Values (win points, clear unless noted): a death -6 (healer -5.8, non-healer -6.1), a capture +3.2, a knight lost
  -7.8; a boost, an archer or the Bodyguard not clear yet.
- Usual play (53 matches; placebo check over the 30 s before): after a wipe, taking the flag instead of pushing the
  pit -16 (clear, not explained by who chooses it); at the boost clock, not running and falling back -6 and not running
  and advancing -13 (both clear; by fight-state thirds falling back costs most in even and winning fights, `D4`);
  split in base, defending without a collapse +10.7 against collapsing (clear); several enemy-pickup and power-play
  differences are partly who chooses them. Leverage: the choice matters most after a wipe and at the boost clock.
- Detailed (batch 4 snapshot, 46 matches): Mes/A runs most but slowest (median 42.5 s to capture) and most pushed;
  8 Monk carries mostly end in hand-offs; losers' flag answers are slower (median 53 s against 38 s); top kill
  participation Augury of Death, Word of Censure, Decapitate; most interrupted Healing Burst on the 7 Monk and Guardian
  on prots and 8 Monks; spikes survived 76% (winners) against 59% (losers), 8 Monks 45%.
- Why chains (batch 5): the setup and the cascade after a monk dies are read well (hook v EDGE 1:00, BcS v Men 1:00);
  the mechanics and decision steps need the fixes above.
- Lord: 28 of the first 30 matches ended with a Lord kill. Health rebuilt with Denning's regeneration rules; recorded
  Lord damage is already capped by the Amulet of Protection.
- gvg.report: players and Elo synced (`data/gvgreport/`); 482 new people and 65 of Denning's extended in aliases.json.
- Engine fixes this session: integrity layer, full pit roster, RACK v hdm length, unobserved Lord damage, hand-off
  loop in `episodes.flag_cycles` (hung BcS v yM).
- Older measurements still valid in method (flag model accuracy, death-cause list, collapse cost): see METHODS.md.

### Decisions made (confirmed by Denning)
- Session 4m: pit roster is 2 knights, 2 archers, Bodyguard, Lord; a third archer only on Isle of Solitude. Lords
  regenerate 10 health per second always, plus +2 rising to +10 once unhit for a few seconds; the Amulet of Protection
  adds healing. gvg.report's Elo is its own calculation and much better than the in-game ladder; use gvg.report's player
  assignments to add to the site's (Denning's win); weigh MAT results more (amount measured: x2). Build all fixes before
  refitting; batches of 6; fight-state split by thirds; Lord damage read with the clock. Report each batch as the WHY of
  5 match events: the goal is the why, not breakdowns.
- Up on flags = better position to get a boost and to run (the next capture exchange), not who capped last; backup
  flag and full running (1Y vs 2Y) are big advantages; a 1v1 defender running its flag partway shortens Y.
- Individual deaths don't win games: judge what caused a fight and what it caused. A balanced build that survives to
  26:00 without deaths or NPC losses is winning against a 2-monk hex way. DP stacking against a spike team is a big
  disadvantage even when each death is recoverable.
- Split answered on time at about 15 s; 60 s is late. Lone ranger answered by the Mes/A plus a frontline collapse.
- Deaths judged by cause first, then smaller mistakes graded basic, minor or acceptable, escalated when a monk is
  alone or after time. Quarter-second interrupts are luck.
- Death 1 ([hdm v HC I1], HC prot 8:10): a great play by hdm, with acceptable mistakes.
- Death 2 ([Men v HC C], HC 8 monk 9:31): HC was up on flags; staying out 3v4 while Men ran was an unnecessary risk.
  The runner could wait to cap; the backside group should fall back toward pit and follow only if Men went for the
  runner. Daze beside the ranger was a minor mistake. Not double running; half running is too risky.
- Cap as soon as reasonably possible after the enemy; the team running can't retreat to its pit.
- Builds change the best play, down to single skills (`B23`): a snare on a 1v1 defender favours collapsing (`S31`); a
  2-monk spike build is behind on Lord damage late, so it weighs DP over NPCs, often the reverse of other builds.
- What a wipe can be turned into depends on where it happened (`D5`); teams very rarely rush the enemy base to spike
  players as they resurrect.
- Near the enemy's boost, falling back is likely a mistake unless losing the fight; the read is own monks' energy,
  enemy health, enemy energy and numbers (`D4`). Whether to collapse on a split has no fixed line: plan, defender's
  ability, flag position and the main fight decide, and the line comes from data (`S32`).
- Monks die on purpose only for a base res (every 2 minutes on the minute), e.g. in their own base at 17:55 (`K14`).
- Healers matter only through damage: 3 healers + 1 damage against 2 + 2 is about even (`J12`).
- No energy estimate from casts: too large a build for what it adds.

### Open items at the time
- Batch 2 next.
- Probe workflow (`probe-gvgreport.yml`, branch `probe`) finds gvg.report endpoints for new syncs.
- Death rulings 3 to 5 and power plays 6 and 7 in [Men v HC C].
- Situation cards (tactics section 14) are hypotheses for the data to test; D6 has no default.
- Lord damage weights replaced by measurement (`benchmarks.py lord`, `data/benchmarks/lord_damage.json`); the
  provisional `edge()` weights remain guesses until the win-probability model.
- Toolkit: race clock for base races; timed kills; "decided by" from the fights and edge ledger; Lord spawn positions
  in the trim.
- Benchmarks (a strong prot's spike catches, a good 7 monk's Infuse timing).

### Known issues and cautions at the time
- The provisional edge's weights are guesses; with 24 matches, `compare` results are hypotheses only.
- Judge flag position with the scoreboard's flag lead (the exchange), never from who holds the stand (wrong twice,
  the second time because of a capture gvg.report recorded without a player; now fixed).
- Run Python with `PYTHONDONTWRITEBYTECODE=1`; `__pycache__` is now ignored by git.
- No NPC positions or energy in the data; zones and NPC positions are estimates. Energy will not be estimated (Denning).
- Store paraphrased events from transcripts, never the transcripts (public repo).

### From METHODS.md: the model as built (batch 0)
- `strength.py`: team strength from every stored result (1,737 matches, 71 guilds), Bradley-Terry with a 60-day
  half-life, rated only from results before each match; unrated guilds use the ladder gap (never 0). On later results
  it predicts 82% of winners (log loss 0.417), better than the ladder (81%, 0.473). The in-match model has to beat
  this to show it understands play rather than who the better team is. Since ENGINE 17 the baseline is the blend of
  the fitted and lineup measures (see "Data integrity, the Lord, strength").
- `features.py`: the named variables (one line each, with a plain description). Matching own and enemy quantities are
  single differences (separate ones partly cancelled and split the data). One row per 5 s per team; training uses
  every 15 s.
- `model.py`: glass-box model (Explainable Boosting Machine). Baseline = team strength; the curves are what the game
  state adds. Staged complexity (`STAGES`): build variables from 60 matches, interactions from 40, because with few
  matches variables fixed for a whole match only fingerprint matches (seen in batch 0: both models then did worse
  than strength alone). Few boosting rounds (300), because the library's internal stopping test holds out rows, not
  whole matches. Validation holds out whole matches; compared with strength alone and a black box; verdict printed.
  Explanations are in points for an otherwise even game (readable at any win chance), and always come from a model
  fitted without that match (`model.py explain`). Writes `data/model/wp_model.json`, `wp_model.md` and the site page
  `knowledge/wp-model.md`. Corrections: `data/model_corrections.json` (direction, drop, interaction, cap), each
  tested by refitting with and without.
- `learning.py`: the learning report per batch (`data/model/reports/batch_NN.md`, `latest.md`, site page
  `knowledge/learning-report.md`; model snapshots in `data/model/history/`): the honest test, what it leans on and
  how that changed, the curves in words, discovery (interaction screen, untested; the moments it got most wrong),
  Denning's rulings through a model that never saw the match, questions.
- `batch.py`: `pick N` (random matches without replays, appended to `replays/requests.txt`, which starts the fetch
  workflow when pushed), `add` (stored replays not yet trained on become the next batch).
- Requires `pip install --break-system-packages interpret-core` in a new workspace.
- Batch 0 (24 matches): not yet better than strength alone (log loss 0.636 against 0.534; accuracy 74% both). It
  leans on morale difference, knights, Bodyguard, flag lead and Lord damage, but several curves run the wrong way
  (more own knights lowers win chance), which is the expected noise of 24 matches and a natural place for a
  direction correction.

- Candidate variables (`features.CANDIDATES`): proposed by Claude, Denning or discovery; computed for every match and
  retested in every learning report (held-out log loss with and without); moved into `VARIABLES` only once they
  improve predictions on unseen matches.

### A training round
1. `python3 batch.py pick 4`, commit and push `replays/requests.txt` (starts "Fetch replays"); wait for it.
2. `git fetch --depth 1 origin replays:refs/remotes/origin/replays`, `python3 batch.py add`, `python3 learning.py`.
3. Read the report; explain to Denning in words what changed and why (with match moments); ask the questions.
4. Log his corrections in `data/model_corrections.json`, new variables in `features.py`; commit everything.

## State notes kept for comparison

### Current state at 228 matches, before the cutoff (from the handoff)
- Win model: glass box log loss 0.345 against 0.439 for strength alone (clear: gain +0.094, range +0.02 to +0.158);
  85% of winners picked on unseen matches. Batch 10 was 0.314 (first clear result). split_diff moved in after batch 10.
- Learned nodes (11): run outcome, flag swing, run defence, capture speed, power play, fight outcome, split chance,
  split answer, split effect, collapse, pit NPC loss (new). All beat their simple baselines.
- Step 4 (causalchain.py) replaces chain.py in the TQs; TQ 4 now starts from the pit NPC loss node.
- Step 3 (discover.py, "Discovery" workflow) last run at 144 matches; approved discoveries are in lnrows.APPROVED.
- Holds (common.is_hold) kept out of run measures; runner choice: only assassin still clearly worse than a mesmer.
- Collapse: still -4.2 against defending without one (clear); whether it kills depends on the defenders' damage and
  the split's death penalty (both supported). Collapses that don't kill average -5.5, those that kill +3.5.
- Values: death -7.7, knight -6.7, Bodyguard -4.6, archer -3.7, capture +1.9, boost +5.1 (clear); overcap within 10 s
  +0.4 (not clear).

### Known issues and cautions (session 4q and later)
- Learned-node links near the line flip between runs (session 4q: split answer's free defenders and split effect's
  answer latency read supported with 4 bags, not clear yet with 2). Read "supported" by a small margin as a lead.
- Event-layer values use every trained match (not time ordered) and see output only (damage and healing): an
  enchantment or hex that works through energy, speed or armor shows only through what it does to output.
- The power-play node keeps the window's length (exposure): a longer power play has more time to kill.
- Defensive Blinds are rare before a fight's first death (45 in 113 matches overall), so P.19 has little data.
- run_bench's "escort 2+ with the main outnumbered" cell has only 6 runs; treat it as a lead, not a result.
- In the measures, Crippled runners capture more (runs that get far get Crippled): don't read it as Cripple helping.
- "Wasted" removal casts are higher for winners: probably pressure, not error; check before calling it a mistake.
- The model library's fits differ slightly between GitHub processor types; small report differences are noise.
- Data volume: with 113 matches most new links will read "not clear yet"; say so rather than over-reading.

### Portal state on 2026-10-15
- 1,631 matches stored of 1,661 listed (30 left; press Update matches once more).
- Last update: 391 fetched, 9 failed (gvg.report had an outage that day; fixed on their side).
