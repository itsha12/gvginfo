"""Job N6 item 1, a count: a stretch from kills opens only where the short side's number fell by the death of a man counted there. Three readings of each game:
"in" as it is; "a" a stretch such a death opens is from kills; "ab" the same, and no stretch is from kills without one, at its opening or inside another."""
import inspect, json, os, sys, textwrap, time
import moments
Z = moments.Moments; O = Z._numbers_in
SRC = textwrap.dedent(inspect.getsource(O))
def sub(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
WAS = 'next((read(q)[3] for q in range(ti - 1, max(ti - 1 - JOIN_S // S, -1), -1) if read(q)[0] is not None), frozenset())'
NL = '            src = why '
def build(v):
    s = SRC
    if v:
        s = sub(s, "        turn = bool(cur)", "        fell = bool(adv) and (3 - adv) in self._fallen(%s, now, t)\n        src = 'kills' if fell else %s\n        turn = bool(cur)" % (WAS, "why" if v == "a" else "'away' if adv else None"))
        s = sub(s, '"held": src == "kills" and from_kills(ti)', '"held": why == "kills" and %s from_kills(ti)' % ("" if v == "a" else "fell and"))
        if v == "ab": s = sub(s, 'why == "kills" and from_kills(ti)\n', 'why == "kills" and fell and from_kills(ti)\n')
    moments.__dict__.pop("_numbers_in", None); exec(compile(s, "ni", "exec"), moments.__dict__); Z._numbers_in = moments.__dict__.pop("_numbers_in")
ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]; out = {v: {} for v in ("in", "a", "ab")}; t0 = time.time()
for rid in ids:
    for v in out:
        try:
            build("" if v == "in" else v); moments.match_records(rid)
            out[v][rid] = {"plays": json.loads(json.dumps(moments.EXTRA[rid]["plays"], default=str))}
        except Exception as e: out[v][rid] = {"error": f"{type(e).__name__}: {e}"}
    print(os.environ.get("LANE_PART"), rid, round(time.time() - t0), flush=True)
for v in out: json.dump(out[v], open(os.path.join(sys.argv[2], f"n6_{v}.json"), "w"))
