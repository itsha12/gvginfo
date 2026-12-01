# Opus's work alongside Fable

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
- **His answers of 2026-11-30, 22:25, on 3.8 (the first-minute errands), to file as the next rulings, worked into
  `docs/opus/execution-round2-draft.md` 3.8:** (1) the vine seed is one decision of the opening with four answers
  (kept home, own circle, their circle, later); a split through a vine is read as the split it is. (2) Both costs are
  said as figures beside the decision's price: the enemy's entries over a team's own vine, and the carrier's time away
  from the stand at the start. (3) A vine stays up for the whole match; either team can pick up (steal) either seed;
  a dropped seed knocks down as the wiki says but is not used as a weapon in GvG (no reading built). (4) The obelisk:
  Fun v hook's 0:58, 2:30 and 3:45 are drops and pickups, not caps (hook caps the tower at 4:05); in MBP v Dz the cap
  is Dz's at 0:40 (his correction of 22:31), and True's at 1:27, not 0:32 and 1:18; holding the obelisk does the wiki's extra damage. So 2 caps in 80 counted matches,
  a line with no price or verdict. **A check for you (R-452):** `moments.py`'s `other_stand` ends a flag's life "back
  from the hall's other flag stand" on a put-down near the obelisk, which likely reads Fun's three drops as caps; the
  cap is a put-down there followed by a flag at a spawn with no pickup between (3.8, step 0). Say how many plays it
  moves. For your pages: REDESIGN.md's "no capture there in 40 replays" is now 2 caps in 80; notes 39's middle third
  of the Bridge area reads a player on base B's circle as on its bridge (its middle 155 from the circle); a team can
  take its own seed to the enemy's circle (12 of 41 early caps), and either team can steal either seed. PLAN.md 12's
  errand row: round 2 for Druid's Isle and Isle of Meditation. Then your check of 3.8 against the data (R-924).
- **His word of 2026-11-30, 22:32, to file as the next ruling:** every moment the report still tells as one line becomes
  an account laid out as a decision card (flag situation, main fight, morale, base res, decision, the other team's
  answer, result 180 s on, win chance; alternatives where a family reads similar spots), on a round's list: the
  numbers moments (R-557: no family, so no alternatives), a team held in its base (R-621: the same; amends its "one
  line, no account" row of PLAN.md 12), the boost (no grid row yet: add one) and the base res (already round 2,
  Sentences). Opus's proposal: base res stays in round 2; numbers, held in base and the boost on round 3's list
  (Sentences lane, `cases.accounts` extended), his to move into round 2. And at his word: a push on a flagger keeps no
  alternatives for now (no similar spots read for it). The Report lane lays each new account out as `report-by-team`
  does for splits and pushes (`acctCard`).

## Queued for Opus (newest last; Opus clears a line when done)
- Round 1's checkpoint: read the trial and the Train batch; the exporter run on its plays; propose the five games
  (different halls, a split build among them, one decided at 28:00; he swaps any, PLAN.md 9, question 6); the
  readability test on `knowledge/model.md`.
- Round 2: the match report's team and view toggles (`report-by-team` 0e487ef, rebuilt on round 1's report at his word of 22:16: line-ups always shown, both teams side by side in key moments too, cycles in time order, accounts laid out as the flag cards are; his word 2026-11-30 22:06: the team report folded into the match report; Team 1, Team 2, Both; 2-minute cycles, Key moments): his approval to merge, and export.py to write each match's `cycles` (the tallies) and round 2's entries into the report file once round 2's records exist (until then the page reads `assets/proto/team-report/<id>.json`, one match). `team-report-proto` is superseded (his to delete). At round 1's Train
  batch: the grid's questions (1) and (2), with the five reports.

## The match report (the output, R-897)
- The page: `#/report/<match id>` (`assets/js/pages/report.js`), opened from Recent matches and a guild's results;
  one file a counted match on the `reports` branch, made by `tools/report/export.py` after a full run. The clean view
  prints the PDF. The spec: the Docs artifact "GvG Info: match report spec".
- Marking (`assets/js/pages/report-marks.js`, his formats, 2026-11-30): a decision (a flag moment, each Other moments
  line) is graded as on the Game review (Classic, Visible, Weak, No decision, Repeat; then Correct, Partly, Incorrect
  with what is off); a death as on the Execution view (Correct, Partly, Incorrect with what is off), optional and left
  out of the rows not marked yet (his word). Moments left out and a note on the match at the foot. Saved to
  `data/model/report_marks.json`; a moment reworded since his mark is flagged and starts clean, the old mark kept.
- The exporter: `export.py <engine checkout> <plays file> <winchance file> <reports checkout>` (one price, the
  stand-in's, R-904: no `--prices model`). The win chance file is on `trial-output` (`winchance.json.gz`). The plays
  file is the Train batch artifact (`families`), which a chat cannot fetch (the storage host is not allowed): either
  `moments.py all` at that commit in the chat (now on 2 cores about 25 min) or Denning downloads it.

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

## How Opus reads a trial (his "Trial" = yes or "new readings" run of the Train batch)
- The families are four jobs (R-902, R-905): `read` (sixteen machines), `plays` (the gates' words), `reports` (six),
  `families` (the record, the artifact). `gh run view <id> --log --job <job>`; `git fetch --depth 1 origin
  trial-output:refs/remotes/origin/trial-output` and `git archive` it to a scratch folder. `steps.tsv` (every step 0),
  `logs/key.txt` (Classic rows), `logs/truths.txt`, `logs/digest.txt` (no match differs, unless "new readings"),
  `differ.txt` (what moved in the reports). One price is reported, the stand-in's (R-904).
- `site/flag_cards.json` and `site/execution_rows.json` to main's `data/model/` only when a round's merge lands (say
  how many of his marked cards ask to be marked again); `winchance.json.gz` is the exporter's input.
- Report under "Run reports".
- A stored replay counts only once a Train batch has taken it in (`data/model/counted.json`, R-901): a trial reads the
  counted matches alone; the Train batch with "add batch" = yes adds the fetched ones.

## Run reports (newest only; the older ones are in `docs/opus/archive.md`)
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
## Starting a chat
- Opus: HANDOFF's own starter message, naming the Report and Background lanes; then this file.
- Fable: HANDOFF's own starter message, unchanged (CLAUDE.md sends it to "For Fable" here).

## Log
- Moved to `docs/opus/archive.md` (2026-12-01, to keep this file short): new entries go at the top of its Log.
