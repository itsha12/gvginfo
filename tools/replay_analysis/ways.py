"""Which way a player went between the middle and a base, and a split's way in and back (round 11, item 3, build 2). A stored record only: no play reads
it (R-496). It identifies ways; whether one way is better than another is round 14's (PLAN 8 item 13).

    split_ways(M, x) -> the `ways` field of a "split" decision (`decisions.record`), x a split record of `Moments.attempts`
    walk(M, a, t0, t1) -> what one player's walk between two seconds went by: used for both directions and testable on any walk

His rulings:
  R-1195, R-385, R-388  a collapse route is a way between the middle and a base; "through mid" is along it where one is drawn ("over the bridge" on
                        Imperial Isle), elsewhere the flag stand and the greater stand area. Nothing is drawn on Corrupted, Druid's, the Dead and Jade
  R-1196                eight halls have one, both ways ("split can return to mainteam through mid"); the front door against the back door matters on
                        thirteen, not on Isle of the Dead (R-1198: stored there, marked as not mattering)
  R-877, R-309, R-312   a teleporter is a route choice (Isle of Solitude's are one way; Isle of Jade's portal is its coral way, R-1198)
  R-315, R-312          Isle of Weeping Stone's gate: every collapse route drawn there runs through it, so a walk along one is a walk through the gate. The
                        gate stands beside the flag stand: standing near it is not going through it

How a walk is read (Claude, batch read 18 section 8; no cut is set, R-465):
  the collapse route    passed when the player comes by one end of it and leaves by the other in one unbroken walk along it (DOOR_R, the engine's "at a
                        door" distance, is "along it"). Not the length walked: a player pacing between his front door and the stand walks most of a
                        route's length and goes nowhere by it. One who turns round on it has not passed it (Men v hold 6:11, the Dervish: on the route to
                        0.6 of it, back, and in by the front door; 5:18, the Hammer: end to end). The share of the route he came along is stored for every walk
  a teleporter          one second's step of more than GROUND_JUMP that lands at a drawn teleporter's way out (HOP_END) from within a second's reach
                        of its way in (GROUND_JUMP: he is read a second before he steps on it);
                        a step the other way through a one-way one is not a teleporter, and stays in `jumps_not_read`. On Isle of Solitude it only takes a player
                        out of a base (R-309): his own as he splits, or theirs as he goes back
  the stand areas       he stood at the flag stand or in the greater stand area on the walk

Each player's way is his own, never what most of them did; the split has one way only where the players who set out on it agree.
The replay holds no event for a gate or a teleporter: what is read is where a player walked. A locked gate nobody walks through is not read."""
import math
from common import DOOR_R, GROUND_JUMP, JOIN_S, SPLIT_STEP
from hallmap import HOP_END, _seg_dist, mid

d = math.dist
ROUTE_HALLS = {"358", "542", "533", "355", "174", "357", "534", "170"}      # R-1196: Meditation, Solitude, Uncharted, Weeping Stone, Nomad's, Imperial, Wurms, Frozen
MID_WORD = {"357": "over the bridge"}                                          # R-388
GATE_HALLS = {"355"}                                                           # R-315; Meditation's drawn gates lie on none of its routes or doors, and no ruling names a way through them
OUT_ONLY = {"542"}                                                              # R-309: Solitude's teleporters go one way, from beside a Guild Lord out to the field, never into a base
DOORS_DO_NOT_MATTER = {"175"}                                                  # R-1198
DOOR_OF = {"front door": "front door", "front footies": "front door", "back door": "back door", "back footies": "back door"}      # as `Moments.attempts` reads a split's door
INSIDE = ("pit", "base")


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
        hop = next((h for h in H.hops if d(p, mid(h[0])) <= GROUND_JUMP and d(q, mid(h[1])) <= HOP_END), None)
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


def split_ways(M, x):
    """A split's ways: {"way_in": the one way of the players who set out on it, None where they differ (`way_in_why`), "door_in" the same for the door;
    "in": every player on it, each his own (`founder` False: he came later, to add to the split, R-1195); "back": each player's way back to his main team;
    "way_back": the one way of those who walked back to it, None where they differ or nobody did; "door_matters"}."""
    st, tm = M.st, x["tm"]
    if M.hall is None: raise ValueError("ways: a split read on a hall that is not labelled (R-460)")
    own, foe = st.side[tm], st.side[3 - tm]
    inn, back = [], []
    for a, y in zip(x["ids"], x["members"]):
        inn.append(dict(_way_in(M, a, y, x["t1"], foe), founder=y["from"] <= x["t_in"] + JOIN_S))      # the players who set out on it, as `attempts` reads its door
        nxt = min((int(z["start"]) for o in M.attempts() if o["kind"] == "split" and o["tm"] == tm and o is not x and a in o["ids"] and o["t_in"] > x["t_in"]
                   for b, z in zip(o["ids"], o["members"]) if b == a and z["from"] > y["to"]), default=None)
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
