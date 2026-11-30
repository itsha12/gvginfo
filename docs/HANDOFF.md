# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. Every question that waits on his word is written under "Open for Denning"
with the number it was put to him under and enough of its words that "3. Yes" can be matched here, with nothing
else to read. `CLAUDE.md` is loaded already: read this, then only the section of `docs/ENGINE_NOTES.md` named beside
the item you take up. Plan `docs/REDESIGN.md`, definitions `docs/DEFINITIONS.md`, rulings `docs/RULINGS.md` (search
it), history `docs/CHANGELOG.md`. For execution work read `docs/EXECUTION.md` first: every why, its rules, the order.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> then carry on with "Next".

## State (2026-11-30, late morning: rulings to R-896; (c) IS DONE; NODE 24 ON EVERY WORKFLOW, EACH RUN ONCE)
- The old decision kinds, node models, causal map, chains, Discovery, behaviour clusters, values, TQs and snapshot are
  off main (R-893, R-894; notes 37, "(c) done"): one copy, the branch `archive-old-engine` (bf9d490, R-865). The
  deaths model alone stays (the win model reads it as who is winning the fight). BOTH PRICES OF THE FAMILIES STAY
  (R-894, amending R-858): the cards use the stand-in's; the win model's are read beside them at every Train batch.
- Checked: on the development set, before and after, the plays byte for byte and all seventeen report files the same;
  on every counted match (524 read in the chat) the plays differ in 0 matches from the rebuild's digest.
- THE CHANGED WORKFLOW HAS RUN (R-895; run 46456134219 on main c225144, "add batch" = no, 66 min, 31 jobs, all
  passed, commit 0cbc700): the retirement's `shard` to `finish` and the Node 24 actions together. 524 matches, 30,997
  plays, plays differ in 0 matches, 323 Classic rows, 15 truths, the sixty tests' tally the same on both prices.
- The learning report: integrity, the honest test, the win model's terms and curves, the deaths model, the families
  on both prices, what changed. `knowledge/model.md` is a new page (`modelpage.py`), with no readability test yet.
- The one rebuild (run 46361709889; Opus's reading in `docs/OPUS.md`): 521 counted matches, 30,997 plays, 323 Classic
  rows, 15 of 15 truths. Of sixty held-out tests: the stand-in 14 better, 25 no clear difference, 1 worse, 20 too few;
  the win model's prices 11, 28, 1, 20. Worse on both: the opening's "hand it on or keep it" at 8:00 (-10.2; 92 cases).
- Node 24 actions on every workflow (notes 37, "The Node 24 actions"): no Node 20 warning in either run; the finish
  job's push from a `checkout@v7` checkout worked. `knowledge/model.md` is now the run's own (first on GitHub).

## Next
1. His marks, on the site (Model, Game review): the Flag advice cards (45 of 61 ask to be marked again; 13 of the 63
   are Run again, R-856: his spot by spot) and the Execution rows of the three games (in new words). In his own time.
2. Fable: the faster runs (R-872; notes 37, "Faster runs", with the timings of run 46456134219: the families job is
   the long one, 54 of 66 min), each on a Trial = yes run whose digest must agree, one change at a time. First the
   families job: `moments.py all` in shards (26 min now), then the execution report by match (27 min now).
3. The opening's "hand it on or keep it" looked at on a few games before any card is built on it (the one test that
   reads worse). The other drafts in `docs/opus/` (short `CLAUDE.md`, register, notes 44, definitions): a session of
   their own; the short `CLAUDE.md` first, it makes every later chat cheaper.
4. Family 4, one bundled change on a branch of its own and one rebuild (R-889; REDESIGN.md, "Family 4"): the readings
   held over, the cards' times once checked (R-890). On a small set (count its games of each plan on each hall
   first); a readability test of its own after it. Training new matches waits for his word (R-570).

## Open for Denning
- Nothing waits on his word today. Ruled (R-896): the commentary tool's thirteen old figures and Claude's two came
  off the tactics page, every lesson kept (`K11` keeps its lesson and id; `L10` is gone: 239 ids); measured again
  later (REDESIGN.md, "What waits", 12). Ruled (R-895, R-896): both workflow changes in one run, started by Claude.
- Ruled (R-894): Discovery is built again on the families once new training batches are in, its design put to him
  first (REDESIGN.md, "What waits", 8); what the new engine lacks of the old map waits there too (9 to 11).
- His to delete (a chat cannot): the branches `bundle-4`, `match-report`, `report-prototype`, `mechanics-off`,
  `wiki-on-builds`, `baseline-2026-11-15` ((c) is done; its own branch was never pushed). `trial-output` stays (the workflow
  writes it); `archive-old-engine` stays (the one copy).
- Held for family 4 (R-889), found, not built: the flag tally counts one runner twice (R-408; notes 22); a missed
  heal is judged at the monk's first chance only (notes 44, last item); a card's times (R-890); the four readings
  for want of a record (REDESIGN.md, "Family 4"; R-874 to R-882). At every batch's report: "What waits".

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- The readability test on the new `knowledge/model.md` (main, after (c)): a fresh session reads the page alone and
  explains each part in GvG terms. "For Fable": every item is acted on or carried here (the Node 20 line: State, and
  "Next", 2); clear them. The Train batch has no `tqs` or `blind` input and no `rows` job now, where OPUS.md names them.
- Run 46456134219 (State) was read by Fable as a test of the workflow; its report repeats the rebuild's figures.

## Running it
- Local engine: `git fetch --depth 1 --no-filter origin +replays:refs/remotes/origin/replays`. `moments.py` and the
  gates need only Python; `cases.py` numpy and scikit-learn; the win and deaths models `interpret-core==0.7.8`. On 2
  cores: the development set 7 to 15 minutes (`moments.py all <file> --dev --jobs 2`), then every report and gate on
  it 9 (`FAMILIES_DEV=1 FAMILIES_KEEP_PLAYS=1 FAMILIES_NEW_DIGEST=1 tools/golden/families.sh run <work dir> <out dir>
  <main's review key>`). `PYTHONDONTWRITEBYTECODE=1`; never edit an engine file while a run is going: take the
  "before" from another worktree at the old commit. After a change: `tools/golden/review.py score <file> --key <main>/data/model/review_key.json`,
  then `tools/golden/compare.py <before> <after>`. The view's rows: `review.py execution <file>
  <main>/data/model/execution_rows.json 51683de9 d06ef3c7 c19f13e3`. Site check: `python3 -m http.server`, then
  playwright with `/usr/bin/google-chrome`. A run on GitHub: `gh run view <id> --log --job <job>`.

## Cautions
- Never print or decode a sealed field in a chat. No engine change on main piecemeal: a bundled change is built on a
  branch and lands in one piece (R-322). `data/skills.json` is never edited by hand. `data/model/interrupt_worth.json`
  and `docs/EXECUTION.md`'s lists are one list: change both. Another chat may push to main: fetch before every push.
  Say how many plays a fault's fix would move.
