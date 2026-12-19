# SCRATCH (round 12, job C7): numbers rows whose two sides have drawn apart. python3 tail.py <ids file> <out dir>; reads only, changes no engine file.
import sys, os, json, collections, traceback
sys.path.insert(0, "tools/replay_analysis")
import moments, jobs
from common import CAST_R, FIGHT_ACT, JOIN_S, NUMBERS_MIN_S, FOUGHT, SPLIT_STEP
from replaylib import Match
from state import GameState
from scoreboard import Scoreboard
orig = jobs.numbers_plays
ROWS = []

def study(M, K, g, x, pinned_at, play):
    m, e, T = M.m, g["refs"][0], M.T
    f, fol, R = e.get("fight_no"), M._followed(), m.roles
    mem = lambda u: [a for a in m.PL if 0 <= u <= T and M.AL[a][u] and fol[u].get(a) == f]
    def gap(xs, u):
        A, B = [a for a in xs if m.team(a) == 1], [a for a in xs if m.team(a) == 2]
        return min((M._reach(M.P[a][u], M.P[b][u]) for a in A for b in B if M.P[a][u] and M.P[b][u]), default=None)
    def acts(xs, u): return sum(1 for a, b in M.acts.get(u, ()) if a in xs and b in xs and M.P[a][u] and M.P[b][u] and M._reach(M.P[a][u], M.P[b][u]) < FIGHT_ACT)
    s, l = int(e["start"]), int(e["last"])
    lo, hi = min((u for u in range(T + 1) if mem(u)), default=s), max((u for u in range(T + 1) if mem(u)), default=l)
    G, A = {}, {}
    for u in range(lo, max(hi, l) + 1): xs = mem(u); G[u], A[u] = gap(xs, u), acts(xs, u)
    out = {"play": {k: play.get(k) for k in ("team", "tm", "t0", "t1", "side", "numbers_side", "source", "call", "numbers", "numbers_end", "job", "tests", "any_of", "met", "scenario", "judged_to", "fight", "ruled", "clear")},
           "counts": [{"n": c["n"], "from": c["from"], "readings": c["readings"]} for c in e["counts"]], "start": s, "last": l, "fight": str(f), "life": [lo, hi]}
    for arm, meet in (("main", lambda u: A.get(u, 0) > 0 or (G.get(u) is not None and G[u] < CAST_R)), ("acts", lambda u: A.get(u, 0) > 0)):
        ms = [u for u in range(s, l + 1) if meet(u)]
        r = {"first": ms[0] if ms else None, "last": ms[-1] if ms else None}
        r["head"], r["tail"] = (ms[0] - s, l - ms[-1]) if ms else (None, None)
        r["gaps"] = [[a + 1, b - 1] for a, b in zip(ms, ms[1:]) if b - a - 1 >= JOIN_S]
        r["met_before"] = next((u for u in range(s - 1, lo - 1, -1) if meet(u)), None)
        r["met_after"] = next((u for u in range(l + 1, hi + 1) if meet(u)), None)
        if ms:
            c, was = ms[-1], set()
            for u in range(max(s - 2 * JOIN_S, lo), c + 1): was |= set(mem(u))
            res = []
            for a in sorted(was):
                if M.AL[a][min(c + 1, T)]: continue
                u = next((u for u in range(c + 1, min(l + JOIN_S, T) + 1) if M.AL[a][u]), None)
                if u is None or not M.P[a][u]: continue
                ph = M.st.res_phase(u); ph = min(ph, 120 - ph)
                near = [b for b in was if b != a and m.team(b) == m.team(a) and M.AL[b][u] and M.P[b][u] and M._reach(M.P[a][u], M.P[b][u]) < CAST_R]
                if near and ph > 3: res.append([R[a], m.tag[m.team(a)], u])
            r["res"] = res
            # beside: when any two of these players meet again in any fight
            at = [a for a in was if M.AL[a][min(c + 1, T)]]
            r["again"] = next((u for u in range(c + 1, T + 1) if any(M.AL[a][u] and M.AL[b][u] and M.P[a][u] and M.P[b][u] and M._reach(M.P[a][u], M.P[b][u]) < CAST_R for a in at for b in at if m.team(a) == 1 and m.team(b) == 2)), None)
            up = play["tm"] if play["numbers_side"] == "up" else 3 - play["tm"]
            r["up_npc"] = sum(1 for a in was if m.team(a) == up for q in M.npc_hits.get(a, ()) if c < q <= l)
            r["deaths"] = [[int(td), m.tag[m.team(a)], R[a]] for a in m.PL for td in M.st.death_times.get(a, []) if c < td <= l + 10]
        # the row cut, judged by its own job
        for kind in ("tail", "head", "both"):
            if not ms: break
            s2, l2 = (ms[0] if kind != "tail" else s), (ms[-1] if kind != "head" else l)
            s2 += (s2 - s) % SPLIT_STEP; l2 -= (l2 - s) % SPLIT_STEP
            if (s2, l2) == (s, l): continue
            while s2 not in e["at"] and s2 < l2: s2 += SPLIT_STEP
            while l2 not in e["at"] and l2 > s2: l2 -= SPLIT_STEP
            e2 = dict(e, start=s2, last=l2, ns=e["ns"][(s2 - s) // SPLIT_STEP:(l2 - s) // SPLIT_STEP + 1], at={u: v for u, v in e["at"].items() if s2 <= u <= l2})
            v = {"from": s2, "to": l2}
            if l2 - s2 < NUMBERS_MIN_S: v["gone"] = "under 10 s"
            else:
                c_ = sum(1 for u in range(s2, l2 + 1) for q in M.casts.get(u, ()) if q in e2["all"])
                if s2 != s: e2["stood"] = 0
                e2["counts"] = M._counts_told(e2)
                if not c_ > FOUGHT * len(e2["all"]) * max(l2 - s2, 10) / 10: v["gone"] = "not fought"
                elif not e2["counts"]: v["gone"] = "no count"
                else:
                    v["counts"] = [{"n": q["n"], "from": q["from"], "readings": q["readings"]} for q in e2["counts"]]
                    x2 = dict(x, t=max(x["t"], s2), scenario=dict(x["scenario"], parts=dict(x["scenario"]["parts"], counts=e2["counts"])))
                    P = orig(M, K, [dict(g, refs=[e2] + list(g["refs"][1:]))], [x2], pinned_at)
                    if not P: v["gone"] = x2.get("merged") or "not told"
                    else: v.update({k: P[0].get(k) for k in ("t0", "t1", "side", "job", "tests", "any_of", "met", "numbers_end", "judged_to", "clear")})
            r["cut_" + kind] = v
        out[arm] = r
    # positions, every 2 s over any head or tail of 12 s or more in either arm, and 10 s either side
    win = set()
    for arm in ("main", "acts"):
        r = out[arm]
        if r["last"] is None: win |= set(range(s, l + 1))
        else:
            if r["tail"] >= JOIN_S: win |= set(range(r["last"] - 8, l + 14))
            if r["head"] >= JOIN_S: win |= set(range(s - 12, r["first"] + 8))
    pos = []
    for u in sorted(w for w in win if 0 <= w <= T and (w - s) % 2 == 0):
        xs = mem(u); d_ = {}
        for tm in (1, 2):
            L = []
            for a in sorted(m.PL, key=lambda a: R[a]):
                if m.team(a) != tm: continue
                if not M.AL[a][u]: L.append(R[a] + " dead"); continue
                if a not in xs: continue
                q = [M._reach(M.P[a][u], M.P[b][u]) for b in xs if m.team(b) != tm]
                ac = any(a in pq and pq[0] in xs and pq[1] in xs for v in (u - 1, u) for pq in M.acts.get(v, ()))
                np_ = any(u - 2 < q_ <= u for q_ in M.npc_hits.get(a, ()))
                st_ = M._step_len(a, u)
                L.append(f"{R[a]} {round(min(q) / 100) if q else '-'}{'!' if ac else ''}{'n' if np_ else ''}{'>' if st_ is not None and st_ >= 300 else ''} {' '.join(str(z) for z in M.place_at(a, u) if z)}")
            d_[m.tag[tm]] = L
        pos.append([u, None if G.get(u) is None else round(G[u]), A.get(u, 0), d_])
    out["pos"] = pos
    return out

def wrap(M, K, trig, recs, pinned_at):
    out = orig(M, K, trig, recs, pinned_at)
    keep = M._numbers_told
    for g, x in zip(trig, recs):
        if x["family"] != 3: continue
        one = orig(M, K, [g], [dict(x)], pinned_at)
        for p in one:
            q = [p2 for p2 in out if (p2["tm"], p2["t0"], p2["numbers_side"], p2["numbers_end"], p2["scenario"]) == (p["tm"], p["t0"], p["numbers_side"], p["numbers_end"], p["scenario"])]
            if q: ROWS.append(study(M, K, g, dict(x), pinned_at, q[0]))
    if len(ROWS) != len(out): print("NOTE rows", len(ROWS), "plays", len(out))
    M._numbers_told = keep
    return out

jobs.numbers_plays = wrap
res = {}
for rid in open(sys.argv[1]).read().split():
    ROWS.clear()
    try:
        st = GameState(Match.from_branch(rid)); M = moments.Moments(st, Scoreboard(st)); recs = M.records(); P = jobs.plays(M, recs)
        res[rid] = {"tags": {str(k): v for k, v in M.m.tag.items()}, "rows": list(ROWS), "plays": len(P)}
    except Exception as ex:
        traceback.print_exc(); res[rid] = {"error": f"{type(ex).__name__}: {ex}"}
    print(rid[:8], len(ROWS), res[rid].get("error", ""), flush=True)
json.dump(res, open(os.path.join(sys.argv[2], "tail.json"), "w", encoding="utf8"), ensure_ascii=False, default=str)
if any("error" in v for v in res.values()): sys.exit(1)
