"""The splits told from the two-groups record, read as the told splits are (PLAN 8 round 12, item b; R-1174, R-1193, R-1195, R-1196). A stored record: no play
reads it and it moves none (R-496).

    record(M, rows, P) -> one row for each stretch of `Moments.two_group_plays` (`rows`) told as a split of its own; `P` the plays, read for its defenders,
                          its name and the splits told beside it. Read after `two_group_plays`, the last thing in `moments.match_records`
    told_facts(M, P) ->   one row for each split a play tells: two facts to be read before anything uses its stored start or its told door (PLAN 8 round 12, item m)

Nothing is measured here that a told split is not measured by: its start and each player's leaving are `Moments._attempt`'s, its way in and back
`ways.split_ways`, when it left `jobs.split_left`. What this file does is put the stretch into the form they read. A row:
  plays, tm, team, t0, t1, who    the attacker's and the defender's play ids, and the stretch as told
  start      the split's start: the earliest leaving of the players on it at its told second (R-1174)
  members    each player: `start` his leaving and `left_by` what it was read by; `from`, `to` his first and last second on the enemy's ground in this visit, which the
             told stretch can begin after and end before (it is told only while his team stands in two groups there); `spans` his spells
  ways       as on a "split" decision: way_in, door_in, in, back, way_back, door_matters
  left       as `split_left`: out, off, gone, end, turns, s, stood, after, players
  same_visit the other stretches told from the record with a player of it still out on the same visit
  shares     the splits told of the same team in the same seconds that count one of its players: the told play's id and split id, its seconds, all its players, those
             in both (`both`), those of the told split who are not in this one (`only_told`), those of this one the told split does not count (`only_added`), the
             those of them the old main-team label has pushing with the main team then (`pushing`, `_over`: why the told split does not count them), the
             seconds in which both count one of them, and `where`: where the told split's other players stand against this group's"""
import collections, math
from common import FIGHT_LINK, JOIN_S, SPLIT_GAP_S, SPLIT_KINDS, SPLIT_STEP
import jobs, ways

d = math.dist


def _living(M, row):
    """{second: the stretch's players in its groups then}: the parts running at that second, as `two_group_plays` reads them."""
    ids = {M.m.roles[a]: a for a in M.st.players[row["tm"]]}
    gids = {p["gid"] for p in row["parts"]}
    r = next(r for r in M._two_groups if r["tm"] == row["tm"] and r["t0"] <= min(p["t0"] for p in row["parts"]) <= r["t1"] and gids <= {g["gid"] for g in r["groups"]})
    G, out = {g["gid"]: g for g in r["groups"]}, {}
    for u in range(int(row["t0"]), int(row["t1"]) + 1, SPLIT_STEP):
        now = set()
        for p in row["parts"]:
            g = G[p["gid"]]
            if p["t0"] <= u <= p["t1"]: now |= set(next((w for t, w in reversed(g["who"]) if t <= u), []))
        out[u] = sorted(ids[z] for z in now & set(row["who"]))
    return out


def _spells(M, tm, on, told):
    """{player: his spells on the split [[from, to]]}: his seconds in the stretch, breaks up to SPLIT_GAP_S joined as `attempts` joins them, the first run back
    and the last run on over the seconds he is on the enemy's ground in the same visit. That run stops at his death, where he stands
    with the rest of his team for JOIN_S (a shorter touch is no joining, R-350), and at a split of his team already told that holds him."""
    out, rest = {}, [b for b in M.st.players[tm] if not any(b in s for s in on.values())]
    for a in sorted({a for s in on.values() for a in s}):
        L = []
        for u in (u for u in sorted(on) if a in on[u]):
            if L and u - L[-1][1] <= SPLIT_GAP_S: L[-1][1] = u
            else: L.append([u, u])
        def run(u, step):
            last, met, gap, before = u, None, 0, u          # met: the second he came to the rest of his team, breaks shorter than JOIN_S not counted (as `_attempt`'s `held_back`); before: his last second on their ground before that
            while 0 <= u + step <= M.T and abs(u + step - last) <= SPLIT_GAP_S:
                u += step
                if not (M.AL[a][u] and M.P[a][u]) or any(s <= u <= e for s, e, b in told if b == a): break
                if M.with_rest(a, rest, u):
                    if met is None: met, before = u, last
                    gap = 0
                    if abs(u - met) >= JOIN_S - SPLIT_STEP: return before
                elif met is not None:
                    gap += SPLIT_STEP
                    if gap >= JOIN_S: met = None
                if M._deep(a, u) is not None: last = u
            return last if met is None else before
        L[0][0], L[-1][1] = run(L[0][0], -SPLIT_STEP), run(L[-1][1], SPLIT_STEP)
        out[a] = L
    return out


