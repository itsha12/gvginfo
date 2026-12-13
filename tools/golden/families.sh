#!/usr/bin/env bash
# The families (R-855; ENGINE_NOTES section 37; the old kinds that ran beside them are retired, R-894): the commands of the Train batch workflow's families
# jobs, in one file so that a chat runs exactly what GitHub runs.
#
#   tools/golden/families.sh run   <work dir> <out dir> <review key> [workers]
#       The whole of it on one machine (a chat): every counted match read (`moments.py all`, the plays file in <work dir>/plays.json), then the gates,
#       then every `cases.py` report on the stand-in prices, their files to <out dir> (data/model) under the names they have always had, and
#       <out dir>/families_run.json (what ran, the gates, the seconds each step took). Each step's own words go to <work dir>/logs/<step>.txt.
#       The gates (R-460: a reading which fails must fail loudly): no match stops with an error; no Classic row of the review key fails (R-494) unless it is
#       on the owed list (data/model/owed_rows.json: the row, the step that owes it, the date; printed in every run, Fable Analysis 47 section 2); no
#       approved truth fails (R-533); the plays agree with the digest of the last full run (data/model/plays_digest.json: the same engine reads the
#       same plays). A gate that fails does not stop the reports (they are the evidence to look at); the script then ends with an error, so the job
#       fails and nothing downstream is committed.
#
#   The same work in four steps, for several machines side by side (the faster runs, R-902, R-905; the workflow's jobs `read`, `plays`, `reports` and
#   `families`). Every step works in a <work dir> of its own machine; what one leaves for the next is named below and is carried by the workflow.
#   tools/golden/families.sh read    <work dir> <k> <n> [workers]
#       One machine's share of the reading: every n-th counted match from the k-th (`moments.py all --shard k n`). Leaves <work dir>/shard/: the
#       matches it read (parts-<k>.tgz), its words (read-<k>.txt) and its seconds (steps.read-<k>.tsv).
#   tools/golden/families.sh plays   <work dir> <out dir> <review key> [workers]
#       The shards' folders, put together in <work dir>/shards/, are joined into the plays file (`moments.py all` finds every match read and reads
#       none; a match no shard delivered is read here, and that is said), then the first gate (no match stopped with an error). A gate that fails
#       is written to <work dir>/failed.plays.txt and does not end this step with an error: the reports still run, and `finish` ends with the error.
#       FAMILIES_GATES_HERE=1 runs the other three gates here too, as before speed change 5.
#   tools/golden/families.sh gates   <work dir> <out dir> <review key>
#       The other three gates (the review key, the known truths, the digest, made again where the run says so) on the plays file in <work dir>, on a
#       machine of their own beside the reports (speed change 5). What fails goes to <work dir>/failed.gates.txt and ends nothing: `finish` ends
#       with the error, and a gate with no row in the steps table did not run and fails there too.
#   tools/golden/families.sh pressure-part <work dir> <k> <n> [workers]
#   tools/golden/families.sh pressure-join <work dir> <out dir> <n>
#       The pressure report on n machines by match (speed change 4; tools/golden/pressure_split.py, cases.py unchanged): each part reads every n-th
#       match from the k-th and leaves its results in <work dir>/pressure/part-<k>.pkl; the join, given every part there, writes the report's file
#       with cases.py's own summing, under the step name `pressure`. Its counts are sums over matches: the same file as on one machine.
#   tools/golden/families.sh reports <work dir> <out dir> <group> [workers]
#       One group of the reports (a, b, c, d, pressure, execution: `report_group` below) on the plays file in <work dir>, their files to <out dir>.
#   tools/golden/families.sh finish  <work dir> <out dir>
#       <work dir> holds what `plays` and every `reports` left (logs/, steps.*.tsv, failed*.txt, truths.json, out/): the reports' files go from
#       <work dir>/out to <out dir>, the steps into one table, and <out dir>/families_run.json is written. A report or a gate with no row in that
#       table did not run and is a failure (R-460). Ends with an error if anything failed.
#
#   tools/golden/families.sh model <work dir> <out dir> <series file>
#       The families with a held-out advice test read again on the win model's prices (`cases.py ... --prices model`), their files to
#       <out dir>/prices_model/, beside the stand-in's. Needs the plays file of `run` and the series `cases.py winmodel-series` writes. Not run by
#       the Train batch since R-904 (one price now, the stand-in's): kept for the big batch on which the win model's pricing is to be read again.
#
# Order in `run` (R-545): the timing ladder before anything is read from the advice; execution last (the longest). One report at a time by default:
# each holds the whole plays file in memory. FAMILIES_PARALLEL=1 (a machine with 16 GB) runs execution beside the others.
# FAMILIES_KEEP_PLAYS=1 keeps a plays file already read in <work dir> and runs the gates and the reports again on it (a chat taken up after a stop).
# FAMILIES_NEW_DIGEST=1 (a run after a change to the readings; the workflow's trial "new readings"): the plays are compared with the digest of the last full
# run and the difference is said, but it fails nothing, and the digest is made again from this run's plays (<out dir>/plays_digest.json).
# FAMILIES_BATCH_ADDED=1 (a run that takes a batch in; the workflow sets it when `batch.py add` changed the counted list): the plays and the moments of
# the matches read before must agree with the digest as always; their execution records may differ (the usual rank of a prot moves with the matches
# that count, R-906), which is said and fails nothing; and the digest is made again from this run's plays, the new matches in it.
# The store (tools/golden/plays_store.py): `run` and `plays` write <work dir>/plays.json.store right after the plays file (step `store`), an index of
# byte spans by which the reports, the gates and coverage.py read each match's record part by part instead of holding the 3.3 GB file (17 GB) whole. The
# workflow carries it beside the plays file; with GVG_STORE=require the steps that read the plays file stop if it is missing (R-460).
# FAMILIES_DEV=1 reads the development set only (a quick check of the script in a chat: most truths and tests are then too few to call).
set -u
MODE=${1:?run, read, plays, gates, pressure-part, pressure-join, reports, finish or model}; W=${2:?work dir}
REPO=$(cd "$(dirname "$0")/../.." && pwd)
E="$REPO/tools/replay_analysis"; G="$REPO/tools/golden"
PLAYS="$W/plays.json"; LOGS="$W/logs"; STEPS="$W/steps.tsv"
VALUES="$REPO/data/benchmarks/eventlayer_values.json"      # what the valued execution measures rest on (digest.py, the fourth hash): the file this run read with
export PYTHONDONTWRITEBYTECODE=1
mkdir -p "$LOGS"
FAILED=()

