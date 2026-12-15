"""Round 12's preparation, Job 2 (the final Lord play, PLAN 8 item 7; R-1184 to R-1187, R-1180, R-1181): a pass that reads and changes nothing.

It stores, for each game, the raw facts the count needs, and decides nothing itself: every reading is made afterwards over the file.
  end          the engine's end record (`Moments.end_play`)
  plays        every told play: kind, side, team, seconds, who, and what Lord damage its own record carries
  lord         gvg.report's Lord damage by hit (second, player, damage, on whose Lord), the whole game; `on` the replay's own hits
  at, dist     from LOOK: each player's place by the second, and his distance to each Lord every 2 s
  hits         from LOOK: players' hits by second, attacker and target (a player, a pit NPC, the Lord, another NPC)
  tries        every kill attempt (spike, and pressure), whole game
  npc, deaths  when each pit NPC and each player died; `res` the base res clock
  pit          every 5 s a team has a player in the enemy's pit, the whole game: the fields of the old pit and Lord damage nodes (R-873)
A game that fails is written as {"error": ...} (R-460). Contract: tools/lane_scripts/README.md.
"""
import collections, json, math, os, sys, time, traceback
from replaylib import Match
from state import GameState
from scoreboard import Scoreboard
from common import PIT_R, backline_monk
import moments, jobs, execution

LOOK = 15 * 60


