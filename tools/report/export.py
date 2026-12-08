"""The match report's exporter (docs: the Docs spec "GvG Info: match report spec"; docs/OPUS.md "Scheduled").

Reads a full run's output and writes one compact file per counted match for the site's match report (#/report/<id>),
plus an index. It changes nothing the engine reads, and it lives outside tools/replay_analysis/ on purpose: a file there
is part of the measurement cache key.

  python3 tools/report/export.py <engine worktree> <plays file> <winchance file> <out dir> [<report id prefix> ...] [--series <file>] [--prices stand-in]

<engine worktree>  a checkout of the engine at the commit the run was made at (its modules are imported, never changed); from round 1 it
                   must hold cases.accounts (the accounts of a split, a push on a flagger and the opening, told as cards on the page)
<plays file>       the output of `moments.py all` at that commit (its flag_cost record holds each match's deaths)
<winchance file>   the output of `cases.py winchance` at that commit (the win chance at 0:00 and after each death)
<out dir>          the reports branch's working tree: <out dir>/<report id>.json and <out dir>/index.json
--series <file>    the win model's held-out series the run was priced with (the default price, R-981, as the rest of the engine): a Train batch's
                   artifact `series`, kept on the branch `winmodel-series` as winmodel_series_run<run id>.json.gz (LATEST names the newest). Without it,
                   GVG_WINMODEL_SERIES or /tmp/winmodel_series.json.gz; none at hand stops the run (R-460).
--prices stand-in  price by the stand-in instead (R-904, kept for comparison; `cases.use_stand_in()`). `--prices model` is the default, said aloud.
                   An engine from before R-981 (no `cases.use_stand_in`) priced by the stand-in unless told otherwise, and still does.

The text the engine writes (card sentences, death lines, situation readings) is kept word for word; numbers are kept
as numbers. Every chance is given as the first team's (the first team of data/recent.json), so the page draws one line.
A card or death the exporter cannot read stops it with the match and the card named (R-460: fail loudly, never blank).
Run with PYTHONDONTWRITEBYTECODE=1 so the engine checkout is left as it was.
"""
import collections, datetime, gzip, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(os.path.dirname(HERE))           # this checkout (main): recent.json, the replays ref
FORMAT = "gvginfo.report.v1"


