"""W7's count over the lane pass's merged routes.json (local; reads downloaded files only).
    python count.py <routes.json> <repo root> > count.txt
Labels from lib.py. Apart (first reason): under 90 s left at the pickup; three or fewer of the runner's team alive at the pickup;
no second seen on the run. Splits are not read here (no split field in the pass)."""
import json, random, sys, collections, statistics, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

R, ROOT = json.load(open(sys.argv[1], encoding="utf-8")), sys.argv[2]
TK = json.load(open(os.path.join(ROOT, "data/tolkano_ids.json"), encoding="utf-8"))["matches"]
HC = "029c0e7c-f732-5f44-ab2d-b41a6cd0b2d7"
FIGHT = 1300
link = lambda rid: (TK.get(rid) or {}).get("url") or f"https://gvg.report/report/{rid}#map"
err = {k: v["error"] for k, v in R.items() if "error" in v}
print(f"games {len(R)}, errors {len(err)}", *list(err.items())[:5], sep="\n  ")

def door(c):
    for w in lib.route(c):
        if w.endswith("(own)") and "door" in w: return w.split(" door")[0]
    return "none"

def cost(c):
    rows = [r for r in c["path"] if r[9] is not None]
    away = [r for r in rows if r[9] > FIGHT]
    gap = [r[10] - r[8] for r in away]
    return len(c["path"]), len(away), (round(statistics.mean(gap), 2) if gap else None)

runs, lifts, apart = [], collections.Counter(), collections.Counter()
for rid, g in R.items():
    if "error" in g: continue
    for c in g["carries"]:
        k = lib.kind(c); c["rid"] = rid; c["k"] = k; c["names"] = g["tags"]
        if k == "lift": lifts["lift" if c["s"] >= 0 else "lift in the opening"] += 1; continue
        if c["s"] < 0: apart["the opening run (picked up before 0:00; round 10 item 8)"] += 1; continue
        if not c["path"]: apart["no second seen"] += 1; continue
        if k == "put down" and c["e"] - c["s"] < 3: apart["put down inside 3 s (a blip)"] += 1; continue
        if (g.get("over") or g["T"]) - c["s"] < 90: apart["under 90 s left"] += 1; continue
        if c["alive0"][str(c["team"])] <= 3: apart["three or fewer alive"] += 1; continue
        runs.append(c)
print(f"\ncarries put down by a living runner (lifts, not runs): {dict(lifts)}")
print("runs set apart:", dict(apart))
print(f"runs counted: {len(runs)} in {len({c['rid'] for c in runs})} games\n")

def tab(var, approach):
    t = collections.Counter((lib.label(c, var, approach)[0], c["k"]) for c in runs)
    return t
for var, ap, name in [("main", False, "PRIMARY: their main team (R-335), pickup to cap"), ("main", True, "their main team, stand and greater stand left out"),
                      ("big", False, "their largest group"), ("any2", False, "any group of two or more"), ("one", False, "any living player")]:
    t = tab(var, ap)
    print(f"{name}:")
    for lab in ("round", "through", None):
        cap, kil, put = t[(lab, "cap")], t[(lab, "killed")], t[(lab, "put down")]
        n = cap + kil + put
        if n: print(f"   {str(lab):8} runs {n:5}  capped {cap:5}  runner killed {kil:4} ({100 * kil / n:.1f}%)  put down alive {put:4} ({100 * put / n:.1f}%)")
print()
x = collections.Counter((door(c), lib.label(c)[0]) for c in runs)
print("door the runner leaves his own base by x primary label:")
for d in ("back", "front", "none"):
    print(f"   {d:6} round {x[(d, 'round')]:5}  through {x[(d, 'through')]:5}")
