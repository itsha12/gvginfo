"""The acceptance test against Denning's commentary calls, made strict (round 5, item 15; Fable Analysis 27's brief-r5-14-15.md, "Item 15").
Kept in tools/golden/, never in tools/replay_analysis/ (that would move the measurement cache key). It reads the engine's records; it changes none.

Said on its page each time: every session has read these 79 calls, so this is a guard against breaking what is read, not a test of what is new.

Two parts.
1. The state fields (round 4's test, kept): for each call (data/commentary/denning_calls.json, paraphrases with times) the joined state at his second
   against every field he named: same / differs / absent / not a state field, the engine's value beside.
2. The moments, strict (item 15; Fable Analysis 27's answer to r5-15):
   - A row per call and kind of call (EXEC, CHAIN and CONTEXT not tested). Each row accepts one stored kind and sub, or none ("no reading"),
     written from his words before the run (ROW_MAP), with the team the record must be for. A row with no reading is counted apart, never found.
   - A stored record counts for a row only when it is that stored kind, for that team, holds a player of each word his call names (NAME_FIELDS;
     rows whose call names nobody the record could hold are their own column, "players not named", never added to the strict count), and starts
     within START_S of his second. Records begun earlier that still hold at his second are printed apart: begun 10 to 30 s before; over 30 s before.
   - A split is read from two sources, printed apart: the split records of `Moments.attempts`, and the on_our_ground moments.
   - Every figure is printed beside the same test at seconds he did not call (each call moved SHIFTS seconds both ways in its game). A kind whose
     strict rate at his seconds is not clearly above its shifted rate (one-sided binomial, p < CLEAR_P, the counts beside) reads "cannot tell";
     under TOO_FEW rows, "too few".
   - The other direction: in the minutes he commentated (0:00 to his last call of the game), the stored records no row matched, by kind, a
     match-minute, beside his rows a minute.
   The record read is a parameter (--record): round 4's `state_moments` now; item 12's decision record once it exists (its reader is added to
   RECORDS; an unknown name stops the run, R-460).

Usage (from tools/replay_analysis): python ../golden/accept_calls.py [<engine dir> [<calls json> [<out json>]]] [--record state_moments]
       [--md <page.md>] [--cache <file.pkl>]   (--cache: the records are read from the file if it exists, else built and written to it)"""
import sys, os, json, re, collections, argparse, math, pickle
_HERE = os.path.dirname(os.path.abspath(__file__))
_ap = argparse.ArgumentParser()
_ap.add_argument("eng", nargs="?", default=os.path.join(_HERE, "..", "replay_analysis"))
_ap.add_argument("calls", nargs="?", default=os.path.join(_HERE, "..", "..", "data", "commentary", "denning_calls.json"))
_ap.add_argument("out", nargs="?", default=None)
_ap.add_argument("--record", default="state_moments")
_ap.add_argument("--md", default=None)
_ap.add_argument("--cache", default=None)
ARGS = _ap.parse_args()
ENG, ACC, OUT = ARGS.eng, os.path.abspath(ARGS.calls), ARGS.out and os.path.abspath(ARGS.out)
MD, CACHE = ARGS.md and os.path.abspath(ARGS.md), ARGS.cache and os.path.abspath(ARGS.cache)
sys.path.insert(0, os.path.abspath(ENG)); os.chdir(ENG)
import moments

