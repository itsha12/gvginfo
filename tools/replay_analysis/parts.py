"""Round 12, job E (R-1197's parts 3 to 7, R-1213): interrupts, shutdown, cleans and reses of one match, each as a thing that happened, with its second
and its player, so that any stretch of a match is a sum over it. Where a fight begins and ends is not read here (it is the report's setting).
Stored, judged by nothing and read by no play (R-496).

One shape for every event, the same for all of the ten parts:
  t     our second, one decimal              team  the acting team (1 or 2)       who  the acting player (agent number), or None where the record does not say
  on    the player acted on                  skill the skill id, or None          what what happened (below)
  n     an amount, or None (below)
and two more keys of this job's own, which a sum over the parts need not read:
  of    the thing acted on: the skill id that was being cast (interrupts, a res stopped), the condition's name or the hex's skill id (cleans, shutdown)
  side  "offensive" or "defensive" where it can be said, else None (`_side_cast`, `_side_on`)

`what`:
  interrupt landed   a thrown interrupt stopped a cast: one row a cast stopped (Cry of Frustration may stop two; `on` may be an NPC). n: how
                     long he had been casting, s
  interrupt missed   a thrown interrupt that stopped nothing, one row a throw. `of` is what its target was casting as it was thrown, None where he was
                     casting nothing (a Ranger's shot thrown for its damage among them). So throws = throws with a landed row + missed
  interrupt not made the thrower cancelled it, or was himself stopped: no throw that resolved
  cast stopped       a cast stopped by what is not thrown as an interrupt: a knockdown, Shame, Lyssa's Haste, a hit on a Dazed caster
  knockdown          a knockdown landed on an enemy
  blind, cripple, daze, weakness     an enemy's condition on a player. n: how long it stood, s
  slowing hex, shutdown hex          an enemy's hex on a player (Shame, Migraine, Diversion, Empathy ...: the tags' "disables", "slows" and "stops damage"). n: s
  disabled           his skills disabled by an enemy's skill (`Forensics._disables`). n: how long, s
  clean              a removal took off him a condition or hex that shuts him down. n: how long it had been on him, s
  clean, other       a removal took off something else: Deep Wound ("we don't need to add deep wound"), Cripple or Blind on a player it does not matter to
                     ("Blind and cripple only matter for frontliners (warrior, derv, sin, dagger paragon, blind matters for rangers and spear paragons)"),
                     degeneration and damage
  res begun, res done, res interrupted, res given up, res fake, res broken by death, res stopped as he was up
                     `facts.res_casts`' casts and their ends; on: the dead player. n on an end: how long he had lain dead, s

Two removals finishing on one player in the same tenth: the record does not say whose took what, and `who` and `skill` are None (batch read 24)."""
import collections
import functools

SAME_S = 0.05           # a removal takes its condition or hex off in the very tenth its cast finishes (12 games: 2,739 conditions and 1,024 hexes there, under 70 in any tenth beside it)
THROW_S = (-0.2, 2.0)   # an interrupt lands from its own start to this long after it: every one of 970 on 12 games
SAME_COND_S = 0.3       # a condition's end in the effects record against its removal in the events
DAZE_HIT_S = 0.2        # the hit that stopped a Dazed caster, against the stop (`Forensics.casts`)
CONDS = {"blind": "blind", "crippled": "cripple", "dazed": "daze", "weakness": "weakness"}
ATTACKERS_COND = ("blind", "weakness")
RES_WORDS = {"finished": "res done", "interrupted": "res interrupted", "broken by death": "res broken by death", "stopped, he was up": "res stopped as he was up",
             "fake": "res fake", "gave up": "res given up"}


def _row(m, t, by, on, skill, what, n=None, of=None, side=None, team=None):
    return {"t": round(t, 1), "team": team if team is not None else m.team(by), "who": by, "on": on, "skill": skill, "what": what,
            "n": None if n is None else round(n, 1), "of": of, "side": side}


