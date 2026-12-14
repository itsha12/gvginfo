"""C13b (Fable Analysis 17's addition: Infuse Health). Writes c13b_out/: per attempt rid, t, target, killed, s; inf_carry (backline monks of his team
 carrying Infuse Health, not him); inf_ready (those alive, in cast range and with it off recharge at the first big hit and at +0.2 s); heal_open_skills
 (missed heal chances: [monk, skills]).
Built from c13_ex.py.

C13 (Job 2 of fa16-his-eleven-points.md): H35's kill attempts with the prot skills named. Read only; scratch.
python c13_ex.py OUTDIR IDS.json [workers] [n]
Per attempt (the same attempts as h35c_ex.py, same engine code): everything h35c_ex.py keeps, plus
- up_tgt: names of prot effects on the target at the first big hit (the effects record, is_prot)
- up_all: names of every enchantment effect on him then (for the R-707 check)
- sg_cast: Shield Guardian casts by a team mate that finished in the 4.5 s before the first big hit, caster within earshot then ([caster role, s from first])
- landed_named: [[skill, kind, start, finish]] for each landed prot and heal (finish from the cast record)
- cast_named: [[skill, start, outcome]] every prot cast on him (cast_on: target him, or a party prot within earshot)
- open_skills: per open-and-missed prot chance, the skills the monk could have cast ([[monk, [skills]]])
- dmg_cls: damage on him from the attackers in [first, first + 3 s] by hit class (forensics.hits_on: attack, spell, skill, other)"""
import sys, os, json, time, traceback, collections
ENG = r"C:\Users\jhenr\code\gvginfo\.claude\worktrees\confident-banach-c27f5d\tools\replay_analysis"
FIX = 0.9


def one(args):
    rid, out = args
    P_OUT = os.path.join(out, rid + ".json")
    if os.path.exists(P_OUT): return rid, "had"
    sys.path.insert(0, ENG); os.chdir(ENG)
    try:
        from replaylib import Match
        from state import GameState
        from scoreboard import Scoreboard
        import moments, execution as EX
        from common import monk_kind
        from forensics import is_prot, EARSHOT_R
        st = GameState(Match.from_branch(rid))
        if not st.hall: json.dump({"rid": rid, "error": "no hall"}, open(P_OUT, "w")); return rid, "no hall"
        M = moments.Moments(st, Scoreboard(st)); m = M.m
        E = EX.Exec(M, rid); A = EX.attempts(E); F = E.F
        by_role = {(m.team(a), m.roles[a]): a for a in m.PL}
        hp = lambda a, u: (m.snap(a, round(u * 10)) or {}).get("hp")
        effs = m.o.get("effects") or []
        H = F.hits_on
        R, unmatched = [], 0
        for r in A:
            tgt, tm, first = r["id"], r["tm"], r["t"]
            dt = 3 - tm
            ti = int(first)
            main = {k: (len(M.MAIN[k][ti]) if ti < len(M.MAIN[k]) and M.MAIN[k][ti] is not None else None) for k in (tm, dt)}
            land, landn = [], []
            for x in r.get("landed") or []:
                if x.get("kind") not in ("prot", "heal"): continue
                h = by_role.get((dt, x["who"]))
                cs = [c for c in F._by_agent.get(h, ()) if abs((c[2] - first) - x["at"]) <= 0.06] if h else []
                c = next((c for c in cs if EX.tname(F, c[1]) == x["skill"]), None) or next((c for c in cs if F.cast_on(c, tgt)), None)
                fin = round(c[3] - first, 2) if c is not None and c[3] is not None else None
                if fin is None: unmatched += 1
                land.append([x["kind"], x["at"], fin]); landn.append([x["skill"], x["kind"], x["at"], fin])
            dm = [x for x in r["missed"] if x.get("side") == "defence"]
            up_all = sorted({F.sname(e[3]) for e in effs if e[2] == "e" and e[5] == tgt and e[0] is not None and e[0] <= first * 10 and (e[1] is None or e[1] >= first * 10)})
            sg = []
            for h in F.players(dt):
                for c in F._by_agent.get(h, ()):
                    if c[4] != "finished" or c[3] is None or c[1] is None: continue
                    if "Shield Guardian" not in (F.sdata(c[1]).get("name") or ""): continue
                    if not (first - 4.5 <= c[3] <= first): continue
                    if h == tgt or (F.dist(h, tgt, c[3]) or 1e9) <= EARSHOT_R: sg.append([m.roles[h], round(c[3] - first, 2)])
            cls = collections.Counter()
            att = set(by_role.get((tm, a)) for a in r["attackers"])
            for hit in H(tgt):
                if first - 1e-6 <= hit[0] <= first + 3 and hit[2] in att: cls[hit[3] or "other"] += hit[1]
            from common import CAST_R
            inf = []
            for h in F.players(dt):
                if h == tgt or monk_kind(m, h) != "backline": continue
                for sid in (m.A[h].get("bar") or []):
                    if sid and "Infuse Health" in (F.sdata(sid).get("name") or ""): inf.append((h, sid))
            rd = []
            for h, sid in inf:
                sd = F.sdata(sid)
                ok = any(F.alive(h, u) and (F.dist(h, tgt, u) or 1e9) <= CAST_R and F.ready(h, sid, sd, u, hands=False, dis=False) for u in (first, first + 0.2))
                if ok: rd.append(m.roles[h])
            R.append({"t": first, "target": r["target"], "killed": r["killed"], "s": r["s"], "inf_carry": [m.roles[h] for h, _ in inf], "inf_ready": rd,
                      "heal_open_skills": [[x.get("by"), x.get("skills") or []] for x in dm if x["kind"] == "heal" and x.get("chance")]})
        json.dump({"rid": rid, "over": M.over, "unmatched": unmatched, "attempts": R}, open(P_OUT, "w"))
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
