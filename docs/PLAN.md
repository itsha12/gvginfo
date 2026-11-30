# GvG Info: the plan from here

**A draft for Denning's approval (2026-11-30), on the branch `plan-report-first`.** Nothing on main changes until he
approves it. Once approved it is the plan: it takes the place of "Steps" and "Build plan from here" in
`docs/REDESIGN.md`, and the edits listed in the last section are made. It was drawn up after a review of the whole
project with him, from the handoff, the run reports, the learning report of the rebuild and the commit history.

## 1. The output is the match report
The match report is what GvG Info is for. Everything else (the families, the tests on unseen matches, the cards, the
review pages, the model page) is machinery, and it matters only where it makes a report better or more correct.

**The test of any job:** which part of a report does it add to or correct? A job with no answer is not built; if it
may matter later it goes under "What waits" (`docs/REDESIGN.md`).

Where the report stands today (521 counted matches, the rebuild of 2026-11-30):

| Part of a report | The engine reads it | In the report |
|---|---|---|
| Teams, builds, hall, line-up, the chance of winning from the start | yes | yes |
| Deaths: why, with the missed prot, heal or interrupt | yes | yes |
| Flags: the answer to their run, running again | yes | yes |
| Flags: a flag in hand, a double run from the sender's side | yes | no: held, too few cases (R-554) |
| The opening | yes | one line only, no account |
| Splits and the answer to them; the main fight while a split is out | yes | one line under "Other moments" |
| A push on a flagger; a team held in its base | yes | one line under "Other moments" |
| The base res in the danger zone (its sentence is written) | yes | one line under "Other moments" |
| The Lord push and the play for 28:00 | yes | one line under "Other moments" |
| The game plan: fight at main, split game, turtle, play for 28:00 | no (family 4) | no |

So most of what the report lacks is already read by the engine and has not been put into words. That is the
shortest road to a fuller report, and it comes before any new reading.

**What "advice" is in a report.** Two things, kept apart:
- *What happened:* the chance of winning before and after each key moment. Always shown; it needs no more matches.
- *The alternative:* in like spots across every counted match, the call that did better on average. Shown only where
  the test on unseen matches shows a gain for that kind of spot (the rule as it stands). Where it does not, the report
  says what the team did and what it cost, and gives no verdict.

## 2. Work goes in rounds
A round is one bundle of changes, one checkpoint and one marking. It replaces the loop of a question, a ruling, a
build and a run for each small item.

1. **The round's list.** What the round adds to or corrects in the report, put to Denning once, as one list.
2. **Building, in lanes** (section 3). Every change is checked on the small set of games (82 matches, about 7 minutes)
   with the review key. No lane reads every match.
3. **The checkpoint.** The lanes are merged on the round's branch. One trial on GitHub reads every match; if the gates
   hold (his Classic rows, the known truths, the plays as expected) the round is merged into main and one Train batch
   runs, which also adds the fetched matches once he has given the word (section 6). At most two full passes a round,
   both on GitHub, none in a chat, none between checkpoints.
4. **The reports.** Five games, chosen for variety, are exported from the checkpoint's run.
5. **He marks once, on the report itself:** each moment right, wrong or missing, with his words, and any moment the
   report left out.
6. **His marks are the next round's list.** A Classic mark goes into the review key as now, and stays a test.

If the merged trial fails, each lane's branch is tried alone on the small set to find the change at fault. That is
the cost of bundling, and it is paid only when something breaks.

## 3. Lanes: two or three chats building at once
A lane is defined by the files it may change. The split follows how the engine is already layered: a change to a
measurement file moves what the engine reads from a replay; a change to a report file or to the site moves nothing.

| Lane | What it does | Its files | Moves the reading | Chats at once |
|---|---|---|---|---|
| Reading | What the engine reads from a replay: fixes to a wrong reading, new readings | `moments.py`, `jobs.py`, `execution.py` and the other measurement modules | yes | one |
| Sentences | Turns a reading into the account of one moment and its like spots | `cases.py` | no | one |
| Report | The exporter, the report page, marking on the report | `tools/report/`, `assets/` | no | one |
| Background | Fetching matches, the checkpoint's runs and their reading, documents | workflows, `docs/opus/` | no | as needed |

