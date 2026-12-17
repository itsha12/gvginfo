"""Round 12, job L4: two counts. Read-only, in memory: python3 count.py <ids file> <out dir>
res    every player `jobs.split_plays` calls resurrected where he fell (`fell_rose`), with how the raw record says he came back: "raised" (a team mate's finished resurrection skill
       on him, `execution.raised`), "base res" (alive again at the match's own base res, `execution.death_after`) or "not recorded"; where he died and where he came up.
flags  every flag life that lay on the ground at least once between two carries that are not one run in two hands (`Moments.handed_on`), each stretch with its carries,
       where they took the flag, the held-at-home and part-run readings, and the flag rows and flag plays that tell it.
Writes l4.json {rid: {"teams", "res", "flags"}}; a game that fails is {"error": ...}."""
import inspect, json, os, sys, time, traceback
from types import SimpleNamespace
import execution, forensics, jobs, moments
from replaylib import Match
from state import GameState
from scoreboard import Scoreboard

SP = inspect.getsource(jobs.split_plays)
NAME = "def fell_rose(z, a1_):"
assert SP.count(NAME) == 1 and SP.count("fell_rose(z, ") == 3
CALLS = []
def rise(M, z, td, hi, dead_first):
    """The second he is first alive after the death at td: as the engine has it (from the second after it), or, `dead_first`, only once a second has found him dead."""
    t = int(td)
    if dead_first: t = next((v for v in range(min(t, M.T), min(hi, M.T) + 1) if not M.AL[z][v]), None)
    return None if t is None else next((u for u in range(t + 1, min(hi, M.T) + 1) if M.AL[z][u] and M.P[z][u]), None)
def asked(M, z, a1, got, tm, t_in):
    """Logs a question the engine asks: its answer (`got`), and for each death the two risings that could have answered it."""
    for td in M.st.death_times.get(z, []):
        if not td <= a1: continue
        u0, o = max(int(td) - 1, 0), []
        for f in (False, True):
            r = rise(M, z, td, int(a1), f)
            o.append((r, r is not None and a1 - jobs.SPLIT_GAP_S <= r and bool(M.P[z][u0]) and moments.d(M.P[z][u0], M.P[z][r]) < jobs.FIGHT_LINK))
        if o[0][1] or o[1][1]: CALLS.append((z, td, a1, got, o[0], o[1], tm, t_in))
    return got
jobs.__dict__["_ASKED"] = asked
exec(compile(SP.replace("fell_rose(z, t_back)", "_ASKED(M, z, t_back, fell_rose(z, t_back), tm, int(x['t_in']))").replace("fell_rose(z, a1)", "_ASKED(M, z, a1, fell_rose(z, a1), tm, int(x['t_in']))"), "split_plays", "exec"), jobs.__dict__)

def game(rid):
    CALLS.clear()
    st = GameState(Match.from_branch(rid)); M = moments.Moments(st, Scoreboard(st)); m, r = M.m, M.m.roles
    recs = M.records(); P = jobs.plays(M, recs)
    E = SimpleNamespace(F=forensics.Forensics(rid, m), m=m, M=M)
    res = []
    for z, td, at, got, was, now, tm, t_in in sorted(set(CALLS)):
        rs = execution.raised(E, z, td); da = execution.death_after(E, z, td, rs)
        u0, up = max(int(td) - 1, 0), now[0] if now[0] is not None else was[0]
        res.append({"team": m.tag[m.team(z)], "who": r[z], "died": td, "asked_at": at, "engine": got, "rise_now": was, "rise_after_dead": now, "split_of": m.tag[tm], "split_from": t_in,
                    "kind": da["kind"], "back": da["back"], "raised": rs, "fell_at": list(M.place_at(z, u0)), "up_at": list(M.place_at(z, up)), "apart": round(moments.d(M.P[z][u0], M.P[z][up])), "base_res_up": jobs.base_res_up(M, z, up)})
    flags, rows, RS = [], jobs._flag_rows(M), M.run_starts()
    for L in M.flag_lives():
        tm = L["team"]; own = st.side.get(tm)
        ser = [(c[0], c[1], M.carry_to(c, [L])) for c in L["carries"] if c[0] in L["serious"]]
        runs = []                                             # the stretches: carries joined where the flag was handed on
        for c in ser:
            if runs and (M.handed_on(runs[-1][-1], c) or runs[-1][-1][2] < 0 and c[1] < 0): runs[-1].append(c)
            else: runs.append([c])
        match = [q for q in runs if q[-1][2] >= 0]            # what was put down before the gates was not carried in the match
        if len(match) < 2: continue
        def told(q):
            us = [(c[0], u) for c in q for u in range(max(int(c[1]), 0), min(int(c[2]), M.T) + 1, 2) if M.AL[c[0]][u] and M.P[c[0]][u]]
            pl = [M.place_at(a, u) for a, u in us]
            return {"from": q[0][1], "to": q[-1][2], "carries": [[r[c[0]], round(c[1], 1), round(c[2], 1)] for c in q],
                    "secs": len(us) * 2, "held": 2 * sum(M.held_at(a, u) for a, u in us), "part": 2 * sum(M.part_run_at(a, u) for a, u in us),
                    "out_of_base": any(not (s_ == own and k in ("pit", "base")) for k, s_ in pl), "off_own_ground": any(not (s_ == own and k in jobs.HOMEG) for k, s_ in pl),
                    "places": [k + ("/own" if s_ == own else "/theirs" if s_ else "") for i, (k, s_) in enumerate(pl) if i == 0 or pl[i - 1] != (k, s_)],
                    "mates_home": [sum(1 for b in st.players[tm] if b != a and M.AL[b][u] and M.P[b][u] and M.place_at(b, u)[1] == own and M.place_at(b, u)[0] in jobs.HOMEG) for a, u in us[:1] + us[-1:]]}
        t0, t1 = L["start"], L["end"] if L["end"] is not None else M.T
        flags.append({"team": m.tag[tm], "start": t0, "end": t1, "how": L["how"], "capper": r.get(L.get("capper")) if L.get("capper") is not None else None, "stretches": [told(q) for q in match],
                      "lay": [round(b[0][1] - a[-1][2], 1) for a, b in zip(match, match[1:])],
                      "run": [{k: (r[v] if k in ("a", "runner", "out_by") and v is not None else v) for k, v in q.items() if k in ("a", "runner", "pickup", "set_off", "sent_off", "under_way", "out_by", "chain", "first_end", "left_spawn")} for q in RS if q["tm"] == tm and t0 - 1 <= q["pickup"] <= t1],
                      "rows": [[f["runner"], f["s0"], f["pick"], f["e"], f["how"], [r[a] for a in f["ids"]], f["double"]] for f in rows if f["tm"] == tm and f["e"] >= t0 and f["pick"] <= t1],
                      "plays": [[p["play"], p["side"], p["t0"], p["t1"], p["team"], p["scenario"][:200]] for p in P if p["play"] in ("flag", "opening") and p["t0"] <= t1 and p["t1"] >= t0]})
    return {"teams": [m.tag[1], m.tag[2]], "res": res, "flags": flags}

if __name__ == "__main__":
    out, t = {}, time.time()
    for rid in [l.strip() for l in open(sys.argv[1]) if l.strip()]:
        try: out[rid] = game(rid)
        except Exception as e: traceback.print_exc(); out[rid] = {"error": f"{type(e).__name__}: {e}"}
        print(os.environ.get("LANE_PART"), rid, round(time.time() - t), flush=True)
    json.dump(out, open(os.path.join(sys.argv[2], "l4.json"), "w"), default=str)
