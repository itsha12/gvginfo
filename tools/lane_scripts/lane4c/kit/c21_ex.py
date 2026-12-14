"""C21, H44 and H45 (fa18-spec-h44-h45.md). Read only; scratch, in the kit.
python c21_ex.py OUTDIR IDS.json [workers] [first n]
Per match:
- players: team, role, profession, common.line, healer (phases.healer), Ritualist, backline monk (common.monk_kind), bar (in-game ids);
- arch: scoreboard.archetype per team (the engine's build label: WoC / invoke / paragon spike, hex way, double hammer balance, balance, other);
- level: every second where both teams have all eight alive (engine) and a main fight exists (ud_ex.py's: the largest Moments.fights group holding at least
  half of each team's living main team); per such second and team: damage dealers (R-1036: not a healer, Ritualists out) within range of any living
  enemy (C: frontline 300, others CAST_R), and its main group's (Moments.MAIN) damage dealers by R-457 (not a backline monk) and backline monks;
- hind: per player, every hindrance interval [start, end, kind, name, caster, close reason]: Blind, Weakness, Dazed (conditions; Daze read for non-frontline only); a hex whose skill tag triggers on
  attacking, casting or using a skill ("hex"); snared = Crippled or a hex tagged "slows" not marked not_snare ("snare"); knocked down (gvg.report, [t, t+2]
  C:); interrupted (an interrupt landed on him, [t, t]);
- removal: every cast of a removal skill (skill tags: removes conditions or hexes) with a target, [t, caster, target, name, removes];
- carry: per team, the removal skills on its bars (conditions / hexes), by player;
- att: per kill attempt (execution.attempts; key t and target id): each living damage dealer of the attacking team at the first big hit: distance to the
  target, hindered at that second (any hindrance active; knocked down in [t-2, t]; interrupted in [t-3, t]), interrupted in [t-3, t), his attack or cast
  targets in [t-2, t) (attack starts 'at' and cast starts 'cs' with a target), in the attempt's attackers; and the spike skills with a setup: casts of the
  attackers on the target in [t-3, t+0.5] whose skill tag trigger is hexed / has a condition / knocked down / moving / not moving / enchanted / health below,
  or whose skills.json requires names knockdown, hexed or Weakness, each with whether the target held that state at the cast's start."""
import sys, os, json, time, traceback, collections, re
ENG = r"C:\Users\jhenr\code\gvginfo\.claude\worktrees\confident-banach-c27f5d\tools\replay_analysis"
TAGS = os.path.join(os.environ.get("LANE_REPO", ""), "data", "model", "skill_tags.json")
SKJ = os.path.join(os.environ.get("LANE_REPO", ""), "data", "skills.json")
MELEE_R = 300          # C: a frontline player is in range of an enemy within this (melee reach plus the track's one sample a second)
SETUP_TRIG = {"hexed", "has a condition", "knocked down", "moving", "not moving", "enchanted", "health below"}
COND_WORDS = {"weakened": "weakness", "deep wound": "deep_wound", "bleeding": "bleeding", "crippled": "crippled", "burning": "burning",
              "poisoned": "poison", "cracked armor": "cracked_armor", "dazed": "dazed", "blind": "blind"}


def tags():
    s = json.load(open(TAGS, encoding="utf-8"))["skills"]
    plain = lambda n: n.replace(" (PvP)", "")
    hexes = sorted({plain(x["name"]) for x in s.values() if "Hex" in x["type"] and set(x["trigger"]) & {"attacking", "casting", "using a skill"}})
    snares = sorted({plain(x["name"]) for x in s.values() if "Hex" in x["type"] and "slows" in x["parts"] and not x["not_snare"]})
    removal = {plain(x["name"]): [r for r in x["removes"] if r in ("conditions", "hexes")] for x in s.values()
               if set(x["removes"]) & {"conditions", "hexes"} and (x["on"].get("removes") in ("ally", "self", None))}
    setup = {}
    for x in s.values():
        tr = set(x["trigger"]) & SETUP_TRIG
        if tr and ("adds damage" in x["parts"] or "disables" in x["parts"]) and x["on"].get("adds damage", x["on"].get("disables")) == "foe":
            w = x["what"].lower(); conds = [v for k, v in COND_WORDS.items() if k in w]
            setup[plain(x["name"])] = {"trig": sorted(tr), "conds": conds, "what": x["what"]}
    sj = json.load(open(SKJ, encoding="utf-8")); L = sj if isinstance(sj, list) else sj.get("skills", sj); L = L if isinstance(L, list) else list(L.values())
    for r in L:
        rq = [q.lower() for q in (r.get("requires") or [])]
        nm = plain(r.get("name", ""))
        if any(q in ("knockdown", "knockdowm", "hexed", "weakness") for q in rq):
            e = setup.setdefault(nm, {"trig": [], "conds": [], "what": "skills.json requires " + ", ".join(rq)})
            for q in rq:
                if q in ("knockdown", "knockdowm") and "knocked down" not in e["trig"]: e["trig"].append("knocked down")
                if q == "hexed" and "hexed" not in e["trig"]: e["trig"].append("hexed")
                if q == "weakness":
                    if "has a condition" not in e["trig"]: e["trig"].append("has a condition")
                    if "weakness" not in e["conds"]: e["conds"].append("weakness")
    return hexes, snares, removal, setup


