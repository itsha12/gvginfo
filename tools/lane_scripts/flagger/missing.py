"""Round 12, job M1b: the seconds the push's flagger test (`_flagger`) has and the flagger fact lacks, each with what the player does. python3 missing.py <ids file> <out dir>"""
import json, os, sys
from replaylib import Match
from state import GameState
from moments import Moments, SPAWN_R, d


def spans(S):
    out = []
    for u, k in sorted(S.items()):
        if out and out[-1][1] == u - 1 and out[-1][2] == k: out[-1][1] = u
        else: out.append([u, u, k])
    return out


def game(rid):
    M = Moments(GameState(Match.from_branch(rid))); m, st = M.m, M.st
    last, F, rows, stretches = min(int(M.over), M.T), M.flagger_seconds(), [], []
    n = {"_flagger s": 0, "_flagger s, leg alone": 0, "fact s": 0, "missing s": 0, "missing s, leg alone": 0}
    for tm in st.teams:
        foes = [b for x in st.teams if x != tm for b in st.players[x]]
        wh = {}
        for L in M.flag_lives():
            if L["team"] != tm: continue
            for c in L["carries"]: wh[(c[0], round(c[1], 1))] = (L, c)
        for a in st.players[tm]:
            push, leg, fact = {}, {}, {}
            for u in range(last + 1):
                x, y = M._flagger(a, tm, u, pushed=True), M._flagger(a, tm, u)
                if x: push[u] = x
                if y: leg[u] = y
                if a in F[tm].get(u, {}): fact[u] = F[tm][u][a][0]
            n["_flagger s"] += len(push); n["_flagger s, leg alone"] += len(leg); n["fact s"] += len(fact)
            n["missing s"] += len(set(push) - set(fact)); n["missing s, leg alone"] += len(set(leg) - set(fact))
            for who, S in (("push", push), ("leg", leg), ("fact", fact)):
                stretches += [[who, m.tag[tm], m.roles[a], *r] for r in spans(S)]
            for u0, u1, k in spans({u: "x" for u in push if u not in fact}):
                nxt = min((p for p in M.pick.get(a, ()) if p > u1), default=None)
                q = M.P[a][min(max(int(nxt), 0), M.T)] if nxt is not None else None
                sec = []
                for u in range(max(u0 - 12, 0), min(u1 + 14, M.T) + 1):
                    if not M.AL[a][u] or not M.P[a][u]: sec.append([u, "dead"]); continue
                    p = M.P[a][u]
                    near = sorted((round(d(p, M.P[b][u])), m.roles[b]) for b in foes if M.AL[b][u] and M.P[b][u])[:2]
                    mates = sorted((round(d(p, M.P[b][u])), m.roles[b]) for b in st.players[tm] if b != a and M.AL[b][u] and M.P[b][u])[:3]
                    w = M.hall.to(M.spawn[tm]).get(M.hall.snap(p)) if M.hall else None
                    sec.append([u, M.place_words(*M.place_at(a, u)), round(d(p, M.spawn[tm])), None if w is None else round(w), a in st.main_group(tm, u), push.get(u), fact.get(u), near, mates,
                                sorted({m.roles[y] for x, y in M.acts.get(u, ()) if x == a}), sorted({m.roles[x] for x, y in M.acts.get(u, ()) if y == a}),
                                sorted({m.roles[y] for x, y in M.aid.get(u, ()) if x == a})])
                L = next((L for (b, p), (L, c) in wh.items() if b == a and nxt is not None and abs(p - nxt) < 0.2), None)
                rows.append({"team": m.tag[tm], "who": m.roles[a], "t0": u0, "t1": u1, "kind": spans({u: push[u] for u in range(u0, u1 + 1)}), "pickup": nxt,
                             "pickup_at_spawn": bool(q and d(q, M.spawn[tm]) < SPAWN_R), "how": L and L["how"], "life": L and [L["start"], L["end"]],
                             "fact_next": min((u for u in fact if u > u1), default=None), "fact_before": max((u for u in fact if u < u0), default=None), "sec": sec})
    return {"teams": " v ".join(m.tag[t] for t in st.teams), "last": last, "n": n, "rows": rows, "stretches": stretches,
            "runs": [[m.tag[r["tm"]], m.roles[r["a"]], r["pickup"], r["set_off"], r["waited"], r.get("left_team")] for r in M.run_starts()],
            "caps": [[m.tag[L["team"]], L["end"], m.roles.get(L.get("capper"))] for L in M.flag_lives() if L["how"] == "captured"]}


if __name__ == "__main__":
    out = {}
    for rid in open(sys.argv[1]).read().split():
        try: out[rid] = game(rid)
        except Exception as e: out[rid] = {"error": f"{type(e).__name__}: {e}"}
    json.dump(out, open(os.path.join(sys.argv[2], "missing.json"), "w", encoding="utf8"), ensure_ascii=False)
