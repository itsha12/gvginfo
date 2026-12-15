"""Round 12 preparation, Job 3 parts b and c: a count over the development set on round 11's engine. Read only; the variant of the engine is made on
this machine alone, thrown away with it, to say which plays rest on `fell_rose` reading a base res."""
import json, os, sys, gzip, multiprocessing, traceback
from types import SimpleNamespace
ROOT = os.getcwd(); TR = ROOT + "/tools/replay_analysis"; sys.path.insert(0, TR)
p = TR + "/jobs.py"; s = open(p, encoding="utf8").read()
d1, d2 = "                def fell_rose(z, a1_):", "                def back_from(z, sd, j):"
if "fell_rose0" not in s:
    assert s.count(d1) == 1 and s.count(d2) == 1
    s = s.replace(d1, "                def fell_rose0(z, a1_):").replace(d2, "                fell_rose = lambda z, a1_: M._fr_take(z, a1_, fell_rose0(z, a1_))\n" + d2)
    open(p, "w", encoding="utf8").write(s)
def one(rid):
    try: return rid, _one(rid)
    except Exception: return rid, {"error": traceback.format_exc()[-1500:]}
def _one(rid):
    import moments, jobs, execution, forensics
    from replaylib import Match
    from state import GameState
    from scoreboard import Scoreboard
    from moments import HOME_GROUND
    from common import FIGHT_LINK, SPLIT_GAP_S
    d = lambda a, b: ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** .5
    res, log = {}, []
    for mend in (False, True):
        st = GameState(Match.from_branch(rid)); M = moments.Moments(st, Scoreboard(st)); m = M.m
        E = SimpleNamespace(F=forensics.Forensics(rid, m), m=m, M=M)
        def take(z, a1_, was, mend=mend, M=M, E=E, m=m, st=st):
            rec, true = [], False
            for td in st.death_times.get(z, []):
                if td > a1_: continue
                rs = execution.raised(E, z, td); af = execution.death_after(E, z, td, rs); u0 = max(int(td) - 1, 0)
                r = next((u for u in range(int(td) + 1, min(int(a1_), M.T) + 1) if M.AL[z][u] and M.P[z][u]), None)
                bk = af["back"]; bk_ = None if bk is None else min(int(-(-bk // 1)), M.T)
                dist = None if bk_ is None or not M.P[z][bk_] or not M.P[z][u0] else round(d(M.P[z][u0], M.P[z][bk_]))
                eng = r is not None and a1_ - SPLIT_GAP_S <= r and bool(M.P[z][u0]) and d(M.P[z][u0], M.P[z][r]) < FIGHT_LINK
                tr = bk is not None and a1_ - SPLIT_GAP_S <= bk <= a1_ and af["kind"] in ("raised", "not recorded") and dist is not None and dist < FIGHT_LINK
                true = true or tr
                if eng or tr: rec.append({"died": td, "read_rise": r, "true_rise": bk, "kind": af["kind"], "by": (rs or {}).get("skill"), "dist": dist, "at": M.place_at(z, u0) if M.P[z][u0] else None, "to": M.place_at(z, bk_) if bk_ is not None and M.P[z][bk_] else None, "engine": eng, "true": tr})
            if not mend and rec: log.append({"tm": m.team(z), "who": m.roles[z], "change": a1_, "was": bool(was), "true": true, "deaths": rec})
            return true if mend else was
        M._fr_take = take
        recs = M.records(); res[mend] = json.loads(json.dumps(jobs.plays(M, recs), default=list))
        if not mend:
            chg = json.loads(json.dumps(getattr(M, "_split_changes", []), default=list))
            deaths = []
            for tm in st.teams:
                for a in st.players[tm]:
                    for td in st.death_times.get(a, []):
                        rs = execution.raised(E, a, td); af = execution.death_after(E, a, td, rs); u0 = max(int(td) - 1, 0)
                        bk = af["back"]; r = None if bk is None else min(int(-(-bk // 1)), M.T)
                        r = r if r is not None and M.P[a][r] else None; r1 = next((u for u in range(int(td) + 1, M.T + 1) if M.AL[a][u] and M.P[a][u]), None)
                        deaths.append({"tm": tm, "who": m.roles[a], "t": td, "kind": af["kind"], "rose": r, "read_rise": r1, "dist": None if r is None or not M.P[a][u0] else round(d(M.P[a][u0], M.P[a][r])), "at": M.place_at(a, u0) if M.P[a][u0] else None, "to": None if r is None else M.place_at(a, r)})
            # lone stays on the enemy's ground
            P = res[False]; T = int(min(M.T, M.over)); stays = []
            A = M.attempts(); pushes = M.flag_pushes()
            sp = {}
            for q in P:
                if q["play"] == "split" and q["side"] == "attacker":
                    for w in q["who"]: sp.setdefault((q["tm"], w), []).append((q["t0"], q["t1"]))
            for tm in st.teams:
                foe = 3 - tm; own = st.side.get(foe)
                on = lambda b, u: bool(M.AL[b][u]) and M.P[b][u] is not None and (lambda k, s_: s_ == own and k in HOME_GROUND)(*M.place_at(b, u))
                G = {a: [on(a, u) for u in range(T + 1)] for a in st.players[tm]}
                for a in st.players[tm]:
                    mates = [b for b in st.players[tm] if b != a]
                    def lone(u):
                        if not G[a][u]: return False
                        return not any(M.AL[b][u] and M.P[b][u] and (G[b][u] or d(M.P[a][u], M.P[b][u]) < FIGHT_LINK) for b in mates)
                    u = 0
                    L = [lone(u) for u in range(T + 1)]
                    while u <= T:
                        if not L[u]: u += 1; continue
                        v = u; gap = 0; w = u
                        while w + 1 <= T and gap <= 4:
                            w += 1
                            if L[w]: v = w; gap = 0
                            else: gap += 1
                        if v - u >= SPLIT_GAP_S:
                            told = [x for x in sp.get((tm, m.roles[a]), []) if x[0] <= v and x[1] >= u]
                            un = sum(1 for z in range(u, v + 1) if not any(x[0] <= z <= x[1] for x in told))
                            near = [sum(1 for b in st.players[foe] if M.AL[b][z] and M.P[b][z] and d(M.P[a][z], M.P[b][z]) < FIGHT_LINK) for z in range(u, v + 1)]
                            at = [{"kind": x["kind"], "solo": x.get("solo"), "left_behind": bool(x.get("left_behind")), "t_in": x["t_in"], "t1": x["t1"], "n": len(x["ids"]), "end": x["end"], "push": x["kind"] == "split" and any(jobs._push_not_split(M, x, q) for q in pushes)} for x in A if x["tm"] == tm and a in x["ids"] and x["t_in"] <= v and x["t1"] >= u]
                            pl = {}
                            for z in range(u, v + 1): k = M.place_at(a, z)[0]; pl[k] = pl.get(k, 0) + 1
                            pp = [{"t": q["t"], "t1": q["t1"], "flagger": m.roles[q["flagger"]], "doing": q.get("doing")} for q in pushes if q["tm"] == tm and a in q["ids"] and q["t"] <= v and q["t1"] >= u - 30]
                            stays.append({"tm": tm, "who": m.roles[a], "t0": u, "t1": v, "untold": un, "told": told, "places": pl, "near_max": max(near), "near_med": sorted(near)[len(near) // 2], "attempts": at, "pushing": pp,
                                          "died": any(v - 1 <= td <= v + 3 for td in st.death_times.get(a, [])), "was_dead": any(u - 130 <= td < u for td in st.death_times.get(a, [])),
                                          "mates_alive": sum(1 for b in mates if M.AL[b][u]), "carry": any(M.carrying(a, z) for z in range(u, v + 1)) ,
                                          "killed": [m.roles[b] for b in st.players[foe] for td in st.death_times.get(b, []) if u <= td <= v + 4 and M.P[b][max(int(td) - 1, 0)] and d(M.P[b][max(int(td) - 1, 0)], M.P[a][min(int(td), v)] or (9e9, 9e9)) < FIGHT_LINK],
                                          "npc_hits": len([1 for x in M.npc_hits.get(a, ()) if u <= x <= v])})
                        u = v + 1
    idx = __import__("common").replay_index(tests=True)[rid]
    key = lambda q: json.dumps({k: v for k, v in q.items() if k not in ("id",)}, sort_keys=True)
    a, b = {key(q): q for q in res[False]}, {key(q): q for q in res[True]}
    brief = lambda q: {k: q.get(k) for k in ("play", "side", "tm", "t0", "t1", "who", "scenario", "call", "answer", "change", "at", "met", "job")}
    return {"teams": [m.tag[1], m.tag[2]], "fell_rose": log, "deaths": deaths, "stays": stays, "changes": chg, "gone": [brief(q) for k, q in a.items() if k not in b], "new": [brief(q) for k, q in b.items() if k not in a], "n_plays": len(a)}
if __name__ == "__main__":
    import moments
    ids = moments.dev_ids()
    if len(sys.argv) > 2: ids = [i for i in ids if i.startswith(tuple(sys.argv[2:]))]
    with multiprocessing.Pool(min(os.cpu_count(), len(ids)), maxtasksperchild=4) as pool: out = dict(pool.imap_unordered(one, ids))
    with gzip.open(sys.argv[1], "wt", encoding="utf8") as f: json.dump(out, f, ensure_ascii=False)
    print(len(out), "matches;", sum(1 for v in out.values() if "error" in v), "errors", [ (k[:8], v["error"][-300:]) for k, v in out.items() if "error" in v][:3])
