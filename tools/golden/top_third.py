"""The usual of the top third of players, for each of a fight's ten parts (R-1197; round 12, job F4): one table from a plays file. Read by no play (R-496).

    python3 tools/golden/top_third.py <plays file> [--json <out>]

It sums what `fightparts.py` stored on every match in the file (`facts3.fight_parts`), so it needs no replay: the plays file and data/matches alone.

Who the top third are (R-1197: "by the team's strength rating, measured for each kind of bar apart"; never by the figure itself)
  a person    data/aliases.json (`lineup.people_map`); a character nobody is assigned to stands for himself
  strength    a team's own side of the engine's blended gap (`strength._blend`), from results before that match alone: the guild's fitted rating and its eight
              players' record. A guild with no result before the match has none: its player-games are ranked by none and counted as left out
  the third   of a kind of bar's persons, by the mean strength of the teams they played it for, one match one vote. Parts 1, 2, 6 and 7 are a team's: of guilds
The figure      everything the top third did over all their fight minutes (or chances): a total over a total
Too few         no figure from under FLOOR_GAMES player-games (a team part: team-games) or FLOOR_MATCHES matches in the top third (R-538's floor), nor, where
                it is counted by chances or by energy readings, from under FLOOR_GAMES of those. The row then says "too few"
Build faced     the other team's stored kind of build (`build_kind`), hexway apart ("hex"), since a hex build is his own example. Not for interrupts ("rupts always
                matter"). `judge_by_it` where the category's figure differs from the rest of the top third's in 95% of BOOT redraws of its people
`fights` counts a fight once for each player (or team) of the top third in it. A missing input stops it (R-460). No win chance is read. No player is named in what it writes."""
import collections, json, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(os.path.dirname(HERE), "replay_analysis"), HERE]      # the engine first: this folder has a lineup.py of its own

FLOOR_GAMES, FLOOR_MATCHES = 30, 15          # R-538
BOOT = 1000
# key: (part, what it says, numerator, denominator, scale, whose, beside)
PARTS = collections.OrderedDict([
    ("spikes offensively", ("of the spikes it threw, the share that landed", "spikes_landed", "spikes_thrown", 100, "team", None)),
    ("spikes defensively", ("of the kill attempts on it that killed or were answered, the share lived through", "lived", "attempts_on", 100, "team", None)),
    ("interrupts", ("casts stopped by his interrupts, a fight minute", "interrupts", "s", 60, "can_interrupt", ("of them on skills worth interrupting, a fight minute", "listed", "s", 60))),
    ("shutdown defensive", ("shutdown landed on their weapon characters, a fight minute", "shut_def", "s", 60, "not monk", None)),
    ("shutdown offensive", ("shutdown landed on their monks and healers, a fight minute", "shut_off", "s", 60, "not monk", None)),
    ("cleans", ("of what shut its players down, the share taken off", "cleaned", "to_clean", 100, "team", ("seconds it had stood when taken off", "clean_s", "cleaned", 1))),
    ("reses", ("of its reses begun in a fight, the share that finished", "res_done", "res_begun", 100, "team", None)),
    ("monk output", ("healing landed and damage prevented, a point of energy", "useful", "spent", 1, "monk", None)),
    ("damage output", ("damage on players, a fight minute", "damage", "s", 60, "not monk", None)),
    ("monk energy", ("his energy as a team mate dies, of 62 (one pool over his weapon sets)", "energy", "energy_n", 1, "monk", None))])
NO_BUILD = {"interrupts"}


def stop(msg): raise RuntimeError(f"STOPPED (R-460): top_third: {msg}")


def strengths(rids):
    """{match id: {tag: the team's strength before it, or None where its guild has no earlier result}}."""
    import lineup as LU, strength as S
    coef = S._blend()
    if not coef: stop("data/model/strength.json holds no blend")
    if any(coef.get(k) for k in ("ladder", "elo")): stop(f"the blend now counts the ladder or Elo ({coef}): `strengths` reads the fitted rating and the line-up alone")
    rows, by = S.load(), {}
    for r in rows: by[r["id"]] = r
    LR = {r["id"]: r for r in LU.load()}
    c, out = LU.chosen(), {}
    if c.get("measure") != "win_rate": stop(f"the line-up's measure is now {c.get('measure')}: `strengths` reads its win rate")
    want, rec, level = set(rids), collections.defaultdict(lambda: [0.0, 0.0]), {}
    for r in sorted(LR.values(), key=lambda r: r["at"]):      # lineup.run's own pass, each side kept apart
        wr = lambda P: sum((rec[p][0] + LU.PRIOR_GAMES / 2) / (rec[p][1] + LU.PRIOR_GAMES) for p in P) / len(P)
        if r["id"] in want: level[r["id"]] = (wr(r["a"]), wr(r["b"]))
        w, y = (c["mat_weight"] if r["mat"] else 1.0), (1.0 if r["a_won"] else 0.0)
        for p in r["a"]: rec[p][0] += w * y; rec[p][1] += w
        for p in r["b"]: rec[p][0] += w * (1 - y); rec[p][1] += w
    for rid in rids:
        r = by.get(rid)
        if r is None or rid not in level: stop(f"match {rid} is not among the stored results (data/matches): its teams' strength is not known")
        g = S.components(rid, r["a"])
        f = S._CACHE[r["at"]]                                 # the guilds' ratings before this match, as `components` has just fitted them
        one = lambda tag, i: None if tag not in f else coef["fitted"] * f[tag] + coef["lineup"] * LU._to_points(c, 0, level[rid][i])
        a, b = one(r["a"], 0), one(r["b"], 1)
        if a is not None and b is not None:                   # held against the engine's own gap, its two parts taken as it takes them
            if abs((a - b) - (coef["fitted"] * g["fitted"] + coef["lineup"] * g["lineup"])) > 1: stop(f"{rid}: the two teams' strengths do not make the engine's gap")
        out[rid] = {r["a"]: a, r["b"]: b}
    return out


