"""The store's two tests (tools/golden/plays_store.py), on one machine: a plays file read through its store against the same file read as before.

  python3 tools/golden/store_test.py <plays file> <work dir> [--only name,name] [--series <win model series>] [--jobs J]

1. The store put back together: `plays_store.py write`, then `plays_store.py check` (every match record and moment record equal to a plain
   json.load of the file, in the same order).
2. Every report of tools/golden/families.sh (its REPORTS list, read from that file so the two never part) run twice on the plays file:
     before   GVG_STORE=off: as the reports ran until now (lean_report.py's lean load; the pressure report through cases.py, a whole load)
     store    GVG_STORE=require GVG_STORE_BUDGET=0 GVG_STORE_CHECK=1: through the store, keeping nothing (every part read again each time it is
              asked for) and stopping (exit 3) on any part or field a report changed in place
   and the two files compared byte for byte. coverage.py too when a series is given (--series). Each run's seconds and peak memory are said.
Writes <work dir>/store_test.json and ends with an error if anything differs or stopped (R-460). A file may hold a non-ASCII character only where
both sides read it alike: run with PYTHONUTF8=1 on Windows (moments.py writes ASCII).
"""
import json, os, re, subprocess, sys, threading, time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
ENGINE = os.path.join(REPO, "tools", "replay_analysis")
PY = sys.executable


def reports():
    """(name, cases.py command, file) of every report, from families.sh's REPORTS."""
    text = open(os.path.join(HERE, "families.sh"), encoding="utf-8").read()
    body = re.search(r'^REPORTS="(.*?)"', text, re.S | re.M).group(1)
    return [tuple(x.split(":")) for x in body.split()]


def run(cmd, env, log):
    """Run cmd; returns (exit code, seconds, peak GB of the process tree's largest process)."""
    t0 = time.time(); peak = [0.0]
    with open(log, "w", encoding="utf-8") as fh:
        p = subprocess.Popen(cmd, stdout=fh, stderr=subprocess.STDOUT, env=env, cwd=REPO)
        try:
            import psutil
            def watch():
                try:
                    pr = psutil.Process(p.pid)
                    while p.poll() is None:
                        for q in [pr] + pr.children(recursive=True):
                            try:
                                mi = q.memory_info()
                                peak[0] = max(peak[0], getattr(mi, "peak_wset", 0) or mi.rss)
                            except psutil.Error: pass
                        time.sleep(0.25)
                except psutil.Error: pass
            th = threading.Thread(target=watch, daemon=True); th.start()
        except ImportError: th = None
        rc = p.wait()
        if th: th.join(1)
    return rc, round(time.time() - t0, 1), round(peak[0] / 2**30, 2)


def main(plays, work, only=None, series=None, jobs=2):
    plays = os.path.abspath(plays); os.makedirs(work, exist_ok=True)
    base = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    out = {"plays": plays, "steps": [], "differ": [], "stopped": []}
    for step in (["write", plays], ["check", plays]):
        rc, s, gb = run([PY, os.path.join(HERE, "plays_store.py"), *step], base, os.path.join(work, f"store-{step[0]}.txt"))
        out["steps"].append({"name": "store-" + step[0], "ended": rc, "seconds": s, "gb": gb})
        print(f"store {step[0]}: ended {rc}, {s} s, {gb} GB", flush=True)
        if rc: out["stopped"].append("store-" + step[0])
    if out["stopped"]: return finish(work, out)
    sides = {"before": dict(base, GVG_STORE="off"),
             "store": dict(base, GVG_STORE="require", GVG_STORE_BUDGET="0", GVG_STORE_CHECK="1")}
    todo = [r for r in reports() if not only or r[0] in only]
    for name, cmd, file in todo:
        for side, env in sides.items():
            d = os.path.join(work, side); os.makedirs(d, exist_ok=True)
            if name == "pressure": c = [PY, os.path.join(ENGINE, "cases.py"), cmd, plays, "--json", os.path.join(d, file + ".json"), "--jobs", str(jobs)]
            else: c = [PY, os.path.join(HERE, "lean_report.py"), cmd, plays, "--json", os.path.join(d, file + ".json")]
            rc, s, gb = run(c, env, os.path.join(d, name + ".txt"))
            out["steps"].append({"name": name, "side": side, "ended": rc, "seconds": s, "gb": gb})
            print(f"{name} ({side}): ended {rc}, {s} s, {gb} GB", flush=True)
            if rc: out["stopped"].append(f"{name} ({side}), exit {rc}: {os.path.join(d, name + '.txt')}")
        compare(work, name, file + ".json", out)
    if series and (not only or "coverage" in only):
        for side, env in sides.items():
            d = os.path.join(work, side); os.makedirs(d, exist_ok=True)
            rc, s, gb = run([PY, os.path.join(HERE, "coverage.py"), plays, series, "--json", os.path.join(d, "coverage.json")], env, os.path.join(d, "coverage.txt"))
            out["steps"].append({"name": "coverage", "side": side, "ended": rc, "seconds": s, "gb": gb})
            print(f"coverage ({side}): ended {rc}, {s} s, {gb} GB", flush=True)
            if rc and "the ledger by cause was not run" not in open(os.path.join(d, "coverage.txt"), encoding="utf-8", errors="replace").read():
                out["stopped"].append(f"coverage ({side}), exit {rc}")      # a series with no parts ends coverage.py with an error by design (its count and first ledger are written and compared)
        compare(work, "coverage", "coverage.json", out)
    return finish(work, out)


def compare(work, name, file, out):
    a, b = os.path.join(work, "before", file), os.path.join(work, "store", file)
    if not (os.path.exists(a) and os.path.exists(b)): out["differ"].append(f"{name}: a file is missing"); return
    if open(a, "rb").read() != open(b, "rb").read(): out["differ"].append(f"{name}: {file} differs"); print(f"  {file}: DIFFERS", flush=True)
    else: print(f"  {file}: byte-identical", flush=True)


def finish(work, out):
    json.dump(out, open(os.path.join(work, "store_test.json"), "w"), indent=1)
    bad = out["stopped"] + out["differ"]
    if bad:
        print("FAILED (R-460):\n  - " + "\n  - ".join(bad)); return 1
    print(f"The store's tests hold: the store equals a plain load, and every report's file is byte-identical with the budget at nought and nothing changed in place ({len(out['steps'])} runs).")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    opt = lambda f: a[a.index(f) + 1] if f in a else None
    pos = [x for i, x in enumerate(a) if not x.startswith("--") and (i == 0 or not a[i - 1].startswith("--"))]
    if len(pos) != 2: raise SystemExit(__doc__)
    sys.exit(main(pos[0], pos[1], only=set(opt("--only").split(",")) if opt("--only") else None, series=opt("--series"), jobs=int(opt("--jobs") or 2)))
