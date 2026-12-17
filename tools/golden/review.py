#!/usr/bin/env python3
"""The review key (R-450, R-491 to R-497): every row Denning has marked.

From 2026-11-15 he grades each situation on a fresh game (R-492): Classic, Visible, Weak, No decision (or Repeat), and
for a decision says whether the engine read it Correct, Partly or Incorrect. Only a Classic row is a test the reading
must go on passing (R-494); a Visible, Weak or No decision row is reported. The rows marked before that day (sets 1,
w1p1, w1p2, w2) are history (R-491): scored and reported after every change, and they never block one.

  python3 tools/golden/review.py score <plays file> [--key <path>] [--owed <path>]
                                                                     score a run (from `moments.py all <file> --dev`). Ends with an
                                                                     error when a Classic row fails that is not on the owed list
                                                                     (data/model/owed_rows.json: each row, the step that owes it, the
                                                                     date). The list is printed every run; an owed row that fails is
                                                                     printed "OWED classic", one that passes "OWED ROW NOW PASSES" (struck
                                                                     from the list in the same step). The summary still counts every
                                                                     failing Classic row as FAIL
  python3 tools/golden/review.py rows [--key <path>]                 the rows and their marks
  python3 tools/golden/review.py game <report id> <plays file>       one whole game, every situation the engine reads, as a
                                                                     table for him to mark while he watches it (R-454)
  python3 tools/golden/review.py file <report id> <rows.json> <marks.json> --set w2
                                                                     his marks on one game of the page into the key (rows, his words,
                                                                     the text he saw; no checks), with the game's score
  python3 tools/golden/review.py numbers [--steps 0.5,0.75,1.25,2] [--names FIGHT_LINK,JOIN_S]
                                                                     the numbers test (R-470): each draft number of the fight reading
                                                                     at those shares of its value, against every marked row (about a
                                                                     minute a value, one at a time: a run already uses every core)
  python3 tools/golden/review.py compare <report id> <rows.json> <marks.json> <plays he marked> name=<plays> ...
                                                                     one marked game, several engines against his verdicts on
                                                                     it (the before-and-after test)
  python3 tools/golden/review.py export <plays file> <out.json> --part N --confidence <file from confidence.py run> [--set f1] [--label "game 1"] [--drop <id>,<id>]
                                                                     the games of that part of a whole-game set (dev_set.json) as
                                                                     the rows of the site's Model > Game review page, where he
                                                                     marks the reading of each situation and each side's call
                                                                     (R-455; written to main's data/model/game_reviews.json; his
                                                                     marks are saved by the page to game_review_marks.json)
  python3 tools/golden/review.py lord <out.json> <report id>:<m:ss> ... [--gvg <main>/data/model/lord_gvg.json]
                                                                     picked Lord pushes as the rows of the site's Model > Game review
                                                                     > Lord push view (R-633; written to main's data/model/lord_rows.json;
                                                                     his marks are saved by the page to lord_row_marks.json). Reads the
                                                                     matches itself, with no plays file. Each row sets gvg.report's own
                                                                     Lord damage total for the match beside the engine's summed hits (R-632),
                                                                     and with --gvg gvg.report's own record of the push: its Lord damage,
                                                                     Entourage, each team's aggressiveness going in and coming out, the
                                                                     Lord's health
  python3 tools/golden/review.py lord-record <out.json> <probe file> ...
                                                                     gvg.report's Lord damage record of single matches, from files of the
                                                                     probe branch fetched with pick summary.objectives.guild_lord_damage,
                                                                     kept small (scores, every hit, heal and effect on a Lord by the
                                                                     second, the pit NPCs' deaths, Entourage, health where it changes);
                                                                     matches already in the file are kept. A stand-in until the trim
                                                                     keeps this record for every match (R-632)

  python3 tools/golden/review.py execution <plays file> <out.json> <report id> ...
                                                                     every death of the games picked with the checked chances his team missed, as
                                                                     the rows of the site's Model > Game review > Execution view (R-713; written
                                                                     to main's data/model/execution_rows.json; his marks are saved by the page
                                                                     to execution_row_marks.json)

The key (`data/model/review_key.json`, on main; a copy rides on the branch) holds, for each row he was shown: the match,
the window, what the engine said then (`shown`), his mark and his words (`said`), and `checks`: Claude's reading of his
mark as things the plays must hold or must not hold, which he corrects. A check names plays by `play`, `side`, `team` and
a window in seconds of match time (`at` = the play overlaps it, `start` = the play begins inside it, `end` = it ends inside it), and `want` gives the
fields they must carry (`who~` = these roles among who, `who#` = how many, `scenario~` = these words in the scenario, `tests` = a test of the play by its words and whether it held; a
list of values = any of them; a dotted name such as `clock.their_waited_back` reads inside a field). `has` passes when one play fits, `none` when no play fits. A check marked `open` is a
fault known and not yet fixed: it is reported apart and does not fail the row. A row's `fight_checks` hold his calls of a second (R-1110, R-1111): one with
`fights_now` is read against the stored fights of that second (`flag_cost[rid]["fights_now"]`, written with the fights switch on): `{"at": second, "own_fight":
{team: [roles]}, "apart_from": "the rest"}` passes when a fight of that second holds exactly those players and another fight stands beside it; `{"at": second,
"one_fight_with": {team: [roles] or "six players"}}` when that second has one fight only, holding exactly those players (or that many of the team). It fails the row
as a check does, unless marked `open`; in a run with no `fights_now` (the switch off) it is not read, and said so. The other `fight_checks` are notes. A check with
`two_groups` is read against the stored record of a team in two groups (`flag_cost[rid]["two_groups"]`, round 11): `{"team": ..., "at": [from, to], "parts": [{"who": [roles],
"ground": "own" / "field" / "enemy", "place": a place or a list of them}, {...}]}` passes when at every second from `from` to `to` the team stands in exactly two groups of two
living players or more, the one holding exactly the first part's players and the other the second's, each on its ground and place where they are given. A run whose match did not
read, or that holds no such record, is said as NOT READ and fails the gate (R-460). Engine faults go here as checks, never
into RULINGS.md (R-452). An accuracy figure by kind of play comes from the rows of a whole-game review (R-454), where
every call of a game is marked, not from rows picked to cover rare plays."""
import collections, json, os, sys
import plays_store                                       # tools/golden/plays_store.py: the plays file through its store, else a plain load (lean.py retired)

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
KEY = os.path.join(REPO, "data", "model", "review_key.json")
OWED = os.path.join(REPO, "data", "model", "owed_rows.json")      # the owed list (step J, Fable Analysis 47 section 2): read from this checkout, never from main's key
cl = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"


def fits(p, sel, want):
    for k in ("play", "side", "team"):
        if k in sel and p.get(k) != sel[k]: return False
    if "at" in sel and not (p["t1"] >= sel["at"][0] and p["t0"] <= sel["at"][1]): return False
    if "start" in sel and not (sel["start"][0] <= p["t0"] <= sel["start"][1]): return False
    if "end" in sel and not (sel["end"][0] <= p["t1"] <= sel["end"][1]): return False
    for k, v in (want or {}).items():
        if k == "who~":
            if not all(any(w in r for r in p.get("who", [])) or w in p.get("scenario", "") for w in v): return False
        elif k == "who#":
            if len(p.get("who", [])) != v: return False
        elif k == "tests":                                   # {words of a test: held or not}, among the play's tests
            T = dict(p.get("tests", {}), **p.get("any_of", {}))
            for w, val in v.items():
                got = [x for q, x in T.items() if w in q]
                if not got or bool(got[0]) != val: return False
        elif k == "scenario~":
            if not all(w in p.get("scenario", "") for w in ([v] if isinstance(v, str) else v)): return False
        elif isinstance(v, list):
            if _get(p, k) not in v: return False
        elif _get(p, k) != v: return False
    return True


def _get(p, k):
    """A field of a play, or one inside it by a dotted name (`clock.their_waited_back`: what a flag card is written from)."""
    for part in k.split("."):
        p = p.get(part) if isinstance(p, dict) else None
    return p


class RecordNotRead(Exception):
    """A check asked of a record this run does not hold (R-460): never read as a pass, nor as a plain fail of the reading."""


def two_groups_check(c, extra):
    """One `two_groups` check against the match's stored record of its teams in two groups (`flag_cost[rid]["two_groups"]`, the docstring above)."""
    q = c["two_groups"]; role = lambda x: x.replace(" (WoC)", "")
    rec = (extra or {}).get("two_groups")
    if rec is None: raise RecordNotRead("this run holds no two_groups record for the match")
    (a, b), parts = q["at"], q["parts"]
    if not a <= b or len(parts) != 2 or not all(p["who"] for p in parts): raise ValueError(f"a two_groups check needs its seconds in order and two parts with players: {q}")
    last = lambda rows, u: next((x for x in reversed(rows) if x[0] <= u), None)      # the entry that stands at second u
    def stands(g, p, u):
        if {role(x) for x in last(g["who"], u)[1]} != {role(x) for x in p["who"]}: return False
        if not ("ground" in p or "place" in p): return True
        x = last(g["ground"], u)
        return x is not None and all(k not in p or x[i] in ([p[k]] if isinstance(p[k], str) else p[k]) for k, i in (("ground", 2), ("place", 3)))
    for u in range(int(a), int(b) + 1):                      # every second: exactly these two groups, each in its own place
        G = [g for r in rec if r["team"] == q["team"] and r["t0"] <= u <= r["t1"] for g in r["groups"] if g["t0"] <= u <= g["t1"]]
        if len(G) != 2 or not any(stands(G[i], parts[0], u) and stands(G[1 - i], parts[1], u) for i in (0, 1)): return False
    return True


