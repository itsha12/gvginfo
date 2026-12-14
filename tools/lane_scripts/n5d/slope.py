"""Shared: a slope of y on x inside strata, with a game bootstrap, a shuffle inside strata, and an inside-one-match slope."""
import numpy as np, collections as C
NB = 2000
def _b(x, y, s, w):
    S = s.max() + 1
    sw = np.bincount(s, w, S); ok = sw > 0
    mx = np.divide(np.bincount(s, w * x, S), sw, out=np.zeros(S), where=ok); my = np.divide(np.bincount(s, w * y, S), sw, out=np.zeros(S), where=ok)
    xd = x - mx[s]; yd = y - my[s]; d = (w * xd * xd).sum()
    return (w * xd * yd).sum() / d if d > 0 else np.nan
def slope(x, y, strata, games, seed=14):
    rng = np.random.default_rng(seed)
    x = np.asarray(x, float); y = np.asarray(y, float)
    su = {k: i for i, k in enumerate(sorted(set(strata), key=str))}; s = np.array([su[k] for k in strata])
    gu = {k: i for i, k in enumerate(sorted(set(games)))}; g = np.array([gu[k] for k in games]); G = len(gu)
    obs = _b(x, y, s, np.ones(len(x)))
    bs = [_b(x, y, s, rng.multinomial(G, np.ones(G) / G)[g].astype(float)) for _ in range(NB)]
    lo, hi = np.nanpercentile(bs, [2.5, 97.5])
    groups = [np.flatnonzero(s == k) for k in range(s.max() + 1)]
    ps = []
    for _ in range(NB):
        xp = x.copy()
        for ix in groups:
            if len(ix) > 1: xp[ix] = x[rng.permutation(ix)]
        ps.append(_b(xp, y, s, np.ones(len(x))))
    p = (np.sum(np.abs(ps) >= abs(obs)) + 1) / (NB + 1)
    # inside one match: strata x game cells
    gs = [(a, b) for a, b in zip(strata, games)]; cu = {k: i for i, k in enumerate(sorted(set(gs), key=str))}; c = np.array([cu[k] for k in gs])
    cnt = C.defaultdict(set)
    for ci, xi, gi in zip(c, x, g): cnt[ci].add(xi)
    var_games = {gi for ci, gi in zip(c, g) if len(cnt[ci]) > 1}
    iobs = _b(x, y, c, np.ones(len(x)))
    ib = [_b(x, y, c, rng.multinomial(G, np.ones(G) / G)[g].astype(float)) for _ in range(NB)]
    ilo, ihi = np.nanpercentile(ib, [2.5, 97.5])
    return dict(b=obs, lo=lo, hi=hi, p=p, ib=iobs, ilo=ilo, ihi=ihi, ig=len(var_games), n=len(x), games=G)
def verdict(r, few, death_or_kill, cap=None):
    if few: return 'too few'
    a, b = r['p'] < 0.05, (r['lo'] > 0 or r['hi'] < 0)
    v = 'holds' if a and b else 'leans' if a or b else 'no difference'
    if v == 'holds' and death_or_kill and not (r['ig'] >= 30 and (r['ilo'] > 0 or r['ihi'] < 0)): v = 'leans (across games only)'
    if cap == 'leans' and v.startswith('holds'): v = 'leans (graded no higher, R: batch-read-5)'
    return v
def fmt(r, unit):
    return (f"{r['b']:+.4f} {unit} (range by game {r['lo']:+.4f} to {r['hi']:+.4f}; shuffle p {r['p']:.3f}); inside one match {r['ib']:+.4f} "
            f"({r['ilo']:+.4f} to {r['ihi']:+.4f}; {r['ig']} games with two or more at different x); n {r['n']} in {r['games']} games")
