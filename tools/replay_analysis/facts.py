"""The second engine round's facts (Fable Analysis 19's heads, R-1051; ENGINE_NOTES 47): facts only, from hypotheses already tested.

Each fact stands on a record the engine already tells (the kill attempt, the death, the res cast, the flag run, the stand record, the numbers record,
the match's record), with every direct result where it is a spot (`tested.results`, R-1045) and the tested size beside it (`hyp`). No new kind of play,
no play moves, no card, no wording; nothing reads these facts until he says so (R-496), and nothing here is an input of the win model: the price does
not move (R-1049). The definitions are the hypotheses kit's own scripts, so that the engine gives back each builder's pool; section 47 names them and
what differs. A fact that cannot be read is stored as not read with its reason, never as nought or blank (R-460).

  head 4  attempt_facts(...)   on every kill attempt (`facts`): the target (health at the first hit, knocked down, half his health gone by 0.5 s,
                               cut off from his monks, on -16% or worse in their reach), the saves (each prot landed by 2 s by name, Infuse Health
                               by 1 s and 2 s, interrupts on the attackers, heals by the second) and the attack (a second attempt on the team inside
                               5 s, each attacker hindered at the first hit and by what); by the second, the defending team's players on -16% or
                               worse in their reach and cut off with two or more in reach, as seconds a team a match and on each death

  head 1b build_kinds(...)     on the match's record (`build_kind`, by team): the kind of build, his labels else C30's rule C from data/build_kinds.json,
                               with rule B's reading of what the team did beside it as `check` (never changes the kind)

In code: add(M, EX, attempts, deaths, plays, recs, pressure) runs every head in place and returns what goes on the match's record (moments.match_records)."""
import bisect, collections, math
from common import monk_kind, line, CAST_R, carriers_out, carriers_out_over

# ---- the defending team's players by the second (C23's states, c23_ex.py and c26_ex.py; H47, H47b)
LAG = 1                        # an attempt or a death is read on the state of the second before it (c23_h47.py's LAG)
DP16 = -16                     # "on -16% or worse" (H47's S2)
REACH_N = 2                    # two or more of their living damage dealers within their own range of him (H47's S2, H47b's reach)
MONK_FAR = (1250, 1500, 2000)  # his nearest other living backline monk, by H47b's bands (c26_ex.py)
H47 = {"id": "H47", "verdict": "holds", "words": "a player on -16% or worse in their damage dealers' reach, or cut off from his monks, is the easy target",
       "size": {"S1 cut off, in their reach": {"deaths, times": "5.5 to 8.7", "deaths a player-minute": "+0.37 to +0.68"}},
       "unit": "against the same cell with a monk of his in reach", "source": "docs/opus/hypotheses-10.md H47; hypotheses-11.md H47b"}


def _far_d(d):
    """A distance with no position read as out of every range; a distance of 0 (two players on the same track sample) is a distance."""
    return 1e9 if d is None else d


def _dd(m, a):
    """A damage dealer (R-1036): not a healer (phases.healer) and not a Ritualist."""
    from phases import healer
    return (not healer(m, a)) and m.A[a].get("p") != "Ritualist"


def states(M, F):
    """{player: [state or None] a second from 0 to the match's end} for every living player in a fight (a Moments.fights group holding both teams;
    None otherwise): (ctx, s1, dp16, n_reach, s5a, s5b, monk_dist, front), C23's and C26's rules (c23_ex.py, c26_ex.py):
      ctx       1 the main fight (the largest fights group holding at least half of each team's living main team), 2 another fight, 3 carrying the flag
      s1        0 another backline monk of his team alive within CAST_R; 1 none within CAST_R though one is alive (cut off); 2 no other alive
      dp16      his morale -16 or worse
      n_reach   their living damage dealers (R-1036), wherever they stand, within their own range of him: a bow in hand Forensics.bow_range,
                frontline execution.MELEE_R, else CAST_R (as c23_ex.py reads it)
      s5a, s5b  dp16 with n_reach >= 2, and a team mate in the same fight, alive, at morale 0 or better (a damage dealer, s5b) stands further from
                their nearest damage dealer than he does
      monk_dist his nearest other living backline monk; front: nearer the centre of their living players in his fight than that monk (s1 < 2)
    Cached on M."""
    if getattr(M, "_r2_states", None) is not None: return M._r2_states
    from execution import MELEE_R
    m, st, AL, P = M.m, M.st, M.AL, M.P
    L = min(int(M.over), M.T)
    PL = list(m.PL)
    team = {a: m.team(a) for a in PL}
    bmonk = {a: monk_kind(m, a) == "backline" for a in PL}
    dd = {a: _dd(m, a) for a in PL}
    front = {a: line(m, a) == "frontline" for a in PL}
    dist = lambda p, q: math.hypot(p[0] - q[0], p[1] - q[1]) if p and q else None
    mor = {a: sorted(st.dp_ev.get(a, [])) for a in PL}
    def morale(a, t):
        v = 0
        for tt, n in mor[a]:
            if tt <= t: v = n
            else: break
        return v
    def rng(b, t):
        lab = ((F.weapon_set(b, t) or {}).get("label") or "").lower()
        if "bow" in lab: return F.bow_range(b, t)
        return MELEE_R if front[b] else CAST_R
    out = {a: [None] * (L + 1) for a in PL}
    for t in range(L + 1):
        gs = [g for g in M.fights(t) if g["n"][1] and g["n"][2]]
        if not gs: continue
        mains = {tm: {a for a in M.main_team(tm, t) if AL[a][t]} for tm in st.teams}
        mf = None
        if all(mains.values()):
            cand = [g for g in gs if all(len(g["ids"][tm] & mains[tm]) * 2 >= len(mains[tm]) for tm in st.teams)]
            mf = max(cand, key=lambda g: g["n"][1] + g["n"][2]) if cand else None
        live = [a for a in PL if AL[a][t] and P[a][t]]
        ranges = {b: rng(b, t) for b in live if dd[b]}
        for g in gs:
            ids = g["ids"][1] | g["ids"][2]
            nearest = {}
            for a in ids:
                if not P[a][t]: continue
                ds = [dist(P[a][t], P[b][t]) for b in live if team[b] != team[a] and dd[b] and b in ids]
                nearest[a] = min([x for x in ds if x is not None], default=None)
            for a in ids:
                if not AL[a][t] or not P[a][t]: continue
                ctx = 3 if M.carrying(a, t) else 1 if g is mf else 2
                tm = team[a]
                others = [h for h in st.players[tm] if h != a and bmonk[h] and AL[h][t] and P[h][t]]
                md = min((dist(P[a][t], P[h][t]) for h in others), default=None)
                s1 = 2 if not others else 0 if md <= CAST_R else 1
                d16 = morale(a, t) <= DP16
                nr = sum(1 for b in live if team[b] != tm and dd[b] and _far_d(dist(P[a][t], P[b][t])) <= ranges[b])
                s2 = d16 and nr >= REACH_N
                s5a = s5b = False
                if s2 and nearest.get(a) is not None:
                    for b in ids:
                        if team[b] != tm or b == a or not AL[b][t] or nearest.get(b) is None: continue
                        if nearest[b] > nearest[a] and morale(b, t) >= 0:
                            s5a = True
                            if dd[b]: s5b = True
                fr = None
                if s1 < 2:
                    foes = [P[b][t] for b in g["ids"][3 - tm] if AL[b][t] and P[b][t]]
                    if foes:
                        c = (sum(p[0] for p in foes) / len(foes), sum(p[1] for p in foes) / len(foes))
                        hm = min(others, key=lambda h: dist(P[a][t], P[h][t]))
                        fr = dist(P[a][t], c) < dist(P[hm][t], c)
                out[a][t] = (ctx, s1, d16, nr, s5a, s5b, md, fr)
    M._r2_states = out
    return out


def _far(d): return None if d is None else "under 1,250" if d < MONK_FAR[0] else "1,250 to 1,500" if d < MONK_FAR[1] else "1,500 to 2,000" if d < MONK_FAR[2] else "over 2,000"


def state_row(S, a, t):
    """A player's state at the second before t (LAG), as a record: None where he was in no fight then."""
    u = int(t) - LAG
    x = S.get(a, [])[u] if 0 <= u < len(S.get(a, [])) else None
    if x is None: return None
    ctx, s1, d16, nr, s5a, s5b, md, fr = x
    return {"second": u, "where": {1: "main fight", 2: "another fight", 3: "carrying the flag"}[ctx], "cut_off": s1 == 1, "no_other_monk": s1 == 2,
            "their_dd_in_reach": nr, "dp16": d16, "dp16_in_reach": d16 and nr >= REACH_N, "a_mate_at_0_further_back": s5a, "a_dd_at_0_further_back": s5b,
            "nearest_monk": None if md is None else round(md), "nearest_monk_band": _far(md) if s1 < 2 else None, "in_front_of_his_monk": fr}


def team_seconds(M, S):
    """For each team: the seconds before the match is over with a player on -16% or worse in their reach (H47's S2), and with a player cut off from his
    monks with two or more of their damage dealers in reach (S1 in their reach); each also at the main fight alone."""
    st = M.st
    L = min(int(M.over), M.T)
    out = {}
    for tm in st.teams:
        c = collections.Counter()
        for t in range(L):
            xs = [S[a][t] for a in st.players[tm] if S[a][t] is not None]
            if not xs: continue
            c["in a fight"] += 1
            s2 = any(x[2] and x[3] >= REACH_N for x in xs); s1r = any(x[1] == 1 and x[3] >= REACH_N for x in xs)
            c["dp16 in reach"] += s2; c["cut off in reach"] += s1r
            if any(x[0] == 1 for x in xs):
                c["main fight"] += 1; c["main fight, dp16 in reach"] += any(x[0] == 1 and x[2] and x[3] >= REACH_N for x in xs)
                c["main fight, cut off in reach"] += any(x[0] == 1 and x[1] == 1 and x[3] >= REACH_N for x in xs)
        out[str(tm)] = dict(c)
    return out


