"""Round 12, job L1: when a split player is back with his team. Read-only, in memory: python3 count.py <ids file> <out dir> [trace windows json]
Each game's plays are built twice: `main` (the engine as it stands) and `ruled`, in which the one clause of jobs.split_plays that says a split player is
back with his team (R-502: `joined`, which ends the split, and the same test second by second in `raw`) is asked by R-1094's measure: he is in one group with
a player of the rest, by the engine's own reading of that ruling (`Moments._team_groups`: a monk of either group in casting range of one of the other's
players, held JOIN_S, dated from when it began). No figure is added. Writes split_back.json {rid: {...}}; with windows, the readings of each split in them."""
import inspect, json, os, sys, time, traceback
import jobs, moments
from replaylib import Match
from state import GameState
from scoreboard import Scoreboard

SRC = inspect.getsource(jobs.split_plays)
JOINED = "        joined = lambda a, u, rest: M.with_rest(a, rest, u) or (M.with_rest(a, rest, u, need=2) and M.with_rest(a, [b for b in team_ if b != a], u, need=MAIN_BIG - 1))\n"
RAWPART = "and not M.with_rest(a, mates_at(u, a), u) and"
HOOK = "        split_deaths = [td for a in x[\"ids\"] for td in st.death_times.get(a, [])]\n"
for s in (JOINED, RAWPART, HOOK): assert SRC.count(s) == 1, (SRC.count(s), s)
MAINSRC = SRC.replace(HOOK, HOOK + "        _TRACE(M, locals())\n")
RULEDSRC = MAINSRC.replace(JOINED, "        joined = lambda a, u, rest: _BACK(M, a, u, rest)\n").replace(RAWPART, "and not _BACK(M, a, u, mates_at(u, a)) and")

DEEP = "        deep = lambda a, u: bool(M.AL[a][u] and M.P[a][u]) and ("
assert SRC.count(DEEP) == 1
# the other half of the ruling (R-1134: "until it merges with the rest or goes home"): once on it, a living player stays on it off the enemy's ground until he is home
WHOLESRC = RULEDSRC.replace(DEEP, "        deep = lambda a, u: bool(M.AL[a][u] and M.P[a][u]) and (_STILL(M, a, u, frm[a], own_d) or ")

def _STILL(M, a, u, f, foe_side):
    """Alive since he came on it, and not home."""
    if u <= f or not all(M.AL[a][v] for v in range(f, u + 1)): return False
    k, sd = M.place_at(a, u)
    return not (sd == M.st.side.get(M.m.team(a)) and k in jobs.HOMEG)

def grp(M, a, u, rest):
    """The players of `rest` in his group at second u (R-1094)."""
    G = M._team_groups()[M.m.team(a)][min(u, M.T)]
    return [b for b in rest if a in G and G.get(b) == G[a]]
def _BACK(M, a, u, rest): return bool(grp(M, a, u, rest))

WIN, ROWS, JOINS = [], [], []
def _TRACE(M, L):
    x, st, role = L["x"], M.st, M.m.roles
    if getattr(M, "_side_off", False): return
    JOINS.append([M.m.tag[x["tm"]], int(x["t_in"]), int(L["t0"]), int(L["t9"]), L["by9"], {role[a]: [int(L["end"][a]), L["gap"][a], L["why_end"].get(a), [role[b] for b in grp(M, a, min(L["end"][a] + 2, M.T), L["mates_at"](min(L["end"][a] + 2, M.T), a))]] for a in x["ids"]}])
    for lo, hi in WIN:
        if L["times"][0] > hi or x["t1"] + 60 < lo: continue
        row = {"team": M.m.tag[x["tm"]], "rec": [x["t_in"], x["t1"], x["end"]], "told": [L["t0"], L["t9"], L["by9"]],
               "nxt": L["nxt"], "players": {role[a]: {"from": L["frm"][a], "to": L["to"][a], "end": L["end"][a], "gap": L["gap"][a], "why": L["why_end"].get(a), "spans": L["spans_"][a]} for a in x["ids"]}, "at": []}
        for u in range(max(lo, L["t0"] - 10) // 2 * 2, min(hi, M.T) + 1, 2):
            q = {}
            for a in x["ids"]:
                if not (M.AL[a][u] and M.P[a][u]): q[role[a]] = "dead"; continue
                r = L["mates_at"](u, a)
                near = [role[b] for b in r if M.AL[b][u] and M.P[b][u] and moments.d(M.P[a][u], M.P[b][u]) < moments.FIGHT_LINK]
                q[role[a]] = {"place": M.place_at(a, u), "on": bool(L["on"](a, u)), "deep": bool(L["deep"](a, u)), "inspan": bool(L["inspan"](a, u)), "near_rest": near, "grp_rest": [role[b] for b in grp(M, a, u, r)], "side": M.fight_side(a, u), "over": a in M._over(x["tm"], u)[0]}
            row["at"].append([u, q])
        ROWS.append(row)

def build(rid, src):
    ns = jobs.__dict__
    ns["_TRACE"], ns["_BACK"], ns["_STILL"] = _TRACE, _BACK, _STILL
    exec(compile(src, "split_plays", "exec"), ns)
    ROWS.clear(); JOINS.clear()
    st = GameState(Match.from_branch(rid)); M = moments.Moments(st, Scoreboard(st))
    recs = M.records(); P = jobs.plays(M, recs)
    M._two_groups = M.two_groups(jobs.split_defenders(M))
    M.two_group_plays(P, recs)
    last = {}
    for j in JOINS: last[(j[0], j[1])] = j                  # the told pass is the last one
    return M, P, list(ROWS), list(last.values())

if __name__ == "__main__":
    ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
    wins = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
    out, t = {}, time.time()
    for rid in ids:
        WIN[:] = wins.get(rid, [])
        try:
            M, a, ra, ja = build(rid, MAINSRC); _, b, rb, jb = build(rid, RULEDSRC); _, c, rc, jc = build(rid, WHOLESRC)
            out[rid] = {"teams": [M.m.tag[1], M.m.tag[2]], "main": a, "ruled": b, "whole": c, "joins": {"main": ja, "ruled": jb, "whole": jc}, "trace_whole": rc, "trace_main": ra, "trace_ruled": rb}
            if WIN:
                inv = {tm: [a_ for a_ in M.st.players[tm]] for tm in M.st.teams}
                out[rid]["groups"] = {str(u): {M.m.tag[tm]: [[M.m.roles[a_], list(M.place_at(a_, u)), M._team_groups()[tm][u].get(a_)] if M.AL[a_][u] and M.P[a_][u] else [M.m.roles[a_], "dead", None] for a_ in inv[tm]] for tm in inv} for lo, hi in WIN for u in range(lo // 2 * 2, hi + 1, 2)}
                out[rid]["attempts"] = [{k: x.get(k) for k in ("kind", "tm", "t_in", "t1", "end", "solo", "left_behind", "max", "where")} | {"who": [M.m.roles[i] for i in x["ids"]]} for x in M.attempts() if any(x["t_in"] <= hi and x["t1"] >= lo for lo, hi in WIN)]
        except Exception as e: traceback.print_exc(); out[rid] = {"error": f"{type(e).__name__}: {e}"}
        print(os.environ.get("LANE_PART"), rid, round(time.time() - t), flush=True)
    json.dump(out, open(os.path.join(sys.argv[2], "split_back.json"), "w"), default=str)
