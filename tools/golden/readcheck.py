"""The read of the fetched matches for errors (R-934): run before any Train batch is started, so that a batch is never the first thing to read a new match.

Round 1's Train batch (46565425221) was the first thing to read the 491 matches fetched for it, and six of them stopped the engine: nothing was
committed and an 80-minute run was lost. `Match()` alone found one of the six; the others stopped later in the read. This reads every stored replay
that the next batch would take in (stored, played from the counting line on, not yet in data/model/counted.json), each through every
step of a batch that reads one match by itself, and names every match that stops, with the step and the error. Nothing is taken in, nothing is
written to the repository, no play is counted: a match read here is still read by no run (R-901).

The steps, in a batch's own order, each tried even when an earlier one stopped (so one run finds every fault of a match):
  read        moments.match_records: the replay, the game state, the moments, the plays and their jobs, the execution records, energy, casting
              (the `read` jobs of the workflow: `moments.py all`)
  analysis    analyze.analyze (the `shard` jobs: cache.py shard)
  rows        the deaths model's rows (the same jobs)
  table       the win model's table (the `tables` jobs: cache.py shard_tables), built here without the fight-state predictions
  eventlayer  the event-layer records (the same jobs)
  pressure    the forensics a pressure report reads from the replay (the `reports` job: cases.py pressure), with no spike handed to it
A game in which a team fields a henchman (R-477) is taken in by a batch like any other (batch.py add) and left out of the fits and of every
replay pool; a batch still builds its rows and its table (cache.py warm, the `tables` jobs), so those two steps are read for it and no other.
(The fourth batch of round 1, 46665843331, stopped on the analysis of one: the event-layer values were measured on the batches' list, henchman
games among them, and this read had left those games out as the replay pools do.)
What it does not read, because it is not one match's own: the fight-state predictions and the win-model tables (`tables`), `prepare`, `part`,
`finish` and the reports on the whole plays file. Their memory and their time grow with the number of matches and are seen only in a batch.

  python3 tools/golden/readcheck.py list
      The matches it would read, one id a line.
  python3 tools/golden/readcheck.py read <out dir> [--shard k n] [--ids id,id,...] [--jobs j]
      Reads them (every n-th from the k-th with --shard; --ids: these matches instead, whole ids or their first characters, counted or not).
      Leaves <out dir>/readcheck.<k>.json: the ids read, those with no hall, and for each match that stopped the step, the error and where.
      Never ends with an error because a match stopped: `result` does.
  python3 tools/golden/readcheck.py result <dir with the readcheck.*.json files> [--expect n]
      Every match that stopped, by fault, each with its teams and its gvg.report address. Ends with an error if any match stopped (R-460), or if
      the files hold fewer matches than --expect.

Lives outside tools/replay_analysis/: a file there is part of the measurement cache's key.
"""
import collections, glob, json, os, sys, traceback

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
E = os.path.join(REPO, "tools", "replay_analysis")
sys.path.insert(0, E)
STEPS = ("read", "analysis", "rows", "table", "eventlayer", "pressure")
HENCH_STEPS = ("rows", "table")          # what a batch builds for a game with a henchman


def fetched_ids():
    """The stored replays the next batch would take in (batch.py add): not yet taken in, from the counting line on, the games with a henchman among
    them (read through HENCH_STEPS only)."""
    import common
    idx = common.replay_index(all_dates=True)
    taken = common.taken_in()
    return sorted(k for k, v in idx.items() if k not in taken and str(v.get("date", ""))[:10] >= common.TRAIN_FROM)


def named_ids(words):
    import common
    idx = common.replay_index(all_dates=True)
    out = []
    for w in words:
        hit = [k for k in idx if k.startswith(w)]
        if len(hit) != 1: raise SystemExit(f"readcheck: {w!r} names {len(hit)} stored replays, not one")
        out.append(hit[0])
    return sorted(out)


def _where(e):
    """The innermost frame of the engine an error was raised in: file, line, function."""
    tb = [f for f in traceback.extract_tb(e.__traceback__) if f.filename.startswith(REPO)]
    f = tb[-1] if tb else None
    return f"{os.path.basename(f.filename)}:{f.lineno} {f.name}" if f else ""


def _step_read(rid):
    import moments
    try: recs = moments.match_records(rid)
    finally: moments.EXTRA.pop(rid, None)
    return recs is not None                      # None: the hall is not one the engine reads; the run leaves such a match out, with a word


def _step_analysis(rid):
    import analyze
    analyze.analyze(rid)


def _step_rows(rid):
    import nodes
    for node in nodes.FITTED + ["deaths_all"]: nodes._build_rows(node, rid)


def _step_table(rid):
    import model
    model.match_table(rid, keep=False)


def _step_eventlayer(rid):
    import eventlayer
    eventlayer.build(rid)


def _step_pressure(rid):
    import cases
    cases._pressure_one((rid, [], []))


