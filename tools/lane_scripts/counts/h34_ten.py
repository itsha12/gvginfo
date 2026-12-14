"""H34's ten a side (Fable Analysis 69, batch read 7, section 1): the under-30 s pushes, from lane 4b's case file (its kit, round 9's engine).
python h34_ten.py <kit folder>     (the kit is outside the repository: lane 4b's copy of the hypotheses kit, with its round 9 outputs)

The spots are c4_h34b.py's to the letter (up from kills at the flag stand or the greater stand area, the record's own call read 20 s in; 90 s or more
left), cut to their base res under 30 s off. Ten random a side (seed 34), pushes in against holds the stand, each with its Tolkano link at the spot,
and what the kit reads before the res: the kills (their deaths) and own deaths with time and role, their NPCs killed."""
import os, random, subprocess, sys, json
KIT = sys.argv[1]; sys.path.insert(0, KIT); os.chdir(KIT)
from c4lib import *

TK = json.loads(subprocess.check_output(["git", "-C", os.path.dirname(os.path.abspath(__file__)), "show", "origin/main:data/tolkano_ids.json"]).decode("utf-8"))["matches"]
tlink = lambda rid, t: ((TK.get(rid) or {}).get("url") or link(rid)) + f" at {cl(t)}"
D = plays(); DE = deaths(); NP = per_match("c4_npc_out")
rows = []
for x in D["records"]:
    if x["scenario"]["key"] != "up|kills" or x["scenario"]["parts"].get("place") not in ("the flag stand", "the greater stand area"): continue
    rid, tm, t = x["rid"], x["tm"], x["t"]
    if rid not in DE or rid not in NP or "error" in NP[rid]: continue
    k = x["call"]["key"]
    call = "pushes in" if k == "push in" else "holds the stand" if k == "stay" else "pushes up" if k == "push up" else "other"
    n = NP[rid]; off, ev = n["res_off"], n["res_every"]
    nr = (int((t - off) // ev) + 1) * ev + off
    c = common(rid, tm, t)
    if nr > t + c["left"] or c["left"] < 90 or nr - t >= 30: continue
    their = [d for d in n["npc_deaths"] if d[1] == 3 - tm and t < d[0] <= nr]
    dz = [r for r in DE[rid]["rows"] if t <= r["t"] < nr]
    c.update(call=call, res=nr, kills=[(r["t"], r["a"], r["role"]) for r in dz if r["tm"] == 3 - tm], own=[(cl(r["t"]), r["role"]) for r in dz if r["tm"] == tm],
             npcs=[d[2] for d in their if d[2] != "guild_lord"], ownn=c["own"])
    rows.append(c)
RA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "replay_analysis")
def placed(rid, kills):
    """Each kill with the victim's place at his death (hallmap.Hall.place on the replay's track; whose ground)."""
    if not kills: return "none"
    sys.path.insert(0, RA)
    from replaylib import Match
    from hallmap import Hall
    m = Match.from_branch(rid, os.path.join(RA, "..", ".."))
    h = Hall.get(str(m.o["meta"].get("map_id") or m.o["meta"]["map"])); sd = h.team_sides(m.base) if h else {}
    out = []
    for t, a, role in kills:
        x = m.snap(a, t * 10 - 5)
        k, s_ = h.place((x["x"], x["y"])) if (h and x) else ("?", None)
        whose = "own ground" if s_ == sd.get(m.team(a)) else "pushers' ground" if s_ else ""
        out.append(f"{cl(t)} {role} at {k}{' (' + whose + ')' if whose else ''}{', the spot second' if t - 1 < t0_[0] else ''}")
    return out
t0_ = [0]
rnd = random.Random(34)
for side in ("pushes in", "holds the stand"):
    s = [r for r in rows if r["call"] == side]
    print(f"\n{side}: {len(s)} spots in {len({r['rid'] for r in s})} matches; mean kills before the res {sum(len(r['kills']) for r in s)/len(s):.2f}; "
          f"with a kill {sum(1 for r in s if r['kills'])}")
    rnd.shuffle(s)
    for r in sorted(s[:10], key=lambda r: (r["team"], r["t"])):
        t0_[0] = r["t"]
        print(f"- {r['team']} ({r['ownn']} v {r['foe']} alive) at {cl(r['t'])}, base res at {cl(r['res'])} ({r['res'] - r['t']:.0f} s): kills {placed(r['rid'], r['kills'])}; "
              f"own deaths {r['own'] or 'none'}; their NPCs {r['npcs'] or 'none'}; {tlink(r['rid'], r['t'])}")

# The whole under-30 s pool (raw, not held alike): where each kill before the res happens, and how many fall on the spot's own second.
print("\nwhole pool, raw: kills before the res by where the victim died")
for side in ("pushes in", "holds the stand"):
    s = [r for r in rows if r["call"] == side]; C = collections.Counter()
    for r in s:
        t0_[0] = r["t"]
        for x in (placed(r["rid"], r["kills"]) if r["kills"] else []):
            spot = x.endswith("the spot second"); C["on the spot's own second" if spot else ("their half of the field" if " at field " in x else "their base, doors or footies") if "(own ground)" in x else "on the pushers' ground" if "pushers'" in x else "stand or greater stand"] += 1
    n = len(s); print(f"  {side} ({n} spots): " + "; ".join(f"{k} {v} ({v / n:.2f} a spot)" for k, v in C.most_common()))
