"""Round 12, Job F: facts about the Guild Lords (R-1185, R-1212). Stored facts only: no play is added, moved or worded, and no play reads them (R-496).

1. On the ordinary plays (R-1185): the Lord damage and the Lord kill a play got, on that play.
     on_plays(M, plays)       puts `lord_got` on every play; None where its players put no damage on the enemy Guild Lord
   A hit is a play's when the hitter is one of its players and it runs at that second ("credited to the play whose players hit the Lord"). Its players: a split's,
   a base res's or a push on the flagger's own names; a numbers play's, the players of that fight (as a death is its result only if it is one of theirs); a main
   team's row, its team less the players of that split or its defence; the play for 28:00, the players it sent. A flag run, a boost, an opening, a team held in its
   base and the defenders of a split are no attack on a Lord, and get none. A hit under two plays is on both, marked `shared`, never to be added across plays.
   The last seconds belong to the play that won them: a hit under no play goes to the play of his that ended last, where his team was on that Lord as
   it ended, or within LORD_GAP_S after (hdm v One 25:18: 8 v 1, and on the Lord 3 s later), and has not been off him for longer than that since. A kill is the result of every play that holds the latest hit any play holds before it.
   Damage is gvg.report's (R-632); where the observer did not see it `damage` is None and `unseen` says so. Lord damage on no play stays on none (R-1212: "completely
   expected").

2. On a Lord push (R-1212): `push_facts(M, EX, t0, t1, attempts, pressure)`, for any start and end. Finding the push is not done here.
     sends       a list, one entry each time players of a team set out for the other base: who, when each set out, reached it, how far he got and how his
                 going ended; `there`, where everybody of both teams stood at its middle set-off (there, home, out, dead), and `at`, what both teams had then
     settled     how it ends up: whom each team sent, whom it kept, and who is neither
     start, end  the two readings of a send at the first and the last second
     focus       one figure a team: of its hits on the other team's ground, the share on the Lord and the pit NPCs, the rest being on players; the kill attempts
                 it began there beside it
     stops       each time a team on the Lord comes off him (R-1181), with what his reason is tested by: the pit NPCs alive, the energy of the monks with the
                 push off and on, the damage just taken, kill attempts begun, the pushers' deaths, the base res clock (which explains none)
     ended       the Lord kill or the end of the match, the Lord damage of the stretch, and each team's lead
   A player is sent from when he sets out (R-1187: Crew v cope, hold v RACK), so one who dies on the way, or runs out of time, was sent. Set out: his last second on
   his own ground or at the stand before he goes on into their base. One who leaves by the same door with them, no flag in hand, is of the send wherever he got to
   (hold v RACK's Water Ele), unless as many stopped short as went on (Men v Crew 26:22, out to the stand to fight); one who went out earlier on another errand is not.

Every event has the round's one shape: {t, team, who, on, skill, what, n}.

    python3 lordfacts.py <report id> [t0 t1]     the plays' Lord damage of one match; with a stretch, the facts of a push over it
"""
import collections, math, statistics
from common import JOIN_S, LORD_GAP_S, END_BACK_S, SPLIT_KINDS, backline_monk

DOORS = {"front door": "front", "front footies": "front", "back door": "back", "back footies": "back"}
NO_ATTACK = ("flag", "boost", "opening", "pinned", "flagger pushed")      # a run, a team in its gates, or a team held at home: nobody's attack on a Lord
TAKEN_BACK_S = 10          # a stop's "damage just taken" is counted over this long before the team comes off (and the same before it goes back on)
NEARER = 1000              # a player who never got into their base was on his way there when he ended nearer their Lord than his own, this much nearer than he set out


def clock(t): return f"{int(t) // 60}:{int(t) % 60:02d}"


def event(t, team, who, on, skill, what, n): return {"t": round(t, 1), "team": team, "who": who, "on": on, "skill": skill, "what": what, "n": n}


