"""C31: C31: every enemy attack begun (at) and skill begun (cs) aimed at a player: {target: [tenths]}. python c31_tg_ex.py OUTDIR IDS.json [workers]"""
import sys, os, json, time, traceback
REPO = r"C:/Users/jhenr/code/gvginfo/.claude/worktrees/confident-banach-c27f5d"
ENG = REPO + "/tools/replay_analysis"
def one(args):
    rid, out = args
    P_OUT = os.path.join(out, rid + ".json")
    if os.path.exists(P_OUT): return rid, "had"
    sys.path.insert(0, ENG); os.chdir(ENG)
    try:
        from replaylib import Match
        m = Match.from_branch(rid)
        pl = set(m.PL); tg = {}
        for e in m.o["ev"]:
            if e[1] not in ("at", "cs") or e[0] is None or e[0] < 0 or e[3] not in pl or not isinstance(e[2], int) or e[2] >= len(m.A): continue
            if m.team(e[2]) in (None, m.team(e[3])): continue
            tg.setdefault(str(e[3]), []).append(e[0])
        json.dump({"rid": rid, "tg": {k: sorted(v) for k, v in tg.items()}}, open(P_OUT, "w"))
        return rid, "ok"
    except Exception as e:
        json.dump({"rid": rid, "error": f"{type(e).__name__}: {e}"}, open(P_OUT, "w")); return rid, "error " + str(e)
if __name__ == "__main__":
    import multiprocessing as mp
    OUT, IDS = os.path.abspath(sys.argv[1]), sys.argv[2]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    os.makedirs(OUT, exist_ok=True); ids = json.load(open(IDS)); t0 = time.time(); n = 0
    with mp.Pool(W) as pool:
        for rid, s in pool.imap_unordered(one, [(r, OUT) for r in ids], chunksize=4):
            n += 1
            if s not in ("ok", "had"): print(rid, s, flush=True)
    print(f"done {n} {time.time() - t0:.0f}s", flush=True)
