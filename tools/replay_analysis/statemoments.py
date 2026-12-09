"""Moments found from the state changing, "nothing done" among them (engine round 4, piece 4; Fable Analysis 25's `fa25-round-list.md`,
specification 2, head 3, and `fa25-parallel.md`, piece 4; R-1067, R-1070).

Facts only: no play is added or moved, no card, no wording, and nothing reads them (R-496). Nothing is read past `Moments.over`; a death before
the match clock is no death (J1). A moment needs 20 s of match left. Agents are agent numbers; the joiner turns them into role names at storage.

The four kinds, as head 3 fixes them (team `tm` is the team whose moment it is):
  job      a group's `job_carrier_out` becomes tm's, or stops being tm's, and stays so 20 s (R-1080). The group is followed from stretch to stretch by
           the players it shares: one that splits goes on in each part and one that merges in the merged group, so a take is the job arising
           where no group it came from held it, and a loss is the job gone from every group it goes on in.
  flag     (B) tm's cap with their flag not in: a run of theirs set off and not ended (decision B, R-546);
           (A) their runner's set-off with no runner of tm's out (decision A, R-548; `run_starts` through `jobs._flag_rows`); once their cap
               lands it carries `flag_waiting_at_their_cap` (the scoreboard's `backup_flag` one second before it) with T1's size;
           (hand) tm's flag in hand at the stand while tm cannot cap (R-482);
           (boost) their boost inside 60 s with tm's flag not in and no run of tm's out.
  free     a player of tm turns `back` (piece 1's why) while tm's flag is at home.
  nothing  (a) as amended by Fable Analysis 25 on T1: at every cap of tm's with a run of theirs out, or their flag landed in the 15 s before
               (our overcap), no player of tm's set off (the engine's set-off, R-548) from before the cap to 10 s after it (his 10 s, R-1057).
               Stored: `tally_before` (tm's highest `lead_value` in the 30 s before the cap), its band (under 0.6; 0.6 to 1.3; 1.3 or more),
               `their_flag` (on its way, just in) and T1's reading by band (`hyp`). No 1.5-flag line and no stay;
           (b) a job moment where tm takes the job (R-457's ratios with the weapon carrier out, R-1064), the job held 20 s and no kill attempt
               or pressure attempt of tm's on that group's players; `two_more`: whether tm also held `job_two_more` (piece 1) on that line;
           (c) a free moment with no pickup of tm's flag by anyone in 20 s;
           (d) a group of tm's outnumbered by two or more for 20 s, with no attempt by it, not moving toward its own ground (its players' mean
               distance to their own base falls by less than FIGHT_CLOSE), and none of them in a split's defence (piece 1's why `defending`).
           A "nothing" moment stands at the end of its window (the second the thing was not done by); its cause is the cause of the moment it
           follows (`follows`).
  on_our_ground (kind 5, from C40's H19b) a player or group of theirs in tm's base or pit (`Moments.in_base_of`) for 20 s (R-1080) with no split
           record of `Moments.attempts` on him and no push play of theirs ("push flagger", "flagger pushed") over those seconds; the moment stands 20 s after it began.
           A main team push record is no push play (his co-ordinator's answer, decided by Claude): each moment names the push records of
           theirs it falls in (`push_record`), or None.
           Counted first: over one a match-minute, the reading stops and says so.

Each moment: tm, t, kind, sub, what (the field that changed, from and to), cause (every event in the 5 s before: a death, a res, a pickup, a
put-down, a cap, a set-off, a player joining or leaving the group; newest first), tested (the tested readings 1, 5, 7 and 8 whose spot stands
within 5 s: reading, id, second), stretch (the index of the state stretch it opens or stands in).

In code: find(M, state, attempts, pressure, plays) -> list. `state` is the joiner's list of stretches {"t0", "t1", "groups", "away", "flags",
"stand", "can_cap", "defender"} in the shapes of pieces 1 (situation.groups_at, away_at) and 2 (flagstate.flag_at); the lead and the boost clocks
are read at need from flagstate.flag_at. A state that cannot be read stops the reading (R-460)."""
import bisect, collections
from common import FIGHT_CLOSE, BOOST_EVERY