def _told(M, A):
    """The split records a play tells. One told by none (a lone player on no errand, R-381; a chase) is no split he was on."""
    fights = {(F["tm"], F["t_in"]) for F in M._split_fights}
    return [x for x in A if x["kind"] == "split" and (x["tm"], int(x["t_in"])) in fights]


def _attempt(M, row, on, A):
    """The stretch as a split record of `Moments.attempts`, by its own reading. `A`: the match's split and push records."""
    tm, foe = row["tm"], 3 - row["tm"]
    iv = lambda x: [(s, e, a) for a, y in zip(x["ids"], x["members"]) for s, e in (y.get("spans") or [(y["from"], y["to"])])]
    told = [z for x in _told(M, A) if x["tm"] == tm for z in iv(x)]
    S = _spells(M, tm, on, told)
    first = {a: L[0][0] for a, L in S.items()}
    # a push that holds a player as he comes onto this split is the push his group parted from: its end is not his leaving, his parting from his team is (R-1174, b)
    held = lambda x: [z for z in iv(x) if x["kind"] == "split" or not (z[2] in first and z[0] <= first[z[2]] <= z[1])]
    earlier = [(x["kind"], {"t_in": x["t_in"], "t1": x["t1"], "iv": held(x)}) for x in A if x["tm"] == tm and x["t_in"] < row["t0"]]
    theirs = [z for x in A if x["tm"] == foe for z in iv(x)]
    g = {"t_in": int(row["t0"]), "t1": max(L[-1][1] for L in S.values()), "iv": sorted((s, e, a) for a, L in S.items() for s, e in L)}
    kept = dict(getattr(M, "_walk_why", {}))
    try: return M._attempt(tm, foe, "split", g, earlier, theirs)
    finally: M._walk_why = kept                             # the told splits' reasons stay as they were read


def _shares(M, row, on, told):
    """The told splits of its team that count one of its players in its seconds (`told`: its attackers' plays, with the split they are of)."""
    role, out = M.m.roles, []
    ids = {role[a]: a for a in M.st.players[row["tm"]]}
    for p in told:
        both = sorted(set(p["who"]) & set(row["who"]))
        us = [u for u in on if p["t0"] <= u <= p["t1"]]
        secs = [u for u in us if any(ids[z] in on[u] for z in both)]
        if not both or not secs: continue
        others, near = [ids[z] for z in p["who"] if z not in both], 0
        for u in secs:                                      # the told split's other players beside this group, reading by reading
            if any(M.AL[a][u] and M.P[a][u] and any(d(M.P[a][u], M.P[b][u]) < FIGHT_LINK for b in on[u]) for a in others): near += 1
        out.append({"play": p["id"], "split": (p.get("split") or {}).get("id"), "t0": p["t0"], "t1": p["t1"], "who": list(p["who"]), "both": both, "only_told": sorted(set(p["who"]) - set(both)),
                    "only_added": sorted(set(row["who"]) - set(both)), "pushing": sorted(z for z in set(row["who"]) - set(both) if any(ids[z] in M._over(row["tm"], u)[1] for u in secs)), "from": secs[0], "to": secs[-1], "s": len(secs) * SPLIT_STEP,
                    "where": "the told split has no other player" if not others else "its other players stand with this group" if 2 * near > len(secs) else "its other players stand apart from this group"})
    return out