def faced(kind): return "hex" if kind.get("variant") == "hexway" else kind["kind"]


def read(path):
    """(rows, matches, left out): a row a player or team a match: who, group keys, strength, what it faced, its summed counts and the fights they come from."""
    import plays_store, lineup as LU, strength as S
    D = plays_store.load(path)
    fc, pm = D["flag_cost"], LU.people_map()
    if D.get("errors"): stop(f"{len(D['errors'])} matches of the plays file stopped with an error")
    rids = list(fc)
    tags = {r["id"]: (r["a"], r["b"]) for r in S.load()}
    st, rows, left = strengths(rids), [], collections.Counter()
    tid = {}
    for r in _matches(): tid[r["id"]] = {t["id"]: t["tag"] or t["guild"] for t in r["teams"]}
    for rid in rids:
        fp, bk = (fc[rid]["facts3"] or {}).get("fight_parts"), fc[rid]["build_kind"]
        if not fp: stop(f"match {rid} holds no facts3.fight_parts: the plays file was read by an engine without fightparts.py")
        left.update({f"events in no fight: {k}" if k != "monk energy not read" else k: v for k, v in fp["left_out"].items()})
        if not fp["energy_read"]: left["matches with no energy record"] += 1
        sums = collections.defaultdict(collections.Counter); nf = collections.Counter()
        for f in fp["fights"]:
            for kind in ("players", "teams"):
                for k, c in f[kind].items(): sums[(kind, str(k))].update(c); nf[(kind, str(k))] += 1
        for (kind, k), c in sums.items():
            p = fp["players"][k] if kind == "players" else None
            tm = p["team"] if p else int(k)
            tag = tid[rid].get(tm)
            if tag not in tags[rid]: stop(f"{rid}: team {tm} of the replay is not a team of its stored result")
            other = str(3 - tm)
            rows.append({"rid": rid, "who": pm.get(p["name"], p["name"]) if p else tag, "team": p is None, "wide": p and p["wide"], "narrow": p and p["narrow"], "monk": p and p["monk"],
                         "can_interrupt": p and p["can_interrupt"], "strength": st[rid][tag], "faced": faced(bk[other]), "c": c, "fights": nf[(kind, k)]})
    return rows, len(rids), left


def _matches():
    import glob
    from common import REPO
    for f in sorted(glob.glob(os.path.join(REPO, "data", "matches", "2*.json"))):
        for r in json.load(open(f, encoding="utf-8")):
            if len(r.get("teams") or []) == 2: yield r


def top(rows):
    """The persons (or guilds) of the top third among these rows, by mean strength."""
    s = collections.defaultdict(list)
    for r in rows:
        if r["strength"] is not None: s[r["who"]].append(r["strength"])
    L = sorted(s, key=lambda w: (-sum(s[w]) / len(s[w]), str(w)))
    return set(L[:round(len(L) / 3)]), len(L)


def ratio(rows, num, den, k):
    d = sum(r["c"].get(den, 0) for r in rows)
    return None if not d else k * sum(r["c"].get(num, 0) for r in rows) / d


def margin(rows, f, seed):
    """The middle 95% of f over BOOT redraws of the people behind the rows."""
    by = collections.defaultdict(list)
    for r in rows: by[r["who"]].append(r)
    W, R = sorted(by, key=str), random.Random(seed)
    v = sorted(x for x in (f([r for w in R.choices(W, k=len(W)) for r in by[w]]) for _ in range(BOOT)) if x is not None)
    return (v[int(.025 * len(v))], v[int(.975 * len(v)) - 1]) if len(v) >= BOOT // 2 else None


