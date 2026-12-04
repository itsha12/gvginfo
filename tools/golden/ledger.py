"""The ledger by cause (job 2 of the price call, docs/fable/price-call-1.md Part 1, 3; R-1002, R-1003, R-1009; the five calls the call left open were
decided by Fable Analysis 3, 4 December 2026). Read by coverage.py (`--ledger`). It reads the plays file, the series with its parts (job 1,
`model.price_parts`) and the calibration the series was written under, and nothing else.

The steady price: at each reading, the middle value of the seven readings centred on it (15 s each side; at a match's first and last 15 s, of as many as
there are on both sides). A dip undone within 15 s is gone; a real step stays at its own second. Used for the ledger and the shown curve only: the verdict
windows keep the price as it is (R-1009).

A swing: a run of the steady price in one direction of SWING_MIN points or more. A pause of up to PAUSE_S s in which the price goes no further, flat or
back, is allowed: a new furthest point within it carries the run on, and the swing runs from its start to that furthest point. Smaller runs are drift,
summed over each play window and each stretch outside any play.

Its causes: each 5 s step of the price is shared among the seven parts (each team's parts in log odds, through the calibration at the step's earlier
minute, mirrored, to win points; the calibration's change with the minute to the clock and strength); a step's shares add up to its move. A swing's
shares are its steps' shares from the reading its steady start is taken from to the one its steady end is taken from (the middle value is one of the
seven readings, so those two readings' move is the swing), scaled by the little the parts' price differs from the series: they add up to the swing. A
group whose share runs against the swing is listed as against. A swing whose raw move between those readings is against it cannot be shared out: it is
unfiled under that name, and more than MAX_UNSHARED of all swing points stops the run (R-460).

Filing, by team (each team's side adds up to that team's own move, the other's mirrored): a share goes on each team's side to that team's covering plays
that concern its cause (the narrow map of measurement 6), divided equally among them; a team with none has it filed under the other team's plays, named
as theirs; with neither, it is unfiled, named by its cause. A step's share goes to the plays covering the step's middle. The kills share of a swing goes
by the events that moved it the swing's way, in equal parts: each death of the team the swing goes against, and each return of the gaining team (a base
res or a raise). A death goes to the covering plays that name the dead player; with none, it was at the main fight (numbers, the base res, the main team
while a split is out); on the other team's side, to that team's plays of the same fight. A return goes to the plays its player died in, even if their
window has ended. Deaths of the gaining team take no share (listed with the swing). A kills share with no such event is filed step by step to the plays
that concern kills, else unfiled as "health and death penalty". The clock and strength is concerned by no play.

Coverage: of all swing points (the shares that moved with their swing, so a swing point is counted once), the share filed under a play that concerns its
cause, on either team's side."""
import collections, hashlib, json, math

SWING_MIN = 5.0          # points: a swing (the call)
PAUSE_S = 10             # s: a pause inside a swing (the call; Q1 (b))
STEADY_N = 7             # readings: the steady price's window (R-1009)
MAX_UNSHARED = 0.01      # of all swing points: swings that could not be shared out beyond this stop the run (Fable Analysis 3)
DEATH_SLACK = 5          # s: a death this long before a swing's first reading is still the swing's (the price counts a death at its next reading)
GROUPS = ["flag", "kills", "fight", "npcs", "lord", "where", "clock"]
GROUP_LABEL = {"flag": "flag and morale", "kills": "kills, death penalty and health", "fight": "the fight", "npcs": "pit NPCs",
               "lord": "the Lord and the 28:00 tiebreak", "where": "where players stand", "clock": "the clock and strength"}
NARROW = {"flag": {"flag"}, "boost": {"flag"}, "push flagger": {"flag"}, "flagger pushed": {"flag"}, "opening": {"flag", "where"},
          "numbers": {"kills", "fight", "where"}, "base res": {"kills", "fight"}, "split": {"where", "npcs", "lord"}, "pinned": {"where", "npcs", "lord"},
          "lord": {"lord", "npcs"}}
MAIN_SIDES = {"attacker's main team", "defender's main team"}
TWIN = {"push flagger": "flagger pushed", "flagger pushed": "push flagger"}
STAGES = [(0, 300, "0:00 to 5:00"), (300, 600, "5:00 to 10:00"), (600, 900, "10:00 to 15:00"), (900, 1200, "15:00 to 20:00"),
          (1200, 1500, "20:00 to 25:00"), (1500, 10 ** 6, "25:00 to the end")]
LINK = "https://gvg.report/report/{}#map"
N_CAUSE = "{} with no play"
N_RETURN = "a return, death with no play"
N_HEALTH = "health and death penalty"
N_UNSHARED = "could not be shared out"


def mmss(t): t = int(round(t)); return f"{t // 60}:{t % 60:02d}"
def sig(x): return 1 / (1 + math.exp(-x)) if x > -700 else 0.0
def lo(p): p = min(max(p, 0.01), 99.99); return math.log(p / (100 - p))


