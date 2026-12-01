"""knowledge/advice.md: the advice list (Denning, 1 December 2026): every held-out advice test of the families, in GvG words, in four groups
(better, worse, no clear difference, not enough matches), with what helps him decide which to dig into.

Reads the files a Train batch writes to data/model/ (the same files knowledge/model.md is made from: flag_cases.json, numbers_cases.json,
split_cases.json, main_fight_cases.json, opening_cases.json, families_run.json). Report lane: moves no play, imports nothing from the engine
(the few lines that list a family's tests are the same as learning.family_tests). Run after every Train batch (the workflow's "finish" job)
or by hand:

    python tools/report/advice_list.py                 # writes knowledge/advice.md
    python tools/report/advice_list.py --snapshot DIR  # first keeps the win model's verdicts from a "Compare the two prices" artifact
                                                         (DIR holds prices_model/*.json) in data/model/advice_prices_model.json

One price of a position is used, the stand-in's (R-904). The win model's verdict is shown beside it only when a run has read both
(data/model/prices_model/) or a kept snapshot of a "Compare the two prices" run exists; a snapshot says which batch it was read on."""
import datetime, json, math, os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODEL = os.path.join(REPO, "data", "model")
OUT = os.path.join(REPO, "knowledge", "advice.md")
SNAP = os.path.join(MODEL, "advice_prices_model.json")
INDEX = os.path.join(REPO, "knowledge", "index.json")

FAMILIES = (("The flag game", "flag_cases.json"), ("Numbers at the main fight", "numbers_cases.json"), ("Answering a split", "split_cases.json"),
            ("The main fight while a split is out", "main_fight_cases.json"), ("The opening", "opening_cases.json"))
MIN_SIDE = 30          # the engine's floor under any verdict (cases.py MIN_PLAYS, R-538)
WIDE = 8.0             # a 90% range wider than this many win points ...
FAR = 3.0              # ... that would need more than this many times today's counted matches to call: "not enough matches" (Claude's cut-off, R-899)

# each situation as a question in GvG words (R-329); the engine's own name is kept in the row's last column
SITUATIONS = {
    "their boost 30 s away, every case": "Their morale boost is 30 s away: run a flag, or send none?",
    "their boost 30 s away, without the flag only held at home": "Their morale boost is 30 s away: run a flag, or send none? (leaving out the times our flag was only held at home)",
    "their run, our answer read at 15 s": "Their runner has set off: have we answered with a runner of our own (or a double run) 15 s in, or not yet?",
    "their run, our answer read at 30 s": "Their runner has set off: have we answered with a runner of our own 30 s in, or not yet?",
    "our flag just in, theirs still coming: run again, read 15 s after our cap": "Our flag has just gone in and theirs is still on its way: run again (a runner or a double run) by 15 s after our cap, or not?",
    "our flag just in, theirs still coming: run again, read 30 s after our cap": "Our flag has just gone in and theirs is still on its way: run again by 30 s after our cap, or not?",
    "Down on numbers from a runner away or players on the way": "We are fewer at the main fight because our runner is away or players are walking back: stay and fight, or fall back to our footmen?",
    "Down on numbers from kills": "We are fewer at the main fight after deaths: stay and fight, retreat to the pit, or fall back to our footmen?",
    "Up on numbers from a runner away or players on the way": "We are more at the main fight because their runner is away or their players are walking back: push their base for NPCs, run a flag as a backup, or stay and kill?",
    "Up on numbers from kills": "We are more at the main fight after kills: push their base for NPCs, fall back and reset, run a flag as a backup, or stay and kill?",
    "A split of one player": "They send one player into our base: who meets him (nobody, a defender on his way, one defender, a monk or not, or one more than the split)?",
    "A split of two players": "They split two players into our base: how many meet them (a defender on his way, one defender, a mirror, or one more)?",
    "A split of three players": "They split three players into our base: how many meet them (one defender, fewer than the split, or a mirror)?",
    "A split of four or more": "They split four or more into our base: how many meet them (one defender, fewer than the split, or a mirror)?",
    "Up at the main fight, their split in our base": "We are winning the main fight while their split is in our base: push their base for NPCs, collapse on their split, pull a defender back, run a flag as a backup, fall back and reset, or stay and kill?",
    "Down at the main fight, our split out": "We are losing the main fight while our split is out: send more on the split, bring players back from it, stay and fight, or fall back to our footmen?",
    "Down at the main fight, their split in our base": "We are losing the main fight while their split is in our base: collapse on their split, pull a defender back to the main fight, fall back to our footmen, or stay and fight?",
    "Up at the main fight, our split out": "We are winning the main fight while our split is out: bring players back from the split, stay and kill, or run a flag as a backup?",
    "at the stand with a flag, no split: hold it 15 s or more, or cap without holding": "Opening, at the stand with a flag and no split out: hold the stand 15 s or more, or cap at once?",
    "eight at the stand with a flag: hold, or cap without holding": "Opening, all eight at the stand with a flag: hold the stand, or cap at once?",
    "a first flag brought up, no split: hand it on or keep it": "Opening, the first flag brought up with no split out: hand it on to another player, or keep it?",
    "from the gates: a split, or all eight to the stand": "Opening, from the gates: send a split, or all eight to the stand?",
}
CALLS = {"fall to footmen": "fall back to our footmen", "mirror": "a mirror (as many as their split)", "add one": "one more than their split",
         "holds": "hold", "does not hold": "cap at once", "hands it on": "hand it on", "keeps it": "keep it", "run a flag for a backup": "run a flag as a backup"}


