"""The tested calls: the spots of Denning's hypotheses that hold, read on every match (Fable Analysis 16's round, R-1038).

Each reading adds facts to a record the engine already keeps; none makes a new kind of play and none moves a play.
At each spot it stores: the spot, which choice the team made, the direct result, and the tested hypothesis with its
verdict and size (`hyp`). A better call is named (`hyp["better"]`) only where his hypothesis held (R-1038, R-1008);
elsewhere the facts alone. No wording for the report is made here (R-1046; his word of 5 December).

The spots are the hypotheses kit's own definitions (the builders' scripts, one a reading), so that the engine gives
back each builder's pool: docs/ENGINE_NOTES.md section 46 names the script behind each and what differs.

Every reading stores `tested_call` on its record (reading 4: `tested_dp`; reading 8: the match's `tested_after_cap`), each with `hyp`.
  1 split_answers(M, plays)       the answer to a split, on the defender's first play of each split (H24, H25)
  3 res_chances(M, deaths)        a death at the main fight and the res, on each death of execution.deaths (H33)
  4 dp_reach(M, attempts, deaths) whom they spiked: heavier death penalty in reach, on each kill attempt; the victim's, on each death (H2, H12)
  2 push_in(M, recs)              up from kills at the stand, by their base res, on the numbers record "up|kills" (H34)
  5 run_again(M, plays)           our flag in with theirs on its way, on the flag play (H29)
  6 help_cost(M, plays)           help for a pushed runner, on the flagger-pushed play (H32)
  7 monks_low(M, plays)           a numbers edge with their monks' energy, on the numbers play of the team up (H6)
  8 after_cap(M, attempts)        after their cap with no run of ours out, on the match's record `tested_after_cap` (H31)

Every reading also stores `results`: every direct result its window can see (R-1045's list, Fable Analysis 17's part 1: kills and own deaths,
flags in and boosts each way, NPCs taken and lost, the death penalty put on each side), over its window and at 60 s and 90 s; a window that
runs past the match's end is None, never nought (R-460).

Round 4's carried list (piece 6, R-1067; fa25-parallel.md "Piece 6"; ENGINE_NOTES 49), facts only, nothing reads them (R-496):
  every reading but 4 stores `flag_lead_after`: the scoreboard's flag lead of the reading's team at +120 and +240 s from its spot (C34's reading,
    c34_ex.py: `Scoreboard.at(t)[tag]["flag_lead"]`); None where that second is at or past the match's end;
  reading 8 is re-cut on C34b's bands (inside 10 s, 10 to 20, 20 to 30, 30 to 45, none by 45; c34b.py), with the seconds left on their boost clock at
    our cap, his three exceptions and "down at the cap" as flags, and `hyp` reading R-1057 with C34b's sizes; the old 15 s band stays beside it;
  reading 3 stores a res begun and a res landed apart (J10), whether the resed player lived 12 s (R-555), and free to choose as J8 read it;
  reading 5 the living players at home at our cap; reading 1 the defending team's players already at home at the split's arrival;
  reading 7 the stand's owner at the edge and the choice (a runner within 20 s; none in 60 s), as J9 read them.

In code: add(M, recs, plays, attempts, deaths) runs every reading in place (moments.match_records)."""
import collections


def _by_main_team():
    """`facts._by_main_team`: the main team of R-335 is read in place of the largest group only with the fights switch."""
    import facts
    return facts._by_main_team()
from common import monk_kind

W_SPLIT = 90                   # the split's results are read over 90 s from the fight's start (the kit, c3_split.py: the same window for every answer)
COLLAPSE_IN = 60               # a collapse, full collapse or added defender within 60 s of the first answer counts as "then collapsed on" (c3_split.py)
MAIN_CALLS = ("no answer", "one defender", "a player down", "mirror", "add one", "collapse", "full collapse")
COLLAPSE_CALLS = ("collapse", "full collapse", "add one")
PIT = ("knight", "archer", "bodyguard")


def _snare(m, a, _c={}):
    k = (m.o["meta"]["id"], a)      # the match's own id: id(m) can be a freed match's in the same worker (R-494)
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


LEAD_AFTER = (120, 240)        # the flag lead read at +120 and +240 s from a reading's spot (C34, J9; round 4's carried list, item 1)


def lead_after(M, tm, t):
    """The scoreboard's flag lead of team tm at +120 and +240 s from second t (c34_ex.py, j9_ex.py: `Scoreboard.at(u)[tag]["flag_lead"]`, never who holds
    the stand), keyed "120" and "240"; None where that second is at or past the match's end (R-460: never read past `Moments.over`)."""
    out = {}
    for dt in LEAD_AFTER:
        u = int(t) + dt
        out[str(dt)] = None if u >= M.over else M.sb.at(u)[M.m.tag[tm]]["flag_lead"]
    return out


# ---- every direct result a reading's window can see (Fable Analysis 17's part 1, R-1045's list), for every reading

class _Ctx:
    """What the direct results are read from, once a match: each team's deaths before the match is over (Moments cuts every death at or after the
    result's second), the pit NPCs killed (the record the split reading uses), the captures of the flag record (flag_runs: a capture with no player
    is not one, R-969) and the boosts they give (every BOOST_EVERY the stand is held), and the death penalty each death put on."""
    def __init__(self, M):
        from common import BOOST_EVERY
        st, over = M.st, M.over
        self.over = over
        self.dts = {tm: sorted((td, a) for a in st.players[tm] for td in st.death_times.get(a, ()) if td < over) for tm in st.teams}
        import facts
        rz = facts.resign_mark(M)["resigned"]                 # a resign's Lord is never read as a Lord taken (the second round's head 9a, mark B)
        self.npcs = [x for x in M._npc_deaths() if not (rz is not None and x[1] == rz and x[2] == "guild_lord")]
        self.runs = flag_runs(M)
        self.caps = sorted((r["end"], r["tm"]) for r in self.runs if r["how"] == "captured" and r["end"] is not None)
        self.B = _boost_ticks(self.caps, over, BOOST_EVERY)
        self.dp = {(a, td): max(0.0, float(st.morale(a, td - 0.5)) - float(st.morale(a, td + 2))) for tm in st.teams for td, a in self.dts[tm]}