def concerns(p, g):
    """Does the play concern the cause (the narrow map; kills: the plays of the main fight, step by step)?"""
    if g == "kills": return p["play"] in ("numbers", "base res") or (p["play"] == "split" and p.get("side") in MAIN_SIDES)
    return g in NARROW.get(p["play"], ())


class Calibration:
    """The calibration by minute (data/model/calibration.json), read as model.calibrated reads it, without its rounding. It must be the one the series
    was written under (the series' `calibration` key), or the ledger stops (R-460)."""
    def __init__(self, path, key):
        bands = json.load(open(path, encoding="utf-8"))["bands"]
        got = hashlib.sha1(json.dumps(bands, sort_keys=True).encode()).hexdigest()[:8]
        if key and got != key: raise SystemExit(f"ledger: the calibration {path} is {got}, the series was written under {key} (R-460)")
        self.bands = bands; self.mids = [b["middle"] for b in bands]

    @staticmethod
    def _interp(knots, p):
        if not knots: return p
        if p <= knots[0][0]: return knots[0][1]
        if p >= knots[-1][0]: return knots[-1][1]
        (x0, y0), (x1, y1) = next((a, b) for a, b in zip(knots, knots[1:]) if a[0] <= p <= b[0])
        return y0 + (y1 - y0) * (p - x0) / (x1 - x0) if x1 > x0 else y1

    def __call__(self, p, minute):
        b, m = self.bands, self.mids
        if not b: return p
        if minute <= m[0]: return self._interp(b[0]["knots"], p)
        if minute >= m[-1]: return self._interp(b[-1]["knots"], p)
        i = next(k for k in range(len(m) - 1) if m[k] <= minute <= m[k + 1]); f = (minute - m[i]) / (m[i + 1] - m[i])
        return self._interp(b[i]["knots"], p) * (1 - f) + self._interp(b[i + 1]["knots"], p) * f

    def L(self, z, minute): return lo(self(100 * sig(z), minute))


def steady(a):
    """The middle value of the seven readings centred on each reading (fewer, as many on each side, at the ends), and the reading it is taken from."""
    n, h = len(a), STEADY_N // 2
    val, src = [], []
    for i in range(n):
        r = min(h, i, n - 1 - i)
        idx = sorted(range(i - r, i + r + 1), key=lambda j: (a[j], abs(j - i), j))
        j = idx[r]; val.append(a[j]); src.append(j)
    return val, src


def runs(s, step):
    """The steady price cut into runs [(start, end)] of readings, each from where the price sets off to its furthest point, pauses of PAUSE_S s allowed."""
    n, out, i, pause = len(s), [], 0, PAUSE_S // step
    while i < n - 1:
        while i < n - 1 and s[i + 1] == s[i]: i += 1
        if i >= n - 1: break
        d = 1 if s[i + 1] > s[i] else -1
        e = j = i + 1
        while j < n - 1 and j - e < pause + 1:
            j += 1
            if (s[j] - s[e]) * d > 0: e = j
        out.append((i, e)); i = e
    return out


def step_shares(PA, PB, k, cal, step):
    """The step from reading k to k + 1 shared among the seven groups, in win points of the first team's chance; the shares add up to the move of the
    parts' price. Each team's move through its calibration is shared among its groups by their changes of log odds (the calibration is monotone, so the
    ratio never turns a share against its change); the calibration's change with the minute is the clock's."""
    m0, m1 = k * step / 60, (k + 1) * step / 60
    dM = [0.0] * 7; Ls = []
    for P, sg in ((PA, 1.0), (PB, -1.0)):
        z0, z1 = sum(P[k]), sum(P[k + 1])
        L0, L1s, L1 = cal.L(z0, m0), cal.L(z1, m0), cal.L(z1, m1)
        tot = z1 - z0
        r = (L1s - L0) / tot if abs(tot) > 1e-9 else (cal.L(z0 + 1e-4, m0) - cal.L(z0 - 1e-4, m0)) / 2e-4
        for g in range(7): dM[g] += sg * 0.5 * r * (P[k + 1][g] - P[k][g])
        dM[6] += sg * 0.5 * (L1 - L1s)
        Ls.append((L0, L1))
    M0, M1 = (Ls[0][0] - Ls[1][0]) / 2, (Ls[0][1] - Ls[1][1]) / 2
    dp, dm = 100 * (sig(M1) - sig(M0)), M1 - M0
    rr = dp / dm if abs(dm) > 1e-12 else 100 * sig(M0) * (1 - sig(M0))
    return [rr * x for x in dM]