JOB_STAYS_S = 20            # head 3, 1: the job changes and stays 20 s (R-1080: 10 s is too quick to be a moment; his called jobs held a median 14 s
                            # unbroken in the stored state, 44 s over gaps of 12 s or less, so nothing above the floor of 20; the day review, Part C 6)
NOTHING_S = 20              # head 3, 4 (b) to (d): held 20 s with nothing done
SENT_S = 10                 # head 3, 4 (a): no set-off in 10 s after the cap
OVERCAP_S = 15              # 4 (a) as amended: their flag landed in the 15 s before our cap (our overcap)
TALLY_BEFORE_S = 30         # 4 (a): our highest tally in the 30 s before the cap (T1, section 3c)
T1_BANDS = (0.6, 1.3)       # 4 (a): its bands, under 0.6; 0.6 to 1.3; 1.3 or more (Fable Analysis 25 on T1)
T1_HYP = {"under 0.6": {"id": "T1", "reads": "holds", "words": "running again at once holds on flags, their boosts and our own deaths"},
          "0.6 to 1.3": {"id": "T1", "reads": "a trade", "words": "running again buys flags for two minutes, staying buys kills: no better call"},
          "1.3 or more": {"id": "T1", "reads": "too few", "words": "too few spots to read"}}
T1_WAITING = {"id": "T1", "words": "our flag waiting at the stand when theirs lands: about 0.36 flags ahead at two and at four minutes, our cap about 40 s sooner",
              "source": "t1-power-running.md, section 1 and 6"}
GROUND_S = 20               # kind 5: in our base or pit for 20 s (R-1080; the stays he called in the three commentary games lasted 20 to 332 s,
                            # the shortest 20 s, median 47; the day review, Part C 6)
GROUND_STOP = 1             # kind 5: over one a match-minute, stop and report
PUSH_PLAYS = ("push flagger", "flagger pushed")
BOOST_NEAR_S = 60           # head 3, 2: their boost inside 60 s
NOT_READY = {("nothing", "a"), ("flag", "A"), ("nothing", "c")}   # (kind, sub) not ready (R-496; Fable Analysis 27's digest, section 4): capped and
                            # nobody sent, their runner set off with none of ours out, free with the flag at home and no pickup. Still recorded; nothing
                            # reads this or them, no count of them goes to him, and item 12's decisions replace them (not mended). A marker only.
CAUSE_S = 5                 # the cause: the events in the 5 s before
TESTED_S = 5                # the tested readings standing within 5 s
LEFT_S = 20                 # a moment needs 20 s of match left
OUTNUMBERED = 2             # head 3, 4 (d): outnumbered by two or more
TESTED_READINGS = {"the answer to a split": 1, "our flag in, theirs on its way": 5, "a numbers edge and their monks' energy": 7}
AT_HOME, IN_HAND = "at home", "at the stand in hand"       # piece 2's standings: at home, carried, at the stand in hand, on the ground


def _k(d, tm):
    """A team's entry of a dict keyed by team, whether the keys are numbers or strings (a state read back from JSON)."""
    if d is None: return None
    return d[tm] if tm in d else d.get(str(tm))


def _job(v):
    """job_carrier_out as 1, 2, "both" or "none" (piece 1)."""
    if v in (1, 2, "both", "none"): return v
    if v in ("1", "2"): return int(v)
    raise ValueError(f"statemoments: a group's job_carrier_out reads {v!r}, not 1, 2, 'both' or 'none' (piece 1's shape; R-460)")


def _members(g, tm=None):
    ids = g.get("ids")
    if ids is None: raise ValueError("statemoments: a group without `ids` (piece 1's shape; R-460)")
    if tm is not None: return set(_k(ids, tm) or ())
    return set(_k(ids, 1) or ()) | set(_k(ids, 2) or ())


