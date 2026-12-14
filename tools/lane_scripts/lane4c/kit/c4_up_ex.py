"""Corrected "stands again" second for every death (Opus Builder C4, after the R-707 check, results/c4_d3_check.txt). The death record ('dt') comes
1 to 2 s before the track shows him dead, so st.alive reads him alive just after his death; j0c_out's "up" (the first alive second after the death)
takes that lag for a stand-up on 14% of deaths. Here: dead = the first second within 8 s of the death the track shows him not alive; up = the first
alive second after that (to the base res plus 30 s); none where he is never seen up. Scratch.  python c4_up_ex.py OUTDIR IDS.json [workers]"""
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
        st = GameState(Match.from_branch(rid)); m = st.m
        T = int(st.end) if getattr(st, "end", None) else None
        D = []
        for tm in st.teams:
            for a in st.players[tm]:
                for td in st.death_times.get(a, ()):
                    end = int(st.next_res(td + 3)) + 30          # a death in the last seconds before a base res is raised at the next one
                    dead = next((u for u in range(int(td), int(td) + 9) if not st.alive(a, u)), None)
                    up = None if dead is None else next((u for u in range(dead, end + 1) if st.alive(a, u)), None)
                    D.append({"tm": tm, "tag": m.tag[tm], "a": a, "t": float(td), "dead": dead, "up": up})
        json.dump({"rid": rid, "deaths": D}, open(P_OUT, "w"))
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
    t0 = time.time(); n = 0
    with mp.Pool(W) as pool:
        for rid, s in pool.imap_unordered(one, [(r, OUT) for r in ids], chunksize=1):
            n += 1
            if s not in ("ok", "had"): print(rid, s, flush=True)
            if n % 200 == 0: print(n, f"{time.time() - t0:.0f}s", flush=True)
    print(f"done {n} {time.time() - t0:.0f}s", flush=True)
