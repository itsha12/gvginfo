"""The cut test's cuts over many matches, for the Lane pass: python3 cuts.py <ids file> <out dir>. Writes cuts.json, {report id: tools/golden/price_cut.py's
record of the match}; the tables are made from the joined file (`price_cut.py read merged/cuts.json`).
  gh workflow run lane-pass.yml --ref r13-cut-test -f script=tools/lane_scripts/r13_cut/cuts.py -f engine=r13-cut-test -f shards=12 [-f limit=16]"""
import json, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "golden"))
import price_cut

ids, out, T, res = [x.strip() for x in open(sys.argv[1]) if x.strip()], sys.argv[2], time.time(), {}
for k, rid in enumerate(ids, 1):
    res.update([price_cut._job(rid)])
    if "error" in res[rid]: print(rid, res[rid]["error"], res[rid]["at"], flush=True)
    if k % 5 == 0: print(f"{k} of {len(ids)}, {time.time() - T:.0f} s", flush=True)
json.dump(res, open(os.path.join(out, "cuts.json"), "w"), separators=(",", ":"))
print(f"{len(res)} matches, {sum('error' in v for v in res.values())} stopped, {time.time() - T:.0f} s")