def check(plays, c, extra=None):
    if "two_groups" in c: return two_groups_check(c, extra)
    if "record" in c:                                        # a record kept beside the plays (`flag_cost[rid]`: the end record, R-648), its fields by dotted name
        rec = (extra or {}).get(c["record"])
        return rec is not None and all((_get(rec, k) in v) if isinstance(v, list) else _get(rec, k) == v for k, v in c["want"].items())
    kind = "has" if "has" in c else "none"
    sel = c[kind]
    hit = [p for p in plays if fits(p, sel, c.get("want") if kind == "has" else sel.get("want"))]
    return bool(hit) if kind == "has" else not hit


def binding(r):
    """Only a row he graded Classic is a test the reading must pass (R-494). A row of the earlier marking (no grade) is
    history (R-491), and a Visible, Weak or No decision row is reported: none of them blocks a change."""
    return r.get("grade") == "classic"


_NUM = {w: i for i, w in enumerate("no one two three four five six seven eight".split())}

def fight_now_check(fn, c):
    """One `fights_now` check of a row's `fight_checks` against a match's stored fights of the second (the docstring above)."""
    q = c["fights_now"]; at = q["at"]
    role = lambda x: x.replace(" (WoC)", "")
    now = [{tm: {role(x) for x in who} for tm, who in f["who"].items()} for f in fn if f["t0"] <= at <= f["t1"]]
    def fits(f, want):
        for tm, v in want.items():
            if isinstance(v, str):
                if len(f.get(tm, ())) != _NUM.get(v.split()[0], -1): return False
            elif f.get(tm, set()) != {role(x) for x in v}: return False
        return True
    if "own_fight" in q: return any(fits(f, q["own_fight"]) for f in now) and (len(now) > 1 or not q.get("apart_from"))
    if "one_fight_with" in q: return len(now) == 1 and fits(now[0], q["one_fight_with"])
    return True


def score(path, key=KEY, owed=OWED):
    """Returns the number of failing Classic rows that are not on the owed list (the gate: 0 passes)."""
    K = json.load(open(key)); D = plays_store.load(path)
    O = {r["id"]: r for r in json.load(open(owed, encoding="utf-8"))["rows"]} if owed and os.path.exists(owed) else {}
    owed_state = {}                                           # owed id -> "fails" / "passes" / why it was not scored   # through the store beside the file, else a plain load (tools/golden/plays_store.py)
    by = collections.defaultdict(list)
    for p in D["plays"]: by[p["rid"]].append(p)
    res, missing, by_type = collections.Counter(), [], collections.defaultdict(lambda: [0, 0])
    unread = []                                               # (row, why): a check whose record or match this run did not read (R-460): the gate fails on it, owed or not
    opened = collections.defaultdict(lambda: [0, 0])          # set -> [open checks that now hold, open checks]
    for r in K["rows"]:
        if not r.get("checks"):
            res["no check (not marked, or nothing to test)"] += 1
            if r["id"] in O: owed_state[r["id"]] = "has no check in the key"
            continue
        if r["rid"] not in by:
            missing.append(r["id"])
            if r["rid"] in D.get("errors", {}) and any("two_groups" in c for c in r["checks"]): unread.append((r["id"], f"its match did not read: {str(D['errors'][r['rid']])[:200]}"))
            if r["id"] in O: owed_state[r["id"]] = "its match is not in the run"
            continue
        firm = [c for c in r["checks"] if not c.get("open")]; opn = [c for c in r["checks"] if c.get("open")]
        X = D.get("flag_cost", {}).get(r["rid"])
        def held(c):
            try: return check(by[r["rid"]], c, X)
            except RecordNotRead as e: unread.append((r["id"], str(e))); return False
        bad = [c for c in firm if not held(c)]
        still = [c for c in opn if not held(c)]
        fnc = [c for c in r.get("fight_checks") or [] if "fights_now" in c]      # his calls of a second (R-1110, R-1111), read against the stored fights of the second
        if fnc and (X is None or "fights_now" not in X): res["fights_now checks not read (no fights_now in this run: the fights switch is off)"] += len(fnc)
        elif fnc:
            fn = X["fights_now"]
            bad += [c for c in fnc if not c.get("open") and not fight_now_check(fn, c)]
            for c in fnc:
                if c.get("open"): opn.append(c); still += [] if fight_now_check(fn, c) else [c]
                elif fight_now_check(fn, c): print(f"holds, of the second: {r['id']} ({r['type']}): {c.get('why', '')}")
        opened[r.get("set")][0] += len(opn) - len(still); opened[r.get("set")][1] += len(opn)
        ok = not bad
        what = "classic" if binding(r) else (r.get("grade") or "history")
        if not binding(r):
            if r["id"] in O: owed_state[r["id"]] = f"is not a Classic row (graded {what})"
            res[f"{what}, holds" if ok else f"{what}, does not hold (reported; blocks nothing)"] += 1
            if bad: print(f"{what} {r['id']} ({r['type']}; his mark: {r.get('mark')}) {r['match']} {cl(r['window'][0])}-{cl(r['window'][1])}: no longer holds")
        else:
            res["classic, pass" if ok else "FAIL"] += 1
            by_type[r["type"]][0] += ok; by_type[r["type"]][1] += 1
            if r["id"] in O: owed_state[r["id"]] = "passes" if ok else "fails"
            if bad and r["id"] in O:
                print(f"OWED classic {r['id']} (owed by {O[r['id']]['owed_by']}, since {O[r['id']]['since']}; {r['type']}; his mark: {r['mark']}) {r['match']} {cl(r['window'][0])}-{cl(r['window'][1])}")
                for c in bad: print("     ", json.dumps(c, ensure_ascii=False))
            elif bad:
                print(f"FAIL classic {r['id']} ({r['type']}; his mark: {r['mark']}) {r['match']} {cl(r['window'][0])}-{cl(r['window'][1])}")
                for c in bad: print("     ", json.dumps(c, ensure_ascii=False))
        for c in still: print(f"open {r['id']} ({r['type']}; {what}): {c.get('why', '')}")
        for c in opn:
            if c not in still: print(f"now passes, was open: {r['id']} ({r['type']}): {c.get('why', '')}")
    print("\nThe review key:", ", ".join(f"{v} {k}" for k, v in sorted(res.items())), (f"; matches not in the run: {missing}" if missing else ""))
    print("Open checks that hold now, of the open checks, by set: " + "; ".join(f"{k}: {a} of {b}" for k, (a, b) in sorted(opened.items(), key=str) if b))
    if by_type: print("Classic rows by kind of play (passing of checked): " + "; ".join(f"{k} {a}/{b}" for k, (a, b) in sorted(by_type.items())))
    keyed = {r["id"] for r in K["rows"]}
    for i in O:
        if i not in keyed: owed_state[i] = "is not in the key"
    print(f"The owed list ({os.path.relpath(owed, REPO) if O else 'none'}): {len(O)} rows" + (":" if O else ""))
    for i, o in O.items():
        st = owed_state.get(i, "not scored")
        print(f"  owed {i}: owed by {o['owed_by']}, since {o['since']}; {st}" + (f" ({o['what']})" if o.get("what") else ""))
        if st == "passes": print(f"OWED ROW NOW PASSES: {i} (owed by {o['owed_by']}): strike it from the owed list in this step")
        elif st != "fails": print(f"OWED ROW NOT READ: {i} {st}: the list names a row this run cannot score")
    unowed = res["FAIL"] - sum(1 for s in owed_state.values() if s == "fails")
    for i, why in unread: print(f"NOT READ: {i}: {why}")
    print(f"The gate: {res['FAIL']} Classic rows fail, {res['FAIL'] - unowed} of them owed, {unowed} not owed" + (f"; {len(unread)} checks NOT READ" if unread else "") + (" -> the gate FAILS" if unowed or unread else " -> the gate passes"))
    return unowed + len(unread)


def situations(plays):
    """A game's plays grouped into situations: the two sides of one split phase, of one numbers moment, of one push on
    a flagger or of one Lord push are one situation, read once and judged from each side."""
    G = collections.OrderedDict()
    flags = [p for p in plays if (p["play"] == "flag" and p.get("run_id")) or p["play"] == "opening"]
    for p in sorted([p for p in plays if p not in flags], key=lambda p: (p["t0"], p["t1"])):
        kind = {"flagger pushed": "push flagger"}.get(p["play"], p["play"])
        k = (kind, p["t0"]) if kind == "numbers" else (kind, p["t0"], p["t1"]) if kind in ("lord", "push flagger") else (kind, p["t0"], p.get("size"), p.get("defenders")) if kind == "split" else (kind, p["t0"], p["team"])
        if kind == "split" and p.get("change") and p.get("of"):       # R-514: who joins, collapses on or leaves a split fight is a decision of its own in the data, shown in the row of the split it belongs to
            k = next((q for q in G if q[0] == "split" and abs(q[1] - p["of"][1]) <= 2 and any(x["side"] == "attacker" and x["tm"] == p["of"][0] and not x.get("change") for x in G[q])), k)
        elif kind == "split":                             # the attacker's and the defender's play of a phase can end a few seconds apart
            k = next((q for q in G if q[0] == "split" and q[2:] == k[2:] and abs(q[1] - k[1]) <= 2 and not all(x.get("change") for x in G[q])), k)
        G.setdefault(k, []).append(p)
    return sorted(list(G.values()) + flag_rows(flags), key=lambda g: (min(p["t0"] for p in g), max(p["t1"] for p in g)))


