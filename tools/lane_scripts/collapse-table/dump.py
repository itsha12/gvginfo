# SCRATCH (round 12, job T1): what the collapse or join table reads, one file a game. python3 dump.py <ids file> <out dir>; reads only, changes no engine file.
import sys, os, json, pickle, gzip, traceback
sys.path.insert(0, "tools/replay_analysis")
import moments, jobs
from replaylib import Match
from state import GameState
from scoreboard import Scoreboard
MARKS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "marks.json"), encoding="utf8"))
bad = 0
for rid in open(sys.argv[1]).read().split():
    try:
        st = GameState(Match.from_branch(rid)); M = moments.Moments(st, Scoreboard(st)); recs = M.records(); jobs.plays(M, recs); m = M.m
        sd, runs = jobs.split_defenders(M), M.run_starts()
        pl = [a for a in m.PL if a in M.P]; R = {a: m.roles[a] for a in pl}
        so = {}
        for x in MARKS.get(rid[:8], []):
            tm, foe = x["tm"], 3 - x["tm"]
            SP = [a for a in pl if m.team(a) == tm and R[a] in x["split"]]; C = [a for a in pl if m.team(a) == foe and R[a] in x["arr"]]
            for b in C:
                for u in sorted({x["at"], x["arr"][R[b]] if x["arr"][R[b]] is not None else x["at"]}):
                    o = jobs.set_out(M, b, u, SP, C, runs); so.setdefault(x["nm"], {}).setdefault(R[b], []).append([u, o])
        D = dict(rid=rid, T=M.T, tag=dict(m.tag), roles=R, team={a: m.team(a) for a in pl}, hall=None if M.hall is None else str(M.hall.id), tele=list(M._tele), side=dict(st.side),
                 P={a: [tuple(p[:2]) if p else None for p in M.P[a]] for a in pl}, AL={a: [bool(v) for v in M.AL[a]] for a in pl},
                 place={a: [M.place_at(a, u) if M.P[a][u] else None for u in range(0, M.T + 1, 2)] for a in pl}, deaths={a: list(st.death_times.get(a, [])) for a in pl},
                 acts={int(t): list(v) for t, v in M.acts.items()}, step=M.fight_by_step(), sd=sd, so=so,
                 fights=[{k: F[k] for k in ("tm", "times", "Ss", "Ds", "p0", "p1", "call", "S", "D", "t_in", "id", "name")} for F in M._split_fights])
        pickle.dump(D, gzip.open(os.path.join(sys.argv[2], rid[:8] + ".pkl.gz"), "wb", 3)); print(rid[:8], m.tag, flush=True)
    except Exception as ex:
        traceback.print_exc(); bad = 1; print(rid[:8], "ERROR", ex, flush=True)
sys.exit(bad)
