# How the work is run (Claude Code)

Replaced in place, not appended. Read by the coordinator at every start and by a lane session when it is unsure
whose a job is. The plan itself is `docs/PLAN.md`; the state is `docs/HANDOFF.md`; Opus's notes are `docs/OPUS.md`.

## The build checklist (his word, 12 December: "We have forgotten some things recently")
The coordinator runs down this list at every start and with every batch. Each line was missed at least once.
1. **Hand over by size.** Read `get_usage` for every working session with each batch; past about 200k tokens a
   session finishes its current step, writes a handover section in its hand-in, and takes nothing more. Spares are
   kept ready (a few Opus, a few Fable already switched to Fable) so a handover never waits.
2. **Opus builds by default; Fable only for steps that need it** (a deep GvG call, flagged by Fable Analysis with
   its reason written in HANDOFF). Several Fable builders may run at once when that is more efficient (his word,
   12 December); each is for its one named step.
3. **One Fable wake per batch**, with every hand-in of the batch together; no status notes to Fable.
4. **Parallel where files allow:** every step that needs no earlier result starts now, one session a file; a
   session that starts a run ends its turn.
5. **Python 3.14 only** for local runs (`py -3.14`, `PYTHONUTF8=1`); 3.12 has no scipy and looks like the pool hang.
   Since 12 December 3.14 is also the PC's default (`python` and `py`, user PATH and `PY_PYTHON`); 3.12 stays as `py -3.12`.
6. **Score on main's key** (`review.py score --key <main>/data/model/review_key.json`) and name the main commit.
7. **Saved means on GitHub:** every push confirmed with `git ls-remote` before it is named to him or in a note.
8. **No docs on engine branches**; build notes go in the hand-in, then ENGINE_NOTES on main.
9. **HANDOFF State rewritten** whenever rulings are filed (the next R number in it is right); "Open for Denning"
   kept current.
10. **His words verbatim** to the private file and whole into Fable's brief; nothing interim; no report wording.
11. **Every match moment** put to him carries its Tolkano link and time (Tolkano's clock is ours).
12. **His examples are tests (his yes, 12 December).** Every builder's brief lists the rulings on its reading, found by
    subject in RULINGS and DEFINITIONS, and every example he gave in them (a skill, a game and a time, a shape). The
    hand-in shows each example holding on the built reading, with game, time and the engine's output, before the step
    counts as done; one that fails is the step's stop, not a later mend. (Chest Thumper with Sundering Weapon was his
    example in R-911 and R-921 on 30 November; the reading built did not meet it, and he had to give it again as R-1141.)
13. **Engine runs on GitHub, never his PC (his word, 14 December: "Why are the 82 game runs running on my computer?").**
    The development set is read by the Development check (`gh workflow run dev-check.yml --ref <branch> -f
    compare=<base>`, ENGINE_NOTES s9; files by `gh run download <id> -n dev-check`); lanes and prints count on its
    artifact or trial-output's files. Locally only one-match traces and scripts over downloaded files. Round 10's
    briefs said "the 82 development games" and seven sessions ran them on his PC at once.
14. **Every brief opens with "Read WORKFLOW's build checklist first"; a hand-in names only a checklist line it could
    not meet** (one line each, with why; silence means met), so a miss shows the same day at no cost when nothing is
    missed. Briefs point to the checklist rather than copying it.
