#!/usr/bin/env bash
# The rest of a full run, made by a trial on GitHub so that no chat has to run the engine over every match again (the close, 2026-11-29; Opus's proposal).
#
#   tools/golden/trial_output.sh <work dir of families.sh run> <out dir>
#
# After `families.sh run` (the plays file, the gates, the reports), this adds what a full run in a chat used to add:
#   <out dir>/winchance.json.gz           `cases.py winchance`: the win chance over each match and at each death (for the match report's exporter)
#   <out dir>/site/flag_cards.json        `cases.py cards f1 --site`: main's Flag advice cards written again; his marks stay on them (read from main's
#                                         flag_card_marks.json, which is his and is never written here)
#   <out dir>/site/execution_rows.json    `review.py execution`: main's Execution rows written again, for the games main's file holds now
#   <out dir>/trial_output.txt            what was made, what failed, and how many of his marked cards now ask to be marked again
# The workflow then keeps <out dir> and the trial's report files on the branch `trial-output` (one commit, written over each time): a chat reads them
# with git, copies the report files and the digest to the engine branch and the two site files to main, and runs nothing.
# Needs origin/main fetched in the checkout (the workflow does). A step that fails is said and the others still run; ends with an error if any failed.
set -u
W=${1:?work dir}; O=${2:?out dir}
REPO=$(cd "$(dirname "$0")/../.." && pwd)
E="$REPO/tools/replay_analysis"; G="$REPO/tools/golden"
PLAYS="$W/plays.json"
export PYTHONDONTWRITEBYTECODE=1
mkdir -p "$O/site" "$O/logs"
FAILED=()
# laps (speed change 7): each piece's seconds, and where inside it they went (tools/golden/laps/sitecustomize.py), said in the job's log after it
T0=$(date +%s); LAPDIR=$(mktemp -d)      # not in <out dir>: nothing more is kept on the branch trial-output
lap() { echo "[lap] $(( $(date +%s) - T0 )) s: $1"; [ -s "$LAPDIR/$2.txt" ] && sed 's/^/   | /' "$LAPDIR/$2.txt" | cut -c1-300; return 0; }
LAPS() { local name=$1; shift; GVG_LAPS="$LAPDIR/$name.txt" PYTHONPATH="$G/laps${PYTHONPATH:+:$PYTHONPATH}" "$@"; }
[ -s "$PLAYS" ] || { echo "STOPPED (R-460): no plays file at $PLAYS (run families.sh run first)"; exit 1; }
# the store beside the plays file (tools/golden/plays_store.py): with GVG_STORE=require (the workflow) a missing one stops here, never a whole load
if [ "${GVG_STORE:-}" = require ] && [ ! -s "$PLAYS.store" ]; then echo "STOPPED (R-460): GVG_STORE=require and no store at $PLAYS.store"; exit 1; fi

echo "== winchance (beside the cards and the rows: each holds the plays file, three fit a machine of 16 GB; TRIAL_OUTPUT_SERIAL=1, a chat, runs it first and alone)"
( LAPS winchance python3 "$E/cases.py" winchance "$PLAYS" --json "$O/winchance.json" > "$O/logs/winchance.txt" 2>&1 && gzip -9 -f "$O/winchance.json" ) & WIN_PID=$!
if [ "${TRIAL_OUTPUT_SERIAL:-0}" = 1 ]; then wait "$WIN_PID" || FAILED+=("winchance (logs/winchance.txt)"); WIN_PID=""; lap "winchance ended" winchance; fi

echo "== main's files for the site, as they stand now"
for f in flag_cards.json flag_card_marks.json execution_rows.json; do
  git -C "$REPO" show "origin/main:data/model/$f" > "$O/site/$f" || FAILED+=("main's $f could not be read (origin/main not fetched?)")
done

echo "== the Flag advice cards"
LAPS cards python3 "$E/cases.py" cards "$PLAYS" f1 --site "$O/site/flag_cards.json" > "$O/logs/cards.txt" 2>&1 || FAILED+=("the cards (logs/cards.txt)")
tail -n 1 "$O/logs/cards.txt" | cut -c1-300
lap "the cards ended" cards

echo "== the Execution rows"
PICKS=$(python3 -c 'import json, sys; print(" ".join(g["rid"][:8] for g in json.load(open(sys.argv[1]))["games"]))' "$O/site/execution_rows.json") || PICKS=""
if [ -n "$PICKS" ]; then
  LAPS execution_rows python3 "$G/review.py" execution "$PLAYS" "$O/site/execution_rows.json" $PICKS > "$O/logs/execution_rows.txt" 2>&1 || FAILED+=("the execution rows (logs/execution_rows.txt)")
  tail -n 1 "$O/logs/execution_rows.txt" | cut -c1-300
  lap "the execution rows ended" execution_rows
else FAILED+=("the execution rows: main's file names no game"); fi

if [ -n "$WIN_PID" ]; then wait "$WIN_PID" || FAILED+=("winchance (logs/winchance.txt)"); lap "winchance ended" winchance; fi
tail -n 3 "$O/logs/winchance.txt" | cut -c1-300

# what a chat is to tell him with the cards: how many of the cards he marked now say something else (R: never written over his marks without saying so)
python3 - "$O" > "$O/trial_output.txt" <<'PY'
import json, os, sys
O = sys.argv[1]
try:
    cards = json.load(open(os.path.join(O, "site", "flag_cards.json"))); marks = json.load(open(os.path.join(O, "site", "flag_card_marks.json"))).get("games", {})
    n = ch = mk = gone = 0
    for g in cards["games"]:
        m = (marks.get(g["rid"]) or {}).get("marks", {})
        for c in g["cards"]:
            n += 1; mk += c["id"] in m; ch += bool(c.get("changed"))
        gone += len(g.get("gone") or [])
    print(f"Flag advice cards: {n} written at engine {cards.get('engine')}; {mk} carry his marks; {ch} of those now ask to be marked again (`changed`); {gone} he marked are no longer written (`gone`).")
except Exception as e: print(f"Flag advice cards: not read ({type(e).__name__}: {e}).")
try:
    rows = json.load(open(os.path.join(O, "site", "execution_rows.json")))
    print(f"Execution rows: {sum(g['deaths'] for g in rows['games'])} deaths in {len(rows['games'])} games, written at engine {rows.get('engine')}.")
except Exception as e: print(f"Execution rows: not read ({type(e).__name__}: {e}).")
print("Win chance: " + ("winchance.json.gz" if os.path.exists(os.path.join(O, "winchance.json.gz")) else "NOT made"))
PY
rm -f "$O/site/flag_card_marks.json"          # his file: read for the cards, never carried further from here
if [ ${#FAILED[@]} -gt 0 ]; then printf 'FAILED: %s\n' "${FAILED[@]}" >> "$O/trial_output.txt"; fi
cat "$O/trial_output.txt"
[ ${#FAILED[@]} -eq 0 ]
