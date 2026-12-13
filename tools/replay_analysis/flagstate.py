"""The flag at each second and each team's usual defender (round 4, piece 2; R-1067, R-1068; ENGINE_NOTES 49). Facts only: no play added or
moved, no card, no wording, and nothing reads them until he says so (R-496). Agents are agent numbers; the joiner turns them into role names at
storage. Nothing is read past `Moments.over` (R-460): a second after it stops the reading loudly. A field that cannot be read says so with its reason.

  flag_at(M, t)      {"stand": [owner or 0, since], "lead": {1: x, 2: -x}, "boost_in": {1: s, 2: s}, "can_cap": {1: bool, 2: bool},
                      "flags": [{"tm", "standing", "carrier", "since", "brought_up"}], "at_home": {1: [..], 2: [..]}}
      stand      the stand's owner (`GameState.stand_owner`, the observer's captures) and the second he took it; [0, None] before the first cap.
      lead       `Moments.lead_value` (R-408), team 1's lead and team 2's; {"not_read": why} where it cannot be read.
      boost_in   seconds to each team's next boost as `tested._boost_ticks` reads them (the captures of `tested.flag_runs`, a boost every
                 BOOST_EVERY the stand is held): the boost due from the holder's cap, as it stands at second t (a later cap of the other team that
                 takes the stand first is not read into it). None for a team that does not hold the stand: no boost is coming to it.
      can_cap    false for the stand's owner (R-482: a team cannot cap while it holds the stand), true for the other team.
      flags      each team's flag (one flag a team, R-339; `Moments.flag_lives`). standing:
                   "at home"               at its spawn: no life under way (before its first pickup, after a capture or a return);
                   "carried"               in a player's hands anywhere but in hand at the stand;
                   "at the stand in hand"  carried in the stand or greater stand area and in hand there as `jobs.flag_plays` reads a flag in hand
                                           (R-482): always for the team that holds the stand; for the other team only when it is kept there:
                                           HOLD_S in the stand area by this second, or the carry leaves the area without capping, or the cap
                                           lands BOOST_LATE_S or less before the holder's boost. A runner walking in to cap is "carried";
                   "on the ground"         put down and not yet taken up again or gone back.
                 carrier: the agent in whose hands it is, else None; since: the second this standing began (the carry, the arrival in the stand
                 area, the put-down, the flag's return or capture; 0 for a flag never yet taken up). brought_up: the carry is a flag only brought
                 up with the team (R-505, `Moments.not_run` / `not_run_first` on `run_starts`, as `jobs.flag_plays` asks it): it is in a
                 player's hands but is no run. A flag that is brought up is never read as a run here.
                 Per flag life (Fable Analysis 25's T1 read, fa25-read-t1-t2-c40.md Part 2; None for a flag at home, with no life under way):
                   runner                the runner of the life's flag row (`jobs._flag_rows`, matched on the pickup within 3 s, as reading 8 matches it);
                   runner_is_capper      that runner is the player who capped this team's flag before (the life before it, captured);
                   set_off_from_own_cap  the row's set-off (`off`, the engine's clock, R-548; its own fallback the pickup) less the second this team
                                         capped the flag before, in seconds: negative where he set off before that cap (a double run). No label changed.
                   life_not_read         why these are None on a flag that is out (no flag row for the life; no flag of the team capped before).
                 waiting_at_stand: the flag's own standing is "at the stand in hand" and its team holds the stand (Fable Analysis 26, mend 4);
                 scoreboard_backup_flag: the scoreboard's `backup_flag` for the team at that second, kept beside it (T1 was measured on it).
      lead_parts the lead's parts as `lead_value` builds them (R-408), each team's (stand, share of the run done, a runner waiting), read at the
                 SPLIT_STEP second at or before t (`read_at`), so a difference in the lead can be traced; {"not_read": why} where there are none.
      at_home    the living players of each team standing in their own base or pit (`Moments.zone` in HOME) and not carrying.

  defender_at(M, t)  {tm: {"by_build": agent or None, "by_build_how", "second": agent or None, "second_how", "state": {"by_build": .., "second": ..},
                      "by_habit_not_read": "joined at query"}}
      by_build   the usual defender told by build (R-1068, settling R-624): the Mes/A by the engine's role name where the team has one; otherwise
                 the midline player (`common.line`; a smite monk is midline, a backline monk is not) with the most carrying seconds in this match,
                 up to `Moments.over` (`SMITE_OUT`, off: on, smite monks are left out too). Carrying is not sending: who was sent to a split is never read here. None where no midline player carried.
      second     the 8 Monk (R-1068): the party slot 8 player of gvg.report's record (`tested._slots`) who is a backline monk by his bar (R-698).
      state      of each: "dead"; "carrying" (alive, a flag in his hands); "on a split" (inside his span of a split record of `Moments.attempts`);
                 "away" (alive, not in his team's largest group: piece 1's why is joined later); "free" (in his team's largest group, not
                 carrying). The largest group is the fight of `Moments.fights(t)` that holds most of his team's living players (ties: more of
                 its backline monks, then the larger fight).
      by habit   the guild's habit needs its other matches (R-598, `cases.usual_responder`): joined at query, not stored here.

  run_at(M, t)       (round 6, item 4; R-1081: who is gaining on flags) {"teams": {tm: {...}}, "diff_s", "nearer", "gaining", "lead", "why"}
      teams      each team's flag at second t: "standing" (the four words of `flag_at`), "carrier", "brought_up", and, while the flag is out
                 (carried, or in hand at the stand), "run_s": the carrier's running seconds to the stand, his distance to the stand over
                 CARRY_SPEED (0 for a flag in hand at the stand); "dist" and "dist_how": the walked distance (`hallmap.walk` to the stand) where
                 the hall gives one, else the straight line to the stand ("straight line: no walk from here"), said every second; "towards":
                 the distance is shorter than TOWARDS_S before (or than at the carry's first second, if it began since; None at that second)
                 (a carrier standing or walking away reads False).
                 None with "why" where the flag is not out or the distance cannot be read.
                 "next_s" and "next_how": the team's seconds to its next cap from where its flag is: run_s for a flag out; for one at home or
                 on the ground, its nearest living player's walk to the flag at RUN_SPEED and the flag's walk on to the stand at CARRY_SPEED
                 (decided by Claude, so that a team carrying against a flag at home, his Men v HC 9:49, is read; each walk said walked or
                 straight line).
      diff_s     when both teams' flags are out: team 1's run_s less team 2's (negative: team 1 nearer its cap). None otherwise.
      next_diff_s  team 1's next_s less team 2's, every second both are read.
      nearer     the team with fewer seconds to its next cap, on next_s (None when level or not read, or with no flag out on either side:
                 two flags at home are no run under way).
      gaining    R-1081: the nearer team while it is not ahead on the tally (`Moments.lead_value` at t, the lead of `flag_at`); None where the
                 nearer team is already ahead, or a team's next_s is not read. `decisions.py` reads this same function at a window's start and end.
  record(M, over, nm)  the per-second block stored as `bodies["flags"]` (`decisions.bodies`): whole seconds 0 to over; windows [t0, t1) with t1
                 exclusive; players by stored name (nm).
      standing   {tag: [[t0, t1, standing, carrier, brought_up]]}: (b) each flag's state in four words, a window a change of standing or carrier.
      stand      [[t0, t1, owner tag or None]]: whether the stand is capped, and by whom.
      run_s      {tag: [seconds or None]} each second (a); towards {tag: "1" towards the stand, "0" not, "?" not read (the carry began this second),
                 "-" no run_s}; dist_how {tag: [[t0, t1, how]]}.
      next_s     {tag: [seconds or None]} and next_how {tag: [[t0, t1, how]]}: each team's seconds to its next cap (run_at).
      diff_s     [team 1's run_s less team 2's, or None] each second; next_diff_s the same on next_s; gaining [[t0, t1, tag]] (R-1081).
      caps       (c) at every capture: the capping team, its lead just before and with the cap landed (as `flagchain` sizes a cap link), and
                 every chain whose story holds it as a link (`flagchain.chains`: the chain's own links and those of the chains it continues),
                 with the link's place in that story; `not_a_link` says why where none does.
      drops      (round 8, job B) every flag put down and not capped, put down by `over`: `drops(M)` with players by stored name.
  drops(M)           a flag dropped, handed on or left lying: who, why, where, how long it lay, who took it up, what was lost (see its words).

Usage:  python3 flagstate.py <report id> <m:ss> [<m:ss> ...]   both readings at those seconds
        python3 flagstate.py run <report id> <m:ss> [<m:ss> ...]  the gaining reading at those seconds
        python3 flagstate.py caps <report id>                     the captures with their chain links
        python3 flagstate.py drops <report id>                    every flag put down and not capped
        python3 flagstate.py count <report id> [...]             the counts of the hand-in: the defender's build source, seconds by state, standings"""
