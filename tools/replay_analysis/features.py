"""The variables the win-probability model may look at (the visible "neurons"), and the match table built from them.

Every variable has a plain-language description; nothing else reaches the model. Rows are one per 5 s per team, from
that team's side ("own" and "enemy"), with whether that team won. Add a variable by adding one line to VARIABLES
(name, description, function of the scoreboard row); Denning can propose them.

Usage:  python3 features.py <report id> [t]      prints the variables for one match (every 60 s, or at second t)
        python3 features.py time-down            measures how long a dead player stays down (data/benchmarks/time_down.json, R-965)
        python3 features.py blind-cover          the blind spots' inputs set against the raw record on the development set (R-707)
        python3 features.py monk-cover           gvg.report's interrupts, knock-downs, hexes and enchantments set against the raw record (R-707)
In code: table(st, sb, strength) -> list of rows (dicts); VARIABLES for names and descriptions."""
import sys
from replaylib import Match
from state import GameState, d
from scoreboard import Scoreboard
import common
from common import PIT_R

STEP = 5


# ---- the fit's build (common.FIT_BUILD; off, every reading here is as before)
DEAD_LAG_S = 9                # the track shows a player dead within this long of his death record (C4's corrected second, tested.UP_LAG_S)


def dead_lags(st):
    """The seconds each player is dead by his death record while the track still reads him alive: {player: [(death, the second the track first shows him
    dead)]}. The record of a death comes a second or two before the track shows it, and until then every count of the living had him on his feet (A5 of
    the fit's list; C4's corrected second, `tested._up`). A death before the clock is none (J1's 22), and where the track never shows him dead within
    DEAD_LAG_S the track stands: both are counted in `st.mended`."""
    out, n = {}, {"deaths": 0, "with a lag": 0, "before the clock": 0, "never shown dead": 0, "lag_s": 0.0}
    for tm in st.teams:
        for a in st.players[tm]:
            T = st.m.TR.get(str(a)); L = []
            for td in sorted(st.death_times.get(a, ())):
                if td < 0: n["before the clock"] += 1; continue
                n["deaths"] += 1
                up = None
                if T:
                    import bisect
                    for i in range(bisect.bisect_left(T["t"], round(td * 10)), len(T["t"])):
                        if T["t"][i] / 10 - td > DEAD_LAG_S: break
                        if T["st"][i] == "d" or T["hp"][i] <= 0: up = T["t"][i] / 10; break
                if up is None: n["never shown dead"] += 1
                elif up > td: L.append((td, up)); n["with a lag"] += 1; n["lag_s"] += up - td
            if L: out[a] = L
    st.mended = n
    return out


DEATH_BEFORE_S = 2            # a death recorded this long before the track's first dead reading belongs to it (the count of the 0% readings, batch read 27)
NO_HEALTH = 1                 # what a living player read at 0% health is read at: the least the track shows of a living one, in percent


def not_deaths(st, lags):
    """The stretches in which the track reads a player dead (0% health, or down) and no death of his is recorded: {player: [(first reading, last reading)]}
    in seconds, with every stretch of his, the died ones too, as (first, last, died). He was at no health and lived: he casts, is healed and comes back with
    no res (65 of 1,573 stretches on the development set; batch read 27, section 4). A death belongs to the stretch it falls in, to one that starts up to
    DEATH_BEFORE_S after it, and to the one the track shows it by (`lags`). A stretch that reaches the result stands: the record keeps no deaths there."""
    import integrity
    end = integrity.whole(st.m.o)["at"]; end = 1e9 if end is None else end
    out = {}
    for tm in st.teams:
        for a in st.players[tm]:
            T = st.m.TR.get(str(a))
            if not T: continue
            ts, ups, dts, L, i = T["t"], {up for _, up in lags.get(a, ())}, st.death_times.get(a, ()), [], 0
            while i < len(ts):
                if T["st"][i] != "d" and T["hp"][i] > 0: i += 1; continue
                j = i
                while j + 1 < len(ts) and (T["st"][j + 1] == "d" or T["hp"][j + 1] <= 0): j += 1
                lo, hi = ts[i] / 10, ts[j] / 10
                till = ts[j + 1] / 10 if j + 1 < len(ts) else 1e9                      # up to the reading that finds him alive
                L.append((lo, hi, till >= end or any(lo - DEATH_BEFORE_S <= td < till for td in dts) or any(lo <= up <= hi for up in ups)))
                i = j + 1
            if any(not died for _, _, died in L): out[a] = L
    st.mended["read dead, no death recorded"] = sum(1 for L in out.values() for x in L if not x[2])
    return out


def mend_living(st):
    """The players alive read at the mended second, on this game state alone (A5), from what the record holds by that second only (Job P item a: the
    first cut test found the old mend a few seconds ahead). From a player's death record he reads dead until the track first shows him dead, or for
    DEAD_LAG_S where it does not: whether it will is not known at the second. Where the track reads him dead (0% health, or down) with no death of his
    recorded from DEATH_BEFORE_S before that stretch's first reading up to the second, he reads alive, at NO_HEALTH, only once he has been seen acting in
    that stretch by the second (a skill of his begun, used or finished, damage he dealt, healing he took); until then he reads dead, as the track has
    him. In every reading of who lives, where he is and who stands with whom. Only `common.FIT_BUILD` calls it (the win model's table and the deaths
    model's rows); no other reading's game state is touched. `dead_lags` and `not_deaths` are kept for their counts (`st.mended`)."""
    if st.__dict__.get("mended") is not None: return st
    import bisect
    not_deaths(st, dead_lags(st))
    m, pos, groups = st.m, st.pos, st.groups
    lag, zero, acts = {}, {}, {a: [] for a in m.PL}
    for e in m.o["ev"]:
        if e[1] in ("cs", "ca", "cf", "dm") and e[2] in acts: acts[e[2]].append(e[0] / 10)
        elif e[1] == "hl" and e[3] in acts and e[5]: acts[e[3]].append(e[0] / 10)
    for a in acts: acts[a].sort()
    for tm in st.teams:
        for a in st.players[tm]:
            T = m.TR.get(str(a)); W = []
            for td in sorted(st.death_times.get(a, ())):
                if td < 0: continue
                up = td + DEAD_LAG_S
                if T:
                    for i in range(bisect.bisect_left(T["t"], round(td * 10)), len(T["t"])):
                        if T["t"][i] / 10 - td > DEAD_LAG_S: break
                        if T["st"][i] == "d" or T["hp"][i] <= 0: up = T["t"][i] / 10; break
                if up > td: W.append((td, up))
            if W: lag[a] = W
            if T: zero[a] = [T["t"][i] / 10 for i in range(len(T["t"])) if (T["st"][i] == "d" or T["hp"][i] <= 0) and not (i and (T["st"][i - 1] == "d" or T["hp"][i - 1] <= 0))]
    def in_lag(a, t): return a in lag and any(td <= t < up for td, up in lag[a])
    def lives(a, t, s):                                   # read dead at t with no death recorded by t: alive once seen acting in this stretch
        if m.alive(s) or a not in zero: return False
        Z = zero[a]; k = bisect.bisect_right(Z, t + 1) - 1  # the stretch's first reading (the reading taken may lie a little after t)
        if k < 0: return False
        lo = min(Z[k], t)
        if any(lo - DEATH_BEFORE_S <= td <= t for td in st.death_times.get(a, ())): return False
        A = acts[a]; i = bisect.bisect_left(A, lo)
        return i < len(A) and A[i] <= t
    def pos_(a, t):
        p, s = pos(a, t)
        if not s: return p, s
        if in_lag(a, t): return p, dict(s, st="d", hp=0)
        return (p, dict(s, st="?" if s["st"] == "d" else s["st"], hp=max(s["hp"], NO_HEALTH))) if lives(a, int(t * 10) / 10, s) else (p, s)
    def groups_(tm, t):
        gone = any(in_lag(a, t) or (s := pos(a, t)[1]) and lives(a, int(t * 10) / 10, s) for a in st.players[tm])
        if not gone: return groups(tm, t)
        gs = []                                           # grouped again: he may have been the link between two parts (`Match.groups`)
        from replaylib import FIGHT_RANGE
        for a in [a for a in st.players[tm] if st.alive(a, t)]:
            hit = [g for g in gs if any((m.dist(a, b, int(t * 10)) or 1e9) < FIGHT_RANGE for b in g)]
            gs = [g for g in gs if g not in hit] + [[a] + [x for g in hit for x in g]]
        return sorted(gs, key=len, reverse=True)
    st.pos, st.groups = pos_, groups_
    st.__dict__.pop("_mg", None)
    return st


def result_second(st, sb):
    """The second the match is over (`Moments.over`, the replay's own record of the result): no reading from there on is a position of the game (A3)."""
    return _fit_moments(sb, st).over


