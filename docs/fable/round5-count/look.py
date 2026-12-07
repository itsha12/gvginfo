import sys, os, time, json, itertools
ENG = sys.argv[1]; sys.path.insert(0, ENG); os.chdir(ENG)
import moments, common
from replaylib import Match
from state import GameState, d
from scoreboard import Scoreboard
def clk(t): return f"{int(t)//60}:{int(t)%60:02d}"
for rid, ts in [("07b6b99a-d32b-5ab2-a6a0-542a1045f980", [276, 444, 461, 484]), ("0f1fd794-46cd-5fb1-a661-a7ec5f1cbadd", [255, 353])]:
    t0 = time.time(); st = GameState(Match.from_branch(rid)); M = moments.Moments(st, Scoreboard(st)); m = M.m
    print("==", rid[:8], m.tag, "built", round(time.time() - t0, 1))
    for t in ts:
        print(" --", clk(t))
        for f in M.fights(t):
            ids = sorted(f["ids"][1] | f["ids"][2])
            if len(ids) < 2: print("    alone:", m.tag[m.team(ids[0])], m.roles[ids[0]], M.place_words(*M.place_at(ids[0], t))); continue
            diam = max(d(M.P[a][t], M.P[b][t]) for a in ids for b in ids)
            print(f"    fight {f['n']} at {f['place']} diameter {round(diam)}")
            for a in ids:
                ne = min((d(M.P[a][t], M.P[b][t]) for b in ids if m.team(b) != m.team(a)), default=None)
                nm = sorted(d(M.P[a][t], M.P[b][t]) for b in ids if m.team(b) == m.team(a) and b != a)
                print(f"       {m.tag[m.team(a)]:6} {m.roles[a]:16} {M.place_words(*M.place_at(a, t)):28} nearest enemy {round(ne) if ne else None}, mates within 1000: {sum(1 for x in nm if x<1000)}, pos {tuple(round(v) for v in M.P[a][t])}")
