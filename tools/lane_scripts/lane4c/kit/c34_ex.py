"""C34 (fa22-batch-read.md, Part 2 C): at every capture of a match (st.caps), the scoreboard's flag lead of each team (Scoreboard.at(t)[tag]
["flag_lead"], never who holds the stand) at the capture second and +40, +120, +240 s; the hall's map id; each team's living players in the other
team's base or pit (Moments.zone in moments.THEIRS) at the capture second. Read only; scratch.
  python c34_ex.py OUTDIR IDS.json [workers] [first n]"""
import sys, os, json, time, traceback
ENG = r"C:\Users\jhenr\code\gvginfo\.claude\worktrees\confident-banach-c27f5d\tools\replay_analysis"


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
        st = GameState(Match.from_branch(rid))
        if not st.hall: json.dump({"rid": rid, "error": "no hall"}, open(P_OUT, "w")); return rid, "no hall"
        sb = Scoreboard(st)
        M = moments.Moments(st, sb); m, over = M.m, M.over
        C = []
        for ct, who in st.caps:
            if ct >= over: continue
            row = {"t": float(ct), "tm": who, "lead": {}, "away": {}}
            for dt in (0, 40, 120, 240):
                u = int(ct) + dt
                if u >= over: continue
                b = sb.at(u)
                row["lead"][str(dt)] = {str(tm): b[m.tag[tm]]["flag_lead"] for tm in st.teams}
            u = int(ct)
            for tm in st.teams:
                row["away"][str(tm)] = len([a for a in st.players[tm] if st.alive(a, u) and M.zone(a, u) in moments.THEIRS])
            C.append(row)
        json.dump({"rid": rid, "over": over, "map": st.geo.map_id, "caps": C}, open(P_OUT, "w"))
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
