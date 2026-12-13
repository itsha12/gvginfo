# Engine notes archive: section 37, Bundle 4 on its branch (history; merged into main 2026-11-30, R-892)

- Redesign step 2 (bundle 4) is built on the branch `bundle-4`, never on main piecemeal (R-322): `hallmap.py` (zones
  and walked distances from the labelled halls), `moments.py` (departures, triggers, scenarios, calls) and
  `tools/golden/golden.py` (pick, score) live there until the bundle lands. Golden moments (R-303): Denning labels
  them on Model > Golden moments (`data/model/golden_moments.json`, on main). That file holds only what he wrote;
  never decode or print a moment's `sealed` field in a chat.
  Also on the branch: `story.py <report id> [from] [to]` prints the story so far (R-341: the engine reads a match as
  Denning's notes do: flag forms, every fight with its place and numbers, deaths against the base res, NPCs), and
  `tools/maps/draft_greater_stand.py` drafts each hall's "Greater stand area" (R-334, R-342) into `data/maps/draft/`.
  The golden page (R-354) shows the engine's story of each game (`data/model/golden_stories.json`, from
  `tools/golden/golden.py stories`); he ticks the lines that are wrong with his reason and adds notes or corrections
  (`label.story.wrong`, `label.notes`). The 13 notes marked `blind_note` were written before he saw any story: after
  every change to `story.py`, regenerate the stories and compare them with those notes yourself (the blind check).
  His marks keep the text of the line they were made on.
  The record is the work, not the description (R-362): `Moments.attempts()` (one record a split attempt or main team
  push, R-357, R-358, R-363, R-364), `caught()` (R-359), `flags_record()` (R-360), `main_team()` (R-335, R-355) and
  `common.flux_at` (R-356) hold what the engine keeps; `moments.py <report id> splits|flags` prints them, and `story.py`
  prints its split, push and cap lines from them, never from a second reading. Lessons from his marks, notes or
  commentary go into these records first. The words of R-373 and R-375 to R-378 are records too: `flag_pushes()`
  (pushing the flagger, R-371), the flag route, door, hold and boost distance in `flags_record()`, `flag_lead()` and
  `lead_at()` (the flag tally, R-408: the stand counts as one flag; bands at 0.35, 0.8, 1.3 and 1.7), `pregame()`,
  `standoffs()` (the disengage, R-405, framed on OG v hdm, R-411, in place of posture: main teams standing off with
  little or no damage traded are not a fight), `timing()` (the four choices of R-377, the held flag of R-400 and
  R-407), `onto_flag` on a main team push (R-401), `monk_counts()` and `on_lord()` (R-378); their thresholds in
  `common.py` are confirmed (R-404, R-406). What the flag readings are for is R-412. To see what a looser or tighter threshold would do,
  use `tools/golden/thresholds.py sweep` (it sets `GVG_TRY`; never set that in a training run). From the gate review
  (R-416, R-417): `way_out()` (a team going out of its base by a door), and in `attempts()` who set out together,
  where a split fell back to, a main team that went home for a split, and swaps in the answer; a push on a flagger
  counts from 4 s when he reaches his team with the pushers still on him (R-418).
  The line-up is the measure of the reading (R-368 to R-397): timestamped commentary and comms filed as paraphrased
  statements in `data/lineup/` (never transcripts), checked against the story by `tools/golden/lineup.py` on the
  branch. The four games in `data/lineup/held/` were the held-out check: Denning reviewed their misses
  once (R-416), the reading gate passed, and they are spent (building games from here, R-417). The line-up only checks that what was said is
  in the story, so run `tools/golden/thresholds.py` beside every rescore to see what a change did to the records over
  all matches. The gates and the build order are in `docs/REDESIGN.md` ("Tests", "Build plan from here").
  The decision moments are read from the records (stage B: `run_starts()`, `attempts()`, the numbers in each main
  team's fight, `verbs()`); the decision gate is `tools/golden/golden.py gate --data <main>/data/lineup` (part one
  against `data/model/golden_key.json`, Claude's reading of his golden notes, R-341, which he corrects; part two the
  comms calls of the line-up).
  Stage D (depth) on the branch so far: every moment carries the shape of its call (`shape()`, R-297: who as properties,
  which way, when, with `gained_elsewhere()` for the timing rule of R-321) and what followed (`consequence()`, R-294 and
  R-412: hard results over the whole map at 90 and 180 s, the flag lead set beside the numbers meanwhile). The jobs are in
  `jobs.py` (R-423 to R-449, Denning's own table: read those rulings before changing a job or a test): a call is an
  allocation of plays (flag, push flagger, flagger pushed, split from both sides with collapse and full collapse apart,
  numbers, boost, pinned, base res, lord), each with its job, its test, its own clock (to the event that ends it, never a
  fixed 90 s) and what it cost kept beside it; a test covers only what the players of the play control. Whether a job was
  met is a result, never a verdict on the call (similar cases) or on execution. A split is read phase by phase from
  when it reaches a defender or their base (R-438 to R-449, his review of the first cases: read them before touching
  `split_plays`); flags carried by a player with Shadow of Haste are set aside (`soh`). `moments.py all <file>` then `jobs.py
  summary <file>`, `moments.py after|runner <file>`; `jobs.py <report id>` prints a match's plays. Thresholds marked
  "Claude's draft" in `common.py` are his to confirm.
- **The close, begun 2026-11-28 (R-855: Fable's part in the chat of the last bundled change). The query tool rewired (R-845; `bundle-4` 5db24a4).**
  `ask.py <report id> <m:ss> [team] [--plays <plays file>] [--within N]` reads the new engine alone (it no longer imports `tq`, `usual`,
  `advice` or `decisions`): the position at that second (`Moments._state`), every play that covers the moment or starts within N s of it with
  its job and tests (`jobs.plays`), every death in those seconds in the match report's wording and every failed spike with a ruled miss or
  its good play (`execution.deaths`, `fails`), and with `--plays` the card of the nearest flag or boost decision with its nearest cases
  (`cases.case`: the similar cases need a full run's plays file). A report module: no reading moves. The form with no match waits for
  family 4.
- **The rest of Fable's part of the close, built 2026-11-28, night (R-857, R-858; `bundle-4` f563834).** Nothing in it changes a reading of `bundle-4`
  (R-322: the engine as run at 04310c3 is what lands): `cases.py` and `learning.py` are report modules, `families.sh` is outside the engine folder, and the
  measurement key is the same before and after (7cd7dbb657bc).
  **(a) Side by side for the one rebuild** (R-323). The rebuild is the Train batch workflow on the same 506 matches (`add_batch` no), started by him after
  the merge. `tools/golden/families.sh` holds the new job's commands in one file, so a chat runs exactly what GitHub runs:
  `families.sh run <work dir> <out dir> <review key> [workers]` is `moments.py all`, then the gates (no match stops with an error; no Classic row of the
  review key fails; no approved truth fails; the plays agree with `data/model/plays_digest.json`), then the seventeen `cases.py` reports (ladder before
  test, R-545; execution last), their files under the names they have always had, and `families_run.json` (what ran, the gates, each step's seconds and
  memory). A failing gate does not stop the reports (they are the evidence); the script then ends with an error (R-460). Each step's words are kept
  (`<work dir>/logs/`). Switches for a chat: `FAMILIES_KEEP_PLAYS=1` (gates and reports again on a plays file already read), `FAMILIES_DEV=1` (the
  development set), `FAMILIES_PARALLEL=1` (execution beside the other reports: each report holds 3.5 GB, so 16 GB is needed).
  The workflow (`train-batch.yml`): the job `families` beside the shards (it reads main's review key with `git show origin/main:`, since the key is
  written on main only); `prepare` also writes the win model's series (b) as the artifact `winmodel-series`; `families_model` (after both) runs
  `families.sh model`; `finish` needs all three, applies the two patches of family files and writes the section. A failing gate fails `families`, so
  `finish` does not run and nothing is committed. **The trial** (R-857): the input `trial` = yes with "Use workflow from" set to the branch runs `families`
  alone (`fetch` is skipped, and with it every job that needs it; `families` runs on `!cancelled()`): no replay fetched, no batch added, nothing committed;
  the logs, the files that differ from the branch's and the section go to the artifact `families` (kept 7 days) and to the run's summary. What the trial is
  for: whether GitHub's machines read the same plays as the chat (the digest), whether the report files come out the same there, and how long it takes.
  The section, "The new families beside the old kinds" (`learning.s_families`, after the goal test; `learning.py families` prints it alone, `--strict`
  stops on a missing file as `finish` does): the run's gates; each family's held-out advice test from the report files (flag 16 tests, numbers 12, the
  answer to a split 12, the main fight while a split is out 12, the opening 8), with the test on the 60 s before said where it is not level, and beside
  each the same test on the win model's prices where `data/model/prices_model/` holds them; the tally of both; and the old kinds' goal test of this run
  beside their reading before (`data/model/advice_test_before.json`: main's `advice_test.json` of batch 17, 6 of 13 clear), a backwards reading named as
  one. It reads files only: no fit, no replay. The old engine's measurement modules are in the cache key and `bundle-4` changed files in that folder, so the
  rebuild is a full one (hours): that is the comparison R-323 asks for (do the old kinds read as before on the new code).
  **(b) The win model's prices beside the stand-in** (R-858). `cases.py` priced a decision at six places with the same four lines; they are one function
  now (`priced`: the chance at the decision, its change at each second read, the 60 s before). `cases.py winmodel-series <out.json.gz>` writes every
  trained match's held-out chance, both teams, every 5 s, calibrated by minute (the model fitted without the match's group, one pass a match; 506 matches
  are 164,600 readings and 320 KB; five minutes for the ten fits). With `--prices model [--series <file>]` a decision's chance is read from that file at
  the model's last reading at or before its second (as `usual.wp_change` reads it), in place of `chance(beta, position(...))`. The second comes from the
  position's own records (`_second`: the record 60 s before ends on it, a record after it that the match did not cut short started on it; they must agree,
  R-460); a boost play carries no record before, so it gives its own `t0` (the same second on all 299 boost plays of the development set where the record
  holds it). The cases, their skips and the hard results are the same either way: only the price differs. A match with no held-out model keeps the
  stand-in, and every run says how many positions that is (about one in six). That is 93 of the 564 counted matches, not 58: the new code fits the win
  model on 471 of the 506 trained matches (`integrity.usable`: the 35 henchman games among them are out of training, R-477), so 564 - 471 are counted
  and not learned from. It also means the rebuild reads the old kinds on 471 matches where "before" read them on 506: a change in an old kind's
  reading can come from those 35 games leaving as well as from the new code (said to him when the rebuild is read). The price of one more death at a position
  (the base res; `winchance`, the match report's line) is a position that never happened: it stays the stand-in's. On the win model's prices the workflow
  reads the five families with a held-out test only (test, numbers, main-fight, splits, opening), to `data/model/prices_model/`.
  **Tried in the chat (2026-11-28, night).** Without the flag, old file against new: twelve priced reports byte for byte the same on the development set.
  The clock: the stand-in's own line fed back as a series gives the stand-in's chance at the decision (correlation 0.996, 1.1 points apart on average, the
  line being kept every 10 s). The series from main's cache (the old code's models: the plumbing only) agrees with `WPModel.explain` on 300 readings of 12
  matches. The script on every counted match: 564 matches, no errors, 33,106 plays, 323 Classic rows pass, 15 truths hold, the digest the same on all 564;
  all seventeen report files byte for byte those of 130e76f; 84 minutes on 2 cores (`moments.py all` 30, the gates 1, sixteen reports 26 of which
  pressure 10, execution 27). `families.sh model` on that plays file with main's series: all five run. On those prices (old code's models: not the
  rebuild's reading, and nothing is kept in the repository) the sixty tests read 8 better, 33 no clear difference, 4 worse, 15 too few, against the
  stand-in's 14, 32, 0, 14: by the adoption line the stand-in would stay. The four that read worse: their run answered at 15 s (60 s on) and at 30 s
  (180 s on), and up at the main fight with their split in our base (90 and 180 s on). To look into only if the rebuild shows the same.
  **(c) The old kinds retired**, only after the rebuild is read with him: `decisions.py`, `usual.py`, `advice.py`, `tq.py` and their sections
  of `learning.py` (`s_usual`, `s_tqs`; `learning.py` imports `tq.py`), the workflow's `tqs` and `blind` inputs and its blind test step, and
  the data files of R-398 item 3. `decisions.py` and `usual.py` are in the measurement key: the first Train batch after the retirement
  rebuilds the prepared data once more (it is the next batch of new matches, so nothing is run twice for it). With them goes the stand-in or the win
  model's prices, whichever the rebuild does not keep, and the section's side-by-side form.
  **Faster runs (R-872; ruled 2026-11-29: after the rebuild's Train batch, nothing built).** From GitHub's own records: the second trial 49
  minutes (`moments.py all` 21, the execution report 24, the pressure report 8); main's last Train batch (9 November) 65 (the main report part
  24, the held-out models 17, the node models 16, fetching replays 9, the blind test round 6). The parts, each tried on a Trial = yes run
  whose plays digest must be the same on every match as the run before it: `moments.py all` in shards on several machines (21 to about 5);
  the execution report by match, in parallel (24 to perhaps 6 to 8: to be looked into first); a match's reading kept between runs when no
  measurement module changed (a change to a report's words reads every match again today); the held-out models on ten machines, one for each
  of `cache.FOLDS` (17 to about 3); the blind test step and the old report parts go at (c). Estimates, not measurements: a trial of 15 to 20
  minutes, a Train batch of 25 to 30. After the Node 24 actions (one small run first), so that two workflow changes are never tried at once.
  **Order from here**: he starts the trial (R-857); Opus drafts SPEC and METHODS and runs the readability test; his list of R-398; the merge at his
  explicit word; he starts the Train batch; the report read with him; (c).
  **The trial read (2026-11-28, night; run 46221885494 at f563834, GitHub's machine, 4 cores).** 42 minutes (`moments.py all` 20, execution 19 beside
  the other reports, pressure 8). 564 matches, no errors, 33,106 plays; 323 Classic rows pass; 15 truths hold; the plays agree with the digest in all 564
  matches. Twelve of the seventeen report files differ from the branch's, line for line (energy, execution, flag cases, handoff, held, main fight,
  numbers, opening, pushes, base res, split at all, splits; the ladder, excuse, positions, pressure and attempts are the same): same libraries and
  Python as the chat, and every figure the log prints agrees with the branch's files to the printed decimal, so the reading is another machine's
  arithmetic in the far digits of the fractions; but the files themselves (the artifact) could not be fetched from the chat (its network rule), so
  that is not yet measured. `tools/golden/reports_differ.py` (new) measures it: for each file, words, verdicts, whole numbers and fractions that differ
  by more than a millionth of their size apart from fractions that differ beyond it; the trial now prints it in its log and summary (75dffe9).
  If the next trial shows far digits only, the Train batch's own files are simply GitHub's and nothing is to do.
  Measured the next day (2026-11-29: the storage host allowed, the artifact fetched): every difference is in the far digits of a fraction (964 to
  7,665 fractions a file, the largest 1.1e-10 of its value; one of 1.3e-6 on a value near nought); no word, count or printed figure differs. Settled.
  **The removed pages kept off (5752832).** `.github/workflows/pages_off.py` removes the seven knowledge pages taken off main at 5c27091 (and their
  index lines) just before the Train batch and the Discovery workflow commit: no engine file changes, `knowledge/model.md` stays, the data files behind
  the pages are untouched. Tried on the branch's pages, on main as it is and on main after the engine writes them again: main's folder each time, byte
  for byte. The learning report's words still name three of those pages (`learning.py`, with the old kinds: they go at (c)).
  **The merge on paper (`git merge-tree`, main 85ee2ee with `bundle-4`).** One conflict only, `CLAUDE.md` (main's is the one to keep); `knowledge/`,
  `docs/` and the site come out as main's.

  **The last bundled change before the merge (his word, 2026-11-29; `bundle-4` ab67d1e and 7d91def).** Three readings move: when the match is over
  (section 20), the sum of a death (section 44, last item) and the new key `flags_up_after` (section 22, last item). Words only: the cards' units and
  the second look's verdict (section 22), the families section (each test now says what the advice was, by call, and names its gates in plain words),
  the model page (the runner classes taken from `common.RUNNER_CLASSES`: the glossary had 5 and 6 the other way round; the Lord damage node is read
  from the defending team's side, as its inputs are; the win model's footmen marked "a reaction, never a price"; no pointer to a page taken off the
  site). Left for (c), when it is settled which old node models stay: the rest of the readability test's points on the model page (the other team's
  play on a team's act-on list, group labels that do not fit, curves with no note, the signs of fight outcome). Checked on the development set at
  each step (the plays compared, the review key: 323 Classic rows pass). Not yet run in full: the digest on the branch is still that of 04310c3, so
  the digest gate fails until a full run writes it again (`families.sh run`, then `tools/golden/digest.py make <plays file> data/model/plays_digest.json`); a trial before that would fail by design.

  **A trial is the full run (2026-11-29, `bundle-4` 42400c7; Opus's two proposals, reviewed and built; not yet run on GitHub).** A chat's full run
  and a trial run the same script over the same matches (84 minutes against 42), and the first trial showed both machines read the same plays, so the
  chat's run is dropped. (1) After the reports a trial runs `tools/golden/trial_output.sh`: `cases.py winchance`, main's Flag advice cards and
  Execution rows written again from this run (main's files and his marks read from `origin/main`; his marks file is never written), and a line on
  how many marked cards now ask to be marked again; the workflow keeps that, with the trial's report files, logs and section, on the branch
  `trial-output` (one commit, written over by each trial), and the plays file in the artifact `families` (the exporter reads it). A chat then reads
  `trial-output` with git: `files/data/model/*` to the engine branch, `site/*` to main; it runs nothing. Neither new step can fail a trial. (2) The
  trial's third choice, "new readings" (`FAMILIES_NEW_DIGEST=1`), is the trial after an engine change that moves plays: the digest is compared, the
  difference said, and the digest made again (`plays_digest.json` among the files); "yes" still fails on a digest that differs. (3) The two stages that
  split by match run on sixteen machines (`cache.py shard k 16`, `shard_rows k 16`: both take any number and the later stages collect by pattern;
  sixteen with the families job beside them is under the twenty jobs a free account runs at once): after an engine change every match is built again
  there. Tried in the chat: `trial_output.sh` on the development set end to end, the branch commands against a local repository.
- **The families section's words** (2026-11-29, the readability test again; `learning.py`, a report module, `bundle-4` b20a65c): "too few to call" is
  said with its floor (30 cases on either side, `cases.MIN_PLAYS`); a family's count is every case it read and its tests' counts are not parts of it (said
  once, in the opening); the flag family says that a flag in hand has no test (held, R-867); "he" is Denning; the old kinds' readings use the section's own
  words (better, worse, no clear difference; "reads backwards" is gone). Left for (c), with the old kinds: the model page's glossary (flag lead in seconds
  against the tally in flags) and the old node models' lines (fault 5 of `docs/opus/readability-2026-11-29.md`).
- **The merge (2026-11-30, at his word, R-892; main 82b4fad, then `match-report` at 35d1837).** `git merge --no-ff bundle-4` at 13e7c21: the two
  conflicts known from the merge on paper, both main's (`CLAUDE.md`; `data/model/flag_cards.json`, the site's rows, written on main). Before the push,
  on the merged tree: every `.py` of `tools/replay_analysis/` and `tools/golden/` is the branch's file; `docs/`, `knowledge/` and the site are main's;
  all 72 Python files compile and the seven workflows parse. The development set read there, with main's data (the branch had never been read with
  it: main's `data/skills.json` is the pull of 29 November, and `template_id_map.json` differs in its `source` line only): the plays file byte for
  byte the branch's (6,933 plays, 82 matches, 0 errors), 323 Classic rows, `digest.py check` against `plays_digest.json` 0 matches differing (the 482
  the digest holds beyond the set are not compared). The site's pages and `#/report/<match id>` opened in a browser, no script error.
  **The rebuild's settings** (Claude's, technical): the Train batch from main, `add_batch` no (the same matches; `replays/requests.txt` asks for no
  replay that is not stored, so none is fetched), `tqs` no (the TQs leave the report, R-843 to R-845; one old stage fewer to run), `rebuild_forensics`
  no: `forensics.py` changed on the branch (`casts`, the interrupt record) and the counting line moved, so `data/benchmarks/forensics.json` is of the
  old matches and the old code, but it is read only by `events.py`, `tq.py` and `forensics.py`'s own answers, the old engine's reports that go at
  (c), and `forensics.py bench` has never run on the new code: not risked inside the one rebuild. **Not tested anywhere:** the workflow's old stages
  (`shard`, `tables`, `prepare`, `rows`, `part`, `finish`) on the merged code and on sixteen machines; the trials ran `families` alone. A failing
  job commits nothing (`finish` does not run); its log is read with `gh run view <id> --log --job <job>`.

- **(c) done: the old decision kinds, the old node models, the causal map and Discovery retired** (2026-11-30, at his
  word, R-893 and R-894; branch `retire-old-kinds`, merged into main in one piece; one copy of everything removed on
  the branch `archive-old-engine`, which is main at bf9d490, R-865).
  **Removed.** Fifteen modules: `decisions.py`, `usual.py`, `advice.py`, `tq.py`, `causalchain.py`, `why.py`,
  `causal_map.py`, `discover.py`, `catalogue.py`, `behaviour.py`, `learnednodes.py`, `lnrows.py`, `values.py`,
  `snapshot.py`, `library.py`. In `nodes.py` the kill conversion, flag answer and Lord damage models with their rows
  (and the rows of `npc_loss` and `lord_kill`, which fed the learned pit node). The Discovery workflow and
  `pages_off.py` (nothing writes a page that is off the site any more: `learning.py` and `model.py` no longer copy
  theirs into `knowledge/`). In the Train batch workflow: the `rows` jobs, the parts `learned` and `nodes-c`, the
  inputs `tqs` and `blind`, the blind test step, `library.py build`. Data: `usual_play.json`, `advice_test.json` and
  `advice_test_before.json`, `discovery*.json` and `discovery/`, `behaviour.json`, `link_log.json`, `causal_map.json`,
  `values.json`, `blind_tests.json`, `golden_stories.json`, `lord_gvg.json`, the node files but `deaths.json`, the
  history and the reports before batch 17 (the rebuild's, which the next report compares itself with). The site's
  orphaned `meta.js` and `templates.js`; `knowledge/index.json` cut to the model page.
  **What stays, and why.** The deaths model (`nodes.py`: `deaths` and `deaths_all`), because `fightstate.py` sums it
  into the win model's "who is winning the fight now": taking it out would change the win model, an engine change.
  Both prices of the families (his word, R-894): `families_model` and `cases.py winmodel-series` are untouched.
  `analyze.py`, `episodes.py`, `fights.py`, `rules.py`, `report.py`, `events.py`, `forensics.py`, `eventlayer.py`,
  `pressure.py`, `comms_vars.py`, `timeline.py`: the review tools and the sources the new engine reads.
  **What the kept code lost with them.** The analysis has no decision points (`analyze.ENGINE` 18); the event layer
  has no power play record (it was built from them; nothing kept read it); `events.py power` reads from the time
  asked for 40 s, and `events.py find` has no power kind (a numbers advantage is the numbers record of `moments.py`).
  The event-layer values (`data/benchmarks/eventlayer_values.json`, which `execution.py` reads) were measured again by
  the learned part: they are now measured by the report's main part (`learning.s_eventlayer`).
  **The learning report** is: data integrity, the honest test, what the win model leans on, its curves, what it may be
  missing (candidates, surprises), his rulings seen through it, the deaths model, the families' section (both prices),
  what changed since the last batch (the win model's terms and its test, read from the history at `finish`, where it
  was never said before), for Denning. **The model page** (`modelpage.py`, rewritten) is generated from the files a
  run writes: the families with every held-out test on both prices, the execution kinds with their checks
  (`attempts_cases.json`, `parts`), the deaths model, the win model, a pointer to "What waits". Its glossary says the
  flag tally in flags beside the flag lead in seconds (fault 5 of `docs/opus/readability-2026-11-29.md`). It has not
  had a readability test.
  **`families.sh`** names the commit the run was started from (`GITHUB_SHA`), not a commit made inside the job.
  **Checked.** The development set before and after (82 matches, each from its own worktree): the plays file byte for
  byte the same (6,933 plays, 0 errors), 323 Classic rows pass, the digest agrees on all 82; every gate and all
  seventeen reports of `families.sh run` hold and every report file is byte for byte the same before and after; on
  four matches the rows of `deaths` and `deaths_all`, the analysis (but its decision points) and the event-layer
  records (but the power plays) are the same before and after. Then every counted match read once on the new code in
  the chat (524 matches, 24,570 moments, 30,997 plays, 0 errors; 27 minutes on 2 cores): the plays differ in 0 matches
  from the digest of the rebuild, 323 Classic rows pass, 15 of 15 truths hold. The Train batch's own stages, in the chat on 18
  development matches in two batches (a scratch worktree and cache; the figures of so few matches mean nothing): the
  shard's pieces, `cache.py warm` (fight state, tables, pairs and caps, the held-out win models, calibration),
  `learning.py` whole and by parts (`main`, `cands`, `nodes:deaths`) with `finish`, and the model page: all run, and a
  run writes no file but those it should. All six workflows parse and the Train batch's jobs and inputs agree.
  **Not tested:** the changed workflow on GitHub (a trial runs `families` alone, so `shard` to `finish` are first run
  by the next Train batch; a failing job commits nothing). Every cache key moved, so that batch builds the prepared
  data once more, as planned.
  **Off the tactics page** (R-873; fewer than the 27 first counted for him): the fifteen figures measured by the
  modules that are gone (`values.py`: `W12`, `B23`, `S32`, `P9`, `K14`, `K18`; the usual play: `D3`, `D4`, `D5`; the old
  nodes and decisions: `S32` twice, `P9`, `P10`, `P11`, `F19`), the pointer to the causal map page and a phrase
  naming `values.py` (`P14`). Every **Denning:** passage and all 240 line ids are there as before (checked by script). Left in
  place then, and taken off the same day at his word (R-896): the thirteen figures of `comms_vars.py` on the old 144 matches (each lesson
  and its tags kept; at `X10` the one match observation, OG against hdm, kept as a **Claude:** sentence) and Claude's two on 24 matches
  (`K11` keeps its lesson and its id, which `rules.py` cites for "backline down"; `L10` was figures only and is gone: 239 line ids). All 142
  **Denning:** passages word for word as before (checked by script). The fifteen: REDESIGN.md, "What waits" (12).
  **What the old map held and the new engine lacks** (R-894; the rest of his links have homes: Blind on the enemy
  frontline and defensive Blind, the right strip and hex, the time a runner spent Crippled and spike spread are
  execution measures read at every run, R-215 and R-290; path distance with teleporters is `hallmap.py`, R-316):
  healing on the pit NPCs by which NPC and what kind (R-291), the three figures of `P9` to `P11`, control on a runner
  by where it lands (R-288). Each is an item of REDESIGN.md, "What waits" (9 to 11).
  **Left for after it:** the Node 24 actions (one small run), then the faster runs (R-872), never two workflow
  changes tried at once; the opening's "hand it on or keep it"; the drafts in `docs/opus/`.
  **The Node 24 actions (2026-11-30, main 5473043).** Checked at each tag's `action.yml` (`using: node24`): `checkout` from v5,
  `setup-node` from v5, `setup-python` from v6, `upload-artifact` from v6, `download-artifact` from v7. Taken: the newest major of each, all
  four months old or more (`checkout@v7` June 2026, `setup-node@v7` and `setup-python@v7` July, `upload-artifact@v7` and `download-artifact@v8`
  February). What changed on the way and why none of it touches these workflows: `setup-node` v5 and v6 cache by themselves only when
  `package.json` names a package manager (ours does not) and v7 drops a dummy token used only with `registry-url` (not set); `checkout` v6 keeps
  the credentials in a file of their own (a later `git push` works as before; tried by nothing yet, since the trial run had nothing to push from
  the checkout) and v7 refuses a fork's pull request under two triggers we do not use; `upload-artifact` v7 adds `archive` (default as before);
  `download-artifact` v5 changed the path only for a download by id (ours are by name or pattern) and v8 FAILS on a digest mismatch where v4
  warned (wanted: fail loudly, R-460) and leaves a file that is not a zip as it is. In place on the five small workflows (`checkout`,
  `setup-node`); "Fetch replays" with nothing requested passed (run 46454032929: 24 s, "Stored 0 new replays", runner 2.338.2, no warning).
  On `train-batch.yml` too, the same day (R-895: his word, both changes in one run to save a run), NOT RUN: a trial runs the families job
  only, so its `shard` to `finish` jobs (where the artifacts are joined by pattern) are tried by a full run alone, and that run is also the
  first of the retirement's change to those jobs. Told apart by the failing step: a `uses:` step is the versions, a script the retirement.
  **That run (46456134219 on main c225144, 2026-11-30, 10:56 to 12:02 Eastern, started by Claude at his word, R-896): every one of 31 jobs
  passed**, 66 min against the rebuild's 82 (the old stages gone), no annotation, no Node 20 warning (one note inside `download-artifact@v8`
  itself, Node's `Buffer()` deprecation: its own, nothing of ours). The gates: 524 matches compared, 30,997 plays, plays differ in 0 matches
  and moments in 0; 323 Classic rows pass; 15 truths hold; the sixty held-out tests' tally as at the rebuild on both prices (14, 25, 1, 20 and
  11, 28, 1, 20). Committed by the run: 0cbc700 (33 files: the report, the cases on both prices, the deaths model, `knowledge/model.md`), which
  is also the first push from a `checkout@v7` checkout, and it worked. **Timings, for the faster runs:** `fetch` 1 min; sixteen `shard` jobs 1
  to 2 min each; seven `tables` 3 to 4; `prepare` 9.5; the three `part` jobs 2, 3 and 14 (the deaths model); `families` 54 (`moments.py all`
  1,536 s on 4 cores, the execution report 1,643 s, pressure 611 s, each other report 1 to 2 min); `families_model` 9; `finish` 1. The whole
  run is as long as `families`, then `families_model`, then `finish`: only the families job's parts are worth making faster.

  **The faster runs, built (2026-11-30, branch `round0-reading`; R-902, R-905; R-904 confirmed).** Two of the four parts, at his word: with the reading on
  sixteen machines a kept reading would save 2 to 3 minutes a run and is the one part that could make a run wrong unseen (and a first run has nothing
  kept for the one trial to test); the held-out models are no longer what a run waits for (`prepare` 9.5 min, the deaths model 13: the Train batch's own
  chain ends about 31 minutes in, and only a second full Train batch could try a change to it).
  *The reading on sixteen machines.* `moments.py all <file> --shard K N` reads every N-th match of the sorted ids from the K-th into the parts folder a
  run has always written (one file a match, the engine's key beside them) and stops there, with its own lists of stopped matches and of matches with no
  hall (`errors.<K>.json`, `none.<K>.json`). The folders of all machines copied into one are what a run "taken up where it stopped" finds: the plain
  command reads nothing and writes the plays file in the sorted order of the ids, so the file does not depend on which machine read which match. A match
  no machine delivered is read at the join and the log says how many ("taken up where it stopped: X of Y"); parts of another engine are thrown away and
  read again, as before. On the development set in three shards: the plays file byte for byte that of a plain run of main's engine (122,457,489 bytes).
  A match's part is about 110 KB packed, so a shard's artifact is 3 to 4 MB; the join took 10 s for 82 matches.
  *The reports on six machines.* `tools/golden/families.sh` has the same work as four steps (`read`, `plays`, `reports <group>`, `finish`; `run` is the
  whole on one machine, for a chat, unchanged in what it writes). The groups, by the seconds of run 46456134219: a (ladder, test, numbers), b (main fight,
  splits, pushes), c (held, res, opening, handoff), d (split at all, energy, excuse, positions, attempts), each about four minutes; pressure alone, now on
  every core (`cases.py pressure --jobs`: counts summed over matches, the same on any number of workers); execution alone. No report reads another's file
  of the same run (checked: `cases.py` opens `execution_cases.json` only in `exec_say`, which the trial's rows call after `finish` has put the run's own
  file in place). A gate that fails does not stop the reports and `plays` does not end with an error: `finish` does, so the job `families` fails and
  nothing is committed, as before. `finish` also fails for any gate or report with no row in the steps table (a machine that never started, a file not
  carried over: R-460).
  *The execution report.* Its 27 minutes were one calculation asked for about 12,000 times (10,198 on the development set): the 90% range of a difference
  over whole matches (`cases._num_range`), which built a list match by match for each of 400 draws. Now the same matches are drawn (`choice` of a count
  draws what `choice` of that many names draws) and each group's values are taken in the same order from one array by position: every mean is of the same
  numbers in the same order, so the range is the same to the last digit (`tools/golden/num_range_check.py`: made-up cases of every kind against the
  function as first written; run it after any change to `_num_range`). 116 ms to 16 ms a call at a full run's size. `cache.fold_of` (a match's group, a
  hash worked out 37.7 million times in that report on the development set alone) is kept once worked out. On the development set the execution report
  went from 248 s to 103 s (its calls there are small; the gain grows with the matches), and all seventeen report files and the execution report's own
  words are byte for byte those of main's engine. The change is in `cases.py` (the Sentences lane's file, which has no round 0 work) and serves every
  report that prints a range.
  *The second price out of the Train batch (R-904, confirmed 12:23).* The job `families_model` and `prepare`'s step for the win model's series are gone
  from the workflow (9 and 3.7 minutes); `families.sh model`, `cases.py winmodel-series` and `--prices model` stay in the code for the big batch. The last
  run's files `data/model/prices_model/` are removed (the learning report and the model page read that folder to decide whether to print two prices: left
  there, the last run's figures would stand beside every new run's as if read with it); the report's words and the model page's table say one price.
  *A stored replay counts only once a Train batch has taken it in (R-901; Opus's note of the same day, who held the fetching for it).*
  `common.replay_index` counted every stored replay from the counting line, so the 549 replays the Background lane is to fetch would have entered the next
  trial and every run after it, against `docs/PLAN.md`, 6. Now `data/model/counted.json` lists the stored replays taken in (the 658 stored on
  2026-11-30), `common.taken_in` reads it (a missing file stops the run), and `batch.py add` alone adds to it (the Train batch with `add_batch` = yes).
  Not `batches.json`: that is the win model's training list, and 81 of the 521 counted matches are in no batch. Nothing moves: 521 counted and 3 kept as
  tests, as before. `replay_index(all_dates=True)` still gives every stored replay (the henchman scan reads them all, taken in or not).
  *What the one trial tries and what it does not.* A trial runs `read`, `plays`, `reports` and `families`: the whole of the faster runs. The gates:
  the plays the same on every match (the digest), 323 Classic rows, 15 truths; `differ.txt` says how far the report files are from the branch's (those of
  run 46456134219: expected none, or far digits of fractions from another processor, as measured on 2026-11-29). Not tried by a trial: `finish` no longer
  needing or downloading the second price's files, and `fetch` writing `counted.json` with a batch; both are first run by round 1's Train batch, and a
  failure there is told by its step (`finish`'s "Join the prepared state and the parts", or `fetch`'s "Add the batch"). In a Train batch the sixteen
  `read` and sixteen `shard` machines start together; GitHub runs twenty of an account's jobs at once, so a few wait a minute or two, with room to spare:
  the families' chain is about half the length of the models' chain.
  **The one trial read (2026-11-30; run 46480866559 at `round0-reading` 0ff9cb2, started by Claude at his word): it held, and the branch is merged.**
  17 minutes 6 seconds from start to end, against 42 to 55 for the trials before it. 524 matches read, 30,997 plays; the plays differ in 0 matches
  and the moments in 0; 323 Classic rows pass; 15 truths hold. The report files against the branch's (those of run 46456134219): nine the same byte
  for byte, eight with fractions that differ beyond the sixth digit only (the largest 4.8e-07 of its value, in `attempts_cases.json`; the others 2.7e-11
  or less), no word, count or printed figure: another processor's sums, as measured on 2026-11-29. Nothing was copied from the trial: no reading moved, so
  the report files, the cards and the rows on main stand as the Train batch wrote them.
  Where the time went: the sixteen `read` machines 65 to 134 s of reading each (2 min 48 s for the slowest job, against 1,536 s on one machine); `plays`
  2 min 39 s (the join 62 s, the three gates 54 s); the `reports` machines 3 min 19 s to 5 min 20 s for groups a to d, execution 7 min 16 s (the report
  itself 405 s, from 1,643), pressure 9 min 26 s (527 s, from 611: its second pair of workers gained little, so GitHub's four cores are not four
  for this work); `families` 2 min (the rest of a full run 87 s). What a run waits for now is the pressure report, then execution: if a round wants a
  shorter trial, the pressure report is read match by match from the replays and could be cut into shards as the reading is.
  Still to be run for the first time, by round 1's Train batch: `finish` without the second price's files, `fetch` writing `counted.json` with a batch.

