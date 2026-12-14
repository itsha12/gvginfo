"""Reads the Lane pass's merged lord_cover.json into the print's tables (run locally over the downloaded file).
python read_print.py <lord_cover.json> <tolkano_ids.json> <out dir>"""
import collections, json, os, sys

src, tk, out = sys.argv[1], sys.argv[2], sys.argv[3]
D = json.load(open(src, encoding="utf-8"))
TK = json.load(open(tk, encoding="utf-8"))["matches"]
FLOOR = 10
EXAMPLES = {"d492aa6c": "hold v RACK 24:48 (R-650)", "cd870ad3": "Crew v cope 24:44 (R-650)", "90810e04": "Team v hook 24:02 (R-650)",
            "029c0e7c": "HC v Men (R-1180, R-1181)",
            "1729daac": "p4-9", "a0fae334": "p4-10", "9d84b1e6": "p4-11", "617aa3df": "p4-12", "9eb315c2": "p4-13", "efb56ec6": "p4-14",
            "5f9df5bb": "p4-15", "84586253": "p4-16"}


def clk(t): t = int(t); return f"{t // 60}:{t % 60:02d}"
def link(rid, t):
    v = TK.get(rid) or {}
    return (f"{v['url']} at {clk(t)}" + ("" if v.get("confirmed") else " (pair unconfirmed)")) if v.get("url") else "no Tolkano game"


games = {r: v for r, v in D.items() if isinstance(v, dict) and "stretches" in v}
errs = {r: v["error"] for r, v in D.items() if isinstance(v, dict) and "error" in v}
nohall = [r for r, v in D.items() if isinstance(v, dict) and v.get("no_hall")]
L = []
p = L.append
p(f"games {len(D)}; read {len(games)}; errors {len(errs)}; no hall {len(nohall)}")
for r, e in list(errs.items())[:20]: p(f"  error {r}: {e}")

S = [(r, g, s) for r, g in games.items() for s in g["stretches"]]
F = [x for x in S if x[2]["peak30"] >= FLOOR]
for name, X in (("every stretch", S), (f"stretches at the floor ({FLOOR} hits in 30 s)", F)):
    sec = collections.Counter()
    for _, _, s in X: sec.update(s["cover"])
    tot = sum(sec.values())
    p(f"\n{name}: {len(X)} stretches in {len({r for r, _, _ in X})} games, {tot} seconds")
    for c in ("play for 28:00", "Lord line", "own play", "defenders' play only", "none"):
        p(f"  {c:22s} {sec[c]:6d} s  {100 * sec[c] / max(tot, 1):5.1f}%   stretches touching it: {sum(1 for _, _, s in X if s['cover'].get(c))}")
    # each stretch by its whole cover
    kinds = collections.Counter()
    for _, _, s in X:
        cs = set(s["cover"])
        kinds["all under the play for 28:00" if cs == {"play for 28:00"} else "all on a Lord line" if cs == {"Lord line"}
              else "28:00 or Lord line only" if cs <= {"play for 28:00", "Lord line"} else "some seconds under no play" if "none" in cs
              else "some seconds under another play only"] += 1
    for k, n in kinds.most_common(): p(f"    {k:40s} {n}")

# what the "own play" and "defenders' play only" seconds are under (floor stretches)
lab = collections.Counter()
for _, _, s in F:
    for run in s["runs"]:
        if run["c"] in ("own play", "defenders' play only"):
            for l in run["labels"]: lab[(run["c"], l)] += run["t1"] - run["t0"] + 1
p("\nfloor stretches: seconds under another play only, by the plays over them (a second may be under several)")
for (c, l), n in lab.most_common(30): p(f"  {c:22s} {l:50s} {n}")

# by clock
p("\nfloor stretches by when they begin, and their seconds under no play")
for lo, hi, nm in ((0, 1260, "before 21:00"), (1260, 1500, "21:00 to 24:59"), (1500, 9999, "25:00 on")):
    X = [x for x in F if lo <= x[2]["t0"] < hi]
    p(f"  {nm:16s} {len(X):4d} stretches, {sum(x[2]['cover'].get('none', 0) for x in X):6d} s under no play, {sum(x[2]['s'] for x in X):6d} s in all, kills {sum(1 for x in X if x[2]['killed'])}")

