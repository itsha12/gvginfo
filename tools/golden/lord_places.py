"""Each hall's learned Lord places (the fit's build, Job P item 2; batch read 32, part 2): data/model/lord_places.json from the Lane pass's pits.json
(tools/lane_scripts/r13_fit/count.py, the counted matches, the engine with the switch off).

  python3 tools/golden/lord_places.py <merged/pits.json> [out.json]

For each hall (map id) and side (hallmap.Hall.team_sides): every counted match's own estimate of its Lord from where his melee attackers stood
(state.MapGeo._estimate, 3 or more melee hits), by report id. state.MapGeo._pit_learned takes the middle of the other matches' estimates, never this
match's own. Fits nothing."""
import collections, json, os, statistics, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def build(P):
    bad = [r for r, v in P.items() if "error" in v]
    if bad: raise SystemExit(f"lord_places: {len(bad)} matches stopped in the count, e.g. {bad[0]}: {P[bad[0]]['error']} (R-460)")
    H = collections.defaultdict(lambda: collections.defaultdict(dict)); L = {}
    for rid, v in sorted(P.items()):
        for tm in ("1", "2"):
            x = v[tm]
            L.setdefault(v["map"], {})[x["side"]] = x["label"]
            if x["melee"]: H[v["map"]][x["side"]][rid] = x["melee"][:2]
    return {"about": "Where each hall's Lords stand, learned from the counted matches: each match's estimate from his melee attackers by report id, by hall "
                     "and side (tools/golden/lord_places.py); the engine takes the middle of the other matches' (state.MapGeo._pit_learned)",
            "made_from": f"{len(P)} counted matches", "halls": {k: {s: dict(m) for s, m in sorted(v.items())} for k, v in sorted(H.items())}, "labels": L}


if __name__ == "__main__":
    T = build(json.load(open(sys.argv[1], encoding="utf-8")))
    path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(REPO, "data", "model", "lord_places.json")
    json.dump(T, open(path, "w", encoding="utf-8"), separators=(",", ":"))
    for k, v in T["halls"].items():
        for s, M in v.items():
            med = (statistics.median(p[0] for p in M.values()), statistics.median(p[1] for p in M.values())); lab = T["labels"][k][s]
            print(f"hall {k} side {s}: {len(M)} matches, the middle {med}, Denning's label {lab}, apart {((med[0] - lab[0]) ** 2 + (med[1] - lab[1]) ** 2) ** 0.5:.0f}")
    print(f"{path}: {T['made_from']}")
