"""Round 4's acceptance test against Denning's commentary calls (fa25-round-list.md, specification 2, "The test"; the day review of
7 December 2026, Part D 1 and 2). Kept in tools/golden/, never in tools/replay_analysis/ (that would move the measurement cache key).

For each of his calls (data/commentary/denning_calls.json: paraphrases with times, one row a call): the joined state at his second against every
field he named, judged same / differs / absent / not a state field, with the engine's value beside; and, for a call that is a state moment,
whether a state moment of the same kind stands within WINDOW_S ("found": for his team, for the other team, or none). The kind map and the field
rules are fixed here, before the count, and not tuned to it.

The "found" rate is printed beside the same test at seconds he did not call: each call moved SHIFTS seconds each way within its game (the day
review, Part 4, 3: at his seconds 85% / 10% / 6%, at seconds moved 74% / 12% / 14% on 369bcc46). A rate no better than the shifted one shows the
engine stores many moments, not that it finds his.

Usage (from tools/replay_analysis): python ../golden/accept_calls.py [<engine dir> [<calls json> [<out json>]]]"""
import sys, os, json, re, collections
_HERE = os.path.dirname(os.path.abspath(__file__))
ENG = sys.argv[1] if len(sys.argv) > 1 else os.path.join(_HERE, "..", "replay_analysis")
ACC = sys.argv[2] if len(sys.argv) > 2 else os.path.join(_HERE, "..", "..", "data", "commentary", "denning_calls.json")
OUT = sys.argv[3] if len(sys.argv) > 3 else None
ACC, OUT = os.path.abspath(ACC), OUT and os.path.abspath(OUT)
sys.path.insert(0, os.path.abspath(ENG)); os.chdir(ENG)
import moments

WINDOW_S = 15
SHIFTS = (45, 60, 90, 120, 150)   # seconds each way: the moment test at seconds he did not call
KIND_MAP = {"FLAG": {"flag", "nothing:a", "nothing:c"}, "CAP": {"flag", "nothing:a"}, "CARRY": {"flag"}, "RATIO": {"job", "nothing:b"},
            "SPLIT": {"on_our_ground", "job", "nothing:d"}, "ANSWER": {"on_our_ground", "job", "nothing:d", "free"}, "PUSH": {"job", "flag"},
            "RESET": {"free", "nothing:c"}}
NOT_STATE = {"should_act", "expects", "build", "hall", "flux", "skills_ready", "result", "help", "strong_side", "swap", "kill_threat", "base_threat",
             "res", "energy", "death_penalty", "kill", "push", "monk_position", "collapse", "answer", "place"}
PROF = {"Warrior": "Warrior", "Ranger": "Ranger", "Mesmer": "Mesmer", "Paragon": "Paragon", "Ritualist": "Ritualist", "Dervish": "Dervish",
        "Necromancer": "Necromancer", "Monk": "Monk", "Elementalist": "Elementalist", "Ele": "Elementalist", "Assassin": "Assassin"}


def who_match(M, tag, word):
    """The players of team `tag` his word names: a role name containing it ("Monk 4", "Mes/A", "8 Monk"), else a profession ("Warrior"). [names]"""
    m = M.m
    tm = next(t for t in (1, 2) if m.tag[t] == tag)
    w = word.lower().replace("'s", "").strip()
    ps = [a for a in M.st.players[tm]]
    hit = [a for a in ps if w in m.roles[a].lower()]
    if not hit:
        for k, p in PROF.items():
            if k.lower() in w: hit = [a for a in ps if m.A[a].get("p") == p]; break
    return [f"{tag} {m.roles[a]}" for a in hit]


def at(S, t):
    t = int(t)
    return next((s for s in S if s["t0"] <= t <= s["t1"]), S[-1] if S and t > S[-1]["t1"] else None)


def clock(C, t):
    return min(C, key=lambda c: abs(c["t"] - t)) if C else None


def team_no(M, tag): return next(t for t in (1, 2) if M.m.tag[t] == tag)


