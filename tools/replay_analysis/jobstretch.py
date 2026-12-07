"""Round 4's piece 5 (Fable Analysis 25, R-1067, R-1070): why no kill came while a side had the job to kill. Facts only: no play added or moved, no
card, no wording, and nothing reads them until he says so (R-496). The joiner calls it on every stretch a side holds the job to kill
(`job_carrier_out`, R-457 with R-1064); this module needs no state of its own.

    stretch_facts(M, EX, tm, own_ids, foe_ids, t0, t1) -> dict

M is a Moments, EX its execution.Exec, tm the side holding the job, own_ids its players in the group and foe_ids the other side's players there,
t0 and t1 the stretch in seconds of match time. Agents are agent numbers; the joiner turns them into role names at storage. Nothing is read past
`Moments.over` (a stretch reaching past it is cut there, and says so); a death before the match clock (second 0) is no death.

What it gives back:
  seconds        the stretch's length as read (t1 cut at Moments.over). Events (attempts, kills, interrupts) are read from t0 to t1 both
                 included, so that the kill which ends a stretch is in it; seconds held are the whole seconds from t0 up to, not including, t1
  attempts       the side's kill attempts on foe_ids that begin in the stretch: spikes and bursts (`execution.attempts`) and pressure attempts
                 (`execution.pressure`), each with its kind, target, attackers, whether it killed, and head 1a's landing as stored on it by
                 `facts.attempt_facts` (`facts["landed"]`; a pressure attempt's is stored as not read, as section 47 sets out). A pressure
                 attempt begun inside a spike's own reading (`after_spike`) is listed and left out of `attempts_by_kind`
  kills          deaths of foe_ids in the stretch (from the GameState's death times, cut at Moments.over)
  hindered       for each damage player in own_ids (R-457: every player not a backline monk by his bar, `common.monk_kind`, R-698), his seconds
                 alive in the stretch and of those his seconds blind, snared (a slowing hex), crippled, knocked down and dazed, and the seconds
                 held by any one of them. Round 2 head 4's cover rule (ENGINE_NOTES 47, `facts.hindered`): an interval covers the seconds from
                 its start's to the one before its end's ceiling (a zero-length one its start's second); a knockdown 2 s from each listed
                 knockdown (the replay's `knockdowns`, never the track's 'k'); an untimed effect 8 s; Dazed does not hinder a frontliner
  interrupts     interrupt attempts by own_ids on the backline monks among foe_ids in the stretch, from gvg.report's attempt record (R-639, the
                 file beside the replay), each checked against the replay's own landed interrupts (R-707): landed (gvg.report's hit that the
                 replay holds), hit_not_in_replay (gvg.report's hit the replay does not hold: never counted as landed), missed (with
                 gvg.report's read of the miss), and replay_only (a landed interrupt the replay holds that gvg.report's record does not list)
  their_energy   the seconds of the stretch with their team's lower living backline monk in each of his bands (energy_pool's track, ENGINE_NOTES
                 47 head 3, by reference: pass the match's `energy_pool` record as a keyword argument, else it is built once from M), not read and
                 none alive; where gvg.report has no energy, `their_energy_not_read` says so

The attempts are the engine's own lists: pass them as `attempts` and `pressure` (keyword arguments; the joiner passes moments' ATT_ and PRS_ after
`facts.add`). Without them they are built once from EX and kept on it, with head 4's facts put on them the same way facts.add does.

    python3 jobstretch.py <report id> <team> <t0> <t1> [own agents] [foe agents]    one stretch, printed (groups default to every player)
    python3 jobstretch.py check <report id> ...                                     R-707: gvg.report's interrupt hits against the replay's
"""
import collections, math
from common import monk_kind, line

KINDS = ("blind", "snared", "crippled", "knocked down", "dazed")      # the five the specification names, in its order
MATCH_S = 1.0                  # a gvg.report interrupt hit and a replay interrupt are the same when interrupter and target agree and their seconds are within this


def _lists(M, EX, attempts=None, pressure=None):
    """The kill attempts and pressure attempts with head 4's facts on them: those passed, else built once from EX and kept on it."""
    if attempts is not None: return attempts, list(pressure or [])
    if getattr(EX, "_r4_att", None) is None:
        import execution, facts
        A = execution.attempts(EX); P = execution.pressure(EX, A)
        facts.attempt_facts(M, EX, A, pressure=P)
        EX._r4_att = (A, P)
    return EX._r4_att


def _kinds_of(m, H, a, t):
    """The kinds of KINDS holding player a in second t, by the cover rule of `facts.hindered`; a crippled condition is told apart from a slowing hex."""
    fr = line(m, a) == "frontline"
    cover = lambda s_, e_: math.floor(s_) <= t <= (math.ceil(e_) - 1 if e_ > s_ else math.floor(s_))
    out = set()
    for s_, e_, k, nm in H.get(a, ()):
        if not cover(s_, e_): continue
        if k == "snare": out.add("crippled" if nm == "crippled" else "snared")
        elif k == "dazed":
            if not fr: out.add("dazed")
        elif k in ("blind", "knocked down"): out.add(k)
    return out