class _State:
    """The stretches, checked, with each group followed into the next stretch by the players it shares. A stretch [t0, t1] is read in whole
    seconds: it holds from t0 to t1 + 1."""
    KEYS = ("t0", "t1", "groups", "away", "flags", "stand", "can_cap")

    def __init__(self, state, over):
        if not state: raise ValueError("statemoments: no state stretches (R-460)")
        for i, s in enumerate(state):
            miss = [k for k in self.KEYS if k not in s]
            if miss: raise ValueError(f"statemoments: stretch {i} has no {', '.join(miss)} (pieces 1 and 2's shapes; R-460)")
        self.S = sorted(state, key=lambda s: s["t0"])
        self.t0 = [s["t0"] for s in self.S]
        self.over = over
        self.mem = [[_members(g) for g in s["groups"]] for s in self.S]
        self._succ = {}

    def at(self, t):
        """The index of the stretch holding second t, or None."""
        i = bisect.bisect_right(self.t0, t) - 1
        if i < 0 or t >= self.S[i]["t1"] + 1: return None
        return i

    def succ(self, i, j):
        """The group of stretch i + 1 sharing most players with group j of stretch i (None when it shares none)."""
        k = (i, j)
        if k not in self._succ:
            if i + 1 >= len(self.S): self._succ[k] = None
            else:
                a = self.mem[i][j]
                best = max(range(len(self.mem[i + 1])), key=lambda x: (len(a & self.mem[i + 1][x]), -x), default=None)
                self._succ[k] = best if best is not None and a & self.mem[i + 1][best] else None
        return self._succ[k]

    def pred(self, i, j):
        """The group of stretch i - 1 sharing most players with group j of stretch i (None when it shares none)."""
        if i == 0: return None
        a = self.mem[i][j]
        best = max(range(len(self.mem[i - 1])), key=lambda x: (len(a & self.mem[i - 1][x]), -x), default=None)
        return best if best is not None and a & self.mem[i - 1][best] else None

    def children(self, i, j):
        """The groups of stretch i + 1 that carry group j on: the one sharing most of its players, and every group whose own largest share of
        players came from it (a group that splits goes on in each of its parts; one that merges goes on in the merged group)."""
        if i + 1 >= len(self.S): return set()
        out = {x for x in range(len(self.mem[i + 1])) if self.pred(i + 1, x) == j}
        s = self.succ(i, j)
        if s is not None: out.add(s)
        return out

    def reach(self, i, js, until):
        """Every (stretch, group) carrying on groups `js` of stretch i, through `until`."""
        nodes = front = {(i, j) for j in js}
        while front and self.S[i]["t1"] + 1 < until:
            front = {(i + 1, c) for _, b in front for c in self.children(i, b)}; i += 1
            nodes = nodes | front
        return nodes

    def hold(self, i, j, until, keep):
        """Does `keep(stretch, group)` hold from group j of stretch i, along some line of the groups that carry it on, through `until`? Returns
        (every (stretch, group) on the lines that hold, the last stretch's groups), or None when it fails on every line or the state ends first."""
        if not keep(i, j): return None
        nodes = front = {(i, j)}
        while self.S[next(iter(front))[0]]["t1"] + 1 < until:
            front = {(a + 1, c) for a, b in front for c in self.children(a, b) if keep(a + 1, c)}
            if not front: return None
            nodes = nodes | front
        return nodes, front


def _flag_of(s, tm):
    """Team tm's live flag in a stretch (piece 2's `flags`), or None."""
    return next((f for f in s["flags"] if f.get("tm") in (tm, str(tm))), None)


def _flag_at():
    try:
        from flagstate import flag_at
    except ImportError as e:
        raise ImportError(f"statemoments: the lead and the boost clocks are read from flagstate.flag_at (piece 2), which is not here: {e} (R-460)")
    return flag_at


def _runs(M):
    """The engine's flag rows (jobs._flag_rows: each run with its set-off `off`, R-498 and R-548; the pickup second when it has none, as jobs.py
    reads it), as (tm, off, end, row)."""
    import jobs
    out = []
    for f in jobs._flag_rows(M):
        off = f.get("off", f["s0"])
        out.append((f["tm"], off, f.get("e"), f))
    return out


