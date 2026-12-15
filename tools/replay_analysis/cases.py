#!/usr/bin/env python3
"""Similar cases for the flag family (REDESIGN.md stage D, c; R-451, R-531, R-538 to R-544): which answer did better
among teams in a similar spot, and does a team that made the better call do better in matches the engine never saw
(the held-out advice test).

1. The price of a result (R-538, his yardstick). A call is judged by the hard results on a fixed record after it
   (R-294): flags, deaths (as the death penalty they leave), morale boosts, NPCs, Lord damage. A stay can win a kill
   and lose half a flag, so each result is priced by how much it moves the chance of winning the match: one small
   model of a position, fitted on every moment of every counted match, mirrored (a mirrored position gives the
   mirrored answer, no intercept):
       chance of winning = logistic( strength gap, flag lead, death penalty, morale boost, pit NPCs lost, Lord health,
                                     aggressiveness lead )
   (the Lord read twice, R-635: his health, gvg.report's own estimate, for whether he can be killed, and the lead in
   aggressiveness, R-634, for 28:00; one price for the whole match, though the lead decides only at the end: a
   stand-in until the win model takes the prices' place)
   each as own minus enemy (death penalty and morale boost are priced apart: a boost on a team with no death penalty
   is not a death undone). Footmen are not priced: on their own a footman is worth nothing to who wins, and beside
   the pit NPCs its price runs backwards (SPEC.md section 5, 4c: a reaction, never a price); each run prints the
   check. A call's priced result is the chance at the end of the window less the chance at its start, in win points
   (a match that ends inside the window ends at 100 or 0). The prices are fitted without the match they are used on
   (10 fixed groups of matches, cache.fold_of). A stand-in for the win model, which is rebuilt at stage E: six
   numbers, printed with every run, nothing guessed.

2. Similar cases (2.10). Cases are compared inside one scenario only, and within it by nearness on what he agreed
   (R-538): the flag lead, seconds to the next boost, players at the main fight on each side, each team's morale, the
   strength gap, and the hall as the usual length of its flag run in seconds (halls alike in that pool); and for the
   answer to their run also (R-539, R-540, R-544) the res clock, where each main team stands, who their runner is as
   what he can do, each team's snares, how long their flag should take, and whether the flag can beat the boost. A
   build is a fixed state, never a call, but it bears on which call is right: it comes in as properties, never as a
   label. Each variable in standard units of its scenario, equal weight (measured weights and a short list of six
   were tried and dropped, R-544: they agreed with equal weight in all but three of thirty-six tests). For a case and
   a call, the K nearest cases of other matches that made that call give the call's worth there, with a 90% range
   that treats the plays of one match as one draw. K is chosen by the data. Floor (R-538): a call is read only from
   30 plays or more out of 15 matches or more. Verdict (REDESIGN "Verdict rules"): against the best other call with
   enough cases, never by this match's result: right, wrong, or no clear difference.
   The scenarios:
   - Their boost is 30 s away: run a flag, or send none (read twice: every case, and without the flag only held at
     home, R-534).
   - Our flag already in hand when their runner sets off: what we did with it.
   - Their run and our answer (R-542, R-543): read at fixed seconds after their runner set off, 15 and 30 s (45 s was
     read too and dropped, R-544; it is read in the timing ladder only, R-545). The reads, the windows and the
     position are on one clock, their runner's set-off (R-546). Where our own runner was already out when theirs
     set off, the decision is another one and has its own scenarios: our flag just in with theirs still on its way,
     run again or not, read 15 and 30 s after our cap (R-546). At each read their run is still under way and we had sent nobody by the read
     before; the call is whether a runner of ours has set off by now (a single runner, or the second player of a
     double run), or none yet. A team with none yet may send one later or never: what is judged is the decision as it
     stands at that second. It is never read to the end of their run: a "stay" so read takes in every run of theirs
     that came to nothing (their flag fails after 35% of such stays and 9% of runs). What followed is read 60, 90 and
     180 s after the decision arose (120 s was read too and dropped). The opening is out: a different decision (R-541).

3. The held-out advice test (R-274, R-451). For each group of matches the prices and the cases come from the other
   nine. Where the advice is clear (the best call beats the next by more than its range), did the teams whose call
   matched it do better than those whose call did not, in the priced result, set against the same scenario and
   position, with a 90% range from drawing whole matches again.

4. His given (R-542), printed as a check: a team that sends nobody is further behind on flags (T12 in truths.py), and
   with no kill or other gain it should be worse off; read with their flag able to beat our boost and not.

5. The timing ladder (R-545; `cases.py ladder`): the check of the readings themselves, run at a checkpoint before
   anything is read from the advice. Do the run, stay and timing readings go with flag advantage, in the engine's
   tally and in the replay's own caps and boosts; are the clocks one; is the stand read right. A report, never a
   verdict; the 45 s read is kept here only.

Usage:  python3 cases.py test <plays file from `moments.py all`> [--json <out.json>]     the whole report
        python3 cases.py case <plays file> <report id> <m:ss>                          one decision, its calls and cases
        python3 cases.py cards <plays file> [f1 | <report id>] [--site <main>/data/model/flag_cards.json]     every flag decision of the graded games, or of one match, as sentences
        python3 cases.py ladder <plays file> [--json <out.json>]                         the timing ladder: a check of the flag readings (no prices, no advice)
        python3 cases.py main-fight <plays file> [--json <out.json>]                     the split family's other half: the main fight while a split is out
        python3 cases.py times <plays file> [--json <out.json>]                          the times a card is read at (R-890): what followed every 30 s, the check's steps 2 to 5 (a report; no card reads it)
        python3 cases.py exchange <plays file> [--json <out.json>]                       a flag call read at the end of its exchange (R-967) and like spots level at the start; no price in it
        python3 cases.py splits <plays file> [--json <out.json>]                         the split family, stage 1: the answer to a split, its readings checked and what followed each answer
        python3 cases.py pushes <plays file> [--json <out.json>]                         pushing the flagger, stage 1: its readings checked and what followed each push
        python3 cases.py held <plays file> [--json <out.json>]                           a team held in its base, stage 1: its readings checked and what followed each hold
        python3 cases.py res <plays file> [--json <out.json>]                            the base res, stage 1: a team in the enemy's base when their dead come back
        python3 cases.py res-clock <plays file> [<report id> ...] [--json <out.json>]    the base res clock on a hold, a numbers advantage, a death and the base res (R-982, 4), and spikes saved, each team (R-916)
        python3 cases.py opening <plays file> [--json <out.json>]                        the opening, stage 1: the first flag and where the players went
        python3 cases.py energy <plays file> [--json <out.json>]                         energy at the decisions (R-689): what followed each call by the fight's monk energy
        python3 cases.py excuse <plays file> [--json <out.json>]                         the energy excuse (R-689, piece 3): the monks out at a death, where the minute's energy went, the midline at a failure to kill
        python3 cases.py positions <plays file> [--json <out.json>]                      the readings from positions (stage 5): their cut-offs from the data, each kind checked once
        python3 cases.py accounts <plays file> [f1 | <report id>] [--json <out.json>]    the accounts of a split and its answer, the opening and a push on a flagger (the match report, round 1), and how far the stand-in moved on them (R-904)
        python3 cases.py winmodel-series <out.json.gz>                                   the win model's held-out chance of every trained match every 5 s (the Train batch workflow's prepare job)
        python3 cases.py example <plays file> <folder of the stored reports> <family>:<report id>:<m:ss>[:<seconds>[:<team>]] ...      the facts of worked examples (R-950): one decision in the form of R-962, a flag call read at the end of its exchange (R-967)
        python3 cases.py <report> <plays file> ... [--series <file>]                     every report is priced by the win model's held-out series (the default, R-981; the file: --series, GVG_WINMODEL_SERIES)
        python3 cases.py <report> <plays file> ... --prices stand-in                     the same report on the stand-in's price, by name only (for comparison)
A reading tool over the plays file: it writes no prepared data and is in no cache key (cache.REPORT_LAYER)."""
import collections, itertools, json, math, os, re, sys
import numpy as np
from common import REPO, RES_EVERY

MIN_PLAYS, MIN_MATCHES = 30, 15                  # R-538: the floor under any verdict
LEVEL_MIN, RIDGE = 60, 10.0                      # setting the nearest cases level: the cases of a call a slope is fitted from at least, and how hard it is held towards none (Claude's draft)
K_TRY = (30, 45, 60, 90, 120)
Z = 1.645                                        # a 90% range
DRAWS = 300
PRICE = ("strength gap (per 100 points of rating)", "a flag of lead", "death penalty (per 15%, one death's worth)", "morale boost (+10% on all eight)", "a pit NPC", "Lord health (per 10%)",
         "aggressiveness lead (per 500)")
SCALE = (100.0, 1.0, 15.0, 80.0, 1.0, 0.1, 500.0)       # the unit each price is quoted in
VARS = ("flag lead", "seconds to the boost", "own players at the main fight", "their players at the main fight", "own morale", "their morale", "strength gap", "the hall's flag run, s",
        "own chance of winning at that second")       # the last one is the whole position as the prices read it (2026-11-19: teams that sent nobody were already winning, and the eight before it did not hold that level)
MORE = ("seconds to the base res", "own main team's place (steps toward own pit)", "their main team's place (steps toward their pit)", "their runner is a backline monk", "their runner's speed",
        "their team's snares", "own team's snares", "seconds their flag should take to the stand", "the flag can beat the boost",
        "their monks' energy in the fight")      # R-689, R-688, R-693: the answer to their run and running again read the enemy's monks only (the average, R-683); not at their boost (R-694)
READS = (15, 30)                                 # the seconds after their runner set off at which our answer is read (R-543; 45 s dropped, R-544)
HORIZONS = ("60", "90", "180")                   # what followed, read at three seconds from the decision (R-543; 120 s dropped, R-544)
BACK_AND_RUN = 1.76                              # a full run from the stand in units of the hall's carry from the spawn: back to the spawn at running speed (205/270 of the carry), then the carry
SENT, DOUBLE, NONE = "a runner sent by now", "a double run started by now", "no runner yet"
PIT = ("knight", "archer", "bodyguard")
FRONT = ("Warrior", "Hammer", "Derv", "Ranger", "Assassin", "Paragon", "Axe", "Sword")      # a runner told by his line: a backline monk, a frontline player (these), else a midline player
line_of = lambda r: None if not r else "a backline monk" if r["monks"] else "a frontline player" if any(w in r["role"] for w in FRONT) else "a midline player"
HELD_REST = ("fall back into the base", "retreat to the pit", "fall to footmen")
cl = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"




def _store():
    """tools/golden/plays_store.py, imported by file path (tools/golden's lineup.py must not shadow the engine's); in no cache key."""
    if "plays_store" not in sys.modules:
        import importlib.util
        spec = importlib.util.spec_from_file_location("plays_store", os.path.join(REPO, "tools", "golden", "plays_store.py"))
        mod = importlib.util.module_from_spec(spec); sys.modules["plays_store"] = mod; spec.loader.exec_module(mod)
    return sys.modules["plays_store"]


def _plays(path):
    """The plays file, through tools/golden/plays_store.py: the store beside it read on demand, else a plain load."""
    return _store().load(path)


# ---- the matches and the positions
def load(path):
    import common, strength, cache
    D, idx = common.counted(_plays(path)), common.replay_index()      # without the games kept as tests only (R-866)
    usual = json.load(open(os.path.join(REPO, "data", "benchmarks", "flag_arrival.json")))["usual"]
    by = collections.defaultdict(list)
    for k, v in usual.items(): by[k.split("|")[0]].append(v)
    hall = {h: sum(v) / len(v) for h, v in by.items()}
    M, nogap = {}, 0
    for rid, m in D["matches"].items():
        a, b = m["teams"]
        g = strength.strength_gap(rid, a)[1]
        if g is None: g, nogap = 0.0, nogap + 1
        M[rid] = {"teams": m["teams"], "map": m["map"], "date": m["date"], "length_s": idx[rid].get("length_s"), "winner": idx[rid].get("winner"), "gap": {a: g, b: -g}, "run_s": hall.get(m["map"]), "fold": cache.fold_of(rid)}
    known = [v["run_s"] for v in M.values() if v["run_s"]]
    mid = sorted(known)[len(known) // 2]
    nohall = sorted({v["map"] for v in M.values() if not v["run_s"]})
    for v in M.values(): v["run_s"] = v["run_s"] or mid          # a hall with no measured run (said in the report): the middle hall's, so it leans nowhere
    D["_notes"] = {"no strength gap": nogap, "halls with no measured flag run": nohall, "no winner": sum(1 for v in M.values() if not v["winner"])}
    return D, M


def position(st, af, gap, now, footmen=False):
    """A position as the price model reads it, own minus enemy: at the start of the window, or `now` at its end.
    `footmen`: with the footmen lost added on the end (for the check that leaves them unpriced)."""
    i = 1 if now else 0
    lead = af["lead"][i]
    if lead is None: return None
    lost = [list(x) for x in st["npcs_lost"]]
    if now:
        for k in (0, 1):
            lost[k][0] += sum(1 for n in af["npc_kinds"][k] if n in PIT); lost[k][1] += sum(1 for n in af["npc_kinds"][k] if n == "footman")
    lo = af["lord"]
    lord = (lo[0][i] - lo[1][i]) if lo[0][i] is not None and lo[1][i] is not None else 0.0      # a Lord whose damage was not observed: no difference read (a blank that means "not in the replay")
    ag = af["aggr"]                                           # the Lord read twice (R-635): his health, gvg.report's estimate, for whether he can be killed; the aggressiveness lead for 28:00
    aggr = (ag[0][i] - ag[1][i]) if ag[0][i] is not None and ag[1][i] is not None else 0.0
    mp = af["morale_parts"]
    return [gap, lead, mp[0][i][0] - mp[1][i][0], mp[0][i][1] - mp[1][i][1], lost[1][0] - lost[0][0], lord, aggr] + ([lost[1][1] - lost[0][1]] if footmen else [])


def price_rows(D, M):
    """Every position the run holds, with whether its team won: each moment and each flag or boost play, at its
    start and, where the match is still going, 90 and 180 s on."""
    X, y, g = [], [], []
    src = itertools.chain(_store().fields(D["records"], ("rid", "team", "state", "after")), ((p["rid"], p["team"], p["state"], p["after"]) for p in D["plays"] if "state" in p))      # one record's fields at a time
    for rid, team, st, af in src:
        m = M[rid]
        if not m["winner"] or "npcs_lost" not in st: continue
        won = float(m["winner"] == team)
        for H, now in (("90", False), ("90", True), ("180", True)):
            if now and af[H]["ended"]: continue
            x = position(st, af[H], m["gap"][team], now, footmen=True)
            if x is not None: X.append(x); y.append(won); g.append(m["fold"])
    X = np.array(X, float)
    return X[:, :-1], np.array(y), np.array(g), X[:, -1]


def fit_prices(X, y, scale=SCALE):
    from sklearn.linear_model import LogisticRegression
    Xs = X / np.array(scale)
    lr = LogisticRegression(fit_intercept=False, C=1e4, max_iter=2000)
    lr.fit(np.vstack([Xs, -Xs]), np.concatenate([y, 1 - y]))              # mirrored: the other team's side of the same position
    return lr.coef_[0]


chance = lambda beta, x: 1.0 / (1.0 + math.exp(-float(np.dot(beta, np.array(x) / np.array(SCALE)))))


# ---- the win model's prices in the stand-in's place (the close, R-855; `--prices model`)
# The stand-in above prices a position from seven quantities. The win model reads a match every 5 s (features.table) and is fitted without each group of
# matches (WPModel.heldout). `winmodel_series` writes every trained match's held-out chance, both teams, every 5 s (the Train batch workflow's prepare job,
# after the held-out models and the calibration: an artifact, never in the repository). With `--prices model [--series <file>]` a decision's chance of
# winning at its second, 60 s before it and at each second read after it is taken from that file, at the model's last reading at or before that second (as
# the old kinds read it, usual.wp_change), in place of `chance(beta, position(...))`. The cases, their skips and the hard results are the same either way:
# only the price differs (one exception: `exchange_cases` under the stand-in skips a play whose end position is not read, as every other family does). A match with no held-out win model (counted and not trained) keeps the stand-in, and each run says how many. The price of one
# more death at a position (the base res, the match report's line) is a position that never happened: it stays the stand-in's. Without the flag every
# figure is the stand-in's, as before.
SERIES = None                                    # {report id: {team: [chance % every STEP s]}}: the win model's series, read by `use_model_prices` (the default since the switch, R-981)
STAND_IN = False                                 # `--prices stand-in` (or `use_stand_in()`): the run is priced by the stand-in throughout, and says so
SERIES_STEP = 5
SERIES_FILE = os.environ.get("GVG_WINMODEL_SERIES", "/tmp/winmodel_series.json.gz")
PRICED_BY = collections.Counter()                # how each case of the run was priced (said at the end of a run on the win model's prices)
BEFORE_S = 60                                    # `jobs.FLAG_BEFORE_S`: the position read again this long before a decision


PARTS_TOL = 0.06                                 # the parts must give back the stored chance within this many points at every reading (job 1's test)
PARTS_ABOUT = ("The price's parts by cause (job 1 of the price call, docs/fable/price-call-1.md; model.price_parts): for each match, each team and each "
               "reading, seven numbers in the win model's raw log odds that add up to the team's log odds before calibration; summed, calibrated by "
               "minute and mirrored they give back `matches` within parts_check.tolerance_points (checked at every reading). A team's part less the other "
               "team's, halved, is that cause's share of the mirrored log odds. The inputs in each group are listed in part_inputs (measurement 6). A pair "
               "of inputs: each 5 s change goes to the group of the input that changed, half each if both did; its level at 0:00 goes to the group "
               "part_inputs names for it (the starting owner sets only a part's level, never a step's share). The level of the clock and strength part "
               "includes the model's intercept (a constant, the same for both teams, never moving a step): it is not strength alone. The calibration's "
               "change with the minute is applied after the parts and is in none of them.")


def winmodel_series(out):
    """`cases.py winmodel-series <out.json.gz>`: the held-out win chance of every trained match, both teams, every 5 s, calibrated by minute as the engine
    shows it (WPModel.explain: the model fitted without the match's group, then model.calibrated). The raw chances come from the one pass
    (`model.raw_series`: those `model.calibrate` priced in the step before, or a pass of its own); no table is read or held here."""
    import gzip, model as MD, cache
    from integrity import usable
    ids = usable([m for b in MD.batches() for m in b["matches"]])
    raw_all = MD.raw_series(ids)
    res, parts, rows, worst = {}, {}, 0, 0.0
    for rid in ids:
        by, pz = collections.defaultdict(dict), {}
        for team, (ts, mins, raw, P) in raw_all.pop(rid).items():
            for t, minute, p in zip(ts.tolist(), mins.tolist(), raw.tolist()):
                by[team][t] = round(float(MD.calibrated(float(p), minute)), 2)
            if len(P) != len(by[team]): raise ValueError(f"{rid}: {team}'s parts are {len(P)} readings, its series {len(by[team])} (R-460)")
            pz[team] = (np.round(P, 4), mins.tolist())
        res[rid] = {}
        for team, S in by.items():
            if sorted(S) != list(range(0, SERIES_STEP * len(S), SERIES_STEP)): raise ValueError(f"{rid}: the win model's table is not one row every {SERIES_STEP} s (R-460)")
            res[rid][team] = [S[t] for t in sorted(S)]; rows += len(S)
        res[rid] = _mirror(rid, res[rid])
        # the parts give back the price: summed, calibrated and mirrored, within PARTS_TOL points at every reading, or the run stops (R-460)
        back = _mirror(rid, {tm: [round(float(MD.calibrated(float(100 * MD.sig(float(z))), mi)), 2) for z, mi in zip(P.sum(axis=1), m_)] for tm, (P, m_) in pz.items()})
        for tm in res[rid]:
            d = max(abs(a - b) for a, b in zip(back[tm], res[rid][tm])); worst = max(worst, d)
            if d > PARTS_TOL:
                k = max(range(len(back[tm])), key=lambda i: abs(back[tm][i] - res[rid][tm][i]))
                raise ValueError(f"{rid}: the price's parts give back {back[tm][k]} for {tm} at {k * SERIES_STEP} s, the series {res[rid][tm][k]} (R-460)")
        parts[rid] = {tm: {g: [float(x) for x in P[:, j]] for j, g in enumerate(MD.PART_NAMES)} for tm, (P, _) in pz.items()}
    print(f"the price's parts give back the series within {worst:.3f} points at every reading (allowed {PARTS_TOL})")
    with gzip.open(out, "wt") as fh:
        json.dump({"about": "The win model's held-out chance of winning (%, calibrated by minute, then mirrored: the two teams add to 100) for every trained match, each team, every 5 s from 0:00: cases.py winmodel-series. "
                   "Read by `cases.py <report> --prices model`. An artifact of the Train batch workflow, not kept in the repository.", "step": SERIES_STEP,
                   "trained": len(ids), "fit_key": cache.fit_key("wp"), "calibration": MD.calib_key(), "matches": res,
                   "parts_about": PARTS_ABOUT, "part_groups": {g: MD.PART_LABELS[g] for g in MD.PART_NAMES}, "part_inputs": MD.PARTS,
                   "parts_check": {"tolerance_points": PARTS_TOL, "worst_points": round(worst, 4)}, "parts": parts}, fh, separators=(",", ":"))
    print(f"the win model's held-out chance every {SERIES_STEP} s: {len(res)} matches, {rows:,} readings: {out}")
    return res


def _mirror(rid, two):
    """A match's two series made to add to 100 at every reading (R-981: the price is read mirrored): each side's log odds less the other's, halved, the two
    readings of one position averaged (as `model.mirrored`). Two series of different length, or not two teams, stop the run (R-460)."""
    (ta, a), (tb, b) = two.items() if len(two) == 2 else (_ for _ in ()).throw(ValueError(f"{rid}: the win model reads {len(two)} teams, not two (R-460)"))
    if len(a) != len(b): raise ValueError(f"{rid}: the two teams' series are not the same length ({len(a)} and {len(b)}) (R-460)")
    lo = lambda x: np.log(np.clip(x, 0.01, 99.99) / (100 - np.clip(x, 0.01, 99.99)))
    p = 100 / (1 + np.exp(-(lo(np.array(a, float)) - lo(np.array(b, float))) / 2))
    return {ta: [round(float(x), 2) for x in p], tb: [round(100 - round(float(x), 2), 2) for x in p]}


def use_model_prices(path=None):
    """Turn the win model's prices on for this run (`--prices model`): a missing or empty file stops the run (R-460)."""
    import gzip
    global SERIES
    path = path or SERIES_FILE
    with (gzip.open(path, "rt") if path.endswith(".gz") else open(path)) as fh: d = json.load(fh)
    if d.get("step") != SERIES_STEP or not d.get("matches"): raise ValueError(f"{path} holds no win model series every {SERIES_STEP} s (R-460)")
    SERIES = d["matches"]
    off = [rid for rid, S in SERIES.items() if len(S) != 2 or any(abs(sum(x) - 100) > 0.05 for x in zip(*S.values()))]
    if off: raise ValueError(f"{path}: the two teams' chances do not add to 100 in {len(off)} matches (first {off[0]}): the price is read mirrored (R-981); write the series again with this engine (R-460)")
    print(f"Prices: the win model's held-out chance of winning ({len(SERIES)} trained matches, read every {SERIES_STEP} s; {path}). A match with no held-out win model keeps the stand-in.")


def use_stand_in():
    """Price this run by the stand-in (`--prices stand-in`): the price before the switch of R-981, kept for comparison."""
    global SERIES, STAND_IN
    SERIES, STAND_IN = None, True
    print("Prices: the stand-in's (asked for by `--prices stand-in`); the price in use is the win model's (R-981).")


def default_prices():
    """The win model's price is the default (R-981, R-983): a run that has not chosen reads the series (`--series <file>`, or GVG_WINMODEL_SERIES, or
    SERIES_FILE). No series at hand stops the run (R-460): the stand-in is used only where it is asked for by name."""
    if SERIES is not None or STAND_IN: return
    try: use_model_prices()
    except FileNotFoundError:
        raise FileNotFoundError(f"no win model series at {SERIES_FILE}: the win model's price is the default (R-981). Give `--series <file>` (or set GVG_WINMODEL_SERIES), "
                                "or ask for the stand-in by name with `--prices stand-in` (R-460)") from None


def _second(af, bf=None):
    """The second a position was read at, from its own record: the record 60 s before ends on it, and a record after it that the match did not cut short
    started on it. Where both can be read they must agree (R-460)."""
    a = next((af[H]["to"] - int(H) for H in sorted(af, key=int) if not af[H]["ended"]), None)
    b = bf["after"]["to"] if bf else None
    if a is not None and b is not None and a != b: raise ValueError(f"a position's records disagree on its second ({a} and {b}): run moments.py all again on this engine (R-460)")
    return a if a is not None else b


def _model_at(rid, team, t):
    """The win model's chance for `team` at second t (0 to 1): its last reading at or before t; None for a match it has no held-out reading of."""
    S = None if SERIES is None else SERIES.get(rid)
    if S is None: return None
    L = S[team]
    return L[max(0, min(int(t) // SERIES_STEP, len(L) - 1))] / 100.0


def priced(beta, rid, team, gap, won, st, af, bf, HS, ends=None, at=None):
    """A decision's price: the chance of winning it started from (0 to 1), the change in win points at each second read after it (a match that ends inside
    the window ends at 100 or 0) and over the 60 s before it (None in the first minute, or where that position is not read). By the stand-in, or with
    `--prices model` by the win model for a match it has a held-out reading of. `at`: the play's own second, for a play whose records may not hold it
    (a boost play carries no record of the minute before, and inside the last 90 s of a match none after it that the end did not cut short); it must
    agree with the records where they hold it (R-460)."""
    if ends is None: ends = {H: None if af[H]["ended"] else position(st, af[H], gap, True) for H in HS}
    has_pre = bool(bf and bf["after"]["lead"][0] is not None and "npcs_lost" in bf["state"])
    t = None
    if SERIES is not None and rid in SERIES:
        t = _second(af, bf)
        if at is not None:
            if t is not None and t != at: raise ValueError(f"{rid}: a play at {at} s carries a position read at {t} s: run moments.py all again on this engine (R-460)")
            t = at
    if t is None:
        if SERIES is not None: PRICED_BY["the stand-in (no held-out win model for the match: counted, not trained)" if rid not in SERIES else "the stand-in (its second not read)"] += 1
        p0 = chance(beta, position(st, af["90"], gap, False))
        v = {H: 100 * ((won if af[H]["ended"] else chance(beta, ends[H])) - p0) for H in HS}
        pre = 100 * (p0 - chance(beta, position(bf["state"], bf["after"], gap, False))) if has_pre else None
        return p0, v, pre, None
    PRICED_BY["the win model"] += 1
    p0 = _model_at(rid, team, t)
    v = {H: 100 * ((won if af[H]["ended"] else _model_at(rid, team, t + int(H))) - p0) for H in HS}
    pre = 100 * (p0 - _model_at(rid, team, t - BEFORE_S)) if has_pre else None
    return p0, v, pre, t


def prices(D, M):
    """The prices fitted without each group of matches, the prices on every match (for the report), and how well the
    held-out prices foretell who wins. (These are the stand-in's: the fit is kept for a match the win model has no held-out reading of, and for a position
    that never happened. The price of the run is settled here: the win model's unless the stand-in was asked for, `default_prices`.)"""
    default_prices()
    X, y, g, foot = price_rows(D, M)
    folds = sorted(set(g.tolist()))
    B = {f: fit_prices(X[g != f], y[g != f]) for f in folds}
    full = fit_prices(X, y)
    p = np.array([chance(B[f], x) for x, f in zip(X, g)])
    gap_only = 1 / (1 + np.exp(-(X[:, 0] / SCALE[0]) * np.array([B[f][0] for f in g])))
    ll = lambda q: float(-np.mean(y * np.log(np.clip(q, 1e-6, 1)) + (1 - y) * np.log(np.clip(1 - q, 1e-6, 1))))
    cal = []
    for lo in np.arange(0, 1, 0.1):
        sel = (p >= lo) & (p < lo + 0.1)
        if sel.sum() >= 50: cal.append((round(float(lo), 1), int(sel.sum()), round(float(p[sel].mean()), 3), round(float(y[sel].mean()), 3)))
    spread = np.std(np.array([B[f] for f in folds]), axis=0)
    f_alone = fit_prices(np.column_stack([X[:, 0], foot]), y, (SCALE[0], 1.0))[1]           # the footman check: its price beside the strength gap alone, and beside everything priced
    f_beside = fit_prices(np.column_stack([X, foot]), y, SCALE + (1.0,))[-1]
    return B, {"footman_check": [25 * float(f_alone), 25 * float(f_beside)], "rows": int(len(y)), "beta": full.tolist(), "spread": spread.tolist(), "logloss": round(ll(p), 4), "logloss_strength_only": round(ll(gap_only), 4),
               "accuracy": round(float(np.mean((p > 0.5) == (y > 0.5))), 3), "calibration": cal}


# ---- the cases


# ---- the cases
def _e_mean(D, rid, pid, side, where="plays"):
    """The average energy of one side's backline monks at a play's decision (energy.py, R-683: the average told a little more than the lowest monk at most
    decisions, 2026-11-24): side "own" or "their" (the fight) or "team" (our team's every living monk). None where the match has no energy (R-672) or no
    monk of that side is read: a like spot fills a blank with the scenario's middle, so it leans nowhere. A plays file with no energy record stops (R-460)."""
    E = D["flag_cost"][rid].get("energy")
    if E is None: raise ValueError(f"the plays file carries no energy record for {rid}: run moments.py all again on this engine (R-460)")
    if not E["ok"]: return None
    r = E[where].get(pid)
    if r is None: raise ValueError(f"no energy reading for {pid} (R-460)")
    g = r["team"][0] if side == "team" else r[side]["monks"]
    return g["mean"] if g and g["n"] else None


def cases(D, M, B):
    """One case a flag play (Shadow of Haste runs set aside, R-456; the opening apart, R-541) or boost play, with the
    variables it is matched on and its priced result at each second read, from prices that never saw its match. A
    boost play and a flag already in hand carry their scenario and call; their run and our answer gets both from
    read_cases, at fixed seconds."""
    out, skipped = [], collections.Counter()
    for p in D["plays"]:
        if p["play"] not in ("flag", "boost") or "state" not in p: continue
        if p.get("soh") or p.get("runner_soh"): skipped["Shadow of Haste run (R-456)"] += 1; continue
        if p.get("opening"): skipped["the opening: a different decision (R-541)"] += 1; continue
        m, st, af = M[p["rid"]], p["state"], p["after"]
        if not m["winner"]: skipped["no winner recorded"] += 1; continue
        gap = m["gap"][p["team"]]
        HS = [H for H in HORIZONS if H in af]                  # the boost plays carry 90 and 180 s only
        ends = {H: None if af[H]["ended"] else position(st, af[H], gap, True) for H in HS}
        if st["flag_lead"] is None or af["90"]["lead"][0] is None or any(ends[H] is None and not af[H]["ended"] for H in ends): skipped["flag lead not read"] += 1; continue
        held, scen, call, in_hand = False, None, None, False
        if p["play"] == "boost":
            scen, call = "Their boost is 30 s away", {"run": "run a flag", "concede": "send no flag"}[p["call"]]
            held = p["call"] == "run" and not p["beside"]["denied"] and p.get("rest") in HELD_REST
        elif p["ours"] == "a flag already in hand":
            if not p.get("hand"): skipped["a flag in hand and their flag never got in: nothing to answer"] += 1; continue
            scen, call, in_hand = f"Their {p['their']}; our flag already in hand", p["hand"], True
        beta, won = B[m["fold"]], float(m["winner"] == p["team"])
        # the chance of winning at the decision, its change at each second read, and what the 60 s before the decision did to it, in win points: the test of a
        # call against what came before it (None in the first minute)
        p0, v, pre, _ = priced(beta, p["rid"], p["team"], gap, won, st, af, p.get("before"), HS, ends, at=p["t0"] if p["play"] == "boost" else None)
        x = [st["flag_lead"], st["boost_in"], st["main"][0], st["main"][1], af["90"]["morale"][0][0], af["90"]["morale"][1][0], gap, m["run_s"], 100 * p0]
        more = beats = None
        if "their_runner" in p:                                 # a flag play: what else can be seen at that second
            tr, tms, stp, eta = p["their_runner"], p["teams"], p["steps"], (p.get("clock") or {}).get("their_eta_s")
            # can the flag beat the boost (R-544)? With us holding the stand: their flag should be in before our boost lands, so the stand is under threat. With them
            # holding it: a run of ours from the stand should be in before their boost. Nobody holding it: no boost to beat
            if st["boost_in"] is not None:
                if st["stand"] == "own": beats = None if eta is None else eta < st["boost_in"]
                elif st["stand"] == "enemy": beats = BACK_AND_RUN * m["run_s"] < st["boost_in"]
            more = [st["res_in"], stp[0], stp[1], float(tr["monks"] > 0), tr["speed"], tms["snare"][1], tms["snare"][0], eta, None if beats is None else float(beats), _e_mean(D, p["rid"], p["id"], "their")]
        out.append({"id": p["id"], "rid": p["rid"], "fold": m["fold"], "team": p["team"], "t": p["t0"], "kind": p["play"], "scenario": scen, "call": call, "x": x, "more": more, "v": v, "p0": p0,
                    "won": won, "held": held, "said": p["scenario"], "clock": p.get("clock"), "stand": st["stand"], "their": p.get("their"), "in_hand": in_hand, "beats": beats,
                    "their_flag": (p.get("beside") or {}).get("their_flag"), "boosts": {H: af[H]["boosts"] for H in HS},
                    "their_runner": p.get("their_runner"), "our_runner": p.get("our_runner"), "snares": (p.get("teams") or {}).get("snare"), "t1": p["t1"],
                    "our_capped": p["tests"].get("our flag is capped"), "main_deaths": (p.get("beside") or {}).get("deaths_at_the_main_fight"),
                    "from_cap": bool((p.get("clock") or {}).get("from_cap")), "flag_up": p.get("our_flag_up"), "up_after": p.get("flags_up_after"), "pre": pre, "track": p.get("track"), "lead": {H: af[H]["lead_change"] for H in HS}, "quiet": {H: af[H]["deaths"] == [0, 0] and af[H]["npcs"] == [0, 0] for H in HS},
                    "hard": {H: {"deaths": af[H]["deaths"], "npcs": af[H]["npcs"], "lead_change": af[H]["lead_change"], "boosts": af[H]["boosts"]} for H in HS}})
    return out, skipped


def _delay(c):
    """Seconds from the decision's clock to our runner setting off, None when we sent nobody. The clock (`anchor` on
    the play) is their runner's set-off; where our runner was already out when theirs set off it is our cap."""
    k = c["clock"]
    return None if k["our_off"] is None else k["our_off"] - k["anchor"]


def answering(C):
    """The cases of their run and our answer that can be read at a fixed second."""
    return [c for c in C if c["kind"] == "flag" and not c["in_hand"] and c["clock"] and c["stand"] in ("own", "enemy")]


def read_cases(C):
    """Our answer to their run as it stands 15 and 30 s after their runner set off (R-542, R-543). At each read their
    run is still under way, and we had sent nobody by the read before; the call is whether a runner of ours has set
    off by now (the second player of a double run told apart), or none yet. Reads, windows and position are on one
    clock (R-546). Where our own runner was already out when theirs set off, the decision is another one, read from
    our cap with their flag still on its way: run again, or not (R-546); its cases are scenarios of their own."""
    out = []
    for c in answering(C):
        k, delay = c["clock"], _delay(c)
        for n, R in enumerate(READS):
            if k["their_end"] <= k["anchor"] + R: break                             # their run is over: nothing left to answer
            if n and delay is not None and delay <= READS[n - 1]: break             # we had already sent a runner by the read before
            sent = delay is not None and delay <= R
            if c["from_cap"]: name = f"Our flag just in, their {c['their']} still on its way; {R} s after our cap" + (f", nobody sent by {READS[n - 1]} s" if n else "")
            else: name = f"Their {c['their']}; {'we hold the stand' if c['stand'] == 'own' else 'they hold the stand'}; {R} s after their runner set off" + (f", nobody sent by {READS[n - 1]} s" if n else "")
            out.append(dict(c, read=R, scenario=name, call=(DOUBLE if k["our_double"] else SENT) if sent else NONE))
    return out


class Scenario:
    """The cases of one scenario, laid out for finding the nearest."""
    def __init__(self, C, chance_weight=0.0):
        self.C = C
        self.extended = all(c["more"] is not None for c in C)   # the added variables, where every case of the scenario has them (the flag plays)
        X = np.array([[np.nan if v is None else v for v in (c["x"] + c["more"] if self.extended else c["x"])] for c in C], float)
        with np.errstate(all="ignore"):
            import warnings
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                med = np.nanmedian(X, axis=0)
        med = np.where(np.isnan(med), 0.0, med)
        X = np.where(np.isnan(X), med, X)                       # a variable not read for a case: the scenario's middle, so it leans nowhere
        sd = X.std(axis=0); sd[sd == 0] = 1.0
        self.Z = (X - X.mean(axis=0)) / sd
        if chance_weight:                                       # R-988: the chance of winning at the call as one more column, counted `chance_weight` times a variable (the usual result's like spots; the cards' and the tests' are as they were)
            p0 = np.array([100 * c["p0"] for c in C]); self.Z = np.column_stack([self.Z, chance_weight * (p0 - p0.mean()) / (p0.std() or 1.0)])
        self.names = list(VARS + MORE) if self.extended else list(VARS)
        self.rid = np.array([c["rid"] for c in C]); self.fold = np.array([c["fold"] for c in C]); self.call = np.array([c["call"] for c in C])
        self.calls = [k for k, _ in collections.Counter(self.call.tolist()).most_common()]
        self.v = {H: np.array([c["v"][H] for c in C]) for H in HORIZONS if all(H in c["v"] for c in C)}
        self.y = dict(self.v, pre=np.array([np.nan if c.get("pre") is None else c["pre"] for c in C], float), p0=np.array([100 * c["p0"] for c in C]))
        self._b = {}

    def slope(self, call, fold, key):
        """How the outcome `key` runs with the matching variables among the cases of one call, from the other groups
        of matches: a straight fit, held towards no slope (ridge), used to set a call's nearest cases level with
        the case they are read for. None where the call has too few cases to carry it (under LEVEL_MIN): no levelling."""
        k = (call, int(fold), key)
        if k not in self._b:
            ok = (self.call == call) & (self.fold != fold) & ~np.isnan(self.y[key])
            if ok.sum() < LEVEL_MIN: self._b[k] = None
            else:
                Zc, yc = self.Z[ok], self.y[key][ok]
                A = Zc - Zc.mean(axis=0)
                self._b[k] = np.linalg.solve(A.T @ A + RIDGE * np.eye(A.shape[1]), A.T @ (yc - yc.mean()))
        return self._b[k]

    def level(self, i, j, call, key):
        """The outcome `key` among the cases j of `call`, set level with case i: each neighbour's outcome less what
        its own distance from case i on the matching variables is worth (nearest cases are never the same spot, and
        the rarer call's nearest are further off). The mean, its spread with the plays of one match as one draw,
        the plays and the matches. Without enough cases to fit the slope it is the plain mean."""
        j = j[~np.isnan(self.y[key][j])]
        if len(j) == 0: return None
        b = self.slope(call, self.fold[i], key)
        v = self.y[key][j] - ((self.Z[j] - self.Z[i]) @ b if b is not None else 0.0)
        mu = float(v.mean()); res = collections.defaultdict(float)
        for r, e in zip(self.rid[j], v - mu): res[r] += e
        G = len(res)
        return mu, math.sqrt(sum(e * e for e in res.values()) * (G / (G - 1) if G > 1 else 1)) / len(v), len(v), G

    def near(self, i, call, K, heldout):
        """The K nearest cases that made `call`, from other matches (heldout: from other groups of matches)."""
        ok = (self.call == call) & ((self.fold != self.fold[i]) if heldout else (self.rid != self.rid[i]))
        j = np.flatnonzero(ok)
        if len(j) == 0: return j
        d = ((self.Z[j] - self.Z[i]) ** 2).sum(axis=1)
        return j[np.argsort(d, kind="stable")[:K]]

    def worth(self, j, H):
        """The mean priced result of those cases, and its spread with the plays of one match taken as one draw."""
        v = self.v[H][j]; n = len(v); mu = float(v.mean())
        res = collections.defaultdict(float)
        for r, e in zip(self.rid[j], v - mu): res[r] += e
        G = len(res)
        se = math.sqrt(sum(e * e for e in res.values()) * (G / (G - 1) if G > 1 else 1)) / n
        return mu, se, n, G

    def read(self, i, K, heldout, H="180"):
        """Each call's worth at case i, the advice, and the verdict on the call the team made."""
        W = {}
        for a in self.calls:
            j = self.near(i, a, K, heldout)
            if len(j) < MIN_PLAYS or len(set(self.rid[j].tolist())) < MIN_MATCHES: continue
            mu, se, n, G = self.level(i, j, a, H); W[a] = {"worth": mu, "se": se, "plays": n, "matches": G, "near": j, "plain": float(self.v[H][j].mean())}
            # like cases have to stand round the case: where its own chance of winning lies outside nine in ten of a call's nearest cases, they are all to one side
            # of it and the levelling would be reading beyond them (옷옷옷옷 v RACK 6:15, a team at 92% in its own pit): no verdict from such a spot
            lo_, hi_ = np.percentile(self.y["p0"][j], [5, 95]); W[a]["beside"] = bool(lo_ <= self.y["p0"][i] <= hi_)
        out = {"calls": W, "advice": None, "clear": False, "verdict": "too few cases", "margin": None, "range": None}
        if len(W) < 2: return out
        order = sorted(W, key=lambda a: -W[a]["worth"])
        best, nxt = order[0], order[1]
        d, se = W[best]["worth"] - W[nxt]["worth"], math.hypot(W[best]["se"], W[nxt]["se"])
        out.update(advice=best, clear=d - Z * se > 0, margin=d, range=[d - Z * se, d + Z * se])
        if not (W[best]["beside"] and W[nxt]["beside"]):
            out.update(clear=False, verdict="an unusual spot: no like cases round it", unusual=True); return out
        c = self.call[i]
        if c in W:
            alt = next(a for a in order if a != c)
            d2, se2 = W[c]["worth"] - W[alt]["worth"], math.hypot(W[c]["se"], W[alt]["se"])
            out.update(verdict="right" if d2 - Z * se2 > 0 else "wrong" if d2 + Z * se2 < 0 else "no clear difference", against=alt, mine=[d2, d2 - Z * se2, d2 + Z * se2])
        else: out["verdict"] = "too few cases of this call"
        return out


def choose_k(S):
    """The K that best foretells a case's own priced result at 180 s from the K nearest cases of the same call in
    other groups of matches: the mean squared miss, over every scenario."""
    err = {}
    for K in K_TRY:
        miss = []
        for s in S.values():
            for i in range(len(s.C)):
                j = s.near(i, s.call[i], K, True)
                if len(j) >= MIN_PLAYS: miss.append((s.v["180"][i] - s.v["180"][j].mean()) ** 2)
        err[K] = (float(np.mean(miss)), len(miss))
    return min(err, key=lambda k: err[k][0]), err


# ---- the held-out advice test
def _effect(rows, col):
    """The difference between matched and unmatched in `col`, set against the same scenario and position: a straight
    fit on a matched flag, the scenario, the chance of winning at the start and the matching variables."""
    scen = sorted({r["scenario"] for r in rows})
    w = max(len(r["z"]) for r in rows)                           # scenarios matched on fewer variables: nothing in the columns they do not have
    A = np.array([[1.0, float(r["matched"]), r["p0"]] + [float(r["scenario"] == s) for s in scen[1:]] + list(r["z"]) + [0.0] * (w - len(r["z"])) for r in rows])
    yv = np.array([r[col] for r in rows])
    return float(np.linalg.lstsq(A, yv, rcond=None)[0][1])


def advice_test(S, K, H="180", drop_held=False):
    """Held out: the advice for every case from the other nine groups of matches, judged on the priced result H
    seconds on. Among cases with clear advice, the teams that matched it against those that did not."""
    import random
    rows, tally = [], collections.Counter()
    for name, s in S.items():
        for i, c in enumerate(s.C):
            if drop_held and c["held"]: continue
            r = s.read(i, K, True, H)
            tally["cases"] += 1
            if r["advice"] is None: tally["too few cases"] += 1; continue
            if not r["clear"]: tally["no clear advice"] += 1; continue
            tally["clear advice"] += 1
            rows.append({"rid": c["rid"], "scenario": name, "matched": c["call"] == r["advice"], "advice": r["advice"], "call": c["call"], "p0": c["p0"], "z": s.Z[i].tolist(),
                         "v": c["v"][H], "end": 100 * (c["won"] - c["p0"]), "pre": c.get("pre")})
    out = {"tally": dict(tally), "rows": len(rows), "matched": sum(r["matched"] for r in rows), "advice": dict(collections.Counter(r["advice"] for r in rows))}
    if out["matched"] < MIN_PLAYS or len(rows) - out["matched"] < MIN_PLAYS: out["verdict"] = "too few to call"; return out
    rnd = random.Random(7); by = collections.defaultdict(list)
    for r in rows: by[r["rid"]].append(r)
    ids = sorted(by)
    for col in ("v", "end", "pre"):                                              # "pre": the same test on the 60 s before the decision, which no answer can change (SPEC 5, rule 4)
        use = [r for r in rows if r[col] is not None]
        if col == "pre" and (sum(r["matched"] for r in use) < MIN_PLAYS or len(use) - sum(r["matched"] for r in use) < MIN_PLAYS): continue
        byc = collections.defaultdict(list)
        for r in use: byc[r["rid"]].append(r)
        idc = sorted(byc)
        e = _effect(use, col); draws = []
        for _ in range(DRAWS):
            R = [r for k in (rnd.choice(idc) for _ in idc) for r in byc[k]]
            if 0 < sum(r["matched"] for r in R) < len(R): draws.append(_effect(R, col))
        draws.sort()
        lo, hi = draws[int(0.05 * len(draws))], draws[int(0.95 * len(draws)) - 1]
        raw = [float(np.mean([r[col] for r in use if r["matched"] == b])) for b in (True, False)]
        out[col] = {"effect": e, "range": [lo, hi], "matched_mean": raw[0], "unmatched_mean": raw[1], "verdict": "better" if lo > 0 else "worse" if hi < 0 else "no clear difference"}
    out["matches"] = len(ids)
    return out


def _two(rows, f, a=(SENT, DOUBLE), b=(NONE,)):
    """The mean of f among the calls a less its mean among the calls b, with a 90% range that takes the plays of one
    match as one draw. None under the floor."""
    out = []
    for calls in (a, b):
        R = [(c, f(c)) for c in rows if c["call"] in calls and f(c) is not None]
        if len(R) < MIN_PLAYS or len({c["rid"] for c, _ in R}) < MIN_MATCHES: return None
        v = np.array([x for _, x in R], float); mu = float(v.mean()); res = collections.defaultdict(float)
        for (c, _), e in zip(R, v - mu): res[c["rid"]] += e
        G = len(res); out.append((mu, math.sqrt(sum(e * e for e in res.values()) * G / (G - 1)) / len(v), len(v)))
    d, se = out[0][0] - out[1][0], math.hypot(out[0][1], out[1][1])
    return d, d - Z * se, d + Z * se, out[0][2], out[1][2]


_fmt = lambda g, flags=False: "too few" if not g else (f"{g[0]:+.2f} ({g[1]:+.2f} to {g[2]:+.2f})" if flags else f"{g[0]:+.1f} ({g[1]:+.1f} to {g[2]:+.1f})")


def given(C, pr):
    """His given (R-542), read with their runner 30 s into a run still under way, whatever we had done by 15 s: a
    runner sent by then against none. Its half on flags is T12 in truths.py. Its other half ("if you stay and don't
    kill or get any other advantage, you should be at a disadvantage") is read where nobody and no NPC dies meanwhile,
    and apart by whether the flag can beat the boost: with us holding the stand, a flag of theirs that cannot beat our
    boost threatens nothing, and a team that sends nobody there gets its boost."""
    R = [dict(c, call=SENT if (_delay(c) is not None and _delay(c) <= 30) else NONE) for c in answering(C) if not c["from_cap"] and c["clock"]["their_end"] > c["clock"]["their_off"] + 30]
    res = {"cases": len(R)}
    pr(f"\n4. His given (R-542), their runner 30 s into a run still under way ({len(R)} cases): a runner sent by then, less none (+ is the runner ahead)")
    g = _two(R, lambda c: c["lead"]["90"]); res["flags 90 s"] = g
    pr(f"   In flags, 90 s on: {_fmt(g, True)}" + (f" [{g[3]} sent, {g[4]} not]" if g else "") + ("   HOLDS" if g and g[1] > 0 else "   FAILS" if g and g[2] < 0 else "   NOT CLEAR"))
    pr("   In win points, where nobody and no NPC dies in the 90 s (a stay with no kill should be worse off, so + is expected):")
    for stand, words in (("own", "we hold the stand"), ("enemy", "they hold the stand")):
        for label, rows in ((f"{words}, every such case", [c for c in R if c["stand"] == stand]),
                            (f"{words}, {'their flag should be in before our boost' if stand == 'own' else 'a run of ours could be in before their boost'}", [c for c in R if c["stand"] == stand and c["beats"] is True]),
                            (f"{words}, {'their flag cannot be in before our boost' if stand == 'own' else 'a run of ours could not be in before their boost'}", [c for c in R if c["stand"] == stand and c["beats"] is False])):
            q = [c for c in rows if c["quiet"]["90"]]
            g90, g180, fl = _two(q, lambda c: c["v"]["90"]), _two(q, lambda c: c["v"]["180"]), _two(q, lambda c: c["lead"]["90"])
            ob = _two(q, lambda c: c["boosts"]["90"][0])
            word = "   HOLDS" if g90 and g90[1] > 0 else "   AGAINST" if g90 and g90[2] < 0 else "   NOT CLEAR" if g90 else ""
            res[label] = {"cases": len(q), "win points 90 s": g90, "win points 180 s": g180, "flags 90 s": fl, "own boosts 90 s": ob}
            pr(f"     {label}: 90 s on {_fmt(g90)}{word}; 180 s on {_fmt(g180)}; flags 90 s on {_fmt(fl, True)}; own boosts landed in 90 s {_fmt(ob, True)}" + (f" [{g90[3]} sent, {g90[4]} not]" if g90 else f" [{len(q)} cases]"))
        # all else equal in full: nobody and no NPC dies and no boost lands for either side, so that only the flags differ
        q = [c for c in R if c["stand"] == stand and c["quiet"]["90"] and c["boosts"]["90"] == [0, 0]]
        g90, fl = _two(q, lambda c: c["v"]["90"]), _two(q, lambda c: c["lead"]["90"])
        word = "   HOLDS" if g90 and g90[1] > 0 else "   AGAINST" if g90 and g90[2] < 0 else "   NOT CLEAR" if g90 else ""
        res[f"{words}, and no boost lands"] = {"cases": len(q), "win points 90 s": g90, "flags 90 s": fl}
        pr(f"     {words}, and no boost lands for either side either: 90 s on {_fmt(g90)}{word}; flags 90 s on {_fmt(fl, True)}" + (f" [{g90[3]} sent, {g90[4]} not]" if g90 else f" [{len(q)} cases]"))
    return res


# ---- what the advice was, what a team that holds off goes on to do, and the run in answer (2026-11-19, his asks)
def _mean(rows, f):
    """The mean of f over rows with a 90% range that takes the plays of one match as one draw; None under the floor."""
    R = [(c, f(c)) for c in rows if f(c) is not None]
    if len(R) < MIN_PLAYS or len({c["rid"] for c, _ in R}) < MIN_MATCHES: return None
    v = np.array([float(x) for _, x in R]); mu = float(v.mean()); res = collections.defaultdict(float)
    for (c, _), e in zip(R, v - mu): res[c["rid"]] += e
    G = len(res); se = math.sqrt(sum(e * e for e in res.values()) * G / (G - 1)) / len(v)
    return mu, mu - Z * se, mu + Z * se, len(v)


_pct = lambda g: "too few" if not g else f"{100 * g[0]:.0f}% ({100 * g[1]:.0f} to {100 * g[2]:.0f})"
_num = lambda g, d=1: "too few" if not g else f"{g[0]:+.{d}f} ({g[1]:+.{d}f} to {g[2]:+.{d}f})"


def _where(c):
    m = c["_m"]; L = m.get("length_s")
    return f"{' v '.join(m['teams'])}, {m['map']}, {m['date']}" + (f", {L // 60}:{L % 60:02d} long" if L else "")


def advice_was(S, M, K, pr, graded=()):
    """What the advice was (his ask: "I also don't see what the advice actually was"): at the read 15 s after their
    runner set off, judged 180 s on, the advice as the held-out test gives it. For each holder of the stand: the cases
    where it says hold off, where it says send, and where it says nothing clear, each described by what a team could
    see at that second; what the teams did and how they fared; and moments to look at, with the second their runner
    set off."""
    out = {}
    look = (("we are up on numbers at the main fight", lambda c: c["x"][2] > c["x"][3]), ("we are down on numbers there", lambda c: c["x"][2] < c["x"][3]),
            ("we stand on their side of the stand", lambda c: None if c["more"][1] is None else c["more"][1] < 0), ("we stand on our own side of it", lambda c: None if c["more"][1] is None else c["more"][1] > 0),
            ("they stand on their own side of it", lambda c: None if c["more"][2] is None else c["more"][2] > 0),
            ("their runner is a backline monk", lambda c: c["more"][3] > 0), ("the flag can beat the boost", lambda c: c["beats"]),
            ("the base res is under 40 s away", lambda c: c["more"][0] < 40), ("we are the stronger team (by 100 points or more)", lambda c: c["x"][6] >= 100), ("we are the weaker team (by 100 or more)", lambda c: c["x"][6] <= -100))
    nums = (("flag lead, in flags", lambda c: c["x"][0], 2), ("seconds to the boost", lambda c: c["x"][1], 0), ("seconds their flag should take", lambda c: c["more"][7], 0),
            ("own morale (the eight summed)", lambda c: c["x"][4], 0), ("their morale", lambda c: c["x"][5], 0), ("their team's snares", lambda c: c["more"][5], 0))
    for name, s in S.items():
        if "single run" not in name or "; 15 s after their runner set off" not in name: continue
        R = [s.read(i, K, True, "180") for i in range(len(s.C))]
        G = {"hold off": [], "send a runner": [], "nothing clear": []}
        for c, r in zip(s.C, R):
            key = "nothing clear" if not r["clear"] else "hold off" if r["advice"] == NONE else "send a runner" if r["advice"] in (SENT, DOUBLE) else "nothing clear"
            G[key].append(dict(c, _margin=r["margin"] or 0, _m=M[c["rid"]]))
        pr(f"\n   {name}: the advice says hold off in {len(G['hold off'])}, send a runner in {len(G['send a runner'])}, nothing clear in {len(G['nothing clear'])}")
        o = out[name] = {k: {"cases": len(v)} for k, v in G.items()}
        pr(f"     {'what a team could see at that second':52} {'hold off':>12} {'send':>12} {'nothing clear':>14}")
        for label, f in look:
            sh = {k: (np.mean([bool(f(c)) for c in v if f(c) is not None]) if len([c for c in v if f(c) is not None]) >= MIN_PLAYS else None) for k, v in G.items()}
            for k in G: o[k][label] = sh[k]
            pr(f"     {label:52} " + " ".join(f"{('too few' if sh[k] is None else f'{100 * sh[k]:.0f}%'):>{w}}" for k, w in (("hold off", 12), ("send a runner", 12), ("nothing clear", 14))))
        for label, f, d in nums:
            mu = {k: (np.mean([f(c) for c in v if f(c) is not None]) if len([c for c in v if f(c) is not None]) >= MIN_PLAYS else None) for k, v in G.items()}
            for k in G: o[k][label] = mu[k]
            pr(f"     {label:52} " + " ".join(f"{('too few' if mu[k] is None else f'{mu[k]:+.{d}f}' if d else f'{mu[k]:.0f}'):>{w}}" for k, w in (("hold off", 12), ("send a runner", 12), ("nothing clear", 14))))
        for k, did in (("hold off", NONE), ("send a runner", SENT)):
            v = G[k]
            if not v: continue
            a, b = [c for c in v if c["call"] == did], [c for c in v if c["call"] != did]
            ga, gb = _mean(a, lambda c: c["v"]["180"]), _mean(b, lambda c: c["v"]["180"])
            o[k]["did as advised"] = {"cases": len(a), "win points 180 s": ga}; o[k]["did otherwise"] = {"cases": len(b), "win points 180 s": gb}
            pr(f"     where it says {k}: {len(a)} did, 180 s on {_num(ga)}; {len(b)} did otherwise, {_num(gb)}")
            best = sorted(v, key=lambda c: (c["rid"] not in graded, -c["_margin"]))[:3]
            o[k]["look at"] = [{"rid": c["rid"], "their_runner_sets_off": c["clock"]["their_off"], "said": c["said"], "call": c["call"]} for c in best]
            for c in best:
                pr(f"       look at: {_where(c)}; their runner sets off at {cl(c['clock']['their_off'])} ({c['said']}); {c['team']} at 15 s: {c['call']}; similar spots favour {k} by {c['_margin']:.1f} win points; "
                   f"what followed 180 s on {c['v']['180']:+.1f}: https://gvg.report/report/{c['rid']}#map")
    return out


def held_off(S, D, M, K, pr):
    """What a team with no runner out 15 s after theirs set off goes on to do, and how each path fares (his ask: is
    "hold off" advice, or teams seeing a run that is failing?). The paths: a runner 15 to 30 s after theirs; one
    later while their flag is still out; one only once their run has ended; none in the 90 s. Beside each: how often
    their flag got in, how often we pushed their flagger meanwhile, how often one of theirs died in the first 60 s.
    Then the test of the question: where the advice says hold off, the teams that held off against those that sent,
    apart by whether their flag got in."""
    push = collections.defaultdict(list)
    for p in D["plays"]:
        if p["play"] == "push flagger": push[(p["rid"], p["team"])].append((p["t0"], p["t1"]))
    out = {}
    def path(c):
        k, d = c["clock"], _delay(c)
        if d is None or d > 90 and k["our_off"] >= k["their_end"] + 30: return "no runner in the next 90 s" if (d is None or d > 90) else None
        if d <= 30: return "a runner 15 to 30 s after theirs"
        if k["our_off"] < k["their_end"]: return "a runner later, their flag still out"
        return "a runner once their run had ended"
    pushed = lambda c: any(t0 <= c["clock"]["their_end"] and t1 >= c["clock"]["their_off"] for t0, t1 in push.get((c["rid"], c["team"]), ()))
    for name, s in S.items():
        if "single run" not in name or "; 15 s after their runner set off" not in name: continue
        rows = [c for c in s.C if c["call"] == NONE]
        pr(f"\n   {name}: {len(rows)} with no runner yet. What they went on to do:")
        o = out[name] = {}
        by = collections.defaultdict(list)
        for c in rows: by[path(c) or "a runner later"].append(c)
        for k in ("a runner 15 to 30 s after theirs", "a runner later, their flag still out", "a runner once their run had ended", "no runner in the next 90 s"):
            v = by.get(k, [])
            if not v: continue
            g = _mean(v, lambda c: c["v"]["180"]); fl = _mean(v, lambda c: c["lead"]["180"])
            o[k] = {"cases": len(v), "their flag got in": float(np.mean([c["their_flag"] == "captured" for c in v])), "pushed their flagger": float(np.mean([pushed(c) for c in v])),
                    "a kill in 60 s": float(np.mean([c["hard"]["60"]["deaths"][1] > 0 for c in v])), "win points 180 s": g, "flags 180 s": fl}
            pr(f"     {k:40} {len(v):4} ({100 * len(v) // len(rows)}%): their flag got in {100 * o[k]['their flag got in']:.0f}%; we pushed their flagger {100 * o[k]['pushed their flagger']:.0f}%; "
               f"one of theirs died within 60 s {100 * o[k]['a kill in 60 s']:.0f}%; 180 s on {_num(g)} win points, flag lead {_num(fl, 2)}")
        R = [s.read(i, K, True, "180") for i in range(len(s.C))]
        adv = [dict(c) for c, r in zip(s.C, R) if r["clear"] and r["advice"] == NONE]
        pr(f"     where the advice says hold off ({len(adv)}), holding off less sending, 180 s on, in win points:")
        for label, sub in (("every such case", adv), ("their flag got in", [c for c in adv if c["their_flag"] == "captured"]), ("their flag did not get in", [c for c in adv if c["their_flag"] != "captured"])):
            g = _two(sub, lambda c: c["v"]["180"], a=(NONE,), b=(SENT, DOUBLE))
            cnt = collections.Counter(c["call"] == NONE for c in sub)
            o[f"hold off advised, {label}"] = {"held off": cnt[True], "sent": cnt[False], "held off less sent": g}
            pr(f"       {label:28} {_fmt(g)}   [{cnt[True]} held off, {cnt[False]} sent]")
        sh = lambda v: float(np.mean([c["their_flag"] == "captured" for c in v])) if v else float("nan")
        pr(f"       their flag got in after {100 * sh([c for c in adv if c['call'] == NONE]):.0f}% of the holds and {100 * sh([c for c in adv if c['call'] != NONE]):.0f}% of the sends there")
    return out


def run_in_answer(C, M, pr):
    """The run in answer, judged on whether it held even (R-540): our flag in, how long it took against a clean run
    for the hall (back to the spawn and the carry), what it cost at the main fight meanwhile, and the priced result.
    By who was sent, and by their team's snares. As it fell, set against nothing else: who a team sends follows from
    its build and its spot, so this says where to look, never who to send."""
    rows = [dict(c, _m=M[c["rid"]]) for c in answering(C) if not c["from_cap"] and c["our_runner"] and _delay(c) is not None and c["clock"]["our_off"] <= c["clock"]["their_end"]]
    for c in rows:
        took = c["t1"] - c["clock"]["our_off"]
        c["_late"] = (took / (BACK_AND_RUN * c["_m"]["run_s"])) if c["our_capped"] and took > 0 else None
        c["_net"] = None if not c["main_deaths"] else c["main_deaths"][0] - c["main_deaths"][1]
    pr(f"\n7. The run in answer ({len(rows)} runs set off while their flag was still out), as it fell")
    out = {"runs": len(rows)}
    def table(title, groups):
        pr(f"\n   {title}")
        pr(f"     {'':34} {'runs':>5}  {'our flag got in':>22}  {'time against a clean run':>26}  {'own less their deaths at main':>30}  {'win points 90 s on':>22}  {'180 s on':>22}")
        for label, v in groups:
            g = {"in": _mean(v, lambda c: c["our_capped"]), "late": _mean(v, lambda c: c["_late"]), "net": _mean(v, lambda c: c["_net"]), "v90": _mean(v, lambda c: c["v"]["90"]), "v180": _mean(v, lambda c: c["v"]["180"])}
            out[f"{title}: {label}"] = dict(g, runs=len(v))
            late = "too few" if not g["late"] else f"x{g['late'][0]:.2f} ({g['late'][1]:.2f} to {g['late'][2]:.2f})"
            pr(f"     {label:34} {len(v):5}  {_pct(g['in']):>22}  {late:>26}  {_num(g['net'], 2):>30}  {_num(g['v90']):>22}  {_num(g['v180']):>22}")
    table("every run", [("every run in answer", rows)])
    table("by our runner's line", [(k, [c for c in rows if line_of(c["our_runner"]) == k]) for k in ("a backline monk", "a midline player", "a frontline player")])
    names = [k for k, n in collections.Counter(c["our_runner"]["role"].rstrip(" 0123456789AB").strip() for c in rows).most_common() if n >= MIN_PLAYS]
    table("by our runner", [(k, [c for c in rows if c["our_runner"]["role"].rstrip(" 0123456789AB").strip() == k]) for k in names])
    sp = [c["our_runner"]["speed"] for c in rows]; lo, hi = np.percentile(sp, [33.3, 66.7])
    table("by our runner's speed skills", [("the slowest third", [c for c in rows if c["our_runner"]["speed"] <= lo]), ("the middle third", [c for c in rows if lo < c["our_runner"]["speed"] <= hi]), ("the fastest third", [c for c in rows if c["our_runner"]["speed"] > hi])])
    table("by our runner's self-defence", [("none on his bar", [c for c in rows if not c["our_runner"]["self_defence"]]), ("some on his bar", [c for c in rows if c["our_runner"]["self_defence"]])])
    sn = [c["snares"][1] for c in rows]; lo, hi = np.percentile(sn, [33.3, 66.7])
    table("by their team's snares", [("the fewest third", [c for c in rows if c["snares"][1] <= lo]), ("the middle third", [c for c in rows if lo < c["snares"][1] <= hi]), ("the most third", [c for c in rows if c["snares"][1] > hi])])
    table("by who holds the stand", [("we hold it", [c for c in rows if c["stand"] == "own"]), ("they hold it", [c for c in rows if c["stand"] == "enemy"])])
    return out


# ---- do the similar cases of each answer start level, and were they level before (2026-11-19)
def level_check(s, a=NONE, b=(SENT, DOUBLE)):
    """Were the teams that gave two answers on the same road before they gave them? The difference between the
    answers (a less b), over the cases of one scenario, in three things: the chance of winning at the decision
    second (plain: what the matching has to take out); what the 60 s before the decision had done to that chance,
    plain and set against the same position (a straight fit on the matching variables); and the 180 s after, set
    against the same position. The 60 s before is the test (SPEC 5, rule 4): it is matched on nowhere and no answer
    can change it, so a difference there says the answer marks the situation and what follows it is no advice.
    Ranges from drawing whole matches again."""
    import random
    idx = [i for i in range(len(s.C)) if s.call[i] == a or s.call[i] in b]
    isa = np.array([float(s.call[i] == a) for i in idx])
    if isa.sum() < MIN_PLAYS or (1 - isa).sum() < MIN_PLAYS: return {}
    rid = s.rid[idx]; by = collections.defaultdict(list)
    for n_, r in enumerate(rid): by[r].append(n_)
    ids, out = sorted(by), {}
    def est(y, adjust, rows):
        ok = rows[~np.isnan(y[rows])]
        if isa[ok].sum() < 5 or (1 - isa[ok]).sum() < 5: return None
        if not adjust: return float(y[ok][isa[ok] == 1].mean() - y[ok][isa[ok] == 0].mean())
        A = np.column_stack([np.ones(len(ok)), isa[ok], s.Z[idx][ok]])
        return float(np.linalg.lstsq(A, y[ok], rcond=None)[0][1])
    for label, key, adjust in (("chance of winning at the start, plain", "p0", False), ("the 60 s before, plain", "pre", False), ("the 60 s before, same position", "pre", True),
                               ("180 s on, plain", "180", False), ("180 s on, same position", "180", True)):
        if key not in s.y: continue
        y = s.y[key][idx]; allr = np.arange(len(idx)); e = est(y, adjust, allr)
        if e is None: continue
        rnd, dr = random.Random(7), []
        for _ in range(DRAWS):
            rows = np.array([n_ for k in (rnd.choice(ids) for _ in ids) for n_ in by[k]])
            d = est(y, adjust, rows)
            if d is not None: dr.append(d)
        dr.sort()
        out[label] = (e, dr[int(0.05 * len(dr))], dr[int(0.95 * len(dr)) - 1], int(isa.sum()), int(len(isa) - isa.sum()))
    return out


PATHS = ("a runner within 15 s", "a runner 15 to 90 s on", "no runner for 90 s")
def _path(c):
    d = _delay(c)
    return PATHS[2] if d is None or d > 90 else PATHS[0] if d <= 15 else PATHS[1]


def _fell_row(pr, label, v, out, indent="     "):
    if not v: return
    h = [c["hard"]["180"] for c in v]; m = lambda f: float(np.mean([f(x) for x in h if f(x) is not None]))
    pre = [c["pre"] for c in v if c.get("pre") is not None]
    row = {"cases": len(v), "win chance at the start": 100 * float(np.mean([c["p0"] for c in v])), "the 60 s before": float(np.mean(pre)) if pre else None, "their flag in": 100 * float(np.mean([c["their_flag"] == "captured" for c in v])),
           "flags": m(lambda x: x["lead_change"]), "net kills": m(lambda x: x["deaths"][1] - x["deaths"][0]), "own boosts": m(lambda x: x["boosts"][0]), "their boosts": m(lambda x: x["boosts"][1]),
           "net pit NPCs": m(lambda x: x["npcs"][1] - x["npcs"][0]), "win points": float(np.mean([c["v"]["180"] for c in v]))}
    out[label] = row
    pr(f"{indent}{label:38} {len(v):5}  {row['win chance at the start']:8.0f}%  {('' if row['the 60 s before'] is None else format(row['the 60 s before'], '+.1f')):>10}  {row['their flag in']:12.0f}%  {row['flags']:+6.2f}  {row['net kills']:+9.2f}  "
       f"{row['own boosts']:9.2f}  {row['their boosts']:11.2f}  {row['win points']:+10.1f}" + ("   (under the floor)" if len(v) < MIN_PLAYS else ""))


FELL_HEAD = f"{'':38} {'cases':>5}  {'started at':>9}  {'60 s before':>10}  {'their flag in':>13}  {'flags':>6}  {'net kills':>9}  {'own boost':>9}  {'their boost':>11}  {'win points':>10}"
def as_it_fell(C, pr):
    """What followed each answer, as it fell, 180 s on (his reading of 2026-11-19, the form he found clear): by how
    soon our runner set off, and for no runner by whether their flag got in. Beside each: the chance of winning the
    team started from and what the 60 s before had done to it, so that a row which only shows who was already
    winning is seen as that. A description: it compares nothing with a like spot, and is no advice."""
    out = {}
    groups = (("Their single run; we hold the stand", lambda c: not c["from_cap"] and c["their"] == "single run" and c["stand"] == "own"),
              ("Their single run; they hold the stand", lambda c: not c["from_cap"] and c["their"] == "single run" and c["stand"] == "enemy"),
              ("Our flag just in, their single run still on its way: run again, or not (from our cap)", lambda c: c["from_cap"] and c["their"] == "single run"))
    live = [c for c in answering(C) if c["clock"]["their_end"] > c["clock"]["anchor"] + READS[0]]
    pr(f"\n8. As it fell, 180 s on: what followed each answer (their run still under way {READS[0]} s in; a description, set against no like spot)")
    pr("   started at = own chance of winning at the decision second; 60 s before = what the minute before had done to it, in win points; flags = change in flag lead;")
    pr("   net kills = their deaths less ours; boosts = morale boosts landed; win points = change in the chance of winning.")
    for name, f in groups:
        R = [c for c in live if f(c)]
        pr(f"\n   {name} ({len(R)})"); pr("     " + FELL_HEAD)
        o = out[name] = {}
        for k in PATHS: _fell_row(pr, k, [c for c in R if _path(c) == k], o)
        none = [c for c in R if _path(c) == PATHS[2]]
        _fell_row(pr, "  no runner, their flag got in", [c for c in none if c["their_flag"] == "captured"], o)
        _fell_row(pr, "  no runner, their flag did not", [c for c in none if c["their_flag"] != "captured"], o)
    return out


# ---- what else changes the answer (stage 3), and the sentence for one decision (stage 4)
def _thirds(vals):
    v = sorted(x for x in vals if x is not None)
    return (v[len(v) // 3], v[2 * len(v) // 3]) if v else (0, 0)


def factor_list(s):
    """What a team can see at the second it has to answer, each as two or three plain groups."""
    lo, hi = _thirds([c["more"][6] for c in s.C])
    holder = "our" if "we hold the stand" in s.C[0]["scenario"] or "our cap" in s.C[0]["scenario"] else "their"
    return (
        ("Numbers at the main fight", lambda c: "we are up" if c["x"][2] > c["x"][3] else "we are down" if c["x"][2] < c["x"][3] else "even"),
        ("Their morale", lambda c: "two deaths' worth of penalty or more" if c["x"][5] <= -30 else "little or none"),
        ("Our morale", lambda c: "two deaths' worth of penalty or more" if c["x"][4] <= -30 else "little or none"),
        ("Their runner", lambda c: line_of(c["their_runner"])),
        ("Where our main team stands", lambda c: None if c["more"][1] is None else "on their side of the stand" if c["more"][1] < 0 else "at the stand" if c["more"][1] == 0 else "on our own side"),
        (f"Seconds to {holder} boost", lambda c: None if c["x"][1] is None else "under 60 s" if c["x"][1] < 60 else "60 s or more"),
        ("The flag can beat the boost", lambda c: None if c["beats"] is None else "yes" if c["beats"] else "no"),
        ("The base res", lambda c: None if c["more"][0] is None else "within 40 s" if c["more"][0] < 40 else "later"),
        ("Flag lead before their run", lambda c: "we are behind (half a flag or more)" if c["x"][0] <= -0.35 else "we are ahead (half a flag or more)" if c["x"][0] >= 0.35 else "level"),
        ("Strength", lambda c: "we are the stronger team" if c["x"][6] >= 100 else "we are the weaker team" if c["x"][6] <= -100 else "close"),
        ("Our snares, to slow their flag", lambda c: None if c["more"][6] is None else "the fewest third" if c["more"][6] <= lo else "the most third" if c["more"][6] > hi else "the middle third"),
        ("How long their flag should take", lambda c: None if c["more"][7] is None else "under 45 s" if c["more"][7] < 45 else "45 s or more"))


def factors(S, pr):
    """Stage 3 (2026-11-19): what else changes the answer. For each thing a team can see, in each of its groups: what
    holding off is worth, no runner out at 15 s less a runner out, in win points 180 s on, set against the same
    position (one straight fit on the matching variables for the scenario, with the answer's worth let differ by
    group; ranges from drawing whole matches again). A thing matters where the worth differs between its groups.
    A reading of where to look: many groups are read, so one in ten will look clear by chance, and none of it is
    advice until it holds on unseen matches."""
    import random
    out = {}
    pr("\n9. What else changes the answer: what holding off is worth (no runner out at 15 s, less a runner out), 180 s on, at the same position, by what a team can see")
    pr("   + = holding off is ahead; - = the runner is ahead. MATTERS: the worth differs between the groups beyond a 1 in 100 chance; MAY MATTER: beyond 1 in 20. Read as where to look: about one row in ten is clear by chance.")
    for name, s in S.items():
        if "single run" not in name or not (name.endswith("15 s after their runner set off") or name.endswith("15 s after our cap")): continue
        idx = np.array([i for i in range(len(s.C)) if s.call[i] in (NONE, SENT, DOUBLE)])
        isa = np.array([float(s.call[i] == NONE) for i in idx]); y = s.y["180"][idx]; Zs = s.Z[idx]; rid = s.rid[idx]
        by = collections.defaultdict(list)
        for n_, r in enumerate(rid): by[r].append(n_)
        ids = sorted(by)
        pr(f"\n   {name} ({len(idx)}: {int(isa.sum())} held off, {int(len(isa) - isa.sum())} sent)")
        o = out[name] = {}
        for label, f in factor_list(s):
            lev = [f(s.C[i]) for i in idx]
            names = [k for k, n in collections.Counter(x for x in lev if x is not None).most_common() if n >= MIN_PLAYS]
            names = [k for k in names if sum(1 for x, a in zip(lev, isa) if x == k and a) >= 10 and sum(1 for x, a in zip(lev, isa) if x == k and not a) >= 10]
            if len(names) < 2: continue
            G = np.array([[float(x == k) for k in names] for x in lev]); keep = G.sum(axis=1) > 0
            def est(rows):
                A = np.column_stack([np.ones(len(rows)), Zs[rows], G[rows][:, 1:], G[rows] * isa[rows][:, None]])
                return np.linalg.lstsq(A, y[rows], rcond=None)[0][-len(names):]
            base = np.flatnonzero(keep); e = est(base)
            rnd, dr = random.Random(7), []
            for _ in range(DRAWS):
                rows = np.array([n_ for k in (rnd.choice(ids) for _ in ids) for n_ in by[k] if keep[n_]])
                if len(rows) > Zs.shape[1] + 2 * len(names) + 5: dr.append(est(rows))
            dr = np.array(dr); lo_, hi_ = np.percentile(dr, 5, axis=0), np.percentile(dr, 95, axis=0)
            a_, b_ = int(np.argmax(e)), int(np.argmin(e)); gap = dr[:, a_] - dr[:, b_]
            # the two groups furthest apart are picked after seeing them, which flatters the gap: "matters" asks for the stricter 1 in 100, "may matter" for 1 in 20
            matters = "matters" if float(np.percentile(gap, 1)) > 0 else "may matter" if float(np.percentile(gap, 5)) > 0 else None
            o[label] = {"matters": matters, "gap": [float(e[a_] - e[b_]), float(np.percentile(gap, 5)), float(np.percentile(gap, 95))],
                        "groups": {k: {"held off": int(((G[:, n_] == 1) & (isa == 1)).sum()), "sent": int(((G[:, n_] == 1) & (isa == 0)).sum()), "worth": [float(e[n_]), float(lo_[n_]), float(hi_[n_])]} for n_, k in enumerate(names)}}
            pr(f"     {label}" + (f"   {matters.upper()}: {e[a_] - e[b_]:.1f} win points between its groups ({np.percentile(gap, 5):+.1f} to {np.percentile(gap, 95):+.1f})" if matters else "   (no clear difference between its groups)"))
            for n_, k in enumerate(names):
                g = o[label]["groups"][k]; w = "holding off ahead" if lo_[n_] > 0 else "the runner ahead" if hi_[n_] < 0 else "not clear"
                pr(f"       {k:40} {g['held off']:4} held off, {g['sent']:3} sent: {e[n_]:+5.1f} ({lo_[n_]:+.1f} to {hi_[n_]:+.1f})  {w}")
    return out


# morale is the replay's own record, each player's summed: a death by one's own Death Pact Signet carries no penalty there (R-884: Men v Crew 4:01, "Men -60"
# after five deaths, one of them the Derv's pact death at 3:41), so a team's figure is not its deaths times 15 (the readability test of 2026-11-29, afternoon)
MORALE_NOTE = "the eight summed, as the game records it: a death is -15, a boost +10, a death by one's own Death Pact Signet nothing"
PLACE = {0: "at the stand", 1: "at {own}'s footmen", 2: "at {own}'s door", 3: "in {own}'s base", 4: "in {own}'s pit", -1: "at {foe}'s footmen", -2: "at {foe}'s door", -3: "in {foe}'s base", -4: "in {foe}'s pit"}
CALL_WORDS = {NONE: "holding off (no runner out at {R} s)", SENT: "a runner out by {R} s", DOUBLE: "a double run started by {R} s"}
DID_WORDS = {NONE: "held off", SENT: "had a runner out", DOUBLE: "had started a double run"}
def _began(B, m, rid, team, D=None):
    """A team's chance of winning at 0:00 (0 to 1), by the same prices as the card's own chance and the same figure as the match report's start
    (`winchance`: the position at the first second of the match's series, which is the two teams' strength and next to nothing else), or the win model's
    reading at 0:00 for a match it prices. Said beside the chance at the decision, which without it reads as wrong (the readability test of 2026-11-29,
    evening: Men v Crew 4:01, Crew 8 v 6 with the stand, ahead on flags, Men at -60, and "Crew's chance of winning 32%": Men began the match at 84%).
    Without the match's series (`D` not given), the position level in everything but strength. None where the prices are not at hand."""
    if SERIES is not None and rid in SERIES: return _model_at(rid, team, 0)
    if B is None: return None
    beta = B[m["fold"]]
    S = ((D or {}).get("flag_cost") or {}).get(rid, {}).get("series")
    r = S["rows"][0] if S and S.get("rows") else None
    if r is None or r[1] is None: return chance(beta, [m["gap"][team]] + [0.0] * (len(SCALE) - 1))
    lord = (r[8] - r[9]) if r[8] is not None and r[9] is not None else 0.0
    aggr = (r[10] - r[11]) if r[10] is not None and r[11] is not None else 0.0
    p = chance(beta, [m["gap"][S["team"]], r[1], r[2] - r[3], r[4] - r[5], r[7] - r[6], lord, aggr])      # as `winchance` reads a row of the series
    return p if team == S["team"] else 1.0 - p


def _began_words(p):
    return "" if p is None else f" ({100 * p:.0f}% at 0:00)"


def runners(C, M):
    """{(match, team, second): role}: the runner of every flag run a card is written for, by the team that ran and the second he set off (for a card whose
    own play names no runner of its team: `card`). The match report's exporter builds the same and passes it to `card`."""
    return {(c["rid"], next(t for t in M[c["rid"]]["teams"] if t != c["team"]), c["clock"]["their_off"]): c["their_runner"]["role"]
            for c in C if c.get("clock") and (c.get("their_runner") or {}).get("role") and c["clock"].get("their_off") is not None}


VERDICT_WORDS = {"right": "the answer the data favours", "wrong": "against what the data favours", "no clear difference": "no clear difference either way", "an unusual spot: no like cases round it": "an unusual spot, no reading"}
def card(s, i, K, M, B=None, RUN=None, D=None):
    """One flag decision as sentences a player would use (stage 4; SPEC section 7, the query): the spot, what the
    team did, what followed, and what teams in similar spots got from each answer. The last line is a reading, not
    advice (the held-out test does not yet show a gain spot by spot)."""
    c = s.C[i]; m = M[c["rid"]]; k = c["clock"]; us = c["team"]; them = next(t for t in m["teams"] if t != us); R = c["read"]
    x, mo = c["x"], c["more"]; tr = c["their_runner"]["role"]; at = lambda sec: cl(sec)
    # every number is said with whose it is (his word, 2026-11-19: "I need to know clearly WHO the numbers favour (7v6 in favour of Team, fight at stand)")
    place = lambda st_, own, foe: PLACE.get(int(st_), "elsewhere").format(own=own, foe=foe) if st_ is not None else "place not read"
    up = f"{us} up by {x[2] - x[3]:.0f}" if x[2] > x[3] else f"{them} up by {x[3] - x[2]:.0f}" if x[3] > x[2] else "even"
    # every figure with its unit (the readability test of 2026-11-28): the flag lead is in flags (the tally of R-408), what followed is its change over the window,
    # and the similar-spots figures are each answer's change in win chance, in points
    flags_ = f"{us} ahead by {x[0]:.1f} flags" if x[0] >= 0.35 else f"{them} ahead by {-x[0]:.1f} flags" if x[0] <= -0.35 else "flags level"
    morale_ = lambda v: "no death penalty or boost" if v == 0 else f"{v:+.0f}"
    hold = f"{us} holds the stand" if c["stand"] == "own" else f"{them} holds the stand"
    # a cap that lands in the seconds after is said with it: who holds the stand at that second can be about to change (hold v RACK 10:49: RACK's flag has just
    # gone in and hold caps over it 3 s later)
    soon = [(u - (k["anchor"] - k["their_off"]), us if h == "own" else them) for u, h in ((c.get("track") or {}).get("caps") or [])]
    # a boost that a cap about to land takes away is said so ("옷옷옷옷 holds the stand (RACK caps 2 s later), boost in 32 s" read as a boost on its way: the
    # readability test of 2026-11-29, night). The figure stays: it is the stand as it is held at that second (R-547), which the card is matched on
    holder = us if c["stand"] == "own" else them
    # the cap is said by its team: with two caps about to land "that cap" read as the last named, the holder's own (HC v Team 10:23, "Team caps 1 s later,
    # HC caps 4 s later": the readability test of 2026-11-29, late night)
    lost = None if x[1] is None else next((who for rel, who in soon if 0 < rel <= min(15, x[1]) and who != holder), None)
    soon = [f"{who} caps {rel} s later" for rel, who in soon if 0 < rel <= 15]
    if soon: hold += " (" + ", ".join(soon) + ")"
    boost = "" if x[1] is None else f", boost in {x[1]:.0f} s" + (f" (lost to {lost}'s cap)" if lost else "")
    # a runner who waited back at his flag spawn from the gates did not set off: he takes the flag up (his words on Men v RACK 0:51, 2026-11-20: "Warrior was
    # waiting back, he didn't go back at 0:04"); a first flag that goes in over theirs is said so ("Men held the stand and RACK capped over (i.e. RACK didn't cap the first flag)"); and our own next
    # flag already up the field is said with the spot (Men v hold 2:07: "men already has flag in hand at stand")
    wb = k.get("their_waited_back")
    fu = c.get("flag_up")
    up_ = "" if not fu else f" {us}'s next flag is already up: " + (f"carried by its {fu['by']} {'in' if fu['where'].startswith(('the greater', 'the field')) else 'at'} {fu['where']}" if fu["carried"] else f"lying {'in' if fu['where'].startswith(('the greater', 'the field')) else 'at'} {fu['where']} since {at(fu['since'])}") + "."
    if c["from_cap"]:
        way = f"he waited back from {at(wb)} and took it up at {at(k['their_pick'])}" if wb is not None else f"he set off at {at(k['their_off'])}"
        goes = f"{us}'s first flag goes in, over {them}'s (in since {at(k['cap_over'])})," if k.get("cap_over") is not None else f"{us}'s flag goes in"
        if k.get("before_cap") is not None:
            # our next runner went back before our own flag was in: the decision to run again was made then (R-485), and the card is told from that second, with
            # who holds the stand at it and the cap about to land (R-547), never from the cap that follows
            sec_ = f"its {c['our_runner']['role']}" if c.get("our_runner") else "a runner"
            L = [f"{at(k['anchor'])}  {us}'s flag is {k['before_cap'] - k['anchor']} s from going in (at {at(k['before_cap'])}) and {them}'s {tr} is still on his way with theirs ({way}). Run again, or not? "
                 f"{us} sends {sec_} back for its next flag now, before its own is in" + (": a double run" if k["our_double"] else "") + f". {hold}{boost}."]      # (the flag "already up" at this second is the one about to go in: said above)
        else: L = [f"{at(k['anchor'])}  {goes} while {them}'s {tr} is still on his way with theirs ({way}). Run again, or not?{up_}"]
    elif wb is not None: L = [f"{at(k['anchor'])}  {them}'s {tr}, who waits back from {at(wb)}, takes up a flag at {at(k['their_pick'])} ({c['their']}). {hold}{boost}.{up_}"]
    else: L = [f"{at(k['anchor'])}  {them}'s {tr} sets off for a flag ({c['their']}). {hold}{boost}.{up_}"]
    L.append(f"    The spot: main fight {us} {x[2]:.0f} v {them} {x[3]:.0f} ({up}); {us}'s main team {place(mo[1], us, them)}, {them}'s {place(mo[2], them, us)}; morale {us} {morale_(x[4])}, {them} {morale_(x[5])} ({MORALE_NOTE}); "
             f"{flags_}; base res in {mo[0]:.0f} s; {us}'s chance of winning {100 * c['p0']:.0f}%{_began_words(_began(B, m, c['rid'], us, D))}.")
    d = _delay(c); who = (c.get("our_runner") or {}).get("role")
    # a runner who set off after their run was over is no answer to it, so the play names none ("Team sends a runner 47 s later": the readability test of
    # 2026-11-29, evening); his run is the other team's card, which names him, and the name is taken from there (`RUN`: {(match, team, second): role})
    if who is None and RUN and k.get("our_off") is not None: who = RUN.get((c["rid"], us, k["our_off"]))
    if d is None or d > 180: did = f"{us} sends nobody in the next three minutes."
    elif d < 0: raise ValueError(f"card {c['id']}: {us}'s runner set off {-d} s before the run he is told to answer (R-460: whoever set off first is sending; jobs.flag_plays)")
    elif k.get("before_cap") is not None: did = f"{us} runs again, its {'second runner' if k['our_double'] else 'runner'} gone before its flag was in" + (" (a double run)" if k["our_double"] else "") + "."
    else: did = f"{us} sends {('its ' + who) if who else 'a runner'} {d} s later" + (" (a double run)" if k["our_double"] else "") + "."
    L.append(f"    The answer: {did}")
    h = c["hard"]["180"]; tf = c["their_flag"]
    # a flag that goes in, or fails, after the 180 s is said as still out at their end, with what became of it beside it: the line is what followed inside the
    # window, and a cap seven minutes on read as part of it (the readability test of 2026-11-29: Men v Crew 4:53, "Men's flag in at 11:36")
    end = k["anchor"] + 180
    if k["their_end"] > end: theirs = f"{them}'s flag still out at the end of the 180 s (" + (f"it goes in later, at {at(k['their_end'])}" if tf == "captured" else f"it does not get in: {tf or 'not capped'}, {at(k['their_end'])}") + ")"
    else: theirs = f"{them}'s flag in at {at(k['their_end'])}" if tf == "captured" else f"{them}'s flag does not get in ({tf or 'not capped'}, {at(k['their_end'])})"
    if d is None or d > 180: ours = ""
    elif k.get("our_how") == "captured": ours = f"; {us}'s still out at the end of the 180 s (in later, at {at(k['our_end'])})" if k["our_end"] > end else f"; {us}'s in at {at(k['our_end'])}"
    else: ours = f"; {us}'s does not get in"
    lc = h["lead_change"]
    L.append(f"    What followed, 180 s on: {theirs}{ours}; flag lead change {'not read' if lc is None else format(lc, '+.2f') + ' flags for ' + us}; deaths {us} {h['deaths'][0]}, {them} {h['deaths'][1]}; boosts {us} {h['boosts'][0]}, {them} {h['boosts'][1]}; "
             f"{us}'s chance of winning {100 * c['p0']:.0f}% to {100 * c['p0'] + c['v']['180']:.0f}% ({c['v']['180']:+.1f}).")
    r = s.read(i, K, False, "180"); W = r["calls"]
    if len(W) < 2: L.append("    Similar spots: too few to compare the answers.")
    else:
        parts = "; ".join(f"{CALL_WORDS[a].format(R=R)} {w['worth']:+.1f} ({w['plays']} cases)" for a, w in sorted(W.items(), key=lambda kv: -kv[1]["worth"]))
        if r.get("unusual"): L.append(f"    Similar spots: an unusual spot ({us} at {100 * c['p0']:.0f}% to win); the nearest cases all lie to one side of it, so no reading. {us} {DID_WORDS[c['call']]}.")
        else:
            # the first figure is the gap of the two best answers, the team's own verdict its answer against the best of the others: where its answer is neither
            # of the two best the two halves speak of different pairs, and each says which (the readability test of 2026-11-29, afternoon: Men v Crew 12:23, "no
            # clear difference (0.4 ...). Crew held off: against what the data favours", holding off being 5.3 under the best). What "(120 cases)" counts and that the ranges are 90%
            # ranges is said once, in the file's `about` (`cards`), not on every card.
            two = "the two answers" if len(W) == 2 else "the two best answers"
            if r["clear"]: verdict = f"the data favours {CALL_WORDS[r['advice']].format(R=R)} by {r['margin']:.1f} win points ({r['range'][0]:+.1f} to {r['range'][1]:+.1f}) over the next best"
            else: verdict = f"no clear difference ({r['margin']:.1f} win points, {r['range'][0]:+.1f} to {r['range'][1]:+.1f}) between {two}"
            third = "mine" in r and c["call"] not in sorted(W, key=lambda a: -W[a]["worth"])[:2]
            own = "" if not third else f"{-r['mine'][0]:.1f} win points under the best answer ({-r['mine'][2]:+.1f} to {-r['mine'][1]:+.1f}), "
            mine = "" if "mine" not in r else f" {us} {DID_WORDS[c['call']]}: {own}{VERDICT_WORDS.get(r['verdict'], r['verdict'])}."
            L.append(f"    Similar spots, 180 s on, from the same position, the change in win chance (points) with each answer: {parts}: {verdict}.{mine}")
    # the second look is taken where nobody was sent by the first: a runner who goes at its own second is "a runner out by 30 s" there, so "still nobody sent"
    # was wrong on his card (the readability test of 2026-11-29: HC's card 2)
    if R != READS[0]: L = [f"    Second look, {R} s in (nobody sent by {READS[0]} s)" + L[-1].strip()[len("Similar spots"):]]
    # a card with no second look says why where the team had still sent nobody (`read_cases`: their run was over by then; Men v Crew 4:01, the readability
    # test of 2026-11-29, evening). Where it had sent a runner by the first look there is nothing more to ask, and nothing is said
    none2 = None
    if R == READS[0] and (d is None or d > READS[0]) and k["their_end"] <= k["anchor"] + READS[1]:
        none2 = f"No second look at {READS[1]} s: {them}'s run was over by then (" + (f"its flag in at {at(k['their_end'])}" if tf == "captured" else f"{tf or 'not capped'}, {at(k['their_end'])}") + ")."
    return "\n".join(L), {"no_second": none2, "id": c["id"], "lines": [x.strip() for x in L], "rid": c["rid"], "t": k["anchor"], "team": us, "read": R, "call": c["call"], "unusual": bool(r.get("unusual")), "compared": len(W) >= 2, "advice": r["advice"] if r["clear"] else None, "verdict": r["verdict"], "margin": r["margin"], "range": r["range"], "v180": c["v"]["180"]}


def cards(path, which="f1", out_json=None, site=None):
    """The sentence for every answer to a flag run (and every "run again, or not") in a set of whole games of the
    development set (default f1, the games he graded), or in one match by report id. In match order. `site`: also
    written as the rows of Model > Game review > Flag advice (`data/model/flag_cards.json` on main), one card a
    decision with its second look inside it; a card's id is its play's id, so his marks stay on it."""
    D, M, B, P, C, skipped, S = build(path)
    K, _ = choose_k(S)
    dv = json.load(open(os.path.join(REPO, "data", "model", "dev_set.json")))
    rids = [w["rid"] for w in sorted(dv["whole_game"], key=lambda w: w.get("part", 0)) if w.get("set") == which] or [r for r in M if r.startswith(which)]
    if not rids: sys.exit("no such set or match")
    print("Flag decisions as the engine reads them. \"Similar spots\" is a reading, not advice: spot by spot it does not yet hold on unseen matches. Times are match time; the first is the second to go to.")
    res = []
    RUN = runners(C, M)
    for rid in rids:
        m = M[rid]; L = m.get("length_s")
        rows = sorted(((s.C[i]["clock"]["anchor"], s.C[i]["read"], s.C[i]["team"], name, i) for name, s in S.items() if " after their runner set off" in name or " after our cap" in name
                       for i in range(len(s.C)) if s.C[i]["rid"] == rid))
        print(f"\n\n=== {' v '.join(m['teams'])}, {m['map']}, {m['date']}" + (f", {L // 60}:{L % 60:02d} long" if L else "") + f": https://gvg.report/report/{rid}#map")
        for _, R_, _, name, i in rows:
            text, rec = card(S[name], i, K, M, B, RUN, D); print(("\n" if R_ == READS[0] else "") + text + (f"\n    {rec['no_second']}" if rec.get("no_second") else "")); res.append(rec)
        first = [r for r in res if r["rid"] == rid and r["read"] == READS[0]]
        tally = collections.Counter(VERDICT_WORDS.get(r["verdict"], r["verdict"]) for r in first)
        if first: print(f"\n  In this game, at the first look: " + "; ".join(f"{k} {v}" for k, v in tally.most_common()))
    first = [r for r in res if r["read"] == READS[0]]
    tally = collections.Counter(VERDICT_WORDS.get(r["verdict"], r["verdict"]) for r in first)
    print(f"\nAll {len(rids)} games, {len(first)} decisions at the first look: " + "; ".join(f"{k} {v}" for k, v in tally.most_common()))
    if out_json: json.dump(res, open(out_json, "w"), ensure_ascii=False, indent=1, default=float)
    if site:
        import subprocess, datetime
        games = []
        for rid in rids:
            m, by = M[rid], collections.OrderedDict()
            for r in res:
                if r["rid"] != rid: continue
                if r["read"] == READS[0]:
                    head, spot, answer, followed, similar = r["lines"]
                    by[r["id"]] = {"id": r["id"], "t": r["t"], "team": r["team"], "head": head.split("  ", 1)[-1], "spot": spot, "answer": answer, "followed": followed, "similar": similar, "second": r.get("no_second"),
                                   "reading": bool(r["compared"] and not r["unusual"]), "verdict": VERDICT_WORDS.get(r["verdict"], r["verdict"])}
                elif r["id"] in by:                 # the second look with its own verdict: a card's `verdict` is the first look's only, and the two can part
                    by[r["id"]]["second"] = r["lines"][0]; by[r["id"]]["verdict_second"] = VERDICT_WORDS.get(r["verdict"], r["verdict"])
            games.append({"rid": rid, "teams": m["teams"], "map": m["map"], "date": m["date"], "length_s": m.get("length_s"), "cards": list(by.values())})
        _keep_marks(games, site)
        eng = subprocess.check_output(["git", "-C", REPO, "rev-parse", "--short", "HEAD"], text=True).strip()
        json.dump({"about": "The engine's sentence for every answer to a flag run, and every \"run again, or not\", in the games of set " + which + " (tools/replay_analysis/cases.py cards, on the engine branch). The first three lines of a card "
                            "are what happened; the similar-spots line is a reading, not advice (R-538). How to read a card: times are the match clock; the numbers of the main fight are "
                            "each team's main group at the second of the decision, wherever each stands (the places follow), and a runner who is only just setting off is still standing "
                            "in his; a player is said by his role, his profession or build in a word (Air Ele an air elementalist, AoB Derv an Avatar of Balthazar dervish, Mes/A the mesmer who "
                            "runs flags), with a number where two of a team share it, and a monk by his party slot (Prot is the monk in slot 6, then 7 Monk and 8 Monk; Monk 5 a monk in "
                            "another slot), with (WoC) where his bar holds Word of Censure; morale is the game's own record, a team's eight players summed (a death by one's own Death Pact Signet "
                            "carries no death penalty, R-884); the flag lead is a tally in flags (R-408): holding the stand counts as one flag, a team's next flag counts for as much of its run as it has "
                            "behind it (a flag carried half the way up is half a flag; one dropped or returned counts for less, or nothing), and up to half a flag more while the player "
                            "for the flag after it is already going back, so the lead moves as flags are carried, dropped and returned, not only at a cap; the chance of winning in brackets "
                            "is the team's chance at 0:00, as the match report gives it: the two teams' strength and next to nothing else, so a team ahead in the spot can still stand under 50%; a second look "
                            "is the same question 30 s in, for a team that had still sent nobody, and where there is none for such a team the card says why; \"(120 cases)\" beside an answer is the number of like cases nearest this spot, in which teams gave "
                            "that answer, that its figure is read from; every range in brackets is a 90% range. Shown on Model > Game review > Flag advice; his marks are in flag_card_marks.json."
                            " A card keeps the id it was first written with (`play` is its play now), so his marks stay on it; `changed` says what is told differently from the card he marked, and the page then asks for that card again; `gone` lists the cards he marked that are no longer written.",
                   "generated": datetime.date.today().isoformat(), "engine": eng, "set": which, "games": games}, open(site, "w"), ensure_ascii=False, indent=1, default=float)
    return res


def _substance(parts):
    """What a card says, without the figures that move a little with every fit: the head and the answer word for word, the spot and what followed without the
    chance of winning, and which answer the first look favours. `parts` = head, spot, answer, followed, similar."""
    import re
    head, spot, answer, followed, similar = (list(parts) + [""] * 5)[:5]
    # the units added on 2026-11-29 are words, not substance: a card he marked in the earlier words is read in the new ones before the two are compared
    spot = re.sub(r"ahead on flags by ([\d.]+)", r"ahead by \1 flags", spot)
    followed = re.sub(r"flag lead ([-+][\d.]+) for ", r"flag lead change \1 flags for ", followed).replace("flag lead not read", "flag lead change not read")
    # the same for a flag whose end lies after the 180 s (2026-11-29): the card he marked said "in at 11:36", the card now "still out at the end of the 180 s (it
    # goes in later, at 11:36)"; the same thing happened, so the new words are read as the old before the two are compared
    followed = re.sub(r"flag still out at the end of the 180 s \(it goes in later, at ([\d:]+)\)", r"flag in at \1", followed)
    followed = re.sub(r"flag still out at the end of the 180 s \(it does not get in: ([^()]*), ([\d:]+)\)", r"flag does not get in (\1, \2)", followed)
    followed = re.sub(r"'s still out at the end of the 180 s \(in later, at ([\d:]+)\)", r"'s in at \1", followed)
    # the morale note of 2026-11-29, afternoon (R-884), is words too: read as the old before the two are compared
    spot = spot.replace(f"({MORALE_NOTE})", "(the eight summed; a death is -15)")
    spot = re.sub(r"; [^;]*chance of winning \d+%( \([^();]*\))?\.?$", "", spot)
    followed = re.sub(r"; [^;]*chance of winning \d+% to \d+% \([-+][\d.]+\)\.?$", "", followed)
    # which answer the first look favours, whatever the words round it: "holding off (no runner out at 15 s) by 5.6 win points" and "a double run started by
    # 15 s by ..." were read as "no reading" (the pattern knew "holding off by" only), so a card with a reading was said to have none (옷옷옷옷 v RACK 2:13;
    # 19 of the 63 cards: the readability test of 2026-11-29, night). The answer alone is kept: its seconds in brackets and "over <the next best>" are words
    head = re.sub(r" \(lost to (that|[^()]*'s) cap\)", "", head)      # words of the same night: the boost a cap about to land takes away (its team named since)
    fav = re.search(r"the data favours (.+?) by [\d.]+ win points", similar)
    ans = re.sub(r" \([^()]*\)", "", fav.group(1).split(" over ")[0]).strip() if fav else None
    look = "the data favours " + ans if fav else "no clear difference" if "no clear difference" in similar else "no reading"
    return {"what happened": (head, spot, answer, followed), "the reading": look}


def _keep_marks(games, site, marks_file="flag_card_marks.json"):
    """His marks stay on the cards when the cards are written again (2026-11-20: all 61 were marked, and four changes to the reading rewrote a handful). A card
    takes the id of the card it was before (the same game, team and kind of decision, nearest in time and within 40 s), so the marks file, which is his, is never
    touched from here. A card he marked that now says something else in substance is given `changed`, in words, and the page asks for it again with his earlier
    marks beside it; one whose figures only moved with the fit is not. A marked card that is no longer written is listed under the game's `gone`."""
    prev = json.load(open(site)) if os.path.exists(site) else {"games": []}
    mp = os.path.join(os.path.dirname(site), marks_file)
    marks = json.load(open(mp)).get("games", {}) if os.path.exists(mp) else {}
    kind = lambda c: ("Run again" in c["head"], c.get("side"))
    for g in games:
        old = list(next((x["cards"] for x in prev["games"] if x["rid"] == g["rid"]), [])); mk = (marks.get(g["rid"]) or {}).get("marks", {})
        gone_before = next((x.get("gone", []) for x in prev["games"] if x["rid"] == g["rid"]), [])
        used = set()
        for c in g["cards"]:
            c["play"] = c["id"]
            o = min((o for o in old if o["id"] not in used and o["team"] == c["team"] and kind(o) == kind(c) and abs(o["t"] - c["t"]) <= 40), key=lambda o: abs(o["t"] - c["t"]), default=None)
            if o is None: continue
            used.add(o["id"]); c["id"] = o["id"]
        taken = collections.Counter(c["id"] for c in g["cards"])
        for c in g["cards"]:                                              # a new card whose play id is the kept id of another card
            if taken[c["id"]] > 1 and c["id"] == c["play"] and not any(o["id"] == c["id"] for o in old): c["id"] += "b"
        for c in g["cards"]:
            m = mk.get(c["id"])
            if not m or not m.get("text"): continue
            # a card he marked with "sends a runner 47 s later" and the same card now naming that runner ("sends its Monk 5 (WoC) 47 s later") tell one thing:
            # the name is words, and the card is not asked for again on its account
            mt = m["text"].split(" | ")
            x_ = re.match(r"(The answer: .+? sends) a runner (\d+ s later.*)$", mt[2]) if len(mt) > 2 else None
            if x_ and re.match(re.escape(x_[1]) + r" its .+? " + re.escape(x_[2]) + "$", c["answer"]): mt[2] = c["answer"]
            was, now = _substance(mt), _substance([c["head"], c["spot"], c["answer"], c["followed"], c["similar"]])
            diff = []
            if was["what happened"] != now["what happened"]: diff.append("what happened is told differently")
            if was["the reading"] != now["the reading"]: diff.append(f"the reading at the first look was \"{was['the reading']}\" and is now \"{now['the reading']}\"")
            if diff: c["changed"] = "Since you marked it: " + "; ".join(diff) + "."
        gone = [{"id": o["id"], "t": o["t"], "team": o["team"], "head": o["head"], "answer": o["answer"]} for o in old if o["id"] not in used and o["id"] in mk]
        gone += [x for x in gone_before if x["id"] in mk and not any(y["id"] == x["id"] for y in gone) and not any(c["id"] == x["id"] for c in g["cards"])]
        if gone: g["gone"] = sorted(gone, key=lambda x: x["t"])


# ---- the report
def build(path):
    D, M = load(path)
    B, P = prices(D, M)
    C, skipped = cases(D, M, B)
    by = collections.defaultdict(list)
    for c in [c for c in C if c["scenario"]] + read_cases(C): by[c["scenario"]].append(c)
    order = lambda n: (0 if "boost" in n else 3 if "in hand" in n else 2 if "after our cap" in n else 1, n.split(";")[0], n.split(";")[1] if ";" in n else "", n)
    S = {k: Scenario(by[k]) for k in sorted(by, key=order)}
    return D, M, B, P, C, skipped, S


def report(path, out_json=None):
    D, M, B, P, C, skipped, S = build(path)
    pr = print
    pr(f"Similar cases for the flag family (R-451, R-531, R-538 to R-544), on {len(M)} matches: {len(C)} cases" + "".join(f"; set aside, {k}: {v}" for k, v in skipped.items()))
    for k, v in D["_notes"].items():
        if v: pr(f"  note: {k}: {v}")
    pr("\n1. The price of a result: what each is worth to the chance of winning the match, from an even position")
    pr(f"   ({P['rows']:,} positions; fitted without the match priced; the spread is across the ten groups of matches)")
    for name, b, sp in zip(PRICE, P["beta"], P["spread"]):
        pr(f"   {name:42} {25 * b:+6.1f} win points   (spread {25 * sp:.1f})")
    fa, fb = P["footman_check"]
    pr(f"   A footman is not priced: beside the strength gap alone it is worth {fa:+.1f} win points, and beside the results above {fb:+.1f}" + (" (backwards: a reaction, not a price)" if fb < 0 else " (CHECK: no longer backwards; look again at leaving it out)"))
    pr(f"   Who wins, foretold on matches the prices never saw: {100 * P['accuracy']:.0f}% right; log loss {P['logloss']} against {P['logloss_strength_only']} from the strength gap alone")
    pr("   Foretold chance against what happened: " + "; ".join(f"{100 * a:.0f}% said, {100 * b:.0f}% won ({n:,})" for _, n, a, b in P["calibration"]))
    K, err = choose_k(S)
    pr(f"\n2. Similar cases. Matched on: {', '.join(VARS)}; and for their run and our answer also: {', '.join(MORE)}.")
    pr("   K (how many nearest cases a call is read from), by how well it foretells a case's own result: " + "; ".join(f"K {k}: miss {math.sqrt(e):.2f} win points ({n:,} cases)" for k, (e, n) in err.items()) + f". Chosen: {K}.")
    res = {"prices": P, "K": K, "k_error": {k: e for k, (e, n) in err.items()}, "scenarios": {}, "skipped": dict(skipped), "notes": D["_notes"]}
    for name, s in S.items():
        n = len(s.C); cnt = collections.Counter(s.call.tolist()); reads = " after their runner set off" in name or " after our cap" in name
        pr(f"\n   {name}: {n} cases in {len(set(s.rid.tolist()))} matches")
        for a in s.calls:
            sel = s.call == a
            hd = [c["hard"]["180"] for c, ok in zip(s.C, sel) if ok]
            mean = lambda f: float(np.mean([f(h) for h in hd]))
            lc = [h["lead_change"] for h in hd if h["lead_change"] is not None]
            pr(f"     {a:34} {cnt[a]:5}   as it fell, 180 s on: {s.v['180'][sel].mean():+5.1f} win points; flag lead {np.mean(lc):+.2f}; deaths {mean(lambda h: h['deaths'][0]):.2f} own, {mean(lambda h: h['deaths'][1]):.2f} theirs; "
               f"NPCs lost {mean(lambda h: h['npcs'][0]):.2f} own, {mean(lambda h: h['npcs'][1]):.2f} theirs" + ("" if cnt[a] >= MIN_PLAYS else "   (under the floor: no verdict)"))
        out = res["scenarios"][name] = {"cases": n, "calls": dict(cnt)}
        if reads:
            out["a runner less none"] = {}
            for H in HORIZONS:
                fl, wp = _two(s.C, lambda c: c["lead"][H]), _two(s.C, lambda c: c["v"][H]); out["a runner less none"][H] = {"flags": fl, "win points": wp}
                pr(f"     a runner sent (single or double) less none yet, {H:>3} s on: flag lead {_fmt(fl, True)}; win points {_fmt(wp)}")
        if reads:
            lv = level_check(s); out["level check"] = lv
            g = lv.get("the 60 s before, same position")
            if g:
                mark = "level" if g[1] <= 0 <= g[2] else "NOT LEVEL: the answer marks the situation here, and what follows it is no advice"
                pr(f"     were the two answers on the same road before? none yet less a runner sent: chance of winning at that second {_fmt(lv['chance of winning at the start, plain'])} points; what the 60 s before had done to it")
                pr(f"     {_fmt(lv['the 60 s before, plain'])} plain, {_fmt(g)} set against the same position: {mark}. 180 s on: {_fmt(lv['180 s on, plain'])} plain, {_fmt(lv['180 s on, same position'])} set against the same position")
        R = [s.read(i, K, False) for i in range(n)]
        adv = collections.Counter((r["advice"], r["clear"]) for r in R if r["advice"]); ver = collections.Counter(r["verdict"] for r in R)
        out.update(verdicts=dict(ver), clear_advice={a: v for (a, c), v in adv.items() if c})
        if not adv: pr("     no two calls with enough cases: no verdict in this scenario"); continue
        clear = sum(v for (a, c), v in adv.items() if c)
        pr("     in similar spots, 180 s on, the better call is: " + ("; ".join(f"{a} in {v} ({100 * v // n}%)" for (a, c), v in sorted(adv.items(), key=lambda kv: -kv[1]) if c) or "nowhere clear")
           + f"; no clear difference in {n - clear - ver['too few cases']} ({100 * (n - clear - ver['too few cases']) // n}%)" + (f"; too few cases in {ver['too few cases']}" if ver["too few cases"] else ""))
    pr("\n3. The held-out advice test: where the advice is clear, did teams that matched it do better? (advice and prices from the other nine groups of matches;")
    pr("   matched against not matched in win points, set against the same scenario and position, with its 90% range)")
    res["advice_test"] = {}
    def line(label, t):
        res["advice_test"][label] = t; ta = t["tally"]
        adv = "; ".join(f"{k} {v}" for k, v in sorted(t["advice"].items(), key=lambda kv: -kv[1]))
        if "v" not in t: pr(f"   {label}: {ta.get('cases', 0)} cases, clear advice in {t['rows']}: too few to call (matched {t['matched']})" + (f" [{adv}]" if adv else "")); return
        e, en = t["v"], t["end"]
        b4 = t.get("pre")
        pr(f"   {label}: {ta.get('cases', 0)} cases, clear advice in {t['rows']} ({adv}), matched {t['matched']}: {e['effect']:+.1f} ({e['range'][0]:+.1f} to {e['range'][1]:+.1f}) {e['verdict']}; "
           f"in how the match ended {en['effect']:+.1f} ({en['range'][0]:+.1f} to {en['range'][1]:+.1f})"
           + ("" if not b4 else f"; in the 60 s before {b4['effect']:+.1f} ({b4['range'][0]:+.1f} to {b4['range'][1]:+.1f})" + ("" if b4["range"][0] <= 0 <= b4["range"][1] else " NOT LEVEL")))
    boost = {k: s for k, s in S.items() if "boost" in k}
    for H in ("90", "180"):
        line(f"their boost 30 s away, every case, {H} s on", advice_test(boost, K, H))
        line(f"their boost 30 s away, without the flag only held at home, {H} s on", advice_test(boost, K, H, drop_held=True))
    for R in READS:
        Sx = {k: s for k, s in S.items() if f"; {R} s after their runner set off" in k}
        for H in HORIZONS: line(f"their run, our answer read at {R} s, {H} s on", advice_test(Sx, K, H))
    for R in READS:                                                               # the other decision (R-546): our flag just in with theirs still on its way, run again or not
        Sx = {k: s for k, s in S.items() if f"; {R} s after our cap" in k}
        for H in HORIZONS: line(f"our flag just in, theirs still coming: run again, read {R} s after our cap, {H} s on", advice_test(Sx, K, H))
    res["given"] = given(C, pr)
    graded = set()
    dv = os.path.join(REPO, "data", "model", "dev_set.json")
    if os.path.exists(dv): graded = {w["rid"] for w in json.load(open(dv))["whole_game"] if w.get("set") == "f1"}
    pr("\n5. What the advice was: their run and our answer, read 15 s after their runner set off and judged 180 s on (the advice as the held-out test gives it)")
    res["advice_was"] = advice_was(S, M, K, pr, graded)
    pr("\n6. What a team with no runner out at 15 s goes on to do")
    res["held_off"] = held_off(S, D, M, K, pr)
    res["run_in_answer"] = run_in_answer(C, M, pr)
    res["as_it_fell"] = as_it_fell(C, pr)
    res["factors"] = factors(S, pr)
    held = sum(1 for c in C if c["held"])
    pr(f"\n   The flag only held at home at a boost (a boost run that denies nothing while the rest fall back): {held} of {sum(1 for c in C if c['kind'] == 'boost')} boost cases.")
    if out_json: json.dump(res, open(out_json, "w"), ensure_ascii=False, indent=1, default=float)
    return res


TIMES = ("30", "60", "90", "120", "150", "180")   # R-890: the seconds after a decision at which what followed is recorded (`after` and `followed` on the plays), so that the times a card is read at can be chosen from a record
TIMES_PAIRS = 400                                # ... and how many decisions of a kind the count of a changed better answer is taken over at most, spread evenly over them (a sample said in the report)


def times(path, out_json=None):
    """`cases.py times <plays file>`: the check of the times a flag card is read at (R-890; REDESIGN.md, "The times a card is read at are not settled", steps 2
    to 5; step 1, the record, is `followed` on the plays). For each of the decisions a card is written for (our answer to their run, read 15 and 30 s after
    their runner set off; running again, read 15 and 30 s after our own cap; their boost 30 s away) and each time from 30 to 180 s:
      step 2  has the result played out: how far the chance of winning has moved by then (either way), how far apart the two answers stand as they fell (win
              points and flags), and in how many cases the run the answer was given to is over by then;
      step 3  is it still the decision's own result: the held-out advice test read at that time (`advice_test`: the gain from matching the advice, its 90% range);
      step 4  does the time change the advice: of the decisions with a clear better answer at both of two times, how many have a different one;
      step 5  the game's own clocks: the two answers apart, read apart for windows that hold a base res and those that do not, and the same for a boost due
              inside the window (both clocks are known at the decision, so neither split reads a consequence); and the hall's flag run beside each time.
    A report: the cases, prices, scenarios and tests are those of `cases.py test`, read at six times in place of three. No card, verdict or price reads it,
    and it chooses no time: the times are put to him (step 6) before any card is written at them. A plays file with no `followed` stops (R-460)."""
    global HORIZONS
    D, M = load(path)
    ST = {}
    for q in D["plays"]:
        if q["play"] not in ("flag", "boost") or "state" not in q: continue
        if "followed" not in q: raise ValueError(f"the plays file carries no `followed` for {q['id']}: run moments.py all again on this engine (R-460)")
        q["after"] = dict(q["after"], **q["followed"])        # one record of what followed, at every time
        if any(H not in q["after"] for H in TIMES): raise ValueError(f"{q['id']}: what followed is not recorded at {[H for H in TIMES if H not in q['after']]} s (R-460)")
        ST[q["id"]] = q["state"]
    keep = HORIZONS
    HORIZONS = TIMES
    try:
        B, P = prices(D, M)
        C, skipped = cases(D, M, B)
        by = collections.defaultdict(list)
        for c in [c for c in C if c["scenario"]] + read_cases(C): by[c["scenario"]].append(c)
        S = {k: Scenario(by[k]) for k in sorted(by)}
        K, _ = choose_k(S)
    finally: HORIZONS = keep
    pr = print
    pr(f"The times a card is read at (R-890; REDESIGN.md, the check's steps 2 to 5), on {len(M)} matches: {len(C)} flag and boost cases" + "".join(f"; set aside, {k}: {v}" for k, v in skipped.items()))
    pr(f"A report: no card, verdict or price reads it, and it chooses no time. The price is the stand-in's (R-904), fitted without the match's group; K {K}. \"Win points\" are points of the chance of winning.")
    run_ab, boost_ab = ((SENT, DOUBLE), (NONE,)), (("run a flag",), ("send no flag",))
    groups = [(f"Their run, our answer read {R} s after their runner set off", f"; {R} s after their runner set off", run_ab, "a runner sent less none yet", R) for R in READS]
    groups += [(f"Our flag just in, theirs still on its way: run again or not, read {R} s after our cap", f"; {R} s after our cap", run_ab, "a runner sent less none yet", R) for R in READS]
    groups += [("Their boost is 30 s away: run a flag, or send none", "boost", boost_ab, "a flag run less none sent", 0)]
    res = {"about": "cases.py times: the check of the times a flag card is read at (R-890; REDESIGN.md steps 2 to 5). A report; no card reads it. Win points are points of the chance of winning, by the stand-in's price (R-904).",
           "matches": len(M), "cases": len(C), "skipped": dict(skipped), "K": K, "times": [int(H) for H in TIMES], "decisions": {}}
    span = lambda g: None if not g else [round(g[0], 2), round(g[1], 2), round(g[2], 2), g[3], g[4]]
    for label, key, (a, b), words, read_at in groups:
        Sx = {k: sc for k, sc in S.items() if key in k}
        rows = [c for sc in Sx.values() for c in sc.C]
        if not rows: continue
        cnt = collections.Counter(c["call"] for c in rows)
        out = res["decisions"][label] = {"cases": len(rows), "matches": len({c["rid"] for c in rows}), "calls": dict(cnt), "read_at": read_at, "by_time": {}}
        # the times are counted from the decision's clock (their runner's set-off, or our cap), and the answer is read `read_at` s after it: a time at or before
        # the read holds nothing that followed the answer, and is left out
        TS = [H for H in TIMES if int(H) > read_at]
        pr(f"\n{label}: {len(rows)} cases in {out['matches']} matches (" + ", ".join(f"{k} {v}" for k, v in cnt.most_common()) + ")")
        is_run = key != "boost"
        if len(TS) < len(TIMES): pr(f"   (Every time is counted from the decision's clock, {read_at} s before the answer is read: {' and '.join(H for H in TIMES if int(H) <= read_at)} s on is the read itself, or before it, and is left out.)")
        if is_run:                                               # the hall's run beside the times (step 5): a time shorter than it cannot show whether a flag sent now got in
            full = sorted(BACK_AND_RUN * M[c["rid"]]["run_s"] for c in rows)
            out["full_run_s"] = [round(full[len(full) // 2]), round(full[0]), round(full[-1])]
            pr(f"   The hall's full flag run from the stand (back to the spawn, then the carry): middle {out['full_run_s'][0]} s, from {out['full_run_s'][1]} to {out['full_run_s'][2]} s.")
        # steps 2 and 3, time by time
        pr("   Steps 2 and 3. s on | moved (win points, either way) | " + words + ": win points | flags | " + ("their run over | our run over | " if is_run else "") + "held-out gain from matching the advice (clear advice in)")
        for H in TS:
            T = int(H)
            moved = float(np.mean([abs(c["v"][H]) for c in rows]))
            gw, gf = _two(rows, lambda c: c["v"][H], a, b), _two(rows, lambda c: c["lead"][H], a, b)
            t = advice_test(Sx, K, H)
            o = out["by_time"][H] = {"moved": round(moved, 2), "apart_win_points": span(gw), "apart_flags": span(gf),
                                     "advice_test": {"cases": t["tally"].get("cases", 0), "clear": t["rows"], "matched": t["matched"], "advice": t["advice"],
                                                     **({"gain": round(t["v"]["effect"], 2), "range": [round(x, 2) for x in t["v"]["range"]], "verdict": t["v"]["verdict"]} if "v" in t else {"verdict": "too few to call"})}}
            over = ""
            if is_run:
                th = sum(1 for c in rows if c["clock"]["their_end"] <= c["clock"]["anchor"] + T) / len(rows)
                sent = [c for c in rows if c["clock"]["our_off"] is not None and c["clock"]["our_end"] is not None and c["call"] != NONE]
                ou = (sum(1 for c in sent if c["clock"]["our_end"] <= c["clock"]["anchor"] + T) / len(sent)) if sent else None
                o["their_run_over"], o["our_run_over"] = round(th, 3), None if ou is None else round(ou, 3)
                over = f"{100 * th:>4.0f}% | " + ("   - | " if ou is None else f"{100 * ou:>4.0f}% | ")
            at = o["advice_test"]
            held = (f"{at['gain']:+.1f} ({at['range'][0]:+.1f} to {at['range'][1]:+.1f}) {at['verdict']}" if "gain" in at else "too few to call") + f" ({at['clear']} of {at['cases']})"
            pr(f"   {T:>4} | {moved:>5.1f} | {_fmt(gw):>22} | {_fmt(gf, True):>24} | {over}{held}")
        # step 4: the better answer at one time and at another (as a card reads it: the nearest cases of other matches)
        idx = [(sc, i) for sc in Sx.values() for i in range(len(sc.C))]
        step = max(1, -(-len(idx) // TIMES_PAIRS))
        take = idx[::step]
        adv = {H: [] for H in TS}
        for sc, i in take:
            for H in TS:
                r = sc.read(i, K, False, H)
                adv[H].append(r["advice"] if r["clear"] else None)
        out["better_answer"] = {"decisions_read": len(take), "of": len(idx), "clear": {H: sum(1 for x in adv[H] if x) for H in TS}, "differs": {}}
        pr(f"   Step 4. The better answer by the time it is read at, over {len(take)} of the {len(idx)} decisions" + (" (every one)" if step == 1 else f" (one in {step}, spread evenly)") + ": clear at "
           + ", ".join(f"{int(H)} s in {out['better_answer']['clear'][H]}" for H in TS) + "." + ("" if any(out["better_answer"]["clear"].values()) else " No clear better answer at any time: nothing to count."))
        out["better_answer"]["which"] = {H: dict(collections.Counter(x for x in adv[H] if x)) for H in TS}
        if any(out["better_answer"]["clear"].values()):
            pr("      which answer it is: " + "; ".join(f"{int(H)} s: " + (", ".join(f"{k} {v}" for k, v in sorted(out["better_answer"]["which"][H].items(), key=lambda kv: -kv[1])) or "none clear") for H in TS))
        for n, H1 in enumerate(TS[:-1]):
            if not any(out["better_answer"]["clear"].values()): break
            cell = []
            for H2 in TS[n + 1:]:
                both = [(x, y) for x, y in zip(adv[H1], adv[H2]) if x and y]
                diff = sum(1 for x, y in both if x != y)
                out["better_answer"]["differs"][f"{H1}-{H2}"] = [diff, len(both)]
                cell.append(f"{int(H2)} s: {diff} of {len(both)}")
            pr(f"      a different better answer at {int(H1):>3} s and at " + "; ".join(cell) + "   (of the decisions clear at both)")
        # step 5: the game's own clocks, known at the decision
        pr("   Step 5. " + words + ", win points, read apart by the clocks known at the decision:")
        out["clocks"] = {}
        for H in TS:
            T = int(H); o = out["clocks"][H] = {}
            parts = []
            for name, clock in (("a base res", "res_in"), ("a boost due", "boost_in")):
                if clock == "boost_in" and not is_run: continue   # at their boost every window holds that boost
                ins = [c for c in rows if ST[c["id"]].get(clock) is not None and ST[c["id"]][clock] <= T]
                outs = [c for c in rows if not (ST[c["id"]].get(clock) is not None and ST[c["id"]][clock] <= T)]
                gi, go = _two(ins, lambda c: c["v"][H], a, b), _two(outs, lambda c: c["v"][H], a, b)
                o[name] = {"inside": len(ins), "outside": len(outs), "apart_inside": span(gi), "apart_outside": span(go)}
                parts.append(f"{name} inside the window ({len(ins)}): {_fmt(gi)}; none ({len(outs)}): {_fmt(go)}" if outs else f"{name} inside every window")
            pr(f"   {T:>4} | " + " | ".join(parts))
    if out_json:
        with open(out_json, "w") as fh: json.dump(res, fh, ensure_ascii=False, indent=1, default=float)
    return res


TIMEX_SHOWN = 0.9                                # Time X (R-890, his model of 1 December): an effect has "fully shown" at the earliest time the gap between two answers has reached this share of the largest it gets in the record (Claude's, R-899: his to overrule)
TIMEX_ROUGH = 0.75                               # ... and the same at a looser share, beside it: where the two differ the curve has no sharp shoulder
TIMEX_COARSE = ("60", "90", "180")               # the kinds whose plays carry no every-30-s record (a split, a base res) are read at the three times they hold


def _timex(rows, a, b, TS, n=DRAWS):
    """How the gap between two answers grows after a decision: at each time of TS, the mean change in the chance of winning among the calls `a` less the mean
    among the calls `b` (win points, as it fell), with a 90% range over whole matches (a match is one draw), the same gap over the 60 s before the decision
    (a gap already there is not the decision's), and Time X: the earliest time the gap has reached `TIMEX_SHOWN` of the largest it gets, with the share of
    the draws that put it at each time. None under the floor (R-538)."""
    by = collections.defaultdict(lambda: ([], []))
    for c in rows:
        k = 0 if c["call"] in a else 1 if c["call"] in b else None
        if k is None or any(c["v"].get(H) is None for H in TS): continue
        by[c["rid"]][k].append([c["v"][H] for H in TS] + [c["pre"] if c.get("pre") is not None else np.nan])
    rids = sorted(by); W = len(TS) + 1
    N = [np.array([len(by[r][k]) for r in rids], float) for k in (0, 1)]
    if min(N[0].sum(), N[1].sum()) < MIN_PLAYS or min((N[0] > 0).sum(), (N[1] > 0).sum()) < MIN_MATCHES: return None
    tot = lambda L: np.nansum(np.array(L, float).reshape(-1, W), 0)
    cnt = lambda L: np.sum(~np.isnan(np.array(L, float).reshape(-1, W)), 0)
    S = [np.array([tot(by[r][k]) for r in rids]) for k in (0, 1)]; Q = [np.array([cnt(by[r][k]) for r in rids], float) for k in (0, 1)]
    gap = lambda w: (w @ S[0]) / np.maximum(w @ Q[0], 1) - (w @ S[1]) / np.maximum(w @ Q[1], 1)
    def shown(g, share):
        g = g[:-1]; i = int(np.argmax(np.abs(g))); s = 1.0 if g[i] >= 0 else -1.0
        return next(j for j in range(len(g)) if s * g[j] >= share * abs(g[i]))
    g0 = gap(np.ones(len(rids))); rng = np.random.default_rng(7)
    dr = np.array([gap(rng.multinomial(len(rids), np.ones(len(rids)) / len(rids)).astype(float)) for _ in range(n)])
    dr = dr[((dr[:, :-1] != 0).any(1))]
    lo, hi = np.percentile(dr, [5, 95], 0); i = int(np.argmax(np.abs(g0[:-1]))); at = np.array([shown(d, TIMEX_SHOWN) for d in dr])
    return {"cases": [int(N[0].sum()), int(N[1].sum())], "matches": [int((N[0] > 0).sum()), int((N[1] > 0).sum())], "times": [int(H) for H in TS],
            "apart": [[round(float(g0[j]), 2), round(float(lo[j]), 2), round(float(hi[j]), 2)] for j in range(len(TS))],
            "first": [round(float(x), 2) for x in (S[0].sum(0) / np.maximum(Q[0].sum(0), 1))[:-1]], "second": [round(float(x), 2) for x in (S[1].sum(0) / np.maximum(Q[1].sum(0), 1))[:-1]],
            "before": [round(float(g0[-1]), 2), round(float(lo[-1]), 2), round(float(hi[-1]), 2)] if min(Q[0][:, -1].sum(), Q[1][:, -1].sum()) else None, "largest_at": int(TS[i]), "clear": bool(lo[i] > 0 or hi[i] < 0),
            "time_x": int(TS[shown(g0, TIMEX_SHOWN)]), "time_x_rough": int(TS[shown(g0, TIMEX_ROUGH)]), "draws": {H: round(float(np.mean(at == j)), 2) for j, H in enumerate(TS)},
            "left_at_last": round(float(g0[len(TS) - 1] / g0[i]), 2) if g0[i] else None}


def timex(path, out_json=None):
    """`cases.py timex <plays file>`: Time X, kind of decision by kind (his model of the match report, 1 December 2026; R-890's check carried on from
    `cases.py times`): how long after a decision its effect on the chance of winning has fully shown. The effect of a decision is read as the gap between two
    answers to the same spot (the mean change in the chance of winning after one, less the mean after the other, as it fell); it has fully shown at the
    earliest time that gap has reached `TIMEX_SHOWN` of the largest it gets in the record. Not the latest time and not the largest gap itself: on a curve
    that has gone flat the largest value falls on whichever late time the noise favours, and a gap that grows and then closes again (a flag answered late
    still gets in) has shown at its top, not at its end. How sure: the matches are drawn again `DRAWS` times and the share of the draws that put Time X at
    each time is given; a gap whose range at its largest holds zero has no effect to time, and says so. The flag, boost and numbers plays hold the
    every-30-s record (`followed`); a split and a base res hold 60, 90 and 180 s only. A report: the cases and prices are those of the families' own
    reports (the stand-in's price, R-904), no card, verdict or price reads it, and it chooses no time."""
    global HORIZONS
    D, M = load(path)
    for q in D["plays"]:
        if q["play"] in ("flag", "boost", "numbers") and "state" in q:
            if "followed" not in q: raise ValueError(f"the plays file carries no `followed` for {q['id']}: run moments.py all again on this engine (R-460)")
            q["after"] = dict(q["after"], **q["followed"])
    keep = HORIZONS
    HORIZONS = TIMES
    try:
        B, _ = prices(D, M)
        C, _ = cases(D, M, B); RC = read_cases(C); NC, _ = numbers_cases(D, M, B); MC, _ = main_cases(D, M, B)
    finally: HORIZONS = keep
    SC, _ = split_cases(D, M, B); XC, _ = res_cases(D, M, B)
    after = lambda R: [H for H in TIMES if int(H) > R]
    G = []                                                   # (the kind, the clock its times are counted from, the first answers, the second, the cases, the times)
    for R in READS:
        G.append((f"Their flag run, our answer read {R} s after their runner set off: a runner of ours out, against none yet", "their runner setting off", (SENT, DOUBLE), (NONE,), [c for c in RC if f"; {R} s after their runner set off" in c["scenario"]], after(R)))
    for R in READS:
        G.append((f"Our flag just in, theirs still on its way, read {R} s after our cap: run again, against none yet", "our cap", (SENT, DOUBLE), (NONE,), [c for c in RC if f"; {R} s after our cap" in c["scenario"]], after(R)))
    G.append(("Their boost is 30 s away: run a flag, against send none", "30 s before their boost", ("run a flag",), ("send no flag",), [c for c in C if c["kind"] == "boost"], list(TIMES)))
    G.append(("Our flag already in hand as theirs comes: overcap at once, against capped before theirs got in", "their runner setting off", ("overcap at once",), ("capped before theirs got in",), [c for c in C if c["in_hand"]], list(TIMES)))
    for rows, clock in ((NC, "the numbers being told (the call is read 20 s on)"), (MC, "the numbers being told (the call is read 20 s on)")):
        by = collections.defaultdict(list)
        for c in rows: by[c["scenario"]].append(c)
        for s in sorted(by):
            cnt = collections.Counter(c["call"] for c in by[s]); base = cnt.most_common(1)[0][0]
            for call, _ in cnt.most_common()[1:]: G.append((f"{s}: {call}, against {base}", clock, (call,), (base,), by[s], after(NUM_READ)))
    by = collections.defaultdict(list)
    for c in SC:
        if c["scenario"]: by[c["scenario"]].append(c)
    for s in sorted(by): G.append((f"{s}, the defending team's first answer (read 20 s after the split is told): as many defenders as the split or more, against fewer", "the split being told", SPLIT_MATCHED, SPLIT_FEWER, by[s], list(TIMEX_COARSE)))
    G.append(("In their base at their base res: left before the res, against stayed through it", f"{RES_READ} s before the res", (RES_CALLS[1],), (RES_CALLS[0],), XC, list(TIMEX_COARSE)))
    pr = print
    pr(f"Time X: when a decision's effect on the chance of winning has fully shown (his model of 1 December 2026; R-890), on {len(M)} matches.")
    pr(f"The effect is the gap between two answers to the same spot, in win points (points of the chance of winning; {'the win model, held out, where it has the match' if SERIES is not None else 'the stand-in price, R-904'}), as it fell. Fully shown: the earliest time the gap has reached")
    pr(f"{100 * TIMEX_SHOWN:.0f}% of the largest it gets in the record (beside it, {100 * TIMEX_ROUGH:.0f}%). The range is 90%, a match one draw; \"draws\" is the share of {DRAWS} redrawn sets of matches that put Time X at each time.")
    pr("\"Before\" is the same gap over the 60 s before the decision: a gap already there is not the decision's. A report: no card, verdict or price reads it.")
    res = {"about": "cases.py timex: Time X by kind of decision (his model of 1 December 2026; R-890). The gap between two answers in win points (the stand-in's price, R-904) at each time after the decision, and the earliest time it has "
                    f"reached {TIMEX_SHOWN} of the largest it gets. A report; no card reads it.", "matches": len(M), "price": "win model" if SERIES is not None else "stand-in", "shown": TIMEX_SHOWN, "rough": TIMEX_ROUGH, "draws": DRAWS, "decisions": {}}
    for label, clock, a, b, rows, TS in G:
        r = _timex(rows, a, b, TS)
        if r is None:
            res["decisions"][label] = {"too_few": True, "calls": dict(collections.Counter(c["call"] for c in rows if c["call"] in a + b))}
            pr(f"\n{label}: too few to read (under {MIN_PLAYS} cases or {MIN_MATCHES} matches an answer)"); continue
        r["clock"] = clock; res["decisions"][label] = r
        pr(f"\n{label}\n   {r['cases'][0]} cases in {r['matches'][0]} matches against {r['cases'][1]} in {r['matches'][1]}; times counted from {clock}" + ("; this kind's plays hold three times only" if TS == list(TIMEX_COARSE) else ""))
        pr("   s on           " + "".join(f"{H:>22}" for H in TS) + "   | before")
        pr("   apart          " + "".join(f"{f'{g:+.1f} ({lo:+.1f} to {hi:+.1f})':>22}" for g, lo, hi in r["apart"]) + ("   | not recorded" if not r["before"] else f"   | {r['before'][0]:+.1f} ({r['before'][1]:+.1f} to {r['before'][2]:+.1f})"))
        pr("   the first      " + "".join(f"{x:>+22.1f}" for x in r["first"]) + "\n   the second     " + "".join(f"{x:>+22.1f}" for x in r["second"]))
        if not r["clear"]: pr(f"   No effect to time: the gap at its largest ({r['largest_at']} s) has a range that holds zero. (Draws: " + ", ".join(f"{H} s {100 * v:.0f}%" for H, v in r["draws"].items()) + ")")
        else:
            pr(f"   Time X {r['time_x']} s" + (f" ({r['time_x_rough']} s at the looser share)" if r["time_x_rough"] != r["time_x"] else "") + f"; largest at {r['largest_at']} s; at the last time {100 * r['left_at_last']:.0f}% of the largest is left"
               + ("; STILL GROWING at the record's end: it may not have fully shown" if r["time_x"] == int(TS[-1]) else "") + ". Draws: " + ", ".join(f"{H} s {100 * v:.0f}%" for H, v in r["draws"].items()))
    pr("\nNot read here: the opening (its own times, 5:00 and 8:00 from the gates, R-590); a push on a flagger and a team held in its base (their plays record what happened, not a choice between two answers).")
    pr("Time Y (how long a death, or another execution event, takes to show) is not measured here: no play is told at a death, so no position is recorded at its second. It could be read the same way from a")
    pr("record of the position at each death and every 30 s after it (the measurement lane's to add, as `followed` was), each death set against seconds of other matches in a like position with no death.")
    if out_json:
        with open(out_json, "w") as fh: json.dump(res, fh, ensure_ascii=False, indent=1, default=float)
    return res


# ---- a flag call read at the end of its exchange (R-967), and like spots whose two groups are level at the start (notes 45). No price in any of it
EXCH_ENDS = ("both flags in", "their flag in, our runner stopped", "their flag in, no answer sent", "their runner stopped, our flag in", "their runner stopped, our runner stopped",
             "their runner stopped, no answer sent")
EXCH_K = 60                                      # the like spots a call (the first worked example's; not chosen by a price here, since `choose_k` scores a K on the priced result)
EXCH_BOTH = "a runner sent"                      # the two answers of a spot: a runner out by the read (a single runner or a double run), or none yet
LEVEL_SHARE = 0.95                               # two groups are level where no part of the start differs between them by more than random halves of the same like spots differ in this share of draws: the cut is measured in each run, not set (the share is Claude's, R-899: his to overrule)
LEVEL_CUTS = (0.25, 0.35, 0.5)                   # ... and the count of level spots is given at these three fixed cuts beside it, so the choice can be seen
LEVEL_PARTS = (("flag lead at the call", lambda p: p["state"]["flag_lead"]), ("own players at the main fight", lambda p: p["state"]["main"][0]), ("their players at the main fight", lambda p: p["state"]["main"][1]),
               ("own players alive", lambda p: p["state"]["alive"][0]), ("their players alive", lambda p: p["state"]["alive"][1]),
               ("own morale", lambda p: p["after"]["90"]["morale"][0][0]), ("their morale", lambda p: p["after"]["90"]["morale"][1][0]),
               ("pit NPCs lost, own less theirs", lambda p: p["state"]["npcs_lost"][0][0] - p["state"]["npcs_lost"][1][0]), ("strength gap", None),
               ("60 s before: change in the flag lead", lambda p: _b60(p, lambda b: b["lead_change"])), ("60 s before: own deaths", lambda p: _b60(p, lambda b: b["deaths"][0])),
               ("60 s before: their deaths", lambda p: _b60(p, lambda b: b["deaths"][1])),
               ("60 s before: seconds up at the main fight less seconds down", lambda p: _b60(p, lambda b: b["numbers"]["main_up_s"] - b["numbers"]["main_down_s"])))
LEVEL_BEFORE = tuple(n for n, (name, _) in enumerate(LEVEL_PARTS) if name.startswith("60 s before"))
EXCH_PARTS = (("kills", "{:5.2f}"), ("deaths", "{:6.2f}"), ("net kills", "{:+9.2f}"), ("flag lead change", "{:+16.2f}"), ("own boosts", "{:10.2f}"), ("their boosts", "{:12.2f}"), ("own NPCs lost", "{:13.2f}"),
              ("their NPCs lost", "{:15.2f}"), ("share of the time up at the main fight", "{:38.0%}"), ("share down", "{:10.0%}"), ("seconds read", "{:12.0f}"))
EXCH_NETS = ("net kills", "flag lead change")     # the parts two answers can be set side by side on: a count of one side's (kills, deaths, boosts, NPCs) grows with the seconds read, and the two answers' exchanges are not the same length


def _b60(p, f):
    b = (p.get("before") or {}).get("after")
    return None if not b else f(b)


def exchange_end(p):
    """When the exchange a flag play belongs to is over (R-986, amending R-967), in seconds from the play's clock (their runner's set-off; our cap where our
    own runner was already out), from the run records on the play: when the last runner is in or stopped. A flag is in where its run ends captured; a run that
    ends any other way (returned, put down, or with no way recorded) is a runner stopped, at the second his run ends. No answer sent: the end of their run.
    The boost that follows the end is a fact beside it (`boost_after`, in seconds from the clock; None where the record holds none), never the end itself.
    Then the second of the stored record it is read at: the first of the every-30-s record at or after the end (so the end itself is inside the read), with
    the seconds between the two and what else fell in them (a cap, a boost): the result at the exact second is the Reading lane's to record. An end the
    record does not reach is said with its reason, never read at another time (R-460)."""
    k, tr = p["clock"], p["track"]
    a, shift = k["anchor"], k["anchor"] - k["their_off"]      # the track's caps and boosts are on their runner's set-off; the record of what followed is on the play's clock
    caps, boosts = [t - shift for t, _ in tr["caps"]], [t - shift for t, _ in tr["boosts"]]
    theirs = k["their_end"] - a if (p.get("beside") or {}).get("their_flag") == "captured" else None
    ours = k["our_end"] - a if k["our_how"] == "captured" else None
    kind = EXCH_ENDS[0] if theirs is not None and ours is not None else ("their flag in" if theirs is not None else "their runner stopped") + ", " + ("our flag in" if ours is not None else "no answer sent" if k["our_off"] is None else "our runner stopped")
    ends = [k.get("their_end")] + ([k.get("our_end")] if k["our_off"] is not None else [])
    end = None if any(x is None for x in ends) else max(0, max(ends) - a)
    out = {"kind": kind, "end": end, "read": None, "why": None, "their_in": theirs, "our_in": ours, "boost_after": None}
    if end is None: out["why"] = "the end of a run of the exchange is not on the play"; return out
    out["boost_after"] = min((t for t in boosts if t > end), default=None)
    read = next((int(H) for H in TIMES if int(H) >= end), None)
    if read is None: out["why"] = f"the exchange ends after the {TIMES[-1]} s the record holds"; return out
    out.update(read=read, slack=read - end, in_slack=[w for w, ts in (("cap", caps), ("boost", boosts)) if any(end < t <= read for t in ts)])
    return out


def _exch_parts(af, H):
    """The plain results of a window, in its parts (own first): no price in them."""
    nm = af["numbers"]
    return [af["deaths"][1], af["deaths"][0], af["deaths"][1] - af["deaths"][0], np.nan if af["lead_change"] is None else af["lead_change"], af["boosts"][0], af["boosts"][1], af["npcs"][0], af["npcs"][1], nm["main_up_s"] / H, nm["main_down_s"] / H, H]


def exchange_cases(D, M, B=None):
    """One case a flag play that answers their run, as `cases` takes them (Shadow of Haste runs, the opening, a flag already in hand and a stand nobody holds
    set aside), with no price on it: the end of its exchange, the plain results in their parts at the read of that end and at 60 s, the variables like spots
    are found on (those of `cases` without the chance of winning: the price plugs in there once it is decided, R-946) and the parts of its start."""
    out, skipped = [], collections.Counter()
    for p in D["plays"]:
        if p["play"] != "flag" or "state" not in p: continue
        if p.get("soh") or p.get("runner_soh"): skipped["Shadow of Haste run (R-456)"] += 1; continue
        if p.get("opening"): skipped["the opening: a different decision (R-541)"] += 1; continue
        if p["ours"] == "a flag already in hand": skipped["a flag already in hand: no run to answer with"] += 1; continue
        m, st = M[p["rid"]], p["state"]
        if "followed" not in p: raise ValueError(f"the plays file carries no `followed` for {p['id']}: run moments.py all again on this engine (R-460)")
        af = dict(p["after"], **p["followed"])
        if any(H not in af for H in TIMES): raise ValueError(f"{p['id']}: what followed is not recorded at {[H for H in TIMES if H not in af]} s (R-460)")
        if not p.get("clock") or st["stand"] not in ("own", "enemy"): skipped["nobody holds the stand, or no clock on the play"] += 1; continue
        if st["flag_lead"] is None or af["90"]["lead"][0] is None: skipped["flag lead not read"] += 1; continue
        gap, tr, tms, stp, eta = m["gap"][p["team"]], p["their_runner"], p["teams"], p["steps"], p["clock"].get("their_eta_s")
        beats = None
        if st["boost_in"] is not None:
            if st["stand"] == "own": beats = None if eta is None else eta < st["boost_in"]
            else: beats = BACK_AND_RUN * m["run_s"] < st["boost_in"]
        x = [st["flag_lead"], st["boost_in"], st["main"][0], st["main"][1], af["90"]["morale"][0][0], af["90"]["morale"][1][0], gap, m["run_s"],
             st["res_in"], stp[0], stp[1], float(tr["monks"] > 0), tr["speed"], tms["snare"][1], tms["snare"][0], eta, None if beats is None else float(beats), _e_mean(D, p["rid"], p["id"], "their")]
        e = exchange_end(p)
        # a case the stand-in prices needs its position read at every time of the record, as every other family skips (export-fix): so under the stand-in
        # this family's case set lacks the plays whose end has no flag lead (a team wiped in the match's last seconds, its flag lying with nobody to walk to
        # it: five on the development set), which the win model prices from its series and keeps
        if B is not None and (SERIES is None or p["rid"] not in SERIES) and any(not af[H]["ended"] and position(st, af[H], gap, True) is None for H in TIMES): skipped["flag lead not read"] += 1; continue
        pz = None if B is None or not m["winner"] else priced(B[m["fold"]], p["rid"], p["team"], gap, float(m["winner"] == p["team"]), st, af, p.get("before"), list(TIMES))      # the price plugs in here (R-981): the chance at the call and its change at each time of the record
        if B is not None and pz is None: skipped["no winner recorded"] += 1; continue
        ended = e["read"] is not None and af[str(e["read"])]["ended"]
        if ended: e = dict(e, read=None, why="the match ends before the read")
        out.append({"id": p["id"], "rid": p["rid"], "fold": m["fold"], "team": p["team"], "t": p["t0"], "kind": "flag", "in_hand": False, "clock": p["clock"], "stand": st["stand"], "their": p["their"],
                    "from_cap": bool(p["clock"].get("from_cap")), "x": x, "start": [gap if f is None else f(p) for _, f in LEVEL_PARTS], "end": e,
                    "parts": None if e["read"] is None else _exch_parts(af[str(e["read"])], e["read"]), "parts_at": {H: None if af[H]["ended"] else _exch_parts(af[H], int(H)) for H in TIMES}, "parts60": None if af["60"]["ended"] else _exch_parts(af["60"], 60),
                    "last_step_deaths": None if e["read"] is None else sum(af[str(e["read"])]["deaths"]) - (sum(af[str(e["read"] - 30)]["deaths"]) if e["read"] > 30 else 0), **({} if pz is None else {"p0": pz[0], "v": pz[1], "pre": pz[2], "sec": pz[3], "said": p["scenario"], "their_runner": p.get("their_runner"), "our_runner": p.get("our_runner"), "state": st})})
    return out, skipped


class LikeSpots:
    """The cases of one scenario laid out for choosing like spots without a price: the nearest on the matching variables (standard units of the scenario,
    equal weight, as `Scenario`), and whether the two groups so chosen are level on the parts of the start. `price`: one more column to find the nearest
    on and one more part to be level on, the chance of winning at the call, once the price is decided (R-946): the place it plugs in."""
    def __init__(self, C, with_before=False, price=None, weight=1.0):
        self.C = C
        def units(rows):
            X = np.array([[np.nan if v is None else v for v in r] for r in rows], float)
            mu = np.array([np.nan if np.isnan(X[:, j]).all() else np.nanmean(X[:, j]) for j in range(X.shape[1])])
            sd = np.array([np.nan if np.isnan(X[:, j]).all() else np.nanstd(X[:, j]) for j in range(X.shape[1])])
            sd[~(sd > 0)] = 1.0
            return (X - np.where(np.isnan(mu), 0.0, mu)) / sd
        extra = [[price(c)] for c in C] if price else [[] for _ in C]
        self.P = units([c["start"] + e for c, e in zip(C, extra)])       # the parts of the start; a part not read for a case (the first minute has no 60 s before) stays blank
        Zx = np.nan_to_num(units([c["x"] + e for c, e in zip(C, extra)]))     # a variable not read for a case: the scenario's mean, so it leans nowhere
        if price: Zx[:, -1] *= weight                           # `weight`: the chance of winning at the call counts this many times a variable in the distance (R-988: like spots level at the start)
        self.Z = np.column_stack([Zx, np.nan_to_num(self.P[:, list(LEVEL_BEFORE)])]) if with_before else Zx
        self.rid = np.array([c["rid"] for c in C])
        self.sent = np.array([c["call"] != NONE for c in C])
        self.read = np.array([c["parts"] is not None for c in C])
        self.Y = np.array([c["parts"] if c["parts"] is not None else [np.nan] * len(EXCH_PARTS) for c in C], float)

    def groups(self, i, K=EXCH_K, ok=None):
        """The K nearest spots of other matches that held off and the K nearest that sent a runner, among the spots whose exchange is read; None under the
        floor of R-538 for either."""
        out = []
        for sent in (False, True):
            j = np.flatnonzero((self.sent == sent) & (self.rid != self.rid[i]) & (self.read if ok is None else ok))
            j = j[np.argsort(((self.Z[j] - self.Z[i]) ** 2).sum(axis=1), kind="stable")[:K]]
            if len(j) < MIN_PLAYS or len(set(self.rid[j].tolist())) < MIN_MATCHES: return None
            out.append(j)
        return out

    def apart(self, g):
        """How far apart the two groups stand on each part of the start, held off less sent, in the part's spread over the scenario."""
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            return np.nan_to_num(np.nanmean(self.P[g[0]], axis=0) - np.nanmean(self.P[g[1]], axis=0))

    def round_it(self, i, g):
        """Do the like spots stand round the spot: on every part of its start, its own value inside nine in ten of each group's (the rule `Scenario.read` keeps
        for the chance of winning, part by part)."""
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            for j in g:
                lo, hi = np.nanpercentile(self.P[j], [5, 95], axis=0)
                if not np.all(np.isnan(self.P[i]) | np.isnan(lo) | ((lo <= self.P[i]) & (self.P[i] <= hi))): return False
        return True


def exchange(path, out_json=None):
    """`cases.py exchange <plays file>`: a flag call read at the end of its exchange (R-967) and like spots whose two groups are level at the start (notes 45),
    with no price in any of it (the price review comes first, R-963: no figure here is adjusted by a price, and the 60 s figures stand beside the new read only
    to show what the read changes).
      1  when the exchange ends, by how it ends, and how much of it the stored every-30-s record reaches;
      2  whether that record is too coarse: the seconds between the end and the read, and what falls in them;
      3  the plain results of each answer in their parts at that read (kills, deaths, flag lead, boosts, NPCs, the time up and down in players at the main
         fight), as they fell, beside the same plays at 60 s;
      4  like spots: for every spot the `EXCH_K` nearest that held off and the nearest that sent a runner, and whether the two groups are level on the parts
         of the start (the position at the call and the 60 s before it), against how far apart random halves of the same like spots stand; whether the like
         spots stand round the spot; how many spots that leaves, and the plain results of the two groups over them.
    A report: no card, verdict or price reads it."""
    import random, warnings
    D, M = load(path)
    C, skipped = exchange_cases(D, M)
    pr = print
    res = {"about": "cases.py exchange: a flag call read at the end of its exchange (R-967), and like spots level at the start (notes 45). No price in any figure.",
           "matches": len(M), "plays": len(C), "skipped": dict(skipped), "K": EXCH_K}
    pr(f"A flag call read at the end of its exchange (R-967), on {len(M)} matches: {len(C)} flag plays that answer their run" + "".join(f"; set aside, {k}: {v}" for k, v in skipped.items()))
    pr("No price in any figure. The clock of a play is their runner's set-off (our own cap where our runner was already out). The end: the later of the two flags' arrival; where a runner is stopped or no "
       "answer is sent, the first boost of either team after the clock (never before a flag that did get in). Read at the first of the every-30-s record at or after the end.")
    # 1. when it ends
    q = lambda v, f: sorted(v)[min(len(v) - 1, int(f * len(v)))]
    pr(f"\n1. When the exchange ends, and what the stored record (to {TIMES[-1]} s) reaches")
    pr(f"   {'how it ends':42} {'plays':>6}  {'ends, s: quarter / middle / three quarters':>42}  {'read':>6}  {'ends after ' + TIMES[-1] + ' s':>16}  {'no boost in the record':>22}")
    res["ends"] = {}
    for k in [k for k in EXCH_ENDS if any(c["end"]["kind"] == k for c in C)] + ["all"]:
        v = [c["end"] for c in C if k == "all" or c["end"]["kind"] == k]
        e = [x["end"] for x in v if x["end"] is not None]
        n, rd = len(v), sum(x["read"] is not None for x in v)
        late, none = sum(1 for x in v if (x["why"] or "").startswith("the exchange ends after")), sum(1 for x in v if x["why"] == "no boost in the record after the call")
        qs = [q(e, f) for f in (0.25, 0.5, 0.75)] if e else None
        pr(f"   {k:42} {n:>6}  {('%d / %d / %d' % tuple(qs)) if qs else 'not known':>42}  {rd / n:>6.0%}  {late / n:>16.0%}  {none / n:>22.0%}")
        res["ends"][k] = {"plays": n, "ends_s": qs, "read": rd, "after_record": late, "no_boost": none}
    why = collections.Counter(c["end"]["why"] for c in C if c["end"]["read"] is None)
    pr("   Not read: " + "; ".join(f"{k}: {v}" for k, v in why.most_common()) + ". (The quarters are of the ends the record of caps and boosts holds, about 290 s from their runner's set-off.)")
    res["not_read"] = dict(why)
    R = read_cases(C)
    pr(f"\n   By the answer as it stood at the read ({len(R)} reads of {len({c['id'] for c in R})} plays): how many of each answer's exchanges the record reaches, and how many end with both flags in")
    res["by_answer"] = {}
    for rd_at in READS:
        for frm in (False, True):
            for sent in (False, True):
                v = [c for c in R if c["read"] == rd_at and c["from_cap"] == frm and (c["call"] != NONE) == sent]
                if not v: continue
                label = (f"our flag just in, {rd_at} s after our cap" if frm else f"{rd_at} s after their runner set off") + ": " + (EXCH_BOTH if sent else NONE)
                kk = collections.Counter(c["end"]["kind"] for c in v)
                got = sum(c["parts"] is not None for c in v)
                pr(f"   {label:62} {len(v):>5}  read {got / len(v):>4.0%}  both flags in {kk[EXCH_ENDS[0]] / len(v):>4.0%}")
                res["by_answer"][label] = {"reads": len(v), "read": got, "both_in": kk[EXCH_ENDS[0]]}
    # 2. is the record too coarse
    rd = [c for c in C if c["end"]["read"] is not None]
    sl = [c["end"]["slack"] for c in rd]
    cap, boost = sum("cap" in c["end"]["in_slack"] for c in rd), sum("boost" in c["end"]["in_slack"] for c in rd)
    dth, alld = [c["last_step_deaths"] * c["end"]["slack"] / 30 for c in rd], [c["parts"][0] + c["parts"][1] for c in rd]
    pr(f"\n2. Is the every-30-s record too coarse? Over the {len(rd)} plays read")
    pr(f"   The read falls {sum(sl) / len(sl):.1f} s after the end on average (the middle play {q(sl, 0.5)} s; one in four {q(sl, 0.75)} s or more).")
    pr(f"   In those seconds another cap falls in {cap / len(rd):.1%} of plays and a boost in {boost / len(rd):.1%}; deaths of either team in them, about {sum(dth) / len(dth):.2f} a play of the "
       f"{sum(alld) / len(alld):.2f} the read counts ({sum(dth) / sum(alld):.0%}: the deaths of the last 30 s step, by the share of that step past the end).")
    res["coarse"] = {"read": len(rd), "slack_mean": sum(sl) / len(sl), "slack_mid": q(sl, 0.5), "cap_in_slack": cap, "boost_in_slack": boost, "deaths_in_slack": sum(dth) / len(dth), "deaths_read": sum(alld) / len(alld)}
    # 3. the plain results of each answer, as they fell
    pr("\n3. The plain results of each answer in their parts, as they fell (no like spots yet, no price): at the end of the exchange, and the same plays at 60 s. "
       f"A count of one side's grows with the seconds read, so two answers are set side by side on {' and '.join(EXCH_NETS)} only.")
    head = f"   {'':64} {'reads':>5}  " + "  ".join(f"{n:>{len(f.format(0))}}" for n, f in EXCH_PARTS)
    res["as_it_fell"] = {}
    for rd_at in READS:
        for frm in (False, True):
            v = [c for c in R if c["read"] == rd_at and c["from_cap"] == frm and c["parts"] is not None and c["parts60"] is not None]
            if not v: continue
            title = f"our flag just in, their flag still on its way: {rd_at} s after our cap" if frm else f"their run, our answer {rd_at} s after their runner set off"
            pr(f"   {title}\n{head}")
            for sent in (False, True):
                g = [c for c in v if (c["call"] != NONE) == sent]
                if not g: continue
                for key, when in (("parts", "at the end of the exchange"), ("parts60", "at 60 s")):
                    mu = np.nanmean(np.array([c[key] for c in g], float), axis=0)
                    pr(f"   {'  ' + (EXCH_BOTH if sent else NONE) + ', ' + when:64} {len(g):>5}  " + "  ".join(f.format(x) for (_, f), x in zip(EXCH_PARTS, mu)))
                    res["as_it_fell"][f"{title}: {EXCH_BOTH if sent else NONE}, {when}"] = {"reads": len(g), **{n: float(x) for (n, _), x in zip(EXCH_PARTS, mu)}}
    # 4. like spots, level at the start
    by = collections.defaultdict(list)
    for c in R: by[c["scenario"]].append(c)
    pr(f"\n4. Like spots whose two groups are level at the start. For every spot: the {EXCH_K} nearest spots of other matches that held off and the {EXCH_K} nearest that sent a runner, among the spots "
       f"whose exchange is read (floor {MIN_PLAYS} plays of {MIN_MATCHES} matches a group, R-538). How far apart the two groups stand is the largest difference between them on any part of the start (the "
       f"position at the call, the 60 s before it), in that part's spread over the scenario. The cut is measured: the same like spots dealt into two halves at random stand no further apart than it in "
       f"{LEVEL_SHARE:.0%} of spots. A spot is stood round where its own start lies inside nine in ten of each group's on every part.")
    res["like"] = {}
    # found on the matching variables alone: finding them on the four parts of the 60 s before as well (`LikeSpots(with_before=True)`) was tried and left fewer spots level (notes 22)
    for with_before, words in ((False, "found on the matching variables of the flag family, without the chance of winning"),):
        S = {k: LikeSpots(by[k], with_before) for k in sorted(by)}
        rows, nofloor, rnd = [], 0, np.random.default_rng(7)
        for name, s in S.items():
            for i in range(len(s.C)):
                g = s.groups(i)
                if g is None: nofloor += 1; continue
                d = s.apart(g)
                pool = rnd.permutation(np.concatenate(g))
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    ya, yb = np.nanmean(s.Y[g[0]], axis=0), np.nanmean(s.Y[g[1]], axis=0)
                rows.append({"scenario": name, "rid": s.C[i]["rid"], "d": d, "max": float(np.abs(d).max()), "a": ya, "b": yb, "round": s.round_it(i, g),
                             "chance": float(np.abs(s.apart([pool[:len(g[0])], pool[len(g[0]):]])).max())})
        n = len(rows) + nofloor
        key = "with the 60 s before" if with_before else "matching variables only"
        pr(f"\n   Like spots {words}: {n} spots, {nofloor} of them under the floor for one answer or the other, {len(rows)} with two groups")
        res["like"][key] = {"spots": n, "under_floor": nofloor, "two_groups": len(rows)}
        if not rows: continue
        cut = float(np.percentile([r["chance"] for r in rows], 100 * LEVEL_SHARE))
        level = [r for r in rows if r["max"] <= cut]
        pr(f"   The cut, measured: {cut:.2f}. Level: {len(level)} spots ({len(level) / n:.0%} of all; random halves {LEVEL_SHARE:.0%}); level and stood round: {sum(r['round'] for r in level)} "
           f"({sum(r['round'] for r in level) / n:.0%}); stood round at all: {sum(r['round'] for r in rows)}. The middle spot's groups stand {q([r['max'] for r in rows], 0.5):.2f} apart, random halves {q([r['chance'] for r in rows], 0.5):.2f}.")
        pr("   At fixed cuts: " + "; ".join(f"{c_}: {sum(r['max'] <= c_ for r in rows)} spots level ({sum(r['max'] <= c_ for r in rows) / n:.0%}; random halves {sum(r['chance'] <= c_ for r in rows) / len(rows):.0%})" for c_ in LEVEL_CUTS) + ".")
        res["like"][key].update(cut=cut, level=len(level), level_round=sum(r["round"] for r in level), round=sum(r["round"] for r in rows),
                                fixed={str(c_): [sum(r["max"] <= c_ for r in rows), sum(r["chance"] <= c_ for r in rows)] for c_ in LEVEL_CUTS}, parts={}, scenarios={}, results={})
        Dm = np.array([r["d"] for r in rows])
        pr(f"   {'part of the start (held off less sent, in spreads)':62} {'mean':>6}  {'apart by more than the cut':>26}")
        for j, (nm, _) in enumerate(LEVEL_PARTS):
            pr(f"   {nm:62} {Dm[:, j].mean():>+6.2f}  {(np.abs(Dm[:, j]) > cut).mean():>26.0%}")
            res["like"][key]["parts"][nm] = {"mean": float(Dm[:, j].mean()), "apart": float((np.abs(Dm[:, j]) > cut).mean())}
        pr(f"   {'by scenario':110} {'spots':>5}  {'two groups':>10}  {'level':>5}  {'and stood round':>15}")
        for name, s in S.items():
            rr = [r for r in rows if r["scenario"] == name]
            lv, lr = sum(r["max"] <= cut for r in rr), sum(r["max"] <= cut and r["round"] for r in rr)
            pr(f"   {name[:110]:110} {len(s.C):>5}  {len(rr):>10}  {lv:>5}  {lr:>15}")
            res["like"][key]["scenarios"][name] = {"spots": len(s.C), "two_groups": len(rr), "level": lv, "level_round": lr}
        # the plain results of the two groups: over every spot with two groups, and over the level ones (ranges from drawing the spots' matches again)
        for label, keep in (("every spot with two groups", rows), ("the level spots", level), ("the level spots that are stood round", [r for r in level if r["round"]])):
            if len(keep) < MIN_PLAYS: pr(f"   {label}: {len(keep)} spots, too few to read"); continue
            A, Bm = np.array([r["a"] for r in keep]), np.array([r["b"] for r in keep])
            bym = collections.defaultdict(list)
            for n_, r in enumerate(keep): bym[r["rid"]].append(n_)
            ids, rn, draws = sorted(bym), random.Random(7), []
            for _ in range(DRAWS):
                pick = np.array([n_ for k_ in (rn.choice(ids) for _ in ids) for n_ in bym[k_]])
                draws.append((A[pick] - Bm[pick]).mean(axis=0))
            draws = np.sort(np.array(draws), axis=0)
            lo, hi = draws[int(0.05 * DRAWS)], draws[int(0.95 * DRAWS) - 1]
            pr(f"   The plain results at the end of the exchange over {label}: {len(keep)} spots of {len(ids)} matches")
            pr(f"   {'':46} {'like spots that held off':>24}  {'like spots that sent':>20}  {'held off less sent (90% range)':>32}")
            out = {}
            for j, (nm, _) in enumerate(EXCH_PARTS):
                pct = 100 if "share" in nm else 1
                pr(f"   {nm + ('' if nm in EXCH_NETS or nm == 'seconds read' else ' (grows with the seconds read)' if 'share' not in nm else ''):46} {A[:, j].mean() * pct:>24.2f}  {Bm[:, j].mean() * pct:>20.2f}  "
                   f"{(A[:, j] - Bm[:, j]).mean() * pct:>+12.2f} ({lo[j] * pct:+.2f} to {hi[j] * pct:+.2f})")
                out[nm] = {"held_off": float(A[:, j].mean()), "sent": float(Bm[:, j].mean()), "diff": float((A[:, j] - Bm[:, j]).mean()), "range": [float(lo[j]), float(hi[j])]}
            res["like"][key]["results"][label] = {"spots": len(keep), "matches": len(ids), "parts": out}
    pr("\nShares are in points of 100 in the last tables. The ranges come from drawing the spots' matches again; neighbouring spots share like spots, so they are narrower than the truth. The price plugs in at "
       "`LikeSpots(price=...)` (one more variable to be near on, one more part to be level on) once it is decided (R-946, R-963).")
    if out_json:
        with open(out_json, "w") as fh: json.dump(res, fh, ensure_ascii=False, indent=1, default=float)
    return res


# ---- a worked example (R-950): one decision's facts for a sentence in R-962's form, on the price in use (`--prices model --series <file>`, R-981)
EXAMPLE_FAMILIES = ("flag", "again", "hand", "boost", "numbers", "main", "split", "res")


def example_build(path):
    """Every family's cases for the worked examples, priced as the run is priced: the flag plays that answer a run with the end of their exchange (R-967), and
    the flag in hand, boost, numbers and main fight cases on the every-30-s record; a split's answer and a base res on the three times they hold."""
    global HORIZONS
    D, M = load(path)
    for q in D["plays"]:
        if q["play"] in ("flag", "boost", "numbers") and "state" in q:
            if "followed" not in q: raise ValueError(f"the plays file carries no `followed` for {q['id']}: run moments.py all again on this engine (R-460)")
            q["after"] = dict(q["after"], **q["followed"])
    B, _ = prices(D, M)
    keep = HORIZONS
    HORIZONS = TIMES
    try:
        C, _ = cases(D, M, B); NC, _ = numbers_cases(D, M, B); MC, _ = main_cases(D, M, B)
    finally: HORIZONS = keep
    SC, _ = split_cases(D, M, B); XC, _ = res_cases(D, M, B)
    EC, _ = exchange_cases(D, M, B)
    R = read_cases(EC)
    return {"M": M, "flag": [c for c in R if not c["from_cap"]], "again": [c for c in R if c["from_cap"]], "hand": [c for c in C if c["in_hand"]], "boost": [c for c in C if c["kind"] == "boost"],
            "numbers": NC, "main": MC, "split": [c for c in SC if c["scenario"]], "res": [dict(c, scenario="In their base at their base res") for c in XC]}


def _ex_deaths(reports, rid, t0, t1):
    """The deaths of either team in a window, with the faults the stored match report tells for each (the branch `reports`)."""
    f = os.path.join(reports, rid + ".json")
    if not os.path.exists(f): return None
    r = json.load(open(f, encoding="utf-8"))
    return [{"t": d["t"], "team": d["team"], "who": d.get("who") or d.get("name"), "spike": d.get("spike"), "missed": d.get("missed"), "head": d.get("head"), "faults": d.get("faults"), "pact": d.get("pact")} for d in r["deaths"] if t0 <= d["t"] <= t1]


def _ex_range(v, rids):
    """A mean's 90% range with the plays of one match as one draw (as `Scenario.worth`)."""
    v = np.array(v, float); mu = float(v.mean()); res = collections.defaultdict(float)
    for r, e in zip(rids, v - mu): res[r] += e
    G = len(res); se = math.sqrt(sum(e * e for e in res.values()) * (G / (G - 1) if G > 1 else 1)) / len(v)
    return [round(mu - Z * se, 1), round(mu + Z * se, 1)]


def example_facts(X, family, rid, at, H=None, reports=None, K=EXCH_K, team=None, weight=None, case=None):
    """The facts of one worked example (R-950, in the form of R-944 and R-962): the spot, the call, this team's result in its parts and on the chance of
    winning, what the K nearest like spots of other matches got for the same call and for each other answer in the same parts, and the deaths of either team
    in the window with the faults the stored report tells. A flag call that answers a run (`flag`, `again`) is read at the end of its own exchange (R-967),
    each like spot at the end of its own, among the spots whose exchange the record reaches, the two groups found with the chance of winning as one more
    thing to be near on. Every other family is read at H seconds (the kind's Time X). Figures only: a reading, not advice; the sentence is written from them."""
    M = X["M"]; t = (lambda a: int(a[0]) * 60 + int(a[1]))(at.split(":"))
    V = [c for c in X[family] if c["rid"].startswith(rid) and team in (None, c["team"])]      # `team`: a numbers moment is a case of each side
    if not V: raise ValueError(f"no case of the family `{family}` in the match {rid} (R-460)")
    c0 = case if case is not None else min(V, key=lambda c: (abs(c["t"] - t), c.get("read", 0)))
    weight = CHANCE_WEIGHT if weight is None else weight
    memo = X.setdefault("_like", {}); key = (family, c0["scenario"], weight)
    if key not in memo:
        rows = [c for c in X[family] if c["scenario"] == c0["scenario"]]
        memo[key] = (rows, {id(c): n for n, c in enumerate(rows)}, LikeSpots(rows, price=lambda c: 100 * c["p0"], weight=weight) if family in ("flag", "again") else Scenario(rows, chance_weight=weight))
    rows, where, s = memo[key]; i = where[id(c0)]
    m = M[c0["rid"]]; us = c0["team"]; them = next(x for x in m["teams"] if x != us)
    out = {"match": " v ".join(m["teams"]), "map": m["map"], "date": m["date"], "link": f"https://gvg.report/report/{c0['rid']}#map", "at": cl(c0["t"]), "team": us, "foe": them, "family": family,
           "scenario": c0["scenario"], "call": c0["call"], "chance_at_call": round(100 * c0["p0"], 1), "said": c0.get("said"), "x": c0["x"], "more": c0.get("more"), "cases_in_scenario": len(rows), "calls": {}}
    mean = lambda v: None if not len(v) else round(float(np.mean(v)), 2)
    if family in ("flag", "again"):
        e = c0["end"]; out["exchange"] = {k: e.get(k) for k in ("kind", "end", "read", "why", "their_in", "our_in", "boost_after")}; out["clock"] = c0["clock"]
        # read at the end of its own exchange (R-986), each like spot at its own; with H given (run again after our cap, R-984) at that fixed second
        rd = (lambda c: str(H)) if H else (lambda c: None if c["end"]["read"] is None else str(c["end"]["read"]))
        pt = lambda c: None if rd(c) is None else c["parts_at"][rd(c)]
        g = s.groups(i, K, np.array([pt(c) is not None for c in rows]))
        if pt(c0) is not None:
            out["own"] = dict(zip([n for n, _ in EXCH_PARTS], pt(c0)), win_points=round(c0["v"][rd(c0)], 1), read_s=int(rd(c0)))
            out["read_s"] = int(rd(c0)); out["window"] = [c0["clock"]["anchor"], c0["clock"]["anchor"] + int(rd(c0))]      # the record of what followed is on the play's clock (`anchor`)
        out["own_fixed"] = {H_: round(c0["v"][H_], 1) for H_ in TIMES}
        if g is None: out["like"] = "under the floor of R-538 for one answer or the other"
        else:
            d = s.apart(g); out["apart"] = {"largest": round(float(np.abs(d).max()), 2), "on": (list(LEVEL_PARTS) + [("the chance of winning at the call", None)])[int(np.abs(d).argmax())][0], "stood_round": s.round_it(i, g)}
            for j, name in zip(g, (NONE, EXCH_BOTH)):
                P = np.array([pt(rows[n]) for n in j], float); v = [rows[n]["v"][rd(rows[n])] for n in j]
                out["calls"][name] = dict({nm: round(float(np.nanmean(P[:, q])), 2) for q, (nm, _) in enumerate(EXCH_PARTS)}, win_points=mean(v), spots=len(j), matches=len({rows[n]["rid"] for n in j}),
                                          chance_at_call=mean([100 * rows[n]["p0"] for n in j]), kill_no_death=mean([pt(rows[n])[0] > 0 and pt(rows[n])[1] == 0 for n in j]),
                                          lost_points=mean([x < 0 for x in v]), win_points_range=_ex_range(v, [rows[n]["rid"] for n in j]), win_points_60=mean([rows[n]["v"]["60"] for n in j]),
                                          nearest=[(M[rows[n]["rid"]]["teams"], cl(rows[n]["t"]), rows[n]["team"], f"https://gvg.report/report/{rows[n]['rid']}#map") for n in j[:3]])
    else:
        H = str(H)
        if H not in c0["v"]: raise ValueError(f"the family `{family}` holds no record at {H} s (it holds {sorted(c0['v'], key=int)}) (R-460)")
        h = c0["hard"][H]; out["read_s"] = int(H); out["window"] = [c0["t"], c0["t"] + int(H)]
        out["own"] = {"kills": h["deaths"][1], "deaths": h["deaths"][0], "flag lead change": h["lead_change"], "own NPCs lost": h["npcs"][0], "their NPCs lost": h["npcs"][1], "win_points": round(c0["v"][H], 1)}
        out["own_fixed"] = {H_: round(c0["v"][H_], 1) for H_ in sorted(c0["v"], key=int)}
        for a in s.calls:
            j = s.near(i, a, K, False)
            if len(j) < MIN_PLAYS or len(set(s.rid[j].tolist())) < MIN_MATCHES: out["calls"][a] = {"spots": int(len(j)), "too_few": True}; continue
            hh = [rows[n]["hard"][H] for n in j]; v = [rows[n]["v"][H] for n in j]
            out["calls"][a] = {"kills": mean([x["deaths"][1] for x in hh]), "deaths": mean([x["deaths"][0] for x in hh]), "flag lead change": mean([x["lead_change"] for x in hh if x["lead_change"] is not None]),
                               "own NPCs lost": mean([x["npcs"][0] for x in hh]), "their NPCs lost": mean([x["npcs"][1] for x in hh]), "win_points": mean(v), "spots": int(len(j)), "matches": len(set(s.rid[j].tolist())),
                               "chance_at_call": mean([100 * rows[n]["p0"] for n in j]), "kill_no_death": mean([x["deaths"][1] > 0 and x["deaths"][0] == 0 for x in hh]), "lost_points": mean([x < 0 for x in v]), "win_points_range": _ex_range(v, [rows[n]["rid"] for n in j]),
                               "nearest": [(M[rows[n]["rid"]]["teams"], cl(rows[n]["t"]), rows[n]["team"], f"https://gvg.report/report/{rows[n]['rid']}#map") for n in j[:3]]}
    for k in ("numbers", "side", "whose", "by", "read", "stayed", "back", "their", "stand", "size0", "lasted"):
        if k in c0 and not isinstance(c0[k], (dict, list)): out.setdefault("spot", {})[k] = c0[k]
    if family == "numbers": out["res"] = dict(res_timing(c0["t"], m.get("length_s")), dead=[int(c0["dead"][0]), int(c0["dead"][1])])      # R-982, 4: the base res clock on a numbers advantage, with each side's dead who come back at it
    if family == "res": out["res"] = dict(res_timing(c0["t"], m.get("length_s")), back=int(c0["back"]), call_s=RES_READ)      # ... and on the base res itself: told RES_READ s before it, with their dead who come back
    if reports and "window" in out:
        out["deaths"] = _ex_deaths(reports, c0["rid"], *out["window"])
        for d in out["deaths"] or []: d["res"] = res_timing(d["t"], m.get("length_s"))      # ... and on a death: the seconds he is dead before the base res
    return out


def example(path, reports, specs, out_json=None):
    """`cases.py example <plays file> <folder of the stored reports> <family>:<report id>:<m:ss>[:<seconds>[:<team>]] ... [--prices model --series <file>]`: the facts
    of worked examples (R-950), one a spec; the family is one of EXAMPLE_FAMILIES and the seconds the time a family other than `flag` and `again` is read at."""
    X = example_build(path); res = []
    for sp in specs:
        fam, rid, mm, ss, *h = sp.split(":")
        r = example_facts(X, fam, rid, f"{mm}:{ss}", h[0] if h and h[0] else None, reports, team=h[1] if len(h) > 1 else None); res.append(r)
        print(json.dumps(r, ensure_ascii=False, indent=1, default=float))
    if out_json:
        with open(out_json, "w", encoding="utf-8") as fh: json.dump(res, fh, ensure_ascii=False, indent=1, default=float)
    return res


# ---- the usual result of a call, as a sentence in R-962's form at his times (R-984 to R-988)
FAMILY_TIMES = {"boost": 30, "hand": 90, "again": 90, "split": 60, "res": 30}      # R-984, his: the seconds after a decision of each kind at which its result is read (a flag run answered: the end of its exchange, R-986)
CALL_TIMES = {"retreat to the pit": 60, "fall to footmen": 90, "push into their base for NPCs": 60, "run a flag for a backup": 60, "send more on the split": 60, "bring players back from the split": 60, "collapse on the split": 60, "pull a defender back to the main fight": 60,      # his, by the answer (after kills; the main fight with a split out; the defending answers to their split in our base)
              "fall back and reset": 90, "push their flagger": 60, "trade with a split": 60}      # Claude's (R-899, his to overrule): the time of the same answer in its nearest named kind (fall back: up with a runner away; a push on their flagger: a push for NPCs; a trade with a split: more sent on the split)
SCEN_TIMES = {("Up at the main fight, our split out", "bring players back from the split"): 90, ("Up at the main fight, their split in our base", "run a flag for a backup"): 90, ("Down at the main fight, their split in our base", "fall to footmen"): 60}      # his, where a kind's time is not its answer's elsewhere
BASE_CALLS = ("stay and kill", "stay and fight")  # the answer every other is set against: read at the time of the answer it is set beside
HELD_TIMES = {"res": 60}                          # a kind whose plays do not hold his time: read at the nearest second they hold, and said so (a base res play is recorded at 60, 90 and 180 s: the 30 s record is the Reading lane's)
DEATH_TIME = 20                                   # R-985, his: Time Y, the seconds after a death at which its cost is read, for every death
CHANCE_WEIGHT = 3.0                               # R-988: the chance of winning at the call counts this many times a variable where a usual result's like spots are found (`cases.py level` is the measurement; the weight is Claude's, R-899)
LEVEL_WEIGHTS = (0.0, 1.0, 2.0, 3.0, 5.0, 8.0)
USUAL_APART = 1.0                                 # own result and the usual are "about the same" inside the usual's range, or within this many win points


def his_time(family, scenario=None, call=None):
    """The seconds after a decision at which its result is read (R-984): None for a flag run answered (the end of its exchange) and for the answer every
    other is set against (the time of the answer beside it). A call with no time stops the run (R-460)."""
    if family == "flag": return None
    if family in FAMILY_TIMES: return FAMILY_TIMES[family]
    if call in BASE_CALLS: return None
    t = SCEN_TIMES.get((scenario, call), CALL_TIMES.get(call))
    if t is None: raise ValueError(f"no time is set for the call `{call}` of `{scenario}` (R-984, R-460)")
    return t


def _pts(x): return "no change" if round(x) == 0 else f"{x:+.0f}"


def res_timing(t, length=None):
    """The base res clock at second t (R-982, point 4): {"at": the second of the next base res (every two minutes of the match clock, `common.RES_EVERY`),
    "in": the seconds to it}; "at" is None where the match is over before it (`length`). Said only on a team held in its base, a numbers advantage, a death
    and the base res itself (his word): a split, a push on a flagger and the flag calls carry no base res clock."""
    at = (int(t) // RES_EVERY + 1) * RES_EVERY
    if length is not None and at > length: return {"at": None, "in": None}
    return {"at": at, "in": int(round(at - t))}


def _res_say(r, was=True):
    """`the base res was 34 s away (6:00)`; where the match ends first, that."""
    if r["at"] is None: return "the match ended before the next base res"
    return f"the base res {'was ' if was else ''}{r['in']} s away ({cl(r['at'])})"


def res_lines(D, M, rids=None):
    """The base res clock where the report shows it (R-982, point 4: on a team held in its base, a numbers advantage, a death and the base res; nowhere
    else), from the plays file alone: {report id: {"held": [...], "numbers": [...], "res": [...], "deaths": [...]}}, each record with the play's `id` (a
    death: its second `t`, `team`, `who`), `res` (`res_timing`) and `line`. For the Report lane's rows of these four kinds; the decisions' own sentences
    (`usual_lines`) say the same clock for a numbers call and a base res call."""
    out = {}
    for p in D["plays"]:
        rid = p["rid"]
        if (rids is not None and rid not in rids) or rid not in M or p["play"] not in ("pinned", "numbers", "base res"): continue
        o = out.setdefault(rid, {"held": [], "numbers": [], "res": [], "deaths": []}); L = M[rid].get("length_s")
        us = p["team"]; them = next(x for x in M[rid]["teams"] if x != us); r = res_timing(p["t0"], L)
        if p["play"] == "pinned":
            s_ = p["beside"]["pinned_s"]
            how = "breaks out after" if p.get("broke_out") else "is held"
            end = ("" if r["at"] is None else f", {'to within a few seconds of' if abs(s_ - r['in']) <= 12 else 'through' if s_ > r['in'] else 'ending ' + str(r['in'] - s_) + ' s before'} that base res")
            o["held"].append({"id": p["id"], "team": us, "t": p["t0"], "held_s": s_, "broke_out": bool(p.get("broke_out")), "res": r,
                              "line": f"{us} is held in its base from {cl(p['t0'])}: {_res_say(r, False)}. It {how} {s_} s{end}."})
        elif p["play"] == "numbers":
            if "clock" not in p: continue             # a numbers play with no clock is no decision (the wipe's own job)
            dead = [int(x) for x in p["clock"]["dead"]]
            dd = "nobody dead" if not sum(dead) else " and ".join(f"{t_} with {_n_players(n_)} dead" for t_, n_ in zip((us, them), dead) if n_)
            o["numbers"].append({"id": p["id"], "team": us, "t": p["t0"], "numbers": p["numbers"], "side": p.get("numbers_side"), "res": dict(r, dead=dead),
                                 "line": f"{us} is {p.get('numbers_side') or 'level'} on numbers ({p['numbers'].replace('v', ' v ')}) from {cl(p['t0'])}: {_res_say(r, False)}" + ("." if r["at"] is None else f", {dd}.")})
        else:
            n = p["res"]["coming_back"]; rr = res_timing(p["t0"], L)
            o["res"].append({"id": p["id"], "team": us, "t": p["t0"], "call": p.get("call"), "res": dict(rr, back=n),
                             "line": f"{us} in {them}'s base at the base res of {cl(rr['at'] or p['t1'])}, read {rr['in'] if rr['in'] is not None else RES_READ} s before it: {n or 'none'} of {them}'s dead coming back at it."})
    for rid, fc in D["flag_cost"].items():
        if (rids is not None and rid not in rids) or rid not in M: continue
        o = out.setdefault(rid, {"held": [], "numbers": [], "res": [], "deaths": []})
        for d in fc.get("deaths") or []:
            if d.get("pact"): continue
            r = res_timing(d["t"], M[rid].get("length_s"))
            o["deaths"].append({"t": d["t"], "team": d["team"], "who": d["who"], "res": r, "line": f"{d['team']}'s {d['who']} dies at {cl(int(d['t']))}{_dead_res({'res': r})}{'' if r['at'] is None else ' (' + cl(r['at']) + ')'}."})
    return {r: {k: sorted(v, key=lambda x: x["t"]) for k, v in o.items()} for r, o in out.items()}


SAVE_PRE = 3.0                                    # a prot that landed this long or less before the first big hit of a spike was on him as it came (Claude's, R-899)


def spikes_saved(D, M, rids=None):
    """Spikes saved, each team (R-916, words only: the kill attempts of `execution.attempts`, kept on the plays file): how many spikes thrown at a team its
    target lived through, and how fast the saving prot landed. A spike survived is told three ways by its prots (`landed`, seconds from the first big
    hit): a prot already on him as it came (one up at the first big hit, or landed in the SAVE_PRE s before it); a prot that landed after the first
    big hit, with its seconds (the saving prot: the first of them); no prot (healed through, or the spike fell short). A target whose own pact killed
    him is left out. Each team's middle seconds are set beside the middle of every spike survived in the file. {report id: {team: record, "line"}}."""
    out, run = {}, []
    def one(a):
        pre = bool(a.get("prots_up")) or any(x["kind"] == "prot" and -SAVE_PRE <= x["at"] < 0 for x in a.get("landed") or [])
        aft = sorted(x["at"] for x in a.get("landed") or [] if x["kind"] == "prot" and x["at"] >= 0)
        return ("already", None) if pre else ("after", aft[0]) if aft else ("none", None)
    for rid, fc in D["flag_cost"].items():
        if rid not in M: continue
        if "attempts" not in fc: raise ValueError(f"match {rid} carries no kill attempts: run moments.py all again on this engine (R-460)")
        T = {t_: {"thrown": 0, "survived": 0, "already": 0, "none": 0, "after": []} for t_ in M[rid]["teams"]}
        for a in fc["attempts"]:
            if a["kind"] != "spike" or a.get("pact"): continue
            o = T[next(t_ for t_ in M[rid]["teams"] if t_ != a["team"])]; o["thrown"] += 1
            if a["killed"]: continue
            o["survived"] += 1; k, v = one(a)
            if k == "after": o["after"].append(round(v, 1)); run.append(v)
            else: o[k] += 1
        if rids is None or rid in rids: out[rid] = T
    mid = float(np.median(run)) if run else None
    for rid, T in out.items():
        say = []
        for t_, o in T.items():
            o["middle_s"] = float(np.median(o["after"])) if o["after"] else None
            if not o["thrown"]: say.append(f"{t_} had no spike thrown at it"); continue
            parts = ([f"the saving prot landed {o['middle_s']:.1f} s after the first big hit in the middle of {len(o['after'])}"] if o["after"] else []) + \
                    ([f"{o['already']} with a prot already on the target"] if o["already"] else []) + ([f"{o['none']} with no prot (healed through, or the spike fell short)"] if o["none"] else [])
            say.append(f"{t_} lived through {o['survived']} of the {o['thrown']} thrown at it" + (f" ({'; '.join(parts)})" if parts else ""))
        T["line"] = "Spikes saved: " + ". ".join(say) + "." + ("" if mid is None else f" Over the run's matches the saving prot lands a middle {mid:.1f} s after the first big hit.")
        T["run_middle_s"] = mid
    return out


def clock_report(path, which=(), out_json=None):
    """`cases.py res-clock <plays file> [<report id> ...] [--json out]`: the base res clock on the four kinds that show it (`res_lines`) and the spikes saved,
    each team (`spikes_saved`), for every match of the file or those named."""
    D, M = load(path)
    rids = {r for r in M if any(r.startswith(w) for w in which)} if which else None
    if which and not rids: raise ValueError(f"{which} name no match of the run (R-460)")
    R, S = res_lines(D, M, rids), spikes_saved(D, M, rids)
    for rid in sorted(S):
        print(f"\n{' v '.join(M[rid]['teams'])}  https://gvg.report/report/{rid}#map\n  {S[rid]['line']}")
        for k in ("held", "numbers", "res", "deaths"):
            for x in R.get(rid, {}).get(k, []): print(f"  {cl(x['t'])}  [{k}]  {x['line']}")
    if out_json:
        with open(out_json, "w", encoding="utf-8") as fh: json.dump({"res_clock": R, "spikes_saved": S}, fh, ensure_ascii=False, indent=1, default=float)
    return R, S


def _dead_res(d):
    """`, 34 s before the base res` on a death (R-982, 4): the seconds he is dead at the least before he can come back at the base."""
    r = d.get("res")
    return "" if not r else ", with no base res left in the match" if r["at"] is None else f", {r['in']} s before the base res"


def _own_words(o):
    n = lambda k: "nobody" if not k else _n_players(int(k))
    fl = o.get("flag lead change"); fl = None if fl is None or fl != fl else fl
    flag = "" if fl is None else ", and the flag lead had not moved" if abs(fl) < 0.05 else f", and had {'gained' if fl > 0 else 'given up'} {abs(fl):.1f} flags of lead"
    return f"had killed {n(o['kills'])} and lost {n(o['deaths'])}{flag}"


def _usual_words(u):
    fl = u.get("flag lead change")
    flag = "" if fl is None else ", the flag lead unchanged" if abs(fl) < 0.05 else f", {'gaining' if fl > 0 else 'giving up'} {abs(fl):.1f} flags of lead"
    r = u["win_points_range"]
    return f"{u['kills']:.1f} kills for {u['deaths']:.1f} deaths{flag}: {'the chance of winning unmoved' if round(u['win_points']) == 0 else format(u['win_points'], '+.0f') + ' win point' + ('' if round(abs(u['win_points'])) == 1 else 's')} ({r[0]:+.1f} to {r[1]:+.1f})"


def usual_sentence(f):
    """A decision's sentence in the form of R-944 and R-962, from its facts (`example_facts`): the guild's call, what it got in its parts and on the chance of
    winning at the kind's time (R-984; a flag run answered at the end of its exchange, R-986, the boost after as a fact), what teams in like spots usually
    got for the same call in the same parts, the best other answer only (R-982, 5), how the two compare and how the guild's result stands to the usual,
    then the faults of either team in the window (the deaths the stored report tells). The usual result is given whether or not the like spots stand
    round the spot, and the gap is not said (R-987). A reading, not advice (the test on unseen matches is the gate behind it, R-956)."""
    us, them, call, fam = f["team"], f["foe"], f["call"], f["family"]
    flagfam = fam in ("flag", "again")
    mine = (NONE if call == NONE else EXCH_BOTH) if flagfam else call
    did = f"{us} {DID_WORDS[call]} {READS[0]} s after {'its own cap' if fam == 'again' else them + chr(39) + 's runner set off'}" if flagfam else f"{us}'s call: \"{call}\""
    if "own" not in f: return f"{did}. Not read: {f['exchange']['why'] or 'the match ends before the read'}."
    r_ = f.get("res")                                 # the base res clock, on a numbers advantage and the base res only (R-982, 4)
    if r_ and fam == "numbers":
        dd = "nobody was dead" if not sum(r_["dead"]) else " and ".join(f"{tm_} had {_n_players(n_)} dead" for tm_, n_ in zip((us, them), r_["dead"]) if n_)
        did += f". At the call {_res_say(r_)}" + ("" if r_["at"] is None else f": {dd}")
    if r_ and fam == "res" and r_["at"] is not None:
        did += f". The base res was at {cl(r_['at'])}, {r_['in']} s after the call was read, with {r_['back'] or 'none'} of {them}'s dead coming back at it"
    o, p0 = f["own"], f["chance_at_call"]; e = f.get("exchange")
    if fam == "flag":
        when = f"By the end of the exchange at {cl(f['clock']['anchor'] + e['end'])} ({e['kind']})"
        after = "" if e.get("boost_after") is None else f" The next boost came at {cl(f['clock']['anchor'] + e['boost_after'])}."
    else: when, after = f"{f['read_s']} s on", ""
    L = [f"{did}.", f"{when} {us} {_own_words(o)}; its chance of winning went from {p0:.0f}% to {p0 + o['win_points']:.0f}% ({_pts(o['win_points'])}).{after}"]
    C = f["calls"] if isinstance(f.get("calls"), dict) else {}
    u = C.get(mine); ok = lambda x: x is not None and not x.get("too_few")
    fair = None                                       # the call is no worse than the best other answer (None: no other answer to set it against)
    f["verdict"] = None
    if not ok(u): L.append("Too few like spots with the same call to give its usual result.")
    else:
        L.append(f"Teams in like spots who made the same call usually got {_usual_words(u)}.")
        alts = sorted(((a, x) for a, x in C.items() if a != mine and ok(x)), key=lambda ax: -ax[1]["win_points"])
        if alts:
            a, x = alts[0]; d = u["win_points"] - x["win_points"]
            L.append(f"Teams whose call was \"{a}\" usually got {_usual_words(x)}.")
            apart = u["win_points_range"][0] > x["win_points_range"][1] or x["win_points_range"][0] > u["win_points_range"][1]
            L.append("The two answers usually come out about the same." if not apart else f"\"{mine if d > 0 else a}\" is the usual better call here by about {abs(d):.0f} win points.")
            fair = not apart or d > 0
        gap = o["win_points"] - u["win_points"]; lo, hi = u["win_points_range"]
        same = lo <= o["win_points"] <= hi or abs(gap) < USUAL_APART
        L.append(f"{us}'s result was about the usual for its call." if same else f"{us}'s result was {abs(gap):.0f} win points {'over' if gap > 0 else 'under'} the usual for its call.")
    D = f.get("deaths")
    if D is not None:
        said = [f"{d['team']}'s {d['who']} dies{' to a spike' if d.get('spike') else ''} at {cl(int(d['t']))}{_dead_res(d)}" + (f" (faults: {', '.join(d['missed'])})" if d.get("missed") else " (no fault found)") for d in D if not d.get("pact")]
        if not said: L.append("Nobody died in the window.")
        else: L.append("Deaths in the window and their faults: " + "; ".join(said) + ".")
        if ok(u) and not same and gap < 0:
            # his word (2 December 2026): a loss is put on execution only where a fault was found in the window; under the usual with none found is
            # "a fair call, but no fault found" (R-947's check: the faults found go with about 8% of the spread of these gaps)
            fault = any(d["team"] == us and d.get("missed") for d in D)
            f["verdict"] = ("fair call" if fair else "worse call" if fair is False else "no other answer") + (", lost on execution" if fault else ", no fault found")
            L.append({(True, True): "A fair call, lost on execution.", (True, False): "A fair call, but no fault found.",
                      (False, True): f"Lost on the call and on execution: the usual worse call, and faults of {us}'s found.", (False, False): f"Lost on the call: the usual worse call, with no fault of {us}'s found.",
                      (None, True): "Lost on execution.", (None, False): "A result worse than usual, but no fault found."}[(fair, fault)])
    return " ".join(L)


def usual_facts(X, family, c, reports=None, K=EXCH_K):
    """One case's facts at his time for its kind (R-984). The answer every other is set against (stay and kill, stay and fight) has no time of its own:
    it is read at the time of the best other answer, each other answer taken at its own time."""
    hold = lambda t: HELD_TIMES.get(family, t)
    t = his_time(family, c["scenario"], c["call"])
    if family == "flag" or t is not None: return example_facts(X, family, c["rid"], cl(c["t"]), None if family == "flag" else hold(t), reports, K, case=c), t
    rows = [x for x in X[family] if x["scenario"] == c["scenario"]]
    T = {a: his_time(family, c["scenario"], a) for a in {x["call"] for x in rows} if a not in BASE_CALLS}
    F = {t_: example_facts(X, family, c["rid"], cl(c["t"]), t_, reports, K, case=c) for t_ in sorted(set(T.values()))}
    if not F: raise ValueError(f"`{c['scenario']}` holds no answer but `{c['call']}`: nothing to set it against (R-460)")
    best = max(((F[t_]["calls"][a]["win_points"], t_) for a, t_ in T.items() if a in F[t_]["calls"] and not F[t_]["calls"][a].get("too_few")), default=(None, min(F)))[1]
    f = F[best]; f["calls"] = {a: x for a, x in f["calls"].items() if a == c["call"] or T.get(a) == best}      # only the answers whose own time this is
    return f, best


def usual_lines(X, reports=None, rids=None):
    """Every decision of the matches `rids` (all where None) with its sentence in R-962's form at his times: {report id: [record]} in match order. A record:
    `id` (its play's), `kind` (the family), `scenario`, `t`, `team`, `call`, `his_time` (None: the end of its exchange), `read_s` (the second read; it
    differs from his time only where the plays do not hold it, HELD_TIMES), `foe`, `window` (the seconds of the match its result is read over; None where it is not read), `chance_at_call`, `line`, `verdict` (where its result is
    under the usual: whether the call was fair and whether a fault of its own was found in the window; None otherwise, and where no stored report is given), and the
    facts the line is written from (`own`, `calls`, `exchange`).
    A flag run answered is told at the 15 s read alone. For the match report (the Report lane lays it out)."""
    out = collections.defaultdict(list)
    for fam in EXAMPLE_FAMILIES:
        for c in X[fam]:
            if rids is not None and c["rid"] not in rids: continue
            if fam in ("flag", "again") and c.get("read", READS[0]) != READS[0]: continue
            f, t = usual_facts(X, fam, c, reports)
            out[c["rid"]].append({"id": c["id"], "kind": fam, "scenario": c["scenario"], "t": c["t"], "team": c["team"], "call": c["call"], "his_time": t, "read_s": f.get("read_s"), "foe": f["foe"], "window": f.get("window"),
                                  "chance_at_call": f["chance_at_call"], "line": usual_sentence(f), "verdict": f.get("verdict"), "res": f.get("res"), "own": f.get("own"), "calls": f.get("calls"), "exchange": f.get("exchange")})
    return {r: sorted(v, key=lambda x: (x["t"], x["kind"], x["team"])) for r, v in out.items()}


def usual(path, reports, which=("f1",), out_json=None, quiet=False):
    """`cases.py usual <plays file> <folder of the stored reports, or -> [f1 | all | <report id> ...] [--json out] [--quiet] [--prices model --series <file>]`: the decisions of
    a set of whole games of the development set (default f1), of every match of the run (`all`; for R-947's check at a checkpoint, `execution.py gap`), or
    of the matches named, each with its sentence in R-962's form at his times. `--quiet` prints the count alone."""
    X = example_build(path)
    dv = json.load(open(os.path.join(REPO, "data", "model", "dev_set.json")))
    want = set()
    for w in which:
        got = set(X["M"]) if w == "all" else {x["rid"] for x in dv["whole_game"] if x.get("set") == w and x["rid"] in X["M"]} or {r for r in X["M"] if r.startswith(w)}
        if not got: raise ValueError(f"`{w}` names no match of the run and no set of the development set (R-460)")
        want |= got
    res = usual_lines(X, None if reports == "-" else reports, want)
    if quiet: print(f"{sum(len(v) for v in res.values())} decisions of {len(res)} matches written")
    for rid, rows in ({} if quiet else res).items():
        print(f"\n{' v '.join(X['M'][rid]['teams'])}  https://gvg.report/report/{rid}#map")
        for r in rows: print(f"  {cl(r['t'])}  [{r['kind']}: {r['scenario']}; read at {r['read_s']} s]  {r['line']}")
    if out_json:
        with open(out_json, "w", encoding="utf-8") as fh: json.dump(res, fh, ensure_ascii=False, indent=1, default=float)
    return res

GATE_LEAN = 1.0                                   # the gate (R-956): a kind's usual result "holds" where its lean on unseen matches is under this many win points, or its 90% range holds nought (Claude's, R-899)
GATE_MIN = 100                                    # ... and a kind with fewer decisions read than this is "too few to say"
GATE_KINDS = {"flag": "their flag run answered", "again": "run again after our cap", "hand": "a flag in hand", "boost": "their boost 30 s away", "numbers": "numbers after kills",
              "main": "the main fight with a split out", "split": "the answer to a split", "res": "leaving before their base res"}


def gate(path, out_json=None):
    """`cases.py gate <the file of `cases.py usual ... all --json`> [--json out]`: the gate (R-956), by kind of decision: does the usual result of a call hold
    on unseen matches. Every decision's usual result is built from like spots of other matches alone and priced by a win model fitted without the match's
    group, so each match is unseen by its own usual result. For each kind: how far off the usual is (the middle distance between a team's result and its
    call's usual, win points, beside the same for the plain mean of that call in that kind of spot, other matches only: the usual must be no further off),
    which way it leans (the mean of result less usual, with its 90% range over whole matches, on the chance and in kills and deaths), and whether a
    higher usual goes with a higher result (the slope of result on usual: 1 is right, 0 is no information). `holds`: the lean under GATE_LEAN points or
    its range holding nought, and the usual no further off than the plain mean. A reading of the usual results, not of which call is better."""
    R = {k: v for k, v in json.load(open(path, encoding="utf-8")).items() if isinstance(v, list)}; res = {}      # the file also says what it was priced by
    rows = [dict(r, rid=rid) for rid, v in R.items() for r in v]
    def mine(r):
        C = r.get("calls") if isinstance(r.get("calls"), dict) else {}
        u = C.get((NONE if r["call"] == NONE else EXCH_BOTH) if r["kind"] in ("flag", "again") else r["call"])
        return None if u is None or u.get("too_few") or not r.get("own") else u
    def rng(v, rids):
        lo, hi = _ex_range(v, rids); return [float(np.mean(v)), lo, hi]
    print(f"The gate (R-956): does the usual result of a call hold on unseen matches, by kind of decision ({len(rows):,} decisions of {len(R):,} matches)")
    print(f"{'kind':34} {'read':>6} {'matches':>7}  {'off, usual':>10} {'off, plain':>10}  {'lean, win points':>22}  {'kills':>6} {'deaths':>6}  {'slope':>18}  verdict")
    for fam in EXAMPLE_FAMILIES:
        V = [(r, mine(r)) for r in rows if r["kind"] == fam]; n_all = len(V); V = [(r, u) for r, u in V if u is not None]
        if not V: res[fam] = {"decisions": n_all, "read": 0, "verdict": "too few to say"}; print(f"{GATE_KINDS[fam]:34} {0:6d}  none read (of {n_all})"); continue
        own = np.array([r["own"]["win_points"] for r, _ in V], float); us = np.array([u["win_points"] for _, u in V], float); rid = [r["rid"] for r, _ in V]
        # the plain mean: the same call in the same kind of spot, every other match's decisions, no like spots
        tot = collections.defaultdict(lambda: [0.0, 0]); per = collections.defaultdict(lambda: [0.0, 0])
        for (r, _), o in zip(V, own):
            k = (r["scenario"], r["call"]); tot[k][0] += o; tot[k][1] += 1; per[k + (r["rid"],)][0] += o; per[k + (r["rid"],)][1] += 1
        def plain(r):
            k = (r["scenario"], r["call"]); a, n = tot[k]; a2, n2 = per[k + (r["rid"],)]
            return (a - a2) / (n - n2) if n > n2 else np.nan
        pl = np.array([plain(r) for r, _ in V], float); ok = ~np.isnan(pl)
        lean = rng(own - us, rid)
        part = lambda k: None if not all(k in r["own"] and u.get(k) is not None for r, u in V) else round(float(np.mean([r["own"][k] - u[k] for r, u in V])), 2)
        # the slope of result on usual, its range by leaving a group of matches out in turn (10 groups by the report id's order)
        def slope(m): return float(np.polyfit(us[m], own[m], 1)[0]) if m.sum() > 2 and us[m].std() > 0 else np.nan
        ids = sorted(set(rid)); grp = {x: n % 10 for n, x in enumerate(ids)}; g = np.array([grp[x] for x in rid])
        b = slope(np.ones(len(V), bool)); J = np.array([slope(g != k) for k in range(10)]); se = float(np.sqrt(9 / 10 * np.nansum((J - np.nanmean(J)) ** 2)))
        off_u, off_p = float(np.median(np.abs(own - us)[ok])), float(np.median(np.abs(own - pl)[ok]))
        few = len(V) < GATE_MIN or len(ids) < MIN_MATCHES
        level = abs(lean[0]) < GATE_LEAN or lean[1] <= 0 <= lean[2]
        verdict = "too few to say" if few else "holds" if level and off_u <= off_p + 0.05 else "leans " + ("low" if lean[0] > 0 else "high") if not level else "no nearer than the plain mean"
        res[fam] = {"kind": GATE_KINDS[fam], "decisions": n_all, "read": len(V), "matches": len(ids), "off_usual": round(off_u, 2), "off_plain": round(off_p, 2), "lean": [round(x, 2) for x in lean],
                    "lean_kills": part("kills"), "lean_deaths": part("deaths"), "slope": [round(b, 2), round(b - Z * se, 2), round(b + Z * se, 2)], "verdict": verdict, "holds": verdict == "holds"}
        f2 = lambda x: "     -" if x is None else f"{x:+6.2f}"
        print(f"{GATE_KINDS[fam]:34} {len(V):6d} {len(ids):7d}  {off_u:10.1f} {off_p:10.1f}  {lean[0]:+6.2f} ({lean[1]:+.1f} to {lean[2]:+.1f})  {f2(part('kills'))} {f2(part('deaths'))}  {b:5.2f} ({b - Z * se:.2f} to {b + Z * se:.2f})  {verdict}")
    print("off: the middle distance, in win points, between a team's result and the usual result of its call (usual), or the plain mean of that call in that kind of spot (plain).")
    print("lean: result less usual (over nought: teams did better than the usual said, so the usual leans low). kills, deaths: the same in players. slope: 1 is right, 0 no information.")
    if out_json:
        with open(out_json, "w", encoding="utf-8") as fh: json.dump(res, fh, ensure_ascii=False, indent=1)
    return res


def level(path, out_json=None, most=400):
    """`cases.py level <plays file> [--json out]`: like spots level at the start (notes 45; R-988): for each family and each weight on the chance of winning
    at the call (LEVEL_WEIGHTS; 0 is the chance left out as a column of its own), over the spots of the family (every n-th, `most` at most): how far the
    spot's own chance lies from the mean of its same-call like spots' (the middle spot's and the nine-in-ten spot's, in points), the share of spots whose
    like spots stand round it on the chance (inside nine in ten of them), and what the weight costs: how far the like spots stand on the other variables,
    as a multiple of weight 0's. The weight in use is CHANCE_WEIGHT."""
    X = example_build(path); res = {}
    print(f"{'family':10} {'weight':>6} {'spots':>6} {'chance off, middle':>19} {'nine in ten':>12} {'stand round':>12} {'other variables':>16}")
    for fam in EXAMPLE_FAMILIES:
        by = collections.defaultdict(list)
        for c in X[fam]: by[c["scenario"]].append(c)
        base = None
        for w in LEVEL_WEIGHTS:
            off, rnd, far = [], [], []
            for name, rows in by.items():
                if len(rows) < MIN_PLAYS: continue
                flagfam = fam in ("flag", "again")
                s = LikeSpots(rows, price=lambda c: 100 * c["p0"], weight=w) if flagfam else Scenario(rows, chance_weight=w or 1e-9)
                p0 = np.array([100 * c["p0"] for c in rows]); Zo = s.Z[:, :-1]
                for i in range(0, len(rows), max(1, len(rows) * len(by) // most)):
                    if flagfam:
                        g = s.groups(i, EXCH_K, np.ones(len(rows), bool)); j = None if g is None else g[int(rows[i]["call"] != NONE)]
                    else: j = s.near(i, rows[i]["call"], EXCH_K, False)
                    if j is None or len(j) < MIN_PLAYS: continue
                    lo, hi = np.percentile(p0[j], [5, 95])
                    off.append(abs(p0[i] - p0[j].mean())); rnd.append(lo <= p0[i] <= hi); far.append(float(((Zo[j] - Zo[i]) ** 2).sum(axis=1).mean()))
            if not off: continue
            base = base or float(np.mean(far))
            r = {"spots": len(off), "off_middle": float(np.median(off)), "off_9in10": float(np.percentile(off, 90)), "round": float(np.mean(rnd)), "other": float(np.mean(far)) / base}
            res.setdefault(fam, {})[str(w)] = r
            print(f"{fam:10} {w:6.0f} {r['spots']:6d} {r['off_middle']:19.1f} {r['off_9in10']:12.1f} {r['round']:12.0%} {r['other']:16.2f}")
    if out_json:
        with open(out_json, "w", encoding="utf-8") as fh: json.dump(res, fh, ensure_ascii=False, indent=1)
    return res


TIMEY_STEP, TIMEY_TO = 10, 180                   # Time Y (R-943): the chance of winning is followed every 10 s to 180 s from the grid second just before an execution event
TIMEY_CLEAR = 20                                 # ... and a like second with no such event is one with no death of the team in the 20 s after it
TIMEY_KINDS = ("any death", "a death to a spike", "a death to a burst on a hurt player", "a death with no spike on him", "the first death of a fight (no death of either team in the 30 s before)")


def timey(reports, out_json=None):
    """`cases.py timey <folder of the stored match reports>` (a checkout of the branch `reports`): Time Y, how long an execution event takes to show on the
    chance of winning (R-943), for the events the stored record holds by the second: a death, by its kind. Read as Time X is (`timex`): the effect is a gap,
    here between the dying team's chance from just before the death on, and the chance over the same seconds from like seconds of other play with no death
    of the team in the next `TIMEY_CLEAR` s (like: the same tenth of the chance of winning, the same five minutes of the match, the same drift over the 30 s
    before: falling, flat or rising by 2 points). Time Y is the earliest time the gap has reached `TIMEX_SHOWN` of the largest it gets; the matches are drawn
    again `DRAWS` times for how sure. The chance is the stand-in's as the reports hold it (every 10 s), or with `--prices model` the win model's held-out
    chance (`winmodel-series`), for the matches it has. Deaths that follow in the window are part of what a death usually leads to and stay in. A pact
    death (a Death Pact Signet's) is no event of its own. A failed spike is not told by the second in any stored record, and is not read (said)."""
    files = sorted(f for f in os.listdir(reports) if f.endswith(".json"))
    if not files: raise ValueError(f"{reports} holds no match report (R-460)")
    counted, NH = set(__import__("common").replay_index()), TIMEY_TO // TIMEY_STEP
    NB = 10 * 5 * 3
    kinds = {k: [] for k in TIMEY_KINDS}; ctrl_s, ctrl_n, used, no_model = [], [], 0, 0
    for f in files:
        r = json.load(open(os.path.join(reports, f), encoding="utf-8")); rid = r.get("rid") if isinstance(r, dict) else None      # the folder's index is no report
        if rid not in counted: continue
        if SERIES is not None and rid not in SERIES: no_model += 1; continue
        used += 1; tags = [t["tag"] for t in r["teams"]]; won = [t.get("won") for t in r["teams"]]
        n = int(r["dur"]) // TIMEY_STEP + 1
        if SERIES is not None: ch = [np.array(SERIES[rid][tg][::TIMEY_STEP // SERIES_STEP][:n], float) for tg in tags]
        else:
            s0 = np.array([c for _, c in r["series"]][:n], float); ch = [s0, 100 - s0]
        for c in ch:                                             # a second with no reading keeps the reading before it (the first, the one after)
            if np.isnan(c).all(): c[:] = 50.0
            for k in range(len(c)):
                if np.isnan(c[k]): c[k] = c[k - 1] if k and not np.isnan(c[k - 1]) else c[~np.isnan(c)][0]
        deaths = sorted(((d["t"], tags.index(d["team"]), d) for d in r["deaths"]), key=lambda x: x[:2])
        Cs, Cn, Dk = np.zeros((NB, NH)), np.zeros(NB), {k: [np.zeros((NB, NH)), np.zeros(NB)] for k in TIMEY_KINDS}
        for tm in (0, 1):
            c = ch[tm]; end = 100.0 if won[tm] else 0.0 if won[1 - tm] else float(c[-1])
            full = np.concatenate([c, np.full(NH + 1, end)])
            def spot(k):
                drift = full[k] - full[max(k - 3, 0)]
                return (min(int(full[k] // 10), 9) * 5 + min(k * TIMEY_STEP // 300, 4)) * 3 + (0 if drift < -2 else 2 if drift > 2 else 1), full[k + 1:k + 1 + NH] - full[k]
            own = [t for t, w, _ in deaths if w == tm]
            for k in range(len(c)):
                if any(k * TIMEY_STEP < t <= k * TIMEY_STEP + TIMEY_CLEAR for t in own): continue
                b, v = spot(k); Cs[b] += v; Cn[b] += 1
            for t, w, d in deaths:
                if w != tm or d.get("pact"): continue
                k = min(max(int((t - TIMEY_STEP / 2) // TIMEY_STEP), 0), len(c) - 1); b, v = spot(k)
                head = d.get("head", "")
                which = ["any death", "a death to a spike" if " dies to a spike" in head else "a death to a burst on a hurt player" if "burst on a hurt player" in head else "a death with no spike on him" if "no spike on him" in head else None]
                if not any(t - 30 <= t2 < t for t2, _, _ in deaths): which.append(TIMEY_KINDS[4])
                for kd in which:
                    if kd: Dk[kd][0][b] += v; Dk[kd][1][b] += 1
        ctrl_s.append(Cs); ctrl_n.append(Cn)
        for kd in TIMEY_KINDS: kinds[kd].append(Dk[kd])
    CS, CN = np.array(ctrl_s), np.array(ctrl_n); G = len(CS); H = [TIMEY_STEP * (j + 1) for j in range(NH)]
    price = "the win model's held-out chance" if SERIES is not None else "the stand-in's price (R-904), as the stored reports hold it"
    pr = print
    pr(f"Time Y: when an execution event's effect on the chance of winning has fully shown (R-943), on {used} counted matches with a stored report" + (f" ({no_model} left out: no held-out win model)" if no_model else "") + f". The chance: {price}.")
    pr(f"The effect: the dying team's chance from the grid second just before the death, less the same from like seconds with no death of the team in the next {TIMEY_CLEAR} s (win points; negative: the death cost). Fully shown: the earliest")
    pr(f"time the gap has reached {100 * TIMEX_SHOWN:.0f}% of the largest it gets. The range is 90%, a match one draw; the draws are {DRAWS} redrawn sets of matches. A report: nothing reads it.")
    res = {"about": f"cases.py timey: Time Y by kind of death (R-943). The dying team's chance of winning ({price}) every {TIMEY_STEP} s after the death, less like seconds with no death; the earliest time the gap has reached {TIMEX_SHOWN} of its largest. A report.",
           "matches": used, "price": "win model" if SERIES is not None else "stand-in", "times": H, "kinds": {}}
    show = [j for j, h in enumerate(H) if h in (10, 20, 30, 60, 90, 120, 150, 180)]
    def shown(g):
        i = int(np.argmax(np.abs(g))); s = 1.0 if g[i] >= 0 else -1.0
        return next(j for j in range(len(g)) if s * g[j] >= TIMEX_SHOWN * abs(g[i]))
    for kd in TIMEY_KINDS:
        DS, DN = np.array([x[0] for x in kinds[kd]]), np.array([x[1] for x in kinds[kd]])
        def gap(w):
            cn = w @ CN; cm = np.einsum("m,mbh->bh", w, CS) / np.maximum(cn, 1)[:, None]; dn = (w @ DN) * (cn > 0)
            return (np.einsum("m,mbh->bh", w, DS) * (cn > 0)[:, None] - dn[:, None] * cm).sum(0) / max(dn.sum(), 1)
        n_ev, n_m = int(DN.sum()), int((DN.sum(1) > 0).sum())
        if n_ev < MIN_PLAYS or n_m < MIN_MATCHES: pr(f"\n{kd}: too few to read"); res["kinds"][kd] = {"too_few": True, "events": n_ev}; continue
        g0 = gap(np.ones(G)); rng = np.random.default_rng(7)
        dr = np.array([gap(rng.multinomial(G, np.ones(G) / G).astype(float)) for _ in range(DRAWS)])
        lo, hi = np.percentile(dr, [5, 95], 0); i = int(np.argmax(np.abs(g0))); at = np.array([H[shown(d)] for d in dr]); ty = H[shown(g0)]
        bands = {"10 to 30 s": float(np.mean(at <= 30)), "40 to 60 s": float(np.mean((at > 30) & (at <= 60))), "70 to 120 s": float(np.mean((at > 60) & (at <= 120))), "130 to 180 s": float(np.mean(at > 120))}
        res["kinds"][kd] = {"events": n_ev, "matches": n_m, "apart": [[round(float(g0[j]), 2), round(float(lo[j]), 2), round(float(hi[j]), 2)] for j in range(NH)], "largest_at": H[i], "clear": bool(lo[i] > 0 or hi[i] < 0),
                            "time_y": ty, "draws": {k: round(v, 2) for k, v in bands.items()}, "draws_middle": float(np.median(at)), "at_10_s_share_of_largest": round(float(g0[0] / g0[i]), 2) if g0[i] else None}
        pr(f"\n{kd}: {n_ev} deaths in {n_m} matches")
        pr("   s on    " + "".join(f"{H[j]:>22}" for j in show))
        pr("   apart   " + "".join(f"{f'{g0[j]:+.1f} ({lo[j]:+.1f} to {hi[j]:+.1f})':>22}" for j in show))
        pr(f"   Time Y {ty} s; largest at {H[i]} s; {100 * g0[0] / g0[i]:.0f}% of it there by 10 s" + ("; STILL GROWING at the record's end" if ty == H[-1] else "") + ". Draws: " + ", ".join(f"{k} {100 * v:.0f}%" for k, v in bands.items()) + f" (middle {np.median(at):.0f} s)")
    pr("\nNot read: a failed spike (a kill attempt survived). No stored record tells one by the second: the reports hold the deaths, and the attempts file holds counts. It is the measurement lane's to write beside the deaths, and can then be read here the same way.")
    if out_json:
        with open(out_json, "w") as fh: json.dump(res, fh, ensure_ascii=False, indent=1, default=float)
    return res


def case(path, rid, at):
    """One decision as its card: the situation, each call's worth among the nearest cases, the verdict, and three of
    the nearest cases of each call with their replay links and the second to look at. Their run and our answer is
    shown at its first read. A verdict is a reading, not advice, until the held-out test shows a gain for its scenario."""
    D, M, B, P, C, skipped, S = build(path)
    K, _ = choose_k(S)
    t = (lambda a: int(a[0]) * 60 + int(a[1]))(at.split(":"))
    hits = [(abs(c["t"] - t), c.get("read", 0), name, i) for name, s in S.items() for i, c in enumerate(s.C) if c["rid"].startswith(rid)]
    if not hits: sys.exit("no flag or boost case in that match")
    _, _, name, i = min(hits)
    s = S[name]; c = s.C[i]; m = M[c["rid"]]; r = s.read(i, K, False)
    print(f"{' v '.join(m['teams'])}, {m['map']}, {m['date']}, {cl(c['t'])}: https://gvg.report/report/{c['rid']}#map")
    print(f"  {c['said']}\n  scenario: {name}; {c['team']}'s call: {c['call']}; chance of winning at that second {100 * c['p0']:.0f}%")
    print("  matched on: " + "; ".join(f"{n} {v:.0f}" if isinstance(v, (int, float)) and abs(v) >= 10 else f"{n} {v}" for n, v in zip(VARS + MORE, c["x"] + (c["more"] or []))))
    print("  what followed: " + ", ".join(f"{c['v'][H]:+.1f} win points at {H} s" for H in HORIZONS if H in c["v"]) + f"; at 180 s deaths {c['hard']['180']['deaths']}, NPCs lost {c['hard']['180']['npcs']}, flag lead {c['hard']['180']['lead_change']}")
    for a, w in sorted(r["calls"].items(), key=lambda kv: -kv[1]["worth"]):
        print(f"  {a:34} worth {w['worth']:+5.1f} win points 180 s on (90% range {w['worth'] - Z * w['se']:+.1f} to {w['worth'] + Z * w['se']:+.1f}), from {w['plays']} plays in {w['matches']} matches")
        for j in w["near"][:3]:
            x = s.C[j]; mm = M[x["rid"]]
            print(f"      {' v '.join(mm['teams'])}, {mm['map']}, {mm['date']}, {cl(x['t'])} ({x['team']}; {x['v']['180']:+.1f}): https://gvg.report/report/{x['rid']}#map")
    print(f"  the better call in similar spots: {r['advice']}" + (f", ahead of the next by {r['margin']:.1f} win points (90% range {r['range'][0]:+.1f} to {r['range'][1]:+.1f})" if r["advice"] else "") + f"; the call made: {r['verdict']}")


# ---- the timing ladder: a check of the flag readings themselves (2026-11-19, his ask; a report, never a verdict)
LADDER_READS = (15, 30, 45)                      # the 45 s read is back for this check only (his word, 2026-11-19); the advice is still read at 15 and 30 s (R-544)
RUNGS = ("ours set off before theirs", "within 15 s of theirs", "15 to 30 s after", "30 to 45 s after", "45 to 90 s after", "later than 90 s, or never")
_rung = lambda d: 5 if d is None or d > 90 else 0 if d < 0 else 1 if d <= 15 else 2 if d <= 30 else 3 if d <= 45 else 4
LEAD_BANDS = ((-9, -1.0, "a flag or more behind"), (-1.0, -0.35, "about half a flag behind"), (-0.35, 0.35, "level"), (0.35, 1.0, "about half a flag ahead"), (1.0, 9, "a flag or more ahead"))


def _held(tr, a, b, side="own"):
    """Seconds of (a, b] from their runner's set-off in which `side` holds the stand, from the caps themselves."""
    own, t, n = tr["stand"][0], 0, 0
    for u, h in sorted(tr["caps"]) + [[10 ** 6, None]]:
        lo, hi = max(t, a), min(u, b)
        if hi > lo and own == side: n += hi - lo
        own, t = h, u
    return n


def _this_flag(c, H=180):
    """Seconds of the H from their runner's set-off in which this flag of theirs holds the stand: from its cap to our
    next cap. 0 when it never got in."""
    if c["their_in"] is None or c["their_in"] >= H: return 0
    nx = min([u for u, h in c["tr"]["caps"] if h == "own" and u > c["their_in"]] or [10 ** 6])
    return min(nx, H) - c["their_in"]


def ladder_cases(D, M):
    """One case a run of theirs that we had to answer (the opening, Shadow of Haste runs and a flag of ours already in
    hand set aside, as in the similar cases), on one clock: their runner's set-off (the second he turned for home,
    R-498). `delay` is our next runner's set-off less theirs, by the same reading of a set-off; None when we never
    ran again. `stand` is the holder of the stand as the engine reads it for the case, at the second of its clock.
    `from_cap`: our own runner was already out when theirs set off, so the decision (run again, or not) is ours only
    from our cap, and its clock is our cap (R-546)."""
    out, skipped = [], collections.Counter()
    for p in D["plays"]:
        if p["play"] != "flag" or "clock" not in p: continue
        if "track" not in p: sys.exit("this plays file has no `track` on its flag plays: run `moments.py all` again with this engine")
        if p.get("soh") or p.get("runner_soh"): skipped["Shadow of Haste run (R-456)"] += 1; continue
        if p.get("opening"): skipped["the opening (R-541)"] += 1; continue
        if p["ours"] == "a flag already in hand": skipped["our flag already in hand"] += 1; continue
        tr, k, st = p["track"], p["clock"], p["state"]
        if st["stand"] not in ("own", "enemy"): skipped["nobody holds the stand"] += 1; continue
        if tr["lead"][0] is None: skipped["flag lead not read (no labelled hall)"] += 1; continue
        delay = None if k["our_off"] is None else k["our_off"] - k["their_off"]
        in_ = lambda how, end: (end - k["their_off"]) if (how == "captured" and end is not None) else None
        af = {H: p["after"][H] for H in HORIZONS if H in p["after"] and not p["after"][H]["ended"]}
        out.append({"id": p["id"], "rid": p["rid"], "team": p["team"], "off": k["their_off"], "delay": delay, "rung": _rung(delay), "call": RUNGS[_rung(delay)], "stand": st["stand"], "stand_off": tr["stand"][0], "their": p["their"],
                    "their_len": k["their_end"] - k["their_off"], "their_in": in_(p["beside"].get("their_flag"), k["their_end"]), "our_in": in_(k.get("our_how"), k.get("our_end")),
                    "eta": k["their_eta_s"], "told": tr["told_after"], "from_cap": bool(k["from_cap"]), "left": tr["left_s"], "tr": tr, "run_s": M[p["rid"]]["run_s"], "said": p["scenario"],
                    "after": {H: v["lead_change"] for H, v in af.items()}})
    return out, skipped


def _lead(c, a, b):
    """The change in flag lead (the engine's tally, R-408) from a to b seconds after their runner's set-off; None when the match is over by then."""
    tr = c["tr"]; i, j = tr["at"].index(a), tr["at"].index(b)
    return None if tr["lead"][i] is None or tr["lead"][j] is None else tr["lead"][j] - tr["lead"][i]


def _slope(rows, fx, fy):
    """The straight-line slope of fy on fx with a 90% range from drawing whole matches again; None under the floor."""
    import random
    R = [(c["rid"], fx(c), fy(c)) for c in rows if fx(c) is not None and fy(c) is not None]
    if len(R) < MIN_PLAYS or len({r for r, _, _ in R}) < MIN_MATCHES: return None
    fit = lambda Q: float(np.polyfit([x for _, x, _ in Q], [y for _, _, y in Q], 1)[0])
    by = collections.defaultdict(list)
    for r in R: by[r[0]].append(r)
    ids, rnd, dr = sorted(by), random.Random(7), []
    for _ in range(DRAWS):
        Q = [r for k in (rnd.choice(ids) for _ in ids) for r in by[k]]
        if len({x for _, x, _ in Q}) > 1: dr.append(fit(Q))
    dr.sort()
    return fit(R), dr[int(0.05 * len(dr))], dr[int(0.95 * len(dr)) - 1], len(R)


def ladder(path, out_json=None):
    """Do the run, stay and timing readings go with flag advantage (his ask, 2026-11-19)? A check of the readings,
    before anything more is built on them: no prices, no similar cases, no advice. Flags are the interim result.
    Two measures of it are kept apart: the engine's own flag tally (R-408), which counts a flag on its way and so
    rises with a runner sent by its own making, and the events the replay records (who capped and when, how long a
    flag holds the stand, the boosts that land), which owe nothing to the tally."""
    D, M = load(path); pr = print
    C, skipped = ladder_cases(D, M)
    res = {"cases": len(C), "skipped": dict(skipped)}
    pr(f"The timing ladder: do the run, stay and timing readings go with flag advantage? {len(C)} runs of theirs that we had to answer, in {len({c['rid'] for c in C})} matches" + "".join(f"; set aside, {k}: {v}" for k, v in skipped.items()))
    pr("Counted from one second, their runner's set-off (the second he turned for home, R-498). A check of the readings: no prices, no advice, no verdict.")
    med = lambda v: float(np.median(v)) if len(v) else float("nan")
    share = lambda v: 100 * float(np.mean(v)) if len(v) else float("nan")
    mean = lambda v: float(np.mean(v)) if len(v) else float("nan")
    word = lambda g: "too few" if not g else "HOLDS" if g[1] > 0 else "AGAINST" if g[2] < 0 else "not clear"

    # A. the clocks, and the stand
    n = len(C); cut = ((0, 5, "under 5 s"), (5, 10, "5 to 9 s"), (10, 20, "10 to 19 s"), (20, 30, "20 to 29 s"), (30, 10 ** 6, "30 s or more"))
    main = [c for c in C if not c["from_cap"]]; cap_ = [c for c in C if c["from_cap"]]; hall_ = [c for c in main if c["told"] >= 5]
    pr("\nA. The clocks. The reads of an answer, the windows and the position a case is matched on are counted from one second (R-546):")
    pr(f"   their runner's set-off in {len(main)} cases; our own cap in {len(cap_)}, where our runner was already out when theirs set off (another decision: run again, or not; B2),")
    pr(f"   a middle {med([c['told'] for c in cap_]):.0f} s after their set-off. The page tells a run by the hall's rule (R-461), later than its runner turned for home by 5 s or more in {len(hall_)} (middle {med([c['told'] for c in hall_]):.0f} s).")
    res["clocks"] = {"from their set-off": len(main), "from our own cap": len(cap_), "told by the hall's rule 5 s or more after the set-off": len(hall_)}
    both = [(c["after"]["90"], _lead(c, 0, 90)) for c in main if c["after"].get("90") is not None and _lead(c, 0, 90) is not None]
    off_ = sum(abs(a - b) >= 0.05 for a, b in both)
    pr(f"   Check, the windows on that clock: the 90 s window of the plays and the raw record from the set-off differ in {off_} of {len(both)} cases" + ("" if not off_ else "   (CHECK: they should be one reading)"))
    # the stand at the clock's second against the stand 3 s on, from the caps themselves
    at_ = lambda c: c["told"] if c["from_cap"] else 0
    now_ = lambda c: "own" if _held(c["tr"], at_(c) + 3, at_(c) + 4) else "enemy"
    ok_ = [c for c in C if at_(c) >= 0 and c["left"] > at_(c) + 5]
    wrong = [c for c in ok_ if c["stand"] == "enemy" and now_(c) == "own"]; wrong2 = [c for c in ok_ if c["stand"] == "own" and now_(c) == "enemy"]
    filed = sum(c["stand"] == "enemy" for c in C)
    pr(f"   Check, the stand: the engine says they hold the stand and 3 s on we hold it in {len(wrong)} of the {filed} cases filed under \"they hold the stand\" ({sum(c['from_cap'] for c in wrong)} at our own cap); the other way round in {len(wrong2)}.")
    soon = [c for c in main if c["stand"] == "own" and any(u <= 15 and h == "theirs" for u, h in c["tr"]["caps"])]
    pr(f"   Open: in {len(soon)} cases filed under \"we hold the stand\" their flag before goes in within 15 s of their runner turning for home (he sets off as it caps).")
    res["clocks"].update({"90 s window differs from the raw record": off_, "filed under they hold the stand": filed, "read as theirs, ours 3 s on": len(wrong), "of them at our own cap": sum(c["from_cap"] for c in wrong),
                          "read as ours, theirs 3 s on": len(wrong2), "we hold the stand, their flag before in within 15 s": len(soon)})

    # B. the ladder
    pr(f"\nB. The ladder: by how long after their runner ours set off ({len(main)} cases; the {len(cap_)} where our runner was already out are in B2).")
    pr("   If the readings are right, each rung down should be worse in flags than the one above it.")
    pr("   tally = change in the engine's flag lead from their set-off (R-408; it counts a flag on its way). From the replay's own events: their flag holds = seconds of the next 180")
    pr("   in which this flag of theirs holds the stand (its cap to our next cap; 0 if it never got in); stand = seconds of the next 180 in which we hold the stand; boost = lands within 300 s.")
    res["ladder"] = {}
    def table(rows, T):
        pr(f"     {'our runner':27} {'cases':>5}  {'their flag in':>13}  {'ours in':>9}  {'tally +60':>9} {'+90':>6} {'+180':>6}  {'their flag holds':>16}  {'stand':>6}  {'their boost':>11}  {'own boost':>9}")
        for i, name in enumerate(RUNGS):
            R = [c for c in rows if c["rung"] == i]
            if not R: continue
            full = [c for c in R if c["left"] >= 180]; long_ = [c for c in R if c["left"] >= 300]
            ld = {H: [x for x in (_lead(c, 0, H) for c in R) if x is not None] for H in (60, 90, 180)}
            row = {"cases": len(R), "their flag in": share([c["their_in"] is not None for c in R]), "their flag in, s": med([c["their_in"] for c in R if c["their_in"] is not None]),
                   "our flag in": share([c["our_in"] is not None for c in R]), "our flag in, s": med([c["our_in"] for c in R if c["our_in"] is not None]),
                   "tally": {H: mean(v) for H, v in ld.items()}, "their flag holds, s": mean([_this_flag(c) for c in full]), "stand_s": mean([_held(c["tr"], 0, 180) for c in full]),
                   "their boost": share([any(h == "theirs" for _, h in c["tr"]["boosts"]) for c in long_]), "own boost": share([any(h == "own" for _, h in c["tr"]["boosts"]) for c in long_])}
            T[name] = row
            pr(f"     {name:27} {len(R):5}  {row['their flag in']:5.0f}% {row['their flag in, s']:4.0f} s  {row['our flag in']:3.0f}% {row['our flag in, s']:3.0f} s  {row['tally'][60]:+9.2f} {row['tally'][90]:+6.2f} {row['tally'][180]:+6.2f}"
               f"  {row['their flag holds, s']:14.0f} s  {row['stand_s']:4.0f} s  {row['their boost']:10.0f}%  {row['own boost']:8.0f}%" + ("   (under the floor)" if len(R) < MIN_PLAYS else ""))
        pr("     each rung against the next one down (+ = the sooner runner is better off, as it should be):")
        T["steps"] = {}
        full = [c for c in rows if c["left"] >= 180]
        for a, b, wa, wb in [((RUNGS[i],), (RUNGS[i + 1],), RUNGS[i], RUNGS[i + 1]) for i in range(1, len(RUNGS) - 1)] + [(RUNGS[1:3], RUNGS[4:], "within 30 s", "later than 45 s, or never")]:
            g1 = _two(rows, lambda c: _lead(c, 0, 90), a, b); g2 = _two(full, _this_flag, b, a)
            T["steps"][f"{wa} against {wb}"] = {"tally 90 s": g1, "their flag holds, s fewer": g2}
            pr(f"       {wa:22} against {wb:26}: tally 90 s on {_fmt(g1, True):24} {word(g1):9}; their flag holds {_fmt(g2):22} s fewer {word(g2)}")
    for stand, words in (("own", "We hold the stand"), ("enemy", "They hold the stand")):
        for label, rows in ((f"{words}: every case", [c for c in main if c["stand"] == stand]), (f"{words}: where their flag got in", [c for c in main if c["stand"] == stand and c["their_in"] is not None])):
            pr(f"\n   {label} ({len(rows)})")
            table(rows, res["ladder"].setdefault(label, {}))
    # B2. our runner already out: the decision is ours from our cap, so its clock is our cap
    pr(f"\n   B2. Our runner already out when theirs set off ({len(cap_)}): from our cap, with their flag still on its way, how soon our next runner set off. Counted from our cap (the windows of the plays).")
    pr(f"     {'our next runner':27} {'cases':>5}  {'their flag in':>13}  {'tally +60':>9} {'+90':>6} {'+180':>6}")
    res["from our cap"] = {}
    for i, name in enumerate(("before our cap", "within 15 s of our cap", "15 to 30 s after", "30 to 45 s after", "45 to 90 s after", "later than 90 s, or never")):
        R = [c for c in cap_ if _rung(None if c["delay"] is None else c["delay"] - c["told"]) == i]
        if not R: continue
        t_ = {H: mean([c["after"][H] for c in R if c["after"].get(H) is not None]) for H in HORIZONS}
        res["from our cap"][name] = {"cases": len(R), "their flag in": share([c["their_in"] is not None for c in R]), "tally": t_}
        pr(f"     {name:27} {len(R):5}  {share([c['their_in'] is not None for c in R]):12.0f}%  {t_['60']:+9.2f} {t_['90']:+6.2f} {t_['180']:+6.2f}" + ("   (under the floor)" if len(R) < MIN_PLAYS else ""))

    # C. the clocks against the caps
    pr("\nC. The clocks against the caps. Where their flag got in and our next flag got in (the answers within 120 s):")
    res["caps"] = {}
    for stand, words in (("own", "we hold the stand"), ("enemy", "they hold the stand")):
        R = [c for c in main if c["stand"] == stand and c["their_in"] is not None and c["our_in"] is not None and c["delay"] is not None and 0 <= c["delay"] <= 120]
        sl = _slope(R, lambda c: c["delay"], lambda c: c["our_in"])
        res["caps"][words] = {"cases": len(R), "our cap from their set-off, s per s of delay": sl}
        pr(f"   {words} ({len(R)}): each second later our runner sets off, our flag goes in {sl[0]:.2f} s later ({sl[1]:.2f} to {sl[2]:.2f}); 1.00 is a set-off that reads right" if sl else f"   {words}: too few")
        for i in range(1, 5):
            Q = [c for c in R if c["rung"] == i]
            if Q: pr(f"     {RUNGS[i]:22} {len(Q):4}: their flag in {med([c['their_in'] for c in Q]):3.0f} s after their set-off, ours {med([c['our_in'] for c in Q]):3.0f} s; ours after theirs by {med([c['our_in'] - c['their_in'] for c in Q]):+4.0f} s (middle); our run took {med([c['our_in'] - c['delay'] for c in Q]):3.0f} s")
    E = [(c["their_in"], c["eta"]) for c in main if c["their_in"] is not None and c["eta"] and c["their"] == "single run" and c["stand"] == "own"]
    if E:
        err = [a - b for a, b in E]
        pr(f"   How long their flag should take, as the engine foretells it at their runner's set-off, against how long it took (single runs that got in, we hold the stand, {len(E)}): foretold {med([b for _, b in E]):.0f} s, took {med([a for a, _ in E]):.0f} s (middle);")
        pr(f"   took less foretold: middle {med(err):+.0f} s; a quarter of them {float(np.percentile(err, 25)):+.0f} s or under, a quarter {float(np.percentile(err, 75)):+.0f} s or over; within 10 s in {share([abs(x) <= 10 for x in err]):.0f}%.")
        res["caps"]["their flag: took less foretold, s"] = [float(np.percentile(err, q)) for q in (25, 50, 75)]; res["caps"]["foretold within 10 s"] = share([abs(x) <= 10 for x in err])

    # D. the grid: the reads against the windows
    pr("\nD. The grid: each read against each window. At a read their run is still under way and we had sent nobody by the read before; a runner sent by now, less none yet (+ = the runner is ahead).")
    pr("   `could be in`: the share of the runners sent whose flag had time to reach the stand inside the window (the hall's full run from the stand). Where it is low the cell is arithmetic, not play.")
    res["grid"] = {}
    def grid(pop, key):
        for stand, words in (("own", "We hold the stand"), ("enemy", "They hold the stand")):
            for anchor in ("their set-off", "the read"):
                pr(f"   {words}; windows counted from {anchor}:")
                for n_, R in enumerate(LADDER_READS):
                    prev = LADDER_READS[n_ - 1] if n_ else None
                    rows = [dict(c, call=SENT if (c["delay"] is not None and c["delay"] <= R) else NONE) for c in pop if c["stand"] == stand and c["their_len"] > R and not (prev is not None and c["delay"] is not None and c["delay"] <= prev)]
                    ns, nn = sum(c["call"] == SENT for c in rows), sum(c["call"] == NONE for c in rows)
                    line = f"     read at {R} s ({ns} sent, {nn} not):"
                    for H in (60, 90, 180):
                        a, b = (0, H) if anchor == "their set-off" else (R, R + H)
                        g = _two(rows, lambda c: _lead(c, a, b), (SENT,), (NONE,)); gs = _two([c for c in rows if c["left"] >= 180], _this_flag, (NONE,), (SENT,)) if anchor == "their set-off" and H == 180 else None
                        can = share([c["delay"] + BACK_AND_RUN * c["run_s"] <= b for c in rows if c["call"] == SENT]) if ns else float("nan")
                        res["grid"][f"{key}{words}; from {anchor}; read {R}; window {H}"] = {"sent": ns, "not": nn, "tally": g, "their flag holds, s fewer": gs, "could be in %": can}
                        line += f"  | {H:>3} s: tally {_fmt(g, True)} {word(g)}, could be in {can:.0f}%" + (f", their flag holds {_fmt(gs)} s fewer" if gs else "")
                    pr(line)
    grid(main, "")

    # E. is the tally flag advantage? The tally at their set-off against who gets the next morale boost
    pr("\nE. Is the tally flag advantage? The engine's flag lead at their runner's set-off (every case), against whose morale boost lands next, inside 300 s:")
    res["tally"] = {}
    L = [c for c in C if c["left"] >= 300]
    for lo, hi, name in LEAD_BANDS:
        R = [c for c in L if lo <= c["tr"]["lead"][0] < hi]
        if not R: continue
        fb = [min(c["tr"]["boosts"])[1] if c["tr"]["boosts"] else None for c in R]
        row = res["tally"][name] = {"cases": len(R), "own next": share([x == "own" for x in fb]), "theirs next": share([x == "theirs" for x in fb]), "none": share([x is None for x in fb])}
        pr(f"     {name:26} {len(R):5}: ours {row['own next']:3.0f}%, theirs {row['theirs next']:3.0f}%, none {row['none']:3.0f}%")
    sl = _slope(L, lambda c: c["tr"]["lead"][0], lambda c: sum(1 if h == "own" else -1 for _, h in c["tr"]["boosts"]))
    if sl: pr(f"     a flag of lead is worth {sl[0]:+.2f} boosts (ours less theirs) in the next 300 s ({sl[1]:+.2f} to {sl[2]:+.2f})" + ("   HOLDS" if sl[1] > 0 else "   AGAINST" if sl[2] < 0 else "   NOT CLEAR"))
    res["tally"]["boosts per flag of lead"] = sl

    # F. moments to look at
    def show(c, why=""):
        m = M[c["rid"]]; t = lambda s_: "none" if s_ is None else cl(c["off"] + s_)
        ld = _lead(c, 0, 90)
        pr(f"     {' v '.join(m['teams'])}, {m['map']}, {m['date']}, {int(m['length_s'] or 0) // 60} min: {c['said']}. Their runner sets off {cl(c['off'])}, ours {t(c['delay'])}; their flag in {t(c['their_in'])}, ours {t(c['our_in'])}; "
           f"tally 90 s on {'not read' if ld is None else format(ld, '+.2f')}; their flag holds the stand {_this_flag(c)} of the next 180 s. {why}https://gvg.report/report/{c['rid']}#map")
    pr("\nF. Moments to look at (go to the second their runner sets off)")
    own = [c for c in main if c["stand"] == "own" and c["their_in"] is not None and c["left"] >= 180 and _lead(c, 0, 90) is not None and c["their"] == "single run" and c["told"] < 5]
    pr("   The ladder as it should read. A runner within 15 s, both flags in:")
    for c in sorted([c for c in own if c["rung"] == 1 and c["our_in"] is not None and c["our_in"] > c["their_in"] and _this_flag(c) <= 15 and c["their_in"] >= 40], key=lambda c: (abs(c["delay"] - 8), c["rid"]))[:2]: show(c)
    pr("   ... and no runner for 90 s or at all, their flag in:")
    for c in sorted([c for c in own if c["rung"] == 5 and _this_flag(c) >= 100], key=lambda c: (abs(c["their_in"] - 55), c["rid"]))[:2]: show(c)
    pr("   To check the set-off itself. A runner read as setting off within 15 s whose flag took longest to get in (is his set-off read too early?):")
    for c in sorted([c for c in own if c["rung"] == 1 and c["our_in"] is not None and c["their_in"] >= 40], key=lambda c: (-(c["our_in"] - c["delay"]), c["rid"]))[:3]: show(c, f"Our run took {c['our_in'] - c['delay']} s. ")
    pr("   The two clocks furthest apart by the hall's rule (the run told long after its runner turned for home):")
    for c in sorted(hall_, key=lambda c: (-c["told"], c["rid"]))[:3]: show(c, f"Told as a run {c['told']} s after he turned for home. ")
    pr("   The other decision (R-546): our runner already out when theirs set off; from our cap, run again or not:")
    for c in sorted([c for c in cap_ if c["their_len"] > c["told"] + 15 and 20 <= c["told"] <= 40 and c["their_in"] is not None], key=lambda c: c["rid"])[:3]: show(c, f"Our flag before went in at {cl(c['off'] + c['told'])}, {c['told']} s after their runner set off. ")
    if out_json: json.dump(res, open(out_json, "w"), ensure_ascii=False, indent=1, default=float)
    return res


# ---- the numbers family (family 3; R-550 to R-552), stage 1: the readings, and a first table as it fell
NUM_SOURCES = ("kills", "runner away", "on the way")       # R-550: the main fight while a split is out is left for the split family
NUM_READ, NUM_LATER = 20, 60                               # the call is read where each main team stands 20 s after the numbers are told, and told again at 60 s (his, R-556; jobs.NUMBERS_TRACK_S)
UP_CALLS = ("stay and kill", "push into their base for NPCs", "push their flagger", "run a flag for a backup", "fall back and reset")
DOWN_CALLS = ("stay and fight", "fall to footmen", "retreat to the pit", "trade with a split")


def _num_call(p, read=NUM_READ):
    """The call of a team up or down on numbers, in his options (R-551), read `read` s in and not from the whole situation: where its main team stands then
    against where it stood (a step on its ladder: own pit 4, own base 3, own door 2, own footmen 1, the stand 0, their footmen -1, their door -2 ... their pit
    -4), and whether a runner of its own has gone. Pushing their flagger and trading with a split are still read from the whole play (Moments' call): few."""
    i = p["track"]["at"].index(read); s0, s1 = p["track"]["steps"][0][0], p["track"]["steps"][i][0]
    if s0 is None or s1 is None: return None
    if p["numbers_side"] == "up":
        if p["call"] == "push their flagger": return UP_CALLS[2]
        if p["track"]["runner_out"][i]: return UP_CALLS[3]
        if s1 <= -2 and s1 < s0: return UP_CALLS[1]
        if s1 > s0: return UP_CALLS[4]
        return UP_CALLS[0]
    if p["call"] == "split": return DOWN_CALLS[3]
    if s1 > s0 and s1 >= 3: return DOWN_CALLS[2]
    if s1 > s0: return DOWN_CALLS[1]
    return DOWN_CALLS[0]


def numbers_cases(D, M, B):
    """One case a clear numbers situation of the kinds in scope, from each side: its early call, its clock, the hard results on the fixed record and their
    price, from prices that never saw its match (as for a flag play)."""
    out, skipped = [], collections.Counter()
    for p in D["plays"]:
        if p["play"] != "numbers": continue
        if p.get("clear") is False: skipped["no clear decision (the numbers never held, or a player counted twice)"] += 1; continue
        if p["source"] not in NUM_SOURCES: skipped[f"from {p['source']}: left for the split family, or the wipe's own job"] += 1; continue
        if p["side"] == "after a wipe": skipped["kills at their base, the wipe's own job"] += 1; continue
        if "state" not in p: raise ValueError(f"numbers play {p['id']} carries no position: run moments.py all again on this engine (R-460)")
        m, st, af = M[p["rid"]], p["state"], p["after"]
        if not m["winner"]: skipped["no winner recorded"] += 1; continue
        gap = m["gap"][p["team"]]
        ends = {H: None if af[H]["ended"] else position(st, af[H], gap, True) for H in HORIZONS}
        if st["flag_lead"] is None or af["90"]["lead"][0] is None or any(ends[H] is None and not af[H]["ended"] for H in ends): skipped["flag lead not read"] += 1; continue
        call = _num_call(p)
        if call is None: skipped[f"no main team alive {NUM_READ} s in"] += 1; continue
        beta, won = B[m["fold"]], float(m["winner"] == p["team"])
        p0, v, pre, _ = priced(beta, p["rid"], p["team"], gap, won, st, af, p.get("before"), HORIZONS, ends)
        stp = p["track"]["steps"][0]; mor = af["90"]["morale"]
        n = [int(x) for x in p["numbers"].split("v")]; k = p["clock"]; told = p["t0"]
        res = [r for r in k["hard_res"] if r[1] == ("own" if p["numbers_side"] == "down" else "theirs")]      # a res on the side that is down
        # what a like spot is matched on (as for a flag play, with what a numbers situation adds): the flag lead, the boost clock, each side's players in the fight
        # and its morale, the strength gap, the base res, the chance of winning, where each main team stands, and each side's dead. `more` is unused here
        x = [st["flag_lead"], st["boost_in"], n[0], n[1], mor[0][0], mor[1][0], gap, k["res_in"], 100 * p0, stp[0], stp[1], k["dead"][0], k["dead"][1],
             _e_mean(D, p["rid"], p["id"], "own"), _e_mean(D, p["rid"], p["id"], "their")]      # R-689: both teams' monks at the main fight (R-688)
        out.append({"id": p["id"], "rid": p["rid"], "team": p["team"], "t": told, "side": p["numbers_side"], "source": p["source"], "call": call, "by": abs(n[0] - n[1]), "numbers": p["numbers"],
                    "x": x, "more": None, "fold": m["fold"], "won": won, "held": False, "kind": "numbers", "later": _num_call(p, NUM_LATER), "their_step": stp[1], "dead": k["dead"], "res_all": k["hard_res"],
                    "scenario": f"{'Up' if p['numbers_side'] == 'up' else 'Down'} on numbers from " + ("kills" if p["source"] == "kills" else "a runner away or players on the way"),
                    "lasted": k["end"] - told, "res_in": k["res_in"], "res_first": res[0][0] if res else None, "p0": p0, "pre": pre, "step": p["track"]["steps"][0][0],
                    "v": v,
                    "hard": {H: {"deaths": af[H]["deaths"], "npcs": af[H]["npcs"], "lead_change": af[H]["lead_change"]} for H in HORIZONS}})
    return out, skipped


def _num_range(C, f, g, n=400):
    """A difference between two groups of cases with its 90% range over whole matches (f picks the first group, g the second; the value is c['_y'])."""
    by = collections.defaultdict(lambda: [[], []])
    for c in C:
        if f(c): by[c["rid"]][0].append(c["_y"])
        elif g(c): by[c["rid"]][1].append(c["_y"])
    rids = sorted(by); rng = np.random.default_rng(7)
    def diff(R):
        a = [y for r in R for y in by[r][0]]; b = [y for r in R for y in by[r][1]]
        return (np.mean(a) - np.mean(b)) if a and b else None
    d0 = diff(rids)
    # The draws (the faster runs, R-902: the execution report alone asks for some 12,000 of these ranges, 27 minutes of a full run as it was written,
    # `diff` on a list built match by match for each of the n draws). The same matches are drawn (`choice` of a count draws what `choice` of that many
    # names draws) and each group's values are taken in the same order from one array by position, so every mean is of the same numbers in the same
    # order as `diff`'s and the range is the same to the last digit: `tools/golden/num_range_check.py` holds the two against each other.
    N = len(rids)
    def flat(i):
        v = [y for r in rids for y in by[r][i]]; ln = np.array([len(by[r][i]) for r in rids], dtype=np.int64)
        return np.asarray(v) if v else np.zeros(0), ln, np.cumsum(ln) - ln
    (va, la, sa), (vb, lb, sb) = flat(0), flat(1)
    def take(v, ln, st, R):
        L = ln[R]; c = L.cumsum(); tot = int(c[-1]) if len(c) else 0
        if not tot: return None
        return v[(st[R] - (c - L)).repeat(L) + np.arange(tot)]
    bs = []
    for _ in range(n):
        R = rng.choice(N, N)
        a, b = take(va, la, sa, R), take(vb, lb, sb, R)
        if a is not None and b is not None: bs.append(np.mean(a) - np.mean(b))
    lo, hi = (np.percentile(bs, 5), np.percentile(bs, 95)) if bs else (None, None)
    return d0, lo, hi, sum(len(by[r][0]) for r in rids), sum(len(by[r][1]) for r in rids)


def numbers(path, out_json=None):
    """Stage 1 of the numbers family: do the readings go with what any player knows (a larger and a longer advantage kills more, the base res ends an advantage
    from kills, a res in the fight ends it at once: R-552), and a first table of what followed each early call, as it fell. A report: it advises nothing."""
    D, M = load(path); B, P = prices(D, M)
    C, skipped = numbers_cases(D, M, B)
    lines, res = [], {"cases": len(C), "skipped": dict(skipped), "counts": {}, "checks": {}, "as_it_fell": {}}
    pr = lambda x="": (lines.append(x), print(x))
    kill = lambda c, H="90": c["hard"][H]["deaths"][1] > c["hard"][H]["deaths"][0]
    pr(f"The numbers advantage (R-550 to R-552), stage 1, on {len(M)} matches: {len(C)} situations read from one side each" + "".join(f"; set aside, {k}: {v}" for k, v in skipped.most_common()))
    pr("\nA. How many, by cause and side (a situation is told once for the team up and once for the team down)")
    for src in NUM_SOURCES:
        for sd in ("up", "down"):
            X = [c for c in C if c["source"] == src and c["side"] == sd]; res["counts"][f"{src}, {sd}"] = [len(X), len({c['rid'] for c in X})]
            pr(f"   from {src:12} team {sd:5} {len(X):5} in {len({c['rid'] for c in X}):3} matches; lasted (middle) {np.median([c['lasted'] for c in X]) if X else 0:3.0f} s")
    K = [c for c in C if c["source"] == "kills" and c["side"] == "up"]
    pr(f"\nB. The readings, on numbers from kills, the team up ({len(K)}). A kill = more of theirs die than of ours in the 90 s after the numbers are told.")
    def check(name, f, g, expect, y, fa, ga, unit="%"):
        for c in K: c["_y"] = y(c)
        d, lo, hi, na, nb = _num_range(K, f, g)
        if d is None: pr(f"   {name}: too few"); return
        sc = 100 if unit == "%" else 1
        word = "HOLDS" if (lo > 0 if expect > 0 else hi < 0) else "AGAINST" if (hi < 0 if expect > 0 else lo > 0) else "not clear"
        pr(f"   {name}: {fa} {sc * np.mean([c['_y'] for c in K if f(c)]):.0f}{unit} ({na}); {ga} {sc * np.mean([c['_y'] for c in K if g(c)]):.0f}{unit} ({nb}); difference {sc * d:+.0f}{unit} ({sc * lo:+.0f} to {sc * hi:+.0f})   {word}")
        res["checks"][name] = {"first": float(np.mean([c['_y'] for c in K if f(c)])), "second": float(np.mean([c['_y'] for c in K if g(c)])), "difference": float(d), "range": [float(lo), float(hi)], "n": [na, nb], "reads": word}
    check("B1 up by two or more kills more often than up by one", lambda c: c["by"] >= 2, lambda c: c["by"] == 1, +1, kill, "up by two or more", "up by one")
    check("B2 the base res far off kills more often than the base res near", lambda c: c["res_in"] >= 60, lambda c: c["res_in"] < 30, +1, kill, "base res 60 s or more away", "under 30 s away")
    check("B3 the base res far off, the numbers last longer", lambda c: c["res_in"] >= 60, lambda c: c["res_in"] < 30, +1, lambda c: c["lasted"], "base res 60 s or more away", "under 30 s away", unit=" s")
    # A res in their fight (R-552: "if a res gets off, a numbers advantage from kills is pretty much over"). It is not set against the cases with no res: a res
    # comes where players are dying, so those fights show more kills, not fewer (2026-11-20: 79% against 63%, a comparison that marks the fight). What is read is
    # what the numbers did after it, by how far up the team was: with a team up by one a res should level the fight at once
    res["ended"] = {}
    for lab, f in (("up by one", lambda c: c["by"] == 1), ("up by two or more", lambda c: c["by"] >= 2)):
        G = [c for c in K if f(c)]; R_ = [c for c in G if c["res_first"] is not None and c["res_first"] <= c["lasted"] + 5]; aft = [c["lasted"] - c["res_first"] for c in R_]
        at_res = [c for c in G if abs(c["lasted"] - c["res_in"]) <= 12]
        o = res["ended"][lab] = {"situations": len(G), "a res in their fight while the numbers stood": len(R_), "then over within 6 s": float(np.mean([x <= 6 for x in aft])) if aft else None,
                                 "then still up 30 s on": float(np.mean([x >= 30 for x in aft])) if aft else None, "seconds more (middle)": float(np.median(aft)) if aft else None, "ended within 12 s of the base res": len(at_res)}
        pr(f"   B4 a res in their fight, team {lab} ({len(G)}): one came while the numbers stood in {len(R_)} ({100 * len(R_) / max(len(G), 1):.0f}%); the numbers were then over within 6 s in {100 * (o['then over within 6 s'] or 0):.0f}% "
           f"and still told 30 s on in {100 * (o['then still up 30 s on'] or 0):.0f}% (a middle {o['seconds more (middle)'] or 0:.0f} s more); ended within 12 s of the base res: {len(at_res)} ({100 * len(at_res) / max(len(G), 1):.0f}%)")
    pr("      Open: a numbers situation is told once through a level spell shorter than 10 s, so a res that levels the fight and a new kill seconds later are one situation today; by R-552 the res ended it.")
    pr(f"\nC. As it fell: what followed each call, read {NUM_READ} s in, 90 and 180 s on (a description set against no like spot; who makes a call follows the spot)")
    pr("   started at = own chance of winning when the numbers are told; 60 s before = what the minute before had done to it, in win points.")
    head = f"     {'':32} {'cases':>5}  {'started at':>10}  {'60 s before':>11}  {'they lose one':>13}  {'we lose one':>11}  {'net kills':>9}  {'net NPCs':>8}  {'flags':>6}  {'win pts 90':>10}  {'win pts 180':>11}"
    for name, f, calls in (("Up on numbers from kills", lambda c: c["side"] == "up" and c["source"] == "kills", UP_CALLS), ("Down on numbers from kills", lambda c: c["side"] == "down" and c["source"] == "kills", DOWN_CALLS),
                           ("Up on numbers, their runner away or their players on the way", lambda c: c["side"] == "up" and c["source"] != "kills", UP_CALLS),
                           ("Down on numbers, our runner away or our players on the way", lambda c: c["side"] == "down" and c["source"] != "kills", DOWN_CALLS)):
        X = [c for c in C if f(c)]; pr(f"\n   {name} ({len(X)})"); pr(head); o = res["as_it_fell"][name] = {}
        for call in calls:
            V = [c for c in X if c["call"] == call]
            if not V: continue
            h = [c["hard"]["90"] for c in V]; pre = [c["pre"] for c in V if c["pre"] is not None]
            row = {"cases": len(V), "matches": len({c["rid"] for c in V}), "started at": 100 * float(np.mean([c["p0"] for c in V])), "the 60 s before": float(np.mean(pre)) if pre else None,
                   "they lose one": 100 * float(np.mean([x["deaths"][1] > 0 for x in h])), "we lose one": 100 * float(np.mean([x["deaths"][0] > 0 for x in h])), "net kills": float(np.mean([x["deaths"][1] - x["deaths"][0] for x in h])),
                   "net NPCs": float(np.mean([x["npcs"][1] - x["npcs"][0] for x in h])), "flags": float(np.mean([x["lead_change"] for x in h if x["lead_change"] is not None])),
                   "win points 90": float(np.mean([c["v"]["90"] for c in V])), "win points 180": float(np.mean([c["v"]["180"] for c in V]))}
            o[call] = row
            pr(f"     {call:32} {len(V):5}  {row['started at']:9.0f}%  {('' if row['the 60 s before'] is None else format(row['the 60 s before'], '+.1f')):>11}  {row['they lose one']:12.0f}%  {row['we lose one']:10.0f}%  {row['net kills']:+9.2f}  "
               f"{row['net NPCs']:+8.2f}  {row['flags']:+6.2f}  {row['win points 90']:+10.1f}  {row['win points 180']:+11.1f}" + ("   (under the floor)" if len(V) < MIN_PLAYS or row["matches"] < MIN_MATCHES else ""))
    S = numbers_scenarios(C); K, _ = choose_k(S); res["K"] = K; res["advice_test"] = {}
    pr(f"\nD. Like spots, and the test on matches the advice never saw (the {K} nearest cases of each call, set level with the case read; the floor of {MIN_PLAYS} plays and {MIN_MATCHES} matches)")
    pr("   matched on: flag lead, seconds to the boost, each side's players in the fight, each side's morale, strength gap, seconds to the base res, chance of winning, where each main team stands, each side's dead")
    pr("   For each scenario: where the advice is clear, teams whose call 20 s in matched it against those whose call did not, in win points; and the same test on the 60 s before, which no call can change.")
    for name, s in S.items():
        o = res["advice_test"][name] = {}
        for H in HORIZONS:
            t = advice_test({name: s}, K, H); o[H] = {k: v for k, v in t.items()}
            adv = ", ".join(f"{a} {n_}" for a, n_ in sorted(t.get("advice", {}).items(), key=lambda q: -q[1]))
            if "v" not in t: pr(f"   {name}, {H} s on: {len(s.C)} cases, clear advice in {t['rows']}: too few to call [{adv}]"); continue
            pre = t.get("pre"); lv = "" if not pre else f"; in the 60 s before {pre['effect']:+.1f} ({pre['range'][0]:+.1f} to {pre['range'][1]:+.1f})" + ("" if pre["verdict"] == "no clear difference" else " NOT LEVEL")
            pr(f"   {name}, {H} s on: {len(s.C)} cases, clear advice in {t['rows']} ({adv}), matched {t['matched']}: {t['v']['effect']:+.1f} ({t['v']['range'][0]:+.1f} to {t['v']['range'][1]:+.1f}) {t['v']['verdict']}; "
               f"in how the match ended {t['end']['effect']:+.1f} ({t['end']['range'][0]:+.1f} to {t['end']['range'][1]:+.1f}){lv}")
    if out_json: json.dump(res, open(out_json, "w"), indent=1, default=float)
    return res


def numbers_scenarios(C):
    """The numbers cases by scenario (the side and the cause), each laid out for finding the nearest."""
    by = collections.defaultdict(list)
    for c in C: by[c["scenario"]].append(c)
    return {k: Scenario(v) for k, v in sorted(by.items()) if len(v) >= MIN_PLAYS}


NUM_DID = {"stay and kill": "stays and fights where the fight is", "push into their base for NPCs": "has pushed into their base", "push their flagger": "pushes their flagger", "run a flag for a backup": "has sent a runner for a flag",
           "fall back and reset": "has fallen back", "stay and fight": "stays and fights", "fall to footmen": "has fallen back toward its footmen", "retreat to the pit": "has retreated into its base or pit", "trade with a split": "sends a split"}
def numbers_cards(path, which="f1", site=None):
    """The sentence for every numbers situation in scope in the games of a set (stage 4), as for the flags: the spot, the call 20 s in (and what the team is doing
    at 60 s), what followed, and what teams in like spots got from each call. A situation he graded Weak or No decision on the Decisions view is left out (the
    engine still reads too many short ones). `site`: written as the rows of Model > Game review > Numbers advice; a card's id is its play's id."""
    D, M = load(path); B, P = prices(D, M); C, _ = numbers_cases(D, M, B); S = numbers_scenarios(C); K, _ = choose_k(S)
    dv = json.load(open(os.path.join(REPO, "data", "model", "dev_set.json")))
    rids = [w["rid"] for w in sorted(dv["whole_game"], key=lambda w: w.get("part", 0)) if w.get("set") == which] or [r for r in M if r.startswith(which)]
    key = json.load(open(os.path.join(REPO, "data", "model", "review_key.json")))["rows"]
    low = {(r["rid"], r["window"][0]) for r in key if r.get("set") == "f1" and r.get("type") == "numbers" and r.get("grade") in ("weak", "none")}
    at = lambda sec: cl(sec); games, left = [], 0
    for rid in rids:
        m, cards_ = M[rid], []
        for name, s in S.items():
            for i, c in enumerate(s.C):
                if c["rid"] != rid: continue
                if any(r == rid and abs(w - c["t"]) <= 6 for r, w in low): left += 1; continue
                us = c["team"]; them = next(t for t in m["teams"] if t != us); x = c["x"]; h = c["hard"]["180"]
                place = lambda st_, own, foe: PLACE.get(int(st_), "elsewhere").format(own=own, foe=foe) if st_ is not None else "place not read"
                n = c["numbers"].split("v"); up = c["side"] == "up"
                why = "from kills" if c["source"] == "kills" else f"with {them if up else us}'s runner away" if c["source"] == "runner away" else f"with {them if up else us}'s players still on their way"
                head = f"{us} is {'up' if up else 'down'} on numbers in the main fight, {us} {n[0]} v {them} {n[1]}, {why}. Base res in {x[7]:.0f} s."
                flags_ = f"{us} ahead on flags by {x[0]:.1f}" if x[0] >= 0.35 else f"{them} ahead on flags by {-x[0]:.1f}" if x[0] <= -0.35 else "flags level"
                mo = lambda v: "no death penalty or boost" if v == 0 else f"{v:+.0f}"
                spot = (f"The spot: {us}'s main team {place(x[9], us, them)}, {them}'s {place(x[10], them, us)}; dead {us} {c['dead'][0]}, {them} {c['dead'][1]}; morale {us} {mo(x[4])}, {them} {mo(x[5])} "
                        f"({MORALE_NOTE}); {flags_}; {us}'s chance of winning {100 * c['p0']:.0f}%{_began_words(_began(B, m, rid, us, D))}.")
                answer = f"The call: 20 s in, {us} {NUM_DID[c['call']]}" + ("" if c["later"] in (None, c["call"]) else f"; 60 s in, it {NUM_DID[c['later']]}") + "."
                res_ = "; ".join(f"{(us if w == 'own' else them)}'s {role} is resurrected {sec} s in" for sec, w, role in c["res_all"][:3])
                followed = (f"What followed, 180 s on: deaths {us} {h['deaths'][0]}, {them} {h['deaths'][1]}; NPCs lost {us} {h['npcs'][0]}, {them} {h['npcs'][1]}; " + (f"{res_}; " if res_ else "") +
                            f"the numbers lasted {c['lasted']} s; {us}'s chance of winning {100 * c['p0']:.0f}% to {100 * c['p0'] + c['v']['180']:.0f}% ({c['v']['180']:+.1f}).")
                r = s.read(i, K, False, "180"); W = r["calls"]
                if len(W) < 2: similar, reading, verdict = "Similar spots: too few like cases to compare the calls.", False, "too few cases"
                elif r.get("unusual"): similar, reading, verdict = f"Similar spots: an unusual spot ({us} at {100 * c['p0']:.0f}% to win); the nearest cases all lie to one side of it, so no reading.", False, "an unusual spot, no reading"
                else:
                    parts = "; ".join(f"{a} {W[a]['worth']:+.1f} ({W[a]['plays']} cases)" for a in sorted(W, key=lambda a: -W[a]["worth"]))
                    if c["call"] in W and r.get("mine"):
                        d2, lo, hi = r["mine"]; vw = VERDICT_WORDS.get(r["verdict"], r["verdict"])
                        tail = (f"the data favours {c['call']} over {r['against']} by {d2:.1f} win points ({lo:+.1f} to {hi:+.1f})" if r["verdict"] == "right" else
                                f"the data favours {r['against']} over {c['call']} by {-d2:.1f} win points ({-hi:+.1f} to {-lo:+.1f})" if r["verdict"] == "wrong" else f"no clear difference between {c['call']} and {r['against']} ({abs(d2):.1f}, {lo:+.1f} to {hi:+.1f})")
                        similar, reading, verdict = f"Similar spots, 180 s on, from the same position: {parts}: {tail}. {us}'s call: {vw}.", True, vw
                    else: similar, reading, verdict = f"Similar spots, 180 s on, from the same position: {parts}. Too few like cases of {us}'s own call ({c['call']}) to judge it.", False, "too few cases of this call"
                cards_.append({"id": c["id"], "t": c["t"], "team": us, "side": c["side"], "head": head, "spot": spot, "answer": answer, "followed": followed, "similar": similar, "second": None, "reading": reading, "verdict": verdict})
        cards_.sort(key=lambda q: (q["t"], q["team"]))
        games.append({"rid": rid, "teams": m["teams"], "map": m["map"], "date": m["date"], "length_s": m.get("length_s"), "cards": cards_})
        print(f"\n=== {' v '.join(m['teams'])}, {m['map']}, {m['date']}: https://gvg.report/report/{rid}#map")
        for q in cards_: print(f"{at(q['t'])}  {q['head']}\n    {q['spot']}\n    {q['answer']}\n    {q['followed']}\n    {q['similar']}")
    first = [q for g in games for q in g["cards"]]
    print(f"\nAll {len(rids)} games: {len(first)} cards ({left} situations he graded Weak or No decision left out): " + "; ".join(f"{k} {v}" for k, v in collections.Counter(q["verdict"] for q in first).most_common()))
    if site:
        import subprocess, datetime
        _keep_marks(games, site, "numbers_card_marks.json")
        eng = subprocess.check_output(["git", "-C", REPO, "rev-parse", "--short", "HEAD"], text=True).strip()
        json.dump({"about": "The engine's sentence for every numbers advantage at the main fight (from kills, a runner away or players on their way; R-550) in the games of set " + which + " (tools/replay_analysis/cases.py numbers-cards, on the engine branch). "
                            "The first lines of a card are what happened; the similar-spots line is a reading, not advice. Shown on Model > Game review > Numbers advice; his marks are in numbers_card_marks.json. Ids, `changed` and `gone` as in flag_cards.json.",
                   "generated": datetime.date.today().isoformat(), "engine": eng, "set": which, "games": games}, open(site, "w"), ensure_ascii=False, indent=1, default=float)
    return games


# ---- the split family, stage 1 (R-558): the answer to a split
SPLIT_READS = (20, 40)                           # the seconds after a split is told at which the answer to it is read: the first answer, frozen at 20 s, and what it had become at 40 s (R-567, his: "Can we do 20s and 40s?"; 30 and 60 s were Claude's draft)
SPLIT_VARS = ("flag lead", "seconds to the boost", "seconds to the base res", "own morale", "their morale", "strength gap", "own chance of winning at that second", "own main team's place (steps toward own pit)",
              "their main team's place (steps toward their pit)", "own pit NPCs already lost", "own dead", "their dead", "players on the split", "monks on the split", "self-defence skills on the split",
              "the split's snares", "the split's speed", "the split's escapes", "the split's damage a second on archers", "the split's damage a second on knights",
              "the split's damage a second on the Bodyguard", "our team's monks' energy")      # R-566 and his agreement of 2026-11-21: the list put to him, with each side's dead and what the split can do as properties (R-539); its damage against the pit NPCs by rough class of bar (R-433, `npcpower.py`, `npc` on the split's properties), added 2026-11-23
SPLIT_SIZES = ("one player", "two players", "three players", "four or more")
SPLIT_ANSWERS = ("nobody coming", "a defender on his way", "one defender, a monk", "one defender, not a monk", "one defender", "two monks", "fewer than the split", "mirror", "add one", "two or more extra", "a collapse", "the whole team")


SPLIT_NONE = ("nobody coming", "a defender on his way")
SPLIT_FEWER = SPLIT_NONE + ("one defender", "two monks", "fewer than the split")      # fewer defenders on it than it has players, 20 s in
SPLIT_MATCHED = ("one defender, a monk", "one defender, not a monk", "mirror", "add one", "two or more extra", "a collapse", "the whole team")      # as many as the split or more


def _split_answer(s, read):
    """The answer a split has met `read` s after it is told, in his words (R-558; who defends, 2026-11: against one player a monk or a damage player; against
    three the mirror, two monks or the whole team): from how many of it stand on the enemy's ground at that second, how many defend it and how many of those
    are backline monks, and whether that second lies in a collapse or in the whole team's turn. None when the split is over by then or not yet on their ground."""
    v = s["numbers"][s["at"].index(read)]
    if v is None or v[0] == 0: return None, None
    k, n, mk = v[:3]
    kinds = {kd for a, b, _, _, kd in s["stretches"] if a <= read <= b}
    size = SPLIT_SIZES[min(k, 4) - 1]
    if "whole team" in kinds: return size, "the whole team"
    if n == 0:                                               # nobody on it yet: a defender who is there within 20 s more was on his way; else nobody was coming (R-569). Told by what the
        later = [w for h, w in zip(s["at"], s["numbers"]) if read < h <= read + 20]      # defending team did alone: a split that leaves of itself with nobody come is still "nobody coming"
        return size, "a defender on his way" if any(w and w[1] > 0 for w in later) else "nobody coming"
    if "collapse" in kinds and n > k: return size, "a collapse"
    if k == 1 and n == 1: return size, "one defender, a monk" if mk else "one defender, not a monk"
    if n < k: return size, "two monks" if (n == 2 and mk == 2) else "one defender" if n == 1 else "fewer than the split"
    return size, "mirror" if n == k else "add one" if n == k + 1 else "two or more extra"


def _two_groups_split(p):
    """A part of the team told as a split from the two-groups record (round 11, `Moments.two_group_plays`): it has no split record and no judged job yet, so no
    report of the split family reads it. It is set aside by this mark alone, and counted where the family says what it set aside; a split play without a record and without it still stops the run (R-460)."""
    return bool(p.get("two_groups"))


def split_cases(D, M, B):
    """One case a split, from the side of the team it is sent against: the answer it had met at each read, the split's own account (NPCs it took, deaths on it
    and among its defenders) and the hard results over the whole map on the fixed record with their price, from prices that never saw its match."""
    by, out, skipped = {}, [], collections.Counter()
    for p in D["plays"]:
        if p["play"] != "split" or p.get("change"): continue
        if _two_groups_split(p):
            if p["side"] == "attacker": skipped["a split told from the two-groups record, its answer not read yet"] += 1      # once a split: its attacker's row
            continue
        if "split" not in p: raise ValueError(f"split play {p['id']} carries no split record: run moments.py all again on this engine (R-460)")
        if "at_told" in p and p["side"].startswith("defender"): by.setdefault((p["rid"], p["split"]["id"]), p)
    seen = {(p["rid"], p["split"]["id"]) for p in D["plays"] if p["play"] == "split" and not p.get("change") and not _two_groups_split(p)}
    skipped["no row of the defending team in its first told stretch"] = len(seen) - len(by)
    for (rid, sid), p in sorted(by.items()):
        m, s, st, af = M[rid], p["split"], p["at_told"]["state"], p["at_told"]["after"]
        if p.get("group") == "push team": skipped["a push team and a defence team (R-487), no split"] += 1; continue
        if not m["winner"]: skipped["no winner recorded"] += 1; continue
        gap = m["gap"][p["team"]]
        ends = {H: None if af[H]["ended"] else position(st, af[H], gap, True) for H in HORIZONS}
        if st["flag_lead"] is None or af["90"]["lead"][0] is None or any(ends[H] is None and not af[H]["ended"] for H in ends): skipped["flag lead not read"] += 1; continue
        beta, won = B[m["fold"]], float(m["winner"] == p["team"])
        p0, v, pre, _ = priced(beta, rid, p["team"], gap, won, st, af, p["at_told"].get("before"), HORIZONS, ends)
        within = lambda L, h: sum(1 for x in L if 0 <= x <= h)
        i0 = s["at"].index(SPLIT_READS[0]); nm, pp, mor = s["numbers"][i0], s["props"][i0] or {}, af["90"]["morale"]
        size0, call0 = _split_answer(s, SPLIT_READS[0])
        # what a like spot is matched on (SPLIT_VARS), from the side of the team the split is sent against; a split not on their ground at the first read has no case among the like spots
        x = [st["flag_lead"], st["boost_in"], s["res_in"], mor[0][0], mor[1][0], gap, 100 * p0, s["steps"][1], s["steps"][0], st["npcs_lost"][0][0], s["dead"][1], s["dead"][0],
             nm[0] if nm else None, nm[3] if nm else None, pp.get("self_defence"), pp.get("snare"), pp.get("speed"), pp.get("escapes")] + [(pp.get("npc") or {}).get(k) for k in ("archer", "knight", "bodyguard")] \
            + [_e_mean(D, rid, p["id"], "team")]      # R-689: the answer to their split by our own team's monks only (R-688)
        out.append({"id": p["id"], "rid": rid, "team": p["team"], "t": s["told"], "sid": sid, "fold": m["fold"], "won": won, "p0": p0, "pre": pre, "x": x, "more": None, "held": False, "kind": "split",
                    "scenario": size0 and f"A split of {size0}", "call": call0, "home": s["home"], "runner_out": s["runner_out"], "own_split": s["own_split"], "pit_alive": s["pit_alive"], "lord": {h: sum(v_ for t_, v_ in s["lord_damage"] if 0 <= t_ <= h) for h in (90, 180)},
                    "by": {h: (lambda v_: None if v_ is None else [v_[0], v_[1]])(s["numbers"][s["at"].index(h)]) for h in s["at"]},
                    "read": {r: _split_answer(s, r) for r in SPLIT_READS}, "first_defender": None if s["first_defender"] is None else s["first_defender"] - s["told"],
                    "reached": None if s["reached"] is None else s["reached"] - s["told"], "lasted": s["end"] - s["told"], "res_in": s["res_in"], "size0": s["size"],
                    "pit": {h: sum(1 for t_, _, pit in s["npcs"] if pit and 0 <= t_ <= h) for h in (90, 180)}, "any_npc": {h: sum(1 for t_, _, _ in s["npcs"] if 0 <= t_ <= h) for h in (90, 180)},
                    "split_dies": {h: within(s["split_deaths"], h) for h in (90, 180)}, "defender_dies": {h: within(s["defender_deaths"], h) for h in (90, 180)},
                    "v": v,
                    "hard": {H: {"deaths": af[H]["deaths"], "npcs": af[H]["npcs"], "lead_change": af[H]["lead_change"]} for H in HORIZONS}})
    return out, skipped


def split_factor_list(s):
    """What the team a split is sent against can see when it has to answer, each as two or three plain groups (R-568, and the rest of what its like spots are matched on)."""
    x = lambda i: (lambda c: c["x"][i])
    return (
        ("The game clock", lambda c: "before 12:00" if c["t"] < 720 else "12:00 on"),
        ("The base res", lambda c: "within 40 s" if c["res_in"] < 40 else "40 to 80 s away" if c["res_in"] < 80 else "80 s or more away"),
        ("Our players already at home", lambda c: "none" if c["home"] == 0 else "one or two" if c["home"] <= 2 else "three or more"),
        ("A flag run of ours under way", lambda c: "yes" if c["runner_out"][1] else "no"),
        ("A split of our own out", lambda c: "yes" if c["own_split"] else "no"),
        ("Our pit NPCs left", lambda c: (lambda n_: "all of them" if c["x"][9] == 0 else "two or more, not all" if n_ >= 2 else "one or none")(sum(c["pit_alive"].values()))),
        ("Our pit archers", lambda c: "one or more left" if c["pit_alive"]["archer"] else "none left"),
        ("Our knights", lambda c: "one or more left" if c["pit_alive"]["knight"] else "none left"),
        ("Our dead", lambda c: "none" if c["x"][10] == 0 else "one or more"),
        ("Their dead", lambda c: "none" if c["x"][11] == 0 else "one or more"),
        ("Where our main team stands", lambda c: None if c["x"][7] is None else "on their side of the stand" if c["x"][7] < 0 else "at the stand" if c["x"][7] == 0 else "on our own side"),
        ("Flag lead", lambda c: "we are behind (half a flag or more)" if c["x"][0] <= -0.35 else "we are ahead (half a flag or more)" if c["x"][0] >= 0.35 else "level"),
        ("Strength", lambda c: "we are the stronger team" if c["x"][5] >= 100 else "we are the weaker team" if c["x"][5] <= -100 else "close"),
        ("A monk on the split", lambda c: None if c["x"][13] is None else "yes" if c["x"][13] > 0 else "no"),
        ("Self-defence on the split", lambda c: None if c["x"][14] is None else "none" if c["x"][14] == 0 else "some"))


def split_factors(S, pr):
    """Stage 3 of the answer to a split (R-568): what else changes the answer. For each thing the defending team can see, in each of its groups: what meeting
    the split with as many defenders as it has players, or more, 20 s in is worth against fewer (nobody, a defender still on his way, one against two, two
    against three), in win points 180 s on, set against the same position (one straight fit on the matching variables for that size of split, with the
    answer's worth let differ by group; ranges from drawing whole matches again). As `factors` for the flag: a reading of where to look. Many groups are
    read, so about one in ten will look clear by chance, and none of it is advice until it holds on unseen matches."""
    import random
    out = {}
    pr("\nF. What else changes the answer: what meeting the split with as many defenders as it has players, or more, is worth against fewer, 20 s in; 180 s on, at the same position, by what the defending team can see")
    pr("   + = matching it is ahead; - = fewer is ahead. MATTERS: the worth differs between the groups beyond a 1 in 100 chance; MAY MATTER: beyond 1 in 20. Read as where to look: about one row in ten is clear by chance.")
    for name, s in S.items():
        idx = np.array([i for i in range(len(s.C)) if s.call[i] in SPLIT_FEWER + SPLIT_MATCHED])
        isa = np.array([float(s.call[i] in SPLIT_MATCHED) for i in idx]); y = s.y["180"][idx]; Zs = s.Z[idx]; rid = s.rid[idx]
        by = collections.defaultdict(list)
        for n_, r in enumerate(rid): by[r].append(n_)
        ids = sorted(by)
        pr(f"\n   {name} ({len(idx)}: {int(isa.sum())} matched it or more, {int(len(isa) - isa.sum())} fewer)")
        o = out[name] = {}
        # the whole size first, with no groups: the plain worth of matching it, at the same position
        def est0(rows):
            A = np.column_stack([np.ones(len(rows)), Zs[rows], isa[rows]]); return float(np.linalg.lstsq(A, y[rows], rcond=None)[0][-1])
        rnd, dr0 = random.Random(7), []
        for _ in range(DRAWS):
            rows = np.array([n_ for k in (rnd.choice(ids) for _ in ids) for n_ in by[k]]); dr0.append(est0(rows))
        e0 = est0(np.arange(len(idx))); l0, h0 = np.percentile(dr0, 5), np.percentile(dr0, 95)
        o["all"] = {"worth": [e0, float(l0), float(h0)], "matched": int(isa.sum()), "fewer": int(len(isa) - isa.sum())}
        pr(f"     every case of this size: {e0:+5.1f} ({l0:+.1f} to {h0:+.1f})  " + ("matching it ahead" if l0 > 0 else "fewer ahead" if h0 < 0 else "not clear"))
        for label, f in split_factor_list(s):
            lev = [f(s.C[i]) for i in idx]
            names = [k for k, n in collections.Counter(x for x in lev if x is not None).most_common() if n >= MIN_PLAYS]
            names = [k for k in names if sum(1 for x, a in zip(lev, isa) if x == k and a) >= 10 and sum(1 for x, a in zip(lev, isa) if x == k and not a) >= 10]
            if len(names) < 2: continue
            G = np.array([[float(x == k) for k in names] for x in lev]); keep = G.sum(axis=1) > 0
            def est(rows):
                A = np.column_stack([np.ones(len(rows)), Zs[rows], G[rows][:, 1:], G[rows] * isa[rows][:, None]])
                return np.linalg.lstsq(A, y[rows], rcond=None)[0][-len(names):]
            base = np.flatnonzero(keep); e = est(base)
            rnd, dr = random.Random(7), []
            for _ in range(DRAWS):
                rows = np.array([n_ for k in (rnd.choice(ids) for _ in ids) for n_ in by[k] if keep[n_]])
                if len(rows) > Zs.shape[1] + 2 * len(names) + 5: dr.append(est(rows))
            dr = np.array(dr); lo_, hi_ = np.percentile(dr, 5, axis=0), np.percentile(dr, 95, axis=0)
            a_, b_ = int(np.argmax(e)), int(np.argmin(e)); gap = dr[:, a_] - dr[:, b_]
            matters = "matters" if float(np.percentile(gap, 1)) > 0 else "may matter" if float(np.percentile(gap, 5)) > 0 else None
            o[label] = {"matters": matters, "gap": [float(e[a_] - e[b_]), float(np.percentile(gap, 5)), float(np.percentile(gap, 95))],
                        "groups": {k: {"matched": int(((G[:, n_] == 1) & (isa == 1)).sum()), "fewer": int(((G[:, n_] == 1) & (isa == 0)).sum()), "worth": [float(e[n_]), float(lo_[n_]), float(hi_[n_])]} for n_, k in enumerate(names)}}
            pr(f"     {label}" + (f"   {matters.upper()}: {e[a_] - e[b_]:.1f} win points between its groups ({np.percentile(gap, 5):+.1f} to {np.percentile(gap, 95):+.1f})" if matters else "   (no clear difference between its groups)"))
            for n_, k in enumerate(names):
                g = o[label]["groups"][k]; w = "matching it ahead" if lo_[n_] > 0 else "fewer ahead" if hi_[n_] < 0 else "not clear"
                pr(f"       {k:40} {g['matched']:4} matched, {g['fewer']:3} fewer: {e[n_]:+5.1f} ({lo_[n_]:+.1f} to {hi_[n_]:+.1f})  {w}")
    return out


def splits(path, out_json=None):
    """The split family (R-558), the answer to a split. Stage 1: do the readings go with what any player knows, and a first table of what followed each
    answer, as it fell (a description: a row of that table is set against no like spot). Stage 2 (section E): each answer set against like spots, and the
    test on matches the advice never saw. A reading is no advice until that test shows a gain for its size of split."""
    D, M = load(path); B, P = prices(D, M)
    C, skipped = split_cases(D, M, B)
    lines, res = [], {"cases": len(C), "skipped": dict(skipped), "timing": {}, "checks": {}, "as_it_fell": {}}
    pr = lambda x="": (lines.append(x), print(x))
    q3 = lambda L: tuple(float(np.percentile(L, q)) for q in (25, 50, 75)) if L else (0, 0, 0)
    pr(f"The answer to a split (R-558), stage 1, on {len(M)} matches: {len(C)} splits in {len({c['rid'] for c in C})} matches, each read from the side of the team it is sent against"
       + "".join(f"; set aside, {k}: {v}" for k, v in skipped.most_common() if v))
    pr("\nA. The clock of a split, from the second it is told (R-562)")
    rd = [c["reached"] for c in C if c["reached"] is not None]; fd = [c["first_defender"] for c in C if c["first_defender"] is not None]
    res["timing"] = {"reaches their base, footmen or a defender (quartiles, s)": q3(rd), "first defender on it (quartiles, s)": q3(fd), "never defended": sum(1 for c in C if c["first_defender"] is None), "lasts (quartiles, s)": q3([c["lasted"] for c in C])}
    pr(f"   it can first do something (their footmen, base or pit, or a defender on it) {q3(rd)[1]:.0f} s after it is told (the middle half {q3(rd)[0]:.0f} to {q3(rd)[2]:.0f} s)")
    pr(f"   the first defender is on it {q3(fd)[1]:.0f} s after it is told (the middle half {q3(fd)[0]:.0f} to {q3(fd)[2]:.0f} s); no defender ever: {res['timing']['never defended']} ({100 * res['timing']['never defended'] / max(len(C), 1):.0f}%)")
    pr(f"   it lasts {q3([c['lasted'] for c in C])[1]:.0f} s (the middle half {q3([c['lasted'] for c in C])[0]:.0f} to {q3([c['lasted'] for c in C])[2]:.0f} s)")
    pr("   by the second after it is told: still on their ground, and of those with a defender on it")
    res["timing"]["by second"] = {}
    for h in sorted(C[0]["by"]) if C else ():
        on_ = [c for c in C if c["by"][h] and c["by"][h][0] > 0]; df = sum(1 for c in on_ if c["by"][h][1] > 0)
        res["timing"]["by second"][h] = {"on their ground": len(on_), "defended": df}
        pr(f"     {h:3} s: {len(on_):5} of {len(C)} on their ground ({100 * len(on_) / max(len(C), 1):.0f}%); a defender on it in {100 * df / max(len(on_), 1):.0f}% of those")
    for r in SPLIT_READS:
        X = [c for c in C if c["read"][r][0]]; n_ = collections.Counter(c["read"][r][0] for c in X)
        res["timing"][f"read at {r} s"] = {"read": len(X), "over or not yet on their ground": len(C) - len(X), "by size": dict(n_)}
        pr(f"   read {r} s in: {len(X)} splits on their ground ({len(C) - len(X)} over by then or not yet there): " + ", ".join(f"{z} {n_[z]}" for z in SPLIT_SIZES))
    R0 = SPLIT_READS[0]; ans = lambda c: c["read"][R0][1]; size = lambda c: c["read"][R0][0]
    X = [c for c in C if size(c)]
    pr(f"\nB. The readings: what any player knows, asked of the answer read {R0} s in ({len(X)} splits). Each is two groups set side by side with a 90% range over whole matches.")
    def check(name, f, g, expect, y, fa, ga, unit=""):
        for c in X: c["_y"] = y(c)
        d, lo, hi, na, nb = _num_range(X, f, g)
        if d is None or min(na, nb) < MIN_PLAYS: pr(f"   {name}: too few ({na} and {nb})"); res["checks"][name] = {"reads": "too few", "n": [na, nb]}; return
        sc = 100 if unit == "%" else 1
        word = "HOLDS" if (lo > 0 if expect > 0 else hi < 0) else "AGAINST" if (hi < 0 if expect > 0 else lo > 0) else "not clear"
        a_, b_ = np.mean([c["_y"] for c in X if f(c)]), np.mean([c["_y"] for c in X if (not f(c)) and g(c)])
        pr(f"   {name}: {fa} {sc * a_:.{0 if unit == '%' else 2}f}{unit} ({na}); {ga} {sc * b_:.{0 if unit == '%' else 2}f}{unit} ({nb}); difference {sc * d:+.{0 if unit == '%' else 2}f}{unit} ({sc * lo:+.{0 if unit == '%' else 2}f} to {sc * hi:+.{0 if unit == '%' else 2}f})   {word}")
        res["checks"][name] = {"first": float(a_), "second": float(b_), "difference": float(d), "range": [float(lo), float(hi)], "n": [na, nb], "reads": word}
    pit = lambda c: c["pit"][180]; none_ = lambda c: ans(c) in SPLIT_NONE; solo = lambda c: size(c) == SPLIT_SIZES[0]
    fewer = lambda c: ans(c) in ("one defender", "two monks", "fewer than the split"); even = lambda c: ans(c) in ("mirror", "one defender, a monk", "one defender, not a monk"); extra = lambda c: ans(c) in ("add one", "two or more extra", "a collapse")
    check("S1 a split nobody defends takes more pit NPCs than a defended one (3 min)", none_, lambda c: not none_(c), +1, pit, "nobody on it", "defended")
    check("S2 undefended, two or more take more pit NPCs than one player (3 min)", lambda c: none_(c) and not solo(c), lambda c: none_(c) and solo(c), +1, pit, "two or more", "one player")
    check("S3 a defender there within 15 s, fewer pit NPCs than one there after 45 s or never (3 min)", lambda c: c["first_defender"] is not None and c["first_defender"] <= 15, lambda c: c["first_defender"] is None or c["first_defender"] >= 45, -1, pit, "within 15 s", "after 45 s or never")
    check("S4 fewer defenders than the split, more pit NPCs than a mirror or more (3 min)", fewer, lambda c: even(c) or extra(c), +1, pit, "fewer than the split", "mirror or more")
    check("S5 the whole team on it, a split player dies more often than against a mirror (90 s)", lambda c: ans(c) == "the whole team", even, +1, lambda c: float(c["split_dies"][90] > 0), "the whole team", "mirror", unit="%")
    check("S6 one or more extra defenders, a split player dies more often than against a mirror (90 s)", extra, even, +1, lambda c: float(c["split_dies"][90] > 0), "extra defenders", "mirror", unit="%")
    check("S7 fewer defenders than the split, a defender dies more often than in a mirror or more (90 s)", fewer, lambda c: even(c) or extra(c), +1, lambda c: float(c["defender_dies"][90] > 0), "fewer than the split", "mirror or more", unit="%")
    # (a lone player defended by a damage player against one defended by a monk is not asked: he dropped that truth, R-534)
    pr(f"\nC. As it fell: what followed each answer, for the team the split is sent against (a description set against no like spot: who answers how follows the spot)")
    pr("   started at = that team's chance of winning when the split is told; 60 s before = what the minute before had done to it, in win points; pit NPCs, split and defender deaths are the split's own;")
    pr("   net kills (theirs minus ours), flags and win points are over the whole map, 90 and 180 s from the telling.")
    head = f"     {'':26} {'cases':>5}  {'started at':>10}  {'60 s before':>11}  {'pit NPCs 90':>11}  {'pit NPCs 180':>12}  {'Lord dmg 180':>12}  {'split loses one':>15}  {'defence loses one':>17}  {'net kills':>9}  {'flags':>6}  {'win pts 90':>10}  {'win pts 180':>11}"
    for r in SPLIT_READS:
        o_r = res["as_it_fell"][f"read {r} s in"] = {}
        for z in SPLIT_SIZES:
            V_ = [c for c in C if c["read"][r][0] == z]
            if not V_: continue
            pr(f"\n   A split of {z}, the answer read {r} s in ({len(V_)})"); pr(head); o = o_r[z] = {}
            for a in SPLIT_ANSWERS:
                V = [c for c in V_ if c["read"][r][1] == a]
                if not V: continue
                h = [c["hard"]["90"] for c in V]; pre = [c["pre"] for c in V if c["pre"] is not None]; fl = [x["lead_change"] for x in h if x["lead_change"] is not None]
                row = o[a] = {"cases": len(V), "matches": len({c["rid"] for c in V}), "started at": 100 * float(np.mean([c["p0"] for c in V])), "the 60 s before": float(np.mean(pre)) if pre else None,
                              "pit NPCs 90": float(np.mean([c["pit"][90] for c in V])), "pit NPCs 180": float(np.mean([c["pit"][180] for c in V])), "Lord damage 180": float(np.mean([c["lord"][180] for c in V])), "split loses one": 100 * float(np.mean([c["split_dies"][90] > 0 for c in V])),
                              "defence loses one": 100 * float(np.mean([c["defender_dies"][90] > 0 for c in V])), "net kills": float(np.mean([x["deaths"][1] - x["deaths"][0] for x in h])), "flags": float(np.mean(fl)) if fl else 0.0,
                              "win points 90": float(np.mean([c["v"]["90"] for c in V])), "win points 180": float(np.mean([c["v"]["180"] for c in V]))}
                pr(f"     {a:26} {len(V):5}  {row['started at']:9.0f}%  {('' if row['the 60 s before'] is None else format(row['the 60 s before'], '+.1f')):>11}  {row['pit NPCs 90']:11.2f}  {row['pit NPCs 180']:12.2f}  {row['Lord damage 180']:12.0f}  {row['split loses one']:14.0f}%  "
                   f"{row['defence loses one']:16.0f}%  {row['net kills']:+9.2f}  {row['flags']:+6.2f}  {row['win points 90']:+10.1f}  {row['win points 180']:+11.1f}" + ("   (under the floor)" if len(V) < MIN_PLAYS or row["matches"] < MIN_MATCHES else ""))
    # how an answer changes between the reads: the first read is not the whole answer
    mv = collections.Counter((c["read"][SPLIT_READS[0]][1], c["read"][SPLIT_READS[1]][1] or "over by then") for c in C if c["read"][SPLIT_READS[0]][0])
    pr(f"\nD. From the answer {SPLIT_READS[0]} s in to the answer {SPLIT_READS[1]} s in (the commonest moves)")
    res["moves"] = [[a, b, n] for (a, b), n in mv.most_common(14)]
    for (a, b), n in mv.most_common(14): pr(f"     {a:26} -> {b:26} {n:5}")
    # ---- like spots (stage 2): each answer set against the nearest cases of the other answers, set level with the case read, and the test on unseen matches
    by_s = collections.defaultdict(list)
    for c in C:
        if c["scenario"]: by_s[c["scenario"]].append(c)
    S = {k: Scenario(v) for k, v in sorted(by_s.items(), key=lambda kv: SPLIT_SIZES.index(kv[0][len("A split of "):])) if len(v) >= MIN_PLAYS}
    K, _ = choose_k(S); res["K"] = K; res["like_spots"] = {}; res["advice_test"] = {}
    pr(f"\nE. Like spots: the answer read {R0} s in, set against the {K} nearest cases of each other answer from other matches, set level with the case read (the floor of {MIN_PLAYS} plays and {MIN_MATCHES} matches an answer)")
    pr("   matched on: " + ", ".join(SPLIT_VARS))
    pr("   E1. Each answer's worth at the same spot, 180 s on, in win points against the commonest answer (the mean over every case of that size, with the 90% range such a comparison has at one spot). A reading, not advice.")
    for name, s_ in S.items():
        ref = s_.calls[0]; rows_ = collections.defaultdict(list); o = res["like_spots"][name] = {"cases": len(s_.C), "against": ref, "answers": {}}
        for i in range(len(s_.C)):
            r = s_.read(i, K, False)
            if ref not in r["calls"]: continue
            for a_, w in r["calls"].items():
                if a_ != ref: rows_[a_].append((w["worth"] - r["calls"][ref]["worth"], math.hypot(w["se"], r["calls"][ref]["se"])))
        pr(f"\n   {name} ({len(s_.C)}); against \"{ref}\" ({int((s_.call == ref).sum())} cases)")
        for a_ in s_.calls[1:]:
            n_a = int((s_.call == a_).sum())
            if a_ not in rows_ or len(rows_[a_]) < MIN_PLAYS: pr(f"     {a_:26} {n_a:4} cases: too few to set beside it"); o["answers"][a_] = {"cases": n_a, "reads": "too few"}; continue
            # the range is the usual one at a single spot (the two sets of nearest cases, the plays of one match as one draw), not narrowed by averaging over spots:
            # the same nearest cases stand behind most spots of a size, so the spots are not separate evidence (a first form drew whole matches again over the
            # spots and gave ranges a tenth as wide)
            mu, se_ = float(np.mean([d_ for d_, _ in rows_[a_]])), float(np.mean([e_ for _, e_ in rows_[a_]]))
            lo, hi = mu - Z * se_, mu + Z * se_
            word = "better" if lo > 0 else "worse" if hi < 0 else "no clear difference"
            o["answers"][a_] = {"cases": n_a, "worth": mu, "range": [float(lo), float(hi)], "reads": word}
            pr(f"     {a_:26} {n_a:4} cases: {mu:+5.1f} ({lo:+.1f} to {hi:+.1f})   {word}")
    pr(f"\n   E2. The test on matches the advice never saw: where the advice is clear, teams whose answer {R0} s in matched it against those whose answer did not, in win points; and the same test on the 60 s before, which no answer can change.")
    for name, s_ in S.items():
        o = res["advice_test"][name] = {}
        for H in HORIZONS:
            t = advice_test({name: s_}, K, H); o[H] = {k: v for k, v in t.items()}
            adv = ", ".join(f"{a_} {n_}" for a_, n_ in sorted(t.get("advice", {}).items(), key=lambda q: -q[1]))
            if "v" not in t: pr(f"   {name}, {H} s on: {len(s_.C)} cases, clear advice in {t['rows']}: too few to call [{adv}]"); continue
            pre = t.get("pre"); lv = "" if not pre else f"; in the 60 s before {pre['effect']:+.1f} ({pre['range'][0]:+.1f} to {pre['range'][1]:+.1f})" + ("" if pre["verdict"] == "no clear difference" else " NOT LEVEL")
            pr(f"   {name}, {H} s on: {len(s_.C)} cases, clear advice in {t['rows']} ({adv}), matched {t['matched']}: {t['v']['effect']:+.1f} ({t['v']['range'][0]:+.1f} to {t['v']['range'][1]:+.1f}) {t['v']['verdict']}; "
               f"in how the match ended {t['end']['effect']:+.1f} ({t['end']['range'][0]:+.1f} to {t['end']['range'][1]:+.1f}){lv}")
    res["factors"] = split_factors(S, pr)
    N = [p for p in D["plays"] if p["play"] == "numbers" and p.get("source") == "split elsewhere"]
    res["main_fight_while_a_split_is_out"] = len(N)
    pr(f"\nG. The other half of the family, not read here: the main fight while a split is out: {len(N)} numbers rows \"from a split elsewhere\" in {len({p['rid'] for p in N})} matches (his calls of R-551, with collapse and send more).")
    if out_json: json.dump(res, open(out_json, "w"), indent=1, default=float)
    return res


# ---- the split family, the other half (R-558): the main fight while a split is out
MAIN_SCEN = ("Up at the main fight, their split in our base", "Down at the main fight, our split out", "Down at the main fight, their split in our base", "Up at the main fight, our split out")
COLLAPSE, PULL_BACK, SEND_MORE, BRING_BACK = "collapse on the split", "pull a defender back to the main fight", "send more on the split", "bring players back from the split"
MAIN_VARS = ("flag lead", "seconds to the boost", "own players at the main fight", "their players at the main fight", "own morale", "their morale", "strength gap", "seconds to the base res", "own chance of winning at that second",
             "own main team's place", "their main team's place", "own dead", "their dead", "players on our split", "their defenders on it", "players on their split", "our defenders on it",
             "our monks' energy in the fight", "their monks' energy in the fight")      # R-689: up or down at the main fight, both teams' monks (R-688)


def _main_whose(p):
    """Whose split is out as the numbers at the main fight are told: ours, theirs, both, or none on the enemy's ground in the first 20 s (players away who are
    still on their way, or a split that is not told)."""
    sp = [v for h, v in zip(p["track"]["at"], p["track"]["splits"]) if h <= NUM_READ and v]
    own, th = max((v[0] for v in sp), default=0), max((v[2] for v in sp), default=0)
    return "both" if own and th else "ours" if own else "theirs" if th else "none"


def _main_call(p, read=NUM_READ, lost=(False, False)):
    """The call of a main team while a split is out, read `read` s after the numbers are told (R-556), in his words (R-551, with "collapse" and "send more on
    split", which he named for this half): a change to the split first (a split already there as the numbers are told: more of ours on it, or more of our
    defenders on theirs; fewer of either), else where the main team stands and whether a runner has gone, as for any numbers (`_num_call`)."""
    i = p["track"]["at"].index(read); a, b = p["track"]["splits"][0], p["track"]["splits"][i]
    if a is None or b is None: return None
    whose = _main_whose(p)
    # fewer on a split, or on its defence, is a call only when the player came away alive: a death there is no call (R-571; of 266 rows with fewer on the split
    # 41 were a split player dying, teams at 30% and 2.3 kills down, against 55% and level for the rest). `lost`: a player of our split, and a defender of ours
    # on theirs, died in the window; such a row is read by where the main team stands, as any numbers
    if whose == "theirs" and a[2] > 0:
        if b[3] > a[3]: return COLLAPSE
        if b[3] < a[3] and b[2] > 0 and not lost[1]: return PULL_BACK
    if whose == "ours" and a[0] > 0:
        if b[0] > a[0]: return SEND_MORE
        if b[0] < a[0] and not lost[0]: return BRING_BACK
    return _num_call(p, read)


def main_cases(D, M, B):
    """One case a clear numbers situation at the main fight with a split out, from each side: whose split it is, the call 20 s in, the hard results on the fixed
    record and their price, from prices that never saw its match (as `numbers_cases`)."""
    out, skipped = [], collections.Counter()
    SP = collections.defaultdict(dict)                       # every split of the match, for the deaths on it and among its defenders
    for p in D["plays"]:
        if p["play"] == "split" and not p.get("change") and p.get("split"): SP[p["rid"]][p["split"]["id"]] = p["split"]
    def lost_in(p, read):                                    # (a player of a split of ours died, a defender of ours on a split of theirs died), from 2 s before the numbers are told to 2 s after the read
        own = any(s_["tm"] == p["tm"] and any(-2 <= s_["told"] + x_ - p["t0"] <= read + 2 for x_ in s_["split_deaths"]) for s_ in SP[p["rid"]].values())
        dfd = any(s_["tm"] != p["tm"] and any(-2 <= s_["told"] + x_ - p["t0"] <= read + 2 for x_ in s_["defender_deaths"]) for s_ in SP[p["rid"]].values())
        return own, dfd
    for p in D["plays"]:
        if p["play"] != "numbers" or p.get("source") != "split elsewhere": continue
        if p.get("clear") is False: skipped["no clear decision (the numbers never held, or a player counted twice)"] += 1; continue
        if "state" not in p or "splits" not in p["track"]: raise ValueError(f"numbers play {p['id']} carries no position or no splits: run moments.py all again on this engine (R-460)")
        m, st, af = M[p["rid"]], p["state"], p["after"]
        if not m["winner"]: skipped["no winner recorded"] += 1; continue
        whose = _main_whose(p)
        if whose == "none": skipped["no told split on the enemy's ground in the first 20 s (players on their way, or the whole team's turn)"] += 1; continue
        if whose == "both": skipped["a split of each team out at once (a trade): too few to read apart"] += 1; continue
        gap = m["gap"][p["team"]]
        ends = {H: None if af[H]["ended"] else position(st, af[H], gap, True) for H in HORIZONS}
        if st["flag_lead"] is None or af["90"]["lead"][0] is None or any(ends[H] is None and not af[H]["ended"] for H in ends): skipped["flag lead not read"] += 1; continue
        call = _main_call(p, NUM_READ, lost_in(p, NUM_READ))
        if call is None: skipped[f"no main team alive {NUM_READ} s in, or the match over"] += 1; continue
        beta, won = B[m["fold"]], float(m["winner"] == p["team"])
        p0, v, pre, _ = priced(beta, p["rid"], p["team"], gap, won, st, af, p.get("before"), HORIZONS, ends)
        stp = p["track"]["steps"][0]; mor = af["90"]["morale"]; sp0 = p["track"]["splits"][0]
        n = [int(x) for x in p["numbers"].split("v")]; k = p["clock"]; side = p["numbers_side"]
        scen = MAIN_SCEN[{("up", "theirs"): 0, ("down", "ours"): 1, ("down", "theirs"): 2, ("up", "ours"): 3}[(side, whose)]]
        x = [st["flag_lead"], st["boost_in"], n[0], n[1], mor[0][0], mor[1][0], gap, k["res_in"], 100 * p0, stp[0], stp[1], k["dead"][0], k["dead"][1]] + list(sp0) + [_e_mean(D, p["rid"], p["id"], "own"), _e_mean(D, p["rid"], p["id"], "their")]
        out.append({"id": p["id"], "rid": p["rid"], "team": p["team"], "t": p["t0"], "side": side, "whose": whose, "call": call, "by": abs(n[0] - n[1]), "numbers": p["numbers"], "x": x, "more": None,
                    "fold": m["fold"], "won": won, "held": False, "kind": "main fight", "later": _main_call(p, NUM_LATER, lost_in(p, NUM_LATER)), "scenario": scen, "lasted": k["end"] - p["t0"], "res_in": k["res_in"], "p0": p0, "pre": pre,
                    "arriving": (sp0[2] if whose == "theirs" else sp0[0]) == 0, "split0": sp0, "split20": p["track"]["splits"][p["track"]["at"].index(NUM_READ)],
                    "v": v,
                    "hard": {H: {"deaths": af[H]["deaths"], "npcs": af[H]["npcs"], "lead_change": af[H]["lead_change"], "pit": [sum(1 for z in af[H]["npc_kinds"][q] if z in PIT) for q in (0, 1)]} for H in HORIZONS}})
    return out, skipped


def main_fight(path, out_json=None):
    """The split family's other half (R-558), the main fight while a split is out: the readings (what any player knows), what followed each call, as it fell,
    then like spots and the test on unseen matches. A report: no row of it is advice until the held-out test shows a gain for its scenario."""
    D, M = load(path); B, P = prices(D, M)
    C, skipped = main_cases(D, M, B)
    lines, res = [], {"cases": len(C), "skipped": dict(skipped), "counts": {}, "checks": {}, "as_it_fell": {}}
    pr = lambda x="": (lines.append(x), print(x))
    pr(f"The main fight while a split is out (R-558), on {len(M)} matches: {len(C)} situations read from one side each" + "".join(f"; set aside, {k}: {v}" for k, v in skipped.most_common()))
    pr("\nA. How many (a situation is told once for the team up and once for the team down)")
    for sc in MAIN_SCEN:
        X = [c for c in C if c["scenario"] == sc]; res["counts"][sc] = {"cases": len(X), "matches": len({c["rid"] for c in X}), "the split still on its way as the numbers are told": sum(c["arriving"] for c in X)}
        up1 = sum(1 for c in X if c["by"] == 1)
        pr(f"   {sc:48} {len(X):5} in {len({c['rid'] for c in X}):3} matches; by one player {up1}, by two or more {len(X) - up1}; lasted (middle) {np.median([c['lasted'] for c in X]) if X else 0:3.0f} s; the split still on its way as the numbers are told: {sum(c['arriving'] for c in X)}")
    kill = lambda c, H="90": float(c["hard"][H]["deaths"][1] > c["hard"][H]["deaths"][0])
    pr(f"\nB. The readings: what any player knows ({len(C)} situations). Each is two groups set side by side with a 90% range over whole matches. A kill = more of theirs die than of ours in the 90 s after the numbers are told.")
    def check(name, pop, f, g, expect, y, fa, ga, unit="%"):
        X = [c for c in C if pop(c)]
        for c in X: c["_y"] = y(c)
        d, lo, hi, na, nb = _num_range(X, f, g)
        if d is None or min(na, nb) < MIN_PLAYS: pr(f"   {name}: too few ({na} and {nb})"); res["checks"][name] = {"reads": "too few", "n": [na, nb]}; return
        sc = 100 if unit == "%" else 1; dp = 0 if unit == "%" else 2
        word = "HOLDS" if (lo > 0 if expect > 0 else hi < 0) else "AGAINST" if (hi < 0 if expect > 0 else lo > 0) else "not clear"
        a_, b_ = np.mean([c["_y"] for c in X if f(c)]), np.mean([c["_y"] for c in X if (not f(c)) and g(c)])
        pr(f"   {name}: {fa} {sc * a_:.{dp}f}{unit} ({na}); {ga} {sc * b_:.{dp}f}{unit} ({nb}); difference {sc * d:+.{dp}f}{unit} ({sc * lo:+.{dp}f} to {sc * hi:+.{dp}f})   {word}")
        res["checks"][name] = {"first": float(a_), "second": float(b_), "difference": float(d), "range": [float(lo), float(hi)], "n": [na, nb], "reads": word}
    up, down, theirs, ours = (lambda c: c["side"] == "up"), (lambda c: c["side"] == "down"), (lambda c: c["whose"] == "theirs"), (lambda c: c["whose"] == "ours")
    check("M1 the team up at the main fight kills more often than the team down", lambda c: True, up, down, +1, kill, "up", "down")
    check("M2 up by two or more kills more often than up by one", up, lambda c: c["by"] >= 2, lambda c: c["by"] == 1, +1, kill, "up by two or more", "up by one")
    check("M3 their split in our base and we are up at the main fight: we lose more pit NPCs than when we are down there (3 min)", theirs, up, down, +1, lambda c: c["hard"]["180"]["pit"][0], "up at the main fight", "down at the main fight", unit="")
    check("M4 our split out and we are down at the main fight: we take more pit NPCs than when we are up there (3 min)", ours, down, up, +1, lambda c: c["hard"]["180"]["pit"][1], "down at the main fight", "up at the main fight", unit="")
    check("M5 a collapse on their split: they lose a player more often than when nobody is added (90 s)", lambda c: theirs(c) and not c["arriving"], lambda c: c["call"] == COLLAPSE, lambda c: c["call"] != COLLAPSE, +1,
          lambda c: float(c["hard"]["90"]["deaths"][1] > 0), "a collapse", "nobody added")
    check("M6 more sent on our split: more of their pit NPCs fall than when nobody is added (3 min)", lambda c: ours(c) and not c["arriving"], lambda c: c["call"] == SEND_MORE, lambda c: c["call"] != SEND_MORE, +1,
          lambda c: c["hard"]["180"]["pit"][1], "more sent", "nobody added", unit="")
    # The trade itself: with a split out, the side up at the main fight against the side down there, whoever's split it is. Not a call (how many are sent home, or
    # on the split, is the answer to the split; the numbers at the main fight are what that leaves), so it is told as a reading with the same test on the 60 s
    # before: a side that was already gaining then marks the situation (SPEC 5, rule 4)
    pr("\n   The trade: the side up at the main fight against the side down there, in win points (and the same comparison on the 60 s before, which the numbers cannot have caused)")
    res["trade"] = {}
    for lab, pop in (("their split in our base (up: fewer sent home than they split; down: more)", theirs), ("our split out (up: they sent more home than we split; down: fewer)", ours)):
        X = [c for c in C if pop(c)]; o = res["trade"][lab] = {}
        for key, f_ in (("90 s on", lambda c: c["v"]["90"]), ("180 s on", lambda c: c["v"]["180"]), ("the 60 s before", lambda c: c["pre"])):
            Y = [c for c in X if f_(c) is not None]
            for c in Y: c["_y"] = f_(c)
            d, lo, hi, na, nb = _num_range(Y, up, down); o[key] = {"difference": float(d), "range": [float(lo), float(hi)], "n": [na, nb]}
        pr(f"     {lab}: 90 s on {o['90 s on']['difference']:+.1f} ({o['90 s on']['range'][0]:+.1f} to {o['90 s on']['range'][1]:+.1f}); 180 s on {o['180 s on']['difference']:+.1f} ({o['180 s on']['range'][0]:+.1f} to {o['180 s on']['range'][1]:+.1f}); "
           f"the 60 s before {o['the 60 s before']['difference']:+.1f} ({o['the 60 s before']['range'][0]:+.1f} to {o['the 60 s before']['range'][1]:+.1f})" + ("  NOT LEVEL before: partly who is up" if o["the 60 s before"]["range"][0] > 0 or o["the 60 s before"]["range"][1] < 0 else ""))
    pr(f"\nC. As it fell: what followed each call, read {NUM_READ} s in, 90 and 180 s on (a description set against no like spot: who makes a call follows the spot)")
    pr("   started at = own chance of winning when the numbers are told; 60 s before = what the minute before had done to it, in win points; pit NPCs are over the whole map, 180 s on.")
    head = f"     {'':52} {'cases':>5}  {'started at':>10}  {'60 s before':>11}  {'they lose one':>13}  {'we lose one':>11}  {'net kills':>9}  {'our pit NPCs':>12}  {'their pit NPCs':>14}  {'flags':>6}  {'win pts 90':>10}  {'win pts 180':>11}"
    for sc in MAIN_SCEN:
        X = [c for c in C if c["scenario"] == sc]; pr(f"\n   {sc} ({len(X)})"); pr(head); o = res["as_it_fell"][sc] = {}
        for call, _ in collections.Counter(c["call"] for c in X).most_common():
            V = [c for c in X if c["call"] == call]
            h = [c["hard"]["90"] for c in V]; pre = [c["pre"] for c in V if c["pre"] is not None]; fl = [x["lead_change"] for x in h if x["lead_change"] is not None]
            row = o[call] = {"cases": len(V), "matches": len({c["rid"] for c in V}), "started at": 100 * float(np.mean([c["p0"] for c in V])), "the 60 s before": float(np.mean(pre)) if pre else None,
                             "they lose one": 100 * float(np.mean([x["deaths"][1] > 0 for x in h])), "we lose one": 100 * float(np.mean([x["deaths"][0] > 0 for x in h])), "net kills": float(np.mean([x["deaths"][1] - x["deaths"][0] for x in h])),
                             "our pit NPCs": float(np.mean([c["hard"]["180"]["pit"][0] for c in V])), "their pit NPCs": float(np.mean([c["hard"]["180"]["pit"][1] for c in V])), "flags": float(np.mean(fl)) if fl else 0.0,
                             "win points 90": float(np.mean([c["v"]["90"] for c in V])), "win points 180": float(np.mean([c["v"]["180"] for c in V]))}
            pr(f"     {call:52} {len(V):5}  {row['started at']:9.0f}%  {('' if row['the 60 s before'] is None else format(row['the 60 s before'], '+.1f')):>11}  {row['they lose one']:12.0f}%  {row['we lose one']:10.0f}%  {row['net kills']:+9.2f}  "
               f"{row['our pit NPCs']:12.2f}  {row['their pit NPCs']:14.2f}  {row['flags']:+6.2f}  {row['win points 90']:+10.1f}  {row['win points 180']:+11.1f}" + ("   (under the floor)" if len(V) < MIN_PLAYS or row["matches"] < MIN_MATCHES else ""))
    by_s = collections.defaultdict(list)
    for c in C: by_s[c["scenario"]].append(c)
    S = {k: Scenario(by_s[k]) for k in MAIN_SCEN if len(by_s[k]) >= MIN_PLAYS}
    K, _ = choose_k(S); res["K"] = K; res["like_spots"] = {}; res["advice_test"] = {}
    pr(f"\nD. Like spots: the call {NUM_READ} s in, set against the {K} nearest cases of each other call from other matches, set level with the case read (the floor of {MIN_PLAYS} plays and {MIN_MATCHES} matches a call)")
    pr("   matched on: " + ", ".join(MAIN_VARS))
    pr("   D1. Each call's worth at the same spot, 180 s on, in win points against the commonest call (the mean over every case of the scenario, with the 90% range such a comparison has at one spot). A reading, not advice.")
    for name, s_ in S.items():
        ref = s_.calls[0]; rows_ = collections.defaultdict(list); o = res["like_spots"][name] = {"cases": len(s_.C), "against": ref, "calls": {}}
        for i in range(len(s_.C)):
            r = s_.read(i, K, False)
            if ref not in r["calls"]: continue
            for a_, w in r["calls"].items():
                if a_ != ref: rows_[a_].append((w["worth"] - r["calls"][ref]["worth"], math.hypot(w["se"], r["calls"][ref]["se"])))
        pr(f"\n   {name} ({len(s_.C)}); against \"{ref}\" ({int((s_.call == ref).sum())} cases)")
        for a_ in s_.calls[1:]:
            n_a = int((s_.call == a_).sum())
            if a_ not in rows_ or len(rows_[a_]) < MIN_PLAYS: pr(f"     {a_:52} {n_a:4} cases: too few to set beside it"); o["calls"][a_] = {"cases": n_a, "reads": "too few"}; continue
            mu, se_ = float(np.mean([d_ for d_, _ in rows_[a_]])), float(np.mean([e_ for _, e_ in rows_[a_]]))
            lo, hi = mu - Z * se_, mu + Z * se_
            word = "better" if lo > 0 else "worse" if hi < 0 else "no clear difference"
            o["calls"][a_] = {"cases": n_a, "worth": mu, "range": [float(lo), float(hi)], "reads": word}
            pr(f"     {a_:52} {n_a:4} cases: {mu:+5.1f} ({lo:+.1f} to {hi:+.1f})   {word}")
    pr(f"\n   D2. The test on matches the advice never saw: where the advice is clear, teams whose call {NUM_READ} s in matched it against those whose call did not, in win points; and the same test on the 60 s before, which no call can change.")
    for name, s_ in S.items():
        o = res["advice_test"][name] = {}
        for H in HORIZONS:
            t = advice_test({name: s_}, K, H); o[H] = {k: v for k, v in t.items()}
            adv = ", ".join(f"{a_} {n_}" for a_, n_ in sorted(t.get("advice", {}).items(), key=lambda q: -q[1]))
            if "v" not in t: pr(f"   {name}, {H} s on: {len(s_.C)} cases, clear advice in {t['rows']}: too few to call [{adv}]"); continue
            pre = t.get("pre"); lv = "" if not pre else f"; in the 60 s before {pre['effect']:+.1f} ({pre['range'][0]:+.1f} to {pre['range'][1]:+.1f})" + ("" if pre["verdict"] == "no clear difference" else " NOT LEVEL")
            pr(f"   {name}, {H} s on: {len(s_.C)} cases, clear advice in {t['rows']} ({adv}), matched {t['matched']}: {t['v']['effect']:+.1f} ({t['v']['range'][0]:+.1f} to {t['v']['range'][1]:+.1f}) {t['v']['verdict']}; "
               f"in how the match ended {t['end']['effect']:+.1f} ({t['end']['range'][0]:+.1f} to {t['end']['range'][1]:+.1f}){lv}")
    if out_json: json.dump(res, open(out_json, "w"), indent=1, default=float)
    return res


# ---- the kinds that follow (R-572), stage 1: pushing the flagger, and a team held in its base
def _told(p, M, B):
    """The position a play was told at and what followed on the fixed record, priced without its match (`at_told` on the play, as on a split): the chance of
    winning it started from, what the minute before had done to it, the change 60, 90 and 180 s on, and the hard results. None where the flag lead is not read."""
    if "at_told" not in p: raise ValueError(f"{p['play']} play {p['id']} carries no position: run moments.py all again on this engine (R-460)")
    m, st, af = M[p["rid"]], p["at_told"]["state"], p["at_told"]["after"]
    if not m["winner"]: return None
    gap = m["gap"][p["team"]]
    ends = {H: None if af[H]["ended"] else position(st, af[H], gap, True) for H in HORIZONS}
    if st["flag_lead"] is None or af["90"]["lead"][0] is None or any(ends[H] is None and not af[H]["ended"] for H in ends): return None
    beta, won = B[m["fold"]], float(m["winner"] == p["team"])
    p0, v, pre, at = priced(beta, p["rid"], p["team"], gap, won, st, af, p["at_told"].get("before"), HORIZONS, ends)
    c = {"id": p["id"], "rid": p["rid"], "team": p["team"], "t": p["t0"], "p0": p0, "pre": pre, "state": st,
         "v": v,
         "hard": {H: {"deaths": af[H]["deaths"], "npcs": af[H]["npcs"], "lead_change": af[H]["lead_change"]} for H in HORIZONS}}
    if at is not None: c["_at"] = at                         # priced by the win model: the second its position was read at (for a later read on the same clock, the opening's 5:00 and 8:00)
    return c


def _reading(pr, res, C, name, f, g, expect, y, fa, ga, unit="%"):
    """One reading any player knows, as a difference between two groups of cases with its 90% range over whole matches: HOLDS, AGAINST or not clear."""
    for c in C: c["_y"] = y(c)
    d, lo, hi, na, nb = _num_range(C, f, g)
    if d is None or na < MIN_PLAYS or nb < MIN_PLAYS: pr(f"   {name}: too few ({na} against {nb})"); res["checks"][name] = {"n": [na, nb], "reads": "too few"}; return
    sc = 100 if unit == "%" else 1
    word = "HOLDS" if (lo > 0 if expect > 0 else hi < 0) else "AGAINST" if (hi < 0 if expect > 0 else lo > 0) else "not clear"
    a_, b_ = float(np.mean([c["_y"] for c in C if f(c)])), float(np.mean([c["_y"] for c in C if (not f(c)) and g(c)]))
    fm = (lambda v: f"{sc * v:.0f}{unit}") if unit in ("%", " s") else (lambda v: f"{v:.2f}{unit}")
    dm = (lambda v: f"{sc * v:+.0f}{unit}") if unit in ("%", " s") else (lambda v: f"{v:+.2f}{unit}")
    pr(f"   {name}: {fa} {fm(a_)} ({na}); {ga} {fm(b_)} ({nb}); difference {dm(d)} ({dm(lo)} to {dm(hi)})   {word}")
    res["checks"][name] = {"first": a_, "second": b_, "difference": float(d), "range": [float(lo), float(hi)], "n": [na, nb], "reads": word}


def _fell(pr, out, label, V, extra=(), H="90"):
    """One row of an "as it fell" table: what followed, a description set against no like spot."""
    if not V: return
    h = [c["hard"][H] for c in V]; pre = [c["pre"] for c in V if c["pre"] is not None]
    row = {"cases": len(V), "matches": len({c["rid"] for c in V}), "started at": 100 * float(np.mean([c["p0"] for c in V])), "the 60 s before": float(np.mean(pre)) if pre else None,
           "they lose one": 100 * float(np.mean([x["deaths"][1] > 0 for x in h])), "we lose one": 100 * float(np.mean([x["deaths"][0] > 0 for x in h])),
           "net NPCs": float(np.mean([x["npcs"][1] - x["npcs"][0] for x in h])), "flags": float(np.mean([x["lead_change"] for x in h if x["lead_change"] is not None] or [0])),
           "win points 90": float(np.mean([c["v"]["90"] for c in V])), "win points 180": float(np.mean([c["v"]["180"] for c in V]))}
    for name, fn, _ in extra: row[name] = fn(V)
    out[label] = row
    pr(f"     {label:52} {len(V):5}  {row['started at']:9.0f}%  {('' if row['the 60 s before'] is None else format(row['the 60 s before'], '+.1f')):>11}  " + "  ".join(fmt(row[name]) for name, _, fmt in extra)
       + f"  {row['they lose one']:12.0f}%  {row['we lose one']:10.0f}%  {row['net NPCs']:+8.2f}  {row['flags']:+6.2f}  {row['win points 90']:+10.1f}  {row['win points 180']:+11.1f}"
       + ("   (under the floor)" if len(V) < MIN_PLAYS or row["matches"] < MIN_MATCHES else ""))


def _fell_head(extra=()):
    return (f"     {'':52} {'cases':>5}  {'started at':>10}  {'60 s before':>11}  " + "  ".join(f"{name:>{w}}" for name, w in extra)
            + f"  {'they lose one':>13}  {'we lose one':>11}  {'net NPCs':>8}  {'flags':>6}  {'win pts 90':>10}  {'win pts 180':>11}")


PUSH_WHO = ("one player", "two or more players", "the main team")
PUSH_ON = ("carrying", "going back", "at the stand")


def push_cases(D, M, B):
    """One case a push on a flagger, from the side of the team that pushes: who pushes (R-573), where the flagger was, whether his team sent help, and what
    became of the flag; the hard results over the whole map on the fixed record with their price. Shadow of Haste runs are set aside (R-456)."""
    out, skipped = [], collections.Counter()
    other = {(p["rid"], p["t0"], p["t1"]): p for p in D["plays"] if p["play"] == "flagger pushed"}
    for p in D["plays"]:
        if p["play"] != "push flagger": continue
        if p.get("soh"): skipped["a Shadow of Haste run (R-456)"] += 1; continue
        c = _told(p, M, B)
        if c is None: skipped["no winner recorded, or the flag lead not read"] += 1; continue
        q, b = other.get((p["rid"], p["t0"], p["t1"])), p["beside"]
        on = next((w for w in PUSH_ON if f", {w}" in p["scenario"]), None) or ("at the stand" if "at th" in p["scenario"] else "other")
        c.update(who="the main team" if p["main"] else "one player" if p["pushers"] == 1 else "two or more players", pushers=p["pushers"], on=on, helped=bool(q and q.get("helped")),
                 stopped=bool(p["any_of"].get("their flag is stopped")), flag_in=b["flag"] == "captured", late=b["against_usual"], carrier_died=bool(b["carrier_died"]), lasted=p["t1"] - p["t0"], met=bool(p["met"]))
        out.append(c)
    return out, skipped


def pushes(path, out_json=None):
    """Pushing the flagger (R-371, R-573), stage 1: do the readings go with what any player knows, and what followed each push, as it fell. A report: it
    advises nothing. From the side of the team that pushes; the flagger's team is the same rows read the other way."""
    D, M = load(path); B, P = prices(D, M)
    C, skipped = push_cases(D, M, B)
    lines, res = [], {"cases": len(C), "skipped": dict(skipped), "counts": {}, "checks": {}, "as_it_fell": {}}
    pr = lambda x="": (lines.append(x), print(x))
    pr(f"Pushing the flagger (R-573), stage 1, on {len(M)} matches: {len(C)} pushes in {len({c['rid'] for c in C})} matches, each read from the side of the team that pushes"
       + "".join(f"; set aside, {k}: {v}" for k, v in skipped.most_common() if v))
    pr("\nA. How many, by who pushes and where the flagger was")
    for w in PUSH_WHO:
        X = [c for c in C if c["who"] == w]; res["counts"][w] = {"pushes": len(X), "matches": len({c["rid"] for c in X}), "on": {o: sum(1 for c in X if c["on"] == o) for o in PUSH_ON + ("other",)}}
        pr(f"   {w:20} {len(X):4} in {len({c['rid'] for c in X}):3} matches; the flagger " + ", ".join(f"{o} {sum(1 for c in X if c['on'] == o)}" for o in PUSH_ON + ("other",) if any(c["on"] == o for c in X))
           + f"; lasted (middle) {np.median([c['lasted'] for c in X]) if X else 0:.0f} s; his team sent help in {100 * np.mean([c['helped'] for c in X]) if X else 0:.0f}%")
    K = [c for c in C if c["on"] == "carrying"]
    pr(f"\nB. The readings, on pushes of a flagger carrying his flag ({len(K)}). Stopped = the flag does not get in on that run.")
    rd = lambda *a, **k: _reading(pr, res, K, *a, **k)
    rd("U1 two or more players stop the flag more often than one", lambda c: c["who"] == "two or more players", lambda c: c["who"] == "one player", +1, lambda c: c["stopped"], "two or more", "one player")
    rd("U2 the main team stops the flag more often than players sent for him", lambda c: c["who"] == "the main team", lambda c: c["who"] != "the main team", +1, lambda c: c["stopped"], "the main team", "players")
    rd("U3 a flagger who dies under the push: the flag is stopped more often", lambda c: c["carrier_died"], lambda c: not c["carrier_died"], +1, lambda c: c["stopped"], "he dies", "he lives")
    L = [c for c in K if c["flag_in"] and c["late"] is not None]
    _reading(pr, res, L, "U4 a flag that still gets in is later against two or more than against one", lambda c: c["who"] != "one player", lambda c: c["who"] == "one player", +1, lambda c: c["late"], "two or more, or the main team", "one player", unit=" x the usual run")
    rd("U5 a push that stops the flag leaves the pushers better off in flags 90 s on", lambda c: c["stopped"], lambda c: not c["stopped"], +1, lambda c: c["hard"]["90"]["lead_change"] or 0.0, "stopped", "got in", unit=" flags")
    pr("   Not a reading: help sent. A team sends help to the pushes that need it, so help marks the push (SPEC 5, rule 4); it is shown below as it fell and never as a cause.")
    extra = (("flag stopped", lambda V: 100 * float(np.mean([c["stopped"] for c in V])), lambda v: f"{v:11.0f}%"), ("he dies", lambda V: 100 * float(np.mean([c["carrier_died"] for c in V])), lambda v: f"{v:6.0f}%"),
             ("late (middle)", lambda V: float(np.median([c["late"] for c in V if c["late"] is not None] or [0])), lambda v: f"{v:12.2f}x"))
    head = _fell_head((("flag stopped", 12), ("he dies", 7), ("late (middle)", 13)))
    pr("\nC. As it fell, from the pushers' side, 90 s on (win points also 180 s on): a description set against no like spot; who pushes follows the spot")
    pr("   started at = the pushers' chance of winning when the push is told; 60 s before = what the minute before had done to it; late = arrival against the hall's usual run, flags that got in;")
    pr("   they lose one, we lose one = a death anywhere on the map; flags = change in the pushers' flag lead.")
    for on in PUSH_ON:
        X = [c for c in C if c["on"] == on]
        if not X: continue
        pr(f"\n   The flagger {on} ({len(X)})"); pr(head); o = res["as_it_fell"][on] = {}
        for w in PUSH_WHO:
            _fell(pr, o, w, [c for c in X if c["who"] == w], extra)
            for hl, hv in (("his team sends help", True), ("no help", False)): _fell(pr, o, f"  {w}, {hl}", [c for c in X if c["who"] == w and c["helped"] == hv], extra)
    # D. The solo push (R-588, his suspicion: "a one player push just isn't that effective at stopping a flag ... maybe that player could be better used doing
    # something else to gain flag advantage (e.g. double running or helping get our own flag in quick)"). Read on their runs, from the flag plays: who pushed
    # their flagger while he carried, and whether the team that pushed sent a runner of its own. A team ahead in flags loses lead as their flag gets in whatever
    # it does, so each row is also set level on the lead held when their runner set off (a straight line fitted over all the rows).
    R = their_runs(D)
    pr(f"\nD. Their run, by who pushed their flagger and whether the pushing team ran a flag of its own ({len(R)} runs; the opening and runs answered from our own cap left out)")
    pr("   level = change in our flag lead 90 s on, less what the lead we held when their runner set off gives on its own; in brackets its 90% range over whole matches.")
    res["their_runs"] = o = {}
    for w in ("no push",) + PUSH_WHO:
        for ours in ("no runner of ours", "a runner of ours"):
            X = [r for r in R if r["who"] == w and r["ours"] == ours]
            if len(X) < 15: continue
            bs = _one_range(X, "level")
            o[f"{w}, {ours}"] = {"runs": len(X), "matches": len({r["rid"] for r in X}), "their flag gets in": 100 * float(np.mean([r["their_in"] for r in X])), "flags": float(np.mean([r["lc"] for r in X])),
                                 "level": float(np.mean([r["level"] for r in X])), "range": bs}
            pr(f"   {w:20} {ours:18} {len(X):4} in {len({r['rid'] for r in X}):3} matches; their flag gets in {100 * np.mean([r['their_in'] for r in X]):3.0f}%; flags 90 s on {np.mean([r['lc'] for r in X]):+.2f}; level {np.mean([r['level'] for r in X]):+.2f} ({bs[0]:+.2f} to {bs[1]:+.2f})")
    N = [r for r in R if r["ours"] == "no runner of ours"]
    _reading(pr, res, N, "U6 with no runner of ours sent, one player pushing gets their flag stopped more often than nobody pushing", lambda r: r["who"] == "one player", lambda r: r["who"] == "no push", +1, lambda r: not r["their_in"], "one player", "no push")
    _reading(pr, res, N, "U7 with no runner of ours sent, two or more pushing get their flag stopped more often than one", lambda r: r["who"] == "two or more players", lambda r: r["who"] == "one player", +1, lambda r: not r["their_in"], "two or more", "one player")
    _reading(pr, res, [r for r in R if r["who"] == "one player"], "U8 a team pushing with one player is better off in flags (level) where it also sends a runner of its own", lambda r: r["ours"] == "a runner of ours", lambda r: r["ours"] == "no runner of ours", +1, lambda r: r["level"], "a runner sent", "none sent", unit=" flags")
    _reading(pr, res, N, "U9 with no runner of ours sent, one player pushing leaves us better off in flags (level) than nobody pushing", lambda r: r["who"] == "one player", lambda r: r["who"] == "no push", +1, lambda r: r["level"], "one player", "no push", unit=" flags")
    pr("   Read with care: who pushes and who runs follow the spot. These rows are where to look, never advice.")
    # E. His five questions (R-591, 2026-11-22: "The real question if a team is pushing is: does that actually create a flag advantage? Does it result in more
    # kills? More NPCs? Are you more vulnerable to split? Do you take more deaths on your own team?"). Read on their runs, the 90 s from their runner's set-off,
    # a push against no push; kills and our own deaths are also read in the 60 s before, which no push can change: a gap that was already there marks the spot.
    pr(f"\nE. His five questions, on the same runs: the 90 s from their runner's set-off, by who pushed their flagger")
    pr(f"     {'':22} {'runs':>5}  {'flags (level)':>13}  {'kills':>6}  {'60 s before':>11}  {'own deaths':>10}  {'60 s before':>11}  {'NPCs taken':>10}  {'NPCs lost':>9}  {'they split on us':>16}  {'main fight down, s':>18}")
    res["five"] = o = {}
    mn = lambda X, k: float(np.mean([r[k] for r in X if r[k] is not None] or [0.0]))
    for w in ("no push",) + PUSH_WHO:
        X = [r for r in R if r["who"] == w]
        if len(X) < 15: continue
        o[w] = {"runs": len(X), "matches": len({r["rid"] for r in X}), "flags (level)": mn(X, "level"), "kills": mn(X, "kills"), "kills, 60 s before": mn(X, "kills_before"), "own deaths": mn(X, "deaths"), "own deaths, 60 s before": mn(X, "deaths_before"),
                "NPCs taken": mn(X, "npcs"), "NPCs lost": mn(X, "npcs_lost"), "they split on us": 100 * mn(X, "their_split"), "main fight down, s": mn(X, "down_s")}
        v = o[w]
        pr(f"     {w:22} {len(X):5}  {v['flags (level)']:+13.2f}  {v['kills']:6.2f}  {v['kills, 60 s before']:11.2f}  {v['own deaths']:10.2f}  {v['own deaths, 60 s before']:11.2f}  {v['NPCs taken']:10.2f}  {v['NPCs lost']:9.2f}  {v['they split on us']:15.0f}%  {v['main fight down, s']:18.1f}")
    psh, non = (lambda r: r["who"] in PUSH_WHO[:2]), (lambda r: r["who"] == "no push")
    Q = [r for r in R if r["who"] != PUSH_WHO[2]]                          # players sent for him against nobody; the main team walking onto him is the main fight moving (R-401)
    pr("   Players sent for him (one, or two or more) against nobody pushing; the main team moving onto him is left out of these (it is the main fight moving, R-401):")
    _reading(pr, res, Q, "U10 a push leaves the pushing team better off in flags 90 s on (level)", psh, non, +1, lambda r: r["level"], "a push", "no push", unit=" flags")
    _reading(pr, res, Q, "U11 a push brings more kills in the 90 s", psh, non, +1, lambda r: r["kills"], "a push", "no push", unit=" kills")
    _reading(pr, res, [r for r in Q if r["kills_before"] is not None], "U11b ... and the same teams were already killing more in the 60 s before (if so, the kills mark the spot)", psh, non, +1, lambda r: r["kills_before"], "a push", "no push", unit=" kills")
    _reading(pr, res, Q, "U12 a push brings more NPCs in the 90 s", psh, non, +1, lambda r: r["npcs"], "a push", "no push", unit=" NPCs")
    _reading(pr, res, Q, "U13 a team that pushes is split on more often in the 90 s", psh, non, +1, lambda r: r["their_split"], "a push", "no push")
    _reading(pr, res, Q, "U13b ... and loses more NPCs", psh, non, +1, lambda r: r["npcs_lost"], "a push", "no push", unit=" NPCs")
    _reading(pr, res, Q, "U14 a team that pushes takes more deaths of its own in the 90 s", psh, non, +1, lambda r: r["deaths"], "a push", "no push", unit=" deaths")
    _reading(pr, res, [r for r in Q if r["deaths_before"] is not None], "U14b ... and was already taking more in the 60 s before", psh, non, +1, lambda r: r["deaths_before"], "a push", "no push", unit=" deaths")
    _reading(pr, res, [r for r in Q if r["down_s"] is not None], "U15 a team that pushes has its main fight a player down for longer in the 90 s", psh, non, +1, lambda r: r["down_s"], "a push", "no push", unit=" s")
    pr("   A reading that holds here is where to look, never advice: a team pushes where it can afford to.")
    pr("   No family (R-597, his word on these figures): the one gain, two or more players stopping a flag, is the flag family's already. The readings stay as a report.")
    if out_json: json.dump(res, open(out_json, "w"), indent=1, default=float)
    return res


def _one_range(X, key, n=400):
    """The 90% range of a mean over whole matches."""
    by = collections.defaultdict(list)
    for x in X: by[x["rid"]].append(x[key])
    ids, rng = sorted(by), np.random.default_rng(7)
    bs = [float(np.mean([v for i in rng.choice(len(ids), len(ids)) for v in by[ids[i]]])) for _ in range(n)]
    return [float(np.percentile(bs, 5)), float(np.percentile(bs, 95))]


def their_runs(D):
    """One row a run of theirs told as a flag play (the opening, runs answered from our own cap and Shadow of Haste runs left out), from the side of the team
    it is run against: who of ours pushed their flagger while he carried (R-573), whether we sent a runner of our own, whether their flag got in, and the
    change in our flag lead 90 s on, also set level on the lead we held when their runner set off."""
    push, rows, split = collections.defaultdict(list), [], collections.defaultdict(list)
    for p in D["plays"]:
        if p["play"] == "push flagger" and not p.get("soh") and "carrying" in p["scenario"]: push[(p["rid"], p["tm"])].append(p)
        if p["play"] == "split" and p["side"] == "attacker" and (p.get("split") or {}).get("told") == p["t0"]: split[(p["rid"], p["tm"])].append(p)      # a split, once, at the second it is told
    for f in D["plays"]:
        if f["play"] != "flag" or f.get("soh") or not f.get("clock") or not f.get("after"): continue
        c = f["clock"]
        if c.get("from_cap") or f["scenario"].startswith("The opening") or c.get("their_off") is None: continue
        a, b = c["their_off"], (c.get("their_end") or c["their_off"] + 60)
        ov = [q for q in push[(f["rid"], f["tm"])] if q["t0"] <= b and q["t1"] >= a]
        h = f["after"].get("90") or {}
        if h.get("lead_change") is None or f["state"].get("flag_lead") is None: continue
        bf = (f.get("before") or {}).get("after") or {}
        sp = lambda tm: any(q["t0"] > a and q["t0"] <= a + 90 for q in split[(f["rid"], tm)])
        rows.append({"rid": f["rid"], "team": f["team"], "t": a, "who": "no push" if not ov else PUSH_WHO[2] if any(q["main"] for q in ov) else PUSH_WHO[0] if max(q["pushers"] for q in ov) == 1 else PUSH_WHO[1],
                     "ours": "a runner of ours" if "run" in f["ours"] else "no runner of ours", "form": f["ours"], "lc": h["lead_change"], "lead0": f["state"]["flag_lead"], "their_in": f["beside"].get("their_flag") == "captured",
                     # his five questions (R-591): kills, NPCs, deaths of our own and a split against us in the 90 s from their runner's set-off, and the same kills and deaths in the 60 s before it
                     "kills": h["deaths"][1], "deaths": h["deaths"][0], "npcs": h["npcs"][1], "npcs_lost": h["npcs"][0], "their_split": sp(3 - f["tm"]), "our_split": sp(f["tm"]),
                     "kills_before": bf["deaths"][1] if bf.get("deaths") else None, "deaths_before": bf["deaths"][0] if bf.get("deaths") else None,
                     "down_s": (h.get("numbers") or {}).get("main_down_s"), "up_s": (h.get("numbers") or {}).get("main_up_s")})
    k = np.polyfit([r["lead0"] for r in rows], [r["lc"] for r in rows], 1)
    for r in rows: r["level"] = r["lc"] - (k[0] * r["lead0"] + k[1])
    return rows


HELD_ENDS = ("it breaks out", "held to the base res", "the hold ends otherwise")
HELD_NUMBERS = ("level or up in players", "a player down", "two or more down")


def held_cases(D, M, B):
    """One case a team held in its own base or pit by the enemy's main team (the `pinned` plays), from its own side: how long, how it ended, what it lost
    while held, the players alive on each side and the base res when it began; the hard results over the whole map on the fixed record with their price."""
    out, skipped = [], collections.Counter()
    for p in D["plays"]:
        if p["play"] != "pinned": continue
        c = _told(p, M, B)
        if c is None: skipped["no winner recorded, or the flag lead not read"] += 1; continue
        st, b = c["state"], p["beside"]
        down = st["alive"][1] - st["alive"][0]
        res_in, s_ = st["res_in"], b["pinned_s"]
        c.update(held_s=s_, broke_out=bool(p["broke_out"]), npc_lost=b["pit_npcs_lost"], died=b["deaths"][0], killed=b["deaths"][1], res_in=res_in, down=down, met=bool(p["met"]),
                 numbers=HELD_NUMBERS[0] if down <= 0 else HELD_NUMBERS[1] if down == 1 else HELD_NUMBERS[2],
                 end=HELD_ENDS[0] if p["broke_out"] else HELD_ENDS[1] if res_in is not None and abs(s_ - res_in) <= 12 else HELD_ENDS[2])
        out.append(c)
    return out, skipped


def held(path, out_json=None):
    """A team held in its base (R-506, R-478), stage 1: do the readings go with what any player knows, and what followed, as it fell. A report: it advises
    nothing. From the side of the team held in."""
    D, M = load(path); B, P = prices(D, M)
    C, skipped = held_cases(D, M, B)
    lines, res = [], {"cases": len(C), "skipped": dict(skipped), "counts": {}, "checks": {}, "as_it_fell": {}}
    pr = lambda x="": (lines.append(x), print(x))
    pr(f"A team held in its own base or pit by the enemy's main team, stage 1, on {len(M)} matches: {len(C)} holds in {len({c['rid'] for c in C})} matches, each read from the side of the team held in"
       + "".join(f"; set aside, {k}: {v}" for k, v in skipped.most_common() if v))
    pr("\nA. How many, by how the hold ended and the players alive when it began")
    for e in HELD_ENDS:
        X = [c for c in C if c["end"] == e]; res["counts"][e] = {"holds": len(X), "matches": len({c["rid"] for c in X})}
        pr(f"   {e:26} {len(X):4} in {len({c['rid'] for c in X}):3} matches; held (middle) {np.median([c['held_s'] for c in X]) if X else 0:3.0f} s; " + ", ".join(f"{n} {sum(1 for c in X if c['numbers'] == n)}" for n in HELD_NUMBERS))
    pr(f"\nB. The readings ({len(C)} holds). A pit NPC = a knight, a pit archer or the Bodyguard lost while the team is held.")
    rd = lambda *a, **k: _reading(pr, res, C, *a, **k)
    rd("H1 held 60 s or longer, a pit NPC is lost more often than held under 30 s", lambda c: c["held_s"] >= 60, lambda c: c["held_s"] < 30, +1, lambda c: c["npc_lost"] > 0, "60 s or longer", "under 30 s")
    rd("H2 held a player or more down, a pit NPC is lost more often than level or up", lambda c: c["down"] >= 1, lambda c: c["down"] <= 0, +1, lambda c: c["npc_lost"] > 0, "a player or more down", "level or up")
    rd("H3 held two or more down, a player dies more often than level or up", lambda c: c["down"] >= 2, lambda c: c["down"] <= 0, +1, lambda c: c["died"] > 0, "two or more down", "level or up")
    R_ = [c for c in C if c["res_in"] is not None]
    _reading(pr, res, R_, "H4 the base res near when the hold begins, the hold is shorter than with the res far", lambda c: c["res_in"] <= 30, lambda c: c["res_in"] >= 60, -1, lambda c: c["held_s"], "base res within 30 s", "60 s or more away", unit=" s")
    _reading(pr, res, R_, "H5 the base res near, a pit NPC is lost less often than with the res far", lambda c: c["res_in"] <= 30, lambda c: c["res_in"] >= 60, -1, lambda c: c["npc_lost"] > 0, "base res within 30 s", "60 s or more away")
    pr("   Not a reading: the break-out. Which teams break out follows the spot (a team that can, does), so it marks the hold; it is shown below as it fell. A team that breaks out and")
    pr("   loses a player or a pit NPC on the way has not met its job (R-478).")
    extra = (("held s (mid)", lambda V: float(np.median([c["held_s"] for c in V])), lambda v: f"{v:12.0f}"), ("pit NPC lost", lambda V: 100 * float(np.mean([c["npc_lost"] > 0 for c in V])), lambda v: f"{v:11.0f}%"),
             ("a player dies", lambda V: 100 * float(np.mean([c["died"] > 0 for c in V])), lambda v: f"{v:12.0f}%"), ("job met", lambda V: 100 * float(np.mean([c["met"] for c in V])), lambda v: f"{v:6.0f}%"))
    head = _fell_head((("held s (mid)", 12), ("pit NPC lost", 12), ("a player dies", 13), ("job met", 7)))
    pr("\nC. As it fell, from the side of the team held in, 90 s on (win points also 180 s on): a description set against no like spot; how a hold ends follows the spot")
    pr("   started at = its chance of winning when the hold begins; 60 s before = what the minute before had done to it; pit NPC lost, a player dies = while held;")
    pr("   they lose one, we lose one = a death anywhere on the map in the 90 s; net NPCs = theirs lost less ours.")
    for n in HELD_NUMBERS:
        X = [c for c in C if c["numbers"] == n]
        if not X: continue
        pr(f"\n   Held in, {n} ({len(X)})"); pr(head); o = res["as_it_fell"][n] = {}
        for e in HELD_ENDS: _fell(pr, o, e, [c for c in X if c["end"] == e], extra)
    if out_json: json.dump(res, open(out_json, "w"), indent=1, default=float)
    return res


RES_CALLS = ("stayed through the res", "left before the res")
RES_LOW = 85                                     # the players in their base are low on health between them under this (the report's own band, Claude's draft: no play reads it)
RES_BACK = ("one coming back", "two coming back", "three or more coming back")


def res_cases(D, M, B):
    """One case a team in the enemy's base at their base res, from its own side: whether it stayed through the res or left before it, how many of theirs
    came back, whether it was then outnumbered, and who died of it; the hard results over the whole map on the fixed record with their price."""
    out, skipped = [], collections.Counter()
    for p in D["plays"]:
        if p["play"] != "base res": continue
        if "res" not in p: raise ValueError(f"base res play {p['id']} carries no record: run moments.py all again on this engine (R-460)")
        c = _told(p, M, B)
        if c is None: skipped["no winner recorded, or the flag lead not read"] += 1; continue
        r, b = p["res"], p["beside"]
        n = r["coming_back"]
        c.update(call=p["call"], back=n, back_band=RES_BACK[0] if n <= 1 else RES_BACK[1] if n == 2 else RES_BACK[2], attackers=r.get("attackers"), defenders=r.get("defenders"),
                 outnumbered=r.get("outnumbered"), died=b["deaths_after"] > 0, deaths=b["deaths_after"], met=bool(p["met"]),
                 health=r.get("health"), low=r.get("low"), inside=r.get("inside"), pit_npcs=r.get("pit_npcs"))
        if p["call"] == RES_CALLS[0] and "health" not in r: raise ValueError(f"base res play {p['id']} carries no health: run moments.py all again on this engine (R-460)")
        if "early" not in r: raise ValueError(f"base res play {p['id']} carries no reading before the res: run moments.py all again on this engine (R-460)")
        e = r["early"]; mid = lambda v: None if not v else float(np.median(v))
        if "danger" not in e: raise ValueError(f"base res play {p['id']} carries no reading of the danger spot: run moments.py all again on this engine (R-460)")
        st, mo, m = p["at_told"]["state"], p["at_told"]["after"]["60"]["morale"], M[p["rid"]]
        c.update(early=e, at_res=r.get("at_res"), in_s=r.get("in_s"), deaths_60=r.get("deaths_60"), n=e["n"], e_health=e["health"], shrine=mid(e.get("shrine_walk")), past=e.get("past_shrine"),
                 npc_on=e["npc_on"], npc_dmg=e["npc_dmg"], taken=e["taken_all"], main=bool(e["n"]) and e["of_main"] * 2 > e["n"], stayed=p["call"] == RES_CALLS[0],
                 marks=e["marks"], nmarks=sum(e["marks"]), danger=bool(e["danger"]), two_60=(r.get("deaths_60") or 0) >= 2, kills=c["hard"]["90"]["deaths"][1], npcs=c["hard"]["90"]["npcs"][1],
                 own_morale=mo[0][0], their_morale=mo[1][0], dm=mo[0][0] - mo[1][0], stand=st["stand"] == "own", their_alive=e["alive"][1], monks=e.get("monks") or 0, late=p["t0"] + RES_READ >= 720,
                 gap=m["gap"][p["team"]], fold=m["fold"], won=float(m["winner"] == p["team"]), chance=100 * c["p0"], more=None, held=False)
        if c["danger"] != (p.get("clear") is not False): raise ValueError(f"base res play {p['id']}: the danger spot and the call disagree: run moments.py all again on this engine (R-460)")
        if c["danger"]:                                                        # his factors (R-613, R-616), read in the engine (`jobs.res_factors`)
            if "factors" not in r: raise ValueError(f"base res play {p['id']} in the danger spot carries no factors: run moments.py all again on this engine (R-460)")
            f_ = r["factors"]; c.update(factors=f_, behind=bool(f_["morale_behind"]), stand=bool(f_["stand"]), late=bool(f_["late"]), against=f_["against"], dm=f_["morale"])
        # the price of a death at this position, as the price of a position reads it (prices that never saw this match): one more death on our side is 15 of
        # death penalty on one player, a kill the same on theirs, a pit NPC one more of theirs lost
        x0 = position(st, p["at_told"]["after"]["90"], c["gap"], False); beta = B[m["fold"]]
        bump = lambda i, d_, base=chance(beta, x0): 100 * (chance(beta, [v + (d_ if j == i else 0) for j, v in enumerate(x0)]) - base)      # a position that never happened: the stand-in's price either way
        c.update(price={"one death": bump(2, -15), "two deaths": bump(2, -30), "a kill": bump(2, 15), "a pit NPC": bump(4, 1)})
        c["x"] = [c["chance"], c["gap"], c["their_morale"], c["own_morale"], e["health"] if e["health"] is not None else 90.0, c["their_alive"], float(n), float(bool(c["outnumbered"])), float(c["stand"]), float(c["late"]), float(c["monks"]), float(e["pit_npcs"]),
                  _e_mean(D, p["rid"], p["id"], "own"), _e_mean(D, p["rid"], p["id"], "their")]      # R-689, R-690: both teams' monks, 20 s before the res
        out.append(c)
    return out, skipped


RES_READ = 20                                    # a base res play is told this long before the res (`jobs.RES_READ_S`): the danger spot is read then
GREEDY = ("deep (half of them or more past their res shrine)", "NPCs on them (two or more enemy NPCs hitting them in the 20 s before)", "worn (300 damage or more a player in the minute before, hits and degen, R-676)")      # the three factors of the danger spot (R-610), read in the engine (`jobs._res_stand`: `marks`, `danger`)
HIS_RES = (("3b7bfeac", 1440, "yM v hook 24:00", True), ("512d445f", 720, "Crew v One 12:00", True), ("33dab8e5", 360, "Men v BcS 6:00", True), ("19f38ea6", 600, "Book v hook 10:00", True),
           ("39e9d728", 480, "DUM v ohno 8:00", True), ("c19f13e3", 600, "Men v NwAy 10:00", True), ("328de049", 960, "Book v cope 16:00", False), ("5527465c", 360, "hook v Men 6:00", None))      # his words of 2026-11-22 on the stays where two or more died: the six that are the greedy stay, one that is a res onto a split, and hook v Men, left as it is read (R-595, R-607)
DANGER_VARS = ("own chance of winning at that second", "strength gap", "their morale", "our morale", "health of our players in their base", "their players alive", "their dead to come back", "outnumbered in their base once they res",
               "we hold the stand", "the res of 12:00 or later", "our monks in their base", "their pit NPCs alive", "our monks' energy in their base", "their monks' energy in the fight")      # R-689, R-690
# what a team in the danger spot can know before the res, for "why some die and some do not" (R-610): a number is read in thirds of the danger spot's own stays
DANGER_F = (("its chance of winning at that second", "chance", "%"), ("the strength gap", "gap", ""), ("their morale (summed over the eight; a death is 15 on one player)", "their_morale", ""),
            ("our morale", "own_morale", ""), ("morale, ours less theirs", "dm", ""), ("health of our players in their base", "e_health", "%"))
DANGER_B = (("their players alive", (("seven or eight", lambda c: c["their_alive"] >= 7), ("six or fewer", lambda c: c["their_alive"] <= 6))),
            ("their dead to come back", (("one", lambda c: c["back"] <= 1), ("two", lambda c: c["back"] == 2), ("three or more", lambda c: c["back"] >= 3))),
            ("once they res", (("we are outnumbered in their base", lambda c: bool(c["outnumbered"])), ("we are not", lambda c: not c["outnumbered"]))),
            ("the flag", (("we hold the stand", lambda c: c["stand"]), ("we do not", lambda c: not c["stand"]))),
            ("the clock (the Amulet of Protection, R-603)", (("the res of 10:00 or earlier", lambda c: not c["late"]), ("the res of 12:00 or later", lambda c: c["late"]))),
            ("our monks in their base", (("three", lambda c: c["monks"] >= 3), ("two or fewer", lambda c: c["monks"] <= 2))))


def spot_cases(D, M):
    """The base res spots read 40 s before the res (`jobs.res_spots`, R-601), main teams only: whether the team stood in the danger spot then (R-610) and
    whether it stayed through the res or fell out before it (R-605)."""
    out = []
    for rid, v in D["flag_cost"].items():
        if "res_spots" not in (v or {}): raise ValueError(f"match {rid} carries no base res spots: run moments.py all again on this engine (R-460)")
        for s in v["res_spots"]:
            e = s["stand"]
            if "danger" not in e: raise ValueError(f"match {rid}: a base res spot carries no reading of the danger spot: run moments.py all again on this engine (R-460)")
            if not (e["n"] >= 3 and e["of_main"] * 2 > e["n"]): continue
            left = s["n"] - s["deaths"][0]
            call = "stayed" if s["in_at_res"] and s["in_at_res"] * 2 >= left else "fell out" if not s["in_at_res"] and s["deaths"][0] * 2 < s["n"] else None
            if call: out.append({"rid": rid, "team": s["team"], "res": s["res"], "call": call, "danger": bool(e["danger"]), "left_s": None if s["left_at"] is None else s["res"] - s["left_at"]})
    return out


FACTORS = (("morale", "morale 30 or more under theirs (the eight summed)", "morale not behind", lambda c: c["behind"]),
           ("stand", "the stand not held", "the stand held", lambda c: not c["stand"]),
           ("clock", "the res of 12:00 or later (recorded, not counted: R-616)", "before 12:00", lambda c: c["late"]))      # the first two are the factors of the call (R-616: "morale and stand only"); the clock of R-613 is read beside them and counts for nothing


def his_factors(S, g, pr, mn, rng):
    """E. The call in the danger spot on his factors (R-613, R-616: the morale difference and whether the stand is held count; the 12:00 breakpoint is recorded
    and not counted): each beside the stays without it, then by how many of the two stand against the stay. No verdict (R-617)."""
    g["factors"] = o = {"each": {}, "against": {}, "checks": {}}
    pr(f"\nE. The call in the danger spot on his factors (R-613, R-616): the morale difference and whether the stand is held count against a stay; the 12:00 breakpoint is recorded beside them and not counted ({len(S)} stays).")
    pr("   No verdict is built from them (R-617): whether a stay in the danger spot is a mistake is not known, and falling out cannot be set beside it.")
    pr("   One dies = one of its players in their base, in the 30 s after the res; win pts = the change in its chance of winning 90 s and three minutes on from the reading (90% range over whole matches).")
    pr(f"     {'':52} {'stays':>5}  {'one dies':>16}  {'two or more within 60 s':>23}  {'kills':>5}  {'NPCs':>5}  {'win pts 90 s':>12}  {'win pts 180 s':>22}  {'started at':>10}")
    def row(label, V, into):
        if not V: return
        if len(V) < 8: pr(f"     {label:52} {len(V):5}  too few to read: " + ", ".join(f"{c['deaths_60']} die" for c in V)); into[label] = {"stays": len(V), "deaths_60": [c["deaths_60"] for c in V]}; return
        lo, hi = rng(V, lambda c: c["died"]); wl, wh = rng(V, lambda c: c["v"]["180"]); w = float(np.mean([c["v"]["180"] for c in V])); dies = 100 * mn(V, "died")
        into[label] = {"stays": len(V), "one dies": dies, "range": [100 * lo, 100 * hi], "two or more within 60 s": 100 * mn(V, "two_60"), "kills": mn(V, "kills"), "NPCs": mn(V, "npcs"), "win points 90": float(np.mean([c["v"]["90"] for c in V])), "win points": w, "win range": [wl, wh], "started at": mn(V, "chance")}
        pr(f"     {label:52} {len(V):5}  {f'{dies:3.0f}% ({100 * lo:.0f} to {100 * hi:.0f})':>16}  {100 * mn(V, 'two_60'):22.0f}%  {mn(V, 'kills'):5.2f}  {mn(V, 'npcs'):5.2f}  {np.mean([c['v']['90'] for c in V]):+12.1f}  {f'{w:+.1f} ({wl:+.1f} to {wh:+.1f})':>22}  {mn(V, 'chance'):9.0f}%")
    row("every stay in the danger spot", S, o["each"])
    for _, on, off, f in FACTORS:
        row(on, [c for c in S if f(c)], o["each"]); row("  " + off, [c for c in S if not f(c)], o["each"])
    pr("   By how many of the two (morale behind, the stand not held) stand against the stay:")
    for n_ in (0, 1, 2): row(("neither", "one", "both")[n_], [c for c in S if c["against"] == n_], o["against"])
    row("one or both", [c for c in S if c["against"] >= 1], o["against"])
    rd = lambda *a, **k: _reading(pr, o, S, *a, **k)
    pr("   The readings (his factors as he gave them; each a difference between two groups of the stays):")
    for i, (key, on, off, f) in enumerate(FACTORS):
        rd(f"E{2 * i + 1} with {on} a player dies of the res more often", f, lambda c: True, +1, lambda c: c["died"], on.split(" (")[0], off)
        rd(f"E{2 * i + 2} ... and the stay is worse off three minutes on", f, lambda c: True, -1, lambda c: c["v"]["180"], on.split(" (")[0], off, unit=" points")
    rd("E7 with morale behind or the stand not held a player dies of the res more often than with neither", lambda c: c["against"] >= 1, lambda c: True, +1, lambda c: c["died"], "one or both against", "neither")
    rd("E8 ... and two or more die within 60 s more often", lambda c: c["against"] >= 1, lambda c: True, +1, lambda c: c["two_60"], "one or both against", "neither")
    rd("E9 ... and the stay is worse off three minutes on", lambda c: c["against"] >= 1, lambda c: True, -1, lambda c: c["v"]["180"], "one or both against", "neither", unit=" points")
    rd("E10 with both against it the stay is worse off three minutes on than with one or neither", lambda c: c["against"] >= 2, lambda c: True, -1, lambda c: c["v"]["180"], "both against", "one or neither", unit=" points")


def death_cost(S, g, pr, mn, rng):
    """F. What a death costs a team in the danger spot, in its chance of winning: as it fell (the stays by how many of the players in their base died within
    60 s of the res), and as the price of a position reads one more death at the position the team stood in. With what a kill and a pit NPC are worth at the
    same position, so that the stay can be weighed."""
    g["death_cost"] = o = {"as_it_fell": {}, "price": {}}
    pr(f"\nF. What a death costs in the danger spot ({len(S)} stays), in the chance of winning.")
    pr("   1. As it fell: the stays by how many of the players in their base died within 60 s of the res. The change in the chance of winning is from the reading (20 s before the res) to 90 s and three minutes on;")
    pr("      won = the share of those matches the team went on to win.")
    pr(f"     {'':24} {'stays':>5}  {'started at':>10}  {'win pts 90 s':>12}  {'win pts 180 s':>22}  {'won':>5}  {'kills':>5}  {'NPCs':>5}")
    groups = (("nobody dies", lambda c: (c["deaths_60"] or 0) == 0), ("one dies", lambda c: c["deaths_60"] == 1), ("two or more die", lambda c: (c["deaths_60"] or 0) >= 2))
    for label, f in groups:
        V = [c for c in S if f(c)]
        if not V: continue
        wl, wh = rng(V, lambda c: c["v"]["180"]); w = float(np.mean([c["v"]["180"] for c in V]))
        o["as_it_fell"][label] = {"stays": len(V), "matches": len({c["rid"] for c in V}), "started at": mn(V, "chance"), "win points 90": float(np.mean([c["v"]["90"] for c in V])), "win points": w, "win range": [wl, wh], "won": 100 * mn(V, "won"), "kills": mn(V, "kills"), "NPCs": mn(V, "npcs")}
        pr(f"     {label:24} {len(V):5}  {mn(V, 'chance'):9.0f}%  {np.mean([c['v']['90'] for c in V]):+12.1f}  {f'{w:+.1f} ({wl:+.1f} to {wh:+.1f})':>22}  {100 * mn(V, 'won'):4.0f}%  {mn(V, 'kills'):5.2f}  {mn(V, 'npcs'):5.2f}" + ("   (under the floor)" if len(V) < MIN_PLAYS else ""))
    for name, f, h in (("one death against none", groups[1][1], "180"), ("two or more against none", groups[2][1], "180"), ("one or more against none", lambda c: (c["deaths_60"] or 0) >= 1, "180"), ("one or more against none, 90 s on", lambda c: (c["deaths_60"] or 0) >= 1, "90")):
        for c in S: c["_y"] = c["v"][h]
        d, lo, hi, na, nb = _num_range(S, f, groups[0][1])
        if d is None: continue
        o["as_it_fell"][name] = {"difference": float(d), "range": [float(lo), float(hi)], "n": [na, nb]}
        pr(f"     {name}: {d:+.1f} points ({lo:+.1f} to {hi:+.1f}), {na} stays against {nb}" + ("   (under the floor of 30: a size to look at, no more)" if na < MIN_PLAYS else ""))
    # set level on where the team started: a team far ahead has little left to gain, and the stays that take deaths start lower. Each stay with a death against
    # the stays without one, of other matches, that started within 10 points of it (20 where fewer than five do)
    none = [c for c in S if groups[0][1](c)]
    def level(c, h):
        for w in (10, 20, 100):
            V = [x["v"][h] for x in none if x["rid"] != c["rid"] and abs(x["chance"] - c["chance"]) <= w]
            if len(V) >= 5: return c["v"][h] - float(np.mean(V))
    pr("      Set level on where the team started (each stay with a death against the stays without one that started within 10 points of it, three minutes on):")
    for name, f in (("one death", groups[1][1]), ("two or more", groups[2][1]), ("one or more", lambda c: (c["deaths_60"] or 0) >= 1)):
        V = [dict(c, _l=level(c, "180")) for c in S if f(c)]; V = [c for c in V if c["_l"] is not None]
        if not V: continue
        lo, hi = _one_range(V, "_l")
        o["as_it_fell"][name + ", level"] = {"difference": float(np.mean([c["_l"] for c in V])), "range": [float(lo), float(hi)], "n": len(V), "started at": mn(V, "chance")}
        pr(f"     {name:12} {np.mean([c['_l'] for c in V]):+.1f} points ({lo:+.1f} to {hi:+.1f}), {len(V)} stays that started at {mn(V, 'chance'):.0f}%" + ("   (under the floor of 30: a size to look at, no more)" if len(V) < MIN_PLAYS else ""))
    pr("      These stays differ in more than the deaths (a team that loses two has usually lost the fight in their base as well), so the difference is what went with the deaths, not the deaths alone.")
    pr("   2. As the price of a position reads it: one more death on the team at the position it stood in 20 s before the res, everything else left as it was (the price is fitted on every position of every")
    pr("      match and never saw the stay's own match; a death is 15% of death penalty on one player, and the price takes in what usually goes with a death, the player gone until he is brought back):")
    for k in ("one death", "two deaths", "a kill", "a pit NPC"):
        v = [c["price"][k] for c in S]; lo, hi = (float(x) for x in np.percentile(v, [10, 90]))
        o["price"][k] = {"mean": float(np.mean(v)), "from": lo, "to": hi}
        pr(f"     {k:12} {np.mean(v):+5.1f} points (eight in ten of the stays between {lo:+.1f} and {hi:+.1f})")
    bands = (("its chance of winning under 50%", lambda c: c["chance"] < 50), ("50 to 75%", lambda c: 50 <= c["chance"] < 75), ("75 to 90%", lambda c: 75 <= c["chance"] < 90), ("90% or more", lambda c: c["chance"] >= 90))
    pr("      By where the team stood (a death costs most where the match is still open):")
    o["price"]["by_chance"] = {}
    for label, f in bands:
        V = [c for c in S if f(c)]
        if not V: continue
        o["price"]["by_chance"][label] = {"stays": len(V), **{k: float(np.mean([c["price"][k] for c in V])) for k in ("one death", "two deaths", "a kill", "a pit NPC")}}
        pr(f"     {label:32} {len(V):4} stays: one death {np.mean([c['price']['one death'] for c in V]):+5.1f}, two {np.mean([c['price']['two deaths'] for c in V]):+5.1f}, a kill {np.mean([c['price']['a kill'] for c in V]):+5.1f}, a pit NPC {np.mean([c['price']['a pit NPC'] for c in V]):+5.1f}")
    # the stay weighed at those prices: the kills it took in the 90 s against the players it lost (NPCs are counted beside it: the count takes in footmen, which are not priced)
    took = [c["kills"] * c["price"]["a kill"] for c in S]; lost = [c["hard"]["90"]["deaths"][0] * c["price"]["one death"] for c in S]
    o["weighed"] = {"kills": mn(S, "kills"), "kills worth": float(np.mean(took)), "own deaths": float(np.mean([c["hard"]["90"]["deaths"][0] for c in S])), "deaths cost": float(np.mean(lost)),
                    "npcs": mn(S, "npcs"), "own npcs": float(np.mean([c["hard"]["90"]["npcs"][0] for c in S]))}
    pr(f"   3. The stay weighed at those prices, over the 90 s from the reading and the whole map: the team takes {mn(S, 'kills'):.2f} kills ({np.mean(took):+.1f} points) and loses {o['weighed']['own deaths']:.2f} players ({np.mean(lost):+.1f} points);"
       f" it takes {mn(S, 'npcs'):.2f} NPCs and loses {o['weighed']['own npcs']:.2f} (footmen among them, which are not priced). A sum of prices, not a comparison with falling out, which almost nobody does.")


RES_BEHIND = 30                                  # `jobs.RES_MORALE_BEHIND`, his (R-616): the sentence says the morale difference as a factor from here


def res_sentence(r):
    """The sentence for one base res in the danger zone (R-617, his form: "team X had 70% win chance, but was in danger zone with significant factors against,
    took 2 deaths and lost -20 points"): where the team stood, what of his two factors stood against the stay (R-616), and what followed. It says what
    happened and gives no verdict: whether the stay was a mistake is not known, since almost nobody falls out."""
    foe = next((t for t in r["teams"] if t != r["team"]), "their")
    ag = [w for w, on in zip((f"morale {-r['morale']} under theirs", "the stand not held"), (r["morale"] <= -RES_BEHIND, not r["stand"])) if on]
    n, k, pts = r["deaths_60"] or 0, r["kills_90"], r["win_points_180"]
    lost = "took no deaths" if n == 0 else "took one death" if n == 1 else f"took {n} deaths"      # deaths, as he says it ("took 2 deaths"): a player brought back can die again inside the minute
    moved = f"{'gained' if pts > 0 else 'lost'} {abs(pts):.0f} point{'' if round(abs(pts)) == 1 else 's'} of its chance of winning" if abs(pts) >= 0.5 else "its chance of winning did not move"
    ch = round(r["started_at"]); had = f"had {'an' if ch in (8, 11, 18) or 80 <= ch <= 89 else 'a'} {ch}% chance of winning"
    en = r.get("monk_energy")                                              # R-690: monk energy beside the 300 line, never in place of it (the zone is still his three factors)
    mon = "" if en is None else f", its monks at {en['mean']:.0f} on average, the lowest at {en['low']:.0f}"
    spot = f"({r['past_shrine']} of {r['n']} past their res shrine, {r['npcs_hitting']} NPCs on them, {r['taken']} damage a player in the minute before{mon})"
    if r["call"] != RES_CALLS[0]:
        return (f"{r['team']} {had} and left {foe}'s base before the base res of {cl(r['res'])}, out of the danger zone {spot}, with {', '.join(ag) if ag else 'nothing'} against a stay; "
                f"it {lost} in the minute after the res, got {k} kill{'' if k == 1 else 's'} in 90 s, and three minutes on {moved}.")
    return (f"{r['team']} {had} and stayed through {foe}'s base res of {cl(r['res'])} in the danger zone {spot}, with {', '.join(ag) if ag else 'nothing'} against the stay; "
            f"it {lost} within 60 s of the res, got {k} kill{'' if k == 1 else 's'} in 90 s, and three minutes on {moved}.")


def danger_calls(X, M, g, pr, D=None):
    """Every base res in the danger zone with its call, his two factors (R-616) and its sentence (R-617; R-614: "I would want to see the base res call just for
    every danger zone base res"): kept whole in the report's file; printed, those with a factor against the stay and those where two or more died."""
    rows = []
    for c in sorted(X, key=lambda c: (M[c["rid"]]["date"], c["rid"], c["t"])):
        m, f = M[c["rid"]], c["factors"]
        if f["morale_behind"] != (f["morale"] <= -RES_BEHIND): raise ValueError(f"base res {c['rid']} {c['t']}: the morale factor is read on another number than the sentence's: set RES_BEHIND to jobs.RES_MORALE_BEHIND (R-460)")
        r = {"rid": c["rid"], "date": m["date"], "teams": m["teams"], "map": m["map"], "length_s": m["length_s"], "team": c["team"], "res": f["res"], "call": RES_CALLS[0] if c["stayed"] else RES_CALLS[1], "n": c["n"], "past_shrine": c["past"], "npcs_hitting": c["early"]["npcs_hitting"], "taken": c["taken"],
             "morale": f["morale"], "stand": f["stand"], "late": f["late"], "against": f["against"], "deaths_30": c["deaths"], "deaths_60": c["deaths_60"], "kills_90": c["kills"], "npcs_90": c["npcs"], "started_at": c["chance"], "win_points_180": c["v"]["180"]}
        e = _energy_of(D, c) if D is not None else None                   # R-690: the monks among the players in their base, 20 s before the res (energy.py)
        g_ = e and e["own"]["monks"]
        r["monk_energy"] = {"mean": g_["mean"], "low": g_["low"], "n": g_["n"]} if g_ and g_["n"] else None
        r["sentence"] = res_sentence(r); rows.append(r)
    g["calls"] = rows
    line = lambda r: f"     {r['date']} {' v '.join(r['teams'])}, {r['map']}, {cl(r['length_s'] or 0)} long: {r['sentence']}   https://gvg.report/report/{r['rid']}#map"
    pr(f"\nI. Every base res in the danger zone as a sentence (R-617): {len(rows)}, kept whole in the report's file (`danger.calls`). What happened and no verdict. Those with a factor against the stay (R-616):")
    for r in rows:
        if r["against"] >= 1: pr(line(r))
    pr("   Those with neither against it where two or more of the players in their base died within 60 s of the res:")
    for r in rows:
        if (r["deaths_60"] or 0) >= 2 and r["against"] == 0: pr(line(r))
    left = [r for r in rows if r["call"] != RES_CALLS[0] and r["against"] == 0]
    if left:
        pr("   Those that left before the res, with neither against a stay:")
        for r in left: pr(line(r))


def danger_report(D, M, C, res, pr):
    """The base res as a decision (R-592, R-609, R-610): only in the danger spot, his three factors read 20 s before the res for the main team. Where it is and
    how often; what the stay cost and brought; why some stays take deaths and some do not, by what the team can know before the res; and when the stay is the
    right call, from like spots among the stays with the test on matches the reading never saw. Nearly every team in the danger spot stays, so a stay is set
    against holding what the team had, not against falling out, which the matches do not hold."""
    G = [c for c in C if c["main"] and c["n"] >= 3]
    X = [c for c in G if c["danger"]]; S = [c for c in X if c["stayed"]]
    res["danger"] = g = {"main team in their base": len(G), "set aside (a res onto a split, or fewer than three)": len(C) - len(G), "spots": len(X), "matches": len({c["rid"] for c in X}), "stayed": len(S), "left": len(X) - len(S),
                         "by_marks": {}, "his_games": [], "why": {}, "checks": {}}
    mn = lambda V, k: float(np.mean([float(c[k]) for c in V if c[k] is not None] or [0.0]))
    def rng(V, f):
        for c in V: c["_b"] = float(f(c))
        return _one_range(V, "_b")
    pr(f"\nD. The danger spot (R-609, R-610): the main team in their base (three or more of it) 20 s before the res with all three of his factors on: " + "; ".join(GREEDY))
    pr(f"   Of {len(G)} times a main team is in their base at the res ({len(C) - len(G)} set aside: a res onto a split, or fewer than three): {len(X)} in the danger spot, in {len({c['rid'] for c in X})} of {len(M)} matches;")
    pr(f"   {len(S)} stayed through the res and {len(X) - len(S)} left before it. Only these are a decision and carry a call (R-609, R-612); every other base res is told as context, with no call.")
    pr("   By how many of the three a main team that stays carries (context):")
    for n_ in (0, 1, 2, 3):
        V = [c for c in G if c["stayed"] and c["nmarks"] == n_]
        if not V: continue
        g["by_marks"][str(n_)] = {"stays": len(V), "one dies": 100 * mn(V, "died"), "two or more within 60 s": 100 * mn(V, "two_60"), "started at": mn(V, "chance")}
        pr(f"     {('none', 'one', 'two', 'all three: the danger spot')[n_]:30} {len(V):4} stays; one of them dies in the 30 s after {100 * mn(V, 'died'):3.0f}%; two or more within 60 s {100 * mn(V, 'two_60'):3.0f}%; started at {mn(V, 'chance'):3.0f}%")
    if not S: return
    lo, hi = rng(S, lambda c: c["died"]); wl, wh = rng(S, lambda c: c["v"]["180"])
    g["stays"] = {"one dies": 100 * mn(S, "died"), "range": [100 * lo, 100 * hi], "two or more within 60 s": 100 * mn(S, "two_60"), "kills": mn(S, "kills"), "NPCs": mn(S, "npcs"), "win points": float(np.mean([c["v"]["180"] for c in S])), "win range": [wl, wh], "started at": mn(S, "chance")}
    pr(f"   The stays in the danger spot: one of the players in their base dies in the 30 s after the res in {100 * mn(S, 'died'):.0f}% ({100 * lo:.0f} to {100 * hi:.0f}), two or more within 60 s in {100 * mn(S, 'two_60'):.0f}%; in the 90 s from")
    pr(f"   the reading they take {mn(S, 'kills'):.2f} kills and {mn(S, 'npcs'):.2f} NPCs; their chance of winning, {mn(S, 'chance'):.0f}% at the reading, is {np.mean([c['v']['180'] for c in S]):+.1f} points three minutes on ({wl:+.1f} to {wh:+.1f}).")
    pr("   His games (the stays where two or more died that he looked at):")
    for rid8, t, name, his in HIS_RES:
        c = next((c for c in C if c["rid"].startswith(rid8) and c["stayed"] and c["t"] + RES_READ == t), None)
        if c is None: pr(f"     {name}: not told as a stay"); g["his_games"].append({"game": name, "found": False}); continue
        e = c["early"]
        g["his_games"].append({"game": name, "his": his, "danger": c["danger"], "main": bool(c["main"] and c["n"] >= 3), "marks": c["marks"], "n": e["n"], "of_main": e["of_main"], "past_shrine": e.get("past_shrine"), "npcs_hitting": e["npcs_hitting"],
                               "npc_dmg": e["npc_dmg"], "taken": e["taken_all"], "health": e["health"], "deaths": c["deaths"], "deaths_60": c["deaths_60"]})
        pr(f"     {name:20} his: {'the greedy stay' if his else 'left as it is read' if his is None else 'a res onto a split':18} engine: {'IN THE DANGER SPOT' if c['danger'] else 'not in it         '} ({', '.join(m.split(' (')[0] for m, v in zip(GREEDY, c['marks']) if v) or 'no factor'}"
           f"{'' if c['main'] and c['n'] >= 3 else '; not the main team'}); {e['n']} in their base, {e.get('past_shrine')} past the shrine, {e['npcs_hitting']} NPCs hitting them ({e['npc_dmg']} damage), {e['taken_all']} damage each in the minute (hits and degen), health {e['health']}%; {c['deaths']} die in 30 s, {c['deaths_60']} in 60 s")
    ok = [x for x in g["his_games"] if x.get("found", True) and x["his"] is not None]
    g["agrees"] = sum(1 for x in ok if x["danger"] == x["his"]); g["of"] = len(ok)
    pr(f"   The danger spot takes in {sum(1 for x in ok if x['his'] and x['danger'])} of his {sum(1 for x in ok if x['his'])} greedy stays and none of the stays he set aside.")
    his_factors(S, g, pr, mn, rng)
    death_cost(S, g, pr, mn, rng)
    # ---- G. why some die and some do not
    pr(f"\nG. Why some stays in the danger spot take deaths and some do not ({len(S)} stays), by what the team can know before the res. One dies = one of its players in their base, in the 30 s after the res;")
    pr("   win pts = the change in its chance of winning three minutes on, with the 90% range over whole matches. The three factors of the danger spot are on in every row, so they tell nothing apart here.")
    head = f"     {'':62} {'stays':>5}  {'one dies':>16}  {'two or more within 60 s':>23}  {'kills':>5}  {'NPCs':>5}  {'win pts':>22}  {'started at':>10}"
    pr(head)
    def row(label, V):
        if len(V) < 8: pr(f"     {label:62} {len(V):5}  too few"); g["why"][label] = {"stays": len(V)}; return
        lo, hi = rng(V, lambda c: c["died"]); wl, wh = rng(V, lambda c: c["v"]["180"]); w = float(np.mean([c["v"]["180"] for c in V])); dies = 100 * mn(V, "died")
        g["why"][label] = {"stays": len(V), "one dies": 100 * mn(V, "died"), "range": [100 * lo, 100 * hi], "two or more within 60 s": 100 * mn(V, "two_60"), "kills": mn(V, "kills"), "NPCs": mn(V, "npcs"), "win points": w, "win range": [wl, wh], "started at": mn(V, "chance")}
        pr(f"     {label:62} {len(V):5}  {f'{dies:3.0f}% ({100 * lo:.0f} to {100 * hi:.0f})':>16}  {100 * mn(V, 'two_60'):22.0f}%  {mn(V, 'kills'):5.2f}  {mn(V, 'npcs'):5.2f}  {f'{w:+.1f} ({wl:+.1f} to {wh:+.1f})':>22}  {mn(V, 'chance'):9.0f}%")
    row("every stay in the danger spot", S)
    thirds = {}
    for name, k, unit in DANGER_F:
        V = [c for c in S if c[k] is not None]
        if len(V) < 24: continue
        t1, t2 = (float(x) for x in np.percentile([c[k] for c in V], [100 / 3, 200 / 3])); thirds[k] = (t1, t2)
        row(f"{name}: the lowest third (under {t1:.0f}{unit})", [c for c in V if c[k] < t1]); row(f"  the middle third", [c for c in V if t1 <= c[k] < t2]); row(f"  the highest third ({t2:.0f}{unit} or more)", [c for c in V if c[k] >= t2])
    for name, bands in DANGER_B:
        for lab, f in bands: row(f"{name}: {lab}", [c for c in S if f(c)])
    g["thirds"] = {k: list(v) for k, v in thirds.items()}
    rd = lambda *a, **k: _reading(pr, g, S, *a, **k)
    pr("   The readings, each a difference between two groups of the stays with its 90% range over whole matches:")
    low = lambda k: (lambda c: c[k] is not None and c[k] < thirds[k][0]) if k in thirds else (lambda c: False)
    rd("D1 a team that is not far ahead (its chance of winning in the lowest third) loses a player to the res more often", low("chance"), lambda c: True, +1, lambda c: c["died"], "not far ahead", "the rest")
    rd("D2 ... and loses two or more within 60 s more often", low("chance"), lambda c: True, +1, lambda c: c["two_60"], "not far ahead", "the rest")
    rd("D3 with their morale in the highest third (an enemy that has not died much) two or more die more often", (lambda c: c["their_morale"] >= thirds["their_morale"][1]) if "their_morale" in thirds else (lambda c: False), lambda c: True, +1, lambda c: c["two_60"], "their morale high", "the rest")
    rd("D4 with morale no better than theirs by much (the difference in the lowest third) two or more die more often (R-606)", low("dm"), lambda c: True, +1, lambda c: c["two_60"], "small difference", "the rest")
    rd("D5 a team that will be outnumbered in their base once they res loses a player more often", lambda c: bool(c["outnumbered"]), lambda c: True, +1, lambda c: c["died"], "outnumbered", "not")
    rd("D6 a team low on health (the lowest third) is worse off three minutes on (R-602: \"already likely to die\")", low("e_health"), lambda c: True, -1, lambda c: c["v"]["180"], "low on health", "the rest", unit=" points")
    rd("D7 a team that does not hold the stand is worse off three minutes on", lambda c: not c["stand"], lambda c: True, -1, lambda c: c["v"]["180"], "no stand", "holds the stand", unit=" points")
    rd("D8 from the res of 12:00 on a stay is worse off three minutes on than before it (the Amulet of Protection, R-603)", lambda c: c["late"], lambda c: True, -1, lambda c: c["v"]["180"], "12:00 or later", "earlier", unit=" points")
    # ---- F. when the stay is the right call: like spots among the stays, and the test on unseen matches
    pr(f"\nH. When the stay is the right call: each stay in the danger spot read from the nearest stays of other groups of matches, set level with it. Matched on: " + ", ".join(DANGER_VARS))
    pr("   The reading is what staying was worth at like spots, in the chance of winning three minutes on, against holding what the team had: \"the stay pays\" where its 90% range lies above nothing, \"the stay")
    pr("   costs\" where it lies below, else no clear reading. Falling out cannot be set beside it: in the danger spot almost nobody does.")
    g["reading"] = o = {}
    if len(S) < 2 * MIN_PLAYS: pr(f"   Too few stays ({len(S)}) for like spots."); danger_calls(X, M, g, pr, D); return
    for c in S: c["call"] = "stayed"
    s_ = Scenario(S); s_.names = list(DANGER_VARS); K_ = MIN_PLAYS; o["K"] = K_
    pred = []
    for i in range(len(S)):
        j = s_.near(i, "stayed", K_, True)
        if len(j) < MIN_PLAYS or len(set(s_.rid[j].tolist())) < MIN_MATCHES: pred.append(None); continue
        mu, se, _, _ = s_.level(i, j, "stayed", "180"); pred.append((mu, mu - Z * se, mu + Z * se))
    R_ = [dict(c, pred=p_[0], read="the stay pays" if p_[1] > 0 else "the stay costs" if p_[2] < 0 else "no clear reading") for c, p_ in zip(S, pred) if p_ is not None]
    o["read"] = dict(collections.Counter(r["read"] for r in R_)); o["stays"] = len(R_)
    pr(f"   Of {len(R_)} stays, from the {K_} nearest: " + ", ".join(f"{k} {v}" for k, v in collections.Counter(r["read"] for r in R_).most_common()))
    pr(f"     {'':28} {'stays':>5}  {'one dies':>8}  {'two or more within 60 s':>23}  {'what the stay then did (win pts)':>32}  {'started at':>10}")
    for k in ("the stay pays", "no clear reading", "the stay costs"):
        V = [r for r in R_ if r["read"] == k]
        if not V: continue
        o[k] = {"stays": len(V), "one dies": 100 * mn(V, "died"), "two or more within 60 s": 100 * mn(V, "two_60"), "win points": float(np.mean([r["v"]["180"] for r in V])), "started at": mn(V, "chance")}
        pr(f"     {k:28} {len(V):5}  {100 * mn(V, 'died'):7.0f}%  {100 * mn(V, 'two_60'):22.0f}%  {np.mean([r['v']['180'] for r in V]):+32.1f}  {mn(V, 'chance'):9.0f}%")
    # the test: does the reading, made without a stay's own group of matches, tell the stays that went badly from those that went well?
    cut = float(np.percentile([r["pred"] for r in R_], 100 / 3)); o["worst_third_under"] = cut
    res_ = {"checks": g["checks"]}
    worst, rest = (lambda r: r["pred"] < cut), (lambda r: True)
    pr(f"   The test on matches the reading never saw: the third of the stays it reads worst (staying worth under {cut:+.1f} points at like spots) against the rest")
    _reading(pr, res_, R_, "T1 the stays read worst are worse off three minutes on", worst, rest, -1, lambda r: r["v"]["180"], "read worst", "the rest", unit=" points")
    _reading(pr, res_, R_, "T2 ... and lose a player to the res more often", worst, rest, +1, lambda r: r["died"], "read worst", "the rest")
    _reading(pr, res_, R_, "T3 ... and lose two or more within 60 s more often", worst, rest, +1, lambda r: r["two_60"], "read worst", "the rest")
    top = sorted(R_, key=lambda r: r["pred"])[:12]
    o["read_worst"] = [{"rid": r["rid"], "team": r["team"], "t": r["t"] + RES_READ, "worth": r["pred"], "deaths": r["deaths"], "deaths_60": r["deaths_60"], "then": r["v"]["180"]} for r in top]
    pr("   The stays read worst, to look at (what staying was worth at like spots; who died; what the stay then did):")
    for r in top:
        m = M[r["rid"]]
        pr(f"     {m['date']} {' v '.join(m['teams'])}, {m['map']}, {cl(m['length_s'] or 0)} long: {r['team']} at the res of {cl(r['t'] + RES_READ)}: read {r['pred']:+.1f}; {r['deaths']} die in 30 s, {r['deaths_60']} in 60 s; then {r['v']['180']:+.1f}   https://gvg.report/report/{r['rid']}#map")
    # ---- the same spot 40 s before the res: who falls out of it
    P = [c for c in spot_cases(D, M) if c["danger"]]
    o["at_40_s"] = {"stayed": sum(1 for c in P if c["call"] == "stayed"), "fell out": sum(1 for c in P if c["call"] == "fell out")}
    pr(f"\n   Falling out of the danger spot (read 40 s before the res, R-601, R-605): {o['at_40_s']['stayed']} stayed through the res and {o['at_40_s']['fell out']} fell out before it: too few to say what falling out is worth there.")
    danger_calls(X, M, g, pr, D)


def base_res(path, out_json=None):
    """The base res (R-359, R-377), stage 1: a team in the enemy's base when their dead come back. Do the readings go with what any player knows, and what
    followed staying and leaving, as it fell. A report: it advises nothing ("staying costs more deaths than leaving" is not one of his truths, R-534: it is
    shown as it fell and never as a reading)."""
    D, M = load(path); B, P = prices(D, M)
    C, skipped = res_cases(D, M, B)
    lines, res = [], {"cases": len(C), "skipped": dict(skipped), "counts": {}, "checks": {}, "as_it_fell": {}}
    pr = lambda x="": (lines.append(x), print(x))
    pr(f"The base res, stage 1, on {len(M)} matches: {len(C)} times a team is in the enemy's base at their base res, in {len({c['rid'] for c in C})} matches, each read from its own side"
       + "".join(f"; set aside, {k}: {v}" for k, v in skipped.most_common() if v))
    pr("\nA. How many, by what the team did and how many of theirs came back")
    for call in RES_CALLS:
        X = [c for c in C if c["call"] == call]; res["counts"][call] = {"cases": len(X), "matches": len({c["rid"] for c in X})}
        pr(f"   {call:24} {len(X):4} in {len({c['rid'] for c in X}):3} matches; " + ", ".join(f"{b} {sum(1 for c in X if c['back_band'] == b)}" for b in RES_BACK)
           + ("" if call != RES_CALLS[0] else f"; outnumbered after it {sum(1 for c in X if c['outnumbered'])}"))
    S = [c for c in C if c["call"] == RES_CALLS[0]]
    pr(f"\nB. The readings, on teams that stayed through the res ({len(S)}). Dies = a player of those in their base dies in the 30 s after the res.")
    rd = lambda *a, **k: _reading(pr, res, S, *a, **k)
    rd("B1 outnumbered after the res, a player dies more often than not outnumbered", lambda c: bool(c["outnumbered"]), lambda c: not c["outnumbered"], +1, lambda c: c["died"], "outnumbered", "not outnumbered")
    rd("B2 three or more coming back, a player dies more often than with one", lambda c: c["back"] >= 3, lambda c: c["back"] <= 1, +1, lambda c: c["died"], "three or more back", "one back")
    pr("   Not a reading: staying against leaving. Which teams leave follows the spot (a team that is losing the base leaves), and he took it off the known truths (R-534).")
    pr("   Not a reading either: how many come back. Three or more of theirs come back where three or more have just been killed, so it marks a team that is winning the base")
    pr("   (tried as a reading on 2026-11-22: net kills 90 s on ran +2.1 the other way).")
    # His picture of the danger (R-589): "the real danger is just dying to base res ... staying in range in a dangerous position when the enemy team bases so your
    # players are low on energy and health and you have NPCs on you, and the team base reses at pretty much full strength and kills your players". Health is in
    # the replay and energy is not; "in range" is read as right inside (the pit or the base, not at a door).
    H = [c for c in S if c["health"] is not None]
    rd = lambda *a, **k: _reading(pr, res, H, *a, **k)
    rd("B3 a team low on health as the res lands (its players in the base under 85% between them) loses a player more often", lambda c: c["health"] < RES_LOW, lambda c: c["health"] >= RES_LOW, +1, lambda c: c["died"], "low on health", "not low")
    rd("B4 the same team loses two or more more often", lambda c: c["health"] < RES_LOW, lambda c: c["health"] >= RES_LOW, +1, lambda c: c["deaths"] >= 2, "low on health", "not low")
    rd("B5 four or more right inside with four or more coming back, a player dies more often than otherwise", lambda c: c["inside"] >= 4 and c["back"] >= 4, lambda c: not (c["inside"] >= 4 and c["back"] >= 4), +1, lambda c: c["died"], "four inside, four back", "otherwise")
    rd("B6 with three or more pit NPCs alive a player dies more often than with two or fewer", lambda c: c["pit_npcs"] >= 3, lambda c: c["pit_npcs"] < 3, +1, lambda c: c["died"], "three or more NPCs", "two or fewer")
    pr(f"\n   The stays by how the players in the base stand as the res lands ({len(H)}): how often one of them dies in the 30 s after, and two or more")
    res["by_health"] = o = {}
    def hrow(label, X):
        if not X: return
        o[label] = {"cases": len(X), "matches": len({c["rid"] for c in X}), "one dies": 100 * float(np.mean([c["died"] for c in X])), "two or more die": 100 * float(np.mean([c["deaths"] >= 2 for c in X]))}
        pr(f"     {label:62} {len(X):4} in {len({c['rid'] for c in X}):3} matches; one dies {o[label]['one dies']:3.0f}%; two or more {o[label]['two or more die']:3.0f}%" + ("   (under the floor)" if len(X) < MIN_PLAYS else ""))
    hrow("every stay", H)
    for lo, hi in ((0, 70), (70, 85), (85, 95), (95, 101)): hrow(f"health between them {lo} to {min(hi, 100)}%", [c for c in H if lo <= c["health"] < hi])
    hrow("low on health, four or more right inside, four or more coming back", [c for c in H if c["health"] < RES_LOW and c["inside"] >= 4 and c["back"] >= 4])
    hrow("not low, four or more right inside, four or more coming back", [c for c in H if c["health"] >= RES_LOW and c["inside"] >= 4 and c["back"] >= 4])
    worst = sorted((c for c in H if c["deaths"] >= 2), key=lambda c: -c["deaths"])
    res["two_or_more_die"] = [{"rid": c["rid"], "team": c["team"], "t": c["t"] + 20, "deaths": c["deaths"], "health": c["health"], "inside": c["inside"], "back": c["back"], "pit_npcs": c["pit_npcs"]} for c in worst]
    pr(f"\n   The stays where two or more die of it ({len(worst)}), to look at:")
    for c in worst[:14]:
        pr(f"     {M[c['rid']]['date']} {' v '.join(M[c['rid']]['teams'])}, {M[c['rid']]['map']}: {c['team']} at the res of {cl(c['t'] + 20)}, {c['deaths']} die; health {c['health']}%, {c['inside']} right inside of {c['attackers']}, {c['back']} coming back, {c['pit_npcs']} pit NPCs alive   https://gvg.report/report/{c['rid']}#map")
    extra = (("one of them dies", lambda V: 100 * float(np.mean([c["died"] for c in V])), lambda v: f"{v:15.0f}%"), ("job met", lambda V: 100 * float(np.mean([c["met"] for c in V])), lambda v: f"{v:6.0f}%"))
    head = _fell_head((("one of them dies", 16), ("job met", 7)))
    pr("\nC. As it fell, from the side of the team in their base, 90 s on (win points also 180 s on): a description set against no like spot; who stays follows the spot")
    pr("   started at = its chance of winning 20 s before the res (stayed) or when it leaves; one of them dies = of the players in their base, in the 30 s after the res;")
    pr("   they lose one, we lose one = a death anywhere on the map in the 90 s; net NPCs = theirs lost less ours.")
    for b in RES_BACK:
        X = [c for c in C if c["back_band"] == b]
        if not X: continue
        pr(f"\n   {b[0].upper() + b[1:]} ({len(X)})"); pr(head); o = res["as_it_fell"][b] = {}
        _fell(pr, o, "stayed, not outnumbered after it", [c for c in X if c["call"] == RES_CALLS[0] and not c["outnumbered"]], extra)
        _fell(pr, o, "stayed, outnumbered after it", [c for c in X if c["call"] == RES_CALLS[0] and c["outnumbered"]], extra)
        _fell(pr, o, "left before the res", [c for c in X if c["call"] == RES_CALLS[1]], extra)
    danger_report(D, M, C, res, pr)
    if out_json: json.dump(res, open(out_json, "w"), indent=1, default=float)
    return res


OPEN_FLAG = ("brings its first flag up and caps it", "brings it up and holds it at the stand, then caps", "brings it up and does not cap it", "brings no flag and sends a player back for it", "brings no flag")
OPEN_MATCHUP = ("8 v 8", "8 v 7: they leave a player back", "7 v 8: we leave a player back", "7 v 7: each leaves a player back", "a split from the gates, either team", "other")
OPEN_SPLIT_BY = 180                              # a split "at the opening" for the report: told in the first three minutes
OPEN_LINES = ("frontline", "midline", "backline")
_stem = lambda role: re.sub(r"\s+(\d+|[AB])$", "", role)


RESP_MIN, RESP_SHARE = 5, 0.35                    # a guild has a usual split response where one player is sent to five or more splits and to 35% or more of those it answers (Claude's draft)
OPEN_EARLY_BY = 180                              # a player "sent back before a cap" turned for home inside the first three minutes


def usual_responder(D, monks=True):
    """Each guild's usual split response (R-590, his fourth point: "their usual split response character (e.g. a mes/a)"), as he defines it (R-593): "the
    player most often sent from the main team, leaving out the runner. It's usually Mes/A or Necro or Ele (or 8 monk as we know)". Measured, not named by
    build: over every stored match, the player the guild most often sends first to a split (one or two first defenders: a collapse or a team coming home
    names nobody), the players who ran that team's flags in the match left out (whoever ran most of them, and anyone who ran two in five or more). Monks
    count (the 8 Monk is one of his). A guild has one where that player was sent to RESP_MIN or more splits and RESP_SHARE or more of those counted.
    Returns {guild: player} and the counts behind it. `monks=False`: the same with the monks left out, the player other than a monk most often sent: by his
    definition the answer is the 8 Monk for nearly every guild, and his fourth point on the opening ("a flag on their usual split response character (e.g. a
    mes/a)") is about a player who can come up with the flag in hand; shown beside it until he says which he means."""
    runner, first, G = {}, {}, collections.defaultdict(collections.Counter)
    for p in D["plays"]:
        if p["play"] != "opening": continue
        if "runners" not in p.get("open", {}): raise ValueError(f"opening play {p['id']} carries no record of who ran the flags: run moments.py all again on this engine (R-460)")
        runs = collections.Counter()
        for r, n in p["open"]["runners"].items(): runs[_stem(r)] += n
        top = max(runs.values(), default=0)
        runner[(p["rid"], p["tm"])] = {r for r, n in runs.items() if n == top or n >= 0.4 * sum(runs.values())}
    for p in sorted((p for p in D["plays"] if p["play"] == "split" and p["side"] == "defender"), key=lambda p: p["t0"]):
        if not p.get("who") or p.get("call") in ("no answer", "part-run", None): continue
        first.setdefault((p["rid"], p["tm"], (p.get("split") or {}).get("id")), p)
    for p in first.values():
        if len(p["who"]) > 2: continue
        for r in p["who"]:
            if _stem(r) not in runner.get((p["rid"], p["tm"]), ()) and (monks or not ("Monk" in r or "Prot" in r)): G[p["team"]][_stem(r)] += 1
    return {g: c.most_common(1)[0][0] for g, c in G.items() if c.most_common(1)[0][1] >= RESP_MIN and c.most_common(1)[0][1] >= RESP_SHARE * sum(c.values())}, G


OPEN_OUT = (("flags 3:00", "lead180", "{:+10.2f}"), ("flags 5:00", "lead300", "{:+10.2f}"), ("net kills 3:00", "kills180", "{:+14.2f}"), ("net kills 5:00", "kills300", "{:+14.2f}"),
            ("net NPCs 5:00", "npcs300", "{:+13.2f}"), ("boosts 2:00, 4:00", "boosts300", "{:+17.2f}"), ("win pts 5:00", "v300", "{:+12.1f}"), ("win pts 8:00", "v480", "{:+12.1f}"))
OPEN_MAIN = (("flags at 5:00", "lead300", " flags", 1), ("net kills by 5:00", "kills300", " kills", 1), ("NPCs by 5:00", "npcs300", " NPCs", 1), ("the boosts of 2:00 and 4:00", "boosts300", " boosts", 1),
             ("chance of winning at 5:00", "v300", " points", 0), ("chance of winning at 8:00", "v480", " points", 0))      # what a call is judged on (his answer of 2026-11-22: "The main thing is flag advantage and kills; then to smaller extent boost and winning at 5:00 and 8:00"; the NPCs are his "ability to defend splits (so NPCs lost)")
OPEN_VARS = ("strength gap", "the hall's flag run, seconds", "our first flag on a frontliner", "our first flag on a midline player", "their first flag on a frontliner", "their first flag on a midline player")
GATES = ("all eight to the stand", "a split from the gates", "a player back at the flag spawn for the next flag", "other (players kept at home, mostly against a split)")


def opening_cases(D, M, B):
    """One case a team's opening (R-520, R-541, R-590), from its own side: what it showed the other team at the gates (players at the stand, a split, a player
    left back, a flag or none and on whom) and what the other team showed it; who capped first, and whether it sent a player back for its next flag before
    anybody had capped; and what stood 3, 5 and 8 minutes from the gates: flags, kills, NPCs, boosts, and the chance of winning priced without its match.
    Every result but the chance of winning is also kept set level on the strength gap (`_lv`: less what the gap gives on its own, a straight line over every
    opening), since the stronger team picks its opening too."""
    out, skipped, (resp, _), early = [], collections.Counter(), usual_responder(D, monks=False), collections.defaultdict(list)      # the player other than a monk (R-598)
    for p in D["plays"]:
        if p["play"] == "split" and p["side"] == "attacker" and p["t0"] <= OPEN_SPLIT_BY: early[(p["rid"], p["tm"])].append(p["t0"])
    for p in D["plays"]:
        if p["play"] != "opening": continue
        if "meet" not in p.get("open", {}) or "480" not in p["open"].get("later", {}): raise ValueError(f"opening play {p['id']} carries no record of the next flag or of 8:00: run moments.py all again on this engine (R-460)")
        c = _told(p, M, B)
        if c is None: skipped["no winner recorded, or the flag lead not read"] += 1; continue
        m, o, f = M[p["rid"]], p["open"], p["beside"]["flag"]; th, tf, lt = o["their"], o["their_flag"], o["later"]
        st, gap, beta, won = p["at_told"]["state"], m["gap"][p["team"]], B[m["fold"]], float(m["winner"] == p["team"])
        mine, theirs = p["beside"]["first_cap"], o["their_first_cap"]
        flag = (OPEN_FLAG[1] if f["how"] == "captured" and (f.get("held_s") or 0) >= 15 else OPEN_FLAG[0] if f["how"] == "captured" else OPEN_FLAG[2]) if f["brought"] else OPEN_FLAG[3] if f.get("sent_back") else OPEN_FLAG[4]
        mu = (OPEN_MATCHUP[4] if o["split"] or th["split"] else OPEN_MATCHUP[0] if (o["stand"], th["stand"]) == (8, 8) else OPEN_MATCHUP[1] if (o["stand"], th["stand"]) == (8, 7)
              else OPEN_MATCHUP[2] if (o["stand"], th["stand"]) == (7, 8) else OPEN_MATCHUP[3] if (o["stand"], th["stand"]) == (7, 7) else OPEN_MATCHUP[5])
        at = lambda h, fn: None if lt[h]["ended"] else fn(lt[h])
        a180 = p["at_told"]["after"]["180"]
        def priced(h):
            if lt[h]["ended"]: return 100 * (won - c["p0"])
            x = position(st, lt[h], gap, True)
            if x is None: return None
            return 100 * ((_model_at(p["rid"], p["team"], c["_at"] + int(h)) if "_at" in c else chance(beta, x)) - c["p0"])
        caps = [x for x in (mine, theirs) if x is not None]; cap0 = min(caps) if caps else None
        sent = lambda n: bool(n and not n["left"] and n["off"] > o["meet"] and n["off"] <= OPEN_EARLY_BY and (cap0 is None or n["off"] < cap0))      # turned for home after the teams met and before either had capped
        capped_first = mine is not None and (theirs is None or mine < theirs)
        team_id = (p["rid"], p["tm"])
        mine_resp = resp.get(p["team"]) if resp.get(p["team"]) in {_stem(r) for v in o["roles"].values() for r in v} else None      # the guild's usual split response, where that player is in this line-up
        their_tag = next(t for t in m["teams"] if t != p["team"])
        their_resp = resp.get(their_tag) if resp.get(their_tag) in {_stem(r) for v in o["their_roles"].values() for r in v} else None
        gates = GATES[1] if o["split"] else GATES[0] if o["stand"] == 8 else GATES[2] if o["waits"] and o["stand"] == 7 else GATES[3]
        c.update(their_held=bool(tf["brought"] and (tf.get("held_s") or 0) >= 15), gates=gates)
        c["v"].update({"300": priced("300"), "480": priced("480")})
        c.update(flag=flag, brought=bool(f["brought"]), their_brought=bool(tf["brought"]), matchup=mu, stand=o["stand"], their_stand=th["stand"], line=f.get("line") if f["brought"] else None,
                 their_line=tf.get("line") if tf["brought"] else None, held=bool(f["brought"] and (f.get("held_s") or 0) >= 15), handed=bool(f["brought"] and len(f["by"]) > 1),
                 lost=bool(f["brought"] and f["how"] not in ("captured", "not run")), first_cap=mine, their_first_cap=theirs, both_capped=mine is not None and theirs is not None,
                 capped_first=capped_first, sent_back=sent(o["next"]), their_sent_back=sent(o["their_next"]), meet=o["meet"],
                 lead180=None if a180["ended"] else a180["lead_change"], lead300=at("300", lambda x: x["lead_change"]),
                 kills180=None if a180["ended"] else a180["deaths"][1] - a180["deaths"][0], kills300=at("300", lambda x: x["deaths"][1] - x["deaths"][0]),
                 npcs300=at("300", lambda x: x["npcs"][1] - x["npcs"][0]), npcs_lost300=at("300", lambda x: x["npcs"][0]), boosts300=at("300", lambda x: x["boosts"][0] - x["boosts"][1]),
                 first_boost=None if a180["ended"] else a180["boosts"][0] - a180["boosts"][1],
                 lose300=at("300", lambda x: x["deaths"][0] > 0), kill300=at("300", lambda x: x["deaths"][1] > 0), v300=c["v"]["300"], v480=c["v"]["480"],
                 first_kill=None if not o.get("first_death") or o["first_death"][0] > 300 else o["first_death"][1] == "their",
                 responder=mine_resp, their_responder=their_resp, on_responder=bool(f["brought"] and f["by"] and mine_resp and _stem(f["by"][0]) == mine_resp),
                 their_on_responder=bool(tf["brought"] and tf["by"] and their_resp and _stem(tf["by"][0]) == their_resp),
                 they_split=bool(early[(p["rid"], 3 - p["tm"])]), we_split=bool(early[team_id]), by=f["by"], won=won, gap=gap, fold=m["fold"], run_s=m["run_s"])
        out.append(c)
    for _, k, _ in OPEN_OUT:                                               # each hard result set level on the strength gap
        if k.startswith("v"):
            for c in out: c[k + "_lv"] = c[k]
            continue
        X = [c for c in out if c[k] is not None]
        b = float(np.polyfit([c["gap"] for c in X], [float(c[k]) for c in X], 1)[0]) if len(X) > 30 else 0.0
        for c in out: c[k + "_lv"] = None if c[k] is None else float(c[k]) - b * c["gap"]
    return out, skipped


def _open_cmp(pr, o, X, label, f, g, fa, ga):
    """One call against another, from the side of the team that makes it, on what he judges an opening by: each result set level on the strength gap, the
    difference with its 90% range over whole matches. A reading; `clear` where the range lies to one side of nothing."""
    na, nb = sum(1 for c in X if f(c)), sum(1 for c in X if not f(c) and g(c))
    ra, rb = len({c["rid"] for c in X if f(c)}), len({c["rid"] for c in X if not f(c) and g(c)})
    low = min(na, nb) < MIN_PLAYS or min(ra, rb) < MIN_MATCHES
    pr(f"   {label}: {fa} ({na} in {ra} matches) against {ga} ({nb} in {rb})" + ("   UNDER THE FLOOR of 30 plays and 15 matches a side: as it fell, no reading" if low else ""))
    r = o[label] = {"first": fa, "second": ga, "n": [na, nb], "matches": [ra, rb], "under_the_floor": bool(low), "results": {}}
    if not na or not nb: return r
    for name, k, unit, lv in OPEN_MAIN:
        Y = [c for c in X if c[k + "_lv"] is not None and (f(c) or g(c))]
        for c in Y: c["_y"] = c[k + "_lv"]
        d, lo, hi, a_, b_ = _num_range(Y, f, g)
        if d is None or lo is None: continue
        word = "no reading" if low else "better" if lo > 0 else "worse" if hi < 0 else "no clear difference"
        r["results"][name] = {"difference": float(d), "range": [float(lo), float(hi)], "n": [a_, b_], "reads": word}
        fm = (lambda v: f"{v:+.1f}") if unit == " points" else (lambda v: f"{v:+.2f}")
        pr(f"      {name:30} {fm(d)}{unit} ({fm(lo)} to {fm(hi)})   {word}")
    return r


def _open_scenario(C, call):
    """The cases of one opening spot laid out for like spots (R-538), matched on what a team knows at the gates (OPEN_VARS): there is no minute before an
    opening, so strength, the hall and on whom each first flag came up are what a call can be set level on."""
    V = []
    for c in C:
        k = call(c)
        if k is None or c["v300"] is None or c["v480"] is None: continue
        V.append(dict(c, call=k, more=None, pre=None, x=[c["gap"], c["run_s"], float(c["line"] == "frontline"), float(c["line"] == "midline"), float(c["their_line"] == "frontline"), float(c["their_line"] == "midline")]))
    if len(V) < 2 * MIN_PLAYS: return None
    s = Scenario(V); s.names = list(OPEN_VARS)
    for H in ("300", "480"): s.v[H] = s.y[H] = np.array([c["v"][H] for c in V], float)
    return s


def opening_report(path, out_json=None):
    """The opening (R-520, R-590, R-596), set out on the seven decisions he passed (R-611): who goes where from the gates; whether to bring the first flag up
    and on whom; at the stand, cap or hold; hand the flag to another player; send a player back for the next flag before anyone has capped; split, or answer
    a split, in the first 3:00; and what to do with a flag when they bring none. For each: what teams do, by what they can see of the other team, and what
    followed the call, judged on flags and kills first, then the boosts and the chance of winning at 5:00 and 8:00, with the NPCs, set level on strength.
    Who caps first, and whether anybody caps, is what two teams' choices come to and is never a call (R-608): it is kept only among the readings. Like spots
    and the test on unseen matches where teams divide. A report: nothing in it is advice until that test shows a gain."""
    D, M = load(path); B, P = prices(D, M)
    C, skipped = opening_cases(D, M, B)
    resp, RG = usual_responder(D, monks=False)
    lines, res = [], {"cases": len(C), "skipped": dict(skipped), "decisions": {}, "checks": {}, "as_it_fell": {}, "calls": {}}
    pr = lambda x="": (lines.append(x), print(x))
    mean = lambda V, k: float(np.mean([c[k] for c in V if c[k] is not None] or [0.0]))
    pct = lambda V, f: 100 * float(np.mean([bool(f(c)) for c in V])) if V else 0.0
    pr(f"The opening (R-590, R-596, R-611), on {len(M)} matches: {len(C)} openings in {len({c['rid'] for c in C})} matches, each team's read from its own side"
       + "".join(f"; set aside, {k}: {v}" for k, v in skipped.most_common() if v))
    NS = [c for c in C if c["matchup"] != OPEN_MATCHUP[4]]                 # no split from the gates by either team
    U = [c for c in NS if c["brought"]]                                    # ... and a first flag brought up: the openings in which a team stands at the stand with its flag
    E8 = [c for c in U if c["stand"] == 8]
    N = [c for c in C if c["brought"] and not c["their_brought"]]
    K = [c for c in C if c["their_brought"] and c["their_responder"] and c["matchup"] != OPEN_MATCHUP[4]]
    K2 = [c for c in C if c["brought"] and c["responder"] and c["matchup"] != OPEN_MATCHUP[4]]
    sees = (("8 v 8", OPEN_MATCHUP[0]), ("eight against seven (they have a player back)", OPEN_MATCHUP[1]), ("seven against eight (we have a player back)", OPEN_MATCHUP[2]), ("7 v 7 (each has a player back)", OPEN_MATCHUP[3]))
    dd = res["decisions"]
    pr("\nA. The seven decisions, and what teams do")
    pr("   1. Who goes where from the gates (before a team has seen the other)")
    dd["1 from the gates"] = {g_: sum(1 for c in C if c["gates"] == g_) for g_ in GATES}
    for g_ in GATES: pr(f"      {g_:56} {dd['1 from the gates'][g_]:4}  {pct(C, lambda c: c['gates'] == g_):3.0f}%")
    pr("   2. Whether to bring the first flag up, and on whom (frontline = warriors, dervishes, melee assassins; midline = the rest but monks)")
    dd["2 the first flag"] = {"brings one": pct(C, lambda c: c["brought"]), **{ln: sum(1 for c in C if c["line"] == ln) for ln in OPEN_LINES}, "none": sum(1 for c in C if not c["brought"])}
    pr(f"      brings one {pct(C, lambda c: c['brought']):.0f}%: " + ", ".join(f"on a {ln} player {pct(C, lambda c: c['line'] == ln):.0f}%" for ln in OPEN_LINES) + f"; none {pct(C, lambda c: not c['brought']):.0f}%")
    pr(f"   3. At the stand: cap or hold (a first flag brought up and no split from the gates, {len(U)}; hold = the flag in hand at the stand 15 s or more before it is capped)")
    dd["3 cap or hold"] = o3 = {"all": {"openings": len(U), "holds": pct(U, lambda c: c["held"])}}
    pr(f"      {'all of them':56} {len(U):4}  holds {pct(U, lambda c: c['held']):3.0f}%")
    for lab, mu in sees:
        X = [c for c in U if c["matchup"] == mu]; o3[lab] = {"openings": len(X), "holds": pct(X, lambda c: c["held"])}
        pr(f"      {lab:56} {len(X):4}  holds {pct(X, lambda c: c['held']):3.0f}%")
    for ln in OPEN_LINES:
        X = [c for c in E8 if c["line"] == ln]; o3[f"eight at the stand, flag on a {ln} player"] = {"openings": len(X), "holds": pct(X, lambda c: c["held"])}
        pr(f"      {'eight at the stand, the flag on a ' + ln + ' player':56} {len(X):4}  holds {pct(X, lambda c: c['held']):3.0f}%")
    pr(f"   4. Hand the flag to another player ({len(U)})")
    dd["4 hand it on"] = o4 = {"all": pct(U, lambda c: c["handed"])}
    pr(f"      {'all of them':56} {len(U):4}  hands it on {pct(U, lambda c: c['handed']):3.0f}%")
    for ln in OPEN_LINES:
        X = [c for c in E8 if c["line"] == ln]; o4[f"eight at the stand, flag on a {ln} player"] = pct(X, lambda c: c["handed"])
        pr(f"      {'eight at the stand, the flag on a ' + ln + ' player':56} {len(X):4}  hands it on {pct(X, lambda c: c['handed']):3.0f}%")
    pr(f"   5. Send a player back for the next flag before anyone has capped ({len(NS)}, no split from the gates)")
    dd["5 send a player back"] = o5 = {"all": pct(NS, lambda c: c["sent_back"])}
    pr(f"      {'all of them':56} {len(NS):4}  sends one back {pct(NS, lambda c: c['sent_back']):3.0f}%")
    for lab, mu in sees:
        X = [c for c in NS if c["matchup"] == mu]; o5[lab] = pct(X, lambda c: c["sent_back"])
        pr(f"      {lab:56} {len(X):4}  sends one back {pct(X, lambda c: c['sent_back']):3.0f}%")
    pr(f"   6. Split, or answer a split, in the first 3:00 ({len(C)})")
    dd["6 a split"] = {"splits": pct(C, lambda c: c["we_split"]), "is split on": pct(C, lambda c: c["they_split"])}
    pr(f"      a team splits in the first 3:00 in {pct(C, lambda c: c['we_split']):.0f}% of openings and is split on in {pct(C, lambda c: c['they_split']):.0f}%. The answer to a split is the split family's (`cases.py splits`).")
    kinds = collections.Counter(resp.values()); res["responders"] = kinds.most_common()
    pr(f"      The usual split response (R-593, R-598: the player other than a monk most often sent from the main team, the runner left out), for the {len(resp)} guilds that have one: " + ", ".join(f"{k} {n}" for k, n in kinds.most_common())
       + f". A first flag came up on that player {sum(1 for c in K2 if c['on_responder'])} times in {len(K2)}.")
    pr(f"   7. They bring no flag and we bring one ({len(N)})")
    dd["7 no flag against us"] = {"caps inside 15 s": sum(1 for c in N if c["flag"] == OPEN_FLAG[0]), "holds 15 s or more, then caps": sum(1 for c in N if c["flag"] == OPEN_FLAG[1]), "never caps it": sum(1 for c in N if c["flag"] == OPEN_FLAG[2])}
    pr("      " + ", ".join(f"{k} {v}" for k, v in dd["7 no flag against us"].items()))
    F = [c for c in C if c["brought"] and c["their_brought"] and c["both_capped"] and c["matchup"] != OPEN_MATCHUP[4]]
    pr(f"\nB. The readings: what any player knows of the opening, checked. Who caps first is no call (R-608: \"Nobody capping is no one's decision\"): N1 to N4 say only what follows it ({len(F)} openings where both capped, no split from the gates)")
    rd = lambda X, *a, **k: _reading(pr, res, X, *a, **k)
    sec, fst = (lambda c: not c["capped_first"]), (lambda c: c["capped_first"])
    rd([c for c in F if c["lead180"] is not None], "N1 the team that caps second is better off in flags at 3:00 than the team that caps first (F25)", sec, fst, +1, lambda c: c["lead180"], "caps second", "caps first", unit=" flags")
    rd([c for c in F if c["lead300"] is not None], "N2 the same at 5:00", sec, fst, +1, lambda c: c["lead300"], "caps second", "caps first", unit=" flags")
    rd([c for c in F if c["kills300"] is not None], "N3 the team that caps second is ahead in kills at 5:00", sec, fst, +1, lambda c: c["kills300"], "caps second", "caps first", unit=" kills")
    rd([c for c in F if c["kills300"] is not None], "N3b ... counted as ahead or behind, so that a wipe is one game and not eight kills (ahead +1, level 0, behind -1)", sec, fst, +1, lambda c: float(np.sign(c["kills300"])), "caps second", "caps first", unit=" (share ahead less share behind)")
    rd([c for c in F if c["boosts300"] is not None], "N4 the team that caps second takes more of the boosts of 2:00 and 4:00", sec, fst, +1, lambda c: c["boosts300"], "caps second", "caps first", unit=" boosts")
    rd(C, "N5 a team with all eight at the stand caps second more often against seven than against eight", lambda c: c["matchup"] == OPEN_MATCHUP[1], lambda c: c["matchup"] == OPEN_MATCHUP[0], +1, lambda c: not c["capped_first"], "8 v 7", "8 v 8")
    rd(U, "N5b ... and holds its flag more often", lambda c: c["matchup"] == OPEN_MATCHUP[1], lambda c: c["matchup"] == OPEN_MATCHUP[0], +1, lambda c: c["held"], "8 v 7", "8 v 8")
    V7 = [c for c in C if c["matchup"] in (OPEN_MATCHUP[0], OPEN_MATCHUP[2])]
    rd([c for c in V7 if c["first_boost"] is not None], "N12 a team that leaves a player back against eight takes the boost of 2:00 more often than a team in an 8 v 8 (ours less theirs)", lambda c: c["matchup"] == OPEN_MATCHUP[2], lambda c: True, +1, lambda c: c["first_boost"], "7 v 8", "8 v 8", unit=" boosts")
    rd([c for c in V7 if c["boosts300"] is not None], "N13 the same over the boosts of 2:00 and 4:00", lambda c: c["matchup"] == OPEN_MATCHUP[2], lambda c: True, +1, lambda c: c["boosts300"], "7 v 8", "8 v 8", unit=" boosts")
    rd([c for c in V7 if c["lose300"] is not None], "N14 a team that leaves a player back against eight loses a player in the first five minutes more often than a team in an 8 v 8", lambda c: c["matchup"] == OPEN_MATCHUP[2], lambda c: True, +1, lambda c: c["lose300"], "7 v 8", "8 v 8")
    rd(U, "N6 a first flag on a frontliner with a player left back is capped first more often than other first flags", lambda c: c["line"] == "frontline" and c["stand"] == 7, lambda c: True, +1, lambda c: c["capped_first"], "frontliner, one back", "other first flags")
    rd(E8, "N7 all eight at the stand: a first flag on a midline player is held more often than one on a frontliner", lambda c: c["line"] == "midline", lambda c: c["line"] == "frontline", +1, lambda c: c["held"], "on a midline", "on a frontliner")
    rd(E8, "N8 all eight at the stand: a first flag on a frontliner is handed to another player more often than one on a midline", lambda c: c["line"] == "frontline", lambda c: c["line"] == "midline", +1, lambda c: c["handed"], "on a frontliner", "on a midline")
    rd(U, "N9 a first flag that came up on a frontliner is lost before it is capped more often than one on a midline", lambda c: c["line"] == "frontline", lambda c: c["line"] == "midline", +1, lambda c: c["lost"], "on a frontliner", "on a midline")
    rd(K, "N15 a team splits in the first 3:00 more often where their first flag came up on their usual split response", lambda c: c["their_on_responder"], lambda c: True, +1, lambda c: c["we_split"], "their flag on their split response", "on another player")
    rd(K2, "N16 a team whose first flag came up on its own usual split response hands it to another player more often", lambda c: c["on_responder"], lambda c: True, +1, lambda c: c["handed"], "our flag on our split response", "on another player")
    head = f"     {'':62} {'cases':>5}  {'started at':>10}  {'holds':>6}  " + "  ".join(f"{n:>{len(fm.format(0))}}" for n, _, fm in OPEN_OUT) + f"  {'first kill':>10}  {'wins':>5}"
    def row(o, label, V):
        if not V: return
        r = {"cases": len(V), "matches": len({c["rid"] for c in V}), "started at": 100 * mean(V, "p0"), "holds": 100 * mean(V, "held"), **{n: mean(V, k) for n, k, _ in OPEN_OUT}, "first kill": 100 * mean(V, "first_kill"), "wins": 100 * mean(V, "won")}
        o[label] = r
        pr(f"     {label:62} {len(V):5}  {r['started at']:9.0f}%  {r['holds']:5.0f}%  " + "  ".join(fm.format(r[n]) for n, _, fm in OPEN_OUT) + f"  {r['first kill']:9.0f}%  {r['wins']:4.0f}%"
           + ("   (under the floor)" if len(V) < MIN_PLAYS or r["matches"] < MIN_MATCHES else ""))
    pr("\nC. As it fell, decision by decision: a description set against no like spot; the opening a team picks follows its build and its strength")
    pr("   started at = its chance of winning at the gates; flags = change in its flag lead from the gates; net kills = theirs dead less ours; net NPCs = theirs lost less ours; boosts = ours less")
    pr("   theirs; win pts = the change in its chance of winning by then, priced without its match; first kill = it takes the first kill of the game, where there is one by 5:00.")
    cm = lambda *a: _open_cmp(pr, res["calls"], *a)
    note = ("   A difference is between the teams that make the call and the teams that do not, their own opponents among them, who lose what they gain: it overstates the call's own gain by the",
            "   share of the others who faced it. The ranges are over whole matches and stand. A reading, never advice; under the floor of 30 plays and 15 matches a side it is shown as it fell.")
    pr("\nD. Is it the right call? Each decision from the side of the team that makes it, every result set level on the strength gap (an opening has no minute before it to test a call against).")
    for x in note: pr(x)
    pr("\n   1. From the gates"); pr(head); o = res["as_it_fell"]["1 from the gates"] = {}
    for g_ in GATES: row(o, g_, [c for c in C if c["gates"] == g_])
    for lab, mu in sees: row(o, "  " + lab, [c for c in C if c["matchup"] == mu])
    G3 = [c for c in C if c["gates"] in GATES[:3]]
    cm(G3, "from the gates: a split", lambda c: c["gates"] == GATES[1], lambda c: c["gates"] == GATES[0], "a split from the gates", "all eight to the stand")
    cm(V7, "from the gates: a player back against eight", lambda c: c["matchup"] == OPEN_MATCHUP[2], lambda c: True, "leaves a player back", "brings eight (8 v 8)")
    pr("\n   2. The first flag, and on whom (no split from the gates)"); pr(head); o = res["as_it_fell"]["2 the first flag"] = {}
    for ln in OPEN_LINES: row(o, f"brought up on a {ln} player", [c for c in NS if c["line"] == ln])
    row(o, "no flag brought up", [c for c in NS if not c["brought"]])
    cm(U, "the first flag: on a frontliner", lambda c: c["line"] == "frontline", lambda c: c["line"] == "midline", "on a frontliner", "on a midline player")
    cm(NS, "the first flag: bring none", lambda c: not c["brought"], lambda c: True, "brings no flag", "brings one")
    pr("\n   3. At the stand: cap or hold"); pr(head); o = res["as_it_fell"]["3 cap or hold"] = {}
    row(o, "holds 15 s or more", [c for c in U if c["held"]]); row(o, "caps without holding", [c for c in U if not c["held"]])
    for lab, mu in sees:
        row(o, f"  {lab}: holds", [c for c in U if c["matchup"] == mu and c["held"]]); row(o, f"  {lab}: does not", [c for c in U if c["matchup"] == mu and not c["held"]])
    cm(U, "at the stand: hold", lambda c: c["held"], lambda c: True, "holds 15 s or more", "caps without holding")
    for lab, mu in sees[:3]: cm([c for c in U if c["matchup"] == mu], f"{lab}: hold", lambda c: c["held"], lambda c: True, "holds 15 s or more", "caps without holding")
    cm([c for c in E8 if c["line"] == "midline"], "eight at the stand, the flag on a midline player: hold", lambda c: c["held"], lambda c: True, "holds 15 s or more", "caps without holding")
    cm([c for c in E8 if c["line"] == "frontline"], "eight at the stand, the flag on a frontliner: hold", lambda c: c["held"], lambda c: True, "holds 15 s or more", "caps without holding")
    bh = [c for c in U if c["held"] and c["their_held"]]; res["both_hold"] = {"openings": len(bh), "matches": len({c["rid"] for c in bh})}
    pr(f"   (Both teams hold in {len(bh)} openings of {len({c['rid'] for c in bh})} matches: there the two make the same call and what one gains the other loses.)")
    pr("\n   4. Hand the flag to another player"); pr(head); o = res["as_it_fell"]["4 hand it on"] = {}
    row(o, "hands it on", [c for c in U if c["handed"]]); row(o, "keeps it on the player who brought it", [c for c in U if not c["handed"]])
    cm(U, "hand the flag on", lambda c: c["handed"], lambda c: True, "hands it to another player", "keeps it")
    cm([c for c in E8 if c["line"] == "frontline"], "eight at the stand, the flag on a frontliner: hand it on", lambda c: c["handed"], lambda c: True, "hands it to another player", "keeps it on him")
    pr("\n   5. Send a player back for the next flag before anyone has capped"); pr(head); o = res["as_it_fell"]["5 send a player back"] = {}
    row(o, "sends one back", [c for c in NS if c["sent_back"]]); row(o, "does not", [c for c in NS if not c["sent_back"]])
    cm(NS, "send a player back before a cap", lambda c: c["sent_back"], lambda c: True, "sends a player back", "does not")
    cm([c for c in NS if c["matchup"] == OPEN_MATCHUP[1]], "eight against seven: send a player back too", lambda c: c["sent_back"], lambda c: True, "sends a player back", "does not")
    pr("\n   6. A split in the first 3:00"); pr(head); o = res["as_it_fell"]["6 a split"] = {}
    row(o, "we split in the first 3:00", [c for c in C if c["we_split"]]); row(o, "they split on us", [c for c in C if c["they_split"]]); row(o, "nobody splits", [c for c in C if not c["they_split"] and not c["we_split"]])
    row(o, "their flag on their usual split response", [c for c in K if c["their_on_responder"]]); row(o, "  and we split", [c for c in K if c["their_on_responder"] and c["we_split"]])
    cm(C, "split in the first 3:00", lambda c: c["we_split"], lambda c: True, "splits", "does not")
    cm(K, "their flag on their usual split response: split", lambda c: c["their_on_responder"] and c["we_split"], lambda c: c["their_on_responder"], "splits in the first 3:00", "does not")
    pr("\n   7. They bring no flag and we bring one"); pr(head); o = res["as_it_fell"]["7 no flag against us"] = {}
    row(o, "we cap ours inside 15 s of reaching the stand", [c for c in N if c["flag"] == OPEN_FLAG[0]]); row(o, "we hold ours 15 s or more, then cap", [c for c in N if c["flag"] == OPEN_FLAG[1]]); row(o, "we never cap it", [c for c in N if c["flag"] == OPEN_FLAG[2]])
    cm(N, "they bring no flag: cap ours at once", lambda c: c["flag"] == OPEN_FLAG[0], lambda c: True, "caps inside 15 s", "holds, or never caps")
    # ---- like spots and the test on unseen matches, only where teams divide
    pr("\nE. Like spots and the test on matches the advice never saw, only where teams divide (the floor of 30 plays and 15 matches a call). Matched on: " + ", ".join(OPEN_VARS))
    pr("   The advice for each opening comes from the other groups of matches; teams that matched it are set against those that did not, in the chance of winning at 5:00 and 8:00 and in how the match ended.")
    spots = (("3. at the stand with a flag, no split: hold it 15 s or more, or cap without holding", U, lambda c: "holds" if c["held"] else "does not hold"),
             ("3. eight at the stand with a flag: hold, or cap without holding", E8, lambda c: "holds" if c["held"] else "does not hold"),
             ("4. a first flag brought up, no split: hand it on or keep it", U, lambda c: "hands it on" if c["handed"] else "keeps it"),
             ("1. from the gates: a split, or all eight to the stand", G3, lambda c: "a split" if c["gates"] == GATES[1] else "eight to the stand" if c["gates"] == GATES[0] else None))
    res["like_spots"] = {}
    for name, X, call in spots:
        s_ = _open_scenario(X, call); o = res["like_spots"][name] = {}
        if s_ is None or len(s_.calls) < 2 or min(collections.Counter(s_.call.tolist()).values()) < MIN_PLAYS: pr(f"\n   {name}: too few of one call to set beside the other"); o["reads"] = "too few"; continue
        K_, _ = choose_k({name: s_}); o["K"] = K_; o["calls"] = dict(collections.Counter(s_.call.tolist()))
        pr(f"\n   {name} ({len(s_.C)}: " + ", ".join(f"{k} {n}" for k, n in collections.Counter(s_.call.tolist()).most_common()) + f"); the {K_} nearest cases of each call")
        for H, lab in (("300", "5:00"), ("480", "8:00")):
            ref, rows_ = s_.calls[0], []
            for i in range(len(s_.C)):
                r = s_.read(i, K_, False, H)
                if len(r["calls"]) == 2: a_ = next(a for a in r["calls"] if a != ref); rows_.append((r["calls"][a_]["worth"] - r["calls"][ref]["worth"], math.hypot(r["calls"][a_]["se"], r["calls"][ref]["se"])))
            if len(rows_) < MIN_PLAYS: pr(f"     at {lab}: too few spots with both calls round them"); continue
            mu_, se_ = float(np.mean([d_ for d_, _ in rows_])), float(np.mean([e_ for _, e_ in rows_])); lo, hi = mu_ - Z * se_, mu_ + Z * se_
            other = next(a for a in s_.calls if a != ref)
            o[f"worth {lab}"] = {"call": other, "against": ref, "worth": mu_, "range": [lo, hi], "reads": "better" if lo > 0 else "worse" if hi < 0 else "no clear difference"}
            pr(f"     at {lab}: \"{other}\" against \"{ref}\" at the same spot {mu_:+.1f} points ({lo:+.1f} to {hi:+.1f})   {o[f'worth {lab}']['reads']}")
            t = advice_test({name: s_}, K_, H); o[f"test {lab}"] = t
            adv = ", ".join(f"{a_} {n_}" for a_, n_ in sorted(t.get("advice", {}).items(), key=lambda q: -q[1]))
            if "v" not in t: pr(f"     the test at {lab}: clear advice in {t['rows']} of {len(s_.C)} [{adv}]: too few to call")
            else: pr(f"     the test at {lab}: clear advice in {t['rows']} of {len(s_.C)} ({adv}), matched {t['matched']}: {t['v']['effect']:+.1f} ({t['v']['range'][0]:+.1f} to {t['v']['range'][1]:+.1f}) {t['v']['verdict']}; "
                     f"in how the match ended {t['end']['effect']:+.1f} ({t['end']['range'][0]:+.1f} to {t['end']['range'][1]:+.1f})")
    if out_json: json.dump(res, open(out_json, "w"), indent=1, default=lambda x: float(x) if isinstance(x, (np.floating, np.integer)) else str(x))
    return res


HAND_UP = 0.35                                    # up on flags, for his first point: the tally of R-408 half a flag or more ahead at the pickup (`common.LEAD_HALF`)
HAND_HOLD_S = 15                                 # a held flag: in hand at the stand this long before it is capped (`common.HOLD_S`)
HOLD_GROUPS = ("the stand mesmer", "the Mes/A", "another midline player", "a frontliner", "a monk")


def _hold_group(role, line):
    r = role or ""
    return HOLD_GROUPS[0] if r.startswith("Stand Mes") else HOLD_GROUPS[1] if r.startswith("Mes/A") else HOLD_GROUPS[3] if line == "frontline" else HOLD_GROUPS[4] if line == "backline" else HOLD_GROUPS[2]


def hand_cases(D, M, B):
    """The flag lives and the put-downs of `jobs.flag_hands` (R-620), each priced at the second it is read from, without its match."""
    lives, puts, holds, skipped = [], [], [], collections.Counter()
    for rid, v in D["flag_cost"].items():
        if "flag_hands" not in (v or {}): raise ValueError(f"match {rid} carries no record of its flags' put-downs: run moments.py all again on this engine (R-460)")
        L = sorted(v["flag_hands"]["lives"], key=lambda x: x["t0"])
        for x in L:
            c = _told(dict(x, rid=rid), M, B)
            if c is None: skipped["a flag life: no winner recorded, or the flag lead not read"] += 1; continue
            nxt = next((y for y in L if y["tm"] == x["tm"] and y["t0"] > x["t0"]), None)
            c.update({k: x[k] for k in ("tm", "first_flag", "runner", "runner_line", "carriers", "how", "end", "form", "arrive", "held_s", "holder", "holder_line", "put_downs")})
            ar = x["arrive"]; on = next((k for k in x["carriers"] if ar and k[2] <= ar["t"] + 1 and (k[3] is None or k[3] >= ar["t"])), None)      # the carry in which it first stood at the stand
            c.update(own_stand=c["state"]["stand"] == "own", stood_s=None if not on or on[3] is None else on[3] - ar["t"],
                     handed_at_stand=bool(ar) and any(k[2] > ar["t"] and k[0] != ar["by"] for k in x["carriers"]))
            c.update(lead=c["state"]["flag_lead"], captured=x["how"] == "captured", returned=x["how"] == "returned", cap_s=None if x["how"] != "captured" else x["end"] - x["t0"],
                     next_s=None if nxt is None or x["end"] is None else nxt["t0"] - x["end"], next_runner=None if nxt is None else nxt["runner"])
            lives.append(c)
            if x.get("hold_told"):
                h = _told(dict(x, rid=rid, t0=x["hold_t"], at_told=x["hold_told"], id=x["id"] + "-hold"), M, B)
                if h is None: skipped["a held flag: no winner recorded, or the flag lead not read"] += 1; continue
                h.update(tm=x["tm"], first_flag=x["first_flag"], holder=x["holder"], line=x["holder_line"], group=_hold_group(x["holder"], x["holder_line"]), held_s=x["held_s"], lead=h["state"]["flag_lead"],
                         next_s=c["next_s"], holder_runs_next=c["next_runner"] == x["holder"], npcs_lost=h["hard"]["180"]["npcs"][0])
                holds.append(h)
        for x in v["flag_hands"]["put_downs"]:
            c = _told(dict(x, rid=rid), M, B)
            if c is None: skipped["a put-down: no winner recorded, or the flag lead not read"] += 1; continue
            if "returned_soon" not in x: raise ValueError(f"match {rid}: a put-down carries no reading of when it was returned: run moments.py all again on this engine (R-460)")
            c.update({k: x[k] for k in ("tm", "life", "first_flag", "by", "by_line", "carried_s", "dead", "place", "at_stand", "own_half", "before_stand", "enemy_near", "nearest", "mates_near", "then", "lay_s", "taker", "taker_line", "handed",
                                        "handoff", "first_enemy_s", "return_by_s", "returned_soon", "returned_soon_sure")})
            c.update(returned=x["then"] == "returned", in_range=x["enemy_near"] > 0, lead=c["state"]["flag_lead"])
            puts.append(c)
    return lives, puts, holds, skipped


def handoff(path, out_json=None):
    """The hand-off and the flag returned (R-620 to R-624): the record of every put-down, what a return costs, and his three points as readings on it. A
    report: it advises nothing, and how a flag is carried follows the spot a team is in (a team under pressure hands off where it must)."""
    D, M = load(path); B, P = prices(D, M)
    lives, puts, holds, skipped = hand_cases(D, M, B)
    lines, res = [], {"lives": len(lives), "put_downs": len(puts), "holds": len(holds), "skipped": dict(skipped), "checks": {}, "record": {}, "price": {}, "frontliner": {}, "opening": {}, "holding": {}}
    pr = lambda x="": (lines.append(x), print(x))
    pct = lambda V, f: 100 * float(np.mean([bool(f(c)) for c in V])) if V else 0.0
    mean = lambda V, f: float(np.mean([f(c) for c in V if f(c) is not None] or [0.0]))
    link = lambda c: f"{' v '.join(M[c['rid']]['teams'])}, {M[c['rid']]['map']}, {M[c['rid']]['date']}, {cl(M[c['rid']]['length_s'] or 0)} long, {c['team']} at {cl(c['t'])}: https://gvg.report/report/{c['rid']}#map"
    pr(f"The hand-off and the flag returned (R-620), on {len(M)} matches: {len(lives)} flag lives, {len(puts)} times a flag was put down, {len(holds)} held flags" + "".join(f"; set aside, {k}: {v}" for k, v in skipped.most_common() if v))
    pr("A flag put down goes back only when an enemy player picks it up (R-622). In range = a living enemy player within an aggro bubble of the flag as it is put down (R-623).")
    # ---- A. the record
    live = [c for c in puts if not c["dead"]]
    pr(f"\nA. Every put-down, by what became of the flag. {len(puts) - len(live)} are a carrier who died with it; the rest ({len(live)}) were put down by a living player.")
    pr(f"     {'':44} {'all':>6}  {'out of range':>12}  {'one in range':>12}  {'two or more':>11}")
    for th in ("a team mate took it up", "its carrier took it up again", "returned", "left lying"):
        V = [c for c in live if c["then"] == th]
        res["record"][th] = {"all": len(V), "out of range": sum(1 for c in V if c["enemy_near"] == 0), "one in range": sum(1 for c in V if c["enemy_near"] == 1), "two or more": sum(1 for c in V if c["enemy_near"] >= 2)}
        pr(f"     {th:44} {len(V):6}  {res['record'][th]['out of range']:12}  {res['record'][th]['one in range']:12}  {res['record'][th]['two or more']:11}")
    for lab, f in (("out of range", lambda c: c["enemy_near"] == 0), ("one enemy player in range", lambda c: c["enemy_near"] == 1), ("two or more in range", lambda c: c["enemy_near"] >= 2)):
        V = [c for c in live if f(c)]; res["record"]["returned, " + lab] = {"put-downs": len(V), "returned": pct(V, lambda c: c["returned"])}
        pr(f"     returned, of the flags put down {lab}: {pct(V, lambda c: c['returned']):.0f}% of {len(V)}")
    rd = lambda C_, *a, **k: _reading(pr, res, C_, *a, **k)
    pr("   The readings:")
    rd(live, "X1 a flag put down with an enemy player in range is returned more often than one put down out of range", lambda c: c["in_range"], lambda c: True, +1, lambda c: c["returned"], "in range", "out of range")
    rd(live, "X2 ... and more often with two or more in range than with one", lambda c: c["enemy_near"] >= 2, lambda c: c["enemy_near"] == 1, +1, lambda c: c["returned"], "two or more", "one")
    rd([c for c in live if c["in_range"]], "X3 in range, a flag put down by a frontliner is returned more often than one put down by a midline player", lambda c: c["by_line"] == "frontline", lambda c: c["by_line"] == "midline", +1, lambda c: c["returned"], "a frontliner", "a midline player")
    # ---- B. the hand-off returned, against the flag that lay and was returned later (R-626)
    hand = [c for c in live if c["handoff"]]
    for c in hand: c["fate"] = "returned within 15 s" if c["returned_soon"] else "returned later" if c["returned"] else "a team mate took it up" if c["then"] == "a team mate took it up" else "its carrier took it up again" if c["then"] == "its carrier took it up again" else "left lying"
    soon = [c for c in live if c["returned_soon"]]
    pr(f"\nB. A hand-off returned, against a flag that lay and was returned later (R-626: \"contested v uncontested\"). A hand-off = a living player puts the flag down with a team mate within an aggro bubble of it")
    pr(f"   ({len(hand)} of the {len(live)} put-downs; his reading of the word, R-630). Returned within 15 s = back at its spawn within 15 s of the put-down: the second of a return is gvg.report's")
    pr(f"   own flag object at the spawn (R-481), exact to the tenth; {len(soon)} such returns.")
    pr("   1. Every returned flag, by how long it lay before it was returned (flags = the change in the tally of R-408 from the put-down; the boost and the player sent back are in the tally):")
    pr(f"     {'':44} {'returns':>7}  {'started at':>10}  {'flags 60 s':>10}  {'flags 90 s':>10}  {'flags 180 s':>11}  {'win pts 180 s':>13}")
    lay = lambda c: c["return_by_s"] if c.get("return_by_s") is not None else 1e9
    fl_ = lambda V, H: float(np.mean([c["hard"][H]["lead_change"] for c in V if c["hard"][H]["lead_change"] is not None] or [0.0]))
    res["price"]["by_lay"] = {}
    for lab, f in (("a hand-off, returned within 15 s", lambda c: c["handoff"] and c["returned_soon"]), ("no team mate by it, returned within 15 s", lambda c: not c["handoff"] and c["returned_soon"]),
                   ("it lay 15 s to 2 minutes first", lambda c: not c["returned_soon"] and lay(c) < 120), ("it lay 2 minutes or longer first", lambda c: not c["returned_soon"] and lay(c) >= 120)):
        V = [c for c in live if c["returned"] and f(c)]
        if not V: continue
        res["price"]["by_lay"][lab] = {"returns": len(V), "started at": 100 * mean(V, lambda c: c["p0"]), "flags 60": fl_(V, "60"), "flags 90": fl_(V, "90"), "flags 180": fl_(V, "180"), "win points 180": mean(V, lambda c: c["v"]["180"])}
        pr(f"     {lab:44} {len(V):7}  {100 * mean(V, lambda c: c['p0']):9.0f}%  {fl_(V, '60'):+10.2f}  {fl_(V, '90'):+10.2f}  {fl_(V, '180'):+11.2f}  {mean(V, lambda c: c['v']['180']):+13.1f}")
    pr("   2. What a returned hand-off costs in flags: the hand-offs returned within 15 s against the hand-offs a team mate took up, all of them and then only those with an enemy player in range,")
    pr("      where the two stand in the same danger (90% range over whole matches):")
    for lab, V in (("every hand-off", hand), ("hand-offs with an enemy player in range", [c for c in hand if c["in_range"]])):
        o = res["price"][lab] = {"hand-offs": len(V), "returned within 15 s": sum(1 for c in V if c["fate"] == "returned within 15 s"), "a team mate took it up": sum(1 for c in V if c["fate"] == "a team mate took it up")}
        for H in HORIZONS:
            for c in V: c["_y"] = c["hard"][H]["lead_change"] if c["hard"][H]["lead_change"] is not None else 0.0
            d_, lo, hi, na, nb = _num_range(V, lambda c: c["fate"] == "returned within 15 s", lambda c: c["fate"] == "a team mate took it up")
            if d_ is None: continue
            o[f"flags {H}"] = {"difference": float(d_), "range": [float(lo), float(hi)], "n": [na, nb]}
            pr(f"     {lab}, {H} s on: {d_:+.2f} of a flag ({lo:+.2f} to {hi:+.2f}), {na} returned against {nb} taken up" + ("   (under the floor)" if min(na, nb) < MIN_PLAYS else ""))
        for c in V: c["_y"] = c["v"]["180"]
        d_, lo, hi, na, nb = _num_range(V, lambda c: c["fate"] == "returned within 15 s", lambda c: c["fate"] == "a team mate took it up")
        if d_ is not None:
            o["win points 180"] = {"difference": float(d_), "range": [float(lo), float(hi)]}
            pr(f"     ... and in the chance of winning three minutes on: {d_:+.1f} points ({lo:+.1f} to {hi:+.1f}); started at {100 * mean([c for c in V if c['fate'] == 'returned within 15 s'], lambda c: c['p0']):.0f}% against {100 * mean([c for c in V if c['fate'] == 'a team mate took it up'], lambda c: c['p0']):.0f}%")
    pr("   3. His truth (T13, R-629: \"A hand-off with at least one enemy player in aggro bubble gets returned more often in the next 15s than a hand-off that is at least 1.5-2 aggro bubbles away from enemy\"):")
    far = lambda k: (lambda c: c["nearest"] is None or c["nearest"] >= k * 1000)
    rd(hand, "X4 a hand-off with an enemy player within an aggro bubble is returned within 15 s more often than one 1.5 bubbles or more from the enemy", lambda c: c["in_range"], far(1.5), +1, lambda c: c["returned_soon"], "in the bubble", "1.5 bubbles or more")
    rd(hand, "X5 ... and than one 2 bubbles or more from the enemy", lambda c: c["in_range"], far(2.0), +1, lambda c: c["returned_soon"], "in the bubble", "2 bubbles or more")
    res["record"]["hand-offs by what became of them"] = dict(collections.Counter(c["fate"] for c in hand))
    pr("     the hand-offs, by what became of them: " + ", ".join(f"{k} {v}" for k, v in collections.Counter(c["fate"] for c in hand).most_common()))
    # ---- C. his first point
    later = [c for c in lives if not c["first_flag"]]
    Fr = [c for c in later if c["runner_line"] == "frontline"]
    def how_run(c):
        a = c["arrive"]
        if a is None: return "never stood at the stand"
        return "run to the stand on the frontliner" if a["line"] == "frontline" else "handed on before the stand"
    for c in Fr: c["run"] = how_run(c)
    RUNS = ("run to the stand on the frontliner", "handed on before the stand", "never stood at the stand")
    pr(f"\nC. His first point (tactics F52): a flag run on a frontliner, by whether he runs it all the way to the stand or hands it to a midline player before the stand. Flags after the first, {len(Fr)} run by a frontliner")
    pr(f"   of {len(later)}. Up on flags is read as his case of it: we hold the stand at the pickup, so the flag cannot be capped until they cap (they \"can just hold the flag and you are a man down\"). Read from the")
    pr("   pickup; capped in = seconds from the pickup to the cap (middle); on him = seconds the first carrier at the stand stood there with it (middle); handed there = it changed hands after it reached the stand.")
    extra = (("capped", lambda V: pct(V, lambda c: c["captured"]), lambda v: f"{v:5.0f}%"), ("returned", lambda V: pct(V, lambda c: c["returned"]), lambda v: f"{v:7.0f}%"),
             ("capped in", lambda V: float(np.median([c["cap_s"] for c in V if c["cap_s"] is not None] or [0])), lambda v: f"{v:7.0f} s"),
             ("on him", lambda V: float(np.median([c["stood_s"] for c in V if c["stood_s"] is not None] or [0])), lambda v: f"{v:4.0f} s"), ("handed there", lambda V: pct(V, lambda c: c["handed_at_stand"]), lambda v: f"{v:11.0f}%"))
    head = _fell_head((("capped", 6), ("returned", 8), ("capped in", 9), ("on him", 6), ("handed there", 12)))
    for lab, f in (("we hold the stand at the pickup", lambda c: c["own_stand"]), ("we do not hold the stand", lambda c: not c["own_stand"])):
        X = [c for c in Fr if f(c)]; pr(f"\n   {lab} ({len(X)})"); pr(head); o = res["frontliner"][lab] = {}
        for r_ in RUNS: _fell(pr, o, r_, [c for c in X if c["run"] == r_], extra)
    up = [c for c in Fr if c["own_stand"] and c["run"] != RUNS[2]]
    pr("   The readings (we hold the stand, the flags that came to stand in hand at the stand):")
    rd(up, "C1 with the stand ours, a flag run to the stand on the frontliner is returned more often than one handed on before it", lambda c: c["run"] == RUNS[0], lambda c: True, +1, lambda c: c["returned"], "on the frontliner", "handed on")
    rd(up, "C2 ... the team loses a player in the 90 s more often", lambda c: c["run"] == RUNS[0], lambda c: True, +1, lambda c: c["hard"]["90"]["deaths"][0] > 0, "on the frontliner", "handed on")
    rd(up, "C3 ... is worse off in flags 90 s on", lambda c: c["run"] == RUNS[0], lambda c: True, -1, lambda c: c["hard"]["90"]["lead_change"] or 0.0, "on the frontliner", "handed on", unit=" flags")
    rd(up, "C4 ... and in the chance of winning three minutes on", lambda c: c["run"] == RUNS[0], lambda c: True, -1, lambda c: c["v"]["180"], "on the frontliner", "handed on", unit=" points")
    hp = [c for c in live if not c["first_flag"] and c["by_line"] == "frontline" and c["then"] in ("a team mate took it up", "returned") and c["taker_line"] != "frontline"]
    pr(f"   Where a frontliner hands a later flag on (or loses it trying): {len(hp)} put-downs. Before the stand, out of range: returned {pct([c for c in hp if c['before_stand'] and not c['in_range']], lambda c: c['returned']):.0f}% of {sum(1 for c in hp if c['before_stand'] and not c['in_range'])};"
       f" before the stand, in range: {pct([c for c in hp if c['before_stand'] and c['in_range']], lambda c: c['returned']):.0f}% of {sum(1 for c in hp if c['before_stand'] and c['in_range'])};"
       f" at the stand, in range: {pct([c for c in hp if not c['before_stand'] and c['in_range']], lambda c: c['returned']):.0f}% of {sum(1 for c in hp if not c['before_stand'] and c['in_range'])}.")
    res["frontliner"]["hand-offs"] = {"put-downs": len(hp), "before the stand, out of range": [sum(1 for c in hp if c["before_stand"] and not c["in_range"]), pct([c for c in hp if c["before_stand"] and not c["in_range"]], lambda c: c["returned"])],
                                      "before the stand, in range": [sum(1 for c in hp if c["before_stand"] and c["in_range"]), pct([c for c in hp if c["before_stand"] and c["in_range"]], lambda c: c["returned"])],
                                      "at the stand, in range": [sum(1 for c in hp if not c["before_stand"] and c["in_range"]), pct([c for c in hp if not c["before_stand"] and c["in_range"]], lambda c: c["returned"])]}
    # ---- D. his second point
    opens = {(p["rid"], p["tm"]): p for p in D["plays"] if p["play"] == "opening"}
    firsts = [c for c in lives if c["first_flag"] and (c["rid"], c["tm"]) in opens]
    for c in firsts:
        o = opens[(c["rid"], c["tm"])]["open"]; th = o["their"]
        c["eight_v_seven"] = o["stand"] == 8 and th["stand"] == 7 and th["back"] + th["waits"] >= 1 and not o["split"] and not th["split"]
        played = [x for x in c["carriers"] if x[3] is None or x[3] > 0]
        c["kept"] = "kept on the frontliner" if all(x[1] == "frontline" for x in played) else "handed to a midline player or a monk"
        lt = o["later"]["300"]
        c["flags_5"] = None if lt["ended"] else lt["lead"][0]; c["net_kills_5"] = lt["deaths"][1] - lt["deaths"][0]
    Ff = [c for c in firsts if c["runner_line"] == "frontline"]
    pr(f"\nD. His second point (tactics F53): at the opening, a first flag that came up on a frontliner, kept on him or handed to a midline player. {len(Ff)} first flags came up on a frontliner, of {len(firsts)}.")
    pr("   Eight against seven = we have eight at the stand and they seven with their eighth back at home or waiting for the next flag, no split on either side. flags 5:00 = the tally at 5:00;")
    pr("   net kills 5:00 = theirs dead less ours by 5:00.")
    def orow(lab, V, into):
        into[lab] = row = {"openings": len(V), "matches": len({c["rid"] for c in V}), "capped": pct(V, lambda c: c["captured"]), "returned": pct(V, lambda c: c["returned"]), "flags 5:00": mean(V, lambda c: c["flags_5"]), "net kills 5:00": mean(V, lambda c: c["net_kills_5"]),
                           "win points 180": mean(V, lambda c: c["v"]["180"])}
        if not V: pr(f"     {lab:52} {0:5}"); return
        pr(f"     {lab:52} {len(V):5}  capped {row['capped']:3.0f}%  returned {row['returned']:3.0f}%  flags 5:00 {row['flags 5:00']:+5.2f}  net kills 5:00 {row['net kills 5:00']:+5.2f}  win pts 180 s {row['win points 180']:+5.1f}" + ("   (under the floor)" if len(V) < MIN_PLAYS else ""))
    for lab, f in (("eight against seven", lambda c: c["eight_v_seven"]), ("every other opening", lambda c: not c["eight_v_seven"])):
        X = [c for c in Ff if f(c)]; pr(f"   {lab} ({len(X)})"); o = res["opening"][lab] = {}
        for k in ("kept on the frontliner", "handed to a midline player or a monk"): orow(k, [c for c in X if c["kept"] == k], o)
    oh = [c for c in live if c["first_flag"] and c["by_line"] == "frontline" and c["then"] in ("a team mate took it up", "returned")]
    res["opening"]["hand-offs"] = {"out of range": [sum(1 for c in oh if not c["in_range"]), pct([c for c in oh if not c["in_range"]], lambda c: c["returned"])], "in range": [sum(1 for c in oh if c["in_range"]), pct([c for c in oh if c["in_range"]], lambda c: c["returned"])]}
    pr(f"   A frontliner's put-downs of a first flag ({len(oh)}): out of range, returned {res['opening']['hand-offs']['out of range'][1]:.0f}% of {res['opening']['hand-offs']['out of range'][0]}; in range, returned {res['opening']['hand-offs']['in range'][1]:.0f}% of {res['opening']['hand-offs']['in range'][0]}.")
    pr("   The readings (first flags that came up on a frontliner):")
    rd(Ff, "D1 a first flag kept on the frontliner is returned more often than one handed on", lambda c: c["kept"] == "kept on the frontliner", lambda c: True, +1, lambda c: c["returned"], "kept", "handed on")
    rd([c for c in Ff if c["eight_v_seven"]], "D2 eight against seven, a first flag kept on the frontliner leaves the team worse off in flags at 5:00", lambda c: c["kept"] == "kept on the frontliner", lambda c: True, -1, lambda c: c["flags_5"] or 0.0, "kept", "handed on", unit=" flags")
    rd(oh, "D3 a frontliner's first flag put down in range is returned more often than one put down out of range", lambda c: c["in_range"], lambda c: True, +1, lambda c: c["returned"], "in range", "out of range")
    # ---- E. his third point
    pr(f"\nE. His third point (tactics F54): who holds a held flag. {len(holds)} flags stood in hand at the stand 15 s or longer before they were capped, read from the second the hold began; the holder is the")
    pr("   player who capped it, named by build (R-624). next flag = seconds from the cap to the team's next pickup (middle); NPCs lost = the team's own, anywhere, in the three minutes from the hold;")
    pr("   holder runs next = the holder himself takes the next flag.")
    extra = (("held s", lambda V: float(np.median([c["held_s"] for c in V])), lambda v: f"{v:6.0f}"), ("next flag", lambda V: float(np.median([c["next_s"] for c in V if c["next_s"] is not None] or [0])), lambda v: f"{v:7.0f} s"),
             ("NPCs lost", lambda V: mean(V, lambda c: c["npcs_lost"]), lambda v: f"{v:9.2f}"), ("holder runs next", lambda V: pct(V, lambda c: c["holder_runs_next"]), lambda v: f"{v:15.0f}%"))
    pr(_fell_head((("held s", 6), ("next flag", 9), ("NPCs lost", 9), ("holder runs next", 16))))
    o = res["holding"]["by group"] = {}
    for g_ in HOLD_GROUPS: _fell(pr, o, "held on " + g_, [c for c in holds if c["group"] == g_], extra)
    pr("   By the holder's build:")
    o = res["holding"]["by build"] = {}
    for role, n in collections.Counter(_stem(c["holder"] or "?") for c in holds).most_common(12):
        _fell(pr, o, role, [c for c in holds if _stem(c["holder"] or "?") == role], extra)
    pr("   The readings:")
    rd(holds, "E1 a flag held on the Mes/A costs more NPCs in the three minutes from the hold than one held on the stand mesmer", lambda c: c["group"] == HOLD_GROUPS[1], lambda c: c["group"] == HOLD_GROUPS[0], +1, lambda c: c["npcs_lost"], "the Mes/A", "the stand mesmer", unit=" NPCs")
    rd(holds, "E2 a flag held on a frontliner leaves the team worse off three minutes on than one held on a midline player", lambda c: c["group"] == HOLD_GROUPS[3], lambda c: c["group"] in HOLD_GROUPS[:3], -1, lambda c: c["v"]["180"], "a frontliner", "a midline player", unit=" points")
    # ---- moments to look at
    pr("\nF. To look at: flags a frontliner put down in range that were returned (the time is the put-down)")
    look = sorted([c for c in live if c["returned"] and c["in_range"] and c["by_line"] == "frontline"], key=lambda c: (M[c["rid"]]["date"], c["t"]))
    res["look"] = [{"rid": c["rid"], "team": c["team"], "t": c["t"], "by": c["by"], "place": c["place"], "enemy_near": c["enemy_near"], "first_flag": c["first_flag"]} for c in look]
    for c in look[-12:]: pr(f"     {link(c)}   {c['by']} puts it down at {c['place']}, {c['enemy_near']} in range" + (" (the first flag)" if c["first_flag"] else ""))
    if out_json: json.dump(res, open(out_json, "w"), indent=1, default=lambda x: float(x) if isinstance(x, (np.floating, np.integer)) else str(x))
    return res


# ---- execution, both teams by the same measures (2.12, R-299, R-572), and what a team held in its base does (R-621)
EXEC_KINDS = (("numbers, up", lambda p: p["play"] == "numbers" and p.get("numbers_side") == "up"), ("numbers, down", lambda p: p["play"] == "numbers" and p.get("numbers_side") == "down"),
              ("split, the split's side", lambda p: p["play"] == "split" and p["side"] != "defender"), ("split, the defence", lambda p: p["play"] == "split" and p["side"] == "defender"),
              ("held in its base", lambda p: p["play"] == "pinned"), ("base res", lambda p: p["play"] == "base res"),
              ("push on a flagger", lambda p: p["play"] == "push flagger"), ("flagger pushed", lambda p: p["play"] == "flagger pushed"))      # a boost play keeps no 60 s record and a split play its position on its first told stretch only: both left as they are
EXEC_QS = (10, 25, 50, 75, 90)
HOLD_OWN = ("dmg", "dmg_v_usual", "focus", "healer_share", "spikes", "interrupts", "knockdowns", "kite", "hex_removed", "npc_heal", "blind_secs", "strips")
HOLD_THEIR = ("dmg", "dmg_v_usual", "focus", "healer_share", "npc_dmg", "spikes", "interrupts", "knockdowns", "hex_secs")
HOLD_RES = ((0, 30, "the base res within 30 s"), (30, 60, "30 to 60 s off"), (60, 999, "more than 60 s off"))
HOLD_NPC = ((0, 0, "no pit NPC lost yet"), (1, 2, "one or two lost"), (3, 9, "three or more lost"))


def exec_own(p):
    """The outcome of its own a play has, beside the two every play is read against (stage X3, REDESIGN.md "Execution": the split holding, the run capped or
    stopped), said from the side of the team making the play: (its words, 100 where it went that team's way, else 0). A split holds when nobody on it dies
    (R-517, R-523: the test of the attacker's row) and the defence's side of the same seconds is a split player killed; a push on a flagger stops their flag
    and the flagger's team gets it in (`push_plays`). None on a row whose job it is not: a change inside a split fight (a join, a leave, a collapse told as
    its own decision, R-511), either main team's row, a push team with a defence team (R-487), a split nobody defends from the defence's side (it has no
    players there), and a Shadow of Haste run (R-456)."""
    b = p.get("beside") or {}
    if p["play"] == "split":
        if p.get("change") or p.get("group") == "push team": return None
        if p["side"] == "attacker" and "lost" in b: return ("the split loses nobody", 0.0 if b["lost"] else 100.0)
        if p["side"] == "defender" and "split_killed" in b and p.get("defenders"): return ("a split player is killed", 100.0 if b["split_killed"] else 0.0)
        return None
    if p["play"] == "push flagger" and not p.get("soh"): return ("their flag is stopped", 100.0 if p["any_of"].get("their flag is stopped") else 0.0)
    if p["play"] == "flagger pushed" and not p.get("soh") and "flag" in b: return ("the flag gets in", 100.0 if b["flag"] == "captured" else 0.0)
    return None


def _exec_told(p, M, B):
    """`_told` for any play that carries its position: under `at_told`, or on the play itself (flag, boost and numbers plays)."""
    if "at_told" in p: return _told(p, M, B)
    if "state" not in p or "after" not in p: return None
    q = dict(p); q["at_told"] = {"state": p["state"], "after": p["after"], "before": p.get("before")}
    return _told(q, M, B)


def exec_cases(D, M, B):
    """One case a play with an execution record whose players met somebody: the record, the position it started from and what followed on the fixed record."""
    out, skipped = [], collections.Counter()
    for p in D["plays"]:
        kind = next((k for k, f in EXEC_KINDS if f(p)), None)
        if kind is None: continue
        if "execution" not in D["flag_cost"][p["rid"]]: raise ValueError(f"the plays file carries no execution record for {p['rid']}: run moments.py all again on this engine (R-460)")
        x = D["flag_cost"][p["rid"]]["execution"].get(p["id"])
        if x is None: skipped["too short for a reading (under 6 s)"] += 1; continue
        if not x["n"][1] or x["their"] is None: skipped["its players met nobody in the window"] += 1; continue
        c = _exec_told(p, M, B)
        if c is None: skipped["no position on the play, no winner recorded, or the flag lead not read"] += 1; continue
        c.update(kind=kind, x=x, met=bool(p.get("met")), play=p, own=exec_own(p))
        out.append(c)
    return out, skipped


def exec_bench(C):
    """The spread of every measure by kind of play and side: what a play's execution is placed against (the same kind of play; the role's usual is inside `dmg_v_usual`)."""
    import execution as EX
    out = {}
    for kind, _ in EXEC_KINDS:
        X = [c for c in C if c["kind"] == kind]
        if len(X) < MIN_PLAYS: continue
        o = out[kind] = {"plays": len(X), "own": {}, "their": {}}
        for side in ("own", "their"):
            for k in EX.KEYS:
                v = [c["x"][side][k] for c in X if c["x"][side].get(k) is not None]
                if v: o[side][k] = [round(float(q), 2) for q in np.percentile(v, EXEC_QS)] + [round(float(np.mean([y > 0 for y in v])), 2)]
    return out


def exec_place(bench, kind, side, key, v):
    """Where a value stands among plays of the same kind: "low", "usual" or "high" (the outer quarters), or None where the measure is not spread enough to say."""
    q = ((bench.get(kind) or {}).get(side) or {}).get(key)
    if q is None or v is None or q[1] == q[3]: return None
    return "low" if v < q[1] else "high" if v > q[3] else "usual"


EXEC_SAY = {"dmg": "damage on their players", "dmg_v_usual": "damage against the usual of the players alive", "healer_share": "the share of its damage on their backline monks",
            "focus": "the share of its damage on one player", "spikes": "spikes", "interrupts": "interrupts landed", "interrupts_on_healers": "interrupts on their backline monks",
            "knockdowns": "knockdowns", "knockdowns_on_casting": "knockdowns on a casting player", "disable": "skills disabled", "castprev": "casts punished by Shame, Guilt or Diversion",
            "degen": "degen landed on them", "kite": "their melee kited", "baits": "their interrupts baited", "strips": "useful strips", "strips_wasted": "strips that removed nothing",
            "blind_secs": "Blind kept on their attackers", "hex_secs": "hexes kept on them", "hex_removed": "hexes taken off its own players", "npc_dmg": "damage on their NPCs",
            "npc_heal": "healing of its own NPCs", "into_ready": "listed skills a backline monk cast into a ready interrupt and had interrupted", "blind_attacks": "attacks made while Blind",
            "off_shield": "the share of the damage it took off its shield sets while not casting"}


def exec_out(bench, kind, side, key, v):
    """Does a value stand out among plays of the same kind: "high" above nine tenths of them, "low" under nine tenths of them, else None. The outer tenths, where
    `exec_place` reads the outer quarters: of 21 measures a play has about ten in an outer quarter by chance alone, too many to say on a row."""
    q = ((bench.get(kind) or {}).get(side) or {}).get(key)
    if q is None or v is None or q[0] == q[4]: return None
    return "low" if v < q[0] else "high" if v > q[4] else None


def exec_sentence(bench, kind, x, team, foe):
    """Execution said on a row in words (2.12; the sentence beside `exec_place`): for the team making the play and, apart, for the enemy players it meets (R-299:
    scored by the same measures, never offered as a fix), the measures of the play's first seconds that stand out among plays of the same kind (`exec_out`), each
    with its value and what the middle half of such plays had. What stood out, never why, and no verdict: a measure that tells the minute before marks the
    situation (SPEC 5, rule 4), so the sentence is description until a measure passes that test for the kind of play. None where the kind has no benchmark."""
    import execution as EX
    if kind not in bench or x is None: return None
    f = lambda v: "0" if not v else f"{v:.0f}" if abs(v) >= 10 else f"{v:.1f}" if abs(v) >= 1 else f"{v:.2f}"
    rng = lambda q: "none" if not q[1] and not q[3] else f"{f(q[1])} to {f(q[3])}"
    def side(sd, name):
        if x.get(sd) is None: return None
        hi, lo = [], []
        for k in EX.KEYS:
            v = x[sd].get(k); o = exec_out(bench, kind, sd, k, v)
            if o is None: continue
            q = bench[kind][sd][k]
            (hi if o == "high" else lo).append(f"{EXEC_SAY.get(k) or EX.WORDS[k]} ({f(v)}; such plays mostly {rng(q)})")      # a measure with no short words here is said in its own (it stopped the sentence: found 2026-11-27)
        if not hi and not lo: return f"{name}: nothing stands out"
        return f"{name}: " + "; ".join(([("high on " + ", ".join(hi))] if hi else []) + ([("low on " + ", ".join(lo))] if lo else []))
    own, their = side("own", team), (side("their", foe + ", the players it met") if x["n"][1] else f"{foe}: its players met nobody")
    return f"Execution in the first {x['s']} s, against the {bench[kind]['plays']:,} plays of this kind ({kind}). {own}. {their}."


EXEC_LEGEND = ("What stands out is a measure outside nine plays in ten of the same kind; beside it, its value and what the middle half of such plays had. Amounts are a living player a 10 s, "
               "counts the group's a 10 s, shares 0 to 1. The enemy is read by the same measures and is never a fix (R-299); the sentence says what stood out, not why, and is no verdict.")


def exec_say(path, pre, at=None, bench_file=None):
    """The execution sentence of every play of a match that has one (from the second given): `cases.py execution-say <plays file> <report id> [m:ss]`. The benchmark is
    the kept report's (`data/model/execution_cases.json`, from `cases.py execution --json`), so the plays file may be a development set run."""
    import execution as EX
    D = _plays(path)
    bench = json.load(open(bench_file or os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "model", "execution_cases.json")))["bench"]
    rid = next((r for r in D["matches"] if r.startswith(pre)), None)
    if rid is None: sys.exit(f"execution-say: {pre} is not in {path}")
    teams = D["matches"][rid]["teams"]; t_from = (lambda a: int(a[0]) * 60 + int(a[1]))(at.split(":")) if at else 0
    print(f"{' v '.join(teams)}, {D['matches'][rid]['date']}, {D['matches'][rid]['map']}: https://gvg.report/report/{rid}#map\n{EXEC_LEGEND}")
    for p in sorted((p for p in D["plays"] if p["rid"] == rid and p["t0"] >= t_from), key=lambda p: p["t0"]):
        kind = next((k for k, fn in EXEC_KINDS if fn(p)), None)
        x = D["flag_cost"][rid]["execution"].get(p["id"]) if kind else None
        sen = exec_sentence(bench, kind, x, p["team"], next(t for t in teams if t != p["team"])) if x else None
        fc = D["flag_cost"][rid]
        flt = EX.say_faults(p, x, fc.get("deaths") or [], teams, fc.get("fails"), fc.get("caught"), fc.get("attempts"), fc.get("pressure"), fc.get("triggers"), fc.get("balled"), fc.get("positions"), fc.get("thrown")) if x and "deaths" in x else None
        if sen: print(f"\n{cl(p['t0'])} {p['scenario']}\n   {sen}" + (f"\n   Faults (R-713, R-714). {flt}" if flt else ""))


def _exec_split(X, side, key):
    """The plays in the upper and the lower third of a measure (those where it is blank left out); None where it does not vary enough to divide."""
    V = [(c["x"][side][key], c) for c in X if c["x"][side].get(key) is not None]
    if len(V) < 3 * MIN_PLAYS: return None
    vals = sorted(v for v, _ in V); lo, hi = vals[len(vals) // 3], vals[(2 * len(vals)) // 3]
    if lo == hi:                                    # mostly nothing: any against none
        if vals[0] == vals[-1]: return None
        a, b = [c for v, c in V if v > lo], [c for v, c in V if v <= lo]
        if lo != vals[0]: a, b = [c for v, c in V if v >= lo], [c for v, c in V if v < lo]
        how = "any against none" if lo == 0 else "above against at or below the usual"
    else: a, b, how = [c for v, c in V if v >= hi], [c for v, c in V if v <= lo], "upper third against lower third"
    if len(a) < MIN_PLAYS or len(b) < MIN_PLAYS: return None
    return a, b, how


def _exec_read(a, b, y):
    ia = {id(c) for c in a}
    C = a + b
    for c in C: c["_y"] = y(c)
    d, lo, hi, na, nb = _num_range(C, lambda c: id(c) in ia, lambda c: True)
    return d, lo, hi


def _exec_table(pr, res, X, side, keys, outcomes, sign_of):
    """Each measure against what followed: the upper third of plays against the lower, with the same comparison on the 60 s before (SPEC 5, rule 4) and the direction
    a player would expect (rule 4c). Returns how many readings were made and how many are clear."""
    import execution as EX
    made = clear = 0
    for k in keys:
        sp = _exec_split(X, side, k)
        if sp is None: continue
        a, b, how = sp
        row = res.setdefault(k, {"how": how, "n": [len(a), len(b)]})
        cells, flags = [], []
        pa, pb = [c for c in a if c["pre"] is not None], [c for c in b if c["pre"] is not None]
        pre = _exec_read(pa, pb, lambda c: c["pre"]) if len(pa) >= MIN_PLAYS and len(pb) >= MIN_PLAYS else (None, None, None)
        p0 = 100 * (float(np.mean([c["p0"] for c in a])) - float(np.mean([c["p0"] for c in b])))
        for name, y, unit in outcomes:
            d, lo, hi = _exec_read(a, b, y)
            made += 1
            word = "" if d is None or lo is None or lo <= 0 <= hi else ("+" if d > 0 else "-")
            if word: clear += 1
            row[name] = {"difference": None if d is None else float(d), "range": [None if lo is None else float(lo), None if hi is None else float(hi)], "clear": word}
            cells.append(f"{d:+7.2f} ({lo:+.2f} to {hi:+.2f}){'*' if word else ' '}" if d is not None and lo is not None else f"{'':>26}")
        main = row[outcomes[0][0]]
        s = sign_of(k)
        if main["clear"] and s and (main["clear"] == "+") != (s > 0): flags.append("reads backwards: likely a reaction")
        if pre[0] is not None and main["difference"] is not None and main["clear"] and not (pre[1] <= 0 <= pre[2]) and abs(pre[0]) >= abs(main["difference"]) / 2: flags.append("marks the situation")
        row["before"] = None if pre[0] is None else {"difference": float(pre[0]), "range": [float(pre[1]), float(pre[2])]}
        row["started apart"] = p0; row["flags"] = flags
        pr(f"     {k:22} {len(a):4} v {len(b):4}  " + "  ".join(cells) + f"  {('' if pre[0] is None else format(pre[0], '+.1f')):>7}  {p0:+6.0f}   " + "; ".join(flags))
    return made, clear


def exec_report(path, out_json=None):
    """Execution, stage 1 (2.12, R-299, R-572, R-621): the record, what each kind of play's execution is placed against, whether each measure goes with what followed,
    for the team making the play and for the enemy it meets, and what a team held in its base does. A report: nothing in it is advice or a fix."""
    import execution as EX
    D, M = load(path); B, P = prices(D, M)
    C, skipped = exec_cases(D, M, B)
    lines, res = [], {"cases": len(C), "skipped": dict(skipped), "bench": {}, "readings": {}, "hold": {}}
    pr = lambda x="": (lines.append(x), print(x))
    pr(f"Execution of a play over the whole play (R-710), both teams by the same measures, on {len(M)} matches: {len(C)} plays whose players met somebody"
       + "".join(f"; set aside, {k}: {v}" for k, v in skipped.most_common() if v))
    bench = res["bench"] = exec_bench(C)
    pr("\nA. The record: the middle of each measure by kind of play, the team making the play / the enemy it meets (blank: under the floor of plays)")
    kinds = [k for k, _ in EXEC_KINDS if k in bench]
    pr(f"   {'':22} " + " ".join(f"{k[:19]:>19}" for k in kinds))
    pr(f"   {'plays':22} " + " ".join(f"{bench[k]['plays']:>19}" for k in kinds))
    for k in EX.KEYS:
        cell = lambda kd: (lambda o, t: f"{'' if o is None else format(o[2], '.2f'):>9} /{'' if t is None else format(t[2], '.2f'):>8}")(bench[kd]["own"].get(k), bench[kd]["their"].get(k))
        pr(f"   {k:22} " + " ".join(cell(kd) for kd in kinds))
    pr("   What each is: " + "; ".join(f"{k} = {EX.WORDS[k]}" for k in EX.KEYS))
    outcomes = (("win points 90", lambda c: c["v"]["90"], ""), ("net kills 90", lambda c: c["hard"]["90"]["deaths"][1] - c["hard"]["90"]["deaths"][0], ""))
    head = f"     {'':22} {'plays':>11}  {'win points 90 s on':>27}  {'net kills 90 s on':>27}  {'60 s before':>7}  {'apart':>6}"
    pr("\nB. Does it go with what followed? The plays in the upper third of a measure against those in the lower third (or any against none where most plays have none).")
    pr("   * = the 90% range over whole matches leaves out no difference. 60 s before = the same comparison on what the minute before had done: a measure that tells the past as")
    pr("   well as what followed marks the situation and is never a fix. apart = how far apart the two groups' chances of winning already were. reads backwards = against the")
    pr("   direction a player expects: likely a reaction to how the fight was going. The enemy's execution is read from our side: more of theirs should cost us.")
    made = clear = 0
    for kind in kinds:
        X = [c for c in C if c["kind"] == kind]
        o = res["readings"][kind] = {"own": {}, "their": {}}
        pr(f"\n   {kind} ({len(X)} plays): the team making the play"); pr(head)
        a, b = _exec_table(pr, o["own"], X, "own", EX.KEYS, outcomes, lambda k: EX.SIGN[k]); made += a; clear += b
        pr(f"   {kind}: the enemy it meets (scored the same way; never a fix, R-299)"); pr(head)
        a, b = _exec_table(pr, o["their"], X, "their", EX.KEYS, outcomes, lambda k: -EX.SIGN[k]); made += a; clear += b
    res["count"] = {"readings": made, "clear": clear, "by chance": round(made * 0.1)}
    pr(f"\n   {made} readings were made and {clear} are clear; about {round(made * 0.1)} would be by chance alone at a 90% range. One clear line is a place to look, not a finding.")
    x3_measures(C, pr, res, outcomes)
    # ---- D: a team held in its base (R-621)
    H = [c for c in C if c["kind"] == "held in its base"]
    for c in H:
        st, b = c["state"], c["play"]["beside"]
        down = st["alive"][1] - st["alive"][0]
        lost = st["npcs_lost"][0][0]
        c["lost_npc"], c["died"] = b["pit_npcs_lost"] > 0, b["deaths"][0] > 0
        c["stratum"] = (HELD_NUMBERS[0] if down <= 0 else HELD_NUMBERS[1] if down == 1 else HELD_NUMBERS[2],
                        next((w for lo, hi, w in HOLD_RES if st["res_in"] is not None and lo <= st["res_in"] < hi), "no base res read"),
                        next((w for lo, hi, w in HOLD_NPC if lo <= lost <= hi), HOLD_NPC[-1][2]))
    H = [dict(c, x=dict(c["x"], **{k: v for k, v in (c["x"].get("first") or {}).items() if k in ("own", "their", "s")})) for c in H]      # R-621: the first seconds of the hold
    pr(f"\nD. A team held in its base (R-621): what it does in the first {EX.HOLD_FIRST_S} s of the hold against what it then loses, only between holds that start alike")
    pr(f"   {len(H)} holds in {len({c['rid'] for c in H})} matches. Alike = the same players down, the same stretch of the base res clock and the same pit NPCs already lost;")
    pr("   inside each such group a hold is above or below the group's middle on a measure, and the two halves are compared over all groups together.")
    by = collections.defaultdict(list)
    for c in H: by[c["stratum"]].append(c)
    res["hold"]["groups"] = {" | ".join(k): len(v) for k, v in sorted(by.items(), key=lambda kv: -len(kv[1]))}
    pr("   Groups: " + "; ".join(f"{' / '.join(k)} {len(v)}" for k, v in sorted(by.items(), key=lambda kv: -len(kv[1]))[:8]) + (" ..." if len(by) > 8 else ""))
    houts = (("a pit NPC lost while held", lambda c: 100.0 * c["lost_npc"], "%"), ("a player dies while held", lambda c: 100.0 * c["died"], "%"), ("win points 90", lambda c: c["v"]["90"], ""))
    hhead = f"     {'':22} {'holds':>11}  {'a pit NPC lost, % points':>27}  {'a player dies, % points':>27}  {'win points 90 s on':>27}  {'60 s before':>7}"
    for side, keys, title in (("own", HOLD_OWN, "the team held in"), ("their", HOLD_THEIR, "the team holding it in (scored the same way; never a fix)")):
        pr(f"\n   {title}: above the middle of its group against below it"); pr(hhead)
        o = res["hold"][side] = {}
        for k in keys:
            a, b = [], []
            for g in by.values():
                V = [(c["x"][side][k], c) for c in g if c["x"][side].get(k) is not None]
                if len(V) < 6: continue
                mid = float(np.median([v for v, _ in V]))
                a += [c for v, c in V if v > mid]; b += [c for v, c in V if v < mid] if any(v < mid for v, _ in V) else []
            if len(a) < MIN_PLAYS or len(b) < MIN_PLAYS: pr(f"     {k:22} too few holds that differ on it ({len(a)} v {len(b)})"); o[k] = {"n": [len(a), len(b)], "reads": "too few"}; continue
            cells, row = [], {"n": [len(a), len(b)]}
            for name, y, unit in houts:
                d, lo, hi = _exec_read(a, b, y)
                word = "" if lo is None or lo <= 0 <= hi else ("+" if d > 0 else "-")
                row[name] = {"difference": float(d), "range": [float(lo), float(hi)], "clear": word}
                cells.append(f"{d:+7.1f} ({lo:+.1f} to {hi:+.1f}){'*' if word else ' '}")
            pa, pb = [c for c in a if c["pre"] is not None], [c for c in b if c["pre"] is not None]
            pre = _exec_read(pa, pb, lambda c: c["pre"]) if len(pa) >= MIN_PLAYS and len(pb) >= MIN_PLAYS else (None, None, None)
            row["before"] = None if pre[0] is None else float(pre[0]); o[k] = row
            pr(f"     {k:22} {len(a):4} v {len(b):4}  " + "  ".join(f"{x:>27}" for x in cells) + f"  {('' if pre[0] is None else format(pre[0], '+.1f')):>7}")
    pr("   Not read here: where in the base the held team stands (the pit or its door), whom it kills first, a res tried or the base res waited for (R-621: none is a")
    pr("   decision); energy is not in the replays. A held team that hits back harder is as likely a team less badly held: read every line with the 60 s before.")
    if out_json: json.dump(res, open(out_json, "w"), indent=1, default=float)
    return res


# ---- the decision to split at all (R-558, R-572), stage 1
SEND_CALLS = ("no split", "one player", "two players", "three players", "four or more")
SEND_BANDS = (("behind (under 40%)", lambda c: c["p0"] < 0.40), ("about level (40 to 60%)", lambda c: 0.40 <= c["p0"] <= 0.60), ("ahead (over 60%)", lambda c: c["p0"] > 0.60))
SEND_BY = (("its chance of winning", SEND_BANDS),
           ("flags", (("half a flag or more behind", lambda c: c["lead"] <= -0.35), ("about level", lambda c: -0.35 < c["lead"] < 0.35), ("half a flag or more ahead", lambda c: c["lead"] >= 0.35))),
           ("players alive", (("a player or more down", lambda c: c["down"] >= 1), ("level", lambda c: c["down"] == 0), ("a player or more up", lambda c: c["down"] <= -1))),
           ("morale (the eight summed)", (("30 or more under theirs", lambda c: c["morale"] <= -30), ("within 30", lambda c: -30 < c["morale"] < 30), ("30 or more over", lambda c: c["morale"] >= 30))),
           ("the clock", (("1:00 to 4:00", lambda c: c["t"] < 240), ("4:00 to 12:00", lambda c: 240 <= c["t"] < 720), ("12:00 to 20:00", lambda c: 720 <= c["t"] < 1200), ("20:00 on", lambda c: c["t"] >= 1200))),
           ("their pit NPCs", (("none lost", lambda c: c["their_pit_lost"] == 0), ("one or more lost", lambda c: c["their_pit_lost"] >= 1))),
           ("own pit NPCs", (("none lost", lambda c: c["own_pit_lost"] == 0), ("one or more lost", lambda c: c["own_pit_lost"] >= 1))),
           ("an enemy split out", (("yes", lambda c: c["their_split"]), ("no", lambda c: not c["their_split"]))))


def send_cases(D, M, B):
    """One case a team with no split of its own out, every 30 s (the `split_ticks` kept beside the plays): the position, the split it sends in the 30 s that
    follow, if any, and what followed on the fixed record. A team held in its base is set aside (R-621: its split out of the base is told as its own play)."""
    out, skipped = [], collections.Counter()
    for rid in D["matches"]:
        if "split_ticks" not in D["flag_cost"][rid]: raise ValueError(f"the plays file carries no split ticks for {rid}: run moments.py all again on this engine (R-460)")
        for p in D["flag_cost"][rid]["split_ticks"]:
            if p["held_in"]: skipped["the team is held in its base"] += 1; continue
            c = _told(p, M, B)
            if c is None: skipped["no winner recorded, or the flag lead not read"] += 1; continue
            st, sd = c["state"], p["sends"]
            mo = p["at_told"]["after"]["90"]["morale"]
            c.update(call=SEND_CALLS[0] if sd is None else SEND_CALLS[min(sd["size"], 4)], sends=sd, lead=st["flag_lead"], down=st["alive"][1] - st["alive"][0],
                     morale=mo[0][0] - mo[1][0], their_pit_lost=st["npcs_lost"][1][0], own_pit_lost=st["npcs_lost"][0][0], their_split=bool(p["their_split_out"]),
                     holding=bool(p["holding_them_in"]))
            out.append(c)
    return out, skipped


def send_report(path, out_json=None):
    """The decision to split at all (R-558, R-572), stage 1: when teams send a split, and what followed, as it fell. A report: it advises nothing."""
    D, M = load(path); B, P = prices(D, M)
    C, skipped = send_cases(D, M, B)
    lines, res = [], {"cases": len(C), "skipped": dict(skipped), "counts": {}, "when": {}, "as_it_fell": {}, "level": {}}
    pr = lambda x="": (lines.append(x), print(x))
    S = [c for c in C if c["sends"]]
    pr(f"The decision to split at all, stage 1, on {len(M)} matches: {len(C)} times a team with six or more alive and no split of its own out is asked, every 30 s from 1:00,")
    pr(f"in {len({c['rid'] for c in C})} matches; it sends a split in the 30 s that follow {len(S)} times ({len(S) / max(len(C), 1):.1%})" + "".join(f"; set aside, {k}: {v}" for k, v in skipped.most_common() if v))
    pr("\nA. What it sends")
    for k in SEND_CALLS:
        X = [c for c in C if c["call"] == k]; res["counts"][k] = {"cases": len(X), "matches": len({c["rid"] for c in X})}
        pr(f"   {k:16} {len(X):6} in {len({c['rid'] for c in X}):3} matches" + ("" if k == SEND_CALLS[0] or not X else f"; with a backline monk on it {sum(1 for c in X if c['sends']['monks']) / len(X):.0%}"))
    pr("\nB. When teams send one: the share of the times asked that a split leaves in the next 30 s, by where the team stands (who chooses it, never advice)")
    for name, bands in SEND_BY:
        o = res["when"][name] = {}
        cells = []
        for label, f in bands:
            X = [c for c in C if f(c)]
            for c in X: c["_y"] = 100.0 * bool(c["sends"])
            if not X: continue
            rate = float(np.mean([c["_y"] for c in X])); big = float(np.mean([100.0 * bool(c["sends"] and c["sends"]["size"] >= 3) for c in X]))
            o[label] = {"cases": len(X), "sends": rate, "three or more": big}
            cells.append(f"{label} {rate:.1f}% ({len(X)}; three or more {big:.1f}%)")
        pr(f"   {name:26} " + "; ".join(cells))
        first, lastb = bands[0], bands[-1]
        for c in C: c["_y"] = 100.0 * bool(c["sends"])
        d, lo, hi, na, nb = _num_range(C, first[1], lastb[1])
        if d is not None and lo is not None:
            o["first against last"] = {"difference": float(d), "range": [float(lo), float(hi)]}
            pr(f"   {'':26} {first[0]} against {lastb[0]}: {d:+.1f} points ({lo:+.1f} to {hi:+.1f})" + ("" if lo <= 0 <= hi else "   clear"))
    extra = (("flags 180", lambda V: float(np.mean([c["hard"]["180"]["lead_change"] for c in V if c["hard"]["180"]["lead_change"] is not None] or [0])), lambda v: f"{v:+9.2f}"),)
    head = _fell_head((("flags 180", 9),))
    pr("\nC. As it fell, 90 s on (flags and win points also 180 s on), by the chance of winning the team stood at: a description set against no like spot")
    pr("   started at = its chance of winning when asked; 60 s before = what the minute before had done to it; they lose one, we lose one = a death anywhere on the map;")
    pr("   net NPCs = theirs lost less ours. A team that sends a split is not the same team as one that does not: read each row with its 60 s before.")
    for label, f in SEND_BANDS:
        X = [c for c in C if f(c)]
        if not X: continue
        pr(f"\n   {label} ({len(X)})"); pr(head); o = res["as_it_fell"][label] = {}
        for k in SEND_CALLS: _fell(pr, o, k, [c for c in X if c["call"] == k], extra)
    pr("\nD. A split against none where the team stood alike: the same band of its chance of winning, the difference in win points with its 90% range over whole matches,")
    pr("   and the same difference on the 60 s before (a difference there as large as what followed marks the situation: the split is sent by teams already on that way)")
    for label, f in SEND_BANDS:
        X = [c for c in C if f(c)]
        o = res["level"][label] = {}
        for nm, g in (("any split", lambda c: bool(c["sends"])), ("one or two players", lambda c: bool(c["sends"]) and c["sends"]["size"] <= 2), ("three or more", lambda c: bool(c["sends"]) and c["sends"]["size"] >= 3)):
            row = {}
            for H in ("90", "180"):
                for c in X: c["_y"] = c["v"][H]
                d, lo, hi, na, nb = _num_range(X, g, lambda c: not c["sends"])
                row[H] = None if d is None or lo is None else {"difference": float(d), "range": [float(lo), float(hi)], "n": [na, nb]}
            Xp = [c for c in X if c["pre"] is not None]
            for c in Xp: c["_y"] = c["pre"]
            d, lo, hi, na, nb = _num_range(Xp, g, lambda c: not c["sends"])
            row["before"] = None if d is None or lo is None else {"difference": float(d), "range": [float(lo), float(hi)]}
            o[nm] = row
            if row["180"] is None or row["180"]["n"][0] < MIN_PLAYS: pr(f"   {label:26} {nm:20} too few ({0 if row['180'] is None else row['180']['n'][0]})"); continue
            fm = lambda r: "" if r is None else f"{r['difference']:+5.1f} ({r['range'][0]:+.1f} to {r['range'][1]:+.1f})"
            marks = row["before"] is not None and not (row["before"]["range"][0] <= 0 <= row["before"]["range"][1]) and abs(row["before"]["difference"]) >= abs(row["180"]["difference"]) / 2
            pr(f"   {label:26} {nm:20} {row['180']['n'][0]:4} v {row['180']['n'][1]:5}   90 s {fm(row['90']):>24}   180 s {fm(row['180']):>24}   60 s before {fm(row['before']):>24}" + ("   marks the situation" if marks else ""))
    pr("\n   Not read yet (stages 2 to 4, R-558): like spots and the test on unseen matches; what the split's players can do (their NPC damage by kind of bar, R-433, is on every")
    pr("   split's record now); the build and the match-up, which is the other half of his question (a team that cannot win the main fight). Nothing here is advice.")
    if out_json: json.dump(res, open(out_json, "w"), indent=1, default=float)
    return res


# ---- energy at the decisions (R-689, piece 2; R-666 the third aspect, R-683, R-684, R-688): what followed each call by the monk energy of the fight
ENERGY_READS = (("average", "mean"), ("lowest monk", "low"))       # R-683: the average of the monks in the fight, the lowest of them, and (apart) how many there are
ENERGY_N = (("one monk", lambda n: n == 1), ("two monks", lambda n: n == 2), ("three or more", lambda n: n >= 3))
ENERGY_NOT_READ = ()
# taken out at his word, not to be read again without it: pressing the fight or allowing a stand-off (R-691), offensive or defensive play (execution, R-692),
# our own monks at "our flag just in" (R-693), energy at their boost (R-694), and the send-or-not table of "our split" (R-695: the decision is a split already out, decision 8)


def _energy_of(D, c, where="plays"):
    """A case's energy reading: the record kept beside the plays (`flag_cost[rid].energy`, energy.py). None where the match has no energy (R-672); a
    match with energy but no reading for this play stops the run (R-460)."""
    E = D["flag_cost"][c["rid"]].get("energy")
    if E is None: raise ValueError(f"the plays file carries no energy record for {c['rid']}: run moments.py all again on this engine (R-460)")
    if not E["ok"]: return None
    r = E[where].get(c["id"])
    if r is None: raise ValueError(f"no energy reading for {c['id']} (R-460)")
    return r


def _energy_side(r, side, when="at"):
    """The monks of one side of a reading: "own", "their" (the fight), or "team" (every living backline monk of the team, for the answer to their split)."""
    x = r if when == "at" else r.get("before")
    if x is None: return None
    return x["team"][0] if side == "team" else x[side]["monks"]


def _cuts(vals):
    v = sorted(vals)
    return (v[len(v) // 3], v[2 * len(v) // 3]) if len(v) >= 3 else None


def _erow(X, side, key):
    """What followed a group of cases, 180 s on, as it fell, with the energy at the decision and 60 s before beside it."""
    h = [c["hard"]["180"] for c in X]
    mean = lambda v: float(np.mean(v)) if v else None
    pre = [c["pre"] for c in X if c.get("pre") is not None]
    b = [x[key] for x in (_energy_side(c["_e"], side, "before") for c in X) if x and x["n"] and x[key] is not None]
    return {"cases": len(X), "matches": len({c["rid"] for c in X}), "energy": mean([c["_v"] for c in X]), "energy 60 s before": mean(b),
            "started at": 100 * float(np.mean([c["p0"] for c in X])), "the 60 s before": mean(pre),
            "flags": mean([x["lead_change"] for x in h if x["lead_change"] is not None]), "net kills": mean([x["deaths"][1] - x["deaths"][0] for x in h]),
            "net pit NPCs": mean([x["npcs"][1] - x["npcs"][0] for x in h]), "win points": float(np.mean([c["v"]["180"] for c in X])),
            "split deaths": mean([c["split_deaths_90"] for c in X if "split_deaths_90" in c]), "NPCs taken": mean([c["npcs_90"] for c in X if "npcs_90" in c])}


E_HEAD = f"{'':44} {'cases':>5} {'energy':>6} {'60 s before':>11} {'started at':>10} {'min before':>10} {'flags':>6} {'net kills':>9} {'win points':>10}"
def _eprint(pr, label, r):
    f = lambda v, fmt: "" if v is None else format(v, fmt)
    pr(f"       {label:44} {r['cases']:5} {f(r['energy'], '6.1f')} {f(r['energy 60 s before'], '11.1f')} {r['started at']:9.0f}% {f(r['the 60 s before'], '+10.1f')} "
       f"{f(r['flags'], '+6.2f')} {f(r['net kills'], '+9.2f')} {r['win points']:+10.1f}" + ("" if r.get("split deaths") is None else f"   split deaths {r['split deaths']:.2f}, NPCs taken {r['NPCs taken']:.2f} (90 s)")
       + ("   (under the floor)" if r["cases"] < MIN_PLAYS else ""))


def _energy_table(pr, X, calls, side, words):
    """One side's monk energy at one decision: for each reading (the average, the lowest monk), the cases cut in thirds of that decision's own range
    (R-669: no line is set; the cuts are where the data falls), and the number of monks apart; under each band, every call. Then where the reading tells,
    pooled over the calls: the lowest third against the highest, in win points 180 s on, beside the same for the minute before (a reading that already
    stood so a minute before marks the situation, SPEC 5 rule 4)."""
    out = {}
    for name, key in ENERGY_READS:
        Y = []
        for c in X:
            g = _energy_side(c["_e"], side)
            if g and g["n"] and g[key] is not None: Y.append(dict(c, _v=g[key]))
        cut = _cuts([c["_v"] for c in Y])
        if cut is None: pr(f"     {words}, {name}: too few cases read"); continue
        bands = ((f"under {cut[0]:.0f}", lambda v: v < cut[0]), (f"{cut[0]:.0f} to {cut[1]:.0f}", lambda v: cut[0] <= v < cut[1]), (f"{cut[1]:.0f} or more", lambda v: v >= cut[1]))
        o = out[name] = {"cuts": list(cut), "bands": {}}
        pr(f"\n     {words}, {name} ({len(Y)} cases read; thirds at {cut[0]:.0f} and {cut[1]:.0f} on the double high scale)"); pr("       " + E_HEAD.strip() if False else E_HEAD)
        for bl, bf in bands:
            ob = o["bands"][bl] = {}
            for k in calls:
                Z = [c for c in Y if bf(c["_v"]) and c["call"] == k]
                if Z: ob[k] = r = _erow(Z, side, key); _eprint(pr, f"{bl}: {k}", r)
        lo_, hi_ = [c for c in Y if c["_v"] < cut[0]], [c for c in Y if c["_v"] >= cut[1]]
        if lo_ and hi_:
            d = float(np.mean([c["v"]["180"] for c in lo_]) - np.mean([c["v"]["180"] for c in hi_]))
            pl, ph = [c["pre"] for c in lo_ if c.get("pre") is not None], [c["pre"] for c in hi_ if c.get("pre") is not None]
            dp = float(np.mean(pl) - np.mean(ph)) if pl and ph else None
            o["lowest third against highest"] = {"win points": d, "the 60 s before": dp}
            pr(f"       where it tells, every call together: the lowest third against the highest, {d:+.1f} win points 180 s on" + ("" if dp is None else f"; the minute before, {dp:+.1f}"))
    Y = [dict(c, _v=None) for c in X if (_energy_side(c["_e"], side) or {}).get("n")]
    o = out["how many monks"] = {}
    pr(f"\n     {words}, how many monks in the fight ({len(Y)} cases with one or more)"); pr(E_HEAD)
    for bl, bf in ENERGY_N:
        for k in calls:
            Z = [dict(c, _v=_energy_side(c["_e"], side)["mean"]) for c in Y if bf(_energy_side(c["_e"], side)["n"]) and c["call"] == k]
            if Z: o.setdefault(bl, {})[k] = r = _erow(Z, side, "mean"); _eprint(pr, f"{bl}: {k}", r)
    return out


def energy_report(path, out_json=None):
    """Energy at the decisions (R-689, piece 2): for each decision of R-688, what followed each call by the monk energy of the fight, own and enemy, as it
    fell. A description, set against no like spot: it says where energy goes with what followed, never why, and is no advice. The directions Claude
    expected (2026-11-24) are expectations: the table says whether the data agrees."""
    D, M = load(path); B, P = prices(D, M)
    lines, res = [], {"decisions": {}, "not read": dict(ENERGY_NOT_READ)}
    pr = lambda x="": (lines.append(x), print(x))
    blank = [r for r in M if not D["flag_cost"][r].get("energy", {}).get("ok")]
    pr(f"Energy at the decisions (R-689), on {len(M)} matches, {len(M) - len(blank)} with gvg.report's energy ({len(blank)} without: their cases are left out, R-672).")
    pr("The fight's backline monks on the double high scale (R-668), at the second the decision arises and 60 s before. Bands are thirds of each decision's own")
    pr("cases (R-669: no line is set). Columns: energy = the reading's middle in that row; 60 s before = the same monks then; started at = own chance of winning;")
    pr("min before = what the minute before had done to it, in win points; flags = change in flag lead, net kills = their deaths less ours, win points = change in")
    pr("the chance of winning, all 180 s on. As it fell: who was already winning shows in 'started at' and 'min before'. No row is advice.")
    C, _ = cases(D, M, B)
    R = read_cases(C)
    NC, _ = numbers_cases(D, M, B)
    SC, _ = split_cases(D, M, B)
    TC, _ = send_cases(D, M, B)
    RC, _ = res_cases(D, M, B)
    H, no_monk = [], 0                                                     # our split, once out: stay and kill or fall back when defenders come (R-695, R-696; `jobs.split_holds`)
    for rid in D["matches"]:
        if "split_holds" not in D["flag_cost"][rid]: raise ValueError(f"the plays file carries no split holds for {rid}: run moments.py all again on this engine (R-460)")
        for h in D["flag_cost"][rid]["split_holds"]:
            if not h["monks"]: no_monk += 1; continue
            c = _told(h, M, B)
            if c is not None: H.append(dict(c, call=h["call"], split_deaths_90=h["split_deaths_90"], npcs_90=h["npcs_90"]))
    res["split holds with no monk on the split (no energy to read)"] = no_monk
    W = []                                                                 # after a wipe: the numbers plays the numbers family leaves to the wipe's own job
    for p in D["plays"]:
        if p["play"] == "numbers" and p["side"] == "after a wipe" and "state" in p:
            c = _told(dict(p, at_told={"state": p["state"], "after": p["after"], "before": p.get("before")}), M, B)
            k = _num_call(p)
            if c is not None and k is not None: W.append(dict(c, call=k))
    big = lambda c: "fewer defenders than the split, 20 s in" if c["call"] in SPLIT_FEWER else "as many as the split or more" if c["call"] in SPLIT_MATCHED else None
    send = lambda c: "no split" if c["call"] == SEND_CALLS[0] else "one player" if c["call"] == SEND_CALLS[1] else "two or more"
    run_call = {NONE: "no runner out yet", SENT: "a runner out", DOUBLE: "a double run started"}
    own, their = ("own", "our monks in the fight"), ("their", "their monks in the fight")
    DEC = (
        ("1. The answer to their flag run (their monks only, R-688)", [dict(c, call=run_call[c["call"]]) for c in R if c["read"] == READS[0] and not c["from_cap"]], "plays", (their,), list(run_call.values())),
        ("2. Our flag just in, their run still on its way: run again or not (from our cap; their monks only, R-693)", [dict(c, call=run_call[c["call"]]) for c in R if c["read"] == READS[0] and c["from_cap"]], "plays", (their,), list(run_call.values())),
        ("4. Down a player or more at the main fight (not a family, R-557: context)", [c for c in NC if c["side"] == "down"], "plays", (own, their), list(DOWN_CALLS)),
        ("5. Up a player or more at the main fight (not a family, R-557: context)", [c for c in NC if c["side"] == "up"], "plays", (own, their), list(UP_CALLS)),
        ("7. The answer to their split (our own monks only, R-688: every living backline monk of the team, since the defenders are the call)", [dict(c, call=big(c)) for c in SC if big(c)], "plays", (("team", "our team's monks"),),
         ["fewer defenders than the split, 20 s in", "as many as the split or more"]),
        ("8. Our split, once out: stay and kill or fall back when defenders come (the split's own monks only, R-695; read 20 s after they reach it, R-696)", H, "plays", (("own", "the split's monks"),),
         ["stayed", "fell back", "died there"]),
        ("9. The base res in the danger zone (read 20 s before the res)", [c for c in RC if c["danger"]], "plays", (own, their), list(RES_CALLS)),
        ("10. After a wipe", W, "plays", (own, their), list(UP_CALLS)),
    )
    for name, X, where, sides, calls in DEC:
        Y = []
        for c in X:
            e = _energy_of(D, c, where)
            if e is not None: Y.append(dict(c, _e=e))
        pr(f"\n{name}: {len(X)} cases, {len(Y)} with energy")
        o = res["decisions"][name] = {"cases": len(X), "with energy": len(Y), "calls": {k: sum(1 for c in Y if c["call"] == k) for k in calls}}
        pr("   calls: " + "; ".join(f"{k} {v}" for k, v in o["calls"].items()))
        for side, words in sides: o[words] = _energy_table(pr, Y, calls, side, words)
    if ENERGY_NOT_READ: pr("\nNot read yet:")
    for k, v in ENERGY_NOT_READ: pr(f"   {k}: {v}")
    # the danger zone both ways (R-615, R-676): his damage line stood in for monk energy; every base res play, by whether the line puts it in the zone and by
    # the monks' energy of the players in the base 20 s before the res, so that he can say whether energy replaces the line or sits beside it
    Y = [dict(c, _e=e) for c in RC for e in [_energy_of(D, c)] if e is not None and (e["own"]["monks"] or {}).get("n")]
    cut = _cuts([c["_e"]["own"]["monks"]["mean"] for c in Y])
    o = res["danger zone both ways"] = {"cases": len(Y), "cuts": cut and list(cut), "cells": {}}
    pr(f"\nThe danger zone read both ways (every base res with a monk among the players in their base, {len(Y)}; monks' average 20 s before the res, thirds at "
       f"{cut[0]:.0f} and {cut[1]:.0f})" if cut else "\nThe danger zone read both ways: too few cases")
    if cut:
        pr(f"   {'':52} {'cases':>5} {'stayed':>6} {'deaths after the res':>20} {'their deaths':>12} {'win points (stays)':>18}")
        for dz in (True, False):
            for bl, bf in ((f"monks under {cut[0]:.0f}", lambda v: v < cut[0]), (f"monks {cut[0]:.0f} to {cut[1]:.0f}", lambda v: cut[0] <= v < cut[1]), (f"monks {cut[1]:.0f} or more", lambda v: v >= cut[1])):
                Z = [c for c in Y if c["danger"] == dz and bf(c["_e"]["own"]["monks"]["mean"])]
                if not Z: continue
                st_ = [c for c in Z if c["stayed"]]
                cell = {"cases": len(Z), "stayed": float(np.mean([c["stayed"] for c in Z])), "deaths": float(np.mean([c["deaths"] for c in Z])),
                        "their deaths": float(np.mean([c["kills"] for c in Z])), "win points of the stays": float(np.mean([c["v"]["180"] for c in st_])) if st_ else None}
                o["cells"][f"{'in' if dz else 'outside'} the zone, {bl}"] = cell
                pr(f"   {('in the zone (300 a player)' if dz else 'outside it') + ', ' + bl:52} {len(Z):5} {cell['stayed']:6.0%} {cell['deaths']:20.2f} {cell['their deaths']:12.2f} "
                   + ("" if cell["win points of the stays"] is None else f"{cell['win points of the stays']:+18.1f}"))
    if out_json:
        json.dump(res, open(out_json, "w"), indent=1, default=float)
    return res


# ---- the excuse (R-689, piece 3; R-666 the second aspect; R-681, R-682, R-685): what was so at each death and each failure to kill
def excuse_report(path, out_json=None):
    """The energy excuse over every match (energy.py: `excuse`, kept beside the plays as `flag_cost[rid].excuse`). A description: how often the monks of a
    dead player's fight were out of energy, where the energy of their minute before went, what the enemy took and with which skills, and how often the
    midline of a team that had the job to kill was out. It says what was so and never why a player died; nothing here is advice or a fix."""
    import energy, common
    D = common.counted(_plays(path)); idx = common.replay_index()
    lines, res = [], {}
    pr = lambda x="": (lines.append(x), print(x))
    X = {}
    for rid in D["matches"]:
        e = D["flag_cost"][rid].get("excuse")
        if e is None: raise ValueError(f"the plays file carries no excuse record for {rid}: run moments.py all again on this engine (R-460)")
        if e["ok"]: X[rid] = e
    mean = lambda v: float(np.mean(v)) if len(v) else None
    f = lambda v, fmt=".1f": "" if v is None else format(v, fmt)
    Dt = [dict(d, rid=rid) for rid, e in X.items() for d in e["deaths"]]
    pr(f"The energy excuse (R-666, the second aspect), on {len(D['matches'])} matches, {len(X)} with gvg.report's energy ({len(D['matches']) - len(X)} without: left out, R-672).")
    pr("A monk is out under 20 and a midline player under 15, on the double high scale (R-681, R-682, R-686). 'Out' is out for certain: even the most he can have")
    pr("is under the line. What was so at a death or a failure to kill, never why: a team that is losing a fight both spends its energy and dies.")
    # A. deaths
    with_m = [d for d in Dt if d["n"]]
    res["deaths"] = {"read": len(Dt), "with a monk in the fight": len(with_m), "no monk in the fight": len(Dt) - len(with_m)}
    pr(f"\nA. Deaths: {len(Dt)} read; {len(with_m)} with a backline monk of the dead player's team in his fight a second before, {len(Dt) - len(with_m)} with none.")
    rows = (("every monk in the fight out", lambda d: d["all_out"]), ("some of them out, not all", lambda d: d["out"] and not d["all_out"]),
            ("none out, one or more possibly out", lambda d: not d["out"] and d["maybe"]), ("none out", lambda d: not d["out"] and not d["maybe"]))
    for name, fn in rows:
        Z = [d for d in with_m if fn(d)]
        res["deaths"][name] = {"deaths": len(Z), "share": len(Z) / max(len(with_m), 1), "matches": len({d["rid"] for d in Z})}
        pr(f"   {name:38} {len(Z):6}  {100 * len(Z) / max(len(with_m), 1):5.1f}%   in {len({d['rid'] for d in Z})} matches")
    pr("   by how many monks stood in the fight (deaths; share with every monk out; with one or more out):")
    for n in (1, 2, 3):
        Z = [d for d in with_m if (d["n"] == n if n < 3 else d["n"] >= 3)]
        if Z: pr(f"      {'one monk' if n == 1 else 'two monks' if n == 2 else 'three or more'}: {len(Z)}; {100 * sum(d['all_out'] for d in Z) / len(Z):.1f}%; {100 * sum(bool(d['out']) for d in Z) / len(Z):.1f}%")
    pr("   by who died (deaths with a monk in the fight; share with one or more monks out):")
    for k, name in (("monk", "a backline monk"), ("midline", "a midline player"), (None, "anybody else")):
        Z = [d for d in with_m if d["kind"] == k]
        if Z: pr(f"      {name}: {len(Z)}; {100 * sum(bool(d['out']) for d in Z) / len(Z):.1f}%")
    mk = [r for d in with_m for r in d["monks"]]
    share_out = sum(r["out"] == "yes" for r in mk) / max(len(mk), 1)
    res["deaths"]["monks read at a death"] = len(mk); res["deaths"]["of them out"] = share_out
    pr(f"   Of the {len(mk):,} monk readings a second before a death in their fight, {100 * share_out:.1f}% are out for certain and {100 * sum(r['out'] == 'maybe' for r in mk) / max(len(mk), 1):.1f}% possibly;")
    pr("   a monk is out for certain 0.5% of all his time alive (`energy.py cover`): being out goes with a death in the fight, as it must, and says nothing of cause.")
    # B. where the minute's energy went
    pr("\nB. Where the energy of the minute before a death went, a monk in that fight (means, on the double high scale; 'came back' is the balance: regeneration,")
    pr("   energy skills and the error of the estimate; 'not sure' is the part of what was taken that is a bound, not a count)")
    pr(f"   {'':34} {'monks':>6} {'had':>5} {'left':>5} {'spent':>6} {'taken':>6} {'not sure':>8} {'came back':>9}")
    res["accounts"] = {}
    for name, fn in (("out at the death", lambda r: r["out"] == "yes"), ("possibly out", lambda r: r["out"] == "maybe"), ("not out", lambda r: r["out"] == "no")):
        Z = [r["account"] for r in mk if fn(r) and r.get("account") and r["account"]["s"] >= 50]
        if not Z: continue
        o = res["accounts"][name] = {"monks": len(Z), **{k: mean([c[k] for c in Z]) for k in ("from", "to", "spent", "taken", "unsure", "came_back")}}
        pr(f"   {name:34} {len(Z):6} {o['from']:5.0f} {o['to']:5.0f} {o['spent']:6.0f} {o['taken']:6.1f} {o['unsure']:8.1f} {o['came_back']:9.0f}")
    out_m = [r["account"] for r in mk if r["out"] == "yes" and r.get("account") and r["account"]["s"] >= 50]
    if out_m:
        big = sum(c["taken"] >= 20 for c in out_m) / len(out_m)
        res["accounts"]["out monks with 20 or more taken in the minute"] = big
        pr(f"   Of the monks out at a death, {100 * big:.0f}% had 20 or more taken by the enemy in the minute before, and {100 * sum(c['taken'] < 5 for c in out_m) / len(out_m):.0f}% under 5:")
        pr("   his word (R-685), a monk low because he is drained is not at fault; the account says which it was, death by death.")
    # C. energy denial by skill
    by, tot = collections.Counter(), 0.0
    for r in mk:
        for k, v in ((r.get("account") or {}).get("by") or {}).items(): by[k] += v; tot += v
    res["denial in those minutes"] = {k: v / tot for k, v in by.items()} if tot else {}
    if tot: pr("\nC. What took it, of all the energy taken from those monks in those minutes: " + "; ".join(f"{k} {100 * v / tot:.0f}%" for k, v in by.most_common()) + ".")
    # D. the job to kill
    K = [dict(r, rid=rid) for rid, e in X.items() for r in e["kill_jobs"]]
    pr(f"\nD. The job to kill ({len(K)} plays with it and energy: up on numbers, the strong side while a split is out, the main fight against no monk). The midline of")
    pr("   the team with the job, in that fight; a player counts as out where he was out for half the stretch or more.")
    pr(f"   {'':30} {'plays':>6} {'with midline read':>17} {'one or more out':>15} {'out a second or more':>20} {'lowest midline player, mean':>27}")
    res["kill jobs"] = {}
    for name, fn in (("did not kill", lambda r: not r["met"]), ("killed", lambda r: r["met"])):
        Z = [r for r in K if fn(r)]; R = [r for r in Z if r["n"]]
        if not Z: continue
        o = res["kill jobs"][name] = {"plays": len(Z), "with midline read": len(R), "one or more out": sum(bool(r["out"]) for r in R) / max(len(R), 1),
                                      "out a second or more": sum(any(x["out_s"] for x in r["midline"]) for r in R) / max(len(R), 1),
                                      "lowest midline player": mean([min(x["low"] for x in r["midline"]) for r in R])}
        pr(f"   {name:30} {len(Z):6} {len(R):17} {100 * o['one or more out']:14.1f}% {100 * o['out a second or more']:19.1f}% {f(o['lowest midline player'], '27.1f')}")
    pr("   His word: a team's midline out of energy is, rarely, why it does not kill. The table says how rarely, and whether it is rarer where the team killed.")
    # E. moments to look at
    cl = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
    link = lambda rid, t: f"{' v '.join(idx[rid]['teams'])}, {idx[rid]['map']}, {str(idx[rid]['date'])[:10]}, {cl(t)}: https://gvg.report/report/{rid}#map"
    pr("\nE. Moments to look at (the time is the death, or the start of the stretch)")
    pick = sorted([d for d in with_m if d["all_out"] and d["n"] >= 2], key=lambda d: (d["rid"], d["t"]))
    seen, shown = set(), []
    for d in sorted(pick, key=lambda d: -d["n"]):
        if d["rid"] in seen: continue
        seen.add(d["rid"]); shown.append(d)
        if len(shown) >= 6: break
    res["moments"] = {"every monk out": [], "drained": [], "midline out": []}
    pr("   every monk in the fight out (two or more monks):")
    for d in shown:
        pr(f"     {link(d['rid'], d['t'])}\n        {energy.say_death(d)}"); res["moments"]["every monk out"].append({"rid": d["rid"], "t": d["t"], "sentence": energy.say_death(d)})
    drained = sorted([(max((r["account"]["taken"] for r in d["monks"] if r["out"] == "yes" and r.get("account")), default=0), d) for d in with_m if d["out"]], key=lambda x: -x[0])
    seen, k = set(), 0
    pr("   a monk out at a death who had the most taken from him in the minute before:")
    for v, d in drained:
        if d["rid"] in seen or v < 20: continue
        seen.add(d["rid"]); k += 1
        pr(f"     {link(d['rid'], d['t'])}\n        {energy.say_death(d)}"); res["moments"]["drained"].append({"rid": d["rid"], "t": d["t"], "sentence": energy.say_death(d)})
        if k >= 5: break
    nk = sorted([r for r in K if not r["met"] and r["out"]], key=lambda r: -max(x["out_s"] for x in r["midline"]))
    seen, k = set(), 0
    pr("   a team with the job to kill that did not, a midline player of it out for half the stretch or more:")
    for r in nk:
        if r["rid"] in seen: continue
        seen.add(r["rid"]); k += 1
        pr(f"     {link(r['rid'], r['t0'])}\n        {energy.say_no_kill(r)}"); res["moments"]["midline out"].append({"rid": r["rid"], "t": r["t0"], "sentence": energy.say_no_kill(r)})
        if k >= 5: break
    if out_json: json.dump(res, open(out_json, "w"), indent=1, default=float)
    return res


# ---- stage X3: which missed chances and which measures matter (REDESIGN.md "Execution"; R-713, R-285, R-708, R-714, R-715; ENGINE_NOTES section 44)
X3_BUT = 1          # the bar: the 90% range over whole matches clear of no difference, and the right sign in every group of matches but this many (cache.fold_of);
                    # set on 2026-11-24 against the same test on shuffled records: 49 measures pass, 1, 3 and 4 in three shuffles (about 6% by chance)
X3_LEADS = ((-3.0, -1.5), (-1.5, -0.5), (-0.5, 0.0), (0.0, 0.5), (0.5, 1.0), (1.0, 1.5), (1.5, 3.0), (3.0, 8.1))     # R-708: when a part of the package landed


_x3_bare = lambda n: n.replace(" (PvP)", "").replace(" PvP", "")


def _x3_situation(r, prots=None):
    """The kill attempt's situation at the first big hit, nothing after it (a prot or heal cast changes the damage that lands, so the damage is not here):
    who the target is, prots on him, his health and its ceiling, his healers in range, hexes, distance from his group, how many attack him.
    `prots(r)`: the count of prots to hold level in place of those on him at the first big hit, for a kind which itself changes that count: a block or
    spell immunity (itself one of them: held level with the rest it is set against the other prots, not against no such prot; a block read backwards for
    that alone), a strip before the first big hit (the prot it took is gone by then: the prots before the strip are held level) and Shadow Shroud (no
    enchantment can be cast on him: none held level). Found 2026-11-28, after the full run at 90223ed."""
    z = r.get("state") or {}
    hp = z.get("health_pct")
    return [1.0 if r["target_class"] == "healer" else 0.0, min(prots(r) if prots else len(r["prots_up"]), 2), (hp if hp is not None else 100) / 100.0, 1.0 if hp is None else 0.0,
            z.get("ceiling", 1.0), min(z.get("healers_in_range", 0), 4), min(z.get("hexes", 0), 3), 1.0 if z.get("from_group") else 0.0,
            math.log1p(z.get("from_group") or 0) / 7.0, min(len(r["attackers"]), 5)]


def _x3_strips(r):
    """The strips of a prot on an attempt as [s against the first big hit, ...]: the strip's rows (R-835) where the record has them, else the older `at`."""
    rows = r["strip"].get("rows")
    return [x for x in rows if x[3]] if rows is not None else [[a] for a, prot in r["strip"].get("at", []) if prot]


def _x3_before(r):
    """The prots on him before any strip: those at the first big hit and those a strip took before it."""
    return len(r["prots_up"]) + sum(1 for x in _x3_strips(r) if x[0] < 0)


def _x3_expected(A, key="_exp", prots=None):
    """Each attempt's expected kill from its situation alone, by a model fitted without its group of matches (`_exp`): like with like on unseen matches.
    `prots` as in `_x3_situation`, the expectation then kept under `key`."""
    from sklearn.linear_model import LogisticRegression
    from cache import fold_of, FOLDS
    X = np.array([_x3_situation(r, prots) for r in A]); y = np.array([r["killed"] for r in A], dtype=float); g = np.array([fold_of(r["rid"]) for r in A])
    e = np.zeros(len(A))
    for k in range(FOLDS):
        te = g == k
        if te.any(): e[te] = LogisticRegression(max_iter=2000).fit(X[~te], y[~te]).predict_proba(X[te])[:, 1]
    for r, v in zip(A, e): r[key] = float(v)


def _x3_diff(T, Mi, n=400, key="_exp"):
    """Taken against missed in killed less expected, points, with its 90% range over whole matches, and the groups of matches in which each sign fell."""
    from cache import fold_of
    by = collections.defaultdict(lambda: [[], []])
    for i, L in enumerate((T, Mi)):
        for r in L: by[r["rid"]][i].append(r["killed"] - r[key])
    rids = sorted(by); rng = np.random.default_rng(7)
    def d(R):
        a = [v for x in R for v in by[x][0]]; b = [v for x in R for v in by[x][1]]
        return 100 * (np.mean(a) - np.mean(b)) if a and b else None
    bs = [x for x in (d(list(rng.choice(rids, len(rids)))) for _ in range(n)) if x is not None]
    fold = collections.defaultdict(list)
    for x in rids: fold[fold_of(x)].append(x)
    signs = [v for v in (d(R) for R in fold.values()) if v is not None]
    return d(rids), float(np.percentile(bs, 5)), float(np.percentile(bs, 95)), signs


def _x3_diff_alive(T, Mi, at, n=400, key="_exp"):
    """As `_x3_diff`, each attempt of T set against those of Mi whose target was still alive when its own part landed (`at(r)`, seconds after the first
    big hit; `s` is the first big hit to the outcome): a part can land late only on a target who has lived that long, so set against every attempt a late
    part reads as killing less whatever it did. Killed less expected, points, its 90% range over whole matches, and the sign in each group of matches."""
    from cache import fold_of
    rids = sorted({r["rid"] for r in T} | {r["rid"] for r in Mi}); ix = {x: i for i, x in enumerate(rids)}
    Ms = sorted(Mi, key=lambda r: -r["s"])                                    # the longest lived first: those alive at u are a run from the start
    ms, mv, mr = np.array([r["s"] for r in Ms]), np.array([r["killed"] - r[key] for r in Ms], float), np.array([ix[r["rid"]] for r in Ms])
    tu, tv, tr = np.array([at(r) for r in T], float), np.array([r["killed"] - r[key] for r in T], float), np.array([ix[r["rid"]] for r in T])
    upto = np.searchsorted(-ms, -tu, side="right")                            # how many of Mi were alive at each landing
    def d(w):
        wm, wt = w[mr], w[tr]
        cw, cv = np.concatenate(([0.], np.cumsum(wm))), np.concatenate(([0.], np.cumsum(wm * mv)))
        ok = (cw[upto] > 0) & (wt > 0)
        return 100 * float(np.sum(wt[ok] * (tv[ok] - cv[upto][ok] / cw[upto][ok])) / np.sum(wt[ok])) if ok.any() else None
    rng = np.random.default_rng(7)
    bs = [x for x in (d(np.bincount(rng.integers(0, len(rids), len(rids)), minlength=len(rids)).astype(float)) for _ in range(n)) if x is not None]
    folds = np.array([fold_of(x) for x in rids])
    signs = [v for v in (d((folds == k).astype(float)) for k in sorted(set(folds))) if v is not None]
    return d(np.ones(len(rids))), float(np.percentile(bs, 5)), float(np.percentile(bs, 95)), signs


def _x3_word(d, lo, hi, signs, want):
    """passes, reads backwards (R-285: never a fault), or fails; want is +1 or -1."""
    if lo * want > 0 and hi * want > 0 and sum(1 for s in signs if s * want > 0) >= len(signs) - X3_BUT: return "passes"
    if lo * want < 0 and hi * want < 0: return "reads backwards"
    return "fails"


def x3_kinds():
    """Each kind of missed chance as (taken, missed, late): the one reading, `execution.chance_tests`, which the faults listed on a death use too."""
    return __import__("execution").chance_tests()


def x3_attempts(A, pr, res):
    """Stage X3 for the missed chances (R-713): among the attempts where a kind of chance was there for a side, taken against missed in what the spike did,
    like with like on unseen matches. A kind that passes may be told as a fault (stage X4, with R-714 for which misses are listed); one that fails or reads
    backwards (R-285) is never one."""
    import execution as EX
    if any("interrupts_at" not in r["pressure"] for r in A): raise ValueError("the kill attempts carry no times: run moments.py all again on this engine (R-460)")
    _x3_expected(A)
    pr(f"\nG. Stage X3: each kind of missed chance tested on unseen matches (R-713). Among the attempts where the chance was there for that side, those where it was")
    pr("   taken (by anyone in time, R-715) against those where it was missed, all within the first 1.5 s; like with like = killed less the kill expected from the")
    pr("   situation at the first big hit (target, prots on him, health and ceiling, healers in range, hexes, distance from his group, attackers), the expectation fitted")
    pr(f"   without the attempt's group of matches. Passes: the 90% range over whole matches clear, and the right sign in every group of matches but {X3_BUT}.")
    pr(f"   {'':10} {'side':8} {'taken':>16} {'missed':>16} {'like with like, points':>30} {'groups':>7}  verdict          late (apart)")
    raw = lambda L: 100 * float(np.mean([r["killed"] for r in L])) if L else float("nan")
    res["x3"] = {}
    _x3_expected(A, "_exp_strip", _x3_before)             # the strip is set against the prots on him before any strip (a strip before the first big hit has lowered the count by then)
    for kind, side, words in EX.MISSED_KINDS:
        tk, mi, late = x3_kinds()[kind]
        T = [r for r in A if tk(r)]; Mi = [r for r in A if mi(r)]; L = [r for r in A if late(r)]
        if kind == "strip" and any("rows" in r["strip"] for r in A):      # R-835: the missed chance is a prot on him before the spike and no strip, so its like is the strip that
            T = [r for r in T if any((x[3] or x[4]) and x[0] < 0 for x in r["strip"]["rows"])]      # took a prot (a heal too on a burst) before the first big hit; a strip during it is set
            words = words + " (taken: the strip before the first big hit; a strip during it is read in section H against its own like)"      # against an enchantment that landed and stayed (section H)
        want = -1 if side == "defence" else +1
        if len(T) < MIN_PLAYS or len(Mi) < MIN_PLAYS:
            res["x3"][kind] = {"verdict": "too few", "n": [len(T), len(Mi)]}; pr(f"   {kind:10} {side:8} too few ({len(T)} taken, {len(Mi)} missed)"); continue
        d, lo, hi, signs = _x3_diff(T, Mi, key="_exp_strip" if kind == "strip" else "_exp")
        w = _x3_word(d, lo, hi, signs, want)
        right = sum(1 for s in signs if s * want > 0)
        res["x3"][kind] = {"side": side, "words": words, "verdict": w, "taken": [len(T), raw(T)], "missed": [len(Mi), raw(Mi)], "difference": d, "range": [lo, hi],
                           "groups_right": [right, len(signs)], "late": [len(L), raw(L)]}
        pr(f"   {kind:10} {side:8} {len(T):5} {raw(T):5.1f}% killed {len(Mi):5} {raw(Mi):5.1f}% {d:+8.1f} ({lo:+6.1f} to {hi:+6.1f})       {right:2}/{len(signs):<2}  {w:16} "
           + (f"{len(L)}, {raw(L):.1f}% killed" if L else ""))
    ok = [k for k, v in res["x3"].items() if v["verdict"] == "passes"]
    pr(f"   Checked kinds that may be told as faults: {', '.join(ok) or 'none'}; not faults: {', '.join(k for k in res['x3'] if k not in ok) or 'none'}.")
    res["faults_told"] = list(EX.FAULT_KINDS)
    res["faults_ruled"] = list(EX.RULED_KINDS)            # told as faults by his ruling whatever this test says, its verdict beside them (R-744; `execution.ruled_check` reads it here)
    back = [k for k in EX.RULED_KINDS if res["x3"].get(k, {}).get("verdict") == "reads backwards"]
    pr(f"   Told as faults by his ruling whatever the check shows (R-744): {', '.join(EX.RULED_KINDS)}" + (f"; reading backwards, to bring to him: {', '.join(back)}." if back else "."))
    byr = [k for k in EX.FAULT_KINDS if k in EX.FAULT_BY_RULING]
    for k in byr:                                         # R-805: the interrupt on a spike skill is a fault on a spike by his ruling; the check stands beside it and a failing one is brought to him
        v = res["x3"].get(k, {}).get("verdict")
        pr(f"   Told as a fault on a spike by his ruling (R-805), the check beside it: {k}: {v}" + ("." if v == "passes" else ": to bring to him (R-744)." if v in ("fails", "reads backwards") else " on this file (a full run decides)."))
    res["faults_by_ruling"] = byr
    if set(ok) - set(EX.FAULT_KINDS) - set(EX.RULED_KINDS) or set(EX.FAULT_KINDS) - set(ok) - set(byr):       # a kind he rules by name is told whatever this shows: its passing is no difference       # the engine lists the kinds in execution.FAULT_KINDS (stage X4): where this test no longer agrees on a checked kind, the report stops (R-460)
        res["faults_differ"] = f"the engine tells {', '.join(EX.FAULT_KINDS)} as faults (execution.FAULT_KINDS) and this test passes {', '.join(ok) or 'none'}"
        pr(f"   FAULT: {res['faults_differ']}: set execution.FAULT_KINDS to the kinds that pass and run again.")


def x3_parts(A, D, pr, res):
    """Section H: the kinds of stages 3 and 4 and of the match report's readings, each checked once on unseen matches by the same yardstick as section G
    (killed less the kill expected from the situation, fitted without the attempt's group of matches; passes as there: the range clear and the sign it
    should have in every group of matches but X3_BUT). Each row is the attempts with the thing named against those without it, and says which way it
    should read if it matters (kills more, or kills less). Two kinds are set against what they should be (2026-11-28, after the full run at 90223ed):
    a prot which is itself the thing named (a block, spell immunity) is left out of the situation's count of prots (`exp`: else it is set against the other
    prots, and a block read backwards); the target's own play (a stance) is set against the same players in the same matches out of it (`same`: else a
    warrior in Frenzy is set against every player who is no monk, and the players who carry it are killed less than the rest whatever they do). The
    figure against every attempt is kept beside it (`against_all`). The rows on the strip, on their monks and on Shadow Shroud (2026-11-28, his ask: why do
    these fail) are evidence beside the kinds of section G, which stand as they are: a strip by when it came (before the first big hit, the prots before it
    held level and a strip that left no prot counted; or in the 1.5 s after it), a prot or heal of the monks' for the target interrupted (against cast and
    none interrupted: an interrupt can only land on a monk who casts, and where the monks cast nothing the spike kills anyway), a monk knocked down, and
    Shadow Shroud against the same team's other spikes with no prots held level. A fault by his ruling stands whatever this shows, the result beside it (R-744); a why
    nobody ruled a fault is only ever a why. On the spikes and bursts, then on the times a player was kept in danger (their situation is thinner: that
    record keeps no health or healers at the start)."""
    import execution as EX
    CH = EX.CHANCE_S
    raw = lambda L: 100 * float(np.mean([r["killed"] for r in L])) if L else float("nan")
    res["parts"] = {}
    def rows(title, L, kinds):
        pr(f"\n{title}")
        pr(f"   {'':52} {'should':>11} {'with it':>18} {'without it':>18} {'like with like, points':>28} {'groups':>7}  verdict")
        for name, status, want, has, hasnt, *how in kinds:
            how = how[0] if how else {}
            T, O = [r for r in L if has(r)], [r for r in L if hasnt(r)]
            ek, allp = how.get("exp", "_exp"), None
            if how.get("same"):
                sk = how["same"] if callable(how["same"]) else (lambda r: (r["rid"], r["id"]))         # the same players, or the same team, in the same matches
                who = {sk(r) for r in T}
                allp, O = O, [r for r in O if sk(r) in who]
            key = f"{title.split(':')[0]} | {name}"
            if len(T) < MIN_PLAYS or len(O) < MIN_PLAYS:
                res["parts"][key] = {"status": status, "verdict": "too few", "n": [len(T), len(O)]}
                pr(f"   {name:52} too few ({len(T)} with it, {len(O)} without it)"); continue
            d, lo, hi, signs = _x3_diff(T, O, key=ek)
            w = _x3_word(d, lo, hi, signs, want); right = sum(1 for s_ in signs if s_ * want > 0)
            o = res["parts"][key] = {"status": status, "should": "kill more" if want > 0 else "kill less", "verdict": w, "with": [len(T), raw(T)], "without": [len(O), raw(O)], "difference": d, "range": [lo, hi], "groups_right": [right, len(signs)]}
            pr(f"   {name:52} {'kill more' if want > 0 else 'kill less':>11} {len(T):6} {raw(T):5.1f}% killed {len(O):6} {raw(O):5.1f}% {d:+8.1f} ({lo:+6.1f} to {hi:+6.1f})     {right:2}/{len(signs):<2}  {w}  [{status}]")
            if how.get("say"): o["against"] = how["say"]; pr(f"   {'':52} ({how['say']})")
            if name in EX.BY_NAME:                           # R-842: kept by his name though short of the groups bar; the check beside it, and brought to him where it reads backwards (R-744)
                o["by_name"] = EX.BY_NAME[name]
                pr(f"   {'':52} (kept by his ruling, {EX.BY_NAME[name]}, whatever the groups bar says" + ("; READS BACKWARDS: to bring to him (R-744))" if w == "reads backwards" else ")"))
            if allp is not None or ek != "_exp":         # the figure the plain test gives, kept beside it: against every attempt without it, the situation as for the other kinds
                a_ = O if allp is None else allp
                d2, lo2, hi2, s2 = _x3_diff(T, a_)
                o["against_all"] = {"without": [len(a_), raw(a_)], "difference": d2, "range": [lo2, hi2], "groups_right": [sum(1 for s_ in s2 if s_ * want > 0), len(s2)], "verdict": _x3_word(d2, lo2, hi2, s2, want)}
                pr(f"   {'':52} (the plain test, {'against every attempt without it' if allp is not None else 'the prots on him at the first big hit held level, as for the other kinds'}: {len(a_):6} {raw(a_):5.1f}% {d2:+6.1f} ({lo2:+6.1f} to {hi2:+6.1f}), {o['against_all']['groups_right'][0]}/{len(s2)}, {o['against_all']['verdict']})")
    dw_missed = lambda r: any(x["kind"] == "deep wound" and x.get("chance") for x in r["missed"])
    dw_in_time = lambda r: bool((r.get("deep_wound") or {}).get("on")) or ((r.get("deep_wound") or {}).get("at") is not None and r["deep_wound"]["at"] <= CH)
    it = lambda r: r.get("into") or {}
    S = [r for r in A if r.get("pact") is None]
    others = lambda r, names: sum(1 for n in r["prots_up"] if _x3_bare(n) not in {_x3_bare(x) for x in names})
    _x3_expected(A, "_exp_block", lambda r: others(r, it(r).get("blocks") or ()))
    _x3_expected(A, "_exp_immune", lambda r: others(r, it(r).get("immune") or ()))
    mostly = lambda r: bool(it(r).get("attacks")) and it(r)["attacks"] > EX.BLOCK_SHARE * (it(r)["attacks"] + (it(r).get("spells") or 0))       # R-831
    rows_ = lambda r: r["strip"].get("rows") or []                                            # R-835: [s against the first big hit, enchantment, strip, a prot, a heal, deals damage]
    spk, bst = (lambda r: r.get("hurt") is None), (lambda r: r.get("hurt") is not None)
    no_strip = lambda r: _x3_before(r) > 0 and not EX.strip_effective(r) and any(x["kind"] == "strip" and x.get("chance") for x in r["missed"])
    _x3_expected(A, "_exp_noprot", lambda r: 0)
    from common import skill_row
    is_ench = lambda n: "Enchantment" in ((skill_row(None, n) or {}).get("type") or "")
    # a strip during the spike can only take what the monks put on him, so it is set against the attempts where an enchantment prot or heal landed on him during
    # it (begun from 1 s before the first big hit to SPIKE_S after it, finished) and no strip had taken one before; `took`: the prots and heals a strip took then
    during = lambda r: any(o == "finished" and -1 <= d_ <= EX.SPIKE_S and is_ench(n) for n, d_, o in r["prots_cast"] + r["heals_cast"]) and not any(x[0] < 0 and (x[3] or x[4]) for x in rows_(r))
    took = lambda r: [x for x in rows_(r) if 0 <= x[0] <= EX.SPIKE_S and (x[3] or x[4])]
    cast = lambda r: [o for _n, d_, o in r["prots_cast"] + r["heals_cast"] if d_ <= CH]       # how each prot or heal his monks began for him in time ended
    down = lambda r: any(q.get("down") for q in r.get("monks") or ())                         # R-836: a monk in reach knocked down as the spike lands, casting or not
    rows("H1. On the spikes and bursts: the target's own play, what the spike went into, Deep Wound, Shadow Shroud, his monks stopped", S, (
        ("a damage-raising stance up on him (R-740)", "a fault by his ruling", +1, lambda r: any(x["fault"] for x in r.get("stance") or ()), lambda r: not any(x["fault"] for x in r.get("stance") or ()),
         {"same": True, "say": "against the same players in the same matches, out of a stance"}),
        ("a block up on him, over a third of the spike attacks", "a why of the attack's (R-831)", -1, lambda r: bool(mostly(r) and it(r).get("blocks")), lambda r: bool(mostly(r) and not it(r).get("blocks")),
         {"exp": "_exp_block", "say": "the block itself left out of the prots held level; the other prots on him still are"}),
        ("spell immunity up on him, the spike with spells in it", "a why of the attack's", -1, lambda r: bool(it(r).get("spells") and it(r).get("immune")), lambda r: bool(it(r).get("spells") and not it(r).get("immune")),
         {"exp": "_exp_immune", "say": "the immunity itself left out of the prots held level"}),
        ("Deep Wound carried and not on him in time (R-751)", "a why of the attack's", -1, lambda r: bool((r.get("deep_wound") or {}).get("missing")), dw_in_time),
        ("Deep Wound left on him, a removal ready (R-725)", "a fault by his ruling", +1, dw_missed, lambda r: r.get("dw") in ("off", "left") and not dw_missed(r)),
        ("Shadow Shroud on him at the spike", "context: the attack's good play", +1, lambda r: bool(r.get("shroud")), lambda r: not r.get("shroud")),
        ("a monk of his stopped at the spike", "context: the attack's good play", +1, lambda r: bool(r.get("monks")), lambda r: not r.get("monks")),
        ("Shadow Shroud, against the same team's other spikes", "the attack's good play (R-849)", +1, lambda r: bool(r.get("shroud")), lambda r: not r.get("shroud"),
         {"exp": "_exp_noprot", "same": lambda r: (r["rid"], r["tm"]), "say": "no prots held level (none can be cast on him); the same teams in the same matches"}),
        ("a spike: a prot stripped before the first big hit", "the strip that matters (R-835)", +1, lambda r: spk(r) and any(x[3] and x[0] < 0 for x in rows_(r)), lambda r: spk(r) and no_strip(r),
         {"exp": "_exp_strip", "say": "against prots on him before, a strip ready and none that matters; the prots before the strip held level"}),
        ("a burst: a prot or heal stripped before it", "the strip that matters (R-835)", +1, lambda r: bst(r) and any((x[3] or x[4]) and x[0] < 0 for x in rows_(r)), lambda r: bst(r) and no_strip(r),
         {"exp": "_exp_strip", "say": "against the same, on bursts"}),
        ("a spike: a strip took a prot or heal that landed during it", "the strip that matters (R-835)", +1, lambda r: spk(r) and during(r) and bool(took(r)), lambda r: spk(r) and during(r) and not took(r),
         {"exp": "_exp_strip", "say": "against an enchantment prot or heal that landed on him during it and no strip took: a strip can only take what the monks put on"}),
        ("a spike:   ... the strip dealing damage (Shatter)", "the strip that matters (R-835)", +1, lambda r: spk(r) and during(r) and any(x[5] for x in took(r)), lambda r: spk(r) and during(r) and not took(r), {"exp": "_exp_strip"}),
        ("a spike:   ... the strip dealing none", "the strip that matters (R-839)", +1, lambda r: spk(r) and during(r) and bool(took(r)) and not any(x[5] for x in took(r)), lambda r: spk(r) and during(r) and not took(r), {"exp": "_exp_strip"}),
        ("a spike: a damaging strip during it that took neither", "damage like any other, no strip (R-840)", +1, lambda r: spk(r) and not EX.strip_effective(r) and any(x[5] and 0 <= x[0] <= EX.SPIKE_S for x in rows_(r)),
         lambda r: spk(r) and not rows_(r), {"say": "against the spikes with no strip at all; evidence only: its damage is in the spike's own sum"}),
        ("a burst: a strip took a prot or heal that landed during it", "the strip that matters (R-835)", +1, lambda r: bst(r) and during(r) and bool(took(r)), lambda r: bst(r) and during(r) and not took(r),
         {"exp": "_exp_strip", "say": "against the same, on bursts"}),
        ("a prot or heal of his monks' for him interrupted", "the attack's good play (R-836)", +1, lambda r: "interrupted" in cast(r), lambda r: bool(cast(r)) and "interrupted" not in cast(r)),
        ("one of his monks knocked down at the spike", "the attack's good play (R-836)", +1, down, lambda r: not down(r))))
    B = [r for r in A if r.get("hurt") is not None]
    ints = lambda r: [x for x in r["missed"] if x["kind"] == "interrupt" and x.get("at", 0) <= CH]
    rows("H2. The interrupt on a burst on a hurt player: not asked, never a fault (R-805); kept as evidence", B, (
        ("an interrupt ready and the skill went off", "not a fault (R-805)", +1, lambda r: any(x.get("chance") for x in ints(r)), lambda r: any(x.get("taken") for x in ints(r)) and not any(x.get("chance") for x in ints(r))),))
    P = [dict(r, rid=rid) for rid, fc in D["flag_cost"].items() for r in (fc.get("pressure") or []) if r.get("after_spike") is None and r.get("pact") is None]
    if P:
        _x3_expected(P)
        tk = lambda key: (lambda r: any(d <= CH and o == "finished" for _, d, o in r[key]))
        ms = lambda kind: (lambda r: any(x["kind"] == kind and x.get("chance") for x in r["missed"]))
        rows(f"H3. On the {len(P):,} times a player was kept in danger: a prot, a heal, Deep Wound left on him", P, (
            ("a prot ready and not cast on him", "a fault (checked)", +1, lambda r: ms("prot")(r) and not tk("prots_cast")(r), tk("prots_cast")),
            ("a heal ready and not cast on him", "a fault (checked)", +1, lambda r: ms("heal")(r) and not tk("heals_cast")(r), tk("heals_cast")),
            ("Deep Wound left on him, a removal ready (R-725)", "a fault by his ruling", +1, dw_missed, lambda r: r.get("dw") in ("off", "left") and not dw_missed(r))))
    back = [k for k, v in res["parts"].items() if v.get("verdict") == "reads backwards" and "ruling" in v["status"]]
    pr("   A fault by his ruling stands whatever this shows (R-744)" + (f"; reading backwards, to bring to him: {'; '.join(back)}." if back else "; none of them reads backwards."))


def x3_together(A, pr, res):
    """R-708: how close together the parts of the package must land, measured: by when the strip (of a prot) and the first interrupt on his monks landed against the
    first big hit, killed less expected against the attempts where that part was ready and not done at all (needs `_x3_expected` first).
    A part that landed after the first big hit is tested against its own like (`_x3_diff_alive`): the attempts with it ready and not done whose target
    was still alive when it landed (`s`, the first big hit to the outcome). A part can land late only on a target who has lived that long, so against
    every such attempt a late part reads as killing less whatever it did (at f7165b1: the strip at 3 s or later -6.2, the interrupt on his monks -22.0).
    The figure against every attempt is kept beside it (`plain`)."""
    pr("\nI. The spike package together (R-708): by when the part landed against the first big hit, killed less expected against the same attempts with the part ready")
    pr("   and not done; after the first big hit, against those of them whose target was still alive when it landed (points, 90% range over whole matches; in brackets")
    pr("   the figure against every such attempt, which a late part cannot be set against); blank under the floor of attempts")
    res["together"] = {}
    for part in ("strip", "pressure"):
        if part == "strip":
            first = lambda r: min((a for a, prot in r["strip"].get("at", []) if prot), default=None) if r["prots_up"] else None
            none = [r for r in A if r["prots_up"] and not r["strip"]["n"] and any(x["kind"] == "strip" and x.get("chance") for x in r["missed"])]
        else:
            first = lambda r: min(r["pressure"].get("interrupts_at") or [None], key=lambda v: 99 if v is None else v)
            none = [r for r in A if not r["pressure"]["interrupts"] and any(x["kind"] == "pressure" and x.get("chance") for x in r["missed"])]
        o = res["together"][part] = {"against": len(none), "rows": []}
        pr(f"   {'the strip of a prot' if part == 'strip' else 'the first interrupt on his monks'}, against {len(none)} attempts with it ready and not done")
        for lo_, hi_ in X3_LEADS:
            T = [r for r in A if first(r) is not None and lo_ <= first(r) < hi_]
            like = none if lo_ <= 0 else [r for r in none if r["s"] >= lo_]            # the floor: those still alive as the stretch begins
            if len(T) < MIN_PLAYS or len(like) < MIN_PLAYS: o["rows"].append([lo_, hi_, len(T), None]); pr(f"     {lo_:+5.1f} to {hi_:+5.1f} s {len(T):6}"); continue
            plain = ""
            if lo_ > 0:
                d, lo, hi, _ = _x3_diff_alive(T, none, first)
                d0, lo0, hi0, _ = _x3_diff(T, none)
                plain = f"   [{d0:+.1f} against all {len(none)}]"
            else: d, lo, hi, _ = _x3_diff(T, none)
            o["rows"].append([lo_, hi_, len(T), d, lo, hi] + ([{"plain": [d0, lo0, hi0]}] if lo_ > 0 else []))
            pr(f"     {lo_:+5.1f} to {hi_:+5.1f} s {len(T):6}   {d:+6.1f} ({lo:+.1f} to {hi:+.1f}){'' if lo <= 0 <= hi else '  clear'}{plain}")


def _x3_split(X, side, key):
    """The upper and lower third of a measure on unseen matches: the thirds cut on the other groups of matches, each play placed by its own group's cuts."""
    from cache import fold_of, FOLDS
    V = [(c["x"][side][key], c) for c in X if c["x"][side].get(key) is not None]
    if len(V) < 3 * MIN_PLAYS: return None
    a, b = [], []
    for k in range(FOLDS):
        tr = sorted(v for v, c in V if fold_of(c["rid"]) != k); te = [(v, c) for v, c in V if fold_of(c["rid"]) == k]
        if not tr or not te or tr[0] == tr[-1]: continue
        lo, hi = tr[len(tr) // 3], tr[(2 * len(tr)) // 3]
        if lo != hi: a += [c for v, c in te if v >= hi]; b += [c for v, c in te if v <= lo]
        elif lo == tr[0]: a += [c for v, c in te if v > lo]; b += [c for v, c in te if v <= lo]          # mostly nothing: any against none
        else: a += [c for v, c in te if v >= lo]; b += [c for v, c in te if v < lo]
    return (a, b) if len(a) >= MIN_PLAYS and len(b) >= MIN_PLAYS else None


def _x3_measure(a, b, want, y):
    """One measure's verdict: the difference in y (upper third less lower), its range, the groups' signs, and the same comparison on the 60 s before."""
    from cache import fold_of
    ia = {id(c) for c in a}
    for c in a + b: c["_y"] = y(c)
    d, lo, hi, na, nb = _num_range(a + b, lambda c: id(c) in ia, lambda c: True)
    signs = []
    for k in sorted({fold_of(c["rid"]) for c in a + b}):
        A_ = [c["_y"] for c in a if fold_of(c["rid"]) == k]; B_ = [c["_y"] for c in b if fold_of(c["rid"]) == k]
        if A_ and B_: signs.append(np.mean(A_) - np.mean(B_))
    pa, pb = [c for c in a if c["pre"] is not None], [c for c in b if c["pre"] is not None]
    for c in pa + pb: c["_y"] = c["pre"]
    ipa = {id(c) for c in pa}
    pre = _num_range(pa + pb, lambda c: id(c) in ipa, lambda c: True)[:3] if len(pa) >= MIN_PLAYS and len(pb) >= MIN_PLAYS else (None, None, None)
    w = _x3_word(d, lo, hi, signs, want) if want else "no direction"
    if w == "passes" and pre[0] is not None and not (pre[1] <= 0 <= pre[2]) and abs(pre[0]) >= abs(d) / 2: w = "marks the situation"
    return {"difference": float(d), "range": [float(lo), float(hi)], "n": [len(a), len(b)], "groups_right": [sum(1 for s in signs if want and s * want > 0), len(signs)],
            "before": None if pre[0] is None else float(pre[0]), "verdict": w}


def x3_measures(C, pr, res, outcomes, shuffles=3):
    """Stage X3 for the execution measures: each with a direction, for each kind of play and each side, upper third against lower on unseen matches (`_x3_split`)
    against each outcome; the same test on records shuffled among plays of the same kind gives how many pass by chance alone. Read twice: against the two
    outcomes every play has (`outcomes`), then against the outcome of its own a kind of play has (`exec_own`: the split holding, the run capped or stopped),
    on the rows whose job it is; the two are counted apart, each against its own shuffles."""
    import execution as EX, random
    own_of = lambda c: c["own"][1]
    def run(C_, keep, own):
        n = collections.Counter()
        for kind, _ in EXEC_KINDS:
            X = [c for c in C_ if c["kind"] == kind]
            if own:
                X = [c for c in X if c.get("own") is not None]
                outs = ((X[0]["own"][0], own_of, "%"),) if X else ()
            else: outs = outcomes
            if not outs: continue
            for side, sg in (("own", 1), ("their", -1)):
                for k in EX.KEYS:
                    sp = _x3_split(X, side, k)
                    for name, y, _u in outs:
                        if sp is None: n["too few"] += 1; continue
                        v = _x3_measure(*sp, sg * EX.SIGN[k], y); n[v["verdict"]] += 1
                        if keep is not None: keep.setdefault(kind, {}).setdefault(side, {}).setdefault(k, {})[name] = v
        return n
    def shuffled(s):
        rng, S = random.Random(s), []
        for kind, _ in EXEC_KINDS:
            X = [dict(c) for c in C if c["kind"] == kind]; xs = [c["x"] for c in X]; rng.shuffle(xs)
            S += [dict(c, x=x) for c, x in zip(X, xs)]
        return S
    o = res["x3"] = {"readings": {}, "own": {"readings": {}, "plays": {}}}
    real = o["count"] = dict(run(C, o["readings"], False))
    real_own = o["own"]["count"] = dict(run(C, o["own"]["readings"], True))
    chance, chance_own = [], []
    for s in range(1, shuffles + 1):
        S = shuffled(s)
        chance.append(run(S, None, False).get("passes", 0)); chance_own.append(run(S, None, True).get("passes", 0))
    o["by chance"], o["own"]["by chance"] = chance, chance_own
    said = lambda side: "the team making the play" if side == "own" else "the enemy it meets"
    pr(f"\nC. Stage X3: each measure tested on unseen matches (R-713, R-285). The thirds of a measure are cut on the other groups of matches and each play placed by them;")
    pr(f"   passes = the 90% range over whole matches clear, the right sign in every group but {X3_BUT}, and not told as well by the 60 s before (marks the situation).")
    pr(f"   Readings: " + "; ".join(f"{k} {v}" for k, v in sorted(real.items())) + f". The same test on records shuffled among plays of the same kind: "
       + ", ".join(str(x) for x in chance) + " pass by chance alone.")
    for kind in o["readings"]:
        for side in ("own", "their"):
            P_ = [(k, nm, v) for k, by in o["readings"][kind].get(side, {}).items() for nm, v in by.items() if v["verdict"] == "passes"]
            if P_: pr(f"   {kind}, {said(side)}: "
                      + "; ".join(f"{k} ({nm} {v['difference']:+.2f}, {v['groups_right'][0]}/{v['groups_right'][1]})" for k, nm, v in P_))
    pr(f"\nC2. The same test against the outcome of its own a kind of play has, from the side of the team making the play (% points; R-517, R-523, R-456): a split")
    pr("   holds when nobody on it dies, and the defence's side of it is a split player killed; a push on a flagger stops their flag, and the flagger's team gets it in.")
    pr("   Only the rows whose job it is: no join, leave or collapse told inside a split fight, no main team's row, no Shadow of Haste run.")
    pr(f"   Readings: " + "; ".join(f"{k} {v}" for k, v in sorted(real_own.items())) + f". On shuffled records: " + ", ".join(str(x) for x in chance_own) + " pass by chance alone.")
    for kind, _ in EXEC_KINDS:
        X = [c for c in C if c["kind"] == kind and c.get("own") is not None]
        if not X: continue
        name, rate = X[0]["own"][0], float(np.mean([own_of(c) for c in X]))
        o["own"]["plays"][kind] = {"outcome": name, "plays": len(X), "matches": len({c["rid"] for c in X}), "rate": rate}
        pr(f"   {kind}: {name} in {rate:.0f}% of {len(X):,} plays ({len({c['rid'] for c in X})} matches)")
        for side in ("own", "their"):
            by = o["own"]["readings"].get(kind, {}).get(side, {})
            for word in ("passes", "reads backwards", "marks the situation"):
                P_ = [(k, v[name]) for k, v in by.items() if name in v and v[name]["verdict"] == word]
                if P_: pr(f"      {said(side)}, {word}: " + "; ".join(f"{k} ({v['difference']:+.1f}, {v['range'][0]:+.1f} to {v['range'][1]:+.1f}, {v['groups_right'][0]}/{v['groups_right'][1]})" for k, v in P_))


def x3_thrown(D, pr, res):
    """Section J (R-837): the spikes thrown (`execution.thrown`: skills and attacks aimed at one player whose usual damage adds to 300 or more inside 3 s,
    whatever landed), and Aegis read on them, which no reading of the kill attempts can see (a spike Aegis stops lands nothing and is no attempt). Each
    row is the thrown spikes with the thing named against those with neither Aegis nor a block, like with like on unseen matches as elsewhere (killed
    less the kill expected from who the target is, his health, the damage aimed and how many aimed it, fitted without the spike's group of matches)."""
    from sklearn.linear_model import LogisticRegression
    from cache import fold_of, FOLDS
    T = [dict(r, rid=rid) for rid, fc in D["flag_cost"].items() for r in (fc.get("thrown") or [])]
    pr("\nJ. The spike thrown (R-837): what was aimed at a player, whatever landed")
    if not T:
        res["thrown"] = None; pr("   not in this plays file (made before the record): run moments.py all again on this engine."); return
    sit = lambda r: [1.0 if r["healer"] else 0.0, (r["health"] if r["health"] is not None else 100) / 100.0, 1.0 if r["health"] is None else 0.0, min(r["usual"], 1200) / 1000.0, min(len(r["by"]), 5)]
    X = np.array([sit(r) for r in T]); y = np.array([r["killed"] for r in T], dtype=float); g = np.array([fold_of(r["rid"]) for r in T])
    for k in range(FOLDS):
        te = g == k
        if te.any():
            e = LogisticRegression(max_iter=2000).fit(X[~te], y[~te]).predict_proba(X[te])[:, 1]
            for r, v in zip([r for r, f in zip(T, te) if f], e): r["_exp"] = float(v)
    raw = lambda L: 100 * float(np.mean([r["killed"] for r in L])) if L else float("nan")
    med = lambda L, k: float(np.median([r[k] for r in L])) if L else float("nan")
    res["thrown"] = {"spikes": len(T), "matches": len({r["rid"] for r in T}), "killed": raw(T), "landed_as_an_attempt": 100 * float(np.mean([r["attempt"] for r in T])), "rows": {}}
    pr(f"   {len(T):,} in {res['thrown']['matches']} matches; {raw(T):.1f}% killed; {res['thrown']['landed_as_an_attempt']:.0f}% landed as a kill attempt (400 landed inside 3 s, or a burst on a hurt player).")
    plain = [r for r in T if not r["aegis"] and not r["blocks"]]
    pr(f"   {'':46} {'spikes':>7} {'killed':>8} {'landed, middle':>15} {'an attempt':>11} {'like with like against neither':>34} {'groups':>7}  verdict")
    pr(f"   {'neither Aegis nor a block on him':46} {len(plain):7} {raw(plain):7.1f}% {med(plain, 'landed'):15.0f} {100 * np.mean([r['attempt'] for r in plain]):10.0f}%")
    for name, f in (("Aegis on him as the first skill lands", lambda r: bool(r["aegis"]) and r["aegis"][0] <= 0),
                    ("Aegis coming during it", lambda r: bool(r["aegis"]) and r["aegis"][0] > 0),
                    ("a block on him at its start, no Aegis", lambda r: not r["aegis"] and bool(r["blocks"]))):
        L = [r for r in T if f(r)]
        if len(L) < MIN_PLAYS:
            res["thrown"]["rows"][name] = {"verdict": "too few", "n": len(L)}; pr(f"   {name:46} {len(L):7}   too few"); continue
        d, lo, hi, signs = _x3_diff(L, plain); w = _x3_word(d, lo, hi, signs, -1); right = sum(1 for s_ in signs if s_ < 0)
        res["thrown"]["rows"][name] = {"n": len(L), "killed": raw(L), "landed_middle": med(L, "landed"), "attempt": 100 * float(np.mean([r["attempt"] for r in L])),
                                       "failed_spells": sum(len(r["failed"]) for r in L), "difference": d, "range": [lo, hi], "groups_right": [right, len(signs)], "verdict": w}
        pr(f"   {name:46} {len(L):7} {raw(L):7.1f}% {med(L, 'landed'):15.0f} {100 * np.mean([r['attempt'] for r in L]):10.0f}% {d:+14.1f} ({lo:+6.1f} to {hi:+6.1f})     {right:2}/{len(signs):<2}  {w}")
    # Aegis coming during a spike can only come to a player still alive, so the row above flatters it. Set against its own like: the plain spikes whose
    # target was still alive at the moment Aegis usually comes (the middle of its leads), both sides read for dying after that moment (`died`, R-837)
    name = "Aegis coming during it, against targets still alive"
    L = [r for r in T if r["aegis"] and r["aegis"][0] > 0]
    if any("died" not in r for r in T): pr(f"   {name:46} the record keeps no time of death (made before it): run moments.py all again on this engine.")
    elif len(L) >= MIN_PLAYS:
        at = float(np.median([r["aegis"][0] for r in L]))
        La = [r for r in L if r["died"] is None or r["died"] > r["aegis"][0]]
        Pa = [r for r in plain if r["died"] is None or r["died"] > at]
        d, lo, hi, signs = _x3_diff(La, Pa); w = _x3_word(d, lo, hi, signs, -1); right = sum(1 for s_ in signs if s_ < 0)
        res["thrown"]["rows"][name] = {"n": len(La), "killed": raw(La), "at": at, "against": [len(Pa), raw(Pa)], "difference": d, "range": [lo, hi], "groups_right": [right, len(signs)], "verdict": w}
        pr(f"   {name:46} {len(La):7} {raw(La):7.1f}% {'':15} {'':11} {d:+14.1f} ({lo:+6.1f} to {hi:+6.1f})     {right:2}/{len(signs):<2}  {w}")
        pr(f"   {'':46} (against the {len(Pa):,} plain spikes whose target was alive {at:.1f} s after the first skill, the middle of when Aegis came: {raw(Pa):.1f}% died after it)")
    ae = [r for r in T if r["aegis"]]
    pr(f"   Into Aegis: {len(ae):,} spikes thrown, {sum(len(r['failed']) for r in ae):,} spells that stopped on it ({sum(1 for r in ae if r['failed'])} spikes with one or more); against {sum(len(r['failed']) for r in plain):,} stopping with no interrupt on the {len(plain):,} with neither.")


def attempts_report(path, out_json=None):
    """The kill attempts (stage X2, R-708, R-713): every spike of both teams read to its own outcome, how often it killed by how its package landed and by
    each kind of missed chance. A first look for stage X3, which tests each kind on unseen matches: nothing here is a finding, a fault or advice."""
    import common
    D = common.counted(_plays(path))
    A = [dict(r, rid=rid) for rid, fc in D["flag_cost"].items() for r in (fc.get("attempts") or [])]
    if not A: raise ValueError("the plays file carries no kill attempts: run moments.py all again on this engine (R-460)")
    lines, res = [], {"attempts": len(A), "matches": len({r["rid"] for r in A}), "tables": {}}
    pr = lambda x="": (lines.append(x), print(x))
    k = lambda L: (sum(r["killed"] for r in L), len(L))
    cell = lambda L: f"{100 * k(L)[0] / k(L)[1]:5.1f}% of {k(L)[1]:5}" if L else f"{'':>14}"
    pr(f"Kill attempts (R-708, R-713): {len(A):,} spikes (400 or more on one player inside 3 s) in {res['matches']} matches; {sum(r['killed'] for r in A):,} killed ({100 * k(A)[0] / len(A):.0f}%).")
    pr("Each is read to its own outcome: the target's death, or 8 s after the first big hit. Rates side by side are not causes: stage X3 tests each on unseen matches.")
    def table(title, groups):
        pr(f"\n{title}")
        t = res["tables"].setdefault(title.split(".")[0], {})
        for name, L in groups:
            pr(f"   {name:58} {cell(L)}")
            if L: t[name] = list(k(L))
    sp = sorted(r["spread"] for r in A); q = lambda f: sp[int(f * (len(sp) - 1))]
    t1, t2 = q(1 / 3), q(2 / 3)
    table(f"A. How tightly the big hits landed (thirds at {t1} and {t2} s; R-701)",
          [(f"within {t1} s", [r for r in A if r["spread"] <= t1]), (f"{t1} to {t2} s", [r for r in A if t1 < r["spread"] <= t2]), (f"over {t2} s", [r for r in A if r["spread"] > t2])])
    table("B. The strip on the target (R-701, R-708)",
          [("no strip", [r for r in A if not r["strip"]["n"]]), ("a strip before the first big hit", [r for r in A if r["strip"]["n"] and r["strip"]["lead"] < 0]),
           ("a strip at or after it", [r for r in A if r["strip"]["n"] and r["strip"]["lead"] >= 0]),
           ("prots up at the first hit, no strip", [r for r in A if r["prots_up"] and not r["strip"]["n"]]),
           ("prots up at the first hit, a prot stripped", [r for r in A if r["prots_up"] and r["strip"]["prot_off"]])])
    pp = lambda r: r["pressure"]["interrupts"] + r["pressure"]["knockdowns"] + r["pressure"]["dazed"]
    table("C. Pressure on the target's monks (interrupts, knockdowns, Dazed; R-708)",
          [("none", [r for r in A if not pp(r)]), ("some, before the first big hit", [r for r in A if pp(r) and (r["pressure"]["lead"] is None or r["pressure"]["lead"] < 0)]),
           ("some, at or after it", [r for r in A if pp(r) and r["pressure"]["lead"] is not None and r["pressure"]["lead"] >= 0])])
    CH = __import__("execution").CHANCE_S          # taken in the same seconds a chance is looked for, so the two sides of a row cover the same time
    taken = {"prot": lambda r: any(d <= CH and o == "finished" for _, d, o in r["prots_cast"]), "heal": lambda r: any(d <= CH and o == "finished" for _, d, o in r["heals_cast"]),
             "interrupt": lambda r: any(x["kind"] == "interrupt" and x.get("taken") for x in r["missed"]),
             "strip": lambda r: bool(r["prots_up"]) and r["strip"]["prot_off"], "pressure": lambda r: r["pressure"]["interrupts"] > 0,
             "let through": lambda r: any(g[4] <= CH for g in r.get("good") or ())}       # R-850: its taken is a prot or heal for him that the attack stopped (R-836)
    for kind, side, words in __import__("execution").MISSED_KINDS:
        has = lambda r: any(x["kind"] == kind and x.get("chance") for x in r["missed"])
        tk = taken[kind]
        table(f"D-{kind}. Missed by the {side}: {words}",
              [("missed (and not taken by anyone else)", [r for r in A if has(r) and not tk(r)]), ("missed by one, taken by another", [r for r in A if has(r) and tk(r)]),
               ("taken, nobody missed it", [r for r in A if tk(r) and not has(r)]), ("no chance either way", [r for r in A if not has(r) and not tk(r)])])
    nd = lambda r: sum(1 for x in r["missed"] if x.get("chance") and x["side"] == "defence")
    na = lambda r: sum(1 for x in r["missed"] if x.get("chance") and x["side"] == "attack")
    table("E. Every missed chance of the defence counted (none ranked, R-713)", [(f"{n}{'+' if n == 3 else ''}", [r for r in A if min(nd(r), 3) == n]) for n in range(4)])
    table("F. Every missed chance of the attack counted", [(f"{n}{'+' if n == 2 else ''}", [r for r in A if min(na(r), 2) == n]) for n in range(3)])
    busy = sum(1 for r in A for x in r["missed"] if x.get("busy_on")); oe = sum(1 for r in A for x in r["missed"] if x.get("out_of_energy"))
    pr(f"\nNot counted as chances: {busy:,} times a monk with a prot or heal ready was busy on another player under pressure (R-711); {oe:,} times he was out of energy (R-681).")
    res["busy"], res["out_of_energy"] = busy, oe
    x3_attempts(A, pr, res); x3_parts(A, D, pr, res); x3_together(A, pr, res); x3_thrown(D, pr, res)
    if out_json:
        with open(out_json, "w") as fh: json.dump(res, fh, ensure_ascii=False, indent=1)
        pr(f"written: {out_json}")
    if res.get("faults_differ"): sys.exit("attempts: " + res["faults_differ"] + " (R-460)")
    return res


# ------------------------------------------------------------------ the pressure attempt's cut-offs, from the data (the catalogue's stage 4; R-741)
PRESSURE_GRID = [(H, K, (X, 3)) for H in (100, 125, 150, 175, 200, 225, 250, 300) for K in (0, 1, 2, 3) for X in (1, 30, 60, 90, 120)]


def _pressure_one(arg):
    """One match of the pressure report. `arg` is the match's id with all the report reads of the plays file for it: its spikes as (attacking team, target,
    second, length, killed) and its deaths as (player, second, by a spike). Until round 1's Train batch every worker loaded the whole plays file for itself
    (`_pressure_init`): four workers at 7.4 GB each on the 1,009 matches of that batch, and GitHub's machine of 16 GB stopped the job. The parent now reads
    the file once and hands each match its rows; the table is the same to the last figure (checked on the development set)."""
    from forensics import Forensics
    rid, attempts, deaths = arg
    F = Forensics(rid); m = F.m
    role2a = {(m.tag[m.team(a)], m.roles[a]): a for a in m.PL}
    spk, dts = collections.defaultdict(list), collections.defaultdict(list)
    for tm, target, t, s_, _ in attempts: spk[role2a[(m.tag[3 - tm], target)]].append((t - 3, t + s_))
    for a, t, sp in deaths: dts[a].append((t, sp))
    res = {}
    for g in PRESSURE_GRID:
        n = k8 = kd = cov = 0
        for a in m.PL:
            E = F.danger(a, *g)
            for e in E:
                if any(s0 <= e["told"] <= s1 for s0, s1 in spk[a]): continue      # begun inside a spike's own reading: that attempt going on, not a pressure attempt of its own
                n += 1; kd += e["died"]; k8 += any(e["told"] < d <= e["told"] + 8 for d, _ in dts[a])
            cov += sum(1 for d, sp in dts[a] if not sp and any(e["died"] and abs(e["t1"] - d) <= .3 for e in E))
        res[g] = (n, k8, kd, cov)
    return res, sum(1 for _, _, sp in deaths if not sp), len(attempts), sum(k for *_, k in attempts)


def pressure_report(path, out_json=None, jobs=2):
    """`cases.py pressure <plays file>`: the table the pressure attempt's cut-offs are read from (R-741: "set by the engine from the data"; R-749). A pressure
    attempt is a player kept in danger by the enemy for a while (`forensics.Forensics.danger`): his health at or under a line, for some seconds, with some
    damage landing on him. For every line on the grid: how many such attempts there are (one begun inside a spike's own reading left out), how many die
    within 8 s of the second it is told (the seconds a spike is read for), how many end in his death, and the share of the deaths with no spike that such an
    attempt holds. The rule (Claude's, his to correct): a pressure attempt should be as dangerous as a spike, so of the lines "for a while" allows (a second
    or longer) at which a player dies within 8 s at least as often as a spike kills, the one that holds the most deaths with no spike. The plays file gives
    the spikes and the deaths (`flag_cost[rid].attempts`, `.deaths`); the danger itself is read from the replays here, so the file's own cut-offs do not bear."""
    import multiprocessing
    import common
    FC = common.counted(_plays(path))["flag_cost"]
    tasks = [(rid, [(r["tm"], r["target"], r["t"], r["s"], r["killed"]) for r in FC[rid]["attempts"]], [(d["id"], d["t"], d["spike"]) for d in FC[rid]["deaths"]]) for rid in sorted(FC)]
    rids = [x[0] for x in tasks]
    del FC; _store().clear(); import gc; gc.collect()       # the file is let go before the workers start (the store's cache emptied too): none of them holds it
    tot, nsd, na, nk = collections.defaultdict(lambda: [0, 0, 0, 0]), 0, 0, 0
    with common.pool(jobs) as pool:
        for res, a, b, c in pool.imap_unordered(_pressure_one, tasks, chunksize=2):
            nsd += a; na += b; nk += c
            for g, v in res.items():
                for i in range(4): tot[g][i] += v[i]
    spike = nk / na if na else 0
    print(f"{len(rids)} matches; {na} spikes, {100 * spike:.1f}% killed; {nsd} deaths with no spike")
    print("health  kept s  landed in 3 s  attempts  die in 8 s  end in death  deaths with no spike held")
    rows = []
    for g in PRESSURE_GRID:
        n, k8, kd, cov = tot[g]
        if not n: continue
        rows.append({"health": g[0], "kept": g[1], "landed": g[2][0], "attempts": n, "die_8s": round(k8 / n, 3), "end_in_death": round(kd / n, 3), "held": round(cov / nsd, 3) if nsd else None})
        print(f"{g[0]:>6} {g[1]:>7} {g[2][0]:>14} {n:>9} {100 * k8 / n:>10.1f}% {100 * kd / n:>12.1f}% {100 * cov / nsd:>25.1f}%")
    ok = [r for r in rows if r["kept"] >= 1 and r["die_8s"] >= spike]
    best = max(ok, key=lambda r: (r["held"], r["die_8s"]), default=None)
    import forensics
    now = (forensics.DANGER_HP, forensics.DANGER_KEPT_S, forensics.DANGER_FIRE[0])
    if best: print(f"\nBy the rule (kept a second or longer, dies within 8 s at least as often as a spike kills, holds the most deaths with no spike): health {best['health']}, kept {best['kept']} s, "
                   f"{best['landed']} landed in 3 s: {best['attempts']} attempts, {100 * best['die_8s']:.1f}% die within 8 s, {100 * best['held']:.1f}% of the deaths with no spike held."
                   f" The engine reads health {now[0]}, kept {now[1]} s, {now[2]} landed: the line is Denning's (R-779), not the rule's.")
    mine = next((r for r in rows if (r["health"], r["kept"], r["landed"]) == now), None)
    if mine: print(f"At his line: {mine['attempts']} attempts, {100 * mine['die_8s']:.1f}% die within 8 s, {100 * mine['held']:.1f}% of the deaths with no spike held.")
    if out_json: json.dump({"matches": len(rids), "spikes": na, "spike_killed": round(spike, 3), "deaths_no_spike": nsd, "rows": rows, "rule": best, "engine": list(now), "at_engine": mine}, open(out_json, "w"), indent=1)


# ------------------------------------------------------------------ the readings from positions: their cut-offs from the data, each kind checked once (the catalogue's stage 5; R-741)
POS_STEP = 50               # the grid a cut-off is looked for on, game units
POS_EITHER = 30             # a cut-off needs this many attempts on either side of it


def _best_cut(L, key, grid):
    """The one cut-off on `key` that best tells the attempts that kill from those that do not: reading them as two rates, at or past the cut and short of it,
    the cut with the largest gain in likelihood over one rate for all (POS_EITHER or more attempts either side). (gain, cut, attempts at or past it, their
    share killed, the share killed short of it), or None."""
    ll = lambda k_, n_: 0.0 if n_ == 0 or k_ in (0, n_) else k_ * math.log(k_ / n_) + (n_ - k_) * math.log(1 - k_ / n_)
    n, kall, best = len(L), sum(r["killed"] for r in L), None
    for c in grid:
        a = [r for r in L if key(r) >= c]; ka = sum(r["killed"] for r in a)
        if len(a) < POS_EITHER or n - len(a) < POS_EITHER: continue
        v = ll(ka, len(a)) + ll(kall - ka, n - len(a)) - ll(kall, n)
        if best is None or v > best[0]: best = (v, c, len(a), ka / len(a), (kall - ka) / (n - len(a)))
    return best


def positions_report(path, out_json=None):
    """`cases.py positions <plays file>`: the cut-offs of the readings from positions, read from the data (R-741: "set by the engine from the data"; R-804), and
    each of those readings checked once on unseen matches. Every kill attempt (a spike, or a player kept in danger; one that only carries a spike on left
    out) keeps the target's place at its first big hit (`execution.place_at`): how far he stood past his own team's front line. The rule (Claude's, his to
    correct): the cut-off is the one distance that best tells the attempts that kill from those that do not (`_best_cut`); too deep on the attempts on
    players who are no backline monk, monk following on the attempts on backline monks by the monk's own distance past the front line. Then, beside the
    engine's own constants, each kind on the attempts: how often an attempt with it kills against one without, and on the spikes like with like (killed
    less the kill expected from the situation at the first big hit, fitted without the attempt's group of matches: stage X3's test). Too deep and monk
    following are whys nobody ruled a fault: told as one only if they pass (R-713). A snared frontline is a why, not a fault (R-804). Standing in area
    damage is set aside (R-807) and should have kited withdrawn (R-806): neither is read here."""
    import execution as EX, common
    from cache import fold_of, FOLDS
    D = common.counted(_plays(path))
    S = [dict(r, rid=rid) for rid, fc in D["flag_cost"].items() for r in (fc.get("attempts") or [])]
    P = [dict(r, rid=rid) for rid, fc in D["flag_cost"].items() for r in (fc.get("pressure") or []) if r.get("after_spike") is None]
    A = S + P
    if not A or any("place" not in r for r in A): raise ValueError("the kill attempts carry no place: run moments.py all again on this engine (R-460)")
    res, lines = {"attempts": len(A), "matches": len({r["rid"] for r in A})}, []
    pr = lambda x="": (lines.append(x), print(x))
    k = lambda L: f"{len(L):6} {100 * sum(r['killed'] for r in L) / len(L):5.1f}% killed" if L else f"{'':>20}"
    G = [r for r in A if r["place"] and not r["place"].get("alone")]
    pr(f"The readings from positions (stage 5): {len(A):,} kill attempts in {res['matches']} matches ({len(S):,} spikes, {len(P):,} times a player kept in danger), {100 * sum(r['killed'] for r in A) / len(A):.1f}% killed.")
    pr(f"   {len(G):,} have a front line to stand past; {sum(1 for r in A if r['place'] and r['place'].get('alone')):,} have no team mate but backline monks in the fight (no front line: not read); "
       f"{sum(1 for r in A if not r['place']):,} are in no fight or without a position.")
    N, Mk = [r for r in G if not r["place"]["backline"]], [r for r in G if r["place"]["backline"]]
    res["cuts"] = {}
    if EX.POSITIONS_PAUSED: pr("\nToo deep and monk following are paused (R-834): read and kept on every record, shown in no report until he takes them up again.")
    for name, L, eng, lo in (() if EX.POSITIONS_PAUSED else (("too deep (players who are no backline monk)", N, EX.DEEP_PAST, 0), ("monk following (backline monks, the monk's own distance past the front line)", Mk, EX.FOLLOW_PAST, -1000))):
        pr(f"\nA. {name}: {k(L)}")
        pr("   past the front line      attempts in the step          at or past it")
        for c in range(lo if lo < 0 else 0, 2400, 200):
            pr(f"   {c:>6} to {c + 199:<6} {k([r for r in L if c <= r['place']['past'] < c + 200]):>28}   {k([r for r in L if r['place']['past'] >= c]):>28}")
        grid = range(lo, 2500, POS_STEP)
        b = _best_cut(L, lambda r: r["place"]["past"], grid)
        folds = [_best_cut([r for r in L if fold_of(r["rid"]) != f], lambda r: r["place"]["past"], grid) for f in range(FOLDS)]
        key = name.split(" (")[0]
        res["cuts"][key] = {"rule": None if b is None else {"cut": b[1], "attempts": b[2], "killed_past": round(b[3], 3), "killed_short": round(b[4], 3)}, "engine": eng,
                            "without_each_group": [None if x is None else x[1] for x in folds]}
        if b: pr(f"   By the rule: {b[1]} ({b[2]} attempts at or past it, {100 * b[3]:.1f}% killed; {100 * b[4]:.1f}% short of it). Without each group of matches in turn: {', '.join('-' if x is None else str(x[1]) for x in folds)}.")
        at = [r for r in L if r["place"]["past"] >= eng]
        pr(f"   The engine reads {eng}: {k(at)}; short of it {k([r for r in L if r['place']['past'] < eng])}." + ("" if b and b[1] == eng else "  NOT the rule's cut-off on this file: set the engine's constant from a full run, or say why not."))
    # each kind, checked once
    has = {"too deep": lambda r: bool(r["place"] and r["place"].get("too_deep")), "monk following": lambda r: bool(r.get("followed")),
           "the attack's frontline snared": lambda r: bool(r.get("snared"))}
    if EX.POSITIONS_PAUSED: has = {k_: v_ for k_, v_ in has.items() if k_ not in ("too deep", "monk following")}
    want = {"too deep": +1, "monk following": +1, "the attack's frontline snared": -1}
    _x3_expected(S)
    pr(f"\nB. Each kind on the kill attempts, and on the spikes like with like (points of killed less expected, 90% range over whole matches; passes as in stage X3: the range clear and the right sign in every group of matches but {X3_BUT}).")
    pr(f"   {'':32} {'with it':>20} {'without':>20} {'spikes with it':>16} {'like with like':>26} {'groups':>7}  verdict")
    res["kinds"] = {}
    for name, f in has.items():
        T, O = [r for r in A if f(r)], [r for r in A if not f(r)]
        Ts, Os = [r for r in S if f(r)], [r for r in S if not f(r)]
        o = res["kinds"][name] = {"with": [len(T), round(100 * sum(r["killed"] for r in T) / len(T), 1) if T else None], "without": [len(O), round(100 * sum(r["killed"] for r in O) / len(O), 1) if O else None]}
        if len(Ts) < MIN_PLAYS or len(Os) < MIN_PLAYS:
            o["verdict"] = "too few"; pr(f"   {name:32} {k(T):>20} {k(O):>20} {len(Ts):>16}   too few spikes with it for the test"); continue
        d, lo_, hi_, signs = _x3_diff(Ts, Os)
        w = _x3_word(d, lo_, hi_, signs, want[name]); right = sum(1 for s_ in signs if s_ * want[name] > 0)
        o.update({"spikes_with": len(Ts), "difference": d, "range": [lo_, hi_], "groups_right": [right, len(signs)], "verdict": w})
        pr(f"   {name:32} {k(T):>20} {k(O):>20} {len(Ts):>16} {d:+8.1f} ({lo_:+6.1f} to {hi_:+6.1f})    {right:2}/{len(signs):<2}  {w}")
    pr("   Too deep and monk following are told as faults only if they pass (R-713). Standing in area damage is set aside (R-807) and should have kited withdrawn (R-806): neither is read.")
    ok = tuple(n for n in ("too deep", "monk following") if res["kinds"].get(n, {}).get("verdict") == "passes")
    res["position_faults"] = {"pass": list(ok), "engine": list(EX.POSITION_FAULTS), "paused": bool(EX.POSITIONS_PAUSED)}
    if set(ok) != set(EX.POSITION_FAULTS) and not EX.POSITIONS_PAUSED: pr(f"   The engine names {', '.join(EX.POSITION_FAULTS) or 'neither'} a fault (execution.POSITION_FAULTS) and this file passes {', '.join(ok) or 'neither'}: set it from a full run.")
    # the rows tied to no attempt
    Q = [dict(x, rid=rid) for rid, fc in D["flag_cost"].items() for x in (fc.get("positions") or [])]
    pr(f"\nC. The rows tied to no kill attempt, always listed on the play's row (R-745): {len(Q):,} in {len({x['rid'] for x in Q})} matches.")
    res["rows"] = {}
    for kind, words in EX.POSITION_SAY.items():
        L = [x for x in Q if x["kind"] == kind]
        amt = f"{sum(x['s'] for x in L):,.0f} s" if kind == "flail" else f"{sum(x['n'] for x in L):,} hits, {sum(x['amount'] for x in L):,} damage"
        res["rows"][kind] = {"rows": len(L), "matches": len({x["rid"] for x in L}), "amount": sum(x["s"] for x in L) if kind == "flail" else sum(x["amount"] for x in L)}
        pr(f"   {words}: {len(L):,} rows in {len({x['rid'] for x in L})} matches, {amt}"
           + ".")
    if out_json:
        with open(out_json, "w") as fh: json.dump(res, fh, ensure_ascii=False, indent=1)
        pr(f"written: {out_json}")
    return res


# ---- the accounts (docs/PLAN.md round 1; R-897, R-903, R-904): a split and its answer, the opening, a push on a flagger, each as sentences
# What the engine already reads of these three is put into words for the match report: what happened, what followed on the fixed record, and the team's
# chance of winning before and after, by the same price as the flag cards (the stand-in, R-904). One account a split (both teams' plays of it, told once,
# with the chance of the team it is sent against), one a match for the opening (both teams, the chance of the first team named), one a push on a flagger
# (the chance of the team that pushes). Only a split carries like spots, and they are a reading, not advice, until the test on unseen matches shows a
# gain for its size of split; a push takes none (R-597) and the opening none yet (its "hand it on or keep it" waits on the Reading lane). Each account
# says what the stand-in's change was made of, since it prices seven quantities and knows nothing of who stands where (his concern, R-904): `moved`
# on the record, the price line in the words, and `cases.py accounts`, section 2, over every split and push of the run. Nothing here changes a play,
# a case or a price: the cases are `split_cases`, `push_cases` and `opening_cases` as the reports read them.
DEATH_Y = 20                                     # Time Y: a death is read 20 s on (R-985)
ACCT_H = "180"                                   # an account's "after" is the fixed record 180 s on, as a flag card's (R-294, R-543); 60 and 90 s ride along on its record
MOVE_PARTS = ("flags", "death penalty", "morale boosts", "pit NPCs", "Lord health", "the aggressiveness lead (Lord damage, for 28:00)")      # what the stand-in prices beside the strength gap, which no moment moves
MOVE_MIN = 0.05                                  # a part under a twentieth of a point is not said (Claude's draft)
QUIET = 1.0                                      # "the stand-in hardly moved": under one point of win chance over the window (Claude's draft, for the check of R-904)
ALONG_MAX = 6                                    # the stretches of a split said one by one; a longer split says how many more there were (Claude's draft)
TRADE_FLAGS = 0.35                               # a split "lost flags elsewhere" where its team's flag lead is down half a flag or more over the window (`common.LEAD_HALF`; Claude's draft)
TRADE_SIDES = ("nobody on it", "up on its defenders", "even", "outnumbered")      # the numbers on a split 20 s in, from the split's side: his reading of 2026-11-30 judges a split by them


def _trade(c, af, H=ACCT_H):
    """A split as a trade, from the side of the team that sends it (his reading, 2026-11-30: whether a split was worth it cannot be said in general, "it
    depends who splits, for how long, who defends"; a split a player up on its defenders, 3 v 2, is expected to take NPCs or kills at the cost of flags or
    deaths elsewhere; an even split, 3 v 3, is at its best where it takes NPCs or kills and loses nothing elsewhere, flags, boosts or deaths). Inside the
    window the chance is read over: the numbers on it 20 s in, what it took (any NPC, those of the pit, defenders killed) and lost on the split, and what
    each team lost away from it (deaths that are not the split's or its defenders', the flag lead, boosts). `clean`: it took an NPC or a kill and its team
    lost nothing away from it (no death, the flag lead not down TRADE_FLAGS or more, no more boosts to the other team than to its own); None where the
    match ends inside the window. `c`: the split's case, kept from the side of the team it is sent against, so every pair here is turned round."""
    W, r = int(H), af[H]; by = c["by"].get(SPLIT_READS[0])
    side = None if not by or by[0] == 0 else TRADE_SIDES[0] if by[1] == 0 else TRADE_SIDES[1] if by[0] > by[1] else TRADE_SIDES[2] if by[0] == by[1] else TRADE_SIDES[3]
    away = [max(r["deaths"][1] - c["split_dies"][W], 0), max(r["deaths"][0] - c["defender_dies"][W], 0)]      # the splitting team's, then the other team's
    lc = None if r["ended"] or r["lead_change"] is None else -r["lead_change"]
    took = c["any_npc"][W] > 0 or c["defender_dies"][W] > 0
    cost = away[0] > 0 or (lc is not None and lc <= -TRADE_FLAGS) or r["boosts"][0] > r["boosts"][1]
    return {"numbers": by, "side": side, "npcs": c["any_npc"][W], "pit_npcs": c["pit"][W], "kills": c["defender_dies"][W], "lost": c["split_dies"][W], "away_deaths": away, "flags": lc,
            "boosts": [r["boosts"][1], r["boosts"][0]], "took": bool(took), "clean": None if r["ended"] else bool(took and not cost)}
_COUNT = ("no players", "one player", "two players", "three players")
_n_players = lambda n: _COUNT[n] if n < len(_COUNT) else f"{n} players"
_flag_words = lambda lead, us, them: "flag lead not read" if lead is None else f"{us} ahead by {lead:.1f} flags" if lead >= 0.35 else f"{them} ahead by {-lead:.1f} flags" if lead <= -0.35 else "flags level"
_morale_words = lambda v: "no death penalty or boost" if v == 0 else f"{v:+.0f}"
_hold_words = lambda stand, us, them: f"{us} holds the stand" if stand == "own" else f"{them} holds the stand" if stand == "enemy" else "nobody holds the stand"
_up_words = lambda a, b, us, them: f"{us} up by {a - b:.0f}" if a > b else f"{them} up by {b - a:.0f}" if b > a else "even"
_place_words = lambda step, own, foe: PLACE.get(int(step), "elsewhere").format(own=own, foe=foe) if step is not None else "place not read"


def _move_parts(beta, x0, x1):
    """What a change in the stand-in's chance of winning is made of, in win points: the price of a position is a logistic of seven quantities, so between
    two positions each quantity's share of the change is its own step on the model's scale times the one slope that takes the whole step to the whole
    change (the shares add up to the change exactly). Two shares can be larger than the change and of opposite sign: a death won and half a flag lost.
    Returns ({part: points}, the change in points); the strength gap is the same at both ends and has no share."""
    z = [float(b) * (v1 - v0) / s for b, v0, v1, s in zip(beta, x0, x1, SCALE)]
    p0, p1 = chance(beta, x0), chance(beta, x1)
    k = 100 * (p1 - p0) / sum(z) if abs(sum(z)) > 1e-9 else 100 * p0 * (1 - p0)
    return {name: k * zi for name, zi in zip(MOVE_PARTS, z[1:])}, 100 * (p1 - p0)


def _acct_price(D, M, B, rid, team, st, af0, recs, p0, v, pre):
    """An account's chance of winning and what moved it. `recs`: {seconds on: the fixed record then}; `af0`: the record the chance at the start was read
    from (`priced`). Returns (`chance`: the team's chance at 0:00, before, what the 60 s before did to it, and after at each second read, in %;
    `moved`: at each second read the change in points, whether the match ended inside the window, the stand-in's parts of the change (None where the
    win model priced it, `--prices model`, or the match ended; no part where each was under MOVE_MIN), `quiet` under QUIET points, and `still` where
    none of the quantities the stand-in prices changed).
    A stand-in change that its parts do not add up to stops the run (R-460)."""
    m = M[rid]; beta, gap = B[m["fold"]], m["gap"][team]
    stand_in = SERIES is None or rid not in SERIES
    began = _began(B, m, rid, team, D)
    ch = {"team": team, "at_0": None if began is None else round(100 * began, 1), "before": round(100 * p0, 1), "pre": None if pre is None else round(pre, 1),
          "after": {H: round(100 * p0 + v[H], 1) for H in recs if v.get(H) is not None}}
    x0 = position(st, af0, gap, False); moved = {}
    for H, r in recs.items():
        if v.get(H) is None: continue
        if r["ended"]: moved[H] = {"points": round(v[H], 1), "ended": True, "parts": None, "quiet": False, "still": False}; continue
        parts = still = None
        if stand_in:
            x1 = position(st, r, gap, True)
            raw, d = _move_parts(beta, x0, x1)
            if abs(d - v[H]) > 0.01 or abs(sum(raw.values()) - d) > 0.01: raise ValueError(f"{rid}: the stand-in's change {H} s on ({v[H]:+.2f}) is not what its parts add up to ({sum(raw.values()):+.2f}) (R-460)")
            parts = {k: round(x, 2) for k, x in raw.items() if abs(x) >= MOVE_MIN}
            still = all(a_ == b_ for a_, b_ in zip(x0, x1))      # none of its quantities changed (a price that is all but 0 or 100 can move by nothing though they did: that is not `still`)
        moved[H] = {"points": round(v[H], 1), "ended": False, "parts": parts, "quiet": abs(v[H]) < QUIET, "still": bool(still)}
    return ch, moved


def _price_words(team, mv, before, what="it"):
    """The price line of an account: what the stand-in's change over the window was made of, in its own terms. `before`: the chance it started from, %."""
    if mv["ended"]: return "The price of a position: the match ends inside the window, so the change is the result itself."
    if mv["parts"] is None: return ""                        # priced by the win model: its change has no parts to say
    if mv["still"]: return f"The price of a position (it knows flags, deaths, boosts, pit NPCs and the Lord, never who stands where) did not move: nothing it prices changed, so it reads {what} as costing {team} nothing."
    if not mv["parts"]: return f"The price of a position hardly moved ({mv['points']:+.1f} points): at {before:.0f}% for {team} it reads the match as all but decided, and what followed could not move it."
    parts = "; ".join(f"{k} {x:+.1f}" for k, x in sorted(mv["parts"].items(), key=lambda kv: -abs(kv[1])))
    return f"The price of a position moved {mv['points']:+.1f} points for {team}, made of: {parts}."


def _followed_words(us, them, r, ch, mv, H=ACCT_H, since="the telling"):
    """What followed over the whole map on the fixed record, with the chance of winning before and after."""
    lc = r["lead_change"]
    lead = f"the match ends inside the {H} s, {us} {'winning' if ch['after'][H] > 50 else 'losing'} it" if r["ended"] else f"flag lead change: {'not read' if lc is None else format(lc, '+.2f') + ' flags for ' + us}"
    return (f"What followed over the whole map, {H} s from {since}: deaths: {us} {r['deaths'][0]}, {them} {r['deaths'][1]}; NPCs lost: {us} {r['npcs'][0]}, {them} {r['npcs'][1]}; "
            f"boosts: {us} {r['boosts'][0]}, {them} {r['boosts'][1]}; {lead}; {us}'s chance of winning {ch['before']:.0f}% to {ch['after'][H]:.0f}% ({mv['points']:+.1f}).")


# -- a split and its answer
_STRETCH = {"defended": "{k} against {n} defending", "nobody": "{k} with nobody on it", "collapse": "a collapse on it, {n} on {k}", "whole team": "{B}'s whole team turns on it"}


def _held_on(s):
    """How many of the defending team's players a split held at most, and for how many seconds it had a defender on it (its stretches laid over one another)."""
    on = sorted((a, b) for a, b, _, n, _ in s["stretches"] if n > 0)
    secs, end = 0, None
    for a, b in on:
        a = a if end is None else max(a, end)
        if b > a: secs += b - a
        end = b if end is None else max(end, b)
    return max((n for _, _, _, n, _ in s["stretches"]), default=0), secs


def _answer_words(s, read, B, A, who=(), names=(), coming=(), named=False):
    """The answer a split has met `read` s after it is told, in his form (2 December 2026: "20 s in, Book's Ranger is undefended; BcS's 8 Monk on the
    way. 40 s in, Ranger is defended by BcS's 8 Monk."; his point 10, "Mes/A is defended by Crew's Ritualist."): the split's players first, then
    the defenders, both by their role names, short clauses; a defender is always said with his team. `B`: the defending team, `A`: the splitting
    team; `who`: the split's players; `names`: the defenders at that second and `coming`: those there within 20 s more, where the plays name
    them; `named`: the defending team has been named in the sentence before, so a collapse's players are said without it. The answer's own name
    (R-566, R-569) is not said here: the similar spots name it."""
    size, ans = _split_answer(s, read)
    if ans is None:
        # none of the split stands on their ground at that second, and which it is is said (his word, 2 December 2026: "20 s in, MBP's split is
        # already over (it ended at 9:20)." or "20 s in, none of MBP's split has crossed yet."); a split that has crossed and stands off their
        # ground at that second (stepped back, still out) is said as that, never as not crossed
        if s["end"] < s["told"] + read: return f"{read} s in, {A}'s split is already over (it ended at {cl(s['end'])})"
        if s["crossed"] > s["told"] + read: return f"{read} s in, none of {A}'s split has crossed yet"
        return f"{read} s in, none of {A}'s split is on {B}'s side at that second"
    k, n, mk = s["numbers"][s["at"].index(read)][:3]
    both = lambda L: L[0] if len(L) == 1 else ", ".join(L[:-1]) + " and " + L[-1]
    whole = bool(who) and len(who) == k
    split = f"{A}'s split ({', '.join(who)})" if whole else f"{A}'s split ({k} of {len(who) or s['size']} there)"
    if n == 0:
        on = f"{A}'s {both(list(who))} {'is' if k == 1 else 'are'} undefended" if whole else f"{k} of {A}'s split {'is' if k == 1 else 'are'} undefended"
        if ans == "nobody coming": return f"{read} s in, {on}; nobody coming"
        return f"{read} s in, {on}; " + (f"{B}'s {both(list(coming))}" if coming else "a defender") + " on the way"
    ours = "" if named else f"{B}'s "
    monks = "" if n == 1 or not mk else f", {'all' if mk == n else mk} of them monks" if mk > 1 else ", one of them a monk"
    by = ours + both(list(names)) if names and len(names) == n else f"{n} of {B}'s players{monks}" if n > 1 else f"one of {B}'s {'monks' if mk else 'players'}"
    if ans == "the whole team": return f"{read} s in, {B}'s whole team is turning on {split}; {n} there so far"
    if ans == "a collapse": return f"{read} s in, {B} collapses on {split}: {by}, from the main fight among them"
    # the split's players are the subject, as when they are undefended; where not all of it is there, how many of it are ("1 of Crew's split of 3")
    held = both(list(who)) if whole else f"{k} of {A}'s split" + (f" of {len(who) or s['size']}" if k < (len(who) or s["size"]) else "")
    theirs = f"{B}'s {both(list(names))}" if names and len(names) == n else by
    return f"{read} s in, {held} {'is' if k == 1 else 'are'} defended by {theirs}"


def split_account(c, p, a, s_, i, K, M, B, D, tested=None, runs=None, defs=(), usual=None):
    """One split and its answer as sentences. `c`: its case (`split_cases`); `p`: the defending team's play of its first told stretch; `a`: the
    splitting team's first play of it; `s_`, `i`: its scenario among the like spots and its place there (None where its size has too few cases, or
    it was not on their ground 20 s in). Returns its record (`accounts`); `account_text` prints it."""
    s, m = p["split"], M[c["rid"]]; us = p["team"]; them = next(t for t in m["teams"] if t != us)
    st, af = p["at_told"]["state"], p["at_told"]["after"]; told = s["told"]
    who = list(a["who"]) if a else []
    name = a["scenario"].split(":")[0] if a else f"{them}'s split"             # the engine's own name for it: "ohno's split by the back door"
    mk = s["monks"]; monks = "" if not mk or not who else ", a monk" if len(who) == 1 else ", one of them a monk" if mk == 1 else f", {mk} of them monks"
    # the card's title (his word, 2 December 2026: "Split: MBP's split by the back door: one player (Ritualist). Leaves at ..."; no "sent against Crew":
    # the category is the page's, from the record's `kind`)
    on = f"{name}: {_n_players(len(who))} ({', '.join(who)}){monks}" if who else f"{name}: {_n_players(s['size'])}"
    # "reaches" is the first of their base, their footmen or a defender (his word, 2 December 2026: just "reaches at X")
    left = f"Leaves at {cl(s['left'])}, crosses" if s["left"] < told else "Crosses"
    way = f"{left} to {us}'s side at {cl(s['crossed'])}, " + (f"reaches at {cl(s['reached'])}." if s["reached"] is not None else "never reaches.")
    head = f"{cl(told)}  {on}. {way}"
    # the spot, from the side of the team it is sent against (the answer is theirs): what the like spots are matched on (SPLIT_VARS) that a player would say
    mor = af["90"]["morale"]; pa = s["pit_alive"]
    pit = [f"{pa[k]} {k}{'s' if pa[k] != 1 else ''}" for k in ("knight", "archer") if pa.get(k)] + (["the Bodyguard"] if pa.get("bodyguard") else [])
    def flagging(team):                                       # "Crew flagging on Mes/A" (his word, 2 December 2026): the runner of the flag run under way, from that run's own flag play
        role = next((r for off, end, r in (runs or {}).get((c["rid"], team), ()) if off - 10 <= told <= end and r), None)
        return f"{team} flagging on {role}" if role else f"{team} flagging"
    more = ([f"{s['home']} of {us}'s players already in their base"] if s["home"] else []) + ([flagging(us)] if s["runner_out"][1] else []) \
        + ([flagging(them)] if s["runner_out"][0] else []) + ([f"{us} has a split of its own out"] if s["own_split"] else []) \
        + ([f"dead: {us} {s['dead'][1]}, {them} {s['dead'][0]}"] if any(s["dead"]) else [])
    ch, moved = _acct_price(D, M, B, c["rid"], us, st, af["90"], {H: af[H] for H in HORIZONS}, c["p0"], c["v"], c["pre"])
    # no base res clock on a split (his word, 2 December 2026); its flag situation is still said here, and the page leaves that row out
    spot = (f"The spot, for {us} (the team it is sent against): {_hold_words(st['stand'], us, them)}" + ("" if st["boost_in"] is None else f", boost in {st['boost_in']:.0f} s")
            + f"; main fight {us} {st['main'][0]} v {them} {st['main'][1]} ({_up_words(st['main'][0], st['main'][1], us, them)}); {us}'s main team {_place_words(s['steps'][1], us, them)}, {them}'s {_place_words(s['steps'][0], them, us)}; "
            f"morale (the eight summed) {us} {_morale_words(mor[0][0])}, {them} {_morale_words(mor[1][0])}; {_flag_words(st['flag_lead'], us, them)}; "
            f"{us}'s pit: {', '.join(pit) if pit else 'no pit NPC left'}" + "".join(f"; {x}" for x in more) + f"; {us}'s chance of winning {ch['before']:.0f}%{_began_words(None if ch['at_0'] is None else ch['at_0'] / 100)}.")
    names = p["who"] if p["side"] == "defender" else ()
    # the defenders by name at each read: from the defending team's plays of this split (`defs`: (from, to, who) of each stretch told), the one that holds that second
    def there(read):
        v = s["numbers"][s["at"].index(read)]
        t = told + read
        return next((list(w) for a_, b_, w in defs if a_ <= t <= b_ and v and len(w) == v[1] and w), [])
    coming = lambda read: next((list(w) for a_, b_, w in defs if told + read < a_ <= told + read + 20 and w), [])
    first = _answer_words(s, SPLIT_READS[0], us, them, who, there(SPLIT_READS[0]) or (list(names) if names else []), coming(SPLIT_READS[0]))
    second = _answer_words(s, SPLIT_READS[1], us, them, who, there(SPLIT_READS[1]), coming(SPLIT_READS[1]), named=f"{us}'s " in first.replace(f"{us}'s ground", ""))
    off = lambda x, r_: x[len(f"{r_} s in, "):]
    same = _answer_words(s, SPLIT_READS[1], us, them, who, there(SPLIT_READS[1]), coming(SPLIT_READS[1]))      # the second read with the team named, as the first is
    if off(first, SPLIT_READS[0]) == off(same, SPLIT_READS[1]): answer = f"The answer: {SPLIT_READS[0]} and {SPLIT_READS[1]} s in, {off(first, SPLIT_READS[0])}."      # the same at both reads: said once
    else: answer = f"The answer: {first}. {second}."
    # how the split went on, from its own record: every stretch it is told in, what it took and lost, how many of their players it held
    ST = sorted(s["stretches"], key=lambda x: (x[0], x[1]))
    along = [f"{cl(told + a_)} to {cl(told + b_)} " + _STRETCH.get(kd, kd + ", {n} on {k}").format(k=k, n=n, B=us) for a_, b_, k, n, kd in ST[:ALONG_MAX]]
    if len(ST) > ALONG_MAX: along.append(f"and {len(ST) - ALONG_MAX} more stretches")
    npcs = collections.Counter(kd for t_, kd, _ in s["npcs"] if t_ >= 0); pitn = sum(1 for t_, _, pt in s["npcs"] if pt and t_ >= 0)
    said = lambda pt: " and ".join(("the Bodyguard" if kd == "bodyguard" else "the Guild Lord" if kd == "guild_lord" else f"{n} {kd if n == 1 else 'footmen' if kd == 'footman' else kd + 's'}") for kd, n in collections.Counter(kd for t_, kd, x in s["npcs"] if t_ >= 0 and bool(x) == pt).most_common())
    lord = sum(x for t_, x in s["lord_damage"] if t_ >= 0)
    held, held_s = _held_on(s)
    whole_s = sum(b_ - a_ for a_, b_, _, _, kd in ST if kd == "whole team")
    took = ("takes no NPC" if not npcs else "takes " + " and ".join(x for x in ((f"{said(True)} of the pit" if said(True) else ""), (f"{said(False)} outside the pit" if said(False) else "")) if x)) + (f", does {lord:.0f} damage to {us}'s Lord" if lord else "")
    sd, dd = [x for x in s["split_deaths"] if x >= 0], [x for x in s["defender_deaths"] if x >= 0]
    lost = ("loses nobody" if not sd else f"loses {_n_players(len(sd))} ({', '.join(cl(told + x) for x in sd)})") + (", kills no defender" if not dd else f", kills {_n_players(len(dd))} of the defence ({', '.join(cl(told + x) for x in dd)})")
    split = (f"The split itself, to its end at {cl(s['end'])} ({s['end'] - told} s), by the numbers each stretch had for longest: " + "; ".join(along) + f". It {took}, {lost}. "
             + ("Never defended." if not held else f"Defended for {held_s} s, by {held} of {us}'s players at most.")
             + (f" {us}'s whole team on it for {whole_s} s." if whole_s else ""))
    followed = _followed_words(us, them, dict(af[ACCT_H]), ch, moved[ACCT_H])
    tr = _trade(c, af)
    if tr["side"] is None: nums = f"not on {us}'s ground 20 s in"
    else: nums = f"{tr['numbers'][0]} v {tr['numbers'][1]} 20 s in, " + {TRADE_SIDES[0]: "nobody on it", TRADE_SIDES[1]: f"{tr['numbers'][0] - tr['numbers'][1]} up on its defenders", TRADE_SIDES[2]: "even",
                                                                        TRADE_SIDES[3]: f"outnumbered by {tr['numbers'][1] - tr['numbers'][0]}"}[tr["side"]]
    got = ("takes no NPC" if not tr["npcs"] else f"takes {tr['npcs']} NPC{'s' if tr['npcs'] != 1 else ''} ({tr['pit_npcs'] or 'none'} of the pit)") + (", kills no defender" if not tr["kills"] else f", kills {_n_players(tr['kills'])} of the defence")
    flags = "the match ends inside them" if af[ACCT_H]["ended"] else "flag lead not read" if tr["flags"] is None else "the flag lead does not move" if abs(tr["flags"]) < 0.005 else f"the flag lead moves {abs(tr['flags']):.2f} flags to {them if tr['flags'] > 0 else us}"
    trade = (f"The trade, in the {ACCT_H} s from the telling ({them}'s split {nums}): on the split {them} {got} and loses {'nobody' if not tr['lost'] else _n_players(tr['lost'])}; "
             f"away from it {them} loses {'nobody' if not tr['away_deaths'][0] else _n_players(tr['away_deaths'][0])} and {us} {'nobody' if not tr['away_deaths'][1] else _n_players(tr['away_deaths'][1])}, "
             f"{flags}, boosts {them} {tr['boosts'][0]}, {us} {tr['boosts'][1]}.")
    price = _price_words(us, moved[ACCT_H], ch["before"], "this split")
    if moved[ACCT_H]["still"] and held: price = price[:-1] + f", though it kept up to {held} of {us}'s players on it for {held_s} s."
    # like spots: each answer 20 s in, at the same position, as the flag cards read theirs (`Scenario.read`): a reading, not advice
    similar, sim = None, {"compared": False, "unusual": False, "advice": None, "verdict": None, "margin": None, "range": None, "calls": {}}
    if s_ is None: similar = "Similar spots: " + ("too few splits of this size to compare the answers." if c["scenario"] else f"none: the split was not on {us}'s ground 20 s in, so no answer is read.")
    else:
        r = s_.read(i, K, False, ACCT_H); W = r["calls"]
        sim.update(compared=len(W) >= 2, unusual=bool(r.get("unusual")), advice=r["advice"] if r["clear"] else None, verdict=r["verdict"], margin=r["margin"], range=r["range"],
                   calls={a_: [round(w["worth"], 1), w["plays"]] for a_, w in W.items()})
        if len(W) < 2: similar = "Similar spots: too few to compare the answers."
        elif r.get("unusual"): similar = f"Similar spots: an unusual spot ({us} at {ch['before']:.0f}% to win); the nearest cases all lie to one side of it, so no reading. {us} answered with \"{c['call']}\"."
        else:
            parts = "; ".join(f"{a_} {w['worth']:+.1f} ({w['plays']} cases)" for a_, w in sorted(W.items(), key=lambda kv: -kv[1]["worth"]))
            two = "the two answers" if len(W) == 2 else "the two best answers"
            if r["clear"]: verdict = f"the data favours \"{r['advice']}\" by {r['margin']:.1f} win points ({r['range'][0]:+.1f} to {r['range'][1]:+.1f}) over the next best"
            else: verdict = f"no clear difference ({r['margin']:.1f} win points, {r['range'][0]:+.1f} to {r['range'][1]:+.1f}) between {two}"
            third = "mine" in r and c["call"] not in sorted(W, key=lambda a_: -W[a_]["worth"])[:2]
            own = "" if not third else f"{-r['mine'][0]:.1f} win points under the best answer ({-r['mine'][2]:+.1f} to {-r['mine'][1]:+.1f}), "
            mine = f" {us} answered with \"{c['call']}\": " + (f"{own}{VERDICT_WORDS.get(r['verdict'], r['verdict'])}." if "mine" in r else "too few like cases of that answer to place it.")
            similar = (f"Similar spots ({c['scenario'][0].lower() + c['scenario'][1:]}), {ACCT_H} s on, from the same position, the change in {us}'s win chance (points) with each answer {SPLIT_READS[0]} s in: {parts}: {verdict}.{mine}")
    # the same in R-962's form at his time for the answer to a split (60 s, R-984): the answer's result in its parts, the usual for the same answer in
    # like spots, the best other answer (`usual_sentence`; `usual`: its facts and time, `usual_facts`). Beside `similar`, which the page reads by name
    # and which stays at 180 s until the Report lane takes this line in its place
    usual_line = usual_rec = None
    if usual is not None:
        f_, his = usual
        usual_line = f"Like spots ({c['scenario'][0].lower() + c['scenario'][1:]}): " + usual_sentence(f_)
        usual_rec = {"his_time": his, "read_s": f_.get("read_s"), "window": f_.get("window"), "own": f_.get("own"), "calls": f_.get("calls"), "verdict": f_.get("verdict")}
    t_ = (tested or {}).get(c["scenario"]) if sim["compared"] and not sim["unusual"] else None
    test_line = None
    if t_ is not None:
        if "v" not in t_: test_line = f"On unseen matches: too few cases with clear advice for {c['scenario'][0].lower() + c['scenario'][1:]} to test it, so the similar spots are a reading, not advice."
        else:
            test_line = (f"On unseen matches, for {c['scenario'][0].lower() + c['scenario'][1:]}: teams whose answer matched clear advice against those whose answer did not, {t_['v']['effect']:+.1f} win points "
                         f"({t_['v']['range'][0]:+.1f} to {t_['v']['range'][1]:+.1f}); " + ("the similar spots hold as advice." if t_["holds"] else "no gain shown, so the similar spots are a reading, not advice."))
    # his word (2 December 2026): the test comes off the card and is said once at the report's foot for each kind of moment, in plain words. `foot`
    # is that sentence, the last of `lines`, the same for every split of its size (the page prints one a kind; `tested` stays, the figures behind it)
    kind_ = c["scenario"][0].upper() + c["scenario"][1:] if c.get("scenario") else None
    foot = None if t_ is None else (f"{kind_}: checked on matches the engine had not seen: holds as advice." if t_.get("holds") else f"{kind_}: not proven on unseen matches: a description, not advice.")
    return {"id": c["id"], "kind": "split", "rid": c["rid"], "t": told, "t1": s["end"], "team": us, "by": them, "sid": c["sid"],
           "lines": {"head": head.split("  ", 1)[-1], "spot": spot, "answer": answer, "split": split, "trade": trade, "followed": followed, "price": price or None, "similar": similar, "usual": usual_line, "tested": test_line, "foot": foot},
           "chance": ch, "moved": moved, "hard": {H: {k: af[H][k] for k in ("deaths", "npcs", "boosts", "lead_change", "ended")} for H in HORIZONS},
           "size": len(who) or s["size"], "players": who, "answer": {str(r_): list(_split_answer(s, r_)) for r_ in SPLIT_READS}, "defenders": list(names),
           "took": {"pit_npcs": pitn, "npcs": dict(npcs), "lord_damage": round(lord)}, "split_deaths": len(sd), "defender_deaths": len(dd), "lasted": s["end"] - told,
           "in_window": {"pit_npcs": c["pit"][int(ACCT_H)], "npcs": c["any_npc"][int(ACCT_H)], "lord_damage": round(c["lord"][int(ACCT_H)]), "split_deaths": c["split_dies"][int(ACCT_H)], "defender_deaths": c["defender_dies"][int(ACCT_H)]},      # the same, inside the 180 s the chance is read over
           "held": {"players": held, "s": held_s}, "trade": tr, "similar": sim, "usual": usual_rec, "tested": None if t_ is None else {"verdict": (t_.get("v") or {}).get("verdict", "too few to call"), "holds": bool(t_.get("holds"))}}


def split_accounts(D, M, B, test=True):
    """Every split of the run as its account: {report id: [record]} in match order, with what was set aside and, per size of split, the test on
    unseen matches (`test`: the advice test at 180 s, as section E2 of `cases.py splits`; a gain counts only where the same test on the 60 s before,
    which no answer can change, is level)."""
    C, skipped = split_cases(D, M, B)
    play = {p["id"]: p for p in D["plays"] if p["play"] == "split"}
    first = {}
    for p in D["plays"]:                                       # the splitting team's own play of its first stretch: who is on it and by which door
        if p["play"] != "split" or p.get("change") or p["side"] != "attacker" or _two_groups_split(p): continue
        k = (p["rid"], p["split"]["id"])
        if k not in first or (p["t0"], "at_told" not in p) < (first[k]["t0"], "at_told" not in first[k]): first[k] = p
    by_s = collections.defaultdict(list)
    for c in C:
        if c["scenario"]: by_s[c["scenario"]].append(c)
    S = {k: Scenario(v) for k, v in by_s.items() if len(v) >= MIN_PLAYS}
    K = choose_k(S)[0] if S else K_TRY[0]
    tested = {}
    if test:
        for name, s_ in S.items():
            t_ = advice_test({name: s_}, K, ACCT_H)
            t_["holds"] = "v" in t_ and t_["v"]["verdict"] == "better" and ("pre" not in t_ or t_["pre"]["verdict"] == "no clear difference")
            tested[name] = t_
    at = {(name, c["id"]): i for name, s_ in S.items() for i, c in enumerate(s_.C)}
    runs = collections.defaultdict(set)                        # {(match, team): (set-off, end, runner)} of every flag run a flag play tells, to name the runner of a run under way
    for p in D["plays"]:
        k = p.get("clock") if p["play"] == "flag" else None
        if not k: continue
        foe = next(t for t in M[p["rid"]]["teams"] if t != p["team"]) if p["rid"] in M else None
        if foe and k.get("their_off") is not None and k.get("their_end") is not None: runs[(p["rid"], foe)].add((k["their_off"], k["their_end"], (p.get("their_runner") or {}).get("role")))
        if k.get("our_off") is not None and k.get("our_end") is not None: runs[(p["rid"], p["team"])].add((k["our_off"], k["our_end"], (p.get("our_runner") or {}).get("role")))
    runs = {k: sorted(v, key=lambda x: (x[0], x[1], x[2] or "")) for k, v in runs.items()}
    defs = collections.defaultdict(list)                       # {(match, split): (from, to, who)} of the defending team's plays of each split, to name its defenders
    for p in D["plays"]:
        if p["play"] == "split" and p["side"] == "defender" and p.get("who") and not _two_groups_split(p): defs[(p["rid"], p["split"]["id"])].append((p["t0"], p["t1"], list(p["who"])))
    out = collections.defaultdict(list)
    Xu = {"M": M, "split": [c for c in C if c["scenario"]]}      # the split family as `usual_lines` reads it: the usual result of an answer at his time
    for c in sorted(C, key=lambda c: (c["rid"], c["t"], c["sid"])):
        s_ = S.get(c["scenario"])
        out[c["rid"]].append(split_account(c, play[c["id"]], first.get((c["rid"], c["sid"])), s_, at.get((c["scenario"], c["id"])) if s_ is not None else None, K, M, B, D, tested if test else None, runs, sorted(defs.get((c["rid"], c["sid"]), ())),
                                           usual_facts(Xu, "split", c) if c["scenario"] else None))
    return out, skipped, {"K": K, "scenarios": {k: len(v) for k, v in by_s.items()}, "tested": {k: {x: t_[x] for x in ("rows", "matched", "advice", "v", "pre", "holds", "verdict") if x in t_} for k, t_ in tested.items()}}


# -- a push on a flagger
def push_account(c, p, q, M, B, D):
    """One push on a flagger as sentences, from the side of the team that pushes (R-573, R-591): who pushed whom, whether his team sent help, what became
    of the flag, what followed, and the pushers' chance of winning before and after. No verdict and no like spots: it is no family (R-597)."""
    m = M[c["rid"]]; us = p["team"]; them = next(t for t in m["teams"] if t != us)
    st, af, b = p["at_told"]["state"], p["at_told"]["after"], p["beside"]
    ch, moved = _acct_price(D, M, B, c["rid"], us, st, af["90"], {H: af[H] for H in HORIZONS}, c["p0"], c["v"], c["pre"])
    helped = list(b.get("helped") or [])
    theirs = f"{them} sends help ({', '.join(helped)})" if helped else f"{them} flags through it"
    head = f"{cl(p['t0'])}  {p['scenario']}" + (f" ({', '.join(p['who'])})" if p["who"] and not p["main"] else "") + f". {theirs}. Told to {cl(p['t1'])}, the end of that flag's run ({p['t1'] - p['t0']} s)."
    mor = af["90"]["morale"]
    spot = (f"The spot, for {us} (the team that pushes): {_hold_words(st['stand'], us, them)}" + ("" if st["boost_in"] is None else f", boost in {st['boost_in']:.0f} s")
            + f"; main fight {us} {st['main'][0]} v {them} {st['main'][1]} ({_up_words(st['main'][0], st['main'][1], us, them)}); morale (the eight summed) {us} {_morale_words(mor[0][0])}, {them} {_morale_words(mor[1][0])}; "
            f"{_flag_words(st['flag_lead'], us, them)}; {us}'s chance of winning {ch['before']:.0f}%{_began_words(None if ch['at_0'] is None else ch['at_0'] / 100)}.")      # no base res clock on a push (his word, 2 December 2026)
    if c["flag_in"]:
        late = "" if b.get("arrival_s") is None or not b.get("usual_s") else f", {b['arrival_s']} s from when it was taken out against the hall's usual {b['usual_s']} s ({b['against_usual']:.2f} times the usual run)"
        flag = f"The flag: {them}'s flag gets in at {cl(p['t1'])}{late}"
    else: flag = f"The flag: {them}'s flag does not get in on that run ({b.get('flag') or 'not capped'})"
    lead = b.get("flag_lead") or [None, None]
    flag += ("; the flagger dies under the push" if c["carrier_died"] else "; the flagger lives") + ("" if None in lead else f"; {us}'s flag lead {lead[0]:+.2f} flags when the push begins, {lead[1]:+.2f} at {cl(p['t1'])}") + "."
    followed = _followed_words(us, them, dict(af[ACCT_H]), ch, moved[ACCT_H], since="the start of the push")
    price = _price_words(us, moved[ACCT_H], ch["before"], "this push")
    return {"id": p["id"], "kind": "push flagger", "rid": c["rid"], "t": p["t0"], "t1": p["t1"], "team": us, "by": us, "on": them,
           "lines": {"head": head.split("  ", 1)[-1], "spot": spot, "flag": flag, "followed": followed, "price": price or None},
           "chance": ch, "moved": moved, "hard": {H: {k: af[H][k] for k in ("deaths", "npcs", "boosts", "lead_change", "ended")} for H in HORIZONS},
           "who": c["who"], "pushers": list(p["who"]), "flagger": (q or {}).get("who", [None])[0], "flagger_was": c["on"], "helped": helped, "stopped": c["stopped"], "flag_in": c["flag_in"],
           "late": c["late"], "carrier_died": c["carrier_died"], "lasted": c["lasted"]}


def push_accounts(D, M, B):
    """Every push on a flagger of the run as its account: {report id: [record]}, and what was set aside (Shadow of Haste runs, R-456)."""
    C, skipped = push_cases(D, M, B)
    play = {p["id"]: p for p in D["plays"] if p["play"] == "push flagger"}
    other = {(p["rid"], p["t0"], p["t1"]): p for p in D["plays"] if p["play"] == "flagger pushed"}
    out = collections.defaultdict(list)
    for c in sorted(C, key=lambda c: (c["rid"], c["t"])):
        p = play[c["id"]]
        out[c["rid"]].append(push_account(c, p, other.get((p["rid"], p["t0"], p["t1"])), M, B, D))
    return out, skipped


# -- the opening
OPEN_AT = (("180", "3:00"), ("300", "5:00"), ("480", "8:00"))      # the seconds an opening is read at: 3:00 on the fixed record, 5:00 and 8:00 from `open.later` (R-599)


def opening_account(c, c2, p, p2, M, B, D):
    """A match's opening as sentences: the engine's one description of it (R-520), what stood at 3:00, 5:00 and 8:00, and the chance of winning from
    0:00, for the first team named (the other team's is the rest of 100). No verdict: who caps first is what two teams' choices come to (R-608), and
    no card is built on a call of the opening until its readings hold. `c`, `p`: the first team's case and play; `c2`, `p2`: the other's."""
    us, them = p["team"], p2["team"]
    st, af, lt = p["at_told"]["state"], p["at_told"]["after"], p["open"]["later"]
    recs = {"60": af["60"], "180": af["180"], "300": lt["300"], "480": lt["480"]}
    ch, moved = _acct_price(D, M, B, c["rid"], us, st, af["90"], recs, c["p0"], c["v"], None)
    # the engine's one description (R-520), with two of his words on MBP v Crew (2 December 2026) applied to what is said here: a player back for the
    # next flag "waits back", not "at the flag spawn"; and the second team's first cap is not said ("Crew caps over it at 9:05": its opening flag
    # is over when it is returned, which its own sentence says). The description itself is the Reading lane's (story.py, jobs.py)
    told = re.sub(r"; [^;.]*? caps over it at \d+:\d\d$", "", p["opening"].replace(" waits back at the flag spawn for the next flag", " waits back for the next flag"))
    head = f"{cl(p['t0'])}  {told}."
    def stood(H, word):
        r = recs[H]
        if r["ended"]: return f"By {word} the match is over."
        hold = _hold_words(r.get("stand"), us, them) if r.get("stand") in ("own", "enemy") else "nobody holds the stand"
        return (f"At {word}: {hold}; {_flag_words(r['lead'][1], us, them)}; deaths {us} {r['deaths'][0]}, {them} {r['deaths'][1]}; NPCs lost {us} {r['npcs'][0]}, {them} {r['npcs'][1]}; "
                f"boosts {us} {r['boosts'][0]}, {them} {r['boosts'][1]}.")
    then = "What stood after it. " + " ".join(stood(H, w) for H, w in OPEN_AT)
    steps = ", ".join(f"{ch['after'][H]:.0f}% at {w} ({moved[H]['points']:+.1f})" for H, w in OPEN_AT if H in ch["after"])
    # the record also holds the chance at 1:00 (`chance.after["60"]`, `moved["60"]`), for the page's line of 2 December 2026 (his word: the chance at 1 minute)
    odds = f"{us}'s chance of winning: {ch['before']:.0f}% at 0:00 (the two teams' strength and the flag lead the hall gives at the gates), {steps}; each change is from 0:00. {them}'s chance is the rest of 100."
    price = _price_words(us, moved["300"], ch["before"], "the first five minutes") if "300" in moved else ""
    if price and not moved["300"]["ended"]: price = price.replace("The price of a position moved", "From 0:00 to 5:00 the price of a position moved", 1).replace("The price of a position (", "From 0:00 to 5:00 the price of a position (", 1).replace("The price of a position hardly", "From 0:00 to 5:00 the price of a position hardly", 1)
    side = lambda x: {"gates": x["gates"], "flag": x["flag"], "on": x["line"], "by": list(x["by"] or []), "held": x["held"], "handed": x["handed"], "sent_back": x["sent_back"], "first_cap": x["first_cap"],
                      "capped_first": x["capped_first"], "split_by_3": x["we_split"]}
    return {"id": p["id"], "kind": "opening", "rid": c["rid"], "t": p["t0"], "t1": max(p["t1"], p2["t1"]), "team": us, "by": None,
           "lines": {"head": head.split("  ", 1)[-1], "stood": then, "chance": odds, "price": price or None},
           "chance": ch, "moved": moved, "hard": {H: {k: recs[H].get(k) for k in ("deaths", "npcs", "boosts", "lead_change", "ended")} for H in recs},
           "teams": {us: side(c), them: side(c2)}, "matchup": c["matchup"], "meet": c["meet"]}


def opening_accounts(D, M, B):
    """Every match's opening as its account: {report id: [record]}, and what was set aside."""
    C, skipped = opening_cases(D, M, B)
    play = {p["id"]: p for p in D["plays"] if p["play"] == "opening"}
    by = collections.defaultdict(list)
    for c in C: by[c["rid"]].append(c)
    out = collections.defaultdict(list)
    for rid, cs in sorted(by.items()):
        cs.sort(key=lambda c: play[c["id"]]["tm"])
        if len(cs) != 2: skipped["an opening read for one team only"] += 1; continue
        out[rid].append(opening_account(cs[0], cs[1], play[cs[0]["id"]], play[cs[1]["id"]], M, B, D))
    return out, skipped


def account_text(rec):
    """An account as it is printed: the second to go to and its first sentence, then its other sentences in order, each on its own line."""
    L = [x for x in rec["lines"].values() if x]
    return "\n".join([f"{cl(rec['t'])}  {L[0]}"] + ["    " + x for x in L[1:]])


def accounts(D, M, B, test=True):
    """The accounts of every counted match of the run, for the match report's exporter (tools/report/export.py, the Report lane): from what `build` or
    `load` and `prices` return, {report id: [record]} in match order (an opening, then every split and push by its second), with `about`: what was set
    aside, the like spots of the splits and the test on unseen matches for each size. A record: `id` (its play's id), `kind` (opening, split, push
    flagger), `rid`, `t` (the second to go to) and `t1`, `team` (whose chance of winning it gives: the first team named for an opening, the team a
    split is sent against, the team that pushes) and `by` (the team that split or pushed), `lines` (its sentences by name, in the order they are
    printed; `price`, `similar` and `tested` can be None), `chance` ({team, at_0, before, pre, after: {seconds on: %}}), `moved` ({seconds on:
    {points, ended, parts, quiet, still}}: the stand-in's change and what it was made of), `hard` (the hard results at each second read), and the
    facts of its kind as numbers and names (a split: size, players, answer at each read, defenders, took, split_deaths, defender_deaths, lasted, in_window, held, trade,
    similar, tested; a push: who, pushers, flagger, flagger_was, helped, stopped, flag_in, late, carrier_died, lasted; an opening: teams, matchup,
    meet). Every sentence is the engine's own: the exporter keeps it word for word."""
    SA, sk_s, like = split_accounts(D, M, B, test)
    PA, sk_p = push_accounts(D, M, B)
    OA, sk_o = opening_accounts(D, M, B)
    out = {}
    for rid in M:
        rows = [x for G in (OA, SA, PA) for x in G.get(rid, [])]
        out[rid] = sorted(rows, key=lambda x: (x["t"], {"opening": 0, "split": 1, "push flagger": 2}[x["kind"]], x["id"]))
    return out, {"set aside": {"splits": {k: v for k, v in sk_s.items() if v}, "pushes": {k: v for k, v in sk_p.items() if v}, "openings": {k: v for k, v in sk_o.items() if v}}, "like spots": like}


def _series_moves(D, M, B, H):
    """The stand-in's change over every window of H seconds of every match of the run, from the position kept every 10 s (`winchance`'s series), in
    points for the team the series is kept for: what any stretch of a match moves it, to set a split's or a push's window beside."""
    import bisect
    out = []
    for rid, fc in D["flag_cost"].items():
        S = fc.get("series")
        if S is None: raise ValueError("the plays file carries no position series: run moments.py all again on this engine (R-460)")
        if rid not in M: continue
        beta, gap = B[M[rid]["fold"]], M[rid]["gap"][S["team"]]
        rows = [r for r in S["rows"] if r[1] is not None]
        secs = [r[0] for r in rows]
        def p_of(r):
            lord = (r[8] - r[9]) if r[8] is not None and r[9] is not None else 0.0
            aggr = (r[10] - r[11]) if r[10] is not None and r[11] is not None else 0.0
            return 100 * chance(beta, [gap, r[1], r[2] - r[3], r[4] - r[5], r[7] - r[6], lord, aggr])
        P = [p_of(r) for r in rows]
        last = secs[-1] if secs else 0
        for t0 in range(0, int(last) - H + 1, 10):
            i, j = bisect.bisect_right(secs, t0) - 1, bisect.bisect_right(secs, t0 + H) - 1
            if i >= 0 and j > i: out.append(P[j] - P[i])
    return out


def accounts_report(path, which="f1", out_json=None):
    """`cases.py accounts <plays file> [f1 | <report id>] [--json out]`: (1) the accounts of a set of whole games of the development set (default f1,
    the games he graded), or of one match; (2) how far the stand-in moved on every split and push of the run (R-904: his concern that a price which
    knows seven quantities and nothing of who is where reads a split, or a push, as nothing until an NPC or a player dies): the size of its change
    60, 90 and 180 s on beside any window of a match of that length, how often it did not move at all, what its moves were made of, and for the
    splits the same by whether the split itself took or lost anything. A report: nothing in it is advice."""
    D, M = load(path); B, P = prices(D, M)
    A, about = accounts(D, M, B)
    res = {"about": "The accounts of a split and its answer, of the opening and of a push on a flagger (cases.py accounts; docs/PLAN.md round 1), and how far the stand-in moved on them (R-904). "
                    "`games`: the accounts of the games printed. A reading of what happened, priced by the win model (the stand-in where the run asked for it by name, or for a match with no held-out reading); the similar spots of a split are a reading, not advice.",
           "set": which, "accounts": {k: sum(1 for v in A.values() for r in v if r["kind"] == k) for k in ("opening", "split", "push flagger")}, **about, "moved": {}, "games": {}}
    lines = []
    pr = lambda x="": (lines.append(x), print(x))
    dv = json.load(open(os.path.join(REPO, "data", "model", "dev_set.json")))
    rids = [w["rid"] for w in sorted(dv["whole_game"], key=lambda w: w.get("part", 0)) if w.get("set") == which and w["rid"] in M] or [r for r in M if r.startswith(which)]
    if not rids: sys.exit("no such set or match")
    n = res["accounts"]
    pr(f"1. The accounts, on {len(M)} matches: {n['opening']} openings, {n['split']} splits and {n['push flagger']} pushes on a flagger"
       + "".join(f"; {kind} set aside, {k}: {v}" for kind, sk in about["set aside"].items() for k, v in sk.items()))
    pr("   What happened and what followed, with the chance of winning before and after by the price of a position (the win model's held-out chance, R-981; the stand-in where a run asks for it by name). A split's similar spots are a reading, not advice, until the test on")
    pr("   unseen matches shows a gain for its size of split. Times are match time; the first is the second to go to.")
    for name, t_ in about["like spots"]["tested"].items():
        pr(f"   {name} ({about['like spots']['scenarios'][name]} cases), on unseen matches: " + (f"{t_['v']['effect']:+.1f} win points ({t_['v']['range'][0]:+.1f} to {t_['v']['range'][1]:+.1f}), {t_['v']['verdict']}"
           + ("" if "pre" not in t_ else f"; in the 60 s before {t_['pre']['effect']:+.1f} ({t_['pre']['range'][0]:+.1f} to {t_['pre']['range'][1]:+.1f})") + ("; HOLDS as advice" if t_["holds"] else "; a reading") if "v" in t_ else "too few to call"))
    for rid in rids:
        m = M[rid]; L = m.get("length_s")
        pr(f"\n\n=== {' v '.join(m['teams'])}, {m['map']}, {m['date']}" + (f", {L // 60}:{L % 60:02d} long" if L else "") + f": https://gvg.report/report/{rid}#map")
        for rec in A[rid]: pr("\n" + account_text(rec))
        res["games"][rid] = A[rid]
    # 2. how far the stand-in moved (R-904)
    R = [r for v in A.values() for r in v]
    med = lambda L: float(np.median(L)) if L else None
    fm = lambda v, f="{:.1f}": "" if v is None else f.format(v)
    def row(label, X, H):
        V = [r["moved"][H] for r in X if H in r["moved"] and not r["moved"][H]["ended"]]
        if not V: return None
        a = [abs(v["points"]) for v in V]
        o = {"moments": len(V), "matches": len({r["rid"] for r in X}), "middle move": med(a), "under one point": 100 * float(np.mean([v["quiet"] for v in V])),
             "nothing priced changed": None if any(v["parts"] is None for v in V) else 100 * float(np.mean([v["still"] for v in V])), "nine in ten under": float(np.percentile(a, 90))}
        pr(f"     {label:74} {len(V):5}  {o['middle move']:11.1f}  {o['under one point']:14.0f}%  {fm(o['nothing priced changed'], '{:.0f}%'):>22}  {o['nine in ten under']:17.1f}")
        return o
    head = f"     {'':74} {'cases':>5}  {'middle move':>11}  {'under one point':>15}  {'nothing priced changed':>22}  {'nine in ten under':>17}"
    pr("\n\n2. How far the stand-in moved on these moments (R-904). The stand-in prices a position from the strength gap, the flag lead, death penalty, morale boosts, pit NPCs lost, Lord health and the")
    pr("   aggressiveness lead; it knows nothing of who stands where. Middle move: the middle size of its change in win points over the window, whichever way; under one point: the share of moments")
    pr("   it hardly moved on; nothing priced changed: the share on which none of its quantities changed at all. Moments in which the match ends inside the window are left out. \"Any window\": every")
    pr("   stretch of that length of the same matches, every 10 s, whether or not anything was told in it: a moment that moves the stand-in no more than any window is one it does not see.")
    pr("   What a split took or lost: an NPC, damage to the Lord, a death on it or among its defenders, inside the 180 s from its telling.")
    SP, PU = [r for r in R if r["kind"] == "split"], [r for r in R if r["kind"] == "push flagger"]
    own = lambda r: any(r["in_window"].values())             # what the split itself took or lost inside the 180 s from its telling (a long split can take an NPC after them)
    groups = [("Every split", SP), ("  the split took or lost something in its first 180 s", [r for r in SP if own(r)]), ("  the split took and lost nothing in its first 180 s", [r for r in SP if not own(r)]),
              ("    of those, it held a defender for 30 s or more", [r for r in SP if not own(r) and r["held"]["s"] >= 30]),
              ("  by size: one player", [r for r in SP if r["size"] == 1]), ("  by size: two or three", [r for r in SP if r["size"] in (2, 3)]), ("  by size: four or more", [r for r in SP if r["size"] >= 4]),
              ("Every push on a flagger", PU)] + [(f"  {w}", [r for r in PU if r["who"] == w]) for w in PUSH_WHO] + [("  the flag stopped", [r for r in PU if r["stopped"]]), ("  the flag got in", [r for r in PU if not r["stopped"]])]
    for H in HORIZONS:
        base = [abs(x) for x in _series_moves(D, M, B, int(H))]
        o = res["moved"][H] = {"any window": {"windows": len(base), "middle move": med(base), "under one point": 100 * float(np.mean([x < QUIET for x in base])) if base else None,
                                              "nothing priced changed": 100 * float(np.mean([x == 0 for x in base])) if base else None, "nine in ten under": float(np.percentile(base, 90)) if base else None}}
        pr(f"\n   {H} s on"); pr(head)
        b = o["any window"]
        if base: pr(f"     {'Any window of ' + H + ' s of these matches':74} {len(base):5}  {b['middle move']:11.1f}  {b['under one point']:14.0f}%  {b['nothing priced changed']:21.0f}%  {b['nine in ten under']:17.1f}")
        for label, X in groups:
            r_ = row(label, X, H)
            if r_: o[label.strip()] = r_
    # what the moves were made of, 180 s on: each priced quantity's mean share of the change, whichever way, and how often it moved at all
    pr(f"\n   What the moves were made of, {ACCT_H} s on: for each quantity the stand-in prices, the share of moments it moved on and the mean size of its part of the change, in win points")
    pr(f"     {'':26}" + "".join(f"  {k.split(' (')[0]:>24}" for k in MOVE_PARTS))
    res["moved"]["made of"] = {}
    for label, X in (("Splits", SP), ("Pushes on a flagger", PU)):
        V = [r["moved"][ACCT_H] for r in X if ACCT_H in r["moved"] and r["moved"][ACCT_H]["parts"] is not None]
        if not V: continue
        o = res["moved"]["made of"][label] = {k: {"moved on": 100 * float(np.mean([k in v["parts"] for v in V])), "mean size": float(np.mean([abs(v["parts"].get(k, 0.0)) for v in V]))} for k in MOVE_PARTS}
        pr(f"     {label:26}" + "".join(f"  {format(o[k]['moved on'], '.0f') + '%, ' + format(o[k]['mean size'], '.1f') + ' pts':>24}" for k in MOVE_PARTS))
    pr("   Read with care: the window is the whole map's, so a flag capped or a death at the main fight in those seconds is in the move whether or not the split or the push had a hand in it.")
    # which way it moved, by what the moment itself did: where the stand-in sees a split or a push at all it should fall for the team a split takes pit NPCs from and rise for the team whose
    # push stops a flag. The 60 s before is beside it: no moment changes its own minute before, so a difference there marks the spot, not the moment
    pr(f"\n   Which way it moved, {ACCT_H} s on, by what the moment itself did: the mean change in win points for the team named, with its 90% range over whole matches, and beside it the 60 s before,")
    pr("   which the moment cannot have changed (a difference there marks the spot the moment came in, not what it did).")
    pr(f"     {'':74} {'cases':>5}  {'started at':>10}  {'60 s before':>11}  {'change, ' + ACCT_H + ' s on':>34}")
    res["moved"]["which way"] = {}
    took_pit, W_ = (lambda r: r["in_window"]["pit_npcs"] > 0), (lambda r, k: r["in_window"][k])
    signed = [(f"Splits, for the team the split is sent against, by what the split did in those {ACCT_H} s", None),
              ("  the split took a pit NPC", [r for r in SP if took_pit(r)]), ("  it took no pit NPC and lost a player", [r for r in SP if not took_pit(r) and W_(r, "split_deaths")]),
              ("  it took no pit NPC, lost nobody and killed a defender", [r for r in SP if not took_pit(r) and not W_(r, "split_deaths") and W_(r, "defender_deaths")]),
              ("  it took no pit NPC and nobody died on it", [r for r in SP if not took_pit(r) and not W_(r, "split_deaths") and not W_(r, "defender_deaths")]),
              ("Pushes on a flagger, for the team that pushes", None),
              ("  the flag stopped", [r for r in PU if r["stopped"]]), ("  the flag got in, 30% late or more", [r for r in PU if not r["stopped"] and r["late"] is not None and r["late"] >= 1.3]),
              ("  the flag got in, less than 30% late", [r for r in PU if not r["stopped"] and r["late"] is not None and r["late"] < 1.3])]
    for label, X in signed:
        if X is None: pr(f"     {label}"); continue
        V = [{"rid": r["rid"], "v": r["moved"][ACCT_H]["points"], "p0": r["chance"]["before"], "pre": r["chance"]["pre"]} for r in X if ACCT_H in r["moved"]]
        if len(V) < 5: pr(f"     {label:74} {len(V):5}  too few"); continue
        lo, hi = _one_range(V, "v"); pre = [x["pre"] for x in V if x["pre"] is not None]
        o = res["moved"]["which way"][label.strip()] = {"moments": len(V), "matches": len({x["rid"] for x in V}), "started at": float(np.mean([x["p0"] for x in V])), "the 60 s before": float(np.mean(pre)) if pre else None,
                                                        "change": float(np.mean([x["v"] for x in V])), "range": [lo, hi]}
        word = "up" if lo > 0 else "down" if hi < 0 else "not clear"
        pr(f"     {label:74} {len(V):5}  {o['started at']:9.0f}%  {fm(o['the 60 s before'], '{:+.1f}'):>11}  {o['change']:+10.1f} ({lo:+.1f} to {hi:+.1f})  {word}" + ("   (under the floor)" if len(V) < MIN_PLAYS or o["matches"] < MIN_MATCHES else ""))
    # 3. a split as a trade, by the numbers on it (his reading of 2026-11-30, `_trade`): from the side of the team that sends it
    pr(f"\n\n3. A split as a trade, by the numbers on it {SPLIT_READS[0]} s in, for the team that sends it, over the {ACCT_H} s from its telling (his reading, 2026-11-30: it depends who splits, for how long and who")
    pr("   defends; a split a player up on its defenders should take NPCs or kills at a cost in flags or deaths elsewhere; an even split is at its best where it takes them and loses nothing elsewhere).")
    pr("   Took = an NPC of any kind or a defender killed; away = everywhere but the split: deaths that are neither the split's nor its defenders', the flag lead, boosts; took and lost nothing away =")
    pr(f"   it took an NPC or a kill and its team lost no player away from it, not {TRADE_FLAGS} of a flag or more of lead, and no more boosts than it got. A description: who splits, and into what, follows the spot.")
    pr(f"     {'':44} {'cases':>5} {'matches':>7}  {'took':>5}  {'pit NPC':>7}  {'lost one on it':>14}  {'own deaths away':>15}  {'their deaths away':>17}  {'flags':>6}  {'boosts':>6}  {'took, lost nothing away':>23}  {'win points, ' + ACCT_H + ' s on':>30}")
    res["trade"] = {}
    for size, pick in (("One player on their ground", lambda r: r["trade"]["side"] and r["trade"]["numbers"][0] == 1), ("Two or more on their ground", lambda r: r["trade"]["side"] and r["trade"]["numbers"][0] >= 2)):
        pr(f"     {size}")
        for side in TRADE_SIDES:
            X = [r for r in SP if pick(r) and r["trade"]["side"] == side]
            if not X: continue
            if len(X) < 5: pr(f"       {side:42} {len(X):5}  too few"); continue
            T = [r["trade"] for r in X]; L = [t for t in T if t["clean"] is not None]
            V = [{"rid": r["rid"], "v": -r["moved"][ACCT_H]["points"]} for r in X if ACCT_H in r["moved"]]
            lo, hi = _one_range(V, "v") if len(V) >= 5 else (None, None)
            fl = [t["flags"] for t in T if t["flags"] is not None]
            o = res["trade"][f"{size}, {side}"] = {"splits": len(X), "matches": len({r["rid"] for r in X}), "took": 100 * float(np.mean([t["took"] for t in T])), "took a pit NPC": 100 * float(np.mean([t["pit_npcs"] > 0 for t in T])),
                                                  "lost one on it": 100 * float(np.mean([t["lost"] > 0 for t in T])), "own deaths away": float(np.mean([t["away_deaths"][0] for t in T])),
                                                  "their deaths away": float(np.mean([t["away_deaths"][1] for t in T])), "flags": float(np.mean(fl)) if fl else None, "boosts": float(np.mean([t["boosts"][0] - t["boosts"][1] for t in T])),
                                                  "took and lost nothing away": 100 * float(np.mean([t["clean"] for t in L])) if L else None, "win points": float(np.mean([x["v"] for x in V])) if V else None, "range": [lo, hi]}
            pr(f"       {side:42} {len(X):5} {o['matches']:7}  {o['took']:4.0f}%  {o['took a pit NPC']:6.0f}%  {o['lost one on it']:13.0f}%  {o['own deaths away']:15.2f}  {o['their deaths away']:17.2f}  {fm(o['flags'], '{:+.2f}'):>6}  {o['boosts']:+6.2f}  "
               f"{fm(o['took and lost nothing away'], '{:.0f}%'):>23}  " + ("" if lo is None else f"{o['win points']:+10.1f} ({lo:+.1f} to {hi:+.1f})") + ("   (under the floor)" if len(X) < MIN_PLAYS or o["matches"] < MIN_MATCHES else ""))
    if out_json: json.dump(res, open(out_json, "w"), ensure_ascii=False, indent=1, default=float)
    return res


def winchance(path, out_json=None):
    """`cases.py winchance <plays file> [--json out]`: the win chance over each match, from the position kept every 10 s and at every death
    (`Moments.position_series`) and the price of a result (section 1 above: one small model of a position, fitted without the match's group of matches;
    the stand-in for the win model until the close). For the match report (R-800, R-810): the chance at 0:00, the line over the match, and what each
    death did to it. A death's change is the price of that death alone: the position at the second before it with the dead player's death penalty
    added (15%, to the floor of 60%), everything else held (two deaths in one second are two changes, and a boost landing beside it is not in it).
    Written per match: {"team": the team the line is for, "start": its chance at 0:00, "series": [[second, chance %]], "deaths": [[second, team,
    role, his team's chance before, after, the change]]}. A reading of the position, not advice."""
    import bisect
    D, M = load(path); B, P = prices(D, M)
    out, n_d, cost, starts, n_model = {}, 0, [], [], 0
    for rid, fc in D["flag_cost"].items():
        S = fc.get("series")
        if S is None: raise ValueError("the plays file carries no position series: run moments.py all again on this engine (R-460)")
        m = M[rid]; beta = B[m["fold"]]
        a, b = m["teams"]
        gap = m["gap"][S["team"]]
        def x_of(r, dp_shift=(0, 0)):
            if r[1] is None: return None
            lord = (r[8] - r[9]) if r[8] is not None and r[9] is not None else 0.0
            aggr = (r[10] - r[11]) if r[10] is not None and r[11] is not None else 0.0
            return [gap, r[1], (r[2] + dp_shift[0]) - (r[3] + dp_shift[1]), r[4] - r[5], r[7] - r[6], lord, aggr]
        by_model = SERIES is not None and rid in SERIES           # the line is the win model's where it has the match (R-981); a death's own price below stays the stand-in's
        other = next(t for t in m["teams"] if t != S["team"])
        if by_model: ser = [[r[0], round(100 * _model_at(rid, S["team"], r[0]), 1)] for r in S["rows"]]
        else: ser = [[r[0], None if x_of(r) is None else round(100 * chance(beta, x_of(r)), 1)] for r in S["rows"]]
        n_model += by_model
        secs = [r[0] for r in S["rows"]]
        dl, dm = [], []
        for td, k, role, m0, m1 in S["deaths"]:
            r = S["rows"][max(0, bisect.bisect_right(secs, td) - 1)]
            x0 = x_of(r)
            team = S["team"] if k == 1 else other
            if by_model:                                        # what the win model read 20 s on from the death (Time Y, R-985): the whole position's change, not the death's alone
                q0 = 100 * _model_at(rid, team, td); q1 = 100 * (float(m["winner"] == team) if m["length_s"] is not None and td + DEATH_Y >= m["length_s"] else _model_at(rid, team, td + DEATH_Y))
                dm.append([td, team, role, round(q0, 1), round(q1, 1), round(q1 - q0, 1)])
            if x0 is None: dl.append([td, team, role, None, None, None]); continue
            add = -min(15, 60 + min(m0, 0))                     # what the death adds to his death penalty by the game's rule: 15%, to a floor of 60% (the replay writes the new figure up to several seconds late on one death in eight, so it is not read from there)
            x1 = x_of(r, (add, 0) if k == 1 else (0, add))
            p0, p1 = chance(beta, x0), chance(beta, x1)
            if k == 2: p0, p1 = 1 - p0, 1 - p1                 # his own team's chance
            dl.append([td, team, role, round(100 * p0, 1), round(100 * p1, 1), round(100 * (p1 - p0), 1)])
            n_d += 1; cost.append(100 * (p1 - p0))
        out[rid] = {"team": S["team"], "price": "win model" if by_model else "stand-in", "start": ser[0][1] if ser else None, "series": ser, "deaths": dl}
        if by_model: out[rid]["deaths_model"] = dm
        if ser and ser[0][1] is not None: starts.append(ser[0][1])
    print(f"The win chance over the match (the price of a result, fitted without the match's group; a reading, not advice): {len(out)} matches, {sum(len(v['series']) for v in out.values()):,} positions, {n_d:,} deaths priced.")
    print(f"   The line is the win model's held-out chance in {n_model} matches (`price`), the stand-in's in {len(out) - n_model}. A death's own price (`deaths`) is the stand-in's either way: a position"
          f" that never happened; `deaths_model` is what the win model read from the death's second to {DEATH_Y} s on (R-985), everything that happened in them.")
    if starts: print(f"   At 0:00, for the first team named: middle {float(np.median(starts)):.0f}%, from {min(starts):.0f}% to {max(starts):.0f}% (the strength gap alone, with the flag lead the hall gives at the gates).")
    if cost: print(f"   A death moves its team's chance by {float(np.mean(cost)):+.1f} points on average (middle {float(np.median(cost)):+.1f}; nine in ten between {float(np.percentile(cost, 5)):+.1f} and {float(np.percentile(cost, 95)):+.1f}).")
    blank = sum(1 for v in out.values() for s_ in v["series"] if s_[1] is None)
    if blank: print(f"   {blank:,} positions have no flag lead read (a hall whose walks cannot be read): left blank, never a nought (R-460).")
    if out_json:
        with open(out_json, "w") as fh: json.dump({"about": "The win chance over each match, at 0:00 and at each death: cases.py winchance (a reading of the position by the price of a result, not advice). For the match report's exporter; not kept in the repository.", "matches": out}, fh, ensure_ascii=False)
        print(f"written: {out_json}")
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--prices" in a:                                       # `--prices model [--series <file>]`: the win model's held-out chance in the stand-in's place (the close, R-855)
        i = a.index("--prices"); how = a[i + 1] if len(a) > i + 1 else ""
        if how not in ("model", "stand-in"): sys.exit("--prices takes `model` or `stand-in`")
        del a[i:i + 2]
        series = None
        if "--series" in a: i = a.index("--series"); series = a[i + 1]; del a[i:i + 2]
        if how == "model": use_model_prices(series)
        else: use_stand_in()
    elif "--series" in a: i = a.index("--series"); use_model_prices(a[i + 1]); del a[i:i + 2]
    if len(a) == 2 and a[0] == "winmodel-series": winmodel_series(a[1])
    elif len(a) >= 2 and a[0] == "winchance": winchance(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "test": report(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 4 and a[0] == "case": case(a[1], a[2], a[3])
    elif len(a) >= 2 and a[0] == "cards": cards(a[1], a[2] if len(a) > 2 and not a[2].startswith("--") else "f1", a[a.index("--json") + 1] if "--json" in a else None, a[a.index("--site") + 1] if "--site" in a else None)
    elif len(a) >= 2 and a[0] == "times": times(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "timey": timey(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "exchange": exchange(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 3 and a[0] == "usual": usual(a[1], a[2], [x for x in a[3:a.index("--json") if "--json" in a else len(a)] if x != "--quiet"] or ["f1"], a[a.index("--json") + 1] if "--json" in a else None, "--quiet" in a)
    elif len(a) >= 2 and a[0] == "res-clock": clock_report(a[1], [x for x in a[2:a.index("--json") if "--json" in a else len(a)] if not x.startswith("--")], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "gate": gate(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "level": level(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 4 and a[0] == "example": example(a[1], a[2], [x for x in a[3:a.index("--json") if "--json" in a else len(a)]], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "timex": timex(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "ladder": ladder(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "numbers": numbers(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "main-fight": main_fight(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "splits": splits(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "pushes": pushes(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "split-at-all": send_report(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "execution": exec_report(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "attempts": attempts_report(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "pressure": pressure_report(a[1], a[a.index("--json") + 1] if "--json" in a else None, int(a[a.index("--jobs") + 1]) if "--jobs" in a else 2)      # counts summed over matches: the same on any number of workers
    elif len(a) >= 2 and a[0] == "positions": positions_report(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 3 and a[0] == "execution-say": exec_say(a[1], a[2], next((x for x in a[3:] if ":" in x and not x.startswith("-")), None), a[a.index("--bench") + 1] if "--bench" in a else None)
    elif len(a) >= 2 and a[0] == "held": held(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "handoff": handoff(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "res": base_res(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "opening": opening_report(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "energy": energy_report(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "excuse": excuse_report(a[1], a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "accounts": accounts_report(a[1], a[2] if len(a) > 2 and not a[2].startswith("--") else "f1", a[a.index("--json") + 1] if "--json" in a else None)
    elif len(a) >= 2 and a[0] == "numbers-cards": numbers_cards(a[1], a[2] if len(a) > 2 and not a[2].startswith("--") else "f1", a[a.index("--site") + 1] if "--site" in a else None)
    else: print(__doc__)
    if SERIES is not None and PRICED_BY:
        n = sum(PRICED_BY.values())
        print("Priced by: " + "; ".join(f"{k} {v:,} of {n:,} positions" for k, v in PRICED_BY.most_common()) + ".")
        if "--json" in a:                                       # the report's file says how it was priced
            f = a[a.index("--json") + 1]
            if os.path.exists(f):
                d = json.load(open(f))
                if isinstance(d, dict):
                    d["priced_by"] = dict(PRICED_BY)
                    with open(f, "w") as fh: json.dump(d, fh, ensure_ascii=False, indent=1)
