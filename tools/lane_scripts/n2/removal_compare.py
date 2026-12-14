"""Lane N2b, the "+3 s" choice compared (local, over the Lane pass's merged/removal.json and lane N2's ext_*.pkl of round 9's trial plays, run
49157416305: deaths with the spike flag, kill_terms stretches). Definitions as fixed before the result (lane-n2b-n5d/n2b-fixed-before.md).
python removal_compare.py <removal.json> <folder of ext_*.pkl> <out.txt> [tolkano_ids.json]"""
import json, pickle, sys, random, collections as C, os
import numpy as np

RJ, EXT, OUT = sys.argv[1], sys.argv[2], open(sys.argv[3], 'w', encoding='utf-8')
TOL = json.load(open(sys.argv[4], encoding='utf-8'))['matches'] if len(sys.argv) > 4 else {}
def pr(*a): print(*a); print(*a, file=OUT)
R = json.load(open(RJ))
E = {}
for k in range(3): E.update(pickle.load(open(os.path.join(EXT, f'ext_{k}.pkl'), 'rb')))
err = {r: x['error'] for r, x in R.items() if 'error' in x}
pr(f'# N2b, the "+3 s" choice: removal read (Lane pass removal.json; round 9 trial plays)')
pr(f'games read {len(R)}; errors {len(err)} {list(err.items())[:3]}; not in the plays {len(set(R) - set(E))}')

def link(rid, t):
    t = int(round(t)); e = TOL.get(rid); mm = f"{t // 60}:{t % 60:02d}"
    return f"{e['url']} at {mm}" if e else f"gvg.report {rid} at {mm}"

rows = []; apart = C.Counter(); unpl = 0; nochance = C.Counter(); nochance_d = C.Counter()
for rid, x in R.items():
    if 'error' in x or rid not in E: continue
    e = E[rid]; tags = e['meta']['teams']
    key = C.defaultdict(list)
    for ep in x['E']: key[(ep['tm'], ep['role'])].append(ep['a'])
    key = {k: set(v) for k, v in key.items()}
    for ep in x['E']:
        apart['episodes'] += 1
        nm = f"{tags[ep['tm'] - 1]} {ep['role']}"; s0, L, first = ep['s0'], ep['s0'] + 3, ep['first']
        if ep['short']: apart['a covering snare under a second'] += 1; continue
        sound = any(kt[3] and nm in kt[4] and kt[0] <= s0 <= kt[1] for kt in e['KT'])
        if not sound: apart['split out or no fight stretch at s0'] += 1; continue
        ds = [d for d in e['D'] if d['tm'] == ep['tm'] and d['who'] == ep['role']]
        if len(key.get((ep['tm'], ep['role']), ())) > 1: apart['two of one team with his role name'] += 1; continue
        died = any(L < d['t'] <= first + 12 for d in ds); dns = any(L < d['t'] <= first + 12 and not d['spike'] for d in ds)
        landed = ep['landed']
        took = (not ep['on_L']) and landed and any(any(lt[0] - 0.05 <= en[0] <= lt[0] + 1.0 for en in ep['ends']) for lt in landed)
        had = any(r[2] for r in ep['ready']) or bool(landed)
        if not had:
            why = sorted({r[3] for r in ep['ready'] if r[3] and r[3] not in ('not carried',)}) or ['nobody carried one']
            k = 'in reach but: ' + ', '.join(why) if why != ['nobody carried one'] else 'nobody of his team carried the right removal'
            nochance[k] += 1; nochance_d[k] += died
            apart['could not take it off (no chance)'] += 1; continue
        if took: lab = 1
        elif ep['on_L'] and not landed: lab = 0
        elif not ep['on_L'] and not landed: apart['off at +3 s with no removal (ran out, or unseen)'] += 1; continue
        elif ep['on_L']: apart['a removal landed, still snared at +3 s (stayed or snared again)'] += 1; continue
        else: apart['a removal landed, off, but no snare ended within 1 s of it'] += 1; continue
        rows.append(dict(rid=rid, a=ep['a'], who=nm, cell=ep['cell'], bm=ep['bm'], lab=lab, died=died, dns=dns, t=first, kinds=ep['kinds'],
                         src=ep['src'], by=[l[2] for l in landed], self_=any(l[3] for l in landed),
                         ready=[r for r in ep['ready'] if r[2]]))
pr('\n## The episodes')
for k, v in apart.items(): pr(f'  {k}: {v}')
pr(f'  COUNTED (the choice existed, taken off or still on): {len(rows)} in {len({r["rid"] for r in rows})} games: taken off {sum(r["lab"] for r in rows)}, still on {sum(1 - r["lab"] for r in rows)}')
pr('\n## Could not take it off (no chance), a count: episodes | died in (L, first+12]')
for k, v in nochance.most_common(): pr(f'  {k}: {v} | {nochance_d[k]} ({100 * nochance_d[k] / v:.1f}%)')

