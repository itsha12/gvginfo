"""The opening's errands as one record (round 12's added list, PLAN 8; R-878, R-924, R-928 to R-931, R-937, R-970, R-971, R-992). Stored on the match
(`facts3.add`, key "errands"), read by no play (R-496) and by no input of the win model (R-971: the seed is stored so that the fit can try it).

One record a match: {"note", "hall", "errands": [entry, ...]} (Druid's Isle also "vines"). Each hall with an errand has its readers in ERRANDS; a hall that gets one later (Warrior's
Isle's repair kit and Burning Isle's flame sentinels, R-879, R-1143, after the Train batch) is one more line there, written to the same entry, never a new
record. An entry is one team's one errand:
  errand    "vine seed" | "top obelisk"
  team      the tag of the team that went
  who       the players that went (role names), the one who did it first
  went      the second it began (the carrier's last second at the seed's place before it moved; the flag's pickup for the obelisk)
  done      True if it was done (the seed capped on a circle; the obelisk capped), else False
  at        the second it was done, to the tenth (gvg.report's own flag object, R-481), else None
  by        who did it (the carrier), else None
  stopped   None if done; else {"t", "how", "by"}: when and how it stopped and, where an enemy player stopped it, who
  opening   inside the opening's errand window (the seed by 1:30, the obelisk in the first minute, R-992)
  ...       the errand's own fields (below)
The vine seed (R-928: four answers for each team; R-930: either team may take either seed, a vine stays up all match, a dropped seed is no weapon):
  whose "own" or "theirs" (whose seed it is); circle "own" or "theirs" (whose circle it went to); answer, R-928's: "own circle", "their circle" (by 1:30),
  "capped later" (after 1:30), "kept home" (never at a circle), "not told" (job E2); chain, every record of the seed [second, x, y, at] in order.
  A seed is a flag object of its opening type, or of a type first seen within SEED_RETYPE of where it last lay with no flag event within 2 s (the
  pregame lists a seed put down where it last lay under a new type: Team v Apes, -0:25); a type stops being the seed's when an object of it lies at a flag
  spawn or the stand (the game gives the seed types to new flags). The cap is its last record at a circle (within CIRCLE_R of the outer "Vine seed"
  label). A circle capped twice stops the run (R-460).
  The vine read from crossings (job E2; his word, 18 Dec): each base's vine is up from the first second a living player stands on its own ground (VINES,
  measured by job V), or a crossing's start if earlier; the record's "vines" holds, for each base, `up`, `first`, `how`, `cap`, every crossing (second,
  team, player, "in" or "out" of that base) and `not_told` (objects at a circle whose vine is never up). A seed at a circle and then listed elsewhere is
  capped there if its vine is up afterwards (the observer's type is a slot reused for flags and seeds: the later records go to `type_later`), "not told"
  (done None) if its vine is never up. A vine up with no seed capped at its circle takes the last object at the circle as the cap (`read_by`), the seed
  being the one whose last record its carrier stood at most lately (else seed_of None, `whose_read`); no object there stops the run (R-460).
  `vine_up` on a capped seed: its vine's first second when that is not before the cap less VINE_LAG (else None; job E's caps keep their answer).
The top obelisk (Isle of Meditation's second "Flag stand" label; R-931: a cap is a put-down there followed by the flag at its spawn with no capture,
a flag only dropped there is no cap):
  put_down  the carrier's put-down at the obelisk (the timeline's drop, else his first second within OBELISK_R), and lag, the flag object's second less it
  told      the second as it is told: the tenth rounded (R-970: the engine dropped the tenth, 0:28.9 told as 0:28; the second left is the game's, not
            the record's, and no fixed lag is added to answer his rows, R-465)
  with      team mates within common.CAST_R of the carrier at the cap
  held_to   the second the other team next capped it, else the match's end; fireballs, the beach statues' Fireballs (skill 1318, gvg.report's damage hints)
            on each team while it is held, by player. A Fireball on the holder is a fault and stops the run (R-460).
  An errand that reached the obelisk but did not cap stops "put down, not capped" (R-931), "carrier died", or "returned"."""
import math
import common

NOTE = ("The opening's errands, one entry a team's errand (R-878): Druid's Isle's vine seed (R-928's four answers, whose seed, whose circle, the seed's "
        "records; each base's vine read from crossings) and Isle of Meditation's top obelisk (each carry to it, capped or not; the cap's second kept to the tenth, R-970). Warrior's Isle and "
        "Burning Isle are added as entries of the same shape. Read by no play (R-496) and by no input of the win model (R-971).")
