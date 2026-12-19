"""The third engine round's facts (Fable Analysis 20's specification with Fable Analysis 22's amendments, R-1056; ENGINE_NOTES 48): facts only.

Each fact stands on a record the engine already tells (the flag run, the held stretch of `jobs.pinned`, the fall to four or fewer alive, the split
record of `Moments.attempts`, the death, the kill attempt), with every direct result where it is a spot (`tested.results`, R-1045) and the tested
size beside it (`hyp`). No new kind of play, no play moves, no card, no wording, no better call named; nothing reads these facts until he says so
(R-496), and nothing here is an input of the win model: the price does not move (R-1055). The definitions are the hypotheses kit's own scripts, so
that the engine gives back each builder's pool; a builder's cut is stored as a flag beside the fact (`pool` names each condition, `in_pool` is all of
them met), never as a cut. A fact that cannot be read is stored as not read with its reason, never as nought or blank (R-460).

  head 1  held_runs(M)        H57 (kit c29_ex.py, c29.py h57): every held stretch (`jobs.pinned`, R-434) on the match's record, with the base res,
                              their leaving and the next run; every flag run (`tested.flag_runs`) with held at the leave
  head 2  four_or_fewer(M)    H58 (c29_ex.py, c29.py h58): every second a team falls to four or fewer alive from five or more
  head 3  split_answer(M)     H56 (c29_ex.py, c29.py h56): every split record that reaches the other team's base or pit, from the defending side
  head 4  monk_move(M, ...)   H53, H61 (c28_ex.py, c28.py timing, c31_stay.py): every backline monk's death, the group that was with him and its
                              move home (`home_move`, one function of a group and a second)
  head 5  standing(...), second_and_monks(...)   H40 with pressure (c32_ex.py, c32_h40.py): on every spike, burst and pressure record, a second
                              attempt of any kind and a monk under his own kill attempt; each pressure record's standing

Where it is kept: the match's record `facts3` (held, four_or_fewer, split_answer); `facts3` on each kill attempt, pressure record, backline monk's
death (monk_move) and numbers play covering a fall to four. In code: add(M, EX, attempts, deaths, plays, pressure) runs every head in place and
returns what goes on the match's record (moments.match_records)."""
import collections
from common import monk_kind


def _by_main_team():
    """`facts._by_main_team`: the main team of R-335 is read in place of the largest group only with the fights switch."""
    import facts
    return facts._by_main_team()

BASEK = ("pit", "base", "front door", "back door")     # "in our base or pit": the doors count as base (C29's choice 1, as jobs.pinned reads it)
SIDEK = BASEK + ("front footies", "back footies")       # "their side" for a follow: doors, footmen, base or pit (c29.py)


def _ctx(M):
    """What the three C29 heads read, once a match (c29_ex.py's per-match tables): alive and placed by the second, backline monks by bar (R-698),
    every death with whether it was at the main fight (1, 3 or 5 s before, c28's rule) and where, every NPC death with footmen, the caps."""
    if getattr(M, "_r3_ctx", None) is not None: return M._r3_ctx
    from state import d
    st, m, T, AL, P = M.st, M.m, M.T, M.AL, M.P
    side = dict(st.side)
    bm = {a: monk_kind(m, a) == "backline" for a in m.PL}
    ok = lambda t: 0 <= t <= T
    al = lambda a, t: ok(t) and t < len(AL[a]) and bool(AL[a][t])

    def pl(a, t):
        if not al(a, t) or not P[a][t]: return None
        return M.place_at(a, t)

    def ground(a, t, tm, kinds=BASEK):
        p = pl(a, t)
        return p is not None and p[1] == side.get(tm) and p[0] in kinds

    def main_fight(t):
        t = int(t) - int(t) % 2
        if t < 0 or t > T: return None
        mains = {tm: {a for a in M.main_team(tm, t) if AL[a][t]} for tm in st.teams}
        if not all(mains.values()): return None
        fs = [g for g in M.fights(t) if g["n"][1] and g["n"][2] and all(len(g["ids"][tm] & mains[tm]) * 2 >= len(mains[tm]) for tm in st.teams)]
        return max(fs, key=lambda g: g["n"][1] + g["n"][2]) if fs else None

    deaths = []
    for tm in st.teams:
        for a in st.players[tm]:
            for td in st.death_times.get(a, ()):
                inmf = False
                for back in (0, 2, 4):
                    g = main_fight(td - 1 - back)
                    if g is not None and a in g["ids"][tm]: inmf = True; break
                u = int(td) - 1
                deaths.append({"t": round(td, 1), "tm": tm, "a": a, "inmf": inmf, "where": M.place_at(a, u) if u >= 0 and ok(u) and P[a][u] else None})
    npcd = []
    for x, td in st.npc_dead.items():
        v = st.geo.npcs.get(x)
        if not v: continue
        npcd.append({"t": round(td, 1), "tm": v["team"], "kind": v["kind"], "pit": bool(v.get("pit"))})
    for tm, L in M.foot_dead.items():
        for td in L: npcd.append({"t": round(td, 1), "tm": tm, "kind": "footman", "pit": False})
    caps = [(round(float(ct), 1), int(w)) for ct, w in st.caps]
    C = {"side": side, "bm": bm, "ok": ok, "al": al, "pl": pl, "ground": ground, "deaths": deaths, "npcd": npcd, "caps": caps, "d": d,
         "mstep": lambda tm, t: M._main_step(tm, t)[0] if ok(t) else None}
    M._r3_ctx = C
    return C


def _ends(M):
    """How the match ended for the H58 results (c29.py's ENDS, from c15's rows): (the team whose Lord died, the second, resigned or not), or None for
    a 28:00 end or no Lord death. A resign is the engine's mark B (`facts.resign_mark`, round 2's head 9a), never a loss by play (his word)."""
    import facts
    st = M.st
    rz = facts.resign_mark(M)
    if rz["end_28"]: return None
    L = [(v["died"], int(tm)) for tm, v in rz["lords"].items()]
    if not L: return None
    td, tm = min(L)
    return (tm, td, rz["resigned"] == tm)


def _won(M):
    """{team: won} from the replay's own result (casting.py's reading; c29.py read data/matches), or {} where it does not say."""
    win = (M.m.o["meta"].get("result") or {}).get("winning_team_id")
    return {tm: tm == win for tm in M.st.teams} if win in (1, 2) else {}


# ---- head 1: a held team's run (H57; c29_ex.py's pins, c29.py h57)
HELD_AFTER_S = 4               # a run counts as begun while held up to 4 s after the stretch's end (c29.py, as jobs.pinned reads every 4 s)
LEFT_STEPS = 3                 # their leaving: three 2-s readings in a row (6 s) with their main team above our doors on the ladder (c29.py)
LEFT_WINDOW_S = 180            # read up to 180 s past the res (or the stretch's end, whichever is later; c29_ex.py's steps)
RUN_LAST_S = 60                # C29 read runs with 60 s or more of the match left (c29.py: the 158 runs of 10,307 that leave later are flagged)
H57 = {"id": "H57", "verdict": "holds, both parts", "words": "a team held in its base mostly waits for the other team to leave before it runs a flag, "
       "and a runner sent through the team holding it in is likely to die",
       "size": {"runner dead": "12% against 5% (+5.1 points with numbers and the minute held)", "flag in": "70% against 84% (-9.4 points)"},
       "unit": "a run begun while held against every other run", "source": "c29-h56-h58.md H57 (kit c29.py h57)"}


def held_runs(M, C=None):
    """Head 1. {stretches: [...], runs: [...]}: every held stretch of `jobs.pinned` (R-434) with its base res, their leaving (the first 2-s reading
    from the res from which the other team's main team stands above the held team's doors, step -2, for three readings running), the held team's
    next run after the res and the seconds from their leaving to it, and the runs begun inside it; and every flag run of `tested.flag_runs` with
    held at the leave (inside a stretch of its team or up to 4 s after its end), the seconds into the stretch and whether they had left by then."""
    import jobs, tested
    st, m, T, over = M.st, M.m, M.T, M.over
    X = _ctx(M); al, mstep = X["al"], X["mstep"]
    C = C or tested._Ctx(M)
    runs = C.runs
    pins = []
    for tm, a0, b0 in jobs.pinned(M):
        res = st.next_res(a0)
        steps = {}
        for t in range(a0, min(int(max(res, b0)) + LEFT_WINDOW_S + 2, T + 1), 2):
            steps[t] = (mstep(3 - tm, t), sum(al(b, t) for b in st.players[tm]))
        lv, ts = None, sorted(t for t in steps if t >= res)
        for i, t in enumerate(ts):
            w = [steps[u] for u in ts[i:i + LEFT_STEPS]]
            if len(w) == LEFT_STEPS and all(s[0] is None or s[0] > -2 for s in w): lv = t; break
        res_in = a0 <= res <= b0 + HELD_AFTER_S
        x = {"tm": tm, "team": m.tag[tm], "foe": m.tag[3 - tm], "start": a0, "end": b0, "base_res": res, "res_inside": res_in,
             "alive_before_res": steps[max((u for u in steps if u < res), default=min(steps))][1] if steps else None}
        if lv is not None: x["they_left"] = lv; x["they_left_after_res_s"] = lv - res
        else:
            x["they_left"] = None
            x["they_left_not_read"] = ("the match ended first" if not ts or ts[-1] + 2 * LEFT_STEPS > min(T, over) else
                                       f"not within {LEFT_WINDOW_S} s of the res") if res < over else "the base res falls after the match's end"
        nxt = min((r["leave"] for r in runs if r["tm"] == tm and r["leave"] >= res), default=None)
        x["next_run"] = nxt
        x["next_run_after_they_left_s"] = None if (lv is None or nxt is None) else nxt - lv
        x["runs_inside"] = [{"leave": r["leave"], "runner": m.roles[r["runner"]], "end": r["end"],
                             "how": r["how"] if r["how"] in ("captured", "returned") else "still out at the end",
                             "runner_died": any(r["leave"] <= u <= (r["end"] if r["end"] is not None else over) + 1 for u in r["runner_deaths"])}
                            for r in runs if r["tm"] == tm and a0 <= r["leave"] <= b0 + HELD_AFTER_S]
        x["pool"] = {"base res inside the stretch": res_in, "120 s or more left after the res": res + 120 <= over}
        x["in_pool"] = all(x["pool"].values())
        x["results_from_res_120s"] = tested.results(C, tm, res, (60, 120)) if res < over else None
        x["hyp"] = [dict(H57, case="the wait after the base res")]
        pins.append(x)
    out = []
    for r in runs:
        tm, t = r["tm"], r["leave"]
        P = [p for p in pins if p["tm"] == tm and p["start"] <= t <= p["end"] + HELD_AFTER_S]
        end = r["end"] if r["end"] is not None else over
        x = {"tm": tm, "team": m.tag[tm], "leave": t, "runner": m.roles[r["runner"]], "how": r["how"], "held_at_leave": bool(P),
             "runner_died": any(t <= u <= end + 1 for u in r["runner_deaths"]), "captured": r["how"] == "captured",
             "pool": {"60 s or more of the match left": t < over - RUN_LAST_S}}
        x["in_pool"] = all(x["pool"].values())
        if P:
            p = P[0]
            x["stretch"] = [p["start"], p["end"]]; x["seconds_into_stretch"] = t - p["start"]
            x["they_had_left"] = p["they_left"] is not None and p["they_left"] <= t
            x["hyp"] = [dict(H57, case="a run through them")]
        else: x["hyp"] = []
        out.append(x)
    return {"stretches": pins, "runs": out}


