"""The cut test: which inputs of the price see the future (round 13; batch read 31, part C). Every input of the win model of record (`model.RECORD`) and, with
the switch on (`common.FIT_BUILD`), the same inputs and the fit's own candidates, is read at second t twice: on the whole record, and on the record as it
stood at second t, with every reading made from the match as a whole (bars, monk kinds, builds, the pit's NPCs, the flag's way home, the integrity flags)
made again from the cut record. An input whose two values differ holds something that was only recorded later. It fits nothing and mends nothing.

  python3 tools/golden/price_cut.py run <out.json.gz> [--ids id,id,...] [--first n] [--shard k/n] [--jobs j]
      The cuts of every counted match (or some): both values of every input where they differ, and at 0:00 and 5:00 always.
  python3 tools/golden/price_cut.py read <in.json.gz> [<in.json.gz> ...] [--json <out.json>]
      (also a Lane pass's merged/cuts.json) The tables: how often each input differs, how much, in how many matches, by which reading; and for each that differs, its value at 0:00 and 5:00
      against who won. Stops if the test fails on itself: it must catch no_res_dead_diff, res_ready_own and res_ready_enemy and be silent on alive_diff.
  python3 tools/golden/price_cut.py check <report id> [...]
      The harness against itself on a match: its whole-record values are those of features.table, a record cut after its end changes nothing, and a cut
      read alone gives what it gives beside the whole record.

Every counted match is read on GitHub, by the Lane pass (tools/lane_scripts/r13_cut/cuts.py): never on his PC.

Where it cuts: 0:00, 5:00, and one reading (the price reads every 5 s) drawn in each minute of the match before its result, by SEED and the match's id, the
same readings for every input. What the cut does, and does not see: `cut` and NOT_SEEN. Lives outside tools/replay_analysis/ (the cache key)."""
import bisect, collections, gzip, json, math, os, random, subprocess, sys

REPO = os.environ.get("LANE_REPO") or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))      # in a Lane pass: the checkout that has the replays
sys.path.insert(0, os.path.join(REPO, "tools", "replay_analysis"))
SOON = 10                               # a second cut this many seconds later, read at the same second: a difference it mends is a short look ahead, the rest is the match to come
STEP, SEED = 5, 20261216
HELD = 21                               # tenths after the cut's second at which each player's last reading is said once more (beyond the 20 the engine looks for a reading)
FIXED = (0, 300)
LEAST = 120                             # a cut match runs on to this second at least: the engine finds an event of the prep by counting back from the match's end, and a shorter match has no such place
THIN = 30                               # fewer matches than this say nothing (as price_faults.py)
MUST_CATCH = {"off": ("no_res_dead_diff",), "on": ("no_res_dead_diff", "res_ready_own", "res_ready_enemy")}
MUST_BE_SILENT = {"off": ("alive_diff",)}
MODES = ("off", "on")
DM = "deaths model: "                   # the deaths model's own inputs, through which the fight state is read (its stored chance cannot be made again without a fit)
KNOWN = ("known at 0:00 in the game and left as it is: the guilds, the players, their party slots, professions and maximum health; the hall, its flux and the day; each Lord and his maximum "
         "health; the strength gap's ratings (results before this match; the ladder figure is the one before it)")
NOT_SEEN = (
    "what gvg.report worked out itself from the whole match before we stored it: its least and most energy, its Lord's health, when an effect ended, its damage amounts. The cut drops what it "
    "wrote for later seconds, not what later seconds taught it about this one",
    "players' attribute ranks, from the match records, and the labels of their weapon sets: kept whole",
    "the fight state's own value: it is the deaths model's, fitted on whole records, so the cut reads that model's inputs in its place",
    "the size of one fault: degen on a player each second is gvg.report's total for the whole match laid evenly over the seconds it was up, so the deaths model's degen_pips_now holds later "
    "seconds by the way it is made; the total as it stood at second t is in no record, and the input reads the same here",
    "readings from the second of the result on: the price is not read there",
)


# ---- the record as it stood at second t
def load(rid, idx):
    f = idx[rid]["file"]
    get = lambda p: json.loads(gzip.decompress(subprocess.check_output(["git", "-C", REPO, "show", "origin/replays:" + p])))
    return get(f), get(f[:-len(".json.gz")] + ".x.json.gz")


def first_use(o):
    """{(player, skill): the tenth of a second the record first holds it as his}: a bar is the skills he was seen with, so a skill is on it from here."""
    out = {}
    for e in o["ev"]:
        if isinstance(e[2], int) and isinstance(e[4], int) and e[1] in ("cs", "ca", "cf", "cx", "ir", "sa", "dh", "co", "ea"): out.setdefault((e[2], e[4]), e[0])
    for e in o.get("effects") or []:
        if e[0] is not None and e[4] is not None: out[(e[4], e[3])] = min(out.get((e[4], e[3]), 10 ** 9), e[0])
    return out


