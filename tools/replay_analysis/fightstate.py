"""Fight state: who is winning the fight right now, as a forward-looking number (Denning D4: staying near the enemy's
boost depends on whether the own team is losing the fight).

Expected deaths per team in the next 10 s = the sum of every live player's death risk from the deaths node
(nodes.py), always from a death model that never saw the match (6 groups of matches; each match is predicted by the
model fitted on the other groups). It is measured every 5 s.

Used as: the win model's variable fight_state (enemy minus own expected deaths).
A match not among the trained ones is predicted by the model fitted on all of them.

Each fight's own (round 10, item 7; ENGINE_NOTES 53): the whole-team figure sums every player, so a team whose split
stands in the enemy's pit reads as losing its main fight. Beside it, and with the same predictions: each player's own
risk (`<rid>.players.json`, written with the team sums), and for every fight the engine names every 5 s (the groups of
`Moments.fights`, the main fight and each split fight) the other side's expected deaths less its own over that fight's
players only (`<rid>.fights.json`). The old figure is not changed and nothing reads the new ones (R-496). No cut for
"losing" is drawn.

Usage:  python3 fightstate.py build            predictions for every trained match (and the newest replays)
        python3 fightstate.py fights [--jobs N]  each fight's own state for every match with predictions (after build)
        python3 fightstate.py <report id>      the fight state every 30 s
        python3 fightstate.py <report id> fights   each fight's own state every 30 s, beside the whole team's
In code: build(ids); expected(rid, t) -> {tag: expected deaths} or None; diff(rid, t, tag) -> enemy minus own;
         players(rid, t) -> {tag: {role: risk}} or None; fight_states(rid, M=None) -> the stored fights record;
         fight_diff(rid, t, tag, ids, m) -> enemy minus own over the players ids only."""
import json, os, sys, warnings
import numpy as np
warnings.filterwarnings("ignore")
if __import__("os").environ.get("GVG_SHOW_WARNINGS"):          # shown for a check run (the 3.14 trial): deprecations and future changes
    warnings.filterwarnings("default", category=DeprecationWarning); warnings.filterwarnings("default", category=FutureWarning)

FOLDS = 6


def _dir(ids=None):
    """Predictions depend on the training set: one folder per set of trained matches and death-model code (cache.py)."""
    import cache, model as M
    ids = ids if ids is not None else [m for b in M.batches() for m in b["matches"]]
    return os.path.join(cache.ROOT, "fightstate", cache.fit_key("node"), cache.ids_key(ids))


def version(rid):
    """A short key for the fight-state predictions a match table reads (changes when they change)."""
    import hashlib
    p = os.path.join(_dir(), rid + ".json")
    return hashlib.sha1(open(p, "rb").read()).hexdigest()[:10] if os.path.exists(p) else "none"


def _predict(e, rows, feats):
    import pandas as pd
    X = pd.DataFrame([{k: r.get(k) for k in feats} for r in rows]).astype(float)
    return e.predict_proba(X)[:, 1]


def _save(rid, rows, p):
    out = {}
    for r, q in zip(rows, p):
        out.setdefault(str(r["t"]), {}).setdefault(r["team"], 0.0)
        out[str(r["t"])][r["team"]] += float(q)
    json.dump({t: {k: round(v, 3) for k, v in d.items()} for t, d in out.items()}, open(os.path.join(_dir(), rid + ".json"), "w"))
    _save_players(rid, rows, p)


def _save_players(rid, rows, p):
    """Each player's own risk beside the team sums (round 10, item 7): {"roles": {tag: [role, ...]}, "t": {t: {tag: [risk or
    null, in the order of roles]}}}, rounded to 4 places (the team sums are rounded after summing, so they are not rebuilt
    from these). A player is his role name within his team (unique in a match, `Match._role_names`); a second row of
    the same player at the same second stops the build (R-460)."""
    roles, val = {}, {}
    for r, q in zip(rows, p):
        roles.setdefault(r["team"], set()).add(r["role"])
        d = val.setdefault(str(r["t"]), {}).setdefault(r["team"], {})
        if r["role"] in d: raise RuntimeError(f"fightstate: two rows of {r['team']} {r['role']} at {r['t']} in {rid} (R-460)")
        d[r["role"]] = round(float(q), 4)
    roles = {k: sorted(v) for k, v in roles.items()}
    json.dump({"roles": roles, "t": {t: {k: [d.get(x) for x in roles[k]] for k, d in e.items()} for t, e in val.items()}},
              open(os.path.join(_dir(), rid + ".players.json"), "w"), separators=(",", ":"))


