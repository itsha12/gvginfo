"""The tested calls: the spots of Denning's hypotheses that hold, read on every match (Fable Analysis 16's round, R-1038).

Each reading adds facts to a record the engine already keeps; none makes a new kind of play and none moves a play.
At each spot it stores: the spot, which choice the team made, the direct result, and the tested hypothesis with its
verdict and size (`hyp`). A better call is named (`hyp["better"]`) only where his hypothesis held (R-1038, R-1008);
elsewhere the facts alone. No wording for the report is made here (R-1046; his word of 5 December).

The spots are the hypotheses kit's own definitions (the builders' scripts, one a reading), so that the engine gives
back each builder's pool: docs/ENGINE_NOTES.md section 46 names the script behind each and what differs.

  1 split_answers(M, plays)      the answer to a split, on the defender's first play of each split (H24, H25)
  3 res_chances(M, deaths)       a death at the main fight and the res, on each death of execution.deaths (key `resed`; H33)
  4 dp_reach(M, attempts, deaths) whom they spiked: heavier death penalty in reach, on each kill attempt (key `dp`; H2, H12)
  2 push_in(M, recs)             up from kills at the stand, by their base res, on the numbers record (key `push_in`; H34)
  5 run_again(M, plays)          our flag in with theirs on its way, on the flag play (key `run_again`; H29)
  6 help_cost(M, plays)          help for a pushed runner, on the flagger-pushed play (key `help`; H32)
  7 monks_low(M, plays)          a numbers edge with their monks low on energy, on the numbers play (key `their_monks`; H6)

In code: add(M, recs, plays, attempts, deaths) runs every reading in place (moments.match_records)."""
import collections
from common import monk_kind

W_SPLIT = 90                   # the split's results are read over 90 s from the fight's start (the kit, c3_split.py: the same window for every answer)
COLLAPSE_IN = 60               # a collapse, full collapse or added defender within 60 s of the first answer counts as "then collapsed on" (c3_split.py)
MAIN_CALLS = ("no answer", "one defender", "a player down", "mirror", "add one", "collapse", "full collapse")
COLLAPSE_CALLS = ("collapse", "full collapse", "add one")
PIT = ("knight", "archer", "bodyguard")


def _snare(m, a, _c={}):
    k = (id(m), a)
    if k not in _c:
        import buildfeat
        _c[k] = buildfeat.player_flags(m, a).get("snare", 0) > 0
    return _c[k]


def _ids(m, tm, roles):
    """The players of team tm named by role (a play's `who`), the first of each name, as the kit reads them."""
    by = collections.defaultdict(list)
    for a in sorted(m.PL):
        if m.team(a) == tm: by[m.roles[a]].append(a)
    return [by[r][0] for r in roles if by.get(r)]


# ---- 1. the answer to a split (H24, H25; grid "Splits and their answer", the defender's side)

H24 = {"id": "H24", "verdict": "leans", "words": "against a split of two or three, nobody or the 8 Monk alone loses more pit NPCs than as many as came",
       "size": {"2": {"nobody": 0.48, "8 monk alone": 0.44}, "3": {"nobody": 1.03, "8 monk alone": 0.62}}, "unit": "pit NPCs lost in 90 s, against the matched answer",
       "source": "docs/opus/hypotheses-3.md H24"}
H25 = {"id": "H25", "verdict": "holds", "words": "a lone attacker in the base is collapsed on with a snare and held one against one without",
       "size": {"with a snare": {"attacker dead": 0.21}, "without a snare": {"pit NPCs lost": -0.24}}, "unit": "collapse less holds alone, in 90 s",
       "source": "docs/opus/hypotheses-3.md H25"}


def _went(call, k, monks, monk8):
    """Who went, in H24's words (c3_split.answer24's first part)."""
    if call in ("no answer", "collapse", "full collapse"): return {"no answer": "nobody", "collapse": "collapse from main", "full collapse": "full collapse"}[call]
    if call == "one defender": return ("8 monk alone" if monk8 else "another monk alone") if monks >= 1 else "one, not a monk"
    if call == "a player down": return "fewer than they sent (2+)"
    if call == "mirror":
        if k == 2: return "two, with a monk" if monks >= 1 else "two, no monk"
        return "as many as they sent"
    if call == "add one": return "more than they sent"
    raise ValueError(f"split answer: unknown call {call!r}")                      # R-460: a call the reading cannot place fails loudly


