"""Round 12, job N3 (batch read 29, section 1): the numbers read again with the two runner faults out, in memory only; no engine file is changed. Three readings
of each game: "in", the engine as it is; "run", a missing player is a runner only where the stored fact `flagger_seconds` has him as his team's flagger on a
pickup that was a run; "n3", that, and the cut between a stretch from kills and one from players away read from R-1228's leftover (both teams' men away set
against each other, runners apart). "run" only shows which of the two moved a row.
    python3 away3.py <ids file> <out dir>"""
import collections, inspect, json, os, sys, textwrap, time, traceback
sys.path.insert(0, os.path.join(os.environ.get("LANE_REPO", os.getcwd()), "tools", "replay_analysis"))
import jobs, moments, execution
MO = moments.Moments

class Stop(Exception): pass
def stop(*a, **k): raise Stop
KEEP, real = {}, jobs.numbers_plays
def wrap(M, K, trig, recs, pinned_at):
    out = real(M, K, trig, recs, pinned_at)
    KEEP.update(M=M, plays=out, recs=[(x, g["refs"][0]) for g, x in zip(trig, recs) if x["family"] == 3])
    return out
jobs.numbers_plays = wrap
execution.Exec = stop

def is_runner(self, a, tm, t):
    v = self.flagger_seconds()[tm].get(int(t), {}).get(a)
    if v is None: return False
    if getattr(self, "_n3run", None) is None:
        self._n3run, self._n3brief = {}, {(c[0], c[1]) for L in self.flag_lives() for c in L["carries"] if c[0] not in L["serious"]}
    k = (a, v[1])
    if k not in self._n3run:      # a run, as `flagger_stretches` says it: not a brief pickup, a part-run or a flag held at home
        self._n3run[k] = not (k in self._n3brief or any(self.part_run_at(a, u) or self.held_at(a, u) for u in (v[1], v[1] + 1)))
    return self._n3run[k]
MO.n3_runner = is_runner

def leftover(sh, up):
    """R-1228, as count 4 read it: runners apart; dead with dead, split with split, on the way with on the way, then split with on the way; what is left of the short team"""
    K = ("kills", "split elsewhere", "on the way")
    a, b = {k: max(sh[k] - up[k], 0) for k in K}, {k: max(up[k] - sh[k], 0) for k in K}
    for x, y in (("split elsewhere", "on the way"), ("on the way", "split elsewhere")):
        m = min(a[x], b[y]); a[x] -= m; b[y] -= m
    return a
def cut_kills(self, adv, ids, t):
    short = 3 - adv; sh, up = self._short_because(short, ids[short], t), self._short_because(adv, ids[adv], t)
    if len(ids[short]) <= 2 and sh["kills"] >= 5: return True      # a wipe, as today
    a = leftover(sh, up)
    return a["kills"] > 0 and a["kills"] >= max(a["split elsewhere"], a["on the way"])      # the most of them, kills first in a tie, as `_short_why`
MO.n3_cut = cut_kills

def patched(name, pairs):
    src = textwrap.dedent(inspect.getsource(getattr(MO, name)))
    for x, y in pairs:
        assert src.count(x) == 1, (name, x, src.count(x)); src = src.replace(x, y)
    box = {}; exec(compile(src, name + "_n3", "exec"), moments.__dict__, box); return box[name]
IN = {n: getattr(MO, n) for n in ("_short_because", "_numbers_in")}
RUN = patched("_short_because", [('self.carrying(a, t) or any(r["a"] == a and self._went_to_run(r) - 5 <= t <= r["pickup"] + 60 for r in self.run_starts()) or d(self.P[a][t], self.spawn[short]) < SPAWN_R', "self.n3_runner(a, short, t)")])
CUT = ('self._short_why(short, frozenset(a for a in f["ids"][short] if counted[a][ti]), t)[1] in ("kills", "wipe")', 'self.n3_cut(adv, {tm: frozenset(a for a in f["ids"][tm] if counted[a][ti]) for tm in self.st.teams}, t)')
HOOK = ("    return eps", "    self.__dict__.setdefault('n3_counted', []).append({times[q]: read(q)[3] for q in range(len(times))})\n    return eps")
MODES = {"in": IN, "run": dict(_short_because=RUN, _numbers_in=IN["_numbers_in"]), "n3": dict(_short_because=RUN, _numbers_in=patched("_numbers_in", [CUT, HOOK]))}

def game(rid, mode):
    for n, f in MODES[mode].items(): setattr(MO, n, f)
    KEEP.clear()
    try: moments.match_records(rid)
    except Stop: pass
    M = KEEP["M"]; st = M.st; pl = {tm: list(st.players[tm]) for tm in (1, 2)}; every = frozenset(a for v in pl.values() for a in v)
    why = lambda a, tm, u: next(iter(k for k, v in M._short_because(tm, every - {a}, u).items() if v))
    E, at = [], []
    for x, e in KEEP["recs"]:
        if not any(e is q for q in E):
            E.append(e)
            at.append(dict(start=e["start"], last=e["last"], adv=e["adv"], at={int(u): {tm: [sum(a in ids for a in pl[tm]), {str(a): why(a, tm, u) for a in pl[tm] if a not in ids}] for tm in (1, 2)} for u, ids in sorted(e["at"].items())}))
    g = dict(tags={tm: M.m.tag[tm] for tm in (1, 2)}, roles={str(a): M.m.roles[a] for a in every}, stretches=at, near={},
             recs=[dict(tm=x["tm"], t=x["t"], merged=x.get("merged"), label=x["scenario"]["label"], parts=x["scenario"]["parts"], e=next(i for i, q in enumerate(E) if q is e)) for x, e in KEEP["recs"]],
             plays=[{k: p.get(k) for k in ("tm", "team", "t0", "t1", "side", "source", "numbers", "numbers_end", "scenario", "job", "counts", "clear")} for p in KEEP["plays"]])
    if mode == "n3":
        g["counted"] = [{int(u): sorted(map(str, v)) for u, v in C.items()} for C in M.n3_counted]
        g["flagger"] = M.flagger_stretches()
        g["place"] = {str(a): {u: list(map(str, M.place_at(a, u) or ("?",))) for u in range(0, min(int(M.over), M.T) + 1, 4) if M.AL[a][u] and M.P[a][u]} for a in every}
        g["carry"] = {str(a): [list(map(float, c[:2])) for c in v] for a, v in M.carry.items()}
        g["deaths"] = {str(a): [float(x) for x in st.death_times.get(a, [])] for a in every}
    return g

if __name__ == "__main__":
    out = {m: {} for m in MODES}
    for rid in open(sys.argv[1]).read().split():
        t = time.time()
        for mode in MODES:
            try: out[mode][rid] = game(rid, mode)
            except Exception: out[mode][rid] = {"error": traceback.format_exc()[-1500:]}
        print(rid[:8], round(time.time() - t), "s", *(out[m][rid].get("error", "") for m in MODES), flush=True)
    for mode in out:
        json.dump(out[mode], open(os.path.join(sys.argv[2], f"away_{mode}.json"), "w", encoding="utf8"), ensure_ascii=False, default=lambda x: sorted(x) if isinstance(x, (set, frozenset)) else str(x))
