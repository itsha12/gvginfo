"""Chains along the flag lead (R-1069, round 4's piece 8; R-205's chain with its three minutes dropped), read on holds of the stand
(Fable Analysis 26, fa26-chains.md Part 2).

Facts only (R-496): no play is added or moved, nothing is worded, and nothing reads these chains yet; the joiner
attaches the `state_moments` at each link. Agents are agent numbers, teams are 1 and 2, seconds are match seconds;
nothing is read past `Moments.over`, and a death before the match clock is no death.

Level is read on how long each team holds the stand, one exchange against the last, not on a second of the lead: the
tally (R-408) counts the stand as a flag and crosses level at every cap of a trading game, and the scoreboard's seconds
read the next exchange only (Fable Analysis 26). It is hindsight: a hold's length is known when it ends, and a chain is a
stored record read back from an end (R-1069), not a call made at the second.

  holds(M) -> [hold]     every hold of the stand before `over`: {"start", "tm", "length", "end", "behind"}. A hold runs from a team's cap
                         to the other team's next cap (caps running by one team are one hold); the last runs to `over`. `behind`
                         (from the second hold on): the team whose hold was the shorter of this one and the one before, where the two
                         differ by more than RESET_S; None where they do not (level); hold 0 has no state ("behind" absent there,
                         stored as None with "first": True).
  chains(M) -> [chain]   one chain an end, in time order:
    end        {"kind": "boost", "t", "tm"}: a morale boost that landed for team tm (`Moments._boosts`); or
               {"kind": "behind", "t", "tm", "from", "to"}: a stretch behind, every run of holds in a row with team tm behind;
               t = from = the first hold's start, to = the start of the next hold after the run (or `over`).
    reset      read back over the holds from the end: the start of the last hold in which the team behind at the end (for
               a boost, the other team) is not behind, with eight alive on each side at that second (R-205's reset; no
               time limit, R-1069): {"t", "hold" (its index), "lead" (team 1's `lead_value` there, in flags), "flag_lead_s"
               (the scoreboard's flag lead of team 1 there, in seconds), "from_start"}; t = 0 with "from_start": True where
               there is none. For a boost, the hold the boost lands in is cut at the boost (its length to that second).
    holds      the indices of the holds from the reset's hold to the end's.
    to         the end's second (a stretch behind: its `to`).
    continues  the index of the latest earlier chain read back to the same reset and ending no later, or None: its links are not stored
               again, only those after its `to` (the day review of 7 December: nine boosts carried the same nine links). The whole
               story of a chain is its links with those of the chains it continues.
    links      every event from the reset (its own cap included) up to the end (a stretch behind: up to its `to`) that
               moved the lead by PART_RUN_GAIN or more, in time order. Each {"t", "tm" (whose event), "kind", "size" (the
               change in tm's own lead, in flags: + gained, - lost), "who" (agent number or None), "detail"}:
                 cap             a capture (`GameState.caps`); size = tm's lead with the cap landed less just before it;
                                 detail "held_s": how long the other team had held the stand when it was capped over (its
                                 boost clock, from the start of its hold), None on a free stand.
                 next flag late  from a team's cap to its next pick-up; late seconds = the wait beyond SET_OFF_S (cap to set-off
                                 less 10 s, not under 0; R-1057's figure is the set-off's alone) + `walk_lost_s` (Fable Analysis 26,
                                 fa26-round4.md); where there is no set-off or no walk from it, as first built: cap to pick-up less
                                 the free walk from stand to spawn (RUN_SPEED, the walk `_trip` takes), less SET_OFF_S (`sized_on`
                                 says which). detail also: "late_s", "own_stand_s" (seconds of the span with the team's own stand
                                 held), "boosts" (its boosts landed in the span), no cut-off on either. A team holding its own stand
                                 through its own boost needs no next flag until the stand is lost: no link while it holds, and the wait
                                 counted from the loss, not the cap ("needed_from"; the day review of 7 December, Part C 4). t = the
                                 pick-up; size = minus that over the hall's
                                 run time, at most 1 (while nobody brings it, the team's next flag stands at 0 in its tally).
                                 detail: "cap", "set_off" (None where the runner was at the spawn already), "pickup",
                                 "wait_s" (cap to set-off), "walk_lost_s" (set-off to pick-up beyond the free walk from where
                                 he set off), "deaths": [[second, agent]] of the team from that flag's previous pick-up to
                                 this pick-up.
                 runner died     a death (`GameState.death_times`) of the player carrying the team's flag or going back for
                                 it or waiting at the spawn for it (`Moments._flagger` the second before); size = tm's lead
                                 SPLIT_STEP after less the second before.
                 held in hand    a flag captured after HOLD_S or more held in the stand area while the stand was not its own
                                 team's (`flags_record` held_s, counted only over the seconds the other team held the stand:
                                 a backup flag waiting at a stand its own team holds is a full flag up, R-402, and no loss);
                                 t = when the hold began; size = minus those seconds / run time.
                 returned        a flag life ended by going back to its spawn (`flag_lives`, how = returned); size = tm's
                                 lead SPLIT_STEP after less the second before.
    not_read   why the chain could not be read (no labelled hall: the lead is None), else None (R-460).

  count(rids)  chains a match by kind of end, links a chain, the longest, chains from the start, overlapping stretches behind; and the kinds.
Command line: `flagchain.py <rid> [m:ss ...]` (the chains, or those whose end lies within 20 s of each time), `flagchain.py holds <rid>`,
`flagchain.py count <rid> ...`.
"""
import json
import sys