def judge(M, ex, r, t):
    S, C = ex["state"]["stretches"], ex["state"]["clocks"]
    s = at(S, t)
    out = []
    def add(field, verdict, engine, said): out.append({"field": field, "verdict": verdict, "engine": engine, "said": said})
    for k, v in r["inputs"].items():
        if k in NOT_STATE: add(k, "not a state field", None, v); continue
        try:
            if k == "players_at":
                for where, by in v.items():
                    g = next((g for g in s["groups"] if g.get("at_stand")), None)
                    for tag, n in by.items():
                        e = len(g["ids"][str(team_no(M, tag))] if str(team_no(M, tag)) in g["ids"] else g["ids"][team_no(M, tag)]) if g else None
                        add(f"players_at.{where}.{tag}", "same" if e == n else "differs", {"group": g and g["place"], "n": e}, n)
            elif k == "carrier":
                for tag, w in v.items():
                    fl = [f for f in s["flags"] if M.m.tag[f["tm"]] == tag]
                    e = [f["carrier"] for f in fl if f.get("carrier")]
                    names = who_match(M, tag, w)
                    add(f"carrier.{tag}", "same" if set(e) & set(names) else ("absent" if not e else "differs"), {"carrier": e, "standing": [f["standing"] for f in fl]}, w)
            elif k in ("away", "split", "death", "dead", "defender", "monks_alone", "runner", "back", "double_run", "hand_off", "back_for_next_flag"):
                rows = v if isinstance(v, list) else [{"team": tag, "value": x} for tag, x in v.items()]
                for x in rows:
                    tag = x["team"]
                    if tag not in M.m.tag.values():      # keyed by a place ("main"), not a team: the groups' monks there, shown
                        big = max(s["groups"], key=lambda g: sum(len(y) for y in g["ids"].values()))
                        add(f"{k}.{tag}", "shown", {"group": big["place"], "monks": {M.m.tag[int(tm)]: n for tm, n in big["monks"].items()}}, x.get("value", x)); continue
                    val = x.get("value", x)
                    words = []
                    if isinstance(val, dict) and "who" in val: words = val["who"] if isinstance(val["who"], list) else [val["who"]]
                    elif isinstance(val, dict) and "from" in val: words = [val["from"], val.get("to")]
                    elif isinstance(val, str): words = [re.split(r"[,(]| sent| stayed| base| brings| does| one against", val)[0]]
                    names = [n for w in words if w for n in who_match(M, tag, w)]
                    eng = {n: s["away"].get(n, {"why": "in the largest group"}) for n in names}
                    if k == "defender":
                        d = s["defender"][str(team_no(M, tag))] if str(team_no(M, tag)) in s["defender"] else s["defender"][team_no(M, tag)]
                        eng = {"by_build": d["by_build"], "second": d["second"], "state": d["state"]}
                        verdict = "same" if set(names) & {d["by_build"], d["second"]} else "differs"
                    elif k in ("death", "dead"):
                        verdict = "same" if any(e.get("why") == "dead" for e in eng.values()) else ("absent" if not names else "differs")
                    elif k == "split":
                        verdict = "same" if names and all(e.get("why") == "split" for e in eng.values()) else ("absent" if not names else "differs")
                    elif k == "away":
                        why = x.get("why", "")
                        want = {"split": {"split"}, "defend": {"defending"}, "dead": {"dead"}, "back": {"running", "back"}, "run": {"running"}, "wait": {"running", "other", "back"}, "sent": {"running"}}
                        ok = set().union(*(w for key, w in want.items() if key in why)) if any(key in why for key in want) else None
                        verdict = ("absent" if not names else "same" if ok and any(e.get("why") in ok for e in eng.values()) else "differs")
                    else:
                        verdict = "shown" if names else "absent"
                    add(f"{k}.{tag}", verdict, eng, val)
            elif k == "damage_on_monks" or k == "damage_on":
                for x in v:
                    by = team_no(M, x["by"])
                    want_d, want_m = x.get("damage"), x.get("monks")
                    def gid(g, tm): return g["ids"].get(str(tm), g["ids"].get(tm, []))
                    def gv(g, f, tm): return g[f].get(str(tm), g[f].get(tm))
                    cand = [{"place": g["place"], "damage": gv(g, "damage", by), "damage_carrier_out": gv(g, "damage_carrier_out", by),
                             "their_monks": gv(g, "monks", 3 - by), "job": g["job_carrier_out"], "two_more": g["job_two_more"]} for g in s["groups"] if gid(g, by) and gid(g, 3 - by)]
                    hit = [c for c in cand if (want_d is None or want_d in (c["damage"], c["damage_carrier_out"])) and (want_m is None or c["their_monks"] == want_m)]
                    add(f"{k}.{x['by']}", "same" if hit else "differs", cand, x)
            elif k == "can_cap":
                for tag, w in v.items():
                    e = s["can_cap"].get(str(team_no(M, tag)), s["can_cap"].get(team_no(M, tag)))
                    add(f"can_cap.{tag}", ("same" if e == w else "differs") if isinstance(w, bool) else "shown", e, w)
            elif k == "stand":
                own = s["stand"][0]
                add("stand", "shown", {"owner": M.m.tag.get(own) if own else None, "since": s["stand"][1]}, v)
            elif k == "flag_lead":
                c = clock(C, t)
                for tag, w in v.items():
                    L = c["lead"].get(str(team_no(M, tag)), c["lead"].get(team_no(M, tag))) if c and isinstance(c["lead"], dict) else None
                    w_ = w.lower()
                    sign = 1 if ("up" in w_ or "ahead" in w_) else -1 if ("behind" in w_ or "down" in w_) else 0 if ("level" in w_ or "even" in w_) else None
                    ok = None if (sign is None or not isinstance(L, (int, float))) else (L >= 0.5 if sign > 0 else L <= -0.5 if sign < 0 else abs(L) < 0.5)
                    add(f"flag_lead.{tag}", "shown" if ok is None else ("same" if ok else "differs"), {"lead": L, "at": c and c["t"]}, w)
                    import flagstate                       # Fable Analysis 26, mend 7: the next flags with the stand left out (R-408's note), beside the tally
                    F = flagstate.flag_at(M, int(t)); pp = F.get("lead_parts") or {}
                    me, op = team_no(M, tag), 3 - team_no(M, tag)
                    if isinstance(pp.get(me), dict) and isinstance(pp.get(op), dict):
                        N_ = round(pp[me]["flag"] + pp[me]["runner"] - pp[op]["flag"] - pp[op]["runner"], 2)
                        okn = None if sign is None else (N_ >= 0.25 if sign > 0 else N_ <= -0.25 if sign < 0 else abs(N_) < 0.25)
                        add(f"flag_lead_next.{tag}", "shown" if okn is None else ("same" if okn else "differs"),
                            {"tally": F["lead"].get(me) if isinstance(F["lead"], dict) else None, "next_flags_without_stand": N_, "parts": {M.m.tag[k]: pp[k] for k in (1, 2)}, "at": pp.get("read_at")}, w)
            elif k == "boost":
                c = clock(C, t)
                for tag, w in v.items():
                    b = c["boost_in"].get(str(team_no(M, tag)), c["boost_in"].get(team_no(M, tag))) if c else None
                    n = re.search(r"(\d+) s", w); mn = "minute" in w
                    want = int(n.group(1)) if n else 60 if mn else None
                    add(f"boost.{tag}", "shown" if want is None else ("same" if isinstance(b, (int, float)) and abs(b - want) <= 15 else "differs"), {"boost_in": b, "at": c and c["t"]}, w)
            elif k == "backup_flag":
                for tag, w in v.items():
                    e = [f.get("waiting_at_stand") for f in s["flags"] if M.m.tag[f["tm"]] == tag]
                    add(f"backup_flag.{tag}", "same" if (w in e) else "differs", e, w)
            elif k == "numbers" or k == "numbers_edge":
                big = max(s["groups"], key=lambda g: sum(len(x) for x in g["ids"].values()))
                add(k, "shown", {"largest group": big["place"], "n": {M.m.tag[int(tm)]: len(x) for tm, x in big["ids"].items()},
                                 "alive": {M.m.tag[tm]: sum(1 for a in M.st.players[tm] if M.AL[a][min(int(t), M.T)]) for tm in (1, 2)}}, v)
            elif k == "cap":
                add(k, "shown", {"stand": s["stand"]}, v)
            else:
                add(k, "not judged", None, v)
        except Exception as e:
            add(k, "harness error", f"{type(e).__name__}: {e}", v)
    return s, out