# ---- head 2: four or fewer alive (H58; c29_ex.py's low, c29.py h58)
LOW_N = 4                      # four or fewer alive, from five or more the second before
LOW_SERIES_S = 150             # survivors' places read every second to the base res, at most 150 s (c29_ex.py)
STAND_S = 15                   # where they stand: the next 15 s (c29.py)
RES_NEAR_S = 20                # flag: the base res under 20 s off
END_NEAR_S = 15                # flag: under 15 s to the end
BACK_N = 7                     # a come back: seven or more alive again ...
BACK_AFTER_RES_S = 120         # ... inside 120 s of the res, with no own death from the fall until then; the stricter one also none in the 60 s after the res
RESULTS_S = 180                # the direct results over three minutes
H58 = {"id": "H58", "verdict": "his two conditions hold; the choice is not made (6 of 671), closed as not testable",
       "words": "with four or fewer alive it depends on the pit NPCs left and on where the other team is; with the other team already in the pit the "
       "match is nearly lost wherever the survivors stand",
       "size": {"the other team in our pit": "lost in three minutes 80 to 88%", "four or more pit NPCs": "12 to 23% come back",
                "none or one pit NPC": "0 to 6% come back"}, "unit": "falls with the base res 20 s or more off", "source": "c29-h56-h58.md H58 (kit c29.py h58)"}
STANDS = ("among own pit NPCs", "in own base, not the pit", "outside")


def _stand(series):
    tot = sum(a + b + e for _, a, b, e in series) or 1
    pit = sum(a for _, a, _, _ in series) / tot; base = sum(b for _, _, b, _ in series) / tot
    return STANDS[0] if pit > 0.5 else STANDS[1] if pit + base > 0.5 else STANDS[2]


def four_or_fewer(M, plays=None, C=None):
    """Head 2. Every second a team falls to four or fewer alive from five or more (before the match is over): the survivors, where the team stood as
    it fell, where the survivors stand over the next 15 s and until the base res, own pit NPCs alive, the other team in our pit and base, the base
    res, alive just before it (3 s before: the stored clock can land a second early, R-907), the come back and the stricter one, and the direct
    results over three minutes (c29.py's own, and tested.results). The builder's three cuts are flags. No call (H58's choice is not made). Set also
    on the numbers play of that team covering the second, if one does (`facts3["four_or_fewer"]`)."""
    import tested
    st, m, T, over = M.st, M.m, M.T, M.over
    X = _ctx(M); al, pl, side, bm = X["al"], X["pl"], X["side"], X["bm"]
    C = C or tested._Ctx(M)
    end, won = _ends(M), _won(M)
    out = []

    def where(b, u, tm):
        p = pl(b, u)
        if p is None: return None
        return "pit" if (p[1] == side.get(tm) and p[0] == "pit") else "base" if (p[1] == side.get(tm) and p[0] in BASEK) else "out"

    for tm in st.teams:
        n = [sum(al(b, t) for b in st.players[tm]) for t in range(T + 1)]
        od = sorted(y["t"] for y in X["deaths"] if y["tm"] == tm and y["t"] < over)
        for t in range(1, T + 1):
            if not (n[t] <= LOW_N and n[t - 1] > LOW_N) or t >= over: continue
            res = st.next_res(t)
            surv = [b for b in st.players[tm] if al(b, t)]
            series = []
            for u in range(t, min(int(res), t + LOW_SERIES_S, T) + 1):
                c = collections.Counter(where(b, u, tm) for b in st.players[tm])
                series.append((u, c["pit"], c["base"], c["out"]))
            foe = collections.Counter(where(b, t, tm) for b in st.players[3 - tm])
            npc = sum(1 for x, v in st.geo.npcs.items() if v["team"] == tm and v.get("pit") and v["kind"] != "guild_lord" and st.npc_dead.get(x, 1e9) > t)
            after = n[t: min(int(res) + 121, T) + 1]
            _, a0, b0, e0 = series[0]
            x = {"tm": tm, "team": m.tag[tm], "t": t, "alive": n[t], "alive_before": n[t - 1], "survivors": [m.roles[b] for b in surv],
                 "survivor_backline_monks": sum(bm[b] for b in surv),
                 "fell": "at home (own pit or base)" if a0 + b0 > e0 else "outside",
                 "stand_15s": _stand(series[:STAND_S + 1]), "stand_to_res": _stand(series),
                 "own_pit_npcs": npc, "own_pit_npcs_band": "none or one" if npc <= 1 else "two or three" if npc <= 3 else "four or more",
                 "foe_in_our_pit": foe["pit"], "foe_in_our_base": foe["base"], "foe_already_in_our_pit": foe["pit"] > 0,
                 "foe": "in our pit" if foe["pit"] else "in our base" if foe["base"] else "not yet there",
                 "base_res": res, "res_in_s": round(res - t)}
            ir = int(res - t)
            lim = min(ir - 2, int(over - t))
            wipe = any(v == 0 for v in after[1:lim])
            lost_pre = end is not None and end[0] == tm and end[1] < res
            x["wiped_before_res"] = wipe
            x["match_lost_before_res"] = lost_pre
            if lost_pre: x["alive_3s_before_res"] = 0
            elif ir - 3 < len(after) and t + ir - 3 < over: x["alive_3s_before_res"] = after[ir - 3]
            elif wipe: x["alive_3s_before_res"] = 0
            else: x["alive_3s_before_res"] = None; x["alive_3s_before_res_not_read"] = "the match ends before the res"
            lost_end = end is not None and end[0] == tm and end[1] <= res + BACK_AFTER_RES_S
            if res + BACK_AFTER_RES_S <= over or lost_end:
                back = False
                for k in range(1, min(ir + BACK_AFTER_RES_S + 1, len(after))):
                    u = t + k
                    if u >= over: break
                    if any(t < y <= u for y in od): break
                    if after[k] >= BACK_N: back = True; break
                x["come_back"] = back
                x["come_back_none_dead_60s_after_res"] = bool(back and not any(res - 2 <= y <= res + 60 for y in od))
            else: x["come_back"] = x["come_back_none_dead_60s_after_res"] = None; x["come_back_not_read"] = "fewer than 120 s left after the res"
            if t + RESULTS_S <= over or (end and end[1] <= t + RESULTS_S):
                x["pit_npcs_lost_180s"] = sum(1 for y in X["npcd"] if y["tm"] == tm and y["pit"] and y["kind"] != "guild_lord" and t <= y["t"] < t + RESULTS_S)
                x["lord_lost_180s"] = any(y["tm"] == tm and y["kind"] == "guild_lord" and t <= y["t"] < t + RESULTS_S for y in X["npcd"])
            else: x["results_180s_not_read"] = "fewer than 180 s left"
            if end:
                lost = end[0] == tm and t <= end[1] <= t + RESULTS_S
                x["resigned_180s"] = bool(lost and end[2]); x["lost_by_play_180s"] = bool(lost and not end[2])
            else: x["resigned_180s"] = x["lost_by_play_180s"] = False
            x["match_won"] = won.get(tm)
            if x["match_won"] is None: x["match_won_not_read"] = "the replay names no winner"
            x["results"] = tested.results(C, tm, t, (60, 90, RESULTS_S))
            x["pool"] = {"not a wipe at that second": n[t] > 0, "base res 20 s or more off": res - t >= RES_NEAR_S, "15 s or more to the end": t + END_NEAR_S <= over}
            x["in_pool"] = all(x["pool"].values())
            x["hyp"] = [dict(H58, case=f"other team {x['foe']}; own pit NPCs {x['own_pit_npcs_band']}")]
            out.append(x)
            if plays is not None:
                p = next((p for p in plays if p["play"] == "numbers" and p["tm"] == tm and p["t0"] <= t <= (p.get("t1") if p.get("t1") is not None else over)), None)
                x["on_numbers_play"] = p is not None
                if p is not None: p.setdefault("facts3", {}).setdefault("four_or_fewer", []).append({k: v for k, v in x.items() if k != "on_numbers_play"})
    return sorted(out, key=lambda x: (x["t"], x["tm"]))


# ---- head 3: the answer to their split with no backline monk (H56; c29_ex.py's splits, c29.py h56)
REACH = 1250                   # an answerer: one of ours within 1,250 of a split player standing on our ground ...
ANSWER_S = (3, 30)             # ... for 3 s or more of the 30 s from the split's arrival (players already at home count)
SIZE_S = 20                    # the split's size on our ground: its members standing there within 20 s of the first second two of them do
QUIET_S = 10                   # the split left: none of it on our ground for 10 s in a row
FOLLOW = (3, 60)               # followed: an answerer on their side (doors, footmen, base or pit) for 3 s within 60 s of the split leaving
FOLLOW_READ_S = 90             # a follow is read only with 90 s left after the split leaves (c29.py)
H56 = {"id": "H56", "verdict": "the NPCs part holds; no more of the split killed; the monk's own part too few (17)",
       "words": "a split of theirs with no monk is met by as many or more of ours with a monk, who then follow it out",
       "size": {"pit NPCs lost in three minutes": "0.45 fewer (footmen counted)", "followed": "42% against 26 to 31%"},
       "unit": "as many or more with a monk against the other answers, held alike", "source": "c29-h56-h58.md H56 (kit c29.py h56)"}
CLASSES = ("as many or more, with a monk", "as many or more, no monk", "fewer, with a monk", "fewer, no monk", "nobody", "our main team at home")


