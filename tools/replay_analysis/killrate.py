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
  bodies       its living players in the fight
  attackers_n  bodies less its weapon characters carrying a flag (R-1086, R-1064, R-1072: `common.weapon_character`)
  damage       in halves (R-1074): a damage dealer 1, a smite monk 1 (R-698), a spear Ritualist 1, the hybrid Ritualist 0.5, a healing or protection
               Ritualist 0, a backline monk 0; a weapon character carrying is out for that second (R-1064, R-1077)
  monks        backline monks and healing or protection Ritualists, 1 each; the hybrids beside as `hybrids` (R-1088: half a monk in small fights
               only, the line for "small" not set), never folded in
  band         its lower backline monk's energy band (`energy.POOL_BANDS`, pool 62, R-1075), every living backline monk of the side in the fight read;
               "none" with no backline monk there, None where one is not read (`band_not_read` says why)
  diff         its attackers less the other side's bodies (R-1086): its player difference for its own kill
  away         its players not in this fight, {agent: why}: round 4's `situation.away_at` (dead, running, split, defending, back, other), or
               "main fight" for a player in his team's main team who is in another fight
  cause        one class for the side (CAUSE): nobody away, a runner, a split or its answer, a death, other, or more than one
  terms        (damage less their monks, their monks, the difference, their lower monk's band, the cause) in the cells of `cell`
  label_ruled  R-1083 as ruled, the difference read as R-1086 gives it
Where a count cannot be read (a Ritualist's bar that tells no kind), the side carries `not_read` with the reason and no terms (R-460: said, listed,
never a blank or a guess). Nothing is read past `Moments.over`."""
import collections
from common import monk_kind, weapon_character, skill_row
from energy import pool_band, POOL_BANDS

NOTE = ("each stretch: a run of seconds over which a fight holding both teams keeps its players and both sides every field (exact, no flicker rule); "
        "values are those of its first second; kills are the deaths of the other side's players who were in this fight the second before")

# --- the Ritualist by his bar (R-1074)
RIT_HYBRID = {"Spirit Light Weapon", "Bloodsong"}
RIT_HEAL = {"Weapon of Remedy", "Shelter", "Union", "Mending Grip"}      # the healing and protection Ritualist (R-1074: "Weapon of Remedy, Shelter and Union, Restoration")
RIT_SPEAR = {"Spirit's Strength"}


def _plain(name):
    return (name or "").replace(" (PvP)", "").replace(" PvP", "")


def rit_kind(m, a):
    """"spear", "hybrid", "heal" or None (told by no skill on the bar seen), for a primary Ritualist; checked in that order (a spear bar with Spirit
    Light Weapon is still a spear Ritualist). Decided by Claude: Mending Grip counts with the healing marks; one spear attack makes a spear bar."""
    K = m.__dict__.setdefault("_rit_kind", {})
    if a not in K:
        bar = [b for b in m.A[a].get("bar") or [] if b]
        names = {_plain(m.sk(b)) for b in bar}
        rows = [skill_row(b, m.sk(b)) for b in bar]
        if names & RIT_SPEAR or any(r and r.get("type") == "Spear Attack" for r in rows): K[a] = "spear"
        elif names & RIT_HYBRID: K[a] = "hybrid"
        elif names & RIT_HEAL: K[a] = "heal"
        else: K[a] = None
    return K[a]


def unit(m, a):
    """(damage, monk, hybrid, not_read) for one player, in halves (R-1074, R-698). not_read is the reason a count cannot be read, else None."""
    p = m.A[a].get("p")
    if p == "Monk":
        return (0.0, 1, 0, None) if monk_kind(m, a) == "backline" else (1.0, 0, 0, None)
    if p == "Ritualist":
        k = rit_kind(m, a)
        if k == "spear": return (1.0, 0, 0, None)
        if k == "hybrid": return (0.5, 0, 1, None)
        if k == "heal": return (0.0, 1, 0, None)
        return (0.5, 0, 0, f"{m.nm(a)} ({m.tag[m.team(a)]} {m.roles[a]}): a Ritualist whose bar tells no kind "
                           f"({sorted(_plain(m.sk(b)) for b in m.A[a].get('bar') or [] if b)})")
    return (1.0, 0, 0, None)


# --- the cause of the numbers (brief step 7)
CAUSE = {"running": "runner", "split": "split or answer", "defending": "split or answer", "main fight": "split or answer",
         "dead": "death", "other": "other"}


def _cause(why):
    if why.startswith("back"): return "death" if why in ("back (base res)", "back (stood up)") else "split or answer"
    return CAUSE[why]


def cause_class(away):
    ks = {_cause(v) for v in away.values()}
    return "nobody away" if not ks else ks.pop() if len(ks) == 1 else "more than one"


# --- the cells (C2a's, brief-r5-counts.md)
def cell(dk, mo, diff, band, cause):
    e = dk - mo
    eb = "-1 or under" if e <= -1 else "2.5 or over" if e >= 2.5 else f"{e:g}"      # -0.5 is a cell of its own: C2a's list has no place for it (Decided by Claude)
    mb = "0" if mo == 0 else "3 or more" if mo >= 3 else str(mo)
    db = "-1 or under" if diff <= -1 else "+1 or over" if diff >= 1 else "0"
    return (eb, mb, db, band, cause)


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
    R = [(a, E.pool_at(a, t)) for a in mk]
    bad = [M.m.roles[a] for a, r in R if r is None or r["pool"] is None]
    if bad: return None, "not read: " + ", ".join(bad)
    return pool_band(min(r["pool"] for _, r in R)), None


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
        where_prev = {}                                     # a death at t is the kill of the fight the dead player was in at t - 1
        if prev is not None:
            for i, f in enumerate(prev):
                for tm in (1, 2):
                    for a in f["ids"][tm]: where_prev[a] = i
        rows = []
        for g in G:
            ids = g["ids"]
            if not ids[1] or not ids[2]: continue
            side = {}
            for tm in (1, 2):
                own = ids[tm]
                out_c = [a for a in own if a in carriers and monk_kind(m, a) != "backline" and weapon_character(m, a)]
                U = {a: unit(m, a) for a in own}
                nr = [U[a][3] for a in own if U[a][3]]
                dmg = sum(U[a][0] for a in own if a not in out_c)
                mk = sum(U[a][1] for a in own)
                hy = sum(U[a][2] for a in own)
                band, band_nr = _band(M, E, own, t)
                away = {}
                for a in st.players[tm]:
                    if a in own: continue
                    if a in A: away[a] = A[a]["why"] + (f" ({A[a]['from']})" if A[a]["why"] == "back" and A[a].get("from") else "")
                    elif M.AL[a][t] and a in main[tm]: away[a] = "main fight"
                    else: away[a] = "other"
                side[tm] = {"bodies": len(own), "attackers_n": len(own) - len(out_c), "carriers_out": out_c, "damage": dmg, "monks": mk, "hybrids": hy,
                            "band": band, **({"band_not_read": band_nr} if band_nr else {}), "away": away, "cause": cause_class(away),
                            **({"not_read": nr} if nr else {})}
            for tm in (1, 2):
                s, o = side[tm], side[3 - tm]
                s["diff"] = s["attackers_n"] - o["bodies"]
                if s.get("not_read") or o.get("not_read"):
                    s["terms"] = None; s["label_ruled"] = None
                else:
                    s["terms"] = cell(s["damage"], o["monks"], s["diff"], o["band"], s["cause"])
                    s["label_ruled"] = label_ruled(s["damage"], o["monks"], s["diff"], o["band"])
            rows.append({"t": t, "place": g["place"], "ground": g["ground"], "ids": {tm: list(ids[tm]) for tm in (1, 2)}, "side": side,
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
    k = lambda tm: (tuple(s[tm]["carriers_out"]), s[tm]["damage"], s[tm]["monks"], s[tm]["hybrids"], s[tm]["band"], s[tm]["cause"],
                    tuple(sorted(s[tm]["away"].items())), s[tm]["terms"], s[tm]["label_ruled"])
    return (tuple(r["ids"][1]), tuple(r["ids"][2]), k(1), k(2))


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
                x = {"t0": t, "t1": t, "place": r["place"], "ground": r["ground"], "ids": r["ids"], "side": r["side"], "kills": {1: [], 2: []}}
            for tm in (1, 2): x["kills"][tm] += [[t, a] for a in r["kills"][tm]]
            now[k] = x
        out.extend(open_.values())
        open_ = now
    out.extend(open_.values())
    return sorted(out, key=lambda x: (x["t0"], x["ids"][1]))