class Book:
    """The swing points (the shares that moved with their swing, each counted once) filed and unfiled, whole or for one stage."""
    def __init__(self):
        self.once = collections.Counter()         # "filed" / an unfiled name -> points
        self.both = 0.0; self.one = 0.0           # filed under a play of both teams / of one team only
        self.by_kind = collections.Counter()      # kind of play -> points filed under it (on either side; a play of each team counts on each side)
        self.side = collections.Counter()         # on each team's side: "its own play" / "the other team's play, as theirs" / "unfiled"
        self.lord = collections.Counter()         # the Lord's share: "filed", "under a split" (on either side), "on a side, under the split's defender" (each side)

    def add(self, entries):
        for e in entries:
            if not e["along"]: continue
            v = e["pts"] * e["d"]
            if e["name"]: self.once[e["name"]] += v; self.side["unfiled"] += 2 * v; continue
            self.once["filed"] += v
            if e["both"]: self.both += v
            else: self.one += v
            if e["g"] == "lord":
                self.lord["filed"] += v
                if any(p["play"] == "split" for _, use in e["sides"].values() for p in use): self.lord["under a split"] += v
            for tm, (own, use) in e["sides"].items():
                self.side["its own play" if own else "the other team's play, as theirs"] += v
                for p in use:
                    self.by_kind[p["play"]] += v / len(use)
                    if e["g"] == "lord" and p["play"] == "split" and p.get("side") in ("defender", "defender's main team"): self.lord["on a side, under the split's defender"] += v / len(use)


def _play_label(p): return f"{p['team']} {p['play']}{(' (' + p['side'] + ')') if p['play'] in ('split', 'numbers') else ''} {mmss(p['t0'])}-{mmss(p['t1'])}"


