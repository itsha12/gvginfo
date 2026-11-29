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

## State (2026-11-29, evening: rulings to R-884; THE PASS OF WORDS IS DONE; main as pushed; `bundle-4` de6fae0)
- Main's engine is unchanged (SPEC.md). Bundle 4 is on `bundle-4` and lands in one piece, then one rebuild (R-322).
  521 MATCHES COUNT ON THE BRANCH (the line at 6 September, R-864; 564 on main until the merge) and three earlier
  games are read as tests only (R-866); 475 of the trained are left. Baseline `baseline-2026-11-15`. R-570 holds.
- The third trial held (run 46294479726 at 0ed4b7f; OPUS.md, "Run reports"). Since it, on `bundle-4`: de6fae0, the
  words the readability test of the afternoon asked for (notes sections 22 and 44, their last items), no reading
  moved. Checked on the development set against cd0fbc4 (plays the same byte for byte, every report file the same)
  and on a full read in the chat at de6fae0: 524 matches, 0 errors, THE DIGEST THE SAME ON ALL 524 (30,997 plays),
  323 Classic rows pass, all 8,913 deaths through the new words, the head agreeing with its lines on each.
- On main with the new words: the three games' execution rows (40 of 44 rows, words only) and the 63 Flag advice
  cards (from the full read: every figure, id, `changed` (45) and `gone` (6) as the third trial's; only the words of
  the similar-spots lines differ), and the Game review's two guides (`review.js`).
- His answers: R-883 (a death's faults are every fault line, one count in the rows, the head and the report), R-884
  (a death by one's own Death Pact Signet carries no death penalty: the replay's morale record already holds it).

## Next
1. Opus, now, no trial needed: the readability test again (the section by `learning.py families` on `bundle-4`, the
   cards and rows from main, the report's file after the exporter is run again); see "For Opus".
2. Fable's checks beside the merge: the exporter's changes (`match-report` 72a0e08, 52e354f); Opus's drafts in
   `docs/opus/` (the short `CLAUDE.md`, the register, section 44, the definitions; SPEC and METHODS at the close).
3. The merge only at his explicit word (two conflicts on paper, `CLAUDE.md` and `data/model/flag_cards.json`: keep
   main's); then one Train batch (he starts it, `add_batch` no, `trial` no): hours.
4. The rebuild read with him: the section side by side, the old kinds on the 475 trained matches against "before"
   on 506 (say so), which prices are kept (R-858), Run again spot by spot (R-856). Then (c), the old kinds retired
   (section 37; `pages_off.py` with them): Fable settles which old node models stay, whether Discovery resumes, the
   rest of the model page (the readability test's faults 3 and 7), the two lists (kept, retired) of the old engine's
   rulings in DEFINITIONS.md; the old engine's measurements come off the tactics page (R-873: say how many lines
   first). Then the archive branch and the deletions (R-865), GitHub's Node 24 actions (on one small run), then the
   faster runs (R-872; section 37).

## Open for Denning
- Only the merge waits on his word. His marks (45 of 61 cards ask to be marked again, the execution rows read in
  new words): no marking before the rebuild.
- Not built, a reading and not words, for a later bundled change if he wants it: a line on a death saying why Deep
  Wound left on him was no fault where no removal was a chance (Men v Crew 2:04, the Ranger: 100 from Deep Wound in
  the sum under "Nothing missed"); the record does not hold the reason today (notes section 44, last item).
- Family 4 and the halls are ruled (R-874 to R-882; REDESIGN.md, "Family 4: what it is to hold"); the vine seed can
  be read from the first crossing of the vine bridge (notes section 39). Not built.
- At the rebuild: Run again's gain (on 521 matches: +1.6 at 60 s, +2.9 at 90 s, "better"; +3.2 at 180 s, "no clear
  difference"; R-856) spot by spot. After it, at every batch's report: REDESIGN.md, "What waits" (R-867).

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- The exporter against de6fae0: the head still ends "Missed: ..." or "Nothing missed." and now names every kind of
  fault line in your `MISSED_WORDS`' words, in the lines' order (`execution.FAULT_LINES` is the same table: a new
  kind goes into both); "Sum:" now reads "N health of M at 0:40; ..."; a trigger line names the other team ("into
  Crew's Mesmer's Shame"); the cards' pattern `cases\): (no clear difference \(...\)|the data favours ...)` still
  matches, with " between the two best answers" or " over the next best" after it, and the team's own half may
  read "Crew held off: 5.3 win points under the best answer (+2.2 to +8.5), against ...". Run it again on a plays
  file of de6fae0 (`moments.py all`, 26 minutes on 2 cores) and check the page on those.

## Running it
- Local engine: `git fetch --depth 1 --no-filter origin +replays:refs/remotes/origin/replays`. `moments.py` and the
  gates need only Python; `cases.py` numpy and scikit-learn; the win model `interpret-core==0.7.8` and main's cache.
  On 2 cores: the development set 7 minutes (`moments.py all <file> --dev --jobs 2`), then every report and gate on
  it 11 (`FAMILIES_DEV=1 FAMILIES_KEEP_PLAYS=1 FAMILIES_NEW_DIGEST=1 tools/golden/families.sh run <work dir> <out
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
