"""The variables the win-probability model may look at (the visible "neurons"), and the match table built from them.

Every variable has a plain-language description; nothing else reaches the model. Rows are one per 5 s per team, from
that team's side ("own" and "enemy"), with whether that team won. Add a variable by adding one line to VARIABLES
(name, description, function of the scoreboard row); Denning can propose them.

Usage:  python3 features.py <report id> [t]      prints the variables for one match (every 60 s, or at second t)
        python3 features.py time-down            measures how long a dead player stays down (data/benchmarks/time_down.json, R-965)
In code: table(st, sb, strength) -> list of rows (dicts); VARIABLES for names and descriptions."""
import sys
from replaylib import Match
from state import GameState, d
from scoreboard import Scoreboard
from common import PIT_R

STEP = 5


def _own(s, sb, tm): return s[sb.m.tag[tm]]
def _foe(s, sb, tm): return s[sb.m.tag[3 - tm]]


def _npc(sb, tm, t, kind):
    st = sb.st
    return sum(1 for a, v in st.geo.npcs.items() if v["team"] == tm and v.get("pit") and v["kind"] == kind and st.npc_dead.get(a, 1e9) > t)


def _splitting(sb, tm, t):
    """Players of tm alive, away from its main group (2,500+), on the enemy half and not carrying a flag: on a split."""
    st = sb.st
    main = st.main_group(tm, t); c = st.centroid(main, t)
    if not c: return 0
    car = set(st.carrier(t))
    n = 0
    for a in st.players[tm]:
        if a in main or a in car or not st.alive(a, t): continue
        p = st.pos(a, t)[0]
        if p and d(p, st.geo.pit[3 - tm]) < d(p, st.geo.pit[tm]) and d(p, c) > 2500: n += 1
    return n


def _in_pit(sb, tm, t, whose):
    """Players of tm alive within PIT_R + 500 of a pit (whose: own or enemy)."""
    st = sb.st
    pit = st.geo.pit.get(tm if whose == "own" else 3 - tm)
    return sum(1 for a in st.players[tm] if st.alive(a, t) and d(st.pos(a, t)[0], pit) < PIT_R + 500)


def _home_share(sb, tm, t):
    """Share of tm's live players at home: within the base radius of its res shrine or near its own pit."""
    from common import BASE_R
    st = sb.st; base, pit = st.geo.base.get(tm), st.geo.pit.get(tm)
    live = [a for a in st.players[tm] if st.alive(a, t)]
    if not live: return 0.0
    home = sum(1 for a in live if (p := st.pos(a, t)[0]) and ((base and d(p, base) < BASE_R) or (pit and d(p, pit) < PIT_R + 500)))
    return home / len(live)


def footmen(m):
    """Footmen (base NPCs, not pit NPCs; Denning): {team: [(agent, death time or None)]} from the replay's agents and deaths."""
    if "_footmen" not in m.o:
        dead = {}
        for e in m.o["ev"]:
            if e[1] == "dt" and isinstance(e[2], int) and e[2] < len(m.A) and m.A[e[2]].get("npc") == "footman": dead.setdefault(e[2], e[0] / 10)
        out = {1: [], 2: []}
        for a, ag in enumerate(m.A):
            if ag.get("npc") == "footman" and ag.get("team") in out: out[ag["team"]].append((a, dead.get(a)))
        m.o["_footmen"] = out
    return m.o["_footmen"]


def _footmen_lost(sb, tm, t):
    """Footmen of tm dead by t (deaths are always recorded, unlike footmen never touched)."""
    return sum(1 for _, dt in footmen(sb.m)[tm] if dt is not None and dt <= t)


def _footmen_alive(sb, tm, t):
    return sum(1 for _, dt in footmen(sb.m)[tm] if dt is None or dt > t)


def _groups_no_healer(sb, tm, t):
    """Groups of 2+ live players of tm with no healer among them (OG comms: keep a healer with every group)."""
    from phases import healer
    m = sb.m
    return sum(1 for g in m.groups(tm, int(t) * 10) if len(g) >= 2 and not any(healer(m, a) for a in g))


def _solo_healers(sb, tm, t):
    """Live healers of tm with no other live own healer within casting range (a monk alone)."""
    from phases import healer
    from common import CAST_R
    st, m = sb.st, sb.m
    hs = [a for a in st.players[tm] if healer(m, a) and st.alive(a, t)]
    return sum(1 for a in hs if not any(b != a and (m.dist(a, b, int(t) * 10) or 1e9) <= CAST_R for b in hs))


