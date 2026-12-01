"""A digest of the plays of a run of `moments.py all`, so that the next run can be compared with it without the old run's file, and without
reading the old commit again (a full run's plays file is near a gigabyte and is not kept; until 2026-11-27 the comparison meant a second full run).

    python3 tools/golden/digest.py make  <plays.json> <digest.json>     one short hash of each match's plays, of its moments and of its execution
                                                                        records (its kill attempts, pressure attempts and deaths)
    python3 tools/golden/digest.py check <plays.json> <digest.json>     which matches' plays, moments or execution records differ from the digest;
                                                                        matches the digest does not hold are counted and not compared
    python3 tools/golden/digest.py check <plays.json> <digest.json> --batch
                                                                        the check of a run that takes a batch in: plays and moments must agree as
                                                                        always; execution records that differ are said and fail nothing

The third hash (R-906, 2026-11-30): the plays and the moments were all the digest saw, so a reading that moved only a match's death, kill-attempt or
pressure records passed the gate unseen (the usual rank of a prot moved 1,797 values in 56 of the development set's 82 matches when the list of
matches was brought up to date, with every play the same). A digest made before it holds no third hash: those matches are counted and said, and
fail nothing until the digest is made again (round 1's "new readings" trial).

`--batch` (2026-11-30, at round 1's Train batch): the usual rank of a prot is the middle rank over the matches that count (R-906a), so it moves when a
batch is taken in, and with it the death, kill-attempt and pressure records of the matches read before (Guardian 12 to 14 on the batch of 491). The
third hash cannot tell that move from another, so on such a run it is said and fails nothing; the plays and the moments, which no batch may move, are
held as before, and `families.sh` makes the digest again from the run (the new matches are then in it).

A play is hashed without its id (which ends in its place in the match), as `compare.py` matches plays. Where a match differs, read both runs of that
match with `compare.py` (the development set, or `moments.py all` on those ids alone). The digest of the last full run is kept on the engine branch as
`data/model/plays_digest.json`: check against it, then make it again. It reads the files it is given and nothing else."""
import collections, hashlib, json, re, sys

EXECUTION = ("attempts", "pressure", "deaths")           # the records of a match the third hash is made of, in the order the run writes them


def digest(path):
    D = json.load(open(path))
    h = lambda rows: hashlib.sha1(json.dumps(sorted(json.dumps(r, sort_keys=True) for r in rows)).encode()).hexdigest()[:16]
    plays, recs = collections.defaultdict(list), collections.defaultdict(list)
    for p in D["plays"]: plays[p["id"].split("-")[0] if "rid" not in p else p["rid"]].append({k: v for k, v in p.items() if k != "id"})
    for r in D["records"]: recs[r["rid"]].append(r)
    by8 = {r[:8]: r for r in D["matches"]}
    out = {}
    for rid in sorted(D["matches"]):
        P = plays.get(rid) or plays.get(rid[:8]) or []
        out[rid] = {"plays": len(P), "plays_hash": h(P), "moments": len(recs.get(rid, [])), "moments_hash": h(recs.get(rid, []))}
        X = (D.get("flag_cost") or {}).get(rid)             # what the run keeps beside the plays of the match: a match with none (no hall read) has no third hash
        if X is not None:
            out[rid].update(execution=sum(len(X.get(k) or ()) for k in EXECUTION), execution_hash=hashlib.sha1(json.dumps([X.get(k) for k in EXECUTION], sort_keys=True).encode()).hexdigest()[:16])
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 3 and a[0] == "make":
        d = digest(a[1])
        json.dump({"about": "One hash of each match's plays, moments and execution records (kill attempts, pressure attempts, deaths), from the last run kept as the yardstick: tools/golden/digest.py.", "matches": d}, open(a[2], "w"), indent=0)
        print(f"digest of {len(d)} matches, {sum(v['plays'] for v in d.values()):,} plays, {sum(v['moments'] for v in d.values()):,} moments, {sum(v.get('execution', 0) for v in d.values()):,} execution records: {a[2]}")
    elif len(a) in (3, 4) and a[0] == "check" and a[3:] in ([], ["--batch"]):
        batch = a[3:] == ["--batch"]
        new, old = digest(a[1]), json.load(open(a[2]))["matches"]
        both = [r for r in new if r in old]
        dp = [r for r in both if (new[r]["plays"], new[r]["plays_hash"]) != (old[r]["plays"], old[r]["plays_hash"])]
        dm = [r for r in both if (new[r]["moments"], new[r]["moments_hash"]) != (old[r]["moments"], old[r]["moments_hash"])]
        seen = [r for r in both if "execution_hash" in old[r] and "execution_hash" in new[r]]
        dx = [r for r in seen if new[r]["execution_hash"] != old[r]["execution_hash"]]
        print(f"{len(both)} matches compared ({sum(new[r]['plays'] for r in both):,} plays); {len(new) - len(both)} in this run and not in the digest, {len([r for r in old if r not in new])} in the digest and not in this run")
        print(f"plays differ in {len(dp)} matches" + (": " + ", ".join(f"{r[:8]} ({old[r]['plays']} to {new[r]['plays']})" for r in dp[:20]) if dp else "") + f"; moments differ in {len(dm)}" + (": " + ", ".join(r[:8] for r in dm[:20]) if dm else ""))
        print(f"execution records (kill attempts, pressure attempts, deaths) differ in {len(dx)} of the {len(seen)} matches both hold them for" + (": " + ", ".join(r[:8] for r in dx[:20]) if dx else "")
              + (f"; {len(both) - len(seen)} not compared: the digest was made before it held them (make it again)" if len(seen) < len(both) else "")
              + ("; not failing: this run takes a batch in, and the usual rank of a prot moves with the matches that count (R-906)" if batch and dx else ""))
        sys.exit(1 if dp or dm or (dx and not batch) else 0)
    else:
        print(__doc__)
        sys.exit(2 if a else 0)      # arguments it cannot read are no check that passed (R-460)
