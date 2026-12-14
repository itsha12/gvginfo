"""N6c, the second Lane pass (Fable Analysis 69's batch read 7, section 3): breaking out of a held base, "out" on the lane's own rule.
out = a player who stood inside his own base (pit, base, front or back door of his own side) at some second of the held stretch
(jobs.pinned's a..b) and is past its doors at +15 s. Adds no cut-off. Everything else is lane N6's mended reading, unchanged
(tools/lane_scripts/n6/extract_replays.py, held mode): crossings watched to the stretch's end + 30 s, losses counted from the hold's
start (R-478), the next crossing only once the last one's group is back in or dead.
Also stores, for his two examples, every player's place every 2 s through the hold (the stop's print, if TFS reads two out).
Usage (Lane pass): held_out.py <ids file> <out dir>. Writes held2.pkl {rid: {...}}. Input plays_n6.pkl in $LANE_INPUTS."""
import sys, os, json, gzip, subprocess, pickle, time
REPO = os.environ['LANE_REPO']
sys.path.insert(0, REPO + '/tools/replay_analysis'); os.chdir(REPO + '/tools/replay_analysis')
from replaylib import Match
from state import GameState
import moments, jobs
IDX = json.loads(subprocess.check_output(["git", "-C", REPO, "show", "origin/replays:index.json"]))
PL = pickle.load(open(os.path.join(os.environ['LANE_INPUTS'], 'plays_n6.pkl'), 'rb'))
K, OUT = os.environ.get('LANE_PART', '0'), sys.argv[2]
ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
IN_HOLD = ("pit", "base", "front door", "back door")
TRACE = {'bdaa145f-1471-57b3-ab2f-a04f090b7abb', '427c825b-7e7f-54f4-aba9-7de41c9fcbaf'}   # TFS v 옷옷옷옷, cope v Team

def load(rid):
    raw = subprocess.check_output(["git", "-C", REPO, "show", "origin/replays:" + IDX["matches"][rid]["file"]])
    m = Match(json.loads(gzip.decompress(raw))); m._src = ("branch", rid, REPO, IDX["matches"][rid]); return m

