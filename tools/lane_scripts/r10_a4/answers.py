"""Round 10 builder A4: the answers to a split and the split decisions of each game's stored decisions record (item 2a+2b recount,
r10-item2-rule.md: answers before their split's told second). Writes answers.json {rid: {"answers": [...], "splits": [...]}}."""
import json, os, sys, time
import moments

ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
out, t0_ = {}, time.time()
KA = ("tm", "t0", "t1", "split_t0", "split_players", "players", "not_read", "stood_on_their_ground_before_told")
KS = ("tm", "t0", "t1", "players", "arrived")
for rid in ids:
    try:
        moments.match_records(rid)
        D = ((moments.EXTRA.get(rid) or {}).get("decisions") or {}).get("decisions")
        if D is None: raise ValueError("no decisions record")
        out[rid] = {"answers": [{k: d.get(k) for k in KA} for d in D if d["kind"] == "answer to a split"],
                    "splits": [{k: d.get(k) for k in KS} for d in D if d["kind"] == "split"]}
        moments.EXTRA.pop(rid, None)
    except Exception as e: out[rid] = {"error": f"{type(e).__name__}: {e}"}
    print(os.environ.get("LANE_PART"), rid, round(time.time() - t0_), flush=True)
json.dump(out, open(os.path.join(sys.argv[2], "answers.json"), "w"), default=str)
