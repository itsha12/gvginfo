"""T1 (power running): per match, the engine's flag rows (jobs._flag_rows: set-off 'off', double run) and, at every capture, the flag
lead as the engine's tally in flags (Moments.lead_value, R-408; cap=True at the capture second) and the scoreboard's seconds (as C34), at
+0, +40, +120, +240 s. Kit engine (flagcount, b4d882f6). Read only; scratch.  python t1_ex.py OUTDIR IDS.json [workers] [first n]"""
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
        import moments, jobs
        st = GameState(Match.from_branch(rid))
        if not st.hall: json.dump({"rid": rid, "error": "no hall"}, open(P_OUT, "w")); return rid, "no hall"
        sb = Scoreboard(st)
        M = moments.Moments(st, sb); m, over = M.m, M.over
        C = []
        for ct, who in st.caps:
            if ct >= over: continue
            row = {"t": float(ct), "tm": who, "tally": {}, "sec": {}}
            for dt in (0, 40, 120, 240):
                u = int(ct) + dt
                if u >= over: continue
                row["tally"][str(dt)] = {str(tm): M.lead_value(tm, u, cap=(dt == 0)) for tm in st.teams}
                b = sb.at(u)
                row["sec"][str(dt)] = {str(tm): b[m.tag[tm]]["flag_lead"] for tm in st.teams}
            C.append(row)
        F = []
        for f in jobs._flag_rows(M):
            F.append({k: v for k, v in f.items() if isinstance(v, (int, float, str, bool)) or v is None})
        json.dump({"rid": rid, "over": over, "caps": C, "flags": F, "tags": {str(k): v for k, v in m.tag.items()}}, open(P_OUT, "w"))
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