def split_answers(M, plays):
    """On the defender's first play of each split (the first answer, jobs.split_plays): who went against how many came, the 8 Monk among
    them, a snare among them, a collapse within 60 s and who held a lone attacker; the 90 s result; and H24/H25 where they speak."""
    m, st = M.m, M.st
    over = M.over
    G = collections.defaultdict(list)
    for p in plays:
        if p["play"] == "split" and isinstance(p.get("split"), dict): G[(p["split"]["id"], p["split"]["tm"])].append(p)
    dts = sorted((td, a, m.team(a)) for a in m.PL for td in st.death_times.get(a, ()) if td < over)
    npcs = M._npc_deaths()
    for (sid, atm), ps in G.items():
        foe = 3 - atm
        mains = sorted([p for p in ps if p["side"] == "defender" and not p.get("change") and p.get("call") in MAIN_CALLS], key=lambda p: p["t0"])
        if not mains: continue
        a = mains[0]; p0 = a["t0"]; k, n = a["size"], a["defenders"]
        att = [p for p in ps if p["side"] == "attacker" and not p.get("change") and p["t0"] == p0]
        split_ids = _ids(m, atm, att[0]["who"]) if att else []
        def_ids = _ids(m, foe, a["who"])
        coll = [p for p in ps if p["side"] == "defender" and p0 <= p["t0"] <= p0 + COLLAPSE_IN and p.get("call") in COLLAPSE_CALLS]
        coll_ids = sorted({x for p in coll for x in _ids(m, foe, p["who"])} - set(def_ids))
        inw = lambda t: p0 <= t < p0 + W_SPLIT
        own_dead = [x for t, x, tm in dts if tm == foe and inw(t)]
        defenders = set(def_ids) | set(coll_ids)
        monks = a.get("defending_monks", sum(1 for x in def_ids if monk_kind(m, x) == "backline"))
        monk8 = any("8 Monk" in r for r in a["who"])
        went = _went(a["call"], k, monks, monk8)
        if coll and a["call"] not in COLLAPSE_CALLS + ("no answer",): went += ", then collapsed on"
        def_snare = any(_snare(m, x) for x in def_ids); coll_snare = any(_snare(m, x) for x in coll_ids)
        rec = {"sent": k, "came": n, "went": went, "first_call": a["call"], "who": list(a["who"]), "monks": monks, "monk8": monk8,
               "monk8_backline": any(m.roles[x].endswith("8 Monk") and monk_kind(m, x) == "backline" for x in def_ids),
               "snare": def_snare, "collapse_60": bool(coll), "collapsers": [m.roles[x] for x in coll_ids], "collapse_snare": coll_snare,
               "left_s": round(over - p0, 1),
               "after_90": {"pit_lost": sum(1 for t, tm, kd in npcs if tm == foe and kd in PIT and inw(t)),
                            "npcs_lost": sum(1 for t, tm, kd in npcs if tm == foe and inw(t)),
                            "defenders_dead": sum(1 for x in own_dead if x in defenders), "main_dead": sum(1 for x in own_dead if x not in defenders),
                            "split_dead": sum(1 for t, x, tm in dts if tm == atm and inw(t) and x in split_ids),
                            "kills": sum(1 for t, x, tm in dts if tm == atm and inw(t))}}
        rec["after_90"]["attacker_dead"] = int(rec["after_90"]["split_dead"] > 0)
        hyp = []
        if k == 1:                                                         # H25: a lone attacker
            lone = "collapse" if coll else "holds alone" if a["call"] == "mirror" else "nobody" if a["call"] == "no answer" else "other"
            rec["lone"] = lone
            rec["held_by"] = ([m.roles[x] for x in def_ids] if lone == "holds alone" else [])
            snare = def_snare or (coll_snare if lone == "collapse" else False)
            if lone in ("collapse", "holds alone"):
                better = "collapse" if snare else "holds alone"
                hyp.append(dict(H25, case="with a snare" if snare else "without a snare", better=better, matched=lone == better))
        elif k in (2, 3) and went in ("nobody", "8 monk alone", "two, with a monk", "as many as they sent"):
            base = "two, with a monk" if k == 2 else "as many as they sent"
            hyp.append(dict(H24, case=f"split of {k}", better=base, matched=went == base))   # a lean: the call is named as a lean (spec A1)
        rec["hyp"] = hyp
        a["tested_call"] = dict(rec, reading="the answer to a split", split_id=sid)
    return plays


