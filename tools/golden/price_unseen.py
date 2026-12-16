"""The games the price has not seen, priced (R-1059: December read once as unseen games, direction only). For the next fit of the win model, after its choice
is frozen and before the Train batch takes the fetched games in: read before that, the only unseen games there are would be spent on the choosing.

  python3 tools/golden/price_unseen.py list
      The games it would price and those it leaves out, with why. Reads no result, fits nothing.
  python3 tools/golden/price_unseen.py price <out.json.gz> --fit [--json <out.json>]
      Fits the win model of record (model.RECORD, as the branch holds it) on every counted game, prices the unseen ones every 5 s and writes the price in the
      form of every other (model.load_series; `price_faults.py read` and `model.checks` read it). Then the test: the log loss on the unseen games beside
      the same on the counted ones, each of those priced by a fit that never saw it, by month and by hall, halls the fit never saw apart. `--fit` is asked for because this
      is a fit: the deaths model, the ten held-out fits its calibration needs, and one on all games. On GitHub only, over prepared data (the shards and
      tables of the "Price candidates" workflow), at the word the fit waits for (R-1052).

What it never does: it writes nothing to data/model (the calibration goes to a folder of its own, and the run stops if any file there has changed), so
counted.json stays as it is: a game read here is still taken in by no batch and read by no other run (R-901). No fit is trained on an unseen game.
An unseen game's fight state comes from a deaths model on all counted games (fightstate.build_extra), as a new game's does.
Left out: games in counted.json, those before the counting line, with a henchman (R-477) or a clock not to be trusted (R-989), and those with no record in
data/matches (no bar order, build or line-up without it): fetch the match results first.

Lives outside tools/replay_analysis/: a file there is part of the measurement cache's key."""
import collections, glob, gzip, hashlib, json, os, sys, tempfile

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(REPO, "tools", "replay_analysis"))
NAME = "the fit on every counted game"


def unseen():
    """(the unseen games to price, {why: [games left out]})."""
    import common
    I, taken, hench = common.replay_index(all_dates=True), common.taken_in(), common.henchman_games()
    known = {r["id"] for f in glob.glob(os.path.join(REPO, "data", "matches", "2*.json")) for r in json.load(open(f, encoding="utf-8"))}
    out, left = [], collections.defaultdict(list)
    for r in sorted(I):
        if r in taken or str(I[r].get("date", ""))[:10] < common.TRAIN_FROM: continue
        why = "a henchman in it" if r in hench else "a clock not to be trusted" if r in common.clock_games() else "no record in data/matches" if r not in known else None
        if why: left[why].append(r)
        else: out.append(r)
    return out, dict(left)


def _state():
    """Every file of data/model, hashed: what this run must leave as it found it."""
    return {os.path.relpath(p, REPO): hashlib.sha1(open(p, "rb").read()).hexdigest() for p in glob.glob(os.path.join(REPO, "data", "model", "**", "*"), recursive=True) if os.path.isfile(p)}


def _where(ids):
    import common
    I = common.replay_index(all_dates=True)
    return {r: (I[r].get("map") or "hall not given", common.period(r)) for r in ids}


def list_games():
    import common
    ids, left = unseen(); w = _where(ids); seen = {m for m, _ in _where(common.replay_ids()).values()}
    print(f"{len(ids)} unseen games would be priced.")
    for h, n in collections.Counter(m for m, _ in w.values()).most_common(): print(f"  {h}: {n}" + ("" if h in seen else " (no counted game is on it)"))
    print("  by month: " + ", ".join(f"{k} {n}" for k, n in sorted(collections.Counter(p for _, p in w.values()).items())))
    for k, v in left.items(): print(f"left out, {k}: {len(v)} ({', '.join(x[:8] for x in v)})")
    return ids


def _losses(tabs, price):
    """{game: (log loss, readings)} every 15 s before the result, both teams, the price mirrored, as `model.review_heldout` counts it."""
    import numpy as np, model
    out = {}
    for r, teams in tabs.items():
        (a, x), (b, y) = teams; n = len(x["t"])
        p = [np.array([np.nan if v is None else v for v in price[r][k]][:n], float) for k in (a, b)]
        if min(map(len, p)) < n: raise ValueError(f"{r}: the price holds fewer readings than the game (R-460)")
        ok = x["t"] % model.TRAIN_STEP == 0
        L = [-(z["won"] * np.log(q) + (1 - z["won"]) * np.log(1 - q))[ok] for z, q in zip((x, y), (np.clip(m / 100, 0.02, 0.98) for m in model.mirrored(*p)))]
        if not np.isfinite(L).all(): raise ValueError(f"{r}: a reading with no price (R-460)")
        out[r] = (float(np.concatenate(L).sum()), int(2 * ok.sum()))
    return out


def _mean(L, ids):
    """The mean log loss over these games with a 90% range from drawing games again."""
    import numpy as np
    ids = [r for r in ids if r in L and L[r][1]]
    if not ids: return None
    s, n = (np.array([L[r][k] for r in ids], float) for k in (0, 1)); pick = np.random.default_rng(7).integers(0, len(ids), (1000, len(ids)))
    d = s[pick].sum(1) / n[pick].sum(1)
    return {"games": len(ids), "log_loss": float(s.sum() / n.sum()), "lo": float(np.percentile(d, 5)), "hi": float(np.percentile(d, 95))}


