"""N6c on the lane's own rule (batch read 7, section 3): reads the Lane pass's held2.pkl only, no engine run.
out = a player who stood inside his own base at some second of the held stretch and is past its doors at +15 s (out_rule).
Results (stand back, flag in, deaths in 60/120 s) are stored, not printed.
Usage: count2.py <held2.pkl> <tolkano_ids.json> examples | count | ten | nine | trace"""
import pickle, json, sys, io, random, collections as C
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
R = pickle.load(open(sys.argv[1], 'rb')); TOL = json.load(open(sys.argv[2], encoding='utf-8'))['matches']
def mmss(t): t = int(round(t)); return f"{t // 60}:{t % 60:02d}"
def tol(rid, t):
    e = TOL.get(rid); return (f"{e['url']} at {mmss(t)}" + ('' if e.get('confirmed') else ' (unconfirmed)')) if e else f"https://gvg.report/report/{rid} at {mmss(t)} (no Tolkano match)"
ob = lambda n: '0 or 1' if n <= 1 else '2 or 3' if n <= 3 else '4 or 5' if n <= 5 else '6 or more'
BANDS = ('0 or 1', '2 or 3', '4 or 5', '6 or more')
lost = lambda e: [(round(t, 1), r) for t, r in e['lost_since_hold']] + [(t, k) for t, k in e['pit_lost_since_hold']]
EX = {'bdaa145f-1471-57b3-ab2f-a04f090b7abb': 'TFS v 옷옷옷옷 0:36 (R-478, the review key): he reads four or five out of the back door, the Warrior (0:41) and a pit NPC lost first: a break-out, not met',
      '427c825b-7e7f-54f4-aba9-7de41c9fcbaf': 'cope v Team 9:56 (R-478): Team held; a knight lost, then Team went out: a break-out, not met'}
def line(rid, h, e, full=False):
    v = R[rid]; tm = h['tm']
    s = (f"{v['tag'][tm]} held v {v['tag'][3 - tm]} ({v['map']}): held {mmss(h['a'])} to {mmss(h['b'])}; first out {mmss(e['s'])} {e['first']};"
         f" +15 s {mmss(e['label_s'])}: OUT {e['out_rule']} (of {e['in_hold_n']} who stood in the base during the hold; {e['alive_L']} alive; the mended reading's whole team gave {e['out_all_L']});"
         f" lost since the hold began {sorted(lost(e)) or 'nothing'}; died on the way {e['died_way'] or 'nobody'}; after the stretch ended {e['after_hold']};"
         f" split out {e['split_out']}; main team {e['main_L']}; stand {e['stand_L']}")
    s += f"\n      out: {'; '.join(e['out_rule_who']) or 'nobody'}\n      never in the base during the hold: {'; '.join(e['never_in']) or 'nobody'}"
    if full:
        s += f"\n      {tol(rid, e['s'])} (first crossing; label second {mmss(e['label_s'])})   report {rid}"
        for t in (tm, 3 - tm): s += f"\n      {v['tag'][t]} at {mmss(e['label_s'])}: " + '; '.join(e['who_where_L'][t])
    return s
X = [(r, h, e) for r, v in R.items() if 'error' not in v and 'skip' not in v for h in v['held'] for e in h['crossings']]
XK = [(r, h, e) for r, h, e in X if 'label_s' in e]
mode = sys.argv[3]
if mode == 'examples':
    for rid, said in EX.items():
        v = R[rid]; print(f"\n# {said}\n  game {rid}")
        for h in v['held']:
            print(f"  held: {v['tag'][h['tm']]} {mmss(h['a'])} to {mmss(h['b'])}; in the base at some second of it: {h['in_hold']}" + ('' if h['crossings'] else ' (no crossing)'))
            for e in h['crossings']:
                if 'label_s' not in e: print(f"    first out {mmss(e['s'])}: match over before +15 s"); continue
                print(f"    -> {ob(e['out_rule'])} out, " + ('nothing lost' if not lost(e) else 'lost first') + (': a break-out' if e['out_rule'] >= 4 else ': not a break-out (under four)') + ('' if e['out_rule'] < 4 else ', not met' if lost(e) else ', met'))
                print('    ' + line(rid, h, e))
