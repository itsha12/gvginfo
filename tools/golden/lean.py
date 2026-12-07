"""The plays file as the gates read it (tools/golden/families.sh gates: review.py score, truths.py, digest.py).

The full run's plays file holds, beside the plays, one record a match (`flag_cost[rid]`), most of the file. Loaded whole,
the file of round 5's trial (3.3 GB, 373 MB packed) took 17 GB at its peak and outgrew the gates' machine (15 GB): the
gates job was shut down. The gates read six parts of that record and no other (counted on the development set, every gate
run with each part's reads tracked): the review key's records (`end_play`), the known truths' hand-offs (`flag_hands`) and
the digest's execution records and measures (`attempts`, `pressure`, `deaths`, `execution`). So as each match's record is
parsed the gates keep those six and drop the rest.

A gate that asks a record for a part left out stops by name (R-460): add the part to KEEP, never read it as missing.
The record is told by its `kill_terms` part, which every run since round 5 writes into it and nothing else holds; a file
without it loads exactly as `json.load` does.
"""
import json

KEEP = ("end_play", "flag_hands", "attempts", "pressure", "deaths", "execution")


class Record(dict):
    """A match's record with only the parts the gates read; asking for another stops loudly."""
    def _left(s, k):
        if k in s.left_out:
            raise LookupError(f"lean.py: the gates load the record without '{k}'; add it to lean.KEEP if a gate reads it (R-460)")
    def __getitem__(s, k): s._left(k); return dict.__getitem__(s, k)
    def get(s, k, d=None): s._left(k); return dict.get(s, k, d)
    def __contains__(s, k): s._left(k); return dict.__contains__(s, k)


def _keep(d):
    if "kill_terms" not in d: return d
    r = Record((k, v) for k, v in d.items() if k in KEEP)
    r.left_out = frozenset(k for k in d if k not in KEEP)
    return r


def load(path):
    with open(path) as f:
        return json.load(f, object_hook=_keep)
