# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. `CLAUDE.md` is loaded already: read this, then only the section of
`docs/ENGINE_NOTES.md` named beside the item you take up. The plan is `docs/REDESIGN.md`, the definitions
`docs/DEFINITIONS.md`, the rulings `docs/RULINGS.md` (search it), the history `docs/CHANGELOG.md`. For execution work
read `docs/EXECUTION.md` first: the catalogue of every why, its rules, and the order of work.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> check out `bundle-4` in a second worktree, then carry on with "Next".
> (If the clone leaves `bundle-4` untracked: `git fetch --depth=50 origin bundle-4:refs/remotes/origin/bundle-4`.)

## State (2026-11-29, 13:00: rulings to R-870; nothing running; main as pushed; `bundle-4` on GitHub cf2e024)
- Main's engine is unchanged (SPEC.md). Bundle 4 is on `bundle-4` and lands in one piece, then one rebuild (R-322).
  564 matches count today (R-477); 506 trained, the new code fits on 471. Baseline `baseline-2026-11-15`. R-570 holds.
- THE SECOND TRIAL HELD (run 46269439967 at bb9116d, read by Opus: `docs/OPUS.md`, "Run reports"): every gate, the
  digest the same on all 564. Its files are on `bundle-4` (cf2e024) and its cards and rows on main (d8bf5e8).
- THE WORDS THE READABILITY TEST ASKED FOR ARE MADE (`bundle-4` b20a65c; notes sections 22, 37, 44): the cards' "What
  followed" and second look, the Execution rows' context, kills and `faults`, "more than the N health", the families
  section. Development set against cf2e024: the plays file identical to the last record, 323 Classic rows pass, every
  report file the same; no marked card or row asks to be marked again for the words. b20a65c IS COMMITTED IN FABLE'S
  CHAT AND PUSHED ONLY AT HIS WORD: if `origin/bundle-4` does not hold it, ask him, or make it again from those notes.
- HIS LIST OF R-398 IS GONE THROUGH (R-863 to R-870; notes section 38): the wiki pull done (nothing for the engine),
  the register's review in `docs/DEFINITIONS.md` (last section), what waits in REDESIGN.md ("What waits, and when").

## Next
1. His word to push b20a65c (words only).
2. Fable, on `bundle-4`, before the merge: THE COUNTING LINE AT 6 SEPTEMBER (R-864) WITH THREE EARLY GAMES KEPT AS
   TESTS ONLY (R-866; notes section 38, last item): `common.TRAIN_FROM` and `PICK_FROM`, every reader of
   `replay_ids()`, the three games still read by `moments.py all` and the gates and kept out of every case, figure
   and training set; `CLAUDE.md`'s line and METHODS "Which matches count". Put the approach to him first. Development
   set, then pushed at his word. 43 of 564 go (521 left); the digest must hold on every match left.
3. He starts the third trial (Actions, "Train batch", "Use workflow from" = `bundle-4`, "Trial" = yes; about 45
   minutes). Opus reads it as before: `files/` to `bundle-4`, `site/` to main (say how many marked cards ask again),
   the exporter run again, the readability test again (the model page's glossary and old node models wait for (c)).
4. The merge only at his explicit word (two conflicts on paper, `CLAUDE.md` and `data/model/flag_cards.json`: keep
   main's); then one Train batch (he starts it, `add_batch` no, `trial` no): hours.
5. The rebuild read with him: the section side by side, the old kinds on the trained matches against "before" on 506
   (say so), which prices are kept (R-858), Run again spot by spot (R-856). Then (c), the old kinds retired (section
   37; `pages_off.py` with them): Fable settles which old node models stay, whether Discovery resumes, the rest of the
   model page, and the two lists (kept, retired) of the old engine's rulings in DEFINITIONS.md. Then the archive
   branch and the deletions (R-865), and GitHub's Node 24 actions (Opus's proposal: the timing is right, after the
   rebuild's Train batch; the versions are checked against each action's release notes then, on one small run).

## Open for Denning
- Now: his word to push (Next 1) and on the approach to the counting line (Next 2). At the rebuild: Run again's gain
  (+2.0 at 90 s, +3.3 at 180 s; R-856) spot by spot. At every batch's report after it: REDESIGN.md, "What waits"
  (R-867). Aegis at 300 was given to him (already on him as the first skill lands fails, 77 spikes, and waits).

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- After his third trial: as for the second (`gh run view <id> --log --job <job>`; `git fetch --depth 1 origin
  trial-output:refs/remotes/origin/trial-output`; `files/data/model/*` to `bundle-4`, `site/*` to main's
  `data/model/`). Expect every report's counts to fall (521 matches) and the digest to hold on the matches left.
- The exporter: the cards' flag sentences now read "X's flag still out at the end of the 180 s (it goes in later, at
  11:36)" and the second look "Second look, 30 s in (nobody sent by 15 s)"; the rows' `faults` is the fault lines'
  number; a situation's `context` reads "killed 3 with its 15 spikes and did 71 damage a living player of its own
  every 10 s". Check the report page on them; run the exporter again after the third trial.
- The register (R-870; no ruling renumbered, no line's words changed): (1) draft, in `docs/opus/definitions-draft.md`
  for Fable's check, the definition lines of the twenty rulings DEFINITIONS.md lists as "not yet under their topic"
  (R-326, R-328, R-332, R-333, R-336, R-337, R-343, R-344, R-346 to R-349, R-352, R-353, R-361, R-366, R-367, R-413,
  R-415, R-659), each with its *As built* from the notes and `common.py` on `bundle-4`; (2) split the heading over
  R-779 to R-842 by session; (3) where a ruling carries "amended by", see that DEFINITIONS.md cites the amending one.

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
