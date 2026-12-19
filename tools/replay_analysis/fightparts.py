"""Round 12, job F4 (R-1197, R-1213): what each player and each team did in each fight of the match, in his ten parts, as counts. A sum over the stored events
(`parts.py`, `parts2.py`, `prevented.py`) laid on the stored fights (`fightrecord.py`); it reads nothing new from the replay but what each cast cost.
The usual of the top third of players is made from these counts over many matches by `tools/golden/top_third.py`. Stored, read by no play (R-496).

  {"players": {agent: {name, team, role, wide, narrow, monk, can_interrupt}},   wide and narrow: his kind of bar (`kinds_of`)
   "fights": [{id, type, kind, t0, t1, "players": {agent: {s, ...}}, "teams": {team: {...}}}], "left_out": {...}, "energy_read": True or False}

A player's second is a fight's where he is alive and in the fight's linked group (R-1110), as the fight record counts it; a second two split fights claim is the
first's. An event is the fight's its player is in at that second (a dead man's, up to two seconds before), else the fight of the player it was done to. What is in no fight of the record is in no count.

A player's counts in a fight (a count of none is left out):
  s            seconds in the fight, the denominator of every "a fight minute"
  interrupts   part 3: casts stopped by his thrown interrupts, of players; `listed` of them on the list of skills worth interrupting (R-727)
  shut_def     part 4: what he landed on their weapon characters (R-344): Blind, Cripple, Weakness, Daze, a slowing or shutdown hex, a knockdown, a disable
  shut_off     part 5: the same on their backline monks and healers, and his Cry of Frustration's interrupts of them ("We can add shame, migrane, frustration to that too")
  useful, spent   part 8, a backline monk's: healing landed on players and damage prevented, a block at what that attack usually hits for (R-1215), and the listed
               energy of the casts he started (R-678, R-680); Aegis, Protective Spirit and Aura of Stability out of both (R-704 c). What Aura of Faith added to a heal is its caster's
  damage       part 9, everyone's but a backline monk's: on players, degen in it
  energy, energy_n   part 10, a backline monk's: his energy as one pool over his weapon sets, of 62 (R-1050, `Energy.pool_at`, as the deaths' own record reads it), at each death of a team mate in this fight, summed, and how many were read
A team's counts in a fight:
  spikes_thrown, spikes_landed   part 1: landed, a spike or a burst (`execution.attempts`); thrown, those and the spikes thrown with a spike's damage aimed (SPIKE_DMG) that landed as neither
  attempts_on, lived   part 2: kill attempts on it that killed, or that it lived through with a prot, heal or interrupt landed for the target; a pressure attempt that a spike or burst on
               the same player overlaps is that spike's and not counted again
  to_clean, cleaned, clean_s     part 6: each stretch a condition or hex that shuts a player down (`parts.matters`, `parts._hex_kind`) stood on one of its players, begun in the fight and not
               ended by his death; those a removal ended; the seconds these had stood
  res_begun, res_done   part 7: res casts begun on its dead, but for fakes and those stopped as he was up; those finished"""
import collections

SHUT = {"blind", "cripple", "daze", "weakness", "slowing hex", "shutdown hex", "knockdown"}
ENDS = {"res done": 1, "res interrupted": 0, "res given up": 0, "res broken by death": 0}
BACK_S = 2              # a dead man's event is placed by his last second alive, up to this long before (`parts2.with_groups`)


def kinds_of(m, a):
    """(wide, narrow): his kind of bar. Wide: profession and what he hits with (`npcpower.bar_class`, R-433), a backline monk "Backline monk". Narrow: profession
    and elite (a monk by his elite, R-704 a), None where the observer saw none."""
    import npcpower
    from common import backline_monk, skill_row
    p = m.A[a].get("p") or "?"
    e = next((r["name"].replace(" (PvP)", "") for r in (skill_row(b, m.sk(b)) for b in m.A[a].get("bar") or [] if b) if r and r.get("elite")), None)
    w = "Backline monk" if backline_monk(m, a) else "Healing ritualist" if p == "Ritualist" and npcpower.bar_class(m, a).startswith("Backline") else npcpower.bar_class(m, a)
    return w, None if e is None else f"{'Backline monk' if backline_monk(m, a) else p}: {e}"