def lord_hits(M, tm):
    """[(second, agent, damage, skill id)]: team tm's damage on the enemy Guild Lord, gvg.report's record (R-632). A life steal is no Lord damage there."""
    return [(e[0], e[7], e[3], e[9]) for e in M.lord_record().events if e[2] == "d" and e[1] == 3 - tm and e[8] == tm and e[3]]


def lord_dead(M, tm):
    """When team tm's Guild Lord died, by the replay; None where he lived."""
    A = M.m.A
    return next((r[0] / 10 for r in M.m.o["ev"] if r[1] == "dt" and isinstance(r[2], int) and r[2] < len(A) and A[r[2]].get("npc") == "guild_lord" and A[r[2]].get("team") == tm), None)


# ---- 1. the ordinary plays

def play_ids(M, p, plays):
    """The agents whose hits on the enemy Lord are this play's, or None where the play is no attack."""
    m, tm = M.m, p["tm"]
    team = M.st.players[tm]
    named = lambda q: {a for a in M.st.players[q["tm"]] if m.roles[a] in set(q["who"])}
    if p["play"] in NO_ATTACK: return None
    if p["play"] in SPLIT_KINDS:
        if p["side"] == "defender": return None
        if p["side"] == "attacker": return named(p)
        other = "attacker" if p["side"] == "attacker's main team" else "defender"          # a main team's row: everybody but the players of that split, or of its defence
        away = set().union(*[named(q) for q in plays if q["play"] in SPLIT_KINDS and q["side"] == other and q["tm"] == tm and q["t0"] <= p["t1"] and p["t0"] <= q["t1"]] or [set()])
        return set(team) - away
    if p["play"] == "numbers":
        e = [e for e in getattr(M, "_numbers_told", None) or [] if int(e["last"]) == p.get("numbers_end") and e["start"] <= p["t1"] and bool(e.get("second")) == (p.get("fight") == "second")]
        if not e: raise ValueError(f"lordfacts: {m.tag[tm]}'s numbers play at {clock(p['t0'])} has no fight behind it")
        return set().union(*[set(x["all"]) for x in e]) & set(team)
    if p["play"] == "base res" and not p["who"]:
        return set().union(*[set(r["ids"]) for r in M.caught() if r["tm"] == tm and r["t"] - 20 == p["t0"]] or [set()])
    return named(p)


def on_plays(M, plays):
    """`lord_got` on every play (see the head of this file). Run after the last play is added. Returns, by team, its Lord damage in the match, how much is on a play and on none,
    and the kill: `kill_on_a_play` False says the Lord died with no hit on him in the LORD_GAP_S before (not seen, or the enemy gave up), or none a play holds (R-460)."""
    m, out = M.m, {}
    for p in plays: p["lord_got"] = None
    for tm in M.st.teams:
        H, dead = lord_hits(M, tm), lord_dead(M, 3 - tm)
        mine = [(p, ids) for p in plays if p["tm"] == tm for ids in [play_ids(M, p, plays)] if ids]
        got, late, start = collections.defaultdict(list), set(), None
        on = []                                                             # (second, the start of the stretch it is in)
        for i, (u, a, n, sk) in enumerate(H):
            start = u if start is None or u - on[-1][0] > LORD_GAP_S else start
            on.append((u, start))
        for i, (u, a, n, sk) in enumerate(H):
            P = [p for p, ids in mine if a in ids and p["t0"] <= u < p["t1"] + 1]
            if not P:                                                       # the last seconds: his play that ended last, if his team was on the Lord by then or within LORD_GAP_S of it, and has been since
                Q = [p for p, ids in mine if a in ids and p["t1"] + 1 <= u and on[i][1] <= p["t1"] + LORD_GAP_S]
                P = [p for p in Q if p["t1"] == max(q["t1"] for q in Q)]
                if P: late.add(i)
            for p in P: got[id(p)].append(i)
        holds = collections.Counter(i for v in got.values() for i in v)
        unseen = tm in M.lord_unseen()
        last = max((i for i in holds if dead is not None and H[i][0] <= dead + 1 and on[-1][1] <= H[i][0]), default=None) if on and dead is not None and dead - on[-1][0] <= LORD_GAP_S else None
        foe = f"{m.tag[3 - tm]}'s Guild Lord"
        name = lambda a: m.roles[a] if a in m.PL else None
        for p, ids in mine:
            I = got.get(id(p))
            if not I: continue
            by = collections.Counter()
            for i in I: by[name(H[i][1])] += H[i][2]
            kill = dead if last in I else None
            ev = [event(H[i][0], m.tag[tm], name(H[i][1]), foe, H[i][3], "Lord damage", round(H[i][2], 1)) for i in I]
            if kill is not None: ev.append(event(kill, m.tag[tm], None, foe, None, "Lord killed", None))
            p["lord_got"] = {"damage": None if unseen else round(sum(by.values())), "unseen": unseen, "by": {k: round(v) for k, v in by.most_common()}, "first": round(H[I[0]][0], 1), "last": round(H[I[-1]][0], 1),
                             "after_its_end": round(sum(H[i][2] for i in I if i in late)), "shared": round(sum(H[i][2] for i in I if holds[i] > 1)), "killed": None if kill is None else round(kill, 1), "events": ev}
        tot = sum(h[2] for h in H)
        held = sum(H[i][2] for i in holds)
        out[m.tag[tm]] = {"damage": None if unseen else round(tot), "on_a_play": None if unseen else round(held), "on_none": None if unseen else round(tot - held), "unseen": unseen,
                          "killed": None if dead is None else round(dead, 1), "kill_on_a_play": None if dead is None else last is not None}
    return out


