"""Round 12, job G (R-1197's parts 1, 2, 8, 9 and 10, R-1213): spikes and their catch, damage, healing landed and monk energy of one match, each as a thing
that happened, with its second and its player, so that any stretch of a match is a sum over it. The other half of his ten parts is `parts.py` (interrupts,
shutdown, cleans, reses) and `prevented.py` (damage prevented). Where a fight begins and ends is not read here: it is the report's setting, and no fight is
stored (batch read 25). Stored, judged by nothing and read by no play (R-496).

One shape for every event, the same for all of the ten parts:
  t     our second, one decimal              team  the acting team (1 or 2)       who  the acting player (agent number), or None where the record does not say
  on    the player or NPC acted on           skill the skill id, or None          what what happened (below)
  n     an amount, or None (below)           grp   the linked group of that second its player was in (`with_groups`)
and, where they apply (a sum over the parts need not read them):
  of    the number of the kill attempt an event belongs to (its place among this match's attempts)
  s     how many seconds it lasted           over  overhealing

`what`, the kill attempts (`execution.attempts`, `thrown` and `pressure`, read and not read again; the names are the engine's kinds):
  spike              400 or more on one player inside 3 s: who landed the first hit, n all it landed inside the 3 s, s to its end
  burst              a burst on a hurt player that is no spike of 400 (R-780), the same fields
  pressure           a player kept in danger for a while (R-741); t its start, n what landed on him, who None: it has no beginner
  (t of a spike or burst is its first big hit, 60 or more: the engine's second for it. `joined` rows can come before it.)
  spike thrown       a spike thrown that landed too little to be a spike or a burst (R-837): who threw first, n the usual damage aimed at him
  joined             one row a player who had part in it, the first among them: t his first hit (of a spike thrown: his first skill), n his damage there
  strip, knockdown on monk, interrupt on monk     what came with it: from 3 s before the first big hit to its end (R-708)
  prot for him, heal for him  a prot or heal of his team for the target that landed in time (R-797): t as it finished, n the health it gave him there (None: none
                     recorded). The same health is in `heal` below, so a sum of healing reads `heal` alone; as `joined` is in `damage`. What
                     comes as its enchantment ends (Patient Spirit) is in `heal` at its own second, not here
  prot for him late, heal for him late        one that finished after he died
  prot for him stopped, heal for him stopped  one begun for him that did not finish
  interrupt          a defender's interrupt that stopped one of the spike's skills (`skill` the interrupt, `on` the player stopped)
  killed, lived      how it ended, at its last second. `who` None; `on` the target; n the prots, heals and interrupts that landed for him. Whether one he lived
                     through was "caught" is left to the reader of it: lived with n of 1 or more, something was done for him; lived with 0, nothing was. One death can end a spike and a pressure both: count deaths from the deaths, not from here
`what`, the amounts:
  damage             the hits of one player on one target in one tenth. `on` may be an NPC or the Lord. Life stolen by a hit is in it, as in gvg.report's totals. skill: the
                     one skill of his that finished on that target in that tenth, else None (the replay names no skill on a hit)
  degen              gvg.report's, laid on its seconds (degen.py): n over the `s` seconds from t, at an even rate, so a part of it is a part of n
  heal               healing on a player: n what landed, `over` what he had no health missing for (`landings`). skill: `_name_heals`; None where not told
                     mark "by rule": Shield Guardian's heal as it blocks, which the replay does not record (`_guardian_heals`)
                     aura, aura_n: where Aura of Faith was on him ("gains more Health when healed"), who had put it there and how much of n it added: n is the healer's
                     whole heal; gvg.report takes that part out of his total and puts it in the Aura's caster's
  life steal         what a vampiric weapon's hit gave its holder, n and `over` the same
  heal on an NPC     n the healing cast: an NPC's health is not in the replay, so what landed is not known
Damage prevented, blocks among it, is `prevented.py`'s. What a spirit pays for its own attacks is recorded as damage by its Ritualist, and is left out
(`_own_spirit`).

Monk energy is no event: `energy` holds it by the 2 seconds gvg.report's model gives (`monk_energy`).

Groups: `groups(M)` is who can cast on whom at every second (R-1110, `Moments._acts_raw`, the reading `fights_now` stores), the groups of one team alone with
them; `with_groups(M, events)` puts `grp` on any list of events in the shared shape, those of `parts.py` and `prevented.py` too. `grp` is a place in
`groups(M)["rosters"]`, the same for every list of one match, so it is stored once."""
import bisect, collections