y = collections.Counter((door(c), c["k"]) for c in runs)
print("door x outcome:", {d: (y[(d, 'cap')], y[(d, 'killed')], y[(d, 'put down')]) for d in ("back", "front", "none")}, "(capped, killed, put down)")
# a leg after a hand-off: picked up within 5 s of a drop by a living team mate outside his own base
legs = 0
for c in runs:
    g = R[c["rid"]]["carries"]
    if any(o is not c and o["team"] == c["team"] and o["how"] == "flag_dropped" and not o["died"] and 0 <= c["s"] - o["e"] <= 5 and lib.kind(o) == "put down" for o in g): legs += 1
print(f"runs that are a second leg (picked up within 5 s of a team mate's put-down outside his base): {legs}")
mon = collections.Counter((R[c['rid']].get('month') or '', lib.label(c)[0]) for c in runs)
# where the first second inside casting range is
w = collections.Counter(lib.first_in(c)[1] for c in runs if lib.first_in(c))
print("first second inside casting range of their main team, the runner's place:", dict(w.most_common()))
print()
for lab in ("round", "through"):
    cs = [cost(c) for c in runs if lib.label(c)[0] == lab]
    print(f"{lab}: median carry {statistics.median(a for a, _, _ in cs)} s, median seconds away from own main team (> {FIGHT}) "
          f"{statistics.median(b for _, b, _ in cs)}, mean numbers gap at the fight while away (own main less theirs) "
          f"{round(statistics.mean(g for _, _, g in cs if g is not None), 2)}")
by_m = collections.Counter((c["rid"] in R and lib.label(c)[0]) for c in runs)

def show(c):
    lab, dmin, n = lib.label(c); fi = lib.first_in(c); L, aw, gap = cost(c)
    who = c["names"][str(c["team"])]; opp = c["names"][str(3 - c["team"])]
    return (f"{who} v {opp} {lib.fmt(c['s'])} {who}'s {c['role']} {c['k']} at {lib.fmt(c['e'])}; {lab} (nearest {dmin}, {n} s inside"
            + (f", first at {lib.fmt(fi[0])} {fi[1]}" if fi else "") + f"); approach {lib.label(c, approach=True)[0]}; door {door(c)}; "
            f"away {aw} of {L} s, gap {gap}; route: {' > '.join(lib.route(c))}\n      {link(c['rid'])}")
CALLS = [("HM18 3:40 HC's Dervish over the top", 1, "AoB Derv", 200, 230), ("HM24 5:04 HC's back-up flag left at Men's front door (W10)", 1, "Mes/A", 265, 300),
         ("HM25 5:26 Men's Monk 4 over the top", 2, "Monk 4 (WoC)", 320, 335), ("HM42 14:00 (found at 14:32) Men's Dervish by the back door and the middle", 2, "AoB Derv", 840, 880),
         ("HM44 15:48 Men late, then the Dervish over the top, out about 40 s, HC four on three", 2, "AoB Derv", 940, 990),
         ("HM47 17:53 Men's Dervish by the back door and the middle", 2, "AoB Derv", 1060, 1080)]
print("\nHIS CALLS (HC v Men; times on our clock):")
for name, tm, role, a, b in CALLS:
    hit = [c for c in R[HC]["carries"] if c["team"] == tm and c["role"] == role and a <= c["s"] <= b]
    print(" ", name)
    for c in hit: c["k"] = lib.kind(c); c["names"] = R[HC]["tags"]; print("    ", show(c))
    if not hit: print("     NO CARRY FOUND")
random.seed(7)
for lab in ("round", "through"):
    pool = [c for c in runs if lib.label(c)[0] == lab and c["rid"] != HC]
    print(f"\nTEN {lab.upper()} (seed 7) of {len(pool)}:")
    for c in random.sample(pool, min(10, len(pool))):
        print("  ", show(c)); print("      by 4 s [time, place, d their main, n their main, d own main, n own main]:",
              "; ".join(f"{lib.fmt(r[0])} {r[1]} {r[4]} {r[8]} {r[9]} {r[10]}" for r in c["path"][::4]))
