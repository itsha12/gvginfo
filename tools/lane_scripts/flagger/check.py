"""Round 12, job M1: the flagger by the second against the record, a game at a time. python3 check.py <ids file> <out dir>"""
import collections, json, os, sys
from replaylib import Match
from state import GameState
from moments import Moments, SPAWN_R, d

f = lambda t: "-" if t is None else f"{int(t) // 60}:{int(t) % 60:02d}"


def game(rid):
    M = Moments(GameState(Match.from_branch(rid))); m = M.m
    n, ex = collections.Counter(), []
    F, RS, lives0 = M.flagger_seconds(), M.run_starts(), M.flag_lives()
    last = min(int(M.over), M.T)
    say = lambda k, tm, who, t, more="": ex.append([k, m.tag[tm], who, f(t), more])
    per = {}
    for tm in M.st.teams:
        lives = [L for L in lives0 if L["team"] == tm]; runs = {(r["a"], r["pickup"]): r for r in RS if r["tm"] == tm}
        n["team-seconds"] += last + 1; n["team-seconds with a flagger"] += len(F[tm])
        per[m.tag[tm]] = {"flagger s": len(F[tm]), "carry s": sum(any(v[0] == "carrying" for v in x.values()) for x in F[tm].values()), "flags": len(lives), "capped": sum(L["how"] == "captured" for L in lives)}
        fetch = collections.defaultdict(set)              # seconds some pickup at the spawn is being fetched for
        for L in lives:
            for c in L["carries"]:
                if c[1] < 2: n["in hand from before the gates"] += c[1] < 2; continue
                if c[1] > last: n["pickups after the match"] += 1; continue
                a, tp, e = c[0], min(max(int(c[1]), 0), M.T), min(int(M.carry_to(c, [L])), last)
                miss = [u for u in range(tp + 1, e + 1) if a not in F[tm].get(u, {})]
                if miss: n["GAP in a carry"] += 1; say("GAP in a carry", tm, m.roles[a], miss[0])
                if not (M.P[a][tp] and d(M.P[a][tp], M.spawn[tm]) < SPAWN_R): n["pickups away from the spawn"] += 1; continue
                n["pickups at the spawn"] += 1
                brief = a not in L["serious"]
                r = runs.get((a, tp)); rs = r is not None and any(x[0] == a and x[1] == c[1] for x in r["carries"])
                n["pickups at the spawn: " + ("in the run record" if rs else "brief, not in the run record" if brief else "serious, not in the run record")] += 1
                wh = M._walk_home(L, c, lives0); s = wh[2]
                if tp - wh[5] >= 10: s = min(s, wh[5])
                if rs:                                    # the run record's own second, read here apart from the fact
                    want = r["set_off"] if r["set_off"] is not None else r["waited"] if r["waited"] is not None else s      # neither: the run record holds no start, and the walk reading's own stands
                    n["   run record: " + ("set off" if r["set_off"] is not None else "waited" if r["waited"] is not None else "a short walk, neither set off nor waited")] += 1
                    if r["waited_back"]: n["   waited back since the gates"] += 1; say("waited back since the gates", tm, m.roles[a], tp, f"fact from {f(min(u for u, v in F[tm].items() if a in v))}")
                    after = [u for u in range(e + 1, min(tp + 60, last) + 1) if a not in F[tm].get(u, {})]      # the numbers' reading keeps him a runner for 60 s after the pickup; the fact has him no flagger once the flag has left his hand
                    n["seconds within 60 of a pickup, the flag out of his hand, no flagger in the fact"] += len(after)
                    bad = [u for u in range(e + 1, min(tp + 60, last) + 1) if F[tm].get(u, {}).get(a, ("", 0))[1] == c[1] and a in F[tm].get(u, {})]
                    n["seconds the fact still has him on a pickup whose carry has ended"] += len(bad)
                    if s > want: say("LATER than the run record", tm, m.roles[a], tp); n["LATER than the run record"] += 1
                    s = min(s, want)
                elif not brief: say("serious, not in the run record", tm, m.roles[a], tp, f"from {f(s)}")
                miss = [u for u in range(s, e + 1) if a not in F[tm].get(u, {})]
                n["GAP from set-off to the end of the carry" if miss else "no gap from set-off to the end of the carry"] += 1
                if miss: say("GAP from set-off", tm, m.roles[a], miss[0], f"pickup {f(tp)}")
                if tp - s > 60: n["pickup more than 60 s after the start"] += 1; say("more than 60 s before the pickup", tm, m.roles[a], tp, f"from {f(s)}")
        st = None
        for u in range(last + 2):                         # two at once
            w = frozenset(F[tm].get(u, {})) if len(F[tm].get(u, {})) > 1 else None
            if w == (st[0] if st else None): continue
            if st:
                t0 = st[1]; C = [(L, c) for L in lives for c in L["carries"] if c[1] <= u - 1 and M.carry_to(c, [L]) >= t0]
                how = "nobody carrying, both going for it" if not C else (lambda L: L["form"] if L["how"] == "captured" else L["how"] or "the flag's life open")(C[0][0])
                n["two at once: " + how] += 1; n["two at once, seconds: " + how] += u - t0
                if len(st[0]) > 2: n["three at once"] += 1
                if not how.startswith("double"):           # why two, off a double run: what the one who goes is going for, and how the flag in hand ended
                    v0 = [(a, F[tm][u - 1][a]) for a in st[0] if a in F[tm].get(u - 1, {})]
                    go = [(a, p) for a, (k, p) in v0 if k != "carrying"]
                    for a, p in go[:1]:
                        L2 = next(L for L in lives if any(x[1] == p for x in L["carries"])); L1 = C[0][0] if C else None
                        why = ("the same flag, two players there for it" if L2 is L1 else "a brief pickup" if a not in L2["serious"] else "the next flag, gone back before their own cap" if L1 is not None and L1["how"] == "captured"
                               else "the next flag, gone back before theirs was returned" if L1 is not None and L1["how"] == "returned" else "other")
                        n["two off a double run: " + why] += 1; n["two off a double run, seconds: " + why] += u - t0
                        say("why two: " + why, tm, m.roles[a], t0, f"to {f(u - 1)}, pickup {f(p)}")
                if not how.startswith("double"): say("two at once: " + how, tm, ", ".join(sorted(m.roles[a] for a in st[0])), t0, f"to {f(u - 1)}")
            st = (w, u) if w else None
        for u, v in F[tm].items():
            for a, (k, p) in v.items():
                n["player-seconds " + k] += 1
                if not M.AL[a][u]: n["dead while " + k] += 1; say("dead while " + k, tm, m.roles[a], u)
        for u in range(last + 1):
            for a in M.st.players[tm]:
                if M.AL[a][u] and d(M.P[a][u], M.spawn[tm]) < SPAWN_R:
                    n["player-seconds within 800 of his own spawn"] += 1
                    n["player-seconds within 800 of his own spawn: " + ("a flagger" if a in F[tm].get(u, {}) else "no flagger")] += 1
    return {"teams": " v ".join(m.tag[t] for t in M.st.teams), "minutes": round(last / 60, 1), "n": dict(n), "per": per, "ex": ex, "rows": M.flagger_stretches()}


if __name__ == "__main__":
    out = {}
    for rid in open(sys.argv[1]).read().split():
        try: out[rid] = game(rid)
        except Exception as e: out[rid] = {"error": f"{type(e).__name__}: {e}"}
    json.dump(out, open(os.path.join(sys.argv[2], "flagger.json"), "w", encoding="utf8"), ensure_ascii=False)
