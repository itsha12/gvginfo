"""Which way a player went between the middle and a base, and a split's way in and back (round 11, item 3, build 2). A stored record only: no play reads
it (R-496). It identifies ways; whether one way is better than another is round 14's (PLAN 8 item 13).

    split_ways(M, x) -> the `ways` field of a "split" decision (`decisions.record`), x a split record of `Moments.attempts` (or of a split told from the
                             two-groups record, `addedsplits.record`, with the team's other splits given in `others`)
    walk(M, a, t0, t1) -> what one player's walk between two seconds went by: used for both directions and testable on any walk
    run_ways(M, tm, legs, taken_by, taken_at, capper, end, back_at) -> the `ways` field of a "flag run" decision (item 3, build 1): the door out and back, and the
                             way on the three halls with a choice
    collapse_way(M, b, at, t0, t9, on, mates) -> one collapser's way from his turn to the split (item 3, build 3), kept in `jobs.split_defenders`

His rulings:
  R-1195, R-385, R-388  a collapse route is a way between the middle and a base; "through mid" is along it where one is drawn ("over the bridge" on
                        Imperial Isle), elsewhere the flag stand and the greater stand area. Nothing is drawn on Corrupted, Druid's, the Dead and Jade
  R-1196                eight halls have one, both ways ("split can return to mainteam through mid"); the front door against the back door matters on
                        thirteen, not on Isle of the Dead (R-1198: stored there, marked as not mattering)
  R-877, R-309, R-312   a teleporter is a route choice (Isle of Solitude's are one way; Isle of Jade's portal is its coral way, R-1198)
  R-315, R-312          Isle of Weeping Stone's gate: every collapse route drawn there runs through it, so a walk along one is a walk through the gate. The
                        gate stands beside the flag stand: standing near it is not going through it
  R-1196, R-1198        three halls have a choice of way for the flag: Druid's (the vine or the front door way), Jade (portal, his "coral" of R-312, or
                        bridge), Imperial (short or long). On Imperial no door is told, the flag spawns outside the base. Isle of the Dead's two runs are
                        no choice (R-313)
  R-438, R-456          Shadow of Haste took carriers from their base to the stand in one step until 22 October 2026: such a run went by no door and no way

How a walk is read (Claude, batch read 18 section 8; no cut is set, R-465):
  the collapse route    passed when the player comes by one end of it and leaves by the other in one unbroken walk along it (DOOR_R, the engine's "at a
                        door" distance, is "along it"). Not the length walked: a player pacing between his front door and the stand walks most of a
                        route's length and goes nowhere by it. One who turns round on it has not passed it (Men v hold 6:11, the Dervish: on the route to
                        0.6 of it, back, and in by the front door; 5:18, the Hammer: end to end). The share of the route he came along is stored for every walk
  a teleporter          one second's step of more than GROUND_JUMP that lands at a drawn teleporter's way out (HOP_END), from nearer its way in than its way
                        out (`_hop`): a player who lands at a way out by a jump no walk could make has used it, wherever the reading before put him (batch
                        read 23 s5; 옷옷옷옷 v RACK 8:15, read 1,395 short of it). A track catching up on a player walking to the way out comes from its own side;
                        a step the other way through a one-way one is not a teleporter, and stays in `jumps_not_read`. On Isle of Solitude it only takes a player
                        out of a base (R-309): his own as he splits, or theirs as he goes back
  the stand areas       he stood at the flag stand or in the greater stand area on the walk

Each player's way is his own, never what most of them did; the split has one way only where the players who set out on it agree.
The replay holds no event for a gate or a teleporter: what is read is where a player walked. A locked gate nobody walks through is not read."""
import math
from common import DOOR_R, FIGHT_CLOSE, GROUND_JUMP, JOIN_S, ROUTE_ENDS, SPAWN_R, SPLIT_STEP
from hallmap import HOP_END, _seg_dist, in_poly, mid

d = math.dist
ROUTE_HALLS = {"358", "542", "533", "355", "174", "357", "534", "170"}      # R-1196: Meditation, Solitude, Uncharted, Weeping Stone, Nomad's, Imperial, Wurms, Frozen
MID_WORD = {"357": "over the bridge"}                                          # R-388
GATE_HALLS = {"355"}                                                           # R-315; Meditation's drawn gates lie on none of its routes or doors, and no ruling names a way through them
OUT_ONLY = {"542"}                                                              # R-309: Solitude's teleporters go one way, from beside a Guild Lord out to the field, never into a base
DOORS_DO_NOT_MATTER = {"175"}                                                  # R-1198
DOOR_OF = {"front door": "front door", "front footies": "front door", "back door": "back door", "back footies": "back door"}      # as `Moments.attempts` reads a split's door
INSIDE = ("pit", "base")
CHOICE = {"168": ("over the vine", "front door way"), "356": ("portal", "bridge"), "357": ("short way", "long way")}      # R-1196: Druid's, Jade, Imperial
NO_DOOR = {"357": "not told: on Imperial Isle the flag spawns outside the base (R-1196)"}
HASTE = "Shadow of Haste took him back to where he had cast it (R-456)"
SHADOW_OF_HASTE = 929                                                          # its end shadow steps the player to where he cast it


