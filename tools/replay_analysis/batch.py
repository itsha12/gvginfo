"""Slow training, one batch at a time.

  python3 batch.py pick N [--seed S] [--months 2026-10,2026-11]
                                       choose N matches at random from the stored results that have no replay yet (a
                                       random pick keeps the model unbiased; Denning can add matches he wants) and
                                       append them to replays/requests.txt under a "# training batch" comment; pushing
                                       that file starts the "Fetch replays" workflow; --months limits the pool to
                                       those monthly match files
  python3 batch.py add                 once fetched: add every stored replay not yet trained on as the next batch in
                                       data/model/batches.json, and take every stored replay in (data/model/counted.json,
                                       R-901: until then a fetched replay is read by no run); then run learning.py
Picks come only from matches played on or after common.PICK_FROM; replays before common.TRAIN_FROM are never added.
Matches from the last day or so may not have replays on gvg.report yet; the workflow skips what it can't fetch."""
import datetime, glob, json, os, random, subprocess, sys
from common import REPO, PICK_FROM, counts

BATCHES = os.path.join(REPO, "data", "model", "batches.json")
COUNTED = os.path.join(REPO, "data", "model", "counted.json")
ABOUT = ("The stored replays a Train batch has taken in (R-901: fetching a match is not training on it). `common.replay_index` counts a stored replay only "
         "if it is listed here (and was played from the counting line on, with no henchman): one fetched since the last batch is read by no run, and is in "
         "no case, figure or benchmark, until `batch.py add` (the Train batch with \"add batch\" = yes) lists it. Written by nothing else.")
REQ = os.path.join(REPO, "replays", "requests.txt")


def stored():
    try: return set(json.loads(subprocess.check_output(["git", "-C", REPO, "show", "origin/replays:index.json"]))["matches"])
    except subprocess.CalledProcessError: return set()


def pick(n, seed=None, months=None):
    have = stored()
    req = open(REQ).read()
    files = glob.glob(os.path.join(REPO, "data", "matches", "2*.json"))
    if months: files = [f for f in files if os.path.basename(f)[:7] in months]
    pool = [r["id"] for f in files for r in json.load(open(f))
            if r["id"] not in have and r["id"] not in req and str(r.get("date", ""))[:10] >= PICK_FROM]
    rnd = random.Random(seed)
    chosen = rnd.sample(sorted(pool), min(n, len(pool)))
    with open(REQ, "a") as fh:
        fh.write(f"# training batch {datetime.date.today()} (random pick{' from ' + ', '.join(months) if months else ''})\n" + "".join(c + "\n" for c in chosen))
    return chosen


def add():
    b = json.load(open(BATCHES))
    done = {m for x in b["batches"] for m in x["matches"]}
    new = sorted(m for m in stored() - done if counts(m))      # nothing before common.TRAIN_FROM
    if new:
        b["batches"].append({"batch": len(b["batches"]), "added": str(datetime.date.today()), "matches": new})
        json.dump(b, open(BATCHES, "w"), indent=1)
    take_in()
    return new


def take_in():
    """Every stored replay listed as taken in (R-901): the one place a fetched match starts to count. Returns how many were added."""
    have = stored()
    if not have: return 0                                     # the replays branch could not be read: the list stays as it is
    old = set(json.load(open(COUNTED))["matches"]) if os.path.exists(COUNTED) else set()
    if have - old or not os.path.exists(COUNTED):
        json.dump({"about": ABOUT, "matches": sorted(old | have)}, open(COUNTED, "w"), indent=0)
    return len(have - old)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "pick":
        months = [m.strip() for m in a[a.index("--months") + 1].split(",") if m.strip()] if "--months" in a else None
        print(pick(int(a[1]), int(a[a.index("--seed") + 1]) if "--seed" in a else None, months))
    elif a and a[0] == "add":
        print(add())
    else:
        print(__doc__)