def direct(C, tm, t, end):
    """Every direct result for team tm from second t to `end`, both teams counted (R-1045): kills and own deaths; flags in each way and whether our
    first is in before their next boost; boosts each way; NPCs taken and lost (pit, all but the Lord, the Lord); the death penalty put on each side,
    in points (15 a death, never past -60). A window that runs past the match's end is not read: None, never nought (R-460)."""
    if end > C.over + 1e-6: return None
    foe = 3 - tm
    k = [(td, a) for td, a in C.dts[foe] if t <= td < end]; o = [(td, a) for td, a in C.dts[tm] if t <= td < end]
    oc = [c for c, h in C.caps if h == tm and t < c <= end]; tc = [c for c, h in C.caps if h == foe and t < c <= end]
    nb = next((b for b in C.B[foe] if b > t), None)
    nl = lambda side: [kd for u, s, kd in C.npcs if s == side and t <= u < end]
    tn, on = nl(foe), nl(tm)
    return {"kills": len(k), "own_deaths": len(o), "our_flags_in": len(oc), "ours_before_their_boost": bool(oc and (nb is None or oc[0] < nb)),
            "their_flags_in": len(tc), "our_boosts": sum(1 for b in C.B[tm] if t <= b < end), "their_boosts": sum(1 for b in C.B[foe] if t <= b < end),
            "their_pit": sum(1 for x in tn if x in PIT), "their_npcs": sum(1 for x in tn if x != "guild_lord"), "their_lord": "guild_lord" in tn,
            "our_pit_lost": sum(1 for x in on if x in PIT), "our_npcs_lost": sum(1 for x in on if x != "guild_lord"), "our_lord": "guild_lord" in on,
            "dp_on_them": round(sum(C.dp[(td, a)[::-1]] for td, a in k)), "dp_on_us": round(sum(C.dp[(td, a)[::-1]] for td, a in o))}


def results(C, tm, t, windows, ends=None):
    """direct() over each window in seconds from t (keyed "60 s" ...) and over each named end (keyed by its name)."""
    out = {f"{w} s": direct(C, tm, t, t + w) for w in windows}
    for name, e in (ends or {}).items(): out[name] = None if e is None else direct(C, tm, t, e)
    return out


# ---- 1. the answer to a split (H24, H25; grid "Splits and their answer", the defender's side)

H24 = {"id": "H24", "verdict": "leans", "words": "against a split of two or three, nobody or the 8 Monk alone loses more pit NPCs than as many as came",
       "size": {"2": {"nobody": 0.48, "8 monk alone": 0.44}, "3": {"nobody": 1.03, "8 monk alone": 0.62}}, "unit": "pit NPCs lost in 90 s, against the matched answer",
       "source": "docs/opus/hypotheses-3.md H24"}
H25W = {"id": "H25 by who holds", "verdict": "leans", "words": "the 8 monk against another lone holder: pit NPCs the same, the main fight -0.2 players and "
        "+0.6 kills in 90 s; a trade", "size": {"the 8 monk alone, less one other player alone": {"pit NPCs lost": 0.0, "main fight own deaths": 0.2, "kills": 0.6}},
        "unit": "in 90 s, held alike on fight-state third and minute", "source": "docs/opus/hypotheses-5.md H25 by who holds"}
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


def _slots(M, _c={}):
    """{player: party slot 1-8} from gvg.report's record of the match (data/matches: party slots are not in the replays), by team and name."""
    import eventlayer
    m = M.m; rid = m.o["meta"]["id"]
    if rid not in _c:
        P = {(x.get("team"), x.get("n")): x.get("pos") for x in eventlayer._match_players(rid)}
        _c.clear(); _c[rid] = {a: P.get((m.team(a), m.A[a].get("n"))) for a in m.PL}
    return _c[rid]


def _home_at_arrival(M, tm, srec, def_ids):
    """Players of the defending team tm alive in their own base or pit (`Moments.zone` in HOME, as reading 8's `at_home`) at the split's arrival: the
    second the split record says it reached their base or pit (`reached`), else the second it crossed to their side (`crossed`); and which of the
    first answer's defenders were among them (round 4's carried list, item 4; J6's "free to choose")."""
    import moments
    if not srec: return {"not_read": "the play carries no split record (jobs.split_plays' `split`)"}
    t, how = (srec["reached"], "reached") if srec.get("reached") is not None else (srec.get("crossed"), "crossed")
    if t is None: return {"not_read": "the split record holds neither a reached nor a crossed second"}
    u = min(max(int(t), 0), M.T)
    if u >= M.over: return {"not_read": "the split's arrival is at or past the match's end"}
    home = [a for a in M.st.players[tm] if M.AL[a][u] and M.zone(a, u) in moments.HOME]
    return {"t": u, "arrival": how, "n": len(home), "who": [M.m.roles[a] for a in home], "defenders": [M.m.roles[a] for a in def_ids if a in home]}


