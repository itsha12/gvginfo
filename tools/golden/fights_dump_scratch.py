"""Scratch (round 12's preparation, the count of fights): one match's raw facts for counting fights, read by nothing. python fights_dump.py <out dir> <jobs> [ids]"""
import sys, os, json, gzip, collections
sys.path.insert(0, os.path.join(os.getcwd(), "tools", "replay_analysis"))
def one(a):
    rid, out = a
    try:
        from replaylib import Match
        from state import GameState
        import moments, common
        M = moments.Moments(GameState(Match.from_branch(rid))); m = M.m; R = range(M.T + 1)
        fol = M._followed()
        D = {"rid": rid, "T": M.T, "over": M.over, "day": M.day, "start": m.o["meta"]["started"], "tags": {str(t): m.tag[t] for t in M.st.teams},
             "pl": [{"a": a, "tm": m.team(a), "role": m.roles[a], "slot": m.A[a].get("slot"), "line": common.line(m, a), "monk": common.monk_kind(m, a)} for a in m.PL],
             "raw": [[sorted(g) for g in M._acts_raw(t) if len({m.team(x) for x in g}) == 2] for t in R],
             "fol": [{str(x): l for x, l in fol[t].items() if l is not None} for t in R],
             "alive": {str(x): "".join("1" if v else "0" for v in M.AL[x]) for x in m.PL},
             "pos": {str(x): [[round(p[0]), round(p[1])] if p else None for p in M.P[x]] for x in m.PL},
             "deaths": {str(x): list(M.st.death_times.get(x, [])) for x in m.PL}, "tele": [list(map(list, e)) for e in M._tele]}
        D["main"] = {str(tm): [sorted(M.MAIN[tm][t]) for t in R] for tm in M.st.teams}
        clean = lambda v: {str(k): clean(x) for k, x in v.items()} if isinstance(v, dict) else [clean(x) for x in v] if isinstance(v, (list, tuple, set, frozenset)) else v
        D["acts"] = [[t, sorted({(x, y) for x, y in M.acts.get(t, ())})] for t in R if M.acts.get(t)]
        D["standoffs"] = clean(M.standoffs()); D["ground"] = clean(M.ground())
        import facts3
        D["giving"] = clean(facts3.giving_ground(M))
        D["place"] = [[collections.Counter("%s|%s" % tuple(M.place_at(a, t)) for a in g).most_common(1)[0][0] for g in D["raw"][t]] for t in R]
        with gzip.open(os.path.join(out, rid + ".json.gz"), "wt") as f: json.dump(D, f, default=list)
        return rid, None
    except Exception as e:
        import traceback; return rid, traceback.format_exc()[-600:]
if __name__ == "__main__":
    import moments, common
    out, jobs = sys.argv[1], int(sys.argv[2]); ids = sys.argv[3:] or moments.dev_ids(); os.makedirs(out, exist_ok=True)
    with common.pool(jobs) as p: res = list(p.imap_unordered(one, [(r, out) for r in ids]))
    bad = [r for r in res if r[1]]
    print(len(res), "matches,", len(bad), "errors"); [print(*b) for b in bad]
    sys.exit(bool(bad))