# ---- 3. resing a dead player in the fight, by the base res clock (H33; grid "What became of a death", execution's record of each death)

RES_SPOT_MIN = 20              # the spot: 20 s or more to his base res (c4_h33.py)
RES_NOW_S = 20                 # resed now = a res cast on him by a team mate begun within 20 s of his death (c4_h33.py)
UP_LAG_S = 9                   # the track shows him dead within this long of the death record (C4's corrected stand-up second, c4_up_ex.py)
H33 = {"id": "H33", "verdict": "holds", "words": "a player who is not a backline monk is resed in the fight when the base res is over 60 s off",
       "size": {"over 60 s, not a backline monk": {"kills in 60 s": 0.21}, "20 to 60 s": "no gain and no cost", "a backline monk": "nothing shown"},
       "unit": "resed within 20 s less no res before the base res, from the death", "source": "docs/opus/hypotheses-4.md H33"}


def _up(st, a, td, over):
    """C4's corrected second he stands again (c4_up_ex.py, c4_res_ex.py): the first alive second after the track first shows him dead within
    UP_LAG_S of the death record, up to the base res after it plus 30 s; None where he is never seen up."""
    dead = next((u for u in range(int(td), int(td) + UP_LAG_S) if not st.alive(a, u)), None)
    if dead is None: return None
    return next((u for u in range(dead, int(min(over, st.next_res(td + 3) + 30)) + 1) if st.alive(a, u)), None)


def _res_casts(M):
    """Every res cast begun on a party member: (start s, caster, target, skill, finished, interrupted, cancelled) from the raw record."""
    import features
    m = M.m
    RES = set(features.RES_RECHARGE) | {features.RES_SIGNET}
    by = {a: [] for a in m.PL}
    for e in m.o["ev"]:
        if e[2] in by and e[1] in ("cs", "cf", "cx", "ir"): by[e[2]].append(e)
    out = []
    for a, L in by.items():
        for i, e in enumerate(L):
            if e[1] != "cs" or e[4] not in RES or e[3] is None: continue
            nx = next((x for x in L[i + 1:] if x[0] - e[0] <= 100 and x[1] != "cs"), None)
            out.append((e[0] / 10, a, e[3], e[4], bool(nx and nx[1] == "cf"), bool(nx and nx[1] == "ir"), bool(nx and nx[1] == "cx")))
    return out


def res_facts(M):
    """{(player, death second): facts} for every death before the match is over: at the main fight or not, a res ready on a living team mate,
    seconds to the base res, the res casts begun on him before it, when he stood again, the call and the 60 s after (c4_res_ex.py, c4_h33.py)."""
    import features
    m, st, over = M.m, M.st, M.over
    casts = _res_casts(M)
    dts = {tm: sorted(td for a in st.players[tm] for td in st.death_times.get(a, ()) if td < over) for tm in st.teams}
    out = {}
    for tm in st.teams:
        for a in st.players[tm]:
            for td in [x for x in st.death_times.get(a, ()) if x < over]:
                nr = float(st.next_res(td)); up = _up(st, a, td, over)
                ready = [b for b in st.players[tm] if b != a and st.alive(b, td) and features._res_ready(M.sb, b, td)]
                cs = sorted((c for c in casts if c[2] == a and td < c[0] < min(nr, up + 1 if up else nr) + 1 and m.team(c[1]) == tm), key=lambda c: c[0])
                main = M.MAIN[tm][int(td)] if int(td) < len(M.MAIN[tm]) else set()
                first = cs[0][0] - td if cs else None
                call = "resed within 20 s" if first is not None and first <= RES_NOW_S else "no res" if first is None else "first res after 20 s"
                if up is not None and up - td < 3: call = "up within 3 s"
                elif call == "no res" and up is not None and up < nr - 1: call = "up before the base res, no res cast read"
                back = up is not None and up < nr - 1
                f = {"in_main": a in (main or ()), "res_in": round(nr - td, 1), "ready": [m.roles[b] for b in ready], "monk": monk_kind(m, a),
                     "spot": bool(a in (main or ()) and ready and nr - td >= RES_SPOT_MIN), "call": call, "first_res_s": None if first is None else round(first, 1),
                     "res_casts": [{"t": round(c[0], 1), "by": m.roles[c[1]], "finished": c[4], "interrupted": c[5], "cancelled": c[6]} for c in cs],
                     "up": up, "back_before_res": bool(back), "down_s": round((min(up, nr) if up is not None else nr) - td, 1),
                     "own_deaths_60": sum(1 for x in dts[tm] if td + 0.5 <= x < td + 60), "kills_60": sum(1 for x in dts[3 - tm] if td <= x < td + 60),
                     "band": "under 20 s" if nr - td < 20 else "20 to 40 s" if nr - td < 40 else "40 to 60 s" if nr - td < 60 else "over 60 s",
                     "left_s": round(over - td, 1)}
                hyp = []
                if f["spot"] and call in ("resed within 20 s", "no res"):
                    over60, bm = nr - td >= 60, f["monk"] == "backline"
                    case = "a backline monk" if bm else "over 60 s, not a backline monk" if over60 else "20 to 60 s"
                    h = dict(H33, case=case)
                    if case == "over 60 s, not a backline monk": h.update(better="resed within 20 s", matched=call == "resed within 20 s")
                    hyp.append(h)
                f["hyp"] = hyp
                out[(a, round(td, 1))] = f
    return out


