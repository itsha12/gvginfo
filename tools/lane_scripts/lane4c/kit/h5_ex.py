"""H5: for every run of h4_out, the runner's morale at the second he leaves, whether he is a backline monk, and the team's usual flagger with his morale
and whether he was alive then. Scratch.  python h5_ex.py OUTDIR IDS.json [workers]"""
import sys, os, json, time, traceback
ENG = r"C:\Users\jhenr\code\gvginfo\.claude\worktrees\confident-banach-c27f5d\tools\replay_analysis"
H4 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "h4_out")


def one(args):
    rid, out = args
    P_OUT = os.path.join(out, rid + ".json")
    if os.path.exists(P_OUT): return rid, "had"
    sys.path.insert(0, ENG); os.chdir(ENG)
    try:
        from replaylib import Match
        from state import GameState
        from common import monk_kind
        d = json.load(open(os.path.join(H4, rid + ".json")))
        if "error" in d: json.dump({"rid": rid, "error": "h4: " + d["error"]}, open(P_OUT, "w")); return rid, "h4 error"
        st = GameState(Match.from_branch(rid)); m = st.m
        carried = {}
        for c in st.carries: carried[c["a"]] = carried.get(c["a"], 0) + max(0.0, (c["e"] or c["s"]) - c["s"])
        top = {tm: max(st.players[tm], key=lambda a: carried.get(a, 0)) for tm in st.teams}
        R = []
        for i, r in enumerate(d["runs"]):
            a, t, tm = r["runner"], r["leave"], r["tm"]
            u = top[tm]
            R.append({"i": i, "morale": float(st.morale(a, max(0, t))), "monk": monk_kind(m, a), "top": u == a, "top_role": m.roles[u],
                      "top_morale": float(st.morale(u, max(0, t))), "top_alive": bool(st.alive(u, t))})
        json.dump({"rid": rid, "runs": R}, open(P_OUT, "w"))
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
    print(f"done {n} {time.time() - t0:.0f}s", flush=True)