def holds_at(ex, tag, t):
    """Piece 8's holds of the stand up to second t: seconds and holds per team, the hold t falls in and its state ("behind": the team whose
    hold was the shorter of it and the one before, by more than 10 s; None level)."""
    H = ex.get("flag_holds")
    if H is None: return {"not joined": True}
    tot = {tag[1]: [0.0, 0], tag[2]: [0.0, 0]}
    now = None
    for i, h in enumerate(H):
        if h["start"] >= t: break
        tot[tag[h["tm"]]][0] += min(h["end"], t) - h["start"]; tot[tag[h["tm"]]][1] += 1
        if h["start"] <= t < h["end"]: now = {"i": i, "holder": tag[h["tm"]], "since": h["start"], "length": h["length"],
                                               "behind": tag[h["behind"]] if h.get("behind") else None, "first": h.get("first", False)}
    prev = H[now["i"] - 1] if now and now["i"] > 0 else None
    return {"held_s": {k: round(v[0], 1) for k, v in tot.items()}, "holds": {k: v[1] for k, v in tot.items()}, "now": now,
            "before": prev and {"holder": tag[prev["tm"]], "length": prev["length"]}}


def chains_at(ex, tag, t0, t1):
    """Piece 8's chains whose span (reset to end) holds the call, with their links within 20 s of it."""
    out = []
    for c in ex.get("flag_chain") or []:
        e, r = c.get("end"), c.get("reset")
        if not e: out.append({"not_read": c.get("not_read")}); continue
        a, b = (r or {}).get("t", 0), e.get("to", e["t"])
        if a - 20 <= t1 and t0 <= b + 20:
            out.append({"end": dict(e, tm=tag[e["tm"]]), "reset": r, "n_links": len(c["links"]),
                        "links_near": [dict(k, tm=tag[k["tm"]]) for k in c["links"] if t0 - 20 <= k["t"] <= t1 + 20]})
    return out


