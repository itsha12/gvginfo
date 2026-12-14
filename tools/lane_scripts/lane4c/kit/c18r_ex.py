"""C18 row 6 as worded (a res on a prot monk; joins H11). Scratch, read only.
  python c18r_ex.py OUTDIR IDS.json [workers] [first n]
Per match: every player's bar tags (Aegis on bar, backline monk, prot-by-bar counts); every death before the end with execution.death_after and
the res ready; every res cast a team-mate began on a dead player while he lay dead (Forensics.casts, a resurrection-tagged skill), with:
outcome (finished / interrupted / hit while Dazed / cancelled), the caster dead or knocked down inside the cast, an Aegis on the caster at any
moment of the cast (effects), living team-mates carrying Aegis at the start, enemies alive within CAST_R of the caster at the start, enemies
alive within CAST_R with an on-demand interrupt ready (Forensics.ready, hands free), and the raw events behind the cast (R-707 check)."""
import sys, os, json, time, traceback, collections
ENG = r"C:\Users\jhenr\code\gvginfo\.claude\worktrees\confident-banach-c27f5d\tools\replay_analysis"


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
        from common import monk_kind, skill_row, CAST_R
        st = GameState(Match.from_branch(rid))
        if not st.hall: json.dump({"rid": rid, "error": "no hall"}, open(P_OUT, "w")); return rid, "no hall"
        M = moments.Moments(st, Scoreboard(st)); m, over = M.m, M.over
        E = EX.Exec(M, rid); F = E.F
        F.casts()
        PL = [a for tm in st.teams for a in st.players[tm]]
        P = {}
        for a in PL:
            rows = [r for r in (skill_row(b, m.sk(b)) for b in m.A[a].get("bar") or [] if b) if r]
            el = [r for r in rows if r.get("elite")]
            P[a] = {"tm": m.team(a), "role": m.role(a), "monk": monk_kind(m, a), "aegis": any(r["name"].startswith("Aegis") for r in rows),
                    "prot_n": sum(1 for r in rows if r.get("attr") == "Protection Prayers"), "heal_n": sum(1 for r in rows if r.get("attr") == "Healing Prayers"),
                    "elite_attr": el[0].get("attr") if el else None, "nbar": len(rows)}
        isres = lambda sid: sid is not None and ((EX.tag_of(F, sid) or {}).get("what") or "").startswith("resurrect")
        intr = {}
        for a in PL:
            intr[a] = [(sid, F.sdata(sid)) for sid in (m.A[a].get("bar") or []) if sid and EX.intr_kind(F.sdata(sid) or {}) is not None]
        aeg_eff = collections.defaultdict(list)           # caster-target -> [(t0, t1)] of an Aegis on him
        for e in m.o.get("effects") or []:
            if e[2] == "e" and e[0] is not None and F.sname(e[3]).startswith("Aegis"):
                aeg_eff[e[5]].append((e[0] / 10, (e[1] / 10) if e[1] is not None else 1e9))
        raw = collections.defaultdict(list)
        for e in F.ev:
            if e[1] in ("cs", "cf", "ir", "cx"): raw[e[2]].append((round(e[0] / 10, 1), e[1], e[3], e[4]))
        D = []
        for a in PL:
            tm = m.team(a)
            for td in st.death_times.get(a, ()):
                if td >= over: continue
                rs = EX.raised(E, a, td)
                da = EX.death_after(E, a, td, rs)
                end = td + da["dead_s"]
                ready = [m.role(b) for b in st.players[tm] if b != a and st.alive(b, td) and features._res_ready(M.sb, b, td)]
                C = []
                for h in st.players[tm]:
                    if h == a: continue
                    for c in F._by_agent.get(h, ()):
                        if c[5] != a or c[3] is None or not isres(c[1]) or not (td < c[2] <= end + .05): continue
                        t0, t1 = c[2], c[3]
                        foes = [f for f in st.players[3 - tm] if st.alive(f, t0) and (F.dist(h, f, t0) or 1e9) <= CAST_R]
                        rdy = [f for f in foes if any(F.ready(f, sid, sd, t0, hands=False) for sid, sd in intr[f])]
                        mates = [b for b in st.players[tm] if b not in (a,) and st.alive(b, t0) and P[b]["aegis"]]
                        C.append({"by": m.role(h), "skill": F.sname(c[1]), "t0": round(t0, 1), "t1": round(t1, 1), "how": c[4],
                                  "caster_died": any(t0 <= x <= t1 + .1 for x in st.death_times.get(h, ())),
                                  "caster_kd": bool(F.kds_on(h, t0, t1)),
                                  "aegis_on": any(u0 <= t1 and u1 >= t0 for u0, u1 in aeg_eff.get(h, ())),
                                  "aegis_up_start": any(u0 <= t0 <= u1 for u0, u1 in aeg_eff.get(h, ())),
                                  "aegis_mates": [m.role(b) for b in mates], "caster_aegis": P[h]["aegis"],
                                  "foes_near": len(foes), "intr_ready": len(rdy),
                                  "raw": [x for x in raw.get(h, ()) if t0 - .2 <= x[0] <= t1 + .2]})
                D.append({"a": a, "tm": tm, "t": float(td), "res_in": float(st.next_res(td) - td), "ready": ready, "after": da,
                          "raised": rs, "casts": sorted(C, key=lambda x: x["t0"]),
                          "alive": [sum(1 for b in st.players[k] if st.alive(b, int(td) + 1)) for k in (tm, 3 - tm)]})
        json.dump({"rid": rid, "over": over, "tags": {str(k): m.tag[k] for k in st.teams}, "players": {str(a): v for a, v in P.items()}, "deaths": D},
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
