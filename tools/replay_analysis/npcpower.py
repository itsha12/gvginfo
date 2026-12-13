"""NPC damage by kind of bar (R-433): how fast a group kills footmen, archers, knights, the Bodyguard and the Guild Lord.

Measured by rough classes of similar bars, not bar by bar (his ruling): a player's class is his profession and what he
hits with (`bar_class`: a warrior by weapon, an elementalist by attunement, a monk by whether he heals). For every class
and every kind of NPC, over the matches that count: the damage its players dealt to NPCs of that kind and the seconds
their group spent on them, which give a rate (damage a second, one player of the group); and for every kind of NPC, the damage it takes to
kill one (the middle of the damage recorded on those that died). A group's NPC damage is then the sum of its players'
rates, and the seconds it needs for one NPC of a kind is that kind's damage to kill over the sum.

A group is "on" a kind of NPC for a stretch: its team's hits on NPCs of that kind with no more than ON_GAP_S between
them, from the first hit to ON_PAD_S after the last. Every player hitting in it, and every living team mate standing
within WITH_R of one of them at its middle, is in the group for the whole stretch, whether he hits or not: a monk on a
split adds almost nothing to how fast it kills, and the rate says so. A team mate in a fight with enemy players at that
second (`fighting`, the engine's own reading) is in that fight and not in the group (round 8, step 4; the old file was built
before this, the rebuilt one with it). Kept beside it: the rate while the player is
himself hitting (`dps_hitting`) and the share of the group's time he is (`hitting`).

The Lord's figures here are the engine's sum of recorded hits, which is a rate for comparing bars, not a total: Lord
damage totals are gvg.report's to say (R-632). Healing and armour are inside the measure (damage is as applied), and
so is the Amulet of Protection's limit on the Lord.

Degen is in the damage (R-649, R-661): the replays record it as no damage, so the amounts are the recorded hits plus
gvg.report's degen on each NPC, which it credits to the player who put it there as a total for the match and which
`degen.py` lays over the stretches he or his team was hitting that NPC. The stretches themselves, when a group is on
a kind of NPC and who is hitting, stay read from the hits (R-655).

The benchmark the plays read is `data/benchmarks/npc_damage.json`, built on 24 November. `python3 npcpower.py bench` writes the rebuilt one beside
it, `npc_damage_rebuilt.json` (round 8, job C: today's monk kinds, R-698, and every match that counts, with the kill rates `deaths` reads); which of
the two the plays read is decided at the checkpoint, so no play moves before it. `group(m, ids)` reads the first: the rate
of a group against each kind and the seconds to kill one. A class with fewer than MIN_STRETCHES stretches on a kind
takes the rate of all classes pooled (said in the file as `pooled`): a blank would read as "does no damage".

Usage:  python3 npcpower.py bench            rebuild the benchmark over every match that counts (into npc_damage_rebuilt.json)
        python3 npcpower.py show [old]       print the rebuilt one (or the one the plays read)
        python3 npcpower.py deaths <id>      every NPC the players killed: seconds taken against the usual for its group of bars
        python3 npcpower.py <report id>      each player's class and his team's NPC damage as a group"""
import collections, json, math, os, statistics, sys
from common import REPO, SPLIT_STEP

KINDS = ("footman", "archer", "knight", "bodyguard", "guild_lord")
KIND_WORDS = {"footman": "a footman", "archer": "an archer", "knight": "a knight", "bodyguard": "the Bodyguard", "guild_lord": "the Guild Lord"}
ON_GAP_S = 5                # hits on a kind of NPC no further apart than this are one stretch (Claude's draft)
ON_PAD_S = 2                # a stretch runs this long past its last hit (an attack or cast takes about this long to come round)
WITH_R = 1500               # a team mate this close to a player hitting the NPCs is with the group that is on them (about a cast range and a half; Claude's draft)
MIN_STRETCHES = 30          # a class needs this many stretches on a kind for a rate of its own (the floor of plays, R-538)
PATH = os.path.join(REPO, "data", "benchmarks", "npc_damage.json")            # the benchmark the plays read through `group` (built 24 Nov, before R-698's monk kinds; kept so no play moves before the checkpoint)
REBUILT = os.path.join(REPO, "data", "benchmarks", "npc_damage_rebuilt.json")  # round 8, job C: the benchmark rebuilt on today's kinds and matches, with the kill rates; read by `deaths` alone until the checkpoint
WEAPONS = {"Hammer Mastery": "Hammer warrior", "Axe Mastery": "Axe warrior", "Swordsmanship": "Sword warrior"}