START_S = 10      # item 15, 1: a record starts within 10 s of his second: the strict match
BAND_S = 30       # a record begun earlier that still holds at his second: printed apart, begun 10 to 30 s before, or over 30 s before (no limit)
SHIFTS = (45, 60, 90, 120, 150)   # item 15, 3: seconds each way
CLEAR_P = 0.05    # "clearly above" the shifted rate: one-sided binomial p, the counts beside it (decided by Claude; Fable Analysis 27 agreed)
TOO_FEW = 10      # under ten rows of a kind with a stored kind and players named: "too few" (Fable Analysis 27)
# Item 15, 2, as Fable Analysis 27 set it: a row per (call, kind), each row's one stored kind and sub (or None: no reading), written from his words
# (the `said` text) alone before any run, with the team the record must be for. "split" accepts a split record of `Moments.attempts` or an
# on_our_ground moment of the other team, both for the team whose players are on the ground (two columns). ANSWER, RESET, CARRY and PUSH: no
# reading. EXEC, CHAIN and CONTEXT are not state moments and are not tested. Rows not listed are no reading.
ROW_MAP = {
    ("H2", "CAP"): None,                                # caps first
    ("H4", "FLAG"): None,                               # double ran; about a flag up
    ("H5", "CAP"): ("flag:hand", "Men"),                # Men's flag cannot cap with the stand capped
    ("H10", "FLAG"): ("flag:boost", "hdm"),             # Men's boost 59 s off
    ("H11", "FLAG"): None,                              # a double run
    ("H14", "FLAG"): None,                              # double runs
    ("H15", "FLAG"): None,                              # a late runner; a quicker double run
    ("H18", "FLAG"): None,                              # stayed for a kill; gaining
    ("H19", "FLAG"): ("nothing:a", "hdm"),              # after its cap hdm does not run
    ("H21", "FLAG"): ("flag:boost", "hdm"),             # Men boosts in a minute
    ("H23", "CAP"): ("flag:hand", "hdm"),               # hdm holds its flag on the Mesmer
    ("M2", "CAP"): None,                                # need not cap first
    ("M3", "CAP"): None,                                # must cap first
    ("M3", "SPLIT"): ("split", "HC"),                   # a split out (HC's)
    ("M4", "FLAG"): None,                               # next flags' carriers; one flag up
    ("M6", "SPLIT"): ("split", "HC"),                   # the Ranger (HC's split)
    ("M6", "FLAG"): None,                               # about a flag and a third behind
    ("M7", "SPLIT"): ("split", "Men"),                  # Men sends its Ranger
    ("M8", "FLAG"): None,                               # a double run
    ("M9", "FLAG"): ("flag:A", "Men"),                  # HC's flag coming; Men's runner could be sooner
    ("M10", "FLAG"): ("nothing:a", "HC"),               # runs it in, nobody sent back
    ("M12", "RATIO"): ("job", "Men"),                   # main 8 v 6: Men should try to kill at main
    ("M13", "FLAG"): None,                              # runner sent; a double run
    ("M14", "SPLIT"): ("split", "Men"),                 # Men's Ranger solo again
    ("M14", "FLAG"): None,                              # a double run
    ("M15", "FLAG"): ("flag:A", "HC"),                  # Men's flag coming; HC should match
    ("M16", "CAP"): ("flag:hand", "HC"),                # HC should hold
    ("M16", "RATIO"): None,                             # "should hold and kill": advice, no kill given
    ("M17", "CAP"): ("flag:hand", "HC"),                # HC should hold
    ("M17", "SPLIT"): ("split", "HC"),                  # HC's Ranger alone against three
    ("M18", "RATIO"): ("job", "HC"),                    # four damage on Men's two monks at main
    ("M19", "CAP"): None,                               # collapse and run: advice
    ("M19", "FLAG"): None,                              # run a flag at once: advice
    ("M20", "RATIO"): ("job", "HC"),                    # HC's two damage and the Ranger kill Men's 8 Monk
    ("M22", "FLAG"): ("flag:A", "HC"),                  # Men's Monk runs; HC should run too
    ("M23", "CAP"): ("flag:hand", "HC"),                # HC should hold
    ("M23", "RATIO"): ("job", "Men"),                   # drop to a monk and kill HC's lone 6 Monk
    ("M24", "RATIO"): ("job", "HC"),                    # three damage on Men's lone 7 Monk: turn on him
    ("M26", "FLAG"): ("flag:boost", "HC"),              # Men must not boost
    ("M27", "RATIO"): None,                             # HC loses a player
    ("C3", "FLAG"): None,                               # run a flag fast: advice
    ("C4", "FLAG"): None,                               # caps, send one back: advice
    ("C5", "SPLIT"): ("split", "hook"),                 # hook's main 3 v 5 while its split is out
    ("C6", "FLAG"): None,                               # Crew sends its runner
    ("C7", "RATIO"): None,                              # strong side, two damage only: no kill given
    ("C8", "FLAG"): None,                               # flag in; run at once: advice
    ("C8", "RATIO"): None,                              # three monks against three damage: no kill
    ("C9", "FLAG"): None,                               # staying gives up the flag edge
    ("C9", "RATIO"): None,                              # won't kill a safe monk
    ("C10", "RATIO"): None,                             # stalemate
    ("C11", "FLAG"): None,                              # runs late
    ("C12", "SPLIT"): ("split", "hook"),                # three damage on the split's one monk
    ("C13", "FLAG"): None,                              # Warrior should double run
    ("C15", "FLAG"): None,                              # overcaps; double run again: advice
    ("C16", "FLAG"): None,                              # a base-resed player does not bring the flag (nothing:c is the nearest; other direction only, as set)
    ("C16", "SPLIT"): ("split", "hook"),                # both parts at risk
    ("C17", "FLAG"): None,                              # run faster
    ("C17", "RATIO"): None,                             # no kill threat at main
    ("C18", "FLAG"): None,                              # a double run
    ("C18", "SPLIT"): ("split", "hook"),                # its split falls back
    ("C19", "RATIO"): ("job", "hook"),                  # main should play on the 7 Monk
    ("C20", "RATIO"): None,                             # a swap; a hand-off
    ("C21", "FLAG"): None,                              # sends its Mesmer back at once
    ("C21", "RATIO"): ("job", "hook"),                  # Crew's lone monk: wait a few seconds
    ("C22", "SPLIT"): ("split", "hook"),                # hook's split follows too fast
    ("C23", "RATIO"): ("job", "hook"),                  # three damage on a lone monk: hook must kill
    ("C24", "RATIO"): ("job", "hook"),                  # still on the lone monk
    ("C24", "FLAG"): None,                              # keeping Crew from running; then runs
    ("C24", "SPLIT"): ("split", "hook"),                # when Crew collapses (hook's split out)
    ("C26", "RATIO"): ("job", "hook"),                  # three damage on the 7 Monk at main
    ("C27", "FLAG"): None,                              # run the flag: advice
    ("C27", "SPLIT"): ("split", "hook"),                # the split goes home by its back door
    ("C28", "CAP"): None,                               # capped
    ("C28", "RATIO"): ("job", "hook"),                  # three damage on him: kill him again
}
NOT_TESTED = {"EXEC", "CHAIN", "CONTEXT"}
# The fields of his call whose players a stored kind must hold (decided by Claude): a job, the players being killed; a split, the splitters; a flag
# held at the stand, its carrier; their runner out, their carrier; free, the player back. nothing:a and flag:boost store no player: their rows are
# matched on kind, team and time, in the "players not named" column. A word names players when it names one role, or a profession two or fewer
# hold in that team ("Warrior": both Hammers); "Monk" or "a lone monk" among three monks names nobody.
NAME_FIELDS = {"job": ("damage_on", "damage_on_monks", "monks_alone", "death", "dead"), "split": ("split",), "flag:hand": ("carrier", "hand_off"),
               "flag:A": ("carrier",), "free": ("back",)}
