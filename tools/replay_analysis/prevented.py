"""Damage prevented, hit by hit (R-1213: "We really need those included over each fight as that is a very important measurement").

gvg.report gives damage prevented over a match, by skill, and over the three seconds of a spike, never over a fight. This reads each prevented hit from the
stored replay, with its second, so it can be added up over any stretch; where a fight is cut is the report's setting, and nothing here knows a fight.

    from prevented import record, total
    record(m)                              {"events": [...], "marks": {...}, "usual": {...}}
    total(rec, t0, t1, team=, on=, who=)   the damage prevented and the blocks between two seconds (`block` "usual", or "flat" to set beside gvg.report)
    python3 prevented.py <report id>       a match's totals by caster and skill beside gvg.report's
    python3 prevented.py check [n]         the development set's team totals beside gvg.report's

An event: {t, team, who, on, skill, what, n} and, where they apply, `by`, `flat`, `mark`, `odds`
    t our second (one decimal) · team and who the caster's · on the player saved, or the Guild Lord · skill its id · by the attacker
    what  "prevented"   a hit made smaller or turned into health; n the damage prevented
          "block"       an attack blocked; n what that attacker's attack usually hits for (Denning, 15 December: "Their usual hit"); `flat` 36, gvg.report's worth of
                        any block, kept as the check against its totals
          "to nothing"  a hit Shielding Hands, Aura of Faith or Shield of Absorption took down to 0; n None, since how big it was cannot be seen
          "hit under Protective Spirit"   n 1 a hit: a count, never damage
          "Aegis"       n the seconds it was on him, t its start: never damage
    mark  "usual rank"  the observer did not read the caster's Protection Prayers; USUAL_RANK is used (gvg.report credits 0 there)
          "inferred"    a block read from an attack that went off and did no damage while the block was up. Some are ordinary misses, so it
                        carries `odds`, the chance that it was a block: the skill's own chance to block against how often that attacker's attacks do
                        nothing on players with no block up this match. `total` counts it at its odds. Shield Guardian's blocks need none: the replay
                        shows it end on each one

How each is read (the probe and the counts: ENGINE_NOTES, this reading's section)
    Shielding Hands        its reduction at the caster's rank, each hit that still did damage while it was on him
    Aura of Faith          the hit that landed, worked back from its % at the caster's rank
    Shield of Absorption   5, then 10, then 15 and so on, hit by hit while it is on him
    Reversal of Fortune, Life Sheath   the health it gave as a hit set it off, with the fifth a Deep Wound takes off healing put back
    Shield Guardian        one block each time the replay shows it end on a block
    Guardian and the rest  an attack that went off with no damage on a player with the block up. Not one that was stopped, that a Blind attacker made, or
                           that he left (he began the next thing before it could land)
Not read: prots on a team's knights, archers and footmen (no prot on them is stored); gvg.report's match totals hold them.
The usual hit   the middle one of that attacker's hits this match with that attack skill (a plain attack: his plain attacks), on players, or on a Lord for a
                block on a Lord, where no prot on the target made the hit smaller. Under FEW of those: all his attacks; under FEW again, or an attacker the
                replay does not show: every attack of the match. `usual` on the record counts the blocks resting on each
A vampiric weapon's life steal (3 or 5 health, at the same moment as the hit itself) is no hit of its own: gvg.report counts none of it."""
import bisect, collections, json, os, re, statistics, sys
from common import REPO, skill_row

FEW = 3                   # hits before a usual hit is read from them
BLOCK_WORTH = 36          # gvg.report's flat worth of a blocked attack (casting.py checks it)
USUAL_RANK = {"Shielding Hands": 14, "Aura of Faith": 14, "Reversal of Fortune": 13, "Life Sheath": 14}      # the median Protection Prayers of the casters whose rank was read
STEAL = (3, 5)            # a vampiric weapon's life steal a hit, one-handed and two-handed
SEEN = 20                 # attacks on players with no block up before an attacker's own miss rate is used, else that of everyone in the match
FLIGHT = 25               # tenths: the longest an attack's damage comes after it was begun
BLOCKS = {"Guardian", "Lightning Reflexes", "Protector's Defense", "Frenzied Defense", "Shield of Deflection", "Displacement", "Weapon of Warding",
          "Disciplined Stance", "Attacker's Insight", "Magnetic Surge", "Magnetic Aura", "Bonetti's Defense", "Pensive Guardian", "Distortion",
          "Whirling Defense", "Dodge", "Zojun's Haste"}                                      # every skill gvg.report credits with a block, Shield Guardian and Aegis apart