from common import PART_RUN_GAIN, HOLD_S, RUN_SPEED, CARRY_SPEED

RESET_S = 10          # R-205: "within 10 s", in the unit of a hold of the stand (Fable Analysis 26): no new number
SET_OFF_S = 10        # R-1069: a set-off later than 10 s after a cap


def _trip(M):
    """The hall's run time per team in seconds: spawn to stand walked carrying (CARRY_SPEED) and stand to spawn walked free (RUN_SPEED), the
    walks `Moments._lead_values` takes; and the free walk back alone. None without a labelled hall."""
    hall = M.hall
    if hall is None: return None
    out, free = {}, {}
    for tm in M.st.teams:
        sp = M.spawn.get(tm)
        if not sp: return None
        a, b = hall.walk(sp, hall.stand), hall.walk(hall.stand, sp)
        if not a or not b: return None
        out[tm] = b / RUN_SPEED + a / CARRY_SPEED
        free[tm] = b / RUN_SPEED
    M.__dict__["_flagchain_free"] = free
    return out


def holds(M):
    """Every hold of the stand before `over` (see the module's words). Cached on M."""
    if M.__dict__.get("_flagchain_holds") is not None: return M._flagchain_holds
    over = M.over
    caps = [(c, h) for c, h in M.st.caps if 0 <= c < over and h in M.st.teams]
    H = []
    for c, h in caps:
        if H and H[-1]["tm"] == h: continue                                 # caps running by one team are one hold
        H.append({"start": round(c, 1), "tm": h})
    for i, x in enumerate(H):
        x["end"] = round(H[i + 1]["start"] if i + 1 < len(H) else over, 1)
        x["length"] = round(x["end"] - x["start"], 1)
    for i, x in enumerate(H):
        x["behind"] = _behind(H[i - 1], x["length"], x) if i else None
        if not i: x["first"] = True
    M.__dict__["_flagchain_holds"] = H
    return H


def _behind(prev, length, cur):
    """The team behind during hold `cur` (its length given, to allow a hold cut at the end being read), beside the hold before it."""
    if abs(length - prev["length"]) <= RESET_S: return None
    return cur["tm"] if length < prev["length"] else prev["tm"]


def _stand_owner_at(M, t):
    return M.st.stand_owner(t)[0]


