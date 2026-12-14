"""Round 11's first Lord push print (R-1179 to R-1181; PLAN 12's Lord push row): "how often a team is on a Lord with no play over it, or
under a play with the wrong name". A print only: it reads main's engine and changes nothing.

For every counted game: every stretch a team is hitting the enemy's Guild Lord (`Moments.on_lord`, LORD_GAP_S), and second by second which
plays (`jobs.plays`) lie over it: the play for 28:00, a held row carrying the Lord line (R-644, R-650), another play of the pushing team, a play
of the defending team only, or none. Beside it: the end record's kind and set second (`Moments.end_play`), the stops inside each stretch (gaps
in the hits) with the pushing team's lower backline monk band coming off and going back on (`energy.pool_track`, R-1181), and for the tell of
R-1180 the hits of each team's players in the other's base by 30 s from 15:00, on pit NPCs, on the Lord and on players.

Writes lord_cover.json {rid: {...}}; a game that fails is {"error": ...} (R-460).
"""
import collections, json, os, sys, time
from replaylib import Match
from state import GameState
from scoreboard import Scoreboard
import moments, jobs, energy

STOP_S = 8            # a gap of this many seconds or more in the hits on the Lord, inside a stretch, is printed as a stop (print's choice)
FLOOR_N, FLOOR_W = 10, 30   # Fable Analysis 62's floor: ten hits on him in 30 s
TELL_FROM, TELL_W = 900, 30