import bisect, collections, json, math, sys
from common import BOOST_EVERY, HOLD_S, BOOST_LATE_S, CARRY_SPEED, RUN_SPEED, line, monk_kind

TOWARDS_S = 3             # round 6, item 4 (decided by Claude): a carrier goes towards the stand when he is nearer it than 3 s before
OUT = ("carried", "at the stand in hand")

STANDINGS = ("at home", "carried", "at the stand in hand", "on the ground")
STATES = ("free", "carrying", "away", "dead", "on a split")
STAND_AREA = ("stand", "greater stand")   # the labelled areas the word read before round 6's mend (IN_HAND_BY = "area")
CAP_REACH = 250       # round 6, item 4 mend 1 (Fable Analysis 28): "in hand at the stand" means he can cap from where he stands, within this
                          # straight-line distance of the stand (`hallmap.stand`); measured: the capper's distance at every capture of the development set
IN_HAND_BY = "reach"      # "reach" (as above) or "area" (the labelled stand and greater stand areas, as first built; kept for the count of the hand-in)
SMITE_OUT = False         # one switch, off (R-1068 as written, the co-ordinator's word of 7 December): on, a smite monk is left out of the midline players
                          # who may be the usual defender, as backline monks are; his to choose (a WoC monk is the most carrying midline player of 9 of
                          # 17 teams without a Mes/A on the hand-in's thirteen matches)


def _sec(t):
    return round(float(t), 1)


def _check(M, t):
    if t < 0 or t > M.over: raise ValueError(f"flagstate: second {t} is outside the match (0 to {M.over}, `Moments.over`): nothing is read past it (R-460)")
    return min(int(t), M.T)