def _events(M, trip):
    """Every event of the five kinds before `over`, each with its size; sorted by second."""
    from common import SPLIT_STEP as S
    st, m, over = M.st, M.m, M.over
    H = holds(M)
    lv = lambda tm, t, cap=False: M.lead_value(tm, max(t, 0), cap)
    diff = lambda tm, t: (None if lv(tm, int(t) + S) is None or lv(tm, int(t) - 1) is None else round(lv(tm, int(t) + S) - lv(tm, int(t) - 1), 2))
    out = []
    for c, h in st.caps:                                                   # captures, with the other team's boost clock
        if not (0 <= c < over) or h not in st.teams: continue
        a, b = lv(h, int(c), True), lv(h, int(c) - 1)
        on = next((x for x in reversed(H) if x["start"] < c - 1e-6), None)     # the hold the stand was in just before this cap
        held = round(c - on["start"], 1) if on is not None and on["tm"] != h else None
        out.append({"t": round(c, 1), "tm": h, "kind": "cap", "size": None if a is None or b is None else round(a - b, 2), "who": None, "detail": {"held_s": held}})
    import jobs                                                            # the next flag late
    rows = jobs._flag_rows(M)
    free = M._flagchain_free
    lives = sorted((L for L in M.flag_lives() if L["end"] is not None), key=lambda L: L["end"])
    capped = {tm: sorted(L["end"] for L in lives if L["team"] == tm and L["how"] == "captured" and 0 <= L["end"] < over) for tm in st.teams}
    picks = {tm: sorted({f.get("pick", f["s0"]) for f in rows if f["tm"] == tm}) for tm in st.teams}
    for f in rows:
        tm, pick = f["tm"], f.get("pick", f["s0"])
        if pick is None or not (0 <= pick < over): continue
        prev = max((c for c in capped[tm] if c <= pick), default=None)
        if prev is None or any(prev < L["start"] < pick - 3 for L in M.flag_lives() if L["team"] == tm): continue      # the cap just before this flag's own life
        lost = next((u for u in range(int(prev) + 1, int(pick)) if _stand_owner_at(M, u + 0.5) != tm), None)    # the first second its own stand is not held
        held_to = pick if lost is None else lost
        need = held_to if any(h == tm and prev <= u < held_to for u, h in M._boosts()) else prev   # a team holding the stand through its own boost has
        if need >= pick: continue                                          # no need of a next flag until the stand is lost (the day review, Part C 4): no link
        off = f.get("off")                                                 # while it holds, and a later one counted from the loss
        if off is None and f["s0"] < pick: off = f["s0"]                    # the row's s0: the second he went for it, else the pick-up (jobs._flag_rows)
        who = next((a for a in st.players[tm] if m.roles[a] == f["runner"]), None)
        walk_lost = None
        if off is not None and who is not None:
            w = _walk_from(M, who, tm, off)
            if w is not None: walk_lost = round(pick - off - w / RUN_SPEED, 1)
        if off is not None and walk_lost is not None:                      # Fable Analysis 26 (fa26-round4.md, mend 5): the 10 s is R-1057's figure for the set-off,
            late, sized = max(off - need - SET_OFF_S, 0) + max(walk_lost, 0), "wait and walk"     # so it comes off the wait only
        else:                                                              # no set-off or no walk from it (he was at the spawn already): the whole span, as first built
            late, sized = pick - need - free[tm] - SET_OFF_S, "cap to pick-up"
        if late <= 0: continue
        p0 = max((p for p in picks[tm] if p < pick), default=0)
        deaths = sorted([round(td, 1), a] for a in st.players[tm] for td in st.death_times.get(a, ()) if 0 <= td < over and p0 <= td <= pick)
        own = sum(1 for u in range(int(prev), int(pick)) if _stand_owner_at(M, u + 0.5) == tm)      # seconds of the span with its own stand held (no cut-off)
        boosts = [round(u, 1) for u, h in M._boosts() if h == tm and prev <= u <= pick]            # its boosts landed in the span (no cut-off)
        out.append({"t": round(pick, 1), "tm": tm, "kind": "next flag late", "size": round(-min(late / trip[tm], 1), 2), "who": who,
                    "detail": {"cap": round(prev, 1), "set_off": None if off is None else round(off, 1), "pickup": round(pick, 1),
                               "wait_s": None if off is None else round(off - prev, 1), "walk_lost_s": walk_lost, "late_s": round(late, 1),
                               "sized_on": sized, "own_stand_s": own, "boosts": boosts, "needed_from": round(need, 1), "deaths": deaths}})
    for a, ts in st.death_times.items():                                    # the runner's deaths
        tm = m.team(a)
        if tm not in st.teams: continue
        for t in ts:
            if not (0 <= t < over): continue
            u = max(int(t) - 1, 0)
            how = M._flagger(a, tm, u)
            if how is None: continue
            out.append({"t": round(t, 1), "tm": tm, "kind": "runner died", "size": diff(tm, t), "who": a, "detail": {"was": how}})
    for f in M.flags_record():                                             # flags held in hand at a stand not their own team's
        if f["how"] != "captured" or not f["held_s"] or f["end"] is None or not (0 <= f["end"] < over): continue
        t0 = f["end"] - f["held_s"]
        n = sum(1 for u in range(int(t0), int(f["end"])) if _stand_owner_at(M, u + 0.5) != f["tm"])
        if n < HOLD_S: continue
        out.append({"t": round(t0, 1), "tm": f["tm"], "kind": "held in hand", "size": round(-min(n / trip[f["tm"]], 1), 2),
                    "who": next((a for a in st.players[f["tm"]] if m.roles[a] == f["capper"]), None),
                    "detail": {"held_s": round(f["held_s"], 1), "not_own_stand_s": n, "cap": round(f["end"], 1)}})
    for L in M.flag_lives():                                                # flags returned
        if L["how"] != "returned" or L["end"] is None or not (0 <= L["end"] < over): continue
        out.append({"t": round(L["end"], 1), "tm": L["team"], "kind": "returned", "size": diff(L["team"], L["end"]), "who": None, "detail": {}})
    out.sort(key=lambda e: (e["t"], e["kind"]))
    return out


