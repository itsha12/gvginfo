"""The price's known faults, each read at its own spot (list C of the next fit's preparation; R-1049: a fault is judged by whether a team said to be at
80% wins about 80% of the time in that spot). It reads a price already written (a series file of model.py candidates, or the win model's series of
record): it fits nothing, changes nothing and takes no match in.

  python3 tools/golden/price_faults.py spots <out.json> [--ids id,id,...] [--first n] [--jobs j]
      The second each team stands in each spot, for every counted match: the engine's own readings, no price in them. Once for all prices.
  python3 tools/golden/price_faults.py read <spots.json> --price "<name>=<series.json.gz>" [--price ...] [--json <out.json>]
      For every price and spot: what it said, how often the team won, and the gap with a 90% range from drawing whole matches again (model._range); the
      same by what it said (the 80% test) and by month. A spot in under 30 matches gets no verdict. Every price is read on the same readings.

Only readings before the match's result are read (Moments.over), every 5 s, on the mended count of the living (features.mend_living). The team named is
the one in the spot; a reading at which both teams are in it says nothing of either and is left out, counted. A reading the engine cannot place is
counted as not read (R-460). The spots:
  C1   a backline monk dead and no res in a living team mate's hands (features._no_res_monks); beside it, dead with a res in hand
  C2   a backline monk down 30 to 60 s
  C3   a death with the base res 20 s or less away, from the death to the res
  C4   the 60 s after a second (or later) death of the same player; the 60 s after a death at -16% morale or worse
  C5, C6, C9   not read yet: they wait for round 12's records of splits, of a flag in hand and of the runs. The report says so each time.
  C7   a boost no flag can stop, in a match where a Lord was not seen; beside it, where both were
  C8   a step of 15 points or more in 5 s with no death near: counted, by what else happened in it (the rules of docs/opus/price-steps-1.md)
  C10  four or fewer alive with the other team in the pit, from the fall to the base res, by the pit NPCs left (facts3.four_or_fewer)
  C11  a team held in its base (jobs.pinned), from the second the stretch is long enough to be one
  C12  a Lord with under 30 s left at the damage standing at him, his knights and Bodyguard dead (features._lord_kill_s)
The windows of C4 (60 s) and C12 (30 s) are Claude's; the others are the list's or the engine's.

Lives outside tools/replay_analysis/: a file there is part of the measurement cache's key."""
import bisect, collections, json, os, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(REPO, "tools", "replay_analysis"))
STEP = 5
AFTER_DEATH_S, LORD_LEFT_S, RES_NEAR_S = 60, 30, 20
STEP_POINTS, STEP_BEFORE_S, STEP_AFTER_S, STEP_LEFT_S = 15, 10, 5, 90        # price-steps-1.md's own rules
THIN = 30
SPOTS = ("C1 a monk down, no res in hand", "C1 beside: a monk down, a res in hand", "C2 a monk down 30 to 60 s", "C3 a death, the base res 20 s or less away",
         "C4 a second death of the same player", "C4 a death at -16% or worse", "C7 a certain boost, a Lord not seen", "C7 beside: a certain boost, both Lords seen",
         "C10 four or fewer, enemy in the pit, 0 or 1 pit NPC", "C10 four or fewer, enemy in the pit, 2 or 3 pit NPCs", "C10 four or fewer, enemy in the pit, 4 or more pit NPCs",
         "C11 held in its base", "C12 the Lord about to die")
WAITS = {"C5 an undefended split": "waits for round 12's splits (their ways and ends, who is on one)", "C6 a runner on his way home, or out again": "waits for round 12's flag in hand",
         "C9 a team driven home": "waits for round 12's runs (falling back as a stored mark)"}
BANDS = ((0, 20), (20, 40), (40, 60), (60, 80), (80, 100.01))


