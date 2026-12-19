"""Five readings that let held results be stored (PLAN 8, item 15; R-1183; round 12's added list, job H). Stored facts only: no play reads them,
no play moves, nothing is worded, no verdict and no win chance (R-496, R-904). The held results' sizes are not put here (item 10, R-1183).

Each reading is the measurement its held result was filed on, tied to the decision it describes. Written down before it was run:

On every "flag run" and "double run" of the record of decisions (`d["held_reading"]`), read at the runner's leaving his base (`tested.flag_runs`,
the second a serious carrier first stands outside his own pit and base and away from his spawn; the run is that flag life's):
  H57  "held in base":   was his team held in its own base by the other team (`jobs.pinned`, R-434) as he left: the run begun inside a held stretch
                         or up to 4 s after its end, as `facts3.held_runs` reads it. If held: the stretch, the seconds into it, the base res in it,
                         whether the other team's main team had pulled out above our doors (6 s running) by the leave, and the seconds from that to
                         the leave. Beside it: the runner dead on the run, the flag in.
  T6b  "sent after a kill that puts the team up": the kill it was sent after, linked to the run, by the runner's set-off (R-546, the
                         decision's start; its pickup where no set-off is read, as T6b's pool read it), not his leaving the base. A kill is a death
                         of the other team's player after which, at the first whole second, this team has more players alive than they; their
                         base res 30 s or more off and this
                         team's flag at its spawn at that death. One event counted once: a kill within 60 s of the team's last such kill is that
                         kill's (the first is the one linked). The run is within 20 s of it, or 20 to 60 s (kept apart, as the filed pool), or after
                         none; a run that left before the kill is not after it. Under 90 s of the match left at the kill is said. The kill names
                         who died and who hit him last before it, from the raw record.
  H21-cost "the runner's usual run time": the runner's own middle time from leaving to the cap over his captured runs of this match (this run
                         among them, as the kit read it), else his team's middle time, said which; the morale boost their hold of the stand at the
                         leave is building to (every 2 minutes from their cap, as `Moments._boosts`; none where they do not hold it); the
                         last second a run fits (their boost less the usual time) and the leave against it, early (+) or late (-), in H21's
                         bands. H21's spot is said beside it: at 60 s before the last second that fits they hold the stand, our flag is not
                         carried, and that second is 60 s or later.
  Mended after the first one-match trace, to the filed definitions (no figure moved): T6b was first read at the leave from the base, which
  comes 15 to 25 s after the set-off (none within 20 s in ten games); H21's boost was first any later boost of theirs, not their hold's.

On every numbers play of the team up (not after a wipe), a list on the match's `facts3["held_numbers"]` with the play's id, team and first second
(a play itself is never written):
  H6 cut "the monks' energy band": at the play's first second, each of their living backline monks' energy on the pool (C7's reading, his four
                         bands, `energy.pool_side`), whether he is in the fight (the monks `tested.monks_low` reads there), the lower band, one at 28
                         or under, all at 28 or under. Not read where any of them has no reading, or the match has no energy (R-460: said, never blank).
  H34  "push in from the stand": on a numbers play up from kills whose moment is "up on numbers in the main fight, from kills" at the flag stand or
                         the greater stand area, the call the record read 20 s in (pushes in, holds the stand, pushes up: `tested.push_in`), the
                         seconds to their base res in his bands and what came before it (their NPCs, kills, own deaths). The better call is not
                         carried (no verdict). Elsewhere why it is not the spot.

In code: on_decisions(M, D) writes the run fields in place (`decisions.record`); numbers_plays(M, plays) returns the numbers plays' list (`facts3.add`)."""
import statistics
from common import BOOST_EVERY

T6B_SENT_S = 20          # T6b: a runner within 20 s of the kill (t6b-t10b.md, the definitions fixed before the results were read)
T6B_APART_S = 60         # ... a set-off 20 to 60 s on is kept apart; a kill within 60 s of the last is the same event
T6B_RES_S = 30           # their base res 30 s or more off
T6B_LATE_S = 90          # under 90 s of the match left: kept apart
H21_SPOT_S = 60          # H21: the start second S is the last second that fits less 60
LOW_POOL = 28            # his band "13 to 28" and under (POOL_BANDS, 5 December)
RUN_KINDS = ("flag run", "double run")
H21_BANDS = ((60, "more than 60 s early"), (50, "60 to 50 s early"), (40, "50 to 40 s early"), (30, "40 to 30 s early"), (20, "30 to 20 s early"),
             (10, "20 to 10 s early"), (0, "the last 10 s"), (-10, "up to 10 s late"))