def _geo(sb):
    if not hasattr(sb, "_geo_shape"):
        g = sb.st.geo
        y = [d(g.spawn[tm], g.stand) for tm in (1, 2) if g.spawn.get(tm)]
        ps = [d(g.pit[tm], g.stand) for tm in (1, 2) if g.pit.get(tm)]
        sb._geo_shape = {"y": round(sum(y) / len(y)) if y else None, "pit_stand": round(sum(ps) / len(ps)) if ps else None,
                         "bases": round(d(g.base.get(1), g.base.get(2))) if g.base.get(1) and g.base.get(2) else None}
        hall = getattr(sb.st, "hall", None)
        if hall:        # walked distances over the labelled hall, teleporters as hops of no length (R-316)
            n = hall.numbers()
            for k, v in (("y", n["flag_run"]), ("pit_stand", n["pit_to_stand"]), ("bases", n["bases_apart"])):
                if v is not None: sb._geo_shape[k] = v
    return sb._geo_shape


def _flux(sb, name):
    f = sb.m.o["meta"].get("flux") or {}
    return int(bool(f.get(f"{name}_active")))


# ---- the price review's candidate inputs (R-946, R-963 to R-966; docs/engine_notes/45-price-review.md, "What follows")
TIME_DOWN = None
TIME_DOWN_FILE = "data/benchmarks/time_down.json"
DOWN_BAND_S = 10              # the seconds to the base res are read in bands this wide
DOWN_END_S = 1680             # 28:00: no reading of a dead player after it (a replay runs on a few seconds with a whole team read as dead)
SMOOTH_READINGS = 3           # the fight state smoothed: the middle of this many readings, so a swing of one reading and back cannot pass


def _morale_part(sb, tm, t, part):
    """Death penalty (the part of each player's morale below nought) or morale boosts (the part above), summed over tm's players: one number for
    morale is two things (R-966: a boost on a team with no death penalty is not a death undone)."""
    st = sb.st
    return sum((min if part == "dp" else max)(st.morale(a, t), 0) for a in st.players[tm])


def _in_reach(st, tm, a, t):
    """Whether a living player of tm stands within casting range of the dead player a (a res can reach him where he lies)."""
    from common import CAST_R
    p = st.pos(a, t)[0]
    return bool(p) and any(b != a and st.alive(b, t) and (q := st.pos(b, t)[0]) and d(p, q) <= CAST_R for b in st.players[tm])


def _down_cell(st, tm, a, t):
    """The cell a dead player is read in: the seconds to the base res (bands of DOWN_BAND_S) and whether a living teammate is within reach of him."""
    return f"{int((st.next_res(t) - t) // DOWN_BAND_S) * DOWN_BAND_S}|{int(_in_reach(st, tm, a, t))}"


def time_down_table():
    global TIME_DOWN
    if TIME_DOWN is None:
        import json, os
        from common import REPO
        TIME_DOWN = json.load(open(os.path.join(REPO, TIME_DOWN_FILE)))["cells"]
    return TIME_DOWN


def _down_usual(sb, tm, t):
    """The seconds tm's dead players are usually still down from here (R-965): each dead player read by the seconds to the base res and by whether a
    living teammate is within reach of him, and given the measured mean of the time such players stayed down (`time_down`, every stored match). A
    cell the measurement does not hold stops the run (R-460): it is never the seconds to the base res by default."""
    st, tab, n = sb.st, time_down_table(), 0.0
    for a in st.players[tm]:
        if st.alive(a, t): continue
        c = _down_cell(st, tm, a, t)
        if c not in tab: raise ValueError(f"time down: no measured cell {c} ({TIME_DOWN_FILE}): run `features.py time-down` again (R-460)")
        n += tab[c]["mean_s"]
    return round(n, 1)


