"""Lane N2b (round 10 comparison): every player's seconds, read with the engine's own readings, as lane N2's count read them
(its snarepass.py, unchanged in what it reads). Writes snaresec.json {rid: {"T": last second, "tags": {team: tag},
"P": {agent: {"tm", "role", "bm", "s", "r"}}}} where, one character a second from 0 to T:
  s: "d" dead, "f" free, "p" snared by a player of the other team, "n" snared by an NPC only (archers' Pin Down).
     Snared = Crippled (not by Return or Flail, R-128 and his mark) or a hex the skill tags read as slowing the foe it is on
     (execution._slows). Snares from his own team are not counted (as in the count).
  r: "i" a living backline monk of his team (common.backline_monk, R-698, not himself) within common.CAST_R, "o" none in reach,
     "x" his team has no backline monk, "-" dead.
Contract: python3 snaresec.py <ids file> <out dir> (tools/lane_scripts/README.md)."""
import json, math, os, sys, time, collections
from replaylib import Match
import common, execution

NEVER = {"Return", "Flail"}
ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
out, t_ = {}, time.time()
for rid in ids:
    try:
        m = Match.from_branch(rid)
        T = int(max(max(v["t"]) for v in m.TR.values() if v.get("t")) // 10)
        pl = list(m.PL); bm = {a for a in pl if common.backline_monk(m, a)}
        nm = lambda s: m.sk(s).replace(" (PvP)", "") if s else ""
        def cside(c, v):
            if c in pl: return "foe" if m.team(c) != m.team(v) else "own"
            return "npc" if c is not None else "unknown"
        sn = collections.defaultdict(list)
        for e in m.o.get("effects") or []:
            if e[0] is None or e[5] not in pl: continue
            t0, t1 = e[0] / 10, (e[1] / 10 if e[1] is not None else e[0] / 10 + 30)
            if e[2] == "c" and e[7] == "crippled" and nm(e[3]) not in NEVER: sn[e[5]].append((t0, t1, cside(e[4], e[5])))
            elif e[2] == "h" and e[3]:
                n = nm(e[3])
                if n not in NEVER and execution._slows(n): sn[e[5]].append((t0, t1, cside(e[4], e[5])))
        P = {}
        for a in pl:
            S, R = [], []
            mates = [b for b in bm if b != a and m.team(b) == m.team(a)]
            for t in range(T + 1):
                s = m.snap(a, t * 10)
                if not m.alive(s): S.append("d"); R.append("-"); continue
                cov = {x[2] for x in sn[a] if x[0] <= t <= x[1] and x[2] != "own"}
                S.append("p" if ("foe" in cov or "unknown" in cov) else "n" if "npc" in cov else "f")
                if not mates: R.append("x"); continue
                ok = False
                for b in mates:
                    sb = m.snap(b, t * 10)
                    if m.alive(sb) and math.dist((s["x"], s["y"]), (sb["x"], sb["y"])) <= common.CAST_R: ok = True; break
                R.append("i" if ok else "o")
            P[str(a)] = dict(tm=m.team(a), role=m.roles[a], bm=a in bm, s="".join(S), r="".join(R))
        out[rid] = dict(T=T, tags={str(k): v for k, v in dict(m.tag).items()}, P=P)
    except Exception as ex:
        out[rid] = {"error": f"{type(ex).__name__}: {ex}"}
    print(os.environ.get("LANE_PART"), rid, round(time.time() - t_), flush=True)
json.dump(out, open(os.path.join(sys.argv[2], "snaresec.json"), "w"))
