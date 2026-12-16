"""Round 12, job N1: for every numbers stretch the engine reads, second by second, both teams' players in the main fight and why each
other player is away, by the engine's own reading (`Moments._short_why`, asked of one player at a time). A read only: no play is changed.
    python3 away.py <ids file> <out dir>"""
import json, os, sys, time, traceback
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

def game(rid):
    KEEP.clear()
    try: moments.match_records(rid)
    except Stop: pass
    M = KEEP["M"]; pl = {tm: list(M.st.players[tm]) for tm in (1, 2)}; every = frozenset(a for v in pl.values() for a in v)
    why = lambda a, tm, u: next(iter(k for k, v in M._short_why(tm, every - {a}, u)[0].items() if v))
    E, at = [], []
    for x, e in KEEP["recs"]:
        if not any(e is q for q in E):
            E.append(e)
            at.append(dict(start=e["start"], last=e["last"], adv=e["adv"], at={int(u): {tm: [sum(a in ids for a in pl[tm]), {str(a): why(a, tm, u) for a in pl[tm] if a not in ids}] for tm in (1, 2)} for u, ids in sorted(e["at"].items())}))
    return dict(tags={tm: M.m.tag[tm] for tm in (1, 2)}, roles={str(a): M.m.roles[a] for a in every}, stretches=at,
                recs=[dict(tm=x["tm"], t=x["t"], merged=x.get("merged"), label=x["scenario"]["label"], parts=x["scenario"]["parts"], e=next(i for i, q in enumerate(E) if q is e)) for x, e in KEEP["recs"]],
                plays=[{k: p.get(k) for k in ("tm", "team", "t0", "t1", "side", "source", "numbers", "numbers_end", "scenario", "job", "counts", "clear")} for p in KEEP["plays"]])

if __name__ == "__main__":
    out = {}
    for rid in open(sys.argv[1]).read().split():
        t = time.time()
        try: out[rid] = game(rid)
        except Exception: out[rid] = {"error": traceback.format_exc()[-1500:]}
        print(rid[:8], round(time.time() - t), "s", out[rid].get("error", ""), flush=True)
    json.dump(out, open(os.path.join(sys.argv[2], "away.json"), "w", encoding="utf8"), ensure_ascii=False, default=lambda x: sorted(x) if isinstance(x, (set, frozenset)) else str(x))
