"""Round 12, job I (R-1207, R-553, R-1095): a flag in hand, a cap nobody answers, and both flags up with nobody capping. Each is a stretch of the match
with its start, its end, its team, its carrier and where the flag is, cut wherever the reason it is not going on changes (batch read 26 section 6). Facts only: whether
the choice was right is a hypothesis's to test (R-1207). Stored, judged by nothing and read by no play (R-496).

One shape, round 12's: t (our second), team, who (agent number or None), on, skill (None here), what, n (how long it lasts, s); and of this job's own:
end (the last second), where (the place its flag is most of it, from that team's side), stand ("own", "theirs" or "nobody": who has it, most of it),
why (the reason, one for the whole row), secs ({"held" | "waits" | "in the fight" | "not told": s}) and whys ({reason: s}), by (the enemies who hold him up, where the
reading names them), whole ([start, end] of the stretch the row was cut from: rows with the same `whole`, team and `what` are one stretch, and its seconds by reason
are theirs added up). No word is told for a stretch: a runner pushed for 45 s who then waits 15 s at the stand is two rows (NwAy v Men 1:57 to 2:57). A row may be of any length.

What a reason says (the key of `secs`):
  held          enemies stop him or his team
  waits         the flag could go on, or has nowhere further to go, and his team keeps it
  in the fight  he is in his team's fight with the enemy between him and the stand: a flag brought into a fight (R-1085)
  not told      none of these is shown
and for a cap nobody answers a fifth, "could not" (R-1014's three tests: his runner dead, no flag at home, too far before their boost).

A carrier at one second (`second`), by the readings the engine already has, the first that is true:
  waits   at the stand: in position to cap, within STAND_R of it (R-486, as `jobs.flag_plays` reads it), so the cap is his to make; or his team has the stand and can only
          wait for their cap (R-482). He has got there through whoever stands about it: One v ohno 0:32 to 0:52, on which he said One should cap (R-1095, R-1096)
  held    a push on him as his team's flagger (`Moments.flag_pushes`, R-371, R-573)
  held    his team held at home with the flag (`Moments.held_at`, R-576), or held in its base (`jobs.pinned`, R-434) with him on its own ground
  waits   his team has the stand and he is at it or past it, in the stand or greater stand area or on their side: the next flag is up, with nothing to cap (R-482, R-1151)
  waits   in the greater stand area with nobody on him: a flag in hand, whose choice is whether to get in position to cap or to use the time with eight (R-486)
  waits   home for their split, carrying it about on his own ground (`Moments.part_run_at`, R-535): his team has him on the split, not on a run
  by his way to the stand, walked over the hall's outline: an enemy is in it where he stands within an aggro bubble (FIGHT_CLOSE) of it, and is on him where he hit or
  cast on him within FIGHT_HOLD_S:
  held    an enemy in his way and on him, on his own ground: stopped at his door (HC v cope 2:53, his "stopped at his door", R-576; a push needs him on his own, R-573, and
          his team may be round him here)
  waits   nobody in his way and nobody on him
  in the fight  an enemy in his way, none of the above, and he is in a fight of that second (`Moments.fights`, R-1084) with a team mate and with one of those in his way. Whether
          they stop him or he is one of eight who fight on with the flag up (R-600, R-1095), nothing the engine reads parts
  not told  an enemy in his way, or on him, and none of the above

  in_hand(M)         "flag in hand": HAND_S or more in which the flag is in a player's hands and is not being run: at the stand (`at_stand`), or no nearer the stand than
                     TOWARDS_S before; a way of GAP_S or less towards it does not end it. It begins at the first second he stops, so a flag walked straight in is none.
                     Once stopped in the stand or greater stand area, where a flag is in hand (DEFINITIONS; R-486), a step in does not end it: it lasts until he caps, loses it or runs it on: RACK's
                     Mesmer inching in at RJT v RACK 2:32 to 2:56 is one stretch. `after`: what came of it.
  lying_up(M)        "flag up, put down": a flag on the ground off its own base's ground (`flagstate.lying`), HAND_S or more: the next flag already up the field with nobody
                     carrying it, a flag in hand too by R-553 (Men v hold 2:07) and R-1151 ("sometimes its on the ground close to stand"). who: he who put it down.
                     It waits where its team has the stand, and with the stand not its own nothing read says why nobody takes it on: not told.
  cap_unanswered(M)  "cap nobody answers": the other team caps while this team's flag is at home, and nobody of it sets off for it inside LATER_S. From the cap to the
                     set-off (`end`; the match's end where none), the reason read all the way. Where R-1014's time test has no pace yet (no captured run of this team), the seconds to its
                     next cap of `flagstate.run_at` (`next_s`) stand for it (SKT v Team 0:35, R-1095). who: the next runner. `free`: those alive with no enemy in their fight for most of the LATER_S.
  both_up(M)         "both flags up": both in hand at the stand, carried within NEAR_S of it, or lying in the stand area, HAND_S or more with no cap. `sides`: each team's
                     carrier, whether it could cap, and its reason; cut where either side's changes.

Usage: python3 flaghand.py <report id> [...]      every stretch of those matches"""
import collections, math, sys
from common import CARRY_SPEED, FIGHT_CLOSE, FIGHT_HOLD_S, SPLIT_STEP, STAND_R
from flagstate import OUT