def rd(rows, skey, y, w=None):
    """Mantel-Haenszel risk difference still on (lab 0) less taken off (lab 1) inside strata"""
    S = C.defaultdict(lambda: [0, 0, 0, 0])
    for r in rows:
        s = S[skey(r)]
        if r['lab']: s[0] += 1; s[1] += r[y]
        else: s[2] += 1; s[3] += r[y]
    num = den = 0.0; n1 = n0 = d1 = d0 = 0
    for n_t, d_t, n_o, d_o in S.values():
        if n_t and n_o:
            wt = n_t * n_o / (n_t + n_o); num += wt * (d_o / n_o - d_t / n_t); den += wt
            n1 += n_t; n0 += n_o; d1 += d_t; d0 += d_o
    return (num / den if den else float('nan')), n1, n0, d1, d0

def test(rows, skey, y, NB=2000, seed=14):
    obs, n1, n0, d1, d0 = rd(rows, skey, y)
    rng = random.Random(seed)
    G = C.defaultdict(list)
    for r in rows: G[r['rid']].append(r)
    gs = list(G)
    bs = []
    for _ in range(NB):
        smp = [r for g in (rng.choice(gs) for _ in gs) for r in G[g]]
        bs.append(rd(smp, skey, y)[0])
    lo, hi = np.nanpercentile(bs, [2.5, 97.5])
    St = C.defaultdict(list)
    for r in rows: St[skey(r)].append(r)
    cnt = 0
    for _ in range(NB):
        sh = []
        for L_ in St.values():
            labs = [r['lab'] for r in L_]; rng.shuffle(labs)
            sh += [dict(r, lab=l) for r, l in zip(L_, labs)]
        if abs(rd(sh, skey, y)[0]) >= abs(obs): cnt += 1
    p = (cnt + 1) / (NB + 1)
    return obs, lo, hi, p, n1, n0, d1, d0

def verdict(obs, lo, hi, p, n1, n0, across=False):
    if n1 < 30 or n0 < 30: return 'too few'
    a, b = p < 0.05, (lo > 0 or hi < 0)
    v = 'holds' if a and b else 'leans' if a or b else 'no difference'
    if across and v == 'holds': v = 'leans (across games only)'
    return v

pr('\n## The comparison: his death in (L, first + 12], still on at +3 s less taken off (a positive figure: still on dies more)')
pr('   pool | held | taken off n (deaths) | still on n (deaths) | figure (95% by game; shuffle p) | verdict')
for pool, P in (('all', rows), ('in his monks\' reach at s0', [r for r in rows if r['cell'] == 'i']), ('out of reach', [r for r in rows if r['cell'] == 'o']),
                ('Crippled only', [r for r in rows if r['kinds'] == ['cond']]), ('a hex snare only', [r for r in rows if r['kinds'] == ['hex']])):
    for y, ylab in (('died', 'death'), ('dns', 'death with no spike')):
        for held, sk, across in (('the same player, the same match, reach cell', lambda r: (r['rid'], r['a'], r['cell']), False),
                                 ('across games: reach cell and backline monk', lambda r: (r['cell'], r['bm']), True)):
            if not P: continue
            o, lo, hi, p, n1, n0, d1, d0 = test(P, sk, y, NB=1000 if len(P) > 3000 else 2000)
            pr(f'  {pool} | {ylab} | {held} | {n1} ({d1}) | {n0} ({d0}) | {o:+.3f} ({lo:+.3f} to {hi:+.3f}; p {p:.3f}) | {verdict(o, lo, hi, p, n1, n0, across)}')
pr('\n## Raw rates (no holding), beside: taken off | still on')
for pool, P in (('all', rows), ('in reach', [r for r in rows if r['cell'] == 'i']), ('out of reach', [r for r in rows if r['cell'] == 'o'])):
    T_ = [r for r in P if r['lab']]; O_ = [r for r in P if not r['lab']]
    if T_ and O_: pr(f'  {pool}: died {100 * np.mean([r["died"] for r in T_]):.1f}% of {len(T_)} | {100 * np.mean([r["died"] for r in O_]):.1f}% of {len(O_)}; no spike {100 * np.mean([r["dns"] for r in T_]):.1f}% | {100 * np.mean([r["dns"] for r in O_]):.1f}%')
pr('\n## Who took it off (taken off episodes): the removal | by himself')
pr('  ' + ', '.join(f'{k} {v}' for k, v in C.Counter(b for r in rows if r['lab'] for b in set(r['by'])).most_common(12)) + f'; by himself {sum(r["self_"] for r in rows if r["lab"])}')
pr('## The snare (all counted): ' + ', '.join(f'{k} {v}' for k, v in C.Counter(s for r in rows for s in r['src']).most_common(10)))
rr = random.Random(14)
for lab, nmx in ((1, 'taken off'), (0, 'still on')):
    pr(f'\n## Ten {nmx} (seed 14)')
    for r in rr.sample([r for r in rows if r['lab'] == lab], min(10, sum(1 for r in rows if r['lab'] == lab))):
        pr(f'  {link(r["rid"], r["t"])}: {r["who"]}, {"/".join(r["src"])}, reach {r["cell"]}, ' + (f'off by {", ".join(r["by"])}' if lab else
           f'ready: {len(r["ready"])} chance(s)') + f'; died {"yes" if r["died"] else "no"}' + (' (no spike)' if r['dns'] else ''))
pickle.dump(rows, open(os.path.join(os.path.dirname(sys.argv[3]), 'n2b_removal_rows.pkl'), 'wb'))
