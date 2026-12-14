"""Round 10 builder A9 (item 1's arrival mend): A5's arrival.py output (decisions' split `arrival`, answers' `split_arrival`, the told size) plus,
from moments' attempt records, each split's start (R-1174), round 9 leaving, told second and every member's `from` and `start`, so the arrivals
before the split's start can be counted. Writes arrival.json {rid: {"splits": [...], "answers": [...], "attempts": [...]}}."""
import json, os, sys, time
import moments

_rec = moments.Moments.records
def _keep(self, *a, **k):                                 # keep the match's Moments, to read its split attempts (`attempts()`, which carry `start`)
    moments._A9_LAST = self
    return _rec(self, *a, **k)
moments.Moments.records = _keep

ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
out, t0_ = {}, time.time()
for rid in ids:
    try:
        moments.match_records(rid)
        E = moments.EXTRA.get(rid) or {}
        D = (E.get("decisions") or {}).get("decisions")
        if D is None: raise ValueError("no decisions record")
        S = (E.get("state") or {}).get("stretches") or []
        def state_at(t):
            x = next((x for x in S if x["t0"] <= t <= x["t1"]), None)
            return None if x is None else {"away": x.get("away"), "groups": x.get("groups")}
        sp = []
        for d in D:
            if d["kind"] != "split": continue
            ti = d.get("arrived")
            st_ = next((z for z in d.get("stretches") or [] if z["t0"] <= int(ti) < z["t1"]), None) if ti is not None else None
            r = {k: d.get(k) for k in ("tm", "t0", "t1", "players", "arrived", "arrival", "solo")}
            r["told_players"] = None if st_ is None else st_.get("players")
            r["told_not_read"] = None if st_ is None else st_.get("not_read")
            if not r["told_players"]:
                r["state_at_told"] = state_at(int(ti)) if ti is not None else None
                r["stretches"] = d.get("stretches")
            sp.append(r)
        att = [{k: x.get(k) for k in ("tm", "team", "t0", "start", "t_in", "t1", "arrival")} | {"members": [{k: q.get(k) for k in ("role", "from", "to", "left", "start")} for q in x["members"]]}
               for x in moments._A9_LAST.attempts() if x.get("kind") == "split"]
        if len(att) != len(sp): raise ValueError(f"{len(att)} split attempts, {len(sp)} split decisions (R-460)")
        if any(a["arrival"] is None for a in att): raise ValueError("a split attempt without an arrival (R-460)")
        out[rid] = {"splits": sp, "attempts": att,
                    "answers": [{k: d.get(k) for k in ("tm", "t0", "t1", "players", "split_t0", "split_players", "sent", "not_read", "split_arrival")}
                                for d in D if d["kind"] == "answer to a split"]}
        moments.EXTRA.pop(rid, None)
    except Exception as e: out[rid] = {"error": f"{type(e).__name__}: {e}"}
    print(os.environ.get("LANE_PART"), rid, round(time.time() - t0_), flush=True)
json.dump(out, open(os.path.join(sys.argv[2], "arrival.json"), "w"), default=str)
