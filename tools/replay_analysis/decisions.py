"""Each decision read by what it did to the numbers (round 5, item 12; R-1084; brief-r5-12, Fable Analysis 27's digest of the second batch,
7 December 2026, section 5). A stored record only: no play reads it, and no play's job, call or result changes (R-496). This is the reading's own module.

Denning (7 December): "we just need to make sure the decisions that create these situations (flags, splits, etc.) are shown because a fundamental
underpinning of most of these decisions are to get to the ratios we want in order to kill." So the unit is the decision, not the moment: for each one
the record says what it did to the bodies and the ratio, for how long, what it bought elsewhere, and what this team got.

    record(M, rid, S, job_stretch=None) -> {"decisions": [...], "note": ...}   called by `moments.round4` behind `R5_RECORDS["decisions"]`
    could_run(M, tm, t)                 -> R-1014's three tests at second t, the engine's function (Fable Analysis 27, section 4)

The kinds (Fable Analysis 27's four answers, section 5):
  flag run             the runner's set-off (R-546; the pickup where no set-off is read, said in `set_off_read`) to the last serious carrier back with
                       his main team for R-350's 12 s, or dead; a runner who sets off again first ends it at that set-off. Fields: our cap before it and
                       the wait from it in seconds (the run again after our cap is this one record with both clocks, answer 2); the flag held in hand at
                       the stand by the stand's holder (`held_at_stand`: seconds, the carrier and his kind, R-1086; a field on the run, answer 3)
  double run           R-1078: the second runner's set-off to both back (the capper of the life before and this runner)
  after our cap        one decision a cap of the team, three branches (answer 2): "set off" (the wait in seconds, never cut at 10), "stay" (C1b of
                       brief-r5-counts, one stay a cap, the tries inside it linked: r5-C1's third answer), "could not" (R-1014 fails at the cap, with
                       why); and "neither" where none of the three came before the next cap or the match's end (said, never a blank, R-460)
  flag on the ground   our flag lying on the ground after our cap, ahead, nobody of ours going for it (answer 4): where it lies and who dropped it
  split                its first member's `left` to the split record's end (`Moments.attempts`)
  answer to a split    the first answerer's first "defending" second, or the split's arrival with nobody sent; stored in halves: nobody, a monk, a
                       damage dealer, more. Who is "the split" where both teams have players out is not settled (item 10): the other team's overlapping
                       splits are named with item 10's three tells, and nothing is called
  flag in a fight      R-1085: a carrier whose flag is "carried" in a group that holds enemy players, to the cap, the hand-off, the drop, or his leaving.
                       Three branches, each a trade, none a fault: carried in, handed off, dropped; with the carrier's kind and the ratio the carry made

Every decision: id, team, kind, t0, t1, players, link; `numbers` (who is away: final) and `before` (the same over the 30 s before); `fights` (the fight
terms of item 11's record over the window, each side: on the old groups); `elsewhere` (the tally and gaining at start and end, NPCs, boosts); `band`
(each side's lower backline monk at start and end); `could_run` (R-1014 at the start); `prev` (the decision before it of the same kind by the same team);
`overlaps` (every other decision of the same team whose window meets it, named: the whole window is carried, nothing is shared out, answer 1);
`no_kill` (the job-stretch records over the window, the link only, R-1084). The usual kills on those terms are not stored here: they need item 11's
table over the counted matches (read by folds); the seconds on each set of terms are stored so the table pass can price them."""
import collections, statistics
from common import monk_kind, weapon_character, BOOST_EVERY, SPLIT_STEP
from energy import pool_band

JOIN = 12            # R-350: a player counts in a fight after 12 s in it; a runner is back once with his main team that long
BEFORE_S = 30        # the 30 s before the start (brief-r5-12, record 3)
OLD_GROUPS = "on the old groups (Moments.fights; item 9 rebuilds them)"
LINK = "https://gvg.report/report/{rid}#map"
NOTE = ("each decision carries its whole window (overlaps named, nothing shared out); `numbers` reads who is away from the stored state (final); "
        "`fights` reads item 11's fight terms on the old groups; the usual kills on those terms need item 11's table and are not stored here")