def _load(p):
    try:
        with open(p, encoding="utf-8") as f: return json.load(f)
    except (OSError, ValueError): return None


def family_tests(d):
    """(engine name, situation key, when the result is read, test) for every held-out test in a family's file (as learning.family_tests)."""
    out = []
    for name, v in (d.get("advice_test") or {}).items():
        if "tally" in v:
            m = re.match(r"(.*), (\d+) s on$", name)
            out.append((name, m.group(1) if m else name, f"{m.group(2)} s later" if m else "", v))
        else: out += [(f"{name}, {H} s on", name, f"{H} s later", v[H]) for H in sorted(v, key=int)]
    for name, v in (d.get("like_spots") or {}).items():
        if not isinstance(v, dict): continue
        base = re.sub(r"^[0-9]+[.] ", "", name)
        out += [(f"{base}, at {k[5:]} on the match clock", base, f"at {k[5:]} on the match clock", t) for k, t in v.items()
                if k.startswith("test ") and isinstance(t, dict) and "tally" in t]
    return out


def model_verdicts():
    """The win model's verdict for each test, by engine name, and where it comes from; None when none was read."""
    d = os.path.join(MODEL, "prices_model")
    if os.path.isdir(d):
        tests = {}
        for _, f in FAMILIES:
            a = _load(os.path.join(d, f))
            if a: tests.update({n: t.get("v") for n, _, _, t in family_tests(a)})
        return tests, "this run"
    s = _load(SNAP)
    if s: return {n: t for n, t in s["tests"].items()}, s["source"]
    return None, None


def snapshot(src):
    """Keep the win model's verdicts from a "Compare the two prices" artifact (src/prices_model/*.json) in data/model/advice_prices_model.json."""
    tests = {}
    for _, f in FAMILIES:
        a = _load(os.path.join(src, "prices_model", f))
        if a: tests.update({n: t.get("v") for n, _, _, t in family_tests(a)})
    if not tests: sys.exit(f"no prices_model files under {src}")
    run = _load(os.path.join(MODEL, "families_run.json")) or {}
    n = (run.get("matches") or 0) - (run.get("tests_only") or 0)
    src_words = os.environ.get("SNAPSHOT_SOURCE") or f"the \"Compare the two prices\" run on the batch of {n:,} counted matches"
    with open(SNAP, "w", encoding="utf-8") as f:
        json.dump({"about": "The win model's verdict on each held-out advice test, kept from a \"Compare the two prices\" run (R-904) for knowledge/advice.md. "
                            "Not read by the engine.", "source": src_words, "tests": tests}, f, indent=1, ensure_ascii=False)


def num(x): return f"{x:,.0f}"
def pts(x): return f"{x:+.1f}" if x == 0 or abs(x) >= 0.05 else f"{x:+.2f}"


def estimate(t, n_now):
    """Rough counted matches at which the 90% range would clear 0 at today's lean (it narrows about with the square root of the cases), or None."""
    v = t.get("v")
    if not v:
        small = min(t.get("matched", 0), t.get("rows", 0) - t.get("matched", 0))
        return n_now * MIN_SIDE / small if small else math.inf
    e, (lo, hi) = v["effect"], v["range"]
    if abs(e) < 0.05: return math.inf
    gap = e - lo if e > 0 else hi - e
    return n_now * (gap / abs(e)) ** 2


