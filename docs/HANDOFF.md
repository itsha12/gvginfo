# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. Every question that waits on his word is under "Open for Denning" with the
number it was put to him under and enough of its words that "3. Yes" can be matched here. `CLAUDE.md` is loaded
already: read this, then only the section of `docs/ENGINE_NOTES.md` named beside the item you take up. Plan `docs/PLAN.md` (section 12: the coverage grid; family 4 and "What waits": `docs/REDESIGN.md`), definitions `docs/DEFINITIONS.md`, rulings `docs/RULINGS.md` (search
it), history `docs/CHANGELOG.md`. For execution work read `docs/EXECUTION.md` first: every why, its rules, the order.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> then carry on with "Next", in the lane I name (Reading, Sentences, Report or Background).

## State (2026-11-30, evening: rulings to R-920; THE PLAN IS `docs/PLAN.md`; ROUND 1 IS BUILT ON ITS BRANCHES, NOTHING OF IT IS ON MAIN; ROUND 2 IS EXECUTION FIRST)
- Main is as round 0 left it: the last Train batch (46456134219) read 524 matches, 521 counted, 30,997 plays, 323
  Classic rows; one price, the stand-in's (R-904); a replay counts only once a Train batch has taken it in (R-901).
- **Round 0: the fetching is done** (1,207 stored replays, 549 of them new; the henchman check is committed). One
  item open: the short `CLAUDE.md` (drafts in `docs/opus/`; a Fable chat checks it; it must keep the grid's rule).
- **Round 1, Reading lane: built on `round1-reading`** (notes 22, 24 and 44, their last items, there): a prot's usual
  rank (R-906a); the flag tally (R-408: 636 of the development set's 6,933 plays move a flag-lead figure, 5 a test); a
  death's record; `followed` every 30 s (R-890); the digest's third hash (R-906b); the base res clock (R-907). No play gone or new.
- **Round 1, Sentences lane: built on `round1-sentences`** (`cases.py` only; notes 24 last item, there):
  `cases.accounts(D, M, B)`, a split and its answer, the opening and a push on a flagger as sentences (R-903, R-904).
- **Round 1, Report lane (Opus): built on `round1-report` (33cbf3d)**, only `export.py` and `report.js`. The lanes
  merge with no conflict in code; the CHANGELOG and ENGINE_NOTES (24's end) keep both sides; HANDOFF.md is main's.
- **Round 2 (R-908 to R-918): execution on the split and on flag runs, the attack's setups, a team report; the game
  plan reading is round 3's.** Its specification, `docs/opus/execution-round2-draft.md`, was checked by Fable on 30
  to 141 counted matches, corrected in place, and holds his answers of 16:45 (2: what the data shows; 3.5: the Mind skills and a setup on the caster; 3.7: what R-916 added; 6: the order; 7: decided by Claude).
- **The coverage grid** (R-913, R-919) is `docs/PLAN.md` section 12; its rule is in `CLAUDE.md`. Running the engine locally: ENGINE_NOTES 9 (R-920).

## Next
1. **The checkpoint of round 1 (a Fable chat, Reading lane; his word is the start of that chat):** the lanes and
   `round1-report` merged on one branch `round1`; `cases.py accounts` a step of `tools/golden/families.sh`; the
   development set; one trial on GitHub ("new readings": the plays differ from main's digest in every match); the
   merge into main; one Train batch with `add_batch` = yes (the 549 fetched, R-901); the exporter; five reports for him to mark. Then his marks (`report_marks.json`) into the review key; the rows and cards written again, said to him first.
2. **Opus, Phase A, beside it:** the lists rebuilt and put to him with the grid's questions (3) and (4), as "For
   Opus" directs; a prototype of the team report's layout on a branch.
3. **Reading, once round 1's trial passes (not waiting for his marks):** round 2's readings on `round2-reading`, in
   the specification's order (section 6: each record's shape first; 3.7's small readings last, to round 3 if not done).
4. **Sentences, after the trial:** REDESIGN.md's check of the times a card is read at (steps 2 to 5), on `followed`;
   then round 2's words, and from records kept already: a play's measures, spikes saved, the Lord push account (R-916, R-917).

## Decided by Claude this round (his to overrule)
- Reading: the usual rank is over `common.replay_ids()`, a thin one left as measured; `followed` holds only the times
  `after` lacks; a death's new lines begin "Context:" and "No fault"; a missed heal is tried at later starts, a prot
  is not; a resurrection is a finished cast of a skill tagged as one; the base res is "off the mark" from 3 s; the opening's hand-on reading is left.
- Sentences: an account reads 180 s on, as a card; a price part under 0.05 points is unsaid; "hardly moved" is under 1
  point; a split "lost flags elsewhere" from 0.35 of a flag. Round 0: the counted list is its own file.
- Round 2 (all in the specification's section 7): a why of a setup needs the setup off by the record and no effect,
  and none where no bar of the team gives the setup (R-539); a skill mostly used without its setup is a figure only;
  a Mind caster who showed no high set has that said with the fault; when a split left and the chase are figures until they pass the check; Blurred Vision on a Lord's attacker is checked against the Lord record first.

## Open for Denning
- Nothing waits on his word but the checkpoint (Next, 1) and the lists Opus puts to him (Next, 2). Answered
  2026-11-30, 16:45 (R-915 to R-920): the Mind skills by the engine's scale; more into round 2, the split's leaving
  and the chase with it; a setup on the caster himself; the grid's question as four; no 30-match rule for OPUS.md.
- His to delete (a chat cannot): the branches `bundle-4`, `match-report`, `report-prototype`, `mechanics-off`,
  `wiki-on-builds`, `baseline-2026-11-15`, `plan-report-first`, `round0-reading`, `report-marks`.

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- Acted on, to clear from "For Fable": the round 2 item (R-908 to R-920 filed; PLAN.md 1, 8 and 12, DEFINITIONS and
  this file in place; both drafts corrected, what changed at the head of each) and `round1-report`'s merge (Next, 1).
- **Queued for Opus: rebuild section 5's lists before they go to him.** Six groups in the order of a play: speed on
  a run; taking a Cripple or a slowing hex off; stopping a knockdown; defence on a pusher; setups that change a spike
  (tier 1, the caster's own among them, R-918); setups as figures (tier 3). Each group is one rule drawn from
  `data/model/skill_tags.json`, which he has reviewed, with how many skills it takes in and its five most carried; he
  sees only the exceptions, each with a line of why and a recommended default, so that "group 2: fine" or two names
  is his whole answer; skills on under 60 bars follow the rule unshown; tier 1 by kind of setup, each skill with how
  often it goes in without it (section 2); under each group one match moment, link and time. Section 5's head: the faults found.
- **Queued for Opus: the grid's four questions** (R-919; PLAN.md 12). For round 2 put (3) and (4) now; (1) and (2)
  with round 1's five reports (his "added" marks; the largest moves of the chance of winning no moment covers, from
  the report files and `winchance.json.gz`). At each checkpoint the run's report carries the count (seconds in each kind of play and in none; plays of each kind with an execution entry other than a death), by a script outside `tools/replay_analysis/`.
- The team report's layout: try the base res cycle as its skeleton (every two minutes each team's tally in every
  unit: flag seconds, kills, NPCs, Lord damage and aggressiveness, energy), the entries under the cycle they fall in.
- At round 1's trial pass the log's last line (the base res clock, R-907) on to him. No rebuild of `benchmarks.py`'s tables before then.

## Cautions
- Never print or decode a sealed field. No engine change on main piecemeal (R-322, R-898); a chat changes only its
  lane's files (R-900). `data/skills.json` is never edited by hand; `data/model/interrupt_worth.json` and
  EXECUTION.md's lists are one list. Fetch before every push. Say how many plays a fault's fix would move.
