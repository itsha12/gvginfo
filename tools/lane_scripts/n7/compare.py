"""Lane N7, the comparison (round 10; Fable Analysis 67's go, batch-read-5 section 5). One pass over the counted games: the cases of items 1, 2, 4
and 5 labelled exactly as lane N7's count labelled them (the raw replay and its extras), with the outcomes named before any result was read.
Writes n7.json {rid: {"i1": [...], "i2": [...], "i4": [...], "i4p": [...], "i5": [...]}} or {rid: {"error": ...}} (R-460).

Input (LANE_INPUTS): n7_plays.json.gz, the compact extract of round 9's trial plays (run 49157416305): end, deaths, attempts (with the facts
kind), the monks' energy pools, kill_terms main stretches, the bulls and empathy triggers.
No engine reading is changed or called beyond common.monk_kind (R-698)."""
import bisect, collections, gzip, json, math, os, subprocess, sys, time
import common

REPO = os.environ.get("LANE_REPO", ".")
S = json.load(open(os.path.join(REPO, "data/skills.json"), encoding="utf-8")); S = S if isinstance(S, list) else S["skills"]
SK = {s["id"]: s for s in S}
TGS = json.load(open(os.path.join(REPO, "data/model/skill_tags.json"), encoding="utf-8"))["skills"]
TG = {int(k): v for k, v in TGS.items()}
INTR = {int(k) for k, v in TGS.items() if v.get("interrupt") and not v.get("not_interrupt")}
HAMMER = {s["id"] for s in S if s.get("attr") == "Hammer Mastery" and "Attack" in (s.get("type") or "")}
SHUT = {69: "Shatter Enchantment", 39: "Energy Surge", 42: "Energy Burn"}
AOS, BULL, INF = 2063, 332, 292
REACH = 1250
PL = json.load(gzip.open(os.path.join(os.environ["LANE_INPUTS"], "n7_plays.json.gz"), "rt"))
IDX = json.loads(subprocess.check_output(["git", "-C", REPO, "show", "origin/replays:index.json"]))["matches"]


def gz(path):
    return json.loads(gzip.decompress(subprocess.check_output(["git", "-C", REPO, "show", "origin/replays:" + path], stderr=subprocess.DEVNULL)))


def rech(x):
    try: return float((SK.get(x) or {}).get("recharge"))
    except (TypeError, ValueError): return 0.0


def cost(x):
    try: return float((SK.get(x) or {}).get("energy") or 0)
    except ValueError: return 0.0


class _M:
    def __init__(s, o):
        s.A = o["agents"]; s._sk = o["skills"]; s.o = o; s.tag = {}
    def sk(s, b): return s._sk.get(str(b))
    def nm(s, a): return s.A[a].get("n")
    def team(s, a): return s.A[a].get("team")


