"""The deaths model: one glass box (Explainable Boosting Machine) that says each player's chance of dying in the next
HORIZON seconds, tested on matches it never saw. Time order is enforced: every feature is measured at or before the
moment, the label after it. The win model reads it through fightstate.py ("who is winning the fight now": enemy minus
own expected deaths). The other node models (kill conversion, the flag answer, Lord damage, and the learned nodes) were
retired with the old decision kinds (R-894); their questions are answered by execution.py and the families of cases.py.

- deaths: one row per alive player every SAMPLE s; label = the player dies within HORIZON s. Features: the player's
  state (health, health ceiling, damage taken, attackers, knockdowns, Daze, Deep Wound, cripple, interrupts, prots and
  blocks up, conditions it took on itself), its support (healers in range, healers dead, allies and enemies near, local
  numbers, distance from its group and pit), the situation (res timer, flag lead, minute, strength gap) and the
  matchup (enemy threats against own answers). Rows with no damage taken in 10 s are kept at 1 in NEG_KEEP and weighted.
- deaths_all: every alive player every 5 s, no sampling: the rows fightstate.py predicts on.

Usage:  python3 nodes.py fit                            fit on the trained batches, write data/model/nodes/deaths.json,
                                                        print validation and what it leans on
        python3 nodes.py explain <report id> <m:ss> <team role>   why that player's death risk was what it was
In code: node_rows(node, rid), fit_node(node, ids) -> (summary, model)."""
import bisect, collections, json, os, random, sys, warnings
import numpy as np
warnings.filterwarnings("ignore")
if __import__("os").environ.get("GVG_SHOW_WARNINGS"):          # shown for a check run (the 3.14 trial): deprecations and future changes
    warnings.filterwarnings("default", category=DeprecationWarning); warnings.filterwarnings("default", category=FutureWarning)
from common import REPO, CAST_R, PROT_SKILLS, BLOCKS, IN_AREA
import common
import model as M
from buildfeat import matchup

NODE_DIR = os.path.join(REPO, "data", "model", "nodes")
SAMPLE, HORIZON, NEG_KEEP = 3, 10, 4
MATCHUP_KEYS = ["enemy_knockdowns_v_own_aura_of_stability", "enemy_interrupts", "enemy_energy_denial", "enemy_snares",
                "enemy_blind", "enemy_strips", "own_condition_removal", "own_prots"]


class Timeline:
    """Per-player event lists by second, built once per match, so features are quick to read at any second."""
    def __init__(self, st, sb):
        m = st.m
        self.st, self.sb, self.m = st, sb, m
        self.dmg_in = collections.defaultdict(list)       # victim -> [(t, dmg, attacker)]
        self.dmg_out = collections.defaultdict(list)
        for r in m.o["ev"]:
            if r[1] == "dm" and (r[5] or 0) > 0 and r[3] in m.PL and r[2] in m.PL and m.team(r[2]) != m.team(r[3]):
                self.dmg_in[r[3]].append((r[0] / 10, r[5], r[2])); self.dmg_out[r[2]].append((r[0] / 10, r[5], r[3]))
        self.kd = collections.defaultdict(list); self.ir = collections.defaultdict(list)
        for k in m.o.get("knockdowns", []): self.kd[k[2]].append(k[0] / 10)
        for i in m.o.get("interrupts", []): self.ir[i[3]].append(i[0] / 10)
        self.cond = collections.defaultdict(list)          # target -> [(start, end, name, source team)]
        self.ench = collections.defaultdict(list)          # target -> [(start, end, skill name)]
        self.hex = collections.defaultdict(list)           # target -> [(start, end, skill name)]
        for e in m.o.get("effects", []):
            if e[0] is None: continue
            s0, s1 = e[0] / 10, (e[1] or 10 ** 9) / 10
            if e[2] == "c" and e[7]: self.cond[e[5]].append((s0, s1, e[7], m.team(e[4]) if isinstance(e[4], int) else None))
            elif e[2] == "e": self.ench[e[5]].append((s0, s1, m.sk(e[3])))
            elif e[2] == "h": self.hex[e[5]].append((s0, s1, m.sk(e[3])))
        self.healers = {tm: [a for a in st.players[tm] if _healer(m, a)] for tm in st.teams}
        self.deaths = {a: sorted(st.death_times.get(a, [])) for a in m.PL}

    def window(self, L, t, w): return [x for x in L if t - w < x[0] <= t]

    def group_of(self, a, t):
        """The player's group (players within fight range of each other) at second t, cached per team and second."""
        tm = self.m.team(a); k = (tm, int(t))
        if not hasattr(self, "_groups"): self._groups = {}
        if k not in self._groups: self._groups[k] = self.st.groups(tm, int(t)) if common.FIT_BUILD else self.m.groups(tm, int(t) * 10)
        return next((g for g in self._groups[k] if a in g), [a])

    def has_cond(self, a, t, names, own_source=None):
        tm = self.m.team(a)
        return any(s0 <= t <= s1 and n in names and (own_source is None or (src == tm) == own_source) for s0, s1, n, src in self.cond.get(a, []))

    def hexes_on(self, a, t):
        return sum(1 for s0, s1, _ in self.hex.get(a, []) if s0 <= t <= s1)

    def ench_up(self, a, t, names):
        return any(s0 <= t <= s1 and n in names for s0, s1, n in self.ench.get(a, []))

    def dies_within(self, a, t, h):
        L = self.deaths[a]; i = bisect.bisect_right(L, t)
        return i < len(L) and L[i] <= t + h