def _interrupt_index(m):
    """The replay's landed interrupts by (interrupter, target): [(seconds, interrupt skill id)]."""
    pl = set(m.PL)
    R = collections.defaultdict(list)
    for i in m.o.get("interrupts") or []:
        if i[0] is not None and i[1] in pl and i[3] in pl: R[(i[1], i[3])].append((i[0] / 10, i[2]))
    return R


def _attempt_rows(m):
    """gvg.report's interrupt attempts (R-639): (started s, interrupter, target, hit, read of a miss, skill id). A file without its summary stops the reading."""
    X = m.extras()
    if not X.summary: raise RuntimeError("jobstretch: the file beside the replay holds no gvg.report summary, so no interrupt attempts (R-460)")
    return sorted((r[0] / 10, r[2], r[4], r[5], r[6], r[3]) for r in (X.o.get("attempts") or []) if r[0] is not None)


def interrupts(m):
    """gvg.report's interrupt attempts between players, each hit matched once over the whole match to the nearest replay interrupt of the same
    interrupter on the same target within MATCH_S (R-707), and the replay's interrupts that no hit matched. Cached on the match.
    Returns (rows, replay_only): rows (second, by, on, skill id, how, replay second or None, gvg.report's read of a miss) with how "landed",
    "hit_not_in_replay" or "missed"; replay_only (second, by, on, skill id)."""
    if getattr(m, "_r4_intr", None) is not None: return m._r4_intr
    pl = set(m.PL)
    R = _interrupt_index(m)
    used, rows = set(), []
    for s, by, on, hit, rd, sid in _attempt_rows(m):
        if by not in pl or on not in pl: continue
        if not hit: rows.append((s, by, on, sid, "missed", None, rd)); continue
        near = [u for u, _ in R.get((by, on), ()) if abs(u - s) <= MATCH_S and (by, on, u) not in used]
        u = min(near, key=lambda u: abs(u - s)) if near else None
        if u is None: rows.append((s, by, on, sid, "hit_not_in_replay", None, None))
        else: used.add((by, on, u)); rows.append((s, by, on, sid, "landed", u, None))
    only = sorted((u, by, on, sid) for (by, on), us in R.items() for u, sid in us if (by, on, u) not in used)
    m._r4_intr = (rows, only)
    return m._r4_intr


def _pool_track(M, energy_pool=None):
    """Each team's lower backline monk's band a second (`energy_pool["track"]`, ENGINE_NOTES 47 head 3): the match's record where it is passed,
    else `energy.pool_track` once, kept on M. None where gvg.report has no energy for the match (R-672)."""
    if energy_pool is not None:
        if not energy_pool.get("ok"): return None
        return {int(k): v["bands"] for k, v in energy_pool["track"].items()}
    if not hasattr(M, "_r4_pool"):
        import energy
        M._r4_pool = {tm: B for tm, (B, _) in energy.pool_track(M).items()} if M.m.energy().ok else None
    return M._r4_pool


