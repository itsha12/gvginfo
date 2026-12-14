"""C28 (fa19-spec-c28.md): H53 to H55, a backline monk dead away from home. Read only; scratch, in the kit.
python c28_ex.py OUTDIR IDS.json [workers] [first n]
Per backline monk death (common.monk_kind == "backline", st.death_times, before Moments.over):
- inmf: in the main fight 1, 3 or 5 s before (ud_ex.py's rule, as c19_ex.py);
- own others alive / foe alive / foe backline monks alive at the death second (st.alive);
- base res second (st.next_res), up second (first alive after the track shows him dead, as c4_res_ex), res casts begun on him;
- ready res holders of his team (features._res_ready) with their distance to the body at the death second;
- track every 1 s from td-4 to td+240: own main group (Moments.MAIN) place by Moments.where, size, and the group's centre distance to own spawn;
  the other team's main group place;
- flags at the death: each team's carriers and their distance to the stand; stand owner;
- each team's NPC death seconds (pit NPCs but the Lord; footmen apart); each team's morale sum at td, +60, +90, +180."""
import sys, os, json, time, traceback
ENG = r"C:\Users\jhenr\code\gvginfo\.claude\worktrees\confident-banach-c27f5d\tools\replay_analysis"
TRACK = 240


def one(args):
    rid, out = args
    P_OUT = os.path.join(out, rid + ".json")
    if os.path.exists(P_OUT): return rid, "had"
    sys.path.insert(0, ENG); os.chdir(ENG)
    try:
        from replaylib import Match
        from state import GameState, d
        from scoreboard import Scoreboard
        import moments, features
        from common import monk_kind, CAST_R, STAND_R
        st = GameState(Match.from_branch(rid))
        if not st.hall: json.dump({"rid": rid, "error": "no hall"}, open(P_OUT, "w")); return rid, "no hall"
        M = moments.Moments(st, Scoreboard(st)); m, over, T = M.m, M.over, M.T
        AL = M.AL

        def main_fight(t):
            t = int(t) - int(t) % 2
            if t < 0 or t > T: return None
            mains = {tm: {a for a in M.main_team(tm, t) if AL[a][t]} for tm in st.teams}
            if not all(mains.values()): return None
            fs = [g for g in M.fights(t) if g["n"][1] and g["n"][2] and all(len(g["ids"][tm] & mains[tm]) * 2 >= len(mains[tm]) for tm in st.teams)]
            return max(fs, key=lambda g: g["n"][1] + g["n"][2]) if fs else None

        RES = set(features.RES_RECHARGE) | {features.RES_SIGNET}
        casts = []
        by = {a: [] for a in m.PL}
        for e in m.o["ev"]:
            if e[2] in by and e[1] in ("cs", "cf", "cx", "ir"): by[e[2]].append(e)
        for a, L in by.items():
            for i, e in enumerate(L):
                if e[1] != "cs" or e[4] not in RES or e[3] is None: continue
                nx = next((x for x in L[i + 1:] if x[0] - e[0] <= 100 and x[1] != "cs"), None)
                casts.append((e[0] / 10, a, e[3], e[4], bool(nx and nx[1] == "cf")))
        bm = {a: monk_kind(m, a) == "backline" for a in m.PL}
        foot = features.footmen(m)
        npc = {tm: sorted(t for a, v in st.geo.npcs.items() if v["team"] == tm and v.get("pit") and v["kind"] != "guild_lord" for t in [st.npc_dead.get(a)] if t is not None) for tm in st.teams}
        footd = {tm: sorted(t for _, t in foot.get(tm, []) if t is not None) for tm in st.teams}
        spawn = M.spawn

        def place(tm, t):
            if t < 0 or t > T: return None, 0, None
            g = [a for a in M.MAIN[tm][t] if AL[a][t]]
            c = M.centre(g, t)
            return M.where(g, t, tm), len(g), (None if c is None or tm not in spawn else round(d(c, spawn[tm])))

        def mor(tm, t): return round(sum(st.morale(a, min(t, over)) for a in st.players[tm]), 1)
        D = []
        for tm in st.teams:
            for a in st.players[tm]:
                if not bm[a]: continue
                for td in st.death_times.get(a, ()):
                    if td >= over: continue
                    ti = int(td)
                    inmf = False
                    for back in (0, 2, 4):
                        g = main_fight(td - 1 - back)
                        if g is not None and a in g["ids"][tm]: inmf = True; break
                    nr = float(st.next_res(td))
                    dead = next((u for u in range(ti, ti + 9) if not st.alive(a, u)), None)
                    up = None if dead is None else next((u for u in range(dead, int(min(over, st.next_res(td + 3) + 30)) + 1) if st.alive(a, u)), None)
                    body = M.P[a][min(ti, T)] if ti <= T else None
                    ready = []
                    for b in st.players[tm]:
                        if b == a or not st.alive(b, td) or not features._res_ready(M.sb, b, td): continue
                        pb = M.P[b][min(ti, T)]
                        ready.append({"role": m.roles[b], "dist": None if (pb is None or body is None) else round(d(pb, body))})
                    cs = [{"t": c[0], "by": m.roles[c[1]], "skill": c[3], "fin": c[4]} for c in casts if c[2] == a and td < c[0] < nr + 1 and m.team(c[1]) == tm]
                    track = []
                    for u in range(ti - 4, ti + TRACK + 1):
                        p1, n1, sp = place(tm, u); p2, n2, _ = place(3 - tm, u)
                        track.append([u, p1, n1, sp, p2, n2])
                    # the fixed group: the main group a second before the death, less him; each second only those of it alive and not dead since
                    G0 = [b for b in (M.MAIN[tm][ti - 1] if 0 < ti <= T + 1 else ()) if b != a and AL[b][max(ti - 1, 0)]]
                    fixed = []
                    for u in range(ti - 1, ti + TRACK + 1):
                        if u > T: break
                        g = [b for b in G0 if AL[b][u] and not any(td < x <= u for x in st.death_times.get(b, ()))]
                        c = M.centre(g, u)
                        fixed.append([u, M.where(g, u, tm) if g else "nobody", len(g), None if c is None or tm not in spawn else round(d(c, spawn[tm]))])
                    carr = []
                    for c in st.carries:
                        if c["s"] <= td <= c["e"]:
                            pc = st.pos(c["a"], td)[0]
                            carr.append({"tm": m.team(c["a"]), "role": m.roles[c["a"]], "dstand": None if pc is None else round(d(pc, st.geo.stand)), "s": c["s"], "e": c["e"]})
                    own_o = sum(1 for b in st.players[tm] if b != a and st.alive(b, td))
                    foe_m = [b for b in st.players[3 - tm] if bm[b]]
                    D.append({"tm": tm, "tag": m.tag[tm], "a": a, "role": m.roles[a], "t": round(float(td), 1), "inmf": inmf,
                              "own_others": own_o, "foe_alive": sum(1 for b in st.players[3 - tm] if st.alive(b, td)),
                              "foe_monks": len(foe_m), "foe_monks_alive": sum(1 for b in foe_m if st.alive(b, td)),
                              "res_at": nr, "up": up, "casts": cs, "ready": ready, "track": track, "fixed": fixed, "g0": len(G0), "carriers": carr,
                              "stand": st.stand_owner(td), "stand30": st.stand_owner(td + 30),
                              "mor": {str(k): [mor(tm, ti + k), mor(3 - tm, ti + k)] for k in (0, 60, 90, 180)}})
        caps = [[float(ct), int(w)] for ct, w in st.caps]
        json.dump({"rid": rid, "over": over, "deaths": D, "npc": {str(k): v for k, v in npc.items()}, "foot": {str(k): v for k, v in footd.items()},
                   "caps": caps, "stand_xy": list(st.geo.stand)}, open(P_OUT, "w"))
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
