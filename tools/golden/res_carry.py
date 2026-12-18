"""The res carry table (the fit's build, Job P item 1; batch read 31 B, R-1232): data/model/res_carry.json from the Lane pass's carry.json
(tools/lane_scripts/r13_fit/count.py, the counted matches).

  python3 tools/golden/res_carry.py <merged/carry.json> [out.json]

Per kind of player (features.carry_line for a hard res, features.carry_signet for the Resurrection Signet; each "line|second" and its line pooled): the
players who had the occasion and, of those, the ones seen to use that res anywhere in their match. Each match's own counts are kept beside the totals, so
that features._carry_p takes a match's own players out of its own chance. Fits nothing."""
import collections, json, os, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def build(C):
    bad = [r for r, v in C.items() if isinstance(v, dict)]
    if bad: raise SystemExit(f"res_carry: {len(bad)} matches stopped in the count, e.g. {bad[0]}: {C[bad[0]]['error']} (R-460)")
    tot = {"hard": collections.Counter(), "signet": collections.Counter()}
    per = {}
    for rid, rows in sorted(C.items()):
        own = {"hard": collections.Counter(), "signet": collections.Counter()}
        for hk, sk, occ, hard, sig in rows:
            if not occ: continue
            for which, key, used in (("hard", hk, hard), ("signet", sk, sig)):
                for k in (key, key.split("|")[0]):
                    own[which][(k, 0)] += 1; own[which][(k, 1)] += used
        for which in own: tot[which].update(own[which])
        per[rid] = {w: {k: [c[(k, 0)], c[(k, 1)]] for k in sorted({k for k, _ in c})} for w, c in own.items() if c}
    out = {"about": "Who carries a res, among players with the occasion (Counts 1's rule at 10 s), seen to use one anywhere in their match: [players with "
                    "the occasion, seen to use it], by kind of player; each match's own counts under matches (tools/golden/res_carry.py)",
           "made_from": f"{len(C)} counted matches"}
    for w, c in tot.items(): out[w] = {k: [c[(k, 0)], c[(k, 1)]] for k in sorted({k for k, _ in c})}
    out["matches"] = per
    return out


if __name__ == "__main__":
    C = json.load(open(sys.argv[1], encoding="utf-8"))
    T = build(C)
    path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(REPO, "data", "model", "res_carry.json")
    json.dump(T, open(path, "w", encoding="utf-8"), separators=(",", ":"))
    for w in ("hard", "signet"):
        print(f"\n{w}: kind | with the occasion | seen to use it")
        for k, (o, s) in T[w].items(): print(f"  {k:14} {o:6} {s:6} {100 * s / o:5.1f}%" if o else f"  {k:14} {o:6} {s:6}")
    print(f"\n{path}: {T['made_from']}")