class MatchLedger:
    def __init__(self, rid, ser, parts, plays, deaths, cal, step, fc=None):
        self.rid, self.step, self.cal = rid, step, cal
        fc = fc or {}
        self.lord_killed = (fc.get("end_play") or {}).get("lord_killed")
        self.lives = [x for x in ((fc.get("flag_hands") or {}).get("lives") or []) if isinstance(x, dict)]
        self.teams = list(ser)
        if len(self.teams) != 2: raise SystemExit(f"ledger: {rid[:8]} has {len(self.teams)} teams in the series (R-460)")
        if not parts or set(parts) != set(self.teams): raise SystemExit(f"ledger: {rid[:8]} is in the series without its parts: write the series with job 1's engine (R-460)")
        self.a = ser[self.teams[0]]
        self.P = {}
        for tm in self.teams:
            cols = [parts[tm].get(g) for g in GROUPS]
            if any(c is None or len(c) != len(self.a) for c in cols): raise SystemExit(f"ledger: {rid[:8]} {tm}'s parts do not cover its series (R-460)")
            self.P[tm] = [list(r) for r in zip(*cols)]
        self.plays = plays; self.deaths = deaths

    def cover(self, t, team=None):
        return [p for p in self.plays if p["t0"] <= t <= p["t1"] and (team is None or p["team"] == team)]

    def death_plays(self, d):
        """The plays of the fight a death happened in, on each team's side: {team: [plays]}."""
        T = d["team"]; O = next(x for x in self.teams if x != T)
        cov = self.cover(d["t"])
        named = [p for p in cov if p["team"] == T and d["who"] in (p.get("who") or [])]
        if named:
            kinds = {p["play"] for p in named}; ids = {json.dumps(p.get("split"), sort_keys=True) for p in named if p["play"] == "split" and p.get("split")}
            theirs = [p for p in cov if p["team"] == O and (p["play"] in kinds or p["play"] in {TWIN.get(k) for k in kinds})
                      and (p["play"] != "split" or not ids or json.dumps(p.get("split"), sort_keys=True) in ids)]
            return {T: named, O: theirs}
        main = lambda p: p["play"] in ("numbers", "base res") or (p["play"] == "split" and p.get("side") in MAIN_SIDES)
        return {T: [p for p in cov if p["team"] == T and main(p)], O: [p for p in cov if p["team"] == O and main(p)]}

    def entry(self, pts, sides, name, d, along, rec, g=None):
        """One share (first team's sign) filed on each team's side: sides = {team: [plays]}; a side with none takes the other's, as theirs; with
        neither, unfiled under `name`. Written into the swing's record; returned for the books."""
        ta, tb = self.teams
        have = {tm: sides.get(tm) or [] for tm in self.teams}
        if not have[ta] and not have[tb]:
            rec["unfiled"][name] += pts
            return {"pts": pts, "d": d, "along": along, "name": name, "g": g}
        out = {}
        for tm in self.teams:
            sg = 1 if tm == ta else -1
            own = bool(have[tm]); use = have[tm] or have[tb if tm == ta else ta]
            out[tm] = (own, use)
            for p in use: rec["filed"][tm][_play_label(p) + ("" if own else " (theirs)")] += sg * pts / len(use)
        return {"pts": pts, "d": d, "along": along, "name": None, "both": bool(have[ta] and have[tb]), "sides": out, "g": g}

    def ledger(self, book, swings_out, drift, stretches, stage_book, book_not_last=None):
        s, src = steady(self.a)
        st, ta, tb = self.step, self.teams[0], self.teams[1]
        in_swing = [False] * (len(s) - 1)
        for i0, e in runs(s, st):
            size = s[e] - s[i0]
            if abs(size) < SWING_MIN: continue
            for k in range(i0, e): in_swing[k] = True
            ks, ke = src[i0], src[e]
            d = 1 if size > 0 else -1
            rec = {"rid": self.rid, "teams": self.teams, "t0": i0 * st, "t1": e * st, "size": size, "raw": [ks * st, ke * st], "shares": {}, "against": [],
                   "filed": {ta: collections.Counter(), tb: collections.Counter()}, "unfiled": collections.Counter(), "events": [], "gainers_deaths": []}
            sb = stage_book[next(lab for a_, b_, lab in STAGES if a_ <= i0 * st < b_)]
            rec["last"] = e >= len(s) - 2                       # the match's last swing: it runs to the match's last reading (or the one before)
            rec["lord_killed"] = self.lord_killed
            rec["flags"] = [f"{x.get('team')}'s flag {x.get('how')} at {mmss(x['end'])}" for x in self.lives
                            if isinstance(x.get("end"), (int, float)) and i0 * st - 15 <= x["end"] <= e * st + 5]
            rec["holds_res"] = any((x.get("after") or {}).get("kind") == "base res" and isinstance((x.get("after") or {}).get("back"), (int, float))
                                   and ks * st - DEATH_SLACK < x["after"]["back"] <= ke * st for x in self.deaths)
            steps = [(k, step_shares(self.P[ta], self.P[tb], k, self.cal, st)) for k in range(ks, ke)] if ke > ks else []
            net = sum(sum(x) for _, x in steps)
            entries = []
            if not steps or net * d <= 0:
                rec["unshared"] = True
                entries.append(self.entry(size, {}, N_UNSHARED, d, True, rec, "unshared"))
            else:
                f = size / net
                steps = [(k, [f * v for v in x]) for k, x in steps]
                gain, lose = (ta, tb) if d > 0 else (tb, ta)
                lo_t, hi_t = ks * st - DEATH_SLACK, ke * st
                ev = []
                for x in self.deaths:
                    if lo_t < x["t"] <= hi_t:
                        if x["team"] == lose: ev.append(("death", x))
                        else: rec["gainers_deaths"].append(f"{x['who']} {mmss(x['t'])}")
                    aft = x.get("after") or {}
                    if x["team"] == gain and isinstance(aft.get("back"), (int, float)) and lo_t < aft["back"] <= hi_t: ev.append(("return", x))
                if rec["last"] and self.lord_killed and not ev:
                    # a match's last swing, ended by a Lord kill: a kills share with no death and no return is the Lord's death (Fable Analysis 3,
                    # price-m9-read.md 3): it joins the Lord's share, step by step, and is filed as that share is
                    rec["kills_to_lord"] = sum(x[1] for _, x in steps)
                    steps = [(k, x[:1] + [0.0] + x[2:4] + [x[4] + x[1]] + x[5:]) for k, x in steps]
                tot = [sum(x[g] for _, x in steps) for g in range(7)]
                rec["shares"] = {GROUPS[g]: tot[g] for g in range(7)}
                rec["against"] = [GROUPS[g] for g in range(7) if tot[g] * d < 0]
                by_events = bool(ev) and tot[1] * d > 0
                for g in range(7):
                    along = tot[g] * d > 0
                    if g == 1 and by_events:
                        part = tot[1] / len(ev)
                        for kind, x in ev:
                            sides = self.death_plays(x)
                            entries.append(self.entry(part, sides, N_RETURN if kind == "return" else N_CAUSE.format(GROUP_LABEL["kills"]), d, True, rec, "kills"))
                            aft = x.get("after") or {}
                            ps = [p for tm_ in sides for p in sides[tm_]]
                            rec["events"].append({"kind": kind, "who": f"{x['team']} {x['who']}", "died": x["t"], "back": aft.get("back") if kind == "return" else None,
                                                  "base_res": kind == "return" and aft.get("kind") == "base res", "points": part, "filed": bool(ps),
                                                  "ended_before": kind == "return" and bool(ps) and all(p["t1"] < aft["back"] - 0.5 for p in ps),
                                                  "plays": sorted({_play_label(p) for p in ps})})
                        continue
                    for k, x in steps:
                        if not x[g]: continue
                        if g == 6: entries.append(self.entry(x[g], {}, N_CAUSE.format(GROUP_LABEL["clock"]), d, along, rec, "clock")); continue
                        mid = (k + 0.5) * st
                        sides = {tm: [p for p in self.cover(mid, tm) if concerns(p, GROUPS[g])] for tm in self.teams}
                        entries.append(self.entry(x[g], sides, N_HEALTH if g == 1 else N_CAUSE.format(GROUP_LABEL[GROUPS[g]]), d, along, rec, GROUPS[g]))
            book.add(entries); sb.add(entries)
            if book_not_last is not None and not rec["last"]: book_not_last.add(entries)
            rec["along"] = sum(e["pts"] * e["d"] for e in entries if e["along"])
            rec["filed_along"] = sum(e["pts"] * e["d"] for e in entries if e["along"] and not e["name"])
            swings_out.append(rec)
        # drift: the steps of no swing, by the plays covering them; stretches of drift no play covers
        cur = None
        for k in range(len(s) - 1):
            mv = abs(s[k + 1] - s[k]); cov = [] if in_swing[k] else self.cover((k + 0.5) * st)
            if in_swing[k] or cov:
                if cur: stretches.append(cur); cur = None
                if cov:
                    drift["inside a play"] += mv
                    for kd in {p["play"] for p in cov}: drift["by kind: " + kd] += mv
                continue
            drift["outside any play"] += mv
            if cur is None: cur = {"rid": self.rid, "teams": self.teams, "t0": k * st, "t1": (k + 1) * st, "moved": 0.0, "from": s[k]}
            cur["t1"] = (k + 1) * st; cur["moved"] += mv; cur["to"] = s[k + 1]
        if cur: stretches.append(cur)