step() {            # step <name> <command...>: run it, keep its words, note how it ended, how long it took and the most memory it held
  local name=$1; shift
  echo "== $name: $*"
  mkdir -p "$W/laps"; rm -f "$W/laps/$name.txt"
  # its laps (speed change 7): where the seconds went, from tools/golden/laps/sitecustomize.py, to a file of their own and then to this job's
  # log; the step's own words (logs/<step>.txt, which the gates and the record read) are not touched
  GVG_LAPS_NEXT="$W/laps/$name.txt" PYTHONPATH="$G/laps${PYTHONPATH:+:$PYTHONPATH}" python3 -c '
import os, resource, subprocess, sys, time
name, steps, log, cmd = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
env = dict(os.environ); env["GVG_LAPS"] = env.pop("GVG_LAPS_NEXT", "-")      # the command samples itself, not this wrapper
t = time.time()
with open(log, "w") as fh: rc = subprocess.call(cmd, stdout=fh, stderr=subprocess.STDOUT, env=env)
gb = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1048576
with open(steps, "a") as fh: fh.write(f"{name}\t{rc}\t{time.time() - t:.0f}\t{gb:.1f}\n")
print(f"   ended {rc}, {time.time() - t:.0f} s, {gb:.1f} GB at most")
sys.exit(rc)' "$name" "$STEPS" "$LOGS/$name.txt" "$@"
  local rc=$?
  tail -n 4 "$LOGS/$name.txt" | cut -c1-400
  [ -s "$W/laps/$name.txt" ] && sed 's/^/   | /' "$W/laps/$name.txt" | cut -c1-300
  return $rc
}

