"""C31 (fa19-batch-3-read.md, Part 2 E): H60 extractor. Read only; scratch.
python c31_ex.py OUTDIR IDS.json [workers] [first n]
Per match:
- deaths: execution.deaths (engine's own account; none at or after Moments.over): t, tm, id, monk, kind = spike (killed spike record, hurt None),
  burst (killed spike record with hurt set, R-780), pressure (no spike record, kept in danger: the pressure attempt, R-741/R-749), none (fallback);
- mf: every 2 s, the main fight (ud_ex/c28 rule: the largest group of Moments.fights holding at least half of each team's living main team) or None,
  with each team's players in it and alive;
- heals: every heal event (`hl`) landed by a backline monk on a player from 0:00: [t, monk, target, amount, overheal], overheal = amount less the target's
  missing health just before (last health sample, plus hits since, less heals since); None where his health is not read;
- prots: every enchantment window (summary effects, family e) a backline monk put on a player with a Protection Prayers enchantment or the named prots:
  [start, end, monk, target, skill, hit (enemy player and NPC damage on him in the window), degen, close reason];
- casts: every backline monk cast started from 0:00: [t0, monk, skill, kind heal/prot/other, cost, outcome]."""
import sys, os, json, time, traceback, collections, bisect
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = r"C:/Users/jhenr/code/gvginfo/.claude/worktrees/confident-banach-c27f5d"
ENG = REPO + "/tools/replay_analysis"


def one(args):
    rid, out = args
    P_OUT = os.path.join(out, rid + ".json")
    if os.path.exists(P_OUT): return rid, "had"
    exec(open(os.path.join(HERE, "c31lib.py"), encoding="utf-8").read(), globals())
    sys.path.insert(0, ENG); os.chdir(ENG)
    try:
        from replaylib import Match
        from state import GameState
        from scoreboard import Scoreboard
        from common import backline_monk
        import moments, execution as EX, casting
        st = GameState(Match.from_branch(rid))
        if not st.hall: json.dump({"rid": rid, "error": "no hall"}, open(P_OUT, "w")); return rid, "no hall"
        M = moments.Moments(st, Scoreboard(st)); m, over, T = M.m, M.over, M.T
        AL = M.AL
        E = EX.Exec(M, rid); A = EX.attempts(E); P = EX.pressure(E, A); D = EX.deaths(E, A, P)
        F = E.F
        monks = [a for a in m.PL if backline_monk(m, a)]
        deaths = []
        for d in D:
            k = ("spike" if d.get("hurt") is None else "burst") if d.get("spike") else ("pressure" if d.get("kept") else "none")
            deaths.append([d["t"], d["tm"], d["id"], d["id"] in monks, k])

        def main_fight(t):
            mains = {tm: {a for a in M.main_team(tm, t) if AL[a][t]} for tm in st.teams}
            if not all(mains.values()): return None
            fs = [g for g in M.fights(t) if g["n"][1] and g["n"][2] and all(len(g["ids"][tm] & mains[tm]) * 2 >= len(mains[tm]) for tm in st.teams)]
            return max(fs, key=lambda g: g["n"][1] + g["n"][2]) if fs else None
        mf = []
        for t in range(0, int(min(T, over)) + 1, 2):
            g = main_fight(t)
            alive = [sum(1 for a in st.players[tm] if AL[a][t]) for tm in (1, 2)]
            mon = [[a for a in monks if m.team(a) == tm and AL[a][t] and (g is not None and a in g["ids"][tm])] for tm in (1, 2)]
            mf.append([t, None if g is None else [len(g["ids"][1]), len(g["ids"][2])], alive, mon])
        dmg = collections.defaultdict(list); allhl = collections.defaultdict(list)
        for e in m.o["ev"]:
            if e[0] is None: continue
            if e[1] == "dm" and isinstance(e[5], (int, float)): dmg[e[3]].append((e[0] / 10, e[5]))
            if e[1] == "hl" and isinstance(e[5], (int, float)): allhl[e[3]].append((e[0] / 10, e[5], e[2]))
        for b in allhl: allhl[b].sort()

        def missing(b, t):
            i = F.sample(b, t - 0.05)
            if i is None: return None
            ts0 = F._track(b)[0][i]
            h = F.health(b, ts0); mx = F.max_health(b, ts0)
            if h is None or mx is None: return None
            dd = sum(n for u, n in dmg.get(b, ()) if ts0 < u < t)
            gg = sum(n for u, n, _ in allhl.get(b, ()) if ts0 < u < t - 0.01)
            return max(0.0, min(mx, mx - h + dd - gg))
        heals = []
        mset = set(monks)
        for b, v in allhl.items():
            if b not in m.PL: continue
            for t, n, a in v:
                if a not in mset or t < 0: continue
                ms = missing(b, t)
                heals.append([round(t, 1), a, b, round(n), None if ms is None else round(max(0, n - ms))])
        heals.sort()
        prots = []
        for e in m.o.get("effects", []):
            if e[2] != "e" or e[0] is None or e[4] not in mset or e[5] not in m.PL or e[0] < 0: continue
            if classify(e[3], m.sk(e[3])) != "prot": continue
            s = e[0] / 10; en = (e[1] / 10) if e[1] is not None else None
            tk = None
            if en is not None:
                tk, _ = F.taken(e[5], s, en)
            prots.append([round(s, 1), None if en is None else round(en, 1), e[4], e[5], base(m.sk(e[3])),
                          None if tk is None else round(tk["hit"] + tk["npc"]), None if tk is None else round(tk["degen"]), e[6]])
        prots.sort()
        casts = []
        for x in F.casts():
            a, sid, t0, t1, end, tg = x
            if a not in mset or t0 < 0: continue
            casts.append([round(t0, 1), a, base(m.sk(sid)), classify(sid, m.sk(sid)) or "other", casting._cost(sid, m.sk(sid)), end, tg])
        json.dump({"rid": rid, "over": over, "T": T, "tags": {str(k): v for k, v in m.tag.items()}, "monks": {str(a): [m.team(a), m.roles[a]] for a in monks},
                   "deaths": deaths, "mf": mf, "heals": heals, "prots": prots, "casts": casts}, open(P_OUT, "w"))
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