def _h21_band(slack):
    for lo, name in H21_BANDS:
        if slack > lo or (lo == 0 and slack >= 0): return name
    return "more than 10 s late"


def _last_hit(M, victim, td):
    """Who of the other team last hit the victim in the 10 s before his death, from the raw record's damage events; None where nobody did."""
    m = M.m
    best = None
    for e in m.o["ev"]:
        if e[1] != "dm" or e[3] != victim or e[0] is None or e[2] not in m.PL or m.team(e[2]) == m.team(victim): continue
        t = e[0] / 10
        if td - 10 <= t <= td and (best is None or t >= best[0]): best = (t, e[2])
    return None if best is None else m.roles[best[1]]


def _kills_up(M, tm):
    """T6b's events for team tm: [{t, victim, last_hit_by, alive, res_in, late}] the first kill of each event."""
    st, m, over, T = M.st, M.m, M.over, M.T
    out, last = [], None
    foe = 3 - tm
    for td, a in sorted((td, a) for a in st.players[foe] for td in st.death_times.get(a, ()) if td < over):
        u = min(int(td) + 1, T)
        us, them = sum(1 for b in st.players[tm] if M.AL[b][u]), sum(1 for b in st.players[foe] if M.AL[b][u])
        if us <= them: continue
        ri = st.next_res(td) - td
        if ri < T6B_RES_S or M.sb.flag(tm, td)[0] != "spawn": continue
        if last is not None and td - last <= T6B_APART_S: continue
        last = td
        out.append({"t": round(td, 1), "victim": m.roles[a], "last_hit_by": _last_hit(M, a, td), "alive": [us, them], "res_in": round(ri, 1),
                    "under_90_s_left": over - td < T6B_LATE_S})
    return out


def _run_of(d, runs, m):
    """The `tested.flag_runs` run that is this decision's flag life: same team, its life's first pickup at the decision's pickup (within 1 s), else its
    leave inside the decision's window; None where the life never left the base (no run to read)."""
    tm = d["tm"]
    c = [i for i, r in enumerate(runs) if r["tm"] == tm and d.get("pickup") is not None and abs(r["start"] - d["pickup"]) <= 1]
    if not c: c = [i for i, r in enumerate(runs) if r["tm"] == tm and d["t0"] - 1 <= r["leave"] <= d["t1"]]
    return c[0] if c else None


