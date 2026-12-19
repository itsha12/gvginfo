"""gvg.report report id -> Tolkano match id, for every stored replay (data/tolkano_ids.json).

So a match moment can go to Denning with a Tolkano link he can open at the time (WORKFLOW rule 11; Fable Analysis 49's
read 1, section 4). Tolkano has no gvg.report id, so a game is found by what both sites record:

  - Tolkano's match list (`https://tolkano.com/matchs.data?offset=N`, 50 a page, newest first; React Router's
    turbo-stream format, decoded below), read back to the day before the oldest stored replay;
  - against the replays branch's index.json (date, map, both guild tags, winner, length).

A pair is "confirmed" when the map is the same, the dates (UTC) are within a day, the winner agrees, and either
  - both guild tags are the same and our length is 6 to 17 s longer than Tolkano's (on the 24 games whose Tolkano link
    was found by hand for set 4, ours is 10 to 13 s longer), or
  - one guild tag is the same (a guild renamed or untagged on Tolkano) and ours is 9 to 14 s longer;
  and no other Tolkano game passes the same test as well.
A pair is stored "unconfirmed" (confirmed: false) when Tolkano has exactly one game of those two guilds on that map
within a day, the winner agrees, and the lengths disagree (most are short replays of ours, recorded partly). Never
put an unconfirmed link to him without opening it first. A replay with no pair is stored as null.

`ours_less_tolkano_s` is the difference between the two game LENGTHS, not between the clocks: never take it off our time to
get Tolkano's. Both clocks start together: by the deaths, Tolkano's is ours within about 2 s in nearly every game (known
exceptions: Men v Apes 149fbdc6, 12 s ahead; QenK v Fun 7ff01864, 10 s ahead).

    py -3.14 tools/tolkano/tolkano_ids.py [--index <replays index.json>] [--list <cached tolkano list.json>]

Without --index it reads `origin/replays:index.json` through git (fetch the branch first). It writes the file whole.
Not part of the engine: nothing in tools/replay_analysis reads this script."""
import collections, datetime as dt, json, os, subprocess, sys, time, urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "data", "tolkano_ids.json")
UA = {"User-Agent": "Mozilla/5.0 (compatible; match-id lookup)"}
OFFSET, BOTH_TOL, ONE_TOL = 11.5, 5.5, 2.5      # ours minus Tolkano's length, in seconds: 6 to 17 s (both tags), 9 to 14 s (one tag)


def decode(a):
    """React Router's turbo-stream: a flat list; an object's keys are "_<index of the key string>", values indices."""
    def v(i):
        if i < 0: return None
        x = a[i]
        if isinstance(x, dict): return {a[int(k[1:])]: v(j) for k, j in x.items()}
        if isinstance(x, list): return [v(j) for j in x]
        return x
    return v(0)


def tolkano_list(stop):
    out, off = [], 0
    while True:
        req = urllib.request.Request(f"https://tolkano.com/matchs.data?offset={off}", headers=UA)
        p = decode(json.loads(urllib.request.urlopen(req, timeout=60).read().decode("utf-8")))["routes/matchs"]["data"]["page"]
        for m in p["matches"]:
            g = lambda x: x and {k: x[k] for k in ("id", "tag", "name")}
            out.append({k: m[k] for k in ("match_id", "match_date", "map_name", "occasion", "duration_formatted", "winner_guild_id")}
                       | {"g1": g(m["guild1"]), "g2": g(m["guild2"])})
        off += len(p["matches"])
        if not p["hasMore"] or not p["matches"] or p["matches"][-1]["match_date"] < stop: return out, p["total"]
        time.sleep(1)


def secs(s):
    p = [int(x) for x in s.split(":")]
    return p[0] * 60 + p[1] if len(p) == 2 else p[0] * 3600 + p[1] * 60 + p[2]