AT_ONCE = 1                # tenths: a heal or a hit comes with the cast that finished in its own tenth or the one beside it
END_HEAL = 2               # tenths: a heal that comes as an effect ends (execution.END_HEAL_S)
AURA_MORE = "% extra Healing"  # Aura of Faith's in the skill data
GUARDIAN_HEAL = "Healing"  # Shield Guardian's heal in the skill data
STEAL = (3, 5)             # a vampiric weapon's life steal a hit (prevented.py)


def _row(m, t, who, on, skill, what, n=None, team=None, **k):
    return {"t": round(t, 1), "team": team if team is not None else m.team(who), "who": who, "on": on, "skill": skill, "what": what,
            "n": None if n is None else round(n, 1), **{a: (round(b, 1) if isinstance(b, float) else b) for a, b in k.items() if b is not None}}


# ---- the groups of each second
def groups(M):
    """{"rosters": [[agents]], "runs": [[roster, first second, last second]]}: who could cast on whom, linked player to player (R-1110), every second."""
    if getattr(M, "_grp_table", None) is not None: return M._grp_table
    place, rosters, runs, open_ = {}, [], [], {}
    for t in range(M.T + 1):
        now = {tuple(sorted(g)) for g in M._acts_raw(t)}
        for g in [g for g in open_ if g not in now]: runs.append(open_.pop(g))
        for g in sorted(now):
            if g not in place: place[g] = len(rosters); rosters.append(list(g))
            open_.setdefault(g, [place[g], t, t])[2] = t
    runs += open_.values()
    M._grp_table = {"rosters": rosters, "runs": sorted(runs, key=lambda r: (r[1], r[0]))}
    return M._grp_table


def with_groups(M, events):
    """`grp` on every event, in place: the group its player was in at its second; where he was dead by then (a death, degen that outlived him) the group of
    his last second alive, up to two before; else the group of the player acted on; None where neither can be placed (before the clock, an NPC
    on an NPC)."""
    if getattr(M, "_grp_at", None) is None:
        at = {}
        for g, t0, t1 in groups(M)["runs"]:
            for t in range(t0, t1 + 1):
                for a in M._grp_table["rosters"][g]: at[(a, t)] = g
        M._grp_at = at
    at = M._grp_at
    for e in events:
        t = int(e["t"])
        e["grp"] = next((at[(a, u)] for a in (e["who"], e["on"]) if a is not None for u in (t, t - 1, t - 2) if (a, u) in at), None)
    return events


# ---- spikes, the kill attempts that are not spikes, and their catch
def _catch(E, c, t1, died, what, tgt, no):
    """The row of one prot or heal begun for the target: landed in time, late, or stopped."""
    from forensics import outcome, LATE
    o = outcome(c, t1 if died else None)
    if o == "finished":
        got = sum(n for u, h, n in _landed_on(E, tgt) if h == c[0] and c[3] - .15 <= u <= c[3] + .15)
        return _row(E.m, c[3], c[0], tgt, c[1], what, got or None, of=no)
    return _row(E.m, c[3] if c[3] is not None else c[2], c[0], tgt, c[1], what + (" late" if o == LATE else " stopped"), of=no)