def _ctx(M):
    """Once a match: the captures and boosts of tested's reading, each flag life with its carries clipped to the match, and the brought-up carries."""
    C = M.__dict__.get("_flagstate")
    if C is not None: return C
    import tested
    over = M.over
    caps = sorted((r["end"], r["tm"]) for r in tested.flag_runs(M) if r["how"] == "captured" and r["end"] is not None and r["end"] <= over)
    B = tested._boost_ticks(caps, over, BOOST_EVERY)
    lives = {tm: [] for tm in M.st.teams}
    for L in M.flag_lives():
        cs = sorted(([c[0], max(float(c[1]), 0.0), float(c[2]) if c[2] is not None else None] for c in L["carries"] if c[2] is None or c[2] > 0), key=lambda c: c[1])
        lives[L["team"]].append({"start": max(float(L["start"]), 0.0), "end": None if L["end"] is None else float(L["end"]), "how": L["how"], "carries": cs, "life": L})
    for tm in lives: lives[tm].sort(key=lambda x: x["start"])
    import jobs
    rows = jobs._flag_rows(M)
    for tm in lives:
        prev = None
        for x in lives[tm]:
            L = x["life"]
            f = min((f for f in rows if f["tm"] == tm and abs(f.get("pick", f["s0"]) - max(int(L["start"]), 0)) <= 3), key=lambda f: abs(f.get("pick", f["s0"]) - max(int(L["start"]), 0)), default=None)
            cap_prev = prev["end"] if prev is not None and prev["how"] == "captured" and prev["end"] is not None else None
            x["runner"] = x["runner_is_capper"] = x["set_off"] = x["not_read"] = None
            if f is None: x["not_read"] = "no flag row tells this life (jobs._flag_rows: a short or returned life, or a flag never run)"
            else:
                byrole = [a for a in M.st.players[tm] if M.m.roles[a] == f["runner"]]
                x["runner"] = byrole[0] if byrole else None
                if cap_prev is None: x["not_read"] = "no flag of this team was capped before this one"
                else:
                    x["runner_is_capper"] = x["runner"] is not None and x["runner"] == prev["life"].get("capper")
                    x["set_off"] = round(f.get("off", f["s0"]) - cap_prev, 1)
            prev = x
    # the carries only brought up with the team (R-505): the parts of `run_starts` records that jobs.flag_plays reads as "brings a flag up ... but does not run it"
    bu = []
    for q in M.run_starts():
        nr, nrf = M.not_run(q), M.not_run_first(q)
        if not (nr or nrf): continue
        for c in q["carries"]:
            if c[0] in q["serious"] and (nr or c[1] < q["chain"]): bu.append((q["tm"], c[0], float(c[1]), float(c[2]) if c[2] is not None else float(M.T)))
    C = {"caps": caps, "B": B, "lives": lives, "bu": bu}
    M.__dict__["_flagstate"] = C
    return C


