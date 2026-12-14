"""Lane N2b, the removal read (Fable Analysis 68, batch-read-6 section 1; batch-read-5 section 1, answer 4): for every snare episode of a player of
theirs on one of ours, was the snare taken off by a removal of his team landing on him inside the 3 s, and did a team mate (or he himself) have the
right removal ready to do it. The "+3 s" choice: taken off against still on at +3 s, with the choice there to make.

Snares and seconds exactly as snaresec.py (lane N2's count): Crippled (not by Return or Flail, R-128 and his mark) or a hex the skill tags read as
slowing the foe it is on (execution._slows); his own team's snares never count. An episode starts at the first second s0 with a snare of a player of
theirs on him ("p"), after a second without one; seconds snared by an NPC only ("n") start none (answer 3: archers apart).

For each episode with him alive at L = s0 + 3 and L inside 0:40 to 90 s before the end (as the count), the script writes:
  kinds    the snare kinds on him at s0 from players of theirs: "cond" (Crippled) and/or "hex"
  short    a covering snare effect that lasted under a second (answer 4: set apart)
  landed   every removal of the right kind cast on him by his team (himself too) that finished in [s0, L]: [t, by, skill, self]. The right kind:
           Crippled -> a skill that takes a condition off an ally (execution.removes_cond, the reviewed tags, R-772); a hex snare -> one that takes a
           hex off an ally (the same tags, "hexes"); on himself only a skill he can cast on himself (forensics.can_self)
  ends     for each covering snare effect: its end second and gvg.report's close reason
  ready    the engine's own chance reading (forensics.Forensics.chances, R-703 as built: a moment from REACT_S to CHANCE_S after the snare landed at
           which a skill of that kind, in reach (CAST_R), off recharge, his hands free, not disabled or barred, not spiked or pressed, not out of
           energy, could be cast and land by L), asked of every living player of his team, himself included (can_self), with why=True:
           [by id, kind, chance, reason]
  on_L     still snared by a player of theirs at L (the count's label)
  cell     his monks' reach at s0 ("i", "o", "x"), as snaresec
Writes removal.json {rid: {"T", "tags", "E": [episode, ...]}}; a game that fails is {"error": ...} (R-460).
Contract: python3 removal.py <ids file> <out dir> (tools/lane_scripts/README.md). Nothing in the engine is changed."""
import json, math, os, sys, time, collections
from replaylib import Match
import common, execution, forensics

NEVER = {"Return", "Flail"}


def removes_hex(sd):
    t = execution.tags().get((sd.get("name") or "").replace(" (PvP)", ""))
    return bool(t and "hexes" in t["removes"] and "ally" in str(t["on"].get("removes")))


KINDS = {"cond": execution.removes_cond, "hex": removes_hex}


def game(rid):
    m = Match.from_branch(rid)
    F = forensics.Forensics(rid, m)
    T = int(max(max(v["t"]) for v in m.TR.values() if v.get("t")) // 10)
    pl = list(m.PL); bm = {a for a in pl if common.backline_monk(m, a)}
    nm = lambda s: m.sk(s).replace(" (PvP)", "") if s else ""

    def cside(c, v):
        if c in pl: return "foe" if m.team(c) != m.team(v) else "own"
        return "npc" if c is not None else "unknown"
    sn = collections.defaultdict(list)          # (t0, t1, kind, name, side, close reason)
    for e in m.o.get("effects") or []:
        if e[0] is None or e[5] not in pl: continue
        t0, t1 = e[0] / 10, (e[1] / 10 if e[1] is not None else e[0] / 10 + 30)
        if e[2] == "c" and e[7] == "crippled" and nm(e[3]) not in NEVER: sn[e[5]].append((t0, t1, "cond", nm(e[3]) or "Crippled", cside(e[4], e[5]), e[6]))
        elif e[2] == "h" and e[3]:
            n = nm(e[3])
            if n not in NEVER and execution._slows(n): sn[e[5]].append((t0, t1, "hex", n, cside(e[4], e[5]), e[6]))
    F.casts()
    E = []
    for a in pl:
        tm = m.team(a); mates_bm = [b for b in bm if b != a and m.team(b) == tm]; team = [b for b in pl if m.team(b) == tm]
        alive = [m.alive(m.snap(a, t * 10)) for t in range(T + 1)]
        S = []
        for t in range(T + 1):
            if not alive[t]: S.append("d"); continue
            cov = {x[4] for x in sn[a] if x[0] <= t <= x[1] and x[4] != "own"}
            S.append("p" if ("foe" in cov or "unknown" in cov) else "n" if "npc" in cov else "f")
        for s0 in range(T + 1):
            if S[s0] != "p" or (s0 > 0 and S[s0 - 1] == "p"): continue
            L = s0 + 3
            if L > T or not alive[L] or L < 40 or L > T - 90: continue
            cov = [x for x in sn[a] if x[0] <= s0 + 0.99 and x[1] >= s0 and x[4] in ("foe", "unknown")]
            kinds = sorted({x[2] for x in cov})
            s = m.snap(a, s0 * 10)
            if not mates_bm: cell = "x"
            else:
                cell = "o"
                for b in mates_bm:
                    sb = m.snap(b, s0 * 10)
                    if m.alive(sb) and math.dist((s["x"], s["y"]), (sb["x"], sb["y"])) <= common.CAST_R: cell = "i"; break
            first = min(x[0] for x in cov)
            want = {k: KINDS[k] for k in kinds}
            landed = []
            for b in team:
                for c in F._by_agent.get(b, ()):
                    if c[4] != "finished" or c[3] is None or not (first <= c[3] <= L) or not F.cast_on(c, a): continue
                    sd = F.sdata(c[1])
                    if b == a and not forensics.can_self(sd): continue
                    k = [k for k, f in want.items() if f(sd)]
                    if k: landed.append([round(c[3], 1), b, F.sname(c[1]), b == a, k])
            living = [b for b in team if F.alive(b, first)]
            ch = F.chances(a, first, L, want, monks=living, why=True) if want else []
            E.append(dict(a=a, tm=tm, role=m.roles[a], bm=a in bm, s0=s0, first=round(first, 1), kinds=kinds, src=sorted({x[3] for x in cov}),
                          short=any(x[1] - x[0] < 1 for x in cov), ends=[[round(x[1], 1), x[5]] for x in cov], landed=landed,
                          ready=[[r["id"], r["kind"], r["chance"], r.get("none") or ("busy" if r.get("busy_on") else "spiked" if r.get("spiked") else
                                  "pressed" if r.get("pressed") else "out of energy" if r.get("out_of_energy") else "barred" if r.get("barred") else
                                  "disabled" if r.get("disabled") else "no time" if r.get("no_time") else "")] for r in ch],
                          on_L=S[L] == "p", cell=cell))
    return dict(T=T, tags={str(k): v for k, v in dict(m.tag).items()}, E=E)


if __name__ == "__main__":
    ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
    out, t_ = {}, time.time()
    for rid in ids:
        try: out[rid] = game(rid)
        except Exception as ex: out[rid] = {"error": f"{type(ex).__name__}: {ex}"}
        print(os.environ.get("LANE_PART"), rid, round(time.time() - t_), flush=True)
    json.dump(out, open(os.path.join(sys.argv[2], "removal.json"), "w"))
