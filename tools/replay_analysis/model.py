"""The win-probability model: glass box, trained a few matches at a time, readable and amendable.

Model: an Explainable Boosting Machine (`interpret`). The starting point is team strength alone (the fitted rating gap
from every stored result, 400 points = 10 to 1 odds); the model then learns what the game state adds or subtracts:
win chance = strength + one learned curve per variable + learned two-variable tables (interactions).
Complexity grows with the data (STAGES): build variables (fixed for a whole match, which with few matches only
fingerprint matches) from 60 matches, interactions from 40. Training rows every 15 s (nearby seconds repeat each
other). Few boosting rounds, since the library's internal stopping test can't hold out whole matches. Everything it learns is written to data/model/wp_model.json (curves,
tables, importance, uncertainty) and data/model/wp_model.md (the same in words, for Denning).

Corrections: data/model_corrections.json, a list of {"term", "kind", "reason", ...} that Denning can edit:
  {"term": "knights_own", "kind": "direction", "increasing": true, "reason": "..."}   curve can only rise (or fall)
  {"term": "boost_clock", "kind": "drop", "reason": "..."}                            variable not used
  {"term": "flag_lead & minute", "kind": "interaction", "reason": "..."}              always offer this pair
  {"term": "lord_damage_diff", "kind": "cap", "max_points": 15, "reason": "..."}      effect limited to +-15 points
  {"term": "lord_damage_diff", "kind": "main_drop", "reason": "..."}                  no curve of its own; its pairs stay
  {"term": "morale_diff", "kind": "no_interaction", "with": ["lord_dps_own"], "reason": "..."}   pairs never offered
  {"term": "spike_killable_diff", "kind": "cap_test", "options": [10, 15, 20], "reason": "..."}  the data picks the cap
      (or none): each option is tested on held-out matches before the held-out models are fitted (cap_test(), run by
      cache.py warm); the choice and its log losses are written to data/model/cap_choices.json and act as a "cap".
Pairs must pass twice (REDESIGN 2.13; steady_pairs(), run by cache.py warm before the cap tests): the training matches
are halved (by each match's fixed group), the strongest SCREEN_TOP pairs are screened on each half, and only a pair in
both lists may enter the model, in every fit of the run. A pair picked on one half alone is as likely noise, and such
pairs swapping from run to run moved the held-out score with no change in the game (batch 17). The choice is written
to data/model/cap_choices.json (`steady_pairs`); until it exists each fit picks its own eight, as before, and says so.
Calibration by minute (calibrate(), also run by cache.py warm): the held-out models' predictions on every training
match against how often those teams won; per minute band, pooled cells joined by straight lines, blended by minute
(data/model/calibration.json), applied by WPModel.explain to its win chance (the contributions stay as learned).
Every fit reports held-out accuracy with and without the corrections, so a correction is tested, not trusted.

Validation: matches are held out whole (never the same match in training and test). Compared with team strength alone
and with a black-box model (gradient boosting) on the same data, so the cost of readability is measured.

Usage:  python3 model.py fit [--matches FILE]        fit on the matches in data/model/batches.json (or a list file)
        python3 model.py explain <report id> <m:ss>  breakdown of both teams' win chance at that moment, from a model
                                                     fitted without that match (it never saw the result)
        python3 model.py checks --price "<name>=<series file>" [--price ...] [--tables <folder>] [--exact] [--json <out>]
                                                     the price review's checks of every price given, one table (notes 45)
        python3 model.py standin-series <plays file> <out.json.gz>     the stand-in's chance every 5 s, for the checks
        python3 model.py candidates <out folder> [--price "the stand-in=<file>"] [--only "<name>,<name>"] [--tables <folder>] [--first N]
                                                     the price review's candidates fitted held out, written as prices and
                                                     put through the checks (on GitHub at a checkpoint, never in a chat)
In code: WPModel.load_or_fit(); wp.explain(row) -> (win chance, [(term, points), ...])."""
import collections, itertools, json, math, os, subprocess, sys, warnings
import numpy as np
warnings.filterwarnings("ignore")
if __import__("os").environ.get("GVG_SHOW_WARNINGS"):          # shown for a check run (the 3.14 trial): deprecations and future changes
    warnings.filterwarnings("default", category=DeprecationWarning); warnings.filterwarnings("default", category=FutureWarning)
import common
from common import REPO
from features import VARIABLES, CANDIDATES, PRICE_CANDIDATES, FIT_CANDIDATES, DESCRIPTIONS, SMOOTHED

MODEL_DIR = os.path.join(REPO, "data", "model")
CORR = os.path.join(REPO, "data", "model_corrections.json")
STATIC = {"strength_gap", "lord_dps_own", "lord_dps_enemy", "healing_monks_own", "healing_monks_enemy",
          "spike_build_own", "spike_build_enemy", "map_flag_run", "map_pit_to_stand", "map_bases_apart",
          "flux_minion_apocalypse", "flux_meek_shall_inherit", "flux_jack_of_all_trades", "flux_chain_combo"}       # fixed for a whole match
NAMES = [n for n, _, _ in VARIABLES]
STAGES = {"build_variables": 60, "interactions": 40}   # matches needed before these are switched on
SCREEN_TOP = 8               # pairs screened on each half of the matches (2.13): as many as a fit was allowed to pick for itself
TRAIN_STEP = 15
EVEN_GAP = 200               # "even on strength": under this many rating points apart (about 1.3 to 1 odds)
SETTINGS = dict(max_bins=16, outer_bags=4, min_samples_leaf=20, max_rounds=300, random_state=7)


def strength_score(X):
    """Log odds from the team strength gap alone (Bradley-Terry scale: 400 points = 10 to 1)."""
    return (X["strength_gap"].fillna(0) * math.log(10) / 400).values


# The win model of record is the candidate `RECORD` names (the wide set, R-981; defined with the candidates below): its inputs, its pairs, its given steps
# and the strength gap in its pairs are what every fit uses (`_frame`, `corrections`, `steady_choice`, `_types`, `terms_for`), in this process and in a worker.
# A candidate's fit (`_variant_fold`) sets `_JOB` and the `_JOB_*` values for its own fit, and they are then used as they stand (None = none).
_JOB = False                 # a candidate of the price review is being fitted: the `_JOB_*` values hold, not the record's
def _rec(key): return RECORD.get(key)
_JOB_SETTINGS = None         # a candidate of the price review fitted with other settings than SETTINGS (finer curves)
_JOB_STRENGTH = False        # a candidate of the price review that lets the strength gap into pairs (never a curve of its own: `_variant_setup`)
_JOB_CUTS = None             # a candidate of the price review that gives the fit the steps of some inputs ({input: [cuts]}; `_CUTS` says why)
_JOB_QUIET = None            # a candidate of the fit: the inputs whose blank must not move a pair (`_quiet`)
def _types(use):
    """The fit's steps for each input in hand: the cuts a candidate gives (`_JOB_CUTS`), None for the fit's own (16 steps of equal count)."""
    cuts = _JOB_CUTS if _JOB else _rec("cuts")
    return [(cuts or {}).get(n) for n in use] if cuts else None
def terms_for(n_matches, names=NAMES):
    """The variables the model may use at this many matches (strength is the baseline, not a term)."""
    out = [n for n in names if (n != "strength_gap" or (_JOB_STRENGTH if _JOB else _rec("strength"))) and (n in NAMES or n in {c for c, _, _ in CANDIDATES + PRICE_CANDIDATES + FIT_CANDIDATES})]
    if n_matches < STAGES["build_variables"]: out = [n for n in out if n not in STATIC]
    return out


def sig(x): return 1 / (1 + math.exp(-x))


def in_play(r):
    """Whether a table's row is a position of the game: before the second of the result (A3 of the fit's list: after it the losing team lies dead on the
    board and the price learned from it, 634 of 55,723 readings in 629 of 1,005 games). A table built with `common.FIT_BUILD` off holds no such second,
    and every row stands, as before."""
    return r.get("over") is None or r["t"] < r["over"]


_TABLES = {}
def match_table(rid, keep=True):
    """The match table for one replay (shared cache, cache.py: keyed by the engine code and by the fight-state
    predictions it reads, so it is rebuilt only when either changes).
    `keep` = False: the table is handed over and not held in this process (a walk over every trained match: `_frame`, `calibrate`, the tables' own
    build). A table is a row every 5 s for each team, some 3 MB a match once read; held for every match that is about 1.4 GB a process at 475 trained
    matches and over 3 GB at 1,113, and the held-out fits run four processes beside their parent: round 1's second Train batch (46577496690) lost
    its machine in that step. The same rows either way."""
    import cache, fightstate
    key = fightstate.version(rid)
    if (rid, key) in _TABLES: return _TABLES[(rid, key)]
    def build():
        from replaylib import Match
        from state import GameState
        from scoreboard import Scoreboard
        from features import table
        from strength import strength_gap
        st = GameState(Match.from_branch(rid))
        if common.FIT_BUILD:
            from features import mend_living
            mend_living(st)                     # before the scoreboard reads who is alive (A5)
        sb = Scoreboard(st)
        return table(st, sb, strength_gap)
    tab = cache.prepared("table", rid, build, sub=key)
    if keep: _TABLES[(rid, key)] = tab
    return tab


def batches():
    p = os.path.join(MODEL_DIR, "batches.json")
    if not os.path.exists(p): return []
    from common import counts            # replays before common.TRAIN_FROM are left out (Denning, session 4u)
    out = [dict(b, matches=[m for m in b["matches"] if counts(m)]) for b in json.load(open(p))["batches"]]
    # GVG_SUBSET=N (local smoke tests only, never on GitHub): keep the first N counting matches so an engine change can be
    # run end to end in minutes; batch numbers and order are kept
    n = int(os.environ.get("GVG_SUBSET") or 0)
    if n:
        keep = set(); 
        for b in out:
            for m in b["matches"]:
                if len(keep) < n: keep.add(m)
        out = [dict(b, matches=[m for m in b["matches"] if m in keep]) for b in out]
    return out


CAPS = os.path.join(MODEL_DIR, "cap_choices.json")
CALIB = os.path.join(MODEL_DIR, "calibration.json")


def corrections(raw=False, record=True):
    """Denning's corrections; a cap_test becomes the cap the data chose (or nothing) unless raw. They are carried to the win model of record first
    (`_carried`: one that names an input the record replaced is carried to what stands for it, and the strength gap gets no curve of its own);
    `record=False` gives them as written (a candidate carries them itself, `_variant_setup`)."""
    try: corr = json.load(open(CORR))["corrections"]
    except (OSError, ValueError, KeyError): corr = []
    if record: corr = _carried(RECORD, corr)
    if not corr: return []
    if raw: return corr
    try: chosen = json.load(open(CAPS))["choices"]
    except (OSError, ValueError, KeyError): chosen = {}
    try: pairs = json.load(open(CAPS)).get("pairs") or {}
    except (OSError, ValueError): pairs = {}
    out = []
    for c in corr:
        if c["kind"] == "pair_test":
            if pairs.get("block"):
                out.append({"term": c["term"], "kind": "no_interaction", "with": c.get("with", []),
                            "reason": c.get("reason", "") + " (blocked: the data chose it)"})
            continue
        if c["kind"] != "cap_test": out.append(c); continue
        pick = (chosen.get(c["term"]) or {}).get("max_points")
        if pick: out.append({"term": c["term"], "kind": "cap", "max_points": pick, "reason": c.get("reason", "") + f" (cap chosen by the data: {pick} points)"})
    return out


def _frame(ids, step=TRAIN_STEP, extra=()):
    import pandas as pd
    from integrity import usable
    ids = usable(list(ids))
    rows = []
    for rid in ids:              # one table at a time and only the rows that train: the same rows, in the same order, as every table read whole
        rows += [r for r in match_table(rid, keep=False) if r["won"] is not None and r["t"] % step == 0 and in_play(r)]
    df = pd.DataFrame(rows); del rows
    cols = _cols(RECORD)
    return df, df[cols + [n for n in extra if n not in cols]].astype(float), df["won"].astype(int), df["match"]


def _candidate_fold(job):
    """One held-out fold of one candidate test: the glass box's predictions only (the test compares log loss, so the
    black box and the without-corrections fits of a full validation aren't needed). Top level for parallel.py."""
    Xtr, ytr, Xte, corr, n_tr = job
    m, use = _fit(Xtr, ytr, corr, n_tr)
    return _predict(m, use, Xte)


def test_candidates(ids, base=None):
    """Held-out log loss with each candidate variable added, against the model without it. Every candidate's folds are
    fitted side by side in one pool (parallel.py), so all cores stay busy; base = the glass box's held-out log loss from
    the honest test already run on the same matches (learning.py passes it; the same folds and rows, so the same
    number), otherwise it is fitted here too. Same results as validating each candidate in full."""
    import parallel
    from sklearn.model_selection import GroupKFold
    corr = corrections()
    df, X, y, g = _frame(ids, extra=[n for n, _, _ in CANDIDATES])
    folds = list(GroupKFold(n_splits=min(6, g.nunique())).split(X, y, g))
    rec = _cols(RECORD)
    names = ([] if base is not None else [None]) + [n for n, _, _ in CANDIDATES if n in X and n not in rec]
    jobs, keys = [], []
    for n in names:
        cols = rec + ([n] if n else [])
        for i, (tr, te) in enumerate(folds):
            jobs.append((X[cols].iloc[tr], y.iloc[tr], X[cols].iloc[te], corr, g.iloc[tr].nunique())); keys.append((n, i))
    res = parallel.run(_candidate_fold, jobs)
    preds = {n: np.zeros(len(y)) for n in names}
    for (n, i), p in zip(keys, res): preds[n][folds[i][1]] = p
    ll = {n: _metrics(p, y.values)["log_loss"] for n, p in preds.items()}
    if base is None: base = ll[None]
    out = []
    for n, dsc, _ in CANDIDATES:
        if n not in ll: continue
        out.append({"candidate": n, "description": dsc, "without": base, "with": ll[n],
                    "verdict": "improves: ready to move into the model" if ll[n] < base - 0.005 else "does not improve yet"})
    return out


_SAID = set()
def _say_once(msg):
    if msg not in _SAID: _SAID.add(msg); print(msg, file=sys.stderr)


_JOB_PAIRS = None            # the pairs of the fit in hand, where a job names them (a candidate of the price review: `_variant_fold`)
def steady_choice(record=True):
    """The pairs of a fit: those that passed on both halves of the matches ([[a, b], ...]; None where no choice has been made yet), then the pairs the win
    model of record names, each carried to what stands for an input the record replaced (as `_variant_setup` does for a candidate). `record=False`: the
    chosen pairs alone, as written. A candidate's fit gives its own (`_JOB_PAIRS`)."""
    if _JOB and _JOB_PAIRS is not None: return [tuple(p) for p in _JOB_PAIRS]
    try: ch = json.load(open(CAPS)).get("steady_pairs")
    except (OSError, ValueError): ch = None
    chosen = None if ch is None else [tuple(p) for p in ch["pairs"]]
    if _JOB or not record: return chosen
    as_ = _rec("as") or {}
    if chosen is None and not _rec("pairs"): return None
    return [tuple(q) for p in list(chosen or []) + list(_rec("pairs") or []) for q in itertools.product(*[as_.get(t, [t]) for t in p])]


