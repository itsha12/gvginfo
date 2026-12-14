"""H4 of fa11-spec-hypotheses.md: every flag run (a life from a pickup at the spawn, at the second its carrier leaves the base), and the
seconds a team is two or more down, stuck in its base, with its flag at the spawn. Scratch.  python h4_ex.py OUTDIR IDS.json [workers] [first n]"""
import sys, os, json, time, traceback, math
ENG = r"C:\Users\jhenr\code\gvginfo\.claude\worktrees\confident-banach-c27f5d\tools\replay_analysis"


def seg_dist(p, u, v):
    ux, uy = v[0] - u[0], v[1] - u[1]; L = ux * ux + uy * uy
    k = 0 if L == 0 else max(0, min(1, ((p[0] - u[0]) * ux + (p[1] - u[1]) * uy) / L))
    return math.hypot(p[0] - u[0] - k * ux, p[1] - u[1] - k * uy)


def one(args):
    rid, out = args
    P_OUT = os.path.join(out, rid + ".json")
    if os.path.exists(P_OUT): return rid, "had"
    sys.path.insert(0, ENG); os.chdir(ENG)
    try:
        from replaylib import Match
        from state import GameState
        from scoreboard import Scoreboard
        import moments, features
        from common import CARRY_SPEED, CAST_R
        st = GameState(Match.from_branch(rid))
        if not st.hall: json.dump({"rid": rid, "error": "no hall"}, open(P_OUT, "w")); return rid, "no hall"
        M = moments.Moments(st, Scoreboard(st)); m, over = M.m, M.over
        hall = M.hall
        routes = {tm: [r for r in hall.routes if r["type"] == "Flag run" and r["side"] == st.side.get(tm)] for tm in st.teams}
        alive = lambda tm, t: sum(1 for a in st.players[tm] if st.alive(a, t))
        def on_route(tm, t):
            """More than half of the enemy's living main group within a spell range of a drawn flag run of tm's side."""
            rs = routes[tm]
            if not rs: return None
            g = [a for a in st.main_group(3 - tm, t) if st.alive(a, t)]
            if not g: return False
            n = 0
            for a in g:
                p = st.pos(a, t)[0]
                if p and min(seg_dist(p, u, v) for r in rs for u, v in zip(r["pts"], r["pts"][1:])) <= CAST_R: n += 1
            return n * 2 > len(g)
        lives = M.flag_lives()
        deaths = {tm: sorted(td for a in st.players[tm] for td in st.death_times.get(a, ()) if td < over) for tm in st.teams}
        R = []
        for L in lives:
            tm = L["team"]
            ser = [c for c in L["carries"] if c[0] in L.get("serious", {c[0] for c in L["carries"]})]
            leave = None
            for a, s, e in ser:
                e2 = min(int(e if e is not None else over), int(over))
                for t in range(int(s), e2 + 1):
                    if M.zone(a, t) not in moments.HOME and t < len(M.P[a]) and M.P[a][t] and moments.d(M.P[a][t], M.spawn[tm]) >= moments.SPAWN_R:
                        leave = (a, t); break
                if leave: break
            if not leave: continue
            a, t = leave
            if t >= over: continue
            R.append({"tm": tm, "team": m.tag[tm], "start": L["start"], "leave": t, "runner": a, "role": m.roles[a], "end": L["end"], "how": L["how"],
                      "runner_deaths": [x for x in st.death_times.get(a, ()) if t <= x < over], "own_alive": alive(tm, t), "foe_alive": alive(3 - tm, t),
                      "fight_base": features._fight_base(M.sb, tm, t), "through": on_route(tm, t),
                      "run_s": round(min(r["walked"] for r in routes[tm]) / CARRY_SPEED, 1) if routes[tm] else None,
                      "carriers": sorted({c[0] for c in L["carries"]})})
        # the same spot with nobody running: every 2 s, the team two or more down, stuck in its base, its flag at the spawn (no life of it going)
        spans = {tm: [(L["start"], L["end"] if L["end"] is not None else over) for L in lives if L["team"] == tm] for tm in st.teams}
        spots = []
        for tm in st.teams:
            for t in range(0, int(over), 2):
                if any(s <= t <= e for s, e in spans[tm]): continue
                if alive(3 - tm, t) - alive(tm, t) < 2: continue
                if features._fight_base(M.sb, tm, t) != -1: continue
                spots.append({"tm": tm, "team": m.tag[tm], "t": t, "own_alive": alive(tm, t), "foe_alive": alive(3 - tm, t),
                              "next_start": min((s for s, _ in spans[tm] if s >= t), default=None)})
        json.dump({"rid": rid, "over": over, "runs": R, "spots": spots, "deaths": {str(k): v for k, v in deaths.items()}, "tags": {str(k): m.tag[k] for k in st.teams}},
                  open(P_OUT, "w"))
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