# report name, cases.py command, file name
REPORTS="ladder:ladder:flag_ladder test:test:flag_cases numbers:numbers:numbers_cases main-fight:main-fight:main_fight_cases splits:splits:split_cases
pushes:pushes:push_cases held:held:held_cases res:res:res_cases opening:opening:opening_cases handoff:handoff:handoff_cases accounts:accounts:account_cases
split-at-all:split-at-all:split_at_all_cases energy:energy:energy_cases excuse:excuse:excuse_cases positions:positions:positions_cases
pressure:pressure:pressure_cases attempts:attempts:attempts_cases execution:execution:execution_cases"
MODEL_REPORTS="test:test:flag_cases numbers:numbers:numbers_cases main-fight:main-fight:main_fight_cases splits:splits:split_cases opening:opening:opening_cases"
GATES="moments key truths digest"
REPORT_GROUPS="a b c d pressure execution"      # the workflow's `reports` machines; every report is in one group and one only (checked by `finish`: a report with no row failed)

report_group() {     # the reports of a group, by the seconds each took on the full run of 2026-11-30 (about four minutes a group; pressure and execution alone)
  case "$1" in
    a) echo "ladder test numbers" ;;
    b) echo "main-fight splits pushes" ;;
    c) echo "held res opening handoff accounts" ;;
    d) echo "split-at-all energy excuse positions attempts" ;;
    pressure) echo "pressure" ;;
    execution) echo "execution" ;;
    *) return 1 ;;
  esac
}

report() {           # report <name> <out dir> <workers>: one cases.py report on the plays file, its file under the name it has always had
  local name=$1 out=$2 jobs=$3 r n cmd file
  for r in $REPORTS; do
    IFS=: read -r n cmd file <<< "$r"
    [ "$n" = "$name" ] || continue
    if [ "$name" = pressure ]; then step "$name" python3 "$E/cases.py" "$cmd" "$PLAYS" --json "$out/$file.json" --jobs "$jobs"      # read from the replays, match by match: every core
    else step "$name" python3 "$E/cases.py" "$cmd" "$PLAYS" --json "$out/$file.json"; fi      # the plays file through its store (cases._plays; lean_report.py retired, ENGINE_NOTES 9)
    return $?
  done
  echo "no report is named $name"; return 2
}

gates() {            # gates <out dir> <review key>: the plays file against the four gates; what fails goes to FAILED and stops nothing
  gate_moments; gates_file "$@"
}

gate_moments() {     # the first gate, read off the join's own words: no match stopped with an error
  grep -Eq '^[0-9]+ matches, [0-9]+ moments, 0 errors' "$LOGS/moments.txt" || FAILED+=("a match stopped with an error (moments.txt)")
}

gates_file() {       # gates_file <out dir> <review key>: the other three (the review key, the known truths, the digest), each on the plays file
  local out=$1 key=$2
  step key python3 "$G/review.py" score "$PLAYS" --key "$key" || FAILED+=("the review key: a Classic row not on the owed list fails (key.txt; the list is data/model/owed_rows.json)")
  step truths python3 "$G/truths.py" "$PLAYS" --json "$W/truths.json" || FAILED+=("a known truth fails (truths.txt)")
  if [ "${FAMILIES_NEW_DIGEST:-0}" = 1 ]; then      # after a change to the readings: the plays are meant to differ, so the digest is compared, said, and made again
    step digest python3 "$G/digest.py" check "$PLAYS" "$REPO/data/model/plays_digest.json" --values "$VALUES" || true
    step digest-make python3 "$G/digest.py" make "$PLAYS" "$out/plays_digest.json" --values "$VALUES" || FAILED+=("the digest could not be made again (digest-make.txt)")
  elif [ "${FAMILIES_BATCH_ADDED:-0}" = 1 ]; then  # a batch is taken in: plays and moments held as always, the execution records' move said (R-906), the digest made again
    step digest python3 "$G/digest.py" check "$PLAYS" "$REPO/data/model/plays_digest.json" --values "$VALUES" --batch || FAILED+=("the plays differ from the digest of the last full run (digest.txt)")
    step digest-make python3 "$G/digest.py" make "$PLAYS" "$out/plays_digest.json" --values "$VALUES" || FAILED+=("the digest could not be made again (digest-make.txt)")
  else
    step digest python3 "$G/digest.py" check "$PLAYS" "$REPO/data/model/plays_digest.json" --values "$VALUES" || FAILED+=("the plays differ from the digest of the last full run (digest.txt)")
  fi
}