def bar_class(m, a):
    """The rough class of a player's bar for damage on NPCs: profession and what he hits with."""
    from buildfeat import _skills
    from phases import healer
    S, p = _skills(), m.A[a].get("p") or "?"
    bar = [S.get(m.sk(b)) for b in m.A[a].get("bar", []) if b]
    bar = [s for s in bar if s]
    names = {s["name"] for s in bar}
    if healer(m, a): return "Backline (heals and prots)"
    if p == "Monk": return "Smiting monk"
    if p == "Warrior":
        c = collections.Counter(s.get("attr") for s in bar if s.get("attr") in WEAPONS)
        return WEAPONS[c.most_common(1)[0][0]] if c else "Warrior"
    if p == "Elementalist":
        for e in ("Fire", "Air", "Earth", "Water"):
            if f"{e} Attunement" in names: return f"{e} elementalist"
        return "Elementalist"
    return p


def fighting(M, a, sec):
    """Whether a player is in a fight with enemy players at a second, by the engine's own reading (`Moments._acts_raw`, his rule R-1110: everybody
    linked player to player within casting range; a linked set holding both teams is a fight). A team mate near the players killing an NPC who is in
    such a fight is fighting players, not standing with the NPC kill: he is no part of its group (round 8, step 4; Fable Analysis 43's read 1,
    section 3; R-519's "a player counts in one fight only"). The players hitting the NPC are in its group whatever else they do."""
    if not 0 <= sec <= M.T: return False
    m = M.m
    return any(a in g and len({m.team(x) for x in g}) == 2 for g in M._acts_raw(sec))


def _moments(m):
    """The engine's reading of a match, for `fighting` alone. A match with no hall stops the reading (R-460): the fights need it."""
    from state import GameState
    import moments
    from scoreboard import Scoreboard
    st = GameState(m)
    if not st.hall: raise ValueError("no hall: the fights cannot be read")
    return moments.Moments(st, Scoreboard(st))


def match_rows(rid):
    """One match: per player his class and, per kind of NPC, [damage, seconds on it, stretches]; and per NPC that died, its kind and the damage recorded on it."""
    from replaylib import Match
    m = Match.from_branch(rid)
    M = _moments(m)
    pl = set(m.PL)
    hits = collections.defaultdict(list)                 # (player, kind) -> [(second, amount)]
    taken, died = collections.Counter(), set()
    for r in m.o["ev"]:
        if r[0] is None or not isinstance(r[2], int) or r[2] >= len(m.A): continue
        if r[1] == "dt" and m.A[r[2]].get("npc") in KINDS: died.add(r[2]); continue
        if r[1] != "dm" or not isinstance(r[3], int) or r[3] >= len(m.A): continue
        k, n = m.A[r[3]].get("npc"), (r[5] if len(r) > 5 and isinstance(r[5], (int, float)) else 0)
        if k not in KINDS or n <= 0: continue
        taken[r[3]] += n
        if r[2] in pl and m.A[r[3]].get("team") not in (None, m.team(r[2])): hits[(r[2], k)].append((r[0] / 10, n))
    by_team = collections.defaultdict(list)              # (team, kind) -> [(second, player)]
    for (a, k), v in hits.items():
        for t, _ in v: by_team[(m.team(a), k)].append((t, a))
    # Degen counts in the amounts (R-649, R-661): gvg.report's degen on each NPC, credited to the player and laid over the stretches he or his team was hitting it
    # (degen.py). When a group is on a kind of NPC is still read from the hits alone (R-655), so the stretches below do not move.
    dg = collections.defaultdict(list)                   # (player, kind) -> [(second, amount)]
    for tg, v in m.degen().rows.items():
        k = m.A[tg].get("npc") if tg < len(m.A) else None
        if k not in KINDS: continue
        for u, n, src, _ in v:
            if src in pl and m.A[tg].get("team") not in (None, m.team(src)): dg[(src, k)].append((u, n)); taken[tg] += n
    with_group = collections.defaultdict(lambda: [0.0, 0.0, 0])           # (player, kind) -> damage, seconds his group was on that kind, stretches
    for (tm, k), v in by_team.items():
        v.sort()
        cuts, s0, last, who = [], v[0][0], v[0][0], {v[0][1]}
        for t, a in v[1:]:
            if t - last > ON_GAP_S: cuts.append((s0, last + ON_PAD_S, who)); s0, who = t, set()
            last = t; who.add(a)
        cuts.append((s0, last + ON_PAD_S, who))
        for s0, s1, who in cuts:
            mid = round((s0 + min(s1, s0 + (s1 - s0) / 2)) * 10)
            there = set(who)
            for b in m.PL:                               # a team mate standing with the players hitting counts in the group though he hits nothing (a monk on a split)
                if b in there or m.team(b) != tm or not m.alive(m.snap(b, mid)) or fighting(M, b, round(mid / 10)): continue      # one fighting players is in that fight, not this group
                if any(m.alive(m.snap(h, mid)) and m.dist(b, h, mid) < WITH_R for h in who): there.add(b)
            for b in there:
                g = with_group[(b, k)]
                g[0] += sum(n for t, n in hits.get((b, k), ()) if s0 <= t <= s1) + sum(n for t, n in dg.get((b, k), ()) if s0 <= t <= s1); g[1] += s1 - s0; g[2] += 1
    players = []
    for a in m.PL:
        row = {"cls": bar_class(m, a), "role": m.roles.get(a), "team": m.tag.get(m.team(a))}
        for k in KINDS:
            g = with_group.get((a, k))
            if not g: continue
            v = sorted(hits.get((a, k), ()))
            secs = 0.0
            if v:
                s0, last = v[0][0], v[0][0]
                for t, _ in v[1:]:
                    if t - last > ON_GAP_S: secs += last - s0 + ON_PAD_S; s0 = t
                    last = t
                secs += last - s0 + ON_PAD_S
            row[k] = [round(g[0]), round(g[1], 1), g[2], round(secs, 1)]
        players.append(row)
    kl = []                                              # the kills (`kills`): per member of the killing group, his class, the kind, his damage and the kill's seconds
    for x, td, tm, t0, dmg, grp, _ in kills(M)[0]:
        for b in grp: kl.append([bar_class(m, b), m.A[x]["npc"], round(dmg[b]), round(max(td - t0, 1), 1)])
    return {"rid": rid, "players": players, "killed": [[m.A[x]["npc"], round(taken[x])] for x in sorted(died) if taken[x] > 0], "kills": kl}