def flag_rows(flags):
    """The flag plays of a game as rows in which every run is told once (R-521, his words: "We have many runs being counted or explained twice ... the opening
    is described twice, single runs are described from both players sides even though one is really responding to the other and it's duplicated"). A flag play
    is one team's answer to the other's run, and the run it answers with is in turn answered, so each run stood in two rows. Here the opening is one row (R-520),
    and after it a row is a run and the run that answers it: the play that judges each of the two is under it, a stay or a flag in hand that follows the answer
    is said in the same row, and the two legs of a double run are one run. A run that only answers one already told gets a row of its own, said as an answer."""
    rows, P = [], sorted(flags, key=lambda p: (p["t0"], p["t1"]))
    op = [p for p in P if p.get("opening")]
    told = {x for p in op for x in (p.get("run_id"), p.get("answer_id")) if x}
    if op:
        own = [p for p in op if p["play"] == "opening"]      # each team's first flag, the same job for both (R-520); a first flag that was more than that (a double run from the gates, a flag held in hand) keeps its own call beside them
        op = (own + [p for p in op if p["play"] != "opening" and p["job"] != "Get the first flag in"]) if own else op
        for p in op: p["_row"] = op[0]["opening"]
        rows.append(op)
    P = [p for p in P if not p.get("opening")]
    when = lambda r: int(r.split("-", 1)[1])
    by_trigger, by_answer = {}, collections.defaultdict(list)
    for p in P:
        by_trigger.setdefault(p["run_id"], p)
        if p.get("answer_id"): by_answer[p["answer_id"]].append(p)
    for r in sorted({x for p in P for x in (p["run_id"], p.get("answer_id")) if x}, key=lambda r: (when(r), r)):
        if r in told: continue
        told.add(r)
        lead = by_trigger.get(r)
        ans = lead.get("answer_id") if lead is not None else None
        pair = [r] + ([ans] if ans and ans not in told else [])
        told.update(pair)
        row = [p for x in pair for p in by_answer.get(x, [])]
        row += [p for x in pair for p in [by_trigger.get(x)] if p is not None and not p.get("answer_id") and p not in row]      # they stay, or have a flag in hand: said with the run it answers
        if lead is not None and lead not in row and (ans is None or ans in told) and not any(lead is q for g in rows for q in g): row.append(lead)      # its answer was told already, as the answer to an earlier run
        row = [p for i, p in enumerate(row) if not any(p is q for q in row[:i]) and not any(p is q for g in rows for q in g)]
        if not row: continue
        if lead is not None:
            text = lead["said"][0] + "; " + lead["said"][1]
            after = by_trigger.get(ans) if len(pair) > 1 else None
            if after is not None and not after.get("answer_id") and after in row: text += "; " + after["said"][1].replace(" stays", " then stays", 1)
        else:
            q = by_answer[r][0]
            text = q["said"][1] + ", in answer to " + q["said"][0]
        for p in row: p["_row"] = text
        rows.append(sorted(row, key=lambda p: (p["t0"], p["t1"])))
    left = [p for p in P if not any(p is q for g in rows for q in g)]      # nothing is dropped: a play no row took is a row of its own
    for p in left: p["_row"] = p["scenario"]
    return rows + [[p] for p in left]


def game(rid, path, set_id="w"):
    """One game, every situation the engine reads, as a table for Denning to mark while he watches it (R-454)."""
    D = json.load(open(path)); rid = next(r for r in D["matches"] if r.startswith(rid)); m = D["matches"][rid]
    P = [p for p in D["plays"] if p["rid"] == rid]
    print(f"**{' v '.join(m['teams'])}, {m['map']}, {m['date']}** ([replay](https://gvg.report/report/{rid}#map)); {len(situations(P))} situations\n")
    print("| # | Time | What the engine reads | Each side's job & result |\n|---|---|---|---|")
    for i, g in enumerate(situations(P), 1):
        read = _reads(g)
        res = []
        for p in g:
            tests = [("yes: " if v else "no: ") + k for k, v in list(p["tests"].items()) + list(p.get("any_of", {}).items())]
            lab = label_of(p)
            res.append(f"**{p['team']}**" + (f" ({p['side']})" if p["side"] not in ("own",) and p["play"] in ("split", "lord") else "") + (f" [{lab}]" if lab else "") + (": told as a fact, with no job to meet" if not p["job"] else f": {p['job']}. **{'Met' if p['met'] else 'Not met'}**" + (" (" + "; ".join(tests) + ")" if tests else "") + ("" if p.get("ruled", True) else " *(job is a draft)*")))      # a play with no job (a flag run by a team held in its base) has no verdict either (R-621)
        print(f"| {i} | {cl(g[0]['t0'])}–{cl(max(p['t1'] for p in g))} | {read} | " + "<br>".join(res) + " |")


FIRST = {"split": ("attacker", "defender", "attacker's main team", "defender's main team"), "lord": ("attacker", "defender")}


def label_of(p):
    """The call of a play in a word or two. At the opening a team's first flag is not called a run (R-520)."""
    if p.get("opening"): return "the first flag" + ("" if p.get("ours") in (None, "single run") else f": {p.get('ours')}")
    return p.get("call") or p.get("answer") or p.get("ours") or ""


def _reads(g):
    """What the engine reads in a situation, in one line; sorts its plays (the attacker first, then the defender)."""
    g.sort(key=lambda p: (bool(p.get("change")), p.get("at", 0) if p.get("change") else 0, FIRST.get(p["play"], ()).index(p["side"]) if p["side"] in FIRST.get(p["play"], ()) else 0, p["play"] != "push flagger"))
    if g[0].get("_row"): return g[0]["_row"] + (" (Shadow of Haste run: set aside)" if any(p.get("soh") for p in g) else "")      # a flag row: every run told once (R-521), the opening as one description (R-520)
    read = g[0]["scenario"] + ("; ".join([""] + [p["scenario"].split(": ", 1)[-1] for p in g[1:] if p["play"] == "split" and not p.get("change") and p["side"] == "defender" and p.get("call") in ("collapse", "full collapse", "part-run")]))
    ll = next((p["lord_line"] for p in g if p.get("lord_line")), None)
    if ll: read += ". " + ll                                   # a push on the Lord before the play for 28:00 is told with the row it grew out of (R-644, R-650)
    def move(p):                                          # "Ranger joins the split at 18:28"; "Hammer B, 8 Monk join the defence at 12:48"
        one, what = len(p["who"]) == 1, p.get("call") or p.get("answer")
        verb = {"join": "joins" if one else "join", "leave": "leaves" if one else "leave", "collapse": "collapses on it" if one else "collapse on it"}.get(what, what)
        return f"{', '.join(p['who'])} ({p['team']}) {verb}" + ("" if what == "collapse" else " the split" if p["side"] == "attacker" else " the defence") + f" at {cl(p.get('at', p['t0']))}"
    moves = [move(p) for p in g if p.get("change")]
    if moves and not g[0].get("change"): read += ". Who came and went, each a decision of its own: " + "; ".join(dict.fromkeys(moves))
    if g[0]["play"] == "numbers" and len(g) > 1:
        o = g[1]["scenario"]; k = o.find("), from ")                    # the other side's call: what follows the numbers and their source (the numbers themselves can hold "; then ...")
        read += " | " + o[max(k, 0):].split("; ", 1)[-1]
    if g[0].get("soh"): read += " (Shadow of Haste run: set aside)"
    return read


BANDS = ("none", "low", "medium", "high")
REASONS = {"brief": "too brief", "small": "impact too small to make a difference", "nofight": "no real fight, nothing at stake", "unclear": "weak or unclear small edge in a real game"}      # his four reasons for a Weak or No decision grade (2026-11-16), ticked on the page


import confidence as bands_of                              # tools/golden/confidence.py: the band of a reading


