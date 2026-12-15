"""Throwaway: the four ways of closing a carry the record never closes, over every replay read. Nothing reads it."""
import sys, os, json, math, multiprocessing as mp, traceback
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", "replay_analysis"), H]
import common
from replaylib import Match
from common import RETURN_R, STAND_R, SPAWN_R
def carries(m, cap, reopen, last):
    out, op, lastp, chain = [], {}, {}, {}
    objs = [(o[0] * 10, o[3]) for o in m.extras().flag_objects]
    ev = [(t, typ, a) for t, typ, a in m.o.get("flags", []) if typ in ("flag_picked_up", "flag_dropped", "flagstand_captured")]
    end = max([int(t) for t, _, _ in ev] + [int(m.TR[str(a)]["t"][-1]) for a in m.PL if (m.TR.get(str(a)) or {}).get("t")], default=0)
    caps = [(c["t"], {"party_one": 1, "party_two": 2}[c["party"]]) for c in (m.o.get("objectives") or {}).get("flagstand_captures") or [] if c.get("t") is not None] if cap else []
    def unseen(a, ch, upto):
        s = ch[0]
        if cap and reopen:
            for i, p in enumerate(ch[1:], 1):
                if any(x == m.team(a) and ch[i - 1] < t <= p for t, x in caps):
                    return unseen(a, ch[:i], p) + unseen(a, ch[i:], upto)
        s0 = ch[-1] if last else s
        nxt = next((t for t, typ, b in ev if s0 < t <= upto and b != a and m.team(b) == m.team(a)), None)
        k = next((t for t, x in caps if x == m.team(a) and s0 < t <= upto), None)
        bound = min([x for x in (nxt, k) if x is not None] + [upto])
        for t, pos in objs:
            if s0 < t < bound and (q := m.snap(a, t)) is not None and math.dist((q["x"], q["y"]), pos) < RETURN_R: return [dict(s=s, e=t, a=a, how="unseen put-down", ch=ch)]
        u = next((u for u in range(int(s0) + 10, int(bound), 10) if (q := m.snap(a, u)) is not None and not m.alive(q)), None)
        if u is not None: return [dict(s=s, e=u, a=a, how="unseen death", ch=ch)]
        if k is not None and (nxt is None or k <= nxt):
            q = m.snap(a, k); return [dict(s=s, e=k, a=a, how="unseen capture" if q and math.dist((q["x"], q["y"]), m.stand) < STAND_R else "unseen hand-on", ch=ch, cap=1)]
        if nxt is not None: return [dict(s=s, e=nxt, a=a, how="unseen hand-on", ch=ch)]
        return [dict(s=s, e=upto, a=a, how="in hand at the end", ch=ch)]
    for t, typ, a in ev:
        if typ == "flag_picked_up":
            if a in op:
                if lastp.get(m.team(a)) == a and all(m.alive(m.snap(a, u)) for u in range(int(op[a][0]), int(t) + 1, 10)): op[a].append(t); continue
                out += unseen(a, op[a], t)
            op[a] = [t]; lastp[m.team(a)] = a
        elif a in op: out.append(dict(s=op.pop(a)[0], e=t, a=a, how=typ))
    for a, ch in op.items(): out += unseen(a, ch, end)
    return out
def one(rid):
    try:
        m = Match.from_branch(rid); f = lambda L: [[m.role(c["a"]), m.team(c["a"]), c["s"], c["e"], c["how"], c.get("ch")] for c in L if c["how"] not in ("flag_dropped", "flagstand_captured")]
        A = carries(m, 0, 0, 0); same = [(c["s"], c["e"], c["a"], c["how"]) for c in A] == [(c["s"], c["e"], c["a"], c["how"]) for c in m.carries]
        caps = (m.o.get("objectives") or {}).get("flagstand_captures") or []
        # party against the named captures, R-707
        agree = [0, 0]
        for t, typ, a in m.o.get("flags", []):
            if typ == "flagstand_captured" and m.team(a):
                c = next((c for c in caps if abs(c["t"] - t) < 2), None)
                if c: agree[0 if {"party_one": 1, "party_two": 2}.get(c["party"]) == m.team(a) else 1] += 1
        near = []                  # a flag object on his own spawn inside an open carry
        for c in A:
            if c["how"].startswith("f"): continue
            b = m.base.get(m.team(c["a"]))
            hit = [o[0] for o in m.extras().flag_objects if b and c["s"] + 30 < o[0] * 10 < c["e"] - 30 and math.dist(o[3], b) < SPAWN_R]
            if hit: near.append([m.role(c["a"]), m.team(c["a"]), c["s"], c["e"], c["how"], hit[:5]])
        return rid, {"tags": m.tag, "date": m.o["meta"].get("started"), "same": same, "agree": agree, "caps": [(c["t"], c["party"]) for c in caps], "A": f(A), "B": f(carries(m, 1, 0, 0)), "C": f(carries(m, 1, 1, 0)), "D": f(carries(m, 1, 1, 1)), "L": f(carries(m, 0, 0, 1)), "spawn_obj": near}
    except Exception: return rid, {"error": traceback.format_exc()[-600:]}
if __name__ == "__main__":
    ids = sys.argv[2:] or common.read_ids()
    with mp.Pool(min(os.cpu_count(), len(ids))) as p: D = dict(p.imap_unordered(one, ids, chunksize=4))
    json.dump(D, open(sys.argv[1], "w")); print(len(D), [(k, v["error"]) for k, v in D.items() if "error" in v][:5])
