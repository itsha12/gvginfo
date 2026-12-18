"""Job P's two counts over the counted matches, for the Lane pass (the engine read with the switch off, as main):
  carry.json {report id: [[hard key, Signet key, occasion, hard res seen used, Signet seen used], ...] one a player}: who carries a res, among those with the
      occasion (Counts 1's rule at 10 s: a team mate dead within 2,500 of him while he lived, 10 s in a row, nobody else beginning a res on that mate), the
      kinds of player by professions alone (features.carry_line, carry_signet). tools/golden/res_carry.py makes data/model/res_carry.json from it.
  pits.json {report id: {team: {...}}}: how each team's pit is got today (state.MapGeo) and how far it lies from the Guild Lord Denning placed on that side
      of the hall (hallmap.Hall.lord); and this match's own Lord estimate from his melee attackers, if any.
  gh workflow run lane-pass.yml --ref r13-fit-prep -f script=tools/lane_scripts/r13_fit/count.py -f engine=r13-fit-prep -f games=counted"""
import collections, json, math, os, sys, time
from replaylib import Match
from state import GameState
from hallmap import Hall
import features as F

OCC_S, NEAR = 10, 2500
EXTRA = (3033, 2891, 1592, 268)          # other res skills (Counts 1): a cast of one by another mate means he was being resed


class SB: pass


def carry(m, st):
    sb = SB(); sb.m = m
    idx = F._res_index(sb)
    ev = m.o["ev"]; end = max(e[0] for e in ev)
    casts = collections.defaultdict(list)
    for e in ev:
        if e[1] == "cs" and e[3] is not None and (e[4] == F.RES_SIGNET or e[4] in F.RES_RECHARGE or e[4] in EXTRA): casts[e[3]].append((e[0], e[2]))
    iv = collections.defaultdict(list)
    for x in m.PL:
        for dt in st.death_times.get(x, ()):
            if dt <= 0: continue
            t0 = int(dt * 10); t = t0; last = m.snap(x, t0); e1 = None
            while t < end:
                s = m.snap(x, t)
                if s is not None and m.alive(s) and t > t0 + 10: e1 = t; break
                if s is not None: last = s
                t += 10
            iv[x].append((t0, e1 if e1 is not None else end, last))
    out = []
    for x in m.PL:
        occ = False
        for y in m.PL:
            if y == x or m.team(y) != m.team(x) or occ: continue
            for t0, e1, last in iv[y]:
                if last is None or any(c != x for ct, c in casts[y] if t0 <= ct <= e1): continue
                run = 0
                for t in range(t0, e1, 10):
                    sx = m.snap(x, t)
                    run = run + 1 if sx is not None and m.alive(sx) and math.dist((sx["x"], sx["y"]), (last["x"], last["y"])) <= NEAR else 0
                    if run >= OCC_S: occ = True; break
                if occ: break
        hard = any(u for k, u in idx[x].items() if k != F.RES_SIGNET)
        out.append(["|".join(F.carry_line(m, x)), "|".join(F.carry_signet(m, x)), int(occ), int(hard), int(bool(idx[x].get(F.RES_SIGNET)))])
    return out


def pits(m, st):
    geo = st.geo; hall = Hall.get(geo.map_id)
    sides = hall.team_sides(geo.base) if hall else {}
    out, lord_ids = {}, collections.defaultdict(set)
    for a, v in geo.npcs.items():
        if v["kind"] == "guild_lord": lord_ids[v["team"]].add(a)
    for tm in (1, 2):
        lord = [v for v in geo.npcs.values() if v["team"] == tm and v["kind"] == "guild_lord"]
        core = [v for v in geo.npcs.values() if v["team"] == tm and v["kind"] in ("bodyguard", "knight") and v["pos"]]
        how = ("lord " + lord[0]["conf"]) if lord and lord[0]["pos"] else "guards" if core else "base"
        lab = hall.lord.get(sides.get(tm)) if hall and tm in sides else None
        p = geo.pit.get(tm)
        own = lord[0] if lord and lord[0]["conf"] == "melee" else None
        out[tm] = {"how": how, "pit": list(p) if p else None, "label": list(lab) if lab else None,
                   "dist": round(math.dist(p, lab)) if p and lab else None, "side": sides.get(tm),
                   "melee": [round(own["pos"][0]), round(own["pos"][1]), own["n"]] if own else None,
                   "hit_from": round(min((r[0] for r in m.o["ev"] if r[1] == "dm" and r[3] in lord_ids.get(tm, ())), default=0) / 10) or None}
    return {"map": geo.map_id, "hall": hall.name if hall else None, **{str(k): v for k, v in out.items()}}


ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
C, P, T = {}, {}, time.time()
for k, rid in enumerate(ids, 1):
    try:
        m = Match.from_branch(rid); st = GameState(m)
        C[rid] = carry(m, st); P[rid] = pits(m, st)
    except Exception as e:
        C[rid] = P[rid] = {"error": f"{type(e).__name__}: {e}"}
        print(rid, C[rid]["error"], flush=True)
    if k % 10 == 0: print(os.environ.get("LANE_PART"), k, "of", len(ids), round(time.time() - T), "s", flush=True)
json.dump(C, open(os.path.join(sys.argv[2], "carry.json"), "w"), separators=(",", ":"))
json.dump(P, open(os.path.join(sys.argv[2], "pits.json"), "w"), separators=(",", ":"))