def time_down(ids, out=None):
    """`features.py time-down`: how long a dead player stays down, measured (R-965). Every dead player at every 5 s reading of every match in `ids`,
    by the seconds to the base res and whether a living teammate is within reach of him: the mean seconds until he is next read alive (the base res,
    or a res skill; for a player still dead when the match ends, the base res he did not reach), to 28:00. Written to data/benchmarks/time_down.json; read by `down_usual_diff_s`."""
    import collections, json, os
    from common import REPO
    cells = collections.defaultdict(lambda: [0, 0.0, set()])
    for rid in ids:
        st = GameState(Match.from_branch(rid))
        for tm in st.teams:
            for a in st.players[tm]:
                up = None                                   # walked back from the end: the next second he is read alive
                for t in range(st.end - 1 - (st.end - 1) % STEP, -1, -STEP):
                    if st.alive(a, t): up = t; continue
                    if t >= DOWN_END_S: continue
                    c = cells[_down_cell(st, tm, a, t)]         # a player still dead when the match ends would have risen at the base res: read to it
                    c[0] += 1; c[1] += (up if up is not None else st.next_res(t)) - t; c[2].add(rid)
    res = {k: {"readings": v[0], "matches": len(v[2]), "mean_s": round(v[1] / v[0], 1)} for k, v in sorted(cells.items(), key=lambda kv: (int(kv[0].split("|")[0]), kv[0]))}
    for band in range(0, 120 + DOWN_BAND_S, DOWN_BAND_S):                 # every cell a reading can ask for must be there
        for r in (0, 1):
            if f"{band}|{r}" not in res: raise ValueError(f"time down: no dead player was read in cell {band}|{r} (R-460)")
    json.dump({"about": "How long a dead player stays down (features.py time-down; R-965): for each dead player at each 5 s reading, by the seconds to the base res "
               f"(bands of {DOWN_BAND_S} s: the key's first part is the band's lower edge) and whether a living teammate stands within casting range of him (the "
               "second part, 1 or 0), the mean seconds until he is next read alive. Read by the win model's candidate input down_usual_diff_s.",
               "matches": len(ids), "cells": res}, open(out or os.path.join(REPO, TIME_DOWN_FILE), "w"), indent=1)
    return res


