# Opus archive: older run reports and the log

History moved out of `docs/OPUS.md` so sessions read less at start. Read by section, never whole. New log entries go at the top of the Log; when a new run report is written in OPUS.md, the one it replaces moves to the top of Run reports here.


## Moved from OPUS.md on 2026-12-13 (the documents clean-up, R-1146), word for word

### The head of OPUS.md as it was

The plan is `docs/PLAN.md` (R-897 to R-905): the match report is the output; work goes in rounds (one bundle, one
checkpoint, one marking by him on the report) and in lanes, by the files a chat may change (R-900). Opus has two:
- **Report:** `tools/report/` (the exporter) and the site (`index.html`, `assets/`), except `assets/js/pages/review.js`
  and `golden.js` (the Game review and Execution views, Fable's). It moves no play.
- **Background:** fetching matches ("Update matches", "Fetch replays", the henchman check), reading a checkpoint's
  trial and Train batch, the five reports a round, the readability test (one a round, at the checkpoint), and
  documentation drafts in `docs/opus/`.
Reading (the measurement modules) and Sentences (`cases.py`) are Fable's. What Opus needs from them goes under
"For Fable" here; what they need from Opus is on Opus's list in HANDOFF.md. Never built across the line.

Only Opus writes this file. Fable reads the "For Fable" section alone, at the start of a session, and never edits
this file: anything Fable wants Opus to know goes in HANDOFF.md ("For Opus"), which Opus reads.


## For Fable (at most 10 items; Opus removes a line once it is acted on)
- **Read before the roll analysis (his word, 2026-12-03):** `docs/opus/three-needs-brief.md`: his three needs (coverage of the result, an accurate price at every stage, verdicts that are true), where each stands on batch 18, and the tests proposed. The roll is judged against these, not on log loss alone.
- **Groundwork for round 2's steps 7, 8, 6 and 11, done (2 December):** `docs/opus/groundwork-round2.md`, checked against
  `round2-reading` d5f7292c on counted matches outside the development set. The Lord record books 3 Blind misses in 940
  matches and none through Blurred Vision: Blind and Blurred Vision on a Lord's attackers are said from the effects
  record (A). Groups 5 and 6 are not in `round2_lists.json` yet: a table a skill with its setup and effect (B1); a spear
  attack has no `cf`, its landing is its damage row (B2); Teinai's Wind's effect is an interrupt (B3); Spell Breaker is
  on no bar, the immunity played is Aegis (PvP) (B4); lift the interrupt chance out of `attempts()` (B5). NPCs balled
  read from hits and knights' targets (D); healing NPCs from the extras' `h` rows (E). Open for your check: Wounding
  Strike's window, spells begun into Aegis. Nothing is built; check it against the code before building (WORKFLOW).
- Round 2's team report adds marks on execution entries to `report_marks.json` (ids `e-<s>-<column team>-<runner's
  team>-<run>`, marked correct, partly or incorrect as a death; the run is `flag_saves`' `id`): to the review key
  with the rest at round 2's checkpoint.
- His report marks are saved to `data/model/report_marks.json` on main (marking on the report, merged 2026-11-30):
  yours to file in the review key at round 1's checkpoint (format in its `about`; ids `f-<s>-<team>` a flag moment,
  `o-<kind>-<s>` an Other moments line, `d-<s>-<team>-<who>` a death; each mark keeps the words he saw and the engine
  commit). Decisions carry the Game review's grade and read; deaths the Execution view's read; `added` are moments
  the report left out.
- The clean-up drafts for your check, nothing in place (R-870, R-871; HANDOFF "Next" 1): `docs/opus/claude-md-draft.md`
  with `data-reference-draft.md` and `claude-md-draft-notes.md`; `register-draft.md`; `notes-44-draft.md`;
  `definitions-draft.md`. Questions in [Fable: ...] brackets. The short `CLAUDE.md` must now also carry the plan's rules
  (rounds, lanes, who decides, fetching apart from training, the counted list): the draft predates them.
- `docs/opus/spec-draft.md` and `methods-draft.md` (the close, R-855) predate the plan; take them up only if SPEC or
  METHODS is rewritten.
- The readability test's four small word faults of 2026-11-29 (`docs/opus/readability-2026-11-29-late.md`) wait for
  round 1's one pass of words (R-903), with the test itself at its checkpoint.
- **The readability test of 2026-12-01 (round 1's checkpoint), for `modelpage.py`'s words at round 2's pass (R-903):**
  `docs/opus/readability-2026-12-01.md` (a fresh reader of `knowledge/model.md` alone: passes with faults; one row not
  explainable). The three largest: print the groups column beside each execution verdict (two rows read "fails" with
  a clear range because they are right in 7 and 8 of 10 groups, and the page never says 9 are needed); say the deaths
  model's 64,450 "results" are moments followed by a death, not deaths; name the matches behind 1,012 read, 1,011 in
  the deaths model and 1,009 trained. Then the undefined terms (fall to footmen, mirror, add one, held at home, the
  flag tally's scale, aggressiveness) and the ruling numbers given bare. None moves a play.
- **The base res clock (R-907) for your round 2 item 12:** 29 of the 47 matches off the mark are among the 40 whose
  length `integrity.py` repaired (29 of those 40 are off), but the offset is not the size of the repair. List and
  figures: `docs/opus/round1-checkpoint.md`, last section.


## Queued for Opus (newest last; Opus clears a line when done)
- Round 2: the team report (R-954), `round2-team-report` 5d7630c (holds `report-by-team`, which it supersedes with
  `team-report-proto`: both his to delete). The 2-minute cycles view is the team report: the tallies; Decisions in
  round 1's form with the time the chance was read and round 3's three places, no marks this round; Execution from
  `execution.flag_saves` (one entry a flag run and a team, marked as a death is, ids `e-<s>-<team>-<runner's
  team>-<run>`); Figures (the counts of R-942 and each run's numbers). `export.py` writes `cycles` and `execution`
  (functions `cycles`, `round2`); until a full run the page reads `assets/proto/team-report/<id>.json`, made by
  those functions from `round2-reading` fa3aca7 for Men v RACK, One v Crew, One v ohno, chic v cope. Waits: his
  look, then the merge at round 2's checkpoint with the export; the words of the entries are Sentences'.
  Python is on this computer now (`%LOCALAPPDATA%\Programs\Python\Python312`; a worktree's `.venv`).


## Ground rules for Opus
- Never edit: the engine (`tools/replay_analysis/`, `tools/golden/`), HANDOFF.md, RULINGS.md, DEFINITIONS.md,
  CHANGELOG.md, ENGINE_NOTES.md, EXECUTION.md, SPEC.md, REDESIGN.md, PLAN.md. Those are Fable's; a change Opus thinks
  they need goes under "For Fable".
- Site work is done on a branch and goes to main only once Denning approves.
- Claude decides the small items (R-899) and lists them; what goes to him goes once, on the round's list.
- At the start of every Opus session: fetch main, read HANDOFF.md (its "For Opus"), then this file.
- Before every push: fetch and rebase on the branch's newest commit. Push to main only Opus's files.
- No full pass in a chat (R-899): full runs are a checkpoint's trial and Train batch, on GitHub.
- Denning's preferences and CLAUDE.md's rules apply in full (explain in GvG terms; never print a sealed field).


## Run reports (newest only; the older ones are in `docs/opus/archive.md`)
### Round 1's Train batch, run 46674645824 on main d92859c (2026-12-01, 10:04 to 11:04 Eastern; add_batch yes; read by Opus)
- Every job passed (fetch, 16 reads, 16 shards, 7 tables, plays, 6 reports, prepare, 3 parts, families, finish; one
  hour). The finish job committed 520e408 (35 files under `data/model/`, `data/benchmarks/eventlayer_values.json`,
  `knowledge/model.md`): batch 18, 636 matches taken in (64 henchman games among them, left out of everything), the
  win model trained on 1,009, `counted.json` 1,207 stored replays. Every step of the families job ended 0; the most
  memory any step took was 7.5 GB.
- Families job: 1,015 read (1,012 counted, 3 tests only), 58,719 plays, 46,144 moments, 77,934 execution records, 0
  errors. Classic rows 323 of 323 (base res 25, boost 28, collapse 6, flag 63, Lord 12, numbers 49, opening 6, pinned
  38, push on a flagger 9, split 87); truths 15 hold, 0 fail. Digest: the 524 read before differ in 0 plays and 0
  moments; 491 new; execution records differ in 386 of the 524, as a batch moves the usual rank (R-906), not failing.
  Self-check (R-488): 11 times a player counted in two fights at once for 12 s or longer, in 8 matches.
- **Win model, honest test** (matches held out whole): 85% against 77% for strength alone (log loss 0.361 against
  0.482; the gain +0.121, 90% range +0.095 to +0.147); even games (strength gap under 200) 77% against 61%; 15 min and
  later 84% against 70%. Batch 17's 0.393 is now 0.361. Calibration: where it says 93% the team won 80 to 89%, worst
  from 18:00 on (80%); the calibration step corrects it. Terms that moved most: footmen lost -0.19; Lord damage with
  morale and Lord health with morale enter as pairs. Candidate variables (turtle, healerless groups, solo healers):
  none improves on unseen matches.
- **Families (stand-in's prices, R-904): 18 better, 28 no clear difference, 4 worse, 10 too few** (at the rebuild 14,
  25, 1, 20 on 521 matches). Better: their boost 30 s away, run a flag (+6.4 to +9.7, all four); their run, a runner
  sent (60 s at 15 s and 30 s, 180 s at 30 s); run again at 15 s, 60 s on (+1.5); down from kills, stay or go to the
  pit (60, 90 s); up from kills, push their base or reset (60, 90, 180 s); a one-player split, a defender, 180 s on
  (+7.1); down at the main fight with our split out, send more (60 s); their split in our base while down, collapse
  (60 s); the opening, holding a flag at the stand 15 s or more (5:00, both scenarios). **Worse:** a three-player
  split, the advice "one defender" (60 and 90 s: -2.2, -2.8); up at the main fight with our split out, "bring players
  back" (90 s -3.6; 180 s -6.3, the minute before already differed). The opening's "hand on or keep" (worse at the
  rebuild) is now no clear difference at both times.
- **The two prices side by side** (his yes; workflow "Compare the two prices", run 46704346309, 31 min, nothing
  committed; `docs/opus/prices-compared-2026-12-01.md`): win model 10 better, 41 no clear difference, 4 worse, 5 too
  few. 21 tests read differently: 8 better to no clear difference, 1 better to worse, 1 no clear difference to better,
  2 to worse, 5 too few to no clear difference, 3 worse to no clear difference. The stand-in stays (R-858).
- **REDESIGN "What waits" against this run:** (1) the held flag cards: still no test of their own (not crossed). (2)
  The kinds of missed chance failing their check: "Aegis already on him as the first skill lands" now passes (157
  spikes, -12.5, 10 of 10 groups; failed 7 of 10 at 77 before): its first pass, the line is two; strip before a
  burst (7 of 10), interrupt pressure on monks (5 of 10), spell immunity (4 of 10) still fail. (4) Split at all,
  stages 2 to 4, and (8) Discovery on the families: both lines were "the first new training batches"; this batch
  crossed them (1,009 trained, from 440): to him, as a round's list question. (6) Warrior's Isle, Isle of Wurms,
  Frozen Isle, Burning Isle: 0 counted matches. Not crossed: 1, 5, 7, 9 to 12.
- **The base res on the stored clock (R-907), for Denning:** 970 matches have a base res return; in 47 the dead come
  back 3 s or more off the two-minute mark of the stored clock (180 returns in 91 matches lie off). 39 are early (up
  to 45.8 s: Dz v xxx 8a217933, Dz v Men cf5bb1ff), 8 late (up to 59.2 s: DMG v Team 613036d1; hdm v Dz 7491864f 51.1
  s). 29 of the 47 are among the 40 matches whose length the integrity step repaired (29 of those 40 have an offset),
  so a repaired length goes with an offset; but the offset is not the size of the repair, and 7 of the 12 largest
  (18 s or more) are in matches not repaired. The offset is taken from each match's own base res (round 2's fix,
  item 12 of the specification).
- Exporter (workflow "Export match reports", run 46696913744): `cases.py winchance` on the batch's plays (1,012 matches, 85,101
  positions, 16,953 deaths priced; a death moves its team's chance -1.6 points on average), then the exporter: 1,012
  files, `reports` 5829bcf to 2ac68aa (1,013 files changed). 438 split or push lines have no account and stay one
  line under Other moments. The five reports, the grid's questions and the base res clock: `docs/opus/round1-checkpoint.md`;
  the readability test: `docs/opus/readability-2026-12-01.md`.

## Starting a chat
- Opus: HANDOFF's own starter message, naming the Report and Background lanes; then this file.
- Fable: HANDOFF's own starter message, unchanged (CLAUDE.md sends it to "For Fable" here).



## Log (newest first)
- 2026-11-30, night: his word of 22:32 for Fable (the one-line moments to become accounts on a round's list; pushes keep no alternatives).
- 2026-11-30, 22:25: his answers on 3.8 worked into the draft and set out for Fable (four answers to the seed; both costs;
  vines stay, seeds can be stolen, no knockdown reading; the obelisk's two caps, Fun's drops not caps, a check of `other_stand`).
- 2026-11-30, night: the first-minute errands' specification drafted (3.8 of the round 2 draft) from the 75 and 80
  counted matches (scratch script outside the repository): the seed objects in gvg.report's carrier inferences, a
  seed taken to the enemy's circle, the obelisk capped in 3 matches, its effect not in the record; questions put to him.
- 2026-11-30, night: `report-by-team` rebuilt on main after round 1's merge (0e487ef; his changes of 22:16; tried on Men v RACK with round 1's accounts from the trial's `account_cases.json`, no script error).
- 2026-11-30, night: at his word the team report folded into the match report as two toggles (`report-by-team` d462e18; checked in a headless Chrome on two matches, no script error; a viewing copy as an artifact).
- 2026-11-30, night: his answers of 21:46 filed for Fable (the six groups approved with changes; his account of Men v
  RACK's flag run as grid question (3); the errands taken up for the halls with matches as grid question (4)).
- 2026-11-30, evening: round 2's Phase A. "For Fable" cleared of the round 2 item (filed) and `round1-report`'s merge (now
  HANDOFF "Next" 1). The six groups rebuilt from the skill tags (`docs/opus/round2-lists.md`, one moment each) and put to
  him with the grid's questions (3) and (4). The team report's layout prototyped on `team-report-proto` (19231e2;
  `#/team-report/45cf6756-afc8-51fa-ade0-162d7450be1c`, Men v RACK; tallies by a scratch script, round 2's kinds as samples
  by hand; checked in a headless Chrome, no script error). Not merged.
