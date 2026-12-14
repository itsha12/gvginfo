"""Tables for the Lord question (co-ordinator 11's brief, items 1 to 4) over the Lane pass's lord_q.json, beside the count's lord_count.json and the
print's lord_cover.json.gz.   python lord_q_read.py <lord_q.json> <lord_count.json> <lord_cover.json.gz>      (repository root)

Fixed before the data was read (the cut-offs are this count's; none tried after seeing a result):
  RACE (item 1)   the defenders' team is on the pushers' Lord at the same time, a base race. Two readings, both given:
                  at the first second: a defender away from home hits the pushers' Lord within 15 s either side of t0;
                  over the push: the defenders' team has an on-Lord stretch (any size) on the pushers' Lord overlapping the push.
  AT THE START (item 2)  can answer at t0 = four or more defenders alive at t0, OR a defender dead at t0 and the next base res comes before the
                  Lord can die. The Lord can die at t0 + (his health at t0, gvg.report's estimate) / (a pace). The pace is measured on the 677
                  kills themselves: Lord damage over the stretch's seconds; the median (the usual push) and the upper quartile (a fast push).
  SPLIT (item 3)  the engine's split reading (`jobs.split_plays`, its players second by second): at the push's first second (its 2 s step, or the
                  next) the pushing team has a told split of three or fewer players, and one or more of the players who hit the Lord in the first
                  30 s are on it. Beside it: the share of the push's 2 s steps on which a split of three or fewer holds a player then on the Lord.
"""
import collections, gzip, json, statistics, subprocess, sys

Q = json.load(open(sys.argv[1]))
C = json.load(open(sys.argv[2]))
L = json.load(gzip.open(sys.argv[3]))
TK = json.loads(subprocess.check_output(["git", "show", "origin/main:data/tolkano_ids.json"]).decode("utf-8"))["matches"]
cl = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
link = lambda rid, t: ((TK.get(rid) or {}).get("url") or f"(no Tolkano game; gvg.report {rid})") + f" at {cl(t)}"

err = {k: v for k, v in Q.items() if "error" in v or "no_hall" in v}
print("pass games", len(Q), "errors", len(err), list(err.items())[:3])
# join to the count's rows
cnt = {(rid, s["team"], s["t0"]): s for rid, g in C.items() for s in g["stretches"]}
rows = []
for rid, g in Q.items():
    if rid in err: continue
    for s in g["stretches"]:
        c = cnt.get((rid, s["team"], s["t0"]))
        if c is None: print("NOT IN THE COUNT", rid, s["team"], cl(s["t0"])); continue
        s = dict(s, rid=rid, game=" v ".join(g["teams"]), c=c)
        rows.append(s)
print("rows", len(rows), "of the count's", len(cnt), "; kills", sum(s["killed"] for s in rows), "visits", sum(not s["killed"] for s in rows))
miss = set(cnt) - {(s["rid"], s["team"], s["t0"]) for s in rows}
print("count rows not in the pass", len(miss), sorted(miss)[:5])
for s in rows:
    if s["killed"] != s["c"]["killed"]: print("KILLED DIFFERS", s["rid"], s["team"], cl(s["t0"]))
    c = s["c"]
    s["answer"] = c["alive"] >= 4 or bool(c["came"]) or bool(c["res"])
    D = s["defenders"]
    s["alive"] = sum(d["alive"] for d in D)
    if s["alive"] != c["alive"]: print("ALIVE DIFFERS", s["rid"], s["team"], cl(s["t0"]), s["alive"], c["alive"])
    s["away"] = [d for d in D if d["alive"] and d["whose"] != "own"]
    s["race_t0"] = any(d["lord_near"] for d in s["away"])
    s["race_any"] = bool(s["race"])
    s["race_floor"] = any(r["peak30"] >= 10 for r in s["race"])
    s["away_in_their_base"] = sum(1 for d in s["away"] if d["whose"] == "pushers" and d["kind"] in ("pit", "base"))
    sz = [x["size"] for x in s["split_t0"] if x["on_it"]]
    s["split3"] = bool(sz) and min(sz) <= 3
    s["split_any"] = bool(sz)
    ss = s["split_steps"]; s["split3_share"] = ss["small"] / ss["n"] if ss["n"] else 0