# ---- 2. the facts of a Lord push

class _Ground:
    """Where each player stood by the second, for a stretch and as far before it as a player had already been out: H his own ground (pit, base, doors, footmen),
    S the stand and the greater stand, M the field, E the other team's pit, base or doors, F at their footmen, D dead."""
    def __init__(s, M): s.M, s.k = M, {}

    def __call__(s, a, t):
        if (a, t) not in s.k:
            M = s.M
            if not M.AL[a][t] or not M.P[a][t]: z = "D"
            else:
                k, sd = M.place_at(a, t)
                z = "S" if k in ("stand", "greater stand") else "M" if k == "field" or sd is None else "H" if sd == M.st.side.get(M.m.team(a)) else "F" if k.endswith("footies") else "E"
            s.k[(a, t)] = z
        return s.k[(a, t)]

    def door(s, a, t):
        """The door of his own he went out by: the last one he stood at by second t (a minute back at most)."""
        M, own = s.M, s.M.st.side.get(s.M.m.team(a))
        for u in range(t, max(t - 60, -1), -1):
            if not M.AL[a][u] or not M.P[a][u]: return None
            k, sd = M.place_at(a, u)
            if sd == own and k in DOORS: return DOORS[k]
        return None


def _goings(M, G, a, t0, t1):
    """Each going out of player a that is still on at t0 or begins by t1: {left, off, at, end, how, ids...}. `left` his last second on his own ground, `off` the second he set out
    for their base (his last at home or at the stand before it), `at` his first second in it (None: never), `end` and `how`: died, came back (home or to the stand), came out (into the field), or still on at t1."""
    s0 = t0
    while s0 > 0 and not all(G(a, u) == "H" for u in range(max(s0 - JOIN_S, 0), s0 + 1)): s0 -= 1
    out, i = [], s0
    while i <= t1:
        if G(a, i) in "DH": i += 1; continue
        b, j, home, away, how, inn = i, i, 0, 0, "still out", None
        while j <= t1:
            z = G(a, j)
            if z == "D": how = "died"; break
            if z == "E" and inn is None: inn = j
            home = home + 1 if z == "H" or (z == "S" and inn is not None) else 0      # back at the stand after being in their base: that going is over, the next is another
            if home >= JOIN_S: how = "came back"; j -= JOIN_S - 1; break
            away = 0 if z in "EF" or inn is None else away + 1
            if away > LORD_GAP_S: how = "came out"; j -= away - 1; break      # out of their base that long, in the field: that going is over too
            j += 1
        e = min(j, t1 + 1) - 1
        off = next((u for u in range(inn if inn is not None else e, b - 1, -1) if G(a, u) in "HS"), b - 1)
        if inn is not None and out and out[-1]["how"] == "came out" and off == b - 1: off = inn - 1      # from the field outside their base, where he had come out: he sets out as he goes back in
        g = {"a": a, "left": max(b - 1, 0), "off": max(off, 0), "at": inn, "end": max(e, b), "how": how, "in_s": sum(1 for u in range(b, e + 1) if G(a, u) == "E"), "died": [e + 1] if how == "died" else []}
        if out and b and G(a, b - 1) == "D" and out[-1]["how"] == "died":      # got up again where he fell, not at home: the same going, and he set out once
            q = out[-1]; q.update(at=q["at"] if q["at"] is not None else inn, end=g["end"], how=how, in_s=q["in_s"] + g["in_s"], died=q["died"] + g["died"])
        else: out.append(g)
        i = max(j, i) + 1
    return out