def split_answers(M, plays, C=None):
    """On the defender's first play of each split (the first answer, jobs.split_plays): who went against how many came, the 8 Monk among
    them, a snare among them, a collapse within 60 s and who held a lone attacker; the 90 s result; and H24/H25 where they speak."""
    m, st = M.m, M.st
    over = M.over
    C = C or _Ctx(M); slot = _slots(M)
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
        monk8 = any("8 Monk" in r for r in a["who"])                    # the kit's role name: the test's key only (Fable Analysis 17, answer b)
        monk8_bar = any(slot.get(x) == 8 and monk_kind(m, x) == "backline" for x in def_ids)   # the fact kept: the slot-8 player, a backline monk by his bar (R-698)
        went = _went(a["call"], k, monks, monk8)
        if coll and a["call"] not in COLLAPSE_CALLS + ("no answer",): went += ", then collapsed on"
        def_snare = any(_snare(m, x) for x in def_ids); coll_snare = any(_snare(m, x) for x in coll_ids)
        went_bar = _went(a["call"], k, monks, monk8_bar) + (", then collapsed on" if went.endswith(", then collapsed on") else "")
        rec = {"sent": k, "came": n, "went": went, "went_by_bar": went_bar, "first_call": a["call"], "who": list(a["who"]), "monks": monks,
               "monk8": monk8_bar, "monk8_role": monk8, "slots": [slot.get(x) for x in def_ids],
               "snare": def_snare, "collapse_60": bool(coll), "collapsers": [m.roles[x] for x in coll_ids], "collapse_snare": coll_snare,
               "left_s": round(over - p0, 1),
               "after_90": {"pit_lost": sum(1 for t, tm, kd in npcs if tm == foe and kd in PIT and inw(t)),
                            "npcs_lost": sum(1 for t, tm, kd in npcs if tm == foe and inw(t)),
                            "defenders_dead": sum(1 for x in own_dead if x in defenders), "main_dead": sum(1 for x in own_dead if x not in defenders),
                            "split_dead": sum(1 for t, x, tm in dts if tm == atm and inw(t) and x in split_ids),
                            "kills": sum(1 for t, x, tm in dts if tm == atm and inw(t))}}
        rec["after_90"]["attacker_dead"] = int(rec["after_90"]["split_dead"] > 0)
        rec["results"] = results(C, foe, p0, (60, 90))
        rec["flag_lead_after"] = lead_after(M, foe, p0)
        rec["home_at_arrival"] = _home_at_arrival(M, foe, a.get("split"), def_ids)
        hyp = []
        if k == 1:                                                         # H25: a lone attacker
            lone = "collapse" if coll else "holds alone" if a["call"] == "mirror" else "nobody" if a["call"] == "no answer" else "other"
            rec["lone"] = lone
            rec["held_by"] = ([m.roles[x] for x in def_ids] if lone == "holds alone" else [])
            snare = def_snare or (coll_snare if lone == "collapse" else False)
            if lone in ("collapse", "holds alone"):
                better = "collapse" if snare else "holds alone"
                hyp.append(dict(H25, case="with a snare" if snare else "without a snare", better=better, matched=lone == better))
            if lone == "holds alone" and len(def_ids) == 1:                # who holds him: a trade, so no better call is named (R-1038)
                hyp.append(dict(H25W, case="the 8 monk alone" if monk8 else "one other player alone", by_bar=monk8_bar))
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


FREE_S = 20                    # free to choose a res: a ready holder in range at some second from the death to 20 s after (J8, fa23-set3-read.md B)
LIVED_S = 12                   # a res that lives 12 s (R-555)


def _free(M, a, td, ready):
    """Free to choose a res, as J8 read it (j8_ex.py, j8.py): a ready res holder (`features._res_ready` at the death) alive and within CAST_R of the
    body at some second from the death to FREE_S after. The body is where he lay at the death (else his last place in the 4 s before). {at_death,
    within_20, nearest_at_death, first_in_s}; not read where no place of the body is in the record."""
    from common import CAST_R
    from state import d
    T = M.T; u0 = min(int(td), T)
    body = M.P[a][u0] or next((M.P[a][u] for u in range(u0, max(u0 - 4, -1), -1) if M.P[a][u]), None)
    if body is None: return {"not_read": "no place of the body in the record at his death"}
    best0 = first = None
    for b in ready:
        for k in range(FREE_S + 1):
            u = min(u0 + k, T)
            if not M.st.alive(b, u0 + k) or not M.P[b][u]: continue
            ds = round(d(M.P[b][u], body))
            if k == 0: best0 = ds if best0 is None else min(best0, ds)
            if ds <= CAST_R and (first is None or k < first): first = k
    return {"at_death": best0 is not None and best0 <= CAST_R, "within_20": first is not None, "nearest_at_death": best0, "first_in_s": first}


def res_facts(M, C=None):
    """{(player, death second): facts} for every death before the match is over: at the main fight or not, a res ready on a living team mate,
    seconds to the base res, the res casts begun on him before it, when he stood again, the call and the 60 s after (c4_res_ex.py, c4_h33.py)."""
    import features
    m, st, over = M.m, M.st, M.over
    casts = _res_casts(M); C = C or _Ctx(M)
    dts = {tm: sorted(td for a in st.players[tm] for td in st.death_times.get(a, ()) if td < over) for tm in st.teams}
    out = {}
    for tm in st.teams:
        for a in st.players[tm]:
            for td in [x for x in st.death_times.get(a, ()) if x < over]:
                nr = float(st.next_res(td)); up = _up(st, a, td, over)
                ready = [b for b in st.players[tm] if b != a and st.alive(b, td) and features._res_ready(M.sb, b, td)]
                cs = sorted((c for c in casts if c[2] == a and td < c[0] < min(nr, up + 1 if up else nr) + 1 and m.team(c[1]) == tm), key=lambda c: c[0])
                if _by_main_team(): main = M.main_alive(tm, int(td)) if int(td) <= M.T else set()      # the main team of R-335, its living players (item 14c), with the fights switch
                else: main = M.MAIN[tm][int(td)] if int(td) < len(M.MAIN[tm]) else set()      # the largest group, as before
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
                     "left_s": round(over - td, 1), "results": results(C, tm, td, (60, 90)),
                     "res_begun_20": call == "resed within 20 s", "free": _free(M, a, td, ready), "flag_lead_after": lead_after(M, tm, td)}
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


def _landed(M, a, td, d):
    """A res landed, from the res record (J10: execution's `after`, kind "raised", and `raised` with the second its cast finished), apart from a res
    begun (`res_begun_20`); and whether the resed player then lived LIVED_S (R-555): no death of his in the LIVED_S after he was raised, None where
    the match ends inside them or he was not raised."""
    af = d.get("after") or {}
    if not af: return {"res_landed": {"not_read": "the death record holds no `after` (execution.death_after)"}}
    rs = d.get("raised") if af.get("kind") == "raised" else None
    if rs is None: return {"res_landed": False, "res_landed_s": None, "res_landed_20": False, "lived_12": None}
    at = rs["at"]
    lived = None if at + LIVED_S > M.over else not any(at < x <= at + LIVED_S for x in M.st.death_times.get(a, ()))
    return {"res_landed": True, "res_landed_s": rs["after"], "res_landed_20": rs["after"] <= RES_NOW_S, "lived_12": lived}