# R-652 and R-656
r652 = [x for x in F if x[1]["end_play"].get("kind") == "play for 28:00" and x[1]["end_play"].get("set") is not None and x[2]["t1"] < x[1]["end_play"]["set"]]
r656 = [x for x in S if x[2]["killed"] and x[2]["t0"] < 1260]
p(f"\nR-652 (an earlier visit, in a match that goes on to a play for 28:00): {len(r652)} floor stretches end before that play is set, in {len({r for r, _, _ in r652})} games")
p(f"R-656 (a Lord kill before 21:00): {len(r656)} stretches end in a Lord kill and begin before 21:00")
for r, g, s in r656: p(f"  {' v '.join(g['teams'])} {s['team']} on {s['foe']}'s Lord {clk(s['t0'])} to {clk(s['t1'])}, killed; cover {s['cover']}; {link(r, s['t0'])}")

# stops (R-1181): team-wide lower backline monk band coming off and going back on
st = collections.Counter()
for _, _, s in F:
    for x in s["stops"]:
        a, b = x["band_off"], x["band_on"]
        if a in "0123" and b in "0123" and a and b: st["higher on return" if b > a else "same" if a == b else "lower on return"] += 1
        else: st["not read"] += 1
        if a == "0": st["off at 12 or under"] += 1
p(f"\nstops of {8} s or more inside floor stretches: {sum(len(s['stops']) for _, _, s in F)}; the team's lower backline monk band (every backline monk, home or not): {dict(st)}")
# comings-off between two floor stretches of the same team on the same Lord, back on within 180 s (HC v Men: Men 24:46 to 26:32)
bt = collections.Counter(); B = []
for r, g in games.items():
    xs = sorted((s for s in g["stretches"] if s["peak30"] >= FLOOR), key=lambda s: s["t0"])
    for a in xs:
        b = next((s for s in xs if s["team"] == a["team"] and s["t0"] > a["t1"]), None)
        if not b or b["t0"] - a["t1"] > 180: continue
        band = g["bands"][a["team"]]
        x, y = (band[a["t1"]] if a["t1"] < len(band) else "?"), (band[b["t0"]] if b["t0"] < len(band) else "?")
        k = "higher on return" if x in "0123" and y in "0123" and y > x else "same" if x == y and x in "0123" else "lower on return" if x in "0123" and y in "0123" else "not read"
        bt[k] += 1; bt["off at 12 or under"] += x == "0"
        B.append((r, g, a, b, x, y))
p(f"comings-off between floor stretches, back on within 180 s: {len(B)}; band off -> on (0 = 12 or under, 1 = 13 to 28, 2 = 29 to 38, 3 = 39 and over): {dict(bt)}")
for r, g, a, b, x, y in B:
    if r.startswith("029c0e7c"): p(f"  HC v Men: {a['team']} off {clk(a['t1'])}, on {clk(b['t0'])}, band {x} -> {y}")

# the list: every run of seconds under no play, floor stretches
rows = []
for r, g, s in F:
    for run in s["runs"]:
        if run["c"] == "none":
            rows.append((r, g, s, run))
rows.sort(key=lambda x: -(x[3]["t1"] - x[3]["t0"]))
with open(os.path.join(out, "no_play.tsv"), "w", encoding="utf-8") as f:
    f.write("game\trid\tteam\ton Lord of\tstretch\tno play from\tto\tseconds\thits in stretch\tdamage (gvg.report)\tkilled\tend record\tTolkano\n")
    for r, g, s, run in sorted(rows, key=lambda x: (x[0], x[3]["t0"])):
        f.write(f"{' v '.join(g['teams'])}\t{r}\t{s['team']}\t{s['foe']}\t{clk(s['t0'])}-{clk(s['t1'])}\t{clk(run['t0'])}\t{clk(run['t1'])}\t{run['t1'] - run['t0'] + 1}\t{s['hits']}\t{s['dmg']}\t{s['killed']}\t{g['end_play'].get('kind')} set {clk(g['end_play']['set']) if g['end_play'].get('set') else '-'}\t{link(r, run['t0'])}\n")
