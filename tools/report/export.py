"""The match report's exporter (docs: the Docs spec "GvG Info: match report spec"; docs/OPUS.md "Scheduled").

Reads a full run's output and writes one compact file per counted match for the site's match report (#/report/<id>),
plus an index. It changes nothing the engine reads, and it lives outside tools/replay_analysis/ on purpose: a file there
is part of the measurement cache key.

  python3 tools/report/export.py <engine worktree> <plays file> <winchance file> <out dir> [<report id prefix> ...]

<engine worktree>  a checkout of bundle-4 at the commit the run was made at (its modules are imported, never changed)
<plays file>       the output of `moments.py all` at that commit (its flag_cost record holds each match's deaths)
<winchance file>   the output of `cases.py winchance` at that commit (the win chance at 0:00 and after each death)
<out dir>          the reports branch's working tree: <out dir>/<report id>.json and <out dir>/index.json

The text the engine writes (card sentences, death lines, situation readings) is kept word for word; numbers are kept
as numbers. Every chance is given as the first team's (the first team of data/recent.json), so the page draws one line.
A card or death the exporter cannot read stops it with the match and the card named (R-460: fail loudly, never blank).
Run with PYTHONDONTWRITEBYTECODE=1 so the engine checkout is left as it was.
"""
import collections, datetime, gzip, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(os.path.dirname(HERE))           # this checkout (main): recent.json, the replays ref
FORMAT = "gvginfo.report.v1"


def main(engine, plays, wc_path, out, only=()):
    sys.path[:0] = [os.path.join(engine, "tools", "replay_analysis"), os.path.join(engine, "tools", "golden")]
    import cases as CS, execution as EX, review as RV, replaylib as RL
    eng = subprocess.check_output(["git", "-C", engine, "rev-parse", "--short", "HEAD"], text=True).strip()
    WC = json.load(open(wc_path))["matches"]
    recent = {m["id"]: m for m in json.load(open(os.path.join(SITE, "data", "recent.json")))["matches"]}

    print("reading the plays file and the similar cases (cases.py build)...", flush=True)
    D, M, B, P, C, skipped, S = CS.build(plays)
    K, _ = CS.choose_k(S)
    rids = sorted(r for r in M if not only or r.startswith(tuple(only)))
    cards = collections.defaultdict(list)                  # rid -> the flag cards, as the site's flag_cards.json holds them
    for name, s in S.items():
        if " after their runner set off" not in name and " after our cap" not in name: continue
        for i, c in enumerate(s.C):
            if c["rid"] not in M or (only and not c["rid"].startswith(tuple(only))): continue
            _, rec = CS.card(s, i, K, M)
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
        rec = one(rid, recent[rid], WC[rid], cards.get(rid, []), ex, rp, EX, RV, RL, reads0)
        rec.update({"format": FORMAT, "engine": eng, "written": datetime.date.today().isoformat()})
        path = os.path.join(out, rid + ".json")
        os.makedirs(out, exist_ok=True)
        txt = json.dumps(rec, ensure_ascii=False, separators=(",", ":"))
        open(path, "w").write(txt); sizes.append(len(txt))
        index[rid] = {"date": rec["date"], "teams": [t["tag"] for t in rec["teams"]], "moments": len(rec["moments"]), "deaths": len(rec["deaths"])}
        if n % 50 == 0: print(f"  {n} of {len(rids)}", flush=True)
    cat.stdin.close(); cat.wait()
    ix = os.path.join(out, "index.json")
    if only and os.path.exists(ix):                          # a partial export keeps the other matches' entries
        old = json.load(open(ix)).get("matches", {}); old.update(index); index = old
    json.dump({"format": FORMAT, "engine": eng, "written": datetime.date.today().isoformat(), "about": "The match report's per-match files (tools/report/export.py on main), one a counted match, "
               "made from a full run of the engine at the commit named. Read by the site's Match report page; nothing of a report is saved.", "matches": dict(sorted(index.items()))},
              open(ix, "w"), ensure_ascii=False, indent=0)
    if NOT_LISTED: print(f"{len(NOT_LISTED)} counted matches not in data/recent.json, not written: " + ", ".join(NOT_LISTED))
    if UNPLACED: print(f"{len(UNPLACED)} deaths not placed on the hall (the replay names no player for them): " + "; ".join(UNPLACED[:20]))
    sizes.sort()
    print(f"{len(rids) - len(NOT_LISTED)} matches written to {out} at engine {eng}; file size median {sizes[len(sizes) // 2] // 1024} KB, largest {sizes[-1] // 1024} KB, all {sum(sizes) // 1024 // 1024} MB")