read_all() {         # read_all <workers>: the plays file, from the matches already read in <work dir>/plays.json.parts (a run that stopped, or the shards) and the rest read here
  local jobs=$1
  if [ "${FAMILIES_KEEP_PLAYS:-0}" = 1 ] && [ -s "$PLAYS" ] && [ -s "$LOGS/moments.txt" ]; then
    echo "== moments: kept ($PLAYS was read before; FAMILIES_KEEP_PLAYS=1)"
    grep -P '^moments\t' "$STEPS" > "$STEPS.new" 2>/dev/null; mv "$STEPS.new" "$STEPS"
  else
    : > "$STEPS"
    step moments python3 "$E/moments.py" all "$PLAYS" --jobs "$jobs" ${FAMILIES_DEV:+--dev} || { echo "STOPPED (R-460): moments.py all did not finish; see $LOGS/moments.txt"; exit 1; }
  fi
}

write_store() {      # the store beside the plays file (plays_store.py): what the reports and coverage.py read the file through
  step store python3 "$G/plays_store.py" write "$PLAYS" || { echo "STOPPED (R-460): the store of $PLAYS could not be written; see $LOGS/store.txt"; exit 1; }
}

need_store() {       # with GVG_STORE=require (the workflow), a plays file with no store beside it stops the step (R-460): never a silent load of the whole file
  if [ "${GVG_STORE:-}" = require ] && [ ! -s "$PLAYS.store" ]; then echo "STOPPED (R-460): no store at $PLAYS.store and GVG_STORE=require (the step \`plays\` writes it; the workflow carries it)"; exit 1; fi
}

