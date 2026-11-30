#!/usr/bin/env bash
# The families (R-855; ENGINE_NOTES section 37; the old kinds that ran beside them are retired, R-894): the commands of the Train batch workflow's `families` job, in one
# file so that a chat runs exactly what GitHub runs.
#
#   tools/golden/families.sh run   <work dir> <out dir> <review key> [workers]
#       Every counted match read (`moments.py all`, the plays file in <work dir>/plays.json), then the gates, then every `cases.py` report on the
#       stand-in prices, their files to <out dir> (data/model in the workflow) under the names they have always had, and <out dir>/families_run.json
#       (what ran, the gates, the seconds each step took). Each step's own words go to <work dir>/logs/<step>.txt.
#       The gates (R-460: a reading which fails must fail loudly): no match stops with an error; no Classic row of the review key fails (R-494); no
#       approved truth fails (R-533); the plays agree with the digest of the last full run (data/model/plays_digest.json: the same engine reads the
#       same plays). A gate that fails does not stop the reports (they are the evidence to look at); the script then ends with an error, so the job
#       fails and nothing downstream is committed.
#   tools/golden/families.sh model <work dir> <out dir> <series file>
#       The families with a held-out advice test read again on the win model's prices (`cases.py ... --prices model`), their files to
#       <out dir>/prices_model/, beside the stand-in's. Needs the plays file of `run` and the series the prepare job writes
#       (`cases.py winmodel-series`).
#
# Order (R-545): the timing ladder before anything is read from the advice; execution last (the longest). One report at a time by default: each
# holds the whole plays file in memory. FAMILIES_PARALLEL=1 (a machine with 16 GB) runs execution beside the others.
# FAMILIES_KEEP_PLAYS=1 keeps a plays file already read in <work dir> and runs the gates and the reports again on it (a chat taken up after a stop).
# FAMILIES_NEW_DIGEST=1 (a run after a change to the readings; the workflow's trial "new readings"): the plays are compared with the digest of the last full
# run and the difference is said, but it fails nothing, and the digest is made again from this run's plays (<out dir>/plays_digest.json).
# FAMILIES_DEV=1 reads the development set only (a quick check of the script in a chat: most truths and tests are then too few to call).
set -u
MODE=${1:?run or model}; W=${2:?work dir}; OUT=${3:?out dir}
REPO=$(cd "$(dirname "$0")/../.." && pwd)
E="$REPO/tools/replay_analysis"; G="$REPO/tools/golden"
PLAYS="$W/plays.json"; LOGS="$W/logs"; STEPS="$W/steps.tsv"
export PYTHONDONTWRITEBYTECODE=1
mkdir -p "$LOGS" "$OUT"
FAILED=()

step() {            # step <name> <command...>: run it, keep its words, note how it ended, how long it took and the most memory it held
  local name=$1; shift
  echo "== $name: $*"
  python3 -c '
import resource, subprocess, sys, time
name, steps, log, cmd = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
t = time.time()
with open(log, "w") as fh: rc = subprocess.call(cmd, stdout=fh, stderr=subprocess.STDOUT)
gb = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1048576
with open(steps, "a") as fh: fh.write(f"{name}\t{rc}\t{time.time() - t:.0f}\t{gb:.1f}\n")
print(f"   ended {rc}, {time.time() - t:.0f} s, {gb:.1f} GB at most")
sys.exit(rc)' "$name" "$STEPS" "$LOGS/$name.txt" "$@"
  local rc=$?
  tail -n 4 "$LOGS/$name.txt" | cut -c1-400
  return $rc
}

# report name, cases.py command, file name
REPORTS="ladder:ladder:flag_ladder test:test:flag_cases numbers:numbers:numbers_cases main-fight:main-fight:main_fight_cases splits:splits:split_cases
pushes:pushes:push_cases held:held:held_cases res:res:res_cases opening:opening:opening_cases handoff:handoff:handoff_cases
split-at-all:split-at-all:split_at_all_cases energy:energy:energy_cases excuse:excuse:excuse_cases positions:positions:positions_cases
pressure:pressure:pressure_cases attempts:attempts:attempts_cases"
MODEL_REPORTS="test:test:flag_cases numbers:numbers:numbers_cases main-fight:main-fight:main_fight_cases splits:splits:split_cases opening:opening:opening_cases"