def res_chances(M, deaths, C=None):
    """Reading 3 on execution.deaths: each death record gets its res facts (`tested_call`). A death of the spot that has no record fails loudly (R-460)."""
    F = res_facts(M, C)
    idx = {(d["id"], d["t"]): d for d in deaths}
    for (a, td), f in F.items():
        d = idx.get((a, td)) or next((x for x in deaths if x["id"] == a and abs(x["t"] - td) <= 0.15), None)
        if d is None:
            if f["spot"]: raise ValueError(f"res reading: a death at the main fight with a res ready ({M.m.roles[a]} at {td}) has no death record")
            continue
        d["tested_call"] = dict(f, reading="a death at the main fight and the res", **_landed(M, a, td, d))
    return deaths


# ---- 2. up from kills at the stand: the push in for their NPCs, by their base res (H34, his line D5a; the numbers record "up|kills")

STAND_PLACES = ("the flag stand", "the greater stand area")
H34 = {"id": "H34", "verdict": "holds", "words": "up from kills at the stand, a push into their base reaches almost none of their NPCs with their base res under "
       "30 s off (his line D5a); from 30 s off it reaches about three quarters of an NPC more, over 60 s about one and a half, and costs our own flag",
       "size": {"under 30 s": {"their NPCs before the res": 0.14}, "30 to 60 s": {"their NPCs before the res": 0.74}, "over 60 s": {"their NPCs before the res": 1.39},
                "cost": {"our flag in within 90 s, points": -25}},
       "unit": "pushes in less holds the stand, up to their next base res", "source": "docs/opus/hypotheses-4.md H34"}
PUSH_CALLS = {"push in": "pushes in", "stay": "holds the stand", "push up": "pushes up"}


def push_in(M, recs, C=None):
    """On each numbers record "up on numbers in the main fight, from kills" at the flag stand or the greater stand area (c4_h34.py, c4_h34b.py): the
    seconds to their base res in his bands, the record's own call (read 20 s in, R-556) and their NPCs, kills and own deaths up to that res."""
    st, over = M.st, M.over
    npcs = M._npc_deaths(); C = C or _Ctx(M)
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
        rec["results"] = results(C, tm, t, (60, 90), {"to their res": nr})
        rec["flag_lead_after"] = lead_after(M, tm, t)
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
H29 = {"id": "H29", "verdict": "holds", "words": "after our cap with their flag on its way, run again at once: staying buys about a quarter of a kill in the "
       "minute and costs about half a player", "size": {"own deaths in 60 s": -0.27, "kills in 60 s": -0.16, "their boosts in 180 s": -0.20},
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


TALLY_BEFORE_S = 30            # T1's stop: the highest tally of ours (`Moments.lead_value`, R-408) in the 30 s before our cap, every 2 s (t1.py `lead_max`)
T1B = {"id": "T1 decision B", "verdict": "holds under 0.6; a trade from 0.6 to 1.3; too few at 1.3 or more",
       "words": "after our own cap with their run out, running again at once (a double run or within 10 s on the set-off clock) leaves us further ahead on flags "
                "two minutes later, with fewer boosts for them and fewer own deaths; staying buys kills and seconds with our main team bigger",
       "size": {"under 0.6": {"change in flag lead to +120, flags": 0.22, "their boosts in 240 s": -0.20, "own deaths in 60 s": -0.33, "kills in 60 s": -0.28, "our boosts in 240 s": -0.07},
                "0.6 to 1.3": {"change in flag lead to +120, flags": "+0.28 to +0.36 (leans)", "kills in 60 s": "-0.50 to -1.01", "our boosts in 240 s": "-0.23 to -0.34",
                               "their boosts in 240 s": "no difference", "own deaths in 60 s": "no difference", "reading": "a trade: no better call"},
                "1.3 or more": "too few (56 decisions)"},
       "unit": "runs again less stays (40 s or later), held alike on fight state, alive, minute and strength, outside his three exceptions, by the highest tally "
               "of ours in the 30 s before our cap", "source": "t1-power-running.md (T1) 3c"}


def _power(M, T, c, rows):
    """Reading 5 on T1's clock (t1.py, decision B): our next runner's set-off from our cap (the engine's flag row after the cap, `off`, R-548; the
    row's own mark of a double run first), banded double run / within 10 s / 10 to 20 / 20 to 40 / 40 to 90 / nobody by 90; and `tally_before`,
    the highest tally of ours in the 30 s before our cap, with its band (under 0.6; 0.6 to 1.3; 1.3 or more)."""
    if c >= M.over: return {"power_not_read": "the cap is at or after the match's end (`Moments.over`): nothing is read past it (R-460)"}
    nf = min((f for f in rows if f["tm"] == T and f.get("pickup") is not None and f["pickup"] > c - 1), key=lambda f: f["pickup"], default=None)
    gap = None if nf is None else nf.get("off", nf["s0"]) - c
    band = ("double run" if nf is not None and nf.get("double") else "nobody by 90 s" if gap is None or gap > 90
            else "within 10 s" if gap <= 10 else "10 to 20 s" if gap <= 20 else "20 to 40 s" if gap <= 40 else "40 to 90 s")
    v = [M.lead_value(T, t) for t in range(max(int(c - TALLY_BEFORE_S), 0), int(c), 2)]
    v = [x for x in v if x is not None]
    tb = max(v) if v else None
    ex, _sp, _inz = _exceptions(M, T, c)
    return {"exceptions": ex, "clean": not any(ex.values()), "set_off_band": band, "set_off_s": None if gap is None else round(gap, 1), "tally_before": tb,
            "tally_band": None if tb is None else "under 0.6" if tb < 0.6 else "0.6 to 1.3" if tb < 1.3 else "1.3 or more"}


def run_again(M, plays, C=None):
    """At each cap of ours while a run of theirs is out (c4_h29.py): seconds from our cap to our next runner leaving, their flag's seconds from in,
    and the result (our next cap before their boost, their flag in, their runner dead, kills and own deaths in 60 s, boosts in 180 s). Stored on our
    flag play against that run of theirs (the play whose clock holds their run), else the play that tells the pair, else the opening's play; a cap
    no play tells is returned (the match's `tested_unplaced`, counted on the run's output, R-460)."""
    import bisect, moments
    from common import BOOST_EVERY
    st, over, m = M.st, M.over, M.m
    C = C or _Ctx(M)
    R, caps, B = C.runs, C.caps, C.B
    import jobs
    rows_ = jobs._flag_rows(M)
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
               "their_left": round(q["leave"], 1), "their_in_s": round(qend - c, 1), "opening": c < OPENING_S, "left_s": round(over - c, 1), "under_90_left": over - c < 90,
               "after": {"ours_before_their_boost": bool(own_next is not None and (their_boost is None or own_next < their_boost) and own_next <= over),
                         "their_flag_in": q["how"] == "captured", "their_runner_dead": any(q["leave"] <= z <= qend + 1 for z in q["runner_deaths"]),
                         "kills_60": sum(1 for z in dts[3 - T] if c <= z < c + 60), "own_deaths_60": sum(1 for z in dts[T] if c <= z < c + 60),
                         "own_boosts_180": sum(1 for z in B[T] if c <= z < c + 180), "their_boosts_180": sum(1 for z in B[3 - T] if c <= z < c + 180)},
               "results": results(C, T, c, (60, 90, 180)), "flag_lead_after": lead_after(M, T, c)}
        u_ = min(int(c), M.T); home_ = [a for a in st.players[T] if M.AL[a][u_] and M.zone(a, u_) in moments.HOME]
        rec["at_home"] = {"n": len(home_), "who": [m.roles[a] for a in home_]}     # living players at home at our cap (round 4's carried list, item 4)
        rec.update(_power(M, T, c, rows_))
        hyp = []
        if not rec["opening"] and call in ("runs again at once", "stays"):
            hyp.append(dict(H29, better="runs again at once", matched=call == "runs again at once"))
        if not rec["under_90_left"] and "power_not_read" not in rec:
            h = dict(T1B, case=rec["tally_band"], clock="set-off", set_off=rec["set_off_band"])
            if rec["tally_band"] == "under 0.6" and rec["clean"]:
                h.update(better="runs again (double run or within 10 s of our cap)", matched=rec["set_off_band"] in ("double run", "within 10 s"))
            hyp.append(h)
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


