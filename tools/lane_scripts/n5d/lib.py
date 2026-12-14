"""Lane N5's readers over its extract (ext.pkl: one pass of round 9's trial plays, run 49157416305), copied from the lane's
scripts unchanged but for the path (env N5_EXT)."""
import pickle, bisect, statistics, collections, os
X = pickle.load(open(os.environ.get('N5_EXT', r'C:/Users/jhenr/AppData/Local/Temp/claude/s/330273741104/scratchpad/n5/ext.pkl'), 'rb'))
def holds(x):
    end = x['end'] or 0
    return [(h['start'], h['tm'], min(h['end'] if h['end'] is not None else end, end)) for h in (x['holds'] or [])], end
def boosts(x, landed_only=True):
    """(B, tm, hold_start, hold_end, landed) for each two-minute mark of each hold (landed) and, if not landed_only, the first mark the hold did not reach."""
    H, end = holds(x); out = []
    for s, tm, e in H:
        k = 1
        while s + 120 * k <= e: out.append((s + 120 * k, tm, s, e, True)); k += 1
        if not landed_only and s + 120 * k <= end: out.append((s + 120 * k, tm, s, e, False))
    return sorted(out)
def caps(x):
    H, _ = holds(x); return [(s, tm) for s, tm, e in H]
def holder(x, t):
    H, _ = holds(x)
    for s, tm, e in H:
        if s <= t < e: return tm, s, e
    return None
def alive_at(x, t):
    A = x['alive']; i = bisect.bisect_right([a[0] for a in A], t) - 1
    if i < 0: return None
    a = A[i]; return {1: set(a[2]), 2: set(a[3])}
def standing(x, tm, t):
    L = (x['standing'] or {}).get(x['tags'][str(tm)], [])
    for r in L:
        if r[0] <= t < r[1]: return r
    return None
def deaths(x, tm, a, b): return sum(1 for d in x['deaths'] if d[1] == tm and a < d[0] <= b)
def in_plays(x, kind, t, tm=None):
    return [p for p in x['plays'].get(kind, []) if p['t0'] is not None and p['t0'] <= t <= (p['t1'] if p['t1'] is not None else p['t0']) and (tm is None or p['tm'] == tm)]
def lead(x, tm, t):
    """tally (R-408) at the last clock at or before t"""
    v = None
    for c in x['clocks']:
        if c['t'] <= t: v = c['lead'].get(str(tm))
        else: break
    return v
def runs(x, tm): return sorted([r for r in x['runs'] if r['tm'] == tm], key=lambda r: r['t0'])
def run_time(x, tm, runner):
    """the runner's usual time from set-off to cap: the middle of his captured runs in the match whose set-off was read; else the team's"""
    def tms(rs): return [r['life_end'] - r['t0'] for rs_ in [rs] for r in rs_ if r['how'] == 'captured' and r['set_off_read'] and r['life_end'] is not None and r['life_end'] > r['t0']]
    R = runs(x, tm); own = tms([r for r in R if r['runner'] == runner])
    if own: return statistics.median(own), 'runner'
    t = tms(R); return (statistics.median(t), 'team') if t else (None, None)
def lifted_inside_10(x, r):
    """a run opened on a lift put down inside 10 s: our flag lay on the ground 10 s or less right before the run's pickup, having been carried before"""
    L = (x['standing'] or {}).get(x['tags'][str(r['tm'])], []); p = r['pickup']
    for i, s in enumerate(L):
        if s[2] == 'on the ground' and abs(s[1] - p) <= 1.5 and s[1] - s[0] <= 10 and i > 0 and L[i-1][2] in ('carried', 'at the stand in hand'): return True
    return False
def their_runner(x, tm, t):
    """our team's runner up to t: the player most often runner of our runs set off before t"""
    c = collections.Counter(r['runner'] for r in runs(x, tm) if r['t0'] < t and r['runner'])
    return c.most_common(1)[0][0] if c else None
def carriers(x, tm, t):
    L = (x['standing'] or {}).get(x['tags'][str(tm)], [])
    return {r[3] for r in L if r[0] < t and r[3]}
def r1014(x, tm, t, foe_boost_at):
    """R-1014's three tests for team tm at second t. Returns (passes, why, who)"""
    al = alive_at(x, t)
    if al is None: return False, 'not read', None
    ru = their_runner(x, tm, t); who = None
    if ru and ru in al[tm]: who = ru
    else:
        o = [c for c in carriers(x, tm, t) if c in al[tm]]
        if o: who = o[0]
    if who is None: return False, 'runner dead', None
    s = standing(x, tm, t)
    if s is None or s[2] == 'on the ground': return False, 'no flag at home or in hand', who
    rt, _ = run_time(x, tm, who)
    if rt is None: rt, _ = run_time(x, tm, None)
    if foe_boost_at is not None and rt is not None and t + rt > foe_boost_at: return False, 'too far', who
    return True, '', who
TOL = None
def tol(rid, t):
    global TOL
    import json
    if TOL is None: TOL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'data', 'tolkano_ids.json'), encoding='utf-8'))['matches']
    t = int(round(t)); mm = f"{t//60}:{t%60:02d}"; e = TOL.get(rid)
    return (f"{e['url']} at {mm}" + ('' if e.get('confirmed') else ' (unconfirmed)')) if e else f"https://gvg.report/report/{rid}#map at {mm}"