def clock(s): return f"{int(s) // 60}:{int(s) % 60:02d}"


def one(rid, m, wc, cards, ex, rp, EX, RV, RL, reads0):
    A, B = m["teams"][0]["tag"], m["teams"][1]["tag"]
    flip = lambda tag, v: v if tag == A else (None if v is None else round(100 - v, 1))
    side = {t["tag"]: t["side"] for t in rp["meta"]["teams"]}
    winner = next((t["tag"] for t in m["teams"] if t["won"]), None)
    ending = "on Lord damage" if m["dur"] >= 28 * 60 else "by Lord kill"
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
        head = lines[0]
        mh = re.search(r"Missed: ([^.]+)\.", head)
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
                       "dmg": d.get("dmg"), "missed": [x.strip() for x in mh[1].split(",")] if mh else [], "faults": len(d.get("faults") or []),
                       "head": head, "lines": [[kind(l), l] for l in lines[1:]], "at": hit and pos(hit["who"], hit["t"]),
                       "chance": None if before is None or after is None else [before, after, round(after - before, 1)]})
    deaths.sort(key=lambda d: d["t"])

    # the flag decisions: the engine's card sentences (cases.py card), laid out by line as the site's flag_cards.json holds them
    first = {}
    for t, R_, rec, c in sorted(cards, key=lambda x: (x[0], x[1])):
        if R_ == reads0:
            head, spot, answer, followed, similar = rec["lines"]
            first[rec["id"]] = {"rec": rec, "c": c, "head": head.split("  ", 1)[-1], "spot": spot, "answer": answer, "followed": followed, "similar": similar, "second": None}
        elif rec["id"] in first: first[rec["id"]]["second"] = rec["lines"][0]
    caps = [(x["t"], 1 if x["party"] == "party_one" else 2) for x in (rp.get("objectives") or {}).get("flagstand_captures", [])]
    P = ex.get("plays") or []
    others = []
    for g in RV.situations([p for p in P if not ((p["play"] == "flag" and p.get("run_id")) or p["play"] == "opening")]):
        others.append({"kind": g[0]["play"], "t": g[0]["t0"], "t1": max(p["t1"] for p in g), "reads": RV._reads(g)})
    def why_up(t):                                          # why one side is up in the main fight: the numbers situation that holds that second, in its own words
        s_ = next((o for o in others if o["kind"] == "numbers" and o["t"] - 5 <= t <= o["t1"] + 5), None)
        x_ = s_ and re.search(r"\), (from [^;|]+?);", s_["reads"])
        return x_[1] if x_ else None
    moments = []
    for cid, f in first.items():
        try: moments.append(flag_moment(f, A, B, m, deaths, rp, caps, centre, why_up))
        except Exception as e: raise SystemExit(f"{rid[:8]} card {cid} at {clock(f['rec']['t'])}: the card's sentences could not be read ({type(e).__name__}: {e}); R-460")
    moments.sort(key=lambda x: x["t"])
    used = {i for mo in moments for i in mo["deaths"]}

    # the other families' situations are in `others`, in the engine's own reading (tools/golden/review.py: the Game review's rows)
    op = next((p for p in P if p["play"] == "opening"), None)
    if op: others.insert(0, {"kind": "opening", "t": op["t0"], "t1": op["t1"], "reads": op["scenario"]})

    series = [[t, flip(wc["team"], v)] for t, v in wc.get("series") or []]
    return {"rid": rid, "map": m["map"], "map_id": rp["meta"].get("map_id"), "occ": m.get("occ"), "date": m["date"], "dur": m["dur"],
            "result": f"{winner} won {ending}" if winner else "No result recorded",
            "teams": [{"tag": t["tag"], "guild": t["guild"], "won": t["won"], "deaths": t["deaths"], "side": side.get(t["tag"]),
                       "players": [{"pos": p["pos"], "name": p["n"], "build": p.get("build"), "p": p["p"], "s": p["s"], "bar": p["bar"],
                                    "deaths": sum(1 for d in deaths if d["team"] == t["tag"] and d["name"] == p["n"])}
                                   for p in sorted(t["players"], key=lambda p: p["pos"])]} for t in m["teams"]],
            "start_chance": flip(wc["team"], wc.get("start")), "series": series, "moments": moments, "deaths": deaths,
            "lone_deaths": [i for i in range(len(deaths)) if i not in used], "other_moments": others}