def help_cost(M, plays, C=None):
    """On each flagger-pushed play (c4_h32.py): the help sent (the play's `helped`), the pushers of the matching push play, and over the push and
    20 s after the runner's death, the flag, the helpers' deaths, the rest of the team's and the kills."""
    st, over, m = M.st, M.over, M.m
    C = C or _Ctx(M)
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
        rec["results"] = results(C, tm, t0, (60, 90), {"the push and 20 s": t1 + HELP_AFTER_S})
        rec["flag_lead_after"] = lead_after(M, tm, t0)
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
    k = (m.o["meta"]["id"], a)      # the match's own id: id(m) can be a freed match's in the same worker, whose casts it gave (R-494)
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


RUN_SOON_S, NO_RUN_S = 20, 60  # J9's choice at a numbers edge: a run of ours leaving within 20 s, against none in 60 s (j9.py)


def _edge_choice(M, C, tm, t0):
    """At a numbers edge of team tm (reading 7), as J9 read it (j9_ex.py, j9.py): the stand's owner at the edge ("ours", "theirs", "nobody";
    `GameState.stand_owner`) and how long held; each team's flag as the scoreboard has it (`Scoreboard.flag`: spawn, carried, dropped); and the
    choice on the flag runs (`flag_runs`): "a run already out", "runner within 20 s", "no run in 60 s", "runner at 20 to 60 s"."""
    st, m = M.st, M.m
    u = int(t0)
    own, since = st.stand_owner(u)
    runs = [q for q in C.runs if q["tm"] == tm]
    out_now = any(q["leave"] <= t0 and (q["end"] is None or q["end"] > t0) for q in runs)
    nxt = min((q["leave"] - t0 for q in runs if q["leave"] > t0), default=None)
    choice = ("a run already out" if out_now else "runner within 20 s" if nxt is not None and nxt <= RUN_SOON_S
              else "no run in 60 s" if nxt is None or nxt > NO_RUN_S else "runner at 20 to 60 s")
    return {"stand": "nobody" if own is None else "ours" if own == tm else "theirs", "stand_held_s": round(u - since, 1) if own else None,
            "flags": {"ours": M.sb.flag(tm, u)[0], "theirs": M.sb.flag(3 - tm, u)[0]}, "choice": choice,
            "next_run_s": None if nxt is None else round(nxt, 1), "choice_window_past_end": t0 + NO_RUN_S > M.over}


def monks_low(M, plays, C=None):
    """On each numbers play of the team up (not after a wipe; c7_h6r.py): their backline monks in the fight (energy.record's reading of who), each
    one's energy on the reliable reading, the mean, the seconds since the edge arose, and kills and own deaths in 60 s."""
    import energy
    m, st, over, T = M.m, M.st, M.over, M.T
    E = m.energy(); C = C or _Ctx(M)
    dts = {tm: sorted(td for a in st.players[tm] for td in st.death_times.get(a, ()) if td < over) for tm in st.teams}
    den = None
    for p in plays:
        if p["play"] != "numbers" or p.get("numbers_side") != "up" or p["side"] == "after a wipe": continue
        tm, t0 = p["tm"], p["t0"]
        rec = {"reading": "a numbers edge and their monks' energy", "energy_ok": bool(E.ok), "since_arose_s": None if not p.get("clock") else int(t0 - p["clock"]["arose"]),
               "edge": p.get("numbers"), "source": p.get("source"), "left_s": round(over - t0, 1),
               "after": {"kills_60": sum(1 for z in dts[3 - tm] if t0 <= z < t0 + 60), "own_deaths_60": sum(1 for z in dts[tm] if t0 <= z < t0 + 60)},
               "results": results(C, tm, t0, (60, 90)), "flag_lead_after": lead_after(M, tm, t0)}
        rec.update(_edge_choice(M, C, tm, t0))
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


# ---- 4. whom they spiked: a heavier death penalty in reach (H2), and each victim's death penalty (H12); grid "Kill attempts", "Deaths: why"

DP_BANDS = ("boosted", "0", "-1 to -15", "-16 to -30", "below -30")     # H2's bands (h2.py mband)
HEAVY = {"0 or above": 0, "-1 to -15": 1, "-16 to -30": 2, "below -30": 3}   # "heavier" = a heavier band than the target's own (Fable Analysis 17, answer a)
H2 = {"id": "H2", "verdict": "holds", "words": "a spike on a player on heavier death penalty kills more often",
      "size": {"-1 to -15": {"kill share, points": 7.1}, "-16 to -30": {"kill share, points": 11.3}, "below -30": {"kill share, points": 18.6}},
      "unit": "kill share against a target at 0, the fight held", "source": "docs/opus/hypotheses-1.md H2"}