def collapse_routes(H):
    """The hall's drawn collapse routes. A hall R-1196 names with none drawn stops the run (R-460): its ways would read as the stand areas."""
    R = [r for r in H.routes if r["type"] == "Collapse route"]
    if not R and str(H.id) in ROUTE_HALLS:
        raise ValueError(f"ways: {H.name} has a collapse route by R-1196 and none is drawn in data/maps/labels/{H.id}.json (R-460)")
    if str(H.id) in GATE_HALLS:
        G = [tuple(l["pts"][0]) for l in H.labels if l["kind"] == "point" and l["type"] == "Gate"]
        for r in R:
            if not any(_seg_dist(g, u, v) <= DOOR_R for g in G for u, v in zip(r["pts"], r["pts"][1:])):
                raise ValueError(f"ways: {H.name}'s collapse route {r['id']} does not run through its gate: a walk along it no longer says the gate (R-460)")
    return R


def _line(r):
    return [tuple(q) for q in r["pts"]]


def _opposite(g, h):
    """Does teleporter h take a player back where g took him from: its way out nearer g's way in than its own way in is, and its way in nearer g's way out.
    Imperial Isle's two one-way teleporters do this, though their ends stand 1,300 apart."""
    (gi, go), (hi, ho) = [tuple(mid(c) for c in x) for x in (g, h)]
    return d(gi, ho) < d(gi, hi) and d(go, hi) < d(go, ho)


def _hop(M, a, v, p, q):
    """The drawn teleporter that took player a from p to q in the second before v, or None: he lands at its way out, and was nearer its way in than its way out.
    One read farther from its way in than a second's reach went by Shadow of Haste where that took him there (R-456; Men's Monk 4, 옷옷옷옷 v Men 5:03)."""
    if d(p, q) <= GROUND_JUMP: return None
    L = [h for h in M.hall.hops if d(q, mid(h[1])) <= HOP_END and (d(p, mid(h[0])) <= GROUND_JUMP or d(p, mid(h[0])) < d(p, mid(h[1])) and _step(M, a, v) != HASTE)]
    return min(L, key=lambda h: d(p, mid(h[0])), default=None)


def walk(M, a, t0, t1):
    """Player a's walk from second t0 to t1: {"routes": each collapse route he came along at all, its share covered and whether he passed it, with the
    seconds at its two ends each time; "teleporters": each hop, `way` False where he came straight back; "stand_areas": the first second there, else None; "jumps_not_read": steps over GROUND_JUMP at no teleporter}."""
    H, T = M.hall, M.T
    t0, t1 = max(int(t0), 0), min(int(t1), T)
    S = [(u, M.P[a][u]) for u in range(t0, t1 + 1) if M.AL[a][u] and M.P[a][u]]
    side = M.st.side.get(M.m.team(a))
    whose = lambda s: "own" if s == side else "enemy"
    routes = []
    for r in collapse_routes(H):
        L, Q = _line(r), H._samples(r["pts"])
        ends = (Q[0], Q[-1])
        cover = sum(1 for q in Q if any(d(q, p) <= DOOR_R for _, p in S)) / len(Q) if S else 0.0
        if not cover: continue
        passes, last, prev = [], None, None                   # last: (end, second) he was last at in this unbroken walk along it
        for u, p in S:
            on = min(_seg_dist(p, v, w) for v, w in zip(L, L[1:])) <= DOOR_R
            if not on or (prev is not None and u - prev > 1): last = None
            prev = u
            if not on: continue
            for i in (0, 1):
                if d(p, ends[i]) <= DOOR_R:
                    if last is not None and last[0] != i: passes.append([last[1], u])
                    last = (i, u)
        routes.append({"route": r["id"], "whose": whose(r["side"]), "share": round(cover, 2), "passed": len(passes) % 2 == 1, "passes": passes})      # along it and back again is not his way
    tele, lost = [], []
    for (u, p), (v, q) in zip(S, S[1:]):
        if v - u != 1 or d(p, q) <= GROUND_JUMP: continue
        hop = _hop(M, a, v, p, q)
        if hop is None: lost.append(v)
        else: tele.append((v, hop))
    stand = next((u for u in range(t0, t1 + 1) if u % SPLIT_STEP == 0 and M.AL[a][u] and M.P[a][u] and M.place_at(a, u)[0] in ("stand", "greater stand")), None)
    net = []                                              # through one and back again is not a way (R-442)
    for v, h in tele:
        if net and _opposite(net[-1][1], h): net.pop()
        else: net.append((v, h))
    at = {u: p for u, p in S}
    tele = [{"t": v, "whose": whose(H.side(mid(h[0]))), "way": (v, h) in net, "start": [round(c) for c in at[v - 1]], "end": [round(c) for c in at[v]]} for v, h in tele]
    return {"routes": routes, "teleporters": tele, "stand_areas": stand, "jumps_not_read": lost}


