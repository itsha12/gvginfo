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

## The match report (the output, R-897)
- The page: `#/report/<match id>` (`assets/js/pages/report.js`), opened from Recent matches and a guild's results;
  one file a counted match on the `reports` branch, made by `tools/report/export.py` after a full run. The clean view
  prints the PDF. The spec: the Docs artifact "GvG Info: match report spec".
- His points of 2 December (a clearer report, two rounds), on main: a card reads the situation (lead), Decision (the only
  bold), the split, Win chance, "In other matches" (the team's own answer's average in similar spots, the best answer when
  another, and in plain words whether the gap is real; the held-out test said shortly), Result (a split's trade folded in as
  "On the split" and "Elsewhere"), then the details (flag situation, pit, morale, main fight). An answer row only on a
  push. No base res row on a card. The opening: each team on its own line, the chance at 0:00 and 1:00. A window's
  deaths folded, counts in the title. The five round 1 reports exported again with Sentences' f762917a (run 46787884693).
  Less repetition (2 December, report-clearer-2): an account's "Deaths:" result line goes when the folded window gives
  the same counts (as on flag cards); the folded title names the card's team first; "Elsewhere" says each team's losses
  in full and stops before the match's end and boosts (both in the result already). His 13 points checked on the five
  live reports: all of the page's share done; the words of "is defended by" and "X flagging on Y" are Sentences'.
- His changes from MBP v Crew (2 December, report-clearer-3): a card's title is what happens with its kind ("Flag: Crew's
  Mesmer sets off for a flag (single run)."; a split's head without "sent against X"), the kind of call, who decides and
  the swing muted beside it; "In other matches" as "MBP's decision (...): +4.7 WP on average (60 cases)" then "No clear
  better option. A runner out by 15 s: +8.7 WP (60 cases) [within margin]." or "Clear better option. ..."; morale at
  the window's start and end ("MBP 0% → MBP 0%", a line a team; the exporter reads the end from the replay's own record,
  `morale_end` on a flag card, `morale` [start, end] on an account, checked equal to the cards' start values 80 of 80);
  the details folded as "Additional context" (a split: the split, morale, pit, main fight; a flag card: flag situation,
  main fight, morale; a push: flag situation, morale, pit, main fight). The title keeps the marked text, so no mark is
  reworded by it. Decided by Claude: "MBP's decision (…)" without his semicolon before the bracket.
- His point 5 (b) (2 December, report-clearer-4): the held-out line is off the cards; the report's foot says once,
  under 'Is "In other matches" advice?', one line a kind of moment in the report (a split of one player ... four or
  more, from each split's `tested` line: "holds as advice" with its gain, or "a description only"), and a flag run as
  a description only, since the report files carry no held-out test for flag cards. The old foot sentence ("readings,
  not advice") is gone. A per-kind sentence from Sentences replaces the page's words once the files carry one.
- Marking (`assets/js/pages/report-marks.js`, his formats, 2026-11-30): a decision (a flag moment, each Other moments
  line) is graded as on the Game review (Classic, Visible, Weak, No decision, Repeat; then Correct, Partly, Incorrect
  with what is off); a death as on the Execution view (Correct, Partly, Incorrect with what is off), optional and left
  out of the rows not marked yet (his word). Moments left out and a note on the match at the foot. Saved to
  `data/model/report_marks.json`; a moment reworded since his mark is flagged and starts clean, the old mark kept.
- The exporter: `export.py <engine checkout> <plays file> <winchance file> <reports checkout>` (one price, the
  stand-in's, R-904: no `--prices model`). No Python on this computer: run it on GitHub with the workflow "Export match
  reports" (`.github/workflows/export-reports.yml`, on the branch `round1-export` and on main): it downloads the Train
  batch's `families` artifact, runs `cases.py winchance` and the exporter with the engine at the batch's finish commit
  (the run's own commit lacks the batch's `counted.json`), and commits to `reports`. `gh run download` from this
  computer fetches the artifact too (171 MB). A batch that is not a trial keeps `families` one day: round 1's batch's
  plays file is kept on the branch `plays` (`46674645824/`, two parts and its sha256, byte for byte the artifact's), which
  the workflow reads when the artifact is gone. Keep a later batch's there the same way before its day is out.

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

## Log
- Moved to `docs/opus/archive.md` (2026-12-01, to keep this file short): new entries go at the top of its Log.