def _boost_in(C, tm, t):
    """Seconds to team tm's next boost at second t, from the boost ticks of tested's reading: the holder's cap at or before t, and every BOOST_EVERY
    from it. None when tm does not hold the stand by those captures."""
    caps = [c for c in C["caps"] if c[0] <= t]
    if not caps or caps[-1][1] != tm: return None
    ct = caps[-1][0]
    k = int((t - ct) // BOOST_EVERY) + 1
    return _sec(ct + k * BOOST_EVERY - t)


def _at_stand(M, a, u):
    """The carrier can cap from where he stands at second u: within CAP_REACH of the stand (IN_HAND_BY "reach"); or, as first built, in the
    labelled stand or greater stand area ("area"). Without a labelled hall there is no stand point: the area reading, said in the notes."""
    if IN_HAND_BY == "reach" and M.hall is not None: return math.dist(M.P[a][u][:2], M.hall.stand[:2]) <= CAP_REACH
    return M.place_at(a, u)[0] in STAND_AREA


def _in_hand(M, C, tm, life, i, u, owner):
    """A flag carried in the stand area at second u: in hand there (R-482, as `jobs.flag_plays` reads it), and the second it came into the area."""
    cs = life["carries"]; a = cs[i][0]
    u0 = u
    while u0 - 1 >= max(int(cs[i][1]), 0) and M.AL[a][u0 - 1] and M.P[a][u0 - 1] and _at_stand(M, a, u0 - 1): u0 -= 1
    if owner == tm: return True, u0
    if u - u0 >= HOLD_S: return True, u0
    e = cs[i][2]
    hi = min(int(e) if e is not None else M.T, M.T)
    u1 = u
    while u1 + 1 <= hi and M.AL[a][u1 + 1] and M.P[a][u1 + 1] and _at_stand(M, a, u1 + 1): u1 += 1
    capped_here = life["how"] == "captured" and i == len(cs) - 1 and life["end"] is not None and life["end"] <= u1 + 1
    if not capped_here: return True, u0                      # kept there and left (or went down) without capping: held, not walking in to cap
    tc = life["end"]
    hold = next((c for c in reversed(C["caps"]) if c[0] < tc), None)
    if hold is not None and hold[1] != tm:
        b = _boost_in(C, hold[1], tc)
        if b is not None and b <= BOOST_LATE_S: return True, u0   # capped just before their boost (R-377): held until then
    return False, u0


def _flag(M, C, tm, t, u, owner):
    f = _flag_core(M, C, tm, t, u, owner)
    cur = f.pop("_life")
    f["waiting_at_stand"] = f["standing"] == "at the stand in hand" and owner == tm    # from the flag's own standing (Fable Analysis 26, fa26-round4.md, mend 4)
    f["scoreboard_backup_flag"] = bool(M.sb.at(u)[M.m.tag[tm]]["backup_flag"])      # the scoreboard's, kept beside it: T1's figure (+0.36 flags) was measured on it
    if cur is None: f.update(runner=None, runner_is_capper=None, set_off_from_own_cap=None, life_not_read=None)
    else: f.update(runner=cur["runner"], runner_is_capper=cur["runner_is_capper"], set_off_from_own_cap=cur["set_off"], life_not_read=cur["not_read"])
    return f


def _flag_core(M, C, tm, t, u, owner):
    lives = C["lives"][tm]
    cur = next((x for x in lives if x["start"] <= t and (x["end"] is None or t < x["end"])), None)
    if cur is None:
        prev = [x for x in lives if x["end"] is not None and x["end"] <= t]
        return {"tm": tm, "standing": "at home", "carrier": None, "since": _sec(prev[-1]["end"]) if prev else 0, "brought_up": False, "_life": None}
    cs = cur["carries"]
    i = next((j for j, c in enumerate(cs) if c[1] <= t and (c[2] is None or t <= c[2])), None)
    if i is None:
        down = max((c[2] for c in cs if c[2] is not None and c[2] <= t), default=cur["start"])
        return {"tm": tm, "standing": "on the ground", "carrier": None, "since": _sec(down), "brought_up": False, "_life": cur}
    a = cs[i][0]
    up = any(btm == tm and b == a and s <= t <= e for btm, b, s, e in C["bu"])
    if M.AL[a][u] and M.P[a][u] and _at_stand(M, a, u):
        held, u0 = _in_hand(M, C, tm, cur, i, u, owner)
        if held: return {"tm": tm, "standing": "at the stand in hand", "carrier": a, "since": max(u0, _sec(cs[i][1])), "brought_up": up, "_life": cur}
    return {"tm": tm, "standing": "carried", "carrier": a, "since": _sec(cs[i][1]), "brought_up": up, "_life": cur}


def flag_at(M, t):
    u = _check(M, t)
    C, st = _ctx(M), M.st
    own, since = st.stand_owner(t)
    owner = own or 0
    lead = {}
    for tm in st.teams:
        v = M.lead_value(tm, u)
        lead[tm] = v
    if any(v is None for v in lead.values()): lead = {"not_read": "Moments.lead_value gives no tally at this second (R-408)"}
    from common import SPLIT_STEP
    w = u // SPLIT_STEP * SPLIT_STEP; V = M._lead_values()
    parts = {tm: V[tm].get(w) for tm in st.teams}
    lead_parts = ({"not_read": "Moments._lead_values holds no parts at this second (no labelled hall or spawn walk, R-408)"} if any(v is None for v in parts.values())
                  else dict({tm: {"stand": v[0], "flag": v[1], "runner": v[2]} for tm, v in parts.items()}, read_at=w))
    return {"stand": [owner, _sec(since) if own else None],
            "lead": lead,
            "lead_parts": lead_parts,
            "boost_in": {tm: _boost_in(C, tm, t) for tm in st.teams},
            "can_cap": {tm: owner != tm for tm in st.teams},
            "flags": [_flag(M, C, tm, t, u, owner) for tm in st.teams],
            "at_home": {tm: sorted(a for a in st.players[tm] if M.AL[a][u] and M.zone(a, u) in _home() and not M.carrying(a, u)) for tm in st.teams}}


def _home():
    import moments
    return moments.HOME


# ---- round 6, item 4: who is gaining on flags (R-1081), each flag's state each second, and the chain at each capture

def _stand_dist(M, a, u):
    """(distance, how) from player a at second u to the stand: walked where the hall gives a walk, else the straight line. (None, why)."""
    K = M.__dict__.setdefault("_flagstate_dist", {})
    k = (a, u)
    if k in K: return K[k]
    hall, p = M.hall, M.P[a][u] if 0 <= u <= M.T else None
    if hall is None: r = (None, "not read: no labelled hall, so no stand to measure to (R-460)")
    elif not p: r = (None, "not read: no position for the carrier this second")
    else:
        w = hall.walk(p, hall.stand)
        r = (w, "walked") if w is not None and w < 1e8 else (round(math.dist(p[:2], hall.stand[:2])), "straight line: no walk from here")
    K[k] = r
    return r


def run_at(M, t):
    u = _check(M, t)
    C, st = _ctx(M), M.st
    owner = st.stand_owner(t)[0] or 0
    teams = {}
    for tm in st.teams:
        f = _flag_core(M, C, tm, t, u, owner)
        f.pop("_life")
        x = {"standing": f["standing"], "carrier": f["carrier"], "brought_up": f["brought_up"], "run_s": None, "dist": None, "dist_how": None, "towards": None,
             "lies_in": None}
        a = f["carrier"]
        if f["standing"] not in OUT: x["why"] = "the flag is not out (" + f["standing"] + ")"
        elif f["standing"] == "at the stand in hand": x.update(run_s=0.0, dist=0, dist_how="in hand at the stand", towards=False)
        elif not M.AL[a][u]: x["why"] = "the carrier is dead this second"
        else:
            d, how = _stand_dist(M, a, u)
            if d is None: x["why"] = how
            else:
                x.update(run_s=round(d / CARRY_SPEED, 1), dist=d, dist_how=how)
                v = max(u - TOWARDS_S, 0)                  # from TOWARDS_S before, or the first second of this carry where it began since
                while v < u and not (M.carrying(a, v) and M.AL[a][v] and M.P[a][v]): v += 1
                was = _stand_dist(M, a, v)[0] if v < u else None
                x["towards"] = None if was is None else d < was
                if was is None: x["towards_why"] = "not read: the carry began this second"
                else: x["towards_from"] = u - v
        if x["run_s"] is not None: x.update(next_s=x["run_s"], next_how="its carrier")
        else: x.update(_next(M, C, tm, t, u, f["standing"]))
        teams[tm] = x
    lead = {tm: M.lead_value(tm, u) for tm in st.teams}
    out = {"teams": teams, "diff_s": None, "next_diff_s": None, "nearer": None, "gaining": None, "lead": lead}
    r1, r2 = teams[1]["run_s"], teams[2]["run_s"]
    if r1 is not None and r2 is not None: out["diff_s"] = round(r1 - r2, 1)
    n1, n2 = teams[1]["next_s"], teams[2]["next_s"]
    if n1 is None or n2 is None:
        out["why"] = "a team's seconds to its next cap are not read"
        return out
    out["next_diff_s"] = round(n1 - n2, 1)
    if not any(teams[tm]["standing"] in OUT for tm in st.teams):
        out["why"] = "no flag out on either side: no run under way"
        return out
    if n1 != n2:
        k = 1 if n1 < n2 else 2
        out["nearer"] = k
        if lead[k] is not None and lead[k] <= 0: out["gaining"] = k
        elif lead[k] is None: out["why"] = "the lead is not read (R-408)"
    return out


def lying(M, tm, t):
    """A flag on the ground at second t: {"spot": (x, y) or None, "from": how the place was read, "place": "own base", "field", "stand" or
    "enemy base" (or None), "why": where not read}. The place is the last carrier's last position; for a flag put down before the match clock
    (no positions then), gvg.report's flag object recorded at the put-down (`Match.extras().flag_objects`, R-481; checked against the
    carriers' positions at 943 put-downs of the development set: median 119 apart, 87% within 300). None for a flag not on the ground."""
    C = _ctx(M)
    u = min(max(int(t), 0), M.T)
    cur = next((x for x in C["lives"][tm] if x["start"] <= t and (x["end"] is None or t < x["end"])), None)
    if cur is None: return None
    cs = [c for c in cur["life"]["carries"] if c[2] is not None and c[2] <= t]
    if any(c[1] <= t and (c[2] is None or t <= c[2]) for c in cur["life"]["carries"]): return None
    c = max(cs, key=lambda c: c[2]) if cs else None
    if c is None: return {"spot": None, "from": None, "place": None, "why": "not read: no carry ended before this second"}
    if float(c[2]) < 0:
        try: fo = M.m.extras().flag_objects
        except Exception as e: fo, err = [], repr(e)[:80]
        near = sorted((abs(r[0] - float(c[2])), r) for r in fo if abs(r[0] - float(c[2])) <= 0.5)
        if not near: return {"spot": None, "from": None, "place": None, "why": "not read: put down before the match clock and no flag object recorded at the put-down"}
        if len(near) > 1 and near[1][0] - near[0][0] < 0.05 and near[1][1][3] != near[0][1][3]:
            return {"spot": None, "from": None, "place": None, "why": "not read: two flag objects recorded at the put-down before the match clock"}
        spot, frm = near[0][1][3], "the flag object at the put-down (before the match clock)"
    else:
        v = min(max(int(c[2]), 0), M.T)
        while v >= max(int(c[1]), 0) and not M.P[c[0]][v]: v -= 1
        if v < 0 or not M.P[c[0]][v]: return {"spot": None, "from": None, "place": None, "why": "not read: no position for the last carrier"}
        spot, frm = M.P[c[0]][v], "the last carrier's last position"
    place = None
    if M.hall is not None:
        k, sd = M.hall.place(spot)
        own = M.st.side.get(tm)
        place = ("stand" if k in ("stand", "greater stand") else "field" if k == "field" or sd is None else "own base" if sd == own else "enemy base")
    return {"spot": tuple(spot[:2]), "from": frm, "place": place, "why": None}


def home_for_run(M, tm, t, standing):
    """For whether a team can run (R-1014) and for keeping eight (R-1095): its flag is at home, or lies on the ground in its own base (Fable
    Analysis 28: a team has it to run with). The standing itself is not changed: a flag lying in its own base reads "on the ground"."""
    if standing == "at home": return True
    if standing != "on the ground": return False
    L = lying(M, tm, t)
    return bool(L and L["place"] == "own base")


def _next(M, C, tm, t, u, standing):
    """A flag not out: the team's seconds to its next cap from where the flag is: its nearest living player's walk to the flag (RUN_SPEED: at
    its spawn for a flag at home, where it lies for one on the ground, `lying`) and the flag's walk on to the stand (CARRY_SPEED). Walked where
    the hall gives a walk, else the straight line (said). {"next_s": None, "next_how": why} where it cannot be read."""
    hall, st = M.hall, M.st
    if hall is None: return {"next_s": None, "next_how": "not read: no labelled hall (R-460)"}
    lies_in = None
    if standing == "at home": spot, what = M.spawn.get(tm), "at its spawn"
    elif standing == "on the ground":
        L = lying(M, tm, t)
        if L is None or L["spot"] is None: return {"next_s": None, "next_how": (L or {}).get("why") or "not read: where it lies", "lies_in": None}
        spot, what, lies_in = L["spot"], "where it lies (" + L["from"] + ")", L["place"]
    else: return {"next_s": None, "next_how": "not read: the carrier is dead this second"}
    if not spot: return {"next_s": None, "next_how": f"not read: no place for the flag {what}"}
    ws = []
    for a in st.players[tm]:
        if not (M.AL[a][u] and M.P[a][u]): continue
        w = hall.walk(M.P[a][u], spot)
        ws.append((w, "walked") if w is not None and w < 1e8 else (round(math.dist(M.P[a][u][:2], spot[:2])), "straight line"))
    if not ws: return {"next_s": None, "next_how": "not read: no living player with a place", "lies_in": lies_in}
    w, h1 = min(ws)
    g = hall.walk(spot, hall.stand)
    g, h2 = (g, "walked") if g is not None and g < 1e8 else (round(math.dist(spot[:2], hall.stand[:2])), "straight line")
    out = {"next_s": round(w / RUN_SPEED + g / CARRY_SPEED, 1), "next_how": f"the nearest player to the flag {what} ({h1}), then on to the stand ({h2})"}
    if standing == "on the ground": out["lies_in"] = lies_in
    return out


def _windows(vals, t0=0):
    """[[t0, t1 exclusive, value]] for each run of equal values in a list of seconds."""
    out = []
    for i, v in enumerate(vals):
        if out and out[-1][2] == v and out[-1][1] == t0 + i: out[-1][1] = t0 + i + 1
        else: out.append([t0 + i, t0 + i + 1, v])
    return out


def cap_links(M):
    """(c) Every capture before `over`: the capping team, its lead just before and with the cap landed (as `flagchain._events` sizes a cap), the
    seconds the stand had been held when it was taken (`held_s`: from the start of the other team's hold, `flagchain.holds`; None on a free
    stand; stored for "gaining across exchanges", asked of him, and called nothing), and each chain whose span (its reset to its `to`) holds
    it, with its place in that chain's story. The story is the chain's own links and those of the chains it continues, with every capture in
    its span a link (Fable Analysis 28, mend 2): a capture that moved the lead by less than PART_RUN_GAIN (a flag already in hand at the stand
    counts a full flag, R-408, unchanged) is a link marked `small`, and is not in `flagchain`'s stored links (`stored_in` None)."""
    import flagchain
    from common import PART_RUN_GAIN
    st, over = M.st, M.over
    CH = flagchain.chains(M)
    H = flagchain.holds(M)

    def story(i, seen=()):
        c = CH[i]
        own = [(i, k) for k in range(len(c.get("links") or ()))]
        j = c.get("continues")
        return (story(j, seen + (i,)) if j is not None and j not in seen else []) + own

    caps = []
    for c, h in st.caps:
        if not (0 <= c < over) or h not in st.teams: continue
        a, b = M.lead_value(h, max(int(c), 0), True), M.lead_value(h, max(int(c) - 1, 0))
        size = None if a is None or b is None else round(a - b, 2)
        on = next((x for x in reversed(H) if x["start"] < c - 1e-6), None)
        held = round(c - on["start"], 1) if on is not None and on["tm"] != h else None
        caps.append({"t": round(c, 1), "tm": h, "lead_before": b, "lead_after": a, "size": size, "small": size is None or abs(size) < PART_RUN_GAIN,
                     "held_s": held, "chains": []})
    for i, ch in enumerate(CH):
        if ch.get("not_read") or ch.get("reset") is None: continue
        S = [("stored", j, k, CH[j]["links"][k]["t"]) for j, k in story(i)]
        r0, to = ch["reset"]["t"], ch["to"]
        for x in caps:
            stored = next(((j, k) for kd, j, k, _t in S if kd == "stored" and CH[j]["links"][k]["kind"] == "cap" and CH[j]["links"][k]["tm"] == x["tm"]
                           and abs(CH[j]["links"][k]["t"] - x["t"]) < 0.05), None)
            if stored is None and r0 - 1e-6 <= x["t"] <= to: S.append(("small", None, None, x["t"]))
        S.sort(key=lambda y: y[3])
        e = ch["end"]
        for x in caps:
            for n, (kind, j, k, tt) in enumerate(S):
                hit = (kind == "small" and abs(tt - x["t"]) < 0.05) or (kind == "stored" and CH[j]["links"][k]["kind"] == "cap" and
                                                                          CH[j]["links"][k]["tm"] == x["tm"] and abs(CH[j]["links"][k]["t"] - x["t"]) < 0.05)
                if hit:
                    x["chains"].append({"chain": i, "end": {"kind": e["kind"], "tm": e["tm"], "t": e["t"]}, "to": to, "reset_t": r0,
                                        "link": n + 1, "of": len(S), "stored_in": j, "small": kind == "small"})
                    break
    for x in caps:
        if not x["chains"]:
            x["not_a_link"] = (CH[0]["not_read"] if CH and CH[0].get("not_read") else
                               "in no chain's span (no boost or stretch behind is read back over it)")
    return caps


def record(M, over, nm):
    """The per-second block (`bodies["flags"]`): see the module's words."""
    st, m = M.st, M.m
    tag = {tm: m.tag[tm] for tm in st.teams}
    nm_ = lambda a: None if a is None else nm(a)
    secs = range(0, over + 1)
    stand = [st.stand_owner(t)[0] for t in secs]
    standing = {tm: [] for tm in st.teams}
    R = [run_at(M, t) for t in secs]
    for t in secs:
        for tm in st.teams:
            f = R[t]["teams"][tm]
            standing[tm].append((f["standing"], nm_(f["carrier"]), f["brought_up"]))
    return {"standing": {tag[tm]: [[a, b, *v] for a, b, v in _windows(standing[tm])] for tm in st.teams},
            "stand": [[a, b, tag.get(v)] for a, b, v in _windows(stand)],
            "run_s": {tag[tm]: [R[t]["teams"][tm]["run_s"] for t in secs] for tm in st.teams},
            "towards": {tag[tm]: "".join("-" if R[t]["teams"][tm]["run_s"] is None else "?" if R[t]["teams"][tm]["towards"] is None else "1" if R[t]["teams"][tm]["towards"] else "0" for t in secs) for tm in st.teams},
            "dist_how": {tag[tm]: _windows([R[t]["teams"][tm]["dist_how"] for t in secs]) for tm in st.teams},
            "next_s": {tag[tm]: [R[t]["teams"][tm]["next_s"] for t in secs] for tm in st.teams},
            "next_how": {tag[tm]: _windows([R[t]["teams"][tm]["next_how"] for t in secs]) for tm in st.teams},
            "lies_in": {tag[tm]: [w for w in _windows([R[t]["teams"][tm]["lies_in"] for t in secs]) if w[2] is not None] for tm in st.teams},
            "diff_s": [R[t]["diff_s"] for t in secs],
            "next_diff_s": [R[t]["next_diff_s"] for t in secs],
            "gaining": [[a, b, tag.get(v)] for a, b, v in _windows([R[t]["gaining"] for t in secs]) if v is not None],
            "caps": [dict(x, tm=tag[x["tm"]]) for x in cap_links(M)],
            "drops": [dict(x, tm=tag[x["tm"]], by=nm_(x["by"]), taken_by=nm_(x["taken_by"])) for x in drops(M) if x["t"] <= over],
            "note": ("round 6, item 4 (R-1081): stored facts, judged by nothing; run_s = distance to the stand over CARRY_SPEED, walked where the hall "
                     "gives a walk, else the straight line (dist_how says which each second); diff_s = team 1 less team 2 while both flags are out")}


# ---- round 8, job B (Fable Analysis 42's read 6, section 2): a flag dropped, handed on or left lying

def drops(M):
    """Every time a flag was put down and not capped (every carry of `Moments.flag_lives` that ends on the ground), in time order. Stored facts, judged
    by nothing and read by nothing (R-496). Each: {"tm", "t", "by", "why", "before_clock", "spot", "spot_from", "place", "enemy_near", "mates_near",
    "then", "taken_by", "handed", "lay_s", "lay_to_over", "lost", "foe_caps", "returned_s", "other_stand"}.
      tm, t, by     whose flag, the second it was put down (the observer's clock, to the tenth) and who put it down.
      why           "died" (dead that second or the next, as `jobs.flag_hands` reads `dead`); "handed on" (alive, with a team mate within an aggro
                    bubble of it, FIGHT_CLOSE: a hand-off tried, whatever came of it, R-630, read before the result); "dropped" (alive, no team mate
                    that near). The label "dropped to answer a split" is not read here: it needs the cut (read 6).
      before_clock  put down before the match clock (held before the gates and put down as they opened, R-586); its spot is the flag object.
      spot          where it lay: gvg.report's flag object recorded at the put-down (R-481; within 1.5 s and 2 x RETURN_R of the carrier's last
                    position, as `Moments.flag_lives` matches it), else the carrier's last position; spot_from says which; place: "own base",
                    "field", "stand" or "enemy base" (`lying`'s words), None without a labelled hall.
      enemy_near, mates_near  living players of the other team and of his own within FIGHT_CLOSE of the spot at the put-down.
      then          "a team mate took it up", "its carrier took it up again", "returned" or "left lying" (to the match's end); taken_by the player
                    who took it up (a team mate or the carrier) or, for a return, the living enemy nearest it (`Moments.flag_lives`' `returned`,
                    None where nobody stood within RETURN_R); handed: the take-up is the same run going on (`Moments.handed_on`, R-580).
      lay_s         seconds it lay: to the take-up, to the return (gvg.report's flag object at the spawn, R-481), or to `Moments.over` for a flag
                    left lying (lay_to_over True).
      lost          what the team lost in those seconds: "returned" (the flag went back to its spawn) and/or "the other team capped" (a capture
                    of the other team inside the lie, `GameState.caps`); [] where neither; foe_caps the seconds of those captures.
      returned_s    for a return, seconds from the put-down to the flag object at the spawn; other_stand: put on the hall's other flag stand (it goes
                    back at once, `Moments.flag_lives`)."""
    K = M.__dict__.get("_flagdrops")
    if K is not None: return K
    from common import FIGHT_CLOSE, RETURN_R
    st, T, over = M.st, M.T, M.over
    sec = lambda t: min(max(int(t), 0), T)
    try: fo = M.m.extras().flag_objects
    except Exception as e: raise ValueError(f"flagstate.drops: gvg.report's flag objects cannot be read ({e!r:.80}): fetch the replays branch again (R-460)")
    caps = sorted((float(c), h) for c, h in st.caps if h in st.teams)
    out = []
    for L in M.flag_lives():
        tm, cs = L["team"], L["carries"]
        foe = 3 - tm
        for i, c in enumerate(cs):
            a, t1 = c[0], c[2]
            if t1 is None: continue                                      # still in his hands at the end
            if L["how"] == "captured" and i == len(cs) - 1: continue      # capped, not put down
            t1 = float(t1); u = sec(t1)
            pos = M.P[a][u] if t1 >= 0 else None
            if t1 >= 0 and not pos:                                       # no position this second: his last one in this carry
                v = u
                while v >= sec(c[1]) and not M.P[a][v]: v -= 1
                pos = M.P[a][v] if v >= 0 and M.P[a][v] else None
            obj = [q for tq, _i, _k, q in fo if t1 - 1.5 <= tq <= t1 + 1.5 and (pos is None or math.dist(q[:2], pos[:2]) < 2 * RETURN_R)]
            if t1 < 0: obj = [q for tq, _i, _k, q in fo if abs(tq - t1) <= 0.5]
            spot, frm = ((obj[-1], "gvg.report's flag object at the put-down") if obj else (pos, "the carrier's last position") if pos else
                         (None, "not read: no flag object at the put-down and no position for the carrier"))
            place = None
            if spot is not None and M.hall is not None:
                k, sd = M.hall.place(spot)
                place = "stand" if k in ("stand", "greater stand") else "field" if k == "field" or sd is None else "own base" if sd == st.side.get(tm) else "enemy base"
            near = lambda team, skip=None: (None if spot is None else
                                            sum(1 for b in st.players[team] if b != skip and M.AL[b][u] and M.P[b][u] and math.dist(M.P[b][u][:2], spot[:2]) <= FIGHT_CLOSE))
            dead = t1 >= 0 and not (M.AL[a][u] and M.AL[a][min(u + 1, T)])
            mates = near(tm, a)
            why = "died" if dead else "handed on" if mates else "dropped"
            rec = {"tm": tm, "t": round(t1, 1), "by": a, "why": why, "before_clock": t1 < 0, "spot": None if spot is None else [round(spot[0]), round(spot[1])],
                   "spot_from": frm, "place": place, "enemy_near": near(foe), "mates_near": mates, "then": None, "taken_by": None, "handed": False,
                   "lay_s": None, "lay_to_over": False, "lost": [], "foe_caps": [], "returned_s": None, "other_stand": False}
            if i + 1 < len(cs):
                c2 = cs[i + 1]
                end = float(c2[1])
                rec.update(then="its carrier took it up again" if c2[0] == a else "a team mate took it up", taken_by=c2[0],
                           handed=c2[0] != a and bool(M.handed_on(c, c2)))
            elif L["how"] == "returned":
                end = float(L["end"]); ret = L.get("returned")
                rec.update(then="returned", taken_by=ret[1] if ret else None, returned_s=round(max(end - t1, 0), 1), other_stand=bool(L.get("other_stand")))
                rec["lost"].append("returned")
            else:
                end = float(over); rec.update(then="left lying", lay_to_over=True)
            rec["lay_s"] = round(max(end - max(t1, 0.0), 0.0), 1)
            rec["foe_caps"] = [round(tc, 1) for tc, h in caps if h == foe and max(t1, 0.0) < tc <= end]
            if rec["foe_caps"]: rec["lost"].append("the other team capped")
            out.append(rec)
    out.sort(key=lambda x: (x["t"], x["tm"]))
    M.__dict__["_flagdrops"] = out
    return out


# ---- the usual defender (R-1068)

def _build(M):
    """{tm: (by_build, how, second, how)} once a match."""
    K = M.__dict__.get("_flagdef")
    if K is not None: return K
    import tested
    m, st, over = M.m, M.st, M.over
    slot = tested._slots(M)
    secs = collections.Counter()
    for a, spans in M.carry.items():
        for s, e in spans:
            s, e = max(float(s), 0.0), min(float(e) if e is not None else over, over)
            if e > s: secs[a] += e - s
    K = {}
    for tm in st.teams:
        ps = st.players[tm]
        mesa = [a for a in ps if str(m.roles[a]).startswith("Mes/A")]
        if mesa: by, how = mesa[0], "Mes/A"
        else:
            mid = [a for a in ps if line(m, a) == "midline" and not (SMITE_OUT and monk_kind(m, a) == "smite")]
            best = max(mid, key=lambda a: (secs[a], -(slot.get(a) or 9)), default=None)
            if best is not None and secs[best] > 0: by, how = best, f"midline, most carrying ({round(secs[best])} s)"
            else: by, how = None, "no Mes/A and no midline player carried a flag in this match"
        eights = [a for a in ps if slot.get(a) == 8]
        if not eights: sec_, show = None, "no party slot 8 in gvg.report's record of the match"
        elif monk_kind(m, eights[0]) != "backline": sec_, show = None, "the slot 8 player is not a backline monk by his bar (R-698)"
        else: sec_, show = eights[0], "slot 8, a backline monk by his bar"
        K[tm] = (by, how, sec_, show)
    M.__dict__["_flagdef"] = K
    return K


def _splits(M):
    S = M.__dict__.get("_flagsplit")
    if S is None:
        S = collections.defaultdict(list)
        for r in M.attempts():
            if r["kind"] != "split": continue
            for a, mem in zip(r["ids"], r["members"]): S[a] += [tuple(z) for z in (mem.get("spans") or [[mem["from"], mem["to"]]])]      # his own spells where the record keeps them (step 6a)
        M.__dict__["_flagsplit"] = S
    return S


def _largest(M, tm, u):
    m = M.m
    fs = [f for f in M.fights(u) if f["ids"][tm]]
    if not fs: return frozenset()
    f = max(fs, key=lambda f: (len(f["ids"][tm]), sum(1 for a in f["ids"][tm] if monk_kind(m, a) == "backline"), f["n"][1] + f["n"][2]))
    return f["ids"][tm]


def _state(M, a, tm, t, u):
    if a is None: return None
    if not M.AL[a][u]: return "dead"
    if M.carrying(a, u): return "carrying"
    if any(s <= t <= e for s, e in _splits(M).get(a, ())): return "on a split"
    return "free" if a in _largest(M, tm, u) else "away"


def defender_at(M, t):
    u = _check(M, t)
    K = _build(M)
    out = {}
    for tm in M.st.teams:
        by, how, sec_, show = K[tm]
        out[tm] = {"by_build": by, "by_build_how": how, "second": sec_, "second_how": show,
                   "state": {"by_build": _state(M, by, tm, t, u), "second": _state(M, sec_, tm, t, u)},
                   "by_habit_not_read": "joined at query"}
    return out


# ---- command line

def _load(rid):
    from replaylib import Match
    from state import GameState
    from scoreboard import Scoreboard
    import common, moments
    rid = next((r for r in common.replay_ids() if r.startswith(rid)), rid)
    st = GameState(Match.from_branch(rid))
    return moments.Moments(st, Scoreboard(st))


def _clock(s):
    mm, ss = s.split(":"); return int(mm) * 60 + int(ss)


def _show(M, t):
    m = M.m
    F, D = flag_at(M, t), defender_at(M, t)
    role = lambda a: None if a is None else f"{m.tag[m.team(a)]} {m.roles[a]}"
    F = dict(F, flags=[dict(f, carrier=role(f["carrier"]), runner=role(f["runner"])) for f in F["flags"]], at_home={m.tag[k]: [m.roles[a] for a in v] for k, v in F["at_home"].items()})
    D = {m.tag[k]: dict(v, by_build=role(v["by_build"]), second=role(v["second"])) for k, v in D.items()}
    print(f"{t // 60}:{t % 60:02d}  ({m.tag[1]} = 1, {m.tag[2]} = 2)")
    print(json.dumps(F, default=str)); print(json.dumps(D, default=str))


def count(rids):
    tot_state, tot_stand, src = collections.Counter(), collections.Counter(), []
    for rid in rids:
        M = _load(rid); m = M.m
        K = _build(M)
        for tm in M.st.teams:
            by, how, sec_, show = K[tm]
            src.append((rid[:8], m.tag[tm], "Mes/A" if how == "Mes/A" else (m.roles[by] if by is not None else "none"), how, m.roles[sec_] if sec_ is not None else show))
        for t in range(0, int(M.over) + 1):
            D = defender_at(M, t)
            for tm, v in D.items():
                tot_state[("by_build", v["state"]["by_build"])] += 1
                tot_state[("second", v["state"]["second"])] += 1
            for f in flag_at(M, t)["flags"]:
                tot_stand[f["standing"] + (" (brought up)" if f["brought_up"] else "")] += 1
    print("defender by build:")
    for r in src: print("  ", *r, sep=" | ")
    print("seconds by state:", dict(sorted(tot_state.items(), key=str)))
    print("flag-seconds by standing:", dict(tot_stand))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(0)
    if a[0] == "count": count(a[1:]); sys.exit(0)
    if a[0] == "run":
        M = _load(a[1]); m = M.m
        for s in a[2:]:
            R = run_at(M, _clock(s))
            for x in R["teams"].values(): x["carrier"] = None if x["carrier"] is None else m.roles[x["carrier"]]
            print(s, f"({m.tag[1]} = 1, {m.tag[2]} = 2)", json.dumps(R, default=str))
        sys.exit(0)
    if a[0] == "caps":
        M = _load(a[1]); m = M.m
        for x in cap_links(M): print(f"{int(x['t']) // 60}:{int(x['t']) % 60:02d}", m.tag[x["tm"]], json.dumps({k: v for k, v in x.items() if k not in ("t", "tm")}))
        sys.exit(0)
    if a[0] == "drops":
        M = _load(a[1]); m = M.m
        role = lambda x: None if x is None else f"{m.tag[m.team(x)]} {m.roles[x]}"
        for x in drops(M):
            t = max(int(x["t"]), 0)
            print(f"{t // 60}:{t % 60:02d}", m.tag[x["tm"]], json.dumps(dict({k: v for k, v in x.items() if k not in ("t", "tm")}, by=role(x["by"]), taken_by=role(x["taken_by"]))))
        sys.exit(0)
    M = _load(a[0])
    for s in a[1:]: _show(M, _clock(s))