def _job(rid):
    try: return match_rows(rid)
    except Exception as e: return {"rid": rid, "error": f"{type(e).__name__}: {e}"}


def bench(jobs=2):
    import multiprocessing, common
    ids = common.replay_ids()
    with common.pool(jobs) as pool: rows = pool.map(_job, ids, chunksize=8)
    bad = [r for r in rows if "error" in r]
    if bad: raise SystemExit(f"npcpower: {len(bad)} matches failed to read (R-460), first: {bad[0]}")
    agg = collections.defaultdict(lambda: [0.0, 0.0, 0, set(), 0.0])       # (class, kind) -> damage, seconds his group was on that kind, stretches, matches, seconds he was hitting
    players = collections.Counter()
    kill = collections.defaultdict(list)
    for r in rows:
        for p in r["players"]:
            players[p["cls"]] += 1
            for k in KINDS:
                if k in p:
                    g = agg[(p["cls"], k)]; g[0] += p[k][0]; g[1] += p[k][1]; g[2] += p[k][2]; g[3].add(r["rid"]); g[4] += p[k][3]
        for k, n in r["killed"]: kill[k].append(n)
    out = {"about": "NPC damage by kind of bar (R-433; npcpower.py): damage a second added by one player of a class to a group that is on a kind of NPC (he is with it whether he hits or not), and the damage it takes to kill one. "
                    "A class under the floor on a kind takes the pooled rate.", "matches": len(rows), "floor": MIN_STRETCHES,
           "to_kill": {k: {"damage": round(statistics.median(v)), "n": len(v)} for k, v in kill.items() if v}, "pooled": {}, "classes": {}}
    for k in KINDS:
        d = sum(g[0] for (c, kk), g in agg.items() if kk == k); s = sum(g[1] for (c, kk), g in agg.items() if kk == k)
        out["pooled"][k] = round(d / s, 1) if s else None
    for c in sorted(players, key=lambda c: -players[c]):
        e = out["classes"][c] = {"players": players[c]}
        for k in KINDS:
            g = agg.get((c, k))
            if g and g[2] >= MIN_STRETCHES: e[k] = {"dps": round(g[0] / g[1], 1), "dps_hitting": round(g[0] / g[4], 1) if g[4] else None, "hitting": round(g[4] / g[1], 2), "seconds": round(g[1]), "stretches": g[2], "matches": len(g[3])}
            else: e[k] = {"dps": out["pooled"][k], "pooled": True, "stretches": g[2] if g else 0}
    # The kill rates (round 8, job C): the same per player of a class, over the stretches that ended in a kill alone (`kills`), read by `deaths` for the
    # seconds a group usually takes. Every stretch on NPCs (above) takes in pokes and NPCs left half dead, so it reads every kill as fast.
    # Each kill weighs the same (his damage over the kill's seconds, averaged over the kills he was in): weighed by the second, the slow kills would
    # count for more and the middle kill would read as fast (0.75 to 1.0 on the development set, against 1).
    kd = collections.defaultdict(lambda: [0.0, 0.0, 0])                      # (class, kind) -> summed damage a second over his kills, seconds, kills he was in
    for r in rows:
        for c, k, n, s in r["kills"]: g = kd[(c, k)]; g[0] += n / s; g[1] += s; g[2] += 1
    K = out["kills"] = {"about": "Damage a second one player of a class adds to a group while it kills one NPC of a kind, each kill weighing the same: the last stretch of hits before the death, "
                                 "the group as above (npcpower.kills). Read by npcpower.deaths.", "pooled": {}, "classes": {}}
    for k in KINDS:
        d = sum(g[0] for (c, kk), g in kd.items() if kk == k); s = sum(g[2] for (c, kk), g in kd.items() if kk == k)
        K["pooled"][k] = round(d / s, 1) if s else None
    for c in out["classes"]:
        e = K["classes"][c] = {}
        for k in KINDS:
            g = kd.get((c, k))
            e[k] = {"dps": round(g[0] / g[2], 1), "kills": g[2], "seconds": round(g[1])} if g and g[2] >= MIN_STRETCHES else {"dps": K["pooled"][k], "pooled": True, "kills": g[2] if g else 0}
    json.dump(out, open(REBUILT, "w"), indent=1)
    return out