def group_of(t, est, n_now):
    v = t.get("v")
    if not v: return "not enough matches"
    if v["verdict"] in ("better", "worse"): return v["verdict"]
    lo, hi = v["range"]
    return "not enough matches" if hi - lo > WIDE and est > FAR * n_now else "no clear difference"


def advice_words(t):
    adv = sorted((t.get("advice") or {}).items(), key=lambda kv: -kv[1]); tot = sum(n for _, n in adv) or 1
    return "; ".join(f"{CALLS.get(c, c)} {100 * n / tot:.0f}%" for c, n in adv[:3]) + ("; ..." if len(adv) > 3 else "") if adv else "none clear"


def result_words(t):
    v = t.get("v")
    return f"{pts(v['effect'])} ({pts(v['range'][0])} to {pts(v['range'][1])})" if v else "no verdict"


def model_words(m, held):
    if m is None: return "too few to call" if held else "not read"
    return f"{m['verdict']}, {pts(m['effect'])}"


def render():
    run = _load(os.path.join(MODEL, "families_run.json")) or {}
    n_now = (run.get("matches") or 0) - (run.get("tests_only") or 0)
    mv, msrc = model_verdicts()
    rows = []
    for fam, f in FAMILIES:
        d = _load(os.path.join(MODEL, f))
        if d is None: continue
        for name, key, when, t in family_tests(d):
            est = estimate(t, n_now)
            rows.append(dict(fam=fam, name=name, q=SITUATIONS.get(key, key), mapped=key in SITUATIONS, when=when, t=t, est=est,
                             group=group_of(t, est, n_now), m=(mv or {}).get(name), mheld=name in (mv or {})))
    groups = ("better", "worse", "no clear difference", "not enough matches")
    count = {g: sum(r["group"] == g for r in rows) for g in groups}
    today = datetime.date.today().isoformat()
    L = [f"*Generated by tools/report/advice_list.py ({today}) after each Train batch; don't edit. Source: the families' held-out tests in data/model/ "
         "(the same tests knowledge/model.md lists).*", "",
         "# The advice list", "",
         f"Every piece of advice the engine reads, tested on matches it never saw, sorted into four groups. Read from **{n_now:,} counted matches** "
         f"(the last Train batch). In all: **{count['better']} better, {count['worse']} worse, {count['no clear difference']} no clear difference, "
         f"{count['not enough matches']} not enough matches** ({len(rows)} tests).", "",
         "## How to read it", "",
         "- **A test**: in one kind of situation, the nearest cases of other matches say which call did best (the **advice**). The teams whose own call "
         "matched the advice are set against those whose call did not, by the change in their chance of winning (in **win points**, 0 to 100), read a "
         "set time later. The same situation is tested at two or three times: a call can pay at once and fade, or the reverse.",
         "- **Advice given (share of clear cases)**: in each case the engine looks at the nearest cases of other matches and advises the call that did best there; the percent is how often it gave each call, out of the cases where its advice was clear (a case with no clear winner gives none and is left out). \"run a flag 96%\" means it advised a flag run in 96 of every 100 such cases. **Matched the advice**: how many of those cases the team itself made the advised call.",
         "- **Price of a position**: the stand-in's (R-904), the price the cards and reports use. "
         + ("The win model's verdict is shown beside it, from " + msrc + "." if mv else
            "The win model's verdict is not shown: no run has read both prices since this page was made (a \"Compare the two prices\" run adds it)."),
         "- **better** / **worse**: the 90% range of the difference lies wholly above 0 / wholly below 0 (model.md's definition). "
         "**worse** means teams that did what the advice said fared worse: the advice is looked into before anything is built on it.",
         f"- **not enough matches** (Claude's cut-off, his to overrule): fewer than {MIN_SIDE} cases on one side, so the engine gives no verdict at all; "
         f"or a 90% range more than {WIDE:g} win points wide which, at today's lean, would take more than {FAR:g} times today's counted matches to call.",
         "- **no clear difference**: the rest. Either near to being called, or with a range narrow enough that whatever difference there is, is small.",
         "- **Matches to call (estimate)**: the 90% range narrows about with the square root of the cases, so if the lean stays as it is, this is roughly the "
         "number of counted matches at which the range would clear 0. It is an estimate: the lean itself moves as matches come in, and a lean near 0 "
         f"may never be called (shown as \"no lean\", or \"out of reach\" past ten times today's count). For a test with no verdict it is the matches needed to reach {MIN_SIDE} cases on the smaller side, "
         "after which the range still has to clear 0 (shown as \"at least\").",
         "- **Words**: a *mirror* is as many defenders as their split has players; *one more* is one more than that; *a defender on his way* is nobody on the split yet "
         "but a defender reaches it within 20 s; *fall back to our footmen* is a retreat toward the base's own NPCs.", ""]

    def est_words(r):
        e = r["est"]
        if math.isinf(e): return "no lean"
        if e > 10 * n_now and r["t"].get("v"): return "out of reach: little or no lean"
        s = f"about {num(round(e, -2) if e >= 1000 else e)}" if r["t"].get("v") else f"at least {num(round(e, -2) if e >= 1000 else e)}"
        return s + (" (about today's count: the next batch may call it)" if e <= 1.2 * n_now and r["t"].get("v") else "")

    def lean(r):
        v = r["t"].get("v")
        if not v: return "-"
        e = v["effect"]
        return "none" if abs(e) < 0.05 else (f"toward the advice ({pts(e)})" if e > 0 else f"against the advice ({pts(e)})")

    mcol = mv is not None
    if mcol:
        agree = sum((r["m"] or {}).get("verdict", "too few to call") == ((r["t"].get("v") or {}).get("verdict") or "too few to call") for r in rows if r["mheld"])
        L += [f"**The two prices agree on {agree} of {sum(r['mheld'] for r in rows)} tests.** Where they disagree, the advice reads one way on one price "
              "and another way on the other: such a row is weaker evidence than one both prices read alike.", ""]
    for g in groups:
        R = [r for r in rows if r["group"] == g]
        L += [f"## {g[0].upper() + g[1:]} ({len(R)})", ""]
        if not R: L += ["None.", ""]; continue
        if g in ("better", "worse"):
            R.sort(key=lambda r: -abs(r["t"]["v"]["effect"]))
            L += ["| Situation | Result read | Advice given (share of clear cases) | Matched the advice | Difference, win points (90% range) |" + (" On the win model's prices |" if mcol else "") + " Family |",
                  "|---|---|---|---|---|" + ("---|" if mcol else "") + "---|"]
            for r in R:
                t = r["t"]
                L.append(f"| {r['q']} | {r['when']} | {advice_words(t)} | {num(t['matched'])} of {num(t['rows'])} cases ({num(t.get('matches') or 0)} matches) | "
                         f"{result_words(t)} |" + (f" {model_words(r['m'], r['mheld'])} |" if mcol else "") + f" {r['fam']} |")
        else:
            R.sort(key=lambda r: r["est"])
            L += ["Nearest to being called first.", "",
                  "| Situation | Result read | Advice given (share of clear cases) | Matched the advice | Difference, win points (90% range) | Lean so far | Matches to call (estimate) |"
                  + (" On the win model's prices |" if mcol else "") + " Family |",
                  "|---|---|---|---|---|---|---|" + ("---|" if mcol else "") + "---|"]
            for r in R:
                t = r["t"]
                L.append(f"| {r['q']} | {r['when']} | {advice_words(t)} | {num(t.get('matched', 0))} of {num(t.get('rows', 0))} cases | {result_words(t)} | "
                         f"{lean(r)} | {est_words(r)} |" + (f" {model_words(r['m'], r['mheld'])} |" if mcol else "") + f" {r['fam']} |")
        L.append("")
    unm = sorted({r["name"] for r in rows if not r["mapped"]})
    if unm: L += ["## Not yet put in GvG words", "", "A new test the page has no words for yet (shown by its engine name above): " + "; ".join(unm) + ".", ""]
    L += ["## Each test's engine name", "", "For finding a row on knowledge/model.md or in the learning report.", "",
          "| Situation | Result read | Engine name |", "|---|---|---|"] + [f"| {r['q']} | {r['when']} | {r['name']} |" for r in rows] + [""]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f: f.write("\n".join(L) + "\n")
    idx = _load(INDEX) or []
    if not any(x.get("id") == "advice" for x in idx):
        idx.append({"id": "advice", "title": "The advice list", "file": "advice.md", "group": "Structure", "tab": "model", "wrap": True})
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f: json.dump(idx, f, indent=1, ensure_ascii=False)
    return count, rows


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--snapshot": snapshot(sys.argv[2])
    c, _ = render()
    print(OUT, c)
