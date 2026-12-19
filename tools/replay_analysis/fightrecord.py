"""Fights as a record (round 12, PLAN 8 item 6; R-1213, R-1204, R-1197, R-1105, R-1110, R-1111). Stored on the match (`facts3.add`, key "fight_record"),
read by no play (R-496).

  away     a runner's true seconds away: each stretch in which a player is away running as the numbers read it (`Moments._running`: going back for the
           flag from his set-off, at the spawn, carrying, then his walk back from the cap until he is back in a fight with a team mate; not a man who holds
           the stand, R-1233; not once the split's own reading has him on a split or a defence). Count-3's fault was a run that lasts the life of the flag.
  wipes    every stretch in which nobody of a team is alive: its first second, the first second one is up again (the match's end if never).
  kinds    the kind of game each second (the third form, 18 December), first that applies: the Lord push (the told play's span, `lord_spans`); a
           wipe; a told collapse or a told split of several out, each only while its players fight apart from the rest of their team by
           `fight_by_step`; else "the flag game" where a runner (`away`) is in no fight (a carrier in the fight and a capper walking back into it are in
           the fight, R-1237), "both keeping eight" where none is. Any stretch of one kind under JOIN_S (R-1111) takes the kind before it, but for a
           wipe and the Lord push. A death in a wipe goes to the fight before it.
  fights   one fight a stretch of one kind; its main part over the seconds R-1110's largest linked group holding both teams stands; one split fight a split
           of several over the seconds its players stand with an enemy outside that group. Start, end, players (first, last, seconds), deaths, and the
           marks a report could cut at (runs, solo splits, falling back, base res), never cuts here.
Players are stored by role name under their team's tag. The reading was written down before it was run (r12-fight-record-scripts/READING.md) and not tuned after."""
import collections

import common
from common import JOIN_S

NOTE = ("R-1213's fights: kinds of game by the second (Lord push, a wipe, a collapse, a split of several, the flag game where a runner is in no fight, both keeping eight; "
        "a split or collapse only while its players fight apart; JOIN_S steadying on every change, R-1111), one fight a kind's stretch, one split fight a split of several, marks never cuts. Also `away`, every stretch a player is away running as the numbers read it (`Moments._running`), with what he "
        "was doing (going back, at the spawn, carrying, walking back) and how it ended; `wipes`, every stretch nobody of a team is alive. Read by no play (R-496).")


def lord_spans(plays, last):
    """The Lord push as told (plays `lord`, `jobs.lord_plays`; ENGINE_NOTES 25): [(t0, last)], or [] in a game with none. One play of both teams told as a row a
    team, so one span. It is the final play (R-1184) and nothing is told after it: it runs to the record's last second, past the told end (END_BACK_S before
    the match is over, or the Lord's death), or the seconds after that would be a fight of their own."""
    if plays is None: raise RuntimeError("STOPPED (R-460): the fight record needs the told plays, for the Lord push and the collapses")
    S = {int(p["t0"]) for p in plays if p["play"] == "lord"}
    if len(S) > 1: raise RuntimeError(f"STOPPED (R-460): one Lord push a game (R-1212), told from {sorted(S)}")
    return [(t0, last) for t0 in S]


def _name(M, a): return f"{M.m.tag[M.m.team(a)]} {M.m.roles[a]}"

def _stretches(flags):
    """[(t0, t1)] of the True seconds of a list, both ends counted."""
    out, s = [], None
    for t, v in enumerate(flags):
        if v and s is None: s = t
        if not v and s is not None: out.append((s, t - 1)); s = None
    if s is not None: out.append((s, len(flags) - 1))
    return out


def away(M, last):
    """Item 1: {team tag: [{"who", "t0", "t1", "parts": [[doing, t0, t1]], "how"}]}, every second a player is away running (`_running`)."""
    fl = M.flagger_seconds()
    walks, lives = M.walk_backs(), M.flag_lives()
    out = {}
    for tm in M.st.teams:
        rows = []
        for a in M.st.players[tm]:
            on = [bool(M._running(a, tm, t)) for t in range(last + 1)]
            for t0, t1 in _stretches(on):
                parts = []
                for u in range(t0, t1 + 1):
                    x = fl[tm].get(u, {}).get(a)
                    doing = x[0] if x is not None else "walking back"
                    if parts and parts[-1][0] == doing and parts[-1][2] == u - 1: parts[-1][2] = u
                    else: parts.append([doing, u, u])
                w = next((w for w in walks if w["who"] == a and w["t0"] <= t1 < w["t1"] + 1), None)
                if parts[-1][0] == "walking back" and w is not None: how = w["how"]
                elif parts[-1][0] == "carrying" and any(L["team"] == tm and L["how"] == "captured" and t1 - 1 <= L["end"] <= t1 + 2 for L in lives): how = "captured"
                elif t1 >= last: how = "match over"
                elif any(t0 <= td <= t1 + 1 for td in M.st.death_times.get(a, ())): how = "died"
                else: how = "flag down or lost"
                rows.append({"who": M.m.roles[a], "t0": t0, "t1": t1, "parts": parts, "how": how})
        out[M.m.tag[tm]] = sorted(rows, key=lambda r: (r["t0"], r["who"]))
    return out


