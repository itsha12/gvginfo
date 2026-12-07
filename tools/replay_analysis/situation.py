"""The state on the map at a second (round 4, piece 1; Fable Analysis 25, R-1067 to R-1070): the groups, each team's damage and backline monks in
each, who has the job to kill there with and without a weapon character carrying a flag (R-1064), and why every player away from his team's
largest group is away. Facts only: no play reads them and none is added or moved (R-496). Agents are agent numbers here; the joiner turns them
into role names at storage.

    groups_at(M, t, weapon=None) -> [{"place", "ground", "ids", "damage", "monks", "damage_carrier_out", "job", "job_carrier_out", "job_two_more",
                                      "smiters", "ritualists", "at_stand", ...}]
    away_at(M, t) -> {agent: {"why": running | split | defending | dead | back | other, "place", "ground", ...}}

Read from:
  the groups       `Moments.fights(t)` (never `Moments.MAIN`): living players of both teams in one fight (`Moments.linked`, the side fights cut off as
                   there). A living player linked to nobody is a group of one. Dead players are in no group.
  monks, damage    `common.monk_kind == "backline"` is a monk (R-698); every other player is damage, a smiter and a Ritualist healer included (R-457,
                   R-699).
  the job          `facts.ratio_job` on team 1's view: "ours" is 1, "theirs" 2, "both meet" "both", "neither meets" "none". A group holding one team
                   only has nobody to kill: "none"; and a side with no damage in the group never holds the job there (both Claude's choices,
                   listed on the hand-in page: ratio_job alone gives a side the job against no monk, R-462, with no enemy or nothing to kill with).
  two more         `job_two_more`: the same, with the line at damage of monks + 2 and against no monk as R-462 (Fable Analysis 25 after T2: two on
                   one kills 0.15 a minute, three on one 0.46), the carrier out; `job_two_more_carrier_in` with him counted. Stored beside R-457's job
                   until he rules (his question 1); nothing reads either.
  smiters, rits    per group and team, the smiters (`monk_kind` "smite") and Ritualists (primary) among its damage, for the Ritualist test.
  at stand         `at_stand` is true on the one group with a player nearest the flag stand (`stand_d`, that player's distance).
  carrier out      a player in `st.carrier(t)` for whom `weapon(m, a)` holds is left out of his team's damage (R-1064). `weapon` defaults to this
                   module's stand-in (`weapon_standin`) until the joiner swaps in `common.weapon_character`.
  away             his team's main team (`Moments.main_team`, R-335: the group on the flag stand side; ENGINE_NOTES 11), not the group with
                   most living players (Fable Analysis 26, fa26-round4.md: that was MAIN's own test by another name; `largest` is kept, read by
                   nothing). Every other player of the team, living or dead, is away, with the first why that holds of:
                     dead       not alive at t with a death at or after 0:00 and by t (a death before the match clock is no death: such a player is
                                "other", `dead_before_clock`); `res_in` seconds to the base res (`GameState.next_res`), `res_ready` whether any living
                                team mate holds a res he can use (`features._res_ready`)
                     running    in two phases (`phase`): "carrying", a live flag of `Moments.flag_lives` in his hands (a carry of it open at t) that
                                is not only brought up with the team (`Moments.not_run` on the life, R-505); "going back", from the engine's set-off to
                                his pickup (`Moments.run_starts`, `set_off`; not `not_run`)
                     split      a member of a split record of `Moments.attempts` (not a lone "other", not left behind, R-381) inside his own span on it, from when he leaves (`left`) to `to`
                     defending  a defender of an enemy split record then (`answer.ids`), or an answerer of it in `facts3.split_answer` from its arrival
                                to the split's end
                     back       stood up at his own base (alive at t, dead at some second of the last BACK_S, and at his own base or spawn when he
                                stood up), or his span on a split record ended in the last BACK_S
                     other      none of these
                   Every entry carries `place` (`Moments.place_words` of `place_at`) and `ground` (0, 1, 2), or `place_not_read` with the reason.
Nothing is read past `Moments.over` (R-460): a second after it raises."""
import collections
from common import monk_kind, skill_row, SPLIT_STEP
from state import d

BACK_S = 20                   # a player stood up at his base, or off a split record, this recently is coming back (Fable Analysis 25, specification 2)
WEAPON_PRIMARY = ("Warrior", "Ranger", "Dervish", "Paragon")      # weapon characters by primary (R-344, R-1064)
DAGGER_TYPES = ("Lead Attack", "Off-Hand Attack", "Dual Attack")   # an Assassin with WEAPON_DAGGERS or more of these on his bar is a weapon character
WEAPON_DAGGERS = 2
# R4-JOIN WEAPON SWAP: when piece 3 lands, `common.weapon_character` replaces the stand-in here, and only here (the joiner, R-1070):
#     from common import weapon_character as WEAPON
WEAPON = None                 # set below to the stand-in; every reading of this module asks WEAPON when no weapon is passed
JOB = {"ours": 1, "theirs": 2, "both meet": "both", "neither meets": "none"}