# ---- head 4: on every kill attempt, the target, the saves and the attack (c17_h40.py, c26_h47b.py, c23_h47.py, h35.py with c13 and c13b, c26_h48.py)
HP_AGE = 2.0                   # the target's health before the hit: his last track sample at least HP_GAP before the first big hit, no older than this (c17_h40.py)
HP_GAP = 0.1
KD_BEFORE, KD_AFTER = 2.0, 0.5 # the target knocked down from 2 s before the first big hit to 0.5 s after it (c17_ex.py kd_tgt)
BIG = 60                       # a big hit (execution.attempts' reading)
W05 = 0.5                      # inside half a second of the first big hit (H40c)
HALF = 0.5                     # half his health gone by 0.5 s
PROT_BY = 2.0                  # a prot landed by 2 s after the first big hit, on its cast's finish (h35-2.md)
INFUSE_BY = (1.0, 2.0)         # Infuse Health landed by 1 s and by 2 s (h35-2.md section 8); ready at the hit or 0.2 s on (c13b_ex.py)
INFUSE_READY_AT = (0.0, 0.2)
SECOND_IN = 5.0                # a second attempt by the same team on another of the defending team inside 5 s (c17_ex.py prev)
INTR_HINDERS = 2.0             # an interrupt hinders an attacker for 2 s (Claude's choice, c26_h48.py INTR); a knockdown for 2 s (c21_ex.py)
KD_HINDERS = 2.0
UNTIMED = 8.0                  # an effect with no recorded end is taken to last this long (c21_ex.py)
H40 = {"id": "H40", "verdict": "holds", "words": "how the one or two deaths of a level game are got: a fast burst on a target out of reach or knocked down",
       "source": "docs/opus/h40-1.md"}
H35 = {"id": "H35", "verdict": "holds", "words": "a prot not landed by 2 s costs about 10 points of a kill attempt, from about 7 (Protective Spirit) to 14 (Aegis); "
       "Infuse Health by 1 s about 9, by 2 s about 4", "size": {"Aegis by 2 s": 14.3, "Shield Guardian by 2 s": 8.4, "Spirit Bond": 12.5, "Infuse Health by 1 s": 8.9,
       "Infuse Health by 2 s": 4.1}, "unit": "points of kill share", "source": "docs/opus/h35-1.md; docs/opus/h35-2.md"}
H48 = {"id": "H48", "verdict": "holds", "words": "an offence hindered (blind, weakened, hexed, snared, dazed, knocked down, interrupted) kills less",
       "source": "docs/opus/hypotheses-11.md H48"}


def _tags():
    """C21's lists from the skill tags (c21_ex.tags): the hexes that hinder on attacking, casting or using a skill, and the snaring hexes."""
    import execution
    T = execution.tags()
    plain = lambda n: n.replace(" (PvP)", "")
    hexes = {plain(x["name"]) for x in T.values() if "Hex" in x["type"] and set(x["trigger"]) & {"attacking", "casting", "using a skill"}}
    snares = {plain(x["name"]) for x in T.values() if "Hex" in x["type"] and "slows" in x["parts"] and not x["not_snare"]}
    return hexes, snares


def hindrances(m, F):
    """{player: [(start, end, kind, name)]} (c21_ex.py): Blind, Weakness, Dazed (conditions), a hex that triggers on attacking, casting or using a skill
    ("hex"), snared (Crippled, or a slowing hex), knocked down [k, k + 2], interrupted [i, i + INTR_HINDERS]."""
    import pressure as PR
    HX, SN = _tags()
    PLs = set(m.PL)
    h = collections.defaultdict(list)
    for e in m.o.get("effects") or []:
        if e[0] is None or e[5] not in PLs: continue
        a0, a1 = e[0] / 10, (e[1] / 10 if e[1] is not None else None)
        if e[2] == "h":
            nm = PR._base(F.sname(e[3]))
            k = "hex" if nm in HX else "snare" if nm in SN else None
            if k: h[e[5]].append((a0, a1 if a1 is not None else a0 + UNTIMED, k, nm))
        elif e[2] == "c" and e[7] in ("blind", "weakness", "crippled", "dazed"):
            h[e[5]].append((a0, a1 if a1 is not None else a0 + UNTIMED, {"blind": "blind", "weakness": "weakness", "crippled": "snare", "dazed": "dazed"}[e[7]], e[7]))
    for k in m.o.get("knockdowns") or []:
        if k[2] in PLs: h[k[2]].append((k[0] / 10, k[0] / 10 + KD_HINDERS, "knocked down", F.sname(k[3])))
    for i in m.o.get("interrupts") or []:
        if i[3] in PLs: h[i[3]].append((i[0] / 10, i[0] / 10 + INTR_HINDERS, "interrupted", F.sname(i[2])))
    return h


def hindered(m, H, a, t):
    """What hinders player a in second t, by kind, sorted (c26_h48.py: an interval covers the seconds from its start's to the one before its end's
    ceiling, a zero-length one its start's second; Dazed does not hinder a frontliner)."""
    fr = line(m, a) == "frontline"
    cover = lambda s_, e_: math.floor(s_) <= t <= (math.ceil(e_) - 1 if e_ > s_ else math.floor(s_))
    return sorted({k for s_, e_, k, _ in H.get(a, ()) if cover(s_, e_) and not (k == "dazed" and fr)})


def _windows(F):
    """{(attacking team, target, first big hit rounded): the spike's hit window} as execution.attempts reads F.spikes (c17_ex.py)."""
    W = {}
    for tm in (1, 2):
        for t, tgt, dmg, win, died, hurt in F.spikes(tm):
            first = ([x for x in win if x[3] >= BIG] or win)[0][0]
            W[(tm, tgt, round(first, 1))] = win
    return W


def _hp_before(m, a, first):
    """His health in percent on the raw track, the last sample at least HP_GAP before the first big hit, no older than HP_AGE (c17_hp_ex.py, c17_h40.py)."""
    T = m.TR.get(str(a))
    if not T: return None
    i = bisect.bisect_right(T["t"], first * 10 - 1) - 1
    while i >= 0 and T["hp"][i] is None: i -= 1
    if i < 0 or first - T["t"][i] / 10 > HP_AGE: return None
    return T["hp"][i]


def landing(EX, x, win):
    """How the damage landed (head 1a's figures, used by head 4's "half his health gone"): the attackers' big hits inside 0.5 s of the first, the damage
    by then and its share of his health (the attempt's own `hurt` where it is a pressure attempt, else his health in points before the first big hit)."""
    F = EX.F
    first = x["t"]
    if win is None: return {"read": False, "not_read": "the attempt's hit window is not among the spikes (F.spikes)"}
    big = {}
    for h in win:
        if h[3] >= BIG and h[1] not in big: big[h[1]] = h[0]
    n05 = sum(1 for a, u in big.items() if u - first <= W05 + 1e-6)
    d05 = round(sum(h[3] for h in win if first - 1e-6 <= h[0] <= first + W05 + 1e-6))
    hp = x["hurt"] if x.get("hurt") is not None else F.health(x["id"], first - .05)
    return {"read": True, "big_in_05": n05, "attackers_with_a_big_hit": len(big), "dmg_05": d05, "health_points": hp,
            "share_05": None if not hp else round(d05 / hp, 3), "half_05": None if not hp else d05 / hp >= HALF}


# ---- head 1a: how the damage landed, as counts (c21_ex.py, c21_h45.py, c21_h44.py, c17_h40.py; no label)
FREE_MELEE_R = 300             # C21: a frontliner is in range within this (melee reach plus the track's one sample a second); others CAST_R
FREE_KD_S = 2.0                # C21's "hindered at the first big hit": knocked down in the 2 s before it ...
FREE_INTR_S = 3.0              # ... or interrupted in the 3 s before it (C21's own reading for H45; head 4's H48 reads an interrupt for 2 s, c26_h48.py)


def _c21_hindered(m, H, a, t):
    """C21's reading at the first big hit (c21_ex.hindered): the first kind holding player a at time t, or None."""
    fr = line(m, a) == "frontline"
    for s_, e_, k, _ in H.get(a, ()):
        if k == "knocked down":
            if t - FREE_KD_S <= s_ <= t: return k
            continue
        if k == "interrupted":
            if t - FREE_INTR_S <= s_ <= t: return k
            continue
        if k == "dazed" and fr: continue
        if s_ <= t <= e_: return k
    return None


def free_in_range(M, EX, H, x):
    """Head 1a on a kill attempt: the attacking team's living damage dealers (R-1036) at the first big hit, those in range of the target (a frontliner
    within FREE_MELEE_R, others CAST_R) and of those the ones not hindered then (C21's reading; c21_h45.py's P2)."""
    m, F = M.m, EX.F
    tgt, tm, first = x["id"], x["tm"], x["t"]
    alive = inr = free = 0
    unread = 0
    for a in M.st.players[tm]:
        if monk_kind(m, a) == "backline" or not _dd(m, a) or not F.alive(a, first): continue
        alive += 1
        d_ = F.dist(a, tgt, first)
        if d_ is None: unread += 1; continue
        if round(d_) <= (FREE_MELEE_R if line(m, a) == "frontline" else CAST_R):
            inr += 1
            if _c21_hindered(m, H, a, first) is None: free += 1
    return {"damage_dealers_alive": alive, "in_range": inr, "free_in_range": free, "hindered_in_range": inr - free, "position_not_read": unread}


def team_attempts(M, attempts):
    """Head 1a for each team in the match: its kill attempts, and those with two and with three or more big hits inside 0.5 s (c21_h44.py's att, att2)."""
    out = {}
    for tm in M.st.teams:
        xs = [x for x in attempts if x["tm"] == tm]
        lan = [(x.get("facts") or {}).get("landed") or {} for x in xs]
        out[str(tm)] = {"attempts": len(xs), "two_big_hits_in_05": sum(1 for l in lan if l.get("read") and l["big_in_05"] >= 2),
                        "three_big_hits_in_05": sum(1 for l in lan if l.get("read") and l["big_in_05"] >= 3),
                        "landing_not_read": sum(1 for l in lan if not l.get("read"))}
    return out


def _by_main_team():
    """The readers of a team's main group read the main team of R-335 (`Moments.main_alive`, round 5 item 14c) only with the fights by who is fighting whom
    (`common.FIGHT_BUILD`, round 6 item 2): off, they read the largest group as before, so the engine reads as main does."""
    import common
    return common.FIGHT_BUILD