def _fit_job(job):
    """One death model for the predictions (top level so it can run in another process, parallel.py)."""
    import nodes as N
    X, y, w, n = job
    return N._ebm(n).fit(X, y, sample_weight=w)


def build(ids, extra=()):
    """Out-of-match predictions for ids (by groups) and for extra (from a model on all ids). Only the groups with a
    match still to predict are fitted (the learning report calls this again with the newest replays as extra, after
    cache.py warm has built the trained ones). One group at a time, its table and model let go before the next: six
    tables of most of the trained matches held at once ran a 16 GB machine out of memory at 1,111 matches (the third
    Train batch, 46644371210). Same models, same predictions."""
    ids = list(ids)
    for k in range(FOLDS): build_group(ids, k)
    build_extra(ids, extra)


def build_group(ids, k):
    """One group's predictions only (the speed-up: each group on its own machine). Same fit as build()."""
    import nodes as N
    ids = list(ids); os.makedirs(_dir(), exist_ok=True)
    g = ids[k::FOLDS]
    if not g or all(os.path.exists(os.path.join(_dir(), r + ".json")) for r in g): return g
    df, X, y, gg, w = N._frame("deaths", [x for x in ids if x not in g])
    e = _fit_job((X, y, w, gg.nunique())); c = list(X.columns); del df, X, y, gg, w
    for rid in g: rows = N.node_rows("deaths_all", rid, keep=False); _save(rid, rows, _predict(e, rows, c))
    return g


def build_extra(ids, extra):
    """The stored replays outside the training set, from a model on every trained match (the speed-up's last job)."""
    import nodes as N
    ids = list(ids); os.makedirs(_dir(), exist_ok=True)
    extra = [r for r in extra if not os.path.exists(os.path.join(_dir(), r + ".json"))]
    if not extra: return
    df, X, y, gg, w = N._frame("deaths", ids)
    e = _fit_job((X, y, w, gg.nunique())); c = list(X.columns); del df, X, y, gg, w
    for rid in extra: rows = N.node_rows("deaths_all", rid, keep=False); _save(rid, rows, _predict(e, rows, c))


