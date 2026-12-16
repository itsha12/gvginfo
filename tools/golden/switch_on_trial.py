"""Throwaway (round 13, job D, never for main): the price's inputs and the deaths model's rows of every development match, built with common.FIT_BUILD on, with the
0% health mend and without it: errors, what the mend changes, and whether a reading is left with a player dead and no death.
  python3 switch_on.py <out.json> [--ids a,b] [--jobs n]"""
import collections, json, os, sys, traceback
sys.path.insert(0, os.path.join(os.getcwd(), "tools", "replay_analysis"))


def one(rid):
    import common; common.FIT_BUILD = True
    import features as F, nodes as N
    from replaylib import Match
    from state import GameState
    from scoreboard import Scoreboard
    from strength import strength_gap
    try:
        def tab():
            st = GameState(Match.from_branch(rid)); raw = [(a, t) for tm in st.teams for a in st.players[tm] for t in range(0, int(st.end)) if (s := st.pos(a, t)[1]) and not st.m.alive(s)]
            F.mend_living(st); sb = Scoreboard(st)
            return st, raw, F.table(st, sb, strength_gap)
        st, raw, new = tab(); over = new[0]["over"]
        back = [(st.m.tag[st.m.team(a)], st.m.roles[a], t, st.pos(a, t)[1]["hp"]) for a, t in raw if t < over and st.alive(a, t)]
        left = [(st.m.tag[st.m.team(a)], st.m.roles[a], t) for tm in st.teams for a in st.players[tm] for t in range(0, int(over)) if (s := st.pos(a, t)[1]) and not st.m.alive(s)
                and not any(td - 5 <= t for td in st.death_times.get(a, ()))]           # dead before any death of his
        rn = {k: N._build_rows(k, rid) for k in ("deaths", "deaths_all")}
        keep, F.not_deaths = F.not_deaths, lambda st, lags: {}
        try: _, _, old = tab(); ro = {k: N._build_rows(k, rid) for k in ("deaths", "deaths_all")}
        finally: F.not_deaths = keep
        ch, cells = collections.Counter(), []
        for x, y in zip(old, new):
            if x["t"] >= over: continue
            d = [k for k in y if x.get(k) != y[k]]
            for k in d: ch[k] += 1
            if d: cells.append((y["team"], y["t"], d))
        return rid, {"tags": st.m.tag, "over": over, "rows": len(new), "in_play": sum(r["t"] < over for r in new), "changed_rows": len(cells), "by_input": dict(ch), "back": back, "left": left, "mended": st.mended,
                     "same_len": len(old) == len(new), "node_rows": {k: [len(ro[k]), len(rn[k])] for k in rn}, "cells": cells[:40]}
    except Exception: return rid, {"error": traceback.format_exc()[-1500:]}


if __name__ == "__main__":
    import common, moments
    a = sys.argv; opt = lambda k: a[a.index(k) + 1] if k in a else None
    ids = moments.dev_ids()
    if opt("--ids"): ids = [r for r in ids if any(r.startswith(x) for x in opt("--ids").split(","))]
    with common.pool(int(opt("--jobs") or 1)) as p: R = dict(p.imap_unordered(one, ids))
    json.dump(R, open(a[1], "w"), separators=(",", ":"))
    ok = {r: v for r, v in R.items() if "error" not in v}; C = collections.Counter()
    for v in ok.values(): C.update(v["by_input"])
    print(f"switch on: {len(R)} matches, {len(R) - len(ok)} errors; table rows in play {sum(v['in_play'] for v in ok.values()):,}, changed by the 0% mend {sum(v['changed_rows'] for v in ok.values()):,}")
    print("stretches with no death:", sum(v["mended"]["read dead, no death recorded"] for v in ok.values()), "| player-seconds alive again:", sum(len(v["back"]) for v in ok.values()), "| dead with no death before:", sum(len(v["left"]) for v in ok.values()))
    print("rows (without the mend, with it):", {k: [sum(v["node_rows"][k][i] for v in ok.values()) for i in (0, 1)] for k in ("deaths", "deaths_all")}, "lengths alike:", all(v["same_len"] for v in ok.values()))
    print("inputs changed:", C.most_common(60))
    for r, v in R.items():
        if "error" in v: print(r, v["error"])
    sys.exit(1 if len(ok) < len(R) else 0)
