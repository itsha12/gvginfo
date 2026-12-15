"""The checkpoint's coverage count and its first ledger (PLAN.md 12; R-913, R-919, R-958), read from a full run's output. It reads the files it is
given and nothing else (no replay, no engine module), so it runs on a trial's or a Train batch's artifacts in a chat or on GitHub.

    python3 tools/golden/coverage.py <plays.json[.gz]> <series.json[.gz]> [--top N] [--json <out.json>] [--md <out.md>] [--calibration <calibration.json>]

<plays.json>  the plays file of the run (`moments.py all`; the families artifact's plays.json.gz): its plays and its `flag_cost` records.
<series>      the win model's held-out series of the same run (`cases.py winmodel-series`; on the branch `winmodel-series`, named by LATEST): each
              team's chance every `step` s from 0:00, mirrored (the two add to 100).

The count (R-919's checkpoint count, PLAN 12): for each kind of play (`play` on the plays file), the seconds each team spends in it (the union of its
plays' windows, t0 to t1, inside the match), and the seconds in none: a team's seconds no play of its covers, and the seconds no play of either team
covers (a stand-off, a stretch nothing was called in: seconds no part of a report speaks of). A match's length is its series' (one reading a step);
a match with no series is read to its last play's end, and said. And how many plays of each kind carry an execution entry other than a death: an
entry of the run's execution records (`flag_cost[rid]`, below) of the play's own team inside its window; the other team's entries in the same window
are counted beside it (the mirror, R-912).

The first ledger (R-958: "Its count at a checkpoint becomes the ledger, in win points"; round 3 makes it add up, R-948): the movement of the chance
of winning, step by step, put where it happened: inside one moment's window (one play of either team covers the step's middle; by kind), inside more
than one (by the kinds together), inside none. A step's movement is the size of the change of one team's chance over the step (the two teams' moves
are the same size, the series being mirrored), so a step counts once a match. The largest "not explained" items are the stretches of steps inside no
window, cut into pieces of 30 s at most and ranked by the movement they hold, each with its match, its time and gvg.report's link: R-958's replacement for the grid's question (2).

The ledger by cause (ledger.py; job 2 of the price call, R-1003, R-1009) follows: the steady price's swings shared among the seven causes of the
price's parts (job 1, kept with the series) and filed under the plays that concern them, with coverage whole and by five minutes. It needs the series'
parts and the calibration the series was written under (`--calibration`, by default data/model/calibration.json). With a series without parts the
count and the first ledger are still written (--json, --md), and then it stops by name, saying the ledger by cause was not run (R-460).

The decisions count (R-913 at round 5's checkpoint; the grid's count read on item 12's record): from each match's `decisions` record
(`flag_cost[rid]["decisions"]["decisions"]`, `decisions.py`, stored behind `moments.R5_RECORDS["decisions"]`), the seconds each team spends in each
kind of decision (the union of its decisions' windows, t0 to t1, inside the match), the same for the branches of "after our cap" (what ended the
wait) and of "flag in a fight" (carried in, handed off, dropped), and the seconds in none: a team's seconds no decision of its covers, and the
seconds no decision of either team covers. An answer to a split with nobody sent has no window of its own (`window` False): it is counted as a
decision and adds no seconds. A match whose record holds no `decisions` is said by number; a run with the record in no match says the count was
not run, by name, at the top of its section (R-460). Read on the old groups wherever the record reads groups (item 9 rebuilds them).

What the first ledger is not: it does not say a moment's movement was caused by the moment, nor read faults (R-947's check does); a play's window is
the play's own t0 to t1, and a step inside two windows is not shared out. A record whose shape this script does not know stops it (R-460), and so does
a list of records under `flag_cost[rid]` named in neither EXEC_LISTS nor NOT_EXEC: a new list is placed in one of the two before the count runs (J7,
Fable Analysis 23; until then an unnamed list was read as execution entries and said, which is how `snares` and `split_holds` were counted in
measurement 6)."""
import collections, gzip, json, os, sys

EXEC_LISTS = ("attempts", "pressure", "triggers", "balled", "positions", "thrown", "fails", "caught",
              "flag_saves", "escapes", "split_targets", "runner_pushed", "snares")       # the execution records of a match other than its deaths (round 2's last four, where the run has them; snares: execution.snares, an input of execution.record)
