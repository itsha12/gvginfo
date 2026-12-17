"""Job N6 items 2 and 3, a read: every told count of a numbers difference, reading by reading: who is dead on the short side, who stayed at the stand, what is left over."""
import json, os, sys, time
import moments
keep = {}; R0 = moments.Moments.records
def rec(self): keep["M"] = self; return R0(self)
moments.Moments.records = rec
ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]; out = {}; t0 = time.time()
for rid in ids:
    try:
        moments.match_records(rid); M = keep["M"]; R = M.m.roles; rows = []
        for e in M._numbers():
            C, foe = e["counts"], 3 - e["adv"]
            for i, c in enumerate(C):
                end = C[i + 1]["from"] if i + 1 < len(C) else e["last"] + 1
                U = [u for u in sorted(e["at"]) if c["from"] <= u < end]; near = M._coming(e, U); rd = []
                for u in U:
                    n = tuple(sum(1 for a in e["at"][u] if M.m.team(a) == tm) for tm in (1, 2))
                    rd.append([u, n == tuple(c["n"]), dict(M._left_over(e, u, near)[2]), [R[a] for a in M.st.players[foe] if M._dead(a, u)], [R[a] for a in M.st.players[foe] if a not in e["at"][u] and M._stayed_on(a, u)]])
                rows.append({"start": e["start"], "last": e["last"], "short": M.m.tag[foe], "n": c["n"], "from": c["from"], "reasons": c["reasons"], "death": c["death"], "rd": rd})
        out[rid] = {"rows": rows, "holds": [{k: h[k] for k in ("t0", "met", "t1", "away")} | {"who": R[h["who"]], "team": M.m.tag[h["team"]]} for h in M.stand_holds()],
                    "deaths": {M.m.tag[M.m.team(a)] + " " + R[a]: list(M.st.death_times.get(a, ())) for a in M.m.PL}}
    except Exception as e: out[rid] = {"error": f"{type(e).__name__}: {e}"}
    print(os.environ.get("LANE_PART"), rid, round(time.time() - t0), flush=True)
json.dump(out, open(os.path.join(sys.argv[2], "left.json"), "w"))