H12 = {"id": "H12", "verdict": "holds for -1 to -15 only; heavier too few",
       "words": "a player killed at -1% to -15% death penalty dies again more often (heavier: too few, -16 to -30 +0.06 on 67 against)",
       "size": {"-1 to -15": {"his deaths in 3 min": 0.15}}, "unit": "against 0 or boosted, his deaths so far held",
       "source": "docs/opus/hypotheses-2.md H12 (held on his deaths so far: -1 to -15 +0.15, +0.06 to +0.23; -16 to -30 +0.06, -0.09 to +0.26, 307 v 67); "
       "the same in C36's by-month table (+0.153) and J1's sweep (+0.151)"}


def _band(v): return "boosted" if v > 0 else "0" if v == 0 else "-1 to -15" if v >= -15 else "-16 to -30" if v >= -30 else "below -30"
def _heavy(v): return HEAVY["0 or above"] if v >= 0 else HEAVY[_band(v)]


def dp_reach(M, attempts, deaths=None, C=None):
    """On each kill attempt (`tested_dp`): the target's death penalty at its first second and the heaviest among his team mates in reach; for each
    living team mate with that fight (linked to the target or to an attacker, M.linked) on a heavier band than the target's, how many of the
    attempt's attackers have him within common.CAST_R then; two flags from it, in range of at least one attacker and of at least half of them
    (the hypothesis keyed on the second). On each death (`tested_dp`): his death penalty a second before (h2, j0), his deaths so far and in the
    3 minutes after (H12). Deaths are those before the match is over (Moments cuts every death at or after the result's second)."""
    from common import CAST_R
    from state import d
    m, st, over, T = M.m, M.st, M.over, M.T
    C = C or _Ctx(M)
    for x in attempts:
        tgt, ttm = x["id"], 3 - x["tm"]
        t = x["t"]; u = min(max(int(t), 0), T)
        mor = float(st.morale(tgt, t))
        att = [a for a in _ids(m, x["tm"], x["attackers"]) if M.AL[a][u] and M.P[a][u]]
        near, heavier, heaviest = [], [], None
        for b in st.players[ttm]:
            if b == tgt or not M.AL[b][u] or not M.P[b][u]: continue
            if not (M.linked(b, tgt, u) or any(M.linked(b, a, u) for a in att)): continue     # dead, or with his own group elsewhere: not in reach
            n_in = sum(1 for a in att if d(M.P[a][u], M.P[b][u]) <= CAST_R)
            if not n_in: continue
            v = float(st.morale(b, t))
            heaviest = v if heaviest is None else min(heaviest, v)
            y = {"who": m.roles[b], "dp": v, "attackers_in_range": n_in, "monk": monk_kind(m, b)}
            near.append(y)
            if _heavy(v) > _heavy(mor): heavier.append(y)
        one = bool(heavier); half = any(2 * y["attackers_in_range"] >= len(att) for y in heavier) if att else False
        rec = {"reading": "whom they spiked", "target_dp": mor, "band": _band(mor), "attackers": len(att), "in_reach": near, "heavier": heavier,
               "heaviest_dp": heaviest, "reach": CAST_R, "heavier_in_one": one, "heavier_in_half": half, "results": results(C, x["tm"], t, (60, 90))}
        hyp = []
        if half: hyp.append(dict(H2, case="a heavier band in reach of half the attackers", better="the player on heavier death penalty", matched=False))
        elif _heavy(mor) > 0: hyp.append(dict(H2, case=_band(mor)))            # the target is on a heavier band than 0 and none heavier stood in reach: the facts alone
        rec["hyp"] = hyp
        x["tested_dp"] = rec
    if deaths is not None:
        for e in deaths:
            a, td = e["id"], e["t"]
            if td >= over: continue
            ds = sorted(z for z in st.death_times.get(a, ()) if z < over)
            mor = float(st.morale(a, max(0, td - 1)))
            prior = sum(1 for z in ds if z < td - 0.05)
            e["tested_dp"] = {"reading": "the victim's death penalty", "dp": mor, "band": _band(mor), "deaths_before": prior,
                              "deaths_180": sum(1 for z in ds if td + 0.05 < z <= td + 180), "left_s": round(over - td, 1),
                              "results": results(C, M.m.team(a), td, (60, 90, 180)),
                              "hyp": [dict(H12, case="-1 to -15")] if _band(mor) == "-1 to -15" else []}
    return attempts


# ---- 8. after their cap with no run of ours out (H31; grid "Flag runs", a fact beside the flag record; Fable Analysis 17's spec)

SEND_S, LATER_S = 15, 45       # sends within 15 s / 15 to 45 s / over 45 s of their cap, on the leave clock (c4_h31.py)
H31 = {"id": "H31", "verdict": "facts by band, no better call stored (R-1014, R-1017): within 15 s and 15 to 45 s the same; the cost sits with nobody out by 45 s",
       "words": "after their cap with no run of ours out, a runner out within 15 s and one out at 15 to 45 s show the same (our flag in before their boost "
       "93 and 92%, own deaths in 90 s 0.51 and 0.56); the cost sits with teams that had nobody out by 45 s (54%, 1.03 deaths), and whether those "
       "could run is not read, so no call is stored as better ('could have' is not 'should have', R-1014, R-1017). This measure cannot see flag lead: his line R-1057 (inside 10 s, on flag lead) is the one that names a call, stored beside it",
       "size": {"our flag in before their boost, %": {"within 15 s": 93, "15 to 45 s": 92, "over 45 s": 54},
                "their boosts in 180 s": {"within 15 s": 0.10, "15 to 45 s": 0.09, "over 45 s": 0.44},
                "own deaths in 90 s": {"within 15 s": 0.51, "15 to 45 s": 0.56, "over 45 s": 1.03}},
       "unit": "by band, from their cap", "source": "docs/opus/hypotheses-4.md H31 (the bands table); docs/fable/DIRECTION.md 'How the better call is found'"}