def _side_cast(F, sid):
    """Which side of the list of skills worth interrupting a cast is on (R-727): "offensive" an interrupt that helps kill, "defensive" one that helps live
    (a snare on our runner with them); None where it is on neither, or on both."""
    import execution as X
    if sid is None: return None
    n = X.tname(F, sid)
    o, d = n in X.worth("offensive"), n in X.worth("defensive") or n in X.worth("flag")
    return None if o == d else "offensive" if o else "defensive"


def _side_on(m, a):
    """Shutdown by whom it is on: a backline monk or another healer, offensive; a weapon character (R-344, R-1064), defensive; a caster, None: it is
    the team's need that says (decided by Claude, his to overrule)."""
    from common import backline_monk, weapon_character
    from phases import healer
    return "offensive" if backline_monk(m, a) or healer(m, a) else "defensive" if weapon_character(m, a) else None


def _dagger(m, a):
    """Does his bar hold dagger attacks? (A Paragon with daggers is a frontliner, R-1197.)"""
    from common import DAGGER_TYPES, skill_row
    return any((skill_row(b, m.sk(b)) or {}).get("type", "") in DAGGER_TYPES for b in m.A[a].get("bar") or [] if b)


def matters(m, a, cond):
    """Does this condition shut this player down (R-1197, part 6)? Cripple: a frontliner. Blind: a frontliner, a Ranger or a Paragon. Weakness as Blind (it
    takes from attacks alike; decided by Claude). Daze: anyone. Anything else, no."""
    from common import line
    if cond == "dazed": return True
    if cond not in ("blind", "crippled", "weakness"): return False
    front = line(m, a) == "frontline" or (m.A[a].get("p") == "Paragon" and _dagger(m, a))
    return front or (cond in ATTACKERS_COND and m.A[a].get("p") in ("Ranger", "Paragon"))


def _foe_parts(tag):
    return {p for p in (tag or {}).get("parts") or () if "foe" in str((tag.get("on") or {}).get(p))}


@functools.lru_cache(maxsize=None)
def _hex_kind(name):
    """"slowing hex", "shutdown hex" or None, from the reviewed tags and, for what slows, the wiki's text (`execution._slowing_hexes`)."""
    import execution as X
    p = _foe_parts(X.tags().get(name))
    return "slowing hex" if "slows" in p or name in X._slowing_hexes() else "shutdown hex" if p & {"disables", "stops damage"} else None


def interrupts(F):
    import execution as X
    m, pl, out = F.m, set(F.m.PL), []
    casts = F.casts()
    thrown = collections.defaultdict(list)                 # (player, skill id) -> his uses: [start, target, landed on, the cast's end]
    for e in F.ev:
        if e[1] == "cs" and e[2] in pl and e[4] is not None and X.intr_kind(F.sdata(e[4])) is not None: thrown[(e[2], e[4])].append([e[0] / 10, e[3], []])
    for i in m.o.get("interrupts") or []:
        if i[0] is None or i[3] is None or (i[1] not in pl and i[3] not in pl) or (i[1] is not None and m.team(i[1]) == m.team(i[3])): continue
        t = i[0] / 10
        u = max((u for u in thrown.get((i[1], i[2]), ()) if THROW_S[0] <= t - u[0] <= THROW_S[1]), key=lambda u: u[0], default=None)
        if u is not None: u[2].append(i[3])
        own = u is not None or (i[2] is not None and X.intr_kind(F.sdata(i[2])) is not None)
        out.append(_row(m, t, i[1], i[3], i[2], "interrupt landed" if own else "cast stopped", None if i[6] is None else i[6] / 1000, i[4], _side_cast(F, i[4]),
                        team=3 - m.team(i[3]) if i[1] is None else None))
    ended = {(c[0], c[1], c[2]): c for c in casts}
    for (a, sid), L in thrown.items():
        sd = F.sdata(sid)
        for t, tgt, landed in L:
            if landed: continue
            c = ended.get((a, sid, t))
            if c is not None and c[4] not in ("finished", None) and c[3] is not None:
                out.append(_row(m, t, a, tgt, sid, "interrupt not made")); continue
            at = t + X.intr_time(sd)                       # when it was to land: what he was casting at any time from the throw to then
            on = None if tgt is None else next((y for y in reversed(F._by_agent.get(tgt, ())) if y[2] <= at and (y[3] or y[2]) >= t), None)
            of = None if on is None else on[1]
            out.append(_row(m, t, a, tgt, sid, "interrupt missed", of=of, side=_side_cast(F, of)))
    have = {(r["on"], r["of"]): [] for r in out}
    for r in out:
        if r["what"] in ("interrupt landed", "cast stopped"): have[(r["on"], r["of"])].append(r["t"])
    for c in casts:                                        # a Dazed caster stopped by a hit the interrupts record does not hold
        if c[4] != "hit while Dazed" or c[0] not in pl or any(abs(t - c[3]) <= SAME_COND_S for t in have.get((c[0], c[1]), ())): continue
        hit = [e for e in F.events(c[2], c[3] + DAZE_HIT_S, {"dm"}) if e[3] == c[0] and e[2] in pl and m.team(e[2]) != m.team(c[0]) and (e[4] is None or F.is_attack(e[4]))]
        h = min(hit, key=lambda e: abs(e[0] / 10 - c[3]), default=None)
        out.append(_row(m, c[3], None if h is None else h[2], c[0], None if h is None else h[4], "cast stopped", c[3] - c[2], c[1], _side_cast(F, c[1]), team=3 - m.team(c[0])))
    return out