def _by(M, w):
    """The walk in his words, in the order it was walked: [(second, words)]."""
    H, out = M.hall, []
    hid = str(H.id)
    if collapse_routes(H):
        P = [r for r in w["routes"] if r["passed"]]
        if P:                                             # routes drawn over one another (Weeping Stone's) are one way
            t = min(r["passes"][-1][0] for r in P)
            out.append((t, MID_WORD.get(hid, "through mid") + (" and the gate" if hid in GATE_HALLS else "")))
    elif w["stand_areas"] is not None: out.append((w["stand_areas"], "through mid"))      # R-385's fallback (R-1195)
    for x in [x for x in w["teleporters"] if x["way"]][:1]:
        out.append((x["t"], f"out of {'his own' if x['whose'] == 'own' else 'their'} base by the teleporter" if hid in OUT_ONLY else "by a teleporter"))
    return [s for _, s in sorted(out)]


def _words(by, door, none="by none of the drawn ways"):
    return ", ".join(by + ([door] if door else [])) or none


def _places(M, a, t0, t1, side):
    """[(second, kind)] he stood at on that side's ground, every SPLIT_STEP."""
    out = []
    for u in range(max(int(t0), 0), min(int(t1), M.T) + 1):
        if u % SPLIT_STEP or not M.AL[a][u] or not M.P[a][u]: continue
        k, s = M.place_at(a, u)
        out.append((u, k if s == side or s is None else "elsewhere"))
    return out


def _way_in(M, a, y, t1, foe_side):
    """One player's way to the enemy's base: from his own start (R-1174) to his first second in their pit or base, or to the end of his time on the split
    when he is never in it. `door`: the door of theirs he comes to first, its first JOIN_S there, the rule the split's own door is read by; `door_in`: the last
    door of theirs he stands at before he is inside."""
    lo = int(min(y["start"], y["from"]))
    spots = _places(M, a, lo, max(y["to"], y["from"]), foe_side)
    inside = next((u for u, k in spots if k in INSIDE), None)
    way = [(u, k) for u, k in spots if inside is None or u < inside]      # a door he stands at after he has been inside is not his way in
    at = next((u for u, k in way if k in DOOR_OF and u >= y["from"] - SPLIT_STEP), None)
    if at is None: at = next((u for u, k in way if k in DOOR_OF), None)
    n = {}
    for u, k in way:
        if at is not None and at <= u <= at + JOIN_S and k in DOOR_OF: n[DOOR_OF[k]] = n.get(DOOR_OF[k], 0) + 1
    door = max(n, key=n.get) if n else None
    door_in = next((DOOR_OF[k] for u, k in reversed(way) if k in DOOR_OF), None) if inside is not None else None
    end = inside if inside is not None else y["to"]
    w = walk(M, a, lo, end)
    out = {"who": a, "t0": lo, "t1": int(end), "door": door, "door_t": at, "door_in": door_in, "inside": inside, "way": _words(_by(M, w), door), **w}
    if door is None:
        stood = {}
        for u, k in spots:
            if u >= y["from"]: stood[k] = stood.get(k, 0) + 1
        most = max(stood, key=stood.get) if stood else None
        out["door_why"] = ("already in their base or pit as he set out" if inside is not None and inside <= lo + SPLIT_STEP else
                           f"in their {next(k for u, k in spots if u == inside)} with no door of theirs on the way" if inside is not None else
                           "never came to a door of theirs: most of his time " + ("out on their field" if most == "field" else "at the stand areas" if most in ("stand", "greater stand") else "on his own side of the hall") if most else
                           "no second of his read on the split")
    return out