if [ "$MODE" = run ]; then
  KEY=${4:?review key}; JOBS=${5:-2}
  if [ "${FAMILIES_KEEP_PLAYS:-0}" = 1 ] && [ -s "$PLAYS" ] && [ -s "$LOGS/moments.txt" ]; then
    echo "== moments: kept ($PLAYS was read before; FAMILIES_KEEP_PLAYS=1)"
    grep -P '^moments\t' "$STEPS" > "$STEPS.new" 2>/dev/null; mv "$STEPS.new" "$STEPS"
  else
    : > "$STEPS"
    step moments python3 "$E/moments.py" all "$PLAYS" --jobs "$JOBS" ${FAMILIES_DEV:+--dev} || { echo "STOPPED (R-460): moments.py all did not finish; see $LOGS/moments.txt"; exit 1; }
  fi
  grep -Eq '^[0-9]+ matches, [0-9]+ moments, 0 errors' "$LOGS/moments.txt" || FAILED+=("a match stopped with an error (moments.txt)")
  step key python3 "$G/review.py" score "$PLAYS" --key "$KEY" || FAILED+=("the review key: a Classic row fails (key.txt)")
  step truths python3 "$G/truths.py" "$PLAYS" --json "$W/truths.json" || FAILED+=("a known truth fails (truths.txt)")
  if [ "${FAMILIES_NEW_DIGEST:-0}" = 1 ]; then      # after a change to the readings: the plays are meant to differ, so the digest is compared, said, and made again
    step digest python3 "$G/digest.py" check "$PLAYS" "$REPO/data/model/plays_digest.json" || true
    step digest-make python3 "$G/digest.py" make "$PLAYS" "$OUT/plays_digest.json" || FAILED+=("the digest could not be made again (digest-make.txt)")
  else
    step digest python3 "$G/digest.py" check "$PLAYS" "$REPO/data/model/plays_digest.json" || FAILED+=("the plays differ from the digest of the last full run (digest.txt)")
  fi
  EXEC_PID=""
  if [ "${FAMILIES_PARALLEL:-0}" = 1 ]; then
    ( step execution python3 "$E/cases.py" execution "$PLAYS" --json "$OUT/execution_cases.json" ) & EXEC_PID=$!
  fi
  for r in $REPORTS; do
    IFS=: read -r name cmd file <<< "$r"
    step "$name" python3 "$E/cases.py" "$cmd" "$PLAYS" --json "$OUT/$file.json" || FAILED+=("the report $name stopped ($name.txt)")
  done
  if [ -n "$EXEC_PID" ]; then wait "$EXEC_PID" || FAILED+=("the report execution stopped (execution.txt)")
  else step execution python3 "$E/cases.py" execution "$PLAYS" --json "$OUT/execution_cases.json" || FAILED+=("the report execution stopped (execution.txt)"); fi
  printf '%s\n' "${FAILED[@]:-}" > "$W/failed.txt"
  python3 - "$W" "$OUT" "$REPO" <<'PY'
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
out = {"about": "The families job (tools/golden/families.sh run): every counted match, and the games kept as tests only (`tests_only` of `matches`), read by the engine, its gates, and the cases.py reports whose files sit beside this one. "
                "Read by the learning report's section \"The families: each held-out test\" and by the model page.",
       # the commit the run was started from: GitHub's own word for it in the workflow (a job there commits the batch locally before this step, so
       # `git describe` named a commit nobody else has, with "-dirty": e9f875c-dirty on the one rebuild); in a chat, the checkout's, "-dirty" if it differs
       "commit": (os.environ.get("GITHUB_SHA") or "")[:7] or git("describe", "--always", "--dirty"), "branch": os.environ.get("GITHUB_REF_NAME") or git("rev-parse", "--abbrev-ref", "HEAD"),
       "matches": int(m.group(1)) if m else None, "moments": int(m.group(2)) if m else None, "errors": int(m.group(3)) if m else None,
       "tests_only": int(x.group(1)) if (x := re.search(r"^of them (\d+) kept as tests only", log("moments"), re.M)) else 0,      # R-866: read and scored, counted in nothing
       "plays": int(x.group(1).replace(",", "")) if (x := re.search(r"\(([\d,]+) plays\)", log("digest"))) else None,
       "key": {"line": key_line, "classic_pass": k("classic, pass"), "classic_fail": k("FAIL")},
       "truths": {"hold": tv("HOLDS"), "fail": tv("FAILS"), "not_clear": tv("NOT CLEAR"), "too_few": tv("TOO FEW"), "failing": [t["id"] for t in truths if t["approved"] and t["verdict"] == "FAILS"]},
       "digest": {"lines": dig[-2:], "agrees": any(s[0] == "digest" and s[1] == "0" for s in steps), "made_again": any(s[0] == "digest-make" and s[1] == "0" for s in steps)},
       "gates_failed": failed, "steps": {s[0]: {"ended": int(s[1]), "seconds": int(s[2]), "gb": float(s[3])} for s in steps}}
json.dump(out, open(os.path.join(OUT, "families_run.json"), "w"), ensure_ascii=False, indent=1)
print(f"written: {os.path.join(OUT, 'families_run.json')}")
PY
elif [ "$MODE" = model ]; then
  SERIES=${4:?series file}
  [ -s "$PLAYS" ] || { echo "STOPPED (R-460): no plays file at $PLAYS (run the families job first)"; exit 1; }
  [ -s "$SERIES" ] || { echo "STOPPED (R-460): no win model series at $SERIES (cases.py winmodel-series, the prepare job)"; exit 1; }
  mkdir -p "$OUT/prices_model"
  for r in $MODEL_REPORTS; do
    IFS=: read -r name cmd file <<< "$r"
    step "model-$name" python3 "$E/cases.py" "$cmd" "$PLAYS" --json "$OUT/prices_model/$file.json" --prices model --series "$SERIES" || FAILED+=("the report $name on the win model's prices stopped (model-$name.txt)")
  done
else
  echo "run or model"; exit 2
fi

if [ ${#FAILED[@]} -gt 0 ]; then
  echo; echo "FAILED (R-460):"; printf '  - %s\n' "${FAILED[@]}"
  exit 1
fi
echo; echo "The families job: every gate holds and every report ran."
