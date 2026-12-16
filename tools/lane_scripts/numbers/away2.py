"""Round 12, job N after batch read 28: `away.py` again, with the engine's runner test (`Moments._short_why`) read twice: as it is ("in"), and without its
clause "within SPAWN_R of his own flag spawn" ("out"), the whole numbers reading run again without it. Every runner the clause alone makes is listed with where
he stands. Also each game's flag pickups and carries. A read only: the engine is changed in memory, no file is.
    python3 away2.py <ids file> <out dir>"""
import inspect, json, math, os, sys, textwrap, time, traceback
sys.path.insert(0, os.path.join(os.environ.get("LANE_REPO", os.getcwd()), "tools", "replay_analysis"))
import jobs, moments, execution

class Stop(Exception): pass
def stop(*a, **k): raise Stop
KEEP, real = {}, jobs.numbers_plays
def wrap(M, K, trig, recs, pinned_at):
    out = real(M, K, trig, recs, pinned_at)
    KEEP.update(M=M, plays=out, recs=[(x, g["refs"][0]) for g, x in zip(trig, recs) if x["family"] == 3])
    return out
jobs.numbers_plays = wrap
execution.Exec = stop

NAME = "_short_because" if hasattr(moments.Moments, "_short_because") else "_short_why"
CLAUSE = " or d(self.P[a][t], self.spawn[short]) < SPAWN_R"
IN = getattr(moments.Moments, NAME)
src = textwrap.dedent(inspect.getsource(IN))
assert src.count(CLAUSE) == 1, "the runner's clause is not where it was"
box = {}
exec(compile(src.replace(CLAUSE, ""), "clause_out", "exec"), moments.__dict__, box)
OUT = box[NAME]

def game(rid, mode):
    setattr(moments.Moments, NAME, IN if mode == "in" else OUT)
    KEEP.clear()
    try: moments.match_records(rid)
    except Stop: pass
    M = KEEP["M"]; st = M.st; pl = {tm: list(st.players[tm]) for tm in (1, 2)}; every = frozenset(a for v in pl.values() for a in v)
    ask = lambda f, a, tm, u: next(iter(k for k, v in (f(M, tm, every - {a}, u)[0] if NAME == "_short_why" else f(M, tm, every - {a}, u)).items() if v))
    near = {}
    def why(a, tm, u):
        o = ask(OUT, a, tm, u)
        if o != ask(IN, a, tm, u):
            p = M.P[a][u]; foes = [(math.dist(p[:2], M.P[b][u][:2]), M.m.roles[b]) for b in pl[3 - tm] if M.AL[b][u] and M.P[b][u]]
            hits = sum(1 for v in range(max(u - 5, 0), u + 6) for x, y in M.hits.get(v, ()) if a in (x, y))
            near.setdefault(str(a), {})[int(u)] = [o, round(math.dist(p[:2], M.spawn[tm][:2])), " ".join(map(str, M.place_at(a, u) or ("?",))), *(lambda q: (round(q[0]), q[1]))(min(foes) if foes else (99999, "")), hits]
        return o
    E, at = [], []
    for x, e in KEEP["recs"]:
        if not any(e is q for q in E):
            E.append(e)
            at.append(dict(start=e["start"], last=e["last"], adv=e["adv"], at={int(u): {tm: [sum(a in ids for a in pl[tm]), {str(a): why(a, tm, u) for a in pl[tm] if a not in ids}] for tm in (1, 2)} for u, ids in sorted(e["at"].items())}))
    g = dict(tags={tm: M.m.tag[tm] for tm in (1, 2)}, roles={str(a): M.m.roles[a] for a in every}, stretches=at, near=near,
             recs=[dict(tm=x["tm"], t=x["t"], merged=x.get("merged"), label=x["scenario"]["label"], parts=x["scenario"]["parts"], e=next(i for i, q in enumerate(E) if q is e)) for x, e in KEEP["recs"]],
             plays=[{k: p.get(k) for k in ("tm", "team", "t0", "t1", "side", "source", "numbers", "numbers_end", "scenario", "job", "counts", "clear")} for p in KEEP["plays"]])
    if mode == "in":
        g["carry"] = {str(a): [list(map(float, c[:2])) for c in v] for a, v in M.carry.items()}
        g["deaths"] = {str(a): [float(x) for x in st.death_times.get(a, [])] for a in every}
        g["runs"] = [dict({k: r.get(k) for k in ("tm", "moment", "waited", "pickup", "set_off", "under_way", "end", "how")}, a=str(r["a"]), went=M._went_to_run(r)) for r in M.run_starts()]
    return g

if __name__ == "__main__":
    out = {"in": {}, "out": {}}
    for rid in open(sys.argv[1]).read().split():
        t = time.time()
        for mode in ("in", "out"):
            try: out[mode][rid] = game(rid, mode)
            except Exception: out[mode][rid] = {"error": traceback.format_exc()[-1500:]}
        print(rid[:8], round(time.time() - t), "s", out["in"][rid].get("error", ""), out["out"][rid].get("error", ""), flush=True)
    for mode in out:
        json.dump(out[mode], open(os.path.join(sys.argv[2], f"away_{mode}.json"), "w", encoding="utf8"), ensure_ascii=False, default=lambda x: sorted(x) if isinstance(x, (set, frozenset)) else str(x))