def _way_back(M, x, a, y, nxt, own_side):
    """One player's way back to his main team: from his last second on the enemy's ground (`to`) until he stands with the rest of his team (three of them, or
    all of them that live, `Moments.with_rest`), or is at home for JOIN_S (R-350), dead, out on his next split, or the match is over."""
    T, st, tm = M.T, M.st, x["tm"]
    u0 = min(int(y["to"]), T)
    last = {b: int(z["to"]) for b, z in zip(x["ids"], x["members"])}
    out = {"who": a, "t0": u0}
    if not M.AL[a][u0] or any(u0 - 1 <= td <= u0 + SPLIT_STEP for td in st.death_times.get(a, [])):
        return dict(out, t1=u0, how="died on the split", way=None, way_why="he died there")
    home, how, end = None, "match over", T
    for u in range(u0, T + 1):
        if not M.AL[a][u]: how, end = "died on the way", u; break
        if nxt is not None and u >= nxt and u > u0: how, end = "out on his next split", u; break
        rest = [b for b in st.players[tm] if b != a and M.AL[b][u] and (b not in last or last[b] < u)]
        if rest and M.with_rest(a, rest, u, need=min(3, len(rest))): how, end = "with his main team", u; break
        if u % SPLIT_STEP == 0:
            k, s = M.place_at(a, u)
            if s == own_side and k in INSIDE:
                home = u if home is None else home
                if u - home >= JOIN_S: how, end = "home", u; break
            else: home = None
    if how == "with his main team" and end == u0:
        there = M._deep(a, u0) is not None
        return dict(out, t1=end, how="met by his main team on their ground" if there else "with his main team as he left it", way=None,
                    way_why="no walk back: his main team was with him")
    w = walk(M, a, u0, end)
    if how == "with his main team" and len({M._deep(a, u) for u in range(u0, end + 1)}) == 1 and M._deep(a, u0) is not None and not _by(M, w):
        return dict(out, t1=end, how="met by his main team on their ground", way=None, way_why="no walk back: he stayed where he was on their ground")
    spots = _places(M, a, u0, end, own_side)
    door = next((DOOR_OF[k] for u, k in spots if k in DOOR_OF), None)
    foe_door = None
    for u, k in _places(M, a, u0, end, 'B' if own_side == 'A' else 'A'):
        if k in DOOR_OF: foe_door = DOOR_OF[k]
    return dict(out, t1=int(end), how=how, on_their_ground=M.AL[a][end] and M._deep(a, end) is not None, own_door=door, out_by=foe_door, way=_words(([f"out by their {foe_door}"] if foe_door else []) + _by(M, w), "own " + door if door else None), **w)


def split_ways(M, x, others=None):
    """A split's ways: {"way_in": the one way of the players who set out on it, None where they differ (`way_in_why`), "door_in" the same for the door;
    "in": every player on it, each his own (`founder` False: he came later, to add to the split, R-1195); "back": each player's way back to his main team;
    "way_back": the one way of those who walked back to it, None where they differ or nobody did; "door_matters"}."""
    st, tm = M.st, x["tm"]
    if M.hall is None: raise ValueError("ways: a split read on a hall that is not labelled (R-460)")
    own, foe = st.side[tm], st.side[3 - tm]
    inn, back = [], []
    for a, y in zip(x["ids"], x["members"]):
        inn.append(dict(_way_in(M, a, y, x["t1"], foe), founder=y["from"] <= x["t_in"] + JOIN_S))      # the players who set out on it, as `attempts` reads its door
        nxt = min((int(z["start"]) for o in (M.attempts() if others is None else others) if o["kind"] == "split" and o["tm"] == tm and o is not x and a in o["ids"] and o["t_in"] > x["t_in"]
                   for b, z in zip(o["ids"], o["members"]) if b == a and z["from"] > y["to"]), default=None)
        if others is not None:                            # he may go on to a split of his team that was already running: from the second after this one that it has him
            on = [y["to"] + 1 for o in others if o["kind"] == "split" and o["tm"] == tm and o is not x for b, z in zip(o["ids"], o["members"]) if b == a and z["from"] <= y["to"] < z["to"]]
            nxt = min(on + ([nxt] if nxt is not None else []), default=None)
        back.append(_way_back(M, x, a, y, nxt, own))
    F = [r for r in inn if r["founder"]]
    if not F:                                             # `attempts`' own fallback: a split nobody is on at its told second is all its players'
        F = inn
        for r in inn: r["founder"] = True
    one = lambda vs: vs[0] if vs and len(set(vs)) == 1 else None
    out = {"way_in": one([r["way"] for r in F]), "door_in": one([r["door"] for r in F]), "in": inn, "back": back,
           "way_back": one([r["way"] for r in back if r["how"] == "with his main team"]), "door_matters": str(M.hall.id) not in DOORS_DO_NOT_MATTER}
    if out["way_in"] is None: out["way_in_why"] = "the players who set out on it went by different ways (each in `in`)"
    if out["way_back"] is None:
        out["way_back_why"] = ("those who walked back to their main team went by different ways (each in `back`)" if any(r["how"] == "with his main team" for r in back)
                               else "nobody walked back to the main team")
    return out


# ---- a collapse's way (round 11, item 3, build 3)
HOME = INSIDE + tuple(DOOR_OF)      # his own home ground, as a collapser is told from a defender (`jobs.HOMEG`)
AT_SPLIT, AT_HOME, MAIN_AT_DOOR = "already at the split", "already at home", "from the main fight at his own door"