NAME_SIDE = {"job": "any", "split": "own", "flag:hand": "own", "flag:A": "theirs", "free": "own"}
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


# ---- item 15: the records, read one way whatever their source

def _ids(d, tm):
    return d.get(tm, d.get(str(tm), [])) if isinstance(d, dict) else []


def _team_of(name, tag):
    """The team number of a stored name ("Men Hammer B")."""
    for tm in (1, 2):
        if name.startswith(tag[tm] + " "): return tm
    return None


def _group_at(S, i, place):
    """The group of stretch i at that place (a job record names its place and stretch)."""
    if i is None or not (0 <= i < len(S)): return None
    return next((g for g in S[i]["groups"] if g.get("place") == place), None)


def _flag(s, tm):
    return next((f for f in s["flags"] if f["tm"] == tm), None)


def _r_state_moments(ex, M):
    """Round 4's `state_moments` as records: {key, src, tm, start, players, holds(t, stretch), raw}. `key` is the kind ("job", "flag:A",
    "nothing:b", ...); `tm` the team the record is for ("split" kinds: the team whose players are on the ground); `start` the second the state began
    (a stay's first second; a "nothing" window's first second); `players` the stored names in it."""
    tag, S = M.m.tag, ex["state"]["stretches"]
    out = []
    for r in ex["state_moments"]:
        k, w, tm = r["kind"], r.get("what") or {}, r["tm"]
        sub = (r.get("sub") or "").split(":")[0].strip()
        key = k if k in ("job", "free", "on_our_ground") else f"{k}:{sub}"
        start, players, holds = r["t"], set(), (lambda t, s: False)
        if k == "on_our_ground":
            start, players = w["from"], set(w["agents"])
            tm = {_team_of(p, tag) for p in players}.pop() if len({_team_of(p, tag) for p in players}) == 1 else None
            holds = (lambda e: lambda t, s: t <= e)(w["to"])
        elif k == "nothing":
            start = w["from"]
            holds = (lambda e: lambda t, s: t <= e)(w["to"])
            if w.get("agent"): players = {w["agent"]}
            g = _group_at(S, r.get("stretch"), w.get("place")) if w.get("place") else None
            if g: players = set(_ids(g["ids"], 1)) | set(_ids(g["ids"], 2))
        elif k == "free":
            players = {w["agent"]}
            holds = (lambda a: lambda t, s: (s["away"].get(a) or {}).get("why") == "back")(w["agent"])
        elif k == "job":
            g = _group_at(S, r.get("stretch"), w.get("place"))
            players = set(_ids(g["ids"], 1)) | set(_ids(g["ids"], 2)) if g else set()
            want = (lambda tm: lambda j: j == tm)(tm) if r["sub"] == "takes" else (lambda tm: lambda j: j != tm)(tm)
            holds = (lambda P, want: lambda t, s: any(want(g2.get("job_carrier_out")) for g2 in s["groups"]
                                                     if P & (set(_ids(g2["ids"], 1)) | set(_ids(g2["ids"], 2)))))(players, want)
        elif k == "flag":
            if sub == "A":
                players = {w["runner"]} if w.get("runner") else set()
                holds = (lambda c: lambda t, s: c is not None and t <= c)(w.get("their_cap"))
            elif sub == "hand":
                players = {w["carrier"]} if w.get("carrier") else set()
                holds = (lambda tm: lambda t, s: (_flag(s, tm) or {}).get("standing") == "at the stand in hand"
                         and s["can_cap"].get(tm, s["can_cap"].get(str(tm))) is False)(tm)
            elif sub == "boost":
                b = w.get("to")
                holds = (lambda e: lambda t, s: e is not None and t <= e)(None if b is None else r["t"] + b)
        out.append({"key": key, "src": "on_our_ground" if k == "on_our_ground" else ARGS.record, "tm": tm, "start": start, "players": players,
                    "holds": holds, "raw": r})
    return out