def _screen(X, y, use, barred, mains_out=(), top=None):
    """The strongest pairs on these rows beyond team strength and each variable's own curve (the curves are fitted first and the pairs screened on what they
    leave, as a fit does for itself), those barred left out: [(a, b), ...] strongest first."""
    from interpret.glassbox import ExplainableBoostingClassifier as EBM
    from interpret.utils import measure_interactions
    kw = dict(SETTINGS, interactions=0)
    if mains_out: kw["exclude"] = list(mains_out)
    init = strength_score(X)
    mains = EBM(feature_names=use, **kw).fit(X[use], y, init_score=init)
    out = []
    for (i, j), _ in measure_interactions(X[use], y, init_score=init + mains.decision_function(X[use]), max_interaction_bins=8):
        p = tuple(sorted((use[i], use[j])))
        if p not in barred: out.append(p)
        if len(out) == (top or SCREEN_TOP): break
    return out


def _steady(X, y, g, corr, half_of):
    """2.13 on one frame: the pairs in the top SCREEN_TOP of both halves of its matches. `half_of`: match id -> 0 or 1."""
    drop = {c["term"] for c in corr if c["kind"] == "drop"}
    use = [n for n in terms_for(g.nunique(), list(X.columns)) if n not in drop and n != "strength_gap"]      # the strength gap enters the pairs the record names, and no pair is screened for it
    barred = {tuple(sorted(t)) for t in _excluded(corr, use) if len(t) == 2}
    h = g.map(half_of).values
    tops = [_screen(X[h == k], y[h == k], use, barred, _excluded(corr, use, pairs=False)) for k in (0, 1)]
    both = [p for p in tops[0] if p in tops[1]]
    return {"pairs": [list(p) for p in both], "halves": [[list(p) for p in t] for t in tops], "matches": [int(g[h == k].nunique()) for k in (0, 1)], "screened": SCREEN_TOP}


def steady_pairs(ids):
    """Choose the pairs every fit of this run may use (2.13) and write them to data/model/cap_choices.json. Returns the choice, or None below the
    number of matches at which pairs are switched on."""
    import cache
    df, X, y, g = _frame(ids)
    if g.nunique() < STAGES["interactions"]: return None
    corr = [c for c in corrections(raw=True) if c["kind"] not in ("cap_test", "pair_test")]
    ch = _steady(X, y, g, corr, lambda r: cache.fold_of(r) % 2)
    try: cur = json.load(open(CAPS))
    except (OSError, ValueError): cur = {"about": "", "choices": {}, "pairs": {}}
    cur["steady_pairs"] = ch
    json.dump(cur, open(CAPS, "w"), indent=1)
    return ch


def _ebm(corr, names, n_matches):
    from interpret.glassbox import ExplainableBoostingClassifier as EBM
    drop = {c["term"] for c in corr if c["kind"] == "drop"}
    use = [n for n in terms_for(n_matches, names) if n not in drop]
    kw = dict(SETTINGS, **((_JOB_SETTINGS if _JOB else _rec("settings")) or {}), interactions=8 if n_matches >= STAGES["interactions"] else 0)
    if _types(use): kw["feature_types"] = _types(use)
    steady = steady_choice() if kw["interactions"] else None
    if steady is not None:      # 2.13: only the pairs that passed on both halves of the matches, the same in every fit of the run
        barred = {tuple(sorted(t)) for t in _excluded(corr, use) if len(t) == 2}
        kw["interactions"] = [tuple(use.index(x) for x in p) for p in steady if all(x in use for x in p) and tuple(sorted(p)) not in barred]
        kw["exclude"] = _excluded(corr, use, pairs=False)
    else:
        if kw["interactions"]: _say_once("model: no pairs chosen on two halves yet (steady_pairs, run by cache.py warm): each fit picks its own eight")
        kw["exclude"] = _excluded(corr, use, bool(kw["interactions"]))
    if not kw["exclude"]: kw.pop("exclude")
    forced = [tuple(c["term"].split(" & ")) for c in corr if c["kind"] == "interaction"]
    return EBM(feature_names=use, **kw), use, forced


def _excluded(corr, use, pairs=True):
    """Terms the model may not learn: main curves dropped by Denning (main_drop; the variable still enters its pairs),
    pairs of two build-fixed values, and pairs he blocked (no_interaction)."""
    out = [(c["term"],) for c in corr if c["kind"] == "main_drop" and c["term"] in use]
    if pairs:
        out += [(a, b) for a, b in itertools.combinations(use, 2) if a in STATIC and b in STATIC]
        for c in corr:
            if c["kind"] != "no_interaction" or c["term"] not in use: continue
            out += [(c["term"], w) for w in c.get("with", []) if w in use and w != c["term"]]
    seen, res = set(), []
    for t in out:
        k = tuple(sorted(t))
        if k not in seen: seen.add(k); res.append(t)
    return res


def _apply(ebm, corr):
    """Directions and caps applied to a fitted model (drops and forced interactions act at fit time)."""
    names = list(ebm.term_names_)
    for c in corr:
        if c["term"] not in names: continue
        i = names.index(c["term"])
        if c["kind"] == "direction":
            ebm.monotonize(i, increasing=bool(c.get("increasing", True)))
        elif c["kind"] == "cap":
            lim = math.log((50 + c["max_points"]) / (50 - c["max_points"]))     # points at 50% -> log odds
            ebm.term_scores_[i] = np.clip(ebm.term_scores_[i], -lim, lim)
    return _quiet(ebm, _JOB_QUIET if _JOB else _rec("quiet"))


def _quiet(ebm, inputs):
    """Every pair holding one of `inputs` does nothing while that input is blank (C7): the pair's scores in the input's missing cells are nought. The fit
    gives a blank its own cells, and a pair of a certain boost with a Lord input learned some 46 points on the few readings in them (0.4%, in 56 games),
    so the chance leapt as a boost became certain in a match where a Lord was not seen. The input's own curve keeps what it learned of the blank."""
    if not inputs: return ebm
    for i, fs in enumerate(ebm.term_features_):
        if len(fs) != 2: continue
        for axis, f in enumerate(fs):
            if ebm.feature_names_in_[f] in inputs:
                S = ebm.term_scores_[i].copy(); S[(0, slice(None)) if axis == 0 else (slice(None), 0)] = 0.0      # cell 0 of an input is its missing cell (interpret)
                ebm.term_scores_[i] = S
    return ebm


def _fit(X, y, corr, n_matches):
    ebm, use, forced = _ebm(corr, list(X.columns), n_matches)
    init = strength_score(X)
    ebm.fit(X[use], y, init_score=init)
    chosen = [tuple(use[f] for f in tf) for tf in ebm.term_features_ if len(tf) == 2]
    missing = [p for p in forced if p not in chosen and p[::-1] not in chosen and all(x in use for x in p)]
    if missing:     # Denning asked for these pairs: refit with the chosen pairs plus his
        from interpret.glassbox import ExplainableBoostingClassifier as EBM
        kw = dict(SETTINGS, **((_JOB_SETTINGS if _JOB else _rec("settings")) or {})); kw["interactions"] = [tuple(use.index(x) for x in p) for p in chosen + missing]
        if _types(use): kw["feature_types"] = _types(use)
        mains = [t for t in _excluded(corr, use, pairs=False)]
        if mains: kw["exclude"] = mains
        ebm = EBM(feature_names=use, **kw).fit(X[use], y, init_score=init)
    return _apply(ebm, corr), use


def _predict(ebm, use, X):
    return 1 / (1 + np.exp(-(ebm.decision_function(X[use]) + strength_score(X))))


def _metrics(p, y):
    p = np.clip(p, 0.02, 0.98)
    ll = float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))
    return {"log_loss": round(ll, 3), "log_loss_exact": ll,
            "accuracy": round(float(np.mean((p > 0.5) == (y == 1))), 3),
            "brier": round(float(np.mean((p - y) ** 2)), 3)}


def _validate_fold(job):
    """One held-out fold of the win model's honest test (top level so it can run in another process)."""
    from sklearn.ensemble import HistGradientBoostingClassifier
    Xtr, ytr, Xte, corr, n_tr = job
    out = {}
    m1, use = _fit(Xtr, ytr, corr, n_tr); out["glass box"] = _predict(m1, use, Xte)
    if corr:
        m0, use0 = _fit(Xtr, ytr, _carried(RECORD, []), n_tr); out["glass box without corrections"] = _predict(m0, use0, Xte)
    bb = HistGradientBoostingClassifier(max_iter=200, random_state=7).fit(Xtr.fillna(-999), ytr)
    out["black box"] = bb.predict_proba(Xte.fillna(-999))[:, 1]
    return out


def _cap_fold(job):
    """One held-out fold of the cap test: fitted once without the tested caps, then every option applied to a copy
    (a cap acts after fitting, so no refit is needed). Top level for parallel.py."""
    import copy
    Xtr, ytr, Xte, corr, n_tr, tests = job
    m, use = _fit(Xtr, ytr, corr, n_tr)
    out = {}
    if "__none__" in tests: return {("__none__", None): _predict(m, use, Xte)}
    for term, options in tests.items():
        for opt in [None] + list(options):
            if opt is None or term not in m.term_names_: out[(term, opt)] = _predict(m, use, Xte); continue
            mm = copy.deepcopy(m)
            out[(term, opt)] = _predict(_apply(mm, [{"term": term, "kind": "cap", "max_points": opt}]), use, Xte)
    return out


def _pair_fold(job):
    """One held-out fold with the tested pairs blocked (pairs act at fit time, so this is a refit). Top level."""
    Xtr, ytr, Xte, corr, n_tr = job
    m, use = _fit(Xtr, ytr, corr, n_tr)
    return _predict(m, use, Xte)


def cap_test(ids):
    """Denning's tests decided by the data, on held-out log loss (matches held out whole, the same folds as the honest
    test): each cap_test (no cap against each option; the best kept only if it beats no cap) and the pair_test entries
    together (pairs allowed against all of them blocked; blocked only if that beats allowing them). Both against the
    same base (every other correction). Written to data/model/cap_choices.json with every log loss."""
    import parallel
    from sklearn.model_selection import GroupKFold
    raw = corrections(raw=True)
    tests = {c["term"]: c.get("options", [10, 15, 20, 25]) for c in raw if c["kind"] == "cap_test"}
    ptests = [c for c in raw if c["kind"] == "pair_test"]
    if not tests and not ptests: return {}
    corr = [c for c in raw if c["kind"] not in ("cap_test", "pair_test")]
    df, X, y, g = _frame(ids)
    folds = list(GroupKFold(n_splits=min(6, g.nunique())).split(X, y, g))
    blocked = corr + [{"term": c["term"], "kind": "no_interaction", "with": c.get("with", [])} for c in ptests]
    jobs = [(_cap_fold, (X.iloc[tr], y.iloc[tr], X.iloc[te], corr, g.iloc[tr].nunique(), tests or {"__none__": []})) for tr, te in folds]
    jobs += [(_pair_fold, (X.iloc[tr], y.iloc[tr], X.iloc[te], blocked, g.iloc[tr].nunique())) for tr, te in folds] if ptests else []
    allres = parallel.run(_any_fold, jobs)
    res, pres = allres[:len(folds)], allres[len(folds):]
    choices = {}
    pairs = {}
    if ptests:
        base_p = np.zeros(len(y)); blk_p = np.zeros(len(y))
        for (tr, te), r, pr in zip(folds, res, pres):
            base_p[te] = next(iter(r.values())) if not tests else r[(next(iter(tests)), None)]; blk_p[te] = pr
        lb, lk = _metrics(base_p, y.values)["log_loss_exact"], _metrics(blk_p, y.values)["log_loss_exact"]
        pairs = {"block": lk < lb - 0.0005, "log_loss": {"allowed": round(lb, 4), "blocked": round(lk, 4)}, "matches": int(g.nunique()),
                 "pairs": [f"{c['term']} with {', '.join(c.get('with', []))}" for c in ptests]}
        pairs["verdict"] = "blocked (it predicts unseen matches better)" if pairs["block"] else "allowed (blocking didn't predict unseen matches better)"
    for term, options in (tests or {}).items():
        ll = {}
        for opt in [None] + list(options):
            p = np.zeros(len(y))
            for (tr, te), r in zip(folds, res): p[te] = r[(term, opt)]
            ll["none" if opt is None else str(opt)] = _metrics(p, y.values)["log_loss_exact"]
        best = min(ll, key=ll.get)
        pick = int(best) if best != "none" and ll[best] < ll["none"] - 0.0005 else None
        choices[term] = {"max_points": pick, "log_loss": {k: round(v, 4) for k, v in ll.items()}, "matches": int(g.nunique()),
                         "verdict": f"cap at {pick} points" if pick else "no cap (no option beat it on unseen matches)"}
    try: steady = json.load(open(CAPS)).get("steady_pairs")
    except (OSError, ValueError): steady = None
    json.dump(dict({"about": "Choices made by the data for Denning's cap_test and pair_test corrections (model.py cap_test): "
               "held-out log loss with no cap and with each option, and with the tested pairs allowed or blocked; a change is "
               "kept only if it beats the alternative by 0.0005. steady_pairs: the pairs that passed on both halves of the matches (2.13).", "choices": choices, "pairs": pairs},
                   **({"steady_pairs": steady} if steady is not None else {})),
              open(CAPS, "w"), indent=1)
    return dict(choices, **({"pairs (morale x map)": pairs} if pairs else {}))


def _any_fold(job):
    fn, args = job
    return fn(args)


CAL_BANDS = [(0, 6), (6, 12), (12, 18), (18, 99)]
CAL_EDGES = [0, 2, 5, 10, 20, 35, 50, 65, 80, 90, 95, 98, 100]
CAL_PRIOR = 5       # matches' worth of weight on the model's own number in a thin cell


def calibrate(ids):
    """Calibration by minute from held-out predictions (Denning, after batch 9; third form after the second rebuild):
    every training match predicted by a model that never saw it (its group's held-out model, cache.FOLDS), every 15 s,
    grouped by minute band and predicted chance, against how often those teams won. Thin cells lean on the model's own
    number (CAL_PRIOR matches' worth); neighbours that run backwards are pooled; the pooled blocks are then joined by
    straight lines between their middles, so the calibration follows the data like a lookup but never goes flat, and it
    is blended by minute between band middles, so it never jumps at a band edge. (The first form, a pooled lookup, went
    flat; the second, a shift and a slope per band, missed some ranges: 12 to 18 min, 93% predicted, won 92%,
    calibrated 77%.) Written to data/model/calibration.json."""
    import collections as C
    from integrity import usable
    series_ids = usable(list(ids))
    cal, raw = {}, {}
    for rid, rows, ser in heldout_pass(ids, series_ids):       # one pass: the calibration's rows, and the series' raw chances kept for `cases.winmodel_series`
        cal[rid] = rows
        if ser is not None: raw[rid] = ser
    cells = C.defaultdict(lambda: {"n": 0, "raw": 0.0, "won": 0, "matches": set()})
    for rid in ids:                                            # summed in the order of the matches, as before (a sum's last digit depends on its order)
        for mi, p, won in cal[rid]:
            band = next(i for i, (lo, hi) in enumerate(CAL_BANDS) if lo <= mi < hi)
            b = min(max(i for i, e in enumerate(CAL_EDGES[:-1]) if p >= e), len(CAL_EDGES) - 2)
            c = cells[(band, b)]; c["n"] += 1; c["raw"] += p; c["won"] += int(won) * 100; c["matches"].add(rid)
    del cal
    out = _cal_bands(cells)
    json.dump({"about": "Win-chance calibration by minute (model.py calibrate): held-out predictions on every training match "
               "against how often those teams won; per band, pooled cells joined by straight lines between their middles "
               "('knots': model's chance -> calibrated), blended by minute between band middles. 'cells' is the check table.",
               "matches": len(ids), "bands": out}, open(CALIB, "w"), indent=1)
    global _CAL
    _CAL = None
    _raw_keep(series_ids, raw)
    return out