_B = {}
def load(path=None):
    """A benchmark: the one the plays read (PATH) unless another is named (REBUILT, for `deaths`)."""
    path = path or PATH
    if path not in _B:
        if not os.path.exists(path): raise FileNotFoundError(f"{path} is not built: run `python3 npcpower.py bench` (R-460)")
        _B[path] = json.load(open(path))
    return _B[path]


def group(m, ids):
    """A group of players as NPC damage (R-433): {kind: [damage a second together, seconds to kill one]}. Seconds are blank where the damage to kill a kind is not measured."""
    B, out = load(), {}
    cl = [bar_class(m, a) for a in ids]
    for k in KINDS:
        rate = sum(((B["classes"].get(c) or {}).get(k) or {}).get("dps") or B["pooled"][k] or 0 for c in cl)
        need = (B["to_kill"].get(k) or {}).get("damage")
        out[k] = [round(rate, 1), round(need / rate) if need and rate else None]
    return out


def kills(M):
    """Every pit NPC the players killed, as agent numbers (read by `deaths` and by the benchmark's kill rates): [(NPC, its death in s, the killing team,
    the kill's first hit, {player: damage}, the group)] and how many NPC deaths no player killed.

    The kill is the last stretch of the killing team's hits on that NPC before it died, hits no further apart than ON_GAP_S, as the benchmark's
    stretches are cut (an NPC left and come back to is a new stretch: it has healed in between). Its damage is the recorded hits plus gvg.report's degen
    laid over them (R-649, R-661), credited to whoever put it there. Its group is the benchmark's: every player of the killing team who hit it in the
    stretch, and every living team mate within WITH_R of one of them at the stretch's middle, whether he hits or not (a monk on a split), unless he is
    in a fight with enemy players at that second (`fighting`): he counts in that fight, not here. An NPC no
    player of the other team hit in the ON_GAP_S before it died is no kill (the replay kills the losing team's NPCs at once when the match is decided)."""
    m = M.m
    pl, died, out, missed = set(m.PL), {}, [], 0
    hits = collections.defaultdict(list)                 # NPC -> [(second, player, amount)] by players of the other team
    for r in m.o["ev"]:
        if r[0] is None or not isinstance(r[2], int) or r[2] >= len(m.A): continue
        if r[1] == "dt" and m.A[r[2]].get("npc") in KINDS: died.setdefault(r[2], r[0] / 10); continue
        if r[1] != "dm" or not isinstance(r[3], int) or r[3] >= len(m.A): continue
        k, n = m.A[r[3]].get("npc"), (r[5] if len(r) > 5 and isinstance(r[5], (int, float)) else 0)
        if k not in KINDS or n <= 0: continue
        if r[2] in pl and m.A[r[3]].get("team") not in (None, m.team(r[2])): hits[r[3]].append((r[0] / 10, r[2], n))
    dg = collections.defaultdict(list)                   # NPC -> [(second, player, amount)], degen as damage
    for tg, v in m.degen().rows.items():
        if tg >= len(m.A) or m.A[tg].get("npc") not in KINDS: continue
        for u, n, src, _ in v:
            if src in pl and m.A[tg].get("team") not in (None, m.team(src)): dg[tg].append((u, src, n))
    for x, td in sorted(died.items(), key=lambda z: z[1]):
        v = sorted(h for h in hits.get(x, ()) if h[0] <= td + ON_PAD_S)
        if not v or td - v[-1][0] > ON_GAP_S: missed += 1; continue
        t0 = v[-1][0]
        for t, _, _ in reversed(v[:-1]):
            if t0 - t > ON_GAP_S: break
            t0 = t
        tm = m.team(v[-1][1])
        dmg = collections.Counter()
        for t, a, n in v + dg.get(x, []):
            if t0 <= t <= td + ON_PAD_S and m.team(a) == tm: dmg[a] += n
        who = {a for t, a, _ in v if t >= t0 and m.team(a) == tm}
        out.append((x, td, tm, t0, dmg, _group(M, tm, who, (t0 + td) / 2), v[0][0]))
    return out, missed