HAND_S = 10         # the shortest stretch kept: the count's (round 11, item 7), not a reading of his; `n` is stored, so any longer cut can be made from it
GAP_S = 3           # the count's: TOWARDS_S, the step over which "towards" is read
NEAR_S = 10         # the count's: a flag carried this many seconds from the stand is up at it


def _path(M, p):
    """The points of the walk from p to the stand over the hall's outline, down the hall's own walked distance; None where there is no walk."""
    import hallmap
    H = M.hall
    if H is None or not p: return None
    K = M.__dict__.setdefault("_flaghand_paths", {})
    c = H.snap(p)
    if c in K: return K[c]
    F, out, x = H.to(H.stand), [], c
    if x not in F: K[c] = None; return None
    seen = set()
    while True:
        out.append(hallmap.mid(x)); seen.add(x)
        if F[x] <= 0: break
        ns = [n for n in H._fwd.get(x, ()) if n in F] + [(x[0] + i, x[1] + j) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i or j) and (x[0] + i, x[1] + j) in F]
        ns = [n for n in ns if n not in seen and F[n] <= F[x]]
        if not ns: break
        x = min(ns, key=lambda n: F[n] + (0 if n in H._fwd.get(x, ()) else hallmap.CELL * math.dist(n, x)))
    K[c] = out
    return out


def _foes(M, tm, a, u):
    """(the living enemies in his way to the stand, those on him) at second u; the first None where there is no walk."""
    foe = [b for b in M.st.players[3 - tm] if M.AL[b][u] and M.P[b][u]]
    path = _path(M, M.P[a][u])
    way = None if path is None else [b for b in foe if any(math.dist(M.P[b][u][:2], q) < FIGHT_CLOSE for q in path)]
    on = {x for v in range(max(u - FIGHT_HOLD_S, 0), min(u + FIGHT_HOLD_S, M.T) + 1) for x, y in M.acts.get(v, ()) if y == a}
    return way, [b for b in foe if b in on]


def _own_ground(M, tm, a, u):
    import moments
    k, s = M.place_at(a, u)
    return s == M.st.side.get(tm) and k in moments.HOME_GROUND


def at_stand(M, f, u):
    """The flag is in hand at the stand: in position to cap from where its carrier stands (STAND_R, R-486)."""
    a = f["carrier"]
    return f["standing"] == "at the stand in hand" or (f["standing"] == "carried" and bool(M.P[a][u]) and M.AL[a][u] and math.dist(M.P[a][u][:2], M.hall.stand[:2]) <= STAND_R)