K = [s for s in rows if s["killed"]]; V = [s for s in rows if not s["killed"]]
print(f"\nITEM 1. A base race: the defenders' players away from home on the pushers' Lord")
for name, X in (("kills", K), ("visits", V)):
    A = [s for s in X if s["answer"]]
    print(f"  {name}: {len(X)}; can answer (the count) {len(A)}")
    print(f"    away defenders at the start (of those who can answer): {sum(len(s['away']) for s in A)} in {sum(1 for s in A if s['away'])} pushes; "
          f"in the pushers' pit or base {sum(s['away_in_their_base'] for s in A)} in {sum(1 for s in A if s['away_in_their_base'])} pushes")
    for k, lab in (("race_t0", "an away defender hits the pushers' Lord within 15 s of the start"), ("race_floor", "the defenders' team has a floor stretch on the pushers' Lord overlapping"),
                   ("race_any", "the defenders' team hits the pushers' Lord at all during the push (any stretch)")):
        n = sum(s[k] for s in A)
        print(f"    {lab}: {n}; can answer with these taken out: {len(A) - n}")
    # with the race read as at the start, what is left of four or more alive and of 'four or more alive not on the other Lord'
    a4 = [s for s in A if s["alive"] >= 4]
    a4n = [s for s in a4 if s["alive"] - sum(1 for d in s["away"] if d["lord_near"]) >= 4]
    print(f"    four or more alive: {len(a4)}; four or more alive and not hitting the pushers' Lord at the start: {len(a4n)}")
    print(f"    four or more AT HOME at the start: {sum(1 for s in X if sum(1 for d in s['defenders'] if d['alive'] and d['whose'] == 'own' and d['kind'] in ('pit','base','front door','back door','front footies','back footies')) >= 4)}")
    print("    where the away defenders stand at the start (all pushes of the kind):", collections.Counter((d["whose"], d["kind"]) for s in X for d in s["away"]).most_common(12))

print(f"\nITEM 2. Can answer read at the first second only")
pace = sorted(s["dmg"] / max(s["t1"] - s["t0"] + 1, 1) for s in K)
pmed, pq3 = statistics.median(pace), statistics.quantiles(pace, n=4)[2]
print(f"  Lord damage per second over the 677 kills: median {pmed:.1f}, upper quartile {pq3:.1f}; Lord's health at t0 known in {sum(1 for s in rows if s['lord_hp'])} of {len(rows)}")
for name, X in (("kills", K), ("visits", V)):
    for pn, pv in (("median pace", pmed), ("fast pace", pq3)):
        cnts = collections.Counter()
        for s in X:
            a4 = s["alive"] >= 4
            dead = sum(not d["alive"] for d in s["defenders"])
            hp = s["lord_hp"][0] if s["lord_hp"] else None
            die_in = hp / pv if hp is not None else None
            res_first = dead > 0 and die_in is not None and s["res_in"] < die_in
            s[f"t0ans_{pn}"] = a4 or res_first
            cnts["4+ alive"] += a4; cnts["res due first"] += res_first; cnts["res due first, under 4 alive"] += res_first and not a4
            cnts["can answer"] += a4 or res_first; cnts["no health"] += hp is None
        print(f"  {name} ({len(X)}), {pn} ({pv:.1f}/s): can answer at the start {cnts['can answer']}, cannot {len(X) - cnts['can answer']}; "
              f"of which 4+ alive {cnts['4+ alive']}, a base res due before the Lord can die {cnts['res due first']} ({cnts['res due first, under 4 alive']} with under four alive); no Lord health {cnts['no health']}")
    c = collections.Counter((s["answer"], s["t0ans_median pace"]) for s in X)
    print(f"    against the count's reading (outcome): both answer {c[(True, True)]}, count only {c[(True, False)]}, start only {c[(False, True)]}, neither {c[(False, False)]}")
    print(f"    median length: answer at start {statistics.median([s['t1']-s['t0']+1 for s in X if s['t0ans_median pace']] or [0])} s, not {statistics.median([s['t1']-s['t0']+1 for s in X if not s['t0ans_median pace']] or [0])} s")

