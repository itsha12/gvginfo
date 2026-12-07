"""The kill to make, as terms and a measured rate (round 5, item 11; R-1084; brief-r5-11, Fable Analysis 27, 7 December 2026). A stored record
only: no play reads it, and no play's job, call or result changes (R-496). This is the reading's own module.

Denning (7 December): the ratios "aren't clean and it depends on actual players"; "2 damage can kill 1 monk if his energy is low OR if the monk's
players are outnumbered"; five on three kills "MUCH more" a player up. So the kill to make is a rate that is measured, with a name on top: R-1083's
three names are the label, the stored number is the usual kills a minute on those terms.

    seconds(M)  -> [{t, place, ground, ids: {1: [...], 2: [...]}, side: {1: {...}, 2: {...}}, kills: {1: [...], 2: [...]}}]   every second, every
                   fight holding both teams (`situation.groups_at`, which reads `Moments.fights`), to `Moments.over`
    record(M)   -> the same as stretches over which nothing but the clock changes (exact runs, no flicker rule: the record is by the second)
    rit_kind(m, a), unit(m, a)   how a player counts, in halves (R-1074)

Each side of a fight:
  bodies       its living players in the fight, less any `situation.away_at` calls running (C2's rule: a runner going back can still stand in
               the group; he is away, under `away`)
  attackers_n  bodies less its weapon characters carrying a flag (R-1086, R-1064, R-1072: `common.weapon_character`, or a spear Ritualist)
  damage       in halves (R-1074): a damage dealer 1, a smite monk 1 (R-698), a spear Ritualist 1, the hybrid Ritualist 0.5, a healing or protection
               Ritualist 0, a backline monk 0; a weapon character carrying is out for that second (R-1064, R-1077). The Ritualist is told by his
               bar with T2b's rule as C2 read it (`rit_class`); one the rule tells no kind of counts as damage and is listed in `rit_other`
  monks        backline monks and healing or protection Ritualists, 1 each; the hybrids beside as `hybrids`, not folded in (R-1088: half a monk in
               small fights only, the line for "small" not set). The terms read their monks as C2 did: monks + half the hybrids (his words, R-1074)
  band         its lower backline monk's energy band (`energy.POOL_BANDS`, pool 62, R-1075), every living backline monk of the side in the fight read;
               "none" with no backline monk there, None where one is not read (`band_not_read` says why)
  diff         its attackers less the other side's bodies (R-1086): its player difference for its own kill
  away         its players not in this fight, {agent: why}: round 4's `situation.away_at` (dead, running, split, defending, back, other), or
               "main fight, from a side fight" for a player in his team's main team while this fight is not it (a split or its answer)
  cause        one class for the side (CAUSE): nobody away, a runner, a split or its answer, a death, other, or more than one
  cause_other  the other side's class
  terms        C2's cells (`cell`): (damage less their monks, their monks, the difference, their lower monk's band, the cause of the numbers over both
               sides as C2 named it, the size of the fight). Read in that order of fall-back by the table: the cause first, then the band, then
               the difference
  label_ruled  R-1083 as ruled, the difference read as R-1086 gives it
Each fight-second also: `traded` (hits between the two teams inside the fight in the 10 s before, C2's filter), `main` and `sound` (C2's sound rule:
no split, answer, "back" or "other" away anywhere, and each team's living players who are not running all in this one group).
The usual rates (its side's, the other side's, the edge) are not in this record: they need the table, and are added by the table pass, read for a
match from the folds that do not hold it (R-1089; no `label_rate` until he rules).
Where a count cannot be read (a Ritualist's bar that tells no kind), the side carries `not_read` with the reason and no terms (R-460: said, listed,
never a blank or a guess). Nothing is read past `Moments.over`."""
import collections
from common import monk_kind, weapon_character, skill_row
from energy import pool_band, POOL_BANDS

NOTE = ("each stretch: a run of seconds over which a fight holding both teams keeps its players and both sides every field (exact, no flicker rule); "
        "values are those of its first second; kills are the deaths of the other side's players who were in this fight the second before")

# --- the Ritualist by his bar (R-1074): T2b's rule, as Builder C2 read it (r5-C2, c2_ex.py), unchanged. Not redefined here (co-ordinator's answer 1)
PROT_NAMED = {"Shelter", "Union", "Displacement", "Vital Weapon", "Feast of Souls", "Armor of Unfeeling", "Recuperation", "Soothing", "Restoration",
              "Ghostly Weapon"}