def _seconds(M, R):
    """{(agent, second): place in the record's fights}, worked out again from the fights' spans and the groups, and held against the record's own count of every
    player's seconds: a difference stops the reading (R-460)."""
    import parts2
    m, G = M.m, parts2.groups(M)
    last = int(min(M.over, M.T))
    at = collections.defaultdict(list)
    for g, t0, t1 in G["runs"]:
        ros = frozenset(G["rosters"][g])
        if len({m.team(a) for a in ros}) == 2:
            for t in range(t0, min(t1, last) + 1): at[t].append(ros)
    main = {t: max(gs, key=lambda g: (len(g), sorted(g))) for t, gs in at.items()}
    tm_of = {m.tag[tm]: tm for tm in M.st.teams}
    who = {(m.team(a), m.roles[a]): a for a in m.PL}
    out = {}
    for k, f in sorted(enumerate(R["fights"]), key=lambda x: (x[1]["type"] != "main", x[0])):
        a0, b0 = f["span"]
        if f["type"] == "main": secs = {t: main[t] for t in range(a0, b0 + 1) if t in main}
        else:
            ids = {who[(tm_of[f["team"]], r)] for r in f["split_players"]}
            secs = {}
            for t in range(a0, b0 + 1):
                g = next((g for g in sorted(at.get(t, ()), key=lambda g: -len(g)) if g != main.get(t) and g & ids), None)
                if g is not None: secs[t] = g
        n = collections.Counter(a for g in secs.values() for a in g)
        told = {who[(tm_of[tag], r)]: v[2] for tag, rows in f["players"].items() for r, v in rows.items()}
        if dict(n) != told: raise RuntimeError(f"fightparts: the seconds of fight {f['id']} ({f['type']}, {a0} to {b0}) are not the fight record's: {dict(n)} against {told} (R-460)")
        for t, g in secs.items():
            for a in g: out.setdefault((a, t), k)
    return out


def _stretches(m, P, deaths):
    """Part 6's chances: [(player, from, to, taken off by a removal)]. A condition or hex put on again as the last ended is one stretch."""
    import parts
    S, died = collections.defaultdict(list), collections.defaultdict(list)
    for a, t in deaths: died[a].append(t)
    for e in P:
        w = e["what"]
        if not (w in ("slowing hex", "shutdown hex") or w in ("blind", "cripple", "daze") and parts.matters(m, e["on"], e["of"])): continue
        L, t1 = S[(e["on"], e["of"])], e["t"] + (e["n"] or 0)
        if L and e["t"] - L[-1][1] <= parts.SAME_COND_S: L[-1][1] = max(L[-1][1], t1)
        else: L.append([e["t"], t1])
    off = collections.defaultdict(list)
    for e in P:
        if e["what"] == "clean": off[(e["on"], e["of"])].append(e["t"])
    out = []
    for (a, of), L in S.items():
        for t0, t1 in L:
            took = any(abs(t - t1) <= parts.SAME_COND_S for t in off.get((a, of), ()))
            if not took and any(abs(t - t1) <= parts.SAME_COND_S for t in died[a]): continue
            out.append((a, t0, t1, took))
    return out