def _group(M, tm, who, mid_s):
    """A kill's group: the players hitting it, and every living team mate within WITH_R of one of them at the given second who is in no fight with
    enemy players then (`fighting`)."""
    m, mid = M.m, round(mid_s * 10)
    grp = set(who)
    for b in m.PL:
        if b in grp or m.team(b) != tm or not m.alive(m.snap(b, mid)) or fighting(M, b, round(mid_s)): continue
        if any(m.alive(m.snap(h, mid)) and (m.dist(b, h, mid) or WITH_R) < WITH_R for h in who): grp.add(b)
    return grp


MANTRA = 13                 # Mantra of Recovery: the flame sentinels of Burning Isle cast it (the print r8-sentinels.md: 4 to 6 unnamed casters a game)
SENTINELS_END = 480         # 8:00: every sentinel still standing dies then of its own (7:59 to 8:02 in every game that runs that long)
FINISH_S, FINISH_DMG = 25, 20   # a sentinel dying in the last FINISH_S before 8:00 with under FINISH_DMG of player damage was about to die anyway: listed, not counted (the print's rule, Claude's, his to overrule)


def _stretches(v):
    """The killing team's hits on one sentinel, [(second, player, amount)] sorted, cut into stretches by the rule the other NPC kills use (`kills`): hits
    no more than ON_GAP_S apart. [[first hit, last hit, [(second, player, amount)]]]."""
    out = []
    for h in v:
        if out and h[0] - out[-1][1] <= ON_GAP_S: out[-1][1] = h[0]; out[-1][2].append(h)
        else: out.append([h[0], h[0], [h]])
    return out


def sentinel_points(M):
    """The two fighting sentinels' places and whose back path each guards (round 9, step D, mend 2; Fable Analysis 45's read 1, section 2): his hall labels'
    "Flame sentinel" points (`data/maps/labels/167.json`), each given the side whose drawn back-door route passes nearest it (`HallMap.door_routes`).
    [{"pt": (x, y), "side": "A" or "B", "route_d": distance to that route}], or None without a labelled hall or points (said by the caller, R-460)."""
    hall = M.hall
    if hall is None: return None
    from hallmap import _seg_dist
    pts = [tuple(l["pts"][0]) for l in hall.labels if l["kind"] == "point" and l["type"] == "Flame sentinel" and l.get("pts")]
    if not pts: return None
    out = []
    for p in pts:
        near = sorted((min(_seg_dist(p, u, v) for u, v in zip(r, r[1:])), s) for s in "AB" for r in hall.door_routes[s]["back"] if len(r) > 1)
        out.append({"pt": p, "side": near[0][1] if near else None, "route_d": round(near[0][0]) if near else None})
    return out


