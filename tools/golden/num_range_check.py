#!/usr/bin/env python3
"""The range of a difference between two groups of cases (`cases._num_range`, the 90% range over whole matches every report prints) as it is computed
now against the way it was first written, a list built match by match for every draw (the faster runs, R-902). The two must agree to the last digit:
the faster one draws the same matches and takes the same numbers in the same order.

    python3 tools/golden/num_range_check.py [rounds, default 300]

Made-up cases of every kind a report passes: fractions, whole numbers, yes or no, and mixes of them; matches with one group empty; few matches and
many; groups that are empty in some draws. Ends with an error at the first difference. Needs numpy; reads no file."""
import collections, os, random, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "replay_analysis"))
import cases


def first_written(C, f, g, n=400):
    by = collections.defaultdict(lambda: [[], []])
    for c in C:
        if f(c): by[c["rid"]][0].append(c["_y"])
        elif g(c): by[c["rid"]][1].append(c["_y"])
    rids = sorted(by); rng = np.random.default_rng(7)
    def diff(R):
        a = [y for r in R for y in by[r][0]]; b = [y for r in R for y in by[r][1]]
        return (np.mean(a) - np.mean(b)) if a and b else None
    d0 = diff(rids); bs = [x for x in (diff(list(rng.choice(rids, len(rids)))) for _ in range(n)) if x is not None]
    lo, hi = (np.percentile(bs, 5), np.percentile(bs, 95)) if bs else (None, None)
    return d0, lo, hi, sum(len(by[r][0]) for r in rids), sum(len(by[r][1]) for r in rids)


def same(x, y):
    if x is None or y is None: return x is None and y is None
    return type(x) is type(y) and (x == y or (x != x and y != y)) and np.float64(x).tobytes() == np.float64(y).tobytes()


if __name__ == "__main__":
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    rnd = random.Random(11)
    kinds = {"fractions": lambda: rnd.gauss(0, 7), "whole numbers": lambda: rnd.randint(-3, 3), "yes or no": lambda: rnd.random() < 0.3,
             "percent": lambda: 100.0 * (rnd.random() < 0.4), "fractions and whole numbers": lambda: rnd.choice((rnd.gauss(0, 1), rnd.randint(0, 2))),
             "numpy fractions": lambda: np.float64(rnd.random()), "numpy and plain": lambda: rnd.choice((np.float64(rnd.random()), rnd.random(), 1))}
    for i in range(rounds):
        name = list(kinds)[i % len(kinds)]; val = kinds[name]
        matches = [f"m{j:04d}" for j in range(rnd.choice((1, 2, 3, 8, 40, 82, 524)))]
        share, thin = rnd.choice((0.5, 0.1, 0.9)), rnd.choice((1.0, 1.0, 0.3, 0.05))
        C = [{"rid": rnd.choice(matches), "_y": val(), "a": rnd.random() < share, "b": rnd.random() < 0.8} for _ in range(rnd.choice((0, 1, 5, 60, 600, 5000)))]
        C = [c for c in C if rnd.random() < thin or c["rid"] < matches[len(matches) // 2]]          # some matches with few cases, some draws with a group empty
        f, g = (lambda c: c["a"]), (lambda c: c["b"]) if i % 2 else (lambda c: True)
        x, y = first_written(C, f, g), cases._num_range(C, f, g)
        if not (all(same(p, q) for p, q in zip(x[:3], y[:3])) and x[3:] == y[3:]):
            sys.exit(f"DIFFERENT (R-460) at round {i} ({name}, {len(matches)} matches, {len(C)} cases): first written {x}, now {y}")
    print(f"the range of a difference: {rounds} rounds of made-up cases, the same to the last digit as first written")