def spikes(E, attempts, pressure, thrown):
    import execution as X
    from forensics import is_prot, is_heal, DANGER_FIRE
    F, m, out = E.F, E.m, []
    F.casts()
    wins = {}
    for tm in (1, 2):
        for t, tgt, _dmg, win, _d, _h in F.spikes(tm): wins[(tm, tgt, round(([x for x in win if x[3] >= 60] or win)[0][0], 1))] = win
    todo = [("burst" if r["hurt"] is not None else "spike", r) for r in attempts] + [("pressure", r) for r in pressure] + [("spike thrown", r) for r in thrown if not r["attempt"]]
    stops = [(i[0] / 10, i[1], i[2], i[3]) for i in m.o.get("interrupts") or [] if i[0] is not None and i[1] in m.PL and i[3] in m.PL]
    for no, (kind, r) in enumerate(sorted(todo, key=lambda x: (x[1]["t"], x[0], x[1]["id"]))):
        tm, tgt, t0 = r["tm"], r["id"], r["t"]
        by = collections.OrderedDict()                     # player -> [his first hit, its skill, his damage]
        if kind in ("spike", "burst"):
            for u, a, sid, n in sorted(wins[(tm, tgt, t0)], key=lambda x: x[0]): by.setdefault(a, [u, sid, 0])[2] += n
            t1, n = t0 + r["s"], r["dmg"]
        elif kind == "pressure":
            t1 = t0 + r["s"]
            for u, n_, _k, src in F.taken(tgt, t0 - DANGER_FIRE[1], t1)[1]:
                if src in m.PL: by.setdefault(src, [u, None, 0])[2] += n_
            n = r["dmg"]
        else:
            t1, n = t0 + (r["died"] if r["died"] is not None else X.ATT_AFTER_S), r["usual"]
            hit = collections.Counter()
            for u, src, on, n_ in E.dm:
                if on == tgt and t0 - .05 <= u <= t0 + X.SPIKE_S: hit[src] += n_
            roles = {m.roles[a]: a for a in F.players(tm)}
            for w in r["by"]:
                a = roles[w]
                u = min((c[3] for c in F._by_agent.get(a, ()) if c[5] == tgt and c[3] is not None and t0 - .05 <= c[3] <= t0 + X.SPIKE_S), default=None)
                v = min((u_ for u_ in E.att.get(a, ()) if t0 - .05 <= u_ <= t0 + X.SPIKE_S), default=None)
                by[a] = [min(x for x in (u, v, t0 + X.SPIKE_S) if x is not None), None, hit[a]]
            by = collections.OrderedDict(sorted(by.items(), key=lambda kv: kv[1][0]))
        died = bool(r["killed"])
        first = None if kind == "pressure" else next(iter(by), None)
        out.append(_row(m, t0, first, tgt, None if first is None else by[first][1], kind, n, team=tm, of=no, s=float(t1 - t0)))
        out += [_row(m, u, a, tgt, sid, "joined", n_, of=no) for a, (u, sid, n_) in by.items()]
        w0 = t0 - X.ATT_BEFORE_S
        for s in E.R.get("strips", ()):
            if s["team"] == m.tag[tm] and s["target"] == m.roles[tgt] and w0 <= s["t"] <= t1:
                off = X.ench_off(E).get((tgt, round(s["t"] * 10), s["enchantment"]))
                out.append(_row(m, s["t"], E.agent.get((s["team"], s.get("by"))), tgt, _sid(F, s["skill"]), "strip", team=tm, of=no, off=off[0] if off else None))
        mine, theirs = set(F.players(tm)), set(F.players(3 - tm))
        monks = {h for h in theirs if h in E.monk}
        out += [_row(m, k[0] / 10, k[1], k[2], k[3], "knockdown on monk", of=no) for k in m.o.get("knockdowns") or [] if k[0] is not None and k[2] in monks and k[1] in mine and w0 <= k[0] / 10 <= t1]
        out += [_row(m, u, a, b, sid, "interrupt on monk", of=no) for u, a, sid, b in stops if b in monks and a in mine and w0 <= u <= t1]
        got = []
        for h in theirs:
            for c in F._by_agent.get(h, ()):
                if not (F.cast_on(c, tgt) and w0 <= c[2] <= t1): continue
                sd = F.sdata(c[1])
                w = "prot for him" if is_prot(sd) else "heal for him" if is_heal(sd) else None
                if w and (died or c[3] is None or c[3] <= t1 + 1e-6): got.append(_catch(E, c, t1, died, w, tgt, no))
        for c in (c for a in by for c in F._by_agent.get(a, ()) if c[5] == tgt and w0 <= c[2] <= t1 and c[4] == "interrupted"):
            x = next(((u, a, sid) for u, a, sid, b in stops if b == c[0] and a in theirs and c[3] is not None and abs(u - c[3]) <= .35), None)
            if x: got.append(_row(m, x[0], x[1], c[0], x[2], "interrupt", of=no))
        out += got
        out.append(_row(m, t1, None, tgt, None, "killed" if died else "lived", sum(g["what"] in ("prot for him", "heal for him", "interrupt") for g in got), team=tm, of=no))
    return out