def _walk_from(M, a, tm, t):
    """The walked distance from where player a stood at second t to his team's flag spawn (the hall's own walk, as `run_starts` measures a
    runner's way to his spawn); None without a position."""
    u = min(max(int(t), 0), M.T)
    if not M.AL[a][u] or not M.P[a][u]: return None
    w = M.hall.to(M.spawn[tm]).get(M.hall.snap(M.P[a][u]))
    return None if w is None or w >= 1e8 else w


def _ends(M):
    """The ends: every boost before over, and every stretch behind (a run of holds in a row with the same team behind)."""
    over, out = M.over, []
    for u, h in M._boosts():
        if 0 <= u < over: out.append({"kind": "boost", "t": round(u, 1), "tm": h})
    H = holds(M)
    i = 0
    while i < len(H):
        b = H[i]["behind"]
        if b is None: i += 1; continue
        j = i
        while j + 1 < len(H) and H[j + 1]["behind"] == b: j += 1
        to = H[j + 1]["start"] if j + 1 < len(H) else round(over, 1)
        out.append({"kind": "behind", "t": H[i]["start"], "tm": b, "from": H[i]["start"], "to": to, "holds": [i, j]})
        i = j + 1
    out.sort(key=lambda e: (e["t"], e["kind"], e["tm"]))
    return out


def _reset(M, e):
    """Back over the holds from the end: the start of the last hold in which the team behind at the end is not behind, with eight alive on
    each side at that second; else the start of the match."""
    st, m, H = M.st, M.m, holds(M)
    if e["kind"] == "boost":
        loser = 3 - e["tm"]
        k = max((i for i, x in enumerate(H) if x["start"] <= e["t"]), default=None)
        states = {}
        if k is not None:
            cut = round(e["t"] - H[k]["start"], 1)                             # the hold the boost lands in, cut at the boost
            states[k] = _behind(H[k - 1], cut, H[k]) if k else None
        cand = range(k, -1, -1) if k is not None else ()
    else:
        loser = e["tm"]
        states = {}
        cand = range(e["holds"][0] - 1, -1, -1)
    for i in cand:
        b = states.get(i, H[i]["behind"])
        if b == loser: continue
        t = int(H[i]["start"])
        if not all(sum(1 for a in st.players[tm] if M.AL[a][t]) == 8 for tm in st.teams): continue
        return {"t": H[i]["start"], "hold": i, "lead": M.lead_value(1, t), "flag_lead_s": M.sb.at(t)[m.tag[1]]["flag_lead"], "from_start": False}
    return {"t": 0, "hold": None, "lead": M.lead_value(1, 0), "flag_lead_s": None, "from_start": True}


def chains(M):
    """One chain an end (see the module's words)."""
    if M.__dict__.get("_flagchain") is not None: return M._flagchain
    trip = _trip(M)
    if trip is None or M.lead_value(1, 0) is None:
        out = [{"end": None, "reset": None, "holds": [], "links": [], "continues": None, "to": None, "not_read": "no labelled hall or spawn: the flag lead cannot be read"}]
        M.__dict__["_flagchain"] = out
        return out
    ev = _events(M, trip)
    H = holds(M)
    out = []
    for e in _ends(M):
        r = _reset(M, e)
        to = e["to"] if e["kind"] == "behind" else e["t"]
        links = [x for x in ev if r["t"] - 1e-6 <= x["t"] <= to and x["size"] is not None and abs(x["size"]) >= PART_RUN_GAIN]
        j = max((i for i, c in enumerate(out) if c["reset"]["t"] == r["t"] and c["to"] <= to), default=None)    # an earlier chain from the same reset: its
        if j is not None: links = [x for x in links if x["t"] > out[j]["to"]]                                     # links are not stored again (the day review)
        last = max((i for i, x in enumerate(H) if x["start"] <= to), default=None)
        hs = list(range(r["hold"] if r["hold"] is not None else 0, last + 1)) if last is not None else []
        out.append({"end": e, "reset": r, "holds": hs, "links": links, "continues": j, "to": to, "not_read": None})
    M.__dict__["_flagchain"] = out
    return out


