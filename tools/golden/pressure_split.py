"""The pressure report on several machines by match (speed change 4, docs/fable/price-call-1.md Part 2), with cases.py itself unchanged.

`cases.py pressure` reads the plays file, makes one task a match (its spikes and deaths), hands the tasks to a pool of workers (`_pressure_one`: the
danger read from the replay, counted on every line of the grid) and sums what comes back; its counts are sums over matches, the same on any number of
workers (its own note). Here the same function runs twice, each time with its pool replaced:

  python3 tools/golden/pressure_split.py part <plays file> <k> <n> <out file> [--jobs J]
      this machine's share of the matches (every n-th task from the k-th, the tasks in cases.py's own order), each read by a real pool exactly as
      cases.py would, and every match's result saved to <out file> by its id. Nothing else of cases.py's output is kept.
  python3 tools/golden/pressure_split.py join <plays file> <out json> <part file>...
      cases.py's pressure report once more, its pool handing back the saved results instead of reading the replays again: the summing, the table, the
      rule and the file are cases.py's own. Stops (R-460) unless the parts hold every match of the plays file once, and no other.

The test of the change: the joined file equals the one the report writes on one machine (`pressure_cases.json` of the run before).
"""
import os, pickle, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "replay_analysis"))
import cases  # noqa: E402  (the engine's own report; nothing of it is changed here)
import common  # noqa: E402  (common.pool: the one place the engine makes its pools, the one replaced here)
import json  # noqa: E402
import lean  # noqa: E402  (tools/golden/lean.py: the plays file as the gates read it)


class _LeanJson:
    """cases.py's `json` while its pressure report runs here: the plays file is loaded with only the record parts the gates keep (lean.KEEP holds
    `attempts` and `deaths`, all the report reads of it), so it fits a 15 GB machine: whole, round 5's file took 17 GB at its peak and the join's machine
    stopped answering (run 47953810332). Every other use of json is json's own."""
    def __getattr__(self, k): return getattr(json, k)
    def load(self, f, **kw): return json.load(f, object_hook=lean._keep, **kw)


cases.json = _LeanJson()

_REAL_POOL = common.pool          # cases.pressure_report opens its pool with common.pool (the 3.14 switch: fork on Linux, said once)
_USED = []                        # each replacement pool notes it was opened, so a report that bypasses it stops (R-460) instead of reading all


def _one(task):
    return task[0], cases._pressure_one(task)


class _PartPool:
    """The pool cases.pressure_report opens: it reads this machine's share with a real pool and keeps each result by match."""
    def __init__(self, k, n, jobs, keep):
        self.k, self.n, self.jobs, self.keep = k, n, jobs, keep

    def __enter__(self): _USED.append("part"); return self
    def __exit__(self, *a): return False

    def imap_unordered(self, fn, tasks, chunksize=1):
        if fn is not cases._pressure_one: raise SystemExit("pressure_split: cases.pressure_report no longer hands _pressure_one to its pool (R-460)")
        mine = list(tasks)[self.k::self.n]
        with _REAL_POOL(self.jobs) as pool:
            for rid, res in pool.imap_unordered(_one, mine, chunksize=chunksize):
                self.keep[rid] = res
        return iter(())                     # cases.py then sums nothing and writes no file (out_json None): the join does that


class _JoinPool:
    """The pool cases.pressure_report opens at the join: the saved results, in the order of its tasks."""
    def __init__(self, saved): self.saved = saved
    def __enter__(self): _USED.append("join"); return self
    def __exit__(self, *a): return False

    def imap_unordered(self, fn, tasks, chunksize=1):
        if fn is not cases._pressure_one: raise SystemExit("pressure_split: cases.pressure_report no longer hands _pressure_one to its pool (R-460)")
        rids = [t[0] for t in tasks]
        missing = [r for r in rids if r not in self.saved]; extra = set(self.saved) - set(rids)
        if missing or extra or len(set(rids)) != len(rids):
            raise SystemExit(f"STOPPED (R-460): the parts do not hold every match of the plays file once: {len(missing)} missing, {len(extra)} not in it")
        return (self.saved[r] for r in rids)


def part(plays, k, n, out, jobs):
    keep = {}
    common.pool = lambda *a, **kw: _PartPool(k, n, jobs, keep)
    so = sys.stdout; sys.stdout = open(os.devnull, "w")      # cases.py's table of nothing is not printed
    try: cases.pressure_report(plays, None, jobs)
    finally: sys.stdout = so; common.pool = _REAL_POOL
    if "part" not in _USED: raise SystemExit("STOPPED (R-460): cases.pressure_report did not open its pool with common.pool, so this part read every match")
    pickle.dump(keep, open(out, "wb"))
    print(f"pressure, part {k} of {n}: {len(keep)} matches read, their results in {out}")


def join(plays, out_json, parts):
    saved = {}
    for p in parts:
        d = pickle.load(open(p, "rb"))
        both = set(d) & set(saved)
        if both: raise SystemExit(f"STOPPED (R-460): {len(both)} matches are in two parts ({p})")
        saved.update(d)
    print(f"pressure, joined: {len(parts)} parts, {len(saved)} matches")
    common.pool = lambda *a, **kw: _JoinPool(saved)
    try: cases.pressure_report(plays, out_json, 1)
    finally: common.pool = _REAL_POOL
    if "join" not in _USED: raise SystemExit("STOPPED (R-460): cases.pressure_report did not open its pool with common.pool, so the join read every match again")


if __name__ == "__main__":
    a = sys.argv[1:]
    jobs = 2
    if "--jobs" in a: i = a.index("--jobs"); jobs = int(a[i + 1]); del a[i:i + 2]
    if a[:1] == ["part"] and len(a) == 5: part(a[1], int(a[2]), int(a[3]), a[4], jobs)
    elif a[:1] == ["join"] and len(a) >= 4: join(a[1], a[2], a[3:])
    else: sys.exit(__doc__)
