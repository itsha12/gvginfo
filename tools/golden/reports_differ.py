#!/usr/bin/env python3
"""How far the report files of a run differ from the ones the branch holds (the close, R-857: the trial on GitHub).

    python3 tools/golden/reports_differ.py [<git revision, default HEAD>] [<file> ...]

For every JSON file under data/model that differs from the revision (or the files named): how many of its values
differ, split into what can matter and what cannot: a word, a verdict or a whole number that differs is a different
reading; a fraction that differs only beyond the digits any report prints (1e-6 of its size) is the arithmetic of
another machine (the same plays summed on other processors). Written so that a trial says this itself in its log and
its summary: the run's files are kept as an artifact, which a chat cannot always fetch.
Ends with an error only if it cannot read a file; what differs is for a reader to judge, the gates are elsewhere.
"""
import json, math, subprocess, sys, os

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NEAR = 1e-6                      # relative: beyond the sixth significant digit, far below any figure a report prints (one decimal of a win point)
SKIP = {"data/model/families_run.json"}      # the run's own record (commit, seconds taken): it differs by what it is
DIGEST = "data/model/plays_digest.json"       # the digest of the plays: when it differs the plays moved (or it was made again); said apart, the gate is families.sh's


def leaves(x, path=""):
    if isinstance(x, dict):
        for k, v in x.items(): yield from leaves(v, f"{path}/{k}")
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from leaves(v, f"{path}/{i}")
    else: yield path, x


def compare(old, new):
    a, b = dict(leaves(old)), dict(leaves(new))
    out = {"values": len(b), "only_old": len(a.keys() - b.keys()), "only_new": len(b.keys() - a.keys()), "words": [], "counts": [], "far": [], "near": 0, "largest": 0.0}
    for k in a.keys() & b.keys():
        u, v = a[k], b[k]
        if u == v or (isinstance(u, float) and isinstance(v, float) and math.isnan(u) and math.isnan(v)): continue
        num = lambda z: isinstance(z, (int, float)) and not isinstance(z, bool)
        if not (num(u) and num(v)): out["words"].append((k, u, v)); continue
        if isinstance(u, int) and isinstance(v, int): out["counts"].append((k, u, v)); continue
        rel = abs(u - v) / max(abs(u), abs(v), 1e-9)
        out["largest"] = max(out["largest"], rel)
        if rel <= NEAR or abs(u - v) <= 1e-9: out["near"] += 1
        else: out["far"].append((k, u, v))
    return out


def main(argv):
    rev = argv[0] if argv and not argv[0].endswith(".json") else "HEAD"
    files = [f for f in argv if f.endswith(".json")]
    git = lambda *a: subprocess.run(["git", "-C", REPO, *a], capture_output=True, text=True)
    if not files:
        files = [f for f in git("diff", "--name-only", rev, "--", "data/model").stdout.split("\n") if f.endswith(".json")]
        files += [f for f in git("ls-files", "--others", "--exclude-standard", "--", "data/model").stdout.split("\n") if f.endswith(".json")]
    files = sorted(set(f for f in files if f not in SKIP))
    if DIGEST in files:
        files.remove(DIGEST)
        print("The digest of the plays differs from " + rev + ": the plays themselves moved (a change to the readings), so the report files below differ in substance too.")
    if not files: print(f"The report files: none differs from {rev} (byte for byte)."); return 0
    print(f"The report files against {rev}: {len(files)} differ.")
    matter = 0
    for f in files:
        was = git("show", f"{rev}:{f}")
        if was.returncode: print(f"  {f}: new (not in {rev})"); matter += 1; continue
        r = compare(json.loads(was.stdout), json.load(open(os.path.join(REPO, f))))
        diff = len(r["words"]) + len(r["counts"]) + len(r["far"]) + r["only_old"] + r["only_new"]
        matter += bool(diff)
        print(f"  {f}: {r['values']:,} values; {r['near']:,} fractions differ beyond the sixth digit only (largest {r['largest']:.1e} of the value)"
              + (f"; DIFFERENT: {len(r['words'])} words, {len(r['counts'])} whole numbers, {len(r['far'])} fractions, {r['only_old'] + r['only_new']} values in one file only" if diff else "; nothing else"))
        for k, u, v in (r["words"] + r["counts"] + sorted(r["far"], key=lambda x: -abs(x[1] - x[2]) / max(abs(x[1]), abs(x[2]), 1e-9)))[:8]:
            print(f"      {k}: {u!r} in {rev}, {v!r} in this run"[:300])
    print("In sum: " + (f"{matter} file(s) hold a different reading (a word, a count or a figure a report could print): to look into before the merge." if matter
                        else "every difference is in the far digits of a fraction (the same plays summed on another machine); no word, count or printed figure differs."))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