def game(rid):
    o = gz(IDX[rid]["file"])
    try: x = gz(IDX[rid]["file"].replace(".json.gz", ".x.json.gz"))
    except subprocess.CalledProcessError: x = {}
    p = PL[rid]
    A = o["agents"]; P = [i for i, a in enumerate(A) if a.get("player")]; Pset = set(P)
    tr = {}
    for i in P:
        t = o["tracks"].get(str(i))
        if t: tr[i] = (t["t"], t["x"], t["y"], t["st"], t["hp"])
    ev = [e[:5] for e in o["ev"] if e[1] in ("cs", "cf", "cx", "ca")]
    eff = [e for e in o["effects"] if e[3] == AOS]
    en = x.get("energy") or {}
    EN = dict(step=en.get("step"), start=en.get("start"), players={int(k): (v.get("lo"), v.get("hi")) for k, v in (en.get("players") or {}).items()})
    shim = _M(o); MK = {}
    def backline(a):
        if a not in MK:
            try: MK[a] = common.monk_kind(shim, a)
            except (SystemExit, ValueError): MK[a] = "unread"
        return MK[a] == "backline"
    def at(a, t10):
        q = tr.get(a)
        if not q: return None
        i = bisect.bisect_right(q[0], t10) - 1
        if i < 0: return None
        return q[1][i], q[2][i], q[3][i], q[4][i]
    def dist(a, b, t10):
        u, v = at(a, t10), at(b, t10)
        if not u or not v: return None
        return math.hypot(u[0] - v[0], u[1] - v[1])
    def alive(a, t10):
        u = at(a, t10); return u is not None and u[2] != "d"
    def energy(a, t10):
        if not EN["players"] or a not in EN["players"] or EN["step"] is None: return None, None
        lo, hi = EN["players"][a]; i = int((t10 - EN["start"]) // EN["step"])
        if lo is None or i < 0 or i >= len(lo): return None, None
        return lo[i], hi[i]
    # the engine's monk energy pool (plays), by the second
    def pool(a, t):
        v = p["pools"].get(str(a))
        if not v: return None
        _, st, step, pl = v
        if pl is None or st is None: return None
        i = int((t - st) // step)
        return pl[i] if 0 <= i < len(pl) else None
    MAIN = sorted(p["main"]); M0 = [m[0] for m in MAIN]
    def where(t):
        i = bisect.bisect_right(M0, t) - 1
        if i >= 0 and MAIN[i][0] <= t <= MAIN[i][1]: return "level" if MAIN[i][2] else "split"
        return "none"
    teams = (o["meta"].get("teams") or [])
    def tag(tm):
        if tm in (1, 2) and len(teams) == 2:
            g = teams[tm - 1]; return (g.get("tag") or g.get("name")) if isinstance(g, dict) else g
        return str(tm)
    DE = p["deaths"]
    def died(a, t0, t1): return any(d[1] == a and t0 < d[0] <= t1 for d in DE)
    def team_died(T, t0, t1): return sum(1 for d in DE if d[2] == T and t0 < d[0] <= t1)
    out = {}

    # ---------- item 1 (the count's c1.py, with the outcomes)
    U = collections.defaultdict(list)
    for e in ev:
        if e[1] in ("cs", "ca") and e[4] in INTR: U[(e[2], e[4])].append(e[0])
    def cast_end(i, e):
        for f in ev[i + 1:]:
            if f[2] == e[2] and f[1] in ("cf", "cx"): return f[1], f[0]
            if f[2] == e[2] and f[1] == "cs": return None, None
            if f[0] > e[0] + 60: return None, None
        return None, None
    def ready_list(T, c, t10, tc):
        rl = []
        for i in P:
            if A[i]["team"] != T: continue
            bar = [z for z in (A[i].get("bar") or []) if z in INTR]
            if not bar: continue
            u = at(i, t10)
            if not u or u[2] in ("d", "k"): continue
            dd = dist(i, c, t10)
            for z in bar:
                tg = TG.get(z, {}); cs = tg.get("cast_s") or 0
                need = cs + 0.2 + (0.2 if tg.get("kind") == "attack" and A[i].get("p") == "Ranger" else 0)
                if need > tc: continue
                last = [w for w in U.get((i, z), ()) if w < t10]
                if last and t10 - last[-1] < rech(z) * 10: continue
                lo, hi = energy(i, t10)
                if hi is not None and hi < cost(z): continue
                if dd is None or dd > REACH: continue
                rl.append((i, z, u[2]))
        return rl
    I1 = []
    for i, e in enumerate(ev):
        if e[1] != "cs" or e[4] not in SHUT: continue
        c, b = e[2], e[3]
        if b is None or c is None or c not in Pset or b not in Pset: continue
        T = A[b]["team"]
        if A[c]["team"] == T or not backline(b) or not alive(b, e[0]): continue
        how, t1 = cast_end(i, e)
        tc = (t1 - e[0]) / 10 if how == "cf" else TG[e[4]]["cast_s"]
        if how == "cf": tc = max(tc, 0.5)
        rl = ready_list(T, c, e[0], tc)
        hit = [z for z in o["interrupts"] if z[3] == c and z[4] == e[4] and e[0] - 2 <= z[0] <= (t1 or e[0] + 25) + 5]
        ours = [z for z in hit if z[1] is not None and z[1] < len(A) and A[z[1]].get("team") == T]
        t = e[0] / 10
        I1.append(dict(t=t, T=T, b=b, c=c, sk=e[4], how=how, ready=bool(rl), notbusy=any(r[2] != "c" for r in rl),
                       first_st=rl[0][2] if rl else None, intr=bool(hit), ours=bool(ours),
                       e0=pool(b, t), e10=pool(b, t + 10), dead15=died(b, t, t + 15), team15=team_died(T, t, t + 15), w=where(t)))
    out["i1"] = I1

    # ---------- item 2 (the count's c25.py item 2, with the outcomes)
    def carries(team, sk): return [i for i in P if A[i]["team"] == team and sk in (A[i].get("bar") or [])]
    def aos_on(tgt, t10): return any(f[5] == tgt and f[0] is not None and f[0] <= t10 and (f[1] is None or t10 < f[1]) for f in eff)
    I2 = []; last = {}
    for e in ev:
        if e[1] != "cs" or e[4] not in HAMMER: continue
        h, b = e[2], e[3]
        if b is None or h not in Pset or b not in Pset or A[h]["team"] == A[b]["team"] or not backline(b): continue
        k = (h, b); prev = last.get(k); last[k] = e[0]
        if prev is not None and e[0] - prev < 200: continue
        if not alive(b, e[0]): continue
        T = A[b]["team"]
        oth = [i for i in carries(T, AOS) if i != b]
        def aos_ready(i):
            lastc = [f[0] for f in ev if f[1] == "cs" and f[2] == i and f[4] == AOS and f[0] < e[0]]
            hi = energy(i, e[0])[1]
            return (not lastc or e[0] - lastc[-1] >= rech(AOS) * 10) and (hi is None or hi >= cost(AOS))
        inr = [i for i in oth if alive(i, e[0]) and (at(i, e[0]) or (0, 0, ""))[2] != "k" and (dist(i, b, e[0]) or 9e9) <= REACH and aos_ready(i)]
        t = e[0] / 10
        kd20 = sum(1 for z in o["knockdowns"] if z[2] == b and e[0] < z[0] <= e[0] + 200 and z[1] is not None and z[1] < len(A) and A[z[1]].get("team") != T)
        land5 = any(f[5] == b and f[0] is not None and e[0] < f[0] <= e[0] + 50 for f in eff)
        I2.append(dict(t=t, T=T, b=b, h=h, sk=e[4], up=aos_on(b, e[0]), carried=bool(oth), inreach=bool(inr),
                       kd20=kd20, dead20=died(b, t, t + 20), land5=land5, w=where(t)))
    out["i2"] = I2

    # ---------- item 4 (the count's c25.py item 4, with the outcomes)
    end = (p["end"] or 0) * 10
    I4 = []
    for z in o["knockdowns"]:
        t10, src, tgt, sk = z
        if tgt not in Pset or src not in Pset or A[src]["team"] == A[tgt]["team"]: continue
        if t10 < 0 or t10 > end - 30: continue
        T = A[tgt]["team"]; t = t10 / 10
        att3 = sum(1 for a in p["att"] if a[2] == tgt and a[1] == 3 - T and t <= a[0] <= t + 3)
        I4.append(dict(t=t, T=T, x=tgt, sk=sk, bull=sk == BULL, monk=backline(tgt), att3=att3, w=where(t)))
    out["i4"] = I4
    bulls = collections.Counter(z[2] for z in o["knockdowns"] if z[3] == BULL and z[2] in Pset)
    emp = collections.Counter(); empn = collections.Counter()
    for tt in p["trig"]:
        if tt[2] == "empathy": emp[tt[1]] += 1; empn[tt[1]] += tt[3] or 0
    out["i4p"] = [dict(a=i, n=A[i].get("n"), tag=tag(A[i]["team"]), p=A[i].get("p"), s=A[i].get("s"), slot=A[i].get("slot"), min=(p["end"] or 0) / 60,
                       bull=bulls.get(i, 0), emp=emp.get(i, 0), emph=empn.get(i, 0)) for i in P if A[i].get("team") in (1, 2)]

    # ---------- item 5 (the count's c25.py item 5, with the outcomes)
    I5 = []
    for a in p["att"]:
        ta, tm, x0, killed, s, in1, fk = a
        if x0 is None or x0 not in Pset: continue
        T = 3 - tm; t10 = int(ta * 10)
        for m in carries(T, INF):
            if m == x0 or not alive(m, t10): continue
            dd = dist(m, x0, t10)
            if dd is None or dd > REACH: continue
            lo, hi = energy(m, t10)
            if hi is not None and hi < 10: continue
            if at(m, t10)[2] == "k": continue
            met = any(e[1] == "cs" and e[2] == m and e[4] == INF and e[3] == x0 and t10 - 10 <= e[0] <= t10 + 30 for e in ev)
            I5.append(dict(t=ta, T=T, x=x0, m=m, who=A[m].get("n"), tag=tag(T), slot=A[m].get("slot"), fk=fk, in1=in1, killed=killed, met=met, w=where(ta)))
    out["i5"] = I5
    return out


if __name__ == "__main__":
    ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
    res, t0 = {}, time.time()
    for rid in ids:
        if rid not in PL: res[rid] = {"error": "not in round 9's trial plays (n7_plays.json.gz)"}; continue
        try: res[rid] = game(rid)
        except Exception as e: res[rid] = {"error": f"{type(e).__name__}: {e}"}
        print(os.environ.get("LANE_PART"), rid, round(time.time() - t0), flush=True)
    json.dump(res, open(os.path.join(sys.argv[2], "n7.json"), "w"))