SEED_BY = 90            # the seed's opening: by 1:30 (spec 3.8, section 6: the early caps end at 1:29.8, the next is 1:32)
OBELISK_BY = 60         # the obelisk's opening: the first minute (R-992)
CIRCLE_R = 250          # a seed at a circle: within this of the outer "Vine seed" label (the seeds at a circle lie 30 to 185 from it)
SEED_RETYPE = 60        # a new type for a seed put down where it last lay (pregame)
OBELISK_R = 400         # at the obelisk (as jobs.py and moments.py read the other flag stand)
SPAWN_R = 300           # a flag object at a flag spawn
FIREBALL = 1318         # "Fireball obelisk"


def _d(p, q): return math.dist(p, q)


def _labels(M, kind):
    return [tuple(x["pts"][0]) for x in (M.hall.labels or []) if x.get("type") == kind and x.get("pts")]


def _u(M, t): return min(max(int(t), 0), M.T)


def _alive_at(M, a, t):
    u = _u(M, t)
    return M.AL[a][u] and M.P[a][u] is not None


def _killer(M, a, t):
    """The enemy player who dealt most of the damage in the death record of player a at about second t, by role, else None."""
    for x in M.m.o.get("deaths") or []:
        if x.get("who") == a and abs(x["t"] / 10 - t) <= 3:
            dmg = {}
            for h in x.get("from") or []:
                if h.get("a") is not None and M.m.team(h["a"]) not in (None, M.m.team(a)): dmg[h["a"]] = dmg.get(h["a"], 0) + (h.get("dmg") or 0)
            if dmg:
                k = max(dmg, key=dmg.get)
                return f"{M.m.tag[M.m.team(k)]} {M.m.roles.get(k, k)}"
    return None


def _died(M, a, t0, t1):
    return next((td for td in M.st.death_times.get(a, ()) if t0 <= td <= t1), None)


def _with(M, a, tm, t):
    u = _u(M, t)
    p = M.P[a][u]
    return sorted(M.m.roles[b] for b in M.st.players[tm] if b != a and p and M.AL[b][u] and M.P[b][u] and _d(M.P[b][u], p) < common.CAST_R)


# ---- Druid's Isle: the vine seed, and the vine read from crossings (job E2; his word, 18 Dec: "Can't we see this from the data of when people are
# able to cross the vine bridge?")
# The vine's own ground, measured by job V on 159 Druid's Isle games since 6 September (N/r12-vine.md): the 100-unit cells (x // 100, y // 100) on the
# line from a circle to its far end that players stand on after that circle's cap (in 3 or more games) and that nobody stands on at the 180 circles
# with no seed object, nor at a capped circle before its cap less 3 s. Nobody walks circle to far end without the vine in under 54 s (the long way).
VINES = {(-2597, 1378): {"end": (-2500, 2850), "cells": {(-27, 17), (-27, 18), (-27, 25), (-27, 26), (-27, 27), (-26, 18), (-26, 25), (-26, 26), (-25, 28)}},
         (2409, -1664): {"end": (2450, -2850), "cells": {(22, -30), (23, -28), (23, -21), (24, -28), (24, -21), (24, -20)}}}
VINE_AT = 300           # a hall's circle label within this of the circle the cells were measured at, else the run stops (R-460)
CROSS_R = 250           # at the circle or at the vine's far end
CROSS_S = 8             # a crossing: circle to far end (or back) within this many seconds (the vine is walked in 2 to 8 s; the long way takes 54 s or more)
VINE_LAG = 3            # the vine up at or after a seed's circle record less this (positions once a second; job V's reading)
TAKE_R = 350            # a carrier takes up a seed where it lay: within this of its last record (job E's `went`: CIRCLE_R + 100)