def collapse_way(M, b, at, t0, t9, on, mates):
    """One collapser's way to the split (or that of a player who joins its defence, read the same): from his own turn (`t0`, `turn_of_add`; R-508) until he has come to it, is dead, or the collapse as told is over (`t9`).
    `at`: the second the collapse is told from; `on`: {second: the players on the split then}; `mates`: the rest of the splitting team.
      reached   the first second he stands with a player then on the split (FIGHT_CLOSE, the distance at which a player has joined a fight, R-464). Casting range
                (CAST_R) cuts the walk short of its way: Men v hold 5:18, the Hammer, "through mid/collapse path", is in casting range 1,100 short of the route's end
      way       in his words: the door of theirs he left by when he turned on their ground, or his own when he turned at home and went out; the collapse route, the
                gate, the teleporter (`walk`); `door`, the door of his own he came home by: the first he stands at after the last time he was off his home ground
      met_on    the collapse route he was on as he came to the split, short of its far end: the split was met on it
      way None  no way was walked, `way_why` saying which of three (batch read 18 section 8): already at the split when he turned; already at home, on his home
                ground at every reading from his turn until the collapse is told (a turtle is a full collapse in the base, R-1102); or so, with three or more of the
                attackers' other players about him as he turned: the main fight was at his own door"""
    if t0 is None: return {"who": b, "t0": None, "way": None, "way_why": "no turn read: dead or not seen as the collapse is told"}
    own, t0 = M.st.side.get(M.m.team(b)), int(t0)
    foe = "B" if own == "A" else "A"
    near = lambda u: any(M.AL[a][u] and M.P[a][u] and M._reach(M.P[b][u], M.P[a][u]) < FIGHT_CLOSE for a in on.get(u, ()))
    reached, end, how = None, min(max(int(t9), t0), M.T), "did not come to it"
    for u in range(t0, end + 1):
        if not (M.AL[b][u] and M.P[b][u]): end, how = u, "died on the way"; break
        if near(u): reached, end, how = u, u, "came to it"; break
    S = [(u, *M.place_at(b, u)) for u in range(t0, end + 1, SPLIT_STEP) if M.AL[b][u] and M.P[b][u]]
    home = [s == own and k in HOME for _, k, s in S]
    k0, s0 = S[0][1:]
    last = max((i for i, h in enumerate(home) if not h), default=None)      # the last reading off his home ground
    door = next((DOOR_OF[k] for _, k, s in S[last + 1:] if k in DOOR_OF), None) if last is not None else None
    w = walk(M, b, t0, end)
    g = own if home[0] else foe if s0 == foe and k0 in HOME else None      # whose base he turned in, if any
    out = None
    if g is not None:
        i = next((i for i, (_, k, s) in enumerate(S) if not (s == g and k in HOME)), None)
        j = next((j for j in range((i or 0) - 1, -1, -1) if S[j][1] in DOOR_OF), None)
        if j is not None and not any(S[j][0] < u <= S[i][0] for u in [x["t"] for x in w["teleporters"]] + w["jumps_not_read"]): out = DOOR_OF[S[j][1]]      # the last door he stood at before he was out, and he walked from it: one who left by a teleporter, or in a step not read, went by no door
    met = []                                              # the drawn route he is still on as he comes to the split, having come onto it by one end and not left it: not passed, so not his way; kept for what it shows
    if reached is not None:
        for x in w["routes"]:
            L = _line(next(q for q in collapse_routes(M.hall) if q["id"] == x["route"]))
            u, onto = end, None
            while u >= t0 and M.P[b][u] and min(_seg_dist(M.P[b][u], v, z) for v, z in zip(L, L[1:])) <= DOOR_R:
                if min(d(M.P[b][u], L[0]), d(M.P[b][u], L[-1])) <= DOOR_R: onto = u; break
                u -= 1
            if onto is not None and onto < end and not x["passed"]: met.append({"route": x["route"], "whose": x["whose"], "onto": onto, "share": x["share"]})
    r = {"who": b, "t0": t0, "t1": int(end), "from": k0 + ("" if s0 is None or k0 in ("stand", "greater stand") else " (own)" if s0 == own else " (theirs)"), "reached": reached, "how": how,
         "out_by": out and ("own " if g == own else "their ") + out, "door": door, "met_on": met, **w}
    why = AT_SPLIT if reached == t0 else None
    if why is None and all(h for (u, _, _), h in zip(S, home) if u <= max(at, t0)): why = MAIN_AT_DOOR if M.with_rest(b, mates, t0) else AT_HOME
    if why: return dict(r, way=None, way_why=why)
    return dict(r, way=_words(([f"out by {'his own' if g == own else 'their'} {out}"] if out else []) + _by(M, w), "own " + door if door else None))


# ---- a flag run's door and way (round 11, item 3, build 1)
def _pos(M, a, u):
    """Where player a is at second u, before the gates opened too (the tracks begin about 0:58 before 0:00); None when dead or not seen."""
    if u >= 0: return M.P[a][u] if u <= M.T and M.AL[a][u] and M.P[a][u] else None
    s = M.m.snap(a, u * 10)
    return (s["x"], s["y"]) if s else None


def _place(M, a, u, p):
    """`Moments.place_at`; before 0:00, which it does not read, the hall's own place with his own footmen named first, all of them alive (R-391)."""
    if u >= 0: return M.place_at(a, u)
    H, own = M.hall, M.st.side.get(M.m.team(a))
    k, s = H.place(p, {})
    if k not in ("pit", "stand") and H.reach():
        for g in ("front", "back"):
            if any(d(p, f) <= H.reach() for f in H.footies[own][g]): return g + " footies", own
    return k, s