record() {           # record <out dir>: families_run.json from the steps table, the logs and the failures (the FAILED of this run and every failed*.txt left in <work dir>)
  local out=$1
  { printf '%s\n' "${FAILED[@]:-}"; cat "$W"/failed.*.txt 2>/dev/null; } | awk 'NF && !seen[$0]++' > "$W/failed.txt"
  python3 - "$W" "$out" "$REPO" <<'PY'
import json, os, re, subprocess, sys
W, OUT, REPO = sys.argv[1:4]
log = lambda n: open(os.path.join(W, "logs", n + ".txt"), errors="replace").read() if os.path.exists(os.path.join(W, "logs", n + ".txt")) else ""
steps = [l.rstrip("\n").split("\t") for l in open(os.path.join(W, "steps.tsv")) if l.strip()]
last = lambda text, start: next((l.strip() for l in reversed(text.splitlines()) if l.strip().startswith(start)), None)
m = re.search(r"^(\d+) matches, (\d+) moments, (\d+) errors", log("moments"), re.M)
key_line = last(log("key"), "The review key:")
k = lambda what: int(x.group(1)) if key_line and (x := re.search(r"(\d+) " + re.escape(what), key_line)) else 0
truths = json.load(open(os.path.join(W, "truths.json")))["truths"] if os.path.exists(os.path.join(W, "truths.json")) else []
tv = lambda v: sum(1 for t in truths if t["approved"] and t["verdict"] == v)
dig = [l.strip() for l in log("digest").splitlines() if l.strip()]
git = lambda *a: subprocess.run(["git", "-C", REPO, *a], capture_output=True, text=True).stdout.strip()
failed = [l for l in open(os.path.join(W, "failed.txt")).read().splitlines() if l.strip()]
out = {"about": "The families job (tools/golden/families.sh): every counted match, and the games kept as tests only (`tests_only` of `matches`), read by the engine, its gates, and the cases.py reports whose files sit beside this one. "
                "Read by the learning report's section \"The families: each held-out test\" and by the model page.",
       # the commit the run was started from: GitHub's own word for it in the workflow (a job there commits the batch locally before this step, so
       # `git describe` named a commit nobody else has, with "-dirty": e9f875c-dirty on the one rebuild); in a chat, the checkout's, "-dirty" if it differs
       "commit": (os.environ.get("GITHUB_SHA") or "")[:7] or git("describe", "--always", "--dirty"), "branch": os.environ.get("GITHUB_REF_NAME") or git("rev-parse", "--abbrev-ref", "HEAD"),
       "matches": int(m.group(1)) if m else None, "moments": int(m.group(2)) if m else None, "errors": int(m.group(3)) if m else None,
       "tests_only": int(x.group(1)) if (x := re.search(r"^of them (\d+) kept as tests only", log("moments"), re.M)) else 0,      # R-866: read and scored, counted in nothing
       # the plays of every match read: the made digest's count where the digest was made again (the check's own count is of the matches it compared, so
       # of the matches read before alone when a batch is taken in)
       "plays": int(x.group(1).replace(",", "")) if (x := re.search(r"^digest of \d+ matches, ([\d,]+) plays", log("digest-make"), re.M) or re.search(r"\(([\d,]+) plays\)", log("digest"))) else None,
       # the owed list (data/model/owed_rows.json, read by review.py score): the failing Classic rows the gate lets by, each with the step that owes it
       "key": {"line": key_line, "classic_pass": k("classic, pass"), "classic_fail": k("FAIL"),
               "gate": last(log("key"), "The gate:"), "owed": [l.strip()[5:] for l in log("key").splitlines() if l.startswith("  owed ")],
               "owed_now_passing": [l.split()[4] for l in log("key").splitlines() if l.startswith("OWED ROW NOW PASSES:")],
               "failing_not_owed": [l.split()[2] for l in log("key").splitlines() if l.startswith("FAIL classic ")]},
       "truths": {"hold": tv("HOLDS"), "fail": tv("FAILS"), "not_clear": tv("NOT CLEAR"), "too_few": tv("TOO FEW"), "failing": [t["id"] for t in truths if t["approved"] and t["verdict"] == "FAILS"]},
       "digest": {"lines": dig[-2:], "agrees": any(s[0] == "digest" and s[1] == "0" for s in steps), "made_again": any(s[0] == "digest-make" and s[1] == "0" for s in steps),
                  "records_moved": any("this run takes a batch in" in l for l in dig)},      # a batch taken in moved the execution records of the matches read before (R-906): said, failing nothing
       "gates_failed": failed, "steps": {s[0]: {"ended": int(s[1]), "seconds": int(s[2]), "gb": float(s[3])} for s in steps}}
json.dump(out, open(os.path.join(OUT, "families_run.json"), "w"), ensure_ascii=False, indent=1)
print(f"written: {os.path.join(OUT, 'families_run.json')}")
PY
  mapfile -t FAILED < "$W/failed.txt"
}

if [ "$MODE" = run ]; then
  OUT=${3:?out dir}; KEY=${4:?review key}; JOBS=${5:-2}
  mkdir -p "$OUT"
  read_all "$JOBS"
  write_store
  gates "$OUT" "$KEY"
  EXEC_PID=""
  if [ "${FAMILIES_PARALLEL:-0}" = 1 ]; then
    ( report execution "$OUT" "$JOBS" ) & EXEC_PID=$!
  fi
  for r in $REPORTS; do
    name=${r%%:*}
    [ "$name" = execution ] && continue
    report "$name" "$OUT" "$JOBS" || FAILED+=("the report $name stopped ($name.txt)")
  done
  if [ -n "$EXEC_PID" ]; then wait "$EXEC_PID" || FAILED+=("the report execution stopped (execution.txt)")
  else report execution "$OUT" "$JOBS" || FAILED+=("the report execution stopped (execution.txt)"); fi
  rm -f "$W"/failed.*.txt
  record "$OUT"