def heldout_pass(ids, series_ids=None):
    """One pass for the held-out chances (speed change 1, docs/fable/price-call-1.md Part 2): the matches taken group by group (cache.FOLDS), each
    group's held-out model loaded once, each match's table read once and not held, every reading priced at once. Yields, match by match,
    (rid, rows, series): rows = [(minute, raw chance, won)] at every TRAIN_STEP s with a result known and the match not over (`in_play`), the calibration's rows, priced as `WPModel.raw_chance`
    prices one row (intercept + strength + the sum of the terms, in that order); series = {team: (seconds, minutes, raw chances)} at every reading for a
    match in series_ids (None otherwise), priced as `_predict` prices a table (the series' own sum). The calibration once read a row at a time and
    loaded the model for every match, and the series did the same walk again holding every table: about 16.6 of prepare's 30 minutes in batch 18."""
    import cache
    import pandas as pd
    series_ids = set(series_ids or ())
    groups = {}
    for rid in ids: groups.setdefault(cache.fold_of(rid) if cache.FOLDS else rid, []).append(rid)
    for g in groups.values():
        wp = WPModel.heldout(ids, g[0])            # the group shares its model: loaded once
        icpt = float(np.ravel(wp.ebm.intercept_)[0])
        for rid in g:
            tab = match_table(rid, keep=False)
            X = pd.DataFrame(tab)[list(dict.fromkeys(wp.use + ["strength_gap"]))].astype(float)
            sel = [i for i, r in enumerate(tab) if r["won"] is not None and not r["t"] % TRAIN_STEP and in_play(r)]
            rows = []
            if sel:
                Xs = X.iloc[sel]
                C, st = wp.ebm.eval_terms(Xs[wp.use]), strength_score(Xs)
                for k, i in enumerate(sel):
                    r = tab[i]
                    rows.append(((r.get("minute") or r["t"] / 60), sig(icpt + float(st[k]) + float(sum(list(C[k])))) * 100, r["won"]))
            ser = None
            if rid in series_ids:
                p = 100 * _predict(wp.ebm, wp.use, X)
                Ca, sta = wp.ebm.eval_terms(X[wp.use]), strength_score(X)
                by = {}
                for i, r in enumerate(tab): by.setdefault(r["team"], []).append(i)
                ser = {}
                for tm, idx in by.items():
                    idx = sorted(idx, key=lambda i: tab[i]["t"])
                    mins = [tab[i].get("minute") if tab[i].get("minute") is not None else (tab[i].get("t") or 0) / 60 for i in idx]
                    ser[tm] = (np.array([tab[i]["t"] for i in idx], dtype=np.int64), np.array(mins, dtype=float), np.array([float(p[i]) for i in idx]),
                               price_parts(wp, X.iloc[idx], Ca[idx], sta[idx], icpt, rid))
            del tab, X
            yield rid, rows, ser


# ---- The price's parts by cause (job 1 of the price call, docs/fable/price-call-1.md Part 1, 3; written with the series, `cases.winmodel_series`).
# Every term of the win model belongs to one of seven groups, as measurement 6 lists them (docs/opus/price-m6-coverage.md, "Groups", accepted by
# Fable Analysis). At each reading a team's log odds (the intercept, team strength and every term) is shared among the seven, so the parts add up to it;
# summed, calibrated by minute and mirrored they give back the series (checked at every reading, R-460). A term of one input is its group's. A pair
# term starts at 0:00 with the group named for it below (its starting owner: it sets only the level of a part, never a step's share); from there each
# 5 s change of the pair goes to the group of the input that changed, half each when both did (or neither shows a change). The intercept, a constant the
# same for both teams, is in the level of the clock and strength part, so that part's level is not strength alone; it never moves a step.
# The calibration's change with the minute is applied after the parts and belongs to no part (a ledger gives it to the clock, as measurement 6 did).
PARTS = {
    "flag": ["flag_lead", "stand", "boost_clock", "map_flag_run", "carrying_diff_smooth", "morale_certain_diff", "boost_near", "spare_flag_diff", "boost_certain"],
    "kills": ["alive_diff", "down_diff_s", "spike_killable_diff", "health_diff", "dp_worst_diff", "monk_dp_diff", "no_res_dead_diff",
              "monks_alive_diff", "alive_after_res_diff", "res_in", "morale_total", "alive_diff & res_in", "health_diff & alive_diff",
              "res_ready_own", "res_ready_enemy", "no_res_monk_own", "no_res_monk_enemy", "heavy_in_reach_diff"],
    "fight": ["fight_state", "fight_half", "monk_energy_diff", "monk_energy_low_diff", "monk_energy_diff & fight_state", "aggr_diff & morale_certain_diff",
              "monk_band_own", "monk_band_enemy"],
    "npcs": ["knights_diff", "archers_diff", "bodyguard_diff", "footmen_lost_diff", "npcs_late_diff"],
    "lord": ["lord_damage_diff", "lord_health_diff", "lord_exposed_diff", "lord_dps_own", "lord_dps_enemy", "lord_reach", "lord_guard", "aggr_reach",
             "aggr_diff", "lord_hp_gr_diff", "lord_damage_diff & minute", "lord_reach & alive_diff", "lord_damage_diff & morale_certain_diff",
             "lord_guard & morale_certain_diff", "lord_hp_gr_diff & morale_certain_diff", "lord_reach & lord_guard", "aggr_reach & lord_guard"],
    "where": ["main_diff_smooth", "split_diff_smooth", "pit_pressure_diff_smooth"],
    "clock": ["minute", "strength_gap", "map_pit_to_stand", "map_bases_apart", "flux_minion_apocalypse", "flux_meek_shall_inherit",
              "flux_jack_of_all_trades", "flux_chain_combo", "spike_build_own", "spike_build_enemy", "strength_gap & minute"],
}
PART_NAMES = list(PARTS)
PART_LABELS = {"flag": "flag and morale", "kills": "kills, death penalty and health", "fight": "the fight", "npcs": "pit NPCs",
               "lord": "the Lord and the 28:00 tiebreak", "where": "where players stand", "clock": "the clock and strength"}
_PART_OF = {t: g for g, ts in PARTS.items() for t in ts}
PAIR_ORDER = ("flag", "kills", "fight", "npcs", "where")      # an unlisted pair's part: the first of its inputs' parts in this order (head 9c)


def _context_input(a):
    """The minute, a hall input (map_...) or the strength gap: a pair of a game input with one of these goes to the game input's part (head 9c)."""
    return a in ("minute", "strength_gap") or a.startswith("map_")


def part_of(nm, rid=""):
    """The part a term of the win model belongs to (head 9c, the round's specification): a listed term or pair keeps its part (PARTS); an unlisted pair
    of a game input with the minute, a hall input or the strength gap goes to the game input's part; otherwise a pair with a Lord input goes to the
    Lord; otherwise to the part of its first input in the order flag, kills, fight, NPCs, where (a pair whose inputs are all of one part, to that part).
    A single term in no part, or a pair holding an input in no part, stops the reading (R-460)."""
    if nm in _PART_OF: return _PART_OF[nm]
    if " & " not in nm: raise ValueError(f"{rid}: the win model's term {nm!r} belongs to no part of the price (PARTS) (R-460)")
    ins = nm.split(" & ")
    bad = [a for a in ins if a not in _PART_OF]
    if bad: raise ValueError(f"{rid}: the pair {nm}: inputs {bad} in no part (R-460)")
    game = [a for a in ins if not _context_input(a)]
    if game and len(game) < len(ins) and len({_PART_OF[a] for a in game}) == 1: return _PART_OF[game[0]]
    if any(_PART_OF[a] == "lord" for a in ins): return "lord"
    for g in PAIR_ORDER:
        if any(_PART_OF[a] == g for a in ins): return g
    gs = {_PART_OF[a] for a in ins}
    if len(gs) == 1: return gs.pop()
    raise ValueError(f"{rid}: the pair {nm}: its inputs' parts {sorted(gs)} name no part by the rule (R-460)")


def price_parts(wp, X, C, st, icpt, rid=""):
    """One team's parts at each of its readings (rows in time order): an array readings x 7 (PART_NAMES) in log odds that adds up, row by row, to
    the intercept + strength + the sum of the terms. X: the team's rows of the table; C: the model's terms on them (`eval_terms`); st: strength."""
    names = list(wp.ebm.term_names_)
    owner = {nm: part_of(nm, rid) for nm in names}
    C = np.asarray(C, dtype=float); n = len(C)
    P = np.zeros((n, len(PART_NAMES)))
    P[:, PART_NAMES.index("clock")] += icpt + np.asarray(st, dtype=float)
    for j, nm in enumerate(names):
        g = PART_NAMES.index(owner[nm])
        if " & " not in nm: P[:, g] += C[:, j]; continue
        ins = nm.split(" & ")
        bad = [a for a in ins if a not in X.columns or a not in _PART_OF]
        if bad: raise ValueError(f"{rid}: the pair {nm}: inputs {bad} not in the table or in no part (R-460)")
        v = C[:, j]; P[:, g] += v[0]                    # the starting owner keeps the pair's value at 0:00 at every reading
        if n < 2: continue
        d = np.diff(v)
        ch = []
        for a in ins:
            x = X[a].values.astype(float)
            same = (x[1:] == x[:-1]) | (np.isnan(x[1:]) & np.isnan(x[:-1]))
            ch.append(~same)
        ch = np.array(ch, dtype=float)
        k = ch.sum(axis=0); ch[:, k == 0] = 1.0; k[k == 0] = len(ins)
        for a, c in zip(ins, ch): P[1:, PART_NAMES.index(_PART_OF[a])] += np.cumsum(d * c / k)
    return P


def _raw_path(series_ids):
    import cache, tempfile
    return os.path.join(tempfile.gettempdir(), f"gvg_heldout_raw_{cache.fit_key('wp')}_{cache.ids_key(series_ids)}.pkl")


def _raw_keep(series_ids, raw):
    """The series' raw held-out chances of `calibrate`'s pass, kept on this machine (not in the repository, not in the cache) for
    `cases.winmodel_series`, which runs next in prepare in its own process. Marked with the keys it was priced under; `raw_series` refuses it on any other."""
    import cache, pickle
    meta = {"fit": cache.fit_key("wp"), "ids": cache.ids_key(series_ids), "table": cache.code_key("table"), "calibration": calib_key()}
    with open(_raw_path(series_ids), "wb") as fh: pickle.dump({"meta": meta, "raw": raw}, fh, protocol=4)


def raw_series(series_ids):
    """The series' raw held-out chances for series_ids: those kept by this machine's last `calibrate`, if priced under the keys in force (the win
    model's code and training set, the tables' code, the calibration), else one pass of its own (`heldout_pass`)."""
    import cache, pickle
    p = _raw_path(series_ids)
    if os.path.exists(p):
        try:
            d = pickle.load(open(p, "rb"))
            meta = {"fit": cache.fit_key("wp"), "ids": cache.ids_key(series_ids), "table": cache.code_key("table"), "calibration": calib_key()}
            if d["meta"] == meta and set(d["raw"]) == set(series_ids):
                print(f"the held-out chances of calibrate's pass, {len(d['raw'])} matches ({p})")
                return d["raw"]
        except Exception: pass
    return {rid: ser for rid, _, ser in heldout_pass(series_ids, series_ids)}


def _cal_bands(cells):
    """The calibration's bands from its cells ({(minute band, chance cell): n, raw, won, matches}): see `calibrate`."""
    out = []
    for band, (lo, hi) in enumerate(CAL_BANDS):
        rows = []
        for b in range(len(CAL_EDGES) - 1):
            c = cells.get((band, b))
            if not c or not c["n"]: continue
            raw, obs, nm = c["raw"] / c["n"], c["won"] / c["n"], len(c["matches"])
            rows.append({"from": CAL_EDGES[b], "to": CAL_EDGES[b + 1], "rows": c["n"], "matches": nm, "predicted": round(raw, 1),
                         "won": round(obs, 1), "_w": nm + CAL_PRIOR, "_v": (obs * nm + raw * CAL_PRIOR) / (nm + CAL_PRIOR), "_x": raw})
        blocks = [[r] for r in rows]
        v = lambda bl: sum(r["_v"] * r["_w"] for r in bl) / sum(r["_w"] for r in bl)
        i = 0
        while i < len(blocks) - 1:
            if v(blocks[i]) >= v(blocks[i + 1]): blocks[i] += blocks.pop(i + 1); i = max(i - 1, 0)
            else: i += 1
        knots = [[round(sum(r["_x"] * r["_w"] for r in bl) / sum(r["_w"] for r in bl), 2), round(min(max(v(bl), 0.5), 99.5), 2)] for bl in blocks]
        for r in rows:
            r["calibrated"] = round(_interp(knots, r["_x"]), 1)
            for k in ("_w", "_v", "_x"): r.pop(k)
        out.append({"minutes": [lo, hi if hi < 99 else None], "middle": (lo + min(hi, 26)) / 2, "knots": knots, "cells": rows})
    return out


def _interp(knots, p):
    """Straight lines between the knots; beyond the first and last knot, that knot's value (each end knot is the middle
    of a pooled block, so predictions more extreme than it read as that block's win rate). Lines to 0 and 100 (and,
    next, the end segments carried on) overrode the data at the ends, where most rows sit: teams given 0.4% after
    18:00 read 0.5% when 7.6% won."""
    if not knots: return p
    if p <= knots[0][0]: return knots[0][1]
    if p >= knots[-1][0]: return knots[-1][1]
    (x0, y0), (x1, y1) = next((a, b) for a, b in zip(knots, knots[1:]) if a[0] <= p <= b[0])
    return y0 + (y1 - y0) * (p - x0) / (x1 - x0) if x1 > x0 else y1


_CAL = None
def _cal_table():
    global _CAL
    if _CAL is None:
        try: _CAL = json.load(open(CALIB))["bands"]
        except (OSError, ValueError, KeyError): _CAL = []
        if _CAL and "knots" not in _CAL[0]: _CAL = []       # an older form: not used
    return _CAL


def calib_key():
    """Short hash of the calibration in force (for caches of win-chance series)."""
    import hashlib
    return hashlib.sha1(json.dumps(_cal_table(), sort_keys=True).encode()).hexdigest()[:8]