def wipes(M, last):
    """Item 2: [{"team", "t0", "t1", "left", "at_end"}], every stretch in which no player of a team is alive."""
    out = []
    for tm in M.st.teams:
        ids = list(M.st.players[tm])
        down = [not any(M.AL[a][min(t, M.T)] for a in ids) for t in range(last + 1)]
        for t0, t1 in _stretches(down):
            out.append({"team": M.m.tag[tm], "t0": t0, "t1": t1 + 1 if t1 < last else last, "left": last - t0, "at_end": t1 >= last})
    return sorted(out, key=lambda w: w["t0"])



def _splits(M, last):
    """The splits of several as the record of decisions reads them (`decisions.record`): `M.attempts()` kind split, not left behind, `solo` None; from
    `start` to `M._split_end`, else the attempt's window; and the solo splits (`solo` "split") beside, for the marks."""
    several, solo = [], []
    for x in M.attempts():
        if x["kind"] != "split" or x.get("left_behind") or x.get("solo") == "other": continue
        tm = x["tm"]
        ids = [a for a in (next((a for a in M.st.players[tm] if M.m.roles[a] == y["role"]), None) for y in x["members"]) if a is not None]
        se = (getattr(M, "_split_end", None) or {}).get((tm, int(x["t_in"])))
        t0, t1 = max(0, int(x["start"])), min(int(se["end"]) if se is not None else int(x["t1"]), last)
        if t1 < t0: continue
        (several if x.get("solo") is None else solo).append({"tm": tm, "t0": t0, "t1": t1, "ids": set(ids)})
    return sorted(several, key=lambda s: (s["t0"], s["tm"])), sorted(solo, key=lambda s: (s["t0"], s["tm"]))


def _collapses(M, plays, last):
    """Every told collapse (plays `split`, side defender, call "collapse" or "full collapse"): its team, told span and the players it names."""
    out = []
    for p in plays or ():
        if p["play"] != "split" or p["side"] != "defender" or p.get("call") not in ("collapse", "full collapse"): continue
        ids = {a for a in M.st.players[p["tm"]] if M.m.roles[a] in set(p.get("who") or ())}
        out.append({"tm": p["tm"], "t0": max(0, int(p["t0"])), "t1": min(int(p["t1"]), last), "call": p["call"], "ids": ids})
    return sorted(out, key=lambda c: c["t0"])


def _fight_at(M, last):
    """{agent: [fight number or None for t in 0..last]} by `fight_by_step` (ENGINE_NOTES 76), a second between steps taking the step at or before it."""
    FB = M.fight_by_step()
    if FB is None: raise RuntimeError("STOPPED (R-460): the fight record needs `fight_by_step`, which needs the fights switch (common.FIGHT_BUILD)")
    step, out = FB["step"], {}
    for a in M.m.PL:
        f = [None] * (last + 1)
        for r in FB["players"].get(M.m.tag[M.m.team(a)], {}).get(M.m.roles[a], ()):
            for t in range(r[0], min(r[1] + step - 1, last) + 1): f[t] = r[2]
        out[a] = f
    return out


def _apart_span(M, FA, tm, ids, t0, t1):
    """The third form, rule 1: (first, last) second inside [t0, t1] at which the play's players fight apart from the rest of their team (one of them
    counted in a fight that holds nobody of the team outside the play, while somebody outside it is counted in a fight); None if never. A play with
    nobody of its team alive outside it at t0 (a full collapse of all the living) keeps its told span."""
    rest = [a for a in M.st.players[tm] if a not in ids]
    if not any(M.AL[a][min(t0, M.T)] for a in rest): return (t0, t1)
    on = []
    for t in range(t0, t1 + 1):
        rf = {FA[a][t] for a in rest if FA[a][t] is not None}
        if rf and any(FA[a][t] is not None and FA[a][t] not in rf for a in ids): on.append(t)
    return (on[0], on[-1]) if on else None


