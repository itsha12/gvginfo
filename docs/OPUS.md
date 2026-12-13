# Opus's work

Opus sessions follow this page; Fable Analysis reads `docs/fable/DIRECTION.md` first, then its brief, and never edits
this file. Rewritten on 13 December 2026 to the workflow as it is run (R-1146); what it held before is in
`docs/opus/archive.md` under that date.

The plan is `docs/PLAN.md` (R-897 to R-905): the match report is the output; work goes in rounds (one bundle, one
checkpoint, one marking by him on the report) and in lanes, by the files a chat may change (R-900). Who does what is
`docs/WORKFLOW.md`, "Who does what": Opus builds by default, in every lane; a Fable builder only for a step Fable
Analysis flags (WORKFLOW checklist 2). The lanes:
- **Reading:** the measurement modules (`moments.py`, `jobs.py`, `execution.py` and the rest), built by Opus builders to
  Fable Analysis's specification; several may build at once, one piece a round moving plays (R-1070).
- **Sentences** (`cases.py`) and **Report** (`tools/report/`, the site): closed until he opens them (R-1046).
- **Background:** fetching matches ("Update matches", "Fetch replays", the henchman check), reading a checkpoint's
  trial and Train batch, the five reports a round, the readability test (one a round, at the checkpoint), the
  hypothesis tests (one Opus lead, R-1039, R-1144), and documentation.

## Ground rules for Opus
- Opus builders file his rulings (the next number, his words quoted), rewrite HANDOFF's State (never the
  coordinator's "Open for Denning"), keep ENGINE_NOTES, DEFINITIONS and the CHANGELOG on main, in documents-only
  commits. Engine code is built on a branch and lands with its round (R-898); no docs on engine branches.
- Site work is done on a branch and goes to main only once Denning approves.
- Claude decides the small items (R-899) and lists them; what goes to him goes once, on the round's list.
- At the start of every Opus session: fetch main, read HANDOFF.md, then this file and the brief.
- Before every push: fetch and rebase on the branch's newest commit; confirm with `git ls-remote`.
- No full pass in a chat (R-899): full runs are a checkpoint's trial and Train batch, on GitHub. Local runs on
  Python 3.14 (`py -3.14`, `PYTHONUTF8=1`).
- Denning's preferences and CLAUDE.md's rules apply in full (explain in GvG terms; never print a sealed field).

## The match report (the output, R-897)
- The page: `#/report/<match id>` (`assets/js/pages/report.js`), opened from Recent matches and a guild's results;
  one file a counted match on the `reports` branch, made by `tools/report/export.py` after a full run. The clean view
  prints the PDF. The spec: the Docs artifact "GvG Info: match report spec".
- His points of 2 December (a clearer report, two rounds), on main: a card reads the situation (lead), Decision (the only
  bold), the split, Win chance, "In other matches" (the team's own answer's average in similar spots, the best answer when
  another, and in plain words whether the gap is real; the held-out test said shortly), Result (a split's trade folded in as
  "On the split" and "Elsewhere"), then the details (flag situation, pit, morale, main fight). An answer row only on a
  push. No base res row on a card. The opening: each team on its own line, the chance at 0:00 and 1:00. A window's
  deaths folded, counts in the title. The five round 1 reports exported again with Sentences' f762917a (run 46787884693).
  Less repetition (2 December, report-clearer-2): an account's "Deaths:" result line goes when the folded window gives
  the same counts (as on flag cards); the folded title names the card's team first; "Elsewhere" says each team's losses
  in full and stops before the match's end and boosts (both in the result already). His 13 points checked on the five
  live reports: all of the page's share done; the words of "is defended by" and "X flagging on Y" are Sentences'.