def split_answer(M, C=None):
    """Head 3. Every split record of `Moments.attempts` (not a lone "other", not left behind) that reaches the other team's base or pit (two of it on
    that ground at once, from 10 s before its start to 10 s after its end), from the defending team's side: its size on our ground and a backline
    monk on it (R-698), the answerers, our main team at home (step 2 or deeper), the answer's class, the split leaving, the follow, and the direct
    results C29 read. The builder's cuts are flags."""
    import tested
    st, m, T, over = M.st, M.m, M.T, M.over
    X = _ctx(M); al, ground, bm, mstep, d = X["al"], X["ground"], X["bm"], X["mstep"], X["d"]
    P, side = M.P, X["side"]
    C = C or tested._Ctx(M)
    out = []
    for x in M.attempts():
        if x["kind"] != "split" or x.get("solo") == "other" or x.get("left_behind"): continue
        ts, our = x["tm"], 3 - x["tm"]
        mem = list(x["ids"])
        _zs = {a: q.get("spans") for a, q in zip(x["ids"], x["members"])}      # his own spells where the record keeps them (step 6a): a member counts inside one, with the 10 s either side the record's window has
        _g0 = X["ground"]
        ground = lambda a, t, tm_, *r_: _g0(a, t, tm_, *r_) and (tm_ != our or a not in _zs or not _zs[a] or any(s_ - 10 <= t <= e_ + 10 for s_, e_ in _zs[a]))
        t_arr = None
        for t in range(max(int(x["t_in"]) - 10, 0), min(int(x["t1"]) + 10, T) + 1):
            if sum(1 for a in mem if ground(a, t, our)) >= 2: t_arr = t; break
        if t_arr is None: continue
        inside = sorted({a for a in mem for t in range(t_arr, min(t_arr + SIZE_S, T) + 1) if ground(a, t, our)})
        near = collections.defaultdict(list)
        for t in range(t_arr, min(t_arr + ANSWER_S[1], T) + 1):
            sp = [a for a in mem if ground(a, t, our)]
            for b in st.players[our]:
                if not al(b, t) or not P[b][t]: continue
                if any(P[a][t] and d(P[a][t], P[b][t]) < REACH for a in sp): near[b].append(t)
        leave, quiet = None, 0
        for t in range(t_arr, min(T, t_arr + 600) + 1):
            if any(ground(a, t, our) for a in mem): quiet = 0
            else:
                quiet += 1
                if quiet >= QUIET_S: leave = t - QUIET_S + 1; break
        size, t0 = len(inside), t_arr
        ans = sorted(b for b, v in near.items() if len(v) >= ANSWER_S[0])
        n, mk = len(ans), any(bm[b] for b in ans)
        step = mstep(our, t0)
        home = step is not None and step >= 2
        cls = (CLASSES[5] if home else CLASSES[0] if n >= size and mk else CLASSES[1] if n >= size else CLASSES[2] if mk else CLASSES[3] if n else CLASSES[4])
        r = {"tm": our, "team": m.tag[our], "split_team": m.tag[ts], "split": {"t_in": x["t_in"], "t_end": x["t1"], "members": [m.roles[a] for a in mem]},
             "arrived": t0, "size_on_our_ground": size, "on_our_ground": [m.roles[a] for a in inside],
             "backline_monk_on_split": any(bm[a] for a in mem), "answerers": [m.roles[b] for b in ans], "answerers_n": n, "monk_among_answerers": mk,
             "our_main_step": step, "our_main_team_at_home": home, "answer": cls, "split_left": leave,
             "alive": {"ours": sum(al(b, t0) for b in st.players[our]), "theirs": sum(al(b, t0) for b in st.players[ts])}}
        mset, D, NP = set(mem), X["deaths"], X["npcd"]
        for W in (90, 180):
            if t0 + W > over: r[f"results_{W}s_not_read"] = f"fewer than {W} s left"; continue
            dd = [y for y in D if t0 <= y["t"] < t0 + W and y["t"] < over]
            r[f"split_dead_{W}s"] = sum(1 for y in dd if y["a"] in mset)
            r[f"ours_dead_on_our_ground_{W}s"] = sum(1 for y in dd if y["tm"] == our and y["where"] and y["where"][1] == side[our] and y["where"][0] in SIDEK)
            r[f"our_pit_npcs_lost_{W}s"] = sum(1 for y in NP if y["tm"] == our and y["pit"] and y["kind"] != "guild_lord" and t0 <= y["t"] < t0 + W)
            r[f"our_npcs_lost_with_footmen_{W}s"] = sum(1 for y in NP if y["tm"] == our and y["kind"] != "guild_lord" and t0 <= y["t"] < t0 + W)
            r[f"main_fight_ours_dead_{W}s"] = sum(1 for y in dd if y["tm"] == our and y["inmf"])
            r[f"main_fight_theirs_dead_{W}s"] = sum(1 for y in dd if y["tm"] == ts and y["inmf"])
            r[f"caps_ours_{W}s"] = sum(1 for c, w in X["caps"] if w == our and t0 <= c < t0 + W)
            r[f"caps_theirs_{W}s"] = sum(1 for c, w in X["caps"] if w == ts and t0 <= c < t0 + W)
        if leave is not None and leave + FOLLOW_READ_S <= over and n:
            fol = []
            for b in ans:
                k = sum(1 for t in range(leave, min(leave + FOLLOW[1], T) + 1) if ground(b, t, ts, SIDEK))
                if k >= FOLLOW[0]: fol.append(b)
            r["followed"] = bool(fol); r["followers"] = [m.roles[b] for b in fol]
            r["after_follow_their_npcs_90s"] = sum(1 for y in NP if y["tm"] == ts and y["kind"] != "guild_lord" and leave <= y["t"] < leave + FOLLOW_READ_S)
            r["after_follow_followers_dead_90s"] = sum(1 for y in D if y["a"] in set(fol) and leave <= y["t"] < leave + FOLLOW_READ_S and y["t"] < over)
        else:
            r["followed"] = None
            r["followed_not_read"] = ("nobody answered" if not n else "the split did not leave our ground" if leave is None else f"fewer than {FOLLOW_READ_S} s left after it left")
        r["results"] = tested.results(C, our, t0, (90, 180))
        r["pool"] = {"no backline monk on the split": not r["backline_monk_on_split"], "two to four on our ground": 2 <= size <= 4, "90 s or more left": t0 + 90 <= over}
        r["in_pool"] = all(r["pool"].values())
        r["hyp"] = [dict(H56, case=cls)]
        out.append(r)
    return out


# ---- head 4: the move home after a backline monk dies away from home (H53, H61; c28_ex.py, c28.py timing; C31's stay table, c31_stay.py)
HOME_HOLD_S = 3                # moving home: the group in its footmen, own base or own pit for 3 s running ...
HOME_WITHIN_S = 60             # ... from a second within 60 s of the death
HOME_PLACES = {"own pit": "base", "own base": "base", "footmen": "footmen"}     # Moments.where's places, and where the group arrived
MOVE_BANDS = ((10, "inside 10 s"), (20, "10 to 20 s"), (40, "20 to 40 s"), (60, "40 to 60 s"))
SKILL_RES_S = 15               # flag: not up again by a res skill inside 15 s (c28.py's pool)
BACK_FAST = (60, 20)           # "monk back fast": up by a res skill inside 60 s, or the base res inside 20 s (Fable Analysis 22, amendment 1; C31)
FOE_AT = (15, 30)              # the other team's main group's place at +15 s and +30 s (c31_stay.py)
ON_OUR_SIDE = ("push side", "enemy half", "enemy base", "enemy pit")            # their place, read from their side: on our side of the stand
IN_OUR_BASE = ("enemy base", "enemy pit")
GROUP_PLACES = {"own pit": "own pit or base", "own base": "own pit or base", "footmen": "own footmen", "backside": "own backside or half",
                "own half": "own backside or half", "stand": "the stand", "push side": "their side", "enemy half": "their side", "enemy base": "their side",
                "enemy pit": "their side", "spread": "spread apart", "nobody": "nobody"}
H61 = {"id": "H61", "verdict": "first half holds; H53 as worded not supported; the teams that stayed were held under the same push and had the monk back "
       "sooner (30 stays, counts); the choice closed as too few",
       "words": "a team that falls back after a backline monk dies away from home takes deaths quickly",
       "size": {"own deaths in the first minute": "+0.64 (+0.90 on this pool)"}, "unit": "moved home inside 60 s against not", "note": "who could stay not yet counted; no call",
       "source": "c28-h53-h55.md (kit c28.py timing); c31-h60b-h61b.md job 2 (c31_stay.py)"}


def home_move(M, g0, tm, t0, td, hold=HOME_HOLD_S, lim=HOME_WITHIN_S):
    """The move home of a group (c28.py's home_move, one function of a group and a second so a later round can put it on every move home): the
    players `g0`, each second only those of it alive and not dead since `td`; the first second in (t0, t0 + lim] from which they stand in their
    footmen, own base or own pit (Moments.where) for `hold` seconds running. (where: "footmen", "base", "group dead first" or "not inside 60 s"
    or None where the match ends first; seconds from t0)."""
    st, T = M.st, M.T

    def place(u):
        if u > T: return None
        g = [b for b in g0 if M.AL[b][u] and not any(td < x <= u for x in st.death_times.get(b, ()))]
        return M.where(g, u, tm) if g else "nobody"
    for v in range(int(t0) + 1, int(t0) + lim + 1):
        p = place(v)
        if p is None: return None, None
        if p == "nobody": return "group dead first", None
        if p in HOME_PLACES and all(place(v + k) in HOME_PLACES for k in range(hold)): return HOME_PLACES[p], v - t0
    return "not inside 60 s", None


def _move_band(s): return next((b for lim, b in MOVE_BANDS if s < lim), MOVE_BANDS[-1][1])     # a move at exactly 60 s from a death on a whole second is the last band (c28.py tband)


def monk_move(M, deaths=None, C=None):
    """Head 4. Every death of a backline monk (R-698) before the match's end: the group that was with him (the main team of R-335 a second before, less him,
    each second only those of it alive and not dead since), where it stood a second before, the move home (`home_move`) with where it arrived and
    the band, own deaths between his death and the move, the base res clock at the death, a ready res within 1,250 of the body (in reach, out of
    reach, none), up again inside 60 s and how, the other team's main group at +15 and +30 s, "monk back fast", and the direct results C28 read at
    60, 90 and 180 s (and tested.results). C28's pool conditions are flags. No call is stored; nothing says staying is better. Set also on the
    death's record (`facts3["monk_move"]`) where `deaths` is given."""
    import features, tested
    from common import CAST_R
    st, m, T, over = M.st, M.m, M.T, M.over
    X = _ctx(M); bm, AL = X["bm"], M.AL
    C = C or tested._Ctx(M)
    D = X["deaths"]
    corr = [(y["t"], y["tm"], tested._up(st, y["a"], y["t"], over)) for y in D if y["t"] < over]
    alive_c = lambda tm, t: 8 - sum(1 for u, k, up in corr if k == tm and u <= t and (up is None or up > t))
    casts = tested._res_casts(M)
    foot = features.footmen(m)
    npc = {tm: sorted(t for a, v in st.geo.npcs.items() if v["team"] == tm and v.get("pit") and v["kind"] != "guild_lord" for t in [st.npc_dead.get(a)] if t is not None) for tm in st.teams}
    footd = {tm: sorted(t for _, t in foot.get(tm, []) if t is not None) for tm in st.teams}
    caps = [(float(ct), int(w)) for ct, w in st.caps]
    own_d = {tm: sorted(y["t"] for y in D if y["tm"] == tm and y["t"] < over) for tm in st.teams}
    cnt = lambda ts, a, b: sum(1 for t in ts if a < t <= b)
    mor = lambda tm, t: round(sum(st.morale(a, min(t, over)) for a in st.players[tm]), 1)

    def main_place(tm, u):
        if u < 0 or u > T: return None
        g = list(M.main_alive(tm, u)) if _by_main_team() else [a for a in M.MAIN[tm][u] if AL[a][u]]      # the main team of R-335, its living players (item 14c), with the fights switch; else the largest group
        return M.where(g, u, tm)

    def kit_results(tm, t0):
        out, foe = {}, 3 - tm
        for W in (60, 90, 180):
            a, b = t0, min(t0 + W, over)
            own_caps = [c for c in caps if a < c[0] <= b and c[1] == tm]
            owner = lambda t: next((w for ct, w in reversed(caps) if ct < t), None)
            out[f"{W} s"] = {"own_deaths": cnt(own_d[tm], a, b), "kills": cnt(own_d[foe], a, b), "our_flag_in": bool(own_caps),
                             "their_flag_in": any(a < c[0] <= b and c[1] == foe for c in caps), "their_boost_stopped": any(owner(c[0]) == foe for c in own_caps),
                             "their_flag_stopped": any(r["tm"] == foe and r["how"] == "returned" and r["end"] is not None and a < r["end"] <= b for r in C.runs),
                             "their_npcs": cnt(npc[foe], a, b) + cnt(footd[foe], a, b), "our_npcs_lost": cnt(npc[tm], a, b) + cnt(footd[tm], a, b),
                             "own_morale_moved": round(mor(tm, int(t0) + W) - mor(tm, int(t0)), 1), "their_morale_moved": round(mor(foe, int(t0) + W) - mor(foe, int(t0)), 1),
                             "window_cut_at_the_end": t0 + W > over}
        return out

    out = []
    for y in D:
        a, td, tm = y["a"], y["t"], y["tm"]
        if not bm[a] or td >= over: continue
        ti = int(td)
        res_at = float(st.next_res(td))
        up = tested._up(st, a, td, over)
        body = M.P[a][min(ti, T)] if ti <= T else None
        ready = []
        for b in st.players[tm]:
            if b == a or not st.alive(b, td) or not features._res_ready(M.sb, b, td): continue
            pb = M.P[b][min(ti, T)]
            ready.append({"role": m.roles[b], "dist": None if (pb is None or body is None) else round(X["d"](pb, body))})
        if _by_main_team(): g0 = [b for b in (M.main_alive(tm, ti - 1) if 0 < ti <= T + 1 else ()) if b != a]      # the main team of R-335 a second before, living (item 14c)
        else: g0 = [b for b in (M.MAIN[tm][ti - 1] if 0 < ti <= T + 1 else ()) if b != a and AL[b][max(ti - 1, 0)]]      # the largest group, as before the fights switch
        p0 = M.where(g0, ti - 1, tm) if g0 and ti - 1 <= T else "nobody"
        own_o = sum(1 for b in st.players[tm] if b != a and st.alive(b, td))
        foe_m = [b for b in st.players[3 - tm] if bm[b]]
        foe_ma = sum(1 for b in foe_m if st.alive(b, td))
        to, s = home_move(M, g0, tm, td, td)
        cs = [c for c in casts if c[2] == a and td < c[0] < res_at + 1 and m.team(c[1]) == tm]
        skill = up is not None and up <= td + 60 and up < res_at - 1
        x = {"tm": tm, "team": m.tag[tm], "t": round(td, 1), "monk": m.roles[a], "at_main_fight": y["inmf"],
             "group": [m.roles[b] for b in g0], "group_place": p0, "group_place_kind": GROUP_PLACES.get(p0, p0),
             "move_home": to, "move_home_s": None if s is None else round(s, 1)}
        if td + HOME_WITHIN_S >= over: x["move_band"] = None; x["move_band_not_read"] = "fewer than 60 s left"
        elif to is None: x["move_band"] = None; x["move_band_not_read"] = "the match ends first"
        else: x["move_band"] = to if s is None else _move_band(s)
        if s is not None: x["own_deaths_before_move"] = sum(1 for u in own_d[tm] if td < u <= td + s)      # up to the move's second with it (C28's before-move table)
        x["own_deaths_first_60s"] = sum(1 for u in own_d[tm] if td < u <= td + 60)
        x["base_res_in_s"] = round(res_at - td, 1)
        x["base_res_band"] = "20 s or under" if res_at - td <= 20 else "21 to 60" if res_at - td <= 60 else "over 60"
        x["ready_res"] = ("in reach" if any(q["dist"] is not None and q["dist"] <= CAST_R for q in ready) else "out of reach" if ready else "none")
        x["ready_res_holders"] = ready
        x["up"] = up
        x["up_inside_60s"] = None if up is None or up > td + 60 else ("a res skill" if up < res_at - 1 else "the base res")
        x["res_casts_on_him"] = [{"t": c[0], "by": m.roles[c[1]], "finished": c[4]} for c in cs]
        x["monk_back_fast"] = bool(skill or res_at - td <= BACK_FAST[1])
        for k in FOE_AT:
            pf = main_place(3 - tm, ti + k)
            if pf in (None, "nobody"): x[f"foe_{k}s"] = None; x[f"foe_{k}s_not_read"] = "their main group all dead" if pf == "nobody" else "past the match's end"
            else: x[f"foe_{k}s"] = {"place": pf, "on_our_side": pf in ON_OUR_SIDE, "in_our_base_or_pit": pf in IN_OUR_BASE}
        x["results_kit"] = kit_results(tm, td)
        x["results"] = tested.results(C, tm, td, (60, 90, 180))
        x["pool"] = {"at the main fight": y["inmf"], "seven others alive": own_o >= 7 and alive_c(tm, td) >= 7,
                     "all their backline monks alive": bool(foe_m) and foe_ma == len(foe_m),
                     "not up again by a res skill inside 15 s": not (up is not None and up <= td + SKILL_RES_S and up < res_at - 1),
                     "the group not in its own base or pit": p0 not in ("own pit", "own base"), "the group not already at its own footmen": p0 != "footmen",
                     "60 s of match left": td + HOME_WITHIN_S < over}
        x["in_pool"] = all(x["pool"].values())
        x["hyp"] = [dict(H61, case=x["move_band"] or "not read")]
        out.append(x)
        if deaths is not None:
            e = next((e for e in deaths if e["id"] == a and abs(e["t"] - td) < 0.06), None)
            x["on_death_record"] = e is not None
            if e is not None: e.setdefault("facts3", {})["monk_move"] = {k: v for k, v in x.items() if k != "on_death_record"}
    return out


