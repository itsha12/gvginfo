"""C20 (H46, the res as execution). Scratch, read only. C18's res pool and cast reading (c18r_ex.py) taken as they are, with what H46 needs added:
  python c20_ex.py OUTDIR IDS.json [workers] [first n]
Per match: every death before the end (C18's fields: res_in, after, raised) and every res cast a team-mate began on him while he lay dead (C18's code,
copied: the same casts, checked against c18r_out by c20.py), plus per cast: the caster's agent; the Aegis effects on the caster near the cast (start, end
relative to the cast's start); every Aegis carrier on the team (alive at the start, the caster himself or not, seconds until his Aegis is recharged);
alive each side at the start; their ready interrupts in reach that can stop this cast (a signet is not a spell); their interrupt-skill casts targeted at
the caster from 1 s before the start to 3 s after the end (start, end, outcome, skill, distance), their instant interrupt uses then (no target recorded),
gvg.report's interrupt attempts on him (extras, R-639), the interrupts landed on him with the interrupter's distance; and the raw events.
Per death: the R-1045 direct results over 60 s from the death (tested.py's direct(), copied), each team's death seconds."""
import sys, os, json, time, traceback, collections
ENG = r"C:\Users\jhenr\code\gvginfo\.claude\worktrees\confident-banach-c27f5d\tools\replay_analysis"
PIT = ("knight", "archer", "bodyguard")


def flag_runs(M):                                   # tested.py (round-first-readings), copied
    import moments
    from state import d
    st, over = M.st, M.over
    out = []
    for L in M.flag_lives():
        tm = L["team"]
        ser = [c for c in L["carries"] if c[0] in L.get("serious", {c[0] for c in L["carries"]})]
        leave = None
        for a, s, e in ser:
            for t in range(int(s), min(int(e if e is not None else over), int(over)) + 1):
                if M.zone(a, t) not in moments.HOME and t < len(M.P[a]) and M.P[a][t] and d(M.P[a][t], M.spawn[tm]) >= moments.SPAWN_R:
                    leave = (a, t); break
            if leave: break
        if not leave or leave[1] >= over: continue
        a, t = leave
        out.append({"tm": tm, "start": L["start"], "leave": t, "runner": a, "end": L["end"], "how": L["how"]})
    return sorted(out, key=lambda r: r["leave"])


