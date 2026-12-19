"""SCRATCH, job F2 (a count; never lands): what the windows are read from, and where everybody stands every 2 s."""


def dump(M):
    import jobs, tested
    m, T = M.m, M.T
    R = lambda a: None if a is None else m.roles.get(a, a)
    num = lambda x: None if x is None else round(float(x), 1)
    rows = [{"tm": f["tm"], "s0": f["s0"], "off": f.get("off"), "e": f["e"], "pick": f.get("pick"), "how": f["how"], "form": f.get("form"), "runner": f["runner"], "ids": [R(a) for a in f["ids"]],
             "double": bool(f.get("double")), "pregame": bool(f.get("pregame")), "held_s": f.get("held_s")} for f in jobs._flag_rows(M)]
    tr = [{"tm": r["tm"], "start": num(r["start"]), "leave": r["leave"], "end": num(r["end"]), "how": r["how"], "runner": R(r["runner"])} for r in tested.flag_runs(M)]
    rs = [{"tm": r["tm"], "a": R(r["a"]), "pickup": num(r["pickup"]), "set_off": num(r["set_off"]), "waited": num(r["waited"]), "under_way": num(r["under_way"]), "chain": num(r["chain"]), "first_end": num(r["first_end"]),
           "not_run": bool(M.not_run(r)), "not_run_first": bool(M.not_run_first(r)), "carries": [[R(c[0]), num(c[1]), num(M.carry_to(c))] for c in r["carries"]]} for r in M.run_starts()]
    pl = list(m.PL)
    pos = []
    for t in range(0, min(int(M.over), T) + 1, 2):
        L = []
        for a in pl:
            p = M.P[a][t]
            L.append(None if not (M.AL[a][t] and p) else [int(p[0]), int(p[1]), M.place_words(*M.place_at(a, t))])
        pos.append(L)
    return {"rows": rows, "runs": tr, "starts": rs, "who": [[m.team(a), R(a)] for a in pl], "pos": pos, "stand": [int(v) for v in M.hall.stand[:2]] if M.hall else None,
            "spawn": {str(tm): [int(v) for v in M.spawn[tm][:2]] for tm in M.st.teams}, "caps": [[num(c), h] for c, h in M.st.caps], "over": num(M.over), "main": [[sorted(R(a) for a in M.main_team(tm, t)) for tm in (1, 2)] for t in range(0, min(int(M.over), T) + 1, 10)]}