- His changes from MBP v Crew (2 December, report-clearer-3): a card's title is what happens with its kind ("Flag: Crew's
  Mesmer sets off for a flag (single run)."; a split's head without "sent against X"), the kind of call, who decides and
  the swing muted beside it; "In other matches" as "MBP's decision (...): +4.7 WP on average (60 cases)" then "No clear
  better option. A runner out by 15 s: +8.7 WP (60 cases) [within margin]." or "Clear better option. ..."; morale at
  the window's start and end ("MBP 0% → MBP 0%", a line a team; the exporter reads the end from the replay's own record,
  `morale_end` on a flag card, `morale` [start, end] on an account, checked equal to the cards' start values 80 of 80);
  the details folded as "Additional context" (a split: the split, morale, pit, main fight; a flag card: flag situation,
  main fight, morale; a push: flag situation, morale, pit, main fight). The title keeps the marked text, so no mark is
  reworded by it. Decided by Claude: "MBP's decision (…)" without his semicolon before the bracket.
- His point 5 (b) (2 December, report-clearer-4): the held-out line is off the cards; the report's foot says once,
  under 'Is "In other matches" advice?', one line a kind of moment in the report (a split of one player ... four or
  more, from each split's `tested` line: "holds as advice" with its gain, or "a description only"), and a flag run as
  a description only, since the report files carry no held-out test for flag cards. The old foot sentence ("readings,
  not advice") is gone. A per-kind sentence from Sentences replaces the page's words once the files carry one.
- Marking (`assets/js/pages/report-marks.js`, his formats, 2026-11-30): a decision (a flag moment, each Other moments
  line) is graded as on the Game review (Classic, Visible, Weak, No decision, Repeat; then Correct, Partly, Incorrect
  with what is off); a death as on the Execution view (Correct, Partly, Incorrect with what is off), optional and left
  out of the rows not marked yet (his word). Moments left out and a note on the match at the foot. Saved to
  `data/model/report_marks.json`; a moment reworded since his mark is flagged and starts clean, the old mark kept.
- The exporter: `export.py <engine checkout> <plays file> <winchance file> <reports checkout>` (one price, the
  stand-in's, R-904: no `--prices model`). No Python on this computer: run it on GitHub with the workflow "Export match
  reports" (`.github/workflows/export-reports.yml`, on the branch `round1-export` and on main): it downloads the Train
  batch's `families` artifact, runs `cases.py winchance` and the exporter with the engine at the batch's finish commit
  (the run's own commit lacks the batch's `counted.json`), and commits to `reports`. `gh run download` from this
  computer fetches the artifact too (171 MB). A batch that is not a trial keeps `families` one day: round 1's batch's
  plays file is kept on the branch `plays` (`46674645824/`, two parts and its sha256, byte for byte the artifact's), which
  the workflow reads when the artifact is gone. Keep a later batch's there the same way before its day is out.

## How Opus reads a trial (his "Trial" = yes or "new readings" run of the Train batch)
- The families are four jobs (R-902, R-905): `read` (sixteen machines), `plays` (the gates' words), `reports` (six),
  `families` (the record, the artifact). `gh run view <id> --log --job <job>`; `git fetch --depth 1 origin
  trial-output:refs/remotes/origin/trial-output` and `git archive` it to a scratch folder. `steps.tsv` (every step 0),
  `logs/key.txt` (Classic rows), `logs/truths.txt`, `logs/digest.txt` (no match differs, unless "new readings"),
  `differ.txt` (what moved in the reports). One price is reported: the win model's fit of record (R-981; batch 18 today).
- `site/flag_cards.json` and `site/execution_rows.json` to main's `data/model/` only when a round's merge lands (say
  how many of his marked cards ask to be marked again); `winchance.json.gz` is the exporter's input.
- Report under "Run reports".
- A stored replay counts only once a Train batch has taken it in (`data/model/counted.json`, R-901): a trial reads the
  counted matches alone; the Train batch with "add batch" = yes adds the fetched ones.

## Run reports
- Every run report is in `docs/opus/archive.md` (the newest there is round 1's Train batch, 1 December). A new one
  is written in the round's hand-in and read by the coordinator; this page keeps none.

## Starting a chat
- Opus: the coordinator's brief names the lane and the job; then HANDOFF.md and this file.
- Fable Analysis: `docs/fable/DIRECTION.md` first, then its brief.

## Log
- In `docs/opus/archive.md`: new entries go at the top of its Log.
