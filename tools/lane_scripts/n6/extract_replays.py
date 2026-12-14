"""N6 stage 2: one light pass over the stored replays of the counted games (Moments only: positions, places, main team; no play told).
Usage (lane pass, .github/workflows/lane-pass.yml): extract_replays.py <ids file> <out dir> [held]. Writes rep.pkl (or held.pkl) {rid: {...}}.
Input plays_n6.pkl in $LANE_INPUTS. Adapted for GitHub's machines from the local version (14 Dec)."""
import sys, os, json, gzip, subprocess, pickle, time, math, collections
REPO = os.environ['LANE_REPO']
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, REPO + '/tools/replay_analysis'); os.chdir(REPO + '/tools/replay_analysis')
from replaylib import Match
from state import GameState
import moments, jobs
from common import CAST_R
IDX = json.loads(subprocess.check_output(["git", "-C", REPO, "show", "origin/replays:index.json"]))
PL = pickle.load(open(os.path.join(os.environ['LANE_INPUTS'], 'plays_n6.pkl'), 'rb'))
K, OUT = os.environ.get('LANE_PART', '0'), sys.argv[2]
HELD_ONLY = 'held' in sys.argv[3:]      # the mend of 13 Dec (his examples, R-478): rerun the held part alone
ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
if os.environ.get('N6_RIDS'): ids = os.environ['N6_RIDS'].split(',')      # one-match traces (his examples)
IN_HOLD = ("pit", "base", "front door", "back door")          # jobs.pinned_plays: out past its doors = not on these of its own side

def load(rid):
    raw = subprocess.check_output(["git", "-C", REPO, "show", "origin/replays:" + IDX["matches"][rid]["file"]])
    m = Match(json.loads(gzip.decompress(raw))); m._src = ("branch", rid, REPO, IDX["matches"][rid]); return m