def level_seconds(M, EX):
    """Head 1a in a level fight (c21_ex.py's level rows, c21_h44.py's P2): every second with all sixteen alive and a main fight, and per team its damage
    dealers (R-1036) within range of a living enemy (a frontliner FREE_MELEE_R, others CAST_R), its main team's (R-335, living; item 14c) damage dealers by R-457 (not a backline
    monk) and backline monks, and whether its ratio is met (common.can_kill: its main group's damage dealers against the other team's main group's monks).
    The windows are not cut here: c21_h44.py cuts 20 s windows on the steady price's 40-60 band, which is built after the records; join on the second."""
    from common import can_kill
    m, st, AL, F = M.m, M.st, M.AL, EX.F
    PL = list(m.PL)
    dd = {a: _dd(m, a) for a in PL}
    bm = {a: monk_kind(m, a) == "backline" for a in PL}
    fr = {a: line(m, a) == "frontline" for a in PL}
    def in_range(a, t):
        r = FREE_MELEE_R if fr[a] else CAST_R
        return any(F.alive(b, t) and (F.dist(a, b, t) if F.dist(a, b, t) is not None else 1e9) <= r for b in st.players[3 - m.team(a)])
    secs, rows = [], {str(tm): {"in_range": [], "main_damage": [], "main_damage_all": [], "main_monks": [], "ratio_met": "", "ratio_met_all": ""} for tm in st.teams}
    for t in range(0, min(int(M.over), M.T) + 1):
        if not all(st.alive(a, t) for a in PL): continue
        mains = {tm: {a for a in M.main_team(tm, t) if AL[a][t]} for tm in st.teams}
        if not all(mains.values()): continue
        fs = [g for g in M.fights(t) if g["n"][1] and g["n"][2] and all(len(g["ids"][tm] & mains[tm]) * 2 >= len(mains[tm]) for tm in st.teams)]
        if not fs: continue
        secs.append(t)
        mg = mains if _by_main_team() else {tm: (M.MAIN[tm][t] if t < len(M.MAIN[tm]) and M.MAIN[tm][t] is not None else frozenset()) for tm in st.teams}      # the main team of R-335, its living players (item 14c), with the fights switch; else the largest group as before
        for tm in st.teams:
            r = rows[str(tm)]
            r["in_range"].append(sum(1 for a in st.players[tm] if dd[a] and in_range(a, t)))
            r["main_damage_all"].append(sum(1 for a in mg[tm] if not bm[a]))                       # the count before R-1064, kept so T2's stored rows compare
            r["main_damage"].append(r["main_damage_all"][-1] - carriers_out(m, st, mg[tm], t))     # R-1064: a weapon character carrying a flag is out of the damage count
            r["main_monks"].append(sum(1 for a in mg[tm] if bm[a]))
        for tm in st.teams:
            rows[str(tm)]["ratio_met"] += "1" if can_kill(rows[str(tm)]["main_damage"][-1], rows[str(3 - tm)]["main_monks"][-1]) else "0"
            rows[str(tm)]["ratio_met_all"] += "1" if can_kill(rows[str(tm)]["main_damage_all"][-1], rows[str(3 - tm)]["main_monks"][-1]) else "0"
    return {"seconds": secs, "teams": rows, "windows_not_read": "cut on the steady price's 40-60 band (c21_h44.py), built after the records: join on the second"}


ATTEMPT_KINDS = ("spike", "burst on a hurt player", "pressure")     # as the engine names them: a spike, one with `hurt` set (R-780), a pressure attempt (R-741, R-749)


def attempt_kind(x):
    """The kind of a kill attempt as the engine names it (ATTEMPT_KINDS)."""
    if x.get("kind") == "pressure": return "pressure"
    return "spike" if x.get("hurt") is None else "burst on a hurt player"


def attempt_facts(M, EX, attempts, C=None, pressure=None):
    """Head 4 in place on every kill attempt, spikes and bursts (`execution.attempts`) and pressure attempts (`execution.pressure`; the second round's
    amendment B): `facts` = {"kind", "target", "saves", "attack", "landed", "hyp"}. On a pressure attempt the first second is the danger's start, head 1a
    is not read (it reads spikes and bursts only) and the interrupts on the attackers are not read (the pressure record defines no interrupt chance).
    Returns the defending team's seconds (team_seconds)."""
    import execution as X
    m, st = M.m, M.st
    F = EX.F
    S = states(M, F)
    H = hindrances(m, F)
    W = _windows(F)
    role = {(m.team(a), m.roles[a]): a for a in m.PL}
    bars = {a: [(sid, F.sdata(sid)) for sid in (m.A[a].get("bar") or []) if sid and "Infuse Health" in (F.sdata(sid).get("name") or "")] for a in m.PL}
    by_tm = collections.defaultdict(list)
    for x in attempts: by_tm[x["tm"]].append((x["t"], x["id"]))
    for x in list(attempts) + list(pressure or []):
        tgt, tm, first = x["id"], x["tm"], x["t"]
        dt = 3 - tm
        kind = attempt_kind(x)
        if kind == "pressure": lan = {"read": False, "not_read": "a pressure attempt: head 1a reads spikes and bursts only"}
        else: lan = landing(EX, x, W.get((tm, tgt, round(first, 1))))
        kd = F.kds_on(tgt, first - KD_BEFORE, first + KD_AFTER)
        near_monk = any(F.alive(h, first) and _far_d(F.dist(h, tgt, first)) <= CAST_R for h in st.players[dt] if h != tgt and monk_kind(m, h) == "backline")
        target = {"health_before_pct": _hp_before(m, tgt, first), "health_points": F.health(tgt, first - .05), "knocked_down": [round(k[0] - first, 1) for k in kd],
                  "half_gone_05": None if not lan["read"] else lan["half_05"],
                  "monk_in_cast_range_at_hit": near_monk, "state": state_row(S, tgt, first)}
        if target["state"] is None: target["state_not_read"] = "in no fight at the second before (C23's states hold players in a fight only)"
        # the saves (h35-2.md, c13_ex.py, c13b_ex.py)
        dm = [y for y in x.get("missed") or [] if y.get("side") == "defence"]
        land = []
        for y in x.get("landed") or []:
            if y.get("kind") not in ("prot", "heal"): continue
            h = role.get((dt, y["who"]))
            cs = [c for c in F._by_agent.get(h, ()) if abs((c[2] - first) - y["at"]) <= 0.06] if h else []
            c = next((c for c in cs if X.tname(F, c[1]) == y["skill"]), None) or next((c for c in cs if F.cast_on(c, tgt)), None)
            land.append({"skill": y["skill"], "kind": y["kind"], "by": y["who"], "start": y["at"], "finish": round(c[3] - first, 2) if c is not None and c[3] is not None else None})
        inf_carry = [(h, sid, sd) for h in st.players[dt] if h != tgt and monk_kind(m, h) == "backline" for sid, sd in bars[h]]
        inf_ready = [m.roles[h] for h, sid, sd in inf_carry
                     if any(F.alive(h, u) and _far_d(F.dist(h, tgt, u)) <= CAST_R and F.ready(h, sid, sd, u, hands=False, dis=False) for u in (first + d for d in INFUSE_READY_AT))]
        inf = [l["finish"] for l in land if l["skill"].replace(" (PvP)", "").startswith("Infuse Health") and l["finish"] is not None]
        saves = {"prots_up": list(x.get("prots_up") or []),
                 "prots_by_2s": [l for l in land if l["kind"] == "prot" and l["finish"] is not None and l["finish"] <= PROT_BY],
                 "prots_landed": [l for l in land if l["kind"] == "prot"], "unmatched_finish": sum(1 for l in land if l["finish"] is None),
                 "infuse": {"carried_by": [m.roles[h] for h, _, _ in inf_carry], "ready_at_hit": inf_ready, "landed_before_hit": any(f < 0 for f in inf),
                            **{f"by_{int(b)}s": any(0 <= f <= b for f in inf) for b in INFUSE_BY}},
                 "interrupts_on_attackers": {"landed": [[y.get("at"), y.get("done")] for y in dm if y["kind"] == "interrupt" and y.get("taken")],
                                             "open_not_landed": [[y.get("at"), bool(y.get("tried"))] for y in dm if y["kind"] == "interrupt" and y.get("chance")]}
                                            if kind != "pressure" else {"not_read": "the pressure record defines no interrupt chance (execution.pressure)"},
                 "heals_landed": sorted(l["finish"] for l in land if l["kind"] == "heal" and l["finish"] is not None)}
        saves["first_heal_s"] = saves["heals_landed"][0] if saves["heals_landed"] else None
        # the attack
        prev = [first - u for u, y in by_tm[tm] if y != tgt and first - SECOND_IN <= u < first]
        nxt = [u - first for u, y in by_tm[tm] if y != tgt and first < u <= first + SECOND_IN]
        ak = []
        for nm in x["attackers"]:
            a = role.get((tm, nm))
            if a is None: continue
            hk = hindered(m, H, a, int(first))
            ak.append({"who": nm, "hindered": bool(hk), "by": hk})
        attack = {"second_attempt_before_s": round(min(prev), 1) if prev else None, "second_attempt_after_s": round(min(nxt), 1) if nxt else None,
                  "attackers": ak, "hindered": sum(1 for y in ak if y["hindered"])}
        hyp = [dict(H35, case="the saves")]
        if target["state"] is not None and (target["state"]["cut_off"] or target["state"]["dp16_in_reach"]): hyp.append(dict(H47, case="cut off" if target["state"]["cut_off"] else "-16% or worse in their reach"))
        if attack["hindered"]: hyp.append(dict(H48, case=f"{attack['hindered']} attacker(s) hindered"))
        if lan["read"]: lan["dealers_at_first_hit"] = free_in_range(M, EX, H, x)
        x["facts"] = {"kind": kind, "target": target, "saves": saves, "attack": attack, "landed": lan, "hyp": hyp}
    return team_seconds(M, S)


def death_states(M, EX, deaths):
    """On each death (`facts`): the dead player's state at the second before (C23's), and whether his team had a player on -16% or worse in their reach,
    or cut off with two or more in reach, then."""
    S = states(M, EX.F)
    st = M.st
    for e in deaths:
        a, td = e["id"], e["t"]
        if td >= M.over: continue
        u = int(td) - LAG
        tm = M.m.team(a)
        xs = [S[b][u] for b in st.players[tm] if 0 <= u < len(S[b]) and S[b][u] is not None]
        e.setdefault("facts", {}).update({"state": state_row(S, a, td), "team_dp16_in_reach": any(x[2] and x[3] >= REACH_N for x in xs),
                      "team_cut_off_in_reach": any(x[1] == 1 and x[3] >= REACH_N for x in xs), "team_in_a_fight": bool(xs)})


