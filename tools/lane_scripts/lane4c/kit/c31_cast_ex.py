"""C31c job 2: casting.record(m) for every match (the engine's own monk casting efficiency, ENGINE_NOTES 43), kept per backline monk with his team number.
python c31_cast_ex.py OUTDIR IDS.json [workers]"""
import sys, os, json, time, traceback
REPO = r"C:/Users/jhenr/code/gvginfo/.claude/worktrees/confident-banach-c27f5d"
ENG = REPO + "/tools/replay_analysis"
KEEP = ("team", "group", "alive_s", "team_taken_min", "casts", "spent", "apart_casts", "apart_energy", "spent_all", "healed", "over", "prevented", "blocks",
        "useful", "per_energy", "over_share", "cancel_share", "interrupted_share", "spent_min")
def one(args):
    rid, out = args
    P_OUT = os.path.join(out, rid + ".json")
    if os.path.exists(P_OUT): return rid, "had"
    sys.path.insert(0, ENG); os.chdir(ENG)
    try:
        from replaylib import Match
        from casting import record
        m = Match.from_branch(rid)
        R = record(m, rid)["monks"]
        json.dump({"rid": rid, "monks": {str(a): dict({k: r.get(k) for k in KEEP}, tm=m.team(a)) for a, r in R.items()}}, open(P_OUT, "w"))
        return rid, "ok"
    except Exception as e:
        json.dump({"rid": rid, "error": f"{type(e).__name__}: {e}", "tb": traceback.format_exc()[-1500:]}, open(P_OUT, "w")); return rid, "error " + str(e)
if __name__ == "__main__":
    import multiprocessing as mp
    OUT, IDS = os.path.abspath(sys.argv[1]), sys.argv[2]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    os.makedirs(OUT, exist_ok=True); ids = json.load(open(IDS)); t0 = time.time(); n = 0
    with mp.Pool(W) as pool:
        for rid, s in pool.imap_unordered(one, [(r, OUT) for r in ids], chunksize=4):
            n += 1
            if s not in ("ok", "had"): print(rid, s, flush=True)
            if n % 50 == 0: print(n, f"{time.time() - t0:.0f}s", flush=True)
    print(f"done {n} {time.time() - t0:.0f}s", flush=True)
