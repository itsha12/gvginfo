"""A digest of the plays of a run of `moments.py all`, so that the next run can be compared with it without the old run's file, and without
reading the old commit again (a full run's plays file is near a gigabyte and is not kept; until 2026-11-27 the comparison meant a second full run).

    python3 tools/golden/digest.py make  <plays.json> <digest.json>     one short hash of each match's plays, of its moments and of its execution
                                                                        records (its kill attempts, pressure attempts and deaths)
    python3 tools/golden/digest.py check <plays.json> <digest.json>     which matches' plays, moments or execution records differ from the digest;
                                                                        matches the digest does not hold are counted and not compared
    python3 tools/golden/digest.py check <plays.json> <digest.json> --batch
                                                                        the check of a run that takes a batch in: plays and moments must agree as
                                                                        always; execution records and measures that differ are said and fail nothing
    ... make|check ... --values <eventlayer_values.json>                the values file the valued measures rest on (families.sh gives it)

The third hash (R-906, 2026-11-30): the plays and the moments were all the digest saw, so a reading that moved only a match's death, kill-attempt or
pressure records passed the gate unseen (the usual rank of a prot moved 1,797 values in 56 of the development set's 82 matches when the list of
matches was brought up to date, with every play the same). A digest made before it holds no third hash: those matches are counted and said, and
fail nothing until the digest is made again (round 1's "new readings" trial).

`--batch` (2026-11-30, at round 1's Train batch): the usual rank of a prot is the middle rank over the matches that count (R-906a), so it moves when a
batch is taken in, and with it the death, kill-attempt and pressure records of the matches read before (Guardian 12 to 14 on the batch of 491). The
third hash cannot tell that move from another, so on such a run it is said and fails nothing; the plays and the moments, which no batch may move, are
held as before, and `families.sh` makes the digest again from the run (the new matches are then in it).

The fourth hash (2026-12-02, notes 45 "The trial of the switch"): the per-play execution measures (`flag_cost[rid]["execution"]`, what `cases.py
execution` places every play by, `execution.MEASURES`) were in no hash, and four of them moved unseen between round 1's Train batch and the trial of
`price-switch`: `dmg_v_usual`, `strip_value`, `strip_right` and `hex_right`, which rest on `data/benchmarks/eventlayer_values.json` (the usual damage
of a role, the worth of an enchantment or a hex), a file every Train batch writes anew after its own read. So each match gets two hashes of its
measures: `measures_hash` of everything but those four, held as the plays are; `valued_hash` of those four, held unless the values file differs from
the one the digest was made with (`values_hash`, given by `--values <file>` to make and to check): then their move is said and fails nothing, the cause
being known. Each measure also gets one hash over every match (`measures_by_key`), so a check says which measures moved. A digest made before the
fourth hash holds none: those matches are counted and said, and fail nothing until the digest is made again. `--batch` treats the measures as it
treats the execution records (R-906: the usual rank of a prot moves with the matches that count): said, failing nothing.

A play is hashed without its id (which ends in its place in the match), as `compare.py` matches plays. Where a match differs, read both runs of that
match with `compare.py` (the development set, or `moments.py all` on those ids alone). The digest of the last full run is kept on the engine branch as
`data/model/plays_digest.json`: check against it, then make it again. It reads the files it is given and nothing else."""
import collections, hashlib, json, re, sys
import plays_store                                       # tools/golden/plays_store.py: the plays file through its store, else a plain load (lean.py retired)

EXECUTION = ("attempts", "pressure", "deaths")           # the records of a match the third hash is made of, in the order the run writes them
VALUED = ("dmg_v_usual", "strip_value", "strip_right", "hex_right")      # the measures that rest on eventlayer_values.json (notes 45, the trial of the switch)
SIDES = ("own", "their")


def _sha(x): return hashlib.sha1(json.dumps(x, sort_keys=True).encode()).hexdigest()[:16]