def main(engine, plays, wc_path, out, only=(), prices="model", series=None):
    sys.path[:0] = [os.path.join(engine, "tools", "replay_analysis"), os.path.join(engine, "tools", "golden")]
    import cases as CS, execution as EX, review as RV, replaylib as RL
    if prices == "model": CS.use_model_prices(series)       # the win model's price, the engine's default (R-981; a missing series file stops the run, R-460)
    elif hasattr(CS, "use_stand_in"): CS.use_stand_in()   # asked for by name; an engine from before R-981 has no switch and prices by the stand-in anyway
    global VERDICT
    VERDICT = CS.VERDICT_WORDS
    eng = subprocess.check_output(["git", "-C", engine, "rev-parse", "--short", "HEAD"], text=True).strip()
    WC = json.load(open(wc_path))["matches"]
    recent = {m["id"]: m for m in json.load(open(os.path.join(SITE, "data", "recent.json")))["matches"]}

    print("reading the plays file and the similar cases (cases.py build)...", flush=True)
    D, M, B, P, C, skipped, S = CS.build(plays)
    K, _ = CS.choose_k(S)
    if not hasattr(CS, "accounts"): raise SystemExit("the engine checkout has no cases.accounts: use an engine at round 1 or later (round1-sentences 678eff1 on); R-460")
    print("the accounts of the splits, pushes on a flagger and openings (cases.py accounts)...", flush=True)
    ACC, _ = CS.accounts(D, M, B)
    rids = sorted(r for r in M if not only or r.startswith(tuple(only)))
    # each decision's sentence (R-990, amending R-954; cases.usual_lines, round2-sentences 4c6a52d9 on): the team report shows them behind a switch.
    # An engine without it gives None: the page then says the report holds no sentences.
    USUAL = None
    if hasattr(CS, "usual_lines"):
        print("each decision's sentence (cases.py usual_lines)...", flush=True)
        USUAL = CS.usual_lines(CS.example_build(plays), None, set(rids))
    cards = collections.defaultdict(list)                  # rid -> the flag cards, as the site's flag_cards.json holds them
    RUN = CS.runners(C, M)                                 # a late runner named from the other team's card, as the site's cards (bundle-4 fd84362)
    for name, s in S.items():
        if " after their runner set off" not in name and " after our cap" not in name: continue
        for i, c in enumerate(s.C):
            if c["rid"] not in M or (only and not c["rid"].startswith(tuple(only))): continue
            _, rec = CS.card(s, i, K, M, B, RUN, D)
            cards[c["rid"]].append((c["clock"]["anchor"], rec["read"], rec, c))
    FC = D["flag_cost"]
    PL = collections.defaultdict(list)
    for p in D["plays"]: PL[p["rid"]].append(p)
    del D, P, C, S, B
    reads0 = CS.READS[0]

    cat = subprocess.Popen(["git", "-C", SITE, "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    def blob(path):
        cat.stdin.write(f"origin/replays:{path}\n".encode()); cat.stdin.flush()
        head = cat.stdout.readline().split()
        if head[-1] == b"missing": raise SystemExit(f"replay file {path} is missing: fetch the replays branch (HANDOFF 'Running it')")
        data = cat.stdout.read(int(head[2])); cat.stdout.read(1)
        return json.loads(gzip.decompress(data))
    idx = json.loads(subprocess.check_output(["git", "-C", SITE, "show", "origin/replays:index.json"]))["matches"]

    index, sizes = {}, []
    for n, rid in enumerate(rids, 1):
        if rid not in recent:                                # no row on the site to open it from: said, not written
            NOT_LISTED.append(rid[:8]); continue
        if rid not in WC: raise SystemExit(f"{rid}: no win chance in {wc_path} (run cases.py winchance on the same plays file)")
        ex = dict(FC.get(rid) or {}); ex["plays"] = PL.get(rid, [])
        rp = blob(idx[rid]["file"])
        rec = one(rid, recent[rid], WC[rid], cards.get(rid, []), ex, rp, EX, RV, RL, reads0, ACC.get(rid, []))
        rec["usual"] = None if USUAL is None else [{k: x[k] for k in USUAL_KEEP} for x in USUAL.get(rid, [])]
        rec.update({"format": FORMAT, "engine": eng, "prices": prices, "written": datetime.date.today().isoformat()})
        path = os.path.join(out, rid + ".json")
        os.makedirs(out, exist_ok=True)
        txt = json.dumps(rec, ensure_ascii=False, separators=(",", ":"))
        open(path, "w").write(txt); sizes.append(len(txt))
        index[rid] = {"date": rec["date"], "teams": [t["tag"] for t in rec["teams"]], "moments": len(rec["moments"]), "accounts": len(rec["accounts"]), "deaths": len(rec["deaths"])}
        if n % 50 == 0: print(f"  {n} of {len(rids)}", flush=True)
    cat.stdin.close(); cat.wait()
    ix = os.path.join(out, "index.json")
    if only and os.path.exists(ix):                          # a partial export keeps the other matches' entries
        old = json.load(open(ix)).get("matches", {}); old.update(index); index = old
    json.dump({"format": FORMAT, "engine": eng, "prices": prices, "written": datetime.date.today().isoformat(), "about": "The match report's per-match files (tools/report/export.py on main), one a counted match, "
               "made from a full run of the engine at the commit named. Read by the site's Match report page; nothing of a report is saved.", "matches": dict(sorted(index.items()))},
              open(ix, "w"), ensure_ascii=False, indent=0)
    if NOT_LISTED: print(f"{len(NOT_LISTED)} counted matches not in data/recent.json, not written: " + ", ".join(NOT_LISTED))
    if UNTOLD: print(f"{len(UNTOLD)} split or push lines with no account, kept as one line under Other moments: " + "; ".join(UNTOLD[:20]))
    if UNPLACED: print(f"{len(UNPLACED)} deaths not placed on the hall (the replay names no player for them): " + "; ".join(UNPLACED[:20]))
    sizes.sort()
    print(f"{len(rids) - len(NOT_LISTED)} matches written to {out} at engine {eng}; file size median {sizes[len(sizes) // 2] // 1024} KB, largest {sizes[-1] // 1024} KB, all {sum(sizes) // 1024 // 1024} MB")


USUAL_KEEP = ("id", "kind", "scenario", "t", "team", "call", "his_time", "read_s", "line")   # a decision's sentence: the facts it is written from stay in cases.py


def clock(s): return f"{int(s) // 60}:{int(s) % 60:02d}"


def one(rid, m, wc, cards, ex, rp, EX, RV, RL, reads0, acc=()):
    A, B = m["teams"][0]["tag"], m["teams"][1]["tag"]
    flip = lambda tag, v: v if tag == A else (None if v is None else round(100 - v, 1))
    side = {t["tag"]: t["side"] for t in rp["meta"]["teams"]}
    winner = next((t["tag"] for t in m["teams"] if t["won"]), None)
    # how it ended, from the replay itself: the losing team's Guild Lord recorded dying is a Lord kill, else it went to 28:00 on Lord damage (not from the
    # length: 32882ec3's Lord dies at 27:53, a replay that runs past 28:00)
    lose = next((t["tag"] for t in m["teams"] if not t["won"]), None) if winner else None
    lords = {i for i, x in enumerate(rp["agents"]) if x.get("npc") == "guild_lord" and lose and x["team"] == {t["tag"]: t["id"] for t in rp["meta"]["teams"]}[lose]}
    if winner and len(lords) != 1: raise SystemExit(f"{rid[:8]}: {len(lords)} Guild Lords of {lose} in the replay (R-460)")
    ending = "by Lord kill" if any(e[1] == "dt" and e[2] in lords for e in rp["ev"]) else "on Lord damage"
    ag, tr = rp["agents"], rp["tracks"]
    tm_of = {A: 1, B: 2}

    def pos(a, t10):
        k = tr.get(str(a))
        if not k: return None
        i = max((j for j, x in enumerate(k["t"]) if x <= t10), default=0)
        return [k["x"][i], k["y"][i]]

    def hp_at(a, t10):
        k = tr[str(a)]; i = min(range(len(k["t"])), key=lambda j: abs(k["t"][j] - t10))
        return k["hp"][i] if abs(k["t"][i] - t10) <= 20 else None

    def centre(tag, t):                                     # the deciding team's players at that second: where the call was made
        ps = [pos(i, t * 10) for i, x in enumerate(ag) if x.get("player") and x["team"] == tm_of[tag] and str(i) in tr]
        ps = [p for p in ps if p]
        if not ps: return None
        xs, ys = sorted(p[0] for p in ps), sorted(p[1] for p in ps)
        return [xs[len(xs) // 2], ys[len(ys) // 2]]

    # the engine's role names by agent (replaylib.Match, the names every engine line uses)
    MR = RL.Match(rp)
    role_agent = {(ag[a]["team"], w): a for a, w in MR.roles.items()}

    # deaths: the engine's death record and its lines, word for word; the place from the replay; the change in win chance from cases.py winchance
    priced = [list(x) for x in wc.get("deaths") or []]
    trig = ex.get("triggers")
    deaths = []
    for d in ex.get("deaths") or []:
        lines = EX.death_lines(d, trig)
        try: kinds = [kind(l) for l in lines[1:]]
        except ValueError as e: raise SystemExit(f"{rid[:8]} {clock(d['t'])} {d['team']}'s {d['who']}: {e} (R-460)")
        head = lines[0]
        hit = min((x for x in rp["deaths"] if ag[x["who"]]["team"] == d["tm"]), key=lambda x: abs(x["t"] - d["t"] * 10), default=None)
        a_ = role_agent.get((d["tm"], d["who"]))
        if a_ is not None and (hit is None or hit["who"] != a_ or abs(hit["t"] - d["t"] * 10) > 20):      # the engine's own player for that role, at the second it gives
            hit = next((x for x in rp["deaths"] if x["who"] == a_ and abs(x["t"] - d["t"] * 10) <= 20), {"who": a_, "t": round(d["t"] * 10)})
        if hit is None or abs(hit["t"] - d["t"] * 10) > 20:      # not in the trim's death list: the player whose health track reaches 0 then
            dead = [a for a, x in enumerate(ag) if x.get("player") and x["team"] == d["tm"] and str(a) in tr and hp_at(a, d["t"] * 10) == 0]
            hit = {"who": dead[0], "t": round(d["t"] * 10)} if len(dead) == 1 else None
            if hit is None: UNPLACED.append(f"{rid[:8]} {clock(d['t'])} {d['team']}'s {d['who']}")
        w = next((x for x in priced if abs(x[0] - d["t"]) < 0.6 and x[1] == d["team"] and x[2] == d["who"]), None)
        if w is not None: priced.remove(w)
        # winchance gives each death's chance as the dying team's (w[1]); the page wants the first team's
        before = None if w is None else flip(w[1], w[3]); after = None if w is None else flip(w[1], w[4])
        deaths.append({"t": d["t"], "team": d["team"], "who": d["who"], "name": hit and ag[hit["who"]].get("n"), "spike": d["spike"], "first": d["first"], "dur": round(d["t"] - d["first"], 1),
                       "dmg": d.get("dmg"), "missed": missed_of(lines[1:], kinds), "faults": None, "pact": (d.get("pact") or {}).get("by"),
                       "head": head, "lines": [[k, l] for k, l in zip(kinds, lines[1:])], "at": hit and pos(hit["who"], hit["t"]),
                       "chance": None if before is None or after is None else [before, after, round(after - before, 1)]})
    deaths.sort(key=lambda d: d["t"])
    for d in deaths: d["faults"] = sum(1 for k, _ in d["lines"] if k == "miss")     # the fault lines the report shows, not the record's own list
    # a pact kill (a player resurrected by Death Pact Signet dies, and the caster with him): one event on the page, told on the death that caused it; the pact
    # death keeps its own entry, marked `with`, for the counts. Their change in win chance: where both carry the same reading (the win chance read after the
    # second at which both are dead, as the series shows it) it is that one reading, not the two added; only two readings that differ are added
    for i, d in enumerate(deaths):
        if not d["pact"]: continue
        j = next((j for j, e in enumerate(deaths) if j != i and e["team"] == d["team"] and e["who"] == d["pact"] and abs(e["t"] - d["t"]) < 0.6), None)
        if j is None: raise SystemExit(f"{rid[:8]} {clock(d['t'])} {d['team']}'s {d['who']}: a pact kill whose {d['pact']} is not among the deaths (R-460)")
        d["with"] = j; deaths[j].setdefault("pact_deaths", []).append(i)
        if d["chance"] and deaths[j]["chance"]:
            if d["chance"] == deaths[j]["chance"]: deaths[j]["chance_all"] = list(deaths[j]["chance"]); continue
            b, a = deaths[j]["chance"][0], deaths[j]["chance"][1] + d["chance"][2]
            deaths[j]["chance_all"] = [b, round(a, 1), round(a - b, 1)]

    # the flag decisions: the engine's card sentences (cases.py card), laid out by line as the site's flag_cards.json holds them
    first = {}
    for t, R_, rec, c in sorted(cards, key=lambda x: (x[0], x[1])):
        if R_ == reads0:
            head, spot, answer, followed, similar = rec["lines"]
            first[rec["id"]] = {"rec": rec, "c": c, "head": head.split("  ", 1)[-1], "spot": spot, "answer": answer, "followed": followed, "similar": similar, "second": None}
        elif rec["id"] in first: first[rec["id"]]["second"] = rec["lines"][0]; first[rec["id"]]["rec2"] = rec
    P = ex.get("plays") or []
    others = []
    for g in RV.situations([p for p in P if not ((p["play"] == "flag" and p.get("run_id")) or p["play"] == "opening")]):
        others.append({"kind": g[0]["play"], "t": g[0]["t0"], "t1": max(p["t1"] for p in g), "reads": RV._reads(g), "ids": {p["id"] for p in g}})
    # the accounts (cases.accounts, round 1): a split and its answer, a push on a flagger and the opening, each told once as a card; the one-line
    # situation an account tells is taken out of Other moments, so nothing is told twice (his word, 2026-11-30). A line no account tells stays.
    accounts = [account(a, A, B, deaths, centre, MR, rp, tm_of) for a in acc]
    told = {a["id"] for a in acc}
    def covered(o):
        if o["ids"] & told: return True
        # a split's later stretches are situations of their own: an account tells them all, to its end (its t1). The splitting team is the line's first
        # word ("Men's split by the back door"); a push team with its defence team at home (R-487) is no split and has no account, so its line stays
        fam = ("split",) if o["kind"] == "split" else ("push flagger",) if o["kind"] in ("push flagger", "flagger pushed") else ()
        if not fam or (o["kind"] == "split" and "'s push team" in o["reads"].split(":")[0]): return False
        return any(a["kind"] in fam and a["t"] - 5 <= o["t1"] and o["t"] <= a["t1"] + 5 and (o["kind"] != "split" or o["reads"].startswith(f"{a['by']}'s ")) for a in acc)
    for o in others:
        if o["kind"] in ("split", "push flagger", "flagger pushed") and not covered(o): UNTOLD.append(f"{rid[:8]} {clock(o['t'])} {o['kind']}")
    others = [o for o in others if not (o["kind"] in ("split", "push flagger", "flagger pushed") and covered(o))]
    for o in others: del o["ids"]
    def why_up(t):                                          # why one side is up in the main fight: the numbers situation that holds that second, in its own words
        s_ = next((o for o in others if o["kind"] == "numbers" and o["t"] - 5 <= t <= o["t1"] + 5), None)
        x_ = s_ and re.search(r"\), (from [^;|]+?);", s_["reads"])
        return x_[1] if x_ else None
    moments = []
    for cid, f in first.items():
        try: moments.append(flag_moment(f, A, B, m, deaths, centre, why_up))
        except Exception as e: raise SystemExit(f"{rid[:8]} card {cid} at {clock(f['rec']['t'])}: the card's sentences could not be read ({type(e).__name__}: {e}); R-460")
    moments.sort(key=lambda x: x["t"])
    used = {i for mo in moments for i in mo["deaths"]}
    # morale at the start and the end of a card's window (his point 6, 2 December): the replay's own record ("mo" events, each player's net max health),
    # a team's players summed, as the engine's state.py reads it; checked equal to every flag card's start value on round 1's five reports (80 of 80)
    mo_ev = collections.defaultdict(list)
    for e in rp["ev"]:
        if e[1] == "mo" and e[5] is not None: mo_ev[e[2]].append((e[0] / 10, e[5]))
    def morale_at(tag, t):
        return sum(next((n for tt, n in reversed(mo_ev.get(i, [])) if tt <= t), 0) for i, x in enumerate(ag) if x.get("player") and x["team"] == tm_of[tag])
    for mo in moments:
        mo["morale_end"] = {g: morale_at(g, mo["t"] + 180) for g in (A, B)}
        if any(mo["morale"][g] != morale_at(g, mo["t"]) for g in (A, B)): raise SystemExit(f"{rid[:8]} {clock(mo['t'])}: the card's morale is not the replay's record (R-460)")
    for a in accounts:
        a["morale"] = [{g: morale_at(g, a["t"]) for g in (A, B)}, {g: morale_at(g, a["t1"] if a["kind"] == "opening" else a["t"] + 180) for g in (A, B)}]

    # the other families' situations are in `others`, in the engine's own reading (tools/golden/review.py: the Game review's rows)
    op = next((p for p in P if p["play"] == "opening"), None)
    if op and not any(a["kind"] == "opening" for a in acc):      # the opening runs to the last of both teams' first flags, as the Game review's row does (review.py flag_rows, R-520): Men v Crew 3:13, not Men's own 1:47
        o_ = [p for p in P if p.get("opening")]
        o_ = [p for p in o_ if p["play"] == "opening" or p.get("job") != "Get the first flag in"] or o_
        op_t1 = max([p["t1"] for p in o_] + [op["t1"]])
        others.insert(0, {"kind": "opening", "t": op["t0"], "t1": op_t1, "reads": op["scenario"]})

    series = [[t, flip(wc["team"], v)] for t, v in wc.get("series") or []]
    return {"rid": rid, "map": m["map"], "map_id": rp["meta"].get("map_id"), "occ": m.get("occ"), "date": m["date"], "dur": m["dur"],
            "result": f"{winner} won {ending}" if winner else "No result recorded",
            "teams": [{"tag": t["tag"], "guild": t["guild"], "won": t["won"], "deaths": sum(1 for d in deaths if d["team"] == t["tag"]), "side": side.get(t["tag"]),
                       "players": [{"pos": p["pos"], "name": p["n"], "build": own_build(p), "p": p["p"], "s": p["s"], "bar": p["bar"],
                                    "deaths": sum(1 for d in deaths if d["team"] == t["tag"] and d["name"] == p["n"])}
                                   for p in sorted(t["players"], key=lambda p: p["pos"])]} for t in m["teams"]],
            "start_chance": flip(wc["team"], wc.get("start")), "series": series, "moments": moments, "deaths": deaths,
            "lone_deaths": [i for i in range(len(deaths)) if i not in used], "accounts": accounts, "other_moments": others,
            "cycles": cycles(MR, m["dur"], A, B, tm_of), "execution": round2(ex.get("flag_saves"), rid)}


# ---- round 2: the team report's two-minute tallies and its execution entries (his word 2026-12-01: the layout, Execution and Figures in full)
CYCLE_S = 120                                            # the base res comes every two minutes of match clock: the team report's cycles
NPC_KINDS = ("bodyguard", "knight", "archer")            # the pit and the Bodyguard; the Lord is counted as damage, not as a kill


def cycles(MR, dur, A, B, tm_of):
    """Each two-minute cycle's tally, each team: seconds its flag stood on the stand (from the captures: the stand stays a team's until the other
    team caps), players of the other team killed, the other team's NPCs killed, damage on the other team's Lord (the replay's own damage events: left
    blank for the whole match when the replay holds none on either Lord, as integrity.py leaves unobserved Lord damage). The monks' energy and the
    28:00 score are left blank until the exporter reads the extras file and the engine's score (said on the page as "not in this match's record")."""
    o, team = MR.o, MR.team
    caps = sorted((t / 10, team(a)) for t, typ, a in o.get("flags", []) if typ == "flagstand_captured" and team(a))
    owner = lambda t: next((tm for ct, tm in reversed(caps) if ct <= t), None)
    pdeaths = [(r[0] / 10, team(r[2])) for r in o["ev"] if r[1] == "dt" and r[2] in MR.PL]
    ndeaths, seen = [], set()
    for r in o["ev"]:
        if r[1] == "dt" and isinstance(r[2], int) and r[2] < len(MR.A) and MR.A[r[2]].get("npc") in NPC_KINDS and r[2] not in seen:
            seen.add(r[2]); ndeaths.append((r[0] / 10, team(r[2])))
    lords = {i: team(i) for i, x in enumerate(MR.A) if x.get("npc") == "guild_lord"}
    lhits = [(r[0] / 10, team(r[2]), r[5] or 0) for r in o["ev"] if r[1] == "dm" and r[3] in lords and r[2] in MR.PL and team(r[2]) != lords[r[3]]]
    out = []
    for f in range(0, int(dur) + (1 if dur % CYCLE_S else 0), CYCLE_S):
        if f >= dur: break
        to = min(f + CYCLE_S, dur)
        last = to >= dur
        inside = lambda t: f <= t < to or (last and t == to)
        tally = {}
        for tag in (A, B):
            tm = tm_of[tag]
            tally[tag] = {"flag_s": sum(1 for s in range(int(f), int(to)) if owner(s + 0.5) == tm),
                          "kills": sum(1 for t, x in pdeaths if x != tm and inside(t)),
                          "npcs": sum(1 for t, x in ndeaths if x != tm and inside(t)),
                          "lord": round(sum(n for t, x, n in lhits if x == tm and inside(t))) if lhits else None,
                          "monk_energy": None, "aggr": None}
        out.append({"from": f, "to": to, "res": None if last else to, "tally": tally})
    return out


R2_KEEP = ("t", "team", "who", "side", "kind", "what", "skill", "of", "by", "self", "cost_s", "s", "wait_s", "slower_pct", "late", "removed", "ran_out",
           "archer", "instant", "out_of_reach", "dmg", "skills", "tried", "died")


def round2(rows, rid):
    """Round 2's execution entries (`execution.flag_saves`, R-910, R-922, R-941, R-942): one entry for each flag run and each team, the runner's team's
    faults, good play, counts and what applied ("context"), the other team's good play on that run in an entry of its own (shown in its column). The
    rows keep the engine's fields; the words are the Sentences lane's (cases.py) once written, the page lays the fields out until then. An engine
    without the record (round 1) gives None: the page then says round 2's entries are not in this report."""
    if rows is None: return None
    runs = collections.OrderedDict()
    for r in rows:
        if r["side"] not in ("fault", "good", "count", "context", "their good"):
            raise SystemExit(f"{rid[:8]} {clock(r['t'])}: a flag-save row of side {r['side']!r} the report does not know (R-460)")
        mine = r["side"] != "their good"
        tag = r["team"] if mine else r["foe"]
        key = (r["team"], r["id"], tuple(r["run"]), mine)
        e = runs.setdefault(key, {"part": "execution", "kind": "flag run" if mine else "flag run (their side)", "team": tag, "runner_team": r["team"],
                                  "runner": r["who"], "run": r["id"], "t": r["run"][0], "t1": r["run"][1], "rows": []})
        e["rows"].append({k: r[k] for k in R2_KEEP if k in r and r[k] not in (None, [], "")} | ({"chances": [{k: c.get(k) for k in ("by", "skills", "at", "after_s")}
                                                                                                         for c in r["chances"]]} if r.get("chances") else {}))
    out = list(runs.values())
    for e in out:
        e["rows"].sort(key=lambda x: x["t"])
        e["id"] = f"e-{int(e['t'])}-{e['team']}-{e['runner_team']}-{e['run']}"     # the marking id of an execution entry (report-marks.js)
    return sorted(out, key=lambda e: (e["t"], e["team"]))


UNTOLD = []                                              # split and push situations no account tells (kept under Other moments; said at the end)
NOT_LISTED = []                                          # counted matches with no record in data/recent.json (no Recent matches row, so no button)
UNPLACED = []                                            # deaths the replay's lists cannot place (said at the end; the death itself is kept)
# Every line execution.death_lines writes after its head, by how it begins: a fault of the dying team's, a good play of its own, or what applied. A line
# that begins any other way stops the export with the line named (R-460): add it here when execution.py gains one, never let it pass as "info".
KINDS = {"miss": ("Missed Deep Wound:", "Missed Prot:", "Missed Heal:", "Missed Interrupt:", "Late ", "Trigger Fault:", "Shield set:",
                  "Cast into a ready interrupt", "Positioning:"),
         "ok": ("Success", "No fault"),
         "info": ("Attempted, failed:", "Sum:", "The sum cannot be set out", "His health is not in the replay", "Context:", "Hurt before the burst:", "His death took the", "Enchantment Prevention:", "Disables:",
                  "Enemy good play:", "Stripped:", "Deep Wound removal")}
VERDICT = {}                                             # cases.VERDICT_WORDS, the cards' words for a verdict (set in main)
# the fault lines, by how they begin, and the word the death's summary line gives each (every fault the breakdown shows is named there)
MISSED_WORDS = (("Missed Deep Wound:", "Deep Wound removal"), ("Missed Prot:", "prots"), ("Late Prot", "prots"), ("Missed Heal:", "heals"), ("Late Heal", "heals"),
                ("Missed Interrupt:", "interrupts"), ("Shield set:", "shield set"), ("Trigger Fault:", "trigger fault"), ("Positioning:", "positioning"),
                ("Cast into a ready interrupt", "cast into an interrupt"))
ABBR = {"Warrior": "W", "Ranger": "R", "Monk": "Mo", "Necromancer": "N", "Mesmer": "Me", "Elementalist": "E", "Assassin": "A",
        "Ritualist": "Rt", "Paragon": "P", "Dervish": "D"}
def own_build(p):
    """The site's build label is the build family's ("Blessed Light Mo/A"); the professions at its end are put to the player's own, as the record
    has them (a Mo/W playing the family's bar is "Blessed Light Mo/W"). No label: none, as before."""
    b = p.get("build")
    if not b: return b
    own = f"{ABBR.get(p.get('p'), p.get('p') or '?')}/{ABBR.get(p.get('s'), p.get('s') or '?')}" if p.get("s") else ABBR.get(p.get("p"), p.get("p"))
    return re.sub(r" [A-Z][a-z]?(/[A-Z][a-z]?)?$", " " + own, b) if re.search(r" [A-Z][a-z]?(/[A-Z][a-z]?)?$", b) else b

def missed_of(lines, kinds):
    out = []
    for l, k in zip(lines, kinds):
        if k != "miss": continue
        w = next((w for b, w in MISSED_WORDS if l.startswith(b)), None)
        if w is None: raise SystemExit(f"a fault line with no word for the summary (tools/report/export.py MISSED_WORDS): {l[:90]!r} (R-460)")
        if w not in out: out.append(w)
    return out
def kind(l):
    k = next((k for k, W in KINDS.items() if l.startswith(W)), None)
    if k is None: raise ValueError(f"a death line the report has no kind for (tools/report/export.py KINDS): {l[:90]!r}")
    return k


def morale(txt, tag):
    x = re.search(rf"{re.escape(tag)} (no death penalty or boost|[-+]\d+)", txt)
    return 0 if not x or x[1].startswith("no") else int(x[1])


def account(a, A, B, deaths, centre, MR, rp, tm_of):
    """One account (cases.accounts) as the page lays it out: its sentences word for word, by name and in order; the chance of winning of the team it
    is told for (`team`) before and after, and the first team's beside it for the chart; the facts of its kind the card's header names; the deaths
    inside its window (180 s from the telling, the opening to its end); where it was on the hall. Nothing is reworded here."""
    us = a["team"]; them = B if us == A else A
    ch, mv = a["chance"], a["moved"]
    H = "180" if a["kind"] != "opening" else max(ch["after"], key=int, default=None)
    fa = lambda v: None if v is None else round(v if us == A else 100 - v, 1)
    after = ch["after"].get(H) if H else None
    swing = None if after is None else round(after - ch["before"], 1)
    t0 = a["t"]; t1 = a["t1"] if a["kind"] == "opening" else t0 + 180
    out = {"id": a["id"], "kind": a["kind"], "t": t0, "t1": a["t1"], "team": us, "foe": them, "by": a.get("by"),
           "lines": [[k, v] for k, v in a["lines"].items() if v],
           "chance": {"before": ch["before"], "at_0": ch["at_0"], "pre": ch["pre"], "after": ch["after"], "read": H},
           "swing": swing, "a_before": fa(ch["before"]), "a_after": fa(after),
           "moved": {k: {"points": v["points"], "ended": v["ended"], "quiet": v["quiet"], "still": v["still"]} for k, v in mv.items()},
           "deaths": [i for i, d in enumerate(deaths) if t0 <= d["t"] <= t1], "at": None}
    if a["kind"] == "split":
        sim = a["similar"]
        out.update(size=a["size"], players=a["players"], defenders=a["defenders"], lasted=a["lasted"], held=a["held"],
                   answer={k: v[1] for k, v in a["answer"].items()}, took=a["took"], split_deaths=a["split_deaths"], defender_deaths=a["defender_deaths"],
                   reading=bool(sim["compared"] and not sim["unusual"]), verdict=VERDICT.get(sim["verdict"], sim["verdict"]) if sim["compared"] and not sim["unusual"] and sim["verdict"] else None,
                   tested=a["tested"])
        out["at"] = where(MR, rp, tm_of[a["by"]], a["players"], t0 + 20) or centre(a["by"], t0)
    elif a["kind"] == "push flagger":
        out.update(pushers=a["pushers"], flagger=a["flagger"], helped=a["helped"], stopped=a["stopped"], flag_in=a["flag_in"], carrier_died=a["carrier_died"], lasted=a["lasted"])
        out["at"] = where(MR, rp, tm_of[us], a["pushers"], t0) or centre(us, t0)
    else:
        out.update(matchup=a.get("matchup"), meet=a.get("meet"))
    return out


def where(MR, rp, tm, names, t):
    """The middle of the named players (the engine's role names) at second t, from the replay's tracks: where a split or a push was on the hall."""
    ps = []
    for a, w in MR.roles.items():
        if w in names and rp["agents"][a]["team"] == tm:
            k = rp["tracks"].get(str(a))
            if not k: continue
            i = max((j for j, x in enumerate(k["t"]) if x <= t * 10), default=0)
            ps.append((k["x"][i], k["y"][i]))
    if not ps: return None
    xs, ys = sorted(p[0] for p in ps), sorted(p[1] for p in ps)
    return [xs[len(xs) // 2], ys[len(ys) // 2]]


def flag_moment(f, A, B, m, deaths, centre, why_up):
    """One flag card as the page lays it out (the layout agreed on the prototype, 27 November). The card's own lines are
    kept as written; the numbers are taken from the engine's case record where it holds them, else from the line."""
    rec, c = f["rec"], f["c"]
    us = rec["team"]; them = B if us == A else A
    x = c["x"]; more = c["more"]
    p0 = 100 * c["p0"]; p1 = p0 + c["v"]["180"]
    sp, hd, fo = f["spot"].removeprefix("The spot: "), f["head"], f["followed"]
    ev, stand = (hd.split(". ", 1) + [""])[:2]
    places = re.search(r"main fight [^;]+; (\S+)'s main team ([^,]+), (\S+)'s ([^;]+);", sp)
    up = f"{us} up by {x[2] - x[3]:.0f}" if x[2] > x[3] else f"{them} up by {x[3] - x[2]:.0f}" if x[3] > x[2] else "even"
    if up != "even" and why_up(rec["t"]): up += " " + why_up(rec["t"])
    lead0 = float(x[0])
    # the figures of what followed from the case itself (its hard results at 180 s), never parsed back out of the sentence; the sentence's flag lines are kept
    h = c["hard"]["180"]
    bits = re.search(r"180 s on: (.*?); flag lead", fo)[1].split("; ")
    t0 = rec["t"]; t1 = t0 + 180
    inside = [i for i, d in enumerate(deaths) if t0 <= d["t"] <= t1]
    sim = f["similar"]
    alts = [(o[1].strip(), o[2], int(o[3])) for o in re.finditer(r"(?:: |; )([^:;]+?) ([-+][\d.]+) \((\d+) cases\)", sim)]
    reading = bool(rec.get("compared") and not rec.get("unusual"))
    if reading and len(alts) < 2: raise ValueError(f"the card has a reading but {len(alts)} answers were read from its similar-spots line: {sim[:120]!r}")
    vh = re.search(r"cases\): (no clear difference \([^)]*\)|the data favours .*? win points \([^)]*\))", sim)
    ah = re.match(r"Similar spots, ([^:]+):", sim)
    # whose next flag is already up the field when the 180 s are over: the engine's own reading (jobs.py `flags_up_after`, Moments.flag_up), own and theirs;
    # None when the match is over by then (nothing said)
    if "up_after" not in c: raise ValueError("the case holds no `up_after` (run the plays file at bundle-4 7d91def or later)")
    ua = c["up_after"] or {}
    up_after = [t_ for t_ in (A, B) if ua.get("own" if t_ == us else "theirs")]
    fa = lambda v: v if us == A else 100 - v
    return {"t": t0, "id": rec["id"], "team": us, "foe": them, "scenario": "run again, or not" if "Run again" in hd else "answer to a run",
            "event": ev.strip().rstrip(".") + ".", "stand": stand.strip(),
            "flags": f"{us} ahead by {lead0:.1f} flags" if lead0 >= 0.35 else f"{them} ahead by {-lead0:.1f} flags" if lead0 <= -0.35 else "Flags level",
            "fight": f"{us} {x[2]:.0f} v {them} {x[3]:.0f}", "fight_up": up,
            "places": [f"{places[1]}'s main team {places[2]}", f"{places[3]}'s main team {places[4]}"] if places else [],
            "morale": {us: x[4], them: x[5]}, "base_res": None if more[0] is None else round(more[0]),
            "decision": f["answer"].removeprefix("The answer: "), "result": bits, "lead0": lead0,
            "lead_change": None if h["lead_change"] is None else round(float(h["lead_change"]), 2), "up_after": up_after, "over_by_then": c["up_after"] is None,
            "alts": alts, "alt_verdict": vh[1] if vh else "", "alt_head": ah[1] if ah else "", "second": f["second"],
            "deaths_n": [us, int(h["deaths"][0]), them, int(h["deaths"][1])], "boosts_n": [us, int(h["boosts"][0]), them, int(h["boosts"][1])],
            "chance": [round(p0), round(p1), round(c["v"]["180"], 1)], "a_before": round(fa(p0), 1), "a_after": round(fa(p1), 1), "swing": round(c["v"]["180"], 1),
            "verdict": VERDICT.get(rec["verdict"], rec["verdict"]) if reading else None, "verdict_second": VERDICT.get(f["rec2"]["verdict"], f["rec2"]["verdict"]) if f.get("rec2") and f["rec2"].get("compared") and not f["rec2"].get("unusual") else None,
            "began": (lambda g: g and int(g[1]))(re.search(r"\((\d+)% at 0:00\)", f["spot"])), "no_second": rec.get("no_second"),
            "reading": reading, "deaths": inside, "at": centre(us, t0),
            "lines": [f["head"], f["spot"], f["answer"], f["followed"], f["similar"]]}


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 4: sys.exit(__doc__)
    pr, se = "model", None
    if "--series" in a: i = a.index("--series"); se = a[i + 1]; del a[i:i + 2]
    if "--prices" in a:
        i = a.index("--prices"); pr = a[i + 1] if len(a) > i + 1 else ""; del a[i:i + 2]
        if pr not in ("model", "stand-in"): sys.exit("--prices takes `model` or `stand-in`")
    main(a[0], a[1], a[2], a[3], a[4:], pr, se)