DMG_NAMED = {"Shadowsong", "Pain", "Anguish", "Vampirism", "Bloodsong", "Destruction", "Agony", "Brutal Weapon", "Sundering Weapon", "Spirit's Strength",
             "Weapon of Fury", "Splinter Weapon", "Wailing Weapon", "Signet of Spirits", "Dissonance", "Disenchantment", "Earthbind", "Wanderlust"}
NOT_DMG = {"Spirit Siphon", "Nightmare Weapon"}


def _plain(name):
    return (name or "").replace(" (PvP)", "")


def rit_class(rows):
    """T2b's rule: "spear" (Spirit's Strength elite), "hybrid" (a Restoration elite with three or more damage skills), "heal", "damage" or "other"
    (as many of each: the rule tells no kind)."""
    h = d = 0
    for r in rows:
        if r.get("prof") != "Ritualist": continue
        nm = _plain(r.get("name"))
        if nm in NOT_DMG: continue
        if r.get("attr") == "Restoration Magic" or nm in PROT_NAMED: h += 1
        elif r.get("attr") == "Channeling Magic" or nm in DMG_NAMED: d += 1
    el = [r for r in rows if r.get("elite")]
    en = _plain(el[0].get("name")) if el else ""
    if en == "Spirit's Strength": return "spear"
    if el and el[0].get("attr") == "Restoration Magic" and d >= 3: return "hybrid"
    if h > d: return "heal"
    if d > h: return "damage"
    return "other"


def rit_kind(m, a):
    """A primary Ritualist's class by his bar (`rit_class`); None for anyone else."""
    K = m.__dict__.setdefault("_rit_kind", {})
    if a not in K:
        if m.A[a].get("p") != "Ritualist": K[a] = None
        else: K[a] = rit_class([r for r in (skill_row(b, m.sk(b)) for b in m.A[a].get("bar") or [] if b) if r])
    return K[a]


def unit(m, a):
    """(damage, monk, hybrid) for one player, in halves (R-1074, R-698): the hybrid is 0.5 damage and, beside, one hybrid (the terms read him as
    half a monk, as C2 did)."""
    if m.A[a].get("p") == "Monk" and monk_kind(m, a) == "backline": return (0.0, 1, 0)
    k = rit_kind(m, a)
    if k == "heal": return (0.0, 1, 0)
    if k == "hybrid": return (0.5, 0, 1)
    return (1.0, 0, 0)


def weapon(m, a):
    """A weapon character for R-1064 (out of the damage while he carries): `common.weapon_character` or a spear Ritualist, never a backline monk."""
    return monk_kind(m, a) != "backline" and (bool(weapon_character(m, a)) or rit_kind(m, a) == "spear")


# --- the cause of the numbers (brief step 7)
CAUSE = {"running": "runner", "split": "split or answer", "defending": "split or answer", "main fight, from a side fight": "split or answer",
         "dead": "death", "other": "other"}


def _cause(why):
    if why.startswith("back"): return "death" if why in ("back (base res)", "back (stood up)") else "split or answer"
    return CAUSE[why]


def cause_class(away):
    """One side's class: nobody away, a runner, a split or its answer, a death, other, or more than one (kinds, not players)."""
    ks = {_cause(v) for v in away.values()}
    return "nobody away" if not ks else ks.pop() if len(ks) == 1 else "more than one"


C2_ONE = {("ours", "runner"): "our runner away", ("theirs", "runner"): "their runner away", ("ours", "death"): "one of ours dead",
          ("theirs", "death"): "one of theirs dead", ("ours", "split or answer"): "our split or answer", ("theirs", "split or answer"): "their split or answer",
          ("ours", "other"): "other", ("theirs", "other"): "other"}


def cause_pair(own, other):
    """The cause of the numbers over both sides, as C2 named it (r5-C2, c2_rows.py): counted in players away from this fight; none: "nobody away";
    one: named by whose and why; two or more: "more than one". C2's sound seconds hold runners and deaths only; a split or its answer and "other"
    are named the same way beyond them (Decided by Claude)."""
    xs = [("ours", _cause(v)) for v in own.values()] + [("theirs", _cause(v)) for v in other.values()]
    return "nobody away" if not xs else C2_ONE[xs[0]] if len(xs) == 1 else "more than one"


