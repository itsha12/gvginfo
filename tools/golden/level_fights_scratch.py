"""Scratch, never to land (round 12, job C4): told numbers rows that are level, or the other side up, on the positions. Reads only. python level_fights_scratch.py <out dir> <jobs> [ids]

A reading of a told row: the players the row counts then, and every other living player within FIGHT_LINK (1,600) of one of them (not chained). Level or the
other side up with them in is a reading against the row. A row with 12 s of such readings is a candidate. `fight`: the same with every living player of the
row's followed fight in place of the 1,600 (a looser second count: a chain of fights holds players 3,000 away)."""
import sys, os, json, collections
sys.path.insert(0, os.path.join(os.getcwd(), "tools", "replay_analysis"))
S = 2
def read(rid):
    from replaylib import Match
    from state import GameState
    from scoreboard import Scoreboard
    import moments, common, jobs
    st = GameState(Match.from_branch(rid)); M = moments.Moments(st, Scoreboard(st)); recs = M.records(); jobs.plays(M, recs); m = M.m
    told, side, fol, R, T = M._cands or {}, M._side, M._followed(), m.roles, M.T
    D = lambda p, q: ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** .5
    mem = collections.defaultdict(dict)
    for t in range(0, T + 1, S):
        for a, f in fol[t].items():
            if f is not None and M.AL[a][t]: mem[f].setdefault(t, set()).add(a)
    late = set()                                             # (player, reading): the end of his spell on a split, a team mate on no split already in his followed fight (job C3's tail)
    for a in m.PL:
        ts = [t for t in range(0, T + 1, S) if told.get((a, t)) == "split"]
        for i in range(len(ts) - 1, -1, -1):
            t = ts[i]; f = fol[t].get(a)
            if (i + 1 < len(ts) and ts[i + 1] - t <= 2 * S and (a, ts[i + 1]) not in late) or f is None or len({m.team(x) for x in mem[f][t]}) < 2: continue
            if any(m.team(b) == m.team(a) and b != a and told.get((b, t)) != "split" for b in mem[f][t]): late.add((a, t))
    def stay(a, f, t):                                       # how long he is in that followed fight without a break, about t
        u = v = t
        while u - S >= 0 and a in mem[f].get(u - S, ()): u -= S
        while v + S <= T and a in mem[f].get(v + S, ()): v += S
        return v - u + S
    def cause(a, t, f):
        g = fol[t].get(a)
        if side.get((a, t)) == "split":
            if told.get((a, t)) == "split": return "split, late end" if (a, t) in late else "split"
            return "defence"
        if M.carrying(a, t): return "flag carrier"
        if str(g) == str(f): return "in it under 12 s" if stay(a, g, t) < common.JOIN_S else "in it, not counted"
        return "another fight" if g is not None and len({m.team(x) for x in mem[g][t]}) == 2 else "no fight"
    out, rows = [], []
    for e in M._numbers_told:
        if any(e is q for q in rows): continue
        rows.append(e); f, up, rd = e["fight_no"], e["adv"], []
        C = e["counts"]
        for t in range(int(C[0]["from"]), int(e["last"]) + 1, S):
            n = next(c["n"] for c in reversed(C) if c["from"] <= t); base = set(e["at"].get(t, ())); gap = not base
            if gap: base = {a for a in mem[f].get(t, ()) if side.get((a, t)) != "split"}
            near = [a for a in m.PL if a not in base and M.AL[a][t] and M.P[a][t] and any(M.P[b][t] and D(M.P[a][t], M.P[b][t]) < common.FIGHT_LINK for b in base)]
            cnt = lambda ids: [sum(1 for a in ids if m.team(a) == k) for k in st.teams]
            p, q, b = cnt(base | set(near)), cnt(mem[f].get(t, ())), cnt(base); i = list(st.teams).index(up)
            against = lambda c: c[i] <= c[1 - i]
            rd.append({"t": t, "told": list(n), "counted": b, "pos": p, "fight": q, "bad": against(p), "bad_fight": against(q), "gap": gap,
                       "left": [[m.tag[m.team(a)], R[a], cause(a, t, f), round(min(D(M.P[a][t], M.P[x][t]) for x in base if M.P[x][t]))] for a in near]})
        out.append({"from": int(C[0]["from"]), "to": int(e["last"]), "up": m.tag[up], "f": str(f), "second": bool(e.get("second")), "place": M.place_words(*e["told_place"]), "counts": [[list(c["n"]), int(c["from"]), c["why"]] for c in C],
                    "bad_s": sum(r["bad"] for r in rd) * S, "bad_fight_s": sum(r["bad_fight"] for r in rd) * S, "rd": rd})
    now = [{"from": int(e["start"]), "to": int(e["last"]), "up": m.tag[e["adv"]], "counts": [[list(c["n"]), int(c["from"])] for c in e["counts"]]} for e in M._numbers()]
    return {"rid": rid, "tags": [m.tag[k] for k in st.teams], "rows": out, "now": now}
def one(a):
    rid, out = a
    try:
        D = read(rid)
        with open(os.path.join(out, rid + ".json"), "w", encoding="utf8") as f: json.dump(D, f, default=str)
        return rid, None
    except Exception:
        import traceback; return rid, traceback.format_exc()[-900:]
if __name__ == "__main__":
    import moments, common
    out, n = sys.argv[1], int(sys.argv[2]); ids = sys.argv[3:] or moments.dev_ids(); os.makedirs(out, exist_ok=True)
    if n == 1 and len(ids) == 1: res = [one((ids[0], out))]
    else:
        with common.pool(n) as p: res = list(p.imap_unordered(one, [(r, out) for r in ids]))
    bad = [r for r in res if r[1]]
    print(len(res), "matches,", len(bad), "errors"); [print(*b) for b in bad]
    sys.exit(bool(bad))