NOT_EXEC = {"deaths", "plays", "execution", "runs", "duty", "even", "casting", "caught_by_player", "split_ticks", "flag_ends", "selfcheck", "flags",
            "opening", "res_spots", "flag_hands", "end_play", "untagged",      # kept beside the plays but not execution entries (a death is counted by the death)
            "split_holds", "energy", "excuse", "flag_moments", "res_clock", "series", "round2_checks",       # a split's stay or fall back (jobs.split_holds) and the match's other records
            "tested_after_cap", "tested_unplaced",                                                          # the tested calls (tested.add, ENGINE_NOTES 46): facts, read by nothing (R-496)
            "energy_pool", "resign", "easy_target_seconds", "attempts_by_team", "level_seconds", "level_windows", "flag_run_dp", "h1_spot",
            "stand_losses", "base_res_in_their_base", "build_kind",                                         # round 2's facts (energy.pool_record, facts.add; ENGINE_NOTES 47)
            "facts3",                                                                                        # round 3's facts (facts3.add; ENGINE_NOTES 48)
            "state", "job_stretch", "state_moments", "flag_holds", "flag_chain",                              # round 4's state, job stretches, state moments and flag chains (moments.round4, ENGINE_NOTES 49): stored, read by no play (R-496)
            "kill_terms", "decisions",                                                                      # round 5's stored records (killrate.py, decisions.py; ENGINE_NOTES 50, 51): read by the decisions count, not execution entries
            "r472_exclusion", "npc_balls", "split_defenders", "split_left", "two_groups", "two_group_splits", "added_splits", "told_split_facts", "run_door_check",      # round 11's stored records (second runners, balled NPCs, who comes to a split, when it left, a team in two groups): facts beside the plays, not execution entries
            "group_names", "fights_now", "main_team_moves", "fight_monks", "name_label"}                                                 # the rebuild's stored facts, no play reads them (moments.py: group_names and fights_now with GVG_FIGHT_BUILD, round 6 item 2 and the main-team rebuild step 2; main_team_moves with GVG_MAIN_BUILD, step 4): not execution entries
TIME_KEYS = ("t", "t0", "s", "at")
LINK = "https://gvg.report/report/{}#map"
ITEM_S = 30                                           # the longest "not explained" item: a stretch inside no window is cut into pieces this long


_LOADED = {}
def _load(path, plays=False):
    """A file read once. The plays file (`plays`) through its store when one sits beside it (tools/golden/plays_store.py: each match's record read
    part by part as the count walks the matches, under the store's budget; GVG_STORE=require stops if there is none, GVG_STORE=off reads it whole)."""
    if path not in _LOADED and plays and (os.environ.get("GVG_STORE") == "require" or (os.environ.get("GVG_STORE") != "off" and os.path.exists(path + ".store"))):
        import plays_store
        _LOADED[path] = plays_store.load(path)
    if path not in _LOADED:
        op = gzip.open if path.endswith(".gz") else open
        with op(path, "rt", encoding="utf-8") as fh: _LOADED[path] = json.load(fh)
    return _LOADED[path]


def mmss(t): t = int(round(t)); return f"{t // 60}:{t % 60:02d}"


def union(iv, lo, hi):
    """The seconds covered by the intervals, clipped to [lo, hi]."""
    tot, cur = 0.0, None
    for a, b in sorted((max(lo, a), min(hi, b)) for a, b in iv if b > lo and a < hi):
        if cur is None or a > cur[1]:
            if cur: tot += cur[1] - cur[0]
            cur = [a, b]
        else: cur[1] = max(cur[1], b)
    return tot + (cur[1] - cur[0] if cur else 0.0)


def _entry(rec, rid, key):
    """(time, team) of an execution entry: its time under t, t0, s or at; its team as `tm` (1 or 2) or `team` (the tag). Unknown: stop (R-460)."""
    t = next((rec[k] for k in TIME_KEYS if isinstance(rec.get(k), (int, float))), None)
    if t is None:            # a split target's time is its stretch [start, end] (round 2): read at its start, as measurement 6 read it
        t = next((rec[k][0] for k in TIME_KEYS if isinstance(rec.get(k), list) and len(rec[k]) == 2 and all(isinstance(x, (int, float)) for x in rec[k])), None)
    tm = rec.get("tm") if rec.get("tm") in (1, 2) else rec.get("team")
    if t is None or tm is None: raise SystemExit(f"coverage: {rid[:8]} `{key}`: an entry with no time or no team ({sorted(rec)[:12]}): the record's shape is not known here (R-460)")
    return float(t), tm