- 2026-11-30, 15:50: round 2 reordered at his word (R-908 to R-913): execution on the split and on flag runs, the attack's
  setups (tiers 1 and 3), a team report for the whole game, and a coverage grid for the plan. Drafted for Fable to put
  in place (`docs/opus/round2-plan-draft.md`); Phase A's specification and lists in `docs/opus/execution-round2-draft.md`.
  Data checked on one stored replay: NPCs carry no positions, knights' targets and every condition's causing skill are
  recorded, archers cast Pin Down.
- 2026-11-30, late afternoon: round 1's report parts built on `round1-report` (33cbf3d; tried on a development set read at `round1-sentences`
  30fcaa0, 79 matches, checked in a headless Chrome, no script error): every account as a card in time order with the flag cards (the opening
  always; a split or a push when its 180 s change reaches the slider's cut, else folded under Other moments, opening into the whole account);
  numbered on the chart and the hall (a split where its players stand 20 s in, a push where its pushers are); the deaths in its window; its
  marking row as a decision. The one-line situations an account tells are taken out of Other moments (his word); 55 with no account stay.
  Not merged: it lands with round 1's checkpoint.
- 2026-11-30, afternoon: round 0's fetching done: 549 replays stored (runs 46486616049, 499; 46486686828, 50; none
  still wanted); the henchman check (main d5dfbf6): 58 of the new field a henchman, 491 usable, all uncounted until
  round 1's Train batch.