def sends(M, t0, t1, G=None):
    """The sends of both teams over the stretch, in time order (see the head of this file)."""
    st, m, hall = M.st, M.m, M.hall
    G, out = G or _Ground(M), []
    far = lambda a, t, tm: math.dist(M.P[a][t], hall.lord[st.side[tm]]) if M.P[a][t] else None
    for tm in st.teams:
        went, rest = [], []
        for a in st.players[tm]:
            for g in _goings(M, G, a, t0, t1):
                if g["how"] == "still out" and g["at"] is not None:            # he has come out again, to their door or past it, for JOIN_S or longer and is not yet home (R-654: ohno v Book, the 8 Monk); in is `Moments._end_place`'s "sent"
                    back = next((u for u in range(g["end"], g["left"], -1) if M._end_place(a, u, tm) == "sent"), None)
                    if back is not None and g["end"] - back >= JOIN_S: g["how"] = "came out"
                if g["end"] < t0: continue
                if g["at"] is not None:
                    if g["how"] not in ("came back", "came out") or g["in_s"] >= JOIN_S: went.append(dict(g, got="their base"))      # a step in and out again is no send
                    continue
                if g["how"] != "came back":
                    de, do, d0 = far(a, g["end"], 3 - tm), far(a, g["end"], tm), far(a, g["off"], 3 - tm)
                    if None not in (de, do, d0) and de < do and d0 - de >= NEARER: went.append(dict(g, got="on the way")); continue
                rest.append(g)
        went.sort(key=lambda g: g["off"])
        groups = []
        for g in went:
            if groups and g["off"] - groups[-1][-1]["off"] <= LORD_GAP_S: groups[-1].append(g)
            else: groups.append([g])
        for gr in groups:
            own = [g for g in gr if g["off"] - g["left"] <= LORD_GAP_S * 2 and G.door(g["a"], g["left"])]      # those who came from home
            doors = {G.door(g["a"], g["left"]) for g in own}
            with_them = []
            for g in rest:                                                  # who left home with them, by the same door and with no flag in hand, wherever he got to
                if g["a"] in {x["a"] for x in gr} or not own or not (min(x["left"] for x in own) - JOIN_S <= g["left"] <= max(x["left"] for x in own) + JOIN_S): continue
                if G.door(g["a"], g["left"]) not in doors or any(M.carrying(g["a"], u) for u in (g["left"], g["left"] + 1)): continue
                with_them.append(dict(g, off=g["left"], got="the stand" if any(G(g["a"], u) == "S" for u in range(g["left"] + 1, g["end"] + 1)) else "the field", with_them=True))
            if len(with_them) < len(own): gr = gr + [g for g in with_them if g["how"] != "came back"]      # where as many stopped short as went on, they went out to fight and some went on from there: those who stopped are no send
            gr.sort(key=lambda g: g["off"])
            mid = int(statistics.median(g["off"] for g in gr))
            out.append({"team": m.tag[tm], "tm": tm, "first": gr[0]["off"], "middle": mid, "last": gr[-1]["off"], "n": len({g["a"] for g in gr}),
                        "before": gr[0]["off"] < t0,                           # already out, or on their way, as the stretch begins
                        "who": [{"role": m.roles[g["a"]], "left_home": g["left"], "set_out": g["off"], "arrived": g["at"], "got_to": g["got"], "to": g["end"], "ended": g["how"], "died": g["died"]} for g in gr],
                        "there": standing(M, G, mid, sent={g["a"] for g in gr}), "at": had(M, mid)})
    return sorted(out, key=lambda s: (s["first"], s["tm"]))