def run(D, S, cal_path):
    series, parts = S.get("matches") or {}, S.get("parts")
    if parts is None: raise SystemExit("ledger: the series holds no parts: write it with job 1's engine (cases.py winmodel-series on model.price_parts) (R-460)")
    cal = Calibration(cal_path, S.get("calibration")); step = S.get("step") or 5
    plays = collections.defaultdict(list)
    for p in D["plays"]:
        if isinstance(p.get("t0"), (int, float)) and isinstance(p.get("t1"), (int, float)): plays[p["rid"]].append(p)
    tests = {r for r, m in D["matches"].items() if (m or {}).get("tests_only")}
    rids = sorted(r for r in series if r in D["matches"] and r not in tests)
    book = Book(); stage_book = {lab: Book() for _, _, lab in STAGES}; book_not_last = Book()
    swings, drift, stretches = [], collections.Counter(), []
    for rid in rids:
        fc = (D.get("flag_cost") or {}).get(rid) or {}
        ml = MatchLedger(rid, series[rid], parts.get(rid), plays.get(rid, []), fc.get("deaths") or [], cal, step, fc)
        ml.ledger(book, swings, drift, stretches, stage_book, book_not_last)
    # checks: no swing counted twice (their steps are apart), and each swing's shares add up to it
    seen = collections.defaultdict(set)
    for w in swings:
        ks = set(range(w["t0"] // step, w["t1"] // step))
        if seen[w["rid"]] & ks: raise SystemExit(f"ledger: {w['rid'][:8]} a step in two swings at {mmss(w['t0'])} (R-460)")
        seen[w["rid"]] |= ks
        if w.get("unshared"): continue
        if abs(sum(w["shares"].values()) - w["size"]) > 1e-6: raise SystemExit(f"ledger: {w['rid'][:8]} {mmss(w['t0'])}: the shares add to {sum(w['shares'].values()):.3f}, the swing is {w['size']:.3f} (R-460)")
        for tm in w["teams"]:
            sg = 1 if tm == w["teams"][0] else -1
            side = sum(w["filed"][tm].values()) + sg * sum(w["unfiled"].values())
            if abs(side - sg * w["size"]) > 1e-6: raise SystemExit(f"ledger: {w['rid'][:8]} {mmss(w['t0'])}: {tm}'s side files {side:.3f} of its {sg * w['size']:.3f} (R-460)")
    total = sum(book.once.values()) or 1.0
    unshared = book.once.get(N_UNSHARED, 0.0)
    if unshared > MAX_UNSHARED * total: raise SystemExit(f"ledger: swings that could not be shared out hold {unshared:.0f} of {total:.0f} swing points, over {MAX_UNSHARED:.0%} (R-460)")
    return dict(rids=rids, swings=swings, book=book, stage_book=stage_book, drift=drift, stretches=stretches, total=total, step=step, book_not_last=book_not_last)


RANDOM_SEED = 20261204      # the 20 swings drawn at random for Fable Analysis to read (price-m9-read.md 1, caution 3)


def swing_out(w):
    """A swing with its full filing on both sides."""
    return {"match": " v ".join(w["teams"]), "from": mmss(w["t0"]), "to": mmss(w["t1"]), "raw_readings": [mmss(x) for x in w["raw"]],
            "swing": f"{w['teams'][0]} {w['size']:+.1f}", "link": LINK.format(w["rid"]), "last_swing": bool(w.get("last")), "lord_killed": w.get("lord_killed"),
            "shares": {GROUP_LABEL[g]: round(v, 1) for g, v in w["shares"].items() if abs(v) >= 0.05}, "against": [GROUP_LABEL[g] for g in w["against"]],
            "kills_to_lord": round(w["kills_to_lord"], 1) if w.get("kills_to_lord") else None,
            "filed": {t: {k: round(v, 1) for k, v in sorted(c.items(), key=lambda z_: -abs(z_[1])) if abs(v) >= 0.05} for t, c in w["filed"].items()},
            "unfiled": {k: round(v, 1) for k, v in w["unfiled"].items() if abs(v) >= 0.05},
            "events": [{**e, "died": mmss(e["died"]), "back": mmss(e["back"]) if e["back"] is not None else None, "points": round(e["points"], 1)} for e in w["events"]],
            "gaining_team_deaths": w["gainers_deaths"], "flags": w.get("flags") or []}


TEST_MOMENTS = [("RACK v OG", "af756cd3-e7c6-5ef2-a156-826ef30ca698", 395, 400), ("MBP v Crew", "b2611ae9-afb9-5829-a97a-a9b81a7afc56", 1126, 1186),
                ("One v Team", "9fb1069f-7f28-563b-a567-81ad4186deaf", 1375, 1395), ("Book v Fun", "3a0261fe-fdf0-5460-af56-05f37c5e3186", 115, 140)]


def report(L, top=20, longest=10):
    """The ledger's figures and lists (a dict for --json; `markdown` writes it out)."""
    b, total, sw = L["book"], L["total"], L["swings"]
    pct = lambda v, t=total: round(100 * v / (t or 1), 1)
    n = len(L["rids"])
    whole = {"matches": n, "swings": len(sw), "swing_points": round(total, 1), "swing_points_a_match": round(total / (n or 1), 1),
             "net_swing_size_a_match": round(sum(abs(w["size"]) for w in sw) / (n or 1), 1),
             "coverage_pct": pct(b.once["filed"]), "filed_under_plays_of_both_teams_pct": pct(b.both), "filed_under_one_teams_only_pct": pct(b.one),
             "unfiled_by_name_pct": {k: pct(v) for k, v in sorted(b.once.items(), key=lambda z: -z[1]) if k != "filed"},
             "each_side": {k: pct(v, 2 * total) for k, v in b.side.items()},
             "filed_by_kind_points": {k: round(v, 1) for k, v in b.by_kind.most_common()},
             "drift": {k: round(v, 1) for k, v in sorted(L["drift"].items(), key=lambda z: -z[1])}}
    stages = {lab: {"swing_points": round(sum(bk.once.values()), 1), "coverage_pct": pct(bk.once["filed"], sum(bk.once.values())),
                    "unfiled_by_name_pct": {k: pct(v, sum(bk.once.values())) for k, v in sorted(bk.once.items(), key=lambda z: -z[1]) if k != "filed"}}
              for lab, bk in L["stage_book"].items()}
    def unf(w): return sum(v * (1 if w["size"] > 0 else -1) for v in w["unfiled"].values())
    big = sorted(sw, key=lambda w: -unf(w))[:top]
    lst = [{"match": " v ".join(w["teams"]), "from": mmss(w["t0"]), "to": mmss(w["t1"]), "swing": f"{w['teams'][0]} {w['size']:+.1f}",
            "unfiled": round(unf(w), 1), "by_name": {k: round(v * (1 if w["size"] > 0 else -1), 1) for k, v in w["unfiled"].items() if abs(v) >= 0.05},
            "link": LINK.format(w["rid"])} for w in big]
    longest_drift = sorted(L["stretches"], key=lambda x: (-(x["t1"] - x["t0"]), -x["moved"]))[:longest]
    dr = [{"match": " v ".join(x["teams"]), "from": mmss(x["t0"]), "to": mmss(x["t1"]), "seconds": x["t1"] - x["t0"], "moved": round(x["moved"], 1),
           "steady": f"{x['teams'][0]} {x['from']:.0f} to {x.get('to', x['from']):.0f}", "link": LINK.format(x["rid"])} for x in longest_drift]
    # condition 1 of R-1012 (Fable Analysis 3's three figures)
    rs = [w for w in sw if w.get("holds_res")]
    ret = [e for w in rs for e in w["events"] if e["kind"] == "return" and e["base_res"]]
    c1 = sum(e["points"] * (1 if e["points"] > 0 else -1) for e in ret if not e["filed"])
    c2 = sum(abs(e["points"]) for e in ret if e["filed"] and e["ended_before"])
    lord = N_CAUSE.format(GROUP_LABEL["lord"])
    c3 = sum(w["unfiled"].get(lord, 0.0) * (1 if w["size"] > 0 else -1) for w in rs)
    cond = {"swings_holding_a_base_res": len(rs), "their_points_pct": pct(sum(w.get("along", 0.0) for w in rs)),
            "returns_at_a_base_res": len(ret), "returns_points_pct": pct(sum(abs(e["points"]) for e in ret)),
            "1_returns_unfiled_pct": pct(c1), "2_returns_filed_under_a_play_ended_before_the_res_pct": pct(c2),
            "3_lord_share_unfiled_in_those_swings_pct": pct(c3), "met": c1 > 0.05 * total}
    tm = []
    for name, rid, a, z in TEST_MOMENTS:
        ws = [w for w in sw if w["rid"] == rid and w["t0"] < z and w["t1"] > a]
        tm.append({"moment": f"{name}, {mmss(a)} to {mmss(z)}", "link": LINK.format(rid), "swings": [swing_out(w) for w in ws]})
    # the Lord's share under splits (price-m9-read.md 3, answer 1), coverage without each match's last swing, flag and morale with no play
    lb, nl = b.lord, L["book_not_last"]
    lord = {"lord_filed_pct": pct(lb["filed"]), "lord_under_a_split_pct": pct(lb["under a split"]),
            "lord_on_a_side_under_the_splits_defender_pct_of_side_points": pct(lb["on a side, under the split's defender"], 2 * total),
            "coverage_with_the_lord_under_splits_unfiled_pct": pct(b.once["filed"] - lb["under a split"]),
            "kills_share_moved_to_the_lord_in_last_swings_pct": pct(sum(abs(w.get("kills_to_lord", 0.0)) for w in sw))}
    tot_nl = sum(nl.once.values())
    not_last = {"swings": sum(1 for w in sw if not w.get("last")), "swing_points": round(tot_nl, 1), "coverage_pct": pct(nl.once["filed"], tot_nl)}
    fl = N_CAUSE.format(GROUP_LABEL["flag"])
    sg_ = lambda w: 1 if w["size"] > 0 else -1
    fl_last = sum(w["unfiled"].get(fl, 0.0) * sg_(w) for w in sw if w.get("last"))
    flag = {"flag_and_morale_with_no_play_pct": pct(b.once.get(fl, 0.0)), "of_it_in_a_matchs_last_swing_pct": pct(fl_last),
            "largest": [{**swing_out(w), "unfiled_flag": round(w["unfiled"].get(fl, 0.0) * sg_(w), 1)}
                        for w in sorted(sw, key=lambda w: -w["unfiled"].get(fl, 0.0) * sg_(w))[:10]]}
    import random
    rnd = random.Random(RANDOM_SEED).sample(sw, min(20, len(sw)))
    rnd = [swing_out(w) for w in sorted(rnd, key=lambda w: (w["rid"], w["t0"]))]
    return {"about": "tools/golden/ledger.py: the ledger by cause on the steady price (job 2 of the price call; R-1003, R-1009).",
            "whole": whole, "by_five_minutes": stages, "lord_under_splits": lord, "without_last_swings": not_last, "flag_with_no_play": flag,
            "largest_unfiled_swings": lst, "longest_unfiled_drift": dr, "condition_1": cond, "test_moments": tm, "random_swings": rnd}


def markdown(o):
    w = o["whole"]; c = o["condition_1"]
    L = ["## The ledger by cause, on the steady price (job 2 of the price call; R-1003, R-1009)", "",
         f"{w['matches']:,} matches; {w['swings']:,} swings; {w['swing_points']:,} swing points ({w['swing_points_a_match']} a match; the swings' net size "
         f"{w['net_swing_size_a_match']} a match).", "",
         f"**Coverage: {w['coverage_pct']}%** of swing points filed under a play that concerns their cause (the narrow map): under plays of both teams "
         f"{w['filed_under_plays_of_both_teams_pct']}%, under one team's only {w['filed_under_one_teams_only_pct']}%.", "",
         "Unfiled, by name: " + "; ".join(f"{k} {v}%" for k, v in w["unfiled_by_name_pct"].items()) + ".", "",
         "On each team's side: " + "; ".join(f"{k} {v}%" for k, v in w["each_side"].items()) + ".", "",
         "| Five minutes | Swing points | Coverage | Unfiled, by name |", "|---|---|---|---|"]
    for lab, s in o["by_five_minutes"].items():
        L.append(f"| {lab} | {s['swing_points']:,} | {s['coverage_pct']}% | " + "; ".join(f"{k} {v}%" for k, v in s["unfiled_by_name_pct"].items() if v >= 0.1) + " |")
    L += ["", "Filed, by kind of play (points; on both sides): " + "; ".join(f"{k} {v:,}" for k, v in w["filed_by_kind_points"].items()) + ".",
          "", "Drift (steady price, outside swings): " + "; ".join(f"{k} {v:,}" for k, v in w["drift"].items() if not k.startswith("by kind")) + ".", "",
          f"### Condition 1 of R-1012 (a base res): {'met' if c['met'] else 'not met'}", "",
          f"- Swings holding a base res at which a player returned: {c['swings_holding_a_base_res']:,} ({c['their_points_pct']}% of swing points); returns in them: "
          f"{c['returns_at_a_base_res']:,} ({c['returns_points_pct']}%).",
          f"- 1. Returns unfiled: **{c['1_returns_unfiled_pct']}%** of all swing points (the line: about 5%).",
          f"- 2. Returns filed under a play whose window had ended before the res: {c['2_returns_filed_under_a_play_ended_before_the_res_pct']}%.",
          f"- 3. The Lord share of those swings, unfiled: {c['3_lord_share_unfiled_in_those_swings_pct']}%.", "",
          "### The 20 largest unfiled swings", "", "| Match | Time | Swing | Unfiled | By name | Link |", "|---|---|---|---|---|---|"]
    for x in o["largest_unfiled_swings"]:
        L.append(f"| {x['match']} | {x['from']} to {x['to']} | {x['swing']} | {x['unfiled']} | " + "; ".join(f"{k} {v}" for k, v in x["by_name"].items()) + f" | {x['link']} |")
    L += ["", "### The 10 longest stretches of unfiled drift", "", "| Match | Time | Seconds | Moved | Steady price | Link |", "|---|---|---|---|---|---|"]
    for x in o["longest_unfiled_drift"]:
        L.append(f"| {x['match']} | {x['from']} to {x['to']} | {x['seconds']} | {x['moved']} | {x['steady']} | {x['link']} |")
    def put(sw_):
        L.append(f"- **{sw_['match']}, {sw_['from']} to {sw_['to']}** ({sw_['link']}; raw readings {sw_['raw_readings'][0]} to {sw_['raw_readings'][1]}"
                 + ("; the match's last swing" + (f", {sw_['lord_killed']}'s Lord killed" if sw_["lord_killed"] else "") if sw_["last_swing"] else "")
                 + f"): {sw_['swing']}. Shares: " + "; ".join(f"{k} {v:+}" for k, v in sw_["shares"].items())
                 + (f". Against: {', '.join(sw_['against'])}" if sw_["against"] else "")
                 + (f". Kills with no death moved to the Lord: {sw_['kills_to_lord']:+}" if sw_["kills_to_lord"] else "") + ".")
        for tm_, f in sw_["filed"].items(): L.append(f"  - {tm_}'s side: " + ("; ".join(f"{k} {v:+}" for k, v in f.items()) or "nothing filed") + ".")
        if sw_["unfiled"]: L.append("  - Unfiled: " + "; ".join(f"{k} {v:+}" for k, v in sw_["unfiled"].items()) + ".")
        for e in sw_["events"]:
            L.append(f"  - {e['kind']}: {e['who']} (died {e['died']}" + (f", back {e['back']}" if e["back"] else "") + f"), {e['points']:+} under "
                     + ("; ".join(e["plays"]) or "no play") + ".")
        if sw_["gaining_team_deaths"]: L.append("  - The gaining team's deaths in it (no share): " + ", ".join(sw_["gaining_team_deaths"]) + ".")
        if sw_["flags"]: L.append("  - Flags in it: " + "; ".join(sw_["flags"]) + ".")
    lg, nl, fl = o["lord_under_splits"], o["without_last_swings"], o["flag_with_no_play"]
    L += ["", "### The Lord's share under splits (until the push on the Lord is a play of its own, R-1010)", "",
          f"- The Lord's share filed: {lg['lord_filed_pct']}% of swing points; of it under a split (on either side): {lg['lord_under_a_split_pct']}%.",
          f"- On a team's side, under the split's defender play (the misnamed side when a main team is on the Lord): {lg['lord_on_a_side_under_the_splits_defender_pct_of_side_points']}% of side points.",
          f"- **Coverage quoted both ways: {o['whole']['coverage_pct']}%** with the Lord under splits filed; **{lg['coverage_with_the_lord_under_splits_unfiled_pct']}%** with it unfiled.",
          f"- A last swing's kills share with no death, moved to the Lord: {lg['kills_share_moved_to_the_lord_in_last_swings_pct']}% of swing points.", "",
          f"### Coverage without each match's last swing: {nl['coverage_pct']}% ({nl['swings']:,} swings, {nl['swing_points']:,} swing points)", "",
          f"### Flag and morale with no play: {fl['flag_and_morale_with_no_play_pct']}% of swing points; in a match's last swing {fl['of_it_in_a_matchs_last_swing_pct']}%", "",
          "The ten largest:", ""]
    for x in fl["largest"]: put(x)
    L += ["", "### The test moments", ""]
    for t in o["test_moments"]:
        L.append(f"**{t['moment']}** ({t['link']})")
        for x in t["swings"]: put(x)
        if not t["swings"]: L.append("- No swing.")
        L.append("")
    L += ["### Twenty swings drawn at random (for Fable Analysis to read; seed " + str(RANDOM_SEED) + ")", ""]
    for x in o["random_swings"]: put(x)
    return "\n".join(L) + "\n"