def stretch_facts(M, EX, tm, own_ids, foe_ids, t0, t1, attempts=None, pressure=None, energy_pool=None):
    m, st = M.m, M.st
    F = EX.F
    own, foe = set(own_ids), set(foe_ids)
    if t0 >= M.over: raise ValueError(f"jobstretch: the stretch starts at {t0}, at or past the match's end ({M.over}); nothing is read past Moments.over")
    end = min(t1, M.over)
    out = {"team": tm, "t0": t0, "t1": end, "seconds": round(end - t0, 1)}
    if end < t1: out["cut_at_over"] = f"the stretch ran to {t1}; read to the match's end at {M.over} (Moments.over)"
    # the attempts and the kills
    A, P = _lists(M, EX, attempts, pressure)
    role = {(m.team(a), m.roles[a]): a for a in m.PL}
    rows = []
    for x in list(A) + list(P):
        if x["tm"] != tm or x["id"] not in foe or not (t0 <= x["t"] <= end): continue
        fx = x.get("facts")
        lan = fx["landed"] if fx else {"read": False, "not_read": "the attempt carries no head 4 facts (facts.attempt_facts was not run on it)"}
        rows.append({"t": x["t"], "kind": "pressure" if x.get("kind") == "pressure" else ("spike" if x.get("hurt") is None else "burst on a hurt player"),
                     "target": x["id"], "attackers": sorted(role[(tm, r)] for r in x.get("attackers") or [] if (tm, r) in role),
                     "killed": bool(x.get("killed")), "landed": lan,
                     "after_spike": x.get("after_spike") if x.get("kind") == "pressure" else None})
    rows.sort(key=lambda r: r["t"])
    out["attempts"] = rows
    out["attempts_by_kind"] = dict(collections.Counter(r["kind"] for r in rows if r["after_spike"] is None))      # a pressure attempt begun inside a spike's reading is that attempt going on: listed, not counted (execution.pressure)
    kills = sorted((td, a) for a in foe for td in st.death_times.get(a, ()) if 0 <= td < M.over and t0 <= td <= end)
    out["kills"] = [{"t": round(td, 1), "who": a} for td, a in kills]
    # the attackers hindered
    import facts
    H = facts.hindrances(m, F)
    hd = {}
    for a in sorted(own):
        if m.team(a) != tm: raise ValueError(f"jobstretch: agent {a} is in own_ids but on team {m.team(a)}, not {tm}")
        if monk_kind(m, a) == "backline": continue
        secs = [t for t in range(math.ceil(t0), math.ceil(end)) if t < M.over and st.alive(a, t)]
        c = collections.Counter()
        anyk = 0
        for t in secs:
            ks = _kinds_of(m, H, a, t)
            for k in ks: c[k] += 1
            anyk += bool(ks)
        hd[a] = {"alive_s": len(secs), "frontline": line(m, a) == "frontline", **{k: c[k] for k in KINDS}, "any": anyk}
    out["hindered"] = hd
    # interrupts on their backline monks
    monks = sorted(a for a in foe if monk_kind(m, a) == "backline")
    out["their_backline_monks"] = monks
    rows_i, only = interrupts(m)
    I = {"landed": [], "hit_not_in_replay": [], "missed": [], "replay_only": []}
    sk = lambda sid: m.sk(sid) if sid else None
    for s_, by, on, sid, how, u, rd in rows_i:
        if by not in own or on not in monks or not (t0 <= s_ <= end): continue
        row = {"t": round(s_, 1), "by": by, "on": on, "skill": sk(sid)}
        if how == "landed": row["replay_t"] = round(u, 1)
        if how == "missed": row["read"] = rd
        I[how].append(row)
    for u, by, on, sid in only:
        if by in own and on in monks and t0 <= u <= end: I["replay_only"].append({"t": round(u, 1), "by": by, "on": on, "skill": sk(sid)})
    I["counts"] = {k: len(v) for k, v in I.items()}
    out["interrupts"] = I
    # their lower backline monk's energy band, by reference to energy_pool (T2: energy moves the kill rate by as much as the ratio's own steps)
    import energy
    trk = _pool_track(M, energy_pool)
    if trk is None: out["their_energy_not_read"] = "gvg.report has no energy for this match (R-672): energy_pool is not read"
    else:
        B = trk[3 - tm]
        name = lambda c: "none alive" if c == "x" else "not read" if c == "-" else energy.POOL_BANDS[int(c)]
        c = collections.Counter(name(B[t]) for t in range(math.ceil(t0), math.ceil(end)) if t < M.over and t < len(B))
        out["their_energy"] = {"lower_monk_band_s": {k: c[k] for k in energy.POOL_BANDS + ("not read", "none alive")},
                               "read_as": "their team's lower living backline monk, every one read (energy_pool's track, ENGINE_NOTES 47 head 3), not the group's alone"}
    if not monks: out["interrupts_not_read"] = "no backline monk of theirs in the group: no interrupt on their monks to count"
    return out


def check(rids):
    """R-707: gvg.report's interrupt hits against the replay's own landed interrupts, match by match (players only), and the replay's interrupts
    gvg.report's record does not list, by interrupting skill."""
    from replaylib import Match
    tot = collections.Counter()
    for rid in rids:
        m = Match.from_branch(rid)
        rows, only = interrupts(m)
        c = collections.Counter(r[4] for r in rows)
        dt = sorted(round(r[5] - r[0], 1) for r in rows if r[4] == "landed")
        by_skill = collections.Counter(m.sk(r[3]) for r in only)
        for k, v in c.items(): tot[k] += v
        tot["replay_only"] += len(only)
        print(f"{rid[:8]}: gvg.report attempts {len(rows)}: hits the replay holds {c['landed']}, hits it does not hold {c['hit_not_in_replay']}, "
              f"missed {c['missed']}; replay interrupts no hit matched {len(only)} {dict(by_skill.most_common(6))}; replay less gvg.report, "
              f"median {dt[len(dt) // 2] if dt else None} s, largest {max(dt) if dt else None} s")
    print("all:", dict(tot))


if __name__ == "__main__":
    import json, sys
    a = sys.argv[1:]
    if a and a[0] == "check": check(a[1:]); sys.exit(0)
    if len(a) < 4: print(__doc__); sys.exit(0)
    from replaylib import Match
    from state import GameState
    from scoreboard import Scoreboard
    from moments import Moments
    import execution
    rid, tm, t0, t1 = a[0], int(a[1]), float(a[2]), float(a[3])
    st = GameState(Match.from_branch(rid))
    M = Moments(st, Scoreboard(st))
    EX = execution.Exec(M, rid)
    own = [int(x) for x in a[4].split(",")] if len(a) > 4 else list(st.players[tm])
    foe = [int(x) for x in a[5].split(",")] if len(a) > 5 else list(st.players[3 - tm])
    print(json.dumps(stretch_facts(M, EX, tm, own, foe, t0, t1), indent=1, default=str))
