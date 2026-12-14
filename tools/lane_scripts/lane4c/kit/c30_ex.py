"""C30 extractor: per match, per team, what it did. Read only, scratch. python c30_ex.py OUT IDS.json [workers] [first n]"""
import sys, os, json, time, traceback, collections
ENG = r"C:\Users\jhenr\code\gvginfo\.claude\worktrees\confident-banach-c27f5d\tools\replay_analysis"

def one(args):
    rid, out = args
    P = os.path.join(out, rid + ".json")
    if os.path.exists(P): return rid, "had"
    sys.path.insert(0, ENG); os.chdir(ENG)
    try:
        from replaylib import Match
        from state import GameState
        from scoreboard import Scoreboard
        import moments, forensics
        st = GameState(Match.from_branch(rid))
        if not st.hall: json.dump({"rid": rid, "error": "no hall"}, open(P, "w")); return rid, "no hall"
        M = moments.Moments(st, Scoreboard(st)); m = M.m; T = M.T; AL = M.AL
        over = M.over
        PL = [a for tm in st.teams for a in st.players[tm]]
        tm_of = {a: m.team(a) for a in PL}
        # damage events between players
        hits = collections.defaultdict(list)
        for e in m.o.get("ev") or []:
            if e[1] == "dm" and e[2] in tm_of and e[3] in tm_of and tm_of[e[2]] != tm_of[e[3]] and (e[5] or 0) > 0:
                hits[e[3]].append((e[0] / 10, e[2], e[5]))
        def hp(a, t):
            sn = m.snap(a, round(t * 10)) or {}
            return sn.get("hp"), sn.get("st")
        deaths = []
        for e in m.o.get("ev") or []:
            if e[1] == "dt" and e[2] in tm_of and e[0] / 10 < over:
                a, t = e[2], e[0] / 10
                # last second, going back, his health was 90%+ (track samples ~1 s)
                full = None
                u = t - 1
                while u > max(t - 120, -1):
                    h, s_ = hp(a, u)
                    if s_ == "d": break
                    if h is not None and h >= 90: full = u; break
                    u -= 1
                H = [x for x in hits[a] if t - 10 <= x[0] <= t]
                H3 = [x for x in hits[a] if t - 3 <= x[0] <= t]
                deaths.append({"t": round(t, 1), "id": a, "tm": tm_of[a], "role": m.roles[a], "full": None if full is None else round(t - full, 1),
                               "att10": len({x[1] for x in H}), "att3": len({x[1] for x in H3}), "d10": round(sum(x[2] for x in H)), "d3": round(sum(x[2] for x in H3))})
        # main fight seconds: health spread of each team, every 2 s
        def main_fight(t):
            mains = {tm: {a for a in M.main_team(tm, t) if AL[a][t]} for tm in st.teams}
            if not all(mains.values()): return None
            fs = [g for g in M.fights(t) if g["n"][1] and g["n"][2] and all(len(g["ids"][tm] & mains[tm]) * 2 >= len(mains[tm]) for tm in st.teams)]
            return max(fs, key=lambda g: g["n"][1] + g["n"][2]) if fs else None
        spread = []
        for t in range(30, min(int(over), T), 2):
            mf = main_fight(t)
            if not mf: continue
            row = [t]
            for tm in st.teams:
                hs = [hp(a, t)[0] for a in st.players[tm] if st.alive(a, t)]
                hs = [h for h in hs if h is not None]
                row += [len(hs), round(sum(hs) / len(hs), 1) if hs else None, sum(1 for h in hs if h < 50), sum(1 for h in hs if h < 75)]
            spread.append(row)
        # splits and pushes (Moments.attempts)
        att = []
        for r in M.attempts():
            att.append({"kind": r.get("kind"), "tm": r.get("tm"), "t0": r.get("t0"), "t1": r.get("t1"), "size": r.get("size"), "max": r.get("max"), "monks": r.get("monks"),
                        "npcs": r.get("npcs") or [], "kills": len(r.get("kills") or []), "lost": len(r.get("lost") or []), "end": r.get("end"), "solo": r.get("solo"),
                        "opening": r.get("opening"), "carried_flag": r.get("carried_flag")})
        sf = [{"t0": r.get("t0", r.get("t")), "t1": r.get("t1"), "keys": list(r.keys())[:30]} for r in M.split_fights()]
        # flag carries
        car = [{"s": round(c["s"], 1), "e": None if c.get("e") is None else round(c["e"], 1), "a": c["a"], "tm": tm_of.get(c["a"]), "role": m.roles.get(c["a"]) if isinstance(m.roles, dict) else m.roles[c["a"]], "how": c.get("how")}
               for c in st.carries if c["a"] in tm_of]
        ep = M.end_play() or {}
        L = M.lord_record()
        sc = (L.raw or {}).get("scores") or {}
        lord = {str(tm): (sc.get(str(tm)) or {}).get("damage") for tm in st.teams}
        res = (m.o.get("meta") or {}).get("result")
        json.dump({"rid": rid, "over": over, "T": T, "tags": {str(k): m.tag[k] for k in st.teams}, "deaths": deaths, "spread": spread, "att": att, "sf": sf,
                   "car": car, "end": {"lord_killed": ep.get("lord_killed"), "end": ep.get("end"), "short": ep.get("short")}, "lord": lord, "result": res,
                   "hall": str(st.hall)}, open(P, "w"), default=str)
        return rid, "ok"
    except Exception as e:
        json.dump({"rid": rid, "error": f"{type(e).__name__}: {e}", "tb": traceback.format_exc()[-2000:]}, open(P, "w"))
        return rid, f"error {type(e).__name__}: {e}"

if __name__ == "__main__":
    import multiprocessing as mp
    OUT, IDS = os.path.abspath(sys.argv[1]), sys.argv[2]
    W = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    os.makedirs(OUT, exist_ok=True)
    ids = json.load(open(IDS))
    if len(sys.argv) > 4: ids = ids[:int(sys.argv[4])]
    t0 = time.time(); n = 0
    with mp.Pool(W) as pool:
        for rid, s in pool.imap_unordered(one, [(r, OUT) for r in ids], chunksize=1):
            n += 1
            if s not in ("ok", "had"): print(rid, s, flush=True)
            if n % 50 == 0: print(n, f"{time.time() - t0:.0f}s", flush=True)
    print(f"done {n} {time.time() - t0:.0f}s", flush=True)