def _boost_ticks(caps, over, every):
    B = {1: [], 2: []}
    for i, (ct, who) in enumerate(caps):
        end = caps[i + 1][0] if i + 1 < len(caps) else over
        B[who] += [ct + every * k for k in range(1, int((end - ct) // every) + 1)]
    return B


class Ctx:
    def __init__(self, M):
        from common import BOOST_EVERY
        st, over = M.st, M.over
        self.over = over
        self.dts = {tm: sorted((td, a) for a in st.players[tm] for td in st.death_times.get(a, ()) if td < over) for tm in st.teams}
        self.npcs = M._npc_deaths()
        self.runs = flag_runs(M)
        self.caps = sorted((r["end"], r["tm"]) for r in self.runs if r["how"] == "captured" and r["end"] is not None)
        self.B = _boost_ticks(self.caps, over, BOOST_EVERY)
        self.dp = {(a, td): max(0.0, float(st.morale(a, td - 0.5)) - float(st.morale(a, td + 2))) for tm in st.teams for td, a in self.dts[tm]}


def direct(C, tm, t, end):
    if end > C.over + 1e-6: return None
    foe = 3 - tm
    k = [(td, a) for td, a in C.dts[foe] if t <= td < end]; o = [(td, a) for td, a in C.dts[tm] if t <= td < end]
    oc = [c for c, h in C.caps if h == tm and t < c <= end]; tc = [c for c, h in C.caps if h == foe and t < c <= end]
    nb = next((b for b in C.B[foe] if b > t), None)
    nl = lambda side: [kd for u, s, kd in C.npcs if s == side and t <= u < end]
    tn, on = nl(foe), nl(tm)
    return {"kills": len(k), "own_deaths": len(o), "our_flags_in": len(oc), "ours_before_their_boost": bool(oc and (nb is None or oc[0] < nb)),
            "their_flags_in": len(tc), "our_boosts": sum(1 for b in C.B[tm] if t <= b < end), "their_boosts": sum(1 for b in C.B[foe] if t <= b < end),
            "their_pit": sum(1 for x in tn if x in PIT), "their_npcs": sum(1 for x in tn if x != "guild_lord"), "their_lord": "guild_lord" in tn,
            "our_pit_lost": sum(1 for x in on if x in PIT), "our_npcs_lost": sum(1 for x in on if x != "guild_lord"), "our_lord": "guild_lord" in on,
            "dp_on_them": round(sum(C.dp[(a, td)] for td, a in k)), "dp_on_us": round(sum(C.dp[(a, td)] for td, a in o))}


def one(args):
    rid, out = args
    P_OUT = os.path.join(out, rid + ".json")
    if os.path.exists(P_OUT): return rid, "had"
    sys.path.insert(0, ENG); os.chdir(ENG)
    try:
        from replaylib import Match
        from state import GameState
        from scoreboard import Scoreboard
        import moments, features, execution as EX
        from forensics import _act
        from common import monk_kind, skill_row, CAST_R
        mt = Match.from_branch(rid)
        st = GameState(mt)
        if not st.hall: json.dump({"rid": rid, "error": "no hall"}, open(P_OUT, "w")); return rid, "no hall"
        M = moments.Moments(st, Scoreboard(st)); m, over = M.m, M.over
        E = EX.Exec(M, rid); F = E.F
        F.casts()
        try: XA = mt.extras().o.get("attempts") or []
        except Exception as e: XA = None
        CX = Ctx(M)
        PL = [a for tm in st.teams for a in st.players[tm]]
        P, AEG = {}, {}
        for a in PL:
            rows = [(b, r) for b, r in ((b, skill_row(b, m.sk(b))) for b in m.A[a].get("bar") or [] if b) if r]
            ag = [b for b, r in rows if r["name"].startswith("Aegis")]
            if ag: AEG[a] = (ag[0], F.sdata(ag[0]))
            P[a] = {"tm": m.team(a), "role": m.role(a), "monk": monk_kind(m, a), "aegis": bool(ag)}
        isres = lambda sid: sid is not None and ((EX.tag_of(F, sid) or {}).get("what") or "").startswith("resurrect")
        intr = {a: [(sid, F.sdata(sid), EX.intr_kind(F.sdata(sid) or {})) for sid in (m.A[a].get("bar") or []) if sid and EX.intr_kind(F.sdata(sid) or {}) is not None] for a in PL}
        intr_ids = {a: {s for s, _, _ in intr[a]} for a in PL}
        aeg_eff = collections.defaultdict(list)
        for e in m.o.get("effects") or []:
            if e[2] == "e" and e[0] is not None and F.sname(e[3]).startswith("Aegis"):
                aeg_eff[e[5]].append((e[0] / 10, (e[1] / 10) if e[1] is not None else 1e9, e[4]))
        raw = collections.defaultdict(list); inst = collections.defaultdict(list)
        for e in F.ev:
            if e[1] in ("cs", "cf", "ir", "cx"): raw[e[2]].append((round(e[0] / 10, 1), e[1], e[3], e[4]))
            if e[1] == "ca" and e[4] is not None: inst[e[2]].append((e[0] / 10, e[4]))
        D = []
        for a in PL:
            tm = m.team(a)
            for td in st.death_times.get(a, ()):
                if td >= over: continue
                rs = EX.raised(E, a, td)
                da = EX.death_after(E, a, td, rs)
                end = td + da["dead_s"]
                C = []
                for h in st.players[tm]:
                    if h == a: continue
                    for c in F._by_agent.get(h, ()):
                        if c[5] != a or c[3] is None or not isres(c[1]) or not (td < c[2] <= end + .05): continue
                        t0, t1 = c[2], c[3]
                        sd = F.sdata(c[1]); spell = "Spell" in (sd.get("type") or "")
                        foes = [f for f in st.players[3 - tm] if st.alive(f, t0) and (F.dist(h, f, t0) or 1e9) <= CAST_R]
                        rdy_all = [f for f in foes if any(F.ready(f, sid, s, t0, hands=False) for sid, s, k in intr[f])]
                        rdy_ok = [f for f in foes if any(F.ready(f, sid, s, t0, hands=False) for sid, s, k in intr[f] if k == "any" or (k == "spell" and spell))]
                        carriers = []
                        for b, (sid, s) in AEG.items():
                            if m.team(b) != tm or b == a: continue
                            lu = F.last_use(b, sid, t0 - .01)
                            carriers.append({"b": b, "self": b == h, "alive": bool(st.alive(b, t0)), "ready_in": round(max(0.0, lu + _act(s.get("recharge")) - t0), 1),
                                             "dist": (round(F.dist(b, h, t0)) if F.dist(b, h, t0) is not None else None)})
                        enemy_casts = []
                        for f in st.players[3 - tm]:
                            for x in F._by_agent.get(f, ()):
                                if x[5] == h and x[1] in intr_ids[f] and t0 - 1 <= x[2] <= t1 + 3:
                                    dd = F.dist(f, h, x[2])
                                    enemy_casts.append({"f": f, "s": round(x[2] - t0, 1), "e": round((x[3] or x[2]) - t0, 1), "how": x[4], "skill": F.sname(x[1]),
                                                        "dist": round(dd) if dd is not None else None})
                            for (u, sid) in inst.get(f, ()):
                                if sid in intr_ids[f] and t0 - 1 <= u <= t1 + 3:
                                    dd = F.dist(f, h, u)
                                    enemy_casts.append({"f": f, "s": round(u - t0, 1), "e": round(u - t0, 1), "how": "instant", "skill": F.sname(sid),
                                                        "dist": round(dd) if dd is not None else None, "untargeted": True})
                        landed = []
                        for (u, by, sk, sk2, tg, ms) in F.intr_on(h, t0 - .2, t1 + .5):
                            dd = F.dist(by, h, u) if by is not None else None
                            landed.append({"t": round(u - t0, 1), "by": by, "skill": sk, "stopped": sk2, "dist": round(dd) if dd is not None else None})
                        xa = None if XA is None else [[r[0] - t0 * 10 if r[0] is not None else None, r[2], F.sname(r[3]), r[5], r[6]] for r in XA
                                                     if r[4] == h and r[0] is not None and (t0 - 1) * 10 <= r[0] <= (t1 + 3) * 10]
                        C.append({"h": h, "by": m.role(h), "skill": F.sname(c[1]), "spell": spell, "t0": round(t0, 1), "t1": round(t1, 1), "how": c[4],
                                  "caster_died": any(t0 <= x <= t1 + .1 for x in st.death_times.get(h, ())),
                                  "caster_kd": bool(F.kds_on(h, t0, t1)),
                                  "aeg": [(round(u0 - t0, 1), round(min(u1, 9999) - t0, 1), by) for u0, u1, by in aeg_eff.get(h, ()) if u1 >= t0 - 3 and u0 <= t1 + 3],
                                  "carriers": carriers, "foes_near": len(foes), "intr_ready": len(rdy_all), "intr_ready_ok": len(rdy_ok),
                                  "alive": [sum(1 for b in st.players[k] if st.alive(b, t0)) for k in (tm, 3 - tm)],
                                  "enemy_intr": enemy_casts, "landed": landed, "xattempts": xa,
                                  "raw": [x for x in raw.get(h, ()) if t0 - .2 <= x[0] <= t1 + .2]})
                D.append({"a": a, "tm": tm, "t": float(td), "res_in": float(st.next_res(td) - td), "after": da, "raised": rs,
                          "casts": sorted(C, key=lambda x: x["t0"]), "r60": direct(CX, tm, td, td + 60),
                          "alive": [sum(1 for b in st.players[k] if st.alive(b, int(td) + 1)) for k in (tm, 3 - tm)]})
        json.dump({"rid": rid, "over": over, "tags": {str(k): m.tag[k] for k in st.teams}, "players": {str(a): v for a, v in P.items()},
                   "deaths_by_team": {str(tm): [td for td, _ in CX.dts[tm]] for tm in st.teams}, "xa_ok": XA is not None, "deaths": D},
                  open(P_OUT, "w"))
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
            if n % 50 == 0: print(n, f"{time.time() - t0:.0f}s", flush=True)
    print(f"done {n} {time.time() - t0:.0f}s", flush=True)
