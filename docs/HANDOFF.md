# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. Every question that waits on his word is written under "Open for Denning"
with the number it was put to him under and enough of its words that "3. Yes" can be matched here, with nothing
else to read. `CLAUDE.md` is loaded already: read this, then only the section of `docs/ENGINE_NOTES.md` named beside
the item you take up. Plan `docs/PLAN.md` (family 4 and "What waits": `docs/REDESIGN.md`), definitions `docs/DEFINITIONS.md`, rulings `docs/RULINGS.md` (search
it), history `docs/CHANGELOG.md`. For execution work read `docs/EXECUTION.md` first: every why, its rules, the order.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> then carry on with "Next", in the lane I name (Reading, Sentences, Report or Background).

## State (2026-11-30, 15:00: rulings to R-907; THE PLAN IS `docs/PLAN.md`; ROUND 1'S READING AND SENTENCES LANES ARE BUILT ON THEIR BRANCHES, NOTHING OF ROUND 1 IS ON MAIN)
- Main is as round 0 left it: the last Train batch (46456134219) read 524 matches, 521 counted, 30,997 plays, 323
  Classic rows; one price, the stand-in's (R-904); a replay counts only once a Train batch has taken it in (R-901).
- **Round 0, two items open.** The short `CLAUDE.md` (drafts in `docs/opus/`; a Fable chat checks it; no lane owns
  it). "Fetch replays" for the 549 wanted (Opus; run 46486616049 going at 15:00, 46486686828 waiting behind it), then
  the henchman check (`integrity.py henchmen`, committed to main). No lane's work touches the fetch (checked).
- **Round 1, Reading lane: built on `round1-reading`** (notes 22 last two items, 24 last two, 44 last item, there).
  The usual rank of a prot over the counted matches (R-906a); the flag tally (R-408: a flag-lead figure moves on 636
  of the development set's 6,933 plays, 5 change a test); a death's record (who began a failed cast, a player brought
  back by a resurrection skill, why a save is not told, why Deep Wound left on him was no fault, a missed heal at later
  starts); what followed each play every 30 s (`followed` beside `after`, R-890: no card reads it); the digest's third
  hash (R-906b); the base res against the stored clock, a record (R-907). No play gone or new, 323 Classic rows.
- **Round 1, Sentences lane: built on `round1-sentences`** (`cases.py` only; notes 24 last item, there). `cases.py
  accounts`, and `cases.accounts(D, M, B)` for the exporter: a split and its answer, the opening and a push on a
  flagger as sentences, with the chance of winning before and after and what the stand-in's change was made of (R-903,
  R-904); a trade line on every split (his reading of 14:29: tactics `S42`). The older reports print the same to the byte.
- **Round 1, Report lane (Opus): no branch yet.** Those parts on the page, from `cases.accounts`, with their marking rows.
- **The two lanes together (tried locally, nothing pushed):** the code merges with no conflict and `cases.py accounts`
  runs on the Reading lane's plays. Three documents conflict, both lanes having added at the same place: the
  CHANGELOG and ENGINE_NOTES (section 24's end) keep both sides; HANDOFF.md is this file, main's.

## Next
1. **Report (Opus):** round 1's parts on the report page from `cases.accounts(D, M, B)` (its docstring names every
   field), on a branch. It can be built on the Sentences lane's branch and a development set read; it needs no trial.
2. **Background (Opus):** when the fetch ends, the henchman check, committed to main. Then round 0's fetching is done.
3. **The checkpoint, at his word (a Fable chat, Reading lane):** the lanes merged on one branch `round1`; `cases.py
   accounts` made a step of `tools/golden/families.sh`; the development set once more; one trial on GitHub ("new
   readings": the plays differ from main's digest in every match, as they must with `followed`); the merge into main;
   one Train batch with `add_batch` = yes (the fetched matches, R-901); the exporter; five reports for him to mark.
4. **At the checkpoint, the Reading lane's own:** his report marks (`report_marks.json`) into the review key; the
   Execution view's rows and the cards written again, said to him first; the trial's line on the base res (R-907).
5. **Sentences, after the trial:** REDESIGN.md's check of the times a card is read at (steps 2 to 5), on `followed`.

## Decided by Claude this round (his to overrule)
- Reading: the usual rank is over `common.replay_ids()`, a thin one left as measured (Pensive Guardian reads 2 on five
  carriers); `followed` holds only the times `after` lacks; a death's new lines begin "Context:" and "No fault", kinds
  the exporter knows; a missed heal is tried at later starts, a prot is not; a resurrection is told from a finished
  cast of a skill tagged as one; the base res is "off the mark" from 3 s; the opening's hand-on reading is left.
- Sentences: an account reads 180 s on, as a card; a price part under 0.05 points is unsaid; "hardly moved" is under 1
  point; a split "lost flags elsewhere" from 0.35 of a flag. Round 0: the counted list is its own file.

## Open for Denning
- Nothing waits on his word but the checkpoint itself ("Next", 3). Answered today: the base res clock (R-907: count
  it at round 1's trial, the fix, an offset for those matches, on round 2's list); the handoff on main (this file).
- His to delete (a chat cannot), all merged or done: the branches `bundle-4`, `match-report`, `report-prototype`,
  `mechanics-off`, `wiki-on-builds`, `baseline-2026-11-15`, `plan-report-first`, `round0-reading`, `report-marks`.

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- After the fetch, the henchman check; until it is committed a run prints "N stored replays have not been read for
  henchmen" (harmless). `benchmarks.py` reads every stored replay by design: no rebuild of its tables before the checkpoint.
- Round 1's page parts: `cases.accounts(D, M, B)` on `round1-sentences`. A death's new lines need nothing of the exporter.
- At round 1's trial: the plays differ from the digest in every match (expected), a third digest line reads "not
  compared", and the read's log ends with a line on the base res clock (R-907): pass that line on to him as it stands.

## Running it
- Local engine: `git fetch --depth 1 --no-filter origin +replays:refs/remotes/origin/replays`; `pip install
  interpret-core==0.7.8`. On 2 cores the development set and every report and gate take about 15 minutes
  (`FAMILIES_DEV=1 FAMILIES_NEW_DIGEST=1 tools/golden/families.sh run <work dir> <out dir> <main's review key>`; the
  reading alone: `moments.py all <file> --dev --jobs 2`). `PYTHONDONTWRITEBYTECODE=1`; never edit an engine file while
  a run is going: run from a second worktree, the "before" from a third at main. After a change: `tools/golden/review.py
  score <file> --key <main>/data/model/review_key.json`, then `tools/golden/compare.py <before> <after>` (`--skip
  lead,lead_change,flag_lead,lead_band,followed` shows what else moved).

## Cautions
- Never print or decode a sealed field in a chat. No engine change on main piecemeal: a round's changes are built
  on its lanes' branches and land in one piece (R-322, R-898). A chat changes only its lane's files (R-900). `data/skills.json` is never edited by hand. `data/model/interrupt_worth.json`
  and `docs/EXECUTION.md`'s lists are one list: change both. Another chat may push to main: fetch before every push. Say how many plays a fault's fix would move.
