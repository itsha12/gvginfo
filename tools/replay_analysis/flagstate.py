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

Usage:  python3 flagstate.py <report id> <m:ss> [<m:ss> ...]   both readings at those seconds
        python3 flagstate.py count <report id> [...]             the counts of the hand-in: the defender's build source, seconds by state, standings"""
import bisect, collections, json, sys
from common import BOOST_EVERY, HOLD_S, BOOST_LATE_S, line, monk_kind

STANDINGS = ("at home", "carried", "at the stand in hand", "on the ground")
STATES = ("free", "carrying", "away", "dead", "on a split")
STAND_AREA = ("stand", "greater stand")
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


def _in_hand(M, C, tm, life, i, u, owner):
    """A flag carried in the stand area at second u: in hand there (R-482, as `jobs.flag_plays` reads it), and the second it came into the area."""
    cs = life["carries"]; a = cs[i][0]
    u0 = u
    while u0 - 1 >= max(int(cs[i][1]), 0) and M.AL[a][u0 - 1] and M.P[a][u0 - 1] and M.place_at(a, u0 - 1)[0] in STAND_AREA: u0 -= 1
    if owner == tm: return True, u0
    if u - u0 >= HOLD_S: return True, u0
    e = cs[i][2]
    hi = min(int(e) if e is not None else M.T, M.T)
    u1 = u
    while u1 + 1 <= hi and M.AL[a][u1 + 1] and M.P[a][u1 + 1] and M.place_at(a, u1 + 1)[0] in STAND_AREA: u1 += 1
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
    if M.AL[a][u] and M.P[a][u] and M.place_at(a, u)[0] in STAND_AREA:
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
    M = _load(a[0])
    for s in a[1:]: _show(M, _clock(s))
