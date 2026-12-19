"""The guild hall as Denning labelled it: named zones and walked distances (docs/REDESIGN.md step 2, items 2.1, 2.2).

Reads, never writes: data/maps/outline/<map id>.json (the walkable ground), data/maps/labels/<map id>.json (Denning's
points, areas and routes) and data/maps/hall_features.json. A hall with no labels gives None from Hall.get and every
caller keeps its old straight-line reading.

Zones (R-306): the zone of a point is the smallest labelled Pit, Base or Flag stand area containing it, cut to the
  walkable ground; outside all of them it is the backside or the push side, by which Guild Lord is the shorter walk.
  The smallest labelled area of any type at the point (a choke point, a bridge, lava...) is its "spot".
Sides: a label belongs to the side of the nearer Guild Lord; a team's side is the one whose res shrine its players
  start at.
Walked distance (R-316): the shortest way over the walkable ground in 100-unit cells (8 directions), with every
  labelled teleporter an edge of no length in its own direction (a two-way teleporter is two labels). Grid paths run a
  few percent long against a straight line; every distance in the engine now has the same bias.
Footmen (R-307, R-311): there is no footmen zone. A team is "at its footmen" when its players stand within the reach
  at which footmen actually hit players on that hall, measured from every replay around Denning's Footman labels
  (data/benchmarks/footmen_reach.json, `python3 hallmap.py reach`), while a footman of that side is alive.

Usage:  python3 hallmap.py numbers           the map numbers of every hall, old straight lines beside the walked ones
        python3 hallmap.py routes            labelled routes: drawn and walked length, and the grid's own shortest way
        python3 hallmap.py reach [--write]   measure the footmen reach per hall from the stored replays
        python3 hallmap.py posts [--write]   measure which archer stands at which post, per hall, from the stored replays
In code: h = Hall.get(map_id); h.zone(p, side); h.walk(p, q); h.to(point)[cell]; h.numbers()."""
import collections, heapq, json, math, os, sys
from common import REPO

CELL = 100
MAPS = os.path.join(REPO, "data", "maps")
REACH_FILE = os.path.join(REPO, "data", "benchmarks", "footmen_reach.json")
POSTS_FILE = os.path.join(REPO, "data", "benchmarks", "archer_posts.json")
TERRITORY = ("Pit", "Base", "Flag stand area")
HOP_END, HOP_MIN = 600, 1500      # a drawn route leg between two teleporter ends, this long, is a hop (audit_labels.py)
SNAP_RING = 6                     # cells searched around a point that is just off the walkable ground
REACH_PCT = 0.75                  # the share of footman hits on players that the reach covers (R-326)
REACH_MIN_HITS = 30               # fewer hits than this on a hall: the pooled reach of all halls is used


