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

## State (2026-11-29, night: rulings to R-887; THE FOURTH PASS OF WORDS IS DONE; main as pushed; `bundle-4` fd84362)
- Main's engine is unchanged (SPEC.md). Bundle 4 is on `bundle-4` and lands in one piece, then one rebuild (R-322).
  521 MATCHES COUNT ON THE BRANCH (the line at 6 September, R-864; 564 on main until the merge) and three earlier
  games are read as tests only (R-866); 475 of the trained are left. Baseline `baseline-2026-11-15`. R-570 holds.
- The third trial held (run 46294479726 at 0ed4b7f). Since it, words only: de6fae0, then fd84362 (the evening
  test's words: notes sections 22 and 44, their last items), checked on the development set (plays byte for byte)
  and on a full read: 524 matches, 0 errors, THE DIGEST THE SAME ON ALL 524 (30,997 plays), 323 Classic rows pass.
- On main at fd84362: the 63 Flag advice cards (every figure, id, `changed` (45), `gone` (6) as before), the three
  games' execution rows (23 of 44 in new words), the Game review's guides. The exporter's changes checked: no fault.
- His answers: R-885 (Deep Wound gives back up to 100 health as it ends: the sum is right), R-886 (the cards' verdict
  at 180 s stays as written, no "a reading, not advice" on the card, for now), R-887 (cards at 60 s and 120 s in place
  of 180 s at some point, possibly after the merge: a reading change, not built).

## Next
1. Opus, now, no trial needed: the readability test again, on the cards and rows from main and the report's file
   after the exporter is run again (the families section passed whole: not read again); see "For Opus".
2. He reads its result and says whether the merge is ready (R-886).
3. Fable, in a session of its own: Opus's drafts in `docs/opus/` (300 KB; SPEC and METHODS at the close). Not checked.
4. The merge only at his explicit word (two conflicts on paper, `CLAUDE.md` and `data/model/flag_cards.json`: keep
   main's); then one Train batch (he starts it, `add_batch` no, `trial` no): hours.
5. The rebuild read with him: the section side by side, the old kinds on the 475 trained matches against "before"
   on 506 (say so), which prices are kept (R-858), Run again spot by spot (R-856). Then (c), the old kinds retired
   (section 37; `pages_off.py` with them): Fable settles which old node models stay, whether Discovery resumes, the
   rest of the model page (the test's fault 6), the two lists (kept, retired) of the old engine's rulings in
   DEFINITIONS.md; the old engine's measurements come off the tactics page (R-873: say how many lines first). Then
   the archive branch and the deletions (R-865), GitHub's Node 24 actions (one small run), the faster runs (R-872).

## Open for Denning
- Only the merge waits on his word, after the next readability test. His marks (45 of 61 cards ask to be marked
  again, the execution rows read in new words): no marking before the rebuild.
- Asked 2026-11-29, night, not answered: "1. A prot that landed and blocked nothing is listed under Success
  ('Success: Prot cast Shield Guardian 1.9 s before the first big hit, blocking nothing', Men v Crew 2:04): keep it
  there, or give such a cast a line of its own?" (a new line's beginning goes into the exporter's table too).
- Not built, readings and not words, for a later bundled change if he wants them: cards at 60 s and 120 s (R-887);
  who began a cast under "Attempted, failed" and a line for a player brought back by a resurrection skill (the
  record holds neither); why Deep Wound left on him was no fault where no removal was a chance (Men v Crew 2:04).
- Family 4 and the halls are ruled (R-874 to R-882; REDESIGN.md, "Family 4"; the vine seed: notes 39). Not built.
- At the rebuild: Run again's gain (on 521 matches: +1.6 at 60 s, +2.9 at 90 s, "better"; +3.2 at 180 s, "no clear
  difference"; R-856) spot by spot. After it, at every batch's report: REDESIGN.md, "What waits" (R-867).

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- The test again at fd84362. No longer faults, his word: the verdict at 180 s with no caveat on the card (R-886);
  Deep Wound counted in the sum (R-885; the rows' `about` says it). Checked, no fault: the flag lead moving with no
  cap (the tally of R-408; the cards' `about` says what it counts). Fault 6 (the model page) waits for (c).
- The exporter against fd84362: no line begins in a new way (`KINDS` stands); the cards' patterns still match. For
  the cards' new words call `CS.card(s, i, K, M, B, CS.runners(C, M), D)` (all from `CS.build`): the spot then ends
  "chance of winning 32% (16% at 0:00)." and a late runner is named; `rec["no_second"]` is the "No second look"
  note. "Sum:" may end "; the replay did not record N of the health he got back (...) and N of the damage he took"
  or "; N given back as Deep Wound ended". Run it again on a plays file of fd84362 (33 minutes on 2 cores).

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