def _healer(m, a):
    from phases import healer
    return healer(m, a)


def _k_read(m, a, t, s):
    """The track's 'k' read as knocked down (phases.k_read: with `common.FIT_BUILD` on, only with a listed knockdown, C32's rule)."""
    from phases import k_read
    return k_read(m, a, t, s)


def _pressure_on(tl, a, t, heal_live):
    import pressure as PR
    if not hasattr(tl, "pr"): tl.pr = PR.record(tl.m.o["meta"]["id"])
    o = PR.on_player(tl.pr, a, t)
    hl = [PR.on_player(tl.pr, b, t) for b in heal_live]
    return {"degen_pips_now": o["degen_pips_now"], "kited_10s": o["kited_10s"], "prekited_10s": o["prekited_10s"],
            "healers_disabled_10s": round(sum(h["disabled_skill_secs_10s"] for h in hl), 1),
            "healers_castprev_now": sum(h["castprev_now"] for h in hl)}


def death_features(tl, a, t, mu, gap):
    st, sb, m = tl.st, tl.sb, tl.m
    from state import d
    tm = m.team(a); p, s = st.pos(a, t)
    base = m.A[a].get("hp") or 500
    din3 = tl.window(tl.dmg_in[a], t, 3); din10 = tl.window(tl.dmg_in[a], t, 10)
    heal_live = [b for b in tl.healers[tm] if b != a and st.alive(b, t)]
    in_range = [b for b in heal_live if d(st.pos(b, t)[0], p) <= CAST_R]
    near = lambda team, r: sum(1 for b in st.players[team] if b != a and st.alive(b, t) and d(st.pos(b, t)[0], p) <= r)
    main = st.main_group(tm, t); c = st.centroid(main, t)
    sbt = sb.at(t)[m.tag[tm]]
    return {
        "is_healer": int(a in tl.healers[tm]), "line": {"frontline": 0, "midline": 1, "backline": 2}[__import__("common").line(m, a)],
        "health_pct": s["hp"], "health_ceiling": round(sb.eff_hp(a, t) / base, 2),
        "damage_taken_3s": sum(x[1] for x in din3), "damage_taken_10s": sum(x[1] for x in din10),
        "attackers_5s": len({x[2] for x in tl.window(tl.dmg_in[a], t, 5)}),
        "knocked_down_now": int(_k_read(m, a, t, s)), "knockdowns_10s": sum(1 for x in tl.kd[a] if t - 10 < x <= t),
        "interrupted_10s": sum(1 for x in tl.ir[a] if t - 10 < x <= t),
        "dazed": int(tl.has_cond(a, t, {"dazed"})), "crippled": int(tl.has_cond(a, t, {"crippled"})),
        "deep_wound": int(tl.has_cond(a, t, {"deep_wound"})),
        "conditions_self_taken": int(tl.has_cond(a, t, {"deep_wound", "burning", "bleeding", "poison", "crippled", "blind", "weakness", "dazed"}, own_source=True)),
        "prot_up": int(tl.ench_up(a, t, PROT_SKILLS)), "block_up": int(tl.ench_up(a, t, BLOCKS)),
        "hexes_on": tl.hexes_on(a, t), "hexes_on_own_healers": sum(tl.hexes_on(b, t) for b in heal_live),
        "healers_in_range": len(in_range),
        # OG comms (comms_vars.py): a monk alone has no other monk to support it; every group needs a healer; fight the
        # player with a big death penalty; spread out against area damage
        "solo_healer": int(a in tl.healers[tm] and not in_range),
        "group_no_healer": int(len(g := tl.group_of(a, t)) >= 2 and not any(b in tl.healers[tm] for b in g)),
        "own_morale": (sbt.get("morale") or {}).get(m.roles.get(a), 0) or 0 if sbt else 0,
        "allies_in_area": near(tm, IN_AREA),
        "healers_dead": sum(1 for b in tl.healers[tm] if b != a and not st.alive(b, t)),
        "allies_near": near(tm, 1500), "enemies_near": near(3 - tm, 1500), "local_diff": near(tm, 2000) - near(3 - tm, 2000),
        "dist_from_group": round(d(p, c)) if a not in main and c else 0,
        "away_3000": int(a not in main and bool(c) and d(p, c) >= 3000),
        "dist_own_pit": round(d(p, st.geo.pit.get(tm))), "res_in": sbt and sb.at(t)["res_in"],
        # Denning (session 4u, pressure.py): kiting, degen, disables and cast prevention on the player and its healers
        **_pressure_on(tl, a, t, heal_live),
        "flag_lead": max(min(sbt["flag_lead"], 150), -150), "minute": round(t / 60, 1), "strength_gap": gap,
        **{k: mu[k] for k in MATCHUP_KEYS},
    }


