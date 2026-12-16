"""Damage and healing on a Lord before 0:00, for the Lane pass: python3 lord_early.py <ids file> <out dir>. lord.simulate places an event at list position int(t);
before 0:00 that is a position from the list's end, so the event lands near the match's end. Writes lord_early.json, {report id: [for each Lord: events before
0:00, the most his health is wrong by (share of full) over the match, the seconds it is wrong by 0.01 or more, the first of them, the match's end]}. Reads only."""
import json, os, sys
import common
from replaylib import Match
from state import GameState
import lord

ids, out, res = [x.strip() for x in open(sys.argv[1]) if x.strip()], sys.argv[2], {}
for rid in ids:
    try:
        st = GameState(Match.from_branch(rid)); L = lord.LordState(st); rows = []
        for tm in (1, 2):
            early = [e for e in L.ev[tm] if int(e[0]) < 0]; end = int(st.end)
            right = lord.simulate([e for e in L.ev[tm] if int(e[0]) >= 0], L.base_hp[tm], st.end, L.delay, L.ramp, lambda s, tm=tm: L.max_hp(tm, s), cap=L.cap) if early else L._hp[tm]
            gap = [abs(a - b) / L.max_hp(tm, s) for s, (a, b) in enumerate(zip(L._hp[tm], right))]; off = [s for s, g in enumerate(gap) if g >= 0.01]
            rows.append([len(early), sum(v for _, v in early if v < 0), round(max(gap), 3), len(off), off[0] if off else None, end])
        res[rid] = rows
    except Exception as e: res[rid] = {"error": f"{type(e).__name__}: {e}"}
json.dump(res, open(os.path.join(out, "lord_early.json"), "w"))
print(len(res), "matches,", sum(isinstance(v, dict) for v in res.values()), "stopped;", sum(1 for v in res.values() if isinstance(v, list) and any(r[0] for r in v)), "with events on a Lord before 0:00")