def one(rid):
    st = GameState(Match.from_branch(rid))
    if not st.hall: return {"no_hall": True}
    m = st.m; M = moments.Moments(st, Scoreboard(st)); T = M.T
    P = jobs.plays(M); ep = M.end_play()
    E = execution.Exec(M, rid); spikes = execution.attempts(E); press = execution.pressure(E, spikes)
    ids = [a for tm in st.teams for a in st.players[tm]]
    out = {"teams": [m.tag[tm] for tm in st.teams], "tms": list(st.teams), "map": m.o["meta"].get("map"), "T": T, "over": M.over, "result": m.o["meta"].get("result"),
           "side": {tm: st.side.get(tm) for tm in st.teams}, "unseen": sorted(M.lord_unseen()),
           "players": {a: [m.team(a), m.roles[a], bool(backline_monk(m, a))] for a in ids}, "end": ep}
    out["plays"] = []
    for p in P:
        sp = p.get("split") or {}
        ld = sp.get("lord_damage") if isinstance(sp, dict) else None
        b = p.get("beside") or {}
        out["plays"].append({"id": p["id"], "play": p["play"], "side": p["side"], "tm": p["tm"], "t0": p["t0"], "t1": p["t1"], "who": p["who"], "kind": p.get("kind"), "change": bool(p.get("change")),
                             "numbers": p.get("numbers"), "numbers_side": p.get("numbers_side"), "lord_line": bool(p.get("lord")), "split_lord": ld, "told": sp.get("told") if isinstance(sp, dict) else None,
                             "lord_damage": b.get("lord_damage"), "lord_t0": b.get("send"), "say": (p.get("scenario") or "")[:220]})
    LR = M.lord_record()
    out["lord"] = {tm: [[round(u, 1), a, round(v, 1)] for u, a, v in LR.hits(tm)] for tm in st.teams}
    out["on"] = {tm: sorted([round(u, 1), a] for u, a, n in M.lord_hits.get(tm, ())) for tm in st.teams}
    out["aggr"] = {tm: [M.aggr(tm, t) for t in range(LOOK, T + 1, 30)] for tm in st.teams}
    pitn = {z: v for z, v in st.geo.npcs.items() if v.get("pit") and v["kind"] != "guild_lord"}
    out["npc"] = [[v["team"], v["kind"], round(st.npc_dead[z], 1) if z in st.npc_dead else None] for z, v in pitn.items()]
    out["deaths"] = {a: [round(t, 1) for t in st.death_times.get(a, [])] for a in ids}
    out["res"] = sorted({st.next_res(t) for t in range(0, T + 1, 10)})
    out["tries"] = [[round(r["t"], 1), r["tm"], r["id"], bool(r["killed"]), k, round(r.get("s") or 0, 1), round(r.get("dmg") or 0)] for k, rs in (("spike", spikes), ("pressure", press)) for r in rs]
    if T > LOOK:
        kinds, at, dist = {}, {}, {}
        for a in ids:
            rec = []
            for t in range(LOOK, T + 1):
                if not M.AL[a][t]: rec.append(-1); continue
                k, s = M.place_at(a, t)
                own = None if s is None else s == st.side.get(m.team(a))
                key = f"{k}|{'-' if own is None else 'own' if own else 'foe'}"
                rec.append(kinds.setdefault(key, len(kinds)))
            at[a] = rec
            dist[a] = [None if not M.AL[a][t] or not M.P[a][t] else [round(math.dist(M.P[a][t], M.hall.lord[st.side[x]])) for x in (m.team(a), 3 - m.team(a))] for t in range(LOOK, T + 1, 2)]
        out["kinds"] = sorted(kinds, key=kinds.get); out["at"] = at; out["dist"] = dist
        c = collections.Counter()
        for ev in m.o["ev"]:
            if ev[1] != "dm" or not isinstance(ev[2], int) or not isinstance(ev[3], int) or max(ev[2], ev[3]) >= len(m.A): continue
            u = int(ev[0] / 10)
            if u < LOOK or u > T or ev[2] not in m.PL: continue
            x = ev[3]
            c[(u, ev[2], x if x in m.PL else "L" if m.A[x].get("npc") == "guild_lord" else "N" if x in pitn else "O")] += 1
        out["hits"] = [[u, a, x, n] for (u, a, x), n in sorted(c.items(), key=lambda r: (r[0][0], r[0][1], str(r[0][2])))]
    # the old pit and Lord damage nodes' fields (nodes.py at a274f7e3), every 5 s a player of theirs is in the pit
    rows = []
    for dt in st.teams:
        pit = st.geo.pit.get(dt)
        if pit is None: continue
        near = lambda tm, t: [b for b in st.players[tm] if st.alive(b, t) and math.dist(st.pos(b, t)[0], pit) < PIT_R + 800]
        for t in range(5, int(min(M.over, T) - 12), 5):
            ins = near(3 - dt, t)
            if not ins: continue
            de = near(dt, t)
            live = [(z, v["kind"]) for z, v in pitn.items() if v["team"] == dt and st.npc_dead.get(z, 1e9) > t]
            n = collections.Counter(k for _, k in live)
            rows.append([dt, t, len(ins), sum(1 for b in ins if backline_monk(m, b)), len(de), sum(1 for b in de if backline_monk(m, b)), sum(1 for b in st.players[dt] if st.alive(b, t)) - len(de),
                         n["knight"], n["archer"], n["bodyguard"], int(any(t < st.npc_dead.get(z, 1e9) <= t + 15 for z, _ in live)),
                         None if 3 - dt in M.lord_unseen() else round(LR.damage(dt, t + 0.001, t + 10)), st.next_res(t) - t, len(st.players[dt]) - sum(1 for b in st.players[dt] if st.alive(b, t))])
    out["pit"] = rows
    out["pit_fields"] = ["defending team", "t", "attackers", "attacking monks", "defenders", "defending monks", "defenders elsewhere", "knights", "archers", "bodyguard", "pit NPC dies in 15 s", "Lord damage in 10 s", "seconds to base res", "defenders dead"]
    return out


if __name__ == "__main__":
    res, t0 = {}, time.time()
    for rid in [l.strip() for l in open(sys.argv[1]) if l.strip()]:
        try: res[rid] = one(rid)
        except Exception as e: res[rid] = {"error": f"{type(e).__name__}: {e}", "trace": traceback.format_exc()[-800:]}; print(traceback.format_exc(), flush=True)
        print(os.environ.get("LANE_PART"), rid, round(time.time() - t0), "error" if "error" in res[rid] else "ok", flush=True)
    json.dump(res, open(os.path.join(sys.argv[2], "lord_prep.json"), "w"), default=lambda o: sorted(o) if isinstance(o, (set, frozenset)) else list(o))
