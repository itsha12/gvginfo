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

## State (2026-11-29, 15:15: rulings to R-882; THE THIRD TRIAL HELD; main as pushed; `bundle-4` cd0fbc4)
- Main's engine is unchanged (SPEC.md). Bundle 4 is on `bundle-4` and lands in one piece, then one rebuild (R-322).
  521 MATCHES COUNT ON THE BRANCH (the line at 6 September, R-864; 564 on main until the merge) and three earlier
  games are read as tests only (R-866); 475 of the trained are left. Baseline `baseline-2026-11-15`. R-570 holds.
- The third trial held (run 46294479726 at 0ed4b7f; Opus's report in OPUS.md, "Run reports"): 524 read, the digest
  the same, 323 Classic rows pass, 15 of 15 truths. Its files: `bundle-4` cd0fbc4, main 6881960; `reports` 83407c3
  (519 matches). The Mechanics tab is off main (34e590e). His list of R-398 is gone through (R-863 to R-870).
- The readability test after it does not pass, two thirds clean (`docs/opus/readability-2026-11-29-pm.md`, ten
  faults). Its fault 1 (morale against deaths) is words, not a reading: the replay's own morale record gives no
  death penalty to the player killed by his own Death Pact Signet (Men v Crew 3:41, Men's Derv: his next death, at
  24:00, is recorded -15). One match looked at: count it over the set before the card's words change (R-707).

## Next (put to him 2026-11-29, afternoon; his word decides between 1 and 2)
1. Recommended: one pass of words on `bundle-4` before the merge, Fable's (one chat), no reading to move (the
   development set's plays identical, 323 Classic rows, or the change is taken out): the card's morale sentence
   (fault 1); the rows and the head's count of faults against the report's (2: his word wanted, below); the 12:23
   card's two comparisons said apart (4); the team on every other player's role, "himself", "energy 30 to 51" (5);
   the death sums at 27:20 and 27:06 and the Deep Wound line (6); the small ones (8). Fault 9 (옷옷옷옷 v RACK 2:13,
   "RACK 3 v 옷옷옷옷 8" with the 8 Monk already running) is looked at first: if it is a reading, it is said to him
   with how many plays it would move, and not fixed in this pass. Faults 3 and 7 (the model page) wait for (c).
   `cases.py` and `execution.py` are in the measurement key: words changed after the rebuild cost a full read.
2. Or the merge as it stands, the words in the next bundled change.
3. Beside the merge, Fable's checks: the exporter's changes (`match-report` 72a0e08, 52e354f); Opus's drafts in
   `docs/opus/` (the short `CLAUDE.md`, the register, section 44, the definitions; SPEC and METHODS at the close).
4. The merge only at his explicit word (two conflicts on paper, `CLAUDE.md` and `data/model/flag_cards.json`: keep
   main's); then one Train batch (he starts it, `add_batch` no, `trial` no): hours.
5. The rebuild read with him: the section side by side, the old kinds on the 475 trained matches against "before"
   on 506 (say so), which prices are kept (R-858), Run again spot by spot (R-856). Then (c), the old kinds retired
   (section 37; `pages_off.py` with them): Fable settles which old node models stay, whether Discovery resumes, the
   rest of the model page, the two lists (kept, retired) of the old engine's rulings in DEFINITIONS.md; the old
   engine's measurements come off the tactics page (R-873: say how many lines first). Then the archive branch and
   the deletions (R-865), GitHub's Node 24 actions (on one small run), then the faster runs (R-872; section 37).

## Open for Denning
1. Before the merge: the pass of words first (recommended), or the merge as it stands?
2. Does a player killed by his own Death Pact Signet (his pacted player died) take no death penalty? The replay
   says none (above). If so the card says "a death is -15, a death by one's own Death Pact none".
3. The count of faults on a death: the report counts every fault line (his word for the report), the Game review's
   rows and the engine's head only missed and late chances (Men's 7 Monk 0:42: 6 against 4). Recommended: every
   fault line everywhere; or the head says "Missed chances:".
- His marks (45 of 61 cards ask to be marked again, 34 of 37 rows read differently): no marking before the rebuild.
- Family 4 and the halls are ruled (R-874 to R-882; REDESIGN.md, "Family 4: what it is to hold"); the vine seed can
  be read from the first crossing of the vine bridge (notes section 39). Not built.
- At the rebuild: Run again's gain (15 s after our cap, on 521 matches: +1.6 at 60 s and +2.9 at 90 s, "better";
  +3.2 at 180 s, "no clear difference"; R-856) spot by spot. After it, at every batch's report: REDESIGN.md, "What
  waits" (R-867).

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- Nothing new until his word on "Next". A pass of words needs no trial: the cards, the rows, the exporter and the
  readability test again come with the rebuild's files (the morale sentence and the count of faults may change).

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