DEATH_DESC = {
    "is_healer": "the player is a healer (1) or not (0)", "line": "0 frontline, 1 midline, 2 backline",
    "health_pct": "current health %", "health_ceiling": "maximum health after death penalty, as a share of normal",
    "damage_taken_3s": "damage taken in the last 3 s", "damage_taken_10s": "damage taken in the last 10 s",
    "attackers_5s": "different enemies who hit the player in the last 5 s", "knocked_down_now": "knocked down now",
    "knockdowns_10s": "knockdowns in the last 10 s", "interrupted_10s": "times interrupted in the last 10 s",
    "dazed": "Dazed now", "crippled": "Crippled now", "deep_wound": "Deep Wound now",
    "conditions_self_taken": "carrying a condition it took on itself from a teammate (Draw Conditions)",
    "prot_up": "a prot (Guardian, Spirit Bond, Life Sheath, Protective Spirit...) on the player now",
    "block_up": "a block enchantment up now", "hexes_on": "hexes on the player now",
    "hexes_on_own_healers": "hexes on its team's live healers now (hex pressure on the backline)",
    "healers_in_range": "own healers alive within cast range (other than the player)",
    "solo_healer": "the player is a healer with no other own healer within cast range (OG comms: a solo monk is vulnerable)",
    "group_no_healer": "the player's group (2+) has no healer (OG comms: keep a healer with every group)",
    "own_morale": "the player's own morale: negative = death penalty, positive = boost (OG comms: fight the player with 30 DP)",
    "allies_in_area": "allies within 322 (the area of most area spells; OG comms: spread out)",
    "healers_dead": "own healers dead", "allies_near": "allies within 1,500", "enemies_near": "enemies within 1,500",
    "local_diff": "allies minus enemies within 2,000", "dist_from_group": "distance from its main group (0 if in it)",
    "away_3000": "3,000+ from its main group (Denning: clearer than 2,500 for a split or a collapse)",
    "dist_own_pit": "distance from its own pit", "res_in": "seconds until the next res", "flag_lead": "own flag lead (s)",
    "degen_pips_now": "degeneration on the player now, pips (conditions and degen hexes; pressure.py)",
    "kited_10s": "seconds the player kited enemy melee in the last 10 s (chased without being hit; Denning)",
    "prekited_10s": "seconds the player kept its distance from melee heading for it in the last 10 s (pre-kiting; Denning)",
    "healers_disabled_10s": "skill-seconds disabled on its live healers in the last 10 s (Complicate, Power Lock, Power Block, Blackout)",
    "healers_castprev_now": "its live healers under Shame, Guilt or Diversion now",
    "minute": "match minute", "strength_gap": "own minus enemy team strength",
    "enemy_knockdowns_v_own_aura_of_stability": "enemy knockdown skills minus own Auras of Stability (matchup)",
    "enemy_interrupts": "enemy interrupt skills", "enemy_energy_denial": "enemy energy-denial skills",
    "enemy_snares": "enemy snare skills", "enemy_blind": "enemy Blind skills", "enemy_strips": "enemy enchantment removal skills",
    "own_condition_removal": "own condition removal skills", "own_prots": "own prot skills",
}


