# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. Every question that waits on his word is written under "Open for Denning"
with the number it was put to him under and enough of its words that "3. Yes" can be matched here, with nothing
else to read. `CLAUDE.md` is loaded already: read this, then only the section of `docs/ENGINE_NOTES.md` named beside
the item you take up. Plan `docs/REDESIGN.md`, definitions `docs/DEFINITIONS.md`, rulings `docs/RULINGS.md` (search
it), history `docs/CHANGELOG.md`. For execution work read `docs/EXECUTION.md` first: every why, its rules, the order.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> check out `bundle-4` in a second worktree, then carry on with "Next".
> (If the clone leaves `bundle-4` untracked: `git fetch --depth=50 origin bundle-4:refs/remotes/origin/bundle-4`.)

## State (2026-11-30, 00:10: rulings to R-891; SIXTH PASS OF WORDS DONE, `bundle-4` 13e7c21; SPEC AND METHODS IN PLACE)
- Main's engine is unchanged. Bundle 4 is on `bundle-4` and lands in one piece, then one rebuild (R-322). 521 MATCHES
  COUNT ON THE BRANCH (R-864; 564 on main until the merge), three earlier games are tests only (R-866); 475 of the
  trained are left. Baseline `baseline-2026-11-15`. R-570 holds. The third trial held (0ed4b7f); since it, words only.
  The last full read is at 6de1048 (524 matches, the digest the same on all, 30,997 plays).
- The sixth pass (R-891; notes 44 and 22, their last items): the four faults of Opus's late test. A Sum with parts the
  replay did not record says where the parts in the record leave him and what a save is counted against; a line's
  reason names the health its Sum names; the damage not recorded is said so the line adds up; a boost lost to a cap
  names the cap's team. Checked: the development set's plays byte for byte against 6de1048, 323 Classic rows; every
  death of all 524 matches through the new words (8,913, no error). On main: the three games' rows (6 of 44 in new
  words, engine 13e7c21), nine card heads (the file's figures are the full read's at 6de1048), the guide; both views
  opened in a browser. The exporter needs no change (no new kind of line, no pattern on a card's head).
- `docs/SPEC.md` and `METHODS.md` are Opus's drafts, checked and brought up to R-890 (notes 34): the engine of
  `bundle-4`; "[until (c)]" lines go at (c). Neither is changed on the branch: the merge takes main's.
- The merge on paper gives the two known conflicts only; his list (R-398) is done as far as it can be before the
  rebuild (notes 38). Found, readings, NOT in place, for family 4's change (R-889): the flag tally counts one runner
  twice (R-408; notes 22); a missed heal is judged at the monk's first chance only (notes 44, its last item).
  R-890: the times a card is read at (60, 90 or 120 s) are chosen from a check first (REDESIGN.md, "Family 4").

## Next
1. Done by Opus (2026-11-29, 23:10): `match-report` rebased on main (5d9771f), no conflict left (tried again here
   on paper against this main). It goes to main with the merge (R-846); rebased again only if main changes `app.js`,
   `home.js` or `app.css` first. `reports` (0951ca1) is of fd84362: the exporter again on the rebuild's plays file.
2. He says whether the merge is ready (R-886), and whether Opus reads the sixth pass's words first ("Open" 1).
3. The merge only at his explicit word (two conflicts, `CLAUDE.md` and `data/model/flag_cards.json`: keep main's);
   then one Train batch (he starts it: `add_batch` SET TO NO, its default is yes; `trial` no; hours).
4. The rebuild read with him (side by side; the old kinds on 475 trained matches against "before" on 506: say so;
   which prices are kept, R-858; Run again spot by spot, R-856). Then (c), the old kinds retired (section 37;
   `pages_off.py`): which old node models stay, whether Discovery resumes, the model page, DEFINITIONS' two lists,
   the old engine's measurements off the tactics page (R-873: say how many lines first), SPEC's and METHODS'
   "[until (c)]" lines; with it the leftovers (`assets/js/pages/meta.js`, `templates.js`, `data/model/lord_gvg.json`,
   README's pull date, REDESIGN's status line). Then the archive branch (R-865), Node 24 actions (one small run), the
   faster runs (R-872). The other drafts in `docs/opus/` (short `CLAUDE.md`, register, notes 44, definitions) gate
   nothing. His to delete: branches `mechanics-off`, `wiki-on-builds` (both merged).
5. Family 4, one bundled change and one rebuild (R-889; REDESIGN.md, "Family 4"): the readings held over, the cards'
   times once checked (R-890). On a small set (count its games of each plan on each hall first); its own test after.

## Open for Denning (put to him 2026-11-30, 00:10)
- 1. A narrow read by Opus of the sixth pass's words (6 rows, 9 card heads, two sentences of the guides; no run of
  the engine) before the merge, or none? Claude: none is needed; if wanted, a short Opus chat.
- 2. Whether the merge is ready (R-886): his to say; nothing else stands before it. No marking
  before the rebuild (45 of 61 cards ask to be marked again; the execution rows read in new words).
- Held for family 4 (R-889), not built: the tally fix; the missed heal at later starts; the cards' times; the four
  readings for want of a record (REDESIGN.md, "Family 4"; ruled R-874 to R-882). After the rebuild, at every batch's
  report: REDESIGN.md, "What waits" (R-867).

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- The sixth pass changed no kind of line and no pattern you match: `KINDS` stands. No longer
  faults: R-885, R-886, R-888, R-889's "flags level". Your SPEC and METHODS drafts are in place; the other four wait.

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
- Never print or decode a sealed field in a chat. Don't merge `bundle-4` piecemeal (R-322). The branch's own
  `CLAUDE.md` and `docs/` are old copies: main's are kept up to date. `data/skills.json` is never edited by hand.
  `data/model/interrupt_worth.json` (branch) and `docs/EXECUTION.md`'s lists are one list: change both. Another chat
  may push to `bundle-4` or to main: fetch before every push. Say how many plays a fault's fix would move.