_plain = lambda n: re.sub(r"[^a-z]", "", re.sub(r"\s*\(?PvP\)?$", "", n or "").lower())
_NAME = {_plain(n): n for n in BLOCKS | set(USUAL_RANK) | {"Shield Guardian", "Shield of Absorption", "Protective Spirit", "Aegis"}}


def _prog(name, sid, what):
    row = skill_row(sid, name)
    return next((p["values"] for p in (row or {}).get("prog") or [] if p["name"] == what), None)


_RK = {}
def ranks(m):
    """{agent: his Protection Prayers} where the observer read it (data/matches, by team and party slot)."""
    rid, day = m.o["meta"].get("id"), None
    import datetime
    if m.o["meta"].get("started"): day = datetime.datetime.fromtimestamp(m.o["meta"]["started"] / 1000, datetime.timezone.utc).strftime("%Y-%m")
    if day not in _RK:
        p = os.path.join(REPO, "data", "matches", f"{day}.json")
        d = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else []
        _RK[day] = {x["id"]: x for x in (d if isinstance(d, list) else d.get("matches", []))}
    ps = {(p["team"], p["pos"]): (p.get("attrs") or {}).get("Protection Prayers") for p in (_RK[day].get(rid) or {}).get("players", ())}
    return {a: ps.get((m.team(a), m.A[a].get("slot"))) for a in m.PL}


def _steals(m):
    """The rows of `ev` that are a vampiric weapon's life steal: STEAL health, armour ignoring, with a weapon hit of the same attacker on the same player at the same moment."""
    hits = {(e[0], e[2], e[3]) for e in m.o["ev"] if e[1] == "dm" and len(e) > 6 and e[6] != "armor_ignoring"}
    return {id(e) for e in m.o["ev"] if e[1] == "dm" and len(e) > 6 and e[6] == "armor_ignoring" and round(e[5] or 0) in STEAL and (e[0], e[2], e[3]) in hits}


def _attacks(m, steals):
    """Every attack that went off, as [attacker, target, skill or None, second it landed or would have (tenths), damage or None where it did none]."""
    kind = {}
    def attack(s):
        if s not in kind: kind[s] = "Attack" in str((skill_row(s, m.sk(s)) or {}).get("type"))
        return kind[s]
    own = collections.defaultdict(list)
    for e in m.o["ev"]:
        if e[0] is not None and e[2] is not None and e[1] in ("at", "af", "as", "cs", "ca", "cf", "cx", "ir", "dm"): own[e[2]].append(e)
    out = []
    for a, L in own.items():
        S = []                                                            # begun, target, skill, finished, (second, damage), stopped
        for e in L:
            if e[1] == "at" or (e[1] == "cs" and attack(e[4])): S.append([e[0], e[3], e[4], None, None, False])
            elif not S: continue
            elif e[1] in ("as", "cx", "ir"):
                if S[-1][3] is None: S[-1][5] = True
            elif e[1] in ("af", "cf"):
                if S[-1][3] is None: S[-1][3] = e[0]
            elif e[1] == "dm":
                if id(e) in steals: continue
                for z in S[:-4:-1]:
                    if z[1] == e[3] and z[0] + 2 <= e[0] <= z[0] + FLIGHT:
                        if z[4] is None: z[4] = (e[0], e[5] or 0)
                        break
        lag = [z[4][0] - z[0] for z in S if z[4]]
        lag = statistics.median(lag) if lag else 7
        begun = sorted(e[0] for e in L if e[1] in ("at", "cs", "ca", "as", "cx", "ir"))
        for z in S:
            if z[1] is None: continue
            if z[4]: out.append([a, z[1], z[2], z[4][0], z[4][1]]); continue
            if z[5]: continue
            t = z[3] if z[3] is not None else z[0] + lag
            k = bisect.bisect_right(begun, z[0])
            if z[3] is None and k < len(begun) and begun[k] < t - 1: continue       # he began something else before it could land
            out.append([a, z[1], z[2], t, None])
    return out