# ---- head 5: on every kill attempt, a monk under his own kill attempt and a second attempt of any kind (H40 with pressure; c32_ex.py, c32_h40.py)
SECOND_S = 5                   # a second attempt: another attempt of any kind on the same defending team inside the 5 s before
MONK_UNDER = (5, 2)            # a monk under his own kill attempt: attempts of any kind on him from 5 s before this one's start to 2 s after
CREDIT_S = 0.3                 # a pressure death is a killed spike's when that spike ends within 0.3 s of it (execution.deaths' own rule)
H40 = {"id": "H40 with pressure", "verdict": "a second attempt holds on pressure and in the wide pool; a monk under his own kill attempt holds on pressure "
       "and on bursts in the wide pool", "words": "a kill attempt that comes while the defence is already answering another, or while a monk of theirs is "
       "under his own, kills more often",
       "size": {"a second attempt inside 5 s": "+7.9 points on pressure", "a monk under his own kill attempt": "+13.4 points on pressure, +18.3 on bursts (wide pool)"},
       "unit": "kill share, held alike", "source": "c32-h40-all-kinds.md (kit c32_h40.py)"}


def standing(attempts, pressure):
    """In place on each pressure record (`facts3["standing"]`): "the spike going on" (it starts inside a spike's own reading, after_spike: no attempt
    in any count), "its death a killed spike's" (its death the engine credits to a killed spike ending within 0.3 s), else "an attempt of its own"."""
    for q in pressure or ():
        if q.get("after_spike") is not None: s = "the spike going on"
        elif q["killed"] and any(r["killed"] and r["tm"] == q["tm"] and r["id"] == q["id"] and abs(r["t"] + r["s"] - (q["t"] + q["s"])) <= CREDIT_S for r in attempts):
            s = "its death a killed spike's"
        else: s = "an attempt of its own"
        q.setdefault("facts3", {})["standing"] = s


def second_and_monks(M, attempts, pressure):
    """In place on every spike, burst and pressure record (`facts3`): `second_any` (seconds since the last attempt of any kind on another player of the
    same defending team, inside 5 s; None otherwise; round 2's spikes-and-bursts figure stays where it is), `monk_under_attempt` (each other backline
    monk of the defending team, R-698, with the starts of attempts of any kind on him from 5 s before this one's start to 2 s after, and yes or no for
    the team); on a spike or burst, whether the pressure record that continued it killed him, and when. Attempts of any kind are every spike and burst
    and every pressure record that is not the spike going on (c32_ex.py's att_by). A pressure attempt is read at its own start (R-748), a spike or
    burst at its start."""
    st, m = M.st, M.m
    monks = {tm: [a for a in st.players[tm] if monk_kind(m, a) == "backline"] for tm in st.teams}
    att_by = collections.defaultdict(list)
    for r in attempts: att_by[r["tm"]].append((r["t"], r["id"]))
    for q in pressure or ():
        if q.get("after_spike") is None: att_by[q["tm"]].append((q["t"], q["id"]))

    def facts_at(tm, tgt, t0):
        prev = [t0 - u for u, x in att_by[tm] if x != tgt and t0 - SECOND_S <= u < t0]
        mk = {m.roles[h]: [round(u - t0, 1) for u, x in att_by[tm] if x == h and t0 - MONK_UNDER[0] <= u <= t0 + MONK_UNDER[1]] for h in monks[3 - tm] if h != tgt}
        return {"second_any": round(min(prev), 1) if prev else None,
                "monk_under_attempt": {"monks": mk, "any": any(bool(v) for v in mk.values())},
                "hyp": [dict(H40, case=("a second attempt" if prev else "a first attempt") + (", a monk under his own" if any(mk.values()) else ""))]}
    for r in attempts:
        f = facts_at(r["tm"], r["id"], r["t"])
        cont = [q for q in pressure or () if q.get("after_spike") is not None and q["tm"] == r["tm"] and q["id"] == r["id"] and abs(q["after_spike"] - r["t"]) < 0.05]
        ck = [q for q in cont if q["killed"]]
        f["continued_by_pressure"] = len(cont)
        f["continuation_killed"] = bool(ck)
        f["continuation_killed_at_s"] = round(ck[0]["t"] + ck[0]["s"] - r["t"], 1) if ck else None
        r.setdefault("facts3", {}).update(f)
    for q in pressure or ():
        q.setdefault("facts3", {}).update(facts_at(q["tm"], q["id"], q["t"]))


# ---- the fourth round's carried list (Fable Analysis 25, piece 7; R-1067): six facts on records the engine already tells. Facts only, as above: no play,
# no card, nothing reads them (R-496), and the price does not move. Each gives back its builder's pool: C31 (c31_lv.py, c31_h61c.py) for the move home,
# J1 for the deaths before the clock, C33 (c33_sets.py) for the pool's mark (in energy.py), C27/C33 (c27_h52.py, c33_base2.py, c27_h49_51.py) for the rest.

# 6a: a move home of the main group, on every move (H61 at level; c31_lv.py's rule, C31c's two kinds and sizes). Today's rule for a monk's death stays (head 4).
MOVE_BACK = ("footmen", "own base", "own pit")                 # where a move home ends: C28's moving-home places
MOVE_HOLD_S = 3                # the group there 3 s running (pl[v], pl[v+1], pl[v+2]) ...
MOVE_FIELD_S = 5               # ... having stood in the field the 5 s before (any other place, "nobody" out), so a group flickering at its door counts once
MOVE_OWN = ("backside", "own half")                            # a short step: from the own backside or own half (c31_h61c.py's OWN)
MOVE_FAR = ("stand", "push side", "enemy half", "enemy base", "enemy pit")      # a retreat: from the stand or beyond (c31_h61c.py's FAR)
MOVE_LEFT_S = 240              # C31's pool: 240 s or more of the match left ...
MOVE_NO_DEATH_S = 10           # ... no own death in the 10 s before (reading (i))
H61L = {"id": "H61 at level", "verdict": "the retreat leans (C31: holds); the short step: no difference on a fall's first death, costs an NPC",
        "words": "going home from a level game buys fewer of the deaths that start a fall, at a cost",
        "size": {"retreat": {"a fall's first death in 180 s": "-6.8 points (numbers and minute held), -10.3 (kinds and strength held); inside one guild -3.2 (-6.9 to +0.5)",
                             "own deaths in 180 s": "-0.53", "own NPCs lost in 60 s": "+0.29", "seconds the stand is ours, of 180": "-15.5", "our boosts in 180 s": "-0.14"},
                 "short step": {"a fall's first death in 180 s": "-1.5 points, no difference", "own NPCs lost in 60 s": "+0.22", "kills in 60 s": "-0.28",
                                "under 25 for a minute inside 300 s": "-12.2 points"}},
        "unit": "a move home against a stay from the same kind of place, at a steady price of 40 to 60, 240 s left, no own death in the 10 s before",
        "note": "the steady price is built after the records: the pool's price band is joined on the second, not stored here",
        "source": "c31-h61c-h60c.md job 1 (kit c31_lv.py, c31_h61c.py); fa23-batch-read.md Part 2 A"}


def _move_kind(p): return "retreat" if p in MOVE_FAR else "short step" if p in MOVE_OWN else "other"


