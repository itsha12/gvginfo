"""C32 (fa19-batch-3-read.md, Part 2 F): H40 again with all three kinds of kill attempt. Read only; scratch, in the kit.
python c32_ex.py OUTDIR IDS.json [workers] [first n]
Per match: every pressure attempt (execution.pressure, R-741, R-749) with what c17_ex.py reads on a spike, read at the pressure attempt's own start
(t0: the replay first finds him at or under the line, the clock the engine's chances use, R-748). The hits inside 0.5 s are not read on pressure.
Also, for the spikes and bursts (execution.attempts, the same records c17_out holds), the keys needed to join both kinds:
- each pressure attempt: after_spike (the spike attempt going on, no attempt of its own), spikes inside it, and whether its death is credited to a
  killed spike (a killed spike on him ending within 0.3 s of his death: execution.deaths' own rule) or to the pressure attempt;
- each spike or burst: whether a pressure attempt that continues it (after_spike) killed him, and when.
Monks' `att_on` counts attempts of every kind (spikes, bursts and pressure not after_spike)."""
import sys, os, json, time, traceback, collections, bisect
ENG = r"C:\Users\jhenr\code\gvginfo\.claude\worktrees\confident-banach-c27f5d\tools\replay_analysis"
TAGS = os.path.join(os.environ.get("LANE_REPO", ""), "data", "model", "skill_tags.json")
ATT_BEFORE = 3


def cast_hexes():
    s = json.load(open(TAGS, encoding="utf-8"))["skills"]
    return sorted({x["name"].replace(" (PvP)", "") for x in s.values() if "Hex" in x["type"] and set(x["trigger"]) & {"casting", "using a skill"}})


def patch_line(kind):
    """C32's check 2(a) (fa20): Forensics.danger with its line read per sample in place of DANGER_HP points, nothing else changed (the source is
    taken from the engine and only the line's test replaced). share: health at or under 225/480 of his maximum then (his track's health %, which is a
    share of Forensics.max_health). dp: 225 points scaled by his death penalty or morale only, 225 x (1 + morale/100), so it is 225 at none."""
    import inspect, textwrap, forensics
    if getattr(forensics.Forensics, "_c32_line", None): return        # once a process
    src = textwrap.dedent(inspect.getsource(forensics.Forensics.danger))
    old = "0 < h <= hp for i, h in enumerate(H)]"
    assert src.count(old) == 1
    src = src.replace(old, "0 < h <= _LINE(self, a, ts[i], hp) for i, h in enumerate(H)]")
    def _line_share(self, a, t, hp):
        mx = self.max_health(a, t)
        return 1e9 if mx is None else mx * 225 / 480
    def _line_dp(self, a, t, hp):
        self.max_health(a, t)                       # builds self._mo
        mor = 0
        for u, n in (self._mo or {}).get(a, ()):
            if u < t - .5: mor = n
            else: break
        return 225 * (1 + mor / 100)
    ns = dict(vars(forensics)); ns["_LINE"] = {"share": _line_share, "dp": _line_dp}[kind]
    exec(src, ns)
    forensics.Forensics.danger = ns["danger"]
    forensics.Forensics._c32_line = kind


