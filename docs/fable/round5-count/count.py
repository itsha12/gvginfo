"""Scratch (outside the repo): how often one `Moments.fights` group spans two places, and how many plays stand on such a second."""
import sys, os, json, collections, time
ENG, SH, N, OUT = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
sys.path.insert(0, ENG); os.chdir(ENG)
import moments, situation
from common import monk_kind
from facts import ratio_job
from replaylib import Match
from state import GameState, d
from scoreboard import Scoreboard
ids = json.load(open(os.path.join(ENG, "..", "..", "data", "model", "dev_set.json"), encoding="utf-8"))["matches"]
res = {}
def comps(ids_, P, r):
    gs = []
    for a in ids_:
        hit = [g for g in gs if any(d(P[a], P[b]) < r for b in g)]
        gs = [g for g in gs if g not in hit] + [[a] + [x for g in hit for x in g]]
    return gs
for rid in ids[SH::N]:
    t0 = time.time()
    try:
        recs = moments.match_records(rid); moments.EXTRA.pop(rid, None)
        st = GameState(Match.from_branch(rid)); M = moments.Moments(st, Scoreboard(st)); m = M.m
        c = collections.Counter(); flag = {}
        for t in range(0, int(M.over) + 1, 2):
            fl = {"two": set(), "wide": set(), "job": set(), "det": set()}
            for f in M.fights(t):
                if not (f["n"][1] and f["n"][2]): continue
                g = sorted(f["ids"][1] | f["ids"][2]); P = {a: M.P[a][t] for a in g}; tm = {a: m.team(a) for a in g}
                c["fight_s"] += 2; c["player_s"] += 2 * len(g)
                diam = max(d(P[a], P[b]) for a in g for b in g)
                for lim in (2600, 3200, 4000, 5000):
                    if diam > lim: c[f"diam>{lim}"] += 2
                if diam > 3200: fl["wide"] |= set(g)
                cs = comps(g, P, 1000)
                both = [x for x in cs if len({tm[a] for a in x}) == 2]
                apart = any(min(d(P[a], P[b]) for a in x for b in y) >= 1600 for i, x in enumerate(both) for y in both[i + 1:])
                if apart: c["two_fights"] += 2; fl["two"] |= set(g)
                ne = {a: min(d(P[a], P[b]) for b in g if tm[b] != tm[a]) for a in g}
                det = [a for a in g if ne[a] >= 1600]
                if det:
                    c["detached_s"] += 2; c["detached_player_s"] += 2 * len(det); fl["det"] |= set(g)
                    if any(monk_kind(m, a) == "backline" for a in det): c["detached_monk_s"] += 2
                    if len(det) >= 2: c["detached2_s"] += 2
                def job(keep):
                    mk = {k: sum(1 for a in keep if tm[a] == k and monk_kind(m, a) == "backline") for k in (1, 2)}
                    D = {k: sum(1 for a in keep if tm[a] == k) - mk[k] for k in (1, 2)}
                    if not (D[1] + mk[1]) or not (D[2] + mk[2]): return "none"
                    return situation._job(ratio_job, D, mk)
                j0, j1 = job(g), job([a for a in g if a not in det])
                if j0 != j1: c["job_differs_reach"] += 2; fl["job"] |= set(g)
                if j0 != "none": c["job_held_s"] += 2
                if j0 != "none" and j0 != j1: c["job_held_and_differs"] += 2
                if len(both) >= 2:
                    js = {str(job(x)) for x in both}
                    if js != {str(j0)}: c["job_differs_bubble"] += 2
            flag[t] = fl
        pl = collections.Counter()
        for r in recs:
            u = int(r["t"]); u -= u % 2
            mine = set(st.players[r["tm"]])
            pl[(r["family"], "n")] += 1
            for k in ("two", "wide", "job", "det"):
                if any(flag.get(v, {}).get(k, set()) & mine for v in range(max(u - 6, 0), u + 8, 2)): pl[(r["family"], k)] += 1
        res[rid] = {"tag": list(m.tag.values()), "over": M.over, "c": dict(c), "plays": {f"{a}|{b}": n for (a, b), n in pl.items()}, "s": round(time.time() - t0)}
    except Exception as e:
        res[rid] = {"error": repr(e)[:300]}
    json.dump(res, open(OUT, "w", encoding="utf-8"), indent=1)
    print(rid[:8], res[rid].get("s"), res[rid].get("error"), flush=True)