def _build_rows(node, rid):
    from replaylib import Match
    from state import GameState
    from scoreboard import Scoreboard
    from strength import strength_gap
    st = GameState(Match.from_branch(rid))
    if common.FIT_BUILD:
        from features import mend_living
        mend_living(st)                         # before the scoreboard reads who is alive: a player is dead from his death record (A5)
    sb = Scoreboard(st); m = st.m
    over = None
    if node == "deaths" and common.FIT_BUILD:
        # the fifth round, F1 (R-1053, ENGINE_NOTES 47 head 9 (b)): the labels cut at the match's result (Moments.over), which leaves out the resigning
        # team's deaths and the losing team's wipe as the Lord dies or the 28 minutes end; Moments cuts st.death_times at that second
        from moments import Moments
        over = Moments(st, sb).over
    tl = Timeline(st, sb)
    rnd = random.Random(rid)
    gaps = {}
    for tm in st.teams:
        gaps[tm] = strength_gap(m.o["meta"]["id"], m.tag[tm], m.o["meta"].get("started"), m.tag[3 - tm],
                                {x["tag"]: x.get("rating") for x in m.o["meta"]["teams"]},
                                {m.tag[k]: [m.nm(a) for a in m.PL if m.team(a) == k] for k in (1, 2)})[1]
    mus = {tm: matchup(m, tm) for tm in st.teams}
    rows = []
    if node == "deaths_all":           # every alive player every 5 s, no sampling: for fightstate.py predictions
        for t in range(5, int(st.end - 1), 5):
            for a in m.PL:
                if st.alive(a, t):
                    rows.append({"match": rid, "team": m.tag[m.team(a)], "role": m.roles[a], "t": t,
                                 **death_features(tl, a, t, mus[m.team(a)], gaps[m.team(a)])})
    elif node == "deaths":
        last = st.end - 1 - HORIZON if over is None else min(st.end - 1, over) - HORIZON      # with the cut, every row's label window ends by the result
        ends = {t for a in m.PL for t in st.death_times.get(a, []) if t >= st.end - 1}
        for t in range(5, int(last), SAMPLE):
            for a in m.PL:
                if not st.alive(a, t): continue
                y = int(tl.dies_within(a, t, HORIZON))
                active = bool(tl.window(tl.dmg_in[a], t, 10))
                if not y and not active:
                    if rnd.randrange(NEG_KEEP): continue
                    w = NEG_KEEP
                else: w = 1
                rows.append({"match": rid, "team": m.tag[m.team(a)], "role": m.roles[a], "t": t, "y": y, "w": w,
                             **death_features(tl, a, t, mus[m.team(a)], gaps[m.team(a)])})
    return rows


DESC = {"deaths": DEATH_DESC}
# The one node fitted here (R-894): the deaths model, which the win model reads through fightstate.py ("who is winning the
# fight now"). Kill conversion, the flag answer and Lord damage were retired with the old decision kinds: the execution
# reading (execution.py), the flag family (cases.py) and the Lord push rows answer those questions now.
FITTED = ["deaths"]


def _model(node, n_matches):
    return _ebm(n_matches)