15. **His asks ledger (his word, 14 December: "make sure we don't keep forgetting things as the project
    progresses").** Every ask, ruling or preference of his goes as one line into
    `.claude/discussion/asks-ledger.md` the same turn (date, his words or their gist, where it lives now: a ruling,
    this list, CLAUDE.md, a brief, or "OPEN"). Each batch the coordinator reads only the OPEN lines (`grep OPEN`); nothing leaves "OPEN"
    until it sits in a lasting place (a ruling, this list, CLAUDE.md, a document) or is done.
16. **A cold audit at each round's checkpoint (once a round, one cheap Opus session, no engine run):** it reads the round's words files and the ledger alone,
    checks each ask against the repository and the briefs, and lists what was dropped. Its list goes to the next
    round's start, before the round's contents go to him.

## The goal, and the test every job passes
- The match report is the output (R-897). A job names the part of a report it adds to or corrects, and the row of
  the coverage grid (`docs/PLAN.md` 12) it fills; a job that names neither is not started (PLAN 1, R-899).
- A job is on the round's list that Denning approved, or it is put to him first. Nothing is built because it is
  "in front of" a session: that is how weeks went into the flag cards while execution was never asked about.
- Every job looks for the why and builds toward the report's sentence (his words, 1 December: "we need to be looking
  for the why always, and we need to make sure we are building toward the correct output").
- Before anything is put to him, the coordinator checks what it rests on: nothing read off the win chance (Time X,
  Time Y, worked examples with figures, verdicts) goes to him before the price it rests on is settled (R-946). On
  1 December the times were put to him before the price review, and he said the co-ordination was lacking.

## Who does what
| Session | Model | Lane and files | What it does |
|---|---|---|---|
| Coordinator (one, pinned) | Opus | none but this file, CLAUDE.md's Claude Code section and HANDOFF's "Open for Denning" | Tracks, assembles and distributes the work so he never tracks the lanes (what each builds, what next, where it is saved; R-1027); starts and briefs the sessions with his words whole; checks their work on GitHub; keeps one list of what waits on him. Does not design |
| Fable Analysis (a few kept open) | Fable | none; writes direction notes and specifications under `docs/fable/`, which the coordinator commits | Decides what to build and directs the builders; measures results and says what went wrong and how to improve; frames and diagnoses (below) |
| Reading | Opus, or Fable when Fable Analysis asks | measurement modules (`moments.py`, `jobs.py`, `execution.py`, ...) | Builds to Fable Analysis's specification; the only lane that can move a play; rulings filed; HANDOFF rewritten; the checkpoint (trial, merge, Train batch) |
| Sentences | Opus, or Fable when Fable Analysis asks | `cases.py` | Builds to Fable Analysis's specification |
| Report | Opus | `tools/report/`, `assets/`, `index.html` | The match report page, the exporter |
| Background | Opus | workflows, `docs/opus/` | Fetching, measurements on stored data, reading a trial or batch and its run report, the five reports, the readability test (a fresh reader), drafts |

Rule of thumb (his word, 3 December, a trial for the next round): Fable's judgement goes into direction, not admin.
Fable Analysis decides what is built, what each build must show and whether results mean what they seem; Opus builds,
runs and keeps the documents. Compare the round's check failures, rework and his marks with round 2's; a kind of build
that keeps failing Fable's review goes back to a Fable builder.

## Fable Analysis (his word, 3 December)
- **What it does.** (1) Makes the calls on what to build, and gives the coordinator directions for the builders: each
  job's definitions, the matches and moments to test on, the result expected on each, what would count as wrong.
  (2) Measures or reads a result (a measurement, a trial, a Train batch) and tells him what went wrong and how to
  improve. (3) Frames and diagnoses: what a part is for, why the data does or doesn't show something. It keeps one
  direction note (`docs/fable/DIRECTION.md`: the plan, the reasons, what is ruled out) that each session reads first;
  filed results are in `docs/fable/RESULTS.md`.
- **What it does not do.** Routing, git, HANDOFF and CHANGELOG rewrites, waiting on runs, building by default. The
  coordinator commits what it writes. It reads freely, reads the engine's real output itself before it proposes
  (R-1028), and may run read-only scripts outside the repository.
- **When a build needs Fable.** Fable Analysis flags any step it judges needs Fable to build (a reading that is a
  deep GvG call throughout, such as the execution whys), says why, and proposes it to the coordinator; the coordinator
  starts a Fable builder for that step only.
- **Fable's turns are saved (his word, 5 December: "ensure we are following this workflow at all times").** Every
  message to a Fable session wakes a Fable turn, the costly part. So: (1) builders send their finished results and
  technical questions to the coordinator, never to Fable; only a question that needs a GvG word or a definition goes
  straight to Fable; (2) the coordinator wakes Fable once per batch, when every test of the batch is in, with all
  the results files together, and Fable gives one digest; (3) the coordinator sends Fable no status notes (sessions
  started, runs, commits filed): only his words, a finished batch, or a question Fable must answer; (4) Fable
  replies to the coordinator with its digest or answer alone, no status block. Every builder brief says so.
- **Holding these rules (his yes, 9 December, after round 7 used a week's Fable in a day).** All four below were
  standing rules and were broken through handover notes. (1) WORKFLOW wins over any handover note: at every start
  the coordinator checks the note's loop against this file. (2) A Fable builder is started for one named step
  only, its step and reason written in HANDOFF; the next step goes back to an Opus builder unless Fable Analysis
  flags it again (round 7's whole rebuild ran on four Fable builders from one "for a Fable builder"). (3) Fable is
  woken once per batch of steps, never per hand-in (the loop "hand-in, read, brief" ran per step). (4) Sessions
  are handed over by size, not only by count (checklist 1). The plan's usage meter is read with each batch and
  given in the **Running** line. (5) Fable reads output an Opus session produced (R-1028 as he accepted it, 11
  December, from Fable Analysis 36's read 4): Fable may run a check itself when it is one game or one count, takes
  minutes, and the next thing it writes depends on the answer; anything over all the development games that a builder
  could run from a script Fable names goes to an Opus builder, unless waiting for it would mean a second Fable wake
  for the same question.
- **Builders ask, never guess.** A builder that meets a judgement call the specification does not settle stops and
  asks; the coordinator takes it to Fable Analysis (or to him, if it is a GvG question for him).
- **Hypotheses (R-1039).** One Opus builder leads: it drafts and runs each test of his hypotheses (R-1038) from the
  checklist at the head of `docs/fable/TEST-QUEUE.md`. Fable Analysis turns an unclear reason of his into a
  hypothesis, reads each batch of results (about every five, always before he sees them), and decides what becomes an
  engine reading; nothing changes the engine without that read. Situations are marked on the site (R-1040). Filed
  results: `docs/fable/RESULTS.md`.
- **The review gate gets results, not summaries:** the output on the test moments and on a sample of fresh ones.
- **The daily back-ups (his word, 3 December).** When he asks for them: two backup co-ordinators, each with nested
  spares of its own: 2 Fable Analysis, 2 Fable Builders, 5 Opus Builders. None on the live coordinator (he starts a
  fresh one each day). Spares are named by kind, not lane, each in its own worktree with the remote tools off, and
  renamed for their job when briefed. A backup starts its own spares only on a line from him at the desktop.
- **Sessions.** A few are kept open at once (started at the desktop, switched to Fable before the brief). Spares
  (his word, 11 December): a few Opus and Fable spares are kept open, each in its own worktree with a do-nothing
  first turn, so the coordinator can brief them when he is away from the desktop. When one
  grows large, the coordinator moves to a fresh one, which reads the direction note.
- **Talking with him (R-1027).** He answers Fable directly in any Fable chat; the coordinator may just say "answer
  Fable in chat X". Otherwise it gives him Fable's own words, never a summary, and gives Fable his words whole, never
  a paraphrase. A read with nothing for him to answer or act on goes to him as a link to the file, with one line on
  what it is; a read with a question or action for him goes in full (pasted or attached), its questions set out (his
  word, 8 December: "just attach the full thing if there is something for me to answer or action").

## His words, kept and handed over whole (the plan audit's change 1; R-1025, R-1026)
- The coordinator appends every message of his, verbatim, to the private file by date (`.claude/discussion/denning-words/`,
  on his machine, never in the repository).
- A ruling quotes his short answer, or the sentence that decides it, and is worded by the session that asked the
  question, with his message in front of it. His long messages and anything else private stay out of the repository.
- His standing statements (nothing interim; the why always; he does not code, reads on a phone and will not watch
  replays to answer a question) sit at the top of `docs/fable/DIRECTION.md`, not only in the coordinator's memory.

## The brief to Fable (change 2)
- In this order: his message pasted whole; where his earlier words on the subject are; what the plan says about it
  now; then "say first whether the question is the right one". No options chosen in advance, no "answer briefly".
- The coordinator does not design, and does not start an Opus session to answer a question about what to build.

## Before anything reaches him (changes 3 and 4; R-1028, a trial)
- A proposal that defines a unit, a play, a definition or an order opens with a block "Checked against", and the
  coordinator sends nothing to him without it: (1) his rulings on it (RULINGS and DEFINITIONS searched by subject,
  the numbers listed, any it amends named); (2) his marks on it (review key, flag cards, Lord rows, execution rows);
  (3) the engine as it is (the reading's ENGINE_NOTES section and its real output on three matches, read by Fable
  itself; "I ran nothing" is not allowed); (4) every example he has given, in a table: holds or fails; (5) for a
  decision, where the price is read and over what window; (6) what was not checked. A proposal to replace or add
  beside a reading whose build was not read does not go to him.
- Count first: the builder's "what exists, and how often" comes before the proposal is written up for him.
- Then a cold read: one fresh Fable session gets the proposal and his words only, with one job, to break it with his
  examples and rulings (definitions only, not every measurement). He is the third reader, not the first.

## A build is tested against the need (change 5)
- **Suspended by his word of 5 December** ("make sure this isn't just building sentences or words in the report ...
  that needs to wait until we have build the engine better"): no specification carries or builds report sentences
  until he lifts it; an engine round is tested row by row against the builders' pools. When he lifts it, the test
  returns: every specification carries, written by Fable beforehand, the report's sentence it will produce on named
  moments (his own where he gave any); the builder returns those sentences as built and on ten random moments with
  links and times, and Fable reads the sentences; his examples on a subject are its standing test list; a pass mark
  is never a figure alone. (The full text: `docs/archive/workflow-cut-2026-12.md`.)

## What he sees, and when (change 6)
- Once: the end-state page, each part of the finished report with one real example line, and what it will not say.
  He approves it or says what is missing; later proposals name the line of it they change.
- One mock finished report on a match he knows, when Fable thinks it right (R-1029); he may review again later.
- Each proposal on one screen: his words it answers, quoted; the proposal in five lines; his examples, holds or
  fails; what was not checked; the question. The full note beside it.
- A wrong-turn list kept by Fable Analysis under `docs/fable/`: when anything is withdrawn, one line, a fair question
  that came back empty or a need of his not delivered, and for the second which check missed it. Read at each round's
  start; a check that keeps missing is changed.

## What runs at once
- Fable builders as checklist 2 says, each on a step Fable Analysis flagged as needing Fable; Opus builds everything
  else, beside any number of sessions on other files. Sentences runs
  beside Reading only when its list holds work of its own.
- Each lane session has its own worktree and branch (PLAN 3); documents-only commits go to main after a fetch.
- One item, one session: the coordinator gives each item on the list to one lane (the pressure fix was built twice
  on 30 November, on `round1-fix` and `batch-pressure-memory`).
- A GitHub run (trial about 17 min, Train batch 80 min or more) is started, then the session ends its turn; it does
  not wait inside the run. Never two Train batches queued. Its result is read from GitHub.
- Serial by nature: the checkpoint (trial, merge, batch), then Opus's read and the five reports, then his marks.

## Fresh sessions, state in the repository
- Every session's whole history is re-read on each message, so sessions are kept short: nothing lives only in a
  session. The state is HANDOFF.md, OPUS.md and GitHub; a fresh session costs one read of them, not a re-clone.
- The coordinator is started fresh for each sitting (or when it passes about 100k tokens), with the message:
  "Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me
  where things stand." Before it is archived it writes anything new under HANDOFF's "Open for Denning".
- A lane session takes one job (one item of its "Next"), ends it with HANDOFF rewritten and its work pushed, and
  is archived; the next job gets a fresh session. The repository is already checked out: no session clones it.
- HANDOFF.md holds one "Next" line per lane, so a new session needs no other brief.

- Starting sessions away from the desktop (2 December): a coordinator turn begun by Remote Control or by another
  session's report cannot start a session, and after an app restart only open sessions keep Remote Control. So the
  coordinator keeps one spare session a lane, started at the desktop. Fallback when away: `claude remote-control
  --spawn worktree` run in a terminal in the clone (the terminal must stay open); sessions started that way are not
  linked to the coordinator, which then writes the brief for him to paste.

## Tokens and time (his word, 1 December)
- Parallel by default: whenever a step does not need an earlier step's result, it starts now, in its own lane
  session or as a GitHub run beside the one already going (the read of fetched matches ran beside round 1's trial).
  A session that has started a run ends its turn instead of waiting; the coordinator lines up the next job while
  the run goes.
- Short sessions: the coordinator tells him, unasked, when a session (itself included) passes about 100k tokens or
  has finished its one job, and restarts or archives it once its state is on GitHub. Finished lane sessions are
  archived, not kept open.
- The cheapest model that fits the job: Fable only for engine judgement; mechanical runs, reads and pages on Opus or
  cheaper. A session's model is set when it starts, not switched after its first turn.
- A Fable session cannot be started on Fable by the Opus coordinator: the app ignores a model above the starter's
  own and starts it on Opus (Reading, 1 December). So a Fable lane is started with a one-line first message ("Wait
  for the brief; do nothing else"), switched to Fable at once (`set_session_model`, which he approves), and only
  then sent its brief; the coordinator checks the model with `get_session` before sending.
- The cloud-session tools (`claude-code-remote`, about 30k tokens a session) are off for this project (his yes, 1
  December; checked with `/context`). The setting is per folder, so the coordinator makes each lane's worktree
  itself (`git worktree add .claude/worktrees/<lane-job> -b <branch> origin/main`), runs
  `node tools/claude_noremote.mjs <that folder>`, then starts the lane session in that folder. If a session can
  only be started in a new worktree of the app's own, the script is run on that folder at once (the next session
  there starts without the tools).
- Standing yes (his word, 1 December): a fix that only changes how a run uses memory or time, moves no plays and
  passes its checks is merged and the run started again without asking him; anything that moves a play goes to him
  first.

- The documents sessions read are reviewed for size at the start of each round and whenever one grows past its
  limit (his word, 1 December): what every session reads at start (CLAUDE.md, HANDOFF.md, WORKFLOW.md, OPUS.md's
  top) is kept short; history moves out to an archive page; long pages are read by section through an index, never
  whole. The coordinator measures them and puts the trims to him with the saving in tokens. Limits (his yes, 1
  December): HANDOFF.md about 1,500 tokens (6,000 characters) as well as under 80 lines, not counting
  the "Start a new chat" block at its top, which every rewrite keeps and keeps current (his word, 1 December); OPUS.md keeps only its
  newest run report (older ones and the log are in `docs/opus/archive.md`); CLAUDE.md was cut on 13 December (R-1146,
  lifting "left as it is" of 1 December), its detail in `docs/DATA.md` and the index at the top of ENGINE_NOTES.

## Keeping him oriented
- Every coordinator reply ends with the same four lines: **On GitHub** (what is saved), **Running** (sessions and
  runs, with what each waits for), **Waiting on you** (numbered, each with a recommendation, or "nothing"), **Next**
  (what happens next and who starts it). He should never have to ask where things stand.
- Sessions are named after their lane and job, so the sidebar reads as the state. The lane sessions report to the
  coordinator; Fable Analysis may put questions to him in its own chat (R-1027), and the coordinator tracks them.
- The coordinator renames itself "GvGInfo CO-ORDINATOR" in its first turn (his word, 1 December), so he always
  knows which session to talk to; the one it replaces is archived once its state is on GitHub.
- At the start of every coordinator session, its first reply reminds him of everything under HANDOFF's "Open for
  Denning" that he has put off (his word, 1 December: "remind me when I start new chats"), not only what is new.

## Saved, and what waits on Denning
- Saved means on GitHub, confirmed with `git ls-remote` (CLAUDE.md). A session ends every turn with what is on
  GitHub, what is running, and every question for him set out in full (R-329), also written under HANDOFF's "Open
  for Denning".
- Only GvG questions go to him, in plain words, numbered, each with a recommendation, and a proposal only with its
  "Checked against" block and cold read; technical choices are Claude's (R-899), listed under "Decided by Claude this round".

## Names
- In the repository he is Denning only: no other name in any file, note, commit message or branch. Commits from
  the local clone are made as "Claude <noreply@anthropic.com>".