def one(rid):
    """One match through every step. Returns (id, has a hall, {step: [error, where]}). BaseException: a step that stops by design (`SystemExit`,
    R-460) is a stop of this match like any other."""
    import common
    bad, hall = {}, True
    for name in (HENCH_STEPS if rid in common.henchman_games() else STEPS):
        if not hall and name != "analysis": continue          # a hall the engine does not read: only the analysis is built for it
        try:
            r = globals()["_step_" + name](rid)
            if name == "read" and r is False: hall = False
        except KeyboardInterrupt: raise
        except BaseException as e:
            bad[name] = [f"{type(e).__name__}: {e}"[:300], _where(e)]
    return rid, hall, bad


def read(out, ids, shard=None, jobs=2):
    import concurrent.futures as cf, multiprocessing
    from concurrent.futures.process import BrokenProcessPool
    if shard is not None: ids = [r for i, r in enumerate(ids) if i % shard[1] == shard[0]]
    os.makedirs(out, exist_ok=True)
    f = os.path.join(out, f"readcheck.{shard[0] if shard else 0}.json")
    res = {"read": [], "no_hall": [], "stopped": {}, "todo": len(ids)}
    def save():
        with open(f, "w") as fh: json.dump(res, fh, indent=1)
    save()
    left = list(ids)
    while left:                                   # a worker killed (memory) is the fault of the match it was reading: named, and the rest go on one at a time
        try:
            with cf.ProcessPoolExecutor(max_workers=jobs, mp_context=multiprocessing.get_context("spawn"), max_tasks_per_child=4) as pool:
                for rid, hall, bad in pool.map(one, list(left)):
                    left.remove(rid); res["read"].append(rid)
                    if not hall: res["no_hall"].append(rid)
                    if bad: res["stopped"][rid] = bad; print(rid, bad, flush=True)
                    if len(res["read"]) % 10 == 0: save()
        except BrokenProcessPool:
            if jobs == 1:
                rid = left.pop(0); res["read"].append(rid)
                res["stopped"][rid] = {"read": ["a worker died while reading this match, most likely killed for memory", ""]}; print(rid, res["stopped"][rid], flush=True)
            jobs = 1
        save()
    save()
    print(f"readcheck{'' if shard is None else f' shard {shard[0]} of {shard[1]}'}: {len(res['read'])} matches read, {len(res['no_hall'])} with no hall, {len(res['stopped'])} stopped")


def result(d, expect=None):
    import common
    idx = common.replay_index(all_dates=True)
    files = sorted(glob.glob(os.path.join(d, "**", "readcheck.*.json"), recursive=True))
    got, none, bad, todo = [], [], {}, 0
    for f in files:
        r = json.load(open(f)); got += r["read"]; none += r["no_hall"]; bad.update(r["stopped"]); todo += r["todo"]
    def name(rid):
        v = idx.get(rid, {})
        t = v.get("teams") or [v.get("t1"), v.get("t2")]
        who = " v ".join(str(x.get("tag") if isinstance(x, dict) else x) for x in t if x) or "?"
        return f"{who} {rid[:8]} ({str(v.get('date', ''))[:10]}) https://gvg.report/report/{rid}"
    print(f"The read of the fetched matches: {len(got)} matches read on {len(files)} machines, {len(none)} with a hall the engine does not read, {len(bad)} stopped.")
    faults = collections.defaultdict(list)
    for rid, steps in sorted(bad.items()):
        for step, (err, where) in steps.items(): faults[(step, where, err.split(":")[0])].append((rid, err))
    for (step, where, kind), rows in sorted(faults.items(), key=lambda kv: -len(kv[1])):
        print(f"\n{len(rows)} stopped at `{step}`, {kind}" + (f" in {where}" if where else "") + ":")
        for rid, err in rows: print(f"  {name(rid)}\n      {err}")
    short = todo - len(got)
    if short: print(f"\n{short} matches were to be read and were not (a machine stopped before its end).")
    if expect is not None and len(got) < expect: print(f"\n{len(got)} matches read, {expect} expected."); short = short or 1
    if bad or short or not files: sys.exit("STOPPED (R-460): the fetched matches do not all read; no Train batch is to be started until they do." if (bad or short) else "STOPPED (R-460): no readcheck file found.")
    print("Every fetched match reads to the end of every step: a Train batch can take them in.")


if __name__ == "__main__":
    a = sys.argv[1:]
    opt = lambda k, n=1: a[a.index(k) + 1:a.index(k) + 1 + n] if k in a else None
    if a[:1] == ["list"]: print("\n".join(fetched_ids()))
    elif a[:1] == ["read"]:
        ids = named_ids([w for w in opt("--ids")[0].replace(",", " ").split() if w]) if opt("--ids") and opt("--ids")[0].strip() else fetched_ids()
        sh = opt("--shard", 2)
        read(a[1], ids, (int(sh[0]), int(sh[1])) if sh else None, int(opt("--jobs")[0]) if opt("--jobs") else (os.cpu_count() or 2))
    elif a[:1] == ["result"]: result(a[1], int(opt("--expect")[0]) if opt("--expect") else None)
    else: print(__doc__)
