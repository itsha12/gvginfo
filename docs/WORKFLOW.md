# How the work is run (Claude Code)

Replaced in place, not appended. Read by the coordinator at every start and by a lane session when it is unsure
whose a job is. The plan itself is `docs/PLAN.md`; the state is `docs/HANDOFF.md`; Opus's notes are `docs/OPUS.md`.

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
| Coordinator (one, pinned) | Opus | none but this file, CLAUDE.md's Claude Code section and HANDOFF's "Open for Denning" | Talks with Denning, starts and briefs the lane sessions, sends them his words, checks their work on GitHub, keeps one list of what waits on him |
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
  direction note (`docs/fable/DIRECTION.md`: the plan, the reasons, what is ruled out) that each session reads first.
- **What it does not do.** Routing, git, HANDOFF and CHANGELOG rewrites, waiting on runs, building by default. The
  coordinator commits what it writes. It reads freely and may run read-only scripts outside the repository.
- **When a build needs Fable.** Fable Analysis flags any step it judges needs Fable to build (a reading that is a
  deep GvG call throughout, such as the execution whys), says why, and proposes it to the coordinator; the coordinator
  starts a Fable builder for that step only.
- **Builders ask, never guess.** A builder that meets a judgement call the specification does not settle stops and
  asks; the coordinator takes it to Fable Analysis (or to him, if it is a GvG question for him).
- **The review gate gets results, not summaries:** the output on the test moments and on a sample of fresh ones.
- **The daily back-ups (his word, 3 December).** When he asks for them: two backup co-ordinators, each with nested
  spares of its own: 2 Fable Analysis, 2 Fable Builders, 5 Opus Builders. None on the live coordinator (he starts a
  fresh one each day). Spares are named by kind, not lane, each in its own worktree with the remote tools off, and
  renamed for their job when briefed. A backup starts its own spares only on a line from him at the desktop.
- **Sessions.** A few are kept open at once (started at the desktop, switched to Fable before the brief). When one
  grows large, the coordinator moves to a fresh one, which reads the direction note.
- **Relaying to him.** The coordinator gives him Fable's own words: its message or answer in full (or the file it
  wrote, sent to him), with at most a line or two of framing. No summary in its place (his word: he got much more
  from the Fable chat itself than from the coordinator's summary).

## What runs at once
- At most one Fable builder at a time (Fable Analysis sessions do not count), beside any number of Opus sessions on other files. Sentences runs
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
  newest run report (older ones and the log are in `docs/opus/archive.md`); CLAUDE.md is left as it is.

## Keeping him oriented
- Every coordinator reply ends with the same four lines: **On GitHub** (what is saved), **Running** (sessions and
  runs, with what each waits for), **Waiting on you** (numbered, each with a recommendation, or "nothing"), **Next**
  (what happens next and who starts it). He should never have to ask where things stand.
- Sessions are named after their lane and job, so the sidebar reads as the state; only the coordinator talks with
  him about the plan, and the lane sessions report to the coordinator.
- The coordinator renames itself "GvGInfo CO-ORDINATOR" in its first turn (his word, 1 December), so he always
  knows which session to talk to; the one it replaces is archived once its state is on GitHub.
- At the start of every coordinator session, its first reply reminds him of everything under HANDOFF's "Open for
  Denning" that he has put off (his word, 1 December: "remind me when I start new chats"), not only what is new.

## Saved, and what waits on Denning
- Saved means on GitHub, confirmed with `git ls-remote` (CLAUDE.md). A session ends every turn with what is on
  GitHub, what is running, and every question for him set out in full (R-329), also written under HANDOFF's "Open
  for Denning".
- The coordinator brings him only GvG questions, in plain words, numbered, each with a recommendation; technical
  choices are Claude's (R-899) and listed under "Decided by Claude this round".

## Names
- In the repository he is Denning only: no other name in any file, note, commit message or branch. Commits from
  the local clone are made as "Claude <noreply@anthropic.com>".