def _fight_smooth(sb, tm, t):
    """The fight state as the middle of its last SMOOTH_READINGS readings (this one and those before it): the deaths model swings for one reading and
    back with nothing else changed (735 times in 450 of 1,011 matches, notes 45), and a middle of three lets no such swing through."""
    import fightstate
    rid, tag = sb.m.o["meta"]["id"], sb.m.tag[tm]
    v = [x for x in (fightstate.diff(rid, u, tag) for u in range(t, t - STEP * SMOOTH_READINGS, -STEP) if u >= 0) if x is not None]
    return sorted(v)[len(v) // 2] if v else None


def _in_home(sb, group, t, whose):
    """The share of a group's living players standing in team `whose`'s home: within the base radius of its res shrine or near its pit."""
    from common import BASE_R
    st = sb.st; base, pit = st.geo.base.get(whose), st.geo.pit.get(whose)
    live = [a for a in group if st.alive(a, t)]
    if not live: return 0.0
    return sum(1 for a in live if (p := st.pos(a, t)[0]) and ((base and d(p, base) < BASE_R) or (pit and d(p, pit) < PIT_R + 500))) / len(live)


def _fight_base(sb, tm, t):
    """Whose base the main teams stand in (R-946's list): +1 where more than half of tm's main group stands in the enemy's home, -1 where more than half
    of the enemy's main group stands in tm's home, 0 for neither or both. Beside the base res clock it tells a fight in a base with the res near: the
    home team's dead come back where the fight is, the visitors' dead a hall away."""
    from common import AREA_SHARE
    st = sb.st
    away = _in_home(sb, st.main_group(tm, t), t, 3 - tm) > AREA_SHARE
    home = _in_home(sb, st.main_group(3 - tm, t), t, tm) > AREA_SHARE
    return int(away) - int(home)


# ---- the audit's candidate inputs (2026-12-02; notes 45, "The audit")
BOOST_ADDS = 10               # a morale boost adds 10 to each player's morale, to a most of +10 (knowledge/gvg-rules.md; every boost of Men v HC and hdm v Men reads so)
TIEBREAK_S = 1680             # 28:00: the match ends on Lord damage
CATCHUP_FLOOR_S = 5           # the seconds left are never read as fewer than one reading
SMOOTHED = ("main_diff", "split_diff", "pit_pressure_diff", "carrying_diff")     # counts of who stands where, each also kept as the middle of its last three readings


def _boost_gain(sb, tm, t):
    """What the next boost would add to tm's morale, summed over its players: 10 a player, less where he is within 10 of the most (+10). A team on a full
    boost gains nothing from the next but its skills recharged; a team carrying death penalty gains 80."""
    st = sb.st
    return sum(min(BOOST_ADDS, BOOST_ADDS - st.morale(a, t)) for a in st.players[tm])


def _stand_side(s, sb, tm):
    return 0 if not s["stand"]["owner"] else (1 if s["stand"]["owner"] == sb.m.tag[tm] else -1)


def _lord_catchup(s, sb, tm, t):
    """The Lord damage lead over the seconds left to 28:00: the Lord damage a second the team behind must out-deal the other by to win the tiebreak. The
    same lead is nothing at minute 10 (0.9 a second for a lead of 1,000) and the match at 27:30 (33 a second). Blank where either Lord's damage was not observed."""
    o, e = _own(s, sb, tm), _foe(s, sb, tm)
    if not (o["lord_damage_observed"] and e["lord_damage_observed"]): return None
    return round((o["lord_damage_dealt"] - e["lord_damage_dealt"]) / max(TIEBREAK_S - t, CATCHUP_FLOOR_S), 2)


def _monks(sb, tm):
    """tm's backline monks, told by their bars (common.monk_kind, R-698)."""
    from common import monk_kind
    K = sb.__dict__.setdefault("_backline", {})
    if tm not in K: K[tm] = [a for a in sb.st.players[tm] if monk_kind(sb.m, a) == "backline"]
    return K[tm]


def _dp_worst(sb, tm, t):
    """The most death penalty on any one player of tm (a negative number; 0 where nobody carries any)."""
    return min(min(sb.st.morale(a, t), 0) for a in sb.st.players[tm])


def _dp_monks(sb, tm, t):
    """The death penalty on tm's backline monks, summed (a negative number)."""
    return sum(min(sb.st.morale(a, t), 0) for a in _monks(sb, tm))


CARRIER_NEAR = 2000           # a flag carrier this close to the stand is about to cap (the Opus measurement of 2026-12-02 read at 2,000)


def _health(sb, tm, t):
    """The mean health of tm's living players, in percent of each one's maximum (the track's reading); None where nobody is alive."""
    st = sb.st
    v = [s["hp"] for s in (st.pos(a, t)[1] for a in st.players[tm]) if st.m.alive(s)]
    return sum(v) / len(v) if v else None


def _carrier_near(sb, tm, t):
    """tm's flag carriers within CARRIER_NEAR of the stand."""
    st = sb.st
    return sum(1 for a in st.carrier(t) if st.m.team(a) == tm and (p := st.pos(a, t)[0]) and d(p, st.geo.stand) < CARRIER_NEAR)


def _monk_energy_low(sb, tm, t):
    """The energy of tm's lowest living backline monk (energy.py's scale); None as `_monk_energy`."""
    E = sb.m.energy()
    g = E.group([a for a in _monks(sb, tm) if sb.st.alive(a, t)], t) if E.ok else None
    return g["low"] if g and g["n"] else None


def _monks_alive(sb, tm, t):
    return sum(1 for a in _monks(sb, tm) if sb.st.alive(a, t))


def _monk_energy(sb, tm, t):
    """The mean energy of tm's living backline monks on the scale of energy.py (what each would have on his double high set, the middle of gvg.report's
    least and most); None where the match has no energy or no monk of the team is alive and read."""
    E = sb.m.energy()
    g = E.group([a for a in _monks(sb, tm) if sb.st.alive(a, t)], t) if E.ok else None
    return g["mean"] if g and g["n"] else None


# name, description, function(scoreboard row s, Scoreboard sb, team tm, second t, extra)
# Matching own and enemy quantities are single differences (own minus enemy): with "own" and "enemy" as separate
# variables they partly cancel and split the data. Build variables are separate (they describe each side's build).
O, E = _own, _foe
VARIABLES = [
    ("minute", "match clock in minutes", lambda s, sb, tm, t, x: t / 60),
    ("strength_gap", "own minus enemy strength (blend of the guild fitted rating and the lineup of players who played, strength.py blend; rating points from results before this match; 400 = 10 to 1 odds); the model's baseline",
     lambda s, sb, tm, t, x: x["strength_gap"]),
    ("flag_lead", "seconds up (+) or down (-) on flags: enemy's response minus own on the next capture exchange",
     lambda s, sb, tm, t, x: max(min(O(s, sb, tm)["flag_lead"], 150), -150)),
    ("stand", "who holds the flag stand: 1 own, 0 nobody, -1 enemy",
     lambda s, sb, tm, t, x: 0 if not s["stand"]["owner"] else (1 if s["stand"]["owner"] == sb.m.tag[tm] else -1)),
    ("boost_clock", "seconds until the stand holder's next boost (+ if own boost is coming, - if the enemy's, 0 nobody)",
     lambda s, sb, tm, t, x: 0 if not s["stand"]["owner"] else (1 if s["stand"]["owner"] == sb.m.tag[tm] else -1) * s["stand"]["boost_in"]),
    ("carrying_diff", "own minus enemy players carrying a flag",
     lambda s, sb, tm, t, x: sum(1 for r, w in O(s, sb, tm)["flag_duty"] if w == "carrying") - sum(1 for r, w in E(s, sb, tm)["flag_duty"] if w == "carrying")),
    ("alive_diff", "own minus enemy players alive", lambda s, sb, tm, t, x: O(s, sb, tm)["alive"] - E(s, sb, tm)["alive"]),
    ("down_diff_s", "enemy minus own seconds until all dead players are back (+ = the enemy has more time down)",
     lambda s, sb, tm, t, x: sum(E(s, sb, tm)["down"].values()) - sum(O(s, sb, tm)["down"].values())),
    ("main_diff", "own minus enemy players in each team's main group", lambda s, sb, tm, t, x: O(s, sb, tm)["main"] - E(s, sb, tm)["main"]),
    ("morale_diff", "own minus enemy morale summed over players (boosts +, death penalty -)",
     lambda s, sb, tm, t, x: O(s, sb, tm)["morale_sum"] - E(s, sb, tm)["morale_sum"]),
    ("morale_total", "both teams' morale summed (how much death penalty is in the game overall)",
     lambda s, sb, tm, t, x: O(s, sb, tm)["morale_sum"] + E(s, sb, tm)["morale_sum"]),
    ("spike_killable_diff", "enemy minus own players within one spike of the other side (DP stacking; 0 unless a spike build is involved)",
     lambda s, sb, tm, t, x: len(E(s, sb, tm)["killable_by_one_spike"]) - len(O(s, sb, tm)["killable_by_one_spike"])),
    ("knights_diff", "own minus enemy pit knights alive", lambda s, sb, tm, t, x: _npc(sb, tm, t, "knight") - _npc(sb, 3 - tm, t, "knight")),
    ("archers_diff", "own minus enemy pit archers alive", lambda s, sb, tm, t, x: _npc(sb, tm, t, "archer") - _npc(sb, 3 - tm, t, "archer")),
    ("bodyguard_diff", "own minus enemy Bodyguard alive", lambda s, sb, tm, t, x: _npc(sb, tm, t, "bodyguard") - _npc(sb, 3 - tm, t, "bodyguard")),
    ("lord_damage_diff", "own minus enemy Lord damage dealt so far (the 28:00 tiebreak; players can't see it); blank when either team's Lord damage wasn't observed",
     lambda s, sb, tm, t, x: (O(s, sb, tm)["lord_damage_dealt"] - E(s, sb, tm)["lord_damage_dealt"])
     if O(s, sb, tm)["lord_damage_observed"] and E(s, sb, tm)["lord_damage_observed"] else None),
    ("lord_health_diff", "own minus enemy Lord health as a share of its max (rebuilt from damage, healing and measured regeneration, lord.py); blank if unobserved",
     lambda s, sb, tm, t, x: (O(s, sb, tm)["lord_health"] - E(s, sb, tm)["lord_health"])
     if O(s, sb, tm)["lord_health"] is not None and E(s, sb, tm)["lord_health"] is not None else None),
    ("lord_exposed_diff", "enemy Lord exposed (its Bodyguard and knights dead) minus own: +1 = only the enemy's is exposed",
     lambda s, sb, tm, t, x: E(s, sb, tm)["lord_exposed"] - O(s, sb, tm)["lord_exposed"]),
    ("pit_pressure_diff", "own players in the enemy pit minus enemy players in the own pit",
     lambda s, sb, tm, t, x: _in_pit(sb, tm, t, "enemy") - _in_pit(sb, 3 - tm, t, "enemy")),
    ("fight_state", "who is winning the fight now: enemy minus own expected deaths in the next 10 s, from a deaths model that never saw the match (fightstate.py)",
     lambda s, sb, tm, t, x: __import__("fightstate").diff(sb.m.o["meta"]["id"], t, sb.m.tag[tm])),
    ("res_in", "seconds until the next base res", lambda s, sb, tm, t, x: s["res_in"]),
    ("lord_dps_own", "own build's measured Lord damage per second if all its non-healers were at the Lord",
     lambda s, sb, tm, t, x: sb.arch[tm]["lord_dps_measured"]),
    ("lord_dps_enemy", "enemy build's measured Lord damage per second", lambda s, sb, tm, t, x: sb.arch[3 - tm]["lord_dps_measured"]),
    ("healing_monks_own", "own healing monks in the build", lambda s, sb, tm, t, x: sb.arch[tm]["healing_monks"]),
    ("healing_monks_enemy", "enemy healing monks in the build", lambda s, sb, tm, t, x: sb.arch[3 - tm]["healing_monks"]),
    ("spike_build_own", "own build is a spike build (1) or not (0)", lambda s, sb, tm, t, x: int(sb.arch[tm]["spike"])),
    ("spike_build_enemy", "enemy build is a spike build", lambda s, sb, tm, t, x: int(sb.arch[3 - tm]["spike"])),
    # map shape (state.MapGeo; fixed for a match, so staged like the build variables)
    ("map_flag_run", "the map's flag run Y: walked distance from the flag spawn to the stand (average of both sides)",
     lambda s, sb, tm, t, x: _geo(sb)["y"]),
    ("map_pit_to_stand", "the map's walked distance from a Guild Lord to the stand (average of both sides)",
     lambda s, sb, tm, t, x: _geo(sb)["pit_stand"]),
    ("map_bases_apart", "the map's walked distance between the two res shrines", lambda s, sb, tm, t, x: _geo(sb)["bases"]),
    # flux (gvg.report records which flux was active; fixed for a match)
    ("flux_minion_apocalypse", "flux Minion Apocalypse active", lambda s, sb, tm, t, x: _flux(sb, "minion_apocalypse")),
    ("flux_meek_shall_inherit", "flux Meek Shall Inherit active", lambda s, sb, tm, t, x: _flux(sb, "meek_shall_inherit")),
    ("flux_jack_of_all_trades", "flux Jack of All Trades active", lambda s, sb, tm, t, x: _flux(sb, "jack_of_all_trades")),
    ("flux_chain_combo", "flux Chain Combo active", lambda s, sb, tm, t, x: _flux(sb, "chain_combo")),
    ("split_diff", "own minus enemy players on a split (away from their main group on the enemy half, not carrying). "
     "Proposed batch 1 by Claude (the knights curve ran backwards, maybe standing in for the cost of splitting); moved in "
     "batch 10 on Denning's approval (held-out log loss 0.314 to 0.307)",
     lambda s, sb, tm, t, x: _splitting(sb, tm, t) - _splitting(sb, 3 - tm, t)),
    ("footmen_lost_diff", "own minus enemy footmen lost so far (base NPCs, not pit NPCs). Proposed 2026-11-06 from OG comms "
     "([ohno v NwAy]: 'this way we don't lose footmen'); moved in as footmen alive after chunk 4, then counted as losses after "
     "chunk 5 (Denning): a footman only enters the replay once something touches it, so 'alive' marked a base that was visited "
     "and read backwards (-42 points at +4); deaths are always recorded",
     lambda s, sb, tm, t, x: _footmen_lost(sb, tm, t) - _footmen_lost(sb, 3 - tm, t)),
]
# Candidate variables (discovery): computed and retested in every learning report (held-out accuracy with and without
# each), but only moved into VARIABLES once they improve predictions on unseen matches. Each notes who proposed it,
# when, and why.
CANDIDATES = [
    ("turtle_diff", "own minus enemy share of live players at home (own base or pit). Proposed 2026-11-06 from OG comms "
     "([ohno v One], [ohno v Crew]: 'they are turtling, we have to make a play'); comms_vars.py: teams that turtled 60 s "
     "won 3 of 13 times",
     lambda s, sb, tm, t, x: round(_home_share(sb, tm, t) - _home_share(sb, 3 - tm, t), 3)),
    ("no_healer_groups_diff", "own minus enemy groups of 2+ with no healer. Proposed 2026-11-06 from OG comms ([ohno v One]: "
     "keep a prot and a monk on one side, the Rit and a monk on the other); comms_vars.py: such groups lose players twice as often",
     lambda s, sb, tm, t, x: _groups_no_healer(sb, tm, t) - _groups_no_healer(sb, 3 - tm, t)),
    ("solo_healers_diff", "own minus enemy healers with no other own healer within casting range. Proposed 2026-11-06 from "
     "OG comms ('solo monk, go on the monk'); Denning: a monk alone has no other monk to support it",
     lambda s, sb, tm, t, x: _solo_healers(sb, tm, t) - _solo_healers(sb, 3 - tm, t)),
]
# The price review's candidates (R-946, R-963; notes 45 "What follows"): in every table, and tested as variants of the win model by `model.py candidates`,
# each in the place of the input it would replace. Kept apart from CANDIDATES, which the learning report fits one at a time at every Train batch.
PRICE_CANDIDATES = [
    ("dp_diff", "own minus enemy death penalty summed over players (a negative number is more death penalty on the own team). Proposed 2026-12-01 "
     "in the price review (R-966): morale as one number holds two things, death penalty and boosts, and the same +10 read 28 points at one "
     "place of its curve and 3 at another (Men v HC 3:00)",
     lambda s, sb, tm, t, x: _morale_part(sb, tm, t, "dp") - _morale_part(sb, 3 - tm, t, "dp")),
    ("boost_diff", "own minus enemy morale boosts summed over players (the part of morale above nought). Proposed 2026-12-01 with dp_diff (R-966)",
     lambda s, sb, tm, t, x: _morale_part(sb, tm, t, "boost") - _morale_part(sb, 3 - tm, t, "boost")),
    ("down_usual_diff_s", "enemy minus own seconds the dead players are usually still down (measured: by the seconds to the base res and whether "
     "a living teammate is within reach of the dead player; data/benchmarks/time_down.json). Proposed 2026-12-01 in the price review (R-965): "
     "the model priced every death as down until the base res, and 24% are up within 10 s",
     lambda s, sb, tm, t, x: round(_down_usual(sb, 3 - tm, t) - _down_usual(sb, tm, t), 1)),
    ("fight_state_smooth", "who is winning the fight now, smoothed: the middle of the fight state's last three readings. Proposed 2026-12-01 in "
     "the price review: the fight state swings for one reading and back with nothing else changed, and the chance with it",
     lambda s, sb, tm, t, x: _fight_smooth(sb, tm, t)),
    ("fight_base", "whose base the main teams stand in: +1 own main group in the enemy's home, -1 the enemy's main group in the own home, 0 "
     "neither or both. Proposed 2026-12-01 in the price review (R-946's list; the collapse of Men v HC at 26:10): with the base res clock it "
     "tells a fight in a base with the res near",
     lambda s, sb, tm, t, x: _fight_base(sb, tm, t)),
    # the audit of 2026-12-02 (notes 45, "The audit"): the inputs of the faults found after the first five
    ("boost_gain", "what the next boost would add to the morale of the team holding the stand, summed over its players (+ own team holds, - the enemy, "
     "0 nobody): 10 a player, less within 10 of a full boost. Proposed 2026-12-02 in the audit (R-966): the model says 3.7 points too little for a team "
     "with room for the boost in the last 30 s before it and 1.3 for a team on a full boost",
     lambda s, sb, tm, t, x: (lambda side: 0 if not side else side * _boost_gain(sb, tm if side == 1 else 3 - tm, t))(_stand_side(s, sb, tm))),
    ("lord_catchup", "own Lord damage lead over the seconds left to 28:00 (the Lord damage a second the team behind must out-deal the other by); blank "
     "where Lord damage was not observed. Proposed 2026-12-02 in the audit: in the last minute a lead of 1,000+ is said at 80% and wins 98%, and the "
     "team with that lead and players down is said at 59% and wins 92%: the model does not know the match ends",
     lambda s, sb, tm, t, x: _lord_catchup(s, sb, tm, t)),
    ("monks_alive_diff", "own minus enemy backline monks alive (told by their bars). Proposed 2026-12-02 in the audit (R-965: 'a death costs a lot "
     "(especially on a monk)'): the model counts every dead player alike",
     lambda s, sb, tm, t, x: _monks_alive(sb, tm, t) - _monks_alive(sb, 3 - tm, t)),
    ("monk_energy_diff", "own minus enemy mean energy of the living backline monks (energy.py's scale: what each would have on his double high set); blank "
     "where the match has no energy or a team has no monk alive. Proposed 2026-12-02 in the audit (R-946's list)",
     lambda s, sb, tm, t, x: (lambda a, b: None if a is None or b is None else round(a - b, 1))(_monk_energy(sb, tm, t), _monk_energy(sb, 3 - tm, t))),
    ("dp_worst_diff", "own minus enemy: the most death penalty on any one player (negative = the own team's worst player carries more). Proposed "
     "2026-12-02 in the audit, his point: death penalty spread over a team is less harmful than the same on one player. A team 30 to 60 behind on "
     "death penalty from minute 10: with one player at 45+ said 38, won 22; spread, said 30, won 29",
     lambda s, sb, tm, t, x: _dp_worst(sb, tm, t) - _dp_worst(sb, 3 - tm, t)),
    ("monk_dp_diff", "own minus enemy death penalty on the backline monks, summed (negative = more on the own monks). Proposed 2026-12-02 in the "
     "audit, his point ('-45 dp on a monk'): at equal totals a team whose monks carry 15 to 29 more reads -4.7 (-9.5 to +0.7), not clear",
     lambda s, sb, tm, t, x: _dp_monks(sb, tm, t) - _dp_monks(sb, 3 - tm, t)),
    # from the Opus measurement of actions the win model does not price (docs/opus/unpriced-actions.md, 2026-12-02)
    ("health_diff", "own minus enemy mean health of the living players, in percent of their maximum; blank where a team has nobody alive. Proposed "
     "2026-12-02 from the Opus measurement: with the same numbers alive, the fifth of readings furthest ahead on health wins 4.6 points more than said "
     "(+2.9 to +6.3; 982 matches)",
     lambda s, sb, tm, t, x: (lambda a, b: None if a is None or b is None else round(a - b, 3))(_health(sb, tm, t), _health(sb, 3 - tm, t))),
    ("carrier_near_diff", "own minus enemy flag carriers within 2,000 of the stand. Proposed 2026-12-02 from the Opus measurement: a carrier near "
     "the stand +1.1 (+0.4 to +1.8), and the price is late by 0.6",
     lambda s, sb, tm, t, x: _carrier_near(sb, tm, t) - _carrier_near(sb, 3 - tm, t)),
    ("monk_energy_low_diff", "own minus enemy energy of the lowest living backline monk; blank as monk_energy_diff. Proposed 2026-12-02: own lowest "
     "monk under 15 against an enemy lowest of 25+ reads -7.4 (-12.0 to -3.2); the Opus measurement: an enemy monk under 15% in a fight +1.2",
     lambda s, sb, tm, t, x: (lambda a, b: None if a is None or b is None else round(a - b, 1))(_monk_energy_low(sb, tm, t), _monk_energy_low(sb, 3 - tm, t))),
] + [(n + "_smooth", f"{n}, smoothed: the middle of its last three readings (features.table). Proposed 2026-12-02 in the audit: this count swings for one "
      "reading and back thousands of times (a player a step outside a group or a pit), and the chance with it", None) for n in SMOOTHED]
DESCRIPTIONS = {n: dsc for n, dsc, _ in VARIABLES + CANDIDATES + PRICE_CANDIDATES}


def table(st, sb, strength=None, step=STEP):
    """One row per step seconds per team: match, team, t, won, then every variable."""
    m = st.m
    win = (m.o["meta"].get("result") or {}).get("winning_team_id")
    rows = []
    for tm in st.teams:
        gap = None
        if strength:
            at = m.o["meta"].get("started")       # ms since 1970
            ratings = {t["tag"]: t.get("rating") for t in m.o["meta"]["teams"]}
            lu = {m.tag[k]: [m.nm(a) for a in m.PL if m.team(a) == k] for k in (1, 2)}
            lad, fit = strength(m.o["meta"]["id"], m.tag[tm], at, m.tag[3 - tm], ratings, lu); gap = fit
        x = {"strength_gap": gap}
        for t in range(0, st.end - 1, step):
            s = sb.at(t)
            r = {"match": m.o["meta"]["id"], "team": m.tag[tm], "t": t, "won": int(win == tm) if win in (1, 2) else None}
            for n, _, fn in VARIABLES + CANDIDATES + PRICE_CANDIDATES:
                if fn is not None: r[n] = fn(s, sb, tm, t, x)
            rows.append(r)
        mine = [r for r in rows if r["team"] == m.tag[tm]]          # the smoothed counts: the middle of this reading and the two before it
        for n in SMOOTHED:
            for i, r in enumerate(mine):
                v = sorted(q[n] for q in mine[max(0, i - SMOOTH_READINGS + 1):i + 1])
                r[n + "_smooth"] = v[len(v) // 2]
    return rows


if __name__ == "__main__" and sys.argv[1:2] == ["time-down"]:
    import common
    ids = common.replay_ids()
    res = time_down(ids)
    print(f"time down, {len(ids)} matches (seconds to the base res | a living teammate within reach: mean seconds still down, readings):")
    for k, v in res.items(): print(f"  {k}: {v['mean_s']} s ({v['readings']:,} readings, {v['matches']} matches)")
elif __name__ == "__main__":
    from strength import strength_gap
    st = GameState(Match.from_branch(sys.argv[1])); sb = Scoreboard(st)
    rows = table(st, sb, strength_gap, 60 if len(sys.argv) < 3 else 1)
    want = int(sys.argv[2]) if len(sys.argv) > 2 else None
    for r in rows:
        if want is None or r["t"] == want: print({k: (round(v, 1) if isinstance(v, float) else v) for k, v in r.items()})