def shutdown(F, over):
    import execution as X
    m, pl, out = F.m, set(F.m.PL), []
    foe = lambda a, b: a in pl and b in pl and m.team(a) != m.team(b)
    for k in m.o.get("knockdowns") or []:
        if k[0] is not None and foe(k[1], k[2]): out.append(_row(m, k[0] / 10, k[1], k[2], k[3], "knockdown", side=_side_on(m, k[2])))
    for e in m.o.get("effects") or []:
        if e[0] is None or e[5] not in pl or e[2] not in ("c", "h"): continue
        what = CONDS.get(e[7]) if e[2] == "c" else _hex_kind(X.tname(F, e[3])) if e[3] else None
        if what is None or (e[4] in pl and not foe(e[4], e[5])): continue              # one he drew off a team mate is no shutdown of the enemy's
        t = e[0] / 10
        out.append(_row(m, t, e[4], e[5], e[3], what, max(0.0, (over if e[1] is None else min(e[1] / 10, over)) - t), e[7] if e[2] == "c" else e[3],
                        _side_on(m, e[5]), team=3 - m.team(e[5])))
    stops = collections.defaultdict(list)                  # who disabled him: `_disables` names the skill and not the player
    for i in m.o.get("interrupts") or []:
        if i[0] is not None: stops[i[3]].append((i[0] / 10, i[1], i[2]))
    for c in F.casts():
        if c[3] is not None and c[4] == "finished" and c[0] in pl: stops[c[5] if foe(c[0], c[5]) else None].append((c[3], c[0], c[1]))
    for e in m.o.get("effects") or []:
        if e[2] == "h" and e[1] is not None and e[5] in pl: stops[e[5]].append((e[1] / 10, e[4], e[3]))
    for a, L in F._disables().items():
        for t0, t1, ids, nm in L:
            near = [(abs(u - t0), by, sid) for k in (a, None) for u, by, sid in stops.get(k, ()) if sid is not None and abs(u - t0) <= 1.6 and X.tname(F, sid) == nm and by in pl and m.team(by) != m.team(a)]
            x = min(near, key=lambda q: q[0], default=(None, None, None))
            out.append(_row(m, t0, x[1], a, x[2], "disabled", t1 - t0, next(iter(ids)) if ids and len(ids) == 1 else None, _side_on(m, a), team=3 - m.team(a)))
    return out


def _on_since(F, a, cond, t):
    """The second this condition came on him: its first application since it was last taken off him or he last died, before t."""
    s = None
    for u, code in F._conds_log.get((a, cond), ()):
        if u >= t - 1e-6: break
        s = (s if s is not None else u) if code == "co" else None
    return s