def _sid(F, name):
    if getattr(F, "_by_name", None) is None: F._by_name = {v: k for k, v in F.SN.items()}
    return F._by_name.get(name)


# ---- damage
def _own_spirit(m):
    """The rows of damage that are a spirit paying health for its own attack: from its Ritualist, on a spirit of a skill on his own bar, armour ignoring."""
    bars = {a: {_plain(m.sk(b)) for b in m.A[a].get("bar") or [] if b} for a in m.PL}
    return lambda a, b, kind: kind == "armor_ignoring" and "spirit" in (m.A[b].get("n") or "") and _plain(m.A[b]["n"].split(" spirit")[0]) in bars[a]


def _plain(n): return "".join(ch for ch in (n or "").replace("PvP", "").lower() if ch.isalpha())


def damage(E):
    F, m, pl = E.F, E.m, set(E.m.PL)
    F.casts()
    own, hits = _own_spirit(m), collections.OrderedDict()
    for e in F.ev:
        if e[1] != "dm" or e[0] is None or e[2] not in pl or not isinstance(e[3], int) or e[3] >= len(m.A) or e[3] == e[2]: continue
        if not isinstance(e[5], (int, float)) or e[5] <= 0 or (e[3] in pl and m.team(e[3]) == m.team(e[2])) or own(e[2], e[3], e[6]): continue
        k = (e[0], e[2], e[3]); hits[k] = hits.get(k, 0) + e[5]
    done = collections.defaultdict(set)
    for L in F._by_agent.values():
        for c in L:
            if c[4] == "finished" and c[3] is not None and c[1] is not None:
                for d in range(-AT_ONCE, AT_ONCE + 1): done[(round(c[3] * 10) + d, c[0], c[5])].add(c[1])
    out = [_row(m, t / 10, a, b, next(iter(s)) if len(s) == 1 else None, "damage", n) for (t, a, b), n in hits.items() for s in [done.get((t, a, b), ())]]
    for tgt, rows in m.degen().rows.items():
        sec = collections.defaultdict(float)               # (source, kind, second) -> what it took in that second
        for u, n, src, kind in rows:
            if src in pl and src != tgt: sec[(src, str(kind), u)] += n
        run = None                                         # [source, kind, from, seconds, a second]
        for (src, kind, u), n in sorted(sec.items()):
            if run and run[:2] == [src, kind] and abs(u - (run[2] + run[3])) < 1e-6 and abs(n - run[4]) < 1e-6: run[3] += 1; continue
            if run: out.append(_row(m, run[2], run[0], tgt, None, "degen", run[3] * run[4], s=run[3]))
            run = [src, kind, u, 1, n]
        if run: out.append(_row(m, run[2], run[0], tgt, None, "degen", run[3] * run[4], s=run[3]))
    return out


