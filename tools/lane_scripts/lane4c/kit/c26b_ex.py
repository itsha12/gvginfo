"""C26, H48 (fa18-spec-h47b-h48.md, Job B): offence hindered, counted on time. Read only; scratch, in the kit.
python c26b_ex.py OUTDIR IDS.json [workers] [first n]
Adds to C21's c21_out (hindrances, removal casts with a target, carried removal, players) and C23's c23_out (main fight a second) what H48 needs:
- inr: per damage dealer (R-1036: not phases.healer, not a Ritualist), every second 0..Moments.over-90: 1 if alive and within range of a living enemy
  player (C21's rule: frontline 300, others CAST_R; Forensics.alive / Forensics.dist at the second);
- big: per player, every hit of 60 or more (the 'dm' event, as execution.attempts reads a big hit) on a player of the other team: [t, target];
- notgt: every cast of a removal skill (C21's list: removes conditions or hexes, on ally or self) with no target recorded: [t, caster, name, removes, outcome]
  (instant removal the record cannot place on a player: how much H48's R could miss)."""
import sys, os, json, time, traceback
ENG = r"C:\Users\jhenr\code\gvginfo\.claude\worktrees\confident-banach-c27f5d\tools\replay_analysis"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
MELEE_R = 300


def one(args):
    rid, out = args
    P_OUT = os.path.join(out, rid + ".json")
    if os.path.exists(P_OUT): return rid, "had"
    from c21_ex import tags
    sys.path.insert(0, ENG); os.chdir(ENG)
    try:
        from replaylib import Match
        from state import GameState
        from scoreboard import Scoreboard
        from forensics import Forensics
        import moments, pressure as PR
        from common import line, CAST_R
        from phases import healer
        HX, SN, RM, SU = tags()
        st = GameState(Match.from_branch(rid))
        if not st.hall: json.dump({"rid": rid, "error": "no hall"}, open(P_OUT, "w")); return rid, "no hall"
        M = moments.Moments(st, Scoreboard(st)); m = M.m
        F = Forensics(rid, m)
        L = max(0, int(M.over) - 90)
        PL = [a for tm in st.teams for a in st.players[tm]]
        team = {a: m.team(a) for a in PL}
        dd = [a for a in PL if not healer(m, a) and m.A[a].get("p") != "Ritualist"]
        inr = {}
        for a in dd:
            r = MELEE_R if line(m, a) == "frontline" else CAST_R
            foes = st.players[3 - team[a]]; row = []
            for t in range(L + 1):
                ok = 0
                if F.alive(a, t):
                    for b in foes:
                        if F.alive(b, t):
                            d_ = F.dist(a, b, t)
                            if d_ is not None and d_ <= r: ok = 1; break
                row.append(ok)
            inr[str(a)] = row
        big = {}
        for e in m.o.get("ev") or []:
            if e[0] is not None and e[1] == "dm" and e[2] in team and e[3] in team and team[e[2]] != team[e[3]] and (e[5] or 0) >= 60:
                big.setdefault(str(e[2]), []).append([round(e[0] / 10, 1), e[3]])
        F.casts(); notgt = []
        for a in PL:
            for c in F._by_agent.get(a, ()):
                if c[1] is None: continue
                nm = PR._base(F.sname(c[1]))
                if nm in RM and c[5] is None: notgt.append([round(c[2], 1), a, nm, RM[nm], c[4]])
        json.dump({"rid": rid, "L": L, "inr": inr, "big": big, "notgt": notgt}, open(P_OUT, "w"))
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
