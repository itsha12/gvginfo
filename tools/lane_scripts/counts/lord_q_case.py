"""One-match trace for the Lord question's cases (co-ordinator 11's brief, items 5 to 7).
python lord_q_case.py <report id> <pushing team tag> <t0 s> <t1 s>        (repository root; PYTHONPATH=tools/replay_analysis)

Prints, from the engine as it is at the checkout (the print's cb0aa727 on this branch):
  - every play (`jobs.plays`) of either team over [t0 - 180, t1 + 10], with its side, start, end and whether it carries the Lord line;
  - the end record (`Moments.end_play`);
  - both teams at t0: each player's place, alive, death penalty (`Energy.morale`), energy (`Energy.at`, monks and midline) and his deaths
    in the 120 s before; and every death of both teams in those 120 s;
  - the defenders away from home at t0 and where they are, by 10 s to t0 + 60;
  - the Lord's health at t0 and every 15 s, and the pushers' hits on the Lord by 15 s.
"""
import sys
from replaylib import Match
from state import GameState
from scoreboard import Scoreboard
import moments, jobs, energy

rid, team, t0, t1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
st = GameState(Match.from_branch(rid))
m = st.m
M = moments.Moments(st, Scoreboard(st))
P = jobs.plays(M)
E = energy.Energy(m)
tm = next(k for k in st.teams if m.tag[k] == team); foe = 3 - tm
cl = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
print(f"{' v '.join(m.tag[k] for k in st.teams)} ({rid}), {team} on {m.tag[foe]}'s Lord {cl(t0)} to {cl(t1)}; map {m.o['meta'].get('map')}; T {cl(M.T)}")
print("\nPLAYS over", cl(t0 - 180), "to", cl(t1 + 10))
for p in sorted(P, key=lambda p: (p["t0"], p["tm"])):
    if p["t1"] >= t0 - 180 and p["t0"] <= t1 + 10:
        print(f"  {p['team']:>5} {p['play']:<18} {str(p.get('side') or ''):<9} {cl(p['t0'])} to {cl(p['t1'])}{'  LORD LINE' if p.get('lord') else ''}  {str(p.get('kind') or '')}"
              f"  | {(p.get('scenario') or '')[:150]}")
EP = M.end_play()
print("\nEND RECORD", {k: EP.get(k) for k in ("end", "lord_killed", "kind", "set", "shape", "short")})
print(f"\nAT {cl(t0)}: next base res {cl(st.next_res(t0))}")
for k in (foe, tm):
    print(f"  {m.tag[k]}{' (defenders)' if k == foe else ' (pushers)'}")
    for a in st.players[k]:
        al = bool(M.AL[a][t0])
        pl = M.place_at(a, t0) if al else ("dead", None)
        whose = "" if pl[1] is None else ("own" if pl[1] == st.side.get(k) else "enemy's")
        en = E.at(a, t0) if E.ok else None
        d2 = [cl(t) for t in st.death_times.get(a, []) if t0 - 120 <= t <= t0]
        print(f"    {m.roles.get(a):<14} {'alive' if al else 'DEAD '} {pl[0] or '':<13} {whose:<7} DP {E.morale(a, t0) if E.ok else st.morale(a, t0):>4}"
              f"  energy {'' if en is None else str(en['lo']) + '-' + str(en['hi']) + ' out ' + en['out']:<22} deaths in 120 s before: {d2}")
print("\nDEATHS of both teams in the 120 s before", cl(t0), "and during the push")
for t, a in sorted((t, a) for a in m.PL for t in st.death_times.get(a, []) if t0 - 120 <= t <= t1):
    print(f"  {cl(t)} {m.tag[m.team(a)]} {m.roles.get(a)}  at {M.place_at(a, max(int(t) - 1, 0))}")
print(f"\nDEFENDERS AWAY at {cl(t0)}, place every 10 s")
away = [a for a in st.players[foe] if M.AL[a][t0] and M.place_at(a, t0)[1] != st.side.get(foe)]
for a in away:
    row = []
    for u in range(t0, min(t1, t0 + 90) + 1, 10):
        if not M.AL[a][u]: row.append(f"{cl(u)} dead"); continue
        k, s = M.place_at(a, u)
        row.append(f"{cl(u)} {k}/{'own' if s == st.side.get(foe) else 'theirs' if s == st.side.get(tm) else '-'}")
    lh = [cl(u) for u, x, n in M.lord_hits.get(tm, ()) if x == a and t0 - 30 <= u <= t1]
    print(f"  {m.roles.get(a)}: {'; '.join(row)}; hits on {team}'s Lord t0-30..t1: {len(lh)} {lh[:3]}")
LR = M.lord_record()
print(f"\nLORD of {m.tag[foe]}: health and the pushers' hits by 15 s")
hits = [u for u, x, n in M.lord_hits.get(foe, ())]
for u in range(t0, t1 + 1, 15):
    print(f"  {cl(u)} health {LR.health(foe, u)}  hits {sum(1 for v in hits if u <= v < u + 15)}  damage {round(LR.damage(foe, u, u + 15))}")
