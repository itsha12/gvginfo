"""Each decision read by what it did to the numbers (round 5, item 12; R-1084; brief-r5-12, Fable Analysis 27's digest of the second batch,
7 December 2026, section 5). A stored record only: no play reads it, and no play's job, call or result changes (R-496). This is the reading's own module.

Denning (7 December): "we just need to make sure the decisions that create these situations (flags, splits, etc.) are shown because a fundamental
underpinning of most of these decisions are to get to the ratios we want in order to kill." So the unit is the decision, not the moment: for each one
the record says what it did to the bodies and the ratio, for how long, what it bought elsewhere, and what this team got.

    record(M, rid, S, job_stretch=None) -> {"decisions": [...], "cells": [...]}   called by `moments.round4` behind `R5_RECORDS["decisions"]`;
                                           `cells` holds each terms cell of item 11 once, the fights' `terms_s` keys are its indices
    could_run(M, tm, t)                 -> R-1014's three tests at second t, the engine's function (Fable Analysis 27, section 4)

The kinds (Fable Analysis 27's four answers, section 5):
  flag run             the runner's set-off (R-546; the pickup where no set-off is read, said in `set_off_read`) to the last serious carrier back with
                       his main team, or on another errand of the stored state (a split or defending), for R-350's 12 s, or dead (`back_how`; step L mend 4); a runner who sets
                       off again first ends it at that set-off. Fields: our cap before it and the wait from it in seconds, to the set-off and to the pickup
                       (`set_off_to_pickup_s`: R-546's clock is not moved, the pickup is stored beside it, step L mend 2) (the run again after our cap is
                       this one record with both clocks, answer 2); the flag held in hand at the stand by the stand's holder (`held_at_stand`: seconds,
                       the carrier and his kind, R-1086; a field on the run, answer 3)
                       (`ways`, round 11 item 3: the door the flag left by and the door its carrier came home by, and on Druid's Isle, Isle of Jade and
                       Imperial Isle the way it was run, `ways.run_ways`; R-1196, R-1198)
                       (`landed`: every snare and knockdown of the other team that landed on its runners, where, who landed it and on whom, round 11 item 5, R-1193)
                       (`home_carries`: every serious carry the engine reads as a part-run, R-535, or held at home, R-576, with where it lies, round 10 8a)
  flag carried at home round 10 item 8a: a flag life whose every serious carry is read as a part-run (R-535) or held at home (R-576): no flag run, no
                       double run, no end to an "after our cap" wait; stored with its reason (`why`), carriers and seconds (R-460)
  double run           R-1078: the second runner's set-off to both back (the capper of the life before and this runner); his pickup beside the set-off;
                       `by_home`, R-1210: resed at his base or home from a split (`home_from`), and the flag taken up sooner than the capper could have
  after our cap        one decision a cap of the team (answer 2, and digest 3's first change: no "stay" class cut by a label): from the cap to our next
                       set-off, else our next cap, else the match's end (R-1099: the wait runs from when a team stops running until its next run; step L
                       mend 1); the lead passing zero, its own deaths and the boosts in it are stored inside (`inside`), never an end; the wait to our
                       set-off and to that run's pickup in seconds (negative for a double run); `held_s`, the seconds in it that meet C1b of
                       brief-r5-counts (kept as seconds); R-1014 at the cap (`could_not` where it fails, with why). Readings choose their lengths and
                       show the spread
  flag on the ground   our flag lying on the ground after our cap, ahead, nobody of ours going for it (answer 4): where it lies and who dropped it
  lone player out      a split record of one player who hits no NPC and trades no damage (`solo` "other", R-381: not splitting): off the split list,
                       stored with its reason and who went to meet him (`met_by`), no "answer to a split" of its own
  split                its first member's `left` to the split play's end (round 10 item 3: its players home or with their main team, or the main
                       team come to them; `jobs.split_plays`' `_split_end`), or the record's end where no split play is told; `end` says which, with
                       the attempt's own end and the play's told stretches; `players` everyone ever on it, `stretches` who was on it when, from the
                       groups (step L mend 5)
                       (`ways`, round 11 item 3: each player's way in and his way back to his main team, `ways.split_ways`; R-1195, R-1196)
  answer to a split    the first answerer's first second defending this split (the record's answer from its told second, `facts3.split_answer`'s
                       from its arrival; another split's defence is not read, round 10 item 2a), or the split's arrival with nobody sent; one that starts
                       before the told second keeps it and says so (`stood_on_their_ground_before_told`); answerers never read defending this split
                       are "not read" with that reason; stored in halves: nobody, a monk, a
                       damage dealer, more. Who is "the split" where both teams have players out is not settled (item 10): the other team's overlapping
                       splits are named with item 10's three tells, and nothing is called
  flag in a fight      R-1085: a carrier whose flag is "carried" in a group that holds enemy players, to the cap, the hand-off, the drop, or his leaving.
                       Three branches, each a trade, none a fault: carried in, handed off, dropped; with the carrier's kind and the ratio the carry made.
                       A put-down taken up by a team mate as the same run (`Moments.handed_on`) is handed off, however short the lie (step L mend 3).
                       Round 11, item 5: whether he brought it in or took it up there (`brought`), the seconds a hand-off was open and to whom
                       (`handoff_open`), and what became of a flag he put down (`put_down`)
  flag dropped to answer a split
                       round 11, item 5 (R-923; `_dropped_for_split`): whose drop, how long it lay, whether it was lost, and the split he goes to;
                       ids after every other kind's. Identified only
  push on their runner, res in the field, collapse
                       round 9, R9-3c: taken as they are from the "push flagger" play, H33's res facts on the deaths and the defender's split play
                       called a collapse (`_joined`); ids after the other kinds', so no earlier id moves

What teams usually got (round 9, R9-3b), `usual`, stored and read by no play (R-496, R-1046): on every "after our cap", TA's sizes in its cell (their
flag on its way at our cap, by H29's spot `tested.flag_runs`, or not), with TA's choice and whether the cap is outside TA's pool; on every answer to a
split of two or three past the opening, TB's size for the answer with its verdict. Both quoted from docs/fable/RESULTS.md, never recomputed.

Five held results (R-1183, round 10, item 12), `held_results`, stored and read by no play (R-496): H9 and H32 on every push on their runner, H30 on
every flag run, H56 on every answer to a split, T10 on every split (a cost, not a choice). Sizes only, quoted from docs/fable/RESULTS.md as filed and
as R-1183 words them; no verdict, no win chance; the spot inside the kind is not read on the decision (no new reading).

Every decision: id, team, kind, t0, t1, players, link; `kills_ahead` at its start (digest 3: behind or level, 1 to 3 up, 4 or more up); `numbers`
(who is away: final; a runner counts away once he has left his team, r5-runs' item 4; with the first death and the deaths each way after it) and `before` (the same over the 30 s before); `fights` (the fight
terms of item 11's record over the window, each side: on the old groups); `elsewhere` (the tally and gaining at start and end, NPCs, boosts); `band`
(each side's lower backline monk in its main team at start and end, as item 11 reads it); `could_run` (R-1014 at the start); `prev` (the decision before it of the same kind by the same team);
`overlaps` (every other decision of the same team whose window meets it, named: the whole window is carried, nothing is shared out, answer 1);
`no_kill` (the job-stretch records over the window, the link only, R-1084). The usual kills on those terms are not stored here: they need item 11's
table over the counted matches (read by folds); the seconds on each set of terms are stored so the table pass can price them."""
import collections, math, statistics
import ways
from common import monk_kind, weapon_character, BOOST_EVERY, SPLIT_STEP, FIGHT_RANGE, FIGHT_CLOSE, SPLIT_GAP_S, SPLIT_KINDS, PUSHFLAG_GAP_S
from energy import pool_band

JOIN = 12            # R-350: a player counts in a fight after 12 s in it; a runner is back once with his main team that long
TA_LEFT_S = 240      # TA's pool: 240 s or more of the match left at the cap (docs/opus/hypotheses-14.md section 2; the size is marked, never recomputed)
TB_OPENING_S = 40    # TB's sizes of record are without the splits that arrive before 0:40 (docs/fable/RESULTS.md, batch 4)
TB_LEFT_S = 90       # TB's pool reads the 90 s after the answer: under 90 s left is outside it (the kit's `left_s` test, hyp-r4 tb4.py)
BEFORE_S = 30        # the 30 s before the start (brief-r5-12, record 3)
OLD_GROUPS = "on the old groups (Moments.fights; item 9 rebuilds them)"
LINK = "https://gvg.report/report/{rid}#map"
RESULTS = "docs/fable/RESULTS.md"
TA_SOURCE = RESULTS + ", batches 2 and 3, TA (13 December; Fable Analysis 51's read 1, section 1)"
TA_CELLS = {      # R9-3b: TA's sizes for running again against staying, in its two cells, as filed (quoted, never recomputed). Staying against running again.
    "their flag on its way": {
        "verdict": "run again: holds",
        "size": {"kills in the minute": 0.24, "own deaths in the minute": 0.48, "their boosts": "a fifth of a boost more"},
        "held": "fight state held on half; numbers, minute, kills ahead and the lead at the cap held",
        "count": "1,223 runs or double runs against 374 stays",
        "quote": "Their flag on its way at our cap (H29's spot; 1,223 runs or double runs against 374 stays). Staying buys about a quarter of a kill "
                 "in the minute (0.24, fight state held on half) and costs about half a player (0.48), and they get a fifth of a boost more. Run again: "
                 "holds, more strongly than filed."},
    "their flag not on its way": {
        "verdict": "a trade",
        "size": {"kills in the minute": 0.34, "own deaths in the minute": 0.23, "our caps at two minutes": -0.18,
                 "flag lead at two minutes, s": -20, "flag lead at four minutes, s": -8},
        "held": "numbers, minute, kills ahead and the lead at the cap held",
        "count": "2,037 against 1,679",
        "quote": "Their flag not on its way (2,037 against 1,679). Staying buys about a third of a kill (0.34) and costs about a quarter of a player "
                 "(0.23): roughly level in bodies. What it costs is flags: 0.18 of a cap and 20 s of flag lead at two minutes, 8 s at four. So here \"no "
                 "rush to run again\" is not contradicted on kills and deaths; the price is flag advantage, most of it gone by four minutes."}}
TB_SOURCE = RESULTS + ", batch 4, who answers a split of two or three, without opening splits (13 December; Fable Analysis 53's read 1, section 1)"
TB_ANSWERS = {    # R9-3b: pit NPCs lost in 90 s against sending as many or more, as filed (quoted, never recomputed)
    "nobody": {"size": 0.52, "verdict": "holds", "stands": "numbers held; fight state held (+0.38, on half); inside one match (+0.58)",
               "quote": "| nobody (152) | +0.52 | numbers held; fight state held (+0.38, on half); inside one match (+0.58) | **holds** |"},
    "fewer than came, two or more": {"size": 0.25, "verdict": "leans", "stands": "numbers held; fight state held (+0.23, on half); inside one match +0.27, under shuffled labels",
               "quote": "| fewer than came, two or more (134) | +0.25 | numbers held; fight state held (+0.23, on half); inside one match +0.27, under shuffled labels | **leans** (batch 2 said holds) |"},
    "the 8 Monk alone": {"size": 0.32, "verdict": "leans", "stands": "numbers held only",
               "quote": "| the 8 Monk alone (93) | +0.32 | numbers held only | **leans** |"},
    "one other player alone": {"size": 0.29, "verdict": "leans", "stands": "numbers held only",
               "quote": "| one other player alone (91) | +0.29 | numbers held only | **leans** |"}}
HELD_SOURCE = (RESULTS + ", batch 8, the held rows on round 9 (lane 4b, main at 7540495f; 1,007 games); stored by R-1183 (14 December, his "
               "'Round 10'; batch read 5, section 8)")
HELD_NOTE = ("what teams usually got in the 1,007 games, as filed (R-1183): stored beside every decision of its kind, sizes only; no wording, no verdict, "
             "no win chance, read by no play until he says the kind is ready (R-496); a reading, not advice (R-904). The spot inside the kind is not read "
             "on the decision (no new reading)")
HELD = {          # R-1183 (round 10, item 12): five held results, sizes as filed (quoted, never recomputed), by the kind of decision they sit beside
    "push on their runner": [
        {"test": "H9", "spot": "holding the stand while up, as their runner sets off: going out to meet him against staying",
         "size": {"their flag in, points": -23.9, "their flag in, 90% range": [-37.8, -10.9], "cost two minutes on": "none seen"},
         "count": "74 against 93",
         "quote": "holding the stand while up as their runner sets off, going out to meet him stopped his flag about 24 points more often, with no "
                  "cost seen two minutes on (74 against 93)",
         "filed": "H9: their flag in -23.9 points (-37.8 to -10.9), 74 against 93; returned +21.6."},
        {"test": "H32", "spot": "our runner pushed by theirs: helpers sent to him, one or two (and three or more) against none",
         "size": {"one or two: the runner dead, points": -7, "one or two: his flag in, points": 8,
                  "three or more": "a helper lost for no more flags"},
         "count": "367 against 731",
         "quote": "our runner pushed by theirs, one or two helpers, 7 points fewer deaths and 8 more flags in, three or more lost a helper for no "
                  "more flags (367 against 731)",
         "filed": "H32: one or two helpers against none, 367 against 731 held (raw 383 against 967; 1,552 pushes in 569 matches). Stands."}],
    "flag run": [
        {"test": "H30", "spot": "their split on our NPCs as their runner sets off: sending ours anyway against keeping him home",
         "size": {"our flag in, points": 52, "their flag in, points": 33, "kills (keeping him home)": 0.34, "our NPCs lost (keeping him home)": 0.28,
                  "NPCs saved by keeping him home": "none"},
         "count": "814 against 572",
         "quote": "their split on our NPCs as their runner sets off, sending ours anyway brought our flag in 52 points more often and theirs 33 more, "
                  "keeping him home gained about a third of a kill and saved no NPCs (814 against 572)",
         "filed": "H30: sending: our flag in +52, theirs +33, kills -0.34, our NPCs lost -0.28; 814 against 572."}],
    "answer to a split": [
        {"test": "H56", "spot": "their split with no monk: met with as many or more and a monk, against the other answers",
         "size": {"pit NPCs lost in 3 minutes": -0.49, "90% range": [-0.82, -0.20], "without a monk": "19, too few"},
         "count": "128 against 263",
         "quote": "their split with no monk, met with as many or more and a monk, lost about half an NPC less in three minutes (128 against 263)",
         "filed": "H56: NPCs lost in 3 minutes -0.49 (-0.82 to -0.20), 128 against 263; without a monk 19, too few."}],
    "split": [
        {"test": "T10", "spot": "a split sent while behind on flags, against one sent while ahead (and level)", "cost_not_choice": True,
         "size": {"players lost, behind against ahead": 0.32, "players lost, behind against level": 0.22},
         "count": "3,480 splits (406 held against ahead, 541 against level)",
         "quote": "a split sent while behind on flags lost about a third of a player more than one sent while ahead (3,480 splits)",
         "filed": "T10: a split sent behind loses +0.32 players against one sent ahead (406 held), +0.22 against level (541); 3,480 splits."}]}
