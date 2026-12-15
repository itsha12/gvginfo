"""The lane pass's test: each game's length, and every player's place (Moments.place_at) at 60 s. Writes places.json {rid: {...}}."""
import json, os, sys, time
from replaylib import Match
from state import GameState
import moments

ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
out, t0 = {}, time.time()
for rid in ids:
    try:
        m = Match.from_branch(rid); st = GameState(m); M = moments.Moments(st)
        u = min(60, M.T)
        out[rid] = {"T": M.T, "over": M.over, "places": {m.roles[a]: (list(M.place_at(a, u)) if M.AL[a][u] and M.P[a][u] else None)
                                                         for tm in (1, 2) for a in st.players[tm]}}
    except Exception as e: out[rid] = {"error": f"{type(e).__name__}: {e}"}
    print(os.environ.get("LANE_PART"), rid, round(time.time() - t0), flush=True)
json.dump(out, open(os.path.join(sys.argv[2], "places.json"), "w"))
