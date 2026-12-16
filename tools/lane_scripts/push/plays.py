"""Job A (round 12): the engine's own plays, kept small: the splits, the pushes on a flagger and the flags, with who and when. Run: lane-pass.yml, games=dev."""
import sys, os, pickle, traceback
import jobs
from replaylib import Match
from state import GameState
from scoreboard import Scoreboard
from moments import Moments
KEEP = ('split', 'push flagger', 'flag', 'pinned', 'lord')


def flat(v, n=0):
    if isinstance(v, (str, int, float, bool, type(None))): return v
    if isinstance(v, (list, tuple, set)) and n < 4: return [flat(x, n + 1) for x in v]
    if isinstance(v, dict) and n < 4: return {str(k): flat(x, n + 1) for k, x in v.items()}
    return None


if __name__ == '__main__':
    out = {}; bad = 0
    for rid in [l.strip() for l in open(sys.argv[1]) if l.strip()]:
        try:
            st = GameState(Match.from_branch(rid)); M = Moments(st, Scoreboard(st)); P = jobs.plays(M, M.records())
            out[rid] = [{k: flat(v) for k, v in p.items() if k in ('play', 'side', 'team', 'tm', 't0', 't1', 'who', 'roles', 'ids', 'scenario', 'clear')} for p in P if p['play'] in KEEP]
        except Exception as e: out[rid] = dict(error=f'{type(e).__name__}: {e}'); bad += 1; traceback.print_exc()
        print(rid[:8], flush=True)
    os.makedirs(sys.argv[2], exist_ok=True); pickle.dump(out, open(os.path.join(sys.argv[2], 'plays.pkl'), 'wb'))
    if bad: sys.exit(f'{bad} games failed')