def second(M, tm, f, owner, u):
    """One second of a flag in hand: ("held" | "waits" | "in the fight" | "not told", why, the enemies who hold him up)."""
    import jobs
    a = f["carrier"]
    if at_stand(M, f, u): return "waits", "at the stand, their cap to wait for" if owner == tm else "at the stand, his to cap", ()
    if not (M.AL[a][u] and M.P[a][u]): return "not told", "no place read for him", ()
    p = next((p for p in M.flag_pushes() if p["tm"] != tm and p["flagger"] == a and p["t"] <= u <= p["t1"]), None)
    if p is not None: return "held", "pushed on his run", tuple(p["ids"])
    own = _own_ground(M, tm, a, u)
    if M.held_at(a, u - u % SPLIT_STEP): return "held", "his team held at home with the flag", ()
    if own and any(k == tm and s <= u <= e for k, s, e in jobs.pinned(M)): return "held", "his team held in its base", ()
    k, side = M.place_at(a, u)
    by = k in ("stand", "greater stand")
    if owner == tm and by: return "waits", "by its own stand with the next flag", ()
    if owner == tm and side is not None and side != M.st.side.get(tm): return "waits", "past its own stand with the next flag", ()
    if M.part_run_at(a, u - u % SPLIT_STEP): return "waits", "home for their split", ()
    way, on = _foes(M, tm, a, u)
    if way is None: return "not told", "no walk to the stand read", ()
    if by and not on: return "waits", "by the stand, nobody on him", ()
    if own and way and on: return "held", "stopped on his own ground", tuple(b for b in on if b in way)
    if way and any(a in g["ids"][tm] and len(g["ids"][tm]) > 1 and any(b in g["ids"][3 - tm] for b in way) for g in M.fights(u)): return "in the fight", "in his team's fight", ()
    if not way and not on: return "waits", "nobody in his way and nobody on him", ()
    return "not told", "enemies in his way and on him" if way and on else "enemies in his way, nobody on him" if way else "enemies on him, his way clear", ()


def _most(c): return max(c, key=lambda k: (c[k], str(k))) if c else None


def _where(M, tm, a, u):
    k, s = M.place_at(a, u)
    return k if k in ("stand", "greater stand") or s is None else ("own " if s == M.st.side.get(tm) else "their ") + k


def _states(M):
    """Each team's flag every second (`flagstate.run_at`), each carry ended where `Moments.carry_to` ends it. flagstate itself runs a carry with no put-down recorded on to
    the end of the flag's life, over the carries after it (cope v hold, Isle of Jade, 8:35 to 18:43: cope's Warrior, over by 9:27, hides
    Monk 4 holding it at 14:09, R-576). Its stored records are left as they are: the mend is flagstate's, and this swap goes when it lands."""
    import flagstate
    R = M.__dict__.get("_flaghand_states")
    if R is not None: return R
    C = flagstate._ctx(M)
    lives = {tm: [dict(x, carries=sorted(([c[0], max(float(c[1]), 0.0), float(M.carry_to(c, [x["life"]]))] for c in x["life"]["carries"]
                                          if M.carry_to(c, [x["life"]]) > 0), key=lambda c: c[1])) for x in C["lives"][tm]] for tm in C["lives"]}
    M.__dict__["_flagstate"] = dict(C, lives=lives)
    try: R = [flagstate.run_at(M, u)["teams"] for u in range(0, min(int(M.over), M.T) + 1)]
    finally: M.__dict__["_flagstate"] = C
    M.__dict__["_flaghand_states"] = R
    return R


def _ev(t, end, tm, who, what, **kw): return dict({"t": round(float(t), 1), "team": tm, "who": who, "on": None, "skill": None, "what": what, "n": round(float(end - t), 1), "end": round(float(end), 1)}, **kw)


def _sec(M, tm, u):
    """One second of a team's flag: what it says, the reason, the place, the stand, the carrier, the enemies who hold him up."""
    f, own = _states(M)[u][tm], M.st.stand_owner(u)[0] or 0
    stand = "own" if own == tm else "theirs" if own else "nobody"
    if f["standing"] not in OUT: return "not told", "on the ground by the stand", "on the ground, stand", stand, None, ()
    a = f["carrier"]; w, y, b = second(M, tm, f, own, u)
    return w, y, _where(M, tm, a, u) if M.P[a][u] else None, stand, a, b


def _cut(L, key=lambda x: x[1]):
    """[(first, one past the last)] of the runs of `L` with one `key`."""
    at = [i for i in range(len(L)) if not i or key(L[i]) != key(L[i - 1])] + [len(L)]
    return list(zip(at, at[1:]))


def _row(L, step=1):
    """The carrier and the fields of a row, from its seconds (`_sec`), all of one reason."""
    c = lambda k: _most(collections.Counter(x[k] for x in L if x[k] is not None))
    by = collections.Counter(b for x in L for b in x[5])
    return c(4), {"where": c(2), "stand": c(3), "why": L[0][1], "secs": {L[0][0]: len(L) * step}, "whys": {L[0][1]: len(L) * step}, "by": sorted(by, key=lambda x: (-by[x], x))}


