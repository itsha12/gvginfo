"""Throwaway: the carry's end before and after, on every push of the trial's list and R-530's examples. Nothing reads it."""
import sys, os, csv, json, collections, multiprocessing as mp, traceback
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", "replay_analysis"), H]
import moments, execution, execution_old, jobs
from replaylib import Match; from state import GameState; from scoreboard import Scoreboard
EX = ["faec428a-5b92-54d1-a28c-b79c7f27cfcf", "45cf6756-afc8-51fa-ade0-162d7450be1c", "9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96", "3d0f3fc5-d078-50f8-adfa-ba7becc95a8a", "e796707f-a88a-546b-ad2e-6712086f0649"]
def one(rid):
    try:
        st = GameState(Match.from_branch(rid)); M = moments.Moments(st, Scoreboard(st)); E = execution.Exec(M, rid); m = M.m
        raw = [(t / 10, typ, a) for t, typ, a, *_ in m.o.get("flags", [])]
        C = m._carries(); C = C[0] if isinstance(C, tuple) else C
        seen = lambda a, p0: next(((c["e"] / 10, c["how"]) for c in C if c["a"] == a and abs(c["s"] / 10 - p0) < .15), None)
        P = jobs.plays(M, M.records())
        carries = []
        for L in M.flag_lives():
            for j, c in enumerate(L["carries"]):
                if c[2] is None: carries.append({"tm": L["team"], "a": c[0], "who": m.roles.get(c[0]), "from": c[1], "serious": c[0] in L["serious"], "j": j, "n": len(L["carries"]), "how": L["how"], "life_end": L["end"], "end": M.carry_end(L, j), "seen": seen(c[0], c[1])})
        rows = []
        real = M.carry_end
        for a, t0, t1, rs in execution._push_spans(E, P):
            r = {"tm": m.team(a), "a": a, "who": m.roles[a], "t0": t0, "t1": t1, "doing": min(rs, key=lambda r: r["t"])["doing"], "old": execution_old._split_defended(E, a, t0, t1, rs), "new": execution._split_defended(E, a, t0, t1, rs)}
            def tight(L, j):
                t, why = real(L, j); s = seen(L["carries"][j][0], L["carries"][j][1])
                return (s[0], why + "; " + s[1]) if why and s and s[0] < t else (t, why)
            M.carry_end = tight
            r["tight"] = execution._split_defended(E, a, t0, t1, rs)
            M.carry_end = real
            o = r["old"]
            if o:
                p0 = o["pickup"]
                r["life"] = next(({"start": L["start"], "end": L["end"], "how": L["how"], "carries": [[m.roles.get(c[0]), *c[:3]] for c in L["carries"]]} for L in M.flag_lives() for c in L["carries"] if c[0] == a and abs(c[1] - p0) < .06), None)
                r["raw"] = [(t, typ, m.roles.get(x, x)) for t, typ, x in raw if m.team(x) == m.team(a) and p0 - 5 <= t <= o["run"][1] + 5] if a in m.PL else None
                r["ev"] = [t for t, typ, x in M.flag_ev if x == a and typ == "flag_picked_up"]
            rows.append(r)
        return rid, {"tags": m.tag, "carries": carries, "spans": rows, "deaths": {a: v for a, v in st.death_times.items()}}
    except Exception: return rid, {"error": traceback.format_exc()}
if __name__ == "__main__":
    ids = sys.argv[2:] or sorted({r["match"] for r in csv.DictReader(open(os.path.join(H, "wider-mend-pushes.tsv"), encoding="utf8"), delimiter="\t")} | set(EX))
    with mp.Pool(min(os.cpu_count(), len(ids)), maxtasksperchild=4) as p: D = dict(p.imap_unordered(one, ids))
    json.dump(D, open(sys.argv[1], "w"), default=str)
    print(len(D), "matches;", [(k, v["error"][-600:]) for k, v in D.items() if "error" in v])