NOT_LISTED = []                                          # counted matches with no record in data/recent.json (no Recent matches row, so no button)
UNPLACED = []                                            # deaths the replay's lists cannot place (said at the end; the death itself is kept)
FAULT = ("Missed ", "Late ", "Trigger Fault", "Shield set", "Cast into a ready interrupt", "Positioning")
GOOD = ("Success", "No fault")
def kind(l): return "miss" if l.startswith(FAULT) else ("ok" if l.startswith(GOOD) else "info")


def morale(txt, tag):
    x = re.search(rf"{re.escape(tag)} (no death penalty or boost|[-+]\d+)", txt)
    return 0 if not x or x[1].startswith("no") else int(x[1])


def flag_moment(f, A, B, m, deaths, rp, caps, centre, why_up):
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
    lc = re.search(r"flag lead ([-+][\d.]+) for", fo)
    bits = re.search(r"180 s on: (.*?); flag lead", fo)[1].split("; ")
    dz = re.search(r"deaths (\S+) (\d+), (\S+) (\d+)", fo); bz = re.search(r"boosts (\S+) (\d+), (\S+) (\d+)", fo)
    t0 = rec["t"]; t1 = t0 + 180
    inside = [i for i, d in enumerate(deaths) if t0 <= d["t"] <= t1]
    sim = f["similar"]
    alts = [(o[1].strip(), o[2], int(o[3])) for o in re.finditer(r"(?:: |; )([^:;]+?) ([-+][\d.]+) \((\d+) cases\)", sim)]
    vh = re.search(r"cases\): (no clear difference \([^)]*\)|the data favours .*? win points \([^)]*\))", sim)
    ah = re.match(r"Similar spots, ([^:]+):", sim)
    hold = {}
    tm = {A: 1, B: 2}
    ag = rp["agents"]
    evs = sorted([(e[0], e[1], e[2]) for e in rp.get("flags") or [] if e[1] in ("flag_picked_up", "flag_dropped")] + [(t_, "cap", tm_) for t_, tm_ in caps])
    for t_, k_, a_ in evs:                                  # whose next flag is in hand when the window ends (said with the flag lead)
        if t_ > t1 * 10: break
        if k_ == "flag_picked_up": hold[a_] = t_
        elif k_ == "flag_dropped": hold.pop(a_, None)
        else:
            for q in [q for q in hold if ag[q]["team"] == a_]: hold.pop(q)
    in_hand = sorted({ag[q]["team"] for q, t_ in hold.items() if t1 * 10 - t_ <= 1200})
    fa = lambda v: v if us == A else 100 - v
    return {"t": t0, "id": rec["id"], "team": us, "foe": them, "scenario": "run again, or not" if "Run again" in hd else "answer to a run",
            "event": ev.strip().rstrip(".") + ".", "stand": stand.strip(),
            "flags": f"{us} ahead by {lead0:.1f} flags" if lead0 >= 0.35 else f"{them} ahead by {-lead0:.1f} flags" if lead0 <= -0.35 else "Flags level",
            "fight": f"{us} {x[2]:.0f} v {them} {x[3]:.0f}", "fight_up": up,
            "places": [f"{places[1]}'s main team {places[2]}", f"{places[3]}'s main team {places[4]}"] if places else [],
            "morale": {us: x[4], them: x[5]}, "base_res": None if more[0] is None else round(more[0]),
            "decision": f["answer"].removeprefix("The answer: "), "result": bits, "lead0": lead0, "lead_change": float(lc[1]) if lc else None,
            "in_hand": [[A, B][i - 1] for i in in_hand],
            "alts": alts, "alt_verdict": vh[1] if vh else "", "alt_head": ah[1] if ah else "", "second": f["second"],
            "deaths_n": [dz[1], int(dz[2]), dz[3], int(dz[4])] if dz else None, "boosts_n": [bz[1], int(bz[2]), bz[3], int(bz[4])] if bz else None,
            "chance": [round(p0), round(p1), round(c["v"]["180"], 1)], "a_before": round(fa(p0), 1), "a_after": round(fa(p1), 1), "swing": round(c["v"]["180"], 1),
            "verdict": rec.get("verdict"), "reading": bool(rec.get("compared") and not rec.get("unusual")), "deaths": inside, "at": centre(us, t0),
            "lines": [f["head"], f["spot"], f["answer"], f["followed"], f["similar"]]}


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 4: sys.exit(__doc__)
    main(a[0], a[1], a[2], a[3], a[4:])