def home_moves(M, C=None):
    """Head 6a. Every move home of each team's main group (c31_lv.py): a second v at which the place of its living main team (Moments.where of
    Moments.main_alive, R-335, item 14c; read every second to the match's end) begins MOVE_HOLD_S seconds running in its footmen, own base or own pit, having stood in the
    field the MOVE_FIELD_S before. Its kind from the place the second before: a retreat from the stand or beyond, a short step from the own backside or
    own half, else other. C31's pool conditions are flags; the price band is not stored (joined on the second). Direct results at 60 and 180 s."""
    import tested
    st, m, over, T, AL = M.st, M.m, M.over, M.T, M.AL
    C = C or tested._Ctx(M)
    end = int(min(T, over))
    own_d = {tm: sorted(t for a in st.players[tm] for t in st.death_times.get(a, ()) if 0 <= t < over) for tm in st.teams}
    out = []
    for tm in st.teams:
        grp = (lambda u: list(M.main_alive(tm, u))) if _by_main_team() else (lambda u: [a for a in M.MAIN[tm][u] if AL[a][u]])      # the main team of R-335 (item 14c) with the fights switch; else the largest group
        pl = [M.where(grp(u), u, tm) for u in range(end + 1)]
        for v in range(MOVE_FIELD_S, len(pl) - MOVE_HOLD_S):
            if not all(pl[v + k] in MOVE_BACK for k in range(MOVE_HOLD_S)): continue
            if not all(pl[v - k] not in MOVE_BACK and pl[v - k] != "nobody" for k in range(1, MOVE_FIELD_S + 1)): continue
            g = grp(v)
            nod = not any(v - MOVE_NO_DEATH_S <= t < v for t in own_d[tm])
            x = {"tm": tm, "team": m.tag[tm], "t": v, "from": pl[v - 1], "kind": _move_kind(pl[v - 1]), "to": pl[v], "group": [m.roles[a] for a in g],
                 "alive": [sum(1 for a in st.players[k] if AL[a][v]) for k in (tm, 3 - tm)],
                 "pool": {f"{MOVE_LEFT_S} s or more left": v + MOVE_LEFT_S <= over, f"no own death in the {MOVE_NO_DEATH_S} s before": nod},
                 "price_not_read": "the steady price (C31's 40 to 60) is built after the records: join on the second",
                 "results": tested.results(C, tm, v, (60, 180))}
            x["in_pool"] = all(x["pool"].values())
            x["hyp"] = [dict(H61L, case=x["kind"])]
            out.append(x)
    return out


# 6b: deaths before the match clock (J1's 22): a player who died before the gates opened is no death; on the match's record, who and when.
def before_clock(M):
    """Head 6b. Every death before the match clock (a time under 0: minion bomb and physical-way teams killing their own before the start), with
    when he was up again: [{tm, team, who, backline_monk, t, up}]. An empty list where there is none; no other reading here counts them."""
    import tested
    st, m = M.st, M.m
    out = []
    for tm in st.teams:
        for a in st.players[tm]:
            for t in st.death_times.get(a, ()):
                if t >= 0: continue
                up = tested._up(st, a, t, M.over)          # C4's corrected stand-up second (J1 read the same record)
                out.append({"tm": tm, "team": m.tag[tm], "who": m.roles[a], "backline_monk": monk_kind(m, a) == "backline", "t": round(float(t), 1),
                            "up": None if up is None else round(float(up), 1)})
    return sorted(out, key=lambda x: (x["t"], x["tm"], x["who"]))


# 6c: the target's morale as a figure on every kill attempt, a boost of +10 apart from 0 (H52 (a); c27_h52.py's bands, c13_ex.py's reading at the start)
MORALE_BANDS = ("+10", "+1 to +9", "0", "-1 to -15", "-16 to -30", "below -30")
THREE_HITS = 3                 # H52 (a)'s pool: three or more big hits inside 0.5 s (c17's n05, facts' landed big_in_05)
H52A = {"id": "H52 (a)", "verdict": "holds, all kinds: the kill share of three-together attempts rises as the target's morale falls",
        "words": "a boost does protect: a clean spike kills less often on a +10% target, and more often on a heavy death penalty",
        "size": {"+10": "-12.0 points against 0 (holds, all kinds)", "-1 to -15": "+17.0 points (leans, pure spike)", "-16 to -30": "+23.4 points (holds, all kinds)"},
        "unit": "kill share of attempts with three big hits inside 0.5 s, held on attackers and defenders at the main fight, the target a backline monk, the minute",
        "source": "c27-set2-kinds.md H52 (a) (kit c27_h52.py)"}


def morale_band(v):
    """H52 (a)'s band of a morale figure (c27_h52.py's mb); None for None."""
    if v is None: return None
    return "+10" if v >= 10 else "+1 to +9" if v > 0 else "0" if v == 0 else "-1 to -15" if v >= -15 else "-16 to -30" if v >= -30 else "below -30"


def target_morale(M, attempts, pressure):
    """Head 6c, in place on every spike, burst and pressure record (`facts3`): the target's morale at the attempt's first second (st.morale, as c13_ex.py
    and round 2's `tested_dp` read it), its H52 (a) band, and the pool flag (three big hits inside 0.5 s, from `facts.landed`; a pressure record has no
    landing reading, so the flag is not read there)."""
    st = M.st
    for x, kind in [(r, "attempt") for r in attempts or ()] + [(q, "pressure") for q in pressure or ()]:
        v = float(st.morale(x["id"], x["t"]))
        f = {"target_morale": v, "target_morale_band": morale_band(v)}
        lan = (x.get("facts") or {}).get("landed") or {}
        if kind == "pressure": f["three_together_not_read"] = "a pressure record has no landing reading"
        elif not lan.get("read"): f["three_together_not_read"] = "the landing is not read"
        else: f["three_together"] = lan["big_in_05"] >= THREE_HITS
        f["morale_hyp"] = [dict(H52A, case=f["target_morale_band"])]
        x.setdefault("facts3", {}).update(f)


# 6d and 6e: at the main fight (c23_ex.py's rule, C33's mended base c33_base2.py), every team-second with both teams there: its backline monks dead and
# its damage dealers dead (R-457: not a backline monk; 0, 1, 2 or more), read the second before (a death at t is not in the state it makes). Seconds 1 to
# the match's end less 90 (C23's range). Stored as stretches; the kind of build from `facts.build_kinds`.
STATE_TAIL_S = 90              # C23 read seconds to Moments.over less 90
H51 = {"id": "H51", "verdict": "a backline monk dead costs more against 8v8 pressure than against balanced spike (holds) and split (leans); against pure spike "
       "no difference on the mended base (Fable Analysis 23: leans); no more than against balanced; a monk away shows no cost",
       "words": "missing a backline monk hurts a lot against a pressure or burst build, much more than against a spike build",
       "size": {"8v8 pressure": "+0.73 deaths a minute (mended)", "balanced": "about +0.57", "pure spike": "about +0.11", "split": "below nought (about -0.19)",
                "balanced spike": "below nought (about -0.59)",
                "contrasts": {"against pressure v balanced spike": "+1.19 (holds)", "against pressure v split": "+0.93 (leans)", "against pressure v pure spike": "+0.62 (-0.05 to +1.31)"}},
       "unit": "extra own deaths a minute with a backline monk dead, against the same team in the same match with all its monks at the fight, numbers held",
       "source": "fa22-batch-read.md section 3; c33-c27-followups.md job 3 (kit c33_base2.py, c33_h51x.py); fa23-batch-read.md section 4 and Part 2 A"}
H49 = {"id": "H49", "verdict": "holds as a fact of every kind: two or more damage dealers down, a team keeps about an eighth of its kills; the contrast between kinds is not shown",
       "words": "a pure spike build with two of its spikers dead is never going to score kills",
       "size": {"kills kept, two or more down": {"pure spike": 0.13, "balanced spike": 0.13, "8v8 pressure": 0.11, "split": 0.15, "balanced": 0.11},
                "attempts kept, two or more down": {"pure spike": 0.12, "balanced spike": 0.16, "8v8 pressure": 0.24, "split": 0.32, "balanced": 0.13},
                "kills kept, one down": {"pure spike": 0.63, "balanced spike": 0.17, "8v8 pressure": 0.40, "split": 0.38, "balanced": 0.34}},
       "unit": "the rate a minute kept (down against none), held on the defenders alive, backline monks alive each side and the minute (C33's mended base)",
       "source": "fa22-batch-read.md section 1; kit c33fu/outfix_h49.txt (c33_h4951fix.py)"}


def main_fight_states(M, attempts=None):
    """Heads 6d and 6e. For each team, every second t in [1, over - 90] at which both teams have a player at the main fight (the largest fights group
    holding half or more of each team's living main team; a player carrying the flag is not at it) at t - 1: its backline monks dead and its damage
    dealers dead (0, 1, 2 or more) at t - 1, as stretches [t0, t1, damage dealers dead, backline monks dead] (t1 the last second, consecutive seconds
    with the same counts joined). Then 6d, `monk_dead`: the stretches with a backline monk dead, by the other team's kind of build, with H51; 6e,
    `damage_down`: the stretches with one or more damage dealers dead, by the team's own kind, with H49. A death before the match clock is no death."""
    import facts
    st, m, over, AL = M.st, M.m, M.over, M.AL
    L0 = max(0, int(over) - STATE_TAIL_S)
    bm = {a: monk_kind(m, a) == "backline" for a in m.PL}
    try: kinds = {int(k): v["kind"] for k, v in facts.build_kinds(M, attempts or []).items()}
    except ValueError as e: kinds = {tm: f"not read: {e}" for tm in st.teams}
    alive = lambda a, u: u >= 0 and u < len(AL[a]) and bool(AL[a][u])
    from tested import _up
    dead = {a: set() for a in m.PL}               # C33's mended dead state: from the death record's second to C4's corrected stand-up second
    for a in m.PL:
        for td in st.death_times.get(a, ()):
            if td < 0 or td >= over: continue     # a death before the match clock is no death; nothing past over
            up = _up(st, a, td, over)
            dead[a].update(range(int(td), int(up) if up is not None else L0 + 1))
    at = {}
    for u in range(0, L0):
        gs = [g for g in M.fights(u) if g["n"][1] and g["n"][2]]
        if not gs: continue
        mains = {tm: {a for a in M.main_team(tm, u) if AL[a][u]} for tm in st.teams}
        if not all(mains.values()): continue
        cand = [g for g in gs if all(len(g["ids"][tm] & mains[tm]) * 2 >= len(mains[tm]) for tm in st.teams)]
        if not cand: continue
        mf = max(cand, key=lambda g: g["n"][1] + g["n"][2])
        ids = {tm: [a for a in mf["ids"][tm] if alive(a, u) and M.P[a][u] and not M.carrying(a, u)] for tm in st.teams}
        if all(ids.values()): at[u] = ids
    out = {}
    for tm in st.teams:
        S = []
        for t in range(1, L0 + 1):
            u = t - 1
            if u not in at: continue
            dd = min(sum(1 for a in st.players[tm] if not bm[a] and u in dead[a]), 2)
            bd = sum(1 for a in st.players[tm] if bm[a] and u in dead[a])
            if S and S[-1][1] == t - 1 and S[-1][2] == dd and S[-1][3] == bd: S[-1][1] = t
            else: S.append([t, t, dd, bd])
        foe_k, own_k = kinds.get(3 - tm), kinds.get(tm)
        sec = lambda f: sum(b - a + 1 for a, b, d, k in S if f(d, k))
        out[str(tm)] = {"team": m.tag[tm], "stretches": S, "seconds": sum(b - a + 1 for a, b, _, _ in S),
                        "monk_dead": {"seconds": sec(lambda d, k: k > 0), "their_kind": foe_k, "stretches": [[a, b, k] for a, b, d, k in S if k > 0],
                                      "hyp": [dict(H51, case=f"against {foe_k}")]},
                        "damage_down": {"seconds_one": sec(lambda d, k: d == 1), "seconds_two_or_more": sec(lambda d, k: d >= 2), "own_kind": own_k,
                                        "stretches": [[a, b, d] for a, b, d, k in S if d > 0],
                                        "hyp": [dict(H49, case=f"{own_k}, kept share as read for that kind")]}}
    return {"range": [1, L0], "rule": "c23_ex.py's main fight, read the second before; C33's mended dead state", "teams": out}


