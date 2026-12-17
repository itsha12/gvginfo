"""Round 12, job L2: two small pieces, each apart. Read-only, in memory: python3 small.py <ids file> <out dir>
A  left behind (moments.attempts' last loop): the rulings tell one player from two. R-442 is "the last player" of a main team; R-1163's "two players left on the enemy's
   side after a push is driven out are a split". The line drops one player only (`max` 1 in place of 2). No figure of ours.
B  a chase that ends (jobs.split_plays, `chased`): the record is a chase until every player of the split it chased is dead, home, or in one group with a player of his team who was
   not on that split (R-1092; "back with its team" by R-1094, `_team_groups`; "home" by Claude's reading in R-1092, "once the chased group stands in its own base"). From that second
   it is read as any other record, its players from then; with nothing left after it the record is dropped as before.
Writes small.json {rid: {"main", "A", "B", "AB": the plays, "left": the left-behind records, "chase": the chase records and the second each ended}}."""
import inspect, json, os, sys, textwrap, time, traceback
import jobs, moments
from common import SPLIT_STEP, FIGHT_LINK
from replaylib import Match
from state import GameState
from scoreboard import Scoreboard

ATT, SP = textwrap.dedent(inspect.getsource(moments.Moments.attempts)), inspect.getsource(jobs.split_plays)
LB = 'x["max"] <= 2 and any('
AL_ = '    A = [x for x in M.attempts() if x["kind"] == "split" and x.get("solo") != "other"]\n'
assert ATT.count(LB) == 1 and SP.count(AL_) == 1
CHASES = []

def chase_of(A, x):                                       # the engine's own line
    foe = 3 - x["tm"]
    return next((y for y in A if y["tm"] == foe and y["t_in"] <= x["t_in"] <= y["t1"] + 4 and x["where"] == "field" and not x["npcs"]
                 and len(set(x["ids"]) & (set(y["answer"]["ids"]) | set(y["answer"].get("went_back_ids") or []))) * 2 >= len(x["ids"])), None)

def over_at(M, y, t):
    """The second the chased split is over: each of its players dead, home or back with his team, read from his last second on it (and not before t)."""
    st, m, tm, G = M.st, M.m, y["tm"], M._team_groups()[y["tm"]]
    rest, out = [b for b in st.players[tm] if b not in y["ids"]], t
    for p, q in zip(y["ids"], y["members"]):
        for u in range(max(int(q["to"]), t), M.T + 1):
            if not M.AL[p][u]: break
            if not M.P[p][u]: continue
            k, sd = M.place_at(p, u)
            if sd == st.side.get(tm) and k in jobs.HOMEG: break
            if p in G[u] and any(G[u].get(b) == G[u][p] for b in rest): break
        else: return None
        out = max(out, u)
    return out

def chases(M, A):
    """The records as split_plays reads them: one that begins as a chase, from the second its chase is over."""
    L = []
    for x in A:
        y = chase_of(A, x)
        if y is None: L.append(x); continue
        t = over_at(M, y, int(x["t_in"]))
        row = [M.m.tag[x["tm"]], x["t_in"], x["t1"], [M.m.roles[a] for a in x["ids"]], [y["t_in"], y["t1"]], t]
        if not getattr(M, "_side_off", False): CHASES.append(row)
        if t is not None: t += -t % SPLIT_STEP
        if t is None or t >= x["t1"]: L.append(x); continue      # the chase lasts as long as the record: the line drops it as before
        ms = []
        for a, q in zip(x["ids"], x["members"]):
            sp = [[max(s, t), e] for s, e in jobs._spans(q) if e > t]
            if sp: ms.append((a, dict(q, **{"from": sp[0][0], "to": sp[-1][1], "left": sp[0][0], "start": sp[0][0], "spans": sp})))
        if not ms: L.append(x); continue
        t0 = min(q["from"] for _, q in ms)
        L.append(dict(x, t_in=t0, t0=t0, start=t0, set_out=None, ids=[a for a, _ in ms], members=[q for _, q in ms], where="was a chase"))
    return L