The rules that make this safe:
- A lane changes only its own files. What it needs from another lane is written on that lane's list in the handoff,
  never built across the line.
- Each lane has its own branch, cut from the round's first commit, and its own part of the handoff.
- The Sentences and Report lanes build on the plays of the last checkpoint, so they never wait on the Reading lane.
  A reading built in one round is usually put into words in the next; a small one may be both in the same round.
- A change to the foundation (who counts in which fight, the numbers record, the zones) moves every kind of play.
  It is the Reading lane's alone, and is named on the round's list.
- Only the Reading lane can move the plays, so the checkpoint's comparison of plays tests that lane alone.

The limit is usage, not the engine: two Fable chats at once spend the allowance twice as fast. Proposed: Reading on
Fable, Report on Opus, Sentences on Fable when the allowance allows and otherwise on Opus with Fable's review at the
checkpoint (section 9, question 4).

## 4. Who decides what
- **Claude decides the small items and lists them:** cut-offs and thresholds, wording, technical choices, the order of
  work inside a round. Each is one line under "Decided by Claude this round" in the handoff, shown to him with the
  reports. He overrules any of them by saying so, and what he says is a ruling.
- **Put to him before it is built, on the round's one list:** what the round holds; a new kind of play or a change to
  a definition he has ruled on; anything that cannot be undone (data removed, his marks written over); anything that
  spends much (a full pass outside a checkpoint, another Fable lane).
- **His rulings stand.** The register (`docs/RULINGS.md`) goes on, for his rulings only. A ruling still overrides
  Claude's reasoning.
- **He marks only at a checkpoint, and only on the report.** Nothing he has marked is reworded or read again between
  checkpoints.

## 5. The four remedies, as working rules
1. **Every job names the part of the report it adds to or corrects.** The retired work (the TQs, the blind tests, the
   golden moments page, Discovery on the old models) was built towards pages that were not the product.
2. **The small set for every check; a full pass only at a checkpoint.** Between 27 and 30 November every match was
   read at least nine times, five of them on one day, each after a handful of rulings.
3. **Small items are decided by Claude and listed; questions come once a round.** About 600 rulings were asked for in
   three weeks, most of them on single cut-offs and words.
4. **Marking and the polishing of words wait for the checkpoint.** Of his 61 marked Flag advice cards 45 now ask to
   be marked again, and 34 of his 37 marked Execution rows read differently, because the reading and the words kept
   moving after he marked them. One pass of words a round, after his marks; one readability test a round.

## 6. In the background: new matches
Fetching a match and training on it are two things. Fetching stores its replay and changes no figure; training
counts it. Fetching starts now; training happens at a checkpoint, in the Train batch that runs anyway.

- The list of matches was last brought up to date on 9 November. "Update matches" brings it to today.
- 343 matches listed since 6 September have no stored replay (counted from the list and the replay index). Those
  played since 9 November come on top: perhaps 250, an estimate from the first week of November.
- "Fetch replays" runs on GitHub, up to 500 a run, about 35 minutes; a chat only starts it and checks it. It shares a
  queue with the Train batch and waits its turn. The henchman check follows each fetch.
- No fetched match is counted until Denning gives the word (R-570 stands until then; section 9, question 7).
- The trial of a round reads the matches already counted, so it shows the round's changes alone; the Train batch then
  adds the new matches, so what they move is seen apart.
- More matches make the two full passes of a round longer on GitHub's machines. They cost no chat time, and with
  every check on the small set they slow no building.

## 7. Round 0: setting up (no reading changes)
1. Read this morning's Train batch (run 46456134219, still going when this was drafted).
2. **The faster runs, all four in one change and one trial** (amending R-872, which tried them one at a time). The
   check is exact: every match's plays must be the same as in the run before. If they are, all four are in; only if
   they are not are they taken apart. Estimates: a trial from 42 to 55 minutes down to 15 to 20, a Train batch from
   65 to 82 down to 25 to 30.
3. The short `CLAUDE.md` placed (drafted in `docs/opus/`), carrying the rules of sections 2 to 5: every chat after it
   starts cheaper.
