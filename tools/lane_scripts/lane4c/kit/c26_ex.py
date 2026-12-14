"""C26, H47b (fa18-spec-h47b-h48.md, Job A): out of his monks' reach, counted narrower. Read only; scratch, in the kit.
python c26_ex.py OUTDIR IDS.json [workers] [first n]
C23's extraction (c23_ex.py) cut to what Job A reads, with three bits added. Per match, every second t from 0 to Moments.over - 90, every living player
in a fight (a Moments.fights group with players of both teams), one code a player-second (0 = not in a fight / not alive / out of the range):
  ctx    bits 0-1: 1 main fight (C23's rule), 2 another fight, 3 carrying the flag
  s1     bits 2-3: 0 another backline monk of his team alive within CAST_R; 1 none within CAST_R though one is alive; 2 none alive (C23's S1 / S1n)
  reach  bit 4: two or more of their living damage dealers (R-1036) within their own range of him (C23's S2 rule without the morale part)
  front  bit 5: nearer the centre (mean position) of the other team's living players in his fight than his nearest living backline monk is (0 = behind or
         beside; read only when s1 < 2)
  dband  bits 6-7: his nearest other living backline monk at 0 under 1,250; 1 1,250 to 1,500; 2 1,500 to 2,000; 3 over 2,000 (only when s1 < 2)
Also each team's alive count a second and the players' job (common.line: frontline, midline, backline = backline monk)."""
import sys, os, json, time, traceback, math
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
        from forensics import Forensics
        import moments
        from execution import MELEE_R
        from common import monk_kind, line, CAST_R
        from phases import healer
        st = GameState(Match.from_branch(rid))
        if not st.hall: json.dump({"rid": rid, "error": "no hall"}, open(P_OUT, "w")); return rid, "no hall"
        M = moments.Moments(st, Scoreboard(st)); m = M.m; AL = M.AL; P = M.P
        F = Forensics(rid, m)
        over = M.over; L = max(0, int(over) - 90)
        PL = list(m.PL)
        team = {a: m.team(a) for a in PL}
        bmonk = {a: monk_kind(m, a) == "backline" for a in PL}
        dd = {a: (not healer(m, a)) and m.A[a].get("p") != "Ritualist" for a in PL}
        front = {a: line(m, a) == "frontline" for a in PL}
        dist = lambda p, q: math.hypot(p[0] - q[0], p[1] - q[1])
        def rng(b, t):
            w = F.weapon_set(b, t)
            lab = ((w or {}).get("label") or "").lower()
            if "bow" in lab: return F.bow_range(b, t)
            if front[b]: return MELEE_R
            return CAST_R
        codes = {a: [0] * (L + 1) for a in PL}
        alive_n = {tm: [0] * (L + 1) for tm in st.teams}
        for t in range(L + 1):
            for tm in st.teams: alive_n[tm][t] = sum(1 for a in st.players[tm] if AL[a][t])
            gs = [g for g in M.fights(t) if g["n"][1] and g["n"][2]]
            if not gs: continue
            mains = {tm: {a for a in M.main_team(tm, t) if AL[a][t]} for tm in st.teams}
            mf = None
            if all(mains.values()):
                cand = [g for g in gs if all(len(g["ids"][tm] & mains[tm]) * 2 >= len(mains[tm]) for tm in st.teams)]
                mf = max(cand, key=lambda g: g["n"][1] + g["n"][2]) if cand else None
            live = [a for a in PL if AL[a][t] and P[a][t]]
            ranges = {b: rng(b, t) for b in live if dd[b]}
            for g in gs:
                ids = g["ids"][1] | g["ids"][2]
                ism = g is mf
                cen = {}
                for tm in st.teams:
                    pts = [P[b][t] for b in g["ids"][tm] if AL[b][t] and P[b][t]]
                    cen[tm] = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)) if pts else None
                for a in ids:
                    if not AL[a][t] or not P[a][t]: continue
                    ctx = 3 if M.carrying(a, t) else 1 if ism else 2
                    tm = team[a]
                    others = [h for h in st.players[tm] if h != a and bmonk[h] and AL[h][t] and P[h][t]]
                    fr = 0; db = 0
                    if not others: s1 = 2
                    else:
                        dn, hn = min((dist(P[a][t], P[h][t]), h) for h in others)
                        s1 = 0 if dn <= CAST_R else 1
                        db = 0 if dn <= CAST_R else 1 if dn <= 1500 else 2 if dn <= 2000 else 3
                        c = cen[3 - tm]
                        if c is not None: fr = int(dist(P[a][t], c) < dist(P[hn][t], c))
                    inr = sum(1 for b in live if team[b] != tm and dd[b] and dist(P[a][t], P[b][t]) <= ranges[b])
                    codes[a][t] = ctx | (s1 << 2) | (int(inr >= 2) << 4) | (fr << 5) | (db << 6)
        json.dump({"rid": rid, "over": over, "L": L, "hall": getattr(st.hall, "name", None) or str(st.hall), "tag": {str(k): v for k, v in m.tag.items()},
                   "players": {str(a): {"tm": team[a], "monk": bmonk[a], "dd": dd[a], "p": m.A[a].get("p"), "line": line(m, a)} for a in PL},
                   "codes": {str(a): v for a, v in codes.items()}, "alive": {str(k): v for k, v in alive_n.items()}}, open(P_OUT, "w"))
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
    print(f"done {n} {time.time() - t0:.0f}s", flush=True)