- 2026-11-30, afternoon: this file brought into line with the plan (lanes, the report, the trial's four jobs, one
  price); marking on the report merged at his word; the 549 replays requested (main e7135d2) once the counted list was in.
- 2026-11-30, afternoon: "Update matches" run (46470656705, 208 new, list to 30 November); 549 stored replays wanted
  since 6 September; "Fetch replays" held (see "For Fable"). Marking on the report built on `report-marks` (7ac4fca; his
  formats: decisions as on the Game review, deaths as on the Execution view; the old colours; the rows not marked yet,
  deaths left out as optional), checked in Chrome; merged to main at his word.
- 2026-11-30, morning: the rebuild read (run 46361709889, every gate held, no match added); the exporter run on its
  plays (`reports` 5829bcf, 519 files, words only).
- 2026-11-29, before midnight: `match-report` rebased on main 1cfe245 (fae6b19 is now 5d9771f; 9 commits, the same
  changes under new ids: 72a0e08 is 53102bd, fd3135e 1773a85). The one conflict, the routes line of `app.js`: main's,
  with `report: renderReport`, no `knowledge:` route; nothing imports `renderKnowledge` or `renderReportPending`.
  Checked in Chrome: Men v Crew's report, both buttons (Recent matches, a guild's results), the clean view and its PDF,
  every tab, no Mechanics tab, no script error. `merge-tree` of origin/main and origin/match-report: no conflict. Not
  merged (R-846). HANDOFF's "For Opus" read at 1cfe245: Fable's sixth pass not in yet, the exporter not run.
