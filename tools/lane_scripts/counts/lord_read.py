"""Tables over lord_count.py's file.  python lord_read.py <lord_count.json>"""
import collections, json, subprocess, sys
D = json.load(open(sys.argv[1]))
TK = json.loads(subprocess.check_output(["git", "show", "origin/main:data/tolkano_ids.json"]).decode("utf-8"))["matches"]
cl = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
link = lambda rid, t: ((TK.get(rid) or {}).get("url") or f"https://gvg.report/report/{rid}#map") + f" at {cl(t)}"
rows = [dict(s, rid=rid, game=" v ".join(g["teams"])) for rid, g in D.items() for s in g["stretches"]]
for s in rows:
    s["a4"] = s["alive"] >= 4; s["came_"] = bool(s["came"]); s["res_"] = bool(s["res"])
    s["answer"] = s["a4"] or s["came_"] or s["res_"]
for kind, sel in (("A. kills begun before 21:00", True), ("B. visits before 21:00 (no kill)", False)):
    X = [s for s in rows if s["killed"] == sel]
    n = len(X)
    print(f"\n{kind}: {n} pushes in {len({s['rid'] for s in X})} games")
    print(f"  four or more defenders alive at the start: {sum(s['a4'] for s in X)}")
    print(f"  a defender away at the start comes home before the last hit: {sum(s['came_'] for s in X)}")
    print(f"  a base res of theirs lands before the last hit: {sum(s['res_'] for s in X)}")
    print(f"  come home or base res: {sum(s['came_'] or s['res_'] for s in X)}")
    print(f"  any of the three (defenders can still answer): {sum(s['answer'] for s in X)}; none (collected): {n - sum(s['answer'] for s in X)}")
    c = collections.Counter((s["a4"], s["came_"] or s["res_"]) for s in X)
    print(f"  cross: 4+ alive and come home/res {c[(True, True)]}; 4+ alive only {c[(True, False)]}; under 4 with come home/res {c[(False, True)]}; neither {c[(False, False)]}")
    print("  defenders alive at the start:", dict(sorted(collections.Counter(s["alive"] for s in X).items())))
    print("  of them at home at the start:", dict(sorted(collections.Counter(s["home"] for s in X).items())))
    print("  4+ alive at the start and 4+ of them at home:", sum(1 for s in X if s["home"] >= 4))
CASES = [("Crew", "One", 779), ("Men", "BcS", 896), ("chic", "DUM", 1060)]
print("\nThe three cases of the question")
for team, foe, t0 in CASES:
    s = next((s for s in rows if s["team"] == team and s["foe"] == foe and abs(s["t0"] - t0) <= 2), None)
    if not s: print(f"  {team} on {foe}'s Lord {cl(t0)}: not found"); continue
    print(f"  {s['game']}: {team} on {foe}'s Lord {cl(s['t0'])} to {cl(s['t1'])}, killed {s['killed']}: defenders alive {s['alive']}, at home {s['home']}, "
          f"come home {s['came']}, base res {s['res']} -> {'defenders alive' if s['answer'] else 'collected'}; {link(s['rid'], s['t0'])}")
import random
random.seed(11)
print("\nFive a side of the kills, to check the labels against (seed 11)")
for lab in (True, False):
    X = [s for s in rows if s["killed"] and s["answer"] == lab]
    for s in sorted(random.sample(X, 5), key=lambda s: s["game"]):
        print(f"  {'answer' if lab else 'collected'}: {s['game']}, {s['team']} on {s['foe']}'s Lord {cl(s['t0'])} to {cl(s['t1'])}: alive {s['alive']}, home {s['home']}, "
              f"come home {s['came']}, base res {s['res']}; {link(s['rid'], s['t0'])}")