def calibrated(p, minute, bands=None):
    """A raw win chance (0..100) through the calibration: each neighbouring band's line, blended by minute. `bands`: a calibration other than the one
    in force (a candidate's own, `candidates`)."""
    if bands is None: bands = _cal_table()
    if not bands: return p
    mids = [b["middle"] for b in bands]
    if minute <= mids[0]: return round(_interp(bands[0]["knots"], p), 2)
    if minute >= mids[-1]: return round(_interp(bands[-1]["knots"], p), 2)
    i = next(k for k in range(len(mids) - 1) if mids[k] <= minute <= mids[k + 1])
    f = (minute - mids[i]) / (mids[i + 1] - mids[i])
    return round(_interp(bands[i]["knots"], p) * (1 - f) + _interp(bands[i + 1]["knots"], p) * f, 2)


def validate(df, X, y, groups, corr, extra=()):
    """Held-out comparison (matches held out whole): team strength alone, the glass box with and without corrections,
    and a black box given the same variables."""
    from sklearn.model_selection import GroupKFold
    from sklearn.ensemble import HistGradientBoostingClassifier
    import parallel
    k = min(6, groups.nunique())
    preds = {n: np.zeros(len(y)) for n in ("strength only", "glass box", "glass box without corrections", "black box")}
    folds = list(GroupKFold(n_splits=k).split(X, y, groups))
    # every fold's fits are independent: side by side on all cores (parallel.py), same results as one after another
    res = parallel.run(_validate_fold, [(X.iloc[tr], y.iloc[tr], X.iloc[te], corr, groups.iloc[tr].nunique()) for tr, te in folds])
    for (tr, te), r in zip(folds, res):
        preds["strength only"][te] = 1 / (1 + np.exp(-strength_score(X.iloc[te])))
        for n, v in r.items(): preds[n][te] = v
    if not corr: preds.pop("glass box without corrections")
    out = {}
    for n, p in preds.items():
        out[n] = {"all": _metrics(p, y.values)}
        for lo, hi in ((0, 5), (5, 10), (10, 15), (15, 99)):
            sel = (df["minute"] >= lo) & (df["minute"] < hi)
            if sel.sum(): out[n][f"{lo}-{hi if hi < 99 else 'end'} min"] = _metrics(p[sel.values], y.values[sel.values])
    # the matches that matter most for play: those that last (reach 15:00) and those even on strength
    length = df.groupby("match")["t"].transform("max")
    subsets = {"matches lasting 15 min+": (length >= 900).values,
               f"matches even on strength (gap under {EVEN_GAP})": (df["strength_gap"].abs().fillna(0) < EVEN_GAP).values}
    for n, p in preds.items():
        for name, sel in subsets.items():
            if sel.sum(): out[n][name] = dict(_metrics(p[sel], y.values[sel]), matches=int(df["match"][sel].nunique()))
    # by period (month played) and by strength band (Denning, November 2026 review): does the model hold across the meta
    # and at every level, or only where most of the data sits
    from common import period, strength_band
    per = df["match"].map(lambda r: period(r) or "?")
    band = df["strength_gap"].map(strength_band)
    out["by_period"], out["by_strength_band"] = {}, {}
    for name, col, store in (("period", per, out["by_period"]), ("band", band, out["by_strength_band"])):
        for v in sorted(col.unique()):
            sel = (col == v).values
            nm = int(df["match"][sel].nunique())
            if nm < 8: continue
            store[v] = {"matches": nm, **{n: _metrics(p[sel], y.values[sel]) for n, p in preds.items() if n in ("strength only", "glass box")}}
    g, s0 = out["glass box"]["all"], out["strength only"]["all"]
    # how sure: the glass box's log loss gain over strength alone, resampling whole matches (90% range)
    lossg = -(y.values * np.log(np.clip(preds["glass box"], .02, .98)) + (1 - y.values) * np.log(1 - np.clip(preds["glass box"], .02, .98)))
    losss = -(y.values * np.log(np.clip(preds["strength only"], .02, .98)) + (1 - y.values) * np.log(1 - np.clip(preds["strength only"], .02, .98)))
    gain = collections.defaultdict(list)
    for mm, a, b in zip(groups.values, losss, lossg): gain[mm].append(a - b)
    ms = list(gain); rnd = np.random.RandomState(7); boots = []
    for _ in range(500):
        pick = rnd.choice(len(ms), len(ms))
        vals = [v for i in pick for v in gain[ms[i]]]
        boots.append(float(np.mean(vals)))
    lo, hi = np.percentile(boots, [5, 95])
    out["gain_over_strength"] = {"log_loss_gain": round(float(np.mean(losss - lossg)), 3), "range_90": [round(float(lo), 3), round(float(hi), 3)]}
    out["verdict"] = ("beats strength alone" + (" (clear: the range excludes 0)" if lo > 0 else " (not yet clear: the range includes 0)")
                      if g["log_loss"] < s0["log_loss"] - 0.005 else
                      "not yet better than strength alone: treat the curves as noise")
    return out, preds["glass box"]


def _points(score):
    """A contribution in log odds shown as win-chance points for an otherwise even (50%) game."""
    return round((sig(score) - 0.5) * 100, 1)


def readable(ebm, use, X):
    """Every learned curve and table, in plain numbers."""
    terms = []
    imp = ebm.term_importances()
    for i, name in enumerate(ebm.term_names_):
        feats = ebm.term_features_[i]
        sc = ebm.term_scores_[i]; sd = ebm.standard_deviations_[i]
        if sd is None: sd = np.zeros_like(sc)        # a direction correction (monotonize) leaves no spread
        if len(feats) == 1:
            f = feats[0]; edges = list(ebm.bins_[f][0]) if len(ebm.bins_[f]) else []
            col = X[use[f]].dropna()
            lo, hi = (float(col.min()), float(col.max())) if len(col) else (None, None)
            bounds = [lo] + [float(e) for e in edges] + [hi]
            curve = [{"from": round(bounds[j], 2) if bounds[j] is not None else None,
                      "to": round(bounds[j + 1], 2) if bounds[j + 1] is not None else None,
                      "points": _points(sc[j + 1]), "plus_minus": round(float(sd[j + 1]) * 25, 1)}
                     for j in range(len(bounds) - 1)]
            terms.append({"term": name, "description": DESCRIPTIONS.get(name, ""), "importance": round(float(imp[i]), 3),
                          "missing_points": _points(sc[0]), "curve": curve})
        else:
            a, b = feats
            ea = [float(e) for e in (ebm.bins_[a][-1] if len(ebm.bins_[a]) else [])]
            eb = [float(e) for e in (ebm.bins_[b][-1] if len(ebm.bins_[b]) else [])]
            table = [[_points(sc[r + 1][c + 1]) for c in range(len(eb) + 1)] for r in range(len(ea) + 1)]
            terms.append({"term": name, "description": f"{DESCRIPTIONS.get(use[a], '')} TOGETHER WITH {DESCRIPTIONS.get(use[b], '')}",
                          "importance": round(float(imp[i]), 3), "rows": f"{use[a]} cut at {[round(e, 1) for e in ea]}",
                          "columns": f"{use[b]} cut at {[round(e, 1) for e in eb]}", "table_points": table})
    return sorted(terms, key=lambda t: -t["importance"])


class WPModel:
    def __init__(self, ebm, use):
        self.ebm, self.use = ebm, use

    @classmethod
    def fit_on(cls, ids):
        df, X, y, g = _frame(ids)
        ebm, use = _fit(X, y, corrections(), g.nunique())
        return cls(ebm, use)

    @classmethod
    def heldout(cls, ids, rid):
        """The win model fitted on ids without rid (a model that never saw that match), fitted once per training set
        and reused by every layer (cache.py)."""
        import cache
        return cache.heldout("wp", rid, list(ids), cls.fit_on)

    @classmethod
    def load_or_fit(cls):
        ids = [m for b in batches() for m in b["matches"]]
        return cls.fit_on(ids)

    def _terms(self, row):
        import pandas as pd
        x = pd.DataFrame([{n: row.get(n) for n in self.use + ["strength_gap"]}]).astype(float)
        contrib = list(self.ebm.eval_terms(x[self.use])[0])
        strength = float(strength_score(x)[0])
        total = float(np.ravel(self.ebm.intercept_)[0]) + strength + float(sum(contrib))
        return total, strength, contrib

    def raw_chance(self, row):
        """The model's own win chance (0..100), before calibration."""
        return sig(self._terms(row)[0]) * 100

    def explain(self, row):
        """Win chance (calibrated by minute, calibrate()), and each term's contribution in points for an otherwise even
        (50%) game: the same scale as the curves in wp_model.md, readable even when the chance is near 0 or 100%."""
        total, strength, contrib = self._terms(row)
        parts = [("team strength", _points(strength))] + [(self.ebm.term_names_[i], _points(c)) for i, c in enumerate(contrib)]
        minute = row.get("minute") if row.get("minute") is not None else (row.get("t") or 0) / 60
        p = calibrated(sig(total) * 100, minute)
        return round(p, 1), sorted([x for x in parts if abs(x[1]) >= 0.5], key=lambda kv: -abs(kv[1]))