def line(rows, num, den, k, per_chance):
    """One figure with what stands behind it; `figure` None and `too_few` where the floor is not met."""
    use = [r for r in rows if r["c"].get(den)]
    out = {"people": len({r["who"] for r in use}), "games": len(use), "matches": len({r["rid"] for r in use}), "fights": sum(r["fights"] for r in use)}
    n = sum(r["c"].get(den, 0) for r in use)
    out["chances" if per_chance else "energy" if den == "spent" else "fight_minutes"] = round(n if den != "s" else n / 60)
    few = out["games"] < FLOOR_GAMES or out["matches"] < FLOOR_MATCHES or (per_chance and n < FLOOR_GAMES)
    out["figure"] = None if few else round(ratio(use, num, den, k), 2)
    if few: out["too_few"] = True
    return out, use


def table(rows):
    T = []
    for part, (says, num, den, k, whose, beside) in PARTS.items():
        pool = [r for r in rows if r["team"] == (whose == "team") and (whose == "team" or (r["can_interrupt"] if whose == "can_interrupt" else r["monk"] == (whose == "monk")))]
        groups = [("every team", "team", pool)] if whose == "team" else []
        if whose != "team":
            for key in ("wide", "narrow"):
                g = collections.defaultdict(list)
                for r in pool:
                    if r[key]: g[r[key]].append(r)
                groups += [(name, key, L) for name, L in sorted(g.items(), key=lambda x: (-len(x[1]), x[0]))]
        per_chance = den not in ("s", "spent")
        for name, key, L in groups:
            who, n = top(L)
            best = [r for r in L if r["who"] in who and r["strength"] is not None]
            x, use = line(best, num, den, k, per_chance)
            row = {"part": part, "says": says, "bar": name, "bar_read": key, "people_in_all": n, **x}
            if x["figure"] is not None:
                m = margin(use, lambda q: ratio(q, num, den, k), part + name)
                row["margin"] = None if m is None else [round(v, 2) for v in m]
                row["everyone"] = round(ratio(L, num, den, k), 2)
                if beside:
                    b = ratio(use, *beside[1:]); row["beside"] = {"says": beside[0], "figure": None if b is None else round(b, 2)}
                if part not in NO_BUILD:
                    row["faced"] = {}
                    for cat in sorted({r["faced"] for r in use}):
                        y, q = line([r for r in use if r["faced"] == cat], num, den, k, per_chance)
                        if y["figure"] is not None:
                            def gap(z, cat=cat):
                                a, b = ratio([r for r in z if r["faced"] == cat], num, den, k), ratio([r for r in z if r["faced"] != cat], num, den, k)
                                return None if a is None or b is None else a - b
                            g = margin(use, gap, part + name + cat)
                            y["judge_by_it"] = bool(g and (g[0] > 0 or g[1] < 0))
                        row["faced"][cat] = y
            T.append(row)
    return T


def say(T):
    last = None
    for r in T:
        if r["part"] != last: print(f"\n{r['part'].upper()}: {r['says']}"); last = r["part"]
        size = f"{r['people']} of {r['people_in_all']} {'teams' if r['bar_read'] == 'team' else 'players'}, {r['games']} games, {r['matches']} matches, {r['fights']} {'team' if r['bar_read'] == 'team' else 'player'}-fights, " + ", ".join(f"{r[k]} {k.replace('_', ' ')}" for k in ("chances", "energy", "fight_minutes") if k in r)
        if r["figure"] is None:
            if r["bar_read"] != "narrow": print(f"  {r['bar']:44} too few   ({size})")
            continue
        print(f"  {r['bar']:44} {r['figure']:>8g}   ({r['margin'][0]:g} to {r['margin'][1]:g}; everyone {r['everyone']:g}; {size})" + (f"  beside: {r['beside']['says']} {r['beside']['figure']:g}" if r.get("beside") and r["beside"]["figure"] is not None else ""))
        for c, y in r.get("faced", {}).items():
            if y["figure"] is not None: print(f"      facing {c}: {y['figure']:g} ({y['games']} games){'  JUDGE BY IT' if y['judge_by_it'] else ''}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    rows, n, left = read(a[0])
    T = table(rows)
    no = sum(1 for r in rows if r["strength"] is None)
    print(f"{n} matches. Too few: under {FLOOR_GAMES} games or {FLOOR_MATCHES} matches in the top third. Left out of the top third, their guild having no earlier result: {no} of {len(rows)} rows.")
    print("Left out:", {k: round(v) for k, v in sorted(left.items())})
    say(T)
    print(f"\nrows with a figure {sum(r['figure'] is not None for r in T)} of {len(T)}")
    if "--json" in a:
        with open(a[a.index("--json") + 1], "w", encoding="utf-8") as fh: json.dump({"matches": n, "floor": [FLOOR_GAMES, FLOOR_MATCHES], "left_out": dict(left), "unrated_rows": no, "table": T}, fh, ensure_ascii=False, indent=1)