def second_fight(M, plays, attempts, pressure=None):
    """Round 8, item A6 (fa39-read-2, section 3; card 17): the facts beside a second fight, set on each numbers play of the second fight
    (`fight` "second", `Moments._numbers`) as `facts3["second_fight"]`. No play is moved and no play reads them (R-496). The players are those the engine
    counts in that fight's numbers stretch at each reading (its `at`), read from the play's first second to its last. Each pair is [this play's team, the
    other]: damage = the replay's damage from a counted player of one side onto a counted player of the other (NPC damage left out); skills and attacks =
    casts and attacks started by one side's counted players on the other's; kill attempts = the execution reading's spikes and pressure attempts on a
    counted player; deaths = counted players who died. The smaller side is the side with fewer in the play's own numbers (the first count held); a damage dealer is a
    counted player who is not a backline monk (`common.backline_monk`, R-698). A stretch that cannot be found stops the run (R-460)."""
    import bisect
    from common import backline_monk
    m = M.m
    ev = m.o["ev"]
    S = [e for e in M._numbers() if e.get("second")]
    atts = list(attempts or ()) + list(pressure or ())
    for p in plays:
        if p.get("play") != "numbers" or p.get("fight") != "second": continue
        tm, t0 = p["tm"], int(p["t0"])
        t1 = int(p["t1"] if p.get("t1") is not None else p.get("numbers_end", M.T))
        cand = [e for e in S if int(e["start"]) == t0]
        if not cand: raise RuntimeError(f"second_fight: no numbers stretch of the second fight starts at {t0} for the play {p.get('id')} (R-460)")
        e = min(cand, key=lambda e: abs(int(e["last"]) - int(p.get("numbers_end", e["last"]))))
        ks = sorted(e["at"])
        def mem(u):
            i = bisect.bisect_right(ks, u) - 1
            return e["at"][ks[i]] if i >= 0 else frozenset()
        side = lambda a: 0 if m.team(a) == tm else 1
        dmg, skills, atk, died, who = [0.0, 0.0], [0, 0], [0, 0], [0, 0], [set(), set()]
        for u in ks:
            if t0 <= u <= t1:
                for a in e["at"][u]: who[side(a)].add(a)
        for x in ev:
            if x[0] is None: continue
            ts = x[0] / 10
            if ts < t0 or ts >= t1 + 1: continue
            ids = mem(int(ts))
            if not ids: continue
            c = x[1]
            if c == "dt":
                if x[2] in ids: died[side(x[2])] += 1
                continue
            if c not in ("dm", "cs", "at"): continue
            a_, b_ = x[2], x[3]
            if a_ in ids and b_ in ids and m.team(a_) != m.team(b_):
                if c == "dm": dmg[side(a_)] += x[5] or 0
                elif c == "cs": skills[side(a_)] += 1
                else: atk[side(a_)] += 1
        kills = {"spike": [0, 0], "pressure": [0, 0]}
        for r in atts:
            if not (t0 <= r["t"] < t1 + 1) or r.get("id") not in mem(int(r["t"])): continue
            kills["spike" if r.get("kind") == "spike" else "pressure"][0 if r["tm"] == tm else 1] += 1
        try: n0 = tuple(int(v) for v in p["numbers"].split("v"))          # the play's own numbers (the first count held, this play's team first)
        except Exception: raise RuntimeError(f"second_fight: the play {p.get('id')} carries no numbers (R-460)")
        dealers = [sum(1 for a in who[i] if not backline_monk(m, a)) for i in (0, 1)]
        small = None if n0[0] == n0[1] else (0 if n0[0] < n0[1] else 1)
        p.setdefault("facts3", {})["second_fight"] = {
            "from": t0, "to": t1, "numbers": f"{n0[0]}v{n0[1]}", "damage": [round(v) for v in dmg], "skills": skills, "attacks": atk,
            "players": [len(who[0]), len(who[1])], "damage_dealers": dealers, "smaller": small,
            "smaller_has_dealer": None if small is None else dealers[small] > 0,
            "kill_attempts": kills, "a_kill_attempt": bool(sum(kills["spike"]) + sum(kills["pressure"])), "deaths": died, "a_death": bool(sum(died))}


def add(M, EX=None, attempts=None, deaths=None, plays=None, pressure=None):
    """Every head of the round built so far, in place; returns what goes on the match's record."""
    import tested
    C = tested._Ctx(M)
    out = {"held": held_runs(M, C), "four_or_fewer": four_or_fewer(M, plays, C), "split_answer": split_answer(M, C)}
    import prevented
    out["prevented"] = prevented.stored(M.m, M.over)      # round 12, job D (R-1213): damage prevented hit by hit, with its second; stored, read by nothing (R-496)
    mm = monk_move(M, deaths, C)
    if deaths is not None: out["monk_move_not_on_a_death"] = [x for x in mm if not x["on_death_record"]]
    if attempts is not None:
        standing(attempts, pressure)
        second_and_monks(M, attempts, pressure)
        target_morale(M, attempts, pressure)
    out["home_moves"] = home_moves(M, C)
    out["giving_ground"] = giving_ground(M, attempts)      # round 10, item 6 (R-1169, ENGINE_NOTES 57): the main team goes home; stored, read by nothing (R-496)
    out["deaths_before_clock"] = before_clock(M)
    if EX is not None:
        import parts
        out["parts"] = parts.events(EX.F, deaths, M.over)      # round 12, job E (R-1197, R-1213): interrupts, shutdown, cleans and reses as events; stored, read by nothing (R-496)
    if EX is not None and attempts is not None:
        import parts2
        out["parts2"] = parts2.record(M, EX, attempts, pressure)      # round 12, job G (R-1197, R-1213): spikes and their catch, damage, healing landed as events, the groups of each second, monk energy; stored, read by nothing (R-496)
        for k in ("prevented", "parts"): parts2.with_groups(M, (out[k] if k == "parts" else out[k]["events"]))      # `grp` on every stored event (batch read 25)
    import flaghand
    out["flag_hand"] = flaghand.stored(M)      # round 12, job I (R-1207, R-553, R-1095): a flag in hand, a cap nobody answers, both flags up; stored, read by nothing (R-496)
    import fightrecord; out["fight_record"] = fightrecord.record(M, plays, out["giving_ground"].get("moves"))      # round 12, job F (R-1213, R-1204): a runner's true seconds away, every wipe, the kind of game and the fights; stored, read by nothing (R-496)
    if EX is not None and attempts is not None: import fightparts; out["fight_parts"] = fightparts.record(M, EX, out)      # round 12, job F4 (R-1197): what each player and team did in each fight, in his ten parts, as counts; stored, read by nothing (R-496)
    import errands; out["opening_errands"] = errands.record(M)      # round 12's added list, job E (R-878, R-928, R-931, R-970, R-971): the vine seed and the top obelisk; stored, read by nothing (R-496)
    if plays is not None: import secondleg; secondleg.store(M, plays)      # round 12's added list, job E (ENGINE_NOTES 79): a flag put down and taken up again, on the first leg's play; read by nothing (R-496)
    out["main_fight_states"] = main_fight_states(M, attempts)
    if plays is not None: import heldfacts; out["held_numbers"] = heldfacts.numbers_plays(M, plays)      # round 12, job H (item 15, R-1183): the H6 cut and H34 on every numbers play of the team up; stored, read by nothing (R-496)
    if plays is not None and attempts is not None: second_fight(M, plays, attempts, pressure)
    import common
    if common.FIGHT_BUILD or SPACE_SWITCH_OFF: out["split_space"] = split_space(M, names=common.FIGHT_BUILD)      # round 6, item 2b (ENGINE_NOTES 52): the names only with the fights switch
    return out




# ---- round 6, item 2b: the space of a split, in walked seconds (ENGINE_NOTES 52; Fable Analysis 28, r6-walk-cover/fa28-read.md, and its read 5). Stored, judged by nothing.
SPACE_SWITCH_OFF = True        # stored with the fights switch off too, from the split record alone (the co-ordinator's choice, put to it 8 December)
SPACE_NOTE = ("every reading (SPLIT_STEP) of every split record of Moments.attempts (not a lone 'other', not left behind) from its crossing to its end, "
              "its players those inside their own span on it (on the enemy's ground); a record ending 'main team joined' read on until R-1094's merge (read directly), its players' "
              "deaths or their leaving the enemy's ground (after_record_end). Speed skills and snares are not read. Walked over the hall's outline (hallmap, R-316), seconds at RUN_SPEED "
              "(a free run, unboosted, as flagchain and jobs read a walk). Its fight is the followed fight of _followed, read alike with the switch on or off. The named groups (round 6, item 2, not ready, R-496) "
              "only with the fights switch: then 'groups' and its team's nearest named group; without it its team's nearest team mate. Figures that cannot "
              "be read carry why (R-460). No play reads any of it (R-496).")


