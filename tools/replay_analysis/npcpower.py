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
split adds almost nothing to how fast it kills, and the rate says so. Kept beside it: the rate while the player is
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
import collections, json, os, statistics, sys
from common import REPO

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


def match_rows(rid):
    """One match: per player his class and, per kind of NPC, [damage, seconds on it, stretches]; and per NPC that died, its kind and the damage recorded on it."""
    from replaylib import Match
    m = Match.from_branch(rid)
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
                if b in there or m.team(b) != tm or not m.alive(m.snap(b, mid)): continue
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
    for x, td, tm, t0, dmg, grp, _ in kills(m)[0]:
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


def kills(m):
    """Every pit NPC the players killed, as agent numbers (read by `deaths` and by the benchmark's kill rates): [(NPC, its death in s, the killing team,
    the kill's first hit, {player: damage}, the group)] and how many NPC deaths no player killed.

    The kill is the last stretch of the killing team's hits on that NPC before it died, hits no further apart than ON_GAP_S, as the benchmark's
    stretches are cut (an NPC left and come back to is a new stretch: it has healed in between). Its damage is the recorded hits plus gvg.report's degen
    laid over them (R-649, R-661), credited to whoever put it there. Its group is the benchmark's: every player of the killing team who hit it in the
    stretch, and every living team mate within WITH_R of one of them at the stretch's middle, whether he hits or not (a monk on a split). An NPC no
    player of the other team hit in the ON_GAP_S before it died is no kill (the replay kills the losing team's NPCs at once when the match is decided)."""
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
        mid = round((t0 + td) / 2 * 10)
        grp = set(who)
        for b in m.PL:
            if b in grp or m.team(b) != tm or not m.alive(m.snap(b, mid)): continue
            if any(m.alive(m.snap(h, mid)) and (m.dist(b, h, mid) or WITH_R) < WITH_R for h in who): grp.add(b)
        out.append((x, td, tm, t0, dmg, grp, v[0][0]))
    return out, missed


def kill_rate(cls, k, B=None):
    """Damage a second one player of a class adds to a group while it kills one NPC of a kind (the benchmark's `kills`; pooled under the floor)."""
    B = B or load(REBUILT)
    return ((B["kills"]["classes"].get(cls) or {}).get(k) or {}).get("dps") or B["kills"]["pooled"][k] or 0


def deaths(m):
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
    B, out = load(REBUILT), []
    name = lambda a: f"{m.tag[m.team(a)]} {m.roles[a]}"
    K, missed = kills(m)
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
    return {"deaths": out, "not_by_players": missed,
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
        D = deaths(Match.from_branch(a[1]))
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