def _track(M, legs, end):
    """The flag's own walk over these legs: [(second, carrier, where, place, whose ground)], one a second it is seen in hand. A carry stored with no end
    of its own stops at its carrier's death or the flag's (`end`)."""
    out = []
    for g in legs:
        for u in range(math.floor(g["from"]), min(int(g["to"]), M.T if end is None else int(end), M.T) + 1):
            if u > g["from"] + SPLIT_STEP and not M.AL[g["carrier"]][max(u, 0)]: break
            p = _pos(M, g["carrier"], u)
            if p and (not out or u > out[-1][0]): out.append((u, g["carrier"], p, *_place(M, g["carrier"], u, p)))
    return out


def _step(M, a, v):
    """What took player a more than GROUND_JUMP in the second before v, where it was no teleporter: in words."""
    p = _pos(M, a, v)
    cast = max((e[0] / 10 for e in M.m.o["ev"] if e[1] == "ca" and e[2] == a and e[4] == SHADOW_OF_HASTE and e[0] / 10 <= v), default=None)
    if cast is not None and any(q and p and d(p, q) <= GROUND_JUMP for q in (_pos(M, a, int(cast) + k) for k in (-1, 0, 1))): return HASTE      # he is read once a second
    return "he was moved in one step by neither a teleporter nor Shadow of Haste"


def _jumps(M, S):
    """The seconds of the track at which its carrier was moved in one step (`walk`'s own measure): {second: "by a teleporter" or `_step`'s words}."""
    out = {}
    for x, y in zip(S, S[1:]):
        if x[1] != y[1] or y[0] - x[0] != 1 or d(x[2], y[2]) <= GROUND_JUMP: continue
        out[y[0]] = "by a teleporter" if _hop(M, y[1], y[0], x[2], y[2]) else _step(M, y[1], y[0])
    return out


def _at_spawn(M, tm, p):
    """At his flag spawn, on a hall whose spawn lies at home."""
    return str(M.hall.id) not in NO_DOOR and bool(M.spawn.get(tm)) and d(p, M.spawn[tm]) < SPAWN_R


def _crossings(M, S):
    """[(second, +1 toward the stand or -1 toward home, "portal" or "bridge")]: each time the track goes through a teleporter, or over a drawn bridge: onto it
    past one end and off it past the other (Druid's Isle's drawn bridges are its vines). Onto it and back off the same end is no crossing."""
    H, out = M.hall, []
    for l in H.labels:
        if l["kind"] != "area" or l["type"] != "Bridge": continue
        pts = [tuple(q) for q in l["pts"]]
        cx, cy = (sum(v) / len(pts) for v in zip(*pts))
        xx, yy, xy = sum((x - cx) ** 2 for x, _ in pts), sum((y - cy) ** 2 for _, y in pts), sum((x - cx) * (y - cy) for x, y in pts)
        w = math.atan2(2 * xy, xx - yy) / 2                        # along the bridge, the way its drawn outline is long
        ax, ay = math.cos(w), math.sin(w)
        if ax * (H.stand[0] - cx) + ay * (H.stand[1] - cy) < 0: ax, ay = -ax, -ay
        past = lambda p: ax * (p[0] - cx) + ay * (p[1] - cy) > 0   # on the stand's half of it, or beyond that end
        on = [in_poly(*x[2], pts) for x in S]
        i = 0
        while i < len(S):
            if not on[i]: i += 1; continue
            k = i
            while k + 1 < len(S) and on[k + 1]: k += 1
            a, b = past(S[i - 1 if i else i][2]), past(S[k + 1 if k + 1 < len(S) else k][2])      # the second before he is on it and the second after
            if a != b: out.append((S[k][0], 1 if b else -1, "bridge"))
            i = k + 1
    for x, y in zip(S, S[1:]):
        if x[1] == y[1] and y[0] - x[0] == 1 and d(x[2], y[2]) > GROUND_JUMP:
            if _hop(M, y[1], y[0], x[2], y[2]): out.append((y[0], 1 if d(y[2], H.stand) < d(x[2], H.stand) else -1, "portal"))
    return sorted(out)