def export(path, out, part, set_id="f1", label=None, drop=(), confidence=None):
    """The games of one part of a whole-game set as the rows of the site's Game review page (R-455): for each situation
    what the engine reads, and under it each side's call with its job, the result and the tests behind the result. He
    marks the reading and every call on its own. Games already in the file from another part are kept."""
    import datetime, subprocess
    D = json.load(open(path))
    if not confidence: sys.exit("export: give --confidence <file from tools/golden/confidence.py run>: every situation is put to him with the engine's confidence (R-492)")
    C = json.load(open(confidence))["plays"]
    whole = json.load(open(os.path.join(REPO, "data", "model", "dev_set.json")))["whole_game"]
    want = [w["rid"] for w in whole if w["set"] == set_id and w.get("part") == part]
    kept_back = {w["rid"] for w in whole if w.get("part") in ("hidden", "spare")}                                    # R-467: never on the page, whatever is asked for
    main_labels, own_labels = os.path.join(os.path.dirname(os.path.abspath(out)), "..", "maps", "labels"), os.path.join(REPO, "data", "maps", "labels")
    if os.path.isdir(main_labels):                                                                                   # his hall labels are saved to main: rows read from older labels would be put to him as the engine's reading
        differ = [f for f in sorted(os.listdir(main_labels)) if f.endswith(".json") and (not os.path.exists(os.path.join(own_labels, f)) or open(os.path.join(main_labels, f), "rb").read() != open(os.path.join(own_labels, f), "rb").read())]
        if differ: sys.exit("export: hall labels on main differ from the branch (" + ", ".join(differ) + "): copy them over, run the development set again, then export")
    old = json.load(open(out)) if os.path.exists(out) else {"games": []}
    games = [g for g in old["games"] if g["rid"] not in want and g["rid"] not in kept_back and not any(g["rid"].startswith(x) for x in drop)]      # drop: games taken off the page
    for rid in want:
        m = D["matches"][rid]; P = [p for p in D["plays"] if p["rid"] == rid]; sits = []
        if rid not in C or any(p["id"] not in C[rid] for p in P): sys.exit(f"export: {rid[:8]} has plays the confidence file does not hold: run confidence.py on this engine first (R-460)")
        for i, g in enumerate(situations(P), 1):
            read = _reads(g); calls = []
            unclear = g[0].get("unclear") if all(p.get("clear") is False for p in g) else None      # R-488: nothing a team clearly had to decide: told as context, with no call under it
            for p in ([] if unclear else [p for p in g if p["job"]]):      # a play told as a fact has no job and so no call to mark or verdict to show (R-621): its row says what happened
                side = p["side"] if p["side"] not in ("own",) and p["play"] in ("split", "lord", "numbers") else ""
                moved = f": {', '.join(p['who'])} at {cl(p['at'])}" if p.get("change") and p.get("at") is not None else ""
                calls.append({"id": p["id"], "team": p["team"], "side": side, "label": label_of(p) + moved + (f": {p['hand']}" if p.get("hand") else ""), "job": p["job"], "met": bool(p["met"]),
                              "tests": [[bool(v), k] for k, v in list(p["tests"].items()) + list(p.get("any_of", {}).items())], "any": bool(p.get("any_of")) and bool(p["tests"]) is False, "draft": not p.get("ruled", True)})
            # one band a situation (R-515): low when a quarter's move makes the engine stop reading it, medium when it is still read but its details move, or it goes at half or double (confidence.py, fitted to his grades of five games)
            both = bands_of.band_of([C[rid][p["id"]] for p in g if not p.get("change")] or [C[rid][p["id"]] for p in g], [C[rid][p["id"]] for p in g if p.get("change")] if not all(p.get("change") for p in g) else ())
            conf = {"band": "none", "why": unclear[0].upper() + unclear[1:] + "."} if unclear else {"band": both["band"], "why": both["why"]}
            sits.append({"n": i, "id": "s:" + g[0]["id"], "kind": "opening" if g[0].get("opening") else {"flagger pushed": "push flagger"}.get(g[0]["play"], g[0]["play"]), "t0": g[0]["t0"], "t1": max(p["t1"] for p in g), "reads": read, "confidence": conf,
                         "plays": [{"play": p["play"], "team": p["team"], "t0": p["t0"]} for p in g], "calls": calls, **({"unclear": unclear} if unclear else {})})
        twice = (D.get("flag_cost", {}).get(rid) or {}).get("selfcheck") or []
        games.append({"scheme": 2, "set": set_id, "part": part, "label": label or f"part {part}", "rid": rid, "teams": m["teams"], "map": m["map"], "date": m["date"], "situations": sits,
                      "selfcheck": [f"{c['who']} {cl(c['from'])} to {cl(c['to'])}: {c['in'][0]} and {c['in'][1]}" for c in twice]})
    commit = subprocess.run(["git", "-C", REPO, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    json.dump({"about": "The rows of Model > Game review (R-454, R-455, R-492): every situation the engine reads in each review game, with the engine's confidence that it is a decision, written by tools/golden/review.py export on the engine branch. Games with scheme 2 are graded his new way; the others are history (R-491). His marks are in game_review_marks.json, never here.",
               "generated": datetime.date.today().isoformat(), "engine": commit, "games": games}, open(out, "w"), ensure_ascii=False, indent=1)
    print("; ".join(f"{' v '.join(g['teams'])}: {len(g['situations'])} situations, {sum(len(s['calls']) for s in g['situations'])} calls" for g in games))


LORD_KIND = {"damage": "d", "life_steal": "l", "heal": "h", "effect": "e"}


def lord_record(out, files):
    """gvg.report's own Lord damage record of single matches (R-632), from probe files fetched with the pick
    `summary.objectives.guild_lord_damage`, kept small. Per match: `scores` (each team's damage to the enemy Lord, the
    attacks missed through Blind at 30 each, what it cast on its own Lord and what that cost, and its aggressiveness,
    gvg.report's `lord_damage_equivalent`), `lords` (each Lord's damage, life steal, which is no Lord damage, healing),
    `events` ([second, the Lord's team, kind (d damage, l life steal, h heal, e effect), amount, Blind miss worth,
    effect cost, Entourage up, the source's team, the effect's name]), `deaths` (the pit NPCs: [second, the Lord's
    team, kind]), `entourage` ([the Lord's team, second, seconds]) and `health` (each Lord's health where it changes:
    [second, health, max]; gvg.report's own estimate). Fails where the scores cannot be rebuilt from the events (R-460)."""
    import datetime, re
    D = json.load(open(out)) if os.path.exists(out) else {"matches": {}}
    for f in files:
        rid = "-".join(re.search(r"reports_([0-9a-f]{8})_([0-9a-f]{4})_([0-9a-f]{4})_([0-9a-f]{4})_([0-9a-f]{12})_payload_summary", os.path.basename(f)).groups())
        txt = open(f, encoding="utf-8").read(); key = '{"summary.objectives.guild_lord_damage"'
        if key not in txt: sys.exit(f"lord-record: {f} holds no Lord damage record ({txt[:60]!r})")
        g = json.loads(txt[txt.index(key):])["summary.objectives.guild_lord_damage"]
        if not g: sys.exit(f"lord-record: {rid[:8]} has an empty Lord damage record")
        r1 = lambda v: round(v or 0, 1)
        ev = [[r1(e["match_time_ms"] / 1000), e["guild_lord_team_id"], LORD_KIND[e["kind"]], r1(e.get("amount_estimate")), r1(e.get("blind_miss_activity_equivalent")) if e["kind"] == "damage" else 0,
               r1(e.get("activity_equivalent")) if e["kind"] == "effect" else 0, int(bool(e.get("entourage_active"))), e.get("source_team_id"), e.get("effect_name") or ""] for e in g["events"]]
        ev.sort(key=lambda x: x[0])
        scores = {}
        for sc in g["team_scores"]:
            tm = sc["team_id"]
            if tm not in (1, 2): continue                                    # "map": what a hall's own objects did to a Lord (a trebuchet), which gvg.report credits to no team
            built = sum(x[3] + x[4] for x in ev if x[2] == "d" and x[1] == 3 - tm and x[7] == tm) - sum(x[5] for x in ev if x[2] == "e" and x[1] == tm and x[7] == tm)
            if abs(built - sc["lord_damage_equivalent"]) > 2: sys.exit(f"lord-record: {rid[:8]} team {tm}: the events come to {built:.0f}, gvg.report's own score is {sc['lord_damage_equivalent']:.0f}")
            scores[str(tm)] = {"damage": r1(sc["damage_to_enemy_lord"]), "blind": r1(sc["blind_miss_equivalent_to_enemy_lord"]), "own_effects": sc["own_lord_effect_events"], "penalty": r1(sc["own_lord_penalty_equivalent"]),
                               "aggressiveness": r1(sc["lord_damage_equivalent"])}
        health = {"1": [], "2": []}
        for h in g["health_samples"]["samples"]:
            L = health[str(h["guild_lord_team_id"])]; row = [h["match_time_ms"] // 1000, round(h["current_hp"]), round(h["max_hp"])]
            if not L or L[-1][1:] != row[1:]: L.append(row)
        D["matches"][rid] = {"scores": scores, "events": ev, "health": health,
                             "lords": {str(l["team_id"]): {"damage": r1(l["damage_taken"]), "life_steal": r1(l["life_steal_health_loss"]), "healing": r1(l["healing_received"]), "hits_under_entourage": l["entourage_damage_events"]} for l in g["guild_lords"]},
                             "deaths": [[r1(d["match_time_ms"] / 1000), d["guild_lord_team_id"], d["defender_kind"]] for d in g["defender_deaths"]["events"]],
                             "entourage": [[i["team_id"], r1(i["match_time_ms"] / 1000), r1(i["duration_ms"] / 1000)] for i in g["entourage_intervals"]],
                             "worth": {"blind_miss": g["constants"]["blind_miss_activity_equivalent"], "effect": g["constants"]["lord_effect_base_equivalent"], "effect_under_entourage": g["constants"]["lord_effect_entourage_equivalent"]}}
        print(f"{rid[:8]}: {len(ev)} events; aggressiveness " + ", ".join(f"team {k} {v['aggressiveness']:,.0f}" for k, v in scores.items()))
    D["about"] = "gvg.report's own Lord damage record (`summary.objectives.guild_lord_damage`) for single matches, kept small by tools/golden/review.py lord-record on the engine branch from files of the probe branch. A stand-in until the trim keeps this record for every match (R-632); the Lord push rows read it (review.py lord --gvg). Seconds are match time."
    D["generated"] = datetime.date.today().isoformat()
    json.dump(D, open(out, "w"), ensure_ascii=False, separators=(",", ":"))


def _lord_gvg(rec, tm, foe, t0, t1, tag, n):
    """gvg.report's own record of one push (R-632): team tm on foe's Lord from t0 to t1. The figures, and the lines the
    row says them in."""
    E = rec["events"]; inp = lambda x: t0 <= x[0] < t1 + 1
    # a hit counts for the team that dealt it, a cast against the team that cast it on its own Lord; what a hall's own objects did to a Lord (source "map") is nobody's
    dmg = lambda lord, f=inp: sum(x[3] for x in E if x[2] == "d" and x[1] == lord and x[7] == 3 - lord and f(x))
    steal = lambda lord: sum(x[3] for x in E if x[2] == "l" and x[1] == lord and x[7] == 3 - lord and inp(x))
    hits = [x for x in E if x[2] == "d" and x[1] == foe and x[7] == tm and inp(x) and x[3] > 0]; under = sum(1 for x in hits if x[6])
    blind = sum(x[4] for x in E if x[2] == "d" and x[1] == foe and x[7] == tm and inp(x))
    agg = lambda k, t: sum(x[3] + x[4] for x in E if x[2] == "d" and x[1] == 3 - k and x[7] == k and x[0] < t) - sum(x[5] for x in E if x[2] == "e" and x[1] == k and x[7] == k and x[0] < t)
    cast = {k: [x for x in E if x[2] == "e" and x[1] == k and x[7] == k and inp(x)] for k in (tm, foe)}
    def hp(lord, t):
        H = [h for h in rec["health"][str(lord)] if h[0] <= t]
        return H[-1][1:] if H else None
    a0, a1, fin = {k: agg(k, t0) for k in (tm, foe)}, {k: agg(k, t1 + 1) for k in (tm, foe)}, {k: rec["scores"][str(k)]["aggressiveness"] for k in (tm, foe)}
    us, them = tag[tm], tag[foe]; h0, h1 = hp(foe, t0), hp(foe, t1)
    lines = [f"Lord damage in this push by gvg.report's own record: {n(dmg(foe))} on {them}'s Lord" + (f" ({n(steal(foe))} more is life steal, which gvg.report does not count)" if steal(foe) >= 0.5 else "")
             + (f", {under} of its {len(hits)} hit{'s' if len(hits) != 1 else ''} with Entourage up" if hits else "") + (f", and {n(blind)} for attacks missed through Blind" if blind else "") + f"; {n(dmg(tm))} on {us}'s Lord meanwhile."]
    for k in (foe, tm):
        if cast[k]:
            ent = sum(1 for x in cast[k] if x[6]); cost = sum(x[5] for x in cast[k])
            lines.append(f"{tag[k]} cast {len(cast[k])} enchantment{'s' if len(cast[k]) != 1 else ''} or weapon spell{'s' if len(cast[k]) != 1 else ''} on its own Lord during it" + (f", {ent} with Entourage up" if ent else "") + f": {n(cost)} off its aggressiveness.")
    lines.append(f"Aggressiveness by gvg.report's count, {us} against {them}: {n(a0[tm])} against {n(a0[foe])} going in, {n(a1[tm])} against {n(a1[foe])} coming out; {n(fin[tm])} against {n(fin[foe])} when the match ends.")
    if h0 and h1: lines.append(f"{them}'s Lord by gvg.report's estimate: {n(h0[0])} of {n(h0[1])} health going in, {n(h1[0])} coming out.")
    return {"push": [round(dmg(foe)), round(dmg(tm))], "life_steal": [round(steal(foe)), round(steal(tm))], "hits": len(hits), "under_entourage": under, "blind": round(blind),
            "aggressiveness": {"in": [round(a0[tm]), round(a0[foe])], "out": [round(a1[tm]), round(a1[foe])], "end": [round(fin[tm]), round(fin[foe])]}, "own_lord_casts": [len(cast[foe]), len(cast[tm])],
            "their_lord_health": [h0, h1]}, lines


def gvg_total(m, lord_team):
    """gvg.report's own Lord damage total on a team's Lord, as the stored replay keeps it."""
    return next((l.get("taken") or 0 for l in m.o.get("lords", []) if l["team"] == lord_team), 0)


def lord_rows(out, picks, gvg=None):
    """Picked Lord pushes as the rows of the site's Lord push view (R-633): one row a push, told from the attacker's
    play with the defender's beside it. Lord damage (R-632): gvg.report's own figure is the one of record, and what is
    stored of it is each Lord's total for the match, so the row sets that total beside the engine's sum of the recorded
    hits, for the push and for the match; the two differ where gvg.report leaves hits out (life steal, on the one
    match probed). A pick is <report id or its start>:<m:ss>, the second the push begins."""
    sys.exit("lord: retired. The Lord push is read from the end record now (jobs.lord_plays from Moments.end_play, R-650 to R-654): there is no attacker's and defender's play of a push to write a row from. "
             "Rows of the play for 28:00 are written by tools/golden/endplay.py rows; the four rows this wrote stay on the page as he marked them.")
    import datetime, subprocess
    sys.path.insert(0, os.path.join(REPO, "tools", "replay_analysis"))
    import common, jobs, moments
    from replaylib import Match
    from state import GameState
    idx = common.replay_index(all_dates=True); n = lambda v: f"{int(round(v)):,}"
    rows = []
    G = json.load(open(gvg))["matches"] if gvg else {}
    for pick in picks:
        head, at = pick.split(":", 1); mm, ss = at.split(":"); want = int(mm) * 60 + int(ss)
        rid = next((r for r in idx if r.startswith(head)), None)
        if rid is None: sys.exit(f"lord: no stored replay starts with {head}")
        M = moments.Moments(GameState(Match.from_branch(rid))); m = M.m; e = idx[rid]
        P = [p for p in jobs.plays(M) if p["play"] == "lord"]
        att = [p for p in P if p["side"] == "attacker" and abs(p["t0"] - want) <= 2]
        if len(att) != 1: sys.exit(f"lord: {rid[:8]} has {len(att)} Lord pushes beginning at {at} (it reads them at " + ", ".join(cl(p["t0"]) for p in P if p["side"] == "attacker") + ")")      # R-460
        a = att[0]; d = next(p for p in P if p["side"] == "defender" and p["t0"] == a["t0"] and p["t1"] == a["t1"] and p["tm"] != a["tm"])
        tm, foe, b = a["tm"], d["tm"], a["beside"]; us, them = m.tag[tm], m.tag[foe]
        hits = {k: sum(v for _, _, v in M.lord_hits.get(k, ())) for k in (1, 2)}                 # the engine's sum of the recorded hits on each team's Lord, the whole match
        gvg = {l["team"]: l.get("taken") for l in m.o.get("lords", [])}                          # gvg.report's own total on each team's Lord
        unseen = set(m.o.get("integrity", {}).get("lord_damage_unobserved", []))                # attacking teams whose Lord damage was not observed
        if gvg.get(foe) is None or gvg.get(tm) is None: sys.exit(f"lord: {rid[:8]} holds no Lord damage total from gvg.report")
        won = next((m.tag[k] for k in (1, 2) if (m.o["meta"].get("result") or {}).get("winning_team_id") == k), None)
        reads = a["scenario"].replace(" 1 pit NPCs", " 1 pit NPC")
        lines = [f"Pushing ({us}): {', '.join(a['who']) or 'nobody counted'}. Defending ({them}): {', '.join(d['who']) or 'nobody counted'}.",
                 f"{them} defends with {b['defenders']}" + (f", {b['defenders_at_the_end']} by the end" if b["defenders_at_the_end"] != b["defenders"] else "") + f" ({b['defender_monks']} monk{'s' if b['defender_monks'] != 1 else ''}). "
                 f"Deaths during it: {us} {b['deaths'][0]}, {them} {b['deaths'][1]}." + (f" {them}'s Guild Lord is killed in it." if b["lord_killed_in_it"] else ""),
                 f"The match is decided by {b['match_decided_by']}" + (f"; {won} wins." if won else ".")]
        dmg = {"push": [b["lord_damage"], b["own_lord_damage_meanwhile"]], "match_gvg": [gvg[foe], gvg[tm]], "match_hits": [round(hits[foe]), round(hits[tm])], "lords": [them, us],
               "unobserved": [3 - foe in unseen, 3 - tm in unseen]}
        said = (f"Lord damage. In this push, by the engine's sum of the recorded hits: {n(dmg['push'][0])} on {them}'s Lord, {n(dmg['push'][1])} on {us}'s meanwhile. "
                f"Whole match, gvg.report's own total: {n(dmg['match_gvg'][0])} on {them}'s Lord, {n(dmg['match_gvg'][1])} on {us}'s (the engine's summed hits: {n(dmg['match_hits'][0])} and {n(dmg['match_hits'][1])}).")
        gl = []
        if gvg:
            if rid not in G: sys.exit(f"lord: {gvg} holds no gvg.report record for {rid[:8]} (review.py lord-record)")      # R-460
            dmg["gvg"], gl = _lord_gvg(G[rid], tm, foe, a["t0"], a["t1"], m.tag, n)
            if abs(G[rid]["lords"][str(foe)]["damage"] - gvg_total(m, foe)) > 2: sys.exit(f"lord: {rid[:8]}: the record's damage on {them}'s Lord is not the stored replay's total")      # the same record, read twice (R-460)
        call = lambda p: {"team": p["team"], "side": p["side"], "job": p["job"], "met": bool(p["met"]), "tests": [[bool(v), k] for k, v in p["tests"].items()]}
        rows.append({"id": f"s:{rid[:8]}-lord-{tm}-{a['t0']}", "play": a["id"], "rid": rid, "teams": e["teams"], "map": e["map"], "date": str(e["date"])[:10], "length_s": int(M.T), "t0": a["t0"], "t1": a["t1"],
                     "reads": reads, "lines": lines, "damage": dmg, "damage_said": said, "gvg_lines": gl, "calls": [call(a), call(d)],
                     "text": " | ".join([reads] + lines + gl + [said])})
        print(f"{' v '.join(e['teams'])} {cl(a['t0'])}-{cl(a['t1'])}: {reads}\n    {said}" + "".join("\n    " + x for x in gl))
    commit = subprocess.run(["git", "-C", REPO, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    json.dump({"about": "The rows of Model > Game review > Lord push (R-633): Lord pushes picked from late games for his grade and mark, written by tools/golden/review.py lord on the engine branch. Lord damage (R-632): gvg.report's own figure is the one of record; what is stored of it is each Lord's total for the match (`damage.match_gvg`, their Lord then the pushing team's own), set beside the engine's sum of the recorded hits for the push (`damage.push`) and for the match (`damage.match_hits`). His marks are in lord_row_marks.json, never here.",
               "generated": datetime.date.today().isoformat(), "engine": commit, "rows": rows}, open(out, "w"), ensure_ascii=False, indent=1)


def compare(rid, rows_file, marks_file, shown_file, others):
    """One marked game, several engines side by side (the before-and-after test): each engine's calls for the game are
    matched to the calls he was shown (same play, team, side, call, sizes and numbers, starting within 6 s) and take his
    verdict on them; a call he was never shown is counted apart, since nobody has judged it. `shown_file` is the plays
    file of the engine whose rows he marked; `others` are name=plays-file pairs. The test leans toward the engine he
    marked for the calls he called right, and against it for the wrong ones, because only its calls were judged."""
    import re
    R, Mk = json.load(open(rows_file)), json.load(open(marks_file))
    g = next(g for g in R["games"] if g["rid"].startswith(rid)); mk = Mk["games"][g["rid"]]["marks"]
    num = lambda p: (re.search(r"\((\d+ v \d+)", p["scenario"]) or [None, None])[1] if p["play"] == "numbers" else None
    sig = lambda p: (p["play"], p["team"], p.get("side"), p.get("call") or p.get("answer") or p.get("ours"), p.get("size"), p.get("defenders"), num(p))
    load = lambda f: [p for p in json.load(open(f))["plays"] if p["rid"] == g["rid"]]
    shown, verdict = load(shown_file), {}
    for s_ in g["situations"]:
        sm = mk.get(s_["id"], {}).get("mark")
        for c in s_["calls"]:
            cm = mk.get(c["id"], {}).get("mark")
            verdict[c["id"]] = sm if sm in ("repeat", "unclear") else "unmarked" if not sm else "wrong" if "wrong" in (sm, cm) else "partly" if "partly" in (sm, cm) else "right" if cm == "right" else "unmarked"
    right = [i for i, v in verdict.items() if v == "right"]
    print(f"{' v '.join(g['teams'])}: he was shown {len(verdict)} calls: " + ", ".join(f"{v} {k}" for k, v in collections.Counter(verdict.values()).most_common()))
    for name, f in others:
        res, hit = collections.Counter(), set()
        for p in load(f):
            m = [q for q in shown if q["id"] in verdict and sig(q) == sig(p) and abs(q["t0"] - p["t0"]) <= 6]
            if not m: res["never shown to him"] += 1; continue
            q = min(m, key=lambda q: abs(q["t0"] - p["t0"])); hit.add(q["id"])
            res[verdict[q["id"]] if verdict[q["id"]] != "right" or bool(q["met"]) == bool(p["met"]) else "right reading, another result"] += 1
        print(f"  {name}: {sum(res.values())} calls: " + ", ".join(f"{v} {k}" for k, v in res.most_common()) + f"; says {sum(1 for i in right if i in hit)} of his {len(right)} right calls")


def file_marks(rid, rows_file, marks_file, set_id, key=KEY):
    """His marks on one game of the Game review page into the review key (the same session, his words as he wrote them):
    one row a situation with his mark and words and the text he saw, its calls under `calls` with theirs, and one
    `missed` row for his notes on the game. Checks are not written here: they are Claude's reading of his words, added
    by hand to each row afterwards. A game filed before keeps the checks and answers already on its rows."""
    R, Mk, K = json.load(open(rows_file)), json.load(open(marks_file)), json.load(open(key))
    g = next(g for g in R["games"] if g["rid"].startswith(rid)); e = Mk["games"][g["rid"]]; mk = e["marks"]
    if g.get("scheme") == 2:                                    # graded his new way (R-492)
        file_graded(g, e, set_id, K)
        open(key, "w", encoding="utf-8").write(json.dumps(K, ensure_ascii=False, indent=1) + "\n"); return
    hall = g["map"].replace("Isle of ", "").replace(" Isle", ""); match = f"{' v '.join(g['teams'])}, {hall}"; pre = f"{set_id}-{g['rid'][:4]}-"
    old = {r["id"]: r for r in K["rows"] if r["id"].startswith(pre)}; new = []
    for s_ in g["situations"]:
        v = mk.get(s_["id"], {}); i = pre + str(s_["n"])
        row = {"id": i, "set": set_id, "row": s_["n"], "rid": g["rid"], "match": match, "window": [s_["t0"], s_["t1"]], "type": s_["kind"], "call": "", "shown": v.get("text") or s_["reads"], "mark": v.get("mark") or "not marked"}
        if v.get("why"): row["said"] = v["why"]
        row["calls"] = []
        for c in s_["calls"]:
            cv = mk.get(c["id"], {}); d = {"play": c["id"], "shown": cv.get("text", ""), "mark": cv.get("mark") or "not marked"}
            if cv.get("why"): d["said"] = cv["why"]
            row["calls"].append(d)
        row["checks"] = old.get(i, {}).get("checks", [])
        if row["mark"] == "unclear": row["tier"] = "borderline"      # R-490: no clear decision; never a row to build from
        for k_ in old.get(i, {}):
            if k_.startswith("answered") or k_ in ("tier", "tier_why", "retired_checks"): row[k_] = old[i][k_]
        new.append(row)
    i = pre + "missed"
    new.append({"id": i, "set": set_id, "row": 0, "rid": g["rid"], "match": match, "window": [0, 0], "type": "missed", "call": "", "shown": "(his notes on the game: what the engine did not read, and his questions)", "mark": "missed", "said": e.get("notes") or "", "checks": old.get(i, {}).get("checks", [])})
    K["rows"] = [r for r in K["rows"] if not r["id"].startswith(pre)] + new
    open(key, "w", encoding="utf-8").write(json.dumps(K, ensure_ascii=False, indent=1) + "\n")
    c = collections.Counter(r["mark"] for r in new if r["type"] != "missed"); j = c["right"] + c["partly"] + c["wrong"]
    print(f"{match} (engine {e.get('engine')}): situations right {c['right']}, partly {c['partly']}, wrong {c['wrong']} of {j} judged ({100 * c['right'] // max(j, 1)}%, R-475); no clear decision {c['unclear']}, repeat {c['repeat']}, not marked {c['not marked']}")
    by = collections.defaultdict(collections.Counter)
    for r in new:
        if r["type"] != "missed": by[r["type"]][r["mark"]] += 1
    print("  by kind (right of judged): " + "; ".join(f"{k} {v['right']}/{v['right'] + v['partly'] + v['wrong']}" for k, v in sorted(by.items())))
    cc = collections.Counter(d["mark"] for r in new if r["mark"] == "right" for d in r["calls"])
    print(f"  calls where the situation was right: right {cc['right']} of {sum(cc.values())}")


GRADES = ("classic", "visible", "weak", "none", "repeat")
SEC = lambda t: (lambda m: int(m[0]) * 60 + int(m[1]) if len(m) == 2 and all(x.strip().isdigit() for x in m) else None)(str(t).split(":"))


def file_graded(g, e, set_id, K):
    """His marks on one game graded the new way (R-492 to R-497) into the review key: one row a situation with the engine's
    confidence as he saw it, his grade (classic, visible, weak, none = no decision, repeat), whether the engine read it
    correct, partly or incorrect, what he ticked as off, his words, and the calls under it; one row for each decision he
    added as missed; one for his notes. Checks written here are the plain ones (`auto`): a Classic row read Correct must
    go on being read (firm: it binds, R-494); a row he graded No decision should stop being read, and a moment the engine
    told as context that he graded a decision should be read (both open: reported, built from by R-495). What a Partly
    or an Incorrect means is Claude's reading of his words and ticks, written by hand afterwards and kept on refiling."""
    mk = e["marks"]
    hall = g["map"].replace("Isle of ", "").replace(" Isle", ""); match = f"{' v '.join(g['teams'])}, {hall}"; pre = f"{set_id}-{g['rid'][:4]}-"
    old = {r["id"]: r for r in K["rows"] if r["id"].startswith(pre)}; new = []
    for s_ in g["situations"]:
        v = mk.get(s_["id"], {}); i = pre + str(s_["n"]); band = s_["confidence"]["band"]
        grade = v.get("grade") or ("none" if band == "none" else "not marked")       # a context row he left alone: he agrees there was nothing to decide
        row = {"id": i, "set": set_id, "scheme": 2, "row": s_["n"], "rid": g["rid"], "match": match, "window": [s_["t0"], s_["t1"]], "type": s_["kind"], "call": "", "shown": v.get("text") or s_["reads"],
               "band": band, "grade": grade, "mark": v.get("mark") or ("" if grade in ("none", "repeat", "not marked") or band == "none" else "not marked")}
        if v.get("off"): row["off"] = v["off"]
        if v.get("reason"): row["reason"] = v["reason"]        # why it is Weak or No decision, or not Classic (his ticks: brief, small, nofight, unclear)
        if v.get("why"): row["said"] = v["why"]
        row["calls"] = []
        for c in s_["calls"]:
            cv = mk.get(c["id"], {}); d = {"play": c["id"], "shown": cv.get("text", ""), "mark": cv.get("mark") or "not marked"}
            if cv.get("why"): d["said"] = cv["why"]
            row["calls"].append(d)
        sel = [{"play": p["play"], "team": p["team"], "start": [p["t0"] - 6, p["t0"] + 6]} for p in s_.get("plays", [])]
        auto = []
        if band != "none" and grade == "classic" and row["mark"] == "correct": auto = [{"has": x, "want": {"clear": None}, "auto": True} for x in sel]
        elif band != "none" and grade == "none": auto = [{"none": dict(x, want={"clear": None}), "open": True, "auto": True, "why": f"{match} {cl(s_['t0'])}: he graded it No decision" + (f": {v['why']}" if v.get("why") else "")} for x in sel]
        elif band == "none" and grade in ("classic", "visible", "weak"): auto = [{"has": x, "want": {"clear": None}, "open": True, "auto": True, "why": f"{match} {cl(s_['t0'])}: told as context; he graded it a {grade} decision" + (f": {v['why']}" if v.get("why") else "")} for x in sel[:1]]
        gone = [c.get("has") or c.get("none") for c in old.get(i, {}).get("retired_checks", []) if c.get("auto")]      # a plain check retired at his word (R-565: the play it asked for is no longer told) is not written again on refiling
        auto = [c for c in auto if (c.get("has") or c.get("none")) not in gone]
        row["checks"] = auto + [c for c in old.get(i, {}).get("checks", []) if not c.get("auto")]
        for k_ in old.get(i, {}):
            if k_.startswith("answered") or k_ in ("retired_checks", "later"): row[k_] = old[i][k_]      # `later`: a mark he withdrew or confirmed afterwards, in his words
        new.append(row)
    for n, x in enumerate(e.get("missed") or [], 1):
        i = pre + f"missed-{n}"; t = SEC(x.get("t", ""))
        new.append({**{k_: v_ for k_, v_ in old.get(i, {}).items() if k_.startswith("answered") or k_ in ("retired_checks", "later")},
                    **{"id": i, "set": set_id, "scheme": 2, "row": 0, "rid": g["rid"], "match": match, "window": [t if t is not None else 0, (t if t is not None else 0) + 30], "type": x.get("kind") or "missed", "call": "",
                    "shown": "(a decision the engine did not read, added by him)", "band": "not read", "grade": x.get("grade") or "classic", "mark": "missed", "at": x.get("t", ""), "said": x.get("why", ""), "checks": [c for c in old.get(i, {}).get("checks", []) if not c.get("auto")]}})
    i = pre + "notes"
    new.append({"id": i, "set": set_id, "scheme": 2, "row": 0, "rid": g["rid"], "match": match, "window": [0, 0], "type": "notes", "call": "", "shown": "(his notes on the game)", "band": "", "grade": "", "mark": "notes", "said": e.get("notes") or "", "checks": old.get(i, {}).get("checks", [])})
    K["rows"] = [r for r in K["rows"] if not r["id"].startswith(pre)] + new
    S = [r for r in new if r["mark"] not in ("missed", "notes")]
    print(f"{match} (engine {e.get('engine')}): {len(S)} situations; his grade against the engine's confidence:")
    print("   his grade      " + "".join(f"{b:>8}" for b in ("high", "medium", "low", "none")) + "   read correct / partly / incorrect")
    for gr in GRADES + ("not marked",):
        R = [r for r in S if r["grade"] == gr]
        if not R: continue
        c = collections.Counter(r["mark"] for r in R)
        print(f"   {({'none': 'no decision'}.get(gr, gr)):14} " + "".join(f"{sum(1 for r in R if r['band'] == b):8}" for b in ("high", "medium", "low", "none")) + (f"   {c['correct']} / {c['partly']} / {c['incorrect']}" if gr in ("classic", "visible", "weak") else ""))
    why = collections.Counter((r["grade"], x) for r in S for x in r.get("reason", []))
    if why: print("   his reasons (ticks), by grade: " + "; ".join(f"{({'none': 'no decision'}.get(gr, gr))}: " + ", ".join(f"{REASONS[x]} {why[(gr, x)]}" for x in REASONS if why[(gr, x)]) for gr in ("visible", "weak", "none") if any(why[(gr, x)] for x in REASONS)))
    M = [r for r in new if r["mark"] == "missed"]
    print(f"   decisions he added as missed: {len(M)}" + ("".join(f"\n      {r['at']} {r['type']} ({r['grade']}): {r.get('said', '')}" for r in M)))
    first = [r for r in new if r["grade"] == "classic" and r["mark"] in ("partly", "incorrect", "missed")] + [r for r in S if r["band"] == "none" and r["grade"] == "classic"]
    later = [r for r in first if r.get("later")]; first = [r for r in first if not r.get("later")]      # a mark he withdrew, or a reading he confirmed afterwards, is nothing to fix
    if later: print(f"   answered by him afterwards (the engine's reading stands, or the check on the row says what holds): {len(later)}" + "".join(f"\n      {cl(r['window'][0])} {r['type']} ({r['later'].get('at', '')}): {r['later'].get('said', '')}" for r in later))
    print(f"   to fix first (R-494: a Classic decision not read as he reads it): {len(first)}" + "".join(f"\n      {cl(r['window'][0])} {r['type']} [{r['mark']}{', off: ' + ', '.join(r['off']) if r.get('off') else ''}]: {r.get('said', '')}" for r in first))
    cc = collections.Counter(d["mark"] for r in S if r["grade"] in ("classic", "visible") and r["mark"] in ("correct", "partly") for d in r["calls"])
    print(f"   calls under a Classic or Visible situation read correct or partly: correct {cc['correct']}, partly {cc['partly']}, incorrect {cc['incorrect']} of {sum(cc.values())}")
    by = collections.defaultdict(collections.Counter)
    for r in S: by[r["type"]][(r["grade"], r["mark"])] += 1
    print("   by kind (classic and visible read correct, of classic and visible): " + "; ".join(f"{k} {sum(n for (gr, m), n in v.items() if gr in ('classic', 'visible') and m == 'correct')}/{sum(n for (gr, m), n in v.items() if gr in ('classic', 'visible'))}" for k, v in sorted(by.items())))


NUMBERS = ("FIGHT_LINK", "JOIN_S", "FIGHT_HOLD_S", "FIGHT_ACT", "FIGHT_HOLD", "FIGHT_CLOSE", "FOUGHT", "DOUBLE_NEXT_S")


def numbers(steps=(0.5, 0.75, 1.25, 2.0), names=NUMBERS, jobs=1, key=KEY, work="/tmp/numbers"):
    """The numbers test (R-470): each draft number of the fight reading tried at these shares of its value, one at a time,
    over the development set, and scored against every row he has marked. For each value: the marked rows that then
    fail, and the open checks that then hold. It shows where a number sits (a wide stretch where nothing changes, or an
    edge where a small step breaks rows); it is not a way to pick a value (R-465, R-470)."""
    import concurrent.futures, subprocess
    sys.path.insert(0, os.path.join(REPO, "tools", "replay_analysis")); import common
    os.makedirs(work, exist_ok=True); K = json.load(open(key))

    def read(path):
        by = collections.defaultdict(list); D = json.load(open(path)); X = D.get("flag_cost", {})
        for p in D["plays"]: by[p["rid"]].append(p)
        bad, held = [], []
        for r in K["rows"]:
            if not r.get("checks") or r["rid"] not in by: continue
            if r.get("tier") != "borderline" and any(not check(by[r["rid"]], c, X.get(r["rid"])) for c in r["checks"] if not c.get("open")): bad.append(r["id"])
            held += [r["id"] for c in r["checks"] if c.get("open") and check(by[r["rid"]], c, X.get(r["rid"]))]
        return bad, held

    def run(name, v):
        out = os.path.join(work, f"{name}_{v}.json"); env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        if name: env["GVG_TRY"] = f"{name}={v}"
        r = subprocess.run([sys.executable, "moments.py", "all", out, "--dev"], cwd=os.path.join(REPO, "tools", "replay_analysis"), env=env, capture_output=True, text=True)
        if not os.path.exists(out): return name, v, None, (r.stdout + r.stderr)[-300:]
        res = read(out); os.remove(out); return name, v, res, ""

    todo = [("", 0)]
    for n in names:
        base = getattr(common, n)
        for k in steps:
            v = base * k; v = int(round(v)) if isinstance(base, int) else round(v, 3)
            if v != base and (n, v) not in todo: todo.append((n, v))
    got = {}
    with concurrent.futures.ThreadPoolExecutor(jobs) as ex:
        for n, v, res, err in ex.map(lambda t: run(*t), todo):
            got[(n, v)] = res; print(f"  ran {n or 'as it is'} {v if n else ''}" + (f" FAILED: {err}" if res is None else ""), file=sys.stderr, flush=True)
    b0, h0 = got[("", 0)]
    print(f"As it is: {len(b0)} marked rows fail {b0 or ''}; {len(h0)} open checks hold")
    for n in names:
        print(f"{n} = {getattr(common, n)}")
        for (m, v), res in got.items():
            if m != n: continue
            if res is None: print(f"   {v}: the run failed"); continue
            bad, held = res; new_bad = [x for x in bad if x not in b0]; new_held = [x for x in held if x not in h0]; lost = [x for x in h0 if x not in held]
            print(f"   {v}: {len(new_bad)} marked rows fail" + (f" ({', '.join(new_bad)})" if new_bad else "") + (f"; open checks that then hold: {', '.join(new_held)}" if new_held else "") + (f"; open checks that no longer hold: {', '.join(lost)}" if lost else ""))


def execution_rows(path, out, picks):
    """The rows of the site's Model > Game review > Execution view (stage X4 and X5; R-713 to R-715), for the games picked: every death of a player, told once,
    under the situation it fell in (the shortest that holds it; the others are named on its row), with the checked chances his team missed, each with what was there and
    the replay time, none ranked. Beside each situation, as context and never a fault, how many of each side's spikes killed and its damage. He marks each death
    Correct, Partly or Incorrect and says what the engine does not read at all. Written to main's data/model/execution_rows.json; his marks are saved by the page
    to execution_row_marks.json."""
    import datetime, subprocess
    import plays_store                                       # tools/golden/plays_store.py, beside this file
    sys.path.insert(0, os.path.join(REPO, "tools", "replay_analysis"))
    import execution as EX
    import moments
    from replaylib import Match
    from state import GameState
    from scoreboard import Scoreboard
    D = plays_store.load(path); games = []                    # the store beside the plays file, else a plain load (tools/golden/plays_store.py)
    for pre in picks:
        rid = next((r for r in D["matches"] if r.startswith(pre)), None)
        if rid is None: sys.exit(f"execution: {pre} is not in {path}")
        m, fc = D["matches"][rid], D["flag_cost"][rid]
        if "deaths" not in fc: sys.exit(f"execution: the plays file carries no deaths record for {rid[:8]}: run moments.py all again on this engine (R-460)")
        DT, X = fc["deaths"], fc["execution"]
        # a situation's damage is read from the replay over the situation's own seconds, every player of a team on every player of the other: a play's record
        # holds what the players of that play did (a flag play's are its runners: Men v Crew's opening said "Men 82, Crew 17" of two of Men and one of Crew,
        # where over the whole field Crew did the more; the readability test of 2026-11-29)
        st_ = GameState(Match.from_branch(rid)); EXM = EX.Exec(moments.Moments(st_, Scoreboard(st_)), rid)
        tm_of = {tag: tm for tm, tag in EXM.m.tag.items()}
        def field_dmg(name, t0, t1):
            tm = tm_of.get(name)
            if tm is None: sys.exit(f"execution: {name} is not a team of {rid[:8]} (R-460)")
            v = EXM.side(st_.players[tm], st_.players[3 - tm], t0, max(t1, t0 + 1))
            return None if v is None else v.get("dmg")
        P = [p for p in D["plays"] if p["rid"] == rid]
        S, home, others = [], {}, collections.defaultdict(list)
        for n, g in enumerate(situations(P), 1):
            inside = sorted({i for p in g for sd in ("own", "their") for i in (X.get(p["id"]) or {}).get("deaths", {}).get(sd, [])})
            S.append((n, g, _reads(g), inside, g[0]["t0"], max(p["t1"] for p in g)))
        for n, g, reads, inside, t0, t1 in sorted(S, key=lambda s_: (s_[5] - s_[4], s_[0])):      # a death is told once, under the shortest situation that holds it: the closest account of what was going on
            for i in inside:
                if i in home: others[i].append(f"{cl(t0)} to {cl(t1)}: {reads[:90]}{'...' if len(reads) > 90 else ''}")
                else: home[i] = n
        groups = []
        for n, g, reads, inside, t0, t1 in S:
            mine = [i for i in inside if home[i] == n]
            if not mine: continue
            p0 = next((p for p in g if not p.get("change")), g[0])
            ctx = []
            for name in (p0["team"], next(t for t in m["teams"] if t != p0["team"])):
                # both teams over the situation's own seconds, the whole field: the spikes from the attempts record (the first play's own share,
                # `spike_kill_share`, the players of that play in its seconds, could say "0% of its spikes" over a row whose deaths were three spikes that
                # killed: Men v Crew 2:04; the readability test of 2026-11-28), the damage from the replay (`field_dmg`)
                sp = [a_ for a_ in fc.get("attempts") or () if a_["team"] == name and t0 <= a_["t"] <= t1]
                # the kills are counted by the death: two spikes on one player who then dies are one kill (Men v Crew 1:57 and 2:04 on the Ranger, both
                # `killed`, gave "4 of its 15 spikes" over a row with three deaths)
                kills = {(a_["id"], min((d_["t"] for d_ in DT if d_["id"] == a_["id"] and d_["t"] >= a_["t"]), default=a_["t"])) for a_ in sp if a_.get("killed")}
                dm = field_dmg(name, t0, t1)
                ctx.append(f"{name} " + ("made no spike" if not sp else f"killed {len(kills) or 'nobody'} with its {len(sp)} spike{'s' if len(sp) != 1 else ''}")
                           + ("" if dm is None else f" and did {dm:.0f} damage per living player of its own, per 10 s"))
            groups.append({"n": n, "t0": t0, "t1": t1, "reads": reads, "context": "; ".join(ctx), "deaths": mine})
        for i, d in enumerate(DT):                              # a death no situation holds is told on its own: nothing is dropped
            if i not in home: groups.append({"n": None, "t0": int(d["t"]), "t1": int(d["t"]), "reads": "Outside any situation the engine reads.", "context": "", "deaths": [i]})
        groups.sort(key=lambda g: (min(DT[i]["t"] for i in g["deaths"]), g["t0"]))
        for g in groups:
            g["deaths"] = [{"id": f"x:{DT[i]['t']}:{DT[i]['team']}:{DT[i]['who']}", "t": DT[i]["t"], "first": DT[i]["first"], "team": DT[i]["team"], "who": DT[i]["who"], "spike": DT[i]["spike"],
                            "lines": EX.death_lines(DT[i], fc.get("triggers")), "also": others.get(i, []), "text": EX.say_death(DT[i], fc.get("triggers"))} for i in g["deaths"]]
            # `faults` is the number of the death's fault lines, every one the row shows (R-883: a missed or late chance, Deep Wound left, the shield set, a
            # trigger fault, positioning, a cast into a ready interrupt: `execution.fault_lines`), the count the head names and the match report gives
            for x_ in g["deaths"]: x_["faults"] = len(EX.fault_lines(x_["lines"]))
        games.append({"rid": rid, "teams": m["teams"], "map": m["map"], "date": m["date"], "deaths": len(DT), "with_faults": sum(1 for g in groups for x_ in g["deaths"] if x_["faults"]), "groups": groups})
    commit = subprocess.run(["git", "-C", REPO, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    json.dump({"about": "The rows of Model > Game review > Execution (R-713 to R-715, R-805 to R-827): every death of a player in the games picked, in the wording of the match report: what killed him, what applied at the spike (no shield, Shadow Shroud, a monk stopped), his own play (Trigger Fault, Positioning, Context), then each chance his team missed (Deep Wound left on him, a prot, a heal, an interrupt on a spike skill on a spike of 400 or more) with what it would have done and whether it would have saved him if begun by when, and what was done for him, one line a player; none priced or ranked. A death's `faults` is the number of its fault lines, every one the row shows (Missed ..., Late ..., Shield set, Trigger Fault, Positioning, Cast into a ready interrupt: R-883), the kinds its first line names after 'Missed:'; `with_faults` is the deaths with one or more. On a death's lines the dying team's own players are said by role alone (Prot, 7 Monk, 8 Monk and the like are players, never skills), the other team's with their team. A role is the player's profession or build in a word (Air Ele an air elementalist, AoB Derv an Avatar of Balthazar dervish, Mes/A the mesmer who runs flags), with a number where two of a team share it (Air Ele 2 is the second of them in party order); a monk is said by his party slot (Prot is the monk in slot 6, then 7 Monk and 8 Monk; a monk in any other slot is Monk 5 and the like), with (WoC) where his bar holds Word of Censure. 'sufficient energy (56)' or '(between 30 and 51)' is the least and most energy the player can have had, by gvg.report's energy model; the Sum starts at the second it gives, his last health reading before the first hit; Deep Wound is counted in what landed because it takes its share of his health (a fifth of his maximum, 100 at most) as it lands and gives it back as it ends (his word, R-885); the parts of a Sum are taken in the order they landed (his health never under nought, a heal filling him no further than his maximum), and where they do not come to his health at the end the Sum says what the replay did not record, so that the line adds up: health at the start + healed + health not recorded - landed - damage not recorded = his health at the end (nought on a death). The last damage of a death is counted whole in what landed, so where every part is in the record the parts come to less than nought by what that damage did beyond his health, and the Sum says it ('the last damage went 15 past nought (overkill)'): that figure is what a prot or a heal had to make up to save him, and each 'would have saved' or 'not enough' is counted against it. Where a Sum names parts the replay did not record there is no overkill to count against, and it says instead where the parts in the record leave him: under nought by so much, which a save had to make up; or at or above nought (what killed him is not all in the record), where a save is counted if it leaves him with more at the end; either way it has to keep him above nought from the second it lands. The head's damage is of its own seconds, from the first hit of the spike or burst (with no spike, from the second the head names) to the death; the Sum starts a second or two earlier, at his last health reading, so it can hold more than the head. Whether a prot or a heal would have saved him is not told where the replay's record of the death is too far out, and the line says which way: it did not record that much of the damage he took (the Sum says it too), or by its record he was at nought before the second he died, so it missed health he still had (the Sum then says its parts reach nought early, or names the health it did not record, and the line names it too). 'Attempted, failed' is a prot or a heal begun on him that did not finish, said by its skill: the replay's record of such a cast does not name who began it. 'Success' is what was done for him, with what each cast did: a prot said as 'blocking nothing' or 'stopping nothing' landed and had nothing to stop. A player brought back by a resurrection skill is not said on these rows: a count of players in a situation's words can rise for that reason. A situation's `context` is each team over that situation's own seconds, the whole field: the kills its spikes made (two spikes on one death are one kill) and the damage its players did on the other team's, per living player of its own, per 10 s. A death is put under a situation by its second, whether or not the player took part in that situation's play (a monk who dies in the main fight while a split is out is listed under the split). Situations' seconds can overlap and a death is shown under one of them only (the others are in its `also`), so a situation's kills can be more than the deaths shown under it. Written by tools/golden/review.py execution on the engine branch. His marks are in execution_row_marks.json, never here.",
               "generated": datetime.date.today().isoformat(), "engine": commit, "kinds": list(EX.FAULT_KINDS), "games": games}, open(out, "w"), ensure_ascii=False, indent=1)
    print("; ".join(f"{' v '.join(g['teams'])}: {g['deaths']} deaths, {g['with_faults']} with a fault, under {len(g['groups'])} situations" for g in games))


def rows(key=KEY):
    for r in json.load(open(key))["rows"]:
        print(f"{r['id']:8} {r['mark']:12} {r['type']:34} {r['match']} {cl(r['window'][0])}-{cl(r['window'][1])} | {len(r.get('checks', []))} checks" + (" | " + r["note"] if r.get("note") else ""))


if __name__ == "__main__":
    a = sys.argv[1:]
    key = a[a.index("--key") + 1] if "--key" in a else KEY
    if a and a[0] == "score": sys.exit(1 if score(a[1], key, a[a.index("--owed") + 1] if "--owed" in a else OWED) else 0)
    elif a and a[0] == "rows": rows(key)
    elif a and a[0] == "file": file_marks(a[1], a[2], a[3], a[a.index("--set") + 1], key)
    elif a and a[0] == "numbers": numbers(tuple(float(x) for x in a[a.index("--steps") + 1].split(",")) if "--steps" in a else (0.5, 0.75, 1.25, 2.0), tuple(a[a.index("--names") + 1].split(",")) if "--names" in a else NUMBERS, key=key)
    elif a and a[0] == "game": game(a[1], a[2])
    elif a and a[0] == "compare": compare(a[1], a[2], a[3], a[4], [x.split("=", 1) for x in a[5:]])
    elif a and a[0] == "export": export(a[1], a[2], int(a[a.index("--part") + 1]), a[a.index("--set") + 1] if "--set" in a else "f1", a[a.index("--label") + 1] if "--label" in a else None, a[a.index("--drop") + 1].split(",") if "--drop" in a else (), a[a.index("--confidence") + 1] if "--confidence" in a else None)
    elif a and a[0] == "lord": lord_rows(a[1], [x for i, x in enumerate(a[2:]) if x != "--gvg" and a[2:][i - 1] != "--gvg"], a[a.index("--gvg") + 1] if "--gvg" in a else None)
    elif a and a[0] == "lord-record": lord_record(a[1], a[2:])
    elif a and a[0] == "execution": execution_rows(a[1], a[2], [x for x in a[3:] if not x.startswith("--") and x != key])
    else: print(__doc__)