SET_OFF_SOON, SET_OFF_LATE, SET_OFF_NONE = 10, 45, "none by 45 s"     # reading 8 on the set-off clock (Fable Analysis 25's T1 read: before their cap; within 10 s after; 10 to 45 s after; none by 45 s)
BANDS_10 = ((10, "inside 10 s"), (20, "10 to 20 s"), (30, "20 to 30 s"), (45, "30 to 45 s"))      # C34b's bands on the leave clock (c34b.py `band`)
NONE_10 = "nobody out by 45 s"
FULL_MORALE = 10               # their team at full morale: every living player of theirs at +10 (c34b.py `full`)
R1057 = {"id": "R-1057", "verdict": "holds on the leave clock", "words": "after their cap with no run of ours out, a runner out inside 10 s gives a better flag lead than one out at 10 to 20 s, "
         "at no cost in kills or deaths. Holds on the leave clock; 427 of 457 inside-10 s runners had set off before their cap; the lasting gain is the "
         "flag waiting at the stand (+0.36 flags at two and four minutes, T1)",
         "clock": "the leave clock (his runner leaves his base: `band_10`); the set-off clock is stored beside it (`set_off`, R-548), and the flag waiting at the stand when theirs lands (`flag_waiting_at_their_cap`)",
         "size": {"inside 10 s less 10 to 20 s, outside his three exceptions": {"flag lead +120 s": 6.8, "flag lead +240 s": 6.4, "our boosts in 240 s": 0.05,
                                                                                "their boosts in 240 s": "no difference", "kills in 40 s": "no difference",
                                                                                "own deaths in 40 s": "no difference", "kills in 90 s": 0.18, "own deaths in 90 s": "no difference"},
                  "with a split of theirs in our base or pit": {"inside 10 s less 30 to 45 s, kills in 40 s": -0.28, "verdict": "leans"},
                  "down at the cap": "no verdict (31 early runs listed, c34b.md section 4)",
                  "their main team in our base": "too few"},
         "waiting at the stand when theirs lands, less not waiting": {"flag lead +120, flags": 0.36, "flag lead +240, flags": 0.36, "s to our cap": -40},
         "unit": "held alike on fight state, numbers, minute and strength (hall not held); flag lead in the scoreboard's seconds", "source": "c34b.md (Opus Builder C34, J4); t1-power-running.md (T1) 5b; R-1057"}


def _held_in_base(M, T, c):
    """C34's second exception, "our main team held in base, down players, carrying DP" (c34b.py `exc`): a spot of h4_ex.py's (every 2 s, team T two or
    more down, no life of its flag under way, `features._fight_base` -1) within 2 s before to 4 s after the cap, and its living players' morale summed
    below nought."""
    import features, math
    st, over = M.st, M.over
    spans = [(L["start"], L["end"] if L["end"] is not None else over) for L in M.flag_lives() if L["team"] == T]
    alive = lambda tm, t: sum(1 for a in st.players[tm] if st.alive(a, t))
    stuck = False
    lo = max(0, math.ceil(c - 2)); lo += lo % 2                       # the kit's spots are read on even seconds from 0 (h4_ex.py)
    for t in range(lo, min(int(over), int(c + 4) + 1), 2):
        if t > c + 4 or any(s <= t <= e for s, e in spans): continue
        if alive(3 - T, t) - alive(T, t) < 2: continue
        if features._fight_base(M.sb, T, t) != -1: continue
        stuck = True; break
    mor = sum(st.morale(a, c) for a in st.players[T] if M.AL[a][min(int(c), M.T)])
    return stuck and mor < 0


def _exceptions(M, A, c):
    """His three exceptions (4 December) for team A at second c, as C34b and T1 read them (c34b.py `exc`): their team at full morale; our main team
    held in base, down players, carrying death penalty; a split record of theirs open with 2 or more of it alive in our base or pit. Returns the
    flags, the open split records and the "in our base or pit" test."""
    import moments
    st = M.st; F = 3 - A; u = min(int(c), M.T)
    full = [st.morale(a, c) for a in st.players[F] if M.AL[a][u]]
    inz = lambda a: st.alive(a, u) and M.zone(a, u) in moments.THEIRS
    sp = [x for x in M.attempts() if x["tm"] == F and x["kind"] == "split" and x.get("solo") != "other" and x["t0"] <= u <= x["t1"]]
    on_ = lambda x, a: next((not q.get("spans") or u < q["spans"][0][0] or any(s_ <= u <= e_ for s_, e_ in q["spans"]) for b, q in zip(x["ids"], x["members"]) if b == a), True)      # inside one of his own spells where the record keeps them (step 6a)
    ex = {"their_morale_full": bool(full) and all(v >= FULL_MORALE for v in full), "held_in_base": _held_in_base(M, A, c),
          "split_in_base": any(sum(1 for a in x["ids"] if inz(a) and on_(x, a)) >= 2 for x in sp)}
    return ex, sp, inz


def _recut(M, C, A, c, gap, own_next, attempts):
    """Reading 8 re-cut (round 4's carried list, item 2; C34b, c34b.py, c34b_ex.py): the band on C34b's clock (the leave less the cap, nought where the
    runner left at most 1 s before it), the seconds to our next cap and the seconds then left on their first boost clock (their cap + 120: negative =
    their boost went through first), his three exceptions and "down at the cap" as flags, and `clean` (none of the three)."""
    import moments
    from common import BOOST_EVERY
    st, m, over = M.st, M.m, M.over
    if c >= over: return {"recut_not_read": "the cap is at or after the match's end (`Moments.over`): nothing is read past it (R-460)"}
    F = 3 - A; u = min(int(c), M.T)
    g = None if gap is None else max(0.0, gap)
    band = next((b for lim, b in BANDS_10 if g is not None and g <= lim), NONE_10)
    cg = None if own_next is None or own_next > over else own_next - c
    ex, sp, inz = _exceptions(M, A, c)
    own = sum(1 for a in st.players[A] if M.AL[a][u]); foe = sum(1 for a in st.players[F] if M.AL[a][u])
    import jobs
    g_ = min((f for f in jobs._flag_rows(M) if f["tm"] == A and (f.get("e") is None or f["e"] > c)), key=lambda f: f.get("off", f["s0"]), default=None)      # T1's set-off clock (t1.py, C34 rebuilt)
    go = None if g_ is None else g_.get("off", g_["s0"]) - c
    so = SET_OFF_NONE if go is None or go > SET_OFF_LATE else "before their cap" if go < 0 else "within 10 s after" if go <= SET_OFF_SOON else "10 to 45 s after"
    wait = bool(M.sb.at(max(int(c) - 1, 0))[m.tag[A]]["backup_flag"])           # T1's 5b: the scoreboard's backup flag one second before their cap
    return {"set_off": so, "set_off_s": None if go is None else round(go, 1), "flag_waiting_at_their_cap": wait, "band_10": band, "leave_s_10": None if g is None else round(g, 1), "cap_gap_s": None if cg is None else round(cg, 1),
            "clock_left_s": None if cg is None else round(BOOST_EVERY - cg, 1), "exceptions": ex, "clean": not any(ex.values()), "down_at_cap": own < foe,
            "split_open": bool(sp), "their_main_in_base": sum(1 for a in M.main_team(F, u) if inz(a))}


