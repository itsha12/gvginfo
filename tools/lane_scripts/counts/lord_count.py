"""The count batch read 7 (Fable Analysis 69, section 6) waits on before the Lord question goes to Denning.
python lord_count.py <lord_cover.json.gz> <out.json>     (run from the repository root)

From the Lord push print's pass file (lord_cover.json, run 49192454880; branch claude/print-lord-push 2fdf63b4) and the deaths and places
in the stored replays (replaylib.Match and hallmap.Hall only: no engine reading, no new pass). Fixed before the run:
  POOL      the print's floor stretches (ten hits on the Lord in 30 s) begun before 21:00: killed (677, kind A) and not (496, kind B).
  DEFENDERS the players of the team whose Lord it is.
  ALIVE     at the stretch's first second, wherever they stand.
  HOME      alive and in their own base by the hall map (Hall.place: their pit, base, front or back door, front or back footies).
  COMES HOME  a defender alive and not home at the first second is home at any second after it, up to the stretch's last hit (the kill).
  BASE RES  a base res of the match's own clock (Match.res_off, every 120 s) after the first second, up to the last hit, at which a defender
            dead 2 s before is alive 5 s after.
  ANSWER    four or more alive at the start, or one comes home, or a base res lands. COLLECTED = none of the three.
"""
import gzip, json, math, multiprocessing as mp, os, sys
ROOT = os.getcwd()
RA = os.path.join(ROOT, "tools", "replay_analysis")
HOMEK = {"pit", "base", "front door", "back door", "front footies", "back footies"}


def work(args):
    rid, stretches = args
    sys.path.insert(0, RA)
    try:
        from replaylib import Match
        from hallmap import Hall
        m = Match.from_branch(rid, ROOT)
        hall = Hall.get(str(m.o["meta"].get("map_id") or m.o["meta"]["map"]))
        side = hall.team_sides(m.base) if hall else {}
        off = m.res_off
        out = []
        for s in stretches:
            tm_d = 3 - s["tm"]; sd = side.get(tm_d)
            D = [a for a in m.PL if m.team(a) == tm_d]
            def st(a, t): return m.snap(a, t * 10)
            def alive(a, t): return Match.alive(st(a, t))
            def home(a, t):
                x = st(a, t)
                if not Match.alive(x) or hall is None: return False
                k, sdd = hall.place((x["x"], x["y"]))
                return sdd == sd and k in HOMEK
            t0, t1 = s["t0"], s["t1"]
            al = [a for a in D if alive(a, t0)]
            hm = [a for a in al if home(a, t0)]
            away = [a for a in al if a not in hm]
            came = []
            for a in away:
                for t in range(t0 + 1, t1 + 1):
                    if home(a, t): came.append((a, t)); break
            res = []
            r = (int((t0 - off) // 120) + 1) * 120 + off
            while r <= t1:
                up = [a for a in D if not alive(a, r - 2) and alive(a, r + 5)]
                if up: res.append((round(r), len(up)))
                r += 120
            out.append(dict(t0=t0, t1=t1, team=s["team"], foe=s["foe"], killed=s["killed"], alive=len(al), home=len(hm), in_pit=s["defenders_in_pit"],
                            came=[(m.roles.get(a), t) for a, t in came], res=res, side=sd))
        return rid, out
    except Exception as e:
        return rid, {"error": f"{type(e).__name__}: {e}"}


if __name__ == "__main__":
    L = json.load(gzip.open(sys.argv[1]))
    jobs = []
    for rid, g in L.items():
        if "stretches" not in g: continue
        S = [s for s in g["stretches"] if s.get("peak30", 0) >= 10 and s["t0"] < 1260]
        if S: jobs.append((rid, S))
    print("games", len(jobs), "stretches", sum(len(s) for _, s in jobs), flush=True)
    res = {}
    with mp.Pool(6) as p:
        for i, (rid, o) in enumerate(p.imap_unordered(work, jobs, chunksize=2)):
            res[rid] = o
            if i % 100 == 0: print(i, flush=True)
    for rid, g in L.items():
        if rid in res and not isinstance(res[rid], dict): res[rid] = {"teams": g["teams"], "stretches": res[rid]}
    json.dump(res, open(sys.argv[2], "w"))
    print("done; errors", sum(1 for v in res.values() if "error" in v))
