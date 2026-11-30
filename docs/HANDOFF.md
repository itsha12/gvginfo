# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. Every question that waits on his word is written under "Open for Denning"
with the number it was put to him under and enough of its words that "3. Yes" can be matched here, with nothing
else to read. `CLAUDE.md` is loaded already: read this, then only the section of `docs/ENGINE_NOTES.md` named beside
the item you take up. Plan `docs/PLAN.md` (family 4 and "What waits": `docs/REDESIGN.md`), definitions `docs/DEFINITIONS.md`, rulings `docs/RULINGS.md` (search
it), history `docs/CHANGELOG.md`. For execution work read `docs/EXECUTION.md` first: every why, its rules, the order.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> then carry on with "Next", in the lane I name (Reading, Sentences, Report or Background).

## State (2026-11-30, later afternoon: rulings to R-906; THE PLAN IS `docs/PLAN.md`; ROUND 1'S READING LIST IS BUILT ON `round1-reading`, NOT ON MAIN)
- **This file is the Reading lane's, on `round1-reading`** (cut from main 4af4af9); main's handoff is as the chat
  before left it (question 2). A Reading chat checks the branch out before anything else.
- The engine on main: the last Train batch (46456134219, main c225144) read 524 matches, 521 counted, 30,997 plays,
  323 Classic rows, 15 truths. The faster runs are on main (R-902, R-905: a trial 17 minutes). One price, the
  stand-in's (R-904). A stored replay counts only once a Train batch has taken it in (`counted.json`, R-901).
- Round 0 is open in two items, neither the Reading lane's: the short `CLAUDE.md` (drafts in `docs/opus/`, a Fable
  chat checks it) and Opus's "Fetch replays" for the 549 wanted, then the henchman check. The Reading lane and the
  fetch do not touch each other (checked: CHANGELOG, this session).

## Next, Reading lane: what is left of round 1's list (built so far: notes 22 last two items, 24 last two, 44 last item)
Built on `round1-reading`, checked on the development set against main 4af4af9 (6,933 plays, none gone or new, 323
Classic rows, every gate and report of `families.sh`): the usual rank over the matches that count (R-906a); the flag
tally (R-408: 636 plays hold a flag-lead figure that moves, 5 change a test); a death's record (who began a cast, a
player brought back by a resurrection skill, the walk of the sum, why Deep Wound left on him was no fault, a missed
heal at later starts); what followed each play every 30 s (`followed`, R-890); the digest's third hash (R-906b).
1. Nothing more is to be built before the checkpoint unless he adds to the list. The checkpoint (his word): the lanes
   merged, one trial ("new readings": it makes the digest again), the merge, one Train batch with the fetched matches.
2. At the checkpoint, the Reading lane's own: his report marks (`data/model/report_marks.json`) into the review key;
   the Execution view's rows on main written again with their `about` (it says "a resurrection is not said": now it
   is), said to him first, since his marks are on them; the count on every match of the base res clock (question 1).

## For the Sentences lane (second Fable chat; `cases.py` is not touched by the Reading lane)
- `followed` (beside each play's `after`): the same record at 30, 120 and 150 s (a boost: 30, 60, 120, 150 s); with
  `after`, every 30 s to 180 s. It is for REDESIGN.md's check of the times a card is read at (steps 2 to 5), once
  round 1's trial has written it for every match. The flag lead moved on 636 of the set's plays, so the cards'
  matching moves: cards are written again at the checkpoint.
- The opening's "hand it on or keep it" (worse at 8:00 on the last batch): the reading holds on the set (48 handed on,
  42 of them hand-offs as R-580 reads one, 2 doubtful: Men v Crew 0:22 to 1:23, Team v BcS 0:13 to 0:41). The doubt is
  the question (a choice 17 s in, priced 8 minutes on, by builds that differ with the choice): no card on it as it is.
- New fields: a death's `walk`, `raised`, `dw_left`, a fifth item in `begun`; an attempt's `prots_by`, `heals_by`, `dw_why`.

## Decided by Claude this round (his to overrule)
- The usual rank is read over `common.replay_ids()` (taken in, from 6 September, no henchman game); a thin one is
  left as measured (Pensive Guardian reads 2 on five carriers, 12 on the listed matches).
- `followed` is a key of its own holding only the times `after` lacks, so no card can read it by accident; the new
  lines begin "Context:" and "No fault", kinds the report's exporter knows, so the Report lane changes nothing.
- A missed heal is tried at later starts, a prot is not; a resurrection is told from a finished cast of a skill tagged
  as one, up to 2 s before he is found alive; the digest's third hash fails nothing against a digest made before it.

## Open for Denning
1. **The base res is early on the stored clock in some matches.** In 3 of the 82 development matches (Men v Apes,
   옷옷옷옷 v Men, QenK v Fun) the dead come back 10 to 13 s before the two-minute mark; in 78 others on it or up to 2 s
   before. Every base res reading is that far out in those three. (a) Count it on every match at round 1's trial and
   put the fix on round 2's list (recommended: the base res goes into the report then); (b) leave it. Not fixed.
2. **Main's handoff:** put the Reading lane's part of this file on main now (documents only), or at the checkpoint?
- His to delete (a chat cannot), all merged or done: the branches `bundle-4`, `match-report`, `report-prototype`,
  `mechanics-off`, `wiki-on-builds`, `baseline-2026-11-15`, `plan-report-first`, `round0-reading`, `report-marks`.

## For Opus (Fable never edits `docs/OPUS.md`)
- Until the henchman check is committed a run prints "N stored replays have not been read for henchmen": harmless.
  `benchmarks.py` reads every stored replay by design: no rebuild of its tables before the checkpoint. At round 1's
  trial the plays differ from main's digest in every match, as they must (`followed`), and a third line is "not compared".

## Running it
- Local engine: `git fetch --depth 1 --no-filter origin +replays:refs/remotes/origin/replays`; `pip install
  interpret-core==0.7.8`. On 2 cores the development set 5 to 7 minutes (`moments.py all <file> --dev --jobs 2`), then
  every report and gate 9 (`FAMILIES_DEV=1 FAMILIES_NEW_DIGEST=1 tools/golden/families.sh run <work dir> <out dir> <main's
  review key>`; `FAMILIES_KEEP_PLAYS=1` keeps a plays file only where `families.sh` itself read it). `PYTHONDONTWRITEBYTECODE=1`;
  never edit an engine file while a run is going: run from a second worktree, the "before" from a third at main. After
  a change: `tools/golden/review.py score <file> --key <main>/data/model/review_key.json`, then `tools/golden/compare.py
  <before> <after>` (`--skip lead,lead_change,flag_lead,lead_band,followed` shows what else moved).

## Cautions
- Never print or decode a sealed field in a chat. No engine change on main piecemeal: a round's changes are built
  on its lanes' branches and land in one piece (R-322, R-898). A chat changes only its lane's files (R-900). `data/skills.json` is never edited by hand. `data/model/interrupt_worth.json`
  and `docs/EXECUTION.md`'s lists are one list: change both. Another chat may push to main: fetch before every push. Say how many plays a fault's fix would move.