def _choice(M, tm, S, J, way, door, whole):
    """Which of the hall's two ways a walk between base and stand went by: (way, why not). `J` its one-second steps (`_jumps`), `way` +1 to the stand, -1
    home, `door` the own door it went by, `whole` whether it went all the way. Druid's and Jade by what R-1196 names them by, the last crossing on the way;
    Imperial by the drawn run it followed (`Moments._flag_route`, R-403). Where Shadow of Haste took him past it, no way was walked. Any other step
    is no reason of its own: most are a track catching up on a player (1,200 to 1,600 in a second)."""
    hid = str(M.hall.id)
    haste = max((u for u, w in J.items() if w == HASTE), default=None)
    X = [] if hid == "357" else _crossings(M, S)
    if haste is not None and not any(x[0] > haste for x in X): return None, "no way was walked: " + HASTE
    part = "" if whole else ": the walk did not go all the way"
    if hid == "357":
        if way == 1: S = S[:next((i for i, x in enumerate(S) if d(x[2], M.hall.stand) <= ROUTE_ENDS), len(S)) + 1]      # to his arrival, as `flags_record` reads the route that is told
        r = M._flag_route(tm, [x[2] for x in S])
        return (r["name"], None) if r else (None, "his walk kept to neither of the two drawn runs" + part)
    last = X[-1] if X else None
    if last and last[1] == way: return (last[2] if hid == "356" else "over the vine"), None
    if hid == "168" and whole and door == "front door": return "front door way", None
    what = "the portal or the bridge" if hid == "356" else "the vine"
    if last: return None, f"he crossed {what} and came back{part}"
    return None, ("he went through neither the portal nor over the bridge" if hid == "356" else f"not over the vine, and by {'the ' + door if door else 'no door of his'}") + part


def _run_out(M, tm, legs, taken_by, taken_at, end):
    """The door the flag left its base by and, where the hall has a choice, the way it went to the stand: from the leg in which it is taken out (the set-off's
    reading, R-535) to its first second in the flag stand area, over every leg between."""
    own, hid = M.st.side[tm], str(M.hall.id)
    out = {"who": taken_by, "t": None, "door": None, "reached_stand": None}
    if hid in CHOICE: out["way"] = None
    def stop(why):
        out["door_why"] = NO_DOOR.get(hid, why)
        if hid in CHOICE: out["way_why"] = why
        return out
    if taken_by is None: return stop("the flag was not taken out of its base")
    i = next(i for i, g in enumerate(legs) if g["carrier"] == taken_by and math.floor(g["from"]) - SPLIT_STEP <= taken_at <= g["to"] + SPLIT_STEP)
    S = _track(M, legs[i:], end)
    if not S: return stop("no second of the carry was read")
    n = next((j for j, x in enumerate(S) if x[3] == "stand"), None)
    out["reached_stand"] = S[n][0] if n is not None else None
    full = S
    if n is not None: S = S[:n + 1]
    J = _jumps(M, S)
    at_home = lambda x: x[4] == own and x[3] in INSIDE or _at_spawn(M, tm, x[2])
    home = at_home(S[0]) or S[0][4] == own and S[0][3] in DOOR_OF
    door, exits = None, []
    if not home: first = S[0]
    for x in S:                                           # the last door he is on before he is out: a door he goes by later is not the one he left by (`Moments.way_out`)
        ours = x[4] == own and x[3] in DOOR_OF
        if x[0] in J:                                     # a teleporter past his door goes by that door (Jade's and Nomad's back doors run through theirs)
            if home and not at_home(x) and (J[x[0]] == HASTE or not ours): exits.append((x[0], x[1], door if J[x[0]] != HASTE else None, J[x[0]])); home = False
            elif J[x[0]] == HASTE: door = None
        if at_home(x) and not home: home, door = True, None
        if home and ours: door = DOOR_OF[x[3]]
        elif home and x[4] == own and x[3] in INSIDE: door = None
        elif home and not at_home(x): exits.append((x[0], x[1], door, None)); home, door = False, None
    if exits:
        t, a, dr, how = exits[-1]
        out.update(t=t, who=a, door=dr)
        if dr is None: out["door_why"] = ("out by a teleporter" if how == "by a teleporter" else "by no door: " + how) if how else "out of his base with no drawn door of his on the way"
    elif door: out.update(t=S[-1][0], who=S[-1][1], door=door, stopped_at_door=True)      # the flag came to the door and no further
    elif home: out["door_why"] = "the flag never left the base"
    else: out["door_why"] = f"he took the flag up outside his base, {dict(stand='at the flag stand', **{'greater stand': 'in the greater stand area'}).get(first[3], 'on the field')}"
    if len(exits) > 1: out["times_out"] = len(exits)      # taken out, back in and out again: the last is told, the one that went on
    if hid in CHOICE:
        out["way"], why = _choice(M, tm, full if hid == "357" else S, J, 1, out["door"], n is not None)
        if why: out["way_why"] = why
    if hid in NO_DOOR: out.update(door=None, door_why=NO_DOOR[hid]); out.pop("stopped_at_door", None)
    return out