def on_decisions(M, D):
    import tested, facts3
    st, m, over = M.st, M.m, M.over
    C = tested._Ctx(M)
    runs = C.runs
    held = facts3.held_runs(M, C)
    hrun, pins = held["runs"], held["stretches"]
    kills = {tm: _kills_up(M, tm) for tm in st.teams}
    took = lambda r: r["end"] - r["leave"] if r["how"] == "captured" and r["end"] is not None else None
    for d in D:
        if d["kind"] not in RUN_KINDS: continue
        i = _run_of(d, runs, m)
        if i is None:
            d["held_reading"] = {"not_read": "no leave from the base is read on this flag life (tested.flag_runs), so no run to read"}; continue
        r, h = runs[i], hrun[i]
        tm, lv = r["tm"], r["leave"]
        x = {"leave": lv, "left_base_by": m.roles[r["runner"]]}      # the carrier who left the base (a hand-off inside it can make him another than the decision's runner)
        # H57
        g = {"held_at_leave": h["held_at_leave"], "runner_died": h["runner_died"], "captured": h["captured"]}
        if h["held_at_leave"]:
            p = next(p for p in pins if p["tm"] == tm and [p["start"], p["end"]] == h["stretch"])
            g.update(stretch=h["stretch"], seconds_into_stretch=h["seconds_into_stretch"], base_res=p["base_res"], res_inside=p["res_inside"],
                     they_had_left=h["they_had_left"], they_left=p["they_left"],
                     leave_after_they_left_s=None if p["they_left"] is None or p["they_left"] > lv else round(lv - p["they_left"], 1))
        x["H57"] = g
        # T6b
        so = d["t0"]                         # T6b's choice is the set-off (R-546: leaving his team for home), the pickup where none is read (`set_off_read`)
        k = max((e for e in kills[tm] if e["t"] <= so and so - e["t"] <= T6B_APART_S), key=lambda e: e["t"], default=None)
        if k is None: x["T6b"] = {"after_a_kill_up": False, "band": "after none", "sent": round(so, 1), "sent_from": "set-off" if d.get("set_off_read", True) else "pickup"}
        else:
            s = round(so - k["t"], 1)
            x["T6b"] = {"after_a_kill_up": s <= T6B_SENT_S, "band": "within 20 s" if s <= T6B_SENT_S else "20 to 60 s (kept apart)", "kill": k, "sent_after_s": s,
                       "sent": round(so, 1), "sent_from": "set-off" if d.get("set_off_read", True) else "pickup"}
        # H21-cost
        own = [took(q) for q in runs if q["runner"] == r["runner"] and took(q) is not None]
        team = [took(q) for q in runs if q["tm"] == tm and took(q) is not None]
        usual, frm = (statistics.median(own), "his own captured runs") if own else (statistics.median(team), "his team's captured runs") if team else (None, None)
        own_lv, since = st.stand_owner(lv)
        nb = None if own_lv != 3 - tm else since + BOOST_EVERY * (int((lv - since) // BOOST_EVERY) + 1)      # the boost their hold at the leave is building to
        c = {"usual_run_s": None if usual is None else round(usual, 1), "usual_from": frm, "runs_counted": len(own) if own else len(team),
             "their_next_boost": nb}
        if nb is None: c["not_read"] = "no boost of theirs is coming: they do not hold the stand at the leave"
        elif nb >= over: c["not_read"] = "their next boost falls at or after the match's end"
        elif usual is None: c["not_read"] = "no captured run of his team in this match to give a usual run time"
        else:
            L = nb - usual; slack = L - lv; S = L - H21_SPOT_S
            own_s = st.stand_owner(S)[0] if S >= 0 else None
            c.update(last_fit=round(L, 1), early_s=round(slack, 1), band=_h21_band(slack),
                     spot={"they hold the stand at S": own_s == 3 - tm, "our flag not carried at S": S >= 0 and M.sb.flag(tm, S)[0] != "carried",
                           "S is 60 s or later": S >= 60, "S": round(S, 1)})
            c["in_spot"] = all(v for kk, v in c["spot"].items() if kk != "S") and slack <= H21_SPOT_S
        x["H21_cost"] = c
        d["held_reading"] = x


def numbers_plays(M, plays):
    """The H6 cut and H34 on every numbers play of the team up (not after a wipe): a list, each with the play's id, team and first second (a play's
    id ends in its place, which moves when a play comes or goes later: match on team and second). The records come from `tested.add`."""
    import energy
    m = M.m
    I = getattr(M, "_decision_inputs", None) or {}
    recs = {r["id"]: r for r in (I.get("recs") or [])}
    E = m.energy()
    out = []
    for p in plays:
        if p["play"] != "numbers" or p.get("numbers_side") != "up" or p.get("side") == "after a wipe": continue
        tm, t0 = p["tm"], p["t0"]
        y = {"play_id": p["id"], "tm": tm, "t0": t0, "team": p["team"], "numbers": p.get("numbers"), "source": p.get("source")}
        # H6 cut
        if not E.ok: y["H6_cut"] = {"not_read": "gvg.report has no energy for this match (R-672)"}
        else:
            ps = energy.pool_side(M, 3 - tm, t0)
            infight = {z["who"] for z in ((p.get("tested_call") or {}).get("monks") or [])}
            mon = [{"who": z["who"], "pool": z["pool"], "band": z["band"], "in_fight": z["who"] in infight, "not_read": z["not_read"]} for z in ps["monks"]]
            read = [z for z in mon if z["pool"] is not None]
            cut = {"monks": mon, "lower_band": ps["low"], "alive": ps["alive"]}
            if not mon: cut["not_read"] = "none of their backline monks is alive"
            elif len(read) < len(mon): cut["not_read"] = "a living backline monk of theirs has no reading"
            else:
                cut["one_at_28_or_under"] = any(int(round(z["pool"])) <= LOW_POOL for z in read)
                cut["all_at_28_or_under"] = all(int(round(z["pool"])) <= LOW_POOL for z in read)
            y["H6_cut"] = cut
        # H34
        rec = recs.get(p.get("moment"))
        tc = (rec or {}).get("tested_call") or {}
        if p.get("source") != "kills": y["H34"] = {"spot": False, "why": f"up from {p.get('source')}, not from kills"}
        elif rec is None: y["H34"] = {"spot": False, "why": "the play's moment is not among the records"}
        elif tc.get("reading") != "up from kills at the stand":
            y["H34"] = {"spot": False, "why": "the moment is not up from kills at the flag stand or the greater stand area"}
        else:
            y["H34"] = {"spot": True, **{k: tc.get(k) for k in ("place", "numbers", "call", "res_in", "band", "res_after_end", "before_res")}, "record_t": rec["t"]}
        out.append(y)
    return out