def _fit_moments(sb, st=None):
    """This match's `Moments`, made once a table from the mended game state: the new inputs read the engine's own readings from it."""
    if "_fit_M" not in sb.__dict__:
        from moments import Moments
        sb._fit_M = Moments(st or sb.st, sb)
    return sb._fit_M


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
    return sum(1 for g in (sb.st.groups(tm, int(t)) if common.FIT_BUILD else m.groups(tm, int(t) * 10)) if len(g) >= 2 and not any(healer(m, a) for a in g))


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
    if common.FIT_BUILD: P = _monk_pools(sb, tm, t); return round(min(P), 1) if P else None
    E = sb.m.energy()
    g = E.group([a for a in _monks(sb, tm) if sb.st.alive(a, t)], t) if E.ok else None
    return g["low"] if g and g["n"] else None


def _monk_pools(sb, tm, t):
    """Every living backline monk's energy as the one pool of 62 (A6; R-1050, R-1075: `Energy.pool_sample`, the sample at or before second t); None where
    the match has no energy, no monk of the team is alive, or any of them is not read or is hiding energy (a range): a blank, never a guess (R-460)."""
    E = sb.m.energy()
    if not E.ok: return None
    R = [E.pool_sample(a, t) for a in _monks(sb, tm) if sb.st.alive(a, t)]
    return [r["pool"] for r in R] if R and all(r is not None and r["pool"] is not None for r in R) else None


def _monks_alive(sb, tm, t):
    return sum(1 for a in _monks(sb, tm) if sb.st.alive(a, t))


def _monk_energy(sb, tm, t):
    """The mean energy of tm's living backline monks on the scale of energy.py (what each would have on his double high set, the middle of gvg.report's
    least and most); None where the match has no energy or no monk of the team is alive and read."""
    if common.FIT_BUILD: P = _monk_pools(sb, tm, t); return round(sum(P) / len(P), 1) if P else None
    E = sb.m.energy()
    g = E.group([a for a in _monks(sb, tm) if sb.st.alive(a, t)], t) if E.ok else None
    return g["mean"] if g and g["n"] else None


# ---- the third set of the price review (2026-12-02; notes 45, "The third set"): what happens to the monks, the tiebreak reached, strength learned from the
# match, a team pinned in its base, a boost that cannot be stopped, deaths that last to the end, the fight state before
WINDOW_S = 30                 # what was done to a monk "lately": the last 30 s (the window the Opus measurement read; docs/opus/unpriced-actions.md)
KD_APART_S = 4                # a knock-down in the track is a new one where the monk was not read knocked down in the 4 s before (a knock-down lasts 2 to 3 s)
PINNED_S = 180                # "held in its base over the last minutes": the last three
PINNED_SHARE = 0.6            # a team is held in its base at a reading where 60 points more of it stand at home than of the enemy (the check of notes 45, fault 5)
REACH_MARKS = (0.1, 0.25, 0.5, 0.75, 1, 1.5, 2)     # the tiebreak's reach is kept at these marks, so the fit gives each its own step (most readings are nought)
BEFORE_S = (10, 20)           # the fight state "before": its readings from 10 to 20 s back


def _monk_index(sb):
    """What the record holds of pressure on each team's backline monks and of its enchantments, as sorted times in seconds: {team: {hex, intr, kd, es, ee}}.
    Each field was first set against the raw record on 40 matches (R-707; `features.py monk-cover`, notes 45). Interrupts of monks pass: every row has
    the monk's raw interrupt or stopped cast (1,109 of 1,109) and 964 of 967 raw interrupts have a row. Hexes on monks pass as hexes put on: 3,113 of
    3,217 have their caster's cast begun at that monk in the 6 s before, 74% the raw effect too, and no such cast was stopped. Enchantments pass as an
    estimate (R-717): 76% have a cast at the target (the rest come off attack skills and area skills), half the raw effect, 12 of 44,847 follow a
    stopped cast, their ends are gvg.report's model in half and 0.8% of their seconds run past the target's death. gvg.report's knock-down list FAILS:
    270 of 1,060 knock-downs of monks in the raw track have no row, so a knock-down is read from the track (the state `k`). None where the replay has
    no summary part (R-460: a blank, never a nought)."""
    if "_monk_idx" in sb.__dict__: return sb._monk_idx
    m, st = sb.m, sb.st
    if m.o.get("effects") is None or m.o.get("interrupts") is None: sb._monk_idx = None; return None
    I = {tm: {"hex": [], "intr": [], "kd": [], "es": [], "ee": []} for tm in st.teams}
    team_of = {a: tm for tm in st.teams for a in st.players[tm]}
    monk = {a: tm for tm in st.teams for a in _monks(sb, tm)}
    for x in m.o["effects"]:
        if x[0] is None: continue
        if x[2] == "h" and x[5] in monk: I[monk[x[5]]]["hex"].append(x[0] / 10)
        elif x[2] == "e" and x[5] in team_of:
            I[team_of[x[5]]]["es"].append(x[0] / 10); I[team_of[x[5]]]["ee"].append(1e9 if x[1] is None else x[1] / 10)
    for x in m.o["interrupts"]:
        if x[0] is not None and x[3] in monk: I[monk[x[3]]]["intr"].append(x[0] / 10)
    for a, tm in monk.items():
        T = m.TR.get(str(a)); last = -1e9
        for i, c in enumerate(T["st"] if T else ()):
            if c != "k": continue
            if T["t"][i] / 10 - last > KD_APART_S: I[tm]["kd"].append(T["t"][i] / 10)
            last = T["t"][i] / 10
    for v in I.values():
        for L in v.values(): L.sort()
    sb._monk_idx = I
    return I


def _lately(sb, tm, t, what):
    """How many of `what` (hex, intr, kd) fell on tm's backline monks in the last WINDOW_S seconds; None where the record has no summary part."""
    import bisect
    I = _monk_index(sb)
    if I is None: return None
    L = I[tm][what]
    return bisect.bisect_right(L, t) - bisect.bisect_right(L, t - WINDOW_S)


def _ench_up(sb, tm, t):
    """Enchantments up on tm's players at second t (gvg.report's intervals: begun by t and not ended)."""
    import bisect
    I = _monk_index(sb)
    if I is None: return None
    return bisect.bisect_right(I[tm]["es"], t) - bisect.bisect_right(I[tm]["ee"], t)


def _diff(a, b):
    return None if a is None or b is None else a - b


def _lord_can_do(sb, tm, t):
    """The Lord damage tm can still do before 28:00: its build's measured Lord damage a second (all its players but the backline monks at the Lord) times
    the seconds each of them still has at the enemy's Lord, averaged over them: the seconds left less his run there from where he stands (a dead player
    waits for the base res and runs from his base: Scoreboard._reach), never under nought."""
    st = sb.st
    dps = sb.arch[tm]["lord_dps_measured"]
    who = [a for a in st.players[tm] if a not in _monks(sb, tm)] or list(st.players[tm])
    pit = st.geo.pit.get(3 - tm)
    if dps is None or pit is None: return None
    left = max(TIEBREAK_S - t, 0)
    return dps * sum(max(left - sb._reach(a, pit, t), 0) for a in who) / len(who)


def _lord_reach(s, sb, tm, t):
    """The tiebreak reached (R-975, his two ways a match still turns): the Lord damage lead over what the team behind can still do before 28:00
    (`_lord_can_do`), from the own side: +1 = the own team leads by all the enemy could still do with every damage dealer at the Lord from now, +2 = by twice
    that or the enemy cannot get there at all; negative where the own team is behind. Kept at REACH_MARKS (the largest mark the ratio reaches; under the
    first, nought). Nought at minute 10 for any lead (a lead of 1,000 against some 100,000 still to do), and the match at 27:30 with the team behind a hall
    away. Blank where either Lord's damage was not observed."""
    o, e = _own(s, sb, tm), _foe(s, sb, tm)
    if not (o["lord_damage_observed"] and e["lord_damage_observed"]): return None
    lead = o["lord_damage_dealt"] - e["lord_damage_dealt"]
    if not lead: return 0
    can = _lord_can_do(sb, 3 - tm if lead > 0 else tm, t)
    if can is None: return None
    r = abs(lead) / can if can > 0 else REACH_MARKS[-1]
    return (1 if lead > 0 else -1) * max([k for k in REACH_MARKS if k <= r], default=0)


def _lord_guard(s, sb, tm, t):
    """The guard of the Lord of the team ahead on Lord damage, which the team behind must go through to turn the tiebreak: 1 + its knights and Bodyguard
    alive, with + where the own team is the one ahead and - where the enemy is; 0 where neither leads. Blank as `_lord_reach`."""
    o, e = _own(s, sb, tm), _foe(s, sb, tm)
    if not (o["lord_damage_observed"] and e["lord_damage_observed"]): return None
    lead = o["lord_damage_dealt"] - e["lord_damage_dealt"]
    if not lead: return 0
    w = tm if lead > 0 else 3 - tm
    return (1 if lead > 0 else -1) * (1 + _npc(sb, w, t, "knight") + _npc(sb, w, t, "bodyguard"))


def _kills(sb, tm, t):
    """Kills by tm so far: the deaths of the enemy's players up to second t."""
    st = sb.st
    return sum(1 for a in st.players[3 - tm] for u in st.death_times.get(a, ()) if u <= t)


def _boosts(sb, tm, t):
    """Morale boosts tm has taken so far (`_boost_ticks`)."""
    return sum(1 for u in _boost_ticks(sb)[tm] if u <= t)


