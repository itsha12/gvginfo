"""Fights as a record, its first two parts (round 12, PLAN 8 item 6; R-1213, R-1204). Stored on the match (`facts3.add`, key "fight_record"),
read by no play (R-496).

  away     a runner's true seconds away: each stretch in which a player is away running as the numbers read it (`Moments._running`: going back for the
           flag from his set-off, at the spawn, carrying, then his walk back from the cap until he is back in a fight with a team mate; not a man who holds
           the stand, R-1233; not once the split's own reading has him on a split or a defence). Count-3's fault was a run that lasts the life of the flag.
  wipes    every stretch in which nobody of a team is alive: its first second, the first second one is up again (the match's end if never).
Players are stored by role name under their team's tag. The fight itself (the kind of game each second, one fight a kind) was tried and dropped at its
stop (two of his four tests of R-1204 failed, 18 December; the try is in the build's notes). The reading was written down before it was run (r12-fight-record-scripts/READING.md) and not tuned after."""
NOTE = ("R-1213's fights, first two parts: `away`, every stretch a player is away running as the numbers read it (`Moments._running`), with what he "
        "was doing (going back, at the spawn, carrying, walking back) and how it ended; `wipes`, every stretch nobody of a team is alive. Read by no play (R-496).")


def _stretches(flags):
    """[(t0, t1)] of the True seconds of a list, both ends counted."""
    out, s = [], None
    for t, v in enumerate(flags):
        if v and s is None: s = t
        if not v and s is not None: out.append((s, t - 1)); s = None
    if s is not None: out.append((s, len(flags) - 1))
    return out


def away(M, last):
    """Item 1: {team tag: [{"who", "t0", "t1", "parts": [[doing, t0, t1]], "how"}]}, every second a player is away running (`_running`)."""
    fl = M.flagger_seconds()
    walks, lives = M.walk_backs(), M.flag_lives()
    out = {}
    for tm in M.st.teams:
        rows = []
        for a in M.st.players[tm]:
            on = [bool(M._running(a, tm, t)) for t in range(last + 1)]
            for t0, t1 in _stretches(on):
                parts = []
                for u in range(t0, t1 + 1):
                    x = fl[tm].get(u, {}).get(a)
                    doing = x[0] if x is not None else "walking back"
                    if parts and parts[-1][0] == doing and parts[-1][2] == u - 1: parts[-1][2] = u
                    else: parts.append([doing, u, u])
                w = next((w for w in walks if w["who"] == a and w["t0"] <= t1 < w["t1"] + 1), None)
                if parts[-1][0] == "walking back" and w is not None: how = w["how"]
                elif parts[-1][0] == "carrying" and any(L["team"] == tm and L["how"] == "captured" and t1 - 1 <= L["end"] <= t1 + 2 for L in lives): how = "captured"
                elif t1 >= last: how = "match over"
                elif any(t0 <= td <= t1 + 1 for td in M.st.death_times.get(a, ())): how = "died"
                else: how = "flag down or lost"
                rows.append({"who": M.m.roles[a], "t0": t0, "t1": t1, "parts": parts, "how": how})
        out[M.m.tag[tm]] = sorted(rows, key=lambda r: (r["t0"], r["who"]))
    return out


def wipes(M, last):
    """Item 2: [{"team", "t0", "t1", "left", "at_end"}], every stretch in which no player of a team is alive."""
    out = []
    for tm in M.st.teams:
        ids = list(M.st.players[tm])
        down = [not any(M.AL[a][min(t, M.T)] for a in ids) for t in range(last + 1)]
        for t0, t1 in _stretches(down):
            out.append({"team": M.m.tag[tm], "t0": t0, "t1": t1 + 1 if t1 < last else last, "left": last - t0, "at_end": t1 >= last})
    return sorted(out, key=lambda w: w["t0"])


def record(M):
    """What goes on the match's record: {"note", "away", "wipes"}."""
    last = int(min(M.over, M.T))
    return {"note": NOTE, "away": away(M, last), "wipes": wipes(M, last)}