# ---- R-1014, the engine's function ----------------------------------------------------------------------------------------------------------
def _pace(M):
    """{team: [(second capped, agent, walk units a second)]}: each captured run's pace, from the set-off (or the pickup) to the cap, over the walk
    from where he set off to his spawn and on to the stand. Read in time order, so `could_run` uses only runs capped before its second."""
    C = M.__dict__.setdefault("_decisions", {})
    if "pace" in C: return C["pace"]
    hall, out = M.hall, {1: [], 2: []}
    rs = {(r["a"], int(r["pickup"])): r for r in M.run_starts()}
    for L in M.flag_lives():
        if L["how"] != "captured" or not L.get("serious") or L["end"] is None: continue
        tm, a = L["team"], L["serious"][0]
        r = next((r for (b, p), r in rs.items() if b == a and abs(p - L["start"]) <= 3), None)
        t0 = r["set_off"] if r and r.get("set_off") is not None else L["start"]
        u = min(max(int(t0), 0), M.T)
        if hall is None or not M.P[a][u]: continue
        w = hall.to(M.spawn[tm]).get(hall.snap(M.P[a][u]))
        home = hall.walk(M.spawn[tm], hall.stand)
        if w is None or w >= 1e8 or not home or L["end"] - t0 <= 0: continue
        out[tm].append((L["end"], a, (w + home) / (L["end"] - t0)))
    for tm in out: out[tm].sort()
    C["pace"] = out
    return out


def _carriers_before(M, tm, t):
    """Counter of the team's serious carriers by carries begun before t (no hindsight)."""
    n = collections.Counter()
    for L in M.flag_lives():
        if L["team"] != tm: continue
        for c in L["carries"]:
            if c[0] in L.get("serious", ()) and c[1] < t: n[c[0]] += 1
    return n


