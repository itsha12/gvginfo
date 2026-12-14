"""N6b's 22 (Fable Analysis 69's batch read 7, section 3): the base res moments with another team's player in casting range of the
shrine as it lands, in which the waiting team lost a player at the shrine (within 2,500 of it) in the 15 s after the res.
From lane N6's case file (n6b_cases.pkl, the pass on main's engine at f875426d / 20a308c); no new pass. Who dealt the damage to each
waiter who died comes from the stored replay's death recap (gvg.report's "who dealt the damage in the 5 s before the death"), one
lookup a death, no per-second reading. Usage: print22.py <n6b_cases.pkl> <tolkano_ids.json> > out.txt"""
import sys, io, json, gzip, pickle, subprocess
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
d = pickle.load(open(sys.argv[1], 'rb'))['b']
TOL = json.load(open(sys.argv[2], encoding='utf-8'))['matches']
IDX = json.loads(subprocess.check_output(["git", "show", "origin/replays:index.json"]))
at = lambda L: [x for x in L if x[2] is not None and x[2] <= 2500]
S = [(r, x) for r, x in d if x['near'] > 0 and at(x['deaths_foe_15'])]
def mmss(t): t = int(t); return f"{t // 60}:{t % 60:02d}"
def tol(rid, t):
    e = TOL.get(rid)
    return (f"{e['url']} at {mmss(t)}" + ('' if e.get('confirmed') else ' (unconfirmed)')) if e else f"https://gvg.report/report/{rid} at {mmss(t)} (no Tolkano match)"
cache = {}
def rep(rid):
    if rid not in cache:
        cache[rid] = json.loads(gzip.decompress(subprocess.check_output(["git", "show", "origin/replays:" + IDX['matches'][rid]['file']])))
    return cache[rid]
def dead_at(tr, t10):          # the track's state at the sample nearest before t (tenths)
    i = max((k for k, tt in enumerate(tr['t']) if tt <= t10), default=None)
    return None if i is None else tr['st'][i] == 'd' or tr['hp'][i] == 0
def kind(ag, tm, back):
    n = ag['n']
    if ag.get('player'):
        pn = f"{n} [{ag.get('p')}/{ag.get('s')}]"
        if ag['team'] == tm: return f"{pn} (resed)" if ag['_i'] in back else f"{pn} (already alive)"
        return f"{pn} (own team)"
    for k in ('Guild Lord', 'Bodyguard', 'Knight', 'Archer', 'Footman'):
        if n.startswith(k): return k + ('' if ag['team'] == tm else ' (own team)')
    return n
print(f"N6b's 22: {len(S)} res moments, {sum(len(at(x['deaths_foe_15'])) for r, x in S)} deaths at the shrine in 15 s; "
      f"one waiter only (of the 161 one-player cases): {sum(x['near'] == 1 for r, x in S)}\n")
most = {}
summ = {'resed': 0, 'already alive': 0, 'pit NPC': 0, 'Lord': 0, 'own team': 0, 'no source': 0, 'other': 0}
for i, (r, x) in enumerate(sorted(S, key=lambda z: (rep(z[0])['meta']['started'], z[1]['B'])), 1):
    m = rep(r); tm, foe, B = x['tm'], 3 - x['tm'], x['B']
    ags = m['agents']
    for k, a in enumerate(ags): a['_i'] = k
    tag = {t['id']: t['tag'] for t in m['meta']['teams']}
    # who came back at this res: players of tm dead at B-6 and alive by B+4 (the case file's rule, from the tracks)
    back = {k for k, a in enumerate(ags) if a.get('player') and a['team'] == tm and str(k) in m['tracks']
            and dead_at(m['tracks'][str(k)], (B - 6) * 10) and not dead_at(m['tracks'][str(k)], (B + 4) * 10)}
    print(f"{i}. {tag[foe]} waiting at {tag[tm]}'s shrine ({m['meta']['map']}), res {mmss(B)}" + ("   [ONE WAITER: of the 161]" if x['near'] == 1 else ''))
    print(f"   {tol(r, B)}   report {r}")
    print(f"   waited (in casting range, 1,250): {x['near']}: {', '.join(x['near_roles'])}; nearest {x['near_min']}; within 2,500: {x['near_2r']}")
    if len(back) != x['back']: print(f"   (the tracks give {len(back)} back, the case file {x['back']})")
    print(f"   came back at this res: {x['back']}" + (f" ({', '.join(ags[k]['n'] for k in sorted(back))})" if back else '') )
    for td, role, dist in at(x['deaths_foe_15']):
        rec = min((z for z in m['deaths'] if ags[z['who']].get('team') == foe), key=lambda z: abs(z['t'] - td * 10), default=None)
        src, bycat = [], {}
        if rec and abs(rec['t'] - td * 10) <= 15:
            tot = {}
            for f in rec['from']: tot[f['a']] = tot.get(f['a'], 0) + f['dmg']
            for a, dmg in sorted(tot.items(), key=lambda z: -z[1]):
                k = 'no source (degen, conditions)' if a is None else kind(ags[a], tm, back); src.append(f"{k} {round(dmg)}")
                cat = ('resed' if '(resed)' in k else 'already alive' if 'already alive' in k else 'own team' if 'own team' in k else 'no source' if a is None
                       else 'Lord' if k == 'Guild Lord' else 'pit NPC' if k in ('Bodyguard', 'Knight', 'Archer', 'Footman') else 'other')
                summ[cat] += round(dmg); bycat[cat] = bycat.get(cat, 0) + dmg
        top = max(bycat, key=bycat.get) if bycat else 'no recap'
        most[top] = most.get(top, 0) + 1
        print(f"   died: {role}{' (one of the waiters)' if role in x['near_roles'] else ' (not in casting range at the res)'} at {mmss(td)}, {td - B:.1f} s after the res, {dist} from the shrine; most damage from: {top}; damage in his last 5 s: "
              + ('; '.join(src) if src else 'no recap found'))
    later = [z for z in x['deaths_foe_30'] if z not in x['deaths_foe_15']]
    if later: print(f"   also dead 15 to 30 s after: " + '; '.join(f"{ro} at {mmss(t)} ({dd} from the shrine)" for t, ro, dd in later))
    if x['deaths_tm_15']: print(f"   {tag[tm]} (the resed team) lost in 15 s: " + '; '.join(f"{ro} at {mmss(t)} ({dd} from the shrine)" for t, ro, dd in x['deaths_tm_15']))
    print()
print("Damage in the waiters' last 5 s, all 27 deaths, by source (resed = came back at this res; already alive = the resed team's players who were up before it):", summ)
print("Each death by the source of most of its damage:", most)