def settled(M, G, S, t1):
    """How it ends up (R-1212: "who ends up defending vs pushing"): for each team, the players sent (their last going into the other base still on, or ended by
    their death, at t1), kept (at home, alive or where they died last), and neither."""
    m, out = M.m, {}
    for tm in M.st.teams:
        r = out[m.tag[tm]] = {"sent": [], "kept": [], "neither": []}
        for a in M.st.players[tm]:
            g = max((x for s in S if s["tm"] == tm for x in s["who"] if x["role"] == m.roles[a]), key=lambda x: x["set_out"], default=None)
            u = t1
            while u > 0 and G(a, u) == "D": u -= 1
            sent = g is not None and g["ended"] in ("still out", "died") and G(a, u) != "H"
            r["sent" if sent else "kept" if G(a, u) == "H" else "neither"].append(m.roles[a])
    return out


def standing(M, G, t, sent=()):
    """Where everybody of both teams is at second t: `sent` (the players of the send being read), in the other base, at home, out, dead."""
    t, out = int(t), {}
    for tm in M.st.teams:
        r = out[M.m.tag[tm]] = {"sent": [], "there": [], "home": [], "out": [], "dead": []}
        for a in M.st.players[tm]:
            z = G(a, t)
            r["sent" if a in sent else {"D": "dead", "H": "home", "E": "there"}.get(z, "out")].append(M.m.roles[a])
    return out


def had(M, t):
    """What both teams had at second t, each list in the order of `teams`: pit NPCs up in their own pit, death penalty and morale, players alive, Lord damage done."""
    st, m, t = M.st, M.m, int(t)
    pit = lambda tm: collections.Counter(v["kind"] for z, v in st.geo.npcs.items() if v["team"] == tm and v.get("pit") and v["kind"] != "guild_lord" and st.npc_dead.get(z, 1e9) > t)
    mo = {tm: [st.morale(a, t) for a in st.players[tm]] for tm in st.teams}
    dmg = [None if tm in M.lord_unseen() else round(M.lord_record().damage(3 - tm, None, t)) for tm in st.teams]
    return {"t": t, "teams": [m.tag[tm] for tm in st.teams], "pit_npcs": [sum(pit(tm).values()) for tm in st.teams], "pit_kinds": [dict(pit(tm)) for tm in st.teams],
            "morale": [sum(mo[tm]) for tm in st.teams], "death_penalty": [-sum(x for x in mo[tm] if x < 0) for tm in st.teams], "with_dp": [sum(1 for x in mo[tm] if x < 0) for tm in st.teams],
            "alive": [sum(1 for a in st.players[tm] if M.AL[a][t]) for tm in st.teams], "lord_damage": dmg, "lord_damage_lead": None if None in dmg else dmg[0] - dmg[1],
            "aggressiveness": [M.aggr(tm, t) for tm in st.teams], "res_in": st.next_res(t) - t}


def _hits(M, G, t0, t1):
    """{team: [(second, player, "L", "N" or the player hit)]}: the replay's hits by players standing on the other team's ground."""
    m, st = M.m, M.st
    pit = {z for z, v in st.geo.npcs.items() if v.get("pit")}
    out = {tm: [] for tm in st.teams}
    for r in m.o["ev"]:
        if r[1] != "dm" or r[2] not in m.PL or not isinstance(r[3], int) or not t0 <= r[0] / 10 <= t1 or r[3] >= len(m.A): continue
        a, x, tm = r[2], r[3], m.team(r[2])
        if m.A[x].get("team") == tm or (x in m.PL and m.team(x) == tm) or G(a, int(r[0] / 10)) not in "EF": continue
        what = x if x in m.PL else "L" if m.A[x].get("npc") == "guild_lord" else "N" if x in pit else None
        if what is not None: out[tm].append((r[0] / 10, a, what))
    return out


