# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. Every question that waits on his word is under "Open for Denning" with the
number it was put to him under and enough of its words that "3. Yes" can be matched here. `CLAUDE.md` is loaded
already: read this, then only the section of `docs/ENGINE_NOTES.md` named beside the item you take up. Plan `docs/PLAN.md` (section 12: the coverage grid; family 4 and "What waits": `docs/REDESIGN.md`), definitions `docs/DEFINITIONS.md`, rulings `docs/RULINGS.md` (search
it), history `docs/CHANGELOG.md`. For execution work read `docs/EXECUTION.md` first: every why, its rules, the order.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> then carry on with "Next", in the lane I name (Reading, Sentences, Report or Background).

## State (2026-11-30, night: rulings to R-924; ROUND 1 IS ON MAIN; ITS TRAIN BATCH IS RUNNING; ROUND 2 IS EXECUTION FIRST)
- **Round 1 is merged** (3181213: `round1` 9d8d6ed, the three lanes; 921d8ff: its trial's digest and report files).
  The trial (46525602942, "new readings", at 8ca88fb) read 524 matches, 30,997 plays; 323 Classic rows, 15 truths.
- **The Train batch is running: 46565425221, main 9a17517, `add_batch` = yes** (started 22:01 Eastern; the batch was
  added by its first job). It takes in the matches fetched in round 0: 1,012 counted once it lands (521 before,
  491 new; the rest of the 1,207 stored are before the line or henchman games). The forensics benchmarks are not
  rebuilt (the default). IF IT IS NOT READ YET, READ IT FIRST (Next, 1); never start a second one.
- **The digest gate on a run that takes a batch in** (his word in the chat, before the batch; notes 44, last item):
  the batch moves the usual rank of a prot (R-906a: Guardian 12 to 14), so the old matches' death, kill-attempt and
  pressure records move; that is said and fails nothing, plays and moments are held as always, the digest is made again.
- **Not written again: main's Flag advice cards and Execution rows.** The trial's version (on `trial-output`) has 45
  of his 61 marked cards asking to be marked again and 6 no longer written, and rests on 524 matches. They are
  written from the Train batch's plays, said to him first (Next, 4).
- **Round 2 (R-908 to R-924):** the lists are approved as six groups with his changes (R-921); his account of one
  flag run is in the specification's 3.1 and 3.2 (R-922); positioning and a flag dropped for a split are round 3
  (R-923); the first-minute errands of Druid's Isle and Isle of Meditation are round 2's, specified by Opus (R-924).
  The specification is `docs/opus/execution-round2-draft.md`; the coverage grid `docs/PLAN.md` 12; running the engine: notes 9.

## Next
1. **The Train batch read** (whoever opens a chat first; Opus writes its run report): `gh run view 46565425221`;
   every job green means main holds the batch (`counted.json`, the report files, the digest made again, the
   learning report). If `families` failed, nothing was committed: read `logs` of the `plays` job for the gate that
   failed (the plays or moments of an old match moving is a real fault: find what the batch moved, R-460).
2. **Reading: round 2's Phase B on `round2-reading`** (cut from main after the batch lands), in the specification's
   order (section 6): 0, the checks of section 2 as steps of the run and each new record's shape for the other lanes;
   1, saving a flag run (3.1; first test: the moments he named in Men v RACK, 45cf6756, 0:57 to 3:53, each read as
   he read it); then 2 to 12. The six groups as one data file of rules over `data/model/skill_tags.json`.
3. **Opus, at the checkpoint:** the exporter on the batch's plays, five reports for him to mark, the readability
   test, the grid's questions (1) and (2); then the errands' specification (3.8) and the team report prototype.
4. **After his marks:** `data/model/report_marks.json` into the review key; the cards and rows written again from
   the batch's plays, the number of his marked cards that change said to him first.
5. **Sentences:** the check he raised (R-922, end): the 0:51 card of Men v RACK says RACK's flag went in and RACK ran
   again; he reads RACK's run as a double run after Men's flag went in. Then REDESIGN.md's check of the times a card
   is read at, on `followed`; then round 2's words (a play's measures, spikes saved, the Lord push account).

## Decided by Claude this round (his to overrule)
- The gate: on a batch run the execution records' move is said, not failed, whatever its cause (the hash cannot tell
  the rank's move from another); a call `digest.py` cannot read ends with an error; the record's play count is the
  made digest's. The learning report says the records moved. Benchmarks not rebuilt at the batch.
- Filing his answers: Chest Thumper is the one exception to "mostly used without its setup is a figure only", and is
  still no fault where no bar of the team gives Cracked Armor (R-539); an archer's Pin Down is no interrupt chance;
  a spell at the runner is a chance only if it is on the lists of skills worth interrupting; "none" of the team's
  help on a pushed runner stays the catalogue's "No peel" fault; the lists are built as one data file.
- Round 1 and round 2's earlier items stand as listed in the specification's section 7 and the notes (22, 24, 44).

## Open for Denning
- Nothing waits on his word but his marks on round 1's five reports (Opus puts them to him with the grid's questions
  (1) and (2)) and Opus's prototype of the team report. Answered 2026-11-30, 21:46 (R-921 to R-924).
- His to overrule (R-924): the top obelisk of Isle of Meditation counted with the errands taken up now.
- His to delete (a chat cannot): the branches `bundle-4`, `match-report`, `report-prototype`, `mechanics-off`,
  `wiki-on-builds`, `baseline-2026-11-15`, `plan-report-first`, `round0-reading`, `report-marks`; and now
  `round1-reading`, `round1-sentences`, `round1-report`, `round1` (all merged).

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- Acted on, to clear from "For Fable": his answers of 21:46 (R-921 to R-924 filed; PLAN.md 8 and 12, the
  specification's head, 3.1, 3.2, 3.5, 3.6, 5, 6 and 7, DEFINITIONS, EXECUTION, REDESIGN in place) and the merge.
- **The Train batch 46565425221 is yours to read.** New in it: the `plays` job says "A batch is taken in" and its
  digest step runs with `--batch`; `families_run.json` holds `digest.records_moved`; `plays_digest.json` is made
  again in the run and committed with it. The exporter then reads the batch's plays (the artifact `families`).
- **3.8, the errands (R-924):** first check whether the top obelisk's capture can be read at all (REDESIGN.md's
  table: none found in 40 replays); the vine seed is read from the first crossing of the bridge (notes 39). Fable
  checks the draft against the data before anything is built; it then takes its place in section 6's order.
- The cards and rows: not copied from `trial-output` (State). The grid's count at the checkpoint is still to be
  written (a script outside `tools/replay_analysis/`). The team report's layout: the base res cycle as its skeleton.
- The log's last line (the base res clock, R-907) goes to him with the batch's report, as before.

## Cautions
- Never print or decode a sealed field. No engine change on main piecemeal (R-322, R-898); a chat changes only its
  lane's files (R-900). `data/skills.json` is never edited by hand; `data/model/interrupt_worth.json` and
  EXECUTION.md's lists are one list. Fetch before every push. Say how many plays a fault's fix would move.
- A batch moves the usual rank: after one, a death's line "at the usual rank" reads at the new rank in every match.
