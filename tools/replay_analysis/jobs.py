"""Plays and their jobs (docs/REDESIGN.md 2.11; R-298; Denning's rulings of 2026-11-13, R-423 to R-437).

A call is an allocation (R-425): at a moment a team has players running a flag, pushing the enemy's flagger, on a
split, defending one, collapsing on one, and the rest standing somewhere. Each part is a PLAY, read from its own record
(moments.py: the record is the work, R-362), and each play has a JOB with a success test read across the whole map.
A job runs on its own clock: to the event that ends it (R-424: a flag job until that flag is capped or returned, a
split job for the life of the split, a numbers job until the numbers are level, a delay job until help arrives or the
next base res), never a fixed 90 s. Whether the job was met is a RESULT. It is not a verdict on the call (that comes
from similar cases) and not a reading of execution (read before the result). What a play cost elsewhere is kept
beside it and is never part of its test (R-427: a test covers only what the players of the play control).

The plays (each a dict: play, side, tm, team, t0, t1, who, scenario, job, tests {words: held}, met, beside, ruled):
  flag            their run (single, or double; a hand-off to cap counts as single) against ours (stay, single run,
                  double run, a flag already in hand), R-426
  push flagger    players on the enemy's flagger: stopped, or 30% later than the hall's usual, R-427; and from the
                  flagger's side, helped or flagged through it (gap 8, R-434)
  split           each split attempt from both sides (R-428): the attacker's job is set by the answer it met; the
                  defender's by what it sent; a collapse (players leave the main fight to kill it, then go back) and a
                  full collapse are their own calls (R-429); a lone defender part-running his flag (R-430); the race
                  back when it ends (gap 6)
  numbers         a numbers difference in the main team's fight from kills, players split elsewhere or a wipe (the one
                  from a runner away is the flag decision's own consequence and is merged into it, R-431)
  boost           the enemy's boost is coming: deny it, or concede it for kills (gap 2)
  pinned          a team held in its own base or pit: hold the NPCs and lose nobody until the base res, or break out
                  (gap 1)
  base res        in the enemy's base as its dead come back: be out, or set for the fight (gap 5)
  lord            the Lord push, the final play for 28:00 (R-1184, R-1212): at most one a game, both teams, whom each sends
                  and keeps, what the send played for; the result is the match

Usage:  python3 jobs.py <report id>                     the plays of one match
        python3 jobs.py summary <file from moments.py all>   how often each job was met, by play and scenario
        python3 jobs.py bench <file from moments.py all>     rebuild data/benchmarks/flag_arrival.json
In code: plays(M, recs) -> list of plays; allocation(recs, plays) adds each moment's plays to it."""
import collections, json, os, statistics, sys
from common import (CONSEQ_S, MEET_R, OPEN_FROM_S, OPEN_BY_S, OPEN_S, STAND_R, MERGE_S, FIGHT_ACT, FIGHT_CLOSE, FIGHT_HOLD_S, HOLD_S, HANDOFF_GAP_S, REPO, READ_TO, SPLIT_STEP, SPLIT_GAP_S, FIGHT_LINK, JOIN_S, JOIN_LOOK_S, NPC_NEAR, can_kill, SOH_REMOVED, RUN_SPEED, GROUND_JUMP, RES_EVERY, BOOST_EVERY, BOOST_WARN_S, BOOST_LATE_S, LEAD_HALF, LEAD_ONE, CARRY_SPEED, PIT_R,
                    FLAG_GAIN, PART_RUN_GAIN, LATE_FLAG, ANSWER_CAP_S, COLLAPSE_VISIT_S, PINNED_S, CAST_R, LORD_PUSH_FROM, LORD_BASE_R, END_LOOK_FROM, AFTER_WIPE_MIN_S, NUMBERS_TAIL_S, FLAG_JOB_MAX_S, FLAG_LEFT_S, MAIN_BIG, TURN_S, TURN_CLOSE, SPAWN_R, PUSHFLAG_AHEAD_S, PUSHFLAG_R, PUSHFLAG_S, PUSHFLAG_GAP_S)
from state import d
from integrity import hall_npc
from common import line as _line, RETURN_R, backline_monk, carriers_out_over

HOMEG = ("pit", "base", "front door", "back door", "front footies", "back footies")
_BENCH = None


def _usual_arrival(M, tm):
    """The usual seconds from the pickup at the spawn to arriving at the stand for this hall and side: measured
    (data/benchmarks/flag_arrival.json), else the walk at carrying speed."""
    global _BENCH
    if _BENCH is None:
        p = os.path.join(REPO, "data", "benchmarks", "flag_arrival.json")
        _BENCH = json.load(open(p))["usual"] if os.path.exists(p) else {}
    v = _BENCH.get(f"{M.m.o['meta']['map']}|{M.st.side.get(tm)}")
    if v: return v
    w = M.hall.walk(M.spawn[tm], M.hall.stand) if M.hall is not None and M.spawn.get(tm) else None
    return (w / CARRY_SPEED) if w else None


class _K:
    """Counting helpers over one match."""
    def __init__(self, M):
        self.M, self.st, self.T = M, M.st, M.T
        self.deaths = {tm: sorted((td, a) for a in M.st.players[tm] for td in M.st.death_times.get(a, [])) for tm in M.st.teams}
        self.npc = M._npc_deaths()

    def died(self, tm, a, b, ids=None):
        return sum(1 for td, x in self.deaths[tm] if a < td <= b and (ids is None or x in ids))

    def died_main(self, tm, a, b):
        """Deaths of a team at its main fight: every death but those of players who were out on a split when they died
        (R-466: a flag run is held to the deaths at the main fight, not to those of a split that was collapsed on), and
        those of players who died defending an enemy split (R-499: his words on HC v Team 11:58, Team's 8 Monk at its
        own back door, "it happened on split (the flag decision didn't really affect this death at all)")."""
        M = self.M
        sp = [x for x in M.attempts() if x["kind"] == "split" and x["tm"] == tm]
        theirs = [x for x in M.attempts() if x["kind"] == "split" and x["tm"] != tm]
        on_split = lambda x_, td: any(x_ in s["ids"] and any(s_ - 2 <= td <= e_ + 8 for s_, e_ in _spans(q)) for s in sp for a_, q in zip(s["ids"], s["members"]) if a_ == x_)      # inside one of his spells (step 6a, item 8)
        def defending(x_, td):                             # within reach of an enemy split player who is out on his split just before the death
            u = min(max(int(td) - 1, 0), self.T)
            return bool(M.P[x_][u]) and any(any(s_ - 2 <= td <= e_ + 8 for s_, e_ in _spans(q)) and M.AL[a_][u] and M.P[a_][u] and d(M.P[x_][u], M.P[a_][u]) < FIGHT_LINK
                                             for s in theirs for a_, q in zip(s["ids"], s["members"]))
        return sum(1 for td, x in self.deaths[tm] if a < td <= b and not on_split(x, td) and not defending(x, td))

    def npcs(self, tm, a, b, pit=False):
        return sum(1 for u, k, kind in self.npc if k == tm and a < u <= b and kind != "guild_lord" and (not pit or kind in ("knight", "archer", "bodyguard")))

    def lead(self, tm, t): return self.M.lead_value(tm, min(max(int(t), 0), self.T))

    def gain(self, tm, a, b):
        x, y = self.lead(tm, a), self.lead(tm, b)
        return None if x is None or y is None else round(y - x, 2)

    def caps(self, tm, a, b): return [u for u, h in self.st.caps if h == tm and a < u <= b]


def _play(M, play, side, tm, t0, t1, who, scenario, job, tests, beside=None, ruled=True, any_of=None, **more):
    """tests: {words: held}, all needed; any_of: {words: held}, one needed."""
    met = all(tests.values()) and (not any_of or any(any_of.values()))
    return dict({"play": play, "side": side, "tm": tm, "team": M.m.tag[tm], "t0": int(t0), "t1": int(min(t1, M.T)), "who": list(who), "scenario": scenario, "job": job,
                 "tests": dict(tests), "any_of": dict(any_of or {}), "met": bool(met), "beside": beside or {}, "ruled": ruled}, **more)


RES_LOW_HP = 80                        # a player in their base as the res lands is low under this share of his health (Claude's draft, for the record only: no play or test reads it; a player under it dies in the 30 s after about four times as often)
OPEN_KEYS = ("stand", "split", "back", "waits")
OPEN_LATER_S = (300, 480)              # the opening is also read 5 and 8 minutes from the gates (R-590: "This plays out in a longer time period"; R-596, R-599: flags and kills at 3:00 and 5:00, the chance of winning at 5:00 and 8:00; 7:00 is "a bit too far out" and is not read)
RES_SPOT_S = 40                        # the gamble of the base res (R-601: stay and risk it, or fall out) is read this long before the res, from a team in their base with enemy dead to come back (Claude's draft: twice LEAVE_RES_S, so that a team that falls out before the last 20 s is seen leaving)
RES_SPOT_AFTER_S = (40, 100, 220)      # ... and what followed at the res, a minute after it and three minutes after it
OPEN_LATER_KEYS = ("to", "ended", "deaths", "npcs", "npc_kinds", "lord", "aggr", "morale_parts", "caps", "boosts", "lead", "lead_change", "stand")      # what the later record of an opening keeps: the hard results, and what the price of a position reads
RES_READ_S = 20                        # the base res is a decision this long before the res (the play's own t0): what the team in their base could see then is `res.early`
RES_NPC_S = 20                         # NPC damage on the players in their base is counted over this long before the reading (R-595: "NPCs on them"; for the record only, no play reads it)
RES_WORN = 300                         # heavy damage in the minute before: this much or more a player, hits and degen (R-675, his number: "Let's amend to 300 with the degen", when shown the zone on the new figure; before it 250 on the recorded hits alone, R-615, after 150, R-612)
RETURN_SOON_S = 15                     # a hand-off is returned when the enemy has the flag back within this long of the put-down (R-629, his words for the known truth: "gets returned more often in the next 15s")
RETURN_FAR = 1.5                       # ... and far from the enemy is this many aggro bubbles or more from the nearest enemy player (R-629: "at least 1.5-2 aggro bubbles away from enemy"; the nearer end of his range, the report gives 2 beside it)
RES_MORALE_BEHIND = 30                 # morale significantly lower than the enemy's (R-606, R-613: "If you have significantly lower morale than enemy, staying is probably more dangerous"): the eight's morale summed is this much or more under theirs, two deaths' worth of death penalty (Claude's draft, confirmed by him, R-616: "Yes, the draft of 30 or more under is fine")
RES_LATE_S = 720                       # the res of 12:00 and every res after it (R-603: "12 minutes is the breakpoint", the Amulet of Protection)
RES_TAKEN_S = 60                       # ... and all damage on them over this long (his "it took a lot of monk energy (i.e. they took a lot of dmg)": energy is not in the replay, damage taken is)
FLAG_AFTER_S = (60, 90, 180)           # what followed a flag decision, read at three seconds so that the effect can be followed as it grows and fades (R-543; 90 and 180 s are R-294's; 120 s was read too and dropped, R-544: it sat between the two and changed no verdict)
FOLLOWED_S = (30, 60, 90, 120, 150, 180)   # R-890: what followed a play is recorded every 30 s, so that the times a card is read at can be chosen from a record. `after` holds its own times as it did
                                       # (60, 90 and 180 s; a boost 90 and 180 s) and every reading of it is left; `followed`, beside it, holds the others. No card reads `followed`.
FLAG_BEFORE_S = 60                     # how long before a flag decision the position is read again, for the test of a call against what came before it
FLAG_TRACK_S = tuple(range(0, 241, 15))  # the seconds from their runner's set-off at which the flag lead and the holder of the stand are kept on a flag play (`track`)
FLAG_TRACK_FOR = 300                   # ... and for how long after it every cap and morale boost is kept, by its second
SPLIT_TRACK_S = (0, 15, 20, 30, 40, 45, 60, 90)  # the seconds from when a split is told at which its numbers are kept on its plays (`split.numbers`), so that the answer to it can be read at a fixed second (the split family, R-558)


# ---- the flag: their run against ours (R-426)

def _followed(M, tm, u, have=FLAG_AFTER_S):
    """What followed the second u for team tm at the times of FOLLOWED_S that the play's `after` does not hold (`Moments.consequence`, the same reading)."""
    return M.consequence(tm, u, tuple(h for h in FOLLOWED_S if h not in have))

def _carried_at_home(M, r):
    """Is every serious carry of this flag, on every second its carrier is seen, a part-run (R-535, `M.part_run_at`) or a flag held at home (R-576,
    `M.held_at`): a flag carried about at home, no run (the record of decisions stores the same reading as `flag carried at home`). A carry with no
    put-down recorded is read to its end as `Moments.carry_end` has it, as that record reads it."""
    n, L = 0, next(L for L in M.flag_lives() if L["team"] == r["tm"] and [tuple(c[:3]) for c in L["carries"]] == r["carries"])      # the flag life the run was read from
    for j, c in enumerate(L["carries"]):
        if c[0] not in r["serious"]: continue
        e0 = M.carry_end(L, j)[0]
        for u in range(max(int(c[1]), 0) // SPLIT_STEP * SPLIT_STEP, min(int(e0), M.T) + 1, SPLIT_STEP):
            if not (M.AL[c[0]][u] and M.P[c[0]][u]): continue
            if not (M.part_run_at(c[0], u) or M.held_at(c[0], u)): return False
            n += 1
    return n > 0


def _flag_rows(M):
    """The flags that were run, each with when its runner went for it: the second he set off for his spawn
    (run_starts: his walk there, not the last time he stood with his team, which can be a minute earlier), else the
    pickup when he was already there. `soh`: a carrier has Shadow of Haste on his bar (the flag mechanic since
    removed from the game: Denning sets those runs aside as examples)."""
    if getattr(M, "_frows", None) is not None: return M._frows
    out, m = [], M.m
    rs = {(r["tm"], int(r["pickup"])): r for r in M.run_starts()}
    pin = lambda tm, t: any(k == tm and a <= t <= b for k, a, b in pinned(M))
    splits = [x for x in M.attempts() if x["kind"] == "split"]
    others = [tuple(x["pts"][0]) for x in (M.hall.labels or []) if x.get("type") == "Flag stand" and x.get("pts") and d(tuple(x["pts"][0]), M.hall.stand) > 500]
    M.r472_count = []                                                     # round 11 item 1, step 3b: every second runner gone by the cap, with what R-472's exclusion read of him (a count; nothing reads it)
    first_leg = {}                                                        # ... and, for a second runner told from his going back (R-485), the flag he left his team mate capping
    from_start = set()                                                    # ... and the flags that are a double run from their start (the pair is one run, told when it starts)
    second = set()                                                        # a double run is a pair of runs (his marks, cope v Team 2:43: "derv 1 going back for next flag before 2 warrior has even capped"): the flag its second player goes back for is part of it
    for f in M.flags_record():
        by_form = (f["form"] or "").startswith("double")
        if not by_form and f["how"] != "captured": continue
        r2 = min((q for q in M.run_starts() if q["tm"] == f["tm"] and q["pickup"] > int(f["end"]) - 2), key=lambda q: q["pickup"], default=None)
        went_at = r2 and next((v for v in (r2["set_off"], r2["waited"], r2["pickup"]) if v is not None), None)
        # R-472's test, R-1078, R-1210: a player who takes the next flag up sooner than the capper could have is the second runner, wherever he came from,
        # whether or not a walk home is read on him and whenever it began, unless he hands it on to that capper (`Moments.home_second_runner`, the record's own pickup test; `home`: where he came from)
        home = M.home_second_runner(r2) if r2 is not None and f["how"] == "captured" and not M.not_run(r2) else None
        if not by_form and home is None:
            # A double run is told from when its second player goes back (R-485; R-472: "a second player goes back to run the next flag while the first is
            # still capping"), whatever the flag's own record says of its form: that record (`flag_lives`) asks where the next runner stood at the capture,
            # nearer his spawn than the stand, and a player who turned for home a few seconds before the cap still stands nearer the stand. So a team mate
            # of the capper who walked back for the next flag (`set_off`: more than 1,500 to his spawn, going for good, his team not held in its base) by
            # the cap is its second runner, and the pair is a double run from that second (his word, 2026-11-28, on the 62 plays whose runner had set off
            # before the moment he was told to answer: "My earlier rulings are correct so proceed with those"). xxx v NwAy 3:02: xxx's Dervish goes back
            # 10 s before its Mesmer caps at 3:12. A capper who goes back himself is a single run (R-472; `run_starts` reads his set-off no earlier than
            # his own cap), and a player who was at home already, and takes the next flag, is told by the form as before (DOUBLE_NEXT_S)
            if r2 is None or r2["set_off"] is None or M.m.roles[r2["a"]] == f["capper"] or M.not_run(r2) or pin(f["tm"], r2["set_off"]) or pin(f["tm"], r2["pickup"]): continue
            went_at = r2["set_off"]
        # ... a second player who goes back to run the next flag (his account of hdm v hook 5:52 to 7:24: hook's Mesmer "already on the way"). Where he came
        # from does not matter (R-1210, which takes back the exclusion of a player "home anyway" in R-472 and R-1078, Claude's reading): a player on his own
        # team's split who leaves it for home with a walk still before him was sent back (hdm v hook 6:38: hook's Mesmer leaves hook's 8 Monk and Dervish
        # out on the map, goes home and lifts the next flag at 7:26, Ritualist 2 capping at 7:07: a hook double run); one whose split came home with him
        # is asked R-472's test, the pickup (`home`; hdm v 옷옷옷옷 6:38 and 18:21, "I think those should be double run, no?"). But a player whose flag is only carried about at home, a part-run or a
        # flag held at home (R-535, R-576), has run nothing: there is no second run to pair (Team v Crew 3:59: Crew's Monk 1, home to defend, carries
        # the next flag about his base from 4:08 to 4:27). Every case is kept on `M.r472_count` with what was read, for the count
        if r2 is not None:
            on = [x for x in splits if x["tm"] == f["tm"] and any(a_ == r2["a"] and any(s_ <= went_at and e_ >= went_at - SPLIT_GAP_S for s_, e_ in _spans(qm)) for a_, qm in zip(x["ids"], x["members"]))]
            left_it = r2["set_off"] is not None and went_at == r2["set_off"] and r2.get("left_team") is not None      # he left his team mates with a walk home still before him (`left_team`)
            at_home = _carried_at_home(M, r2)
            if went_at <= int(f["end"]) + SPLIT_STEP or home is not None:
                u_ = min(max(int(went_at), 0), M.T)
                M.r472_count.append({"tm": f["tm"], "capper": f["capper"] or f["runner"], "second": m.roles[r2["a"]], "cap": int(f["end"]), "went_at": int(went_at), "set_off": r2["set_off"], "walk_from": r2.get("walk_from"),
                                     "pickup": r2["pickup"], "by_form": by_form, "on_split": bool(on), "left_it": left_it, "carried_at_home": at_home, "home": home,
                                     "stood": list(M.place_at(r2["a"], u_)) if M.AL[r2["a"]][u_] and M.P[r2["a"]][u_] else None,
                                     "split_others": [[m.roles[a_], max(e_ for s_, e_ in _spans(qm))] for x in on for a_, qm in zip(x["ids"], x["members"]) if a_ != r2["a"]],
                                     "excluded_before": bool(on), "excluded_now": bool((on and not left_it and home is None) or at_home)})
        if r2 is not None and not (on and not left_it and home is None) and not at_home:
            # ... and at the opening, where the first flag is one decision from the gates to its cap (R-479), a second player who turns back for the next flag before that
            # cap makes it a double run (his mark, Men v RACK 0:00, Classic: "Men double ran with warrior waiting back": Hammer A turns back at 0:04 and waits at the spawn from 0:12, the first flag capped at 0:30)
            if went_at <= int(f["start"]) + SPLIT_STEP or (f["pregame"] and went_at <= int(f["end"]) + SPLIT_STEP): second.add((f["tm"], int(f["start"])))
            # ... and a double run from its start where the second player was back before the first flag was picked up, or, at the opening, went to run
            # (R-461) while neither team's first flag was in (Men v RACK 0:04, Men's Hammer A waiting back; HC v cope 0:18, Classic: HC's Mes/A goes back
            # 8 s before cope's first cap and "HC stays" at its own). A second player sent once the other team's flag is in answers that flag: the first
            # flag is still a double run (R-479), and his going back is a decision of its own second, told from it (his amended Classic row, Men v RACK
            # 0:51, 2026-11-30: "RACK sent its Mes/A after Men's flag went in", at 0:32, Men's in at 0:30 and RACK's own at 0:51; read as part of the
            # opening's run, the play from RACK's cap said "RACK stays")
            their_first = next((u for u, h in M.st.caps if h != f["tm"]), None)
            if went_at <= int(f["start"]) + SPLIT_STEP or (f["pregame"] and went_at <= int(f["end"]) + SPLIT_STEP and (their_first is None or M._went_to_run(r2) <= their_first + SPLIT_STEP)): from_start.add((f["tm"], int(f["start"])))
            by_cap = went_at <= int(f["end"]) + SPLIT_STEP or home is not None      # gone back by the cap, or the pickup sooner than the capper's (R-472, R-1210)
            if by_cap: first_leg[(f["tm"], int(r2["pickup"]))] = {"runner": f["capper"] or f["runner"], "e": int(f["end"])}
            if by_cap: second.add((f["tm"], int(r2["pickup"])))                     # ... and it is a double run only from then (R-484; his mark, RJT v RACK 1:41: "derv single runs twice"): the first run of the pair is a single run when the other team decides against it. The second player has to have gone back by the cap (R-472: "while the first is still capping"; his mark, Men v Crew 11:32, "a single run half run for Men": the AoB Derv caps at 11:36 and the Ranger sets off at 11:43)
    for f in M.flags_record():
        r = next((rs[k] for k in ((f["tm"], int(f["start"]) + dt) for dt in (0, -1, 1)) if k in rs), None)
        s0, runner, pick, ids, carries = int(f["start"]), f["runner"], int(f["start"]), f["ids"], (r["carries"] if r is not None else [])
        off = None                                                        # the second its runner turned for home, when he went back for it (R-498)
        soh = M.day < SOH_REMOVED and any(m.sk(b) == "Shadow of Haste" for a in f["ids"] for b in m.A[a].get("bar", []) if b)      # R-456: only while the mechanic was in the game
        dbl = any((f["tm"], int(f["start"]) + dt) in second for dt in (0, -1, 1))
        lead_ = next((first_leg[k] for k in ((f["tm"], int(f["start"]) + dt) for dt in (0, -1, 1)) if k in first_leg), None)
        pre_row, left_at = f["pregame"], None                             # this row is the opening's first flag (R-479), unless the flag was left on the field (R-581: since when)
        if r is not None and f["pregame"]:                               # who held the flag before the gates opened did not carry it in the match (Men v RACK 0:00: Hammer A, who then waits back for the next one)
            ids = [a for a in ids if any(c[0] == a and M.carry_to(c) > 0 for c in r["carries"])] or ids
        if r is not None and M.not_run(r): continue                      # only brought up with the team, never capped or pushed for the stand: no run (R-505; 옷옷옷옷 v RACK 0:00, his mark: "RACK brings flag up on Warrior, but DOES NOT run the flag")
        if r is not None:
            went = r["set_off"] is not None and not pin(f["tm"], r["set_off"]) and not pin(f["tm"], r["pickup"])      # he walked back for it, his team not held in its base (a player falling back into his base with his team did not go to run)
            # the opening's first flag is one run from the opening (R-479), though its runner put it down on the way and took it up again to cap (옷옷옷옷 v RACK: the
            # 8 Monk runs it to the stand area by 0:21 and caps at 0:45, his mark: "this is the opening run")
            # ... while it has not lain longer than FLAG_LEFT_S (his length, R-586: "It's the right idea but shorter time window. Let's go with 2 minutes for now";
            # Men v Crew 0:22 to 1:23, his words: "the same single run as before ... Men holds for 1:47ish before deciding to cap"). A first flag put down and
            # left lying longer than that has been left on the field, and the player who comes for it is sent for it: a flag decision of its own (R-581; HC v
            # hdm 5:56, his words: "hdm send 8 ele out to pick up flag that was left there and not returned; hdm manages to cap"). The opening keeps what was
            # brought up and put down. So with a first flag nobody carried in the match until then (옷옷옷옷 v cope 4:55: left since before the gates): no flag
            # came up at the opening. A first flag left that long is read so whether it is capped in the end or not (hdm v One 6:20). One put down for less and
            # never capped is still told from where it is taken up, as before (One v Crew 6:37; read as one opening run it stood "under way" for five minutes
            # in cope v Team and took the other team's runs of 2:43 and 2:58 as its answers: tried and taken out, 2026-11-22). Do not add a test of where the flag lay or who stood by it (tried on 2026-11-22: the taker by it, and any team mate
            # by it, each fail a row he has marked). The opening names every player who carried the flag in the match, in order (R-587: "brought up by Mes/A,
            # handed to 8 Monk"), not only the one who took it up last
            left = f["pregame"] and r["chain"] is not None and r["out_by"] is not None and r["chain"] - max(r["first_end"], 0) > FLAG_LEFT_S
            # ... nor while it was only brought up with the team before it was put down (R-505: "a flag brought up and later capped is a run from the pickup of
            # the carry that takes it in"; 옷옷옷옷 v RACK 0:00, Classic: RACK's Hammer puts it down at his front door at 0:23 and comes back for it at 1:41, which
            # gvg.report's flag objects show to be one flag, R-481)
            brought = M.not_run_first(r)
            opening = f["pregame"] and f["how"] == "captured" and r["chain"] is not None and r["out_by"] is not None and not left and not brought
            if opening:                                                  # in the order they first carried it in the match (who held it before the gates, or put it down as they opened, did not)
                ids = list(dict.fromkeys(c[0] for c in sorted(r["carries"], key=lambda c: c[1]) if c[0] in r["serious"] and M.carry_to(c) > HANDOFF_GAP_S)) or r["chain_ids"]
                runner = m.roles[ids[0]]
            if pre_row and r["left_spawn"]: pre_row, left_at = False, 0
            if not opening and r["chain"] is not None and r["under_way"] is not None:
                # the flag lay on the ground and was taken up again: two runs. The first, to where it was put down, is a run if its runner went back for it (cope v Team
                # 2:43, his mark: "derv 1 going back for next flag"; a flag picked up at home and put down again is none: TFS v 옷옷옷옷 1:20 and 11:01); the second starts
                # where it was taken up, with that player (RJT v RACK 4:37)
                first = [c for c in r["carries"] if c[2] is not None and c[2] <= r["first_end"]]
                if left: first = [c for c in first if c[2] > HANDOFF_GAP_S]      # what was put down as the gates opened was not carried in the match
                home2 = dbl and not went and M.home_second_runner(r) is not None and M.home_from(r) is not None      # R-1210: a second runner resed at his base or home from a split did not walk back for the flag; what he carried before it lay is his run all the same (R-505: "a player who dies, is resurrected at the base and runs a flag")
                if (went or left or home2) and M.travelled(f["tm"], first) and not brought:
                    out.append(dict(f, runner=runner, s0=min(int(r["moment"]) if went else s0, s0, int(r["first_end"])), pick=pick, e=int(r["first_end"]), how="put down", form=None, ids=[a for a in ids if a in r["first_ids"]] or r["first_ids"], held_s=0, other_stand=False, double=dbl, soh=soh, first_leg=lead_ if dbl else None))
                if left: left_at, pre_row = int(r["first_end"]), False
                if brought: pre_row = False
                s0, runner, pick, ids, dbl = int(r["under_way"]), m.roles[r["out_by"]], int(r["chain"]), r["chain_ids"], False
                if r.get("sent_off") is not None: s0 = min(s0, int(r["sent_off"]))          # R-706: from when its taker set off for it
                carries = [c for c in r["carries"] if c[1] >= r["chain"] - 1]
            elif went and not opening: s0, off = min(int(r["moment"]), s0), int(r["set_off"])      # when he goes to run, by the hall (R-461); and when he set off
            elif not opening and r["under_way"] is not None and r["under_way"] > r["pickup"] + SPLIT_STEP:
                # picked up by a player who was already at home and did not go back for it: it is a run only from when he commits to it, the second the flag is taken out of
                # the base, by whoever carries it then (R-488: "yes, they picked up the flag, but it doesn't really look like a flag run. It's not something the team would
                # have to respond to ... until the time we can tell he actually commits to flagging"). This replaces the wait of FLAG_TAKEN_OUT_S: no length of time makes it a run
                s0, runner = int(r["under_way"]), m.roles[r["out_by"]]
        if r is not None and f["how"] != "captured" and not M.travelled(f["tm"], carries): continue      # picked up and put down at home: not a run
        e, other = int(f["end"]), False
        if r is not None and f["how"] != "captured" and carries and carries[-1][2] is not None and int(carries[-1][2]) <= e:      # (a flag put on the hall's other flag stand is back at its spawn the same second, R-481)
            e = int(carries[-1][2])                                       # put down for good: the run ends there, not when the flag goes back to the spawn
            p = M.P[carries[-1][0]][min(e, M.T)]
            other = bool(p) and any(d(p, o) < 400 for o in others)        # at the hall's other flag stand (his answer on TFS v 옷옷옷옷 2:54: the Obelisk flag stand)
        out.append(dict(f, runner=runner, s0=min(s0, e), off=min(off if off is not None else s0, s0, e), pick=pick, e=e, ids=ids, other_stand=other, double=dbl, soh=soh, pregame=pre_row, left_at=left_at,
                        first_leg=lead_ if dbl else None, from_start=bool(dbl and any((f["tm"], int(f["start"]) + dt) in from_start for dt in (0, -1, 1))),
                        waited_back=bool(r is not None and r.get("waited_back") and r.get("waited") is not None), waited=r and r.get("waited")))
    M._frows = out
    return out


def opening(M):
    """How the game starts (R-520, his words: "The beginning of the game is very important ... We need to know a) who went where (e.g. 8 to stand for each team or
    7 to stand with 1 waiting back, etc.) b) who brought up the flag; c) who captures and when (e.g. HC caps first at 0:12 and RACK overcaps at 0:24) and THEN the
    first run decision (or e.g. both teams hold the flag, no one captures for the first 1:32; or e.g. hold brings up first flag on rit, retreats before capping).
    We shouldn't be describing these as single runs for the opening"). One record a match: for each team where its players went from the gates (to the stand with
    the team, out on a split and by which door, or back at home), who waits at the flag spawn for the next flag, who brought the first flag up and what became of
    it; then who capped first and who capped over it, and when. `words` says it in one line."""
    if getattr(M, "_opening", None) is not None: return M._opening
    st, m, T, S, role = M.st, M.m, M.T, SPLIT_STEP, M.m.roles
    def met(t):
        c1, c2 = (M.centre([a for a in M.main_team(tm, t) if M.AL[a][t]], t) for tm in st.teams)
        return c1 is not None and c2 is not None and d(c1, c2) < MEET_R
    t_o = next((t for t in range(OPEN_FROM_S, min(OPEN_BY_S, T) + 1, S) if met(t)), min(OPEN_BY_S, T - T % S))
    win = list(range(t_o, min(t_o + OPEN_S, T) + 1, S))
    FR, splits = _flag_rows(M), [x for x in M.attempts() if x["kind"] == "split" and x["t0"] <= t_o + OPEN_S]      # a split from the gates: it set out by then
    names = lambda ids: ", ".join(role[a] for a in ids)
    count = lambda n, word: f"{n} {word}"
    out = {"t": t_o, "teams": {}}
    first_cap = {tm: next((int(u) for u, h in st.caps if h == tm), None) for tm in st.teams}
    for tm in st.teams:
        spl, back, stand, way = [], [], [], None
        for a in st.players[tm]:
            x = next((x for x in splits if x["tm"] == tm and any(q["role"] == role[a] and q["from"] <= t_o + 2 * OPEN_S for q in x["members"])), None)
            if x is not None: spl.append(a); way = way or x.get("way")
            elif sum(1 for t in win if M.AL[a][t] and M.P[a][t] and M.at_home(a, t, tm)) * 2 > len(win): back.append(a)
            else: stand.append(a)
        # who waits at the flag spawn for the next flag (a double run from the gates), among those at home
        went_back = lambda q: min(v for v in (q["set_off"], q["waited"]) if v is not None) if (q["set_off"] is not None or q["waited"] is not None) else None      # left at the spawn from the gates, or turned back for it in the first seconds (Men v RACK 0:04: "Men double ran with warrior waiting back")
        waits = list(dict.fromkeys(q["a"] for q in M.run_starts() if q["tm"] == tm and q["pickup"] > 2 and went_back(q) is not None and went_back(q) <= t_o and q["a"] in back))
        rows = sorted((x for x in FR if x["tm"] == tm), key=lambda x: x["s0"])
        pre = next((x for x in rows if x["pregame"]), None)
        up = next((q for q in M.run_starts() if q["tm"] == tm and q["pickup"] <= 2 and (M.not_run(q) or M.not_run_first(q))), None)      # brought up with the team and not run (R-505)
        flag = {"brought": None, "by": [], "how": None, "at": None, "held_s": 0, "sent_back": None, "line": None}      # line: the line of the player the first flag came up on (his fourth point on the opening, R-590: a frontline, a midline or a monk tells what the team means to do with it)
        if pre is not None:
            flag["line"] = next((_line(m, a) for a in pre["ids"]), None)
            by = list(dict.fromkeys(role[a] for a in pre["ids"])) or [pre["runner"]]      # who carried it once the gates were open: the player who held it before them and stays back is not one
            flag.update(brought=True, by=by, how=pre["how"] or "put down", at=int(pre["e"]), held_s=int(pre.get("held_s") or 0))      # neither capped nor returned in the replay: put down for good (it read "None at 6:53": One v Crew)
        elif rows and rows[0].get("off", rows[0]["s0"]) <= OPEN_BY_S * 2:      # no flag came up with the team and a player went back for the first one (his words on Men v hold 0:00: "hold did not bring the first flag and had to send ele back for it"), though a flag was carried a few steps and put down
            nxt = rows[0]
            flag.update(brought=False, sent_back={"who": nxt["runner"], "at": int(nxt.get("off", nxt["s0"])), "how": nxt["how"], "end": int(nxt["e"])})
        elif up is not None:
            ids_ = [c[0] for c in sorted(up["carries"], key=lambda c: c[1]) if c[0] in up["serious"] and (up.get("chain") is None or not M.not_run_first(up) or c[1] < up["chain"])]
            flag.update(brought=True, by=list(dict.fromkeys(role[a] for a in ids_)), how="not run", line=_line(m, ids_[0]) if ids_ else None)
        else: flag["brought"] = False
        # the flag after the first one: who went back for it and when he turned for home (R-590, his first point: against seven with a player waiting back "we
        # may either send a player back as well or we will hold the flag and wait for them to cap first": sending one back in answer is read from this), and
        # who ran this team's flags in the match (R-593: the usual split response is "the player most often sent from the main team, leaving out the runner")
        first_row = pre if pre is not None else (rows[0] if flag.get("sent_back") else None)
        nx = next((x for x in rows if x is not first_row), None)
        nxt = None if nx is None else {"off": int(nx.get("off", nx["s0"])), "who": nx["runner"], "line": _line(m, nx["ids"][0]) if nx["ids"] else None, "left": bool(nx.get("left_at")), "how": nx["how"], "end": int(nx["e"])}
        out["teams"][tm] = {"stand": stand, "split": spl, "way": way, "back": back, "waits": waits, "flag": flag, "first_cap": first_cap[tm], "next": nxt,
                            "runners": dict(collections.Counter(x["runner"] for x in rows if x["runner"])), "roles": {k: [role[a] for a in v] for k, v in (("stand", stand), ("split", spl), ("back", back), ("waits", waits))}}
    caps = sorted((u, tm) for tm, u in first_cap.items() if u is not None)
    out["caps"] = caps
    fd = min(((td, k) for k in st.teams for a in st.players[k] for td in st.death_times.get(a, []) if td < M.over), default=None)      # the first death of the match and whose (the deaths recorded as the match ends are none)
    out["first_death"] = None if fd is None else [int(fd[0]), fd[1]]
    def team_words(tm):
        x = out["teams"][tm]; f = x["flag"]
        w = [count(len(x["stand"]), "to the stand")]
        if x["split"]: w.append((f"{len(x['split'])} out" if len(x["split"]) >= 4 else f"{len(x['split'])} on a split") + (f" by the {x['way']}" if x["way"] else "") + f" ({names(x['split'])})")
        rest = [a for a in x["back"] if a not in x["waits"]]
        if x["waits"]: w.append(f"{names(x['waits'])} {'waits' if len(x['waits']) == 1 else 'wait'} back at the flag spawn for the next flag")
        if rest: w.append(f"{names(rest)} {'stays' if len(rest) == 1 else 'stay'} back at home" + (" to defend" if out["teams"].get(3 - tm, {}).get("split") or any(x["tm"] != tm for x in splits) else ""))
        if f["brought"] and f["how"] == "not run": fw = f"its first flag brought part of the way with the team ({', '.join(f['by'])}) and not run"
        elif f["brought"]:
            fw = f"its first flag brought up by {f['by'][0]}" + (f", handed to {' and '.join(f['by'][1:])}" if len(f["by"]) > 1 else "")
            if f["how"] == "captured": fw += (f", held at the stand for {f['held_s']} s" if f["held_s"] >= HOLD_S else "") + f" and capped at {clock(f['at'])}"
            else: fw += f", {f['how']} at {clock(f['at'])} without a cap"
        else:
            sb = f["sent_back"]
            fw = "no flag brought up" + ("" if sb is None else f"; {sb['who']} goes back for its first at {clock(sb['at'])}" + (f", capped at {clock(sb['end'])}" if sb["how"] == "captured" else f", {sb['how']} at {clock(sb['end'])} without a cap"))
        return f"{m.tag[tm]}: " + ", ".join(w) + "; " + fw
    if not caps: cw = "Nobody has capped a flag" + (f" by {clock(min(T, 180))}" if T >= 180 else " in the game")
    elif len(caps) == 1: cw = f"{m.tag[caps[0][1]]} caps first at {clock(caps[0][0])}; {m.tag[3 - caps[0][1]]} never caps"
    else: cw = f"{m.tag[caps[0][1]]} caps first at {clock(caps[0][0])}; {m.tag[caps[1][1]]} caps over it at {clock(caps[1][0])}"
    if caps and caps[0][0] >= 60: cw = f"Nobody caps for the first {clock(caps[0][0])}. " + cw
    order = [tm for _, tm in caps] + [tm for tm in st.teams if tm not in [k for _, k in caps]]
    out["words"] = "The opening. " + ". ".join(team_words(tm) for tm in order) + ". " + cw
    M._opening = out
    return out


def opening_plays(M, K):
    """Each team's first flag as a job under the opening (R-520, R-500), the same for both teams (his mark on HC v hdm 0:00, Classic: "this should be the same goal
    for both teams, no?": only the team whose first flag answered the other's had been given it). One play a team: get the first flag in, on its own clock, from the
    gates to where that flag was capped or lost."""
    o, out = opening(M), []
    for tm in M.st.teams:
        f = o["teams"][tm]["flag"]
        sb = f.get("sent_back")
        capped = (f["how"] == "captured") if f["brought"] else bool(sb and sb["how"] == "captured")
        end = f["at"] if (f["brought"] and f["at"] is not None) else (sb["end"] if sb else o["t"])
        who = f["by"] if f["brought"] else ([sb["who"]] if sb else [])
        out.append(_play(M, "opening", "own", tm, 0, max(int(end), o["t"]), who, o["words"], "Get the first flag in", {"our flag is capped": capped},
                         beside={"first_cap": o["teams"][tm]["first_cap"], "flag": dict(f)}, call="the first flag", opening=o["words"],
                         open={**{k: len(o["teams"][tm][k]) for k in OPEN_KEYS}, "their": {k: len(o["teams"][3 - tm][k]) for k in OPEN_KEYS}, "their_flag": dict(o["teams"][3 - tm]["flag"]),
                               "their_first_cap": o["teams"][3 - tm]["first_cap"], "meet": o["t"], "next": o["teams"][tm]["next"], "their_next": o["teams"][3 - tm]["next"],
                               "runners": o["teams"][tm]["runners"], "roles": o["teams"][tm]["roles"], "their_roles": o["teams"][3 - tm]["roles"],
                               "first_death": None if o["first_death"] is None else [o["first_death"][0], "own" if o["first_death"][1] == tm else "their"]}))      # what each team can see of the other at the gates (R-590): its players at the stand, on a split, back; its first flag, on whom
    return out


def _left_base(M, f):
    """When a flag that was run left its team's base, and by which door: the first second one of its runners carries it past his own doors (out of the pit and
    base and off both doorsteps, the places `pinned_plays` counts as home), and the last doorstep he carried it over (None where he was read on neither).
    (None, None) where it never left."""
    own, door = M.st.side.get(f["tm"]), None
    for u in range(max(int(f["pick"]), 0), min(int(f["e"]), M.T) + 1):
        c = next((a for a in f["ids"] if M.AL[a][u] and M.carrying(a, u)), None)
        if c is None: continue
        z, s = M.place_at(c, u)
        if s != own or z not in ("pit", "base", "front door", "back door"): return u, door
        if z in ("front door", "back door"): door = z
    return None, None


def flag_plays(M, K, pinned_at):
    FR, out, T, role = _flag_rows(M), [], M.T, M.m.roles
    runs = []                                                             # their runs: a flag dropped or returned and taken again at once is one run, the one that got further
    for f in sorted(FR, key=lambda f: (f["tm"], f["s0"])):
        if runs and runs[-1]["tm"] == f["tm"] and f["s0"] - runs[-1]["s0"] <= 10:
            if (f["how"] == "captured", f["e"]) > (runs[-1]["how"] == "captured", runs[-1]["e"]): runs[-1] = f
        else: runs.append(f)
    canon = {}                                                            # two flags of one team set off for within 10 s of one another are one decision (the two legs of a double run): one name for both
    for tm_ in M.st.teams:
        last = None
        for x_ in sorted((x_ for x_ in FR if x_["tm"] == tm_), key=lambda x_: x_["s0"]):
            if last is not None and x_["s0"] - last[1] <= 10: canon[(tm_, x_["s0"])] = last[0]; last = (last[0], x_["s0"])
            else: canon[(tm_, x_["s0"])] = x_["s0"]; last = (x_["s0"], x_["s0"])
    # each side is named with what it does and who does it (his words on HC v Team: "Team single run (Monk 5 (WoC)); HC single run (Mes/A)", not "They ...")
    def both(x_, names):                                              # a double run is two players (R-472, R-485): one caps a flag while the other is already back for the next. Both are named (his words)
        if not x_["double"]: return names
        if x_.get("first_leg") is not None: return f"first runner {x_['first_leg']['runner']}, capping the flag before; second runner {names}, back for this one"
        prev = max((y for y in FR if y["tm"] == x_["tm"] and y is not x_ and y["s0"] < x_["s0"] and (y.get("form") or "").startswith("double")), key=lambda y: y["s0"], default=None)
        if prev is not None and x_["s0"] - prev["e"] <= 60: return f"first runner {prev.get('capper') or prev['runner']}, capping the flag before; second runner {names}, back for this one"
        nxt = min((y for y in FR if y["tm"] == x_["tm"] and y is not x_ and y["s0"] >= x_["s0"]), key=lambda y: y["s0"], default=None)
        if nxt is not None and nxt["s0"] - x_["s0"] <= 10 and nxt["how"] == "captured" and nxt["e"] < x_["e"]:      # the two flags set off for together: the one capped first is the first runner's, and the player named here went back for the next (hold v Men 1:38: the Ritualist 1 and the AoB Derv cap at 2:03, the Hammer, back at the spawn, at 2:36)
            return f"first runner {carried(nxt)}; second runner {names}, back for the next flag"
        if nxt is not None: return f"first runner {names}; second runner {nxt['runner']}, back for the next flag"
        return names + "; no second runner found"
    def carried(x_):                                                  # who ran it, and who it was handed on to (a half run: "single run half run to stand mes", his words on 옷옷옷옷 v RACK 6:15)
        c = list(dict.fromkeys([x_["runner"]] + [role[a] for a in x_["ids"]]))
        return c[0] + (", handing it to " + " and ".join(c[1:]) if len(c) > 1 else "")
    rid_ = lambda x_: f"{x_['tm']}-{canon[(x_['tm'], x_['s0'])]}"
    def run_words(f):                                                     # a team's run, as the team that answers it is told it
        theirs = "double run" if f["double"] else "single run"
        sent = "" if f.get("left_at") is None else ", sent for the flag left lying since " + (clock(f["left_at"]) if f["left_at"] > 0 else "before the gates opened")      # R-581
        return f"{M.m.tag[f['tm']]} {theirs} ({both(f, carried(f))}{sent}{', to the Obelisk flag stand' if f['other_stand'] else ''})"
    held_out = []                                                         # runs whose other team is held in its base as they are told: no decision of that team, but a run all the same
    # Such a run is read a second time, after every other play is told (`hold_` is then the hold it was told in): the hold can end while that run is still out, and
    # the team that was held in then runs a flag of its own (hold v OG 4:17: held in to 4:40, OG's Mesmer takes the flag out at 5:09 and caps at 5:24). From the
    # hold's end that is a decision like any other, and it was lost with the hold
    untold = lambda g_: not any(rid_(g_) in (p["run_id"], p["answer_id"]) and p["t0"] < g_["e"] for p in out)      # no play tells it while it is out
    todo = [(f, None) for f in sorted(runs, key=lambda f: f["s0"])]
    for f, hold_ in todo:
        B, A = f["tm"], 3 - f["tm"]
        w0, w1 = f["s0"], min(f["e"], T)
        if w1 - w0 < 10: continue
        if hold_ is None and pinned_at(A, w0):
            held_out.append(f); todo.append((f, next((a, b) for k, a, b in pinned(M) if k == A and a <= w0 <= b))); continue
        mine = [g for g in FR if g["tm"] == A]
        if hold_ is not None:
            w0 = hold_[1] + 4                                              # `pinned` is read every 4 s: the first reading after the hold, where `pinned_plays` ends it too
            if w1 - w0 < 10 or pinned_at(A, w0): continue
        # Who set off first is read on the one clock of R-546, the second a runner turned for home (`off`, R-498), not the second the hall's rule tells his run (`s0`,
        # R-461): a runner who turned for home 11 s before theirs ran first, and theirs is the answer, though the hall's rule tells his run after theirs (his words on
        # hold v RACK 11:00, 2026-11-19: "How can hold have a decision point of whether to run or not when they already sent their earth ele 11s before? Wouldn't this
        # rather be described as hold sending an earth ele and RACK responding with air ele 11s later?")
        go = lambda g_: g_.get("off", g_["s0"]); fo = go(f)
        # Whoever set off first is sending and the other is answering, by however little: two runners gone within 2 s of one another were told from both sides,
        # the second time as a decision for the team that had already sent its runner (his mark on hold v RACK 3:58, incorrect, 2026-11-20: "a repeat of the
        # previous row" that "states a decision point for something that has already happened"). Runners gone in the same second are ordered by when the hall's
        # rule tells the run, then by team, so that the pair is still told once
        # ... and the two first flags, both brought from the gates, are neither one before the other: each team's first flag is told under the opening (R-520)
        # (a first flag taken up again minutes later is not "from the gates": without this its answer was read as the other team's first flag, six minutes
        # before it, and the play ended before it began: One v Crew 6:37 to 1:14)
        gates = lambda x_: x_["pregame"] and x_["s0"] <= OPEN_BY_S
        first = lambda g_: not (gates(g_) and gates(f)) and (go(g_), g_["s0"], g_["tm"]) < (fo, f["s0"], f["tm"])
        earlier = next((g for g in mine if first(g) and g["e"] > w0 + 5), None)      # our flag already set off for when theirs sets off
        # a run of ours set off for while theirs is out: it is the answer to theirs when its runner turned for home before their flag went in, though the hall's rule
        # (R-461) reads the run itself a few seconds later (R-498: his mark on HC v Team 5:58, Classic: HC caps at 6:36, Team's Monk 5 sets off at 6:34 and leaves the
        # stand area at 6:40, "Team response with single run classic at 6:33")
        # ... and within this play's own clock: a flag of theirs that is held for minutes is answered by what we do in the FLAG_JOB_MAX_S the play runs, not by a run of
        # ours five minutes on (his mark on Men v Crew 5:52, Classic: Men's AoB Derv holds the flag until 11:36 and Crew's Water Ele sets off at 11:32: "crew does not run a flag")
        new = next((g for g in mine if not first(g) and g["e"] > w0 and go(g) <= min(w1, w0 + FLAG_JOB_MAX_S)), None)      # a run of ours already over (capped or lost) before theirs is told is no answer to it (R-546; fa52 section 2, the strict test)
        inhand = our_cap = capped = None; told = []
        if hold_ is not None:
            # only its own flag, told by nothing yet, that left the base after the hold was over; a flag of its own already out before theirs is another case
            if earlier or new is None or not untold(new): continue
            left = _left_base(M, new)[0]
            if left is None or left < w0 or pinned_at(A, left): continue
        if earlier:
            # in hand means close to the flag stand (his mark, TFS v 옷옷옷옷 1:40), and waiting there. A team that holds the stand cannot cap its flag until the other team
            # caps (R-483), so its flag at the stand is in hand; a team that does not hold the stand can cap on arrival, so its flag is in hand only if it is still uncapped
            # when theirs gets in, or the flag record reads it as held at the stand (R-400, R-407), or it is capped just before their boost (his mark, RJT v RACK 4:37).
            # A runner walking through the stand area to cap is a run begun first (his mark, RJT v RACK 6:32: "this is backwards; RJT is running, RACK responds")
            c = next((a for a in earlier["ids"] if M.carrying(a, w0) and M.AL[a][w0]), None)
            held = c is not None and M.place_at(c, w0)[0] in ("stand", "greater stand")
            to_boost = earlier["how"] == "captured" and earlier.get("cap_boost_in") is not None and earlier["cap_boost_in"] <= BOOST_LATE_S      # kept until just before their boost
            held = held and (M.st.stand_owner(w0)[0] == A or earlier["how"] != "captured" or earlier["e"] >= w1 or (earlier.get("held_s") or 0) >= HOLD_S or to_boost)
            if held: inhand = earlier
            elif earlier["how"] == "captured" or new is None:
                # we set off first: their run is the answer to ours and is told from their side (his mark, hdm v hook 7:07: "it's hdm's decision, hook starts running first").
                # Once ours is in, with theirs still on its way, we answer theirs in turn: we run again before it gets in, or we stay (his mark, RJT v RACK 6:32:
                # "RJT does not run again and does not answer run"); that decision is ours from our cap. A flag of ours still out when theirs gets in left us none
                if not (earlier["how"] == "captured" and earlier["e"] < w1): continue
                our_cap, capped = int(earlier["e"]), earlier
                # ... unless the runner of our next flag had already turned for home before that cap: running again was not decided at our cap. Three cases:
                # (1) our flag is a double run from its start (R-479, R-485): its second runner is part of that run, told with it (R-521), and no decision of
                #     his own; from our cap the play is as before, without him as its answer (HC v cope 0:30, Classic: both teams double run from the gates
                #     and "HC stays" against cope's second flag, HC's own second runner being the opening's);
                # (2) he went back after their runner set off: a double run from that second (R-485: told from when its second player goes back; his word of
                #     2026-11-28 on the plays whose runner had set off before the moment he was told to answer, "My earlier rulings are correct so proceed
                #     with those"). The play is told from that second, on one clock with its position, and the cap that lands seconds later is said with it
                #     (R-547). xxx v NwAy 3:02: xxx's Dervish goes back 10 s before its Mesmer caps;
                # (3) he went back before their runner set off: we sent first twice (whoever sets off first is sending, by however little), their run answers
                #     both, and when our first flag goes in we have nothing to decide. The decision is ours from the cap of that next flag, if it is in
                #     before theirs; else we have none against this run (a play here stated "a decision point for something that has already happened",
                #     his words on hold v RACK 3:58; MBP v Team 1:07: Team's Mes/A had turned for home 12 s before MBP's Ranger set off)
                gone = lambda: [g for g in mine if g is not capped and g["pick"] >= our_cap - 2 and g["e"] > our_cap and go(g) < our_cap]
                while our_cap is not None and not capped.get("from_start"):
                    ahead = min((g for g in gone() if go(g) < fo), key=go, default=None)
                    if ahead is None: break
                    our_cap, capped = (int(ahead["e"]), ahead) if (ahead["how"] == "captured" and ahead["e"] < w1) else (None, capped)
                if our_cap is None: continue
                told = gone() if capped.get("from_start") else []
                sec = None if told else min((g for g in gone() if go(g) >= fo), key=go, default=None)
                w0 = max(w0, our_cap if sec is None else go(sec))
                new = sec if sec is not None else next((g for g in mine if g is not capped and not any(g is x_ for x_ in told) and our_cap - 2 <= g["s0"] and g.get("off", g["s0"]) <= min(w1, w0 + FLAG_JOB_MAX_S)), None)
                if w1 - w0 < 10: continue
            # else ours never gets in (carried off on a split, put down) and we set off again while theirs is out: that run is our answer
        theirs = "double run" if f["double"] else "single run"
        ours = "a flag already in hand" if inhand else "stay" if not new else "double run" if new["double"] else "single run"
        g = inhand or new
        who = [role[a] for a in dict.fromkeys(g["ids"])] if g else []
        mine_ = f" ({both(g, carried(g))})" if g else ""
        # a flag of ours only brought up with the team meanwhile is said, since it is no run and no stay either (R-505; his words on 옷옷옷옷 v RACK 0:00: "RACK
        # brings flag up on Warrior, but DOES NOT run the flag")
        bu = next((q for q in M.run_starts() if q["tm"] == A and (M.not_run(q) or M.not_run_first(q)) and q["pickup"] <= w1
                   and any(M.carry_to(c) >= w0 and c[1] <= w1 for c in q["carries"] if c[0] in q["serious"] and (M.not_run(q) or c[1] < q["chain"]))), None)
        up = bu and f"brings a flag up with its team ({', '.join(dict.fromkeys(role[c[0]] for c in sorted(bu['carries'], key=lambda c: c[1]) if c[0] in bu['serious'] and M.carry_to(c) >= w0 and c[1] <= w1 and (M.not_run(bu) or c[1] < bu['chain'])))}) but does not run it"
        said0 = run_words(f)
        said1 = f"{M.m.tag[A]} has a flag already in hand{mine_}" if inhand else f"{M.m.tag[A]} {up or 'stays'}" if not new else f"{M.m.tag[A]} {ours}{mine_}"
        scen = said0 + "; " + said1
        first_flags = hold_ is None and not any(u < w0 + 1 for u, _ in M.st.caps)      # (a run from the end of a hold is never the opening's) nobody has capped yet: each team's first flag (R-500)
        if not (f["pregame"] or (g and g["pregame"])) and first_flags and f.get("left_at") is None: scen = "The opening. " + scen      # (a player sent for a first flag left on the field comes after the opening, R-581)
        if f["pregame"] or (g and g["pregame"]):                         # the opening (R-479): each team's first flag is a run, and a player left at the spawn for the next one is part of the call
            back = lambda tm, x: [role[q["a"]] for q in M.run_starts() if q["tm"] == tm and q["pickup"] > 2 and q["set_off"] is None and q["waited"] is not None and q["waited"] < x["e"]]
            left = [f"{M.m.tag[tm]}'s {', '.join(back(tm, x))}" for tm, x in ((B, f), (A, g)) if x and x["pregame"] and back(tm, x)]
            # a team that brought no flag up at the opening and had to send a player back for its first one is said (his words, Men v hold 0:00: "hold did not bring
            # the first flag and had to send ele back for it. wasting over a minute of player time"); a second runner already named is not said again as left back
            late = [f"{M.m.tag[tm]} brought no flag up at the opening and sent {x['runner']} back for it" for tm, x in ((B, f), (A, g)) if x and not x["pregame"] and x is not inhand]
            left = [l for l in left if not any(f"second runner {nm}" in scen for nm in l.split("'s ", 1)[1].split(", "))]
            scen = "The opening. " + scen + (f"; left back for the next flag: {' and '.join(left)}" if left else "") + ("".join("; " + l for l in late))
        # our own run is judged from the decision to run to its cap; what follows the cap is another decision (R-471: TFS v 옷옷옷옷 3:26)
        ran = g is not None and not inhand
        end = min(g["e"], w0 + FLAG_JOB_MAX_S, T) if ran else min(w1, w0 + FLAG_JOB_MAX_S, T)
        d0 = min(max(g["s0"], w0), end) if ran else w0
        dA, dB = (lambda t1: K.died_main(A, d0, t1)), (lambda t1: K.died_main(B, d0, t1))      # deaths at the main fights only (R-466)
        bes = lambda t1: {"flag_lead": [K.lead(A, w0), K.lead(A, t1)], "deaths_at_the_main_fight": [dA(t1), dB(t1)], "deaths_anywhere": [K.died(A, w0, t1), K.died(B, w0, t1)], "their_flag": f["how"], "their_form": f["form"], "our_form": g and g["form"]}
        is_open = scen.startswith("The opening.")
        kw = dict(their=theirs, ours=ours, soh=bool(f["soh"] or (g and g["soh"])),
                  run_id=rid_(f), answer_id=rid_(new) if (new is not None and not inhand) else None,      # R-521: the run this play answers and the run it answers with, so that every run is told once on the page
                  said=[said0, said1], **({"after_hold": list(hold_)} if hold_ is not None else {}),
                  **({"opening": opening(M)["words"]} if is_open else {}))
        # the position the answer is chosen from and what followed it on the fixed 90 and 180 s record (R-294), both read at the second the decision arises: what the
        # similar cases match on and are judged by (cases.py). The play's own clock ends at a cap, theirs for a stay and ours for a run, so it cannot be compared across calls
        # One clock (2026-11-19, the timing ladder; his word on the three faults it found): the reads of an answer (cases.py), the windows of `after` and the position
        # in `state` are all counted from one second, `anchor`. It is their runner's set-off (the second he turned for home, R-498), not the second the hall's rule
        # tells the run (R-461; that stays the play's own t0, the time on the page). Where our own runner was already out when theirs set off (`from_cap`), the
        # decision is ours only from our cap and is another decision, run again or not (R-546): its clock is our cap
        o_ = int(f.get("off", f["s0"]))
        from_cap = int(w0) > int(f["s0"]) + 2
        anc = int(w0) if from_cap else min(o_, int(w0))
        cap_t = int(w0) if our_cap is None else our_cap               # our own cap, where the decision is ours from it; the play is told before it where our next runner had gone back by then (`before_cap`)
        kw["state"], kw["after"], kw["followed"] = M._state(A, anc), M.consequence(A, anc, FLAG_AFTER_S), _followed(M, A, anc)
        # ... and the position FLAG_BEFORE_S before that second, read the same way, so that a call can be tested against what came before it (SPEC 5, rule 4: a call
        # that goes with the team's fortunes before it was made marks the situation and is no advice; 2026-11-19, the teams that sent nobody were already winning)
        b_ = anc - FLAG_BEFORE_S
        kw["before"] = None if b_ < 0 else {"state": M._state(A, b_), "after": M.consequence(A, b_, (FLAG_BEFORE_S,))[str(FLAG_BEFORE_S)]}
        # ... and the clock of the two runs, so that an answer can be read at a fixed second after theirs set off (his word, 2026-11-19: a run within 15 s of theirs is
        # not a run 45 s after it; and a "stay" read from having sent nobody before their run ended takes in every run of theirs that came to nothing): when their runner
        # set off and when their run ended; when our next runner set off, whenever that was; and how long their flag should take from here (to his spawn at a run, then
        # the usual carry for the hall and side; from where he stands when he already carries it)
        lead_ = lambda x_: list(dict.fromkeys(x_["ids"]))[:1]                # the player who sets off with it
        nxt_ = min((x_ for x_ in mine if (x_["s0"] >= w0 - 2 and x_ is not capped and not any(x_ is y_ for y_ in told) if from_cap else not first(x_))), key=go, default=None)
        a_ = next(iter(lead_(f)), None); u_ = min(anc, T); eta = None
        if a_ is not None and M.hall is not None and M.P[a_][u_]:
            if M.carrying(a_, u_): w_ = M.hall.walk(M.P[a_][u_], M.hall.stand); eta = w_ / CARRY_SPEED if w_ else None
            else:
                w_ = M.hall.walk(M.P[a_][u_], M.spawn[B]) if M.spawn.get(B) else None; us_ = _usual_arrival(M, B)
                eta = (w_ / RUN_SPEED + us_) if (w_ is not None and us_) else None
        kw["clock"] = {"their_off": int(f.get("off", f["s0"])), "their_end": int(f["e"]), "their_eta_s": eta and round(eta), "our_off": nxt_ and int(nxt_.get("off", nxt_["s0"])), "our_s0": nxt_ and int(nxt_["s0"]), "our_double": bool(nxt_ and nxt_["double"]),
                       "our_end": nxt_ and int(nxt_["e"]), "our_how": nxt_ and nxt_["how"], "anchor": anc, "from_cap": from_cap,
                       "before_cap": cap_t if (from_cap and cap_t > int(w0)) else None,
                       "their_waited_back": f.get("waited") if f.get("waited_back") else None, "their_pick": int(f["pick"]),
                       "cap_over": (lambda own_: int(own_[1]) if from_cap and own_[0] == B and not any(h == A and u < cap_t - 2 for u, h in M.st.caps) else None)(M.st.stand_owner(max(cap_t - 2, 0)))}
        # (`their_waited_back`: their runner had waited back at his flag spawn since the gates, from that second, and did not set off; `their_pick`: when he took the
        # flag up; `cap_over`: our cap is our first flag of the match and goes in over theirs, in since that second: they capped first; `before_cap`: the play is
        # told from the second our next runner went back, before our own flag was in, and this is the second it then goes in, R-485)
        if hold_ is None and from_cap and kw["clock"]["our_off"] is not None and kw["clock"]["our_off"] < anc:      # as below: nobody answers before the second he is asked (R-460)
            raise ValueError(f"flag play of team {A} at {w0}: its runner set off at {kw['clock']['our_off']}, before the second the play is told from ({anc})")
        # the answer to a run is never before the run (R-460: a fault here stops the run; the mirror card of 2026-11-19 came back once)
        if not from_cap and kw["clock"]["our_off"] is not None and kw["clock"]["our_off"] < o_ and not (f["pregame"] and nxt_["pregame"]):      # (the two first flags, from the gates, are the opening's)
            raise ValueError(f"flag play of team {A} at {w0}: its runner set off at {kw['clock']['our_off']}, before theirs at {o_}, yet he is told as the answer")
        # ... and our own flag already up the field at that second, carried or lying where it was put down (his word on Men v hold 2:07): said on the card; the
        # play stays what he graded it (a stay), and whether such a spot belongs with the flag in hand is his to rule
        kw["our_flag_up"] = None if inhand else M.flag_up(A, min(anc, T))
        # ... and whose next flag is up the field when the longest window told on the card is over (FLAG_AFTER_S, 180 s from the second the play is told from), by the
        # same reading, own and theirs: the match report says it with the flag lead at that second ("its next flag is already up"), in place of a rule of the
        # exporter's own (the close, 2026-11-29). None when the match is over by then. Nothing is matched on it or judged by it.
        end_ = anc + FLAG_AFTER_S[-1]
        kw["flags_up_after"] = None if end_ >= min(T, M.over) else {"own": M.flag_up(A, end_), "theirs": M.flag_up(B, end_)}
        # ... and the raw record on one clock, their runner's set-off, for the check of the readings themselves (his word, 2026-11-19: do the run, stay and timing
        # readings go with flag advantage; `cases.py ladder`): the flag lead (R-408) and the holder of the stand at fixed seconds from it, and the second of every cap
        # and every morale boost in the FLAG_TRACK_FOR that follow, by side. `told_after` is the seconds from it to the play's own t0 (the second the run is told by the
        # hall's rule, R-461, or our own cap when we ran first), and `run_told_after` the part of it that is the hall's rule. Nothing here is matched on or judged by
        side_ = lambda h: "own" if h == A else "theirs"
        kw["track"] = {"told_after": int(w0) - o_, "run_told_after": int(f["s0"]) - o_, "left_s": int(T) - o_, "at": list(FLAG_TRACK_S),
                       "lead": [M.lead_value(A, o_ + h) if o_ + h <= T else None for h in FLAG_TRACK_S],
                       "stand": [(lambda h_: "own" if h_ == A else "theirs" if h_ == B else "nobody")(M.st.stand_owner(o_ + h)[0]) if o_ + h <= T else None for h in FLAG_TRACK_S],
                       "caps": [[int(u) - o_, side_(h)] for u, h in M.st.caps if o_ < u <= o_ + FLAG_TRACK_FOR],
                       "boosts": [[int(u) - o_, side_(h)] for u, h in M._boosts() if o_ < u <= o_ + FLAG_TRACK_FOR]}
        # ... and what else a team can see at that second (R-539: a build is a fixed state, never a call, but it bears on which call is right): who their runner is and who
        # ours is, as properties (a backline monk away is not a warrior away); where each main team stands, as a step on its ladder; each whole team's snares and speed
        if getattr(M, "_team_props", None) is None: M._team_props = {k: M._props(list(M.st.players[k])) for k in M.st.teams}
        kw["their_runner"] = dict(M._props(lead_(f)), role=f["runner"])
        kw["our_runner"] = dict(M._props(lead_(g)), role=g["runner"]) if (g is not None and not inhand) else None
        kw["steps"] = [M._main_step(A, int(w0))[0], M._main_step(B, int(w0))[0]]
        kw["teams"] = {k: [M._team_props[A][k], M._team_props[B][k]] for k in ("snare", "speed", "self_defence")}
        if ours == "a flag already in hand":
            # R-486: the flag in hand is a timing choice. When their flag gets in, the team with a flag in hand overcaps at once, or holds it and plays on with eight
            # (in position at the stand, or with the carrier kept in the fight: "do we GET in position to overcap or do we use the 8v7/8v8 time to hold the flag; and
            # if we do get in position, do we cap instantly or do we hold?"). A hold is judged by what the time bought and by whether it gave up a boost, on its own
            # clock: from their cap to ours, or to their boost, or to where our flag was put down
            caps_b = K.caps(B, w0, w1 + 1)
            tc = caps_b[-1] if caps_b else None
            ans = tc is not None and bool(K.caps(A, tc - 1, tc + ANSWER_CAP_S))
            u = min(int(tc), T) if tc is not None else None
            c = next((a for a in g["ids"] if M.AL[a][u] and M.carrying(a, u)), None) if tc is not None else None
            if tc is None or ans:
                t1 = min(w1 + ANSWER_CAP_S, T)
                if tc is not None: kw["hand"] = "overcap at once"; scen += ", capped at once"; kw["said"][1] += ", capped at once"
                out.append(_play(M, "flag", "own", A, w0, t1, who, scen, "Answer their cap at once", {},
                                 any_of={"their flag does not get in": not caps_b, f"our cap follows theirs within {ANSWER_CAP_S} s": ans}, beside=bes(t1), **kw))
            elif c is None:
                # no flag of ours in hand any more when theirs gets in: capped first (the team did not hold the stand and took it; kept to just before their boost, that
                # is the timing of R-400 and R-407), or put down
                t1 = min(w1 + ANSWER_CAP_S, T)
                first = g["how"] == "captured" and g["e"] <= tc
                owner, since = M.st.stand_owner(max(g["e"] - 1, 0))
                pre = first and owner == B and (BOOST_EVERY - (g["e"] - since) % BOOST_EVERY) <= BOOST_LATE_S
                kw["hand"] = "capped before theirs got in" if first else "put down before theirs got in"
                scen += ", capped before theirs got in" if first else ", put down before theirs got in"
                kw["said"][1] += ", capped before theirs got in" if first else ", put down before theirs got in"
                out.append(_play(M, "flag", "own", A, w0, t1, who, scen, "Cap just before their boost, or keep the flag for their cap", {"our cap lands just before their boost": bool(pre)}, beside=bes(t1), ruled=False, **kw))
            else:
                placed = d(M.P[c][u], M.hall.stand) < STAND_R          # in position to overcap: at the stand itself, not somewhere in the stand area (RJT v RACK 2:30: RACK's Stand Mes, a long way from it, "is not in position to overcap")
                ours_cap = g["e"] if g["how"] == "captured" and g["e"] > tc else None
                their_boost = next((v for v, h in M._boosts() if h == B and v > tc), None)
                t1 = int(min(x for x in (ours_cap, their_boost, g["e"] if g["e"] > tc else None, tc + FLAG_JOB_MAX_S, T) if x is not None))
                kw["hand"] = "in position, hold" if placed else "hold, not in position to overcap"
                held_for = (ours_cap or t1) - tc
                scen += (", held in position at the stand" if placed else ", held, its carrier not in position to overcap") + (f" (capped {int(held_for)} s after theirs)" if ours_cap else " (not capped)")
                kw["said"][1] += (", held in position at the stand" if placed else ", held, its carrier not in position to overcap") + (f" (capped {int(held_for)} s after theirs)" if ours_cap else " (not capped)")
                hA, hB = K.died_main(A, tc, t1), K.died_main(B, tc, t1)
                b_ = dict(bes(t1), held_s=int(held_for), in_position=bool(placed), deaths_while_held=[hA, hB], their_boost_landed=bool(their_boost is not None and their_boost <= t1 and (ours_cap is None or their_boost < ours_cap)))
                out.append(_play(M, "flag", "own", A, w0, t1, who, scen, "Hold the flag and play on with eight: give up no boost, and lose no more players than they do while it is held",
                                 {"our flag is capped before their boost lands": ours_cap is not None and (their_boost is None or ours_cap <= their_boost), "no more of ours die at the main fight than of theirs while it is held": hA <= hB},
                                 beside=b_, ruled=False, **kw))
        elif ours == "stay":
            # A team that runs no first flag carries no stay job at the opening (R-565; his mark on Men v NwAy 0:00, Classic, the call incorrect: "they don't have 2
            # extra players"): the first flag walks up with their team, so nobody is away for it, and the team that brought none may have nobody at the stand at all
            # (NwAy: four out by the back door, four at home). Its job is the opening's, get the first flag in (`opening_plays`, R-500); what it did instead is told
            # and judged by its own rows (the split). The opening is another decision than the answer to a run (R-541)
            if f["pregame"] and first_flags: continue
            t1 = w1                                                      # the decision to stay ends when their flag is in (his mark, HC v Team 2:57, Classic: "should end when they cap"); the 10 s tail was Claude's
            job = "Kill with the two extra players before their flag is in" if f["double"] else "Kill with the extra player while their runner is away"
            out.append(_play(M, "flag", "own", A, w0, t1, [], scen, job + ", or their flag does not get in", {},
                             any_of={"more of theirs die at the main fight than of ours": dB(t1) > dA(t1), "their flag does not get in": f["how"] != "captured"}, beside=bes(t1), **kw))      # R-467: staying costs nothing if their flag fails
        elif (ours == "double run") == f["double"]:                      # single against single, double against double
            lv = K.lead(A, end)
            if first_flags and not f["double"]:      # R-500: at the opening nobody has a flag capped and nobody is behind on flags (his words on HC v Team 0:03): the job is the first flag, with no test of the flag lead or of deaths
                out.append(_play(M, "flag", "own", A, w0, end, who, scen, "Get the first flag in", {"our flag is capped": new["how"] == "captured"}, beside=bes(end), **kw))
                continue
            out.append(_play(M, "flag", "own", A, w0, end, who, scen, "Get the flag in, lose no more players than they do, and end no worse than half a flag behind",
                             {"our flag is capped": new["how"] == "captured", "no more of ours die at the main fight than of theirs": dA(end) <= dB(end),
                              "no worse than half a flag behind at the end, or no further behind than at the start": lv is None or lv >= -LEAD_HALF or (K.lead(A, w0) is not None and lv >= K.lead(A, w0))}, beside=bes(end), **kw))      # a run cannot answer for a deficit it started with (his mark, TFS v 옷옷옷옷 3:26; R-426: going less negative counts)
        elif ours == "double run":                                        # they single run, we double
            t1 = min(w1 + ANSWER_CAP_S + 5, T)                            # through their cap, and the answer to it
            gn = K.gain(A, w0, t1)
            out.append(_play(M, "flag", "own", A, w0, t1, who, scen, "Gain flag advantage through their next cap, and lose nobody while two are away",
                             {f"flag lead better by {FLAG_GAIN} or more": gn is not None and gn >= FLAG_GAIN, "nobody of ours dies at the main fight": dA(t1) == 0}, beside=bes(t1), **kw))
        else:                                                             # they double run, we single
            lv = K.lead(A, end)
            s0, s1 = M._main_step(A, w0)[0], M._main_step(A, end)[0]
            out.append(_play(M, "flag", "own", A, w0, end, who, scen, "Kill or take ground with the extra player, and end no worse than a flag behind",
                             {"no worse than a flag behind at the end": lv is None or lv >= -LEAD_ONE},
                             any_of={"more of theirs die at the main fight than of ours": dB(end) > dA(end), "ground taken": s0 is not None and s1 is not None and s1 < s0,
                                     "one of their NPCs dies": K.npcs(B, w0, end) > 0}, beside=bes(end), **kw))
    # A team held in its base has no flag decision (R-621), so no play of its own is told for the other team's run. The run itself is told, from the side of the
    # team that runs (his mark, Men v Apes 6:17: "Men runs flag on derv", Apes held in): once (R-521), so not where another play has told it already, and
    # not the first flag from the gates, which is the opening's (R-520). It carries no position, clock or record of what followed (`state`, `clock`, `after`):
    # it answers no run, so no reading of the flag answers takes it in
    for p in out:                                                         # told from the end of a hold: judged as any flag play, but its clock is neither their set-off nor our own cap, the two clocks the readings of the flag answers know, so none of them takes it in
        if p.get("after_hold"):
            for k_ in ("state", "after", "followed", "before", "clock", "track"): p.pop(k_, None)
    told_ids = {x_ for p in out if not p.get("after_hold") for x_ in (p["run_id"], p["answer_id"]) if x_}
    for f in held_out:
        if rid_(f) in told_ids or (f["pregame"] and f["s0"] <= OPEN_BY_S): continue
        told_ids.add(rid_(f))
        B, A = f["tm"], 3 - f["tm"]
        said = [run_words(f), f"{M.m.tag[A]} is held in its own base or pit"]
        out.append(_play(M, "flag", "run", B, f["s0"], min(f["e"], T), [role[a] for a in dict.fromkeys(f["ids"])], "; ".join(said), "Get the flag in", {"the flag is capped": f["how"] == "captured"},
                         beside={"flag": f["how"], "form": f["form"], "off": int(f.get("off", f["s0"])), "end": int(f["e"])}, ruled=False, call="double run" if f["double"] else "single run",
                         soh=bool(f["soh"]), run_id=rid_(f), answer_id=None, said=said))
    # ... and the flag a held team runs itself, the hold still on as it leaves the base (Book v hook 6:54: Dervish 2 out by the back door with seven of hook in
    # Book's base, and caps). Told as a fact of the team that ran it: who, by which door, capped or not, and whose run was out with it. It has no job and no verdict
    # (`met` None, no tests), and no position, clock or after: what a held team does is no decision of its own (R-621). Most of these runs are told already, as the
    # run the other team answers; this is for those lost because the other team's flag was out first (R-521: once)
    for f in sorted(runs, key=lambda f: f["s0"]):
        B, A = f["tm"], 3 - f["tm"]
        if min(f["e"], T) - f["s0"] < 10 or not pinned_at(B, f["s0"]) or not untold(f) or (f["pregame"] and f["s0"] <= OPEN_BY_S): continue
        left, door = _left_base(M, f)
        if left is None or not pinned_at(B, left): continue
        beside_ = max((g for g in runs if g["tm"] == A and g["s0"] <= left < g["e"]), key=lambda g: g["s0"], default=None)      # the other team's flag, out at that second
        said = [run_words(f) + f", out of its own base{f' by the {door}' if door else ''} while held in by {M.m.tag[A]}" + (", capped" if f["how"] == "captured" else ", not capped"),
                f"{M.m.tag[A]}'s own flag is out with {carried(beside_)}" if beside_ is not None else f"{M.m.tag[A]} has no flag out"]
        out.append(_play(M, "flag", "run", B, f["s0"], min(f["e"], T), [role[a] for a in dict.fromkeys(f["ids"])], "; ".join(said), "", {},
                         beside={"flag": f["how"], "form": f["form"], "off": int(f.get("off", f["s0"])), "end": int(f["e"]), "left": int(left), "door": door, "their_run": beside_ and rid_(beside_)},
                         ruled=False, met=None, held_in=True, call="double run" if f["double"] else "single run", soh=bool(f["soh"]), run_id=rid_(f), answer_id=None, said=said))
    return out


# ---- a split record read by the second (the main-team rebuild, step 6a; R-439: "who is on a split is who is there at that moment, not everyone the split ever had")
def _by_second():
    import common
    return common.MAIN_BUILD


def _spans(q):
    """A member's own spells on his split record. The record keeps them with `common.MAIN_BUILD`; without, his first second to his last, as before."""
    return q.get("spans") or [[q["from"], q["to"]]]


def _on_rec(x, a, u, pad=SPLIT_GAP_S):
    """He is on record x at second u: inside one of his own spells, widened by `pad` either side (step 6a; the spells are joined across SPLIT_GAP_S already)."""
    return any(b == a and any(s - pad <= u <= e + pad for s, e in _spans(q)) for b, q in zip(x["ids"], x["members"]))


# ---- pushing the flagger (R-427), and the flagger's side (gap 8)
def _push_not_split(M, x, p):
    """Whether a split attempt x is the push p on a flagger and no split (his marks, Men v RACK 0:36 and 1:32, HC v Team 4:24,
    HC v cope 3:24: "this is a flag push rather than a split"): its players came to a flagger already on his run (going back,
    at his spawn or carrying), were on him within SPLIT_GAP_S of crossing, and left the enemy's ground within SPLIT_GAP_S of the
    push ending: they were there for the flag. Players who stay on after the flag has gone, or who die there, are a split whose defender carries his flag (R-430;
    HC v cope 0:20 and 0:32, Classic: "the lone defender carries his flag"; TFS v 옷옷옷옷 6:20)."""
    if x["tm"] != p["tm"] or not set(x["ids"]) <= set(p["ids"]) or x.get("end") != "left": return False      # every player who went is on the flagger (a player who travels with them without crossing is of the push too, R-573)
    # on him when he crosses, or from within SPLIT_GAP_S after: a push still on at the crossing counts whenever it began (round 8, list A 2: a push begun
    # further out that follows the flagger in, Team v BcS 1:28 to 1:46); gone within SPLIT_GAP_S of the push ending
    if not (p["t"] <= x["t_in"] + SPLIT_GAP_S and p["t1"] >= x["t_in"] and x["t1"] <= p["t1"] + SPLIT_GAP_S): return False
    b, u = p["flagger"], int(p["t"]) - int(p["t"]) % SPLIT_STEP
    near = lambda v: bool(M.AL[b][v]) and any(M.AL[a][v] and M.P[a][v] and d(M.P[a][v], M.P[b][v]) < FIGHT_LINK for a in p["ids"])
    while u - SPLIT_STEP >= 0 and near(u - SPLIT_STEP): u -= SPLIT_STEP
    return bool(M._flagger(b, 3 - p["tm"], u, pushed=True))


def _split_on_carrier(M, p, splits):
    """A split player on a defender who carries his flag is a split with a part-run (R-430), not a push on a flagger (his mark, TFS v 옷옷옷옷 6:20),
    unless its players came for the flagger and left when the flag had gone (R-530)."""
    tm = p["tm"]
    if _by_second():      # today's test, and one of the pushers is a split player at that second (R-430: "a split player on a defender who carries his flag")
        return any(x["tm"] == tm and x["t_in"] <= p["t"] <= x["t1"] + 4 and set(p["roles"]) <= {q["role"] for q in x["members"]} and any(q["role"] in p["roles"] and _on_rec(x, a, p["t"]) for a, q in zip(x["ids"], x["members"])) for x in splits) and not any(_push_not_split(M, x, p) for x in splits)
    return any(x["tm"] == tm and x["t_in"] <= p["t"] <= x["t1"] + 4 and set(p["roles"]) <= {q["role"] for q in x["members"]} for x in splits) and not any(_push_not_split(M, x, p) for x in splits)


def front_stays(M):
    """What each player who goes onto the enemy's ground by the front is there for, second by second (round 12, job P2; switch `common.PUSH_NOT_SPLIT`): their
    flagger ("push") or their NPCs ("split"). One dict a stay: the player, its first and last second, "word" {second: "push", "split" or None}, "on" {second:
    the flaggers he is on, (player, pickup)}, and "him" {second: those he has hit or stands inside the aggro bubble of}.
      A stay is his time on the enemy's ground, off it for no longer than SPLIT_GAP_S, alive throughout; it is by the front when the first door, or footmen,
      he stands at is the front one.
      On the flagger: the other team has a flagger at that second (`flagger_seconds`), and he is within PUSHFLAG_R of him, hits him or casts on him, or
        stands at their front door or footmen while the flagger goes back for the flag, waits at his spawn, or carries it on his own ground.
      Going for the NPCs: he is in the pit, hits a pit NPC, or stands at the back door. It is told from the turn: from where he began to run for their Lord
        with all the enemy farther from the Lord than he is and none inside the aggro bubble of him, hitting no flagger after it; and players whose stays run
        together turn with the first of them, where he meets no flagger between.
      The stay takes the word of what came first, back to its start, and keeps it until the other comes. A player never on the flagger himself (no hit on him,
        never inside the bubble) before he goes for the NPCs is on the split from his start (R-573: the others are near because the fight is there); one who
        is never on him and never goes for the NPCs is left as he was read (None).
      A part-run (R-535: a player at home for the split who takes his flag with him) is a flagger only for players who were on him before he had that flag.
    No figure of its own. Never asked while the splits are still being read for the flags (`part_run_at`)."""
    if getattr(M, "_front_stays", None) is not None: return M._front_stays
    M._front_stays = out = []
    st, m, T, hall = M.st, M.m, M.T, M.hall
    if hall is None: return out
    up = lambda a, u: 0 <= u <= T and bool(M.AL[a][u]) and bool(M.P[a][u])
    FS, lives, hz = M.flagger_seconds(), M.flag_lives(), collections.defaultdict(list)
    for e in m.o["ev"]:
        if e[1] in ("dm", "af", "sa") and e[2] in M.P: hz[(e[2], int(e[0] / 10))].append(e[3])
    life = {(c[0], c[1]): k for k, L in enumerate(lives) for c in L["carries"]}
    part = {}                                             # the flags whose first carry is a part-run, on half of its seconds or more: when he had it
    for k, L in enumerate(lives):
        if L["carries"]:
            a, p = L["carries"][0][:2]; e = M.carry_to(L["carries"][0], [L])
            if 2 * sum(bool(M.part_run_at(a, u)) for u in range(max(int(p), 0), min(int(e), T) + 1)) >= max(int(e) - int(p), 1): part[k] = p
    for tm in st.teams:
        foe = 3 - tm
        if foe not in st.side or st.side[foe] not in hall.lord: continue
        side, pit_way = st.side[foe], hall.to(hall.lord[st.side[foe]])
        to_lord = lambda a, u: pit_way.get(hall.snap(M.P[a][u])) if up(a, u) else None
        is_pit = lambda y: isinstance(y, int) and y in st.geo.npcs and st.geo.npcs[y].get("team") == foe and bool(st.geo.npcs[y].get("pit"))
        V = []
        for a in st.players[tm]:
            L = []
            for u in range(T + 1):
                if not up(a, u) or not M._deep(a, u): continue
                if L and u - L[-1][1] <= SPLIT_GAP_S and all(up(a, x) for x in range(L[-1][1], u)): L[-1][1] = u
                else: L.append([u, u])
            for v0, v1 in L:
                if v1 - v0 < 5: continue
                way = next((k.split()[0] for k in (M._deep(a, u) for u in range(v0, v1 + 1)) if k and k.startswith(("front", "back"))), None) or M.lane(a, v0)
                if way == "front": V.append({"a": a, "tm": tm, "t0": v0, "t1": v1})
        for v in V:
            a, near, him, hit, goes, run = v["a"], collections.defaultdict(set), collections.defaultdict(set), set(), set(), []
            for u in range(v["t0"], v["t1"] + 1):
                at, H = M._deep(a, u), hz.get((a, u), ())
                for b, (doing, p) in FS.get(foe, {}).get(u, {}).items():
                    if not up(b, u): continue
                    r, hits = d(M.P[a][u], M.P[b][u]), b in H
                    home = M.place_at(b, u)
                    door = (at or "").startswith("front") and (doing != "carrying" or (home[0] in HOMEG and home[1] == side))
                    if r <= PUSHFLAG_R or hits: near[u].add((b, p))
                    if door: v.setdefault("door", {}).setdefault(u, set()).add((b, p))
                    if r <= FIGHT_CLOSE or hits: him[u].add((b, p))
                    if hits: hit.add(u)
                if at == "pit" or (at or "").startswith("back") or any(is_pit(y) for y in H): goes.add(u)
                if at and u - 2 >= v["t0"]:                # he runs for their Lord with nobody before him and nobody on him
                    w1 = to_lord(a, u); w0 = to_lord(a, u - 2) if w1 is not None else None
                    if w0 is not None and w1 < w0:
                        foes = [b for b in st.players[foe] if up(b, u)]
                        if foes and all(d(M.P[a][u], M.P[b][u]) >= FIGHT_CLOSE for b in foes) and all(w is None or w > w1 for w in (to_lord(b, u) for b in foes)):
                            if run and u - run[-1][1] <= 2: run[-1][1] = u
                            else: run.append([u, u])
            v.update(near=near, him_=him, hit=hit, goes=goes, run=run)
        for v in V: v["mates"] = [x for x in V if x["t0"] <= v["t1"] and x["t1"] >= v["t0"]]
        for v in V:
            known = {}
            def counts(b, p):                             # a part-run counts only where one of them was on him before he had the flag
                k = life.get((b, p))
                if k not in part: return True
                if k not in known:
                    us = [u for x in v["mates"] for u, s_ in x["near"].items() if any(life.get(q) == k for q in s_)]
                    known[k] = bool(us) and min(us) < part[k]
                return known[k]
            on = collections.defaultdict(set)
            for src in (v["near"], v.get("door") or {}):
                for u, s_ in src.items():
                    for b, p in s_:
                        if counts(b, p): on[u].add((b, p))
            v["on"] = dict(on)
            v["him"] = {u: s_ & on[u] for u, s_ in v["him_"].items() if u in on and s_ & on[u]}
        for v in V:
            v["turn"], last, lf = [], "", v["t0"] - 1
            for u in sorted(set(v["on"]) | v["goes"]):
                if u in v["goes"]:
                    if last != "goes":
                        c = [a_ for a_, b_ in v["run"] if a_ <= u and (b_ >= u - 2 or not any(b_ < w <= u for w in v["on"])) and not any(a_ <= w <= u for w in v["hit"])]
                        v["turn"].append((min(c) if c else u, u, lf)); last = "goes"
                else: last, lf = "on", u
        for v in V:
            turns = []
            for t_, u, lf in v["turn"]:
                with_ = [t2 for x in v["mates"] for t2, u2, _ in x["turn"] if lf < t2 <= u and x["t0"] <= u]
                turns.append((max(min([t_] + [z for z in with_ if not any(z < f <= u for f in v["on"])]), v["t0"]), u))
            inside = lambda u: any(a_ <= u <= b_ for a_, b_ in turns)
            ev = sorted([(u, "push") for u in v["on"] if not inside(u)] + [(a_, "split") for a_, _ in turns])
            cur, i, word = ev[0][1] if ev else None, 0, {}
            for u in range(v["t0"], v["t1"] + 1):
                while i < len(ev) and ev[i][0] <= u: cur = ev[i][1]; i += 1
                if u in v["goes"] and cur == "push" and not inside(u): cur = "split"
                word[u] = cur
            first = min(v["goes"], default=None)
            if not v["him"] or (first is not None and min(v["him"]) >= first):      # never on him himself (before he goes)
                word = {u: None if first is None else "split" if u < first else w for u, w in word.items()}
            out.append({"a": v["a"], "tm": tm, "t0": v["t0"], "t1": v["t1"], "word": word, "on": v["on"], "him": v["him"]})
    return out


def pushers_off(M, K):
    """Who is taken off a split told by the front door because he is there for the flagger (`front_stays`): {(player, second)}, for the seconds in which that split
    is told by the front door and counts him. The splits are read once without it to have their doors and their players; nobody on a split by another door is
    read (Men v NwAy 11:48, Classic: Men's Prot passes NwAy's flagger on the way to a split by the back door).
      The split's back line goes with whom it stands with, as `split_plays` counts it (its `deep`): a player with no word of his own at that second (never on
    the flagger and never going for the NPCs, or a step off the enemy's ground behind the others) who stands inside the aggro bubble of a player taken off, and
    of none still on the split, is there with the pushers (push v True 15:58, push's 7 Monk; RJT v RACK 3:42, RJT's 7 Monk). Kept on the match."""
    if getattr(M, "_pushers_off", None) is None:
        import common
        M._pushers_off = set()
        if common.PUSH_NOT_SPLIT and M.hall is not None:
            runs = M.run_starts()
            split_plays(M, K, runs)                        # read with nobody taken off yet: main's own telling
            told = [(id_, a, u) for id_, p0, p1 in M._front_told for a, us in M._split_on[id_].items() for u in us if p0 <= u <= p1]
            word = {(v["a"], u): w for v in front_stays(M) for u, w in v["word"].items() if w}
            off, at = {(a, u) for _, a, u in told if word.get((a, u)) == "push"}, collections.defaultdict(set)
            for id_, a, u in told: at[(id_, u)].add(a)
            near = lambda a, b, u: bool(M.P[a][u] and M.P[b][u]) and d(M.P[a][u], M.P[b][u]) < FIGHT_CLOSE
            back = {(a, u) for _, a, u in told if (a, u) not in word}
            M._pushers_off = off | {(a, u) for (id_, u), on_ in at.items() for a in on_ if (a, u) in back and any((b, u) in off and near(a, b, u) for b in on_)
                                    and not any(b != a and word.get((b, u)) == "split" and near(a, b, u) for b in on_)}
    return M._pushers_off


def told_pushes(M, K):
    """The pushes on a flagger that take the place of a split told by the front door and have no push record told (`pushers_off`), in the form of
    `Moments.flag_pushes`, read from `front_stays`. A player is taken off a split for the flagger he was last on (or, at the start of his stay, first comes to):
    that push is told, for as long as the players there for it are on him (a break of PUSHFLAG_GAP_S or less is the same push), where it lasts PUSHFLAG_S and one
    of them hits him or stands inside the aggro bubble of him. It may be over before the split was told from (Men v hold 4:08: the push, and the split told
    from 5:08)."""
    off, S_, out, m, st, T = pushers_off(M, K), SPLIT_STEP, [], M.m, M.st, M.T
    if not off: return out
    splits = [x for x in M.attempts() if x["kind"] == "split"]
    at, him, why = (collections.defaultdict(lambda: collections.defaultdict(set)) for _ in range(3))      # by the flag (the pushing team, the flagger, his pickup): who is on him at each second, who has hit him or is in his bubble, and the seconds a player taken off had his word from
    for v in front_stays(M):
        on = sorted(v["on"])
        for u in on:
            if v["word"][u] != "push": continue
            for q in v["on"][u]: at[(v["tm"],) + q][u].add(v["a"])
            for q in v["him"].get(u, ()): him[(v["tm"],) + q][u].add(v["a"])
        for u in range(v["t0"], v["t1"] + 1):
            if (v["a"], u) in off and v["word"][u] == "push" and on:
                w = max((x for x in on if x <= u and v["word"][x] == "push"), default=None)
                if w is None: w = next(x for x in on if v["word"][x] == "push")
                for q in v["on"][w]: why[(v["tm"],) + q][w].add(v["a"])
    lives = M.flag_lives()
    for (tm, b, p), us in at.items():
        foe, runs = 3 - tm, []
        for u in sorted(us):
            if runs and u - runs[-1][1] <= PUSHFLAG_GAP_S: runs[-1][1] = u
            else: runs.append([u, u])
        for t0, t1 in runs:
            if t1 - t0 < PUSHFLAG_S or not any(t0 <= u <= t1 for u in him[(tm, b, p)]) or not any(t0 <= u <= t1 for u in why[(tm, b, p)]): continue
            if any(q["tm"] == tm and q["flagger"] == b and q["t"] <= t1 + PUSHFLAG_GAP_S and q["t1"] >= t0 - PUSHFLAG_GAP_S for q in M.flag_pushes() if not _withheld(M, K, q, splits)): continue
            secs = collections.Counter(a for u in range(t0, t1 + 1) for a in us.get(u, ()))
            ids = [a for a, n in secs.most_common() if n >= PUSHFLAG_S] or [a for a, _ in secs.most_common(1)]
            steps, L = range(t0, t1 + 1, S_), next(L for L in lives if any(c[0] == b and c[1] == p for c in L["carries"]))
            in_main = collections.Counter(a for u in steps for a in M.main_team(tm, u - u % S_) if M.AL[a][u])
            mt = [a for a in st.players[tm] if in_main[a] * 2 >= len(steps)]      # their main team as it stood through the push, as the push record reads it
            main = bool(mt) and len(ids) >= 3 and sum(a in mt for a in ids) * 2 >= len(mt)
            c_ = next(c for c in L["carries"] if c[0] == b and c[1] == p); e = M.carry_to(c_, [L])
            died = any(t0 <= td <= t1 + 4 for td in st.death_times.get(b, []))
            doing = M.flagger_seconds()[foe][t0][b][0]
            near = lambda x, u: bool(M.AL[x][u] and M.P[x][u] and M.AL[b][u] and M.P[b][u])
            helped = [x for x in st.players[foe] if x != b and any(near(x, u) and d(M.P[x][u], M.P[b][u]) < FIGHT_CLOSE for u in range(t0, t1 + 1, S_)) and not (near(x, t0) and d(M.P[x][t0], M.P[b][t0]) < FIGHT_LINK)]
            out.append({"t": t0, "t1": t1, "tm": tm, "flagger": b, "role": m.roles[b], "doing": doing, "ids": ids, "roles": [m.roles[a] for a in ids], "main": main, "helped": sorted(m.roles[x] for x in helped),
                        "died": died, "dropped": not died and t0 <= e <= t1 + 4 and not (L["how"] == "captured" and abs((L["end"] or 0) - e) < 1), "flag": L["how"] or "open", "delay_s": None})
    return out


def _withheld(M, K, p, splits):
    """A push record not told, its players being told on a split (`_split_on_carrier`): not where one of them is off that split, there for the flagger."""
    if not _split_on_carrier(M, p, splits): return False
    off = pushers_off(M, K)
    return not any((a, u) in off for a in p["ids"] for u in range(int(p["t"]) // SPLIT_STEP * SPLIT_STEP, int(p["t1"]) + 1, SPLIT_STEP))


def push_plays(M, K):
    FR, out, role, done = _flag_rows(M), [], M.m.roles, {}
    splits = [x for x in M.attempts() if x["kind"] == "split"]
    for p in sorted(M.flag_pushes() + told_pushes(M, K), key=lambda q: q["t"]):
        tm, foe = p["tm"], 3 - p["tm"]
        # a split player on a defender who carries his flag is a split with a part-run (R-430), not a push on a flagger (his mark, TFS v 옷옷옷옷 6:20)
        if _withheld(M, K, p, splits): continue
        # the flag he is pushed on: carrying, the one in his hands; going back or at the spawn, the one he goes for (his next pickup). A flagger who has
        # just capped and turned back for the next flag was matched to the flag he had capped, and the push ended before it began (round 8, list A 1:
        # Team v BcS 1:28, RACK v chic 9:36)
        cand = [f for f in FR if f["tm"] == foe and p["flagger"] in f["ids"] and f["s0"] - 60 <= p["t"] <= f["e"] + 2]
        mine = [f for f in cand if (f["pick"] <= p["t"] if p["doing"] == "carrying" else f["pick"] >= p["t"])]      # at the spawn he may pick it up the second the push begins (RACK v chic 21:44)
        f = (mine or cand or [None])[0]
        key = (foe, f["pick"]) if f else (foe, p["t"])
        rec = [p["role"], p["t"], p["t1"]]                                # the push record itself (the flagger, from, to): the play holds the records it tells, so that
                                                                          # what reads a play's pushes takes these, never the records a time window happens to hold (HC v Men 20:06)
        if key in done:                                                   # a second push on the same flag: one play, everyone who pushed
            q, q2 = done[key]
            for r in p["roles"]:
                if r not in q["who"]: q["who"].append(r)
            q["pushes"].append(rec); q2["pushes"].append(rec)
            continue
        usual = _usual_arrival(M, foe)
        arrive = ((f["e"] - f["held_s"]) - max(f["pick"], f["s0"]) + (p["delay_s"] or 0)) if f and f["how"] == "captured" else None      # from when the flag is taken out: a flag kept at home before its run was not made late by the push (his mark, hook v hold 5:40: "a very very fast cap")
        if arrive is not None and usual is not None and arrive < 0.5 * usual: continue      # not a run from the spawn (a flag taken over near the stand): nothing to hold against the usual run
        stopped = (f is None and (p["died"] or p["dropped"])) or (f is not None and f["how"] != "captured")
        late = arrive is not None and usual is not None and arrive >= LATE_FLAG * usual
        t1 = f["e"] if f else p["t1"]
        n = len(p["roles"])
        scen = f"{M.m.tag[tm]} pushes {M.m.tag[foe]}'s flagger ({p['role']}, {p['doing']}) with {'its main team' if p['main'] else 'one player' if n == 1 else str(n) + ' players'}"
        bes = {"arrival_s": arrive, "usual_s": usual and round(usual), "against_usual": arrive and usual and round(arrive / usual, 2), "flag": f["how"] if f else p["flag"],
               "carrier_died": bool(p["died"]), "pickup_delay_s": p["delay_s"], "flag_lead": [K.lead(tm, p["t"]), K.lead(tm, t1)], "helped": p["helped"]}
        soh = bool(f and f["soh"])                                        # a Shadow of Haste run cannot be held against the usual run: set aside in the counts
        q = _play(M, "push flagger", "own", tm, p["t"], t1, p["roles"], scen, "Stop their flag, or make it 30% late", {},
                  any_of={"their flag is stopped": bool(stopped), "it arrives 30% or more later than usual": bool(late)}, beside=bes, pushers=n, main=bool(p["main"]), soh=soh)
        q["pushes"] = [rec]; out.append(q)
        helped = bool(p["helped"])                                        # the flagger's side: send help, or flag through it
        on_time = f is not None and f["how"] == "captured" and not late
        tests = {"the flag gets in, less than 30% late": on_time}
        if helped: tests["nobody else of ours dies meanwhile"] = K.died(foe, p["t"], t1, ids=set(M.st.players[foe]) - {p["flagger"]}) == 0
        out.append(_play(M, "flagger pushed", "own", foe, p["t"], t1, [p["role"]] + list(p["helped"]),
                         f"{M.m.tag[foe]}'s flagger ({p['role']}) is pushed by {n}; {M.m.tag[foe]} " + ("sends help (" + ", ".join(p["helped"]) + ")" if helped else "flags through it"),
                         "Get the flag in on time" + (", without losing a player for the help sent" if helped else ""), tests, beside=bes, helped=helped, soh=soh))
        out[-1]["pushes"] = [rec]; done[key] = (q, out[-1])
    return out


# ---- a split, from both sides, phase by phase (R-428 to R-430; Denning's review of 2026-11-13, R-438 to R-446)
def _runs(vals, times, min_s, keep_last=False):
    """Runs of a constant value over the sampled seconds, runs shorter than min_s merged into the longer neighbour:
    [(value, first second, last second)]."""
    runs = []
    for v, t in zip(vals, times):
        if runs and runs[-1][0] == v: runs[-1][2] = t
        else: runs.append([v, t, t])
    while len(runs) > 1:
        cand = range(len(runs) - 1) if keep_last else range(len(runs))       # keep_last: the last run stands however short (the game ended in it)
        i = min(cand, key=lambda i: runs[i][2] - runs[i][1])
        if runs[i][2] - runs[i][1] + SPLIT_STEP >= min_s: break
        near = lambda q: (sum(abs(x - y) for x, y in zip(runs[q][0], runs[i][0])) if isinstance(runs[i][0], tuple) else 0, -(runs[q][2] - runs[q][1]))     # a short stretch joins the neighbour whose numbers are nearest its own, then the longer one
        j = i - 1 if i == len(runs) - 1 else i + 1 if i == 0 else min((i - 1, i + 1), key=near)
        lo, hi = min(i, j), max(i, j)
        runs[lo:hi + 1] = [[runs[j][0], runs[lo][1], runs[hi][2]]]
        k = 0
        while k + 1 < len(runs):                                           # neighbours that are now the same value are one run
            if runs[k][0] == runs[k + 1][0]: runs[k:k + 2] = [[runs[k][0], runs[k][1], runs[k + 1][2]]]
            else: k += 1
    # (a short stretch joins the numbers it turns into as well as those it came from: the seconds in which a fight is forming are part of that fight. His marks,
    # Men v Apes 1:02, "four defenders, and one split", and hook v hold 12:47. Telling each numbers only from the second it was first true was tried on
    # 2026-11-15 and failed both rows)
    return [tuple(r) for r in runs]


def _split_killers(M, foe, Ss, times, ids):
    """Who killed a split that ends dead (R-519, as `split_plays` reads it; the same reading, for `defence`): the players of the defending team who hit one of
    its last players in the seconds before he died there, having come from their main team's fight. Returns (killers {player: seconds of the deaths}, ends_dead)."""
    st, T, S_, own_d = M.st, M.T, SPLIT_STEP, M.st.side.get(foe)
    def with_main(b, td):                             # he stood with his main team, away from home, in the 45 s before (as a collapser is told from a defender, R-429), and has not died since
        lo = max((int(x_) for x_ in st.death_times.get(b, []) if x_ <= td), default=-1)
        return any(u > lo and M.AL[b][u] and b in M.main_team(foe, u) and len(M.main_team(foe, u)) >= 3 and not (M.place_at(b, u)[1] == own_d and M.place_at(b, u)[0] in HOMEG)
                   for u in range(max(int(td) - 45, 0) // S_ * S_, max(int(td) - JOIN_S, 0) + 1, S_))
    foes_all, killers = set(st.players[foe]), {}
    last_on = next((s_ for s_ in reversed(Ss) if s_), [])
    ends_dead = times[-1] < T - S_ - 1 and bool(last_on) and all(any(times[-1] - 2 <= td <= times[-1] + 4 for td in st.death_times.get(a, [])) for a in last_on)
    for a in (last_on if ends_dead else ()):
        for td in st.death_times.get(a, []):
            if times[-1] - 2 <= td <= times[-1] + 4:
                for u_ in range(max(int(td) - FIGHT_HOLD_S, 0), int(td) + 1):
                    for x_, y_ in M.hits.get(u_, ()):
                        if y_ == a and x_ in foes_all and with_main(x_, td): killers.setdefault(x_, set()).add(int(td))
    return killers, ends_dead


def defence(M, foe, Ss, times, ids=None, others=None, to_end=False):
    """Who defends a split, as a stored label (round 8, step 5b; Fable Analysis 42's read 5, section 2, amended by read 7, section 1; from his set-5 marks).
    Read by nothing (R-496): `split_plays` still tells a split's defenders, phases, job, answer and call by its own reading, and stores this beside them on the
    split's record (`defence_label`, `came`). It becomes the play's defence when the cut is built, because a split's phases are cut by its defenders.

    One function, fed the split's players by the reading (`Ss[i]` = the players on the split at `times[i]`, 2 s apart) over the record's whole life. It never
    asks the name of the split or its record: a new cut changes what is passed in, not this. `ids` are all the split's players (default: everyone in `Ss`) and
    `others` the rest of the attacking team.

    A defender is a player who engages the split (his card 1, hold v RACK 24:54: two who walk back and never come within range defend nothing). By the reading:
      engaged   alive and within casting range (CAST_R, R-1110) of a living split player, but never while he stands among three or more of the attackers' other
                players, nor where the R-519 sorting gave him to the main fight (the one-fight exclusion, kept);
      hit       inside that exclusion, his own hit or cast lands on a split player in the reading's two seconds: a player who hits the split is on the split,
                whoever else is near (his card 10, HC v cope 0:46: cope's Hammer A walks over to HC's Ranger at the door beside the flag stand, where both teams
                stand); and, as it was, the player who came from his main fight and hit a split player in the seconds before it died there (R-519);
      healed    he lands a heal or a prot on a team mate who is engaged or hitting then, or was in the last FIGHT_HOLD_S (BcS v hook 6:30, his card 6);
      with      he is within casting range of a team mate who is engaged or hitting at that reading, and of none of the attackers' other players: the
                defenders' group, a monk standing with them, ready (his card 9, Men v RACK 3:42: the 8 Monk at Men's front door beside the Mes/A, no heal needed);
      a stay    a run of such readings, gaps of FIGHT_HOLD_S bridged, from its first `engaged` or `hit` reading (`healed` and `with` carry a stay on and start none:
                his cards 8 and 10), if JOIN_S long from there, or at once if he or a split player dies in it, or the game ends in it
                (`Moments.visits`, today's rule: a split walking past a player is not defended by him, HC v cope 2:28, his card 5);
      counted   from his stay, and before it, reading back with no gap, from the readings in which he had set out for the split (no other player of the
                attackers within casting range of him, and he is making for it: TURN_CLOSE nearer over 4 s to where it stood, as a turn is read, R-508) or
                stood at home between the split and his Lord (R-512, now only for a player who goes on to engage). Never before the split's first reading.
    A player with no stay is not a defender. `came` keeps, NOT READY (too wide when first built: a runner going home was in it), the runs of TURN_S or more
    of a player with no stay who stood at home so, or set out having left a fight with the attackers' other players (linked with one of them, `Moments.linked`,
    in the JOIN_S before he set out): who, from, to, how, where from, whether from his main team's fight, and why it ended (the split died first, the split
    left first, he turned back).

    Returns {"on": {player: [a flag a reading]}, "label": [{"who", "stretches": [[from, to, kind]]}] for the players with a stay,
             "came": {"ready": False, "players": [...], "collapse": [roles], "full": bool}}."""
    st, m, T, S_, tm = M.st, M.m, M.T, SPLIT_STEP, 3 - foe
    own_d, role, n = st.side.get(foe), m.roles, len(times)
    ids = sorted({a for s in Ss for a in s}) if ids is None else list(ids)
    mates = [a for a in st.players[tm] if a not in ids] if others is None else list(others)
    up = lambda a, u: bool(M.AL[a][u]) and bool(M.P[a][u])
    at_main = lambda b, u: M.with_rest(b, mates, u)   # standing among three or more of the attackers' other players
    excl = lambda b, u: at_main(b, u) or M.fight_side(b, u) == "main"      # the one-fight exclusion (never in two fights at once; the R-519 sorting)
    pit_way = M.hall.to(M.hall.lord[own_d]) if M.hall is not None and own_d in M.hall.lord else {}
    to_pit = lambda p: pit_way.get(M.hall.snap(p), 1e9)
    killers, ends_dead = _split_killers(M, foe, Ss, times, ids)
    killing = lambda b, u: any(td - FIGHT_HOLD_S - S_ < u <= td + S_ for td in killers.get(b, ()))
    split_deaths = [td for a in ids for td in st.death_times.get(a, [])]
    D = list(st.players[foe])
    live = [[a for a in s if up(a, u)] for u, s in zip(times, Ss)]
    near = lambda b, i: min((d(M.P[b][times[i]], M.P[a][times[i]]) for a in live[i]), default=1e9)
    acts_on = lambda b, i: any(x_ == b and y_ in live[i] for v in (times[i], times[i] + 1) for x_, y_ in M.acts.get(v, ()))      # his own hit or cast on a split player in this reading
    rng = {b: [up(b, u) and near(b, i) < CAST_R and not excl(b, u) for i, u in enumerate(times)] for b in D}
    hit = {b: [up(b, u) and not rng[b][i] and ((excl(b, u) and acts_on(b, i)) or (killing(b, u) and M.fight_side(b, u) != "main")) for i, u in enumerate(times)] for b in D}
    eng0 = {b: [rng[b][i] or hit[b][i] for i in range(n)] for b in D}
    back = max(1, FIGHT_HOLD_S // S_)
    def aid(b, i):                                    # he lands a heal or a prot on a team mate engaged then or in the last FIGHT_HOLD_S
        u = times[i]
        if not up(b, u) or excl(b, u): return False
        return any(x_ == b and z in eng0 and any(eng0[z][q] for q in range(max(i - back, 0), i + 1)) for v in (u, u + 1) for x_, z in M.aid.get(v, ()))
    def group(b, i):                                  # with the defenders: within casting range of an engaged team mate and of none of the attackers' other players
        u = times[i]
        if not up(b, u) or excl(b, u) or any(up(q, u) and d(M.P[b][u], M.P[q][u]) < CAST_R for q in mates): return False
        return any(z != b and eng0[z][i] and d(M.P[b][u], M.P[z][u]) < CAST_R for z in D)
    why = {b: ["engaged" if rng[b][i] else "hit" if hit[b][i] else "healed" if aid(b, i) else "with" if group(b, i) else None for i in range(n)] for b in D}
    eng = {b: [k is not None for k in why[b]] for b in D}
    # a stay begins with a reading in which he is himself on the split (`engaged` or `hit`): standing with a defender, or healing one, carries a stay on and
    # starts none (round 8, Fable Analysis 43's read 1, section 3; his cards 8 and 10: "exactly those within casting range"). Otherwise as `Moments.visits`:
    # readings FIGHT_HOLD_S apart are one run; it is a stay if JOIN_S long from that first reading, or he or a split player dies in it, or the game ends in it
    core = {b: [k in ("engaged", "hit") for k in why[b]] for b in D}
    def stays(b):
        fl, deaths, keep, i, gap = eng[b], list(st.death_times.get(b, [])) + split_deaths, [False] * n, 0, max(1, FIGHT_HOLD_S // S_)
        while i < n:
            if not fl[i]: i += 1; continue
            j = i
            while True:
                nxt = next((q for q in range(j + 1, min(j + gap + 1, n - 1) + 1) if fl[q]), None)
                if nxt is None: break
                j = nxt
            a_ = next((q for q in range(i, j + 1) if core[b][q]), None)
            if a_ is not None and ((j - a_ + 1) * S_ >= JOIN_S or any(times[i] - 2 <= td <= times[j] + 4 for td in deaths) or (to_end and j == n - 1)):
                for q in range(a_, j + 1): keep[q] = True
            i = j + 1
        return keep
    stay = {b: stays(b) for b in D}
    # R-512, as it was read: on his own ground, the split on his side of the hall, his walk to his own Lord no longer than the nearest split player's, and no
    # group of the attackers' other players nearer to him than the split is
    def blocks(b, i):
        u = times[i]
        if not up(b, u) or excl(b, u): return False
        if not (M.place_at(b, u)[1] == own_d and M.place_at(b, u)[0] in HOMEG): return False
        there = [a for a in live[i] if M.place_at(a, u)[1] == own_d]
        if not there or to_pit(M.P[b][u]) > min(to_pit(M.P[a][u]) for a in there): return False
        up_ = [q for q in mates if up(q, u)]
        front = [q for q in up_ if any(o is not q and d(M.P[q][u], M.P[o][u]) < FIGHT_LINK for o in up_)]
        return min(d(M.P[b][u], M.P[a][u]) for a in there) <= min((d(M.P[b][u], M.P[q][u]) for q in front), default=1e9)
    def making(b, i):                                 # over the 4 s to this reading he came TURN_CLOSE nearer to where the split stood 4 s before (his own move, R-508)
        u = times[i]
        if u < 4 or not up(b, u) or not up(b, u - 4): return False
        was = [M.P[a][u - 4] for a in live[i] if up(a, u - 4)]
        return bool(was) and min(d(M.P[b][u - 4], q) for q in was) - min(d(M.P[b][u], q) for q in was) >= TURN_CLOSE
    mk = {b: [making(b, i) for i in range(n)] for b in D}
    free = lambda b, u: up(b, u) and not any(up(q, u) and d(M.P[b][u], M.P[q][u]) < CAST_R for q in mates)      # he has left his fight: no other player of the attackers within casting range
    span4 = max(1, 4 // S_)
    setout = {b: [free(b, times[i]) and any(mk[b][q] for q in range(i, min(i + span4, n - 1) + 1)) for i in range(n)] for b in D}      # a reading inside 4 s over which he made for it
    stood = {b: [blocks(b, i) for i in range(n)] for b in D}
    on, label = {}, []
    for b in D:
        kind = [(why[b][i] or "stay") if f else None for i, f in enumerate(stay[b])]      # "stay": a bridged reading inside his stay
        for i in range(n):
            if stay[b][i] and (i == 0 or not stay[b][i - 1]):
                q = i - 1
                while q >= 0 and kind[q] is None and (setout[b][q] or stood[b][q]):
                    kind[q] = "set out" if setout[b][q] else "stood at home"; q -= 1
        on[b] = [k is not None for k in kind]
        runs = []
        for i, k in enumerate(kind):
            if k is None: continue
            if runs and runs[-1][2] == k and runs[-1][1] == times[i] - S_: runs[-1][1] = int(times[i])
            else: runs.append([int(times[i]), int(times[i]), k])
        if runs: label.append({"who": role[b], "stretches": runs})
    # those who came and never had a stay (not ready)
    over = max((u for u, s in zip(times, live) if s), default=times[0])      # the split's last reading with a living player on it
    def from_main(b, t):
        for u in range(max(t - 45, 0) // S_ * S_, max(t - JOIN_S, 0) + 1, S_):
            if M.AL[b][u] and b in M.main_team(foe, u) and len(M.main_team(foe, u)) >= 3 and not (M.place_at(b, u)[1] == own_d and M.place_at(b, u)[0] in HOMEG): return True
        return False
    left_fight = lambda b, t: any(up(b, u) and any(up(q, u) and M.linked(b, q, u) for q in mates) for u in range(max(t - JOIN_S, 0) // S_ * S_, t + 1, S_))
    came, coming = [], {b: [False] * n for b in D}
    for b in D:
        if any(stay[b]): continue
        fl, i = [(setout[b][i] or stood[b][i]) and bool(live[i]) for i in range(n)], 0
        while i < n:
            if not fl[i]: i += 1; continue
            j = i
            while j + 1 < n and (fl[j + 1] or (j + 2 < n and fl[j + 2])): j += 1
            a_, b_ = int(times[i]), int(times[j])
            how = "set out" if sum(setout[b][i:j + 1]) * 2 >= sum(fl[i:j + 1]) else "stood"
            if (j - i + 1) * S_ >= TURN_S and (how == "stood" or left_fight(b, a_)):
                for q in range(i, j + 1): coming[b][q] = True
                kd, sd = M.place_at(b, a_)
                came.append({"who": role[b], "from": a_, "to": b_, "how": how, "where": kd + ("" if sd is None or kd in ("stand", "greater stand", "field") else " (own)" if sd == own_d else " (theirs)"),
                             "from_main": bool(from_main(b, a_)), "why": ("the split died first" if ends_dead else "the split left first") if b_ + FIGHT_HOLD_S >= over else "turned back"})
            i = j + 1
    full = any(live[i] and all(on[b][i] or coming[b][i] for b in D if M.AL[b][times[i]]) and any(coming[b][i] for b in D) for i in range(n))
    return {"on": on, "label": label,
            "came": {"ready": False, "players": sorted(came, key=lambda c: (c["from"], c["who"])), "collapse": sorted({c["who"] for c in came if c["from_main"]}), "full": full}}


def in_the_way(M, foe, b, u, s, mates):
    """Does this player of `foe` stand in the split's way at second u (R-512)? On his own ground, the split (`s`) on his side of the hall, his walk to his own
    Lord no longer than the nearest split player's, and no group of the attackers' other players (`mates`, two or more together) nearer to him than the split
    is. The one reading of it, asked by `split_plays` (`defends`) and by the defenders' record (`split_acts`)."""
    own_d = M.st.side.get(foe)
    if not (M.place_at(b, u)[1] == own_d and M.place_at(b, u)[0] in HOMEG): return False
    pit_way = M.hall.to(M.hall.lord[own_d]) if M.hall is not None and own_d in M.hall.lord else {}
    to_pit = lambda p: pit_way.get(M.hall.snap(p), 1e9)
    there = [a for a in s if M.AL[a][u] and M.P[a][u] and M.place_at(a, u)[1] == own_d]
    if not there or to_pit(M.P[b][u]) > min(to_pit(M.P[a][u]) for a in there): return False
    up = [m for m in mates if M.AL[m][u] and M.P[m][u]]
    front = [m for m in up if any(n is not m and d(M.P[m][u], M.P[n][u]) < FIGHT_LINK for n in up)]
    return min(d(M.P[b][u], M.P[a][u]) for a in there) <= min((d(M.P[b][u], M.P[m][u]) for m in front), default=1e9)


def base_res_up(M, b, u):
    """The second this player last came up, if that was at the base res and he is alive at u; else None. A base res is told from a return by a skill as in
    `_hard_res` and `Moments.home_from`: within 3 s of the two-minute res."""
    if not (M.AL[b][u] and M.P[b][u]): return None
    died = max((td for td in M.st.death_times.get(b, []) if td < u), default=None)
    down = next((v for v in range(min(int(died), M.T), u + 1) if not M.AL[b][v]), None) if died is not None else None      # (his samples can show him alive for a second or two after the death)
    up = next((v for v in range(down, u + 1) if M.AL[b][v]), None) if down is not None else None
    return None if up is None or min(M.st.res_phase(up), RES_EVERY - M.st.res_phase(up)) > 3 else up


def res_waits(M, foe, b, times, Ss, Cs=None):
    """The seconds at which this player of `foe`, up from the base res while the split is out, does not count in its defence yet (round 11, batch read 22
    section 2; R-1124 (3), R-1202 "if he stands with the defenders he is counted with them"). His two moments, hdm v hook: "3 defending until 8:17ish when 3 rit
    joins after base res" and "becomes a 5v4 (for hook) on split at around 10:31". He counts from the earlier of:
      with the defenders   he has stood within casting range (CAST_R, R-1110) of a defender already counted for JOIN_S unbroken (R-350), dated at its end as a
                           merge is held (R-1094): 8:16 and 10:34 in his two moments, where the first second in range gives 8:04 and 10:22;
      at the split         he stands within casting range of one of its players himself.
    `Cs[i]` = the other defenders counted at `times[i]`; where nobody is counted he waits for the split. A player who was home before the split came, and one who
    has been over on the other side of the hall since he came up, is read as every other comer is."""
    own = M.st.side.get(foe)
    if not any(times[0] - RES_EVERY <= td <= times[-1] for td in M.st.death_times.get(b, [])): return set()      # he came up at no base res while it was out
    out, up0, at, seen, over, since = set(), None, None, None, False, None       # after the base res at up0: the second he counts from, the last second asked, whether he has been over on the other side, and since when he stands with the defenders
    for i, (u, s_) in enumerate(zip(times, Ss)):
        up = base_res_up(M, b, u)
        if up is None or up < times[0]: continue
        if up != up0: up0, at, seen, over, since = up, None, up - 1, False, None
        over = over or any(M.P[b][v] and M.place_at(b, v)[1] != own for v in range(seen + 1, u + 1)); seen = u
        if over: continue
        by = lambda L: any(M.AL[a][u] and M.P[a][u] and M._reach(M.P[b][u], M.P[a][u]) < CAST_R for a in L)
        if at is None:
            since = (u if since is None else since) if Cs is not None and by([c for c in Cs[i] if c != b]) else None
            if by(s_) or (since is not None and u - since >= JOIN_S): at = u
        if at is None: out.add(u)
    return out


def flag_act(M, foe, b, u):
    """What this player of `foe` is doing about his team's flag at second u, or None: the kinds of `split_acts`' "flag"."""
    f = M._flagger(b, foe, u)
    if f != "carrying": return f
    k_, sd_ = M.place_at(b, u)
    return "part-run" if M.part_run_at(b, u) else "held at home" if M.held_at(b, u) else "carrying" if sd_ == M.st.side.get(foe) and k_ in HOMEG else "running it"


def takes_flag(M, foe, b, a_):
    """His next pickup of a flag at his own spawn after a_, where he is alive and on his own ground from a_ to it; else None."""
    own, u = M.st.side.get(foe), min(max(int(a_), 0), M.T)
    p = next((p for p in sorted(M.pick.get(b, ())) if p > a_), None)
    if p is None or not M.spawn.get(foe): return None
    q = min(max(int(p), 0), M.T)
    if not M.P[b][q] or d(M.P[b][q], M.spawn[foe]) >= SPAWN_R: return None
    return int(p) if all(M.AL[b][v] and M.P[b][v] and M.place_at(b, v)[1] == own and M.place_at(b, v)[0] in HOMEG for v in range(u, q + 1, SPLIT_STEP)) else None


def comes_as(M, foe, b, at, turned, runs):
    """How this player of `foe` comes to the defence against a split at `at`, having begun to come nearer to it at `turned` (`add_turn`; when he left his team for it is `left_team`) (round 11, batch read 21 section 2; R-429, R-441,
    R-1202). Three kinds of comer join whatever the numbers, "flag", "base res" and "home"; every other follows R-441, which names no origin (batch read 22 section
    2): a collapse when the defence becomes at least one more than the split, else a join (NwAy v Men 22:16, Men's Ritualist):
      flag      home for his team's flag (R-1202): a flag act at his turn or at `at`, the set-off of his flag run (`runs`, Moments.run_starts) begun by `at`, or
                the next flag at his spawn taken by him without leaving his ground, inside the time a player is his team's flagger before his pickup
                (PUSHFLAG_AHEAD_S; NwAy v Men 11:48, Monk 3)
      base res  up from the base res and not off his own ground since ("joins after base res", hdm v hook 8:17)
      home      on his own ground already when he turned (Claude's reading, his to correct)
      main      in his team's main group, off his own ground, at his turn or in the 45 s before it (the time `turn_of_add` and a collapser's coming are read over)
      other     none of these"""
    if runs is None: return "main"
    S_, own = SPLIT_STEP, M.st.side.get(foe)
    at, t = (min(max(int(v), 0), M.T) // S_ * S_ for v in (at, at if turned is None else turned))
    home = lambda u: M.place_at(b, u)[1] == own and M.place_at(b, u)[0] in HOMEG
    if any(flag_act(M, foe, b, u) in FLAG_HOME for u in (t, at)): return "flag"
    if any(r["a"] == b and r["set_off"] is not None and r["set_off"] <= at and r["pickup"] >= t for r in runs): return "flag"
    tk = takes_flag(M, foe, b, at)
    if tk is not None and tk - at <= PUSHFLAG_AHEAD_S: return "flag"
    up = base_res_up(M, b, t)
    if up is not None and all(not M.P[b][v] or home(v) for v in range(up, t + 1)): return "base res"
    if M.AL[b][t] and M.P[b][t] and home(t): return "home"
    for u in range(t, max(t - 45, 0) - 1, -S_):
        if M.AL[b][u] and M.P[b][u] and not home(u):
            mt = M.main_team(foe, u) or ()
            if b in mt and len(mt) >= 3: return "main"
    return "other"


COMES_TO_COLLAPSE = ("main", "other")      # the kinds of `comes_as` that follow R-441's numbers; the others join


SPLIT_ACTS = ("way", "range", "trading", "coming", "flag", "fight")


def split_acts(M, foe, times, Ss, mates, who, waits):
    """What each of these players of `foe` does about a split, reading by reading (round 11, item 2; Fable Analysis' batch reads 17 section 4 and 18 section 7):
    {player: {act: {second: True, or the kind for "flag"}}}. `Ss[i]` = the players on the split at `times[i]`, `mates` the rest of the attacking team.
      way      he stands in the split's way (R-512, `in_the_way`), as it is counted: not while he stands among three or more of the attackers' others, nor where
               the R-519 sorting gave him to the main fight, nor up from the base res before he counts (`waits`, as the plays read it: `res_waits`)
      range    he is within casting range of a living split player (R-1110: CAST_R, by `_reach`)
      trading  he hits or casts on a split player, or one of them on him, in the reading's two seconds
      coming   turned for it and still coming (R-508, the measure of the full collapse's turn): TURN_CLOSE nearer over 4 s to where the split stood 4 s before,
               not yet within casting range of it, not among three or more of the attackers' others, his team not driven home by them
      flag     home for his flag (R-577, R-1202; `_flagger`): "going back", "at the spawn", or "carrying" it on his own ground; and, told apart because he
               is not home for it, "part-run" (R-535: he is home for the split), "held at home" (R-576) and "running it" (off his own ground with it).
               The player who takes the flag out, where the record names another runner, is the set-off's (round 11, item 1) and is not read here
      fight    he is in a group of the engine's fights with a split player (`fights`), beside the acts: what batch read 15's count asked"""
    tm = 3 - foe
    out = {b: {k: {} for k in SPLIT_ACTS} for b in who}
    for u, s_ in zip(times, Ss):
        S = [a for a in s_ if M.AL[a][u] and M.P[a][u]]
        was = [M.P[a][u - 4] for a in S if u >= 4 and M.AL[a][u - 4] and M.P[a][u - 4]]
        driven = bool(S) and bool(M._over(tm, u)[1])
        groups = [f["ids"][1] | f["ids"][2] for f in M.fights(u)] if S else []
        acts = [xy for v in (u, u + 1) for xy in M.acts.get(v, ())] if s_ else []
        for b in who:
            if not (M.AL[b][u] and M.P[b][u]): continue
            o, at_main = out[b], M.with_rest(b, mates, u)
            if not at_main and u not in waits.get(b, ()) and M.fight_side(b, u) != "main" and in_the_way(M, foe, b, u, S, mates): o["way"][u] = True
            near = any(M._reach(M.P[b][u], M.P[a][u]) < CAST_R for a in S)
            if near: o["range"][u] = True
            if any((x == b and y in s_) or (y == b and x in s_) for x, y in acts): o["trading"][u] = True
            if was and not near and not at_main and not driven and M.AL[b][u - 4] and M.P[b][u - 4] and min(d(M.P[b][u - 4], q) for q in was) - min(d(M.P[b][u], q) for q in was) >= TURN_CLOSE: o["coming"][u] = True
            f = flag_act(M, foe, b, u)
            if f: o["flag"][u] = f
            if any(b in g and any(a in g for a in S) for g in groups): o["fight"][u] = True
    return out


def group_acts(M, foe, times, Ss, mates, who):
    """`split_acts` about a group no split play counts (the two-groups record). Who of `foe` is up from the base res and not in the defence yet is read as the
    plays read it (`split_plays`): first as if he stood with nobody, then beside those who defend, each pass only shortening a wait."""
    waits = {b: res_waits(M, foe, b, times, Ss) for b in who}
    while True:
        A = split_acts(M, foe, times, Ss, mates, who, waits)
        Cs = [[c for c in who if u not in waits[c] and any(u in A[c][k] for k in ("way", "trading"))] for u in times]
        now_ = {b: res_waits(M, foe, b, times, Ss, Cs) for b in who if waits[b]}
        moved = [b for b in now_ if now_[b] < waits[b]]
        if not moved: return A
        for b in moved: waits[b] = now_[b]


def meets(M, b, a, u):
    """A defender is on a split player (both living) at second u: within reach of him, or further off with one of them hitting or casting on the other. The one
    reading of it, asked by `split_plays` (`defends`) and `stretch_defence`."""
    dist = d(M.P[b][u], M.P[a][u])
    return dist < FIGHT_LINK or (dist < FIGHT_ACT and ((a, b) if a < b else (b, a)) in M._acting(u, aid=False))


def add_turn(M, z, a1_, tgt):
    """The turn of an add, read by place (R-508's measure, TURN_CLOSE over 4 s): his distance to the split's players as they stood at his arrival, read back from
    it over the 45 s before (as a collapser's coming from the main fight is, R-429) until he is read going the other way (TURN_CLOSE further over 4 s: he
    had not yet set out for it); the turn is the last second in that stretch at which he stood about as far from it as he ever did (within TURN_CLOSE of the
    farthest), the second he set out and did not go back. None where he has no position."""
    S_ = SPLIT_STEP
    u1 = min(int(a1_), M.T) - min(int(a1_), M.T) % S_
    pts = [M.P[a][u1] for a in tgt if M.AL[a][u1] and M.P[a][u1]]
    up_ = lambda u: bool(M.AL[z][u]) and bool(M.P[z][u])
    if not pts or not up_(u1): return None
    dist = lambda u: min(d(M.P[z][u], q) for q in pts)
    run, u = [u1], u1
    while u - S_ >= max(u1 - 45, 0) and up_(u - S_):
        v = u - S_
        if v + 4 <= u1 and up_(v + 4) and dist(v + 4) - dist(v) >= TURN_CLOSE: break      # from v he walked away from it: not yet set out
        run.append(v); u = v
    far = max(dist(v) for v in run)
    return max(v for v in run if dist(v) >= far - TURN_CLOSE)


def left_team(M, z, a1_, tgt, t, with_):
    """The second one player turned for a split (round 12, S2; his set 7 mark on OG v cope: cope's Mes/A turned at about 1:33, not at 1:04, when his whole team gave
    ground toward its base). `t` is when he began to come nearer to it (`add_turn`); he has turned when he leaves his team for it, not when he first shifts that way
    among them (R-1199, as a runner's set-off is read in `Moments.run_starts`): he has not left while a team mate within an aggro bubble of him (FIGHT_CLOSE) is still
    within it 4 s on. The turn is the last such second, no later than his coming, and no further from where he last was so held than an aggro bubble's ground: a
    team that falls back to him afterwards, or a team mate he walks past, does not undo a leaving (R-960). `with_`: those on the split, or on its defence, once he has come: they go with
    him or wait for him there, and are not the team he leaves. How he comes (`comes_as`) is read from `t`. A team's turn is R-508's and is not read here."""
    if t is None: return None
    S_ = SPLIT_STEP
    u1 = min(int(a1_), M.T) - min(int(a1_), M.T) % S_
    seen = lambda b, v: bool(M.AL[b][v]) and bool(M.P[b][v])
    pts = [M.P[a][u1] for a in tgt if seen(a, u1)]
    dist = lambda b, v: min(d(M.P[b][v], q) for q in pts)
    by = lambda b, v: seen(b, v) and d(M.P[z][v], M.P[b][v]) <= FIGHT_CLOSE
    mates = [b for b in M.st.players[M.m.team(z)] if b != z and b not in with_]
    u, ref = int(t), dist(z, int(t))
    for v in range(int(t), u1 - 3, S_):
        if seen(z, v) and seen(z, v + 4) and dist(z, v) > ref - FIGHT_CLOSE and any(by(b, v) and by(b, v + 4) for b in mates): u, ref = v, dist(z, v)
    return u


def set_out(M, b, at, tgt, with_, runs):
    """When a comer to a split fight left what he was doing, and what that was (round 12, job M2; batch read 28 sections 2 and 4). One reading for both teams: `b` joins the
    split or its defence at `at`, `tgt` = the split's players as he comes to it, `with_` = those on his side of it once he has come. A stored fact (`split_defenders`,
    "set_out"); no play reads it. The look back is asked first and where he stands last, so that a player who left a fight and has since crossed his own door is not
    "home" (Dz v Team 6:16, Dz's four; meow v One 9:36, meow's Hammer, who left One's pit at about 8:34 and went round by his own side).
      the second   the second he left his team for it (`left_team`). Where nothing held him then he was already on his way, and it is the last second before at which he was
                   doing something: beside a team mate who does not come (within an aggro bubble of him and still so 4 s on, R-1199), in his main team, in a fight the split
                   is not in, on a flag errand, running the flag out (he is free at his cap: meow v One 11:14, meow's Hammer), or staying put (JOIN_S within an aggro bubble of one place: a stay counts from there, R-350). One who has only come up from
                   a res since is dated from when he came up. He was not on his way while his walk to the split grew longer again: the second is then the last at which
                   he had about as far to walk as he ever had since (`add_turn`'s rule, TURN_CLOSE, by the hall's walk: push v True 23:28, push's Mesmer and 8 Monk go on
                   to True's front door and turn there at 22:50)
    Returns {"t": the second, "from": what he left, "flag": his next pickup at his own spawn if he takes it from his own ground within PUSHFLAG_AHEAD_S of `at`, else
    None}. "flag" is what he does afterwards, kept apart from what he left: a player can leave the fight for the split and pick the flag up later. "from":
      flag       home for his flag (R-1202): carrying it on his own ground, or on a flag run whose set-off had begun when he came (`Moments.run_starts`)
      base res   up from the base res and not off his own ground since
      main       his main team, off his own ground, at that second or in the 45 s before it (the time `comes_as` reads; his own footmen with his team falling back
                 beside him are still that fight: OG v cope 1:32, cope's Mes/A), and not from before a flag he has had in hand since (hold v Men 1:28, Men's
                 Hammer: he left his main team for the flag at 0:34, and leaves his own ground's work for the split)
      fight      another fight off his own ground, in the same time
      home       his own ground, and no other fight in that time, or he had been staying put there
      other      none of these
    None where he has no position."""
    near = add_turn(M, b, at, tgt)
    if near is None: return None
    S_, tm = SPLIT_STEP, M.m.team(b)
    own, at = M.st.side.get(tm), min(max(int(at), 0), M.T) // S_ * S_
    t = int(left_team(M, b, at, tgt, near, with_))
    up = lambda a, u: 0 <= u <= M.T and bool(M.AL[a][u]) and bool(M.P[a][u])
    home = lambda u: M.place_at(b, u)[1] == own and M.place_at(b, u)[0] in HOMEG
    mates = [a for a in M.st.players[tm] if a != b and a not in with_]
    def in_main(u):
        mt = M.main_team(tm, u) or ()
        return b in mt and len(mt) >= 3
    in_fight = lambda u: any(b in L and not any(a in L for a in tgt) for g in M.fights(u) if g["n"][1] and g["n"][2] for L in (g["ids"][1] | g["ids"][2],))
    beside = lambda u: any(all(up(b, v) and up(a, v) and d(M.P[b][v], M.P[a][v]) <= FIGHT_CLOSE for v in (u, u + 4)) for a in mates)
    put = lambda u: all(up(b, v) and d(M.P[b][v], M.P[b][u]) <= FIGHT_CLOSE for v in range(u - JOIN_S, u + 1, S_))
    errand = lambda u: flag_act(M, tm, b, u) == "carrying" or any(r["a"] == b and r["set_off"] is not None and r["set_off"] <= u <= r["pickup"] for r in runs)
    ahead = takes_flag(M, tm, b, at)
    out = lambda u, kind: {"t": int(u), "from": kind, "flag": ahead if ahead is not None and ahead - at <= PUSHFLAG_AHEAD_S else None}
    if any(errand(u) for u in range(t, at + 1, S_)): return out(t, "flag")
    busy = lambda u: beside(u) or in_main(u) or in_fight(u) or M.carrying(b, u)
    held = busy(t)
    stayed, t1 = not held and put(t), t
    while not (held or stayed):                           # nothing held him: back to the last thing he was doing
        u = t - S_
        if not up(b, u): break
        if errand(u): return out(u, "flag")
        t, held = u, busy(u)
        stayed = not held and put(u)
    if t < t1 and M.hall is not None:
        ways_ = [M.hall.to(M.P[a][at]) for a in tgt if up(a, at)]
        walk = {u: min((w.get(M.hall.snap(M.P[b][u]), 1e9) for w in ways_), default=1e9) for u in range(t, t1 + 1, S_)}
        walk = {u: x for u, x in walk.items() if x < 1e9}
        if walk:
            t2 = max(u for u, x in walk.items() if x >= max(walk.values()) - TURN_CLOSE)
            if t not in walk or walk[t] < max(walk.values()) - TURN_CLOSE: t = t2
    rose = base_res_up(M, b, t)
    if rose is not None and all(not M.P[b][v] or home(v) for v in range(rose, t + 1)): return out(t, "base res")
    if stayed: return out(t, "home" if home(t) else "other")
    back = list(range(t, max(t - 45, 0) - 1, -S_))
    back = back[:next((i for i, u in enumerate(back) if u < t and (M.carrying(b, u) or errand(u))), len(back))]
    for kind, test in (("main", in_main), ("fight", in_fight)):
        if any(up(b, u) and not home(u) and test(u) for u in back): return out(t, kind)
    return out(t, "home" if home(t) else "other")


def stretch_defence(M, foe, times, Ss, t0, t1, runs):
    """Who defends a part of the team told as a split from the two-groups record (`Moments.two_group_plays`), second by second (R-439: "who is there at that
    moment, not everyone the split ever had"). `Ss[i]` = its players at `times[i]`, over the life of their groups, so that a defender's stay is read whole; told
    are the seconds t0 to t1. The readings are the told splits' own (`split_plays`' `defends`): on a split player (`meets`) or in the split's way (`in_the_way`),
    not up from the base res before he counts (`res_waits`), a stay of JOIN_S or a death in it (`Moments.visits`). Two things differ, both because the rest
    of the team stands in a group of its own (R-1093):
      one fight    a player on both halves is counted with the one he is at (R-488, R-519): the half he trades with more players of, else the nearer. The
                   other half is the rest of the team standing two or more together, as `in_the_way` reads it;
      engaged      a stay in which he is on no split player at any second is not its defence: near it and not turned to it is in reach, not its answer (R-1093).
    Returns {"stretches": [[from, to, the split's players then, [its defenders]]], a change told when it lasts JOIN_S (R-488), "came": [{"at", "who", "turned", "as",
    "call"}]}: each who comes after the first, how (`comes_as`), and as what, by R-441's count of the whole defence (those who join never bear the name, R-1202).
    Agent numbers throughout."""
    st, tm = M.st, 3 - foe
    up = lambda a, u: bool(M.AL[a][u]) and bool(M.P[a][u])
    live = [[a for a in s if up(a, u)] for u, s in zip(times, Ss)]
    mates = [[a for a in st.players[tm] if a not in s] for s in Ss]
    front = [[a for a in L if up(a, u) and any(c != a and up(c, u) and d(M.P[a][u], M.P[c][u]) < FIGHT_LINK for c in L)] for u, L in zip(times, mates)]
    def met(b, i):
        u = times[i]
        if not up(b, u) or not any(meets(M, b, a, u) for a in live[i]): return False
        if not any(meets(M, b, a, u) for a in front[i]): return True
        act, near = M._acting(u, aid=False), lambda L: min(d(M.P[b][u], M.P[a][u]) for a in L)
        mine, theirs = (sum(1 for a in L if ((a, b) if a < b else (b, a)) in act) for L in (live[i], front[i]))
        return mine > theirs if mine != theirs else near(live[i]) <= near(front[i])
    deaths = [td for a in {a for s in Ss for a in s} for td in st.death_times.get(a, [])]
    on = {b: [met(b, i) for i in range(len(times))] for b in st.players[foe]}
    way = {b: [up(b, u) and in_the_way(M, foe, b, u, live[i], mates[i]) for i, u in enumerate(times)] for b in st.players[foe]}
    def stay(b, wait):
        reach = [(on[b][i] or way[b][i]) and u not in wait for i, u in enumerate(times)]
        keep, i = M.visits(times, reach, reach, list(st.death_times.get(b, [])) + deaths, to_end=times[-1] >= M.T - SPLIT_STEP - 1), 0
        while i < len(keep):
            j = i
            while keep[i] and j + 1 < len(keep) and keep[j + 1]: j += 1
            if keep[i] and not any(on[b][i:j + 1]): keep[i:j + 1] = [False] * (j + 1 - i)
            i = j + 1
        return keep
    waits = {b: res_waits(M, foe, b, times, Ss) for b in st.players[foe]}
    D = {b: stay(b, waits[b]) for b in st.players[foe]}
    while True:                                           # as in `split_plays`: one up from the base res counts from when he stands with those counted, and others may then stand with him
        now_ = {b: res_waits(M, foe, b, times, Ss, [[c for c in D if D[c][i]] for i in range(len(times))]) for b in waits if waits[b]}
        moved = [b for b in now_ if now_[b] < waits[b]]
        if not moved: break
        for b in moved: waits[b] = now_[b]; D[b] = stay(b, waits[b])
    idx = [i for i, u in enumerate(times) if t0 <= u <= t1]
    out, came, prev = [], [], None
    for who, a_, b_ in _runs([frozenset(b for b in D if D[b][i]) for i in idx], [times[i] for i in idx], JOIN_S, keep_last=times[idx[-1]] >= M.T - SPLIT_STEP - 1):
        here = [i for i in idx if a_ <= times[i] <= b_]
        k = collections.Counter(len(live[i]) for i in here if live[i]).most_common(1)
        k = k[0][0] if k else 0
        if prev is not None:
            tgt = next((live[i] for i in here if live[i]), [])
            near_ = {b: add_turn(M, b, a_, tgt) for b in st.players[foe] if b in who and b not in prev}
            as_ = {b: comes_as(M, foe, b, a_, t_, runs) for b, t_ in near_.items()}
            new = {b: left_team(M, b, a_, tgt, t_, who) for b, t_ in near_.items()}
            came += [{"at": int(a_), "who": b, "turned": None if new[b] is None else int(new[b]), "as": as_[b], "call": "collapse" if as_[b] in COMES_TO_COLLAPSE and len(who) >= k + 1 else "join"} for b in new]
        out.append([int(a_), int(b_), k, [b for b in st.players[foe] if b in who]]); prev = who
    return {"stretches": out, "came": came}


def act_stretches(acts, times):
    """One player's acts (`split_acts`) as stretches [act, from, to] over `times`, a flag act by its kind."""
    L = []
    for k in SPLIT_ACTS:
        run = None
        for u in times:
            v = acts[k].get(u)
            v = v if isinstance(v, str) else k if v else None
            if run and v == run[0] and run[2] == u - SPLIT_STEP: run[2] = int(u)
            elif v: run = [v, int(u), int(u)]; L.append(run)
            else: run = None
    return L


FLAG_HOME = ("going back", "at the spawn", "carrying")      # the kinds of "flag" in which he is home for his flag


def split_defenders(M):
    """The defenders' record (round 11, item 2, first half; R-512, R-1110, R-508, R-577, R-1202): for every told split fight and every entry of its numbers along
    the way, each defender counted in it with the first second of each of his acts (`split_acts`). A record beside the plays: read by nothing, no number and
    no name of a play is told from it. Read after the plays, from the fights as `split_plays` told them (`M._split_fights`, its last run).

    One row a told fight: the split's team, its id (the plays' `split.id`), from, to, the name, the call, who a collapse names (`collapsed_from_main`), and `as`,
    how each of those who could have been named came (`comes_as`); `changes`, each change of its defence with who came, when he turned, the second he counts from (`counted`), as what and how it is told (collapse or join); `entries`, each part's from and to, the split's
    players, whether the plays tell its numbers (`told`: False for a part whose numbers equal the one before, or after the split's players have all left),
    and `defenders`: who, `new` (not counted in the same split's entry before), `now` (his acts at the entry's first second), `first` (the first second of each act inside
    the entry, None where never), `flag` (the kind at that second of the flag act), `takes_flag` (his next pickup of a flag at his own spawn, where he is alive
    and on his own ground from the entry's first second to it: the entries the set-off's legs are to be read for). `stretches`: every defender's acts over
    the split's whole life, [act, from, to] (flag acts by their kind). `ways` (round 11, item 3, build 3): the way each player the row or the change names as
    collapsing took from his turn to the split (`ways.collapse_way`), each his own; a full collapse's are all it names; and the way of each player told as joining
    (`joins` True: Men v hold 5:18 and 6:11, his two collapses by name, are joins by R-441). `set_out`: each player of either team new to the split or its
    defence at an entry (a split's first players are not comers), when he left what he was doing and what that was (`set_out`). `door_matters`:
    False on Isle of the Dead alone (R-1198)."""
    import ways
    m, st, T, S_, rows = M.m, M.st, M.T, SPLIT_STEP, []
    def counted(F, b, a1):                                                 # the first second of the stay in which he is counted at the change, or of his next one
        ts, on = F["times"], [b in dn for dn in F["Ds"]]
        i = next((i for i, u in enumerate(ts) if u >= a1 and on[i]), None)
        while i and on[i - 1]: i -= 1
        return None if i is None else int(ts[i])
    runs_, was_out = M.run_starts(), {}                                    # was_out: the split's players as its last told entry had them, for who joins it
    role, before = m.roles, {}                                             # before: who the same split's fight told last counted (a full collapse is told beside it, so it is passed over)
    for F in getattr(M, "_split_fights", None) or []:
        tm, foe, times, Ss, mates = F["tm"], 3 - F["tm"], F["times"], F["Ss"], F["mates"]
        if F["parts"] is not None:
            parts, memb, ch, stop = F["parts"]
            E = [(a_, b_, *memb[i]) for i, (_, a_, b_) in enumerate(parts)]
        else: ch, stop, E = [], None, [(F["p0"], F["p1"], F["S"], F["D"])]
        who = sorted({b for e in E for b in e[3]})
        A = split_acts(M, foe, times, Ss, mates, who, F["waits"])
        ents, prev, num = [], before.get((tm, F["t_in"]), set()), None
        outs, onD = [], set(prev)
        onS = was_out.get((tm, F["t_in"])) or set(next((s_ for s_ in Ss if s_), ()))
        for i, (a_, b_, Sp, Dp) in enumerate(E):
            tgt = onS if i else next((s_ for u, s_ in zip(times, Ss) if a_ <= u <= b_ and s_), Sp)      # as the plays read each turn: the split before the change, or as the row opens
            for b, sd, L in [(b, "split", Sp) for b in Sp if b not in onS] + [(b, "defence", Dp) for b in Dp if b not in onD]:
                o = set_out(M, b, a_, [a for a in tgt if a != b] or [a for a in Sp if a != b], L, runs_)
                outs.append(dict({"who": role[b], "side": sd, "at": int(a_)}, **(o or {"t": None, "from": None, "flag": None})))
            onS, onD = set(Sp), set(Dp)
        if F["call"] != "full collapse": was_out[(tm, F["t_in"])] = onS
        for i, (a_, b_, Sp, Dp) in enumerate(E):
            us, D = [u for u in times if a_ <= u <= b_], []
            for b in Dp:
                first = {k: next((u for u in us if u in A[b][k]), None) for k in SPLIT_ACTS}
                first["flag"] = next((u for u in us if A[b]["flag"].get(u) in FLAG_HOME), None)
                D.append({"who": role[b], "new": b not in prev, "now": [k for k in SPLIT_ACTS if us and us[0] in A[b][k] and (k != "flag" or A[b][k][us[0]] in FLAG_HOME)],
                          "first": first, "flag": A[b]["flag"].get(first["flag"]) if first["flag"] is not None else None, "takes_flag": takes_flag(M, foe, b, a_)})
            told = num != (len(Sp), len(Dp)) and (stop is None or i <= stop)
            ents.append({"from": int(a_), "to": int(b_), "split": [role[a] for a in Sp], "told": told, "defenders": D})
            prev, num = set(Dp), (len(Sp), len(Dp))
        if F["call"] != "full collapse": before[(tm, F["t_in"])] = prev
        chg, on = [], {u: s_ for u, s_ in zip(times, Ss)}
        way = lambda b, at, t0, t9, joins: dict(ways.collapse_way(M, b, at, t0, t9, on, mates), who=role[b], joins=joins)
        def stay(b, q):                                                    # the end of his stay on the defence as the plays tell it, from part q on
            while q + 1 < len(parts) and b in memb[q + 1][1]: q += 1
            return int(parts[q][2])
        for c in ch:
            cd = [b for b in c["came_d"] if not any(f0 <= c["a1"] <= f9 and b in nm for f0, f9, nm in F["fc_names"])]
            if cd: chg.append({"at": int(c["a1"]), "came": [role[b] for b in cd], "turned": [None if c["pt"].get(b) is None else int(c["pt"][b]) for b in cd], "judged": [c["k_judge"], c["n_judge"]],
                               "as": [c["as"][b] for b in cd], "counted": [counted(F, b, c["a1"]) for b in cd], "call": "collapse" if c["collapse"] else "join",
                               "ways": [way(b, int(c["a1"]), c["pt"].get(b), stay(b, c["q"]), not (c["collapse"] and c["as"][b] in COMES_TO_COLLAPSE)) for b in cd]})
        stretch = {role[b]: act_stretches(A[b], times) for b in who}
        rows.append({"tm": tm, "split": F["id"], "from": F["p0"], "to": F["p1"], "name": F["name"], "call": F["call"], "collapsed_from_main": [role[b] for b in F["came"]], "as": {role[b]: v for b, v in F["as"].items()},
                     "ways": [way(b, F["p0"], t_, F["p1"], F["call"] != "full collapse" and b not in F["came"]) for b, t_ in F["turns"].items()], "door_matters": M.hall is None or str(M.hall.id) not in ways.DOORS_DO_NOT_MATTER, "changes": chg, "set_out": outs, "entries": ents, "stretches": stretch})
    return rows


CHASE_ACTS = ("range", "trading", "coming")      # the acts of `split_acts` by which a defender is after a split that is leaving (standing in its way is not)


def split_left(M, added=None):
    """When a split left (round 11, batch read 21 section 4; R-1193, R-1092): one row a told split, from the fights as `split_plays` told them, read on past the
    told end until each of its players is gone. A stored record: no play reads it (R-496).
    `added`: the splits told from the two-groups record, in the same form as `M._split_fights` (`addedsplits.record`, round 12): their rows alone are returned,
    a told split, one already running included, or another added one being the next split of a player who goes on to it. With none given the told splits' rows are as before.

    A player is gone when he is home, back with the rest of his team (`joined`, as the plays end a split), dead, or on his team's next told split. Each player:
      off       his last second on the enemy's ground, where he went off it alive
      out       the second he starts his last walk out: the first reading of the last run of readings at each of which his walk to his way out is TURN_CLOSE
                shorter than 4 s before (R-508's measure turned round, one missed reading inside no break as there), the run ending as he goes off their ground,
                is with his team or dies. `by` "walk", or "off" where no such run ends there and he is off their ground all the same: the second he went off it.
                His way out is where he went off their ground alive; where he never did it is the walk home or to where he came in, and he must be
                getting further from their Lord too (a split on its way in from one door can be nearing home by the other)
      out_first the start of the first of his walks out that are less than JOIN_S apart and end in that last one (R-350: a shorter break does not count); `out`
                where he made no other
      gone, end the second, and "home", "walked back to its team", "its team came to it" (he was not walking out when they met), "caught" (killed on his
                way out), "killed where it stood", "on the next split", "game over"
      gave      the runs of the same measure that ended with him still there: [from, to], giving ground and no leaving (hdm v hook 6:24)
    The split's: `out`, the last living player's (None where the last of it never started out); `off`, the last of them off; `gone`; `end`, where the last of
    those who got away went, "caught" where none did; `caught`, who; `gave`, the stretches in which every living player of it gives ground and it stays.
    `out_first`, the last living player's (None where `out` is); `out_any`, the first second any of its players starts out and does not come back from.
    `stood`: [from, to, places], each run of two readings or more after `out` and before `gone` in which no living player of it walks: to his way out while he is on
    their ground, toward home once off it (the same measure, one missed reading no break), with the places they stand in. A reading at which the walk of one of
    them cannot be measured is in no run. Nothing is cut for it: the chase runs to `gone` (R-1092).
    `turns`: [player, second], every enemy's every turn for it (`split_acts`' "coming"; one home for his flag and never counted in its defence has not turned):
    his first, and each later one after JOIN_S or more away from it, neither in its way, in range, trading nor coming (R-350, R-488; the readings between, as a
    stay out of the count is measured in `split_plays`);
    `turn_first`; `turn_last`, the last of them by `out`; `at_crossing`, that turn was under way as it crossed, so the clock starts there; `s`, seconds from
    `turn_last` to `out`, None where nobody turned or it never left; `s_first` and `s_any` the same to `out_first` and `out_any`, each from the last turn by then.
    `after`: who of the enemy is after it from `out` to `gone` (CHASE_ACTS), each with his first and last second, `s` his seconds at it, `off_s` those after the
    last of it was off their ground, `stood_s` those inside a run of `stood`, and `main_s` those left out of it as a main fight that follows on: he stands with three or more of his own team who are
    not after it, or with three or more of the split's, or trades in the main fight (`fight_side`)."""
    st, T, S_, role, rows, by = M.st, M.T, SPLIT_STEP, M.m.roles, [], {}
    for F in (getattr(M, "_split_fights", None) or []) + (added or []): by.setdefault((F["tm"], F["id"]), F)
    up = lambda a, u: 0 <= u <= T and bool(M.AL[a][u]) and bool(M.P[a][u])
    for (tm, id_), F in by.items():
        if added is not None and not any(F is G for G in added): continue
        foe, own, times, mates = 3 - tm, st.side.get(tm), F["times"], F["mates"]
        on = {u: list(s_) for u, s_ in zip(times, F["Ss"])}
        ids = sorted({a for s_ in on.values() for a in s_})
        later = [G for k, G in by.items() if k[0] == tm and G is not F and (added is not None or G["times"][0] > times[0])]      # from an added split he may go on to a told one that was already running
        ground = lambda a, u: M._deep(a, u) is not None or M.held_out(tm, a, u)
        home = lambda a, u: M.place_at(a, u)[1] == own and M.place_at(a, u)[0] in HOMEG
        team, pit_f = st.players[tm], M.hall.to(M.hall.lord[st.side.get(foe)])
        span = {a: (next(u for u in times if a in on[u]), max(u for u in times if a in on[u])) for a in ids}
        fate, u = {}, min(l for _, l in span.values())                     # all of them second by second together, as the plays follow them: the rest of his team is those never on it and those gone from it
        while u <= T and len(fate) < len(ids):
            rest = mates + [b for b in fate if fate[b][1] in ("team", "home", "dead")]
            for a in [a for a in ids if a not in fate and span[a][1] <= u]:
                td = min((td for td in st.death_times.get(a, []) if span[a][1] - S_ < td <= u), default=None)
                if td is not None or not M.AL[a][u]: fate[a] = (int(u if td is None else td), "dead", None); continue
                if u == span[a][1] or not M.P[a][u]: continue
                G = next((G for G in later if any(w == u and a in s_ for w, s_ in zip(G["times"], G["Ss"]))), None)
                if G is not None: fate[a] = (u, "on the next split", G["id"])
                elif M.with_rest(a, rest, u) or (M.with_rest(a, rest, u, need=2) and M.with_rest(a, [b for b in team if b != a], u, need=MAIN_BIG - 1)): fate[a] = (u, "team", None)
                elif home(a, u): fate[a] = (u, "home", None)
            u += S_
        P_, going = {}, {}                                                  # going[a][u]: he walks out, or home once off their ground; no entry where that cannot be measured
        for a in ids:
            (first, last), (gone, end, nxt) = span[a], fate.get(a, (T, "game over", None))
            stop = min(gone, T)
            there = [u for u in range(first, stop + 1, S_) if up(a, u) and ground(a, u)]
            off = there[-1] if there and there[-1] < stop - S_ and end != "on the next split" else there[-1] if there and end == "home" else None
            came = next((u for u in range(first, -1, -1) if up(a, u) and not ground(a, u - u % S_)), first)
            ways_ = [M.hall.to(p) for p in (M.P[a][off] if off is not None else M.hall.lord[own], M.P[a][came])]
            dist = lambda f, u: f.get(M.hall.snap(M.P[a][u])) if up(a, u) else None
            def nearer(f, u, by_):
                x0, x1 = (dist(f, v) if v >= 0 else None for v in (u - 4, u))
                return x0 is not None and x1 is not None and x0 - x1 >= by_
            def walks(u, back):                                           # at reading u he is walking out (`back`: no place he went off is known for this walk)
                if not back: return nearer(ways_[0], u, TURN_CLOSE)
                y0, y1 = (dist(pit_f, v) if v >= 0 else None for v in (u - 4, u))
                return y0 is not None and y1 is not None and y1 > y0 and any(nearer(f, u, TURN_CLOSE) for f in ways_)
            def runs_of(back):
                L = []
                for u in range(first, last_u + 1, S_):
                    if not walks(u, back): continue
                    if L and u - L[-1][1] <= 2 * S_: L[-1][1] = u
                    else: L.append([u, u])
                return L
            last_u = off if off is not None else stop - 1 if end == "dead" else stop
            L = runs_of(off is None)
            walk = L[-1] if L and last_u - L[-1][1] <= 2 * S_ and end not in ("game over", "on the next split") else None
            runs = [g for g in runs_of(True) if walk is None or g[1] < walk[0]]
            out, how = (walk[0], "walk") if walk else (off, "off") if off is not None else (None, None)
            o1 = out
            for g in reversed(L[:-1] if walk else []):
                if o1 - g[1] - S_ >= JOIN_S: break
                o1 = g[0]
            going[a] = {}
            for u in range(first, stop + 1, S_):
                f = ways_[0] if off is not None and u <= off else M.hall.to(M.hall.lord[own])
                if u >= 4 and dist(f, u) is not None and dist(f, u - 4) is not None: going[a][u] = walks(u, True) if off is None else nearer(f, u, TURN_CLOSE)
            end = {"dead": "caught" if out is not None else "killed where it stood", "team": "walked back to its team" if out is not None else "its team came to it"}.get(end, end)
            P_[a] = {"who": role[a], "first": int(first), "last": int(last), "out": out, "out_first": o1, "by": how, "off": off, "gone": int(gone), "end": end, "next": nxt, "gave": runs}
        gone = max(p["gone"] for p in P_.values())
        W, stood = [p for p in P_.values() if p["out"] is not None], [p["gone"] for p in P_.values() if p["out"] is None]
        out = max(p["out"] for p in W) if W and max(p["gone"] for p in W) > max(stood, default=-1) else None
        tail = [p for p in P_.values() if out is not None and p["gone"] > out]
        away = [p for p in tail if p["end"] not in ("caught", "killed where it stood")]
        end = max(P_.values(), key=lambda p: p["gone"])["end"] if out is None else max(away, key=lambda p: p["gone"])["end"] if away else "caught"
        off = max((p["off"] for p in tail if p["off"] is not None), default=None)
        us = list(range(times[0], min(gone, T) + 1, S_))
        Sx = [sorted(set(on.get(u, ())) | {a for a in ids if P_[a]["last"] < u <= P_[a]["gone"]}) for u in us]
        s0 = next((s_ for s_ in Sx if s_), [])
        for i in range(len(Sx)):                                          # from the crossing: the players it is first read with
            if Sx[i]: break
            Sx[i] = s0
        A = group_acts(M, foe, us, Sx, mates, list(st.players[foe]))
        counted = {b for dn in F["Ds"] for b in dn}
        turns = []
        for b in A:
            seen = None                                                   # the last second he was at it
            for u in us:
                if u in A[b]["coming"] and (b in counted or A[b]["flag"].get(u) not in FLAG_HOME):
                    if seen is None or u - seen - S_ >= JOIN_S: turns.append((u, role[b]))
                    seen = u
                elif seen is not None and any(u in A[b][k] for k in ("way",) + CHASE_ACTS): seen = u
        turns.sort()
        turn_by = lambda o: max((u for u, _ in turns if o is not None and u <= o), default=None)
        since = lambda o: None if turn_by(o) is None else int(o - turn_by(o))
        tl_, out_first, out_any = turn_by(out), max(p["out_first"] for p in W) if out is not None else None, min((p["out"] for p in W), default=None)
        stood_runs, readings = [], []                                     # every reading from `out` to `gone`: True somebody walks, False nobody does, None not to be said
        for u in (u for u in us if out is not None and out <= u < gone):
            live = [a for a in ids if P_[a]["first"] <= u < P_[a]["gone"] and M.AL[a][u]]
            g = [going[a].get(u) for a in live]
            readings.append([u, True if any(g) else None if not g or None in g else False, live])
        for i, (u, g, live) in enumerate(readings):
            if g is not False: continue
            if 0 < i < len(readings) - 1 and readings[i - 1][1] and readings[i + 1][1]: continue      # one missed reading breaks no walk
            at_ = [M.place_at(a, u)[0] for a in live]
            if stood_runs and u - stood_runs[-1][1] == S_: stood_runs[-1][1] = u; stood_runs[-1][2].update(at_)
            else: stood_runs.append([u, u, set(at_)])
        stood_runs = [[int(x), int(y), sorted(w for w in at_ if w)] for x, y, at_ in stood_runs if y > x]
        gave, run = [], None
        for u, s_ in zip(us, Sx):
            if out is not None and u >= out: break
            live = [a for a in s_ if up(a, u)]
            if live and all(any(g0 <= u <= g1 for g0, g1 in P_[a]["gave"]) or (P_[a]["out"] is not None and u >= P_[a]["out"]) for a in live) and any(g0 <= u <= g1 for a in live for g0, g1 in P_[a]["gave"]):
                if run is None: run = [u, u]; gave.append(run)
                run[1] = u
            else: run = None
        after = []
        if out is not None:
            at = {u: {b for b in A if any(u in A[b][k] for k in CHASE_ACTS)} for u in us if u >= out}
            chase = {b: [] for b in A}; main_s = dict.fromkeys(A, 0)
            for u, bs in at.items():
                for b in bs:
                    if M.with_rest(b, [c for c in st.players[foe] if c not in bs], u) or M.with_rest(b, mates, u) or M.fight_side(b, u) == "main": main_s[b] += S_
                    else: chase[b].append(u)
            after = [{"who": role[b], "from": L[0] if L else None, "to": L[-1] if L else None, "s": len(L) * S_, "off_s": sum(S_ for u in L if off is not None and u > off), "stood_s": sum(S_ for u in L if any(x <= u <= y for x, y, _ in stood_runs)), "main_s": main_s[b]} for b, L in chase.items() if L or main_s[b]]
        rows.append({"tm": tm, "split": id_, "name": F["name"], "crossed": int(F["t_in"]), "told_end": int(times[-1]), "out": out, "out_first": out_first, "out_any": out_any, "off": off, "gone": int(gone), "end": end, "caught": [p["who"] for p in tail if p["end"] == "caught"],
                     "players": list(P_.values()), "gave": gave, "turns": [[w, int(u)] for u, w in turns], "turn_first": turns[0][0] if turns else None, "turn_last": tl_, "at_crossing": tl_ is not None and tl_ <= times[0],
                     "s": since(out), "s_first": since(out_first), "s_any": since(out_any), "stood": stood_runs, "after": sorted(after, key=lambda x: -x["s"])})
    return rows


def split_plays(M, K, runs=None):
    """(`runs`: the flag runs with their set-offs, for how each comer to a defence came, `comes_as`. It names a collapse or a join and never changes who is counted:
    the readings that enter here while `run_starts` is still being built ask only who is counted, pass none and have no comer sorted.)"""
    st, m, T, out, tl, S_ = M.st, M.m, M.T, [], M._tl(), SPLIT_STEP
    M._split_fights = []                                                 # each told fight as it stands, for the defenders' record (`split_defenders`); emptied at each run, so it holds the told one
    off_ = (getattr(M, "_pushers_off", None) or ()) if runs is not None else ()      # the players there for the flagger and not on the split (`pushers_off`); empty in that reading's own pass, and in those taken before the flags are read
    M._front_told, M._split_on = [], {}                                  # the stretches told by the front door, and who each record counts at which second (`pushers_off`)
    M._split_at = []                                                     # who each told phase counts, second by second (the self-check, R-488)
    role, hall = m.roles, M.hall
    A = [x for x in M.attempts() if x["kind"] == "split" and x.get("solo") != "other"]
    pushed = {id(x) for x in A if any(_push_not_split(M, x, p) for p in M.flag_pushes())}      # players who came for a flagger on his run and left when the flag had gone: the push on the flagger, told there (the record still ends the attempt before it)
    is_monk = lambda a: backline_monk(m, a)      # a backline monk, told by his bar (R-698); a smiter, whatever his slot, is damage (R-457; TFS v 옷옷옷옷 4:06)
    for x in A:
        if id(x) in pushed: continue
        tm, foe, an = x["tm"], 3 - x["tm"], x["answer"]
        own_d = st.side.get(foe)
        frm = {a: int(q["from"]) for a, q in zip(x["ids"], x["members"])}
        to = {a: int(q["to"]) for a, q in zip(x["ids"], x["members"])}
        spans_ = {a: _spans(q) for a, q in zip(x["ids"], x["members"])}
        # step 6a, item 1 (R-439): he is on it inside one of his own spells (widened by SPLIT_GAP_S), and past his last one for as long as the following below keeps him
        inspan = lambda a, u: u > to[a] or any(s_ - SPLIT_GAP_S <= u <= e_ + SPLIT_GAP_S for s_, e_ in spans_[a])
        on_ground = lambda a, u: M.AL[a][u] and (M._deep(a, u - u % S_) is not None or M.held_out(tm, a, u - u % S_))      # on the enemy's ground, or out of his own base while it is held in (R-506)
        held = lambda a, u: any(on_ground(a, v) for v in range(max(u - FIGHT_HOLD_S, 0), min(u + FIGHT_HOLD_S, T) + 1, S_))      # on the enemy's ground a few seconds either side
        # on the split: on the enemy's ground, or standing with a player of the split who is, or was a few seconds either side: its back line (a monk or a mesmer a
        # little behind the players he came with; his marks, RJT v RACK 3:10 and 8:00), and a split that steps back off the ground together for a moment. A player on
        # his own gets no such hold (Men v Apes 2:30: a Mesmer crossing the field alone is not on the split, and the Prot who follows him is not defending it).
        # The 12 s of R-350 below still decides who is a player more and who was brief support (RJT v RACK 5:30: "really a 3v3")
        deep = lambda a, u: bool(M.AL[a][u] and M.P[a][u]) and (on_ground(a, u) or any(b != a and M.AL[b][u] and held(b, u) and d(M.P[a][u], M.P[b][u]) < FIGHT_CLOSE for b in x["ids"]))
        # a chase is not a split: players following an enemy split out of their own base, who never reach a door (Denning, NwAy v hook 3:04: the split is hook's, chased out, and its Air Ele dies at 3:48)
        # (it sets off while that split is still out and takes no NPC: hdm v 옷옷옷옷 3:46 is a split of its own, after theirs had gone home, and takes an archer; review key s1-26)
        chased = next((y for y in A if y["tm"] == foe and y["t_in"] <= x["t_in"] <= y["t1"] + 4 and x["where"] == "field" and not x["npcs"]
                       and len(set(x["ids"]) & (set(y["answer"]["ids"]) | set(y["answer"].get("went_back_ids") or []))) * 2 >= len(x["ids"])), None)
        if chased is not None: continue
        # round 7, step 6b (the chase: a group which went out to answer a split and follows it home stays the answer until the group it chases is dead or
        # back with its team) is taken out (round 8, Fable Analysis 40, read 1, section 3): it told hold's Ritualist defending his base alone at hold v Dz 1:28
        # to 3:48 as a chase, against his card 1. The older chase line above still reads his example of R-1092 (Crew v hook 3:00 to 5:08)
        # follow its players for as long as they stay on the enemy's ground, past the record's own end (the label can change under them: a split that becomes the only players left, or is renamed a push)
        # ... but not once its main team has come to it: then it is a main team push, and the split is over (his marks on Men v Apes: "not a split" from 3:10 to 7:00 and from 8:28 to 11:16, where the record itself had ended "main team joined")
        # three or more of the rest of his team are with him; or two of them are, and with them he stands in a group of five or more of his team: the larger part of
        # the team is at the split, and it is the main team's push from there (R-487; his marks on HC v Team 13:20 to 14:06, "this is mainteam pushing backdoor": two more
        # of HC join the four at Team's back door). The engine's own main team label is not asked: where it is wrong a split would end with it (xxx v Men 2:36)
        mates = [b for b in st.players[tm] if b not in x["ids"]]
        # Who is on a split is who is there at that moment, not everyone it ever had (R-439), and so is who the rest of his team is when it comes to the split: a
        # player who went home from it is of the rest, though the record lists him (one still to come to it is not: he set out with it, a step behind). Men v
        # hold 9:18 to 11:46: one record of six of Men, the Hammer and the Ranger at hold's front door, the Ranger home at 9:54, and five by the back door from
        # 10:18; the rest of the team was read as the two who never were in it, so that no three of the rest could come to the split, and the Hammer was read on
        # a split of one against hold's whole team, in hold's pit beside Men's main team, until 11:46 (his mark: "warrior is just jointing the mainteam fight that
        # is now in pit"). xxx v NwAy 12:20: NwAy's Hammer comes to its five at xxx's front door and its main team holds xxx in its base from there (his mark on the
        # row, "correct identification"), where the five were read as a split for 80 s more
        team_ = [b for b in st.players[tm]]
        joined = lambda a, u, rest: M.with_rest(a, rest, u) or (M.with_rest(a, rest, u, need=2) and M.with_rest(a, [b for b in team_ if b != a], u, need=MAIN_BIG - 1))
        # Round 11, brief F (R-1134, R-1189; fault 1 of round 10's marks): the main team's name is a label and cuts no play. Round 10's item 3 ended a split the
        # second the name held its players and none of the rest of their team, with those players still in the enemy's base and nobody come to them (Crew v cope
        # 16:52, QenK v Fun 9:24, hdm v Men 10:06, push v True 22:36), and the numbers of "the main fight" were then told on the same players in the same place.
        # Taken out: a split ends when its players have left the enemy's ground, are dead, or are joined by the rest of their team (`joined`, R-560, R-1094)
        end, gap, stopped, why_end = dict(to), dict.fromkeys(x["ids"], 0), set(), {}      # each player followed past his own end in the record, all of them second by second together
        v = min(to.values())
        while v + S_ <= T and any(a not in stopped for a in x["ids"]):
            v += S_
            rest = [b for b in team_ if b not in frm or b in stopped or (_by_second() and v <= to[b] and not inspan(b, v))]      # those who never were on it and those who have left it; a player still to come to it is coming with it
            for a in [a for a in x["ids"] if a not in stopped and to[a] < v and end[a] == v - S_]:
                if gap[a] > SPLIT_GAP_S or joined(a, v, rest): stopped.add(a); why_end[a] = "left" if gap[a] > SPLIT_GAP_S else "joined"; continue
                end[a] = v
                gap[a] = 0 if deep(a, v) else gap[a] + S_
            stopped |= {a for a in x["ids"] if a not in stopped and to[a] < v and end[a] < v}
        ext = {a: end[a] - gap[a] for a in x["ids"]}
        nxt = min((y["t_in"] for y in A if y["tm"] == tm and y["t_in"] > x["t_in"] and set(y["ids"]) & set(x["ids"])), default=T + 1)
        t0, t9 = int(x["t_in"]) - int(x["t_in"]) % S_, min(max(ext.values()), nxt - S_, T)
        times = list(range(t0, t9 + 1, S_))
        if len(times) < 3: continue
        hop = lambda a, u: any(0 <= v - S_ and v <= T and M.P[a][v] and M.P[a][v - S_] and d(M.P[a][v], M.P[a][v - S_]) > GROUND_JUMP for v in (u, u + S_))      # just through a teleporter
        # A defence that turns into a split is told from the last turn-off, not from the crossing (Denning, 2026-11-21). Players who go out after the split they
        # defended, still on it or not, could yet turn through mid to their main team, to a flag or to the front door: "Before they cross, we don't really know
        # (in game) whether they are going to continue through mid to join main or run a flag or push front door or if they are going to push back door as a split.
        # When they cross the 'alternative' path, we know there is nothing else they could be doing by running that way so we know it's now an offensive split"
        # (Men v hold 10:24, "they are just running into backdoor, no split yet": four who had defended hold's split chase it over the half-way line, kill its Fire
        # Ele there at 10:28 and run on; he times the split at about 10:36, "where the most forward player of the split crosses the path that by clicking would
        # have gone to the collapse route/mid"). A player who was not defending is read as before, from the crossing or from his leaving (the Ranger of Men v RACK
        # 13:52: "there is nothing else he could be doing that way"). Read as: the players of the record who were defenders of an enemy split still out, or over
        # for no longer than SPLIT_GAP_S, when they joined it; while they are half or more of those on the enemy's ground nobody is on the split until one of its
        # players has passed the last turn-off to mid (`Hall.past_turnoff`), and if none does, it never was a split
        def was_defending(a, y):                          # he had come to that split's defence, or gone home for it, before he joined this one
            an = y["answer"]
            came = min((ta for ta, r_ in an.get("arrivals") or [] if r_ == role[a]), default=None) if a in an["ids"] else None
            if came is None and a in (an.get("went_back_ids") or []): came = an.get("went_back_t")
            return came is not None and came <= frm[a]
        dturn = {a for a in x["ids"] if any(y["tm"] == foe and y["t_in"] <= frm[a] <= y["t1"] + SPLIT_GAP_S and was_defending(a, y) for y in A)}
        wait = None
        if dturn and hall is not None:
            g0 = min(frm[a] for a in dturn); g0 -= g0 % S_
            there_ = lambda u: [a for a in x["ids"] if frm[a] <= u <= ext[a] and deep(a, u)]
            passed = next((u for u in range(g0, t9 + 1, S_) if any(hall.past_turnoff(M.P[a][u], own_d) for a in there_(u))), t9 + S_)
            # ... or it is in a fight of its own there: enemy players on it for JOIN_S (R-350) on the enemy's ground are a split fight wherever it stands (R-365),
            # and it is told from when that began (Crew v True 1:00, four who met True's split at home and fought it 4 v 4 on True's back path for 88 s; RACK v OG
            # 15:54). A few seconds of hitting a player they are chasing down is not that (Men v hold 10:23 to 10:28, the Fire Ele)
            def fought(u):
                T_ = there_(u)
                return any(M.AL[b][u] and M.P[b][u] and M.fight_side(b, u) != "main" and any(d(M.P[b][u], M.P[a][u]) < FIGHT_LINK or (d(M.P[b][u], M.P[a][u]) < FIGHT_ACT and ((a, b) if a < b else (b, a)) in M._acting(u, aid=False)) for a in T_)
                           for b in st.players[foe])
            us_, run_ = list(range(g0, min(passed, t9) + 1, S_)), 0
            for i_, u in enumerate(us_):
                run_ = run_ + 1 if fought(u) else 0
                if run_ * S_ >= JOIN_S: passed = min(passed, us_[i_ - run_ + 1]); break
            wait = (g0, passed, there_)
        waiting = lambda u: wait is not None and wait[0] <= u < wait[1] and len([a for a in wait[2](u) if a in dturn]) * 2 >= max(len(wait[2](u)), 1)
        mates_at = lambda u, a=None: [p for p in team_ if p != a and not (p in frm and u <= ext[p] and inspan(p, u))] if _by_second() else mates
        raw = lambda a, u: frm[a] <= u <= ext[a] and (a, u) not in off_ and inspan(a, u) and deep(a, u) and not waiting(u) and not hop(a, u) and not M.with_rest(a, mates_at(u, a), u) and M.fight_side(a, u) != "main"      # not while he stands in the fight the rest of his team is in, nor while he is in the main fight by whom he trades with (R-519)
        def stays(flags, extra=(), to_end=False):         # a player counts once he has been there JOIN_S (R-350: less is support, or passing by), one missed reading allowed; a death in it counts at once; and, for a defender, being there when the game ends (R-459, Book v One 19:28)
            keep, i = [False] * len(flags), 0
            while i < len(flags):
                if not flags[i]: i += 1; continue
                j = i
                while j + 1 < len(flags) and (flags[j + 1] or (j + 2 < len(flags) and flags[j + 2])): j += 1
                if (j - i + 1) * S_ >= JOIN_S or any(times[i] - 2 <= td <= times[j] + 4 for td in extra) or (to_end and j == len(flags) - 1 and times[j] >= T - S_ - 1):
                    for q in range(i, j + 1): keep[q] = True
                i = j + 1
            return keep
        s_on = {a: stays([raw(a, u) for u in times], st.death_times.get(a, [])) for a in x["ids"]}
        on = lambda a, u: s_on[a][(u - t0) // S_] if t0 <= u <= t9 else False
        if off_:
            for a in x["ids"]: s_on[a] = [on_ and (a, u) not in off_ for on_, u in zip(s_on[a], times)]
        Ss = [[a for a in x["ids"] if s_on[a][i]] for i in range(len(times))]
        M._split_on[id(x)] = {a: [u for u, on_ in zip(times, s_on[a]) if on_] for a in x["ids"]}
        # item 3: the split's end and its stretches, read once here, for the record of decisions to close at (`decisions.py`); by the second, each change of who is on it
        a9 = max(x["ids"], key=lambda a: ext[a])
        by9 = "next record" if t9 == nxt - S_ and t9 < max(ext.values()) else "match over" if t9 == T and max(ext.values()) >= T else why_end.get(a9, "record end")
        M._split_end = getattr(M, "_split_end", {})
        M._split_end[(tm, int(x["t_in"]))] = {"end": int(t9), "by": by9, "stretches": [[int(u), [role[a] for a in s_]] for i, (u, s_) in enumerate(zip(times, Ss)) if i == 0 or s_ != Ss[i - 1]]}
        split_deaths = [td for a in x["ids"] for td in st.death_times.get(a, [])]
        at_main = lambda b, u: M.with_rest(b, mates, u)   # an enemy standing among three or more of the attackers' other players is at the main fight, not on the split's defence
        # Who killed him was on him: an enemy who hit a split player in the seconds before he died there counts on the split then, wherever he stands (R-519: a
        # player is counted in the fight of those he trades with before the fight of those he stands with). Without it a main team that falls back onto a split
        # and kills it in passing was read as never having touched it (his words on NwAy v ohno 5:24 and QenK v Fun 6:37, picked rows: "both mainteam collapses
        # and should be read as such": ohno's main team, pushed back to its front door, kills the Dervish in its pit in 6 s; the row was 1 v 1 against the 8 Monk)
        # Only one who came from his main team's fight: a player who had just resurrected at his base onto the split has not collapsed on it (his words on Team v
        # BcS 18:11: "not a collapse, the split just had a bunch of people base res on him and he died")
        def with_main(b, td):                             # he stood with his main team, away from home, in the 45 s before (as a collapser is told from a defender, R-429), and has not died since
            lo = max((int(x_) for x_ in st.death_times.get(b, []) if x_ <= td), default=-1)
            return any(u > lo and M.AL[b][u] and b in M.main_team(foe, u) and len(M.main_team(foe, u)) >= 3 and not (M.place_at(b, u)[1] == own_d and M.place_at(b, u)[0] in HOMEG)
                       for u in range(max(int(td) - 45, 0) // S_ * S_, max(int(td) - JOIN_S, 0) + 1, S_))
        # (asked only of the deaths that end the split: a main fight beside a split, some of whose players turn their damage on it for a moment while it goes on,
        # is not read anew by this)
        foes_all, killers = set(st.players[foe]), {}
        last_on = next((s_ for s_ in reversed(Ss) if s_), [])
        ends_dead = times[-1] < T - S_ - 1 and bool(last_on) and all(any(times[-1] - 2 <= td <= times[-1] + 4 for td in st.death_times.get(a, [])) for a in last_on)
        for a in (last_on if ends_dead else ()):
            for td in st.death_times.get(a, []):
                if times[-1] - 2 <= td <= times[-1] + 4:
                    for u_ in range(max(int(td) - FIGHT_HOLD_S, 0), int(td) + 1):
                        for x_, y_ in M.hits.get(u_, ()):
                            if y_ == a and x_ in foes_all and with_main(x_, td): killers.setdefault(x_, set()).add(int(td))
        killing = lambda b, u: any(td - FIGHT_HOLD_S - S_ < u <= td + S_ for td in killers.get(b, ()))
        waits = {b: res_waits(M, foe, b, times, Ss) for b in st.players[foe]}      # up from the base res and not in the defence yet: first as if he stood with nobody, then (below) beside those counted
        def defends(b):                                   # a defender is on the split: within reach of a split player, or further off with one of them hitting or casting on the other (Moments' reading of who is in a fight, without the hold: a player hovering at the edge of reach is not defending, 옷옷옷옷 v Men 6:50); for 12 s, or at a death (his own, or the split player's: R-464)
            on = lambda a, u: meets(M, b, a, u)
            # R-512: defending a split is keeping it from what it came for. A player on his own ground who stands in his pit, or between the split and his pit NPCs, is
            # defending it though nobody has hit anybody: the split cannot take NPCs past him, and it is holding him there ("they are PREVENTING THE SPLIT FROM
            # ACCOMPLISHING THEIR OBJECTIVE. They are standing sometimes in pit, sometimes fighting with NPCs, sometimes just standing (without fighting) between the
            # split and their goal"; Men v hold 0:48 to 5:30). Read as: he is on his own ground, the split stands on his side of the hall, his walk to his own Lord
            # is no longer than the walk of the nearest split player to it, and it is the split he faces: no group of the attackers' other players (two or more of them
            # together) is nearer to him than the split is ("Position is not just absolute": a player fallen back to his own footmen in front of the enemy's main team
            # is at home and near his pit, but he is there for the main team, hdm v hook 7:12, hook's Mesmer; one enemy walking up alone draws nobody off the defence,
            # Men v hold 10:48, "5 players defending")
            blocks = lambda u, s: in_the_way(M, foe, b, u, s, mates)
            reach = [bool(M.AL[b][u]) and bool(M.P[b][u]) and u not in waits[b] and (((any(M.AL[a][u] and on(a, u) for a in s) or blocks(u, s)) and not at_main(b, u)) or killing(b, u)) and M.fight_side(b, u) != "main" for u, s in zip(times, Ss)]
            return M.visits(times, reach, reach, list(st.death_times.get(b, [])) + split_deaths, to_end=at_end0)      # a defender kites and heals at range: being on the split is enough
        at_end0 = times[-1] >= T - S_ - 1
        d_on = {b: defends(b) for b in st.players[foe]}
        while True:                                       # one who waits counts from when he stands with the defenders already counted, and others may then stand with him: each pass only shortens a wait
            now_ = {b: res_waits(M, foe, b, times, Ss, [[c for c in d_on if d_on[c][i]] for i in range(len(times))]) for b in waits if waits[b]}
            moved = [b for b in now_ if now_[b] < waits[b]]
            if not moved: break
            for b in moved: waits[b] = now_[b]
            for b in moved: d_on[b] = defends(b)
        Ds = [[b for b in st.players[foe] if d_on[b][i]] for i in range(len(times))]
        # its numbers change only when a player's stay on it starts or ends (each stay is JOIN_S or longer, R-350), and a change is told only if it lasts JOIN_S
        # (R-488: "if a 4v4 turns into a 3v4 for 3s and then a 4v4 again, it doesn't really matter"): no smoothing of the counts over that
        kn = [(len(s), len(dn)) for s, dn in zip(Ss, Ds)]
        # it counts from when it can do something: at their footies, in their base or pit, or met by a defender (Denning, Book v One 18:54: "when the split actually reaches base/NPCs")
        reach = next((u for u, s, dn in zip(times, Ss, Ds) if dn or any(M.place_at(a, u)[0] in ("pit", "base", "front footies", "back footies") for a in s)), None)
        # ... but the decision is the crossing (R-458), and that is when the other team sees it and has to answer (his marks on Men v RACK, Classic: the Ranger's
        # solo splits at 10:44 and 13:52, "split starts at 13:52, that's when Men would see and have to respond", and the Mes/A's at 16:51; the rows began at 11:54,
        # 14:38 and 18:06, when a defender met them): a split is told from the second it stands on the enemy's side
        reach0 = reach                                    # when it can do something: said in the row, so that a split still on its way is not read as one that took nothing (his note on Book v One 18:54: "see when the split actually reaches base/NPCs")
        reach = next((u for u, s_ in zip(times, Ss) if s_), reach)
        out0 = next((u for u, s_ in zip(times, Ss) if any(M.held_out(tm, a, u) for a in s_)), None)      # a split out of a held base counts from when it leaves: the enemy has to deal with it at once (R-506)
        if out0 is not None and (reach is None or out0 < reach): reach = out0
        if reach is None: continue
        # the players chasing it out afterwards: a death on the way out with a defender still on him is the split's (R-363), for as long as the chase lasts
        lastD = set(b for dn in Ds[-6:] for b in dn)
        end_chase = t9
        for u in range(t9 + S_, min(t9 + 60, T) + 1, S_):
            if any(M.AL[a][u] and M.AL[b][u] and d(M.P[a][u], M.P[b][u]) < FIGHT_LINK for a in x["ids"] for b in lastD): end_chase = u
            elif u - end_chase > 6: break
        npc_ev = []                                                        # the NPCs it took, each with when and whether it was a pit NPC: only those its own players stood by (R-442)
        for z, td in st.npc_dead.items():
            v = st.geo.npcs.get(z)
            if not v or v.get("team") != foe or v.get("kind") in ("guild_lord", "footman") or not (t0 <= td <= t9 + 4): continue
            u = min(max(int(td), 0), T)
            near = [a for a in x["ids"] if frm[a] <= u <= ext[a] + 4 and M.P[a][u] and (d(M.P[a][u], v["pos"]) < NPC_NEAR if v.get("pos") else M.place_at(a, u)[0] in ("pit", "base"))]
            if near: npc_ev.append((td, v["kind"], bool(v.get("pit"))))
        for td in M.foot_dead.get(foe, ()):
            u = min(max(int(td), 0), T)
            if t0 <= td <= t9 + 4 and any(frm[a] <= u <= ext[a] + 4 and M.AL[a][u] and str(M._deep(a, u - u % S_) or "").endswith("footies") for a in x["ids"]): npc_ev.append((td, "footman", False))
        def there(a, td):                                 # he died on the split: on their ground just before, or on the way out with a defender still on him (not back at his own main fight: 옷옷옷옷 v Men 15:28)
            u = min(max(int(td) - 1, 0), T)
            return any(on(a, v // S_ * S_) for v in (u, max(u - 2, 0), max(u - 4, 0))) or (t9 < td <= end_chase + 2 and any(M.AL[b][u] and M.P[a][u] and d(M.P[a][u], M.P[b][u]) < FIGHT_LINK for b in lastD))
        dA = sorted((td, a) for a in x["ids"] for td in st.death_times.get(a, []) if frm[a] - 1 <= td <= max(ext[a], end_chase) + 4 and there(a, td))
        dD = sorted((td, b) for b in st.players[foe] for td in st.death_times.get(b, [])
                    if t0 <= td <= t9 + 4 and M.P[b][min(max(int(td) - 1, 0), T)] and any(on(a, min(max(int(td) - 1, 0), T) // S_ * S_) and d(M.P[b][min(max(int(td) - 1, 0), T)], M.P[a][min(max(int(td) - 1, 0), T)]) < FIGHT_LINK for a in x["ids"]))
        at_end = times[-1] >= T - S_ - 1                                   # the game ended with the split still out: its last phase stands however short (R-459)
        runs_ = _runs(kn, times, JOIN_S, keep_last=at_end)
        # ... and so do the seconds in which it is killed, where it had not been outnumbered until then and players then come to it from their main team's fight
        # and kill it: a collapse that kills within seconds is a collapse (a death in it counts at once, as for who is on it). All who came must have come from
        # their main team's fight, none by the base res (Team v BcS 18:11: four of BcS resurrect onto the Ritualist in their pit, "not a collapse")
        killed_end = False
        if ends_dead and runs_ and 0 < runs_[-1][0][0] and runs_[-1][0][1] <= runs_[-1][0][0]:
            i0 = len(times)
            while i0 - 1 >= 0 and times[i0 - 1] > runs_[-1][1] and kn[i0 - 1][0] > 0 and kn[i0 - 1][1] >= kn[i0 - 1][0] + 1: i0 -= 1      # the readings at its end in which the defence is a player or more up (R-441)
            if i0 < len(times):
                was_ = {b for i, u_ in enumerate(times) if runs_[-1][1] <= u_ < times[i0] for b in Ds[i]}
                new_ = {b for i in range(i0, len(times)) for b in Ds[i] if b not in was_}
                if new_ and all(with_main(b, times[-1]) for b in new_):
                    runs_ = runs_[:-1] + [(runs_[-1][0], runs_[-1][1], times[i0 - 1]), (collections.Counter(kn[i0:]).most_common(1)[0][0], times[i0], times[-1])]
                    killed_end = True
        phases = [(v, max(a_, reach), b_) for v, a_, b_ in runs_ if v[0] > 0 and b_ >= reach and (b_ - max(a_, reach) + S_ >= JOIN_S or ((at_end or killed_end) and b_ == times[-1]))]
        # R-508: a full collapse counts from the turn, whether or not the team reaches the split ("it's the turn that matters ... when I (in a game) would be able to
        # recognize they are going to collapse so likely a few seconds after the turn"; his four rows of 옷옷옷옷 v RACK: the engine read 1:51 and 6:01 at arrival, 15 and
        # 27 s late, and not at all 4:39 and 8:16, where the team leaves RACK's base after RACK's five and does not reach them). A defender is making for the split when
        # he is TURN_CLOSE nearer, over 4 s, to where it stood 4 s before (his own move: a split running toward him is not his turn; a walk through a teleporter is). The
        # team has turned when five or more make for it (as "five or more gone back for it"), or all the team but one are on it or making for it, for TURN_S; the full
        # collapse is told from TURN_S after the turn began. A team driven home by the split's own main team has not turned (R-358, as for those who went back).
        heads = []
        for u, s_ in zip(times, Ss):
            near, closing = [], []
            if s_ and u >= 4:
                was = [M.P[a][u - 4] for a in s_ if M.AL[a][u - 4] and M.P[a][u - 4]]
                driven = bool(M._over(tm, u)[1])
                for b in st.players[foe]:
                    if not (M.AL[b][u] and M.P[b][u]) or at_main(b, u): continue
                    if any(M.AL[a][u] and M.P[a][u] and d(M.P[b][u], M.P[a][u]) < FIGHT_LINK for a in s_): near.append(b)
                    elif was and not driven and M.AL[b][u - 4] and M.P[b][u - 4] and min(d(M.P[b][u - 4], q) for q in was) - min(d(M.P[b][u], q) for q in was) >= TURN_CLOSE: closing.append(b)
            heads.append((near, closing))
        alive_at = lambda u: sum(1 for b in st.players[foe] if M.AL[b][u])
        turned = [len(c_) >= 5 or (bool(c_) and len(n_) + len(c_) >= max(6, alive_at(u) - 1)) for u, (n_, c_) in zip(times, heads)]
        # Round 11, brief B3: players up from the base res do not make a full collapse (his words on Team v BcS 18:11: "not a collapse, the split just had a bunch of
        # people base res on him and he died"): where the whole team is on the split with no turn read, its figure (six or more, and all the team but one) is met by
        # those who came otherwise (Dz v Crew 20:32, NwAy v Men 22:18). Up from the base res: resurrected there while the split was out, and not off his own ground
        # since (as `comes_as` reads it). A team that turned is told by its turn (R-508), whoever is in it (his mark w1p1-149f-33, right: Men v Apes 7:52), and its
        # arriving is that same collapse (`absorb`; push v True 22:00)
        def risen(b, u):
            up = base_res_up(M, b, u)
            return up is not None and up >= times[0] and all(not M.P[b][v] or (M.place_at(b, v)[1] == own_d and M.place_at(b, v)[0] in HOMEG) for v in range(up, u + 1))
        def whole_team(v_, a_, b_):
            (k_, n_), need = v_, max(6, alive_at((a_ + b_) // 2 // S_ * S_) - 1)
            if n_ < need or k_ >= n_: return False
            if any(tn_["told"] - JOIN_S <= a_ <= min(tn_["t1"] + JOIN_S, times[-1]) + S_ for tn_ in turns): return True
            c_, first = collections.Counter(), {}
            for u, dn in zip(times, Ds):
                if a_ <= u <= b_:
                    for b in dn: c_[b] += 1; first.setdefault(b, u)
            return sum(1 for b, _ in c_.most_common(n_) if not risen(b, first[b])) >= need
        turns, i_ = [], 0
        while i_ < len(times):
            if not turned[i_]: i_ += 1; continue
            j_ = i_
            while j_ + 1 < len(times) and (turned[j_ + 1] or (j_ + 2 < len(times) and turned[j_ + 2])): j_ += 1
            if times[j_] - times[i_] >= TURN_S and times[i_] + TURN_S >= reach:
                q1 = next(q for q in range(i_, j_ + 1) if times[q] >= times[i_] + TURN_S)      # who turned: those making for it, and those on it, up to the second it is told
                turns.append({"t0": times[i_], "told": times[i_] + TURN_S, "t1": times[j_], "ids": list(dict.fromkeys(b for q in range(i_, q1 + 1) for b in heads[q][1] + heads[q][0]))})
            i_ = j_ + 1
        wb = set(an.get("went_back_ids") or [])
        # "five or more went home for it" told a full collapse by itself. With `common.MAIN_BUILD` it is left out (step 6b; Fable Analysis 33's read 2: of the 17 plays it
        # alone told, in 13 the defending team did not go home for the split; out on his pending answer on hold v RACK 7:00): a full collapse is told by the turn (R-508)
        # and by the numbers. The record keeps `went_back` as it is
        went_home = lambda a_, b_: not _by_second() and len(wb) >= 5 and an.get("went_back_t") is not None and a_ - 10 <= an["went_back_t"] <= b_
        # a split fight is told once (R-365; his marks on hdm v hook, "still the same split", and his agreement of 2026-11-14): neighbouring phases in which it is
        # defended and nobody collapses on it are one situation, with the numbers it had for longest and each change of them told beside it. It is cut only where
        # the kind of answer changes: nobody defending, defended, a collapse, the whole team
        def kind_of(i_, ph):
            (k_, n_), a_, b_ = ph
            if n_ == 0: return "nobody"
            if whole_team((k_, n_), a_, b_) or went_home(a_, b_): return "whole team"
            if i_ > 0 and n_ >= k_ + 1 and b_ - a_ <= COLLAPSE_VISIT_S: return "collapse"
            return "defended"
        told, parts_of = [], {}
        for i_, ph in enumerate(phases):
            kd = kind_of(i_, ph)
            if told and kd == "defended" and told[-1][3] == "defended":
                parts = parts_of[told[-1][1]]; parts.append(ph)
                # its numbers are those it had for longest before anybody in it died: a death changes them by the fight's own result, not by how it was set up (옷옷옷옷 v Men 6:46: three against two, then two against two once a split player is dead)
                first = min((td for td, _ in dA + dD if td >= parts[0][1]), default=T + 1)
                w = collections.Counter()
                for v_, a_, b_ in parts: w[v_] += max(min(b_ + S_, first) - a_, 0)
                if not any(w.values()):
                    for v_, a_, b_ in parts: w[v_] += b_ - a_ + S_
                told[-1] = (w.most_common(1)[0][0], told[-1][1], ph[2], "defended")
            else:
                told.append((ph[0], ph[1], ph[2], kd)); parts_of[ph[1]] = [ph]
        # the collapse is a situation of its own beside what the split met meanwhile (his marks on 옷옷옷옷 v RACK 1:34 and 6:00, Classic and correct: the split against
        # the two who defend it, and at 1:51 and 6:01 the full team collapsing on it); the team arriving is the same collapse, so the phases in which the whole team is
        # on the split, from the turn on, are told with it and not again (his marks on 2:06 and 6:28: "NOT a split, just RACK split team ... leaving portal/dying")
        turn_of, cur = {}, None
        def absorb(tn):                                   # the phases in which the whole team is on the split, from the turn on, belong to the collapse
            for ph in sorted(told, key=lambda ph: ph[1]):
                if ph[3] == "whole team" and tn["told"] - JOIN_S <= ph[1] <= tn["end"] + S_:
                    tn["end"] = max(tn["end"], ph[2]); told.remove(ph); tn.setdefault("took", []).append(ph)
        for tn in turns:
            if cur is not None and tn["told"] <= cur["end"] + JOIN_S:      # the team stalls and comes on again, or is on it already: still the collapse it began
                cur["end"] = max(cur["end"], min(tn["t1"] + JOIN_S, times[-1])); cur["t1"] = tn["t1"]; absorb(cur); continue
            cur = tn; cur["end"] = min(tn["t1"] + JOIN_S, times[-1]); absorb(cur); turn_of[cur["told"]] = cur
        for tn in turn_of.values():
            idx_ = [q for q, u in enumerate(times) if tn["told"] <= u <= tn["end"]]
            tn["reached"] = any(len(heads[q][0]) >= 5 for q in idx_)
            # a team that does not reach the split has collapsed on it only if it made for it for JOIN_S: a few seconds toward a split and away again is passing by
            # (R-350; 옷옷옷옷 v RACK 9:36 and 15:58: 옷옷옷옷 leaving RACK's base before a base res moves toward a split for 4 s, and he reads no collapse there)
            if not tn["reached"] and tn["t1"] - tn["t0"] < JOIN_S:
                told.extend(tn.get("took", [])); continue
            v_ = collections.Counter(kn[q] for q in idx_ if kn[q][0] > 0).most_common(1)
            if v_: told.append((v_[0][0], tn["told"], tn["end"], "whole team")); parts_of[tn["told"]] = [(v_[0][0], tn["told"], tn["end"])]
        turn_of = {t0_: tn for t0_, tn in turn_of.items() if t0_ in parts_of}
        told.sort(key=lambda ph: (ph[1], ph[1] in turn_of))
        phases = [(v_, a_, b_) for v_, a_, b_, _ in told]
        # When a split is told from (R-458, R-510): the second it crosses to the enemy's side; and where its players went straight across, crossing within SPLIT_GAP_S
        # of leaving their team, from TURN_S after they left, as a collapse is told from its turn (R-508): "that's when Men would see and have to respond" (Men v
        # RACK: the Ranger leaves at 10:42 and 13:45 and crosses at 11:00 and 14:00, the Mes/A leaves at 16:41 and crosses at 16:56; he times them 10:44, 13:52, 16:51)
        if phases and phases[0][1] not in turn_of and phases[0][1] - times[0] <= SPLIT_GAP_S and not (wait is not None and wait[0] <= times[0] + S_) and not any((a, u) in off_ for a in x["ids"] for u in range(times[0], phases[0][1], S_)):      # (players who came for the flagger are on the split from their turn) a defence turned split is told from the turn-off alone
            seen = int(x["t_in"]) if x["set_out"] is None else int(x["set_out"]) + TURN_S      # the straight-across leaving (R-510; moments' set_out), not the split's start (round 10, item 2b; R-1174)
            # A team held in its base (`pinned`): a player who goes out of the base and on to the split has left for it when he goes out, however long he is in
            # crossing, for his team is in the base and he can be going nowhere else (his mark, Men v hold 17:01, Classic, missed: "fire ele splits front door": he
            # is out past hold's back door at 16:58, walks round by its front door and crosses at 17:38, where the row began; his guide: a split is in its own
            # base only when leaving or returning). Out is past his own doors, after the last time he stood in his pit or base.
            own_, tin_ = st.side.get(tm), int(x["t_in"]) - int(x["t_in"]) % S_
            inside = lambda a, u, kinds: bool(M.AL[a][u]) and bool(M.P[a][u]) and M.place_at(a, u)[1] == own_ and M.place_at(a, u)[0] in kinds
            def out_at(a):
                u = next((v for v in range(tin_, max(tin_ - 90, 0) - 1, -S_) if inside(a, v, ("pit", "base")) or not M.AL[a][v]), None)
                if u is None or not M.AL[a][u]: return None
                return next((v for v in range(u + S_, tin_ + 1, S_) if not inside(a, v, ("pit", "base", "front door", "back door"))), None)
            outs = [out_at(a) for a in x["ids"] if frm[a] <= x["t_in"] + S_]
            if outs and None not in outs and any(p_[0] == tm and p_[1] - 4 <= max(outs) <= p_[2] + 4 for p_ in pinned(M)): seen = min(seen, max(outs) + TURN_S)
            seen = min(seen - seen % S_, phases[0][1])
            if seen < phases[0][1]:
                parts_of[seen] = parts_of.pop(phases[0][1])      # its parts keep their own times: the numbers it had are told from when it had them
                phases[0] = (phases[0][0], seen, phases[0][2])
        def along_txt(L):                                 # the numbers a fight had along the way, (k, n, from) each, a part whose numbers do not differ from the one before not told apart
            L = [L[i] for i in range(len(L)) if i == 0 or L[i][:2] != L[i - 1][:2]]
            return ("; numbers along the way: " + ", ".join(f"{k_} v {n_} from {int(a_) // 60}:{int(a_) % 60:02d}" for k_, n_, a_ in L)) if len(L) > 1 else ""
        along_m = {}                                      # step 2 D (batch read 11b): a fight whose changes are read tells the membership's numbers, one count with its change rows
        along = lambda p0: along_m[p0] if p0 in along_m else along_txt([(k_, n_, a_) for (k_, n_), a_, b_ in parts_of[p0]])
        prevD, way = set(), x["way"]
        DOOR_OF = {"front door": "front door", "front footies": "front door", "back door": "back door", "back footies": "back door"}
        # The split family, stage 1 (R-558): what the answer to a split is read from and judged by, kept on every play of the split (`split`) and changing none of
        # them (as `_numbers_at` for a numbers play). The clock is the second the split is told (R-562: when its players are committed and the other team has to
        # answer): when it left, crossed, could first do something and was first met by a defender; the base res; its size (the numbers its first told fight had
        # for longest); at fixed seconds from the telling how many of it stand on the enemy's ground, how many defend it, how many of those are backline monks and how many monks it brought;
        # every stretch it is told in with the kind of answer it met (nobody, defended, a collapse, the whole team); and, on the split's own account, each death
        # on it, each defender's death and each NPC it took, by the second. The plays of its first told stretch also carry the position each team chose from
        # and the fixed 60, 90 and 180 s record from that second, with the position 60 s before (`at_told`; not `state`, which the price of a position is
        # fitted on: adding a family must not move the prices the flag readings were shown on)
        srec = at_told = None
        if phases:
            told0 = int(phases[0][1]); hist = sorted(told, key=lambda ph: (ph[1], ph[1] in turn_of))
            def num_at(h):
                u = told0 + h
                if u > t9: return None                                   # over by then
                if u < t0: return [0, 0, 0, 0]                             # told from its leaving (R-510), not yet on their ground
                i_ = (u - t0) // S_
                return [len(Ss[i_]), len(Ds[i_]), sum(map(is_monk, Ds[i_])), sum(map(is_monk, Ss[i_]))]
            def props_at(h):                                              # what the players on it at that second can do
                u = told0 + h
                return M._props(Ss[(u - t0) // S_]) if t0 <= u <= t9 and Ss[(u - t0) // S_] else None
            srec = {"id": f"{tm}-{told0}", "told": told0, "left": int(x["start"]), "crossed": int(x["t_in"]), "reached": None if reach0 is None else int(reach0),
                    "first_defender": next((int(u) for u, dn in zip(times, Ds) if dn), None), "end": int(t9), "res_in": int(st.next_res(min(told0, T)) - told0), "size": int(phases[0][0][0]),
                    "monks": sum(map(is_monk, [a for a, _ in collections.Counter(a for i_, u in enumerate(times) if phases[0][1] <= u <= phases[0][2] for a in Ss[i_]).most_common(phases[0][0][0])])),
                    "at": list(SPLIT_TRACK_S), "numbers": [num_at(h) for h in SPLIT_TRACK_S],
                    "stretches": [[0 if q_ == 0 else int(max(a_, told0)) - told0, int(b_) - told0, int(v_[0]), int(v_[1]), kd] for q_, (v_, a_, b_, kd) in enumerate(hist)],
                    # what else a like spot is matched on (his list of 2026-11-21): each side's dead when it is told (they res at the base, on the split, and are missing from
                    # the main fight), where each main team stands on its ladder, and what the players of the split can do, as properties and never as a build (R-539)
                    "dead": [sum(1 for a in st.players[k_] if not M.AL[a][min(told0, T)]) for k_ in (tm, foe)],
                    "steps": [M._main_step(k_, min(told0, T) - min(told0, T) % S_)[0] for k_ in (tm, foe)],
                    "props": [props_at(h) for h in SPLIT_TRACK_S],
                    # ... and what else the team it is sent against can see when it has to answer (the other factors, R-568): which of its pit NPCs are left, how many of
                    # its players are already at home (a runner, a player just risen at the base, one waiting back), whether a flag run or a split of its own is under way
                    "pit_alive": (lambda N_: {k_: sum(1 for z, kd in N_ if kd == k_ and st.npc_dead.get(z, 1e9) > told0) for k_ in ("knight", "archer", "bodyguard")})(
                        [(z, v["kind"]) for z, v in st.geo.npcs.items() if v["team"] == foe and v.get("pit") and v["kind"] != "guild_lord"]),
                    "home": (lambda u_: sum(1 for b in st.players[foe] if M.AL[b][u_] and M.P[b][u_] and M.place_at(b, u_)[1] == own_d and M.place_at(b, u_)[0] in HOMEG))(min(told0, T) - min(told0, T) % S_),
                    "tm": tm,      # (`runner_out`, a flag run of each team under way when it is told, is added in `plays`: the flag rows must not be asked for here. This reading is
                    # entered while `run_starts` is still being built (the part-carries are read from the split's candidates), and `_flag_rows` would keep the half-built runs:
                    # tried 2026-11-21, 30 flag plays of the development set moved)
                    "own_split": any(y is not x and y["tm"] == foe and (any(_on_rec(y, a, told0, 0) for a in y["ids"]) if _by_second() else y["t_in"] <= told0 <= y["t1"]) for y in A),      # step 6a: a player of it inside one of his own spells at that second (the bare spells)
                    # ... and the damage its players did to the Guild Lord while it was out (his word: a split that clears the pit later in the game does more of it), by the second
                    "lord_damage": [[int(u) - told0, round(v)] for u, a, v in M.lord_record().hits(foe) if a in frm and frm[a] <= u <= ext[a] + 4 and (u > to[a] or any(s_ <= u <= e_ + 4 for s_, e_ in spans_[a])) and v],      # gvg.report's own (R-632)
                    "split_deaths": [int(td) - told0 for td, _ in dA], "defender_deaths": [int(td) - told0 for td, _ in dD], "npcs": [[int(td) - told0, kind, bool(pit)] for td, kind, pit in sorted(npc_ev)]}
            # round 8, step 5b: who defends it by the new reading (`defence`), called once for the record, fed its players over its whole life; a stored label,
            # read by nothing (R-496): the phases, the numbers, the job, the answer and the call above and below are told by `defends` as they were
            dl_ = defence(M, foe, Ss, times, ids=x["ids"], others=mates, to_end=at_end0)
            srec["defence_label"], srec["came"] = dl_["label"], dl_["came"]
            def _at_told(k_, u=min(told0, T)):
                o = {"state": M._state(k_, u), "after": M.consequence(k_, u, FLAG_AFTER_S), "followed": _followed(M, k_, u)}
                b_ = u - FLAG_BEFORE_S
                o["before"] = None if b_ < 0 else {"state": M._state(k_, b_), "after": M.consequence(k_, b_, (FLAG_BEFORE_S,))[str(FLAG_BEFORE_S)]}
                return o
            at_told = {}
        def _who_parts(parts):
            o = []
            for v_, a_, b_ in parts:
                ix = [i for i, u in enumerate(times) if a_ <= u <= b_]
                if not ix: o.append((v_, a_, b_)); continue
                for fs_, sa, sb in _runs([frozenset([("s", a) for a in Ss[i]] + [("d", b) for b in Ds[i]]) for i in ix], [times[i] for i in ix], JOIN_S):
                    o.append((v_, sa, sb)); _sets[(sa, sb)] = fs_
            return o
        _sets = {}
        # step 2 B (batch read 11b; R-508, "the team arriving is told with it, not again"): who a full collapse names, by its turn, as its own row names them
        # (those most on it over its stretch and those who turned for it); a defender it names who comes to the split at or after its turn, inside it, has no row of his own
        fc_names = []
        for t_, tn_ in turn_of.items():
            (_, n_), a_, b_ = parts_of[t_][0]
            cd_ = collections.Counter(b for i, u in enumerate(times) if a_ <= u <= b_ for b in Ds[i])
            fc_names.append((tn_["t0"], min(tn_["end"] + 4, T), {b for b, _ in cd_.most_common(n_)} | set(tn_["ids"])))      # its stretch as its play tells it (to e1, 4 s past its last reading)
        turn_of_add = lambda z, a1_, tgt: add_turn(M, z, a1_, tgt)
        def already(b, idx):                              # his counted stay began before the stretch (JOIN_S before, the length under which a change is told with its neighbour)
            i = next((i for i in idx if b in Ds[i]), None)
            while i:                                      # back over his stay; out of the count for under JOIN_S is the same stay (R-488), and so is the time he follows the split out, one of its players in reach of him throughout (R-1092; `back_from`'s measure)
                j = next((j for j in range(i - 1, -1, -1) if b in Ds[j]), None)
                if j is None: break
                gap = range(times[j], times[i] + 1, S_)
                if not all(M.AL[b][u] and M.P[b][u] for u in gap): break
                if times[i] - times[j] - S_ >= JOIN_S and not all(any(M.AL[a][u] and M.P[a][u] and d(M.P[b][u], M.P[a][u]) < FIGHT_LINK for a in x["ids"]) for u in gap): break
                i = j
            return i is not None and times[i] <= times[idx[0]] - JOIN_S
        first_pi = None
        for pi, ((k, n), p0, p1) in enumerate(phases):
            last = pi == len(phases) - 1
            mark = len(out)
            idx = [i for i, u in enumerate(times) if p0 <= u <= p1]
            cs, cd = collections.Counter(a for i in idx for a in Ss[i]), collections.Counter(b for i in idx for b in Ds[i])
            Sp, Dp = [a for a, _ in cs.most_common(k)], [b for b, _ in cd.most_common(n)]
            Sn, Dn = Sp, Dp
            for v_, a_, b_ in _who_parts(parts_of[p0]):
                fs_ = _sets.get((a_, b_))
                if fs_ is None: continue
                s1_, d1_ = {z for q_, z in fs_ if q_ == "s"}, {z for q_, z in fs_ if q_ == "d"}
                if len(s1_) == k and len(d1_) == n:
                    Sn = [a for a, _ in cs.most_common() if a in s1_]; Dn = [b for b, _ in cd.most_common() if b in d1_]; break
            tn = turn_of.get(p0) if (k, n) == parts_of[p0][0][0] and p1 == parts_of[p0][0][2] else None
            if tn is not None:                             # a collapse from the turn (R-508): those on the split and those making for it
                Dp = Dp + [b for b in tn["ids"] if b not in Dp]; n = len(Dp); Dn = Dn + [b for b in Dp if b not in Dn]
            # R-381 asked of the moment (R-439): a lone player is splitting only when he hits NPCs or trades damage with a defender. A player left on the enemy's
            # ground by the others of his split, who then does neither while he is alone, is not splitting on (his mark, Men v hold 9:56: "he is running away from a
            # previous split to join mainteam; he is not splitting": the Hammer at hold's back door from 9:56, the Ranger gone home, 44 s without a hit until five of
            # Men came round to him). A lone player on his way in has not been left by anyone, and is read as before (Men v RACK 16:51, hold v RACK 12:40, Classic)
            if tn is None and all(v_[0] == 1 for v_, _, _ in parts_of[p0]) and any(v_[0] >= 2 for v_, a_, _ in phases[:pi] if a_ not in turn_of):
                alone = [u_ for i, u_ in enumerate(times) if p0 <= u_ <= p1 and len(Ss[i]) == 1]
                foes_, w0, w1 = set(st.players[foe]), min(alone, default=int(p0)), max(alone, default=int(p0)) + S_ - 1
                busy_ = (any(w0 <= td <= w1 for td, _, _ in npc_ev) or any(w0 <= u_ <= w1 for a in Sp for u_ in M.npc_hits.get(a, ()))
                         or sum(1 for u_ in range(w0, w1 + 1) for x_, y_ in M.hits.get(u_, ()) if (x_ in Sp and y_ in foes_) or (y_ in Sp and x_ in foes_)) >= 2)
                if not busy_: continue
            e1 = min(p1 + 4, T)
            # a death that made the numbers of this phase belongs to the phase before it (his mark, hdm v hook 7:52: "they are only 4 v 3 because they killed a defender"): at its first seconds only the deaths of players counted in it are its own
            # ... and a death after a team has turned on the split belongs to that collapse alone, not also to the row the split was in beside it (QenK v Fun 6:37:
            # the Hammer dies to Fun's collapse, told from 6:28; the 1 v 1 against the 8 Monk beside it, 6:10 to 6:40, had "the split player survives: no")
            in_turn = lambda td: tn is None and any(tn_["t0"] <= td <= tn_["end"] + 4 for tn_ in turn_of.values())
            lostp = [a for td, a in dA if p0 - 1 <= td <= (max(e1, end_chase + 2) if last else e1) and (pi == 0 or td > p0 + 4 or a in Sp) and not in_turn(td)]
            killp = [b for td, b in dD if p0 - 1 <= td <= e1 and (pi == 0 or td > p0 + 4 or b in Dp) and not in_turn(td)]
            npcs = [(kind, pit) for td, kind, pit in npc_ev if p0 - 1 <= td <= e1]
            n_lost, n_kill, n_npc, n_pit = len(lostp), len(killp), len(npcs), sum(1 for _, pit in npcs if pit)
            away_a, away_d = K.died(tm, p0, e1) - sum(1 for td, a in dA if p0 < td <= e1), K.died(foe, p0, e1) - sum(1 for td, b in dD if p0 < td <= e1)
            ga, gd = K.gain(tm, p0, e1), K.gain(foe, p0, e1)
            ms, md = sum(map(is_monk, Sp)), sum(map(is_monk, Dp))          # monks the split brought, monks defending it
            mid = (p0 + p1) // 2 // S_ * S_
            co = lambda ids_: carriers_out_over(m, st, ids_, p0, p1)       # R-1064 by the second (R-1077): a weapon character out for the phase when he carries for the greater part of it
            dmg_s, dmg_d = k - ms - co(Sp), n - md - co(Dp)
            ma, mdn = set(tl[mid][tm]["ids"]) - set(Sp), set(tl[mid][foe]["ids"]) - set(Dp)
            main = {"own": [len(ma) - sum(map(is_monk, ma)) - co(ma), sum(map(is_monk, ma))], "theirs": [len(mdn) - sum(map(is_monk, mdn)) - co(mdn), sum(map(is_monk, mdn))]}      # [damage, monks] of each main team's fight, the split and its defenders left out
            kills = can_kill(dmg_s, md)                                    # damage against the monks defending (R-457: 2+ against one, 4+ against two, 5+ against three; three are not expected to kill two)
            main_can = [can_kill(main["own"][0], main["theirs"][1]), can_kill(main["theirs"][0], main["own"][1])]      # at the main fight, each side's damage against the other's monks
            no_monk = [main["theirs"][1] == 0, main["own"][1] == 0]         # the other side has no backline monk at the main fight
            main_kills = main_can[0] and (not main_can[1] or no_monk[0])    # the job to kill goes to a side that meets its ratio while the other does not (R-457), and always to a side facing no monk (R-462: ohno v Fun 11:10)
            main_killed = main_can[1] and (not main_can[0] or no_monk[1])
            # a collapse (R-429, R-441): players come to it, the defence becomes at least one more than the split, and they go back
            # ... a comer is one whose counted stay begins at this stretch: not one already counted, nor one who followed the split out and came back with it, who is its
            # answer still (`already`, R-1092)
            new = [b for b in Dp if b not in prevD and not already(b, idx)]
            # ... but one home for the flag (R-1202), up from the base res or home already when he turned joins the defence (`comes_as`) and never bears the name. The
            # count is the whole defence, those who join with it (R-441, "the defending team becomes at least one more than the split"; R-1202, "he is counted with
            # them"; his mark w1p1-149f-9, right: Men v Apes 1:52, four on three, the Dervish home already)
            s0_ = next((Ss[i] for i in idx if Ss[i]), Sp)
            as_ = {b: comes_as(M, foe, b, p0, turn_of_add(b, p0, s0_), runs) for b in new}
            came, joined_d = [b for b in as_ if as_[b] in COMES_TO_COLLAPSE], [b for b in as_ if as_[b] not in COMES_TO_COLLAPSE]
            short = p1 - p0 <= COLLAPSE_VISIT_S
            full = tn is not None or whole_team((k, n), p0, p1) or went_home(p0, p1)
            plus_one = n >= k + 1 and short and pi > 0 and not full
            collapse = bool(came) and plus_one
            from_ = " from the main fight" if all(as_[b] == "main" for b in came) else ""      # said only of those who were in it
            joins_txt = f"; {', '.join(role[b] for b in joined_d)} {'joins' if len(joined_d) == 1 else 'join'} the defence" if plus_one and joined_d else ""
            whoA, whoD = [role[a] for a in Sn], [role[b] for b in Dn]
            size = {1: "one player", 2: "two players", 3: "three players"}.get(k, f"{k} players")
            if tn is None: M._split_at.append({"tm": tm, "name": f"{m.tag[tm]}'s split from {clock(p0)}", "at": {times[i]: (frozenset(Ss[i]), frozenset(Ds[i])) for i in idx}})
            # R-487: a team in two even groups, both along the main flag path (this one forward at the enemy's front door, the other at home), is a push team and a
            # defence team, not a main team and a split ("frontside" and "backside"); in two different areas of the map the non-flag side is the split
            # The door is read phase by phase (his mark, Men v hold 10:40, Classic: "a split through the backdoor not front": the record's door was the front door
            # two of its players had come to minutes before): the enemy's door, or the footmen in front of it, the players of the phase come to first in it, as the
            # record reads its own. Only a phase whose players all start it out in the field comes to a door anew: one that starts with a player already on the
            # enemy's ground (a door, the footmen, the pit or the base) keeps the door it came in by, as does one that comes to no door.
            if all(M._deep(a, int(p0)) in (None, "field") for a in Sp) or (wait is not None and wait[0] < wait[1] and abs(int(p0) - wait[1]) <= S_):      # ... and a defence turned split, told from the turn-off it passed in the field, comes to its door anew
                atd = min((u for a in Sp for u in range(int(p0), int(p1) + 1, S_) if M._deep(a, u) in DOOR_OF), default=None)
                if atd is not None:
                    way = collections.Counter(DOOR_OF[M._deep(a, u)] for a in Sp for u in range(atd, min(atd + JOIN_S, int(p1)) + 1, S_) if M._deep(a, u) in DOOR_OF).most_common(1)[0][0]
            if way == "front door": M._front_told.append((id(x), p0, p1))
            base0 = f"{m.tag[tm]}'s split" + (f" by the {way}" if way else "")      # no door is named where none is read (his words, HC v Team 4:24: '"by the door" means nothing')
            rest = [a for a in st.players[tm] if a not in Sp and M.AL[a][mid] and M.P[a][mid]]
            push_team = k >= 3 and k == len(rest) and way == "front door" and sum(1 for a in rest if M.place_at(a, mid)[1] == st.side.get(tm) and M.place_at(a, mid)[0] in HOMEG) * 2 > len(rest)
            base = f"{m.tag[tm]}'s push team at the front door (its defence team at home)" if push_team else base0
            way_in ="" if tn is not None or pi > 0 or (reach0 is not None and reach0 <= x["t_in"] + S_) else (f"; it crosses at {clock(x['t_in'])} and reaches their base, their footmen or a defender at {clock(reach0)}" if reach0 is not None and reach0 <= p1 else f"; it crosses at {clock(x['t_in'])} and has not reached their base, their footmen or a defender by {clock(p1)}")
            besA = {"npcs_taken": [kind for kind, _ in npcs], "kills": [role[b] for b in killp], "lost": [role[a] for a in lostp], "flag_lead": [K.lead(tm, p0), K.lead(tm, e1)], "deaths_away_from_the_split": [away_a, away_d],
                    "split": [dmg_s, ms], "defence": [dmg_d, md], "main": main, "main_can_kill": main_can, "reached": reach, "phase": [pi + 1, len(phases)], "chased_until": end_chase if last and end_chase > t9 else None}
            besD = {"pit_npcs_lost": [kind for kind, pit in npcs if pit], "other_npcs_lost": [kind for kind, pit in npcs if not pit], "lost": [role[b] for b in killp], "split_killed": [role[a] for a in lostp],
                    "flag_lead": [K.lead(foe, p0), K.lead(foe, e1)], "deaths_away_from_the_split": [away_d, away_a], "split": [dmg_s, ms], "defence": [dmg_d, md], "main": {"own": main["theirs"], "theirs": main["own"]}, "main_can_kill": main_can[::-1], "phase": [pi + 1, len(phases)]}
            elsewhere = {"more of theirs die away from the split than of ours": away_d > away_a, f"flag lead better by {FLAG_GAIN} or more": ga is not None and ga >= FLAG_GAIN}
            kill_or_npc = {"a defender killed": n_kill > 0, "an NPC taken": n_npc > 0}
            kw = dict(size=k, defenders=n, split_damage=dmg_s, defending_monks=md, group="push team" if push_team else "split")
            # R-511: who comes to a split fight and who leaves it are decisions of their own, told beside the fight (his marks on Men v RACK 12:48 and 18:25 and Men v
            # hold 1:09, 5:18 and 6:11, all Classic: "very clear and important collapse (8 monk hammer) on RACK's split; and rack's simultaneous split join (7 monk,
            # hammer)"; "The players are correctly identified in the split, but the collapse and join itself are decision points for the respective teams"; "he
            # leaves defence at 1:09 to rejoin mainteam (giving them player advantage)"). One row a side at each change of the numbers inside a fight that is told
            # once (R-365): defenders who come are a collapse when they make the defence one more than the split was (R-441), else a join; a player who dies has not left
            rec_parts = None                                               # the parts, memberships and changes as told below (`split_defenders`)
            if tn is None and len(_who_parts(parts_of[p0])) > 1:
                parts = _who_parts(parts_of[p0])
                who_in = lambda L, lo, hi, n_: [z for z, _ in collections.Counter(z for i, u in enumerate(times) if lo <= u <= hi for z in L[i]).most_common(n_)]
                memb = [(who_in(Ss, a_, b_, v_[0]), who_in(Ds, a_, b_, v_[1])) for v_, a_, b_ in parts]
                # Round 10, item 5 (Fable Analysis 61's read of the twenty joins; R-429, R-441, R-363, R-365, R-508). Who comes and who goes is read with three
                # faults mended, each where it arises (none is a new cut-off):
                #   back      a player of this fight who stepped off its ground with it and came back is the same fight, not a join or a leave (R-365: the
                #             same two groups engaged wherever it drifts): alive and within reach (FIGHT_LINK) of players of the other side who stepped off the fight with him,
                #             all the while he was off it (Men v HC 9:00, HC v Team 11:34, NwAy v Men 3:30). A player who went off alone and came back
                #             has left and joined (his marks, HC v cope 5:08, "Hammer leaves", correct), and so has one who died and came back from the
                #             base res (RACK v hdm 3:54, correct);
                #   res       a player resurrected where he fell (rising within reach of where he died, in the SPLIT_GAP_S before) is not a join (Book v
                #             hook 15:10, Book's Prot; hold v OG 7:50, OG's Ritualist resed in hold's base);
                #   away      a joiner who is not on the split's ground is not named: a split player not on the enemy's ground nor standing (FIGHT_CLOSE)
                #             with a team mate of the split who is; a defender not on his own side's ground nor within reach of a split player (hook v hold
                #             19:18, hold's Prot at hook's front door; Apes v hold 1:42, Apes' two on their own back footmen)
                def fell_rose(z, a1_):                    # resurrected where he fell, rising in the SPLIT_GAP_S before a1_; his death may be long before (hold v OG 7:50: OG's Ritualist dead from 6:18, resed where he lay at 7:46)
                    if base_res_up(M, z, int(a1_)) is not None: return False      # his last return was the base res, however near it stands him up (RJT v RACK 12:12, RJT's AoB Derv; Men v hold 20:06, hold's Mesmer)
                    for td in st.death_times.get(z, []):
                        if not td <= a1_: continue
                        u0 = max(int(td) - 1, 0)
                        r = next((u for u in range(int(td) + 1, min(int(a1_), T) + 1) if M.AL[z][u] and M.P[z][u]), None)
                        if r is not None and a1_ - SPLIT_GAP_S <= r and M.P[z][u0] and d(M.P[z][u0], M.P[z][r]) < FIGHT_LINK: return True
                    return False
                def back_from(z, sd, j):                  # he was on this side of the fight in an earlier part and is back in part j: the reason, or None
                    i = next((i for i in range(j - 2, -1, -1) if z in memb[i][sd]), None)
                    if i is None or z in memb[j - 1][sd]: return None
                    t_off, t_back = parts[i][2], parts[j][1]
                    if fell_rose(z, t_back): return "res"
                    opp = [o for o in memb[i][1 - sd] if all(o not in memb[h][1 - sd] for h in range(i + 1, j))]      # the other side's players who stepped off with him
                    if all(M.AL[z][u] and M.P[z][u] and any(M.AL[o][u] and M.P[o][u] and d(M.P[z][u], M.P[o][u]) < FIGHT_LINK for o in opp)
                           for u in range(int(t_off), int(t_back) + 1, S_)): return "back"
                    return None
                # Round 10, item 5 re-read on item 1 (r10-b-four.md section 3): who came is who is in the split's fight. A joiner whom the engine's own
                # groups (`fights`, at the even second, as item 1 reads the defenders in the split's fight) hold in another fight at the start of his stay
                # (a group with a player of the other team and none of this fight's players as it stood before the change), and who in all this part of
                # the fight never comes into a group with them or within reach of them (FIGHT_LINK), has not joined it, wherever he stands (NwAy v Men 3:30:
                # NwAy's Dervish at Men's front footmen and Men's 7 Monk on him, a one against one 8,000 from the split at the back door, were counted in
                # by the ground they stood on). Two who fight each other on the way and reach it have come to it (his mark on Men v RACK 12:48, Classic: a
                # collapse and a join whose players trade blows on the walk in). The ground stays: a player who comes onto their ground for the split and
                # fights nobody else has joined it, near the fight or not (his mark, Classic and correct, Men v NwAy 13:28: NwAy's AoB Derv and Stand Mes
                # join the split at Men's back door while its Dervish is in Men's pit, f1-c19f-30)
                def other_fight(z, j, u0, u9, extra=()):
                    fight = (set(memb[j - 1][0]) | set(memb[j - 1][1]) | set(extra)) - {z}
                    up_ = lambda a, u: bool(M.AL[a][u]) and bool(M.P[a][u])
                    def in_(u):
                        if not up_(z, u): return True
                        return any(z in g and g & fight for g in (f["ids"][1] | f["ids"][2] for f in M.fights(u))) or any(up_(o, u) and d(M.P[z][u], M.P[o][u]) < FIGHT_LINK for o in fight)
                    u0 = min(int(u0), T) - min(int(u0), T) % S_
                    held = any(z in f["ids"][m.team(z)] and f["ids"][3 - m.team(z)] and not ((f["ids"][1] | f["ids"][2]) & fight)
                               for u in range(u0, min(u0 + JOIN_S, T) + 1, S_) for f in M.fights(u))
                    return held and not any(in_(u) for u in range(u0, min(int(u9), T) + 1, S_))
                # Round 10, item 5's mend, step 2 A (Fable Analysis 73's batch read 11b; R-1124 (2) and (3): "strung out at one door ... is one split, though its
                # players are out of casting range of each other", "a player is on the split from when he arrives"; his mark f1-c19f-30): a split-side joiner who,
                # in the part he arrives in, stands at the split's own door or its footmen, or in the enemy's pit or base having last passed that door, is not
                # "held in another fight" (Book v Crew 13:50, hdm v Men 24:08, hold v OG 20:50, NwAy v Men 21:22), and when a defender is tested he counts among
                # this fight's players. An exemption inside B4's test only: a split player at the other door, in the field or on his own side is read as B4 reads him
                def door_at(z, u):                         # the enemy's door a player stands by: at it or its footmen, or in the pit or base by its lane
                    if not (M.AL[z][u] and M.P[z][u]): return None
                    dp = M._deep(z, u)
                    if not dp or dp == "field": return None
                    if dp in ("pit", "base") and M.lane(z, u): return M.lane(z, u) + " door"
                    return DOOR_OF.get(dp)
                def by_door(z, u0, u9, doors=None, with_=None):          # with_: he reaches it where a team mate of the split then stands by the same door
                    doors = {way} if doors is None else doors
                    if not any(doors): return False
                    return any(door_at(z, u) in doors and (with_ is None or any(a != z and door_at(a, u) == door_at(z, u) for a in with_))
                               for u in range(min(int(u0), T) - min(int(u0), T) % S_, min(int(u9), T) + 1, S_))
                def away(z, sd, j, u0):                   # a joiner not on the split's ground at any reading of his first JOIN_S on it
                    def there(u):
                        if not (M.AL[z][u] and M.P[z][u]): return True
                        if sd == 0:
                            return M._deep(z, u) is not None or any(b != z and M.AL[b][u] and M.P[b][u] and M._deep(b, u) is not None and d(M.P[z][u], M.P[b][u]) < FIGHT_LINK for b in memb[j][0])
                        return M.place_at(z, u)[1] == own_d or any(M.AL[a][u] and M.P[a][u] and d(M.P[z][u], M.P[a][u]) < FIGHT_LINK for a in memb[j][0])
                    u0 = min(int(u0), T) - min(int(u0), T) % S_
                    return not any(there(u) for u in range(u0, min(u0 + JOIN_S, T) + 1, S_))
                ch = []
                for q in range(1, len(parts)):
                    (k0, n0), a0, b0 = parts[q - 1]; (k1, n1), a1, b1 = parts[q]
                    S0, D0 = list(memb[q - 1][0]), list(memb[q - 1][1])
                    S1, D1 = list(memb[q][0]), list(memb[q][1])
                    died = lambda z, a1=a1: any(a1 - JOIN_S <= td <= a1 + S_ for td in st.death_times.get(z, []))
                    why = {}
                    byd = {z for z in S1 if z not in S0 and by_door(z, a1, b1)}
                    # batch read 12, section 5 (R-1124 (3), "a player is on the split from when he arrives"; his mark f1-c19f-10, "8 Monk, Mes/A (NwAy) join the
                    # split at 6:10", correct): a split joiner told at a change who reaches the split's own door inside that part, the record's door or the
                    # door its players stand by in the part before, while a team mate of it stands by that door, is of the split from the told second: the ground test (`away`) is not applied to him
                    # (Men v NwAy 6:10: NwAy's Mes/A at home at 6:10, at Men's back door from 6:30, where the Dervish and 8 Monk stand; not Book v hook 15:10, where Book's Dervish 2
                    # reaches hook's front door at 15:36 with none of the split there: batch read 12's new split, item 3's)
                    own_doors = {way} | {door_at(a, u) for a in S0 for u in range(min(int(a0), T) - min(int(a0), T) % S_, min(int(b0), T) + 1, S_)}
                    own_doors.discard(None)
                    byg = {z for z in S1 if z not in S0 and by_door(z, a1, b1, own_doors, S1)}
                    for sd, (L0, L1) in enumerate(((S0, S1), (D0, D1))):
                        for z in [z for z in L1 if z not in L0]:
                            r_ = back_from(z, sd, q) or ("res" if fell_rose(z, a1) else None) or ("away" if (away(z, sd, q, a1) and not (sd == 0 and z in byg)) or (not (sd == 0 and z in byd) and other_fight(z, q, a1, b1, byd if sd == 1 else ())) else None)
                            if r_ is None: continue
                            why[(sd, z)] = r_
                            if r_ == "away": L1.remove(z); memb[q][sd].remove(z)      # not of this part of the fight either: the next change does not see him leave it
                            else: L0.append(z)                  # he was of the fight before: it stood with him
                    # ... and a player who steps off with the fight and comes back has not left it either
                    gone_back = lambda z, sd: any(z in memb[j][sd] and back_from(z, sd, j) == "back" for j in range(q + 1, len(parts)) if z not in memb[j - 1][sd])
                    came_s, came_d = [z for z in S1 if z not in S0], [z for z in D1 if z not in D0]
                    left_s = [z for z in S0 if z not in S1 and not died(z) and not gone_back(z, 0)]
                    left_d = [z for z in D0 if z not in D1 and not died(z) and not gone_back(z, 1)]
                    near_ = {z: turn_of_add(z, a1, S0 or S1) for z in came_s + came_d}      # when each began to come nearer; how he comes is read from it, and his turn (`pt`) is when he left his team for it
                    pt = {z: left_team(M, z, a1, S0 or S1, near_[z], S1 if z in S1 else D1) for z in near_}
                    ch.append(dict(q=q, a1=a1, b1=b1, pt=pt, near=near_, k0=len(S0), n0=len(D0), k1=len(S1), n1=len(D1), mk0=len(memb[q - 1][0]), mn0=len(memb[q - 1][1]),      # mk0, mn0: the part before as its membership stood (no one counted in it who rose or came back after it)
                                    came_s=came_s, came_d=came_d, left_s=left_s, left_d=left_d, why=why,
                                   ts=min((pt[z] for z in came_s if pt[z] is not None), default=None) if came_s else None,
                                   td=min((pt[z] for z in came_d if pt[z] is not None), default=None) if came_d else None))
                # Who turned first (Fable Analysis 61's rule for item 5; his mark on Men v RACK 12:48, f1-45cf-missed-2: "very clear and important collapse (8 monk
                # hammer) on RACK's split; and rack's simultaneous split join (7 monk, hammer)"): where both sides add within JOIN_S of each other, the earlier add
                # is judged against the other side as it stood before either add, and the later one against the other side with the earlier add in it; a turn
                # not read is taken at the arrival. Then R-429 and R-441 as they are: a defence one more than the split is a collapse, an even one a join
                for c in ch:
                    c["as"] = {z: comes_as(M, foe, z, c["a1"], c["near"][z], runs) for z in c["came_d"]}
                    c["k_judge"], c["n_judge"], c["first"] = c["k1"], c["n0"] + len(c["came_d"]) - len(c["left_d"]), None
                    if c["came_d"]:
                        td = c["td"] if c["td"] is not None else c["a1"]
                        for o in ch:
                            if not o["came_s"] or abs(o["a1"] - c["a1"]) > JOIN_S: continue
                            ts = o["ts"] if o["ts"] is not None else o["a1"]
                            if o["q"] <= c["q"] and ts >= td: c["k_judge"] -= len(o["came_s"]); c["first"] = "defence" if ts > td else "same"
                            elif o["q"] > c["q"] and ts < td: c["k_judge"] += len(o["came_s"]); c["first"] = "split"
                            elif o["q"] <= c["q"]: c["first"] = "split"
                        c["n_judge"] = c["n1"]
                        # step 2 C (batch read 11b; R-441, R-511 "the split as it then stands"): the split as it stood at his turn second counts the split
                        # players who leave in this change but were still on the fight then (Book v hook 15:38: hook's Ritualist turned for two, a join)
                        last_on = lambda z: max((times[j] for j in range(len(times)) if times[j] <= c["a1"] and z in Ss[j]), default=None)
                        # a defender already read on the fight had turned by then: his turn second is no later than the first reading of his unbroken stay on
                        # it up to the change (Book v hook 15:38: hook's Ritualist on the fight from 15:36 with Book's four, his turn read at 15:38)
                        def on_from(z):
                            u_ = None
                            for j in range(len(times) - 1, -1, -1):
                                if times[j] > c["a1"]: continue
                                if z in Ds[j] and times[j] >= c["a1"] - JOIN_S: u_ = times[j]
                                else: break
                            return u_
                        t_at = min([td] + [v for z in c["came_d"] for v in [on_from(z)] if v is not None])
                        c["k_judge"] += sum(1 for z in c["left_s"] if last_on(z) is not None and last_on(z) >= t_at)
                    # one more than the split as it stood when they turned (R-441, NwAy v Men 11:50: a defender who comes as a split player joins, 3 v 3 to 4 v 4, has
                    # joined). The whole defence is counted, those who join whatever the numbers with it (R-1202, "he is counted with them"), and one of those who came has to
                    # be a collapser (`comes_as`)
                    c["collapse"] = any(v in COMES_TO_COLLAPSE for v in c["as"].values()) and c["n_judge"] >= c["k_judge"] + 1
                    if c["came_s"]:
                        ts = c["ts"] if c["ts"] is not None else c["a1"]
                        for o in ch:
                            if not o["came_d"] or abs(o["a1"] - c["a1"]) > JOIN_S: continue
                            td = o["td"] if o["td"] is not None else o["a1"]
                            if o["q"] == c["q"]: continue
                            if o["q"] < c["q"] and td > ts: c["n_judge"] -= len(o["came_d"])
                            elif o["q"] > c["q"] and td < ts: c["n_judge"] += len(o["came_d"])
                        if not c["came_d"]: c["first"] = c["first"] or next(("defence" if (o["td"] if o["td"] is not None else o["a1"]) < ts else "split" if (o["td"] if o["td"] is not None else o["a1"]) > ts else "same"
                                                                         for o in ch if o["came_d"] and o is not c and abs(o["a1"] - c["a1"]) <= JOIN_S), None)
                    if c["came_d"] and c["came_s"] and c["first"] in ("defence", "same"): c["n_judge_s"] = c["n1"]      # the split's add then meets the defence with its add in
                    elif c["came_d"] and c["came_s"]: c["n_judge_s"] = c["n0"] - len(c["left_d"])
                M._split_changes = getattr(M, "_split_changes", []) + [{"tm": tm, "of": int(p0), "at": int(c["a1"]), "k": [c["k0"], c["k1"]], "n": [c["n0"], c["n1"]],
                                                                       "came_s": [role[z] for z in c["came_s"]], "came_d": [role[z] for z in c["came_d"]], "left_s": [role[z] for z in c["left_s"]], "left_d": [role[z] for z in c["left_d"]],
                                                                       "why": {("split " if sd == 0 else "defence ") + role[z]: r_ for (sd, z), r_ in c["why"].items()},
                                                                       "turn_s": c["ts"], "turn_d": c["td"], "turns": {role[z]: t_ for z, t_ in c["pt"].items()}, "first": c["first"], "judged": [c["k_judge"], c["n_judge"]]} for c in ch]
                # the fight row's numbers along the way, by the same count as its change rows: each part's membership as it stood (a player who rose
                # where he fell after it is not counted in it: Men v NwAy 13:28, f1-c19f-30, "1 v 1 from 12:44"), the last as the last change left it
                # ... and they stop when all its players have left: a change after which nobody of the split is on it ends its numbers (item 3's rule, a split
                # ends when its players leave; builder B9, co-ordinator's call on batch read 14 s4: push v True 15:56, True's four walk home at 18:38 and the
                # part after is another fight, True's Monk 4 alone at push's front door, so "4 v 1 from 17:58" is the last, not "0 v 0 from 18:38")
                stop = next((i for i, c in enumerate(ch) if not c["k1"]), None)
                along_m[p0] = along_txt([(c["mk0"], c["mn0"], parts[c["q"] - 1][1]) for c in ch[:stop + 1]] if stop is not None else
                                        [(c["mk0"], c["mn0"], parts[c["q"] - 1][1]) for c in ch] + [(ch[-1]["k1"], ch[-1]["n1"], parts[-1][1])] if ch else [])
                rec_parts = (parts, memb, ch, stop)
                for c in ch:
                    q, a1, b1 = c["q"], c["a1"], c["b1"]
                    k0, n0, k1, n1 = c["k0"], c["n0"], c["k1"], c["n1"]
                    (rk0, rn0), (rk1, rn1) = parts[q - 1][0], parts[q][0]      # the numbers as read, told in the row; the players named are those who truly came or went
                    came_s, came_d, left_s, left_d = c["came_s"], c["came_d"], c["left_s"], c["left_d"]
                    c1 = min(b1 + 4, T)
                    lost_c, kill_c = sum(1 for td, _ in dA if a1 <= td <= c1), sum(1 for td, _ in dD if a1 <= td <= c1)
                    pit_c = sum(1 for td, _, pit in npc_ev if pit and a1 <= td <= c1)
                    npc_c = sum(1 for td, _, _ in npc_ev if a1 <= td <= c1)
                    nums = f"{c['mk0']} v {c['mn0']} becomes {k1} v {n1}"      # step 2 D (batch read 11b): one count, the membership, not the numbers as read
                    names = lambda L: ", ".join(role[z] for z in L)
                    kwc = dict(size=k1, defenders=n1, group="split", change=True, of=[tm, int(p0)], at=int(a1))      # of: the split it belongs to (its team, and the start of the fight as told): each change is a decision of its own in the data (R-514), shown in the split's row
                    order = c["first"] is not None
                    tt = lambda o, f: o[f] if o[f] is not None else o["a1"]          # a turn not read is taken at the arrival
                    other = lambda f, g: min((tt(o, f) for o in ch if o[g] and abs(o["a1"] - a1) <= JOIN_S), default=None)
                    came_d = [z for z in came_d if not any(f0 <= a1 <= f9 and z in nm for f0, f9, nm in fc_names)]      # step 2 B: told with the full collapse, not again
                    if came_d:
                        kj, nj = c["k_judge"], c["n_judge"]
                        hit_ = [z for z in came_d if c["as"][z] in COMES_TO_COLLAPSE] if c["collapse"] else []      # only those who collapse bear the name; those who come with them and join are told as joining (R-1202), in a row of their own (R-514)
                        tw = (f"; {m.tag[foe]} turned at {clock(tt(c, 'td'))}, {m.tag[tm]} at {clock(other('ts', 'came_s'))}: {nj} against the split's {kj} as it stood when {m.tag[foe]} turned") if order else ""
                        for col, zs in ((True, hit_), (False, [z for z in came_d if z not in hit_])):
                            if not zs: continue
                            out.append(_play(M, "split", "defender", foe, a1, c1, [role[z] for z in zs],
                                             f"{m.tag[foe]}: {names(zs)} {('collapses on' if len(zs) == 1 else 'collapse on') if col else ('joins the defence against' if len(zs) == 1 else 'join the defence against')} {base} at {clock(a1)}: {nums}" + (f", as {names(came_s)} {'joins' if len(came_s) == 1 else 'join'} the split" if came_s else "") + tw,
                                             "Kill a split player before going back (what it cost at the main fight and in flags is beside it)" if col else "Hold it even or better: lose no pit NPC and no more players than the split does",
                                             {"a split player dies after they come": lost_c > 0} if col else {"no pit NPC lost": pit_c == 0, "no more defenders die than split players": kill_c <= lost_c},
                                             beside={"flag_lead": [K.lead(foe, a1), K.lead(foe, c1)]}, ruled=col, call="collapse" if col else "join", **kwc,
                                             **({"turned": {"own": tt(c, "td"), "other": other("ts", "came_s"), "first": c["first"], "judged": [kj, nj]}} if order else {})))
                    if came_s:
                        ns = c.get("n_judge_s", c["n_judge"])
                        tw = (f"; {m.tag[tm]} turned at {clock(tt(c, 'ts'))}, {m.tag[foe]} at {clock(other('td', 'came_d'))}: against {ns} defending as it stood when {m.tag[tm]} turned") if order else ""
                        out.append(_play(M, "split", "attacker", tm, a1, c1, [role[z] for z in came_s],
                                         f"{m.tag[tm]}: {names(came_s)} {'joins' if len(came_s) == 1 else 'join'} {base} at {clock(a1)}: {nums}" + (f", as {names(came_d)} {'comes' if len(came_d) == 1 else 'come'} to defend it" if came_d else "") + tw,
                                         "Kill or take NPCs with the players added", {}, any_of={"a defender killed": kill_c > 0, "an NPC taken": npc_c > 0},
                                         beside={"flag_lead": [K.lead(tm, a1), K.lead(tm, c1)]}, ruled=False, answer="join", **kwc,
                                         **({"turned": {"own": tt(c, "ts"), "other": other("td", "came_d"), "first": c["first"], "judged": [k1, ns]}} if order else {})))
                    if left_d:
                        out.append(_play(M, "split", "defender", foe, a1, c1, [role[z] for z in left_d],
                                         f"{m.tag[foe]}: {names(left_d)} {'leaves' if len(left_d) == 1 else 'leave'} the defence against {base} at {clock(a1)}: {nums}",
                                         "Gain at the main fight with the player back, and lose no pit NPC for it", {"no pit NPC lost": pit_c == 0},
                                         any_of={"more of theirs die away from the split than of ours": K.died(tm, a1, c1) - lost_c > K.died(foe, a1, c1) - kill_c, f"flag lead better by {FLAG_GAIN} or more": (K.gain(foe, a1, c1) or 0) >= FLAG_GAIN},
                                         beside={"flag_lead": [K.lead(foe, a1), K.lead(foe, c1)]}, ruled=False, call="leave", **kwc))
                    if left_s:
                        out.append(_play(M, "split", "attacker", tm, a1, c1, [role[z] for z in left_s],
                                         f"{m.tag[tm]}: {names(left_s)} {'leaves' if len(left_s) == 1 else 'leave'} {base} at {clock(a1)}: {nums}",
                                         "Gain at the main fight with the player back", {},
                                         any_of={"more of theirs die away from the split than of ours": K.died(foe, a1, c1) - kill_c > K.died(tm, a1, c1) - lost_c, f"flag lead better by {FLAG_GAIN} or more": (K.gain(tm, a1, c1) or 0) >= FLAG_GAIN},
                                         beside={"flag_lead": [K.lead(tm, a1), K.lead(tm, c1)]}, ruled=False, answer="leave", **kwc))
            # the fight row is written after its changes are read: its numbers along the way are the membership's (step 2 D, below)
            scen_a = f"{base}: {size} ({', '.join(whoA)}) against {n} defending" + (f" ({', '.join(whoD)})" if n else "") + along(p0)
            scen_a += joins_txt + way_in
            if tn is not None: scen_a = f"{base}: {size} ({', '.join(whoA)}); {m.tag[foe]} turns on it from {clock(tn['t0'])} with {n} ({', '.join(whoD)})" + ("" if tn["reached"] else ", and does not reach it")
            # the attacker's job, set by the answer it meets (R-428)
            if full or collapse:
                ans = "met by a full collapse" if full else "collapsed on"
                # R-523 (his answer of 2026-11-18, "Yes", as R-517 for a split a player down): a split that is collapsed on has drawn players off the main fight, and has done its
                # job when it loses nobody; what its team gained elsewhere meanwhile is the main team's to answer for, and is kept beside the row
                out.append(_play(M, "split", "attacker", tm, p0, e1, whoA, scen_a + ("" if tn is not None else "; the whole team turns on it" if full else f"; {', '.join(role[b] for b in came)} collapse{from_}"),
                                 "Survive the collapse and lose nobody (what the team gained elsewhere meanwhile is beside it)", {"nobody on the split dies": n_lost == 0}, beside=dict(besA, gained_elsewhere=elsewhere), answer=ans, **kw))
            elif n == 0: out.append(_play(M, "split", "attacker", tm, p0, e1, whoA, scen_a, "Take NPCs", {"an NPC taken": n_npc > 0}, beside=besA, answer="undefended", **kw))
            # R-517 (his answer of 2026-11-17, from R-512: a split holding more defenders than its own number "is ALREADY ACCOMPLISHING THEIR GOAL. They are keeping 4 people occupied
            # without dying, providing a player advantage elsewhere on the map"): its job is met by holding them there and losing nobody. What its team made of the extra player
            # elsewhere is the main team's to answer for (its numbers row), and is kept beside this one, not in its test: a test covers only what the players of the play control
            elif k < n: out.append(_play(M, "split", "attacker", tm, p0, e1, whoA, scen_a, "Hold more defenders there than its own number and lose nobody (what the team made of the extra player elsewhere is beside it)",
                                         {"nobody on the split dies": n_lost == 0}, beside=dict(besA, gained_elsewhere=elsewhere), answer="a player or more down", **kw))
            elif k == 1 and n == 1 and md == 1: out.append(_play(M, "split", "attacker", tm, p0, e1, whoA, scen_a, "Hold the monk there; the main team's job is to kill", {"the split player survives": n_lost == 0}, beside=besA, answer="1 v 1, defended by a monk", **kw))
            elif kills: out.append(_play(M, "split", "attacker", tm, p0, e1, whoA, scen_a, "Kill or take NPCs" if k > n else "Take NPCs or kills", {}, any_of=kill_or_npc, beside=besA,
                                            answer="1 v 1, the defender not a monk" if k == 1 else "a player or more up" if k > n else "even", **kw))
            else: out.append(_play(M, "split", "attacker", tm, p0, e1, whoA, scen_a + f"; {dmg_s} damage against {md} monks", "Hold the monks there and lose nobody; NPCs are a bonus (a kill is not expected of it)",
                                   {"nobody on the split dies": n_lost == 0}, beside=besA, ruled=False, answer="held by monks", **kw))
            at_main = lambda own, theirs: f"; at the main fight {main[own][0]} damage against {main[theirs][1]} monk{'s' if main[theirs][1] != 1 else ''}, and theirs {main[theirs][0]} against {main[own][1]}"
            if not (full or collapse) and n and main_kills:
                out.append(_play(M, "split", "attacker's main team", tm, p0, e1, [], scen_a + at_main("own", "theirs"),
                                 "Kill at the main fight: " + ("they have no monk there" if no_monk[0] else "its damage can kill against their monks there, and theirs cannot"), {"more of theirs die away from the split than of ours": away_d > away_a}, beside=besA, answer="the main fight can kill", **kw))
            # the defender's side
            scen_d = (f"{m.tag[foe]} against {base}: {n} ({', '.join(whoD)}) against {size}" if n else f"{m.tag[foe]} against {base}: nobody against {size}") + along(p0)
            scen_d += joins_txt + way_in
            if tn is not None: scen_d = f"{m.tag[foe]} against {base}: {n} turn for it from {clock(tn['t0'])} ({', '.join(whoD)}) against {size}" + ("" if tn["reached"] else "; they do not reach it")
            pit_ok = {"no pit NPC lost": n_pit == 0}
            if full:
                out.append(_play(M, "split", "defender", foe, p0, e1, whoD, scen_d + ": full collapse", "Kill the split or drive it out (the flags it costs are beside it)", {},
                                 any_of={"a split player dies": n_lost > 0, "the split is gone within the visit": last and short}, beside=besD, call="full collapse", **kw))
            elif collapse:
                rows = [tl[u][foe]["main"] for u in range(p0, p1 + 1, S_) if tl[u][foe]["main"]]
                out.append(_play(M, "split", "defender", foe, p0, e1, [role[b] for b in came], scen_d + f": collapse by {', '.join(role[b] for b in came)}{from_}",
                                 "Kill a split player before going back (what it cost at the main fight and in flags is beside it)", {"a split player dies during the collapse": n_lost > 0},
                                 beside=dict(besD, visit_s=p1 - p0, main_net=sum(r[0] - r[1] for r in rows) * S_), call="collapse", **kw))
            elif n == 0:
                out.append(_play(M, "split", "defender", foe, p0, e1, [], scen_d, "Win elsewhere before the split costs more than it gains", {},
                                 any_of={"more of theirs die away from the split than of ours": away_a > away_d, f"flag lead better by {FLAG_GAIN} or more": gd is not None and gd >= FLAG_GAIN}, beside=besD, ruled=False, call="no answer", **kw))
            elif n < k:
                out.append(_play(M, "split", "defender", foe, p0, e1, whoD, scen_d, "Delay: keep the split off the pit NPCs and stay alive", dict(pit_ok, **{"no defender dies": n_kill == 0}), beside=besD, call="one defender" if n == 1 else "a player down", **kw))
            elif n == k:
                out.append(_play(M, "split", "defender", foe, p0, e1, whoD, scen_d, "Hold it even: lose no pit NPC and no more players than the split does", dict(pit_ok, **{"no more defenders die than split players": n_kill <= n_lost}), beside=besD, call="mirror", **kw))
            else:
                out.append(_play(M, "split", "defender", foe, p0, e1, whoD, scen_d, "Kill it or drive it out with the extra player, and lose no pit NPC for it", pit_ok,
                                 any_of={"a split player dies": n_lost > 0, "the split is gone within the visit": last and short}, beside=besD, call="add one", **kw))
            if not (full or collapse) and n and main_killed:               # the same job from the defenders' side (R-457)
                out.append(_play(M, "split", "defender's main team", foe, p0, e1, [], scen_d + at_main("theirs", "own"),
                                 "Kill at the main fight: " + ("they have no monk there" if no_monk[1] else "its damage can kill against their monks there, and theirs cannot"), {"more of theirs die away from the split than of ours": away_a > away_d}, beside=besD, call="the main fight can kill", **kw))
            if n >= 1 and not collapse:                                    # a defender part-running his flag: the lone defender of R-430, and one of several (R-535: meow v One 7:03, the 8 Monk, one of three; the job is R-430's, Claude's reading for more than one defender, his to confirm)
                lone = k == 1 and n == 1
                def scen_p(b):                                             # R9-1c (the co-ordinator, R-899): a part-run's sentence names the carrier alone (p2-10, R-536; f1-3d0f-13); its figures are read from main's list as before
                    who_ = f"{n} ({role[b]})" if lone else f"{n}"
                    if tn is not None: return f"{m.tag[foe]} against {base}: {who_} turn for it from {clock(tn['t0'])} against {size}" + ("" if tn["reached"] else "; they do not reach it")
                    return f"{m.tag[foe]} against {base}: {who_} against {size}" + along(p0) + way_in
                for b in Dp:
                    carried = sum(S_ for u in range(max(p0 - JOIN_S, 0), p1 + 1, S_) if (M.carrying(b, u) if lone else M.part_run_at(b, u)))      # from when he got there: he counts as the defender only JOIN_S later (review key s1-28); one of several defenders, only a part-run carry (`part_run_at`)
                    if carried >= 6:
                        out.append(_play(M, "split", "defender", foe, p0, e1, [role[b]], scen_p(b) + (f": the lone defender carries his flag for {carried} s" if lone else f": {role[b]} carries his flag for {carried} s while defending"), "Gain a slight flag advantage while losing no pit NPC and not dying",
                                         dict(pit_ok, **{f"flag lead better by {PART_RUN_GAIN} or more": gd is not None and gd >= PART_RUN_GAIN, "the defender does not die": n_kill == 0}), beside=dict(besD, carried_s=carried), ruled=lone, call="part-run", **kw))
            M._split_fights.append(dict(tm=tm, id=srec["id"], t_in=int(x["t_in"]), p0=int(p0), p1=int(p1), name=base, times=times, Ss=Ss, mates=mates, S=Sn, D=Dn, parts=rec_parts, fc_names=fc_names, waits=waits, Ds=Ds,
                                        call="full collapse" if full else "collapse" if collapse else "defended" if n else "nobody", came=came if collapse else [],
                                        turns={b: turn_of_add(b, p0, s0_) if full else left_team(M, b, p0, s0_, turn_of_add(b, p0, s0_), Dp) for b in (Dn if full else as_ if plus_one else ())}, **{"as": as_ if plus_one else {}}))
            if tn is None: prevD = set(Dp) | (set(rec_parts[1][-1][1]) if rec_parts else set())      # those told as defending in it or at its end
            if len(out) > mark and first_pi is None: first_pi = pi
            for q_ in out[mark:]:
                q_["split"] = srec
                if pi == first_pi and not q_.get("change"):
                    if q_["tm"] not in at_told: at_told[q_["tm"]] = _at_told(q_["tm"])
                    q_["at_told"] = at_told[q_["tm"]]
    return out


# ---- a numbers difference in the main team's fight (R-431, gaps 4, 5 and 7)
NUMBERS_TRACK_S = (0, 15, 20, 30, 60)  # where each main team stands at these seconds of a numbers situation, so that a call can be read at a fixed early second (20 and 60 s are his, R-556)
HARD_RES_DEAD_S = 3                    # a player back up sooner than this was not dead in the fight (a death and a reading of him alive a second apart)


def _hard_res(M):
    """Every resurrection in the fight, by team: [second, player] for a player who is alive again away from the base res (R-552: a res signet, Death Pact Signet
    and the like; "if a res gets off, a numbers advantage from kills is pretty much over"). The replay records no resurrection: it is read from a dead player alive
    again more than 3 s off the two-minute base res (on four games, 21 such returns all stood by their corpse and 40 of 42 at the base res did not)."""
    if getattr(M, "_hres", None) is None:
        out = {tm: [] for tm in M.st.teams}
        for tm in M.st.teams:
            for a in M.st.players[tm]:
                for td in M.st.death_times.get(a, []):
                    u = min(int(td) + 1, M.T)
                    while u <= M.T and not M.AL[a][u]: u += 1
                    if u > M.T or u - td < HARD_RES_DEAD_S: continue
                    if min(M.st.res_phase(u), RES_EVERY - M.st.res_phase(u)) > 3: out[tm].append([u, a])
        M._hres = {tm: sorted(v) for tm, v in out.items()}
    return M._hres


def _numbers_at(M, tm, t, e):
    """What a numbers situation is read from and judged by (the numbers family, stage 1; R-550 to R-552), at the second it is told: the position and the fixed
    60, 90 and 180 s record, as on a flag play (cases.py), with the position 60 s before; its clock (when the numbers arose and ended, the base res, each side's
    dead, and every resurrection in the fight over the next three minutes); and where each main team stands at fixed seconds, with any runner of ours gone by
    then, so that the call can be read early and not from the whole situation (a team that pushes up over a minute is mostly a team that is already winning).
    Nothing here changes what the play is, its job or its test."""
    T, st, foe = M.T, M.st, 3 - tm
    u = min(t, T)
    kw = {"state": M._state(tm, u), "after": M.consequence(tm, u, FLAG_AFTER_S), "followed": _followed(M, tm, u)}
    b_ = u - FLAG_BEFORE_S
    kw["before"] = None if b_ < 0 else {"state": M._state(tm, b_), "after": M.consequence(tm, b_, (FLAG_BEFORE_S,))[str(FLAG_BEFORE_S)]}
    dead = lambda k: sum(1 for a in st.players[k] if not M.AL[a][u])
    res = sorted([v - u, "own" if k == tm else "theirs", M.m.roles[a]] for k in st.teams for v, a in _hard_res(M)[k] if u < v <= u + 180)
    kw["clock"] = {"arose": int(e["start"]), "end": int(e["last"]), "res_in": int(st.next_res(u) - u), "dead": [dead(tm), dead(foe)], "hard_res": res}
    step = lambda k, v: M._main_step(k, v - v % SPLIT_STEP)[0] if v <= T else None
    runs = [int(f_.get("off", f_["s0"])) for f_ in _flag_rows(M) if f_["tm"] == tm]
    kw["track"] = {"at": list(NUMBERS_TRACK_S), "steps": [[step(tm, u + h), step(foe, u + h)] for h in NUMBERS_TRACK_S],
                   "runner_out": [any(u < r <= u + h for r in runs) for h in NUMBERS_TRACK_S]}
    # ... and the splits out at those seconds (the split family's other half, R-558: the main fight while a split is out), so that sending more on a split and
    # collapsing on one can be read at the same fixed second as the rest of the call: [players on a split of ours, their defenders on it, players on a split of
    # theirs, our defenders on it], from who each told split counts second by second (`M._split_at`, set by `split_plays`, which runs before this; a collapse
    # from the turn is not in it, so a whole team's turn shows in the main team's step and not here)
    def splits_at(v):
        v -= v % SPLIT_STEP
        own = [sp["at"][v] for sp in getattr(M, "_split_at", None) or [] if sp["tm"] == tm and v in sp["at"]]
        th = [sp["at"][v] for sp in getattr(M, "_split_at", None) or [] if sp["tm"] == foe and v in sp["at"]]
        return [len(set().union(*[s_ for s_, _ in own])) if own else 0, len(set().union(*[d_ for _, d_ in own])) if own else 0,
                len(set().union(*[s_ for s_, _ in th])) if th else 0, len(set().union(*[d_ for _, d_ in th])) if th else 0]
    kw["track"]["splits"] = [splits_at(u + h) if u + h <= T else None for h in NUMBERS_TRACK_S]
    return kw


def numbers_plays(M, K, trig, recs, pinned_at):
    out, T, st = [], M.T, M.st
    M._numbers_told = []                                                 # the numbers stretches that are told as plays (the self-check, R-488)
    f1 = collections.defaultdict(list)
    for x in recs:
        if x["family"] == 1: f1[x["tm"]].append(x["t"])
    for g, x in zip(trig, recs):
        if x["family"] != 3: continue
        tm, foe, t, e = x["tm"], 3 - x["tm"], x["t"], g["refs"][0]
        side, src, c = x["scenario"]["parts"]["side"], x["scenario"]["parts"]["source"], x["call"]["key"]
        cut = x["scenario"]["parts"]["source_cut"]                        # what is told and for how long it is judged asks the short side's own reason; the words and the job have R-1228's (`Moments._reasons_told`)
        if cut == "runner away" and x["scenario"]["parts"]["runners"] and any(abs(u - t) <= READ_TO for u in f1[tm]):      # (only where its runners are the whole of it, over every count: RACK v chic 7:28 is short for three minutes with its runner counted back in)
            x["merged"] = "the flag decision"                             # R-431: the consequence of the flag decision, not a second one
            continue
        # a numbers difference of JOIN_S or less that comes from players being elsewhere, and not from a kill, is not told (R-585: his "(a)" to "Stop telling every
        # numbers difference of 12 s or less that comes from players being elsewhere. Numbers from a kill are untouched"; none of the seventeen such rows he had
        # graded was Classic). A runner away is the flag decision's (R-431) and is left to it
        # (asked of the whole difference as of the first count told: Book v Crew 5:08, R-583; and a count made by a death is a kill's, so it is told)
        if {cut, x["scenario"]["parts"]["source_whole"]} & {"split elsewhere", "on the way"} and e["last"] - e["start"] <= JOIN_S and not any(r["death"] for r in e["counts"]):
            x["merged"] = "a brief difference"
            continue
        if pinned_at(tm, t): continue
        # main teams standing off with little or no damage traded are not a fight (R-405, `standoffs`), so the numbers of one are no numbers advantage: every second
        # of this stretch its players stand in a stand-off (his marks, Men v Crew 14:24, No decision: "no numbers disadvantage ... basically no fighting")
        if all(M.standoff_at(e["at"][u], u) for u in e["at"]):
            x["merged"] = "a stand-off"
            continue
        # a fight is told once: where the players of one side in this fight are a split, from its first reading to its last, it is that split's fight and is told there,
        # with its numbers along the way (his mark, RJT v RACK 11:08: "sort of true, but you called this fight and period a split already")
        on_split = lambda u: any(ids and sum(1 for a in ids if a in M._over(k, u - u % SPLIT_STEP)[0]) * 2 >= len(ids) for k, ids in e["ids"].items())
        # ... and by the players themselves (R-488: "a player cannot be part of 2 fights at once"): the seconds of this stretch in which its counted players are
        # counted on a split or its defence. Where that is half of it or more, it is the split's fight; where it is less, but a player is in both for JOIN_S or
        # longer, the two readings disagree and no clear decision is read from the numbers
        both = collections.Counter()
        for u, ids in e["at"].items():
            for sp in M._split_at:
                if u in sp["at"]:
                    for a in ids & (sp["at"][u][0] | sp["at"][u][1]): both[a] += SPLIT_STEP
        tot = sum(len(ids) for ids in e["at"].values()) * SPLIT_STEP
        if (on_split(int(e["start"])) and on_split(int(e["last"]))) or (tot and sum(both.values()) * 2 >= tot):
            x["merged"] = "the split"
            continue
        twice = sorted(M.m.roles[a] for a, v in both.items() if v >= JOIN_S)
        end = min(e["last"] + NUMBERS_TAIL_S, T)
        if not any(e is q for q in M._numbers_told): M._numbers_told.append(e)
        inf = set(e["all"])                                               # the players of this fight: a death is its result only if it is one of theirs. The deaths that made the numbers are its cause
        dA, dB = (lambda b: K.died(tm, t, b, inf)), (lambda b: K.died(foe, t, b, inf))      # (his marks, hook v hold 14:56: "if it is 5 v 7 because 2 players died, the 5 v 7 didn't cause the 2 players to die"; hdm v hook 7:52 for a split)
        scen = x["scenario"]["label"] + f"; {x['team']}: {x['call']['label'].lower()}"
        bes = lambda b: {"deaths": [dA(b), dB(b)], "npcs": [K.npcs(tm, t, b), K.npcs(foe, t, b)], "flag_lead": [K.lead(tm, t), K.lead(tm, b)], "lasted_s": e["last"] - e["start"]}
        back, push = c in ("retreat down the ladder", "fall out"), c in ("push up", "push in", "push their flagger")
        monk = lambda a: backline_monk(M.m, a)
        dmg_own, monks_their = sum(1 for a in e["told_ids"][tm] if not monk(a)) - carriers_out_over(M.m, st, e["told_ids"][tm], int(t), int(e["last"])), sum(1 for a in e["told_ids"][foe] if monk(a))      # R-1064 by the second (R-1077): out when he carries for the greater part of the play
        kill_on = can_kill(dmg_own, monks_their)                          # R-457 in the main fight too (his marks, hdm v hook 4:12, 6:52: "2 damage v 2 monks again")
        kw = dict(source=src, numbers_side=side, call=c, numbers=x["scenario"]["parts"]["numbers"], numbers_end=int(e["last"]), counts=x["scenario"]["parts"]["counts"])
        kw.update(_numbers_at(M, tm, int(t), e))
        if _by_second():                                                  # step 7a: two fights may be read at once (`Moments._numbers`). Keys only, no word changed: a play of the second
            # fight says so, and a play whose seconds overlap a numbers stretch of the other fight by more than one reading carries that stretch beside it: its counts
            # at the play's first second (this play's team first), its place, its first and last second (the longest overlap, where there are several)
            if e.get("second"): kw["fight"] = "second"
            over_ = lambda q: min(int(e["last"]), int(q["last"])) - max(int(t), int(q["start"]))
            oth = [q for q in M._numbers() if bool(q.get("second")) != bool(e.get("second")) and over_(q) > SPLIT_STEP]
            if oth:
                q = max(oth, key=over_)
                i_ = min(max((int(t) - int(q["start"])) // SPLIT_STEP, 0), len(q["ns"]) - 1)
                n_ = next(v for v in (q["ns"][i_::-1] + q["ns"][i_:]) if v is not None)
                kw["other_fight"] = {"numbers": f"{n_[tm - 1]}v{n_[foe - 1]}", "place": M.place_words(*q["place"]), "from": int(q["start"]), "to": int(q["last"])}
        if not x["scenario"]["parts"].get("clear", True): kw.update(clear=False, unclear="the numbers never held for 12 s")
        elif twice: kw.update(clear=False, unclear=f"{', '.join(twice)} also counted on a split in the same seconds")
        if cut == "wipe" or (cut == "kills" and side == "up" and x["scenario"]["parts"].get("step", 0) <= -2 and x["scenario"]["parts"]["short_because"].get("kills", 0) >= 3):
            if side != "up": continue                                     # gap 4: after a wipe, or kills at their base
            res = min(st.next_res(t) + 5, T)
            c = M.centre([a for a in M.main_team(tm, t - t % SPLIT_STEP) if M.AL[a][t]], t)
            walk = M.hall.walk(c, M.hall.lord[st.side.get(foe)]) if c else None
            need = (walk / RUN_SPEED if walk else 0) + AFTER_WIPE_MIN_S        # the walk to their pit, and time to kill something there (R-445: "they can't really take NPCs from where they were in 12 s")
            if x["state"]["res_in"] < need:
                B = st.next_res(t)
                out.append(_play(M, "numbers", "after a wipe", tm, t, min(B + 30, T), [], scen + f"; their base res is {x['state']['res_in']} s away and their pit about {round(need - AFTER_WIPE_MIN_S)} s",
                                 "Too late for NPCs: be out, or set for the fight, when they res", {"nobody of ours dies in the 30 s after the res": K.died(tm, B, B + 30) == 0},
                                 beside=dict(bes(min(B + 30, T)), res_in=x["state"]["res_in"], pit_walk_s=round(need - AFTER_WIPE_MIN_S)), call2="too late for NPCs", **kw))
            else:
                out.append(_play(M, "numbers", "after a wipe", tm, t, res, [], scen, "Take pit NPCs before their base res", {"one of their pit NPCs dies before the res": K.npcs(foe, t, res, pit=True) > 0},
                                 beside=dict(bes(res), res_in=x["state"]["res_in"], pit_walk_s=round(need - AFTER_WIPE_MIN_S)), call2="time for NPCs", **kw))
        elif src == "split elsewhere" and side == "up" and not kill_on:
            out.append(_play(M, "numbers", "strong side", tm, t, end, [], scen + f"; {dmg_own} damage against {monks_their} monk{'s' if monks_their != 1 else ''}", "Keep them busy and lose nobody (a kill is not expected of it)", {"nobody of ours dies": dA(end) == 0}, beside=bes(end), ruled=False, **kw))
        elif src == "split elsewhere":                                    # gap 7: judge each group by its job
            if side == "up": out.append(_play(M, "numbers", "strong side", tm, t, end, [], scen, "Kill with the numbers while their players are away", {"more of theirs die than of ours": dB(end) > dA(end)}, beside=bes(end), **kw))
            else: out.append(_play(M, "numbers", "weak side", tm, t, end, [], scen, "No deaths, keep them busy, do not chase", {"nobody of ours dies": dA(end) == 0}, beside=bes(end), **kw))
        elif side == "up":
            if back: out.append(_play(M, "numbers", "up", tm, t, end, [], scen, "Reset without giving anything back", {"nobody of ours dies": dA(end) == 0, "no NPC lost": K.npcs(tm, t, end) == 0}, beside=bes(end), ruled=False, **kw))
            elif push or c == "split": out.append(_play(M, "numbers", "up", tm, t, end, [], scen, "Take ground and NPCs with the numbers", {"no more of ours die than of theirs": dA(end) <= dB(end)},
                                                        any_of={"one of their NPCs dies": K.npcs(foe, t, end) > 0, "more of theirs die than of ours": dB(end) > dA(end)}, beside=bes(end), ruled=False, **kw))
            else: out.append(_play(M, "numbers", "up", tm, t, end, [], scen, "Turn the extra player into a kill before the numbers are level", {"more of theirs die than of ours": dB(end) > dA(end)}, beside=bes(end), **kw))
        else:
            if cut == "kills": end = min(end, st.next_res(t) + NUMBERS_TAIL_S, T)        # gap 5: a team with dead players waits for the res
            if back: out.append(_play(M, "numbers", "down", tm, t, end, [], scen, "Reach cover a player down without losing another", {"nobody of ours dies": dA(end) == 0, "no NPC lost": K.npcs(tm, t, end) == 0}, beside=bes(end), ruled=False, **kw))
            elif push or c == "split": out.append(_play(M, "numbers", "down", tm, t, end, [], scen, "Trade a player down: take something on their ground for it", {},
                                                        any_of={"one of their NPCs dies": K.npcs(foe, t, end) > 0, "more of theirs die than of ours": dB(end) > dA(end)}, beside=bes(end), ruled=False, **kw))
            else: out.append(_play(M, "numbers", "down", tm, t, end, [], scen, "Hold the ground a player down and lose no more until it is level, or the base res", {"nobody of ours dies": dA(end) == 0}, beside=bes(end), ruled=False, **kw))
    # the row ends when the numbers do: the job is judged a short tail longer (R-424), kept as `judged_to`, but the time told is the time of the numbers (his mark on
    # HC v hdm 5:46, Classic: "they lose player advantage a bit sooner (around 6:03) when WoC 4 leaves through portal": the numbers ended at 6:02 and the row said 6:12)
    for p in out:
        if p.get("numbers_end") is not None and p["side"] != "after a wipe" and p["t1"] > p["numbers_end"] + SPLIT_STEP:
            p["judged_to"], p["t1"] = p["t1"], max(p["numbers_end"] + SPLIT_STEP, p["t0"] + SPLIT_STEP)
    return out


# ---- their boost is coming (gap 2)
def boost_plays(M, K, recs, pinned_at):
    out, T = [], M.T
    for x in recs:
        if x["family"] != 1 or "boost" not in x["triggers"] or pinned_at(x["tm"], x["t"]): continue
        tm, foe = x["tm"], 3 - x["tm"]
        owner, since = M.st.stand_owner(x["t"])                           # the boost has its own clock: a moment that began with another trigger up to MERGE_S earlier is not the boost's time
        if owner != foe: continue                                         # (his marks, hook v hold 9:22: the boost was 51 s away and landed at 10:13; cope v Team 13:28: it landed at 14:07)
        lands = next((u for u in (since + BOOST_EVERY * k for k in range(1, int(T // BOOST_EVERY) + 2)) if u - BOOST_WARN_S >= x["t"] - 2), None)
        if lands is None or lands - BOOST_WARN_S > x["t"] + MERGE_S + 2: continue
        t = int(lands - BOOST_WARN_S)
        capped = any(f_["tm"] == tm and f_["how"] == "captured" and f_["start"] <= t <= f_["end"] for f_ in M.flags_record())
        carr = [a for a in M.st.players[tm] if capped and M.carrying(a, min(t, T)) and not M.held_at(a, min(t, T))]      # a flag on its way: carried at that moment, and it goes on to be capped (a flag carried about at home is not a run)
        runners = (x["call"].get("runners") or 0) >= 1
        ran = runners or bool(carr)
        t1 = min(lands + 5, T)
        denied = not any(h == foe and t < u <= t1 for u, h in M._boosts())
        bes = {"boost_worth": x["state"]["enemy_boost"], "denied": denied, "deaths": [K.died(tm, t, t1 + 10), K.died(foe, t, t1 + 10)], "flag_lead": [K.lead(tm, t), K.lead(tm, t1)]}
        # the runners are named, each flag's carriers in order (his words on Men v Crew and 옷옷옷옷 v RACK: "one runner" does not say who)
        named = "; ".join(r[0] + (", handing it to " + " and ".join(r[1:]) if len(r) > 1 else "") for r in x["call"]["shape"].get("runs") or [])
        lab_ = x["call"]["label"].lower()
        if named: lab_ = lab_.replace("one runner", f"one runner ({named})", 1).replace("two runners", f"two runners ({named})", 1)
        scen = f"{M.m.tag[foe]}'s boost is {BOOST_WARN_S} s away; {x['team']}: " + (lab_ if runners or not carr else f"a flag already on its way ({', '.join(M.m.role(a).split(' ', 1)[1] for a in carr)})")
        # the position and the fixed 90 and 180 s record at the second the boost decision is read, and where the rest of the team went, for the similar cases (cases.py)
        # (`runner_soh`: the flag is on a Shadow of Haste runner while the mechanic was in the game, R-456; kept apart from `soh` so that the row told on the page does not change)
        ids_ = list(x["call"]["shape"].get("ids") or []) + carr
        at = dict(state=M._state(tm, min(t, T)), after=M.consequence(tm, min(t, T)), followed=_followed(M, tm, min(t, T), CONSEQ_S), rest=x["call"].get("rest"),
                  runner_soh=bool(M.day < SOH_REMOVED and any(M.m.sk(b) == "Shadow of Haste" for a in ids_ for b in M.m.A[a].get("bar", []) if b)))
        if ran: out.append(_play(M, "boost", "own", tm, t, t1, x["call"]["shape"]["who"], scen, "Deny their boost", {"their boost does not land": denied}, beside=bes, call="run", **at))
        else: out.append(_play(M, "boost", "own", tm, t, min(t1 + 10, T), [], scen, "Concede the boost for kills", {"more of theirs die than of ours": bes["deaths"][1] > bes["deaths"][0]}, beside=bes, call="concede", **at))
    return out


# ---- pinned in the base or pit (gap 1)
def pinned(M):
    """Stretches of PINNED_S or longer in which a team's main team stands in its own base or pit while the enemy's
    main team stands on that team's ground (its doors, base or pit): [(team, from, to)], read every 4 s."""
    if getattr(M, "_pinned", None) is not None: return M._pinned
    out, S = [], 4
    for tm in M.st.teams:
        cur = None
        for t in range(0, M.T + 1, S):
            a, b = M._main_step(tm, t)[0], M._main_step(3 - tm, t)[0]
            on = a is not None and b is not None and a >= 2 and b <= -2 and (a >= 3 or b <= -3)      # held in: on its own ground no further out than its doors, with their main team on that ground too, and not just a fight at the doors (his mark, hook v hold 17:04: hook at its door with hold in its pit is "still stuck in their base")
            if on and cur and t - cur[2] <= S: cur[2] = t
            else:
                if cur and cur[2] - cur[1] >= PINNED_S: out.append(tuple(cur))
                cur = [tm, t, t] if on else None
        if cur and cur[2] - cur[1] >= PINNED_S: out.append(tuple(cur))
    M._pinned = out
    return out


def pinned_plays(M, K):
    out, T, st = [], M.T, M.st
    def out_of_base(tm, a, b):                                            # the second it breaks out, or None
        own = st.side.get(tm)
        for u in range(a - a % 2, b + 1, 2):
            live = [x for x in st.players[tm] if M.AL[x][u]]
            away = [x for x in live if not (M.place_at(x, u)[1] == own and M.place_at(x, u)[0] in ("pit", "base", "front door", "back door"))]      # out past its doors: a team standing in its own doorway is still held in, as `pinned` reads it (his mark, hook v hold 17:04)
            if len(away) >= 4 and len(away) * 2 >= len(live): return u
        return None
    for tm, a, b in pinned(M):
        t = a
        while t < b:                                                      # one play to each base res while it lasts
            dead = sum(1 for x in st.players[tm] if not M.AL[x][min(t, T)])
            t1 = min(st.next_res(t), b + 4, T) if dead else min(b + 4, T)      # with nobody dead there is no res to hold out for: one play for as long as it is held in (his mark, hdm v hook 12:00)
            if t1 - t >= 10:
                s1 = M._main_step(tm, min(t1 + 10, T))[0]
                alive = sum(M.AL[x][min(t1 + 10, T)] for x in st.players[tm])
                bo = out_of_base(tm, max(t, b - 4), min(t1 + 10, T)) if t1 >= b else None      # it breaks out where being held in ends: while the stretch lasts it is held in, wherever some of its players stand
                lost = bo is not None and (K.npcs(tm, t, bo, pit=True) > 0 or K.died(tm, t, bo) > 0)
                said = "it does not break out" if bo is None else f"it breaks out at {int(bo) // 60}:{int(bo) % 60:02d}, {'after losing a player or a pit NPC' if lost else 'having lost nothing'}"
                hold = {"no pit NPC lost and nobody dies until the base res": K.npcs(tm, t, t1, pit=True) == 0 and K.died(tm, t, t1) == 0,      # R-478: a break-out meets the job only if nothing was lost before it (cope v Team 10:42: a knight lost, then out)
                        f"it breaks out having lost no player and no pit NPC first ({said}; a break-out is half its living players or more, four at least, out past its doors)": bo is not None and not lost}
                out.append(_play(M, "pinned", "own", tm, t, t1, [], f"{M.m.tag[tm]} is held in its own base or pit by {M.m.tag[3 - tm]}'s main team ({_pit_words(M, tm, t, t1)}; base res in {round(st.next_res(t) - t)} s)",
                                 "Hold the NPCs and lose nobody until the base res, or break out" if dead else "Lose no player and no NPC while held in, or break out", {}, any_of=hold,
                                 beside={"deaths": [K.died(tm, t, t1), K.died(3 - tm, t, t1)], "pit_npcs_lost": K.npcs(tm, t, t1, pit=True), "pinned_s": b - a}, broke_out=bo is not None))
            t = st.next_res(t) if dead else b
    return out


# ---- in their base as their dead come back (gap 5)
def _dmg_on(M):
    """Player -> [(second, amount, from an enemy NPC, the actor, degen)]: every damage a player took, read once a match. The hits are the replay's; degen,
    which the replay records as no damage, is gvg.report's (R-638, R-649: `Match.degen`, the last field True on its rows; a weapon's own upkeep is not in
    it). Amounts take both; who is hitting a player is asked of the hits alone (R-655)."""
    if getattr(M, "_dmg_taken", None) is None:
        A, o = M.m.A, collections.defaultdict(list)
        is_npc = lambda src, tg: isinstance(src, int) and src not in M.P and hall_npc(A[src]) and A[src].get("team") not in (None, M.m.team(tg))
        for r in M.m.o["ev"]:
            if r[1] != "dm" or r[3] not in M.P: continue
            src = r[2] if isinstance(r[2], int) and r[2] < len(A) else None
            o[r[3]].append((r[0] / 10, r[5] if len(r) > 5 and isinstance(r[5], (int, float)) else 0, is_npc(src, r[3]), src, False))
        for tg, v in M.m.degen().rows.items():
            if tg in M.P: o[tg] += [(u, n, is_npc(src, tg), src if isinstance(src, int) else None, True) for u, n, src, kind in v]
        M._dmg_taken = o
    return M._dmg_taken


def _res_stand(M, tm, ids, u):
    """How the players of `tm` in the enemy's base stand at second u, for the base res (R-589, R-595: his picture of the greedy stay, "staying in range in a
    dangerous position ... low on energy and health and you have NPCs on you"; "stays very close to res shrine"; "deep past the res shrine"; "has been fighting
    for a while, and is deep in pit"). Their health; how far each stands from the enemy's res shrine, straight and walked, and how many are past it (nearer the
    enemy's Guild Lord, by the walk, than the shrine is); the damage enemy NPCs did them in the RES_NPC_S before and how many of them it fell on; all the damage
    they took in the RES_TAKEN_S before (energy is not in the replay); how many of them are of the main team (a res onto a split is another thing: his word on
    Book v cope and hook v Men); and the pit NPCs alive. `danger` is read by the base res plays: a base res is a call only in the danger spot, and context
    outside it (R-609, R-612, `_res_context`); the rest is a record."""
    st, foe = M.st, 3 - tm
    u = max(min(int(u), M.T), 0); u -= u % SPLIT_STEP
    in_ = [a for a in ids if M.AL[a][u] and M.P[a][u]]
    hp_ = [h["hp"] for h in (M.m.snap(a, u * 10) for a in in_) if h and h.get("hp") is not None]
    out = {"t": u, "n": len(in_), "health": round(statistics.mean(hp_)) if hp_ else None, "low": sum(1 for h in hp_ if h < RES_LOW_HP), "inside": sum(1 for a in in_ if M._deep(a, u) in ("pit", "base")),
           "pit_npcs": sum(1 for z, v in st.geo.npcs.items() if v["team"] == foe and v.get("pit") and v["kind"] != "guild_lord" and st.npc_dead.get(z, 1e9) > u)}
    hall, side = M.hall, st.side.get(foe)
    shrine = hall.res.get(side) if hall is not None and side else None
    if shrine is not None:
        out["shrine"] = sorted(int(d(M.P[a][u], shrine)) for a in in_)
        w = [hall.walk(M.P[a][u], shrine) for a in in_]
        out["shrine_walk"] = sorted(int(x) for x in w if x is not None)
        lord = hall.lord.get(side); deep = hall.walk(shrine, lord) if lord else None
        wl = [hall.walk(M.P[a][u], lord) for a in in_] if lord else []
        out["past_shrine"] = None if deep is None else sum(1 for x in wl if x is not None and x < deep)
    else: out["shrine"] = out["shrine_walk"] = out["past_shrine"] = None      # a hall with no labelled res shrine: not read (every stored hall has one)
    D = _dmg_on(M)
    npc = [(a, x) for a in in_ for x in D.get(a, ()) if x[2] and u - RES_NPC_S < x[0] <= u]
    hit = [(a, x) for a, x in npc if not x[4]]                               # who is hitting whom is read from the hits (R-655): an NPC's bleeding runs on after he has turned away
    out["npc_dmg"] = round(sum(x[1] for _, x in hit)); out["npc_dmg_all"] = round(sum(x[1] for _, x in npc)); out["npc_on"] = len({a for a, _ in hit}); out["npcs_hitting"] = len({x[3] for _, x in hit})
    # The damage a player in the minute before, hits and degen (R-649): `taken_all`, which the danger spot is asked of at RES_WORN (R-675: 300 on hits and
    # degen, in place of 250 on the hits alone, R-615). `taken` is the recorded hits in it and `taken_degen` the degen (gvg.report's, degen.py).
    out["taken"] = round(sum(x[1] for a in in_ for x in D.get(a, ()) if not x[4] and u - RES_TAKEN_S < x[0] <= u) / len(in_)) if in_ else None
    out["taken_degen"] = round(sum(x[1] for a in in_ for x in D.get(a, ()) if x[4] and u - RES_TAKEN_S < x[0] <= u) / len(in_)) if in_ else None
    out["taken_all"] = round(sum(x[1] for a in in_ for x in D.get(a, ()) if u - RES_TAKEN_S < x[0] <= u) / len(in_)) if in_ else None
    mt = set(M.main_team(tm, u))
    out["of_main"] = sum(1 for a in in_ if a in mt)
    out["monks"] = sum(1 for a in in_ if backline_monk(M.m, a))      # backline monks among them (a smiter is damage, R-457)
    out["alive"] = [sum(1 for a in st.players[k] if M.AL[a][u]) for k in (tm, foe)]
    # The danger spot (R-610, his three factors: "Half of team past res shrine, 2 or more NPCs attacking them, heavy damage taken in the minute before. I think
    # this is the danger spot"): half or more of the players in their base past the shrine, two or more enemy NPCs hitting them, and RES_WORN or more damage a
    # player in the minute before (250, his number: R-615); for the main team, three or more of it (a res onto a split is another thing, R-595). One reading,
    # here: the base res plays and the reports ask for it.
    out["marks"] = [bool(in_) and out.get("past_shrine") is not None and out["past_shrine"] * 2 >= len(in_), out["npcs_hitting"] >= 2, out["taken_all"] is not None and out["taken_all"] >= RES_WORN]
    out["danger"] = len(in_) >= 3 and out["of_main"] * 2 > len(in_) and all(out["marks"])
    return out


def _danger_words(e):
    """The danger spot said on a base res row (R-610, R-612): his three factors as the team stands RES_READ_S before the res. Nothing outside it."""
    if not e["danger"]: return ""
    return f"; the danger spot: {e['past_shrine']} of {e['n']} past their res shrine, {e['npcs_hitting']} NPCs hitting them, {e['taken_all']} damage a player in the minute before"


def _res_context(e):
    """A base res is a decision only in the danger spot (R-609, R-612: "I would want to see the base res call just for every danger zone base res"; the rest
    "We can have ... as context"). Outside it the play is told as context with no call (R-488), saying which part of the danger spot is not there."""
    if e["danger"]: return {}
    if not (e["n"] >= 3 and e["of_main"] * 2 > e["n"]): why = "fewer than three of the main team in their base"        # a res onto a split is another thing (R-595)
    else: why = ", ".join(w for w, on in zip(("fewer than half of them past their res shrine", "fewer than two NPCs hitting them", f"under {RES_WORN} damage a player in the minute before"), e["marks"]) if not on)
    return {"clear": False, "unclear": f"a base res outside the danger spot: {why}"}


def res_factors(M, p):
    """His factors of the call in the danger spot, from the position the play is told at. Two count (R-616: "morale and stand only"): the eight's morale summed,
    ours less theirs, and whether it is RES_MORALE_BEHIND or more under theirs; and whether we hold the stand. `against`: how many of the two stand against the
    stay. The 12:00 breakpoint of R-613 is recorded (`late`) and not counted: it showed nothing in the stays. A record beside the call and no verdict (R-617:
    whether a stay there is a mistake is not known; the engine says what the team stood at, what stood against the stay and what followed)."""
    st, mo = p["at_told"]["state"], p["at_told"]["after"][str(FLAG_AFTER_S[0])]["morale"]
    B = M.st.next_res(p["t0"])        # the res the play is told for (it is told RES_READ_S before it, or LEAVE_RES_S or less before it)
    f = {"morale": mo[0][0] - mo[1][0], "stand": st["stand"] == "own", "res": B}
    f["morale_behind"] = f["morale"] <= -RES_MORALE_BEHIND; f["late"] = B >= RES_LATE_S
    f["against"] = int(f["morale_behind"]) + int(not f["stand"])
    return f


def _factor_words(f):
    mor = "morale level with theirs" if f["morale"] == 0 else f"morale {abs(f['morale'])} {'over' if f['morale'] > 0 else 'under'} theirs"
    words = (mor, "the stand held" if f["stand"] else "the stand not held")
    on = (f["morale_behind"], not f["stand"])
    a, b = [w for w, x in zip(words, on) if x], [w for w, x in zip(words, on) if not x]
    return ("; against the stay: " + ", ".join(a) + ("; for it: " + ", ".join(b) if b else "")) if a else "; nothing of his two factors against the stay (" + ", ".join(b) + ")"


SPLIT_TICK_S = 30                      # the decision to split at all is asked every 30 s from 1:00 with six or more of the team alive: his definition of the old kind (SPEC 6, split_or_stay; R-279)
SPLIT_TICK_FROM = 60
SPLIT_TICK_ALIVE = 6


def split_ticks(M, plays):
    """The decision to split at all (R-558, R-572), the record for its first stage. Every SPLIT_TICK_S from SPLIT_TICK_FROM, for each team with SPLIT_TICK_ALIVE
    or more alive and no split of its own out: the position it stands at, the minute before and the fixed 60, 90 and 180 s record (as on a play), whether it is
    held in its base and whether an enemy split is out, and the split it sends in the SPLIT_TICK_S that follow, if any (its size, its monks, when it left and
    what its players can do). A split is the split record of the plays (`split` on a split play: left, told, end), so that this reads the splits as the page
    tells them. A record kept beside the plays: it tells no play and changes none."""
    if M.hall is None: return []
    st, T, out, rid = M.st, M.T, [], M.m.o["meta"]["id"]
    S = {}
    for p in plays:
        if p["play"] == "split" and p.get("split"): S[p["split"]["id"]] = p["split"]
    P = pinned(M)
    last = min(T, M.over) - SPLIT_TICK_S
    for tm in st.teams:
        mine = sorted((s for s in S.values() if s["tm"] == tm), key=lambda s: s["left"])
        theirs = [s for s in S.values() if s["tm"] != tm]
        for t in range(SPLIT_TICK_FROM, int(last) + 1, SPLIT_TICK_S):
            if sum(1 for a in st.players[tm] if M.AL[a][t]) < SPLIT_TICK_ALIVE: continue
            if any(s["left"] <= t <= s["end"] for s in mine): continue                     # a split of ours is out: the question is another one (the main fight while a split is out, R-570)
            nxt = next((s for s in mine if t < s["left"] <= t + SPLIT_TICK_S), None)
            b_ = t - FLAG_BEFORE_S
            out.append({"play": "split tick", "id": f"{rid[:8]}-tick-{tm}-{t}", "rid": rid, "tm": tm, "team": M.m.tag[tm], "t0": t,
                        "at_told": {"state": M._state(tm, t), "after": M.consequence(tm, t, FLAG_AFTER_S), "followed": _followed(M, tm, t),
                                    "before": None if b_ < 0 else {"state": M._state(tm, b_), "after": M.consequence(tm, b_, (FLAG_BEFORE_S,))[str(FLAG_BEFORE_S)]}},
                        "held_in": any(k == tm and a <= t <= b for k, a, b in P), "holding_them_in": any(k != tm and a <= t <= b for k, a, b in P),
                        "their_split_out": any(s["left"] <= t <= s["end"] for s in theirs),
                        "sends": None if nxt is None else {"id": nxt["id"], "left": nxt["left"], "told": nxt["told"], "size": nxt["size"], "monks": nxt["monks"], "props": (nxt.get("props") or [None])[0]}})
    return out


SPLIT_HOLD_READ = 20                   # a split's call when defenders come, stay and kill or fall back, is read this long after they reach it (R-696, his: "Agreed", as the answer to a split, R-567)
SPLIT_HOLD_KINDS = ("defended", "collapse", "whole team")   # the stretches that open the decision: defenders, a collapse or the whole team reach the split (R-696: an undefended split has no reason to fall back)

def split_holds(M, plays):
    """A split already out, when defenders come: stay and kill, or fall back (R-695, R-696). One record a stretch of a split's own plays that opens
    with defenders, a collapse or the whole team on it: the split's players at that second, and SPLIT_HOLD_READ later each of them dead, still on
    the enemy's ground (`Moments._deep`, the one reading of it: giving ground inside their base is staying) or off it (fallen back, joining their own
    main team included). The call: "died there" where half or more of them died, else "fell back" where half or more of the living are off the
    enemy's ground, else "stayed" (Claude's drafts of the halves). With it the position at that second, the fixed 60, 90 and 180 s record and the 60 s
    before, for what followed, and the split's own deaths and NPCs taken in the 90 s after (from its record). Kept beside the plays: it tells no play
    and changes none; the energy of the split's own monks is the energy record of the same play id (energy.py, R-695)."""
    if M.hall is None: return []
    m, T, out = M.m, M.T, []
    agent = {(m.tag[m.team(a)], m.roles[a]): a for a in m.PL}
    for p in plays:
        if p["play"] != "split" or p["side"] != "attacker" or not p.get("split"): continue
        s, u = p["split"], int(p["t0"])
        rel = u - s["told"]
        st_ = next((x for x in s["stretches"] if x[0] <= rel <= x[1]), None)
        if st_ is None or st_[4] not in SPLIT_HOLD_KINDS: continue
        ids = [agent[(m.tag[p["tm"]], r)] for r in p["who"] if (m.tag[p["tm"]], r) in agent]
        ids = [a for a in ids if u <= T and M.AL[a][u]]
        r_ = u + SPLIT_HOLD_READ
        if not ids or r_ > min(T, M.over): continue
        dead = [a for a in ids if not M.AL[a][r_]]
        live = [a for a in ids if M.AL[a][r_]]
        off = [a for a in live if M._deep(a, r_) is None]
        call = "died there" if 2 * len(dead) >= len(ids) else "fell back" if 2 * len(off) >= len(live) else "stayed"
        b_ = u - FLAG_BEFORE_S
        within = lambda L: sum(1 for x in L if rel < x <= rel + 90)
        out.append({"id": p["id"], "rid": p["rid"], "tm": p["tm"], "team": p["team"], "t0": u, "kind": st_[4], "numbers": [st_[2], st_[3]], "size": len(ids), "monks": s.get("monks"),
                    "call": call, "dead": len(dead), "off": len(off), "split_deaths_90": within(s["split_deaths"]), "defender_deaths_90": within(s["defender_deaths"]),
                    "npcs_90": sum(1 for t_, _, _ in s["npcs"] if rel < t_ <= rel + 90), "pit_90": sum(1 for t_, _, pit in s["npcs"] if pit and rel < t_ <= rel + 90),
                    "at_told": {"state": M._state(p["tm"], u), "after": M.consequence(p["tm"], u, FLAG_AFTER_S), "followed": _followed(M, p["tm"], u),
                                "before": None if b_ < 0 else {"state": M._state(p["tm"], b_), "after": M.consequence(p["tm"], b_, (FLAG_BEFORE_S,))[str(FLAG_BEFORE_S)]}}})
    return out


def res_spots(M):
    """The gamble of the base res (R-601, his words: falling out removes the damage, the NPCs and the range of the players who base, "But this is a gamble, and
    we want to see which is better. There is a risk of taking deaths, but also in those crucial seconds before a base res you have a very significant chance of
    taking NPCs, getting more kills"). One record a base res and team with three or more players in the enemy's base RES_SPOT_S before it and enemy dead to come
    back: how they stand then (`_res_stand`), the position, how many are alive and still in the base as the res lands and when the last of them left, their
    deaths before and after it, what the base res plays tell of it (stayed, left in the last seconds, or nothing: gone earlier), and what followed on the fixed
    record at the res, a minute after and three minutes after, with the minute before. A record kept beside the plays: it tells no play and changes none."""
    if M.hall is None: return []
    st, T, K, inb, out = M.st, M.T, _K(M), M.base_zones(), []
    told = {(r["tm"], r["t"]): "stayed" for r in M.caught()}
    for r in M.timing():
        if r["kind"] == "left before res": told.setdefault((r["tm"], r["t"] + r["s"]), "left")
    for tm in st.teams:
        foe = 3 - tm
        for B in st.res_marks(T):
            u = B - RES_SPOT_S
            if B + 20 >= M.over - SPLIT_STEP: continue                    # a base res that falls on the end of the match is none (as for the plays)
            att = [a for a in st.players[tm] if M.AL[a][u] and M.P[a][u] and M._deep(a, u) in inb]
            dead = [b for b in st.players[foe] if not M.AL[b][u]]
            if len(att) < 3 or not dead: continue
            inside = lambda x: [a for a in att if M.AL[a][x] and M.P[a][x] and M._deep(a, x) in inb]
            last_in = next((x for x in range(B, u - 1, -SPLIT_STEP) if inside(x)), u)
            b_ = u - FLAG_BEFORE_S
            out.append({"t": u, "res": B, "tm": tm, "team": M.m.tag[tm], "n": len(att), "dead": len(dead),
                        "back": sum(1 for b in st.players[foe] if not M.AL[b][B - 6] and any(M.AL[b][x] for x in range(B - 3, min(B + 4, T) + 1))),
                        "alive_at_res": sum(1 for a in att if M.AL[a][B]), "in_at_res": len(inside(B)), "left_at": None if inside(B) else last_in + SPLIT_STEP, "told": told.get((tm, B)),
                        "deaths": [K.died(tm, u, B, set(att)), K.died(tm, B, B + 30, set(att)), K.died(tm, B, B + 60, set(att))],
                        "stand": _res_stand(M, tm, att, u), "state": M._state(tm, u), "after": M.consequence(tm, u, RES_SPOT_AFTER_S),
                        "before": None if b_ < 0 else {"state": M._state(tm, b_), "after": M.consequence(tm, b_, (FLAG_BEFORE_S,))[str(FLAG_BEFORE_S)]}})
    return out


def flag_hands(M):
    """Every flag life and every time a flag was put down (R-620: "you have permission to read"; what it is for, his three points: a frontliner up on flags
    who runs his flag to the stand against one who hands it to a midline player; at the opening, eight against seven, the flag kept on the frontliner against
    handed on out of the enemy's range; and who holds a held flag). Two records kept beside the plays: they tell no play and change none.
      lives      one a flag life (`Moments.flag_lives`): who took it up and of which line, every carrier, when it first stood in hand at the stand and on whom,
                 how long it was held there and by whom (`flags_record`: `held_s`, the capper), how it ended, and the position at the pickup and, for a flag
                 held HOLD_S or longer, at the second the hold began;
      put_downs  one a carry that ended on the ground and not in a cap: who put it down and of which line, whether he was dead, where, the living enemy
                 players within an aggro bubble of it then (R-623: "about an aggro bubble is the correct distance", FIGHT_CLOSE) and the nearest, and what
                 became of the flag: a team mate took it up (and whether that is a hand-off, `Moments.handed_on`, R-580), its carrier took it up again, it
                 was returned, or it was left lying to the end. `handoff`: put down by a living player with a team mate within an aggro bubble of it (a hand-off
                 tried, whatever came of it; his reading of the word, R-630; read before the result). `first_enemy_s`: seconds until a living enemy player first
                 stands on the flag (RETURN_R); `return_by_s`: seconds from the put-down to the return, from gvg.report's flag object (R-481: exact).
                 `returned_soon`: returned within RETURN_SOON_S of the put-down (R-626, R-629: a contested return, a hand-off returned, against a flag
                 that lay and was returned later); `returned_soon_sure` is the same reading now that the second is known, kept for the reports that ask it.
    A flag put down goes back only when an enemy player picks it up, never by itself (R-622): a life that ends "returned" was returned by a player. When is
    gvg.report's flag object at the spawn (`Moments.flag_backs`, R-481); who is the living enemy player nearest where the flag lay that second
    (`returned_by`; None where nobody stands within RETURN_R of it, which the run counts). On RJT v RACK the four returns come 3, 2, 1 and 9 s after
    the put-down."""
    if M.hall is None: return {"lives": [], "put_downs": []}
    st, m, T = M.st, M.m, M.T
    rid8, stand = m.o["meta"]["id"][:8], M.hall.stand
    fr = {(r["tm"], r["start"]): r for r in M.flags_record()}
    sec = lambda t: min(max(int(t), 0), T)
    def told(tm, u):
        b_ = u - FLAG_BEFORE_S
        return {"state": M._state(tm, u), "after": M.consequence(tm, u, FLAG_AFTER_S), "followed": _followed(M, tm, u),
                "before": None if b_ < 0 else {"state": M._state(tm, b_), "after": M.consequence(tm, b_, (FLAG_BEFORE_S,))[str(FLAG_BEFORE_S)]}}
    lives, puts, seen = [], [], collections.Counter()
    for L in M.flag_lives():
        tm, cs = L["team"], L["carries"]
        foe = 3 - tm
        played = [c for c in cs if c[2] is None or c[2] > 0]              # carried in the match: what was held before the gates and put down as they opened is not a carry
        if not played: continue
        first = seen[tm] == 0; seen[tm] += 1
        r = fr.get((tm, L["start"])) or {}
        lid = f"{rid8}-life-{tm}-{sec(L['start'])}"
        # when the flag first stood in hand at the stand, and on whom
        arrive = None
        for j, c in enumerate(cs):
            if c not in played: continue
            end_ = M.carry_end(L, j)[0]                                # the one reading of a carry's end: with no put-down recorded he does not carry it on to the end of the flag's life
            u_ = next((u for u in range(sec(c[1]), sec(end_) + 1) if M.P[c[0]][u] and M.place_at(c[0], u)[0] == "stand"), None)      # the stand as the hall has it labelled, the reading `flags_record` holds a flag on
            if u_ is not None: arrive = {"t": u_, "by": m.roles[c[0]], "line": _line(m, c[0])}; break
        n_put = 0
        for i, c in enumerate(cs):
            a, t1 = c[0], c[2]
            if t1 is None or t1 <= 0: continue
            if L["how"] == "captured" and i == len(cs) - 1: continue      # capped: not put down
            u = sec(t1); pos = M.P[a][u]
            if not pos: continue
            dead = not (M.AL[a][u] and M.AL[a][min(u + 1, T)])
            near = sorted(d(M.P[b][u], pos) for b in st.players[foe] if M.AL[b][u] and M.P[b][u])
            mates = sum(1 for b in st.players[tm] if b != a and M.AL[b][u] and M.P[b][u] and d(M.P[b][u], pos) <= FIGHT_CLOSE)
            w_own, w_their = (M.hall.walk(pos, M.spawn[tm]), M.hall.walk(pos, M.spawn[foe])) if M.spawn.get(tm) and M.spawn.get(foe) else (None, None)
            rec = {"play": "put down", "id": f"{rid8}-put-{tm}-{u}", "tm": tm, "team": m.tag[tm], "t0": u, "life": lid, "first_flag": first, "by": m.roles[a], "by_line": _line(m, a),
                   "carried_s": int(t1 - max(c[1], 0)), "dead": dead, "place": M.place_words(*M.place_at(a, u)), "at_stand": M.place_at(a, u)[0] == "stand", "stand_d": int(d(pos, stand)),
                   "own_half": None if w_own is None or w_their is None else bool(w_own < w_their), "before_stand": arrive is None or u < arrive["t"],
                   "enemy_near": sum(1 for x in near if x <= FIGHT_CLOSE), "nearest": int(near[0]) if near else None, "mates_near": mates,
                   "then": None, "lay_s": None, "taker": None, "taker_line": None, "handed": False, "returned_by": None,
                   "handoff": (not dead) and mates >= 1, "first_enemy_s": None, "return_by_s": None, "returned_soon": False, "returned_soon_sure": False}
            until = T                                                      # how long it lay: to the next take-up, to the next pickup at the spawn where it was returned, else to the end
            if i + 1 < len(cs):
                c2 = cs[i + 1]
                rec.update(then="its carrier took it up again" if c2[0] == a else "a team mate took it up", lay_s=round(c2[1] - t1, 1), taker=m.roles[c2[0]], taker_line=_line(m, c2[0]),
                           handed=c2[0] != a and bool(M.handed_on(c, c2)))
                until = sec(c2[1])
            elif L["how"] == "returned":
                ret = L.get("returned")                                    # the second is gvg.report's flag object at the spawn (R-481); who, the enemy player nearest the flag then
                rec.update(then="returned", returned_by=None if not ret else m.roles[ret[1]], return_by_s=round(max(L["end"] - t1, 0), 1))
                until = sec(L["end"])
            else: rec["then"] = "left lying"
            on = next((x for x in range(u, until + 1) if any(M.AL[b][x] and M.P[b][x] and d(M.P[b][x], pos) < RETURN_R for b in st.players[foe])), None)
            if on is not None: rec["first_enemy_s"] = round(max(on - t1, 0), 1)
            if rec["then"] == "returned":
                rec["returned_soon"] = rec["returned_soon_sure"] = rec["return_by_s"] <= RETURN_SOON_S
            rec["at_told"] = told(tm, u)
            puts.append(rec); n_put += 1
        run = next((c for c in played if c[0] in L.get("serious", ())), played[0])      # who ran it: the first who carried it for more than a moment
        u0 = sec(run[1])
        held = int(r.get("held_s") or 0)
        life = {"play": "flag life", "id": lid, "tm": tm, "team": m.tag[tm], "t0": u0, "first_flag": first, "runner": m.roles[run[0]], "runner_line": _line(m, run[0]),
                "carriers": [[m.roles[c[0]], _line(m, c[0]), round(c[1], 1), None if c[2] is None else round(c[2], 1)] for c in played], "how": L["how"], "end": None if L["end"] is None else round(L["end"], 1),
                "form": L.get("form"), "arrive": arrive, "held_s": held, "holder": None, "holder_line": None, "put_downs": n_put, "at_told": told(tm, u0), "hold_told": None}
        if L["how"] == "captured" and L.get("capper") is not None:
            life.update(holder=m.roles[L["capper"]], holder_line=_line(m, L["capper"]))
            if held >= HOLD_S: life["hold_told"] = told(tm, sec(L["end"] - held)); life["hold_t"] = sec(L["end"] - held)
        lives.append(life)
    return {"lives": lives, "put_downs": puts}


def res_plays(M, K):
    out, T = [], M.T
    st = M.st
    for r in M.caught():
        B, tm = r["t"], r["tm"]
        # how the players in their base stand as the res lands (R-589: "the real danger is just dying to base res ... your players are low on energy and health
        # and you have NPCs on you"): their health then (energy is not in the replay), how many of them are right inside (the pit or the base, not at a door),
        # and the pit NPCs still alive
        u_ = min(B, M.T); in_ = [a for a in r["ids"] if M.AL[a][u_] and M.P[a][u_]]
        hp_ = [h["hp"] for h in (M.m.snap(a, u_ * 10) for a in in_) if h and h.get("hp") is not None]
        stand_ = {"health": round(statistics.mean(hp_)) if hp_ else None, "low": sum(1 for h in hp_ if h < RES_LOW_HP), "inside": sum(1 for a in in_ if M._deep(a, u_) in ("pit", "base")),
                  "pit_npcs": sum(1 for z, v in st.geo.npcs.items() if v["team"] == 3 - tm and v.get("pit") and v["kind"] != "guild_lord" and st.npc_dead.get(z, 1e9) > B)}
        early = _res_stand(M, tm, r["ids"], B - RES_READ_S)
        out.append(_play(M, "base res", "own", tm, B - 20, B + 30, [], f"{r['team']} has {r['attackers']} in {M.m.tag[3 - tm]}'s base at the base res ({r['defenders']} defending, {r['coming_back']} coming back): {r['stayed']} stay" + (f", {r['attackers'] - r['stayed']} leave as the res lands or die" if r['stayed'] < r['attackers'] else "") + _danger_words(early),
                         "Be out, or set for the fight, when they res", {"none of the players in their base dies in the 30 s after the res": K.died(tm, B, B + 30, set(r["ids"])) == 0},      # the test covers the players of the play: a team mate who dies elsewhere, defending a split at home, did not die of the base res (his mark on hold v Men 4:00, Classic: "ranger dies on split, not because of base res")
                         beside={"deaths_after": K.died(tm, B, B + 30, set(r["ids"])), "deaths_elsewhere": K.died(tm, B, B + 30) - K.died(tm, B, B + 30, set(r["ids"])), "outnumbered": r["outnumbered"]}, call="stayed through the res", res={**stand_, "attackers": r["attackers"], "defenders": r["defenders"], "coming_back": r["coming_back"], "stayed": r["stayed"], "outnumbered": bool(r["outnumbered"]),
                                                                    "at_res": _res_stand(M, tm, r["ids"], B), "early": early, "in_s": None if r.get("went_in") is None else int(B - r["went_in"]),
                                                                    "deaths_60": K.died(tm, B, B + 60, set(r["ids"]))}, **_res_context(early)))      # at_res, early: how they stand as the res lands and RES_READ_S before it, when staying or leaving is still theirs to choose (R-595)
    for r in M.timing():
        if r["kind"] != "left before res": continue
        B, tm = r["t"] + r["s"], r["tm"]
        early = _res_stand(M, tm, [a for a in st.players[tm] if M.m.roles[a] in set(r["who"])], B - RES_READ_S)
        out.append(_play(M, "base res", "own", tm, r["t"], B + 30, r["who"], f"{r['team']} leaves {r['foe']}'s base {r['s']} s before the base res ({r['coming_back']} coming back)" + _danger_words(early),
                         "Be out, or set for the fight, when they res", {"nobody of ours dies in the 30 s after the res": K.died(tm, B, B + 30) == 0}, beside={"deaths_after": K.died(tm, B, B + 30)}, call="left before the res", res={"coming_back": r["coming_back"], "left_s": r["s"], "attackers": len(r["who"]),
                                                                                                           "early": early, "deaths_60": K.died(tm, B, B + 60)}, **_res_context(early)))      # the same reading on the same clock as a team that stays (they leave LEAVE_RES_S or less before the res, so they are still in the base then)
    return out


def _pit_words(M, tm, t, t1):
    """The pit NPCs alive at the start of a stretch, written out with the hall's own roster (three pit archers on Isle of Solitude), and those lost in it
    (his words on Men v Crew 24:48 and 옷옷옷옷 v RACK 9:00: "check NPC counts": "K2 A2 B1" was the count at the start, with a knight dying 9 s later)."""
    st = M.st
    N = [(z, v["kind"]) for z, v in st.geo.npcs.items() if v["team"] == tm and v.get("pit") and v["kind"] != "guild_lord"]
    tot = collections.Counter(k for _, k in N); live = collections.Counter(k for z, k in N if st.npc_dead.get(z, 1e9) > t)
    lost = sorted((st.npc_dead[z], k) for z, k in N if t < st.npc_dead.get(z, 1e9) <= t1)
    words = f"pit NPCs alive at {clock(t)}: {live['knight']} of {tot['knight']} knights, {live['archer']} of {tot['archer']} pit archers, the Bodyguard {'alive' if live['bodyguard'] else 'dead'}"
    return words + ("; lost while held: " + ", ".join(f"{'the Bodyguard' if k == 'bodyguard' else 'a pit archer' if k == 'archer' else 'a ' + k} at {clock(td)}" for td, k in lost) if lost else "")


# ---- the Lord push: the final play, the play for 28:00 (R-1184 to R-1187 as amended by R-1212)
LORD_PUSH_SENT = 2      # a team "sends" in the Lord push only with more than one player out (his ruling, 18 Dec, R-1239: "Let's make the rule has to be more than 1 out")


def lord_push(M):
    """The Lord push of the match, or None (R-1212; batch read 36 Part 1): a game has a Lord push when it is settled by the Lords and not by the fight.
    Read over the end of the match as `Moments.end_play` reads it (from END_LOOK_FROM to the Lord's death or the match's end; R-653's 25:00 line is not
    read, R-1184), on `lordfacts.settled`'s sent and kept (sent from setting out, R-1187: his last going into the other base still on, or ended by his
    death in it or on his way). A team has a send when it has LORD_PUSH_SENT (two) or more settled as sent (R-1239) and one of them set out inside the stretch (one already out as it began made no
    send there, R-1185); in a match ended by a Lord kill, one who set out less than JOIN_S before the kill is not yet sent (a step in cut short by the
    end, as `lordfacts.sends`' "a step in and out again is no send").
      the match runs to its end   a Lord push when either team has a send (aggressiveness decides it; one team keeping all eight is one: hold v OG)
      a Lord is killed            a Lord push when the team that lost its Lord has a send and the killers have two or more settled as sent (R-1239); a Lord who dies
                                  while his whole team is at home or dead is none: the kill is the result of the play that beat them (R-1185)
    Start: the later of the two teams' sends, each the middle set-out of its sent players that count (both have chosen; where only one sends, its own);
    `by` the team whose send is the earlier. The choices can change inside the one play (R-1187): a send of two or more, ended still out or by its
    death, that is still in the other base when the play's first player sets out is part of the play, and the start goes back to it (its middle
    set-out; Team v hook: hook's eight from 22:47, Team keeping eight, then after the wipe Team's eight), kept as `earlier`. Its timing is loose,
    never tested to the second (R-1212). At most one a game. Returns {t0, t1, by, open,
    settled, sends, G, why, stays}; `why` says why there is none."""
    import lordfacts
    o = M.end_play() if M.hall is not None else None
    if not o or o.get("short"): return None
    E, t_from, m = int(o["end"]), END_LOOK_FROM, M.m
    G = lordfacts._Ground(M)
    S = lordfacts.sends(M, t_from, E, G)
    fin = lordfacts.settled(M, G, S, max(E - 1, t_from))
    killed = o["lord_killed"]
    last = {}                                                              # each player's last going: the one `settled` reads
    for s in S:
        for x in s["who"]:
            k = (s["team"], x["role"])
            if k not in last or x["set_out"] >= last[k]["set_out"]: last[k] = x
    counts = {tg: sorted(last[(tg, r)]["set_out"] for r in fin[tg]["sent"] if (tg, r) in last and last[(tg, r)]["set_out"] >= t_from
                         and (killed is None or E - last[(tg, r)]["set_out"] >= JOIN_S)) for tg in fin}
    send = {tg: int(statistics.median(v)) for tg, v in counts.items() if v and len(fin[tg]["sent"]) >= LORD_PUSH_SENT}       # a send needs two or more out (R-1239)
    out = {"t1": E, "settled": fin, "sends": S, "G": G, "stays": sum(len(v) for v in counts.values()), "open": True}
    if killed is None:
        if not send: return dict(out, t0=None, why="the match runs to its end and neither team sends")
    else:
        killer = next(tg for tg in fin if tg != killed)
        if killed not in send: return dict(out, t0=None, why=f"{killed}'s Lord is killed with no send of {killed}'s: the kill is the result of the play that beat them")
        if len(fin[killer]["sent"]) < LORD_PUSH_SENT: return dict(out, t0=None, why=f"{killed}'s Lord is killed with fewer than {LORD_PUSH_SENT} of {killer}'s settled as sent")
    by, t0 = min(send, key=lambda tg: send[tg]), max(send.values())
    edge = min(x for v in counts.values() for x in v)                       # the first set-out of the play's players
    earlier = None
    while True:                                                            # the choices change inside the one play (R-1187: Team v hook, "hook sends eight and Team keeps eight, then after the
        on = [s for s in S if not s["before"]                              # wipe Team sends eight and hook keeps eight"): a send that is still in the other base when the play's first player sets
              and len(c := [x for x in s["who"] if x["ended"] in ("still out", "died")]) >= LORD_PUSH_SENT    # out, ended still out or by death, is part of the play
              and min(x["set_out"] for x in c) < edge <= max(x["to"] for x in c)]
        if not on: break
        s = min(on, key=lambda s: min(x["set_out"] for x in s["who"] if x["ended"] in ("still out", "died"))); c = [x for x in s["who"] if x["ended"] in ("still out", "died")]
        t0, by, edge = int(statistics.median(x["set_out"] for x in c)), s["team"], min(x["set_out"] for x in c)
        other = next(tg for tg in fin if tg != s["team"])
        busy = {x["role"] for r in S if r["team"] == other for x in r["who"] if x["ended"] in ("still out", "died") and x["set_out"] <= t0 <= x["to"]}
        earlier = {"by": by, "sent": len({x["role"] for x in c}), "their_kept": sum(len(v) for v in fin[other].values()) - len(busy), "middle": t0}
    return dict(out, t0=t0, by=by, why=None, earlier=earlier)


def lord_plays(M, K, told=()):
    """The Lord push, the final play (R-1184, R-640): one play of both teams, told once as a row a team with the same sentence, start and end, so that the
    page reads them as one row; kind "play for 28:00" ("28" is the end of the match, not the clock, R-642; it may end in a Lord kill). Found by
    `lord_push` (R-1212). Each row carries whom that team sends and keeps (counted from setting out, `lordfacts.settled`, R-1187), what its send played
    for (`aim`), the pit NPCs at the start, and the Lord figures; `lordfacts.push_facts` is stored on both by `moments.match_records`, where the kill
    attempts are read. There is no Lord line on any other play and no push on the Lord before this one (R-1187); a team on a Lord before it is told as
    the play its players are in, which gets the Lord damage and the kill (R-1185, `lordfacts.on_plays`).

    What a send played for (`aim`), from where its hits in their base landed and what came of it: "killing the defenders" where more of its hits there
    landed on players than on the Lord (his mark on Crew v cope 24:44); else "the kill" where it killed the Lord (his words on ohno v Book 25:04: "they
    went for the kill rather than lord dmg"), else "Lord damage" (Team v hook). The kill is read from the result: intent is not in the replay."""
    st, m, T = M.st, M.m, M.T
    o = M.end_play() if M.hall is not None else None
    if not o or o.get("short"): return []
    LP = M._lord_push = lord_push(M)
    o["told"] = {"play": None, "lines": []}                                # where the end of this match is told: kept on the record (R-460)
    o["lord_push"] = None if LP is None else {"t0": LP["t0"], "by": LP.get("by"), "why": LP["why"], "stays": LP["stays"]}
    if LP is None or LP["t0"] is None: return []
    tag, E, t0 = m.tag, int(o["end"]), LP["t0"]
    res = m.o["meta"].get("result") or {}
    won = res.get("winning_team_id")
    LR = M.lord_record()                                                    # gvg.report's own Lord damage record: every damage figure here is its (R-632)
    taken = {tm: (LR.lords.get(tm) or {}).get("damage") for tm in st.teams}   # the damage each Lord took over the match
    agg = lambda tm, t=None: None if tm in M.lord_unseen() else round(LR.aggressiveness(tm, t))      # aggressiveness, what decides 28:00 (R-634)
    how = "a Lord kill" if o["lord_killed"] else ("Lord damage at 28:00" if T >= 1670 else "the match ending early")
    tm_of = {tag[tm]: tm for tm in st.teams}
    hits_on = lambda tm, a, b: LR.damage(tm, a, b + 0.9)                     # gvg.report's Lord damage on tm's Guild Lord from a to the end of second b
    n_on = lambda tm, a, b: sum(1 for u, _, _ in M.lord_hits.get(tm, ()) if a <= u <= b)             # the hits the replay records on him: who is on a Lord and when stays read from hits (R-655)
    pit = lambda tm, t: sum(1 for z, v in st.geo.npcs.items() if v["team"] == tm and v.get("pit") and v["kind"] != "guild_lord" and st.npc_dead.get(z, 1e9) > t)
    OL = M.on_lord()

    def aim(tm, a, b):
        """What tm's players in the enemy's base went for from a to b: (aim, hits on the Lord, hits on players there). Read over the stretches in which
        the Lord is being hit (`Moments.on_lord`: hold v RACK 24:48 and Crew v cope 24:44, Classic), not over the minutes before them in which the
        defenders are killed; where there is no such stretch, over the whole of a to b."""
        xs = [(max(a, int(r["t"])), min(b, int(r["t1"]))) for r in OL if r["tm"] == tm and r["t1"] >= a and r["t"] <= b]
        if xs: a, b = min(x for x, _ in xs), max(y for _, y in xs)
        foe = 3 - tm; lp = M.hall.lord[st.side.get(foe)]
        on_lord = n_on(foe, a, b)
        on_players = sum(1 for u in range(int(a), min(int(b), T) + 1) for x, _ in M.hits.get(u, ()) if x in st.players[tm] and d(M.P[x][u], lp) <= LORD_BASE_R)
        killed = o["lord_killed"] == tag[foe] and a <= E <= b + 5
        return ("killing the defenders" if on_players > on_lord else "the kill" if killed else "Lord damage"), on_lord, on_players

    fin, S = LP["settled"], LP["sends"]
    A, B = o["teams"]
    first = {tg: min((x["set_out"] for s in S if s["team"] == tg for x in s["who"] if x["role"] in fin[tg]["sent"]), default=None) for tg in (A, B)}
    side = lambda tg: f"{tg} sends {len(fin[tg]['sent']) or 'nobody'} and keeps {len(fin[tg]['kept']) or 'nobody'}"
    aims = {tg: (aim(tm_of[tg], max(int(first[tg]), t0), E) if fin[tg]["sent"] else None) for tg in (A, B)}
    went = "; ".join(f"{tg}'s send plays for {aims[tg][0]}" for tg in (A, B) if aims[tg])
    end = f"{o['lord_killed']}'s Guild Lord is killed at {clock(E)}" if o["lord_killed"] else "the match runs to its end"
    words = f"The play for 28:00: {side(A)}; {side(B)}; from {clock(t0)}, {LP['by']} setting out first. " + (f"{went}; " if went else "") + end
    out = []
    for tg in (A, B):
        tm, foe = tm_of[tg], 3 - tm_of[tg]
        other = B if tg == A else A
        ids = lambda roles: [a for a in st.players[tm] if m.roles[a] in set(roles)]
        sent, kept = fin[tg]["sent"], fin[tg]["kept"]
        a0 = max(int(first[tg]), t0) if sent else t0
        bes = {"sent": len(sent), "kept": len(kept), "sent_roles": list(sent), "kept_roles": list(kept), "in_the_field": list(fin[tg]["neither"]),
               "their_sent": len(fin[other]["sent"]), "their_kept": len(fin[other]["kept"]), "monks_sent": M._mk(ids(sent)), "monks_kept": M._mk(ids(kept)),
               "aim": aims[tg][0] if aims[tg] else None, "hits_on_their_lord": aims[tg][1] if aims[tg] else 0, "hits_on_their_players_in_the_base": aims[tg][2] if aims[tg] else 0,
               "send": first[tg], "start": t0, "first_by": LP["by"], "open": LP["open"], "pit_npcs": [pit(tm, t0), pit(foe, t0)],
               "lord_damage": round(hits_on(foe, a0, E + 6)), "own_lord_damage_meanwhile": round(hits_on(tm, a0, E + 6)), "deaths": [K.died(tm, t0, E + 5), K.died(foe, t0, E + 5)],
               "aggressiveness_at_send": [agg(tm, a0), agg(foe, a0)], "aggressiveness": [agg(tm), agg(foe)],
               "match_decided_by": how, "match_lord_damage_gvg_report": [taken.get(foe), taken.get(tm)], "lord_killed_in_it": o["lord_killed"] == tag[foe], "own_lord_killed_in_it": o["lord_killed"] == tg,
               "earlier": LP.get("earlier")}                                # the send the play began with, where the choices changed inside it (R-1187)
        job = "Most Lord damage, or the kill, while keeping the own Lord up (the result is the match)" if sent else "Do not die, keep Lord damage down, keep the Lord alive (the result is the match)"
        out.append(_play(M, "lord", "own", tm, t0, E, list(sent), words, job, {"the match is won": won == tm}, beside=bes, kind="play for 28:00", aim=bes["aim"],
                         sent=len(sent), kept=len(kept), monks=bes["monks_sent"]))
    o["told"]["play"] = t0
    return out


def lord_push_facts(M, P, EX, attempts, pressure):
    """`lordfacts.push_facts` over the Lord push, stored on both its rows as `lord_push` (R-1212: who pushes and who defends on each team, the pit NPCs
    up, death penalty, players alive, the Lord damage lead, the focus on Lord damage against trying to kill, R-1181's stops, how it ended). Returns it,
    or None where the match has no Lord push. It moves no play."""
    import lordfacts
    L = [p for p in P if p["play"] == "lord"]
    if not L: return None
    f = lordfacts.push_facts(M, EX, L[0]["t0"], L[0]["t1"], attempts, pressure)
    f["open"] = L[0]["beside"]["open"]
    for p in L: p["lord_push"] = f
    return f


AT_TOLD_KINDS = ("push flagger", "flagger pushed", "pinned", "base res", "opening")      # (the opening: the position at the gates, and what stood 60, 90 and 180 s on)


def plays(M, recs=None):
    """Every play of the match with its job, in time order."""
    if M.hall is None: return []
    recs = recs if recs is not None else M.records()
    K = _K(M)
    P = pinned(M)
    pinned_at = lambda tm, t: any(k == tm and a <= t <= b for k, a, b in P)
    out = opening_plays(M, K) + flag_plays(M, K, pinned_at) + push_plays(M, K) + split_plays(M, K, M.run_starts()) + numbers_plays(M, K, M.triggers(), recs, pinned_at) + boost_plays(M, K, recs, pinned_at) + pinned_plays(M, K) + res_plays(M, K)
    out += lord_plays(M, K, out)
    fr = _flag_rows(M)
    for p in out:                                                          # on each split's record: a flag run of the split's team, and of the team it is sent against, under way when it is told
        s_ = p.get("split")
        if s_ is not None and "runner_out" not in s_: s_["runner_out"] = [any(int(f_.get("off", f_["s0"])) <= s_["told"] <= f_["e"] and f_["tm"] == k_ for f_ in fr) for k_ in (s_["tm"], 3 - s_["tm"])]
    out = [p for p in out if p["t0"] < M.over - SPLIT_STEP and not (p["play"] == "base res" and p["t0"] + 20 >= M.over - SPLIT_STEP)]      # nothing is told from the second the match is over, and a base res that falls on it is none (Moments.over)
    # the kinds that go through the stages next (R-572: pushing the flagger, held in base, the base res) carry the position they are told at and the fixed 60,
    # 90 and 180 s record from that second, with the position 60 s before, as a split does (`at_told`; not `state`, which the price of a position is fitted
    # on: a new family must not move the prices the flag readings were shown on). It changes no play
    for p in out:
        if p["play"] in AT_TOLD_KINDS and "at_told" not in p:
            u = min(int(p["t0"]), M.T); b_ = u - FLAG_BEFORE_S
            p["at_told"] = {"state": M._state(p["tm"], u), "after": M.consequence(p["tm"], u, FLAG_AFTER_S), "followed": _followed(M, p["tm"], u),
                            "before": None if b_ < 0 else {"state": M._state(p["tm"], b_), "after": M.consequence(p["tm"], b_, (FLAG_BEFORE_S,))[str(FLAG_BEFORE_S)]}}
            if p["play"] == "base res" and p.get("clear") is not False:        # the danger spot: his three factors beside the call (R-613)
                p["res"]["factors"] = f_ = res_factors(M, p); p["scenario"] += _factor_words(f_)
            if p["play"] == "opening":
                p["open"]["later"] = {h: {k: v[k] for k in OPEN_LATER_KEYS} for h, v in M.consequence(p["tm"], 0, OPEN_LATER_S).items()}
    out.sort(key=lambda p: (p["t0"], p["tm"], p["play"]))
    back = [p for p in out if p["t1"] < p["t0"]]                         # a play that ends before it starts is a fault of its reading: the match stops, said aloud (R-460)
    if back: raise ValueError("SELF-CHECK: a play ends before it starts: " + "; ".join(f"{p['play']} ({p['side']}) {p['team']} {clock(p['t0'])} to {clock(p['t1'])}" for p in back[:4]))
    rid = M.m.o["meta"]["id"]
    for i, p in enumerate(out): p["rid"], p["id"] = rid, f"{rid[:8]}-{p['play'].replace(' ', '_')}-{p['tm']}-{p['t0']}-{i}"
    allocation(recs, out, pinned_at)
    return out


def selfcheck(M):
    """The engine checks itself (R-488: "a player cannot be part of 2 fights at once"): every player counted, for JOIN_S or longer, both in a main fight's numbers
    and on a split or its defence in the same seconds. Each is a fault in one of the two readings, counted aloud (R-460) and shown with the game."""
    out, role = [], M.m.roles
    for sp in getattr(M, "_split_at", None) or []:
        for e in getattr(M, "_numbers_told", None) or []:
            both = collections.defaultdict(list)
            for t, (s_, d_) in sp["at"].items():
                for a in (s_ | d_) & e["at"].get(t, frozenset()): both[a].append(t)
            for a, ts in both.items():
                if len(ts) * SPLIT_STEP >= JOIN_S:
                    out.append({"who": f"{M.m.tag[M.m.team(a)]}'s {role[a]}", "from": min(ts), "to": max(ts), "s": len(ts) * SPLIT_STEP, "in": [sp["name"], f"the main fight's numbers from {clock(e['start'])}"]})
    return out


def allocation(recs, plays_, pinned_at=None):
    """The call as an allocation (R-425): each moment gets the plays its team began from 10 s before it to the end
    of the read window, as (play, side, who), and each play the moment of its team nearest its start."""
    by = collections.defaultdict(list)
    for p in plays_: by[p["tm"]].append(p)
    for x in recs:
        x["alloc"] = [{"play": p["play"], "side": p["side"], "who": p["who"], "id": p["id"]} for p in by[x["tm"]] if x["t"] - 10 <= p["t0"] <= x["t"] + READ_TO]
        if pinned_at is not None: x["pinned"] = bool(pinned_at(x["tm"], x["t"]))
    for p in plays_:
        near = [x for x in recs if x["tm"] == p["tm"] and abs(x["t"] - p["t0"]) <= READ_TO and not x.get("merged")]
        p["moment"] = min(near, key=lambda x: abs(x["t"] - p["t0"]))["id"] if near else None


def bench_rows(M):
    """One row a flag that was run, for the usual arrival time by hall and side (bench): how it ended, its form, the
    side, whether it was pushed, and the seconds from the pickup to arriving at the stand."""
    pushed = [(3 - p["tm"], p["flagger"], p["t"], p["t1"]) for p in M.flag_pushes()]
    return [{"how": f["how"], "form": f["form"], "side": M.st.side.get(f["tm"]), "arrive": (f["e"] - f["held_s"]) - f["pick"], "soh": f["soh"],
             "pushed": any(tm == f["tm"] and a in f["ids"] and f["s0"] - 60 <= t <= f["e"] + 2 for tm, a, t, _ in pushed)} for f in _flag_rows(M)]


# ---- reports
def clock(t): return f"{int(t) // 60}:{int(t) % 60:02d}"


def summary(path):
    D = json.load(open(path)); P = D["plays"]
    print(len(P), "plays in", len(D["matches"]), "matches;", sum(1 for p in P if p["moment"]), "with a decision moment of the team within", READ_TO, "s")
    R = D["records"]
    print("moments:", len(R), "; merged into the flag decision (R-431):", sum(1 for x in R if x.get("merged")), "; read while pinned:", sum(1 for x in R if x.get("pinned")))
    for verb in ("push flagger", "split", "flag"):
        print(f"  moments whose allocation holds a '{verb}' play:", sum(1 for x in R if any(a["play"] == verb for a in x.get("alloc", []))))
    def key(p):
        if p["play"] == "flag" and p["side"] == "run": return f"{p['call']}, {'run by a team held in its base' if p.get('held_in') else 'the other team held in its base'}"
        if p["play"] == "flag": return f"they {p['their']}, we {p['ours']}"
        if p["play"] == "split": return f"{p['side']}: {p.get('answer') or p.get('call')}".split(" (")[0]
        if p["play"] == "numbers": return f"{p['side']} ({p['source']}): {p['job']}"
        if p["play"] == "lord": return f"the play for 28:00: {'sends ' + str(p['sent']) if p['sent'] else 'sends nobody'}, playing for {p.get('aim')}"
        if p["play"] == "push flagger": return "by its main team" if p["main"] else "by one player" if p["pushers"] == 1 else "by two or more"
        if p["play"] == "numbers" and p["side"] == "after a wipe": return "after a wipe: " + p.get("call2", "")
        if p["play"] == "flagger pushed": return "sent help" if p["helped"] else "flagged through it"
        return p.get("call") or p["job"]
    rows = collections.defaultdict(list)
    print("set aside in the counts below: plays on a flag carried by a player with Shadow of Haste:", sum(1 for p in P if p.get("soh")))
    for p in P:
        if not p.get("soh"): rows[(p["play"], key(p), p["job"], p["ruled"])].append(p["met"])
    last = None
    for (play, k, job, ruled), v in sorted(rows.items(), key=lambda kv: (kv[0][0], -len(kv[1]))):
        if play != last: print(f"\n{play}"); last = play
        print(f"  {len(v):5}  met {100 * sum(v) / len(v):3.0f}%  {k[:60]:60}  {job}{'' if ruled else '  [draft, not ruled]'}")


def bench(path):
    D = json.load(open(path)); base = collections.defaultdict(list)
    for rid, v in D["flag_cost"].items():
        for f in (v or {}).get("flags", []):
            if f["how"] == "captured" and not f["pushed"] and not f.get("soh") and f["form"] == "single run": base[f"{D['matches'][rid]['map']}|{f['side']}"].append(f["arrive"])
    old = json.load(open(os.path.join(REPO, "data", "benchmarks", "flag_arrival.json")))
    old.update(usual={k: statistics.median(v) for k, v in sorted(base.items()) if len(v) >= 5}, flags={k: len(v) for k, v in sorted(base.items())})
    json.dump(old, open(os.path.join(REPO, "data", "benchmarks", "flag_arrival.json"), "w"), indent=1)
    print(len(old["usual"]), "hall sides")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "summary": summary(a[1])
    elif a and a[0] == "bench": bench(a[1])
    elif a:
        from replaylib import Match
        from state import GameState
        import common, moments
        rid = next((r for r in common.replay_ids() if r.startswith(a[0])), a[0])
        M = moments.Moments(GameState(Match.from_branch(rid)))
        for p in plays(M):
            print(f"{clock(p['t0']):>5}-{clock(p['t1']):>5} {p['team']:5} {p['play']:14} {'MET ' if p['met'] else 'not '} {p['scenario']}\n{'':30}job: {p['job']}  "
                  + "; ".join(f"{k}: {'yes' if v else 'no'}" for k, v in list(p["tests"].items()) + list(p["any_of"].items())))
    else: print(__doc__)