def _tries(M, G, tm, rows, t0, t1):
    """The kill attempts team tm began from t0 to t1 on a player standing on his own ground."""
    return [r for r in rows if r["tm"] == tm and t0 <= r["t"] <= t1 and not (r["kind"] == "pressure" and r.get("after_spike") is not None) and (G(r["id"], min(int(r["t"]), M.T)) == "H" or G(r["id"], max(int(r["t"]) - 1, 0)) == "H")]


def focus(M, G, H, tries, tm):
    """Lord damage against trying to kill, one figure: of the team's hits on the other team's ground, the share on the Lord and the pit NPCs (1 all Lord and
    NPCs, 0 all players); None with no hit there. Beside it the counts, and the kill attempts it began there."""
    c = collections.Counter("players" if isinstance(x, int) else {"L": "lord", "N": "pit"}[x] for _, _, x in H[tm])
    n = sum(c.values())
    return {"lord_share": round((c["lord"] + c["pit"]) / n, 2) if n else None, "hits_lord": c["lord"], "hits_pit_npcs": c["pit"], "hits_players": c["players"],
            "kill_attempts": len(tries), "kills": sum(1 for r in tries if r["killed"])}


def stops(M, G, tm, t0, t1, rows):
    """Each time team tm comes off the enemy Lord inside the stretch (R-1181): JOIN_S or longer with no hit on him, after being on him. `on` None: it never went back."""
    import jobs
    m, st = M.m, M.st
    E, taken = m.energy(), jobs._dmg_on(M)
    L = sorted((u, a) for u, a, _ in M.lord_hits.get(3 - tm, ()) if t0 <= u <= t1)
    dead, out = lord_dead(M, 3 - tm), []
    there = lambda t: [a for a in st.players[tm] if G(a, min(int(t), M.T)) in "EF"]
    def monks(ids, t):
        r = []
        for a in ids:
            if not backline_monk(m, a) or not M.AL[a][min(int(t), M.T)]: continue
            e = E.pool_at(a, t) if E.ok else None                            # the pool shared by his weapon sets (R-1050); None where it is not read, its range beside it
            r.append({"who": m.roles[a], "energy": None if e is None else e["pool"], "lo": None if e is None else e["lo"], "hi": None if e is None else e["hi"]})
        return r
    low = lambda r: min((x["energy"] for x in r), default=None) if r and all(x["energy"] is not None for x in r) else None
    hurt = lambda ids, t: round(sum(n for a in ids for u, n, *_ in taken.get(a, ()) if t - TAKEN_BACK_S < u <= t))
    gaps = [(x[0], y[0]) for x, y in zip(L, L[1:]) if y[0] - x[0] >= JOIN_S]
    if L and dead is None and t1 - L[-1][0] >= JOIN_S: gaps.append((L[-1][0], None))
    for off, on in gaps:
        e = on if on is not None else t1
        ids = there(off)                                                    # the pushers: everybody of the team on their ground as it comes off
        M0, M1 = monks(ids, off), None if on is None else monks(ids, on)      # the same monks both times: the pushing ones only
        T_ = _tries(M, G, tm, rows, off, e)
        out.append({"team": m.tag[tm], "off": round(off, 1), "on": None if on is None else round(on, 1), "s": round(e - off, 1), "pushers": [m.roles[a] for a in ids],
                    "pushers_on": None if on is None else [m.roles[a] for a in there(on)], "left_their_ground": sum(1 for a in ids if M.AL[a][min(int(e), M.T)] and any(G(a, u) not in "EFD" for u in range(int(off), int(e) + 1))),
                    "pit_npcs": had(M, off)["pit_npcs"][list(st.teams).index(3 - tm)],
                    "monks_off": M0, "monks_on": M1, "low_off": low(M0), "low_on": None if M1 is None else low(M1),
                    "taken_before_off": hurt(ids, off), "taken_before_on": None if on is None else hurt(ids, on), "taken_from_s": TAKEN_BACK_S,
                    "kill_attempts": [event(r["t"], m.tag[tm], (r.get("attackers") or [None])[0], r["target"], None, "kill" if r["killed"] else "kill attempt", r.get("dmg")) for r in T_],
                    "all_died": bool(ids) and all(any(off <= d <= off + JOIN_S for d in st.death_times.get(a, [])) for a in ids),      # no coming off: they were killed there
                    "pushers_died": [event(d, m.tag[tm], m.roles[a], None, None, "died", None) for d, a in sorted((d, a) for a in ids for d in st.death_times.get(a, []) if off - TAKEN_BACK_S <= d <= e)],
                    "res_in": round(st.next_res(off) - off, 1)})
    return out