- 2026-11-29, late night: the readability test again, narrow, no engine run (main 6066c42): passes on the fifth pass's
  words, four small faults for Fable; the report's opening `t1` fixed (`match-report` fae6b19, effective at its next run).
- 2026-11-29, night: the exporter run again on a plays file of fd84362 (`reports` 0951ca1; `match-report` fd3135e); the
  readability test again, limited (three quarters clean, does not pass; words only).
- 2026-11-29, evening: the readability test again at de6fae0 (three quarters clean, does not pass); the exporter run
  again on a plays file of de6fae0 (`reports` e7adb68, 519 files).
- 2026-11-29, afternoon: `mechanics-off` merged at his word (34e590e); the readability test again (two thirds clean);
  the exporter's pact kill chance and build labels fixed (`match-report` 52e354f, `reports` 83407c3).
- 2026-11-29, afternoon: the exporter run again on the third trial (`reports` 358d6c1, 519 matches); the Mechanics tab off on
  `mechanics-off` (fa8b3c3, his approval wanted); the four clean-up drafts in `docs/opus/` (R-870, R-871).
- 2026-11-29, afternoon: the third trial read (held); its files to `bundle-4` (cd0fbc4) and main (6881960).
- 2026-11-29, midday: match report edits at his word (`match-report` 345cbc3): a pact kill as one event, every fault in
  the summary, lines grey then green then red, moments fold, the clean view for a PDF. Splits, pushes and the opening
  on the report wait for Fable's cards (his word). The wiki button moved to Builds (merged to main at his word).
- 2026-11-29, noon: the clean view's PDF laid out at his word (`match-report` 97f6fbe): page 1 everything before the
  first key moment, smaller key moments kept whole by part, no caveat line, no other moments; player names stay (his word).
- 2026-11-29, morning: the second trial read (held); its files to `bundle-4` (cf2e024) and main (d8bf5e8); the
  exporter's six changes (`match-report` 72a0e08); the readability test again (70% clean, does not pass).
- 2026-11-29, early: the first trial read (run 46230542465, every gate held); Fable put its files on `bundle-4` (bb9116d).
- 2026-11-28, night: the close, Opus's part: SPEC and METHODS drafted (`docs/opus/`); the readability test run (fails,
  `docs/opus/readability-2026-11-28.md`); guild page phone fix on `guild-comp-phone`; the exporter checked on f563834.
  The trial not yet started by him.
- 2026-11-28, evening: full run at 04310c3 (plays file for the exporter only; Fable's files at 130e76f stand); the match
  report's exporter and page (`match-report`), files on `reports`; Blind test, Golden moments and seven old knowledge
  pages removed (`close-site`, merged to main at his approval); `match-report` waits for the close's merge (his word).
- 2026-11-28, midday: full run at f7165b1 reported; attempts report pushed (bundle-4 c2551bb); winchance sent to Denning.
- 2026-11-28, midday: the plan changed with Denning (no blind tests; step 3 dropped; the query tool rewired at the
  close); match report prototype on the engine's own death lines; guild page phone fix on `guild-phone` (his approval
  to merge); R-398 drafts in `docs/opus/`.
- 2026-11-28, midday: guild page fix merged to main (f4bca1b, his approval); the match report scheduled before or
  with training.