_C = {}
def expected(rid, t):
    if rid not in _C:
        p = os.path.join(_dir(), rid + ".json")
        _C[rid] = json.load(open(p)) if os.path.exists(p) else None
    d = _C[rid]
    if not d: return None
    return d.get(str(int(t) // 5 * 5)) or d.get(str(int(t) // 5 * 5 - 5))


def diff(rid, t, tag):
    """Enemy minus own expected deaths in the next 10 s (+ = the enemy is losing the fight), or None."""
    e = expected(rid, t)
    if not e: return None
    return round(sum(v for k, v in e.items() if k != tag) - e.get(tag, 0.0), 3)


# ---- each fight's own state (round 10, item 7)
_P = {}
def players(rid, t):
    """{tag: {role: risk of dying in the next 10 s}} at the 5 s reading at or before t (as `expected`), or None when the
    match has no per-player predictions."""
    if rid not in _P:
        p = os.path.join(_dir(), rid + ".players.json")
        _P[rid] = json.load(open(p)) if os.path.exists(p) else None
    d = _P[rid]
    if not d: return None
    e = d["t"].get(str(int(t) // 5 * 5)) or d["t"].get(str(int(t) // 5 * 5 - 5))
    if not e: return None
    return {k: {r: q for r, q in zip(d["roles"][k], v) if q is not None} for k, v in e.items()}


def fight_diff(rid, t, tag, ids, m):
    """Enemy minus own expected deaths in the next 10 s over the players ids only (agent ids of match m), for team tag;
    (value, players of ids with no prediction at t) or None when the match has no per-player predictions. A fight's
    player with no prediction (not alive on the deaths rows' reading of that second) adds nothing and is named."""
    e = players(rid, t)
    if e is None: return None
    v, miss = 0.0, []
    for a in ids:
        k, r = m.tag[m.team(a)], m.roles[a]
        q = e.get(k, {}).get(r)
        if q is None: miss.append(f"{k} {r}"); continue
        v += -q if k == tag else q
    return round(v, 3), sorted(miss)


def _fights_of(rid, M):
    """Every fight the engine names every 5 s (`Moments.fights`, the same readings as the predictions), each with its
    players, its place and each team's state over its own players; and, for each team, which fight is its main fight:
    the group holding most of its living main team (`Moments.main_team`), none while it has none alive."""
    m, st = M.m, M.st
    if len({(m.team(a), m.roles[a]) for a in m.PL}) != len(m.PL):
        raise RuntimeError(f"fightstate: two players of one team share a role name in {rid}; per-player risk cannot be told apart (R-460)")
    out, nmiss = {}, 0
    if not os.path.exists(os.path.join(_dir(), rid + ".players.json")): raise RuntimeError(f"fightstate: no per-player predictions for {rid}: run build first (R-460)")
    for t in range(5, int(M.T) + 1, 5):
        if players(rid, t) is None: continue
        gs = M.fights(t)
        main = {}
        for tm in st.teams:
            mt = {a for a in (M.main_team(tm, t) or ()) if M.AL[a][t]}
            g = max(range(len(gs)), key=lambda i: (len(gs[i]["ids"][tm] & mt), gs[i]["n"][1] + gs[i]["n"][2]), default=None) if mt else None
            if g is not None and gs[g]["ids"][tm] & mt: main.setdefault(g, []).append(m.tag[tm])
        row = []
        for i, g in enumerate(gs):
            ids = set(g["ids"][1]) | set(g["ids"][2])
            v = {}
            for tm in st.teams:
                if not g["ids"][tm]: continue
                v[m.tag[tm]], miss = fight_diff(rid, t, m.tag[tm], ids, m)
            nmiss += len(miss)
            row.append({"n": {m.tag[tm]: g["n"][tm] for tm in st.teams}, "who": {m.tag[tm]: g["who"][tm] for tm in st.teams},
                        "place": g["place"], "main": sorted(main.get(i, [])), "state": v, **({"unread": miss} if miss else {})})
        out[str(t)] = row
    return {"every": 5, "rule": "each fight's own players (Moments.fights): the other side's expected deaths less its own in the next 10 s; "
            "main = the fight holding most of that team's living main team", "unread": nmiss, "t": out}


def fight_states(rid, M=None):
    """The stored fights record of a match (`<rid>.fights.json` beside the predictions), built on first asking (M, the
    match's Moments, is made when not given). Raises when the match has no per-player predictions (R-460)."""
    p = os.path.join(_dir(), rid + ".fights.json")
    if os.path.exists(p): return json.load(open(p, encoding="utf-8"))
    if M is None:
        from replaylib import Match
        from state import GameState
        from scoreboard import Scoreboard
        import moments
        st = GameState(Match.from_branch(rid)); M = moments.Moments(st, Scoreboard(st))
    v = _fights_of(rid, M)
    tmp = p + f".{os.getpid()}.tmp"
    json.dump(v, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":")); os.replace(tmp, p)
    return v


def _fights_job(rid):
    try: fight_states(rid); return rid, None
    except Exception as e: return rid, f"{type(e).__name__}: {e}"


def build_fights(ids, jobs=2):
    """The fights record for every match of ids with per-player predictions (after build); returns {rid: error}."""
    import common
    todo = [r for r in ids if os.path.exists(os.path.join(_dir(), r + ".players.json"))
            and not os.path.exists(os.path.join(_dir(), r + ".fights.json"))]
    if jobs <= 1: res = [_fights_job(r) for r in todo]
    else:
        with common.pool(jobs) as pool: res = pool.map(_fights_job, todo)
    return {r: e for r, e in res if e}


if __name__ == "__main__":
    a = sys.argv[1:]
    import model as M
    if a and a[0] == "build":
        ids = [m for b in M.batches() for m in b["matches"]]
        import subprocess
        from common import REPO
        allr = __import__("common").replay_ids()
        build(ids, [x for x in allr if x not in ids])
        print("fight state built for", len(allr), "matches")
    elif a and a[0] == "fights":
        allr = __import__("common").replay_ids()
        err = build_fights(allr, int(a[a.index("--jobs") + 1]) if "--jobs" in a else 2)
        print("each fight's own state built;", len(err), "failed", list(err.items())[:5])
        if err: sys.exit(1)
    elif a and a[1:2] == ["fights"]:
        rid = a[0]; F = fight_states(rid)
        for t in range(0, 1800, 30):
            e, row = expected(rid, t), F["t"].get(str(t))
            if not e or row is None: continue
            print(f"{t // 60}:{t % 60:02d} whole {e}")
            for g in row:
                n = "v".join(str(x) for x in g["n"].values())
                print(f"    {n} at {g['place']}{' (main fight of ' + ', '.join(g['main']) + ')' if g['main'] else ''}: {g['state']}")
    elif a:
        rid = a[0]
        for t in range(0, 1800, 30):
            e = expected(rid, t)
            if e: print(f"{t // 60}:{t % 60:02d}", e)