def push_facts(M, EX, t0, t1, attempts=None, pressure=None):
    """The facts of a Lord push from t0 to t1 (see the head of this file). `attempts` and `pressure` are moments' own lists; built once from EX where they are not given."""
    if attempts is None:
        import jobstretch
        attempts, pressure = jobstretch._lists(M, EX)
    m, st = M.m, M.st
    t0, t1 = max(int(t0), 0), min(int(t1), int(M.over), M.T)
    if t1 <= t0: raise ValueError(f"lordfacts: a Lord push from {clock(t0)} to {clock(t1)} has no length")
    G, rows = _Ground(M), list(attempts) + list(pressure or [])
    H = _hits(M, G, t0, t1 + 1)
    S = sends(M, t0, t1, G)
    A, B = had(M, t0), had(M, t1)
    dead = {tm: d for tm in st.teams for d in [lord_dead(M, tm)] if d is not None and t0 <= d <= t1 + 2}
    got = [None if tm in M.lord_unseen() else round(M.lord_record().damage(3 - tm, t0, max([t1] + [d + 1 for d in dead.values()]))) for tm in st.teams]
    return {"t0": t0, "t1": t1, "teams": [m.tag[tm] for tm in st.teams], "sends": S, "settled": settled(M, G, S, max(t1 - 1, t0)),
            "start": {"there": standing(M, G, t0), "at": A}, "end": {"there": standing(M, G, max(t1 - 1, t0)), "at": B},
            "focus": {m.tag[tm]: focus(M, G, H, _tries(M, G, tm, rows, t0, t1), tm) for tm in st.teams},
            "stops": sorted((x for tm in st.teams for x in stops(M, G, tm, t0, t1, rows)), key=lambda x: x["off"]),
            "ended": {"t": round(min(dead.values()), 1) if dead else t1, "how": "Lord killed" if dead else "the match ran to its end" if t1 >= int(M.over) - END_BACK_S - 1 else "the stretch ended", "lord_killed": [m.tag[tm] for tm in dead],
                      "lord_damage_in_it": got, "deaths": [sum(1 for a in st.players[tm] for d in st.death_times.get(a, []) if t0 <= d <= t1 and d < M.over) for tm in st.teams]}}


if __name__ == "__main__":
    import json, sys
    from replaylib import Match
    from state import GameState
    from scoreboard import Scoreboard
    import moments, execution
    rid = sys.argv[1]
    if len(sys.argv) > 3:
        M = moments.Moments(*(lambda st: (st, Scoreboard(st)))(GameState(Match.from_branch(rid))))
        sec = lambda x: int(x.split(":")[0]) * 60 + int(x.split(":")[1]) if ":" in x else int(x)
        print(json.dumps(push_facts(M, execution.Exec(M, rid), sec(sys.argv[2]), sec(sys.argv[3])), ensure_ascii=False, indent=1))
    else:
        import jobs
        M = moments.Moments(*(lambda st: (st, Scoreboard(st)))(GameState(Match.from_branch(rid))))
        P = jobs.plays(M); print("the match:", on_plays(M, P))
        for p in P:
            g = p["lord_got"]
            if g: print(clock(p["t0"]), clock(p["t1"]), p["team"], p["play"], p["side"], {k: v for k, v in g.items() if k != "events"}, len(g["events"]), "events")
