"""The opening's errands as one record (round 12's added list, PLAN 8; R-878, R-924, R-928 to R-931, R-937, R-970, R-971, R-992). Stored on the match
(`facts3.add`, key "errands"), read by no play (R-496) and by no input of the win model (R-971: the seed is stored so that the fit can try it).

One record a match: {"note", "hall", "errands": [entry, ...]}. Each hall with an errand has its readers in ERRANDS; a hall that gets one later (Warrior's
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
  "capped later" (after 1:30), "kept home" (never at a circle); chain, every record of the seed [second, x, y, at] in order.
  A seed is a flag object of its opening type, or of a type first seen within SEED_RETYPE of where it last lay with no flag event within 2 s (the
  pregame lists a seed put down where it last lay under a new type: Team v Apes, -0:25); a type stops being the seed's when an object of it lies at a flag
  spawn or the stand (the game gives the seed types to new flags). The cap is its last record at a circle (within CIRCLE_R of the outer "Vine seed"
  label); a seed seen again after that was put down by the circle and taken up, not capped. A circle capped twice stops the run (R-460).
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
        "records) and Isle of Meditation's top obelisk (each carry to it, capped or not; the cap's second kept to the tenth, R-970). Warrior's Isle and "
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


# ---- Druid's Isle: the vine seed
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
    opening = [o for o in objs if o[0] <= first + 1]
    spots = [q for q in sp.values()] + [M.hall.stand]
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
    out = []
    for o0 in opening:
        if _d(o0[3], M.hall.stand) < SPAWN_R or any(_d(o0[3], q) < SPAWN_R for q in sp.values()): continue      # the flags at their spawns
        home = min(homes, key=lambda q: _d(q, o0[3]))
        if _d(home, o0[3]) > 800: continue
        owner = near_tm(home)
        types, chain, dead = {o0[2]}, [(o0[0], o0[3])], set()
        for o in objs:
            if o[0] <= o0[0]: continue
            if o[0] >= 0 and (any(_d(o[3], q) < SPAWN_R for q in spots) or (o[2] in types and flag_there(o))):
                dead.add(o[2]); continue                                            # the game gives the seed's type to a flag: it is the seed's no longer
            if o[2] in types and o[2] not in dead: chain.append((o[0], o[3])); continue
            if (o[2] not in types and o[2] not in dead and not any(x[2] == o[2] for x in opening) and _d(o[3], chain[-1][1]) < SEED_RETYPE
                    and not flag_there(o)):
                types.add(o[2]); chain.append((o[0], o[3]))
        at = lambda q: next((tm for tm, c in circle_of.items() if _d(q, c) < CIRCLE_R), None)
        recs = [[round(t, 1), q[0], q[1], ("circle of " + M.m.tag[at(q)]) if at(q) else "seed's place" if _d(q, home) < CIRCLE_R + 200 else "ground"] for t, q in chain]
        last_circle = max((i for i, (t, q) in enumerate(chain) if at(q) is not None and t >= 0), default=None)
        capped = last_circle is not None and last_circle == len(chain) - 1
        e = {"errand": "vine seed", "whose_tm": owner, "chain": recs}
        if capped:
            tc, qc = chain[last_circle]
            ctm = at(qc)
            inf = [c for c in M.m.o.get("objectives", {}).get("carrier_inferences") or [] if c.get("object_type_id") in types and abs(c["t"] / 10 - tc) <= 3]
            a = inf[0]["inferred_carrier_agent"] if inf else None
            how_by = "gvg.report's carrier inference" if a is not None else None
            if a is None:                                                          # the nearest living player to where it lay
                cand = sorted((_d(M.P[b][_u(M, tc)], qc), b) for tm in M.st.teams for b in M.st.players[tm] if _alive_at(M, b, tc))
                if cand and cand[0][0] < OBELISK_R: a, how_by = cand[0][1], "nearest player"
            tm = M.m.team(a) if a is not None else None
            tprev, prev = chain[last_circle - 1] if last_circle > 0 else (-1, home)
            went = None                                                            # his last second where the seed lay before it moved (None: he had it before the gates)
            if a is not None:
                went = next((u for u in range(_u(M, tc), max(int(tprev), 0) - 1, -1) if M.P[a][u] and _d(M.P[a][u], prev) < CIRCLE_R + 100), None)
            e.update({"team": M.m.tag[tm] if tm else None, "tm": tm, "who": ([M.m.roles[a]] + _with(M, a, tm, tc)) if a is not None else [], "went": went,
                      "done": True, "at": round(tc, 1), "by": M.m.roles[a] if a is not None else None, "by_read": how_by, "stopped": None,
                      "opening": tc <= SEED_BY, "circle_tm": ctm})
            if a is None: e["why_no_carrier"] = "no carrier inference of the seed's types within 3 s and no living player within 400"
        else:
            moved = [x for x in chain[1:] if x[0] >= 0 and _d(x[1], home) >= CIRCLE_R + 200]
            e.update({"team": None, "tm": None, "who": [], "went": None, "done": False, "at": None, "by": None, "opening": False, "circle_tm": None,
                      "stopped": ({"t": round(moved[-1][0], 1), "how": "put down off a circle" if last_circle is None else "put down by a circle and taken up again", "by": None} if moved else None)})
        out.append(e)
    seen = {}
    for e in out:
        if e["done"]:
            if e["circle_tm"] in seen: raise RuntimeError(f"errands: {M.m.tag[e['circle_tm']]}'s vine circle read as capped twice, {seen[e['circle_tm']]} and {e['at']} (R-460, R-930)")
            seen[e["circle_tm"]] = e["at"]
    rows = []
    for e in out:
        owner, tm = e.pop("whose_tm"), e.pop("tm")
        ctm = e.pop("circle_tm")
        e["seed_of"] = M.m.tag[owner]
        if e["done"]:
            e["whose"] = "own" if tm == owner else "theirs"
            e["circle"] = "own" if ctm == tm else "theirs"
            e["answer"] = ("own circle" if e["circle"] == "own" else "their circle") if e["opening"] else "capped later"
        else:
            e["team"], e["whose"], e["circle"], e["answer"] = M.m.tag[owner], "own", None, "kept home"
        rows.append(e)
    return rows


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
    rows = [e for f in ERRANDS.get(name, ()) for e in f(M)]
    return {"note": NOTE, "hall": name, "errands": rows}
