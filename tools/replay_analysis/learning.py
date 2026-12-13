"""Learning report: what the win-probability model learned from the latest batch of matches, and how the families' advice
tested on matches it never saw, in words.

Usage:  python3 learning.py            fits on every batch in data/model/batches.json, writes
                                       data/model/reports/batch_NN.md and keeps data/model/history/batch_NN.json
        python3 learning.py part <name> [--out DIR]   one part of the report on its own machine: main, cands, or
                                       nodes:deaths (the Train batch workflow runs them side by side)
        python3 learning.py finish [DIR]   join the saved parts, add the families' section and what changed, write the report
        python3 learning.py families [--strict]   the section "The families: each held-out test" alone, printed
Sections: data integrity; the honest test (better than team strength alone?); what the win model leans on and how that
changed since the last batch; each important curve in words, with its uncertainty; candidate variables (untested until
held-out matches confirm them) and the moments the model got most wrong, which point to missing variables; Denning's
rulings seen through the model (win chance before and after each ruled moment, and its breakdown); the deaths model,
which the win model reads as "who is winning the fight"; the families (the run's gates and every held-out advice test,
on the stand-in's prices, R-904); for Denning. The old kinds' sections (the usual play and its goal test, the learned nodes, values,
the TQs, the snapshot) were retired with them (R-894).
Each section's time goes to data/model/reports/timings.json. Candidate tests and the deaths model pool their fits on every core.
Claude reads the report, adds its own explanation in the chat, and turns confirmed lessons into tactics lines."""
import collections, json, math, os, re, sys, warnings
import numpy as np
warnings.filterwarnings("ignore")
if __import__("os").environ.get("GVG_SHOW_WARNINGS"):          # shown for a check run (the 3.14 trial): deprecations and future changes
    warnings.filterwarnings("default", category=DeprecationWarning); warnings.filterwarnings("default", category=FutureWarning)
import model as M
from features import DESCRIPTIONS
from common import REPO

REPORTS = os.path.join(M.MODEL_DIR, "reports")
HISTORY = os.path.join(M.MODEL_DIR, "history")


def clock(t): return f"{int(t // 60)}:{int(t % 60):02d}"


