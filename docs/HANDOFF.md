# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. Every question that waits on his word is under "Open for Denning" with the
number it was put to him under and enough of its words that "3. Yes" can be matched here. `CLAUDE.md` is loaded
already: read this, then only the section of `docs/ENGINE_NOTES.md` named beside the item you take up. Plan `docs/PLAN.md` (section 12: the coverage grid; family 4 and "What waits": `docs/REDESIGN.md`), definitions `docs/DEFINITIONS.md`, rulings `docs/RULINGS.md` (search
it), history `docs/CHANGELOG.md`. For execution work read `docs/EXECUTION.md` first: every why, its rules, the order.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> then carry on with "Next", in the lane I name (Reading, Sentences, Report or Background).

## State (2026-11-30, evening: rulings to R-914; THE PLAN IS `docs/PLAN.md`; ROUND 1 IS BUILT ON ITS BRANCHES, NOTHING OF IT IS ON MAIN; ROUND 2 IS EXECUTION FIRST)
- Main is as round 0 left it: the last Train batch (46456134219) read 524 matches, 521 counted, 30,997 plays, 323
  Classic rows; one price, the stand-in's (R-904); a replay counts only once a Train batch has taken it in (R-901).
- **Round 0, two items open.** The short `CLAUDE.md` (drafts in `docs/opus/`; a Fable chat checks it). "Fetch
  replays" for the 549 wanted (Opus), then the henchman check (`integrity.py henchmen`, committed to main).
