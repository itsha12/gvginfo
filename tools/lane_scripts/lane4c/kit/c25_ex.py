"""C25, TEST-QUEUE F2 (fa18-batch-2-read.md, Part 2, follow-up 3). Scratch, read only. Every stand loss in the match, with where the losing
team's spare flag was at that second; and every carry of every flag life with the engine's own "held at home" reading (R-576, Moments.held_at),
to set beside C22's "held back" runs. Same engine as C22 (flagcount, b4d882f6).
  python c25_ex.py OUTDIR IDS.json [workers] [first n]"""
import sys, os, json, time, traceback, math
ENG = r"C:\Users\jhenr\code\gvginfo\.claude\worktrees\confident-banach-c27f5d\tools\replay_analysis"


def dist(p, q): return None if not p or not q else math.hypot(p[0] - q[0], p[1] - q[1])


def one(args):
    rid, out = args
    P_OUT = os.path.join(out, rid + ".json")
    if os.path.exists(P_OUT): return rid, "had"
    sys.path.insert(0, ENG); os.chdir(ENG)
    try:
        from replaylib import Match
        from state import GameState
        from scoreboard import Scoreboard
        import moments
        from common import STAND_R, SPLIT_STEP
        st = GameState(Match.from_branch(rid))
        if not st.hall: json.dump({"rid": rid, "error": "no hall"}, open(P_OUT, "w")); return rid, "no hall"
        M = moments.Moments(st, Scoreboard(st)); m, over = M.m, M.over
        hall, stand, T = M.hall, M.hall.stand, M.T
        Pt = lambda a, t: M.P[a][min(max(int(t), 0), T)]
        lives = M.flag_lives()
        M.run_starts()
        caps = sorted(st.caps)
        role = lambda a: m.roles[a]

        def where(tm, p):
            if not p: return {}
            ws = hall.walk(p, stand); wo = hall.walk(p, M.spawn[tm]) if M.spawn.get(tm) else None
            pl = hall.place(p)
            return {"d_stand": round(dist(p, stand)), "w_stand": None if ws is None else round(ws), "w_spawn": None if wo is None else round(wo),
                    "zone": hall.zone(p, st.side[tm]) if tm in st.side else None, "place": pl[0], "place_side": "own" if pl[1] == st.side.get(tm) else (None if pl[1] is None else "enemy")}

        def died_near(a, s, e): return any(s <= u <= e for u in st.death_times.get(a, ()))

        def held_frac(a, s, e):
            us = [u for u in range(max(int(s), 0) // SPLIT_STEP * SPLIT_STEP, min(int(e if e is not None else T), T) + 1, SPLIT_STEP) if M.AL[a][u] and M.P[a][u]]
            return None if not us else round(sum(M.held_at(a, u) for u in us) / len(us), 2)

        # every carry of every flag life, with the engine's held-at-home reading and the stand at the pickup
        carries = []
        for i, L in enumerate(lives):
            tm = L["team"]
            for j, c in enumerate(L["carries"]):
                a, s, e = c[0], c[1], c[2]
                own, since = st.stand_owner(s)
                carries.append({"life": i, "tm": tm, "j": j, "a": a, "role": role(a), "s": s, "e": e, "held_frac": held_frac(a, s, e),
                                "held_at_pickup": M.held_at(a, max(s, 0)), "stand_at_pickup": "own" if own == tm else "enemy" if own == 3 - tm else None,
                                "enemy_in_base_pickup": len(M.in_base_of(tm, min(max(int(s), 0), T))),
                                "drop": None if e is None else where(tm, Pt(a, e)), "life_how": L["how"], "life_end": L["end"]})
        # every stand loss
        rows = []
        for k, (ct, h) in enumerate(caps):
            prevown = caps[k - 1][1] if k else None
            if prevown is None or prevown == h: continue
            tm, foe = prevown, h
            u = min(max(int(ct), 0), T)
            L = next((L for L in lives if L["team"] == tm and L["start"] <= ct and (L["end"] is None or L["end"] > ct)), None)
            fl = {"state": "none taken up"}
            if L is not None:
                cl_ = [c for c in L["carries"] if c[1] <= ct]
                if cl_:
                    c = cl_[-1]
                    if c[2] is None or c[2] > ct:
                        a = c[0]
                        fl = {"state": "carried", "by": role(a), "a": a, "since": c[1], "life_start": L["start"], "where": where(tm, Pt(a, ct)),
                              "held_at": M.held_at(a, ct), "enemy_in_base": len(M.in_base_of(tm, u))}
                    else:
                        a = c[0]; p = Pt(a, c[2])
                        obj = [q for tq, _, _, q in m.extras().flag_objects if c[2] - 1.5 <= tq <= c[2] + 1.5 and p and dist(q, p) < 600]
                        fl = {"state": "lying", "since": c[2], "by": role(a), "a": a, "life_start": L["start"], "where": where(tm, p),
                              "obj_d_stand": round(dist(obj[-1], stand)) if obj else None,
                              "dropper_alive": not (died_near(a, c[2] - 1.5, c[2] + 1.5) or not st.alive(a, c[2] + 1)),
                              "picked_next": next((cc[1] for cc in L["carries"] if cc[1] > ct), None), "life_end": L["end"], "how": L["how"]}
                        if fl["where"].get("d_stand") is not None and fl["where"]["d_stand"] < STAND_R:
                            pass
            nxt = next((cc for cc, hh in caps if hh == tm and cc > ct), None)
            deaths = sorted(td for a in st.players[tm] for td in st.death_times.get(a, ()) if ct < td <= over)
            fdeaths = sorted(td for a in st.players[foe] for td in st.death_times.get(a, ()) if ct < td <= over)
            rows.append({"tm": tm, "team": m.tag[tm], "t": ct, "held_since": caps[k - 1][0], "next_own_cap": nxt, "flag": fl,
                         "own_deaths": deaths, "foe_deaths": fdeaths,
                         "own_alive": sum(1 for a in st.players[tm] if st.alive(a, ct)), "foe_alive": sum(1 for a in st.players[foe] if st.alive(a, ct))})
        json.dump({"rid": rid, "over": over, "stand": stand, "STAND_R": STAND_R, "losses": rows, "carries": carries,
                   "tags": {str(t): m.tag[t] for t in st.teams}}, open(P_OUT, "w"))
        return rid, "ok"
    except Exception as e:
        json.dump({"rid": rid, "error": f"{type(e).__name__}: {e}", "tb": traceback.format_exc()[-2000:]}, open(P_OUT, "w"))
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
            if n % 100 == 0: print(n, f"{time.time() - t0:.0f}s", flush=True)
    print(f"done {n} {time.time() - t0:.0f}s", flush=True)
