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

## State (2026-11-29, late night: rulings to R-888; THE FIFTH PASS OF WORDS IS DONE ON THE DEVELOPMENT SET; `bundle-4` 6de1048)
- Main's engine is unchanged (SPEC.md). Bundle 4 is on `bundle-4` and lands in one piece, then one rebuild (R-322).
  521 MATCHES COUNT ON THE BRANCH (R-864; 564 on main until the merge), three earlier games are tests only (R-866);
  475 of the trained are left. Baseline `baseline-2026-11-15`. R-570 holds. The third trial held (0ed4b7f).
- Since the trial, words only: de6fae0, fd84362, 6de1048 (the night test's words: notes sections 22 and 44, their last
  items), checked on the development set only (the plays file byte for byte, 323 Classic rows). NOT YET: the full
  read. On main at 6de1048: the three games' execution rows (39 of 44 in new words) and the guide; the 63 Flag advice
  cards are still fd84362's (no "(lost to that cap)", and 18 `changed` notes not yet corrected).
- A READING FAULT FOUND, NOT IN PLACE: the flag tally (R-408) counts one runner twice where his flag lies on the
  ground and he stands by his spawn (notes section 22, its last item: the two-line fix and what it moves). His
  answers this session: a fifth pass; another Opus test after it; R-888 ("blocking nothing" stays under Success).

## Next
1. His word on the flag tally ("Open for Denning"), then Fable in one session. "Before the merge": the fix as a commit
   of its own (the development set against 6de1048: only the flag-lead keys and 5 plays' tests may differ), he starts
   a Trial (55 minutes), Opus reads it and writes the cards and rows to main. "After the merge": a full read at
   6de1048 in the chat (33 minutes, the digest the same on all 524) and the cards on main from it.
2. Opus: the readability test again, narrow ("For Opus"). He reads its result and says whether the merge is ready.
3. Fable, in a session of its own: Opus's drafts in `docs/opus/` (300 KB; SPEC and METHODS at the close). Not checked.
4. The merge only at his explicit word (two conflicts, `CLAUDE.md` and `data/model/flag_cards.json`: keep main's);
   then one Train batch (he starts it, `add_batch` no, `trial` no; hours). The exporter again on its plays file.
5. The rebuild read with him (side by side; the old kinds on 475 trained matches against "before" on 506: say so;
   which prices are kept, R-858; Run again spot by spot, R-856). Then (c), the old kinds retired (section 37;
   `pages_off.py`): Fable settles which old node models stay, whether Discovery resumes, the rest of the model page,
   DEFINITIONS' two lists (kept, retired); the old engine's measurements off the tactics page (R-873: say how many
   lines first). Then the archive branch (R-865), GitHub's Node 24 actions (one small run), the faster runs (R-872).

## Open for Denning
- Put to him 2026-11-29, late night, not answered: "Your call: fix it before the merge, or after?" (the following
  runner counted twice in the flag tally; 옷옷옷옷 v RACK 1:12 to 1:41). Before (recommended): one more Trial he starts,
  the cards written again. After: with R-887's change; the rebuild miscounts about 4% of flag decisions until then.
- The merge waits on his word, after the next readability test. No marking before the rebuild (45 of 61 cards ask
  to be marked again; the execution rows read in new words).
- Not built, readings, for a later bundled change if he wants them: cards at 60 s and 120 s (R-887); who began a
  cast under "Attempted, failed", a line for a player brought back by a resurrection skill, a flag for a sum whose
  parts reach nought early (the record holds none); Deep Wound left on him where no removal was a chance (2:04).
- Family 4 and the halls are ruled (R-874 to R-882; REDESIGN.md; notes 39). Not built. At the rebuild: Run again's
  gain (+1.6 at 60 s, +2.9 at 90 s, "better"; +3.2 at 180 s, "no clear difference"; R-856) spot by spot. After it,
  at every batch's report: REDESIGN.md, "What waits" (R-867).

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- The test again, NARROW, with no run of the engine (notes section 35; the night test's read of all 524 matches was
  HANDOFF's asking, for the report's file). Read from main the three games' rows (engine 6de1048) and, once written,
  the cards; only what this pass changed: every "Sum:" (overkill; "these parts come to N under nought ..."), "... is
  not told: ...", the heads of bursts, "Attempted, failed: a ... begun", "...'s Shadow Shroud was on him", "the start
  of the damage", the cards' "(lost to that cap)" and `changed` notes. Fault 7 is yours.
- No longer faults, his word: "blocking nothing" under Success (R-888); R-886; R-885. Checked, no fault: "flags
  level" at 옷옷옷옷 v RACK 2:13; "keeps 4" at Men v Crew 27:11 (the Prot is alive again from 26:54); a death under
  a situation it took no part in. The exporter: `KINDS` stands; check its patterns against the words above.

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