def one(args):
    rid, out = args
    P_OUT = os.path.join(out, rid + ".json")
    if os.path.exists(P_OUT): return rid, "had"
    sys.path.insert(0, ENG); os.chdir(ENG)
    try:
        if os.environ.get("LINE"): patch_line(os.environ["LINE"])
        from replaylib import Match
        from state import GameState
        from scoreboard import Scoreboard
        import moments, execution as EX, pressure as PR
        from forensics import is_prot, is_heal
        from common import monk_kind, line, CAST_R
        CH = set(cast_hexes())
        st = GameState(Match.from_branch(rid))
        if not st.hall: json.dump({"rid": rid, "error": "no hall"}, open(P_OUT, "w")); return rid, "no hall"
        M = moments.Moments(st, Scoreboard(st)); m = M.m; T = M.T; AL = M.AL
        E = EX.Exec(M, rid); A = EX.attempts(E); Q = EX.pressure(E, A); F = E.F
        monks = {tm: [a for a in st.players[tm] if monk_kind(m, a) == "backline"] for tm in st.teams}
        is_intr = lambda sd: EX.intr_kind(sd) is not None
        hexes, conds = collections.defaultdict(list), collections.defaultdict(list)
        for e in m.o.get("effects") or []:
            if e[0] is None: continue
            a0, a1 = e[0] / 10, (e[1] / 10 if e[1] is not None else None)
            if e[2] == "h":
                nm = PR._base(F.sname(e[3]))
                if nm in CH: hexes[e[5]].append((a0, a1 if a1 is not None else a0 + 8, nm, a1 is None))
            elif e[2] == "c" and e[7] in ("blind", "weakness", "deep_wound", "dazed"):
                conds[(e[5], e[7])].append((a0, a1))
        def cond_at(a, c, t): return any(s_ <= t and (e_ is None or e_ >= t) for s_, e_ in conds.get((a, c), ()))
        def cond_over(a, c, t0, t1): return any(s_ <= t1 and (e_ is None or e_ >= t0) for s_, e_ in conds.get((a, c), ()))
        ground = collections.defaultdict(list)
        try:
            for caster, pl, sk, hits in EX.area_hits(E):
                for u, n in hits: ground[pl].append((u, n, caster, sk))
        except Exception: ground = None
        intr_sk = {a: [(sid, sd) for sid, sd in EX._role_skills(F, a, is_intr)] for a in m.PL}
        intr_casts = {a: sorted(c[2] for c in F._by_agent.get(a, ()) if c[1] is not None and any(c[1] == sid for sid, _ in intr_sk[a])) for a in m.PL}
        mf_cache = {}
        def main_fight(t):
            t = int(t)
            if t in mf_cache: return mf_cache[t]
            r = None
            if 0 <= t <= T:
                mains = {tm: {a for a in M.main_team(tm, t) if AL[a][t]} for tm in st.teams}
                if all(mains.values()):
                    fs = [g for g in M.fights(t) if g["n"][1] and g["n"][2] and all(len(g["ids"][tm] & mains[tm]) * 2 >= len(mains[tm]) for tm in st.teams)]
                    r = max(fs, key=lambda g: g["n"][1] + g["n"][2]) if fs else None
            mf_cache[t] = r
            return r
        # attempts of every kind that stand as their own attempt, by attacking team: (start, target id)
        att_by = collections.defaultdict(list)
        for r in A: att_by[r["tm"]].append((r["t"], r["id"]))
        for q in Q:
            if q["after_spike"] is None: att_by[q["tm"]].append((q["t"], q["id"]))
        role_of = lambda nm_, tm: next((p for p in m.PL if m.roles[p] == nm_ and m.team(p) == tm), None)
        TR = m.TR
        R = []
        for q in Q:
            tgt, tm, t0 = q["id"], q["tm"], q["t"]
            dt = 3 - tm; ti = int(t0); t1 = t0 + q["s"]
            # the death's credit (execution.deaths: a killed spike ending within 0.3 s of the death wins)
            credit = None
            if q["killed"]:
                sp = [r for r in A if r["killed"] and r["tm"] == tm and r["id"] == tgt and abs(r["t"] + r["s"] - t1) <= 0.3]
                credit = "spike" if sp else "pressure"
            mk = []
            for h in monks[dt]:
                if h == tgt: continue
                row = {"id": h, "role": m.roles[h], "alive": bool(F.alive(h, t0))}
                row["kd"] = [round(k[0] - t0, 1) for k in F.kds_on(h, t0 - 5, t0 + 2)]
                row["dazed"] = cond_over(h, "dazed", t0 - 5, t0 + 2)
                row["intr"] = [round(i[0] - t0, 1) for i in F.intr_on(h, t0 - 5, t0 + 2) if i[1] in m.PL and m.team(i[1]) == tm]
                row["hex"] = sorted({nm for a0, a1, nm, _ in hexes.get(h, ()) if a0 <= t0 + 2 and a1 >= t0 - 5})
                row["att_on"] = [round(u - t0, 1) for u, x in att_by[tm] if x == h and t0 - 5 <= u <= t0 + 2]
                mk.append(row)
            ak = []
            for nm_ in q["attackers"]:
                a = role_of(nm_, tm)
                if a is None: continue
                ak.append({"role": nm_, "blind": cond_at(a, "blind", t0), "weak": cond_at(a, "weakness", t0),
                           "intr": len([i for i in F.intr_on(a, t0 - 3, t0 + .5) if i[1] in m.PL and m.team(i[1]) == dt]),
                           "kd": len(F.kds_on(a, t0 - 3, t0 + .5))})
            # interrupts kept or spent, at the attackers' first cast on him from -3 s to t0 (else t0)
            atk = [p for p in (role_of(n_, tm) for n_ in q["attackers"]) if p is not None]
            sp_c = [c[2] for a in atk for c in F._by_agent.get(a, ()) if c[5] == tgt and t0 - 3 <= c[2] <= t0 and c[1] is not None]
            u0 = min(sp_c) if sp_c else t0
            carriers = [f for f in st.players[dt] if intr_sk.get(f) and F.alive(f, u0)]
            ready = [f for f in carriers if any(EX._ready(F, f, sid, sd, u0) for sid, sd in intr_sk[f])]
            used = [f for f in carriers if any(u0 - 5 <= u < u0 for u in intr_casts[f])]
            ikeep = None if not carriers else "kept" if ready else "spent" if used else "neither"
            # strips on him (attempts' own rows, against t0)
            strips = [r for r in E.R.get("strips", ()) if r["team"] == m.tag[tm] and r["target"] == m.roles[tgt] and t0 - ATT_BEFORE <= r["t"] <= t1]
            srows = sorted([round(r["t"] - t0, 1), EX.tname(F, off[0]) if off else r["enchantment"], (r["skill"] or "").replace(" PvP", ""),
                            bool(off and is_prot(F.sdata(off[0]))), bool(off and is_heal(F.sdata(off[0]))), (r["skill"] or "").replace(" PvP", "") in EX.STRIP_HITS]
                           for r in strips for off in [EX.ench_off(E).get((tgt, round(r["t"] * 10), r["enchantment"]))])
            hb = [x for x in EX.hurt_before(E, tgt, t0) if x["to"] <= 2.0]
            gr = None if ground is None else [(round(u - t0, 1), n, sk) for u, n, c_, sk in ground.get(tgt, ()) if t0 - 2 <= u < t0 and m.team(c_) == tm]
            dw = [(s_, e_) for s_, e_ in conds.get((tgt, "deep_wound"), ()) if s_ <= t0 and (e_ is None or e_ >= t0)]
            dw_end = None if not dw else (None if any(e_ is None for _, e_ in dw) else round(max(e_ for _, e_ in dw) - t0, 1))
            prev = [t0 - u for u, x in att_by[tm] if x != tgt and t0 - 5 <= u < t0]
            mg = M.MAIN[dt][ti] if ti < len(M.MAIN[dt]) and M.MAIN[dt][ti] is not None else frozenset()
            mf = main_fight(t0)
            near_monk = any(F.alive(h, t0) and (F.dist(h, tgt, t0) or 1e9) <= CAST_R for h in monks[dt] if h != tgt)
            kdt = F.kds_on(tgt, t0 - 2, t0 + .5)
            # his health on the raw track: last sample 0.1 s or more before t0 (c17_hp_ex.py's)
            hpb = None
            Tr = TR.get(str(tgt))
            if Tr:
                i = bisect.bisect_right(Tr["t"], t0 * 10 - 1) - 1
                while i >= 0 and Tr["hp"][i] is None: i -= 1
                if i >= 0: hpb = [Tr["hp"][i], round(t0 - Tr["t"][i] / 10, 1)]
            rec = {k: q.get(k) for k in ("t", "told", "tm", "team", "target", "id", "killed", "how", "s", "pact", "attackers", "dmg", "spikes", "after_spike", "prots_up", "set")}
            rec.update({"kind": "pressure", "hurt": None, "credit": credit, "def": m.tag[dt], "strip_rows": srows,
                        "line": line(m, tgt), "monk": monk_kind(m, tgt) == "backline", "morale": float(st.morale(tgt, t0)),
                        "hp0": (m.snap(tgt, round(t0 * 10)) or {}).get("hp"), "hp_pts": F.health(tgt, t0 - .05), "hpb": hpb,
                        "in_mg": tgt in mg, "mg_def": len(mg), "in_mf": bool(mf and tgt in mf["ids"][dt]), "mf_n": [mf["n"][1], mf["n"][2]] if mf else None,
                        "near_monk": near_monk, "kd_tgt": [round(k[0] - t0, 1) for k in kdt],
                        "mk": mk, "ak": ak, "u0": round(u0 - t0, 1), "ikeep": ikeep, "n_carriers": len(carriers), "n_ready": len(ready),
                        "hb": hb, "ground": gr, "dw": bool(dw), "dw_end": dw_end, "prev": round(min(prev), 1) if prev else None,
                        "alive_def": sum(1 for a in st.players[dt] if F.alive(a, t0)), "alive_att": sum(1 for a in st.players[tm] if F.alive(a, t0))})
            R.append(rec)
        # spikes and bursts: prev across every kind, monks' att_on across every kind, a pressure continuation that killed
        S = []
        for r in A:
            tgt, tm, first = r["id"], r["tm"], r["t"]
            cont = [q for q in Q if q["after_spike"] is not None and q["tm"] == tm and q["id"] == tgt and abs(q["after_spike"] - first) < 0.05]
            ck = [q for q in cont if q["killed"]]
            prev = [first - u for u, x in att_by[tm] if x != tgt and first - 5 <= u < first]
            att_on = {str(h): [round(u - first, 1) for u, x in att_by[tm] if x == h and first - 5 <= u <= first + 2] for h in monks[3 - tm] if h != tgt}
            S.append({"t": first, "tm": tm, "id": tgt, "killed": r["killed"], "s": r["s"], "hurt": r["hurt"], "prev_all": round(min(prev), 1) if prev else None,
                      "att_on_all": att_on, "cont": len(cont), "cont_killed": bool(ck), "cont_end": round(ck[0]["t"] + ck[0]["s"] - first, 1) if ck else None})
        json.dump({"rid": rid, "over": M.over, "pressure": R, "spikes": S, "n_att": len(A), "n_prs": len(Q)}, open(P_OUT, "w"))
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
    with mp.Pool(W) as pool:
        for rid, s in pool.imap_unordered(one, [(r, OUT) for r in ids], chunksize=1):
            n += 1
            if s not in ("ok", "had"): print(rid, s, flush=True)
    print(f"done {n} {time.time() - t0:.0f}s", flush=True)