def one(rid):
    m = load(rid); st = GameState(m); M = moments.Moments(st)
    T, over, hall = M.T, M.over, st.hall
    o = {"T": T, "over": over, "hall": None if hall is None else st.geo.map_id, "map": PL[rid]['meta'].get('map'), "tag": {1: m.tag[1], 2: m.tag[2]},
         "side": dict(st.side), "n": {tm: len(st.players[tm]) for tm in (1, 2)}}
    if hall is None: o["skip"] = "no labelled hall"; return o
    AL, P = M.AL, M.P
    sec = lambda u: min(max(int(u), 0), T)
    role = lambda a: m.roles[a]
    shrine = {tm: hall.res.get(st.side[tm]) if tm in st.side else None for tm in (1, 2)}
    deaths = {tm: sorted((td, a) for a in st.players[tm] for td in st.death_times.get(a, []) if td < over) for tm in (1, 2)}
    npcd = M._npc_deaths()
    def place(a, u):
        u = sec(u)
        if not P[a][u]: return None
        return M.place_at(a, u)
    def cat(tm, pl):                                       # the place of a player of team tm, in the lane's words
        if pl is None: return "unknown"
        k, s = pl
        if k in ("stand", "greater stand"): return "the stand"
        if k == "field": return "field, own side" if s == st.side.get(tm) else "field, their side"
        return "own base ground" if s == st.side.get(tm) else "their base ground"
    def deathplace(a, td):
        for u in range(int(td), max(int(td) - 6, -1), -1):
            if P[a][sec(u)]: return M.place_at(a, sec(u))
        return None
    def who_where(u):
        u = sec(u); r = {}
        for tm in (1, 2):
            r[tm] = [f"{role(a)}@{('/'.join(str(x) for x in M.place_at(a, u))) if AL[a][u] and P[a][u] else 'DEAD'}" for a in st.players[tm]]
        return r
    caps = [(t, tm) for t, tm in st.caps if t < over]
    stand = lambda tm, u: (lambda w: 'own' if w == tm else 'enemy' if w == 3 - tm else 'nobody')(st.stand_owner(sec(u) + 0.999)[0])
    dead_since = lambda tm, a, b: [(round(td, 1), role(x)) for td, x in deaths[tm] if a < td <= b]
    def step(tm, u):
        try: return M._main_step(tm, sec(u))[0]
        except Exception: return None
    # ---------- N6a wipes
    W = []
    if HELD_ONLY: o['wipes'], o['res'] = [], []; st_skip = True
    else: st_skip = False
    for tm in ((1, 2) if not st_skip else ()):
        pls = st.players[tm]; foe = 3 - tm
        u = 1
        while u < over:
            if all(not AL[a][u] for a in pls) and all(any(td <= u + 0.5 for td, x in deaths[tm] if x == a) for a in pls):
                last = [max(td for td, x in deaths[tm] if x == a and td <= u + 0.5) for a in pls]
                res = st.next_res(u)
                dpl = [cat(tm, deathplace(a, td)) for a, td in zip(pls, last)]
                lastpl = dpl[max(range(len(pls)), key=lambda i: last[i])]
                rec = {"tm": tm, "u": u, "res": res, "to_res": res - u, "left": over - u, "first_death": round(min(last), 1), "last_death": round(max(last), 1),
                       "places": dict(collections.Counter(dpl)), "place": collections.Counter(dpl).most_common(1)[0][0], "last_place": lastpl,
                       "win_alive": sum(AL[a][u] for a in st.players[foe])}
                L = u + 20
                if L < over:
                    rec["label_s"] = L
                    rec["win_step"] = step(foe, L)
                    liv = [a for a in st.players[foe] if AL[a][L]]
                    rec["win_alive_L"] = len(liv)
                    rec["win_on_base"] = sum(1 for a in liv if P[a][L] and M._deep(a, L) in M.base_zones())
                    rec["win_main_L"] = len([a for a in M.main_team(foe, L) if AL[a][L]])
                    rec["who_where_L"] = who_where(L)
                # results (stored; not printed in the count)
                rec["npc_before_res"] = [(round(x, 1), kd) for x, k2, kd in npcd if k2 == tm and u < x <= res]
                rec["kills_after_res"] = {w: len(dead_since(tm, res, res + w)) for w in (30, 60)}
                rec["own_deaths"] = {w: len(dead_since(foe, L, res + w)) for w in (30, 60)}
                rec["caps"] = [(round(t, 1), c) for t, c in caps if L < t <= res + 60]
                rec["morale_loser"] = {w: sum(st.morale(a, sec(res + w)) for a in pls) for w in (0, 30, 60)}
                liv_b = [a for a in st.players[foe] if AL[a][sec(res)] and P[a][sec(res)]]
                rec["at_shrine"] = sorted(round(math.dist(P[a][sec(res)], shrine[tm])) for a in liv_b) if shrine[tm] else None
                rec["at_shrine_n"] = None if not shrine[tm] else sum(1 for a in liv_b if math.dist(P[a][sec(res)], shrine[tm]) <= CAST_R)
                rec["at_shrine_died15"] = len(dead_since(foe, res, res + 15))
                rec["who_where_res"] = who_where(res) if res < over else None
                rec["ended_before_res"] = res >= over
                W.append(rec)
                u = res + 1
            else: u += 1
    if not st_skip: o["wipes"] = W
    # ---------- N6b every base res
    R = []
    for B in (st.res_marks(over) if not st_skip else []):
        if B + 20 >= over - jobs.SPLIT_STEP: continue
        for tm in (1, 2):
            foe = 3 - tm
            back = [a for a in st.players[tm] if not AL[a][sec(B - 6)] and any(AL[a][x] for x in range(sec(B - 3), sec(B + 4) + 1))]
            if not back or not shrine[tm]: continue
            liv = [a for a in st.players[foe] if AL[a][sec(B)] and P[a][sec(B)]]
            dist = {a: math.dist(P[a][sec(B)], shrine[tm]) for a in liv}
            near = [a for a in liv if dist[a] <= CAST_R]
            def dd(team, a, b, r=None):
                out = []
                for td, x in deaths[team]:
                    if a < td <= b:
                        pl = None
                        for v in range(int(td), max(int(td) - 6, -1), -1):
                            if P[x][sec(v)]: pl = P[x][sec(v)]; break
                        out.append((round(td, 1), role(x), None if pl is None else round(math.dist(pl, shrine[tm]))))
                return out
            R.append({"B": B, "tm": tm, "back": len(back), "near": len(near), "near_roles": [role(a) for a in near], "near_min": round(min(dist.values())) if dist else None,
                      "near_2r": sum(1 for a in liv if dist[a] <= 2 * CAST_R), "deaths_foe_15": dd(foe, B, B + 15), "deaths_tm_15": dd(tm, B, B + 15),
                      "deaths_foe_30": dd(foe, B, B + 30), "deaths_tm_30": dd(tm, B, B + 30)})
    if not st_skip: o["res"] = R
    # ---------- N6c held in, and each crossing out
    H = []
    for tm, a, b in jobs.pinned(M):
        foe = 3 - tm; own = st.side.get(tm)
        def isin(x, u): return AL[x][u] and P[x][u] and (lambda pl: pl[1] == own and pl[0] in IN_HOLD)(M.place_at(x, u))
        def isout(x, u): return AL[x][u] and P[x][u] and not isin(x, u)
        ev, u, hi = [], a + 1, min(b + 30, over - 1)
        while u <= hi:
            cross = [x for x in st.players[tm] if isin(x, u - 1) and isout(x, u)]
            if not cross: u += 1; continue
            grp = [x for x in st.players[tm] if isin(x, u - 1)]          # the held group at the second before
            L = u + 15
            e = {"s": u, "first": [role(x) for x in cross], "held_group": len(grp)}
            if L < over:
                outL = [x for x in grp if isout(x, sec(L))]
                e.update(label_s=L, out_L=len(outL), out_all_L=sum(1 for x in st.players[tm] if isout(x, sec(L))),
                         died_way=dead_since(tm, u - 1, L), lost_since_hold=dead_since(tm, a - 1, L), pit_lost_since_hold=[(round(x, 1), kd) for x, k2, kd in npcd if k2 == tm and kd in ('knight', 'archer', 'bodyguard') and a <= x <= L], after_hold=u > b,
                         split_out=any(lo <= L <= hi_ for k_, sd, lo, hi_ in PL[rid]['splits'] if sd == 'attacker'),
                         main_L=len([x for x in M.main_team(tm, sec(L)) if AL[x][sec(L)]]), step_L=step(tm, L), foe_step_L=step(foe, L),
                         alive_L=sum(AL[x][sec(L)] for x in st.players[tm]), foe_alive_L=sum(AL[x][sec(L)] for x in st.players[foe]),
                         stand_L=stand(tm, L), who_where_L=who_where(L))
                # results (stored; not printed in the count)
                e["stand_back"] = next((v for v in range(L + 5, min(L + 120, over) + 1, 5) if stand(tm, v) == 'own'), None) if stand(tm, L) != 'own' else 'held already'
                e["flag_in_120"] = [round(t, 1) for t, c in caps if c == tm and L < t <= L + 120]
                e["their_caps_120"] = [round(t, 1) for t, c in caps if c == foe and L < t <= L + 120]
                e["deaths"] = {w: [len(dead_since(tm, L, L + w)), len(dead_since(foe, L, L + w))] for w in (60, 120)}
                e["pit_lost"] = {w: len([1 for x, k2, kd in npcd if k2 == tm and kd in ("knight", "archer", "bodyguard") and L < x <= L + w]) for w in (60, 120)}
                e["ended_in_120"] = over <= L + 120
            ev.append(e)
            # the next crossing only once every one of this crossing is back in or dead
            v = u + 1
            while v <= hi and any(isout(x, v) for x in grp): v += 1
            u = v + 1
        H.append({"tm": tm, "a": a, "b": b, "res_in": st.next_res(a) - a, "crossings": ev,
                  "dead_at_a": sum(1 for x in st.players[tm] if not AL[x][a])})
    o["held"] = H
    return o

out, t0 = {}, time.time()
for i, rid in enumerate(ids):
    try: out[rid] = one(rid)
    except Exception as e: out[rid] = {"error": repr(e)}
    if i % 25 == 0: print(K, i, len(ids), round(time.time() - t0), flush=True)
pickle.dump(out, open(os.path.join(OUT, f"{'held' if HELD_ONLY else 'rep'}.pkl"), 'wb'))
print('done', K, len(out), sum('error' in v for v in out.values()), round(time.time() - t0))
