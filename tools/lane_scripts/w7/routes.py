"""Lane W7 (the route of a run): every carry of a flag, second by second, with the runner's distance to the other team.
Writes routes.json {rid: {"T", "tags", "carries": [...]}} or {rid: {"error": ...}} (R-460). Reads only; no engine file.

Per carry (replaylib's carries: pickup to cap or drop; a re-pickup by the same living player with nobody between is one carry):
  team, tag, role, s, e (seconds), how (flagstand_captured | flag_dropped), died (a drop with the runner dead 1 to 3 s after it), alive_e (alive at e-1 .. e+3),
  per second u from ceil(s) to floor(e) while the runner is alive and seen, a row
     [u, place kind, place side (A/B/None), own side (A/B), d_main, d_big, d_any2, d_one, n_main, d_own, n_own]
     d_main = nearest member of the other team's main team (Moments.main_team, R-335);
     d_big  = nearest member of its largest group (GameState.main_group);
     d_any2 = nearest member of any of its groups of two or more living players;
     d_one  = nearest living player of the other team;   n_main = living players in its main team;
     d_own  = nearest member of the runner's own main team, the runner left out;  n_own = its living players, the runner left out.
  at the pickup: alive each side, the other team's main team's place kinds, its size.
Distances in game units (CAST_R = 1250 in common.py). Labels are made afterwards (count.py), not here."""
import json, math, os, sys, time
from replaylib import Match
from state import GameState
import moments

def near(p, pts):
    pts = [q for q in pts if q]
    return round(min(math.dist(p, q) for q in pts)) if pts else None

ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
out, t0 = {}, time.time()
for rid in ids:
    try:
        m = Match.from_branch(rid); st = GameState(m); M = moments.Moments(st)
        T = M.T
        alive = lambda a, u: 0 <= u <= T and M.AL[a][u] and M.P[a][u]
        rows = []
        for c in st.carries:
            a = c["a"]; tm = m.team(a)
            if not tm: continue
            op = 3 - tm
            s, e = int(math.ceil(c["s"])), min(int(c["e"]), T)
            path = []
            for u in range(s, e + 1):
                if not alive(a, u): continue
                p = M.P[a][u]
                live = [b for b in st.players[op] if alive(b, u)]
                mt = [b for b in M.main_team(op, u) if alive(b, u)]
                big = [b for b in st.main_group(op, u) if alive(b, u)]
                g2 = [b for g in st.groups(op, u) if len(g) >= 2 for b in g if alive(b, u)]
                own = [b for b in M.main_team(tm, u) if b != a and alive(b, u)]
                k, sd = M.place_at(a, u)
                path.append([u, k, sd, st.side.get(tm), near(p, [M.P[b][u] for b in mt]), near(p, [M.P[b][u] for b in big]),
                             near(p, [M.P[b][u] for b in g2]), near(p, [M.P[b][u] for b in live]), len(mt),
                             near(p, [M.P[b][u] for b in own]), len(own)])
            u0 = min(max(s, 0), T)
            mt0 = [b for b in M.main_team(op, u0) if alive(b, u0)]
            rows.append({"team": tm, "tag": m.tag.get(tm), "role": m.roles.get(a), "a": a, "s": round(c["s"], 1), "e": round(c["e"], 1),
                         "how": c.get("how"), "died": c.get("how") == "flag_dropped" and any(0 <= int(c["e"]) + k <= T and not M.AL[a][int(c["e"]) + k] for k in (1, 2, 3)),
                         "alive_e": [bool(0 <= int(c["e"]) + k <= T and M.AL[a][int(c["e"]) + k]) for k in range(-1, 4)],
                         "alive0": {str(x): sum(1 for b in st.players[x] if alive(b, u0)) for x in (1, 2)},
                         "main0": sorted({M.place_at(b, u0)[0] for b in mt0}), "nmain0": len(mt0), "path": path})
        out[rid] = {"T": T, "over": M.over, "tags": {"1": m.tag.get(1), "2": m.tag.get(2)}, "carries": rows}
    except Exception as ex:
        out[rid] = {"error": f"{type(ex).__name__}: {ex}"}
    print(os.environ.get("LANE_PART"), rid, round(time.time() - t0), flush=True)
json.dump(out, open(os.path.join(sys.argv[2], "routes.json"), "w"))