def _rows(L, i, end, tm, what, after, **kw):
    """The rows of one stretch, cut where the reason changes: `L` its seconds from second i on, `after` what came of it (the last row's)."""
    out = []
    for a, b in _cut(L):
        who, x = _row(L[a:b]); out.append(_ev(i + a, i + b, tm, who, what, whole=[i, end], after=after if b == len(L) else "the reason changes", **x, **kw))
    return out


def in_hand(M):
    R, out = _states(M), []
    caps = [(c, h) for c, h in M.st.caps]
    for tm in M.st.teams:
        out_ = lambda u: R[u][tm]["standing"] in OUT
        still = [out_(u) and (R[u][tm]["standing"] == "at the stand in hand" or R[u][tm]["towards"] is False) for u in range(len(R))]
        there = [out_(u) and M.P[R[u][tm]["carrier"]][u] is not None and M.place_at(R[u][tm]["carrier"], u)[0] in ("stand", "greater stand") for u in range(len(R))]
        i = 0
        while i < len(R):
            if not still[i]: i += 1; continue
            j = last = i
            while j < len(R) and out_(j) and (j - last <= GAP_S or all(there[last:j + 1])):
                if still[j] or (there[j] and there[last]): last = j
                j += 1
            if last - i + 1 >= HAND_S:
                after = ("capped" if any(h == tm and last - 2 <= c <= last + GAP_S for c, h in caps) else "the match ends" if last + 1 >= len(R) else
                         "carried on" if out_(last + 1) else R[last + 1][tm]["standing"])
                out += _rows([_sec(M, tm, u) for u in range(i, last + 1)], i, last + 1, tm, "flag in hand", after)
            i = last + 1
    return out


def lying_up(M):
    R, out = _states(M), []
    for tm in M.st.teams:
        up = [R[u][tm]["standing"] == "on the ground" and R[u][tm]["lies_in"] not in (None, "own base") for u in range(len(R))]
        i = 0
        while i < len(R):
            if not up[i]: i += 1; continue
            j = i
            while j < len(R) and up[j]: j += 1
            if j - i >= HAND_S:
                last = max(((c[1], c[0]) for L in M.flag_lives() if L["team"] == tm for c in L["carries"] if c[1] <= i), default=(0, None))[1]
                L = [("waits", "its own stand, the next flag lying up the field", R[i][tm]["lies_in"], "own", last, ()) if o == tm else
                     ("not told", "nobody carrying it", R[i][tm]["lies_in"], "theirs" if o else "nobody", last, ()) for o in (M.st.stand_owner(u)[0] or 0 for u in range(i, j))]
                out += _rows(L, i, j, tm, "flag up, put down", "the match ends" if j >= len(R) else "taken up" if R[j][tm]["standing"] in OUT else R[j][tm]["standing"])
            i = j
    return out


def cap_unanswered(M):
    import decisions, jobs
    from tested import LATER_S
    R, out, m = _states(M), [], M.m
    over = len(R) - 1
    FR = jobs._flag_rows(M); pins = jobs.pinned(M)
    for c, h in sorted(M.st.caps):
        if h not in M.st.teams or not 0 <= c < over: continue
        tm, u = 3 - h, int(c) + 1
        if u >= over or R[u][tm]["standing"] != "at home" or over - c < LATER_S: continue
        if M.st.stand_owner(u)[0] == tm: continue                # overcapped in the same second: answered, its flag home because it has just gone in (cope v Men 7:00)
        pk = next((v for v in range(u, over + 1) if R[v][tm]["standing"] != "at home"), None)
        row = None if pk is None else min((f for f in FR if f["tm"] == tm and abs(f.get("pick", f["s0"]) - pk) <= 3), key=lambda f: abs(f.get("pick", f["s0"]) - pk), default=None)
        went = None if pk is None else min(pk, row.get("off", row["s0"]) if row else pk)
        if went is not None and went - c < LATER_S: continue
        free, L, end = collections.Counter(), [], went if went is not None else over
        soon = range(u, min(int(c) + LATER_S, over) + 1, SPLIT_STEP)      # the seconds `free` is read from
        us = range(u, max(int(end), u + 1), SPLIT_STEP)
        for v in us:
            r = decisions.could_run(M, tm, v, flag=dict(R[v][tm], tm=tm))
            if r["passes"] is None and r["why"] == ["time not read"] and R[v][tm]["next_s"] is not None and r["time"].get("boost_in") is not None:
                fits = R[v][tm]["next_s"] <= r["time"]["boost_in"]
                r = {"passes": fits, "why": [] if fits else ["too far before their boost"]}
            pin = any(k == tm and s <= v <= e for k, s, e in pins)
            w, y = (("could not", ", ".join(r["why"])) if r["passes"] is False else ("held", "held in its base") if pin else
                    ("not told", ", ".join(r["why"])) if r["passes"] is None else ("waits", "a runner, a flag at home and the time"))
            L.append((w, y, None, None, None, ()))
        for v in soon:
            for g in M.fights(v):
                if not g["n"][h]: free.update(g["ids"][tm])
        own = M.st.stand_owner(u)[0]
        runner = next((a for a in M.st.players[tm] if row and m.roles[a] == row["runner"]), None)
        for a, b in _cut(L):
            t0, t1 = c if not a else us[a], end if b == len(L) else us[b]
            out.append(_ev(t0, t1, tm, runner, "cap nobody answers", whole=[round(float(c), 1), round(float(end), 1)], where="at home", stand="theirs" if own == h else "own" if own == tm else "nobody", why=L[a][1],
                           secs={L[a][0]: round(float(t1 - t0), 1)}, whys={L[a][1]: round(float(t1 - t0), 1)}, by=[], after="the reason changes" if b < len(L) else "the match ends" if went is None else "sets off",
                           free=sorted(x for x in free if 2 * free[x] > len(soon)), alive=[sum(1 for x in M.st.players[k] if M.AL[x][u]) for k in (tm, h)]))
    return out