def kinds(M, plays, last, A, W, SP, lord=()):
    """Item 3, the kind of each second, the third form (18 December): [kind, instance] for t in 0..last. The open game as in the second form (the flag game
    where a runner, item 1, is in no fight by `fight_by_step`); a split of several or a collapse only while its players fight apart (`_apart_span`); every
    stretch of one kind under JOIN_S (R-1111) takes the kind before it, but for a wipe and the Lord push, which are cuts however short (R-1213)."""
    K = [None] * (last + 1)
    FA = _fight_at(M, last)
    run = [any(r["t0"] <= t <= r["t1"] and FA[a][t] is None for tm in M.st.teams for r in A[M.m.tag[tm]] for a in M.st.players[tm] if M.m.roles[a] == r["who"]) for t in range(last + 1)]
    for t in range(last + 1): K[t] = ["the flag game" if run[t] else "both keeping eight", 0]
    for i, s in enumerate(SP):                                # the latest split of several to leave names the kind while it is out
        sp = _apart_span(M, FA, s["tm"], s["ids"], s["t0"], s["t1"])
        s["apart"] = sp
        if sp is None: continue
        for t in range(sp[0], sp[1] + 1):
            if K[t][0] != "a split of several out" or SP[K[t][1]]["t0"] <= s["t0"]: K[t] = ["a split of several out", i]
    for j, c in enumerate(_collapses(M, plays, last)):
        sp = _apart_span(M, FA, c["tm"], c["ids"], c["t0"], c["t1"])
        if sp is None: continue
        for t in range(sp[0], sp[1] + 1):
            if K[t][0] == "a split of several out" and SP[K[t][1]]["t0"] > c["t0"]: break      # a split of several left since: that is the kind now
            K[t] = ["a collapse", j]
    for j, w in enumerate(W):
        for t in range(w["t0"], (last + 1) if w["at_end"] else w["t1"]): K[t] = ["a wipe", j]
    for j, (a, b) in enumerate(lord or ()):
        for t in range(max(0, int(a)), min(int(b), last) + 1): K[t] = ["the Lord push", j]
    OPEN, FIXED = ("the flag game", "both keeping eight"), ("a wipe", "the Lord push")
    segs = []
    for t in range(last + 1):
        if segs and segs[-1][0] == K[t]: segs[-1][2] = t
        else: segs.append([list(K[t]), t, t])
    for i, s in enumerate(segs):                              # R-1111 on every change of kind
        if s[0][0] in FIXED or s[2] - s[1] + 1 >= JOIN_S: continue
        nb = segs[i - 1] if i > 0 and segs[i - 1][0][0] not in FIXED else segs[i + 1] if i + 1 < len(segs) and segs[i + 1][0][0] not in FIXED else None
        if nb is not None: s[0] = list(nb[0])
    inst, prev, out = 0, None, []
    for s in segs:
        k = s[0]
        if k[0] in OPEN:
            if prev is None or prev[0] != k[0] or prev[1] != "open": inst += 1
            k = [k[0], "open"]
        if out and out[-1]["key"] == (k[0], k[1] if k[1] != "open" else inst): out[-1]["t1"] = s[2]
        else: out.append({"key": (k[0], k[1] if k[1] != "open" else inst), "kind": k[0], "t0": s[1], "t1": s[2]})
        prev = k
    return out