_CH = {}
def _chance(name, sid):
    """The skill's own chance to block, from its words (1 where it names none: it blocks every attack it covers)."""
    if sid not in _CH:
        g = re.search(r"(\d+)(?:\.\.(\d+))?% chance to block", (skill_row(sid, name) or {}).get("desc") or "")
        _CH[sid] = int(g[2] or g[1]) / 100 if g else 1.0
    return _CH[sid]


def record(m):
    ev, rk, steals, out = m.o["ev"], ranks(m), _steals(m), []
    up = collections.defaultdict(list)                                    # (player, skill name): [start, end, caster, skill id, how it ended]
    blind, wound = collections.defaultdict(list), collections.defaultdict(list)
    nm = {}
    lords = {e[5] for e in m.extras().o.get("lord_effects") or ()}             # gvg.report's own effects on each Guild Lord; on its other NPCs none is stored
    for e in list(m.o.get("effects") or ()) + list(m.extras().o.get("lord_effects") or ()):
        if e[0] is None: continue
        end = e[1] if e[1] is not None else 1e9
        if e[2] == "c" and len(e) < 8: continue
        if e[2] == "c":
            c = str(e[7] or "").lower()
            if c.startswith("blind"): blind[e[5]].append((e[0], end))
            elif c.startswith("deep"): wound[e[5]].append((e[0], end))
            continue
        if e[3] not in nm: nm[e[3]] = _NAME.get(_plain(m.sk(e[3])))
        if nm[e[3]] and (e[5] in m.PL or (e[5] in lords and len(e) < 8)): up[e[5], nm[e[3]]].append((e[0], end, e[4], e[3], str(e[6] or "")))
    on_at = lambda L, t: any(s <= t <= e for s, e in L)
    T = lambda t: round(t / 10, 1)

    def put(t, iv, on, what, n, **k):
        out.append({"t": T(t), "team": m.team(iv[2]) or m.team(on), "who": iv[2], "on": on, "skill": iv[3], "what": what, "n": n,
                    **{a: b for a, b in k.items() if b is not None}})

    def rank(name, iv):
        r = rk.get(iv[2])
        return (USUAL_RANK[name], "usual rank") if r is None else (r, None)

    def worth(name, what, iv):
        (r, mark), v = rank(name, iv), _prog(name, iv[3], what)
        return v[min(max(r, 0), len(v) - 1)], mark

    # hits made smaller
    soak = collections.Counter()
    for e in ev:
        if e[1] != "dm" or e[0] is None or e[3] is None or e[2] == e[3]: continue
        n, t, b = e[5] or 0, e[0], e[3]
        if id(e) in steals: continue
        for name in ("Shielding Hands", "Aura of Faith", "Shield of Absorption"):
            c = [iv for iv in up.get((b, name), ()) if iv[0] < t <= iv[1]]
            if not c: continue
            iv = max(c)                                                   # the last one put on him
            if name == "Shield of Absorption":
                soak[b, iv[0]] += 1; v, mark = 5 * soak[b, iv[0]], None
            elif name == "Shielding Hands": v, mark = worth(name, "Damage reduction", iv)
            else:
                p, mark = worth(name, "% less damage", iv); v = n * p / (100 - p)
            if n: put(t, iv, b, "prevented", round(v, 1), by=e[2], mark=mark)
            else: put(t, iv, b, "to nothing", None, by=e[2])
        for iv in up.get((b, "Protective Spirit"), ()):
            if iv[0] < t <= iv[1]: put(t, iv, b, "hit under Protective Spirit", 1, by=e[2]); break

    # hits turned into health: the heal as the skill is set off. His Divine Favor for the cast lands beside it when he puts the next one on at once, so a heal
    # of his Divine Favor's size is taken only where it is the only one
    heals, favor = collections.defaultdict(list), collections.defaultdict(collections.Counter)
    for e in ev:
        if e[1] == "hl" and e[5]: heals[e[2], e[3]].append((e[0], e[5])); favor[e[2]][round(e[5])] += 1
    favor = {a: c.most_common(1)[0][0] for a, c in favor.items()}
    def turned(iv, b, name, alone=True):
        cap, mark = worth(name, "Maximum healing", iv)
        dw = on_at(wound[b], iv[1])
        f = favor.get(iv[2], 0) * (.8 if dw else 1)
        h = [(abs(n - f) < 1, abs(t - iv[1]), -n, n) for t, n in heals[iv[2], b] if abs(t - iv[1]) <= 1 and n <= cap + 1]
        if not h or (not alone and (len(h) < 2 or min(h)[0])): return
        n = min(h)[3]
        put(iv[1], iv, b, "prevented", round(min(n / .8, cap) if dw else n, 1), mark=mark)
    for (b, name), L in list(up.items()):
        if name in ("Reversal of Fortune", "Life Sheath"):
            for iv in L:
                if "proc" in iv[4]: turned(iv, b, name)
    # one set off in the moment it landed is on no list of effects: told by its cast, and a second heal of his beside his Divine Favor
    casting = {}
    for e in ev:
        if e[0] is None or e[2] is None: continue
        if e[1] == "cs": casting[e[2]] = e
        elif e[1] in ("cx", "ir"): casting.pop(e[2], None)
        elif e[1] == "cf" and e[2] in casting:
            c = casting.pop(e[2]); name = _NAME.get(_plain(m.sk(c[4]))) if c[4] else None
            b = c[3] if c[3] is not None else e[2]
            if name in ("Reversal of Fortune", "Life Sheath") and not any(iv[2] == e[2] and abs(iv[0] - e[0]) <= 5 for iv in up.get((b, name), ())):
                turned((e[0], e[0], e[2], c[4], "proc"), b, name, alone=False)

    # blocks
    A = _attacks(m, steals)
    hit, basis = collections.defaultdict(list), collections.Counter()
    smaller = lambda b, t: any(iv[0] < t <= iv[1] for name in ("Shielding Hands", "Aura of Faith", "Shield of Absorption") for iv in up.get((b, name), ()))
    ground = lambda b: "player" if b in m.PL else "Lord" if b in lords else "other"
    for a, b, s, t, n in A:
        if not n or smaller(b, t): continue
        g = ground(b)
        for k in ((a, s, g), (a, "any", g), ("any", "any", g)): hit[k].append(n)
    def usual(a, s, b):
        g = ground(b)
        for k, w in (((a, s, g), "that attack of his"), ((a, "any", g), "all his attacks"), (("any", "any", g), "every attack of the match")):
            if a is None and k[0] is None: continue
            if len(hit.get(k) or ()) >= FEW: basis[w] += 1; return round(statistics.median(hit[k]), 1)
        basis["36, no hits to read"] += 1
        return BLOCK_WORTH
    none = sorted((x for x in A if x[4] is None), key=lambda x: x[3])
    taken = set()
    for (b, name), L in up.items():
        if name != "Shield Guardian": continue
        for iv in L:
            if "block_proc" not in iv[4]: continue
            c = [(abs(x[3] - iv[1]), k) for k, x in enumerate(none) if x[1] == b and k not in taken and abs(x[3] - iv[1]) <= 4]
            x = none[min(c)[1]] if c else None
            if c: taken.add(min(c)[1])
            put(iv[1], iv, b, "block", usual(x[0] if x else None, x[2] if x else None, b), flat=BLOCK_WORTH, by=x and x[0])
    blocks_up = lambda b, t: [(iv, name) for name in BLOCKS for iv in up.get((b, name), ()) if iv[0] <= t <= iv[1]]
    free = collections.defaultdict(lambda: [0, 0])                        # how often his attacks do nothing on a player with no block up: [attacks, no damage]
    for a, b, s, t, n in A:
        if on_at(blind[a], t) or blocks_up(b, t): continue
        for k in (a, "all"): free[k][0] += 1; free[k][1] += n is None
    miss = lambda a: (lambda v: v[1] / max(v[0], 1))(free[a] if free[a][0] >= SEEN else free["all"])
    for k, (a, b, s, t, _) in enumerate(none):
        if k in taken or on_at(blind[a], t): continue
        c = blocks_up(b, t)
        if not c: continue
        iv, name = min(c, key=lambda x: x[0][:2]); p = _chance(name, iv[3])
        put(t, iv, b, "block", usual(a, s, b), flat=BLOCK_WORTH, by=a, mark="inferred", odds=round(p / (p + (1 - p) * miss(a)), 2))

    for (b, name), L in up.items():
        if name == "Aegis":
            for iv in L: put(iv[0], iv, b, "Aegis", round((min(iv[1], iv[0] + 100) - iv[0]) / 10, 1))
    out.sort(key=lambda e: (e["t"], str(e["who"]), str(e["on"]), e["skill"], e["what"]))
    return {"events": out, "marks": dict(collections.Counter(e["mark"] for e in out if e.get("mark"))), "usual": dict(basis)}