def weapon_standin(m, a):
    """Is this player a weapon character (R-1064; the stand-in until `common.weapon_character` is joined): primary Warrior, Ranger, Dervish or Paragon, or
    an Assassin with two or more Lead, Off-Hand or Dual attacks on his bar."""
    p = m.A[a].get("p")
    if p in WEAPON_PRIMARY: return True
    if p != "Assassin": return False
    rows = [skill_row(b, m.sk(b)) for b in m.A[a].get("bar") or [] if b]
    return sum(1 for r in rows if r and r.get("type") in DAGGER_TYPES) >= WEAPON_DAGGERS


WEAPON = weapon_standin        # R4-JOIN WEAPON SWAP (above): the stand-in until piece 3


def _cache(M):
    return M.__dict__.setdefault("_situation", {})


def _check(M, t):
    t = int(t)
    if t < 0 or t > M.over: raise ValueError(f"situation: second {t} is outside the match (0 to Moments.over {M.over}); nothing is read past it (R-460)")
    return t


def _job(ratio_job, D, mk):
    """`facts.ratio_job` from team 1's view, as 1, 2, "both" or "none"; a side with no damage in the group has nothing to kill with, so it never holds
    the job there (ratio_job alone gives it the job against no monk, R-462: Men v HC 8:48, Men's lone 7 Monk against three of HC's, is HC's job)."""
    j = JOB[ratio_job(D[1], mk[1], D[2], mk[2])]
    has = {tm: D[tm] > 0 for tm in (1, 2)}
    if j == "both": return 1 if has[1] and not has[2] else 2 if has[2] and not has[1] else "both" if has[1] else "none"
    return j if j == "none" or has[j] else "none"


def _two_more(dk, mk, do, mo):
    """`facts.ratio_job`'s shape with "two more than the monks" as the line (Fable Analysis 25 after T2: met at damage of monks + 2; against no monk as
    R-462, always)."""
    a, b = mo > 0 and dk >= mo + 2, mk > 0 and do >= mk + 2
    jk, jo = mo == 0 or (a and not b), mk == 0 or (b and not a)
    if jk and not jo: return "ours"
    if jo and not jk: return "theirs"
    if (jk and jo) or (a and b): return "both meet"
    return "neither meets"


def _ground(M, side):
    """0 for nobody's ground, else the team whose side of the hall it is."""
    if side is None: return 0
    return next((tm for tm, sd in M.st.side.items() if sd == side), 0)


def groups_at(M, t, weapon=None):
    """The groups on the map at second t, largest first (the order of `Moments.fights`)."""
    t = _check(M, t)
    weapon = weapon or WEAPON
    from facts import ratio_job
    m, C = M.m, _cache(M)
    key = ("groups", t, weapon)
    if key in C: return C[key]
    carriers = set(M.st.carrier(t))
    stand = M.st.geo.stand if M.st.geo is not None else None
    out = []
    for f in M.fights(t):
        ids = {tm: sorted(f["ids"].get(tm, ())) for tm in (1, 2)}
        mk = {tm: sum(1 for a in ids[tm] if monk_kind(m, a) == "backline") for tm in (1, 2)}
        dmg = {tm: len(ids[tm]) - mk[tm] for tm in (1, 2)}
        out_c = {tm: sum(1 for a in ids[tm] if a in carriers and monk_kind(m, a) != "backline" and weapon(m, a)) for tm in (1, 2)}
        dco = {tm: dmg[tm] - out_c[tm] for tm in (1, 2)}
        both = bool(ids[1]) and bool(ids[2])
        job = lambda D, f=ratio_job: _job(f, D, mk) if both else "none"
        smi = {tm: sum(1 for a in ids[tm] if monk_kind(m, a) == "smite") for tm in (1, 2)}
        rit = {tm: sum(1 for a in ids[tm] if m.A[a].get("p") == "Ritualist") for tm in (1, 2)}
        near = min((d(M.P[a][t], stand) for tm in (1, 2) for a in ids[tm] if M.P[a][t]), default=None) if stand else None
        out.append({"place": f["place"], "kind": f["kind"], "ground": _ground(M, f["side"]), "ids": ids, "damage": dmg, "monks": mk,
                    "damage_carrier_out": dco, "carriers_out": {tm: [a for a in ids[tm] if a in carriers and monk_kind(m, a) != "backline" and weapon(m, a)] for tm in (1, 2)},
                    "job": job(dmg), "job_carrier_out": job(dco), "job_two_more": job(dco, _two_more), "job_two_more_carrier_in": job(dmg, _two_more),
                    "smiters": smi, "ritualists": rit, "at_stand": False, "_stand_d": near})
    if stand is None: raise ValueError("situation: the hall has no flag stand, so the group at the stand cannot be read (R-460)")
    ds = [(g["_stand_d"], i) for i, g in enumerate(out) if g["_stand_d"] is not None]
    if ds: out[min(ds)[1]]["at_stand"] = True
    for g in out:
        sd_ = g.pop("_stand_d")
        g["stand_d"] = round(sd_) if sd_ is not None else None
    C[key] = out
    return out