def _r_splits(M):
    """The split records of `Moments.attempts` (the second source of "split", Fable Analysis 27): the splitting team, from its first player in the
    enemy base (`t_in`) to its end (`t1`), its players by stored name."""
    out = []
    for x in M.attempts():
        if x["kind"] != "split": continue
        players = {f"{M.m.tag[x['tm']]} {M.m.roles[a]}" for a in x["ids"]}
        out.append({"key": "split", "src": "split record", "tm": x["tm"], "start": x["t_in"] if x.get("t_in") is not None else x["t0"],
                    "players": players, "holds": (lambda e: lambda t, s: t <= e)(x["t1"]), "raw": {"t": x["t_in"], "t1": x["t1"], "who": sorted(players)}})
    return out


RECORDS = {"state_moments": _r_state_moments}    # item 12's decision record: its reader goes here, by its name in the engine's output


def _accepts(stored, rec):
    """Whether a record is the stored kind a row accepts. "split" takes a split record or an on_our_ground moment (both for the splitters)."""
    if stored == "split": return rec["key"] in ("split", "on_our_ground")
    return rec["key"] == stored


# ---- the players his call names

def _flat(x):
    if isinstance(x, str): return [x]
    if isinstance(x, list): return [z for y in x for z in _flat(y)]
    if isinstance(x, dict): return [z for f in ("who", "target", "to", "from") if f in x for z in _flat(x[f])]
    return []


