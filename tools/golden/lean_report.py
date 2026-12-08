"""One of cases.py's reports on the plays file without the record parts no report reads, with cases.py itself unchanged.

  python3 tools/golden/lean_report.py <the arguments cases.py takes>        e.g. lean_report.py splits /tmp/families/plays.json --json out.json

The full run's plays file (3.3 GB of text) holds, beside the plays, one record a match (`flag_cost[rid]`); loaded whole it takes about 17 GB, and
every report held that at once on a 16 GB machine: runners starved and lost contact (round 5 on 3.13, and the Python 3.14 switch's trials
47990368511, 48062274266, 48080881612, 48098110475). The three largest parts of a record are read by no report: `state` (round 4's state each
second), `kill_terms` and `decisions` (round 5's records), about half the records' text. So `json.load` is made to drop them as each record is
parsed, and cases.py runs as it does from the command line. Every report reads a record's parts by name (`fc.get(...)`, `fc[...]`, `... in fc`):
one that asks for a dropped part stops by name (R-460), never reads it as missing. Add the part to KEEP_TOO if a report starts reading it.

`tools/golden/lean.py` does the same for the gates (keeping only what they read); coverage.py walks every part of a record, so it reads the file whole.
The test of the change: each report's file the same as when it read the file whole.
"""
import json, os, runpy, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.join(os.path.dirname(HERE), "replay_analysis")
sys.path.insert(0, HERE)
import lean  # noqa: E402  (tools/golden/lean.py: the gates' lean load, whose record this one follows)

DROP = ("state", "kill_terms", "decisions")
KEEP_TOO = ()                         # a part of DROP a report has started to read


class Record(lean.Record):
    """A match's record without the parts in DROP; asking for one stops loudly."""
    def _left(s, k):
        if k in s.left_out:
            raise LookupError(f"lean_report.py: the reports load the record without '{k}'; add it to KEEP_TOO if a report reads it (R-460)")


def _drop(d):
    if not isinstance(d, dict) or "kill_terms" not in d: return d       # a record is told by its kill_terms part, as in lean.py
    out = frozenset(k for k in DROP if k in d and k not in KEEP_TOO)
    r = Record((k, v) for k, v in d.items() if k not in out)
    r.left_out = out
    return r


_json_load = json.load


def _load(f, **kw):
    hook = kw.pop("object_hook", None)
    return _json_load(f, object_hook=(lambda d: _drop(hook(d))) if hook else _drop, **kw)


if __name__ == "__main__":
    json.load = _load
    # cases.py sees the path it sees from the command line: tools/golden/ is taken off (its lineup.py would hide the engine's)
    sys.path[:] = [ENGINE] + [p for p in sys.path if os.path.abspath(p or ".") != HERE]
    sys.argv = [os.path.join(ENGINE, "cases.py")] + sys.argv[1:]
    runpy.run_path(sys.argv[0], run_name="__main__")