def split_space(M, names=False):
    """The space of each split on the enemy's ground, every SPLIT_STEP (round 6, item 2b). The split, its players and its seconds are the split record's
    (`Moments.attempts`, kind "split", not a lone "other", not left behind, as `situation` reads it; Fable Analysis 28, read 5: the names date a split
    about 26 s early, so the record judges its start). One entry a record: {"tm", "team", "t0" (its first player left), "t_in", "t1", "end" (the record's
    own), "who" (its members), "readings": [...], "turns": [...], and for a record that ends "main team joined", "after_end": why the readings past it
    stop}. A reading, from t_in to t1, at every second at which one of its members is inside his own span on it (`from` to `to`, his spells on the
    enemy's ground) and alive. A record that ends "main team joined" is read on past t1 (Fable Analysis 29, read 2 (b): R-1093, R-1094, the end is the
    merge) with the players it had at its last reading, until they are merged with their team by R-1094 (read directly, as Fable Analysis 29's Step
    0 measured it: a monk of either group, `Moments._healers`, within CAST_R of a player of the other, held JOIN_S as `_followed`'s `held` reads
    R-579; the other group is its team's main team as read at its last reading; `merged_at` the second), are dead, or none of them stands on the
    enemy's ground; those readings carry `after_record_end`.
      t, who, n     its players
      in_fight      the enemy players in its fight (`_followed`, the followed fight holding most of them; the same with the switch on or off), who and how many
      enemies       each living enemy player not in its fight: {who, walked, s} to the nearest of its players (`Hall.to_any`), and {to_out_walked,
                    to_out_s}: his walk to the place its `out` walks to; or {who, not_read}
      dead          each dead enemy player: {who, res_in} (seconds to the base res, `GameState.next_res`); apart from the living, not counted below
      outnumbered_s if they turned now: the seconds until the enemy in its fight is one more than its players (R-441), counting those in it at 0
                    and the other living ones by their running seconds; 0 when it already is; None with `outnumbered_why` when those alive cannot
      own_nearest   its own seconds to its team: with the names, the nearest named group of its team holding none of its players (`Hall.frm_any`
                    from its players to that group's): {gid, name, who, walked, s}; without them, the nearest team mate not on it: {who, walked, s};
                    or {"not_read": why}
      own_monk      its team's nearest monk not on it (a monk as R-1094 and `killrate` read him, `Moments._healers`): his walked seconds to come within
                    CAST_R of one of its players (`Hall.to_any` from the cells within CAST_R of them; 0 when he is): {who, walked, s}, or {"not_read": why}
      groups        with the names only: the named groups its players travel in, [{gid, name, who}] (`Moments._named`, R-496)
      out           its seconds out the way it came: each player's walk from where he stands to where he last stood off the enemy's side before
                    his span on it began, the slowest of them: {walked, s, by}, or {"not_read": why}
    Each turn (R-508, read as `jobs` reads a full collapse on the split record: an enemy making for it is TURN_CLOSE nearer, over 4 s, to where its
    players stood 4 s before; the team has turned when five or more make for it, or all but one are on it or making for it, held TURN_S; one missed
    reading inside no break): {"t0" (the turn began), "told" (t0 + TURN_S), "ids" (those who turned), and from t0, in seconds:
      split_moving    the first reading at which its slowest player's walk out is TURN_CLOSE shorter than 4 s before (the mirror of an enemy
                      making for it), or its readings ending with a player of it alive and off their ground (the record's end, or after it)
      defenders       the first reading at which the enemy in its fight is one more than its players (R-441)
      help            the first reading at which a player of its team not on it at the turn is in its fight
      monk_in_range   the first reading at which `own_monk` reads 0 (a monk of its team not on it within CAST_R of one of its players)
    each None with `<name>_why` when it does not happen by its last reading}."""
    from common import SPLIT_STEP, RUN_SPEED, TURN_S, TURN_CLOSE, FIGHT_LINK, CAST_R, JOIN_S
    from hallmap import CELL, mid
    from state import d
    h, st, m, S = M.hall, M.st, M.m, SPLIT_STEP
    if h is None: return {"not_read": "no labelled hall for this map (hallmap.Hall.get gave None): no walked distance can be read (R-460)", "note": SPACE_NOTE}
    AL, P, F, HEAL = M.AL, M.P, M._followed(), M._healers()
    N = M._named() if names else None
    secs = lambda w: round(w / RUN_SPEED, 1)
    role = lambda a: m.roles[a]
    def entry(a, t, side):                                    # where he last stood off the enemy's side before t (`place_at`), or None
        for u in range(min(t, M.over) - 1, -1, -1):
            if AL[a][u] and P[a][u] and M.place_at(a, u)[1] != side: return P[a][u]
        return None
    def in_cast(pts):                                         # the walkable cells within CAST_R of any of the points
        r = int(CAST_R // CELL) + 1; out_ = set()
        for p in pts:
            cx, cy = int(p[0] // CELL), int(p[1] // CELL)
            for ix in range(cx - r, cx + r + 1):
                for iy in range(cy - r, cy + r + 1):
                    if (ix, iy) in h.cells and (ix, iy) not in out_ and d(mid((ix, iy)), p) <= CAST_R: out_.add((ix, iy))
        return out_
    def near(pl, other, u):                                   # R-1094's test at second u: a monk of either group within CAST_R of a player of the other
        ls = [a for a in pl if AL[a][u] and P[a][u]]; rest = [b for b in other if AL[b][u] and P[b][u]]
        return any((a in HEAL or b in HEAL) and d(P[a][u], P[b][u]) <= CAST_R for a in ls for b in rest)
    def merged(pl, other, t):                                 # R-1094 directly (Fable Analysis 29, read 4 (b), as its Step 0 measured it): from second t, held
        if not near(pl, other, t): return False               # JOIN_S as `Moments._followed`'s `held` reads R-579: breaks shorter than JOIN_S not counted
        last, gap = t, 0
        for u in range(t + 1, M.over + 1):
            if near(pl, other, u): last, gap = u, 0
            else:
                gap += 1
                if gap >= JOIN_S: return False
            if last - t >= JOIN_S - 1: return True
        return True

    def reading(t, pl, tm, foe, ins):
        c = collections.Counter(F[t].get(a) for a in pl if F[t].get(a) is not None)
        f = c.most_common(1)[0][0] if c else None                 # its fight: the followed fight holding most of its players (`_followed`, read the same with the switch on or off)
        inf = [b for b in st.players[foe] if f is not None and AL[b][t] and F[t].get(b) == f]
        outs, why = [], None
        for a in pl:
            e = ins.get(a)
            if e is None: why = f"{role(a)} has no second off the enemy's side before his span on it"; break
            w = h.walk(P[a][t], e)
            if w is None: why = f"{role(a)}: no walk back to where he came in (a place cut off from the rest of the outline, ENGINE_NOTES 39)"; break
            outs.append((w, a))
        wout, way = (None, None) if why else (max(outs)[0], ins[max(outs)[1]])
        to_g = h.to_any([P[a][t] for a in pl])
        en, arr, dead = [], [], []
        for b in st.players[foe]:
            if not AL[b][t]: dead.append({"who": role(b), "res_in": round(st.next_res(t) - t, 1)}); continue
            if b in inf: continue
            if not P[b][t]: en.append({"who": role(b), "not_read": "alive with no place at this second"}); continue
            w = to_g.get(h.snap(P[b][t]))
            if w is None: en.append({"who": role(b), "not_read": "his place snaps to a piece of the outline cut off from the rest (ENGINE_NOTES 39)"}); continue
            e_ = {"who": role(b), "walked": round(w), "s": secs(w)}
            if way is None: e_["to_out_not_read"] = "its way out is not read (see out)"
            else:
                wo = h.walk(P[b][t], way)
                if wo is None: e_["to_out_not_read"] = "no walk from his place to its way out (a place cut off from the rest of the outline, ENGINE_NOTES 39)"
                else: e_["to_out_walked"], e_["to_out_s"] = wo, secs(wo)
            en.append(e_); arr.append(w / RUN_SPEED)
        r = {"t": t, "who": sorted(role(a) for a in pl), "n": len(pl), "in_fight": sorted(role(b) for b in inf), "in_fight_n": len(inf),
             "enemies": sorted(en, key=lambda e: ("s" not in e, e.get("s") or 0)), "dead": sorted(dead, key=lambda e: (e["res_in"], e["who"]))}
        need = len(pl) + 1 - len(inf)
        if need <= 0: r["outnumbered_s"] = 0
        elif len(arr) >= need: r["outnumbered_s"] = round(sorted(arr)[need - 1], 1)
        else:
            r["outnumbered_s"] = None
            r["outnumbered_why"] = f"{len(inf)} of the enemy in its fight and {len(arr)} more alive and read: never {len(pl) + 1} against its {len(pl)} while they live"
        if names:
            mine = [g for g in N[t // S * S] if g["tm"] == tm]
            r["groups"] = [{"gid": g["gid"], "name": g["name"], "who": sorted(role(a) for a in g["ids"] if a in pl)} for g in mine if any(a in g["ids"] for a in pl)]
            others = [(g, [b for b in g["ids"] if AL[b][t] and P[b][t]]) for g in mine if not any(a in g["ids"] for a in pl)]
            others = [(g, bs) for g, bs in others if bs]
            if not others: r["own_nearest"] = {"not_read": "no living named group of its team holding none of its players"}
            else:
                fr = h.frm_any([P[a][t] for a in pl]); best = None
                for g, bs in others:
                    ws = [w for w in (fr.get(h.snap(P[b][t])) for b in bs) if w is not None]
                    if ws and (best is None or min(ws) < best[0]): best = (min(ws), g, bs)
                r["own_nearest"] = ({"gid": best[1]["gid"], "name": best[1]["name"], "who": sorted(role(b) for b in best[2]), "walked": round(best[0]), "s": secs(best[0])}
                                    if best else {"not_read": "no walk from its players to any other group of its team (a place cut off from the rest of the outline, ENGINE_NOTES 39)"})
        else:
            mates = [b for b in st.players[tm] if b not in pl and AL[b][t] and P[b][t]]
            if not mates: r["own_nearest"] = {"not_read": "no living team mate off it at this second"}
            else:
                fr = h.frm_any([P[a][t] for a in pl])
                ws = [(w, b) for w, b in ((fr.get(h.snap(P[b][t])), b) for b in mates) if w is not None]
                r["own_nearest"] = ({"who": role(min(ws)[1]), "walked": round(min(ws)[0]), "s": secs(min(ws)[0])} if ws
                                    else {"not_read": "no walk from its players to a team mate (a place cut off from the rest of the outline, ENGINE_NOTES 39)"})
        monks = [b for b in st.players[tm] if b in HEAL and b not in pl and AL[b][t] and P[b][t]]
        if not monks: r["own_monk"] = {"not_read": "no living monk of its team off it at this second"}
        else:
            cz = in_cast([P[a][t] for a in pl])
            fm = h.to_any([mid(c_) for c_ in cz]) if cz else None
            ws = [(w, b) for w, b in (((fm.get(h.snap(P[b][t])) if fm else None), b) for b in monks) if w is not None]
            r["own_monk"] = ({"who": role(min(ws)[1]), "walked": round(min(ws)[0]), "s": secs(min(ws)[0])} if ws
                             else {"not_read": "no walk from its team's monks to within casting range of it (a place cut off from the rest of the outline, ENGINE_NOTES 39)"})
        r["out"] = {"not_read": why} if why else {"walked": wout, "s": secs(wout), "by": role(max(outs)[1])}
        return r, (t, pl, f, inf, wout, r["own_monk"].get("walked"))

    out = []
    for x in M.attempts():
        if x["kind"] != "split" or x.get("solo") == "other" or x.get("left_behind"): continue
        tm = x["tm"]; foe = next(k for k in st.teams if k != tm); side = st.side.get(foe)
        if side is None: continue
        span = {a: (mm["from"], mm["to"]) for a, mm in zip(x["ids"], x["members"])}
        ins = {a: entry(a, int(span[a][0]), side) for a in x["ids"]}
        rec = {"tm": tm, "team": m.tag[tm], "t0": x["t0"], "t_in": x["t_in"], "t1": x["t1"], "end": x.get("end"), "who": sorted(role(a) for a in x["ids"]), "readings": []}
        raw = []
        t_a = int(x["t_in"]) + (-int(x["t_in"])) % S
        for t in range(t_a, min(int(x["t1"]), M.over) + 1, S):
            pl = [a for a in x["ids"] if span[a][0] <= t <= span[a][1] and AL[a][t] and P[a][t]]
            if not pl: continue
            r, q = reading(t, pl, tm, foe, ins); rec["readings"].append(r); raw.append(q)
        if not rec["readings"]: continue
        stop = "off"                                          # how its readings end: off their ground (or the record's end), or as read past it
        if x.get("end") == "main team joined":
            pl0, t = list(raw[-1][1]), raw[-1][0]
            other = [b for b in M.main_team(tm, t) if b not in pl0]      # the other group: its team's main team as read at its last reading (Step 0)
            while True:
                t += S
                if t > M.over: stop = rec["after_end"] = "the match is over"; break
                pl = [a for a in pl0 if AL[a][t] and P[a][t]]
                if not pl: stop = rec["after_end"] = "its players are dead"; break
                u_m = next((u for u in range(t - S + 1, t + 1) if merged(pl0, other, u)), None)
                if u_m is not None: stop = rec["after_end"] = f"merged with its team by R-1094 at {m.f(u_m * 10)}"; rec["merged_at"] = u_m; break
                if not any(M.place_at(a, t)[1] == side for a in pl): rec["after_end"] = f"off the enemy's ground at {m.f(t * 10)}"; break
                r, q = reading(t, pl, tm, foe, ins); r["after_record_end"] = True
                rec["readings"].append(r); raw.append(q)
        rec["turns"] = _space_turns(M, rec, raw, foe, d, TURN_S, TURN_CLOSE, FIGHT_LINK, S, stop)
        out.append(rec)
    return {"splits": out, "note": SPACE_NOTE}


def _space_turns(M, rec, raw, foe, d, TURN_S, TURN_CLOSE, FIGHT_LINK, S, stop="off"):
    """The enemy's turns on one split record and what followed each (`split_space`)."""
    st, m, AL, P, F = M.st, M.m, M.AL, M.P, M._followed()
    heads = []
    for t, pl, f, inf, _, _m in raw:
        near, closing = [], []
        if t >= 4:
            was = [P[a][t - 4] for a in pl if AL[a][t - 4] and P[a][t - 4]]
            for b in st.players[foe]:
                if not (AL[b][t] and P[b][t]): continue
                if b in inf or any(d(P[b][t], P[a][t]) < FIGHT_LINK for a in pl): near.append(b)
                elif was and AL[b][t - 4] and P[b][t - 4] and min(d(P[b][t - 4], q) for q in was) - min(d(P[b][t], q) for q in was) >= TURN_CLOSE: closing.append(b)
        alive = sum(1 for b in st.players[foe] if AL[b][t])
        heads.append((near, closing, len(closing) >= 5 or (bool(closing) and len(near) + len(closing) >= max(6, alive - 1))))
    times = [x[0] for x in raw]
    out, i = [], 0
    while i < len(raw):
        if not heads[i][2]: i += 1; continue
        j = i
        while j + 1 < len(raw) and times[j + 1] - times[j] == S and (heads[j + 1][2] or (j + 2 < len(raw) and heads[j + 2][2])): j += 1
        if times[j] - times[i] >= TURN_S:
            t0, pl0 = times[i], set(raw[i][1])
            x = {"t0": t0, "told": t0 + TURN_S, "ids": sorted({m.roles[b] for q in range(i, j + 1) if times[q] <= t0 + TURN_S for b in heads[q][0] + heads[q][1]})}
            mv = df = hp = mk = None
            for q in range(i, len(raw)):
                t, pl, f, inf, wout, wm = raw[q]
                if mk is None and wm == 0: mk = t - t0
                if mv is None and q > i and wout is not None:
                    prev = next((raw[p][4] for p in range(q - 1, i - 1, -1) if raw[p][0] <= t - 4 and raw[p][4] is not None), None)
                    if prev is not None and prev - wout >= TURN_CLOSE: mv = t - t0
                if df is None and len(inf) >= len(pl) + 1: df = t - t0
                if hp is None and f is not None and any(F[t].get(b) == f for b in st.players[rec["tm"]] if b not in pl0 and AL[b][t]): hp = t - t0
            t9 = raw[-1][0]
            if mv is None and stop == "off" and t9 < M.over and any(AL[a][t9] for a in raw[-1][1]): mv = t9 - t0          # its readings ended with a player of it alive, off their ground: it left
            end = f"not by its last reading ({m.f(t9 * 10)})"
            x["split_moving"] = mv; x["defenders"] = df; x["help"] = hp; x["monk_in_range"] = mk
            for k, v in (("split_moving", mv), ("defenders", df), ("help", hp), ("monk_in_range", mk)):
                if v is None: x[k + "_why"] = end
            out.append(x)
        i = j + 1
    return out


# ---- round 10, item 6: giving ground, the main team goes home (R-1169's grid row "Giving ground"; Fable Analysis 61's read, items 6 and 7, and its
# section 6.5; print P3, r10-p3; ENGINE_NOTES 57). Stored, with no label of chosen or driven; read by nothing (R-496).
GIVE_KINDS = ("front footies", "back footies", "front door", "back door", "pit", "base")    # a team's own ground (place_at kinds on its own side; a door is its whole area, R-384, R-1176)
GIVE_DEPTH = {"front footies": "footies", "back footies": "footies", "front door": "a door", "back door": "a door", "pit": "the pit", "base": "the base"}
GIVE_ORDER = ("footies", "a door", "the pit", "the base")
GIVE_MID = ("stand", "greater stand", "field")
GIVE_LOOK_S = 20        # own deaths, their deaths and kill attempts read from this long before the walk began (P3's 20 s)
GIVE_GAP_S = 3          # the stay on own ground goes on through gaps this long (P3)
GIVE_DEEP_S = 30        # how deep it went: read over this long from its arrival (P3)
GIVE_AFTER_S = 10       # how the stay ended: the main team's place within this long after it (P3)
GIVE_NOTE = ("one record per move of `Moments.ground` that is a main team's (group 'main') going back and that comes to rest on its own ground (footmen, "
             "a door, the pit, the base: `to_side` its own side, `to_kind` in GIVE_KINDS, `to_own_ground`), or whose main team is on its own ground within "
             "GIVE_LOOK_S of its end (`home_at`: the walk goes on past where ground() ends it); t0 the walk's start, t1 its end, as ground() reads them. "
             "The stay is read from `home_at` (t1 where it is not on its own ground then) while more than half of its living main team (R-335, `main_alive`) stands on its own ground, through gaps of "
             "GIVE_GAP_S; `stay_s` 0 when it is not there at t1. Deaths and kill attempts from GIVE_LOOK_S before t0 to t1. 'In casting range' is a living "
             "player of their main team within CAST_R of one of its own (`_reach`). Their split: a split record of `attempts` (not a lone 'other', not left "
             "behind) on its own ground at t1; `on_their_split_s`, the seconds from t0 to the stay's end in which a player of the walk stands within FIGHT_LINK "
             "of a player of their split on its own ground (a collapse lands on the split; a move home stays on its own ground); its own split: one under way at t0. Its runner away: a flag run of `tested.flag_runs` under way at t0 "
             "whose runner is not of the walk. No label of chosen or driven; nothing reads these (R-496).")


def giving_ground(M, attempts=None):
    """Round 10, item 6. Every time a main team gives ground to its own base, the fields of print P3 on the engine's own ground-back move. A field which
    cannot be read carries why (R-460)."""
    import tested
    from common import CAST_R, FIGHT_LINK
    st, m, T, over, AL, P = M.st, M.m, M.T, M.over, M.AL, M.P
    if M.hall is None: return {"not_read": "no hall", "moves": []}
    end_s = int(min(T, over))
    side = dict(st.side)
    role = lambda a: m.roles[a]
    pl = lambda a, u: M.place_at(a, u) if 0 <= u <= T and AL[a][u] and P[a][u] else None
    def on_own(a, u, tm):
        p = pl(a, u)
        return p is not None and p[1] == side.get(tm) and p[0] in GIVE_KINDS

    def cat(tm, u):                                          # where the living main team stands: own ground, the enemy's, the middle, mixed; None under two
        if not 0 <= u <= T: return None
        L = [a for a in M.main_alive(tm, u) if P[a][u]]
        if len(L) < 2: return None
        ps = [pl(a, u) for a in L]
        n_own = sum(1 for p in ps if p and p[0] in GIVE_KINDS and p[1] == side.get(tm))
        n_en = sum(1 for p in ps if p and p[0] in GIVE_KINDS and p[1] is not None and p[1] != side.get(tm))
        n_mid = sum(1 for p in ps if p and p[0] in GIVE_MID)
        return "own" if n_own * 2 > len(L) else "enemy" if n_en * 2 > len(L) else "mid" if n_mid * 2 > len(L) else "mixed"

    def in_range(tm, u):
        if not 0 <= u <= T: return False
        mine = [a for a in M.main_alive(tm, u) if P[a][u]]
        theirs = [e for e in M.main_alive(3 - tm, u) if P[e][u]]
        return any(M._reach(P[a][u], P[e][u]) < CAST_R for a in mine for e in theirs)

    splits = [x for x in M.attempts() if x["kind"] == "split" and x.get("solo") != "other" and not x.get("left_behind")]
    runs = tested.flag_runs(M)
    deaths = sorted((t, m.team(a), a) for a, ts in st.death_times.items() for t in ts if 0 <= t < over)
    out = []
    for g in M.ground():
        tm = g["tm"]
        if g["group"] != "main" or g["way"] != "back": continue
        t0, t1, ids = int(g["t0"]), int(g["t1"]), list(g["ids"])
        to_own = g["to_side"] == side.get(tm) and g["to_kind"] in GIVE_KINDS
        home = next((u for u in range(t1, min(t1 + GIVE_LOOK_S, end_s) + 1) if cat(tm, u) == "own"), None)     # it reaches its own ground at its arrival or within P3's 20 s after
        if not to_own and home is None: continue
        # the stay on its own ground from the second it is there
        u, gap, last = (home if home is not None else t1), 0, None
        while u <= end_s:
            if cat(tm, u) == "own": last, gap = u, 0
            else:
                gap += 1
                if gap > GIVE_GAP_S: break
            u += 1
        stay_end = last
        h0 = home if home is not None else t1
        stay_s = 0 if stay_end is None else stay_end - h0 + 1
        span = range(h0, (stay_end if stay_end is not None else h0) + 1)
        deep = [GIVE_DEPTH[pl(a, x)[0]] for x in range(h0, min(h0 + GIVE_DEEP_S, stay_end if stay_end is not None else h0) + 1)
                for a in M.main_alive(tm, x) if on_own(a, x, tm)]
        rng = [x for x in span if in_range(tm, x)] if stay_s else []
        best = run_ = 0
        for i, x in enumerate(rng):
            run_ = run_ + 1 if i and rng[i - 1] == x - 1 else 1; best = max(best, run_)
        # how the stay ended
        if stay_end is None: how = "not on its own ground at its arrival"
        elif stay_end >= end_s - 2: how = "to the end of the match"
        else:
            went = set(ids)
            dead = [a for a in went if any(h0 <= t <= stay_end + 2 for t in st.death_times.get(a, ()))]
            after = next((c for c in (cat(tm, x) for x in range(stay_end + 1, min(stay_end + GIVE_AFTER_S, end_s) + 1)) if c != "mixed"), "mixed")
            if len(went) >= 2 and len(dead) >= max(len(went) - 1, 1): how = "wiped"
            elif after in ("mid", "enemy"): how = "comes out"
            elif after is None: how = "main team down to one or none"
            elif after == "own": how = "a break of more than GIVE_GAP_S, then its own ground again"
            else: how = "leaves its own ground (mixed)"
        theirs_on = [x for x in splits if x["tm"] == 3 - tm and x["t_in"] <= t1 <= x["t1"]]
        their_split_ids = {a for x in theirs_on for a in x["ids"] if on_own(a, t1, tm)}
        with_split = sorted({role(a) for a in ids for e in their_split_ids if pl(a, t1) and P[e][t1] and M._reach(P[a][t1], P[e][t1]) < FIGHT_LINK})
        def on_split(u):                                     # a player of the walk within FIGHT_LINK of a player of their split standing on its own ground
            sp = {a for x_ in splits if x_["tm"] == 3 - tm and x_["t_in"] <= u <= x_["t1"] for a in x_["ids"] if on_own(a, u, tm)}
            return any(pl(a, u) and P[e][u] and M._reach(P[a][u], P[e][u]) < FIGHT_LINK for a in ids for e in sp)
        on_split_s = [u for u in range(t0, (stay_end if stay_end is not None else t1) + 1) if on_split(u)]
        x = {"t": g["t"], "t0": t0, "t1": t1, "tm": tm, "team": m.tag[tm], "from": g["from"], "to": g["to"], "dist": g["dist"],
             "n": g["n"], "who": [role(a) for a in ids], "pressed": g["pressed"], "followed": g["followed"],
             "to_own_ground": to_own, "home_at": home, "stay_s": stay_s, "stay_end": stay_end, "deepest": max(deep, key=GIVE_ORDER.index) if deep else None,
             "own_deaths_before": [[round(t, 1), role(a)] for t, k, a in deaths if k == tm and t0 - GIVE_LOOK_S <= t <= t1],
             "their_deaths_before": [[round(t, 1), role(a)] for t, k, a in deaths if k != tm and t0 - GIVE_LOOK_S <= t <= t1],
             "their_main_in_range_at_start": in_range(tm, t0), "their_main_in_range_at_arrival": in_range(tm, t1),
             "their_main_in_range_s": len(rng), "their_main_in_range_longest_s": best,
             "their_split_in_base": [[x_["t_in"], x_["t1"], len(x_["ids"])] for x_ in theirs_on],
             "their_players_in_base": len(M.in_base_of(tm, t1)), "with_their_split_at_arrival": with_split,
             "on_their_split_s": len(on_split_s), "on_their_split_from": on_split_s[0] if on_split_s else None,
             "own_split_out": [[x_["t0"], x_["t_in"], x_["t1"], len(x_["ids"])] for x_ in splits if x_["tm"] == tm and x_["t0"] <= t0 <= x_["t1"]],
             "to_base_res_s": round(st.next_res(t0) - t0),
             "runner_away": [role(r["runner"]) for r in runs if r["tm"] == tm and r["leave"] <= t0 <= (r["end"] if r["end"] is not None else over) and r["runner"] not in ids],
             "ends": how}
        if attempts is None: x["kill_attempts_why"] = "no kill attempts given (execution.attempts not read)"
        else:
            x["kill_attempts"] = [[a["t"], a["kind"], a["target"], bool(a["killed"]), a.get("id") in ids] for a in attempts
                                  if a.get("tm") == 3 - tm and t0 - GIVE_LOOK_S <= a["t"] <= t1]
        out.append(x)
    return {"note": GIVE_NOTE, "moves": out}