def res_chances(M, deaths):
    """Reading 3 on execution.deaths: each death record gets its res facts (`tested_call`). A death of the spot that has no record fails loudly (R-460)."""
    F = res_facts(M)
    idx = {(d["id"], d["t"]): d for d in deaths}
    for (a, td), f in F.items():
        d = idx.get((a, td)) or next((x for x in deaths if x["id"] == a and abs(x["t"] - td) <= 0.15), None)
        if d is None:
            if f["spot"]: raise ValueError(f"res reading: a death at the main fight with a res ready ({M.m.roles[a]} at {td}) has no death record")
            continue
        d["tested_call"] = dict(f, reading="a death at the main fight and the res")
    return deaths


# ---- 2. up from kills at the stand: the push in for their NPCs, by their base res (H34, his line D5a; the numbers record "up|kills")

STAND_PLACES = ("the flag stand", "the greater stand area")
H34 = {"id": "H34", "verdict": "holds", "words": "up from kills at the stand, a push into their base reaches almost none of their NPCs with their base res under "
       "30 s off (his line D5a); from 30 s off it reaches about three quarters of an NPC more, over 60 s about one and a half, and costs our own flag",
       "size": {"under 30 s": {"their NPCs before the res": 0.14}, "30 to 60 s": {"their NPCs before the res": 0.74}, "over 60 s": {"their NPCs before the res": 1.39},
                "cost": {"our flag in within 90 s, points": -25}},
       "unit": "pushes in less holds the stand, up to their next base res", "source": "docs/opus/hypotheses-4.md H34"}
PUSH_CALLS = {"push in": "pushes in", "stay": "holds the stand", "push up": "pushes up"}


def push_in(M, recs):
    """On each numbers record "up on numbers in the main fight, from kills" at the flag stand or the greater stand area (c4_h34.py, c4_h34b.py): the
    seconds to their base res in his bands, the record's own call (read 20 s in, R-556) and their NPCs, kills and own deaths up to that res."""
    st, over = M.st, M.over
    npcs = M._npc_deaths()
    dts = {tm: sorted(td for a in st.players[tm] for td in st.death_times.get(a, ()) if td < over) for tm in st.teams}
    for x in recs:
        sc = x.get("scenario") or {}
        if sc.get("key") != "up|kills" or (sc.get("parts") or {}).get("place") not in STAND_PLACES: continue
        tm, t = x["tm"], x["t"]
        k = x["call"]["key"]
        nr = float(st.next_res(t)); ri = nr - t
        rec = {"reading": "up from kills at the stand", "place": sc["parts"]["place"], "numbers": sc["parts"].get("numbers"),
               "call": PUSH_CALLS.get(k, "other: " + k), "res_in": round(ri, 1),
               "band": "under 30 s" if ri < 30 else "30 to 60 s" if ri < 60 else "over 60 s", "res_after_end": nr > over, "left_s": round(over - t, 1)}
        if nr <= over:
            their = [(u, kd) for u, k_, kd in npcs if k_ == 3 - tm and t < u <= nr]
            rec["before_res"] = {"their_npcs": sum(1 for u, kd in their if kd != "guild_lord"), "their_pit": sum(1 for u, kd in their if kd in PIT),
                                 "their_lord": any(kd == "guild_lord" for u, kd in their),
                                 "kills": sum(1 for z in dts[3 - tm] if t <= z < nr), "own_deaths": sum(1 for z in dts[tm] if t <= z < nr)}
        hyp = []
        if rec["call"] in ("pushes in", "holds the stand") and not rec["res_after_end"]:
            better = "holds the stand" if ri < 30 else "pushes in"
            hyp.append(dict(H34, case=rec["band"], better=better, matched=rec["call"] == better))
        rec["hyp"] = hyp
        x["tested_call"] = rec
    return recs