- **Round 1, Reading lane: built on `round1-reading`** (notes 22, 24 and 44, their last items, there): a prot's usual
  rank (R-906a); the flag tally (R-408: 636 of the development set's 6,933 plays move a flag-lead figure, 5 a test); a
  death's record; `followed` every 30 s (R-890); the digest's third hash (R-906b); the base res clock (R-907). No play gone or new.
- **Round 1, Sentences lane: built on `round1-sentences`** (`cases.py` only; notes 24 last item, there):
  `cases.accounts(D, M, B)`, a split and its answer, the opening and a push on a flagger as sentences (R-903, R-904).
- **Round 1, Report lane (Opus): built on `round1-report` (33cbf3d)**, only `export.py` and `report.js`. The lanes
  merge with no conflict in code; the CHANGELOG and ENGINE_NOTES (24's end) keep both sides; HANDOFF.md is main's.
- **Round 2 (R-908 to R-914): execution on the split and on flag runs, the attack's setups, a team report; the game
  plan reading is round 3's.** Its specification, `docs/opus/execution-round2-draft.md`, was checked by Fable against
  30 to 141 counted matches and corrected in place (section 2: what the data shows; 6: the order; 7: decided by Claude).

## Next
1. **Background (Opus):** when the fetch ends, the henchman check, committed to main (until then a run prints "N stored replays have not been read for henchmen", harmless; no rebuild of `benchmarks.py`'s tables before the checkpoint).
2. **Opus, Phase A, at once:** the lists and the grid's questions put to him as "For Opus" directs; the team report's layout.
3. **The checkpoint, at his word (a Fable chat, Reading lane):** the lanes and `round1-report` merged on `round1`;
   `cases.py accounts` a step of `families.sh`; the development set; one trial on GitHub ("new readings"); the merge
   into main; one Train batch with `add_batch` = yes (R-901); the exporter; five reports; his marks into the review key.
4. **Reading, once round 1's trial passes (not waiting for his marks):** round 2's readings on `round2-reading`, in
   the order of the specification's section 6, each new record's shape first; the lists as he approves them.
5. **Sentences, after the trial:** REDESIGN.md's check of the times a card is read at (steps 2 to 5), on `followed`.

## Decided by Claude this round (his to overrule)
- Reading: the usual rank is over `common.replay_ids()`, a thin one left as measured; `followed` holds only the times
  `after` lacks; a death's new lines begin "Context:" and "No fault"; a missed heal is tried at later starts, a prot
  is not; a resurrection is a finished cast of a skill tagged as one; the base res is "off the mark" from 3 s; the opening's hand-on reading is left.
- Sentences: an account reads 180 s on, as a card; a price part under 0.05 points is unsaid; "hardly moved" is under 1
  point; a split "lost flags elsewhere" from 0.35 of a flag. Round 0: the counted list is its own file.
- Round 2 (all in the specification's section 7): a why of a setup needs the setup off by the record and no effect,
  and none where no bar of the team gives the setup (R-539); a skill mostly used without its setup is a figure only.

## Open for Denning (put to him 2026-11-30, evening, by Fable; none is a ruling yet)
1. **The Mind skills and the high set (R-911's +30).** (a) the engine's own scale in place of a flat 30: 30 off a
   wand and focus, 32 off a staff, 42 off a shield set, 10 off a single high; (b) said only where the caster showed
   a high set in that match (15 of 26 did not); (c) the target's energy read from gvg.report's model whoever he is.
2. **More into round 2.** A, no reading needed: the fifty measures kept on every play as figures in the team report;
   enchantments on a team's own Lord and Blind in the Lord push account; spikes saved. B, small readings, built last (to round 3 if not done): the pusher's and the collapse's snare ready and unused, the split's speed skills kept for
   its escape; what became of each death (the res, or the seconds dead); how fast NPCs fell.
3. **A setup on the caster himself in tier 1:** Wearying Strike, Wounding Strike, Golden Fang Strike.
4. **The grid's question as four** (PLAN.md 12), the count at each checkpoint, and a line for it in `CLAUDE.md`.
- His to delete (a chat cannot): the branches `bundle-4`, `match-report`, `report-prototype`, `mechanics-off`,
  `wiki-on-builds`, `baseline-2026-11-15`, `plan-report-first`, `round0-reading`, `report-marks`.

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- Acted on, to clear from "For Fable": the round 2 item (R-908 to R-914 filed; PLAN.md 1, 8 and 12, DEFINITIONS and
  this file in place; both drafts corrected, what changed at the head of each) and `round1-report`'s merge (Next, 3).
- **Queued for Opus: rebuild section 5's lists before they go to him.** Six groups in the order of a play: speed on
  a run; taking a Cripple or a slowing hex off; stopping a knockdown; defence on a pusher; setups that change a spike
  (tier 1); setups as figures (tier 3). Each group is one rule drawn from `data/model/skill_tags.json`, which he has
  reviewed, with how many skills it takes in and its five most carried; he sees only the exceptions, each with a line
  of why and a recommended default, so that "group 2: fine" or two names is his whole answer; skills on under 60 bars
  follow the rule unshown; tier 1 by kind of setup, each skill with how often it goes in without it (section 2);
  under each group one match moment, link and time, told as the reading would tell it. Section 5's head: the faults found.
- **Queued for Opus: the grid's questions** (PLAN.md 12) in place of the one he found too vague: for round 2, (3) and
  (4) now; (1) and (2) with round 1's five reports (his "added" marks; the largest moves of the chance of winning no
  moment covers, from the report files and `winchance.json.gz`). The team report's layout: try the base res cycle as its skeleton (every two minutes each team's tally in every unit), the entries under their cycle. At round 1's trial pass the log's last line (the base res clock) on to him.

## Running it and cautions
- Local engine: `git fetch --depth 1 --no-filter origin +replays:refs/remotes/origin/replays`; `pip install interpret-core==0.7.8`; `FAMILIES_DEV=1 FAMILIES_NEW_DIGEST=1 tools/golden/families.sh run <work dir> <out dir> <main's review key>` (15 minutes on 2 cores);
  the reading alone: `moments.py all <file> --dev --jobs 2`. Then `tools/golden/review.py score <file> --key <main>/data/model/review_key.json` and `tools/golden/compare.py <before> <after>` (`--skip lead,lead_change,flag_lead,lead_band,followed` shows what else moved).
  `PYTHONDONTWRITEBYTECODE=1`; never edit an engine file while a run is going: run from a second worktree, the "before" from a third at main.
- Never print or decode a sealed field. No engine change on main piecemeal (R-322, R-898); a chat changes only its
  lane's files (R-900). `data/skills.json` is never edited by hand; `data/model/interrupt_worth.json` and
  EXECUTION.md's lists are one list. Fetch before every push. Say how many plays a fault's fix would move.