# --- the cells (C2's, r5-C2 c2.py; not redefined here)
def _ddb(e):
    for hi, lab in ((-0.75, "-0.5 or under"), (0.25, "0"), (0.75, "0.5"), (1.25, "1"), (1.75, "1.5"), (2.25, "2")):
        if e <= hi: return lab
    return "2.5 or over"


def _monb(mo):
    return "under 1" if mo < 1 else "1 (1 to 1.5)" if mo < 2 else "2 (2 to 2.5)" if mo < 3 else "3 or more"


def _size(b1, b2):
    """The size of the fight (R-1089): the larger side's bodies, 4 or fewer, 5 or 6, 7 or 8 (C2's; Decided by Claude: the larger side)."""
    x = max(b1, b2)
    return "4 or fewer" if x <= 4 else "5 or 6" if x <= 6 else "7 or 8"


def cell(dk, mo, diff, band, cause, size):
    return (_ddb(dk - mo), _monb(mo), "-1 or under" if diff <= -1 else "0" if diff == 0 else "+1 or over", band, cause, size)


LOW_BANDS = ("12 or under",)    # QUESTION PUT: R-1083's "low on energy" has no figure; the lowest of his bands until answered (Decided by Claude, to overrule)


def label_ruled(dk, mo, diff, band):
    """R-1083 as ruled, in halves: expected at two or more damage over their monks; a chance at 1.5 more, or one more against a lone monk whose side
    is outnumbered there (R-1086: this side's attackers over their bodies) or who is low on energy; not expected otherwise. A side with no damage
    never holds a kill (R-1073)."""
    if dk <= 0: return "not expected"
    e = dk - mo
    if e >= 2: return "expected"
    if e >= 1.5 or (e >= 1 and mo == 1 and (diff >= 1 or band in LOW_BANDS)): return "a chance"
    return "not expected"


# --- the record
def _band(M, E, ids, t):
    mk = [a for a in ids if monk_kind(M.m, a) == "backline"]
    if not mk: return "none", None
    if not E.ok: return None, "not read: the match's energy is not read"
    R = [(a, E.pool_at(a, t)) for a in mk]
    bad = [M.m.roles[a] for a, r in R if r is None or r["pool"] is None]
    if bad: return None, "not read: " + ", ".join(bad)
    return pool_band(min(r["pool"] for _, r in R)), None


TRADED_S = 10    # C2's filter: hits between the two teams inside the fight in the 10 s before


