# The plays-file store: build plan (co-ordinator, 8 December 2026)

Approved by Denning, 8 December night: "Yes, proceed with the build with moments records included." Starts when
Python 3.14 (py314-switch) has merged to main. He gives little input while it builds: the co-ordinator runs it,
hands off builders and itself when sessions grow large, and may use every spare (bk3-*, bk4-*), switching Fable
spares to Opus if builders run out (keep one or two Fable open).

Design inputs (both read in full before building):
- bk3-fb-1-plays-memory-ideas.md (idea 1: a store by match and part, read on demand)
- bk4-fb-1-plays-memory-review.md (its four changes and two extra tests)
- the 3.14 builder's py314-switch.md and its `lean_report.py` (the store replaces that file's `_load`)

Fable directing the builders: not needed (co-ordinator's call). It is tooling with two Fable reviews already; the
byte-identical test settles correctness. A builder meeting a GvG question stops and asks the co-ordinator.

## What is built
A store beside the plays file, made by one writer from any plays file, holding each match's record by part and the
moment records; a reader that looks like today's `D` (light handles by match, a part read when asked for, kept under
a memory budget with the least recently used dropped, a plain mapping class so a copy fetches every part and a wrong
use fails loudly); a plain load when no store sits beside the file. The plays file stays the archive.
The moment records: the price reads four fields of every record at once (cases.py ~160), so the store serves those
fields for all matches together, not each record whole.

## Pieces
0. Interface (owner of A, about 1 hour): the reader's calls, the budget, the fallback, the store's file layout; written
   to this folder as store-interface.md before B to D start.
A. Writer, reader, moment records in the store; tests: the store put back together equals a plain load, same order;
   every report on the dev set with budget nought and a check that stops on any part changed in place. Owner: joins
   B to D, runs the trials, merges. Files: tools/golden/.
B. Workflows carry the store (train-batch.yml's jobs, compare-prices.yml, export-reports.yml); pressure_split.py's
   shim removed; trial_output.sh. Files: .github/workflows/, tools/golden/pressure_split.py, trial_output.sh.
C. cases.py's six loading lines (119, 4625, 5056, 5610, 5703, 5765) and the moment records' line, through lean_report's
   one loading function. Sentences lane. Must not land while a run is stopped half way (it moves moments._engine_key).
D. tools/report/export.py's one line. Report lane.
Each on its own branch off main after 3.14's merge; A merges them into one branch; two trials (each report
byte-identical to the last trial, digest unchanged; peak memory per report recorded); then main, a Development check,
ls-remote. ENGINE_NOTES 9 and 37 updated, and a note that cases.py now imports from tools/golden/.

## Sessions (assigned when it starts)
A: bk3-ob-1. B: bk3-ob-2. C: bk3-ob-3. D: bk3-ob-4 (small; may also take ENGINE_NOTES). Spares after: bk3-ob-5,
bk4-ob-1..5, bk4-fb-2, bk3-fb-2 (Fable), bk3-fa-2, bk4-fa-1, bk4-fa-2 (Fable Analysis; keep one or two Fable).
Backup co-ordinator: bk4-coord (local_132540b2).