# Engine notes archive: section 4. No engine change between chunks (retired as written; rounds are R-898; moved word for word on 2026-12-13, R-1146)

- No engine change between chunks. Proposals (new variables, decisions, corrections) go on the waiting list in
  `data/model/causal_map.json` and in HANDOFF.md; one bundled engine change per run of chunks, then one rebuild,
  compared against the reading just before it. A text-only change to a report section is not an engine change and
  must not invalidate prepared data (cache keys by layer).

# Engine notes archive: section 5. Discovery (retired, R-894; moved word for word on 2026-12-13, R-1146)

- Discovery offers Denning only decision and execution variables, and only after a candidate passes in two runs.
  State and build variables are never offered (they are already adjustment).
- The old Discovery (`catalogue.py`, `discover.py`, the Discovery workflow) tested every variable against the old node
  models and was retired with them (R-894). It is built again on the families once new training batches are in, under
  the two rules above: REDESIGN.md, "What waits", item 8. The design is put to him before anything is built.

# Engine notes archive: section 36. The decision tier rebuild (REDESIGN.md) (retired; its files are gone; moved word for word on 2026-12-13, R-1146)

- The decision tier is being rebuilt: `docs/REDESIGN.md` is the plan (families, scenarios, calls, the decision card,
  the steps and their gates). Read it before touching `decisions.py`, `usual.py`, `advice.py`, `ask.py` or `tq.py`.
  Its rulings are R-292 to R-309. Blind rounds are paused meanwhile (Train batch input `blind` stays on no).

