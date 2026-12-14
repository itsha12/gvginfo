"""Round 10 builder A5 (item 1): every split's arrival as the engine stores it (moments' attempt record `arrival`, decisions' split `arrival`
and answer `split_arrival`), with the told second, the told size (the decisions record's stretch at the told second) and, where that stretch has
nobody on it, the stored state at that second for the split's players. Writes arrival.json {rid: {"splits": [...], "answers": [...]}}."""
import json, os, sys, time
import moments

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
        out[rid] = {"splits": sp, "answers": [{k: d.get(k) for k in ("tm", "t0", "t1", "players", "split_t0", "split_players", "sent", "not_read", "split_arrival")}
                                              for d in D if d["kind"] == "answer to a split"]}
        moments.EXTRA.pop(rid, None)
    except Exception as e: out[rid] = {"error": f"{type(e).__name__}: {e}"}
    print(os.environ.get("LANE_PART"), rid, round(time.time() - t0_), flush=True)
json.dump(out, open(os.path.join(sys.argv[2], "arrival.json"), "w"), default=str)
