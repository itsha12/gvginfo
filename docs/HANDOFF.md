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

## State (2026-11-29, midnight: rulings to R-890; THE READABILITY TEST PASSES (Opus, late night); `bundle-4` 6de1048)
- Main's engine is unchanged (SPEC.md). Bundle 4 is on `bundle-4` and lands in one piece, then one rebuild (R-322).
  521 MATCHES COUNT ON THE BRANCH (R-864; 564 on main until the merge), three earlier games are tests only (R-866);
  475 of the trained are left. Baseline `baseline-2026-11-15`. R-570 holds. The third trial held (0ed4b7f); since it,
  words only (to 6de1048), checked on a full read: 524 matches, 0 errors, the digest the same on all 524 (30,997
  plays), 323 Classic rows pass. Main holds that read's 63 Flag advice cards and the three games' rows.
- Opus's late test (`docs/opus/readability-2026-11-29-late.md`) passes. Four small faults in the words, NOT fixed:
  a Sum with parts "not recorded" gives no figure for its verdicts (RACK v hdm 5:20, 6:15, 7:07, 7:44); Men v Crew
  27:20, a line's reason against its Sum; Men v NwAy 12:06, 42 as 41; HC v Team 10:23, "that cap" after two caps.
- Fable's review of what the merge needs (no engine file touched; CHANGELOG, midnight). Holds: the merge on paper
  (main 7cd5096) gives the two known conflicts only and leaves `docs/`, `knowledge/` and the site as main's; main's
  `data/skills.json` (the pull of 29 November) moves no play; the exporter to fae6b19, no fault; his list (R-398)
  done as far as it can be before the rebuild (notes 38). Not done: "Next" 1 and 2.
- Not in place, at his word (R-889): the flag tally fix (R-408; notes 22, its last item). R-890: he is not sure 60 s
  and 120 s are the right times for a card (R-887): chosen from a check first (REDESIGN.md, "Family 4").

## Next
1. Opus: `match-report` (fae6b19) no longer merges into main cleanly (the Mechanics tab came off): one conflict, the
   routes line of `assets/js/app.js` (keep `report: renderReport`, no `knowledge:` route). Rebase it on main; it goes
   to main with the merge (R-846). `reports` (0951ca1) is of fd84362: the exporter again on the rebuild's plays file.
2. Fable, a session of its own: Opus's `spec-draft.md` and `methods-draft.md`, NOT checked and older than R-859 to
   R-866 (both say 1 September). Before the merge by the plan (REDESIGN step 7) unless he moves it ("Open" 1).
   The four small faults above: now, or at family 4's test ("Open" 2).
3. The merge only at his explicit word (two conflicts, `CLAUDE.md` and `data/model/flag_cards.json`: keep main's);
   then one Train batch (he starts it: `add_batch` SET TO NO, its default is yes; `trial` no; hours).
4. The rebuild read with him (side by side; the old kinds on 475 trained matches against "before" on 506: say so;
   which prices are kept, R-858; Run again spot by spot, R-856). Then (c), the old kinds retired (section 37;
   `pages_off.py`): which old node models stay, whether Discovery resumes, the model page, DEFINITIONS' two lists,
   the old engine's measurements off the tactics page (R-873: say how many lines first); with it the leftovers
   (`assets/js/pages/meta.js`, `templates.js`, `data/model/lord_gvg.json`, README's pull date, REDESIGN's status
   line). Then the archive branch (R-865), Node 24 actions (one small run), the faster runs (R-872). The other
   drafts in `docs/opus/` gate nothing. His to delete: branches `mechanics-off`, `wiki-on-builds` (both merged).
5. Family 4, one bundled change and one rebuild (R-889; REDESIGN.md, "Family 4"): the tally fix, the cards' times
   once checked (R-890: what followed recorded every 30 s first), the readings held over. On a small set (count its
   games of each plan on each hall first); full reads at checkpoints; a readability test of its own after it.

## Open for Denning (put to him 2026-11-29, midnight)
- 1. SPEC and METHODS: checked and placed before the merge, as the plan has it, or once, at (c), when the old kinds
  go? Claude: once, at (c) (one check, not two; `CLAUDE.md` already says SPEC describes the old engine until then).
- 2. The four small word faults: a sixth pass now, or left to the test after family 4 (R-889)? Claude: left.
- 3. Whether the merge is ready (R-886): his to say, once Opus has rebased `match-report`. No marking before the
  rebuild (45 of 61 cards ask to be marked again; the execution rows read in new words).
- Held for family 4 (R-889), not built: the tally fix; the cards' times; the four readings for want of a record
  (REDESIGN.md, "Family 4"). Family 4 and the halls are ruled (R-874 to R-882), not built. After the rebuild, at
  every batch's report: REDESIGN.md, "What waits" (R-867).

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- "Next" 1 is yours. No further readability test is asked. No longer faults, his word: R-885, R-886, R-888; "flags
  level" at 옷옷옷옷 v RACK 1:41 (R-889). The exporter: `KINDS` stands; run it again only on the rebuild's plays file.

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
