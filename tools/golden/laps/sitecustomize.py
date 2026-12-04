# Laps for a long step (speed change 7, docs/fable/price-call-1.md Part 2): where a python3 step of the Train batch spends its seconds, without a
# print in the engine's own files (an edit to tools/replay_analysis/*.py changes the cache key; cases.py and model.py are other lanes' files).
#   GVG_LAPS=<file> PYTHONPATH=tools/golden/laps python3 <script> ...
# Python imports this file at start-up (it is a sitecustomize). A thread looks at the main thread once a second and notes the innermost function of
# the repository it is in; at the end the seconds in each function, and the chain of calls each was reached by, go to <file>, and every LAP_S
# seconds a line says where it is now. Nothing goes to the step's own output, so no log a gate or a record parses changes. Only the process started
# with GVG_LAPS samples: its pool workers inherit GVG_LAPS=- and do not.
import os

_OUT = os.environ.get("GVG_LAPS")
if _OUT and _OUT != "-":
    os.environ["GVG_LAPS"] = "-"
    import atexit, collections, sys, threading, time

    _REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))      # laps -> golden -> tools -> the repository
    _LAP_S = int(os.environ.get("GVG_LAPS_EVERY", "30"))
    _T0 = time.time()
    _main = threading.main_thread().ident
    _inner, _chain = collections.Counter(), collections.Counter()
    _lines = []

    def _where():
        f = sys._current_frames().get(_main)
        own = []
        while f is not None:
            c = f.f_code
            if c.co_filename.startswith(_REPO):      # the innermost with its line (a json.load or a library call shows as the line that made it)
                own.append(f"{os.path.relpath(c.co_filename, _REPO)}:{c.co_name}" + ("" if own else f":{f.f_lineno}"))
            f = f.f_back
        return own            # innermost first

    def _watch():
        n = 0
        while True:
            time.sleep(1)
            try:
                own = _where()
            except Exception:
                continue
            n += 1
            if own:
                _inner[own[0]] += 1
                _chain[" < ".join(own[:4])] += 1
            if n % _LAP_S == 0:
                _lines.append(f"[lap] {time.time() - _T0:6.0f} s  {(' < '.join(own[:3])) if own else '(outside the repository: start-up, a library or a wait)'}")

    def _write():
        try:
            total = max(1, sum(_inner.values()))
            with open(_OUT, "w") as fh:
                fh.write(f"{os.path.basename(sys.argv[0])}: {time.time() - _T0:.0f} s in all, {sum(_inner.values())} s seen inside the repository's code\n")
                fh.write("seconds in each function (innermost of the repository's own):\n")
                for k, v in _inner.most_common(12):
                    fh.write(f"  {v:6d} s {100 * v / total:5.1f}%  {k}\n")
                fh.write("by the chain of calls (innermost < its caller ...):\n")
                for k, v in _chain.most_common(8):
                    fh.write(f"  {v:6d} s  {k}\n")
                fh.write("\n".join(_lines) + ("\n" if _lines else ""))
        except Exception:
            pass

    threading.Thread(target=_watch, daemon=True).start()
    atexit.register(_write)
