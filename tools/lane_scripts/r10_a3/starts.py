"""Round 10 builder A3: every split's start, set_out and told second, each member's leaving and the reason his walk back stopped
(Moments._walk_why, on the round 10 item 2b branches), and for the member who sets the start his place, group and enemies every
10 s from his leaving to his first second on it. Writes starts.json {rid: {"tag": ..., "splits": [...]}}."""
import json, os, sys, time
from replaylib import Match
from state import GameState
import moments

ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
out, t0_ = {}, time.time()
for rid in ids:
    try:
        m = Match.from_branch(rid); st = GameState(m); M = moments.Moments(st)
        recs = [x for x in M.attempts() if x["kind"] == "split" and not x.get("left_behind")]
        why = getattr(M, "_walk_why", {})
        sp = []
        for x in recs:
            tm, foe = x["tm"], 3 - x["tm"]
            mem = []
            for y in x["members"]:
                a = next(b for b in st.players[tm] if m.roles[b] == y["role"])
                mem.append({"role": y["role"], "from": y["from"], "left": y.get("left"), "why": why.get((tm, a, y["from"]))})
            lead = min(mem, key=lambda z: (z["left"] if z["left"] is not None else 10**9))
            walk = []
            if lead["left"] is not None:
                a = next(b for b in st.players[tm] if m.roles[b] == lead["role"])
                for u in range(int(lead["left"]), int(lead["from"]) + 1, 10):
                    if not (M.AL[a][u] and M.P[a][u]): walk.append([u, "dead"]); continue
                    v = u - u % 2
                    f = next((f for f in M.fights(v) if a in f["ids"][tm]), None)
                    walk.append([u, str(M._deep(a, u) or M.place_at(a, u)), sorted(m.roles[b] for b in (f["ids"][tm] if f else ())),
                                 sorted(m.roles[b] for b in (f["ids"][foe] if f else ()))])
            sp.append({"team": m.tag[tm], "t0": x["t0"], "set_out": x.get("set_out"), "t_in": x["t_in"], "t1": x["t1"], "members": mem,
                       "lead": lead["role"], "walk": walk})
        out[rid] = {"tag": m.tag, "splits": sp}
    except Exception as e: out[rid] = {"error": f"{type(e).__name__}: {e}"}
    print(os.environ.get("LANE_PART"), rid, round(time.time() - t0_), flush=True)
json.dump(out, open(os.path.join(sys.argv[2], "starts.json"), "w"), default=str)
