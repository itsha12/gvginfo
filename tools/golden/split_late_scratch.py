"""Scratch, never to land (round 12, job C3): how often a split's reading goes on after its players have joined another fight of their team, and which numbers
counts that hides. Reads only; no engine file is changed. python split_late_scratch.py <out dir> <jobs> [ids]

A tail: the readings at the end of a player's spell on a split (`_cands`, what the numbers leave out) at which he already stands in a followed fight that holds
both teams and a living team mate who is on no split. Counted back from the spell's last reading while that holds.
Hidden: the by-fight numbers read again with the tails (and the same fight's defenders, over the same readings) given back to the fight; nothing else differs."""
import sys, os, json, collections
sys.path.insert(0, os.path.join(os.getcwd(), "tools", "replay_analysis"))
S = 2
def read(rid):
    from replaylib import Match
    from state import GameState
    from scoreboard import Scoreboard
    import moments, common, jobs
    st = GameState(Match.from_branch(rid)); M = moments.Moments(st, Scoreboard(st)); recs = M.records(); P = jobs.plays(M, recs); m = M.m
    NUM = M._numbers(); told, side, fol, R, J = dict(M._cands or {}), dict(M._side), M._followed(), m.roles, common.JOIN_S
    nm = lambda ids: sorted(R[a] for a in ids)
    mem = collections.defaultdict(dict)
    for t in range(0, M.T + 1, S):
        for a, f in fol[t].items():
            if f is not None and M.AL[a][t]: mem[f].setdefault(t, set()).add(a)
    both = lambda f, t: f is not None and len({m.team(x) for x in mem[f].get(t, ())}) == 2
    def others(a, t, on):                                    # (his fight, his living team mates in it on no split) at reading t
        f = fol[t].get(a)
        return (f, [b for b in mem[f].get(t, ()) if m.team(b) == m.team(a) and b != a and not on(b, t)]) if both(f, t) else (f, [])
    def why(a, t, on):                                       # what still holds him on the split at t: his team's players within 1,600 who are on no split, his trades with the enemies his team fights and with the rest, R-519's answer
        tm = m.team(a); act = M._acting(t, aid=False); oth = [b for b in st.players[tm] if b != a and M.AL[b][t] and M.P[b][t] and not on(b, t)]
        opp = {y if x == a else x for x, y in act if a in (x, y)}; th = {y if x in oth else x for x, y in act if (x in oth) != (y in oth)}
        return [sum(1 for b in oth if common.dist(M.P[a][t], M.P[b][t]) < common.FIGHT_LINK) if hasattr(common, "dist") else sum(1 for b in oth if M.with_rest(a, [b], t, need=1)), len(opp & th), len(opp - th), side.get((a, t)), bool(a in M._over(tm, t)[0])]
    def spells(on, need):                                    # every player's spells and the tail of each
        out = []
        for a in m.PL:
            ts = [t for t in range(0, M.T + 1, S) if on(a, t)]; runs = []
            for t in ts:
                if runs and t - runs[-1][-1] <= 2 * S: runs[-1].append(t)
                else: runs.append([t])
            for r in runs:
                tail = []
                for t in reversed(r):
                    f, o = others(a, t, on)
                    if len(o) < need or (tail and f != tail[0][1]): break
                    tail.insert(0, (t, f, nm(o)))
                e = r[-1]; nxt = range(e + S, min(e + J, M.T) + 1, S)
                how = "match over" if e >= M.T - S else "died" if not all(M.AL[a][u] for u in range(e, min(e + S, M.T) + 1)) else "joined" if tail and sum(1 for u in nxt if fol[u].get(a) == tail[0][1]) * 2 >= len(nxt) else "other"
                out.append({"a": a, "from": r[0], "to": e, "tail": tail, "how": how})
        return out
    def left_to(e, free):                                     # what `jobs.numbers_plays` would do with it: "the split" (half its player-seconds on a told split or its defence, `free` ones out; or both ends read on a split), "a stand-off", or None: told
        ov = lambda u: any(ids and sum(1 for a in ids if a in M._over(k, u - u % S)[0] and (a, u) not in free) * 2 >= len(ids) for k, ids in e["ids"].items())
        n = sum(1 for u, ids in e["at"].items() for sp in M._split_at if u in sp["at"] for a in ids & (sp["at"][u][0] | sp["at"][u][1]) if (a, u) not in free)
        tot = sum(len(ids) for ids in e["at"].values())
        return "a stand-off" if all(M.standoff_at(e["at"][u], u) for u in e["at"]) else "the split" if (ov(int(e["start"])) and ov(int(e["last"]))) or n * 2 >= tot else None
    def stretch(e, free=frozenset()): return {"left_to": left_to(e, free), "left_to_today": left_to(e, frozenset()), "f": str(e["fight_no"]), "from": int(e["start"]), "to": int(e["last"]), "up": m.tag[e["adv"]], "second": bool(e.get("second")), "place": M.place_words(*e["told_place"]),
                            "counts": [[list(c["n"]), int(c["from"]), c["readings"] * S, c["why"], bool(c["death"])] for c in e["counts"]], "ids": {m.tag[k]: nm(v) for k, v in e["told_ids"].items()}}
    plays = [{"play": p["play"], "team": m.tag[p["tm"]], "t0": p["t0"], "t1": p["t1"], "says": str(p.get("scenario"))[:260]} for p in json.loads(json.dumps(P, default=str)) if p["play"] in ("numbers", "split")]
    D = {"rid": rid, "tags": [m.tag[k] for k in st.teams], "T": M.T, "now": [stretch(e) for e in NUM], "plays": plays, "forms": {}}
    # the told splits, each player's spell on the final reading (`_split_at`)
    fin = collections.defaultdict(list)
    for sp in M._split_at:
        for t, (s_, _) in sp["at"].items():
            for a in s_: fin[a, t].append(sp["name"])
    if getattr(M, "_split_end", None) is None:               # no told split in the match: said, and stopped if a split's phase is told all the same (R-460)
        if fin: raise RuntimeError("told split phases with no split end")
        M._split_end = {}; D["no_told_split"] = True
    D["told_splits"] = [[m.tag[k[0]], k[1], v["end"], v["by"], v["stretches"]] for k, v in sorted(M._split_end.items(), key=lambda x: x[0][1])]
    pack = lambda q, on: {"who": R[q["a"]], "team": m.tag[m.team(q["a"])], "from": q["from"], "to": q["to"], "tail_s": len(q["tail"]) * S, "t": [t for t, _, _ in q["tail"]], "fight": str(q["tail"][0][1]) if q["tail"] else None,
                          "others": q["tail"][0][2] if q["tail"] else [], "others_last": q["tail"][-1][2] if q["tail"] else [], "how": q["how"], "why": [why(q["a"], t, on) for t, _, _ in q["tail"]]}
    on_f, on_c = (lambda a, t: (a, t) in fin), (lambda a, t: told.get((a, t)) == "split")
    D["final"] = [dict(pack(q, on_f), split=fin[q["a"], q["to"]]) for q in spells(on_f, 1)]
    if json.dumps([stretch(e) for e in M._numbers_by_fight()]) != json.dumps(D["now"]): raise RuntimeError("the control: the numbers read again with nothing given back are not main's (R-460)")
    for form, need, cap in (("any", 1, None), ("three", 3, None), ("any20", 1, 20)):      # a team mate on no split there; three of them (R-487's number); a tail of 20 s or less only (a longer one is two fights in reach, R-519's own case)
        sp = [q for q in spells(on_c, need) if q["tail"] and (cap is None or len(q["tail"]) * S <= cap)]
        free = {(q["a"], t) for q in sp for t, _, _ in q["tail"]}
        at = collections.defaultdict(set)
        for q in sp:
            for t, f, _ in q["tail"]: at[f, t].add(m.team(q["a"]))
        for (f, t), tms in at.items():                       # the defenders in that fight go back with them, where no split player of the team they answer is left on it there
            for tm in tms:
                if any(on_c(x, t) and (x, t) not in free for x in mem[f][t] if m.team(x) == tm): continue
                free |= {(b, t) for b in mem[f][t] if m.team(b) != tm and told.get((b, t)) == "defence"}
        keep = (M._cands, M._side)
        try:
            M._cands = {k: v for k, v in told.items() if k not in free}; M._side = {k: v for k, v in side.items() if k not in free}
            NEW = [stretch(e, free) for e in M._numbers_by_fight()]
        finally: M._cands, M._side = keep
        ky = lambda e: json.dumps([e["f"], e["from"], e["to"], e["up"], e["counts"]])
        a_, b_ = {ky(e) for e in D["now"]}, {ky(e) for e in NEW}
        D["forms"][form] = {"tails": [pack(q, on_c) for q in sp], "new": [e for e in NEW if ky(e) not in a_], "gone": [e for e in D["now"] if ky(e) not in b_]}
    return D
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