def write_md(model):
    """The model in words: wp_model.md."""
    L = [f"# Win-probability model (batch {model['batch']}, {model['matches']} matches)", "",
         "Every number is win-chance points for an otherwise even game (50%), learned from the matches so far; "
         "\"+-\" is the uncertainty across bags. Few matches = rough curves.", "",
         "## How well it predicts (matches held out whole)", ""]
    L.append(f"**Verdict: {model['validation']['verdict']}.** Team strength alone is the baseline; the curves below are "
             "what the game state adds to it.")
    L.append("")
    if "gain_over_strength" in model["validation"]:
        gs = model["validation"]["gain_over_strength"]
        L.append(f"Gain over strength alone (log loss, resampling whole matches): {gs['log_loss_gain']:+}, 90% range "
                 f"{gs['range_90'][0]:+} to {gs['range_90'][1]:+}.")
        L.append("")
    for n, v in model["validation"].items():
        if n in ("verdict", "gain_over_strength", "by_period", "by_strength_band") or "all" not in v: continue
        L.append(f"- {n}: accuracy {v['all']['accuracy']:.0%}, log loss {v['all']['log_loss']} "
                 f"({'; '.join(f'{k} {vv['accuracy']:.0%}' for k, vv in v.items() if k != 'all')})")
    for key, lab in (("by_period", "By month played"), ("by_strength_band", "By strength band")):
        if model["validation"].get(key):
            L.append(f"- {lab} (glass box v strength alone, log loss; matches): " + "; ".join(
                f"{k} {x['glass box']['log_loss']} v {x['strength only']['log_loss']} ({x['matches']})" for k, x in model["validation"][key].items()))
    L += ["", "## What it learned, most important first", ""]
    for t in model["terms"]:
        L.append(f"### {t['term']} (importance {t['importance']})")
        L.append(t["description"])
        if "curve" in t:
            pts = [c for c in t["curve"] if c["from"] is not None]
            if pts:
                step = max(1, len(pts) // 8)
                L.append("; ".join(f"{c['from']} to {c['to']}: {c['points']:+} (+-{c['plus_minus']})" for c in pts[::step]))
        else:
            L.append(f"Rows: {t['rows']}. Columns: {t['columns']}.")
            for r in t["table_points"]: L.append("    " + "  ".join(f"{v:+6.1f}" for v in r))
        L.append("")
    if model["corrections"]:
        L += ["## Corrections applied", ""] + [f"- {c['term']}: {c['kind']} ({c.get('reason', '')})" for c in model["corrections"]]
    txt = "\n".join(L) + "\n"
    open(os.path.join(MODEL_DIR, "wp_model.md"), "w").write(txt)        # the page is off the site (main 5c27091); the model page (modelpage.py) holds its table


def fit_and_save(ids, batch):
    df, X, y, g = _frame(ids)
    corr = corrections()
    val, held = validate(df, X, y, g, corr)
    ebm, use = _fit(X, y, corr, g.nunique())
    model = {"format": "gvginfo.wp_model.v1", "batch": batch, "matches": int(g.nunique()), "rows": int(len(y)),
             "settings": SETTINGS, "stages": STAGES, "variables_in_use": use, "corrections": corr, "validation": val,
             "intercept_points": _points(float(np.ravel(ebm.intercept_)[0])), "terms": readable(ebm, use, X)}
    os.makedirs(MODEL_DIR, exist_ok=True)
    json.dump(model, open(os.path.join(MODEL_DIR, "wp_model.json"), "w"), indent=1)
    write_md(model)
    return model, WPModel(ebm, use), df, held, X, y


# ---- the price review: the checks of a price, as one command (R-946, R-963, R-964; docs/engine_notes/45-price-review.md)
# A price is a chance of winning for each team every 5 s of every match: the win model's held-out series (`cases.py winmodel-series`), the stand-in's
# (`model.py standin-series`), a candidate's (`model.py candidates`). `model.py checks` puts every price it is given through the same checks on the same
# matches and prints one table, the calibration by stage and strength gap, and the held-out test against the stand-in. Nothing here fits the win model.
REVIEW_COLS = ("t", "won", "strength_gap", "alive_diff", "res_in", "morale_diff", "stand", "boost_clock", "fight_state", "knights_diff", "archers_diff",
               "morale_total", "lord_damage_diff", "turtle_diff",
               "boost_near", "pinned_diff_s", "out_to_end_diff", "monk_hexes_diff", "monk_kd_diff", "lord_reach")      # the third set's (blank in tables stored before it)
END_S = 1680                 # 28:00: a match is over by then; rows after it (all eight of one team read as dead) are not a position
STEP_S = 5                   # a table row, and a reading of a price, every 5 s
STAGES_MIN = ((0, 5), (5, 10), (10, 18), (18, 24), (24, 28))
GAP_BANDS = ((0, 100, "under 100"), (100, 250, "100 to 250"), (250, 1e9, "250 or more"))
REVIEW_DRAWS = 300           # matches drawn again this many times for a 90% range
STAND_IN = "the stand-in"


def load_series(path):
    """A price from its file: {report id: {team: [chance % every 5 s, None where it has no reading]}}."""
    import gzip
    with (gzip.open(path, "rt") if path.endswith(".gz") else open(path)) as fh: d = json.load(fh)
    if d.get("step") != STEP_S or not d.get("matches"): raise ValueError(f"{path} holds no chance of winning every {STEP_S} s (R-460)")
    return d["matches"]


def standin_series(plays, out):
    """`model.py standin-series <plays file> <out.json.gz>`: the stand-in's chance of winning for every match of a plays file, each team, on the win
    model's 5 s grid, so both prices go through the same checks. The stand-in's own fit and position (cases.prices, the position kept every 10 s and
    at each death: `cases.py winchance`), fitted without the match's group; a reading holds until the next; the other team's chance is 100 less it
    (the stand-in is mirrored by its build). No flag lead read: no reading (None), never a nought."""
    import bisect, gzip, cases
    D, M = cases.load(plays); B, _ = cases.prices(D, M)
    res = {}
    for rid, fc in D["flag_cost"].items():
        S = fc.get("series")
        if S is None: raise ValueError("the plays file carries no position series: run moments.py all again on this engine (R-460)")
        if rid not in M: continue
        m = M[rid]; beta, gap = B[m["fold"]], m["gap"][S["team"]]
        other = next(t for t in m["teams"] if t != S["team"])
        secs = [r[0] for r in S["rows"]]
        def p_of(r):
            if r[1] is None: return None
            lord = (r[8] - r[9]) if r[8] is not None and r[9] is not None else 0.0
            aggr = (r[10] - r[11]) if r[10] is not None and r[11] is not None else 0.0
            return 100 * cases.chance(beta, [gap, r[1], r[2] - r[3], r[4] - r[5], r[7] - r[6], lord, aggr])      # as `cases.winchance` reads a row
        own = [p_of(S["rows"][max(0, bisect.bisect_right(secs, t) - 1)]) for t in range(0, int(secs[-1]) + 1, STEP_S)] if secs else []
        res[rid] = {S["team"]: [None if p is None else round(p, 2) for p in own], other: [None if p is None else round(100 - p, 2) for p in own]}
    with gzip.open(out, "wt") as fh:
        json.dump({"about": "The stand-in's chance of winning (%; the price of a position, cases.py section 1, fitted without the match's group) for every match of a "
                   "plays file, each team, every 5 s from 0:00: model.py standin-series. Read by `model.py checks`.", "step": STEP_S, "matches": res}, fh, separators=(",", ":"))
    print(f"the stand-in's chance every {STEP_S} s: {len(res)} matches: {out}")
    return res


def review_tables(ids, tables=None):
    """Each match's table as arrays, to 28:00: {report id: [(team, {column: array})]}, and the matches left out with why. `tables`: a folder of
    stored tables (`<key>_<report id>.json.gz`, as a Train batch's prepared state holds them) read in the cache's place."""
    import gzip, glob
    files = {}
    if tables:
        for f in glob.glob(os.path.join(tables, "**", "*.json.gz"), recursive=True): files[os.path.basename(f)[:-8].split("_", 1)[-1]] = f
    out, left = {}, collections.Counter()
    for rid in ids:
        if tables:
            if rid not in files: left["no stored table"] += 1; continue
            with gzip.open(files[rid], "rt") as fh: tab = json.load(fh)
        else: tab = match_table(rid, keep=False)
        by = collections.defaultdict(list)
        for r in tab:
            if r["t"] < END_S and in_play(r): by[r["team"]].append(r)
        if len(by) != 2: left["not two teams"] += 1; continue
        if any(rows[0]["won"] is None for rows in by.values()): left["no winner recorded"] += 1; continue
        out[rid] = []
        for tm, rows in by.items():
            rows.sort(key=lambda r: r["t"])
            if [r["t"] for r in rows] != list(range(0, STEP_S * len(rows), STEP_S)): raise ValueError(f"{rid}: the table is not one row every {STEP_S} s (R-460)")
            out[rid].append((tm, {c: np.array([np.nan if r.get(c) is None else float(r[c]) for r in rows]) for c in REVIEW_COLS}))
    return out, left


def mirrored(a, b):
    """Two teams' chances made to add to 100: each side's log odds less the other's, halved (the two readings of one position, averaged)."""
    la, lb = (np.log(np.clip(x, 0.01, 99.99) / (100 - np.clip(x, 0.01, 99.99))) for x in (a, b))
    p = 100 / (1 + np.exp(-(la - lb) / 2))
    return p, 100 - p


def _range(k, said, won):
    """Said, won and the gap (won less said, points) over readings (match index, chance %, won), with a 90% range from drawing matches again."""
    k, said, won = np.asarray(k), np.asarray(said, float), np.asarray(won, float)
    ok = np.isfinite(said); k, said, won = k[ok], said[ok], won[ok]
    if not len(k): return None
    ids, inv = np.unique(k, return_inverse=True)
    n = np.bincount(inv).astype(float); sp = np.bincount(inv, said); sw = np.bincount(inv, won)
    pick = np.random.default_rng(7).integers(0, len(ids), (REVIEW_DRAWS, len(ids)))
    d = 100 * sw[pick].sum(1) / n[pick].sum(1) - sp[pick].sum(1) / n[pick].sum(1)
    return {"readings": int(len(k)), "matches": int(len(ids)), "said": float(said.mean()), "won": float(100 * won.mean()),
            "gap": float(100 * won.mean() - said.mean()), "lo": float(np.percentile(d, 5)), "hi": float(np.percentile(d, 95))}


def _gap(r, short=False):
    if r is None: return "none"
    s = f"{r['gap']:+.1f} ({r['lo']:+.1f} to {r['hi']:+.1f})"
    return s if short else f"said {r['said']:.1f}, won {r['won']:.1f}: gap {s}; {r['matches']} matches"


def review_events(T):
    """What the checks read off the tables alone, once for every price: `T` = [(match index, 0 or 1 for the team's place, report id, team, columns)]."""
    E = {"tick": [], "land": [0, 0], "death": [], "up10": [], "down": [], "flicker": [], "jump60": [0, 0, 0]}
    for q, (k, j, rid, tm, x) in enumerate(T):
        st, bc, mo, al, ri, fs = x["stand"], x["boost_clock"], x["morale_diff"], x["alive_diff"], x["res_in"], x["fight_state"]
        n = len(st)
        for i in range(13, n - 13):
            if st[i-1] == 1 and 0 < bc[i-1] <= 10 and st[i] == 1 and bc[i] >= 100: E["tick"].append((q, i, mo[i] - mo[i-1], mo[i-1]))      # own boost landed, the stand held through
            if st[i] == 1 and 25 < bc[i] <= 30:
                E["land"][1] += 1; E["land"][0] += any(st[u-1] == 1 and st[u] == 1 and bc[u] >= 100 and bc[u-1] <= 10 for u in range(i + 1, min(i + 9, n)))
        for i in range(1, n - 13):
            s = al[i] - al[i-1]
            if abs(s) != 1 or ri[i] > ri[i-1] or ri[i] < 20: continue           # one more or one fewer alive, 20 s+ before the base res
            if j == 0:
                back = next((u - i for u in range(i + 1, i + 13) if ri[u] < ri[i] and (al[u] - al[i-1]) * s <= 0 and not ri[u] > ri[u-1]), None)
                wrap = next((u - i for u in range(i + 1, i + 13) if ri[u] > ri[u-1]), 99)
                if back is not None and back >= wrap: back = None
                E["death"].append((q, i, -s, back))                             # -s: +1 where the team that lost the player is this one
            if s == -1:
                up = next((u for u in range(i + 1, i + 3) if ri[u] < ri[i] and al[u] >= al[i-1]), None)
                if up: E["up10"] += [(q, u) for u in range(up, min(up + 12, n)) if ri[u] <= ri[up]]
                elif all(al[u] < al[i-1] for u in range(i, i + 5)): E["down"] += [(q, u) for u in range(i, i + 5)]
        if j == 0:
            same = lambda i: all(x[c][i-1] == x[c][i] == x[c][i+1] for c in ("alive_diff", "morale_diff", "stand", "knights_diff", "archers_diff"))
            E["flicker"] += [(q, i) for i in range(1, n - 1) if abs(fs[i] - fs[i-1]) >= 0.3 and abs(fs[i+1] - fs[i-1]) <= 0.1 and same(i)]
    return E


def review_checks(T, P, E, exact=False):
    """The checks of one price, in the order of the table: {check: what the data says}. `P`: the price's chance for each entry of T. `exact`: every
    move read over one reading (5 s), as the first pass read the win model; otherwise over two (10 s), since the stand-in is kept every 10 s and
    shows a death, a res or a boost up to one reading late."""
    L = 0 if exact else 1; S = 1 + L
    won = [x["won"][0] for _, _, _, _, x in T]
    out = {}
    # symmetry
    off = np.concatenate([np.abs(P[q] + P[q + 1] - 100) for q in range(0, len(T), 2)]); off = off[np.isfinite(off)]
    out["Symmetry"] = f"off 100 by 3+ in {100 * np.mean(off >= 3):.1f}% of readings, by 5+ in {100 * np.mean(off >= 5):.1f}%"
    # jumps and lag (the first team of each match: the second is its mirror or near it)
    big = und = steps = 0; d1, d2, after = [], [], []
    for q in range(0, len(T), 2):
        p = P[q]
        for i in range(0, len(p) - S, S):
            d = p[i + S] - p[i]
            if not np.isfinite(d): continue
            steps += 1
            if abs(d) >= 8:
                big += 1; w = p[i + S + 1:i + S + 4] - p[i + S]
                und += bool(len(w)) and np.nanmin(w * np.sign(d), initial=0) <= -0.7 * abs(d)
        for i in range(6, len(p) - 6, 6):
            a, b = p[i] - p[i-6], p[i+6] - p[i]
            if np.isfinite(a) and np.isfinite(b):
                d1.append(a); d2.append(b)
                if abs(a) >= 15: after.append((abs(a), np.sign(a) * b))
    out["Jumps"] = f"{big:,} steps of 8+ points in {STEP_S * S} s ({100 * big / max(steps, 1):.1f}% of steps); {100 * und / max(big, 1):.0f}% undone by 70%+ within 15 s"
    A = np.array(after) if after else np.zeros((0, 2))
    out["Lag"] = (f"a 30 s move against the next 30 s: correlation {np.corrcoef(d1, d2)[0, 1]:+.3f}; after a move of 15+ in 30 s ({len(A):,}) the next 30 s "
                  f"goes on by {A[:, 1].mean():+.1f} of {A[:, 0].mean():.1f}" if len(A) else "no move of 15+")
    # a boost coming
    def cal(mask_of, late=None):
        k, s, w = [], [], []
        for q, (kk, j, rid, tm, x) in enumerate(T):
            m = mask_of(x)
            if m.any(): k.append(np.full(int(m.sum()), kk)); s.append(P[q][m]); w.append(np.full(int(m.sum()), won[q]))
        return _range(np.concatenate(k), np.concatenate(s), np.concatenate(w)) if k else None
    bc = lambda a, b: (lambda x: (x["stand"] == 1) & (x["boost_clock"] > a) & (x["boost_clock"] <= b))
    out["A boost coming"] = "; ".join(f"own boost {a} to {b} s away: gap {_gap(cal(bc(a, b)), True)}" for a, b in ((60, 120), (30, 60), (0, 30))) + \
                            f". With 25 to 30 s left the boost lands in {100 * E['land'][0] / max(E['land'][1], 1):.0f}%"
    # a boost landing
    tk = [(q, i, dm, m0) for q, i, dm, m0 in E["tick"] if np.isfinite(P[q][i-1]) and np.isfinite(P[q][i + L])]
    stp = np.array([P[q][i + L] - P[q][i-1] for q, i, _, _ in tk]); dm = np.array([t[2] for t in tk]); m0 = np.array([t[3] for t in tk])
    pre = np.array([P[q][i-1] - P[q][i-7] for q, i, _, _ in tk]); post = np.array([P[q][i + 12] - P[q][i + 1 + L] for q, i, _, _ in tk])
    f = lambda m: f"{np.nanmean(stp[m]):+.1f} ({int(m.sum())})" if m.any() else "none"
    out["A boost landing"] = (f"step at the tick: {f(dm >= 60)} where no boost was held before; {f((dm >= 60) & (np.abs(m0) <= 15))} of those about even on morale, "
                              f"{f((dm >= 60) & (m0 < -15))} behind, {f((dm >= 60) & (m0 > 15))} ahead; {f(dm < 60)} where the team was boosted already. The 30 s before "
                              f"{np.nanmean(pre[dm >= 60]) if (dm >= 60).any() else 0:+.1f}, the 55 s after {np.nanmean(post[dm >= 60]) if (dm >= 60).any() else 0:+.1f}")
    # a death, then a res
    dv = [(q, i, sg, back) for q, i, sg, back in E["death"] if np.isfinite(P[q][i-1]) and np.isfinite(P[q][i + L])]
    back = np.array([np.nan if b is None else b for _, _, _, b in dv]); at = np.array([sg * (P[q][i + L] - P[q][i-1]) for q, i, sg, _ in dv])
    up = np.array([sg * (P[q][i + int(b) + L] - P[q][i-1]) if b is not None and b <= 2 else np.nan for q, i, sg, b in dv])
    q10 = back <= 2
    r_up = _range([T[q][0] for q, _ in E["up10"]], [P[q][u] for q, u in E["up10"]], [won[q] for q, _ in E["up10"]]) if E["up10"] else None
    out["A death, then a res"] = (f"{len(dv):,} deaths read 20 s+ before the base res: up within 10 s {100 * np.mean(q10):.0f}%, 20 s {100 * np.mean(back <= 4):.0f}%, 60 s "
                                  f"{100 * np.mean(np.isfinite(back)):.0f}%. Up within 10 s: {-np.nanmean(at[q10]):+.1f} at the death for the team that lost him, "
                                  f"{-np.nanmean(up[q10]):+.1f} once he is up. The 60 s after: gap {_gap(r_up, True)}")
    r_dn = _range([T[q][0] for q, _ in E["down"]], [P[q][u] for q, u in E["down"]], [won[q] for q, _ in E["down"]]) if E["down"] else None
    out["A death, he stays down"] = f"the 20 s after: gap {_gap(r_dn, True)}; at the death {-np.nanmean(at[~np.isfinite(back)]):+.1f} for the team that lost him"
    # the fight state
    fl = np.array([abs(P[q][i] - P[q][i-1]) for q, i in E["flicker"]]); fl = fl[np.isfinite(fl)]
    out["The fight state flicker"] = (f"{len(E['flicker']):,} one-reading swings of 0.3+ and back with nothing else changed, in {len({T[q][0] for q, _ in E['flicker']})} "
                                      f"matches; the chance moves {fl.mean():.1f} on average, {np.percentile(fl, 90):.1f} at the 90th percentile") if len(fl) else "none read"
    out["A fight being lost"] = (f"fight state -0.5 or lower: gap {_gap(cal(lambda x: x['fight_state'] <= -0.5), True)}; from minute 20: "
                                 f"{_gap(cal(lambda x: (x['fight_state'] <= -0.5) & (x['t'] >= 1200)), True)}; +0.5 or higher: {_gap(cal(lambda x: x['fight_state'] >= 0.5), True)}")
    late = lambda x: x["t"] >= 24 * 60
    r1, r2 = cal(lambda x: (x["knights_diff"] == -1) & (x["archers_diff"] == 0) & late(x)), cal(lambda x: (x["archers_diff"] < 0) & (x["knights_diff"] == 0) & late(x))
    r3 = cal(lambda x: (x["knights_diff"] < 0) & (x["archers_diff"] < 0) & (x["t"] < 600))
    out["NPC worth by minute"] = (f"one knight down, minute 24 on: gap {_gap(r1, True)} ({r1['matches'] if r1 else 0} matches); archers down, minute 24 on: {_gap(r2, True)}; "
                                  f"knights and archers down, minute 0 to 10: {_gap(r3, True)}")
    # the start level: the team the price favours at 0:00
    st0 = [(P[q][0], won[q], abs(T[q][4]["strength_gap"][0])) for q in range(len(T)) if np.isfinite(P[q][0]) and (P[q][0] > 50 or (P[q][0] == 50 and T[q][1] == 0))]
    A = np.array(st0)
    band = lambda a, b: (lambda m: f"{a} to {b}%: won {100 * A[m, 1].mean():.1f}% ({int(m.sum())})" if m.any() else f"{a} to {b}%: none")((A[:, 0] >= a) & (A[:, 0] < b))
    m = (A[:, 2] < 100) & (A[:, 0] >= 55)
    out["The start level"] = "favoured at " + "; ".join(band(a, b) for a, b in ((50, 55), (55, 60), (60, 70), (70, 85), (85, 101))) + \
                             (f". Strength gap under 100 and a start of 55%+: said {A[m, 0].mean():.1f}%, won {100 * A[m, 1].mean():.1f}% ({int(m.sum())})" if m.any() else
                              ". Strength gap under 100 and a start of 55%+: none")
    # the audit's checks (2026-12-02, notes 45 "The audit"): the faults a candidate is built against, so the candidates' run shows whether each is mended
    lead = lambda x: sum(np.sign(x[c]) for c in ("alive_diff", "knights_diff", "archers_diff", "morale_diff", "stand"))        # edges ahead less edges behind
    stg = lambda x, a, b: (x["t"] >= a * 60) & (x["t"] < b * 60)
    out["The stronger team behind on the field"] = "strength gap 100+ and behind on two or more of players alive, knights, archers, morale and the stand: " + "; ".join(
        f"minute {a} to {b}: {_gap(cal(lambda x, a=a, b=b: (x['strength_gap'] >= 100) & (lead(x) <= -2) & stg(x, a, b)))}" for a, b in ((0, 10), (10, 20), (20, 28))) + \
        f". Level on all five: {_gap(cal(lambda x: (x['strength_gap'] >= 100) & (lead(x) == 0) & (x['alive_diff'] == 0) & (x['morale_diff'] == 0) & (x['stand'] == 0)), True)}"
    tb = lambda x: (x["lord_damage_diff"] >= 1000) & (np.abs(x["strength_gap"]) < 250)
    out["The tiebreak in the last minute"] = (f"a Lord damage lead of 1,000+, strength gap under 250: minute 24 to 26: {_gap(cal(lambda x: tb(x) & stg(x, 24, 26)), True)}; 26 to 27: "
                                              f"{_gap(cal(lambda x: tb(x) & stg(x, 26, 27)), True)}; from 27:00: {_gap(cal(lambda x: tb(x) & stg(x, 27, 28)))}; from 27:00 with "
                                              f"fewer players alive: {_gap(cal(lambda x: tb(x) & stg(x, 27, 28) & (x['alive_diff'] < 0)))}")
    own_m = lambda x: (x["morale_total"] + x["morale_diff"]) / 2
    near = lambda x: (x["stand"] == 1) & (x["boost_clock"] > 0) & (x["boost_clock"] <= 30)
    out["A boost coming, by what it adds"] = (f"own boost 0 to 30 s away, the team's morale under 40 of 80: gap {_gap(cal(lambda x: near(x) & (own_m(x) < 40)), True)}; 40 to 79: "
                                              f"{_gap(cal(lambda x: near(x) & (own_m(x) >= 40) & (own_m(x) < 80)), True)}; a full boost held: {_gap(cal(lambda x: near(x) & (own_m(x) >= 80)), True)}")
    out["A team held in its base"] = (f"60 points more of the team at home than of the enemy: {_gap(cal(lambda x: x['turtle_diff'] >= 0.6))}; from minute 20: "
                                      f"{_gap(cal(lambda x: (x['turtle_diff'] >= 0.6) & (x['t'] >= 1200)), True)}")
    # the third set's checks (2026-12-02, notes 45 "The third set"); "none" on tables stored before its columns
    out["A boost that cannot be stopped"] = (f"own boost 30 s or less away and the enemy's flag cannot reach the stand before it: {_gap(cal(lambda x: x['boost_near'] == 2))}; "
                                             f"where it still can: {_gap(cal(lambda x: x['boost_near'] == 1))}")
    out["A team pinned in its base"] = (f"held in its base for 90 s or more of the last 180 beyond the enemy: {_gap(cal(lambda x: x['pinned_diff_s'] <= -90))}; from minute 20: "
                                        f"{_gap(cal(lambda x: (x['pinned_diff_s'] <= -90) & (x['t'] >= 1200)), True)}")
    out["A death that lasts to the end"] = (f"more players out to the end than the enemy (from 26:00): {_gap(cal(lambda x: x['out_to_end_diff'] < 0))}; fewer players alive, "
                                            f"minute 24 to 26: {_gap(cal(lambda x: (x['alive_diff'] < 0) & stg(x, 24, 26)), True)}")
    out["The tiebreak out of reach"] = (f"a Lord damage lead the team behind cannot make up before 28:00 (lord_reach 1 or more), from 26:00: {_gap(cal(lambda x: (x['lord_reach'] >= 1) & (x['t'] >= 1560)))}; "
                                        f"half of what it can still do (0.5 to 1): {_gap(cal(lambda x: (x['lord_reach'] >= 0.5) & (x['lord_reach'] < 1) & (x['t'] >= 1560)), True)}; before 26:00, 1 or more: "
                                        f"{_gap(cal(lambda x: (x['lord_reach'] >= 1) & (x['t'] < 1560)), True)}")
    out["The monks under pressure"] = (f"3+ more hexes put on the enemy's monks than on the own in the last 30 s: {_gap(cal(lambda x: x['monk_hexes_diff'] >= 3))}; an enemy monk knocked "
                                       f"down more than the own: {_gap(cal(lambda x: x['monk_kd_diff'] >= 1), True)}")
    return out


def review_calibration(T, P):
    """Calibration by stage of the match and by strength gap, from the stronger team's side (the first team where the gap is nought or not known):
    [(stage, gap band, the reading)], with every stage and every band whole."""
    rows = []
    def cell(lo, hi, g0, g1):
        k, s, w = [], [], []
        for q, (kk, j, rid, tm, x) in enumerate(T):
            g = x["strength_gap"][0]; g = 0.0 if not np.isfinite(g) else g
            if not (g > 0 or (g == 0 and j == 0)) or not g0 <= abs(g) < g1: continue
            m = (x["t"] >= lo * 60) & (x["t"] < hi * 60) & (x["t"] % TRAIN_STEP == 0)
            if m.any(): k.append(np.full(int(m.sum()), kk)); s.append(P[q][m]); w.append(np.full(int(m.sum()), x["won"][0]))
        return _range(np.concatenate(k), np.concatenate(s), np.concatenate(w)) if k else None
    for lo, hi in STAGES_MIN + ((0, 28),):
        for g0, g1, lab in GAP_BANDS + ((0, 1e9, "any"),):
            rows.append((f"{lo} to {hi} min" if (lo, hi) != (0, 28) else "the whole match", lab, cell(lo, hi, g0, g1)))
    return rows


def review_heldout(T, prices):
    """The held-out test on the same readings for every price (every 15 s, both teams, where every price has a reading): log loss, Brier score and how
    often the favoured team won, whole and by stage, and each price's log loss gain over the stand-in with a 90% range from drawing matches again."""
    k, t, w = (np.concatenate([np.full(len(x["t"]), v) if c is None else x[c] for q, (kk, j, rid, tm, x) in enumerate(T) for v in [kk]]) for c in (None, "t", "won"))
    P = {n: np.concatenate(p) for n, p in prices.items()}
    ok = (t % TRAIN_STEP == 0) & np.all([np.isfinite(p) for p in P.values()], axis=0)
    k, t, w = k[ok], t[ok], w[ok]
    loss = {n: (lambda p: -(w * np.log(p) + (1 - w) * np.log(1 - p)))(np.clip(p[ok] / 100, 0.02, 0.98)) for n, p in P.items()}
    out = {"readings": int(ok.sum()), "matches": int(len(np.unique(k))), "prices": {}}
    ids, inv = np.unique(k, return_inverse=True); n_m = np.bincount(inv).astype(float)
    pick = np.random.default_rng(7).integers(0, len(ids), (REVIEW_DRAWS, len(ids)))
    for n, p in P.items():
        q = np.clip(p[ok] / 100, 0.02, 0.98)
        r = {"log_loss": float(loss[n].mean()), "brier": float(np.mean((q - w) ** 2)), "favoured_won": float(np.mean((q > 0.5) == (w == 1))), "by_stage": {}}
        for lo, hi in STAGES_MIN:
            m = (t >= lo * 60) & (t < hi * 60)
            if m.any(): r["by_stage"][f"{lo} to {hi}"] = float(loss[n][m].mean())
        if STAND_IN in loss and n != STAND_IN:
            d = np.bincount(inv, loss[STAND_IN] - loss[n])
            draws = d[pick].sum(1) / n_m[pick].sum(1)
            r["gain_over_stand_in"] = [float((loss[STAND_IN] - loss[n]).mean()), float(np.percentile(draws, 5)), float(np.percentile(draws, 95))]
        out["prices"][n] = r
    return out


def checks(series, tables=None, exact=False, out_json=None, ids=None):
    """`model.py checks`: every price through the same checks. `series`: {name: file}; the stand-in's is named "the stand-in". A price whose two
    chances do not add to 100 is also read mirrored (`mirrored`). Prints the table of the checks, the calibration by stage and strength gap and the
    held-out test; returns it all."""
    S = {n: load_series(p) for n, p in series.items()}
    if ids is None:
        from integrity import usable
        ids = usable([m for b in batches() for m in b["matches"]])
    ids = [r for r in ids if all(r in s for s in S.values())]
    tabs, left = review_tables(ids, tables)
    T, P = [], {n: [] for n in S}
    for k, (rid, teams) in enumerate(tabs.items()):
        for j, (tm, x) in enumerate(teams):
            T.append((k, j, rid, tm, x))
            for n, s in S.items():
                p = np.array([np.nan if v is None else v for v in s[rid][tm]], float)[:len(x["t"])]
                if len(p) < len(x["t"]) - 2: raise ValueError(f"{rid}: {n} holds {len(p)} readings of {tm} and the table {len(x['t'])} (R-460)")
                P[n].append(np.concatenate([p, np.full(len(x["t"]) - len(p), np.nan)]))
    for n in list(S):                                     # a price that does not mirror: read again mirrored
        off = np.concatenate([np.abs(P[n][q] + P[n][q + 1] - 100) for q in range(0, len(T), 2)])
        if np.nanmean(off >= 1) > 0.01:
            P[n + ", mirrored"] = [None] * len(T)
            for q in range(0, len(T), 2): P[n + ", mirrored"][q], P[n + ", mirrored"][q + 1] = mirrored(P[n][q], P[n][q + 1])
    E = review_events(T)
    res = {"matches": len(tabs), "left_out": dict(left), "readings_a_team": int(sum(len(p) for p in next(iter(P.values()))) / 2),
           "checks": {n: review_checks(T, p, E, exact) for n, p in P.items()},
           "calibration": {n: review_calibration(T, p) for n, p in P.items()}, "heldout": review_heldout(T, P)}
    names = list(P)
    pr = print
    pr(f"The checks of a price (model.py checks): {res['matches']:,} matches, {res['readings_a_team']:,} readings a team, to 28:00" + (f"; left out: {dict(left)}" if left else "") + ".")
    pr(f"Moves are read over {'one reading (5 s)' if exact else 'two readings (10 s: the stand-in is kept every 10 s)'}. Gap = the share that won less what the price said, "
       "with a 90% range from drawing matches again.\n")
    for c in next(iter(res["checks"].values())):
        pr(f"### {c}")
        for n in names: pr(f"- {n}: {res['checks'][n][c]}")
        pr("")
    pr("### Calibration by stage and strength gap (the stronger team's side; said, won, gap with its range; matches)")
    pr("| Stage | Strength gap | " + " | ".join(names) + " |"); pr("|---|---|" + "---|" * len(names))
    for i, (stage, lab, _) in enumerate(res["calibration"][names[0]]):
        cells = [res["calibration"][n][i][2] for n in names]
        pr(f"| {stage} | {lab} | " + " | ".join("none" if c is None else f"{c['said']:.1f}, {c['won']:.1f}, {c['gap']:+.1f} ({c['lo']:+.1f} to {c['hi']:+.1f}); {c['matches']}" for c in cells) + " |")
    h = res["heldout"]
    pr(f"\n### The held-out test ({h['readings']:,} readings every {TRAIN_STEP} s in {h['matches']:,} matches, the same for every price; log loss, lower is better)")
    pr("| Price | Log loss | Brier | Favoured team won | " + " | ".join(f"{lo} to {hi} min" for lo, hi in STAGES_MIN) + " | Gain over the stand-in (90% range) |"); pr("|---|---|---|---|" + "---|" * (len(STAGES_MIN) + 1))
    for n in names:
        r = h["prices"][n]; g = r.get("gain_over_stand_in")
        pr(f"| {n} | {r['log_loss']:.4f} | {r['brier']:.4f} | {100 * r['favoured_won']:.1f}% | " + " | ".join(f"{r['by_stage'].get(f'{lo} to {hi}', float('nan')):.4f}" for lo, hi in STAGES_MIN) +
           " | " + ("" if g is None else f"{g[0]:+.4f} ({g[1]:+.4f} to {g[2]:+.4f}): " + ("beats it" if g[1] > 0 else "loses to it" if g[2] < 0 else "not told apart")) + " |")
    if out_json:
        json.dump(res, open(out_json, "w"), indent=1, default=lambda o: None)
    return res


# ---- the price review: the candidates, each fitted as the win model is and written as a price (notes 45, "What follows")
# A candidate is the win model with inputs put in the place of others (`as`: the input replaced -> what stands for it, in the corrections and the pairs
# too), inputs added, pairs offered, or its rows after 28:00 cut. Each is fitted without each of the 10 fixed groups of matches (cache.fold_of, as
# WPModel.heldout), calibrated by minute from its own held-out chances (as `calibrate`) and written every 5 s as a price, so `checks` reads it beside
# the stand-in. "as it is" is the win model fitted the same way, the line every other is set against. Fits: on GitHub at a checkpoint, never in a chat.
_NEW = {"morale_diff": ["dp_diff", "boost_diff"], "down_diff_s": ["down_usual_diff_s"], "fight_state": ["fight_state_smooth"]}
_SMOOTH = {n: [n + "_smooth"] for n in SMOOTHED}
_FIVE = {"cut": True, "as": _NEW, "add": ["fight_base"], "pairs": [["fight_base", "res_in"], ["fight_base", "fight_state"]]}
# The audit's candidates (2026-12-02, notes 45 "The audit"), each against one fault found. `strength`: the strength gap may enter the pairs named (its level at
# 0:00 stays the constant part it is: it gets no curve of its own). A pair that names a replaced input is carried to what stands for it.
_AUDIT = (
    ("strength with the clock", {"strength": True, "pairs": [["strength_gap", "minute"]]}),
    ("strength with the field", {"strength": True, "pairs": [["strength_gap", "morale_diff"], ["strength_gap", "alive_diff"], ["strength_gap", "knights_diff"], ["strength_gap", "stand"], ["strength_gap", "fight_state"]]}),
    ("the tiebreak's clock", {"add": ["lord_catchup"], "pairs": [["lord_catchup", "alive_diff"]]}),
    ("the boost's gain", {"add": ["boost_gain"], "pairs": [["boost_gain", "boost_clock"]]}),
    ("counts smoothed", {"as": _SMOOTH}),
    ("held in its base", {"add": ["turtle_diff"]}),
    ("a full pit", {"pairs": [["pit_pressure_diff", "knights_diff"]]}),
    ("NPCs by the clock", {"pairs": [["knights_diff", "minute"], ["archers_diff", "minute"], ["bodyguard_diff", "minute"]]}),
    ("a dead monk", {"add": ["monks_alive_diff"]}),
    ("the monks' energy", {"add": ["monk_energy_diff", "monk_energy_low_diff"], "pairs": [["monk_energy_diff", "fight_state"]]}),
    ("a health lead", {"add": ["health_diff"], "pairs": [["health_diff", "alive_diff"]]}),
    ("a carrier near the stand", {"add": ["carrier_near_diff"]}),
    ("death penalty by player", {"add": ["dp_worst_diff", "monk_dp_diff"]}),
)
_FINER = ("finer curves", {"settings": {"max_bins": 32}})      # every curve in 32 steps for 16: a death or a boost across one step's edge moves the chance by the whole step
_ALL = {"cut": True, "strength": True, "as": dict(_NEW, **_SMOOTH), "add": [x for _, v in (("", _FIVE),) + _AUDIT for x in v.get("add") or []],
        "pairs": [p for _, v in (("", _FIVE),) + _AUDIT for p in v.get("pairs") or []]}
# After the candidates' run (run 46780326317, R-974): strength with the clock, which mends the largest fault at no loss, with the three inputs that came nearest
# to beating "as it is" (death penalty by player, a health lead, the monks' energy); and the three without it, to tell whether they add to each other.
_NEAR = [v for n, v in _AUDIT if n in ("death penalty by player", "a health lead", "the monks' energy")]
_THREE = {"add": [x for v in _NEAR for x in v["add"]], "pairs": [p for v in _NEAR for p in v.get("pairs") or []]}
_KEPT = (("the three inputs together", _THREE),
         ("the four together", dict(_THREE, strength=True, pairs=[["strength_gap", "minute"]] + _THREE["pairs"])))
# The third set (2026-12-02; his word: everything on the list put to him but the health lead by hall and more matches). Each is the four together with
# its own inputs and pairs; the fit is given the steps of the inputs named in `_CUTS`. Why the steps: the fit cuts every input into 16 steps of about equal
# count and joins a rare value to its neighbour, so a state that is rare and decisive (a Lord damage lead out of reach, a death after 26:00) is averaged
# with the common one beside it: in a test on made-up data a state worth 2.5 on 0.3% of rows was learned as 0.3, and as 1.4 to 1.6 with its own step.
# That is the root the tiebreak's clock failed at (`lord_catchup`, notes 45). The steps are the input's own marks; the pinned seconds' and the clock's are Claude's.
def _mid(v): return [round((a + b) / 2, 4) for a, b in zip(v[:-1], v[1:])]
_MARKS = sorted({k * g for k in __import__("features").REACH_MARKS for g in (-1, 1)} | {0})
_CUTS = {"lord_reach": _mid(_MARKS), "lord_guard": _mid(list(range(-4, 5))), "out_to_end_diff": _mid(list(range(-3, 4))), "boost_near": _mid(list(range(-2, 3))),
         "pinned_diff_s": [-132.5, -87.5, -42.5, -12.5, 12.5, 42.5, 87.5, 132.5], "npcs_lost_lately_diff": _mid(list(range(-2, 3))),
         "monk_hexes_diff": [-4.5, -2.5, -1.5, -0.5, 0.5, 1.5, 2.5, 4.5], "monk_intr_diff": _mid(list(range(-2, 3))), "monk_kd_diff": _mid(list(range(-2, 3)))}
_CLOCK = {"minute": [float(k) for k in range(2, 27, 2)] + [27.0]}        # the clock in the game's own two-minute steps (the base res), and the last minute apart
_FOUR = dict(_THREE, strength=True, pairs=[["strength_gap", "minute"]] + _THREE["pairs"])
_SET3 = (
    ("the monks under pressure", {"add": ["monk_hexes_diff", "monk_intr_diff", "monk_kd_diff", "ench_up_diff"]}),
    ("the tiebreak reached", {"add": ["lord_reach", "lord_guard"], "pairs": [["lord_reach", "lord_guard"], ["lord_reach", "alive_diff"]]}),
    ("strength learned from the match", {"add": ["kills_so_far_diff", "boosts_so_far_diff"], "pairs": [["strength_gap", "kills_so_far_diff"], ["strength_gap", "boosts_so_far_diff"]]}),
    ("pinned in its base", {"add": ["pinned_diff_s", "npcs_lost_lately_diff"], "pairs": [["pinned_diff_s", "minute"], ["pinned_diff_s", "npcs_lost_lately_diff"]]}),
    ("a boost that cannot be stopped", {"add": ["boost_near"]}),
    ("the clock in two-minute steps", {"cuts": _CLOCK}),
    ("deaths that last to the end", {"add": ["out_to_end_diff"], "pairs": [["alive_diff", "minute"], ["morale_diff", "minute"]], "cuts": _CLOCK}),
    ("the fight state before", {"add": ["fight_state_before"], "pairs": [["fight_state", "fight_state_before"]]}),
)
def _on(base, *more):
    """A candidate built on another: its inputs, pairs and replaced inputs after the base's, the steps of every input in hand that `_CUTS` names, its settings."""
    add = list(base.get("add") or []) + [x for v in more for x in v.get("add") or []]
    cuts = dict({n: _CUTS[n] for n in add if n in _CUTS}, **{k: c for v in (base,) + more for k, c in (v.get("cuts") or {}).items()})
    out = dict(base, add=add, pairs=list(base.get("pairs") or []) + [p for v in more for p in v.get("pairs") or []], **({"cuts": cuts} if cuts else {}))
    quiet = list(dict.fromkeys(x for v in (base,) + more for x in v.get("quiet") or []))
    if quiet: out["quiet"] = quiet
    for k in ("as", "settings"):
        got = dict(base.get(k) or {}, **{a: b for v in more for a, b in (v.get(k) or {}).items()})
        if got: out[k] = got
    return out
_THIRD = tuple((n, _on(_FOUR, v)) for n, v in _SET3) + (
    ("strength learned without the clock", _on(dict(_THREE, strength=True), _SET3[2][1])),       # whether the match so far stands in for the clock (R-972)
    ("the third set together", _on(_FOUR, *[v for _, v in _SET3])))
# The fourth set (2026-12-02; his word after the blending look): each tried ALONE on the base, the four together with the tiebreak reached, which is refitted
# in the same run as the line (`the tiebreak reached`). New inputs, then the earlier candidates again on this base, then the base fitted steadier.
_CUTS.update({"no_res_dead_diff": _mid(list(range(-3, 4))), "npcs_late_diff": _mid(list(range(-3, 4))), "bodyguard_since_diff": [-117.5, -62.5, -32.5, -2.5, 2.5, 32.5, 62.5, 117.5],
              "monk_killed_lately_diff": _mid(list(range(-2, 3))), "fight_half": _mid([-1, 0, 1]), "aggr_reach": _mid(_MARKS)})
_BASE = dict(_THIRD)["the tiebreak reached"]
_A = dict(_AUDIT); _V = {"morale in two": {"as": {"morale_diff": _NEW["morale_diff"]}}, "usual time down": {"as": {"down_diff_s": _NEW["down_diff_s"]}},
                         "fight in a base": {"add": ["fight_base"], "pairs": [["fight_base", "res_in"], ["fight_base", "fight_state"]]}}
_S3 = dict(_SET3)
_SET4 = (
    ("an enemy dead with no res left", {"add": ["no_res_dead_diff"]}),
    ("NPCs killed late", {"add": ["npcs_late_diff"]}),
    ("the Bodyguard killed", {"add": ["bodyguard_since_diff"]}),
    ("a monk killed", {"add": ["monk_killed_lately_diff"]}),
    ("positioning", {"add": ["out_of_range_diff", "monk_spread_diff"]}),
    ("the main fight on the enemy half", {"add": ["fight_half"]}),
    ("a damage lead", {"add": ["dmg_lately_diff"]}),
    ("aggressiveness and the Lord's health", {"add": ["aggr_diff", "lord_hp_gr_diff"]}),
    ("the tiebreak on aggressiveness", {"add": ["aggr_reach"], "pairs": [["aggr_reach", "lord_guard"]]}),
    ("the clock in two-minute steps on the base", _S3["the clock in two-minute steps"]),
    ("a boost that cannot be stopped on the base", _S3["a boost that cannot be stopped"]),
    ("the fight state before on the base", _S3["the fight state before"]),
    ("the boost's gain on the base", _A["the boost's gain"]),
    ("a full pit on the base", _A["a full pit"]),
    ("usual time down on the base", _V["usual time down"]),
    ("a dead monk on the base", _A["a dead monk"]),
    ("counts smoothed on the base", _A["counts smoothed"]),
    ("NPCs by the clock on the base", _A["NPCs by the clock"]),
    ("fight in a base on the base", _V["fight in a base"]),
    ("morale in two on the base", _V["morale in two"]),
    ("the base fitted steadier", {"settings": {"outer_bags": 8}}),
)
_FOURTH = tuple((n, _on(_BASE, v)) for n, v in _SET4)
# The fifth set (2026-12-02, R-980; the last run): three combinations of the inputs that cost nothing alone, each on the base, and the widest blended
# with the stand-in. `blend`: the candidate's mirrored chance and the named price's, averaged in log odds; the weight for each of the 10 groups of
# matches is chosen on the other nine (`_blend`), so the blended chance is held out as the candidate's own is. The base is refitted as the line.
_S4 = dict(_SET4)
_NARROW = _on(_BASE, _S4["the tiebreak on aggressiveness"], _S3["a boost that cannot be stopped"])
_MID = _on(_NARROW, _S4["the main fight on the enemy half"], _A["counts smoothed"], _S4["NPCs killed late"], _S4["aggressiveness and the Lord's health"])
_WIDE = _on(_MID, _S4["an enemy dead with no res left"], _A["a dead monk"])
RECORD = _WIDE               # the win model of record (R-981, "Go with wide"), until round 2's checkpoint names it again below with the two kept of the sixth run
_FIFTH = (("the narrow set", _NARROW), ("the mid set", _MID), ("the wide set", _WIDE), ("the wide set blended with the stand-in", dict(_WIDE, blend="the stand-in")))
# The sixth set (2026-12-02, R-996 and R-997; notes 45 "The blind spots"): the four blind spots Opus's look at R-947's moments found, each ALONE on the
# record (the wide set, refitted in the same run as the line), then together. What the clock makes certain: the numbers as they will stand after the base
# res (with players alive read beside the seconds to it, in steps near the res), morale with a boost no flag can stop already in it (in morale's place,
# and beside it). A Lord kill under way: the Lord's health given its own steps (both readings of it are in the record and carried little: the fit joins
# a rare low value to its neighbour, `_CUTS`), and his point, the Lord under threat read from position (the seconds he has left with the damage dealers at
# him, the seconds his defenders need, the monks with the attackers, read beside each other and beside the guard). The steps are Claude's.
_CUTS.update({"alive_after_res_diff": _mid(list(range(-3, 4))), "lord_kill_s_diff": [-100.0, -75.0, -45.0, -22.5, -7.5, 7.5, 22.5, 45.0, 75.0, 100.0],
              "lord_help_s_diff": [-60.0, -30.0, -15.0, -5.0, 5.0, 15.0, 30.0, 60.0], "lord_att_monks_diff": _mid(list(range(-3, 4)))})
_HP_STEPS = [-0.9, -0.7, -0.5, -0.3, -0.15, -0.05, 0.05, 0.15, 0.3, 0.5, 0.7, 0.9]
_BLIND = (
    ("the numbers after the res", {"add": ["alive_after_res_diff"], "pairs": [["alive_diff", "res_in"]], "cuts": {"res_in": [5.0, 10.0, 15.0, 20.0, 30.0, 45.0, 60.0, 90.0]}}),
    ("a certain boost counted", {"as": {"morale_diff": ["morale_certain_diff"]}}),
    ("a certain boost beside morale", {"add": ["morale_certain_diff"]}),
    ("the Lord's health in its own steps", {"cuts": {"lord_health_diff": _HP_STEPS, "lord_hp_gr_diff": _HP_STEPS}}),
    ("the Lord under threat", {"add": ["lord_kill_s_diff", "lord_help_s_diff", "lord_att_monks_diff"],
                               "pairs": [["lord_kill_s_diff", "lord_help_s_diff"], ["lord_kill_s_diff", "lord_exposed_diff"]]}),
)
_B = dict(_BLIND)
_SIXTH = tuple((n, _on(_WIDE, v)) for n, v in _BLIND) + (
    ("the blind spots together", _on(_WIDE, _B["the numbers after the res"], _B["a certain boost counted"], _B["the Lord's health in its own steps"], _B["the Lord under threat"])),)
# The win model of record from round 2's checkpoint (his "yes", 2026-12-03, to the two kept of the sixth run, notes 45): the wide set with the numbers
# after the res and a certain boost counted in morale's place. Not tested together alone before this fit: the checkpoint's Train batch is their first
# fit as one; its held-out test is read against the wide set's (0.3432) before anything is said of it.
RECORD = _on(_WIDE, _B["the numbers after the res"], _B["a certain boost counted"])
VARIANTS = (
    ("as it is", {}),
    ("rows after 28:00 cut", {"cut": True}),
    ("morale in two", {"as": {"morale_diff": _NEW["morale_diff"]}}),
    ("usual time down", {"as": {"down_diff_s": _NEW["down_diff_s"]}}),
    ("fight state smoothed", {"as": {"fight_state": _NEW["fight_state"]}}),
    ("fight in a base", {"add": ["fight_base"], "pairs": [["fight_base", "res_in"], ["fight_base", "fight_state"]]}),
    ("the first five together", _FIVE),
) + _AUDIT + (_FINER, ("all together", _ALL)) + _KEPT + _THIRD + _FOURTH + _FIFTH + _SIXTH
# The fit's own candidates (`common.FIT_BUILD`; off, the list is as it was). The first is the record still learning from the seconds after the result (A3),
# set beside "as it is", which does not; both are scored on the same readings, those before it.
# Then each new input alone on the record, in the order of the fit's list: the runs that try them, and keep or drop them, are the fit's, not this build's.
# Each input is a count or a state with few values, so each is given its own step for every value (`_CUTS`: a rare state is else joined to its neighbour).
# C7: the record's pairs of a certain boost with a Lord input do nothing while that input is blank (`quiet`), and, beside that, the certain boost given as an input of its own.
_CUTS.update({"res_ready_own": [0.5], "res_ready_enemy": [0.5], "no_res_monk_own": [0.5, 1.5], "no_res_monk_enemy": [0.5, 1.5], "monk_band_own": [0.5, 1.5, 2.5], "monk_band_enemy": [0.5, 1.5, 2.5],
              "spare_flag_diff": _mid(list(range(-2, 3))), "heavy_in_reach_diff": _mid(list(range(-3, 4))), "boost_certain": [-0.5, 0.5]})
_LORD_BLANKS = ["lord_damage_diff", "lord_health_diff", "lord_reach", "lord_guard", "aggr_diff", "aggr_reach", "lord_hp_gr_diff"]      # the record's inputs that are blank in a match where either Lord's damage was not seen (a whole match, 6% of them)
_BANDS = {"add": ["monk_band_own", "monk_band_enemy"], "pairs": [["monk_band_own", "fight_state"], ["monk_band_enemy", "fight_state"]]}
_FIT = (
    ("the record", RECORD),
    ("readings after the result left in", dict(RECORD, after_result=True)),
    ("his four energy bands for the low cut-off", _on(dict(RECORD, add=[n for n in RECORD["add"] if n != "monk_energy_low_diff"]), _BANDS)),
    ("a certain boost quiet where a Lord was not seen", _on(RECORD, {"quiet": _LORD_BLANKS})),
    ("a certain boost as a state of its own", _on(RECORD, {"quiet": _LORD_BLANKS, "add": ["boost_certain"]})),
    ("a res in hand", _on(RECORD, {"add": ["res_ready_own", "res_ready_enemy", "no_res_monk_own", "no_res_monk_enemy"], "pairs": [["res_ready_own", "monks_alive_diff"], ["res_ready_enemy", "monks_alive_diff"]]})),
    ("a spare flag", _on(RECORD, {"add": ["spare_flag_diff"], "pairs": [["spare_flag_diff", "stand"]]})),
    ("a heavy player in their reach", _on(RECORD, {"add": ["heavy_in_reach_diff"], "pairs": [["heavy_in_reach_diff", "fight_state"]]})),
)
if common.FIT_BUILD: VARIANTS += _FIT


def _cols(spec):
    """A candidate's columns: the win model's inputs less those it replaces, what stands for them, then what it adds."""
    as_ = spec.get("as") or {}
    return [n for n in NAMES if n not in as_] + [x for v in as_.values() for x in v] + list(spec.get("add") or [])


def _carried(spec, corr):
    """Corrections carried to a candidate: one that names a replaced input goes to what stands for it; where the strength gap enters pairs it gets no curve
    of its own (it is the constant part)."""
    as_ = spec.get("as") or {}
    if spec.get("strength"): corr = list(corr) + [{"term": "strength_gap", "kind": "main_drop", "reason": "the strength gap is the constant part: it enters pairs only"}]
    cc = []
    for c in corr:
        for combo in itertools.product(*[as_.get(t, [t]) for t in c["term"].split(" & ")]):
            d = dict(c, term=" & ".join(combo))
            if "with" in d: d["with"] = [x for w in d["with"] for x in as_.get(w, [w])]
            cc.append(d)
    return cc


def _variant_setup(spec, corr, steady):
    """A candidate's columns, corrections and pairs: every correction and chosen pair that names a replaced input is carried to what stands for it."""
    as_ = spec.get("as") or {}
    cols, cc = _cols(spec), _carried(spec, corr)
    pairs = None
    if steady is not None or spec.get("pairs"):
        pairs = [list(q) for p in (steady or []) for q in itertools.product(*[as_.get(t, [t]) for t in p])] + [list(q) for p in spec.get("pairs") or [] for q in itertools.product(*[as_.get(t, [t]) for t in p])]
    return cols, cc, pairs


def _variant_fold(job):
    """One held-out fit of one candidate, and its chance for every row of the group left out. Top level for parallel.py."""
    import pandas as pd
    global _JOB, _JOB_PAIRS, _JOB_STRENGTH, _JOB_SETTINGS, _JOB_CUTS, _JOB_QUIET
    cols, Xtr, ytr, Xte, corr, n_tr, pairs, strength, settings, cuts, quiet = job
    _JOB, _JOB_PAIRS, _JOB_STRENGTH, _JOB_SETTINGS, _JOB_CUTS, _JOB_QUIET = True, pairs, strength, settings, cuts, quiet
    try:
        m, use = _fit(pd.DataFrame(Xtr, columns=cols), pd.Series(ytr), corr, n_tr)
        return 100 * _predict(m, use, pd.DataFrame(Xte, columns=cols))
    finally: _JOB, _JOB_PAIRS, _JOB_STRENGTH, _JOB_SETTINGS, _JOB_CUTS, _JOB_QUIET = False, None, False, None, None, None


BLEND_STEP = 0.01            # the blend's weight is looked for on this grid, 0 (the candidate alone) to 1 (the other price alone)
def _blend(cal, other, mk, team, mt, mw, fold):
    """A candidate's chance blended with another price's (R-980). Both are read mirrored first (the two teams' chances of one reading made to add to
    100), then averaged in log odds: (1 - w) of the candidate's and w of the other's. For each group of matches w is the one with the least log
    loss on the readings of the other nine (every 15 s to 28:00, a winner known, both prices there; the loss as the held-out test counts it), so no
    match's own result chose its weight. Where the other price has no reading the candidate's mirrored chance stands. Returns the chances and
    {group: weight}."""
    rows = collections.defaultdict(dict)
    for i in range(len(mk)): rows[int(mk[i])].setdefault(team[i], {})[int(mt[i])] = i
    a, b = np.full(len(mk), np.nan), np.full(len(mk), np.nan)
    for k, d in rows.items():
        if len(d) != 2: raise ValueError(f"match {k} of the blend holds {len(d)} teams, not two (R-460)")
        (_, A), (_, B) = sorted(d.items())
        ts = sorted(set(A) & set(B)); ia, ib = [A[t] for t in ts], [B[t] for t in ts]
        a[ia], a[ib] = mirrored(cal[ia], cal[ib])
        b[ia], b[ib] = mirrored(other[ia], other[ib])
    la, lb = (np.log(np.clip(x, 0.01, 99.99) / (100 - np.clip(x, 0.01, 99.99))) for x in (a, b))
    ok = np.isfinite(la) & np.isfinite(lb) & (mw >= 0) & (mt % TRAIN_STEP == 0) & (mt < END_S)
    if not ok.any(): raise ValueError("the blend has no reading that both prices hold (R-460)")
    grid = np.round(np.arange(0, 1 + BLEND_STEP / 2, BLEND_STEP), 4)
    def loss(w, m):
        q = np.clip(1 / (1 + np.exp(-((1 - w) * la[m] + w * lb[m]))), 0.02, 0.98)
        return float(-np.mean(mw[m] * np.log(q) + (1 - mw[m]) * np.log(1 - q)))
    out, weights = np.where(np.isfinite(a), a, cal), {}
    for f in sorted(set(fold.tolist())):
        tr = ok & (fold != f)
        w = float(grid[int(np.argmin([loss(w, tr) for w in grid]))]) if tr.any() else 0.0
        weights[int(f)] = w
        te = (fold == f) & np.isfinite(la) & np.isfinite(lb)
        out[te] = 100 / (1 + np.exp(-((1 - w) * la[te] + w * lb[te])))
    return out, weights


def candidates(out, tables=None, only=None, first=None, prices=None):
    """`model.py candidates <out folder>`: every candidate of VARIANTS fitted held out and written as a price (`<out>/<name>.json.gz`), then all of
    them through `checks` with the prices given beside them (the stand-in). `tables`: stored tables in the cache's place; a candidate whose inputs
    the tables do not hold is left out and said. `first`: only the first N matches (a test of the code, never a result)."""
    import cache, gzip, glob, parallel
    from integrity import usable
    ids = usable([m for b in batches() for m in b["matches"]])
    files = {}
    if tables:
        for f in glob.glob(os.path.join(tables, "**", "*.json.gz"), recursive=True): files[os.path.basename(f)[:-8].split("_", 1)[-1]] = f
        ids = [r for r in ids if r in files]
    if first: ids = ids[:int(first)]
    allc = list(dict.fromkeys(NAMES + [n for n, _, _ in CANDIDATES + PRICE_CANDIDATES + FIT_CANDIDATES]))
    X, meta, have, play = [], [], None, []                     # one row every 5 s for each team: the columns, then (match index, team, t, won or -1)
    for k, rid in enumerate(ids):
        if tables:
            with gzip.open(files[rid], "rt") as fh: tab = json.load(fh)
        else: tab = match_table(rid, keep=False)
        if have is None: have = [c for c in allc if c in tab[0]]
        X.append(np.array([[np.nan if r.get(c) is None else float(r[c]) for c in have] for r in tab]))
        play += [in_play(r) for r in tab]
        meta += [(k, r["team"], r["t"], -1 if r["won"] is None else int(r["won"])) for r in tab]
    X = np.vstack(X); mk = np.array([m[0] for m in meta]); mt = np.array([m[2] for m in meta]); mw = np.array([m[3] for m in meta])
    # A3: no reading from the result on is fitted on, calibrated on or scored. One candidate ("after_result") still learns from them, as the price did, so the
    # run can say what the cut does; it is calibrated and scored on the readings before the result like every other (Fable Analysis, batch read 26)
    play = np.array(play)
    fold = np.array([cache.fold_of(r) for r in ids])[mk]
    corr, steady = corrections(record=False), steady_choice(record=False)
    todo = []
    for name, spec in VARIANTS:
        if only and name not in only: continue
        cols, cc, pairs = _variant_setup(spec, corr, steady)
        miss = [c for c in cols if c not in have]
        if miss: print(f"left out: {name} (the tables do not hold {', '.join(miss)})"); continue
        todo.append((name, spec, cols, cc, pairs))
    folds = sorted(set(fold.tolist()))
    def make(i):
        name, spec, cols, cc, pairs = todo[i // len(folds)]; f = folds[i % len(folds)]
        ix = [have.index(c) for c in cols]
        tr = (fold != f) & (mw >= 0) & (mt % TRAIN_STEP == 0) & ((mt < END_S) if spec.get("cut") else True) & (True if spec.get("after_result") else play)
        te = fold == f
        return (cols, X[tr][:, ix], mw[tr], X[te][:, ix], cc, int(len(np.unique(mk[tr]))), pairs, bool(spec.get("strength")), spec.get("settings"), spec.get("cuts"), spec.get("quiet"))
    res = parallel.run_lazy(_variant_fold, make, len(todo) * len(folds))
    os.makedirs(out, exist_ok=True)
    series = dict(prices or {})
    for v, (name, spec, cols, cc, pairs) in enumerate(todo):
        raw = np.full(len(mk), np.nan)
        for j, f in enumerate(folds): raw[fold == f] = res[v * len(folds) + j]
        cells = collections.defaultdict(lambda: {"n": 0, "raw": 0.0, "won": 0, "matches": set()})          # as `calibrate`: every 15 s, by minute band and chance
        for i in np.nonzero((mw >= 0) & (mt % TRAIN_STEP == 0) & play)[0]:
            band = next(b for b, (lo, hi) in enumerate(CAL_BANDS) if lo <= mt[i] / 60 < hi)
            b = min(max(e for e, edge in enumerate(CAL_EDGES[:-1]) if raw[i] >= edge), len(CAL_EDGES) - 2)
            c = cells[(band, b)]; c["n"] += 1; c["raw"] += raw[i]; c["won"] += int(mw[i]) * 100; c["matches"].add(int(mk[i]))
        bands = _cal_bands(cells)
        cal = np.array([float(calibrated(float(raw[i]), mt[i] / 60, bands)) for i in range(len(mk))])
        weights = None
        if spec.get("blend"):                        # blended with another price given beside it (the stand-in): R-980
            src = spec["blend"]
            if src not in (prices or {}): raise ValueError(f"'{name}' is blended with '{src}', and no such price was given (--price \"{src}=<file>\"; R-460)")
            O, other = load_series(prices[src]), np.full(len(mk), np.nan)
            for i in range(len(mk)):
                v = (O.get(ids[mk[i]]) or {}).get(meta[i][1]); j = int(mt[i]) // STEP_S
                if v is not None and j < len(v) and v[j] is not None: other[i] = v[j]
            cal, weights = _blend(cal, other, mk, [m[1] for m in meta], mt, np.where(play, mw, -1), fold)
            print(f"blended: {name}: the weight of {src} by group left out {weights}; {int(np.isfinite(other).sum()):,} of {len(mk):,} readings hold it")
        ms = collections.defaultdict(lambda: collections.defaultdict(dict))
        for i in range(len(mk)): ms[ids[mk[i]]][meta[i][1]][int(mt[i])] = round(float(cal[i]), 2)
        path = os.path.join(out, name.replace(" ", "_").replace(":", "") + ".json.gz")
        with gzip.open(path, "wt") as fh:
            json.dump({"about": f"The win model's candidate '{name}' (model.py candidates): its held-out chance of winning (%, calibrated by minute from its own held-out "
                       "chances), each team, every 5 s from 0:00.", "step": STEP_S, "variant": spec, "inputs": cols, "pairs": pairs, "trained": len(ids), **({"blend": {"with": spec["blend"], "weights": weights}} if weights else {}),
                       "matches": {r: {tm: [S[t] for t in sorted(S)] for tm, S in d.items()} for r, d in ms.items()}}, fh, separators=(",", ":"))
        series[("the win model, " if name != "as it is" else "the win model ") + name] = path
        print(f"written: {path}")
    if series: return checks(series, tables, ids=ids)


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "standin-series": standin_series(args[1], args[2])
    elif args and args[0] == "checks":
        opt = lambda k: args[args.index(k) + 1] if k in args else None
        ser = dict(a.split("=", 1) for i, a in enumerate(args) if i and args[i - 1] == "--price")
        if not ser: sys.exit('model.py checks --price "<name>=<series file>" [--price ...] [--tables <folder>] [--exact] [--json <out>]')
        checks(ser, opt("--tables"), "--exact" in args, opt("--json"))
    elif args and args[0] == "candidates":
        opt = lambda k: args[args.index(k) + 1] if k in args else None
        candidates(args[1], opt("--tables"), (opt("--only") or "").split(",") if opt("--only") else None, opt("--first"),
                   dict(a.split("=", 1) for i, a in enumerate(args) if i and args[i - 1] == "--price"))
    elif args and args[0] == "explain":
        rid, clock = args[1], args[2]
        t = int(clock.split(":")[0]) * 60 + int(clock.split(":")[1]); t -= t % 5
        wp = WPModel.fit_on([m for b in batches() for m in b["matches"] if m != rid])
        for r in match_table(rid):
            if r["t"] == t:
                p, parts = wp.explain(r)
                print(f"{r['team']}: {p}% |", ", ".join(f"{n} {v:+}" for n, v in parts[:10]))
    else:
        ids = [m for b in batches() for m in b["matches"]]
        model, wp, df, held, X, y = fit_and_save(ids, len(batches()) - 1)
        print(json.dumps(model["validation"], indent=1)[:2000])
        print([(t["term"], t["importance"]) for t in model["terms"][:12]])