def _npcs_lost_lately(sb, tm, t):
    """tm's pit NPCs (knights, archers, Bodyguard) killed in the last PINNED_S seconds."""
    st = sb.st
    return sum(1 for a, v in st.geo.npcs.items() if v["team"] == tm and v.get("pit") and v["kind"] != "guild_lord" and t - PINNED_S < st.npc_dead.get(a, 1e9) <= t)


def _boost_near(s, sb, tm):
    """A boost under 30 s away and whether it can still be stopped (R-966, his rule: under 30 s the other team has to run or give the boost up): 2 where
    the holder's boost is 30 s or less away and the other team's flag cannot reach the stand before it (the scoreboard's time for that flag: its carrier's
    walk, or the run to a dropped flag or to the spawn and from there), 1 where it still can; + the own team holds, - the enemy; 0 otherwise."""
    side = _stand_side(s, sb, tm)
    if not side or not 0 < s["stand"]["boost_in"] <= 30: return 0
    other = _foe(s, sb, tm) if side == 1 else _own(s, sb, tm)
    return side * (1 if other["can_cap_before_boost"] else 2)


def _out_to_end(sb, tm, t):
    """tm's players dead now whom no base res brings back before 28:00 (the next base res is the match's end: from 26:00 on a death lasts unless a
    teammate resses him)."""
    st = sb.st
    if st.next_res(t) < TIEBREAK_S: return 0
    return sum(1 for a in st.players[tm] if not st.alive(a, t))


# ---- the fourth set (2026-12-02; notes 45, "The fourth set"): his list after the blending look, each tried alone on the four with the tiebreak reached
RES_SIGNET = 2
RES_RECHARGE = {304: 20, 305: 8, 306: 0, 314: 8, 1128: 15, 1222: 20, 1263: 5, 2866: 6, 791: 6, 2872: 12, 1481: 12, 3030: 20, 1778: 20}     # the res skills a player casts on a party member (data/skills.json, PvP and original ids): seconds of recharge
RES_UP_S = 12                 # a res cast was used where its target stands again within 12 s of its start, or the cast is recorded finished
BG_SINCE_S = 120              # the seconds since a Bodyguard died are read to two minutes; beyond, he is long dead
LATE_NPC_S = 1200             # "NPCs killed late": from 20:00
DMG_S = 20                    # the damage lead is read over the last 20 s (the Opus measurement's window)
FIGHT_APART = 2500            # the main fight: the two main groups within this of each other (as a split is told, `_splitting`)


def _res_index(sb):
    """Who holds a res and when each was used: {player: {skill: [seconds it was used]}}, for every res skill on his observed bar or that he was seen to
    cast. A cast counts as used where the raw record has it finished, or its target stands again within RES_UP_S. Checked against the raw record on 41
    matches (R-707; notes 45): 366 of 367 res casts begun are of a skill on the caster's observed bar; 72% of bars are seen whole, so a res never cast on
    a part-seen bar is missed."""
    if "_res_idx" in sb.__dict__: return sb._res_idx
    m = sb.m; held = {a: {k: [] for k in (m.A[a].get("bar") or []) if k == RES_SIGNET or k in RES_RECHARGE} for a in m.PL}
    by = {a: [] for a in m.PL}
    for e in m.o["ev"]:
        if e[2] in by and e[1] in ("cs", "ca", "cf", "cx", "ir"): by[e[2]].append(e)
    for a, L in by.items():
        for i, e in enumerate(L):
            if e[1] != "cs" or not (e[4] == RES_SIGNET or e[4] in RES_RECHARGE): continue
            nx = next((x for x in L[i + 1:] if x[0] - e[0] <= 100), None)
            up = e[3] is not None and any(m.alive(q) for q in (m.snap(e[3], e[0] + k) for k in range(20, 10 * RES_UP_S + 1, 10)) if q)
            held[a].setdefault(e[4], [])
            if up or (nx is not None and nx[1] == "cf"): held[a][e[4]].append(e[0] / 10)
    sb._res_idx = held
    return held


