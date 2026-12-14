"""H38b (fa16-h38-read.md, section 5; Opus Builder C10): for every death in c4_up_out/ (C4's corrected dead and up seconds), where he stood at
the death's second (int t; he is still alive then by C4's record): carrying the flag (st.carrier in the 3 s before), on a split (a split record of
Moments.attempts, kind "split", holding him, from its t_in - 2 to its t1 + 4), in his team's main group (st.main_group), and the players within
earshot of him (EARSHOT_R = forensics' 1010; alive by C4's record), own and foe; plus the kill attempt of execution.attempts that killed him (a killed
attempt on him whose t + s is within 3 s of the death): its s and the engine's kind (spike = no "hurt"; pressure otherwise). Read only; scratch.
  python c10_ex.py OUTDIR IDS.json [workers]"""
import sys, os, json, time, traceback, math
ENG = r"C:\Users\jhenr\code\gvginfo\.claude\worktrees\confident-banach-c27f5d\tools\replay_analysis"
HERE = os.path.dirname(os.path.abspath(__file__))
EARSHOT_R = 1010


def one(args):
    rid, out = args
    P_OUT = os.path.join(out, rid + ".json")
    if os.path.exists(P_OUT): return rid, "had"
    sys.path.insert(0, ENG); os.chdir(ENG)
    try:
        from replaylib import Match
        from state import GameState
        from scoreboard import Scoreboard
        import moments, execution as EX
        up = json.load(open(os.path.join(os.environ["KIT_TMP"], "c4_up_out", rid + ".json")))
        st = GameState(Match.from_branch(rid)); m = st.m
        down = {}
        for d in up["deaths"]: down.setdefault(d["a"], []).append((d["t"], d["up"]))
        def alive(a, u): return not any(t <= u and (w is None or u < w) for t, w in down.get(a, ()))
        splits, A, err = [], [], None
        try:
            M = moments.Moments(st, Scoreboard(st))
            if st.hall: splits = [x for x in M.attempts() if x["kind"] == "split"]
            A = EX.attempts(EX.Exec(M, rid))
        except Exception as e: err = f"{type(e).__name__}: {e}"
        R = []
        for d in up["deaths"]:
            tm, a, t = d["tm"], d["a"], d["t"]; u = int(t)
            p = st.pos(a, u)[0] or st.pos(a, max(u - 1, 0))[0]
            near = {}
            for side, key in ((tm, "own"), (3 - tm, "foe")):
                n = 0
                for b in st.players[side]:
                    if b == a or not alive(b, u): continue
                    q = st.pos(b, u)[0]
                    if p and q and math.dist(p, q) <= EARSHOT_R: n += 1
                near[key] = n if p else None
            carry = any(a in st.carrier(u - k) for k in range(0, 4))
            sp = [x for x in splits if x["tm"] == tm and a in x["ids"] and x["t_in"] - 2 <= t <= x["t1"] + 4]
            kill = [r for r in A if r["id"] == a and r["killed"] and abs(r["t"] + (r["s"] or 0) - t) <= 3]
            k = min(kill, key=lambda r: abs(r["t"] + (r["s"] or 0) - t)) if kill else None
            R.append({"tm": tm, "a": a, "t": t, "carry": carry, "split": bool(sp), "split_solo": bool(sp) and all(x.get("solo") for x in sp),
                      "left_behind": any(x.get("left_behind") for x in sp), "main": a in st.main_group(tm, u), "own_near": near["own"], "foe_near": near["foe"],
                      "kill": None if k is None else {"s": k["s"], "spike": k.get("hurt") is None}})
        json.dump({"rid": rid, "end": st.end, "hall": bool(st.hall), "err": err, "deaths": R}, open(P_OUT, "w"))
        return rid, "ok" if not err else "ok-partial " + err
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
    with mp.Pool(W) as p:
        for rid, s in p.imap_unordered(one, [(r, OUT) for r in ids], chunksize=1):
            n += 1
            if not s.startswith(("ok", "had")) or s.startswith("ok-partial") or n % 50 == 0: print(n, rid, s, f"{time.time() - t0:.0f}s", flush=True)
    print("done", n, f"{time.time() - t0:.0f}s")