def build(rid, a, b):
    ns = moments.__dict__
    exec(compile(ATT.replace(LB, 'x["max"] <= 1 and any(') if a else ATT, "attempts", "exec"), ns)
    moments.Moments.attempts = ns.pop("attempts")
    js = jobs.__dict__; js["_CHASES"] = chases
    exec(compile(SP.replace(AL_, AL_ + "    A = _CHASES(M, A)\n") if b else SP, "split_plays", "exec"), js)
    CHASES.clear()
    st = GameState(Match.from_branch(rid)); M = moments.Moments(st, Scoreboard(st))
    recs = M.records(); P = jobs.plays(M, recs)
    M._two_groups = M.two_groups(jobs.split_defenders(M))
    M.two_group_plays(P, recs)
    return M, P

def way(M, p):
    """For the reading on the positions: the play's players and every other living player, by place and distance to the nearest of them, every 6 s."""
    st, r = M.st, M.m.roles
    ids = [a for a in st.players[p["tm"]] if r[a] in p["who"]]; out = []
    for u in range(max(int(p["t0"]) - 12, 0), min(int(p["t1"]) + 18, M.T) + 1, 6):
        me = [a for a in ids if M.AL[a][u] and M.P[a][u]]
        near = lambda a: min((round(moments.d(M.P[a][u], M.P[b][u])) for b in me), default=None)
        hit = sorted({r[y] if x in ids else r[x] for v in range(max(u - 3, 0), min(u + 3, M.T) + 1) for x, y in M.hits.get(v, ()) if (x in ids) != (y in ids) and (x in M.m.PL and y in M.m.PL)})
        npc = any(v in M.npc_hits.get(a, ()) for a in me for v in range(u - 3, u + 4))
        pl = lambda a: M.place_at(a, u)[0] + {st.side[p["tm"]]: "/own", st.side[3 - p["tm"]]: "/theirs"}.get(M.place_at(a, u)[1], "")
        out.append([u, {r[a]: pl(a) if a in me else "dead" for a in ids}, {r[b]: near(b) for b in st.players[p["tm"]] if b not in ids and M.AL[b][u] and M.P[b][u]},
                    {r[b]: [near(b), pl(b)] for b in st.players[3 - p["tm"]] if M.AL[b][u] and M.P[b][u]}, hit, npc])
    return out

if __name__ == "__main__":
    ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
    out, t = {}, time.time()
    for rid in ids:
        try:
            M, P = build(rid, False, False); o = {"teams": [M.m.tag[1], M.m.tag[2]], "main": P}
            o["left"] = [[M.m.tag[x["tm"]], x["t_in"], x["t1"], [M.m.roles[a] for a in x["ids"]], x["max"], x["end"]] for x in M.attempts() if x.get("left_behind")]
            base = {(p["tm"], p["t0"], p["t1"], tuple(sorted(p["who"]))) for p in P if p["play"] == "split" and p["side"] == "attacker"}
            for k, a, b in [z for z in (("A", 1, 0), ("B", 0, 1), ("AB", 1, 1)) if len(sys.argv) < 4 or z[0] in sys.argv[3:]]:
                M, o[k] = build(rid, a, b)
                if k == "B": o["chase"] = list({(c[0], c[1]): c for c in CHASES}.values())
                o["way_" + k] = [[p["t0"], p["t1"], p["team"], p["who"], way(M, p)] for p in o[k] if k != "AB" and p["play"] == "split" and p["side"] == "attacker" and (p["tm"], p["t0"], p["t1"], tuple(sorted(p["who"]))) not in base]
            out[rid] = o
        except Exception as e: traceback.print_exc(); out[rid] = {"error": f"{type(e).__name__}: {e}"}
        print(os.environ.get("LANE_PART"), rid, round(time.time() - t), flush=True)
    json.dump(out, open(os.path.join(sys.argv[2], "small.json"), "w"), default=str)