def _split(rec):
    """A play's execution record in two: (all but the valued measures, the valued measures), each side and its first seconds (`first`) alike."""
    plain, valued = {}, {}
    for k, v in rec.items():
        if k in SIDES and isinstance(v, dict):
            plain[k] = {m: q for m, q in v.items() if m not in VALUED}; valued[k] = {m: q for m, q in v.items() if m in VALUED}
        elif k == "first" and isinstance(v, dict):
            a, b = _split(v); plain[k] = a; valued[k] = b
        else: plain[k] = v
    return plain, valued


def _by_key(recs):
    """{measure: [(play id, side, value) ...]} over the records given: the material of `measures_by_key`."""
    out = collections.defaultdict(list)
    for pid, rec in recs.items():
        for side in SIDES:
            for m, q in ((rec.get(side) or {}) if isinstance(rec.get(side), dict) else {}).items(): out[m].append((pid, side, q))
    return out


def digest(path, values=None):
    D = plays_store.load(path)                              # through the store beside the file, else a plain load (tools/golden/plays_store.py)
    hs = lambda txt: hashlib.sha1(json.dumps(sorted(txt)).encode()).hexdigest()[:16]
    h = lambda rows: hs([json.dumps(r, sort_keys=True) for r in rows])
    plays, recs = collections.defaultdict(list), collections.defaultdict(list)
    for p in D["plays"]: plays[p["id"].split("-")[0] if "rid" not in p else p["rid"]].append({k: v for k, v in p.items() if k != "id"})
    # a moment record kept as the text it is hashed by, made as it is read (`dict` of a store's handle fetches every field; the same text as a plain
    # load's record), so the records are never all held parsed
    for r in D["records"]: recs[r["rid"]].append(json.dumps(r if isinstance(r, dict) else dict(r), sort_keys=True))
    out, keys = {}, collections.defaultdict(list)
    for rid in sorted(D["matches"]):
        P = plays.get(rid) or plays.get(rid[:8]) or []
        out[rid] = {"plays": len(P), "plays_hash": h(P), "moments": len(recs.get(rid, [])), "moments_hash": hs(recs.get(rid, []))}
        X = (D.get("flag_cost") or {}).get(rid)             # what the run keeps beside the plays of the match: a match with none (no hall read) has no third hash
        if X is not None:
            out[rid].update(execution=sum(len(X.get(k) or ()) for k in EXECUTION), execution_hash=hashlib.sha1(json.dumps([X.get(k) for k in EXECUTION], sort_keys=True).encode()).hexdigest()[:16])
            M = X.get("execution")
            if M is not None:                               # the fourth hash: the per-play execution measures
                parts = {pid: _split(rec) for pid, rec in M.items() if isinstance(rec, dict)}
                out[rid].update(measures=len(parts), measures_hash=_sha({pid: a for pid, (a, _) in parts.items()}), valued_hash=_sha({pid: b for pid, (_, b) in parts.items()}))
                for m, rows in _by_key({f"{rid}:{pid}": rec for pid, rec in M.items() if isinstance(rec, dict)}).items(): keys[m].extend(rows)
    by_key = {m: _sha(sorted(rows, key=lambda r: (r[0], r[1]))) for m, rows in sorted(keys.items())}
    vh = hashlib.sha1(open(values, "rb").read()).hexdigest()[:16] if values else None
    return out, by_key, vh


