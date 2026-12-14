"""C31b job 1 (fa20-batch-read.md, Decision 4, C31.1): equal-danger context for every backline-monk heal event and prot window.
python c31_eq_ex.py OUTDIR IDS.json [workers]
Per match, in the same order as c31_out's heals and prots (same keys so they join):
- heals: [t, monk, target, frac before (target's health share just before, None unread), low mate (lowest health share of a team-mate of the target at the
  main fight, the target left out, None if none read or no main fight), mate under 50 count]
- prots: [start, monk, target, n mates at the main fight with an enemy attack or skill begun on them in the 2 s up to the start and no prot up on them at the start]
Main fight: the c28/ud_ex rule at the 2 s sample at or before t. Prot up: any Protection Prayers enchantment or named prot (c31lib.classify), any caster."""
import sys, os, json, time, traceback, collections, bisect
REPO = r"C:/Users/jhenr/code/gvginfo/.claude/worktrees/confident-banach-c27f5d"
ENG = REPO + "/tools/replay_analysis"
LIB = r"C:/Users/jhenr/AppData/Local/Temp/claude/s/466174684534/scratchpad/kit/c31/c31lib.py"
def one(args):
    rid, out = args
    P_OUT = os.path.join(out, rid + ".json")
    if os.path.exists(P_OUT): return rid, "had"
    exec(open(LIB, encoding="utf-8").read(), globals())
    sys.path.insert(0, ENG); os.chdir(ENG)
    try:
        from replaylib import Match
        from state import GameState
        from scoreboard import Scoreboard
        from common import backline_monk
        import moments, execution as EX
        st = GameState(Match.from_branch(rid))
        if not st.hall: json.dump({"rid": rid, "error": "no hall"}, open(P_OUT, "w")); return rid, "no hall"
        M = moments.Moments(st, Scoreboard(st)); m, over, T = M.m, M.over, M.T
        AL = M.AL
        E = EX.Exec(M, rid); F = E.F
        monks = set(a for a in m.PL if backline_monk(m, a))
        MF = {}
        for t in range(0, int(min(T, over)) + 1, 2):
            mains = {tm: {a for a in M.main_team(tm, t) if AL[a][t]} for tm in st.teams}
            g = None
            if all(mains.values()):
                fs = [g_ for g_ in M.fights(t) if g_["n"][1] and g_["n"][2] and all(len(g_["ids"][tm] & mains[tm]) * 2 >= len(mains[tm]) for tm in st.teams)]
                g = max(fs, key=lambda g_: g_["n"][1] + g_["n"][2]) if fs else None
            MF[t] = None if g is None else {tm: set(g["ids"][tm]) for tm in (1, 2)}
        def mfat(t):
            k = int(t) - int(t) % 2
            return MF.get(k)
        dmg = collections.defaultdict(list); allhl = collections.defaultdict(list); aim = collections.defaultdict(list)
        pl = set(m.PL)
        for e in m.o["ev"]:
            if e[0] is None: continue
            if e[1] == "dm" and isinstance(e[5], (int, float)): dmg[e[3]].append((e[0] / 10, e[5]))
            if e[1] == "hl" and isinstance(e[5], (int, float)): allhl[e[3]].append((e[0] / 10, e[5], e[2]))
            if e[1] in ("at", "cs") and e[0] >= 0 and e[3] in pl and isinstance(e[2], int) and e[2] < len(m.A) and m.team(e[2]) not in (None, m.team(e[3])):
                aim[e[3]].append(e[0] / 10)
        for D_ in (dmg, allhl, aim):
            for b in D_: D_[b].sort()
        dkeys = {b: [x[0] for x in v] for b, v in dmg.items()}; hkeys = {b: [x[0] for x in v] for b, v in allhl.items()}
        def frac(b, t):
            i = F.sample(b, t - 0.05)
            if i is None: return None
            ts0 = F._track(b)[0][i]
            h = F.health(b, ts0); mx = F.max_health(b, ts0)
            if h is None or not mx: return None
            L = dmg.get(b, ()); K = dkeys.get(b, [])
            dd = sum(n for u, n in L[bisect.bisect_right(K, ts0):bisect.bisect_left(K, t)])
            L2 = allhl.get(b, ()); K2 = hkeys.get(b, [])
            gg = sum(n for u, n, _ in L2[bisect.bisect_right(K2, ts0):bisect.bisect_left(K2, t - 0.01)])
            ms = max(0.0, min(mx, mx - h + dd - gg))
            return 1 - ms / mx
        up = collections.defaultdict(list)
        for e in m.o.get("effects", []):
            if e[2] != "e" or e[0] is None or e[5] not in pl: continue
            if classify(e[3], m.sk(e[3])) != "prot": continue
            up[e[5]].append((e[0] / 10, (e[1] / 10) if e[1] is not None else 1e9))
        def prot_up(b, t): return any(s <= t <= en for s, en in up.get(b, ()))
        heals = []
        for b, v in allhl.items():
            if b not in pl: continue
            for t, n, a in v:
                if a not in monks or t < 0: continue
                fb = frac(b, t)
                g = mfat(t); tm = m.team(b)
                lowm = None; n50 = 0
                if g is not None:
                    for c in g.get(tm, ()):
                        if c == b: continue
                        f = frac(c, t)
                        if f is None: continue
                        lowm = f if lowm is None else min(lowm, f)
                        n50 += f < 0.5
                heals.append([round(t, 1), a, b, None if fb is None else round(fb, 3), None if lowm is None else round(lowm, 3), n50])
        heals.sort()
        prots = []
        for e in m.o.get("effects", []):
            if e[2] != "e" or e[0] is None or e[4] not in monks or e[5] not in pl or e[0] < 0: continue
            if classify(e[3], m.sk(e[3])) != "prot": continue
            s = e[0] / 10; tm = m.team(e[5]); g = mfat(s); n = 0
            if g is not None:
                for c in g.get(tm, ()):
                    if c == e[5]: continue
                    L = aim.get(c, [])
                    i = bisect.bisect_left(L, s - 2)
                    if i < len(L) and L[i] <= s and not prot_up(c, s): n += 1
            prots.append([round(s, 1), e[4], e[5], n])
        prots.sort()
        json.dump({"rid": rid, "heals": heals, "prots": prots}, open(P_OUT, "w"))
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