def price(out, ids=None, out_json=None):
    import cache, common, fightstate, model
    import numpy as np, pandas as pd
    from integrity import usable
    before = _state(); left = {}
    if ids is None: ids, left = unseen()
    train = usable([m for b in model.batches() for m in b["matches"]])
    if set(ids) & set(train): raise SystemExit("price_unseen: a game to be priced as unseen is in the fit's own games (R-460)")
    ok = set(usable(ids)); left["the engine's integrity check"] = [r for r in ids if r not in ok]; ids = [r for r in ids if r in ok]
    if not ids: raise SystemExit("price_unseen: no unseen game to price (R-460)")
    allt = [m for b in model.batches() for m in b["matches"]]                       # the list every stored prediction and fit is keyed by (cache._ids)
    fightstate.build(allt, ids)
    with tempfile.TemporaryDirectory() as tmp:
        model.CALIB, model._CAL = os.path.join(tmp, "calibration.json"), None        # this fit's own calibration, never the one in data/model
        model.calibrate(allt)                                                       # from the ten held-out fits: no game is in the fit that priced it
        wp = cache.full("wp", allt, model.WPModel.fit_on)
        cal = lambda mins, raw: [round(float(model.calibrated(float(p), float(q))), 2) for q, p in zip(mins, raw)]
        P = {}
        for r in ids:
            tab = model.match_table(r, keep=False)
            if all(x["fight_state"] is None for x in tab): raise ValueError(f"{r}: no fight state (R-460)")
            raw = 100 * model._predict(wp.ebm, wp.use, pd.DataFrame(tab)[list(dict.fromkeys(wp.use + ["strength_gap"]))].astype(float))
            by = collections.defaultdict(list)
            for x, p in zip(tab, raw): by[x["team"]].append((x["t"], p))
            P[r] = {k: cal([t / 60 for t, _ in sorted(v)], [p for _, p in sorted(v)]) for k, v in by.items()}
        H = {r: {k: cal(s[1], s[2]) for k, s in ser.items()} for r, ser in model.raw_series(train).items()}
    if _state() != before: raise SystemExit("price_unseen: a file of data/model changed in this run; nothing may be written there (R-901)")
    with gzip.open(out, "wt") as fh:
        json.dump({"about": "The chance of winning (%, calibrated by minute) on games no fit has seen, from the win model of record fitted on every counted game: "
                   "tools/golden/price_unseen.py. Direction only (R-1059).", "step": model.STEP_S, "trained": len(train), "matches": P}, fh, separators=(",", ":"))
    (Tu, no_u), (Tt, no_t) = model.review_tables(ids), model.review_tables(train)
    U, K = _losses(Tu, P), _losses(Tt, H); w = _where(list(U) + list(K)); seen = {w[r][0] for r in K}
    groups = [("all", lambda r: True), ("on halls the fit has seen", lambda r: w[r][0] in seen), ("on halls it never saw", lambda r: w[r][0] not in seen)]
    groups += [(f"month {p}", lambda r, p=p: w[r][1] == p) for p in sorted({v[1] for v in w.values() if v[1]})] + [(h, lambda r, h=h: w[r][0] == h) for h in sorted({w[r][0] for r in U})]
    res = {"unseen_games": len(ids), "trained": len(train), "left_out": {k: v for k, v in left.items() if v}, "no_result": [dict(no_u), dict(no_t)],
           "groups": {g: {"unseen": _mean(U, [r for r in U if f(r)]), "counted, held out": _mean(K, [r for r in K if f(r)])} for g, f in groups}}
    print(f"{NAME}: {len(ids)} unseen games priced, {len(train):,} counted ones; log loss every {model.TRAIN_STEP} s before the result (lower is better; 90% range from drawing games again). Direction only (R-1059): under 30 games says little.")
    print("| Games | Unseen | Counted, each held out |\n|---|---|---|")
    c = lambda x: "none" if x is None else f"{x['log_loss']:.4f} ({x['lo']:.4f} to {x['hi']:.4f}); {x['games']} games"
    for g, v in res["groups"].items(): print(f"| {g} | {c(v['unseen'])} | {c(v['counted, held out'])} |")
    for k, v in res["left_out"].items(): print(f"left out, {k}: {len(v)}")
    if out_json: json.dump(res, open(out_json, "w"), indent=1)
    print(f"written: {out}")
    return res


if __name__ == "__main__":
    a = sys.argv[1:]; opt = lambda k: a[a.index(k) + 1] if k in a else None
    if a == ["list"]: list_games()
    elif a[:1] == ["price"] and len(a) > 1 and not a[1].startswith("--"):
        if "--fit" not in a: sys.exit("price_unseen: this fits the win model. Say --fit, on GitHub, once the choice is frozen and the fit has its go-ahead (R-1052).")
        price(a[1], None, opt("--json"))
    else: sys.exit(__doc__)