def sentinels(M):
    """The flame sentinels killed on Burning Isle (round 8, step 4; Fable Analysis 43's read 1, section 4; R-878). A sentinel is an unnamed agent (no NPC
    kind, no player) that casts Mantra of Recovery and is hit by players. Only two a game are ever hit in the opening (the print's keys 32 and 34);
    those two fight back (attacks and Phoenix on the players, in the raw record); the others only cast the Mantra. A sentinel that dies before 8:00
    after player damage is a kill, credited to the team that dealt it the most damage; a finish just before 8:00 is listed with `finish` and not
    counted (its own test, on all player damage: FINISH_S, FINISH_DMG). Each row as `deaths`' rows, kind "sentinel", with no usual and no ratio: there
    is no benchmark for them yet. The sentinels have no track in the replay (no place, no health): the group is read from its players' places alone.

    Round 9, step D (Fable Analysis 45's read 1, section 2):
      mend 1  the killing team's hits are read in stretches, by the rule the other NPC kills use (`_stretches`: hits no more than ON_GAP_S apart).
              `t0` is the start of the last stretch, the kill, as in `kills`; `first_hit` (that team's first hit on it in the match) is kept beside it.
              `stretches`: [{t0, t1 (its last hit, or the death for the last), who (its hitters), main_team, main_team_s}]. What it cost the main team
              (R-1143: "looses a bit of time from mainteam") is `main_team_s`: each stretch's seconds times its group's players in the main team at its
              start, summed; `main_team` the players in the main team in any stretch. `with` and `classes` are the kill's group (the last stretch's).
      mend 2  `point`: the label point of the sentinel (`sentinel_points`), from where the kill's hitters stood at their hits (the middle of their
              places): a game's kills are given the points together, the pairing with the least summed distance (two kills, two points); `point_d`
              the distance; `guards`: the tag of the team whose back path it stands on (the side of the nearest back-door route). None with
              `point_why` where not read (a finish is not placed)."""
    m, out = M.m, []
    cast = {r[2] for r in m.o["ev"] if r[1] in ("ca", "cs") and isinstance(r[2], int) and r[2] < len(m.A) and len(r) > 4 and r[4] == MANTRA}
    sent = {a for a in cast if not m.A[a].get("player") and not m.A[a].get("npc")}
    if not sent: return None
    pl, died, hits = set(m.PL), {}, collections.defaultdict(list)
    for r in m.o["ev"]:
        if r[0] is None or not isinstance(r[2], int): continue
        if r[1] == "dt" and r[2] in sent: died.setdefault(r[2], r[0] / 10); continue
        if r[1] == "dm" and r[3] in sent and r[2] in pl and len(r) > 5 and isinstance(r[5], (int, float)) and r[5] > 0: hits[r[3]].append((r[0] / 10, r[2], r[5]))
    for tg, v in m.degen().rows.items():
        if tg in sent:
            for u, n, src, _ in v:
                if src in pl: hits[tg].append((u, src, n))
    name = lambda a: f"{m.tag[m.team(a)]} {m.roles[a]}"
    PTS = sentinel_points(M)
    side_tag = {M.st.side.get(tm): m.tag[tm] for tm in M.st.teams}
    for x, td in sorted(died.items(), key=lambda z: z[1]):
        v = sorted(h for h in hits.get(x, ()) if h[0] <= td)
        if td >= SENTINELS_END or not v: continue
        by = collections.Counter()
        for t, a, n in v: by[m.team(a)] += n
        tm = by.most_common(1)[0][0]
        dmg = collections.Counter()
        for t, a, n in v:
            if m.team(a) == tm: dmg[a] += n
        S_ = _stretches([h for h in v if m.team(h[1]) == tm])
        S_[-1][1] = td                                          # the kill runs to the death
        t0 = S_[-1][0]
        kw = {a for _, a, n in S_[-1][2] if n > 0}
        grp = _group(M, tm, kw or {a for a in dmg if dmg[a] > 0}, (t0 + td) / 2)
        row = {"kind": "sentinel", "owner": None, "by": m.tag.get(tm), "t": round(td, 1), "t0": round(t0, 1), "seconds": round(td - t0, 1),
               "first_hit": round(min(t for t, a, _ in v if m.team(a) == tm), 1), "damage": round(sum(dmg.values())),
               "who": [[name(a), round(n)] for a, n in dmg.most_common() if n > 0],
               "with": sorted(name(a) for a in grp if a not in kw), "classes": sorted(bar_class(m, a) for a in grp),
               "rate": None, "usual": None, "usual_whole": None, "ratio": None, "agent": m.A[x].get("k")}
        if len(by) > 1: row["other_team_damage"] = {m.tag.get(t_): round(n) for t_, n in by.items() if t_ != tm}
        if td >= SENTINELS_END - FINISH_S and sum(by.values()) < FINISH_DMG: row["finish"] = True
        # mend 1: what it cost the main team, stretch by stretch (R-1143)
        st_rows, main_all, cost = [], set(), 0.0
        for s0, s1, hs in S_:
            who = {a for _, a, n in hs if n > 0}
            g = _group(M, tm, who, (s0 + s1) / 2) if who else set()
            u = min(int(s0) - int(s0) % SPLIT_STEP, M.T)
            main = [a for a in g if a in M.main_team(tm, u)]
            secs = max(s1 - s0, 0.0)
            main_all.update(main); cost += len(main) * secs
            st_rows.append({"t0": round(s0, 1), "t1": round(s1, 1), "who": sorted(name(a) for a in who), "main_team": sorted(name(a) for a in main),
                            "main_team_s": round(len(main) * secs, 1)})
        row["stretches"] = st_rows
        row["main_team"] = sorted(name(a) for a in main_all); row["main_team_s"] = round(cost, 1)
        # mend 2: where the kill's hitters stood (the middle of their places at their hits); the point is given below, over the game's kills together
        ps = [M.P[a][min(max(int(t), 0), M.T)] for t, a, n in S_[-1][2] if n > 0 and M.P[a][min(max(int(t), 0), M.T)]]
        row["_c"] = (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps)) if ps else None
        out.append(row)
    # mend 2: each kill its label point. The hitters stand at casting or bow range, so the nearest point alone can give one point to both kills of a
    # game (RACK v OG); the game's two sentinels are two points, so its kills are given the points together, the pairing with the least summed distance
    # to where their hitters stood (decided by Claude: no threshold). A finish is not placed.
    import itertools
    for r in out:
        r.update(point=None, point_d=None, guards=None, point_why=None)
        if not PTS: r["point_why"] = "no Flame sentinel points in the hall's labels (or no labelled hall)"
        elif r.get("finish"): r["point_why"] = "a finish, not counted: not placed"
        elif r["_c"] is None: r["point_why"] = "no place for any hitter of the kill"
    K = [r for r in out if r["point_why"] is None]
    if K:
        if len(K) <= len(PTS):
            pick = min(itertools.permutations(range(len(PTS)), len(K)), key=lambda pm: sum(math.dist(PTS[j]["pt"], r["_c"]) for r, j in zip(K, pm)))
        else: pick = [min(range(len(PTS)), key=lambda j: math.dist(PTS[j]["pt"], r["_c"])) for r in K]
        for r, j in zip(K, pick):
            r.update(point=list(PTS[j]["pt"]), point_d=round(math.dist(PTS[j]["pt"], r["_c"])), guards=side_tag.get(PTS[j]["side"]))
    for r in out: r.pop("_c", None)
    return out


