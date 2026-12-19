"""Scratch, never to land (round 12, job C5): writes the switch of the count into the engine's own files. Run once, from the repository root; kept so that the change can be read in one place.
SPLIT_MERGED unset: main's reading. "A": R-519's question alone (the numbers). "B": A, and the split's own end. SPLIT_OUT: a folder for each match's facts."""
def sub(path, pairs):
    s = open(path, "rb").read().decode("utf8"); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    for old, new in pairs:
        assert s.count(old) == 1, (path, s.count(old), old[:80])
        s = s.replace(old, new)
    open(path, "wb").write(s.replace("\n", nl).encode("utf8"))
MOM = [("""            self._nums = self._numbers_by_fight()
        return self._nums
""", """            import os
            arm = os.environ.get("SPLIT_MERGED", "")
            self._free = self._merged_free()
            keep = (self._cands, self._side)
            if arm:                                          # scratch, job C5
                self._cands = {k: v for k, v in keep[0].items() if k not in self._free}
                self._side = dict(keep[1]); self._side.update({k: "main" for k in self._free})
            self._nums = self._numbers_by_fight()
            if arm != "B": self._cands, self._side = keep
        return self._nums

    def _merged_free(self):
        \"\"\"Scratch, job C5 (R-1094): {(player, reading): [the first reading of the merge, "split" or "defence"]}: the readings at which a player main counts on a split,
        or on its defence, stands in a followed fight where that split's group is merged with its team's others. The group: the split players of a team in one
        followed fight. Merged: a monk (`_healers`) of either in casting range of a player of the other, both in the same followed fight, held JOIN_S with breaks
        under JOIN_S not counted, dated from its start, until the test has failed for JOIN_S running. Two groups merge only if they had parted: a player in range
        of his team at his first reading on the split is "together" until the test has failed for JOIN_S, and is left as main tells him.\"\"\"
        S, H, F, told, side, T = SPLIT_STEP, self._healers(), self._followed(), self._cands or {}, self._side, self.T
        up = lambda a, u: bool(self.AL[a][u]) and bool(self.P[a][u])
        on = lambda a, t: told.get((a, t)) == "split" and side.get((a, t)) != "main"
        free, self._together = {}, []
        for tm in self.st.teams:
            foe = next(k for k in self.st.teams if k != tm); state, since, seen = {}, {}, {}
            for t in range(0, T + 1, S):
                for a in list(seen):
                    if not up(a, t): seen.pop(a)
                live = [a for a in self.st.players[tm] if up(a, t)]
                O = [a for a in live if on(a, t)]; rest = [a for a in live if a not in O]
                if not O: continue
                groups = collections.defaultdict(list)
                for a in O: groups[F[t].get(a) if F[t].get(a) is not None else ("alone", a)].append(a)
                for G in groups.values():
                    near = lambda u: any((a in H or b in H) and up(a, u) and up(b, u) and F[u].get(a) is not None and F[u].get(a) == F[u].get(b) and self._reach(self.P[a][u], self.P[b][u]) < CAST_R for a in G for b in rest)
                    now = near(t); hold = False
                    new = [a for a in G if a not in seen or t - seen[a] > JOIN_S]
                    if now and any(a not in new and state[a] == "apart" for a in G):
                        last, hold = t, None
                        for u in range(t + 1, T + 1):
                            if near(u): last = u
                            elif u - last >= JOIN_S: hold = False; break
                            if last - t >= JOIN_S - 1: hold = True; break
                        if hold is None: hold = True             # the match ends inside it
                    lull = not now and not any(near(u) for u in range(t, min(t + JOIN_S, T) + 1))
                    was = next((a for a in G if a not in new and state[a] == "merged"), None)
                    for a in G:
                        if a in new: state[a], since[a] = ("merged", since[was]) if was is not None and not lull else ("together" if now else "apart", t)
                        elif state[a] == "apart" and hold: state[a], since[a] = "merged", t
                        elif state[a] != "apart" and lull: state[a], since[a] = "apart", t
                        seen[a] = t
                        if state[a] == "merged": free[a, t] = [since[a], "split"]
                        elif state[a] == "together": self._together.append((a, t))
                gone = [a for a in O if (a, t) in free]
                if gone:
                    still = [a for a in O if (a, t) not in free]
                    for b in self.st.players[foe]:
                        if not up(b, t) or told.get((b, t)) != "defence" or side.get((b, t)) == "main": continue
                        f = F[t].get(b)
                        if (f is not None and any(F[t].get(a) == f for a in gone) and not any(F[t].get(a) == f for a in still)) or not still: free[b, t] = [min(since[a] for a in gone), "defence"]
        return free
"""), ("""    EXTRA[rid]["fight_by_step"] = M.fight_by_step()""", """    _c5_out(M, rid)
    EXTRA[rid]["fight_by_step"] = M.fight_by_step()"""),
 ("""    import addedsplits; EXTRA[rid]["added_splits"], EXTRA[rid]["told_split_facts"] = addedsplits.record(M, EXTRA[rid]["two_group_splits"], P), addedsplits.told_facts(M, P)""", """    import addedsplits, os
    EXTRA[rid]["told_split_facts"] = addedsplits.told_facts(M, P)
    try: EXTRA[rid]["added_splits"] = addedsplits.record(M, EXTRA[rid]["two_group_splits"], P)
    except ValueError as e:                                  # scratch, job C5: a stored record read by no play; under arm B it can meet a split it has no founder for. Said in the match's facts and counted, never passed over in silence
        if os.environ.get("SPLIT_MERGED") != "B": raise
        EXTRA[rid]["added_splits"] = []; M._c5_stops = f'added_splits: {type(e).__name__}: {e}'"""),
 ("""def _one(rid):
    try:""", """def _c5_out(M, rid):
    \"\"\"Scratch, job C5: one match's facts beside its plays.\"\"\"
    import os
    if not os.environ.get("SPLIT_OUT"): return
    m, st, F = M.m, M.st, M._followed(); nm = lambda a: [m.tag[m.team(a)], m.roles[a]]
    runs = []
    for (a, t), (u, k) in sorted(M._free.items(), key=lambda z: (str(z[0][0]), z[0][1])):
        if runs and runs[-1]["a"] == a and t - runs[-1]["to"] <= SPLIT_STEP and runs[-1]["as"] == k and runs[-1]["merged"] == u: runs[-1]["to"] = t
        else: runs.append({"a": a, "who": nm(a), "as": k, "merged": u, "from": t, "to": t})
    tog = collections.Counter(a for a, _ in M._together)
    D = {"rid": rid, "stops": getattr(M, "_c5_stops", None), "tags": [m.tag[k] for k in st.teams], "T": M.T, "free": runs, "together": [[nm(a), n * SPLIT_STEP] for a, n in tog.items()],
         "numbers": [{"f": str(e["fight_no"]), "from": int(e["counts"][0]["from"]), "to": int(e["last"]), "up": m.tag[e["adv"]], "second": bool(e.get("second")), "counts": [[list(c["n"]), int(c["from"]), c["readings"] * SPLIT_STEP, c["why"]] for c in e["counts"]]} for e in M._numbers_told],
         "split_end": [[m.tag[k[0]], k[1], v["end"], v["by"]] for k, v in sorted((getattr(M, "_split_end", None) or {}).items(), key=lambda z: (z[0][1], z[0][0]))],
         "split_at": [{"tm": m.tag[sp["tm"]], "name": sp["name"], "at": {t: [sorted(map(str, s_)), sorted(map(str, d_))] for t, (s_, d_) in sp["at"].items()}} for sp in M._split_at],
         "ids": {str(a): nm(a) for a in m.PL}, "deaths": {str(a): [float(x) for x in st.death_times.get(a, [])] for a in m.PL}}
    os.makedirs(os.environ["SPLIT_OUT"], exist_ok=True)
    with open(os.path.join(os.environ["SPLIT_OUT"], rid + ".json"), "w", encoding="utf8") as f: json.dump(D, f, default=str)


def _one(rid):
    try:""")]