def _out_at(R, tm, t):
    """Is a run of team tm out at second t (set off by t, not ended by t)."""
    return any(k == tm and off <= t and (e is None or e > t) for k, off, e, _ in R)


def _events(M, R):
    """Every event a cause can be: (t, kind, team, agent). Deaths and res from the alive record (a death before the clock is none), pickups and
    put-downs from the flag lives, caps, set-offs."""
    st, m, over, T = M.st, M.m, M.over, M.T
    ev = []
    for a in m.PL:
        tm = m.team(a)
        for td in st.death_times.get(a, ()):
            if 0 <= td < over: ev.append((td, "death", tm, a))
        al = M.AL[a]
        for t in range(1, min(int(over), T) + 1):
            if al[t] and not al[t - 1] and any(0 <= td < t for td in st.death_times.get(a, ())): ev.append((t, "res", tm, a))
    for L in M.flag_lives():
        for c in L["carries"]:
            if 0 <= c[1] < over: ev.append((c[1], "pickup", L["team"], c[0]))
            if c[2] is not None and 0 <= c[2] < over and not (L["how"] == "captured" and L["end"] is not None and abs(c[2] - L["end"]) < 0.5):
                ev.append((c[2], "put-down", L["team"], c[0]))
    for ct, tm in st.caps:
        if 0 <= ct < over: ev.append((ct, "cap", tm, None))
    for tm, off, e, f in R:
        if f.get("off") is not None and 0 <= off < over: ev.append((off, "set-off", tm, f.get("runner_id")))
    return sorted(ev, key=lambda x: x[0])


def _cause(EV, evt, t, S=None, i=None, j=None):
    """Every event in the CAUSE_S before t, newest first; with a group (stretch i, group j), the players who joined or left it at a stretch
    boundary inside the window."""
    lo = bisect.bisect_left(evt, t - CAUSE_S); hi = bisect.bisect_right(evt, t)
    out = [{"t": round(x[0], 1), "kind": x[1], "tm": x[2], "agent": x[3]} for x in EV[lo:hi]]
    if S is not None and i is not None:
        ci, cj = i, j
        while ci > 0 and S.S[ci]["t0"] >= t - CAUSE_S:
            pj = S.pred(ci, cj)
            now = S.mem[ci][cj]; before = S.mem[ci - 1][pj] if pj is not None else set()
            for a in sorted(now - before): out.append({"t": S.S[ci]["t0"], "kind": "joined the group", "tm": None, "agent": a})
            for a in sorted(before - now): out.append({"t": S.S[ci]["t0"], "kind": "left the group", "tm": None, "agent": a})
            if pj is None: break
            ci, cj = ci - 1, pj
    out.sort(key=lambda x: -x["t"])
    return out


def _tested(M, plays, attempts):
    """[(second, reading, id)] of the tested readings 1, 5, 7 (on the plays) and 8 (the match's `tested_after_cap`: taken from M._tested_after_cap
    where the joiner has set it, else read again with tested.after_cap, which changes nothing)."""
    rid8 = M.m.o["meta"]["id"][:8]
    out = []
    for p in plays:
        tc = p.get("tested_call")
        if not isinstance(tc, dict): continue
        n = TESTED_READINGS.get(tc.get("reading"))
        if n == 5:
            for c in tc.get("caps", ()): out.append((c["cap"], 5, f"{p['id']}#cap-{c['cap']}"))
        elif n in (1, 7): out.append((p["t0"], n, p["id"]))
    rows = getattr(M, "_tested_after_cap", None)
    if rows is None:
        import tested
        rows = tested.after_cap(M, attempts)
    for r in rows: out.append((r["cap"], 8, f"{rid8}-after_cap-{r['tm']}-{r['cap']}"))
    return sorted(out)


def _near(TS, t):
    return [{"reading": n, "id": i, "t": s} for s, n, i in TS if abs(s - t) <= TESTED_S]