def stored(m, over=None):
    """`record` up to the second the match was over, as it is kept on the match's record (`facts3.add`, `prevented`)."""
    R = record(m)
    R["events"] = [e for e in R["events"] if e["t"] >= 0 and (over is None or e["t"] <= over)]
    R["marks"] = dict(collections.Counter(e["mark"] for e in R["events"] if e.get("mark")))
    return R


def total(rec, t0=-1e9, t1=1e9, team=None, on=None, who=None, block="usual"):
    """{"prevented", "blocks"} over a stretch: the hits made smaller or turned into health, and the blocks at what the attack usually hits for ("usual") or at 36 ("flat")."""
    n = blocks = 0
    for e in rec["events"]:
        if not t0 <= e["t"] <= t1 or (team is not None and e["team"] != team) or (on is not None and e["on"] != on) or (who is not None and e["who"] != who): continue
        if e["what"] == "prevented": n += e["n"]
        elif e["what"] == "block": o = e.get("odds", 1); blocks += o; n += o * e["flat" if block == "flat" else "n"]
    return {"prevented": round(n, 1), "blocks": round(blocks, 1)}


def _beside(m):
    """{(caster, skill name, "block" or "prevented"): [ours, gvg.report's]}: its match totals by caster and skill (the file beside the replay), rank-unknown rows apart under `None`."""
    R, rows = record(m), collections.defaultdict(lambda: [0.0, 0.0])
    unknown = {(e["who"], _plain(m.sk(e["skill"]))) for e in R["events"] if e.get("mark") == "usual rank" and _plain(m.sk(e["skill"])) in ("shieldinghands", "auraoffaith")}
    for e in R["events"]:
        if e["what"] in ("prevented", "block"): rows[e["who"], _plain(m.sk(e["skill"])), e["what"]][0] += e.get("flat", e["n"]) * e.get("odds", 1)
    for a, L in (m.extras().o.get("skills") or {}).items():
        for q in L:
            n = _plain(m.sk(q[1]))
            if n == "aegis" or n not in _NAME: continue
            if q[5]: rows[int(a), n, "block"][1] += BLOCK_WORTH * q[5]
            elif q[11]: rows[int(a), n, "prevented"][1] += q[11]
    return {(k if (k[0], k[1]) not in unknown else (k[0], k[1], "rank unknown")): v for k, v in rows.items()}, R