JOB = [("""        ext = {a: end[a] - gap[a] for a in x["ids"]}
        nxt = min(""", """        ext = {a: end[a] - gap[a] for a in x["ids"]}
        if _c5() == "B" and getattr(M, "_cands_done", False) and not getattr(M, "_side_off", False):      # scratch, job C5: he is off it from the merge, where the merge lasts to his last reading on it
            M._numbers()
            for a in x["ids"]:
                on_ = [u for u in range(frm[a] - frm[a] % S_, min(ext[a], T) + 1, S_) if M._cands.get((a, u)) == "split" or (a, u) in M._free]
                if on_ and (a, on_[-1]) in M._free: ext[a] = min(ext[a], M._free[a, on_[-1]][0] - S_); why_end[a] = "merged"
        nxt = min("""), ("""    M._split_at = []                                                     # who each told phase counts""", """    if _c5() == "B" and getattr(M, "_cands_done", False): M._split_end = {}      # scratch, job C5
    M._split_at = []                                                     # who each told phase counts"""),
 ("""        on_split = lambda u: any(ids and sum(1 for a in ids if a in M._over(k, u - u % SPLIT_STEP)[0]) * 2""", """        off_ = M._free if _c5() else {}                                  # scratch, job C5
        on_split = lambda u: any(ids and sum(1 for a in ids if a in M._over(k, u - u % SPLIT_STEP)[0] and (a, u - u % SPLIT_STEP) not in off_) * 2"""),
 ("""                    for a in ids & (sp["at"][u][0] | sp["at"][u][1]): both[a] += SPLIT_STEP""", """                    for a in ids & (sp["at"][u][0] | sp["at"][u][1]):
                        if (a, u) not in off_: both[a] += SPLIT_STEP"""),
 ("""def split_plays(M, K, runs=None):""", """def _c5():
    import os
    return os.environ.get("SPLIT_MERGED", "")


def split_plays(M, K, runs=None):""")]
if __name__ == "__main__":
    sub("tools/replay_analysis/moments.py", MOM); sub("tools/replay_analysis/jobs.py", JOB)
