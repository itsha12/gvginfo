# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. Every question that waits on his word is written under "Open for Denning"
with the number it was put to him under and enough of its words that "3. Yes" can be matched here, with nothing
else to read. `CLAUDE.md` is loaded already: read this, then only the section of `docs/ENGINE_NOTES.md` named beside
the item you take up. Plan `docs/PLAN.md` (family 4 and "What waits": `docs/REDESIGN.md`), definitions `docs/DEFINITIONS.md`, rulings `docs/RULINGS.md` (search
it), history `docs/CHANGELOG.md`. For execution work read `docs/EXECUTION.md` first: every why, its rules, the order.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> then carry on with "Next", in the lane I name (Reading, Sentences, Report or Background).

## State (2026-11-30, afternoon: rulings to R-906; THE PLAN IS `docs/PLAN.md`; OF ROUND 0 THE SHORT `CLAUDE.md` AND THE FETCHING ARE LEFT)
- The plan (R-897 to R-905): the match report is the output; rounds (one bundle, one checkpoint, one marking by him
  on the report); lanes by the files a chat may change; Claude decides the small items; fetching apart from training.
- The engine on main: the old kinds are off (R-893, R-894: the branch `archive-old-engine`); the deaths model stays.
  The last Train batch (46456134219, main c225144, 66 min): 524 matches read, 521 counted, 30,997 plays, 323 Classic
  rows, 15 truths; of sixty held-out tests on the stand-in 14 better, 25 no clear difference, 1 worse, 20 too few.
- **The faster runs are on main** (R-902, R-905; notes 37, "The faster runs, built" and "The one trial read"): the
  reading on sixteen machines, the reports on six, the execution report's range seven times faster to the same digits
  (`tools/golden/num_range_check.py`). The one trial (46480866559): 17 minutes against 42 to 55; the plays the same
  on every match. With them: one price in the Train batch, the stand-in's (R-904, confirmed; the other kept in the
  code); a stored replay counts only once a Train batch has taken it in (`data/model/counted.json`, R-901).
- "Update matches" ran today (208 new results). On main as merged the development set's plays and moments are the
  same, but the usual rank of three prots moved by one (it is read over every listed match: notes 44, last item), so
  death lines "at the usual rank" shift by a few health at the next full run; win chances may move too (strength).
- The report today: deaths and the flag cards, with his marking on the page (Opus, merged); the rest one line each.

## Next: what is left of round 0 (`docs/PLAN.md`, 7)
1. The short `CLAUDE.md` placed (drafts in `docs/opus/`; Fable checks it), carrying the working rules as they now
   stand in `CLAUDE.md` (rounds, lanes, who decides, fetching, the counted list). Then the other drafts there.
2. Background: "Fetch replays" for the 549 wanted (held by Opus until a run could tell fetched from counted: it can
   now), up to 500 a run; the henchman check after (`integrity.py henchmen`, committed to main). No training (R-901).

## Then: round 1 (R-903; `docs/PLAN.md`, 8). Its list is ruled; Claude proposes its five games (question 6)
- Sentences (second Fable chat): BUILT on `round1-sentences` (`cases.py accounts`; notes 24, last item); not yet in `families.sh`.
- Report (Opus): those parts on the page, from `cases.accounts(D, M, B)`: its docstring names every field of a record.
- Reading (Fable): the fixes held for family 4 (the flag tally that counts a following runner twice, R-408, notes 22;
  the four faults in a death's lines and a missed heal judged at later starts, notes 44, last item); what followed
  each play recorded every 30 s (R-890); the usual rank over the matches taken in, and the digest's third hash
  (R-906, his yes; notes 44, last item). Before a card is built on it: the opening's "hand it on or keep it". His report marks
  (`data/model/report_marks.json`) go into the review key at the checkpoint.
- Checkpoint: one trial ("new readings"), the merge, one Train batch that adds the fetched matches (its `finish` and
  `fetch` run two lines no trial reaches: notes 37, last line), five reports for him to mark.
- Rounds 2 and 3: `docs/PLAN.md`, 8. At every batch's report: "What waits" (REDESIGN.md).

## Decided by Claude this round (his to overrule)
- The counted list is its own file, not `batches.json` (the win model's list: 81 counted matches are in no batch).
- `data/model/prices_model/` (the last run's second-price files) is removed: the report would print them as current.
- Sixteen machines read, six run the reports. Nothing was copied from the trial to main: no reading moved.
- Sentences: an account reads 180 s on, as a card; a price part under 0.05 points is unsaid; "hardly moved" is under 1 point; a split "lost flags elsewhere" from 0.35 of a flag.

## Open for Denning
- His to delete (a chat cannot): the branches `bundle-4`, `match-report`, `report-prototype`, `mechanics-off`,
  `wiki-on-builds`, `baseline-2026-11-15`, `plan-report-first`, `round0-reading`, `report-marks` (all merged or done).

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- Your hold on the fetching was right, and it can end: the counted list is on main. Fetch, then the henchman check.
- The Train batch's families are now four jobs: `read` (16), `plays` (the gates' words: the job's log, or
  `logs/` on `trial-output`), `reports` (6), `families` (the record, the artifact, `trial-output` as before). It
  reports one price (R-904): no `families_model` job, no `winmodel-series` artifact. `docs/OPUS.md` names the old ones.
- The readability test on `knowledge/model.md` moves to round 1's checkpoint (one a round). `trial-output` stays.

## Running it
- Local engine: `git fetch --depth 1 --no-filter origin +replays:refs/remotes/origin/replays`. `moments.py` and the
  gates need only Python; `cases.py` numpy and scikit-learn; the win and deaths models `interpret-core==0.7.8`. On 2
  cores: the development set 7 to 15 minutes (`moments.py all <file> --dev --jobs 2`), then every report and gate on
  it 9 (`FAMILIES_DEV=1 FAMILIES_KEEP_PLAYS=1 FAMILIES_NEW_DIGEST=1 tools/golden/families.sh run <work dir> <out dir>
  <main's review key>`). `PYTHONDONTWRITEBYTECODE=1`; never edit an engine file while a run is going: take the
  "before" from another worktree at the old commit. After a change: `tools/golden/review.py score <file> --key <main>/data/model/review_key.json`,
  then `tools/golden/compare.py <before> <after>`. After a change to `cases._num_range`: `tools/golden/num_range_check.py`. The view's rows: `review.py execution <file>
  <main>/data/model/execution_rows.json 51683de9 d06ef3c7 c19f13e3`. Site check: `python3 -m http.server`, then
  playwright with `/usr/bin/google-chrome`. A run on GitHub: `gh run view <id> --log --job <job>`.

## Cautions
- Never print or decode a sealed field in a chat. No engine change on main piecemeal: a round's changes are built
  on its lanes' branches and land in one piece (R-322, R-898). A chat changes only its lane's files (R-900). `data/skills.json` is never edited by hand. `data/model/interrupt_worth.json`
  and `docs/EXECUTION.md`'s lists are one list: change both. Another chat may push to main: fetch before every push.
  Say how many plays a fault's fix would move.