def record(M, plays, giving=None):
    """What goes on the match's record: {"note", "lord_push" ([] in a game with none), "away", "wipes", "kinds", "fights"}."""
    import parts2
    last = int(min(M.over, M.T))
    A, W = away(M, last), wipes(M, last)
    SP, SOLO = _splits(M, last)
    lord = lord_spans(plays, last)
    KS = kinds(M, plays, last, A, W, SP, lord)
    G = parts2.groups(M)
    at = collections.defaultdict(list)                          # second -> [set of agents], R-1110's linked groups
    for g, t0, t1 in G["runs"]:
        for t in range(t0, min(t1, last) + 1): at[t].append(frozenset(G["rosters"][g]))
    team = M.m.team
    both = lambda g: len({team(a) for a in g}) == 2
    main = {}
    for t in range(last + 1):
        gs = [g for g in at[t] if both(g)]
        if gs: main[t] = max(gs, key=lambda g: (len(g), sorted(g)))
    splitsec = {}                                               # split index -> {second: group}
    for i, s in enumerate(SP):
        for t in range(s["t0"], s["t1"] + 1):
            g = next((g for g in sorted(at[t], key=lambda g: -len(g)) if g is not main.get(t) and g != main.get(t) and both(g) and g & s["ids"]), None)
            if g is not None: splitsec.setdefault(i, {})[t] = g
    tag = lambda tm: M.m.tag[tm]
    def players(secs):
        p = {}
        for t, g in secs.items():
            for a in g:
                x = p.setdefault(a, [t, t, 0]); x[0], x[1], x[2] = min(x[0], t), max(x[1], t), x[2] + 1
        out = {tag(tm): {} for tm in M.st.teams}
        for a, (f, l, n) in sorted(p.items()): out[tag(team(a))][M.m.roles[a]] = [f, l, n]
        return out
    def numbers(secs):
        c = collections.Counter(tuple(sum(team(a) == tm for a in g) for tm in M.st.teams) for g in secs.values())
        return list(c.most_common(1)[0][0]) if c else None
    fights = []
    for k in KS:
        if k["kind"] == "a wipe": continue
        secs = {t: main[t] for t in range(k["t0"], k["t1"] + 1) if t in main}
        f = {"id": len(fights), "type": "main", "kind": k["kind"], "span": [k["t0"], k["t1"]], "t0": min(secs) if secs else None, "t1": max(secs) if secs else None,
             "in_reach": len(secs), "numbers": numbers(secs), "players": players(secs), "deaths": [], "_secs": secs}
        if k["kind"] == "a split of several out": f["split"] = k["key"][1]
        fights.append(f)
    for i, s in enumerate(SP):
        secs = splitsec.get(i, {})
        fights.append({"id": len(fights), "type": "split", "kind": "split fight", "split": i, "team": tag(s["tm"]), "split_players": sorted(M.m.roles[a] for a in s["ids"]),
                       "span": [s["t0"], s["t1"]], "t0": min(secs) if secs else None, "t1": max(secs) if secs else None, "in_reach": len(secs),
                       "numbers": numbers(secs), "players": players(secs), "deaths": [], "_secs": secs, "_ids": s["ids"]})
    loose = []
    for a, v in M.st.death_times.items():
        for td in v:
            if not 0 <= td <= last: continue
            t = int(td)
            g = next((g for u in range(t, max(-1, t - 4), -1) for g in at[u] if a in g), frozenset({a}))
            w = []
            if common.FIGHT_LEAVES:                             # the fight leaves switch (job F2, RACK v hdm 5:20): the fight whose group holds him as he dies, by the record's own seconds;
                # a split he was named on is asked only when no fight's group holds him then
                hit = next(((u, x) for u in range(t, max(-1, t - 4), -1) for x in at[u] if a in x), None)
                if hit is not None:
                    u, x = hit
                    w = [f for f in fights if f["type"] == "split" and f["_secs"].get(u) == x]
                    if not w and main.get(u) == x: w = [f for f in fights if f["type"] == "main" and f["span"][0] <= u <= f["span"][1]]
            w = w or [f for f in fights if f["type"] == "split" and f["span"][0] <= t <= f["span"][1] and (a in f["_ids"] or any(g == x for x in f["_secs"].values()) and g & f["_ids"])]
            w = w or [f for f in fights if f["type"] == "main" and f["span"][0] <= t <= f["span"][1]]
            w = w or sorted((f for f in fights if f["type"] == "main" and f["span"][1] < t and any(x["t0"] <= t < x["t1"] + 1 for x in W)), key=lambda f: -f["span"][1])[:1]      # the third form, rule 3: a death in a wipe goes to the fight before it
            row = [round(float(td), 1), _name(M, a)]
            if w: w[0]["deaths"].append(row)
            else: loose.append(row)
    res = M.st.res_marks(last)
    for f in fights:
        a, b = f["span"]
        f["deaths"].sort()
        f["marks"] = {"runs": [[tm, r["who"], r["t0"], r["t1"]] for tm, v in A.items() for r in v if r["t0"] <= b and r["t1"] >= a],
                      "solo_splits": [[tag(s["tm"]), sorted(M.m.roles[x] for x in s["ids"]), s["t0"], s["t1"]] for s in SOLO if s["t0"] <= b and s["t1"] >= a],
                      "falling_back": [[g.get("team"), g.get("t0"), g.get("t1")] for g in (giving or ()) if g.get("t0") is not None and a <= g["t0"] <= b],
                      "base_res": [u for u in res if a <= u <= b]}
        f.pop("_secs"); f.pop("_ids", None)
    fights.sort(key=lambda f: (f["span"][0], f["type"] != "main", f["id"]))
    return {"note": NOTE, "lord_push": [list(x) for x in lord], "away": A, "wipes": W,
            "kinds": [{"kind": k["kind"], "t0": k["t0"], "t1": k["t1"]} for k in KS], "fights": fights, "deaths_in_no_fight": sorted(loose)}