def run(plays_path, series_path, top=15):
    D, S = _load(plays_path, plays=True), _load(series_path)
    step, series = S.get("step") or 5, S.get("matches") or {}
    if not series: raise SystemExit("coverage: the series holds no match (R-460)")
    plays = collections.defaultdict(list)
    for p in D["plays"]: plays[p["rid"]].append(p)
    said = collections.Counter()

    secs = collections.defaultdict(lambda: collections.defaultdict(float))     # kind -> team side ("A" the team named first in the series, "B") -> seconds; summed over matches as "each team"
    kind_secs = collections.defaultdict(float); none_team = 0.0; none_both = 0.0; team_secs = 0.0; total = 0.0
    with_exec = collections.Counter(); with_their = collections.Counter(); n_plays = collections.Counter(); found_lists = collections.Counter()
    ledger = collections.Counter(); by_kind = collections.Counter(); by_pair = collections.Counter(); steps_n = collections.Counter()
    stretches = []
    dc = {"kind": collections.defaultdict(float), "branch": collections.defaultdict(float), "n": collections.Counter(), "nb": collections.Counter(),
          "none_team": 0.0, "none_both": 0.0, "team_secs": 0.0, "match_secs": 0.0, "matches": 0, "no_record": 0, "no_window": 0}

    for rid in sorted(D["matches"]):
        P = [p for p in plays.get(rid, []) if isinstance(p.get("t0"), (int, float)) and isinstance(p.get("t1"), (int, float))]
        said["plays with no window (t0, t1)"] += len(plays.get(rid, [])) - len(P)
        said[f"plays shorter than one step ({step} s), which cover a step only where its middle falls inside them"] += sum(1 for p in P if p["t1"] - p["t0"] < step)
        ser = series.get(rid)
        if ser:
            teams = list(ser)
            L = step * (min(len(v) for v in ser.values()) - 1)
        else:
            said["matches with no series (read to their last play's end; no ledger)"] += 1
            teams = list(dict.fromkeys(p["team"] for p in P)); L = max((p["t1"] for p in P), default=0)
        if L <= 0: said["matches of no length"] += 1; continue
        mt = (D["matches"][rid] or {}).get("teams") or []
        tag_of = {i + 1: (t.get("tag") if isinstance(t, dict) else t) for i, t in enumerate(mt[:2])}      # the match's teams in order: team 1, team 2
        for p in P:
            if p.get("tm") in (1, 2) and tag_of.get(p["tm"]) not in (None, p["team"]): raise SystemExit(f"coverage: {rid[:8]}: team {p['tm']} is {tag_of[p['tm']]} in the match's list and {p['team']} on a play (R-460)")
            if p.get("tm") in (1, 2): tag_of[p["tm"]] = p["team"]
        # the count: seconds in each kind, each team, and in none
        total += L
        for tm_tag in teams:
            mine = [p for p in P if p.get("team") == tm_tag]
            team_secs += L
            none_team += L - union([(p["t0"], p["t1"]) for p in mine], 0, L)
            for kind in {p["play"] for p in mine}:
                kind_secs[kind] += union([(p["t0"], p["t1"]) for p in mine if p["play"] == kind], 0, L)
        none_both += L - union([(p["t0"], p["t1"]) for p in P], 0, L)
        _decisions_count(dc, ((D.get("flag_cost") or {}).get(rid) or {}).get("decisions"), L, rid)
        # execution entries other than a death inside each play's window
        X = (D.get("flag_cost") or {}).get(rid) or {}
        ents = []
        for key, v in X.items():
            if key in NOT_EXEC or not isinstance(v, list) or not v or not isinstance(v[0], dict): continue
            if key not in EXEC_LISTS: raise SystemExit(f"coverage: {rid[:8]} `{key}`: a list of records named in neither EXEC_LISTS nor NOT_EXEC: place it in one before the count runs (R-460)")
            found_lists[key] += 1
            for rec in v:
                t, tm = _entry(rec, rid, key)
                ents.append((t, tag_of.get(tm, tm) if isinstance(tm, int) else tm, key))
        for p in P:
            n_plays[p["play"]] += 1
            inside = [e for e in ents if p["t0"] <= e[0] <= p["t1"]]
            if any(e[1] == p["team"] for e in inside): with_exec[p["play"]] += 1
            if any(e[1] != p["team"] for e in inside): with_their[p["play"]] += 1
        # the ledger
        if not ser: continue
        a = ser[teams[0]]
        cur = None
        for k in range(len(a) - 1):
            mv = abs(a[k + 1] - a[k]); mid = k * step + step / 2
            cov = [p for p in P if p["t0"] <= mid <= p["t1"]]
            kinds = sorted({p["play"] for p in cov})
            where = "none" if not cov else "one" if len(cov) == 1 else "more than one"
            ledger[where] += mv; steps_n[where] += 1
            if where == "one": by_kind[kinds[0]] += mv
            elif where == "more than one": by_pair[" + ".join(kinds)] += mv
            if where == "none":
                if cur is None: cur = {"rid": rid, "t0": k * step, "t1": (k + 1) * step, "moved": 0.0, "net": 0.0, "team": teams[0], "teams": teams}
                cur["t1"] = (k + 1) * step; cur["moved"] += mv; cur["net"] += a[k + 1] - a[k]
            elif cur is not None: stretches.append(cur); cur = None
        if cur is not None: stretches.append(cur)

    pieces = []                                       # a stretch longer than ITEM_S is cut into pieces of ITEM_S, so an item is a moment one can look at
    for st in stretches:
        a = series[st["rid"]][st["team"]]
        for u in range(int(st["t0"]), int(st["t1"]), ITEM_S):
            ks = range(u // step, min(u + ITEM_S, int(st["t1"])) // step)
            pieces.append(dict(st, t0=u, t1=min(u + ITEM_S, int(st["t1"])), moved=sum(abs(a[k + 1] - a[k]) for k in ks), net=a[ks[-1] + 1] - a[ks[0]] if ks else 0.0))
    stretches = sorted(pieces, key=lambda s: -s["moved"])
    tot_mv = sum(ledger.values()) or 1.0
    out = {"about": "tools/golden/coverage.py: the checkpoint's coverage count and first ledger (PLAN 12, R-919, R-958).",
           "matches": len(D["matches"]), "series_matches": sum(1 for r in D["matches"] if r in series), "step": step,
           "count": {"match_seconds": round(total), "team_seconds": round(team_secs), "none_team_seconds": round(none_team), "none_both_seconds": round(none_both),
                     "by_kind": {k: {"seconds": round(v), "share_of_team_seconds": round(v / (team_secs or 1), 4), "plays": n_plays[k],
                                     "with_own_execution_entry": with_exec[k], "with_their_execution_entry": with_their[k]} for k, v in sorted(kind_secs.items(), key=lambda z: -z[1])},
                     "execution_lists_read": dict(found_lists)},
           "ledger": {"win_points": {k: round(v, 1) for k, v in ledger.items()}, "share": {k: round(v / tot_mv, 4) for k, v in ledger.items()}, "steps": dict(steps_n),
                      "one_window_by_kind": {k: round(v, 1) for k, v in by_kind.most_common()},
                      "more_than_one_by_kinds": {k: round(v, 1) for k, v in by_pair.most_common(20)},
                      "not_explained": [{"rid": s["rid"], "from": mmss(s["t0"]), "to": mmss(s["t1"]), "moved": round(s["moved"], 1),
                                         "net": f"{s['team']} {s['net']:+.1f}", "teams": s["teams"], "link": LINK.format(s["rid"])} for s in stretches[:top]]},
           "decisions": _decisions_out(dc),
           "said": dict(said)}
    return out


BRANCH_OF = {"after our cap": "ended_by", "flag in a fight": "branch"}      # the kinds whose branches are counted apart, and the field that names them


def _decisions_count(dc, rec, L, rid):
    """Add one match's decisions (item 12's record) to the count: seconds each team spends in each kind and branch, and in none."""
    if rec is None: dc["no_record"] += 1; return
    Ds = rec.get("decisions") if isinstance(rec, dict) else None
    if not isinstance(Ds, list): raise SystemExit(f"coverage: {rid[:8]} `decisions`: no list of decisions in the record ({sorted(rec)[:8] if isinstance(rec, dict) else type(rec).__name__}): the record's shape is not known here (R-460)")
    dc["matches"] += 1; dc["match_secs"] += L
    win = []
    for d in Ds:
        if d.get("tm") not in (1, 2) or not isinstance(d.get("t0"), (int, float)) or not isinstance(d.get("t1"), (int, float)) or not d.get("kind"):
            raise SystemExit(f"coverage: {rid[:8]} `decisions`: a decision with no team, window or kind ({sorted(d)[:12]}) (R-460)")
        dc["n"][d["kind"]] += 1
        f = BRANCH_OF.get(d["kind"])
        if f: dc["nb"][(d["kind"], str(d.get(f)))] += 1
        if d.get("window") is False: dc["no_window"] += 1; continue
        win.append(d)
    for tm in (1, 2):
        mine = [d for d in win if d["tm"] == tm]
        dc["team_secs"] += L
        dc["none_team"] += L - union([(d["t0"], d["t1"]) for d in mine], 0, L)
        for k in {d["kind"] for d in mine}:
            dc["kind"][k] += union([(d["t0"], d["t1"]) for d in mine if d["kind"] == k], 0, L)
        for k, f in BRANCH_OF.items():
            for b in {str(d.get(f)) for d in mine if d["kind"] == k}:
                dc["branch"][(k, b)] += union([(d["t0"], d["t1"]) for d in mine if d["kind"] == k and str(d.get(f)) == b], 0, L)
    dc["none_both"] += L - union([(d["t0"], d["t1"]) for d in win], 0, L)


def _decisions_out(dc):
    if not dc["matches"]:
        return {"not_run": f"the decisions count was not run: no match of this run stores a `decisions` record ({dc['no_record']} matches read; "
                           "moments.R5_RECORDS['decisions'] off, or the engine before item 12) (R-460)"}
    ts = dc["team_secs"] or 1
    return {"matches": dc["matches"], "matches_with_no_record": dc["no_record"], "match_seconds": round(dc["match_secs"]), "team_seconds": round(dc["team_secs"]),
            "none_team_seconds": round(dc["none_team"]), "none_both_seconds": round(dc["none_both"]), "answers_with_no_window": dc["no_window"],
            "by_kind": {k: {"seconds": round(v), "share_of_team_seconds": round(v / ts, 4), "decisions": dc["n"][k]}
                        for k, v in sorted(dc["kind"].items(), key=lambda z: -z[1])},
            "kinds_with_no_seconds": {k: n for k, n in dc["n"].items() if k not in dc["kind"]},
            "by_branch": {f"{k}: {b}": {"seconds": round(v), "share_of_team_seconds": round(v / ts, 4), "decisions": dc["nb"][(k, b)]}
                          for (k, b), v in sorted(dc["branch"].items(), key=lambda z: (z[0][0], -z[1]))}}


def decisions_markdown(c):
    L = ["## The decisions count: the seconds each team spends in each kind of decision, and in none (R-913; item 12's record)", ""]
    if "not_run" in c: return L + [f"**Not run.** {c['not_run']}", ""]
    ts = c["team_seconds"] or 1
    L += [f"{c['matches']:,} matches with the record ({c['matches_with_no_record']:,} without); {ts:,} team-seconds. A team can be in two decisions at once "
          "(a run inside the wait after a cap, a split while a flag is out), so the kinds add to more than the whole. Read on the old groups.", "",
          "| Kind of decision | Team-seconds | Share | Decisions |", "|---|---|---|---|"]
    for k, v in c["by_kind"].items(): L.append(f"| {k} | {v['seconds']:,} | {100 * v['share_of_team_seconds']:.1f}% | {v['decisions']:,} |")
    for k, n in c["kinds_with_no_seconds"].items(): L.append(f"| {k} | 0 | 0.0% | {n:,} |")
    L += ["", "By branch (after our cap: what ended the wait; flag in a fight: what the carrier did):", "",
          "| Kind, branch | Team-seconds | Share | Decisions |", "|---|---|---|---|"]
    for k, v in c["by_branch"].items(): L.append(f"| {k} | {v['seconds']:,} | {100 * v['share_of_team_seconds']:.1f}% | {v['decisions']:,} |")
    L += ["", f"- **In no decision, each team:** {c['none_team_seconds']:,} team-seconds ({100 * c['none_team_seconds'] / ts:.1f}%): seconds in which no decision of that team is read.",
          f"- **In no decision, both teams:** {c['none_both_seconds']:,} of {c['match_seconds']:,} match seconds ({100 * c['none_both_seconds'] / (c['match_seconds'] or 1):.1f}%).",
          f"- Answers to a split with nobody sent (no window of their own, no seconds): {c['answers_with_no_window']:,}.", ""]
    return L


def markdown(o):
    c, l = o["count"], o["ledger"]
    ts = c["team_seconds"] or 1
    L = [f"# The coverage count and the first ledger ({o['matches']} matches; {o['series_matches']} with the win model's series)", "",
         "## The count: the seconds each team spends in each kind of play, and in none (PLAN 12)", "",
         f"Seconds are summed over both teams of every match ({ts:,} team-seconds; a team can be in two kinds at once, so the kinds add to more than the whole).", "",
         "| Kind of play | Team-seconds | Share | Plays | With an execution entry of its own (not a death) | With one of the other team's |", "|---|---|---|---|---|---|"]
    for k, v in c["by_kind"].items():
        L.append(f"| {k} | {v['seconds']:,} | {100 * v['share_of_team_seconds']:.1f}% | {v['plays']:,} | {v['with_own_execution_entry']:,} | {v['with_their_execution_entry']:,} |")
    L += ["", f"- **In none, each team:** {c['none_team_seconds']:,} team-seconds ({100 * c['none_team_seconds'] / ts:.1f}%): seconds in which no play of that team is read.",
          f"- **In none, both teams:** {c['none_both_seconds']:,} of {c['match_seconds']:,} match seconds ({100 * c['none_both_seconds'] / (c['match_seconds'] or 1):.1f}%): seconds no part of a report speaks of.",
          f"- Execution records read: {', '.join(f'{k} ({n} matches)' for k, n in c['execution_lists_read'].items()) or 'none'}.", "",
          ] + decisions_markdown(o.get("decisions") or {"not_run": "the decisions count was not run: this output holds none (R-460)"}) + [
          "## The first ledger: where the chance of winning moved (R-958), in win points", "",
          "Each 5 s step's move of the chance, counted once a match, put inside one moment's window, inside more than one, or inside none.", "",
          "| Where | Win points | Share | Steps |", "|---|---|---|---|"]
    for k in ("one", "more than one", "none"):
        L.append(f"| inside {k} | {l['win_points'].get(k, 0):,} | {100 * l['share'].get(k, 0):.1f}% | {l['steps'].get(k, 0):,} |")
    L += ["", "Inside one window, by kind of play:", ""] + [f"- {k}: {v:,}" for k, v in l["one_window_by_kind"].items()]
    L += ["", "Inside more than one, by the kinds together (the 20 largest):", ""] + [f"- {k}: {v:,}" for k, v in l["more_than_one_by_kinds"].items()]
    L += ["", "## The largest \"not explained\" items (inside no moment's window; for the grid's question (2), R-958)", "",
          "| Match | Teams | From | To | Moved | Net | Link |", "|---|---|---|---|---|---|---|"]
    for s in l["not_explained"]:
        L.append(f"| {s['rid'][:8]} | {' v '.join(s['teams'])} | {s['from']} | {s['to']} | {s['moved']} | {s['net']} | {s['link']} |")
    if o["said"]: L += ["", "Said: " + "; ".join(f"{k}: {v}" for k, v in o["said"].items()) + "."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    a = sys.argv[1:]
    opt = lambda f: (a[a.index(f) + 1] if f in a and len(a) > a.index(f) + 1 else None)
    js, md, top = opt("--json"), opt("--md"), int(opt("--top") or 15)
    cal = opt("--calibration") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "model", "calibration.json")
    pos = [x for i, x in enumerate(a) if not x.startswith("--") and (i == 0 or not a[i - 1].startswith("--"))]
    if len(pos) != 2: print(__doc__); sys.exit(2)
    o = run(pos[0], pos[1], top)
    import ledger
    if _load(pos[1]).get("parts") is None:
        # the count and the first ledger need only the series' prices; the ledger by cause needs its parts (job 1). Write what was built, then stop
        # by name (R-460): the step stays failed until a series with parts is the one the run reads (J7, Fable Analysis 23; the co-ordinator's (b))
        NOPARTS = (f"coverage: the ledger by cause was not run: the series {os.path.basename(pos[1])} holds no parts (write it with job 1's engine, "
                   "cases.py winmodel-series on model.price_parts); the count and the first ledger were written (R-460)")
        o["ledger_by_cause"] = {"not_run": NOPARTS}
        text = markdown(o) + "\n## The ledger by cause\n\n**Not run.** " + NOPARTS + "\n"
        if js: json.dump(o, open(js, "w", encoding="utf-8"), indent=1)
        if md: open(md, "w", encoding="utf-8").write(text)
        print(text)
        raise SystemExit(NOPARTS)
    lg = ledger.report(ledger.run(_load(pos[0], plays=True), _load(pos[1]), cal))
    o["ledger_by_cause"] = lg
    text = markdown(o) + "\n" + ledger.markdown(lg)
    if js: json.dump(o, open(js, "w", encoding="utf-8"), indent=1)
    if md: open(md, "w", encoding="utf-8").write(text)
    print(text)
