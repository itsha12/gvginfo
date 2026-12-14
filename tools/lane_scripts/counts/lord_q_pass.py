"""The Lord question's count (co-ordinator 11's brief, from the cold read of batch read 8 section 5). A Lane pass, run on GitHub at the print's engine
(cb0aa727), over the games that hold a floor stretch begun before 21:00 (the print's 677 kills and 496 visits).

  python3 lord_q_pass.py <ids file> <out dir>          (Lane pass contract; writes lord_q.json {rid: {...}})

For every on-Lord stretch (`Moments.on_lord`) at the print's floor (ten hits on the Lord in 30 s) begun before 21:00, read AT ITS FIRST SECOND t0
(and, where said, over the stretch):
  defenders   every player of the team whose Lord it is: alive at t0; place at t0 (`Moments.place_at`: kind, and whose ground: own / pushers' / none);
              whether he hits the pushers' Lord within 15 s either side of t0, and at any second of the stretch (a base race)
  dead        defenders dead at t0, the next base res after t0 (`GameState.next_res`), the Lord's health at t0 (gvg.report's estimate, R-635)
  hitters     the pushers' players with a hit on the Lord in the stretch's first 30 s
  split       the pushing team's told splits (`jobs.plays` -> `M._split_at`, the engine's split reading, second by second every 2 s) at t0's
              step: their sizes and how many of the hitters are on them; and over the stretch's steps, the steps on which the pushers have a told
              split of three or fewer holding one or more of the stretch's hitters (on the Lord then)
  race        the defending team's own on-Lord stretches on the pushers' Lord that overlap this one (any size, and at the floor)
Nothing here changes the engine; the cut-offs are this count's (named in the hand-in), not engine thresholds.
"""
import json, os, sys, time
from replaylib import Match
from state import GameState
from scoreboard import Scoreboard
import moments, jobs

FLOOR_N, FLOOR_W, BEFORE = 10, 30, 1260
NEAR_S = 15


def peak30(hits):
    return max((sum(1 for v in hits if h <= v < h + FLOOR_W) for h in hits), default=0)


def one(rid):
    st = GameState(Match.from_branch(rid))
    if not st.hall: return {"no_hall": True}
    m = st.m
    M = moments.Moments(st, Scoreboard(st))
    T = M.T
    P = jobs.plays(M)                                    # runs split_plays, which fills M._split_at
    SA = getattr(M, "_split_at", None) or []
    LR = M.lord_record()
    EP = M.end_play()
    OL = M.on_lord()
    side = st.side
    # every on-Lord stretch with its floor, for the race
    allst = []
    for r in OL:
        foe = 3 - r["tm"]
        hits = sorted(u for u, x, n in M.lord_hits.get(foe, ()) if r["t"] <= u <= r["t1"])
        allst.append((r["tm"], int(r["t"]), min(int(r["t1"]), T), peak30(hits)))
    out = []
    for r in OL:
        tm, foe = r["tm"], 3 - r["tm"]
        a, b = int(r["t"]), min(int(r["t1"]), T)
        hits = sorted((u, x) for u, x, n in M.lord_hits.get(foe, ()) if r["t"] <= u <= r["t1"])
        pk = peak30([u for u, x in hits])
        if pk < FLOOR_N or a >= BEFORE: continue
        killed = EP.get("lord_killed") == m.tag[foe] and EP.get("end") is not None and a - 5 <= EP["end"] <= b + 10
        hitters = sorted({x for u, x in hits if u < a + 30 and x in st.players[tm]})
        # defenders at t0
        D = []
        foe_hits = M.lord_hits.get(tm, ())               # hits on the pushers' Lord (by the defenders' team)
        for q in st.players[foe]:
            al = bool(M.AL[q][a])
            k, s = M.place_at(q, a) if al else (None, None)
            whose = None if s is None else ("own" if s == side.get(foe) else "pushers" if s == side.get(tm) else "?")
            near = sum(1 for u, x, n in foe_hits if x == q and a - NEAR_S <= u <= a + NEAR_S)
            during = sum(1 for u, x, n in foe_hits if x == q and a <= u <= b)
            dt = [t for t in st.death_times.get(q, []) if t <= a]
            D.append({"role": m.roles.get(q), "alive": al, "kind": k, "whose": whose, "lord_near": near, "lord_during": during,
                      "last_death": round(dt[-1], 1) if dt else None, "deaths_2min": sum(1 for t in dt if a - 120 <= t <= a)})
        hp = LR.health(foe, a)
        nres = st.next_res(a)
        # the pushers' told splits at t0's step and over the stretch
        S_ = 2
        v0 = a - a % S_
        at0 = []
        for sp in SA:
            if sp["tm"] != tm: continue
            for v in (v0, v0 + S_):
                if v in sp["at"]:
                    ss, dd = sp["at"][v]
                    at0.append({"name": sp["name"], "v": v, "size": len(ss), "on_it": len(set(ss) & set(hitters)), "defenders": len(dd)})
                    break
        steps = list(range(v0, b + 1, S_))
        hit_by_step = {}
        for u, x in hits:
            hit_by_step.setdefault(int(u) - int(u) % S_, set()).add(x)
        small = big = none_ = 0
        for v in steps:
            onl = set().union(*[hit_by_step.get(w, set()) for w in range(v - 10, v + 11, S_)])      # on the Lord: a hit within 10 s
            sizes = [len(sp["at"][v][0]) for sp in SA if sp["tm"] == tm and v in sp["at"] and set(sp["at"][v][0]) & onl]
            if not sizes: none_ += 1
            elif min(sizes) <= 3: small += 1
            else: big += 1
        race = [{"t0": x0, "t1": x1, "peak30": p_} for t_, x0, x1, p_ in allst if t_ == foe and x0 <= b and x1 >= a]
        out.append({"tm": tm, "team": m.tag[tm], "foe": m.tag[foe], "t0": a, "t1": b, "peak30": pk, "killed": killed, "dmg": r["dmg"],
                    "hitters": [m.roles.get(x) for x in hitters], "n_pushers": len(r["ids"]),
                    "defenders": D, "lord_hp": list(hp) if hp else None, "next_res": nres, "res_in": round(nres - a, 1),
                    "split_t0": at0, "split_steps": {"small": small, "big": big, "none": none_, "n": len(steps)}, "race": race})
    return {"teams": [m.tag[t] for t in st.teams], "T": T, "map": m.o["meta"].get("map"), "res_off": m.res_off, "stretches": out}


if __name__ == "__main__":
    ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
    out, t0 = {}, time.time()
    for rid in ids:
        try: out[rid] = one(rid)
        except Exception as e: out[rid] = {"error": f"{type(e).__name__}: {e}"}
        print(os.environ.get("LANE_PART"), rid, round(time.time() - t0), flush=True)
    json.dump(out, open(os.path.join(sys.argv[2], "lord_q.json"), "w"), default=list)