def named_players(M, r, stored, team):
    """[(team tag, set of stored names)] the call's words name, from the fields a stored kind holds (NAME_FIELDS), for the team side (NAME_SIDE)
    the record stores. An empty list: the call names nobody the record could hold."""
    key = "split" if stored == "split" else stored
    if key not in NAME_FIELDS: return []
    tags = set(M.m.tag.values())
    other = next(t for t in tags if t != team)
    side = NAME_SIDE[key]
    want = {team} if side == "own" else {other} if side == "theirs" else tags
    out = []
    for f in NAME_FIELDS[key]:
        v = r["inputs"].get(f)
        if v is None: continue
        pairs = []
        if isinstance(v, dict):
            for k, x in v.items():
                for w in _flat(x): pairs.append((k, w))
        elif isinstance(v, list):
            for x in v:
                if not isinstance(x, dict): continue
                tk = x.get("team") or x.get("by")
                for w in _flat(x): pairs.append((tk, w))
        for tk, w in pairs:
            t2 = next((t for t in tags if w.startswith(t + " ")), None)   # "Men 7 Monk": the team is in the word
            if t2: tk, w = t2, w[len(t2) + 1:]
            elif f in ("damage_on", "damage_on_monks") and tk in tags: tk = next(t for t in tags if t != tk)   # "by": the target is the other team's
            if tk not in want: continue
            toks = re.split(r"\s+", re.split(r"[,(]", w)[0].strip())
            for n in range(len(toks), 0, -1):
                hit = who_match(M, tk, " ".join(toks[:n]))
                if hit:
                    if len(hit) <= 2 and (tk, set(hit)) not in out: out.append((tk, set(hit)))
                    break
    return out


# ---- the strict test

def strict_hit(recs, stored, team, named, t0, t1, tag, S_at):
    """The records of the stored kind for `team`, holding a player of each named word, that start within START_S of [t0, t1] ("starts"), or began
    before and still hold at t0 ("held 10-30", "held 30+"). Nearest first."""
    out = []
    for rec in recs:
        if not _accepts(stored, rec): continue
        if rec["tm"] is None or tag[rec["tm"]] != team: continue
        if any(not (ps & rec["players"]) for _, ps in named): continue
        a = rec["start"]
        if t0 - START_S <= a <= t1 + START_S: how = "starts"
        elif a < t0 - START_S and S_at(t0) is not None and rec["holds"](t0, S_at(t0)): how = "held 10-30" if a >= t0 - BAND_S else "held 30+"
        else: continue
        out.append({"how": how, "key": rec["key"], "src": rec["src"], "team": tag[rec["tm"]], "t": rec["raw"].get("t"), "start": a,
                    "players": sorted(rec["players"]), "_id": id(rec)})
    order = {"starts": 0, "held 10-30": 1, "held 30+": 2}
    return sorted(out, key=lambda x: (order[x["how"]], abs(x["start"] - t0)))


def _binom_sf(k, n, p):
    """P(X >= k) for X ~ Binomial(n, p)."""
    if n == 0 or k <= 0: return 1.0
    if p <= 0: return 0.0
    if p >= 1: return 1.0
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


def _hm(t):
    t = int(round(t)); return f"{t // 60}:{t % 60:02d}"


