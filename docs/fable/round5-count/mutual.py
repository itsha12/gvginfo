"""Scratch: split records of the two teams that overlap in time with one's members among the other's defenders (both teams 'splitting' in one fight)."""
import sys, os, json, collections
ENG, SH, N, OUT = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
sys.path.insert(0, ENG); os.chdir(ENG)
import moments
from replaylib import Match
from state import GameState
from scoreboard import Scoreboard
ids = json.load(open(os.path.join(ENG, "..", "..", "data", "model", "dev_set.json"), encoding="utf-8"))["matches"]
res = {}
def clk(t): return f"{int(t)//60}:{int(t)%60:02d}"
for rid in ids[SH::N]:
    try:
        st = GameState(Match.from_branch(rid)); M = moments.Moments(st, Scoreboard(st)); m = M.m
        sp = [x for x in M.attempts() if x["kind"] == "split" and x.get("solo") != "other" and not x.get("left_behind")]
        pairs = []
        for i, x in enumerate(sp):
            for y in sp[i + 1:]:
                tx, ty = m.team(x["ids"][0]), m.team(y["ids"][0])
                if tx == ty: continue
                a, b = max(x["t_in"], y["t_in"]), min(x["t1"], y["t1"])
                if b - a < 10: continue
                ax, ay = set((x.get("answer") or {}).get("ids") or ()), set((y.get("answer") or {}).get("ids") or ())
                cross = bool(ax & set(y["ids"])) or bool(ay & set(x["ids"]))
                link = any(M.linked(p, q, u) for u in range(int(a) - int(a) % 2, int(b) + 1, 10) for p in x["ids"] for q in y["ids"] if M.AL[p][u] and M.AL[q][u])
                pairs.append({"from": clk(a), "to": clk(b), "s": round(b - a), "x": [m.tag[tx], len(x["ids"]), clk(x["t_in"])], "y": [m.tag[ty], len(y["ids"]), clk(y["t_in"])], "cross": cross, "linked": link})
        res[rid] = {"tag": list(m.tag.values()), "splits": len(sp), "split_s": round(sum(x["t1"] - x["t_in"] for x in sp)), "pairs": pairs}
    except Exception as e:
        res[rid] = {"error": repr(e)[:300]}
    json.dump(res, open(OUT, "w", encoding="utf-8"), indent=1)
    print(rid[:8], len(res[rid].get("pairs", [])), res[rid].get("error"), flush=True)
