"""Read the 15 games on each commit of this shard (R12 preparation, Job 3: which commit moved a row he marked). Writes trimmed plays only."""
import gzip, json, os, subprocess, sys
k, n = int(sys.argv[1]), int(sys.argv[2]); ROOT = os.getcwd(); OUT = "/tmp/out"; os.makedirs(OUT, exist_ok=True)
PRE = tuple("bdaa145f 149fbdc6 8bf4 4629 427c eea5 9b5c 5168 a8ba 45cf 572c b870 d492 d06e c19f".split())
main = json.loads(subprocess.check_output(["git", "show", "origin/main:data/model/dev_set.json"]))
main["matches"] = [m for m in main["matches"] if m.startswith(PRE)]; assert len(main["matches"]) == 15, main["matches"]
KEEP = "rid play side tm team t0 t1 at who size defenders scenario said call answer change of opening job run_id answer_id lord_line soh numbers_side source numbers added two_groups".split()
SAY = r'''
import sys, json; sys.path.insert(0, "tools/replay_analysis"); sys.path.insert(0, "tools/golden")
import execution as EX
D = json.load(open(sys.argv[1])); out = {}
for rid, fc in D["flag_cost"].items():
    if rid[:4] in ("d06e", "5168", "c19f"):
        for d in fc.get("deaths") or ():
            try: out[f"{rid[:4]}:{d['t']}:{d['team']}:{d['who']}"] = EX.say_death(d, fc.get("triggers"))
            except TypeError:
                out[f"{rid[:4]}:{d['t']}:{d['team']}:{d['who']}"] = EX.say_death(d)
json.dump(out, open(sys.argv[2], "w"))
'''
open("/tmp/say.py", "w").write(SAY)
for c in [l.strip() for l in open(".r12/commits.txt") if l.strip()][k::n]:
    wt = f"/tmp/wt/{c[:8]}"; subprocess.run(["git", "worktree", "add", "-q", "--detach", wt, c], check=True)
    json.dump(main, open(f"{wt}/data/model/dev_set.json", "w")); p = f"/tmp/{c[:8]}.json"; rec = {"commit": c}
    try:
        r = subprocess.run([sys.executable, "tools/replay_analysis/moments.py", "all", p, "--dev", "--jobs", str(os.cpu_count())], cwd=wt, capture_output=True, text=True, timeout=1500)
        rec["rc"], rec["tail"] = r.returncode, (r.stdout[-700:] + r.stderr[-700:])
        if os.path.exists(p):
            D = json.load(open(p)); rec["errors"] = D.get("errors"); rec["matches"] = sorted(D["matches"])
            rec["plays"] = [{a: q[a] for a in KEEP if a in q} for q in D["plays"]]
            s = subprocess.run([sys.executable, "/tmp/say.py", p, "/tmp/say.json"], cwd=wt, capture_output=True, text=True)
            rec["deaths"] = json.load(open("/tmp/say.json")) if s.returncode == 0 else s.stderr[-300:]
            os.remove(p)
            for f in os.listdir("/tmp"):
                if f.startswith(c[:8]) : subprocess.run(["rm", "-rf", "/tmp/" + f])
    except Exception as e: rec["error"] = repr(e)[:500]
    with gzip.open(f"{OUT}/{c[:8]}.json.gz", "wt") as f: json.dump(rec, f, ensure_ascii=False)
    print(c[:8], rec.get("rc"), len(rec.get("plays") or ()), str(rec.get("errors"))[:200], rec.get("error", ""), flush=True)
    subprocess.run(["git", "worktree", "remove", "--force", wt])