PATH_SENTINELS = 2          # the sentinels on the back path: only two a game are ever hit (keys 32 and 34 in all 35 December games of the print)


def sentinel_splits(M, S):
    """Each split out by the back door before 8:00 on Burning Isle, and the sentinels dead or alive then (R-1143, his words: the sentinels "make it
    more difficult to run through the back path until they are dead, limiting split options"). A split is the engine's split attempt (`attempts`,
    kind "split") whose way in is the enemy's back door (the door it comes to), starting before 8:00. Each row: {team, t0 (the split's start), who,
    sentinels_dead (the kills before it: which sentinel, by whom, when; a finish is no kill), sentinels_alive (of the PATH_SENTINELS)}.
    Round 9, step D (Fable Analysis 45's read 1, section 2):
      mend 2  `path`: the sentinel on this split's own path, the one guarding the back path of the team it splits on (`guards`, from `sentinels`):
              {agent, state, by, t}. state "alive" (not killed by the split's start, nor on the way); "cleared before" (killed before the split
              started, by another group or earlier); "killed on the way out" (mend 3); None with `path_why` where no kill or label says which.
      mend 3  "killed on the way out": the split's own players killed it inside the split, its death in the split's span [t0, t1] by its team with
              one or more of the kill's hitters among the split's players (RACK v OG 0:27: the four who split by the back door are the four who
              kill sentinel 34). Nothing reads it (R-496)."""
    m, out = M.m, []
    dead = [r for r in S if not r.get("finish")]
    for x in M.attempts():
        if x.get("kind") != "split" or x.get("way") != "back door" or x["t0"] >= SENTINELS_END: continue
        tm = x.get("tm"); team = x.get("team") or m.tag.get(tm)
        who = sorted(f"{m.tag[m.team(a)]} {m.roles[a]}" for a in x.get("ids") or ())
        d = [{"agent": r["agent"], "by": r["by"], "t": r["t"]} for r in dead if r["t"] <= x["t0"]]
        row = {"team": team, "t0": x["t0"], "who": who, "sentinels_dead": d, "sentinels_alive": max(PATH_SENTINELS - len({z["agent"] for z in d}), 0)}
        foe_tag = m.tag.get(3 - tm) if tm in (1, 2) else None
        mine = [r for r in dead if r.get("guards") is not None and r["guards"] == foe_tag]
        unread = [r for r in dead if r.get("guards") is None and r["t"] <= x.get("t1", x["t0"])]
        if foe_tag is None: row.update(path=None, path_why="the split's team is not read")
        elif not mine and unread: row.update(path=None, path_why="a sentinel killed by then is not placed (" + (unread[0].get("point_why") or "no point") + ")")
        elif not mine: row.update(path={"agent": None, "state": "alive", "by": None, "t": None}, path_why=None)
        else:
            r = min(mine, key=lambda r: r["t"])
            kill_hitters = set((r.get("stretches") or [{}])[-1].get("who") or ())
            if r["t"] < x["t0"]: state = "cleared before"
            elif r["t"] <= x.get("t1", x["t0"]) and r["by"] == team and kill_hitters & set(who): state = "killed on the way out"
            else: state = "alive"
            row.update(path={"agent": r["agent"], "state": state, "by": r["by"], "t": r["t"]}, path_why=None)
        out.append(row)
    return out


def kill_rate(cls, k, B=None):
    """Damage a second one player of a class adds to a group while it kills one NPC of a kind (the benchmark's `kills`; pooled under the floor)."""
    B = B or load(REBUILT)
    return ((B["kills"]["classes"].get(cls) or {}).get(k) or {}).get("dps") or B["kills"]["pooled"][k] or 0