def largest(M, t, tm, weapon=None):
    """The group holding most of team tm's living players at t (ties: the larger group, then the order of `fights`); None when none of them lives."""
    gs = [g for g in groups_at(M, t, weapon) if g["ids"][tm]]
    if not gs: return None
    return max(enumerate(gs), key=lambda x: (len(x[1]["ids"][tm]), len(x[1]["ids"][1]) + len(x[1]["ids"][2]), -x[0]))[1]


def _runs(M):
    """Per player, the open carries of flag lives that are runs: [(start, end)], not only brought up with the team (R-505)."""
    C = _cache(M)
    if "runs" not in C:
        R = collections.defaultdict(list)
        lives = C.setdefault("lives", [])
        for L in M.flag_lives():
            r = dict(L, tm=L["team"]); lives.append(r)        # kept, so brought_up's cache (by the record's id) stays good
            if M.not_run(r): continue
            for a, s, e in L["carries"]:
                R[a].append((s, e if e is not None else (L["end"] if L["end"] is not None else M.T)))
        G = collections.defaultdict(list)                     # going back: from the engine's set-off to the pickup (run_starts, R-548), not only brought up
        for r in M.run_starts():
            if r.get("set_off") is None or r.get("pickup") is None or M.not_run(r): continue
            G[r["a"]].append((r["set_off"], r["pickup"]))
        C["runs"], C["going"] = R, G
    return C["runs"]


def _splits(M):
    """Split records of `Moments.attempts` (not a lone "other", not left behind): per player his spans on them [(from, to)], and the defenders of each
    [(t_in, t1, defender ids)]."""
    C = _cache(M)
    if "splits" not in C:
        on, dfd, ends = collections.defaultdict(list), collections.defaultdict(list), {}
        for x in M.attempts():
            if x["kind"] != "split" or x.get("solo") == "other" or x.get("left_behind"): continue
            for a, mm in zip(x["ids"], x["members"]):
                ends[(a, mm["to"])] = x.get("end")             # how his span ended: the attempt's own end reason ("main team joined" among them; fault B, stored only)
                on[a].append((mm["left"] if mm.get("left") is not None else mm["from"], mm["to"]))   # from when he leaves (`left`), not when he arrives (Fable Analysis 26, mend 3)
            for b in (x.get("answer") or {}).get("ids") or ():
                dfd[b].append((x["t_in"], x["t1"]))
        import facts3
        rid = {(M.m.team(a), M.m.roles[a]): a for a in M.m.PL}
        for r in facts3.split_answer(M):
            for role in r["answerers"]:
                b = rid.get((r["tm"], role))
                if b is None: raise ValueError(f"situation: answerer {role} of {r['team']} has no agent (R-460)")
                dfd[b].append((r["arrived"], r["split"]["t_end"]))
        C["splits"] = (on, dfd); C["split_ends"] = ends
    return C["splits"]


def _sb(M):
    if M.sb is None:
        C = _cache(M)
        if "sb" not in C:
            from scoreboard import Scoreboard
            C["sb"] = Scoreboard(M.st)
        return C["sb"]
    return M.sb


def _deaths(M, a, t):
    return [td for td in M.st.death_times.get(a, ()) if 0 <= td < t + 1]       # a death within second t is in it (Men v HC 6:56: the joiner's check)