def record(M, rows, P):
    rows = [r for r in rows if "new" in r]
    if not rows: return []
    by, role, A = {p["id"]: p for p in P}, M.m.roles, M.attempts()
    X, F, T = [], [], _told(M, A)
    for r in rows:
        on, att, dfd = _living(M, r), by[r["new"][0]], by[r["new"][1]]
        x = _attempt(M, r, on, A)
        foes = {role[b]: b for b in M.st.players[3 - r["tm"]]}
        stretches = att["defence"]["stretches"]
        Ds = [[foes[z] for a, b, _, L in stretches if a <= u <= b for z in L] for u in on]
        X.append(x)
        F.append({"tm": r["tm"], "id": f"added {att['id']}", "t_in": r["t0"], "times": list(on), "Ss": list(on.values()), "name": att["scenario"].split(":")[0], "Ds": Ds,
                  "mates": [b for b in M.st.players[r["tm"]] if b not in x["ids"]]})
    left = {(z["tm"], z["split"]): z for z in jobs.split_left(M, F)}
    out = []
    for r, x, f in zip(rows, X, F):
        told = [p for p in P if p["play"] in SPLIT_KINDS and p["side"] == "attacker" and p["tm"] == r["tm"] and not p.get("two_groups")]
        w = ways.split_ways(M, x, T + X)
        for k in ("in", "back"): w[k] = [dict(z, who=role[z["who"]]) for z in w[k]]
        out.append({"plays": r["new"], "tm": r["tm"], "team": r["team"], "t0": r["t0"], "t1": r["t1"], "who": r["who"], "start": x["start"],
                    "members": [{k: y[k] for k in ("role", "start", "left_by", "from", "to", "spans") if k in y} for y in x["members"]],
                    "ways": w, "left": left[(f["tm"], f["id"])], "shares": _shares(M, r, dict(zip(f["times"], f["Ss"])), told)})
    for i, r in enumerate(out):                             # two stretches of one visit: the same players still out on it, the stretch between told by neither
        r["same_visit"] = [q["plays"][0] for j, q in enumerate(out) if j != i and q["tm"] == r["tm"] and any(y["role"] == z["role"] and any(a <= d_ and b >= c for a, b in y["spans"] for c, d_ in z["spans"]) for y in r["members"] for z in q["members"])]
    return out


def told_facts(M, P):
    """For each split a play tells:
      members   each player on it at its told second: `start` and `left_by` as stored (R-1174), `at` where he stood then, `home_s` the seconds from there to his crossing
                he spends at his own doors, footmen, base or pit, and `off_home` the last second of them: a player who is not defending is committed as he sets out (R-562)
      doors     each attacker's play of it: `told` the door in its name, `by` {player: {door of theirs: seconds}} the door each stands at, or is in by when he is in
                their pit or base (the last he stood at since he came onto their ground), in the play's own seconds; `carried` True where the told door is none of
                theirs and they stand by another: the name is an earlier play's (OG v cope 23:30)"""
    m, role, out, by = M.m, M.m.roles, [], {}
    for p in P:
        if p["play"] in SPLIT_KINDS and p["side"] == "attacker" and not p.get("two_groups") and p.get("split"): by.setdefault((p["split"]["tm"], p["split"]["id"]), []).append(p)
    ids = {(F["tm"], F["t_in"]): F["id"] for F in M._split_fights}
    for x in _told(M, M.attempts()):
        tm, own = x["tm"], M.st.side.get(x["tm"])
        mem = []
        for a, y in zip(x["ids"], x["members"]):
            if y["from"] > x["t_in"]: continue
            us = [u for u in range(int(y["start"]), int(y["from"]) + 1) if M.AL[a][u] and M.P[a][u]]
            home = [u for u in us for k, s in [M.place_at(a, u)] if s == own and k in jobs.HOMEG]
            k, s = M.place_at(a, us[0]) if us else (None, None)
            mem.append({"who": role[a], "start": y["start"], "left_by": y["left_by"], "from": y["from"], "at": k and k + (" (own)" if s == own else " (theirs)" if s else ""), "home_s": len(home), "off_home": home[-1] if home else None})
        trail = {}                                          # player -> {second: the door of theirs he is at or in by}
        for a, y in zip(x["ids"], x["members"]):
            cur, trail[role[a]] = None, {}
            for u in range(int(y["from"]) - int(y["from"]) % SPLIT_STEP, min(int(x["t1"]) + SPLIT_GAP_S, M.T) + 1, SPLIT_STEP):
                k = M._deep(a, u)
                if k in ways.DOOR_OF: cur = ways.DOOR_OF[k]
                elif k not in ways.INSIDE: cur = None
                if cur: trail[role[a]][u] = cur
        doors = []
        for p in sorted(by.get((tm, ids[(tm, int(x["t_in"]))]), []), key=lambda p: p["t0"]):
            name = p["scenario"].split(":")[0]
            told = next((w for w in ("front door", "back door") if w in name), None)
            at = {z: dict(sorted(collections.Counter(w for u, w in trail.get(z, {}).items() if p["t0"] <= u <= p["t1"]).items())) for z in p["who"]}
            at = {z: {w: n * SPLIT_STEP for w, n in c.items()} for z, c in at.items() if c}
            doors.append({"play": p["id"], "t0": p["t0"], "t1": p["t1"], "told": told, "by": at, "carried": bool(told and at and not any(told in c for c in at.values()))})
        out.append({"tm": tm, "team": m.tag[tm], "split": ids[(tm, int(x["t_in"]))], "told": x["t_in"], "start": x["start"], "members": mem, "doors": doors})
    return out