# ---- 5. our flag just in, theirs on its way: run again (H29; grid "Flag runs: their run, run again", the flag play)

AGAIN_S, STAYS_S = 15, 45      # runs again at once: our next runner leaves within 15 s of our cap; stays: none within 45 s (c4_h29.py)
OPENING_S = 120                # caps before 2:00 are the opening's and kept apart (c4_h29.py)
H29 = {"id": "H29", "verdict": "holds", "words": "after our cap with their flag on its way, run again at once: staying loses about a quarter of a player more "
       "in the minute and the kills it is meant to buy do not show", "size": {"own deaths in 60 s": -0.27, "kills in 60 s": -0.16, "their boosts in 180 s": -0.20},
       "unit": "runs again at once less stays, from our cap", "source": "docs/opus/hypotheses-4.md H29"}


def flag_runs(M):
    """Every flag life at the second its carrier leaves his base (h4_ex.py): the first second a serious carrier stands outside his own pit and base
    and SPAWN_R or more from his spawn. [{tm, start, leave, runner, end, how, runner_deaths}] by leave."""
    import moments
    from state import d
    st, over = M.st, M.over
    out = []
    for L in M.flag_lives():
        tm = L["team"]
        ser = [c for c in L["carries"] if c[0] in L.get("serious", {c[0] for c in L["carries"]})]
        leave = None
        for a, s, e in ser:
            for t in range(int(s), min(int(e if e is not None else over), int(over)) + 1):
                if M.zone(a, t) not in moments.HOME and t < len(M.P[a]) and M.P[a][t] and d(M.P[a][t], M.spawn[tm]) >= moments.SPAWN_R:
                    leave = (a, t); break
            if leave: break
        if not leave or leave[1] >= over: continue
        a, t = leave
        out.append({"tm": tm, "start": L["start"], "leave": t, "runner": a, "end": L["end"], "how": L["how"],
                    "runner_deaths": [x for x in st.death_times.get(a, ()) if t <= x < over]})
    return sorted(out, key=lambda r: r["leave"])


