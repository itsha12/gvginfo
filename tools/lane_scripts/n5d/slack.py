"""N5d's slack check (Fable Analysis 68, batch-read-6 section 3): N5d's runs with the runner's slack as x (seconds to the
mark less his usual set-off-to-cap time) and the fight at the set-off held (level, ahead or behind on players alive).
Over lane N5's extract; no engine run. python slack.py"""
import sys, os, statistics as st
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib
from slope import slope, verdict, fmt
X = lib.X
def run_time_loo(x, tm, runner, f):
    """the usual time with this run itself left out (its own time must not set its own slack): the runner's other captured
    runs in the match, else the team's other ones"""
    def tms(rs): return [r['life_end'] - r['t0'] for r in rs if r is not f and r['how'] == 'captured' and r['set_off_read'] and r['life_end'] is not None and r['life_end'] > r['t0']]
    R = lib.runs(x, tm); own = tms([r for r in R if r['runner'] == runner])
    if own: return st.median(own)
    t = tms(R); return st.median(t) if t else None
LOO = os.environ.get('LOO') == '1'
def rows_for(W):
    rows = []
    for rid, x in X.items():
        H, end = lib.holds(x)
        for Bm, them, s, e, landed in lib.boosts(x, landed_only=False):
            if Bm - W > e or Bm - W < s - 1e-6 or Bm > end: continue
            us = 3 - them; R = lib.runs(x, us)
            if any(q['t0'] < Bm - W <= (q['life_end'] or q['t1'] or q['t0']) for q in R): continue
            f = next((q for q in R if Bm - W <= q['t0'] < min(Bm, e)), None)
            if not f: continue
            rt, src = lib.run_time(x, us, f['runner'])
            if rt is None: continue
            if LOO:
                rt = run_time_loo(x, us, f['runner'], f)
                if rt is None: continue
            xs = Bm - f['t0']
            if xs < rt or lib.lifted_inside_10(x, f) or lib.in_plays(x, 'split', f['t0']): continue
            al = lib.alive_at(x, f['t0'])
            fs = 'not read' if al is None else ('level' if len(al[us]) == len(al[them]) else 'ahead' if len(al[us]) > len(al[them]) else 'behind')
            rows.append(dict(rid=rid, x=xs, rt=rt, slack=xs - rt, fs=fs, stopped=not landed, kills=lib.deaths(x, them, Bm - W, Bm),
                             own=lib.deaths(x, us, Bm - W, Bm), t0=f['t0'], us=us, runner=f['runner'], how=f['how']))
    return rows
BANDS = ((0, 10), (10, 30), (30, 50), (50, 70), (70, 999))
for W, cap, name in ((90, None, 'THE NAMED 90 s WINDOW'), (120, 'leans', 'THE WHOLE TWO MINUTES (graded no higher than leans)')):
    K = rows_for(W)
    print(f"\n## {name}{' (usual time with the run itself left out)' if LOO else ''}: {len(K)} runs in {len({r['rid'] for r in K})} games (N5d: 174 / 715)")
    print(f"  slack: median {st.median([r['slack'] for r in K]):.0f} s; fight at set-off: " + ", ".join(f"{k} {sum(r['fs']==k for r in K)}" for k in ('level', 'ahead', 'behind', 'not read')))
    print("  by slack:  runs | boost stopped | our kills | own deaths   [stopped by fight: level / ahead / behind]")
    for a, b in BANDS:
        S = [r for r in K if a <= r['slack'] < b]
        if not S: continue
        byf = " / ".join((f"{100*st.mean([r['stopped'] for r in S if r['fs']==k]):.0f}% ({sum(r['fs']==k for r in S)})" if any(r['fs']==k for r in S) else '-') for k in ('level', 'ahead', 'behind'))
        print(f"    {a:3}-{b if b<999 else '':>3} s: {len(S):4} | {100*st.mean([r['stopped'] for r in S]):3.0f}% | {st.mean([r['kills'] for r in S]):.2f} | {st.mean([r['own'] for r in S]):.2f}   [{byf}]")
    print("  share of each fight state by slack band (is the fight the same across slack?):")
    for a, b in BANDS:
        S = [r for r in K if a <= r['slack'] < b]
        if S: print(f"    {a:3}-{b if b<999 else '':>3} s: " + ", ".join(f"{k} {100*sum(r['fs']==k for r in S)/len(S):.0f}%" for k in ('level', 'ahead', 'behind')))
    Kf = [r for r in K if r['fs'] != 'not read']
    for held, strata in (('fight NOT held', [0] * len(Kf)), ('fight HELD (level/ahead/behind)', [r['fs'] for r in Kf])):
        print(f"  slope per 10 s MORE slack, {held}:")
        for nm, key, dk in (('their boost stopped', 'stopped', False), ('our kills in the window', 'kills', True), ('own deaths', 'own', True)):
            r = slope([q['slack'] / 10 for q in Kf], [float(q[key]) for q in Kf], strata, [q['rid'] for q in Kf])
            print(f"    {nm}: {fmt(r, 'per 10 s')} -> {verdict(r, len(Kf) < 30, dk, cap)}")
    print("  beside it, the clock (seconds before the mark) as x, fight HELD, so the two read side by side:")
    for nm, key, dk in (('their boost stopped', 'stopped', False), ('our kills', 'kills', True)):
        r = slope([q['x'] / 10 for q in Kf], [float(q[key]) for q in Kf], [q['fs'] for q in Kf], [q['rid'] for q in Kf])
        print(f"    {nm}: {fmt(r, 'per 10 s earlier')} -> {verdict(r, len(Kf) < 30, dk, cap)}")
    if W == 120:
        import random
        rr = random.Random(14); S = [r for r in Kf if r['slack'] < 10]
        print("\n  Examples, slack under 10 s (seed 14):")
        for r in rr.sample(S, min(6, len(S))):
            print(f"    {lib.tol(r['rid'], r['t0'])}: {r['runner']}, {r['x']:.0f} s before the mark, usual {r['rt']:.0f} s, slack {r['slack']:.0f} s, fight {r['fs']}, run {r['how']}, boost {'stopped' if r['stopped'] else 'landed'}")