def one(args):
    rid, out = args
    P_OUT = os.path.join(out, rid + ".json")
    if os.path.exists(P_OUT): return rid, "had"
    sys.path.insert(0, ENG); os.chdir(ENG)
    try:
        from replaylib import Match
        from state import GameState
        from scoreboard import Scoreboard, archetype
        import moments, execution as EX, pressure as PR
        from common import monk_kind, line, CAST_R
        from phases import healer
        HX, SN, RM, SU = tags(); HX, SN = set(HX), set(SN)
        st = GameState(Match.from_branch(rid))
        if not st.hall: json.dump({"rid": rid, "error": "no hall"}, open(P_OUT, "w")); return rid, "no hall"
        M = moments.Moments(st, Scoreboard(st)); m = M.m; T = M.T; AL = M.AL
        E = EX.Exec(M, rid); A = EX.attempts(E); F = E.F
        PL = [a for tm in st.teams for a in st.players[tm]]
        info = {}
        for a in PL:
            info[a] = {"tm": m.team(a), "role": m.roles[a], "p": m.A[a].get("p"), "s": m.A[a].get("s"), "line": line(m, a), "healer": bool(healer(m, a)),
                       "rit": m.A[a].get("p") == "Ritualist", "bm": monk_kind(m, a) == "backline", "bar": m.A[a].get("bar") or []}
        dd = {a for a in PL if not info[a]["healer"] and not info[a]["rit"]}          # R-1036
        dd457 = {a for a in PL if not info[a]["bm"]}                                     # R-457
        # hindrances
        hind = collections.defaultdict(list)
        for e in m.o.get("effects") or []:
            if e[0] is None or e[5] not in info: continue
            a0, a1 = e[0] / 10, (e[1] / 10 if e[1] is not None else None)
            if e[2] == "h":
                nm = PR._base(F.sname(e[3]))
                k = "hex" if nm in HX else "snare" if nm in SN else None
                if k: hind[e[5]].append([a0, a1 if a1 is not None else a0 + 8, k, nm, e[4], e[6]])
            elif e[2] == "c" and e[7] in ("blind", "weakness", "crippled", "dazed"):
                hind[e[5]].append([a0, a1 if a1 is not None else a0 + 8, {"blind": "blind", "weakness": "weak", "crippled": "snare", "dazed": "daze"}[e[7]],
                                   e[7], e[4], e[6]])
        for k in m.o.get("knockdowns") or []:
            if k[2] in info: hind[k[2]].append([k[0] / 10, k[0] / 10 + 2, "kd", F.sname(k[3]), k[1], None])
        for i in m.o.get("interrupts") or []:
            if i[3] in info: hind[i[3]].append([i[0] / 10, i[0] / 10, "intr", F.sname(i[2]), i[1], None])
        def hindered(a, t):
            for s_, e_, k, *_ in hind.get(a, ()):
                if k == "kd" and t - 2 <= s_ <= t: return k
                if k == "intr" and t - 3 <= s_ <= t: return k
                if k == "daze" and info[a]["line"] == "frontline": continue          # Fable Analysis 18: Daze hinders a damage dealer who is not frontline
                if k not in ("kd", "intr") and s_ <= t <= e_: return k
            return None
        # removal casts and carried removal
        removal = []
        for a in PL:
            for c in F._by_agent.get(a, ()):
                if c[1] is None: continue
                nm = PR._base(F.sname(c[1]))
                if nm in RM and c[5] is not None: removal.append([round(c[2], 1), a, c[5], nm, RM[nm], c[4]])
        carry = {tm: {str(a): [[PR._base(m.sk(b)), RM[PR._base(m.sk(b))]] for b in info[a]["bar"] if b and PR._base(m.sk(b)) in RM] for a in st.players[tm]} for tm in st.teams}
        # attack and cast targets
        tg = collections.defaultdict(list)
        for e in m.o.get("ev") or []:
            if e[1] in ("at", "cs") and e[3] is not None and e[2] in info: tg[e[2]].append((e[0] / 10, e[3]))
        # level seconds
        def main_fight(t):
            mains = {tm: {a for a in M.main_team(tm, t) if AL[a][t]} for tm in st.teams}
            if not all(mains.values()): return None
            fs = [g for g in M.fights(t) if g["n"][1] and g["n"][2] and all(len(g["ids"][tm] & mains[tm]) * 2 >= len(mains[tm]) for tm in st.teams)]
            return max(fs, key=lambda g: g["n"][1] + g["n"][2]) if fs else None
        def in_range(a, t):
            r = MELEE_R if info[a]["line"] == "frontline" else CAST_R
            for b in st.players[3 - info[a]["tm"]]:
                if F.alive(b, t):
                    d_ = F.dist(a, b, t)
                    if d_ is not None and d_ <= r: return True
            return False
        level = []
        for t in range(0, min(int(M.over), T) + 1):
            if not all(st.alive(a, t) for a in PL): continue
            mf = main_fight(t)
            if not mf: continue
            row = [t]
            for tm in st.teams:
                mg = M.MAIN[tm][t] if t < len(M.MAIN[tm]) and M.MAIN[tm][t] is not None else frozenset()
                row += [sum(1 for a in st.players[tm] if a in dd and in_range(a, t)), sum(1 for a in mg if a in dd457), sum(1 for a in mg if info[a]["bm"]),
                        sum(1 for a in st.players[tm] if a in dd and a in mf["ids"][tm]), len(mf["ids"][tm])]
            level.append(row)
        # attempts (H45)
        att = []
        for r in A:
            tgt, tm, first = r["id"], r["tm"], r["t"]
            names = set(r["attackers"])
            rows = []
            for a in st.players[tm]:
                if a not in dd457 or not F.alive(a, first): continue
                d_ = F.dist(a, tgt, first)
                rows.append({"a": a, "dd": a in dd, "line": info[a]["line"], "dist": None if d_ is None else round(d_), "hind": hindered(a, first),
                             "intr3": len([1 for s_, e_, k, *_ in hind.get(a, ()) if k == "intr" and first - 3 <= s_ < first]),
                             "same": any(x == tgt for u, x in tg.get(a, ()) if first - 2 <= u < first), "att": info[a]["role"] in names})
            setups = []
            for a in st.players[tm]:
                if info[a]["role"] not in names: continue
                for c in F._by_agent.get(a, ()):
                    if c[1] is None or c[5] != tgt or not (first - 3 <= c[2] <= first + .5): continue
                    nm = PR._base(F.sname(c[1]))
                    if nm not in SU: continue
                    u = c[2]; need = SU[nm]; met = {}
                    for trg in need["trig"]:
                        if trg == "hexed": met[trg] = any(e[2] == "h" and e[5] == tgt and e[0] is not None and e[0] <= u * 10 and (e[1] is None or e[1] >= u * 10) for e in m.o.get("effects") or [])
                        elif trg == "enchanted": met[trg] = any(e[2] == "e" and e[5] == tgt and e[0] is not None and e[0] <= u * 10 and (e[1] is None or e[1] >= u * 10) for e in m.o.get("effects") or [])
                        elif trg == "has a condition":
                            cs_ = {e[7] for e in m.o.get("effects") or [] if e[2] == "c" and e[5] == tgt and e[0] is not None and e[0] <= u * 10 and (e[1] is None or e[1] >= u * 10)}
                            met[trg] = bool(cs_ & set(need["conds"])) if need["conds"] else bool(cs_)
                        elif trg == "knocked down":
                            sn = m.snap(tgt, round(u * 10)) or {}
                            met[trg] = sn.get("st") == "k" or bool(F.kds_on(tgt, u - 2, u))
                        elif trg in ("moving", "not moving"):
                            sn = m.snap(tgt, round(u * 10)) or {}
                            mv = sn.get("st") == "m"
                            met[trg] = None if not sn else (mv if trg == "moving" else not mv)
                        elif trg == "health below":
                            sn = m.snap(tgt, round(u * 10)) or {}
                            met[trg] = None if sn.get("hp") is None else sn["hp"] < 50
                    setups.append({"a": a, "skill": nm, "u": round(u - first, 1), "met": met, "out": c[4]})
            att.append({"t": first, "id": tgt, "tm": tm, "dd": rows, "setups": setups})
        json.dump({"rid": rid, "over": M.over, "tags": {str(k): m.tag[k] for k in st.teams},
                   "players": {str(a): v for a, v in info.items()}, "arch": {str(tm): archetype(m, tm) for tm in st.teams},
                   "level": level, "hind": {str(a): v for a, v in hind.items()}, "removal": removal, "carry": carry, "att": att}, open(P_OUT, "w"))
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
