"""W7's one comparison (Fable Analysis 69, batch read 7, section 5), from lane W7's pass file only (routes.json, run 49191542726; no new pass).
python w7_compare.py <routes.json>     (run from the repository root; reads origin/replays:index.json for the hall)

Fixed before the run (as section 5 names them):
  POOL   runs as lane W7 counts them (door.py's filters: not a lift, picked up from 0:00, 90 s or more left, four or more of ours alive,
         not a put-down inside 3 s), picked up in the runner's own base, with their main team (R-335) within 2,500 at the pickup (their
         push in our base), on Isle of Jade, Isle of Meditation and Druid's Isle.
  SIDES  the door the run leaves its own base by (w7lib.route, first own door): back against front. "none read" is out.
  RESULTS  runner killed; capped; seconds from pickup to cap (capped runs); their boost stopped = they held the stand at the pickup
         (the last cap before the pickup is theirs) and the run capped, read on the runs where they held it.
  HELD   cell = hall x ours alive at the pickup (8, 7, 6 or fewer) x theirs alive (8, 7, 6 or fewer) x the door their push stands at
         (their main team's places at the pickup: front door, back door, both, neither door).
  The front-door rate is put on the back-door runs' cells (direct standardisation over cells holding both sides); the gap is checked
  against 2,000 shuffles of the door label inside the cells (the no-information run). Under 30 a side in a cell is "too few".
"""
import collections, json, os, random, statistics, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w7lib as lib

HALLS = ("Isle of Jade", "Isle of Meditation", "Druid's Isle")
R = json.load(open(sys.argv[1]))
idx = json.loads(subprocess.check_output(["git", "show", "origin/replays:index.json"]))["matches"]
TK = json.loads(subprocess.check_output(["git", "show", "origin/main:data/tolkano_ids.json"]).decode("utf-8"))["matches"]
link = lambda rid, t: ((TK.get(rid) or {}).get("url") or f"https://gvg.report/report/{rid}#map") + f" at {lib.fmt(t)}"


def door(c):
    for w in lib.route(c):
        if w.endswith("(own)") and "door" in w: return w.split(" door")[0]
    return "none"


def band(n): return "8" if n >= 8 else "7" if n == 7 else "<=6"


def push_door(main0):
    f, b = "front door" in main0, "back door" in main0
    return "both" if f and b else "front door" if f else "back door" if b else "neither door"


rows = []
for rid, g in R.items():
    if "error" in g: continue
    mp = idx[rid]["map"]
    if mp not in HALLS: continue
    caps = sorted((c["e"], c["team"]) for c in g.get("carries", []) if c["how"] == "flagstand_captured")
    for c in g.get("carries", []):
        k = lib.kind(c)
        if k == "lift" or c["s"] < 0 or not c["path"] or (g.get("over") or g["T"]) - c["s"] < 90 or c["alive0"][str(c["team"])] <= 3: continue
        if k == "put down" and c["e"] - c["s"] < 3: continue
        r0 = c["path"][0]
        if not (r0[1] in lib.HOME and r0[2] == r0[3]): continue
        if r0[4] is None or r0[4] > 2500: continue
        d = door(c)
        if d not in ("back", "front"): continue
        prev = [tm for t, tm in caps if t < c["s"]]
        holder = prev[-1] if prev else None
        op = 3 - c["team"]
        cell = (mp, band(c["alive0"][str(c["team"])]), band(c["alive0"][str(op)]), push_door(c["main0"]))
        rows.append(dict(rid=rid, game=f"{g['tags']['1']} v {g['tags']['2']}", tag=c["tag"], role=c["role"], s=c["s"], e=c["e"], side=d, k=k, cell=cell,
                         killed=k == "killed", capped=k == "cap", secs=(c["e"] - c["s"]) if k == "cap" else None,
                         they_held=holder == op, boost_stopped=(holder == op and k == "cap"), route=" > ".join(lib.route(c))))

side = {s: [r for r in rows if r["side"] == s] for s in ("back", "front")}
print("POOL: runs picked up in own base, their push within 2,500, on", ", ".join(HALLS))
for s in ("back", "front"):
    X = side[s]; caps = [r["secs"] for r in X if r["capped"]]; held = [r for r in X if r["they_held"]]
    print(f"  {s:5}: {len(X)} runs in {len({r['rid'] for r in X})} games; killed {sum(r['killed'] for r in X)} ({100*sum(r['killed'] for r in X)/len(X):.1f}%), "
          f"capped {sum(r['capped'] for r in X)} ({100*sum(r['capped'] for r in X)/len(X):.1f}%), pickup to cap median {statistics.median(caps):.0f} s "
          f"(quartiles {statistics.quantiles(caps, n=4)[0]:.0f} to {statistics.quantiles(caps, n=4)[2]:.0f}), their boost stopped "
          f"{sum(r['boost_stopped'] for r in held)} of {len(held)} runs where they held the stand ({100*sum(r['boost_stopped'] for r in held)/max(1,len(held)):.1f}%)")
    print("        by hall:", dict(collections.Counter(r["cell"][0] for r in X)))