_ROWS = {}
def node_rows(node, rid, keep=True):
    """A node's rows for one match (shared cache, cache.py: keyed by the engine code they are built from). keep=False
    reads them without holding them in this process: a caller going through every match (the frame of a fit, the
    fight-state predictions) would otherwise hold every match's rows as dicts, about 6 MB a match."""
    import cache
    key = (node, rid)
    if key in _ROWS: return _ROWS[key]
    rows = cache.prepared("rows", rid, lambda: _build_rows(node, rid), sub=node)
    if keep: _ROWS[key] = rows
    return rows


def heldout_node(node, ids, rid):
    """(model, features) for a node fitted on ids without rid, fitted once per training set (cache.py)."""
    import cache
    def fit(train):
        df, X, y, g, w = _frame(node, train)
        return (_model(node, g.nunique()).fit(X, y, sample_weight=w), list(X.columns))
    return cache.heldout("node", rid, list(ids), fit, sub=node)


MATCH_FIXED = {"deaths": set(MATCHUP_KEYS) | {"strength_gap"}}
STAGE_FIXED = 60     # matches before variables fixed for a whole match (matchup counts) are used (they fingerprint matches)


def features_for(node, n_matches):
    keep_fixed = {"strength_gap"} if n_matches < STAGE_FIXED else MATCH_FIXED[node]
    return [k for k in DESC[node] if k not in MATCH_FIXED[node] or k in keep_fixed]


def _frame(node, ids):
    import pandas as pd
    from integrity import usable
    ids = usable(list(ids))
    # one match at a time, and only what a fit reads (the match, the result, the weight, the variables as numbers): the
    # same rows in the same order with the same values as one table of every row, without holding every row as a dict
    parts = []
    for rid in ids:
        rows = node_rows(node, rid, keep=False)
        if not rows: continue
        d = pd.DataFrame(rows); fc = [c for c in DESC[node] if c in d.columns]
        d = d[["match", "y", "w"] + fc].copy(); d[fc] = d[fc].astype(float)
        parts.append(d)
    df = pd.concat(parts, ignore_index=True); del parts
    feats = features_for(node, df["match"].nunique())
    return df, df[feats].astype(float), df["y"].astype(int), df["match"], df["w"].astype(float)


def _ebm(n_matches):
    from interpret.glassbox import ExplainableBoostingClassifier as EBM
    return EBM(max_bins=16, outer_bags=4, min_samples_leaf=20, max_rounds=500, interactions=6 if n_matches >= 25 else 0, random_state=7)


def _wmetrics(p, y, w):
    p = np.clip(p, 0.002, 0.998)
    ll = float(np.sum(w * -(y * np.log(p) + (1 - y) * np.log(1 - p))) / np.sum(w))
    # ranking quality: how often a row that led to the result scores above one that didn't (AUC)
    from sklearn.metrics import roc_auc_score
    return {"log_loss": round(ll, 4), "auc": round(float(roc_auc_score(y, p, sample_weight=w)), 3), "rate": round(float(np.average(y, weights=w)), 4)}


def _node_job(job):
    """One fit for a node: a held-out fold (predictions for the matches left out, and the simple baseline's) or the
    final fit on everything (job kind "full"). Top level so it can run in another process (parallel.py)."""
    kind, n_matches, Xtr, ytr, wtr, Xte, base_cols = job
    e = _ebm(n_matches).fit(Xtr, ytr, sample_weight=wtr)
    if kind == "full": return e
    from sklearn.linear_model import LogisticRegression
    b = LogisticRegression(max_iter=1000).fit(Xtr[base_cols].fillna(0), ytr, sample_weight=wtr)
    return {"glass": e.predict_proba(Xte)[:, 1], "base": b.predict_proba(Xte[base_cols].fillna(0))[:, 1]}


BASE_COLS = {"deaths": ["health_pct", "damage_taken_3s"]}


def _jobs(node, X, y, g, w):
    from sklearn.model_selection import GroupKFold
    folds = list(GroupKFold(n_splits=min(6, g.nunique())).split(X, y, g))
    bc = BASE_COLS[node]
    def make(i):          # job i, made when a worker is about to take it (parallel.run_lazy): each fold is most of the data
        if i == len(folds): return ("full", g.nunique(), X, y, w, None, bc)
        tr, te = folds[i]
        return ("fold", g.iloc[tr].nunique(), X.iloc[tr], y.iloc[tr], w.iloc[tr], X.iloc[te], bc)
    return folds, make, len(folds) + 1