def one(rid):
    m = load(rid); st = GameState(m); M = moments.Moments(st)
    T, over, hall = M.T, M.over, st.hall
    o = {"T": T, "over": over, "map": PL[rid]['meta'].get('map'), "tag": {1: m.tag[1], 2: m.tag[2]}, "side": dict(st.side)}
    if hall is None: o["skip"] = "no labelled hall"; return o
    AL, P = M.AL, M.P
    sec = lambda u: min(max(int(u), 0), T)
    role = lambda a: m.roles[a]
    deaths = {tm: sorted((td, a) for a in st.players[tm] for td in st.death_times.get(a, []) if td < over) for tm in (1, 2)}
    npcd = M._npc_deaths()
    caps = [(t, tm) for t, tm in st.caps if t < over]
    stand = lambda tm, u: (lambda w: 'own' if w == tm else 'enemy' if w == 3 - tm else 'nobody')(st.stand_owner(sec(u) + 0.999)[0])
    dead_since = lambda tm, a, b: [(round(td, 1), role(x)) for td, x in deaths[tm] if a < td <= b]
    def where(x, u):
        u = sec(u)
        return ('/'.join(str(y) for y in M.place_at(x, u))) if AL[x][u] and P[x][u] else 'DEAD'
    def who_where(u): return {tm: [f"{role(a)}@{where(a, u)}" for a in st.players[tm]] for tm in (1, 2)}
    def step(tm, u):
        try: return M._main_step(tm, sec(u))[0]
        except Exception: return None
    H = []
    for tm, a, b in jobs.pinned(M):
        foe = 3 - tm; own = st.side.get(tm)
        def isin(x, u): return AL[x][u] and P[x][u] and (lambda pl: pl[1] == own and pl[0] in IN_HOLD)(M.place_at(x, u))
        def isout(x, u): return AL[x][u] and P[x][u] and not isin(x, u)
        # the lane's rule: who stood inside his own base at some second of the held stretch, and the first such second
        inhold = {}
        for x in st.players[tm]:
            f = next((u for u in range(sec(a), sec(b) + 1) if isin(x, u)), None)
            if f is not None: inhold[x] = f
        ev, u, hi = [], a + 1, min(b + 30, over - 1)
        while u <= hi:
            cross = [x for x in st.players[tm] if isin(x, u - 1) and isout(x, u)]
            if not cross: u += 1; continue
            grp = [x for x in st.players[tm] if isin(x, u - 1)]
            L = u + 15
            e = {"s": u, "first": [role(x) for x in cross], "held_group": len(grp)}
            if L < over:
                outR = [x for x in inhold if isout(x, sec(L))]
                never = [x for x in st.players[tm] if x not in inhold]
                e.update(label_s=L,
                         out_rule=len(outR), out_rule_who=[f"{role(x)}@{where(x, L)} (in from {inhold[x]})" for x in outR],
                         never_in=[f"{role(x)}@{where(x, L)}" for x in never], in_hold_n=len(inhold),
                         out_L=sum(1 for x in grp if isout(x, sec(L))), out_all_L=sum(1 for x in st.players[tm] if isout(x, sec(L))),
                         died_way=dead_since(tm, u - 1, L), lost_since_hold=dead_since(tm, a - 1, L),
                         pit_lost_since_hold=[(round(x, 1), kd) for x, k2, kd in npcd if k2 == tm and kd in ('knight', 'archer', 'bodyguard') and a <= x <= L],
                         after_hold=u > b,
                         split_out=any(lo <= L <= hi_ for k_, sd, lo, hi_ in PL[rid]['splits'] if sd == 'attacker'),
                         main_L=len([x for x in M.main_team(tm, sec(L)) if AL[x][sec(L)]]), step_L=step(tm, L), foe_step_L=step(foe, L),
                         alive_L=sum(AL[x][sec(L)] for x in st.players[tm]), foe_alive_L=sum(AL[x][sec(L)] for x in st.players[foe]),
                         stand_L=stand(tm, L), who_where_L=who_where(L))
                e["stand_back"] = next((v for v in range(L + 5, min(L + 120, over) + 1, 5) if stand(tm, v) == 'own'), None) if stand(tm, L) != 'own' else 'held already'
                e["flag_in_120"] = [round(t, 1) for t, c in caps if c == tm and L < t <= L + 120]
                e["their_caps_120"] = [round(t, 1) for t, c in caps if c == foe and L < t <= L + 120]
                e["deaths"] = {w: [len(dead_since(tm, L, L + w)), len(dead_since(foe, L, L + w))] for w in (60, 120)}
                e["pit_lost"] = {w: len([1 for x, k2, kd in npcd if k2 == tm and kd in ("knight", "archer", "bodyguard") and L < x <= L + w]) for w in (60, 120)}
                e["ended_in_120"] = over <= L + 120
            ev.append(e)
            v = u + 1
            while v <= hi and any(isout(x, v) for x in grp): v += 1
            u = v + 1
        rec = {"tm": tm, "a": a, "b": b, "crossings": ev, "in_hold": {role(x): f for x, f in inhold.items()},
               "dead_at_a": sum(1 for x in st.players[tm] if not AL[x][sec(a)])}
        if rid in TRACE:
            rec["trace"] = {u: [f"{role(x)}@{where(x, u)}" for x in st.players[tm]] for u in range(max(sec(a) - 6, 0), min(sec(b) + 31, T) + 1, 2)}
        H.append(rec)
    o["held"] = H
    return o

out, t0 = {}, time.time()
for i, rid in enumerate(ids):
    try: out[rid] = one(rid)
    except Exception as e: out[rid] = {"error": repr(e)}
    if i % 25 == 0: print(K, i, len(ids), round(time.time() - t0), flush=True)
pickle.dump(out, open(os.path.join(OUT, "held2.pkl"), 'wb'))
print('done', K, len(out), sum('error' in v for v in out.values()), round(time.time() - t0))