cells = collections.defaultdict(lambda: {"back": [], "front": []})
for r in rows: cells[r["cell"]][r["side"]].append(r)
print("\nCELLS (hall, ours alive, theirs alive, door their push stands at): back n / front n; killed back v front; capped back v front")
for c, v in sorted(cells.items(), key=lambda kv: -len(kv[1]["back"])):
    b, f = v["back"], v["front"]
    rate = lambda X, key: f"{sum(r[key] for r in X)}/{len(X)}"
    print(f"  {str(c):62} back {len(b):3} front {len(f):3}   killed {rate(b,'killed'):7} v {rate(f,'killed'):8}  capped {rate(b,'capped'):7} v {rate(f,'capped'):8}"
          + ("" if len(b) >= 30 and len(f) >= 30 else "   too few"))
print("  cells with 30 or more a side:", sum(1 for v in cells.values() if len(v["back"]) >= 30 and len(v["front"]) >= 30))


def std_gap(rows, key, sel=lambda r: True, num=lambda r, key: r[key]):
    """Back-door mean less the front-door mean put on the back-door runs' cells (cells holding both sides only)."""
    C = collections.defaultdict(lambda: {"back": [], "front": []})
    for r in rows:
        if sel(r): C[r["cell"]][r["side"]].append(num(r, key))
    nb = sum(len(v["back"]) for v in C.values() if v["back"] and v["front"])
    if not nb: return None, 0
    bm = sum(sum(v["back"]) for v in C.values() if v["back"] and v["front"]) / nb
    fm = sum(len(v["back"]) * statistics.mean(v["front"]) for v in C.values() if v["back"] and v["front"]) / nb
    return bm - fm, nb


def shuffled(rows, sel):
    out, byc = [], collections.defaultdict(list)
    for r in rows:
        if sel(r): byc[r["cell"]].append(r)
    for c, X in byc.items():
        lab = [r["side"] for r in X]; random.shuffle(lab)
        out += [dict(r, side=l) for r, l in zip(X, lab)]
    return out


random.seed(7)
print("\nHELD ALIKE (front-door rate on the back-door runs' cells; shuffle = the door label shuffled inside cells, 2,000 times)")
tests = [("runner killed", "killed", lambda r: True), ("capped", "capped", lambda r: True),
         ("pickup to cap, s (capped runs)", "secs", lambda r: r["capped"]), ("their boost stopped (they held the stand)", "boost_stopped", lambda r: r["they_held"])]
for name, key, sel in tests:
    gap, nb = std_gap(rows, key, sel)
    if gap is None: print(f"  {name}: no cell holds both sides"); continue
    null = [std_gap(shuffled(rows, sel), key)[0] for _ in range(2000)]
    null = [x for x in null if x is not None]
    p = sum(1 for x in null if abs(x) >= abs(gap)) / len(null)
    lo, hi = sorted(null)[int(.025 * len(null))], sorted(null)[int(.975 * len(null))]
    unit = " s" if key == "secs" else " points" if True else ""
    g = gap if key == "secs" else 100 * gap
    print(f"  {name}: back less front {g:+.1f}{' s' if key == 'secs' else ' points'} on {nb} back-door runs in shared cells; "
          f"shuffle 95% band {lo*(1 if key=='secs' else 100):+.1f} to {hi*(1 if key=='secs' else 100):+.1f}; share of shuffles as large {p:.3f}")

print("\nHIS CALLS (HC v Men), then ten a side at random (seed 7): game, team, role, pickup, outcome, cell, route")
calls = [r for r in rows if r["rid"] == "029c0e7c-f732-5f44-ab2d-b41a6cd0b2d7"]
for r in sorted(calls, key=lambda r: r["s"]): print(f"  CALL {r['side']:5} {r['game']}: {r['tag']} {r['role']} {lib.fmt(r['s'])} to {lib.fmt(r['e'])}, {r['k']}, {r['cell']}; {r['route']}; {link(r['rid'], r['s'])}")
for s in ("back", "front"):
    pool = [r for r in side[s] if r not in calls]
    for r in sorted(random.sample(pool, 10), key=lambda r: (r["game"], r["s"])):
        print(f"  {s:5} {r['game']}: {r['tag']} {r['role']} {lib.fmt(r['s'])} to {lib.fmt(r['e'])}, {r['k']}"
              f"{' (they held the stand)' if r['they_held'] else ''}, {r['cell']}; {r['route']}; {link(r['rid'], r['s'])}")