# ---- healing
def _guardian_heals(E):
    """{player: [(second, caster, amount, skill id)]}: Shield Guardian's own heal. "If an attack is blocked, all allies in earshot are healed for 10..35 and
    Shield Guardian ends": the replay shows each block (how the enchantment ended) and records no heal for it, though the health of the allies near him rises
    at that second; gvg.report credits it. The amount is the skill's at its caster's Protection Prayers (the usual rank where that is not read), to the living
    allies within earshot of the one who blocked. Without it a Prot with Shield Guardian reads at a half of his healing."""
    if getattr(E, "_sgh", None) is not None: return E._sgh
    import execution as X, movepower
    from forensics import EARSHOT_R
    F, m, out = E.F, E.m, collections.defaultdict(list)
    for e in m.o.get("effects") or ():
        if e[1] is None or e[4] not in m.PL or e[5] not in m.PL or "shield_guardian_block" not in str(e[6]): continue
        sd, t = F.sdata(e[3]), e[1] / 10
        rank = (movepower._ranks().get((E.rid, m.nm(e[4]))) or {}).get(sd.get("attr"))
        if rank is None: rank = X.usual_rank(X.tname(F, e[3]), sd.get("attr"))
        if rank is None: continue
        n = X._rule_val(sd, GUARDIAN_HEAL, rank)
        for a in F.players(m.team(e[4])):
            if F.alive(a, t) and (a == e[5] or X._far(F.dist(a, e[5], t)) <= EARSHOT_R): out[a].append((t, e[4], n, e[3]))
    E._sgh = out
    return out


def landings(E, a):
    """[(second, healer, healing cast, of it landed, skill id where it is known at once)] for every heal on player a, Shield Guardian's among them. The replay records a heal as cast; what landed is what he had health missing
    for: his health is the replay's own at each sample (about one a second), and between two samples the hits, the degen and the heals are walked in order
    from it (`execution.ledger`'s walk, over the whole match), a heal filling him no further than his maximum. Where his health is not read, landed is None."""
    F = E.F
    ts = F._track(a)[0]
    ev = [(u, 0, n, None, None) for u, n, _k, _s in F._taken_index().get(a) or ()] + [(u, 1, n, h, None) for u, h, n in E.hl.get(a, ())] + [(u, 1, n, h, s) for u, h, n, s in _guardian_heals(E)[a]]
    ev.sort(key=lambda x: (x[0], x[1]))
    out, at, h = [], None, None
    for u, k, n, src, sid in ev:
        i = bisect.bisect_left(ts, u - 1e-6) - 1                # the last sample before its own tenth
        if i != at: at, h = i, (F.health(a, ts[i]) if i >= 0 else None)
        if h is None:
            if k: out.append((u, src, n, None, sid))
            continue
        if not k: h = max(0.0, h - n); continue
        got = max(0.0, min(n, (F.max_health(a, u) or h) - h)); h += got
        out.append((u, src, n, got, sid))
    return out


def _landed_on(E, a):
    """[(second, healer, healing landed)] on a, from `landings`, kept for the match."""
    if getattr(E, "_lnd", None) is None: E._lnd = {}
    if a not in E._lnd: E._lnd[a] = landings(E, a)
    return [(u, h, n if got is None else got) for u, h, n, got, _s in E._lnd[a]]