LEVEL_WIN = 20                 # c21_h44.py: 20 s windows over each stretch of level seconds ...
LEVEL_MIN = 10                 # ... a last window under 10 s dropped, unless the first kill falls in it (it is kept at any length) ...
LEVEL_GAP = 2                  # ... and a gap of 2 s or less with no death does not end a stretch
LEVEL_LEFT = 90                # a window with under 90 s left is kept apart (marked)
LEVEL_PRICE = "not read: the price is built after the records; join on the window's second (c21_h44.py cuts on the steady price's 40-60 band)"


def level_windows(M, lv, attempts):
    """Head 1a's level windows (c21_h44.py, the price band left out, R-460): stretches of level seconds (`level_seconds`; no death in the second),
    joined over gaps of LEVEL_GAP or less with no death, cut in LEVEL_WIN windows; a stretch the first death ends runs to the death. Each window:
    its start and end, under 90 s left or not, and for each team its damage dealers in range and its ratio at the start, its kill attempts begun
    (spikes and bursts, a pact kill left out) and those with two or more big hits inside 0.5 s, and kills and own deaths in it."""
    st, over = M.st, M.over
    dts = sorted((td, M.m.team(a)) for a in M.m.PL for td in st.death_times.get(a, ()) if td < over)
    no_death = lambda t0, t1: not any(t0 <= d < t1 for d, _ in dts)
    idx = {t: i for i, t in enumerate(lv["seconds"])}
    ok = [t for t in lv["seconds"] if no_death(t, t + 1)]
    strs = []
    for t in ok:
        if strs and (t == strs[-1][-1] + 1 or (t - strs[-1][-1] <= LEVEL_GAP + 1 and no_death(strs[-1][-1], t + 1))): strs[-1].append(t)
        else: strs.append([t])
    out = []
    for s_ in strs:
        s0, s1 = s_[0], s_[-1] + 1
        nxt = next((d for d, _ in dts if d >= s0), None)
        end = nxt + .01 if nxt is not None and nxt <= s1 + 1 else s1
        w0 = s0
        while w0 < end:
            w1 = min(w0 + LEVEL_WIN, end)
            killed = nxt is not None and w0 <= nxt < w1 + .01
            if w1 - w0 < LEVEL_MIN and not killed: break
            i = idx.get(w0)
            if i is None: i = idx[max(u for u in idx if u <= w0)]
            w = {"t0": w0, "t1": round(w1, 2), "under_90s_left": over - w0 < LEVEL_LEFT, "price_band": LEVEL_PRICE, "teams": {}}
            for tm in st.teams:
                T = lv["teams"][str(tm)]
                A_ = [x for x in attempts if x["tm"] == tm and not x.get("pact") and w0 <= x["t"] < w1]
                w["teams"][str(tm)] = {"in_range": T["in_range"][i], "ratio_met": T["ratio_met"][i] == "1", "attempts": len(A_),
                                       "two_big_hits": sum(1 for x in A_ if ((x.get("facts") or {}).get("landed") or {}).get("big_in_05", 0) >= 2),
                                       "kills": sum(1 for d, t2 in dts if w0 <= d < w1 + .01 and t2 == 3 - tm), "own_deaths": sum(1 for d, t2 in dts if w0 <= d < w1 + .01 and t2 == tm)}
            out.append(w)
            w0 += LEVEL_WIN
    return out


# ---- head 5: on every res cast (C20's record, c20_ex.py and c20.py; H46, hypotheses-7.md; H42, hypotheses-6.md; c24_h43b.py)
AEG_BEFORE_S = 3               # Aegis effects on the player resing read from 3 s before the cast to 3 s after (c20_ex.py)
INTR_WIN = (-1.0, 3.0)         # their interrupt skills thrown at him from 1 s before the cast to 3 s after its end (c20_ex.py)
FAKE_NEXT_S = 10               # a cancelled cast followed by another inside 10 s is a fake; else he gave up (c20.py)
UP_NEAR_S = 1.0                # a cancel within 1 s of his standing up is "stopped, he was up" (c20.py)
DREW = (-0.3, 1.0)             # a fake drew an interrupt: one of theirs thrown at him from 0.3 s before its start to 1 s after its end (c20.intr_at)
WAIT_READY_S = 5               # "did not wait": a living Aegis carrier had it within 5 s of ready (c20.py)
EIGHT_AFTER = (30, 60)         # the team back to eight alive at 30 and 60 s after a fast-spike kill (c24_h43b.py)
H46 = {"id": "H46", "verdict": "holds for the Aegis; for the fake his prediction is not shown",
       "words": "a real res cast with an Aegis on the player resing at the cast's start is interrupted about 26 points less, cancelled casts out (holds); "
       "a real cast after fakes is interrupted about 8 points more often and their ready interrupts in reach do not drop (his prediction, that the fake "
       "lets the real cast through, not shown); where a fake took the interrupter's last interrupt that can stop a res, the next cast was interrupted 32% "
       "against 74% (too few: 62 and 38)",
       "source": "docs/opus/hypotheses-7.md H46 (verdicts table P1 and P2; sections 2, 3 and 9.1 to 9.3); docs/fable/DIRECTION.md"}
H42 = {"id": "H42", "verdict": "no difference per cast on the Aegis monk, leans per death; holds on a backline monk against another player",
       "words": "a res on the Aegis monk against the other backline monk: no difference per cast (41.1% against 43.0% finished; held -1.6, -4.6 to +2.3), "
       "leans per death (47% against 52% resed with a res ready); a res on either backline monk finishes 4 to 6 points less often than on another "
       "player (holds); an Aegis already on the player resing +26.8 points finished (holds where it applies, about one res cast in ten); their ready "
       "interrupts in reach are a count beside it (finished 55, 39, 26% at 0, 1, 2 ready on the Aegis monk), not a verdict",
       "source": "docs/opus/hypotheses-6.md H42 (its verdict, the claims table and 'The three together')"}


def res_casts(M, EX, deaths, attempts=None):
    """Head 5 in place on each death record (`facts["res"]`): every res cast a team mate began on him while he lay dead (c20_ex.py's casts), each with
    its outcome and kind (c20.py: finished, interrupted, broken by death, stopped as he was up, a fake, gave up), the Aegis on the player resing (up at
    the cast's start, landed in its first second), his team's Aegis carriers (alive, distance, seconds to ready) and what C20 calls the wait, their
    ready interrupts in reach that can stop that res skill, their interrupt skills thrown at him, the interrupts landed, and the cancelled casts before
    it with whether each drew an interrupt. Beside them: whether he is a backline monk, and, where a fast spike killed him, his team back to eight at
    30 and 60 s."""
    import execution as X
    from forensics import _act
    from common import skill_row
    m, st, over = M.m, M.st, M.over
    F = EX.F
    F.casts()
    AEG = {}
    for a in m.PL:
        ag = [b for b in (m.A[a].get("bar") or []) if b and (skill_row(b, m.sk(b)) or {}).get("name", "").startswith("Aegis")]
        if ag: AEG[a] = (ag[0], F.sdata(ag[0]))
    isres = lambda sid: sid is not None and ((X.tag_of(F, sid) or {}).get("what") or "").startswith("resurrect")
    intr = {a: [(sid, F.sdata(sid), X.intr_kind(F.sdata(sid) or {})) for sid in (m.A[a].get("bar") or []) if sid and X.intr_kind(F.sdata(sid) or {}) is not None] for a in m.PL}
    intr_ids = {a: {s for s, _, _ in intr[a]} for a in m.PL}
    inst = collections.defaultdict(list)
    for e in F.ev:
        if e[1] == "ca" and e[4] is not None: inst[e[2]].append((e[0] / 10, e[4]))
    aeg_eff = collections.defaultdict(list)
    for e in m.o.get("effects") or []:
        if e[2] == "e" and e[0] is not None and F.sname(e[3]).startswith("Aegis"):
            aeg_eff[e[5]].append((e[0] / 10, (e[1] / 10) if e[1] is not None else 1e9, e[4]))
    killed = collections.defaultdict(list)
    for x in attempts or []:
        if x["killed"]: killed[x["id"]].append(x)
    for d in deaths:
        a, td = d["id"], d["t"]
        if td >= over: continue
        tm = m.team(a)
        rs = X.raised(EX, a, td)
        da = X.death_after(EX, a, td, rs)
        end = td + da["dead_s"]
        cs = []
        for h in st.players[tm]:
            if h == a: continue
            for c in F._by_agent.get(h, ()):
                if c[5] != a or c[3] is None or not isres(c[1]) or not (td < c[2] <= end + .05): continue
                t0, t1 = c[2], c[3]
                sd = F.sdata(c[1]); spell = "Spell" in (sd.get("type") or "")
                foes = [f for f in st.players[3 - tm] if st.alive(f, t0) and _far_d(F.dist(h, f, t0)) <= CAST_R]
                rdy_ok = [f for f in foes if any(F.ready(f, sid, s, t0, hands=False) for sid, s, k in intr[f] if k == "any" or (k == "spell" and spell))]
                carriers = []
                for b, (sid, s) in AEG.items():
                    if m.team(b) != tm or b == a: continue
                    lu = F.last_use(b, sid, t0 - .01); dd_ = F.dist(b, h, t0)
                    carriers.append({"who": m.roles[b], "self": b == h, "alive": bool(st.alive(b, t0)), "ready_in": round(max(0.0, lu + _act(s.get("recharge")) - t0), 1),
                                     "dist": None if dd_ is None else round(dd_), "in_cast_range": dd_ is not None and dd_ <= CAST_R})
                thrown = []
                for f in st.players[3 - tm]:
                    for y in F._by_agent.get(f, ()):
                        if y[5] == h and y[1] in intr_ids[f] and t0 + INTR_WIN[0] <= y[2] <= t1 + INTR_WIN[1]:
                            thrown.append({"by": m.roles[f], "s": round(y[2] - t0, 1), "e": round((y[3] or y[2]) - t0, 1), "how": y[4], "skill": F.sname(y[1])})
                    for u, sid in inst.get(f, ()):
                        if sid in intr_ids[f] and t0 + INTR_WIN[0] <= u <= t1 + INTR_WIN[1]:
                            thrown.append({"by": m.roles[f], "s": round(u - t0, 1), "e": round(u - t0, 1), "how": "instant", "skill": F.sname(sid), "untargeted": True})
                aeg = [(round(u0 - t0, 1), round(min(u1, 9999) - t0, 1)) for u0, u1, by in aeg_eff.get(h, ()) if u1 >= t0 - AEG_BEFORE_S and u0 <= t1 + AEG_BEFORE_S]
                cs.append({"by": m.roles[h], "skill": F.sname(c[1]), "spell": spell, "t0": round(t0, 1), "t1": round(t1, 1), "how": c[4],
                           "caster_died": any(t0 <= z <= t1 + .1 for z in st.death_times.get(h, ())), "aegis": aeg, "carriers": carriers,
                           "their_ready_interrupts": len(rdy_ok), "thrown": thrown,
                           "landed": [{"t": round(u - t0, 1), "by": m.roles[by] if by in m.PL else None, "skill": sk} for u, by, sk, _sk2, _tg, _ms in F.intr_on(h, t0 - .2, t1 + .5)]})
        cs.sort(key=lambda c: c["t0"])
        team_aegis = any(b in AEG for b in st.players[tm])
        for i, c in enumerate(cs):
            dur = c["t1"] - c["t0"]
            if c["how"] == "cancelled" and c["caster_died"]: k = "broken by death"
            elif c["how"] == "cancelled" and abs(c["t1"] - end) <= UP_NEAR_S and da["kind"] in ("raised", "base res"): k = "stopped, he was up"
            elif c["how"] == "cancelled": k = "fake" if any(c["t1"] < y["t0"] <= c["t1"] + FAKE_NEXT_S for y in cs[i + 1:]) else "gave up"
            elif c["how"] in ("interrupted", "hit while Dazed"): k = "interrupted"
            else: k = "finished"
            c["kind"] = k
            c["real"] = k in ("finished", "interrupted", "broken by death")
            A = c["aegis"]
            c["aegis_at_start"] = any(u0 <= 0 <= u1 for u0, u1 in A)
            c["aegis_first_second"] = any(u0 <= 1 and u1 >= 0 for u0, u1 in A)
            others = [q for q in c["carriers"] if not q["self"]]
            alive_o = [q for q in others if q["alive"]]
            if c["aegis_first_second"]: w = "waited"
            elif not c["carriers"]: w = "no carrier on the team" if not team_aegis else "could not: the carrier is the one dead"
            elif not others: w = "could not: the carrier is the one resing"
            elif not alive_o: w = "could not: carrier dead"
            elif min(q["ready_in"] for q in alive_o) <= WAIT_READY_S: w = "did not wait"
            else: w = "could not: Aegis 5 to 15 s from recharge" if min(q["ready_in"] for q in alive_o) <= 15 else "could not: Aegis over 15 s from recharge"
            c["wait"] = w
            c["drew"] = any(not e.get("untargeted") and DREW[0] <= e["s"] <= dur + DREW[1] for e in c["thrown"])
            c["fakes_before"] = [{"t0": y["t0"], "drew": y["drew"]} for y in cs[:i] if y["kind"] == "fake"]
        fast = None
        best = None
        for x in killed.get(a, ()):
            if x["t"] - 0.5 <= td <= x["t"] + (x["s"] or 0) + 1.5 and (best is None or abs(x["t"] + (x["s"] or 0) - td) < abs(best["t"] + (best["s"] or 0) - td)): best = x
        if best is not None: fast = ((best.get("facts") or {}).get("landed") or {}).get("big_in_05")
        eight = {f"{w} s": None if td + w > over else sum(1 for b in st.players[tm] if st.alive(b, td + w)) >= 8 for w in EIGHT_AFTER}
        hyp = [dict(H46, case="res casts")] if cs else []
        d.setdefault("facts", {})["res"] = {"monk": monk_kind(m, a) == "backline", "after": da["kind"], "dead_s": da["dead_s"], "casts": cs,
                                            "fast_spike": None if best is None else (fast or 0) >= 2, "killing_attempt_big_in_05": fast,
                                            "back_to_eight": eight if best is not None and (fast or 0) >= 2 else None, "hyp": hyp}


