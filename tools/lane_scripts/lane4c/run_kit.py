"""Lane 4c: lane 4b's hypotheses-kit extractors, run unchanged over the games on the Lane pass.

    python3 run_kit.py <ids file> <out dir> <name,name,...>

Each name is a kit extractor in kit/ (kit/<name>.py, with `one((rid, out_dir))` writing out_dir/<rid>.json). Its engine path
(ENG, and REPO where it has one) is pointed at the run's checkout ($LANE_REPO). Extractors run in the order named; one's
games go to <tmp>/<base>_out (base = the name less "_ex"), and a later one's path constant ending in <base>_out is pointed
there (h5_ex reads h4_out). Writes <name>.json = {rid: the extractor's dict}; a game that
fails is kept as {"error": ...} (R-460).
"""
import importlib, json, os, shutil, sys, tempfile, time
HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(HERE, "kit")
sys.path.insert(0, KIT)
ids_file, out_dir, names = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
REPO = os.environ.get("LANE_REPO", os.getcwd())
ENG = os.path.join(REPO, "tools", "replay_analysis")
ids = [l.strip() for l in open(ids_file) if l.strip()]
tmp = tempfile.mkdtemp(prefix="kit_"); os.environ["KIT_TMP"] = tmp
for nm in names:
    mod = importlib.import_module(nm)
    mod.ENG = ENG
    if hasattr(mod, "REPO"): mod.REPO = REPO
    for k, v in list(vars(mod).items()):
        if not isinstance(v, str) or k in ("ENG", "REPO"): continue
        b = os.path.basename(v.replace("\\", "/"))
        if v.endswith("_out") and os.path.isdir(os.path.join(tmp, b)):    # a kit table made earlier in this run
            setattr(mod, k, os.path.join(tmp, b))
        elif ":" in v[:3] and b and os.path.exists(os.path.join(KIT, b)):  # a kit file named by its PC path (c31lib)
            setattr(mod, k, os.path.join(KIT, b))
    od = os.path.join(tmp, os.path.basename(nm)[:-3] + "_out" if nm.endswith("_ex") else nm + "_out"); os.makedirs(od, exist_ok=True)
    res, t0 = {}, time.time()
    for rid in ids:
        try:
            mod.one((rid, od))
            res[rid] = json.load(open(os.path.join(od, rid + ".json")))
        except Exception as e:
            res[rid] = {"error": f"{type(e).__name__}: {e}"}
        if "error" in res[rid]: print(os.environ.get("LANE_PART"), nm, rid, "ERROR", res[rid]["error"][:200], flush=True)
    os.chdir(HERE)
    json.dump(res, open(os.path.join(out_dir, nm + ".json"), "w"))
    print(os.environ.get("LANE_PART"), nm, len(res), "games", round(time.time() - t0), "s", flush=True)
shutil.rmtree(tmp, ignore_errors=True)