p(f"\nruns under no play in floor stretches: {len(rows)} (every one in no_play.tsv); the 40 longest:")
for r, g, s, run in rows[:40]:
    p(f"  {' v '.join(g['teams'])}: {s['team']} on {s['foe']}'s Lord, no play {clk(run['t0'])} to {clk(run['t1'])} ({run['t1'] - run['t0'] + 1} s; stretch {clk(s['t0'])}-{clk(s['t1'])}, {s['hits']} hits, {s['dmg']} dmg{', Lord killed' if s['killed'] else ''}); {link(r, run['t0'])}")

# every floor stretch, to a file
with open(os.path.join(out, "stretches.tsv"), "w", encoding="utf-8") as f:
    f.write("game\trid\tteam\ton Lord of\tfrom\tto\tseconds\thits\tpeak 30 s\tdamage\tkilled\tpit NPCs alive\tunder 28:00\tLord line\town play\tdefenders' only\tnone\tend record\tTolkano\n")
    for r, g, s in sorted(F, key=lambda x: (x[0], x[2]["t0"])):
        c = s["cover"]
        f.write(f"{' v '.join(g['teams'])}\t{r}\t{s['team']}\t{s['foe']}\t{clk(s['t0'])}\t{clk(s['t1'])}\t{s['s']}\t{s['hits']}\t{s['peak30']}\t{s['dmg']}\t{s['killed']}\t{s['pit_alive']}\t{c.get('play for 28:00', 0)}\t{c.get('Lord line', 0)}\t{c.get('own play', 0)}\t{c.get("defenders' play only", 0)}\t{c.get('none', 0)}\t{g['end_play'].get('kind')}\t{link(r, s['t0'])}\n")

# the examples
p("\nTHE EXAMPLES")
for r, g in sorted(games.items()):
    tag = next((v for k, v in EXAMPLES.items() if r.startswith(k)), None)
    if not tag: continue
    e = g["end_play"]
    p(f"\n{tag}: {' v '.join(g['teams'])} ({r[:8]}), end record {e.get('kind')}, set {clk(e['set']) if e.get('set') else '-'}, Lord killed {e.get('lord_killed')}, sends {json.dumps(e.get('sends'))}")
    for s in g["stretches"]:
        p(f"  {s['team']} on {s['foe']}'s Lord {clk(s['t0'])} to {clk(s['t1'])}: {s['hits']} hits, peak {s['peak30']}/30 s, {s['dmg']} dmg{', killed' if s['killed'] else ''}; pit NPCs {s['pit_alive']}; {link(r, s['t0'])}")
        for run in s["runs"]:
            p(f"      {clk(run['t0'])}-{clk(run['t1'])} {run['c']}: {', '.join(run['labels']) or '-'}")
        for x in s["stops"]: p(f"      stop {clk(x['off'])} to {clk(x['on'])}: band {x['band_off']} -> {x['band_on']}, pushers dead {x['deaths_push']}, pit NPCs {x['pit_alive']}")
    for pl in g["plays"]: p(f"    play {pl['play']} {pl['team']} {clk(pl['t0'])}-{clk(pl['t1'])} kind {pl['kind']} lord line {pl['lord']}: {pl['scenario'][:120]}")
    if r.startswith("029c0e7c"):
        for tg in g["teams"]:
            p(f"    tell, {tg}'s players in the other's base, hits by 30 s [pit NPCs, Lord, players]: " + "; ".join(f"{clk(int(w))} {v}" for w, v in g["tell"][tg].items()))
            p(f"    {tg}'s first hit on a pit NPC from 15:00, standing on the other's side: {clk(g['tell'][tg + '_first_pit_hit']) if g['tell'][tg + '_first_pit_hit'] else '-'}")
open(os.path.join(out, "print.txt"), "w", encoding="utf-8").write("\n".join(L))
print("\n".join(L))