def moment_hit(ex, r, t0, t1):
    if "state_moments" not in ex: return {"verdict": "not joined"}
    want = set().union(*(KIND_MAP.get(k, set()) for k in r["kinds"]))
    teams = r["team"] if isinstance(r["team"], list) else [r["team"]]
    near = []
    for x in ex["state_moments"]:
        kk = x["kind"] if x["kind"] != "nothing" else "nothing:" + (x.get("sub") or "?")[0]
        if t0 - WINDOW_S <= x["t"] <= t1 + WINDOW_S: near.append((abs(x["t"] - (t0 if x["t"] < t0 else t1 if x["t"] > t1 else x["t"])), kk, x))
    near.sort(key=lambda y: y[0])
    same = [y for y in near if y[1] in want]
    same_team = [y for y in same if ex["_tag"][y[2]["tm"]] in teams]
    return {"verdict": "yes" if same_team else ("yes, other team" if same else "no"), "kinds_wanted": sorted(want),
            "nearest": [{"t": y[2]["t"], "kind": y[1], "team": ex["_tag"][y[2]["tm"]], "sub": y[2].get("sub")} for y in (same_team or same or near)[:3]]}


def main():
    A = json.load(open(ACC, encoding="utf-8"))
    res, shifted = {}, []
    from replaylib import Match
    from state import GameState
    from scoreboard import Scoreboard
    for rid in A["games"]:
        moments.match_records(rid)
        ex = moments.EXTRA.pop(rid)
        st = GameState(Match.from_branch(rid)); M = moments.Moments(st, Scoreboard(st))
        ex["_tag"] = M.m.tag
        for r in [x for x in A["rows"] if x["game"] == rid]:
            t = r["t"]; t0, t1 = (t[0], t[-1]) if isinstance(t, list) else (t, t)
            s, fields = judge(M, ex, r, t0)
            row = {"call": r["call"], "time": r["time"], "kinds": r["kinds"], "said": r["said"], "fields": fields,
                   "stretch": s and [s["t0"], s["t1"]],
                   "moment": None if r.get("not_a_state_moment") else moment_hit(ex, r, t0, t1),
                   "holds": holds_at(ex, M.m.tag, t0)}
            if "CHAIN" in r["kinds"] or r["call"] in ("M9", "M28", "M26", "C15"): row["chains"] = chains_at(ex, M.m.tag, t0, t1)
            if t1 != t0:
                s2, f2 = judge(M, ex, r, t1); row["fields_at_end"] = f2
            res[r["call"]] = row
            if not r.get("not_a_state_moment"):
                for d in SHIFTS:
                    for sg in (-1, 1):
                        a, b = t0 + sg * d, t1 + sg * d
                        if 0 <= a and b <= M.over: shifted.append(moment_hit(ex, r, a, b)["verdict"])
    if OUT: json.dump(res, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False, default=str)
    V = collections.Counter(f["verdict"] for r in res.values() for f in r["fields"])
    MV = collections.Counter(r["moment"]["verdict"] for r in res.values() if r["moment"])
    SV = collections.Counter(shifted)
    print("fields", dict(V))
    pct = lambda C, k: f"{100 * C.get(k, 0) / max(sum(C.values()), 1):.0f}%"
    print(f"{'found':28}{'his team':>10}{'other team':>12}{'none':>8}{'tries':>8}")
    for name, C in ((f"at his seconds", MV), (f"moved {SHIFTS[0]} to {SHIFTS[-1]} s each way", SV)):
        print(f"{name:28}{pct(C, 'yes'):>10}{pct(C, 'yes, other team'):>12}{pct(C, 'no'):>8}{sum(C.values()):>8}")


if __name__ == "__main__":
    main()