def validate(node, df, X, y, g, w, done):
    folds, res, _ = done
    preds = {n: np.zeros(len(y)) for n in ("simple baseline", "glass box")}
    for (tr, te), r in zip(folds, res):
        preds["simple baseline"][te] = r["base"]; preds["glass box"][te] = r["glass"]
    out = {n: _wmetrics(p, y.values, w.values) for n, p in preds.items()}
    out["baseline uses"] = BASE_COLS[node]
    out["verdict"] = "adds to the simple baseline" if out["glass box"]["log_loss"] < out["simple baseline"]["log_loss"] - 0.0005 else "no better than the simple baseline yet"
    return out, preds["glass box"]


def fit_nodes(nodes, ids):
    """Fit and validate the nodes asked for (each node's held-out folds and its final fit pooled on every core,
    parallel.py). Returns {node: (summary, model, df, held-out predictions)}."""
    import parallel
    out = {}
    for node in nodes:
        df, X, y, g, w = _frame(node, ids)
        folds, make, n = _jobs(node, X, y, g, w)
        res = parallel.run_lazy(_node_job, make, n)
        val, held = validate(node, df, X, y, g, w, (folds, res[:-1], res[-1])); e = res[-1]
        terms = M.readable(e, list(X.columns), X)
        for t in terms:
            if "curve" in t: t["description"] = DESC[node].get(t.get("base_term", t["term"]), t["description"])
        summary = {"node": node, "matches": int(g.nunique()), "rows": int(len(y)), "events": int(y.sum()), "validation": val,
                   "note": ("points = change in the chance of the result for an otherwise even (50%) case; read the direction and size, "
                            "not the absolute level"), "terms": terms}
        os.makedirs(NODE_DIR, exist_ok=True)
        json.dump(summary, open(os.path.join(NODE_DIR, f"{node}.json"), "w"), indent=1)
        out[node] = (summary, e, df, held)
    return out


def fit_node(node, ids):
    return fit_nodes([node], ids)[node]


def explain_row(e, row, feats):
    import pandas as pd
    x = pd.DataFrame([{k: row.get(k) for k in feats}]).astype(float)
    contrib = e.eval_terms(x)[0]
    total = float(np.ravel(e.intercept_)[0]) + float(contrib.sum())
    parts = sorted([(e.term_names_[i], M._points(c)) for i, c in enumerate(contrib) if abs(M._points(c)) >= 1], key=lambda kv: -abs(kv[1]))
    return round(M.sig(total) * 100, 1), parts


if __name__ == "__main__":
    a = sys.argv[1:]
    ids = [m for b in M.batches() for m in b["matches"]]
    if a and a[0] == "fit":
        for node in (a[1:] or FITTED):
            s, e, df, held = fit_node(node, ids)
            print(f"== {node}: {s['matches']} matches, {s['rows']} rows, {s['events']} events")
            print(json.dumps(s["validation"]))
            print([(t["term"], t["importance"]) for t in s["terms"][:12]])
    elif a and a[0] == "explain":
        rid, clock, who = a[1], a[2], " ".join(a[3:])
        t = int(clock.split(":")[0]) * 60 + int(clock.split(":")[1])
        others = [x for x in ids if x != rid]
        df, X, y, g, w = _frame("deaths", others)
        e = _ebm(g.nunique()).fit(X, y, sample_weight=w)
        rows = [r for r in node_rows("deaths", rid) if f"{r['team']} {r['role']}" == who]
        for r in sorted(rows, key=lambda r: abs(r["t"] - t))[:1] + [r for r in rows if t - 12 <= r["t"] <= t and r["t"] != sorted(rows, key=lambda r: abs(r["t"] - t))[0]["t"]]:
            p, parts = explain_row(e, r, list(X.columns))
            print(f"{r['t'] // 60}:{r['t'] % 60:02d} risk {p}% | " + ", ".join(f"{k} {v:+}" for k, v in parts[:8]))
