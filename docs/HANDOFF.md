# GvG Info: handoff for a new chat

Rewritten each session; under 80 lines. Every question that waits on his word is under "Open for Denning" with the
number it was put to him under and enough of its words that "3. Yes" can be matched here. `CLAUDE.md` is loaded
already: read this, then only the section of `docs/ENGINE_NOTES.md` named beside the item you take up. Plan `docs/PLAN.md` (section 12: the coverage grid; family 4 and "What waits": `docs/REDESIGN.md`), definitions `docs/DEFINITIONS.md`, rulings `docs/RULINGS.md` (search
it), history `docs/CHANGELOG.md`. For execution work read `docs/EXECUTION.md` first: every why, its rules, the order.

## Start a new chat in one message
> Attach my repo itsha12/gvginfo with push access, clone it, read docs/HANDOFF.md (CLAUDE.md is loaded automatically),
> then carry on with "Next", in the lane I name (Reading, Sentences, Report or Background).

## State (2026-11-30, 22:55: rulings to R-924 on main, R-925 to R-931 on `round1-fix`, SO THE NEXT RULING IS R-932; ROUND 1 IS ON MAIN; ITS TRAIN BATCH FAILED AND COMMITTED NOTHING; EVERYTHING IS STOPPED AT HIS WORD)
- **Round 1 is merged** (3181213: `round1` 9d8d6ed, the three lanes; 921d8ff: its trial's digest and report files).
  The trial (46525602942, "new readings", at 8ca88fb) read 524 matches, 30,997 plays; 323 Classic rows, 15 truths.
- **The Train batch 46565425221 failed at 22:26 and committed nothing** (main 9a17517, `add_batch` = yes; the batch is not taken in, `counted.json` is as it was). What held: on the 524 old matches plays and moments differ in 0, the execution records moved in 386 (the gate below, as built); 323 Classic rows, 15 truths on the 1,009 matches read. What failed, by the Reading chat's read of all sixteen `read` logs and of each match in the chat: **SIX of the 491 new matches stop the engine, not one**, and one report ran out of memory:
  (a) four where gvg.report gives a hall NPC no team and it dies (`KeyError: None` in `rules.ledger`: Team v Men 1b957e91, hdm v Crew 76820baf, RACK v chic 9d11070d, RJT v RACK 6f7cea8f); 15 such NPCs in 12 of the 1,012 matches, two of them footmen in matches counted before (Crew v BcS 3ee18c0c, chic v aloo bad498e0), where they were read as nobody's without a word; (b) Apes v hdm 2e2e0505, three Hammer warriors on a team (`replaylib._role_names` had two names: this one also stopped `tables (2)`); (c) cope v Men 8a3b4cf2, a Monk of whose bar only Dash was seen (`monk_kind` stops by design, R-698); (d) `cases.py pressure` ended for memory (exit 143: every worker loaded the plays file, 7.4 GB each at 1,009 matches, on 16 GB). `Match()` alone finds only (b): the others stop later in the read.
- **All four are fixed on `round1-fix` (b8258fe the code; 9da5725 the rulings R-925 to R-931 and their pages), NOT MERGED.** (a) an NPC with no team is of the team the players it fought are not on (`integrity.npc_teams`; on 139 matches it agrees with the record for 1,975 of 1,976 NPCs, and all 15 fought one team only); (b) Hammer C and on; (c) his ruling R-925: a Monk with no heal or prot skill seen and no healing is a smite monk; (d) the parent reads the file once (the same fix as the Sentences chat's `batch-pressure-memory` ebe8bfc: MERGE ONE OF THE TWO, they both change `_pressure_one` in `cases.py`), and the trial's extra steps run one at a time. Checked in the chat: the six matches and the eight others with such an NPC read to the end; the development set against main, 82 matches, plays, moments and execution records the same, 323 Classic rows; the pressure report the same to the byte. **(a) moves the plays of the two old matches named above** (their footman's death is now its team's: 46 and 91 values), so a plain second batch would fail its plays gate on them: `round1-fix` needs a "new readings" trial first, whose digest goes to main with the merge. That trial (46570993011) was started and then CANCELLED at his "stop" (22:50), before it wrote anything: `trial-output` still holds round 1's trial. Notes: section 38, last item; 42, last item; 44, last item.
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
1. **At his word only (Open for Denning, 1): the trial, the merge, the second Train batch.** In order: a "new readings" trial of `round1-fix` (`gh workflow run "Train batch" --ref round1-fix -f trial="new readings" -f add_batch=no`, 17 minutes; its digest step must show the plays of 3ee18c0c and bad498e0 differing and no other match: anything else is a fault to find first); the branch merged into main with the trial's `files/` from `trial-output` (as round 1's were, 921d8ff); one Train batch with `add_batch` = yes. Not yet run on 1,012 matches, so still able to fail: `tables`, `prepare`, `part`, `finish` (the first batch died at `tables`). If `families` fails nothing is committed: the `plays` job's log names the gate.
2. **Reading: round 2's Phase B on `round2-reading`** (NOT STARTED, at his word of 22:50; cut from main after the batch lands), in the specification's
   order (section 6): 0, the checks of section 2 as steps of the run and each new record's shape for the other lanes;
   1, saving a flag run (3.1; first test: the moments he named in Men v RACK, 45cf6756, 0:57 to 3:53, each read as
   he read it); then 2 to 12. The six groups as one data file of rules over `data/model/skill_tags.json`.
   **Also Reading's, from the check on Men v RACK 0:51** (https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map; he amended his Classic row f1-45cf-4 to a RACK double run told from 0:32: an open check in the review key): (i) a second runner who stops short of his spawn has neither a set-off nor a wait in `run_starts` (RACK's Mes/A turns back at 0:32 and fights Men's Ranger 2,000 from his spawn from 0:42), so `_flag_rows` takes his pickup, 0:57, which can never be before the cap, and the play says a single run sent 6 s after it, though the flag's own record says "double run, full" and the tally counts him as going back from 0:34. Development set: 15 such runs in 13 matches, named by 18 flag plays. The fix moves that play's start, so the row's auto check on a start in [45, 57] is retired with it. (ii) `_state` reads the stand with the cap of its own second and the flag lead without it (notes 22, for the clean-up, R-398): "flags level" on a card that announces a cap; 224 of the set's 2,628 plays with a position (216 flag plays, 179 at a team's own cap), about one flag at the middle.