# Engine notes archive: section 40. The TQs (retired, R-843 to R-845, R-894; moved word for word on 2026-12-13, R-1146)

- Retired (R-843 to R-845, R-894): `tq.py` is gone. What follows is how they worked, kept for the record.
- The TQs (Denning's four question categories; the learning report's section "The TQs", `tq.py`, METHODS.md "The TQs")
  are a demonstration of the model after a batch, not part of it; they run every other chunk unless asked. Each is
  answered with data at the depth of METHODS.md "Answer exemplars", in two parts kept apart: macro (was the decision
  the right call: the usual play's choice effects at the decision before) and micro (given the call, what went wrong
  in execution: the execution inputs against the role's benchmark), with what the enemy did described beside them,
  and a confidence level:
  1. Flags: one instance in a batched match where a team got behind on flags, and why; then how a different play could
     have increased its win chances.
  2. Monk death: one instance where a monk died, and why; then how it could have been prevented.
  3. Power play: one instance where a team couldn't kill on a power play, and why; then how it could have been
     converted into kills.
  4. NPCs: one instance where a team lost NPCs, and why; then how it could have been prevented.

# Engine notes archive: section 41. The causal map and the old node models (retired, R-893, R-894; moved word for word on 2026-12-13, R-1146)

- Retired (R-893, R-894): the map, its chains, the learned nodes, the usual play, values, Discovery and the old goal
  test are gone; of the node models the deaths model alone stays (`nodes.py`, read by `fightstate.py` for the win
  model). What follows is how they worked, kept for the record.
- Explaining why comes from the causal map (`data/model/causal_map.json`, METHODS.md "The causal model"): Denning's
  and Claude's reasoning about what causes what, as links whose strength the data measures. Add his answers as links
  (with reason, source and tactics ids) and log every change; keep `knowledge/causal-map.md` rendered. Built so far:
  `phases.py` (phases, plans, jobs, capacities), `buildfeat.py` (build and matchup features), `nodes.py` (node models: deaths,
  kill conversion, flag answers, Lord damage; `explain` for a player's risk second by second; pit NPC loss is the learned
  node `pit_npc_loss` in `learnednodes.py`), `usual.py` (the usual play and each choice's
  effect in win chance, between similar builds), `values.py` (results and causes priced in win points;
  `knowledge/values.md`). Per-player skill flags: `buildfeat.player_flags` (one skill can change the right play).
  Snare and speed power per player (how strong, not just whether): `movepower.py` (Return is an escape, not a snare).
  Pressure beyond damage per player (kiting, degen, baited interrupts, offensive knockdowns, disables, cast
  prevention): `pressure.py` (METHODS.md "After chunk 4").
  Chains from the node models with fixes carried forward to the result: `causalchain.py` (step 4). Discovery: the
  variable catalogue (`catalogue.py`, play variables generated from the replay schema) against every learned node on
  unseen matches, offered after passing twice: `discover.py` and the "Discovery" workflow (step 3). The goal test:
  `advice.py` (does matching the advice do better on unseen matches; the sealed blind test). The query tool: `ask.py`
  (a match and a moment in; state, macro, micro and the enemy's response out). The generated structure page:
  `modelpage.py` -> `knowledge/model.md`.

# Engine notes archive: section 38. Before the next training run (R-398): the R-398 list and "Decided by Claude in round 1" (history; the rest of 38 stays; moved word for word on 2026-12-13, R-1146)

- Before the first training run after the engine is built, go through Denning's list with him (R-398; REDESIGN.md
  "Before the next training run"): plan and spec, rulings, old files, the Templates and Meta tabs, skills from the
  wiki, the model pages, anything outstanding.
- Gone through with him on 2026-11-29 (R-863 to R-870). Items 4, 5 and 9 were done on 2026-11-24; item 6 (the wiki) by his button that day, nothing in it
  for the engine; item 10 (the held flag cards) put to him, held (R-867). Item 2 is done as far as it can be before the rebuild: the standing of every ruling
  no other page cites is in `docs/DEFINITIONS.md`, last section (Opus's four groups kept as five standings: his GvG knowledge stays on the tactics page and
  is not copied; the old engine's rules are split into kept and retired only at (c); twenty definitions of the new engine are still to be written under
  their topics). Items 1, 3 and 7 are the close's own work (Opus's drafts in `docs/opus/`, the archive branch of R-865, the model page at (c)). Item 8:
  everything outstanding was ruled or given its step ("What waits, and when each is taken up", REDESIGN.md).
- **Decided by Claude in round 1 and in round 2's Phase A (moved here from the handoff; his to overrule).** The gate: on a batch run the
  execution records' move is said, not failed, whatever its cause; a call `digest.py` cannot read ends with an error; benchmarks are not
  rebuilt at the batch. Filing his answers: Chest Thumper is the one exception to "mostly used without its setup is a figure only", and is no
  fault where no bar of the team gives Cracked Armor (R-539); an archer's Pin Down is no interrupt chance; a spell at the runner is a chance only
  if it is on the lists of skills worth interrupting; "none" of the team's help on a pushed runner stays the catalogue's "No peel" fault; the
  lists are one data file. The fixes of `round1-fix`: an NPC's team from the players it fought, nine tenths with one team or the match stops,
  one that fought nobody left as it was; Hammer C onward by party slot; "no healing" is no heal row of his in the replay.