def both_up(M):
    R, out = _states(M), []
    caps = [c for c, _ in M.st.caps]

    def up(tm, u):
        f = R[u][tm]
        return (at_stand(M, f, u) or (f["standing"] == "carried" and f["run_s"] is not None and f["run_s"] <= NEAR_S)
                or (f["standing"] == "on the ground" and f["lies_in"] == "stand"))
    i = 0
    while i < len(R):
        if not (up(1, i) and up(2, i)): i += 1; continue
        j = i
        while j < len(R) and up(1, j) and up(2, j) and not any(i < c <= j for c in caps): j += 1
        j = max(j, i + 1)
        if j - i >= HAND_S:
            Z = [(_sec(M, 1, u), _sec(M, 2, u)) for u in range(i, j)]
            end = "capped" if any(j - 2 <= c <= j + 1 for c in caps) else "the match ends" if j >= len(R) else "a flag away, down or lost"
            for a, b in _cut(Z, lambda z: (z[0][1], z[1][1])):
                S = []
                for tm in (1, 2):
                    who, x = _row([z[tm - 1] for z in Z[a:b]]); S.append(dict(x, team=tm, who=who, can_cap=x["stand"] != "own"))
                can = [x for x in S if x["can_cap"]]; lead = can[0] if len(can) == 1 else None
                out.append(_ev(i + a, i + b, lead["team"] if lead else None, lead["who"] if lead else None, "both flags up", whole=[i, j], where="stand", stand="one team's" if lead else "nobody",
                               after=end if b == len(Z) else "the reason changes", sides=S))
        i = j
    return out


def stored(M):
    """What goes on the match's record (`facts3.add`, key "flag_hand"), in time order."""
    if M.hall is None: return {"not_read": "no labelled hall, so no stand to measure to (R-460)"}
    return {"events": sorted(in_hand(M) + lying_up(M) + cap_unanswered(M) + both_up(M), key=lambda r: (r["t"], r["what"], r["team"] or 0))}


def main(rids):
    import flagstate
    for rid in rids:
        M = flagstate._load(rid); m = M.m
        nm = lambda a: "-" if a is None else f"{m.tag[m.team(a)]} {m.roles[a]}"
        mm = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
        print(f"== {m.tag[1]} v {m.tag[2]} {rid}")
        for r in stored(M).get("events", ()):
            print(f"{mm(r['t'])}-{mm(r['end'])} {r['n']:.0f}s {r['what']} | {m.tag.get(r['team'], '-')} {nm(r['who'])} | {r['where']} | stand {r['stand']} | {r.get('whys', '')} | {r['after']} {[nm(a) for a in r.get('by', ())] or ''}")
            for s in r.get("sides", ()): print(f"      {m.tag[s['team']]} {nm(s['who'])} can cap {s['can_cap']} {s['whys']}")


if __name__ == "__main__": main(sys.argv[1:])