# ---- head 6: on every flag run, the runner's death penalty band (h5.py; H5)
H5 = {"id": "H5", "verdict": "holds", "words": "a runner on heavier death penalty dies on the run more and the flag gets in less",
      "size": {"-1 to -15": {"dies, points": 3.9, "flag in, points": -6.6}, "-16 to -30": {"dies, points": 7.6, "flag in, points": -9.2},
               "below -30": {"dies, points": 13.2, "flag in, points": -28.1}}, "unit": "against a runner at 0, held alike", "source": "docs/opus/hypotheses-1.md H5"}


def run_dp(M):
    """[{tm, leave, runner, dp, band, hyp}] every flag run as `tested.flag_runs` tells it (h4_ex.py's runs), with the runner's death penalty at the
    second he leaves (h5_ex.py) in H2's bands; kept on the match's record beside the flag record."""
    import tested
    m, st = M.m, M.st
    out = []
    for r in tested.flag_runs(M):
        a, t = r["runner"], r["leave"]
        v = float(st.morale(a, max(0, t)))
        b = tested._band(v)
        out.append({"tm": r["tm"], "team": m.tag[r["tm"]], "leave": t, "runner": m.roles[a], "how": r["how"], "dp": v, "band": b,
                    "hyp": [dict(H5, case=b)] if b in H5["size"] else []})
    return out


# ---- head 2: the 8 monk's run and the flag made ready (H1's spot; c22_ex.py, c22_3b.py, h1r.py, h1-flag-by-stand.md; c25_ex.py, c25.py)
H1_DEAD = 2                    # H1's spot: the first second two or more of their damage dealers (R-1036, R-1037) are dead at once
H1_PICK_S = 30                 # the call: who first picks up the team's flag in the next 30 s
H1_RESULTS_S = 90              # the direct results (R-1045) read over 90 s
JUST_CAPPED_S = 10             # the flag's state at the spot: "own cap just landed" within 10 s (c22_ex.py)
HOME_ZONES = ("own base", "own pit", "backside")
H1 = {"id": "H1", "verdict": "holds", "words": "two of their damage dealers dead: staying to kill, or running the flag on the 8 monk, kills more than running it on "
      "a damage dealer; the 8 monk's flag result is read by who held the stand", "source": "docs/opus/hypotheses-1.md H1; docs/opus/h1-flag-by-stand.md"}
SPARE_GROUPS = ("lying within the stand's range", "in hands, within the stand's range", "in hands, outside home and the stand's range",
                "held at home (base, backside, own pit)", "lying at home (base, backside, own pit)", "lying elsewhere", "none taken up")   # c25.py


def _where(M, tm, p):
    """Where a point lies for team tm: straight distance to the hall's flag stand, walked to the stand and to the own spawn, and the zone (hall.zone)."""
    if not p: return None
    st, hall = M.st, M.hall
    ws = hall.walk(p, hall.stand); wo = hall.walk(p, M.spawn[tm]) if M.spawn.get(tm) else None
    return {"d_stand": round(math.hypot(p[0] - hall.stand[0], p[1] - hall.stand[1])), "w_stand": None if ws is None else round(ws),
            "w_spawn": None if wo is None else round(wo), "zone": hall.zone(p, st.side[tm]) if tm in st.side else None}


def _place(w, carried):
    """C25's seven groups for a flag's place (by the stand within common.STAND_R; at home: own base, backside, own pit)."""
    from common import STAND_R
    if w is None: return None
    near = w["d_stand"] is not None and w["d_stand"] < STAND_R
    home = w.get("zone") in HOME_ZONES
    if carried: return SPARE_GROUPS[1] if near else SPARE_GROUPS[3] if home else SPARE_GROUPS[2]
    return SPARE_GROUPS[0] if near else SPARE_GROUPS[4] if home else SPARE_GROUPS[5]


def h1_spot(M, C=None):
    """Head 2 at H1's spot, for each team: the second, their damage dealers dead, the flag's state, who took the flag in the next 30 s (the 8 monk: party
    slot 8 and a backline monk by his bar, R-698; a damage dealer, the usual flagger among them, R-1037; nobody; or another), who held the stand at the
    pickup (state.stand_owner) and every direct result in 90 s (R-1045). A pickup with the stand not the running team's is a run; with the stand the
    running team's it is a flag made ready, stored with where the flag was put down or where it was carried at 90 s (C25's groups: a flag in hands by
    the stand is the stand fight, apart) and the seconds from the pickup."""
    import tested
    from phases import healer
    C = C or tested._Ctx(M)
    m, st, over, T = M.m, M.st, M.over, M.T
    slot = tested._slots(M)
    Pt = lambda a, t: M.P[a][min(max(int(t), 0), T)]
    carried = collections.Counter()
    for c in st.carries: carried[c["a"]] += max(0.0, (c["e"] or c["s"]) - c["s"])
    top = {tm: max(st.players[tm], key=lambda a: carried[a]) for tm in st.teams}
    isd = lambda a: not healer(m, a) and m.A[a].get("p") != "Ritualist"
    lives = M.flag_lives()
    caps = sorted(st.caps)
    def died_near(a, s_, e_): return any(s_ <= u <= e_ for u in st.death_times.get(a, ()))
    out = []
    for tm in st.teams:
        foe = 3 - tm
        dmg = [a for a in st.players[foe] if isd(a)]
        prev = 0
        for t in range(0, int(over)):
            n = sum(1 for a in dmg if not st.alive(a, t))
            if n >= H1_DEAD and prev < H1_DEAD:
                life = next((L for L in lives if L["team"] == tm and L["start"] <= t <= (L["end"] if L["end"] is not None else over)), None)
                flag = "own cap just landed" if any(t - JUST_CAPPED_S <= c <= t for c, h in caps if h == tm) else "a runner already out" if life is not None else "at the spawn"
                new = sorted((c[1], c[0], i, j) for i, L in enumerate(lives) if L["team"] == tm for j, c in enumerate(L["carries"]) if t <= c[1] <= t + H1_PICK_S)
                car = new[0][1] if new else None
                if car is None: took = "nobody"
                elif slot.get(car) == 8 and monk_kind(m, car) == "backline": took = "the 8 monk"
                elif slot.get(car) == 8 and healer(m, car): took = "a healing ritualist in slot 8"
                elif isd(car): took = "a damage dealer"
                elif car == top[tm]: took = "the usual flagger (not a damage dealer)"
                else: took = "another player"
                x = {"tm": tm, "t": t, "their_damage_dead": n, "flag": flag, "took": took, "carrier": None if car is None else m.roles[car],
                     "left_s": round(over - t), "results_90s": tested.direct(C, tm, t, t + H1_RESULTS_S), "hyp": [dict(H1, case=took)]}
                if x["results_90s"] is None: x["results_not_read"] = "fewer than 90 s left (R-460)"
                if car is not None:
                    cs, _, i, j = new[0]
                    L = lives[i]; ce = L["carries"][j][2]
                    own, since = st.stand_owner(cs)
                    holder = "running team" if own == tm else "other team" if own == foe else "nobody"
                    x["pickup"] = {"t": cs, "stand_held_by": holder, "held_since": since}
                    x["counts_as"] = "a flag made ready" if holder == "running team" else "a run"
                    if holder == "running team":
                        end = min(t + H1_RESULTS_S, over)
                        if ce is not None and ce <= end:
                            dead = died_near(car, ce - 1.5, ce + 1.5) or not st.alive(car, ce + 1)
                            capped = L["how"] == "captured" and L.get("capper") == car and L["end"] is not None and abs(L["end"] - ce) <= 1
                            w = _where(M, tm, Pt(car, ce))
                            x["made_ready"] = {"end": "flag in" if capped else "runner died carrying" if dead else "put down", "after_s": round(ce - cs, 1),
                                               "where": w, "place": None if capped or dead else _place(w, False)}
                        else:
                            w = _where(M, tm, Pt(car, end))
                            x["made_ready"] = {"end": "still carrying at 90 s" if end == t + H1_RESULTS_S else "the match ended", "after_s": round(end - cs, 1),
                                               "where": w, "place": _place(w, True)}
                        if x["made_ready"]["place"] == SPARE_GROUPS[1]: x["made_ready"]["stand_fight"] = True
                out.append(x)
            prev = n
    return out


