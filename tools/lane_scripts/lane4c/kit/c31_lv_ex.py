"""C31b job 3 (fa20-batch-read.md, Decision 4, C31.3): each team's main group place every second, the whole match. Read only; scratch.
python c31_lv_ex.py OUTDIR IDS.json [workers]
Per match: over, T, tags, and tr = {team: [[t, place, size], ...]} for t = 0..min(T, over), place = Moments.where of the team's living main group
(Moments.MAIN), as C28's track."""
import sys, os, json, time, traceback
ENG = r"C:/Users/jhenr/code/gvginfo/.claude/worktrees/confident-banach-c27f5d/tools/replay_analysis"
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
        M = moments.Moments(st, Scoreboard(st)); m, over, T = M.m, M.over, M.T
        AL = M.AL; tr = {}
        for tm in st.teams:
            L = []
            for u in range(0, int(min(T, over)) + 1):
                g = [a for a in M.MAIN[tm][u] if AL[a][u]]
                L.append([u, M.where(g, u, tm), len(g)])
            tr[str(tm)] = L
        json.dump({"rid": rid, "over": over, "T": T, "tags": {str(k): v for k, v in m.tag.items()}, "tr": tr}, open(P_OUT, "w"))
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
