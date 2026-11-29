# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. `CLAUDE.md` is loaded already: read this, then only the section of
`docs/ENGINE_NOTES.md` named beside the item you take up. The plan is `docs/REDESIGN.md`, the definitions
`docs/DEFINITIONS.md`, the rulings `docs/RULINGS.md` (search it), the history `docs/CHANGELOG.md`. For execution work
read `docs/EXECUTION.md` first: the catalogue of every why, its rules, and the order of work.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> check out `bundle-4` in a second worktree, then carry on with "Next".
> (If the clone leaves `bundle-4` untracked: `git fetch --depth=50 origin bundle-4:refs/remotes/origin/bundle-4`.)

## State (2026-11-29, 01:00: rulings to R-859; nothing running; `bundle-4` 42400c7, main as pushed)
- Main's engine is unchanged (SPEC.md). Bundle 4 is on `bundle-4` and lands in one piece, then one rebuild (R-322).
  564 matches count (R-477); 506 trained, the new code fits on 471. Baseline `baseline-2026-11-15`. R-570 holds.
- The last bundled change before the merge is BUILT, NOT YET RUN IN FULL (R-859; ENGINE_NOTES sections 20, 22, 44 and
  37, last items): the end of the match from the replay's own result; the sum of a death from the reading before its
  first hit; `flags_up_after` on flag plays; the readability fixes. Development set at each step: the plays compared,
  323 Classic rows pass. The digest, main's cards and rows and the `reports` files are still those of 04310c3.
- A TRIAL IS NOW THE FULL RUN (42400c7, not yet run on GitHub; section 37, last item): it also makes the win chance and
  main's cards and rows and keeps them, with its report files, on the branch `trial-output`; its plays file is in the
  artifact `families`. Its choice "new readings" makes the digest again where "yes" would fail on it. No chat runs
  the engine over every match any more. The Train batch's two per-match stages run on sixteen machines.
- The trial of f563834 is settled (far digits only). The removed knowledge pages stay off (`pages_off.py`). The merge
  on paper: one conflict, `CLAUDE.md` (keep main's). The branch `match-over` is spent: his to delete (a chat cannot).

## Next
1. He starts a trial: Actions, "Train batch", "Run workflow", "Use workflow from" = `bundle-4`, "Trial" = new
   readings. About 45 minutes. While it runs: his list of R-398 with Opus (step 3), the report page's look.
2. Opus (one chat, no engine run; "For Opus" below): read the run's summary and the branch `trial-output`; its
   `files/` to `bundle-4`, its `site/` to main (say how many marked cards ask to be marked again); the exporter's
   changes and the report's files; the readability test again. If a new step of the trial failed (they are tried in
   a chat only), say so in HANDOFF for Fable and fall back to a chat run for that part.
3. His list of R-398 (items 1, 2, 3's remainder, 6, 7, 8, 10; from `docs/opus/pre-training-drafts.md`), his word on
   each. The merge only at his explicit word; then one Train batch (he starts it, `add_batch` no, `trial` no): hours.
4. The rebuild read with him: the section side by side, the old kinds on 471 matches against "before" on 506 (say so),
   which prices are kept (R-858). Then (c), the old kinds retired (ENGINE_NOTES section 37; `pages_off.py` with them);
   Fable settles there which old node models stay, whether Discovery resumes, and the rest of the model page.

## Open for Denning
0. Held at his word (R-554): the cards for a flag in hand (R-553 to build) and a double run from the sender's side.
1. Run again's gain on unseen matches (+2.0 at 90 s, +3.3 at 180 s; R-856): to set out to him spot by spot at the rebuild.
2. Claude's readings in R-811 to R-817, R-822 to R-830, R-832, R-835, R-837, R-840, R-841, R-847, R-849: his to correct.
   No row for an even 6v6 and below. Wiki sync: his button before the retrain (R-765, R-398 item 6). R-673, R-576, R-575.

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus does a full run" is now the trial's)
- After his trial: `gh run view <id> --log --job <job>` for the gates; `git fetch --depth 1 origin
  trial-output:refs/remotes/origin/trial-output`. `README.md` names the commit; `trial_output.txt` what was made;
  `differ.txt` what moved in the report files; `files/data/model/*` (the reports, `plays_digest.json`,
  `families_run.json`) go to `bundle-4` as data files; `site/flag_cards.json` and `site/execution_rows.json` to
  main's `data/model/`; `winchance.json.gz` and the artifact's `plays.json.gz` (`gh run download <id> -n families`)
  are the exporter's inputs. With "new readings" the digest's difference is expected: say how many matches moved.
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
- Local engine: `git fetch --depth 1 --no-filter origin +replays:refs/remotes/origin/replays` (seconds). `moments.py`
  and the gates need only Python; `cases.py` numpy and scikit-learn; the win model `interpret-core==0.7.8` and main's
  cache (`cache.py sync pull`). On 2 cores, 7 GB: the development set 5 minutes (`moments.py all <file> --dev --jobs
  2`); a full run 84 (`tools/golden/families.sh run <work dir> <out dir> <main's review key>`; `cases.py winchance`
  apart), the machine to itself. `PYTHONDONTWRITEBYTECODE=1`; never edit an engine file while a run is going: take
  the "before" from another worktree at the old commit. After a change: `tools/golden/review.py score <file> --key
  <main>/data/model/review_key.json`, then `tools/golden/compare.py <before> <after>` (or `digest.py check`). The
  view's rows: `review.py execution <file> <main>/data/model/execution_rows.json 51683de9 d06ef3c7 c19f13e3`. Site
  check: `python3 -m http.server`, then playwright with `/usr/bin/google-chrome`. A run on GitHub: a chat cannot
  fetch its artifact; read the job's log (`gh run view <id> --log --job <job id>`).

## Cautions
- Never print or decode a sealed field in a chat. Don't merge `bundle-4` piecemeal (R-322). The branch's own
  `CLAUDE.md` and `docs/` are old copies: main's are kept up to date. `data/skills.json` is never edited by hand.
  `data/model/interrupt_worth.json` (branch) and `docs/EXECUTION.md`'s lists are one list: change both. Another chat
  may push to `bundle-4` or to main: fetch before every push. Say how many plays a fault's fix would move.
