# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. Every question that waits on his word is written under "Open for Denning"
with the number it was put to him under and enough of its words that "3. Yes" can be matched here, with nothing
else to read. `CLAUDE.md` is loaded already: read this, then only the section of `docs/ENGINE_NOTES.md` named beside
the item you take up. Plan `docs/PLAN.md` (family 4 and "What waits": `docs/REDESIGN.md`), definitions `docs/DEFINITIONS.md`, rulings `docs/RULINGS.md` (search
it), history `docs/CHANGELOG.md`. For execution work read `docs/EXECUTION.md` first: every why, its rules, the order.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> then carry on with "Next", in the lane I name (Reading, Sentences, Report or Background).

## State (2026-11-30, midday: rulings to R-904; THE PLAN IS `docs/PLAN.md`; ROUND 0, SETTING UP, IS OPEN)
- His review of the whole project (R-897 to R-904): the match report is the output; work goes in rounds (one bundle,
  one checkpoint, one marking by him on the report); two or three lanes at once, by the files a chat may change;
  Claude decides the small items and lists them; matches are fetched in the background and trained at a checkpoint.
- The engine: the old decision kinds, node models, causal map, Discovery and TQs are off main (R-893, R-894: one copy,
  the branch `archive-old-engine`); the deaths model stays. The changed workflow has run (R-895; run 46456134219 on
  main c225144, 66 min, 31 jobs, commit 0cbc700): 524 matches read, 521 counted, 30,997 plays, the plays the same on
  every match, 323 Classic rows, 15 truths, no Node 20 warning. Of sixty held-out tests on the stand-in: 14 better,
  25 no clear difference, 1 worse (the opening's "hand it on or keep it" at 8:00), 20 too few.
- The report today: deaths and the flag cards (their run and our answer, running again). Splits, pushes, the base
  res, the Lord push and the opening are read by the engine and stand as one line each (`docs/PLAN.md`, 1).

## Next: round 0, setting up (no reading changes; `docs/PLAN.md`, 7)
1. Reading lane (Fable): the faster runs, all four in one change and ONE trial (R-902; notes 37, "Faster runs", with
   the timings of run 46456134219: the families job is 54 of 66 min, `moments.py all` 26, the execution report 27).
   The plays must be the same on every match as the run before; only if not are the parts taken apart. In the same
   change, once he has confirmed R-904: the second price (`families_model`) out of the Train batch, kept in the code.
2. The short `CLAUDE.md` placed (drafts in `docs/opus/`; Fable checks it), carrying the working rules as they now
   stand in `CLAUDE.md` (rounds, lanes, who decides, fetching). Then the other drafts there, in a session of their own.
3. Background: "Update matches" (the list is of 9 November), then "Fetch replays" for every listed match since
   6 September with no stored replay (343 on that list), up to 500 a run; the henchman check after. No training (R-901).
4. Report lane (Opus): his marking on the report page: each moment right, wrong or missing, with his words, and a
   way to add a moment the report left out; saved as the review marks are.

## Then: round 1 (R-903; `docs/PLAN.md`, 8). Its list is ruled; Claude proposes its five games (question 6)
- Sentences (second Fable chat): the account of a split and its answer, of the opening, and of a push on a flagger,
  each with the chance of winning before and after; and how far the stand-in moved on them (R-904).
- Report (Opus): those parts on the page.
- Reading (Fable): the fixes held for family 4 (the flag tally that counts a following runner twice, R-408, notes 22;
  the four faults in a death's lines and a missed heal judged at later starts, notes 44, last item); what followed
  each play recorded every 30 s (R-890). Before a card is built on it: the opening's "hand it on or keep it".
- Checkpoint: one trial, the merge, one Train batch that adds the fetched matches, five reports for him to mark.
- Rounds 2 and 3: `docs/PLAN.md`, 8. At every batch's report: "What waits" (REDESIGN.md).

## Decided by Claude this round (his to overrule)
- Nothing yet.

## Open for Denning
- **R-904, to confirm.** He asked for one price of a position now, the other saved for a big batch. Read as: the
  stand-in (the small model: strength gap, flag lead, death penalty, morale boost, pit NPCs lost, Lord health,
  aggressiveness lead) is the one used now; the win model's pricing is kept in the code and run again on the first
  big batch. If he meant the other way round, the cards and reports move to the win model's prices instead.
- His to delete (a chat cannot): the branches `bundle-4`, `match-report`, `report-prototype`, `mechanics-off`,
  `wiki-on-builds`, `baseline-2026-11-15`, `plan-report-first`. `trial-output` and `archive-old-engine` stay.

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- Read `docs/PLAN.md` first: Opus has the Report lane and the Background jobs ("Next", 3 and 4). `docs/OPUS.md` still
  describes the work as it was before the plan: bring it into line.
- The readability test on `knowledge/model.md` moves to round 1's checkpoint (one a round). The Train batch has no
  `tqs` or `blind` input and no `rows` job now, where OPUS.md names them; from R-904 it reports one price.

## Running it
- Local engine: `git fetch --depth 1 --no-filter origin +replays:refs/remotes/origin/replays`. `moments.py` and the
  gates need only Python; `cases.py` numpy and scikit-learn; the win and deaths models `interpret-core==0.7.8`. On 2
  cores: the development set 7 to 15 minutes (`moments.py all <file> --dev --jobs 2`), then every report and gate on
  it 9 (`FAMILIES_DEV=1 FAMILIES_KEEP_PLAYS=1 FAMILIES_NEW_DIGEST=1 tools/golden/families.sh run <work dir> <out dir>
  <main's review key>`). `PYTHONDONTWRITEBYTECODE=1`; never edit an engine file while a run is going: take the
  "before" from another worktree at the old commit. After a change: `tools/golden/review.py score <file> --key <main>/data/model/review_key.json`,
  then `tools/golden/compare.py <before> <after>`. The view's rows: `review.py execution <file>
  <main>/data/model/execution_rows.json 51683de9 d06ef3c7 c19f13e3`. Site check: `python3 -m http.server`, then
  playwright with `/usr/bin/google-chrome`. A run on GitHub: `gh run view <id> --log --job <job>`.

## Cautions
- Never print or decode a sealed field in a chat. No engine change on main piecemeal: a round's changes are built
  on its lanes' branches and land in one piece (R-322, R-898). A chat changes only its lane's files (R-900). `data/skills.json` is never edited by hand. `data/model/interrupt_worth.json`
  and `docs/EXECUTION.md`'s lists are one list: change both. Another chat may push to main: fetch before every push.
  Say how many plays a fault's fix would move.