def after_cap(M, attempts=None, C=None):
    """At each capture of team B at second c with no run of A's out (no flag of A's whose carrier had left before c and that had not ended;
    c4_h31.py), one row for A: seconds from c to A's next run on each clock (off, the runner turned for home, R-498; the pickup; the leave, the
    kit's), the band on the leave clock, the results in 45, 90 and 180 s, A's next flag in before B's next boost, and the state at c. Pinned teams
    (R-434) are kept and marked. Stored on the match's record (`tested_after_cap`): no play is anchored at a capture with no run of ours out."""
    import moments, jobs
    m, st, over, T = M.m, M.st, M.over, M.T
    C = C or _Ctx(M); R = C.runs
    FR = jobs._flag_rows(M); pins = jobs.pinned(M)
    out = []
    for r in R:
        if r["how"] != "captured" or r["end"] is None: continue
        c, A = r["end"], 3 - r["tm"]
        if any(q["tm"] == A and q["leave"] < c and (q["end"] is None or q["end"] > c) for q in R): continue
        nq = min((q for q in R if q["tm"] == A and q["leave"] >= c - 1), key=lambda q: q["leave"], default=None)
        gap = None if nq is None else nq["leave"] - c
        f = None if nq is None else min((f_ for f_ in FR if f_["tm"] == A and abs(f_.get("pick", f_["s0"]) - nq["start"]) <= 3),
                                         key=lambda f_: abs(f_.get("pick", f_["s0"]) - nq["start"]), default=None)
        band = "none" if gap is None else "within 15 s" if gap <= SEND_S else "15 to 45 s" if gap <= LATER_S else "over 45 s"
        u = min(max(int(c), 0), T)
        own = sum(1 for a in st.players[A] if M.AL[a][u]); foe = sum(1 for a in st.players[3 - A] if M.AL[a][u])
        home = [m.roles[a] for a in st.players[A] if M.AL[a][u] and M.zone(a, u) in moments.HOME]
        own_next = next((x for x, h in C.caps if h == A and x > c + 0.5), None); tb = next((b for b in C.B[3 - A] if b > c), None)
        rec = {"reading": "after their cap, no run of ours out", "tm": A, "team": m.tag[A], "cap": round(c, 1), "their_runner": m.roles[r["runner"]],
               "next_run": {"leave_s": None if gap is None else round(gap, 1),
                            "off_s": None if f is None else round(f.get("off", f["s0"]) - c, 1), "pickup_s": None if nq is None else round(nq["start"] - c, 1),
                            "off_not_read": None if nq is None or f is not None else "the flag record tells no run for this flag life (jobs._flag_rows: a short or returned life)"},
               "band": band, "pinned": any(k == A and a_ <= c <= b_ for k, a_, b_ in pins),
               "opening": c < OPENING_S, "under_90_left": over - c < 90, "left_s": round(over - c, 1),
               "state": {"alive": own, "their_alive": foe, "down": own < foe, "fight_state": "not read: fightstate.py is built after the records; join fightstate.diff on `cap`",
                         "attempt_on_us_10": None if attempts is None else any(3 - x["tm"] == A and c - 10 <= x["t"] < c for x in attempts),
                         "our_death_20": any(c - 20 <= td < c for td, _ in C.dts[A]), "at_home": home,
                         "r1014": "not read: the engine has no function for R-1014's three tests yet"},
               "ours_before_their_boost": bool(own_next is not None and (tb is None or own_next < tb) and own_next <= over),
               "results": results(C, A, c, (45, 60, 90, 180)), "flag_lead_after": lead_after(M, A, c)}
        rec.update(_recut(M, C, A, c, gap, own_next, attempts))
        hyp = []
        if not rec["opening"] and not rec["under_90_left"]:
            hyp.append(dict(H31, case=band))      # the three bands as facts, no better call (R-1014, R-1017: whether a team with nobody out by 45 s could run is not read); R-1057 below names the call
            h = dict(R1057, case=rec.get("band_10"))                                # C34b's reading of his view (R-1057): a reading, not advice
            if rec["clean"] and not rec["down_at_cap"]:
                h.update(better="inside 10 s", matched=rec["band_10"] == "inside 10 s")
            elif rec["exceptions"]["split_in_base"]:
                h.update(case_exception="a split of theirs in our base or pit: the runner held to 30 to 45 s goes with more kills in 40 s (a lean); no better call named")
            hyp.append(h)
        rec["hyp"] = hyp
        out.append(rec)
    return out


def add(M, recs, plays, attempts=None, deaths=None):
    """Every reading of the round, in place, on the records the engine already keeps. Returns what goes on the match's record: the spots no
    play tells (`tested_unplaced`: said, never dropped, R-460) and reading 8's rows (`tested_after_cap`)."""
    C = _Ctx(M)
    M._decision_inputs = {"plays": plays, "deaths": deaths, "recs": recs}   # the record of decisions (round 9, R9-3c) takes three kinds from these as they are, and H34 the records (heldfacts.py); no play reads it
    split_answers(M, plays, C)
    if deaths is not None: res_chances(M, deaths, C)
    if attempts is not None: dp_reach(M, attempts, deaths, C)
    push_in(M, recs, C)
    unplaced = run_again(M, plays, C)
    caps = after_cap(M, attempts, C)
    help_cost(M, plays, C)
    monks_low(M, plays, C)
    return {"tested_unplaced": unplaced, "tested_after_cap": caps}
