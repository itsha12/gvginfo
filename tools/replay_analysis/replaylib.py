"""Helpers for analyzing one trimmed replay (format gvginfo.replay.v1, see tools/gvgreport/replay_trim.mjs).

Usage:
    from replaylib import Match
    m = Match.load("path/to/<report id>.json.gz")      # or Match.from_branch("<report id>") inside the repo
    m.f(t)            # tenths of a second -> "m:ss"
    m.snap(a, t)      # position, hp, state, weapon set of agent a at time t
    m.role(a)         # "RACK Prot", "MBP Hammer A", ... (build-based role name, see role_names)
    m.extras()        # what the trim leaves out, from the file beside the replay (extras.py): gvg.report's flag objects, Lord record, energy ...
Run report.py for the standard review tables. Terms follow knowledge/tactics.md (base, backside, push side, pit, ...).
"""
import bisect, collections, gzip, json, math, os, statistics, subprocess
from common import PROT_SKILLS, RUN_SKILLS, FIGHT_RANGE, STAND_R, BASE_R, RETURN_R


class Match:
    def __init__(self, o, src=None):
        from integrity import repair
        self.o = o
        self._src, self._x = src, None                        # where the replay was read from, for the file beside it (extras.py); set first: the carries read it
        if "integrity" not in o: repair(o)      # length, unobserved Lord damage (integrity.py)
        self.A = o["agents"]
        self.TR = o["tracks"]
        self.SK = {int(k): v for k, v in o["skills"].items()}
        self.tag = {t["id"]: t["tag"] for t in o["meta"]["teams"]}
        self.PL = [i for i, a in enumerate(self.A) if a.get("player")]
        self.inferred_caps = self._fix_flags()
        self.stand, self.base = self._geometry()
        if not self.stand or not any(self.stand):      # no located stand: the map's measured one (benchmarks.py spawns)
            from state import _spawn_table
            tab = (_spawn_table().get(self.o["meta"].get("map")) or {}).get("stand")
            if tab: self.stand = (float(tab[0]), float(tab[1]))
        self.carries = self._carries()                        # after the stand: a carry closed by his team's capture asks whether he stood at it
        self.roles = self._role_names()
        self._res = None                                      # the base res against the stored clock (R-907; `res_clock`)

    @classmethod
    def load(cls, path):
        op = gzip.open if path.endswith(".gz") else open
        with op(path, "rt") as fh:
            return cls(json.load(fh), ("path", path))

    def extras(self):
        """What the trim leaves out (extras.py), read once. A match with no file beside it stops here (R-460)."""
        if self._x is None:
            from extras import Extras, ExtrasMissing
            if self._src is None: raise ExtrasMissing("extras: this match was not read from a stored replay, so the file beside it is not known")
            self._x = Extras.load(self._src[1]) if self._src[0] == "path" else Extras.from_branch(self._src[1], self._src[2], self._src[3])
        return self._x

    def energy(self):
        """Energy (energy.py; R-664 to R-689): gvg.report's estimate on the double high scale, read once. `ok` False where the match has none."""
        if getattr(self, "_en", None) is None:
            from energy import Energy
            self._en = Energy(self)
        return self._en

    def degen(self):
        """Degen as damage (degen.py; R-638, R-649): gvg.report's totals laid over the seconds the replay shows them, read once."""
        if getattr(self, "_dg", None) is None:
            from degen import Degen
            self._dg = Degen(self)
        return self._dg

    @classmethod
    def from_branch(cls, report_id, repo=None):
        repo = repo or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        idx = json.loads(subprocess.check_output(["git", "-C", repo, "show", "origin/replays:index.json"]))
        raw = subprocess.check_output(["git", "-C", repo, "show", "origin/replays:" + idx["matches"][report_id]["file"]])
        return cls(json.loads(gzip.decompress(raw)), ("branch", report_id, repo, idx["matches"][report_id]))

    # ---- the base res against the stored clock (R-907, round 2's step 12)
    def res_clock(self):
        """{off, kind, n, phase, away}: the seconds this match's base res lies off the two-minute mark of its stored clock, from its own base res
        (`execution.res_offset`). Read once a match."""
        if self._res is None:
            import execution
            self._res = execution.res_offset(self)
        return self._res

    @property
    def res_off(self): return self.res_clock()["off"]

    # ---- basics
    def team(self, a): return self.A[a].get("team") if isinstance(a, int) and a < len(self.A) else None
    def nm(self, a): return self.A[a]["n"] if isinstance(a, int) and a < len(self.A) else "?"
    def sk(self, s): return self.SK.get(s, str(s))
    @staticmethod
    def f(t): return f"{'-' if t < 0 else ''}{int(abs(t) // 600)}:{int(abs(t) / 10 % 60):02d}"

    def snap(self, a, t):
        T = self.TR.get(str(a))
        if not T: return None
        i = bisect.bisect_left(T["t"], t); i = min(max(i, 0), len(T["t"]) - 1)
        if i > 0 and abs(T["t"][i - 1] - t) < abs(T["t"][i] - t): i -= 1
        if abs(T["t"][i] - t) > 20: return None
        return dict(x=T["x"][i], y=T["y"][i], hp=T["hp"][i], st=T["st"][i], w=T["w"][i] if "w" in T else -1, sk=T["sk"][i])

    @staticmethod
    def alive(s): return s is not None and s["st"] != "d" and s["hp"] > 0

    def dist(self, a, b, t):
        s1, s2 = self.snap(a, t), self.snap(b, t)
        return math.dist((s1["x"], s1["y"]), (s2["x"], s2["y"])) if s1 and s2 else None

    # ---- flag and map
    def _fix_flags(self):
        """gvg.report sometimes records a capture without the capturing player. A team can't capture a stand it already
        holds, so the capture belongs to the team not holding it; its open carry (the one nearest the stand) is the
        capturer. Rewrites o["flags"] in memory so every layer sees the same events. Returns the times fixed."""
        fixed, holder, open_c = [], None, {}
        out = []
        for ev in self.o.get("flags", []):
            t, typ, a = ev[0], ev[1], ev[2]
            if typ == "flag_picked_up" and self.team(a): open_c[a] = t
            elif typ == "flag_dropped": open_c.pop(a, None)
            elif typ == "flagstand_captured":
                if not self.team(a) and holder:
                    def gap(b):
                        s = self.snap(b, t)
                        return math.dist((s["x"], s["y"]), self._stand_guess()) if s else 1e9
                    cand = [b for b in open_c if self.team(b) == 3 - holder]
                    if cand: a = min(cand, key=gap); ev = [t, typ, a] + list(ev[3:]); fixed.append(t)
                    else:      # no carry open: a player of that team whose flag was recorded dropped in the last 15 s, standing on the stand, capped it (the drop was the capture)
                        i = next((i for i in range(len(out) - 1, -1, -1) if out[i][1] == "flag_dropped" and self.team(out[i][2]) == 3 - holder), None)
                        if i is not None and t - out[i][0] <= 150 and gap(out[i][2]) < 600 and not any(e[1] == "flag_picked_up" and self.team(e[2]) == 3 - holder for e in out[i + 1:]):
                            a = out[i][2]; ev = [t, typ, a] + list(ev[3:]); fixed.append(t); del out[i]
                if self.team(a):
                    holder = self.team(a); open_c.pop(a, None)
            out.append(ev)
        self.o["flags"] = out
        return fixed

    def _stand_guess(self):
        caps = [self.snap(a, t) for t, typ, a in self.o.get("flags", []) if typ == "flagstand_captured" and self.team(a)]
        caps = [c for c in caps if c]
        return (statistics.median(c["x"] for c in caps), statistics.median(c["y"] for c in caps)) if caps else (0, 0)

    def _carries(self):
        """Every carry of a flag: {s, e, a, how} (tenths of a second), from gvg.report's flag events, with the holes of that record mended (round 10,
        item 9; ENGINE_NOTES 8). Each player's pickups and closes are joined as the record has them:
          how "flag_dropped", "flagstand_captured"  the observer's own close of the carry.
        A second pickup on a player with no close between, he alive throughout and nobody of his team taking it up between, is the same carry
        (he put it down and took it again, or the observer said it twice). A pickup the record never closes (none of his own before the match
        ends, or a later pickup of his with a team mate's pickup or his death between) is closed by the next thing the replay shows:
          how "unseen put-down"   the first of gvg.report's flag objects after the pickup lying where he stood (within RETURN_R): the put-down
                                  the observer did not record as an event;
          how "unseen death"      else the second he is seen dead (a carried flag falls with its carrier);
          how "unseen hand-on"    else the next event of his team's flag by a team mate (a pickup, put-down or capture: it had left his hands);
          how "unseen capture"    and never past his team's next capture (`objectives.flagstand_captures`, which holds every capture by team, also those the
                                  observer named no player for): a team has one flag (R-339), and once it is capped he no longer holds it. "unseen capture"
                                  where he stands at the stand that second, else "unseen hand-on";
        a later pickup of his that had been joined to a carry so closed is a carry of its own: he took the flag up again, or it is the next flag;
          how "in hand at the end" else the match's last second.
        A put-down or capture with no open pickup of his is a pickup the observer missed: that carry stays missing (nothing is guessed,
        R-460) and the event is counted in `flag_holes`. Flag objects are read for a match read from a stored replay (`load`,
        `from_branch`), whose file beside it must be there (R-460); for one built from its record alone they cannot be, and `flag_holes`
        says so."""
        out, holes, op, lastp = [], [], {}, {}
        objs = [(o[0] * 10, o[3]) for o in self.extras().flag_objects] if self._src is not None else None
        if objs is None: holes.append(dict(t=None, a=None, kind="flag objects not read (no stored replay): an open carry is closed by his death, a team mate's event or the end"))
        ev = [(t, typ, a) for t, typ, a in self.o.get("flags", []) if typ in ("flag_picked_up", "flag_dropped", "flagstand_captured")]
        caps = [(c["t"], {"party_one": 1, "party_two": 2}[c["party"]]) for c in (self.o.get("objectives") or {}).get("flagstand_captures") or [] if c.get("t") is not None]
        end = max([int(t) for t, _, _ in ev] + [int(self.TR[str(a)]["t"][-1]) for a in self.PL if (self.TR.get(str(a)) or {}).get("t")], default=0)

        def died(a, s, e):
            """The first whole second after s and before e at which he is seen dead."""
            return next((u for u in range(int(s) + 10, int(e), 10) if (q := self.snap(a, u)) is not None and not self.alive(q)), None)

        def unseen(a, s, upto):
            """Close an open carry of a, picked up at s, that none of his events closes, by second `upto` at the latest."""
            nxt = next((t for t, typ, b in ev if s < t <= upto and b != a and self.team(b) == self.team(a)), None)      # a team mate's next event of the flag
            cap = next((t for t, tm in caps if tm == self.team(a) and s < t <= upto), None)                              # his team's next capture
            if cap is not None and nxt is not None and nxt < cap: cap = None
            bound = cap if cap is not None else nxt if nxt is not None else upto
            for t, pos in objs or ():
                if s < t < bound and (q := self.snap(a, t)) is not None and math.dist((q["x"], q["y"]), pos) < RETURN_R:
                    return dict(s=s, e=t, a=a, how="unseen put-down")
            if (u := died(a, s, bound)) is not None: return dict(s=s, e=u, a=a, how="unseen death")
            if cap is not None: return dict(s=s, e=cap, a=a, how="unseen capture" if (q := self.snap(a, cap)) is not None and math.dist((q["x"], q["y"]), self.stand) < STAND_R else "unseen hand-on")
            if nxt is not None: return dict(s=s, e=nxt, a=a, how="unseen hand-on")
            return dict(s=s, e=upto, a=a, how="in hand at the end")

        def close(a, picks, upto):
            """An open carry of a that none of his events closes, with every pickup joined to it: closed by what the replay shows, and his next pickup after
            that close begins the next carry (BcS v MBP: the 8 Monk puts it down at 14:28, takes it again at 15:29 and puts it down at 15:51)."""
            while picks:
                out.append(c := unseen(a, picks[0], upto))
                picks = [p for p in picks if p > c["e"]]

        for t, typ, a in ev:
            if typ == "flag_picked_up":
                if a in op:
                    if lastp.get(self.team(a)) == a and all(self.alive(self.snap(a, u)) for u in range(int(op[a][0]), int(t) + 1, 10)): op[a].append(t); continue      # the same carry
                    close(a, op[a], t)                         # his earlier pickup, never closed: a team mate took it up between, or he died
                op[a] = [t]; lastp[self.team(a)] = a
            elif a in op:
                out.append(dict(s=op.pop(a)[0], e=t, a=a, how=typ))
            else:
                holes.append(dict(t=t, a=a, kind="missed pickup: a " + ("capture" if typ == "flagstand_captured" else "put-down") + " with no open pickup of his"))
        for a, picks in op.items(): close(a, picks, end)
        self.flag_holes = holes
        return out

    def carrier_at(self, t): return [c["a"] for c in self.carries if c["s"] <= t <= c["e"]]

    def _geometry(self):
        caps = [self.snap(a, t) for t, typ, a in self.o.get("flags", []) if typ == "flagstand_captured"]
        caps = [c for c in caps if c]
        stand = (statistics.median(c["x"] for c in caps), statistics.median(c["y"] for c in caps)) if caps else (0, 0)
        base = {}
        for tm in (1, 2):    # each team spawns at its base (res shrine): median of its players' first positions
            pts = [(self.TR[str(a)]["x"][0], self.TR[str(a)]["y"][0]) for a in self.PL if self.team(a) == tm and str(a) in self.TR]
            if pts: base[tm] = (statistics.median(p[0] for p in pts), statistics.median(p[1] for p in pts))
        return stand, base

    def loc(self, a, t):
        """stand, base, enemy base, backside (nearer own base) or push (nearer enemy base)"""
        s = self.snap(a, t); p = (s["x"], s["y"]); tm = self.team(a)
        if math.dist(p, self.stand) < STAND_R: return "stand"
        if tm in self.base and math.dist(p, self.base[tm]) < BASE_R: return "base"
        if (3 - tm) in self.base and math.dist(p, self.base[3 - tm]) < BASE_R: return "enemy base"
        if tm in self.base and (3 - tm) in self.base:
            return "backside" if math.dist(p, self.base[tm]) < math.dist(p, self.base[3 - tm]) else "push"
        return "field"

    def groups(self, tm, t):
        live = [a for a in self.PL if self.team(a) == tm and self.alive(self.snap(a, t))]
        gs = []
        for a in live:
            hit = [g for g in gs if any((self.dist(a, b, t) or 1e9) < FIGHT_RANGE for b in g)]
            gs = [g for g in gs if g not in hit] + [[a] + [x for g in hit for x in g]]
        return sorted(gs, key=len, reverse=True)

    # ---- roles (Denning's naming: prot, 7 monk, 8 monk, Mes/A, stand mes, hammer, AoB derv, ...)
    def _role_names(self):
        names = {}
        for tm in (1, 2):
            ps = [a for a in self.PL if self.team(a) == tm]
            runs = collections.Counter(c["a"] for c in self.carries if c["e"] > 0)
            mes = [a for a in ps if self.A[a].get("p") == "Mesmer"]
            mesa = None
            if mes:   # Mes/A: the mesmer with a running skill, else the one who carried most
                withrun = [a for a in mes if RUN_SKILLS & {self.sk(b) for b in self.A[a].get("bar", []) if b}]
                mesa = (withrun or sorted(mes, key=lambda a: -runs[a]))[0] if len(mes) > 1 or withrun else None
            hammers = []
            for a in ps:
                p, sl = self.A[a].get("p"), self.A[a].get("slot")
                bar = {self.sk(b) for b in self.A[a].get("bar", []) if b}
                if p == "Monk":
                    r = {6: "Prot", 7: "7 Monk", 8: "8 Monk"}.get(sl, f"Monk {sl}")
                    if "Word of Censure" in bar: r += " (WoC)"     # smite monks in a WoC spike
                    if {"Siphon Speed", "Caltrops", "Mantis Touch"} & bar and sl == 6 and "Word of Censure" in bar: r = "Snare (WoC)"
                elif p == "Mesmer": r = "Mes/A" if a == mesa else ("Stand Mes" if len(mes) > 1 else "Mesmer")
                elif p == "Warrior" and "Hammer Bash" in bar: r = "Hammer"; hammers.append(a)
                elif p == "Dervish" and "Avatar of Balthazar" in bar: r = "AoB Derv"
                elif p == "Elementalist":   # by attunement: Air Ele, Fire Ele, Earth Ele, Water Ele
                    el = [e for e in ("Air", "Fire", "Earth", "Water") if f"{e} Attunement" in bar]
                    r = (el[0] + " Ele") if el else "Ele"
                elif p == "Ritualist" and self.A[a].get("s") == "Paragon": r = "Rit/Para"
                else: r = p or "?"
                names[a] = r
            # number duplicates within a team (e.g. three Air Eles -> Air Ele 1, 2, 3)
            cnt = collections.Counter(names[a] for a in ps)
            seen = collections.Counter()
            for a in sorted(ps, key=lambda a: self.A[a].get("slot") or 0):
                if cnt[names[a]] > 1 and not names[a].startswith(("Monk ", "Hammer")):
                    seen[names[a]] += 1; names[a] = f"{names[a]} {seen[names[a]]}"
            if len(hammers) > 1:      # Hammer A, Hammer B, and on by party slot: a third stopped the match (Apes v hdm 2e2e0505, three on Apes; found at round 1's Train batch)
                for i, a in enumerate(sorted(hammers, key=lambda a: self.A[a].get("slot") or 0)): names[a] = "Hammer " + "ABCDEFGH"[i]
        return names

    def role(self, a):
        if isinstance(a, int) and a < len(self.A) and self.A[a].get("player"):
            return f"{self.tag[self.team(a)]} {self.roles.get(a, '?')}"
        return self.nm(a)

    def builds(self):
        out = {}
        for a in sorted(self.PL, key=lambda a: (self.team(a), self.A[a].get("slot") or 0)):
            out.setdefault(self.tag[self.team(a)], []).append(
                (self.roles[a], f"{self.A[a].get('p')}/{self.A[a].get('s')}", [self.sk(b) for b in self.A[a].get("bar", []) if b]))
        return out