def seconds(M):
    """Every second to `Moments.over`, every fight holding both teams, both sides (see the module's text)."""
    C = M.__dict__.setdefault("_killrate", {})
    if "seconds" in C: return C["seconds"]
    import situation
    m, st, E = M.m, M.st, M.m.energy()
    deaths = collections.defaultdict(list)
    for a, ts in st.death_times.items():
        for td in ts:
            if 0 <= td <= M.over: deaths[int(td)].append(a)
    out, prev = [], None
    for t in range(0, M.over + 1):
        G = situation.groups_at(M, t)
        A = situation.away_at(M, t)
        main = {tm: set(M.main_team(tm, t)) for tm in (1, 2)}
        carriers = set(st.carrier(t))
        running = {a for a, v in A.items() if v["why"] == "running"}
        # C2's sound rule and its main fight: nobody away on a split, defending, "back" or "other"; each team's living players who are not
        # running in one group, the same group for both teams
        bad = any(v["why"] in ("split", "defending", "back", "other") for v in A.values())
        home = {tm: {i for i, g in enumerate(G) for a in g["ids"][tm] if M.AL[a][t] and a not in running} for tm in (1, 2)}
        main_i = next(iter(home[1])) if len(home[1]) == 1 and home[1] == home[2] else None
        hits = [(x, y) for u in range(t - TRADED_S, t) for x, y in M.hits.get(u, ())]
        where_prev = {}                                     # a death at t is the kill of the fight the dead player was in at t - 1
        if prev is not None:
            for i, f in enumerate(prev):
                for tm in (1, 2):
                    for a in f["ids"][tm]: where_prev[a] = i
        rows = []
        for gi, g in enumerate(G):
            ids = g["ids"]
            if not ids[1] or not ids[2]: continue
            both = set(ids[1]) | set(ids[2])
            is_main = {tm: bool(set(ids[tm]) & main[tm]) for tm in (1, 2)}
            side = {}
            for tm in (1, 2):
                own = [a for a in ids[tm] if a not in running]
                out_c = [a for a in own if a in carriers and weapon(m, a)]
                U = {a: unit(m, a) for a in own}
                band, band_nr = _band(M, E, own, t)
                away = {}
                for a in st.players[tm]:
                    if a in own: continue
                    if a in A: away[a] = A[a]["why"] + (f" ({A[a]['from']})" if A[a]["why"] == "back" and A[a].get("from") else "")
                    elif M.AL[a][t] and a in main[tm] and not is_main[tm]: away[a] = "main fight, from a side fight"
                    else: away[a] = "other"
                ro = [a for a in own if rit_kind(m, a) in ("other",)]
                side[tm] = {"bodies": len(own), "attackers_n": len(own) - len(out_c), "carriers_out": out_c,
                            "damage": sum(U[a][0] for a in own if a not in out_c), "monks": sum(U[a][1] for a in own),
                            "hybrids": sum(U[a][2] for a in own), "band": band, **({"band_not_read": band_nr} if band_nr else {}),
                            "away": away, "cause": cause_class(away), **({"rit_other": ro} if ro else {})}
            size = _size(side[1]["bodies"], side[2]["bodies"])
            for tm in (1, 2):
                s, o = side[tm], side[3 - tm]
                s["cause_other"] = o["cause"]
                s["diff"] = s["attackers_n"] - o["bodies"]
                om = o["monks"] + 0.5 * o["hybrids"]
                s["terms"] = cell(s["damage"], om, s["diff"], o["band"], cause_pair(s["away"], o["away"]), size)
                s["label_ruled"] = label_ruled(s["damage"], om, s["diff"], o["band"])
            rows.append({"t": t, "place": g["place"], "ground": g["ground"], "ids": {tm: list(ids[tm]) for tm in (1, 2)}, "side": side,
                         "traded": any(x in both and y in both for x, y in hits), "main": gi == main_i, "sound": (not bad) and gi == main_i,
                         "kills": {1: [], 2: []}})
        for a in deaths.get(t, ()):                         # who killed whom, in which fight: the dead player's fight at t - 1, credited to the other side
            i = where_prev.get(a)
            if i is None: continue
            f = prev[i]
            key = (tuple(f["ids"][1]), tuple(f["ids"][2]))
            r = next((r for r in out if r["t"] == t - 1 and (tuple(r["ids"][1]), tuple(r["ids"][2])) == key), None)
            if r is not None: r["kills"][3 - m.team(a)].append(a)
        prev = [g for g in G]
        out.extend(rows)
    C["seconds"] = out
    return out


def _skey(r):
    s = r["side"]
    k = lambda tm: (tuple(s[tm]["carriers_out"]), s[tm]["bodies"], s[tm]["damage"], s[tm]["monks"], s[tm]["hybrids"], s[tm]["band"],
                    s[tm].get("band_not_read"), s[tm]["cause"], tuple(sorted(s[tm]["away"].items())), tuple(s[tm].get("rit_other", ())),
                    s[tm]["terms"], s[tm]["label_ruled"])
    return (tuple(r["ids"][1]), tuple(r["ids"][2]), r["traded"], r["main"], r["sound"], k(1), k(2))


def record(M):
    """The seconds as exact stretches: a run of seconds over which a fight keeps the same players and both sides the same fields. Each stretch
    {t0, t1, place (of its first second), ground, ids, side (the first second's), kills: {tm: [[second, agent]]}}. Agents as agent numbers; the
    joiner names them at storage."""
    S = seconds(M)
    open_, out = {}, []
    by_t = collections.defaultdict(list)
    for r in S: by_t[r["t"]].append(r)
    for t in range(0, M.over + 1):
        now = {}
        for r in by_t.get(t, ()):
            k = _skey(r)
            x = open_.pop(k, None)
            if x is not None and x["t1"] == t - 1:
                x["t1"] = t
            else:
                if x is not None: out.append(x)
                x = {"t0": t, "t1": t, "place": r["place"], "ground": r["ground"], "ids": r["ids"], "traded": r["traded"], "main": r["main"],
                     "sound": r["sound"], "side": r["side"], "kills": {1: [], 2: []}}
            for tm in (1, 2): x["kills"][tm] += [[t, a] for a in r["kills"][tm]]
            now[k] = x
        out.extend(open_.values())
        open_ = now
    out.extend(open_.values())
    return sorted(out, key=lambda x: (x["t0"], x["ids"][1]))