def _run_home(M, tm, a, t0):
    """The door the capper (else the last carrier) comes home by: from the flag's end to his first second in his own base or pit or at his flag spawn."""
    own, hid = M.st.side[tm], str(M.hall.id)
    t0 = min(max(int(t0), 0), M.T)
    out = {"who": a, "t0": t0, "t1": None, "door": None}
    if hid in CHOICE: out["way"] = None
    def stop(why, t=None):
        out["t1"], out["door_why"] = t, NO_DOOR.get(hid, why)
        if hid in CHOICE: out["way_why"] = why
        return out
    if not M.AL[a][t0] or any(t0 - 1 <= td <= t0 + SPLIT_STEP for td in M.st.death_times.get(a, [])): return stop("he died as the run ended", t0)
    near = lambda p: bool(M.spawn.get(tm)) and d(p, M.spawn[tm]) < SPAWN_R
    S, end = [], None
    for u in range(t0, M.T + 1):
        if not M.AL[a][u]: return stop("he died before he was home", u)
        if not M.P[a][u]: continue
        x = (u, a, M.P[a][u], *M.place_at(a, u)); S.append(x)
        if (x[4] == own and x[3] in INSIDE and hid not in NO_DOOR) or near(x[2]): end = u; break
        if u > t0 + SPLIT_STEP and any(u - 1 < q <= u for q in M.pick.get(a, ())): return stop("he took up the next flag before he was home", u)
    if end is None: return stop("the match ended before he was home", M.T)
    if end == S[0][0]: return stop("already at home as the run ended", end)
    J, door = _jumps(M, S), None
    for x in S[:-1]:
        if x[3] in ("stand", "greater stand") or x[4] not in (own, None): door = None
        elif x[4] == own and x[3] in DOOR_OF: door = DOOR_OF[x[3]]
    if door is None and S[-1][4] == own and S[-1][0] not in J: door = DOOR_OF.get(S[-1][3])
    out.update(t1=end, door=door)
    if door is None:
        how = next((J[x[0]] for x in reversed(S) if x[0] in J), None)
        out["door_why"] = "home by a teleporter" if how == "by a teleporter" else "by no door: " + how if how else "home with no drawn door of his on the way"
    if hid in CHOICE:
        v = max((j for j, x in enumerate(S) if x[3] == "stand"), default=None)      # from his last second at the stand
        out["way"], why = _choice(M, tm, S[v or 0:], {}, -1, door, v is not None)
        if why: out["way_why"] = why
    if hid in NO_DOOR: out.update(door=None, door_why=NO_DOOR[hid])
    return out


def taken_out(M, tm, carries):
    """Who took the flag out of his own base and pit while neither part-running nor holding it at home, and when (R-535): (player, second), or (None, None).
    `carries`: [(carrier, from, to)], the flag's serious carries in their order, each to its end (`Moments.carry_end`)."""
    own, S = M.st.side.get(tm), SPLIT_STEP
    for a, t0, t1 in carries:
        for v in range(max(int(t0), 0) // S * S, min(int(t1), M.T) + 1, S):
            if not (M.AL[a][v] and M.P[a][v]): continue
            k, s = M.place_at(a, v)
            if not (s == own and k in INSIDE) and not M.part_run_at(a, v) and not M.held_at(a, v): return a, v
    return None, None


def run_door(M, L):
    """The own door a flag went out by, for a reader that holds the flag's life and no record of decisions (`story.py`): `run_ways`' own reading, from the
    same legs. None where no door is read."""
    C = sorted(((j, c) for j, c in enumerate(L["carries"]) if c[0] in L["serious"]), key=lambda x: x[1][1])
    legs = [{"carrier": c[0], "from": round(c[1], 1), "to": round(M.carry_end(L, j)[0], 1)} for j, c in C]
    by, at = taken_out(M, L["team"], [(c[0], c[1], g["to"]) for (_, c), g in zip(C, legs)])
    return _run_out(M, L["team"], legs, by, at, L["end"])["door"]


def run_ways(M, tm, legs, taken_by, taken_at, capper, end, back_at):
    """A flag run's doors and ways: {"out": the door the flag left by, who carried it and when, with the way where the hall has a choice; "back": the same for
    the capper's (else the last carrier's) walk home after it, however late, with what he was back at first (`first`: `back_at`, the one reading of a run's
    end, R-1099); "door_matters"}. A door or way not read says why (R-460)."""
    if M.hall is None: raise ValueError("ways: a flag run read on a hall that is not labelled (R-460)")
    if str(M.hall.id) in ("168", "356") and not any(l["kind"] == "area" and l["type"] == "Bridge" for l in M.hall.labels):
        raise ValueError(f"ways: {M.hall.name} has no bridge drawn: its two flag ways cannot be told apart (R-460)")
    if str(M.hall.id) == "357" and any(sum(r["type"] == "Flag run" and r["side"] == x for r in M.hall.routes) < 2 for x in "AB"):
        raise ValueError(f"ways: {M.hall.name} has not its two flag runs a side drawn (R-460)")
    last = legs[-1]
    who, t = (capper, end) if capper is not None and end is not None else (last["carrier"], last["to"] if end is None else min(last["to"], end))
    back = _run_home(M, tm, who, t)
    at, how = back_at(who, min(max(t, 0), M.T))
    back["first"] = {"t": at, "how": how} if at < back["t1"] else None      # back with his main team, or on another errand, before he went home
    return {"out": _run_out(M, tm, legs, taken_by, taken_at, end), "back": back, "door_matters": str(M.hall.id) not in DOORS_DO_NOT_MATTER}
