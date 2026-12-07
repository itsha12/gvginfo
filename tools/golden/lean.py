"""The plays file as the gates read it (tools/golden/families.sh gates: review.py score, truths.py, digest.py).

The full run's plays file holds, beside the plays, one record a match (`flag_cost[rid]`). Two of its parts, the kill to make
(`kill_terms`, killrate.py) and each decision (`decisions`, decisions.py), are read by no play and by no gate (R-496), and
they are about a third of that record. Loaded whole, the file of round 5's trial (373 MB packed) outgrew the gates' machine.
So the gates drop those two parts as each match's record is parsed; everything a gate reads is loaded as before.

Only the match record holds `kill_terms`, which is how it is told: the list called `decisions` inside the decisions part
is never reached apart from it. A file with neither part loads exactly as `json.load` does.
"""
import json

LEFT_OUT = ("kill_terms", "decisions")


def _drop(d):
    if "kill_terms" in d:
        for k in LEFT_OUT: d.pop(k, None)
    return d


def load(path):
    with open(path) as f:
        return json.load(f, object_hook=_drop)