def curve_words(t):
    """One line: overall direction and a few points, with uncertainty flagged."""
    c = [x for x in t.get("curve", []) if x["from"] is not None]
    if not c: return "no data"
    first, last = c[0]["points"], c[-1]["points"]
    noisy = sum(1 for x in c if abs(x["points"]) < x["plus_minus"]) / len(c)
    trend = "rises" if last - first > 2 else ("falls" if first - last > 2 else "is flat")
    step = max(1, len(c) // 5)
    pts = "; ".join(f"{x['from']}..{x['to']}: {x['points']:+}" for x in c[::step])
    return f"{trend} from {first:+} to {last:+} points ({pts})" + (" (mostly within its uncertainty)" if noisy > 0.5 else "")


def tags(rid):
    t = M.match_table(rid)
    return " v ".join(sorted({r["team"] for r in t}, key=lambda x: [r["team"] for r in t].index(x))) + f" ({rid[:8]})"


def holdout_model(ids, rid):
    """A model fitted on every match except rid, so a match is always explained by a model that never saw it (fitted
    once per batch and shared with every layer, cache.py)."""
    return M.WPModel.heldout(ids, rid)


_T = {"t": None, "laps": {}}
def _lap(name):
    """Time spent on the section that just finished (shown in the workflow log and data/model/reports/timings.json)."""
    import time
    now = time.time()
    if _T["t"] is not None:
        _T["laps"][name] = round(now - _T["t"], 1); print(f"[time] {name}: {_T['laps'][name]} s", flush=True)
    _T["t"] = now


# ---- the report in sections. Each section adds its lines to ctx["parts"][name] and may leave values in ctx for later
# sections. Run serially (report()) or split across machines (the Train batch workflow): part("main"), part("cands"),
# part("nodes:deaths") each save their lines to a folder, and finish() runs the last sections on the saved parts
# and writes the report. The text and order are the same either way.
from nodes import FITTED as NODE_LIST        # the deaths model alone (R-894)
ORDER = ["head", "diff", "lean", "cands", "surprises", "rulings", "nodes_head"] + [f"node:{x}" for x in NODE_LIST] + ["families", "questions"]


def _ctx():
    bs = M.batches(); n = len(bs) - 1
    ids = [m for b in bs for m in b["matches"]]
    prev_p = os.path.join(HISTORY, f"batch_{n - 1:02d}.json")
    prev = json.load(open(prev_p)) if n > 0 and os.path.exists(prev_p) else None
    return {"n": n, "ids": ids, "new_ids": bs[-1]["matches"], "prev": prev, "parts": {}}


def fightstate_extra(ids):
    """Fight-state predictions for every stored replay (trained ones by groups, the rest from a model on all trained
    matches). Run once before any section (the workflow's preparation job does it, so every part shares it)."""
    import fightstate, subprocess
    allr = __import__("common").replay_ids()
    fightstate.build(ids, [x for x in allr if x not in ids])       # before the tables: fight_state reads it


def s_head(c):
    ids, n, prev, new_ids = c["ids"], c["n"], c["prev"], c["new_ids"]
    fightstate_extra(ids)
    if not os.path.exists(M.CAPS): M.cap_test(ids)          # normally built by cache.py warm (the workflow's prepare job)
    model, wp, df, held, X, y = M.fit_and_save(ids, n)
    c.update(model=model, df=df, held=held, X=X, y=y)
    os.makedirs(HISTORY, exist_ok=True); os.makedirs(REPORTS, exist_ok=True)
    json.dump(model, open(os.path.join(HISTORY, f"batch_{n:02d}.json"), "w"), indent=1)

    L = [f"# Learning report, batch {n}", "",
         f"Trained on {model['matches']} matches ({len(new_ids)} new in this batch). Variables in use: "
         f"{len(model['variables_in_use'])}; build variables from {M.STAGES['build_variables']} matches, interactions from "
         f"{M.STAGES['interactions']}.", ""]
    v = model["validation"]; c["v"] = v
    _lap("fit and honest test")
    # data integrity (integrity.py): what was repaired or can't be trusted in the matches trained on
    from replaylib import Match
    from state import GameState
    ig = {rid: GameState(Match.from_branch(rid)).m.o["integrity"] for rid in ids}
    L += ["## 0. Data integrity", "",
          f"- Lengths repaired: {sum(1 for x in ig.values() if x['length']['repaired'])} "
          + "".join(f"({rid[:8]} {x['length']['recorded_s']} s -> {x['length']['used_s']} s) " for rid, x in ig.items() if x["length"]["repaired"]),
          f"- Matches with a team's Lord damage not observed (left blank, not zero): {sum(1 for x in ig.values() if x['lord_damage_unobserved'])}",
          f"- Pit NPCs added from the standard roster (never seen in the replay): {sum(sum(x['roster_added'].values()) for x in ig.values() if x['roster_added'])} "
          f"in {sum(1 for x in ig.values() if x['roster_added'] and sum(x['roster_added'].values()))} matches",
          f"- Left out of training: {sum(1 for x in ig.values() if x['exclude'])}", ""]
    L += ["## 1. The honest test", "",
          f"**{v['verdict'].capitalize()}.** Held-out accuracy (matches held out whole), log loss in brackets (lower is better):", ""]
    for name in [k for k in v if k not in ("verdict", "gain_over_strength", "by_period", "by_strength_band")]:
        L.append(f"- {name}: " + ", ".join(f"{k} {x['accuracy']:.0%} ({x['log_loss']})" for k, x in v[name].items()))
    # by period and by strength band (Denning, November 2026 review): glass box against strength alone, log loss
    for key, lab in (("by_period", "By month played"), ("by_strength_band", "By strength band")):
        if v.get(key):
            L.append(f"- {lab} (glass box against strength alone, log loss; matches): "
                     + "; ".join(f"{k} {x['glass box']['log_loss']} v {x['strength only']['log_loss']} ({x['matches']})" for k, x in v[key].items()))
    if "gain_over_strength" in v:
        gs = v["gain_over_strength"]
        L.append(f"- Gain over strength alone (log loss, resampling whole matches): {gs['log_loss_gain']:+} "
                 f"(90% range {gs['range_90'][0]:+} to {gs['range_90'][1]:+}).")
    if prev:
        pv = prev["validation"]
        L.append(f"- Change since batch {n - 1}: glass box log loss {pv['glass box']['all']['log_loss']} -> "
                 f"{v['glass box']['all']['log_loss']}; strength only {pv['strength only']['all']['log_loss']} -> "
                 f"{v['strength only']['all']['log_loss']}.")
    # Denning's cap tests (the data picks the cap) and the calibration by minute, both built by cache.py warm
    try:
        for term, ch in json.load(open(M.CAPS))["choices"].items():
            L.append(f"- Cap test on {term} (held-out log loss, {ch['matches']} matches): "
                     + ", ".join(f"{k if k == 'none' else k + ' points'} {v}" for k, v in ch["log_loss"].items()) + f"; chosen: {ch['verdict']}.")
        sp = json.load(open(M.CAPS)).get("steady_pairs")
        if sp is not None:
            L.append(f"- Pairs (a pair enters the model only if it is among the {sp['screened']} strongest on each half of the matches, {sp['matches'][0]} and {sp['matches'][1]}): "
                     + (", ".join(" with ".join(p) for p in sp["pairs"]) if sp["pairs"] else "none passed on both halves") + ".")
        pr = json.load(open(M.CAPS)).get("pairs") or {}
        if pr: L.append(f"- Pair test ({'; '.join(pr['pairs'])}; held-out log loss, {pr['matches']} matches): allowed "
                        f"{pr['log_loss']['allowed']}, blocked {pr['log_loss']['blocked']}; chosen: {pr['verdict']}.")
    except (OSError, ValueError, KeyError): pass
    try:
        cal = json.load(open(M.CALIB))
        L.append(f"- Calibration by minute (held-out predictions on {cal['matches']} matches; pooled cells joined by straight "
                 "lines, blended by minute; every win chance below and in the families' prices on the win model goes through it). "
                 "Predicted -> how often those teams won -> calibrated:")
        for b in cal["bands"]:
            lo, hi = b["minutes"]
            ends = [x for x in b["cells"] if x["from"] in (0, 2, 35, 50, 90, 98)]
            L.append(f"  - {lo} to {hi if hi else 'end'} min: "
                     + "; ".join(f"{x['predicted']}% -> won {x['won']}% ({x['matches']} matches) -> {x['calibrated']}%" for x in ends))
    except (OSError, ValueError, KeyError): pass
    L.append("")
    _lap("integrity and honest test text")
    c["parts"]["head"] = L


def s_lean(c):
    model, prev, X, y = c["model"], c["prev"], c["X"], c["y"]
    L = ["## 2. What it leans on", ""]
    pimp = {t["term"]: t["importance"] for t in prev["terms"]} if prev else {}
    for t in model["terms"][:12]:
        ch = f" (was {pimp[t['term']]})" if t["term"] in pimp else (" (new)" if prev else "")
        L.append(f"- **{t['term']}** {t['importance']}{ch}: {t['description']}")
    L += ["", "## 3. The curves in words", "",
          "Points = win-chance points added to an otherwise even game at each range of the variable.", ""]
    for t in model["terms"][:10]:
        if "curve" in t: L.append(f"- **{t['term']}** {curve_words(t)}")
        else: L.append(f"- **{t['term']}** (interaction): see wp_model.md")
    L.append("")
    _lap("curves")
    # discovery 1: interaction candidates (screen only, coarse bins)
    from interpret.utils import measure_interactions
    use = model["variables_in_use"]
    cand = measure_interactions(X[use], y, init_score=M.strength_score(X), max_interaction_bins=8)[:8]
    L += ["## 4. What the win model may be missing", "", "**Interaction candidates** (a screen: pairs whose combination seems to matter beyond each "
          "alone; untested until held-out matches confirm them; switched on in the model from "
          f"{M.STAGES['interactions']} matches):", ""]
    for (i, j), s in cand:
        L.append(f"- {use[i]} with {use[j]} (screen {s:.3f})")
    _lap("interaction screen")
    c["parts"]["lean"] = L


def s_cands(c):
    # discovery 2: candidate variables, retested every batch. Split across machines, the base is fitted here on the same
    # folds and rows (model.test_candidates), so the number is the honest test's own
    base = c["v"]["glass box"]["all"]["log_loss"] if "v" in c else None
    from features import CANDIDATES
    if not CANDIDATES:
        c["parts"]["cands"] = ["", "**Candidate variables**: none queued (proposals wait for the next bundled engine change).", ""]
        _lap("candidate variables"); return
    L = ["", "**Candidate variables** (proposed variables, tested on unseen matches; log loss, lower is better):", ""]
    for x in M.test_candidates(c["ids"], base=base):
        L.append(f"- {x['candidate']}: {x['without']} without, {x['with']} with: {x['verdict']}. {x['description']}")
    _lap("candidate variables")
    c["parts"]["cands"] = L


def s_surprises(c):
    ids, df, held, y = c["ids"], c["df"], c["held"], c["y"]
    # discovery 3: surprises = held-out moments most wrong, one per match
    yv = y.values; p = np.clip(held, 0.02, 0.98)
    loss = -(yv * np.log(p) + (1 - yv) * np.log(1 - p))
    d = df.assign(p=p, loss=loss)
    worst = d.sort_values("loss", ascending=False).drop_duplicates("match").head(6)
    L = ["", "**Surprises** (moments where the held-out model was most confident about the team that went on to lose; "
         "each points to something the variables don't capture yet):", ""]
    for _, r in worst.iterrows():
        row = next(x for x in M.match_table(r["match"]) if x["t"] == r["t"] and x["team"] == r["team"])
        pw, parts = holdout_model(ids, r["match"]).explain(row)
        L.append(f"- {tags(r['match'])} at {clock(r['t'])}: a model that never saw this match gave {r['team']} {pw}%, and "
                 f"{r['team']} {'won' if r['won'] else 'lost'}. Why it thought so: " + ", ".join(f"{a} {b:+}" for a, b in parts[:5]))
    _lap("surprises")
    c["parts"]["surprises"] = L


def s_rulings(c):
    ids = c["ids"]
    labels = json.load(open(os.path.join(REPO, "data", "review_labels.json")))["labels"]
    L = ["", "## 5. Denning's rulings seen through the model", "",
         "Win chance from a model that never saw the match, 20 s before and 60 s after each ruled moment. Contributions are "
         "points for an otherwise even game (the curves' scale).", ""]
    seen = set()
    for lb in labels:
        if "t" not in lb or lb["match"] not in ids or (lb["match"], lb["t"]) in seen: continue
        seen.add((lb["match"], lb["t"]))
        tab = M.match_table(lb["match"])
        def at(t, team):
            t = int(t - t % 5)
            return next((x for x in tab if x["t"] == t and x["team"] == team), None)
        for team in sorted({x["team"] for x in tab}):
            b, a = at(lb["t"] - 20, team), at(lb["t"] + 60, team)
            if not b or not a: continue
            hm = holdout_model(ids, lb["match"])
            pb, partsb = hm.explain(b); pa, partsa = hm.explain(a)
            L.append(f"- {tags(lb['match'])} {clock(lb['t'])} ({lb['rule']}), {team}: {pb}% 20 s before -> {pa}% 60 s after "
                     f"({pa - pb:+.1f}). After: " + ", ".join(f"{x} {y_:+}" for x, y_ in partsa[:4]))
    _lap("rulings")
    c["parts"]["rulings"] = L


def s_nodes(c, which=None):
    """The deaths model (section 6): the one node model still fitted (R-894), because the win model reads it. which is
    kept for the workflow's part name (nodes:deaths)."""
    import nodes as NODES
    c["parts"]["nodes_head"] = ["", "## 6. The deaths model (what the win model reads as \"who is winning the fight\")", "",
        "Each player's chance of dying in the next 10 s, from what happened before the moment (time order enforced), tested on matches it never saw. "
        "The win model takes enemy minus own expected deaths from it. It explains no decision and gives no advice: why a player died is the execution "
        "reading's answer. AUC = how often a moment that led to a death scores above one that didn't (0.5 = guessing, 1 = perfect).", ""]
    node_fits = NODES.fit_nodes([x for x in NODE_LIST if which is None or x in which], c["ids"])
    for node, (s_, e_, df_, held_) in node_fits.items():
        v_ = s_["validation"]
        L = [f"**{node.replace('_', ' ')}** ({s_['matches']} matches, {s_['rows']} moments, {s_['events']} results): "
             f"{v_['verdict']} (AUC {v_['glass box']['auc']} against {v_['simple baseline']['auc']} for "
             f"{' and '.join(v_['baseline uses'])} alone)."]
        for t in s_["terms"][:10]:
            if "curve" in t: L.append(f"- **{t['term']}** ({t['description']}) {curve_words(t)}")
        L.append("")
        c["parts"][f"node:{node}"] = L
    _lap("deaths model")


def s_eventlayer(c):
    """The event-layer values (what an enchantment and a hex are worth, the usual damage of each role), measured again on
    this batch's matches and saved to data/benchmarks/eventlayer_values.json: the execution reading takes them from that
    file at the next read of the plays. No report lines of its own (the measures go to data/model/reports/measures.md)."""
    import eventlayer as EL
    # Without the games in which a team fields a henchman (R-477: out of every benchmark built from replays). The batches list
    # them (the fits leave them out, integrity.usable), and nothing else of a run analyses one: the fourth Train batch of round 1
    # (46665843331) stopped here on the analysis of one of them.
    hench = __import__("common").henchman_games()
    ids = [r for r in c["ids"] if r not in hench]
    EL.warm(ids); EL.values(ids)
    bs_ = M.batches(); last2 = [m for b in bs_[-2:] for m in b["matches"] if m not in hench]
    os.makedirs(REPORTS, exist_ok=True)
    open(os.path.join(REPORTS, "measures.md"), "w").write("\n".join(EL.report(last2)) + "\n")
    _lap("event layer and values")


FAMILY_FILES = (("The flag family (their boost, a flag in hand, their run and our answer, running again)", "flag_cases.json"),
                ("A numbers advantage from kills, a runner away or players on the way", "numbers_cases.json"),
                ("The answer to a split", "split_cases.json"),
                ("The main fight while a split is out", "main_fight_cases.json"),
                ("The opening", "opening_cases.json"))
VERDICTS = ("better", "no clear difference", "worse", "too few to call")
# what a family's title names and its tests do not hold (the readability test of 2026-11-29)
FAMILY_NOTES = {"flag_cases.json": ". A flag in hand is among the cases and has no test: its card is held until more matches are trained"}


def family_tests(d):
    """Every held-out advice test a family's report file holds, as (what was tested, the test): the flag family names each test with its window; the
    numbers, split and main fight families hold one a scenario at 60, 90 and 180 s; the opening holds its tests beside its like spots."""
    out = []
    for name, v in (d.get("advice_test") or {}).items():
        if "tally" in v: out.append((name, v))
        else: out += [(f"{name}, {H} s on", v[H]) for H in sorted(v, key=int)]
    for name, v in (d.get("like_spots") or {}).items():
        # the opening's like spots are named with their number in the opening's own list ("1. from the gates: ..."), which read here as tests 3, 4, 1 with no 2;
        # the number is left off, and the time is said as the match clock's (the readability test of 2026-11-29, afternoon)
        if isinstance(v, dict): out += [(f"{re.sub(r'^[0-9]+[.] ', '', name)}, at {k[5:]} on the match clock", t) for k, t in v.items() if k.startswith("test ") and isinstance(t, dict) and "tally" in t]
    return out


def _test_words(t):
    """One held-out test in words: how far matching the advice went with a better result, its 90% range, and the reading."""
    if t is None: return "not read"
    if "v" not in t: return t.get("verdict", "too few to call")
    v = t["v"]
    # a range's end that is not nought is never shown as nought: "+0.0 to +10.0: better" read as a range touching nought beside a verdict that needs it clear
    # of nought (+0.016; the readability test of 2026-11-29, afternoon), so an end under 0.05 is given to two places
    pt = lambda x: f"{x:+.1f}" if x == 0 or abs(x) >= 0.05 else f"{x:+.2f}"
    return f"{v['effect']:+.1f} points (90% range {pt(v['range'][0])} to {pt(v['range'][1])}): {v['verdict']}"


def _verdict(t): return "too few to call" if t is None or "v" not in t else t["v"]["verdict"]


def s_families(c, strict=False):
    """The section "The families: each held-out test": the families job's gates and each family's held-out advice test (from the files that job wrote
    to data/model/, on the stand-in prices and, where the run priced them both ways, on the win model's: both are kept, R-894). It reads those files
    and nothing else: no fit, no replay. `strict` (the workflow's finish): a missing families file stops the report (R-460)."""
    D = M.MODEL_DIR
    from cases import MIN_PLAYS as MIN_TEST_SIDE          # the floor under a verdict (R-538): said with the verdicts' meaning
    def read(*parts):
        f = os.path.join(D, *parts)
        return json.load(open(f)) if os.path.exists(f) else None
    L = ["## The families: each held-out test", "",
         "The decision tier reads a decision from the plays of every counted match and judges a call by the nearest cases of other matches. "
         "A family's test asks: where the advice is clear, did the teams whose call matched it do better "
         "than those whose call did not, on matches the advice never saw, in win points over the window, set against the same position, with a 90% range "
         "from drawing whole matches again. \"better\" = the range lies wholly above 0; \"worse\" = wholly below; \"too few to call\" = fewer than "
         f"{MIN_TEST_SIDE} cases on either side (the call matched the advice, or did not). A reading is a reading, not advice, "
         "until its own scenario's test shows a gain. Each line names the situation and the seconds after the decision at which the result is read, says "
         "in how many cases the nearest cases favoured one call clearly and which calls those were, and then how the teams that made that call fared "
         "against those that made another. The count beside a family's name is every case it read; each test holds the cases of its own scenario at "
         "its own second, so the tests' counts are not parts of that count and do not add up to it.", ""]
    run = read("families_run.json")
    if run is None:
        if strict: raise SystemExit("the families job's files are missing (data/model/families_run.json): the families job did not run or its files were not carried over (R-460)")
        c["parts"]["families"] = L + ["Not run: the families job's files are not here (data/model/families_run.json).", ""]
        return
    k, t = run["key"], run["truths"]
    from modelpage import classic_fails                    # each failing Classic row named, as the model page names them (owed with its step, or not owed)
    L += [f"**The run** (commit {run.get('commit')}): {(run.get('matches') or 0) - (run.get('tests_only') or 0)} counted matches read" + (f" and {run['tests_only']} games kept as tests only "
          "(read against Denning's marks, in no case and no figure below)" if run.get("tests_only") else "") + f", {run.get('plays') or 0:,} plays, {run.get('errors')} stopped with an error. "
          f"The situations Denning graded Classic, which the engine must read as he did (the review key): {k['classic_pass']} pass, {classic_fails(k)}. "
          f"The known truths (statements about the game Denning approved, which the plays must bear out): {t['hold']} hold, {t['fail']} fail"
          + (f" ({', '.join(t['failing'])})" if t["failing"] else "") + f", {t['not_clear']} not clear, {t['too_few']} too few to call. "
          f"The plays against those of the last full run, match by match (its digest): "
          + ("the same." if run["digest"]["agrees"] and not run["digest"].get("records_moved") else
             f"the same in every play and moment of the matches read before; their death, kill-attempt and pressure records moved with the batch taken in ({run['digest']['lines'][-1]}); the digest is made again from this run." if run["digest"]["agrees"] else
             f"different, as a change to the readings meant them to be ({'; '.join(run['digest']['lines'])}); the digest is made again from this run." if run["digest"].get("made_again") else
             f"DIFFERENT ({'; '.join(run['digest']['lines'])})."), ""]
    if run.get("gates_failed"): L += ["**A gate failed, so nothing below is to be built on until it is looked into:** " + "; ".join(run["gates_failed"]) + ".", ""]
    both = os.path.isdir(os.path.join(D, "prices_model"))
    L += ["### Each family's held-out test", "",
          ("Priced both ways: by the stand-in (a small model of the position from seven quantities) and by the win model (its held-out chance of winning every 5 s; "
           "a match counted and not trained keeps the stand-in). The stand-in's prices are the ones the cards and reports use (R-858); the win model's are read beside "
           "them at every run, and take their place only if the families' tests come to be no worse on them (R-894)."
           if both else "Priced by the stand-in (a small model of the position from seven quantities), the one price in use (R-904). The win model's pricing of the families is kept "
                        "in the code and is to be read again on a big training batch; no run prices them that way until then."), ""]
    tally = {"the stand-in": collections.Counter(), "the win model": collections.Counter()}
    moved = collections.Counter()
    for title, fname in FAMILY_FILES:
        a, b = read(fname), read("prices_model", fname) if both else None
        if a is None:
            if strict: raise SystemExit(f"the families job's file data/model/{fname} is missing (R-460)")
            L += [f"**{title}**: not run (data/model/{fname} is not here).", ""]; continue
        ta, tb = family_tests(a), dict(family_tests(b)) if b else {}
        # a family's count is every case it read; a test holds the cases of its own scenario at its own second, so the tests' counts are not parts of it and
        # do not add up to it (the readability test of 2026-11-29: splits 1,950 against 1,831 in its four tests)
        L += [f"**{title}** ({a.get('cases', sum(x.get('cases', 0) for x in (a.get('scenarios') or {}).values()) or '?')} cases read in all; {len(ta)} tests)" + FAMILY_NOTES.get(fname, ""), ""]
        for name, x in ta:
            tally["the stand-in"][_verdict(x)] += 1
            # what the advice was, by how often it was each call (the readability test of 2026-11-28: a test cannot be said as a sentence without it)
            adv = "; ".join(f"{call} {n:,}" for call, n in sorted((x.get("advice") or {}).items(), key=lambda kv: -kv[1]))
            line = (f"- {name}: the advice was clear in {x.get('rows', 0):,} of {x['tally'].get('cases', 0):,} cases" + (f" (the advice: {adv})" if adv else "")
                    + f"; the team's own call matched it in {x.get('matched', 0):,}. Where it matched, against where it did not: {_test_words(x)}")
            pre = x.get("pre")
            if pre and pre["verdict"] != "no clear difference": line += f" (the minute before the decision already differed, {pre['effect']:+.1f} points: the teams, not only the call)"
            if b:
                y = tb.get(name)
                tally["the win model"][_verdict(y)] += 1
                line += f". On the win model's prices: {_test_words(y)}"
                if _verdict(x) != _verdict(y): moved[(_verdict(x), _verdict(y))] += 1
            L.append(line + ".")
        L.append("")
    say = lambda cn: ", ".join(f"{cn[v]} {v}" for v in VERDICTS if cn[v]) or "none"
    L += [f"**In all, on the stand-in: {say(tally['the stand-in'])}.**" + (f" **On the win model's prices: {say(tally['the win model'])}.**" if both else ""), ""]
    if both:
        L += ["Tests whose reading differs between the two prices: " + ("; ".join(f"{n} from {x} to {y}" for (x, y), n in sorted(moved.items())) if moved else "none") + ".", ""]
    c["parts"]["families"] = L


def s_diff(c):
    """E6 (Denning, November 2026 review): what changed since the last batch, as a diff: the win-model terms that moved
    most and the honest test's movement. Everything else in the report is the full state; this is what to read first."""
    L = ["## What changed since the last batch", ""]
    n, prev, model = c["n"], c.get("prev"), c.get("model")
    if model is None:                                    # the workflow's finish: the main part fitted it on another machine and kept it in the history
        try: model = json.load(open(os.path.join(HISTORY, f"batch_{n:02d}.json")))
        except (OSError, ValueError): model = None
    if model and prev:
        pimp = {t["term"]: t["importance"] for t in prev["terms"]}
        moved = sorted(((t["term"], t["importance"] - pimp.get(t["term"], 0)) for t in model["terms"]), key=lambda x: -abs(x[1]))[:6]
        L.append("- Win-model terms that moved most (importance): " + ", ".join(f"{t} {d:+.3f}" for t, d in moved) + ".")
        pv, v = prev["validation"], model["validation"]
        L.append(f"- Honest test: glass box {pv['glass box']['all']['log_loss']} -> {v['glass box']['all']['log_loss']}, strength alone "
                 f"{pv['strength only']['all']['log_loss']} -> {v['strength only']['all']['log_loss']} (batch {n - 1} -> {n}).")
    else: L.append("- No batch before this one to compare with.")
    L.append("")
    c["parts"]["diff"] = L


def questions_lines():
    """For Denning: what the report's own mechanisms hold for him. The list of what waits for more matches is kept in
    docs/REDESIGN.md ("What waits, and when each is taken up", R-867): Claude reads each item's count against this run
    and sets out in the chat the ones that have crossed their line. No list of Claude's ideas."""
    L = ["## For Denning", ""]
    from features import CANDIDATES
    if CANDIDATES: L.append(f"- Candidate variables for the win model waiting on his word: {len(CANDIDATES)} (section 4).")
    L.append("- What waits for more matches (R-867): Claude checks each item's line against this run and brings him the ones that have crossed it, "
             "with what the data says.")
    L.append("")
    return L


def s_questions(c):
    c["parts"]["questions"] = questions_lines()
    _lap("questions")


def _write(c, part_seconds=None):
    import platform
    L = [x for k in ORDER for x in c["parts"].get(k, [])]
    n = c["n"]
    cpu = next((l.split(":", 1)[1].strip() for l in open("/proc/cpuinfo") if l.startswith("model name")), None) if os.path.exists("/proc/cpuinfo") else None
    cpu = cpu or platform.machine()
    # the processor is recorded because the model library's fits can differ in the last digits between processor types
    t = {"cores": os.cpu_count(), "cpu": cpu, "seconds": _T["laps"]}
    if part_seconds: t["split"] = part_seconds
    json.dump(t, open(os.path.join(REPORTS, "timings.json"), "w"), indent=1)
    path = os.path.join(REPORTS, f"batch_{n:02d}.md")
    open(path, "w").write("\n".join(L) + "\n")
    open(os.path.join(REPORTS, "latest.md"), "w").write("\n".join(L) + "\n")
    return path


def report():
    """The whole report on one machine, section by section."""
    _lap("start")
    c = _ctx()
    for fn in (s_head, s_lean, s_cands, s_surprises, s_rulings, s_nodes, s_eventlayer, s_families, s_diff, s_questions):
        fn(c)
    try:
        import modelpage; modelpage.render()
    except Exception as ex: print("model page not rendered:", ex)
    return _write(c)


# ---- split across machines (the Train batch workflow): parts in parallel, then finish
PART_SECTIONS = {"main": (s_head, s_lean, s_surprises, s_rulings, s_eventlayer), "cands": (s_cands,)}


def part(name, out):
    """Run one part's sections and save its lines to out/."""
    import time
    t0 = time.time(); _lap("start")
    c = _ctx()
    if name.startswith("nodes:"): s_nodes(c, name.split(":", 1)[1].split(","))
    else:
        for fn in PART_SECTIONS[name]: fn(c)
    os.makedirs(out, exist_ok=True)
    safe = name.replace(":", "_").replace(",", "+")
    json.dump({"part": name, "lines": c["parts"], "laps": _T["laps"], "seconds": round(time.time() - t0, 1)},
              open(os.path.join(out, f"part_{safe}.json"), "w"))


def finish(src):
    """Join the saved parts and run the last sections (the families' files, what changed, for Denning)."""
    import glob
    _lap("start")
    c = _ctx(); split = {}
    for f in sorted(glob.glob(os.path.join(src, "part_*.json"))):
        p = json.load(open(f)); c["parts"].update(p["lines"]); split[p["part"]] = {"seconds": p["seconds"], "laps": p["laps"]}
        for k, s in p["laps"].items(): _T["laps"][k] = round(_T["laps"].get(k, 0) + s, 1)
    missing = [k for k in ["head", "lean", "cands", "surprises", "rulings"] + [f"node:{x}" for x in NODE_LIST]
               if k not in c["parts"]]
    if missing: raise SystemExit(f"parts missing: {missing}")
    s_families(c, strict=True)                               # the families job's files, carried over by the workflow before this step
    for fn in (s_diff, s_questions): fn(c)
    try:
        import modelpage; modelpage.render()
    except Exception as ex: print("model page not rendered:", ex)
    return _write(c, split)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["part"]: part(a[1], a[a.index("--out") + 1] if "--out" in a else "/tmp/parts")
    elif a[:1] == ["finish"]: print(finish(a[1] if len(a) > 1 else "/tmp/parts"))
    elif a[:1] == ["families"]:                                # the section "The families: each held-out test" alone, from the files in data/model/ (a trial, or a chat)
        c = {"parts": {}}; s_families(c, strict="--strict" in a); print("\n".join(c["parts"]["families"]))
    else: print(report())
