# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. Every question that waits on his word is written under "Open for Denning"
with the number it was put to him under and enough of its words that "3. Yes" can be matched here, with nothing
else to read. `CLAUDE.md` is loaded already: read this, then only the section of `docs/ENGINE_NOTES.md` named beside
the item you take up. Plan `docs/REDESIGN.md`, definitions `docs/DEFINITIONS.md`, rulings `docs/RULINGS.md` (search
it), history `docs/CHANGELOG.md`. For execution work read `docs/EXECUTION.md` first: every why, its rules, the order.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> then carry on with "Next".

## State (2026-11-30, 00:50: rulings to R-892; BUNDLE 4 IS MERGED INTO MAIN; THE ONE REBUILD IS HIS TO START)
- `bundle-4` (13e7c21) is merged into main in one piece at his word (R-892; main 82b4fad), and `match-report` with
  it (R-846: the report page is live at `#/report/<match id>`, its files on the branch `reports`). The two conflicts
  took main's (`CLAUDE.md`, `data/model/flag_cards.json`). Both branches are spent: the engine is on main.
- Checked on the merged tree before the push: every engine file is the branch's; the development set read with main's
  data gives the branch's plays byte for byte (6,933 plays, 0 errors), 323 Classic rows pass, the plays agree with the
  digest the rebuild's gate reads; the site's pages and the report page open with no script error.
- NOT tested anywhere: the Train batch as a whole on the new code. The trials ran its `families` job alone; the old
  engine's stages (shards, tables, prepare, rows, parts, finish) have not run on this code, nor on sixteen machines.
  A failing job commits nothing: read its log (`gh run view <id> --log --job <job>`), fix on main, he starts it again.
- 521 matches count (R-864), three earlier games are tests only (R-866), 475 of the trained are left. No replay is
  fetched by the rebuild (`replays/requests.txt` asks for none that is not stored). R-570 holds.
- The sixth pass of words is in (R-891; notes 44 and 22, their last items). SPEC.md and METHODS.md describe this
  engine; their "[until (c)]" lines go at (c).
- Found, readings, NOT in place, for family 4's change (R-889): the flag tally counts one runner twice (R-408; notes
  22); a missed heal is judged at the monk's first chance only (notes 44, its last item). R-890: the times a card is
  read at are chosen from a check first (REDESIGN.md, "Family 4").

## Next
1. He starts the rebuild: GitHub, Actions, "Train batch", Run workflow, branch main, with `add_batch` NO (its default
   is yes), `tqs` no, `trial` no, everything else as it stands (`pick` 0, `rebuild_forensics` no, `blind` no). Hours.
   One run only, never two. No engine file is pushed to main while it runs (its last job rebases and pushes).
2. Opus reads the run (its file, "Run reports") and runs the exporter on the rebuild's plays file (`export.py`; with
   `--prices model --series <file>` if the win model's prices are kept, R-858), files to `reports`.
3. Fable reads the rebuild with him (side by side; the old kinds on 475 trained matches against "before" on 506: say
   so; which prices are kept, R-858; Run again spot by spot, R-856). His marks after it: 45 of 61 cards ask to be
   marked again, and the execution rows read in new words.
4. Then (c), the old kinds retired (notes 37; `pages_off.py`): which old node models stay, whether Discovery resumes,
   the model page, DEFINITIONS' two lists, the old engine's measurements off the tactics page (R-873: say how many
   lines first), SPEC's and METHODS' "[until (c)]" lines; with it the leftovers (`assets/js/pages/meta.js`,
   `templates.js`, `data/model/lord_gvg.json`, README's pull date, REDESIGN's status line and stage table). Then the
   archive branch (R-865), Node 24 actions (one small run), the faster runs (R-872). The other drafts in `docs/opus/`
   (short `CLAUDE.md`, register, notes 44, definitions) gate nothing: a session of their own.
5. Family 4, one bundled change on a branch of its own and one rebuild (R-889; REDESIGN.md, "Family 4"): the readings
   held over, the cards' times once checked (R-890). On a small set (count its games of each plan on each hall
   first); a readability test of its own after it.

## Open for Denning
- Nothing waits on his word but the start of the rebuild ("Next" 1). His to delete (a chat cannot): the branches
  `match-report`, `report-prototype`, `mechanics-off` and `wiki-on-builds` now; `bundle-4` and `baseline-2026-11-15`
  once the rebuild has been read. `trial-output` stays (the workflow writes it).
- Held for family 4 (R-889), not built: the tally fix; the missed heal at later starts; the cards' times; the four
  readings for want of a record (REDESIGN.md, "Family 4"; ruled R-874 to R-882). After the rebuild, at every batch's
  report: REDESIGN.md, "What waits" (R-867).

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- The merge is done: `match-report` is on main, so the site's pages are edited from main again. After the rebuild:
  "Next" 2. The sixth pass changed no kind of line and no pattern you match: `KINDS` stands. Your SPEC and METHODS
  drafts are in place; the other four wait for Fable's check.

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