def stand_losses(M):
    """Head 2 at every stand loss (the observer's stand captures, st.caps, taken by the other team): where the losing team's spare flag was at that
    second (C25's seven groups), and the seconds to its own flag in again (None when it never got one in)."""
    m, st, over, T = M.m, M.st, M.over, M.T
    Pt = lambda a, t: M.P[a][min(max(int(t), 0), T)]
    lives = M.flag_lives()
    caps = sorted(st.caps)
    out = []
    for k, (ct, h) in enumerate(caps):
        prevown = caps[k - 1][1] if k else None
        if prevown is None or prevown == h: continue
        tm = prevown
        L = next((L for L in lives if L["team"] == tm and L["start"] <= ct and (L["end"] is None or L["end"] > ct)), None)
        fl = {"state": "none taken up", "place": SPARE_GROUPS[6]}
        if L is not None:
            cl_ = [c for c in L["carries"] if c[1] <= ct]
            if cl_:
                c = cl_[-1]
                if c[2] is None or c[2] > ct:
                    w = _where(M, tm, Pt(c[0], ct)); fl = {"state": "carried", "by": m.roles[c[0]], "since": c[1], "where": w, "place": _place(w, True)}
                else:
                    w = _where(M, tm, Pt(c[0], c[2])); fl = {"state": "lying", "by": m.roles[c[0]], "since": c[2], "where": w, "place": _place(w, False)}
        if fl.get("where", 1) is None: fl["place_not_read"] = "the player's position at that second is not in the track"
        nxt = next((cc for cc, hh in caps if hh == tm and cc > ct), None)
        out.append({"tm": tm, "t": ct, "held_since": caps[k - 1][0], "spare_flag": fl, "flag_in_again_s": None if nxt is None else round(nxt - ct, 1)})
    return out


# ---- head 7: the ratio (common.can_kill, R-457 with R-462; hypotheses-6.md H41, c18_ex.py, c18m.py)
H41 = {"id": "H41", "verdict": "holds at the main fight, at our split, defending a split, and with their monks drawn to our split",
       "words": "the damage dealers on one side against the backline monks on the other decide which group gets the kill: at our split the ratio met "
       "kills +0.22 a minute (held; was a lean), defending a split +0.39; a team whose main fight has the better ratio, because the other team's monks "
       "are drawn to its split, kills (C18's holds stands: T2's -0.10 was withdrawn by T2b, -0.006 with our main fight's size held)",
       "source": "docs/opus/hypotheses-6.md H41; T2 (docs/fable/DIRECTION.md 'T1, T2 and C40 read', notes fa25-read-t1-t2-c40.md and t2-ratio-kills.md); "
       "T2b (docs/fable/DIRECTION.md 'T2b, T6, T10, C42 read')"}
JOBS = ("ours", "both meet", "neither meets", "theirs")


def ratio_job(dmg_k, mon_k, dmg_o, mon_o):
    """The job to kill (R-457 with R-462; c18m.job): a side has it when it meets its ratio (common.can_kill) and the other does not, or when it faces no
    backline monk. One of JOBS, from the first side's view."""
    from common import can_kill
    a, b = can_kill(dmg_k, mon_o), can_kill(dmg_o, mon_k)
    jk, jo = mon_o == 0 or (a and not b), mon_k == 0 or (b and not a)
    if jk and not jo: return "ours"
    if jo and not jk: return "theirs"
    if (jk and jo) or (a and b): return "both meet"
    return "neither meets"


def main_counts(M, tm, t, carrier_out=True, t_end=None):
    """[damage dealers (R-457: not a backline monk), backline monks] of team tm's main team (R-335; `Moments.main_alive`, its living players; item 14c)
    at second t (c18_ex.py's samples). A weapon character
    carrying a flag is out of the damage count (R-1064), by the second (R-1077): with t_end, out when he carries for the greater part of t to t_end;
    carrier_out=False gives the count before it (`main_damage_all`)."""
    if _by_main_team():
        u = min(max(int(t), 0), M.T)
        g = M.main_alive(tm, u)
    else:                                                 # the largest group, as before the fights switch
        u = min(max(int(t), 0), len(M.MAIN[tm]) - 1)
        g = M.MAIN[tm][u] or frozenset()
    mk = sum(1 for a in g if monk_kind(M.m, a) == "backline")
    if not carrier_out: return [len(g) - mk, mk]
    return [len(g) - mk - (carriers_out_over(M.m, M.st, g, u, t_end) if t_end is not None else carriers_out(M.m, M.st, g, u)), mk]


def ratio_plays(M, plays):
    """Head 7 in place (`facts` = {"ratio": ...}): on every split play (both sides; jobs.py's own counts in `beside`) the job at the split (this side's
    damage against the other side's monks there) and at the main fight (the split and its defenders left out, at the phase's middle), and whether the
    defence put more backline monks on the split than it brought (their monks drawn to the split); on every numbers play, the job at the main fight at
    its start (the main team of R-335, `Moments.main_alive`; item 14c). A main group with nobody in it is not read."""
    for p in plays:
        b = p.get("beside") or {}
        if p["play"] == "split" and "split" in b and "defence" in b and isinstance(b.get("main"), dict):
            (sd, sm), (dd, dm) = b["split"], b["defence"]
            own, th = b["main"]["own"], b["main"]["theirs"]
            att = p.get("side") == "attacker"
            r = {"at_split": ratio_job(sd, sm, dd, dm) if att else ratio_job(dd, dm, sd, sm), "split": [sd, sm], "defence": [dd, dm],
                 "main": {"own": own, "theirs": th},
                 "monks_drawn": dm > sm, "monks_drawn_side": "theirs, to our split" if att else "ours, to their split"}
            if min(own[0] + own[1], th[0] + th[1]) > 0: r["at_main"] = ratio_job(own[0], own[1], th[0], th[1])
            else: r["at_main_not_read"] = "a main team with nobody in it"
            r["hyp"] = [dict(H41, case=f"at the split {r['at_split']}" + (f", at the main fight {r['at_main']}" if "at_main" in r else "") + (", monks drawn" if r["monks_drawn"] else ""))]
            p.setdefault("facts", {})["ratio"] = r
        elif p["play"] == "numbers":
            tm = p["tm"]
            te = p.get("numbers_end", p["t0"])                            # the play's seconds (R-1077: a carrier read over the play, as jobs.py's kill_on)
            own, th = main_counts(M, tm, p["t0"], t_end=te), main_counts(M, 3 - tm, p["t0"], t_end=te)
            r = {"main": {"own": own, "theirs": th}, "at": p["t0"], "main_damage_all": {"own": main_counts(M, tm, p["t0"], False)[0], "theirs": main_counts(M, 3 - tm, p["t0"], False)[0]}}
            if min(sum(own), sum(th)) > 0: r["at_main"] = ratio_job(own[0], own[1], th[0], th[1]); r["hyp"] = [dict(H41, case=f"at the main fight {r['at_main']}")]
            else: r["at_main_not_read"] = "a main group with nobody in it"; r["hyp"] = []
            p.setdefault("facts", {})["ratio"] = r
    return plays


# ---- head 8: in their base at their base res (c3_ex.py, c3_res.py's H22 pool, c12_h22.py)
DUE_BEFORE_S = 20              # a player due at the res: dead from 20 s before it, up by 3 s after (c3_ex.py)
UP_AFTER_S = 3
IN_BASE_AT = (-20, -16)        # the team up's main team half or more in their base at R-20 and R-16 ...
DUE_N = 2                      # ... with two or more of theirs due (c3_res.py's H22)
AFTER_S = 60                   # what followed: the 60 s after the res (c12_h22.py)
BASE_KINDS = ("pit", "base", "front door", "back door")
H22 = {"id": "H22", "verdict": "a count, too few as a comparison, for good", "words": "in their base as their base res comes: stay or step out",
       "source": "kit c12_h22.py (fa16-his-eleven-points.md, point 11); docs/opus/coverage-1.md"}