if __name__ == "__main__":
    from replaylib import Match
    if len(sys.argv) > 1 and sys.argv[1] != "check":
        m = Match.from_branch(sys.argv[1]); rows, R = _beside(m)
        print("caster, skill, kind: ours, gvg.report's")
        for (a, n, w), v in sorted(rows.items(), key=lambda kv: -kv[1][1]): print(f"  {m.tag.get(m.team(a))} {m.roles.get(a) if isinstance(m.roles, dict) else m.roles[a]}: {_NAME[n]} ({w}): {v[0]:.0f}, {v[1]:.0f}")
        print("marks:", R["marks"])
    else:
        dev = json.load(open(os.path.join(REPO, "data", "model", "dev_set.json"), encoding="utf-8"))
        ids = re.findall(r"[0-9a-f]{8}-[0-9a-f-]{27}", json.dumps(dev)); ids = list(dict.fromkeys(ids))[:int(sys.argv[2]) if len(sys.argv) > 2 else None]
        S = collections.defaultdict(list)
        for i in ids:
            m = Match.from_branch(i); t = collections.defaultdict(lambda: [0.0, 0.0])
            for (a, n, w), v in _beside(m)[0].items():
                for k in (0, 1): t[m.team(a), n, w][k] += v[k]
            for (tm, n, w), v in t.items(): S[_NAME[n], w].append(v)
        print(len(ids), "matches; a team's match total, ours beside gvg.report's")
        for k, L in sorted(S.items(), key=lambda kv: -sum(v[1] for v in kv[1])):
            e = sorted(abs(a - b) / b for a, b in L if b >= 100)
            print(f"  {k[0]} ({k[1]}): {len(L)} teams, ours {sum(v[0] for v in L):.0f}, gvg.report {sum(v[1] for v in L):.0f}" + (f"; half within {100 * e[len(e) // 2]:.0f}%, four in five within {100 * e[int(.8 * len(e))]:.0f}%" if e else ""))
