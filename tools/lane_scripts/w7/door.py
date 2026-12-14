"""W7: the door a run leaves its own base by, by hall, and with their main team near at the pickup (local; python door.py <routes.json>). Formed after his calls were read: a count for Fable, not a fixed label."""
import json,os,sys,collections,subprocess,statistics
sys.path.insert(0,'tools/lane_scripts/w7');import lib
R=json.load(open(sys.argv[1]))
idx=json.loads(subprocess.check_output(["git","show","origin/replays:index.json"]))["matches"]
HOME=lib.HOME
def door(c):
    for w in lib.route(c):
        if w.endswith("(own)") and "door" in w: return w.split(" door")[0]
    return "none"
bymap=collections.defaultdict(collections.Counter); spot=collections.Counter(); out=collections.Counter()
for rid,g in R.items():
    for c in g.get("carries",[]):
        k=lib.kind(c)
        if k=="lift" or c["s"]<0 or not c["path"] or (g.get("over") or g["T"])-c["s"]<90 or c["alive0"][str(c["team"])]<=3: continue
        if k=="put down" and c["e"]-c["s"]<3: continue
        r0=c["path"][0]; inbase = r0[1] in HOME and r0[2]==r0[3]
        mp=idx[rid]["map"]; bymap[mp][door(c) if inbase else "picked up outside base"]+=1
        if inbase:
            near = r0[4] is not None and r0[4] <= 2500
            spot[(near, door(c))]+=1; out[(near,door(c),k)]+=1
for mp,c in sorted(bymap.items()): print(f"{mp:28} back {c['back']:4} front {c['front']:4} none {c['none']:4} outside {c['picked up outside base']:4}")
print("picked up in own base; their main team within 2500 at the pickup x door:")
for near in (True,False):
    for d in ("back","front","none"):
        n=spot[(near,d)]; print(f"  near={near!s:5} {d:5} {n:5}  capped {out[(near,d,'cap')]:5} killed {out[(near,d,'killed')]:4} put down {out[(near,d,'put down')]:4}")