def cleans(F):
    """Every condition and hex a team's removal took off one of its players. The removals are the casts of a skill tagged (or, untagged, whose skill data
    says) that it takes conditions or hexes off an ally or its caster, finished, or used where it is instant; what came off is what ended on that player in
    the same tenth, no more of it than the skill takes (`_takes`). Spotless Soul and Spotless Mind take one off at every
    tick of theirs (`TICKS`). What Recovery, Holy Veil's end and Pure Was Li Ming take off later is not read: gvg.report credits none either."""
    import execution as X
    m, pl, out = F.m, set(F.m.PL), []
    log = collections.defaultdict(list)                    # conditions: on and off him, and his deaths
    died = collections.defaultdict(list)
    for e in F.ev:
        if e[1] == "dt": died[e[2]].append(e[0] / 10)
    off = collections.defaultdict(list)                    # (player, "c" or "h") -> [(second, name or hex id, on him since)]
    for e in F.ev:
        if e[1] == "co": log[(e[2], e[3])].append((e[0] / 10, "co"))
        elif e[1] == "cr" and e[2] in pl: log[(e[2], e[3])].append((e[0] / 10, "cr"))
    for (a, c), L in log.items(): L += [(t, "dt") for t in died.get(a, ())]; L.sort(key=lambda x: (x[0], x[1] == "co"))
    F._conds_log = log
    for e in F.ev:
        if e[1] == "cr" and e[2] in pl and not any(abs(t - e[0] / 10) <= SAME_S + 1e-6 for t in died.get(e[2], ())): off[(e[2], "c")].append((e[0] / 10, e[3]))
    for e in m.o.get("effects") or []:
        if e[2] == "h" and e[0] is not None and e[1] is not None and e[5] in pl and e[6] != "replaced_by_recast" and not any(abs(t - e[1] / 10) <= SAME_S + 1e-6 for t in died.get(e[5], ())):
            off[(e[5], "h")].append((e[1] / 10, e[3], e[0] / 10))
    uses = [(c[3], c[0], c[1], c[5]) for c in F.casts() if c[0] in pl and c[1] is not None and c[4] == "finished" and c[3] is not None]
    uses += [(e[0] / 10, e[2], e[4], e[2]) for e in F.ev if e[1] == "ca" and e[2] in pl and e[4] is not None]
    by_on = collections.defaultdict(list)
    for t, a, sid, tgt in uses:
        k = _takes(F, sid)
        if not k: continue
        on = a if k["self"] else tgt
        if on in pl and m.team(on) == m.team(a):
            for fam in ("c", "h"):
                if k[fam]: by_on[(on, fam)].append((t, a, sid, k[fam]))
    taken = collections.defaultdict(set)                   # (player, "c" or "h") -> the places in `off` a cast has taken
    def row(on, fam, x, a, sid, tm):
        since = x[2] if fam == "h" else _on_since(F, on, x[1], x[0])
        good = matters(m, on, x[1]) if fam == "c" else x[1] is not None and _hex_kind(X.tname(F, x[1])) is not None
        out.append(_row(m, x[0], a, on, sid, "clean" if good else "clean, other", None if since is None else x[0] - since, x[1], team=tm))
    for (on, fam), U in by_on.items():
        took = taken[(on, fam)]
        for t, a, sid, most in sorted(U, key=lambda u: (u[0], u[3])):
            two = [u for u in U if abs(u[0] - t) <= SAME_S + 1e-6]
            near = sorted((abs(x[0] - t), k) for k, x in enumerate(off.get((on, fam), ())) if k not in took and abs(x[0] - t) <= SAME_S + 1e-6)
            seen = set()
            for _d, k in near:
                x = off[(on, fam)][k]
                if x[1] in seen: continue                  # the record may end one condition twice in a tenth
                if len(seen) >= most: break
                seen.add(x[1]); took.add(k)
                one = len(two) == 1
                row(on, fam, x, a if one else None, sid if one else None, m.team(a))
    for e in m.o.get("effects") or []:
        if e[2] != "e" or e[0] is None or not e[3] or e[5] not in pl or e[4] not in pl: continue
        fam, every = TICKS.get(X.tname(F, e[3]), (None, None))
        if fam is None: continue
        L, took = off.get((e[5], fam), ()), taken[(e[5], fam)]
        for k in range(1, 6):
            t = e[0] / 10 + k * every
            if e[1] is not None and t > e[1] / 10 + TICK_OFF_S: break
            near = sorted((abs(x[0] - t), q) for q, x in enumerate(L) if q not in took and abs(x[0] - t) <= TICK_OFF_S)
            if near: took.add(near[0][1]); row(e[5], fam, L[near[0][1]], e[4], e[3], m.team(e[4]))
    return out