def cut(o, x, t, uses):
    """(record, the file beside it) as they stood at second t, from the stored ones, which are not changed. `t` None: only copied (the harness's own check).
    Events, flags, objectives, interrupts, knock-downs, effects and recaps begun later are gone, and an effect still up has no end; a player's track runs to
    the reading the engine takes as second t's (the nearest: `Match.snap`); a bar holds the skills seen by then; an NPC nothing had touched is not in the
    record (a Guild Lord always is); the totals of the match (damage, captures, Lord damage, outcomes, the result) are gone. The match runs on to t + 2, or to LEAST."""
    o, x = dict(o), dict(x)
    o["meta"] = dict(o["meta"]); o["agents"] = [dict(a) for a in o["agents"]]
    if t is None: return o, x
    T, end = int(t * 10), max(t + 2, LEAST)
    upto = lambda L, i=0: [r for r in L or [] if r[i] is not None and r[i] <= T]
    o["meta"].update(match_length_s=end, result=None, teams=[{k: v for k, v in q.items() if k not in ("deaths", "captures", "dmg", "heal")} for q in o["meta"]["teams"]])
    o["ev"] = upto(o["ev"])
    for k in ("flags", "interrupts", "knockdowns", "saves"):
        if o.get(k) is not None: o[k] = upto(o[k])
    if o.get("effects") is not None: o["effects"] = [list(r[:1]) + [r[1] if r[1] is not None and r[1] <= T else None] + list(r[2:]) for r in upto(o["effects"])]
    o["deaths"] = [r for r in o.get("deaths") or [] if r["t"] <= T]
    o["objectives"] = {k: [r for r in v if r.get("t") is not None and r["t"] <= T] if isinstance(v, list) else v for k, v in (o.get("objectives") or {}).items()}
    o["objectives"]["match_results"] = [{"t": end * 10}]             # the match is still on: without it the engine would look for its end in the deaths
    o["lords"] = [{k: q.get(k) for k in ("a", "team", "max_hp")} for q in o.get("lords") or []]
    o["outcomes"] = {}; o["quality"] = {"joined_mid_match": (o.get("quality") or {}).get("joined_mid_match")}
    tr = {}
    for a, q in o["tracks"].items():
        ts = q["t"]; i = bisect.bisect_left(ts, T); i = min(i, len(ts) - 1)
        if i > 0 and abs(ts[i - 1] - T) < abs(ts[i] - T): i -= 1
        if i < 0 or ts[i] > T + 20: continue
        tr[a] = {k: v[:i + 1] if isinstance(v, list) else v for k, v in q.items()}
        if ts[i] >= T - 20:                                        # he stands where he stood to the cut match's last second, or the engine's walk over every second finds nobody there
            for k, v in tr[a].items():
                held = range(T + HELD, end * 10 + HELD, 10)
                if isinstance(v, list): v += list(held) if k == "t" else [v[-1]] * len(held)
    o["tracks"] = tr
    seen = set()
    for e in o["ev"]:
        if isinstance(e[2], int): seen.add(e[2])
        if isinstance(e[3], int) and e[1] not in ("ea", "er", "co", "cr"): seen.add(e[3])
    for i, a in enumerate(o["agents"]):
        if a.get("player"): a["bar"] = [k if k and uses.get((i, k), 10 ** 9) <= T else None for k in a.get("bar") or []]
        elif i not in seen and a.get("npc") != "guild_lord": a.update(npc=None, team=None, n="not seen yet")
    x["flag_objects"] = upto(x.get("flag_objects"))
    L = x.get("lord")
    if L: x["lord"] = dict(L, scores={}, lords={k: {q: v.get(q) for q in ("a", "max_hp")} for k, v in (L.get("lords") or {}).items()}, events=upto(L.get("events")), deaths=upto(L.get("deaths")),
                           entourage=upto(L.get("entourage"), 1), health={k: upto(v) for k, v in (L.get("health") or {}).items()})
    E = x.get("energy")
    if E:
        n = max((T - E["start"]) // E["step"] + 1, 0)
        x["energy"] = dict(E, players={a: dict(v, lo=v["lo"][:n], hi=v["hi"][:n], cap=upto(v.get("cap"))) for a, v in (E.get("players") or {}).items()})
    for k in ("attempts", "lord_effects", "strip_links"): x[k] = upto(x.get(k))
    x["recaps"] = [r for r in x.get("recaps") or [] if r.get("t") is not None and r["t"] <= T]
    for k in ("skills", "targets", "received", "degen", "degen_sources", "degen_coverage", "fakes", "attempt_totals"): x[k] = type(x[k])() if x.get(k) is not None else None
    return o, x


class Side:
    """One reading of a match, whole or cut: the game state and scoreboard the price's inputs are read from."""
    def __init__(self, o, x, on, whole=False, dg=None):
        import common, features as F, movepower
        from extras import Extras
        from nodes import Timeline
        from buildfeat import matchup
        from replaylib import Match
        from scoreboard import Scoreboard
        from state import GameState
        common.FIT_BUILD = on
        movepower._PP.clear(); movepower._SB.clear()               # kept there by the match's id: the cut's bars are not the whole's
        class M(Match):                                            # the carries read the file beside the replay while the match is being made
            def extras(s):
                if s._x is None: s._x = Extras(x, "the cut test")
                return s._x
        self.on = on
        self.m = M(o, ("the cut test",)); self.untold = 0
        for a in self.m.PL:                                        # a Monk whose bar so far tells neither kind stops the engine (R-460): in a cut he is counted and is neither
            try: common.monk_kind(self.m, a)
            except ValueError:
                if not whole: self.m._monk_kind[a] = None; self.untold += 1
                else: raise
        self.st = GameState(self.m)
        if dg: self.m._dg = dg
        if on: F.mend_living(self.st)
        self.sb = Scoreboard(self.st)
        if on: F._fit_moments(self.sb, self.st)
        self.m.energy(); self.m.res_clock()
        self.x = {"strength_gap": None}
        self.mu = {tm: matchup(self.m, tm) for tm in self.st.teams}
        self.tl = Timeline(self.st, self.sb); self.tl.pr = _pressure(self.m)

    def fresh(self):
        """Forget what was read for a second, so that the next reading is made from the parts as they stand."""
        sb, st = self.sb, self.st
        sb._cache = {}; st.__dict__.pop("_mg", None); st.geo.__dict__.pop("_x", None)
        for k in ("_backline", "_boost_ticks", "_geo_shape", "_fit_S"): sb.__dict__.pop(k, None)
        self.m._en.__dict__.pop("_pools", None); self.tl.__dict__.pop("_groups", None)


def degen_to(W, t):
    """The whole record's degen up to second t. gvg.report gives degen as totals of the match, which the engine lays evenly over the seconds a condition was
    up (degen.py): what the totals stood at by t is not in the record, so the cut keeps what was laid on the seconds before it."""
    import copy
    D = copy.copy(W.m.degen()); D.rows = collections.defaultdict(list, {k: [q for q in v if q[0] <= t] for k, v in D.rows.items()}); D._index(); return D


def _pressure(m):
    """The pressure record of this reading of the match (pressure.build makes it from the stored one)."""
    import pressure
    from replaylib import Match
    real = Match.__dict__["from_branch"]; Match.from_branch = staticmethod(lambda rid: m)
    try: return pressure.build(m.o["meta"]["id"])
    finally: Match.from_branch = real


def inputs(on):
    """[(name, function or None, the input it smooths or None)]: the record's inputs, and with the switch on the fit's candidates."""
    import features as F, model
    fn = {n: f for n, _, f in F.VARIABLES + F.CANDIDATES + F.PRICE_CANDIDATES + F.FIT_CANDIDATES}
    names = model._cols(model.RECORD) + ([n for n, _, _ in F.FIT_CANDIDATES] if on else [])
    out = []
    for n in dict.fromkeys(names):
        if n in ("fight_state", "strength_gap"): continue          # the first is read through the deaths model's inputs; the second is in no replay (`KNOWN`)
        if fn.get(n): out.append((n, fn[n], None))
        elif n.endswith("_smooth") and n[:-7] in F.SMOOTHED: out.append((n, fn[n[:-7]], n[:-7]))
        else: raise SystemExit(f"price_cut: the input {n} is read from the rows before it in a way this test does not know (R-460)")
    return out


def values(S, t, want):
    """{input: (team 1's value, team 2's)} at second t."""
    import facts, features as F
    from forensics import Forensics
    S.fresh(); st, sb, out = S.st, S.sb, {}
    if S.on:                                                       # the states of one second only (facts.states walks every second)
        M = F._fit_moments(sb); M._r2_states = None
        if not hasattr(S, "F"): S.F = Forensics(S.m.o["meta"]["id"], S.m)
        facts.range = lambda n: (t,) if t < n else ()
        try: sb._fit_S = facts.states(M, S.F)
        finally: del facts.range
    for n, f, smooth in want:
        v = []
        for tm in st.teams:
            if smooth is None: v.append(f(sb.at(t), sb, tm, t, S.x)); continue
            q = sorted(f(sb.at(u), sb, tm, u, S.x) for u in range(max(t - STEP * (F.SMOOTH_READINGS - 1), 0), t + 1, STEP)); v.append(q[len(q) // 2])
        out[n] = tuple(v)
    return out


def deaths_inputs(S, t):
    """{"deaths model: <input>": {player: value}} of every living player at second t (the rows fightstate.py predicts on)."""
    from nodes import death_features
    S.tl.__dict__.pop("_groups", None); out = collections.defaultdict(dict)
    for a in S.m.PL:
        if S.st.alive(a, t):
            for k, v in death_features(S.tl, a, t, S.mu[S.m.team(a)], 0).items(): out[DM + k][a] = v
    out.pop(DM + "strength_gap"); return out


def same(a, b):
    if isinstance(a, dict): return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, (tuple, list)): return len(a) == len(b) and all(same(p, q) for p, q in zip(a, b))
    return a == b or (a is not None and b is not None and abs(a - b) < 1e-9)


# ---- which reading of the whole match the difference comes from: one part of the whole record's reading at a time is given the cut's
def _attr(get, *names):
    def put(W, C):
        w, c = get(W), get(C); old = {n: w.__dict__[n] for n in names if n in w.__dict__}
        for n in names:
            if n in c.__dict__: w.__dict__[n] = c.__dict__[n]
            else: w.__dict__.pop(n, None)
        def back():
            for n in names: w.__dict__.pop(n, None)
            w.__dict__.update(old)
        return back
    return put


def _arch(key):
    def put(W, C):
        old = W.sb.arch; W.sb.arch = {tm: dict(v, **{key: C.sb.arch[tm][key]}) for tm, v in old.items()}
        def back(): W.sb.arch = old
        return back
    return put


def _both(*puts):
    def put(W, C):
        backs = [p(W, C) for p in puts]
        def back():
            for b in reversed(backs): b()
        return back
    return put


def _bars(W, C):
    old = [a.get("bar") for a in W.m.A]
    for a, b in zip(W.m.A, C.m.A):
        if a.get("player"): a["bar"] = b.get("bar")
    def back():
        for a, b in zip(W.m.A, old):
            if a.get("player"): a["bar"] = b
    return back


def _res(W, C):
    import features as F
    for S in (W, C): F._res_index(S.sb); F._res_hand(S.sb)
    return _attr(lambda S: S.sb, "_res_idx", "_res_hands")(W, C)


_sb, _st, _m, _geo = (lambda S: S.sb), (lambda S: S.st), (lambda S: S.m), (lambda S: S.st.geo)
PARTS = (
    ("the bars: who holds a res", _both(_bars, _res)),
    ("the bars: which Monks are backline", _both(_attr(_m, "_monk_kind"), _attr(lambda S: S.m._en, "_k"))),
    ("the bars: the build is a spike build or not", _arch("spike")),
    ("the bars: how many healing monks", _arch("healing_monks")),
    ("the bars: the build's Lord damage a second", _arch("lord_dps_measured")),
    ("a runner's speed (his later carries, his bar)", _attr(_sb, "carry_speed")),
    ("who the runners are (the whole match's carries)", _attr(_sb, "runners")),
    ("where a dropped flag is (its next pick-up)", _attr(_sb, "fl", "fl_t")),
    ("the carries' ends", _both(_attr(_st, "carries"), _attr(_m, "carries"))),
    ("the size of the enemy's spikes (the whole match's, until five are seen)", _attr(_sb, "burst")),
    ("whether a Lord's damage was seen (told at his death)", _both(_attr(lambda S: S.sb.lordstate, "unobserved"), lambda W, C: _integ(W, C))),
    ("where the pits are (read from later hits on their NPCs)", _attr(_geo, "pit")),
    ("where the stand, the flag spawns and the bases are", _both(_attr(_geo, "base", "stand", "spawn"), _attr(_m, "stand", "base"))),
    ("which NPCs are the pit's", _attr(_geo, "npcs")),
    ("the base res's offset on the clock", _attr(_m, "_res")),
    ("gvg.report's energy samples", _attr(lambda S: S.m._en, "ok", "_p", "_cap")),
    ("gvg.report's Lord record", _attr(_m, "_x")),
    ("the Lord's health (the hits in the rest of that second)", _attr(lambda S: S.sb.lordstate, "_hp", "ev")),
    ("the stand's captures", _attr(_st, "caps")),
    ("the mended living (the seconds after a death record)", _both(_attr(_st, "pos", "groups"), _attr(_sb, "_fit_M"))),
    ("the engine's second-by-second record (Moments)", _attr(_sb, "_fit_M")),
)


def _integ(W, C):
    I = W.m.o["integrity"]; old = I["lord_damage_unobserved"]; I["lord_damage_unobserved"] = C.m.o["integrity"]["lord_damage_unobserved"]
    def back(): I["lord_damage_unobserved"] = old
    return back


def causes(W, C, t, diff, vw, vc):
    """{input: [parts]}: the parts each of which alone turns the whole record's value into the cut's; where none does, "together: " and those that move it."""
    alone, moves = collections.defaultdict(list), collections.defaultdict(list)
    for name, put in PARTS:
        back = put(W, C)
        try: v = values(W, t, diff)
        except Exception as e: v = {}; alone["not read: " + type(e).__name__].append(name)
        finally: back()
        for n, _, _ in diff:
            if n not in v: continue
            if same(v[n], vc[n]): alone[n].append(name)
            elif not same(v[n], vw[n]): moves[n].append(name)
    W.fresh()
    return {n: alone[n] or (["together: " + " + ".join(moves[n])] if moves[n] else ["not told"]) for n, _, _ in diff}, [k for k in alone if k.startswith("not read")]


def seconds(rid, over):
    r = random.Random(f"{SEED}:{rid}"); n = (max(over, 1) - 1) // STEP + 1            # the readings before the result
    return sorted({t for t in FIXED if t < over} | {STEP * r.choice([i for i in range(k * 60 // STEP, min((k + 1) * 60 // STEP, n))]) for k in range(math.ceil(n * STEP / 60)) if k * 60 // STEP < n})


def match(rid, idx):
    import features as F
    from strength import strength_gap
    o, x = load(rid, idx); uses = first_use(o); m0 = o["meta"]
    win = (m0.get("result") or {}).get("winning_team_id")
    if win not in (1, 2): return {"left_out": "no winner recorded"}
    res = {"won": win, "month": idx[rid]["date"][:7], "teams": [q["tag"] for q in sorted(m0["teams"], key=lambda q: q["id"])], "modes": {}}
    for mode in MODES:
        on = mode == "on"; W = Side(*cut(o, x, None, uses), on, True)
        if W.m.o["integrity"]["exclude"]: return {"left_out": "; ".join(W.m.o["integrity"]["exclude"])}
        ends = [r["t"] / 10 for r in (o.get("objectives") or {}).get("match_results") or [] if r.get("t") is not None]
        over = int(min([W.st.end - 1] + ends)); want = inputs(on); rows = []
        if "gap" not in res:
            m = W.m; tag = m.tag
            res["gap"] = strength_gap(rid, tag[1], m0.get("started"), tag[2], {q["tag"]: q.get("rating") for q in m0["teams"]}, {tag[k]: [m.nm(a) for a in m.PL if m.team(a) == k] for k in (1, 2)})[1]
        for t in seconds(rid, over):
            C = Side(*cut(o, x, t, uses), on, dg=degen_to(W, t)); L = Side(*cut(o, x, t + SOON, uses), on, dg=degen_to(W, t + SOON))
            vw, vc = values(W, t, want), values(C, t, want)
            diff = [w for w in want if not same(vw[w[0]], vc[w[0]])]
            vl = values(L, t, diff)
            why, bad = causes(W, C, t, diff, vw, vc) if diff else ({}, [])
            row = {"t": t, "d": {n: [vw[n], vc[n], why[n], same(vl[n], vw[n])] for n, _, _ in diff}}
            if bad: row["parts_not_read"] = bad
            if C.untold: row["untold"] = C.untold
            if t in FIXED: row["v"] = {n: [vw[n], vc[n]] for n, _, _ in want}
            dw, dc, dl = deaths_inputs(W, t), deaths_inputs(C, t), deaths_inputs(L, t)
            both = dw[DM + "minute"].keys() & dc[DM + "minute"].keys() & dl[DM + "minute"].keys()      # a player one reading has dead is `alive_diff`'s difference, not these inputs'
            dw, dc, dl = ({n: {a: q for a, q in v.items() if a in both} for n, v in D.items()} for D in (dw, dc, dl))
            team = lambda D: tuple(round(sum(v for a, v in D.items() if W.m.team(a) == tm), 3) for tm in (1, 2))
            moved = {n for n in dw.keys() | dc.keys() if not same(dw.get(n, {}), dc.get(n, {}))}
            row["dm"] = {n: [team(dw[n]), team(dc[n]), sum(1 for a in both if not same(dw[n][a], dc[n][a])), same(dw[n], dl[n])] for n in moved}
            row["dm_players"] = len(both)
            if t in FIXED: row["dmv"] = {n: [team(dw[n]), team(dc.get(n, {}))] for n in dw}
            # the nearest reading of the track can lie a little after the second: the cut read again with nothing after it
            T = int(t * 10); ahead = [u - T for q in C.m.TR.values() for u in q["t"][bisect.bisect_right(q["t"], T):][:1] if T < u < T + HELD]
            for q in C.m.TR.values():
                n = bisect.bisect_right(q["t"], T)
                for k, L in q.items():
                    if isinstance(L, list): q[k] = L[:n]
            vs = values(C, t, [w for w in want if not on or w[0] not in ("spare_flag_diff", "heavy_in_reach_diff")])
            row["near"] = {"ahead": max([0] + ahead), "n": [n for n in vs if not same(vs[n], vc[n])]}
            rows.append(row)
        res["modes"][mode] = {"over": over, "cuts": rows}
    return res


_IDX = None
def _index():
    global _IDX
    if _IDX is None: _IDX = json.loads(subprocess.check_output(["git", "-C", REPO, "show", "origin/replays:index.json"]))["matches"]
    return _IDX


def _job(rid):
    import traceback
    try: return rid, match(rid, _index())
    except Exception as e: return rid, {"error": f"{type(e).__name__}: {e}", "at": traceback.format_exc()[-900:]}


def run(out, ids=None, first=None, shard=None, jobs=1):
    import common
    allr = sorted(common.replay_ids())
    if ids: allr = [r for r in allr if any(r.startswith(q) for q in ids)]
    if first: allr = allr[::max(1, len(allr) // first)][:first]
    if shard: k, n = map(int, shard.split("/")); allr = allr[k::n]
    if not allr: raise SystemExit("price_cut: no counted match to read (R-460)")
    if jobs > 1:
        with common.pool(jobs) as p: res = dict(p.imap_unordered(_job, allr))
    else: res = dict(map(_job, allr))
    with gzip.open(out, "wt", encoding="utf-8") as fh: json.dump({"about": "The cut test of the price's inputs (tools/golden/price_cut.py)", "seed": SEED, "matches": res}, fh, separators=(",", ":"))
    bad = {r: v for r, v in res.items() if "error" in v}
    print(f"price_cut: {len(res)} matches, {len(bad)} stopped: {out}")
    for r, v in list(bad.items())[:5]: print(r, v["error"], v["at"])
    if bad: raise SystemExit(f"price_cut: {len(bad)} matches stopped (R-460)")


# ---- the tables
def _said(gap): return 100 / (1 + 10 ** (-(gap or 0) / 400))


def _bands(vals):
    """The groups a value falls in: each value of its own where there are seven or fewer, else five by size about nought."""
    have = sorted({v for v in vals if v is not None})
    if len(have) <= 7: return lambda v: "blank" if v is None else f"{v:g}"
    big = sorted(abs(v) for v in vals if v)
    if have[0] < 0 < have[-1]:
        c = big[len(big) // 2] if big else 0
        return lambda v: "blank" if v is None else "0" if v == 0 else (f"{'under -' if v < 0 else 'over '}{c:g}" if abs(v) > c else f"{'-' if v < 0 else ''}{c:g} to 0" if v < 0 else f"0 to {c:g}")
    s = sorted(v for v in vals if v is not None); q = sorted({s[len(s) * k // 4] for k in range(1, 4)})
    return lambda v: "blank" if v is None else next((f"to {c:g}" for c in q if v <= c), f"over {q[-1]:g}")


def _table(rows):
    """[(group, matches, won %, what strength alone says %)] from [(value, won, strength gap)], one a team of a match."""
    band = _bands([v for v, _, _ in rows]); G = collections.defaultdict(list)
    for v, w, g in rows: G[band(v)].append((v, w, _said(g)))
    key = lambda k: (k == "blank", min((v for v, _, _ in G[k] if v is not None), default=0))
    return [(k, len(G[k]), 100 * sum(w for _, w, _ in G[k]) / len(G[k]), sum(s for _, _, s in G[k]) / len(G[k])) for k in sorted(G, key=key)]


def _pull(rows):
    """The group of THIN or more teams that won furthest from what strength says of them."""
    T = [r for r in _table(rows) if r[1] >= THIN]
    return max(T, key=lambda r: abs(r[2] - r[3]), default=None)


def _vote(up):
    """[(match, +1 where the whole record gives the team more, won, strength gap)]: the teams it gives more, each match one vote: won less strength, the 99% range, matches, the word."""
    per = collections.defaultdict(list)
    for r, s_, w, g in up:
        if s_ > 0: per[r].append(100 * w - _said(g))
    e = [sum(v) / len(v) for v in per.values()]; mean = sum(e) / len(e) if e else None
    wide = 2.576 * (sum((v - mean) ** 2 for v in e) / (len(e) - 1) / len(e)) ** 0.5 if len(e) >= THIN else None
    return mean, wide, len(e), "" if mean is None else "thin" if wide is None else "yes" if abs(mean) > wide else "no"


def _shown(v): return "" if v[0] is None else f"{v[0]:+.0f}" + (f" (±{v[1]:.0f})" if v[1] is not None else "") + f" ({v[2]}) {v[3]}"


def read(paths, out_json=None):
    D = {}
    for p in paths:
        with (gzip.open if p.endswith(".gz") else open)(p, "rt", encoding="utf-8") as fh: v = json.load(fh)
        D.update(v.get("matches", v))
    bad = [r for r, v in D.items() if "error" in v]; left = collections.Counter(v["left_out"] for v in D.values() if "left_out" in v)
    G = {r: v for r, v in D.items() if "modes" in v}
    if bad: raise SystemExit(f"price_cut: {len(bad)} matches stopped (R-460)")
    if not G: raise SystemExit("price_cut: no match to read (R-460)")
    print(f"The cut test: {len(G):,} matches" + (f"; left out {dict(left)}" if left else "") + f". {KNOWN[0].upper() + KNOWN[1:]}.\n\nWhat the cut cannot see:")
    for q in NOT_SEEN: print("- " + q)
    res, faults = {"matches": len(G), "modes": {}}, []
    for mode in MODES:
        cuts = sum(len(v["modes"][mode]["cuts"]) for v in G.values()); R = {}
        N = collections.defaultdict(lambda: {"n": 0, "games": set(), "why": collections.Counter(), "amt": [], "blank": 0, "by": collections.Counter(), "up": [], "near": 0, "players": 0, "soon": 0})
        stage = collections.Counter(); val = {t: collections.defaultdict(list) for t in FIXED}; cval = {t: collections.defaultdict(list) for t in FIXED}; at = {t: collections.defaultdict(list) for t in FIXED}; unread = collections.Counter(); ahead = []; pl = 0
        names = []
        for r, v in G.items():
            for c in v["modes"][mode]["cuts"]:
                st = c["t"] // 300; stage[st] += 1; pl += c["dm_players"]; ahead.append(c["near"]["ahead"] / 10)
                for k in c.get("parts_not_read", ()): unread[k] += 1
                for n in c["near"]["n"]: N[n]["near"] += 1
                for n, q in list(c["d"].items()) + [(n, [q[0], q[1], None, q[3], q[2]]) for n, q in c["dm"].items()]:
                    w, k = q[0], q[1]; x = N[n]; x["n"] += 1; x["games"].add(r); x["by"][st] += 1; x["soon"] += q[3]
                    if q[2]:
                        for y in q[2]: x["why"][y] += 1 / len(q[2])
                    else: x["players"] += q[4]
                    for i in (0, 1):
                        if (w[i] is None) != (k[i] is None): x["blank"] += i == 0
                        elif w[i] is not None and w[i] != k[i]:
                            x["amt"].append(abs(w[i] - k[i])); x["up"].append((r, 1 if w[i] > k[i] else -1, v["won"] == i + 1, (v["gap"] or 0) * (1 if i == 0 else -1)))
                if c["t"] in FIXED:
                    for n, q in list(c["v"].items()) + list(c["dmv"].items()):
                        if n not in names: names.append(n)
                        for i in (0, 1):
                            g = (v["gap"] or 0) * (1 if i == 0 else -1); won = v["won"] == i + 1
                            val[c["t"]][n].append((q[0][i], won, g)); cval[c["t"]][n].append((q[1][i], won, g))
                            if None not in (q[0][i], q[1][i]) and q[0][i] != q[1][i]: at[c["t"]][n].append((r, 1 if q[0][i] > q[1][i] else -1, won, g))
        ahead.sort()
        print(f"\n# The switch {mode}: " + ("the price of record's inputs as they are read today" if mode == "off" else "the same inputs on the fit's build, and the fit's own candidates") +
              f"\n{cuts:,} cuts, {cuts / len(G):.0f} a match; by five minutes: " + ", ".join(f"{s * 5} to {s * 5 + 5} min {n:,}" for s, n in sorted(stage.items())) +
              f".\nThe engine takes the track's nearest reading for a second, which lies at most {ahead[-1]:.1f} s after it (the middle cut: {ahead[len(ahead) // 2]:.1f} s); kept in the cut, and counted apart.")
        silent = [n for n in names if not N[n]["n"]]
        un = [c["untold"] for v in G.values() for c in v["modes"][mode]["cuts"] if c.get("untold")]
        print(f"At {len(un)} cuts the bar seen so far of {sum(un)} Monks told neither a backline nor a smite monk; the engine would stop there, and here he is neither.")
        print(f"\n{sum(1 for n in names if N[n]['n'])} of {len(names)} inputs differ (the deaths model's inputs among them, each summed over a team's living players). Told by later seconds = the difference is still "
              f"there on the record cut {SOON} s later. Where it reads higher = the cuts at which the whole record gives a team more than the cut does: each match one vote, the share of those "
              "teams that won less what strength says, with its 99% range; a range that leaves out nought says the later record tells who won, or goes with who is ahead at that second. At 0:00 nobody is ahead, so there it can only be the first.\n\n"
              "| Input | Differs, share of cuts | Told by later seconds | Matches | Usual amount (9 in 10 under) | Blank on one side only | By 5 minutes: share of cuts | Where it reads higher: won less strength, points (matches) | Tells the winner | The same at 0:00 alone | At 5:00 alone | The reading it comes from | Moved by the track's nearest reading alone |\n|" + "---|" * 13)
        for n in sorted(names, key=lambda n: -N[n]["n"]):
            x = N[n]
            if not x["n"]: continue
            a = sorted(x["amt"]); mean, wide, e, told = _vote(x["up"]); first = {t: _vote(at[t][n]) for t in FIXED}
            tot = sum(x["why"].values()); why = "; ".join(f"{k} {100 * q / tot:.0f}%" for k, q in x["why"].most_common(4)) if tot else f"the deaths model's own input: {100 * x['players'] / pl:.1f}% of living players"
            R[n] = {"cuts": x["n"], "share": x["n"] / cuts, "later": 1 - x["soon"] / x["n"], "matches": len(x["games"]), "median": a[len(a) // 2] if a else None, "p90": a[len(a) * 9 // 10] if a else None, "blank": x["blank"],
                    "by_stage": {s: x["by"][s] / stage[s] for s in sorted(stage)}, "higher": {"points": mean, "range": wide, "matches": e, "tells": told}, "at": first, "why": dict(x["why"]), "near": x["near"]}
            print(f"| {n} | {100 * x['n'] / cuts:.1f}% | {100 - 100 * x['soon'] / x['n']:.0f}% | {len(x['games']):,} | " + (f"{a[len(a) // 2]:.3g} ({a[len(a) * 9 // 10]:.3g})" if a else "") + f" | {x['blank']:,} | " + ", ".join(f"{100 * x['by'][s] / stage[s]:.0f}%" for s in sorted(stage)) +
                  " | " + ("" if mean is None else f"{mean:+.0f}" + (f" (±{wide:.0f})" if wide is not None else "") + f" ({e})") + f" | {told} | {_shown(first[0])} | {_shown(first[300])} | {why} | {100 * x['near'] / cuts:.1f}% |")
        print("\nThe same at every cut: " + ", ".join(silent) + ".")
        only = [n for n in silent if N[n]["near"]]
        if only: print("Of these, moved by the track's nearest reading: " + ", ".join(f"{n} {100 * N[n]['near'] / cuts:.1f}%" for n in only) + ".")
        if unread: print(f"Parts that could not be tried alone: {dict(unread)}")
        L = {}
        print("\n## Its value at 0:00 and 5:00 against who won\nFor each input that differs: the share of teams that won by its value on the whole record, with what the strength gap alone says of the same teams; then the same for the value of the cut record.")
        for n in sorted((n for n in names if N[n]["n"]), key=lambda n: -max(abs(p[2] - p[3]) if (p := _pull(val[t][n])) else 0 for t in FIXED)):
            L[n] = {}
            print(f"\n**{n}**")
            for t in FIXED:
                a, b = _table(val[t][n]), _table(cval[t][n]); L[n][t] = {"whole": a, "cut": b}
                say = lambda T: "; ".join(f"{k}: won {w:.0f}%, strength {s:.0f}% ({c}{', beyond chance' if c >= THIN and abs(w - s) > 2.576 * (max(s * (100 - s), 1) / c) ** 0.5 else ''})" for k, c, w, s in T)
                print(f"- {t // 60}:{t % 60:02d} whole: {say(a)}\n- {t // 60}:{t % 60:02d} cut: {say(b)}")
        res["modes"][mode] = {"cuts": cuts, "differ": R, "silent": silent, "winners": L, "ahead_max_s": ahead[-1]}
        for n in MUST_CATCH[mode]:
            if not N[n]["n"]: faults.append(f"{n} was not caught (switch {mode})")
        for n in MUST_BE_SILENT.get(mode, ()):
            if N[n]["n"]: faults.append(f"{n}, which reads only the living, differs at {N[n]['n']} cuts (switch {mode})")
    print("\n# The test on itself\n" + ("FAILED: " + "; ".join(faults) if faults else "Passed: it catches no_res_dead_diff, res_ready_own and res_ready_enemy, and is silent on alive_diff with the switch off."))
    if out_json: json.dump(dict(res, test=faults or "passed"), open(out_json, "w"), indent=1)
    if faults: raise SystemExit("price_cut: the test failed on itself")


def check(ids):
    """The harness against itself (see the head)."""
    import common, features as F
    from replaylib import Match
    from state import GameState
    from scoreboard import Scoreboard
    idx = _index(); fail = 0
    for rid in [r for r in idx if any(r.startswith(q) for q in ids)]:
        o, x = load(rid, idx); uses = first_use(o)
        for mode in MODES:
            on = mode == "on"; common.FIT_BUILD = on
            st = GameState(Match.from_branch(rid))
            if on: F.mend_living(st)
            sb = Scoreboard(st); rows = {(r["team"], r["t"]): r for r in F.table(st, sb)}
            W = Side(*cut(o, x, None, uses), on, True); want = inputs(on); ts = seconds(rid, W.st.end - 2); n = k = late = order = 0
            for t in ts:
                v = values(W, t, want)
                for name, q in v.items():
                    for i, tm in enumerate(W.st.teams):
                        n += 1
                        if not same(q[i], rows[(W.m.tag[tm], t)][name]): k += 1; print("  not the table's:", mode, t, name, q[i], rows[(W.m.tag[tm], t)][name]) if k < 6 else None
            t = ts[len(ts) // 2]; C = Side(*cut(o, x, t, uses), on, dg=degen_to(W, t)); causes(W, C, t, want, values(W, t, want), values(C, t, want))
            b = values(W, t, want); order = sum(1 for q in b if not same(b[q], tuple(rows[(W.m.tag[tm], t)][q] for tm in W.st.teams)))      # the parts put in the whole's place are all taken out again
            E = Side(*_late(o, x, uses), on)
            for t in ts:
                v, w = values(E, t, want), values(W, t, want); late += sum(1 for q in v if not same(v[q], w[q]))
            print(f"{rid[:8]} switch {mode}: {n:,} values, {k} not the table's; {late} moved by a cut after the end; {order} moved by the parts' swap"); fail += k + late + order
    if fail: raise SystemExit("price_cut: the harness does not read what the engine reads")


def _late(o, x, uses):
    """The record cut two minutes after its last second: everything is in it, so nothing may move. The totals and the result's place are the stored ones."""
    end = int(max(e[0] for e in o["ev"]) / 10) + 120
    q, y = cut(o, x, end, uses)
    q["meta"]["match_length_s"] = o["meta"]["match_length_s"]; q["objectives"]["match_results"] = (o.get("objectives") or {}).get("match_results") or []
    q["tracks"] = {a: dict(v) for a, v in o["tracks"].items()}
    return q, y


if __name__ == "__main__":
    a = sys.argv[1:]; opt = lambda k: a[a.index(k) + 1] if k in a else None
    if a[:1] == ["run"] and len(a) > 1: run(a[1], (opt("--ids") or "").split(",") if opt("--ids") else None, int(opt("--first") or 0) or None, opt("--shard"), int(opt("--jobs") or 1))
    elif a[:1] == ["read"] and len(a) > 1: read([q for i, q in enumerate(a) if i and q != "--json" and a[i - 1] != "--json"], opt("--json"))
    elif a[:1] == ["check"] and len(a) > 1: check(a[1:])
    else: sys.exit(__doc__)
