"""T2 extractor (Fable Analysis 24's Part C, row T2). Scratch, read only, engine on main 0543583e (the t2 worktree).
  python t2_ex.py OUTDIR IDS.json [workers] [first n]
Every 2 s from 60 s to 90 s before the end, every fight on the map (Moments.fights) with both teams in it and hits traded between them inside the fight
in the 10 s before. Per fight and per team: its players there, damage dealers (R-457: not a backline monk, common.monk_kind) counted twice:
 raw (as every caller of can_kill counts now) and R-1064 (a weapon character carrying the flag out: Ranger, Warrior, Dervish, Paragon primary, or an
 Assassin primary with two or more dagger attacks on his bar; one or none = a caster assassin, counted);
their backline monks there; the fight's kind for this team (main fight / our split / their split, we defend / other);
their backline monks alive elsewhere at another fight (drawn); their monks within their footmen's reach with footmen alive;
kills: the other team's players in the fight at t who die in (t, t+2] and in (t, t+20]; and whether a backline monk of theirs died.
Per match also: build kind by team (facts.build_kinds), date, alive per team every sample.
"""
import sys, os, json, time, traceback, collections
ENG = r"C:\Users\jhenr\code\gvginfo\.claude\worktrees\confident-banach-c27f5d\tools\replay_analysis"
WEAPON = ("Ranger", "Warrior", "Dervish", "Paragon")
DAGGER = ("Lead Attack", "Off-Hand Attack", "Dual Attack")


def one(args):
    rid, out = args
    P_OUT = os.path.join(out, rid + ".json")
    if os.path.exists(P_OUT): return rid, "had"
    sys.path.insert(0, ENG); os.chdir(ENG)
    try:
        from replaylib import Match
        from state import GameState
        from scoreboard import Scoreboard
        import moments, facts
        from common import monk_kind, skill_row
        st = GameState(Match.from_branch(rid))
        if not st.hall: json.dump({"rid": rid, "error": "no hall"}, open(P_OUT, "w")); return rid, "no hall"
        M = moments.Moments(st, Scoreboard(st)); m, over = M.m, M.over
        PL = list(m.PL)
        sk = {a: monk_kind(m, a) for a in PL}
        bm = {a: sk[a] == "backline" for a in PL}
        def daggers(a):
            rows = [r for r in (skill_row(b, m.sk(b)) for b in m.A[a].get("bar") or [] if b) if r]
            return sum(1 for r in rows if r.get("type") in DAGGER)
        wpn = {}
        for a in PL:
            p = m.A[a].get("p")
            wpn[a] = p in WEAPON or (p == "Assassin" and daggers(a) >= 2)
        asn = {str(a): daggers(a) for a in PL if m.A[a].get("p") == "Assassin"}
        try: bk = {k: v["kind"] for k, v in facts.build_kinds(M, []).items()}
        except Exception as e: bk = {"error": f"{type(e).__name__}: {e}"}
        rec = facts._bk_rec(rid) or {}
        deaths = sorted((td, a) for a in PL for td in st.death_times.get(a, ()) if td < over)
        hall = M.hall
        T = min(int(over) - 90, M.T - 1)
        S = []
        for t in range(60, T + 1, 2):
            fs = M.fights(t)
            mains = {tm: {a for a in M.main_team(tm, t) if M.AL[a][t]} for tm in st.teams}
            mf = None
            if all(mains.values()):
                c = [g for g in fs if g["n"][1] and g["n"][2] and all(len(g["ids"][tm] & mains[tm]) * 2 >= len(mains[tm]) for tm in st.teams)]
                mf = c[0] if c else None
            alive = {tm: sum(1 for a in st.players[tm] if M.AL[a][t]) for tm in st.teams}
            hits_all = [(x, y) for u in range(t - 10, t) for x, y in M.hits.get(u, ())]
            rows = []
            for fi, g in enumerate(fs):
                if not (g["n"][1] and g["n"][2]): continue
                ids = g["ids"]; both = ids[1] | ids[2]
                h = sum(1 for x, y in hits_all if x in both and y in both and m.team(x) != m.team(y))
                if h < 1: continue
                f = {"fi": fi, "hits": h, "kind": g["kind"], "side": g["side"]}
                for tm in st.teams:
                    o = 3 - tm
                    mine, theirs = ids[tm], ids[o]
                    car = [a for a in mine if M.carrying(a, t)]
                    d_raw = sum(1 for a in mine if not bm[a])
                    d_out = sum(1 for a in car if not bm[a] and wpn[a])
                    om = [a for a in theirs if bm[a]]
                    if g is mf: kind = "main"
                    elif not (mine & mains[tm]) and g["side"] == st.side.get(o): kind = "our split"
                    elif not (theirs & mains[o]) and g["side"] == st.side.get(tm): kind = "their split"
                    else: kind = "other"
                    om_else = sum(1 for g2 in fs if g2 is not g for a in g2["ids"][o] if bm[a] and g2["n"][tm] > 0)
                    om_all = sum(1 for a in st.players[o] if bm[a] and M.AL[a][t])
                    fr = None
                    if om and M.footmen_alive(o, t) > 0:
                        pts = [M.P[a][t] for a in om if M.P[a][t]]
                        fr = hall.at_footmen(pts, st.side[o]) if pts else None
                    k2 = [a for td, a in deaths if t < td <= t + 2 and a in theirs]
                    k20 = [a for td, a in deaths if t < td <= t + 20 and a in theirs]
                    l20 = [a for td, a in deaths if t < td <= t + 20 and a in mine]
                    live_d = [a for a in mine if not bm[a] and not (a in car and wpn[a])]
                    f[str(tm)] = {"sm": sum(1 for a in live_d if sk[a] == "smite"), "rit": sum(1 for a in live_d if m.A[a].get("p") == "Ritualist"),
                                  "n": len(mine), "draw": d_raw, "dout": d_out, "mon": sum(1 for a in mine if bm[a]), "omon": len(om), "kind": kind,
                                  "car": len(car), "carw": [m.A[a].get("p") for a in car if wpn[a] and not bm[a]],
                                  "om_ids": [str(a) for a in om], "om_else": om_else, "om_all": om_all, "foot": fr,
                                  "k2": len(k2), "k20": len(k20), "l20": len(l20), "k20m": sum(1 for a in k20 if bm[a]), "k2m": sum(1 for a in k2 if bm[a])}
                rows.append(f)
            if rows: S.append({"t": t, "alive": [alive[1], alive[2]], "f": rows})
        json.dump({"rid": rid, "over": over, "date": rec.get("date"), "hall": getattr(hall, "id", None), "tags": {str(k): m.tag[k] for k in st.teams},
                   "kinds": bk, "assassins": asn, "samples": S}, open(P_OUT, "w"))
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
            if n % 50 == 0: print(n, f"{time.time() - t0:.0f}s", flush=True)
    print(f"done {n} {time.time() - t0:.0f}s", flush=True)
