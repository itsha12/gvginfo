"""T1, third pass: the engine tally of team 1 every 2 s (Moments.lead_value, R-408; team 2 is its negative) and the stand owner every 2 s.
From the second pass: each team's main group size every 2 s (GameState.main_group) and, one second before every capture, whether each team had a
backup flag near the stand (Scoreboard.at()[tag]["backup_flag"]: holds the stand, its next flag carried or dropped within 2,500 of it).
Kit engine (flagcount, b4d882f6). Read only; scratch.  python t1b_ex.py OUTDIR IDS.json [workers] [first n]"""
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
        st = GameState(Match.from_branch(rid)); m = st.m
        if not st.hall: json.dump({"rid": rid, "error": "no hall"}, open(P_OUT, "w")); return rid, "no hall"
        import moments
        sb = Scoreboard(st)
        M = moments.Moments(st, sb); T = int(M.T)
        lead = [M.lead_value(1, t) for t in range(0, T + 1, 2)]
        own = [st.stand_owner(t)[0] for t in range(0, T + 1, 2)]
        json.dump({"rid": rid, "T": T, "over": M.over, "lead1": lead, "owner": own}, open(P_OUT, "w"))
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