elif mode == 'trace':
    for rid in EX:
        v = R[rid]
        for h in v['held']:
            if 'trace' not in h: continue
            print(f"\n# {v['tag'][h['tm']]} held {mmss(h['a'])} to {mmss(h['b'])}, every 2 s")
            for u, row in sorted(h['trace'].items()): print(f"  {mmss(u)}: " + '; '.join(row))
elif mode == 'count':
    HS = [(r, h) for r, v in R.items() if 'error' not in v and 'skip' not in v for h in v['held']]
    print('Games read', len(R), '; errors', sum('error' in v for v in R.values()), '; no labelled hall', sum('skip' in v for v in R.values()))
    print('Held stretches:', len(HS), 'in', len({r for r, h in HS}), 'games; no crossing in the stretch + 30 s:', sum(not h['crossings'] for r, h in HS))
    print('Crossings:', len(X), 'in', len({r for r, h, e in X}), 'games; set apart, match over before +15 s:', len(X) - len(XK))
    print('COUNTED:', len(XK), 'in', len({r for r, h, e in XK}), 'games; first crossing inside the stretch', sum(not e['after_hold'] for r, h, e in XK), ', after it ended', sum(e['after_hold'] for r, h, e in XK))
    print('\nOut at +15 s on the lane\'s rule x lost since the hold began (players or pit NPCs, R-478):')
    print(f"  {'out':10} {'all':>5} {'nothing lost':>13} {'lost':>5} | {'died on way':>11} | split out | main<=3 | games")
    for b in BANDS:
        S = [(r, h, e) for r, h, e in XK if ob(e['out_rule']) == b]
        print(f"  {b:10} {len(S):5} {sum(not lost(e) for r, h, e in S):13} {sum(bool(lost(e)) for r, h, e in S):5} | {sum(bool(e['died_way']) for r, h, e in S):11} | {sum(e['split_out'] for r, h, e in S):9} | {sum(e['main_L'] <= 3 for r, h, e in S):7} | {len({r for r, h, e in S})}")
    cell = lambda e: ob(e['out_rule']) == '4 or 5' and not lost(e)
    print('\n  his cell, four or five out with nothing lost:', sum(cell(e) for r, h, e in XK), '; clean of round 10 (no split out, main team over three):', sum(cell(e) and not e['split_out'] and e['main_L'] > 3 for r, h, e in XK))
    sh = [(r, h, e) for r, h, e in XK if R[r]['over'] - e['label_s'] < 90]
    print('  under 90 s left at +15 s (kept apart):', len(sh), '; of them in his cell:', sum(cell(e) for r, h, e in sh))
    print('  the mended reading (whole team) against the rule, by band:', dict(sorted(C.Counter((ob(e['out_all_L']), ob(e['out_rule'])) for r, h, e in XK).items())))
    print('  players out at +15 s who never stood in the base during the hold (left out by the rule), over all crossings:', sum(e['out_all_L'] - e['out_rule'] for r, h, e in XK))
elif mode in ('ten', 'nine'):
    random.seed(6169)
    cells = [('Four or five out, nothing lost since the hold began (his line: a break-out)', lambda e: ob(e['out_rule']) == '4 or 5' and not lost(e)),
             ('Four or five out, something lost first (his line: not met)', lambda e: ob(e['out_rule']) == '4 or 5' and lost(e)),
             ('Two or three out (not enough, his line)', lambda e: ob(e['out_rule']) == '2 or 3')]
    if mode == 'nine': cells = [('His cell clean of round 10 (no split out, main team over three)', lambda e: ob(e['out_rule']) == '4 or 5' and not lost(e) and not e['split_out'] and e['main_L'] > 3)]
    for name, f in cells:
        S = [x for x in XK if f(x[2])]
        k = len(S) if mode == 'nine' else min(10, len(S))
        print(f"\n## {name}: {len(S)}; {'all' if k == len(S) else 'ten drawn'}")
        for r, h, e in random.sample(S, k): print('- ' + line(r, h, e, full=True))