def deaths(M):
    """Every pit NPC killed by players (round 8, job C; Fable Analysis 42's read 6, section 2): how fast it fell against what the same bars usually
    take. Stored by NPC death, not by play, so it waits on nobody's reading of who is on a split; no play reads it (R-496). The kill and its group
    are `kills`.

    The usual is measured on kills alone (the benchmark's `kills`: the rate a class adds to a group over the stretches that ended in a kill), not on
    every stretch spent on NPCs: those take in pokes and NPCs left half dead, and read every kill as fast (a middle ratio near 0.6 on the development
    set). The usual seconds are this kill's damage over the group's summed kill rate, so an NPC already hurt, or healed while it is hit, does not
    read as fast or slow: only the pace does. `usual_whole` is the benchmark's damage to kill one over the same rate. The ratio is the seconds taken
    over the usual: above 1 slow, below 1 fast; a kill under a second is read as one second.

    Each row: {kind, owner (the NPC's team), by (the killing team), t (its death, s), t0 (the kill's first hit), seconds, first_hit (that team's first
    hit on it in the match), damage, who ([[player, damage]], by damage), with (the group's players who did no damage), classes (the group's bar
    classes), rate (the group's kill rate together), usual, usual_whole, ratio}."""
    m, B, out = M.m, load(REBUILT), []
    name = lambda a: f"{m.tag[m.team(a)]} {m.roles[a]}"
    K, missed = kills(M)
    for x, td, tm, t0, dmg, grp, first in K:
        k, cl = m.A[x]["npc"], sorted(bar_class(m, a) for a in grp)
        rate, dam, secs = sum(kill_rate(c, k, B) for c in cl), sum(dmg.values()), round(td - t0, 1)
        need = (B["to_kill"].get(k) or {}).get("damage")
        usual = round(dam / rate, 1) if rate else None
        out.append({"kind": k, "owner": m.tag.get(m.A[x].get("team")), "by": m.tag.get(tm), "t": round(td, 1), "t0": round(t0, 1), "seconds": secs,
                    "first_hit": round(first, 1), "damage": round(dam),
                    "who": [[name(a), round(n)] for a, n in dmg.most_common() if n > 0],
                    "with": sorted(name(a) for a in grp if dmg[a] <= 0), "classes": cl, "rate": round(rate, 1), "usual": usual,
                    "usual_whole": round(need / rate, 1) if need and rate else None,
                    "ratio": round(max(secs, 1) / usual, 2) if usual else None})
    S = sentinels(M)
    extra = {} if S is None else {"sentinel_splits": sentinel_splits(M, S)}       # Burning Isle only: the splits out by the back door before 8:00
    out = sorted(out + (S or []), key=lambda r: r["t"])
    return {"deaths": out, "not_by_players": missed, **extra,
            "note": "NPCs killed fast or slow (npcpower.deaths): seconds from the kill's first hit to the death against the seconds the same group of bars "
                    "usually takes to put that damage on that kind of NPC (the benchmark's kill rates); ratio above 1 slow. No play reads it (R-496)."}


def show(path=None):
    B = load(path or REBUILT)
    print(f"NPC damage by kind of bar, {B['matches']} matches. Damage a second added by one player of a class to a group that is on that kind of NPC; * = the pooled rate (under {B['floor']} stretches).")
    print(f"{'':28} {'players':>7}  " + "  ".join(f"{k.replace('_', ' '):>12}" for k in KINDS))
    for c, e in B["classes"].items():
        print(f"{c:28} {e['players']:7}  " + "  ".join(f"{(str(e[k]['dps']) + ('*' if e[k].get('pooled') else '')):>12}" for k in KINDS))
    print(f"{'all classes pooled':28} {'':7}  " + "  ".join(f"{str(B['pooled'][k]):>12}" for k in KINDS))
    if "kills" in B:                                   # the old benchmark (PATH) has no kill rates
        print(f"\nWhile killing one (npcpower.deaths reads these): damage a second added by one player of a class to the group that kills it.")
        for c, e in B["kills"]["classes"].items():
            print(f"{c:28} {'':7}  " + "  ".join(f"{(str(e[k]['dps']) + ('*' if e[k].get('pooled') else '')):>12}" for k in KINDS))
        print(f"{'all classes pooled':28} {'':7}  " + "  ".join(f"{str(B['kills']['pooled'][k]):>12}" for k in KINDS))
    print(f"{'damage to kill one (middle)':28} {'':7}  " + "  ".join(f"{(str(B['to_kill'][k]['damage']) + ' (' + str(B['to_kill'][k]['n']) + ')') if k in B['to_kill'] else '':>12}" for k in KINDS))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__)
    elif a[0] == "bench": bench(); show()
    elif a[0] == "show": show(PATH if a[1:] == ["old"] else None)
    elif a[0] == "deaths":
        from replaylib import Match
        D = deaths(_moments(Match.from_branch(a[1])))
        for x in D["deaths"]:
            print(f"{int(x['t'] // 60)}:{int(x['t'] % 60):02d} {x['by']} kill {x['owner']}'s {x['kind']} in {x['seconds']} s, usual {x['usual']} s, ratio {x['ratio']}; ",
                  ", ".join(f"{p} {n}" for p, n in x["who"]), ("| with " + ", ".join(x["with"])) if x["with"] else "")
        print("not killed by players:", D["not_by_players"])
    else:
        from replaylib import Match
        m = Match.from_branch(a[0])
        for tm in (1, 2):
            ids = [x for x in m.PL if m.team(x) == tm]
            print(m.tag[tm], {m.roles[x]: bar_class(m, x) for x in ids})
            print("   as a group:", {k: v for k, v in group(m, ids).items()})