def main(a):
    if "--index" in a: R = json.load(open(a[a.index("--index") + 1], encoding="utf-8"))["matches"]
    else: R = json.loads(subprocess.run(["git", "show", "origin/replays:index.json"], cwd=ROOT, capture_output=True, check=True).stdout.decode("utf-8"))["matches"]
    oldest = min(r["date"] for r in R.values())[:10]
    stop = (dt.date.fromisoformat(oldest) - dt.timedelta(days=2)).isoformat()
    if "--list" in a: T, total = json.load(open(a[a.index("--list") + 1], encoding="utf-8")), None
    else: T, total = tolkano_list(stop)
    bymap = collections.defaultdict(list)
    for x in T: bymap[x["map_name"]].append(x)
    tags = lambda x: frozenset(g["tag"].lower() for g in (x["g1"], x["g2"]) if g)

    def winner_agrees(x, r):
        if not (x["winner_guild_id"] and x["g1"] and x["g2"] and r.get("winner")): return True     # nothing to disagree with
        w = x["g1"] if x["g1"]["id"] == x["winner_guild_id"] else x["g2"]
        return w["tag"].lower() == r["winner"].lower()

    found = {}
    for rid, r in R.items():
        d, L, want = dt.date.fromisoformat(r["date"][:10]), r["length_s"], frozenset(t.lower() for t in r["teams"])
        near = [x for x in bymap.get(r["map"], []) if abs((dt.date.fromisoformat(x["match_date"]) - d).days) <= 1 and winner_agrees(x, r)]
        off = lambda x: abs(L - secs(x["duration_formatted"]) - OFFSET)
        both = sorted((x for x in near if tags(x) == want and off(x) <= BOTH_TOL), key=off)
        one = sorted((x for x in near if tags(x) != want and len(tags(x) & want) == 1 and off(x) <= ONE_TOL), key=off)
        same = [x for x in near if tags(x) == want]
        pick = how = None
        if both and (len(both) == 1 or off(both[0]) < off(both[1])):
            pick, how = both[0], "both guild tags, map, date, winner, length"
        elif not both and len(one) == 1:
            pick, how = one[0], "one guild tag, map, date, winner, length"
        elif not both and not one and len(same) == 1:
            pick, how = same[0], "both guild tags, map, date, winner; the lengths disagree"
        found[rid] = pick and {"tolkano": pick["match_id"], "url": "https://tolkano.com/match/" + pick["match_id"], "how": how,
                               "confirmed": not how.endswith("disagree"), "ours_less_tolkano_s": L - secs(pick["duration_formatted"]),
                               "tolkano_teams": [g and g["tag"] for g in (pick["g1"], pick["g2"])]}
    # a Tolkano game given to two replays: kept by a confirmed pair over an unconfirmed one; else on both, said
    used = collections.defaultdict(list)
    for rid, v in found.items():
        if v: used[v["tolkano"]].append(rid)
    for t, rids in used.items():
        if len(rids) < 2: continue
        conf = [r for r in rids if found[r]["confirmed"] and found[r]["how"].startswith("both")]
        keep = conf if len(conf) == 1 else rids
        for r in rids:
            if r not in keep: found[r] = None
            else: found[r]["shared_with"] = sorted(x for x in keep if x != r) or None
        for r in keep:
            if not found[r]["shared_with"]: del found[r]["shared_with"]
            else: found[r]["confirmed"] = False
    c = collections.Counter("none" if v is None else "confirmed" if v["confirmed"] else "unconfirmed" for v in found.values())
    doc = {"about": "gvg.report report id -> Tolkano match id for every stored replay (tools/tolkano/tolkano_ids.py says how a pair is found). "
                    "Use only confirmed pairs in a case put to Denning; an unconfirmed one is opened and checked first; null: no Tolkano game found. "
                    "\"ours_less_tolkano_s\" is the difference between the two sites' game lengths, not between their clocks: never use it to turn our time "
                    "into Tolkano's (by the deaths, Tolkano's clock is ours within 2 s in nearly every game).",
           "made": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "replays": len(R),
           "tolkano_games_read": len(T), "tolkano_games_total": total, "counts": dict(c),
           "matches": dict(sorted(found.items()))}
    with open(OUT, "w", encoding="utf-8", newline="\n") as f: json.dump(doc, f, ensure_ascii=False, indent=1); f.write("\n")
    print(len(R), "replays:", dict(c))


if __name__ == "__main__":
    main(sys.argv[1:])