USUAL_NOTE = "what teams usually got, as filed: stored beside the decision, read by no play and shown in no line (R-496, R-1046); a reading, not advice"
NOTE = ("each decision carries its whole window (overlaps named, nothing shared out); `numbers` reads who is away from the stored state (final); "
        "`fights` reads item 11's fight terms on the old groups; the usual kills on those terms need item 11's table and are not stored here")


# ---- R-1014, the engine's function ----------------------------------------------------------------------------------------------------------
def _pace(M):
    """{team: [(second capped, agent, walk units a second)]}: each captured run's pace, from the set-off (or the pickup) to the cap, over the walk
    from where he set off to his spawn and on to the stand. Read in time order, so `could_run` uses only runs capped before its second."""
    C = M.__dict__.setdefault("_decisions", {})
    if "pace" in C: return C["pace"]
    hall, out = M.hall, {1: [], 2: []}
    rs = {(r["a"], int(r["pickup"])): r for r in M.run_starts()}
    for L in M.flag_lives():
        if L["how"] != "captured" or not L.get("serious") or L["end"] is None: continue
        tm, a = L["team"], L["serious"][0]
        r = next((r for (b, p), r in rs.items() if b == a and abs(p - L["start"]) <= 3), None)
        t0 = r["set_off"] if r and r.get("set_off") is not None else L["start"]
        u = min(max(int(t0), 0), M.T)
        if hall is None or not M.P[a][u]: continue
        w = hall.to(M.spawn[tm]).get(hall.snap(M.P[a][u]))
        home = hall.walk(M.spawn[tm], hall.stand)
        if w is None or w >= 1e8 or not home or L["end"] - t0 <= 0: continue
        out[tm].append((L["end"], a, (w + home) / (L["end"] - t0)))
    for tm in out: out[tm].sort()
    C["pace"] = out
    return out


def _carriers_before(M, tm, t):
    """Counter of the team's serious carriers by carries begun before t (no hindsight)."""
    n = collections.Counter()
    for L in M.flag_lives():
        if L["team"] != tm: continue
        for c in L["carries"]:
            if c[0] in L.get("serious", ()) and c[1] < t: n[c[0]] += 1
    return n