def _name_heals(E, rows):
    """The skill of each heal: the replay names none. rows: [(second, healer, on, amount)]; the list of skill ids (or None) in the same order.
    The skills a healer's healing can be are those gvg.report credits with healing in this match (with no summary: those whose text heals). A heal can be
    one of them where, at its tenth, a cast of it by him finished on that player, or finished on another and the skill heals an area; where an effect of it
    he put on that player ended; where one is up on that player; or where a spirit of it he made can be alive (a spirit that steals health heals itself
    alone: Bloodsong). None of these, and one skill is all he heals with: that is it (an Aria's effect is not in the record). One such skill: that is it. Several: the one
    whose heals, where nothing else could have made them, were most often of this amount; where that does not tell, in the order just given."""
    F, m = E.F, E.m
    x = (m.extras().o.get("skills") or {}) if m.extras().summary else None
    words = lambda s: (F.sdata(s).get("desc") or "").lower()
    heals = lambda s: any(w in words(s).replace("health regeneration", "") for w in ("heal", "gain", "steal"))      # regeneration is no heal in the replay (Mystic Regeneration, Weapon of Warding)
    steals = lambda s: "spirit steal" in words(s)
    can, own = collections.defaultdict(set), collections.defaultdict(set)      # own: those with healing of their own; the rest give their caster's Divine Favor, with the cast alone
    for a in m.PL:
        if x is None: can[a] = {b for b in m.A[a].get("bar") or [] if b and heals(b)}
        else: can[a] = {r[1] for r in x.get(str(a)) or () if r[1] and (any(r[9:11]) or (any(r[7:9]) and heals(r[1])))}
        own[a] = {s for s in can[a] if heals(s)} if x is None else {r[1] for r in x.get(str(a)) or () if any(r[7:9]) and r[1] in can[a]}
    cast, ends, up, spirit = collections.defaultdict(list), collections.defaultdict(list), collections.defaultdict(list), collections.defaultdict(list)
    for a, L in F._by_agent.items():
        for c in L:
            if c[4] != "finished" or c[3] is None or c[1] not in can.get(a, ()): continue
            T = round(c[3] * 10)
            for d in range(-AT_ONCE, AT_ONCE + 1): cast[(a, T + d)].append((c[1], c[5]))
            if "Ritual" in (F.sdata(c[1]).get("type") or ""): spirit[a].append((T, T + 10 * float(F.sdata(c[1]).get("duration") or 90), c[1]))
    for e in F.ev:
        if e[1] == "ca" and e[4] in can.get(e[2], ()):
            for d in range(-AT_ONCE, AT_ONCE + 1): cast[(e[2], e[0] + d)].append((e[4], e[2]))
    for e in list(m.o.get("effects") or ()) + list(m.extras().o.get("lord_effects") or ()):
        if e[0] is None or e[3] not in own.get(e[4], ()): continue
        up[(e[4], e[5])].append((e[0], e[1] if e[1] is not None else 1e9, e[3]))
        if e[1] is not None:
            for d in range(-END_HEAL, END_HEAL + 1): ends[(e[4], e[5], e[1] + d)].append(e[3])
    def options(u, a, b):
        T, o = round(u * 10), collections.OrderedDict()
        for s, on in cast.get((a, T), ()):
            if on == b: o.setdefault(s, "cast")
        for s in ends.get((a, b, T), ()): o.setdefault(s, "end")
        for t0, t1, s in up.get((a, b), ()):
            if t0 <= T <= t1: o.setdefault(s, "up")
        for s, on in cast.get((a, T), ()):
            if on != b and s in own[a]: o.setdefault(s, "area")
        of = _plain((m.A[b].get("n") or "").split(" spirit")[0]) if b not in m.PL and "spirit" in (m.A[b].get("n") or "") else None
        for t0, t1, s in spirit.get(a, ()):
            if t0 <= T <= t1 and (of == _plain(m.sk(s)) if steals(s) else of is None): o.setdefault(s, "spirit")
        if not o and len(can.get(a, ())) == 1: o[next(iter(can[a]))] = "all he has"
        return o
    opts = [options(u, a, b) for u, a, b, _n in rows]
    seen = collections.defaultdict(collections.Counter)
    for (_u, a, _b, n), o in zip(rows, opts):
        if len(o) == 1: seen[(a, next(iter(o)))][round(n)] += 1
    out = []
    for (_u, a, _b, n), o in zip(rows, opts):
        if len(o) < 2: out.append(next(iter(o), None)); continue
        share = lambda s: seen[(a, s)][round(n)] / max(1, sum(seen[(a, s)].values()))
        out.append(max(o, key=share))                          # max keeps the first of equals: the order of `options`
    return out


def _auras(E):
    """{player: [(from, to, caster, the share of a heal on him that Aura of Faith added)]}, at the caster's Protection Prayers (the usual rank where not read)."""
    import execution as X, movepower
    F, m, out = E.F, E.m, collections.defaultdict(list)
    for e in m.o.get("effects") or ():
        if e[2] != "e" or e[0] is None or e[4] not in m.PL or X.tname(F, e[3]) != "Aura of Faith": continue
        sd = F.sdata(e[3])
        rank = (movepower._ranks().get((E.rid, m.nm(e[4]))) or {}).get(sd.get("attr"))
        if rank is None: rank = X.usual_rank("Aura of Faith", sd.get("attr"))
        if rank is None: continue
        p = X._rule_val(sd, AURA_MORE, rank) / 100
        out[e[5]].append((e[0] / 10, e[1] / 10 if e[1] is not None else 1e9, e[4], p / (1 + p)))
    return out