def base_res_stay(M, plays=None):
    """Head 8: at each base res with two or more of a team due, the other team's main team (Moments.main_team, the living) half or more in that team's
    base (pit, base, front or back door on its side) at 20 and 16 s before: stayed (half or more still there at the res) or stepped out, and what
    followed in the 60 s after (kills, own deaths, their NPCs and pit NPCs; not read past the match's end). Set also on the numbers play of the team in
    the base that covers the res, if one does (`facts["base_res"]`). No call is named (H22: a count only)."""
    from tested import PIT
    m, st, over, T, AL = M.m, M.st, M.over, M.T, M.AL
    ci = lambda t: min(max(int(t), 0), T)
    npcs = M._npc_deaths()
    dts = sorted((td, m.team(a)) for a in m.PL for td in st.death_times.get(a, ()) if td < over)
    def inside(tm, t):
        t = ci(t); ids = [a for a in M.main_team(tm, t) if AL[a][t]]
        if not ids: return None
        other = st.side.get(3 - tm)
        return sum(1 for a in ids if (lambda k, s_: s_ == other and k in BASE_KINDS)(*M.place_at(a, t))), len(ids)
    out = []
    for R in st.res_marks(over - 1):
        for X in st.teams:
            due = [a for a in st.players[X] if not st.alive(a, R - 1) and st.alive(a, R + UP_AFTER_S) and not st.alive(a, R - DUE_BEFORE_S)]
            if len(due) < DUE_N: continue
            Y = 3 - X
            pre = [inside(Y, R + d) for d in IN_BASE_AT]
            if not all(v is not None and v[0] * 2 >= v[1] for v in pre): continue
            at = inside(Y, R)
            x = {"tm": Y, "t": R, "their_due": len(due), "at_res": None if at is None else {"in_their_base": at[0], "main_team": at[1]},
                 "hyp": [dict(H22, case="")]}
            if at is None: x["not_read"] = "no living main team at the res"
            else: x["stayed"] = at[0] * 2 >= at[1]; x["hyp"][0]["case"] = "stayed" if x["stayed"] else "stepped out"
            if R + AFTER_S <= over:
                w = lambda t: R <= t < R + AFTER_S
                x["after_60s"] = {"kills": sum(1 for t, tm in dts if tm == X and w(t)), "own_deaths": sum(1 for t, tm in dts if tm == Y and w(t)),
                                  "their_npcs": sum(1 for t, tm, kd in npcs if tm == X and w(t)), "their_pit": sum(1 for t, tm, kd in npcs if tm == X and kd in PIT and w(t))}
            else: x["after_not_read"] = "fewer than 60 s left (R-460)"
            if plays is not None:
                p = next((p for p in plays if p["play"] == "numbers" and p["tm"] == Y and p.get("numbers_side") == "up" and p["t0"] <= R <= (p.get("t1") if p.get("t1") is not None else over)), None)
                x["on_numbers_play"] = p is not None
                if p is not None: p.setdefault("facts", {})["base_res"] = {k: v for k, v in x.items() if k != "on_numbers_play"}
            out.append(x)
    return out


# ---- head 9a: a resign (docs/opus/resigns-1.md, mark B; kit c15_ex.py, c15.py)
RESIGN_NO_DAMAGE_S = 5         # mark B: no damage on the Lord (gvg.report's Lord record, R-632) in the 5 s before his death ...
END_28 = 1678                  # ... with the 28:00 ends apart: the result (Moments.over) at 1,678 s or later


def resign_mark(M, _c={}):
    """Head 9a, the match's record: the team that resigned by mark B, or None. A Lord cannot die of no damage: his death with none recorded in the 5 s
    before is a resign. Read once a match (cached by match id)."""
    m, st = M.m, M.st
    rid = m.o["meta"]["id"]
    if rid in _c: return _c[rid]
    L = m.extras().lord_record()
    lords = {v["team"]: a for a, v in st.geo.npcs.items() if v.get("kind") == "guild_lord" and v.get("team") in st.teams}
    out = {"resigned": None, "end_28": M.over >= END_28, "lords": {}}
    for tm in st.teams:
        la = lords.get(tm); ld = st.npc_dead.get(la) if la is not None else None
        if ld is None: continue
        d5 = round(L.damage(tm, ld - RESIGN_NO_DAMAGE_S, ld))
        out["lords"][str(tm)] = {"died": round(ld, 1), "damage_5s": d5}
        if not out["end_28"] and d5 == 0: out["resigned"] = tm
    _c.clear(); _c[rid] = out
    return out


def death_attempt(attempts, pressure, deaths):
    """On each death (`facts["attempt"]`): the kill attempt that killed him, as the engine's death account finds it (execution.deaths: a killed spike or
    burst ending within 0.3 s of the death, else a killed pressure attempt ending within 0.3 s), its kind and first second; none where neither did
    (the engine's own fallback, the first thing landed after he was last above the line)."""
    for d in deaths:
        r = max((r for r in attempts if r["killed"] and r["tm"] == 3 - d["tm"] and r["id"] == d["id"] and abs(r["t"] + r["s"] - d["t"]) <= 0.3), key=lambda r: r["t"], default=None)
        if r is None: r = next((q for q in (pressure or ()) if q["killed"] and q["id"] == d["id"] and abs(q["t"] + q["s"] - d["t"]) <= 0.3), None)
        d.setdefault("facts", {})["attempt"] = {"kind": "none (the engine's fallback)"} if r is None else {"kind": attempt_kind(r), "t": r["t"]}


# ---- head 1b: the kind of build (C33's kit: his labels and rule C, data/build_kinds.json; C30's rule B as the check; Fable Analysis 19's Part 2 A)
BK_SPLIT_SHARE = 0.5           # rule B (c30/ruleB.py): split out for half the match or more ...
BK_SPLIT_NPC = 4               # ... or four NPCs or more killed on splits of two or more: split-like
BK_FEW_KILLS = 5               # under five kills: too few kills to read
BK_FAST = (0.3, 0.25)          # three in ten kills from 90% health to dead in 3 s or less, and a quarter after two or more big hits in 0.5 s: spike-like
BK_LOW3 = 0.25                 # their three or more under 75% for a quarter of the main fight ...
BK_PRESS = (0.4, 15)           # ... or four in ten kills neither a spike nor a burst with a median of 15 s from 90% to dead: pressure-like
BK_KILL_WIN = (0.5, 1.0)       # a kill is the latest killed attempt on him from 0.5 s before its start to 1 s after its end (c30/feat.py)
BK_FULL_BACK = 120             # 90% health looked for up to 120 s back, a second at a time (c30_ex.py)
BK_SPREAD = (30, 2)            # the main fight's health spread from 0:30, every 2 s (c30_ex.py)
_BK = {}


def _bk_file():
    if "doc" not in _BK:
        import json, os
        from common import REPO
        _BK["doc"] = json.load(open(os.path.join(REPO, "data", "build_kinds.json"), encoding="utf-8"))
        sk = json.load(open(os.path.join(REPO, "data", "skills.json"), encoding="utf-8"))["skills"]
        tm_ = json.load(open(os.path.join(REPO, "data", "template_id_map.json"), encoding="utf-8")).get("pvp_to_template", {})
        _BK["sk"], _BK["inv"] = {s["id"]: s for s in sk}, {int(v): int(k) for k, v in tm_.items()}
        _BK["byname"] = {}
        for s in sk: _BK["byname"].setdefault(s["name"].replace(" (PvP)", ""), s)
    return _BK["doc"]


def _bk_name(i):
    """A bar's skill by name (gvg.report sometimes records a split skill by its original id, CLAUDE.md: read as its PvP id)."""
    if i not in _BK["sk"] and i in _BK["inv"]: i = _BK["inv"][i]
    s = _BK["sk"].get(i)
    return s["name"].replace(" (PvP)", "") if s else str(i)


def _bk_type(n): return (_BK["byname"].get(n) or {}).get("type") or ""
def _bk_elite(n): return bool((_BK["byname"].get(n) or {}).get("elite"))


def _bk_test(c, ps, doc):
    """One test of rule C (rules_c.json's own: c30/rulec.py) on the team's players [{p, bar (names), bm}]."""
    k = c[0]
    bm = sum(1 for p in ps if p["bm"])
    front = sum(1 for p in ps if p["p"] in doc["frontliners"] and not p["bm"])
    if k == "bars": return sum(1 for p in ps if set(c[1]) & set(p["bar"])) >= c[2]
    if k == "prof": return c[2] <= sum(1 for p in ps if p["p"] == c[1]) <= c[3]
    if k == "bm": return c[1] <= bm <= c[2]
    if k == "hexmn": return sum(1 for p in ps if p["p"] in ("Mesmer", "Necromancer") for n in p["bar"] if "hex" in _bk_type(n).lower()) >= c[1]
    if k == "bowshare":
        rs = [{n for n in p["bar"] if _bk_type(n) == "Bow Attack"} for p in ps if p["p"] == "Ranger"]
        best = max([1 + sum(1 for j, b in enumerate(rs) if j != i and len(a & b) >= 2) for i, a in enumerate(rs)] or [0])
        return (best if best >= 2 else 0) >= c[1]
    if k == "mesnec": return sum(1 for p in ps if p["p"] in ("Mesmer", "Necromancer") and not p["bm"]) >= c[1]
    if k == "frontmax": return front <= c[1]
    if k == "front": return front >= c[1]
    if k == "suprit": return sum(1 for p in ps if p["p"] == "Ritualist" and not p["bm"] and set(doc["support_ritualist_skills"]) & set(p["bar"])) >= c[1]
    raise ValueError(f"data/build_kinds.json: a test the reading does not know: {c} (R-460)")


def rule_kind(ps, doc=None):
    """Rule C on one team (c30/rulec.py's rule_c2): (kind, variant, backed, rule number, alternative) of the first rule and alternative that holds,
    or (None, "", False, None, None)."""
    doc = doc or _bk_file()
    for ri, r in enumerate(doc["rules"]):
        for i, alt in enumerate(r["when"]):
            if all(_bk_test(c, ps, doc) for c in alt): return r["kind"], r["variant"], r.get("backed", [False] * 9)[i], ri + 1, i
    return None, "", False, None, None