3. **Opus, at the checkpoint:** the exporter on the batch's plays, five reports for him to mark, the readability
   test, the grid's questions (1) and (2); then the errands' specification (3.8) and the team report prototype.
4. **After his marks:** `data/model/report_marks.json` into the review key; the cards and rows written again from
   the batch's plays, the number of his marked cards that change said to him first.
5. **Sentences:** the check he raised is done (R-922, end): the flag tally is right and the card's words repeat a wrong play, so nothing changes in `cases.py` for it (Next 2, the last paragraph). The check of the times a card is read at is built on `round2-sentences` (d4b2dba: `cases.py times`, REDESIGN.md's steps 2 to 5 on `followed`; notes 22, last item), run on the development set only (a chat cannot fetch a run's plays file). For the checkpoint: `times:times:times_cases` as a report of `tools/golden/families.sh`; the full figures and the candidate times then go to him (step 6) before any card is written at them. Then round 2's words (a play's measures, spikes saved, the Lord push account).

## Decided by Claude this round (his to overrule)
- The gate: on a batch run the execution records' move is said, not failed, whatever its cause (the hash cannot tell
  the rank's move from another); a call `digest.py` cannot read ends with an error; the record's play count is the
  made digest's. The learning report says the records moved. Benchmarks not rebuilt at the batch.
- Filing his answers: Chest Thumper is the one exception to "mostly used without its setup is a figure only", and is
  still no fault where no bar of the team gives Cracked Armor (R-539); an archer's Pin Down is no interrupt chance;
  a spell at the runner is a chance only if it is on the lists of skills worth interrupting; "none" of the team's
  help on a pushed runner stays the catalogue's "No peel" fault; the lists are built as one data file.
- The fixes on `round1-fix`: an NPC's team from the players it fought, nine tenths with one team or the match stops, one that fought nobody left as it was; Hammer C onward by party slot; "no healing" is no heal row of his in the replay; a trial before the merge because two old matches move; that trial cancelled at his "stop" so that round 1's `trial-output` stays for the exporter.
- Round 1 and round 2's earlier items stand as listed in the specification's section 7 and the notes (22, 24, 44).

## Open for Denning
- Nothing waits on his word but his marks on round 1's five reports (Opus puts them to him with the grid's questions
  (1) and (2)) and Opus's prototype of the team report. Answered 2026-11-30, 21:46 (R-921 to R-924).
- Answered 2026-11-30, after 22:50 (his word to resume, given to the coordinator; the Reading lane session files them from R-932): **1.** His word of 22:35 stands: the "new readings" trial of `round1-fix`, the merge with the trial's files, then one Train batch with `add_batch` = yes (Next, 1). The pressure fix merged is `round1-fix`'s; `batch-pressure-memory` is not merged and goes on his list to delete. **2.** Yes: a read of the fetched matches for errors is built before any batch is started. Still open, nothing to rule yet: the Sentences chat's first look at the times a card is read at (waits for the full set's figures).
- Answered 2026-12-01 (document sizes, WORKFLOW.md "Tokens and time"): yes to OPUS.md's history moved to
  `docs/opus/archive.md` (done), HANDOFF.md held to about 6,000 characters (the next rewrite), and ENGINE_NOTES.md
  section 37 moved to an archive page and section 44 split into short parts with an index (after `round1-fix` is
  merged, not during the checkpoint); CLAUDE.md left as it is.
- His to overrule (R-924): the top obelisk of Isle of Meditation counted with the errands taken up now.
- His to delete (a chat cannot): the branches `bundle-4`, `match-report`, `report-prototype`, `mechanics-off`,
  `wiki-on-builds`, `baseline-2026-11-15`, `plan-report-first`, `round0-reading`, `report-marks`; and now
  `round1-reading`, `round1-sentences`, `round1-report`, `round1` (all merged); and `batch-pressure-memory` (not
  merged: `round1-fix`'s pressure fix is the one kept).

## For Opus (Fable never edits `docs/OPUS.md`; its "How Opus reads a trial" stands)
- Acted on, to clear from "For Fable": his answers of 21:46 (R-921 to R-924 filed; PLAN.md 8 and 12, the
  specification's head, 3.1, 3.2, 3.5, 3.6, 5, 6 and 7, DEFINITIONS, EXECUTION, REDESIGN in place) and the merge.
- **The Train batch 46565425221 failed (State); its run report is yours, and the next one is yours to read.** New in it: the `plays` job says "A batch is taken in" and its digest step runs with `--batch`; `families_run.json` holds `digest.records_moved`; `plays_digest.json` is made again in the run and committed with it. The exporter then reads the batch's plays (the artifact `families`). Acted on, to clear from "For Fable": the check for the Sentences lane (R-922, end). Its causes are six matches and a memory fault, not one match (State): correct the run report if it says one. Acted on too, on `round1-fix` until it is merged: his answers of 22:25 on 3.8 (R-928 to R-931; REDESIGN's table, notes 39). Not acted on: his word of 22:32 (the one-line moments as accounts; pushes keep no alternatives), still to file, from R-932.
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