def away_at(M, t, weapon=None):
    """{agent: {"why", ...}} for each player, living or dead, not in his team's main team at second t (`Moments.main_team`, R-335)."""
    t = _check(M, t)
    C = _cache(M)
    key = ("away", t, weapon)
    if key in C: return C[key]
    m, st, out = M.m, M.st, {}
    runs, (on, dfd) = _runs(M), _splits(M)
    from features import _res_ready
    for tm in (1, 2):
        main = set(M.main_team(tm, t))                       # R-335 (ENGINE_NOTES 11), not the largest group by count (Fable Analysis 26, fa26-round4.md, mend 1)
        u = t - t % SPLIT_STEP                               # main_team is kept every SPLIT_STEP and read at the even second u at or before t:
        main_next = set(M.main_team(tm, min(u + SPLIT_STEP, M.T))) if u != t else main     # a player's place against it is read at a second where he
        for a in st.players[tm]:                             # is alive or dead as he is at t (Fable Analysis 26, fa26-free.md, fault A): dead at t, "dead" (H16
            in_main = (a in main_next) if (M.AL[a][t] and not M.AL[a][u]) else (a in main)  # 3:33); alive at t but dead at u, the next even second's main team
            if in_main and M.AL[a][t]:
                if any(s <= t < e for s, e in C["going"].get(a, ())):   # going back from the engine's set-off, whatever group `fights` still
                    out[a] = {"why": "running", "phase": "going back"}                # holds him in (Fable Analysis 26, fa26-round4.md, mend 2)
                continue
            alive = M.AL[a][t]
            if not alive:
                if not _deaths(M, a, t):
                    out[a] = {"why": "other", "dead_before_clock": True, "note": "not alive, with no death between 0:00 and this second: a death before the match clock is no death"}
                    continue
                mates = [b for b in st.players[tm] if b != a and M.AL[b][t]]
                out[a] = {"why": "dead", "since": max(_deaths(M, a, t)), "res_in": round(st.next_res(t) - t, 1),
                          "res_ready": any(_res_ready(_sb(M), b, t) for b in mates), "res_ready_by": [b for b in mates if _res_ready(_sb(M), b, t)]}
                continue
            if any(int(s) <= t <= e for s, e in runs.get(a, ())):      # a carry begun within second t is in it: the pickup second is no "other" (the joiner's check)
                out[a] = {"why": "running", "phase": "carrying"}; continue
            if any(s <= t < e for s, e in C["going"].get(a, ())):
                out[a] = {"why": "running", "phase": "going back"}; continue
            if any(s <= t <= e for s, e in on.get(a, ())):
                out[a] = {"why": "split"}; continue
            if any(s <= t <= e for s, e in dfd.get(a, ())):
                out[a] = {"why": "defending"}; continue
            up = [u for u in range(max(t - BACK_S, 0), t) if not M.AL[a][u]]
            if up:
                u1 = up[-1] + 1                                # the second he stood up
                if M.P[a][u1] and M.at_home(a, u1, tm):
                    out[a] = {"why": "back", "from": "base res" if _deaths(M, a, u1) else "stood up", "since": u1}; continue
            left = [e for s, e in on.get(a, ()) if t - BACK_S <= e < t]
            if left:                                          # fault B (Fable Analysis 26, fa26-free.md) waits for the next round; two fields stored so the trial counts it, no test on either:
                e1 = max(left)                                # how the span ended, and whether he is in main_team once it has ended: the first main team kept
                ue = int(e1) - int(e1) % SPLIT_STEP + SPLIT_STEP   # after his span's last second (at the step holding that second he is still on the split,
                out[a] = {"why": "back", "from": "split", "since": e1, "split_end": C["split_ends"].get((a, e1)),     # so read there it was False on all 968)
                          "in_main_team_at_end": a in set(M.main_team(tm, min(ue, M.T)))}; continue
            out[a] = {"why": "other"}
    for a, v in out.items():
        if M.P[a][t]:
            k, sd = M.place_at(a, t)
            v["place"], v["ground"] = M.place_words(k, sd), _ground(M, sd)
        else: v["place"], v["ground"] = None, None; v["place_not_read"] = "no position recorded at this second"
    C[key] = out
    return out


def _main():
    import sys
    from replaylib import Match
    from state import GameState
    from scoreboard import Scoreboard
    from moments import Moments
    rid, ts = sys.argv[1], sys.argv[2:]
    st = GameState(Match.from_branch(rid)); M = Moments(st, Scoreboard(st))
    m = M.m
    role = lambda a: f"{m.tag[m.team(a)]} {m.roles[a]}"
    for s in ts:
        mm, ss = s.split(":") if ":" in s else (0, s)
        t = int(mm) * 60 + int(ss)
        print(f"== {rid[:8]} {s} (t={t}) carriers {[role(a) for a in st.carrier(t)]}")
        for g in groups_at(M, t):
            print(f"  {g['place']!s:28} ground {g['ground']}  job {g['job']!s:5} carrier out {g['job_carrier_out']!s:5}  "
                  + "  |  ".join(f"{m.tag[tm]} dmg {g['damage'][tm]} ({g['damage_carrier_out'][tm]}) monks {g['monks'][tm]}: {', '.join(m.roles[a] for a in g['ids'][tm])}" for tm in (1, 2)))
        for a, v in away_at(M, t).items():
            print(f"  away {role(a)}: {v}")
        print("  " + "; ".join(f"{g['place']}{' [stand]' if g['at_stand'] else ''}: two more {g['job_two_more']}, smiters {g['smiters']}, rits {g['ritualists']}" for g in groups_at(M, t)))


if __name__ == "__main__":
    _main()