# How many one use takes off one player where its text says one, two or a number by rank; a skill not here takes all it finds.
TAKES = {"Blessed Light": (1, 1), "Cure Hex": (0, 1), "Remove Hex": (0, 1), "Smite Hex": (0, 1), "Reverse Hex": (0, 1), "Dismiss Condition": (1, 0), "Mend Condition": (1, 0),
         "Mend Ailment": (1, 0), "Smite Condition": (1, 0), "Mending Touch": (2, 0), "Life Sheath": (2, 0), "Deny Hexes": (0, 99), "Divert Hexes": (3, 3), "Harrier's Grasp": (2, 0),
         "Extinguish": (1, 0), "Mending Grip": (1, 0), "Remedy Signet": (1, 0), "Featherfoot Grace": (1, 0), "Enchanted Haste": (1, 0)}
SELF_ONLY = {"Harrier's Grasp": ("c",), "Remedy Signet": ("c",)}       # untagged as a removal: his own text relieves its caster
TICKS = {"Spotless Soul": ("c", 3), "Spotless Mind": ("h", 5)}         # one off him every so many seconds while it is up, by its own text
TICK_OFF_S = 0.15       # a tick against its second: on 7 games with Spotless Soul 156 conditions ended within a tenth of one, under 10 in any tenth half way between
LATER = {"Holy Veil", "Spotless Mind", "Spotless Soul", "Recovery", "Pure Was Li Ming", "Avatar of Dwayna"}      # these take nothing off as they are cast


def _takes(F, sid):
    """What a use of this skill takes off a player: {"c": conditions at most, "h": hexes at most, "self": off its caster alone}; None where it removes neither."""
    import execution as X
    nm = (F.sdata(sid).get("name") or X.tname(F, sid)).replace(" (PvP)", "")
    if nm in LATER: return None
    t = X.tags().get(nm)
    if nm in SELF_ONLY: fams, me = SELF_ONLY[nm], True
    else:
        rem = " ".join((t or {}).get("removes") or ()) if t is not None else " ".join(F.sdata(sid).get("removes") or ()).lower()
        on = str((t.get("on") or {}).get("removes")) if t is not None else "ally"
        if "foe" in on: return None
        fams, me = [f for f, w in (("c", "condition"), ("h", "hex")) if w in rem], on == "self"
    if not fams: return None
    c, h = TAKES.get(nm, (99, 99))
    return {"c": c if "c" in fams else 0, "h": h if "h" in fams else 0, "self": me}


def reses(F, deaths):
    """Each res cast begun on a dead team mate, and its end, from the deaths' own record (`facts.res_casts`): one reading of a res in the engine."""
    m, out = F.m, []
    who = {(m.team(a), m.roles[a]): a for a in m.PL}
    F.casts()
    for d in deaths or ():
        a, tm = d["id"], m.team(d["id"])
        for c in ((d.get("facts") or {}).get("res") or {}).get("casts") or ():
            h = who[(tm, c["by"])]
            x = next((y for y in F._by_agent.get(h, ()) if y[5] == a and round(y[2], 1) == c["t0"]), None)
            sid = None if x is None else x[1]
            by = F._stop.get((h, x[2])) if x is not None else None
            out.append(_row(m, c["t0"], h, a, sid, "res begun"))
            out.append(_row(m, c["t1"], h, a, sid, RES_WORDS[c["kind"]], c["t1"] - d["t"], by[1] if by and c["kind"] == "interrupted" else None))
    return out


def events(F, deaths, over):
    """Every event of the match in time order, those from the Lord's death on left out (`Moments.over`)."""
    L = interrupts(F) + shutdown(F, over) + cleans(F) + reses(F, deaths)
    return sorted((r for r in L if r["t"] < over), key=lambda r: (r["t"], r["what"], r["on"] if r["on"] is not None else -1))