def _boost_ticks(caps, over, every):
    B = {1: [], 2: []}
    for i, (ct, who) in enumerate(caps):
        end = caps[i + 1][0] if i + 1 < len(caps) else over
        B[who] += [ct + every * k for k in range(1, int((end - ct) // every) + 1)]
    return B


def run_again(M, plays):
    """At each cap of ours while a run of theirs is out (c4_h29.py): seconds from our cap to our next runner leaving, their flag's seconds from in,
    and the result (our next cap before their boost, their flag in, their runner dead, kills and own deaths in 60 s, boosts in 180 s). Stored on our
    flag play against that run of theirs (the play whose clock holds their run), else the play that tells the pair, else the opening's play; a cap
    no play tells is returned (the match's `tested_unplaced`, counted on the run's output, R-460)."""
    import bisect
    from common import BOOST_EVERY
    st, over, m = M.st, M.over, M.m
    R = flag_runs(M)
    caps = sorted((r["end"], r["tm"]) for r in R if r["how"] == "captured" and r["end"] is not None)
    B = _boost_ticks(caps, over, BOOST_EVERY)
    dts = {tm: sorted(td for a in st.players[tm] for td in st.death_times.get(a, ()) if td < over) for tm in st.teams}
    first_after = lambda ts, t: (lambda i: ts[i] if i < len(ts) else None)(bisect.bisect_right(ts, t))
    fl = [p for p in plays if p["play"] == "flag" and isinstance(p.get("clock"), dict)]
    unplaced = []
    for r in R:
        if r["how"] != "captured" or r["end"] is None: continue
        T, c = r["tm"], r["end"]
        theirs = [q for q in R if q["tm"] == 3 - T and q["leave"] < c and (q["end"] is None or q["end"] > c)]
        if not theirs: continue
        q = min(theirs, key=lambda x: x["leave"])
        nxt = min((x["leave"] for x in R if x["tm"] == T and x["leave"] > c - 1), default=None)
        gap = None if nxt is None else nxt - c
        call = "runs again at once" if gap is not None and gap <= AGAIN_S else "stays" if gap is None or gap > STAYS_S else "15 to 45 s"
        own_next = first_after([x for x, h in caps if h == T], c + 0.5)
        their_boost = first_after(B[3 - T], c)
        qend = q["end"] if q["end"] is not None else over
        rec = {"cap": round(c, 1), "next_run_s": None if gap is None else round(gap, 1), "call": call, "their_runner": m.roles[q["runner"]],
               "their_left": round(q["leave"], 1), "their_in_s": round(qend - c, 1), "opening": c < OPENING_S, "left_s": round(over - c, 1),
               "after": {"ours_before_their_boost": bool(own_next is not None and (their_boost is None or own_next < their_boost) and own_next <= over),
                         "their_flag_in": q["how"] == "captured", "their_runner_dead": any(q["leave"] <= z <= qend + 1 for z in q["runner_deaths"]),
                         "kills_60": sum(1 for z in dts[3 - T] if c <= z < c + 60), "own_deaths_60": sum(1 for z in dts[T] if c <= z < c + 60),
                         "own_boosts_180": sum(1 for z in B[T] if c <= z < c + 180), "their_boosts_180": sum(1 for z in B[3 - T] if c <= z < c + 180)}}
        hyp = []
        if not rec["opening"] and call in ("runs again at once", "stays"):
            hyp.append(dict(H29, better="runs again at once", matched=call == "runs again at once"))
        rec["hyp"] = hyp
        # Where it is stored: our flag play against their run (its clock holds their run); where the pair of runs is told once from their side
        # (our runner set off first: R-521, every run told once), their play against our run, whose clock ends at this cap. `tm` on the stored
        # row says whose call it is
        cover = lambda p, end: p["clock"]["their_off"] <= c <= p["clock"]["their_end"] + 2
        home = [p for p in fl if p["tm"] == T and cover(p, qend)] or [p for p in fl if p["tm"] == T and p["t0"] - 2 <= c <= p["t1"] + 2] \
            or [p for p in fl if p["tm"] == 3 - T and cover(p, c)] or [p for p in fl if p["t0"] - 2 <= c <= p["t1"] + 2]
        rec.update(tm=T, team=m.tag[T])
        if not home and rec["opening"]: home = [p for p in plays if p["play"] == "opening" and p["tm"] == T]     # the first flags are the opening's play (R-479, R-520)
        if not home:                          # a pair of runs no flag play tells (their run under 10 s, a team held in its base, runs merged): said, never dropped (R-460)
            unplaced.append(dict(rec, reading="our flag in, theirs on its way", why="no flag play tells this pair of runs")); continue
        p = min(home, key=lambda p: (p["tm"] != T, abs(p["clock"]["their_end"] - (qend if p["tm"] == T else c)) if isinstance(p.get("clock"), dict) else 0))
        p.setdefault("tested_call", {"reading": "our flag in, theirs on its way", "caps": []})["caps"].append(rec)
    return unplaced


# ---- 6. help for a pushed runner (H32; grid "The runner pushed", the flagger-pushed play)

HELP_AFTER_S = 20              # the push and 20 s after it (c4_h32.py)
H32 = {"id": "H32", "verdict": "holds", "words": "a pushed runner is helped by one or two: the runner dies 7 points less often and the flag gets in 8 points more "
       "often, for 0.06 helpers dead; three or more lose a third of a helper for no more flags",
       "size": {"help of one or two": {"runner dead, points": -7, "flag in, points": 8, "helpers dead": 0.06}, "help of three or more": {"helpers dead": 0.33}},
       "unit": "against no help, over the push and 20 s after", "source": "docs/opus/hypotheses-4.md H32"}


def help_cost(M, plays):
    """On each flagger-pushed play (c4_h32.py): the help sent (the play's `helped`), the pushers of the matching push play, and over the push and
    20 s after the runner's death, the flag, the helpers' deaths, the rest of the team's and the kills."""
    st, over, m = M.st, M.over, M.m
    pf = {(p["tm"], p["t0"]): p for p in plays if p["play"] == "push flagger"}
    for p in plays:
        if p["play"] != "flagger pushed": continue
        tm, t0, t1 = p["tm"], p["t0"], p["t1"]
        b = p["beside"]; hl = list(b.get("helped") or [])
        q = pf.get((3 - tm, t0))
        hid = set(_ids(m, tm, hl)); rid_ = set(_ids(m, tm, p["who"][:1]))
        dd = [(td, a) for a in st.players[tm] for td in st.death_times.get(a, ()) if t0 <= td <= t1 + HELP_AFTER_S and td < over]
        call = "no help" if not hl else "help of one or two" if len(hl) <= 2 else "help of three or more"
        rec = {"reading": "help for a pushed runner", "call": call, "helpers": hl, "runner": p["who"][0], "pushers": q["pushers"] if q else None,
               "helpers_monk": any(monk_kind(m, a) == "backline" for a in hid), "left_s": round(over - t0, 1),
               "after": {"runner_dead": bool(b.get("carrier_died")), "flag_in": b.get("flag") == "captured", "flag_returned": b.get("flag") == "returned",
                         "against_usual": b.get("against_usual"), "helpers_dead": sum(1 for td, a in dd if a in hid),
                         "rest_dead": sum(1 for td, a in dd if a not in hid | rid_),
                         "kills": sum(1 for a in st.players[3 - tm] for td in st.death_times.get(a, ()) if t0 <= td < t1 + HELP_AFTER_S and td < over)}}
        rec["hyp"] = [dict(H32, better="help of one or two", matched=call == "help of one or two")] if q is not None else []
        p["tested_call"] = rec
    return plays


# ---- 7. a numbers edge with their monks low on energy (H6, on C7's reliable reading; the numbers play, side up)

EN_BACK_S = 15                 # the reading: the last gvg.report sample in the 15 s before the edge is told ...
EN_AFTER_CAST_S = 3            # ... that lies within 3 s after a cast of the monk's own (C7's rule, docs/opus/energy-check-1.md; c7_h6r.py)
EN_DENIAL_S = 20               # beside it: an enemy energy denial on him in the 20 s before (c7_h6r.py's variant)
SINGLE_HIGH_OVER = 10          # R-1044's figure: the figure on the set he holds, plus what the double high scale holds over it less 10 (c1_h6b.py)
H6 = {"id": "H6", "verdict": "holds", "words": "a numbers edge gives about a third to a half of a kill more in 60 s when their monks are pressed",
      "size": {"R-1044's figure": {"low": "under 40.6", "high": "over 50.0", "kills in 60 s": 0.46}, "shown": {"low": "under 14.0", "high": "over 22.2", "kills in 60 s": 0.31}},
      "unit": "their monks' mean energy in the low third less the high third, the team up's kills in 60 s", "source": "docs/opus/energy-check-1.md; results c7_h6r"}
CUT_1044 = (40.6, 50.0)


def _own_casts(m, a):
    """A player's casts in seconds: every cs, and every ca that no earlier cs of the same skill claims within 6 s (an instant skill shows only its
    ca; c7.own_casts)."""
    cs = sorted((e[0], e[4]) for e in m.o["ev"] if e[2] == a and e[1] == "cs" and e[0] is not None and e[4] is not None)
    ca = sorted((e[0], e[4]) for e in m.o["ev"] if e[2] == a and e[1] == "ca" and e[0] is not None and e[4] is not None)
    used, out = set(), list(cs)
    for c in cs:
        for i, d_ in enumerate(ca):
            if i in used or d_[1] != c[1] or d_[0] < c[0]: continue
            if d_[0] - c[0] > 60: break
            used.add(i); break
    out += [d_ for i, d_ in enumerate(ca) if i not in used]
    return sorted(x[0] / 10 for x in out)


def monk_energy(M, a, t0, _c={}):
    """One monk's energy on C7's reliable reading at second t0: the last gvg.report sample in the 15 s before that lies within 3 s after a cast of
    his own; (shown, R-1044's figure, sample second) or None where there is no such sample."""
    import bisect
    m = M.m; E = m.energy()
    k = (id(m), a)
    if k not in _c: _c[k] = _own_casts(m, a)
    ct = _c[k]
    i = int((t0 - E.start) // E.step)
    while i >= 0 and E.start + i * E.step >= t0 - EN_BACK_S:
        ts = E.start + i * E.step
        j = bisect.bisect_right(ct, ts) - 1
        if j >= 0 and ts - ct[j] <= EN_AFTER_CAST_S:
            r = E.at(a, ts + 0.01)
            if r is not None and r.get("mid") is not None:
                sh = round((r["shown"][0] + r["shown"][1]) / 2, 1)
                return sh, sh + max(r["mid"] - sh - SINGLE_HIGH_OVER, 0), ts
        i -= 1
    return None


def monks_low(M, plays):
    """On each numbers play of the team up (not after a wipe; c7_h6r.py): their backline monks in the fight (energy.record's reading of who), each
    one's energy on the reliable reading, the mean, the seconds since the edge arose, and kills and own deaths in 60 s."""
    import energy
    m, st, over, T = M.m, M.st, M.over, M.T
    E = m.energy()
    dts = {tm: sorted(td for a in st.players[tm] for td in st.death_times.get(a, ()) if td < over) for tm in st.teams}
    den = None
    for p in plays:
        if p["play"] != "numbers" or p.get("numbers_side") != "up" or p["side"] == "after a wipe": continue
        tm, t0 = p["tm"], p["t0"]
        rec = {"reading": "a numbers edge and their monks' energy", "energy_ok": bool(E.ok), "since_arose_s": None if not p.get("clock") else int(t0 - p["clock"]["arose"]),
               "edge": p.get("numbers"), "source": p.get("source"), "left_s": round(over - t0, 1),
               "after": {"kills_60": sum(1 for z in dts[3 - tm] if t0 <= z < t0 + 60), "own_deaths_60": sum(1 for z in dts[tm] if t0 <= z < t0 + 60)}}
        if E.ok:
            u = min(max(int(t0), 0), T)
            X = [a for a in M.main_team(tm, u) if M.AL[a][u]] or [a for a in st.players[tm] if M.AL[a][u]]
            Y, how = energy._fight(M, X, 3 - tm, u)
            if den is None:
                try: den = energy.denial(m)
                except Exception: den = False
            mon = []
            for a in E.monks(Y):
                v = monk_energy(M, a, t0)
                dn = None if den is False else any(d_[2] == a and t0 - EN_DENIAL_S <= d_[0] <= t0 for d_ in den)
                mon.append({"who": m.roles[a], "shown": None if v is None else v[0], "energy": None if v is None else round(v[1], 1), "read_at": None if v is None else v[2], "denied_20": dn})
            got = [x for x in mon if x["energy"] is not None]
            rec.update(their_from=how, monks=mon, energy=round(sum(x["energy"] for x in got) / len(got), 1) if got else None,
                       shown=round(sum(x["shown"] for x in got) / len(got), 1) if got else None)
            if rec["energy"] is not None:
                band = "low" if rec["energy"] < CUT_1044[0] else "high" if rec["energy"] > CUT_1044[1] else "middle"
                rec["band"] = band
                rec["hyp"] = [dict(H6, case=f"their monks {band}")]                 # a reading of the edge's worth, not a call: no better call is named
        rec.setdefault("hyp", [])
        p["tested_call"] = rec
    return plays


def add(M, recs, plays, attempts=None, deaths=None):
    """Every reading of the round, in place, on the records the engine already keeps. Returns the spots no record tells (kept as the match's
    `tested_unplaced`: said, never dropped, R-460)."""
    split_answers(M, plays)
    if deaths is not None: res_chances(M, deaths)
    push_in(M, recs)
    unplaced = run_again(M, plays)
    help_cost(M, plays)
    monks_low(M, plays)
    return unplaced