def _boost_in(M, tm, t):
    """Seconds to team tm's next boost at t while it holds the stand (from its cap, every BOOST_EVERY); None when it does not hold it."""
    own, since = M.st.stand_owner(t)
    if own != tm or since is None: return None
    k = int((t - since) // BOOST_EVERY) + 1
    return round(since + k * BOOST_EVERY - t, 1)


def could_run(M, tm, t, flag=None, away=None):
    """R-1014's three tests at second t for team tm (a choice only if all three hold; else "could not run", with why):
      runner  its runner (the player who has carried its flags most so far) is alive; or another player who has carried a flag so far is alive and
              not in the fight (away from the main team, not dead). Before anyone has carried, any player may: passes, said
      flag    its flag is at home (or lies on the ground in its own base: `flagstate.home_for_run`) or in a living player's hands
      time    the run from where that player stands fits before their boost lands, at the usual pace (the team's captured runs so far, his own
              first). Their boost not coming: passes. No pace yet (no captured run so far): not read, said (R-460)
    `flag` (the team's flag record from the stored state) and `away` ({agent: {why}}) may be passed in; otherwise read here.
    Returns {"passes": True/False/None, "why": [...], "runner": {...}, "flag": {...}, "time": {...}}."""
    import situation, flagstate
    st, m, hall = M.st, M.m, M.hall
    u = min(max(int(t), 0), M.T)
    if away is None: away = situation.away_at(M, u)
    if flag is None: flag = next(f for f in flagstate.flag_at(M, u)["flags"] if f["tm"] == tm)
    why = []
    n = _carriers_before(M, tm, t)
    alive = lambda a: M.AL[a][u]
    who = None
    if not n:
        r1 = {"passes": True, "how": "nobody has carried yet: any player may"}
        who = next((a for a in st.players[tm] if alive(a)), None)
    else:
        runner = max(n, key=lambda a: (n[a], a))
        if alive(runner): who, r1 = runner, {"passes": True, "who": runner, "how": "the runner is alive"}
        else:
            other = [a for a in n if a != runner and alive(a) and a in away and away[a]["why"] != "dead"]
            if other: who, r1 = other[0], {"passes": True, "who": other[0], "how": "the runner is dead; another who has carried is alive and not in the fight"}
            else: r1 = {"passes": False, "who": runner, "how": "the runner is dead and nobody else who has carried is free"}; why.append("runner dead")
    sd = flag["standing"]
    c = flag.get("carrier")
    home = flagstate.home_for_run(M, tm, u, sd)              # a flag lying in its own base counts as at home here (Fable Analysis 28; round 6, item 4)
    r2 = {"passes": home or (c is not None and alive(c)), "standing": sd}
    if sd == "on the ground" and home: r2["how"] = "lying in its own base: counts as at home"
    if not r2["passes"]: why.append("no flag at home")
    foe = 3 - tm
    bi = _boost_in(M, foe, t)
    P = [p for x, a, p in _pace(M)[tm] if x < t]
    mine = [p for x, a, p in _pace(M)[tm] if x < t and a == who]
    pace = statistics.median(mine) if mine else statistics.median(P) if P else None
    if bi is None: r3 = {"passes": True, "how": "their boost is not coming (they do not hold the stand)"}
    elif pace is None or hall is None: r3 = {"passes": None, "how": "not read: no captured run of this team before this second gives a pace", "boost_in": bi}
    else:
        if sd in ("carried", "at the stand in hand") and c is not None and M.P[c][u]: walk, frm = hall.walk(M.P[c][u], hall.stand), "the carrier to the stand"
        elif who is not None and M.P[who][u]:
            w = hall.to(M.spawn[tm]).get(hall.snap(M.P[who][u]))
            walk, frm = ((w + hall.walk(M.spawn[tm], hall.stand)) if w is not None and w < 1e8 else None), "the player to the spawn and on to the stand"
        else: walk, frm = None, None
        if walk is None: r3 = {"passes": None, "how": "not read: no position for the player", "boost_in": bi}
        else:
            need = round(walk / pace, 1)
            r3 = {"passes": need <= bi, "need_s": need, "boost_in": bi, "from": frm, "pace_from": "his own runs" if mine else "the team's runs"}
            if not r3["passes"]: why.append("too far before their boost")
    res = [r1["passes"], r2["passes"], r3["passes"]]
    passes = False if False in res else None if None in res else True
    if passes is None: why.append("time not read")
    if who is not None: r3["who"] = who
    return {"passes": passes, "why": why, "runner": r1, "flag": r2, "time": r3}


# ---- the record --------------------------------------------------------------------------------------------------------------------------------
def _per_second(S, over):
    out = [None] * (over + 1)
    for x in S:
        for t in range(int(x["t0"]), min(int(x["t1"]), over) + 1): out[t] = x
    return out


def record(M, rid, S, job_stretch=None):
    """The decisions of one match from the stored state `S` (`moments.round4_state`'s stretches, agent numbers) and item 11's seconds
    (`killrate.seconds`). Agents are agent numbers; `moments.round4` names them at storage."""
    import killrate, flagstate
    m, st, over = M.m, M.st, int(M.over)
    teams = (1, 2)
    X = _per_second(S, over)
    E = m.energy()
    deaths = {a: sorted(x for x in st.death_times.get(a, ()) if 0 <= x <= over) for tm in teams for a in st.players[tm]}
    team_of = {a: tm for tm in teams for a in st.players[tm]}
    backline = {a for a in team_of if monk_kind(m, a) == "backline"}
    caps = sorted((c, h) for c, h in st.caps if h in teams and c <= over)
    boosts = [(b, h) for b, h in M._boosts() if b <= over]
    npcs = [(x, h, k) for x, h, k in M._npc_deaths() if x <= over]
    lives = [L for L in M.flag_lives() if L["start"] <= over]

    def away(t):
        x = X[min(max(int(t), 0), over)]
        return x["away"] if x is not None else None

    def flag(t, tm):
        x = X[min(max(int(t), 0), over)]
        return next((f for f in x["flags"] if f["tm"] == tm), None) if x is not None else None

    def in_main(t, a):
        A = away(t); return A is not None and a not in A

    def other_errand(t, a):
        """His stored why at t when it names another errand: "split" or "defending" (`situation.away_at`); else None. "other" (on his own) and "back"
        (on his way back from a res or a split) are no errand: a runner walking home after his cap is still on his run."""
        A = away(t)
        w = A.get(a, {}).get("why") if A is not None else None
        return w if w in ("split", "defending") else None

    def back_at(a, t0):
        """When a runner's errand ends (fa47 read 1, step L, mend 4: one reading of a run's end; R-1099, the wait runs from when a team stops
        running): back with his main team, or on another errand of the stored state (a split or defending), for R-350's 12 s; or dead. A runner who goes
        straight on to defend or split after his carry has stopped running there (the Hammer's flag of HC v Men 21:41, read open to 28:01 before)."""
        run, first = 0, None
        for t in range(int(t0), over + 1):
            if any(t0 - 1 <= dt <= t for dt in deaths[a]): return t, "dead"         # a death up to a second before the carry's recorded end (bdaa145f)
            w = "back" if in_main(t, a) else other_errand(t, a)
            run = run + 1 if w is not None else 0
            if run == 1: first = w                                   # what he was doing at the first second of the 12
            if run >= JOIN: return t - JOIN + 1, "back" if first == "back" else f"another errand: {first}"
        return over, "match over"

    def band(tm, t):
        """The team's lower backline monk's band at t, from the backline monks in its main team as item 11 reads it (`killrate._band` on its living
        players the stored state does not name as away): "none in the main team" with none there; None where one is not read."""
        u = min(max(int(t), 0), over)
        A = away(u)
        if A is None: return None
        ids = [a for a in st.players[tm] if M.AL[a][u] and a not in A]
        b, _nr = killrate._band(M, E, ids, u)
        return "none in the main team" if b == "none" else b

    # ---- r5-runs' item 4 "away" (Fable Analysis 27, digest 3, section 1, decided): a runner is away once he has left his main team: from the first
    # second of his errand (the stored "running" why to back with his main team for R-350's 12 s, his death or the match's end) at which he stands
    # more than FIGHT_RANGE from every living team mate not on an errand, to the errand's end. A runner who never leaves counts as present.
    ER = {a: [False] * (over + 1) for a in team_of}
    errands = {a: [] for a in team_of}
    for a in team_of:
        t = 0
        while t <= over:
            A = away(t)
            if A is not None and A.get(a, {}).get("why") == "running":
                e, _ = back_at(a, t)
                e = max(e, t + 1)
                errands[a].append((t, min(e, over + 1)))
                for u in range(t, min(e, over + 1)): ER[a][u] = True
                t = e
            else: t += 1
    AW = {a: [False] * (over + 1) for a in team_of}
    LEFT = {a: [] for a in team_of}                           # [t0, the second he left his main team or None, t1 exclusive] (the `bodies` block)
    for a in team_of:
        mates = [b for b in st.players[team_of[a]] if b != a]
        for s0, e0 in errands[a]:
            left = None
            for u in range(s0, e0):
                if u > M.T or not M.AL[a][u]: break
                pa = M.P[a][u]
                if not pa: continue
                ds = [((pa[0] - M.P[b][u][0]) ** 2 + (pa[1] - M.P[b][u][1]) ** 2) ** 0.5 for b in mates if M.AL[b][u] and not ER[b][u] and M.P[b][u]]
                if ds and min(ds) > FIGHT_RANGE:
                    left = u
                    for v in range(u, e0): AW[a][v] = M.AL[a][min(v, M.T)]
                    break
            LEFT[a].append([s0, left, e0])

    def absent(t, a):
        """Not a body at his team's main team at t: away in the stored state for any why but running, or a runner away by item 4."""
        A = away(t)
        return A is not None and ((a in A and A[a]["why"] != "running") or AW[a][t])

    def at_main(t, tm):
        A = away(t)
        return None if A is None else sum(1 for a in st.players[tm] if not absent(t, a))

    def kills_ahead(tm, t):
        """Kills ahead so far at t (their deaths less ours before t; from before the second): the number and digest 3's class."""
        n = sum(1 for p in team_of for dt in deaths[p] if dt < t and team_of[p] != tm) - sum(1 for p in team_of for dt in deaths[p] if dt < t and team_of[p] == tm)
        return {"n": n, "class": "behind or level" if n <= 0 else "1 to 3 up" if n <= 3 else "4 or more up"}

    # ---- who is away: the bodies at each team's main team each second (final: needs no fight group)
    def numbers(tm, a, b):
        foe = 3 - tm
        a, b = max(int(a), 0), min(int(b), over)
        diffs, pairs, why = collections.Counter(), collections.Counter(), {tm: collections.Counter(), foe: collections.Counter()}
        series = []
        for t in range(a, b):
            o, f = at_main(t, tm), at_main(t, foe)
            if o is None or f is None: series.append(None); continue
            diffs[o - f] += 1; pairs[f"{o}v{f}"] += 1; series.append(o - f)
            for a_, v in away(t).items():
                if v["why"] != "running": why[team_of[a_]][v["why"]] += 1
            for a_ in team_of:
                if AW[a_][t]: why[team_of[a_]]["running, left his team"] += 1
        D = []
        for x in sorted((dt, p) for p in team_of for dt in deaths[p] if a <= dt < b):
            dt, p = x
            u = max(int(dt) - 1, 0)
            k = u - a
            d = series[k] if 0 <= k < len(series) else None
            into, cut = None, None
            if d is not None:
                j = k
                while j > 0 and series[j - 1] == d: j -= 1
                into, cut = k - j, j == 0                   # seconds into the stretch at this difference; `cut`: it began before the window
            D.append({"t": round(dt, 1), "who": p, "side": "own" if team_of[p] == tm else "theirs", "at_main": not absent(u, p),
                      "diff": d, "s_into": into, "s_into_cut": cut})
        n = sum(diffs.values())
        out = {"s": max(b - a, 0), "read_s": n, "diff_s": {str(k): v for k, v in sorted(diffs.items())}, "pairs_s": dict(pairs),
               "down_s": sum(v for k, v in diffs.items() if k < 0), "up_s": sum(v for k, v in diffs.items() if k > 0),
               "away_why_s": {"own": dict(why[tm]), "theirs": dict(why[foe])},
               "deaths": D, "own_deaths": sum(1 for x in D if x["side"] == "own"), "their_deaths": sum(1 for x in D if x["side"] == "theirs"),
               "own_deaths_main": sum(1 for x in D if x["side"] == "own" and x["at_main"]), "their_deaths_main": sum(1 for x in D if x["side"] == "theirs" and x["at_main"])}
        if D:                                               # before and after the window's first death (an end rule that stops on a death biases what follows)
            f0 = D[0]; k0 = max(int(f0["t"]) - a, 0)
            pre = [v for v in series[:k0] if v is not None]
            out["first_death"] = {"side": f0["side"], "t": f0["t"], "s_from_start": round(f0["t"] - a, 1), "down_s_before": sum(1 for v in pre if v < 0),
                                  "up_s_before": sum(1 for v in pre if v > 0),
                                  "after": {"own": sum(1 for x in D[1:] if x["side"] == "own"), "theirs": sum(1 for x in D[1:] if x["side"] == "theirs")}}
        else: out["first_death"] = None
        return out

    # ---- the fight terms (item 11's record, by the second): on the old groups
    K = collections.defaultdict(list)
    for r in killrate.seconds(M): K[r["t"]].append(r)

    cells = {}

    def cell_id(c):
        """Each terms cell once a match (`cells`); the fights carry its index."""
        k = tuple(c)
        if k not in cells: cells[k] = len(cells)
        return str(cells[k])

    def fights(tm, a, b, players, carrier=None):
        foe = 3 - tm
        a, b = max(int(a), 0), min(int(b), over)
        out = {}
        P = set(players or ())
        for t in range(a, b):
            for r in K.get(t, ()):
                cls = "main fight" if r["main"] else "with its players" if (P & (set(r["ids"][1]) | set(r["ids"][2]))) else "another fight"
                o = out.setdefault(cls, {"s": 0, "own": {"label_s": collections.Counter(), "terms_s": collections.Counter(), "kills": 0},
                                         "theirs": {"label_s": collections.Counter(), "terms_s": collections.Counter(), "kills": 0}})
                o["s"] += 1
                for side, x in (("own", tm), ("theirs", foe)):
                    s = r["side"][x]
                    if "terms" not in s: o[side]["label_s"]["not read"] += 1; continue
                    o[side]["label_s"][s["label_ruled"]] += 1
                    o[side]["terms_s"][cell_id(s["terms"])] += 1
                    o[side]["kills"] += len(r["kills"][x])
                if carrier is not None:
                    s = r["side"][tm]
                    if carrier in s.get("carriers_out", ()) and "terms" in s:
                        om = r["side"][foe]["monks"] + 0.5 * r["side"][foe]["hybrids"]
                        lab = killrate.label_ruled(s["damage"] + 1, om, s["diff"] + 1, r["side"][foe]["band"])
                        o.setdefault("carrier_counted_label_s", collections.Counter())[lab] += 1
                        o["carrier_out_s"] = o.get("carrier_out_s", 0) + 1
        for o in out.values():
            for side in ("own", "theirs"):
                for k in ("label_s", "terms_s"): o[side][k] = dict(o[side][k])
            if "carrier_counted_label_s" in o: o["carrier_counted_label_s"] = dict(o["carrier_counted_label_s"])
        return {"groups": OLD_GROUPS, "by_fight": out}

    def lead(tm, t):
        return M.lead_value(tm, min(max(int(t), 0), over))

    def parts(t):
        V = M._lead_values()
        w = min(max(int(t), 0), over) // SPLIT_STEP * SPLIT_STEP
        p = {tm: V[tm].get(w) for tm in teams}
        if any(v is None for v in p.values()): return None
        return {tm: {"stand": v[0], "flag": v[1], "runner": v[2]} for tm, v in p.items()}

    def elsewhere(tm, a, b):
        foe = 3 - tm
        def at(t):
            L, Pp = lead(tm, t), parts(t)
            g = None
            if Pp is not None:
                run = {x: Pp[x]["flag"] + Pp[x]["runner"] for x in teams}
                if run[1] != run[2]:
                    k = max(teams, key=lambda x: run[x])
                    lk = L if k == tm else (-L if L is not None else None)
                    g = k if lk is not None and lk <= 0 else None
            R = flagstate.run_at(M, min(max(int(t), 0), over))       # round 6, item 4: the one reading of gaining, the same as `bodies["flags"]` each second
            return {"lead": L, "parts": Pp, "gaining": R["gaining"], "gaining_parts": g,
                    "run": {"run_s": {x: R["teams"][x]["run_s"] for x in teams}, "next_s": {x: R["teams"][x]["next_s"] for x in teams},
                            "diff_s": R["diff_s"], "next_diff_s": R["next_diff_s"], "nearer": R["nearer"]},
                    "boost_in": {x: _boost_in(M, x, t) for x in teams}}
        return {"start": at(a), "end": at(b),
                "npcs_taken": [[round(x, 1), k] for x, h, k in npcs if a <= x < b and h == foe],
                "npcs_lost": [[round(x, 1), k] for x, h, k in npcs if a <= x < b and h == tm],
                "boosts": [[round(x, 1), "own" if h == tm else "theirs"] for x, h in boosts if a <= x < b],
                "caps": [[round(x, 1), "own" if h == tm else "theirs"] for x, h in caps if a <= x < b],
                "gaining_note": ("R-1081 (round 6, item 4): `gaining` is `flagstate.run_at`, the team fewer seconds from its next cap (its carrier's "
                                 "running seconds; a flag at home or on the ground, the nearest player's walk to it and on) while it is not ahead on the tally; `gaining_parts` the reading before it (flag part plus the "
                                 "following runner's, while not ahead), kept beside")}

    D = []

    def add(kind, tm, t0, t1, players, **kw):
        D.append(dict({"kind": kind, "tm": tm, "t0": round(float(t0), 1), "t1": round(float(max(t1, t0)), 1), "players": list(players)}, **kw))   # an end read on the whole second never before the start

    # ---- A. flag runs, double runs
    rs = M.run_starts()
    runs = []

    def where_for(a, u, tm):
        """Where a player stands, on his team's side said "own" and on the other's "their" (round 10 item 8c)."""
        u = min(max(int(u), 0), M.T)
        v = next((w for w in range(u, max(u - 60, -1), -1) if M.AL[a][w] and M.P[a][w]), None)      # a carrier dead with it: where he fell
        if v is None: return "not read: its carrier not seen in the last minute"
        k, s = M.place_at(a, v)
        if v < u: return f"{'own' if s == st.side.get(tm) else 'their'} {k} (its carrier dead there)" if s is not None else f"{k} (its carrier dead there)"
        return k if s is None else f"{'own' if s == st.side.get(tm) else 'their'} {k}"

    def no_set_off(L, runner, so):
        """Round 10 item 8c (R-460: a blank is a reason): why a run has no set-off read. From the spawn's own record (`run_starts`, one a life with a
        first pickup at the spawn): no record, the flag was taken up where it lay, not at the spawn; a record on another player, or none within 3 s of
        the life's start on this runner, he took it on from a team mate; a record on him with no walk, he was already near his spawn (the second runner
        of a double run waiting there, no walk to read); a pickup before the gates opened, nobody set off. Anything else stops the match (R-460)."""
        own = [r for r in rs if r["tm"] == L["team"] and r["carries"] and tuple(r["carries"][0][:3]) == tuple(L["carries"][0][:3])]
        if L["start"] < 2: return "picked up before the gates opened"
        if not own: return "took the flag up where it lay, not at its spawn"
        if so is None: return "took it on from a team mate"
        if so.get("set_off") is None: return "already near his spawn: no walk to read"
        raise ValueError(f"decisions: a run with no set-off read and no reason, {M.m.roles.get(runner)} pickup {L['start']:.1f}")

    def no_end(L):
        """Round 10 item 8c (R-460): why a flag's life has no end (`how` blank), read after its last carry: a later event of this flag with no pickup
        before it, a missed pickup (item 9: stays missing and is counted); else the other team still capping after it; else the match ended with it
        where it was (in hand, or lying where it was put down)."""
        tm = L["team"]
        j, last = max(enumerate(L["carries"]), key=lambda x: x[1][1])
        e, how_end = M.carry_end(L, j)                                  # with no put-down recorded, when it ended as the replay shows it, or the latest second it can have
        at = where_for(last[0], e, tm)
        held = last[2] is None and "end_read" not in how_end            # in hand: nothing shows that he let go of it
        e0 = last[1] if held else e                                     # after the last carry's own pickup (in hand) or put-down: what follows it
        if any(t > e0 + 0.5 and m.team(a) == tm and typ != "flag_picked_up" for t, typ, a in M.flag_ev):
            why = "a missed pickup: a later event of this flag with no pickup before it"
        elif any(c > e0 and h == 3 - tm for c, h in caps):
            why = "the other team still caps"
        else:
            why = "the match ended with it"
        return {"why": why, "at": at, "in_hand": held, "last_carry_end": round(e, 1)}

    def home_reading(L):
        """Round 10 item 8a, step 1 (batch read 16, section 1; a field, nothing removed): the engine's own reading of each serious carry of this life on
        the seconds `_part_carries` and `_held_carries` read (every SPLIT_STEP s its carrier is alive and seen): a part-run (R-535, `M.part_run_at`), a
        flag held at home (R-576, `M.held_at`), or neither. Returns (`not_run`, `home_carries`, every carry read): `not_run` names the reason when every
        serious carry is so read on all its seconds (R-505's flag brought up stays `brought_up`); step 2 (batch read 17, section 1): `home_carries` lists,
        for any other life, every serious carry so read wherever it lies in the life (`where`: first, middle or last of its serious carries), with who,
        from, to, why and its seconds, since R-1100 counts a run's seconds and these are seconds in which nobody was sent (cope v hold 14:09: a middle
        carry, held). Nothing is cut from the run."""
        T, S = M.T, SPLIT_STEP
        ser = sorted(((c, j) for j, c in enumerate(L["carries"]) if c[0] in L["serious"]), key=lambda x: x[0][1])
        read = []
        for c, j in ser:
            b = c[0]
            e0, how_end = M.carry_end(L, j)                             # a carry with no put-down recorded says how its end is read, or that it is not known
            us = [u for u in range(max(int(c[1]), 0) // S * S, min(int(e0), T) + 1, S) if M.AL[b][u] and M.P[b][u]]
            pr = sum(1 for u in us if M.part_run_at(b, u)); hd = sum(1 for u in us if M.held_at(b, u))
            either = sum(1 for u in us if M.part_run_at(b, u) or M.held_at(b, u))
            why = None
            if us and pr == len(us): why = "part-run (R-535)"
            elif us and hd == len(us): why = "held at home (R-576)"
            elif us and either == len(us): why = "part-run and held at home (R-535, R-576)"
            read.append({"carrier": b, "from": round(c[1], 1), "to": round(e0, 1), "why": why, "part_run": pr, "held": hd, "of": len(us), **how_end})
        if read and all(x["why"] for x in read):
            whys = list(dict.fromkeys(x["why"] for x in read))
            return (whys[0] if len(whys) == 1 else "part-run and held at home (R-535, R-576)"), None, read
        n = len(read)
        home = [dict(x, where="first" if i == 0 else "last" if i == n - 1 else "middle") for i, x in enumerate(read) if x["why"]]
        return None, (home or None), read
    def legs_of(L, read):
        """Round 11 item 1, step 1b (batch read 18 sections 2, 5 and 7; stored beside the run, read by nothing): the run's legs, one each time a
        serious carrier takes the flag up (who, from, to, the engine's reading of the carry at home, how it ended: handed on, put down, captured,
        or, with no put-down recorded, what `Moments.carry_end` ends it on), and who took the flag out of his own base and pit while neither
        part-running nor holding it at home, and when: R-535's
        runner ("the run begins when a player who is not part-running takes the flag out"), who is not always the record's (NwAy v Men 11:38 to
        12:55: the Hammer lifts it and hands it to Monk 3 at home)."""
        ser = sorted((c for c in L["carries"] if c[0] in L["serious"]), key=lambda c: c[1])      # the order of `read` (`home_reading`), which holds each carry's end
        legs = []
        for i, (c, x) in enumerate(zip(ser, read)):
            if c[2] is None: how = x.get("end_read") or x["end_not_known"]
            elif i == len(ser) - 1: how = "captured" if L["how"] == "captured" and L.get("capper") == c[0] else "put down"
            else: how = "handed on" if ser[i + 1][0] != c[0] and M.handed_on(c, ser[i + 1]) else "put down"
            legs.append({"carrier": c[0], "from": x["from"], "to": x["to"], "home_reading": x["why"], "ended": how})
        return legs, *ways.taken_out(M, L["team"], [(c[0], c[1], x["to"]) for c, x in zip(ser, read)])

    def r1078(r):
        """Round 11 item 1, step 3 (R-1078 read by the pickup: batch read 17 section 3, batch read 18 sections 1a and 7): on every run by a player
        other than the capper of the flag before, the capper's own walk home (the hall's walk from the stand to his spawn at the median pace of his
        own walks home, his team's where none of his is read) and the pickup less the cap. R-472's test, which R-1078 says stands: the next flag
        "picked up sooner than the first runner could have done it". `late` is a second runner who set off after the cap and still picked it up
        sooner (R-1199's three are singles by it: HC v Team 10:24, Book v Crew 12:18, ohno v Fun 2:41) and did not hand it on to that same capper, whose half
        run it then is, a single (R-504: Men v Crew 11:32, his single, 1.4 s inside the pickup test): the plays' own reading, `Moments.home_second_runner`, asked
        of a player who set off more than a step of the records (SPLIT_STEP) after the cap, as the plays ask it. `picked_up_sooner` is the bare test;
        `home_from` names where R-1210's players came from."""
        cap, capper, tm = r["cap_before"], r["capper_before"], r["tm"]
        if cap is None or capper is None or capper == r["runner"]: return None
        walk_s, pace_from, less, sooner = M.picked_up_sooner(tm, r["pickup"], cap, capper)
        after = bool(r["start"] >= cap) if r["set_off_read"] else None
        second = sooner and not (after and r["start"] > int(cap) + SPLIT_STEP and not r["home_second"])      # sooner, and not the capper's own half run (R-504)
        return {"capper_walk_home_s": walk_s, "pace_from": pace_from, "home_from": r["home_from"],
                "pickup_less_cap_s": less, "set_off_after_cap": after, "picked_up_sooner": sooner,
                "late": (after and second) if after is not None and sooner is not None else None,
                # the two tests in their order (Fable's round 11 start): set off before the cap, a double whatever the pickup (R-854, R-856; Dz v Team
                # 6:08, picked up 26 s after the cap against a walk of 22); set off after the cap, a double only by the pickup (R-472's test)
                # and a player resed at his base or home from a split a double by the pickup, with or without a walk read on him (R-1210)
                "double": True if after is False else second if after is True or r["home_from"] is not None else None}

    for tm in teams:
        Ls = [L for L in lives if L["team"] == tm]
        prev_cap = None
        for i, L in enumerate(Ls):
            if not L.get("serious"):
                prev_cap = (L["end"], L.get("capper")) if L["how"] == "captured" else prev_cap
                continue
            u = min(max(int(L["start"]), 0), over)
            fl = flag(u, tm)
            runner = L["serious"][0]
            so = next((r for r in rs if r["a"] == runner and abs(r["pickup"] - L["start"]) <= 3), None)
            off = so.get("set_off") if so else None
            start = off if off is not None else L["start"]
            players = list(dict.fromkeys(L["serious"]))
            # Mend 4: a carry with no end in the flag's record ends at the first thing that bounds it (`Moments.carry_end`), not at the match's end (hold's
            # Air Ele 2 in febccb6c, dead with the flag at 7:37, his run open to 10:56 before)
            ends = [back_at(a, min(max(M.carry_end(L, j)[0] for j, c in enumerate(L["carries"]) if c[0] == a), over)) for a in players]
            end = max(e for e, _ in ends)
            # round 11, item 5: each runner's own seconds on this run, for what landed on him: the first from his set-off, any other from his first pickup
            spans = [(a, start if a == runner else min(c[1] for c in L["carries"] if c[0] == a), e) for a, (e, _) in zip(players, ends)]
            cap_before = prev_cap[0] if prev_cap else None
            after = None
            if prev_cap is not None: after = "set off before our cap" if start < prev_cap[0] else "after our cap"
            prv = Ls[i - 1] if i > 0 else None
            double_form = bool(prv and str(prv.get("form") or "").startswith("double run") and prv.get("next_runner") == runner)
            held = collections.Counter(); held_by = {}
            for t in range(u, min(int(L["end"] if L["end"] is not None else over), over) + 1):
                f = flag(t, tm)
                if f and f["standing"] == "at the stand in hand" and f.get("waiting_at_stand"):
                    held[f["carrier"]] += 1
            held_list = [{"carrier": a, "s": s, "kind": "weapon character" if weapon_character(m, a) else monk_kind(m, a) or "other"} for a, s in held.items()]
            runs.append({"tm": tm, "start": start, "end": end, "players": players, "runner": runner, "life": L, "brought_up": bool(fl and fl.get("brought_up")),
                         "walk": {"left_team": so.get("left_team") if so else None, "walk_from": so.get("walk_from") if so and off is not None else None, "drift_s": (off - so["walk_from"]) if so and off is not None and so.get("walk_from") is not None else None,
                                  "drift_ground": so.get("drift_ground") if so and off is not None else None, "walk_pace": so.get("walk_pace") if so else None},
                         "set_off_read": off is not None, "no_set_off": no_set_off(L, runner, so) if off is None else None,
                         "no_end": no_end(L) if L["how"] is None else None, "home": home_reading(L), "legs": None, "pickup": L["start"], "after": after, "double_form": double_form, "cap_before": cap_before,
                         "home_from": M.home_from(so) if so is not None else None, "home_second": M.home_second_runner(so) is not None if so is not None else False,      # R-1210
                         "capper_before": prev_cap[1] if prev_cap else None, "back_how": [h for _, h in ends], "held": held_list, "spans": spans})
            prev_cap = (L["end"], L.get("capper")) if L["how"] == "captured" else prev_cap
    for r in runs: r["legs"] = legs_of(r["life"], r["home"][2])
    for r in runs:
        nxt = [q for q in runs if q is not r and q["tm"] == r["tm"] and q["runner"] == r["runner"] and r["start"] < q["start"] < r["end"]]
        if nxt:                                                        # his next set-off ends it, a carry at home included (batch read 18, section 4: the
            q = min(nxt, key=lambda q: q["start"])                     # second he leaves his team again he is no longer on the run he capped), named for what it is
            r["end"] = q["start"]; r["back_how"] = r["back_how"] + ["left for a flag carried at home" if q["home"][0] else "ran again"]
    def landed(r):
        """Round 11, item 5 (R-1193): the snares and knockdowns that landed on each runner of this run (`execution.landed_on_runner`), each with what he
        was doing: "going back for it" (before his first pickup), "carrying", or "after his carry" (between two carries of his, or on his way back)."""
        import execution
        out = []
        for a, s0, e0 in r["spans"]:
            cs = [(c[1], M.carry_end(r["life"], j)[0]) for j, c in enumerate(r["life"]["carries"]) if c[0] == a]
            for x in execution.landed_on_runner(M, a, max(s0, 0), min(e0, r["end"], over)):
                x["doing"] = "carrying" if any(p <= x["t"] <= q for p, q in cs) else "going back for it" if x["t"] < cs[0][0] else "after his carry"
                out.append(x)
        return sorted(out, key=lambda x: x["t"])
    for r in runs:
        if r["brought_up"]: continue                                   # a flag only brought up (R-505) is no run
        L = r["life"]
        if r["home"][0]:
            # round 10 item 8a, step 2 (batch read 16 section 1, batch read 17 section 1): a life whose every serious carry the engine reads as a
            # part-run (R-535) or a flag held at home (R-576) is no flag run and opens no double run; it is stored under its reason, its carriers
            # and their seconds (R-460: nothing dropped silently), and no "after our cap" wait ends on it. A captured life is not guarded (R-465):
            # the one known (a second life `flag_lives` makes from one capture, 옷옷옷옷 v hdm 12:07) is owed to round 11's `flag_lives` mend
            cs = r["home"][2]
            add("flag carried at home", r["tm"], cs[0]["from"], max(x["to"] for x in cs), list(dict.fromkeys(x["carrier"] for x in cs)),
                why=r["home"][0], carrier=cs[0]["carrier"], carries=cs, carried_s=round(sum(x["to"] - x["from"] for x in cs), 1),
                pickup=round(r["pickup"], 1), set_off_read=r["set_off_read"], set_off=round(r["start"], 1) if r["set_off_read"] else None,
                how=L["how"], life_end=round(L["end"], 1) if L["end"] is not None else None,
                our_cap_before=round(r["cap_before"], 1) if r["cap_before"] is not None else None, after=r["after"])
            continue
        add("flag run", r["tm"], r["start"], r["end"], r["players"], runner=r["runner"],
            runner_kind="weapon character" if weapon_character(m, r["runner"]) else monk_kind(m, r["runner"]) or "other",
            set_off_read=r["set_off_read"], no_set_off=r["no_set_off"], pickup=round(r["pickup"], 1), set_off_to_pickup_s=round(r["pickup"] - r["start"], 1),
            how=L["how"], no_end=r["no_end"], home_carries=r["home"][1], life_end=round(L["end"], 1) if L["end"] is not None else None,
            our_cap_before=round(r["cap_before"], 1) if r["cap_before"] is not None else None, after=r["after"],
            wait_from_our_cap_s=round(r["start"] - r["cap_before"], 1) if r["after"] == "after our cap" else None,
            pickup_from_our_cap_s=round(r["pickup"] - r["cap_before"], 1) if r["after"] == "after our cap" else None,
            double={"by_form": r["double_form"], "by_set_off": r["after"] == "set off before our cap", "by_home": r["home_second"]}, back_how=r["back_how"], held_at_stand=r["held"], landed=landed(r),
            left_team=r["walk"]["left_team"], walk_from=r["walk"]["walk_from"], drift_s=r["walk"]["drift_s"], drift_ground=r["walk"]["drift_ground"], walk_pace=r["walk"]["walk_pace"],      # step 2: the walk's own start beside the set-off (R-1199: he had not left his team yet)
            legs=r["legs"][0], taken_out_by=r["legs"][1], taken_out_at=r["legs"][2], taken_out_is_runner=r["legs"][1] == r["runner"] if r["legs"][1] is not None else None,
            taken_out_set_off=round(r["start"], 1) if r["set_off_read"] and r["legs"][1] == r["runner"] else None,
            taken_out_no_set_off=None if r["set_off_read"] and r["legs"][1] == r["runner"] else "the flag was not taken out of its base" if r["legs"][1] is None
                                 else r["no_set_off"] if r["legs"][1] == r["runner"] else "not read: he took it on from a team mate, and his own leaving for home is not read yet",
            r1078=r1078(r), ways=ways.run_ways(M, r["tm"], r["legs"][0], r["legs"][1], r["legs"][2], L.get("capper") if L["how"] == "captured" else None, L["end"], back_at))
        if r["double_form"] or r["after"] == "set off before our cap" or r["home_second"]:
            cap_t, capper = r["cap_before"], r["capper_before"]
            e2 = back_at(capper, cap_t)[0] if capper is not None and cap_t is not None else r["end"]
            add("double run", r["tm"], r["start"], max(r["end"], e2), r["players"] + ([capper] if capper is not None and capper not in r["players"] else []),
                second_runner=r["runner"], capper=capper, by_form=r["double_form"], by_set_off=r["after"] == "set off before our cap", by_home=r["home_second"], home_from=r["home_from"],
                late=bool(r["cap_before"] is not None and r["start"] >= r["cap_before"]), set_off_read=r["set_off_read"], no_set_off=r["no_set_off"],
                pickup=round(r["pickup"], 1), set_off_to_pickup_s=round(r["pickup"] - r["start"], 1))

    # ---- B. after our cap: one decision a cap, the wait in seconds and what ended it (Fable Analysis 27, digest 3, section 4: no "stay" class cut by a
    # label; readings choose their lengths and show the spread), and the flag on the ground after our cap
    def held(tm, t):
        """C1b at second t (kept as seconds, never a class): ahead on the tally, eight alive, the flag at home (or lying in its own base), nobody running, every living player at
        the main team, R-1014 passes."""
        A = away(t)
        if A is None: return False
        L = lead(tm, t)
        if L is None or L <= 0: return False
        if any(a in A for a in st.players[tm]): return False
        f = flag(t, tm)
        if not f or not flagstate.home_for_run(M, tm, t, f["standing"]): return False      # a flag lying in its own base counts as at home (round 6, item 4)
        return could_run(M, tm, t, flag=f, away=A)["passes"] is not False

    CL = {(x["t"], x["tm"]): x for x in flagstate.cap_links(M)}
    for i, (ct, tm) in enumerate(caps):
        nxt_cap = next((c for c, h in caps[i + 1:] if h == tm), over)
        setoffs = [r for r in runs if r["tm"] == tm and not r["brought_up"] and not r["home"][0] and r["cap_before"] is not None and abs(r["cap_before"] - ct) < 0.5]
        so = min(setoffs, key=lambda r: r["start"]) if setoffs else None
        t_cap = min(int(ct) + 1, over)
        f = flag(t_cap, tm)
        cr = could_run(M, tm, t_cap, flag=f, away=away(t_cap)) if f is not None and away(t_cap) is not None else None
        A0 = away(t_cap) or {}
        base = {"cap": round(ct, 1), "could_run_at_cap": cr, "could_not": bool(cr is not None and cr["passes"] is False),
                "wait_s": round(so["start"] - ct, 1) if so is not None else None, "run_set_off": round(so["start"], 1) if so is not None else None,
                "set_off_read": so["set_off_read"] if so is not None else None,
                "run_pickup": round(so["pickup"], 1) if so is not None else None,                  # mend 2: the pickup beside the set-off, and the wait to each
                "wait_to_pickup_s": round(so["pickup"] - ct, 1) if so is not None else None, "lead_at_cap": lead(tm, t_cap),
                "their_away_at_cap": dict(collections.Counter(v["why"] for a, v in A0.items() if team_of.get(a) == 3 - tm)),
                "own_away_at_cap": dict(collections.Counter(v["why"] for a, v in A0.items() if team_of.get(a) == tm)),
                "chain_at_cap": {k: v for k, v in CL.get((round(ct, 1), tm), {"not_a_link": "not read: the cap is not in flagstate.cap_links"}).items() if k not in ("t", "tm")}}
        if so is not None and so["start"] < ct:
            add("after our cap", tm, ct, ct, so["players"], ended_by="our set-off", held_s=0, held_t0=None, note="a double run: set off before the cap", **base); continue
        # mend 1 (fa47 read 1, step L; R-1099: the wait runs from when a team stops running until its next run): the window runs from the cap to our
        # next set-off (else our next cap, else the match's end). The lead passing zero, a death on its side and a boost no longer close it: each is
        # stored inside it (`inside`), with its second. Before, each ended the window and the calls in the rest of the wait found nothing open
        # (HC v Men: Men's wait from 2:49 closed at 3:02 on a death, its run at 5:26).
        hs, h0 = 0, None
        lim = min(int(so["start"]) if so is not None else over, int(nxt_cap), over)
        end_t = max(lim, int(ct))                                   # the wait ends within the cap's own second (set-off, next cap or match end there)
        ended = "our set-off" if so is not None and lim == int(so["start"]) else "our next cap" if lim == int(nxt_cap) and nxt_cap < over else "the match over"
        was_ahead, lead_gone, lead_back = False, None, []
        for t in range(t_cap, lim):
            L = lead(tm, t)
            if L is not None and L > 0:
                if lead_gone is not None and not was_ahead: lead_back.append(t)
                was_ahead = True
            elif was_ahead:
                if lead_gone is None: lead_gone = t
                was_ahead = False
            if held(tm, t):
                hs += 1
                if h0 is None: h0 = t
        inside = {"lead_gone_t": lead_gone, "lead_back_t": lead_back,
                  "own_deaths_t": [round(dt, 1) for p in st.players[tm] for dt in deaths[p] if ct < dt < end_t],
                  "boosts": [[round(b, 1), "own" if h == tm else "theirs"] for b, h in boosts if ct < b < end_t]}
        inside["own_deaths_t"].sort()
        add("after our cap", tm, ct, end_t, list(so["players"]) if so is not None and ended == "our set-off" else [], ended_by=ended, held_s=hs, held_t0=h0,
            lead_end=lead(tm, end_t), inside=inside, **base)

    for tm in teams:
        cur = None
        for t in range(0, over + 1):
            A, f = away(t), flag(t, tm)
            ev = [(L["end"], L["how"]) for L in lives if L["team"] == tm and L["end"] is not None and L["end"] <= t]
            after_cap = bool(ev) and max(ev)[1] == "captured"
            L_ = lead(tm, t)
            on = (A is not None and f is not None and f["standing"] == "on the ground" and L_ is not None and L_ > 0
                  and not any(A.get(a, {}).get("why") == "running" for a in st.players[tm]))
            life = next((L for L in lives if L["team"] == tm and L["start"] <= t and (L["end"] is None or t < L["end"])), None)
            last_cap = max((c for c, h in caps if h == tm and c <= t), default=None)
            on = on and life is not None and last_cap is not None and life["start"] >= last_cap
            if on and cur is None:
                done = [c for c in life["carries"] if c[2] is not None and c[2] <= t]
                c = max(done, key=lambda c: c[2]) if done else None
                who = c[0] if c else None
                u = min(max(int(c[2]), 0), over) if c else t
                pl = M.place_at(who, u) if who is not None and M.P[who][u] else None
                cur = {"t0": t, "who": who, "dropped_at": round(c[2], 1) if c else None,
                       "how": ("died" if who is not None and any(abs(dt - c[2]) <= 3 for dt in deaths[who]) else "dropped alive") if c else "not read",
                       "where": [str(x) for x in pl] if pl else None, "pos": [round(v) for v in M.P[who][u][:2]] if who is not None and M.P[who][u] else None,
                       "dropper_kind": ("weapon character" if weapon_character(m, who) else monk_kind(m, who) or "other") if who is not None else None}
            elif not on and cur is not None:
                f2 = flag(t, tm)
                endhow = ("picked up" if f2 and f2.get("carrier") else "returned" if f2 and f2["standing"] == "at home" else
                          "lead gone" if L_ is None or L_ <= 0 else "a runner of ours going for it" if A and any(A.get(a, {}).get("why") == "running" for a in st.players[tm]) else "other")
                add("flag on the ground", tm, cur["t0"], t, [cur["who"]] if cur["who"] is not None else [], dropped_by=cur["who"], dropper_kind=cur["dropper_kind"],
                    dropped_at=cur["dropped_at"], dropped_how=cur["how"], where=cur["where"], pos=cur["pos"], ended=endhow)
                cur = None
        if cur is not None:
            add("flag on the ground", tm, cur["t0"], over, [cur["who"]] if cur["who"] is not None else [], dropped_by=cur["who"], dropper_kind=cur["dropper_kind"],
                dropped_at=cur["dropped_at"], dropped_how=cur["how"], where=cur["where"], pos=cur["pos"], ended="match over")

    # ---- C. splits and their answers (on the old groups and round 4's `left`)
    def split_stretches(tm, t0, t1, ids, told=None):
        """Mend 5 (fa47 read 1, step L): who was on the split when, from the groups: [{t0, t1 exclusive, players, parts_players}] over its window, a
        stretch for each change of who or of how they stand: each second, the team's players whose stored why is "split" and of this split's members,
        with every team mate away and on no errand of his own (not running, defending or dead) who stands in a group with one of them; `parts_players`
        the same players by the stored group each stands in. Seconds with nobody on it are a stretch with no players. Before, a split's players were
        everyone ever on it (HC v Men: Men's split from 10:47 held four where the groups have the Ranger alone to 11:31; HC's from 13:37 left out the
        Stand Mes, in a group with the Hammer from 15:06; Men's from 5:53 had the Ranger alone on the pit NPCs from 7:18 inside a split of five).
        `told` (round 11, item 2): the split play's own reading of who is on it, each change from its told second (`M._split_end`). The stored why cannot
        name a player on the split once his spell in the attempt has run out, or while the main team's name, his run, his defence or his way back stands
        before it (`situation.away_at` gives one why, in that order), so whole stretches of a told split read as nobody (ohno v xxx 9:53 to 11:33). At such
        a second the play's players stand, `read_from` "the split play". A stretch that still has nobody says why under `nobody` (R-460)."""
        I, by_role = set(ids), {m.roles[a]: a for a in st.players[tm]}
        told_at = lambda t: next((r for u, r in reversed(told or ()) if u <= t), None)
        out = []                                                    # [t0, t1 exclusive, (sorted players, parts)] while building
        for t in range(max(int(t0), 0), min(int(t1), over) + 1):
            x = X[t]
            if x is None: who = None
            else:
                A = x["away"]
                core = {a for a in I if A.get(a, {}).get("why") == "split"}
                with_ = {b for g in x["groups"] if core & set(g["ids"][tm]) for b in g["ids"][tm]
                         if b not in core and b in A and A[b]["why"] not in ("running", "defending", "dead")}
                on = core | with_
                parts = sorted(sorted(on & set(g["ids"][tm])) for g in x["groups"] if on & set(g["ids"][tm]))
                loose = sorted(on - {b for p in parts for b in p})                 # on it, in no stored group this second
                src = None
                if not on:
                    r = told_at(t)
                    if r: on = {by_role[z] for z in r}; src = "the split play"; parts = sorted(sorted(on & set(g["ids"][tm])) for g in x["groups"] if on & set(g["ids"][tm])); loose = sorted(on - {b for p in parts for b in p})
                    else: src = "no split play told for it" if not told else "before the split play's told second" if r is None else "the split play has nobody on it either"
                who = (sorted(on), tuple(map(tuple, parts + [[b] for b in loose])), src)
            if out and out[-1][2] == who: out[-1][1] = t + 1
            else: out.append([t, t + 1, who])
        return [dict({"t0": a, "t1": b, "players": w[0], "parts_players": [list(p) for p in w[1]]}, **({} if w[2] is None else {"read_from" if w[0] else "nobody": w[2]})) if w is not None else
                {"t0": a, "t1": b, "players": [], "parts_players": [], "not_read": "no stored state"} for a, b, w in out]

    sp = []
    from moments import THEIRS
    for x in M.attempts():
        if x["kind"] != "split" or x.get("left_behind"): continue
        tm = x["tm"]
        mem = [(y, next((a for a in st.players[tm] if m.roles[a] == y["role"]), None)) for y in x["members"]]
        ids = [a for _, a in mem if a is not None]
        st0 = x["start"]                                    # round 10, item 2b: the split's start (R-1174), the start of the players on it at its told second; a later joiner never moves it
        # round 10, item 3, the record half (R-363, R-560): the record closes when the split play ends, its players gone home or back with their main team or
        # their main team come to them (`jobs.split_plays`' `M._split_end`, one reading for the play and the record), not when the attempt's window runs out.
        # An attempt the plays tell no split for (a lone player on no errand, R-381; a chase; a push on the flagger) keeps its window and says why
        se = (getattr(M, "_split_end", None) or {}).get((x["tm"], int(x["t_in"])))
        t1 = min(se["end"], over) if se is not None else min(x["t1"], over)
        halves = {"damage": float(sum(1 for a in ids if a not in backline)), "monks": float(sum(1 for a in ids if a in backline))}
        inz = {a: y.get("spans") for y, a in mem if a is not None}      # his own spells where the record keeps them (step 6a): the first read from the leaving
        theirs = any(M.zone(a, t) in THEIRS for a in ids for t in range(int(st0), int(t1) + 1, 2) if M.AL[a][min(t, M.T)] and (not inz[a] or t < inz[a][0][0] or any(s_ <= t <= e_ for s_, e_ in inz[a])))
        end = ({"by": se["by"], "attempt_t1": round(float(min(x["t1"], over)), 1), "told_stretches": se["stretches"]} if se is not None else
               {"by": None, "attempt_t1": round(float(min(x["t1"], over)), 1),
                "not_read": "no split play told for this attempt (a lone player on no errand, a chase or a push on the flagger): the attempt's window kept"})
        sp.append({"tm": tm, "t0": st0, "t1": t1, "ids": ids, "x": x, "halves": halves, "theirs": theirs, "not_read": [y["role"] for y, a in mem if a is None], "end": end})
    # round 10, item 2a (step 0's trace, r10-item2-rule.md): an answer is read from the defence of its own split only. `situation`'s "defending" pools
    # every split of the other team, so 55 of the 72 answers that started before their told second started on the defence of an earlier split that had
    # ended before this one was told (Men v hold: Men's Ranger from 18:51 on hold's split of 17:38 to 19:14, for hold's split told 20:20). His own
    # defence of this split is this record's answer from its told second and `facts3.split_answer`'s answerers from its arrival for this split
    import facts3
    FA = {(r["tm"], r["split"]["t_in"], r["split"]["t_end"], tuple(r["split"]["members"])): (r["arrived"], {a for a in st.players[r["tm"]] if m.roles[a] in r["answerers"]})
          for r in facts3.split_answer(M)}
    for s in sp:
        tm, x = s["tm"], s["x"]
        lone = x.get("solo") == "other"                     # R-381: a lone player who hits no NPC and trades no damage is not splitting (the plays skip him)
        both =[o for o in sp if o["tm"] != tm and o["t0"] <= s["t1"] and o["t1"] >= s["t0"] and o["x"].get("solo") != "other"]
        tells = [{"other_split_t0": round(o["t0"], 1), "other_players": o["ids"], "left_first": "this" if s["t0"] < o["t0"] else "other" if o["t0"] < s["t0"] else "same second",
                  "headed_for_their_base": {"this": s["theirs"], "other": o["theirs"]},
                  "already_out_as_an_answer": {"this": any((away(s["t0"]) or {}).get(a, {}).get("why") == "defending" for a in s["ids"]),
                                               "other": any((away(o["t0"]) or {}).get(a, {}).get("why") == "defending" for a in o["ids"])}} for o in both]
        if not lone: add("split", tm, s["t0"], s["t1"], s["ids"], halves=s["halves"], solo=x.get("solo"), arrived=x.get("t_in"), members_not_read=s["not_read"],
            groups=OLD_GROUPS + "; its start is round 4's `left`", both_out=tells, stretches=split_stretches(tm, s["t0"], s["t1"], s["ids"], s["end"].get("told_stretches")),
            players_are="everyone ever on it (the split record's members); who was on it when is in `stretches`", arrival=x["arrival"], end=s["end"], ways=ways.split_ways(M, x))
        foe = 3 - tm
        dfn = list(x["answer"].get("ids") or [])
        arr, fa_ids = FA.get((foe, x["t_in"], x["t1"], tuple(m.roles[a] for a in x["ids"])), (None, set()))
        def own(a, t):                                      # his defence of this split at t: the record's answer from the told second, facts3's from its arrival
            return (x["t_in"] <= t <= s["t1"]) or (a in fa_ids and arr is not None and arr <= t <= s["t1"])     # to the split's end (item 3)
        defending = lambda t, a: (away(t) or {}).get(a, {}).get("why") == "defending"
        first = next((t for t in range(int(s["t0"]), int(s["t1"]) + 1) if any(defending(t, a) and own(a, t) for a in dfn)), None)
        nm = sum(1 for a in dfn if a in backline); nd = len(dfn) - nm
        cls = "nobody sent" if not dfn else "a monk sent" if (nm, nd) == (1, 0) else "a damage dealer sent" if (nm, nd) == (0, 1) else "more"
        a0 = first if first is not None else (x["t_in"] if not dfn else None)
        kw = dict(sent=cls, halves_sent={"damage": float(nd), "monks": float(nm)}, split_t0=round(s["t0"], 1), split_players=s["ids"], groups=OLD_GROUPS,
                  split_arrival=x["arrival"])                # round 10, item 1: when the split truly arrived on their ground and how big, beside its told second (`arrived`)
        if a0 is not None and a0 < x["t_in"]:               # the split stood on their ground before it was told (facts3's arrival up to 10 s before): no clamp
            kw["stood_on_their_ground_before_told"] = {"s": round(x["t_in"] - a0, 1), "arrived": round(arr, 1) if arr is not None else None,
                                                       "note": "the split stood on their ground before it was told"}
        if lone:
            # round 10 (batch read 16 section 6 point 4): a lone player the split record calls `solo` "other" (R-381: he hits no NPC and trades no
            # damage with a defender, so he is not splitting) is off the split list; stored under its reason (R-460), with who went to meet him as
            # fields, never an "answer to a split" decision
            add("lone player out", tm, s["t0"], s["t1"], s["ids"], why="not splitting (R-381): a lone player who hits no NPC and trades no damage with a defender",
                solo=x.get("solo"), arrived=x.get("t_in"), members_not_read=s["not_read"], stretches=split_stretches(tm, s["t0"], s["t1"], s["ids"], s["end"].get("told_stretches")),
                arrival=x["arrival"], met_by=dfn, met_by_from=round(a0, 1) if a0 is not None else None, sent=cls, halves_sent=kw["halves_sent"])
            continue
        if a0 is None:
            other = any(defending(t, a) for t in range(int(s["t0"]), int(s["t1"]) + 1) for a in dfn)
            kw["not_read"] = ("answerers named, none read defending this split" if other else
                              "answerers named, but no 'defending' second of theirs in the state: no start")
            add("answer to a split", foe, s["t0"], s["t1"], dfn, window=False, **kw)
        else: add("answer to a split", foe, a0, s["t1"], dfn, **kw)

    # ---- D. the flag brought into a fight (R-1085): carried, never the flag held in hand at the stand (a field on the run, answer 3)
    def handed_here(tm, c, t0, t):
        """Mend 3 (fa47 read 1, step L): a flag the stored state has on the ground at the second its carrier leaves the fight is handed on when his carry
        that ended then is taken up by a team mate as the same run (`Moments.handed_on`, the one reading of a flag handed on: R-580, R-504, R-630).
        Before, a put-down of a third of a second between two carries was read as a drop (HC v Men 7:12: the Mes/A to the AoB Derv)."""
        for L in lives:
            if L["team"] != tm: continue
            cs = L["carries"]
            for i, c1 in enumerate(cs[:-1]):
                if c1[0] == c and c1[2] is not None and t0 - 1 <= c1[2] <= t + 1 and cs[i + 1][0] != c and M.handed_on(c1, cs[i + 1]): return True
        return False

    DR = [d for d in flagstate.drops(M) if d["t"] >= 0]

    def into_fight(tm, c, t0, t):
        """Round 11, item 5 (R-1085: carried in "where a hand-off (to a Mesmer, say) or a drop was open"; his three ways: drop it, hand it off, run it in):
        `brought`: "brought in" where he had the flag before the fight had him (carrying it the second before), else "taken up in the fight".
        `handoff_open`: the seconds of the window a hand-off was open, a living team mate who is no weapon character within an aggro bubble of him (R-630's
        hand-off; `to`, each such team mate and his seconds), and `enemy_near_s` of them with a living enemy within an aggro bubble (R-623, R-626: the risk
        of a return); `at_start` whether it was open as the window began. A drop is always open to a living carrier, so it is no field.
        `put_down`: where he put it down inside the window, what became of it (`flagstate.drops`)."""
        near = lambda b, u: M.AL[b][u] and M.P[b][u] and math.dist(M.P[b][u][:2], M.P[c][u][:2]) <= FIGHT_CLOSE
        to, n, risk, first = collections.Counter(), 0, 0, None
        for u in range(t0, max(t, t0 + 1)):
            if u > M.T or not M.AL[c][u] or not M.P[c][u]: continue
            who = [b for b in st.players[tm] if b != c and not weapon_character(m, b) and near(b, u)]
            if u == t0: first = bool(who)
            if not who: continue
            n += 1; to.update(who); risk += any(near(b, u) for b in st.players[3 - tm])
        d = next((d for d in DR if d["by"] == c and t0 - 1 <= d["t"] <= t + 1), None)
        return {"brought": "brought in" if t0 > 0 and M.carrying(c, t0 - 1) else "taken up in the fight",
                "handoff_open": {"s": n, "at_start": first, "enemy_near_s": risk, "to": [{"who": b, "s": k, "kind": monk_kind(m, b) or "other"} for b, k in to.most_common()]},
                "put_down": None if d is None else {k: d[k] for k in ("t", "why", "then", "taken_by", "lay_s", "lost")}}

    cur = {}
    for t in range(0, over + 1):
        x = X[t]
        if x is None: continue
        now = {}
        for f in x["flags"]:
            c = f.get("carrier")
            if c is None or f.get("brought_up") or f["standing"] != "carried": continue
            g = next((g for g in x["groups"] if c in g["ids"][f["tm"]]), None)
            if g is not None and g["ids"][3 - f["tm"]]: now[(f["tm"], c)] = True
        for k in now:
            if k not in cur: cur[k] = t
        for k in list(cur):
            if k in now: continue
            t0 = cur.pop(k); tm, c = k
            fl = flag(t, tm)
            dead_c = any(t - 3 <= dt <= t for dt in deaths[c])
            if fl is None: how = "not read"
            elif fl["standing"] == "at home": how = "capped" if any(abs(ct - t) <= 3 and h == tm for ct, h in caps) else "returned or capped unseen"
            elif fl.get("carrier") == c: how = "left the fight carrying"
            elif fl.get("carrier"): how = "handed off"
            elif fl["standing"] == "on the ground" and not dead_c and handed_here(tm, c, t0, t): how = "handed off"
            elif fl["standing"] == "on the ground": how = "dead, dropped" if dead_c else "dropped"
            else: how = fl["standing"]
            branch = "handed off" if how == "handed off" else "dropped" if how in ("dropped", "dead, dropped") else "carried in"
            life = next((L for L in lives if L["team"] == tm and L["start"] <= t0 and (L["end"] is None or t0 < L["end"])), None)
            fate = None
            if life is not None:
                fate = {"how": life["how"], "end": round(life["end"], 1) if life["end"] is not None else None,
                        "s_to_cap": round(life["end"] - t0, 1) if life["how"] == "captured" and life["end"] is not None else None}
            add("flag in a fight", tm, t0, t, [c], carrier=c, carrier_kind="weapon character" if weapon_character(m, c) else monk_kind(m, c) or "other",
                branch=branch, how=how, flag_fate=fate, groups=OLD_GROUPS, **into_fight(tm, c, t0, t))
        if t == over:
            for (tm, c), t0 in cur.items():
                add("flag in a fight", tm, t0, over, [c], carrier=c, carrier_kind="weapon character" if weapon_character(m, c) else monk_kind(m, c) or "other",
                    branch="carried in", how="match over", flag_fate=None, groups=OLD_GROUPS, **into_fight(tm, c, t0, over))

    # ---- R9-3b: what teams usually got, stored beside the decisions the record already finds (quoted from RESULTS.md, never recomputed)
    import tested
    I_ = getattr(M, "_decision_inputs", None)
    if I_ is None or I_.get("plays") is None:
        raise ValueError("decisions R9-3b: the match's plays are not handed on (tested.add runs before the record of decisions); TB's class is read from them")
    TBA = {(p["split"]["tm"], p["split"]["left"]): p["tested_call"] for p in I_["plays"]       # the tested reading's answer on each split (tested.split_answers), by the split attempt it reads
           if p["play"] == "split" and p["side"] == "defender" and isinstance(p.get("split"), dict) and isinstance(p.get("tested_call"), dict)
           and p["tested_call"].get("reading") == "the answer to a split"}
    SPL = {(3 - s["tm"], round(s["t0"], 1), tuple(s["ids"])): int(s["x"]["start"]) for s in sp}   # the record's split, to the attempt it was read from (by `split.left`, the start, R-1174)
    TR = tested.flag_runs(M)                                 # H29's spot, the reading TA's two cells were cut on: a run of theirs whose carrier has left his base
    for d in D:
        if d["kind"] == "after our cap":
            ct, tm = d["cap"], d["tm"]
            on_way = any(q["tm"] == 3 - tm and q["leave"] < ct and (q["end"] is None or q["end"] > ct) for q in TR)
            w = d["wait_s"]
            choice = ("double run" if w is not None and w < 0 else "run again (0 to 10 s)" if w is not None and w <= 10
                      else "10 to 45 s (shown apart)" if w is not None and w < 45 else "stay (no set-off inside 45 s)")
            outside = (["R-1014 says they could not run at the cap"] if d["could_not"] else []) + ([f"under {TA_LEFT_S} s of the match left"] if over - ct < TA_LEFT_S else [])
            cell = "their flag on its way" if on_way else "their flag not on its way"
            d["usual"] = dict({"test": "TA", "cell": cell, "choice": choice, "outside_pool": outside, "against": "staying against running again",
                               "source": TA_SOURCE, "note": USUAL_NOTE}, **TA_CELLS[cell])
        elif d["kind"] == "answer to a split":
            n_split, came = len(d["split_players"]), len(d["players"])
            arrived = next((x.get("arrived") for x in D if x["kind"] == "split" and x["tm"] == 3 - d["tm"] and x["t0"] == d["split_t0"] and x["players"] == d["split_players"]), None)
            when = arrived if arrived is not None else d["split_t0"]
            if n_split not in (2, 3) or when < TB_OPENING_S: continue
            # the class is the tested reading's, by TB's own rule (hyp-r4 tb4.py): at the join the record's own answer gave another class on 64 of the 144
            # answers the tested reading also holds (fa58 s2: more than a handful, so the class is taken from the tested reading)
            v = TBA.get((3 - d["tm"], SPL.get((d["tm"], d["split_t0"], tuple(d["split_players"])))))
            outside = [f"under {TB_LEFT_S} s of the match left"] if over - d["t0"] < TB_LEFT_S else []
            if v is None:
                ans, sent, came = None, None, None
                outside.append("the tested reading holds no answer on this split (TB's pool is cut from it), so no class")
            else:
                sent, came, who_ = v["sent"], v["came"] or 0, v["who"] or []
                ans = ("nobody" if came == 0 else "the 8 Monk alone" if came == 1 and v.get("monk8") and len(who_) == 1 else "one other player alone" if came == 1
                       else "fewer than came, two or more" if came < sent else "as many or more")
                if sent not in (2, 3): outside.append(f"the tested reading reads a split of {sent}")
            u = {"test": "TB", "split_of": n_split, "came": came, "answer": ans, "arrived": round(when, 1), "tested_sent": sent,
                 "class_from": "the tested reading's answer on the same split (tested.split_answers), by TB's rule",
                 "outside_pool": outside, "unit": "pit NPCs lost in 90 s, against sending as many or more", "source": TB_SOURCE, "note": USUAL_NOTE}
            u.update(TB_ANSWERS[ans] if ans in TB_ANSWERS else {"size": None, "verdict": None, "base": "the answer TB compares the others against" if ans else None})
            d["usual"] = u

    # ---- R9-3c: the three kinds of play the engine reads and the record did not carry, taken from the play or the stored reading as it is (no new reading,
    # no new constant). Their ids follow the others', so every id the record held before is the same
    D.sort(key=lambda d: (d["t0"], d["tm"], d["kind"]))
    for i, d in enumerate(D): d["id"] = f"d{i}"
    N = _joined(M, D)
    N.sort(key=lambda d: (d["t0"], d["tm"], d["kind"]))
    for i, d in enumerate(N): d["id"] = f"d{len(D) + i}"
    D += N

    # ---- round 11, item 5: a flag dropped to answer a split (R-923). Its ids follow every other's, so every id the record held before is the same
    Q = _dropped_for_split(M, X, sp, over)
    for i, d in enumerate(Q): d["id"] = f"d{len(D) + i}"
    D += Q

    # ---- R-1183 (round 10, item 12): five held results, stored beside every decision of their kind as facts only (sizes as filed; read by nothing, R-496)
    for d in D:
        if d["kind"] in HELD: d["held_results"] = [dict(h, source=HELD_SOURCE, note=HELD_NOTE) for h in HELD[d["kind"]]]
    import heldfacts; heldfacts.on_decisions(M, D)      # round 12, job H (item 15, R-1183): H57, T6b and H21-cost on every flag run and double run, `held_reading`; stored, read by nothing (R-496)

    # ---- the common fields of every decision
    for d in D:
        tm, a, b = d["tm"], d["t0"], d["t1"]
        d["link"] = LINK.format(rid=rid)
        d["s"] = round(b - a, 1)
        d["numbers"] = numbers(tm, a, b)
        d["before"] = numbers(tm, a - BEFORE_S, a) if a >= BEFORE_S else {"not_read": "the 30 s before reach back past 0:00"}
        d["fights"] = fights(tm, a, b, d["players"], carrier=d.get("carrier"))
        d["fights_before"] = fights(tm, a - BEFORE_S, a, d["players"]) if a >= BEFORE_S else None
        d["elsewhere"] = elsewhere(tm, a, b)
        d["kills_ahead"] = kills_ahead(tm, a)
        d["band"] = {"own": {"start": band(tm, a), "end": band(tm, b)}, "theirs": {"start": band(3 - tm, a), "end": band(3 - tm, b)}}
        if "could_run_at_cap" not in d:
            f, A = flag(a, tm), away(a)
            d["could_run"] = could_run(M, tm, a, flag=f, away=A) if f is not None and A is not None else {"passes": None, "why": ["no stored state at this second"]}
        prev = [e for e in D if e is not d and e["tm"] == tm and e["kind"] == d["kind"] and e["t0"] < a]
        d["prev"] = max(prev, key=lambda e: e["t0"])["id"] if prev else None
        d["overlaps"] = [[e["id"], e["kind"]] for e in D if e is not d and e["tm"] == tm and e["t0"] <= b and e["t1"] >= a]
        d["no_kill"] = {"job_stretch": [j for j, x in enumerate(job_stretch or []) if x.get("team") == tm and x["t0"] <= b and x["t1"] >= a],
                        "kills_made": d["numbers"]["their_deaths"], "usual": "not stored: item 11's table over the counted matches prices the terms seconds"}
    return {"decisions": D, "cells": [list(k) for k, _ in sorted(cells.items(), key=lambda x: x[1])], "bodies": bodies(M, over, team_of, deaths, away, band, AW, LEFT),
            "last_set_off": _last_set_off(M, rs, lives, caps, over), "flag_lives_check": _lives_check(M, lives, team_of)}


def _lives_check(M, lives, team_of):
    """Round 11 item 1, step 1 (one capture, one life): each team's captured lives against the observer's capture events, and the pickups taken out
    as no carry (`Moments.ghost_caps`). The two counts are stored side by side; where they differ the match stops (R-460: 0 of the 82 differ)."""
    out = {}
    for tm in (1, 2):
        n = sum(1 for L in lives if L["team"] == tm and L["how"] == "captured")
        e = sum(1 for t, typ, a in M.flag_ev if typ == "flagstand_captured" and team_of.get(a) == tm)
        if n != e: raise ValueError(f"decisions: {M.m.tag[tm]} has {n} captured flag lives against {e} capture events of the observer (one capture, one life)")
        out[str(tm)] = {"captured_lives": n, "capture_events": e, "differ": n != e,
                        "ghost_pickups": [{"carrier": g["a"], "t": round(g["t"], 1), "pickup": round(g["pickup"], 1)} for g in getattr(M, "ghost_caps", []) if g["team"] == tm],
                        "pickup_just_before_cap": [{"carrier": L.get("capper"), "pickup": round(L["start"], 1), "cap": round(L["end"], 1)} for L in lives
                                                   if L["team"] == tm and L["how"] == "captured" and L["end"] - L["start"] < 5]}
    return out


def _last_set_off(M, rs, lives, caps, over):
    """Round 11 item 1, step 4 (R-1193; R-1018's replacement for "their boost 30 s away"): for every boost of the other team that fell due, the last
    second anybody of this team could still have set off from the stand for a run and capped before it. Measured, not set: the walk home is the
    hall's walk from the stand to the team's spawn at the median pace of the team's own walks home in this match (`run_starts`); the way in is the
    team's fastest captured run in this match carried by one player without a put-down, pickup to cap. Where either is missing it is not read, and
    said (R-460). A boost that fell due and was stopped by a cap first is listed too (`landed` false). Read by nothing."""
    out = {}
    if M.hall is None: return {"not_read": "no hall"}
    allc = sorted(caps) + [(over + 1, None)]
    for tm in (1, 2):
        pace = [q["walk_pace"] for q in rs if q["tm"] == tm and q.get("walk_pace")]
        ins = [L["end"] - L["start"] for L in lives if L["team"] == tm and L["how"] == "captured" and len(L["carries"]) == 1 and L["start"] >= 0 and L["end"] - L["start"] >= 5]
        home = M.hall.walk(M.hall.stand, M.spawn[tm])
        if not pace or not ins or home is None:
            out[str(tm)] = {"not_read": "no walk home of this team is read" if not pace else "no flag of this team was carried in by one player without a put-down" if not ins else "no walk from the stand to the spawn"}
            continue
        walk_s, in_s = round(home / statistics.median(pace), 1), round(min(ins), 1)
        due = []
        for (c, h), (c2, _) in zip(allc, allc[1:]):
            if h != 3 - tm: continue
            k = 1
            while c + BOOST_EVERY * (k - 1) < c2:
                b = c + BOOST_EVERY * k
                if b > over + BOOST_EVERY: break
                due.append({"boost": round(b, 1), "landed": bool(b < c2 and b <= over), "last_set_off": round(b - walk_s - in_s, 1)}); k += 1
        out[str(tm)] = {"walk_home_s": walk_s, "way_in_s": in_s, "need_s": round(walk_s + in_s, 1), "walks_read": len(pace), "runs_read": len(ins), "their_boosts": due}
    return out


def _joined(M, D):
    """R9-3c (Fable Analysis 57's read 1, section 8): the three kinds of play the engine already reads that the record did not carry, each taken as
    it is from the play or the stored reading it comes from, put on the record with the fields every decision has:
      push on their runner   each "push flagger" play (`jobs.push_plays`, R-371, R-573): who went, whether a backline monk went (`common.monk_kind`,
                             R-698), the runner pushed and the push records the play holds; whether it was the pushing team's main team
      res in the field       each death whose stored res facts (`tested.res_facts`, H33's reading, on `execution.deaths`) have him up again before the
                             base res: who was resed, who resed him (finished res casts), when, and the seconds from his standing to the base res
      collapse               each defender's split play called "collapse" or "full collapse" (`jobs.split_plays`, R-441, R-511): who came
    The plays and deaths are the match's own (`tested.add` hands them on); a match read without them stops (R-460)."""
    m, st, over = M.m, M.st, int(M.over)
    I = getattr(M, "_decision_inputs", None)
    if I is None or I.get("plays") is None or I.get("deaths") is None:
        raise ValueError("decisions R9-3c: the match's plays and deaths are not handed on (tested.add runs before the record of decisions)")
    agent = lambda tm, r: next((a for a in st.players[tm] if m.roles[a] == r), None)
    def ids(tm, roles): return [a for a in (agent(tm, r) for r in roles) if a is not None]
    out = []
    def put(kind, tm, t0, t1, players, **kw):
        out.append(dict({"kind": kind, "tm": tm, "t0": round(float(t0), 1), "t1": round(float(max(t1, t0)), 1), "players": list(players)}, **kw))
    for p in I["plays"]:
        if p["play"] == "push flagger":
            tm, foe = p["tm"], 3 - p["tm"]
            who = ids(tm, p["who"])
            monks = [a for a in who if monk_kind(m, a) == "backline"]
            pushes = [{"runner": agent(foe, r), "t": round(float(t), 1), "t1": round(float(t1), 1)} for r, t, t1 in p.get("pushes") or ()]
            put("push on their runner", tm, p["t0"], p["t1"], who, runner=pushes[0]["runner"] if pushes else None, monk_went=bool(monks), monks_went=monks,
                main_team=bool(p.get("main")), pushers_n=p.get("pushers"), pushes=pushes, flag=p["beside"].get("flag"), helped=ids(foe, p["beside"].get("helped") or ()),
                from_play="push flagger", play_met=p["met"], roles_not_read=[r for r in p["who"] if agent(tm, r) is None])
        elif p["play"] == "split" and p["side"] == "defender" and p.get("call") in ("collapse", "full collapse"):
            tm = p["tm"]
            sp = p.get("split") if isinstance(p.get("split"), dict) else {}
            put("collapse", tm, p["t0"], p["t1"], ids(tm, p["who"]), call=p["call"], split_size=p.get("size"), defenders=p.get("defenders"),
                change=bool(p.get("change")), of=p.get("of"), split_id=sp.get("id"), from_play="split, defender", play_met=p["met"],
                roles_not_read=[r for r in p["who"] if agent(tm, r) is None])
    for x in I["deaths"]:
        f = x.get("tested_call")
        if not isinstance(f, dict) or f.get("reading") != "a death at the main fight and the res" or not f.get("back_before_res"): continue
        a, td = x["id"], float(x["t"])
        if td >= over: continue
        tm = m.team(a)
        done = [c for c in f["res_casts"] if c["finished"]]
        by = list(dict.fromkeys(a_ for a_ in (agent(tm, c["by"]) for c in done) if a_ is not None))
        first = done[0]["t"] if done else f["res_casts"][0]["t"] if f["res_casts"] else None
        base = round(td + f["res_in"], 1)
        up = f["up"]
        put("res in the field", tm, first if first is not None else up, up, [a] + [b for b in by if b != a], who=a, resed_by=by, died=round(td, 1),
            res_cast=first, up=up, base_res=base, s_to_base_res=round(base - up, 1), res_in_at_death=f["res_in"], call=f["call"], in_main=f["in_main"],
            from_reading="tested.res_facts (H33), on execution.deaths")
    return out


def _dropped_for_split(M, X, sp, over):
    """A flag dropped to answer a split (round 11, item 5; R-923: "a runner dropping the flag to answer a split (the Mes/A drops it and goes to defend against the
    Ranger's split)", Men v RACK 3:53; his commentary on HC v Men, 7:17: the Mesmer "drops it to the dervish so that he can defend the ranger"). Identified
    only: nothing says it was right. One record a put-down, from the put-down to the flag's take-up or return:
      whose drop      a player alive who put his team's flag down after 0:00 (`flagstate.drops`), in a team mate's reach ("handed on") or alone ("dropped"):
                      both of his examples have team mates by him
      a split on      at that second, either a split of the other team on the record, its players by the stored "split" why; or players in the fight with him, or
                      pushing him, as he put it down, who stay on his ground SPLIT_GAP_S after, or die there (R-530's test of a push against a split), from when
                      they are away from their own main team (Men's Ranger and Hammer, 4:01: the rest of Men had left them; the push record had ended by then)
      to answer it    the next thing he does is answer that split for R-350's 12 s: in one stored group with one of its players, begun with both on his own ground
                      (the same fight followed out to the field is the same answer), or counted in its defence (the stored "defending" why). Dying, taking a
                      flag up again, or 12 s back with his main team or on another errand without it comes first: not this
    Stored: `dropped_by`, `how`, `place`, how long it lay (`lay_s`), `then`, `taken_by`, `lost` ("returned", "the other team capped"), `split_from`, `split_players`
    (those he fights, or the split he defends against), `met` (whether he was in a fight with it or only counted in its defence), `split_t0`, `fights_it_from`, `to_it_s` (from the put-down), `on_him_at_drop` (he was fighting it as he put it down), and `part_run`: the
    carry that ended there is one the engine reads as a part-run (R-535, R-536: the flag taken part of the way by a player who has to be back for a split).
    Both hold for HC v Men's Mes/A at 7:12, so the two are kept side by side and neither is cut by the other."""
    import flagstate
    from moments import HOME_GROUND
    m, st = M.m, M.st
    out = []
    for d in flagstate.drops(M):
        a, tm, t = d["by"], d["tm"], d["t"]
        if d["before_clock"] or d["why"] == "died" or t >= over: continue
        foe, u0, own = 3 - tm, int(t), st.side.get(tm)
        if own is None: continue
        def home(b, u):
            if not (0 <= u <= M.T and M.AL[b][u] and M.P[b][u]): return False
            k, s = M.place_at(b, u)
            return s == own and k in HOME_GROUND
        def stays(b):
            """R-530: does he stay on this ground SPLIT_GAP_S after the flag was put down, or die there?"""
            u = u0
            while u < u0 + SPLIT_GAP_S:
                if not home(b, u): return u > u0 and u <= M.T and not M.AL[b][u]
                u += 1
            return True
        splits = [s for s in sp if s["tm"] == foe and s["x"].get("solo") != "other" and s["t0"] <= t <= s["t1"]]
        g0 = next((g["ids"][foe] for g in (X[u0] or {"groups": []})["groups"] if a in g["ids"][tm]), ())
        on_him = set(g0) | {b for r in M.flag_pushes() if r["flagger"] == a and r["t"] <= t <= r["t1"] + PUSHFLAG_GAP_S for b in r["ids"]}
        stayed = {b for b in on_him if monk_kind(m, b) != "backline" and stays(b)}
        if not splits and not stayed: continue
        def facing(u, met):
            """The players of that split he is in a fight with at u: on his own ground, or (one of `met`, the fight already begun there) wherever it has gone."""
            x = X[u]
            g = next((g for g in x["groups"] if a in g["ids"][tm]), None) if x is not None else None
            if g is None: return set()
            A, at = x["away"], home(a, u)
            return {b for b in g["ids"][foe] if (b in met and a in A) or (at and home(b, u) and ((b in stayed and b in A) or (
                A.get(b, {}).get("why") == "split" and any(b in s["ids"] and u <= s["t1"] for s in splits))))}
        def defended(u):
            """The split's players while he is counted in a split's defence at u (`situation`'s "defending") with that split still on."""
            A = X[u]["away"] if X[u] is not None else {}
            return {b for s in splits if u <= s["t1"] for b in s["ids"] if A.get(b, {}).get("why") == "split"} if A.get(a, {}).get("why") == "defending" else set()
        run, other, v, who, met = 0, 0, None, collections.Counter(), set()
        for u in range(u0, over + 1):
            if not M.AL[a][min(u, M.T)] or (u > t + 1 and M.carrying(a, u)): break
            f = facing(u, met); F = f or defended(u)
            if F:
                if not run: who = collections.Counter()
                run += 1; other = 0; who.update(F); met |= f
                if run >= JOIN: v = u - JOIN + 1; break
                continue
            run = 0; met = set()
            A = X[u]["away"] if X[u] is not None else None
            w = None if A is None else A.get(a, {}).get("why", "with his main team")
            other = other + 1 if w in ("with his main team", "running", "split") else 0
            if other >= JOIN: break
        if v is None: continue
        s = next((s for s in splits if set(s["ids"]) & set(who)), None)
        life = next((c for L in M.flag_lives() if L["team"] == tm for c in L["carries"] if c[0] == a and c[2] is not None and abs(c[2] - t) < 0.06), None)
        out.append({"kind": "flag dropped to answer a split", "tm": tm, "t0": round(float(t), 1), "t1": round(float(min(t + d["lay_s"], over)), 1), "players": [a], "dropped_by": a,
                    "dropper_kind": "weapon character" if weapon_character(m, a) else monk_kind(m, a) or "other", "how": d["why"], "place": d["place"],
                    "carried_from": round(float(life[1]), 1) if life is not None else None, "lay_s": d["lay_s"], "then": d["then"], "taken_by": d["taken_by"], "lost": list(d["lost"]),
                    "split_from": "a split on the record" if s is not None else "players on him who stayed (R-530)", "met": "in a fight with it" if met else "counted in its defence", "split_t0": round(s["t0"], 1) if s is not None else None,
                    "split_players": [b for b, _ in who.most_common()], "fights_it_from": v, "to_it_s": max(v - u0, 0), "on_him_at_drop": bool(facing(u0, set())),
                    "part_run": bool(life is not None and any(M.part_run_at(a, u) for u in range(max(int(life[1]), 0), u0 + 1)))})
    return sorted(out, key=lambda x: (x["t0"], x["tm"]))


# ---- the stay (R-1151, R-1162; round 9, R9-8): eight kept with the flag lead, a spare at the stand. A stored record only: no play, card, sentence or
# call reads it (R-496, R-1046). The definitions are the stay count's as built (stay-count.md "Definitions" with stay-count-2.md's mend 3), read here
# from the engine's own functions; R9-8 step 1 checks them stay for stay against that count.
STAY_FROM = 40           # a stay starts from 0:40 ...
STAY_LEFT = 130          # ... with this many seconds or more left
STAY_WINDOW = 600        # read at most this long
STAY_MAIN_MIN = 6        # A's main team (R-335) at least this many at the start
STAY_PUSH_S = 10         # a main team on the other base's ground this long: a push (dated from its first second)
STAY_DWELL_S = 15        # A's main team on its own ground, or players away, this long
STAY_WALK_S = 60         # a player walking back within this long of his res is not away
STAY_SENT_S = 45         # a player away who takes A's flag up at home within this long was sent home for it (stay-count-2.md, mend 3)
STAY_CODE = {"at home": "H", "carried": "C", "at the stand in hand": "S", "on the ground": "G"}


def _stay_seconds(M, plays, deaths_rec):
    """The per-second readings the stay is read from: the stand's owner, each flag (standing code, carrier, where it lies), the tally and the
    scoreboard's flag lead; the alive count from the deaths record (dead from the death to `after.back`); the split plays (the defender's first
    play of each split, as `tested.split_answers` reads it)."""
    import flagstate
    m, st, sb = M.m, M.st, M.sb
    over = int(M.over)
    S = []
    for u in range(0, over + 1):
        f = flagstate.flag_at(M, u)
        b = sb.at(u)
        fl = []
        for x in f["flags"]:
            s = STAY_CODE.get(x["standing"], "?"); pl = None
            if s == "G":
                l = flagstate.lying(M, x["tm"], u); pl = l.get("place") if l else None
            fl.append((s, x.get("carrier"), bool(x.get("waiting_at_stand")), pl))
        S.append((f["stand"][0], f["lead"].get(1) if 1 in f["lead"] else None, fl, b[m.tag[1]]["flag_lead"], b[m.tag[2]]["flag_lead"]))
    D = [(d["t"], d["tm"], d["id"], (d.get("after") or {}).get("back")) for d in (deaths_rec or ())]
    import tested
    spl, seen = [], set()
    for p in sorted((p for p in plays or () if p.get("play") in SPLIT_KINDS and isinstance(p.get("split"), dict) and p.get("side") == "defender"
                     and not p.get("change") and (p.get("not_clear", {}).get("told_as") or p).get("call") in tested.MAIN_CALLS), key=lambda p: p["t0"]):
        k = (p["split"]["id"], p["split"]["tm"])
        if k in seen: continue
        seen.add(k)
        spl.append((_play_tm(M, p), p["t0"], p.get("t1") if p.get("t1") is not None else p["t0"]))
    return S, D, spl


def _play_tm(M, p):
    """The team of a play (the defender's team for a split's defender play)."""
    t = p.get("tm")
    if t in (1, 2): return t
    return next(tm for tm in M.st.teams if M.m.tag[tm] == p.get("team"))


def stays(M, plays, deaths_rec):
    """Every stay of both teams (R-1151, R-1162), as the stay count built it. Team A at second u: the stand A's; A's flag a spare at the stand (in hand
    within cap reach, on the ground at the stand, or carried by a player at the stand or greater stand); their flag at home or carried
    `common.STAY_THEIR_FLAG_S` or less since its pickup; both teams eight alive; no split out; A's main team (R-335) six or more, every living A player
    in it or at the stand or in the field, and at the stand or in the field by most; B's main team off A's ground; from 0:40 with 130 s left.
    It ends at the first of: sent home (A takes its flag up at home, dated to when that player left A's main team; resed at home, at the pickup); a
    split play of either team; a main team on the other base's ground 10 s (push); A's main team on its own ground 15 s (back); a living A player,
    not walking back from his res and not the spare's carrier, on a base's ground out of A's main team 15 s (away A; one who then takes A's flag up
    at home inside 45 s was sent home); two such B players (away B); the match over; 600 s. A kill or a death ends nothing."""
    from common import STAY_THEIR_FLAG_S, STAY_HOLD_S
    m, st = M.m, M.st
    over = int(M.over)
    S, DTH, SPL = _stay_seconds(M, plays, deaths_rec)
    N = len(S)
    side = dict(st.side)
    players = {tm: list(st.players[tm]) for tm in st.teams}

    def alive(tm, t): return 8 - sum(1 for td, dtm, _a, back in DTH if dtm == tm and td is not None and td <= t and (back is None or t < back))
    def split_out(u): return any(a is not None and a <= u <= (b if b is not None else a) for _tm, a, b in SPL)
    def walker(tm, a, u): return any(dtm == tm and w == a and back is not None and 0 <= u - back <= STAY_WALK_S for _td, dtm, w, back in DTH)
    def maj(mset, pc):
        c = collections.Counter(pc.get(a) for a in mset if pc.get(a)); return c.most_common(1)[0][0] if c else None

    sec = {}
    def at(u):
        """(A's main team, B's, each living player's place class) at u: 's' stand or greater stand, 'f' the field on his own half, 'g' the field
        on theirs, 'o' his own ground, 'e' the other team's ground, 'p' the other team's pit."""
        if u in sec: return sec[u]
        if u > M.T: sec[u] = None; return None
        mains = {tm: M.main_alive(tm, u) for tm in (1, 2)}
        pc = {}
        for tm in (1, 2):
            for a in players[tm]:
                if not (M.AL[a][u] and M.P[a][u]): continue
                k, s = M.place_at(a, u)
                if k in ("stand", "greater stand"): c = "s"
                elif k == "field": c = "f" if s == side.get(tm) else "g"
                elif s == side.get(tm): c = "o"
                else: c = "p" if k == "pit" else "e"
                pc[a] = c
        sec[u] = (mains[1], mains[2], pc)
        return sec[u]

    FP = [p for p in M.flag_pushes()]
    def kind(tm, a, v, pc):
        if any(p["tm"] == tm and a in p["ids"] and p["t"] - 2 <= v <= p["t1"] + 2 for p in FP): return "out to push their runner"
        return "gone home (a defender)" if pc[a] == "o" else "on their ground (a split not recorded)"

    def spare(tm, u):
        f = S[u][2][tm - 1]; x = at(u)
        if f[0] == "S": return "in hand"
        if f[0] == "G" and f[3] == "stand": return "on the ground"
        if f[0] == "C" and f[1] is not None and x is not None and x[2].get(f[1]) == "s": return "in hand"
        return None

    # their flag's carry age, and the candidate starts
    age = {1: [None] * N, 2: [None] * N}
    for tm in (1, 2):
        a = None
        for u in range(N):
            if S[u][2][tm - 1][0] == "C": a = (a if a is not None and S[u - 1][2][tm - 1][0] == "C" else u)
            else: a = None
            age[tm][u] = None if a is None else u - a
    cand = []
    for tm in (1, 2):
        i = tm - 1
        for u in range(STAY_FROM, N):
            if over - u < STAY_LEFT: break
            own, _ld, fl = S[u][0], S[u][1], S[u][2]
            if own != tm: continue
            f, g = fl[i], fl[1 - i]
            if not (f[0] == "S" or (f[0] == "G" and f[3] == "stand") or f[0] == "C"): continue
            if not (g[0] == "H" or (STAY_THEIR_FLAG_S is None or (g[0] == "C" and age[3 - tm][u] is not None and age[3 - tm][u] <= STAY_THEIR_FLAG_S))): continue
            if alive(1, u) != 8 or alive(2, u) != 8 or split_out(u): continue
            cand.append((tm, u))
    if not cand: return []
    hi = min(max(u for _, u in cand) + STAY_WINDOW, M.T)

    def back_from(c, v, u, i):
        """The second player c left A's main team for the flag (walking back from v), and whether he was dead before he left (resed at home)."""
        d = v
        while d - 1 > u and d - 1 <= hi and at(d - 1) is not None and c not in at(d - 1)[i] and c in at(d - 1)[2]: d -= 1
        resed = d - 1 > u and d - 1 <= hi and at(d - 1) is not None and c not in at(d - 1)[2]
        return d, resed

    out = []
    for tm in (1, 2):
        i = tm - 1; busy = -1
        for _tm, u in cand:
            if _tm != tm or u <= busy or u > hi or at(u) is None: continue
            sp = spare(tm, u)
            if not sp: continue
            mA, mB, pc = at(u)[i], at(u)[1 - i], at(u)[2]
            carA = S[u][2][i][1]
            awayA = [a for a in players[tm] if a in pc and a not in mA and a != carA and pc[a] not in ("s", "f", "g")]
            if len(mA) < STAY_MAIN_MIN or awayA: continue
            if maj(mA, pc) not in ("s", "f", "g") or maj(mB, pc) in ("e", "p"): continue
            s_ = {"tm": tm, "t0": u, "spare": sp}
            # which ends were already so at the start second, but for their clocks (R9-8 step 2's print): two of theirs away, a player of ours away
            s_["ends_at_start"] = [k for k, on in (("away A", any(pc[a] in ("o", "e", "p") and not walker(tm, a, u) for a in players[tm] if a in pc and a not in mA and a != carA)),
                                                   ("away B", sum(1 for a in players[3 - tm] if a in pc and a not in mB and a != (S[u][2][1 - i][1] if S[u][2][1 - i][0] in ("C", "S") else None)
                                                                  and pc[a] in ("o", "e", "p") and not walker(3 - tm, a, u)) >= 2)) if on]
            end, why = None, None
            cnt = {k: 0 for k in ("pushA", "pushB", "backA", "awayA", "awayB")}; lastaway = {}; first = {}
            for v in range(u + 1, min(u + STAY_WINDOW + 1, over + 1)):
                if v > hi or at(v) is None: end, why = v, "window (extract)"; break
                f = S[v][2][i]; g = S[v][2][1 - i]
                if f[0] == "C" and S[v - 1][2][i][0] == "H":
                    c = f[1]; d, resed = back_from(c, v, u, i)
                    end, why = (v, "sent home: resed at home, takes it") if resed else (d, "sent home")
                    s_["runner"] = c; s_["pickup"] = v; break
                hit = [(t2, a) for t2, a, b in SPL if a is not None and u < a <= v]
                if hit:
                    end, why = int(hit[0][1]), "split A" if hit[0][0] == tm else "split B"; break
                mA, mB, pc = at(v)
                mA, mB = (mA, mB) if tm == 1 else (mB, mA)
                carA, carB = f[1] if f[0] in ("C", "S") else None, g[1] if g[0] in ("C", "S") else None
                kA, kB = maj(mA, pc), maj(mB, pc)
                awA = {a: kind(tm, a, v, pc) for a in players[tm] if a in pc and a not in mA and a != carA and pc[a] in ("o", "e", "p") and not walker(tm, a, v)}
                if awA: lastaway = awA
                flags = {"pushA": kA in ("e", "p"), "pushB": kB in ("e", "p"), "backA": kA == "o", "awayA": len(awA) >= 1,
                         "awayB": sum(1 for a in players[3 - tm] if a in pc and a not in mB and a != carB and pc[a] in ("o", "e", "p") and not walker(3 - tm, a, v)) >= 2}
                done = False
                for k, on in flags.items():
                    if on:
                        if cnt[k] == 0: first[k] = v
                        cnt[k] += 1
                        if cnt[k] >= (STAY_PUSH_S if k.startswith("push") else STAY_DWELL_S):
                            end = first[k]; why = {"pushA": "push A", "pushB": "push B", "backA": "back A", "awayA": "away A", "awayB": "away B"}[k]
                            if k == "awayA":
                                s_["away_kind"] = sorted(collections.Counter(lastaway.values()).items(), key=lambda z: -z[1])[0][0]
                                for w in range(v + 1, min(v + STAY_SENT_S + 1, N)):
                                    fw = S[w][2][i]
                                    if fw[0] == "C" and S[w - 1][2][i][0] == "H" and fw[1] in lastaway:
                                        c = fw[1]; d, resed = back_from(c, v, u, i)
                                        end, why = (w, "sent home: resed at home, takes it") if resed else (d, "sent home")
                                        s_["runner"] = c; s_["pickup"] = w; s_.pop("away_kind"); break
                            if k.startswith("push") and any(pc.get(a) == "p" for a in (mA if k == "pushA" else mB)): why += " (Lord/pit)"
                            done = True; break
                    else: cnt[k] = 0
                if done: break
            else:
                end, why = min(u + STAY_WINDOW, over), "over" if u + STAY_WINDOW >= over else "window"
            s_.update(t1=end, why=why, s=end - u)
            # a flicker (the stay's start, decided at his word: Fable Analysis 60's batch read 1, section 6): the shape was there but the eight never
            # held it. Ended by a clocked end inside that clock's own seconds (it was already under way), or held under R-350's 12 s. Not stored as a
            # stay; a later second that meets the start begins one as before.
            dw = {"push A": STAY_PUSH_S, "push B": STAY_PUSH_S, "back A": STAY_DWELL_S, "away A": STAY_DWELL_S, "away B": STAY_DWELL_S}.get(why.split(" (")[0])
            tells = ([] if STAY_HOLD_S is None else (["already under way"] if dw is not None and s_["s"] < dw else []) + (["held under 12 s"] if s_["s"] < STAY_HOLD_S else []))
            if tells: s_["flicker"] = tells
            out.append(s_); busy = end
    # ---- step 4: what each stay stores (R9-8; batch-read-1.md 1.3 and 1.4). Flickers keep only what the checks read.
    import killrate, json
    from common import SOH_REMOVED
    K = collections.defaultdict(list)
    for r in killrate.seconds(M): K[r["t"]].append(r)
    caps = sorted((round(c, 1), h) for c, h in st.caps if h in (1, 2) and c <= over)
    boosts = [(round(b, 1), h) for b, h in M._boosts() if b <= over]
    soh_bar = {a for tm in (1, 2) for a in players[tm] if any(m.sk(b) == "Shadow of Haste" for b in m.A[a].get("bar", []) if b)}
    soh_day = M.day < SOH_REMOVED

    def last_cap(tm, t): return max((c for c, h in caps if h == tm and c <= t), default=None)
    def since(tm, t):
        c = last_cap(tm, t); return None if c is None else round(t - c, 1)
    def holder(t):
        own, _s = st.stand_owner(t); return "A" if own == A_ else "B" if own == 3 - A_ else None
    def at_point(t):
        u = min(max(int(t), 0), over)
        return {"spare_at_stand": spare(A_, u), "s_since_last_cap": {"A": since(A_, t), "B": since(3 - A_, t)}}

    ENDED = {"sent home": ("sent home", "A"), "sent home: resed at home, takes it": ("sent home, resed at home", "A"),
             "split A": ("split", "B"), "split B": ("split", "A"), "push A": ("push", "A"), "push B": ("push", "B"),
             "back A": ("back on its own ground", "A"), "away A": ("players away", "A"), "away B": ("players away", "B"),
             "over": ("the match over", None), "window": ("600 s read", None), "window (extract)": ("the replay's end", None)}
    for s_ in out:
        if "flicker" in s_: continue
        A_, u, e = s_["tm"], s_["t0"], s_["t1"]
        i = A_ - 1
        how, by = ENDED[s_["why"].split(" (")[0]]
        s_["ended"] = {"how": how, "by": by, "lord_or_pit": "(Lord/pit)" in s_["why"]}
        cA = [c for c, h in caps if u < c <= e and h == A_]; cB = [c for c, h in caps if u < c <= e and h != A_]
        s_["caps"] = {"A": cA, "B": cB}
        s_["boosts"] = {"A": [b for b, h in boosts if u < b <= e and h == A_], "B": [b for b, h in boosts if u < b <= e and h != A_]}
        lead = lambda v: S[min(v, N - 1)][3] if A_ == 1 else S[min(v, N - 1)][4]
        tal = lambda v: (lambda z: None if z is None else (z if A_ == 1 else -z))(S[min(v, N - 1)][1])
        s_["flag_lead"] = {"start": lead(u), "end": lead(e)}; s_["tally"] = {"start": tal(u), "end": tal(e)}
        # the spare by the second, in runs: from, to (exclusive), "in hand", "on the ground" or None (no spare at the stand), its carrier
        runs, cur = [], None
        for v in range(u, e + 1):
            sp = spare(A_, v) if v <= hi and at(v) is not None else None
            f = S[min(v, N - 1)][2][i]
            k = (sp, f[1] if sp == "in hand" else None)
            if cur is None or (cur["spare"], cur["carrier"]) != k: cur = {"from": v, "to": v + 1, "spare": k[0], "carrier": k[1]}; runs.append(cur)
            else: cur["to"] = v + 1
        s_["spare_by_second"] = runs
        # the terms (R-1086: a carrier is no attacker; R-1101: kills and own deaths apart), and the main fight's kill terms cells (R-1084)
        pairs = {}
        cells = {}
        for v in range(u, e):
            if v > hi or at(v) is None: continue
            mA, mB = at(v)[i], at(v)[1 - i]
            f, g = S[v][2][i], S[v][2][1 - i]
            carA, carB = f[1] if f[0] in ("C", "S") else None, g[1] if g[0] in ("C", "S") else None
            a_, b_ = min(len(mA - {carA}), 8), min(len(mB - {carB}), 8)
            key = f"{a_}v{b_}"
            p = pairs.setdefault(key, {"s": 0, "kills": 0, "own_deaths": 0})
            p["s"] += 1
            for r in K.get(v, ()):
                if not r["main"]: continue
                p["kills"] += len(r["kills"][A_]); p["own_deaths"] += len(r["kills"][3 - A_])
                so, st_ = r["side"][A_], r["side"][3 - A_]
                if "terms" not in so: continue
                ck = json.dumps([list(so["terms"][:6]), list(st_["terms"][:6]) if "terms" in st_ else None])
                c = cells.setdefault(ck, {"s": 0, "kills": 0, "own_deaths": 0})
                c["s"] += 1; c["kills"] += len(r["kills"][A_]); c["own_deaths"] += len(r["kills"][3 - A_])
        dd = lambda T_: sorted(round(td, 1) for a_ in players[T_] for td in st.death_times.get(a_, ()) if u <= td < e)
        s_["terms"] = {"pairs": pairs, "deaths_anywhere": {"A": dd(A_), "B": dd(3 - A_)},
                       "note": "attackers against attackers by the second (a carrier is no attacker, R-1086); kills and own deaths in the main fight apart (R-1101); every death of either side in the stay, wherever, beside"}
        s_["kill_terms"] = {"cells": [[json.loads(k), v] for k, v in cells.items()],
                            "note": "the main fight's seconds by killrate's terms, A's cell and B's (terms[:6]), with A's kills and deaths there; the usual kills on those terms need the table over the counted matches (R-1084, R-1089) and are not stored here"}
        pkB = [v for v in range(u + 1, min(e, N - 1) + 1) if S[v][2][1 - i][0] == "C" and S[v - 1][2][1 - i][0] == "H"]
        s_["B_stayed"] = [c for c in cB if e - c >= 60 and not any(c < p <= c + 60 for p in pkB)]
        s_["B_pickups_at_home"] = pkB
        # at the end (section 10 of the talk)
        s_["at_end"] = dict(at_point(e), stand=holder(e), boost_in={"A": _boost_in(M, A_, e), "B": _boost_in(M, 3 - A_, e)})
        # the two choice points, each at its own second; at each cap: the spare left or spent, the seconds since each team's last cap
        s_["at_caps"] = [dict(at_point(c + 1), t=c, by="A" if h == A_ else "B", boost_in={"A": _boost_in(M, A_, c + 1), "B": _boost_in(M, 3 - A_, c + 1)}) for c, h in caps if u < c <= e]
        leave = s_["t1"] if how.startswith("sent home") else None
        s_["at_cap_over"] = [{"t": c, "s_to_leave_for_home": round(leave - c, 1) if leave is not None else None,
                              "else_ended_by": None if leave is not None else how, "s_to_end": round(e - c, 1)} for c in cA]
        s_["at_their_cap"] = []
        for c in cB:
            v = min(int(c) + 1, N - 1)
            sp = spare(A_, v) if v <= hi and at(v) is not None else None
            nxt = next((x for x in cA if x > c), None)
            s_["at_their_cap"].append({"t": c, "spare_at_stand": sp, "s_to_our_cap_over": round(nxt - c, 1) if nxt is not None and sp else None,
                                       "no_cap_over_before_end": bool(sp) and nxt is None})
        # Shadow of Haste (R-456): before 22 October and either flag carried by a player with the skill on his bar, from 30 s before the start to the end
        s_["soh"] = bool(soh_day and any(S[v][2][k][0] in ("C", "S") and S[v][2][k][1] in soh_bar for v in range(max(u - 30, 0), min(e, N - 1) + 1) for k in (0, 1)))
    out.sort(key=lambda s_: (s_["t0"], s_["tm"]))
    for j, s_ in enumerate(x for x in out if "flicker" not in x): s_["id"] = f"s{j}"
    return out


def _runs(flags):
    """[[t0, t1 exclusive]] for every run of True in a list of seconds."""
    out, t0 = [], None
    for t, v in enumerate(flags):
        if v and t0 is None: t0 = t
        elif not v and t0 is not None: out.append([t0, t]); t0 = None
    if t0 is not None: out.append([t0, len(flags)])
    return out


def bodies(M, over, team_of, deaths, away, band, AW, LEFT):
    """The per-match block the flag-run page reads from a trial (r5-runs' field list, 7 December 2026, the co-ordinator's choice (a)): seconds are
    whole seconds 0 to `over`, windows [t0, t1] with t1 exclusive, players by stored name. No play reads it (R-496)."""
    from energy import POOL_BANDS
    m = M.m
    nm = lambda a: f"{m.tag[m.team(a)]} {m.roles[a]}"
    secs = range(0, over + 1)
    A = [away(t) for t in secs]
    BC = {None: "-", "none in the main team": "x"}
    dmg = {tm: [0.0] * (over + 1) for tm in (1, 2)}
    for e in m.o["ev"]:
        if len(e) > 5 and e[1] == "dm" and e[3] in team_of:
            t = int(e[0] // 10)
            if 0 <= t <= over and not AW[e[3]][t] and isinstance(e[5], (int, float)): dmg[team_of[e[3]]][t] += e[5]
    import flagstate
    return {"over": over, "tags": {"1": m.tag[1], "2": m.tag[2]}, "team": {nm(a): tm for a, tm in team_of.items()},
            "flags": flagstate.record(M, over, nm),
            "kind": {nm(a): "backline monk" if monk_kind(m, a) == "backline" else "weapon character" if weapon_character(m, a) else "other" for a in team_of},
            "dead": {nm(a): _runs([not M.AL[a][min(t, M.T)] for t in secs]) for a in team_of},
            "deaths": sorted([round(dt, 1), nm(a)] for a in team_of for dt in deaths[a]),
            "split_s": _runs([x is not None and any(v["why"] in ("split", "defending") for v in x.values()) for x in A]),
            "no_state_s": _runs([x is None for x in A]),
            "errands": {nm(a): LEFT[a] for a in team_of},
            "band": {str(tm): "".join(BC[b] if b in BC else str(POOL_BANDS.index(b)) for b in (band(tm, t) for t in secs)) for tm in (1, 2)},
            "damage": {str(tm): [int(round(v)) for v in dmg[tm]] for tm in (1, 2)}}


AGENT_KEYS = {"players", "parts_players", "runner", "capper", "second_runner", "carrier", "dropped_by", "split_players", "other_players", "who",
              "monks_went", "helped", "resed_by", "met_by", "taken_out_by", "on", "landed_by", "taken_by"}


def named(D, nm):
    """The record with every agent number under AGENT_KEYS turned into his stored name by `nm` (`moments._r4_name`)."""
    def go(x, key=None):
        if isinstance(x, dict): return {k: go(v, k) for k, v in x.items()}
        if isinstance(x, list): return [go(v, key) for v in x]
        if key in AGENT_KEYS and isinstance(x, int) and not isinstance(x, bool): return nm(x)
        return x
    return go(D)
