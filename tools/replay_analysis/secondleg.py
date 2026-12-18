"""A flag put down and taken up again: the second leg, stored on the first leg's play (round 12's added list, PLAN 8; ENGINE_NOTES 79, "Looked at, not
built" (2); PLAN 9: cope v hold 5:50, Dz v Team 5:15, hdm v HC 5:43, hdm v Men 12:01). Stored in place on each flag play that tells the first leg
(`facts3.add`, `p["facts3"]["second_leg"]`), read by no play (R-496): nothing is told as a new play and no play's own fields move.

A flag that lay on the ground and was taken up again is two runs (`jobs._flag_rows`, from `Moments.run_starts`' `chain` and `first_end`): the first to
where it was put down, the second from where it was taken up. A play that tells the first as its run or its answer ends at the put-down; this says what
became of that flag. One entry a run of the play that has a second leg:
  side        "run" (the play's `run_id`, the run it answers) or "answer" (its `answer_id`, the run it answers with)
  team        the run's team
  put_down    the second the first leg ended, and put_down_by, its last carrier
  took_up     the second the flag was taken up again, and who, the player who took it up (`chain_ids`' first)
  set_off     when he went for it (`sent_off`, R-706, else when it left its base again, `under_way`), None where neither is read
  lay_s       seconds it lay
  carriers    every carrier of the second leg, in order
  capped      True if that flag was capped; capped_at and capper then; else ended "returned" (at returned_at) or "open"
  told_by     the plays whose run or answer is the second leg (their ids), [] where no play tells it"""
NOTE = ("A flag put down and taken up again (ENGINE_NOTES 79, 'Looked at' (2)): on the play telling the first leg, who took it up, when, and whether it was "
        "capped. Read by no play (R-496).")


def _canon(FR, teams):
    """The run ids `jobs.flag_plays` gives (`rid_`): two flags of one team set off for within 10 s are one name (the same rule, read from the same rows)."""
    canon = {}
    for tm in teams:
        last = None
        for x in sorted((x for x in FR if x["tm"] == tm), key=lambda x: x["s0"]):
            if last is not None and x["s0"] - last[1] <= 10: canon[(tm, x["s0"])] = last[0]; last = (last[0], x["s0"])
            else: canon[(tm, x["s0"])] = x["s0"]; last = (x["s0"], x["s0"])
    return lambda x: f"{x['tm']}-{canon[(x['tm'], x['s0'])]}"


def legs(M):
    """{first leg's run id: entry}, for every run whose flag was put down and taken up again."""
    import jobs
    FR = jobs._flag_rows(M)
    rid = _canon(FR, M.st.teams)
    role = M.m.roles
    lives = M.flag_lives()
    out = {}
    for r in M.run_starts():
        if r.get("chain") is None or r.get("first_end") is None: continue
        first = next((f for f in FR if f["tm"] == r["tm"] and f["how"] == "put down" and int(f["start"]) == int(r["pickup"])), None)
        if first is None: continue                                              # the first leg is no run of its own (only brought up, R-505; or picked up and put down at home)
        second = [f for f in FR if f["tm"] == r["tm"] and f["how"] != "put down" and int(f["start"]) == int(r["pickup"])]
        L = next((L for L in lives if L["team"] == r["tm"] and any(abs(min(max(c[1], 0), M.T) - r["chain"]) <= 1 for c in L["carries"]) and L["start"] <= r["chain"]), None)      # the life with the carry that took it up again
        if L is None: raise RuntimeError(f"secondleg: no flag life holds both legs of {M.m.tag[r['tm']]}'s run from {r['pickup']} (R-460)")
        how = L["how"] if L is not None else r.get("how")
        so = r.get("sent_off") if r.get("sent_off") is not None else r.get("under_way")
        e = {"team": M.m.tag[r["tm"]], "put_down": round(r["first_end"], 1), "put_down_by": role[r["first_ids"][-1]] if r.get("first_ids") else None,
             "took_up": r["chain"], "who": role[r["chain_ids"][0]] if r.get("chain_ids") else None, "set_off": so,
             "lay_s": round(r["chain"] - r["first_end"], 1), "carriers": list(dict.fromkeys(role[a] for a in r.get("chain_ids") or [])),
             "capped": how == "captured", "second_ids": [rid(f) for f in second]}
        if how == "captured": e.update({"capped_at": round(L["end"], 1) if L is not None else None, "capper": L.get("capper") is not None and role[L["capper"]] if L is not None else None})
        else: e.update({"ended": "returned" if how == "returned" else "open", "returned_at": round(L["end"], 1) if L is not None and L["end"] is not None else None})
        out[rid(first)] = e
    return out


def store(M, plays):
    """In place: `p["facts3"]["second_leg"]` on every flag play whose run or answer is a first leg; returns how many plays carry one."""
    L = legs(M)
    if not L: return 0
    n = 0
    tells = {}
    for p in plays:
        if p.get("play") != "flag": continue
        for k in ("run_id", "answer_id"):
            if p.get(k): tells.setdefault(p[k], []).append(p["id"])
    for p in plays:
        if p.get("play") != "flag": continue
        rows = []
        for side, k in (("run", "run_id"), ("answer", "answer_id")):
            e = L.get(p.get(k))
            if e is None: continue
            x = {kk: v for kk, v in e.items() if kk != "second_ids"}
            x["side"] = side
            x["told_by"] = sorted({i for s in e["second_ids"] for i in tells.get(s, ()) if i != p["id"]})
            rows.append(x)
        if rows:
            p.setdefault("facts3", {})["second_leg"] = rows; n += 1
    return n