def healing(E):
    F, m, pl = E.F, E.m, set(E.m.PL)
    F.casts()
    auras = _auras(E)
    rows = []                                              # [second, healer, on, cast, landed]
    for b in m.PL:
        _landed_on(E, b)
        rows += [(u, h, b, n, got, s) for u, h, n, got, s in E._lnd[b] if h in pl]
    for e in F.ev:
        if e[1] == "hl" and e[0] is not None and e[2] in pl and isinstance(e[3], int) and e[3] not in pl and e[3] < len(m.A) and isinstance(e[5], (int, float)) and e[5] > 0: rows.append((e[0] / 10, e[2], e[3], e[5], None, None))
    hit = {(e[0], e[2]) for e in F.ev if e[1] == "dm" and len(e) > 6 and e[6] == "armor_ignoring" and round(e[5] or 0) in STEAL}
    sids = [r[5] or s for r, s in zip(rows, _name_heals(E, [r[:4] for r in rows]))]
    out = collections.OrderedDict()                        # one row a healer, player, skill and tenth
    for (u, h, b, n, got, rule), sid in sorted(zip(rows, sids), key=lambda x: (x[0][0], x[0][1], x[0][2], x[1] or 0)):
        steal = h == b and round(n) in STEAL and (round(u * 10), h) in hit
        what = "life steal" if steal else "heal" if b in pl else "heal on an NPC"
        o = out.setdefault((round(u, 1), h, b, None if steal else sid, what, "by rule" if rule else None), [0.0, 0.0, False])
        o[0] += n if got is None else got; o[1] += 0 if got is None else n - got; o[2] |= got is None and b in pl
    L = []
    for (u, h, b, sid, what, mark), (n, ov, unread) in out.items():
        au = None if mark or unread or not n else next(((by, n * sh) for t0, t1, by, sh in auras.get(b, ()) if t0 <= u <= t1), None)      # no second heal is asked of Shield Guardian's, read by rule
        L.append(_row(m, u, h, b, sid, what, None if unread else n, over=ov or None, mark=mark, aura=au and au[0], aura_n=au and float(au[1])))
    return L


# ---- monk energy
def monk_energy(M):
    """Each backline monk's energy as gvg.report models it (the replay holds none; energy.py): {"step", "start", "monks": {agent: {"lo", "hi", "add"}}}. lo and
    hi: the least and most he can have on the set he holds, one value every `step` seconds from `start`, None while he is dead or where it is unread.
    add: [[second, energy]] where it changes: what taking up his double high set would add (R-667), so lo + add is `Energy.at`'s `lo`. None where
    gvg.report has no energy for the match."""
    m = M.m
    En = m.energy()
    if not En.ok: return None
    import math
    k0 = max(0, math.ceil(-En.start / En.step))
    out = {"step": En.step, "start": round(En.start + k0 * En.step, 1), "monks": {}}
    for a in En.monks(m.PL):
        lo, hi, add = [], [], []
        t = out["start"]
        while t <= M.over:
            r = En.at(a, t + 1e-6)
            lo.append(None if r is None else r["shown"][0]); hi.append(None if r is None else r["shown"][1])
            if r is not None:
                d = round(r["top"] - r["cap"], 1)
                if not add or add[-1][1] != d: add.append([round(t, 1), d])
            t += En.step
        out["monks"][a] = {"lo": lo, "hi": hi, "add": add}
    return out


def record(M, EX, attempts, pressure):
    """What goes on the match's record (`facts3.add`): the events in time order, those from the Lord's death on left out (`Moments.over`), the groups and the energy."""
    import execution as X
    L = spikes(EX, attempts, pressure or (), X.thrown(EX, attempts)) + damage(EX) + healing(EX)
    L = sorted((r for r in L if 0 <= r["t"] < M.over or (r["what"] in ("killed", "lived") and r["t"] <= M.over + X.ATT_AFTER_S)), key=lambda r: (r["t"], r.get("of", -1), r["what"], r["who"] if r["who"] is not None else -1, r["on"], r["skill"] or 0))
    return {"events": with_groups(M, L), "groups": groups(M), "energy": monk_energy(M)}
