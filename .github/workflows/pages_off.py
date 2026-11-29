"""The knowledge pages taken off the site, kept off it (Denning's approval, 2026-11-28; main 5c27091).

The old kinds' engine files write these pages again on every run (behaviour.py with a line in knowledge/index.json,
causal_map.py, discover.py, learnednodes.py, learning.py, model.py, values.py). Until those files are retired, the
workflows run this just before they commit, so that no run brings a page back and no engine file has to change.
`knowledge/model.md` (modelpage.py) and its index line stay. The data files behind the pages are not touched.

Usage:  python3 .github/workflows/pages_off.py [--keep <dir>]     --keep copies each page there first (for a summary)
"""
import json, os, shutil, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KNOWLEDGE = os.path.join(REPO, "knowledge")
OFF = ["behaviour", "causal-map", "discovery", "learned-model", "learning-report", "values", "wp-model"]


def main(argv):
    keep = argv[argv.index("--keep") + 1] if "--keep" in argv else None
    if keep: os.makedirs(keep, exist_ok=True)
    gone = []
    for page in OFF:
        p = os.path.join(KNOWLEDGE, page + ".md")
        if os.path.exists(p):
            if keep: shutil.copy(p, keep)
            os.remove(p)
            gone.append(page + ".md")
    idx_p = os.path.join(KNOWLEDGE, "index.json")
    idx = json.load(open(idx_p))                       # a broken index stops the run here: never commit one
    left = [x for x in idx if x.get("id") not in OFF and x.get("file") not in {o + ".md" for o in OFF}]
    lines = len(idx) - len(left)
    if lines:                                          # the same form the engine writes (behaviour.py, modelpage.py)
        json.dump(left, open(idx_p, "w"), indent=1, ensure_ascii=False)
    print(f"Pages kept off the site: {len(gone)} removed ({', '.join(gone) or 'none'}); {lines} index line(s) removed.")


if __name__ == "__main__":
    main(sys.argv[1:])