- 2026-11-28, after midnight: full run at 90223ed reported; attempts report pushed (bundle-4 7797e59).
- 2026-11-27, night: full run at ccd0a55 reported; outputs and the full digest pushed (bundle-4 0dbc722).
- 2026-11-27: site look and pages (branch `site-look`, Denning's approval): parchment colours, clearer header, text
  removed, Next MAT, date range, player and character profiles, guild page reworked, Match report buttons; merged
  to main at 2fdf15e. Ground rules widened to the site's page files.
- 2026-11-27: full runs at 97bac17 and f2b8796 reported; outputs pushed (bundle-4 3dca405, 85d8294; main's rows).
- 2026-11-27: match report: spec agreed with Denning (Docs), prototype on `report-prototype` (not main); parked until
  he starts it (see "Parked").
- 2026-11-27: set up (Denning's go-ahead). Plan of the remaining work: the Docs artifact "GvG Info: the road ahead".


## Run reports (newest first)
### The rebuild, run 46361709889 on main 4c43b69 (2026-11-30, 00:45 to 02:07 Eastern; add_batch no; read by Opus)
- Every job passed (fetch, families, 16 shards, 7 tables, prepare, 16 rows, 5 parts, families_model, finish; 1 h 22 min).
  The finish job committed 00dab94 (54 files under `data/model/`, `data/benchmarks/eventlayer_values.json`,
  `knowledge/model.md`). No match added: still batch 17 (`match_status.json` batches unchanged; 100 untrained matches
  given a record with no batch). Trained 440 (was 506: R-864's line), calibration on 475, 35 left out.
- Families job: 524 read (521 counted, 3 tests only), 24,570 moments, 30,997 plays, 0 errors; 323 Classic rows pass
  (every kind); 15 of 15 truths hold; the digest the same on all 524 (the 40 before 6 September not read). Its record
  names the commit as `e9f875c-dirty` (a commit made inside the run, not 4c43b69): worth a word in `families.sh`.
- Families' held-out tests: stand-in 14 better, 25 no clear difference, 1 worse, 20 too few; win model's prices 11, 28,
  1, 20. By R-858 the stand-in's prices stay. The one "worse" on both: the opening, a first flag handed on or kept, at
  8:00 (-10.2, -19.5 to -1.3; advice "keeps it" 63, "hands it on" 29). Run again at 15 s: +1.6, +2.9 better, +3.2 not
  clear, as at the third trial.
- Old kinds, 440 trained against 506 before: 3 of 13 better (was 6): late_game, npcs_or_dp, runner_choice lose
  "better"; play_for_28_or_lord no longer "worse". Win model: beats strength alone (+0.085 log loss, +0.042 to +0.127);
  glass box 0.393 (0.355 at batch 16, on the older 506). For Denning (section 10): P.9 -> R.1 the data says reject;
  8 waiting; 28 behaviour clusters to name.
- The site's rows (`flag_cards.json`, `execution_rows.json`) are not written by a run with Trial no: main's stand
  from 9b7079e; the plays are the same, so nothing in them moved.
- Exporter: the artifact is out of a chat's reach, so `moments.py all` on main 00dab94 in the chat (524, 24,570, 0
  errors; digest the same in every match), `cases.py winchance` (521 matches, 8,863 deaths priced), stand-in prices:
  `reports` 5829bcf, 519 files (a6d52f60, d1e4b578 have no row in `recent.json`). Moved: words only (death heads and
  lines of the sixth pass, the stand's "(lost to ...'s cap)", the opening's end, fault 7: Men v Crew 1:47 to 3:13);
  no win chance moved.
### The third trial, run 46294479726 at `bundle-4` 0ed4b7f (2026-11-29, afternoon; Trial = yes; read by Opus)
- Every gate held: 524 matches read (521 counted, 3 tests only), every step 0 (55 minutes on GitHub); the digest the
  same on all 524 (30,997 plays; the 40 before 6 September not read, as R-864 means); 323 Classic rows pass; 15 of 15
  truths hold.
- Report files: all 17 differ, every count lower (521 matches). Verdicts that moved: attempts 2 (Shadow Shroud against
  the same team's other spikes, and an interrupt ready with the skill going off: both fails to passes); flag 2, main
  fight 3, split 6, opening 2 (advice tests at one horizon each, none settled across horizons); numbers and split
  lose 2 tests to "too few to call"; execution 90 of 1,507 (24 passes to fails, 16 fails to passes, 11 now unread).
  Run again (15 s after our cap): +1.6 at 60 s, +2.9 at 90 s, both "better"; +3.2 at 180 s "no clear difference".
  Section J unchanged in verdict (Aegis during it 836, passes; a block 2,770, passes; Aegis as it lands 76, fails).
  Pushed: cd0fbc4.
- Main (6881960): Flag advice cards, 63; 45 of his 61 marked ask to be marked again (41 at the second trial), 6 he
  marked no longer written. Execution rows, 44 deaths in 3 games: 16 rows changed, words only (b20a65c: "more than
  the N health he had", `faults` the fault lines' number); 34 of his 37 marked rows read differently from when he
  marked them, as before.
- Not in the trial's output: the plays file, so the exporter waits on a plays file (run in the chat, or his download).

### The second trial, run 46269439967 at `bundle-4` bb9116d (2026-11-29, morning; Trial = yes; read by Opus)
- Every gate held: 564 matches, 26,199 moments, 0 errors; the digest the same on all 564 (33,092 plays); 323 Classic rows
  pass; 15 of 15 truths hold; every report ran (49 minutes on GitHub).
- Report files: only `attempts_cases.json` holds a different reading (section J, R-861: 16,298 spikes thrown in 560
  matches, was 6,478 in 508). Aegis coming during it passes (898; -22.1, 10/10; against targets still alive -18.4,
  10/10); a block at its start passes (2,951; -8.1, 10/10); Aegis on him as the first skill lands FAILS on the groups
  (77; -8.9, -15.2 to -2.8, 7/10; was "too few"). `opening_cases.json` moved in the 16th digit only. Pushed: cf2e024.
- Main (d8bf5e8): Flag advice cards, 63; 41 of his 61 marked ask to be marked again, 6 he marked no longer written
  (R-852: only those shown). Execution rows, 44 deaths in 3 games: the two "deaths" at the end of Men v NwAy (15:46)
  gone (R-859); 34 of his 37 marked rows already read differently from when he marked them, as before this trial.
### Full run at `bundle-4` f7165b1 (2026-11-28, midday, Opus; R-839 to R-842)
- Outputs: `attempts_cases.json` (bundle-4 c2551bb, data only; made at f7165b1). Main's `execution_rows.json` not made
  again: Fable made it at f7165b1. `winchance.json` made and sent to Denning in the chat (not in the repository): 564
  matches, 47,917 positions, 10,215 deaths priced; a death -1.9 points on average; 400 positions blank; as at ccd0a55.
- Plays: 564 matches, no errors; 33,089 plays and 26,199 moments; `digest.py check`: all 564 identical (plays and
  moments). Key: 323 Classic rows pass (6 history rows do not hold, as before). Truths: 15 of 15 hold. Self-check
  (R-488): 6 times in 4 matches. 134 untagged skills in 112 matches. `moments.py all --jobs 2` 25 min; attempts 1 min.
- Against 59c47b0's attempts file, only these changed: section G's strip, and the rows f7165b1 adds. G: prot, heal and
  interrupt as before (all pass); strip fails (714 taken at 32.1% killed, 648 missed at 23.5%; +5.6, +1.9 to +9.1,
  6/10; was +5.8, 7/10; late 1,880 at 28.3%, was 1,142); pressure on their monks fails (-1.1, 5/10).
- H strip rows: before the first big hit on a spike fails on the groups (+9.4, +2.8 to +17.1, 8/10; kept by name, R-842;
  plain test -1.6, 4/10); before a burst fails (+2.2, -1.8 to +6.2, 6/10; plain test READS BACKWARDS, -6.0, 2/10);
  during, on spikes passes (+8.3, 9/10), on bursts passes (+3.7, 9/10); the strip dealing damage passes (+7.7, 9/10);
  the strip dealing none passes (116; +14.5, +8.5 to +20.1, 9/10; now counted, R-839); a damaging strip that took
  neither fails, as it should for evidence only (276 at 37.3% against 3,068 at 38.2%; +0.0, 5/10, R-840).
- Kept by name (R-842): a prot stripped before the first big hit on a spike (above, +9.4, 8/10); one of his monks knocked
  down at the spike (598; +8.1, +4.8 to +11.8, 7/10). Others in H1: stance passes against the same players (+11.8,
  10/10); a block passes as the attack's why (R-831; -6.4, 10/10); a prot or heal for him interrupted passes (+10.0,
  10/10); Deep Wound rows, Shadow Shroud, a monk of his stopped (+5.4, 9/10), H2 and H3: as at 90223ed.
- J (the spike thrown, R-837): 6,478 in 508 matches, 25.5% killed. Aegis coming during it passes (347, 1.7% killed;
  -27.1, 10/10), and against targets still alive 1.9 s after the first skill passes too (-21.5, -23.5 to -19.5,
  10/10; 22.9% of those 4,631 died after it). A block at its start passes (-10.3, 10/10).
- Section I (when each part landed): the strip at +3.0 to +8.1 s reads clear the wrong way (139; -6.2), as do
  interrupts on his monks at +1.5 to +3.0 s (-5.1) and +3.0 to +8.1 s (1,099; -22.0); likely because only a target
  still alive by then can have a part that late (Opus's reading, not checked).
### Full run at `bundle-4` 90223ed (2026-11-28, after midnight, Opus; R-828, R-830 and the cast times of 805b894)
- Outputs: `attempts_cases.json` (bundle-4 7797e59, data only; made at 90223ed). `positions_cases.json`,
  `pressure_cases.json`, `execution_cases.json` and `plays_digest.json` came out byte for byte the same as ccd0a55's,
  so not pushed again. Main's `execution_rows.json` not made again: Fable made it at 90223ed.
- Plays: 564 matches, no errors; 33,089 plays and 26,199 moments; `digest.py check`: all 564 identical (plays and
  moments). Key: 323 Classic rows pass (6 history rows do not hold, as before). Truths: 15 of 15 hold. Self-check
  (R-488): 6 times in 4 matches, as before. 134 untagged skills in 112 matches. `moments.py all --jobs 2` 27 min.
- Positions: as at ccd0a55 (too deep 1,000 stands; monk following 450 with 0 in five groups; too deep fails +1.9,
  6/10; monk following fails +5.6, 7/10; the attack's frontline snared passes -12.3, 10/10; Flail lock 413 rows).
- Attempts (section G): prot passes (8,620 taken at 15.8% killed, 4,260 missed at 47.7%; -26.8, -28.3 to -25.2,
  10/10; was 4,523 missed, -28.0); heal passes (8,119 at 14.1%, 2,835 at 62.1%; -44.5, 10/10); the interrupt on a
  spike of 400 or more now PASSES (168 taken at 19.0%, 2,793 missed at 29.7%; -16.1, -21.5 to -10.0, 10/10; was 59
  taken, -15.5, 8/10); strip fails (+0.1, 6/10; a fault by R-744); pressure on their monks fails (-1.1, 5/10).
  H1: stance fails (+1.8, 5/10); a block against attacks reads backwards (2,369; +2.7, +1.0 to +4.3, 2/10); spell
  immunity fails (37; +10.2); Deep Wound carried and not on him in time passes (-5.8, 10/10); Deep Wound left passes
  (+26.2, 10/10); Shadow Shroud fails (+3.6, 5/10; context); a monk of his stopped at the spike now passes (2,148;
  +5.4, +3.6 to +7.1, 9/10; context; was +4.6, 8/10). H2: the interrupt on a hurt-player burst fails (+7.9, 8/10;
  not a fault by R-805; was +0.1). H3: prot passes (+19.3), heal passes (+30.6), Deep Wound left passes (+18.1).
- Pressure line: as before (the rule 150, 1 s, 1 landed; his 225 holds 56.4%). Execution (C): as before, 135 pass,
  720 fail, 102 read backwards, 59 mark the situation, 240 no direction, 248 too few (2, 16, 10 by chance).
### Full run at `bundle-4` ccd0a55 (2026-11-27, night, Opus; engine 0a8cca9 plus the digest tool)
- Outputs: `positions_cases.json`, `attempts_cases.json`, `execution_cases.json`, `plays_digest.json` for all 564
  matches (bundle-4 0dbc722, data only; `pressure_cases.json` came out identical). Main's `execution_rows.json` not
  made again: the engine is that of 0a8cca9, which made it. `winchance` ran on all 564 (47,917 positions, 10,215
  deaths priced; a death -1.9 points on average; 400 positions blank where a hall's walks cannot be read); not kept.
- Plays: 564 matches, no errors, 33,089 plays and 26,199 moments; `digest.py check`: the 82 of the set identical.
  Key: 323 Classic rows pass (6 history rows do not hold, as before). Truths: 15 of 15 hold. Self-check (R-488): 6
  times a player in two fights at once for 12 s or more, in 4 matches. 134 untagged skills on bars in 112 matches.
- Positions (26,944 attempts, 32.3% killed): too deep, the rule 1,000 (1,588 at or past it, 46.5% killed; 25.9%
  short), 1,000 or 950 in every group left out: the engine's 1,000 stands. Monk following, the rule 450 (1,670 at
  48.5%; 29.3% short) but 0 in five of the ten groups left out: not stable. Section B on spikes, like with like: too
  deep fails (2,227 with; +1.9, -0.3 to +4.2, 6/10); monk following fails (355; +5.6, +0.8 to +10.4, 7/10); the
  attack's frontline snared passes (-12.3, 10/10). Area damage and kiting not read (R-806, R-807). Flail lock: 413 rows
  in 20 matches.
- Attempts (section G, now to its end): prot passes (8,626 taken at 15.8% killed, 4,523 missed at 49.5%; -28.0,
  10/10); heal passes (-44.4, 10/10); interrupt on a spike of 400 or more (R-805) fails, one group short (59 taken at
  18.6%, 2,981 missed at 29.4%; -15.5, -23.3 to -6.5, 8/10; was -6.1, 6/10 with 158 taken); strip fails (+0.1);
  pressure on their monks fails (-1.1). H1: stance fails (+1.8, 5/10; a fault by ruling); a block against attacks reads
  backwards (2,369; +2.7, 2/10); spell immunity fails (37; +10.2); Deep Wound carried and not on him in time passes
  (-5.8, 10/10); Deep Wound left with a removal ready passes (+26.2, 10/10); Shadow Shroud on him fails (315; +3.6,
  5/10; context); a monk of his stopped at the spike fails (2,190; +4.6, +2.9 to +6.3, 8/10; context). H2: the
  interrupt on a hurt-player burst fails (+0.1; not a fault by R-805). H3, kept in danger: prot passes (+19.6), heal
  passes (+30.1), Deep Wound left passes (+18.2), all 10/10.
- Pressure line: as before (the rule 150, 1 s, 1 landed; his 225 holds 56.4%). Execution (C): 135 pass, 720 fail,
  102 read backwards, 59 mark the situation, 240 no direction, 248 too few (2, 16, 10 pass on shuffled records).
### Full run at `bundle-4` f2b8796 (2026-11-27, Opus; stage 5, and prot and heal since 6ebb141)
- Outputs: `positions_cases.json`, `pressure_cases.json`, `attempts_cases.json`, `execution_cases.json` (bundle-4
  85d8294, data only; made at f2b8796). No `execution_rows.json`: "Next" 3 makes it after X4's sentences.
- Plays: 564 matches, no errors; 33,089 plays, identical to the 97bac17 run. Key: 323 Classic rows pass (6 history
  rows no longer hold, as before). Truths: 15 of 15 hold. `moments.py all` 53 min with one worker.
- Stage 5 cut-offs (`cases.py positions`, R-741), 26,944 kill attempts (17,061 spikes, 9,883 kept in danger), 32.3%
  killed. Too deep: the rule gives 1,000 (1,588 attempts at or past it, 46.5% killed; 25.9% short of it), 1,000 or 950
  in every group left out; the engine's 1,200 gives 1,141 at 49.8%. Monk following: the rule gives 450 (1,670 at
  48.5%; 29.3% short), but 0 in five of the ten groups left out; the engine's 400 gives 1,801 at 47.7%. The report
  says of both: not the rule's cut-off on this file.
- Section B (killed less expected on spikes, like with like): too deep fails (1,597 with, 52.0% against 31.1%; +3.1,
  +0.5 to +5.5, 6/10); monk following fails (278; +5.6, -0.1 to +11.8, 7/10); standing in area damage reads backwards
  (88, 13.6% against 32.4%; -13.8, 1/10); should have kited reads backwards (1,131, 28.1% against 32.5%; -5.2, -7.1 to
  -3.0, 1/10; the set said -9.4); the attack's frontline snared passes as a why (1,724, 22.2% against 33.0%; -12.3,
  -14.3 to -10.2, 10/10). Section C: 5,754 rows tied to no attempt in 472 matches: Flail lock 413 rows in 20 matches
  (2,242 s); area damage 309 rows in 54 matches (Symbol of Wrath 217, Chaos Storm 49, Ray of Judgment 28); should
  have kited 5,032 rows in 464 matches.
- The checked kinds (section G): prot passes (taken 8,626 at 15.8% killed, missed 4,654 at 49.8%; -28.0, -29.5 to
  -26.5, 10/10); heal passes (8,119 at 14.1%, 2,977 at 61.9%; -44.2, -45.9 to -42.4, 10/10); interrupt on a spike skill
  FAILS as at 97bac17 (158 against 7,418; -6.1, -11.1 to -0.1, 6/10), so the report stops (R-460). Strip fails (+0.1);
  pressure on their monks fails (-1.1). Pressure line: as at 97bac17 (the rule 150; his 225 holds 56.4%).
- The new kinds by Opus's scratch script (same yardstick): pact attempts out (12) change nothing; stance fails (+1.8,
  5/10); a spike into a block or immunity reads backwards (+2.2, 2/10); Deep Wound on him in time fails (-1.0, 4/10);
  an attacker on another player reads backwards (+4.7, 0/10); Deep Wound left with a removal ready passes (1,575 at
  54.8% against 3,308 at 26.8%; -32.0, 10/10). On pressure attempts: prot passes (-23.0, 10/10), heal passes (-36.0,
  10/10), Deep Wound left passes (-23.0, 10/10).
### Full run at `bundle-4` 97bac17 (2026-11-27, Opus; stages 1 to 4)
- Made at 97bac17; `bundle-4` was at f2b8796 by the end, so prot and heal here are read before R-796, R-797 and R-802.
  Outputs: `pressure_cases.json`, `attempts_cases.json`, `execution_cases.json` (bundle-4 3dca405, data only);
  main's `execution_rows.json` (the three games as before: Men v Crew, RACK v hdm, Men v NwAy; engine 97bac17).
- What stopped: the first try hung (a worker killed for memory); run again with one worker, 38 min. `cases.py attempts`
  ended with an error by design (R-460): `FAULT_KINDS` names prot, heal and interrupt, and the test passes only two.
- Plays: 564 matches, no errors; 33,089 plays, identical to a full run of 7d1f0ab made beside it (none changed, gone or
  new). Key: 323 Classic rows pass; 6 history rows no longer hold (reported, block nothing). Truths: 15 of 15 hold.
- The three checked kinds on unseen matches (section G; killed less expected, points, 90% range, groups right):
  prot passes (taken 9,277 at 19.4% killed, missed 3,634 at 45.8%; -23.7, -25.4 to -22.3, 10/10; was -10.9);
  heal passes (8,731 at 18.2%, 2,084 at 58.5%; -40.8, -42.9 to -38.6, 10/10; was -43.0);
  interrupt on a spike skill FAILS (taken 158 at 25.3%, missed 7,418 at 27.5%; -6.1, -11.1 to -0.1, 6/10; on the
  11-25 run -17.8, 8/9 with 36 taken). The spike pool is now 17,061 (hurt bursts in, R-780) against 5,317.
  Strip fails (+0.1, 6/10; ruled a fault by R-744 whatever the check); pressure on their monks fails (-1.1, 5/10).
- Pressure line (`cases.py pressure`): the rule gives 150 health, kept 1 s, 1 landed (5,521 attempts, 35.3% die within
  8 s, 51.9% of the 4,567 deaths with no spike held); at his line, 225, 1 s, 90: 9,234 attempts, 21.9%, 56.4%. A spike
  kills 33.2% (17,061).
- The new kinds, read once by Opus with a scratch script on the same yardstick (`cases._x3_expected`, `_x3_diff`,
  `_x3_word`; not the engine's test, which has none for them): pact kills out of "killed" (12 attempts) changes
  nothing (prot -23.7, heal -40.8, interrupt -6.0, fails). Stance up on the target fails (282 with, 24.1% against
  33.4%; +1.8, 5/10). A spike into a block or immunity reads backwards (2,658; +2.2, 2/10). Deep Wound on him in time,
  against carried and not on him, fails (-1.0, 4/10). An attacker on another player reads backwards (3,790; +4.7,
  0/10). Deep Wound left with a removal ready, against Deep Wound on him and no removal missed, passes (1,412 at 53.5%
  against 3,389 at 27.9%; -31.7, 10/10). On pressure attempts (16,449): prot passes (-17.9, 10/10), heal passes
  (-29.4, 10/10), Deep Wound left passes (-20.0, 10/10).
- Counted, no test (ruled kinds or context): triggers 4,938 (Bull's Strike 2,087, Empathy 1,087, Shame 647, Daze left
  507, Harrier's 355, Backfire 182, Diversion 72, Clumsiness 1); balled 10,393 (nearby 5,454, adjacent 4,893, in the
  area 46; Energy Surge 4,100, a scythe 3,741, Lamentation 1,310); casts caught 17,699. R-782: question 3 is asked of
  11,598 plays (`asks_q3`); 6,139 of them made no kill attempt, neither spike nor pressure (in 519 matches).

