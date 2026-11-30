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

## State (2026-11-29, late night: rulings to R-889; THE FIFTH PASS OF WORDS IS DONE AND READ IN FULL; `bundle-4` 6de1048)
- Main's engine is unchanged (SPEC.md). Bundle 4 is on `bundle-4` and lands in one piece, then one rebuild (R-322).
  521 MATCHES COUNT ON THE BRANCH (R-864; 564 on main until the merge), three earlier games are tests only (R-866);
  475 of the trained are left. Baseline `baseline-2026-11-15`. R-570 holds. The third trial held (0ed4b7f).
- Since the trial, words only: de6fae0, fd84362, 6de1048 (the night test's words: notes sections 22 and 44, their last
  items). Checked on the development set (the plays file byte for byte) and on a full read at 6de1048: 524 matches,
  0 errors, THE DIGEST THE SAME ON ALL 524 (30,997 plays), 323 Classic rows pass, 8,913 deaths through the new words.
- On main at 6de1048: the 63 Flag advice cards (every figure and id as before, 9 heads with "(lost to that cap)",
  `changed` 45 with 18 notes corrected, `gone` 6), the three games' execution rows (39 of 44 in new words), the guide.
- A reading fault found and NOT in place, at his word (R-889): the flag tally (R-408) counts one runner twice where
  his flag lies on the ground and he stands by his spawn (notes section 22, its last item: the two lines and what
  they move). It waits for family 4's bundled change. R-888: "blocking nothing" stays under Success.

## Next
1. Opus, now: the readability test again, narrow, with no run of the engine ("For Opus").
2. He reads its result and says whether the merge is ready (R-886).
3. Fable, in a session of its own: Opus's drafts in `docs/opus/` (300 KB; SPEC and METHODS at the close). Not checked.
4. The merge only at his explicit word (two conflicts, `CLAUDE.md` and `data/model/flag_cards.json`: keep main's);
   then one Train batch (he starts it, `add_batch` no, `trial` no; hours). The exporter again on its plays file.
5. The rebuild read with him (side by side; the old kinds on 475 trained matches against "before" on 506: say so;
   which prices are kept, R-858; Run again spot by spot, R-856). Then (c), the old kinds retired (section 37;
   `pages_off.py`): Fable settles which old node models stay, whether Discovery resumes, the rest of the model page,
   DEFINITIONS' two lists (kept, retired); the old engine's measurements off the tactics page (R-873: say how many
   lines first). Then the archive branch (R-865), GitHub's Node 24 actions (one small run), the faster runs (R-872).
6. Family 4, one bundled change and one rebuild (R-889; REDESIGN.md, "Family 4"): it carries the tally fix, the
   cards at 60 s and 120 s (R-887) and the readings held over for want of a record. Built on a small set: first
   count the development set's games of each plan on each hall and add games where a plan is thin; full reads only
   at its checkpoints. A readability test of its own after it, which takes up what these tests left.

## Open for Denning
- Only the merge waits on his word, after the next readability test. No marking before the rebuild (45 of 61 cards
  ask to be marked again; the execution rows read in new words).
- Held for family 4's change (R-889), not built: the flag tally fix; cards at 60 s and 120 s (R-887); who began a
  cast under "Attempted, failed", a line for a player brought back by a resurrection skill, a flag for a sum whose
  parts reach nought early (the record holds none); Deep Wound left on him where no removal was a chance (2:04).
- Family 4 and the halls are ruled (R-874 to R-882; REDESIGN.md; notes 39). Not built. At the rebuild: Run again's
  gain (+1.6 at 60 s, +2.9 at 90 s, "better"; +3.2 at 180 s, "no clear difference"; R-856) spot by spot. After it,
  at every batch's report: REDESIGN.md, "What waits" (R-867).

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- The test again, NARROW, with no run of the engine (notes section 35; the night test's read of all 524 matches was
  HANDOFF's asking, for the report's file). Read from main the three games' rows and the cards (both engine 6de1048);
  only what this pass changed: every "Sum:" (overkill; "these parts come to N under nought ..."), "... is not told:
  ...", the heads of bursts, "Attempted, failed: a ... begun", "...'s Shadow Shroud was on him", "the start of the
  damage", the cards' "(lost to that cap)" and `changed` notes. Fault 7 (the opening's `t1`) is yours.
- No longer faults, his word: "blocking nothing" under Success (R-888); R-886; R-885. Checked, no fault: "flags
  level" at 옷옷옷옷 v RACK 2:13 (1:41 is the tally fault, held by R-889: do not raise it); "keeps 4" at Men v Crew
  27:11 (the Prot is alive again from 26:54); a death under a situation it took no part in (the `about`). The
  exporter: `KINDS` stands; check its patterns against the words above; run it again only on the rebuild's plays file.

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