def cell(p): return (int(p[0] // CELL), int(p[1] // CELL))
def mid(c): return ((c[0] + 0.5) * CELL, (c[1] + 0.5) * CELL)


def in_poly(x, y, pts):
    ins = False
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: ins = not ins
    return ins


def _centre(pts): return (sum(q[0] for q in pts) / len(pts), sum(q[1] for q in pts) / len(pts))


class Hall:
    _halls = {}

    @classmethod
    def get(cls, map_id):
        k = str(map_id)
        if k not in cls._halls:
            try: cls._halls[k] = cls(k)
            except (OSError, ValueError, KeyError, IndexError): cls._halls[k] = None
        return cls._halls[k]

    def __init__(self, map_id):
        self.id = map_id
        o = json.load(open(os.path.join(MAPS, "outline", f"{map_id}.json")))
        lab = json.load(open(os.path.join(MAPS, "labels", f"{map_id}.json")))
        self.name, self.labels = o["map"], lab["labels"]
        try: self.features = json.load(open(os.path.join(MAPS, "hall_features.json")))["halls"].get(map_id, {})
        except (OSError, ValueError): self.features = {}
        self.cells = self._ground(o)
        L = self.labels
        pt = lambda typ: [tuple(l["pts"][0]) for l in L if l["kind"] == "point" and l["type"] == typ]
        lords = sorted(pt("Guild Lord"))
        if len(lords) != 2: raise ValueError("a labelled hall needs two Guild Lords")
        self.lord = {"A": lords[0], "B": lords[1]}
        self.stand = self._stand(pt("Flag stand"))
        one = lambda typ: {self.side(p): p for p in pt(typ)}
        self.res, self.spawn = one("Res shrine"), one("Flag spawn")
        self.npc = {s: collections.defaultdict(list) for s in "AB"}
        for typ in ("Bodyguard", "Knight", "Archer", "Footman"):
            for p in pt(typ): self.npc[self.side(p)][typ].append(p)
        self.footmen = {s: self.npc[s]["Footman"] for s in "AB"}
        self.areas = []
        for l in L:
            if l["kind"] != "area" or len(l["pts"]) < 3: continue
            pts = [tuple(q) for q in l["pts"]]
            xs, ys = [q[0] for q in pts], [q[1] for q in pts]
            cs = {(ix, iy) for ix in range(int(min(xs) // CELL), int(max(xs) // CELL) + 1)
                  for iy in range(int(min(ys) // CELL), int(max(ys) // CELL) + 1)
                  if (ix, iy) in self.cells and in_poly((ix + 0.5) * CELL, (iy + 0.5) * CELL, pts)}
            if cs: self.areas.append({"id": l["id"], "type": l["type"], "name": l.get("name") or "", "side": self.side(_centre(pts)),
                                      "pts": pts, "cells": cs})
        self.areas.sort(key=lambda a: len(a["cells"]))               # smallest first: the first hit names the place
        self._zone, self._spot = {}, {}
        for i, a in enumerate(self.areas):
            for c in a["cells"]:
                self._spot.setdefault(c, i)
                if a["type"] in TERRITORY: self._zone.setdefault(c, i)
        # Denning's drawn greater stand area (R-334, R-342); until a hall has one, a walking distance stands in for it
        self.greater = set().union(*[a["cells"] for a in self.areas if a["type"] == "Greater stand area"] or [set()])
        self.hops = self._teleporters()
        self._fwd, self._back = collections.defaultdict(list), collections.defaultdict(list)
        for a, b in self.hops:
            self._fwd[a].append(b); self._back[b].append(a)
        self._fields, self._snap = {}, {}
        self._past = {}
        self.routes = self._routes()
        # doors: where each labelled door route leaves its base for the last time (a drawn route can cross a cell that is not
        # walkable or a gap between the Base and Pit areas: that is not the door); footmen by the door they stand nearer
        self.doors = {s: {"front": [], "back": []} for s in "AB"}
        base = {s: set().union(*[a["cells"] for a in self.areas if a["type"] in ("Base", "Pit") and a["side"] == s] or [set()]) for s in "AB"}
        for r in self.routes:
            k = {"Front door": "front", "Back door": "back"}.get(r["type"])
            if not k: continue
            S = self._samples(r["pts"])
            last = max((i for i, q in enumerate(S) if cell(q) in base[r["side"]]), default=None)
            self.doors[r["side"]][k].append(r["pts"][-1] if last is None or last + 1 >= len(S) else S[last + 1])
        self.door_routes = {s: {"front": [], "back": []} for s in "AB"}
        from common import DOOR_OUT
        for r in self.routes:
            k = {"Front door": "front", "Back door": "back"}.get(r["type"])
            if not k: continue
            S = self._samples(r["pts"])
            last = max((i for i, q in enumerate(S) if cell(q) in base[r["side"]]), default=-1)
            keep, out_len = S[:last + 2], 0.0
            for q in S[last + 2:]:
                out_len += math.dist(keep[-1], q); keep.append(q)
                if out_len >= DOOR_OUT: break
            self.door_routes[r["side"]][k].append(keep[::4] + [keep[-1]])
        self.gates = [tuple(l["pts"][0]) for l in self.labels if l["kind"] == "point" and l["type"] in ("Gate", "Gate lock", "Gate lever")]
        self.footies = {s: {"front": [], "back": []} for s in "AB"}
        for s in "AB":
            for f in self.footmen[s]:
                near = lambda k: min((_seg_dist(f, u, v) for pts in self.door_routes[s][k] for u, v in zip(pts, pts[1:])), default=1e9)      # the nearer drawn door, along its length (not only where it leaves the base)
                self.footies[s]["front" if near("front") <= near("back") else "back"].append(f)
        # the open field's halves (Denning, 19 December, Isle of Solitude: "at the stand"): where hall_features gives "halves": {"at": "stand"},
        # a straight line through the flag stand, square to the line joining the two front doors; elsewhere the shorter walk to a Guild Lord
        self.half_line = None
        if (self.features.get("halves") or {}).get("at") == "stand" and all(self.doors[s]["front"] for s in "AB"):
            fa, fb = (_centre(self.doors[s]["front"]) for s in "AB")
            self.half_line = (self.stand, (fb[0] - fa[0], fb[1] - fa[1]))

    def field_side(self, p):
        """Whose half of the open field a point is on: by the half line where the hall has one, else by the shorter walk to a Guild Lord."""
        if self.half_line:
            (sx, sy), (nx, ny) = self.half_line
            return "A" if (p[0] - sx) * nx + (p[1] - sy) * ny <= 0 else "B"
        c = self.snap(p)
        return "A" if self.to(self.lord["A"]).get(c, 1e9) <= self.to(self.lord["B"]).get(c, 1e9) else "B"

    def _stand(self, pts):
        """The flag stand that gives morale: the Flag stand label inside (or nearest) the Flag stand area (Isle of
        Meditation's second label is the obelisk, R-308); with no label (Warrior's Isle) the stand the replays show
        (data/maps/auto), else the middle of the area."""
        area = next((_centre(l["pts"]) for l in self.labels if l["kind"] == "area" and l["type"] == "Flag stand area"), None)
        if pts: return min(pts, key=lambda p: math.dist(p, area)) if area else pts[0]
        try: return tuple(json.load(open(os.path.join(MAPS, "auto", f"{self.id}.json")))["stand"])
        except (OSError, ValueError, KeyError): pass
        if area: return area
        raise ValueError("no flag stand")

    # ---- ground, sides, teleporters
    @staticmethod
    def _ground(o):
        cells = set()
        if o.get("source") == "gvg.report":
            for xtl, xtr, yt, xbl, xbr, yb in o["traps"]:
                lo, hi = min(yt, yb), max(yt, yb)
                if hi <= lo: continue
                for iy in range(int(lo // CELL), int(hi // CELL) + 1):
                    y = min(max((iy + 0.5) * CELL, lo), hi)
                    f = (y - yb) / (yt - yb); xl = xbl + (xtl - xbl) * f; xr = xbr + (xtr - xbr) * f
                    a, b = min(xl, xr), max(xl, xr)
                    for ix in range(int(a // CELL), int(b // CELL) + 1):
                        if a <= (ix + 0.5) * CELL <= b or b - a < CELL: cells.add((ix, iy))
        else:
            for iy, runs in o["rows"].items():
                for a, b in runs:
                    for ix in range(a, b + 1): cells.add((ix, int(iy)))
        return cells

    def side(self, p):
        return "A" if math.dist(p, self.lord["A"]) <= math.dist(p, self.lord["B"]) else "B"

    def team_sides(self, base):
        """{team: side} from where each team's players start (replaylib's base: the median first position)."""
        if base.get(1) is None or base.get(2) is None: return {}
        a = min((1, 2), key=lambda tm: math.dist(base[tm], self.res.get("A") or self.lord["A"]) - math.dist(base[tm], self.res.get("B") or self.lord["B"]))
        return {a: "A", 3 - a: "B"}

    def _teleporters(self):
        """Directed hops (cell in, cell out). A route label of a Teleporter type runs from its first point to its
        last. Teleporter points (Isle of Solitude) pair up by nearness; the way in is the end nearer a Guild Lord
        (R-309: in beside the Lord, out on the field)."""
        hops = []
        for l in self.labels:
            if l["kind"] == "route" and l["type"].startswith("Teleporter"):
                hops.append((self.snap(l["pts"][0]), self.snap(l["pts"][-1])))
        pts = [tuple(l["pts"][0]) for l in self.labels if l["kind"] == "point" and l["type"].startswith("Teleporter")]
        while len(pts) >= 2:
            p = pts.pop(0); q = min(pts, key=lambda x: math.dist(p, x)); pts.remove(q)
            near = lambda x: min(math.dist(x, self.lord["A"]), math.dist(x, self.lord["B"]))
            a, b = (p, q) if near(p) <= near(q) else (q, p)
            hops.append((self.snap(a), self.snap(b)))
        return hops

    def tele_ends(self):
        return [mid(c) for h in self.hops for c in h]

    # ---- places
    def snap(self, p):
        """The walkable cell at or nearest a point."""
        c = cell(p)
        if c in self.cells: return c
        if c not in self._snap:
            best = None
            for r in range(1, SNAP_RING + 1):
                ring = [(c[0] + dx, c[1] + dy) for dx in range(-r, r + 1) for dy in range(-r, r + 1)
                        if max(abs(dx), abs(dy)) == r and (c[0] + dx, c[1] + dy) in self.cells]
                if ring: best = min(ring, key=lambda q: (q[0] - c[0]) ** 2 + (q[1] - c[1]) ** 2); break
            self._snap[c] = best or min(self.cells, key=lambda q: (q[0] - c[0]) ** 2 + (q[1] - c[1]) ** 2)
        return self._snap[c]

    def area_at(self, p, territory=False):
        i = (self._zone if territory else self._spot).get(self.snap(p))
        return None if i is None else self.areas[i]

    def zone(self, p, side):
        """own pit, enemy pit, stand, own base, enemy base, backside or push side, for a player of `side` (R-306)."""
        a = self.area_at(p, True)
        if a:
            if a["type"] == "Flag stand area": return "stand"
            return ("own " if a["side"] == side else "enemy ") + a["type"].lower()
        if self.half_line: return "backside" if self.field_side(p) == side else "push side"      # the halves of `place`: the stand line where the hall has one (R-1243)
        c = self.snap(p); other = "B" if side == "A" else "A"
        return "backside" if self.to(self.lord[side]).get(c, 1e9) <= self.to(self.lord[other]).get(c, 1e9) else "push side"

    @staticmethod
    def _samples(pts):
        """A drawn route as points every 50 or so along it, its first point included."""
        S = [tuple(pts[0])]
        for u, v in zip(pts, pts[1:]):
            n = max(int(math.dist(u, v) // 50), 1)
            S += [(u[0] + (v[0] - u[0]) * i / n, u[1] + (v[1] - u[1]) * i / n) for i in range(1, n + 1)]
        return S

    def place(self, p, engaged=None):
        """A point in Denning's words (his golden notes): (kind, side). kind is pit, stand, front footies, back
        footies, greater stand, front door, back door, base or field; side is whose ground it is (None at the stand).
        Footies are named only where that side's footmen are engaged (R-307; `engaged` = {side: bool}, None = not
        known, then their reach alone decides). A door is the drawn door route, inside the base and out to where the
        greater stand area begins ("in front of their front door")."""
        from common import DOOR_R, DOOR_CLEAR, GREATER_STAND_WALK
        a = self.area_at(p, True)
        if a and a["type"] == "Pit": return "pit", a["side"]
        if a and a["type"] == "Flag stand area": return "stand", None
        r = self.reach()
        if r:
            for s in "AB":
                if engaged is not None and not engaged.get(s): continue
                for k in ("front", "back"):
                    if any(math.dist(p, f) <= r for f in self.footies[s][k]): return k + " footies", s
        c = self.snap(p)
        if (c in self.greater) if self.greater else (self.to(self.stand).get(c, 1e9) <= GREATER_STAND_WALK): return "greater stand", None
        best, near = None, {}
        for s in "AB":
            for k in ("front", "back"):
                for pts in self.door_routes[s][k]:
                    dd = min(_seg_dist(p, u, v) for u, v in zip(pts, pts[1:]))
                    near[(s, k)] = min(dd, near.get((s, k), 1e9))
                    if dd <= DOOR_R and (best is None or dd < best[0]): best = (dd, k + " door", s, k)
        if best:      # where a side's two drawn doors still run together (less than DOOR_CLEAR between them) it is the front door, which the back door's route leaves from
            other = near.get((best[2], "back" if best[3] == "front" else "front"), 1e9)
            return (best[1] if other - best[0] >= DOOR_CLEAR else "front door"), best[2]
        if a and a["type"] == "Base": return "base", a["side"]
        return "field", self.field_side(p)

    def spot(self, p):
        """The smallest labelled area of any type at the point, in words ("Choke point", "Bridge", "Lava", a name)."""
        a = self.area_at(p)
        return None if not a else (a["name"] or a["type"])

    # ---- walked distance
    def _field(self, start, graph):
        s = self.snap(start); dist = {s: 0.0}; pq = [(0.0, s)]
        while pq:
            d, c = heapq.heappop(pq)
            if d > dist[c]: continue
            for n in graph.get(c, ()):                                # a teleporter: no length
                if d < dist.get(n, 1e18): dist[n] = d; heapq.heappush(pq, (d, n))
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    if not dx and not dy: continue
                    n = (c[0] + dx, c[1] + dy)
                    if n not in self.cells: continue
                    nd = d + CELL * (1.4142 if dx and dy else 1)
                    if nd < dist.get(n, 1e18): dist[n] = nd; heapq.heappush(pq, (nd, n))
        return dist

    def to(self, point):
        """Walked distance from every cell to `point` (teleporters taken in their own direction)."""
        k = ("to", self.snap(point))
        if k not in self._fields: self._fields[k] = self._field(point, self._back)
        return self._fields[k]

    def frm(self, point):
        """Walked distance from `point` to every cell."""
        k = ("from", self.snap(point))
        if k not in self._fields: self._fields[k] = self._field(point, self._fwd)
        return self._fields[k]

    def _graph(self):
        """The cells as a graph for scipy (round 6, item 2b): the 8-direction steps of `_field` and each teleporter hop of no length in its own
        direction. Built once a hall."""
        if getattr(self, "_g", None) is None:
            import numpy as np
            from scipy.sparse import csr_matrix
            ix = {c: i for i, c in enumerate(sorted(self.cells))}
            r, k, w = [], [], []
            for c, i in ix.items():
                for dx in (-1, 0, 1):
                    for dy in (-1, 0, 1):
                        if not dx and not dy: continue
                        j = ix.get((c[0] + dx, c[1] + dy))
                        if j is not None: r.append(i); k.append(j); w.append(CELL * (1.4142 if dx and dy else 1))
            for a, b in self.hops: r.append(ix[a]); k.append(ix[b]); w.append(0.0)      # an explicit nought is an edge to scipy's csgraph
            G = csr_matrix((np.array(w), (np.array(r), np.array(k))), shape=(len(ix), len(ix)))
            self._g = (ix, G, G.T.tocsr())
        return self._g

    def _field_many(self, starts, back):
        from scipy.sparse.csgraph import dijkstra
        ix, G, GT = self._graph()
        src = sorted({ix[self.snap(p)] for p in starts})
        return _Field(ix, dijkstra(GT if back else G, directed=True, indices=src, min_only=True))

    def to_any(self, points):
        """Walked distance from every cell to the nearest of `points` (teleporters in their own direction): `walk(cell, q)` least over q, as a
        field with `.get(cell)` (None where it cannot be walked). Not kept."""
        return self._field_many(points, True)

    def frm_any(self, points):
        """Walked distance from the nearest of `points` to every cell: `walk(q, cell)` least over q. Not kept."""
        return self._field_many(points, False)

    def walk(self, p, q):
        """Walked distance from p to q; None when q cannot be reached."""
        v = self.to(q).get(self.snap(p))          # fields are kept by their target: the anchors are few, the players many
        return None if v is None else round(v)

    def past_turnoff(self, p, side):
        """Is there no turn-off to mid left ahead of a player walking at the base of `side`? Read from the walk alone.
        On the rest of his way to that base's nearest door, the walk to the flag stand reaches a low point and rises
        again where a way off to mid leaves it (a collapse route coming in outside a back door): until he is past
        that point he could still turn there for mid, his main team, a flag or the front door. Past it, or on a way
        with no such point (the stand is nearest at the door itself: a back path with no way off, or the front
        lane beyond the stand), every step takes him to the door and to nothing else (Denning, 2026-11-21, of a
        defence that goes out after the split it defended: "when they cross the 'alternative' path, we know there is
        nothing else they could be doing by running that way so we know it's now an offensive split"; Men v hold
        10:36, the most forward of Men's five passes hold's collapse route outside its back door). A rise of two
        cells or less is the grid, not a way off."""
        c = self.snap(p); k = (side, c)
        if k not in self._past:
            doors = [q for g in ("front", "back") for q in self.doors[side][g]]
            v = True
            if doors:
                F, S = self.to(min(doors, key=lambda q: self.to(q).get(c, 1e18))), self.to(self.stand)
                cur, walk = c, [S.get(c)]
                while F.get(cur, 0) > CELL:
                    nb = min(((cur[0] + dx, cur[1] + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx or dy) and (cur[0] + dx, cur[1] + dy) in F), key=lambda q: F[q], default=None)
                    if nb is None or F[nb] >= F[cur]: break
                    cur = nb; walk.append(S.get(cur))
                if None not in walk and len(walk) > 1:
                    low = min(walk[1:])
                    v = not (low < walk[0] - 2 * CELL and walk[-1] > low + 2 * CELL)      # a low point ahead of him, with the way rising again beyond it before the door
            self._past[k] = v
        return self._past[k]

    # ---- routes and map numbers
    def _routes(self):
        ends = self.tele_ends(); out = []
        for l in self.labels:
            if l["kind"] != "route" or l["type"].startswith("Teleporter") or len(l["pts"]) < 2: continue
            pts = [tuple(q) for q in l["pts"]]
            drawn = hop = 0.0; n = 0
            for a, b in zip(pts, pts[1:]):
                leg = math.dist(a, b); drawn += leg
                if leg >= HOP_MIN and ends and min(math.dist(a, e) for e in ends) <= HOP_END and min(math.dist(b, e) for e in ends) <= HOP_END:
                    hop += leg; n += 1
            typ = l["type"] if l["type"] != "Other" else (l.get("name") or "Other")
            # a flag run starts at its side's spawn; doors and collapse routes start inside the base (drawn outward)
            out.append({"id": l["id"], "type": typ, "side": self.side(pts[0]), "pts": pts, "drawn": round(drawn),
                        "walked": round(drawn - hop), "hops": n})
        return out

    def route_followed(self, track, typ, side, within=600):
        """Which labelled route of a type a walked track followed: the one whose line the track stayed nearest
        (mean distance of the track's points to the route), None when no route is within `within` on average."""
        best = None
        for r in self.routes:
            if r["type"] != typ or r["side"] != side: continue
            dd = [min(_seg_dist(p, a, b) for a, b in zip(r["pts"], r["pts"][1:])) for p in track]
            if dd:
                v = sum(dd) / len(dd)
                if v <= within and (best is None or v < best[0]): best = (v, r)
        return best[1] if best else None

    def numbers(self):
        """The hall in numbers, for pooling halls by their features (R-302). Averages of the two sides."""
        avg = lambda xs: (round(sum(xs) / len(xs)) if xs else None)
        both = [s for s in "AB"]
        w = lambda p, q: self.walk(p, q) if p and q else None
        ok = lambda xs: [x for x in xs if x is not None]
        rt = lambda typ: ok([min((r["walked"] for r in self.routes if r["type"] == typ and r["side"] == s), default=None) for s in both])
        n = {"flag_run": avg(ok([w(self.spawn.get(s), self.stand) for s in both])),
             "pit_to_stand": avg(ok([w(self.lord[s], self.stand) for s in both])),
             "bases_apart": avg(ok([w(self.res.get("A"), self.res.get("B")), w(self.res.get("B"), self.res.get("A"))])),
             "way_home": avg(ok([w(self.stand, self.lord[s]) for s in both])),
             "front_door": avg(rt("Front door")), "back_door": avg(rt("Back door")),
             "footmen": avg([len(self.footmen[s]) for s in both]), "teleporters": len(self.hops),
             "flag_routes": max(sum(1 for r in self.routes if r["type"] == "Flag run" and r["side"] == s) for s in both)}
        return n

    # ---- footmen
    def reach(self):
        global _REACH
        if _REACH is None:
            try: _REACH = json.load(open(REACH_FILE))
            except (OSError, ValueError): _REACH = {}
        h = (_REACH.get("halls") or {}).get(self.id) or {}
        return h.get("reach") if h.get("hits", 0) >= REACH_MIN_HITS else _REACH.get("pooled")

    def archer_posts(self, side):
        """{the game's own number of an archer: the labelled post he stands at, or None for an archer with no label} for this side (`measure_posts`).
        A post is kept as its point, and read as the Archer label nearest it, so a label moved on the map keeps its archer."""
        global _POSTS
        if _POSTS is None: _POSTS = json.load(open(POSTS_FILE))["halls"]
        L = self.npc[side]["Archer"]
        return {int(n): (min(L, key=lambda q: math.dist(q, x["post"])) if x["post"] and L else None) for n, x in ((_POSTS.get(self.id) or {}).get(side) or {}).items()}

    def bridge_post(self, side):
        """The labelled post of the archer by the bridge: the Archer label of this side nearest a labelled Bridge area, or None without one. On Isle of
        Solitude he is the third archer of the pit's count (R-140, R-435; `state.MapGeo._by_labels`)."""
        B = [l["pts"] for l in self.labels if l["kind"] == "area" and l["type"] == "Bridge"]
        return min(self.npc[side]["Archer"], key=lambda p: min(_seg_dist(p, u, v) for q in B for u, v in zip(q, q[1:] + q[:1])), default=None) if B else None

    def at_footmen(self, pts, side):
        """The share of these points within the footmen's reach of a labelled Footman of `side`; None on a hall
        without footmen (R-311) or before the reach is measured."""
        F, r = self.footmen[side], self.reach()
        if not F or not r or not pts: return None
        return sum(1 for p in pts if min(math.dist(p, f) for f in F) <= r) / len(pts)


_REACH = None
_POSTS = None


class _Field:
    """A walked-distance field over a hall's cells (`Hall.to_any`, `Hall.frm_any`): `.get(cell)` as a dict's, None where it cannot be walked."""
    def __init__(self, ix, dist): self.ix, self.dist = ix, dist
    def get(self, c, default=None):
        i = self.ix.get(c)
        if i is None: return default
        v = float(self.dist[i])
        return default if v == float("inf") else v


def _seg_dist(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; L = dx * dx + dy * dy or 1
    t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L))
    return math.dist(p, (a[0] + t * dx, a[1] + t * dy))


def hall_ids():
    return sorted(f[:-5] for f in os.listdir(os.path.join(MAPS, "labels")) if f.endswith(".json"))


def measure_reach(write=False):
    """How far from Denning's Footman labels players stand when a footman hits them, per hall, from every stored
    replay. The reach is the distance covering REACH_PCT of those hits."""
    import gzip, subprocess
    idx = json.loads(subprocess.check_output(["git", "-C", REPO, "show", "origin/replays:index.json"]))["matches"]
    from replaylib import Match
    hits = collections.defaultdict(list)
    for rid, info in idx.items():
        raw = subprocess.run(["git", "-C", REPO, "cat-file", "-p", "origin/replays:" + info["file"]], capture_output=True).stdout
        try: m = Match(json.loads(gzip.decompress(raw)))
        except Exception: continue
        h = Hall.get(m.o["meta"].get("map_id"))
        if not h or not (h.footmen["A"] or h.footmen["B"]): continue
        sides = h.team_sides(m.base)
        for r in m.o["ev"]:
            if r[1] != "dm" or not isinstance(r[2], int) or r[2] >= len(m.A) or m.A[r[2]].get("npc") != "footman" or r[3] not in m.PL: continue
            s = m.snap(r[3], r[0]); F = h.footmen.get(sides.get(m.A[r[2]].get("team")))
            if s and F: hits[h.id].append(min(math.dist((s["x"], s["y"]), f) for f in F))
    q = lambda xs: round(sorted(xs)[min(int(len(xs) * REACH_PCT), len(xs) - 1)]) if xs else None
    allh = [x for v in hits.values() for x in v]
    out = {"about": f"Distance from a labelled Footman within which {round(REACH_PCT * 100)}% of footman hits on players land, per hall "
                    "(hallmap.py reach). A team is at its footmen inside this distance while a footman is alive (R-307).",
           "pct": REACH_PCT, "pooled": q(allh),
           "halls": {k: {"map": Hall.get(k).name, "hits": len(v), "reach": q(v), "median": round(sorted(v)[len(v) // 2])}
                     for k, v in sorted(hits.items())}}
    if write: json.dump(out, open(REACH_FILE, "w"), indent=1)
    return out


def npc_number(agent):
    """The game's own number of an NPC (the replay's key "session_001:93" is agent 93): the same NPC in every match on a hall."""
    return int(agent["k"].split(":")[-1])


def measure_posts(write=False):
    """Which archer stands at which labelled post, per hall and side, from every replay that counts. The game numbers a hall's NPCs the same way in every
    match, so an archer's number is his post, and one match's few hits on him need not say where he stands. Each number's distance to each Archer label is
    read from where his attackers stood (the middle of a match's hits, then the middle of the matches), and the numbers are paired with the labels one to
    one at the least distance in all. A number left over has no label on the hall (a seventh archer each side on Imperial Isle): kept with no post."""
    import statistics
    from scipy.optimize import linear_sum_assignment
    from common import replay_ids
    from replaylib import Match
    from state import MapGeo
    import hallmap; hallmap._POSTS = {}                  # measured from nothing: the posts of an earlier measurement are not read
    seen = collections.defaultdict(lambda: collections.defaultdict(list))
    for rid in replay_ids():
        m = Match.from_branch(rid); g = MapGeo(m); h = Hall.get(g.map_id)
        sides = h.team_sides(g.base) if h else {}
        for a, v in g.npcs.items():
            if isinstance(a, int) and v["kind"] == "archer" and v["hits"] and sides.get(v["team"]): seen[h.id, sides[v["team"]]][npc_number(m.A[a])].append(v["hits"])
    halls = {}
    for (k, side), by in sorted(seen.items()):
        L, ns = Hall.get(k).npc[side]["Archer"], sorted(by)
        if not L: continue
        D = [[statistics.median(statistics.median(math.dist(q, p) for q in H) for H in by[n]) for p in L] for n in ns]
        pair = dict(zip(*(x.tolist() for x in linear_sum_assignment(D))))
        x = halls.setdefault(k, {"map": Hall.get(k).name})
        x[side] = {str(n): {"post": [round(z) for z in L[pair[i]]] if i in pair else None, "matches": len(by[n]), "from": round(D[i][pair[i]]) if i in pair else None} for i, n in enumerate(ns)}
    out = {"about": "The labelled post of each archer by the game's own number of him, the same in every match on a hall (hallmap.py posts). matches: how many he was hit in; "
                    "from: how far from the post his attackers stood, the middle of the matches. post null: an archer seen who has no label on the hall.", "halls": halls}
    if write: json.dump(out, open(POSTS_FILE, "w"), indent=1)
    return out


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "numbers"
    if cmd == "reach":
        print(json.dumps(measure_reach("--write" in sys.argv), indent=1))
    if cmd == "posts":
        print(json.dumps(measure_posts("--write" in sys.argv), indent=1))
    for k in hall_ids() if cmd in ("numbers", "routes") else []:
        h = Hall.get(k)
        if not h: print(k, "not readable"); continue
        if cmd == "numbers":
            sl = {"flag_run": round(sum(math.dist(h.spawn[s], h.stand) for s in "AB" if s in h.spawn) / max(len(h.spawn), 1)),
                  "pit_to_stand": round(sum(math.dist(h.lord[s], h.stand) for s in "AB") / 2),
                  "bases_apart": round(math.dist(h.res["A"], h.res["B"])) if len(h.res) == 2 else None}
            n = h.numbers()
            print(f"{h.name} ({k}): " + ", ".join(f"{a} {sl[a]} -> {n[a]}" for a in sl) + " | "
                  + ", ".join(f"{a} {n[a]}" for a in n if a not in sl) + f" | areas {len(h.areas)}, cells {len(h.cells)}")
        else:
            for r in h.routes:
                g = h.walk(r["pts"][0], r["pts"][-1])
                print(f"{h.name}: {r['type']} ({r['side']}) drawn {r['drawn']}, walked {r['walked']}, hops {r['hops']}, grid shortest {g}")