# ---- command line

def _load(rid):
    from replaylib import Match
    from state import GameState
    from scoreboard import Scoreboard
    import common, moments
    rid = next((r for r in common.replay_ids() if r.startswith(rid)), rid)
    st = GameState(Match.from_branch(rid))
    return moments.Moments(st, Scoreboard(st))


def _clock(s):
    mm, ss = s.split(":"); return int(mm) * 60 + int(ss)


def _mmss(t): return None if t is None else f"{int(t) // 60}:{int(t) % 60:02d}"


def _show(M, ch):
    m = M.m
    role = lambda a: None if a is None else f"{m.tag[m.team(a)]} {m.roles[a]}"
    e, r = ch["end"], ch["reset"]
    print(f"END {e['kind']} {m.tag[e['tm']]} at {_mmss(e['t'])}" + (f" (to {_mmss(e['to'])})" if e["kind"] == "behind" else "")
          + f"  reset {_mmss(r['t'])}{' (from the start)' if r['from_start'] else ''} flag_lead {r['flag_lead_s']} s, lead {r['lead']}")
    for x in ch["links"]:
        d = dict(x["detail"])
        if "deaths" in d: d["deaths"] = [[_mmss(t), role(a)] for t, a in d["deaths"]]
        print(f"   {_mmss(x['t'])}  {m.tag[x['tm']]:6} {x['kind']:14} {x['size']:+.2f}  {role(x['who']) or ''}  {json.dumps(d, ensure_ascii=False)}")


def count(rids):
    import collections
    per, kinds, longest, ends, start, overlap = [], collections.Counter(), (0, None, None), collections.Counter(), 0, []
    for rid in rids:
        M = _load(rid); cs = [c for c in chains(M) if c["not_read"] is None]
        per.append((rid[:8], len(cs), [len(c["links"]) for c in cs], collections.Counter(c["end"]["kind"] for c in cs)))
        st = [c["end"] for c in cs if c["end"]["kind"] == "behind"]
        overlap += [(rid[:8], _mmss(a["from"]), _mmss(b["from"])) for i, a in enumerate(st) for b in st[i + 1:] if a["from"] < b["to"] and b["from"] < a["to"]]
        for c in cs:
            kinds.update(x["kind"] for x in c["links"]); ends[c["end"]["kind"]] += 1; start += c["reset"]["from_start"]
            if len(c["links"]) > longest[0]: longest = (len(c["links"]), rid[:8], c["end"]["kind"], _mmss(c["end"]["t"]))
    for rid, n, ls, k in per: print(f"{rid}: {n} chains ({dict(k)}), links {ls}")
    nl = [k for _r, _n, ls, _k in per for k in ls]
    print(f"chains a match {sum(n for _r, n, _l, _k in per) / max(len(per), 1):.1f} ({dict(ends)}); links a chain {sum(nl) / max(len(nl), 1):.1f}; "
          f"none {sum(1 for k in nl if not k)}; longest {longest}; from the start {start}; overlapping stretches behind {overlap}")
    print(dict(kinds))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "count": count(sys.argv[2:]); sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "holds":
        M = _load(sys.argv[2])
        for i, x in enumerate(holds(M)): print(i, _mmss(x["start"]), M.m.tag[x["tm"]], x["length"], "behind:", None if x["behind"] is None else M.m.tag[x["behind"]])
        sys.exit()
    M = _load(sys.argv[1]); ts = [_clock(s) for s in sys.argv[2:]]
    for ch in chains(M):
        if ch["not_read"]: print(ch["not_read"]); continue
        if not ts or any(abs(ch["end"]["t"] - t) <= 20 for t in ts): _show(M, ch)
