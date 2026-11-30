# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. Every question that waits on his word is written under "Open for Denning"
with the number it was put to him under and enough of its words that "3. Yes" can be matched here, with nothing
else to read. `CLAUDE.md` is loaded already: read this, then only the section of `docs/ENGINE_NOTES.md` named beside
the item you take up. Plan `docs/REDESIGN.md`, definitions `docs/DEFINITIONS.md`, rulings `docs/RULINGS.md` (search
it), history `docs/CHANGELOG.md`. For execution work read `docs/EXECUTION.md` first: every why, its rules, the order.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> then carry on with "Next".

## State (2026-11-30, 08:20: rulings to R-893; THE ONE REBUILD IS DONE AND HELD (run 46361709889, main 00dab94))
- `bundle-4` is merged (R-892; main 82b4fad) and the rebuild ran on it at his start: every job passed in 1 h 22 min,
  the old engine's stages too, on sixteen machines (their first run on this code). Opus read it (`docs/OPUS.md`, "Run
  reports") and ran the exporter on its plays (`reports` 5829bcf, 519 files, words only moved).
- The new engine: 521 counted matches and 3 tests only, 30,997 plays, 0 errors, 323 Classic rows, 15 of 15 truths,
  the digest the same on all 524. Held-out tests of the families, of sixty: on the stand-in 14 better, 25 no clear
  difference, 1 worse, 20 too few; on the win model's prices 11, 28, 1, 20: THE STAND-IN'S PRICES STAY (R-858).
  Better: their boost 30 s away (run a flag: +5.7 at 90 s, +6.6 at 180 s), the answer to their run at 15 s (60 s
  on), Run again (60 and 90 s on), a split of one (90, 180 s) and of four or more (60, 90 s), down at the main fight
  with our split out (180 s), holding the first flag at the stand (5:00). Worse on both prices: the opening's "hand
  it on or keep it" at 8:00 (-10.2, -19.5 to -1.3; 92 clear cases): one of forty by chance is likely; not looked into.
- The old kinds beside it: 3 of 13 better, 6 before, but on 440 trained matches against 506 (R-864): not like for
  like. Win model: 83% against strength's 78% on unseen matches (log loss 0.393 against 0.479; +0.085, +0.042 to
  +0.127). The old report's "For Denning" (his link collapse timing to deaths rejected, 8 waiting, 28 behaviour
  clusters) belongs to the old map and node models: settled at (c), not put to him one by one.
- The site's cards and rows are main's from 9b7079e (a run with Trial no writes none; the plays are the same).
  `families_run.json` names its commit `e9f875c-dirty` (a commit made inside the run): a word in `families.sh` at (c).
- Found, readings, NOT in place, for family 4's change (R-889): the flag tally counts one runner twice (R-408; notes
  22); a missed heal is judged at the monk's first chance only (notes 44, its last item). R-890: the times a card is
  read at are chosen from a check first (REDESIGN.md, "Family 4").

## Next
1. His marks, on the site (Model, Game review): the Flag advice cards (45 of 61 ask to be marked again; 13 of the 63
   are Run again, R-856: his spot by spot) and the Execution rows of the three games (in new words). In his own time.
2. Fable, a new chat, at his word (R-893): (c), the old kinds retired (notes 37; `pages_off.py`): which old node models and the causal map
   stay, whether Discovery resumes, the model page, DEFINITIONS' two lists, the old engine's measurements off the
   tactics page (R-873: say how many lines first), SPEC's and METHODS' "[until (c)]" lines, the stand-in kept and the
   win model's pricing of families taken out (R-858), `families.sh`'s commit word; with it the leftovers
   (`assets/js/pages/meta.js`, `templates.js`, `data/model/lord_gvg.json`, README's pull date, REDESIGN's status line
   and stage table). `decisions.py` and `usual.py` are in the measurement key: the prepared data is rebuilt once more
   at the next Train batch. Then the archive branch (R-865), Node 24 actions (one small run), the faster runs (R-872).
3. The opening's "hand it on or keep it" looked at on a few games before any card is built on it (the one test that
   reads worse). The other drafts in `docs/opus/` (short `CLAUDE.md`, register, notes 44, definitions): a session of
   their own; the short `CLAUDE.md` first, it makes every later chat cheaper.
4. Family 4, one bundled change on a branch of its own and one rebuild (R-889; REDESIGN.md, "Family 4"): the readings
   held over, the cards' times once checked (R-890). On a small set (count its games of each plan on each hall
   first); a readability test of its own after it. Training new matches waits for his word (R-570).

## Open for Denning
- Nothing waits on his word. Ruled (R-893): (c) goes ahead in a new Fable chat, not waiting for his marks; the old
  map's items (collapse timing to deaths, the 8 waiting, the 28 clusters) go with the old kinds at (c), and one is
  brought to him only where the new engine lacks what it holds.
- His to delete (a chat cannot): the branches `bundle-4`, `match-report`, `report-prototype`, `mechanics-off`,
  `wiki-on-builds`; `baseline-2026-11-15` once (c) is done. `trial-output` stays (the workflow writes it).
- Held for family 4 (R-889), not built: the tally fix; the missed heal at later starts; the cards' times; the four
  readings for want of a record (REDESIGN.md, "Family 4"; ruled R-874 to R-882). At every batch's report: REDESIGN.md,
  "What waits" (R-867).

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- Nothing queued. The site is edited from main. "For Fable": the items of 29 November are acted on; clear them.

## Running it
- Local engine: `git fetch --depth 1 --no-filter origin +replays:refs/remotes/origin/replays`. `moments.py` and the
  gates need only Python; `cases.py` numpy and scikit-learn; the win model `interpret-core==0.7.8` and main's cache.
  On 2 cores: the development set 7 minutes (`moments.py all <file> --dev --jobs 2`), then every report and gate on
  it 13 (`FAMILIES_DEV=1 FAMILIES_KEEP_PLAYS=1 FAMILIES_NEW_DIGEST=1 tools/golden/families.sh run <work dir> <out
  dir> <main's review key>`). `PYTHONDONTWRITEBYTECODE=1`; never edit an engine file while a run is going: take the
  "before" from another worktree at the old commit. After a change: `tools/golden/review.py score <file> --key
  <main>/data/model/review_key.json`, then `tools/golden/compare.py <before> <after>`. The view's rows: `review.py
  execution <file> <main>/data/model/execution_rows.json 51683de9 d06ef3c7 c19f13e3`. Site check: `python3 -m
  http.server`, then playwright with `/usr/bin/google-chrome`. A run on GitHub: `gh run view <id> --log --job <job>`.

## Cautions
- Never print or decode a sealed field in a chat. No engine change on main piecemeal: a bundled change is built on a
  branch and lands in one piece (R-322). `data/skills.json` is never edited by hand. `data/model/interrupt_worth.json`
  and `docs/EXECUTION.md`'s lists are one list: change both. Another chat may push to main: fetch before every push.
  Say how many plays a fault's fix would move.