def main():
    if ARGS.record not in RECORDS:
        raise SystemExit(f"accept_calls: no reader for the record {ARGS.record!r}; known: {sorted(RECORDS)} (add its reader to RECORDS; R-460)")
    A = json.load(open(ACC, encoding="utf-8"))
    missing = [(r["call"], k) for r in A["rows"] for k in r["kinds"] if k in ("FLAG", "RATIO", "SPLIT", "CAP") and (r["call"], k) not in ROW_MAP]
    if missing: raise SystemExit(f"accept_calls: rows with no entry in ROW_MAP: {missing} (write each row's stored kind before the run)")
    from replaylib import Match
    from state import GameState
    from scoreboard import Scoreboard
    cache = pickle.load(open(CACHE, "rb")) if CACHE and os.path.exists(CACHE) else None
    built = {}
    res, rows_out, no_reading = {}, [], []
    shifted = collections.defaultdict(lambda: [0, 0])                      # (kind, column) -> [hits, tries]
    unmatched, minutes, calls_n = collections.Counter(), {}, collections.Counter()
    for rid, gm in A["games"].items():
        if cache is not None and rid in cache: ex = cache[rid]
        else:
            moments.match_records(rid); ex = moments.EXTRA.pop(rid)
            built[rid] = {k: ex[k] for k in ("state", "job_stretch", "state_moments", "flag_chain", "flag_holds") if k in ex}
        if ARGS.record not in ex: raise SystemExit(f"accept_calls: the record {ARGS.record!r} is not in {gm['name']}'s output (R-460)")
        st = GameState(Match.from_branch(rid)); M = moments.Moments(st, Scoreboard(st))
        tag = M.m.tag; ex["_tag"] = tag
        recs = RECORDS[ARGS.record](ex, M) + _r_splits(M)
        S = ex["state"]["stretches"]
        S_at = lambda t, S=S: at(S, t)
        rows = [x for x in A["rows"] if x["game"] == rid]
        last = max((x["t"][-1] if isinstance(x["t"], list) else x["t"]) for x in rows)
        minutes[gm["name"]] = last / 60
        matched = set()
        for r in rows:
            t = r["t"]; t0, t1 = (t[0], t[-1]) if isinstance(t, list) else (t, t)
            s, fields = judge(M, ex, r, t0)
            row = {"call": r["call"], "game": gm["name"], "time": r["time"], "kinds": r["kinds"], "said": r["said"], "fields": fields,
                   "stretch": s and [s["t0"], s["t1"]], "moments": {}, "holds": holds_at(ex, tag, t0)}
            if "CHAIN" in r["kinds"] or r["call"] in ("M9", "M28", "M26", "C15"): row["chains"] = chains_at(ex, tag, t0, t1)
            if t1 != t0:
                s2, f2 = judge(M, ex, r, t1); row["fields_at_end"] = f2
            for k in r["kinds"]:
                if k in NOT_TESTED: continue
                calls_n[k] += 1
                m_ = ROW_MAP.get((r["call"], k))
                if m_ is None:
                    no_reading.append({"call": r["call"], "game": gm["name"], "time": r["time"], "kind": k, "said": r["said"]}); continue
                stored, team = m_
                named = named_players(M, r, stored, team)
                hit = strict_hit(recs, stored, team, named, t0, t1, tag, S_at)
                matched |= {h["_id"] for h in hit if h["how"] == "starts"}
                col = "named" if named else "unnamed"
                o = {"call": r["call"], "game": gm["name"], "time": r["time"], "kind": k, "stored": stored, "team": team, "col": col,
                     "named": [sorted(ps) for _, ps in named], "how": hit[0]["how"] if hit else None,
                     "src": hit[0]["src"] if hit else None, "matches": [{x: y for x, y in h.items() if x != "_id"} for h in hit[:3]]}
                rows_out.append(o); row["moments"][k] = o
                for d in SHIFTS:
                    for sg in (-1, 1):
                        a, b = t0 + sg * d, t1 + sg * d
                        if 0 <= a and b <= M.over:
                            h2 = strict_hit(recs, stored, team, named, a, b, tag, S_at)
                            c = shifted[(k, col)]; c[0] += any(h["how"] == "starts" for h in h2); c[1] += 1
            res[r["call"]] = row
        for rec in recs:                                   # the other direction: in his minutes, the records no call matched (strict)
            if rec["start"] <= last and id(rec) not in matched:
                unmatched[rec["key"] if rec["src"] != "split record" else "split (split record)"] += 1
    if CACHE and built:
        old = cache or {}; old.update(built); pickle.dump(old, open(CACHE, "wb"))
    mins = sum(minutes.values())
    if OUT: json.dump({"calls": res, "rows": rows_out, "no_reading": no_reading}, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False, default=str)

    L = []
    p = L.append
    tested = len(rows_out) + len(no_reading)
    p(f"Of his {tested} rows (a row per call and kind; EXEC, CHAIN and CONTEXT not tested), {len(rows_out)} have a stored kind; {len(no_reading)} have no reading.")
    p("")
    p(f"Every session has read these 79 calls, so this is a guard against breaking what is read, not a test of what is new. Record read: `{ARGS.record}`, "
      "with the split records of `Moments.attempts` as the second source of a split.")
    p("")
    V = collections.Counter(f["verdict"] for r in res.values() for f in r["fields"])
    p("State fields at his seconds (round 4's test, kept): " + ", ".join(f"{k} {v}" for k, v in sorted(V.items(), key=lambda x: -x[1])))
    p("")
    p(f"Strict: the row's one stored kind, the team, a player of each word he names in the record, starting within {START_S} s of his second. Beside it, "
      f"records begun earlier that still hold at his second (10 to {BAND_S} s before; over {BAND_S} s before), never in the strict count. Shifted: the "
      f"same strict test with each call moved {', '.join(map(str, SHIFTS))} s both ways. Verdict on the named rows: above shifted at p < {CLEAR_P} "
      f"(one-sided binomial), else cannot tell; under {TOO_FEW} rows, too few.")
    p("")
    p("| Kind of call | Rows | No reading | Stored | Players named: strict / held 10-30 / held 30+ / none | Shifted, named | Verdict, named | "
      "Not named: strict / held / none | Shifted, not named | Verdict, not named |")
    p("|---|---|---|---|---|---|---|---|---|---|")
    fr = lambda a, n: f"{a}/{n} ({100 * a / n:.0f}%)" if n else "0/0"

    def verdict(a, n, c):
        if n < TOO_FEW: return f"too few ({n})"
        rate = c[0] / c[1] if c[1] else 0.0
        pv = _binom_sf(a, n, rate)
        return f"{'above shifted' if pv < CLEAR_P else 'cannot tell'} (p {pv:.3f}; {a}/{n} against {rate:.0%})"
    for k in sorted(calls_n, key=lambda k: -calls_n[k]):
        R_ = [o for o in rows_out if o["kind"] == k]
        nr = sum(1 for x in no_reading if x["kind"] == k)
        cnt = {col: collections.Counter(o["how"] for o in R_ if o["col"] == col) for col in ("named", "unnamed")}
        nn, nu = sum(cnt["named"].values()), sum(cnt["unnamed"].values())
        stored = ", ".join(sorted({o["stored"] for o in R_})) or "none"
        sn, su = shifted[(k, "named")], shifted[(k, "unnamed")]
        p(f"| {k} | {calls_n[k]} | {nr} | {stored} | {cnt['named']['starts']} / {cnt['named']['held 10-30']} / {cnt['named']['held 30+']} / "
          f"{cnt['named'][None]} of {nn} | {fr(*sn)} | {verdict(cnt['named']['starts'], nn, sn) if R_ else 'no reading'} | "
          f"{cnt['unnamed']['starts']} / {cnt['unnamed']['held 10-30'] + cnt['unnamed']['held 30+']} / {cnt['unnamed'][None]} of {nu} | {fr(*su)} | "
          f"{verdict(cnt['unnamed']['starts'], nu, su) if nu else ''} |")
    p("")
    p("Each row with a stored kind (written from his words before the run; `how`: starts = strict; held = began earlier and still holds; - = none):")
    p("")
    p("| Call | Game | Time | Kind | Stored, for | Players named | How | Source | Nearest record |")
    p("|---|---|---|---|---|---|---|---|---|")
    for o in rows_out:
        m0 = o["matches"][0] if o["matches"] else None
        near = f"{_hm(m0['start'])} {m0['key']} {', '.join(m0['players'][:3])}" if m0 else ""
        p(f"| {o['call']} | {o['game']} | {o['time']} | {o['kind']} | {o['stored']}, {o['team']} | "
          f"{'; '.join('/'.join(x) for x in o['named']) or 'not named'} | {o['how'] or '-'} | {o['src'] or ''} | {near} |")
    p("")
    p(f"Rows with no reading ({len(no_reading)}):")
    p("")
    for x in no_reading: p(f"- {x['call']} ({x['game']} {x['time']}, {x['kind']}): {x['said']}")
    p("")
    p(f"The other direction: in the {mins:.1f} minutes he commentated (" + ", ".join(f"{g} 0:00 to {_hm(m * 60)}" for g, m in minutes.items()) +
      "), the stored records no row matched strictly, a match-minute, beside his rows a minute.")
    p("")
    p("| Stored kind | Unmatched | a minute | His rows that accept it (a split's rows accept both sources) | His rows a minute |")
    p("|---|---|---|---|---|")
    for key in sorted(unmatched, key=lambda k: -unmatched[k]):
        st_ = "split" if key in ("split (split record)", "on_our_ground") else key
        n_ = sum(1 for o in rows_out if o["stored"] == st_)
        p(f"| {key} | {unmatched[key]} | {unmatched[key] / mins:.2f} | {n_ if n_ else 'none'} | {n_ / mins:.2f} |")
    page = "\n".join(L)
    print(page)
    if MD: open(MD, "w", encoding="utf-8").write(page + "\n")


if __name__ == "__main__":
    main()