if __name__ == "__main__":
    a = sys.argv[1:]
    values = None
    if "--values" in a:
        i = a.index("--values"); values = a[i + 1] if len(a) > i + 1 else None; del a[i:i + 2]
        if not values or not __import__("os").path.exists(values): print(f"--values: no file {values}"); sys.exit(2)      # R-460
    if len(a) == 3 and a[0] == "make":
        d, by_key, vh = digest(a[1], values)
        json.dump({"about": "One hash of each match's plays, moments, execution records (kill attempts, pressure attempts, deaths) and per-play execution measures (all but the valued four, and the valued four), "
                            "from the last run kept as the yardstick, with one hash a measure over every match and the hash of the values file the valued measures rest on: tools/golden/digest.py.",
                   "values_hash": vh, "measures_by_key": by_key, "matches": d}, open(a[2], "w"), indent=0)
        print(f"digest of {len(d)} matches, {sum(v['plays'] for v in d.values()):,} plays, {sum(v['moments'] for v in d.values()):,} moments, {sum(v.get('execution', 0) for v in d.values()):,} execution records, "
              f"{sum(v.get('measures', 0) for v in d.values()):,} plays' execution measures ({len(by_key)} measures; values file {vh or 'not given'}): {a[2]}")
    elif len(a) in (3, 4) and a[0] == "check" and a[3:] in ([], ["--batch"]):
        batch = a[3:] == ["--batch"]
        (new, nkeys, nvh), O = digest(a[1], values), json.load(open(a[2]))
        old, okeys, ovh = O["matches"], O.get("measures_by_key") or {}, O.get("values_hash")
        both = [r for r in new if r in old]
        dp = [r for r in both if (new[r]["plays"], new[r]["plays_hash"]) != (old[r]["plays"], old[r]["plays_hash"])]
        dm = [r for r in both if (new[r]["moments"], new[r]["moments_hash"]) != (old[r]["moments"], old[r]["moments_hash"])]
        seen = [r for r in both if "execution_hash" in old[r] and "execution_hash" in new[r]]
        dx = [r for r in seen if new[r]["execution_hash"] != old[r]["execution_hash"]]
        mseen = [r for r in both if "measures_hash" in old[r] and "measures_hash" in new[r]]
        dmx = [r for r in mseen if (new[r]["measures"], new[r]["measures_hash"]) != (old[r]["measures"], old[r]["measures_hash"])]
        dvx = [r for r in mseen if new[r]["valued_hash"] != old[r]["valued_hash"]]
        moved = [m for m in sorted(set(nkeys) | set(okeys)) if nkeys.get(m) != okeys.get(m)] if okeys else []
        values_moved = bool(nvh and ovh and nvh != ovh)
        values_known = bool(nvh and ovh)
        print(f"{len(both)} matches compared ({sum(new[r]['plays'] for r in both):,} plays); {len(new) - len(both)} in this run and not in the digest, {len([r for r in old if r not in new])} in the digest and not in this run")
        print(f"plays differ in {len(dp)} matches" + (": " + ", ".join(f"{r[:8]} ({old[r]['plays']} to {new[r]['plays']})" for r in dp[:20]) if dp else "") + f"; moments differ in {len(dm)}" + (": " + ", ".join(r[:8] for r in dm[:20]) if dm else ""))
        print(f"execution records (kill attempts, pressure attempts, deaths) differ in {len(dx)} of the {len(seen)} matches both hold them for" + (": " + ", ".join(r[:8] for r in dx[:20]) if dx else "")
              + (f"; {len(both) - len(seen)} not compared: the digest was made before it held them (make it again)" if len(seen) < len(both) else "")
              + ("; not failing: this run takes a batch in, and the usual rank of a prot moves with the matches that count (R-906)" if batch and dx else ""))
        print(f"execution measures (all but {', '.join(VALUED)}) differ in {len(dmx)} of the {len(mseen)} matches both hold them for" + (": " + ", ".join(r[:8] for r in dmx[:20]) if dmx else "")
              + (f"; {nm} not compared: the digest was made before it held them (make it again)" if (nm := sum(1 for r in both if "measures_hash" in new[r] and "measures_hash" not in old[r])) else "")
              + ("; not failing: this run takes a batch in (R-906)" if batch and dmx else ""))
        print(f"the valued measures ({', '.join(VALUED)}) differ in {len(dvx)} of the {len(mseen)}" + (": " + ", ".join(r[:8] for r in dvx[:20]) if dvx else "")
              + ("" if not dvx else "; not failing: the values file they rest on differs from the digest's (data/benchmarks/eventlayer_values.json, written by the last Train batch)" if values_moved
                 else "; not failing: this run takes a batch in (R-906)" if batch
                 else "; the values file is the digest's, so they moved for another cause" if values_known
                 else "; the values file was not given to both the digest and this check, so the cause is not known"))
        if moved: print(f"measures whose values moved, over every match: {', '.join(moved)}")
        fail = dp or dm or (dx and not batch) or (dmx and not batch) or (dvx and not batch and not values_moved)
        sys.exit(1 if fail else 0)
    else:
        print(__doc__)
        sys.exit(2 if a else 0)      # arguments it cannot read are no check that passed (R-460)
