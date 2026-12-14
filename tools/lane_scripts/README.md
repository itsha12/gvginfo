# Lane scripts

A lane's own pass over many games runs on GitHub, never on Denning's PC: `.github/workflows/lane-pass.yml` (docs/ENGINE_NOTES.md
section 9). Each lane keeps its script here, in a folder of its own. Never under `tools/replay_analysis/`: every file there is in
the engine's cache key, and a script there would rebuild the cache.

The contract: `python3 <script> <ids file> <out dir> [args]`, run from the engine's checkout with `tools/replay_analysis` on the
path. The ids file holds this worker's games, one report id a line; the script writes its outputs (any files) into the out dir.
`LANE_INPUTS` is the folder of the input files, `LANE_PART` the worker's name, `LANE_REPO` the engine's checkout. Load a game with
`replaylib.Match.from_branch(rid)`. Write one dict by game id: the run joins every `.json` and `.pkl` of the same name across the
workers into `merged/`. A game that fails goes in as `{"error": ...}`, never left out (R-460).

    gh workflow run lane-pass.yml --ref <branch> -f script=tools/lane_scripts/<lane>/<script>.py -f games=counted
    gh run list --workflow lane-pass.yml -L 1          # the run id
    gh run view <run id>                               # the summary
    gh run download <run id> -n lane-pass -D <folder>   # merged/, parts/, logs/, summary.md

`example/places.py` is the smallest one (the run's test).