elif [ "$MODE" = read ]; then
  K=${3:?which shard}; N=${4:?of how many}; JOBS=${5:-2}
  mkdir -p "$W/shard"
  STEPS="$W/shard/steps.read-$K.tsv"; : > "$STEPS"
  step "read-$K" python3 "$E/moments.py" all "$PLAYS" --shard "$K" "$N" --jobs "$JOBS" ${FAMILIES_DEV:+--dev} || { echo "STOPPED (R-460): shard $K of $N did not finish; see $LOGS/read-$K.txt"; exit 1; }
  cp "$LOGS/read-$K.txt" "$W/shard/"
  tar -czf "$W/shard/parts-$K.tgz" -C "$W" "$(basename "$PLAYS").parts" || { echo "STOPPED (R-460): shard $K of $N could not be packed"; exit 1; }
  ls -la "$W/shard"
  exit 0
elif [ "$MODE" = plays ]; then
  OUT=${3:?out dir}; KEY=${4:?review key}; JOBS=${5:-2}
  mkdir -p "$OUT"
  if ls "$W"/shards/parts-*.tgz > /dev/null 2>&1; then
    for t in "$W"/shards/parts-*.tgz; do tar -xzf "$t" -C "$W" || { echo "STOPPED (R-460): $t could not be unpacked"; exit 1; }; done
    cp "$W"/shards/steps.read-*.tsv "$W"/ 2>/dev/null; cp "$W"/shards/read-*.txt "$LOGS"/ 2>/dev/null
    echo "== the shards: $(ls "$W"/shards/parts-*.tgz | wc -l) joined, $(ls "$PLAYS.parts" | grep -v -E '^(errors|none)\.' | grep -c '\.json$') matches read by them"
  fi
  STEPS="$W/steps.plays.tsv"
  read_all "$JOBS"
  write_store
  grep -h "taken up where it stopped" "$LOGS/moments.txt" | cut -c1-300      # how many matches the shards delivered and how many were read here
  # the other three gates (2.4 min) run in the step `gates`, on a machine of their own beside the reports (speed change 5); FAMILIES_GATES_HERE=1
  # runs them here, as before
  if [ "${FAMILIES_GATES_HERE:-0}" = 1 ]; then gates "$OUT" "$KEY"; else gate_moments; fi
  printf '%s\n' "${FAILED[@]:-}" | awk 'NF' > "$W/failed.plays.txt"
  if [ ${#FAILED[@]} -gt 0 ]; then echo; echo "A GATE FAILED (R-460; the reports still run, and the last step ends with the error):"; printf '  - %s\n' "${FAILED[@]}"; fi
  exit 0
elif [ "$MODE" = gates ]; then
  OUT=${3:?out dir}; KEY=${4:?review key}
  [ -s "$PLAYS" ] || { echo "STOPPED (R-460): no plays file at $PLAYS (the step \`plays\` first)"; exit 1; }
  mkdir -p "$OUT"
  need_store      # the gates read the plays file through its store too (lean.py retired, export-fix)
  STEPS="$W/steps.gates.tsv"; : > "$STEPS"
  gates_file "$OUT" "$KEY"
  printf '%s\n' "${FAILED[@]:-}" | awk 'NF' > "$W/failed.gates.txt"
  if [ ${#FAILED[@]} -gt 0 ]; then echo; echo "A GATE FAILED (R-460; the reports still run, and the last step ends with the error):"; printf '  - %s\n' "${FAILED[@]}"; fi
  exit 0
elif [ "$MODE" = pressure-part ]; then
  K=${3:?which part}; N=${4:?of how many}; JOBS=${5:-2}
  [ -s "$PLAYS" ] || { echo "STOPPED (R-460): no plays file at $PLAYS (the step \`plays\` first)"; exit 1; }
  mkdir -p "$W/pressure"
  need_store
  STEPS="$W/steps.pressure-$K.tsv"; : > "$STEPS"
  step "pressure-part-$K" python3 "$G/pressure_split.py" part "$PLAYS" "$K" "$N" "$W/pressure/part-$K.pkl" --jobs "$JOBS" || { echo "STOPPED (R-460): part $K of $N of the pressure report did not finish"; exit 1; }
  exit 0
elif [ "$MODE" = pressure-join ]; then
  OUT=${3:?out dir}; N=${4:?how many parts}
  [ -s "$PLAYS" ] || { echo "STOPPED (R-460): no plays file at $PLAYS (the step \`plays\` first)"; exit 1; }
  mkdir -p "$OUT"
  need_store
  STEPS="$W/steps.pressure.tsv"; : > "$STEPS"      # the row `pressure`, as when one machine ran the report (finish looks for it)
  PARTS=(); for k in $(seq 0 $((N - 1))); do PARTS+=("$W/pressure/part-$k.pkl"); done
  step pressure python3 "$G/pressure_split.py" join "$PLAYS" "$OUT/pressure_cases.json" "${PARTS[@]}" || FAILED+=("the report pressure stopped (pressure.txt)")
  printf '%s\n' "${FAILED[@]:-}" | awk 'NF' > "$W/failed.pressure.txt"
elif [ "$MODE" = reports ]; then
  OUT=${3:?out dir}; GROUP=${4:?which group of reports}; JOBS=${5:-2}
  NAMES=$(report_group "$GROUP") || { echo "no group of reports is named $GROUP (one of: $REPORT_GROUPS)"; exit 2; }
  [ -s "$PLAYS" ] || { echo "STOPPED (R-460): no plays file at $PLAYS (the step \`plays\` first)"; exit 1; }
  mkdir -p "$OUT"
  need_store
  STEPS="$W/steps.$GROUP.tsv"; : > "$STEPS"
  for name in $NAMES; do report "$name" "$OUT" "$JOBS" || FAILED+=("the report $name stopped ($name.txt)"); done
  printf '%s\n' "${FAILED[@]:-}" | awk 'NF' > "$W/failed.$GROUP.txt"
elif [ "$MODE" = finish ]; then
  OUT=${3:?out dir}
  mkdir -p "$OUT"
  [ -s "$W/steps.plays.tsv" ] || { echo "STOPPED (R-460): nothing of the step \`plays\` is in $W (steps.plays.tsv)"; exit 1; }
  if [ -d "$W/out" ] && [ "$(cd "$W/out" && pwd)" != "$(cd "$OUT" && pwd)" ]; then cp "$W"/out/*.json "$OUT"/ || FAILED+=("no report file was found in $W/out"); fi
  { ls "$W"/steps.read-*.tsv 2>/dev/null | sort -V | xargs -r cat; cat "$W/steps.plays.tsv"; cat "$W/steps.gates.tsv" 2>/dev/null; ls "$W"/steps.pressure-*.tsv 2>/dev/null | sort -V | xargs -r cat; for g in $REPORT_GROUPS; do cat "$W/steps.$g.tsv" 2>/dev/null; done; } > "$STEPS"
  for name in $GATES $(for r in $REPORTS; do echo "${r%%:*}"; done); do      # R-460: what has no row did not run (a machine that never started, a file not carried over)
    grep -q -P "^\Q$name\E\t" "$STEPS" || FAILED+=("$name did not run: it has no row in the steps table")
  done
  record "$OUT"
elif [ "$MODE" = model ]; then
  OUT=${3:?out dir}; SERIES=${4:?series file}
  [ -s "$PLAYS" ] || { echo "STOPPED (R-460): no plays file at $PLAYS (run the families job first)"; exit 1; }
  [ -s "$SERIES" ] || { echo "STOPPED (R-460): no win model series at $SERIES (cases.py winmodel-series)"; exit 1; }
  mkdir -p "$OUT/prices_model"
  for r in $MODEL_REPORTS; do
    IFS=: read -r name cmd file <<< "$r"
    step "model-$name" python3 "$E/cases.py" "$cmd" "$PLAYS" --json "$OUT/prices_model/$file.json" --prices model --series "$SERIES" || FAILED+=("the report $name on the win model's prices stopped (model-$name.txt)")
  done
else
  echo "run, read, plays, gates, pressure-part, pressure-join, reports, finish or model"; exit 2
fi

if [ ${#FAILED[@]} -gt 0 ]; then
  echo; echo "FAILED (R-460):"; printf '  - %s\n' "${FAILED[@]}"
  exit 1
fi
[ "$MODE" = reports ] && { echo; echo "The reports of group $GROUP ran."; exit 0; }
[ "$MODE" = pressure-join ] && { echo; echo "The pressure report ran, joined from its parts."; exit 0; }
echo; echo "The families job: every gate holds and every report ran."