def record(M, EX, facts3):
    """What goes on the match's record (`facts3.add`, "fight_parts"), from the record's own parts, parts2, prevented and fight_record: one missing stops it (R-460)."""
    import casting, execution as X
    from common import backline_monk
    from forensics import SPIKE_DMG
    from phases import healer
    m, F = M.m, EX.F
    for k in ("parts", "parts2", "prevented", "fight_record"):
        if facts3.get(k) is None: raise RuntimeError(f"fightparts: the match's record holds no `{k}` (R-460)")
    P, E2, PV, R = facts3["parts"], facts3["parts2"]["events"], facts3["prevented"]["events"], facts3["fight_record"]
    pl, AT = set(m.PL), _seconds(M, R)
    monk = {a for a in pl if backline_monk(m, a)}
    apart = lambda sid: sid is not None and m.sk(sid) in casting.APART
    def place(a, t):                                      # the fight he is in at t; only a dead man is looked for further back
        t = min(int(t), M.T)
        return AT.get((a, t)) if M.AL[a][t] else next((AT[(a, u)] for u in range(t, t - BACK_S - 1, -1) if (a, u) in AT), None)
    pc, tc, left = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter), collections.Counter()
    for (a, _t), k in AT.items(): pc[(k, a)]["s"] += 1
    def add(a, t, key, n=1, on=None):                     # the fight of the player it was done to where his own side stands in none: the hit that kills the last of them
        k = place(a, t)
        if k is None and on is not None: k = place(on, t)
        if k is None: left[key] += n
        else: pc[(k, a)][key] += n
    def for_team(tm, a, t, **kv):                          # counts of team tm, in the fight player a is in
        k = place(a, t)
        (left if k is None else tc[(k, tm)]).update(kv)
    # parts 3, 4 and 5
    made = {e["skill"] for e in P if e["what"] in SHUT or e["what"].startswith("interrupt")}      # a disable whose skill is a hex, a knockdown or an interrupt is that row already (Diversion, Shame); Blackout's is its own
    for e in P:
        a, on, w = e["who"], e["on"], e["what"]
        if w in SHUT or w == "disabled":
            if w == "disabled" and e["skill"] in made or e["side"] is None: continue
            if a not in pl: left["shutdown, by whom not told"] += 1; continue
            add(a, e["t"], "shut_def" if e["side"] == "defensive" else "shut_off", on=on)
        elif w == "interrupt landed" and a in pl and on in pl:
            add(a, e["t"], "interrupts", on=on)
            if e["side"] is not None: add(a, e["t"], "listed", on=on)
            if X.tname(F, e["skill"]).replace(" (PvP)", "") == "Cry of Frustration" and healer(m, on): add(a, e["t"], "shut_off", on=on)
    # part 8
    for e in E2:
        if e["what"] == "heal" and e["who"] in pl and e["on"] in pl and e["n"] and not apart(e["skill"]):
            more = e.get("aura_n") or 0
            if e["who"] in monk: add(e["who"], e["t"], "useful", e["n"] - more)
            if more and e.get("aura") in monk: add(e["aura"], e["t"], "useful", more)
    for e in PV:
        if e["who"] in monk and e["on"] in pl and e["what"] in ("prevented", "block") and e["n"] and not apart(e["skill"]): add(e["who"], e["t"], "useful", e["n"] * e.get("odds", 1))
    for c in F.casts():
        if c[0] in monk and c[1] is not None and 0 <= c[2] < M.over and not apart(c[1]): add(c[0], c[2], "spent", casting._cost(c[1], m.sk(c[1])))
    # part 9
    for e in E2:
        if e["who"] not in pl or e["who"] in monk or e["on"] not in pl: continue
        if e["what"] == "damage": add(e["who"], e["t"], "damage", e["n"], on=e["on"])
        elif e["what"] == "degen":
            s = max(1, int(round(e["s"])))
            for u in range(s): add(e["who"], e["t"] + u, "damage", e["n"] / s, on=e["on"])
    # parts 1 and 2
    end = {e["of"]: e for e in E2 if e["what"] in ("killed", "lived")}
    big = collections.defaultdict(list)
    for e in E2:
        if e["what"] in ("spike", "burst"): big[e["on"]].append((e["t"], end[e["of"]]["t"]))
    for e in E2:
        w, on = e["what"], e["on"]
        if w in ("spike", "burst") or w == "spike thrown" and e["n"] >= SPIKE_DMG: for_team(e["team"], on, e["t"], spikes_thrown=1, spikes_landed=int(w != "spike thrown"))
        if w in ("spike", "burst", "pressure"):
            z = end[e["of"]]
            if w == "pressure" and any(t0 <= z["t"] and t1 >= e["t"] for t0, t1 in big[on]): continue
            if z["what"] == "killed" or z["n"]: for_team(m.team(on), on, e["t"], attempts_on=1, lived=int(z["what"] == "lived"))
    # part 6
    deaths = [(a, t) for a, v in M.st.death_times.items() for t in v if 0 <= t < M.over]
    for a, t0, t1, took in _stretches(m, P, deaths): for_team(m.team(a), a, t0, to_clean=1, cleaned=int(took), clean_s=t1 - t0 if took else 0)
    # part 7
    for e in P:
        if e["what"] in ENDS: for_team(m.team(e["who"]), e["who"], e["t"], res_begun=1, res_done=ENDS[e["what"]])
    # part 10
    En = m.energy()
    if En.ok:
        for d, t in deaths:
            k = place(d, t)
            for a in monk:
                if a == d or m.team(a) != m.team(d) or k is None or AT.get((a, int(t))) != k: continue
                r = En.pool_at(a, t)
                if r is None or r["pool"] is None: left["monk energy not read"] += 1      # no sample, or 0 shown on a low set and nothing to carry (R-1050)
                else: pc[(k, a)].update(energy=r["pool"], energy_n=1)
    rnd = lambda c: {k: (round(v, 1) if isinstance(v, float) else v) for k, v in c.items() if v}
    fights = []
    for k, f in enumerate(R["fights"]):
        ps = {a: rnd(c) for (q, a), c in sorted(pc.items()) if q == k}
        if ps: fights.append({"id": f["id"], "type": f["type"], "kind": f["kind"], "t0": f["t0"], "t1": f["t1"], "players": ps, "teams": {tm: rnd(tc[(k, tm)]) for tm in M.st.teams if tc.get((k, tm))}})
    who = {}
    for a in sorted(pl):
        w, n = kinds_of(m, a)
        who[a] = {"name": m.nm(a), "team": m.team(a), "role": m.roles[a], "wide": w, "narrow": n, "monk": a in monk,
                  "can_interrupt": any(X.intr_kind(F.sdata(b)) is not None for b in m.A[a].get("bar") or [] if b)}
    return {"players": who, "fights": fights, "left_out": rnd(left), "energy_read": bool(En.ok)}