def spots_of(rid):
    """One match's spots: {won, month, over, spots: {name: {team: [reading, ...]}}, not_read, deaths, npc_deaths, res, boosts, certain}."""
    import common, facts3, features as F, jobs
    from replaylib import Match
    from state import GameState
    from scoreboard import Scoreboard
    from moments import Moments
    st = F.mend_living(GameState(Match.from_branch(rid))); sb = Scoreboard(st); m = st.m
    ends = {tm: {a: sorted(u for u in st.death_times.get(a, ()) if u >= 0) for a in st.players[tm]} for tm in st.teams}
    M = Moments(st, sb); over = M.over
    win = (m.o["meta"].get("result") or {}).get("winning_team_id")
    if win not in (1, 2): return rid, {"left_out": "no winner recorded"}
    S = {n: {m.tag[tm]: set() for tm in st.teams} for n in SPOTS}; nr = collections.Counter()
    put = lambda n, tm, lo, hi: S[n][m.tag[tm]].update(i for i in range(max(0, -int(-lo // STEP)), int(min(hi, over - 1) // STEP) + 1) if lo <= i * STEP <= hi)      # every reading from lo to hi, before the result
    certain, low, pins = [], facts3.four_or_fewer(M), jobs.pinned(M)
    for tm in st.teams:
        for a, L in ends[tm].items():
            for k, td in enumerate(L):
                if td >= over: continue
                res = st.next_res(td)
                if res - td <= RES_NEAR_S: put(SPOTS[3], tm, td, res - 0.1)
                if k: put(SPOTS[4], tm, td, td + AFTER_DEATH_S)
                before = [n for u, n in st.dp_ev.get(a, []) if u < td - 0.05]
                if before and before[-1] <= -16: put(SPOTS[5], tm, td, td + AFTER_DEATH_S)
        for x in low:
            if x["tm"] == tm and x["foe_already_in_our_pit"]: put(SPOTS[8 + ("none or one", "two or three", "four or more").index(x["own_pit_npcs_band"])], tm, x["t"], x["base_res"] - 0.1)
        for k, a0, b0 in pins:
            if k == tm: put(SPOTS[11], tm, a0 + jobs.PINNED_S, b0)
    mk = {tm: F._monks(sb, tm) for tm in st.teams}
    for i in range((max(over, 1) - 1) // STEP + 1):
        t = i * STEP; s = sb.at(t)
        for tm in st.teams:
            dead = [a for a in mk[tm] if not st.alive(a, t)]
            if dead:
                r = F._res_team(sb, tm, t)
                if r is None: nr["C1: a monk down, whether a res is in hand not read"] += 1
                else: S[SPOTS[1] if r else SPOTS[0]][m.tag[tm]].add(i)
                for a in dead:
                    j = bisect.bisect_right(ends[tm][a], t)
                    if j and 30 <= t - ends[tm][a][j - 1] <= 60: S[SPOTS[2]][m.tag[tm]].add(i)
            if F._boost_certain(s, sb, tm) == 1:
                S[SPOTS[6] if not (s[m.tag[1]]["lord_damage_observed"] and s[m.tag[2]]["lord_damage_observed"]) else SPOTS[7]][m.tag[tm]].add(i)
                certain.append(i)
            k = F._lord_kill_s(sb, tm, t)
            if k is None: nr["C12: the Lord's seconds not read"] += 1
            elif k < LORD_LEFT_S and s[m.tag[tm]]["lord_exposed"]: S[SPOTS[12]][m.tag[tm]].add(i)
    return rid, {"teams": [m.tag[1], m.tag[2]], "won": m.tag[win], "month": common.period(rid), "over": over, "readings": (max(over, 1) - 1) // STEP + 1,
                 "spots": {n: {k: sorted(v) for k, v in d.items() if v} for n, d in S.items() if any(d.values())}, "not_read": dict(nr),
                 "deaths": sorted(round(u, 1) for tm in st.teams for L in ends[tm].values() for u in L if u < over),
                 "npc_deaths": sorted(round(u, 1) for a, u in st.npc_dead.items() if u < over), "res": [r for r in st.res_marks(over, 0)],
                 "boosts": sorted(round(b, 1) for tm in st.teams for b in F._boost_ticks(sb)[tm] if b < over),
                 "certain_from": sorted(i for i in set(certain) if i - 1 not in certain)}


def _job(rid):
    try: return spots_of(rid)
    except Exception as e: return rid, {"error": f"{type(e).__name__}: {e}"}


def spots(out, ids=None, first=None, jobs=1):
    import common, model
    from integrity import usable
    allr = usable([m for b in model.batches() for m in b["matches"]])
    if ids: allr = [r for r in allr if any(r.startswith(x) for x in ids)]
    if first: allr = allr[::max(1, len(allr) // first)][:first]
    if not allr: raise SystemExit("price_faults: no counted match to read (R-460)")
    if jobs > 1:
        with common.pool(jobs) as p: res = dict(p.map(_job, allr))
    else: res = dict(_job(r) for r in allr)
    bad = {r: v["error"] for r, v in res.items() if "error" in v}
    json.dump({"about": "The spots of the price's known faults (tools/golden/price_faults.py): for each team the readings (every 5 s) at which it stands in each.",
               "step": STEP, "matches": {r: v for r, v in res.items() if "error" not in v}}, open(out, "w"), separators=(",", ":"))
    print(f"spots: {len(res) - len(bad)} matches: {out}")
    if bad: raise SystemExit(f"price_faults: {len(bad)} matches stopped (R-460): " + "; ".join(f"{r[:8]} {e}" for r, e in list(bad.items())[:5]))


def _chances(series, rid, v):
    """{team: chances before the result}, the two made to add to 100 (model.mirrored), and the readings both hold."""
    import numpy as np, model
    S = series.get(rid)
    if S is None: return None
    n = v["readings"]; P = {}
    for k in v["teams"]:
        x = [np.nan if q is None else q for q in S[k]][:n]
        if len(x) < n - 2: raise ValueError(f"{rid}: the price holds {len(x)} readings of {k} and the match {n} before its result (R-460)")
        P[k] = np.array(x + [np.nan] * (n - len(x)), float)
    a, b = v["teams"]
    return dict(zip((a, b), model.mirrored(P[a], P[b])))


def read(path, prices, out_json=None):
    import numpy as np, model
    d = json.load(open(path))["matches"]
    left = collections.Counter(v["left_out"] for v in d.values() if "left_out" in v); d = {r: v for r, v in d.items() if "left_out" not in v}
    series = {n: model.load_series(p) for n, p in prices.items()}
    ids = [r for r in d if all(r in s for s in series.values())]
    if not ids: raise SystemExit("price_faults: no match of the spots is in every price (R-460)")
    P = {n: {r: _chances(s, r, d[r]) for r in ids} for n, s in series.items()}
    months = sorted({d[r]["month"] for r in ids if d[r]["month"]})
    res = {"matches": len(ids), "not_in_every_price": len(d) - len(ids), "left_out": dict(left), "prices": {}, "waits": WAITS,
           "not_read": dict(sum((collections.Counter(d[r]["not_read"]) for r in ids), collections.Counter()))}
    print(f"The price at its known faults: {len(ids):,} matches, read before the result only" + (f"; {len(d) - len(ids)} not in every price" if len(d) > len(ids) else "") + (f"; left out {dict(left)}" if left else "") + ".")
    print("Gap = the share of readings whose team won, less what the price said of that team: below nought, the price is too kind to a team in the spot. 90% range from drawing matches again.")
    for n in prices:
        R = res["prices"][n] = {"spots": {}, "steps": None}
        print(f"\n## {n}\n| Spot | Matches | Readings | Said | Won | Gap (90% range) | Verdict | " + " | ".join(f"said {int(a)} to {min(int(b), 100)}" for a, b in BANDS) + " | " + " | ".join(months) + " |")
        print("|" + "---|" * (7 + len(BANDS) + len(months)))
        for sp in SPOTS:
            K, p, w, mo, both = [], [], [], [], 0
            for k, r in enumerate(ids):
                at = d[r]["spots"].get(sp) or {}
                sets = [set(at.get(t, ())) for t in d[r]["teams"]]; two = sets[0] & sets[1]; both += len(two)
                for t, s in zip(d[r]["teams"], sets):
                    for i in sorted(s - two): K.append(k); p.append(P[n][r][t][i]); w.append(t == d[r]["won"]); mo.append(d[r]["month"])
            K, p, w, mo = np.array(K, int), np.array(p, float), np.array(w, float), np.array(mo, object)
            ok = np.isfinite(p); K, p, w, mo = K[ok], p[ok], w[ok], mo[ok]
            g = model._range(K, p, w) if len(K) else None
            part = lambda q: model._range(K[q], p[q], w[q]) if len(K) and q.any() else None
            bands = [part((p >= a) & (p < b)) for a, b in BANDS]; by = {x: part(mo == x) for x in months}
            R["spots"][sp] = {"all": g, "by_said": {f"{int(a)} to {min(int(b), 100)}": v for (a, b), v in zip(BANDS, bands)}, "by_month": by, "both_teams_in_it": both, "readings_no_price": int((~ok).sum())}
            if g is None: print(f"| {sp} | 0 | 0 | | | not met in these matches | |" + " |" * (len(BANDS) + len(months))); continue
            v = "thin: too few matches to say" if g["matches"] < THIN else "too kind" if g["hi"] < 0 else "too harsh" if g["lo"] > 0 else "not told apart from right"
            cell = lambda x: "" if x is None else f"{x['said']:.0f}, won {x['won']:.0f} ({x['matches']})"
            print(f"| {sp} | {g['matches']} | {g['readings']:,} | {g['said']:.1f} | {g['won']:.1f} | {g['gap']:+.1f} ({g['lo']:+.1f} to {g['hi']:+.1f}) | {v} | " + " | ".join(cell(x) for x in bands) + " | " + " | ".join(cell(by[x]) for x in months) + " |")
        C, games, worst = collections.Counter(), set(), []
        for r in ids:
            v = d[r]; a, b = v["teams"]; q = P[n][r][a]
            inside = lambda L, lo, hi: bisect.bisect_right(L, hi) > bisect.bisect_right(L, lo)
            for i in range(len(q) - 1):
                x = q[i + 1] - q[i]; t = i * STEP; u = t + STEP
                if not np.isfinite(x) or abs(x) < STEP_POINTS or v["over"] - u < STEP_LEFT_S or inside(v["deaths"], t - STEP_BEFORE_S, u + STEP_AFTER_S): continue
                why = [w_ for w_, on in (("a pit NPC or the Bodyguard died", inside(v["npc_deaths"], t - STEP, u)), ("the base res", inside(v["res"], t - STEP, u)), ("a boost landed", inside(v["boosts"], t - STEP, u)),
                                         ("a boost became certain", i + 1 in v["certain_from"]), ("from 26:00", u >= 1560)) if on]
                C["all"] += 1; games.add(r); worst.append((round(abs(float(x)), 1), r, t, a if x < 0 else b))
                for w_ in why or ["none of these"]: C[w_] += 1
        worst.sort(reverse=True)
        R["steps"] = {"count": C["all"], "matches": len(games), "with": {k: c for k, c in C.items() if k != "all"}, "largest": worst[:10]}
        print(f"\nC8: {C['all']} steps of {STEP_POINTS} points or more in {STEP} s with no death near, in {len(games)} matches. With: " + ("; ".join(f"{k} {c}" for k, c in C.most_common() if k != "all") or "none") + ".")
        for x, r, t, tm in worst[:5]: print(f"  {x:.0f} points off {tm} at {t // 60}:{t % 60:02d} https://gvg.report/report/{r}#map")
    print("\nNot read:"); [print(f"- {k}: {v}") for k, v in WAITS.items()]; [print(f"- {k}: {v:,} team-readings") for k, v in res["not_read"].items()]
    if out_json: json.dump(res, open(out_json, "w"), indent=1)
    return res


if __name__ == "__main__":
    a = sys.argv[1:]; opt = lambda k: a[a.index(k) + 1] if k in a else None
    if a[:1] == ["spots"] and len(a) > 1: spots(a[1], (opt("--ids") or "").split(",") if opt("--ids") else None, int(opt("--first") or 0) or None, int(opt("--jobs") or 1))
    elif a[:1] == ["read"] and len(a) > 1 and "--price" in a: read(a[1], dict(x.split("=", 1) for i, x in enumerate(a) if i and a[i - 1] == "--price"), opt("--json"))
    else: sys.exit(__doc__)