4. Fetching started (section 6).
5. Marking on the report page built (Report lane).
6. This plan's edits to the other documents (last section).

## 8. The rounds after it (proposed; each round's list is put to him at its start)
**Round 1: splits, the opening and pushes into the report** (the three he named on 2026-11-29).
- Sentences: the account of a split and its answer, of the opening, and of a push on a flagger, each with the chance
  of winning before and after.
- Report: those parts on the page; his marking boxes.
- Reading: the known faults that were held for family 4: the flag tally that counts a following runner twice, the
  four faults in a death's lines, a missed heal judged at later starts too; and what followed each play recorded
  every 30 s, so that the times a card is read at (R-890) can be chosen from a record instead of argued.
- Checkpoint: trial, merge, Train batch (with the fetched matches, at his word), five reports for him to mark.

**Round 2: the Lord push and the play for 28:00, the base res, and the main fight while a split is out, into the
report.** Reading: the game plan, as a reading only: which plan each team is on (fight at main, the split game,
a turtle, the play for 28:00) and when it changes, built on the small set after counting that set's games of each
plan on each hall.

**Round 3: the game plan in the report.** Advice on a plan only where the matches allow it. The held flag cards and
Discovery's design are taken up if their lines under "What waits" have been crossed.

After the report holds every part: the query tool (`ask.py`) is rewired to the engine (R-845).

**Family 4 in three parts** (amending R-889, which held everything for one bundle and one rebuild). It is three
unrelated things: fixes to known wrong readings (round 1, since they show in reports now), the reading of the game
plan (round 2, since the report needs it), and advice on game plans (when there are matches enough: a turtle is rare
and reads "too few to call" today). Its hall decisions and the rest of "Family 4: what it is to hold" stand as written.

## 9. For Denning's word
1. **The plan as a whole** (sections 1 to 7 are his six points of 2026-11-30).
2. **Family 4 in three parts** (section 8). Recommended: yes.
3. **No marking again of the old pages.** The 45 Flag advice cards and the Execution rows that ask to be marked again
   are left; the same moments come to him in round 1's reports. His earlier marks stay in the review key as tests.
   Recommended: yes.
4. **The lanes' chats.** Reading on Fable and Report on Opus; Sentences on Fable (two Fable chats at once at times),
   or on Opus with Fable's review. Recommended: Opus with Fable's review, to hold to his first aim, the least Fable
   usage; moved to Fable if the sentences come out poorly.
5. **Round 1's list** (section 8). Recommended as written.
6. **The five games of a round.** His own choice, or Claude proposes five (different halls, a split build among them,
   one decided at 28:00) and he swaps any. Recommended: Claude proposes.
7. **His word to train the fetched matches at round 1's checkpoint** (R-570).
8. **One price or two.** Both prices of the families are kept (R-894). Recommended: choose one from round 1's Train
   batch, since every test and every report figure is made twice until then.

## 10. Risks
- A bundle that fails takes longer to take apart than a single change.
- Some of Claude's small decisions will be wrong for one round, until he sees them in a report.
- Five reports a round will not show rare plays; picked moments top them up, as the Game review did.
- New matches move figures he has already seen, cards among them.
- Two Fable lanes at once spend the allowance twice as fast.

## 11. On approval: the edits to the other documents
- `docs/RULINGS.md`, the next free numbers: the match report is the output and the test of a job; work in rounds, a
  full pass only at a checkpoint; small items decided by Claude and listed; his marks at a checkpoint, on the report;
  the lanes; fetching apart from training; the faster runs in one change with one trial (amending R-872); and his
  answers to section 9.
- `CLAUDE.md`, "Working rules for the analysis engine": the line that the next bundled change is family 4 on one
  branch; the lines on his marks, cards and rows; the line on training (fetching is not training); the rounds and the
  lanes added. Placed with the short `CLAUDE.md` of round 0.
- `docs/REDESIGN.md`: "Steps" and "Build plan from here" give way to this page; "Family 4" and "What waits" stay.
- `docs/HANDOFF.md`: "Next" rewritten by lane. `docs/OPUS.md` is Opus's to change.