def _vine(M, c, tm):
    """One base's vine: when it is first up (the first second a living player stands on its ground, or a crossing's start if earlier), and every
    crossing (second, team, player, direction: "in" circle to far end, into the base it belongs to; "out" the other way)."""
    k = min(VINES, key=lambda q: _d(q, c))
    if _d(k, c) > VINE_AT: raise RuntimeError(f"errands: a vine circle label at {c} lies {round(_d(k, c))} from the vine's measured circle (R-460)")
    end, cells = VINES[k]["end"], VINES[k]["cells"]
    on, cross = None, []
    last_u = min(int(M.over), M.T)
    for t2 in M.st.teams:
        for a in M.st.players[t2]:
            lc = le = None
            for u in range(0, last_u + 1):
                p = M.P[a][u]
                if not (M.AL[a][u] and p): lc = le = None; continue
                if (int(round(p[0])) // 100, int(round(p[1])) // 100) in cells and (on is None or u < on[0]): on = (u, a)
                atc, ate = _d(p, k) < CROSS_R, _d(p, end) < CROSS_R
                if ate and lc is not None and u - lc <= CROSS_S: cross.append((lc, u, a, "in")); lc = None
                if atc and le is not None and u - le <= CROSS_S: cross.append((le, u, a, "out")); le = None
                if atc: lc = u
                if ate: le = u
    cross.sort()
    up = on
    how = "stood on its ground" if on else None
    if cross and (up is None or cross[0][0] < up[0]): up, how = (cross[0][0], cross[0][2]), "a crossing"
    nm = lambda a: f"{M.m.tag[M.m.team(a)]} {M.m.roles.get(a, a)}"
    return {"circle_of": M.m.tag[tm], "up": up[0] if up else None, "first": nm(up[1]) if up else None, "how": how,
            "crossings": [{"t": s, "to": v, "team": M.m.tag[M.m.team(a)], "who": M.m.roles.get(a, a), "dir": d} for s, v, a, d in cross]}


def vine_seed(M):
    objs = sorted(M.m.extras().flag_objects)
    seeds_at = _labels(M, "Vine seed")
    if len(seeds_at) != 4: raise RuntimeError(f"errands: Druid's Isle has {len(seeds_at)} 'Vine seed' labels, not 4 (R-460)")
    sp = {tm: M.spawn.get(tm) for tm in M.st.teams}
    if any(v is None for v in sp.values()): raise RuntimeError("errands: a team has no flag spawn (R-460)")
    # the two outer labels are the circles, the two inner the seeds' places: a circle is nearer the stand
    seeds_at.sort(key=lambda q: _d(q, M.hall.stand))
    circles, homes = seeds_at[:2], seeds_at[2:]
    near_tm = lambda q: min(M.st.teams, key=lambda tm: _d(q, sp[tm]))
    circle_of = {near_tm(c): c for c in circles}
    if len(circle_of) != 2: raise RuntimeError("errands: both vine circles lie nearer one team's spawn (R-460)")
    import collections
    many = collections.Counter(round(o[0], 1) for o in objs if o[0] > 0)
    cleared = min((t for t, n in many.items() if n >= 4), default=None)              # the hall cleared: four or more objects listed in one instant (Fun v Free 5:42.8, the Lord down at 5:43)
    objs = [o for o in objs if o[0] < M.over and (cleared is None or o[0] < cleared - 0.05)]
    first = min(o[0] for o in objs) if objs else None
    spots = [q for q in sp.values()] + [M.hall.stand]
    at_spot = lambda q: any(_d(q, s) < SPAWN_R for s in spots)
    # the opening's seeds: the first object listed at each seed's place in the pregame (job E2: NwAy v RV lists its seed 1.3 s after the flags)
    opening = []
    for h in homes:
        o = next((o for o in objs if o[0] < 0 and not at_spot(o[3]) and _d(o[3], h) <= 800 and min(homes, key=lambda q: _d(q, o[3])) == h), None)
        if o is not None: opening.append(o)
    opening.sort()
    early = {o[2] for o in objs if o[0] <= first + 1} | {o[2] for o in opening} if objs else set()
    def flag_there(o):
        """A flag put down or taken up where this object lies, within 2 s (positions exist from the gates on)."""
        if o[0] < 0: return False
        for t, typ, a in M.flag_ev:
            if abs(t - o[0]) <= 2:
                q = M.P[a][_u(M, t)]
                if q and _d(q, o[3]) < SPAWN_R: return True
        # ... or put down by a flag carrier: the player gvg.report infers took it up, else the living players by it, carrying the flag that second
        # (no seed carry is in the flag timeline, spec 3.8 section 2, so a carrier of the flag is not carrying a seed)
        u = _u(M, o[0])
        inf = [c["inferred_carrier_agent"] for c in M.m.o.get("objectives", {}).get("carrier_inferences") or [] if c.get("object_type_id") == o[2] and abs(c["t"] / 10 - o[0]) <= 1.5 and c.get("inferred_carrier_agent") is not None]
        by = inf or [b for tm in M.st.teams for b in M.st.players[tm] if M.P[b][u] and _d(M.P[b][u], o[3]) < SPAWN_R]
        return any(M.carrying(b, u) or M.carrying(b, max(u - 1, 0)) for b in by)
    at = lambda q: next((tm for tm, c in circle_of.items() if _d(q, c) < CIRCLE_R), None)
    vines = {tm: _vine(M, c, tm) for tm, c in circle_of.items()}

    def carrier(types, tc, qc, within=3):
        inf = [c for c in M.m.o.get("objectives", {}).get("carrier_inferences") or [] if c.get("object_type_id") in types and abs(c["t"] / 10 - tc) <= within]
        a = inf[0]["inferred_carrier_agent"] if inf else None
        if a is not None: return a, "gvg.report's carrier inference"
        cand = sorted((_d(M.P[b][_u(M, tc)], qc), b) for tm in M.st.teams for b in M.st.players[tm] if _alive_at(M, b, tc))      # the nearest living player to where it lay
        if cand and cand[0][0] < OBELISK_R: return cand[0][1], "nearest player"
        return None, None

    def cap(s, i, how_vine=None, a=None, how_by=None):
        """Seed s capped at its chain record i (on a circle)."""
        e, chain, home = s["e"], s["chain"], s["home"]
        tc, qc = chain[i]
        ctm = at(qc)
        if a is None: a, how_by = carrier(s["types"], tc, qc)
        tm = M.m.team(a) if a is not None else None
        tprev, prev = chain[i - 1] if i > 0 else (-1, home)
        went = None                                                            # his last second where the seed lay before it moved (None: he had it before the gates)
        if a is not None and prev is not None:
            went = next((u for u in range(_u(M, tc), max(int(tprev), 0) - 1, -1) if M.P[a][u] and _d(M.P[a][u], prev) < CIRCLE_R + 100), None)
        e.update({"team": M.m.tag[tm] if tm else None, "tm": tm, "who": ([M.m.roles[a]] + _with(M, a, tm, tc)) if a is not None else [], "went": went,
                  "done": True, "at": round(tc, 1), "by": M.m.roles[a] if a is not None else None, "by_read": how_by, "stopped": None,
                  "opening": tc <= SEED_BY, "circle_tm": ctm, "read_by": how_vine or "the seed's records"})
        e.pop("why_no_carrier", None)
        if a is None: e["why_no_carrier"] = "no carrier inference of the seed's types within 3 s and no living player within 400"

    seeds = []
    for o0 in opening:
        home = min(homes, key=lambda q: _d(q, o0[3]))
        owner = near_tm(home)
        types, chain, dead = {o0[2]}, [(o0[0], o0[3])], set()
        for o in objs:
            if o[0] <= o0[0]: continue
            if o[0] >= 0 and (at_spot(o[3]) or (o[2] in types and flag_there(o))):
                dead.add(o[2]); continue                                            # the game gives the seed's type to a flag: it is the seed's no longer
            if o[2] in types and o[2] not in dead: chain.append((o[0], o[3])); continue
            if (o[2] not in types and o[2] not in dead and o[2] not in early and _d(o[3], chain[-1][1]) < SEED_RETYPE
                    and not flag_there(o)):
                types.add(o[2]); chain.append((o[0], o[3]))
        s = {"e": {"errand": "vine seed", "whose_tm": owner}, "chain": chain, "types": types, "home": home, "owner": owner}
        last_circle = max((i for i, (t, q) in enumerate(chain) if at(q) is not None and t >= 0), default=None)
        if last_circle is not None and last_circle == len(chain) - 1: cap(s, last_circle)
        else: s["e"].update({"done": False, "circle_tm": None, "tm": None})
        s["last_circle"] = last_circle
        seeds.append(s)
    capped_at = lambda tm: next((s for s in seeds if s["e"]["done"] and s["e"]["circle_tm"] == tm), None)
    at_circle = lambda tm, t0, t1: [o for o in objs if 0 <= o[0] and t0 < o[0] <= t1 and _d(o[3], circle_of[tm]) < CIRCLE_R]
    # a seed at a circle and "seen again" (job E): capped if its vine is up afterwards, with no other object at the circle in between; "not told" if
    # its vine is never up. Its later records are something else given its type (the type is the observer's slot, reused for flags and seeds).
    for s in seeds:
        e = s["e"]
        if e["done"] or s["last_circle"] is None: continue
        tc, qc = s["chain"][s["last_circle"]]
        ctm, v = at(qc), vines[at(qc)]
        if v["up"] is None:
            e.update({"done": None, "not_told": {"t": round(tc, 1), "circle_tm": ctm, "why": "at a circle, then listed elsewhere; nobody on its vine after: cap or drop not told"}})
        elif v["up"] >= tc - VINE_LAG and capped_at(ctm) is None and not [o for o in at_circle(ctm, tc + 0.05, v["up"] + VINE_LAG) if o[2] not in s["types"]]:
            s["e"]["type_later"] = [[round(t, 1), q[0], q[1]] for t, q in s["chain"][s["last_circle"] + 1:]]      # the slot's later records: not this seed
            s["chain"] = s["chain"][:s["last_circle"] + 1]
            cap(s, s["last_circle"], "the vine up after its circle record")
    # a vine up with no seed capped at its circle: the last object at the circle before the vine is up is the cap (whatever its type was before:
    # the type seen at a flag spawn is the same slot, not the same object); whose seed, by where its carrier took it up. No object: the run stops.
    extra = []
    for tm, v in vines.items():
        if v["up"] is None or capped_at(tm) is not None: continue
        cand = [o for o in at_circle(tm, -0.05, v["up"] + VINE_LAG)]
        if not cand: raise RuntimeError(f"errands: {M.m.tag[tm]}'s vine is up at {v['up']} ({v['first']}, {v['how']}) and no object lay at its circle before (R-460)")
        o = cand[-1]
        a, how_by = carrier({o[2]}, o[0], o[3], within=1.5)
        best = None
        if a is not None:
            for s in seeds:
                if s["e"]["done"]: continue
                tl, ql = max(((t, q) for t, q in s["chain"] if t < o[0]), default=(None, None))
                if tl is None: continue
                u = next((u for u in range(_u(M, o[0]), max(int(tl), 0) - 1, -1) if M.P[a][u] and _d(M.P[a][u], ql) < TAKE_R), None)
                if u is not None and (best is None or u > best[0]): best = (u, s)
        if best is not None:
            s = best[1]
            later = [[round(t, 1), q[0], q[1]] for t, q in s["chain"] if t > o[0]]
            if later: s["e"]["type_later"] = later                             # its slot's records after the cap: something else given the type
            s["chain"] = [x for x in s["chain"] if x[0] < o[0]] + [(o[0], o[3])]
            s["types"] = s["types"] | {o[2]}
            s["e"].pop("not_told", None)
            cap(s, len(s["chain"]) - 1, "the vine up, the seed taken up where it lay by its carrier", a, how_by)
        else:
            s = {"e": {"errand": "vine seed", "whose_tm": None}, "chain": [(o[0], o[3])], "types": {o[2]}, "home": None, "owner": None, "last_circle": 0}
            cap(s, 0, "the vine up, the object at its circle", a, how_by)
            s["e"]["whose_read"] = "not settled: no seed's place its carrier stood at" if a is not None else "not settled: no carrier"
            seeds.append(s); extra.append(s)
    held = {(round(t, 1), round(q[0]), round(q[1])) for s2 in seeds for t, q in s2["chain"]}
    for tm, v in vines.items():
        s = capped_at(tm)
        v["cap"] = s["e"]["at"] if s else None
        v["not_told"] = [{"t": round(o[0], 1), "by": (lambda a: f"{M.m.tag[M.m.team(a)]} {M.m.roles.get(a, a)}" if a is not None else None)(carrier({o[2]}, o[0], o[3], 1.5)[0])}
                         for o in at_circle(tm, -0.05, M.over) if s is None and v["up"] is None and (round(o[0], 1), round(o[3][0]), round(o[3][1])) not in held]
    out = []
    for s in seeds:
        e, chain, home = s["e"], s["chain"], s["home"]
        e["chain"] = [[round(t, 1), q[0], q[1], ("circle of " + M.m.tag[at(q)]) if at(q) else "seed's place" if home is not None and _d(q, home) < CIRCLE_R + 200 else "ground"] for t, q in chain]
        if e["done"] is False:
            moved = [x for x in chain[1:] if x[0] >= 0 and _d(x[1], home) >= CIRCLE_R + 200]
            e.update({"team": None, "who": [], "went": None, "at": None, "by": None, "opening": False,
                      "stopped": ({"t": round(moved[-1][0], 1), "how": "put down off a circle" if s["last_circle"] is None else "put down by a circle and taken up again", "by": None} if moved else None)})
        elif e["done"] is None:
            e.update({"team": None, "who": [], "went": None, "at": None, "by": None, "opening": False, "stopped": None})
        out.append(e)
    seen = {}
    for e in out:
        if e["done"]:
            if e["circle_tm"] in seen: raise RuntimeError(f"errands: {M.m.tag[e['circle_tm']]}'s vine circle read as capped twice, {seen[e['circle_tm']]} and {e['at']} (R-460, R-930)")
            seen[e["circle_tm"]] = e["at"]
    rows = []
    for e in out:
        owner, tm = e.pop("whose_tm"), e.pop("tm", None)
        ctm = e.pop("circle_tm", None)
        e["seed_of"] = M.m.tag[owner] if owner is not None else None
        if e["done"]:
            e["whose"] = ("own" if tm == owner else "theirs") if owner is not None else None
            e["circle"] = "own" if ctm == tm else "theirs"
            e["answer"] = ("own circle" if e["circle"] == "own" else "their circle") if e["opening"] else "capped later"
            e["vine_up"] = vines[ctm]["up"] if vines[ctm]["up"] is not None and vines[ctm]["up"] >= e["at"] - VINE_LAG else None
        elif e["done"] is None:
            e["team"], e["whose"], e["circle"], e["answer"], e["vine_up"] = None, None, None, "not told", None
        else:
            e["team"], e["whose"], e["circle"], e["answer"], e["vine_up"] = M.m.tag[owner], "own", None, "kept home", None
        rows.append(e)
    return {"errands": rows, "vines": [vines[tm] for tm in M.st.teams]}


# ---- Isle of Meditation: the top obelisk
def obelisk(M):
    others = [q for q in _labels(M, "Flag stand") if _d(q, M.hall.stand) > 500]
    if len(others) != 1: raise RuntimeError(f"errands: Isle of Meditation has {len(others)} second flag stands, not 1 (R-460)")
    ob = others[0]
    end = min(M.over, M.T)
    at_ob = lambda a, u: M.AL[a][u] and M.P[a][u] and _d(M.P[a][u], ob) < OBELISK_R
    lives = M.flag_lives()
    out, capped_lives = [], set()
    # a cap (spec 3.8, section 4; R-931): the team's flag back at its spawn with no capture of the stand (`flag_backs` "returned") while a living
    # player of that team stands at the obelisk; the capper is the life's last carrier if he stood there, else that team's player nearest it
    for tm in M.st.teams:
        for tb, how in M.flag_backs()[tm]:
            if how != "returned" or tb > end: continue
            u = _u(M, tb)
            mine = [a for a in M.st.players[tm] if at_ob(a, u) or at_ob(a, max(u - 1, 0))]
            if not mine: continue
            L = next((L for i, L in enumerate(lives) if L["team"] == tm and L["how"] == "returned" and L["end"] is not None and abs(L["end"] - tb) < 0.05), None)
            c = L["carries"][-1] if L is not None else None
            a = c[0] if c is not None and c[0] in mine else min(mine, key=lambda b: _d(M.P[b][u] or M.P[b][max(u - 1, 0)], ob))
            if L is not None: capped_lives.add(id(L))
            t0 = next((x[1] for x in (L["carries"] if L else []) if x[0] == a), None)
            pd = c[2] if c is not None and c[0] == a and c[2] is not None and tb - 3 <= c[2] <= tb + 0.05 else None
            if pd is None: pd = next((v for v in range(u, max(u - 30, 0) - 1, -1) if not at_ob(a, v)), u - 1) + 1      # his first second at the obelisk, walked back
            reach = next((v for v in range(_u(M, t0 if t0 is not None else pd), u + 1) if at_ob(a, v)), u)
            out.append({"errand": "top obelisk", "team": M.m.tag[tm], "who": [M.m.roles[a]] + _with(M, a, tm, tb), "went": round(max(t0, 0), 1) if t0 is not None else None,
                        "reached": reach, "opening": tb <= OBELISK_BY, "done": True, "at": round(tb, 1), "told": int(tb + 0.5), "by": M.m.roles[a],
                        "put_down": round(pd, 1), "put_down_read": "the timeline's drop" if c is not None and c[0] == a and c[2] == pd else "his first second at the obelisk",
                        "lag": round(tb - pd, 1), "with": _with(M, a, tm, tb), "stopped": None, "tm": tm,
                        "capper_from_life": c is not None and c[0] == a, "both_teams_there": any(at_ob(b, u) for b in M.st.players[3 - tm])})
    # every other carry that came to the obelisk: stopped, and how (R-931: a flag only put down there is no cap)
    for L in lives:
        if id(L) in capped_lives: continue
        tm = L["team"]
        for i, c in enumerate(L["carries"]):
            a, t0 = c[0], c[1]
            t1 = c[2] if c[2] is not None else (L["end"] if L["end"] is not None else end)
            if t1 < 0 or t0 > end: continue
            reach = next((u for u in range(_u(M, max(t0, 0)), _u(M, t1) + 1) if at_ob(a, u)), None)
            if reach is None: continue
            last = i == len(L["carries"]) - 1
            td = _died(M, a, reach, t1 + 2)
            if td is not None: st = {"t": round(td, 1), "how": "carrier died", "by": _killer(M, a, td)}
            elif last and L["how"] == "returned": st = {"t": round(L["end"], 1), "how": "returned", "by": (f"{M.m.tag[3 - tm]} {M.m.roles[L['returned'][1]]}" if L.get("returned") else None)}
            elif c[2] is not None and at_ob(a, _u(M, c[2])): st = {"t": round(c[2], 1), "how": "put down, not capped", "by": None}
            elif last and L["how"] == "captured": st = {"t": round(L["end"], 1), "how": "taken on to the stand", "by": None}
            else: st = {"t": round(t1, 1), "how": "carried away", "by": None}
            out.append({"errand": "top obelisk", "team": M.m.tag[tm], "who": [M.m.roles[a]] + _with(M, a, tm, reach), "went": round(max(t0, 0), 1), "reached": reach,
                        "opening": reach <= OBELISK_BY, "done": False, "at": None, "by": None, "stopped": st, "tm": tm})
    out.sort(key=lambda e: (e["at"] if e["done"] else e["reached"]))
    # who holds it from each cap to the next cap by the other team, and the Fireballs while held
    caps = [e for e in out if e["done"]]
    hits = [(x[0] / 10, x[3]) for x in M.m.o.get("ev") or [] if x[1] == "dh" and x[4] == FIREBALL and x[3] is not None]
    for k, e in enumerate(caps):
        nxt = next((f for f in caps[k + 1:] if f["tm"] != e["tm"]), None)
        e["held_to"] = round(nxt["at"], 1) if nxt else round(end, 1)
        fb = {}
        for t, a in hits:
            if e["at"] <= t < e["held_to"] and t <= end:
                if M.m.team(a) == e["tm"]: raise RuntimeError(f"errands: a Fireball at {t:.1f} hit {M.m.tag[e['tm']]}'s {M.m.roles.get(a, a)}, the team holding the obelisk (R-460)")
                r = M.m.roles.get(a, str(a)); fb[r] = fb.get(r, 0) + 1
        e["fireballs"] = {M.m.tag[3 - e["tm"]]: fb}
        if k and caps[k - 1]["tm"] == e["tm"]: e["again"] = True                 # capped again by the team that holds it
    for e in out: e.pop("tm")
    return out


ERRANDS = {"Druid's Isle": [vine_seed], "Isle of Meditation": [obelisk]}      # Warrior's Isle and Burning Isle join here (R-879, R-1143)


def record(M):
    """What goes on the match's record: {"note", "hall", "errands"} (an empty list on a hall with no errand read)."""
    name = M.hall.name if M.hall is not None else None
    out = {"note": NOTE, "hall": name, "errands": []}
    for f in ERRANDS.get(name, ()):
        r = f(M)
        if isinstance(r, dict):                                                 # a reader with facts of the hall beside its entries (the vines)
            out["errands"] += r.pop("errands"); out.update(r)
        else: out["errands"] += r
    return out