def find(M, state, attempts, pressure, plays):
    """The moments of the match from the state changing (head 3), sorted by second. See the module's head for the kinds and fields."""
    st, over = M.st, M.over
    S = _State(state, over)
    R = _runs(M)
    EV = _events(M, R); evt = [x[0] for x in EV]
    TS = _tested(M, plays, attempts)
    ATT = sorted([(x["t"], x["tm"], x["id"]) for x in list(attempts or ()) + list(pressure or ())])
    att_t = [x[0] for x in ATT]
    flag_at = _flag_at()
    base = {tm: st.geo.base[tm] for tm in st.teams}
    out = []

    def ok(t): return 0 <= t <= over - LEFT_S

    def add(tm, t, kind, sub, what, cause, i, **kw):
        rec = {"tm": tm, "t": round(t, 1), "kind": kind, "sub": sub, "what": what, "cause": cause, "tested": _near(TS, t), "stretch": i}
        rec.update(kw); out.append(rec); return rec

    def attempted(tm, path, a, b):
        """A kill attempt or pressure attempt by tm in [a, b) on a player of the other team in the followed group at that second."""
        for x in ATT[bisect.bisect_left(att_t, a):bisect.bisect_left(att_t, b)]:
            if x[1] != tm: continue
            if any(S.S[p[0]]["t0"] <= x[0] <= S.S[p[0]]["t1"] + 1 and x[2] in _members(S.S[p[0]]["groups"][p[1]], 3 - tm) for p in path): return True
        return False

    # ---- on_our_ground (kind 5, from C40, H19b): a player or group of theirs in our base or pit for 20 s with no split record and no push play
    # over those seconds; counted first, and over one a match-minute the reading stops (Fable Analysis 25)
    cover = collections.defaultdict(list)                  # agent -> [(from, to)] on split records (a main team push record is no push play)
    for x in M.attempts():
        if x["kind"] != "split": continue
        for a, mm in zip(x["ids"], x["members"]): cover[a] += [tuple(z) for z in (mm.get("spans") or [[mm["from"], mm["to"]]])]      # his own spells where the record keeps them (step 6a)
    pushes = [(p["tm"], p["t0"], p["t1"]) for p in plays if p.get("play") in PUSH_PLAYS]
    mpush = [x for x in M.attempts() if x["kind"] == "push"]   # main team push records: they rule nothing out, each moment names the one it falls in
    for tm in st.teams:
        foe, runs_ = 3 - tm, []
        for b in st.players[foe]:
            u0 = None
            for u in range(0, int(over) + 2):
                on = u <= over and b in M.in_base_of(tm, min(u, M.T)) and not any(s_ <= u <= e_ for s_, e_ in cover[b]) \
                    and not any(k == foe and s_ <= u <= e_ for k, s_, e_ in pushes)
                if on and u0 is None: u0 = u
                if not on and u0 is not None:
                    if u - u0 >= GROUND_S: runs_.append((u0, u, b))
                    u0 = None
        runs_.sort()
        while runs_:                                        # players whose stays overlap are one group
            g = [runs_.pop(0)]
            while runs_ and runs_[0][0] < max(x[1] for x in g): g.append(runs_.pop(0))
            t = g[0][0] + GROUND_S
            if not ok(t): continue
            ag, a0, a1 = sorted({x[2] for x in g}), g[0][0], max(x[1] for x in g)
            pr = [x for x in mpush if x["tm"] == foe and any(mm["from"] <= a1 and mm["to"] >= a0 for b, mm in zip(x["ids"], x["members"]) if b in ag)]
            add(tm, t, "on_our_ground", "theirs in our base or pit, no split, no push play", {"field": "their players in our base or pit", "from": a0, "to": a1,
                "agents": ag, "push_record": [{"t_in": x["t_in"], "t1": x["t1"], "ids": list(x["ids"])} for x in pr] or None}, _cause(EV, evt, t), S.at(t))
    n5 = sum(1 for r in out if r["kind"] == "on_our_ground")
    if n5 > GROUND_STOP * over / 60:
        raise ValueError(f"statemoments: on_our_ground fires {n5} times in {over / 60:.1f} match-minutes, over {GROUND_STOP} a minute: stopped and reported (Fable Analysis 25)")

    # ---- job: a group's job_carrier_out becomes tm's or stops being tm's, and stays 20 s (R-1080). The group is followed by the players it shares
    # (`_State.children`): a take is the job arising where none of the groups it came from held it; a loss, the job gone from every group a group
    # goes on in (a part splitting off without the job, while the rest keeps it, is no loss)
    J = lambda a, b: _job(S.S[a]["groups"][b].get("job_carrier_out"))
    def J2(a, b):
        g = S.S[a]["groups"][b]
        if "job_two_more" not in g: raise ValueError("statemoments: a group without `job_two_more` (piece 1's shape as amended by Fable Analysis 25; R-460)")
        return _job(g["job_two_more"])
    jobs_ = []
    for i in range(1, len(S.S)):
        t = S.S[i]["t0"]
        if not ok(t): continue
        par = collections.defaultdict(set)
        for pj in range(len(S.S[i - 1]["groups"])):
            for c in S.children(i - 1, pj): par[c].add(pj)
        for tm in st.teams:
            for j in range(len(S.S[i]["groups"])):            # takes
                if J(i, j) != tm or any(J(i - 1, x) == tm for x in par[j]): continue
                if S.hold(i, j, t + JOB_STAYS_S, lambda a, b: J(a, b) == tm) is None: continue
                pj = S.pred(i, j); g = S.S[i]["groups"][j]
                rec = add(tm, t, "job", "takes", {"field": "job_carrier_out", "from": "none" if pj is None else J(i - 1, pj), "to": tm, "place": g.get("place"),
                          "ground": g.get("ground")}, _cause(EV, evt, t, S, i, j), i)
                jobs_.append((rec, i, j))
            for pj in range(len(S.S[i - 1]["groups"])):       # losses
                ch = S.children(i - 1, pj)
                if J(i - 1, pj) != tm or any(J(i, c) == tm for c in ch): continue
                if any(J(a, b) == tm for a, b in S.reach(i, ch, t + JOB_STAYS_S)): continue
                j = S.succ(i - 1, pj); g = S.S[i]["groups"][j] if j is not None else S.S[i - 1]["groups"][pj]
                add(tm, t, "job", "loses", {"field": "job_carrier_out", "from": tm, "to": J(i, j) if j is not None else "none (the group is gone)", "place": g.get("place"),
                    "ground": g.get("ground")}, _cause(EV, evt, t, S, i, j) if j is not None else _cause(EV, evt, t), i)

    # ---- nothing (b): the job taken, held 20 s, no attempt by that side on that group
    for rec, i, j in jobs_:
        if rec["sub"] != "takes": continue
        tm, t = rec["tm"], rec["t"]
        if not ok(t + NOTHING_S): continue
        h = S.hold(i, j, t + NOTHING_S, lambda a, b: J(a, b) == tm)
        if h is None or attempted(tm, h[0], t, t + NOTHING_S): continue
        two = S.hold(i, j, t + NOTHING_S, lambda a, b: J(a, b) == tm and J2(a, b) == tm) is not None
        add(tm, t + NOTHING_S, "nothing", "b: the job held, no kill attempt", {"field": "kill attempts", "from": t, "to": t + NOTHING_S, "place": rec["what"]["place"],
            "two_more": two}, rec["cause"], S.at(t + NOTHING_S), follows={"kind": "job", "t": t})

    # ---- flag (B): our cap with their flag not in. nothing (a): at every cap of ours with a run of theirs out, or their flag landed in the 15 s
    # before (our overcap), no player of ours set off from before the cap to 10 s after it (Fable Analysis 25 on T1; no 1.5-flag line, no stay)
    for c, tm in st.caps:
        if not ok(c): continue
        foe = 3 - tm
        theirs = [(off, e) for k, off, e, _ in R if k == foe and off <= c and (e is None or e > c)]
        landed = [x for x, k in st.caps if k == foe and c - OVERCAP_S <= x < c]
        rec = None
        if theirs:
            prev = st.stand_owner(c - 0.05)[0]
            rec = add(tm, c, "flag", "B: our cap, their flag not in", {"field": "stand", "from": prev or 0, "to": tm, "their_off": min(o for o, _ in theirs)},
                      _cause(EV, evt, c), S.at(c))
        elif not landed: continue
        if not ok(c + SENT_S): continue
        if any(k == tm and off <= c + SENT_S and (e is None or e > c) for k, off, e, _ in R): continue      # a runner of ours out at the cap, or set off within 10 s
        tb = [v for v in (M.lead_value(tm, u) for u in range(max(int(c) - TALLY_BEFORE_S, 0), max(int(c), 0))) if v is not None]
        what = {"field": "set-off", "from": c, "to": c + SENT_S, "their_flag": "on its way" if theirs else "just in"}
        if tb:
            v = round(max(tb), 2); band = "under 0.6" if v < T1_BANDS[0] else "0.6 to 1.3" if v < T1_BANDS[1] else "1.3 or more"
            what.update(tally_before=v, band=band, hyp=dict(T1_HYP[band], source="t1-power-running.md, section 3c"))
        else:
            what.update(tally_before=None, band=None, not_read="Moments.lead_value gives no tally in the 30 s before the cap (R-408)")
        add(tm, c + SENT_S, "nothing", "a: capped, nobody sent", what, rec["cause"] if rec else _cause(EV, evt, c), S.at(c + SENT_S),
            follows={"kind": "flag" if rec else "cap, their flag just in", "t": round(c, 1)})

    # ---- flag (A): their set-off with no runner of ours out
    for foe, off, e, f in R:
        if f.get("off") is None or not ok(off): continue
        tm = 3 - foe
        if _out_at(R, tm, off): continue
        cap = next((x for x, k in st.caps if k == foe and e is not None and abs(x - e) <= 1), None)
        w = {"field": "their run", "from": "not out", "to": "set off", "runner": f.get("runner_id"), "their_cap": cap}
        if cap is None: w.update(flag_waiting_at_their_cap=None, not_read="their run did not end in a cap")
        elif cap > over: w.update(flag_waiting_at_their_cap=None, not_read="their cap is past the match's end")
        else:
            if M.sb is None: raise ValueError("statemoments: Moments has no scoreboard, so the flag waiting at their cap cannot be read (R-460)")
            w.update(flag_waiting_at_their_cap=bool(M.sb.at(max(int(cap) - 1, 0))[M.m.tag[tm]]["backup_flag"]), size=T1_WAITING)
        add(tm, off, "flag", "A: their runner set off, none of ours out", w, _cause(EV, evt, off), S.at(off))

    # ---- flag (hand): a flag in hand at the stand that cannot cap (R-482)
    for i, s in enumerate(S.S):
        t = s["t0"]
        if not ok(t): continue
        for tm in st.teams:
            f = _flag_of(s, tm)
            now = f is not None and f.get("standing") == IN_HAND and _k(s["can_cap"], tm) is False
            if not now: continue
            if i > 0:
                p = _flag_of(S.S[i - 1], tm)
                if p is not None and p.get("standing") == IN_HAND and _k(S.S[i - 1]["can_cap"], tm) is False: continue
            add(tm, t, "flag", "hand: in hand at the stand, cannot cap", {"field": "flag standing", "from": None if i == 0 or _flag_of(S.S[i - 1], tm) is None
                else _flag_of(S.S[i - 1], tm).get("standing"), "to": IN_HAND, "carrier": f.get("carrier")}, _cause(EV, evt, t), i)

    # ---- flag (boost): their boost inside 60 s, our flag not in and no run of ours out
    for i, s in enumerate(S.S):
        own, since = s["stand"][0], s["stand"][1]
        if not own: continue
        tm = 3 - own
        k0 = max(1, int((s["t0"] + BOOST_NEAR_S - since) // BOOST_EVERY))
        for k in range(k0, k0 + 3):
            t = since + k * BOOST_EVERY - BOOST_NEAR_S
            if t < s["t0"] or t > s["t1"]: continue
            if not ok(t) or _out_at(R, tm, t): continue
            f = _flag_of(s, tm)
            if f is not None and f.get("standing") == IN_HAND: continue
            b = _k(flag_at(M, int(t))["boost_in"], own)
            if b is None or not (0 < b <= BOOST_NEAR_S): continue
            add(tm, t, "flag", "boost: their boost inside 60 s, our flag not in", {"field": "their boost", "from": b + 1, "to": b, "flag": None if f is None else f.get("standing")},
                _cause(EV, evt, t), i)

    # ---- free: a player turns back with his team's flag at home; then nothing (c)
    pick = collections.defaultdict(list)
    for x in EV:
        if x[1] == "pickup": pick[x[2]].append(x[0])
    for i, s in enumerate(S.S):
        t = s["t0"]
        if not ok(t): continue
        for a, w in s["away"].items():
            if (w or {}).get("why") != "back": continue
            a = int(a)
            pw = None if i == 0 else (_k(S.S[i - 1]["away"], a) or {}).get("why")
            if pw == "back": continue
            tm = M.m.team(a)
            f = _flag_of(s, tm)
            if f is None or f.get("standing") != AT_HOME: continue
            rec = add(tm, t, "free", "back with the flag at home", {"field": "away", "agent": a, "from": pw or "in the group", "to": "back"}, _cause(EV, evt, t), i)
            if not ok(t + NOTHING_S): continue
            if any(t < u <= t + NOTHING_S for u in pick[tm]): continue
            add(tm, t + NOTHING_S, "nothing", "c: free, flag at home, no pickup", {"field": "pickup", "from": t, "to": t + NOTHING_S, "agent": a}, rec["cause"],
                S.at(t + NOTHING_S), follows={"kind": "free", "t": t})

    # ---- nothing (d): a group outnumbered by two or more for 20 s, not attacking, not leaving, not a split's defence
    def short(g, tm): return len(_members(g, tm)) >= 1 and len(_members(g, tm)) <= len(_members(g, 3 - tm)) - OUTNUMBERED

    def home_d(i, ids):
        """The mean distance of the group's living players of tm to their own base, at the start of stretch i."""
        u = min(max(int(S.S[i]["t0"]), 0), M.T)
        v = [((M.P[a][u][0] - base[tm][0]) ** 2 + (M.P[a][u][1] - base[tm][1]) ** 2) ** 0.5 for a in ids if M.AL[a][u] and M.P[a][u]]
        return sum(v) / len(v) if v else None

    def _last(front, tm):
        """The last stretch of a line that held, with tm's players in its groups."""
        i = next(iter(front))[0]
        return i, set().union(*(_members(S.S[a]["groups"][b], tm) for a, b in front))

    for i, s in enumerate(S.S):
        t = s["t0"]
        if not ok(t + NOTHING_S): continue
        for j, g in enumerate(s["groups"]):
            for tm in st.teams:
                if not short(g, tm): continue
                pj = S.pred(i, j) if i > 0 else None
                if pj is not None and short(S.S[i - 1]["groups"][pj], tm): continue
                if any((_k(s["away"], a) or {}).get("why") == "defending" for a in _members(g, tm)): continue
                h = S.hold(i, j, t + NOTHING_S, lambda a, b: short(S.S[a]["groups"][b], tm))
                if h is None or attempted(tm, h[0], t, t + NOTHING_S): continue
                d0 = home_d(i, _members(g, tm)); d1 = home_d(*_last(h[1], tm))
                if d0 is None or d1 is None: continue
                if d0 - d1 >= FIGHT_CLOSE: continue
                carrying = sorted(a for a in _members(g, tm) if a in set(st.carrier(t)))
                add(tm, t + NOTHING_S, "nothing", "d: outnumbered, neither attacking nor leaving",
                    {"field": "numbers", "from": t, "to": t + NOTHING_S, "own": len(_members(g, tm)), "theirs": len(_members(g, 3 - tm)), "place": g.get("place"),
                     "carrying": carrying}, _cause(EV, evt, t, S, i, j), S.at(t + NOTHING_S), follows={"kind": "outnumbered", "t": t})

    out.sort(key=lambda r: (r["t"], r["tm"], r["kind"]))
    return out
