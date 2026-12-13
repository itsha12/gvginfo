#!/usr/bin/env python3
"""The test table of who is away (round 8, step 4-i; Fable Analysis 42's read 5, section 3): `data/model/cut_table.json` read against a run.

Each line of the table is one thing Denning marked about who is away at a second, with its source (a review key row and his mark or
words, a card of set 4 or set 5, or a ruling). It is read against the run's split and push records (`Moments.attempts`: each record's
team, members and the seconds each member is on it) and the told name, never against the plays, so it tests the cut and not the readers.

  python3 tools/golden/cut_table.py dump <engine folder> <out.jsonl> [jobs]
        every development game's records and names (`main_team` and, where the engine has it, `name_label`, the living, every 2 s),
        one line a game; the engine's switches (GVG_CUT_BUILD, GVG_NAME_BUILD) as set in the environment
  python3 tools/golden/cut_table.py score <dump.jsonl> [--table <path>] [--name auto|name|label] [--lines]
        each line met or not; --lines prints every line
  python3 tools/golden/cut_table.py agree <dump.jsonl> <plays file> [--key <path>] [--table <path>]
        the stop of step 4-i: on every Classic row a line was drawn from, the row passes `review.py score` on the plays exactly when
        all its lines are met on the records. Prints each row that disagrees; exit 1 if any does. A row that fails only on checks of who
        defends a split (side "defender", step 5's), whose lines (at most the split such a check names) are all met, is reported apart as
        outside the table: who defends is not in it.

Kinds of line (each has `rid`, `team`, `t` = [from, to] in seconds of match time, `how` = "at" (some second of t), "every" (every
second of t, on the 2 s readings) or, for a split, "record" (the split as a play tells it: one record on at some second of t holds all
of `players` at some time, with `n` players in all or `n` on it at a second of t)):
  split       one record of the team holds all of `players` at such a second (role names, matched as review.py matches who~), with
              exactly `n` on it if `n` is given, through `door` ("back door", "front door") if given (the record's way or where).
              `team` "either" is a split of either team of the game (a later check of a row that names no side).
  no split    no record of the team but one labelled a push (the main team's) is on at any second of t holding all of `players` (any
              record, with no players), with `n` on it if given, through `door` if given.
  two splits  two records of the team are on at one such second, one for each of `groups` ({players, n, door} as for split).
  joins       `player` comes onto a record of the team, which was on before him, at a second of t.
  leaves      `player` goes off a record of the team, which goes on after him, at a second of t.
  name        the team's name holds all of `includes` at such a second, or is exactly `players` if given; it holds none of `excludes`
              and only players of `within` (a name of nobody counts); with how "every", at every reading of t (over the stretch). The name read is his order
              (`name_label`, R-1129 to R-1133) where the run has it, else `main_team` as told (`--name auto`, the default); `--name name` or
              `--name label` reads one of them.
A game not in the dump is reported, never counted as met or failed (R-460)."""
import collections, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
TABLE = os.path.join(REPO, "data", "model", "cut_table.json")
KEY = os.path.join(REPO, "data", "model", "review_key.json")
cl = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
has = lambda roles, p: any(p in r for r in roles)         # as review.py's who~: the role named among the roles


def _one(rid):
    try:
        import moments
        from replaylib import Match
        from state import GameState
        from scoreboard import Scoreboard
        st = GameState(Match.from_branch(rid)); M = moments.Moments(st, Scoreboard(st)); m = M.m
        if not st.hall: return json.dumps({"rid": rid, "none": True})
        res = {"rid": rid, "teams": {str(t): m.tag[t] for t in st.teams}, "T": M.T, "att": M.attempts(), "name": {}, "label": {}}
        for tm in st.teams:
            tag = m.tag[tm]
            res["name"][tag] = [sorted(m.roles[a] for a in M.main_team(tm, u) if M.AL[a][u]) for u in range(0, M.T + 1, 2)]
            if hasattr(M, "name_label"):
                told = M.name_label(tm)[0]
                res["label"][tag] = [sorted(m.roles[a] for a in told.get(u, ()) if M.AL[a][u]) for u in range(0, M.T + 1, 2)]
        return json.dumps(res, ensure_ascii=False)
    except Exception as e:                                # fails loudly: the game is marked, and score refuses it (R-460)
        import traceback
        return json.dumps({"rid": rid, "error": repr(e), "tb": traceback.format_exc()[-2000:]})


def dump(eng, out, jobs=4):
    import concurrent.futures as cf
    sys.path.insert(0, eng); os.chdir(eng)
    import moments
    ids = moments.dev_ids()
    with open(out, "w", encoding="utf-8") as f, cf.ProcessPoolExecutor(jobs) as ex:
        for line in ex.map(_one, ids): f.write(line + "\n"); f.flush()
    bad = [json.loads(x)["rid"] for x in open(out, encoding="utf-8") if '"error"' in x[:200]]
    print(f"{len(ids)} games, {len(bad)} errors" + (f": {bad}" if bad else ""))
    return 1 if bad else 0


