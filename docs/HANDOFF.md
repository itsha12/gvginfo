# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. `CLAUDE.md` is loaded already: read this, then only the section of
`docs/ENGINE_NOTES.md` named beside the item you take up. The plan is `docs/REDESIGN.md`, the definitions
`docs/DEFINITIONS.md`, the rulings `docs/RULINGS.md` (search it), the history `docs/CHANGELOG.md`. For execution work
read `docs/EXECUTION.md` first: the catalogue of every why, its rules, and the order of work.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> check out `bundle-4` in a second worktree, then carry on with "Next".
> (If the clone leaves `bundle-4` untracked: `git fetch --depth=50 origin bundle-4:refs/remotes/origin/bundle-4`.)

## State (2026-11-29, 02:15: rulings to R-861; nothing running; main as pushed; `bundle-4` 42400c7 on GitHub)
- Main's engine is unchanged (SPEC.md). Bundle 4 is on `bundle-4` and lands in one piece, then one rebuild (R-322).
  564 matches count (R-477); 506 trained, the new code fits on 471. Baseline `baseline-2026-11-15`. R-570 holds.
- The last bundled change before the merge (R-859; ENGINE_NOTES sections 20, 22, 44 and 37) HAS HAD ITS TRIAL: run
  46230542465 at 42400c7, "new readings", 46 minutes, success; its output is on `trial-output`, Opus's to read. Until
  Opus puts its files on, the digest, main's cards and rows and the `reports` files are still those of 04310c3. A
  trial is the full run (section 37, last item); no chat runs the engine over every match.
- HIS TWO READING CHANGES ARE BUILT, NOT YET PUSHED, NOT YET RUN IN FULL (R-860, R-861; section 44, last item): one
  commit held in Fable's chat of 2026-11-29 until Opus's files of the first trial are on `bundle-4`, then pushed on
  top. A missed Deep Wound removal listed only where it, with what its skill heals or stops, would have saved him
  (Life Sheath read with its prot); a spike thrown at 300, read at its heaviest 3 s. Development set: no play moves
  (the digest holds), 323 Classic rows pass, every report ran; only `thrown`, its places in `execution`, `deaths`.
- The merge on paper: one conflict, `CLAUDE.md` (keep main's). The branch `match-over` is spent: his to delete.

## Next
1. Opus reads the first trial ("For Opus" below) and puts its `files/` on `bundle-4`, the new plays digest among them.
   Fable's commit goes on top. Then he starts the second trial: Actions, "Train batch", "Run workflow", "Use workflow
   from" = `bundle-4`, "Trial" = yes (not "new readings": no play moves, so the first trial's digest must hold on
   every match; a difference is a fault to bring to Fable). About 45 minutes.
2. Opus (no engine run): the second run's summary and `trial-output`; its `files/` to `bundle-4`, its `site/` to main
   (say how many marked cards ask to be marked again); the exporter's changes; the readability test again.
3. His list of R-398 (items 1, 2, 3's remainder, 6, 7, 8, 10; from `docs/opus/pre-training-drafts.md`), his word on
   each. The merge only at his explicit word; then one Train batch (he starts it, `add_batch` no, `trial` no): hours.
4. The rebuild read with him: the section side by side, the old kinds on 471 matches against "before" on 506 (say so),
   which prices are kept (R-858). Then (c), the old kinds retired (section 37; `pages_off.py` with them): Fable
   settles which old node models stay, whether Discovery resumes, and the rest of the model page.

## Open for Denning
0. Held at his word (R-554): the cards for a flag in hand (R-553 to build) and a double run from the sender's side.
1. Run again's gain on unseen matches (+2.0 at 90 s, +3.3 at 180 s; R-856): to set out to him spot by spot at the rebuild.
2. Claude's readings in R-860 and R-861 (a removal not told stays, 60 of 213 on the development set; a spike thrown at
   its heaviest 3 s): his to correct. The Aegis figures again from the second trial. No row for an even 6v6 and
   below. Wiki sync: his button before the retrain (R-765, R-398 item 6). R-673, R-576, R-575.

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus does a full run" is now the trial's)
- After his trial: `gh run view <id> --log --job <job>` for the gates; `git fetch --depth 1 origin
  trial-output:refs/remotes/origin/trial-output`. `README.md` names the commit; `trial_output.txt` what was made;
  `differ.txt` what moved in the report files; `files/data/model/*` (the reports, `plays_digest.json`,
  `families_run.json`) go to `bundle-4` as data files; `site/flag_cards.json` and `site/execution_rows.json` to
  main's `data/model/`; `winchance.json.gz` and the artifact's `plays.json.gz` (`gh run download <id> -n families`)
  are the exporter's inputs. With "new readings" the digest's difference is expected: say how many matches moved.
  The second trial: expect section J, the execution reports and one of his three games' rows (RACK v hdm 6:15) to differ.
- The exporter (Fable's one review, 2f68d33: sound; no blank from the cards' sentences). To change: (1) `ending` from
  the replay (the losing Guild Lord's `dt` is a Lord kill, else Lord damage), not the length: 32882ec3 is wrong (Lord
  dead at 27:53). (2) `in_hand`: from the case's `up_after` (`own`, `theirs`: the engine's `flag_up` at the end of
  the 180 s; say "its next flag is already up"), not the exporter's own rule. (3) THE CARDS' SENTENCES CHANGED
  (units): take `lead_change`, deaths and boosts from the case (`c["hard"]["180"]`), not the sentence (the pattern
  "flag lead -1.59 for" no longer matches and would go blank); show both looks' verdicts in the cards' words
  (`cases.VERDICT_WORDS`); stop when a card with a reading yields no alternatives. (4) `kind()` passes unknown first
  words as "info": keep the full table, stop on one not in it (R-460); show the lines' number, not `faults`. (5) Draw
  a moment at its own chance; a team's deaths from the list. (6) After the rebuild, price as the cards do.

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