print(f"\nITEM 3. Splits of three or fewer (the engine's split reading)")
for name, X in (("kills", K), ("visits", V)):
    print(f"  {name} ({len(X)}): at the first second a told split holds a hitter: {sum(s['split_any'] for s in X)}; of three or fewer: {sum(s['split3'] for s in X)}; "
          f"half or more of the push's steps under a split of three or fewer holding a player on the Lord: {sum(s['split3_share'] >= 0.5 for s in X)}")
    print("    split sizes at the start:", dict(sorted(collections.Counter(min(x['size'] for x in s['split_t0'] if x['on_it']) for s in X if s['split_any']).items())))
    print("    of the split-of-three-or-fewer pushes, defenders alive at the start:", dict(sorted(collections.Counter(s["alive"] for s in X if s["split3"]).items())))
    print("    pushers' players hitting the Lord in the first 30 s, all pushes:", dict(sorted(collections.Counter(len(s["hitters"]) for s in X).items())))

print(f"\nITEM 4. Visits by a split of three or fewer with all eight defenders alive")
cand = [s for s in V if s["split3"] and s["alive"] == 8]
print(f"  {len(cand)} visits")
for s in sorted(cand, key=lambda s: (-(s["peak30"]), s["game"]))[:25]:
    sp = [x for x in s["split_t0"] if x["on_it"]]
    print(f"  {s['game']}: {s['team']} on {s['foe']}'s Lord {cl(s['t0'])} to {cl(s['t1'])}, peak {s['peak30']} hits/30 s, damage {s['dmg']}, hitters {s['hitters']}; "
          f"split {sp[0]['name']} size {sp[0]['size']}, defenders on it {sp[0]['defenders']}; home at start {sum(1 for d in s['defenders'] if d['whose']=='own')}; "
          f"race {s['race_any']}; {link(s['rid'], s['t0'])}  [{s['rid']}]")

# the cases
print("\nTHE CASES")
for team, foe, t0 in (("hold", "Fun", 681), ("Men", "BcS", 896), ("chic", "DUM", 1060)):
    s = next(s for s in rows if s["team"] == team and s["foe"] == foe and s["t0"] == t0)
    print(f"  {s['game']} {team} {cl(t0)}-{cl(s['t1'])}: alive {s['alive']}, away {[(d['role'], d['whose'], d['kind'], d['lord_near']) for d in s['away']]}, race {s['race']}, "
          f"res in {s['res_in']}, Lord {s['lord_hp']}, at start (median) {s['t0ans_median pace']} (fast) {s['t0ans_fast pace']}, split3 {s['split3']} {s['split_t0']}")

print("\nITEM 2, BOUND: where gvg.report has no health for the Lord at t0, read him as at full health (the most time a res could have; a bound, not an estimate)")
for name, X in (("kills", K), ("visits", V)):
    for pn, pv in (("median pace", pmed), ("fast pace", pq3)):
        n = res = 0
        for s in X:
            dead = sum(not d["alive"] for d in s["defenders"])
            hp = s["lord_hp"][0] if s["lord_hp"] else 1680
            r = dead > 0 and s["res_in"] < hp / pv
            n += (s["alive"] >= 4) or r; res += r and s["alive"] < 4
        print(f"  {name} ({len(X)}), {pn}: can answer at the start {n}, cannot {len(X) - n} (res due first with under four alive: {res})")
print("\nITEM 3, the split-of-three-or-fewer pushes that are also a base race (any hit on the pushers' Lord during):",
      {name: sum(s['split3'] and s['race_any'] for s in X) for name, X in (("kills", K), ("visits", V))})
print("ITEM 4 candidates with no race and four or more defenders on their own ground at the start:",
      sum(1 for s in V if s["split3"] and s["alive"] == 8 and not s["race_any"]))