def load(path):
    D = {}
    for x in open(path, encoding="utf-8"):
        r = json.loads(x)
        if "error" in r: raise SystemExit(f"cut_table: {r['rid']} failed in the dump: {r['error']}")   # R-460
        D[r["rid"]] = r
    return D


def on(rec, u):
    """The record's players at second u: those on it then, and from the record's start those of its first players still on the way in
    (a split is told from when it sets out, R-510: `left` to the first second on it)."""
    return [q["role"] for q in rec["members"] if any(a <= u <= b for a, b in q["spans"])
            or (q["spans"] and rec["t0"] <= u < q["spans"][0][0] and q.get("left", q["spans"][0][0]) <= u and q["spans"][0][0] == rec["t_in"])]


def _grid(t): return range(t[0] - t[0] % 2, t[1] + 1, 2)


def _fits(rec, u, players, n, door):
    o = on(rec, u)
    if not o: return False
    if players and not all(has(o, p) for p in players): return False
    if n is not None and len(o) != n: return False
    if door and door not in (rec.get("way") or "") + " " + (rec.get("where") or ""): return False
    return True


def met(L, G, name="auto"):
    """Whether line L holds in game G (one dump line). Returns (held, what was found, in a few words)."""
    teams = list(G["teams"].values()) if L["team"] == "either" else [L["team"]]
    recs = [r for r in G["att"] if r["team"] in teams]
    t, k = L["t"], L["kind"]
    if k == "split" and L.get("how") == "record":            # a play as told: one record holds the players, and is on in t
        for r in recs:
            if r["t1"] < t[0] or r["t0"] > t[1]: continue
            roles = [q["role"] for q in r["members"]]
            if L.get("players") and not all(has(roles, p) for p in L["players"]): continue
            if L.get("door") and L["door"] not in (r.get("way") or "") + " " + (r.get("where") or ""): continue
            us = [u for u in _grid(t) if r["t0"] <= u <= r["t1"]]
            if L.get("begins"):                               # a play that starts in t: the record, or a change on it, begins there
                ev = [r["t0"], r["t_in"]] + [x for q in r["members"] for x in [q.get("left", q["from"])] + [y for s_ in q["spans"] for y in s_]] \
                     + [a for a, _ in (r.get("answer") or {}).get("arrivals") or []]
                if not any(t[0] <= e <= t[1] for e in ev): continue
            if L.get("n") is not None and len(roles) != L["n"] and not any(len(on(r, u)) == L["n"] for u in us): continue
            return True, f"the record {cl(r['t0'])} to {cl(r['t1'])}: " + ", ".join(roles)
        return False, "none"
    if k == "split":
        hits = [u for u in _grid(t) if any(_fits(r, u, L.get("players"), L.get("n"), L.get("door")) for r in recs)]
        ok = bool(hits) if L.get("how", "at") == "at" else len(hits) == len(_grid(t))
        return ok, (f"at {cl(hits[0])}" if hits else "none") + (f", {len(hits)} of {len(_grid(t))} readings" if L.get("how") == "every" else "")
    if k == "no split":                                       # a record labelled a push (the main team's, R-1134: the name put on last) is no split
        hits = [(u, r) for u in _grid(t) for r in recs if r.get("kind") != "push" and _fits(r, u, L.get("players"), L.get("n"), L.get("door"))]
        return not hits, ("none" if not hits else f"{cl(hits[0][0])}: {', '.join(on(hits[0][1], hits[0][0]))}")
    if k == "two splits":
        A, B = L["groups"]
        for u in _grid(t):
            ra = [r for r in recs if _fits(r, u, A.get("players"), A.get("n"), A.get("door"))]
            rb = [r for r in recs if _fits(r, u, B.get("players"), B.get("n"), B.get("door"))]
            if any(a is not b for a in ra for b in rb): return True, f"at {cl(u)}"
        return False, "never two at once"
    if k in ("joins", "leaves"):
        for r in recs:
            for q in r["members"]:
                if not has([q["role"]], L["player"]): continue
                for a, b in q["spans"]:
                    if k == "joins" and t[0] <= a <= t[1] and any(on(r, u) and set(on(r, u)) != {q["role"]} for u in range(a - 2, a - 13, -2)) : return True, f"at {cl(a)}"
                    if k == "leaves" and t[0] <= b <= t[1] and any(on(r, u) and q["role"] not in on(r, u) for u in range(b + 2, b + 13, 2)): return True, f"at {cl(b)}"
        sp = [(r["t_in"], [s for q in r["members"] if has([q["role"]], L["player"]) for s in q["spans"]]) for r in recs]
        sp = [s for s in sp if s[1]]
        return False, "; ".join(f"on from {cl(s[0][0])} to {cl(s[0][1])}" for _, ss in sp for s in [ss][:1] if s) or "never on a record"
    if k == "name":
        src = name if name != "auto" else ("label" if (G.get("label") or {}).get(L["team"]) else "name")
        N = (G.get(src) or {}).get(L["team"])
        if not N: return False, f"no {src} in the dump"
        def ok_at(who):
            if L.get("players") is not None and sorted(who) != sorted(L["players"]): return False
            if L.get("includes") and not all(has(who, p) for p in L["includes"]): return False
            if L.get("excludes") and any(has(who, p) for p in L["excludes"]): return False
            if L.get("within") is not None and not all(any(p in w for p in L["within"]) for w in who): return False
            return True
        us = [u for u in _grid(t) if u // 2 < len(N)]
        if L.get("how", "at") == "every":                     # over the stretch: every reading of t
            bad = [u for u in us if not ok_at(N[u // 2])]
            if us and not bad: return True, f"{len(us)} of {len(us)} readings"
            u = bad[0] if bad else _grid(t)[0]
            return False, f"{len(us) - len(bad)} of {len(us)} readings; first not at {cl(u)}: {', '.join(N[u // 2]) if u // 2 < len(N) else '?'}"
        for u in us:
            if ok_at(N[u // 2]): return True, f"at {cl(u)}"
        u = _grid(t)[0]
        return False, f"{cl(u)}: {', '.join(N[u // 2]) if u // 2 < len(N) else '?'}"
    raise ValueError(f"cut_table: unknown kind {k!r} on {L['id']}")


def score(path, table=TABLE, name="auto", show=False):
    T = json.load(open(table, encoding="utf-8"))["lines"]; D = load(path)
    res, out = collections.Counter(), []
    for L in T:
        G = D.get(L["rid"])
        if G is None or G.get("none"): res["game not in the run"] += 1; out.append((L, None, "game not in the run")); continue
        ok, what = met(L, G, name)
        res["met" if ok else "not met"] += 1; out.append((L, ok, what))
    for L, ok, what in out:
        if show or ok is False:
            src = L["source"].get("row") or L["source"].get("ruling")
            print(f"{L['id']} {'met' if ok else ('NOT MET' if ok is False else 'no game')} {L['match']} {L['team']} {L['kind']} {cl(L['t'][0])}-{cl(L['t'][1])}"
                  f" {L.get('players') or L.get('player') or L.get('includes') or ''}{' n=' + str(L['n']) if 'n' in L else ''}{' ' + L['door'] if L.get('door') else ''}"
                  f" [{src}]: {what}")
    print("\nThe table:", ", ".join(f"{v} {k}" for k, v in sorted(res.items())), f"of {len(T)} lines")
    return out


def agree(path, plays, key=KEY, table=TABLE):
    sys.path.insert(0, HERE)
    import review, plays_store
    K = {r["id"]: r for r in json.load(open(key, encoding="utf-8"))["rows"]}
    P = plays_store.load(plays); by = collections.defaultdict(list)
    for p in P["plays"]: by[p["rid"]].append(p)
    out = score(path, table)
    rows = collections.defaultdict(list)
    for L, ok, what in out:
        for s in [L["source"]] + L["source"].get("also", []):
            if s.get("row") in K and review.binding(K[s["row"]]): rows[s["row"]].append((L, ok))
    bad = outside = 0
    for rid_, Ls in sorted(rows.items()):
        r = K[rid_]; X = P.get("flag_cost", {}).get(r["rid"])
        failing = [i for i, c in enumerate(r["checks"]) if not c.get("open") and not review.check(by[r["rid"]], c, X)] if r["rid"] in by else None
        passes = None if failing is None else not failing
        lines_met = all(ok for _, ok in Ls if ok is not None)
        if passes is False and lines_met and all(r["checks"][i].get("has", r["checks"][i].get("none", {})).get("side") == "defender" for i in failing):
            outside += 1
            print(f"outside the table {rid_} ({r['type']}) {r['match']} {cl(r['window'][0])}: review.py fails only on who defends (checks {failing}: step 5's); the table draws from them at most the split they name, and its lines are met")
            continue
        if passes is None or passes != lines_met:
            bad += 1
            print(f"DISAGREE {rid_} ({r['type']}) {r['match']} {cl(r['window'][0])}: review.py {'pass' if passes else ('FAIL' if passes is False else 'no game')},"
                  f" table {'met' if lines_met else 'not met'}: " + ", ".join(f"{L['id']} {'met' if ok else 'NOT MET'}" for L, ok in Ls))
    n_pass = sum(1 for k in rows if K[k]["rid"] in by and all(review.check(by[K[k]["rid"]], c, P.get("flag_cost", {}).get(K[k]["rid"])) for c in K[k]["checks"] if not c.get("open")))
    print(f"\nClassic rows the table is drawn from: {len(rows)} ({n_pass} pass review.py on these plays); rows where the table and review.py disagree: {bad}; rows failing only on who defends, outside the table: {outside}")
    return 1 if bad else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    if not a: print(__doc__); sys.exit(0)
    if a[0] == "dump": sys.exit(dump(a[1], a[2], int(a[3]) if len(a) > 3 else 4))
    if a[0] == "score": score(a[1], opt("--table", TABLE), opt("--name", "auto"), "--lines" in a); sys.exit(0)
    if a[0] == "agree": sys.exit(agree(a[1], a[2], opt("--key", KEY), opt("--table", TABLE)))
    print(__doc__); sys.exit(2)
