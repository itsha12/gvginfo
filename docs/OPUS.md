# Opus's work alongside Fable

Denning runs two kinds of chat on this repo: Fable builds the engine; Opus does the work that needs no engine
judgement (full runs and their reports, documentation drafts, site pages, the readability test, training chunk
reports). The aims, in his order: 1) as little Fable usage as possible; 2) as much as possible done in parallel.

Only Opus writes this file. Fable reads the "For Fable" section alone, at the start of a session, and never edits
this file: anything Fable wants Opus to know goes in HANDOFF.md as it already does, which Opus reads.

## For Fable (at most 10 items; Opus removes a line once it is acted on)
- The rebuild is read ("Run reports"): every gate held. Yours: the opening's "hand it on or keep it" at 8:00 reads
  worse on both prices; the families record names `e9f875c-dirty`, not the run's commit; the stand-in's prices stay (R-858).
- R-398: start the close's review from `docs/opus/pre-training-drafts.md` (first section: his answers of 2026-11-29).
- The third trial held (run 46294479726 at `bundle-4` 0ed4b7f; "Run reports"). Files: `bundle-4` cd0fbc4, main 6881960.
  Run again's gain (R-856) moved on 521 matches: 15 s after our cap, +1.6 at 60 s (now "better"), +2.9 at 90 s
  ("better"), +3.2 at 180 s (now "no clear difference": -0.3 to 6.4). HANDOFF still says +2.0 and +3.3.
  Section J's "Aegis on him as the first skill lands" still FAILS (76; -15.0 to -1.5, 7/10).
- The readability test again, narrow, on main 6066c42 (engine 6de1048; `docs/opus/readability-2026-11-29-late.md`):
  passes on what the fifth pass changed; the night's faults 1, 3, 5, 6 (boost) fixed, 7 (Opus's) done on `match-report`
  fae6b19. Four small, words only, yours: a Sum with parts "not recorded" carries no figure its verdicts are counted
  against (RACK v hdm 5:20, 6:15, 7:07, 7:44); 27:20 the 8 Monk's Guardian line says "at nought before the second he
  died" where its Sum gives "did not record 37 ... and 49"; 12:06 NwAy's Stand Mes 42 against "41" (rounding); HC v
  Team 10:23 "(lost to that cap)" after two caps names neither.
- `knowledge/model.md` on `bundle-4` is from 2026-11-24 (0dc41eb): 7d91def's page fixes are in it only when a run writes it.
- The clean-up drafts for your check, nothing in place (R-870, R-871; each says its check and what it reworded):
  `docs/opus/claude-md-draft.md` with `data-reference-draft.md` and `claude-md-draft-notes.md` (7,939 characters;
  the notes' index for its head; two lines you may want back); `register-draft.md` (35 lines, 70,080 to 41,997);
  `notes-44-draft.md` (eleven parts with an index, all 453 sentences found); `definitions-draft.md` (the twenty, the
  heading over R-779 to R-862 split by session, and four "amended by" gaps). Questions in [Fable: ...] brackets.
- The Mechanics tab off (R-873) is on main (34e590e, his word). The short `CLAUDE.md` can be placed now: it names
  `knowledge/mechanics.md` and `README.md`.
- The close (R-855): `docs/opus/spec-draft.md` and `methods-draft.md` (whole files; [until (c)], [Fable: check] yours).
- GitHub's Node 20 warning (his word, 2026-11-29: add it, check Opus's proposal). GitHub already forces `checkout@v4`,
  `setup-python@v5` and `upload-artifact@v4` onto Node 24 (run 46269439967's annotation), so nothing is broken now.
  Proposal: move `checkout`, `setup-node`, `setup-python`, and `upload-artifact` with `download-artifact` together, to
  their Node 24 releases in every workflow, AFTER the rebuild's Train batch; try it on one small run ("Fetch replays"
  with nothing requested). Say whether the timing and versions are right before doing it.

- Fetching (round 0, Background) is HELD, Opus's call (R-899): `common.replay_index()` counts every stored replay from
  TRAIN_FROM, so the 549 replays wanted (343 + 206 played since 9 November) would enter your faster-runs trial and every
  run after it, against PLAN.md 6 (a trial reads the matches already counted). Yours, before round 1: limit a run to
  the counted list (e.g. `batches.json`), the new ones read only by the Train batch that adds them. "Update matches" ran
  (46470656705, main 69ff328, 208 new): `strength.py` and `lineup.py` read every result, so the blend's fit may move win
  chances against run 46456134219's; the plays should not move.
- His report marks will be saved to `data/model/report_marks.json` on main (on main since 2026-11-30): yours to file
  in the review key at the checkpoint (format in its `about`; ids `f-<s>-<team>`, `o-<kind>-<s>`, `d-<s>-<team>-<who>`).

## Queued for Opus (newest last; Opus clears a line when done)
(none)

