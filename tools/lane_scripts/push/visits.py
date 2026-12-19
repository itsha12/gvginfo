"""Job A (round 12): the facts of every second of every player's visit to the other team's ground by the front, over many games.
The same facts as the count on his 31 marks (a1.py): where he stands, his walk to their Lord, their flagger and what he is doing
(the hole in the flag state filled from the run records), what he hits, and each of their living players. No reading is made here.
Also every front door, back door and pit visit's span, and the engine's own plays. Run: lane-pass.yml, games=dev."""
import sys, os, math, pickle, collections, time, traceback
import common, jobs
from replaylib import Match
from state import GameState
from scoreboard import Scoreboard
from moments import Moments
GAP = common.SPLIT_GAP_S; d2 = math.dist


def game(rid):
    st = GameState(Match.from_branch(rid)); M = Moments(st, Scoreboard(st)); m, T, nm = M.m, M.T, M.m.roles; hall = M.hall
    up = lambda a, u: 0 <= u <= T and bool(M.AL[a][u]) and bool(M.P[a][u])
    FR = jobs._flag_rows(M); S0 = {}
    for tm in st.teams:
        run = collections.defaultdict(set)
        for f in FR:
            if f['tm'] != tm: continue
            b = next((x for x in st.players[tm] if nm[x] == f['runner']), None)
            if b is None: continue
            for u in range(max(int(min(f.get('off', f['s0']), f['s0'])), 0), min(int(f['pick']), T) + 1):
                if up(b, u) and not M.carrying(b, u): run[u].add(b)
        for q in M.run_starts():
            if q['tm'] != tm: continue
            v = [x for x in (q['set_off'], q['waited'], q['pickup']) if x is not None]
            for u in range(max(int(min(v)), 0), min(int(q['pickup']), T) + 1):
                if up(q['a'], u) and not M.carrying(q['a'], u): run[u].add(q['a'])
        S0[tm] = run
    hz = collections.defaultdict(list)
    for e in m.o['ev']:
        if e[1] in ('dm', 'af', 'sa') and e[2] in M.P: hz[(e[2], int(e[0] / 10))].append((e[1], e[3]))
    R = dict(T=T, tag=dict(m.tag) if isinstance(m.tag, dict) else m.tag, names={a: nm[a] for t in st.teams for a in st.players[t]}, players={t: list(st.players[t]) for t in st.teams},
             side=dict(st.side), deaths={a: list(st.death_times.get(a, [])) for t in st.teams for a in st.players[t]}, visits=[])
    for tm in st.teams:
        foe = 3 - tm; side = st.side[foe]; F = hall.to(hall.lord[side])
        w = lambda a, u: F.get(hall.snap(M.P[a][u])) if up(a, u) else None
        for a in st.players[tm]:
            vis = []
            for u in (u for u in range(T + 1) if up(a, u) and M._deep(a, u)):
                if vis and u - vis[-1][1] <= GAP and all(up(a, x) for x in range(vis[-1][1], u)): vis[-1][1] = u
                else: vis.append([u, u])
            for v0, v1 in vis:
                if v1 - v0 < 5: continue
                pl = [M._deep(a, u) for u in range(v0, v1 + 1) if up(a, u) and M._deep(a, u)]
                way = next((k.split()[0] for k in pl if k.startswith(('front', 'back'))), None) or (M.lane(a, v0) or 'none')
                V = dict(a=a, tm=tm, name=nm[a], v0=v0, v1=v1, way=way, died=any(abs(td - v1) <= 2 for td in st.death_times.get(a, [])), rows=[])
                if True:      # (job P1: the back-door visits too)
                    for u in range(v0, v1 + 1):
                        if not up(a, u): continue
                        fl = []
                        for b in st.players[foe]:
                            if not up(b, u): continue
                            s = M._flagger(b, foe, u, pushed=True)
                            k = 'carrying' if s == 'carrying' else 'fetching' if s else 'fetching, hole' if b in S0[foe].get(u, ()) else 'last' if b == M.flag_player(foe, u) else None
                            if k: fl.append((b, k, round(d2(M.P[a][u], M.P[b][u])), w(b, u), M.place_at(b, u)))
                        hit = []
                        for e, y in hz.get((a, u), ()):
                            if y in M.P and m.team(y) == foe: hit.append(('flagger' if any(b == y and k != 'last' for b, k, *_ in fl) else 'last' if any(b == y for b, *_ in fl) else 'player', y, e))
                            elif isinstance(y, int) and y in st.geo.npcs and st.geo.npcs[y]['team'] == foe: hit.append(('pit' if st.geo.npcs[y].get('pit') else 'outer', y, e))
                            elif isinstance(y, int) and y < len(m.A) and m.A[y].get('npc') == 'footman' and m.A[y].get('team') == foe: hit.append(('foot', y, e))
                        foes = [(b, w(b, u), round(d2(M.P[a][u], M.P[b][u])), tuple(M.P[b][u])) for b in st.players[foe] if up(b, u)]
                        V['rows'].append(dict(u=u, place=M._deep(a, u), at=M.place_at(a, u), w=w(a, u), p=tuple(M.P[a][u]), fl=fl, hit=hit, foes=foes))
                R['visits'].append(V)
    R['flagger'] = {t: {u: dict(x) for u, x in F.items()} for t, F in M.flagger_seconds().items()}      # (job P1: who is each team's flagger, the stored fact of ENGINE_NOTES 72)
    R['carry'] = {a: [u for u in range(T + 1) if up(a, u) and M.carrying(a, u)] for t in st.teams for a in st.players[t]}
    R['stretches'] = M.flagger_stretches()                                # who the flagger is and whether his pickup was a run, a part-run (R-535) or a flag held at home (R-576)
    R['lives'] = [dict(team=L['team'], start=L.get('start'), end=L.get('end'), how=L.get('how'), carries=[(c[0], c[1], M.carry_to(c, [L])) for c in L['carries']]) for L in M.flag_lives()]
    R['part'] = {a: [u for u in range(T + 1) if M.part_run_at(a, u)] for t in st.teams for a in st.players[t]}
    R['held'] = {a: [u for u in range(T + 1) if M.held_at(a, u)] for t in st.teams for a in st.players[t]}
    R['attempts'] = [{k: x.get(k) for k in ('tm', 'kind', 't_in', 't1', 'end', 'ids')} for x in M.attempts()]
    R['pushes'] = [{k: x.get(k) for k in ('tm', 't', 't1', 'flagger', 'doing', 'ids', 'main', 'died', 'dropped')} for x in M.flag_pushes()]
    return R


if __name__ == '__main__':
    out = {}; bad = 0
    for rid in [l.strip() for l in open(sys.argv[1]) if l.strip()]:
        z = time.time()
        try: out[rid] = game(rid)
        except Exception as e: out[rid] = dict(error=f'{type(e).__name__}: {e}'); bad += 1; traceback.print_exc()
        print(rid[:8], round(time.time() - z), 's', flush=True)
    os.makedirs(sys.argv[2], exist_ok=True); pickle.dump(out, open(os.path.join(sys.argv[2], 'visits.pkl'), 'wb'))
    if bad: sys.exit(f'{bad} games failed')