def _boost_ticks(sb):
    """Each team's morale boosts as seconds: every 120 s it held the stand unbroken since a cap (as the scoreboard's boost clock reads it)."""
    from common import BOOST_EVERY
    st = sb.st
    B = sb.__dict__.get("_boost_ticks")
    if B is None:
        B = {k: [] for k in st.teams}
        for i, (ct, who) in enumerate(st.caps):
            end = st.caps[i + 1][0] if i + 1 < len(st.caps) else st.end
            B[who] += [ct + BOOST_EVERY * k for k in range(1, int((end - ct) // BOOST_EVERY) + 1)]
        sb._boost_ticks = B
    return B


def _res_ready(sb, a, t):
    """Whether player a holds a res he can use at second t: a res skill recharged since he last used it, or a Resurrection Signet not used since his
    team's last morale boost (a boost recharges it)."""
    for k, used in _res_index(sb)[a].items():
        last = max((u for u in used if u <= t), default=None)
        if last is None: return True
        if k == RES_SIGNET:
            if any(last < b <= t for b in _boost_ticks(sb)[sb.m.team(a)]): return True
        elif last + RES_RECHARGE[k] <= t: return True
    return False


def _no_res_dead(sb, tm, t):
    """tm's dead players where nobody of tm alive holds a ready res (his definition, 2026-12-02: a death that leaves no living character on that team
    with a res skill recharged or a ready Res Signet, so the dead cannot come back before the base res); 0 where somebody can res."""
    st = sb.st
    dead = [a for a in st.players[tm] if not st.alive(a, t)]
    if common.FIT_BUILD: return round(len(dead) * _res_none(sb, tm, t), 3) if dead else 0       # Job P item 1: the dead times the chance nobody living can res
    if not dead or any(_res_ready(sb, a, t) for a in st.players[tm] if a not in dead): return 0
    return len(dead)


# ---- the fit's new inputs (D1, D2, D4, D5 and C7 of its list; `common.FIT_BUILD` only). Each reads a fact the engine already tells, by the second, and was
# checked against the stored fact at the same second (R-707). What is not read is blank, never nought (R-460).
def _res_hand(sb):
    """Every res a player holds and each cast of it: {player: (bar seen whole, {skill: [(begun, ended, spent)]})}. A cast ends where the raw record has it
    finished, interrupted or cancelled, at his own death, or, where the record shows no end, its cast time after it began. It is spent where it finished,
    where its target stood again (`_res_index`) or where an interrupt put the skill on its full recharge (knowledge/mechanics.md). An interrupted
    Resurrection Signet is read as still held, as `_res_ready` reads it: only a boost gives one back and no test of his says an interrupt takes it."""
    if "_res_hands" in sb.__dict__: return sb._res_hands
    m, st, idx, out = sb.m, sb.st, _res_index(sb), {}
    by = {a: [] for a in m.PL}
    for e in m.o["ev"]:
        if e[2] in by and e[1] in ("cs", "ca", "cf", "cx", "ir"): by[e[2]].append(e)
    for a, L in by.items():
        H = {k: [] for k in idx[a]}
        for i, e in enumerate(L):
            if e[1] != "cs" or e[4] not in H: continue
            t0, act = e[0] / 10, common.activation(m.sk(e[4])) or 0
            nx = next((x for x in L[i + 1:] if x[0] - e[0] <= 100 and x[1] != "ca"), None)
            how = nx[1] if nx is not None and nx[1] != "cs" else None
            end = nx[0] / 10 if how else t0 + act
            died = next((u for u in sorted(st.death_times.get(a, ())) if t0 < u < end), None)
            if died is not None: end, how = died, "died"
            H[e[4]].append((t0, end, how == "cf" or (how is None and t0 in idx[a][e[4]]) or (how == "ir" and e[4] != RES_SIGNET)))
        out[a] = (sum(1 for k in m.A[a].get("bar") or [] if k) == 8, H)
    sb._res_hands = out
    return out


def _res_in_hand(sb, a, t):
    """Whether player a holds a res at second t: 1 a res ready, or one he is casting that has not failed (D1); 0 none, his whole bar seen; None none seen
    on a bar that was not seen whole."""
    whole, H = _res_hand(sb)[a]
    for k, casts in H.items():
        last = None
        for t0, end, spent in casts:
            if t0 > t: break
            if t < end: return 1                                    # in his hands now: ready until it fails
            if spent: last = end
        if last is None: return 1
        if k == RES_SIGNET:
            if any(last < b <= t for b in _boost_ticks(sb)[sb.m.team(a)]): return 1
        elif last + RES_RECHARGE[k] <= t: return 1
    return 0 if whole else None


def _res_team(sb, tm, t):
    """Whether a living player of tm holds a res (D1): 1 one does, 0 none does, None nobody is seen to and a living player's bar was not seen whole. With
    `common.FIT_BUILD` on (Job P item 1): the expected number of reses in hand among the living, the sum of `_res_q`."""
    if common.FIT_BUILD: return round(sum(_res_q(sb, a, t) for a in sb.st.players[tm] if sb.st.alive(a, t)), 3)
    v = [_res_in_hand(sb, a, t) for a in sb.st.players[tm] if sb.st.alive(a, t)]
    return 1 if 1 in v else None if None in v else 0


def _no_res_monks(sb, tm, t):
    """tm's backline monks dead with no res in a living team mate's hands (C1's spot); None where one is dead and that is not read. With
    `common.FIT_BUILD` on: the dead backline monks times the chance that no living team mate holds a res (`_res_none`)."""
    dead = len(_monks(sb, tm)) - _monks_alive(sb, tm, t)
    if not dead: return 0
    if common.FIT_BUILD: return round(dead * _res_none(sb, tm, t), 3)
    r = _res_team(sb, tm, t)
    return None if r is None else 0 if r else dead


# ---- a res in hand from what is seen by the second (the fit's build, Job P item 1; batch read 31 B, R-1232): never the bar seen over the whole match,
# whose "no res" meant "never needed one". A res not yet seen is the chance that a player of his kind carries one, counted on the other matches.
CARRY_FILE = ("data", "model", "res_carry.json")
CARRY_THIN = 30               # a cell with fewer players with the occasion takes its line's pooled figure (the cut test's "too thin")
_CARRY = None


def carry_line(m, a):
    """The kind of player a hard res is counted by, from his professions alone (known at 0:00): (line, second), line Monk, Paragon, front (Warrior,
    Dervish, Assassin) or mid (the rest); second "Rt" where either profession is Ritualist, "Mo" a Monk second, else "other"."""
    p, s = m.A[a].get("p"), m.A[a].get("s")
    line = "monk" if p == "Monk" else "paragon" if p == "Paragon" else "front" if p in ("Warrior", "Dervish", "Assassin") else "mid"
    return line, "Rt" if "Ritualist" in (p, s) else "Mo" if s == "Monk" else "other"


def carry_signet(m, a):
    """The kind of player the Resurrection Signet is counted by: (Monk primary or not, his team's Monk primaries 1, 2 or 3+), professions alone."""
    n = sum(1 for b in m.PL if m.team(b) == m.team(a) and m.A[b].get("p") == "Monk")
    return "monk" if m.A[a].get("p") == "Monk" else "other", str(min(max(n, 1), 3))


def _carry_table():
    global _CARRY
    if _CARRY is None:
        import json, os
        path = os.path.join(common.REPO, *CARRY_FILE)
        try: _CARRY = json.load(open(path, encoding="utf-8"))
        except OSError: raise RuntimeError(f"the res carry table {path} is missing (tools/golden/res_carry.py makes it; R-460)")
    return _CARRY


def _carry_p(sb, which, key):
    """The chance a player of this kind carries the res (which: "hard" or "signet"), counted on the other matches: the table's totals less this match's own
    players; a cell under CARRY_THIN players with the occasion takes its line's pooled figure."""
    T = _carry_table(); own = T["matches"].get(sb.m.o["meta"]["id"], {}).get(which, {})
    def cell(k):
        occ, seen = T[which].get(k, (0, 0)); o = own.get(k, (0, 0))
        return occ - o[0], seen - o[1]
    occ, seen = cell("|".join(key))
    if occ < CARRY_THIN: occ, seen = cell(key[0])
    if occ < CARRY_THIN: raise RuntimeError(f"res carry table: {which} {key} has {occ} players with the occasion (R-460)")
    return seen / occ


def _res_seen(sb):
    """Each res cast as it can be read by the second: {player: {skill: [(begun, ended by, ended how, the second the end is in the record, the second it is
    known spent or None)]}}. The end is the raw record's finish, interrupt or cancel (within 10 s), or his death; spent where it finished, where an interrupt
    put a hard res on its full recharge, or, with no end in the record, from the second its target is seen standing again within RES_UP_S of its start."""
    if "_res_seen_" in sb.__dict__: return sb._res_seen_
    m, st = sb.m, sb.st; out = {a: {} for a in m.PL}
    by = {a: [] for a in m.PL}
    for e in m.o["ev"]:
        if e[2] in by and e[1] in ("cs", "ca", "cf", "cx", "ir"): by[e[2]].append(e)
    for a, L in by.items():
        for i, e in enumerate(L):
            if e[1] != "cs" or not (e[4] == RES_SIGNET or e[4] in RES_RECHARGE): continue
            t0 = e[0] / 10
            nx = next((x for x in L[i + 1:] if x[0] - e[0] <= 100 and x[1] != "ca"), None)
            how, at = (nx[1], nx[0] / 10) if nx is not None and nx[1] != "cs" else (None, None)
            end = at if at is not None else t0 + (common.activation(m.sk(e[4])) or 0)
            died = next((u for u in sorted(st.death_times.get(a, ())) if t0 < u < end), None)
            if died is not None: how, at = "died", died
            spent = at if how == "cf" or (how == "ir" and e[4] != RES_SIGNET) else None
            if how is None and e[3] is not None:
                spent = next(((e[0] + k) / 10 for k in range(20, 10 * RES_UP_S + 1, 10) if (lambda q: q and m.alive(q))(m.snap(e[3], e[0] + k))), None)
            out[a].setdefault(e[4], []).append((t0, how, at, spent))
    sb._res_seen_ = out
    return out


def _res_q(sb, a, t):
    """The chance player a holds a res he can use at second t (Job P item 1): a hard res and the Signet apart, each 1 or 0 where a cast of it has been seen
    by t (in his hands, or not spent, or recharged), else his kind's carry chance; q = 1 - (1 - hard)(1 - Signet)."""
    seen = _res_seen(sb)[a]
    def ready(k):
        last = None
        for t0, how, at, spent in seen[k]:
            if t0 > t: break
            if (at is None or at > t) and (spent is None or spent > t): return True         # begun, and no end or spending is in the record by t: held
            if spent is not None and spent <= t: last = spent
        if last is None: return True
        if k == RES_SIGNET: return any(last < b <= t for b in _boost_ticks(sb)[sb.m.team(a)])
        return last + RES_RECHARGE[k] <= t
    hard = [k for k in seen if k != RES_SIGNET and seen[k][0][0] <= t]
    h = float(any(ready(k) for k in hard)) if hard else _carry_p(sb, "hard", carry_line(sb.m, a))
    g = float(ready(RES_SIGNET)) if RES_SIGNET in seen and seen[RES_SIGNET][0][0] <= t else _carry_p(sb, "signet", carry_signet(sb.m, a))
    return 1 - (1 - h) * (1 - g)


def _res_none(sb, tm, t):
    """The chance that no living player of tm holds a res he can use at t: the product of 1 - q over the living."""
    p = 1.0
    for a in sb.st.players[tm]:
        if sb.st.alive(a, t): p *= 1 - _res_q(sb, a, t)
    return p


def _monk_band(sb, tm, t):
    """The band of tm's lower living backline monk on his four bands (D2; R-1044: 0 = 12 or under, 1 = 13 to 28, 2 = 29 to 38, 3 = 39 and over), on the pool
    of 62 and C7's reading of it (`Energy.pool_at`), as `energy.pool_track` tells it; None where none is alive or one is not read."""
    from energy import POOL_BANDS, pool_band
    E = sb.m.energy()
    if not E.ok: return None
    R = [E.pool_at(a, t) for a in _monks(sb, tm) if sb.st.alive(a, t)]
    return POOL_BANDS.index(pool_band(min(r["pool"] for r in R))) if R and all(r is not None and r["pool"] is not None for r in R) else None


def _spare_flag(sb, tm, t):
    """tm's spare flag with the stand not its own (D4): 2 in hands at home or on its way, 1 lying on the ground, 0 none taken up, the stand tm's own, or
    the flag in hands within the stand's range (the stand fight, C25's own group). The flag's life and place as `facts.stand_losses` reads them; None
    where the hall is not labelled or the place of the flag is not in the record."""
    from facts import _where, _place, SPARE_GROUPS
    M = _fit_moments(sb)
    if M.hall is None: return None
    if sb.st.stand_owner(t)[0] == tm: return 0
    L = next((L for L in M.flag_lives() if L["team"] == tm and L["start"] <= t and (L["end"] is None or L["end"] > t)), None)
    c = next((c for c in reversed(L["carries"]) if c[1] <= t), None) if L is not None else None
    if c is None: return 0
    held = c[2] is None or c[2] > t
    if not held: return 1
    w = _where(M, tm, M.P[c[0]][min(max(int(t), 0), M.T)])
    if w is None: return None
    return 0 if _place(w, True) == SPARE_GROUPS[1] else 2


def _heavy_in_reach(sb, tm, t):
    """tm's living players in a fight at -16% morale or worse with two or more of the enemy's damage dealers within their own range of them (D5; H47's S2),
    from the engine's own state by the second (`facts.states`). None past the last second that state holds."""
    import facts
    if "_fit_S" not in sb.__dict__:
        from forensics import Forensics
        sb._fit_S = facts.states(_fit_moments(sb), Forensics(sb.m.o["meta"]["id"], sb.m))
    S = sb._fit_S
    if any(t >= len(S[a]) for a in sb.st.players[tm]): return None
    return sum(1 for a in sb.st.players[tm] if (x := S[a][t]) is not None and x[2] and x[3] >= facts.REACH_N)


def _boost_certain(s, sb, tm):
    """Who has a boost coming that no flag can stop (C7; the state `_morale_certain` reads): +1 tm, -1 the enemy, 0 nobody."""
    side = _stand_side(s, sb, tm)
    if not side: return 0
    return 0 if (_foe(s, sb, tm) if side == 1 else _own(s, sb, tm))["can_cap_before_boost"] else side


def _npcs_late(sb, tm, t):
    """tm's NPCs (knights, archers, the Bodyguard, footmen) killed from LATE_NPC_S on, by second t."""
    st = sb.st
    return (sum(1 for a, v in st.geo.npcs.items() if v["team"] == tm and v.get("pit") and v["kind"] != "guild_lord" and LATE_NPC_S <= st.npc_dead.get(a, 1e9) <= t)
            + sum(1 for _, dt in footmen(sb.m)[tm] if dt is not None and LATE_NPC_S <= dt <= t))


def _bg_since(sb, tm, t):
    """Seconds since tm's Bodyguard died, to BG_SINCE_S; 0 while he lives."""
    st = sb.st
    td = min((st.npc_dead[a] for a, v in st.geo.npcs.items() if v["team"] == tm and v["kind"] == "bodyguard" and a in st.npc_dead), default=None)
    return 0 if td is None or td > t else min(int(t - td) + 1, BG_SINCE_S)


def _monks_killed_lately(sb, tm, t):
    """Deaths of tm's backline monks in the last WINDOW_S seconds."""
    return sum(1 for a in _monks(sb, tm) for u in sb.st.death_times.get(a, ()) if t - WINDOW_S < u <= t)


def _out_of_range(sb, tm, t):
    """tm's living players who are not backline monks and stand beyond casting range of every living backline monk of tm."""
    from common import CAST_R
    st = sb.st
    mk = [p for p in (st.pos(a, t)[0] for a in _monks(sb, tm) if st.alive(a, t)) if p]
    return sum(1 for a in st.players[tm] if a not in _monks(sb, tm) and st.alive(a, t) and (p := st.pos(a, t)[0]) and all(d(p, q) > CAST_R for q in mk))


def _monk_spread(sb, tm, t):
    """The widest distance between two of tm's living backline monks, in hundreds; 0 with fewer than two alive."""
    st = sb.st
    mk = [p for p in (st.pos(a, t)[0] for a in _monks(sb, tm) if st.alive(a, t)) if p]
    return round(max((d(p, q) for i, p in enumerate(mk) for q in mk[i + 1:]), default=0) / 100)


def _fight_half(sb, tm, t):
    """Whose half the main fight is on: +1 where the two main groups stand within FIGHT_APART of each other and the point between them is nearer the
    enemy's res shrine than tm's, -1 nearer tm's, 0 where there is no main fight."""
    st = sb.st
    a, b = st.centroid(st.main_group(tm, t), t), st.centroid(st.main_group(3 - tm, t), t)
    if not a or not b or d(a, b) > FIGHT_APART or not st.geo.base.get(tm) or not st.geo.base.get(3 - tm): return 0
    mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    x, y = d(mid, st.geo.base[3 - tm]), d(mid, st.geo.base[tm])
    return 0 if x == y else (1 if x < y else -1)


def _dmg_lately(sb, tm, t):
    """Damage tm's players dealt to the enemy's players in the last DMG_S seconds (the replay's own hits, gvg.report's amounts: R-717)."""
    import bisect
    D = sb.__dict__.get("_dmg_idx")
    if D is None:
        m = sb.m; team = {a: m.team(a) for a in m.PL}
        D = {k: ([], [0.0]) for k in sb.st.teams}
        for e in m.o["ev"]:
            if e[1] == "dm" and e[5] and team.get(e[2]) and team.get(e[3]) and team[e[2]] != team[e[3]]:
                ts, cs = D[team[e[2]]]; ts.append(e[0] / 10); cs.append(cs[-1] + e[5])
        sb._dmg_idx = D
    ts, cs = D[tm]
    return cs[bisect.bisect_right(ts, t)] - cs[bisect.bisect_right(ts, t - DMG_S)]


def _lord_unseen(sb): return set(sb.m.o.get("integrity", {}).get("lord_damage_unobserved", []))


def _aggr(sb, tm, t):
    """tm's aggressiveness by second t as gvg.report scores it (R-634: what decides 28:00; its Lord record, checked against the replays' hits, R-632 and
    ENGINE_NOTES 25); None where its Lord damage was not seen."""
    return None if tm in _lord_unseen(sb) else sb.m.extras().lord_record().aggressiveness(tm, t)


def _lord_hp(sb, tm, t):
    """tm's Lord's health as a share, gvg.report's estimate (R-635); 1 for a Lord its record holds no health of (never hit, as far as seen); None where
    the damage on him was not seen."""
    if (3 - tm) in _lord_unseen(sb): return None
    h = sb.m.extras().lord_record().health(tm, t)
    return 1.0 if not h or not h[1] else h[0] / h[1]


def _aggr_reach(sb, tm, t):
    """`_lord_reach` on the aggressiveness lead: what decides 28:00 is aggressiveness (R-634), not Lord damage alone."""
    o, e = _aggr(sb, tm, t), _aggr(sb, 3 - tm, t)
    if o is None or e is None: return None
    lead = o - e
    if not lead: return 0
    can = _lord_can_do(sb, 3 - tm if lead > 0 else tm, t)
    if can is None: return None
    r = abs(lead) / can if can > 0 else REACH_MARKS[-1]
    return (1 if lead > 0 else -1) * max([k for k in REACH_MARKS if k <= r], default=0)


# ---- the blind spots of the price (2026-12-02, R-996 and R-997; notes 45, "The blind spots"): what the clock makes certain (the base res, a boost no flag
# can stop) and a Lord under threat read from position (his point: attackers at the Lord, the pit's NPCs, the Lord's health, the defenders' run home)
OUT_OF_RES_DP = -60           # a player at 60% death penalty is not brought back by the base res
LORD_SECONDS = 120            # a Lord's seconds left and the seconds help needs are read to two minutes; beyond, and with nobody at him, it is 120


def _alive_after_res(sb, tm, t):
    """tm's players as they will stand after the next base res if nobody else dies: the living, and the dead whom the res brings back (every dead player
    under 60% death penalty). From 26:00 no base res comes before 28:00, so the dead stay down: the living alone."""
    st = sb.st
    late = st.next_res(t) >= TIEBREAK_S
    return sum(1 for a in st.players[tm] if st.alive(a, t) or (not late and st.morale(a, t) > OUT_OF_RES_DP))


def _morale_certain(s, sb, tm, t):
    """Own minus enemy morale as it will stand once a boost that cannot be stopped has landed: where a team holds the stand and the other team's flag cannot
    reach it before the boost (the scoreboard's time for that flag, as `_boost_near`), the holder's morale is read with the boost's gain already in it
    (`_boost_gain`), however far off the boost is; otherwise morale as it is."""
    v = _own(s, sb, tm)["morale_sum"] - _foe(s, sb, tm)["morale_sum"]
    side = _stand_side(s, sb, tm)
    if not side: return v
    other = _foe(s, sb, tm) if side == 1 else _own(s, sb, tm)
    if other["can_cap_before_boost"]: return v
    return v + side * _boost_gain(sb, tm if side == 1 else 3 - tm, t)


def _at_lord(sb, tm, t):
    """Who stands at tm's Lord at second t (within PIT_R + 500 of him, as `_in_pit`): (the enemy's damage dealers there, the enemy's backline monks there,
    tm's own players there, tm's living players elsewhere). A damage dealer is every player who is not a backline monk (R-698)."""
    st = sb.st; pit = st.geo.pit.get(tm)
    near = lambda a: st.alive(a, t) and d(st.pos(a, t)[0], pit) < PIT_R + 500
    foes = [a for a in st.players[3 - tm] if near(a)]
    mk = set(_monks(sb, 3 - tm))
    return ([a for a in foes if a not in mk], [a for a in foes if a in mk], [a for a in st.players[tm] if near(a)], [a for a in st.players[tm] if not near(a)])


def _lord_hp_start(sb, tm, t):
    """tm's Lord's health in points at the start of second t (the fit's build, Job P item 3): lord.py's health after the second before, never with the
    hits of second t itself (`LordState.health_abs` at t holds them, which read who is being hit now); his base health at 0; 0 where he died before t;
    None where the damage on him was not observed."""
    L = sb.lordstate
    if 3 - tm in L.unobserved: return None
    if L.dead[tm] is not None and L.dead[tm] < t: return 0.0
    S = L._hp[tm]; i = int(t) - 1
    return float(L.base_hp[tm]) if i < 0 else S[min(i, len(S) - 1)]


def _lord_health_diff(s, sb, tm, t):
    """own minus enemy Lord health as a share of its max (lord_health_diff); with `common.FIT_BUILD` on, each at the second's start (`_lord_hp_start`)."""
    if not common.FIT_BUILD:
        o, e = O(s, sb, tm)["lord_health"], E(s, sb, tm)["lord_health"]
        return o - e if o is not None and e is not None else None
    L = sb.lordstate
    h = [_lord_hp_start(sb, k, t) for k in (tm, 3 - tm)]
    if None in h: return None
    o, e = (round(v / L.max_hp(k, t), 3) for v, k in zip(h, (tm, 3 - tm)))
    return o - e


def _lord_kill_s(sb, tm, t):
    """The seconds tm's Lord has left with the enemy's damage dealers who stand at him now: his health (lord.py's, in health points) over their Lord damage
    a second, which is their build's measured Lord damage a second with every damage dealer at the Lord (`lord_dps_measured`) times the share of its
    damage dealers who are there. To LORD_SECONDS; LORD_SECONDS with nobody at him. None where the damage on him was not observed or the build has no
    measured rate. The pit's NPCs are not in it: the fit reads them beside it (the pairs of `the Lord under threat`)."""
    st = sb.st
    L = sb.lordstate; hp = _lord_hp_start(sb, tm, t) if common.FIT_BUILD else L.health_abs(tm, t)
    dps = sb.arch[3 - tm]["lord_dps_measured"]
    if hp is None or dps is None or st.geo.pit.get(tm) is None: return None
    dealers = [a for a in st.players[3 - tm] if a not in _monks(sb, 3 - tm)] or list(st.players[3 - tm])
    att = _at_lord(sb, tm, t)[0]
    if not att or dps <= 0: return LORD_SECONDS
    return round(min(hp / (dps * len(att) / len(dealers)), LORD_SECONDS), 1)


def _lord_help_s(sb, tm, t):
    """The seconds until tm has as many players at its Lord as the enemy has there (damage dealers and monks): 0 where it has them already or nobody of
    the enemy is there; otherwise the run of the last defender needed, of tm's players elsewhere taken nearest first (`Scoreboard._reach`: a dead player
    waits for the base res and runs from his base). To LORD_SECONDS; LORD_SECONDS where tm has not that many players."""
    st = sb.st; pit = st.geo.pit.get(tm)
    if pit is None: return None
    att, mk, home, away = _at_lord(sb, tm, t)
    need = len(att) + len(mk) - len(home)
    if not att or need <= 0: return 0
    away = sorted(sb._reach(a, pit, t) for a in away)
    return LORD_SECONDS if need > len(away) else round(min(away[need - 1], LORD_SECONDS), 1)


def monk_cover(ids, n=40):
    """`features.py monk-cover`: gvg.report's fields behind the third set's monk inputs set against the raw record on n matches spread over the pool
    (R-707), printed. An interrupt of a backline monk: the monk's raw interrupt or stopped cast within a second. A hex on a monk, an enchantment on a
    player: its caster's cast of that skill begun at that target in the 6 s before, the raw effect on the target within 0.3 s, a cast of them stopped
    before the effect, and the seconds an interval runs on past its target's death. A knock-down: the raw track's (`k`, KD_APART_S apart) with a row
    in the 3 s before."""
    import bisect, collections
    C = collections.Counter()
    near = lambda L, t, lo, hi: (lambda i: i < len(L) and L[i] <= t + hi)(bisect.bisect_left(L, t + lo))
    ids = ids[::max(1, len(ids) // n)][:n]
    for rid in ids:
        m = Match.from_branch(rid); o = m.o
        from common import monk_kind
        monks = {a for a in m.PL if monk_kind(m, a) == "backline"}
        R = collections.defaultdict(lambda: collections.defaultdict(list))
        for e in o["ev"]:
            if e[1] == "ir": R["ir"][e[2]].append(e[0]); R["stop"][e[2]].append(e[0])
            elif e[1] == "cx": R["stop"][e[2]].append(e[0])
            elif e[1] == "ea": R["ea"][e[2]].append(e[0])
            elif e[1] == "cs": R["cs"][(e[2], e[4], e[3])].append(e[0])
            elif e[1] == "dt": R["dt"][e[2]].append(e[0])
        for D in R.values():
            for L in D.values(): L.sort()
        rows = collections.defaultdict(list)
        for x in o.get("interrupts") or []:
            if x[0] is None or x[3] not in monks: continue
            rows[x[3]].append(x[0]); C["interrupts of monks listed"] += 1; C["  with the monk's raw interrupt or stopped cast within 1 s"] += near(R["stop"][x[3]], x[0], -10, 10)
        for a in monks:
            for t in R["ir"][a]: C["raw interrupts of monks"] += 1; C["  with a row within 0.3 s"] += near(sorted(rows[a]), t, -3, 3)
            T = m.TR.get(str(a)); last = -1e9
            kd = sorted(x[0] for x in o.get("knockdowns") or [] if x[0] is not None and x[2] == a)
            for i, c in enumerate(T["st"] if T else ()):
                if c != "k": continue
                if T["t"][i] - last > 10 * KD_APART_S: C["knock-downs of monks in the raw track"] += 1; C["  with a row of gvg.report's list in the 3 s before"] += near(kd, T["t"][i], -30, 5)
                last = T["t"][i]
        for x in o.get("effects") or []:
            s, e, fam, sk, cas, tg = x[:6]
            if s is None or s < 0 or not ((fam == "h" and tg in monks) or (fam == "e" and tg in m.PL)): continue
            k = "hexes on monks" if fam == "h" else "enchantments on players"
            L = R["cs"][(cas, sk, tg)] or R["cs"][(cas, sk, None)]; i = bisect.bisect_right(L, s + 3) - 1
            c0 = L[i] if i >= 0 and L[i] >= s - 60 else None
            C[k] += 1; C[f"  {k}: the caster's cast begun in the 6 s before"] += c0 is not None; C[f"  {k}: the raw effect on the target within 0.3 s"] += near(R["ea"][tg], s, -3, 3)
            C[f"  {k}: the cast stopped or interrupted before the effect"] += c0 is not None and near(R["stop"][cas], c0, 1, max(s - c0, 1))
            if e is not None:
                D = R["dt"][tg]; j = bisect.bisect_left(D, s + 1); C[f"  {k}: seconds up"] += (e - s) // 10
                if j < len(D) and D[j] < e - 10: C[f"  {k}: seconds past the target's death"] += (e - D[j]) // 10
    print(f"the monk inputs' fields against the raw record, {len(ids)} matches (R-707):")
    for k, v in C.items(): print(f"{k}: {v:,}")
    return C


def blind_cover(ids):
    """`features.py blind-cover`: the blind spots' inputs set against the raw record (R-707), counted over `ids` and returned (the command prints it).
    The res: every dead player at the last reading before a base res, by whether the input says the res brings him back, against whether the track has
    him alive 5 s after it. A certain boost: every reading with a holder, by whether the input reads the boost as certain and how far off it is, against
    whether the stand was still the holder's at the boost (the replay's caps). The Lord: every reading with a damage dealer at a Lord, by the seconds
    the input gives him, whether help comes later than that and whether his knights and Bodyguard are dead, against whether he died within 60 s."""
    import collections
    C = collections.Counter()
    for rid in ids:
        st = GameState(Match.from_branch(rid)); sb = Scoreboard(st); L = sb.lordstate
        for t in range(0, min(st.end - 1, TIEBREAK_S), STEP):
            s = sb.at(t)
            for tm in st.teams:
                if st.next_res(t) - t <= STEP and st.next_res(t) + 5 < st.end:
                    for a in st.players[tm]:
                        if st.alive(a, t): continue
                        k = "the res: dead, said back" if st.morale(a, t) > OUT_OF_RES_DP else "the res: dead at 60, said not back"
                        C[k] += 1; C[k + ", alive 5 s after the res"] += st.alive(a, st.next_res(t) + 5)
                if _stand_side(s, sb, tm) == 1 and t + s["stand"]["boost_in"] < st.end:
                    b = s["stand"]["boost_in"]; sure = not _foe(s, sb, tm)["can_cap_before_boost"]
                    k = f"a boost {'certain' if sure else 'that can be stopped'}, {'0 to 30' if b <= 30 else '30 to 60' if b <= 60 else '60 to 120'} s off"
                    C[k] += 1; C[k + ", landed"] += not any(t < ct <= t + b and who != tm for ct, who in st.caps)
                ks = _lord_kill_s(sb, tm, t)
                if ks is not None and _at_lord(sb, tm, t)[0]:
                    hs = _lord_help_s(sb, tm, t)
                    k = (f"a Lord with {'under 15' if ks < 15 else '15 to 30' if ks < 30 else '30 to 60' if ks < 60 else '60 or more'} s left, "
                         f"{'help later' if hs > ks else 'help in time'}, {'guard dead' if L.exposed(tm, t) else 'guard alive'}")
                    C[k] += 1; C[k + ", dead within 60 s"] += L.dead[tm] is not None and t < L.dead[tm] <= t + 60
    return C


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
     lambda s, sb, tm, t, x: _lord_health_diff(s, sb, tm, t)),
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
    # the third set (2026-12-02; notes 45 "The third set"; his word: everything on the list but the health lead by hall and more matches)
    ("monk_hexes_diff", "hexes put on the enemy's backline monks in the last 30 s minus those put on the own (gvg.report's effects, checked against the "
     "raw record, R-707). Proposed 2026-12-02 from the Opus measurement: the fifth of readings furthest ahead wins 3.5 points more than said (+0.7 to +6.4)",
     lambda s, sb, tm, t, x: _diff(_lately(sb, 3 - tm, t, "hex"), _lately(sb, tm, t, "hex"))),
    ("monk_intr_diff", "interrupts landed on the enemy's backline monks in the last 30 s minus those on the own (gvg.report's list, checked, R-707). "
     "Proposed 2026-12-02 from the Opus measurement: an enemy monk interrupted +1.1 (+0.2 to +2.1)",
     lambda s, sb, tm, t, x: _diff(_lately(sb, 3 - tm, t, "intr"), _lately(sb, tm, t, "intr"))),
    ("monk_kd_diff", "knock-downs of the enemy's backline monks in the last 30 s minus those of the own, read from the raw track (gvg.report's list "
     "misses a quarter of them, R-707). Proposed 2026-12-02 from the Opus measurement: an enemy monk knocked down +1.7 (+0.7 to +2.7)",
     lambda s, sb, tm, t, x: _diff(_lately(sb, 3 - tm, t, "kd"), _lately(sb, tm, t, "kd"))),
    ("ench_up_diff", "own minus enemy enchantments up on the team's players now (gvg.report's intervals, checked, R-707: their ends are its model in half). "
     "Proposed 2026-12-02 from the Opus measurement: the fifth furthest ahead +2.6 (+0.2 to +5.0)",
     lambda s, sb, tm, t, x: _diff(_ench_up(sb, tm, t), _ench_up(sb, 3 - tm, t))),
    ("lord_reach", "the tiebreak reached: the own Lord damage lead over the Lord damage the team behind can still do before 28:00 (its build's measured "
     "Lord damage a second times the seconds its damage dealers still have at the Lord after their run there), at the marks 0.1 to 2; negative where "
     "the own team is behind; blank where Lord damage was not observed. Proposed 2026-12-02 (R-975): a lead of 1,000+ from 27:00 is said 82% and wins 98%",
     lambda s, sb, tm, t, x: _lord_reach(s, sb, tm, t)),
    ("lord_guard", "the guard of the Lord of the team ahead on Lord damage: 1 + its knights and Bodyguard alive, + where the own team is ahead, - where "
     "the enemy is, 0 where neither leads. Proposed 2026-12-02 with lord_reach (R-975: the team behind has to kill the defence and the Lord before 28:00)",
     lambda s, sb, tm, t, x: _lord_guard(s, sb, tm, t)),
    ("kills_so_far_diff", "own minus enemy kills since 0:00. Proposed 2026-12-02 (R-972: a team ahead on the field by minute 12 is 'not as weak as their "
     "strength makes them seem'): with the strength gap it is the rating learned from the match; death penalty forgets a kill at the next boost",
     lambda s, sb, tm, t, x: _kills(sb, tm, t) - _kills(sb, 3 - tm, t)),
    ("boosts_so_far_diff", "own minus enemy morale boosts taken since 0:00. Proposed 2026-12-02 with kills_so_far_diff (R-972)",
     lambda s, sb, tm, t, x: _boosts(sb, tm, t) - _boosts(sb, 3 - tm, t)),
    ("npcs_lost_lately_diff", "enemy minus own pit NPCs (knights, archers, Bodyguard) killed in the last 180 s. Proposed 2026-12-02 with pinned_diff_s: "
     "a team held in its base with its NPCs falling",
     lambda s, sb, tm, t, x: _npcs_lost_lately(sb, 3 - tm, t) - _npcs_lost_lately(sb, tm, t)),
    ("boost_near", "a boost 30 s or less away: 2 where the other team's flag cannot reach the stand before it, 1 where it still can; + the own team holds "
     "the stand, - the enemy; 0 otherwise. Proposed 2026-12-02 (R-966, his rule): both prices say 2 to 3 points too little in the last 30 s before a boost",
     lambda s, sb, tm, t, x: _boost_near(s, sb, tm)),
    ("out_to_end_diff", "enemy minus own players dead whom no base res brings back before 28:00 (from 26:00 on). Proposed 2026-12-02: a death costs more "
     "late; the model reads players alive at 27:00 as at minute 10",
     lambda s, sb, tm, t, x: _out_to_end(sb, 3 - tm, t) - _out_to_end(sb, tm, t)),
    ("pinned_diff_s", "seconds of the last 180 the enemy was held in its base (60 points more of it at home than of the own team) minus the seconds the "
     "own team was (features.table, from turtle_diff). Proposed 2026-12-02: a team held in its base from minute 20 is said 6 to 7 points too high, and "
     "the one reading of turtle_diff did not mend it", None),
    ("fight_state_before", "the fight state 10 to 20 s ago (the mean of those readings; features.table). Proposed 2026-12-02: beside the fight state now "
     "it tells a fight that has turned from a swing of one reading (smoothing the input itself cost on the test)", None),
    # the fourth set (2026-12-02; notes 45 "The fourth set"): his list after the blending look
    ("no_res_dead_diff", "enemy minus own players dead where nobody alive on their team holds a ready res (a res skill recharged, or a Resurrection "
     "Signet not used since the team's last boost), so the dead stay down to the base res; 0 where a teammate can res. Proposed 2026-12-02 by Denning",
     lambda s, sb, tm, t, x: _no_res_dead(sb, 3 - tm, t) - _no_res_dead(sb, tm, t)),
    ("npcs_late_diff", "enemy minus own NPCs (knights, archers, the Bodyguard, footmen) killed from 20:00 on. Proposed 2026-12-02 by Denning (R-968: "
     "'if a game is going to 28, we generally think NPCs are worth a lot')",
     lambda s, sb, tm, t, x: _npcs_late(sb, 3 - tm, t) - _npcs_late(sb, tm, t)),
    ("bodyguard_since_diff", "seconds since the enemy's Bodyguard died minus the seconds since the own did (each to 120; 0 while he lives). Proposed "
     "2026-12-02 from the Opus measurement: at the kill the price jumps too far, then the team still wins 1.5 points more than said",
     lambda s, sb, tm, t, x: _bg_since(sb, 3 - tm, t) - _bg_since(sb, tm, t)),
    ("monk_killed_lately_diff", "the enemy's backline monks killed in the last 30 s minus the own. Proposed 2026-12-02 from the Opus measurement: a monk's "
     "death matters at the kill (+1.3 to +1.5 beyond any death), not as a count after",
     lambda s, sb, tm, t, x: _monks_killed_lately(sb, 3 - tm, t) - _monks_killed_lately(sb, tm, t)),
    ("out_of_range_diff", "enemy minus own living players beyond casting range of every living backline monk of their team. Proposed 2026-12-02 by "
     "Denning (positioning; the Opus measurement found no gap)",
     lambda s, sb, tm, t, x: _out_of_range(sb, 3 - tm, t) - _out_of_range(sb, tm, t)),
    ("monk_spread_diff", "enemy minus own widest distance between two living backline monks, in hundreds. Proposed 2026-12-02 with out_of_range_diff",
     lambda s, sb, tm, t, x: _monk_spread(sb, 3 - tm, t) - _monk_spread(sb, tm, t)),
    ("fight_half", "whose half the main fight is on: +1 the enemy's, -1 the own, 0 no main fight (the main groups 2,500+ apart). Proposed 2026-12-02 "
     "from the Opus measurement: the main fight on the enemy half +1.4 (+0.3 to +2.3)",
     lambda s, sb, tm, t, x: _fight_half(sb, tm, t)),
    ("dmg_lately_diff", "own minus enemy damage dealt to the other team's players in the last 20 s. Proposed 2026-12-02 from the Opus measurement: the "
     "fifth furthest ahead +2.0 (+0.3 to +3.6); it moves with the health lead (0.63)",
     lambda s, sb, tm, t, x: round(_dmg_lately(sb, tm, t) - _dmg_lately(sb, 3 - tm, t))),
    ("aggr_diff", "own minus enemy aggressiveness as gvg.report scores it (R-634: what decides 28:00); blank where Lord damage was not seen. Proposed "
     "2026-12-02 from the blending look: the stand-in reads it and is the one price that adds to the win model",
     lambda s, sb, tm, t, x: (lambda a, b: None if a is None or b is None else round(a - b))(_aggr(sb, tm, t), _aggr(sb, 3 - tm, t))),
    ("lord_hp_gr_diff", "own minus enemy Lord's health as a share, gvg.report's estimate (R-635); blank where the damage was not seen. Proposed 2026-12-02 "
     "with aggr_diff (the stand-in reads it)",
     lambda s, sb, tm, t, x: (lambda a, b: None if a is None or b is None else round(a - b, 3))(_lord_hp(sb, tm, t), _lord_hp(sb, 3 - tm, t))),
    ("aggr_reach", "the tiebreak reached on aggressiveness: lord_reach with the aggressiveness lead in the Lord damage lead's place (R-634). Proposed "
     "2026-12-02 by Claude with aggr_diff",
     lambda s, sb, tm, t, x: _aggr_reach(sb, tm, t)),
    # the blind spots of the price (2026-12-02, R-996 and R-997; notes 45 "The blind spots")
    ("alive_after_res_diff", "own minus enemy players as they will stand after the next base res if nobody else dies (the living and the dead under 60% "
     "death penalty; from 26:00 the living alone). Proposed 2026-12-02 (R-996; Opus's look at R-947's moments): a team's dead count at full value until "
     "the base res brings them back (Book v Fun 1:53: 98% with three enemies 7 s from the res, then 2%)",
     lambda s, sb, tm, t, x: _alive_after_res(sb, tm, t) - _alive_after_res(sb, 3 - tm, t)),
    ("morale_certain_diff", "own minus enemy morale as it will stand once a boost that cannot be stopped has landed (the holder's morale with the boost's "
     "gain in it wherever the other team's flag cannot reach the stand before the boost; otherwise morale as it is). Proposed 2026-12-02 (R-996): a "
     "boost certain for 50 s was priced only when it landed (RACK v OG 6:57: 35 points in one 5 s step)",
     lambda s, sb, tm, t, x: _morale_certain(s, sb, tm, t)),
    ("lord_kill_s_diff", "the seconds the own Lord has left minus the seconds the enemy's has, each with the damage dealers standing at him now: his "
     "health over their build's measured Lord damage a second times the share of its damage dealers there (to 120; 120 with nobody at him); + = the "
     "enemy's Lord dies sooner; blank where Lord damage was not observed. Proposed 2026-12-02 by Denning (R-997: 'this is why position is important'): "
     "a Lord kill under way was priced only when he died (One v Team 22:55: 96% with the enemy at the Bodyguard)",
     lambda s, sb, tm, t, x: (lambda v: None if v is None else round(v, 1))(_diff(_lord_kill_s(sb, tm, t), _lord_kill_s(sb, 3 - tm, t)))),
    ("lord_help_s_diff", "the seconds until the enemy has as many players at its Lord as the own team has there, minus the same for the own Lord (the "
     "run of the last defender needed, a dead one waiting for the base res; to 120; 0 where the defenders are there or nobody attacks); + = the "
     "enemy's help is further off. Proposed 2026-12-02 by Denning (R-997: 'the nearest defender is like 40s away')",
     lambda s, sb, tm, t, x: (lambda v: None if v is None else round(v, 1))(_diff(_lord_help_s(sb, 3 - tm, t), _lord_help_s(sb, tm, t)))),
    ("lord_att_monks_diff", "own backline monks standing at the enemy's Lord with a damage dealer minus the enemy's at the own Lord. Proposed 2026-12-02 "
     "by Denning (R-997: '3 damage and a monk on the lord')",
     lambda s, sb, tm, t, x: (lambda a, b: (len(a[1]) if a[0] else 0) - (len(b[1]) if b[0] else 0))(_at_lord(sb, 3 - tm, t), _at_lord(sb, tm, t))),
] + [(n + "_smooth", f"{n}, smoothed: the middle of its last three readings (features.table). Proposed 2026-12-02 in the audit: this count swings for one "
      "reading and back thousands of times (a player a step outside a group or a pit), and the chance with it", None) for n in SMOOTHED]
# The inputs to try in the next fit (R-1049, R-1055; D1, D2, D4, D5 and C7 of the fit's list): in the tables only with `common.FIT_BUILD` on, and in no model
# until a run of `model.py candidates` keeps them.
FIT_CANDIDATES = [
    ("res_ready_own", "a res in the own team's hands: 1 where a living player holds one ready or is casting one that has not failed, 0 where none does; blank "
     "where nobody is seen to hold one and a living player's bar was not seen whole (D1). The two teams are apart, so the half that is read stays read",
     lambda s, sb, tm, t, x: _res_team(sb, tm, t)),
    ("res_ready_enemy", "a res in the enemy's hands, as res_ready_own (D1)", lambda s, sb, tm, t, x: _res_team(sb, 3 - tm, t)),
    ("no_res_monk_own", "own backline monks dead with no res in a living team mate's hands; blank where a monk is dead and that is not read (D1 at C1's spot: "
     "a monk lost with no res ready)", lambda s, sb, tm, t, x: _no_res_monks(sb, tm, t)),
    ("no_res_monk_enemy", "the enemy's backline monks dead with no res in hand, as no_res_monk_own (D1)", lambda s, sb, tm, t, x: _no_res_monks(sb, 3 - tm, t)),
    ("monk_band_own", "the own lower backline monk's energy on his four bands (0 = 12 or under, 1 = 13 to 28, 2 = 29 to 38, 3 = 39 and over, of the pool of "
     "62); blank where none is alive or one is not read (D2, R-1044)", lambda s, sb, tm, t, x: _monk_band(sb, tm, t)),
    ("monk_band_enemy", "the enemy's lower backline monk's energy on the same four bands (D2, R-1044)", lambda s, sb, tm, t, x: _monk_band(sb, 3 - tm, t)),
    ("spare_flag_diff", "a spare flag with the stand not the team's own: 2 in hands at home or on its way, 1 lying, 0 none or the stand its own; own less enemy; "
     "blank where the flag's place is not read (D4)", lambda s, sb, tm, t, x: _diff(_spare_flag(sb, tm, t), _spare_flag(sb, 3 - tm, t))),
    ("heavy_in_reach_diff", "enemy minus own players in a fight at -16% morale or worse with two or more enemy damage dealers within their range of them (D5, H47)",
     lambda s, sb, tm, t, x: _diff(_heavy_in_reach(sb, 3 - tm, t), _heavy_in_reach(sb, tm, t))),
    ("boost_certain", "a boost coming that no flag can stop: +1 the own team's, -1 the enemy's, 0 none (C7)", lambda s, sb, tm, t, x: _boost_certain(s, sb, tm)),
]
DESCRIPTIONS = {n: dsc for n, dsc, _ in VARIABLES + CANDIDATES + PRICE_CANDIDATES + FIT_CANDIDATES}


def table(st, sb, strength=None, step=STEP):
    """One row per step seconds per team: match, team, t, won, then every variable."""
    m = st.m
    win = (m.o["meta"].get("result") or {}).get("winning_team_id")
    rows = []
    over = None
    inputs = VARIABLES + CANDIDATES + PRICE_CANDIDATES
    if common.FIT_BUILD: mend_living(st); over = result_second(st, sb); inputs = inputs + FIT_CANDIDATES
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
            if over is not None: r["over"] = over
            for n, _, fn in inputs:
                if fn is not None: r[n] = fn(s, sb, tm, t, x)
            rows.append(r)
        mine = [r for r in rows if r["team"] == m.tag[tm]]          # the smoothed counts: the middle of this reading and the two before it
        for n in SMOOTHED:
            for i, r in enumerate(mine):
                v = sorted(q[n] for q in mine[max(0, i - SMOOTH_READINGS + 1):i + 1])
                r[n + "_smooth"] = v[len(v) // 2]
        w = max(PINNED_S // step, 1)                                   # the third set's two columns that read the rows before
        back = [k for k in range(1, len(mine)) if BEFORE_S[0] <= k * step <= BEFORE_S[1]]
        for i, r in enumerate(mine):
            td = [q["turtle_diff"] for q in mine[max(0, i - w + 1):i + 1]]
            r["pinned_diff_s"] = step * (sum(1 for v in td if v <= -PINNED_SHARE) - sum(1 for v in td if v >= PINNED_SHARE))
            fs = [mine[i - k]["fight_state"] for k in back if i - k >= 0 and mine[i - k]["fight_state"] is not None]
            r["fight_state_before"] = round(sum(fs) / len(fs), 3) if fs else None
    return rows


if __name__ == "__main__" and sys.argv[1:2] == ["time-down"]:
    import common
    ids = common.replay_ids()
    res = time_down(ids)
    print(f"time down, {len(ids)} matches (seconds to the base res | a living teammate within reach: mean seconds still down, readings):")
    for k, v in res.items(): print(f"  {k}: {v['mean_s']} s ({v['readings']:,} readings, {v['matches']} matches)")
elif __name__ == "__main__" and sys.argv[1:2] == ["blind-cover"]:
    import moments
    ids = moments.dev_ids()
    C = blind_cover(ids)
    print(f"the blind spots' inputs against the raw record, {len(ids)} matches of the development set (R-707):")
    for k in sorted(k for k in C if "," not in k.split(": ")[-1] or not k.endswith(("res", "landed", "60 s"))): print(f"{k}: {C[k]:,}")
elif __name__ == "__main__" and sys.argv[1:2] == ["monk-cover"]:
    import common
    monk_cover(common.replay_ids())
elif __name__ == "__main__":
    from strength import strength_gap
    st = GameState(Match.from_branch(sys.argv[1])); sb = Scoreboard(st)
    rows = table(st, sb, strength_gap, 60 if len(sys.argv) < 3 else 1)
    want = int(sys.argv[2]) if len(sys.argv) > 2 else None
    for r in rows:
        if want is None or r["t"] == want: print({k: (round(v, 1) if isinstance(v, float) else v) for k, v in r.items()})