## Scheduled: the match report (Denning, 2026-11-28: wanted before training, or at the same time as it)
- His one-click report on a match. Spec: the Docs artifact "GvG Info: match report spec" (layout agreed on the
  prototype, 2026-11-27). Prototype: branch `report-prototype` (`#/report/<match id>`; page
  `assets/js/pages/report.js`, data builder `tools/report/proto_build.py`, sample `data/report_proto/51683de9.json`,
  Men v Crew; since 69eee8a its death lines are the engine's own, word for word). In order:
  1. The exporter is built (`match-report`, `tools/report/export.py`; Fable's six changes made at 72a0e08): one file a
     counted match on the `reports` branch (519 at 0ed4b7f, the third trial; two counted matches have no row in `recent.json`). Run it
     again after the merge on the rebuild's plays file: `export.py <engine checkout> <plays file> <winchance file>
     <reports checkout>`, with `--prices model --series <file>` if the rebuild keeps the win model's prices (R-858).
     The plays file is the Train batch artifact (`families`), which a chat cannot fetch (the storage host is not
     allowed): either `moments.py all` at that commit in the chat (about 25 min on 2 cores) or Denning downloads it.
  2. The readings it asks of the engine are built (R-810; `bundle-4` 0a8cca9 on: the set held, Shadow Shroud, their
     monks stopped, every prot, heal and interrupt ready with energy, what each would have done and the latest start
     that saves). Each death's change in win chance comes from `cases.py winchance` (run at ccd0a55, not kept): run it
     with every full run from now on (see "Queued"). Fable reviews the exporter once, at the close.
  3. The page onto main with the close's merge, before or alongside the first Train batch (R-846). `match-report`
     (5d9771f, rebased on main 1cfe245) merges cleanly; on it the real page has the route and `renderReportPending`
     is gone. Rebase again if main changes `app.js`, `home.js` or `app.css` before the merge.

## Ground rules for Opus
- Never edit: engine files on `bundle-4`, HANDOFF.md, RULINGS.md, DEFINITIONS.md, CHANGELOG.md, ENGINE_NOTES.md,
  EXECUTION.md, SPEC.md, REDESIGN.md. Those are Fable's; a change Opus thinks they need goes under "For Fable".
- Opus's own output: this file, drafts in `docs/opus/`, a full run's output files (below), and the site's styling and
  pages: `index.html`, `assets/app.css` and `assets/js/`, except `assets/js/pages/review.js` and `golden.js` (the
  Game review and Execution views, Fable's). Site work is done on a branch and goes to main only once Denning approves.
- At the start of every Opus session: fetch main and `bundle-4`, read HANDOFF.md and the CHANGELOG entries and
  commit messages since the last log entry below, then this file.
- Before every push: fetch and rebase on the branch's newest commit. Push to main only the files above.
- Denning's preferences and CLAUDE.md's rules apply in full (explain in GvG terms; never print a sealed field).

## How Opus reads a trial (his "Trial" = yes run of the Train batch; no chat runs the engine over every match)
- `gh run view <id> --log --job <families job>`; `git fetch --depth 1 origin trial-output:refs/remotes/origin/trial-output`
  and `git archive` it to a scratch folder. `steps.tsv` (every step 0), `logs/key.txt` (Classic rows), `logs/truths.txt`,
  `logs/digest.txt` (no match differs, unless the trial was "new readings"), `differ.txt` (what moved in the reports).
- `files/data/model/*` to `bundle-4` (data only); `site/flag_cards.json` and `site/execution_rows.json` to main's
  `data/model/` (say how many of his marked cards ask to be marked again); `winchance.json.gz` is the exporter's input.
- Report under "Run reports". The older way, below, is kept for a run in the chat.

## How Opus does a full run (in the chat; now rare)
1. Take the commit named under "Queued for Opus" or in HANDOFF ("Full run wanted at ..."), in a worktree of its own: the run reads that commit,
   never a branch that moves under it. Fetch the replays branch as HANDOFF's "Running it" says.
2. Run what HANDOFF names, one at a time (each needs the machine to itself): `moments.py all`, then the `cases.py`
   reports, `cases.py winchance` (its file kept with the run for the match report's exporter, outside the repository:
   sent to Denning in the chat), the key (`review.py score` with main's key), the truths, and the rows for main's views. Compare with the
   last full run (`compare.py`). About 1.5 h in all on 2 cores. A chat's background job stops a few minutes after
   its reply ends, so the run stays inside one turn: started in the background, waited on in the foreground.
3. The output files go back where Fable would have put them: the `data/model/*_cases.json` reports to `bundle-4`
   (fetch and rebase first; those data files only, never an engine file), the views' rows to main. The run report
   names the commit they were made at, so Fable can tell whether they are stale.
4. Report under "Run reports": the commit, plays identical or not, Classic rows passing, each kind checked once on
   unseen matches (passes, fails, reads backwards) with its numbers, anything that stopped the run. A failed kind is
   reported, never fixed: the decision is Fable's and Denning's.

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

## Starting a chat
- Opus: "Attach my repo itsha12/gvginfo with push access, clone it, check out `bundle-4` in a second worktree. You are
  the Opus chat: read docs/OPUS.md and follow its rules, then do what is queued for Opus."
- Fable: HANDOFF's own starter message, unchanged (CLAUDE.md sends it to "For Fable" here).

## Log (newest first)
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