def _bk_beh(M, attempts, tm):
    """C30's rule B measures of what team tm did in this match (c30_ex.py, c30/feat.py, c30/tab.py), and its reading."""
    m, st = M.m, M.st
    over, en = M.over, 3 - tm
    PL = [a for t_ in st.teams for a in st.players[t_]]
    def hp(a, t):
        sn = m.snap(a, round(t * 10)) or {}
        return sn.get("hp"), sn.get("st")
    kills = []
    for e in m.o.get("ev") or []:
        if e[1] == "dt" and e[2] in PL and m.team(e[2]) == en and e[0] / 10 < over:
            a, t = e[2], e[0] / 10
            full, u = None, t - 1
            while u > max(t - BK_FULL_BACK, -1):
                h, s_ = hp(a, u)
                if s_ == "d": break
                if h is not None and h >= 90: full = u; break
                u -= 1
            kills.append((a, round(t, 1), None if full is None else round(t - full, 1)))
    killed = [x for x in attempts if x.get("killed") and x["tm"] == tm]
    sp = collections.Counter()
    for a, t, _ in kills:
        x = max((x for x in killed if x["id"] == a and x["t"] - BK_KILL_WIN[0] <= t <= x["t"] + x["s"] + BK_KILL_WIN[1]), key=lambda x: x["t"], default=None)
        n05 = None if x is None else ((x.get("facts") or {}).get("landed") or {}).get("big_in_05")
        sp["none" if x is None else "3+" if (n05 or 0) >= 3 else "2" if n05 == 2 else "1"] += 1
    full = [f for _, _, f in kills if f is not None]
    low3 = []
    for t in range(BK_SPREAD[0], min(int(over), M.T), BK_SPREAD[1]):
        mains = {t_: {a for a in M.main_team(t_, t) if M.AL[a][t]} for t_ in st.teams}
        if not all(mains.values()): continue
        fs = [g for g in M.fights(t) if g["n"][1] and g["n"][2] and all(len(g["ids"][t_] & mains[t_]) * 2 >= len(mains[t_]) for t_ in st.teams)]
        if not fs: continue
        hs = [h for h in (hp(a, t)[0] for a in st.players[en] if st.alive(a, t)) if h is not None]
        if len(hs) >= 6: low3.append(1 if sum(1 for h in hs if h < 75) >= 3 else 0)
    spl = [r for r in M.attempts() if r.get("kind") == "split" and int(r.get("tm")) == tm]
    def _ivs(r):                                             # the stretches a record has a player on it (his own spells where the record keeps them, step 6a; the first from its leaving)
        zs = sorted(tuple(z) for q in r["members"] for z in (q.get("spans") or ())) if all(q.get("spans") for q in r["members"]) else []
        if not zs: return [(float(r["t0"]), min(float(r["t1"]), over))]
        return [(float(r["t0"]) if i_ == 0 else float(s_), min(float(e_), over)) for i_, (s_, e_) in enumerate(zs) if (float(r["t0"]) if i_ == 0 else s_) <= over]
    iv = sorted(z for r in spl if (r.get("size") or 0) >= 2 and r.get("t1") is not None for z in _ivs(r))
    out_s, cur = 0.0, None
    for a, b in iv:
        if cur and a <= cur[1]: cur[1] = max(cur[1], b)
        else:
            if cur: out_s += cur[1] - cur[0]
            cur = [a, b]
    if cur: out_s += cur[1] - cur[0]
    k = len(kills)
    g = {"kills": k, "after_3_big_hits": sp["3+"], "after_2": sp["2"], "after_1": sp["1"], "neither_spike_nor_burst": sp["none"],
         "fast": None if not full else round(sum(1 for f in full if f <= 3) / len(full), 3),
         "full_median": None if not full else sorted(full)[len(full) // 2] if len(full) % 2 else (sorted(full)[len(full) // 2 - 1] + sorted(full)[len(full) // 2]) / 2,
         "their_3_under_75": None if not low3 else round(sum(low3) / len(low3), 3),
         "split_share": round(out_s / over, 3), "split_npcs": sum(len([n for n in (r.get("npcs") or []) if n != "guild lord"]) for r in spl if (r.get("max") or 0) >= 2)}
    sh23 = (sp["3+"] + sp["2"]) / k if k else None
    shn = sp["none"] / k if k else None
    if g["split_share"] >= BK_SPLIT_SHARE or g["split_npcs"] >= BK_SPLIT_NPC: b = "split-like"
    elif k < BK_FEW_KILLS: b = "too few kills"
    elif g["fast"] is not None and g["fast"] >= BK_FAST[0] and sh23 >= BK_FAST[1]: b = "spike-like"
    elif (g["their_3_under_75"] or 0) >= BK_LOW3 or (shn >= BK_PRESS[0] and (g["full_median"] or 0) >= BK_PRESS[1]): b = "pressure-like"
    else: b = "neither"
    return b, g


def build_kinds(M, attempts):
    """Each team's kind of build on the match's record (`build_kind`, by team), from data/build_kinds.json (C33's kit, c33/job3.py and final.py): his team
    label, his line-up label, his group label, the same line-up as a team he labelled, else rule C, else not placed (counted, never defaulted, R-460);
    `check` is rule B's reading of what it did in this match and never changes the kind. gvg.report's record of the match is where the bars are: a
    match without one stops the reading (R-460)."""
    import eventlayer
    doc = _bk_file()
    m = M.m; rid = m.o["meta"]["id"]
    rec = eventlayer._match_players(rid)
    if not rec: raise ValueError(f"facts.build_kinds: no gvg.report record of match {rid} in data/matches: the bars are not known (R-460)")
    date = next((r_.get("date") for r_ in [_bk_rec(rid)] if r_), None) or ""
    al = doc["guild_aliases"]
    def ours(tag, tg): return tag == tg or tag in al.get(tg, ())
    KN, e8 = doc["kind_names"], doc["eight_v_eight"]
    out = {}
    for tm in M.st.teams:
        tag = m.tag.get(tm)
        agents = {m.A[a].get("n"): a for a in m.PL if m.team(a) == tm}
        ps = []
        for x in sorted((p for p in rec if p.get("team") == tm), key=lambda p: p.get("pos") or 0):
            a = agents.get(x.get("n"))
            if a is None: raise ValueError(f"facts.build_kinds: {x.get('n')} ({tag}) of {rid} is in data/matches but not in the replay: his backline monk reading is not known (R-460)")
            ps.append({"p": x.get("p"), "bar": [_bk_name(i) for i in x.get("bar") or [] if i], "bm": monk_kind(m, a) == "backline", "full": bool(x.get("full"))})
        if not ps: raise ValueError(f"facts.build_kinds: team {tm} of {rid} has no players in data/matches (R-460)")
        bm = sum(1 for p in ps if p["bm"])
        whole = all(p["full"] for p in ps)
        dmg = [a for a in agents.values() if monk_kind(m, a) != "backline"]
        bkey = " + ".join(sorted(f"{m.A[a].get('p')} {next((_bk_name(i) for i in m.A[a].get('bar') or [] if i and _bk_elite(_bk_name(i))), '-')}" for a in dmg)) + f" | {8 - len(dmg)} backline"
        rk, rv, backed, rn, ralt = rule_kind(ps, doc)
        lab = next((x for x in doc["labels"] if x["rid"] == rid and ours(tag, x["tag"])), None)
        ll = next((x for x in doc["lineup_labels"] if x["key"] == bkey), None)
        gl = next((g for g in doc["group_labels"] if any(r_ == rid and ours(tag, t_) for r_, t_ in g["members"])), None)
        sim = None
        if not (lab or ll or gl):
            st_ = (bm, sorted(p["p"] for p in ps if not p["bm"]))
            sg = {(p["p"], n) for p in ps if not p["bm"] for n in p["bar"]}
            for x in doc["labelled_lineups"]:
                if not ours(tag, x["guild"]) or x["month"] != date[:7] or (x["backline_monks"], x["professions"]) != st_: continue
                s0 = {tuple(y) for y in x["skills"]}
                j = len(sg & s0) / len(sg | s0) if sg | s0 else 0
                if j >= doc["same_lineup_share"] and (sim is None or j > sim[0]): sim = (j, x)
        if lab: k, v, told = lab["kind"], lab["variant"], "his label"
        elif ll: k, v, told = ll["kind"], ll["variant"], f"his line-up label (group {ll['group']})"
        elif gl: k, v, told = gl["kind"], gl["variant"], f"his group label ({gl['group']})"
        elif sim: k, v, told = sim[1]["kind"], sim[1]["variant"], f"the same line-up as his label ({sim[1]['report'][:8]} {sim[1]['guild']}, {sim[0]:.2f} of skills shared)"
        elif rk is None: k, v, told = "", "", "no rule holds"
        elif rk == "balanced": k, v, told = "balanced", "", "no signature found" + (f" (the balanced leftover, {doc['leftover']['tier']}: his yes)" if doc.get("leftover") else "")
        else: k, v, told = rk, rv, f"rule C {rn} ({'he backed it' if backed is True else 'he partly backed it' if backed == 'half' else 'he has not seen it'})"
        if k and not v and rk == k: v = rv
        kind = KN[k]
        if told.startswith("no signature found") and not whole and doc.get("partly_seen_without_signature"):
            kind, v, told = doc["partly_seen_without_signature"], "", "bars partly seen and no signature (rule C would read balanced)"
        b, g = _bk_beh(M, attempts, tm)
        ev = e8.get(k) if k else None
        out[str(tm)] = {"kind": kind, "variant": v or "none",
                        "eight_v_eight": ev if isinstance(ev, bool) else "not said (his grouping leaves it out)",
                        "backline_monks": bm, "told_from": told, "bars_seen_whole": whole, "lineup": bkey,
                        "rule_c": {"kind": KN.get(rk or "", doc["not_placed"]), "variant": rv or "none", "rule": rn, "alternative": ralt, "backed": backed},
                        "check": b, "check_measures": g}
    return out


def _bk_rec(rid, _c={}):
    """gvg.report's record of the match (data/matches), for its date."""
    if not _c:
        import glob, json, os
        from common import REPO
        for f in glob.glob(os.path.join(REPO, "data", "matches", "20*.json")):
            for r in json.load(open(f, encoding="utf-8")): _c[r["id"]] = {"date": r.get("date")}
    return _c.get(rid)


def add(M, EX, attempts, deaths, plays=None, recs=None, pressure=None):
    """Every head of the round built so far, in place; returns what goes on the match's record."""
    out = {"resign": resign_mark(M)}
    if attempts is not None:
        out["easy_target_seconds"] = attempt_facts(M, EX, attempts, pressure=pressure)
        if deaths is not None: death_attempt(attempts, pressure, deaths)
        out["attempts_by_team"] = team_attempts(M, attempts)
    out["level_seconds"] = level_seconds(M, EX)
    out["level_windows"] = level_windows(M, out["level_seconds"], attempts or [])
    if deaths is not None:
        death_states(M, EX, deaths)
        res_casts(M, EX, deaths, attempts)
    out["flag_run_dp"] = run_dp(M)
    out["h1_spot"] = h1_spot(M)
    out["stand_losses"] = stand_losses(M)
    if plays is not None: ratio_plays(M, plays)
    out["base_res_in_their_base"] = base_res_stay(M, plays)
    out["build_kind"] = build_kinds(M, attempts or [])
    return out
