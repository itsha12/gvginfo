"""C15, the resign check (Fable Analysis 17; Denning, 5 December): per match, how it ends. For each team: its Guild Lord's death
second (st.npc_dead), the players alive 2 s before it (C4's corrected record, c4_up_out) and their death seconds near it, the Lord's
damage (gvg.report's Lord record, extras.lord_record) in the 5, 10 and 30 s before his death, his health 2 s before; and at the match's
end the players alive 3 s before it and the deaths in the last 3 s. Scratch.  python c15_ex.py OUTDIR IDS.json [workers]"""
import sys, os, json, time, traceback
ENG = r"C:\Users\jhenr\code\gvginfo\.claude\worktrees\confident-banach-c27f5d\tools\replay_analysis"
HERE = os.path.dirname(os.path.abspath(__file__))


def one(args):
    rid, out = args
    P_OUT = os.path.join(out, rid + ".json")
    if os.path.exists(P_OUT): return rid, "had"
    sys.path.insert(0, ENG); os.chdir(ENG)
    try:
        from replaylib import Match
        from state import GameState
        up = json.load(open(os.path.join(os.environ["KIT_TMP"], "c4_up_out", rid + ".json")))
        m = Match.from_branch(rid); st = GameState(m)
        L = m.extras().lord_record()
        down = {}
        for d in up["deaths"]: down.setdefault(d["a"], []).append((d["t"], d["up"]))
        def alive(a, u): return not any(t <= u and (w is None or u < w) for t, w in down.get(a, ()))
        R = {"rid": rid, "end": st.end, "len_raw": m.o["meta"].get("match_length_s"), "teams": {}}
        lords = {v["team"]: a for a, v in st.geo.npcs.items() if v.get("kind") == "guild_lord" and v.get("team") in st.teams}
        for tm in st.teams:
            la = lords.get(tm); ld = st.npc_dead.get(la) if la is not None else None
            T = {"tag": m.tag[tm], "lord": la, "lord_dead": ld,
                 "deaths": {str(a): st.death_times.get(a, []) for a in st.players[tm]},
                 "alive_end3": [a for a in st.players[tm] if alive(a, st.end - 3)],
                 "lord_hp_end3": L.health(tm, st.end - 3), "lord_dmg_end10": round(L.damage(tm, st.end - 10, st.end))}
            if ld is not None:
                T["alive_before"] = [a for a in st.players[tm] if alive(a, ld - 2)]
                T["lord_hp_before"] = L.health(tm, ld - 2)
                T["lord_dmg"] = {str(s): round(L.damage(tm, ld - s, ld)) for s in (5, 10, 30)}
                T["lord_hits_last"] = [h for h in L.hits(tm) if h[0] <= ld][-3:] if hasattr(L, "hits") else None
            R["teams"][str(tm)] = T
        json.dump(R, open(P_OUT, "w"), default=str)
        return rid, "ok"
    except Exception as e:
        json.dump({"rid": rid, "error": f"{type(e).__name__}: {e}", "tb": traceback.format_exc()[-2000:]}, open(P_OUT, "w"))
        return rid, f"error {type(e).__name__}: {e}"


if __name__ == "__main__":
    import multiprocessing as mp
    OUT, IDS = os.path.abspath(sys.argv[1]), sys.argv[2]
    W = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    os.makedirs(OUT, exist_ok=True)
    ids = json.load(open(IDS))
    if len(sys.argv) > 4: ids = ids[:int(sys.argv[4])]
    t0 = time.time(); n = 0
    with mp.Pool(W) as p:
        for rid, s in p.imap_unordered(one, [(r, OUT) for r in ids]):
            n += 1
            if not s.startswith(("ok", "had")) or n % 100 == 0: print(n, rid, s, f"{time.time() - t0:.0f}s", flush=True)
    print("done", n, f"{time.time() - t0:.0f}s")