def _boost_in(M, tm, t):
    """Seconds to team tm's next boost at t while it holds the stand (from its cap, every BOOST_EVERY); None when it does not hold it."""
    own, since = M.st.stand_owner(t)
    if own != tm or since is None: return None
    k = int((t - since) // BOOST_EVERY) + 1
    return round(since + k * BOOST_EVERY - t, 1)


def could_run(M, tm, t, flag=None, away=None):
    """R-1014's three tests at second t for team tm (a choice only if all three hold; else "could not run", with why):
      runner  its runner (the player who has carried its flags most so far) is alive; or another player who has carried a flag so far is alive and
              not in the fight (away from the main team, not dead). Before anyone has carried, any player may: passes, said
      flag    its flag is at home or in a living player's hands
      time    the run from where that player stands fits before their boost lands, at the usual pace (the team's captured runs so far, his own
              first). Their boost not coming: passes. No pace yet (no captured run so far): not read, said (R-460)
    `flag` (the team's flag record from the stored state) and `away` ({agent: {why}}) may be passed in; otherwise read here.
    Returns {"passes": True/False/None, "why": [...], "runner": {...}, "flag": {...}, "time": {...}}."""
    import situation, flagstate
    st, m, hall = M.st, M.m, M.hall
    u = min(max(int(t), 0), M.T)
    if away is None: away = situation.away_at(M, u)
    if flag is None: flag = next(f for f in flagstate.flag_at(M, u)["flags"] if f["tm"] == tm)
    why = []
    n = _carriers_before(M, tm, t)
    alive = lambda a: M.AL[a][u]
    who = None
    if not n:
        r1 = {"passes": True, "how": "nobody has carried yet: any player may"}
        who = next((a for a in st.players[tm] if alive(a)), None)
    else:
        runner = max(n, key=lambda a: (n[a], a))
        if alive(runner): who, r1 = runner, {"passes": True, "who": runner, "how": "the runner is alive"}
        else:
            other = [a for a in n if a != runner and alive(a) and a in away and away[a]["why"] != "dead"]
            if other: who, r1 = other[0], {"passes": True, "who": other[0], "how": "the runner is dead; another who has carried is alive and not in the fight"}
            else: r1 = {"passes": False, "who": runner, "how": "the runner is dead and nobody else who has carried is free"}; why.append("runner dead")
    sd = flag["standing"]
    c = flag.get("carrier")
    r2 = {"passes": sd == "at home" or (c is not None and alive(c)), "standing": sd}
    if not r2["passes"]: why.append("no flag at home")
    foe = 3 - tm
    bi = _boost_in(M, foe, t)
    P = [p for x, a, p in _pace(M)[tm] if x < t]
    mine = [p for x, a, p in _pace(M)[tm] if x < t and a == who]
    pace = statistics.median(mine) if mine else statistics.median(P) if P else None
    if bi is None: r3 = {"passes": True, "how": "their boost is not coming (they do not hold the stand)"}
    elif pace is None or hall is None: r3 = {"passes": None, "how": "not read: no captured run of this team before this second gives a pace", "boost_in": bi}
    else:
        if sd in ("carried", "at the stand in hand") and c is not None and M.P[c][u]: walk, frm = hall.walk(M.P[c][u], hall.stand), "the carrier to the stand"
        elif who is not None and M.P[who][u]:
            w = hall.to(M.spawn[tm]).get(hall.snap(M.P[who][u]))
            walk, frm = ((w + hall.walk(M.spawn[tm], hall.stand)) if w is not None and w < 1e8 else None), "the player to the spawn and on to the stand"
        else: walk, frm = None, None
        if walk is None: r3 = {"passes": None, "how": "not read: no position for the player", "boost_in": bi}
        else:
            need = round(walk / pace, 1)
            r3 = {"passes": need <= bi, "need_s": need, "boost_in": bi, "from": frm, "pace_from": "his own runs" if mine else "the team's runs"}
            if not r3["passes"]: why.append("too far before their boost")
    res = [r1["passes"], r2["passes"], r3["passes"]]
    passes = False if False in res else None if None in res else True
    if passes is None: why.append("time not read")
    if who is not None: r3["who"] = who
    return {"passes": passes, "why": why, "runner": r1, "flag": r2, "time": r3}


# ---- the record --------------------------------------------------------------------------------------------------------------------------------
def _per_second(S, over):
    out = [None] * (over + 1)
    for x in S:
        for t in range(int(x["t0"]), min(int(x["t1"]), over) + 1): out[t] = x
    return out


def record(M, rid, S, job_stretch=None):
    """The decisions of one match from the stored state `S` (`moments.round4_state`'s stretches, agent numbers) and item 11's seconds
    (`killrate.seconds`). Agents are agent numbers; `moments.round4` names them at storage."""
    import killrate
    m, st, over = M.m, M.st, int(M.over)
    teams = (1, 2)
    X = _per_second(S, over)
    E = m.energy()
    deaths = {a: sorted(x for x in st.death_times.get(a, ()) if 0 <= x <= over) for tm in teams for a in st.players[tm]}
    team_of = {a: tm for tm in teams for a in st.players[tm]}
    backline = {a for a in team_of if monk_kind(m, a) == "backline"}
    caps = sorted((c, h) for c, h in st.caps if h in teams and c <= over)
    boosts = [(b, h) for b, h in M._boosts() if b <= over]
    npcs = [(x, h, k) for x, h, k in M._npc_deaths() if x <= over]
    lives = [L for L in M.flag_lives() if L["start"] <= over]

    def away(t):
        x = X[min(max(int(t), 0), over)]
        return x["away"] if x is not None else None

    def flag(t, tm):
        x = X[min(max(int(t), 0), over)]
        return next((f for f in x["flags"] if f["tm"] == tm), None) if x is not None else None

    def in_main(t, a):
        A = away(t); return A is not None and a not in A

    def back_at(a, t0):
        run = 0
        for t in range(int(t0), over + 1):
            if any(t0 <= dt <= t for dt in deaths[a]): return t, "dead"
            run = run + 1 if in_main(t, a) else 0
            if run >= JOIN: return t - JOIN + 1, "back"
        return over, "match over"

    def band(tm, t):
        """The team's lower backline monk's band at t: every living backline monk of the team read; "none" with none alive, None where one is not read."""
        u = min(max(int(t), 0), over)
        mk = [a for a in backline if team_of[a] == tm and M.AL[a][u]]
        if not mk: return "none alive"
        if not E.ok: return None
        R = [E.pool_at(a, u) for a in mk]
        if any(r is None or r.get("pool") is None for r in R): return None
        return pool_band(min(r["pool"] for r in R))

    def at_main(t, tm):
        A = away(t)
        return None if A is None else sum(1 for a in st.players[tm] if a not in A)

    # ---- who is away: the bodies at each team's main team each second (final: needs no fight group)
    def numbers(tm, a, b):
        foe = 3 - tm
        a, b = max(int(a), 0), min(int(b), over)
        diffs, pairs, why = collections.Counter(), collections.Counter(), {tm: collections.Counter(), foe: collections.Counter()}
        series = []
        for t in range(a, b):
            o, f = at_main(t, tm), at_main(t, foe)
            if o is None or f is None: series.append(None); continue
            diffs[o - f] += 1; pairs[f"{o}v{f}"] += 1; series.append(o - f)
            for a_, v in away(t).items(): why[team_of[a_]][v["why"]] += 1
        D = []
        for x in sorted((dt, p) for p in team_of for dt in deaths[p] if a <= dt < b):
            dt, p = x
            u = max(int(dt) - 1, 0)
            k = u - a
            d = series[k] if 0 <= k < len(series) else None
            into, cut = None, None
            if d is not None:
                j = k
                while j > 0 and series[j - 1] == d: j -= 1
                into, cut = k - j, j == 0                   # seconds into the stretch at this difference; `cut`: it began before the window
            D.append({"t": round(dt, 1), "who": p, "side": "own" if team_of[p] == tm else "theirs", "at_main": in_main(u, p),
                      "diff": d, "s_into": into, "s_into_cut": cut})
        n = sum(diffs.values())
        return {"s": b - a, "read_s": n, "diff_s": {str(k): v for k, v in sorted(diffs.items())}, "pairs_s": dict(pairs),
                "down_s": sum(v for k, v in diffs.items() if k < 0), "up_s": sum(v for k, v in diffs.items() if k > 0),
                "away_why_s": {"own": dict(why[tm]), "theirs": dict(why[foe])},
                "deaths": D, "own_deaths": sum(1 for x in D if x["side"] == "own"), "their_deaths": sum(1 for x in D if x["side"] == "theirs"),
                "own_deaths_main": sum(1 for x in D if x["side"] == "own" and x["at_main"]), "their_deaths_main": sum(1 for x in D if x["side"] == "theirs" and x["at_main"])}

    # ---- the fight terms (item 11's record, by the second): on the old groups
    K = collections.defaultdict(list)
    for r in killrate.seconds(M): K[r["t"]].append(r)

    def fights(tm, a, b, players, carrier=None):
        foe = 3 - tm
        a, b = max(int(a), 0), min(int(b), over)
        out = {}
        P = set(players or ())
        for t in range(a, b):
            for r in K.get(t, ()):
                cls = "main fight" if r["main"] else "with its players" if (P & (set(r["ids"][1]) | set(r["ids"][2]))) else "another fight"
                o = out.setdefault(cls, {"s": 0, "own": {"label_s": collections.Counter(), "terms_s": collections.Counter(), "kills": 0},
                                         "theirs": {"label_s": collections.Counter(), "terms_s": collections.Counter(), "kills": 0}})
                o["s"] += 1
                for side, x in (("own", tm), ("theirs", foe)):
                    s = r["side"][x]
                    if "terms" not in s: o[side]["label_s"]["not read"] += 1; continue
                    o[side]["label_s"][s["label_ruled"]] += 1
                    o[side]["terms_s"][" | ".join(str(v) for v in s["terms"])] += 1
                    o[side]["kills"] += len(r["kills"][x])
                if carrier is not None:
                    s = r["side"][tm]
                    if carrier in s.get("carriers_out", ()) and "terms" in s:
                        om = r["side"][foe]["monks"] + 0.5 * r["side"][foe]["hybrids"]
                        lab = killrate.label_ruled(s["damage"] + 1, om, s["diff"] + 1, r["side"][foe]["band"])
                        o.setdefault("carrier_counted_label_s", collections.Counter())[lab] += 1
                        o["carrier_out_s"] = o.get("carrier_out_s", 0) + 1
        for o in out.values():
            for side in ("own", "theirs"):
                for k in ("label_s", "terms_s"): o[side][k] = dict(o[side][k])
            if "carrier_counted_label_s" in o: o["carrier_counted_label_s"] = dict(o["carrier_counted_label_s"])
        return {"groups": OLD_GROUPS, "by_fight": out}

    def lead(tm, t):
        return M.lead_value(tm, min(max(int(t), 0), over))

    def parts(t):
        V = M._lead_values()
        w = min(max(int(t), 0), over) // SPLIT_STEP * SPLIT_STEP
        p = {tm: V[tm].get(w) for tm in teams}
        if any(v is None for v in p.values()): return None
        return {tm: {"stand": v[0], "flag": v[1], "runner": v[2]} for tm, v in p.items()}

    def elsewhere(tm, a, b):
        foe = 3 - tm
        def at(t):
            L, Pp = lead(tm, t), parts(t)
            g = None
            if Pp is not None:
                run = {x: Pp[x]["flag"] + Pp[x]["runner"] for x in teams}
                if run[1] != run[2]:
                    k = max(teams, key=lambda x: run[x])
                    lk = L if k == tm else (-L if L is not None else None)
                    g = k if lk is not None and lk <= 0 else None
            return {"lead": L, "parts": Pp, "gaining": g, "boost_in": {x: _boost_in(M, x, t) for x in teams}}
        return {"start": at(a), "end": at(b),
                "npcs_taken": [[round(x, 1), k] for x, h, k in npcs if a <= x < b and h == foe],
                "npcs_lost": [[round(x, 1), k] for x, h, k in npcs if a <= x < b and h == tm],
                "boosts": [[round(x, 1), "own" if h == tm else "theirs"] for x, h in boosts if a <= x < b],
                "caps": [[round(x, 1), "own" if h == tm else "theirs"] for x, h in caps if a <= x < b],
                "gaining_note": "R-1081: the team further along its next run (flag part plus the following runner's) while it is not ahead on the tally"}

    D = []

    def add(kind, tm, t0, t1, players, **kw):
        D.append(dict({"kind": kind, "tm": tm, "t0": round(float(t0), 1), "t1": round(float(t1), 1), "players": list(players)}, **kw))

    # ---- A. flag runs, double runs
    rs = M.run_starts()
    runs = []
    for tm in teams:
        Ls = [L for L in lives if L["team"] == tm]
        prev_cap = None
        for i, L in enumerate(Ls):
            if not L.get("serious"):
                prev_cap = (L["end"], L.get("capper")) if L["how"] == "captured" else prev_cap
                continue
            u = min(max(int(L["start"]), 0), over)
            fl = flag(u, tm)
            runner = L["serious"][0]
            so = next((r for r in rs if r["a"] == runner and abs(r["pickup"] - L["start"]) <= 3), None)
            off = so.get("set_off") if so else None
            start = off if off is not None else L["start"]
            players = list(dict.fromkeys(L["serious"]))
            ends = [back_at(a, min(max((c[2] if c[2] is not None else over) for c in L["carries"] if c[0] == a), over)) for a in players]
            end = max(e for e, _ in ends)
            cap_before = prev_cap[0] if prev_cap else None
            after = None
            if prev_cap is not None: after = "set off before our cap" if start < prev_cap[0] else "after our cap"
            prv = Ls[i - 1] if i > 0 else None
            double_form = bool(prv and str(prv.get("form") or "").startswith("double run") and prv.get("next_runner") == runner)
            held = collections.Counter(); held_by = {}
            for t in range(u, min(int(L["end"] if L["end"] is not None else over), over) + 1):
                f = flag(t, tm)
                if f and f["standing"] == "at the stand in hand" and f.get("waiting_at_stand"):
                    held[f["carrier"]] += 1
            held_list = [{"carrier": a, "s": s, "kind": "weapon character" if weapon_character(m, a) else monk_kind(m, a) or "other"} for a, s in held.items()]
            runs.append({"tm": tm, "start": start, "end": end, "players": players, "runner": runner, "life": L, "brought_up": bool(fl and fl.get("brought_up")),
                         "set_off_read": off is not None, "pickup": L["start"], "after": after, "double_form": double_form, "cap_before": cap_before,
                         "capper_before": prev_cap[1] if prev_cap else None, "back_how": [h for _, h in ends], "held": held_list})
            prev_cap = (L["end"], L.get("capper")) if L["how"] == "captured" else prev_cap
    for r in runs:
        nxt = [q["start"] for q in runs if q is not r and q["tm"] == r["tm"] and q["runner"] == r["runner"] and r["start"] < q["start"] < r["end"]]
        if nxt: r["end"] = min(nxt); r["back_how"] = r["back_how"] + ["ran again"]
    for r in runs:
        if r["brought_up"]: continue                                   # a flag only brought up (R-505) is no run
        L = r["life"]
        add("flag run", r["tm"], r["start"], r["end"], r["players"], runner=r["runner"],
            runner_kind="weapon character" if weapon_character(m, r["runner"]) else monk_kind(m, r["runner"]) or "other",
            set_off_read=r["set_off_read"], pickup=round(r["pickup"], 1), how=L["how"], life_end=round(L["end"], 1) if L["end"] is not None else None,
            our_cap_before=round(r["cap_before"], 1) if r["cap_before"] is not None else None, after=r["after"],
            wait_from_our_cap_s=round(r["start"] - r["cap_before"], 1) if r["after"] == "after our cap" else None,
            double={"by_form": r["double_form"], "by_set_off": r["after"] == "set off before our cap"}, back_how=r["back_how"], held_at_stand=r["held"])
        if r["double_form"] or r["after"] == "set off before our cap":
            cap_t, capper = r["cap_before"], r["capper_before"]
            e2 = back_at(capper, cap_t)[0] if capper is not None and cap_t is not None else r["end"]
            add("double run", r["tm"], r["start"], max(r["end"], e2), r["players"] + ([capper] if capper is not None and capper not in r["players"] else []),
                second_runner=r["runner"], capper=capper, by_form=r["double_form"], by_set_off=r["after"] == "set off before our cap",
                late=bool(r["cap_before"] is not None and r["start"] >= r["cap_before"]))

    # ---- B. after our cap (one decision a cap, three branches), and the flag on the ground after our cap
    def stay_ok(tm, t):
        """C1b at second t: ahead on the tally, eight alive, the flag at home, nobody running, every living player at the main team, R-1014 passes."""
        A = away(t)
        if A is None: return False, None
        L = lead(tm, t)
        if L is None or L <= 0: return False, "lead"
        ours = st.players[tm]
        if any(A.get(a, {}).get("why") == "dead" for a in ours): return False, "death"
        if any(A.get(a, {}).get("why") == "running" for a in ours): return False, "running"
        if any(a in A for a in ours): return False, "away"
        f = flag(t, tm)
        if not f or f["standing"] != "at home": return False, "flag"
        cr = could_run(M, tm, t, flag=f, away=A)
        if cr["passes"] is False: return False, "could not"
        return True, None

    for i, (ct, tm) in enumerate(caps):
        nxt_cap = next((c for c, h in caps[i + 1:] if h == tm), over)
        setoffs = [r for r in runs if r["tm"] == tm and not r["brought_up"] and r["cap_before"] is not None and abs(r["cap_before"] - ct) < 0.5]
        so = min(setoffs, key=lambda r: r["start"]) if setoffs else None
        t_cap = min(int(ct) + 1, over)
        end_search = min(int(so["start"]) if so else over, int(nxt_cap), over)
        f = flag(t_cap, tm)
        cr = could_run(M, tm, t_cap, flag=f, away=away(t_cap)) if f is not None and away(t_cap) is not None else None
        base = {"cap": round(ct, 1), "could_run_at_cap": cr}
        if so is not None and so["start"] < ct:
            add("after our cap", tm, ct, ct, so["players"], branch="set off", wait_s=round(so["start"] - ct, 1), run_set_off=round(so["start"], 1),
                set_off_read=so["set_off_read"], note="a double run: set off before the cap", **base); continue
        spells, cur, prev_end = [], None, None
        for t in range(t_cap, end_search):
            ok, _ = stay_ok(tm, t)
            if cur is None and ok:
                cur = {"t0": t}
            elif cur is not None:
                A = away(t)
                ours = st.players[tm]
                L = lead(tm, t)
                why = ("a runner set off" if any((A or {}).get(a, {}).get("why") == "running" for a in ours) else "lead gone" if L is None or L <= 0
                       else "a boost landed" if any(t - 1 < b <= t for b, _ in boosts) else "a death on its side" if any((A or {}).get(a, {}).get("why") == "dead" for a in ours) else None)
                if why: cur.update(t1=t, how=why); spells.append(cur); cur = None
        if cur is not None: cur.update(t1=end_search, how="a runner set off" if so is not None and end_search == int(so["start"]) else "our next cap" if end_search == int(nxt_cap) and nxt_cap != over else "match over"); spells.append(cur)
        if spells:
            s0, s1 = spells[0]["t0"], spells[-1]["t1"]
            players = [a for a in st.players[tm]]
            add("after our cap", tm, s0, s1, players, branch="stay", stay_from_cap_s=round(s0 - ct, 1), tries=[{"t0": s["t0"], "t1": s["t1"], "how": s["how"]} for s in spells],
                lead_start=lead(tm, s0), lead_end=lead(tm, s1), ended=spells[-1]["how"],
                then_set_off=round(so["start"], 1) if so is not None else None, wait_s=round(so["start"] - ct, 1) if so is not None else None,
                their_dead_at_start=sum(1 for a in st.players[3 - tm] if (away(s0) or {}).get(a, {}).get("why") == "dead"),
                their_away_at_start=dict(collections.Counter(v["why"] for a, v in (away(s0) or {}).items() if team_of.get(a) == 3 - tm)),
                **base)
        elif cr is not None and cr["passes"] is False:
            add("after our cap", tm, ct, end_search, [], branch="could not", why=cr["why"], then_set_off=round(so["start"], 1) if so is not None else None, **base)
        elif so is not None:
            add("after our cap", tm, ct, so["start"], so["players"], branch="set off", wait_s=round(so["start"] - ct, 1), run_set_off=round(so["start"], 1),
                set_off_read=so["set_off_read"], **base)
        else:
            add("after our cap", tm, ct, end_search, [], branch="neither", why="no set-off, no stay and R-1014 not failed before " + ("our next cap" if end_search == int(nxt_cap) and nxt_cap != over else "the match's end"), **base)

    for tm in teams:
        cur = None
        for t in range(0, over + 1):
            A, f = away(t), flag(t, tm)
            ev = [(L["end"], L["how"]) for L in lives if L["team"] == tm and L["end"] is not None and L["end"] <= t]
            after_cap = bool(ev) and max(ev)[1] == "captured"
            L_ = lead(tm, t)
            on = (A is not None and f is not None and f["standing"] == "on the ground" and L_ is not None and L_ > 0
                  and not any(A.get(a, {}).get("why") == "running" for a in st.players[tm]))
            life = next((L for L in lives if L["team"] == tm and L["start"] <= t and (L["end"] is None or t < L["end"])), None)
            last_cap = max((c for c, h in caps if h == tm and c <= t), default=None)
            on = on and life is not None and last_cap is not None and life["start"] >= last_cap
            if on and cur is None:
                done = [c for c in life["carries"] if c[2] is not None and c[2] <= t]
                c = max(done, key=lambda c: c[2]) if done else None
                who = c[0] if c else None
                u = min(max(int(c[2]), 0), over) if c else t
                pl = M.place_at(who, u) if who is not None and M.P[who][u] else None
                cur = {"t0": t, "who": who, "dropped_at": round(c[2], 1) if c else None,
                       "how": ("died" if who is not None and any(abs(dt - c[2]) <= 3 for dt in deaths[who]) else "dropped alive") if c else "not read",
                       "where": [str(x) for x in pl] if pl else None, "pos": [round(v) for v in M.P[who][u][:2]] if who is not None and M.P[who][u] else None,
                       "dropper_kind": ("weapon character" if weapon_character(m, who) else monk_kind(m, who) or "other") if who is not None else None}
            elif not on and cur is not None:
                f2 = flag(t, tm)
                endhow = ("picked up" if f2 and f2.get("carrier") else "returned" if f2 and f2["standing"] == "at home" else
                          "lead gone" if L_ is None or L_ <= 0 else "a runner of ours going for it" if A and any(A.get(a, {}).get("why") == "running" for a in st.players[tm]) else "other")
                add("flag on the ground", tm, cur["t0"], t, [cur["who"]] if cur["who"] is not None else [], dropped_by=cur["who"], dropper_kind=cur["dropper_kind"],
                    dropped_at=cur["dropped_at"], dropped_how=cur["how"], where=cur["where"], pos=cur["pos"], ended=endhow)
                cur = None
        if cur is not None:
            add("flag on the ground", tm, cur["t0"], over, [cur["who"]] if cur["who"] is not None else [], dropped_by=cur["who"], dropper_kind=cur["dropper_kind"],
                dropped_at=cur["dropped_at"], dropped_how=cur["how"], where=cur["where"], pos=cur["pos"], ended="match over")

    # ---- C. splits and their answers (on the old groups and round 4's `left`)
    sp = []
    from moments import THEIRS
    for x in M.attempts():
        if x["kind"] != "split" or x.get("left_behind"): continue
        tm = x["tm"]
        mem = [(y, next((a for a in st.players[tm] if m.roles[a] == y["role"]), None)) for y in x["members"]]
        ids = [a for _, a in mem if a is not None]
        st0 = min([y["left"] for y, _ in mem if y.get("left") is not None] or [x["t0"]])
        t1 = min(x["t1"], over)
        halves = {"damage": float(sum(1 for a in ids if a not in backline)), "monks": float(sum(1 for a in ids if a in backline))}
        theirs = any(M.zone(a, t) in THEIRS for a in ids for t in range(int(st0), int(t1) + 1, 2) if M.AL[a][min(t, M.T)])
        sp.append({"tm": tm, "t0": st0, "t1": t1, "ids": ids, "x": x, "halves": halves, "theirs": theirs, "not_read": [y["role"] for y, a in mem if a is None]})
    for s in sp:
        tm, x = s["tm"], s["x"]
        both = [o for o in sp if o["tm"] != tm and o["t0"] <= s["t1"] and o["t1"] >= s["t0"]]
        tells = [{"other_split_t0": round(o["t0"], 1), "other_players": o["ids"], "left_first": "this" if s["t0"] < o["t0"] else "other" if o["t0"] < s["t0"] else "same second",
                  "headed_for_their_base": {"this": s["theirs"], "other": o["theirs"]},
                  "already_out_as_an_answer": {"this": any((away(s["t0"]) or {}).get(a, {}).get("why") == "defending" for a in s["ids"]),
                                               "other": any((away(o["t0"]) or {}).get(a, {}).get("why") == "defending" for a in o["ids"])}} for o in both]
        add("split", tm, s["t0"], s["t1"], s["ids"], halves=s["halves"], solo=x.get("solo"), arrived=x.get("t_in"), members_not_read=s["not_read"],
            groups=OLD_GROUPS + "; its start is round 4's `left`", both_out=tells)
        foe = 3 - tm
        dfn = list(x["answer"].get("ids") or [])
        first = next((t for t in range(int(s["t0"]), int(s["t1"]) + 1) if any((away(t) or {}).get(a, {}).get("why") == "defending" for a in dfn)), None)
        nm = sum(1 for a in dfn if a in backline); nd = len(dfn) - nm
        cls = "nobody sent" if not dfn else "a monk sent" if (nm, nd) == (1, 0) else "a damage dealer sent" if (nm, nd) == (0, 1) else "more"
        a0 = first if first is not None else (x["t_in"] if not dfn else None)
        kw = dict(sent=cls, halves_sent={"damage": float(nd), "monks": float(nm)}, split_t0=round(s["t0"], 1), split_players=s["ids"], groups=OLD_GROUPS)
        if a0 is None:
            kw["not_read"] = "answerers named, but no 'defending' second of theirs in the state: no start"
            add("answer to a split", foe, s["t0"], s["t1"], dfn, window=False, **kw)
        else: add("answer to a split", foe, a0, s["t1"], dfn, **kw)

    # ---- D. the flag brought into a fight (R-1085): carried, never the flag held in hand at the stand (a field on the run, answer 3)
    cur = {}
    for t in range(0, over + 1):
        x = X[t]
        if x is None: continue
        now = {}
        for f in x["flags"]:
            c = f.get("carrier")
            if c is None or f.get("brought_up") or f["standing"] != "carried": continue
            g = next((g for g in x["groups"] if c in g["ids"][f["tm"]]), None)
            if g is not None and g["ids"][3 - f["tm"]]: now[(f["tm"], c)] = True
        for k in now:
            if k not in cur: cur[k] = t
        for k in list(cur):
            if k in now: continue
            t0 = cur.pop(k); tm, c = k
            fl = flag(t, tm)
            if fl is None: how = "not read"
            elif fl["standing"] == "at home": how = "capped" if any(abs(ct - t) <= 3 and h == tm for ct, h in caps) else "returned or capped unseen"
            elif fl.get("carrier") == c: how = "left the fight carrying"
            elif fl.get("carrier"): how = "handed off"
            elif fl["standing"] == "on the ground": how = "dead, dropped" if any(t - 3 <= dt <= t for dt in deaths[c]) else "dropped"
            else: how = fl["standing"]
            branch = "handed off" if how == "handed off" else "dropped" if how in ("dropped", "dead, dropped") else "carried in"
            life = next((L for L in lives if L["team"] == tm and L["start"] <= t0 and (L["end"] is None or t0 < L["end"])), None)
            fate = None
            if life is not None:
                fate = {"how": life["how"], "end": round(life["end"], 1) if life["end"] is not None else None,
                        "s_to_cap": round(life["end"] - t0, 1) if life["how"] == "captured" and life["end"] is not None else None}
            add("flag in a fight", tm, t0, t, [c], carrier=c, carrier_kind="weapon character" if weapon_character(m, c) else monk_kind(m, c) or "other",
                branch=branch, how=how, flag_fate=fate, groups=OLD_GROUPS)
        if t == over:
            for (tm, c), t0 in cur.items():
                add("flag in a fight", tm, t0, over, [c], carrier=c, carrier_kind="weapon character" if weapon_character(m, c) else monk_kind(m, c) or "other",
                    branch="carried in", how="match over", flag_fate=None, groups=OLD_GROUPS)

    # ---- the common fields of every decision
    D.sort(key=lambda d: (d["t0"], d["tm"], d["kind"]))
    for i, d in enumerate(D): d["id"] = f"d{i}"
    for d in D:
        tm, a, b = d["tm"], d["t0"], d["t1"]
        d["link"] = LINK.format(rid=rid)
        d["s"] = round(b - a, 1)
        d["numbers"] = numbers(tm, a, b)
        d["before"] = numbers(tm, a - BEFORE_S, a) if a >= BEFORE_S else {"not_read": "the 30 s before reach back past 0:00"}
        d["fights"] = fights(tm, a, b, d["players"], carrier=d.get("carrier"))
        d["fights_before"] = fights(tm, a - BEFORE_S, a, d["players"]) if a >= BEFORE_S else None
        d["elsewhere"] = elsewhere(tm, a, b)
        d["band"] = {"own": {"start": band(tm, a), "end": band(tm, b)}, "theirs": {"start": band(3 - tm, a), "end": band(3 - tm, b)}}
        if "could_run_at_cap" not in d:
            f, A = flag(a, tm), away(a)
            d["could_run"] = could_run(M, tm, a, flag=f, away=A) if f is not None and A is not None else {"passes": None, "why": ["no stored state at this second"]}
        prev = [e for e in D if e is not d and e["tm"] == tm and e["kind"] == d["kind"] and e["t0"] < a]
        d["prev"] = max(prev, key=lambda e: e["t0"])["id"] if prev else None
        d["overlaps"] = [[e["id"], e["kind"]] for e in D if e is not d and e["tm"] == tm and e["t0"] <= b and e["t1"] >= a]
        d["no_kill"] = {"job_stretch": [j for j, x in enumerate(job_stretch or []) if x.get("team") == tm and x["t0"] <= b and x["t1"] >= a],
                        "kills_made": d["numbers"]["their_deaths"], "usual": "not stored: item 11's table over the counted matches prices the terms seconds"}
    return D


AGENT_KEYS = {"players", "runner", "capper", "second_runner", "carrier", "dropped_by", "split_players", "other_players", "who"}


def named(D, nm):
    """The record with every agent number under AGENT_KEYS turned into his stored name by `nm` (`moments._r4_name`)."""
    def go(x, key=None):
        if isinstance(x, dict): return {k: go(v, k) for k, v in x.items()}
        if isinstance(x, list): return [go(v, key) for v in x]
        if key in AGENT_KEYS and isinstance(x, int) and not isinstance(x, bool): return nm(x)
        return x
    return go(D)
