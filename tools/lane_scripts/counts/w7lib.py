"""W7 labels, fixed before the count (read on routes.json). A run is a carry that ends in a cap, or in a drop with the runner dead
(the flag lost on the way); a carry put down by a living runner is a lift, counted apart. Its route is read from the pickup to the
cap or the death, over the seconds the runner is seen alive:
  THROUGH = some second with the other team's main team (R-335) within casting range (CAST_R 1250);
  ROUND   = every second farther than that.
Variant 'approach' leaves out the seconds the runner is at the stand or the greater stand (the cap itself is made there, where
their main team often stands); variants 'big', 'any2' and 'one' use the other team's largest group, any group of two or more, any
living player. Route words: the runner's places in order (doors, field, footies), each kept once."""
CAST_R = 1250
COL = {"main": 4, "big": 5, "any2": 6, "one": 7}
STANDISH = {"stand", "greater stand"}

def fmt(t):
    t = int(round(t)); sg = "-" if t < 0 else ""; t = abs(t); return f"{sg}{t // 60}:{t % 60:02d}"

HOME = {"pit", "base", "front door", "back door", "front footies", "back footies"}

def kind(c):
    """cap; killed (dropped, runner dead 1 to 3 s after); put down (alive, outside his own base: field, stand, greater stand, their
    ground); lift (alive, inside his own base, doors and footies included: a back-up flag or a flag moved about at home)."""
    if c["how"] == "flagstand_captured": return "cap"
    if c["died"]: return "killed"
    last = c["path"][-1] if c["path"] else None
    if last and not (last[1] in HOME and last[2] == last[3]): return "put down"
    return "lift"

def label(c, var="main", approach=False):
    rows = [r for r in c["path"] if r[COL[var]] is not None and not (approach and r[1] in STANDISH)]
    if not rows: return None, None, 0
    dmin = min(r[COL[var]] for r in rows)
    ins = [r for r in rows if r[COL[var]] <= CAST_R]
    return ("through" if ins else "round"), dmin, len(ins)

def route(c):
    seq = []
    for r in c["path"]:
        w = r[1] if r[2] is None else f"{r[1]} ({'own' if r[2] == r[3] else 'their'})"
        if not seq or seq[-1] != w: seq.append(w)
    return seq

def first_in(c, var="main"):
    for r in c["path"]:
        if r[COL[var]] is not None and r[COL[var]] <= CAST_R: return r[0], r[1]
    return None
