# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. Every question that waits on his word is written under "Open for Denning"
with the number it was put to him under and enough of its words that "3. Yes" can be matched here, with nothing
else to read. `CLAUDE.md` is loaded already: read this, then only the section of `docs/ENGINE_NOTES.md` named beside
the item you take up. Plan `docs/REDESIGN.md`, definitions `docs/DEFINITIONS.md`, rulings `docs/RULINGS.md` (search
it), history `docs/CHANGELOG.md`. For execution work read `docs/EXECUTION.md` first: every why, its rules, the order.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> then carry on with "Next".

## State (2026-11-30, late morning: rulings to R-894; (c) IS DONE; NODE 24 ON THE FIVE SMALL WORKFLOWS)
- The old decision kinds, node models, causal map, chains, Discovery, behaviour clusters, values, TQs and snapshot are
  off main (R-893, R-894; notes 37, its last item "(c) done"): fifteen modules, their data files, the Discovery
  workflow, the Train batch's `rows`, TQ and blind stages. One copy: the branch `archive-old-engine` (bf9d490, R-865).
  The deaths model alone stays (the win model reads it as who is winning the fight). BOTH PRICES OF THE FAMILIES STAY
  (R-894, amending R-858): the cards use the stand-in's; the win model's are read beside them at every Train batch.
- Checked: on the development set, before and after, the plays byte for byte and all seventeen report files the same;
  on every counted match (524 read in the chat, 30,997 plays, 0 errors) the plays differ in 0 matches from the rebuild's
  digest, 323 Classic rows, 15 of 15 truths; the deaths rows the same; the Train batch's stages run on 18 matches. NOT TESTED: the changed workflow on GitHub (`shard` to `finish` first run at the next Train batch,
  which also builds the prepared data once more: every cache key moved).
- The learning report: integrity, the honest test, the win model's terms and curves, the deaths model, the families
  on both prices, what changed. `knowledge/model.md` is a new page (`modelpage.py`), with no readability test yet.
- The one rebuild (run 46361709889; Opus's reading in `docs/OPUS.md`): 521 counted matches, 30,997 plays, 323 Classic
  rows, 15 of 15 truths. Of sixty held-out tests: the stand-in 14 better, 25 no clear difference, 1 worse, 20 too few;
  the win model's prices 11, 28, 1, 20. Worse on both: the opening's "hand it on or keep it" at 8:00 (-10.2; 92 cases).
- Off the tactics page (R-873): fifteen figures of the modules that are gone; his lines and all 240 ids untouched.
- Node 24 actions (main 5473043; notes 37, "The Node 24 actions"): `checkout@v7` and `setup-node@v7` on the five
  small workflows; "Fetch replays" with nothing requested passed (run 46454032929, 24 s, nothing stored, no Node 20
  warning). `train-batch.yml` NOT changed (still `checkout@v4`, `setup-python@v5`, the artifact pair `@v4`).

## Next
1. His marks, on the site (Model, Game review): the Flag advice cards (45 of 61 ask to be marked again; 13 of the 63
   are Run again, R-856: his spot by spot) and the Execution rows of the three games (in new words). In his own time.
2. Fable: the Train batch's own move to Node 24 (`checkout@v7`, `setup-python@v7`, `upload-artifact@v7`,
   `download-artifact@v8`: checked, notes 37), in the order he rules under "Open", 2; then the faster runs (R-872;
   notes 37, "Faster runs"), each tried on a Trial = yes run whose digest must agree. Never two workflow changes
   tried at once: a trial runs the families job only, so `shard` to `finish` are tried by a full run alone.
3. The opening's "hand it on or keep it" looked at on a few games before any card is built on it (the one test that
   reads worse). The other drafts in `docs/opus/` (short `CLAUDE.md`, register, notes 44, definitions): a session of
   their own; the short `CLAUDE.md` first, it makes every later chat cheaper (this session corrected in `CLAUDE.md`
   only the lines the retirement made untrue).
4. Family 4, one bundled change on a branch of its own and one rebuild (R-889; REDESIGN.md, "Family 4"): the readings
   held over, the cards' times once checked (R-890). On a small set (count its games of each plan on each hall
   first); a readability test of its own after it. Training new matches waits for his word (R-570).

## Open for Denning
- 1. The tactics page: thirteen figures measured by the commentary tool (`comms_vars.py`) on the old 144 matches, each
  beside a match lesson (`S33`, `S38`, `P12` to `P14`, `F36`, `K17`, `K6`, `L11`, `X8` to `X10`, `M19`), and Claude's
  `K11` and `L10` (24 matches) were LEFT IN PLACE: the tool is not retired. Take them off as well, or leave them?
- 2. The Train batch's move to Node 24 (put to him 2026-11-30): (a) first one full Train batch from main with "add
  batch" = no (the retirement's change alone; no match added), then the versions, then a second such run; or (b) both
  changes in one run. Recommended (a). And: does he start these runs, or Claude at his word?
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
  explains each part in GvG terms. "For Fable": the rebuild's items are acted on or carried here; clear them. The
  Train batch has no `tqs` or `blind` input and no `rows` job now, where `docs/OPUS.md` names them. "For Fable",
  the Node 20 line: done for the five small workflows (State); the Train batch's waits on "Open", 2.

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