def one(rid):
    st = GameState(Match.from_branch(rid))
    if not st.hall: return {"no_hall": True}
    m = st.m
    M = moments.Moments(st, Scoreboard(st))
    T = M.T
    P = jobs.plays(M)
    EP = M.end_play()
    ep = {k: EP.get(k) for k in ("end", "lord_killed", "kind", "set", "shape", "killer_send", "in_return", "short")}
    ep["sends"] = EP.get("sends")
    OL = M.on_lord()
    tracks = energy.pool_track(M)
    side = st.side
    pit = {z for z, v in st.geo.npcs.items() if v.get("pit") and v["kind"] != "guild_lord"}

    plays = [{"play": p["play"], "side": p["side"], "tm": p["tm"], "team": p["team"], "t0": p["t0"], "t1": p["t1"], "kind": p.get("kind"),
              "lord": bool(p.get("lord")), "scenario": (p.get("scenario") or "")[:160]} for p in P]

    def label(p, tm):
        if p["kind"] == "play for 28:00": return "play for 28:00"
        if p["lord"] and p["tm"] != tm: return "Lord line on " + p["team"] + "'s " + p["play"]
        return ("own " if p["tm"] == tm else "defenders' ") + p["play"] + ("" if p["side"] in ("own", None) else " (" + p["side"] + ")")

    stretches = []
    for r in OL:
        tm, foe = r["tm"], 3 - r["tm"]
        a, b = int(r["t"]), min(int(r["t1"]), T)
        hits = sorted(u for u, x, n in M.lord_hits.get(foe, ()) if r["t"] <= u <= r["t1"])
        peak = max((sum(1 for v in hits if h <= v < h + FLOOR_W) for h in hits), default=0)
        cover = collections.Counter()
        per = []
        for u in range(a, b + 1):
            over = [p for p in plays if p["t0"] <= u <= p["t1"] and p["tm"] in (tm, foe)]
            labs = sorted({label(p, tm) for p in over})
            if any(l == "play for 28:00" for l in labs): c = "play for 28:00"
            elif any(l.startswith("Lord line") for l in labs): c = "Lord line"
            elif any(l.startswith("own ") for l in labs): c = "own play"
            elif labs: c = "defenders' play only"
            else: c = "none"
            cover[c] += 1
            per.append((u, c, labs))
        # the runs of seconds by cover class, with the labels seen in each run
        runs = []
        for u, c, labs in per:
            if runs and runs[-1]["c"] == c and runs[-1]["t1"] == u - 1:
                runs[-1]["t1"] = u; runs[-1]["labels"] = sorted(set(runs[-1]["labels"]) | set(labs))
            else: runs.append({"c": c, "t0": u, "t1": u, "labels": list(labs)})
        stops = []
        bands = tracks.get(tm, ("", ""))[0]
        for x, y in zip(hits, hits[1:]):
            if y - x >= STOP_S:
                ux, uy = min(int(x), T), min(int(y), T)
                stops.append({"off": round(x, 1), "on": round(y, 1), "band_off": bands[ux] if ux < len(bands) else None, "band_on": bands[uy] if uy < len(bands) else None,
                              "deaths_push": sum(1 for q in st.players[tm] for td in st.death_times.get(q, []) if x - 5 <= td <= y),
                              "pit_alive": sum(1 for z in pit if st.geo.npcs[z]["team"] == foe and st.npc_dead.get(z, 1e9) > x)})
        killed = EP.get("lord_killed") == m.tag[foe] and EP.get("end") is not None and a - 5 <= EP["end"] <= b + 10
        stretches.append({"tm": tm, "team": m.tag[tm], "foe": m.tag[foe], "t0": a, "t1": b, "s": b - a + 1, "hits": len(hits), "peak30": peak,
                          "dmg": r["dmg"], "roles": r["roles"], "defenders_in_pit": r["defenders"], "killed": killed,
                          "pit_alive": sum(1 for z in pit if st.geo.npcs[z]["team"] == foe and st.npc_dead.get(z, 1e9) > a),
                          "band_start": bands[a] if a < len(bands) else None,
                          "cover": dict(cover), "runs": runs, "stops": stops})

    # R-1180's tell: hits of each team's players standing in the other's base or pit, by 30 s, on the pit NPCs, the Lord and the players
    tell = {}
    for tm in st.teams:
        foe = 3 - tm; sd = side.get(foe)
        W = collections.defaultdict(lambda: [0, 0, 0])
        for ev in m.o["ev"]:
            if ev[1] != "dm" or not isinstance(ev[2], int) or not isinstance(ev[3], int) or max(ev[2], ev[3]) >= len(m.A): continue
            u = int(ev[0] / 10)
            if u < TELL_FROM or u > T or ev[2] not in st.players[tm] or not M.AL[ev[2]][u]: continue
            k, s = M.place_at(ev[2], u)
            if s != sd or k not in ("base", "pit"): continue
            w = u - u % TELL_W
            tgt = ev[3]
            if tgt in pit and m.A[tgt].get("team") == foe: W[w][0] += 1
            elif m.A[tgt].get("npc") == "guild_lord" and m.A[tgt].get("team") == foe: W[w][1] += 1
            elif tgt in st.players[foe]: W[w][2] += 1
        tell[m.tag[tm]] = {str(w): v for w, v in sorted(W.items())}
        # first second from TELL_FROM each team's players in the other's base put a hit on a pit NPC
        tell[m.tag[tm] + "_first_pit_hit"] = next((round(ev[0] / 10, 1) for ev in m.o["ev"] if ev[1] == "dm" and isinstance(ev[2], int) and isinstance(ev[3], int)
                                                  and ev[0] / 10 >= TELL_FROM and ev[2] in st.players[tm] and ev[3] in pit and m.A[ev[3]].get("team") == foe
                                                  and M.place_at(ev[2], min(int(ev[0] / 10), T))[1] == sd), None)

    return {"teams": [m.tag[tm] for tm in st.teams], "tms": list(st.teams), "map": m.o["meta"].get("map"), "T": T, "over": M.over, "date": M.day,
            "end_play": ep, "plays": [p for p in plays if p["play"] in ("lord",) or p["lord"]], "n_plays": len(plays),
            "stretches": stretches, "tell": tell, "bands": {m.tag[tm]: tracks[tm][0] for tm in st.teams}}


if __name__ == "__main__":
    ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
    out, t0 = {}, time.time()
    for rid in ids:
        try: out[rid] = one(rid)
        except Exception as e: out[rid] = {"error": f"{type(e).__name__}: {e}"}
        print(os.environ.get("LANE_PART"), rid, round(time.time() - t0), flush=True)
    json.dump(out, open(os.path.join(sys.argv[2], "lord_cover.json"), "w"), default=list)
