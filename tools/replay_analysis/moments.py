"""Decision moments for families 1 to 3 (docs/REDESIGN.md step 2, items 2.3 to 2.7): departures, event triggers, the
scenario at the trigger, the call read as an allocation, and forced reads. A draft until the golden moments agree
(R-303). The old decision kinds that ran beside it were retired after the one rebuild (R-894).

Departure (R-296): a player leaves the main group, the res shrine or the base. Read from the moment of leaving and
  labelled afterwards by what it became within PURPOSE_S, or earlier on a pickup or on entering the enemy base:
  run (picks up the own flag, or waits at the own flag spawn), split (enters the enemy base, or is still deep on the
  enemy side away from both mains), collapse (goes home while enemy players are in the base), retreat (goes home with
  nobody there), return (back in the main group), other. A player the main group walked away from in his own base has
  not left: his leave is the moment he walks out of the base (or picks up the flag there).
Trigger (one record a moment, per deciding team):
  1 Flag decision     an enemy player leaves to run; the enemy's boost is BOOST_WARN_S away; an own player picks up a
                      fresh flag. Triggers within MERGE_S are one moment.
  2 Answer to a split an enemy group leaves and turns out to be a split (the moment its first player leaves).
  3 Numbers advantage numbers differ where the mains meet, for NUMBERS_MIN_S or more: one record for the side that is
                      up and one for the side that is down (R-301).
Scenario: the version of the decision, from the state at the trigger (a short key; the continuous state rides along
  for finding similar cases).
Call (R-294): where the players stand READ_FROM to READ_TO seconds after the trigger: runners, where the rest are
  (more than AREA_SHARE of the living main group inside a labelled area, Denning 2026-11-10), defenders and their mix.
  Never from damage or deaths. "At the footmen" is read from Denning's Footman labels and the measured reach
  (hallmap.py, R-307), only while a footman is alive and only on halls that have them (R-311).
Forced (2.7): a player of the deciding team died inside the read window; kept apart.
Shape (2.8, R-297): who the call was made with (as properties: monks, heals, prots, self-defence, snare and speed power,
  escapes), which way (the drawn flag run and door, the door a defender came home by, the door or ground of a push or a
  fall back) and when (seconds to the first move; a delay is a decision when something was being gained elsewhere as
  the moment came, R-321, and execution otherwise).
Consequence (2.9, R-294, R-412): what followed over the whole map at 90 s and about 3 min, hard results only, with the
  flag lead then and now set beside the numbers meanwhile (the main team's fight, the other fights, players away for
  the flag).
The records (R-362: the record is the work; story.py only prints them): attempts (splits and main team pushes), caught,
  flags_record (with the flag route, the door, the hold before a cap and its distance from the enemy's boost),
  main_team, lane, moves, split_fights, ground, undefended, on_pit, and the words of R-373 and R-375 to R-378, each its
  own record: flag_pushes (pushing the flagger, R-371), flag_lead (a full flag and half a flag up, R-375), pregame
  (the flag before the gates), standoffs (the disengage, R-405), timing (R-377, R-400, R-407), monk_counts and on_lord (R-378),
  and way_out (a team going out of its base by a door, R-417).

Usage:  python3 moments.py <report id> [family]      the match's moments in order
        python3 moments.py all <out.json> [--jobs N] [--fresh]  every counted match, compact (for counts and golden picks); a run that
                                                      stopped goes on where it stopped, unless --fresh
        python3 moments.py all <out.json> --shard K N [--jobs N]  one machine's share of that run (every N-th match from the K-th): its matches are
                                                      read into <out.json>.parts/ and left there. The parts of all N machines, put into
                                                      one folder, are joined by the plain command, which then reads nothing
        python3 moments.py counts <out.json>          cases by family, scenario and call
        python3 moments.py after <out.json>           what followed each call at 90 s, on average (stage D: the consequence record)
        python3 moments.py runner <out.json>          what running a flag costs in players at the main fight (R-412)
        python3 jobs.py summary <out.json>            the plays and how often each job was met (jobs.py)
In code: Moments(st, sb).records() -> list of dicts."""
import collections, itertools, json, math, statistics, sys
import common
from common import SENT_MIN, END_LOOK_FROM, END_BACK_S, END_ALREADY_S, PLAY28_FROM, LORD_BASE_R as END_BASE_R, backline_monk, backline_roles, CAST_R
from common import (FLAG_LEFT_S, STAND_R, FOUGHT, DOUBLE_NEXT_S, FLAG_MOMENT_GREATER, FLAG_MOMENT_STAND, HANDOFF_GAP_S, FIGHT_HOLD, FIGHT_HOLD_S, FIGHT_ACT, FIGHT_CLOSE, READ_FROM, READ_TO, CONSEQ_S, ON_TIME_S, LATE_S, PIT_S, AREA_SHARE, PURPOSE_S, LEAVE_MIN_S, HOME_WAIT_S, SPAWN_R, GROUP_LEAVE_S, MEET_R,
                    NUMBERS_MIN_S, MERGE_S, BOOST_WARN_S, FLAGGER_R, SPLIT_FAR, BOOST_EVERY, SERIOUS_CARRY_S, FIGHT_LINK, GROUND_MOVE, GROUND_S, GROUND_BACK, GROUND_JUMP, GROUND_SPLIT_MOVE, SIDE_FIGHT_MAX, SIDE_FIGHT_S, UNDEFENDED_S,
                    RETURN_R, RETURN_CAP_S, FOOT_ENGAGED_S, SPLIT_STEP, SPLIT_MIN_S, SPLIT_GAP_S, FORCED_OUT_S, AHEAD_LOOK_S, CAUGHT_S, NPC_NEAR,
                    JOIN_S, RES_EVERY, flux_at, JOIN_LOOK_S, JOIN_MOVE, JOIN_LEAD, JOIN_ENGAGE, JOIN_ENGAGE_S, MAIN_BIG, HOME_GUIDE, SIDE_MOVE, SWAP_S, SWAP_STAY_S, SPLIT_FIGHT_GAP_S, SPLIT_FIGHT_MIN,
                    PUSHFLAG_R, PUSHFLAG_S, PUSHFLAG_SHORT_S, PUSHFLAG_LATE_S, PUSHFLAG_GAP_S, PUSHFLAG_MATES, PUSHFLAG_AHEAD_S, ROUTE_ENDS, ROUTE_OFF, ROUTE_CLEAR, ROUTE_MIN_S, LEAD_S,
                    WAY_OUT_GAP_S, STANDOFF_S, STANDOFF_HITS, STANDOFF_MIN, STANDOFF_R, STANDOFF_SPLIT_MIN, STANDOFF_SPLIT_S, STANDOFF_STILL, STANDOFF_NEAR, LEAD_HALF, LEAD_ONE, LEAD_ONE_HALF, LEAD_TWO, HOLD_BACK_S, LEFT_AT_SPAWN_S, RUN_SPEED, PICKUP_DELAY_S, HOLD_S, BOOST_LATE_S, HELP_IN_S, HELP_BACK_S, LEAVE_RES_S, MONK_S, MONK_MIN, LORD_GAP_S)
from state import d
from integrity import hall_npc
from hallmap import _seg_dist, mid, HOP_END

HOME, THEIRS = ("own pit", "own base"), ("enemy pit", "enemy base")
HOME_ALL_ALONG_DOUBLE = True           # R-1211, Denning 15 Dec 2026 ("Hook v hold is a double run", 14:55, https://tolkano.com/match/1793562839928070): a player who was home all along (`Moments.home_all_along`) is a second runner when he takes the next flag up sooner than the capper could have (R-472's test)
HOME_GROUND = ("pit", "base", "front door", "back door", "front footies", "back footies")      # a team's own ground, out to its doors and footmen (place_at kinds on its own side)
LEAD_WORDS = (None, "half a flag", "a flag", "a flag and a half", "two flags")      # the bands of the flag lead (R-408)
FAMILY = {1: "Flag decision", 2: "Answer to a split", 3: "Numbers advantage"}
TRIGGER_WORDS = {"enemy_run": "an enemy player leaves to run a flag", "boost": f"the enemy's boost is {BOOST_WARN_S} s away",
                 "own_flag": "an own player goes to run a fresh flag"}
PLACE_WORDS = {"stand": "at the stand", "footmen": "at the footmen", "own pit": "in the own pit", "own base": "in the own base",
               "enemy pit": "in the enemy pit", "enemy base": "in the enemy base", "backside": "on the backside",
               "push side": "on the push side", "own half": "spread over the own half", "enemy half": "spread over the enemy half",
               "spread": "spread out", "nobody": "nobody"}
REST_CALL = {"stand": "stay at the stand", "footmen": "fall to footmen", "own pit": "retreat to the pit",
             "own base": "fall back into the base"}


FLAG_UP_CAP_S = 15              # a flag capped within this long is a cap about to land (the 15 s of R-547's "caps N s later" on a card), not a flag kept up the field


class Moments:
    def __init__(self, st, sb=None):
        self.st, self.m, self.hall, self.sb, self.T = st, st.m, st.hall, sb, st.end
        # When the match is over: the replay records the losing team dying all at once as the game is decided (its Guild Lord dies, or the 28 minutes are up), some
        # 12 s before the recording stops. Those are not deaths of the game, and nothing told from that second on is a decision (his marks: RACK v hdm 0:22, Classic,
        # "no one dies whilst they are part of split", the split's two players "dying" at 8:04 with all of RACK; Men v RACK 19:06, "the game ends at 19:05"; Men v Crew
        # 27:40, "base res at 28 minutes doesn't matter as the match ends at 28 min"). Read from the replay's own record of the result (`objectives.match_results`,
        # a decoded packet): the second it falls in. Checked on the raw record (R-707): in 561 of 562 counted matches the replay holds one result, and every player of
        # the losing team still alive is recorded dying at that very tenth of a second (1,928 deaths; one a tenth later), however few they are; the deaths in the
        # 3 s before it are single, real ones. The rule before this (five or more of one team dead within 2 s in the last 20 s of the replay) missed every end at
        # which four or fewer were still alive, and one whose replay runs on more than 20 s past it: 687 such deaths in 291 of 562 matches were read as deaths of
        # the game (chic v DMG 13:22, four of chic "die with no spike on them" as DMG kills the Lord). It stays for a replay that holds no result (one counted match).
        self.over = self.T
        res_ = [r_["t"] / 10 for r_ in (st.m.o.get("objectives") or {}).get("match_results") or [] if r_.get("t") is not None]
        if res_: self.over = min(self.T, int(min(res_)))
        else:
            for tm_ in st.teams:
                c_ = collections.Counter(int(td) for a_ in st.players[tm_] for td in st.death_times.get(a_, []) if td >= self.T - 20)
                hit = next((t_ for t_ in sorted(c_) if c_[t_] + c_.get(t_ + 1, 0) >= 5), None)
                if hit is not None: self.over = min(self.over, hit)
        if self.over < self.T and not getattr(st, "_end_cut", False):
            kept = collections.defaultdict(list)
            for a_, v in st.death_times.items(): kept[a_] = [td for td in v if td < self.over]
            st.death_times, st._end_cut = kept, True
        import datetime
        self.day = datetime.datetime.fromtimestamp(st.m.o["meta"]["started"] / 1000, datetime.timezone.utc).strftime("%Y-%m-%d")      # the day it was played (UTC); a match with no start time stops here, loudly (R-460)
        m, R = st.m, range(st.end + 1)
        self.P, self.AL = {}, {}
        for a in m.PL:
            ps, al = [], []
            for t in R:
                p, s = st.pos(a, t); ps.append(p); al.append(bool(p) and m.alive(s))
            self.P[a], self.AL[a] = ps, al
        self.MAIN = {tm: [frozenset(st.main_group(tm, t)) for t in R] for tm in st.teams}
        self._z = {}
        self._fback = None
        self._lr = None
        self.spawn = {tm: (self.hall.spawn.get(st.side[tm]) if self.hall and tm in st.side else None) or st.geo.spawn.get(tm) for tm in st.teams}
        self.carry = collections.defaultdict(list)
        for c in st.carries: self.carry[c["a"]].append((c["s"], c["e"]))
        self.recapped = []                                    # captures the observer recorded on the wrong player: (second, as recorded, the carrier at the stand)
        self.flag_ev, self.missed_pickups = self._flag_ev()
        for tp, a, tc in self.missed_pickups: self.carry[a].append((tp, tc))
        self.pick = collections.defaultdict(list)
        for t, typ, a in self.flag_ev:
            if typ == "flag_picked_up": self.pick[a].append(t)
        self.foot_dead = collections.defaultdict(list)       # team -> times its footmen died
        for r in m.o["ev"]:
            if r[1] == "dt" and isinstance(r[2], int) and r[2] < len(m.A) and m.A[r[2]].get("npc") == "footman":
                self.foot_dead[m.A[r[2]].get("team")].append(r[0] / 10)
        self.foot_act = collections.defaultdict(list)        # team -> seconds its footmen dealt or took damage
        foot_hit = collections.defaultdict(list)             # footman -> [(second, the player who hit him)]: which group he stood in is read from where they stood
        self.hits = collections.defaultdict(list)            # second -> [(actor, target)] damage between players
        self.npc_hits = collections.defaultdict(list)        # player -> seconds he damaged an enemy NPC (a spirit is none, R-1236)
        self.acts = collections.defaultdict(list)            # second -> [(actor, target)] damage dealt or a skill landed, between players of the two teams
        self.aid = collections.defaultdict(list)             # second -> [(actor, target)] a heal or a skill landed on a team mate
        self.casts = collections.defaultdict(list)           # second -> [player] a cast or an attack started
        self._nr, self._ia, self._raw = {}, {}, {}
        self._tele = []                                       # the two ends of each teleporter that works both ways (R-575)
        if self.hall is not None and (self.hall.features.get("teleporters") or {}).get("two_way"):
            for h in self.hall.hops:
                e = tuple(sorted((tuple(mid(h[0])), tuple(mid(h[1])))))
                if not any(d(e[0], f[0]) < HOP_END and d(e[1], f[1]) < HOP_END for f in self._tele): self._tele.append(e)
        self.lord_hits = collections.defaultdict(list)       # team -> [(second, the enemy player, amount)] damage on its Guild Lord
        self.pit_kind = collections.defaultdict(lambda: collections.defaultdict(set))  # team -> second -> which of them (knight, bodyguard, guild_lord)
        self.pit_act = collections.defaultdict(lambda: collections.defaultdict(set))   # team -> second -> enemy players trading damage with its knight, bodyguard or Guild Lord (R-387)
        for r in m.o["ev"]:
            if r[1] in ("dm", "sa") and r[2] in self.P and r[3] in self.P and m.team(r[2]) != m.team(r[3]): self.acts[int(r[0] / 10)].append((r[2], r[3]))
            if r[1] in ("hl", "sa") and r[2] in self.P and r[3] in self.P and r[2] != r[3] and m.team(r[2]) == m.team(r[3]): self.aid[int(r[0] / 10)].append((r[2], r[3]))
            if r[1] in ("cs", "at") and r[2] in self.P: self.casts[int(r[0] / 10)].append(r[2])
            if r[1] != "dm" or not isinstance(r[2], int) or not isinstance(r[3], int) or max(r[2], r[3]) >= len(m.A): continue
            if m.A[r[3]].get("npc") == "guild_lord" and r[2] in self.P and m.A[r[3]].get("team") not in (None, m.team(r[2])):
                self.lord_hits[m.A[r[3]].get("team")].append((r[0] / 10, r[2], r[5] if len(r) > 5 and isinstance(r[5], (int, float)) else 0))
            for x in (r[2], r[3]):
                if m.A[x].get("npc") == "footman": self.foot_act[m.A[x].get("team")].append(r[0] / 10)
            if m.A[r[3]].get("npc") == "footman" and r[2] in self.P: foot_hit[r[3]].append((r[0] / 10, r[2]))
            if r[2] in self.P and r[3] in self.P and m.team(r[2]) != m.team(r[3]): self.hits[int(r[0] / 10)].append((r[2], r[3]))
            for x, y in ((r[2], r[3]), (r[3], r[2])):
                if m.A[x].get("npc") in ("knight", "bodyguard", "guild_lord") and y in self.P and m.A[x].get("team") not in (None, m.team(y)):
                    self.pit_act[m.A[x].get("team")][int(r[0] / 10)].add(y); self.pit_kind[m.A[x].get("team")][int(r[0] / 10)].add(m.A[x].get("npc"))
            if r[2] in self.P and r[3] not in self.P and hall_npc(m.A[r[3]]) and m.A[r[3]].get("team") not in (None, m.team(r[2])): self.npc_hits[r[2]].append(r[0] / 10)
        self.foot_gone = collections.defaultdict(lambda: collections.defaultdict(list))      # team -> "front" or "back" -> times a footman of that group died (the replays carry no footman positions)
        if self.hall is not None:
            for r in m.o["ev"]:
                x = r[2]
                if r[1] != "dt" or not isinstance(x, int) or x >= len(m.A) or m.A[x].get("npc") != "footman": continue
                tm_, sd = m.A[x].get("team"), st.side.get(m.A[x].get("team"))
                pts = [self.P[a][min(max(int(u), 0), self.T)] for u, a in foot_hit.get(x, ()) if r[0] / 10 - 15 <= u <= r[0] / 10]
                pts = [q for q in pts if q]
                if sd is None or not pts: continue
                c = (statistics.fmean(q[0] for q in pts), statistics.fmean(q[1] for q in pts))
                near = {k: min(math.dist(c, f) for f in self.hall.footies[sd][k]) for k in ("front", "back") if self.hall.footies[sd][k]}
                if near: self.foot_gone[tm_][min(near, key=near.get)].append(r[0] / 10)
        self._eng = {}
        self._pit = {}
        self._dp, self._ov, self._fp, self._att, self._last, self._mt, self._ln, self._fr = {}, {}, None, None, {}, {}, None, None
        self._ep = None
        self._bu = {}                                         # run record -> (brought up with the team, when it first stands at the stand) (R-505)
        self._hd = None                                       # (player, second): a flag held at home inside his team: a flag in hand, no run (R-576); built by run_starts
        self._cto = {}                                      # (player, pickup, None): when a carry with no put-down recorded ended (`carry_to`)
        self._pr = None                                       # (player, second): a defender carries his flag about on his own ground: a part-run, not a run (R-535); built by run_starts
        self._heldout = {}                                    # (team, second) -> the players out of their own base while it is held in (R-506)
        self._fi, self._mv, self._sf, self._gr, self._und = None, None, None, None, None
        self._lost = {}
        self._fpush, self._lead, self._leadl, self._lead_on, self._so, self._hitc, self._mc, self._tim = None, None, None, None, None, None, None, None
        self._lead_parts = None
        self._wo = None
        self._fc, self._tl_, self._npcd, self._bst, self._lord = {}, None, None, None, None      # fights by second; the map's numbers every 2 s; NPC deaths; boosts landed
        self.side_cut = set()                                # seconds at which a side fight was cut off a bigger one (counted for the thresholds table)
        self.legs = self._departures()
        self.by_player = collections.defaultdict(list)
        for g in self.legs: self.by_player[g["a"]].append(g)

    def _true_capper(self, a, t, op):
        """The team mate who really capped, when a capture is recorded on a player with no pickup who is not at the stand: the one with an open pickup standing at it."""
        u, tm = min(int(t), self.T), self.m.team(a)
        at = lambda b: self.AL[b][u] and self.P[b][u] and d(self.P[b][u], self.st.geo.stand) < STAND_R
        if at(a): return None
        return next((b for b in op if b != a and self.m.team(b) == tm and at(b)), None)

    def _flag_ev(self):
        """The flag events in seconds, players only: [(t, kind, player)], and the pickups the observer missed
        [(pickup, player, capture)]. A capture by a player with no pickup recorded on him (about 1 capture in 40) is
        given one, read from the capture as a missed return is read from the flag being back (R-389): where a team
        mate last dropped the flag, the first second the capper stood on it; failing that at his own flag spawn, the
        last second he stood there since his team's last flag event. No such second: the capture stays as recorded."""
        m, out, missed = self.m, [], []
        op, last, lastp = {}, {}, {}                         # open pickups by player; team -> its last flag event (t, kind, player); team -> who last picked up
        for t, typ, a, *_ in m.o.get("flags", []):
            if a not in self.P or typ not in ("flag_picked_up", "flag_dropped", "flagstand_captured"): continue
            t, tm = t / 10, m.team(a)
            if typ == "flag_picked_up":
                if a in op and lastp.get(tm) == a and all(self.AL[a][u] for u in range(max(int(op[a]), 0), min(int(t), self.T) + 1)): continue      # a second pickup with no drop between, he alive throughout and nobody of his team taking it meanwhile: the same carry (replaylib._carries)
                op[a] = t; lastp[tm] = a
            elif typ == "flag_dropped": op.pop(a, None)
            elif a not in op and (other := self._true_capper(a, t, op)) is not None:
                # the observer names the wrong player for a capture now and then: a player who is nowhere near the stand, with no pickup on him, while the team mate
                # who has carried the flag stands at it. The capture is the carrier's (his marks, Men v hold 17:36 and 17:33, Classic: "hold's prot does not run":
                # the Earth Ele carries the flag from 17:15 and is at the stand at 17:53, the capture is recorded on the Prot, who stands in his pit)
                self.recapped.append((t, a, other)); a = other; op.pop(a, None)
            elif a not in op:
                lt, lk, la = last.get(tm, (0, None, None))
                u1, tp = min(int(t), self.T), None
                if lk == "flag_dropped" and la != a:
                    u0 = min(int(lt), self.T)                 # positions are by the second and a drop falls between two: either side of it,
                    spots = [q for q in (self.P[la][u0], self.P[la][min(u0 + 1, self.T)]) if q]      # or the two meeting just after it
                    tp = next((max(u, lt) for u in range(u0, u1 + 1) if self.P[a][u] and (any(d(self.P[a][u], q) < RETURN_R for q in spots)
                               or (u <= u0 + 3 and self.P[la][u] and d(self.P[a][u], self.P[la][u]) < RETURN_R))), None)
                if tp is None and self.spawn.get(tm):
                    tp = next((u for u in range(u1, int(lt) - 1, -1) if self.P[a][u] and d(self.P[a][u], self.spawn[tm]) < SPAWN_R), None)
                    if tp is not None: tp = max(tp, lt)       # never before the team's last flag event: a flag he dropped at the spawn and took again is picked up after the drop
                if tp is not None and tp <= t:               # at the very second of the capture is still before it: the events keep their order
                    out.append((tp, "flag_picked_up", a)); missed.append((tp, a, t))
            else: op.pop(a, None)
            out.append((t, typ, a)); last[tm] = (t, typ, a)
        return sorted(out, key=lambda x: x[0]), missed

    # ---- basics
    def zone(self, a, t):
        k = (a, t)
        if k not in self._z: self._z[k] = self.st.zone(a, t)
        return self._z[k]

    def carrying(self, a, t): return any(s <= t <= e for s, e in self.carry.get(a, ()))
    def away(self, a, t, tm): return self.AL[a][t] and a not in self.MAIN[tm][t]
    def at_home(self, a, t, tm):
        return self.zone(a, t) in HOME or d(self.P[a][t], self.spawn[tm]) < SPAWN_R

    def in_base_of(self, tm, t):
        """Enemy players standing in tm's base or pit, not carrying a flag."""
        return [b for b in self.st.players[3 - tm] if self.AL[b][t] and self.zone(b, t) in THEIRS and not self.carrying(b, t)]

    def footmen_alive(self, tm, t):
        if not self.hall or tm not in self.st.side: return 0
        return len(self.hall.footmen[self.st.side[tm]]) - sum(1 for x in self.foot_dead.get(tm, ()) if x <= t)

    def boost_worth(self, tm, t):
        """What the next boost would give team tm (R-333): a boost adds 10 morale to each player up to +10, so a team
        at full morale gains nothing and a team deep in death penalty gains most, in proportion to the health it has
        left. points = morale the boost would add over the eight players; health = the gain in maximum health as a
        share of what they have now, averaged; dp_players = players carrying death penalty."""
        ms = [self.st.morale(a, t) for a in self.st.players[tm]]
        gain = [min(10, 10 - x) for x in ms]
        return {"points": sum(gain), "health": round(sum(g / (100 + x) for g, x in zip(gain, ms)) / max(len(ms), 1), 3),
                "dp_players": sum(1 for x in ms if x < 0)}

    def centre(self, g, t):
        pts = [self.P[a][t] for a in g if self.AL[a][t]]
        return (statistics.fmean(p[0] for p in pts), statistics.fmean(p[1] for p in pts)) if pts else None

    def where(self, g, t, tm):
        """Where a group is: the place more than AREA_SHARE of its living players stand in (smaller places first)."""
        g = [a for a in g if self.AL[a][t]]
        if not g: return "nobody"
        z = collections.Counter(self.zone(a, t) for a in g)
        sh = lambda *k: sum(z[x] for x in k) / len(g)
        if sh("own pit") > AREA_SHARE: return "own pit"
        if sh("stand") > AREA_SHARE: return "stand"
        if self.footmen_alive(tm, t) > 0:
            f = self.hall.at_footmen([self.P[a][t] for a in g], self.st.side[tm])
            if f is not None and f > AREA_SHARE: return "footmen"
        if sh(*HOME) > AREA_SHARE: return "own base"
        if sh("enemy pit") > AREA_SHARE: return "enemy pit"
        if sh(*THEIRS) > AREA_SHARE: return "enemy base"
        if sh("backside") > AREA_SHARE: return "backside"
        if sh("push side") > AREA_SHARE: return "push side"
        if sh("backside", *HOME) > AREA_SHARE: return "own half"
        if sh("push side", *THEIRS) > AREA_SHARE: return "enemy half"
        return "spread"

    # ---- every fight on the map, with its own numbers (a draft of the theatre layer, R-341)
    def _reach(self, p, q):
        """How far apart two players stand for a fight: the straight distance, or, on a hall whose teleporters work both ways (Isle of Jade, Nomad's
        Isle), the way through one when that is shorter. The two ends of a teleporter are one step apart, so a fight that stands at one is the same
        fight on either side of it (R-575: "Are players walking through the portal part of the main fight on either side? Yes, if they are walking
        through during the fight")."""
        x = d(p, q)
        for e1, e2 in self._tele:
            x = min(x, d(p, e1) + d(e2, q), d(p, e2) + d(e1, q))
        return x

    def _near(self, t):
        """The pairs of living players within FIGHT_LINK of one another at second t."""
        if t not in self._nr:
            live = [a for a in self.m.PL if self.AL[a][t]]
            self._nr[t] = {(a, b) for i, a in enumerate(live) for b in live[i + 1:] if self._reach(self.P[a][t], self.P[b][t]) < FIGHT_LINK}
        return self._nr[t]

    def _acting(self, t, aid=True):
        """The pairs of players who hit or cast on one another (and, with aid, who heal or protect one another) within
        FIGHT_HOLD_S of second t."""
        if (t, aid) not in self._ia:
            s = set()
            for u in range(max(t - FIGHT_HOLD_S, 0), min(t + FIGHT_HOLD_S, self.T) + 1):
                for src in ((self.acts, self.aid) if aid else (self.acts,)):
                    for x, y in src.get(u, ()): s.add((x, y) if x < y else (y, x))
            self._ia[(t, aid)] = s
        return self._ia[(t, aid)]

    def linked(self, a, b, t):
        """Are two living players in the same fight at second t (the one reading of it, used by the fights, the numbers
        and a split's defenders alike): within reach; or just out of reach having been within it a few seconds either
        side; or further apart and one hitting or casting on the other. A heal does not link two players: a monk
        healing across from the main fight is not on the split (NwAy v Men 11:50, review key s1-21)."""
        if a > b: a, b = b, a
        if (a, b) in self._near(t): return True
        dist = self._reach(self.P[a][t], self.P[b][t])
        if dist < FIGHT_ACT and (a, b) in self._acting(t, aid=False): return True
        return dist < FIGHT_HOLD and any((a, b) in self._near(u) for u in range(max(t - FIGHT_HOLD_S, 0), min(t + FIGHT_HOLD_S, self.T) + 1, 2))

    def engaged_in(self, a, members, t):
        """Is a player who is within reach of a fight engaged in it at second t: standing FIGHT_CLOSE from someone in it,
        acting in it, or standing where he is (a caster at range). A player walking in has not joined yet, and one
        walking away has left (R-464)."""
        if any(b != a and self.AL[b][t] and d(self.P[a][t], self.P[b][t]) < FIGHT_CLOSE for b in members): return True
        if any((x == a and y in members) or (y == a and x in members) for x, y in self._acting(t)): return True
        x = self._step_len(a, t)
        return x is not None and x < 150 * SPLIT_STEP      # under about half a run: standing, or shuffling

    def _step_len(self, a, t):
        """How far a player went in the SPLIT_STEP before second t, or None where he was not alive and placed at its start or not placed at t."""
        u = max(t - SPLIT_STEP, 0)
        if not (self.AL[a][u] and self.P[a][u] and self.P[a][t]): return None
        return d(self.P[a][t], self.P[a][u])

    def visits(self, times, reach, engaged, deaths=(), min_s=None, to_end=True):
        """When a player counts as one more in a fight, from the seconds he is within reach of it and the seconds he is
        engaged in it (standing FIGHT_CLOSE from someone in it, or acting in it). He counts from when he first engages to
        when he last does (R-464: he has joined when he reaches the fight, and has left when he walks away, not when he
        comes into or goes out of reach), if that is JOIN_S or longer (R-350: less is support), or he dies in it, or the
        match ends with him there (R-459). A gap of FIGHT_HOLD_S or less does not end a visit. Returns one flag a reading."""
        n, keep, i, step = len(times), [False] * len(times), 0, (times[1] - times[0] if len(times) > 1 else SPLIT_STEP)
        min_s = JOIN_S if min_s is None else min_s
        while i < n:
            if not reach[i]: i += 1; continue
            j, gap = i, max(1, FIGHT_HOLD_S // step)
            while True:
                nxt = next((q for q in range(j + 1, min(j + gap + 1, n - 1) + 1) if reach[q]), None)
                if nxt is None: break
                j = nxt
            died = any(times[i] - 2 <= td <= times[j] + 4 for td in deaths)
            es = [q for q in range(i, j + 1) if engaged[q]]
            if es or died:
                a_, b_ = (es[0], es[-1]) if es else (i, j)
                if died: b_ = j
                if (b_ - a_ + 1) * step >= min_s or died or (to_end and j == n - 1):
                    for q in range(a_, b_ + 1): keep[q] = True
            i = j + 1
        return keep

    def with_rest(self, a, others, t, need=3):
        """A player stands with `need` or more of `others` at second t (each within FIGHT_LINK of him): a player is in
        one fight at a time, so a split player standing with the rest of his team is not out on a split then, and an
        enemy standing among the attackers' main team is not defending the split (his mark, hook v hold 13:04: "How
        could hold have 4 people defending and simultaneously have 8 players main?"). Read from the players
        themselves, not from `fights`: on a small hall a split's fight and the main fight chain into one group."""
        p = self.P[a][t]
        return bool(p) and sum(1 for b in others if self.AL[b][t] and self.P[b][t] and d(p, self.P[b][t]) < FIGHT_LINK) >= need

    def moving(self, a, t):
        """A player in neither fight who is only changing his position (R-488: "players are part of neither fight and are just like moving to position and
        essentially providing no output except for changing their position"): alive, in no group that holds an enemy (`fights`), not carrying a flag, and walking
        (a step of about half a run or more, `engaged_in`'s standing turned round) at some second from JOIN_S before t to JOIN_S after it. His position says
        whether he walks, not his casting: a form or an enchantment cast at the res or on the way does not stop the walk (job M1, hdm v hook 10:00: hook's
        Dervish resed and walking base, pit, back door while his cast at the res read him not moving to 10:12; R-552). One who stands JOIN_S either side is not
        on his way."""
        t = int(t); u = t - t % SPLIT_STEP
        if not (self.AL[a][t] and self.P[a][t]) or self.carrying(a, t): return False
        if any(a in g["ids"][1] | g["ids"][2] for g in self.fights(u) if g["n"][1] and g["n"][2]): return False
        return any(self.AL[a][v] and (x := self._step_len(a, v)) is not None and x >= 150 * SPLIT_STEP for v in range(max(t - JOIN_S, 0), min(t + JOIN_S, self.T) + 1))

    def fights(self, t):
        """The groups on the map at second t: living players of both teams in the same fight, each with its numbers by team and where it stands (the
        place of team 1's players, else team 2's, named by whose ground it is). Denning reads a match this way ("3v4 in the back door", "7v7 at the
        stand"). Who is in which fight is read one of two ways (round 5, item 9, R-1084): `_groups_by_acts` when `common.FIGHT_BUILD` is on, else the
        chain of nearness as before (`_groups_by_chain`)."""
        if t in self._fc: return self._fc[t]
        import common
        st, m = self.st, self.m
        gs = self._groups_by_acts(t) if common.FIGHT_BUILD else self._groups_by_chain(t)
        out = []
        for g in gs:
            n = {tm: [a for a in g if m.team(a) == tm] for tm in st.teams}
            z = collections.Counter(self.place_at(a, t) for a in g)
            kind, side = max(z, key=lambda k: (z[k], str(k)))
            out.append({"n": {tm: len(n[tm]) for tm in st.teams}, "ids": {tm: frozenset(n[tm]) for tm in st.teams},
                        "who": {tm: sorted(m.roles[a] for a in n[tm]) for tm in st.teams}, "monks": {tm: self._mk(n[tm]) for tm in st.teams},
                        "kind": kind, "side": side, "place": self.place_words(kind, side),
                        "flag": [a for a in g if self.carrying(a, t)]})
        self._fc[t] = sorted(out, key=lambda x: -(x["n"][1] + x["n"][2]))
        return self._fc[t]

    def _groups_by_chain(self, t):
        """The groups as read before round 5: every pair of players `linked`, chained (a player joins every group holding anyone he is linked to), then
        the side fights cut off (R-374)."""
        st, m = self.st, self.m
        live = [a for a in m.PL if self.AL[a][t]]
        gs = []
        for a in live:
            hit = [g for g in gs if any(self.linked(a, b, t) for b in g)]
            gs = [g for g in gs if g not in hit] + [[a] + [x for g in hit for x in g]]
        cut = []
        for g in gs:                                         # a small fight hanging off a bigger one (R-374: the opening ranger 1v1 is not part of the 8v8)
            if len(g) < 6 or len({m.team(a) for a in g}) < 2: cut.append(g); continue
            gset, link = set(g), collections.defaultdict(set)
            for u in range(max(int(t) - SIDE_FIGHT_S, 0), min(int(t) + SIDE_FIGHT_S, self.T) + 1):
                for x, y in self.hits.get(u, ()):
                    if x in gset and y in gset: link[x].add(y); link[y].add(x)
            for a in g:
                for b in g:
                    if a < b and m.team(a) == m.team(b) and d(self.P[a][t], self.P[b][t]) < 1000: link[a].add(b); link[b].add(a)
            comps, seen = [], set()
            for a in g:
                if a in seen: continue
                comp, todo = [], [a]
                while todo:
                    x = todo.pop()
                    if x in seen: continue
                    seen.add(x); comp.append(x); todo += [y for y in link[x] if y not in seen]
                comps.append(comp)
            apart = lambda c: all(d(self.P[a][t], self.P[b][t]) >= 1000 for a in c for b in g if b not in c)      # and nobody else of the fight within an aggro bubble of them
            side = [c for c in comps if len({m.team(a) for a in c}) == 2 and len(c) <= SIDE_FIGHT_MAX and len(c) * 2 < len(g) and apart(c)]
            if side and len(g) - sum(len(c) for c in side) >= 2:
                off = {a for c in side for a in c}; self.side_cut.add(int(t))
                cut.append([a for a in g if a not in off]); cut += side
            else: cut.append(g)
        return cut

    def _groups_by_acts(self, t):
        """The groups at second t: the players who hold one followed fight's label (`_followed`), and each team's rest near one another
        (FIGHT_LINK) as groups of one team. Nothing is chained after the labels, so a player is in one fight or none."""
        lab = self._followed()[t]
        live = [a for a in self.m.PL if self.AL[a][t]]
        gs = collections.defaultdict(list)
        for a in live:
            if lab.get(a) is not None: gs[lab[a]].append(a)
        out = [gs[k] for k in sorted(gs)]
        left = [a for a in live if lab.get(a) is None]
        for tm in self.st.teams:
            xs = [a for a in left if self.m.team(a) == tm]
            near = collections.defaultdict(set)
            for i, a in enumerate(xs):
                for b in xs[i + 1:]:
                    if self._reach(self.P[a][t], self.P[b][t]) < FIGHT_LINK: near[a].add(b); near[b].add(a)
            seen = set()
            for a in xs:
                if a in seen: continue
                c, todo = [], [a]
                while todo:
                    x = todo.pop()
                    if x in seen: continue
                    seen.add(x); c.append(x); todo += [y for y in near[x] if y not in seen]
                out.append(c)
        return out

    def _followed(self):
        """Every fight of the match followed through time (round 5, item 9, Fable Analysis 27's answer, fa27-r5-9-answer.md): R-464, R-350 and R-579
        applied to the groups. Returns, for every second, {player: the label of the fight he is in, or None}. Read from `_acts_raw`, the fights of
        each second on their own, in order:
          1. A fight that divides: a part of a followed fight that the raw fights have apart from the rest, holding both teams, is a fight of its own
             only when the raw fights keep it apart (most of each in a raw fight, and not the same one: a part most of which is in no raw fight is not
             held apart by them, round 6, item 2a) for JOIN_S from the second it parted, dated from then; together
             again for less than JOIN_S inside that is no break (R-579 both ways, Fable Analysis 27, batch 3: `held`).
          2. Two fights that come together: two followed fights are one only when the raw fights hold them together (one raw fight holding most of
             each: a player or two crossing over is a player joining, 3) for JOIN_S from the second they met, dated from then, apart for less than JOIN_S inside that being no break (R-579 both ways: Men v RACK 13:32, two
             breaks of 2 s); the larger keeps its label. A merge of three seconds is no merge (R-488).
          3. A player joins once and leaves once. With no fight, he joins the one the raw reading puts him in (he acts in it or stands within
             an aggro bubble of it), from the second he arrived, if he stays in it for JOIN_S (round 6, item 1, step 2; R-350, R-579; `stays`,
             dated as merges and divisions are: out for less than JOIN_S is no break). A visit that ends sooner was never a join, unless it ends
             in his death or in the death of a player he was acting on (R-464): one second of the raw fights no longer puts five players into a
             fight 5,000 across (Crew v hook fae27012 4:58). And where the raw reading has him in none, the fight of the nearest player within an aggro bubble (FIGHT_CLOSE)
             who is an enemy, or a team mate an enemy of that fight holds: a fight that has gone quiet is joined as one that has not (round 6, item 1,
             mend i; R-464). In a fight, he has left it when he has been out of it for JOIN_S from the second he walked away (R-464; R-579: away
             for less, he never left): out is in another raw fight, or in none, beyond FIGHT_HOLD of every enemy player of it and acting on none of
             them, and beyond FIGHT_HOLD of every team mate in it who is (a monk stepped back behind his line stays). Team mates alone hold nobody in a
             fight: else a fight whose teams have drawn apart never ends, and a raw fight holds him in his fight only when it holds an enemy player of
             that fight too. Quiet ends nobody's membership (round 6, item 1, mend i): the enemy players
             who hold the fight's label hold him whether or not anyone is in a raw fight that second, so a stand-off does not end a fight.
             Left for another fight, he is in that one from the same second; a backline monk is held the same way, with no distance of his own.
          1b. A fight that comes apart by standing (round 6, item 1, mend i; R-1093, "two different teams until they properly merge"): when the
             players of one followed fight fall into parts, no player of one holding any player of another (the hold of 3, both ways: enemies
             within FIGHT_HOLD, or acting on each other within FIGHT_ACT as the raw fights read an act; team mates within FIGHT_HOLD of one an enemy holds, or one raw fight holding both), and a
             part other than the largest holds both teams, that part is a fight of its own once it has stood so for JOIN_S, dated from the second
             it parted, breaks shorter than JOIN_S not counted (`held`). A pair that walked out of a fight together is so a fight of its own
             though neither acts on the other (Book v Crew 16:12, Men v NwAy 13:09). A part of one team holds no label: each of its players
             leaves by 3, which asks the same of him.
          4. A dead player holds no label. A raw fight holding nobody already in a fight starts a new one. A fight ends when one of its teams has no
             living player in it, or a division leaves it with one team: its players hold no label from that second."""
        if getattr(self, "_fol", None) is not None: return self._fol
        m, P, AL, T = self.m, self.P, self.AL, self.T
        two = lambda xs: len({m.team(x) for x in xs}) == 2
        raw, rof = [], []
        for t in range(T + 1):
            gs = [g for g in self._acts_raw(t) if two(g)] if any(AL[a][t] for a in m.PL) else []
            raw.append(gs); rof.append({a: i for i, g in enumerate(gs) for a in g})
        def together(u, xs, ys):                             # one raw fight at second u holds a player of each set
            return any(rof[u].get(x) is not None and rof[u].get(x) == rof[u].get(y) for x in xs for y in ys)
        def rhome(u, xs):                                    # the raw fight holding more than half of the living players of a set at second u
            live = [x for x in xs if AL[x][u]]
            c = collections.Counter(rof[u][x] for x in live if rof[u].get(x) is not None)
            k = c.most_common(1)
            return k[0][0] if k and 2 * k[0][1] > len(live) else None
        def one(u, xs, ys):                                  # two sets are one fight at second u: one raw fight holds most of each
            h = rhome(u, xs)
            return h is not None and h == rhome(u, ys)
        def apart_raw(u, xs, ys):                            # the raw fights hold two sets apart at second u: most of each is in a raw fight, and not in the same one. A set most
            # of which is in no raw fight is not held apart by them (round 6, item 2a: quiet ends nobody's membership, and neither does the death of the one
            # enemy a part of a fight was on: Dz v Team 4:34); whether such a fight has come apart is asked of where its players stand (1b)
            h, k = rhome(u, xs), rhome(u, ys)
            return h is not None and k is not None and h != k
        def window(t): return range(t, min(t + JOIN_S, T + 1))
        def held(t, holds):                                  # R-579 both ways, for a merge (rule 2) and a division (rule 1): `holds` from second t, and for
            # JOIN_S running from t, breaks shorter than JOIN_S not counted (away for less never left; together for less never parted). Dated from t.
            if not holds(t): return False
            last, gap = t, 0
            for u in range(t + 1, T + 1):
                if holds(u): last, gap = u, 0
                else:
                    gap += 1
                    if gap >= JOIN_S: return False
                if last - t >= JOIN_S - 1: return True
            return True                                      # the match ends inside it, as `window` is cut at the end
        def out_of(a, u, mates):                             # player a is out of the fight of `mates` at second u
            if not AL[a][u]: return True
            live = [b for b in mates if b != a and AL[b][u]]
            if not live: return True
            if common.FIGHT_LEAVES and walks_away(a, u, live): return True       # the fight leaves switch: a leave read from movement (R-464), before any reach
            if together(u, [a], [y for y in live if m.team(y) != m.team(a)]): return False      # a raw fight holds him and an enemy player of the fight
            if rof[u].get(a) is not None: return True          # in another raw fight (one holding none of this fight's enemy players: two who walk to another fight
            # together do not hold each other in the one they left)
            if engaged(a, u, live): return False
            # or within FIGHT_HOLD of a team mate who is engaged (a monk stepped back behind his line): his team mates alone hold nobody in a fight once
            # the two teams have drawn apart, else such a fight never ends
            return not any(m.team(b) == m.team(a) and self._reach(P[a][u], P[b][u]) < FIGHT_HOLD and engaged(b, u, live + [a]) for b in live)
        def walks_away(a, u, live):                          # the fight leaves switch (round 12, jobs F3, F4; R-464, "joining and leaving are read from movement, not from reach
            # alone"): he walks away from the fight's enemy players (`gives_ground`) and from his own team mates who stay in it (a team mate stays who does not himself walk
            # away from them). A team that gives ground together, nobody of it staying, has left nobody: it is still fought (hold v RACK 9:46, Classic f1-d492-26). A man
            # who stands is held by reach as before (a monk behind his line). No new figure (R-465)
            if not gives_ground(a, u, live): return False
            v = u - SPLIT_STEP
            stay = [b for b in live if m.team(b) == m.team(a) and not gives_ground(b, u, [x for x in live if x != b] + [a])]
            if not stay: return False
            return all(P[b][v] and P[b][u] and self._reach(P[a][u], P[b][u]) > self._reach(P[a][v], P[b][v]) for b in stay)
        def gives_ground(a, u, live):                        # he is walking (a step of about half a run or more over the step before u, M1's test, `moving`), each enemy player of
            # the fight is farther from him than a step before, and no act passes between him and any of them within FIGHT_HOLD_S (a man chased and hit is still fought)
            v = u - SPLIT_STEP
            if v < 0 or not AL[a][v]: return False
            x = self._step_len(a, u)
            if x is None or x < 150 * SPLIT_STEP: return False
            foes = [y for y in live if m.team(y) != m.team(a)]
            if not foes: return False
            ac = acts_at(u)
            for y in foes:
                if (a, y) in ac or (y, a) in ac: return False
                if not (AL[y][v] and P[y][v] and P[y][u]): return False
                if self._reach(P[a][u], P[y][u]) <= self._reach(P[a][v], P[y][v]): return False
            return True
        def engaged(x, u, live):                             # an enemy player of the fight holds him. Whether anybody is in a raw fight that second is not asked (round 6,
            # item 1, mend i): quiet ends nobody's membership
            return any(y != x and m.team(y) != m.team(x) and holds(x, y, u) for y in live)
        stay_c = {}
        def stays(a, t, mates):                              # a join holds from the second he arrived when he stays for JOIN_S (round 6, item 1, step 2; R-350, R-579:
            # a player counts after JOIN_S, and away for less he never left), read as merges and divisions are dated (`held`: out for less than JOIN_S is no break).
            # A visit that ends sooner was never a join, unless it ends in his death or in the death of a player he was acting on (R-464)
            k = (a, t, frozenset(mates))
            if k in stay_c: return stay_c[k]
            ok = None
            if out_of(a, t, mates): ok = False
            else:
                last, gap = t, 0
                for u in range(t + 1, T + 1):
                    if not AL[a][u]:
                        if gap == 0: ok = True               # it ends in his death
                        break
                    if not out_of(a, u, mates): last, gap = u, 0
                    else:
                        gap += 1
                        if gap >= JOIN_S: break
                    if last - t >= JOIN_S - 1: ok = True; break
                else: ok = True                              # the match ends inside it
                if ok is None:                               # a short visit: kept when a player he was acting on died in it
                    ok = any(x == a and AL[y][v] and any(not AL[y][w] for w in range(v, min(last + 1, T) + 1)) for v in range(t, last + 1) for x, y in self.acts.get(v, ()))
            stay_c[k] = ok
            return ok
        def holds(x, y, u):                                  # two living players of the two teams hold each other in a fight they are both in: within FIGHT_HOLD, or one
            # acting on the other within FIGHT_ACT, then and now, within FIGHT_HOLD_S before this second and never after it: a skill that lands from across the map holds nobody
            r = self._reach(P[x][u], P[y][u])
            return r < FIGHT_HOLD or (r < FIGHT_ACT and ((x, y) in acts_at(u) or (y, x) in acts_at(u)))
        def stand_parts(u, xs):                              # the parts a fight's living players fall into at second u by who holds whom (1b)
            live = [x for x in xs if AL[x][u]]
            foe = {x: {y for y in live if m.team(y) != m.team(x) and holds(x, y, u)} for x in live}
            link = {x: set(foe[x]) for x in live}
            for i, x in enumerate(live):
                for y in live[i + 1:]:
                    if (m.team(x) == m.team(y) and (foe[x] or foe[y]) and self._reach(P[x][u], P[y][u]) < FIGHT_HOLD) or (rof[u].get(x) is not None and rof[u].get(x) == rof[u].get(y)):
                        link[x].add(y); link[y].add(x)
            seen, out = set(), []
            for x in live:
                if x in seen: continue
                c, todo = set(), [x]
                while todo:
                    z = todo.pop()
                    if z in seen: continue
                    seen.add(z); c.add(z); todo += [y for y in link[z] if y not in seen]
                out.append(c)
            return out
        sp_c = {}
        def apart(u, f, xs, q):                              # at second u no player of q holds a player of the rest of the fight, nor is held by one
            k = (u, f, frozenset(xs))
            if k not in sp_c: sp_c[k] = stand_parts(u, xs)
            return not any(c & q and c - q for c in sp_c[k])
        acts_c = {}
        def acts_at(u):
            if u not in acts_c: acts_c[u] = {(x, y) for v in range(max(u - FIGHT_HOLD_S, 0), u + 1) for x, y in self.acts.get(v, ()) if P[x][v] and P[y][v] and self._reach(P[x][v], P[y][v]) < FIGHT_ACT}      # acts made, up to this second: an act to come holds nobody (the main-team rebuild, mend A: Dz v Team 6:27, five players held 2,200 off by a hit six seconds ahead)
            return acts_c[u]
        lab, nxt, fol = {}, [0], []
        def new_id(): nxt[0] += 1; return nxt[0]
        def walked_away(a, f, t):                            # the fight leaves switch (common.FIGHT_LEAVES; round 12, job F2, ohno v Book 13:34): a player who left fight f for
            # another at second t left f from the second he walked away, as a leave read by JOIN_S out is dated (R-464): the seconds before t in which he is out of f
            # without a break hold no label (he is on his way). A fight his going leaves with one team has ended from then (4)
            u = t - 1
            while u >= 0 and fol[u].get(a) == f:
                xs = [x for x, g in fol[u].items() if g == f]
                if not out_of(a, u, xs): break
                del fol[u][a]
                rest = [x for x in xs if x != a]
                if not two(rest):
                    for x in rest: del fol[u][x]
                u -= 1
        for t in range(T + 1):
            lab = {a: f for a, f in lab.items() if AL[a][t]}           # 4: the dead hold no label
            mem = collections.defaultdict(set)
            for a, f in lab.items(): mem[f].add(a)
            # 1: a fight that divides
            for f, xs in list(mem.items()):
                parts = collections.defaultdict(set)
                for a in xs:
                    if rof[t].get(a) is not None: parts[rof[t][a]].add(a)
                if len(parts) < 2: continue
                main = max(parts.values(), key=lambda q: (len(q), -min(q)))
                for q in parts.values():
                    if q is main or not two(raw[t][rof[t][next(iter(q))]]): continue
                    rest = xs - q
                    if held(t, lambda u, q=q, rest=rest: apart_raw(u, q, rest)):
                        g = new_id()
                        for a in q: lab[a] = g
                        mem[f] -= q; mem[g] = set(q)
            # 1b: a fight that comes apart by standing
            for f, xs in list(mem.items()):
                ps = [c for c in stand_parts(t, xs) if two(c)]
                if len(ps) < 2: continue
                main = max(ps, key=lambda q: (len(q), -min(q)))
                for q in ps:
                    if q is main: continue
                    if held(t, lambda u, f=f, xs=frozenset(mem[f]), q=frozenset(q): apart(u, f, xs, q)):
                        g = new_id()
                        for a in q: lab[a] = g
                        mem[f] -= q; mem[g] = set(q)
            for f, xs in list(mem.items()):                  # a fight ends when one of its teams has no living player in it, or a division leaves it with one team
                if xs and not two(xs):
                    for a in xs: del lab[a]
                    mem[f] = set()
            # 2: two fights that come together
            for i, g in enumerate(raw[t]):
                fs = sorted({lab[a] for a in g if lab.get(a) is not None}, key=lambda f: (-len(mem[f]), f))
                for f in fs[1:]:
                    if held(t, lambda u, A=frozenset(mem[fs[0]]), B=frozenset(mem[f]): one(u, A, B)):
                        for a in mem[f]: lab[a] = fs[0]
                        mem[fs[0]] |= mem[f]; mem[f] = set()
            # 3: joining and leaving
            for i, g in enumerate(raw[t]):
                fs = collections.Counter(lab[a] for a in g if lab.get(a) is not None)
                home = fs.most_common(1)[0][0] if fs else None
                free = {a for a in g if lab.get(a) is None}
                for a in g:
                    f = lab.get(a)
                    if f == home and f is not None: continue
                    if f is not None:
                        # he has left his fight when he has been out of it for JOIN_S, or when the fights of the second have him in another followed fight and he stays in that
                        # one for JOIN_S, dated from this second as a join is (the main-team rebuild, mend D; R-488, a player is in one fight at a time: Dz v Team 6:22, Team's
                        # Warrior at the stand, out of the fight on Team's 7 Monk for eleven seconds and so never left it, and five of Dz told in a fight with him to 6:29)
                        gone = all(out_of(a, u, mem[f]) for u in window(t))
                        if not (gone or (home is not None and stays(a, t, mem[home] | free))): continue
                        mem[f].discard(a); del lab[a]                     # he has left his fight, from this second
                        if not gone and common.FIGHT_LEAVES: walked_away(a, f, t)
                    if stays(a, t, (mem[home] if home is not None else set()) | free):      # and has joined this one, if he stays
                        if home is None: home = new_id()
                        lab[a] = home; mem[home].add(a)
            for a in [a for a in lab if rof[t].get(a) is None]:
                f = lab[a]
                if all(out_of(a, u, mem[f]) for u in window(t)):
                    mem[f].discard(a); del lab[a]
            grew = True
            while grew:                                      # 3, in a quiet fight: a player with no fight who stands within an aggro bubble of a player of one joins it
                grew = False
                for a in m.PL:
                    if not AL[a][t] or lab.get(a) is not None or rof[t].get(a) is not None: continue
                    near = None
                    for b, f in lab.items():
                        r = self._reach(P[a][t], P[b][t])
                        if r < FIGHT_CLOSE and (near is None or r < near[0]) and (m.team(b) != m.team(a) or engaged(b, t, [x for x in mem[f] if AL[x][t]])): near = (r, f)
                    if near and stays(a, t, mem[near[1]]): lab[a] = near[1]; mem[near[1]].add(a); grew = True
            fol.append(dict(lab))
        self._fol = fol
        return fol

    def _healers(self):
        """The players who are a monk for R-1094's merge: a backline monk (`common.monk_kind`, R-698) or a healing or protection Ritualist, as the kill
        terms read him (`killrate.rit_kind`, "heal")."""
        if getattr(self, "_heal_ids", None) is None:
            import killrate
            self._heal_ids = frozenset(a for a in self.m.PL if backline_monk(self.m, a) or killrate.rit_kind(self.m, a) == "heal")
        return self._heal_ids

    def _acts_raw(self, t):
        """The fights of one second, by his rule (R-1110; the main-team rebuild, step 2; ENGINE_NOTES 12): a fight is everybody who can influence one
        another, linked player to player, allies and enemies alike. Every living player is linked to every living player of either team within casting
        range of him (CAST_R, by `_reach`: teleporters join both ends, R-575); the links are followed player to player; a linked set holding both teams
        is a fight, and a linked set of one team is a group in no fight. No act joins anybody, made or to come: a hit from beyond casting range, a heal
        from behind and standing near a player who is about to hit somebody put nobody in a fight (the reading before, by who has hit whom within
        FIGHT_HOLD_S either side at FIGHT_ACT, put five players 2,200 from anybody into a fight on an act six seconds ahead, Dz v Team 6:27, and cut one
        fight in two where two knots of players hit different enemies, Dz v Team 6:17). Measured before it was built (step 2a): his three calls of 8
        December to the player in the bare second (HC v cope 1:20, Dz v Team 6:28, Men v RACK 15:10). It is the reading of a second only: who is told
        in a fight is `_followed`, which reads these."""
        if t in self._raw: return self._raw[t]
        live = [a for a in self.m.PL if self.AL[a][t]]
        near = collections.defaultdict(set)
        for i, a in enumerate(live):
            for b in live[i + 1:]:
                if self._reach(self.P[a][t], self.P[b][t]) < CAST_R: near[a].add(b); near[b].add(a)
        seen, out = set(), []
        for a in live:
            if a in seen: continue
            c, todo = [], [a]
            while todo:
                x = todo.pop()
                if x in seen: continue
                seen.add(x); c.append(x); todo += [y for y in near[x] if y not in seen]
            out.append(c)
        self._raw[t] = out
        return out

    def fights_now(self):
        """The record of the fights of each second as `_acts_raw` reads them, with nothing laid on them (R-1110): one row a stretch of seconds in which a
        fight holds the same players, {"t0", "t1", "who": {team: [roles]}}. A stored fact beside the followed fights, read by nothing: his calls of a
        moment ("at precisely 6:28") are calls of this reading, and every fault of the following is traced against it."""
        m, rows, open_ = self.m, [], {}
        for t in range(self.T + 1):
            now = {frozenset(g) for g in self._acts_raw(t) if len({m.team(a) for a in g}) == 2} if any(self.AL[a][t] for a in m.PL) else set()
            for g in [g for g in open_ if g not in now]: rows.append(open_.pop(g))
            for g in now:
                if g not in open_: open_[g] = {"t0": t, "t1": t, "who": {m.tag[tm]: sorted(m.roles[a] for a in g if m.team(a) == tm) for tm in self.st.teams}}
                open_[g]["t1"] = t
        rows += list(open_.values())
        return sorted(rows, key=lambda r: (r["t0"], r["t1"], str(r["who"])))

    def fight_monks(self):
        """The monks on every fight of a divided team (round 8, step 1; Fable Analysis 42's read 1, sections 2 and 4; R-1127, R-698): a stored fact, read
        by nothing. A team is divided at a second when it has five or more alive and its largest part (`fights`, the groups the plays read) holds fewer
        than all but two of them. Every part of a divided team at that second is a row, with whoever of the other team is in it: one row a stretch of
        seconds in which it holds the same players and the same monks, {"t0", "t1", "divided": [teams divided], "who": {team: [roles]}, "monks": {team:
        [backline monks]}}, none (an empty list) where none. A backline monk is told by his bar (`common.backline_monk`, R-698) and named by his party slot
        (6 the Prot, the 7 Monk, the 8 Monk; another slot by his role name)."""
        m, rows, open_ = self.m, [], {}
        def name(a): return {6: "Prot", 7: "7 Monk", 8: "8 Monk"}.get(m.A[a].get("slot"), m.roles[a])
        for t in range(self.T + 1):
            now = {}
            gs = self.fights(t) if any(self.AL[a][t] for a in m.PL) else []
            for tm in self.st.teams:
                alive = sum(1 for a in m.PL if m.team(a) == tm and self.AL[a][t])
                parts = [g for g in gs if g["n"][tm]]
                if alive < 5 or not parts or max(g["n"][tm] for g in parts) >= alive - 2: continue
                for g in parts:
                    k = g["ids"][1] | g["ids"][2]
                    if k not in now: now[k] = (g, set())
                    now[k][1].add(m.tag[tm])
            for k in [k for k in open_ if k not in now]: rows.append(open_.pop(k))
            for k, (g, dv) in now.items():
                mk = {m.tag[tm]: sorted(name(a) for a in g["ids"][tm] if backline_monk(m, a)) for tm in self.st.teams}
                r = open_.get(k)
                if r is not None and r["monks"] == mk and r["divided"] == sorted(dv) and r["t1"] == t - 1: r["t1"] = t; continue
                if r is not None: rows.append(open_.pop(k))
                open_[k] = {"t0": t, "t1": t, "divided": sorted(dv), "who": {m.tag[tm]: sorted(m.roles[a] for a in g["ids"][tm]) for tm in self.st.teams}, "monks": mk}
        rows += list(open_.values())
        return sorted(rows, key=lambda r: (r["t0"], r["t1"], str(r["who"])))

    def engaged(self, t):
        """{side: are that side's footmen in a fight now} (R-307: fell to footmen means the footmen are engaged)."""
        if t not in self._eng:
            self._eng[t] = {self.st.side[tm]: self.footmen_alive(tm, t) > 0 and any(t - FOOT_ENGAGED_S <= x <= t for x in self.foot_act.get(tm, ()))
                            for tm in self.st.teams if tm in self.st.side}
        return self._eng[t]

    def place_at(self, a, t):
        """Where a player stands, in Denning's words. The pit is wider than its drawn area (R-387): a player is at his
        own pit when he stands within reach of his knights, bodyguard or Guild Lord, and at the enemy's pit when he, or
        a team mate next to him, is trading damage with one of them. Footies: the enemy's only while those footmen are
        engaged (R-307); his own whenever he stands within reach of his own living footmen (R-391)."""
        k, s = self.hall.place(self.P[a][t], self.engaged(t))
        if k not in ("pit", "stand") and not k.endswith("footies"):      # R-391: at his own footies whenever he stands within reach of his own living footmen, engaged or not
            tm, own, r = self.m.team(a), self.st.side.get(self.m.team(a)), self.hall.reach()
            if own is not None and r:
                for g in ("front", "back"):
                    F = self.hall.footies[own][g]
                    if F and len(F) > sum(1 for x in self.foot_gone[tm][g] if x <= t) and any(math.dist(self.P[a][t], f) <= r for f in F): k, s = g + " footies", own; break
        if s is None or k in ("pit", "stand", "greater stand"): return k, s
        if k == "field" and self.st.side.get(self.m.team(a)) != s: return k, s      # out in the field he is not at the enemy's pit, whatever he hit a moment ago (a team that left by a teleporter)
        key = (a, t)
        if key not in self._pit:
            hall, tm_s = self.hall, next((tm for tm, sd in self.st.side.items() if sd == s), None)
            v = False
            if tm_s is not None:
                if self.m.team(a) == tm_s:
                    r, pts = hall.reach(), hall.npc[s]["Knight"] + hall.npc[s]["Bodyguard"] + [hall.lord[s]]
                    v = bool(r) and min(math.dist(self.P[a][t], q) for q in pts) <= r
                else:
                    act = self.pit_act.get(tm_s)
                    if act:
                        on = set().union(*(act.get(u, ()) for u in range(int(t) - PIT_S, int(t) + 1)))
                        v = a in on or any(self.AL[b][t] and self.P[b][t] and d(self.P[a][t], self.P[b][t]) < 1000 for b in on)
            self._pit[key] = v
        return ("pit", s) if self._pit[key] else (k, s)

    def contact(self, ids1, ids2, t0, t1):
        """Did these two groups trade damage between t0 and t1 (standing near each other is not a fight)."""
        return any((x in ids1 and y in ids2) or (x in ids2 and y in ids1) for u in range(max(int(t0), 0), int(t1) + 1) for x, y in self.hits.get(u, ()))

    def place_words(self, kind, side):
        tag = {v: self.m.tag[k] for k, v in self.st.side.items()}.get(side)
        if kind == "stand": return "the flag stand"
        if kind == "greater stand": return "the greater stand area"
        if kind == "field": return f"the field on {tag}'s side"
        return f"{tag}'s {kind}"

    # ---- the flag back at its spawn (R-481)
    def flag_backs(self):
        """{team: [(second, "returned" or "captured")]}: every time a team's flag came back to its spawn, read from
        gvg.report's own flag objects (R-481; `Match.extras()`), in place of the engine's inference from the next pickup.
        The observer lists a flag object every time one appears on the ground; the flag at its spawn always has the
        same position (the one the team's first flag lay at), and one appears there when the team captures (within half
        a second of the capture, measured) and when the flag is returned. So an object at a team's spawn spot with no
        capture of that team within RETURN_CAP_S of it is a return, exact to the tenth of a second (RJT v RACK: the four
        returns within 0.5 s of the game's own messages, where the last enemy on the flag read 3 to 69 s late). The
        objects the match opens with are the two first flags; an object after the match is over is the hall cleared."""
        if self._fback is None:
            objs = self.m.extras().flag_objects
            caps = collections.defaultdict(list)
            for t, typ, a in self.flag_ev:
                if typ == "flagstand_captured": caps[self.m.team(a)].append(t)
            out = {}
            for tm in self.st.teams:
                sp = self.spawn.get(tm)
                at = [o for o in objs if sp and d(o[3], sp) < SPAWN_R]
                spots = collections.Counter(o[3] for o in at)
                # the spawn spot: the place flag objects recur at inside the spawn area (a flag put down there by a player lies where he stood, never twice on one spot)
                home = max(spots, key=lambda q: (spots[q], -min(o[0] for o in at if o[3] == q))) if spots else None
                first = min((o[0] for o in at if o[3] == home), default=None)
                v = sorted((o[0], "captured" if any(abs(c - o[0]) <= RETURN_CAP_S for c in caps[tm]) else "returned")
                           for o in at if o[3] == home and o[0] > first and o[0] < self.over)
                out[tm] = [x for i, x in enumerate(v) if i == 0 or x[0] - v[i - 1][0] > RETURN_CAP_S]      # the observer lists some objects twice
            self._fback = out
        return self._fback

    def flag_ends(self):
        """How the flag lives of a match ended, counted for the run's output (R-460: what the reading could not say is
        said, never hidden): captured; captured with the capture recorded on no carry of the life; returned with the
        enemy player on it found; put on the hall's other flag stand, which sends it back; returned with no living enemy
        player within RETURN_R of where it lay; open."""
        c = collections.Counter()
        for L in self.flag_lives():
            c["captured, the capture on no carry of it" if L.get("cap_unseen") else "captured" if L["how"] == "captured" else "open" if L["how"] is None
              else "returned" if L.get("returned") else "back from the hall's other flag stand" if L.get("other_stand") else "returned, no enemy player on it"] += 1
        return dict(c)

    def flag_returns(self):
        """{team: [second]}: when a team's flag was returned to its spawn (`flag_backs` without the captures)."""
        return {tm: [t for t, how in v if how == "returned"] for tm, v in self.flag_backs().items()}

    # ---- the flag, one life at a time
    def flag_lives(self):
        """A team has one flag (Denning, R-339). Its life runs from the pickup at the own flag spawn to the capture, or
        to its return to the spawn, read from gvg.report's flag objects (`flag_backs`, R-481: a pickup is the next flag
        only when the flag had gone back; any other pickup takes the same flag up from where it lay, however near the
        spawn). A life that ends returned ends the second it went back. Each life is
        labelled afterwards by what the players went on to do (R-340):
          single run          one player carried it in;
          hand-off to cap     it changed hands and nobody went back for the next flag;
          double run, half    a player who handed it off was back toward the spawn at the capture and took the next flag;
          double run, full    a player who never carried it was back toward the spawn at the capture and took the next.
        A pickup dropped within SERIOUS_CARRY_S without a capture is not a carry (R-339). "Back toward the spawn at the
        capture" = nearer the own spawn than the stand, walked. Not yet read: a hand-off to hold (the receiver keeps
        the flag near the fight, R-340 form 2), and whether the next runner went back for the flag or was already
        home (back from a split, defending, resurrected): today both count as a double run."""
        st, m, out = self.st, self.m, []
        ev = self.flag_ev
        ghosts = self.ghost_caps = []
        for tm in st.teams:
            cur, lives = None, []
            backs = [list(x) + [False] for x in self.flag_backs()[tm]]      # (second, how, already told)
            capev = [(t, a) for t, typ, a in ev if typ == "flagstand_captured" and m.team(a) == tm]
            lay = None                                        # where the flag was last put down: (second, position)
            other_stands = [tuple(x["pts"][0]) for x in ((self.hall.labels or []) if self.hall is not None else []) if x.get("type") == "Flag stand" and x.get("pts") and d(tuple(x["pts"][0]), self.hall.stand) > 500]
            lying = [(o[0], o[3]) for o in self.m.extras().flag_objects]      # every flag object: where a flag lay, to the unit (positions are by the second, and a player moves 300 in one)

            def back(cur, hi):
                """The first time the flag of this life came back to its spawn by `hi`: gvg.report's flag object (R-481)."""
                last = cur["carries"][-1]; lo = last[2] if last[2] is not None else last[1]
                return next((x for x in backs if not x[2] and lo - 1 <= x[0] <= hi), None)

            def close(cur, x):
                """End a life on the flag object that says it is back: returned, by the living enemy player nearest where it
                lay that second (a flag goes back only when an enemy player picks it up, R-622), or captured where the
                observer recorded the capture on no carry of this life (the capper took it up again unseen, or the capture
                was named on the player taking the next flag at the spawn)."""
                x[2] = True
                last = cur["carries"][-1]; tb = x[0]; ub = min(max(int(tb), 0), self.T)
                if x[1] == "returned":
                    known = lay is not None and (last[2] if last[2] is not None else last[1]) - 1 <= lay[0] <= tb + 1      # a put-down recorded since this carry began (on it, or on a pickup the observer missed)
                    td = lay[0] if known else last[2] if last[2] is not None else tb
                    pos = lay[1] if known else self.P[last[0]][min(max(int(td), 0), self.T)]
                    obj = [q for tq, q in lying if pos and td - 1.5 <= tq <= tb - 0.05 and d(q, pos) < 2 * RETURN_R]
                    if obj: pos = obj[-1]                     # gvg.report's own object for that put-down: where it lay exactly
                    near = sorted((d(self.P[e][u], pos), e) for u in (ub, min(ub + 1, self.T)) for e in st.players[3 - tm]
                                  if pos and self.P[e][u] and self.AL[e][u] and d(self.P[e][u], pos) < RETURN_R)
                    cur["end"], cur["how"] = tb, "returned"
                    cur["dropped"], cur["returned"] = (td, last[0], pos), ((tb, near[0][1]) if near else None)
                    # put on the hall's other flag stand (the Obelisk flag stand of Isle of Meditation, his answer on TFS v 옷옷옷옷 2:54): the flag goes back to
                    # its spawn at once, with no enemy player near it (ten of the seventeen returns of the development set with nobody on the flag)
                    cur["other_stand"] = bool(pos) and not near and any(d(pos, o) < 400 for o in other_stands)
                else:
                    tc, ac = min(capev, key=lambda c: abs(c[0] - tb))
                    used.add((tc, ac))                         # one capture, one life (below)
                    at_home = self.P[ac][min(max(int(tc), 0), self.T)] is not None and self.spawn.get(tm) and d(self.P[ac][min(max(int(tc), 0), self.T)], self.spawn[tm]) < SPAWN_R
                    if at_home or ac == last[0]:              # the last carrier capped it
                        ac = last[0]
                        if last[2] is None: last[2] = tc
                        elif tc - last[2] > 1:                # he had put it down and took it up again unseen: from the last second he stood where it lay
                            pos = lay[1] if lay else None
                            tp = max((u for u in range(min(max(int(last[2]), 0), self.T), min(max(int(tc), 0), self.T) + 1) if pos and self.P[ac][u] and d(self.P[ac][u], pos) < RETURN_R), default=last[2])
                            cur["carries"].append([ac, max(tp, last[2]), tc])
                    else:                                     # a team mate with no pickup recorded on him: from where it lay
                        pos = lay[1] if lay else None; t0 = lay[0] if lay else last[1]
                        tp = max((u for u in range(min(max(int(t0), 0), self.T), min(max(int(tc), 0), self.T) + 1) if pos and self.P[ac][u] and d(self.P[ac][u], pos) < RETURN_R), default=t0)
                        if last[2] is None: last[2] = max(tp, last[1])
                        cur["carries"].append([ac, max(tp, t0), tc])
                    cur["end"], cur["how"], cur["capper"] = tc, "captured", ac
                    cur["cap_unseen"] = True                  # counted in the run's output: the capture was not recorded on a carry of this life
                lives.append(cur)

            # One capture, one life (round 11 item 1, step 1; batch read 17 section 1a): a capture that has closed a life closes no other. The observer
            # sometimes logs a pickup a fraction of a second before the capture, on the player by the spawn (옷옷옷옷 v hdm 12:07: the Necromancer puts the
            # flag on the stand, a pickup and then the capture are named on the 8 Monk at his own front door) or on the capper again (Men v NwAy 2:43).
            # The pickup found the flag gone back, so the life was closed on that capture and a second life opened on the pickup; the capture's own
            # event then closed that one too: one capture, two captured lives, the second a ghost under a second long that stood as a flag run and a
            # double run. The carry such a pickup opened is no carry: it is taken out when the same capture's event comes, and counted (`ghost_caps`)
            used = set()
            for t, typ, a in ev:
                if m.team(a) != tm: continue
                u = min(max(int(t), 0), self.T)
                if cur is not None and cur["carries"]:        # had the flag gone back to its spawn by now? (the object and the event clocks agree to about half a second)
                    mine = cur["carries"][-1][0] == a and cur["carries"][-1][2] is None      # his own put-down or capture closes the carry first
                    hi = t + 1 if typ == "flag_picked_up" else None if mine else t - 1
                    if hi is not None and (x := back(cur, hi)) is not None:
                        close(cur, x); cur = None             # it had: a pickup now is the next flag
                if typ == "flag_picked_up":
                    if cur is None: cur = {"team": tm, "start": t, "carries": [], "end": None, "how": None}
                    cur["carries"].append([a, t, None])
                elif typ == "flagstand_captured" and (t, a) in used and cur is not None and cur["carries"] and cur["carries"][-1][0] == a and cur["carries"][-1][2] is None:
                    ghosts.append({"team": tm, "t": t, "a": a, "pickup": cur["carries"][-1][1]})
                    cur["carries"].pop()
                    if not cur["carries"]: cur = None
                elif cur is not None and cur["carries"] and cur["carries"][-1][0] == a and cur["carries"][-1][2] is None:
                    cur["carries"][-1][2] = t
                    if typ == "flagstand_captured":
                        for x in backs:
                            if x[1] == "captured" and abs(x[0] - t) <= RETURN_CAP_S: x[2] = True
                        cur["end"], cur["how"], cur["capper"] = t, "captured", a; lives.append(cur); cur = None
                    else: lay = (t, self.P[a][u])
                elif typ == "flag_dropped" and self.P[a][u]: lay = (t, self.P[a][u])      # a drop with no carry open on him (the pickup was not recorded): the flag lies there
            if cur is not None and cur["carries"] and (x := back(cur, self.T + 1)) is not None:
                close(cur, x); cur = None                     # it went back and nobody took the next flag
            if cur is not None: lives.append(cur)
            for i, L in enumerate(lives):
                sp = self.hall.spawn.get(self.st.side.get(L["team"])) if self.hall is not None else None
                def gave(i):                                  # he gave it to a team mate out on the map: a hand-off, however briefly the pickup was seen on him
                    cs = L["carries"]
                    if i + 1 >= len(cs) or cs[i + 1][0] == cs[i][0] or sp is None: return False
                    q = self.P[cs[i + 1][0]][min(max(int(cs[i + 1][1]), 0), self.T)]
                    return bool(q) and d(q, sp) > 2 * SPAWN_R
                L["serious"] = [c[0] for i, c in enumerate(L["carries"]) if (c[2] is None or c[2] - c[1] >= SERIOUS_CARRY_S or c[0] == L.get("capper") or gave(i))]
                order = list(dict.fromkeys(L["serious"]))
                L["form"] = None
                if L["how"] != "captured": continue
                nxt = next((x for x in lives[i + 1:] if any(c[2] is None or c[2] - c[1] >= SERIOUS_CARRY_S for c in x["carries"]) and (x["how"] == "captured" or self.travelled(tm, x["carries"], part=False, lives=[x]))), None)
                n = next((c[0] for c in nxt["carries"] if c[2] is None or c[2] - c[1] >= SERIOUS_CARRY_S), None) if nxt else None
                tc = min(int(L["end"]), self.T)
                back = False
                soon = nxt is not None and nxt["start"] - L["end"] <= DOUBLE_NEXT_S       # he takes the next flag at once: that is what he was back there for
                if n is not None and soon and n != L["capper"] and self.P[n][tc] is not None and self.hall is not None:
                    w1, w2 = self.hall.walk(self.P[n][tc], self.spawn[tm]), self.hall.walk(self.P[n][tc], self.hall.stand)
                    back = w1 is not None and w2 is not None and w1 < w2
                if back: L["form"] = "double run, half" if n in order else "double run, full"
                else: L["form"] = "hand-off to cap" if len(order) > 1 else "single run"
                L["next_runner"] = n if back else None
            out += lives
        return sorted(out, key=lambda L: L["start"])

    # ---- splits and main team pushes: one record an attempt (R-355, R-357, R-358, R-362 to R-364)
    def _deep(self, a, t):
        """The place a player stands on the enemy's ground (past the stand and the greater stand area, on the enemy's
        side of the hall), or None. A player standing with team mates who are not there is with them, not there."""
        k = (a, t)
        if k not in self._dp:
            v = None
            if self.AL[a][t] and self.P[a][t] and self.hall is not None:
                kind, side = self.place_at(a, t)
                if side is not None and side != self.st.side.get(self.m.team(a)) and kind not in ("stand", "greater stand"): v = kind
            self._dp[k] = v
        return self._dp[k]

    def flag_player(self, tm, t):
        """The player responsible for the team's flag at second t: its latest serious carrier (the first, before any)."""
        if self._fp is None:
            self._fp = collections.defaultdict(list)
            for L in self.flag_lives():
                for c in L["carries"]:
                    if c[0] in L["serious"]: self._fp[L["team"]].append((c[1], c[0]))
            for k in self._fp: self._fp[k].sort()
        xs = self._fp.get(tm) or []
        last = None
        for s, a in xs:
            if s > t: break
            last = a
        return last if last is not None else (xs[0][1] if xs else None)

    def lane(self, a, t):
        """Which way a player last went: "front" (the stand, the greater stand area, a front door or front footies) or
        "back" (a back door or back footies); None from his base until he passes one. The main teams meet on the
        front lane, through the stand; a split goes round the back."""
        if self._ln is None:
            self._ln = {}
            for x in self.m.PL:
                cur, row = None, {}
                for u in range(0, self.T + 1, SPLIT_STEP):
                    if not self.AL[x][u]: cur = None
                    elif self.hall is not None and self.P[x][u]:
                        k = self.place_at(x, u)[0]
                        if k in ("stand", "greater stand", "front door", "front footies"): cur = "front"
                        elif k in ("back door", "back footies"): cur = "back"
                    row[u] = cur
                self._ln[x] = row
        return self._ln[a][t - t % SPLIT_STEP]

    def main_team(self, tm, t):
        """The main team at second t (R-335, R-355): the group on the flag stand side, the one responsible for flags.
        While the team stands together (all but two of its living players in one group) it is that group. When the
        team divides, the main team is the part that has been carrying the flag (carries by its players over the
        team's last three flags and next two), helped by which part stays while the other walks away over the next
        minute (in the first minute of the match, by which part is nearer the stand 30 s on). It then stays that group, following its players, until
        the team is together again; and whenever one part stands on the front lane (the stand and the front doors) while
        the others have gone round the back, that part is the main team (see lane). Monks only break a tie. A split
        stays a split while its main team is dead (R-392): the main team is then its survivors, or nobody, until its
        dead are back or the groups rejoin."""
        if self._mt.get(tm) is None:
            st, hall = self.st, self.hall
            to_stand = hall.to(hall.stand) if hall is not None else {}
            far = lambda ids, u: statistics.fmean(to_stand.get(hall.snap(self.P[a][u]), 1e5) for a in ids)
            monks = lambda ids: sum(1 for a in ids if self.m.A[a].get("p") == "Monk")
            lives = [(L["start"], set(L["serious"])) for L in self.flag_lives() if L["team"] == tm]
            def flags(g, u):
                i = sum(1 for s_, _ in lives if s_ <= u)
                return sum(len(c & set(g)) for _, c in lives[max(i - 3, 0):i + 2])
            out, prev, together, held = {}, frozenset(), True, frozenset()
            import common
            HOLD, WHY = common.MAIN_BUILD, {}                 # the hold of the name (below), and the line that gave each reading's answer
            guide = (0, 0)                                    # for how many readings running a part at home has been the larger part with the main team away, and the main team the smaller part at home (see below)
            fallen, lost = set(), {}                          # main team players who died as main team and are still dead (R-392)
            for u in range(0, self.T + 1, SPLIT_STEP):
                live = [a for a in st.players[tm] if self.AL[a][u]]
                why = "kept: no line set it"
                fallen = {a for a in fallen | set(prev) if not self.AL[a][u]}
                lost[u] = len(fallen)
                gs = []
                for a in live:
                    hit = [g for g in gs if any(d(self.P[a][u], self.P[b][u]) < FIGHT_LINK for b in g)]
                    gs = [g for g in gs if g not in hit] + [[a] + [x for g in hit for x in g]]
                gs.sort(key=len, reverse=True)
                if not gs: out[u] = prev; WHY[u] = "nobody in a part: kept"; continue
                if fallen and not (prev & set(gs[0])) and len(gs[0]) < max(len(live) + len(fallen) - 2, 2):
                    # R-392: the others are the bigger part of the living team only because the main team's players died.
                    # They do not become the main team: it stays its survivors, or nobody, until its dead are back or the groups rejoin
                    ov = max(gs, key=lambda g: (len(prev & set(g)), len(g)))
                    if prev & set(ov): prev = frozenset(ov)
                    out[u] = prev if any(self.AL[a][u] for a in prev) else frozenset(); WHY[u] = "R-392: its dead main team stays the main team (survivors, or nobody)"; continue
                if len(gs[0]) >= max(len(live) - 2, 2) or len(gs) == 1: prev, together = frozenset(gs[0]), True; why = "together: all but two of the living in one part"
                elif together:                                # the team divides here: judged 30 s on, once the parts have formed
                    v = min(u + 30, self.T)
                    later = []
                    for a in [a for a in live if self.AL[a][v]]:
                        hit = [g for g in later if any(d(self.P[a][v], self.P[b][v]) < FIGHT_LINK for b in g)]
                        later = [g for g in later if g not in hit] + [[a] + [x for g in hit for x in g]]
                    cand = [g for g in later if len(g) >= 2] or later or gs
                    # the main team that stood together divides: it is one of the parts it divides into. Players who were away from it all along (a runner and the
                    # player with him at the stand) do not become the main team because the others spread out (his marks on HC v Team 13:20 to 14:06: six of HC stand
                    # together at Team's back door at 13:24, and when two of them step back the two at the stand were read as HC's main team, by their flags)
                    # ("away all along" is one or two players: three at home, resurrected there or left there, are a part of the team: xxx v Men 2:36, his "Men have FOUR on split")
                    of_it = [g for g in cand if 2 * len(prev & set(g)) >= len(g)]
                    if of_it and len(prev) >= max(len(live) - 2, 2) and sum(len(g) for g in cand if g not in of_it) <= 2: cand = of_it
                    if u < 60: key = {id(g): far(g, v) for g in cand}
                    else:                                     # who walks away is read a minute on: a split takes time to get going
                        w = min(u + 60, self.T)
                        key = {id(g): d(self.centre(g, u), self.centre([a for a in g if self.AL[a][w]] or g, w if any(self.AL[a][w] for a in g) else v)) for g in cand}
                    ks = sorted(key.values())
                    stays = lambda g: 2 if len(ks) > 1 and key[id(g)] == ks[0] and ks[1] - ks[0] > 2000 else 0
                    own = {id(g): list(g) for g in cand}      # a lone runner counts for the part he comes back to
                    for a in [a for a in live if self.AL[a][v] and not any(a in g for g in cand)]:
                        for w in range(v, min(v + 60, self.T) + 1, 4):
                            hit = next((g for g in cand if self.AL[a][w] and any(self.AL[b][w] and d(self.P[a][w], self.P[b][w]) < FIGHT_LINK for b in g)), None)
                            if hit is not None: own[id(hit)].append(a); break
                    best = set(max(cand, key=lambda g: (flags(own[id(g)], u) + stays(g), monks(g), len(g))))
                    pick = max(gs, key=lambda g: (len(best & set(g)), len(g)))
                    prev, together = frozenset(pick), False; why = "the divide judged: flags run, which part stays (30 and 60 s on), monks, size"
                else:                                         # divided: the main team is the group its players are in
                    ov = sorted(((len(prev & set(g)), flags(g, u), len(g), g) for g in gs), key=lambda x: (-x[0], -x[1], -x[2]))
                    if ov[0][0] >= 1: prev = frozenset(ov[0][3]); why = "divided: the part most of its players are in"
                    else: prev = frozenset(); why = "divided: none of its players in any part"
                if not together:                              # one part on the front lane and the others round the back: that part
                    cand = [g for g in gs if len(g) >= 2]
                    vote = lambda g: sum((self.lane(a, u) == "front") - (self.lane(a, u) == "back") for a in g)
                    fr = [g for g in cand if vote(g) > 0]
                    if len(fr) == 1 and len(cand) > 1 and all(vote(g) < 0 for g in cand if g is not fr[0]):
                        # ... unless the main team itself is what went round the back: five or more of its players are there, two more than the part on the front lane
                        # (R-487; his marks on HC v Team 13:20 to 14:20, "this is mainteam pushing backdoor": six of HC stood together at Team's back door, and the
                        # two or three at the stand, the runner among them, were read as its main team). A split of four with a fifth player near it has not been
                        # the main team and stays a split (hdm v hook 7:12 to 10:30)
                        was = out.get(u - SPLIT_STEP, frozenset())
                        rear = [a for a in live if a in was and a not in fr[0] and self.lane(a, u) == "back" and self._deep(a, u)]      # on the enemy's ground: a monk trailing at his own back footies is not there (xxx v Men 2:36)
                        prev = frozenset(rear) if len(rear) >= MAIN_BIG and len(rear) >= len(fr[0]) + 2 else frozenset(fr[0]); why = "R-487: five or more of it round the back" if len(rear) >= MAIN_BIG and len(rear) >= len(fr[0]) + 2 else "the front lane: one part on it, the others round the back"
                        # ... and unless a larger part of the team is at home: R-335's stand side decides an even divide only, and the main team is usually the larger
                        # group (R-487). A team standing in its own pit has not gone round the back (R-513; his words on Men v hold 18:20, where four and then five of
                        # hold stood in their pit against Men's main team at their doors and two, then three, went out by the front: "Hold very clearly has a 5 man
                        # mainteam defending it's base", the engine having read the two at Men's front door as hold's main team)
                        hm = [g for g in cand if g is not fr[0] and len(g) > len(fr[0]) and all(self.at_home(a, u, tm) for a in g)]
                        if hm: prev = frozenset(max(hm, key=len)); why = "R-513: a larger part at home"
                    big = [g for g in cand if len(g) >= MAIN_BIG and all(len(g) >= len(h) + 2 for h in gs if h is not g) and vote(g) >= 0]
                    if big: prev = frozenset(big[0]); why = "R-421: the part of five or more, two bigger than any other"          # an uneven divide: the part of five or more, two bigger than any other and not round the back, is the main team (R-421: NwAy v SKT 14:50, SKT's five pushing NwAy's front door; his marks on Men v Apes 3:10 to 7:00; R-335 and R-355 keep the even 4 v 4). "Not round the back" was taken out on 2026-11-15 and put back: without it hdm's four-player split of hdm v hook 7:12 to 10:30, with a fifth player near it, was read as hdm's main team
                    # Where the parts stand against their own base (Denning, 2026-11-17: a guide to the reading, not a ruling, and not to be applied strictly). "Splits are
                    # almost never going to be in their own base. Mainteams can end up basically anywhere on the map. A small group of players in their own base when
                    # their mainteam is elsewhere is most likely going to be a defense. A split will basically never be in their own base except when they are leaving
                    # or returning." So a part at home is the main team or a defence, never the split. Read as: where more of the team stand at home than in any part
                    # away from home, and the engine's main team is a part away, the part at home is the main team (R-513, read until now only against a part on the front
                    # lane; R-487); and where the engine's main team is a part at home and a part away is bigger than all the players at home together, that part is the
                    # main team and those at home are defending. Either must have stood for JOIN_S (a player a step outside his base, or a step apart from his group, for
                    # a few seconds turns nothing over: RJT v RACK 6:16, the push team and the defence team of R-487). Not strict: an even divide is left to the flags and
                    # the stand side (R-335), and a base that is held in to R-506 below (five who leave a held base are a split to deal with at once)
                    if HOME_GUIDE:
                        mine = [a for a in prev if a in live]
                        at_h = [a for a in live if self.at_home(a, u, tm)]
                        aw = max((g for g in cand if not any(a in at_h for a in g)), key=len, default=[])
                        hm_ = max((g for g in gs if all(a in at_h for a in g)), key=len, default=[])
                        g1 = bool(mine) and bool(hm_) and not any(a in at_h for a in mine) and len(at_h) > len(aw) and len(at_h) >= 3
                        g2 = bool(mine) and bool(aw) and all(a in at_h for a in mine) and len(aw) > len(at_h) and len(self.in_base_of(tm, u)) < MAIN_BIG and not held
                        # ... and, with `common.MAIN_BUILD` (round 7, the name's step N2; Fable Analysis 36's read 4; R-1112, R-1113, R-506): the part away is not round
                        # the back, as R-421's `big` asks of its part. Five who go round the back while three stay home are a split (Apes v cope 6:28 to 9:54; hdm v
                        # Men 26:10, the Mesmer joining a split of four); the hold kept this clause's one-reading answer as a name that stays
                        if common.MAIN_BUILD: g2 = g2 and vote(aw) >= 0
                        guide = (guide[0] + 1 if g1 else 0, guide[1] + 1 if g2 else 0)
                        if guide[0] * SPLIT_STEP >= JOIN_S: prev, guide = frozenset(hm_), (0, 0); why = "his guide of the base: the part at home"
                        elif guide[1] * SPLIT_STEP >= JOIN_S: prev, guide = frozenset(aw), (0, 0); why = "his guide of the base: the larger part away"
                else: guide = (0, 0)
                # R-506 (asked whether or not the engine reads the team as divided: five of seven leaving are most of the team, 옷옷옷옷 v RACK 8:11): players who go out round the back while three or more of their team stay at home are a split, whatever their number, and the part at home is the main team (옷옷옷옷 v RACK 4:30, 8:11, 9:52: five of RACK out of the back door, three in the pit: "clear split of 5")
                # (the base is held in: the enemy's main team, five or more of them, stands in it; three of theirs there are a split of theirs that is being defended. Which way they left is not asked: on Isle of Solitude they go out by the teleporter)
                homes = [g for g in gs if len(g) >= 2 and all(self.at_home(a, u, tm) for a in g)]
                rest_ = [g for g in gs if len(g) >= 2 and g not in homes]
                if len(homes) == 1 and rest_ and len(self.in_base_of(tm, u)) >= MAIN_BIG and all(not any(self.at_home(a, u, tm) for a in g) for g in rest_): prev = held = frozenset(homes[0]); why = "R-506: a held base, the part at home"
                elif held:                                # ... and they stay a split when the enemy leaves the base to go after them: until they are home again, or the part at home is gone
                    hg = max((g for g in gs if held & set(g)), key=lambda g: len(held & set(g)), default=None)
                    away = [a for a in live if a not in held and not self.at_home(a, u, tm)]
                    if hg is not None and len(away) >= 2 and sum(self.at_home(a, u, tm) for a in hg) >= 2: prev = frozenset(hg); why = "R-506: still held, the part at home"
                    else: held = frozenset()
                out[u] = prev; WHY[u] = why
            if HOLD:
                # The hold of the name (the main-team rebuild, step 4; Fable Analysis 30's reads 1 to 3; R-579, R-1111; `common.MAIN_BUILD`). The answers above are
                # untouched; only what is told changes. An answer is a move when it shares fewer than half of the larger of the two sets with the name as told
                # (count 0d's test). An answer that is no move is told as it is. A move is the new name, and it holds when answers that are no move from it run from
                # that reading to JOIN_S on or more, a run of moves from it shorter than JOIN_S not counted (as `held` in `_followed`): the name then moves at that
                # reading. It also moves when every answer for JOIN_S is a move from the told name, though no one new name holds (A to B to C). Otherwise the told
                # name stays, as its living players. An answer of nobody (R-392) is told as it is and is neutral in a wait. Every lasting move keeps its line.
                told, ref, moves, times, need = {}, None, [], sorted(out), JOIN_S // SPLIT_STEP
                def is_move(ans, r):
                    if not ans: return None
                    return 2 * len(ans & r) < max(len(ans), len(r))
                for i, u in enumerate(times):
                    ans = out[u]
                    if not ans: told[u] = ans; continue
                    if ref is None or not is_move(ans, ref): told[u] = ref = ans; continue
                    last, holds = u, None
                    for v in times[i + 1:]:
                        mv = is_move(out[v], ans)
                        if mv is None: continue
                        if not mv: last = v
                        elif v - last >= JOIN_S: holds = False; break
                        if last - u >= JOIN_S: holds = True; break
                    if holds is None: holds = True            # the match ends inside the wait, as `held` has it
                    if holds: moves.append((u, WHY.get(u), "the new name holds JOIN_S")); told[u] = ref = ans; continue
                    if all(is_move(out[v], ref) is not False for v in times[i:i + need + 1]): moves.append((u, WHY.get(u), "a move for JOIN_S, no one name")); told[u] = ref = ans
                    else: told[u] = frozenset(a for a in ref if self.AL[a][u])
                self.__dict__.setdefault("_mt_moves", {})[tm] = moves
                out = told
            self.__dict__.setdefault("_mt_why", {})[tm] = WHY
            self._mt[tm] = out; self._lost[tm] = lost
        return self._mt[tm][t - t % SPLIT_STEP]

    def name_label(self, tm):
        """His order of the main team's name as a label (round 8, the label step; R-1129 to R-1133; Fable Analysis 42's read 4, section 1; ENGINE_NOTES 53).
        A copy of `main_team` as `r8-cut` 044d6e02 has it with his order on (`common.NAME_BUILD` "Y2" there): together, the dead counted as apart; round the
        back (R-1123, R-1130); the 7 Monk's part, the Prot's where there is no 7 Monk or he is dead (R-1131); the flags; size last (R-1133); no rule of a base
        held in (R-1132); the players not round the back hold the name when no part of two or more is left; R-392 and the hold of the told name as in
        `main_team`. Read by nothing but `name_labels`, the stored fact: no play, no split record and no other name reads it (R-496). {reading: (the name as
        told, the reading's answer, the line that gave the answer)}."""
        if tm not in self.__dict__.setdefault("_lbl", {}):
            st, hall = self.st, self.hall
            to_stand = hall.to(hall.stand) if hall is not None else {}
            far = lambda ids, u: statistics.fmean(to_stand.get(hall.snap(self.P[a][u]), 1e5) for a in ids)
            monks = lambda ids: sum(1 for a in ids if self.m.A[a].get("p") == "Monk")
            lives = [(L["start"], set(L["serious"])) for L in self.flag_lives() if L["team"] == tm]
            def flags(g, u):
                i = sum(1 for s_, _ in lives if s_ <= u)
                return sum(len(c & set(g)) for _, c in lives[max(i - 3, 0):i + 2])
            out, prev, together, held = {}, frozenset(), True, frozenset()
            import common
            HOLD, WHY = common.MAIN_BUILD, {}                 # the hold of the name (below), and the line that gave each reading's answer
            # His order of 12 December 2026 (`common.NAME_BUILD` "Y2"; R-1129 to R-1133; Fable Analysis 42's reads 1 and 2; measured as order Y2 in `r8-name-monks`): a divided
            # team is judged afresh at each reading: together; round the back (R-1123, R-1130: a part most of which stands on the other team's ground and last went through
            # a back door is the split, unless it is the team that stood together when it came round the back); the 7 Monk's part, the Prot's where there is no 7 Monk or
            # he is dead (R-1131; a part of two or more); the flags; size last (R-1133). No rule of a base held in (R-1132). R-392 and the hold of the told name as before.
            # The two mends of read 2: "together" is all but two of the team, the dead counted as apart (옷옷옷옷 v RACK 8:11: five of seven living out of their base are not
            # the team together); and when every part of two or more is round the back, the players who are not hold the name, scattered or not (Men v hold 10:40)
            ORDER = True                                      # his order, always: this function is the label and nothing else
            role_ = lambda a: self.m.role(a).split(" ", 1)[1]
            bl = [a for a in st.players[tm] if common.backline_monk(self.m, a)]
            m7 = next((a for a in bl if role_(a) == "7 Monk"), None); m6 = next((a for a in bl if role_(a) == "Prot"), None)
            back_at = lambda g, t_: 2 * sum(1 for a in g if self.AL[a][t_] and self._deep(a, t_) and self.lane(a, t_) == "back") > len(g)
            came_back = frozenset()
            guide = (0, 0)                                    # for how many readings running a part at home has been the larger part with the main team away, and the main team the smaller part at home (see below)
            fallen, lost = set(), {}                          # main team players who died as main team and are still dead (R-392)
            for u in range(0, self.T + 1, SPLIT_STEP):
                live = [a for a in st.players[tm] if self.AL[a][u]]
                why = "kept: no line set it"
                fallen = {a for a in fallen | set(prev) if not self.AL[a][u]}
                lost[u] = len(fallen)
                gs = []
                for a in live:
                    hit = [g for g in gs if any(d(self.P[a][u], self.P[b][u]) < FIGHT_LINK for b in g)]
                    gs = [g for g in gs if g not in hit] + [[a] + [x for g in hit for x in g]]
                gs.sort(key=len, reverse=True)
                if not gs: out[u] = prev; WHY[u] = "nobody in a part: kept"; continue
                if fallen and not (prev & set(gs[0])) and len(gs[0]) < max(len(live) + len(fallen) - 2, 2):
                    # R-392: the others are the bigger part of the living team only because the main team's players died.
                    # They do not become the main team: it stays its survivors, or nobody, until its dead are back or the groups rejoin
                    ov = max(gs, key=lambda g: (len(prev & set(g)), len(g)))
                    if prev & set(ov): prev = frozenset(ov)
                    out[u] = prev if any(self.AL[a][u] for a in prev) else frozenset(); WHY[u] = "R-392: its dead main team stays the main team (survivors, or nobody)"; continue
                if len(gs[0]) >= max((len(st.players[tm]) if ORDER else len(live)) - 2, 2) or len(gs) == 1:
                    prev, together = frozenset(gs[0]), True; why = "together: all but two of the team in one part" if ORDER else "together: all but two of the living in one part"
                    came_back = frozenset(gs[0]) if ORDER and back_at(gs[0], u) else frozenset()
                elif ORDER:
                    cand = [g for g in gs if len(g) >= 2] or gs
                    if came_back and not any(back_at(g, u) and 2 * len(came_back & set(g)) > len(g) for g in gs): came_back = frozenset()
                    split_ = lambda g: back_at(g, u) and not (came_back and 2 * len(came_back & set(g)) > len(g))
                    gm = m7 if m7 is not None and self.AL[m7][u] else (m6 if m6 is not None and self.AL[m6][u] else None)
                    gname = "the 7 Monk" if gm is not None and gm == m7 else "the Prot"
                    mp = next((g for g in cand if gm is not None and gm in g), None)
                    left = [g for g in cand if not split_(g)]
                    best = None
                    if not left and any(len(g) >= 2 for g in gs):      # every part of two or more is round the back: the players who are not hold the name, scattered or not
                        rest_ = [a for g in gs if not split_(g) for a in g]
                        if rest_: best, why = rest_, "round the back: every part of two or more is there, the players who are not hold the name"
                    if best is not None: pass
                    elif len(left) == 1: best, why = left[0], "round the back, the other part"
                    elif mp is not None and mp in (left or cand): best, why = mp, f"the part with {gname}"
                    if best is None:
                        pool = left or cand
                        best = max(pool, key=lambda g: (flags(g, u), len(g)))
                        fs = sorted((flags(g, u) for g in pool), reverse=True)
                        why = "the flags" if len(fs) > 1 and fs[0] > fs[1] else "size"
                    prev, together = frozenset(best), False
                elif together:                                # the team divides here: judged 30 s on, once the parts have formed
                    v = min(u + 30, self.T)
                    later = []
                    for a in [a for a in live if self.AL[a][v]]:
                        hit = [g for g in later if any(d(self.P[a][v], self.P[b][v]) < FIGHT_LINK for b in g)]
                        later = [g for g in later if g not in hit] + [[a] + [x for g in hit for x in g]]
                    cand = [g for g in later if len(g) >= 2] or later or gs
                    # the main team that stood together divides: it is one of the parts it divides into. Players who were away from it all along (a runner and the
                    # player with him at the stand) do not become the main team because the others spread out (his marks on HC v Team 13:20 to 14:06: six of HC stand
                    # together at Team's back door at 13:24, and when two of them step back the two at the stand were read as HC's main team, by their flags)
                    # ("away all along" is one or two players: three at home, resurrected there or left there, are a part of the team: xxx v Men 2:36, his "Men have FOUR on split")
                    of_it = [g for g in cand if 2 * len(prev & set(g)) >= len(g)]
                    if of_it and len(prev) >= max(len(live) - 2, 2) and sum(len(g) for g in cand if g not in of_it) <= 2: cand = of_it
                    if u < 60: key = {id(g): far(g, v) for g in cand}
                    else:                                     # who walks away is read a minute on: a split takes time to get going
                        w = min(u + 60, self.T)
                        key = {id(g): d(self.centre(g, u), self.centre([a for a in g if self.AL[a][w]] or g, w if any(self.AL[a][w] for a in g) else v)) for g in cand}
                    ks = sorted(key.values())
                    stays = lambda g: 2 if len(ks) > 1 and key[id(g)] == ks[0] and ks[1] - ks[0] > 2000 else 0
                    own = {id(g): list(g) for g in cand}      # a lone runner counts for the part he comes back to
                    for a in [a for a in live if self.AL[a][v] and not any(a in g for g in cand)]:
                        for w in range(v, min(v + 60, self.T) + 1, 4):
                            hit = next((g for g in cand if self.AL[a][w] and any(self.AL[b][w] and d(self.P[a][w], self.P[b][w]) < FIGHT_LINK for b in g)), None)
                            if hit is not None: own[id(hit)].append(a); break
                    best = set(max(cand, key=lambda g: (flags(own[id(g)], u) + stays(g), monks(g), len(g))))
                    pick = max(gs, key=lambda g: (len(best & set(g)), len(g)))
                    prev, together = frozenset(pick), False; why = "the divide judged: flags run, which part stays (30 and 60 s on), monks, size"
                else:                                         # divided: the main team is the group its players are in
                    ov = sorted(((len(prev & set(g)), flags(g, u), len(g), g) for g in gs), key=lambda x: (-x[0], -x[1], -x[2]))
                    if ov[0][0] >= 1: prev = frozenset(ov[0][3]); why = "divided: the part most of its players are in"
                    else: prev = frozenset(); why = "divided: none of its players in any part"
                if not together and not ORDER:                # one part on the front lane and the others round the back: that part
                    cand = [g for g in gs if len(g) >= 2]
                    vote = lambda g: sum((self.lane(a, u) == "front") - (self.lane(a, u) == "back") for a in g)
                    fr = [g for g in cand if vote(g) > 0]
                    if len(fr) == 1 and len(cand) > 1 and all(vote(g) < 0 for g in cand if g is not fr[0]):
                        # ... unless the main team itself is what went round the back: five or more of its players are there, two more than the part on the front lane
                        # (R-487; his marks on HC v Team 13:20 to 14:20, "this is mainteam pushing backdoor": six of HC stood together at Team's back door, and the
                        # two or three at the stand, the runner among them, were read as its main team). A split of four with a fifth player near it has not been
                        # the main team and stays a split (hdm v hook 7:12 to 10:30)
                        was = out.get(u - SPLIT_STEP, frozenset())
                        rear = [a for a in live if a in was and a not in fr[0] and self.lane(a, u) == "back" and self._deep(a, u)]      # on the enemy's ground: a monk trailing at his own back footies is not there (xxx v Men 2:36)
                        prev = frozenset(rear) if len(rear) >= MAIN_BIG and len(rear) >= len(fr[0]) + 2 else frozenset(fr[0]); why = "R-487: five or more of it round the back" if len(rear) >= MAIN_BIG and len(rear) >= len(fr[0]) + 2 else "the front lane: one part on it, the others round the back"
                        # ... and unless a larger part of the team is at home: R-335's stand side decides an even divide only, and the main team is usually the larger
                        # group (R-487). A team standing in its own pit has not gone round the back (R-513; his words on Men v hold 18:20, where four and then five of
                        # hold stood in their pit against Men's main team at their doors and two, then three, went out by the front: "Hold very clearly has a 5 man
                        # mainteam defending it's base", the engine having read the two at Men's front door as hold's main team)
                        hm = [g for g in cand if g is not fr[0] and len(g) > len(fr[0]) and all(self.at_home(a, u, tm) for a in g)]
                        if hm: prev = frozenset(max(hm, key=len)); why = "R-513: a larger part at home"
                    big = [g for g in cand if len(g) >= MAIN_BIG and all(len(g) >= len(h) + 2 for h in gs if h is not g) and vote(g) >= 0]
                    if big: prev = frozenset(big[0]); why = "R-421: the part of five or more, two bigger than any other"          # an uneven divide: the part of five or more, two bigger than any other and not round the back, is the main team (R-421: NwAy v SKT 14:50, SKT's five pushing NwAy's front door; his marks on Men v Apes 3:10 to 7:00; R-335 and R-355 keep the even 4 v 4). "Not round the back" was taken out on 2026-11-15 and put back: without it hdm's four-player split of hdm v hook 7:12 to 10:30, with a fifth player near it, was read as hdm's main team
                    # Where the parts stand against their own base (Denning, 2026-11-17: a guide to the reading, not a ruling, and not to be applied strictly). "Splits are
                    # almost never going to be in their own base. Mainteams can end up basically anywhere on the map. A small group of players in their own base when
                    # their mainteam is elsewhere is most likely going to be a defense. A split will basically never be in their own base except when they are leaving
                    # or returning." So a part at home is the main team or a defence, never the split. Read as: where more of the team stand at home than in any part
                    # away from home, and the engine's main team is a part away, the part at home is the main team (R-513, read until now only against a part on the front
                    # lane; R-487); and where the engine's main team is a part at home and a part away is bigger than all the players at home together, that part is the
                    # main team and those at home are defending. Either must have stood for JOIN_S (a player a step outside his base, or a step apart from his group, for
                    # a few seconds turns nothing over: RJT v RACK 6:16, the push team and the defence team of R-487). Not strict: an even divide is left to the flags and
                    # the stand side (R-335), and a base that is held in to R-506 below (five who leave a held base are a split to deal with at once)
                    if HOME_GUIDE:
                        mine = [a for a in prev if a in live]
                        at_h = [a for a in live if self.at_home(a, u, tm)]
                        aw = max((g for g in cand if not any(a in at_h for a in g)), key=len, default=[])
                        hm_ = max((g for g in gs if all(a in at_h for a in g)), key=len, default=[])
                        g1 = bool(mine) and bool(hm_) and not any(a in at_h for a in mine) and len(at_h) > len(aw) and len(at_h) >= 3
                        g2 = bool(mine) and bool(aw) and all(a in at_h for a in mine) and len(aw) > len(at_h) and len(self.in_base_of(tm, u)) < MAIN_BIG and not held
                        # ... and, with `common.MAIN_BUILD` (round 7, the name's step N2; Fable Analysis 36's read 4; R-1112, R-1113, R-506): the part away is not round
                        # the back, as R-421's `big` asks of its part. Five who go round the back while three stay home are a split (Apes v cope 6:28 to 9:54; hdm v
                        # Men 26:10, the Mesmer joining a split of four); the hold kept this clause's one-reading answer as a name that stays
                        if common.MAIN_BUILD: g2 = g2 and vote(aw) >= 0
                        guide = (guide[0] + 1 if g1 else 0, guide[1] + 1 if g2 else 0)
                        if guide[0] * SPLIT_STEP >= JOIN_S: prev, guide = frozenset(hm_), (0, 0); why = "his guide of the base: the part at home"
                        elif guide[1] * SPLIT_STEP >= JOIN_S: prev, guide = frozenset(aw), (0, 0); why = "his guide of the base: the larger part away"
                else: guide = (0, 0)
                # R-506 (asked whether or not the engine reads the team as divided: five of seven leaving are most of the team, 옷옷옷옷 v RACK 8:11): players who go out round the back while three or more of their team stay at home are a split, whatever their number, and the part at home is the main team (옷옷옷옷 v RACK 4:30, 8:11, 9:52: five of RACK out of the back door, three in the pit: "clear split of 5")
                # (the base is held in: the enemy's main team, five or more of them, stands in it; three of theirs there are a split of theirs that is being defended. Which way they left is not asked: on Isle of Solitude they go out by the teleporter)
                homes = [g for g in gs if len(g) >= 2 and all(self.at_home(a, u, tm) for a in g)]
                rest_ = [g for g in gs if len(g) >= 2 and g not in homes]
                if ORDER: pass                                # R-1132: no rule of a base held in
                elif len(homes) == 1 and rest_ and len(self.in_base_of(tm, u)) >= MAIN_BIG and all(not any(self.at_home(a, u, tm) for a in g) for g in rest_): prev = held = frozenset(homes[0]); why = "R-506: a held base, the part at home"
                elif held:                                # ... and they stay a split when the enemy leaves the base to go after them: until they are home again, or the part at home is gone
                    hg = max((g for g in gs if held & set(g)), key=lambda g: len(held & set(g)), default=None)
                    away = [a for a in live if a not in held and not self.at_home(a, u, tm)]
                    if hg is not None and len(away) >= 2 and sum(self.at_home(a, u, tm) for a in hg) >= 2: prev = frozenset(hg); why = "R-506: still held, the part at home"
                    else: held = frozenset()
                out[u] = prev; WHY[u] = why
            answer = out                                      # each reading's answer, before the hold tells it
            if HOLD:
                # The hold of the name (the main-team rebuild, step 4; Fable Analysis 30's reads 1 to 3; R-579, R-1111; `common.MAIN_BUILD`). The answers above are
                # untouched; only what is told changes. An answer is a move when it shares fewer than half of the larger of the two sets with the name as told
                # (count 0d's test). An answer that is no move is told as it is. A move is the new name, and it holds when answers that are no move from it run from
                # that reading to JOIN_S on or more, a run of moves from it shorter than JOIN_S not counted (as `held` in `_followed`): the name then moves at that
                # reading. It also moves when every answer for JOIN_S is a move from the told name, though no one new name holds (A to B to C). Otherwise the told
                # name stays, as its living players. An answer of nobody (R-392) is told as it is and is neutral in a wait. Every lasting move keeps its line.
                told, ref, moves, times, need = {}, None, [], sorted(out), JOIN_S // SPLIT_STEP
                def is_move(ans, r):
                    if not ans: return None
                    return 2 * len(ans & r) < max(len(ans), len(r))
                for i, u in enumerate(times):
                    ans = out[u]
                    if not ans: told[u] = ans; continue
                    if ref is None or not is_move(ans, ref): told[u] = ref = ans; continue
                    last, holds = u, None
                    for v in times[i + 1:]:
                        mv = is_move(out[v], ans)
                        if mv is None: continue
                        if not mv: last = v
                        elif v - last >= JOIN_S: holds = False; break
                        if last - u >= JOIN_S: holds = True; break
                    if holds is None: holds = True            # the match ends inside the wait, as `held` has it
                    if holds: moves.append((u, WHY.get(u), "the new name holds JOIN_S")); told[u] = ref = ans; continue
                    if all(is_move(out[v], ref) is not False for v in times[i:i + need + 1]): moves.append((u, WHY.get(u), "a move for JOIN_S, no one name")); told[u] = ref = ans
                    else: told[u] = frozenset(a for a in ref if self.AL[a][u])
                self.__dict__.setdefault("_lbl_moves", {})[tm] = moves
                out = told
            pass
            self._lbl[tm] = (out, answer, WHY)
        return self._lbl[tm]

    def name_labels(self):
        """The stored fact of the label (`name_label`): for each team, stretches of the readings with one name and one test, [{"team", "t0", "t1", "who", "test"}].
        "who" is the name as told (its living players' roles); "test" is the line of his order that named it, or "the hold: the name as told is kept" where the
        hold kept a name the reading's answer had left. Read by nothing (R-496)."""
        m, rows = self.m, []
        for tm in self.st.teams:
            told, answer, WHY = self.name_label(tm)
            cur = None
            for u in sorted(told):
                who = sorted(m.roles[a] for a in told[u] if self.AL[a][u])
                test = WHY.get(u, "") if told[u] == answer.get(u) else "the hold: the name as told is kept"
                if cur is not None and cur["who"] == who and cur["test"] == test and cur["t1"] == u - SPLIT_STEP: cur["t1"] = u; continue
                cur = {"team": m.tag[tm], "t0": u, "t1": u, "who": who, "test": test}; rows.append(cur)
        return rows

    def _names_main(self, tm):
        """The main team of the names (round 6, item 2; Fable Analysis 28's fourth read): for the stored names only, never for a play. At each
        reading the judgement is `main_team`'s as it stands; the name is on the followed group (`_team_groups`) holding most of the players it
        names, and moves to another group only when the judgement has named that other group for JOIN_S, dated from the second it began (R-579,
        as every other change is dated). No hindsight over a stretch (tried: a vote over the whole time a team stays divided carried the name back
        to a parting and went against R-561, where the name changes hands inside such a stretch). Where its group is gone, merged into another
        or all dead, the name goes with its players, or to the judgement's group. {reading: group label or None}."""
        K = self.__dict__.setdefault("_nmain", {})
        if tm in K: return K[tm]
        TGm, S = self._team_groups()[tm], SPLIT_STEP
        times = list(range(0, self.T + 1, S))
        def judged(u):
            c = collections.Counter(TGm[u][a] for a in self.main_alive(tm, u) if a in TGm[u])
            return c.most_common(1)[0][0] if c else None
        J = [judged(u) for u in times]
        need = JOIN_S // S
        cur, was, out = None, [], {}
        for i, u in enumerate(times):
            gids = set(TGm[u].values())
            if cur is None or cur not in gids:
                c = collections.Counter(TGm[u][a] for a in was if a in TGm[u])
                cur = c.most_common(1)[0][0] if c else J[i]
            elif J[i] is not None and J[i] != cur and i + need < len(J) and all(x is not None and x != cur for x in J[i:i + need + 1]): cur = J[i]      # another group named for JOIN_S (its label may change as it takes players in)
            was = [a for a, l in TGm[u].items() if l == cur] if cur is not None else []
            out[u] = cur
        K[tm] = out
        return out

    def main_alive(self, tm, t):
        """The living players of the main team of R-335 (`main_team`) at second t: what the facts read as a team's main group, in place of the largest
        group (`MAIN`), which is another group in about 7% of team-seconds (item 14c; c42b: Men v HC 9:29 put HC's dead 8 Monk "with" four players
        9,000 away). `main_team` keeps its dead (R-392); this set does not, as `MAIN` did not."""
        u = min(max(int(t), 0), self.T)
        return frozenset(a for a in self.main_team(tm, u) if self.AL[a][u])

    # ---- which groups are which (round 6, item 2; R-335, R-1091 to R-1094)
    def _team_groups(self):
        """Each team's groups through the match (R-1093: a team in two groups is two teams until they properly merge; R-1094: merged from the second a
        monk of either group is in casting range of one of the other group's players, held JOIN_S). {team: [per second {player: group label}]}.
        The groups of one second: a team's living players, two of them together when one is a monk (`_healers`) within CAST_R of the other; and two
        players neither of whom is in casting range of one of his own monks, when they stand within FIGHT_LINK of each other (four damage dealers
        running to a base together; Fable Analysis 28, the reach the old groups use): a group with a monk in it takes a player in only by R-1094's
        test. Chained. Followed as the fights are (`_followed`): two groups are one when the groups of the
        second hold most of each together for JOIN_S, dated from the second they met, and a part is a group of its own when they hold it apart for
        JOIN_S, dated from the second it parted, breaks shorter than JOIN_S not counted either way (R-579). A player back from the dead is with the
        group he stands in, or a group of his own."""
        if getattr(self, "_tg", None) is not None: return self._tg
        m, P, AL, T = self.m, self.P, self.AL, self.T
        H, out = self._healers(), {}
        for tm in self.st.teams:
            pl, comp = self.st.players[tm], []
            for u in range(T + 1):
                live = [a for a in pl if AL[a][u] and P[a][u]]
                link = collections.defaultdict(set)
                R_ = {(a, b): self._reach(P[a][u], P[b][u]) for i, a in enumerate(live) for b in live[i + 1:]}
                rr = lambda a, b: R_[(a, b)] if (a, b) in R_ else R_[(b, a)]
                loose = {a for a in live if a not in H and not any(b in H and b != a and rr(a, b) < CAST_R for b in live)}      # in casting range of none of his own monks
                for (a, b), r in R_.items():
                    if (r < CAST_R and (a in H or b in H)) or (r < FIGHT_LINK and a in loose and b in loose): link[a].add(b); link[b].add(a)
                of, k = {}, 0
                for a in live:
                    if a in of: continue
                    todo = [a]
                    while todo:
                        x = todo.pop()
                        if x in of: continue
                        of[x] = k; todo += [y for y in link[x] if y not in of]
                    k += 1
                comp.append(of)
            def home(u, xs):
                c = collections.Counter(comp[u][x] for x in xs if x in comp[u])
                live = sum(1 for x in xs if AL[x][u])
                k = c.most_common(1)
                return k[0][0] if k and 2 * k[0][1] > live else None
            def one(u, xs, ys):
                h = home(u, xs)
                return h is not None and h == home(u, ys)
            def apart(u, xs, ys):                             # the group of the second that holds most of xs holds nobody of ys
                h = home(u, xs)
                return h is not None and not any(comp[u].get(y) == h for y in ys)
            def held(t, holds):
                if not holds(t): return False
                last, gap = t, 0
                for u in range(t + 1, T + 1):
                    if holds(u): last, gap = u, 0
                    else:
                        gap += 1
                        if gap >= JOIN_S: return False
                    if last - t >= JOIN_S - 1: return True
                return True
            lab, nxt, fol = {}, 0, []
            for t in range(T + 1):
                lab = {a: g for a, g in lab.items() if AL[a][t] and a in comp[t]}
                mem = collections.defaultdict(set)
                for a, g in lab.items(): mem[g].add(a)
                for g, xs in list(mem.items()):               # a group that divides
                    parts = collections.defaultdict(set)
                    for a in xs: parts[comp[t][a]].add(a)
                    if len(parts) < 2: continue
                    main = max(parts.values(), key=lambda q: (len(q), -min(q)))
                    for q in parts.values():
                        if q is main: continue
                        if held(t, lambda u, q=frozenset(q), rest=frozenset(mem[g] - q): apart(u, q, rest)):
                            nxt += 1
                            for a in q: lab[a] = nxt
                            mem[g] -= q; mem[nxt] = set(q)
                byc = collections.defaultdict(set)
                for a, g in lab.items(): byc[comp[t][a]].add(g)
                for c, gs in byc.items():                     # two groups that merge (R-1094)
                    gs = sorted(gs, key=lambda g: (-len(mem[g]), g))
                    for g in gs[1:]:
                        if mem[g] and mem[gs[0]] and held(t, lambda u, A=frozenset(mem[gs[0]]), B=frozenset(mem[g]): one(u, A, B)):
                            for a in mem[g]: lab[a] = gs[0]
                            mem[gs[0]] |= mem[g]; mem[g] = set()
                for a in pl:                                  # the start of the match, and a player back from the dead
                    if a in lab or a not in comp[t]: continue
                    gs = collections.Counter(lab[b] for b in lab if comp[t][b] == comp[t][a])
                    if gs: g = gs.most_common(1)[0][0]
                    else: nxt += 1; g = nxt
                    lab[a] = g; mem[g].add(a)
                fol.append(dict(lab))
            out[tm] = fol
        self._tg = out
        return out

    def _named(self):
        """Which groups are which, every SPLIT_STEP (round 6, item 2). {second: [group]}, a group {"tm", "gid", "ids", "name", "answer", "reach", "trade"}:
          main    the group that carries the main team's name (`_names_main`: the group holding most of the main team of R-335, moved only when the
                  judgement has named another group for JOIN_S). The names' own: the plays read `main_team` as it is.
          split   any other group most of whose players stand on the enemy's ground (R-1093: the other group is the split, whichever is larger and
                  whichever walked away; it is a split while it hits nothing); it stays a split on its way off that ground until it is back with
                  its team, dead, or on its own ground. `answer`: the enemy players in its fight (`_followed`: R-1093, the defenders fighting it),
                  and those who were, and are in no fight since, while it goes off their ground in front of them (R-1092: an answer that follows a
                  split home stays the answer). `reach`: while it stands on their ground, the enemy players who are not its answer, are in no fight,
                  and stand on that ground: its danger, not its answer (R-1093; told without a distance, Claude's reading: item 2b stores the walked
                  seconds). `trade`: the other team has a split out
                  too and the two are not fighting each other (R-1091: both are splits, neither is the answer).
          answer  a group, not the main team, most of whose players are the answer of an enemy split; so too when it has followed that split onto
                  the enemy's ground, while that split stands (R-1092); after that it is a split.
          apart   any other group (a runner, players walking back from the base res, players left at home)."""
        if getattr(self, "_nm", None) is not None: return self._nm
        st, m, AL, T, S = self.st, self.m, self.AL, self.T, SPLIT_STEP
        TG, F = self._team_groups(), self._followed()
        foe_of = lambda tm: next(k for k in st.teams if k != tm)
        def on_ground(ids, t, side):
            return 2 * sum(1 for a in ids if self.place_at(a, t)[1] == side) > len(ids)
        out, ans, live_split = {}, {}, set()                  # ans: {(team, group label of a split): its answer}; live_split: the splits standing a reading ago
        for t in range(0, T + 1, S):
            groups = {tm: collections.defaultdict(set) for tm in st.teams}
            for tm in st.teams:
                for a, g in TG[tm][t].items(): groups[tm][g].add(a)
            main_g = {tm: self._names_main(tm)[t] for tm in st.teams}
            there = {(tm, g): on_ground(ids, t, st.side.get(foe_of(tm))) for tm in st.teams for g, ids in groups[tm].items() if st.side.get(foe_of(tm)) is not None}
            # a split: a group, not the main team, on the enemy's ground; and it stays a split on its way off it, until it is back with its team, dead, or home
            cand = {k for k in there if k[1] != main_g[k[0]] and (there[k] or (k in live_split and not on_ground(groups[k[0]][k[1]], t, st.side.get(k[0]))))}
            was = {b: k for k, bs in ans.items() if k in cand for b in bs}      # who was an answer a reading ago, of a split that still stands
            answering = {k for k in cand if 2 * sum(1 for a in groups[k[0]][k[1]] if a in was) > len(groups[k[0]][k[1]])}      # R-1092: it followed the split home
            splits = cand - answering
            new_ans, fight_of = {}, {}
            for tm, g in splits:
                ids, foe = groups[tm][g], foe_of(tm)
                c = collections.Counter(F[t].get(a) for a in ids if F[t].get(a) is not None)
                fl = c.most_common(1)[0][0] if c else None
                fight_of[(tm, g)] = fl
                now = {b for b in st.players[foe] if AL[b][t] and fl is not None and F[t].get(b) == fl}
                # R-1092: those who were its answer and are in no fight keep the name while it goes off their ground in front of them. While it still stands on
                # their ground and they are not fighting it, they are in reach of it, not its answer (R-1093)
                keep = {b for b in ans.get((tm, g), ()) if AL[b][t] and b not in now and F[t].get(b) is None and not there[(tm, g)]}
                new_ans[(tm, g)] = now | keep
            ans, live_split = new_ans, set(splits)
            rows = []
            for tm in st.teams:
                foe = foe_of(tm)
                their = [k for k in splits if k[0] == foe]
                for g, ids in sorted(groups[tm].items()):
                    row = {"tm": tm, "gid": g, "ids": frozenset(ids), "name": "apart", "answer": frozenset(), "reach": frozenset(), "trade": False}
                    if g == main_g[tm]: row["name"] = "main"
                    elif (tm, g) in splits:
                        row["name"] = "split"; row["answer"] = frozenset(ans[(tm, g)])
                        row["reach"] = frozenset(b for b in st.players[foe] if there[(tm, g)] and AL[b][t] and b not in ans[(tm, g)] and F[t].get(b) is None and self.place_at(b, t)[1] == st.side[foe])
                        row["trade"] = any(fight_of.get(k) is None or fight_of.get(k) != fight_of[(tm, g)] for k in their)
                    elif any(2 * len(ids & ans[k]) > len(ids) for k in their) or (tm, g) in answering: row["name"] = "answer"
                    rows.append(row)
            out[t] = rows
        # A name changes only when the new name holds JOIN_S (R-579, as everything else is dated; Fable Analysis 28): read on each group's life away from
        # the main team. And a split is dated from its parting (R-1093: the other group is the split, "whichever walked away"): a group that comes to stand
        # on the enemy's ground in that life is a split from the second it parted, not from the second it arrived; one that never goes there stays apart
        # (players walking back from the base res, a runner, a group at home). A group that is an answer first and a split after keeps R-1092's dating.
        need = JOIN_S // S
        life = collections.defaultdict(list)
        for t in sorted(out):
            for row in out[t]: life[(row["tm"], row["gid"])].append((t, row))
        for key, seq in life.items():
            i = 0
            while i < len(seq):
                if seq[i][1]["name"] == "main": i += 1; continue
                j = i
                while j + 1 < len(seq) and seq[j + 1][1]["name"] != "main" and seq[j + 1][0] - seq[j][0] == S: j += 1
                run = [r for _, r in seq[i:j + 1]]
                raw = [r["name"] for r in run]
                def holds(k): return k + need <= len(raw) and all(x == raw[k] for x in raw[k:k + need])
                first = next((raw[k] for k in range(len(raw)) if holds(k)), collections.Counter(raw).most_common(1)[0][0])
                cur = first
                for k, r in enumerate(run):
                    if raw[k] != cur and holds(k): cur = raw[k]
                    r["name"] = cur
                names = [r["name"] for r in run]
                if "split" in names:                          # dated from its parting
                    k0 = names.index("split")
                    k = k0
                    while k > 0 and names[k - 1] == "apart": k -= 1
                    for r in run[k:k0]: r["name"] = "split"
                i = j + 1
        for t, rows in out.items():                           # the answer and those in reach of a split as it is named now
            sp = [r for r in rows if r["name"] == "split"]
            fl = {}
            for r in sp:
                c = collections.Counter(F[t].get(a) for a in r["ids"] if F[t].get(a) is not None)
                fl[id(r)] = c.most_common(1)[0][0] if c else None
            for r in rows:
                if r["name"] != "split": r["answer"], r["reach"], r["trade"] = frozenset(), frozenset(), False; continue
                foe = foe_of(r["tm"])
                if not r["answer"] and fl[id(r)] is not None: r["answer"] = frozenset(b for b in st.players[foe] if AL[b][t] and F[t].get(b) == fl[id(r)])
                r["trade"] = any(q["tm"] == foe and (fl[id(q)] is None or fl[id(q)] != fl[id(r)]) for q in sp)
        self._nm = out
        return out

    def named(self, t):
        """The groups at second t with their names (`_named`), read at the SPLIT_STEP at or before it."""
        return self._named()[min(max(int(t), 0), self.T) // SPLIT_STEP * SPLIT_STEP]

    def group_names(self):
        """The record of `_named` (round 6, item 2): one row a stretch in which a group keeps its name, {"tm", "team", "gid", "name", "t0", "t1", "who"
        (at its start), "n" (fewest and most players in it), "place" (at its start), "answer" and "reach" (each [role, from, to], a break of a reading
        closed), "trade"}. A stored fact: no play reads it."""
        m, S, N = self.m, SPLIT_STEP, self._named()
        open_, rows = {}, []
        def spans(seen):                                      # {player: [seconds]} -> [[role, from, to], ...]
            o = []
            for b, ts in seen.items():
                a0 = prev = ts[0]
                for u in ts[1:] + [None]:
                    if u is None or u - prev > 2 * S: o.append([m.roles[b], a0, prev]); a0 = u
                    prev = u
            return sorted(o, key=lambda x: (x[1], x[0]))
        def close(k):
            r = open_.pop(k)
            r["answer"], r["reach"] = spans(r.pop("_a")), spans(r.pop("_r"))
            rows.append(r)
        for t in sorted(N):
            now = set()
            for g in N[t]:
                k = (g["tm"], g["gid"], g["name"]); now.add(k)
                if k not in open_:
                    kind, side = collections.Counter(self.place_at(a, t) for a in g["ids"]).most_common(1)[0][0]
                    open_[k] = {"tm": g["tm"], "team": m.tag[g["tm"]], "gid": g["gid"], "name": g["name"], "t0": t, "t1": t, "who": sorted(m.roles[a] for a in g["ids"]),
                                "n": [len(g["ids"]), len(g["ids"])], "place": self.place_words(kind, side), "trade": False, "_a": collections.defaultdict(list), "_r": collections.defaultdict(list)}
                r = open_[k]
                r["t1"] = t; r["n"] = [min(r["n"][0], len(g["ids"])), max(r["n"][1], len(g["ids"]))]; r["trade"] = r["trade"] or g["trade"]
                for b in g["answer"]: r["_a"][b].append(t)
                for b in g["reach"]: r["_r"][b].append(t)
            for k in [k for k in open_ if k not in now]: close(k)
        for k in list(open_): close(k)
        return sorted(rows, key=lambda r: (r["t0"], r["tm"], r["gid"]))

    def two_groups(self, defended):
        """A team in two groups (round 11, item 2, step A; R-1093, R-1094, R-1134, R-1189): one row a spell in which a team stands in two or more
        groups of two or more living players. The groups are `_team_groups`' (apart by R-1094's test, the 12 s hold), followed by their players; none is
        named, split or main, here or anywhere it is read from (R-1134: a name cuts nothing). A record only: no play reads it.
        `defended`: the defenders' record (`jobs.split_defenders`) of the same match: who the told split plays count on the defence, entry by entry.

        A spell: {"tm", "team", "t0", "t1", "apart_s" (its seconds with two such groups; a break shorter than JOIN_S does not end it, R-350), "in_range"
        ([group, group, from, to]: a monk of either in casting range of a player of the other, too short for a merge), "groups"}. A group, for the seconds
        of the spell from its first to its last with two living players or more:
          gid      a number that tells it from the others, the same as `group_names`' (it says nothing of which is the main team)
          who      [second, its living players], each change dated; a living player out of it for less than JOIN_S and back has not left it (R-350)
          ground   [from, to, ground, place, door], where more than half of it stands, a change shorter than JOIN_S and back not told: "enemy" the enemy's
                   ground as the told splits read it (`_deep`: past the stand and the greater stand area, the field on their side included); "own" its own
                   doors, footmen, base or pit; else "field". `place`: "front door" or "back door" (its footmen with it), "inside" (the base or pit), "stand"
                   (the greater stand area with it) or "field". `door`: the door it stands at, or inside the one it came by (`lane`); None in the field: no
                   door is guessed there. `arrived`: the first second one of it stood at the enemy's doors, footmen, base or pit (R-440, R-1124), None if never
          acts     {enemy player: [act, from, to]}: what each enemy does about it, by the defenders' record's own reading (`jobs.split_acts`)
          enemy    [enemy group, from, to, players]: the enemy's groups with a player in casting range of it or trading with it, breaks under JOIN_S closed
          flag     {player: [kind, from, to]}: a flag job of one of its own, by the same reading
          told     [split play's id, "attacker" or "defender", from, to, players]: the told split plays that count players of it, every change dated."""
        import jobs
        m, st, S, over = self.m, self.st, SPLIT_STEP, int(self.over)
        role, TG, rows = m.roles, self._team_groups(), []
        H = self._healers()
        if len(defended) != len(self._split_fights): raise ValueError("two_groups: the defenders' record and the told split fights are not of one run (R-460)")
        def close(us):                                        # seconds -> [[from, to]], breaks shorter than JOIN_S closed
            out = []
            for u in us:
                if out and u - out[-1][1] <= JOIN_S: out[-1][1] = u
                else: out.append([u, u])
            return out
        def labels(tm):                                       # `_team_groups`' labels with a living player's absence shorter than JOIN_S filled (R-350)
            L = [dict(x) for x in TG[tm][:over + 1]]
            for a in st.players[tm]:
                last = None                                   # his label the second before, while he lives
                for u in range(over + 1):
                    k = L[u].get(a)
                    if k is None: last = None; continue
                    runs = None
                    if last is not None and k != last: runs = next((v for v in range(u + 1, min(u + JOIN_S, over + 1)) if L[v].get(a) in (None, last)), None)
                    if runs is not None and L[runs].get(a) == last:
                        for v in range(u, runs): L[v][a] = last
                        k = last
                    last = k
            return L
        def changes(times, at, step):                        # [[from, to, value]] at each change of `at(u)`, empty values left out
            out = []
            for u in times:
                v = at(u)
                if not v: continue
                if out and out[-1][2] == v and u - out[-1][1] == step: out[-1][1] = u
                else: out.append([u, u, v])
            return out
        def most(vals):
            c = collections.Counter(vals).most_common()
            return min((k for k, n in c if n == c[0][1]), key=str) if c else None
        LB = {tm: labels(tm) for tm in st.teams}
        for tm in st.teams:
            foe = next(k for k in st.teams if k != tm)
            own, theirs, pl = st.side.get(tm), st.side.get(foe), st.players[tm]
            if own is None or theirs is None: continue
            L, G = LB[tm], []
            for u in range(over + 1):
                g = collections.defaultdict(set)
                for a, k in L[u].items(): g[k].add(a)
                G.append(g)
            def stands(a, u):                                 # (ground, place, door) of one player
                k, sd = self.place_at(a, u)
                pl_ = "front door" if k.startswith("front") else "back door" if k.startswith("back") else "inside" if k in ("pit", "base") else "stand" if k in ("stand", "greater stand") else "field"
                dr = pl_.split(" ")[0] if pl_.endswith("door") else self.lane(a, u) if pl_ == "inside" else None
                return ("enemy" if self._deep(a, u) else "own" if sd == own and k in jobs.HOMEG else "field"), pl_, dr
            two = [u for u in range(over + 1) if sum(1 for xs in G[u].values() if len(xs) >= 2) >= 2]
            for t0, t1 in close(two):
                apart = [u for u in two if t0 <= u <= t1]
                row = {"tm": tm, "team": m.tag[tm], "t0": t0, "t1": t1, "apart_s": len(apart), "in_range": [], "groups": []}
                gids = sorted({k for u in apart for k, xs in G[u].items() if len(xs) >= 2})
                for i, k1 in enumerate(gids):
                    for k2 in gids[i + 1:]:
                        hit = lambda u: any((a in H or b in H) and self._reach(self.P[a][u], self.P[b][u]) < CAST_R for a in G[u].get(k1, ()) for b in G[u].get(k2, ()))
                        row["in_range"] += [[k1, k2, a, b] for a, b, _ in changes(apart, hit, 1)]
                for k in gids:
                    us = [u for u in apart if len(G[u].get(k, ())) >= 2]
                    g0, g1 = us[0], us[-1]
                    at = lambda u: frozenset(G[u].get(k, ()))
                    who = [(a, v) for a, _, v in changes(range(g0, g1 + 1), lambda u: (at(u),), 1)]
                    times = list(range(g0 + g0 % S, g1 + 1, S)) or [g0 - g0 % S]
                    # where it stands
                    gr = []
                    for u in times:
                        v = [stands(a, u) for a in at(u)]
                        if not v: continue
                        ks = collections.Counter(x[0] for x in v)
                        g = next((x for x in ("enemy", "own", "field") if 2 * ks[x] > len(v)), "field")
                        in_ = [x for x in v if x[0] == g] or v      # no ground holds more than half: it is spread over the field, its place the commonest
                        p = most(x[1] for x in in_)
                        gr.append([u, (g, p), most(x[2] for x in in_ if x[2] and x[1] == p)])
                    gr2 = []
                    for u, v, dr in gr:
                        if gr2 and gr2[-1][2] == v: gr2[-1][1] = u; gr2[-1][3].append(dr)
                        else: gr2.append([u, u, v, [dr]])
                    while True:                               # a change of place shorter than JOIN_S between two stretches alike is none
                        i = next((i for i in range(1, len(gr2) - 1) if gr2[i - 1][2] == gr2[i + 1][2] and gr2[i + 1][0] - gr2[i][0] < JOIN_S), None)
                        if i is None: break
                        gr2[i - 1][3] += gr2[i + 1][3]; gr2[i - 1][1] = gr2[i + 1][1]; del gr2[i:i + 2]
                    ground = [[a, b, v[0], v[1], most(x for x in drs if x)] for a, b, v, drs in gr2]
                    arrived = next((u for u in range(g0, g1 + 1) if any(self._deep(a, u) not in (None, "field") for a in at(u))), None)
                    # the enemy about it, and its own flag jobs, by the one reading of the acts; asked for each run of the same players
                    acts = {b: {x: {} for x in jobs.SPLIT_ACTS} for b in st.players[foe] + pl}
                    for i, (a0, ids) in enumerate(who):
                        a9 = who[i + 1][0] if i + 1 < len(who) else g1 + 1
                        ts, (xs,) = [u for u in times if a0 <= u < a9], ids
                        if not ts or not xs: continue
                        for b, A in jobs.group_acts(self, foe, ts, [sorted(xs)] * len(ts), [a for a in pl if a not in xs], st.players[foe]).items():
                            for x in A: acts[b][x].update(A[x])
                        for b, A in jobs.split_acts(self, tm, ts, [[]] * len(ts), [], sorted(xs), {}).items(): acts[b]["flag"].update(A["flag"])
                    act, flag = ({role[b]: x for b in q for x in [jobs.act_stretches(acts[b], times)] if x} for q in (st.players[foe], pl))
                    LF, by = LB[foe], collections.defaultdict(lambda: collections.defaultdict(set))
                    for b in st.players[foe]:
                        for u in set(acts[b]["range"]) | set(acts[b]["trading"]):
                            if b in LF[u]: by[LF[u][b]][u].add(role[b])
                    enemy = sorted(([e, a, b, sorted(set().union(*(v for u, v in us_.items() if a <= u <= b)))] for e, us_ in by.items() for a, b in close(sorted(us_))), key=lambda x: (x[1], x[0]))
                    # the told split plays that count its players
                    told = []
                    for F, R in zip(self._split_fights, defended):
                        if F["p1"] < g0 or F["p0"] > g1: continue
                        if F["tm"] == tm:
                            on = {u: {role[a] for a in s_} for u, s_ in zip(F["times"], F["Ss"]) if F["p0"] <= u <= F["p1"]}; side = "attacker"
                        else:
                            on = {u: {d_["who"] for d_ in e["defenders"]} for e in R["entries"] for u in F["times"] if e["from"] <= u <= e["to"]}; side = "defender"
                        told += [[F["id"], side, a, b, list(v)] for a, b, v in changes([u for u in times if u in on], lambda u: tuple(sorted(on[u] & {role[a] for a in at(u)})), S)]
                    row["groups"].append({"gid": k, "t0": g0, "t1": g1, "who": [[a, sorted(role[x] for x in xs)] for a, (xs,) in who], "ground": ground, "arrived": arrived, "acts": act,
                                          "enemy": enemy, "flag": flag, "told": sorted(told, key=lambda x: (x[2], x[1]))})
                rows.append(row)
        return sorted(rows, key=lambda r: (r["t0"], r["tm"]))

    @staticmethod
    def two_group_splits(rows, step=SPLIT_STEP, join=JOIN_S):
        """A team's part told as a split from the two-groups record (round 11, item 2, step B; R-350, R-1093, R-1108, R-1124, R-1134, R-1189). `rows`:
        `Moments.two_groups`' record. Reading by reading of a spell, the groups of two or more living players are put into parts: the groups at the same door
        of the same base (at it, or inside by it) are one part, strung out on one lane (R-1124 (2), R-1129); any other group is a part. A group counts when
          1. no group of its team is held then by a told split play (half its living players or more counted by one, on either side: as defenders it is the
             defenders' record's own count, so a second in which the group answers a told enemy split is never a split's, R-1092);
          2. it stands on the enemy's ground (`ground`, the told splits' own reading);
          3. its part is not the larger of its team (R-1108). Even parts: the one a told split play holds at some second of the spell, else the one with no
             flag job of its own at that second, else both (R-1134: no group is chosen by a name);
          4. the enemy groups facing it (`enemy`) are none of them faced by another part of its team (R-1093; strung out in one fight is one, R-1124 (2));
          5. in the open field an enemy group faces it; at a door, the footmen, the base or the pit it counts from its arrival (R-1124 (3)).
        A group's readings are joined over breaks up to `join` (R-350). A stretch is one part, followed by its players and never by its team: two group
        stretches are one when half the players of the smaller are in both and the break is no longer than `join`, or when they stand at one door at the same second;
        two parts of different players are two stretches (R-1093, R-1124 (1)). One shorter than `join` is not told (R-350). Each stretch: {"tm", "team", "t0",
        "t1", "who" (living in it at its first reading, and who comes to it and stays JOIN_S or more, R-1124 (3), R-350), "parts": its group stretches [{"gid",
        "t0", "t1", "who" (the same way), "place" (the commonest), "enemy" (the enemy players facing it)}], "held": the told split plays of its own team that
        hold one of its groups as attackers later in the spell, [split id, from, the group's players counted], earliest first; "before": the last second one of
        them held it earlier in the spell, None if none}."""
        def living(g, u):
            w = []
            for t, x in g["who"]:
                if t <= u: w = x
            return w
        def told(g, u):
            L = living(g, u)
            on = {z for i, sd, a, b, w in g["told"] if a <= u <= b + 1 for z in w}
            return 2 * len(on & set(L)) >= len(L)
        def counted(at):                                      # {second: the living players counted at it} -> who was there at the first, and who came and stayed JOIN_S
            first = at[min(at)]
            came = collections.Counter(z for w in at.values() for z in w if z not in first)
            return list(first) + sorted(z for z, n in came.items() if n * step >= join)
        ground = lambda g, u: next((x for x in g["ground"] if x[0] <= u <= x[1] + 1), None)
        facing = lambda g, u: {e[0] for e in g["enemy"] if e[1] <= u <= e[2] + 1}
        flagjob = lambda g, u: any(a <= u <= b + 1 for xs in g["flag"].values() for k, a, b in xs)
        out = []
        for r in rows:
            ever = {g["gid"] for g in r["groups"] if any(told(g, u) for u in range(g["t0"], g["t1"] + 1, step) if len(living(g, u)) >= 2)}
            hits, beside, parts = collections.defaultdict(dict), collections.defaultdict(set), []      # group -> {second counted: its living players}; group -> {(second, a group at its door then)}
            for u in range(r["t0"], r["t1"] + 1, step):
                G = [g for g in r["groups"] if g["t0"] <= u <= g["t1"] and len(living(g, u)) >= 2]
                if len(G) < 2 or any(told(g, u) for g in G): continue                                  # 1
                by = collections.defaultdict(list)                                                     # the parts of the team at this second
                for g in G:
                    x = ground(g, u)
                    by[(x[2], x[4]) if x and x[2] != "field" and x[4] else g["gid"]].append(g)
                size = lambda part: sum(len(living(h, u)) for h in part)
                for part in by.values():
                    rest = [q for q in by.values() if q is not part]
                    n, m = size(part), max((size(q) for q in rest), default=0)
                    if n > m: continue                                                                  # 3
                    if n == m and not any(h["gid"] in ever for h in part):
                        ties = [h for q in rest if size(q) == n for h in q]
                        if any(h["gid"] in ever for h in ties): continue
                        if any(flagjob(h, u) for h in part) and not any(flagjob(h, u) for h in ties): continue
                    for g in part:
                        x = ground(g, u)
                        if not x or x[2] != "enemy": continue                                           # 2
                        e = facing(g, u)
                        if e and any(e & facing(h, u) for q in rest for h in q): continue               # 4
                        if x[3] == "field" and not e: continue                                          # 5
                        hits[g["gid"]][u] = living(g, u)
                        beside[g["gid"]] |= {(u, h["gid"]) for h in part if h is not g}
            for gid, at in hits.items():
                g, us = next(g for g in r["groups"] if g["gid"] == gid), sorted(at)
                runs = [[us[0], us[0]]]
                for u in us[1:]:
                    if u - runs[-1][1] <= join: runs[-1][1] = u
                    else: runs.append([u, u])
                for a, b in runs:
                    on = {u: at[u] for u in us if a <= u <= b}
                    place = collections.Counter(ground(g, u)[3] for u in on).most_common(1)[0][0]
                    enemy = sorted({z for u in on for e in g["enemy"] if e[1] <= u <= e[2] + 1 for z in e[3]})
                    own = [(i, f, t, w) for i, sd, f, t, w in g["told"] if sd == "attacker" and 2 * len(w) >= len(living(g, f))]      # held by a told split of its own team, by clause 1's measure
                    parts.append({"gid": gid, "t0": a, "t1": b, "who": counted(on), "place": place, "enemy": enemy, "_on": on, "_held": {(f, i, tuple(w)) for i, f, t, w in own if f > b},
                                  "_before": max((t for i, f, t, w in own if t < a), default=None)})
            def one(p, q):                                    # two group stretches of one part: the same players, or at one door at the same second
                few = min(len(p["who"]), len(q["who"]))
                return (q["t0"] - p["t1"] <= join and p["t0"] - q["t1"] <= join and 2 * len(set(p["who"]) & set(q["who"])) >= few) or any((u, q["gid"]) in beside[p["gid"]] for u in set(p["_on"]) & set(q["_on"]))
            cur = []
            for p in sorted(parts, key=lambda p: (p["t0"], p["gid"])):
                mine = [c for c in cur if any(one(p, q) for q in c)]
                cur = [c for c in cur if c not in mine] + [[q for c in mine for q in c] + [p]]
            for c in cur:
                c.sort(key=lambda p: (p["t0"], p["gid"]))
                t0, t1 = c[0]["t0"], max(p["t1"] for p in c)
                if t1 - t0 + step < join: continue
                on = collections.defaultdict(list)
                for p in c:
                    for u, w in p["_on"].items(): on[u] += [z for z in w if z not in on[u]]
                out.append({"tm": r["tm"], "team": r["team"], "t0": t0, "t1": t1, "who": counted(on), "parts": [{k: v for k, v in p.items() if k[0] != "_"} for p in c],
                            "held": [[i, f, list(w)] for f, i, w in sorted(set().union(*(p["_held"] for p in c)))], "before": max((p["_before"] for p in c if p["_before"] is not None), default=None)})
        return sorted(out, key=lambda c: (c["t0"], c["tm"], c["who"]))

    def two_group_plays(self, P, recs):
        """The stretches of `two_group_splits` put into the plays (round 11, item 2, step B). Read last in `match_records`, from the record as the told
        plays left it: nothing that is read before it sees them (R-496). No start of a told split is moved, but for the engine's own join (R-350), read from
        the told group's own seconds: a stretch that ends under JOIN_S before a told split first counts its group, in that split's first play, and has the players it
        counts then (half of the stretch's or more), is that play, begun at the first second of those players in it (the `t0` of its rows, both sides, and nothing else of them). A split already
        running is not moved; a stretch before a later play of it, farther before its first, or after its group's told split has ended (a new visit, R-1134) is a
        play of its own. Every stretch not joined is told as a split play of the existing form (`jobs._play`), an attacker's row (the one part) and
        a defender's. Who defends it is who is there at that moment (R-439), by the told splits' own readings (`jobs.stretch_defence`): the rows are headed by those
        who defend it first, each later number is told with its second, and who comes is told as joining or collapsing; the whole of it is kept on both rows
        (`defence`: "stretches" [from, to, the split's players then, its defenders], "came"). Its job is not judged here: the split's job table is
        `jobs.split_plays`' and is not written twice (`judged` False, `met` False, `ruled` False; said, never blank, R-460). No door is named for a part in the field or inside. Returns the stretches with what was done ("moved": [play id, t0 before], or "new": the play ids)."""
        import jobs
        m, S, rid = self.m, SPLIT_STEP, self.m.o["meta"]["id"]
        words = lambda k: {1: "one player", 2: "two players", 3: "three players"}.get(k, f"{k} players")
        out = []
        for c in self.two_group_splits(self._two_groups):
            tm, foe = c["tm"], 3 - c["tm"]
            t0, t1 = c["t0"] - c["t0"] % S, min(c["t1"] + c["t1"] % S, int(self.over))
            row = dict(c, t0=t0, t1=t1)
            if c["held"]:
                sid, f, on = c["held"][0]                     # the split's first second with the group, and the group's players it counts then
                rows = [p for p in P if p["play"] in common.SPLIT_KINDS and (p.get("split") or {}).get("id") == sid and (p.get("split") or {}).get("tm") == tm]
                if not any(p["t0"] <= f <= p["t1"] for p in rows): raise ValueError(f"two_group_plays: the told split {sid} of {m.tag[tm]} has no play at {f} (R-460)")
                first = min(p["t0"] for p in rows)
                theirs = lambda who: 2 * len(set(on) & set(who)) >= len(who)
                own = [p["t0"] for p in c["parts"] if theirs(p["who"])]
                if t0 < first and f - c["t1"] < JOIN_S and own and theirs(c["who"]) and any(p["t0"] == first and f <= p["t1"] for p in rows):
                    start = min(own) - min(own) % S
                    row["moved"] = [[p["id"], p["t0"]] for p in rows if p["t0"] == first]
                    for p in rows:
                        if p["t0"] == first:
                            p["t0"] = start
                            if "not_clear" in p: p["not_clear"]["from"] = start
                    out.append(row); continue
            who = c["who"]
            # its players second by second over the life of its groups, so that a defender's stay is read whole: inside the stretch those of the parts running then
            gids, ids = {p["gid"] for p in c["parts"]}, {m.roles[a]: a for a in self.st.players[tm]}
            G = {g["gid"]: g for g in next(r for r in self._two_groups if r["tm"] == tm and r["t0"] <= c["t0"] <= r["t1"])["groups"] if g["gid"] in gids}
            living = lambda g, u: next((w for t, w in reversed(g["who"]) if t <= u), []) if g["t0"] <= u <= g["t1"] else []
            lo, hi = min(g["t0"] for g in G.values()), min(max(g["t1"] for g in G.values()), int(self.over))
            times = list(range(lo + lo % S, hi + 1, S))
            running = lambda u: {p["gid"] for p in c["parts"] if p["t0"] <= u <= p["t1"]} if c["t0"] <= u <= c["t1"] else gids
            dfc = jobs.stretch_defence(self, foe, times, [sorted({ids[z] for k in running(u) for z in living(G[k], u)}) for u in times], t0, t1, self.run_starts())
            named = lambda L: [m.roles[b] for b in L]
            dfd = named(next((L for a, b, k, L in dfc["stretches"] if L), []))      # those who defend it first: at its start, or the first to come
            ck = jobs.clock
            nums = [x for i, x in enumerate([(k, len(L), a) for a, b, k, L in dfc["stretches"]]) if i == 0 or x[:2] != (dfc["stretches"][i - 1][2], len(dfc["stretches"][i - 1][3]))]
            along = "; numbers along the way: " + ", ".join(f"{k} v {n} from {ck(a)}" for k, n, a in nums) if len(nums) > 1 else ""
            for a, call in sorted({(x["at"], x["call"]) for x in dfc["came"]}):
                L = named(x["who"] for x in dfc["came"] if (x["at"], x["call"]) == (a, call))
                along += f"; {', '.join(L)} " + (("collapses on it" if len(L) == 1 else "collapse on it") if call == "collapse" else ("joins the defence" if len(L) == 1 else "join the defence")) + f" at {ck(a)}"
            doors = {p["place"] for p in c["parts"]}
            door = next(iter(doors)) if len(doors) == 1 and next(iter(doors)).endswith("door") else None
            base = f"{m.tag[tm]}'s split" + (f" by the {door}" if door else "")
            k, n = len(who), len(dfd)
            job = "Not judged: a part of the team told as a split from the two-groups record; the split's job table has not read it"
            kw = dict(size=k, defenders=n, group="split", judged=False, two_groups=[dict(p) for p in c["parts"]],
                      defence={"stretches": [[a, b, k_, named(L)] for a, b, k_, L in dfc["stretches"]], "came": [dict(x, who=m.roles[x["who"]]) for x in dfc["came"]]})
            a_ = jobs._play(self, "split", "attacker", tm, t0, t1, who, f"{base}: {words(k)} ({', '.join(who)}) against {n} defending" + (f" ({', '.join(dfd)})" if n else "") + along, job, {}, ruled=False,
                            answer="undefended" if n == 0 else "a player or more down" if k < n else "even" if k == n else "a player or more up", **kw)
            d_ = jobs._play(self, "split", "defender", foe, t0, t1, dfd, (f"{m.tag[foe]} against {base}: {n} ({', '.join(dfd)}) against {words(k)}" if n else f"{m.tag[foe]} against {base}: nobody against {words(k)}") + along, job, {}, ruled=False, **kw)
            U = jobs.unclear_span(self, {ids[z] for z in who}, t0, t1) if common.UNCLEAR_MARK and door == "front door" else None      # push or split, not clear (R-1249): the name alone, where the whole of it is; it has no verdict to lose
            for p in (a_, d_):
                if U is not None and U["to"] >= t1: jobs.not_clear(p, U, base)
                p["met"] = False
                p["rid"], p["id"] = rid, f"{rid[:8]}-split-{p['tm']}-{p['t0']}-{len(P)}"
                near = [x for x in recs if x["tm"] == p["tm"] and abs(x["t"] - p["t0"]) <= READ_TO and not x.get("merged")]
                p["moment"] = min(near, key=lambda x: abs(x["t"] - p["t0"]))["id"] if near else None
                P.append(p)
            row["new"] = [a_["id"], d_["id"]]
            out.append(row)
        P.sort(key=lambda p: (p["t0"], p["tm"], p["play"]))
        return out

    def main_lost(self, tm, t):
        """How many of the main team's players are dead at second t, having died as main team (R-392)."""
        self.main_team(tm, t)
        return self._lost[tm][t - t % SPLIT_STEP]

    def _over(self, tm, t):
        """(players of tm on a split, players of its main team pushing, the rest alive) at second t. On the enemy's
        ground and not standing with team mates who are not: with the main team it is a main team push (R-364),
        otherwise a split. A player walking in to join a main team that is already over there is doing neither."""
        k = (tm, t)
        if k not in self._ov:
            import common
            HELD = common.MAIN_BUILD                          # Step 5a (below): a split a record holds ends at the merge. It needs each player's running spell, so the readings are read in order
            if HELD:
                done = self.__dict__.setdefault("_ov_to", {})
                for u in range(done.get(tm, -SPLIT_STEP) + SPLIT_STEP, t - t % SPLIT_STEP, SPLIT_STEP): self._over(tm, u)
            live = [a for a in self.st.players[tm] if self.AL[a][t]]
            deep = [a for a in live if self._deep(a, t)]
            main = self.main_team(tm, t)
            # a player on the enemy's ground who stands with main team players who are not there is with them, not there. The split's own back line does not
            # take him off it: a monk or a mesmer of the split standing just short of the enemy's ground, behind the players he came with (his marks, RJT v RACK
            # 3:10, 5:00, 8:00: "a 3 person split", "RACK has 4 on split (ranger, warrior, 2 monks)"), is on the split with them
            home = [a for a in live if a not in deep and (a in main or not main)]
            deep = [a for a in deep if not any(d(self.P[a][t], self.P[b][t]) < FIGHT_LINK for b in home)]
            mc = self.centre([a for a in main if a in live and a not in deep], t)   # out in the field counts only well away from the main team
            deep = [a for a in deep if a in main or self._deep(a, t) != "field" or mc is None or d(self.P[a][t], mc) >= MEET_R]
            # R-506: out of a base that is held in. While the main team stands at home with three or more of the enemy in its base, a player of the team who has left the
            # base is on a split, though he stands on his own side of the field: the fight is in his base, and he has left it (옷옷옷옷 v RACK 4:30, 8:11, 9:52)
            mh = [b for b in main if b in live]
            if len(mh) >= 2 and all(self.at_home(b, t, tm) for b in mh) and (len(self.in_base_of(tm, t)) >= MAIN_BIG or self._held_out(tm, t)):
                out_ = [a for a in live if a not in main and a not in deep and not self.at_home(a, t, tm)]
                if len(out_) >= len(mh):                      # the part that leaves is as big as the part that stays, or bigger ("5 players out the backdoor ... 3 players in their pit"): one or two players slipping out of a held base are a split from when they reach the enemy's ground, as before (Book v One 18:54)
                    self._heldout[k] = frozenset(out_)
                    deep = deep + out_
            off = [a for a in deep if a not in main]
            back = [a for a in live if a not in deep and a not in main and main and any(d(self.P[a][t], self.P[b][t]) < FIGHT_CLOSE for b in off)
                    and not any(d(self.P[a][t], self.P[b][t]) < FIGHT_LINK for b in home)]
            deep = deep + back
            push = [a for a in deep if a in main]
            if len(live) + self.main_lost(tm, t) - len(deep) < 3 and len(deep) > len(push):       # nobody left to be a main team (a main team that is dead still counts, R-392: its split stays a split)
                # Step 5a (the main-team rebuild; Fable Analysis 31's read 1; R-1093, R-1094, R-560; with `common.MAIN_BUILD`): where a named player is on the enemy's
                # ground, a player there who is not named and has been on the split for SPLIT_MIN_S or more in his running spell (as `attempts` counts a spell: a split
                # a record holds) stays on it until the two groups merge (`_merged`). It keeps a split; it makes none. With no named player there the test is as it was
                run = self.__dict__.setdefault("_spell", {})
                keep = [a for a in deep if a not in push and run.get((tm, a), (0, -99, False))[2]] if HELD and push and not self._merged(tm, t) else []
                push = [a for a in deep if a not in keep]
            split = [a for a in deep if a not in push]
            if push and split:
                c0, v = self.centre(push, t), min(t + 6, self.T)
                c1 = self.centre([a for a in push if self.AL[a][v]], v) or c0
                split = [a for a in split if not (self.AL[a][v] and d(self.P[a][v], c1) < d(self.P[a][t], c0) - 600)]
            if HELD and t % SPLIT_STEP == 0 and done.get(tm, -SPLIT_STEP) == t - SPLIT_STEP:      # each player's running spell on a split, as `attempts` joins it: readings up to SPLIT_GAP_S apart, not across his death
                run = self.__dict__.setdefault("_spell", {})
                for a in self.st.players[tm]:
                    c, l, _ = run.get((tm, a), (0, -99, False))
                    if a in split: c, l = (c + SPLIT_STEP if t - l <= SPLIT_GAP_S and all(self.AL[a][u] for u in range(l, t)) else SPLIT_STEP), t
                    elif a in main: c, l = 0, -99                # named since his last reading on the split: he has gone back to his main team and left it (R-511)
                    run[(tm, a)] = (c, l, c >= SPLIT_MIN_S and t + SPLIT_STEP - l <= SPLIT_GAP_S and self.AL[a][t])      # ... and whether, at the next reading, it is a spell a record holds
                done[tm] = t
            self._ov[k] = (split, push, [a for a in live if a not in deep])
        return self._ov[k]

    def _merged(self, tm, t):
        """Whether a team's players on the enemy's ground who are not named, and its named players, are properly merged at reading t (R-1094, measured directly
        as count 0e measured it; Step 5a): a monk (`_healers`) of either group within casting range (`_reach`, CAST_R) of a player of the other, held JOIN_S and
        dated from when that began, apart for less than JOIN_S inside that being no break (R-579, as `held` in `_followed`); once merged they stay so until the
        test has failed for JOIN_S running. With no player in one of the two groups there is nothing to merge."""
        K = self.__dict__.setdefault("_mrg", {})
        if tm not in K:
            H, R = self._healers(), list(range(0, self.T + 1, SPLIT_STEP))
            def test(u):
                live = [a for a in self.st.players[tm] if self.AL[a][u] and self.P[a][u]]
                main = [a for a in self.main_team(tm, u) if a in live]
                off = [a for a in live if a not in main and self._deep(a, u)]
                if not main or not off: return None
                return any((a in H or b in H) and self._reach(self.P[a][u], self.P[b][u]) < CAST_R for a in off for b in main)
            vals = [test(u) for u in R]
            def held(i):                                      # as `held` in `_followed`, on the readings
                last = R[i]
                for j in range(i + 1, len(R)):
                    if vals[j]: last = R[j]
                    elif R[j] - last >= JOIN_S: return False
                    if last - R[i] >= JOIN_S: return True
                return True                                   # the match ends inside it
            out, state, need = {}, False, JOIN_S // SPLIT_STEP
            for i, u in enumerate(R):
                if vals[i] is None: state = False
                elif vals[i] and not state: state = held(i)
                elif not vals[i] and state and not any(vals[j] for j in range(i, min(i + need + 1, len(R)))): state = False
                out[u] = state
            K[tm] = out
        return K[tm][t - t % SPLIT_STEP]

    def held_out(self, tm, a, t):
        """He is out of his own base while it is held in (R-506): on a split though he stands on his own side of the field."""
        self._over(tm, t)
        return a in self._heldout.get((tm, t), ())

    def _held_out(self, tm, t):
        """The split out of a held base is still out: it was read a moment ago, and the enemy has left the base to go after it."""
        return any(self._heldout.get((tm, t - k)) for k in (SPLIT_STEP, 2 * SPLIT_STEP))

    def _cluster(self, ids, t):
        gs = []
        for a in ids:
            hit = [g for g in gs if any(d(self.P[a][t], self.P[b][t]) < FIGHT_LINK for b in g)]
            gs = [g for g in gs if g not in hit] + [[a] + [x for g in hit for x in g]]
        return max(gs, key=len) if gs else []

    def attempts(self):
        """Every split attempt and every main team push of the match, one record each (Denning, R-362: the record is
        the work). An attempt runs from the moment its first player leaves his team (0:00 allowed, R-357) until its
        players are back with their team, dead, or back on their own side of the stand for SPLIT_GAP_S (R-363); going
        in and out of the enemy base stays one attempt. Each record: who (roles, monks), the way in, where; the answer
        (who defended, monks, how far behind, met outside the base or in it); what the splitting team's main team had
        meanwhile (numbers where it fought); how it ended; the result (NPCs, kills, deaths); and the linked moves
        (R-358): a defender arriving and the attackers leaving the base, and a split rejoining its main team ahead of
        its defenders; and, for a main team push, whether it walked its fight onto the enemy's flag (onto_flag, R-401:
        an enemy carrier within PUSHFLAG_R of the pushing players for PUSHFLAG_S or longer)."""
        if self._att is not None: return self._att
        st, m, T, out = self.st, self.m, self.T, []
        R = range(0, T + 1, SPLIT_STEP)
        todo = []                                             # round 10, item 2b: every record's group first, so a split's walk back can meet the earlier records of its team
        for tm in st.teams:
            if self.hall is None or tm not in st.side: continue
            foe = 3 - tm
            for kind in ("split", "push"):
                iv = []                                       # (start, end, player) spells over there
                for a in st.players[tm]:
                    on = [t for t in R if a in self._over(tm, t)[kind == "push"]]
                    spells, cur = [], None
                    for t in on:
                        gone = cur is not None and any(not self.AL[a][u] for u in range(cur[1], t))
                        if cur is None or t - cur[1] > SPLIT_GAP_S or gone:
                            if cur: spells.append(cur)
                            cur = [t, t, 0]
                        cur[1] = t; cur[2] += SPLIT_STEP
                    if cur: spells.append(cur)
                    iv += [(s, e, a) for s, e, n in spells if n >= SPLIT_MIN_S]
                iv.sort()
                groups = []
                for s, e, a in iv:
                    if groups and s <= groups[-1]["t1"]: groups[-1]["iv"].append((s, e, a)); groups[-1]["t1"] = max(groups[-1]["t1"], e)
                    else: groups.append({"t_in": s, "t1": e, "iv": [(s, e, a)]})
                for g in groups:
                    if kind == "push" and len({a for _, _, a in g["iv"]}) < 3: continue
                    todo.append((tm, foe, kind, g))
        for tm, foe, kind, g in todo:
            earlier = [(k2, g2) for t2, f2, k2, g2 in todo if t2 == tm and g2["t_in"] < g["t_in"]]
            theirs = [(s2, e2, a2) for t2, f2, k2, g2 in todo if t2 == foe for s2, e2, a2 in g2["iv"]]      # the other team's splits and pushes: what a defence is against
            out.append(self._attempt(tm, foe, kind, g, earlier, theirs))
        for x in out:                                         # left behind: the last one or two of a main team push that was routed or killed are not a split (Denning, 옷옷옷옷 v Men 5:10: "he just got left behind as the rest of his team wiped")
            if x["kind"] == "split" and x["max"] <= 2 and any(y["kind"] == "push" and y["tm"] == x["tm"] and y["end"] in ("routed", "killed") and y["t1"] - 4 <= x["t_in"] <= y["t1"] + SPLIT_GAP_S
                                                               and set(x["ids"]) <= set(y["ids"]) for y in out):
                x["solo"] = "other"; x["left_behind"] = True
        self._att = sorted(out, key=lambda x: (x["t_in"], x["tm"]))
        return self._att

    def _attempt(self, tm, foe, kind, g, earlier=(), theirs=()):
        import common
        st, m, T = self.st, self.m, self.T
        cl = lambda x: max(min(int(x), T), 0)
        t_in, t1 = g["t_in"], g["t1"]
        span = {}
        for s, e, a in g["iv"]: span.setdefault(a, []).append((s, e))
        members = sorted(span, key=lambda a: span[a][0][0])
        on = lambda a, t: any(s <= t <= e for s, e in span[a]) and self.AL[a][t]
        R = range(t_in, t1 + 1, SPLIT_STEP)
        # the leaving (round 10, item 2b; r10-item2-rule.md, mended by r10-2b-read.md; R-1174, R-1094): each member walked back from his first second on it,
        # with no limit, to the first of
        # a) the end of the last thing he was doing apart from his main team: an earlier split or push of his team that held him (a left-behind one too), his
        #    leaving that record's end, so two records of one team that hold the same player never overlap (BcS v hook: BcS's push 17:18 to 20:28, then the
        #    split told 20:30 from 20:28); or a fight he stood in apart from his main team (his group has enemies in it and is not the main team's group), his
        #    leaving the second that fight ended for him. The fight is a defence: its enemies are on a split or push of theirs, held by its record at that
        #    second (the reading of the second, `_over`, flickers at the stand line: Men's Hammer and Ranger straddle it at Men v NwAy 12:44 to 13:00);
        #    defenders meeting him as he crosses are on their own ground and are the split's own. A defence he is still in when he crosses has not ended for
        #    him (Men v NwAy 12:44 to 13:00, NwAy v SKT 17:44 to 17:50: the part fights its way out across): the walk goes through it to a reading where he
        #    stood in no defence, and stops at the defence before (Men v NwAy 10:40, NwAy v SKT 17:04). A defence ending and becoming a split (NwAy v SKT: the three's field defence to about 17:10; Book v
        #    One: One's Ritualist's lone stand at his back footmen to about 6:40; Men v NwAy: the four's field fight to about 10:42, R-1174's "about 10:43").
        #    R-562 and R-563 say when such a split is told; this says only when its players left;
        # b) the last second he stood with his main team: a monk of the main team's group within casting range of him (R-1094, the last second it held), or
        #    three team mates from outside this split near him (Dz v Team: Team's Ritualist, loose at the stand area 3:06 to 3:18, left at 3:18);
        # c) his res: dead, he went from the shrine to the split (the first second he stands again);
        # d) the last second he was at home, whether or not his team stands at home in two parts, and asked before the defence of a) (round 11, brief F: a
        #    defence stood at home, or a part standing at home apart from the rest, is not the split setting off).
        # "The main team's group" is read from the engine's groups, never from the `main_team` label, which jumps between two parts at home (item 4): of his
        # team's groups (`fights`) at that reading, the one holding most of his living team mates who are not on this split; two parts of one size have none
        # (Men v hold 19:36 to 19:56: hold's 8 Monk and Prot with the two Eles, the 7 Monk and Water Ele apart; the label would make the first the main team).
        # A walk that runs to 0:00 gives 0:00 (a split from the gates); one that loses his position stops the match (R-460). Before, the walk stopped at 89 s
        # (76 of 469 starts sat there) and a member who joined later could drag the start back by minutes (hdm v HC: 6:13 for a split told 14:22).
        # The split's start is the earliest leaving of the players on it at its told second; a later joiner keeps his own leaving (R-511) and never moves it.
        founders = [a for a in members if span[a][0][0] <= t_in]
        held = [(s2, e2, a2, g2["t1"]) for k2, g2 in earlier for s2, e2, a2 in g2["iv"]]
        self._walk_why = getattr(self, "_walk_why", {})
        H = self._healers()
        _pc = {}
        def parts(v, out):                                # his team's groups at reading v and which of them is the main team's, `out` being the players on
            if (v, out) in _pc: return _pc[(v, out)]      # this split when he goes
            fs = self.fights(v)
            gs = [f["ids"][tm] for f in fs if f["ids"][tm]]
            if not gs: _pc[(v, out)] = (gs, frozenset(), {}); return _pc[(v, out)]
            key = lambda g_: sum(1 for b in g_ if b not in out)
            best = max(key(g_) for g_ in gs)
            tops = [g_ for g_ in gs if key(g_) == best]
            foes = {f["ids"][tm]: f["ids"][foe] for f in fs if f["ids"][tm]}
            _pc[(v, out)] = (gs, (tops[0] if len(tops) == 1 and best > 0 else frozenset()), foes)      # two parts of one size: no main team's group at that reading
            return _pc[(v, out)]
        def held_back(u, holds):                          # `held` of `_followed` (R-579, R-350) read back in time: `holds` at second u and back from it for JOIN_S,
            if not holds(u): return False                 # breaks shorter than JOIN_S not counted (a shorter touch is walked through)
            first, gap = u, 0
            for w in range(u - 1, -1, -1):
                if holds(w): first, gap = w, 0
                else:
                    gap += 1
                    if gap >= JOIN_S: return False
                if u - first >= JOIN_S - 1: return True
            return True                                   # the match's start inside it
        def left_at(a):
            s0 = span[a][0][0]
            if kind != "split": return s0
            out = frozenset(b for b in span if span[b][0][0] <= max(s0, t_in))      # on the split when he goes: a later joiner is a team mate until he joins (R-511)
            grp = lambda w: parts(w - w % SPLIT_STEP, out)
            _wm = {}
            def with_main(w):                             # b) at second w: three team mates not on the split near him, or a monk of the main team's group in casting range
                if w not in _wm:
                    r = False
                    if self.AL[a][w] and self.P[a][w]:
                        near = sum(1 for b in st.players[tm] if b != a and b not in out and self.AL[b][w] and self.P[b][w] and d(self.P[a][w], self.P[b][w]) < FIGHT_LINK)
                        r = near >= 3 or any(b in H and b != a and b not in out and self.AL[b][w] and self.P[b][w] and self._reach(self.P[a][w], self.P[b][w]) < CAST_R for b in grp(w)[1])
                    _wm[w] = r
                return _wm[w]
            clear = False                                 # a defence he is still in as he crosses has not ended for him: it is the split's own way out
            for u in range(s0, -1, -1):
                hit = [(e2, t2) for s2, e2, a2, t2 in held if a2 == a and s2 <= u <= e2]
                if hit:
                    e2, t2 = max(hit); self._walk_why[(tm, a, s0)] = "a) earlier record"; return min(t2, s0)
                if not self.AL[a][u]:
                    self._walk_why[(tm, a, s0)] = "c) res"; return min(u + 1, s0)
                if not self.P[a][u]: raise ValueError(f"moments: {m.roles[a]} of {m.tag[tm]} has no position at {u} on the walk back from his split at {s0} (R-460)")
                if held_back(u, with_main):
                    self._walk_why[(tm, a, s0)] = "b) with his main team"; return u
                # Round 11, brief F (fault 2 of round 10's marks): a second at home ends the walk, before the defence is asked and whether or not his team stands
                # at home in two parts. A split starts no earlier than its players set off from where they stood with their team or defended: a defence stood
                # at home is not walked through (Team v hook: the Mes/A defended hook's split at home 0:32 to 3:50 and the start was 0:35), nor is a part
                # standing at home apart from the rest (hold v Dz: 9:23 for players who left home after 11:00). The defence walked through is the one fought
                # on the way across (Men v NwAy 12:44 to 13:00, NwAy v SKT 17:44 to 17:50)
                if self.at_home(a, u, tm) and not self._deep(a, u):
                    self._walk_why[(tm, a, s0)] = "d) at home"; return u
                v = u - u % SPLIT_STEP
                gs, main, foes = grp(u)
                mine = next((g_ for g_ in gs if a in g_), frozenset())
                f_ = foes.get(mine, frozenset())
                n_held = sum(1 for b in f_ if any(s2 <= v <= e2 and b == b2 for s2, e2, b2 in theirs))
                if u < s0 and mine and mine != main and n_held and n_held * 2 >= len(f_):      # a fight against an enemy split or push: half or more of its enemies on one (R-562)
                    if clear: self._walk_why[(tm, a, s0)] = "a) defence apart"; return u
                elif u < s0: clear = True
            self._walk_why[(tm, a, s0)] = "0:00"; return 0
        def set_out_at(a):                                # the told rule's straight-across leaving (R-510), not the split's start (R-1174): main's walk, read
            s0 = span[a][0][0]                            # over at most SPLIT_GAP_S before the crossing, by its b) and d); None where he does not go straight across
            if kind != "split": return None
            for u in range(s0, max(s0 - SPLIT_GAP_S - 1, -1), -1):
                near = sum(1 for b in st.players[tm] if b != a and b not in span and self.AL[b][u] and self.P[a][u] and d(self.P[a][u], self.P[b][u]) < FIGHT_LINK)
                if not self.P[a][u] or near >= 3 or (self.at_home(a, u, tm) and not self._deep(a, u)):
                    return u if u < s0 else None
            return 0 if 0 < s0 <= SPLIT_GAP_S else None   # a split from the gates walked to 0:00 unstopped: main's walk leaves at 0:00 (told 0:04; builder B3, a10a4545)
        def main_left(a):                                 # round 9's leaving (main's walk, at most 89 s back), as every reader of `t0` and of a member's `left` reads it
            s0 = span[a][0][0]; t_ = s0
            for u in (range(s0, max(s0 - 90, -1), -1) if kind == "split" else ()):
                near = sum(1 for b in st.players[tm] if b != a and b not in span and self.AL[b][u] and self.P[a][u] and d(self.P[a][u], self.P[b][u]) < FIGHT_LINK)
                t_ = u
                if not self.P[a][u] or near >= 3 or (self.at_home(a, u, tm) and not self._deep(a, u)): break
            return t_
        walk = {a: left_at(a) for a in members}           # the mended walk (R-1174): stored as `start`, read by no play yet (R-496; Fable Analysis 69, a3-stop-read section 2)
        left = {a: main_left(a) for a in members}
        start = min(walk[a] for a in founders)            # the split's start: the earliest leaving of the players on it at its told second
        # `t0` is the leaving as round 9's readers read it; not the split's start (R-1174). Replaced, reader by reader, when the start is ready (R-496).
        a0, t0 = members[0], left[members[0]]
        set_out = set_out_at(members[0])
        # the door a split goes by is the enemy's door it comes to: where the players who set out on it first stand at a door of the enemy's, or at the footmen in
        # front of it, however long the walk there (his marks, Men v hold 0:48 and 10:40, Classic: "split is by backdoor", "a split through the backdoor not front":
        # hold's three stood in the field for 40 s before they came to Men's back footmen, and the door was read from a fourth player who joined them six minutes
        # later at the front door)
        door_of = {"front door": "front door", "front footies": "front door", "back door": "back door", "back footies": "back door"}
        founders = [a for a in members if span[a][0][0] <= t_in + JOIN_S] or members
        at_door = min((t for a in founders for t in range(span[a][0][0], t1 + 1, SPLIT_STEP) if self._deep(a, t) in door_of), default=None)
        ways = collections.Counter(door_of[self._deep(a, t)] for a in founders for t in range(at_door, min(at_door + JOIN_S, t1) + 1, SPLIT_STEP) if self._deep(a, t) in door_of) if at_door is not None else collections.Counter()      # the door it comes to first (its first JOIN_S there): a lone player who then moves round to the other door still split by the first (Men v RACK 11:00: "ranger solo split frontdoor")
        places = collections.Counter(self._deep(a, t) for t in R for a in members if on(a, t) and self._deep(a, t))
        sizes = collections.Counter(sum(1 for a in members if on(a, t)) for t in R)
        arrival = self._arrival(tm, foe, members, {a: walk[a] if span[a][0][0] <= t_in else span[a][0][0] for a in members}, start, t_in, t1) if kind == "split" else None      # each member from his own joining (a founder his own start, a later joiner his `from`), the walk back to the split's start (batch read 9, section 6)
        # the answer
        link, first, arrivals = collections.Counter(), {}, []
        last = {}                                             # defender -> his last second on this split (once keyed by id(g) on self: a later group could take a freed one's id, R-494)
        ndef = collections.Counter()
        for t in R:
            ms = [a for a in members if on(a, t)]
            if not ms: continue
            ds = [b for b in st.players[foe] if self.AL[b][t] and any(d(self.P[b][t], self.P[a][t]) < FIGHT_LINK for a in ms)]
            ndef[len(ds)] += 1
            for b in ds:
                if b not in first: first[b] = t
                if link[b] == 0 or t - last.get(b, -99) > SPLIT_GAP_S: arrivals.append((t, b))
                last[b] = t; link[b] += SPLIT_STEP
        died_on = {b for a in members for td in st.death_times.get(a, []) if any(s_ - 1 <= td <= e_ + 4 for s_, e_ in span[a])
                   for b in link if self.AL[b][cl(td - 1)] and self.P[a][cl(td - 1)] and d(self.P[b][cl(td - 1)], self.P[a][cl(td - 1)]) < FIGHT_LINK}
        traded = collections.Counter()                    # damage traded with the split: a defender even when he stood off it (a ranger 1v1)
        for t in range(t_in, min(t1 + 10, T) + 1):
            for x_, y_ in self.hits.get(t, ()):
                for mine, his in ((x_, y_), (y_, x_)):
                    if mine in span and his in self.P and m.team(his) == foe and (on(mine, t - t % SPLIT_STEP) or t > t1):
                        traded[his] += 1; first.setdefault(his, t)
        defenders = sorted((b for b in set(link) | set(traded) if link[b] >= JOIN_S or b in died_on or traded[b] >= 3), key=lambda b: first[b])
        # who went home to cover it without reaching it (R-358: an answer is also the players it pulls back)
        homeg = ("pit", "base", "front door", "back door", "front footies", "back footies")
        def home(b, u):
            if not self.AL[b][u]: return False
            k_, sd = self.place_at(b, u)
            return sd == st.side.get(foe) and k_ in homeg
        fm = self.main_team(foe, t_in)
        covered, away = [], []
        if kind == "split":
            for b in st.players[foe]:
                if b in defenders or home(b, max(t0 - 2, 0)): continue
                hs = [t for t in R if home(b, t) and (b not in self.main_team(foe, t) or not self._over(tm, t)[1])]      # his whole main team going home counts too, unless the split's main team pushed it there
                if len(hs) * SPLIT_STEP >= JOIN_S: covered.append((hs[0], b))
                if sum(1 for t in hs if b not in self.main_team(foe, t)) * SPLIT_STEP >= JOIN_S: away.append(b)      # ... and those who left their main team to do it
        covered_t = min((t for t, _ in covered), default=None)
        covered_at = [t for t, _ in sorted(covered)]         # each one's own first second at home (step 6a, item 5), beside `went_back_ids`
        covered = [b for _, b in sorted(covered)]
        swaps = []                                        # a swap in the answer (R-374): one player covering the split goes and another comes within SWAP_S, on it or standing off it at home
        if kind == "split":
            spells = {}
            for b in set(defenders) | set(covered):
                on_it = [t for t in R if self.AL[b][t] and (any(on(a, t) and d(self.P[b][t], self.P[a][t]) < FIGHT_LINK for a in members) or (home(b, t) and b not in self.main_team(foe, t)))]
                cur = None
                for t in on_it:
                    if cur is not None and t - cur[1] <= SPLIT_GAP_S: cur[1] = t
                    else:
                        cur = [t, t]; spells.setdefault(b, []).append(cur)
            def stood(b, u, v):                           # where he mostly stood over a spell (the middle of his positions)
                ps = [self.P[b][t] for t in range(u, v + 1, SPLIT_STEP) if self.P[b][t]]
                return (statistics.median(p[0] for p in ps), statistics.median(p[1] for p in ps))
            for b1, xs in spells.items():
                for s1, e1 in xs:
                    if e1 - s1 < SWAP_STAY_S or e1 >= t1 - SPLIT_STEP or any(0 < s_ - e1 <= SWAP_STAY_S for s_, _ in xs): continue
                    for b2, ys in spells.items():
                        y = next(((s2, e2) for s2, e2 in ys if b2 != b1 and abs(s2 - e1) <= SWAP_S and s2 > s1 + SWAP_STAY_S and e2 - s2 >= SWAP_STAY_S and e2 > e1 + SWAP_STAY_S
                                  and d(stood(b2, s2, e2), stood(b1, s1, e1)) < FIGHT_LINK), None)      # he comes to stand where the other stood
                        if y and not any(w["in_id"] == b2 and w["t_in"] == y[0] for w in swaps): swaps.append({"t": max(y[0], e1), "in": m.roles[b2], "out": m.roles[b1], "in_id": b2, "out_id": b1, "t_in": y[0], "t_out": e1}); break
            swaps.sort(key=lambda w: w["t"])
        t_met = min((first[b] for b in defenders), default=None)
        met = None
        if t_met is not None:
            ks = collections.Counter(self._deep(a, t_met) for a in members if on(a, t_met) and self._deep(a, t_met))
            met = ("outside the base" if max(ks, key=ks.get) == "field" else "at the " + max(ks, key=ks.get)) if ks else None
        usual = max((n for n in ndef if n), key=lambda n: ndef[n], default=0)
        # the main team meanwhile (a split only): numbers where the rest of the team fought
        diffs, contact = collections.Counter(), 0
        if kind == "split":
            for t in R:
                rest = [a for a in self.main_team(tm, t) if self.AL[a][t] and a not in span]
                en = [b for b in st.players[foe] if self.AL[b][t] and b not in defenders and any(d(self.P[b][t], self.P[a][t]) < FIGHT_LINK for a in rest)]
                if rest and en: diffs["up" if len(rest) > len(en) else "down" if len(rest) < len(en) else "even"] += SPLIT_STEP; contact += 1
        # deaths, kills, NPCs
        def chased(a, td):                                # died on the way out, a defender still on him
            u = cl(td - 1)
            return bool(self.P[a][u]) and any(self.AL[x][u] and d(self.P[a][u], self.P[x][u]) < FIGHT_LINK for x in defenders)
        lost = [(td, a) for a in members for td in st.death_times.get(a, [])
                if any(s - 1 <= td <= e + 4 or (e < td <= e + SPLIT_GAP_S and chased(a, td)) for s, e in span[a])]
        kills = [(td, b) for b in st.players[foe] for td in st.death_times.get(b, [])
                 if t_in <= td <= t1 + 4 and any(on(a, cl(td)) and self.P[b][cl(td - 1)] and d(self.P[a][cl(td)], self.P[b][cl(td - 1)]) < FIGHT_LINK for a in members)]
        npcs = []
        for x, td in st.npc_dead.items():
            v = st.geo.npcs.get(x)
            if not v or v.get("team") != foe or not (t_in <= td <= t1 + 4): continue
            u = cl(td)
            lastp = lambda a: next((self.P[a][x] for x in range(u, max(u - 6, -1), -1) if self.P[a][x] and any(s_ <= x <= e_ + 2 for s_, e_ in span[a])), None)
            if v.get("pos") is None or any(lastp(a) and d(lastp(a), v["pos"]) < NPC_NEAR for a in members): npcs.append((td, v["kind"].replace("_", " ")))
        for td in self.foot_dead.get(foe, ()):
            u = cl(td)
            if t_in <= td <= t1 + 4 and any(on(a, u) and str(self._deep(a, u) or "").endswith("footies") for a in members): npcs.append((td, "footman"))
        # how it ended
        alive_end = [a for a in members if not any(span[a][-1][1] - 2 <= td <= span[a][-1][1] + 5 for td in st.death_times.get(a, []))]
        late = [a for td, a in lost if td >= t1 - 40]
        alive_end = [a for a in alive_end if not any(t1 < td <= t1 + SPLIT_GAP_S for td, x in lost if x == a)]
        u = min(t1 + SPLIT_STEP * 3, T)
        if t1 >= T - 4: end = "match ended"
        elif not alive_end: end = "killed"
        elif kind == "split" and any(a in self._over(tm, u)[1] for a in alive_end): end = "main team joined"
        elif late: end = "routed"
        else: end = "left"
        after = went = None
        if end in ("left", "routed") and alive_end:
            u = min(t1 + SPLIT_GAP_S, T)
            a = alive_end[0]
            with_team = sum(1 for b in st.players[tm] if b not in span and self.AL[b][u] and self.AL[a][u] and d(self.P[a][u], self.P[b][u]) < FIGHT_LINK)
            after = "rejoined the main team" if with_team >= 3 else ("went home" if self.AL[a][u] and self.at_home(a, u, tm) else "elsewhere")
            ws = collections.Counter(self.place_at(b, u) for b in alive_end if self.AL[b][u])      # where it stood SPLIT_GAP_S after leaving: on its own ground it fell back there
            if ws and after != "rejoined the main team":
                (k_, sd_), n_ = ws.most_common(1)[0]
                if sd_ == st.side.get(tm) and k_ != "field" and n_ * 2 >= len(alive_end): went = self.place_words(k_, sd_)
        # linked moves (R-358)
        depth = {"pit": 3, "base": 2, "front footies": 2, "back footies": 2, "front door": 1, "back door": 1, "field": 0}
        lvl = {}
        for t in R:
            xs = sorted(depth.get(self._deep(a, t), 0) for a in members if on(a, t))
            lvl[t] = xs[len(xs) // 2] if xs else None
        ts = [t for t in R if lvl[t] is not None]
        backs = [t for i, t in enumerate(ts) if i and lvl[ts[i - 1]] > lvl[t] and all(lvl[x] <= lvl[t] for x in ts[i:i + 4])]
        forced = []
        came = [(t, b) for b in st.players[foe] for t in R if t >= t_in + 10 and home(b, t) and not any(home(b, t - k) for k in range(SPLIT_STEP, 12, SPLIT_STEP) if t - k >= 0)]
        for to in backs:
            near = sorted([(ta, b) for ta, b in arrivals if b in defenders and -8 <= to - ta <= FORCED_OUT_S] + [(ta, b) for ta, b in came if -8 <= to - ta <= FORCED_OUT_S])
            if near: forced.append({"defender": m.roles[near[0][1]], "arrived": near[0][0], "left": to})
        ahead = None
        back = defenders + away                           # who has to come back from it: a main team that went home together is already together
        if kind == "split" and after == "rejoined the main team" and back:
            tj = next((u for u in range(t1, min(t1 + AHEAD_LOOK_S, T) + 1) if any(self.AL[a][u] and sum(1 for b in st.players[tm] if b not in span and self.AL[b][u] and d(self.P[a][u], self.P[b][u]) < FIGHT_LINK) >= 3 for a in alive_end)), None)
            others = [b for b in st.players[foe] if b not in back]
            td_ = next((u for u in range(max(t1 - 20, 0), min(t1 + AHEAD_LOOK_S + 30, T) + 1) if any(self.AL[b][u] and sum(1 for c in others if self.AL[c][u] and d(self.P[b][u], self.P[c][u]) < FIGHT_LINK) >= 3 for b in back)), None)
            if tj is not None and td_ is not None:
                lead = td_ - tj
                win = (min(tj, td_), max(tj, td_) + 10)
                ahead = {"split_back": tj, "defenders_back": td_, "lead_s": lead,
                         "kills_for": sum(1 for b in st.players[foe] for x in st.death_times.get(b, []) if win[0] <= x <= win[1]),
                         "kills_against": sum(1 for b in st.players[tm] for x in st.death_times.get(b, []) if win[0] <= x <= win[1])}
        mk = lambda ids: sum(1 for a in ids if backline_monk(m, a))   # backline monks, not a smiter (by his bar, R-698)
        onto = None                                       # R-401: a main team push that walks its fight onto the enemy's flag, held by a player standing in his team
        if kind == "push":
            secs, first_t = collections.Counter(), {}
            for t in R:
                ms = [a for a in members if on(a, t)]
                for b in st.players[foe]:
                    if self.AL[b][t] and self.carrying(b, t) and any(d(self.P[b][t], self.P[a][t]) < PUSHFLAG_R for a in ms): secs[b] += SPLIT_STEP; first_t.setdefault(b, t)
            if secs and max(secs.values()) >= PUSHFLAG_S:
                b = max(secs, key=secs.get)
                onto = {"role": m.roles[b], "id": b, "t": first_t[b], "s": secs[b], "place": self.place_words(*self.place_at(b, first_t[b]))}
        solo = None                                       # R-381: a lone player is splitting only when he hits NPCs or trades damage with a defender
        if kind == "split" and max(sizes) == 1:
            busy = bool(npcs) or sum(traded.values()) >= 2 or any(t_in <= x <= t1 + 4 for a in members for x in self.npc_hits.get(a, ()))
            solo = "split" if busy else "other"
        n_in = None                                       # the numbers as the push goes in, read as the fight lines read them: the usual numbers over its fight's first JOIN_S (R-350), not the push's usual size against the usual defenders over the whole push (golden game 1, 3:32: 6 v 3)
        if kind == "push":
            seen, f0 = collections.Counter(), None
            for t in range(t_in - t_in % SPLIT_STEP, min(t_in + 3 * JOIN_S, T) + 1, SPLIT_STEP):
                if f0 is not None and t > f0 + JOIN_S: break
                fs = [f for f in self.fights(t) if f["n"][1] and f["n"][2] and len(f["ids"][tm] & set(members)) * 2 >= len([a for a in members if on(a, t)] or [0])]
                if fs:
                    f = max(fs, key=lambda f: len(f["ids"][tm] & set(members)))
                    f0 = t if f0 is None else f0; seen[(f["n"][tm], f["n"][foe])] += 1
            if seen: n_in = max(seen, key=lambda k: (seen[k], k))
        return {"kind": kind, "tm": tm, "solo": solo, "team": m.tag[tm], "t0": t0, "start": start, "set_out": set_out, "t_in": t_in, "t1": t1, "opening": t_in <= 75, "n_in": n_in,
                "members": [{"role": m.roles[a], "prof": m.A[a].get("p"), "from": span[a][0][0], "to": span[a][-1][1], "left": left[a], "start": walk[a], "left_by": self._walk_why.get((tm, a, span[a][0][0])) if kind == "split" else None, **({"spans": [list(z) for z in span[a]]} if common.MAIN_BUILD else {})} for a in members],      # step 6a (with `common.MAIN_BUILD`): each member's own spells on it (R-439), read by the second through `jobs._spans`
                "ids": members, "size": max(sizes, key=lambda n: (sizes[n], n)), "max": max(sizes), "monks": mk(members),
                "flag_player": self.flag_player(tm, t_in) in members,
                "carried_flag": any(self.carrying(a, t) and on(a, t) for a in members for t in R),
                "way": max(ways, key=ways.get) if ways else None, "where": max(places, key=places.get) if places else None,
                "answer": {"defenders": [m.roles[b] for b in defenders], "ids": defenders, "n": usual, "max": max(ndef) if ndef else 0, "monks": mk(defenders),
                           "behind_s": (t_met - t_in) if t_met is not None else None, "met": met, "arrivals": [(first[b], m.roles[b]) for b in defenders], "went_back": [m.roles[b] for b in covered], "went_back_ids": covered,
                           "went_back_t": covered_t, "swaps": swaps, **({"went_back_at": covered_at, "spells": [[b, [list(z) for z in zs]] for b, zs in sorted(spells.items())]} if common.MAIN_BUILD and kind == "split" else {})},
                "main": {"contact_s": contact * SPLIT_STEP, "up_s": diffs["up"], "even_s": diffs["even"], "down_s": diffs["down"]},
                "end": end, "after": after, "went": went, "lost": [m.roles[a] for _, a in sorted(lost)], "kills": [m.roles[b] for _, b in sorted(kills)],
                "npcs": [k for _, k in sorted(npcs)], "forced_out": forced, "ahead": ahead, "onto_flag": onto, **({"npc_at": [td for td, _ in sorted(npcs)]} if common.MAIN_BUILD else {}),
                **({"arrival": arrival} if kind == "split" else {})}

    ARRIVAL_AT = (0, 30, 60)                              # the defenders are read at the arrival and this long after it (round 10, item 1)
    ARRIVAL_MOST_S = 30                                   # the most of the split there is read over this long from its arrival

    def _arrival(self, tm, foe, members, joined, lo, t_in, t1):
        """When a split truly arrives, and how big (round 10, item 1; r10-read.md "Item 1", from lane 1's print P1). The told second (`t_in`, R-458,
        R-510) and the told size do not move: this is stored beside them. The defender's ground is their doors, footmen, pit and base (R-440: where a
        split can do something), never the field, the stand or the greater stand. At the told second no split player stands there in 302 of 469
        splits: the told second is mostly the crossing, and the first foot on their ground comes a few seconds later (middle 7 s).
        - A member counts toward the arrival, the players there, the most in 30 s, the seconds stood and the split's fight only from his own
          joining of the split (`joined`): a player on it at its told second joins at his own start (his `start`, R-1174), a later joiner at his
          `from`, so a later joiner never moves the arrival, as he never moves the start (item 2's rule 1; Fable Analysis 71, batch read 9
          section 6: RACK v chic 18:46 had "arrived" at 17:41 by a Hammer who joins at 19:44; R-510's Men v RACK 11:00 still arrives 10:59).
        - `t`: the arrival, the presence on their ground that holds the told second, walked back through gaps under SPLIT_GAP_S (R-363's 20 s) and
          never before the split's start (`lo`, R-1174's `start`); if nobody is there at the told second, the first second after it up to the
          split's end (P1's "B"). Before the mend the walk ran to the members' round 9 leaving and 89 of 469 arrivals fell before the start. P1's "A" (the first second from the leaving) is not used: from a start at the old 89 s limit it finds the
          players' earlier time over there (Men v hold: 18:51, the two Eles' earlier split, for a split told 20:20 that arrives 20:49).
          `how`: "there at the told second", "after the told second", or "never stood there" (a stored outcome: `t` None, the counts 0).
        - `there` / `there_roles`: the split's players on their ground at `t`; `most`, `most_t`: the most of them there at one second in the
          ARRIVAL_MOST_S after it (the first such second).
        - `defenders`: at `t`, 30 s and 60 s on (None once the match is over), the defending team's living players on their own ground (`home`)
          and, of those, the ones in the split's fight by the engine's own groups (`fights`, read at the even second: the group that holds a split
          player standing on their ground), not a stand-in distance.
        - `stood_s`, `longest_s`: the seconds from `t` to the split's end with one of its players on their ground, in all and in its longest
          unbroken stretch. Whether a split that never stands 12 s there (R-350) stops being a split is not decided here (r10-read item 1)."""
        st, T = self.st, self.T
        fs = st.side.get(foe)
        def on_g(a, u):
            if not (0 <= u <= T) or not self.AL[a][u] or not self.P[a][u]: return False
            k, sd = self.place_at(a, u)
            return sd == fs and k not in ("field", "stand", "greater stand", None)
        on_s = lambda a, u: u >= joined[a] and on_g(a, u)      # a split player there: on their ground, from his own joining on
        lo, t_in, t1 = int(lo), int(t_in), int(t1)
        there = {u: [a for a in members if on_s(a, u)] for u in range(lo, t1 + 1)}
        if there.get(t_in):
            t = u = t_in
            while u > lo:
                u -= 1
                if there[u]: t = u
                elif t - u >= SPLIT_GAP_S: break
            how = "there at the told second"
        else:
            t = next((u for u in range(t_in, t1 + 1) if there[u]), None)
            how = "never stood there" if t is None else "after the told second"
        roles = lambda ids: [self.m.roles[a] for a in ids]
        if t is None:
            return {"t": None, "how": how, "there": 0, "there_roles": [], "most": 0, "most_t": None,
                    "defenders": {str(h): None for h in self.ARRIVAL_AT}, "stood_s": 0, "longest_s": 0}
        at = lambda u: there[u] if u in there else [a for a in members if on_s(a, u)]
        most_t = max(range(t, min(t + self.ARRIVAL_MOST_S, T) + 1), key=lambda u: (len(at(u)), -u))
        def defenders(u):
            if u > T: return None
            home = [b for b in st.players[foe] if on_g(b, u)]
            v = u - u % SPLIT_STEP
            sp = {a for a in members if on_s(a, v)}
            fought = {b for f in self.fights(v) if f["ids"][tm] & sp for b in f["ids"][foe]}
            return {"home": roles(home), "in_fight": roles(b for b in home if b in fought)}
        secs = [u for u in range(t, t1 + 1) if there[u]]
        longest, run, prev = 0, 0, None
        for u in secs:
            run = run + 1 if prev == u - 1 else 1
            longest, prev = max(longest, run), u
        return {"t": t, "how": how, "there": len(there[t]), "there_roles": roles(there[t]), "most": len(at(most_t)), "most_t": most_t,
                "defenders": {str(h): defenders(t + h) for h in self.ARRIVAL_AT}, "stood_s": len(secs), "longest_s": longest}

    def way_out(self):
        """A team going out of its base by a door (his commentary: "sends six out the back door"), one record each
        time: three or more of a team, half of them or more its main team, pass out of their own base or pit along the
        same drawn door (or past that door's footies) within WAY_OUT_GAP_S of each other and are still out of their
        own ground WAY_OUT_GAP_S later. Each record: when the first of them reached the door, the team, the door, who."""
        if self._wo is not None: return self._wo
        st, m, T, ev = self.st, self.m, self.T, []
        doorof = {"front door": "front door", "back door": "back door", "front footies": "front door", "back footies": "back door"}
        for tm in st.teams:
            own = st.side.get(tm)
            if self.hall is None or own is None: continue
            for a in st.players[tm]:
                inside, door, t_door = True, None, None        # everyone starts in his base
                for u in range(0, T + 1, SPLIT_STEP):
                    if not self.AL[a][u]: inside, door = False, None; continue
                    k, sd = self.place_at(a, u)
                    if sd == own and k in ("pit", "base"): inside, door, t_door = True, None, None
                    elif sd == own and k in doorof:
                        if inside: door, t_door = doorof[k], (u if door is None else t_door)      # the last door he is on before he is out (two doors can leave by one corridor)
                    else:
                        if inside and door is not None and u - t_door <= 60: ev.append((tm, door, u, t_door, a))
                        inside, door = False, None
        ev.sort(key=lambda x: (x[0], x[1], x[2]))
        groups = []
        for tm, door, u, t_door, a in ev:
            g = groups[-1] if groups else None
            if g and g["tm"] == tm and g["door"] == door and u - g["t1"] <= WAY_OUT_GAP_S: g["ids"].append(a); g["t1"] = u; g["t"] = min(g["t"], t_door)
            else: groups.append({"tm": tm, "door": door, "t": t_door, "t1": u, "ids": [a]})
        out = []
        for g in groups:
            v = min(g["t1"] + WAY_OUT_GAP_S, T); own = st.side.get(g["tm"])
            still = [a for a in g["ids"] if self.AL[a][v] and not (self.place_at(a, v)[1] == own and self.place_at(a, v)[0] in ("pit", "base") + tuple(doorof))]
            main = self.main_team(g["tm"], min(g["t1"] + 4 - (g["t1"] + 4) % SPLIT_STEP, T))
            if len(g["ids"]) < 3 or len(still) * 2 < len(g["ids"]) or sum(1 for a in g["ids"] if a in main) * 2 < len(g["ids"]): continue
            out.append(dict(g, team=m.tag[g["tm"]], n=len(g["ids"]), roles=[m.roles[a] for a in g["ids"]]))
        self._wo = sorted(out, key=lambda g: g["t"])
        return self._wo

    # ---- joins, leaves and swaps; the split fight record (R-365, R-374)
    def _fight_index(self):
        """second -> {player: the fight he stands in}, for fights with both teams in them, read every SPLIT_STEP."""
        if self._fi is None:
            self._fi = {}
            for t in range(0, self.T + 1, SPLIT_STEP):
                row = {}
                for f in self.fights(t):
                    if f["n"][1] and f["n"][2]:
                        for a in f["ids"][1] | f["ids"][2]: row[a] = f
                self._fi[t] = row
        return self._fi

    def on_pit(self):
        """Who is on the pit NPCs (R-378, R-387): one record each stretch in which a team trades damage with the
        enemy's knights, bodyguard or Guild Lord, a stretch ending after 30 s without any. Each record: when, the
        attacking team, whose pit, the players on them, and which NPCs."""
        out = []
        for tm_s, act in self.pit_act.items():
            cur = None
            for u in sorted(act):
                if cur is not None and u - cur["t1"] <= 30: cur["t1"] = u; cur["ids"] |= act[u]; cur["npcs"] |= self.pit_kind[tm_s][u]
                else:
                    cur = {"t": u, "t1": u, "tm": 3 - tm_s, "team": self.m.tag[3 - tm_s], "foe": self.m.tag[tm_s], "ids": set(act[u]), "npcs": set(self.pit_kind[tm_s][u])}
                    out.append(cur)
        for r in out: r["roles"] = sorted(self.m.roles[a] for a in r["ids"])
        return sorted(out, key=lambda r: r["t"])

    def undefended(self):
        """When a split is left with nobody defending it (R-374: "hdm's ranger is undefended"). The answer in an
        attempt's record is who met it; this follows it afterwards: each stretch of UNDEFENDED_S or longer, during an
        attempt, with no living enemy within FIGHT_LINK of any of its players on the enemy's ground. One record a
        stretch: when it starts and ends, the splitting team, who is on it, where, and whether it had been defended."""
        if self._und is not None: return self._und
        st, m, S, out = self.st, self.m, SPLIT_STEP, []
        for x in self.attempts():
            if x.get("kind") != "split" or x.get("solo") == "other": continue
            tm = x["tm"]; foe = 3 - tm
            ids = [a for a in st.players[tm] if m.roles[a] in {y["role"] for y in x["members"]}]
            span = {a: next((y["from"], y["to"]) for y in x["members"] if y["role"] == m.roles[a]) for a in ids}
            cur, had = None, False
            for u in range(int(x["t_in"]) - int(x["t_in"]) % S, min(int(x["t1"]), self.T) + 1, S):
                on = [a for a in ids if span[a][0] <= u <= span[a][1] and self.AL[a][u] and self.P[a][u]]
                near = on and any(self.AL[e][u] and self.P[e][u] and d(self.P[e][u], self.P[a][u]) < FIGHT_LINK for e in st.players[foe] for a in on)
                if on and not near:
                    if cur is None: cur = {"t": u, "t1": u, "ids": on, "had": had}
                    cur["t1"] = u
                else:
                    if cur and cur["t1"] - cur["t"] >= UNDEFENDED_S: out.append(cur)
                    cur = None; had = had or bool(near)
            if cur and cur["t1"] - cur["t"] >= UNDEFENDED_S: out.append(cur)
            for r in out:
                if "team" not in r:
                    z = collections.Counter(self.place_at(a, u) for a in r["ids"] for u in range(r["t"], r["t1"] + 1, 6) if self.AL[a][u] and self.P[a][u])
                    r.update(team=x["team"], foe=m.tag[foe], roles=[m.roles[a] for a in r["ids"]], place=self.place_words(*max(z, key=lambda k: (z[k], str(k)))))
        self._und = sorted(out, key=lambda r: r["t"])
        return self._und

    def ground(self):
        """Ground, one record each time a group moves up or back (R-374: "falls back to its footies", "pushes up to
        the front door", "the split is pushed toward its pit"). Read for each main team and for each side of a split
        fight. A group's depth is the walked distance of its middle player from its own Guild Lord, read every 2 s; a
        move is GROUND_MOVE or more of it covered within GROUND_S by the same players, ended once the group comes
        GROUND_BACK the other way. The reading starts again when the depth jumps (a wipe and a base res, or the group
        being different players), so those are never told as moves. Each record: when it started and ended, the team,
        which group (main or split), back or up, where from and to, how far, who, the enemy next to it at the start
        (pressed) and at the end (followed), and whether the two were trading damage as it began."""
        if self._gr is not None: return self._gr
        st, m, hall, T, S = self.st, self.m, self.hall, self.T, SPLIT_STEP
        out = []
        def read(tm, row, group):
            side, foe = st.side.get(tm), 3 - tm
            MOVE = GROUND_MOVE if group == "main" else GROUND_SPLIT_MOVE; BACK = MOVE // 2
            fld = hall.to(hall.lord[side])
            dep = lambda x, u: fld.get(hall.snap(self.P[x][u]))
            row = [(u, (lambda ds: statistics.median(ds) if len(ds) >= 2 else None)(sorted(v for v in (dep(x, u) for x in g) if v is not None)), g) for u, g in row]
            runs, cur = [], []
            for x in row:                                    # unbroken stretches of walking
                if x[1] is None or (cur and abs(x[1] - cur[-1][1]) > GROUND_JUMP):
                    if len(cur) > 2: runs.append(cur)
                    cur = [] if x[1] is None else [x]
                else: cur.append(x)
            if len(cur) > 2: runs.append(cur)
            for run in runs:
                segs, piv, ext, way = [], 0, 0, 0
                for i in range(1, len(run)):
                    dv = run[i][1] - run[ext][1]
                    if way == 0:
                        if abs(run[i][1] - run[piv][1]) >= BACK: way, ext = (1 if run[i][1] > run[piv][1] else -1), i
                    elif dv * way > 0: ext = i
                    elif -dv * way >= BACK:
                        segs.append((piv, ext, way)); piv, ext, way = ext, i, -way
                if way: segs.append((piv, ext, way))
                for i0, i1, way in segs:
                    full = run[i1][1] - run[i0][1]
                    if abs(full) < MOVE: continue
                    a = max(i for i in range(i0, i1 + 1) if abs(run[i][1] - run[i0][1]) <= 0.15 * abs(full))
                    b = min(i for i in range(a, i1 + 1) if abs(run[i][1] - run[i1][1]) <= 0.15 * abs(full))
                    best, fast = None, a                      # the fastest GROUND_MOVE inside it must fit in GROUND_S; the move is told from there
                    for i in range(a, b + 1):
                        j = next((j for j in range(i + 1, b + 1) if abs(run[j][1] - run[i][1]) >= MOVE), None)
                        if j is not None and (best is None or run[j][0] - run[i][0] < best): best, fast = run[j][0] - run[i][0], i
                    if best is None or best > GROUND_S: continue
                    u0, u1, g0, g1 = run[a][0], run[b][0], run[a][2], run[b][2]
                    same = [x for x in g0 if x in g1]         # the same players must have made the move: a group that only gains or loses players has not moved
                    dd = [dep(x, u1) - dep(x, u0) for x in same if dep(x, u0) is not None and dep(x, u1) is not None]
                    if len(dd) < 2 or len(dd) * 2 < len(g0) or statistics.median(dd) * way < MOVE * 0.75: continue
                    def where(g, u):
                        z = collections.Counter(self.place_at(x, u) for x in g)
                        return max(z, key=lambda k: (z[k], str(k)))
                    near = lambda g, u: [e for e in st.players[foe] if self.AL[e][u] and self.P[e][u] and any(d(self.P[e][u], self.P[x][u]) < FIGHT_LINK for x in g)]
                    k0, k1 = where(g0, u0), where(g1, u1)
                    if way < 0:                               # a fall back that comes to rest at the team's own footies is told as falling to them (R-307, R-391),
                        ke = where([x for x in run[i1][2] if x in g0] or run[i1][2], run[i1][0])      # though most of the way was covered before reaching them
                        if ke[0].endswith("footies") and ke[1] == side: k1 = ke
                    out.append({"t": run[fast][0], "t0": u0, "t1": u1, "team": m.tag[tm], "tm": tm, "group": group, "way": "up" if way > 0 else "back", "dist": round(abs(run[b][1] - run[a][1])),
                                "from": self.place_words(*k0), "to": self.place_words(*k1), "from_kind": k0[0], "from_side": k0[1], "to_kind": k1[0], "to_side": k1[1],
                                "ids": sorted(g0), "n": len(g0), "pressed": len(near(g0, u0)), "followed": len(near(g1, u1)),
                                "fighting": self.contact(set(g0), set(st.players[foe]), max(u0 - 10, 0), u0)})
        if hall is not None:
            for tm in st.teams:
                if st.side.get(tm) is None: continue
                read(tm, [(u, [x for x in self.main_team(tm, u) if self.AL[x][u] and self.P[x][u]]) for u in range(0, T + 1, S)], "main")
                for r in self.split_fights():
                    mem = [x for x in r["members"][m.tag[tm]]]
                    read(tm, [(u, [x["id"] for x in mem if any(s_ <= u <= e for s_, e in x["spans"]) and self.AL[x["id"]][u] and self.P[x["id"]][u]])
                              for u in range(int(r["t0"]) - int(r["t0"]) % S, int(r["t1"]) + 1, S)], "split")
        self._gr = sorted(out, key=lambda x: x["t"])
        return self._gr

    def moves(self):
        """Every join, leave and swap at a fight, one record each (R-374): the collapses and rotations Denning calls.
        Read player by player, so a fight that breaks up or merges does not hide it. A player joins when he comes to
        stand in a fight (JOIN_S or longer, R-350) with players he was not with JOIN_LOOK_S earlier, having moved
        JOIN_MOVE or more and JOIN_LEAD times further than they did (otherwise the fight came to him: two groups
        meeting is a fight starting, not a join). A leave is the same read forwards, for a player who stays alive. Each
        record: the second, the team, who, the place, the numbers before and after, whether he came from a res,
        whether he left for the flag and where a leaver went. Swaps are read inside a split fight (split_fights)."""
        if self._mv is not None: return self._mv
        m, T, S = self.m, self.T, SPLIT_STEP
        idx = self._fight_index()
        comp = lambda a, t: ((idx[t][a]["ids"][1] | idx[t][a]["ids"][2]) - {a}) if a in idx[t] else frozenset()
        def travel(ids, u, v):
            ids = [x for x in ids if self.AL[x][u] and self.AL[x][v]]
            return d(self.centre(ids, u), self.centre(ids, v)) if ids else None
        def engaged(f, t):                                   # the two sides of that group trade damage or stand within an aggro bubble (JOIN_ENGAGE)
            i1, i2 = f["ids"][1], f["ids"][2]
            if any(d(self.P[x][t], self.P[y][t]) < JOIN_ENGAGE for x in i1 for y in i2 if self.AL[x][t] and self.AL[y][t]): return True
            return any((x in i1 and y in i2) or (x in i2 and y in i1) for u in range(max(t - JOIN_ENGAGE_S, 0), min(t + JOIN_ENGAGE_S, T) + 1) for x, y in self.acts.get(u, ()))
        ev = []
        for a in m.PL:
            tm, stays, cur = m.team(a), [], None
            for t in range(0, T + 1, S):
                c = comp(a, t)
                if not c: continue
                if cur is not None and t - cur["t1"] <= JOIN_S and len(c & cur["last"]) * 2 >= min(len(c), len(cur["last"])): cur["t1"], cur["last"] = t, c      # out of it for less than JOIN_S is not a leave (R-350)
                else:
                    if cur: stays.append(cur)
                    cur = {"t0": t, "t1": t, "first": c, "last": c}
            if cur: stays.append(cur)
            for s_ in stays:
                t0, t1 = s_["t0"], s_["t1"]
                if t1 - t0 < JOIN_S: continue
                u = max(t0 - JOIN_LOOK_S, 0)
                ua = next((x for x in range(u, t0) if self.AL[a][x]), None)
                if t0 >= 6 and len(s_["first"]) >= 2 and ua is not None:
                    theirs = travel(s_["first"], u, t0)
                    fresh = [x for x in s_["first"] if x not in comp(a, u - u % S)]
                    mine = d(self.P[a][ua], self.P[a][t0])
                    if theirs is not None and len(fresh) * 2 >= len(s_["first"]) and mine >= JOIN_MOVE and mine >= JOIN_LEAD * theirs and engaged(idx[t0][a], t0):
                        f = idx[t0][a]
                        ev.append({"t": t0, "kind": "join", "tm": tm, "ids": [a], "with": s_["first"], "place": f["place"], "n": (f["n"][1], f["n"][2]),
                                   "res": any(t0 - 60 <= td <= t0 for td in self.st.death_times.get(a, [])), "stay_s": t1 - t0})
                v = min(t1 + JOIN_LOOK_S, T)
                if t1 <= T - 6 and len(s_["last"]) >= 2 and all(self.AL[a][x] for x in range(t1, v + 1)):
                    theirs = travel(s_["last"], t1, v)
                    mine = d(self.P[a][t1], self.P[a][v])
                    foes = travel([x for x in s_["last"] if m.team(x) != tm], t1, v)      # he went further than the enemy he faced: if the enemy walked off and he stayed, he did not leave (golden game 1, 7:24)
                    if theirs is not None and len(comp(a, v - v % S) & s_["last"]) * 2 < len(s_["last"]) and mine >= JOIN_MOVE and mine >= JOIN_LEAD * theirs and (foes is None or mine > foes) and engaged(idx[t1][a], t1):
                        f = idx[t1][a]
                        ev.append({"t": t1, "kind": "leave", "tm": tm, "ids": [a], "with": s_["last"], "place": f["place"], "n": (f["n"][1], f["n"][2]),
                                   "flag": any(t1 <= p <= t1 + 60 for p in self.pick.get(a, ())), "stay_s": t1 - t0, "to": self.place_words(*self.place_at(a, v))})
        ev.sort(key=lambda x: (x["kind"], x["tm"], x["t"]))
        merged = []
        for x in ev:                                         # players arriving or leaving together are one move
            y = merged[-1] if merged else None
            if y and y["kind"] == x["kind"] and y["tm"] == x["tm"] and x["t"] - y["t1"] <= 6 and (len(x["with"] & y["with"]) >= 2 or set(x["ids"]) & y["with"] or set(y["ids"]) & x["with"]):
                y["ids"] += x["ids"]; y["each"].append((x["ids"][0], x["t"], x["stay_s"])); y["t1"] = x["t"]; y["with"] = y["with"] | x["with"]
                y["res"] = y.get("res") and x.get("res"); y["flag"] = y.get("flag") and x.get("flag")
                if x["kind"] == "join": y["n"], y["place"] = x["n"], x["place"]
            else: merged.append(dict(x, t1=x["t"], each=[(x["ids"][0], x["t"], x["stay_s"])]))
        for x in merged:
            k = len(x["ids"]); n = x["n"]
            side = (k, 0) if x["tm"] == 1 else (0, k)
            if x["kind"] == "join": x["before"], x["after"] = (max(n[0] - side[0], 0), max(n[1] - side[1], 0)), n
            else: x["before"], x["after"] = n, (max(n[0] - side[0], 0), max(n[1] - side[1], 0))
            x["roles"] = [m.roles[a] for a in x["ids"]]; x["team"] = m.tag[x["tm"]]
        self._mv = sorted(merged, key=lambda x: x["t"])
        return self._mv

    def split_fights(self):
        """The split fights of the match, one record each (R-365): a fight away from both main teams, at least
        SPLIT_FIGHT_MIN a side when it opens, kept as one record for as long as the same two groups stay on each other,
        wherever it drifts and whoever is pushing (out of contact for up to SPLIT_FIGHT_GAP_S is still the same fight).
        Each record: when, who on each side and from when to when, who started it (whose ground it opened on), the
        seconds on each team's ground and between them, the usual numbers and monks a side (R-378), the joins, leaves
        and swaps inside it (moves), who was pulled off it onto the main fight (pulled), NPCs taken and deaths by side, what the main teams had meanwhile, and the split
        attempts it covers (those are told as this one fight, not as separate splits)."""
        if self._sf is not None: return self._sf
        st, m, T, S = self.st, self.m, self.T, SPLIT_STEP
        side_tm = {v: k for k, v in st.side.items()}
        mainers = {}
        def in_main(ids, tm, t):
            if (tm, t) not in mainers: mainers[(tm, t)] = [a for a in self.main_team(tm, t) if self.AL[a][t]]
            mt = mainers[(tm, t)]
            return bool(mt) and sum(1 for a in mt if a in ids) * 2 >= len(mt)
        recs, mainn = [], {}
        for t in range(0, T + 1, S):
            for f in self.fights(t):
                n = f["n"]
                if not (n[1] and n[2]): continue
                ids = f["ids"][1] | f["ids"][2]
                if in_main(ids, 1, t) or in_main(ids, 2, t):
                    mainn[t] = (n[1], n[2]); continue
                best = None
                for r in recs:
                    if t - r["seen"] > SPLIT_FIGHT_GAP_S: continue
                    rc = {tm: {a for a, u in r["last"].items() if m.team(a) == tm and t - u <= 30 and self.AL[a][t]} or {a for a, u in r["last"].items() if m.team(a) == tm and u == r["seen"]} for tm in (1, 2)}
                    o1, o2 = len(f["ids"][1] & rc[1]), len(f["ids"][2] & rc[2])
                    if o1 and o2 and (o1 + o2) * 2 >= min(len(ids), len(rc[1]) + len(rc[2])) and (best is None or o1 + o2 > best[0]): best = (o1 + o2, r)
                if best is None:
                    if min(n[1], n[2]) < SPLIT_FIGHT_MIN: continue
                    r = {"t0": t, "seen": t, "last": {}, "at": collections.defaultdict(list), "track": []}
                    recs.append(r)
                else: r = best[1]
                r["seen"] = t
                for a in ids: r["last"][a] = t; r["at"][a].append(t)
                r["track"].append((t, n[1], n[2], f["place"], f["side"], f["kind"]))
        out, atts = [], self.attempts()
        mk = lambda ids: sum(1 for a in ids if backline_monk(m, a))
        cl = lambda x: max(min(int(x), T), 0)
        for r in recs:
            t0, t1 = r["t0"], r["seen"]
            if len(r["track"]) * S < SPLIT_MIN_S or t1 - t0 < SPLIT_MIN_S: continue
            span = {}
            ticks = [x[0] for x in r["track"]]
            for a, ts in r["at"].items():      # a stay ends when the fight goes on without him for JOIN_S of its own time: a lull in the fight itself is not a leave
                sp, had, miss = [], set(ts), 0
                for t in ticks:
                    if t in had:
                        if sp and miss * S <= JOIN_S: sp[-1][1] = t
                        else: sp.append([t, t])
                        miss = 0
                    else: miss += 1
                sp = [(s_, e) for s_, e in sp if e - s_ >= JOIN_S]
                if sp: span[a] = sp
            mem = {tm: sorted((a for a in span if m.team(a) == tm), key=lambda a: span[a][0][0]) for tm in (1, 2)}
            if not (mem[1] and mem[2]): continue
            first = [x for x in r["track"] if x[0] <= t0 + 10]
            sd = collections.Counter(x[4] for x in first).most_common(1)[0][0]
            started = (3 - side_tm[sd]) if sd in side_tm and collections.Counter(x[5] for x in first).most_common(1)[0][0] not in ("stand", "greater stand") else None
            ground = collections.Counter()
            for x in r["track"]: ground[side_tm.get(x[4]) if x[5] not in ("stand", "greater stand", "field") else 0] += S
            nums = collections.Counter((x[1], x[2]) for x in r["track"])
            on = lambda a, t: any(s_ <= t <= e for s_, e in span.get(a, ()))
            monks = {tm: collections.Counter(mk([a for a in mem[tm] if on(a, x[0])]) for x in r["track"]).most_common(1)[0][0] for tm in (1, 2)}
            everyone = set(mem[1]) | set(mem[2])
            inside = [x for x in self.moves() if t0 - 4 <= x["t"] <= t1 + 4 and len(x["with"] & everyone) * 2 >= len(x["with"])]
            pulled = []
            swaps = []         # a swap (R-374): a new player comes into the fight within SWAP_S of one who had been in it leaving it
            for tm_ in (1, 2):
                ins = [(s_, a) for a in mem[tm_] for i, (s_, e) in enumerate(span[a])
                       if s_ > t0 + JOIN_S and e - s_ >= SWAP_STAY_S and not (i and s_ - span[a][i - 1][1] <= 60)]
                outs = [(e, a, e - s_) for a in mem[tm_] for i, (s_, e) in enumerate(span[a])
                        if e < t1 - JOIN_S and e - s_ >= SWAP_STAY_S and not (i + 1 < len(span[a]) and span[a][i + 1][0] - e <= 60)
                        and not any(e - 2 <= td <= e + 6 for td in st.death_times.get(a, []))]
                gone = set()
                for tj, a in sorted(ins):
                    c = [o for o in outs if o[1] != a and abs(o[0] - tj) <= SWAP_S and (o[0], o[1]) not in gone]
                    if c:
                        o = min(c, key=lambda o: (abs(o[0] - tj), -o[2])); gone.add((o[0], o[1]))
                        swaps.append({"t": max(tj, o[0]), "team": m.tag[tm_], "tm": tm_, "in": m.roles[a], "out": m.roles[o[1]], "in_id": a, "out_id": o[1], "t_in": tj, "t_out": o[0]})
                # pulled off the split onto the main fight (Denning: "pulling the ele off the split"): a player who goes out of it
                # as above and, within JOIN_LOOK_S, stands in his main team's fight and is still in it JOIN_S later. Told from
                # here because a split fight that falls back into the main fight for a moment hides it from moves()
                idx = self._fight_index()
                for e, a, _ in outs:
                    u = next((u for u in range(e + S, min(e + JOIN_LOOK_S, T - JOIN_S) + 1, S) if a in idx[u] and in_main(idx[u][a]["ids"][1] | idx[u][a]["ids"][2], tm_, u)), None)
                    if u is None or not all(self.AL[a][x] for x in range(e, u + JOIN_S + 1)): continue
                    v = u + JOIN_S - JOIN_S % S; f = idx[v].get(a)
                    if f is None or not in_main(f["ids"][1] | f["ids"][2], tm_, v) or len(f["ids"][tm_] & set(mem[tm_])) * 2 > f["n"][tm_]: continue      # not when the split fight itself has become the main fight
                    pulled.append({"t": u, "team": m.tag[tm_], "tm": tm_, "role": m.roles[a], "id": a, "t_out": e, "place": f["place"], "n": (f["n"][1], f["n"][2])})
            deaths = {tm: [m.roles[a] for td, a in sorted((td, a) for a in mem[tm] for td in st.death_times.get(a, []) if any(s_ - 1 <= td <= e + 4 for s_, e in span[a]))] for tm in (1, 2)}
            npcs = {1: [], 2: []}
            for x, td in st.npc_dead.items():
                v = st.geo.npcs.get(x)
                if not v or v.get("team") not in (1, 2) or not (t0 <= td <= t1 + 4): continue
                by = 3 - v["team"]; u = cl(td)
                if v.get("pos") is not None and any(on(a, u - u % S) and self.P[a][u] and d(self.P[a][u], v["pos"]) < NPC_NEAR for a in mem[by]): npcs[by].append((td, v["kind"].replace("_", " ")))
            for tm in (1, 2):
                for td in self.foot_dead.get(3 - tm, ()):
                    u = cl(td)
                    if t0 <= td <= t1 + 4 and any(on(a, u - u % S) and str(self._deep(a, u) or "").endswith("footies") for a in mem[tm]): npcs[tm].append((td, "footman"))
            mm = collections.Counter()
            for x in r["track"]:
                if x[0] in mainn: a_, b_ = mainn[x[0]]; mm["up" if a_ > b_ else "down" if a_ < b_ else "even"] += S
            cov = [i for i, x in enumerate(atts) if x["kind"] == "split" and set(x["ids"]) & set(mem[x["tm"]])
                   and (min(x["t1"], t1) - max(x["t_in"], t0)) * 2 >= (x["t1"] - x["t_in"])]
            p0 = collections.Counter(x[3] for x in first).most_common(1)[0][0]
            start = {}
            for tm in (1, 2):
                a0 = [a for a in mem[tm] if span[a][0][0] <= t0 + 20]
                start[tm] = a0 or [a for a in mem[tm] if span[a][0][0] == min(span[b][0][0] for b in mem[tm])]
            left = min((atts[i]["t0"] for i in cov if atts[i]["tm"] == started), default=t0) if started else t0
            away = lambda tm: all(a not in self.main_team(tm, min(20, T)) for a in start[tm])
            both = t0 <= 75 and away(1) and away(2)
            out.append({"t0": t0, "t1": t1, "t_left": min(left, t0), "opening": t0 <= 75, "both_opening": both, "start": {m.tag[tm]: [m.roles[a] for a in start[tm]] for tm in (1, 2)}, "place": p0, "started": m.tag[started] if started else None, "started_tm": started,
                        "members": {m.tag[tm]: [{"role": m.roles[a], "id": a, "from": span[a][0][0], "to": span[a][-1][1], "spans": span[a]} for a in mem[tm]] for tm in (1, 2)},
                        "ids": {tm: mem[tm] for tm in (1, 2)}, "n": max(nums, key=nums.get), "monks": {m.tag[tm]: monks[tm] for tm in (1, 2)},
                        "ground_s": {m.tag[1]: ground[1], m.tag[2]: ground[2], "between": ground[0]}, "linked_s": len(r["track"]) * S,
                        "moves": [{"t": x["t"], "kind": x["kind"], "team": x["team"], "roles": x["roles"]} for x in inside], "swaps": swaps, "pulled": pulled,
                        "npcs": {m.tag[tm]: [k for _, k in sorted(npcs[tm])] for tm in (1, 2)}, "deaths": {m.tag[tm]: deaths[tm] for tm in (1, 2)},
                        "main": {"up_s": mm["up"], "even_s": mm["even"], "down_s": mm["down"]}, "attempts": cov})
        self._sf = out
        return self._sf

    def base_zones(self):
        """The places that are in the enemy's base for the base res (R-359; asked by `caught` and by the res spots of `jobs.res_spots`)."""
        inb = ("pit", "base", "front door", "back door", "front footies", "back footies")
        if self.hall is not None and (self.hall.features.get("base_res") or {}).get("footmen_in_base") is False:
            inb = inb[:4]                                     # a hall where a team at the footmen is not in the base for the base res (R-574, Isle of Jade: "too far to have an issue with base res"); kept with the hall's features
        return inb

    def caught(self):
        """Caught out (R-359): a team in the enemy's base CAUGHT_S or less before the defenders' base res, outnumbered
        or about to be once the dead come back. One record a base res and attacking team, with what followed."""
        st, m, out = self.st, self.m, []
        inb = self.base_zones()
        for tm in st.teams:
            foe = 3 - tm
            for B in st.res_marks(self.T):
                u = B - 6
                att = [a for a in st.players[tm] if self.AL[a][u] and self._deep(a, u) in inb]
                if not att: continue
                res = [b for b in st.players[foe] if not self.AL[b][B - 6] and any(self.AL[b][x] for x in range(B - 3, min(B + 4, self.T) + 1))]   # the replay clock runs up to 2 s off the res
                home = [b for b in st.players[foe] if self.AL[b][u] and any(d(self.P[b][u], self.P[a][u]) < FIGHT_LINK for a in att)]
                since = next((x for x in range(u, max(B - 90, 0), -SPLIT_STEP) if not any(self.AL[a][x] and self._deep(a, x) in inb for a in att)), None)
                if not res: continue
                # R-507: a team that had left the base before the res has left, though it stands at the door again as the res lands (옷옷옷옷 v RACK 9:40: all of it is out in
                # the field at 9:40 and back in front of RACK's front door at 9:50, "DOES NOT stay in base. All members leave base before base res"): it was in, then all out,
                # within the 30 s before the res. Tried first and not kept: counting a door as outside the base, which lost two rows he graded Classic and correct (HC v Team
                # 17:40, Men v Crew 25:40: teams that never left stand at the door, which is inside the labelled base)
                was_in = lambda x: any(self.AL[a][x] and self._deep(a, x) in inb for a in att)
                outs = [x for x in range(max(B - 30, 0), u, SPLIT_STEP) if not was_in(x)]
                if outs and any(was_in(x) for x in range(max(B - 90, 0), outs[0], SPLIT_STEP)): continue
                dead = sorted({m.roles[a] for a in att for td in st.death_times.get(a, []) if B <= td <= B + 60})
                v = min(B + 6, self.T)
                stay = [a for a in att if self.AL[a][v] and self._deep(a, v) in inb]
                # a player left at a door on his own, his team gone from the base, has not stayed in it (R-507: 옷옷옷옷 v RACK 16:00, "none stay": six leave the pit as the res
                # lands and the 8 Monk, who never went further in than the front door, still stands at it). A team standing at a door together has stayed (HC v Team 17:40)
                stay = [a for a in stay if self._deep(a, v) in ("pit", "base") or any(b != a and d(self.P[a][v], self.P[b][v]) < FIGHT_LINK for b in stay)]
                if not any(self.AL[a][min(B + 2, self.T)] and self._deep(a, min(B + 2, self.T)) in inb for a in att) and all(self.AL[a][min(B + 2, self.T)] for a in att): continue      # all out, alive, by the res: it left before the res (timing), it was not caught
                if not stay and all(self.AL[a][min(B + 6, self.T)] for a in att): continue      # ... and a team on its way out as the res lands, all out and alive 6 s on, has left (R-507: 옷옷옷옷 v RACK 15:40, "none stay")
                out.append({"t": B, "tm": tm, "team": m.tag[tm], "attackers": len(att), "defenders": len(home), "coming_back": len(res),
                            "outnumbered": len(att) < len(home) + len(res), "lead_lost": len(att) > len(home) and len(att) <= len(home) + len(res),
                            "went_in": (since + SPLIT_STEP) if since is not None else None, "stayed": len(stay), "lost_after": dead, "ids": att})
        return sorted(out, key=lambda x: x["t"])

    # ---- the flag record: what each flag cost and how it was used (R-360, R-362)
    def flags_record(self):
        """One record a flag life, on top of flag_lives (form, carriers, how it ended): the runner (role, profession),
        when he set off for it and how long he was away from his team for it (R-360: seconds from leaving the group
        to standing with three team mates again, or to the flag's end); whether the next flag was already waiting at
        the spawn when this one ended; a back cap (capped with nobody of the enemy at the stand while the enemy's main
        team stood on the capper's own ground); whether it travelled with a split; where it was dropped; the enemy's
        boost clock when it was picked up and whether it beat that boost; and whether a carrier died holding it."""
        if self._fr is not None: return self._fr
        st, m, T, out = self.st, self.m, self.T, []
        lives = self.flag_lives()
        cl = lambda x: max(min(int(x), T), 0)
        for i, L in enumerate(lives):
            tm, foe = L["team"], 3 - L["team"]
            ser = [c for c in L["carries"] if c[0] in L["serious"]]
            if not ser: continue
            a, tp = ser[0][0], cl(ser[0][1])
            end = cl(L["end"] if L["end"] is not None else self.carry_to(ser[-1], [L]))
            with_team = lambda x, u: self.AL[x][u] and sum(1 for b in st.players[tm] if b != x and self.AL[b][u] and d(self.P[x][u], self.P[b][u]) < FIGHT_LINK) >= 3
            left = next((u for u in range(tp, max(tp - 90, -1), -1) if with_team(a, u)), None)
            back = next((u for u in range(tp, min(end + 20, T) + 1) if with_team(a, u)), None)
            away = ((back if back is not None else min(end, T)) - (left if left is not None else tp))
            nxt = next((x for x in lives[i + 1:] if x["team"] == tm and any(c[0] in x["serious"] for c in x["carries"])), None)
            n0 = next((c for c in nxt["carries"] if c[0] in nxt["serious"]), None) if nxt else None
            backup = bool(n0) and L["how"] == "captured" and (n0[1] <= end + 3 or (self.AL[n0[0]][end] and d(self.P[n0[0]][end], self.spawn[tm]) < SPAWN_R))
            back_cap = False
            if L["how"] == "captured":
                c = L["capper"]
                near = [b for b in st.players[foe] if self.AL[b][end] and self.P[c][end] and d(self.P[b][end], self.P[c][end]) < FIGHT_LINK]
                over = [b for b in self.main_team(foe, end) if self.AL[b][end] and self._deep(b, end)]
                back_cap = not near and len(over) >= 3
            split = any(c[0] in self._over(tm, u)[0] for c in ser for u in range(cl(c[1]) - cl(c[1]) % SPLIT_STEP, cl(self.carry_to(c, [L])) + 1, SPLIT_STEP))
            died = [m.roles[c[0]] for c in ser if c[2] is not None and any(abs(td - c[2]) <= 2 for td in st.death_times.get(c[0], []))]
            drop = None
            e_, how_ = self.carry_end(L, next(j for j, c in enumerate(L["carries"]) if c is ser[-1]))      # a put-down, recorded or shown by the flag object; a limit is none (R-460)
            if L["how"] != "captured" and "end_not_known" not in how_ and self.hall is not None and self.P[ser[-1][0]][cl(e_)]:
                drop = self.place_words(*self.place_at(ser[-1][0], cl(e_)))
            owner, since = st.stand_owner(tp)
            clock = round(BOOST_EVERY - (tp - since) % BOOST_EVERY) if owner == foe else None
            # the way it was run (R-373): the drawn flag run followed to the stand and on the walk back for it, and the own door it went out by
            trk = [self.P[c[0]][u] for c in ser for u in range(cl(c[1]), cl(self.carry_to(c, [L])) + 1) if self.AL[c[0]][u]]
            if self.hall is not None:                          # ... to his arrival at the stand: what he walks while he holds it there is not the route
                i = next((i for i, p in enumerate(trk) if p and d(p, self.hall.stand) <= ROUTE_ENDS), None)
                if i is not None: trk = trk[:i + 1]
            route = self._flag_route(tm, trk)
            back_route = None                                  # the walk back counts only when it began around the stand
            if left is not None and self.hall is not None and self.AL[a][left] and self.place_at(a, left)[0] in ("stand", "greater stand"):
                back_route = self._flag_route(tm, [self.P[a][u] for u in range(left, tp + 1) if self.AL[a][u]])
            door = None
            if self.hall is not None:
                for c in ser:
                    for u in range(cl(c[1]), cl(self.carry_to(c, [L])) + 1, SPLIT_STEP):
                        if not self.AL[c[0]][u]: continue
                        k_, sd_ = self.place_at(c[0], u)
                        if sd_ == st.side.get(tm) and k_ in ("front door", "back door"): door = k_; break
                        if k_ in ("stand", "greater stand"): break
                    if door: break
            # timing (R-377): how long it stood in hand in the flag stand area before the cap, and how close to the enemy's boost the cap landed
            held, cap_boost = 0, None
            if L["how"] == "captured" and self.hall is not None:
                u = end
                while u > tp and any(c[1] <= u <= self.carry_to(c, [L]) and self.AL[c[0]][u] and self.place_at(c[0], u)[0] == "stand" for c in ser): u -= 1      # in the flag stand area itself: the walk across the greater stand area is not a hold
                held = end - u
                o2, s2 = st.stand_owner(max(L["end"] - 1, 0))
                if o2 == foe: cap_boost = round(BOOST_EVERY - (L["end"] - s2) % BOOST_EVERY)
            stayed = None                                      # he handed it off, stayed with it to the cap, then went back for the next himself
            if L["how"] == "captured" and L["start"] >= 0 and L["form"] == "hand-off to cap" and n0 and n0[0] != L["capper"] and n0[0] in [c[0] for c in ser]:
                x = n0[0]; th = max((c[2] for c in ser if c[0] == x and c[2] is not None), default=None)
                cp = self.P[L["capper"]][end]
                if th is not None and end - th >= HELP_IN_S and self.AL[x][end] and cp and d(self.P[x][end], cp) < FIGHT_LINK and n0[1] - end <= HELP_BACK_S:
                    stayed = {"role": m.roles[x], "id": x, "s": round(end - th), "went_back": round(n0[1])}
            out.append({"team": m.tag[tm], "tm": tm, "start": tp, "end": end, "how": L["how"], "form": L["form"],
                        "runner": m.roles[a], "runner_prof": m.A[a].get("p"), "carriers": [m.roles[c[0]] for c in ser], "ids": [c[0] for c in ser],
                        "set_off": left, "away_s": max(away, 0), "backup_waiting": backup, "back_cap": back_cap, "with_split": split,
                        "dropped_at": drop, "died_carrying": died, "enemy_boost_in": clock, "pregame": L["start"] < 0,
                        "capper": m.roles[L["capper"]] if L["how"] == "captured" else None, "runner_id": a, "pickup": ser[0][1],
                        "route": route["name"] if route else None, "back_route": back_route["name"] if back_route else None, "door": door,
                        "held_s": held, "cap_boost_in": cap_boost, "stayed": stayed,
                        "beat_boost": (L["how"] == "captured" and end - tp < clock) if clock is not None else None})
        self._fr = out
        return out

    # ---- reading step 2: the words of R-371, R-373 and R-375 to R-378, each its own record
    def _mk(self, ids):
        """Backline monks among these players (a smiter is not one)."""
        return sum(1 for a in ids if backline_monk(self.m, a))

    def _flagger(self, b, tm, t, pushed=False):
        """Is this player his team's flagger at second t: "carrying" its flag, or "going back" for it or "at the spawn"
        within PUSHFLAG_AHEAD_S of picking it up. None otherwise. `pushed`: asked by the push on a flagger (R-577), where he is
        going back only for a flag that lies at his own flag spawn."""
        if not self.AL[b][t] or not self.P[b][t]: return None
        if self.carrying(b, t): return "carrying"
        if any(t < p <= t + PUSHFLAG_AHEAD_S for p in self.pick.get(b, ())):
            if self.spawn.get(tm) and d(self.P[b][t], self.spawn[tm]) < 2 * SPAWN_R: return "at the spawn"
            # going back: on his way home for the flag (R-577), for the push on a flagger (`pushed`): the flag he picks up next lies at his own flag spawn. A runner
            # who has just capped and next takes up a flag lying elsewhere (put down, or handed on to him) is not on his way home, and he is no flagger being pushed
            # as he leaves the stand (HC v Team 5:24 to 5:48; Crew v hook 8:46, hook's Dervish two seconds after his cap, next takes a flag up off the ground at 9:30)
            if self.on_leg(b, t, ("run",)):
                if not pushed: return "going back"                 # (the flag lead and the counts of players away for the flag read the leg alone)
                nxt = min(p for p in self.pick[b] if t < p <= t + PUSHFLAG_AHEAD_S)
                u = min(max(int(nxt), 0), self.T)
                if nxt < 2 or (self.spawn.get(tm) and self.P[b][u] and d(self.P[b][u], self.spawn[tm]) < SPAWN_R): return "going back"
        return None

    def flag_pushes(self):
        """Pushing the flagger, its own record apart from a split and a push (R-371). One record each stretch in which
        players of one team are on the other team's flagger while he is on his run: carrying the flag, going back for
        it or at his flag spawn about to pick it up, and not himself on a split or a push.

        When he is on his run (R-573). A carrier whose flag has stood in hand at the flag stand for HOLD_S has arrived: he
        holds it in the fight there (R-377, R-486) and nobody is pushing him (HC v Team 1:30). Until then he is pushed while he is on
        his own (fewer than PUSHFLAG_MATES team mates round him and fewer than half of his main team); and a push that
        began so goes on when his team comes back to him, for as long as the pushing team's main team stands on him on
        his own ground: the main team has moved onto the flagger, and it is the whole team's push (Men v RACK 1:08).

        Who pushes (R-573; a player counts in one fight, R-519: by whom he trades with, then whom he stands with, then
        where he is moving). (1) A player who hits or casts on the flagger and is on him: he stands within an aggro
        bubble of him (FIGHT_CLOSE) for PUSHFLAG_S, or has left his own main team for him (`main_team`), or, from
        range, lands more on him than on the rest of his team; and when nobody is on him so, the player who casts on
        him from range is the push. (2) A player who travels with those players: he goes with the flagger
        inside that bubble (the monk healing them), or he has left his own main team and comes to the flagger with
        them. (3) Not a player who is near because a fight is there: one of the main team who stands off him, or who
        trades with the flagger's helpers (HC v Team 8:18); a monk healing the pushers across from the main fight is
        not with them (as on a split, `linked`). (4) The players of a main team that has moved onto him.

        Each record: when, who pushes (and whether it is their main team), the flagger and what he was
        doing, where, who of his team came to help, and what came of it: he died, he dropped the flag, the flag was
        returned or capped, and how long he waited at his spawn before picking up with an enemy on him (R-377)."""
        if self._fpush is not None: return self._fpush
        st, m, T, S, out = self.st, self.m, self.T, SPLIT_STEP, []
        if self.hall is None: self._fpush = out; return out
        lives = self.flag_lives()
        for tm in st.teams:                                   # tm pushes; the flagger is one of the other team's players
            foe = 3 - tm
            if tm not in st.side or foe not in st.side: continue
            for b in st.players[foe]:
                runs, cur, stood = [], None, 0
                for t in range(0, T + 1, S):
                    state = self._flagger(b, foe, t, pushed=True)
                    on, onto = [], []
                    stood = stood + S if state == "carrying" and self.place_at(b, t)[0] == "stand" else 0
                    if stood >= HOLD_S: state = None                     # arrived: it has stood in hand at the stand for HOLD_S, a held flag in the fight there (R-377, R-486, R-573)
                    if state:
                        mates = sum(1 for x in st.players[foe] if x != b and self.AL[x][t] and d(self.P[x][t], self.P[b][t]) < FIGHT_LINK)
                        sp, pu, _ = self._over(foe, t)
                        rest = sum(1 for x in self.main_team(foe, t) if x != b and self.AL[x][t])      # on his own: with fewer than PUSHFLAG_MATES team mates and fewer than half his main team
                        run = (b not in sp and b not in pu) or self._deep(b, t) == "field"      # out in the field he is on his run, not on a split (a stand that lies on the enemy's half)
                        own = run and mates < PUSHFLAG_MATES and mates * 2 < max(rest, 2)
                        if own:
                            on = [a for a in st.players[tm] if self.AL[a][t] and d(self.P[a][t], self.P[b][t]) < PUSHFLAG_R]
                        elif run and cur is not None and cur["begun"] and t - cur["t1"] <= PUSHFLAG_GAP_S and self._ladder(foe, *self.place_at(b, t)) >= 1:
                            # he was being pushed on his own (someone had landed on him), his team has come back to him and he is still short of the field: the push goes
                            # on while their main team stands on him (R-573 (4)). A main team that walks its fight onto a holder who stands in his team is its own push
                            # record (onto the flag, R-401), not this
                            mt = [a for a in self.main_team(tm, t) if self.AL[a][t]]
                            at = [a for a in mt if d(self.P[a][t], self.P[b][t]) < FIGHT_LINK]
                            if len(at) >= 3 and len(at) * 2 >= len(mt):
                                onto = at; on = [a for a in st.players[tm] if self.AL[a][t] and (a in at or d(self.P[a][t], self.P[b][t]) < PUSHFLAG_R)]
                    if not on: continue
                    if cur is None or t - cur["t1"] > PUSHFLAG_GAP_S:
                        cur = {"t": t, "t1": t, "secs": collections.Counter(), "close": collections.Counter(), "onto": collections.Counter(), "state": state, "states": set(), "begun": False}
                        runs.append(cur)
                    cur["t1"] = t; cur["states"].add(state)
                    if not onto and not cur["begun"]: cur["begun"] = any(y == b and x in on for u in range(max(t - 1, 0), t + S) for x, y in self.acts.get(u, ()))
                    for a in on:
                        cur["secs"][a] += S
                        if d(self.P[a][t], self.P[b][t]) < FIGHT_CLOSE: cur["close"][a] += S
                    for a in onto: cur["onto"][a] += S
                for r in runs:
                    t0, t1 = r["t"], r["t1"]
                    # R-418: he reaches his team with them still on him (the stretch ends only because he is no longer on his own): a hit or
                    # skill that lands as he arrives counts, and the push needs only PUSHFLAG_SHORT_S on his own
                    v = min(t1 + S, T)
                    reached = self.AL[b][v] and bool(self._flagger(b, foe, v, pushed=True)) and any(self.AL[a][v] and d(self.P[a][v], self.P[b][v]) < PUSHFLAG_R for a in r["secs"])
                    acted, other = collections.Counter(), collections.Counter()
                    for u in range(t0 - 1, min(t1 + (PUSHFLAG_LATE_S if reached else 2), T) + 1):
                        for x, y in self.acts.get(u, ()):
                            if y == b and x in r["secs"]: acted[x] += 1
                            elif x in r["secs"] and y != b and y in self.P and m.team(y) == foe: other[x] += 1
                    steps = list(range(t0, t1 + 1, S))
                    in_main = collections.Counter(a for u in steps for a in self.main_team(tm, u) if self.AL[a][u])
                    main = [a for a in st.players[tm] if in_main[a] * 2 >= len(steps)]      # their main team as it stood through the push
                    # who pushes (R-573). (1) he hits or casts on the flagger and is on him: inside an aggro bubble of him for PUSHFLAG_S, or landing more on him than on the rest of his team
                    away = {a for a in st.players[tm] if in_main[a] * 2 < len(steps)}      # has left his own main team
                    close = collections.Counter(r["close"])
                    if reached:                                              # R-418: he reaches his team with them on him; who is on him is read as far as the hit or skill is
                        for u in range(t1 + S, min(t1 + PUSHFLAG_LATE_S, T) + 1, S):
                            for a in r["secs"]:
                                if self.AL[a][u] and self.AL[b][u] and d(self.P[a][u], self.P[b][u]) < FIGHT_CLOSE: close[a] += S
                    core = {a for a in r["secs"] if acted[a] and (close[a] >= PUSHFLAG_S or a in away)}      # on him
                    # ... or from range (a ranger, a caster with a snare): he lands more on the flagger than on the rest of his team; or nobody is nearer on him, and
                    # the player casting on him from range is the push (hold v RACK 12:42, Classic: the Water Ele follows RACK's flagger at cast range)
                    core |= {a for a in r["secs"] if acted[a] and (acted[a] >= other[a] or not core)}
                    ids = set(core)
                    if core:
                        own_flag = lambda a: any(self._flagger(a, tm, u) for u in steps)      # their own flagger going by is on his own run
                        # (2) he goes with the flagger inside that bubble (the monk healing them); (3) one of the main team who trades with the flagger's helpers is in that fight
                        ids |= {a for a in r["secs"] if r["close"][a] >= PUSHFLAG_S and (not other[a] or a in away) and not own_flag(a)}      # (on his run only: where he arrives, the players standing there are his team's fight)
                        # (2) he has left his own main team and comes to the flagger with them
                        for a in away:
                            if a in ids or own_flag(a): continue
                            if sum(S for u in range(t0, min(t1 + S, T) + 1, S) if self.AL[a][u] and self.AL[b][u] and d(self.P[a][u], self.P[b][u]) < FIGHT_LINK) >= PUSHFLAG_SHORT_S: ids.add(a)
                        # (4) their main team has moved onto him: the whole team's push
                        ids |= {a for a in r["onto"] if r["onto"][a] >= PUSHFLAG_S}
                    ids = sorted(ids, key=lambda a: (-acted[a], -r["secs"][a]))
                    helped = sorted({x for x in st.players[foe] if x != b for u in range(t0, t1 + 1, S)
                                     if self.AL[x][u] and self.AL[b][u] and d(self.P[x][u], self.P[b][u]) < 1000}
                                    - {x for x in st.players[foe] if x != b and self.AL[x][t0] and d(self.P[x][t0], self.P[b][t0]) < FIGHT_LINK})
                    died = any(t0 <= td <= t1 + 4 for td in st.death_times.get(b, []))
                    L = next((x for x in lives if x["team"] == foe and x["start"] <= t1 + PUSHFLAG_AHEAD_S and (x["end"] is None or x["end"] >= t0)
                              and any(c[0] == b for c in x["carries"])), None)
                    handed = lambda c: any(c2[0] != b and 0 <= c2[1] - c[2] <= 20 for c2 in L["carries"])      # a team mate has it within 20 s: a hand-off, not a drop (as the story tells it)
                    dropped = any(c[0] == b and c[2] is not None and t0 <= c[2] <= t1 + 4 and not (L["how"] == "captured" and L.get("capper") == b and abs(L["end"] - c[2]) < 1) and not handed(c)
                                  for c in (L["carries"] if L else ()))
                    if not acted or not ids or (t1 - t0 < PUSHFLAG_S and not died and not dropped and not (reached and t1 - t0 >= PUSHFLAG_SHORT_S)): continue      # a short push still counts when he drops the flag or dies under it, or reaches his team with them on him (R-418)
                    delay, pk = None, None
                    if r["state"] != "carrying" and self.spawn.get(foe):
                        pk = next((p for p in self.pick.get(b, ()) if p > t0), None)
                        if pk is not None and pk <= t1 + PUSHFLAG_AHEAD_S:
                            prev = max((x["end"] for x in lives if x["team"] == foe and x["end"] is not None and x["end"] <= pk), default=0)
                            there = next((u for u in range(t0, min(int(pk), T) + 1) if self.AL[b][u] and d(self.P[b][u], self.spawn[foe]) < SPAWN_R), None)
                            pushed = [u for u in range(t0, min(int(pk), T) + 1, S) if self.AL[b][u] and any(self.AL[a][u] and d(self.P[a][u], self.P[b][u]) < PUSHFLAG_R for a in ids)]
                            if there is not None and pushed: delay = max(round(pk - max(there, prev, pushed[0])), 0)
                    at_spawn = bool(self.spawn.get(foe)) and d(self.P[b][t0], self.spawn[foe]) < 2 * SPAWN_R
                    out.append({"t": t0, "t1": t1, "tm": tm, "team": m.tag[tm], "foe": m.tag[foe], "flagger": b, "role": m.roles[b], "doing": r["state"],
                                "carried": "carrying" in r["states"], "ids": ids, "roles": [m.roles[a] for a in ids],
                                "main": bool(main) and sum(1 for a in ids if a in main) * 2 >= len(main) and len(ids) >= 3,
                                "place": f"{m.tag[foe]}'s flag spawn" if at_spawn else self.place_words(*self.place_at(b, t0)), "at_spawn": at_spawn,
                                "acts": sum(acted.values()), "helped": [m.roles[x] for x in helped], "died": died, "dropped": dropped and not died, "reached_team": bool(reached),
                                "flag": (L["how"] or "open") if L else None, "pickup": pk if delay is not None else None, "delay_s": delay,
                                "_by": {a: acted[a] for a in ids}, "_n": len(ids), "_main": main})
        # Two flaggers on one another: the one who lands more on the other is the pusher and the other is the flagger pushed, who
        # is not counted among the players pushing (what he lands back is his answer; landing the same, the one who was on the
        # other first is the pusher). A push left with nobody who landed anything on the flagger is no push.
        for r1 in out:
            for r2 in out:
                b1, b2 = r1["flagger"], r2["flagger"]
                if r1["tm"] == r2["tm"] or b2 not in r1["_by"] or b1 not in r2["_by"]: continue
                if r2["t"] > r1["t1"] + PUSHFLAG_GAP_S or r1["t"] > r2["t1"] + PUSHFLAG_GAP_S: continue
                if (r2["_by"][b1], -r2["t"]) < (r1["_by"][b2], -r1["t"]): r2["_answer"] = r2.get("_answer", ()) + (b1,)
        kept, self._fpush_answers = [], []
        for r in out:
            for a in r.pop("_answer", ()):
                r["ids"] = [x for x in r["ids"] if x != a]; r["_by"].pop(a, None)
            by = r.pop("_by")
            if len(by) < r["_n"]:
                main = r.pop("_main")
                r.update(roles=[m.roles[a] for a in r["ids"]], acts=sum(by.values()),
                         main=bool(main) and sum(1 for a in r["ids"] if a in main) * 2 >= len(main) and len(r["ids"]) >= 3)
            r.pop("_main", None); n = r.pop("_n")
            if not r["acts"] or not r["ids"]: self._fpush_answers.append(r); continue
            kept.append(r)
        out = kept
        self._fpush = sorted(out, key=lambda x: x["t"])
        return self._fpush

    def _flag_route(self, tm, pts):
        """Which drawn flag run a walk followed, on a hall where Denning has drawn more than one a side: the short way
        or the long way (by walked length). Read away from the spawn and the stand, where the runs lie apart: the walk
        stayed within ROUTE_OFF of the run on average and ROUTE_CLEAR closer to it than to the next. None otherwise."""
        hall, side = self.hall, self.st.side.get(tm)
        if hall is None or side is None or not self.spawn.get(tm): return None
        rs = [r for r in hall.routes if r["type"] == "Flag run" and r["side"] == side]
        if len(rs) < 2: return None
        pts = [p for p in pts if p and d(p, self.spawn[tm]) > ROUTE_ENDS and d(p, hall.stand) > ROUTE_ENDS]
        if len(pts) < ROUTE_MIN_S: return None
        sc = sorted((statistics.fmean(min(_seg_dist(p, u, v) for u, v in zip(r["pts"], r["pts"][1:])) for p in pts), r["walked"], r["id"]) for r in rs)
        if sc[0][0] > ROUTE_OFF or sc[1][0] - sc[0][0] < ROUTE_CLEAR: return None
        ws = sorted(r["walked"] for r in rs)
        return {"name": "short way" if sc[0][1] == ws[0] else "long way" if sc[0][1] == ws[-1] else "middle way", "id": sc[0][2], "walked": sc[0][1], "off": round(sc[0][0])}

    def pregame(self):
        """The pre-game flag (R-374): for each team, who picked its flag up before the gates opened and who has it in
        hand at 0:00 (the replay keeps the flag events from before 0:00). {team: {"picked": [(second, player)],
        "holder": player or None, "dropped": second or None}}."""
        m, out = self.m, {tm: {"picked": [], "holder": None, "dropped": None} for tm in self.st.teams}
        for t, typ, a, *_ in m.o.get("flags", []):
            if t >= 0 or a not in self.P: continue
            r = out[m.team(a)]
            if typ == "flag_picked_up": r["picked"].append((t / 10, a)); r["holder"], r["dropped"] = a, None
            elif typ == "flag_dropped" and r["holder"] == a: r["holder"], r["dropped"] = None, t / 10
        return out

    def _lead_values(self):
        """{team: {second: (stand, flag, runner)}} every SPLIT_STEP: each team's flag tally in three parts (R-408).
        stand = 1 while the team holds the stand. flag = how much of a flag run (stand to spawn and back, walked) its
        next flag has behind it, 0 to 1: carried, by how far its carrier still is from the stand; lying on the
        ground, by the nearest living player's walk to it and on to the stand; at the spawn, by the walk of the
        player going back for it (0 while nobody is). runner = up to half a run more while that flag is still out and
        the player who takes the following one is already on his way back to the spawn or waiting there; not where
        that player is the one who takes this same flag up from the ground next (a flag lying by its spawn has no
        carrier, and the player beside it was counted twice: once as its walk, once as the following runner). A team's
        lead is its tally less the enemy's: a cap turns a flag in hand (1) into the stand (1) and takes the stand
        from the enemy, so a backup that answers an enemy cap leaves the lead where it was. None without a labelled
        hall."""
        if self._lead is not None: return self._lead
        st, hall, T, S = self.st, self.hall, self.T, SPLIT_STEP
        out = {tm: {} for tm in st.teams}
        ok = hall is not None and all(self.spawn.get(tm) for tm in st.teams)
        span = {tm: [] for tm in st.teams}                     # (from, to, carrier or None while it lies on the ground, where it lies, who takes the next flag, who takes this one up next while it lies)
        lives = self.flag_lives()
        for i, L in enumerate(lives):
            ser = [c for c in L["carries"] if c[0] in L["serious"]]
            if not ser: continue
            end = L["end"] if L["end"] is not None else T + 1
            nxt = next((y for y in lives[i + 1:] if y["team"] == L["team"] and y["serious"]), None)
            n = next((c[0] for c in nxt["carries"] if c[0] in nxt["serious"]), None) if nxt else None
            for k, c in enumerate(ser):
                e = self.carry_to(c, [L])                       # with no put-down recorded, the flag lies on the ground from where his carry ends
                span[L["team"]].append((c[1], e, c[0], None, n, None))
                after = ser[k + 1][1] if k + 1 < len(ser) else end
                if e < after: span[L["team"]].append((e, after, None, self.P[c[0]][min(max(int(e), 0), T)], n, ser[k + 1][0] if k + 1 < len(ser) else None))
        self._lead_on = span
        w = lambda p, q: hall.walk(p, q) if p and q else None
        home = {tm: w(self.spawn[tm], hall.stand) for tm in st.teams} if ok else {}
        back = {tm: w(hall.stand, self.spawn[tm]) for tm in st.teams} if ok else {}
        if not ok or not all(home.values()) or not all(back.values()):
            for tm in st.teams: out[tm] = {t: None for t in range(0, T + 1, S)}
            self._lead = out; return out
        trip = {tm: back[tm] + home[tm] for tm in st.teams}
        def parts(tm, t, owner, at=None):                       # `at`: the tenth of a second the flags are read at (`lead_value`'s `cap`: second t with its cap landed)
            x = next((x for x in span[tm] if x[0] <= (t if at is None else at) < x[1]), None)
            runner = 0.0
            if x and x[2] is not None and self.AL[x[2]][t]: go = w(self.P[x[2]][t], hall.stand)
            else:
                lies = x[3] if x else None
                if x and x[2] is not None:                     # its carrier is dead with no drop recorded yet: it lies where he fell
                    lies = next((self.P[x[2]][u] for u in range(t, max(int(x[0]) - 1, -1), -1) if self.AL[x[2]][u] and self.P[x[2]][u]), None)
                if lies:
                    ds = [v for v in (w(self.P[a][t], lies) for a in st.players[tm] if self.AL[a][t]) if v is not None]
                    go = (min(ds) + (w(lies, hall.stand) or 0)) if ds else None
                else:                                          # at the spawn: the player going back for it, if anyone is
                    ds = [v for v in (w(self.P[a][t], self.spawn[tm]) for a in st.players[tm] if self._flagger(a, tm, t) in ("going back", "at the spawn")) if v is not None]
                    go = (min(ds) + home[tm]) if ds else trip[tm]
            if x and x[4] is not None and x[4] != x[2] and x[4] != x[5] and self.AL[x[4]][t] and not self.carrying(x[4], t):      # the flag is out and the next runner is already going back (never the player who takes this flag up from the ground next)
                v = w(self.P[x[4]][t], self.spawn[tm])
                if v is not None and v < 0.8 * back[tm]: runner = round(0.5 * (1 - v / back[tm]), 2)
            if go is None: return None
            return (1 if owner == tm else 0, round(min(max(1 - go / trip[tm], 0), 1), 2), runner)
        for t in range(0, T + 1, S):
            owner, _ = st.stand_owner(t)
            for tm in st.teams: out[tm][t] = parts(tm, t, owner)
        self._lead, self._lead_parts = out, parts
        return out

    def lead_value(self, tm, t, cap=False):
        """The team's flag lead at second t: its tally less the enemy's, in flags (R-408). None when it cannot be read.
        `cap`: with the cap of its own second, as `_state` reads the stand. The tally is kept every SPLIT_STEP on the whole second, and a cap is recorded to
        the tenth of a second: one recorded after that reading and before second t is out is in the stand `_state` gives and was not in the lead beside it
        ("flags level" on a position that holds the stand it has just taken: his check on Men v RACK 0:51, 2026-11-30). Where there is such a cap both
        tallies are read at second t itself with the cap landed: the stand its new holder's, the capped flag no longer in hand."""
        v = self._lead_values(); t = min(max(int(t), 0), self.T); u = t // SPLIT_STEP * SPLIT_STEP
        a, b = v[tm][u], v[3 - tm][u]
        if cap and self._lead_parts is not None and any(u < c <= t + 0.999 for c, _h in self.st.caps):
            owner = self.st.stand_owner(t + 0.999)[0]
            a, b = self._lead_parts(tm, t, owner, t + 0.999), self._lead_parts(3 - tm, t, owner, t + 0.999)
        return None if a is None or b is None else round(sum(a) - sum(b), 2)

    @staticmethod
    def _lead_band(v): return 0 if v is None or v < LEAD_HALF else 1 if v < LEAD_ONE else 2 if v < LEAD_ONE_HALF else 3 if v < LEAD_TWO else 4

    def _lead_levels(self):
        """{team: {second: 0 to 4}}: the bands of the lead Denning ruled (R-408). 0 = under LEAD_HALF (level, or
        behind); 1 = about half a flag up; 2 = a flag up (LEAD_ONE); 3 = a flag and a half (LEAD_ONE_HALF); 4 = two
        flags or more (LEAD_TWO)."""
        if self._leadl is None:
            self._leadl = {tm: {t: self._lead_band(self.lead_value(tm, t)) for t in range(0, self.T + 1, SPLIT_STEP)} for tm in self.st.teams}
        return self._leadl

    def flag_lead(self):
        """Flag lead (R-408), one record each stretch of LEAD_S or longer in which a team's lead stays in one band:
        about half a flag up, a flag up, a flag and a half, two flags. Each record: when, the team, the band, the
        lead at the middle of the stretch and the three parts of each team's tally then (stand, flag, runner), who
        has the team's next flag and where, and where the enemy's flag is (at the spawn, in hand, on the ground)."""
        lv, vals, S, out = self._lead_levels(), self._lead_values(), SPLIT_STEP, []
        m = self.m
        for tm in self.st.teams:
            cur = None
            for t in range(0, self.T + 1, S):
                v = lv[tm][t]
                if cur is not None and v == cur["lv"]: cur["t1"] = t; continue
                if cur is not None and cur["lv"] >= 1 and cur["t1"] - cur["t"] >= LEAD_S: out.append(cur)
                cur = {"t": t, "t1": t, "lv": v, "tm": tm}
            if cur is not None and cur["lv"] >= 1 and cur["t1"] - cur["t"] >= LEAD_S: out.append(cur)
        for r in out:
            tm = r["tm"]; t = (r["t"] + r["t1"]) // 2 // S * S
            mine = next((x for x in self._lead_on[tm] if x[0] <= t < x[1]), None)
            theirs = next((x for x in self._lead_on[3 - tm] if x[0] <= t < x[1]), None)
            a = mine[2] if mine and mine[2] is not None else None
            r.update(team=m.tag[tm], foe=m.tag[3 - tm], level=LEAD_WORDS[r["lv"]], lead=self.lead_value(tm, t), own=vals[tm][t], enemy=vals[3 - tm][t],
                     holds=bool(vals[tm][t] and vals[tm][t][0]),
                     backup=m.roles[a] if a is not None else None, backup_at=self.place_words(*self.place_at(a, t)) if a is not None and self.AL[a][t] else None,
                     own_flag="in hand" if a is not None else ("on the ground" if mine else "at the spawn"),
                     enemy_flag="at the spawn" if theirs is None else ("in hand" if theirs[2] is not None else "on the ground"))
        return sorted(out, key=lambda r: r["t"])

    def lead_at(self, tm, t, cap=False):
        """The team's flag lead at second t in words (R-408): None under half a flag, else "half a flag", "a flag",
        "a flag and a half" or "two flags"."""
        if cap and any(min(max(int(t), 0), self.T) // SPLIT_STEP * SPLIT_STEP < c <= int(t) + 0.999 for c, _h in self.st.caps): return LEAD_WORDS[self._lead_band(self.lead_value(tm, t, cap=True))]
        return LEAD_WORDS[self._lead_levels()[tm][min(max(int(t), 0), self.T) // SPLIT_STEP * SPLIT_STEP]]

    def _between(self, a, b, t):
        """Hits between two sets of players (a of team 1, b of team 2) over the 10 s up to second t."""
        if self._hitc is None:
            self._hitc = {u: collections.Counter((x, y) if self.m.team(x) == 1 else (y, x) for x, y in xs) for u, xs in self.hits.items()}
        return sum(c for u in range(max(int(t) - 9, 0), int(t) + 1) if u in self._hitc for (x, y), c in self._hitc[u].items() if x in a and y in b)

    def standoff_at(self, ids, t, slack=0):
        """The stand-off these players stand in at second t (half of them or more), or None."""
        ids = set(ids)
        return next((r for r in self.standoffs() if r["t"] - slack <= t <= r["t1"] + slack and len(ids & (set(r["ids"][1]) | set(r["ids"][2]))) * 2 >= len(ids)), None)

    def standoffs(self):
        """The disengage (R-405), framed on Denning's classic example (R-411: OG v hdm on Isle of the Dead, 1:13 to
        2:14: a real 8 v 8 trading 1.3 to 2.5 hits a player in 10 s falls to 0.2 to 0.6, then to nothing for 42 s, the
        two main teams 1,900 to 3,400 apart, hdm at OG's front door and OG inside its base, hdm's 8 away for the flag).
        One record each stretch of STANDOFF_S or longer in which the two main teams, STANDOFF_MIN or more alive in
        each, stand within STANDOFF_R of each other (their middles; they need not be close enough to be one fight)
        and trade no more than STANDOFF_HITS hits for each of their players in any 10 s. Such a stretch is not a
        fight: the story stops calling it one. Each record: when, the numbers, where each main team stands, the
        hits traded in it and the furthest the two stood apart, whether they had been fighting just before, who of
        each team was away from its main team and whether for the flag, and how it ended."""
        if self._so is not None: return self._so
        S, T, m, st, out, cur = SPLIT_STEP, self.T, self.m, self.st, [], None
        def close(end, t):
            nonlocal cur
            if cur is not None:
                cur["end"] = end; cur["t_end"] = t
                if cur["t1"] - cur["t"] >= STANDOFF_S: out.append(cur)
            cur = None
        for t in range(0, T + 1, S):
            a = frozenset(x for x in self.main_team(1, t) if self.AL[x][t] and self.P[x][t]); b = frozenset(x for x in self.main_team(2, t) if self.AL[x][t] and self.P[x][t])
            if min(len(a), len(b)) < STANDOFF_MIN: close("a main team is no longer there", t); continue
            gap = d(self.centre(a, t), self.centre(b, t))
            if gap > STANDOFF_R: close("they part", t); continue
            h = self._between(a, b, t)
            if h > STANDOFF_HITS * (len(a) + len(b)): close("the fight resumes", t); continue
            if cur is None: cur = {"t": t, "t1": t, "first": (a, b), "seen": {1: set(), 2: set()}, "nums": collections.Counter(), "gap": 0, "places": {1: collections.Counter(), 2: collections.Counter()}, "in": collections.Counter(), "steps": 0}
            cur["t1"] = t; cur["nums"][(len(a), len(b))] += 1; cur["gap"] = max(cur["gap"], gap); cur["seen"][1] |= a; cur["seen"][2] |= b; cur["steps"] += 1
            for x in a | b: cur["in"][x] += 1
            for tm, g in ((1, a), (2, b)):
                z = collections.Counter(self.place_at(x, t) for x in g) if self.hall is not None else None
                if z: cur["places"][tm][max(z, key=lambda k: (z[k], str(k)))] += 1
        close("the match ends", T)
        keep = []
        for r in out:
            t0, t1 = r["t"], r["t1"]; a, b = r["first"]
            hits = sum(c for u in range(t0, t1 + 1) if self._hitc and u in self._hitc for (x, y), c in self._hitc[u].items() if x in r["seen"][1] and y in r["seen"][2])
            n = max(r["nums"], key=r["nums"].get)
            away = {tm: [(m.roles[x], "for the flag" if any(self._flagger(x, tm, u) for u in range(t0, t1 + 1, 6)) else "elsewhere")
                         for x in st.players[tm] if r["in"][x] * 2 < r["steps"] and sum(1 for u in range(t0, t1 + 1, 6) if self.AL[x][u]) * 2 >= len(range(t0, t1 + 1, 6))] for tm in (1, 2)}      # alive, and with his main team for under half of it
            place = {tm: self.place_words(*max(r["places"][tm], key=r["places"][tm].get)) if r["places"][tm] else None for tm in (1, 2)}
            keep.append({"t": t0, "t1": t1, "n": n, "ids": {tm: sorted(r["seen"][tm]) for tm in (1, 2)}, "teams": (m.tag[1], m.tag[2]), "places": place,
                         "kind": "main", "who": {tm: [m.roles[x] for x in sorted(r["seen"][tm])] for tm in (1, 2)},
                         "place": place[1] if place[1] == place[2] else f"{place[2]} and {place[1]}", "hits": hits, "rate": round(hits * 10 / max((t1 - t0 + 1) * sum(n), 1), 2),
                         "apart": round(r["gap"]), "fought": self.contact(a, b, t0 - 30, t0 - 1), "away": away, "end": r["end"],
                         "resume": (r["t_end"],) + tuple(len([x for x in self.main_team(tm, r["t_end"]) if self.AL[x][r["t_end"]]]) for tm in (1, 2)) if r["end"] == "the fight resumes" else None})
        keep += self._split_standoffs()
        self._so = sorted(keep, key=lambda r: r["t"])
        return self._so

    def _split_standoffs(self):
        """A stand-off on a split (R-415): two groups, at least one of them not its team's main team, STANDOFF_SPLIT_MIN
        or more in each, standing STANDOFF_NEAR to STANDOFF_R apart (their middles), each staying within
        STANDOFF_STILL of where it stood when the stand-off began, and neither trading more than STANDOFF_HITS hits a
        player in any 10 s with the other nor hitting NPCs, for STANDOFF_SPLIT_S or longer. A split on its way
        somewhere (a collapse through mid takes no damage either) is not one: it is not standing still. Once begun it
        is followed on its own players, so a group that stands with its main team for a moment is still the group.
        Records as standoffs(). Framed on NwAy v SKT (13:20 and 14:50: two groups of three, 2,200 to 3,000 apart,
        still to within 400 to 800, one hit or none, for 26 to 35 s)."""
        S, T, m, st, out, live = SPLIT_STEP, self.T, self.m, self.st, [], []
        npc = collections.defaultdict(collections.Counter)
        for a, xs in self.npc_hits.items():
            for x in xs: npc[int(x)][a] += 1
        def groups(tm, t):
            ids = [x for x in st.players[tm] if self.AL[x][t] and self.P[x][t]]; gs = []
            for a in ids:
                hit = [g for g in gs if any(d(self.P[a][t], self.P[b][t]) < FIGHT_LINK for b in g)]
                gs = [g for g in gs if g not in hit] + [[a] + [x for g in hit for x in g]]
            main = [x for x in self.main_team(tm, t) if self.AL[x][t]]
            return [(frozenset(g), bool(main) and sum(1 for x in g if x in main) * 2 >= len(main)) for g in gs if len(g) >= STANDOFF_SPLIT_MIN]
        def read(A, B, t):                                      # (the two middles, how far apart, quiet) for these players, the living ones
            A = frozenset(x for x in A if self.AL[x][t] and self.P[x][t]); B = frozenset(x for x in B if self.AL[x][t] and self.P[x][t])
            if min(len(A), len(B)) < STANDOFF_SPLIT_MIN: return None
            ca, cb = self.centre(A, t), self.centre(B, t)
            if any(d(self.P[x][t], ca) > FIGHT_LINK for x in A) or any(d(self.P[x][t], cb) > FIGHT_LINK for x in B): return None      # the group has broken up
            quiet = self._between(A, B, t) + sum(npc[u][x] for u in range(max(t - 9, 0), t + 1) if u in npc for x in A | B) <= STANDOFF_HITS * (len(A) + len(B))
            return A, B, ca, cb, d(ca, cb), quiet
        for t in range(0, T + 1, S):
            for r in list(live):                               # a stand-off already begun: followed on its own players
                v = read(r["first"][0], r["first"][1], t)
                end = "a group breaks up" if v is None else "they fight" if not v[5] else "a group moves off" if d(v[2], r["c0"][0]) > STANDOFF_STILL or d(v[3], r["c0"][1]) > STANDOFF_STILL \
                    else "they close or part" if not (STANDOFF_NEAR <= v[4] <= STANDOFF_R) else None
                if end: r["end"] = end; live.remove(r); out.append(r); continue
                r["t1"] = t; r["nums"][(len(v[0]), len(v[1]))] += 1; r["gap"] = max(r["gap"], v[4])
                for tm, g in ((1, v[0]), (2, v[1])):
                    z = collections.Counter(self.place_at(x, t) for x in g)
                    r["places"][tm][max(z, key=lambda k: (z[k], str(k)))] += 1
            busy = set().union(*(r["first"][0] | r["first"][1] for r in live)) if live else set()
            for A, mainA in groups(1, t):
                for B, mainB in groups(2, t):
                    if (mainA and mainB) or (A | B) & busy: continue      # the two main teams are standoffs() itself
                    v = read(A, B, t)
                    if v is None or not v[5] or not (STANDOFF_NEAR <= v[4] <= STANDOFF_R): continue
                    r = {"t": t, "t1": t, "c0": (v[2], v[3]), "first": (A, B), "seen": {1: set(A), 2: set(B)}, "nums": collections.Counter({(len(A), len(B)): 1}), "gap": v[4],
                         "places": {1: collections.Counter(), 2: collections.Counter()}, "end": None}
                    for tm, g in ((1, A), (2, B)):
                        z = collections.Counter(self.place_at(x, t) for x in g)
                        r["places"][tm][max(z, key=lambda k: (z[k], str(k)))] += 1
                    live.append(r); busy |= A | B
        for r in live: r["end"] = "the match ends"; out.append(r)
        keep = []
        for r in out:
            t0, t1 = r["t"], r["t1"]
            if t1 - t0 < STANDOFF_SPLIT_S: continue
            A, B = r["first"]; n = max(r["nums"], key=r["nums"].get)
            hits = sum(c for u in range(t0, t1 + 1) if self._hitc and u in self._hitc for (x, y), c in self._hitc[u].items() if x in r["seen"][1] and y in r["seen"][2])
            place = {tm: self.place_words(*max(r["places"][tm], key=r["places"][tm].get)) for tm in (1, 2)}
            keep.append({"t": t0, "t1": t1, "n": n, "ids": {tm: sorted(r["seen"][tm]) for tm in (1, 2)}, "teams": (m.tag[1], m.tag[2]), "places": place, "kind": "split",
                         "who": {tm: [m.roles[x] for x in sorted(r["first"][tm - 1])] for tm in (1, 2)},
                         "place": place[1] if place[1] == place[2] else f"{place[2]} and {place[1]}", "hits": hits, "rate": round(hits * 10 / max((t1 - t0 + 1) * sum(n), 1), 2),
                         "apart": round(r["gap"]), "fought": self.contact(A, B, t0 - 30, t0 - 1), "away": {1: [], 2: []}, "end": r["end"], "resume": None})
        return keep

    def monk_counts(self):
        """Monk counts in a fight (R-378: "solo monk", "on two monks"), one record each time the number of backline
        monks a team has in its main team's fight changes and stays changed for MONK_S. Each record: when, the team,
        how many monks now and before (in a fight with MONK_MIN or more of the team in it), of how many on the team, where, the numbers in the fight, and what became of
        each monk who is no longer in it (dead, or where he stands) or who came into it."""
        if self._mc is not None: return self._mc
        st, m, T, S, out = self.st, self.m, self.T, SPLIT_STEP, []
        idx = self._fight_index()
        for tm in st.teams:
            total = self._mk(st.players[tm])
            told, pend = None, None                          # told = (count, monks in it); pend = [count, since, monks, fight]
            for t in range(0, T + 1, S):
                main = [a for a in self.main_team(tm, t) if self.AL[a][t]]
                fs = collections.Counter(id(idx[t][a]) for a in main if a in idx[t])
                f = next((idx[t][a] for a in main if a in idx[t] and id(idx[t][a]) == fs.most_common(1)[0][0]), None) if fs else None
                if f is None or fs.most_common(1)[0][1] * 2 < len(main) or f["n"][tm] < MONK_MIN: pend = None; continue
                mk = frozenset(a for a in f["ids"][tm] if backline_monk(m, a))
                n = len(mk)
                if pend is None or pend[0] != n: pend = [n, t, mk, f]
                if t - pend[1] < MONK_S or (told is not None and told[0] == n): continue
                was = told
                told = (n, pend[2])
                if was is None and n >= total: continue      # the fight opens on all its monks: nothing to tell
                t0 = pend[1]
                gone = sorted((was[1] if was else frozenset(a for a in st.players[tm] if backline_monk(m, a))) - pend[2])
                came = sorted(pend[2] - was[1]) if was else []
                why = [(m.roles[a], "dead" if not self.AL[a][t0] else ("with the flag" if self._flagger(a, tm, t0) else "at " + self.place_words(*self.place_at(a, t0)))) for a in gone]
                out.append({"t": t0, "tm": tm, "team": m.tag[tm], "n": n, "was": was[0] if was else None, "of": total, "place": pend[3]["place"],
                            "fight": (pend[3]["n"][1], pend[3]["n"][2]), "gone": why, "came": [m.roles[a] for a in came]})
        self._mc = sorted(out, key=lambda x: x["t"])
        return self._mc

    def lord_record(self):
        """gvg.report's own Lord damage record for this match (`extras.LordRecord`; R-632). Lord damage is its figure
        everywhere, aggressiveness (R-634) what decides 28:00, the Lord's health its estimate (R-635). Who is on a Lord
        and when stays read from the replay's own hits (`lord_hits`, `on_lord`), as who is in which fight is (R-655)."""
        if self._lr is None: self._lr = self.m.extras().lord_record()
        return self._lr

    def lord_unseen(self):
        """The attacking teams whose Lord damage the observer did not see (integrity.py: the Lord died with no hit on
        him recorded): their Lord damage, their aggressiveness and that Lord's health are blank, not a number."""
        return set(self.m.o.get("integrity", {}).get("lord_damage_unobserved", []))

    def aggr(self, tm, t):
        """Team tm's aggressiveness by second t (R-634), or None where its Lord damage was not seen."""
        return None if tm in self.lord_unseen() else round(self.lord_record().aggressiveness(tm, t))

    def on_lord(self):
        """Who is on the Guild Lord (R-378), one record each stretch in which a team damages the enemy's Guild Lord, a
        stretch ending after LORD_GAP_S without any. Each record: when, the team, whose Lord, the players on him and
        the hits as the replay records them, the damage as gvg.report has it for that stretch (R-632), and how many of
        the Lord's team stood in their pit when it began."""
        out = []
        for tm_l, xs in self.lord_hits.items():
            cur = None
            for t, a, n in sorted(xs):
                if cur is not None and t - cur["t1"] <= LORD_GAP_S: cur["t1"] = t
                else:
                    u = min(max(int(t), 0), self.T)
                    cur = {"t": t, "t1": t, "tm": 3 - tm_l, "team": self.m.tag[3 - tm_l], "foe": self.m.tag[tm_l], "ids": set(), "hits": 0, "dmg": 0,
                           "defenders": sum(1 for b in self.st.players[tm_l] if self.AL[b][u] and self.hall is not None and self.place_at(b, u) == ("pit", self.st.side.get(tm_l)))}
                    out.append(cur)
                cur["ids"].add(a); cur["hits"] += 1
        LR = self.lord_record()
        for r in out: r["ids"] = sorted(r["ids"]); r["roles"] = [self.m.roles[a] for a in r["ids"]]; r["dmg"] = round(LR.damage(3 - r["tm"], r["t"] - 0.5, r["t1"] + 0.5))
        return sorted(out, key=lambda r: r["t"])

    def _end_place(self, a, t, tm):
        """Sent, kept or neither at a second (R-640, R-446): sent is on the enemy's ground within END_BASE_R of their Guild Lord, in their base and not only
        beside him; a player who stops at their footmen or their door has not been sent (R-646: Crew v cope 24:29, his "NO corresponding push")."""
        if not self.AL[a][t]: return "dead"
        k, s = self.place_at(a, t)
        if s is None or k in ("stand", "greater stand", "field"): return "field"
        if s == self.st.side.get(tm): return "kept"
        return "sent" if math.dist(self.P[a][t], self.hall.lord[s]) <= END_BASE_R else "field"

    def _end_way(self, a, t, tm):
        """On his way into their base at a second: alive on the enemy's ground at their door, in their base or their pit, with no turn-off to mid left ahead
        of him (`Hall.past_turnoff`, the committed player of R-562). At their footmen he is not (R-646: Crew v cope 24:29, the three who stopped there)."""
        if not self.AL[a][t]: return False
        k, s = self.place_at(a, t)
        if s is None or s == self.st.side.get(tm) or k in ("stand", "greater stand", "field") or k.endswith("footies"): return False
        return self.hall.past_turnoff(self.P[a][t], s)

    def end_play(self):
        """The end of the match, one record (R-640 to R-646, R-650 to R-654; R-362: the record is the work). `jobs.lord_plays` tells the Lord play from it
        (his marks on its eight draft rows, 2026-11-23, and his word). His description: late in the match each team decides whom it sends to the enemy's base (for the kill, or
        for the most Lord damage) and whom it keeps to defend, and where both do so the two are one play. "28" is the end of the match, not the clock (R-642).
        Read from where the players stand, never from hits on a Lord: at the end of play (the Lord's death, or END_BACK_S before the match is over) every
        player's last place alive, sent, kept or neither (`_end_place`), and `since`, when his last unbroken stay there began (other places for JOIN_S or
        less do not break it; a death does). A player dead at the end counts where he died, and one who died on his way into their base was sent (his mark
        on hold v Dz, Classic: "hold sends 3 but they die before reaching base"; three players who left home at 26:13 to 26:30, stood at Dz's back door and
        died there at 27:26 to 27:46, one of them never within END_BASE_R of the Lord): a player who dies outside END_BASE_R but on his way in (`_end_way`)
        is sent from when that way in began, where it lasted JOIN_S or he had stood within END_BASE_R on it (`reached`), with `died_at`, the place he died. A living player
        who stops short of their base has not been sent, as before (Crew v cope 24:29). A team's send is the middle of its sent players' `since`; the
        arrangement is `set` at the later team's send. `at` is what each team had when the first group went and when it was set (pit NPCs alive, morale
        summed over the eight, players alive, Lord damage so far by the engine's sum of the recorded hits). `kind` tells a play for 28:00 from a push before
        it (R-641) by his three signs read together (R-646: early, one team already in the enemy's base, no push in return), kept apart as `killer_send`,
        `already` and `in_return`: a match run to its end always ends in a play for 28:00; a match ended by a Lord kill holds one only when the team that
        killed him sent its players at PLAY28_FROM or later (25:00, his line, R-653). Where the signs disagree the record keeps them apart; the line decides."""
        if self._ep is not None: return self._ep
        st, m = self.st, self.m
        dead = {tm: next((r[0] / 10 for r in m.o["ev"] if r[1] == "dt" and isinstance(r[2], int) and r[2] < len(m.A) and m.A[r[2]].get("npc") == "guild_lord" and m.A[r[2]].get("team") == tm), None) for tm in st.teams}
        ltm = next((tm for tm in st.teams if dead[tm] is not None), None)
        E = min(int(dead[ltm]) if ltm else self.over, 28 * 60, self.T) - (0 if ltm else END_BACK_S)
        out = {"end": E, "lord_killed": m.tag[ltm] if ltm else None, "teams": [m.tag[tm] for tm in st.teams], "tms": list(st.teams), "map": m.o["meta"].get("map"), "date": self.day, "players": {}}
        if self.hall is None or E < END_LOOK_FROM + 60:
            self._ep = dict(out, short=True); return self._ep
        series = {}
        for tm in st.teams:
            rec = []
            for a in st.players[tm]:
                s = series[a] = [self._end_place(a, t, tm) for t in range(END_LOOK_FROM, E + 1)]
                i, died = len(s) - 1, None
                while i >= 0 and s[i] == "dead": i -= 1
                if i < 0: rec.append({"id": a, "role": m.roles[a], "place": "dead", "since": None, "died": None}); continue
                if i < len(s) - 1: died = END_LOOK_FROM + i + 1
                F, j, first = s[i], i, i
                while j >= 0:
                    if s[j] == F: first = j; j -= 1; continue
                    k = j
                    while k >= 0 and s[k] != F: k -= 1
                    if k < 0 or j - k > JOIN_S or "dead" in s[k + 1:j + 1]: break
                    j = k
                r = {"id": a, "role": m.roles[a], "place": F, "since": END_LOOK_FROM + first, "before": first == 0, "died": died}
                if died is not None and F in ("field", "sent"):
                    r["died_at"] = " ".join(x for x in (lambda k, sd: (m.tag.get(next((t for t, d in st.side.items() if d == sd), None)) + "'s" if sd else None, k))(*self.place_at(a, END_LOOK_FROM + i)) if x)
                if died is not None and F == "field" and self._end_way(a, END_LOOK_FROM + i, tm):      # died on his way into their base: sent, from when the way in began
                    j = first = i; reached = False
                    while j >= 0:
                        if s[j] == "sent" or self._end_way(a, END_LOOK_FROM + j, tm): reached = reached or s[j] == "sent"; first = j; j -= 1; continue
                        k = j
                        while k >= 0 and not (s[k] == "sent" or self._end_way(a, END_LOOK_FROM + k, tm)): k -= 1
                        if k < 0 or j - k > JOIN_S or "dead" in s[k + 1:j + 1]: break
                        j = k
                    if i - first >= JOIN_S or reached:      # a step onto their door in the second he died is no way in (Crew v cope 25:08, the AoB Derv)
                        r.update(place="sent", since=END_LOOK_FROM + first, before=first == 0, on_way=True, reached=reached)
                rec.append(r)
            out["players"][m.tag[tm]] = rec
        # A team's send is read while the play is on, not at its last second (R-654, his answer on ohno v Book 25:04: Book's players stood in ohno's base
        # until some 10 s before their own Lord died and read as in the field). A player away from his place for less than JOIN_S has not left it (R-579):
        # one whose last place is the field, and who left a stay of JOIN_S or more in their base or at home less than JOIN_S before, is counted where he
        # stood, sent or kept, from when that stay began, with `left`, the second he left it. One who left earlier went elsewhere and is in the field
        # (Book v hook 24:19 and 24:54, his "NO corresponding push"; Crew v cope 24:24 and 24:34).
        for rec in out["players"].values():
            for r in rec:
                if r["place"] != "field" or r.get("on_way") or r.get("died") is not None: continue      # a player who died out there stays where he died
                sr = series[r["id"]]; i = len(sr) - 1
                while i >= 0 and sr[i] == "dead": i -= 1
                j = i
                while j >= 0 and sr[j] == "field": j -= 1
                if j < 0 or sr[j] not in ("sent", "kept") or i - j >= JOIN_S: continue
                F, first, k = sr[j], j, j
                while k >= 0:
                    if sr[k] == F: first = k; k -= 1; continue
                    q = k
                    while q >= 0 and sr[q] != F: q -= 1
                    if q < 0 or k - q > JOIN_S or "dead" in sr[q + 1:k + 1]: break
                    k = q
                if j - first + 1 >= JOIN_S: r.update(place=F, since=END_LOOK_FROM + first, before=first == 0, left=END_LOOK_FROM + j + 1)
        sends = {}
        for tg, rec in out["players"].items():
            xs = sorted(r["since"] for r in rec if r["place"] == "sent")
            sends[tg] = {"sent": len(xs), "kept": sum(1 for r in rec if r["place"] == "kept"), "send": statistics.median(xs) if xs else None, "first": xs[0] if xs else None}
        ss = [v["send"] for v in sends.values() if v["send"] is not None]
        out["set"] = max(ss) if ss else None
        out["sends"] = sends
        out["shape"] = "both send" if len(ss) == 2 else "one sends" if ss else "neither sends"
        firsts = [v["first"] for v in sends.values() if v["first"] is not None]
        out["already"] = bool(ss) and min(firsts) <= out["set"] - END_ALREADY_S          # a team stood in the enemy's base well before the arrangement was set
        # A match ended by a Lord kill is read on the send of the team that killed him, not on the later team's: one player of the other team reaching
        # their pit late does not make a push in return (Crew v cope: cope in Crew's base since before 20:00, Crew's Mes/A alone in cope's pit for 9 s at 25:07).
        killer = next((tg for tg in out["teams"] if tg != out["lord_killed"]), None) if out["lord_killed"] else None
        out["killer_send"] = sends[killer]["send"] if killer else None
        out["in_return"] = sends[out["lord_killed"]]["sent"] if killer else None       # how many of the other team were sent in return
        out["kind"] = None if not ss else "play for 28:00" if not killer or (out["killer_send"] is not None and out["killer_send"] >= PLAY28_FROM) else "push before it"
        if ss:                                                                           # what each team had when the first group went and when it was set
            def had(t):
                t = int(t)
                return {"t": t, "pit_npcs": [sum(1 for z, v in st.geo.npcs.items() if v["team"] == tm and v.get("pit") and v["kind"] != "guild_lord" and st.npc_dead.get(z, 1e9) > t) for tm in st.teams],
                        "morale": [sum(st.morale(a, t) for a in st.players[tm]) for tm in st.teams], "alive": [sum(1 for a in st.players[tm] if self.AL[a][t]) for tm in st.teams],
                        "lord_damage_by": [round(self.lord_record().damage(3 - tm, None, t)) for tm in st.teams],      # gvg.report's Lord damage (R-632)
                        "aggressiveness": [self.aggr(tm, t) for tm in st.teams], "next_res": st.next_res(t)}
            out["at"] = {"first": had(min(ss)), "set": had(out["set"])}
        self._ep = out
        return out

    def timing(self):
        """The timing choices the record keeps (R-377, R-400), one record each:
          delayed pickup     the flagger stood at his spawn PICKUP_DELAY_S or longer with an enemy on him before picking up;
          held to the boost  a flag stood in hand at the stand HOLD_S or longer and was capped BOOST_LATE_S or less
                             before the enemy's boost;
          stayed to help     a player handed the flag off, was still with it HELP_IN_S or more later at the cap, and
                             then went back for the next flag himself;
          left before res    a split or a main team push left the enemy's base LEAVE_RES_S or less before the base res
                             that brought the defenders' dead back;
          held back          (the fifth, R-400, R-407) clear, deliberate play: a flag kept in hand around the stand
                             (the stand or the greater stand area) while the enemy holds the stand, HOLD_BACK_S or
                             longer without capping;
          left at the spawn  (the fifth again) a flag not run yet while the enemy holds the stand (R-409): back at
                             the spawn after a cap or a return and picked up LEFT_AT_SPAWN_S or more later than its
                             next runner needed to walk back for it from where he stood (at RUN_SPEED), nobody on him.
        Each record: the second the choice shows, the team, the kind, who, and the seconds that measure it."""
        if self._tim is not None: return self._tim
        st, m, T, out = self.st, self.m, self.T, []
        for p in self.flag_pushes():
            if p["delay_s"] is not None and p["delay_s"] >= PICKUP_DELAY_S:
                out.append({"t": p["pickup"], "tm": 3 - p["tm"], "team": p["foe"], "kind": "delayed pickup", "who": [p["role"]], "s": p["delay_s"], "by": p["roles"], "foe": p["team"]})
        for fr in self.flags_record():
            tag, foe = fr["team"], m.tag[3 - fr["tm"]]
            if fr["how"] == "captured" and fr["held_s"] >= HOLD_S and fr["cap_boost_in"] is not None and fr["cap_boost_in"] <= BOOST_LATE_S:
                out.append({"t": fr["end"], "tm": fr["tm"], "team": tag, "kind": "held to the boost", "who": [fr["capper"]], "s": fr["held_s"], "boost_in": fr["cap_boost_in"], "foe": foe})
            if fr.get("stayed"):
                out.append({"t": fr["end"], "tm": fr["tm"], "team": tag, "kind": "stayed to help", "who": [fr["stayed"]["role"]], "s": fr["stayed"]["s"], "went_back": fr["stayed"]["went_back"], "foe": foe})
        inb = ("pit", "base", "front door", "back door", "front footies", "back footies")
        for x in self.attempts():
            if x.get("solo") == "other" or x["end"] in ("killed", "match ended"): continue
            tm = x["tm"]; foe = 3 - tm
            for B in st.res_marks(min(int(x["t1"]) + LEAVE_RES_S, T), int(x["t_in"])):      # every base res the attempt ran up to: it may go back in afterwards
                last = max((u for a in x["ids"] for u in range(max(B - LEAVE_RES_S, int(x["t_in"])), min(B, int(x["t1"])) + 1) if u % SPLIT_STEP == 0 and self.AL[a][u] and self._deep(a, u) in inb), default=None)
                if last is None or last >= B: continue
                res = [b for b in st.players[foe] if not self.AL[b][max(B - 6, 0)] and any(self.AL[b][u] for u in range(B - 3, min(B + 4, T) + 1))]
                alive = [a for a in x["ids"] if self.AL[a][min(B, T)]]
                if not res or len(alive) * 2 < len(x["ids"]) or any(self._deep(a, min(B + 2, T)) in inb for a in alive): continue
                out.append({"t": last, "tm": tm, "team": x["team"], "kind": "left before res", "who": [y["role"] for y in x["members"] if y["from"] <= last <= y["to"] + SPLIT_STEP], "s": B - last, "coming_back": len(res), "what": x["kind"], "foe": m.tag[foe]})      # who was in it then, not everyone the attempt ever had (Denning, NwAy v SKT 23:50: three, not four)
        if self.hall is not None:                            # held back (R-400, R-407): in hand around the stand while the enemy holds it, HOLD_BACK_S without capping
            for L in self.flag_lives():
                tm = L["team"]; end = min(int(L["end"] if L["end"] is not None else T), T)
                ser = [c for c in L["carries"] if c[0] in L["serious"]]
                if not ser: continue
                s0, who = None, None
                def close(u):
                    if s0 is not None and u - s0 >= HOLD_BACK_S:
                        out.append({"t": s0, "tm": tm, "team": m.tag[tm], "kind": "held back", "who": [m.roles[who]], "s": u - s0, "place": self.place_words(*self.place_at(who, s0)),
                                    "capped": L["how"] == "captured" and abs(L["end"] - u) <= 2, "foe": m.tag[3 - tm]})
                for u in range(max(int(ser[0][1]), 0), end + 1):
                    a = next((c[0] for c in ser if c[1] <= u <= self.carry_to(c, [L])), None)
                    held = a is not None and self.AL[a][u] and self.P[a][u] and st.stand_owner(u)[0] == 3 - tm and self.place_at(a, u)[0] in ("stand", "greater stand")
                    if held and s0 is None: s0, who = u, a
                    elif not held: close(u); s0 = None
                close(end)
        delayed = {round(r["t"]) for r in out if r["kind"] == "delayed pickup"}
        prev_end = {}
        for fr in self.flags_record():                        # left at the spawn (R-400): ready there, and picked up later than the walk back for it needed
            tm, a, p = fr["tm"], fr["runner_id"], fr["pickup"]
            avail = prev_end.get(tm); prev_end[tm] = fr["end"] if fr["how"] in ("captured", "returned") else None
            if avail is None or self.hall is None or p <= avail or round(p) in delayed: continue
            u = min(int(avail), T)
            walk = self.hall.walk(self.P[a][u], self.spawn[tm]) if self.AL[a][u] and self.P[a][u] else None
            idle = round(p - avail - (walk / RUN_SPEED if walk is not None else 0))
            ready = min(int(avail + (walk / RUN_SPEED if walk is not None else 0)), T)
            if walk is not None and idle >= LEFT_AT_SPAWN_S and st.stand_owner(ready)[0] == 3 - tm and st.stand_owner(min(int(p), T))[0] == 3 - tm:      # only while the enemy holds the stand (R-409)
                out.append({"t": avail, "tm": tm, "team": m.tag[tm], "kind": "left at the spawn", "who": [fr["runner"]], "s": idle, "pickup": p, "foe": m.tag[3 - tm]})
        boost = [r["t"] for r in out if r["kind"] == "held to the boost"]      # a hold that ends in a cap just before the boost is told once, as that
        out = [r for r in out if not (r["kind"] == "held back" and r["capped"] and any(abs(r["t"] + r["s"] - b) <= 3 for b in boost))]
        self._tim = sorted(out, key=lambda r: r["t"])
        return self._tim

    # ---- 2.3 departures
    def _departures(self):
        out = []
        for tm in self.st.teams:
            for a in self.st.players[tm]:
                t = 0
                while t <= self.T:
                    if not self.away(a, t, tm): t += 1; continue
                    s = t
                    while t <= self.T and self.away(a, t, tm): t += 1
                    out += self._legs(a, tm, s, t - 1)
        seen, keep = set(), []
        for g in sorted(out, key=lambda x: (x["t"], x["a"])):       # one run, one leave: the earlier leg keeps the pickup
            k = (g["a"], g.get("pickup"))
            if g["purpose"] == "run" and g.get("pickup") is not None:
                if k in seen: continue
                seen.add(k)
            keep.append(g)
        return keep

    def _legs(self, a, tm, s, e):
        """The leaves inside one stretch away from the main group (seconds s to e)."""
        starts = []
        was_dead = s > 0 and self.P[a][s - 1] is not None and not self.AL[a][s - 1]
        if not self.at_home(a, s, tm):
            if e - s + 1 >= LEAVE_MIN_S: starts.append((s, "res shrine" if was_dead else "main"))
            streak, came_dead = 0, False
        else:
            streak, came_dead = 1, was_dead
        for t in range(s + 1, e + 1):
            if self.at_home(a, t, tm):
                streak += 1
                continue
            if streak:
                t0 = t - streak                                      # the stay at home ran from t0 to t - 1
                pk = [x for x in self.pick.get(a, ()) if t0 <= x < t and self.carrying(a, t)]
                if streak >= HOME_WAIT_S or pk:
                    starts.append((int(pk[-1]) if pk else t, "res shrine" if came_dead else "base"))
                streak, came_dead = 0, False
        legs = []
        for i, (t0, origin) in enumerate(starts):
            end = (starts[i + 1][0] - 1) if i + 1 < len(starts) else e
            purpose, fixed = self._purpose(a, tm, t0, origin)
            pk = next((x for x in self.pick.get(a, ()) if t0 - 1 <= x <= t0 + PURPOSE_S), None) if purpose == "run" else None
            legs.append({"a": a, "team": tm, "t": t0, "end": end, "origin": origin, "purpose": purpose, "fixed": fixed, "pickup": pk})
        return legs

    def _purpose(self, a, tm, t0, origin):
        """What a leave became, and when that was fixed."""
        if self.carrying(a, t0): return "run", t0
        home_at, coll, wait, t = None, False, 0, t0
        for t in range(t0 + 1, min(t0 + PURPOSE_S, self.T) + 1):
            if not self.AL[a][t]: return "died", t
            if self.carrying(a, t): return "run", t
            z = self.zone(a, t)
            if z in THEIRS and d(self.P[a][t], self.centre(self.MAIN[tm][t], t)) > SPLIT_FAR: return "split", t   # away from the own main
            foes = self.in_base_of(tm, t)
            wait = wait + 1 if (d(self.P[a][t], self.spawn[tm]) < SPAWN_R and not foes) else 0
            if wait >= HOME_WAIT_S: return "run", t
            if z in HOME and origin == "main":
                home_at = home_at or t; coll = coll or bool(foes)
            if a in self.MAIN[tm][t] and t - t0 >= 3 and t < self.T and a in self.MAIN[tm][t + 1]:
                return (("collapse" if coll else "retreat") if home_at else "return"), t
        if home_at: return ("collapse" if coll else "retreat"), home_at
        if self.AL[a][t] and self.zone(a, t) == "push side":
            c1, c2 = self.centre(self.MAIN[tm][t], t), self.centre(self.MAIN[3 - tm][t], t)
            if d(self.P[a][t], c1) > SPLIT_FAR and d(self.P[a][t], c2) > SPLIT_FAR: return "split", t
        return "other", t

    def groups(self, purpose):
        """Leaves of one purpose by one team within GROUP_LEAVE_S of the first: one group."""
        out = []
        for g in self.legs:
            if g["purpose"] != purpose: continue
            cur = next((x for x in reversed(out) if x["team"] == g["team"] and g["t"] - x["t"] <= GROUP_LEAVE_S), None)
            if cur and g["a"] not in cur["members"]: cur["members"].append(g["a"]); cur["legs"].append(g)
            elif not cur: out.append({"team": g["team"], "t": g["t"], "members": [g["a"]], "legs": [g]})
        return out

    def on_leg(self, a, t, purposes):
        return next((g for g in self.by_player.get(a, ()) if g["t"] <= t <= g["end"] and g["purpose"] in purposes), None)

    def _walk_home(self, L, c, lives):
        """The walk home of the player who takes the flag life L up at his own spawn in the carry c: (the player, the pickup's second, when he set off, where the
        walk itself starts, when he left his team by it, since when he stood at the spawn, his walked distance to the spawn at a second, is he in his own pit or
        base at a second). The one reading of it: the run record asks it of each flag's first pickup (`run_starts`), the flagger by the second of every pickup
        at the spawn (`flagger_seconds`)."""
        tm = L["team"]
        a, tp = c[0], min(max(int(c[1]), 0), self.T)
        dist = lambda u: self.hall.to(self.spawn[tm]).get(self.hall.snap(self.P[a][u]), 1e9) if self.AL[a][u] else None
        u = tp
        while u >= 2 and dist(u - 2) is not None and dist(u - 2) < SPAWN_R: u -= 2
        waited = u
        # he walks back for it: nearer the spawn than 4 s before, reading by reading. A reading at which he was nearer 4 s before is the measure jumping (the walked
        # distance at a ledge or a corner of the base), not the player: it is passed over while the walk holds just before it (RJT v RACK 1:20: RACK's Mes/A walks back
        # from the stand for 30 s, with two such readings at 1:44, and was read as not having set off at all). A pause is no jump: a player who stood, or fell back
        # with his team, before he went has not set off yet
        nearer = lambda v: v >= 4 and dist(v - 4) is not None and dist(v) is not None and dist(v - 4) > dist(v) + 40
        jump = lambda v: v >= 8 and dist(v - 4) is not None and dist(v) is not None and dist(v - 4) + 40 < dist(v) and (nearer(v - 2) or nearer(v - 4))
        # ... and a runner who turns for home, comes back to the fight and then goes has set off when he goes for good, not at his first turn (R-548; hold v RACK
        # 10:52: the Earth Ele turns for home from his cap, is a quarter of the way there at 10:59, back at the stand at 11:04 and gone at 11:05). Most readings
        # passed over as the measure jumping are the player really moving (2026-11-20), so a passed-over reading is asked what he did. He came back when he had
        # left, an aggro bubble or more nearer home than where he turned (FIGHT_CLOSE, the leaving of R-464), and then gave up more than half of that ground,
        # standing nearer the place he first turned from than the nearest he had got to his spawn. A step of a few hundred toward home and back is a player
        # shuffling where he stands and no leaving (HC v Team 11:18, a Classic row: Team's Monk 5, waiting part of the way home, steps 400 nearer and back before
        # he goes; hold v RACK 3:58); a runner a little farther for a reading or two on a long walk home is still on his way (RJT v RACK 1:44)
        def for_good(u):
            while True:
                while nearer(u): u -= 2
                if not jump(u): return u
                u0 = u - 2
                while nearer(u0) or jump(u0): u0 -= 2                 # where the walk would be read from if this reading were passed over
                ds = [x for x in (dist(w) for w in range(max(u0, 0), u + 1)) if x is not None]
                peak = max(x for x in (dist(w) for w in range(u - 4, u + 1)) if x is not None)
                if dist(u0) is not None and dist(u0) - min(ds) >= FIGHT_CLOSE and peak - min(ds) > 0.5 * (dist(u0) - min(ds)): return u
                u -= 2
        u = for_good(u)
        # ... and a runner who stopped short of his spawn on his way home, alone, was still on his way: the walk before the stop is the same going back (his
        # amended Classic row, Men v RACK 0:51, 2026-11-30: RACK's Mes/A turns for home at 0:32 as Men's flag goes in, is met by Men's Ranger 2,000 from his
        # spawn at 0:42, fights him there for 8 s and takes the flag up at 0:57; read from the last leg alone he had walked under 1,500 and had not waited,
        # so he had "neither set off nor waited", and the run was told from its pickup as a single run sent after RACK's own cap, a double run by his word
        # and by the flag's own record). Asked only of a runner whom the last leg leaves with neither: a walk that is a set-off by itself is told as it
        # was (read through every stop, twelve of his Classic flag rows start elsewhere: tried and taken out, 2026-12-01). The stop is passed over while
        # he stands apart from his team's main group (a player who stood with his team, or fell back with it, before he went has not set off yet: that
        # reading stays) and gives up less than an aggro bubble of the ground he had made (FIGHT_CLOSE, the leaving of R-464 as above); the walk that
        # brought him there is then read as every walk is (`for_good`). That walk has to be a leaving of the field: he turned for home from outside his
        # own base and pit. A player at home with his team who moves about in his own pit before the new flag is there has gone back for nothing (Men v
        # hold 10:12, a Classic row: hold's Earth Ele, in his pit while Men fights there, walks across it to the spawn at 9:44, steps away and takes
        # the flag at 10:02; read through his stop that was a runner sent at 9:44, and Men's run of 10:12 the answer to it)
        home = lambda v: self.place_at(a, v)[1] == self.st.side.get(tm) and self.place_at(a, v)[0] in ("pit", "base")
        stop = lambda v, u0: v >= 4 and dist(v) is not None and dist(u0) is not None and a not in self.st.main_group(tm, v) and dist(v) < dist(u0) + FIGHT_CLOSE
        short = lambda v: c[1] >= 2 and tp - waited < 10 and dist(v) is not None and dist(v) - SPAWN_R <= 1500      # neither a set-off nor a wait, as both are read below
        while short(u) and stop(u, u):
            v = u - 2
            while stop(v, u) and not nearer(v): v -= 2
            if not (stop(v, u) and nearer(v)): break
            w = for_good(v)
            if home(w): break
            u = w
        # ... and no earlier than he let go of the flag before: a runner who caps and goes straight back has not set off while he still carried it (hold v RACK
        # 10:49, 2026-11-19: the Earth Ele was read turning for home 2 s before his own cap at 10:51, which made one player's two single runs, R-485, look like a
        # second player gone back before the cap)
        let_go = [e_ for s_, e_ in self.carry.get(a, ()) if s_ < tp - 1 and e_ <= tp]
        # ... nor before a capture of his own that the observer recorded on no carry (he had put the flag down and took it up again unseen: the flag's life
        # closes that carry at the capture, `flag_lives`, and `self.carry` does not hold it). hold v RACK 2:16 (2026-11-28): the Earth Ele puts his first
        # flag down at 0:33 and caps it at 2:16; his walk to the stand to cap was read as setting off for the next flag at 2:11, 5 s before his own cap,
        # so that his two single runs (R-472: "a runner who caps and goes back himself is a single run") stood as a runner gone before the cap
        let_go += [c2[2] for L2 in lives if L2["team"] == tm and L2 is not L for c2 in L2["carries"] if c2[0] == a and c2[2] is not None and c2[1] < tp - 1 and c2[2] <= tp]
        if let_go and u < max(let_go): u = min(tp, int(-(-max(let_go) // 1)))
        # ... and he has set off when he leaves his team for home, not when he first shifts homeward among them (R-1199, 2026-12-14: HC v Team 10:24, Team's
        # Warrior drifts homeward among three team mates from 10:23, a second before Monk 5's cap, and leaves them at 10:41: "That is a single run"; Book v
        # Crew 12:18, Crew's Hammer fights at the greater stand until 12:36; ohno v Fun 2:41, ohno's Dervish falls back with his group to his front door,
        # stands there until 3:19 and leaves alone: "Single run", each told a double run while the walk was read from his first shift). The walk read
        # above stays as it is (every ruling in it: R-548, R-960); on it he has not left while a team mate within an aggro bubble (FIGHT_CLOSE, the
        # joining and leaving of R-464) is still within it 4 s on and they stand together or make ground home together (a team mate he walks past is not with him), or an enemy is and he makes no ground home (he fights; an
        # enemy chasing a runner who walks does not hold him: Dz v Team 6:08, his Classic row, the 8 Monk turns for home at the cap with Team's player
        # on him the whole way and is a second runner from 6:08). And only while he stands within a bubble's ground of where he was last so held: a
        # team that falls back to him afterwards, or a team mate at home, does not undo a leaving (R-960; Dz v Team 6:18 to 6:30, his team back at
        # its front door around him). The set-off is the last second he was so held; the walk's own start is kept beside it (`walk_from`)
        walk_from = u
        if c[1] >= 2 and dist(u) is not None:
            seen = lambda b, v: self.AL[b][v] and self.P[b][v]
            by = lambda b, v: seen(b, v) and d(self.P[a][v], self.P[b][v]) <= FIGHT_CLOSE
            mates = [b for b in self.m.roles if b != a and self.m.team(b) == tm]
            dist_of = lambda b, v: self.hall.to(self.spawn[tm]).get(self.hall.snap(self.P[b][v]), 1e9)
            foes = [b for b in self.m.roles if self.m.team(b) != tm]
            ref = dist(u)
            for v in range(u + 2, tp + 1, 2):
                w = min(v + 4, tp)
                if dist(v) is None or dist(w) is None: continue
                going = dist(v) > dist(w) + 40                   # he makes ground home over these seconds (`nearer`'s measure)
                with_him = lambda b: not going or dist_of(b, v) > dist_of(b, w) + 40      # ... and so does the team mate: they fall back together. A team mate he walks past, who stays where he is, is not with him
                held = any(by(b, v) and by(b, w) and with_him(b) for b in mates) or (not going and any(by(b, v) for b in foes) and any(by(b, w) for b in foes))
                if held and dist(v) > ref - FIGHT_CLOSE: u, ref = v, dist(v)
        # ... asked where R-1199 asks it, and nowhere else (the first build read it on every run: nine Classic rows of his failed, checks 49450935199
        # and 49451942521, each on a run that is no second runner's or on a double told a few seconds later that then passed the other team's
        # runner): of a player other than the capper of his team's flag before, whose walk starts by that cap and who by the act had not left his
        # team by it. He is then no second runner (R-472, R-854: gone back by the cap) and his set-off is his leaving. Every other run keeps the
        # walk's start, as told until now (R-1191: the rows already told are left untouched); the leaving is stored beside it (`left_team`)
        left = u
        u = walk_from
        before = [L2["end"] for L2 in lives if L2["team"] == tm and L2["how"] == "captured" and L2["end"] <= tp and L2.get("capper") != a]
        if before and walk_from <= max(before) + SPLIT_STEP < left: u = left
        return a, tp, u, walk_from, left, waited, dist, home

    # ---- 2.4 to 2.7, rebuilt on the records (R-351, R-362: the record is the work; Denning's golden game 1 note: when people go to run, not only when they pick up)
    def run_starts(self):
        """When each fresh flag's runner set off for his spawn, and since when he waited there. One record a fresh
        pickup at the spawn: the runner, his team, the pickup, when he set off (walked more than 1,500 to get there; None
        if he was already near it) and since when he waited there (10 s or more; else None). The story's "leaves ... to
        go back for the flag" and "waits back at the flag spawn" lines print from this record."""
        if getattr(self, "_rs", None) is not None: return self._rs
        out, pr, hd = [], set(), set()
        lives = self.flag_lives()
        for L in lives:
            tm = L["team"]                                  # the life's first pickup at the spawn, serious or a short carry handed on (golden game 1, 6:51: hook's Monk 4 to the 8 Monk)
            at_sp = [c for c in L["carries"] if d(self.P[c[0]][min(max(int(c[1]), 0), self.T)], self.spawn[tm]) < SPAWN_R or c[1] < 2]      # a flag picked up before the gates counts (golden hold v Apes: the WoC holds it from the start)
            c = next((c for c in at_sp if c[0] in L["serious"]), at_sp[0] if at_sp else None)          # the first serious carrier to pick it up there; a brief pickup (R-339) only if nobody serious did
            if not c or not L["serious"]: continue
            a, tp, u, walk_from, left, waited, dist, home = self._walk_home(L, c, lives)
            runner = L["capper"] if L.get("capper") in L["serious"] else L["serious"][-1]     # who ran it in: the capper, else the last serious carrier (a brief pickup handed on is not a runner: golden hdm v One 17:24)
            # when the flag is under way: it first stands off its own base and pit in the carry that takes it in, counting the carries before that one from which it was
            # handed on (put down and taken up by a team mate within HANDOFF_GAP_S). Read from the flag, not from who capped it: a flag carried out at once and handed on
            # before its cap was under way from the start (his marks, RJT v RACK 2:23 and 10:10); a flag that lay on the ground and was taken up later is under way from
            # then, with that player (Denning's golden game 1: "hook's 8 Monk leaves the base at 7:05"; TFS v 옷옷옷옷 1:20 and 11:01)
            pre = c[1] < 2                                   # before the gates nobody set off or waited
            # ... and a flag held before the gates that nobody carried in the match until it had lain longer than FLAG_LEFT_S (R-586): the opening
            # brought no flag up, and the player who takes it is sent for it (R-581; 옷옷옷옷 v cope 4:55: the 8 Monk takes up the flag left since before the gates
            # opened and caps at 5:08)
            left_spawn = L["start"] < 0 and min((c2[1] for c2 in L["carries"] if c2[2] is None or c2[2] > 0), default=0) > FLAG_LEFT_S
            set_off = u if not pre and dist(u) is not None and dist(u) - SPAWN_R > 1500 else None
            # a player who has not been out of his own base since the gates opened did not turn for home: he waited back for the flag (his words on Men v RACK 0:51,
            # 2026-11-20: "Warrior was waiting back, he didn't go back at 0:04"; the Hammer A walks from the gate to his spawn at 0:04 and waits there from 0:12).
            # `waited_back` says so wherever his run is told; the run record itself is left as it was (the plays read from it are his Classic rows: Men v RACK 0:51)
            # the pace of his walk home, over its second half (from his leaving to his spawn; stops on the way are in the first half more often than the
            # second), and the ground he had drifted homeward among his team before he left it: stored beside the set-off, read by the record of
            # decisions for R-1078 (the capper's walk home) and by nothing that tells a play
            mid = set_off + (waited - set_off) // 4 * 2 if set_off is not None else None
            walk_pace = round((dist(mid) - dist(waited)) / (waited - mid), 1) if mid is not None and waited > mid and dist(mid) is not None and dist(waited) is not None and dist(mid) < 1e8 and dist(mid) > dist(waited) else None
            drift = round(dist(walk_from) - dist(u)) if set_off is not None and walk_from != u and dist(walk_from) is not None and dist(u) is not None and dist(walk_from) < 1e8 else 0 if set_off is not None else None
            waited_back = set_off is not None and tp - waited >= 10 and all(self.AL[a][v] and self.P[a][v] and home(v) for v in range(0, set_off + 1, 2))      # he waited there: a player sent back for a flag nobody brought turned for home (Men v hold 0:15, a Classic row)
            part = self._part_carries(L)                     # R-535: a defender's part-run is on its way nowhere
            pr |= part
            held = self._held_carries(L)                     # R-576: a flag held at home inside his team is no run either
            hd |= held; part = part | held
            own, out_t, out_by = self.st.side.get(tm), None, None
            ser = [c2 for c2 in L["carries"] if c2[0] in L["serious"]]
            i0 = len(ser) - 1
            while i0 > 0 and ser[i0 - 1][2] is not None and (self.handed_on(ser[i0 - 1], ser[i0]) or ser[i0 - 1][2] < 0): i0 -= 1      # (what was put down before the gates opened was not put down in the match)
            if L["start"] < 0:                               # a first flag is read from where it was first left lying longer than FLAG_LEFT_S (R-586), though it was put down again later for less (cope v Team: left 0:11 to 2:58, capped 3:16)
                i0 = next((k for k in range(1, len(ser)) if ser[k - 1][2] is not None and ser[k - 1][2] >= 0 and ser[k][1] - ser[k - 1][2] > FLAG_LEFT_S), i0)
            for c2 in ser[max(i0, 0):]:
                for v in range(max(int(c2[1]), 0), min(int(self.carry_to(c2, [L])), self.T) + 1, 2):
                    if not (self.AL[c2[0]][v] and self.P[c2[0]][v]): continue
                    k_, s_ = self.place_at(c2[0], v)
                    if not (s_ == own and k_ in ("pit", "base")) and (c2[0], v - v % SPLIT_STEP) not in part: out_t, out_by = v, c2[0]; break           # out of its base and pit: on its way out by a door
                if out_t is not None: break
            # when he goes to run (R-461): setting off from inside the greater stand area, it is when he leaves that area, or the flag stand area itself, by the hall; anywhere else, when he sets off
            moment, rule = set_off, "sets off"
            if set_off is not None and self.place_at(a, set_off)[0] in ("stand", "greater stand"):
                name = self.hall.name
                inside = ("stand", "greater stand") if name in FLAG_MOMENT_GREATER else ("stand",) if name in FLAG_MOMENT_STAND else None
                if inside is None: rule = "sets off (hall not ruled)"
                elif self.place_at(a, set_off)[0] in inside:
                    moment = next((v for v in range(set_off, tp + 1, 2) if self.place_at(a, v)[0] not in inside), tp)
                    rule = "leaves the greater stand area" if len(inside) == 2 else "leaves the stand area"
            # R-706: a flag that lay on the ground and was taken up again is a run from when its taker set off for it, going for good (R-548), not from the
            # take-up (옷옷옷옷 v RACK 6:15, told at 6:27 at the take-up: "Yes"). Walked back from the take-up while he drew nearer the flag, reading by reading
            # (`nearer`, as for a runner going back to his spawn); a taker who stood by it (walked under SENT_MIN) set off at the take-up.
            sent_off = None
            # ... by a player sent for it (R-581): a team mate who comes for a flag another put down; a carrier who takes up his own flag again is no one sent
            # for it, and his run is told from the take-up as before (hold v RACK 16:43, Classic: the Air Ele 2 puts his flag down at 16:24 and takes it up at 16:43)
            if ser and i0 > 0 and ser[i0 - 1][2] is not None and ser[i0 - 1][2] >= 0 and ser[i0][0] != ser[i0 - 1][0]:
                ta, tc = ser[i0][0], min(max(int(ser[i0][1]), 0), self.T)
                lay = self.P[ser[i0 - 1][0]][min(max(int(ser[i0 - 1][2]), 0), self.T)]
                if lay:
                    fld = self.hall.to(lay)
                    dl = lambda v: fld.get(self.hall.snap(self.P[ta][v]), None) if v >= 0 and self.AL[ta][v] and self.P[ta][v] else None
                    near2 = lambda v: v >= 4 and dl(v - 4) is not None and dl(v) is not None and dl(v - 4) > dl(v) + 40
                    # setting off for it is leaving his team to go and get it: a taker still in his main group was moving with his team, not going for the
                    # flag (his Classic rows hold v Men 5:15, Men v NwAy 8:19, hold v RACK 16:43 and 24:45, 옷옷옷옷 v hdm 7:29 were read wrong without it)
                    apart = lambda v: v >= 0 and ta not in self.st.main_group(tm, v)
                    v = tc - tc % 2
                    while v > int(ser[i0 - 1][2]) and near2(v) and apart(v - 2): v -= 2
                    v = max(v, int(ser[i0 - 1][2]))
                    if dl(v) is not None and dl(v) >= SENT_MIN: sent_off = v
            out.append({"a": a, "runner": runner, "how": L["how"], "sent_off": sent_off, "serious": list(L["serious"]), "carries": [tuple(c2[:3]) for c2 in L["carries"]], "tm": tm, "pickup": tp, "set_off": set_off, "moment": moment, "moment_rule": rule, "waited_back": waited_back, "left_spawn": left_spawn,
                        "waited": waited if not pre and tp - waited >= 10 else None, "under_way": out_t, "out_by": out_by, "walk_from": walk_from if not pre else None, "left_team": left if not pre and dist(left) is not None and dist(left) - SPAWN_R > 1500 else None, "walk_pace": walk_pace, "drift_ground": drift,
                        "chain": min(max(int(ser[i0][1]), 0), self.T) if ser and i0 > 0 and ser[i0 - 1][2] is not None else None, "first_end": ser[i0 - 1][2] if ser and i0 > 0 else None,      # the flag lay on the ground and was taken up again: when, and until when it had been carried before
                        "first_ids": [c2[0] for c2 in ser[:max(i0, 0)]], "chain_ids": [c2[0] for c2 in ser[max(i0, 0):]]})
        self._rs, self._pr, self._hd = out, pr, hd
        self._wbk = None
        self._nums = None      # numbers read while the part-runs were still being found did not know them (`_running`): they are read again
        return out

    def flagger_seconds(self):
        """Who each team's flagger is, by the second (round 12, job M1; batch read 28 section 4, "Moment 1"), from the records the engine has (`flag_lives`,
        `_walk_home`) and no other test: {team: {second: {player: (what he is doing, the second he picks up or picked up)}}}. A second with nobody is not in it.
          "carrying"       from a pickup to its put-down or capture (`carry_to`), whoever has the flag in hand, however short the carry;
          "going back"     a player on his way home for a fresh flag at his own spawn, from the second he set off as the run record reads it
                           (`_walk_home`), the whole walk, however short;
          "at the spawn"   the same player from when he stands at the spawn to wait (`waited`), or from the gates where he has waited back in
                           his own base since then (`waited_back`), until he picks the flag up.
        So a player is no flagger for where he stands: a monk who defends his pit beside the flag spawn and takes no flag is none. Before he has the flag a
        player is the flagger only on his way home for a flag at his own spawn (R-1148; waiting there, R-1156): not a player waiting to be handed it, nor one
        sent for a flag on the ground, who is one from his pickup. Every pickup at the spawn is read, not only the first of each flag (NwAy v Men 11:40: the Hammer
        has the flag for 5 s at the spawn at 12:09, and Monk 3, gone back for it since 11:40, takes the same flag up there at 12:15 and caps it). A player who
        went home for a flag and never took it has no pickup, and is not seen here.
        A stored fact; the numbers read it for who is a runner (`_running`)."""
        if getattr(self, "_fls", None) is not None: return self._fls
        out = {tm: collections.defaultdict(dict) for tm in self.st.teams}
        last = min(int(self.over), self.T)
        for L in self.flag_lives():
            for c in L["carries"]:
                for u in range(max(math.ceil(c[1]), 0), min(int(self.carry_to(c, [L])), last) + 1): out[L["team"]][u][c[0]] = ("carrying", c[1])
        lives, back0 = self.flag_lives(), {(r["a"], r["pickup"]) for r in self.run_starts() if r["waited_back"]}
        for L in lives:
            tm, sp = L["team"], self.spawn[L["team"]]
            for c in L["carries"]:
                u0 = min(max(int(c[1]), 0), self.T)
                if c[1] < 2 or c[1] > last or not self.P[c[0]][u0] or d(self.P[c[0]][u0], sp) >= SPAWN_R: continue      # in hand from before the gates, or taken up out on the map
                a, tp, t0, _, _, waited, _, _ = self._walk_home(L, c, lives)
                wait = waited if tp - waited >= 10 else None      # he stood there to wait (the run record's 10 s)
                if wait is not None: t0 = min(t0, wait)         # ... and is there for it from then, though his walk is read from later (a second runner who stands at the spawn among his team, meow v One 6:49)
                if (a, tp) in back0: t0 = wait = 0              # he has not been out of his own base since the gates: he waited back for it (the run record's `waited_back`)
                for u in range(int(t0), min(math.ceil(c[1]) - 1, last) + 1):
                    out[tm][u].setdefault(a, ("at the spawn" if wait is not None and u >= wait else "going back", c[1]))
        self._fls = {tm: dict(v) for tm, v in out.items()}
        return self._fls

    def _no_run(self, a, p):
        """Why the pickup of player a at second p was no run, or None where it was one: "brief pickup" (R-339), "part-run" (R-535) or "held at home" (R-576)."""
        if getattr(self, "_brief", None) is None: self._brief = {(c[0], c[1]) for L in self.flag_lives() for c in L["carries"] if c[0] not in L["serious"]}
        if (a, p) in self._brief: return "brief pickup"
        if any(self.part_run_at(a, v) for v in (p, p + 1)): return "part-run"
        return "held at home" if any(self.held_at(a, v) for v in (p, p + 1)) else None

    def flagger_stretches(self):
        """`flagger_seconds` as kept on the match: for each team, stretches of one player doing one thing, [{"team", "who", "doing", "t0", "t1", "pickup"}], both
        seconds counted. A pickup that was no run says which, on the way to it too: "brief pickup" (R-339), "part-run" (R-535) or "held at home" (R-576). The
        stretches themselves are read by nothing (R-496)."""
        rows = []
        for tm, F in self.flagger_seconds().items():
            cur = {}
            for u in sorted(F):
                for a, (doing, p) in F[u].items():
                    x = cur.get(a)
                    if x is not None and x["t1"] == u - 1 and (x["doing"], x["pickup"]) == (doing, round(p, 1)): x["t1"] = u; continue
                    cur[a] = x = {"team": self.m.tag[tm], "who": self.m.roles[a], "doing": doing, "t0": u, "t1": u, "pickup": round(p, 1)}; rows.append(x)
                    no = self._no_run(a, p)
                    if no: x["no_run"] = no
        return sorted(rows, key=lambda x: (x["t0"], x["team"], x["who"]))

    def handed_on(self, c1, c2):
        """Is the carry c2 the same run as c1 going on in other hands (the one reading of it, asked by `run_starts` and `_held_carries`): the flag put down
        and taken up by a team mate within HANDOFF_GAP_S; or, however long that takes, never left (R-580: "The Derv taking up the Ranger's flag is not a new
        run at all, only the same flag"; Men v Crew 12:26, the AoB Derv beside the Ranger who puts it down at 12:20 takes it up 6 s later). A flag has not been
        left while the team mate who takes it stands by it, an aggro bubble from it or less (FIGHT_CLOSE), from the second it was put down to the second he has
        it. Any other flag taken up again is a run from where it is taken up, as before: the team mate who comes to it, from however near and however straight
        (Men v NwAy 8:19, Classic: NwAy's Hammer walks 31 s to the flag the AoB Derv left at his front door, "NwAy single run (Hammer)"), and the carrier who
        takes his own flag up again (Men v hold 6:18 and hold v RACK 16:43, Classic: put down for 14 and 19 s). Tried and taken out on 2026-11-22, each for
        those Classic rows: a player coming straight for it as the same run; the carrier himself; a taker never away from it for JOIN_S. Read from the flag
        and the taker, not from a count of the seconds it lay."""
        if c1[2] is None or c1[2] < 0: return False
        if c2[1] - c1[2] <= HANDOFF_GAP_S: return True
        a, b, te, tp = c1[0], c2[0], min(max(int(c1[2]), 0), self.T), min(max(int(c2[1]), 0), self.T)
        if a == b or not self.P[a][te]: return False
        at = self.P[a][te]                                      # where it lies: where its carrier stood when he put it down
        return all(self.AL[b][u] and self.P[b][u] and d(self.P[b][u], at) < FIGHT_CLOSE for u in range(te, tp + 1))

    def carry_end(self, L, j):
        """When carry j of the flag life L ended, and how that is known: (second, words for the row).
          {}               the record has his put-down or capture;
          end_read         it has none, and the replay shows one (`Match._carries`: the flag object lying where he stood, or his team's capture), his last
                           in this carry where he took the flag up again;
          end_not_known    neither: the latest second he can still have had it and what bounds it, the first of his death, the flag's next pickup in the
                           same life (a team has one flag, R-339), the end of the flag's life and, where none of them ends it, the end of the match. That
                           second is a limit, not a put-down (R-460).
        The one reading of a carry's end: every reading of a flag that runs a carry to its end asks it, here, or through `carry_to`."""
        a, p0, p1 = L["carries"][j][:3]
        if p1 is not None: return p1, {}
        by = [(td, "his death") for td in self.st.death_times.get(a, ()) if td >= p0][:1]
        if j + 1 < len(L["carries"]):
            b, p = L["carries"][j + 1][:2]
            by.append((p, "the flag's next pickup, by " + ("himself" if b == a else self.m.roles[b])))
        if L["end"] is not None: by.append((L["end"], f"the end of the flag's life ({L['how']})"))
        t, what = min(by, key=lambda x: x[0]) if by else (self.over if p0 <= self.over else self.T, "the end of the match")      # a flag taken up after the match was over: the end of the recording
        c = max((c for c in self.m.carries if c["a"] == a and p0 - .05 <= c["s"] / 10 < t), key=lambda c: c["s"], default=None)
        if c is not None and c["how"] in ("unseen put-down", "unseen capture") and c["e"] / 10 <= t:
            return c["e"] / 10, {"end_read": "no put-down recorded: " + ("the flag object lies where he stood" if c["how"] == "unseen put-down" else "his team's capture, he at the stand")}
        return t, {"end_not_known": f"no put-down recorded: over at the latest by {what}"}

    def carry_to(self, c, lives=None):
        """The second the carry c (player, pickup, put-down or None) ended: its put-down or capture, else `carry_end` in the flag life that holds it,
        one of `lives` (all of the match's, `flag_lives`, where none is given)."""
        if c[2] is not None: return c[2]
        k = tuple(c[:3])
        if k not in self._cto: self._cto[k] = next(self.carry_end(L, j)[0] for L in (lives or self.flag_lives()) for j, x in enumerate(L["carries"]) if tuple(x[:3]) == k)
        return self._cto[k]

    def _held_carries(self, L):
        """The seconds of this flag's carries in which it is held at home (R-576: "definitely not a flag run; he just holds the flag for a bit whilst he
        and his team wait in base and never attempts to run the flag", cope v hold 14:09; Men v hold 7:46 and 8:12, hold's Air Ele 3, his team round him at
        his front door with Men's eight in his base: "should also be no flag run"; Men v Crew 18:21). A carry at a time:
          the flag does not leave its own ground (base, pit, doors, footmen) in this carry, nor in the hands of a team mate who takes it on within
            HANDOFF_GAP_S;
          and on more than half of its seconds his team is held at home with him: every living player of it but one at most stands on that ground, he
            stands with three or more of them (`with_rest`), and the enemy's main team (MAIN_BIG or more) is in his base. A team with players out on
            the map has a player away from them for its flag: a run, though he gets nowhere (HC v cope 2:53, Classic: cope's Hammer A goes back for it
            from the fight and is stopped at his door, "cope single run"). A team at home that nobody holds there brings its flag up as it goes
            (R-505, `brought_up`), and it is a run once it is capped or taken up the field (Men v Crew 5:05, Classic: the Ranger to his footmen, the
            AoB Derv on from there).
        It is a flag in hand (R-553): nobody is sent, so there is no run, no runner and nothing on its way. With fewer of his team round him it is a
        part-run (R-535) or a run; a carrier who takes it off his own ground is running it (Men v Crew 19:31, Classic; 옷옷옷옷 v cope 2:01, "an
        unsuccessful flag run"). The flag in hand before the gates is the opening's."""
        tm, S, T, out = L["team"], SPLIT_STEP, self.T, set()
        if self.hall is None: return out
        own = self.st.side.get(tm)
        home = lambda a, u: (lambda k_, s_: s_ == own and k_ in HOME_GROUND)(*self.place_at(a, u))
        cs = sorted((c for c in ((c[0], c[1], self.carry_to(c, [L])) for c in L["carries"]) if c[2] >= 0), key=lambda c: c[1])
        secs = [[u for u in range(max(int(c[1]), 0) // S * S, min(int(c[2]), T) + 1, S) if self.AL[c[0]][u] and self.P[c[0]][u]] for c in cs]
        goes = [False] * len(cs)                                # the flag leaves its own ground in this carry, or in the hands it is passed to
        for i in range(len(cs) - 1, -1, -1):
            goes[i] = any(not home(cs[i][0], u) for u in secs[i]) or (i + 1 < len(cs) and self.handed_on(cs[i], cs[i + 1]) and goes[i + 1])
        for i, c in enumerate(cs):
            b, us = c[0], secs[i]
            if c[1] < 2 or not us or goes[i]: continue
            mates = [x for x in self.st.players[tm] if x != b]
            def team_home(u):
                live = [x for x in mates if self.AL[x][u] and self.P[x][u]]
                return len(live) >= 3 and sum(home(x, u) for x in live) >= len(live) - 1 and self.with_rest(b, mates, u) and len(self.in_base_of(tm, u)) >= MAIN_BIG
            if 2 * sum(team_home(u) for u in us) > len(us): out.update((b, u) for u in us)
        return out

    def _held_first(self, r):
        """The first carry of this flag is held at home (R-576): its pickup sent nobody."""
        c = min(r["carries"], key=lambda c: c[1])
        return self.held_at(c[0], max(c[1], 0))

    def held_at(self, a, t):
        """Is this player holding his flag at home inside his team at second t (R-576; `_held_carries`)."""
        if self._hd is None: self.run_starts()
        return (a, int(t) - int(t) % SPLIT_STEP) in (self._hd or ())

    def _part_carries(self, L):
        """The seconds of this flag's carries that are a part-run (R-535): a player back at home for a split who carries his flag about on his own ground
        and puts it down, whether or not a team mate takes it on afterwards. His rulings of 2026-11-18, seven carries: hold v Men 3:10 (Men's Ranger:
        "ranger does not single run, just brings the flag up (similar to how solo defenders partrun flags)") and 1:05 (Men's Hammer, "sort of back for
        split defence"); cope v One 10:56 and 11:51 (cope's Dervish; the 8 Monk takes the flag on and caps it); meow v One 7:03 (the 8 Monk); HC v cope
        2:20 (HC's Mes/A: "100% ... part-runs, not single runs"); True v One 1:48 (One's Ritualist: "definitely a part-run"). A carry at a time:
          he never leaves his own ground with the flag (base, pit, doors, footmen), so he does not cap it;
          he is counted in a split's defence at some second from JOIN_S before he picks it up until he puts it down, by the split's own reading of who
            defends it (`_split_candidates`: one reading of who is in which fight, R-464), never by a second one;
          on half or more of its seconds he does not stand with three or more of his team (`with_rest`): a carrier in the middle of his team is a
            runner being stopped, an unsuccessful run (his words on Men v hold 8:12, hold's Air Ele 3, seven of his team round him);
          the flag was not in his hand before the gates opened;
          nobody pushes him as a flagger while he carries it (a push the page tells, R-371 and R-530: HC v cope 3:38, cope's Hammer A, a run);
          and, the mark of a part-run (R-536, "always true"): when he has put it down he goes back to his base, "because they have a BIT of time to
            run the flag some of the way, but CANNOT run the flag all the way because they have to be back in base to do something (e.g. defend
            split)". Read as: for JOIN_S after the carry (R-350) he is still on his own ground. A player who puts the flag in a team mate's hands and
            goes on to his main team has handed it on in a run (Men v HC 0:25: Men's Hammer B gives it to the Mesmer and is at the stand with his
            team 2 s later: "NOT a part-run"). Of the ten carries he has ruled part-runs, eight are counted in a split's defence again within 10 s
            and the other two stand at their own front door for the next 40 s.
        The run begins when a player who is not part-running takes the flag out. Usually, not always, nobody is handed a part-run's flag: it is put
        down and taken up by another player more than 5 s later (R-536; not used as a test). Standing by the spawn cannot tell a defender from a
        player left back for the next flag (a form that left out whoever had waited there read none of his carries)."""
        tm, S, T, out = L["team"], SPLIT_STEP, self.T, set()
        if self.hall is None: return out
        import jobs
        own, C = self.st.side.get(tm), self._split_candidates()
        if getattr(self, "_told_pushes", None) is None:
            splits = [x for x in self.attempts() if x["kind"] == "split"]
            self._told_pushes = [q for q in self.flag_pushes() if not jobs._split_on_carrier(self, q, splits)]
        for c in L["carries"]:
            b = c[0]
            if c[1] < 2: continue
            e0 = self.carry_to(c, [L])
            us = [u for u in range(max(int(c[1]), 0) // S * S, min(int(e0), T) + 1, S) if self.AL[b][u] and self.P[b][u]]
            if not us or not all((lambda k_, s_: s_ == own and k_ in HOME_GROUND)(*self.place_at(b, u)) for u in us): continue
            if not any(C.get((b, u)) == "defence" for u in range(max(us[0] - JOIN_S, 0) // S * S, us[-1] + 1, S)): continue
            if any(q["flagger"] == b and q["t"] <= e0 and q["t1"] >= c[1] for q in self._told_pushes): continue
            if not all((lambda k_, s_: s_ == own and k_ in HOME_GROUND)(*self.place_at(b, u)) for u in range(us[-1] + S, min(us[-1] + JOIN_S, T) + 1, S) if self.AL[b][u] and self.P[b][u]): continue      # R-536: he goes back to his base, he does not go on to his main team
            mates = [x for x in self.st.players[tm] if x != b]
            if 2 * sum(not self.with_rest(b, mates, u) for u in us) >= len(us): out.update((b, u) for u in us)
        return out

    def part_run_at(self, a, t):
        """Is this player part-running his flag at second t (R-535; `_part_carries`). Silent while the split's own reading is being taken (`_split_candidates`)."""
        if getattr(self, "_side_off", False): return False
        if self._pr is None: self.run_starts()
        return (a, int(t) - int(t) % SPLIT_STEP) in (self._pr or ())

    def travelled(self, tm, carries, part=True, lives=None):
        """Was this flag taken anywhere: carried out of its own base and pit. A flag picked up and put down again by a
        player fighting in his own base is not a run (his mark, hdm v hook 8:46: "the runner never leaves the fight and
        he never runs; the flag is dropped and returned"); nor is a defender's part-run (R-535, `part_run_at`). `part`
        False asks only where the flag went (the flag's own record, `flag_lives`, which gives the life it asks about as `lives`)."""
        own = self.st.side.get(tm)
        for c in carries:
            for u in range(max(int(c[1]), 0), min(int(self.carry_to(c, lives)), self.T) + 1, 2):
                if not self.AL[c[0]][u]: continue
                k_, s_ = self.place_at(c[0], u)
                if not (s_ == own and k_ in ("pit", "base")) and not (part and (self.part_run_at(c[0], u) or self.held_at(c[0], u))): return True
        return False

    def _went_to_run(self, r): return min(x for x in (r["moment"], r["waited"], r["pickup"]) if x is not None)      # the decision moment of a flag run (R-461); the story's "leaves to go back" line stays at set_off

    def triggers(self):
        """One record a moment (2.4), each read from a record:
          family 1 (the flag)   the enemy's runner sets off for his flag (run_starts: when he goes to run, not only when he
                                picks up), the enemy's boost BOOST_WARN_S away, an own fresh pickup at the spawn;
          family 2 (a split)    an enemy split attempt sets out, or grows by a player (attempts);
          family 3 (numbers)    a numbers difference in the fight a main team stands in, wherever it is (R-351), held
                                NUMBERS_MIN_S or longer; read from both sides (R-301)."""
        st, m, out = self.st, self.m, []
        rs = self.run_starts()
        for tm in st.teams:
            foe, f1 = 3 - tm, []
            for r in rs:
                if self.not_run(r): continue                # a flag only brought up with the team is no moment for either side (R-505)
                if self.not_run_first(r):                   # ... and one brought up, put down and taken up again later is a moment from when it is under way in that carry
                    if r["under_way"] is not None: f1.append((r["under_way"], "enemy_run" if r["tm"] == foe else "own_flag", r))
                    continue
                if r["tm"] == foe:                         # when he goes to run, and again when the flag is under way (golden game 1: hook's flag leaves its base at 7:05, after he went back at 6:05)
                    f1.append((self._went_to_run(r), "enemy_run", r))
                    if r["under_way"] is not None and r["under_way"] - self._went_to_run(r) > MERGE_S: f1.append((r["under_way"], "enemy_run", r))
                elif r["tm"] == tm:
                    f1.append((self._went_to_run(r), "own_flag", r))
                    if r["under_way"] is not None and r["under_way"] - r["pickup"] > MERGE_S: f1.append((r["under_way"], "own_flag", r))     # only a flag held a while before it is taken out     # a flag held, then taken out (golden hold v Apes 1:37: the WoC runs it out of the back door)      # the decision is going to run, not the pickup (golden ohno v xxx: "the decision to run was actually at around 11:42", the pickup at 12:02)
            caps = st.caps + [(st.end, None)]
            for (c, h), (c2, _) in zip(caps, caps[1:]):
                k = 1
                while h == foe and c + BOOST_EVERY * k - BOOST_WARN_S < c2:
                    f1.append((int(c + BOOST_EVERY * k - BOOST_WARN_S), "boost", None)); k += 1
            cur = None
            for t, kind, ref in sorted(f1, key=lambda x: x[0]):
                if cur and t - cur["t"] <= MERGE_S: cur["triggers"].append(kind); cur["refs"].append(ref)
                else:
                    cur = {"family": 1, "tm": tm, "t": t, "triggers": [kind], "refs": [ref]}; out.append(cur)
            for x in self.attempts():
                if x["tm"] != foe or x["kind"] != "split" or x.get("solo") == "other": continue
                out.append({"family": 2, "tm": tm, "t": x["t_in"], "triggers": ["split"], "refs": [x]})      # the moment is the crossing to the enemy's side, not the leave (R-458)
                for q in x["members"]:                      # a player joining the split later is a moment of its own
                    if q["from"] > x["t_in"] + JOIN_S and q["from"] < x["t1"]:
                        out.append({"family": 2, "tm": tm, "t": q["from"], "triggers": ["split grows"], "refs": [x]})
                for t_, kind_ in self._split_shifts(x, tm):     # R-421: a split that changes door, or divides, is a new moment
                    out.append({"family": 2, "tm": tm, "t": t_, "triggers": [kind_], "refs": [x]})
            for r in self.standoffs():                      # two split groups standing off (R-415): a threat the defenders answer (R-421: NwAy v SKT 14:50)
                if r["kind"] == "split": out.append({"family": 2, "tm": tm, "t": r["t"], "triggers": ["split stand-off"], "refs": [r]})
        for e in self._numbers():
            for tm in st.teams:
                out.append({"family": 3, "tm": tm, "t": e["start"], "triggers": ["up" if tm == e["adv"] else "down"], "refs": [e]})
        seen, keep = set(), []
        for x in sorted(out, key=lambda x: (x["t"], x["family"], x["tm"])):
            if x["family"] == 2:                            # one moment for one split at one second
                k = (x["tm"], x["t"], x["refs"][0].get("t0", -1))
                if k in seen: continue
                seen.add(k)
            if 0 < x["t"] < self.T - READ_TO: keep.append(x)
        return keep

    def _split_shifts(self, x, tm):
        """The seconds a split on tm's ground changes door (most of it now at the other door, JOIN_S or longer) or
        divides (players at both doors, JOIN_S or longer, after being at one), each with its kind (R-421)."""
        own, out = self.st.side.get(tm), []
        def door(k, sd):                                 # which part of the map a split player is in: one of the defenders' doors, or out of their base (a player leaving the split through mid, golden Men v hdm 9:36); in their base or pit he is with the split
            if sd == own and k in ("front door", "front footies"): return "front"
            if sd == own and k in ("back door", "back footies"): return "back"
            if sd == own and k in ("base", "pit"): return None
            return "out"
        cur, both, pend = None, False, None
        for t in range(x["t0"] - x["t0"] % SPLIT_STEP, min(x["t1"], self.T) + 1, SPLIT_STEP):
            ds = collections.Counter()
            for a, q in zip(x["ids"], x["members"]):
                if q["from"] <= t <= q["to"] and self.AL[a][t]:
                    k, sd = self.place_at(a, t)
                    if door(k, sd): ds[door(k, sd)] += 1
            if ds and set(ds) == {"out"}: continue                  # all out of their base: the split is between visits, not moving
            now = ("both" if len(ds) >= 2 else next(iter(ds))) if ds else None
            if now is None: continue
            if cur is None: cur = now if now != "both" else None; continue
            if now != cur and (pend is None or pend[1] != now): pend = (t, now)
            elif now == cur: pend = None
            if pend and t - pend[0] >= JOIN_S:
                out.append((pend[0], "split divides" if pend[1] == "both" else "split changes door"))
                cur, pend = pend[1], None
        return out

    def _numbers(self):
        """Numbers differences in the fight a main team stands in (R-351: every fight, not only where the mains meet):
        each a stretch of NUMBERS_MIN_S or more with the same side up, read every 2 s from the fight records."""
        if getattr(self, "_nums", None) is not None: return self._nums
        S = SPLIT_STEP
        times = list(range(0, self.T + 1, S))
        import common
        F, F2 = {}, {}
        for t in times:
            f = f2 = None
            for tm in self.st.teams:
                mt = [a for a in self.main_team(tm, t) if self.AL[a][t]]
                if not mt: continue
                fs = [g for g in self.fights(t) if g["n"][1] and g["n"][2] and len(g["ids"][tm] & set(mt)) * 2 >= len(mt)]
                if not fs: continue
                g = max(fs, key=lambda g: g["n"][1] + g["n"][2])
                if f is None:
                    f = g
                    if not common.MAIN_BUILD: break
                elif g is not f: f2 = g                  # the other main team's fight, chosen by the same line, where the two stand in two different fights
            F[t], F2[t] = f, f2
        if not common.MAIN_BUILD:
            self._nums = self._numbers_in(times, F)
            return self._nums
        # Step 7a (the main-team rebuild; R-351: "a numbers advantage is read in every fight on the map, not only where the main groups meet"; with
        # `common.MAIN_BUILD`). Where the two main teams stand in two different fights the second is read too, by the same reading run whole on it, R-519's
        # question included (round 6's build of this read the second fight without it and counted three players in two fights at once, R-488; withdrawn).
        # A player stands in one fight of a second, so the two readings' answers never meet and are joined: who is given to which fight, the log, the
        # players who have not left (R-579), the level stretches. A reading of the second fight is left out where half or more of its players are counted
        # by the split's own reading at that second, on the split or defending it: that fight is the split's and is told there (R-483, R-488; RJT v RACK
        # 11:08, "you called this fight and period a split already"; half, as `numbers_plays` asks the same question). Each stretch of the second fight is
        # marked `second`.
        first = self._numbers_in(times, F)
        side, log, stay, lev = dict(self._side), list(self._side_log), self._stayed, list(self._level)
        told = self._cands or {}
        for t in times:
            g = F2[t]
            if g is None: continue
            ids = set(g["ids"][1]) | set(g["ids"][2])
            if sum(1 for a in ids if (a, t) in told) * 2 >= len(ids): F2[t] = None
        second = self._numbers_in(times, F2)
        for k, v in side.items(): self._side.setdefault(k, v)
        self._side_log = log + self._side_log
        for t, v in stay.items(): self._stayed[t] |= v
        self._level = lev + self._level
        for e in second: e["second"] = True
        self._nums = sorted(first + second, key=lambda e: e["start"])
        # Round 12, job B2 (batch read 38 s4; R-1234; `common.NUMBERS_BY_FIGHT`): the stretches are those of every followed fight, each read whole on its own.
        # The reading above is run first, as it was, for R-519's answers alone (`_side`, `_side_log`, `_stayed`, `_level`: who is given to the main fight or a
        # split's, asked for by the split's reading through `fight_side`), so no split play moves. Read only once the split's candidates are all found: while they
        # are being found (`_split_candidates`) only R-519's answers are asked for, and the stretches read then are thrown away
        if common.NUMBERS_BY_FIGHT and common.FIGHT_BUILD and getattr(self, "_cands_done", False):
            self._back = self._split_merged() if common.SPLIT_MERGED else {}
            self._nums = self._numbers_by_fight()
        return self._nums

    _back = {}                                               # nobody, until `_numbers` reads them

    def _split_merged(self):
        """The split players who are back with their team, and the men who defended against them, for the numbers only (round 12, job A2; R-1094, R-519, R-1246;
        `common.SPLIT_MERGED`): {(player, reading): (the first reading of the merge, "split" or "defence")}. R-519 keeps a split player and his defender out of
        the main fight by whom they trade with, and they trade with each other, so a split that ran into its team's fight stayed a fight of its own inside it
        (hdm v HC 18:50, told 5 v 4, 7 v 7 on the map). Read, at each reading:
          on the split   the players the split's reading counts on one, less those R-519 gives to the main fight
          its group      those of them in one followed fight
          the rest       the other living players of the team, but not one who dropped off the split and has not left it: he has left once he has stood more than
                         FIGHT_LINK from every player still on it for JOIN_S running (R-350), or has died (R-439). Until then he is evidence for neither side: a
                         split is not back for meeting its own monk, dropped off it a second before (hold v Dz 18:52), nor for one of its own having run
                         to the team ahead of it (BcS v hook 13:28: hook's Hammer is back, its Ritualist 2,000 off is not)
          merged         a monk (`_healers`) of either within casting range of a player of the other, both in the same followed fight, held JOIN_S with breaks
                         under JOIN_S not counted, dated from its start, until the test has failed for JOIN_S running. They must have parted first: a player in
                         range of the rest at his first reading on the split is left as he was until out of range for JOIN_S
          its defenders  those in that same followed fight, where no player of the split's team is still out on it in that fight."""
        S, H, F, told, side, T = SPLIT_STEP, self._healers(), self._followed(), self._cands or {}, self._side, self.T
        up = lambda a, u: bool(self.AL[a][u]) and bool(self.P[a][u])
        on = lambda a, t: told.get((a, t)) == "split" and side.get((a, t)) != "main"
        back = {}
        for tm in self.st.teams:
            foe = next(k for k in self.st.teams if k != tm)
            state, since, seen = {}, {}, {}                  # each player on a split: "together" (never parted), "apart" or "merged"; from when; his last reading on it
            by = {}                                          # each player who was on it: the last reading he was on it, or stood with one who was
            for t in range(0, T + 1, S):
                live = [a for a in self.st.players[tm] if up(a, t)]
                for a in [a for a in set(seen) | set(by) if a not in live]: seen.pop(a, None); by.pop(a, None)
                O = [a for a in live if on(a, t)]
                for a in O: by[a] = t
                for a in [a for a in by if a not in O]:
                    if any(d(self.P[a][t], self.P[b][t]) < FIGHT_LINK for b in O): by[a] = t
                    elif t - by[a] >= JOIN_S: del by[a]
                if not O: continue
                groups, rest = collections.defaultdict(list), [a for a in live if a not in by]
                for a in O: groups[("alone", a) if F[t].get(a) is None else F[t][a]].append(a)
                gone = []
                for G in groups.values():
                    near = lambda u: any((a in H or b in H) and up(a, u) and up(b, u) and F[u].get(a) is not None and F[u].get(a) == F[u].get(b)
                                         and self._reach(self.P[a][u], self.P[b][u]) < CAST_R for a in G for b in rest)
                    now, hold = near(t), False
                    new = [a for a in G if a not in seen or t - seen[a] > JOIN_S]
                    if now and any(a not in new and state[a] == "apart" for a in G):
                        last, hold = t, True                 # (a match that ends inside it holds it)
                        for u in range(t + 1, T + 1):
                            if near(u): last = u
                            elif u - last >= JOIN_S: hold = False; break
                            if last - t >= JOIN_S - 1: break
                    lull = not now and not any(near(u) for u in range(t, min(t + JOIN_S, T) + 1))
                    was = next((a for a in G if a not in new and state[a] == "merged"), None)
                    for a in G:
                        if a in new: state[a], since[a] = ("merged", since[was]) if was is not None and not lull else ("together" if now else "apart", t)
                        elif state[a] == "apart" and hold: state[a], since[a] = "merged", t
                        elif state[a] != "apart" and lull: state[a], since[a] = "apart", t
                        seen[a] = t
                        if state[a] == "merged": back[a, t] = (since[a], "split"); gone.append(a)
                for b in self.st.players[foe] if gone else ():
                    f = F[t].get(b)
                    if f is None or not up(b, t) or told.get((b, t)) != "defence" or side.get((b, t)) == "main": continue
                    if any(F[t].get(a) == f for a in gone) and not any(F[t].get(a) == f for a in O if a not in gone): back[b, t] = (min(since[a] for a in gone if F[t].get(a) == f), "defence")
        return back

    def split_merged(self):
        """`_split_merged` as stored beside the plays: who, from the merge's start, as a split player or a defender, over which seconds. Read by nothing (R-496)."""
        rows = []
        for (a, t), (u, k) in sorted(self._back.items(), key=lambda z: (str(z[0][0]), z[0][1])):
            if rows and rows[-1]["a"] == a and t - rows[-1]["to"] <= SPLIT_STEP and (rows[-1]["merged"], rows[-1]["as"]) == (u, k): rows[-1]["to"] = t
            else: rows.append({"a": a, "team": self.m.tag[self.m.team(a)], "who": self.m.roles[a], "as": k, "merged": u, "from": t, "to": t})
        return [{k: v for k, v in r.items() if k != "a"} for r in rows]

    def _numbers_by_fight(self):
        """The numbers by the fight (round 12, job B2; batch read 38 s4; R-1234 "just count the number of players in each fight", R-1216; built from job B1's
        count): every numbered fight of `_followed` (the fights `fight_by_step` stores) that holds both teams is read by `_numbers_in` whole, over its own
        seconds: R-350, R-519, R-579, R-583, R-488, R-1228's reasons, R-1230's runners, all as in the first fight before. A reading where half or more of its
        players are counted by the split's own reading, on a split or defending it, is the split's and is left out of the told rows (R-483, R-488, as the
        second fight was), but not of when a player arrived (R-350; job B3).
        `main_team` is not asked. The states the reading keeps (R-519's answers, read by `_numbers` from the reading before) are put back after each fight.
        Each stretch carries its fight's number (`fight_no`). Where two stretches overlap by more than one reading, the one whose fight holds more players over
        the overlap is the first and the other is marked `second` (a tie: the lower fight number), so `jobs.numbers_plays`, `facts3` and `lordfacts` read what
        they read before."""
        keep = {k: getattr(self, k, None) for k in ("_side", "_side_log", "_stayed", "_level")}
        keep = {k: (dict(v) if isinstance(v, dict) else list(v) if isinstance(v, list) else v) for k, v in keep.items()}
        S, fol, told = SPLIT_STEP, self._followed(), self._cands or {}
        told, sides = {k: v for k, v in told.items() if k not in self._back}, {**keep["_side"], **dict.fromkeys(self._back, "main")}      # job A2: a split back with its team, and its defenders, count here
        times = list(range(0, self.T + 1, S))
        mem = collections.defaultdict(dict)                  # fight -> {t: set of players}
        for t in times:
            for a, f in fol[t].items():
                if f is not None and self.AL[a][t]: mem[f].setdefault(t, set()).add(a)
        num = lambda f: (0, int(f), "") if isinstance(f, int) or (isinstance(f, str) and f.isdigit()) else (1, 0, str(f))
        out = []
        try:
            for f in sorted(mem, key=num):
                span = [t for t, ids in mem[f].items() if len({self.m.team(a) for a in ids}) == 2]
                if len(span) * S < NUMBERS_MIN_S: continue
                lo, hi = max(min(span) - 2 * JOIN_S, 0), min(max(span) + 2 * JOIN_S, self.T)
                T_ = [t for t in times if lo <= t <= hi]
                F, W = {}, {}                                # W: every reading of the fight, the count of when a player arrived (R-350); F: those told
                for t in T_:
                    ids = mem[f].get(t, set())
                    g = {tm: frozenset(a for a in ids if self.m.team(a) == tm) for tm in self.st.teams}
                    if not g[1] or not g[2]: F[t] = W[t] = None; continue
                    z = collections.Counter(self.place_at(a, t) for a in ids)
                    kind, side = max(z, key=lambda k: (z[k], str(k)))
                    W[t] = {"n": {tm: len(g[tm]) for tm in self.st.teams}, "ids": g, "kind": kind, "side": side}
                    F[t] = None if sum(1 for a in ids if (a, t) in told) * 2 >= len(ids) else W[t]
                if not any(F.values()): continue
                # job B3 (fix 1 of B2's hand-in): a reading that is the split's is left out of the told rows only; the players standing in the fight through
                # it arrived when they came, not when the split's readings end (R-350; BcS v hook 20:24: hook's six were counted from nothing)
                for e in self._numbers_in(T_, F, arrive=W, sides=sides):
                    e["fight_no"] = f
                    out.append(e)
                for k, v in keep.items(): setattr(self, k, (dict(v) if isinstance(v, dict) else list(v) if isinstance(v, list) else v))
        finally:
            for k, v in keep.items(): setattr(self, k, v)
        held = lambda e, us: sum(len(mem[e["fight_no"]].get(u, ())) for u in us)
        for e in out:
            for q in out:
                if q is e: continue
                us = list(range(max(int(e["start"]), int(q["start"])), min(int(e["last"]), int(q["last"])) + 1, S))
                if len(us) <= 1: continue
                he, hq = held(e, us), held(q, us)
                if hq > he or (hq == he and num(q["fight_no"]) < num(e["fight_no"])): e["second"] = True; break
        return sorted(out, key=lambda e: (e["start"], num(e["fight_no"])))

    def _numbers_in(self, times, F, arrive=None, sides=None):
        """The stretches of a numbers difference in the fights `F` ({reading: a fight or None}); `_numbers` says which fights. `arrive` (the same
        shape; `F` where not given): the fight's readings that count for when a player arrived and left (R-350), where some of the fight's readings
        are left out of the told rows (`_numbers_by_fight`: those that are the split's). `sides`: R-519's answers ({(player, reading): "main" or
        "split"}) taken as given, not asked again (job B4: the by-fight count takes today's reading's, so a player is given to a split by the same
        question, over the same seconds, as the split's reading asks it)."""
        A = F if arrive is None else arrive
        S, eps, cur, raw = SPLIT_STEP, [], None, []
        # a player counts in the fight's numbers only if he stays JOIN_S, and then from when he arrived; one who goes sooner was never a player more
        # (R-350, R-459: Crew v hdm 7:22, six seconds of 8 v 7). One missed reading allowed; a death in it counts at once; so does the end of the match.
        counted = {}
        for a in self.m.PL:
            tm_a = self.m.team(a)
            reach = [A[t] is not None and a in A[t]["ids"][tm_a] for t in times]
            counted[a] = self.visits(times, reach, [r and self.engaged_in(a, A[t]["ids"][1] | A[t]["ids"][2], t) for r, t in zip(reach, times)], self.st.death_times.get(a, []))
        # R-519 (his answer of 2026-11-17, from R-488 "a player cannot be part of 2 fights at once" and R-512 "position is not just absolute"): where the main fight and a
        # split's fight stand within reach of one another, a player counts in one of them only: "the one whose players he is hitting or casting on, or who are acting on
        # him. If neither, the one he is moving to." Read here, once, and asked for by the split's reading (`fight_side`): a player counted in these numbers who is also
        # on a split by where he stands (`_over`), or within reach of an enemy split or trading with it, for JOIN_S or longer, is given to one fight for that stretch.
        # A split player is in the main fight when the enemies he trades with are the ones his own main team is trading with, and on the split when they are not; a
        # defender is on the split when he trades with its players, and in the main fight when he trades with the others. Trades equal, or none: whom he heals or
        # protects and who heals or protects him; then the fight he closes on over the stretch; failing that the one his place puts him in. Given to the split, he
        # leaves these numbers
        counted0 = {a: list(v) for a, v in counted.items()}   # by their stay alone, before R-519 gives anybody to a split
        self._side, self._side_log = {}, []
        gap = max(1, FIGHT_HOLD_S // S)
        told = self._split_candidates()
        team_of, other = self.m.team, lambda k: next(x for x in self.st.teams if x != k)
        on_split = lambda k, t: {x for x in self.st.players[k] if self.AL[x][t] and self.P[x][t] and told.get((x, t)) == "split"}
        pair = lambda x, y: (x, y) if x < y else (y, x)
        def near_split(b, t, sp): return any(d(self.P[b][t], self.P[x][t]) < FIGHT_LINK or pair(b, x) in self._acting(t, aid=False) for x in sp)
        runs = {"defence": [], "split": []}
        for a in self.m.PL:
            tm_a, foe_a, cand = team_of(a), other(team_of(a)), []
            for ti, t in enumerate(times):
                c = None
                # the question arises only for a player both readings count: one the split's reading does not count stays in these numbers, whatever his place
                # (hold v Men 4:52, his Classic row: three of Men left at hold's front door when the rest go home are the main fight there, 4 v 3, and no split)
                if counted[a][ti] and self.AL[a][t] and self.P[a][t] and (a, t) in told: c = told[(a, t)]
                cand.append(c)
            for kind in runs:
                i = 0
                while i < len(times):
                    if cand[i] != kind: i += 1; continue
                    j = i
                    while True:
                        nxt = next((q for q in range(j + 1, min(j + gap, len(times) - 1) + 1) if cand[q] == kind), None)
                        if nxt is None: break
                        j = nxt
                    idx = [q for q in range(i, j + 1) if cand[q] == kind]
                    if len(idx) * S >= JOIN_S: runs[kind].append((a, i, j, idx))
                    i = j + 1
        given = {}                                       # (player, reading) -> "main" or "split", for the players the question arose for
        defending = set()                                # ... of them, those it arose for as defenders of a split
        for kind in ("defence", "split"):                # the defenders first: a split player who trades with a man defending his split is on his split
            ev, trades = {}, {}
            for a, i, j, idx in runs[kind]:
                tm_a, foe_a, tr, hp = team_of(a), other(team_of(a)), {}, {}
                for q in idx:                            # read second by second, so that a player's fight can change inside one stretch (Men v hold 10:40 to 11:50: hold's five defend a split of five until Men's main team comes in at 10:56, and are in the main fight from then: "5 players defending")
                    t = times[q]; act = self._acting(t, aid=False)
                    opp = {y if x == a else x for x, y in act if a in (x, y)}
                    helped = {y if x == a else x for x, y in self._acting(t) if a in (x, y)} & set(self.st.players[tm_a])
                    if kind == "split":
                        mates = {b for b in self.main_team(tm_a, t) if b != a and self.AL[b][t]}
                        theirs = {y if x in mates else x for x, y in act if (x in mates) != (y in mates)}
                        m_ = sum(1 for e in opp if given.get((e, q)) == "main" or (given.get((e, q)) is None and e in theirs))
                        tr[q] = (m_, len(opp) - m_)
                        there = on_split(tm_a, t) - {a}
                    else:
                        sp = on_split(foe_a, t)
                        rest = [x for x in self.st.players[foe_a] if x not in sp and self.AL[x][t] and self.P[x][t]]
                        grouped = {x for x in rest if any(n is not x and d(self.P[x][t], self.P[n][t]) < FIGHT_LINK for n in rest)}      # one enemy walking up alone draws nobody off the defence (as in `blocks`, R-512; Men v hold 10:42: hold's Earth Ele trades with Men's Ranger, who comes alone, while five of Men stand at his back door: "5 players defending")
                        tr[q] = (len(opp & grouped), len(opp & sp))
                        there = {b for b in self.st.players[tm_a] if b != a and self.AL[b][t] and self.P[b][t] and (told.get((b, t)) == "defence" or near_split(b, t, sp))}
                    hp[q] = (len(helped - there), len(helped & there))
                near = lambda q: [k for k in idx if abs(times[k] - times[q]) <= JOIN_S // 2]
                res = {}
                for q in idx:
                    m_, s_ = sum(tr[k][0] for k in near(q)), sum(tr[k][1] for k in near(q))
                    if m_ == s_: m_, s_ = sum(hp[k][0] for k in near(q)), sum(hp[k][1] for k in near(q))      # he trades with neither, or as much with both: whom he heals or protects, and who heals or protects him (a monk on a split casts on the players he came with)
                    res[q] = None if m_ == s_ else ("main" if m_ > s_ else "split")
                last, at = None, None                    # a lull of up to JOIN_S goes with the seconds before it
                for q in idx:
                    if res[q] is not None: last, at = res[q], times[q]
                    elif last is not None and times[q] - at <= JOIN_S: res[q] = last
                ev[a, i] = res; trades[a, i] = tr
            for a, i, j, idx in runs[kind]:               # nothing either way: he goes with the players of his side he stands with, where they are trading; failing that the fight he is moving to; failing that he stays where his place puts him, on the split or its defence (R-512: a defender who stands in the way and hits nobody is defending)
                res, tm_a, foe_a = dict(ev[a, i]), team_of(a), other(team_of(a))
                for q in idx:
                    if res[q] is not None: continue
                    t = times[q]
                    with_ = [ev[b, i2][q] for b, i2, j2, idx2 in runs[kind] if b != a and team_of(b) == tm_a and q in ev[b, i2] and ev[b, i2][q] is not None and d(self.P[a][t], self.P[b][t]) < FIGHT_LINK]
                    if with_ and with_.count("main") != with_.count("split"): res[q] = "main" if with_.count("main") > with_.count("split") else "split"
                if all(v is None for v in res.values()):
                    def gaps(q):                          # how far he stands from his own main team, and from the split's players (a defender's question only)
                        t = times[q]
                        mates = [b for b in self.main_team(tm_a, t) if b != a and self.AL[b][t] and self.P[b][t]]
                        sp = on_split(foe_a, t) if kind == "defence" else []
                        cm = self.centre(mates, t)
                        return (d(self.P[a][t], cm) if cm else None, min((d(self.P[a][t], self.P[x][t]) for x in sp), default=None))
                    (m0, s0), (m1, s1) = gaps(idx[0]), gaps(idx[-1])
                    to_main = (m0 - m1) if m0 is not None and m1 is not None else 0
                    to_split = (s0 - s1) if s0 is not None and s1 is not None else 0
                    if kind == "split":                   # a split player is on his split unless he is walking back to his main team, and not with the players he split with (옷옷옷옷 v RACK 8:16: one of five running out together, hitting nobody)
                        t_ = times[idx[-1]]
                        with_split = any(b != a and d(self.P[a][t_], self.P[b][t_]) < FIGHT_LINK for b in on_split(tm_a, t_))
                        one = "main" if to_main > SIDE_MOVE and not with_split else "split"
                    else: one = "main" if to_main - to_split > SIDE_MOVE else "split"
                    res = {q: one for q in idx}
                else:
                    last, at = None, None
                    for q in idx:
                        if res[q] is not None: last, at = res[q], times[q]
                        else: res[q] = last if last is not None and times[q] - at <= JOIN_S else "split"
                    segs = []                             # a turn to the other fight for less than JOIN_S is not a turn (R-350)
                    for q in idx:
                        if segs and segs[-1][0] == res[q]: segs[-1][1].append(q)
                        else: segs.append([res[q], [q]])
                    k = 0
                    while len(segs) > 1 and k < len(segs):
                        if len(segs[k][1]) * S < JOIN_S:
                            into = k - 1 if k > 0 else 1
                            segs[into][1] = sorted(segs[into][1] + segs[k][1]); del segs[k]
                            merged = []
                            for v, qs in segs:
                                if merged and merged[-1][0] == v: merged[-1][1] += qs
                                else: merged.append([v, list(qs)])
                            segs, k = merged, 0
                        else: k += 1
                    res = {q: v for v, qs in segs for q in qs}
                tr = trades[a, i]
                for v in sorted(set(res.values())):
                    qs = [q for q in idx if res[q] == v]
                    self._side_log.append({"who": a, "from": times[qs[0]], "to": times[qs[-1]], "as": kind, "side": v, "trades": [sum(tr[q][0] for q in qs), sum(tr[q][1] for q in qs)]})      # kept for the report: who was given to which fight, and on what
                last = res[idx[0]]
                for q in range(i, j + 1):
                    last = res.get(q, last)
                    given[a, q] = last
                    if kind == "defence": defending.add((a, q))
            # a defence has a split to defend: a defender given to the split's fight at a reading where every enemy player on that split is given to the main
            # fight is in the main fight with them (TFS v DMG 22:42 to 23:10: DMG's Mesmer, the one player on the split, is given to the main fight by his
            # trades, and TFS's eight, who stood where a defence stands and traded with nobody else, were left on a defence of nobody and out of both counts)
            for a, q in defending:
                if given.get((a, q)) != "split": continue
                t, foe_a = times[q], other(team_of(a))
                if not any(told.get((x, t)) == "split" and given.get((x, q)) != "main" for x in self.st.players[foe_a] if self.AL[x][t]): given[a, q] = "main"
            for (a, q), v in given.items():
                self._side[(a, times[q])] = v
                if v == "split": counted[a][q] = False
        if sides is not None:                            # job B4: R-519's answers as given (today's reading's), in place of those asked here
            counted = {a: list(v) for a, v in counted0.items()}
            for ti, t in enumerate(times):
                for a in self.m.PL:
                    if sides.get((a, t)) == "split": counted[a][ti] = False
            self._side = dict(sides)
        def fought(e):                                   # it is being fought: everyone who stood in it starts more than FOUGHT casts or attacks each in 10 s
            c = sum(1 for u in range(int(e["start"]), int(e["last"]) + 1) for x in self.casts.get(u, ()) if x in e["all"])
            return c > FOUGHT * len(e["all"]) * max(e["last"] - e["start"], 10) / 10
        # R-579 (the mirror of R-350, his "Yes, I agree" of 2026-11-21): a player away from his fight for less than JOIN_S has not left it. A player counted in the
        # fight before and after, alive all the while, carrying no flag and given to no split's fight meanwhile, has stayed through a gap whose missed readings span
        # JOIN_S or less (Men v RACK 12:06, "this is 7v7": Men's Ranger eleven seconds on RACK's Bodyguard). Read here only to close a difference: where the fight
        # is level with those players counted, nobody is up. It never lengthens one (a first build that kept them in the count joined rows through the flicker of
        # Jade's portal, Men v Crew 24:34, Classic; a side that stays up through a short break is already one situation, below). A dead player is not away.
        stay = collections.defaultdict(set)
        for a in self.m.PL:
            tm_a = self.m.team(a)
            inn = [F[t] is not None and a in F[t]["ids"][tm_a] and counted[a][ti] for ti, t in enumerate(times)]
            last_in = None
            for ti, t in enumerate(times):
                if not inn[ti]: continue
                if last_in is not None and 1 < ti - last_in and times[ti - 1] - times[last_in + 1] <= JOIN_S:
                    gap = range(last_in + 1, ti)
                    if all(F[times[q]] is not None and self.AL[a][times[q]] and not self.carrying(a, times[q]) and self._side.get((a, times[q])) != "split" for q in gap):
                        for q in gap: stay[times[q]].add(a)
                last_in = ti
        self._stayed = stay
        import common
        by_kills = common.FIGHT_BUILD
        seen = {}
        def read(ti):                                    # one reading: the fight, its numbers, the side up, the players counted, and why the short side is short
            if ti not in seen:
                t = times[ti]; f = F[t]
                n = {tm: sum(1 for a in f["ids"][tm] if counted[a][ti]) for tm in self.st.teams} if f is not None else None
                adv = None if n is None or not n[1] or not n[2] or n[1] == n[2] else (1 if n[1] > n[2] else 2)
                if adv and stay[t] and len({n[tm] + sum(1 for a in stay[t] if self.m.team(a) == tm and a not in f["ids"][tm]) for tm in self.st.teams}) == 1: adv = None      # R-579: level with the players who have not left
                now = frozenset(a for tm in self.st.teams for a in f["ids"][tm] if counted[a][ti]) if f is not None else frozenset()
                why = None
                if adv and by_kills:
                    short = next(tm for tm in self.st.teams if tm != adv)
                    why = "kills" if self._short_why(short, frozenset(a for a in f["ids"][short] if counted[a][ti]), t)[1] in ("kills", "wipe") else "away"
                seen[ti] = (f, n, adv, now, why)
            return seen[ti]
        def from_kills(ti):                              # kills are the reason at this reading and stay the reason, the same side up, for JOIN_S: a change of reason that
            # lasts less is no new stretch, as a difference that lasts less is none (R-350, R-488)
            adv = read(ti)[2]
            return all(q < len(times) and read(q)[2] == adv and read(q)[4] == "kills" for q in range(ti, ti + JOIN_S // S + 1))
        for ti, t in enumerate(times):
            f, n, adv, now, why = read(ti)
            # round 6, item 1, step 3 (R-552, R-555, R-557; with the fights by who is fighting whom only): a numbers advantage from kills is not the same thing as one
            # from players away, and runs from the death that makes it. The reason the short side is short is read at every reading as the scenario reads it
            # (`_short_why`); where a difference from players away is running and kills become the reason, and stay the reason for JOIN_S, the stretch from kills
            # starts there, and is not a step of the play before. A stretch keeps the reason it starts with, as its scenario is told; it is the change that must hold
            # (tried with the start held too: a play worded "from kills" was then cut some seconds in, and three of his rows read not clear)
            src = why                                    # a stretch is told with the reason it starts with, as its scenario is; only a change of reason has to hold
            turn = bool(cur) and bool(adv) and cur["adv"] == adv and cur.get("src") == "away" and why == "kills" and from_kills(ti)
            if adv and cur and cur["adv"] == adv and t - cur["last"] <= S and not turn: cur["last"] = t; cur["ns"].append((n[1], n[2])); cur["all"] |= set(f["ids"][1]) | set(f["ids"][2]); cur["at"][t] = now
            else:
                if cur: raw.append(cur)
                cur = {"adv": adv, "start": t, "last": t, "ns": [(n[1], n[2])], "place": (f["kind"], f["side"]), "ids": {tm: frozenset(a for a in f["ids"][tm] if counted[a][ti]) for tm in self.st.teams}, "all": set(f["ids"][1]) | set(f["ids"][2]), "at": {t: now}, "src": src, "held": src == "kills" and from_kills(ti), "was": next((read(q)[3] for q in range(ti - 1, max(ti - 1 - JOIN_S // S, -1), -1) if read(q)[0] is not None), frozenset())} if adv else None      # ids: the players counted in it
        if cur: raw.append(cur)
        # a numbers difference is told once: stretches with the same side up and less than a moment's length (NUMBERS_MIN_S) between them are one situation (a player resurrected
        # and killed again; his marks, cope v Team 5:18 and 13:52: "same situation, a continuation"). It runs from the first to the last stretch that is a moment in its own right
        # (NUMBERS_MIN_S or longer, and fought): a quiet lead-in or tail is no part of it
        # R-583 (his "(a) No. It is level", 2026-11-21, on Men v Crew 20:10 with Men v hook 2:20 and Book v Crew 5:08): the other half of R-350 and R-579. A player
        # counts in a fight after JOIN_S in it and has not left it until JOIN_S away, so a difference that only a living player's coming or going makes, and that
        # lasts JOIN_S or less, is level: a stretch every reading of which is level with the players counted who were counted in this fight within JOIN_S before it
        # began or are within JOIN_S after it ends (alive, carrying no flag, given to no split's fight). A situation with no other moment in it is not told. Read
        # on the whole stretch and on the whole situation, so it moves and shortens no other row (tried first as "no moment in its own right": twelve situations
        # of the development set lost a lead-in or a tail, Men v RACK 18:04, Visible and correct, among them); a dead player is not on his way, so a kill is as
        # before (R-552).
        idx = {t: ti for ti, t in enumerate(times)}
        def in_at(a, u): return u in idx and F[u] is not None and a in F[u]["ids"][self.m.team(a)] and counted[a][idx[u]]
        def level(e):
            if e["last"] - e["start"] > JOIN_S: return False
            edge = [u for u in range(e["start"] - JOIN_S, e["start"], S)] + [u for u in range(e["last"] + S, e["last"] + JOIN_S + 1, S)]
            near = [a for a in self.m.PL if any(in_at(a, u) for u in edge)]
            for t in range(e["start"], e["last"] + 1, S):
                n = {tm: sum(1 for a in F[t]["ids"][tm] if counted[a][idx[t]]) for tm in self.st.teams}
                for a in near:
                    if self.AL[a][t] and not in_at(a, t) and not self.carrying(a, t) and self._side.get((a, t)) != "split": n[self.m.team(a)] += 1
                if n[1] != n[2]: return False
            return True
        for e in raw: e["level"] = level(e)
        self._level = [e for e in raw if e["level"]]
        groups, good = [], lambda e: e["last"] - e["start"] >= NUMBERS_MIN_S and fought(e)
        for e in raw:
            if groups and groups[-1][-1]["adv"] == e["adv"] and e["start"] - groups[-1][-1]["last"] <= NUMBERS_MIN_S and not (e["src"] == "kills" and groups[-1][-1]["src"] == "away" and e["held"]): groups[-1].append(e)
            elif groups and groups[-1][-1]["adv"] != e["adv"] and not good(e) and e["last"] - groups[-1][-1]["last"] < NUMBERS_MIN_S: continue      # the other side up for less than a moment's length is no break either
            else: groups.append([e])
        for g in groups:
            ok = [k for k, e in enumerate(g) if good(e)]
            if not ok: continue
            if all(g[k]["level"] for k in ok): continue      # R-583: nothing in it but a player coming or going for JOIN_S or less: level, and not told
            g = g[ok[0]:ok[-1] + 1]; e = dict(g[0], all=set(g[0]["all"]), ns=list(g[0]["ns"]), at=dict(g[0]["at"]))
            for x in g[1:]:
                e["at"].update(x["at"])
                e["ns"] += [None] * ((x["start"] - e["last"]) // S - 1) + x["ns"]; e["last"] = x["last"]; e["all"] |= x["all"]
            # a count is told from the second it begins (R-488 leaves a short count out; it moves no start): the situation starts where the difference does, and
            # where its first count is not told, the numbers, the players counted, the place and the reason are those of the first that is, with its own second
            # job B4 (batch read 39 s3; R-488 "the team that is up for 3 s doesn't have time to do anything with it"): where readings just before the
            # stretch are a split's, left out of `F` but in the fight (`arrive`), and the players standing there by their stay make the stretch's first count,
            # that count has stood those readings too: they count towards its JOIN_S, and not to its start (Men v Apes 2:06: the five on the three since 2:02)
            if arrive is not None:
                e["stood"] = 0; q = idx[e["start"]] - 1
                while q >= 0 and F[times[q]] is None and A[times[q]] is not None and tuple(sum(1 for a in A[times[q]]["ids"][tm] if counted0[a][q]) for tm in self.st.teams) == tuple(e["ns"][0]): e["stood"] += 1; q -= 1
            e["counts"] = self._counts_told(e)
            # a death is told once: where the difference goes on at once as a stretch from kills, and no new death opens it, the death that closes this one is the one that
            # makes it, and is told there (R-557; ohno v NwAy 12:00: 5 v 8 for the last 2 s, and 7 v 8 from kills from 12:12)
            nx = next((q for q in raw if q["start"] == e["last"] + S and q["adv"] == e["adv"] and q["held"]), None)
            if nx and not self._fallen(nx["was"], nx["at"][nx["start"]], nx["start"]): e["counts"] = self._counts_told(e, closes=False)
            # R-1230 (R-431): an advantage that is only runners being away is the flag run's, with no numbers row of its own. The counts it opens with that are level
            # with both teams' runners counted back are left to the flag run: where that is all of them it is not told (Men v hold 0:52), and otherwise it starts at the
            # first that is not, if what is left is still a moment in its own right
            k = next((i for i, c in enumerate(e["counts"]) if not self._runners_only(e, i)), None)
            if k is None: continue
            if k:
                u0 = e["counts"][k]["from"]; i0 = (u0 - e["start"]) // S
                e.update(start=u0, counts=e["counts"][k:], ns=e["ns"][i0:], was=next((e["at"][u] for u in sorted(e["at"], reverse=True) if u < u0), e["was"]), at={u: v for u, v in e["at"].items() if u >= u0})
                f, _, _, now, _ = read(idx[u0])
                e.update(place=(f["kind"], f["side"]), ids={tm: frozenset(a for a in f["ids"][tm] if a in now) for tm in self.st.teams}, all={a for u in e["at"] for tm in self.st.teams for a in F[u]["ids"][tm]},
                         why=self._count_why(e, sorted(e["at"]))[0], clear=any(c["readings"] >= JOIN_S // S for c in e["counts"]))
                if not good(e): continue
            f, _, _, now, _ = read(idx[e["counts"][0]["from"]])
            self._reasons_told(e)
            e["told_place"], e["told_ids"] = (f["kind"], f["side"]), {tm: frozenset(a for a in f["ids"][tm] if a in now) for tm in self.st.teams}
            eps.append(e)
        return eps

    def _split_candidates(self):
        """{(player, second): "split" or "defence"}: who the split's own reading (`jobs.split_plays`) counts on each split and its defence before anybody is given
        to one fight (R-519). Read once, with `fight_side` silent, so that the numbers of the main fight and the splits are asked the same question about the
        same players."""
        if getattr(self, "_cands", None) is None:
            self._cands = {}
            if self.hall is not None:
                import jobs
                self._side_off = True
                try: jobs.split_plays(self, jobs._K(self))
                finally: self._side_off = False
                def take():
                    n = len(self._cands)
                    for sp in getattr(self, "_split_at", None) or []:
                        for t, (s_, d_) in sp["at"].items():
                            for a in s_: self._cands.setdefault((a, t), "split")
                            for b in d_: self._cands.setdefault((b, t), "defence")
                    self._split_at = []
                    return len(self._cands) > n
                take()
                # ... and asked again of the reading it gives. With players given to one fight the split's reading counts others than its silent pass did: a
                # player left as the last of a split when the rest are given to the main fight is on it for as long as he stands there (TFS v DMG 22:10 to
                # 23:10: DMG's Mesmer, a candidate for 8 s, was told as a lone split with eight defenders for a minute while the main fight counted them
                # all, twelve of the self-check's twenty). The question of R-519 has to arise for every player both readings count in the end, so the
                # splits are read again with the sides given and whoever they count then is a candidate too, until nobody new is counted (twice at most)
                for _ in range(2):
                    self._nums = None
                    self._numbers()
                    jobs.split_plays(self, jobs._K(self))
                    more = take()
                    self._nums = None
                    if not more: break
            self._cands_done = True                          # the numbers by the fight are read only from here (`_numbers`, `common.NUMBERS_BY_FIGHT`)
        return self._cands

    def fight_side(self, a, t):
        """Which fight a player was given to at second t where the main fight and a split's fight stood within reach of one another (R-519; read in `_numbers`):
        "main", "split", or None where the question did not arise."""
        if getattr(self, "_side_off", False): return None
        self._numbers()
        return self._side.get((a, int(t) - int(t) % SPLIT_STEP))

    # ---- 2.5 scenario
    def _state(self, tm, t):
        """The continuous state that rides along with a scenario (for similar cases, 2.10)."""
        st, foe = self.st, 3 - tm
        # a cap is recorded to the tenth of a second and a position is read on the whole second: the stand at second t is its holder once a cap recorded within that
        # second has landed (2026-11-19, the timing ladder: read at our own cap, 717 positions said they held the stand we had just taken, with their boost clock)
        owner, since = st.stand_owner(t + 0.999)
        s = {"stand": "own" if owner == tm else "enemy" if owner == foe else "nobody",
             "boost_in": round(BOOST_EVERY - max(t - since, 0) % BOOST_EVERY) if owner else None,
             "alive": [sum(self.AL[a][t] for a in st.players[k]) for k in (tm, foe)],
             "main": [len([a for a in self.main_team(k, t) if self.AL[a][t]]) for k in (tm, foe)],
             "own_flag": any(self.carrying(a, t) for a in st.players[tm]),
             "enemy_flag": any(self.carrying(a, t) for a in st.players[foe]),
             "res_in": round(st.next_res(t) - t), "footmen": self.footmen_alive(tm, t),
             "enemy_boost": self.boost_worth(foe, t), "own_boost": self.boost_worth(tm, t)}
        nd = self._npc_deaths()                          # the NPCs each team has lost so far, [pit NPCs, footmen], own then enemy: part of the position a call is made from (similar cases, and the price of a result)
        s["npcs_lost"] = [[sum(1 for u, k2, kd in nd if k2 == k and u <= t and kd in ("knight", "archer", "bodyguard")), sum(1 for u, k2, kd in nd if k2 == k and u <= t and kd == "footman")] for k in (tm, foe)]
        s["flag_lead"] = self.lead_value(tm, t, cap=True)          # in flags, the tally of R-408 (None on a hall whose walks cannot be read), with the cap of its own second as the stand above
        s["lead_band"] = self.lead_at(tm, t, cap=True)             # his bands: None under half a flag, "half a flag", "a flag" ...
        return s

    def _ladder(self, tm, kind, side):
        """A place as a step on a team's ladder (R-341's places): own pit 4 ... the stand 0 ... enemy pit -4."""
        own = self.st.side.get(tm)
        k = {"pit": 4, "base": 3, "front door": 2, "back door": 2, "front footies": 1, "back footies": 1}.get(kind, 0)
        return k if side == own else -k

    def _dead(self, a, t):
        """Dead at second t by the record: not alive there, and a death of his is recorded in that spell (or up to 2 s before it, the readings being a second
        apart). A player who reads 0% health for a moment and lives has not died. After the result the record's deaths are the end's and are not kept, so
        a player who is down then is dead."""
        if getattr(self, "_down", None) is None: self._down = {}
        if a not in self._down:
            AL, v, on = self.AL[a], 0, set()
            while v < len(AL):
                if AL[v]: v += 1; continue
                w = v
                while w < len(AL) and not AL[w]: w += 1
                if w > self.over or self.P[a][v] is None or any(v - 2 <= td < w for td in self.st.death_times.get(a, [])): on.update(range(v, w))
                v = w
            self._down[a] = on
        return t in self._down[a]

    def _running(self, a, tm, t):
        """Is he his team's runner at second t: its flagger there by the stored fact (`flagger_seconds`: carrying, going back for a flag, or waiting for it at the
        spawn), on a pickup that was a run; or walking back to his team from his cap (`walk_backs`, R-1231), and not staying to hold the stand against their flag
        (`stand_holds`, R-1233). Where he stands is not asked (a man who defends his pit
        beside the flag spawn is no runner). One who goes off to a split or a defence after his cap is walking back no more, from the first reading that the
        split's own reading counts him there (`_split_candidates`). Two at once may be."""
        x = self.flagger_seconds()[tm].get(int(t), {}).get(a)
        if x is not None: return self._no_run(a, x[1]) is None
        w = next((w for w in self._after_caps()[0] if w["who"] == a and w["t0"] < t < w["t1"]), None)
        return w is not None and self._hold_of(w) is None and not self._on_split(a, w["t0"], t)

    def _on_split(self, a, t0, t):
        """Has the split's own reading counted him on a split or a defence from t0 up to t (`_split_candidates`)?"""
        return any((a, u) in (self._cands or {}) for u in range(t0 + t0 % SPLIT_STEP, int(t) + 1, SPLIT_STEP))

    def _holding(self, a, t):
        """Is he holding the stand against their flag at second t (`stand_holds`, R-1233)? No longer once the split's own reading has him, as with a walk back."""
        h = next((h for h in self._after_caps()[1].values() if h["who"] == a and h["t0"] < t < h["t1"]), None)
        return h is not None and self._hold_of(h) is not None and not self._on_split(a, h["t0"], t)

    def walk_backs(self):
        """The walk back of every runner from his cap (`_after_caps`), but for one who stayed to hold the stand against their flag (`stand_holds`): he walks nowhere."""
        return [w for w in self._after_caps()[0] if self._hold_of(w) is None]

    def stand_holds(self):
        """Every runner who capped and stayed to hold the stand against their flag (R-1233: "A player who has finished running the flag is not creating a player disadvantage
        due to the flag run"; Men v OG 1:16, OG's Dervish): the first fight he is counted in after his cap has no team mate of his in it and has their flag's carrier.
        [{"team", "who", "t0": the second the flag left his hand, "against": their carrier, "met": the second that fight begins, "t1": the first of their cap, that
        fight's end, his death and his next pickup}]. One whom the split's own reading has before they meet went to that split, and holds no stand."""
        return [h for h in map(self._hold_of, self._after_caps()[0]) if h is not None]

    def _hold_of(self, w):
        h = self._after_caps()[1].get((w["who"], w["t0"]))
        return None if h is None or self._on_split(w["who"], w["t0"], h["met"]) else h

    def _after_caps(self):
        """The walk back of every runner from his cap (R-1231): [{"team", "who", "t0": the second the flag left his hand, "t1": the second he is back}]. He is back
        when he is next counted in a fight (R-360, "seconds away from the fight"; counted as in the numbers, `visits`) with a team mate in it: a duel of his own is not being back (Book v Crew 21:34). It ends
        too at his death, at his next pickup and at the end of the match. A pickup that was no run has none (`_no_run`).
        With the fight leaves switch (`common.FIGHT_LEAVES`): he is back too when he is back with his team (R-1231, "until he is back with his team"): from
        when he comes within casting range of a team mate and stays there JOIN_S (`with_team`), in a fight or not. A capper who comes to his team and turns
        from there to another fight is no longer walking back from his cap, though he never counted in their fight (Apes v cope 13:08, cope's Necromancer:
        with his team at Apes's pit to 13:18, then home to defend his own pit)."""
        if getattr(self, "_wbk", None) is not None: return self._wbk
        out, holds, last = [], {}, min(int(self.over), self.T)
        times, inn, fl = list(range(0, self.T + 1, SPLIT_STEP)), {}, self.flagger_seconds()
        def counted(a, mates=2):
            if (a, mates) not in inn:
                tm = self.m.team(a)
                at = [next((g for g in self.fights(t) if g["n"][tm] >= mates and g["n"][3 - tm] and a in g["ids"][tm]), None) for t in times]      # with a team mate in it: a duel of his own is not his team's fight (`mates` 1: any fight, that duel too)
                inn[a, mates] = self.visits(times, [g is not None for g in at], [g is not None and self.engaged_in(a, g["ids"][1] | g["ids"][2], t) for g, t in zip(at, times)], self.st.death_times.get(a, []))
            return inn[a, mates]
        def with_team(a):
            """The readings he is back with his team: within casting range of a team mate himself (CAST_R, by `_reach`, R-1110's own link), for JOIN_S, one
            gap of FIGHT_HOLD_S allowed, from his arrival (R-350, the test of joining, by `visits`). A chain through an enemy is not being with his team
            (OG v cope 9:56: OG's Ranger, 3,000 from every team mate, duelling cope's Ritualist), nor is passing a team mate (hold v BcS 2:52: BcS's
            Ritualist within casting range of his Hammer for one reading on his walk home for the next flag). The stay must begin after the flag has left
            his hand: team mates beside him at the cap whom he leaves are not his team reached (Men v hold 8:06: Men's Ritualist leaves the AoB Derv and
            Mesmer at the stand and walks alone to the fight at hold's back door, there at 8:38)."""
            tm = self.m.team(a)
            near = [bool(self.AL[a][t] and self.P[a][t]) and any(b != a and self.m.team(b) == tm and self.AL[b][t] and self.P[b][t] and self._reach(self.P[a][t], self.P[b][t]) < CAST_R for b in self.m.PL) for t in times]
            return self.visits(times, near, near, self.st.death_times.get(a, []))
        def stays(a, tm, t0):
            """His first fight after the cap, where he is alone in it and their flag's carrier is in it: the hold."""
            V = counted(a, 1)
            i = next((i for i, t in enumerate(times) if V[i] and t > t0), None)
            if i is None: return None
            j = next((k for k in range(i, len(times)) if not V[k]), len(times)) - 1
            for k in range(i, j + 1):                        # the fight as long as no team mate is in it
                g = next((g for g in self.fights(times[k]) if a in g["ids"][tm]), None)
                if g is None: continue
                if g["n"][tm] > 1: return None
                b = next((b for b in sorted(g["ids"][3 - tm]) if fl[3 - tm].get(times[k], {}).get(b, ("",))[0] == "carrying"), None)
                if b is not None: return {"against": b, "met": times[i], "ends": times[j]}
            return None
        for L in self.flag_lives():
            if L["how"] != "captured": continue
            c = L["carries"][-1]; a, t0 = c[0], int(self.carry_to(c, [L]))
            if t0 < 0 or t0 >= last or self._no_run(a, c[1]) is not None: continue
            W = with_team(a) if common.FIGHT_LEAVES else []
            ends = ([(int(td), 0, "died") for td in self.st.death_times.get(a, ()) if td >= t0 - 2] + [(int(p), 1, "next pickup") for p in self.pick.get(a, ()) if p > t0]
                    + [(t, 2, "back in a fight") for t, v in zip(times, counted(a)) if v and t > t0][:1] + [(last, 3, "match over")]
                    + ([(times[i], 2, "back in a fight") for i, v in enumerate(W) if v and (i == 0 or not W[i - 1]) and t0 < times[i] < last][:1] if common.FIGHT_LEAVES else []))      # the first of them; where two fall on one second, in this order
            t1, _, how = min(ends)
            if t1 <= t0: continue
            out.append({"team": L["team"], "who": a, "t0": t0, "t1": t1, "how": how, "cap": L["end"]})
            h = stays(a, L["team"], t0)
            if h is None: continue
            end = min([last, h.pop("ends")] + [int(td) for td in self.st.death_times.get(a, ()) if td >= t0 - 2] + [int(p) for p in self.pick.get(a, ()) if p > t0]
                      + [math.ceil(x["end"]) for x in self.flag_lives() if x["team"] != L["team"] and x["how"] == "captured" and x["end"] > t0])
            if end > h["met"]: holds[a, t0] = dict(out[-1], **h, t1=end)
        self._wbk = (out, holds)
        return self._wbk

    def keep_walk_backs(self, lives):
        """When each flag's runner was back with his team, kept on the flag's own record (`jobs.flag_hands`, "lives"): "walk_back" {"who", "t0": the second the flag
        left his hand, "t1": the second the walk ends, "how": "back in a fight" (with a team mate in it), "died", "next pickup", "match over", or "on a split" or
        "on a defence" where the split's own reading has him first (`_split_candidates`, as `_running` ends it)}, from `walk_backs` as it stands; None for a flag
        not captured, one capped by a pickup that was no run, and a walk that ends on the second of the cap. One who stayed to hold the stand has "stand_hold"
        {"who", "t0", "t1"} and no walk back (R-1233). The flag's own times do not move. Read by nothing (R-496)."""
        R, rows = self.m.roles, {}
        for w in self._after_caps()[0]:
            h, r = self._hold_of(w), {"who": R[w["who"]], "t0": w["t0"], "t1": w["t1"], "how": w["how"]}
            if h is not None: rows[w["team"], round(w["cap"], 1)] = {"stand_hold": {"who": R[h["who"]], "t0": h["t0"], "t1": h["t1"]}}; continue
            u = next((u for u in range(w["t0"] + w["t0"] % SPLIT_STEP, w["t1"], SPLIT_STEP) if (w["who"], u) in (self._cands or {})), None)
            if u is not None: r.update(t1=u, how={"split": "on a split", "defence": "on a defence"}[self._cands[w["who"], u]])
            if r["t1"] > r["t0"]: rows[w["team"], round(w["cap"], 1)] = {"walk_back": r}
        for x in lives: x.update(dict({"walk_back": None, "stand_hold": None}, **(rows.pop((x["tm"], x["end"]), {}) if x["how"] == "captured" else {})))
        if rows: raise RuntimeError(f"STOPPED (R-460): a runner's walk back or hold with no flag record to keep it on: {rows}")

    def fight_by_step(self):
        """Which fight each player is counted in, every SPLIT_STEP seconds: {"step", "players": {team: {player: [[t0, t1, fight] or [t0, t1, fight, "split"]]}}},
        both readings counted; no row, no fight. A fight is a followed one (`_followed`, the groups of `fights` that hold both teams) under its number, the same
        number for as long as it goes on. He counts in it from when he engages to when he last does, by the test of the numbers (`engaged_in`, `visits`), asked of
        each fight apart; a gap inside one visit is his, unless he is counted in another fight then. "split": the main fight and a split's fight stand within reach of
        one another under one number, and he is given to the split's (`fight_side`, R-519), so he is in one fight only. Who left a fight and when is the end of his
        row while others' rows in it go on; a death is in `series`. A stored fact, read by nothing (R-496)."""
        import common
        if not common.FIGHT_BUILD: return None               # no followed fights to number
        fol, times, out = self._followed(), list(range(0, self.T + 1, SPLIT_STEP)), {self.m.tag[tm]: {} for tm in self.st.teams}
        grp = {}
        for t in times:
            for a, f in fol[t].items(): grp.setdefault((f, t), set()).add(a)
        for a in self.m.PL:
            at, inn, V = [fol[t].get(a) for t in times], [None] * len(times), {}
            for f in sorted({f for f in at if f is not None}):
                V[f] = self.visits(times, [x == f for x in at], [x == f and self.engaged_in(a, grp[f, t], t) for x, t in zip(at, times)], self.st.death_times.get(a, []))
            for i, f in enumerate(at):
                if f is not None and V[f][i]: inn[i] = f
            for i in range(1, len(times)):                   # a gap inside a visit goes with the fight he was counted in before it
                if inn[i] is None and inn[i - 1] is not None and V[inn[i - 1]][i]: inn[i] = inn[i - 1]
            rows = []
            for t, f in zip(times, inn):
                if f is None: continue
                k = [f, "split"] if self.fight_side(a, t) == "split" else [f]
                if rows and rows[-1][1] == t - SPLIT_STEP and rows[-1][2:] == k: rows[-1][1] = t
                else: rows.append([t, t] + k)
            out[self.m.tag[self.m.team(a)]][self.m.roles[a]] = rows
        return {"step": SPLIT_STEP, "players": out}

    def stand_held(self, plays):
        """`stand_holds` as kept on the match, names for agents. Where a told play already says their runner was met there (a push on their flagger by this man, the
        meeting inside it), "told_by" is its start; else "met_s" is for how long their runner was met, from the meeting to the end of the hold."""
        R, rows = self.m.roles, []
        for h in self.stand_holds():
            p = next((p for p in plays if p["play"] == "push flagger" and p["tm"] == h["team"] and R[h["who"]] in p["who"] and p["t0"] < h["t1"] and p["t1"] > h["met"]
                      and any(r[0] == R[h["against"]] for r in p["pushes"])), None)
            rows.append({"team": self.m.tag[h["team"]], "who": R[h["who"]], "against": R[h["against"]], "t0": h["t0"], "met": h["met"], "t1": h["t1"],
                         **({"told_by": p["t0"]} if p else {"met_s": h["t1"] - h["met"]})})
        return rows

    def _short_because(self, short, fight_ids, t, coming=None):
        """Why the side that is down on numbers in a fight is short at second t: its players not counted in the fight, by where they are (dead, running
        a flag, on their way, split elsewhere). With `coming`, on their way are those of them alone (`_coming`)."""
        why = collections.Counter()
        for a in self.st.players[short]:
            if a in fight_ids: continue
            if self._dead(a, t): why["kills"] += 1
            elif self._running(a, short, t): why["runner away"] += 1
            elif self._holding(a, t): why["holding the stand"] += 1                 # R-1233: his run is over; he stays against their flag, and is set against their runner (`_at_flag`)
            elif self._deep(a, t - t % SPLIT_STEP) is None and self.moving(a, t) and (coming is None or a in coming): why["on the way"] += 1                 # R-488: in neither fight, changing position (walking back from the base res, crossing the map)
            else: why["split elsewhere"] += 1
        return why

    @staticmethod
    def _at_flag(why):
        """How many of `_short_because`'s players are counted back as at the flag: the runners away, and the men who hold the stand against the other team's runner, who is
        counted back on his own side, one for one (R-1228, R-1230, R-1233)."""
        return why["runner away"] + why["holding the stand"]

    def _short_why(self, short, fight_ids, t):
        """`_short_because` at one second, with the reason that is the most of them, kills first: where a stretch from kills starts (`_numbers`). What a row is told
        with is read over each count's seconds instead (`_count_why`)."""
        why = self._short_because(short, fight_ids, t)
        return why, "wipe" if len(fight_ids) <= 2 and why["kills"] >= 5 else max(("kills", "runner away", "split elsewhere", "on the way"), key=lambda k: (self._at_flag(why) if k == "runner away" else why[k], k == "kills", k == "runner away", k == "split elsewhere"))

    def _count_why(self, e, at, n=None, death=False, opens=False):
        """Why the short side is short over one count of a numbers difference, told with the numbers `n` and standing for the seconds `at`: (the reason, the
        players away for each reason on an average reading, whether its runners are the whole difference). The reason is read where the numbers were `n`: a short
        count that is not told, and that this one stands through, says nothing of why this one was (Dz v Team 6:28, "from kills": 7 v 6 a player dead, then 7 v 5
        and 7 v 4 as others left). A count made by the death of one of its own is from kills (hook v hold 20:00: "it's a 5v6
        fight where hook takes 5 deaths"). Any other has the reason that kept the most of its players away for the longest, over every one of
        those readings. A runner's absence is the flag decision's (R-431): he is the reason only where the side's runners are the whole difference, that is where, with both
        teams' runners counted back in (R-1230: a runner out on each side cancels; Dz v Crew 10:38, NwAy v Men 8:18), it is not short for most of those readings (or where nobody else is away), and as many of its players run as are split or on their way; a
        player dead beside him is a kill's. A wipe is how a stretch opens (`opens`), not a count inside it."""
        foe, tot, wiped, level, own = 3 - e["adv"], collections.Counter(), 0, 0, 0
        for u in at:
            ids = frozenset(a for a in e["at"][u] if self.m.team(a) == foe)
            why = self._short_because(foe, ids, u)
            if n is None or n[foe - 1] == len(ids) and sum(n) == len(e["at"][u]): tot.update(why); own += 1
            wiped += len(ids) <= 2 and why["kills"] >= 5
            up = self._short_because(e["adv"], frozenset(a for a in e["at"][u] if self.m.team(a) == e["adv"]), u)      # R-1230: both teams' runners counted back, as `_runners_only`
            level += len(e["at"][u]) - 2 * len(ids) <= self._at_flag(why) - self._at_flag(up)
        runners = level * 2 > len(at)
        whole = {k: int(v / own + 0.5) for k, v in tot.items()}      # in players: one reading more or fewer of a man does not turn a runner and a split, one each, into the other
        rest = [k for k in ("kills", "split elsewhere", "on the way") if tot[k]]
        flag = int(self._at_flag(tot) / own + 0.5) if own else 0
        if opens and wiped * 2 > len(at): src = "wipe"
        elif death: src = "kills"
        elif not rest or (runners and flag >= max(whole[k] for k in rest) and flag > whole.get("kills", 0)): src = "runner away"
        else: src = max(rest, key=lambda k: (tot[k], k == "kills", k == "split elsewhere"))
        return src, {k: v for k, v in whole.items() if v}, runners and not death

    def _coming(self, e, U):
        """Who comes to this fight over the readings `U` of a count: the players away from it and alive who are nearer to its middle at the reading after their last one away
        than at their first. "On their way to it" is said of them alone: a man in neither fight who moves and gets no nearer is split elsewhere (hold v Men 6:38,
        hold's Ranger; TFS v 옷옷옷옷 0:20, TFS's AoB Derv and Ritualist). Nearer or not, with no distance or speed as a figure; asked for the words alone."""
        out = set()
        for a in (a for tm in (1, 2) for a in self.st.players[tm]):
            V = [u for u in U if a not in e["at"][u] and self.AL[a][u] and self.P[a][u]]
            if not V: continue
            def far(u, ids):                             # how far he stands from the middle of those counted in the fight
                q = [self.P[b][u] for b in ids if self.P[b][u]]
                return d(self.P[a][u], (sum(x[0] for x in q) / len(q), sum(x[1] for x in q) / len(q))) if q and self.P[a][u] else None
            w = min(V[-1] + SPLIT_STEP, self.T)
            x, y = far(V[0], e["at"][V[0]]), far(w, [b for b in e["at"].get(w, e["at"][V[-1]]) if b != a])
            if x is not None and y is not None and y < x: out.add(a)
        return out

    def _left_over(self, e, u, coming):
        """(The short side's men away, the other side's, what is left of the short side's) at reading `u`, each by reason (`_short_because`). R-1228: "both teams' men away
        are set against each other, and what is left over gives the reason". Both teams' runners are set apart first (R-431, R-1230), then dead against dead, split
        against split, on the way against on the way, and last split against on the way. One on the way who does not come (`coming`, `_coming`) is split elsewhere."""
        foe, ids = 3 - e["adv"], e["at"][u]
        a, b = (self._short_because(tm, frozenset(q for q in ids if self.m.team(q) == tm), u, coming) for tm in (foe, e["adv"]))
        A, B = (collections.Counter({k: v for k, v in q.items() if k != "runner away"}) for q in (a, b))
        A["holding the stand"] -= min(A["holding the stand"], b["runner away"])      # he holds the stand against their runner: one for one (R-1233)
        for x, y in (("kills", "kills"), ("split elsewhere", "split elsewhere"), ("on the way", "on the way"), ("split elsewhere", "on the way"), ("on the way", "split elsewhere")):
            k = min(A[x], B[y]); A[x] -= k; B[y] -= k
        return a, b, +A

    def _reasons_told(self, e):
        """The reason each count of a numbers difference is told with, by R-1228: what is left when both teams' men away are set against each other (`_left_over`), the most
        of it, and both where two are left alike (Men v NwAy 4:36: one from the split and one from the kill); a kill that is left is said even where more others are, as most of the count's readings have it, read where the
        numbers were the count's own. A death that opens the row is among its reasons, and one inside the row says kills alone (hook v hold 20:04). Where nothing but runners
        is left, a runner away. A wipe stays a wipe. Sets each count's "reasons", "why" (the first of them: the job is its), "because_up" (the other side's men away) and
        "left" (both on an average reading), and e["cut_why"]: the first count's reason as `_count_why` reads it, from the short side alone, which what is told, and for
        how long it is judged, goes on asking (`jobs.numbers_plays`): the words move no start, end or count (batch read 30).
        Where the left-over reason changes while the numbers stay, the reason told changes at that second, as a count does (batch read 37, reading R; his word of
        18 Dec on hook v hold 20:04): a count's readings are taken in order as runs of one reason, steadied by JOIN_S as `_counts_told` steadies counts (R-488,
        R-1111): a run under JOIN_S is stood through by the one before, and a first one with none before it is left out. A run is measured from where its reason
        began in the row, not in the count (hdm v hook 9:44: hook's Dervish dead since 8:40, the kill run 12 s). A killed player up at a res is a kill no more
        (R-552, his mark f1-5317-5). The first told run is the count's "reasons"; each later one is stored in c["then"] ({"from", "reasons"}) and told "then from
        m:ss". "why", which the call and its job are made by, stays the most of the count's readings: the words move no job. Where no run reaches JOIN_S the count
        keeps the most of its readings."""
        C, order = e["counts"], ("kills", "split elsewhere", "on the way")
        e["cut_why"] = C[0]["why"]
        key = lambda r: tuple(k for k in order if r[2][k] and (k == "kills" or r[2][k] == max(r[2][q] for q in order)))
        hist = []                                        # (second, reason) of every reading of the row read so far, in order; None where it says nothing (stood through)
        pre = [u for u in sorted(e["at"]) if u < C[0]["from"]]      # the row's readings before its first told count: where a reason began, read from the row
        if pre:
            near0 = self._coming(e, pre)
            hist += [(u, key(self._left_over(e, u, near0)) or None) for u in pre]
        for i, c in enumerate(C):
            end = C[i + 1]["from"] if i + 1 < len(C) else e["last"] + 1
            U = [u for u in sorted(e["at"]) if c["from"] <= u < end]
            near = self._coming(e, U)
            own = [u for u in U if tuple(sum(1 for a in e["at"][u] if self.m.team(a) == tm) for tm in (1, 2)) == tuple(c["n"])] or U
            L = {u: self._left_over(e, u, near) for u in own}
            R = [L[u] for u in own]
            av = lambda j: {k: int(v / len(R) + 0.5) for k, v in sum((r[j] for r in R), collections.Counter()).items() if int(v / len(R) + 0.5)}
            c["because_up"], c["left"] = av(1), av(2)
            before = list(hist)
            hist += [(u, (key(L[u]) or None) if u in L else None) for u in U]
            if c["why"] == "wipe": c["reasons"] = ["wipe"]; continue
            tops = collections.Counter(key(r) for r in R)
            runner_most = tops[()] * 2 > len(R)
            if not runner_most: del tops[()]      # nothing but runners only where that is most of its readings, as a count is left to the flag run (`_runners_only`)
            top = max(tops, key=lambda q: (tops[q], "kills" in q, len(q)))
            runs = []                                    # the count's readings in order as runs of one reason; a reading not at the count's numbers says nothing and is stood through
            if not runner_most:
                for u in U:
                    if u not in L: continue
                    k = key(L[u])                        # () where nothing is left but runners: the flag run's reason (R-1230), a run of its own, so that the reason before it ends there (job M2 (b), hdm v One 8:00)
                    if runs and runs[-1]["k"] == k: continue
                    if not runs and not k: continue      # a count is not opened by its runners: its first reason is the first that is not theirs, as before
                    runs.append({"k": k, "from": u})
            dead_made = c["death"] and c["cut_own"]
            def back(k):                                 # how long reason k had stood in the row when this count began (measured from the row)
                t0 = c["from"]
                for u, q in reversed(before):
                    if q is None: continue
                    if q != k: break
                    t0 = u
                return c["from"] - t0
            def span(j):
                return (runs[j + 1]["from"] if j + 1 < len(runs) else end) - (c["from"] if j == 0 else runs[j]["from"]) + (back(runs[j]["k"]) if j == 0 else 0)
            reached = any(span(j) >= JOIN_S for j in range(len(runs)))
            while len(runs) > 1:
                short = [j for j in range(len(runs)) if span(j) < JOIN_S and not (j == 0 and dead_made)]
                if not short: break
                j = min(short, key=span)
                del runs[j]                              # stood through by the one before (it runs on to the next); a first one is left out
                k = 0
                while k + 1 < len(runs):
                    if runs[k]["k"] == runs[k + 1]["k"]: del runs[k + 1]
                    else: k += 1
            def finish(top):
                if dead_made: return ("kills",) + (tuple(k for k in top if k != "kills") if i == 0 else ())
                if not top and sum(1 for r in R if r[2]["holding the stand"]) * 2 > len(R): return ("holding the stand",)      # nobody left but a man at the stand whose runner is not away
                if not top: return ("runner away",) if any(r[0]["runner away"] for r in R) else (c["why"],)
                return top
            most = finish(top)                           # the most of its readings: "why", which the call and its job are made by, as before (the words move no job; job K3)
            top = finish(runs[0]["k"]) if runs and reached else most
            c["reasons"], c["why"] = list(top), most[0]
            def flagword(j):                             # a run with nothing left but the flag's men: a man at the stand where most of its readings have one, else a runner away (as `finish`)
                to = runs[j + 1]["from"] if j + 1 < len(runs) else end
                Q = [L[u] for u in own if runs[j]["from"] <= u < to]
                return ["holding the stand"] if Q and sum(1 for r in Q if r[2]["holding the stand"]) * 2 > len(Q) else ["runner away"]
            then = [{"from": r["from"], "reasons": list(r["k"]) or flagword(j + 1)} for j, r in enumerate(runs[1:])] if reached else []
            if then and then[0]["reasons"] == c["reasons"]: then = then[1:]      # the death's own word already says it
            if then: c["then"] = then

    def _runners_only(self, e, i):
        """Is count `i` of a numbers difference only runners being away (R-1230, R-431): with both teams' runners counted back the side up is up no more, for most
        of the count's readings (the "most" of `_count_why`), read where the numbers were the count's own."""
        c, end = e["counts"][i], e["counts"][i + 1]["from"] if i + 1 < len(e["counts"]) else e["last"] + 1
        rows = []
        for u, ids in e["at"].items():
            if not c["from"] <= u < end: continue
            n = {tm: sum(1 for a in ids if self.m.team(a) == tm) for tm in self.st.teams}
            back = {tm: n[tm] + self._at_flag(self._short_because(tm, ids, u)) for tm in n}
            rows.append(((n[1], n[2]) == tuple(c["n"]), back[e["adv"]] <= back[3 - e["adv"]]))
        own = [lev for same, lev in rows if same] or [lev for _, lev in rows]
        return sum(own) * 2 > len(own)

    def _fallen(self, was, now, u):
        """The sides whose number fell at reading `u`, from the players counted before (`was`) to those counted now, by the death of a player counted there."""
        size = lambda ids, tm: sum(1 for a in ids if self.m.team(a) == tm)
        return {self.m.team(a) for a in was - now if self._dead(a, u) and size(now, self.m.team(a)) < size(was, self.m.team(a))}

    def _counts_told(self, e, closes=True):
        """The numbers a stretch is told with (`_numbers`), in order: {"n": the count, team 1 first, "from": the second it begins, "readings": how many it has,
        "death": made by a death, "why": why the short side is short over its seconds, "because" and "runners": `_count_why`}. Numbers are read fluidly (R-488): a
        count that lasts under JOIN_S because players come and go is not told ("the team that is up for 3 s doesn't have time to do anything with that player
        advantage anyway"); the numbers before it stand through it, and the first count, with none before it, is left out with its second. A count made by a death
        is told however short it is ("Numbers from a kill are untouched", R-585): since the fight's reading before it, a player counted there, on a side whose
        number fell, has died (by the record, `_dead`). A stretch that opens on a wipe opens with the wipe's count, the one it had for longest while the side was
        wiped: the players up who come and go over a wiped team are no other numbers.
        With `closes` off, a death that makes the last count is told by the stretch after this one, and not here.
        Sets e["clear"]: a count that held JOIN_S is in it (numbers that never did gave nobody anything to decide)."""
        runs, was, foe = [], e["was"], 3 - e["adv"]
        for i, c in enumerate(e["ns"]):
            if c is None: continue                       # a level reading inside the stretch (shorter than a moment)
            u = e["start"] + i * SPLIT_STEP; now = e["at"][u]
            if runs and runs[-1]["n"] == c: runs[-1]["at"].append(u)
            else:
                fell = self._fallen(was, now, u)
                runs.append({"n": c, "from": u, "at": [u], "death": bool(fell), "own": foe in fell})
            was = now
        lasting = JOIN_S // SPLIT_STEP
        if not closes and len(runs[-1]["at"]) < lasting: runs[-1].update(death=False, own=False)
        e["clear"] = any(len(r["at"]) >= lasting for r in runs)
        opens = 0                                        # the counts the stretch opens with while the short side is wiped
        while opens < len(runs) and self._count_why(e, runs[opens]["at"], opens=True)[0] == "wipe": opens += 1
        if opens:
            k = max(range(opens), key=lambda i: len(runs[i]["at"]))
            runs[:opens] = [dict(runs[k], at=[u for r in runs[k:opens] for u in r["at"]], wipe=True)]
        while len(runs) > 1:
            short = [i for i, r in enumerate(runs) if len(r["at"]) + (e.get("stood", 0) if r["from"] == e["start"] else 0) < lasting and not r["death"] and not r.get("wipe")]      # `stood`: the readings a split's had of the first count (job B4)
            if not short: break
            i = min(short, key=lambda i: len(runs[i]["at"]))
            if i: runs[i - 1]["at"] += runs[i]["at"]
            del runs[i]
            k = 0
            while k + 1 < len(runs):
                if runs[k]["n"] == runs[k + 1]["n"]: runs[k]["at"] += runs[k + 1]["at"]; del runs[k + 1]
                else: k += 1
        out = []
        for r in runs:
            src, because, runners = self._count_why(e, r["at"], r["n"], r["own"], bool(r.get("wipe")))
            if src == "kills" and not r["own"] and out and out[-1]["why"] == "wipe": src = "wipe"      # no new death made it: the same wipe
            out.append({"n": r["n"], "from": r["from"], "readings": len(r["at"]), "death": r["death"], "why": src, "because": because, "runners": runners, "cut_own": r["own"]})
        e["why"] = self._count_why(e, sorted(e["at"]))[0]      # ... and over the whole difference
        return out

    def scenario(self, x, s):
        fam, tm, t, foe = x["family"], x["tm"], x["t"], 3 - x["tm"]
        stand = {"own": "own team holds the stand", "enemy": "the enemy holds the stand", "nobody": "nobody holds the stand"}[s["stand"]]
        if fam == 1:
            kind = next(k for k in ("enemy_run", "boost", "own_flag") if k in x["triggers"])
            return {"key": f"{kind}|{s['stand']}", "label": f"{TRIGGER_WORDS[kind].capitalize()}; {stand}",
                    "parts": {"trigger": kind, "stand": s["stand"], "lead": s.get("flag_lead")}}
        if fam == 2 and "split stand-off" in x["triggers"]:
            r = x["refs"][0]; n = len(r["who"][foe])
            return {"key": f"{min(n, 4)}|home", "label": f"An enemy group of {n} stands off with {len(r['who'][tm])} of ours ({r['place']})",
                    "parts": {"size": n, "home": len(r["who"][tm]), "split_has_monk": any("Monk" in w for w in r["who"][foe]), "split": r["who"][foe], "way": None, "grows": False}}
        if fam == 2:
            g = x["refs"][0]
            ids = [a for a, q in zip(g["ids"], g["members"]) if q["from"] <= t + SPLIT_STEP]
            n = len(ids) or 1
            home = [a for a in self.st.players[tm] if self.AL[a][t] and self.place_at(a, t)[1] == self.st.side.get(tm) and self.place_at(a, t)[0] in ("pit", "base", "front door", "back door", "front footies", "back footies")]
            size = {1: "a solo split", 2: "a two-player split", 3: "a three-player split"}.get(n, "a split of four or more")
            healer = any(self.m.A[a].get("p") == "Monk" for a in ids)
            hk = "home" if home else "empty"
            grow = "split grows" in x["triggers"]
            head = {"split grows": f"The enemy split grows to {n}", "split changes door": f"The enemy split ({n}) changes door", "split divides": f"The enemy split ({n}) divides between the doors"}.get(x["triggers"][0], f"{size.capitalize()} sets out")
            return {"key": f"{min(n, 4)}|{hk}",
                    "label": head + "; " + ({"home": f"{len(home)} at home", "empty": "nobody is home"}[hk]),
                    "parts": {"size": n, "home": len(home), "split_has_monk": healer, "split": [self.m.roles[a] for a in ids], "way": g.get("way"), "grows": grow}}
        e, side = x["refs"][0], x["triggers"][0]
        told = e["counts"]                               # the numbers it is told with and each change after that, each with its own second and its own reason (`_counts_told`)
        src = told[0]["why"]                             # the call and its job are made at the first, by the first of its reasons (`_reasons_told`)
        own = lambda c: c if tm == 1 else c[::-1]
        n = own(told[0]["n"])
        since = (f", from {int(told[0]['from']) // 60}:{int(told[0]['from']) % 60:02d}" if told[0]["from"] > e["start"] else "")      # the first count's own second, where the difference began with a count that is not told
        words = {"kills": "kills", "runner away": "a runner away", "holding the stand": "a player holding the stand", "split elsewhere": "players split elsewhere", "wipe": "a wipe", "on the way": "players on their way to it (in neither fight)"}
        both = lambda q: " and ".join(words[k] for k in q)      # both, where two are left alike (R-1228)
        from_ = lambda r: both(r["reasons"]) + "".join(f", then from {int(q['from']) // 60}:{int(q['from']) % 60:02d} from {both(q['reasons'])}" for q in r.get("then", ()))      # where the reason changes inside a count (`_reasons_told`)
        say = f"({n[0]} v {n[1]}, {self.place_words(*e['told_place'])}{since}"
        for i, r in enumerate(told[1:]):                 # the reason is said once for the counts in a row that share it (hold v Men 6:28: two minutes short with players away, then two deaths)
            then = f"{own(r['n'])[0]} v {own(r['n'])[1]} from {int(r['from']) // 60}:{int(r['from']) % 60:02d}"
            say += f"; then {then}" if r["reasons"] == told[i]["reasons"] and not told[i].get("then") else f"), from {from_(told[i])}; then ({then}"
        return {"key": f"{side}|{src}", "label": f"{self.m.tag[tm]} {'up' if side == 'up' else 'down'} on numbers in the main fight {say}), from {from_(told[-1])}",
                "parts": {"side": side, "source": src, "numbers": f"{n[0]}v{n[1]}", "short_because": told[0]["because"], "place": self.place_words(*e["told_place"]), "step": self._ladder(tm, *e["told_place"]), "clear": e["clear"],
                          "runners": all(r["runners"] for r in told), "source_whole": e["why"], "source_cut": e["cut_why"], "counts": [dict({k: v for k, v in r.items() if k != "cut_own"}, n=list(own(r["n"]))) for r in told]}}

    # ---- 2.6 the call, read from the records in the window after the trigger (never from damage or deaths)
    def _runners(self, tm, t):
        """Own players who go to run in the window: they set off for the spawn, wait there or pick up from t - 10 to
        t + READ_TO, or carry the flag at READ_FROM to READ_TO (a hand-off counts the player who takes it on)."""
        out = set()
        for r in self.run_starts():                      # the serious carriers of each flag carried in the window: a hand-off counts the player who takes it on (golden Book v One 9:16), a brief pickup handed on does not (hdm v One 17:24)
            if r["tm"] != tm: continue
            if self.not_run(r): continue                      # only brought up with the team (R-505)
            if self.not_run_first(r) and t + READ_TO < r["chain"]: continue      # ... or not yet taken up again by the player who runs it
            if t - 10 <= self._went_to_run(r) <= t + READ_TO and not self._held_first(r): out.add(r["runner"])      # (a pickup held at home sends nobody, R-576)
            out |= {a for a, s0, e0 in ((c[0], c[1], self.carry_to(c)) for c in r["carries"]) if a in r["serious"] and not self.held_at(a, max(s0, 0)) and s0 <= t + READ_TO and e0 >= t - 10 and (s0 >= t - 10 or self.carrying(a, min(t + READ_FROM, self.T)) or (r.get("how") == "captured" and a == r["runner"] and e0 >= t))}
        return out

    def brought_up(self, r, upto=None):
        """Is this flag only brought up with the team (R-505)? Denning: "someone from mainteam (when they are already in base) bringing up a flag part way to
        frontdoor with no intention of capping the flag. Mainteam is going to go frontdoor anyway, so they may as well bring a flag up a bit ... They don't send
        anyone back for flag and the mainteam is not in any fight. So they don't lose anything". Nobody is missing from anywhere for it, so it is no flag run and
        the enemy has nothing to answer, unless the flag is capped or pushed for the stand. Read from the flag's carries until it first stands in the stand or
        greater stand area:
          at its pickup the carrier and his team, all but one of it at most, stand on their own ground (base, pit, doors, footmen): a team with players out
            on the map, or half of it at the stand, has left a player back for the flag (BcS v hook 2:53, a double run);
          while it is carried, the carrier is never without his team for JOIN_S or longer (R-350): he stands with three or more of it, or he is on his own ground
            with his main team on it too. A carrier whose team has gone out ahead of him, or who is out ahead of it, is a player the team is without: a run;
          and the enemy's main team (MAIN_BIG or more) is not in his base for JOIN_S or longer meanwhile: a team held in its base is in a fight, and a player
            taking the flag out through it is a decision (Men v Crew 19:31, his mark on the boost at 19:53: one runner).
        A player who runs a flag on his way back from defending, from a base res or from a split, or who was left back for it, has his main team elsewhere: a run.
        Returns (brought up, the second it first stands in the stand or greater stand area, or None). `upto`: read only the
        carries that ended by that second (the part of a flag's life before it was put down and taken up again, `not_run_first`)."""
        k = (id(r), upto)
        if k not in self._bu:
            tm, T, own = r["tm"], self.T, self.st.side.get(r["tm"])
            def hg(a, u):
                if not (self.AL[a][u] and self.P[a][u]): return False
                kind, side = self.place_at(a, u)
                return (side == own and kind in HOME_GROUND) or self.at_home(a, u, tm)
            def team_home(a, u):
                main = [b for b in self.main_team(tm, u) if b != a and self.AL[b][u]]
                return len(main) >= 2 and sum(hg(b, u) for b in main) >= len(main) - 1
            mates = lambda a: [b for b in self.st.players[tm] if b != a]
            cs = sorted((c for c in ((c[0], c[1], self.carry_to(c)) for c in r["carries"]) if c[0] in r["serious"] and (upto is None or c[2] <= upto)), key=lambda c: c[1])
            ok, lost, held, worst, reach, first = True, 0, 0, 0, None, True
            for a, s0, e0 in cs:
                if reach is not None: break
                for u in range(max(int(s0), 0) // SPLIT_STEP * SPLIT_STEP, min(int(e0), T) + 1, SPLIT_STEP):
                    if not self.AL[a][u] or not self.P[a][u]: continue
                    if self.hall is not None and self.place_at(a, u)[0] in ("stand", "greater stand"): reach = u; break
                    home = hg(a, u) and team_home(a, u)
                    if first:                                 # "when they are already in base": the whole team bar one, not only the part the engine calls its main team
                        live = [b for b in self.st.players[tm] if b != a and self.AL[b][u]]
                        first, ok = False, home and sum(hg(b, u) for b in live) >= len(live) - 1
                    lost = 0 if home or self.with_rest(a, mates(a), u) else lost + SPLIT_STEP
                    held = held + SPLIT_STEP if len(self.in_base_of(tm, u)) >= MAIN_BIG else 0
                    worst = max(worst, lost, held)
            self._bu[k] = (bool(cs) and not first and ok and worst < JOIN_S, reach)
        return self._bu[k]

    def flag_up(self, tm, t):
        """A team's own flag brought up and kept up the field at second t: carried off its own ground, or lying where a player of the team put it down and took
        it up again later (his words on Men v hold 2:07, 2026-11-20: "men already has flag in hand at stand", the flag lying at hold's front door from 1:40 to
        2:33 beside Men's main team; a flag put down and never taken up again may have gone back to its spawn, which the replay does not record, so it is not
        read as up). Read from the flag's own life, not from who carries it at that second. None when the team has no such flag."""
        own = self.st.side.get(tm)
        for L in self.flag_lives():
            if L["team"] != tm or not L["carries"]: continue
            cs = sorted(([c[0], max(int(c[1]), 0), min(int(e), self.T)] for c, e in ((c, self.carry_to(c, [L])) for c in L["carries"]) if e >= 0), key=lambda c: c[1])
            if not cs or not (cs[0][1] <= t <= cs[-1][2]): continue
            if L.get("how") == "captured" and L["end"] - t <= FLAG_UP_CAP_S: continue      # going in now or within seconds: that is a cap (said with the stand, R-547), not a flag kept up
            now = next((c for c in cs if c[1] <= t <= c[2]), None)
            last = now or max((c for c in cs if c[2] < t), key=lambda c: c[2])
            u = t if now else last[2]
            if not (self.P[last[0]][u]): continue
            k, sd = self.place_at(last[0], u)
            if sd == own and k in HOME_GROUND: continue                  # still on its own ground: not brought up
            return {"carried": bool(now), "by": self.m.roles[last[0]], "kind": k, "side": sd, "since": u if not now else now[1], "where": self.place_words(k, sd)}
        return None

    # ---- who can be a second runner, and did he pick the next flag up sooner (R-472, R-1078, R-1210): one reading, asked by the plays and the record
    def picked_up_sooner(self, tm, pickup, cap, capper):
        """R-472's test: was the next flag picked up sooner than the player who capped the one before could have done it himself? His walk home is the hall's
        walk from the stand to his spawn at the median pace of his own walks home in this match (`run_starts`, `walk_pace`), his team's where none of
        his is read. (walk in seconds, whose pace, the pickup less the cap, sooner); the walk and `sooner` are None where no walk of the team is read."""
        rs = self.run_starts()
        own = [q["walk_pace"] for q in rs if q["a"] == capper and q.get("walk_pace")]
        team = [q["walk_pace"] for q in rs if q["tm"] == tm and q.get("walk_pace")]
        pace = statistics.median(own) if own else statistics.median(team) if team else None
        home = self.hall.walk(self.hall.stand, self.spawn[tm]) if self.hall is not None else None
        walk_s = round(home / pace, 1) if pace and home is not None else None
        less = round(pickup - cap, 1)
        return walk_s, "his own walks home" if own else "his team's walks home" if team else "not read: no walk home of this team is read", less, bool(less < walk_s) if walk_s is not None else None

    def home_from(self, r):
        """Where the runner of this pickup (a `run_starts` record) came from, where R-1210 names it: "resed at his base" (his last return was a base res,
        and he has not left home since), "home from a split" (he was on a split of his team when he went; or his last spell on one ended, and since
        then he has not died, not been with his main team away from home and not taken up a flag: whether his split came home with him or goes on
        without him does not matter, "When did I make the rule that "split didn't carry on without him"?"), else None. A player home all along,
        or who went back from his main team, is None: R-1210 does not speak of him, and he is read as before."""
        import jobs
        a, tm, tp = r["a"], r["tm"], r["pickup"]
        if tp < 2: return None
        seen = lambda u: self.AL[a][u] and self.P[a][u]
        died = max((td for td in self.st.death_times.get(a, []) if td < tp), default=None)
        if died is not None:
            down = next((u for u in range(min(int(died), self.T), tp + 1) if not self.AL[a][u]), None)      # (his samples can show him alive for a second or two after the death)
            up = next((u for u in range(down, tp + 1) if self.AL[a][u]), None) if down is not None else None
            base_res = up is not None and min(self.st.res_phase(up), RES_EVERY - self.st.res_phase(up)) <= 3      # as `jobs._hard_res` tells a return by a skill from the base res
            own = self.st.side.get(tm)
            walk = lambda u: self.hall.to(self.spawn[tm]).get(self.hall.snap(self.P[a][u]), 1e9)
            # still at home: on his own ground (`brought_up`'s reading), or no farther from his flag spawn than where the base res stood him up, which is outside
            # his base in some halls (hold v BcS 12:00 at his front door; TFS v 옷옷옷옷 2:00 a little out on his own side)
            ground = lambda u: self.at_home(a, u, tm) or (self.place_at(a, u)[1] == own and self.place_at(a, u)[0] in HOME_GROUND) or (seen(up) and walk(u) <= walk(up))
            if base_res and all(not seen(u) or ground(u) for u in range(up, tp + 1)): return "resed at his base"
        spells = [s for x in self.attempts() if x["kind"] == "split" and x["tm"] == tm for b, q in zip(x["ids"], x["members"]) if b == a for s in jobs._spans(q) if s[0] <= tp]
        if not spells: return None
        went = next(v for v in (r["set_off"], r["waited"], tp) if v is not None)
        if any(s <= went <= e + SPLIT_GAP_S for s, e in spells): return "home from a split"
        end = max(e for s, e in spells)
        if died is not None and died >= end - SPLIT_STEP: return None
        if any(end < p < tp - 1 for p in self.pick.get(a, ())): return None
        if any(seen(u) and a in self.main_team(tm, u) and not self.at_home(a, u, tm) for u in range(end - end % SPLIT_STEP + SPLIT_STEP, tp + 1, SPLIT_STEP)): return None
        return "home from a split"

    def home_second_runner(self, r):
        """A second runner by the pickup (R-472's test, R-1078's "late"; R-1210: "Let's call those double runs if the res player picks up before the runner
        could have"): the runner of this pickup took his team's next flag up sooner than the player who capped the one before could have
        (`picked_up_sooner`). Where he came from does not matter: `home_from` where R-1210 names it (resed at his base, home from a split), else "sooner
        than the capper" (he went back after the cap, xxx v ohno 15:48). But a flag he then hands on to that same
        capper is the capper's own half run, a single (R-504; `to_capper`; Men v Crew 11:32, hook v hold 4:39). A second runner too, by R-1211: a player who was
        home all along (HOME_ALL_ALONG_DOUBLE; `home_all_along`). The hand-on is not asked of the players R-1210 names:
        he ruled hdm v 옷옷옷옷 6:38 and 18:21 doubles, and both flags were capped by the capper of the one before. None: no second runner by the
        pickup (R-1199's three singles: each took it up later than the capper could have)."""
        lives = [L for L in self.flag_lives() if L["team"] == r["tm"]]
        i = next((i for i, L in enumerate(lives) if L["carries"] and tuple(L["carries"][0][:3]) == tuple(r["carries"][0][:3])), None)
        before = next((L for L in reversed(lives[:i]) if L["how"] == "captured"), None) if i else None
        if before is None or before.get("capper") is None or before["capper"] == r["a"]: return None
        if not self.picked_up_sooner(r["tm"], lives[i]["start"], before["end"], before["capper"])[3]: return None
        src = self.home_from(r)
        if src is not None: return src
        if self.to_capper(r, before["capper"]) or (self.home_all_along(r, before) and not HOME_ALL_ALONG_DOUBLE): return None
        return "sooner than the capper"

    def home_all_along(self, r, before):
        """Was the runner of this pickup home all along when his team's flag before (`before`, its life) was capped (hook v hold 14:55: hold's Ritualist at his
        own front door while the Prot runs the flag in)? Asked of a player neither resed nor home from a split (`home_from` None): on every second he is seen
        while the capper carried that flag in, he stood on his own ground (HOME_GROUND or `at_home`), and at the cap he was not standing with his main team, which would be a player sent
        back from it (hdm v Men 14:43: Men's Monk 4 in the fight at Men's own front door)."""
        a, tm = r["a"], r["tm"]
        cap = min(max(int(before["end"]), 0), self.T)
        took = max((int(c[1]) for c in before["carries"] if c[0] == before["capper"] and c[1] <= before["end"]), default=cap)
        seen = [u for u in range(max(min(took, cap), 0), cap + 1) if self.AL[a][u] and self.P[a][u]]
        own = self.st.side.get(tm)
        ground = lambda u: self.at_home(a, u, tm) or (self.place_at(a, u)[1] == own and self.place_at(a, u)[0] in HOME_GROUND)
        return bool(seen) and all(ground(u) for u in seen) and a not in self.main_team(tm, cap)

    def to_capper(self, r, capper):
        """Did the runner of this pickup give the flag to the player who capped his team's flag before, who took it from there (R-504, "a single run half run
        for Men")? Handed on (`handed_on`: Men v Crew 12:20), or put down in his reach, an aggro bubble or less from him (FIGHT_CLOSE; hook v hold 5:12: hold's
        Ritualist puts it down at the stand beside the Air Ele, who takes it up 30 s later and caps it). Read at the runner's last carry: a flag he took
        back and ran on himself was not given away (ohno v Fun 5:51: the Dervish holds it 5 s between two carries of Monk 5, who caps it)."""
        cs = sorted((c for c in r["carries"] if c[0] in r["serious"]), key=lambda c: c[1])
        i = max((j for j, c in enumerate(cs) if c[0] == r["a"]), default=None)
        if i is None or i + 1 >= len(cs) or cs[i + 1][0] != capper or cs[i][2] is None: return False
        if self.handed_on(cs[i], cs[i + 1]): return True
        u = min(max(int(cs[i][2]), 0), self.T)
        return bool(self.AL[capper][u] and self.P[capper][u] and self.P[r["a"]][u] and d(self.P[capper][u], self.P[r["a"]][u]) < FIGHT_CLOSE)

    def not_run(self, r):
        """A flag that was only brought up with the team and never capped or pushed for the stand: no run, no runner, nothing for the enemy to answer (R-505)."""
        bu, reach = self.brought_up(r)
        return bu and reach is None and r.get("how") != "captured"

    def not_run_first(self, r):
        """A flag brought up with the team, put down, and taken up again later by a player who then runs it: the bring-up is no run (R-505), and the run is
        from the carry that takes it up (R-505: "a flag brought up and later capped is a run from the pickup of the carry that takes it in"). His marks on
        옷옷옷옷 v RACK (Classic): 0:00, "RACK brings flag up on Warrior, but DOES NOT run the flag" (the Hammer puts it down at RACK's front door at 0:23, comes
        back for it at 1:41 and caps at 2:15, a run he graded from 1:41); and 3:03, "RACK DOES NOT run" (the Hammer and the Prot hold the next flag at their
        front door from 2:46 to 5:13; the Prot takes it up at 6:27 and hands it to the Stand Mes, the run he graded at 6:15). gvg.report's flag objects show
        neither flag went back to its spawn in between (R-481): each is one flag life, where the inferred return had made two of it. Read with the test of
        `brought_up` on the carries before the put-down, so a first flag run to the stand area and held there stays the opening's run (Men v Crew 0:22 to
        1:23, R-586)."""
        if r.get("chain") is None or r.get("first_end") is None: return False
        if not any(c[0] in r["serious"] and c[2] is not None and HANDOFF_GAP_S < c[2] <= r["first_end"] for c in r["carries"]): return False      # what was put down as the gates opened was not brought anywhere (hold v Men 0:00, Classic: the Ritualist puts it down at 0:01 and runs it from 0:14, the opening's run)
        bu, reach = self.brought_up(r, upto=r["first_end"])
        return bu and reach is None

    def _runner_runs(self, tm, t):
        """The same players as `_runners`, kept by the flag they run: one list a run, in the order they carried it. A flag handed on (a half run: one player
        brings it part of the way and another caps it) is one run with two carriers, not two runners (his marks, 옷옷옷옷 v RACK 6:33, Classic: "this is
        single runner on Stand Mes", the Prot having brought the flag to him; Men v Crew 11:32: "a single run half run for Men")."""
        out = []
        for r in self.run_starts():
            if r["tm"] != tm: continue
            if self.not_run(r): continue                      # only brought up with the team: nobody is running it (R-505)
            if self.not_run_first(r) and t + READ_TO < r["chain"]: continue
            went = t - 10 <= self._went_to_run(r) <= t + READ_TO and not self._held_first(r)
            who = [a for a, s0, e0 in sorted(((c[0], c[1], self.carry_to(c)) for c in r["carries"]), key=lambda c: c[1]) if a in r["serious"] and not self.held_at(a, max(s0, 0)) and s0 <= t + READ_TO and e0 >= t - 10 and (s0 >= t - 10 or self.carrying(a, min(t + READ_FROM, self.T)) or (r.get("how") == "captured" and a == r["runner"] and e0 >= t))]
            if went:                                          # the player who went back for it comes first, then whoever carried it after him, in order
                first = r["a"] if r["a"] in [c[0] for c in r["carries"]] else r["runner"]
                who = [first] + [a for a in who if a != first] + ([r["runner"]] if r["runner"] not in who and r["runner"] != first else [])
            if who: out.append(list(dict.fromkeys(who)))
        return out

    def _rest(self, tm, t, runners, until=None):
        """Where the rest of the main team went, from the records: a split it sent (attempts), a push in (attempts), a
        push on their flagger (flag_pushes), a move back or up (ground), else where it stood READ_FROM to READ_TO."""
        T, foe = self.T, 3 - tm
        main = [a for a in self.main_team(tm, t) if self.AL[a][t] and a not in runners]
        def of_main(ids): return main and sum(1 for a in ids if a in main) * 2 >= len(main)
        sp = [x for x in self.attempts() if x["tm"] == tm and x["kind"] == "split" and t - 2 <= x["t0"] <= t + READ_TO and x["max"] >= 2 and of_main(x["ids"])]      # a split by others is not where the rest went
        if sp: return f"split by the {sp[0]['way'] or 'door'}", sp[0]
        for w in self.way_out():                         # out by a door, and a split from it within PURPOSE_S, is a split by that door (R-325: a leave's purpose is fixed 60 s on; golden Apes v Book 22:04)
            if w["tm"] != tm or not (t - 2 <= w["t"] <= t + READ_TO): continue
            later = [x for x in self.attempts() if x["tm"] == tm and x["kind"] == "split" and w["t"] <= x["t0"] <= w["t"] + PURPOSE_S and x["max"] >= 2]
            return (f"split by the {w['door']}" if later else f"go out by the {w['door']}"), w
        pu = [x for x in self.attempts() if x["tm"] == tm and x["kind"] == "push" and t - 2 <= x["t_in"] <= t + READ_TO]
        if pu: return "push in", pu[0]
        fp = [x for x in self.flag_pushes() if x["tm"] == tm and x.get("main") and t - 2 <= x["t"] <= t + READ_TO]
        if fp: return "push their flagger", fp[0]
        # (until: a numbers difference is answered for as long as it lasts, not only in its first seconds: his mark on HC v hdm 1:00, Classic, "hdm retreats to footies": a
        # player down from 1:00, hdm falls to its footmen at 1:32, read as "stay" by the first READ_TO alone. A play has its own clock, to the event that ends it)
        gr = [x for x in self.ground() if x["tm"] == tm and x["group"] == "main" and t - 2 <= x["t"] <= max(t + READ_TO, until or 0) and x["to_kind"] not in ("stand", "greater stand", "field")]     # a move about the stand is not falling back or pushing up
        if gr:
            g = gr[0]; own = self.st.side.get(tm)
            if g["way"] == "back":
                if g["from_side"] != own and g["from_kind"] in ("pit", "base", "front door", "back door"): return "fall out", g
                return {"pit": "retreat to the pit", "base": "fall back into the base", "front door": "fall back into the base", "back door": "fall back into the base",
                        "front footies": "fall to footmen", "back footies": "fall to footmen"}.get(g["to_kind"] if g["to_side"] == own else "", "fall back"), g
            if g["to_side"] == foe or (g["to_side"] not in (None, own) and g["to_kind"] in ("front door", "back door", "base", "pit", "front footies", "back footies")):
                return "push up to their " + (g["to_kind"] if g["to_kind"] in ("front door", "back door") else "base"), g
            return "push up", g
        ps = collections.Counter()
        for u in range(min(t + READ_FROM, T), min(t + READ_TO, T) + 1, 2):
            g = [a for a in self.main_team(tm, u) if self.AL[a][u] and a not in runners]
            if g: ps[collections.Counter(self.place_at(a, u) for a in g).most_common(1)[0][0]] += 1
        if not ps: return "nobody", None
        (k, sd), own = ps.most_common(1)[0][0], self.st.side.get(tm)
        g0 = [a for a in self.main_team(tm, t) if self.AL[a][t] and a not in runners]      # where it stood at the moment: a step along the ladder by then is a push up or a fall back, however short (golden Men v hdm 3:50: from the stand to hdm's front door)
        if g0:
            k0, sd0 = collections.Counter(self.place_at(a, t) for a in g0).most_common(1)[0][0]
            l0, l1 = self._ladder(tm, k0, sd0), self._ladder(tm, k, sd)
            if l1 <= -2 and l1 < l0: return "push up to their " + (k if k in ("front door", "back door") else "base"), None
            if l1 >= 2 and l1 > l0: return {"pit": "retreat to the pit", "front footies": "fall to footmen", "back footies": "fall to footmen"}.get(k, "fall back into the base"), None
        if until and until > t + READ_TO and g0:          # it stood where it was at first: did it step down or up the ladder later, while the numbers lasted (HC v hdm 1:00: at the stand until 1:28, at its front footmen from 1:36)
            back = {"pit": "retreat to the pit", "base": "fall back into the base", "front door": "fall back into the base", "back door": "fall back into the base", "front footies": "fall to footmen", "back footies": "fall to footmen"}
            for lo in range(t + READ_TO, int(min(until, T)), READ_TO - READ_FROM):
                q = collections.Counter()
                for u in range(lo, min(lo + READ_TO - READ_FROM, T) + 1, 2):
                    g = [a for a in self.main_team(tm, u) if self.AL[a][u] and a not in runners]
                    if g: q[collections.Counter(self.place_at(a, u) for a in g).most_common(1)[0][0]] += 1
                if not q: continue
                k2, sd2 = q.most_common(1)[0][0]; l2 = self._ladder(tm, k2, sd2)
                if l2 > l0 and sd2 == own and k2 in back: return back[k2], None
                if l2 < l0 and sd2 not in (None, own) and k2 in ("front door", "back door", "base", "pit", "front footies", "back footies"): return "push up to their " + (k2 if k2 in ("front door", "back door") else "base"), None
        if k in ("stand", "greater stand"): return "stay at the stand", None
        if sd == own: return {"pit": "retreat to the pit", "base": "fall back into the base", "front door": "fall back into the base", "back door": "fall back into the base",
                              "front footies": "fall to footmen", "back footies": "fall to footmen"}.get(k, "stay on their side"), None
        if sd is not None: return "stay on the enemy's side", None
        return "stay at the stand", None

    def call(self, x, s):
        fam, tm, t, foe = x["family"], x["tm"], x["t"], 3 - x["tm"]
        role = lambda a: self.m.roles[a]
        if fam == 1:
            runners = self._runners(tm, t)
            runs = self._runner_runs(tm, t)
            rest, rec = self._rest(tm, t, runners)
            n = min(len(runs), 2)                            # runners are counted by the flags they run: a flag handed on is one runner
            lab = ("no runner", "one runner", "two runners")[n]
            return {"key": f"{n}|{rest}", "label": f"{lab.capitalize()}; the rest {rest}", "runners": n, "rest": rest,
                    "shape": {"runners": sorted(role(a) for a in runners), "runs": [[role(a) for a in r] for r in runs], "from": rec and {k: rec.get(k) for k in ("t", "t_in", "t0", "way", "to", "from", "door", "to_kind", "to_side") if k in rec}}}
        if fam == 2 and x["triggers"][0] not in ("split", "split grows"):       # a later moment of a split (it grows, changes door, divides) or a stand-off: the defenders are the own players on their own ground near the enemy's split READ_FROM to READ_TO on
            dids = None
            if "split stand-off" in x["triggers"]:
                r = x["refs"][0]; ene, k = set(), len(r["who"][foe])
                n, defs = len(r["who"][tm]), list(r["who"][tm])
            else:
                g = x["refs"][0]; own = self.st.side.get(tm)
                ene = [a for a, q in zip(g["ids"], g["members"]) if q["from"] <= t + READ_TO and q["to"] >= t]
                cnt, who = collections.Counter(), collections.defaultdict(int)
                for u in range(min(t + READ_FROM, self.T), min(t + READ_TO, self.T) + 1, 2):
                    near = [b for b in self.st.players[tm] if self.AL[b][u] and self.place_at(b, u)[1] == own and any(self.AL[e][u] and d(self.P[b][u], self.P[e][u]) < FIGHT_LINK for e in ene)]
                    cnt[len(near)] += 1
                    for b in near: who[b] += 1
                n = max(cnt, key=lambda c: (cnt[c], c)) if cnt else 0
                dids = [b for b, _ in sorted(who.items(), key=lambda kv: -kv[1])[:n]]
                defs = [role(b) for b in dids]
                u0 = min(t + READ_FROM, self.T)                 # the split still on their ground: a player who left it through mid is answered elsewhere (golden Men v hdm 9:36: the Prot mirrors the Air Ele, 3 v 3 at the back door)
                k = max(1, sum(1 for e in ene if self.AL[e][u0] and self.place_at(e, u0)[1] == own and self.place_at(e, u0)[0] != "field"))
            monks = sum(1 for r_ in defs if r_ in backline_roles(self.m, tm))
            alive = sum(self.AL[a][min(t + READ_TO, self.T)] for a in self.st.players[tm])
            if n >= max(6, alive - 1): c = "full collapse"
            elif n == 0: c = "no answer"
            elif n == 2 and monks == 2: c = "two monks"
            elif n == 1 and k > 1: c = "one defender"
            elif n == k: c = "mirror"
            elif n == k + 1: c = "add one"
            elif n < k: c = "defend a player down"
            else: c = f"send {n} against {k}"
            return {"key": c, "label": c.capitalize(), "defenders": n, "split": k, "monks": monks, "shape": {"defenders": defs, "ids": dids}}
        if fam == 2:
            g = x["refs"][0]; an = g["answer"]
            k = max(1, len([q for q in g["members"] if q["from"] <= t + READ_TO]))
            arrived = [(ta, r) for ta, r in an["arrivals"] if ta <= t + READ_TO + 10]
            went_back = len(an.get("went_back") or []) if (an.get("went_back_t") is None or an["went_back_t"] <= t + 60) else 0
            alive = sum(self.AL[a][min(t + READ_TO, self.T)] for a in self.st.players[tm])
            ids = set(an["ids"]); defs = [r for _, r in arrived] if "split grows" in x["triggers"] else an["defenders"]
            n = len(defs) if "split grows" in x["triggers"] else an["n"]
            monks = sum(1 for r in defs if r in backline_roles(self.m, tm))
            if went_back >= 5 or n >= max(6, alive - 1): c = "full collapse"
            elif n == 0: c = "no answer"
            elif n == 2 and monks == 2: c = "two monks"
            elif n == 1 and k > 1: c = "one defender"
            elif n == k: c = "mirror"
            elif n == k + 1: c = "add one"
            elif n < k: c = "defend a player down"
            else: c = f"send {n} against {k}"
            return {"key": c, "label": c.capitalize(), "defenders": n, "split": k, "monks": monks,
                    "shape": {"defenders": defs, "behind_s": an["behind_s"], "met": an["met"], "went_back": an.get("went_back")}}
        rest, rec = self._rest(tm, t, set(), until=(x["refs"][0].get("last") if x.get("refs") and isinstance(x["refs"][0], dict) else None))
        side = x["triggers"][0]
        c = {"fall out": "fall out", "retreat to the pit": "retreat down the ladder", "fall back into the base": "retreat down the ladder", "fall to footmen": "retreat down the ladder",
             "fall back": "retreat down the ladder", "push in": "push in", "push their flagger": "push their flagger"}.get(rest)
        if c is None: c = "push up" if rest.startswith(("push up", "go out")) else ("split" if rest.startswith("split") else "stay")
        return {"key": c, "label": c.capitalize() + ("" if c == rest else f" ({rest})"), "rest": rest,
                "shape": {"from": rec and {k: rec.get(k) for k in ("t", "t_in", "t0", "way", "to", "from", "door", "to_kind", "to_side") if k in rec}}}

    def verbs(self, tm, t):
        """Everything the team did in the call's window (t - 2 to t + READ_TO), as Denning's verbs (REDESIGN "his
        vocabulary"), each read from its record: run (who went to run), split (who, by which door: attempts),
        join (who came to a fight: moves, his "collapse"), push their flagger (flag_pushes), push in (attempts),
        out by a door (way_out), fall back, fall out, push up (ground, the main team)."""
        lo, hi, m, own, out = t - 2, t + READ_TO, self.m, self.st.side.get(tm), []
        for a in self._runners(tm, t): out.append(("run", m.roles[a]))
        for x in self.attempts():
            if x["tm"] != tm: continue
            if x["kind"] == "split" and lo <= x["t0"] <= hi: out.append(("split", x["way"] or "door"))
            if x["kind"] == "split":
                out += [("split", q["role"]) for q in x["members"] if lo <= q["from"] <= hi]
            if x["kind"] == "push" and lo <= x["t_in"] <= hi: out.append(("push in", x["way"] or ""))
        for x in self.moves():
            if x["tm"] == tm and x["kind"] == "join" and lo <= x["t"] <= hi: out += [("join", r) for r in x["roles"]]
        for x in self.flag_pushes():
            if x["tm"] == tm and lo <= x["t"] <= hi: out += [("push their flagger", r) for r in x["roles"]]
        for w in self.way_out():
            if w["tm"] == tm and lo <= w["t"] <= hi: out.append(("out by", w["door"]))
        for g in self.ground():
            if g["tm"] == tm and lo <= g["t"] <= hi:
                if g["way"] == "back": out.append(("fall out" if g["from_side"] not in (None, own) and g["from_kind"] in ("pit", "base", "front door", "back door") else "fall back", g["group"]))
                else: out.append(("push up", g["group"]))
        for x in self.attempts():                         # an answer to the enemy's split: defenders arriving in the window
            if x["tm"] == 3 - tm and x["kind"] == "split":
                out += [("answer", r) for ta, r in x["answer"]["arrivals"] if lo <= ta <= hi]
        return sorted(set(out))

    # ---- stage D (2.8, 2.9): the shape of the call (R-297) and the consequence record (R-294, R-412)
    def _tl(self):
        """The map's numbers every SPLIT_STEP, read once from the fights: for each team, the fight its main team
        stands in (its numbers, own first; who of it is in that fight; its place), the other fights on the map with
        both teams in them (own players less the enemy's, summed: a power play on a split is a number above 0), and
        its players away for the flag (carrying it, going back for it or at the spawn for it, and not in the main
        team's fight)."""
        if self._tl_ is not None: return self._tl_
        st, out = self.st, {}
        for t in range(0, self.T + 1, SPLIT_STEP):
            fs = [g for g in self.fights(t) if g["n"][1] and g["n"][2]]
            row = {}
            for tm in st.teams:
                foe = 3 - tm
                mt = [a for a in self.main_team(tm, t) if self.AL[a][t]]
                mine = [g for g in fs if mt and len(g["ids"][tm] & set(mt)) * 2 >= len(mt)]
                f = max(mine, key=lambda g: g["n"][1] + g["n"][2]) if mine else None
                inf = f["ids"][tm] if f else frozenset(mt)
                row[tm] = {"main": (f["n"][tm], f["n"][foe]) if f else None, "ids": inf, "place": (f["kind"], f["side"]) if f else None,
                           "side": sum(g["n"][tm] - g["n"][foe] for g in fs if g is not f),
                           "side_n": sum(1 for g in fs if g is not f),
                           "flag_away": [a for a in st.players[tm] if a not in inf and self._flagger(a, tm, t)]}
            out[t] = row
        self._tl_ = out
        return out

    def _npc_deaths(self):
        """[(second, the team that lost it, kind)] for every knight, archer, bodyguard, footman and Guild Lord killed."""
        if self._npcd is None:
            m, seen, out = self.m, set(), []
            for r in m.o["ev"]:
                x = r[2]
                if r[1] != "dt" or not isinstance(x, int) or x >= len(m.A) or x in seen: continue
                k = m.A[x].get("npc")
                if k in ("knight", "archer", "bodyguard", "footman", "guild_lord") and m.A[x].get("team") in self.st.teams:
                    seen.add(x); out.append((r[0] / 10, m.A[x].get("team"), k))
            self._npcd = sorted(out)
        return self._npcd

    def _boosts(self):
        """[(second, team)] for every morale boost that landed: every BOOST_EVERY of holding the stand."""
        if self._bst is None:
            out, caps = [], self.st.caps + [(self.st.end + 1, None)]
            for (c, h), (c2, _) in zip(caps, caps[1:]):
                k = 1
                while h in self.st.teams and c + BOOST_EVERY * k < c2: out.append((c + BOOST_EVERY * k, h)); k += 1
            self._bst = out
        return self._bst

    def gained_elsewhere(self, tm, t, main=True):
        """What the team was gaining elsewhere at second t (R-321, the timing rule of R-297): a live numbers
        advantage in its main team's fight (not for a numbers moment, main=False: there the main fight is the moment
        itself, and elsewhere is a fight away from it), NPC damage in progress (its players hit an enemy NPC within
        PIT_S), or its own boost about to land (BOOST_WARN_S). Empty when nothing was."""
        out, row = [], self._tl()[min(max(int(t), 0), self.T) // SPLIT_STEP * SPLIT_STEP][tm]
        if main and row["main"] and row["main"][0] > row["main"][1]: out.append("numbers in the main fight (%d v %d)" % row["main"])
        if not main and row["side"] > 0: out.append("numbers in a fight away from the main one")
        if any(t - PIT_S <= u <= t for a in self.st.players[tm] for u in self.npc_hits.get(a, ())): out.append("NPC damage in progress")
        owner, since = self.st.stand_owner(t)
        if owner == tm and BOOST_EVERY - (t - since) % BOOST_EVERY <= BOOST_WARN_S: out.append("its boost about to land")
        return out

    def _props(self, ids):
        """A group of players as properties, not class names (REDESIGN "Shape": the same call by a Mesmer and a
        Ranger is compared on what the two can do): how many, backline monks, heals and prots on their bars (skills),
        self-defence (skills), snares and speed (power, movepower.py) and escapes; and `npc`, the damage a second the
        group puts on each kind of NPC, by rough class of bar (R-433, npcpower.py: measured, not read from a skill
        list). No play and no like-spot matching reads `npc` yet."""
        from buildfeat import FEATURES, PLAYER_FLAGS, _skills
        from movepower import player_power
        S, m = _skills(), self.m
        out = {"n": len(ids), "monks": self._mk(ids), "heals": 0, "prots": 0, "self_defence": 0, "snare": 0.0, "speed": 0.0, "escapes": 0}
        for a in ids:
            for b in m.A[a].get("bar", []):
                s = S.get(m.sk(b)) if b else None
                if not s: continue
                out["heals"] += bool(FEATURES["heals"](s)); out["prots"] += bool(FEATURES["prots"](s)); out["self_defence"] += bool(PLAYER_FLAGS["self_defence"](s))
            p = player_power(m, a)
            out["snare"] += p["snare"]; out["speed"] += p["speed"]; out["escapes"] += p["escapes"]
        out["snare"], out["speed"] = round(out["snare"], 1), round(out["speed"], 1)
        import npcpower
        out["npc"] = {k: v[0] for k, v in npcpower.group(m, ids).items()}
        return out

    def _came_by(self, b, tm, t_from, t_to):
        """The way a player came home between two seconds: "home already" (on his own ground at the start), else the
        last of his own doors he stood on before the end ("front door", "back door"), "by a teleporter" when he
        covered more than GROUND_JUMP in one step on the way, else "through the base" (in by neither drawn door)."""
        own, T = self.st.side.get(tm), self.T
        homeg = ("pit", "base", "front door", "back door", "front footies", "back footies")
        u0, u1 = min(max(int(t_from), 0), T), min(max(int(t_to), 0), T)
        if not self.AL[b][u0]: return "from the res shrine"
        k, sd = self.place_at(b, u0)
        if sd == own and k in homeg: return "home already"
        door, tele = None, False
        for u in range(u0 - u0 % SPLIT_STEP, u1 + 1, SPLIT_STEP):
            if not self.AL[b][u]: continue
            k, sd = self.place_at(b, u)
            if sd == own and k in ("front door", "front footies"): door = "front door"
            elif sd == own and k in ("back door", "back footies"): door = "back door"
            v = u - SPLIT_STEP
            if v >= 0 and self.AL[b][v] and d(self.P[b][u], self.P[b][v]) > GROUND_JUMP: tele = True
        return "by a teleporter" if tele and door is None else (door or "through the base")

    def shape(self, x, c):
        """The shape of a call (R-297): who (the players it was made with, as properties), which way (the route:
        the drawn flag run and door for a runner, the door a defender came home by, the door or the ground of a
        push or a fall back) and when (seconds from the moment to the first of them moving). A delay is a decision
        when something was being gained elsewhere as the moment came (R-321) and execution otherwise; nothing else
        is read into it (intent is not in a replay). On time is within ON_TIME_S and late from LATE_S (R-348)."""
        fam, tm, t, m = x["family"], x["tm"], x["t"], self.m
        old = c.get("shape") or {}
        rec, ids, when, way = old.get("from"), [], None, {}
        if fam == 1:
            ids = sorted(self._runners(tm, t))
            gone = [self._went_to_run(r) for r in self.run_starts() if r["tm"] == tm and (r["runner"] in ids or r["a"] in ids) and t - 10 <= self._went_to_run(r) <= t + READ_TO]
            when = min(gone) if gone else None
            fr = next((f for f in self.flags_record() if f["tm"] == tm and set(f["ids"]) & set(ids) and f["end"] >= t - 10 and f["start"] <= t + READ_TO + PURPOSE_S), None)
            if fr:
                # the door by the ways record (`ways.run_door`, as the story tells it), not the flag record's own, the first door he is near on the way (R-1236)
                L = next((L for L in self.flag_lives() if L["team"] == tm and next((c[1] for c in L["carries"] if c[0] in L["serious"]), None) == fr["pickup"]), None) if self.hall is not None else None
                if L is None and self.hall is not None: raise ValueError(f"Moments.shape: no flag life for the run picked up at {fr['pickup']} (R-460)")
                import ways
                way = {"flag_run": fr["route"], "door": ways.run_door(self, L) if L else None, "walk_back": fr["back_route"], "form": fr["form"]}
        elif fam == 2:
            g = x["refs"][0]
            if "answer" in g:
                an = g["answer"]
                first = {b: ta for b, (ta, _) in zip(an["ids"], an["arrivals"])}
                trig = x["triggers"][0]                      # the players the call was read from: the usual number of defenders, first to arrive first; for a split that grows, those there by the window; for a later moment, those near it in the window
                ids = list(an["ids"][:c.get("defenders") or 0]) if trig == "split" else [b for b in an["ids"] if first[b] <= t + READ_TO + 10] if trig == "split grows" else list(old.get("ids") or [])
                came = collections.Counter(self._came_by(b, tm, min(g["t0"], t), first.get(b, t + READ_TO)) for b in ids)
                way = {"came_by": dict(came), "met": an.get("met")}
                if trig == "split": when = (t + an["behind_s"]) if ids and an.get("behind_s") is not None else None      # how far behind the split its first defender was (R-348), from the split reaching their ground
                else: when = min((first[b] for b in ids if b in first and first[b] >= t - 2), default=None)
            else:                                           # a stand-off of split groups: the record keeps roles
                ids = [a for a in self.st.players[tm] if m.roles[a] in (old.get("defenders") or ())]
        else:
            ids = sorted(x["refs"][0]["ids"][tm])
            if rec: when = next((rec[k] for k in ("t_in", "t", "t0") if rec.get(k) is not None), None)
        if rec and fam != 2:                                # where the rest went: the door of a push, a split or a way out, the ground a move came to rest on
            door = rec.get("door") or (rec.get("way") if rec.get("way") in ("front door", "back door") else None)
            if door: way["door"] = way.get("door") or door; way["rest_door"] = door
            if rec.get("to_kind"): way["to"] = self.place_words(rec["to_kind"], rec.get("to_side"))
        delay = None if when is None else int(round(when - t))
        gained = self.gained_elsewhere(tm, t, main=fam != 3)
        tim = {"delay_s": delay, "gained_elsewhere": gained, "kind": None, "words": None}
        if delay is None and fam == 1 and ids: tim["words"] = "already under way"       # the runner had the flag, or was on his way for it, before the moment
        if delay is not None:
            if delay <= ON_TIME_S: tim["words"] = "on time"
            else:
                tim["words"] = (f"late, {delay} s" if delay >= LATE_S else f"after {delay} s")
                tim["kind"] = "decision" if gained else "execution"
        return dict(old, who=[m.roles[a] for a in ids], ids=list(ids), props=self._props(ids), way=way, timing=tim)

    def _main_step(self, tm, t):
        """Where the team's main team stands at second t as a step on its ladder (own pit 4 ... the stand 0 ... the
        enemy's pit -4), and that place in words. None when it has nobody alive."""
        g = [a for a in self.main_team(tm, t) if self.AL[a][t]]
        if not g: return None, None
        k, sd = collections.Counter(self.place_at(a, t) for a in g).most_common(1)[0][0]
        return self._ladder(tm, k, sd), self.place_words(k, sd)

    def position_series(self, step=None):
        """The position of the match's first team (`m.tag[1]`) as the price of a result reads it (`cases.position`), every `step` seconds from 0:00 to
        the end, and every player's death: what `cases.py winchance` turns into the win chance over the match, at 0:00 and at each death (the match
        report, R-800, R-810). The model prices a position; this only keeps the positions, so the run's output holds them at more than the decision moments.
        `rows`: [second, flag lead, death penalty of team 1 and of team 2 (the eight summed, nought or below), morale boost of each (nought or above), pit
        NPCs lost by each, each Lord's health as a share (None where the damage on him was not seen), each team's aggressiveness]. `deaths`: [second, the
        dead player's team (1 or 2), his role, his morale before and after it]."""
        st, T, step = self.st, self.T, step or SERIES_STEP
        LR, unseen, nd = self.lord_record(), self.lord_unseen(), self._npc_deaths()
        def lh(k, u):
            v = None if 3 - k in unseen else LR.health(k, u)
            return None if v is None or not v[1] else round(v[0] / v[1], 3)
        def row(u):
            mp = [[sum(min(st.morale(a, u), 0) for a in st.players[k]), sum(max(st.morale(a, u), 0) for a in st.players[k])] for k in (1, 2)]
            lost = [sum(1 for x, k2, kd in nd if k2 == k and x <= u and kd in ("knight", "archer", "bodyguard")) for k in (1, 2)]
            return [u, self.lead_value(1, u), mp[0][0], mp[1][0], mp[0][1], mp[1][1], lost[0], lost[1], lh(1, u), lh(2, u), self.aggr(1, u), self.aggr(2, u)]
        secs = sorted(set(range(0, T + 1, step)) | {T})
        deaths = sorted([round(td, 1), k, st.m.roles[a], st.morale(a, max(td - 1, 0)), st.morale(a, min(td + 1, T))] for k in (1, 2) for a in st.players[k]
                        for td in st.death_times.get(a, []) if td < self.over)
        return {"team": st.m.tag[1], "step": step, "rows": [row(u) for u in secs], "deaths": deaths}

    def consequence(self, tm, t, horizons=CONSEQ_S):
        """What followed a moment, over the whole map, at each of CONSEQ_S (90 s and about 3 min, R-294): hard
        results only, each as [own, enemy] from the deciding team's side. Deaths; NPCs lost (by kind); each Guild
        Lord's health then and now (rebuilt, lord.py; None where its damage was not observed); captures and boosts landed; morale (the eight players' morale summed, then and now);
        the flag lead in flags then and now (R-408) and who holds the stand; and, so that what was given up in flags
        can be set beside what was gained for it (R-412), the numbers meanwhile: seconds the main team's fight was a
        player or more up, even and down, the player-seconds it adds up to (8 v 7 for 30 s is 30), the same for
        every other fight on the map (a power play on a split), and the seconds each team had a player away for the
        flag. Then where the main team stood at the end, as a step on its ladder. `ended` when the match ended inside
        the window (with who won). Win points are added beside these when the win model is rebuilt (stage E)."""
        st, T, foe, S = self.st, self.T, 3 - tm, SPLIT_STEP
        tl, both = self._tl(), lambda f: [f(tm), f(foe)]
        won = (st.m.o["meta"].get("result") or {}).get("winning_team_id")
        ms = lambda k, u: sum(st.morale(a, u) for a in st.players[k])
        LR, unseen = self.lord_record(), self.lord_unseen()
        def lh(k, u):                                         # team k's Guild Lord, health as a share of his maximum: gvg.report's own estimate (R-635), blank where the damage on him was not seen
            v = None if 3 - k in unseen else LR.health(k, u)
            return None if v is None or not v[1] else round(v[0] / v[1], 2)
        out = {}
        for H in horizons:
            t1 = min(t + H, T)
            R = range(t - t % S + S, t1 + 1, S)
            npc = lambda k: [kd for u, k2, kd in self._npc_deaths() if k2 == k and t < u <= t1]
            num = {"main_up_s": 0, "main_even_s": 0, "main_down_s": 0, "main_net": 0, "side_up_s": 0, "side_down_s": 0, "side_net": 0}
            away = [0, 0]
            for u in R:
                row = tl[u][tm]
                if row["main"]:
                    dn = row["main"][0] - row["main"][1]
                    num["main_up_s" if dn > 0 else "main_down_s" if dn < 0 else "main_even_s"] += S; num["main_net"] += dn * S
                if row["side_n"]:
                    num["side_net"] += row["side"] * S
                    if row["side"] > 0: num["side_up_s"] += S
                    elif row["side"] < 0: num["side_down_s"] += S
                away[0] += S * bool(row["flag_away"]); away[1] += S * bool(tl[u][foe]["flag_away"])
            owner, _ = st.stand_owner(t1)
            l0, l1 = self.lead_value(tm, t), self.lead_value(tm, t1)
            s0, s1 = self._main_step(tm, t), self._main_step(tm, t1)
            out[str(H)] = {
                "to": t1, "ended": t + H > T, "won": (won == tm) if (t + H > T and won in st.teams) else None,
                "deaths": both(lambda k: sum(1 for a in st.players[k] for td in st.death_times.get(a, []) if t < td <= t1)),
                "npcs": both(lambda k: len(npc(k))), "npc_kinds": both(lambda k: sorted(npc(k))),
                "lord": both(lambda k: [lh(k, t), lh(k, t1)]),
                "aggr": both(lambda k: [self.aggr(k, t), self.aggr(k, t1)]),      # each team's aggressiveness then (R-634): what decides 28:00
                "caps": both(lambda k: sum(1 for u, h in st.caps if h == k and t < u <= t1)),
                "boosts": both(lambda k: sum(1 for u, h in self._boosts() if h == k and t < u <= t1)),
                "morale": both(lambda k: [ms(k, t), ms(k, t1)]),
                "morale_parts": both(lambda k: [[sum(min(st.morale(a, u), 0) for a in st.players[k]), sum(max(st.morale(a, u), 0) for a in st.players[k])] for u in (t, t1)]),      # the same, as death penalty and as morale boost: a boost on a team with no DP is not a death undone (cases.py prices them apart)
                "lead": [l0, l1], "lead_change": None if l0 is None or l1 is None else round(l1 - l0, 2),
                "stand": "own" if owner == tm else "enemy" if owner == foe else "nobody",
                "numbers": num, "flag_away_s": away, "step": [s0[0], s1[0]], "place": s1[1]}
        return out

    def runner_cost(self):
        """What running a flag costs in players at the main fight (R-412: "roughly 0.8 of a player down, to be
        measured"). One row a flag life that was run (not the pre-game flag): its form; the run in seconds, from the
        runner leaving his team for it (R-360) to its end; the seconds of that run in which his main team stood in a
        fight; and the player-seconds of those in which a carrier of this flag, alive, was not in that fight. The
        share missing over all runs is the measured number."""
        tl, out = self._tl(), []
        for f in self.flags_record():
            if f["pregame"]: continue
            tm, s0, e = f["tm"], int(f["set_off"] if f["set_off"] is not None else f["start"]), int(f["end"])
            fight = miss = 0
            by, own = {"stand": [0, 0], "own": [0, 0], "enemy": [0, 0]}, self.st.side.get(tm)      # the same by where the main fight stood: around the stand, on the runner's own ground, on the enemy's
            for u in range(s0 - s0 % SPLIT_STEP, min(e, self.T) + 1, SPLIT_STEP):
                row = tl[u][tm]
                if not row["main"]: continue
                gone = SPLIT_STEP * min(1, sum(1 for a in set(f["ids"]) if self.AL[a][u] and a not in row["ids"]))
                fight += SPLIT_STEP; miss += gone
                k, sd = row["place"]
                w = by["stand" if k in ("stand", "greater stand") else "own" if sd == own else "enemy"]
                w[0] += SPLIT_STEP; w[1] += gone
            out.append({"form": f["form"] or f["how"] or "open", "how": f["how"], "run_s": e - s0, "away_s": f["away_s"], "fight_s": fight, "miss_s": miss, "by": by})
        return out

    def flag_duty(self):
        """Over the whole match, for each team: the seconds its main team stood in a fight, and the player-seconds of
        those in which one of its players was away for the flag (the average players down for the flag, R-412)."""
        tl, out = self._tl(), {}
        for tm in self.st.teams:
            rows = [r[tm] for r in tl.values() if r[tm]["main"]]
            out[tm] = (len(rows) * SPLIT_STEP, sum(len(r["flag_away"]) for r in rows) * SPLIT_STEP)
        return out

    # ---- records
    def records(self):
        m, out = self.m, []
        for x in self.triggers():
            tm, t = x["tm"], x["t"]
            s = self._state(tm, t)
            died = [m.roles[a] for a in self.st.players[tm] for td in self.st.death_times.get(a, []) if t < td <= t + READ_TO]
            ref = x["refs"][0]
            who = None
            if x["family"] == 1:
                r = next((r for r in x["refs"] if isinstance(r, dict)), None)
                who = [m.roles[r["a"]]] if r else None
            elif x["family"] == 2: who = list(ref["who"][3 - tm]) if "split stand-off" in x["triggers"] else [q["role"] for q in ref["members"]]
            c = self.call(x, s)
            c["shape"] = self.shape(x, c)                   # who, which way, when (R-297)
            out.append({"id": f"{m.o['meta']['id'][:8]}-{x['family']}-{tm}-{t}", "rid": m.o["meta"]["id"], "family": x["family"],
                        "t": t, "team": m.tag[tm], "tm": tm, "triggers": x["triggers"], "who": who,
                        "scenario": self.scenario(x, s), "call": c, "verbs": self.verbs(tm, t), "forced": bool(died), "died": died, "state": s,
                        "after": self.consequence(tm, t)})
        return out


def match_records(rid):
    from replaylib import Match
    from state import GameState
    from scoreboard import Scoreboard
    st = GameState(Match.from_branch(rid))
    if not st.hall: return None
    M = Moments(st, Scoreboard(st))
    recs = M.records()
    import jobs                                          # the plays and their jobs; each moment gets its allocation (R-425)
    P = jobs.plays(M, recs)
    import execution                                     # how each play was carried out over the whole play, both teams by the same measures (2.12, R-710), and every kill attempt (stage X2); kept beside the plays, no play reads them
    import energy                                        # each fight's monk and midline energy at the decision and a minute before (R-689; kept beside the plays, no play reads it)
    ticks, spots = jobs.split_ticks(M, P), jobs.res_spots(M)
    EX_ = execution.Exec(M, rid)
    ATT_ = execution.attempts(EX_); PRS_ = execution.pressure(EX_, ATT_)     # every kill attempt (stage X2), each with its sum (R-734), and the pressure attempts beside the spikes (R-741, R-749)
    jobs.lord_push_facts(M, P, EX_, ATT_, PRS_)                              # round 12, job L (R-1212): the facts of the Lord push on its two rows; it moves no play
    TRG_, BAL_ = execution.triggers(EX_), execution.balling(EX_)             # stage 3: the triggers walked into and the balling (R-745), tied to no kill attempt
    execution.tagged_parts(EX_, ATT_, PRS_, TRG_)                            # stage 3 on every kill attempt: stances, the block or immunity it went into, Deep Wound (R-751, R-725)
    POS_ = execution.positions(EX_)                                          # stage 5: the reading from positions tied to no kill attempt (Flail lock; R-745, R-806, R-807)
    execution.position_parts(EX_, ATT_, PRS_, POS_)                          # stage 5 on every kill attempt: the target's place against his own front line, the monk who followed, the attack's snared frontline
    DTH_ = execution.deaths(EX_, ATT_, PRS_, TRG_)                                 # every death with the checked chances missed (stage X4), a death with no spike read from its pressure attempt
    THR_ = execution.thrown(EX_, ATT_)                                       # R-837: every spike thrown, whatever landed (a spike Aegis stops is no kill attempt); kept beside the plays
    FLS_, CGT_ = execution.fails(EX_, ATT_), EX_.caught()                    # every spike that did not kill with the strip missed (R-729, R-744), and the casts into a ready interrupt (R-743)
    SAV_ = execution.flag_saves(EX_, ATT_)                                   # round 2 (3.1; R-910, R-922): saving a flag run, in seconds of flag time; kept beside the plays, no play reads it
    PSH_ = execution.runner_pushed(EX_, P)                                   # round 2 (3.2; R-910, R-922): the runner pushed and his speed; kept beside the plays, no play reads it
    EVN_ = execution.even_rows(EX_, P, ATT_, PRS_, DTH_, FLS_, CGT_)         # the even 8v8's execution-only rows (R-731): no play and no job, both teams read as trying to kill
    ESC_ = execution.escapes(EX_, P)                                         # round 2 (3.4; R-909): escapes from a collapse, a split player slowed and what was done about it; kept beside the plays, no play reads it
    TGT_ = execution.split_targets(EX_, P, ATT_)                             # round 2 (3.4; R-909): target choice on the split attempt by attempt, NPC damage in its order, NPC damage taken against the job; kept beside the plays, no play reads it
    SNR_ = execution.snare_chances(EX_, P)                                   # round 2 (step 13a; R-916, R-991): a snare ready and unused on a pusher or at a collapse; kept beside the plays, no play reads it
    EXTRA[rid] = {"runs": M.runner_cost(), "duty": [M.flag_duty()[tm] for tm in (1, 2)], "plays": P, "execution": execution.record(M, rid, P, EX_, DTH_, FLS_, CGT_, ATT_, PRS_, TRG_, BAL_, POS_, THR_, SAV_, PSH_, ESC_, TGT_, SNR_), "flag_saves": SAV_, "snares": SNR_, "runner_pushed": PSH_, "escapes": ESC_, "split_targets": TGT_, "round2_checks": execution.round2_checks(EX_), "triggers": TRG_, "balled": BAL_, "positions": POS_, "untagged": execution.untagged(EX_), "attempts": ATT_, "pressure": PRS_, "even": EVN_, "deaths": DTH_, "thrown": THR_, "fails": FLS_, "caught": CGT_, "caught_by_player": execution.caught_by_player(CGT_), "casting": {str(k): v for k, v in __import__("casting").record(M.m, rid)["monks"].items()}, "split_ticks": ticks, "flag_ends": M.flag_ends(), "selfcheck": jobs.selfcheck(M), "flags": jobs.bench_rows(M), "opening": jobs.opening(M)["words"], "res_spots": spots, "flag_hands": jobs.flag_hands(M), "end_play": M.end_play() if M.hall is not None else None,
                  "energy": energy.record(M, P, ticks, spots), "excuse": energy.excuse(M, P), "split_holds": jobs.split_holds(M, P),
                  "flag_moments": dict(collections.Counter(r["moment_rule"] for r in M.run_starts() if r["set_off"] is not None))}
    EXTRA[rid]["res_clock"] = execution.res_clock(EX_)       # R-907: where the base res falls on the stored clock (a count for his eye; nothing reads it)
    EXTRA[rid]["series"] = M.position_series()               # the position every 10 s and at every death, for the win chance over the match (`cases.py winchance`)
    import tested                                            # the tested calls (Fable Analysis 16's round, R-1038): facts at the spots of his hypotheses that hold, on the records
    EXTRA[rid].update(tested.add(M, recs, P, ATT_, DTH_))   # above (`tested_call`); no play moves and no play reads them; the spots no play tells and reading 8's rows (ENGINE_NOTES 46)
    EXTRA[rid]["energy_pool"] = energy.pool_record(M, ATT_ + PRS_, DTH_)   # the second round, head 3 (R-1050): monk energy by the pool, beside the scale; on each attempt and death `energy_pool` (ENGINE_NOTES 47)
    import facts                                             # the second round's facts (Fable Analysis 19, R-1051): on each attempt and death `facts`; the match's own beside (ENGINE_NOTES 47)
    EXTRA[rid].update(facts.add(M, EX_, ATT_, DTH_, P, recs, PRS_))
    import facts3                                            # the third round's facts (Fable Analysis 20, R-1056): `facts3` on each attempt, pressure record, backline monk's death and numbers play covering a fall to four; the match's own beside (ENGINE_NOTES 48)
    EXTRA[rid]["facts3"] = facts3.add(M, EX_, ATT_, DTH_, P, PRS_)
    EXTRA[rid].update(round4(M, rid, P, EX_, ATT_, PRS_))  # engine round 4 (R-1067, R-1070): the state as he reads it, its moments and job stretches; no play reads them
    import jobs; jobs._flag_rows(M); EXTRA[rid]["r472_exclusion"] = M.r472_count      # round 11 item 1, step 3b: every second runner gone by the cap and what R-472's exclusion read of him (a count; nothing reads it)
    import f2_dump_scratch; EXTRA[rid]["f2"] = f2_dump_scratch.dump(M)   # SCRATCH (job F2, a count; never lands)
    import npcpower; EXTRA[rid]["npc_deaths"] = npcpower.deaths(M)   # round 8, job C: every NPC the players killed, fast or slow against the rebuilt benchmark; nothing reads it (R-496)
    EXTRA[rid]["npc_balls"] = execution.npc_balls(EX_)       # round 11, item 4 (R-1200): every stretch of a Dervish's swings on knights and footmen in the match, once each, those on no play among them (a play's record holds its own, clipped to it); nothing reads it
    EXTRA[rid]["split_defenders"] = jobs.split_defenders(M)   # round 11, item 2: every split's defenders by what each does, entry by entry; nothing reads it
    EXTRA[rid]["flagger"] = M.flagger_stretches()   # round 12, job M1: who each team's flagger is, by the second; a stored fact (the numbers read its seconds: `_running`)
    EXTRA[rid]["stand_holds"] = M.stand_held(P)   # round 12, job N5 (R-1233): every runner who capped and stayed to hold the stand against their flag; the numbers read it (`_holding`), no play
    EXTRA[rid]["split_left"] = jobs.split_left(M)   # round 11 (R-1193, R-1092): when each told split left, how it ended, and who was still after it; nothing reads it
    EXTRA[rid]["two_groups"] = M._two_groups = M.two_groups(EXTRA[rid]["split_defenders"])   # round 11, item 2, step A: every spell a team stands in two groups, each with its players, ground, enemy and told split plays
    EXTRA[rid]["two_group_splits"] = M.two_group_plays(P, recs)   # round 11, item 2, step B: a team's part told as a split from that record; the last thing read, so nothing above sees the added plays or the moved starts (R-496)
    import lordfacts; EXTRA[rid]["lord_got"] = lordfacts.on_plays(M, P)   # round 12, job F (R-1185): the Lord damage and the Lord kill on the play that got them, once every play is added; no play reads it (R-496)
    import addedsplits; EXTRA[rid]["added_splits"], EXTRA[rid]["told_split_facts"] = addedsplits.record(M, EXTRA[rid]["two_group_splits"], P), addedsplits.told_facts(M, P)   # round 12, job H: the added splits' ways and when they left, and two facts on each told split; stored, read by nothing (R-496)
    M.keep_walk_backs(EXTRA[rid]["flag_hands"]["lives"])   # round 12, job F1 (R-1231, R-1233): when each runner was back with his team after his cap, on the flag's own record; nothing reads it (R-496)
    import common as c_
    if c_.SPLIT_MERGED: EXTRA[rid]["split_merged"] = M.split_merged()   # round 12, job A2 (R-1094): the split players back with their team, and their defenders, whom the numbers count; nothing reads it (R-496)
    EXTRA[rid]["fight_by_step"] = M.fight_by_step()   # round 12, job F1 (R-519): which fight each player is counted in, every 2 s; nothing reads it (R-496)
    return recs


# ---- engine round 4, the joiner (R-1067, R-1070; Fable Analysis 25, fa25-parallel.md piece 9): the state as he reads it, stored beside the records.
# Facts only: no play reads any of it, and none is added or moved (R-496). Each piece is joined behind its own switch, in the order the co-ordinator
# set (1, 2, 5, 6, 7, 4, then 8; piece 3, R-1064 in the callers, held). Agents are agent numbers inside; role names at storage.
R4_JOINED = {"state": True, "job_stretch": True, "state_moments": True, "flag_chain": True}
R4_CLOCK_S = 5          # the lead and the boost clocks are kept every 5 s (fa25-parallel.md piece 9)
R4_LINK_S = 5           # a chain's link carries the state moments within this many seconds of it, by their index in `state_moments` (decided by Claude: one clock step)
R4_AGENT_KEYS = {"ids", "carrier", "runner", "agent", "agents", "who", "by", "on", "target", "attackers", "by_build", "second", "res_ready_by",
                 "carriers_out", "at_home", "carrying", "rit_other"}      # the fields of pieces 1, 2, 4 and 5 that hold agent numbers
R4_AGENT_MAPS = {"away", "hindered", "on_monks"}                       # the fields keyed by agent


def _r4_name(m, a):
    """An agent as stored: his team's tag and his role name ("Men Hammer B"), so a single name is never ambiguous between the teams."""
    return f"{m.tag[m.team(a)]} {m.roles[a]}"


def _r4_names(m, x, key=None):
    """A record of the round-4 pieces with every agent number turned into his name (`_r4_name`): the values under R4_AGENT_KEYS and the keys of
    R4_AGENT_MAPS. Any other number is left as it is."""
    PL = set(m.PL)
    if isinstance(x, dict):
        if key in R4_AGENT_MAPS: return {(_r4_name(m, k) if isinstance(k, int) and k in PL else k): _r4_names(m, v) for k, v in x.items()}
        return {k: (_r4_agents(m, v, PL) if k in R4_AGENT_KEYS else _r4_names(m, v, k)) for k, v in x.items()}
    if isinstance(x, (list, tuple)): return [_r4_names(m, v, key) for v in x]
    return x


def _r4_agents(m, v, PL):
    if isinstance(v, bool): return v
    if isinstance(v, int): return _r4_name(m, v) if v in PL else v
    if isinstance(v, (list, tuple, set, frozenset)): return [_r4_agents(m, y, PL) for y in v]
    if isinstance(v, dict): return {k: _r4_agents(m, y, PL) for k, y in v.items()}
    return v


def _r4_key(G, A, F, D):
    """What a stretch is made of: the discrete fields of pieces 1 and 2 (who is in which group and its jobs, every why, each flag's standing and
    carrier, the stand's owner, who may cap, the defenders and their states). Places, clocks and the lead are not in it: they move every second."""
    return (tuple(sorted((tuple(g["ids"][1]), tuple(g["ids"][2]), g["job"], g["job_carrier_out"], g["job_two_more"]) for g in G)),
            tuple(sorted((a, v["why"], v.get("phase")) for a, v in A.items())),
            tuple((f["tm"], f["standing"], f["carrier"]) for f in F["flags"]),
            F["stand"][0], tuple(sorted(F["can_cap"].items())),
            tuple((tm, D[tm]["by_build"], D[tm]["second"], tuple(sorted(D[tm]["state"].items()))) for tm in (1, 2)))


def round4_state(M):
    """The state each second to `Moments.over`, as stretches over which no discrete field of pieces 1 and 2 changes; the lead and the boost clocks
    every R4_CLOCK_S. A change is taken by ENGINE_NOTES 12's flicker rule: a stretch shorter than JOIN_S between two stretches that are alike is no
    change (a player away from his fight for less than JOIN_S has not left it, R-579), and the three are one stretch with the first's values.
    Returns (stretches with agent numbers, clocks); each stretch {"t0", "t1", "groups", "away", "flags", "stand", "can_cap", "defender", "at_home"},
    its values those of its first second. Nothing past `Moments.over` (R-460)."""
    import situation, flagstate
    secs, clocks = [], []
    for t in range(0, M.over + 1):
        G, A, F, D = situation.groups_at(M, t), situation.away_at(M, t), flagstate.flag_at(M, t), flagstate.defender_at(M, t)
        secs.append((_r4_key(G, A, F, D), t, G, A, F, D))
        if t % R4_CLOCK_S == 0: clocks.append({"t": t, "lead": F["lead"], "boost_in": F["boost_in"]})
    runs = []                                                 # [key, t0, t1, first second's readings]
    for k, t, *rest in secs:
        if runs and runs[-1][0] == k: runs[-1][2] = t
        else: runs.append([k, t, t, rest])
    i = 1
    while i < len(runs) - 1:                                  # the flicker rule
        if runs[i][2] - runs[i][1] + 1 < JOIN_S and runs[i - 1][0] == runs[i + 1][0]:
            runs[i - 1][2] = runs[i + 1][2]; del runs[i:i + 2]; i = max(i - 1, 1)
        else: i += 1
    out = []
    for k, t0, t1, (G, A, F, D) in runs:
        out.append({"t0": t0, "t1": t1, "groups": G, "away": A, "flags": F["flags"], "stand": F["stand"], "can_cap": F["can_cap"], "defender": D,
                    "at_home": F["at_home"]})
    return out, clocks


def round4_job_stretches(S):
    """Every stretch a side holds the job (`job_carrier_out`, R-457 with R-1064's carrier out) in a group, the group followed from stretch to stretch
    by the players of that side it shares: [(tm, t0, t1, own ids, foe ids)], the ids the union over the stretch."""
    out, open_ = [], {}                                       # tm -> list of [t0, t1, own, foe, last own set]
    for s in S:
        for tm in (1, 2):
            held = [g for g in s["groups"] if g["job_carrier_out"] == tm]
            cur, nxt = open_.get(tm, []), []
            for g in held:
                own, foe = set(g["ids"][tm]), set(g["ids"][3 - tm])
                hit = next((c for c in cur if c[1] + 1 >= s["t0"] and c[4] & own), None)
                if hit is not None:
                    cur.remove(hit); hit[1] = s["t1"]; hit[2] |= own; hit[3] |= foe; hit[4] = own; nxt.append(hit)
                else: nxt.append([s["t0"], s["t1"], set(own), set(foe), own])
            for c in cur: out.append((tm, c[0], c[1], sorted(c[2]), sorted(c[3])))
            open_[tm] = nxt
    for tm, cur in open_.items():
        for c in cur: out.append((tm, c[0], c[1], sorted(c[2]), sorted(c[3])))
    return sorted(out, key=lambda x: (x[1], x[0]))


def round4(M, rid, P, EX_, ATT_, PRS_):
    """The round's records for one match (called from `match_records` after `facts3`): `state` (stretches and clocks), `job_stretch` on every stretch
    a side holds the job, `state_moments` and, once joined, `flag_chain`. Stored with names, never agent numbers."""
    m, ex, out = M.m, EXTRA.get(rid, {}), {}
    import situation
    S, clocks = round4_state(M)
    how = {}                                                  # the defenders' reasons, the same every stretch, kept once
    for s in S:
        for tm, v in s["defender"].items():
            how.setdefault(tm, {k: v[k] for k in ("by_build_how", "second_how", "by_habit_not_read") if k in v})
    St = _r4_names(m, [dict(s, defender={tm: {k: v[k] for k in v if k not in ("by_build_how", "second_how", "by_habit_not_read")} for tm, v in s["defender"].items()}) for s in S])
    out["state"] = {"stretches": St, "clocks": clocks, "defender_how": how, "weapon": situation.WEAPON.__name__,
                    "note": "values of a stretch are those of its first second; ENGINE_NOTES 12's flicker rule (JOIN_S) joins a short stretch between two alike"}
    if R4_JOINED["job_stretch"]:
        import jobstretch
        out["job_stretch"] = [_r4_names(m, jobstretch.stretch_facts(M, EX_, tm, own, foe, t0, t1, attempts=ATT_, pressure=PRS_, energy_pool=ex.get("energy_pool")))
                              for tm, t0, t1, own, foe in round4_job_stretches(S) if t0 < M.over]
    if R4_JOINED["state_moments"]:
        import statemoments
        if ex.get("tested_after_cap") is not None: M._tested_after_cap = ex["tested_after_cap"]
        out["state_moments"] = _r4_names(m, statemoments.find(M, S, ATT_, PRS_, P))
    if R4_JOINED["flag_chain"]:                               # piece 8 (r4-8 e2354d82, level read on holds of the stand, fa26-chains.md)
        import flagchain
        out["flag_holds"] = flagchain.holds(M)                # the chains' `holds` are indices into this list
        sm = out.get("state_moments") or []
        C = flagchain.chains(M)
        for c in C:
            for k in c.get("links") or ():
                d = k.get("detail")
                if isinstance(d, dict) and d.get("deaths"):   # [[second, agent]]: the agent named like every other
                    d["deaths"] = [[s, _r4_name(m, a) if a in m.PL else a] for s, a in d["deaths"]]
                span = ((d["cap"], d["pickup"]) if k["kind"] == "next flag late" else (k["t"], d["cap"]) if k["kind"] == "held in hand" else None) if isinstance(d, dict) else None
                k["state_moments"] = [i for i, x in enumerate(sm) if abs(x["t"] - k["t"]) <= R4_LINK_S                # the joiner attaches them (fa25-parallel.md piece 8),
                                      or (span is not None and span[0] <= x["t"] <= span[1])]                     # and over the span of a late next flag or a flag held in hand (Fable Analysis 26, mend 6)
        out["flag_chain"] = _r4_names(m, C)
    import common
    if common.FIGHT_BUILD:                                    # round 6, item 2: which groups are which (main team, split, its answer, in reach, base trade); stored with the fights switch only; no play reads it
        out["group_names"] = M.group_names()
        out["fights_now"] = M.fights_now()                    # the main-team rebuild, step 2 (R-1110): the fights of each second by his rule, a stored fact; no play reads it
        out["fight_monks"] = M.fight_monks()                  # round 8, step 1 (R-1127, R-698): the backline monks each side has in every part of a divided team, each second; a stored fact, no play reads it
        out["name_label"] = M.name_labels()                  # round 8, the label (R-1129 to R-1133): his order of the main team's name, stretches of one name and one test per team; a stored fact, nothing reads it (R-496)
    if common.MAIN_BUILD:                                     # the main-team rebuild, step 4: every lasting move of the main team's name with the line that made it (the hold of the name); a stored fact, no play reads it
        for tm_ in M.st.teams: M.main_team(tm_, 0)
        out["main_team_moves"] = [{"team": m.tag[tm_], "t": u, "line": w, "how": h, "to": sorted(m.roles[a] for a in M.main_team(tm_, u))} for tm_ in M.st.teams for u, w, h in M._mt_moves[tm_]]
    if R5_RECORDS["kill_terms"]:                              # round 5, item 11 (R-1084; brief-r5-11): the kill to make as terms, each second each fight both sides; no play reads it
        import killrate
        K = killrate.record(M)
        for x in K: x["kills"] = {tm: [[t_, _r4_name(m, a)] for t_, a in v] for tm, v in x["kills"].items()}
        out["kill_terms"] = {"stretches": _r4_names(m, K), "on_monks": _r4_names(m, {"on_monks": killrate.on_monks(M)})["on_monks"],
                             "note": killrate.NOTE}
    if R5_RECORDS["decisions"]:                               # round 5, item 12 (R-1084; brief-r5-12): each decision read by what it did to the numbers; no play reads it
        import decisions
        Dc = decisions.record(M, rid, S, job_stretch=out.get("job_stretch"))
        out["decisions"] = {"decisions": decisions.named(Dc["decisions"], lambda a: _r4_name(m, a) if a in m.PL else a), "cells": Dc["cells"], "bodies": Dc["bodies"], "note": decisions.NOTE,
                            "last_set_off": Dc["last_set_off"], "flag_lives_check": decisions.named(Dc["flag_lives_check"], lambda a: _r4_name(m, a) if a in m.PL else a)}
        Sy = decisions.stays(M, P, ex.get("deaths"))                                                       # the stay (R-1151, R-1162; R9-8): a stored record, no play reads it (R-496)
        out["decisions"]["stays"] = decisions.named([x for x in Sy if "flicker" not in x], lambda a: _r4_name(m, a) if a in m.PL else a)
        out["decisions"]["stay_flickers"] = [[x["tm"], x["t0"], x["t1"], x["why"], x["flicker"], x["ends_at_start"]] for x in Sy if "flicker" in x]   # the flickers, not stays: kept for the checks only
        for y in out["decisions"]["stays"]:                   # R-546 met (R9-8 step 5): an "after our cap" decision inside a stay is that stay's choice at A's cap over, carried by its id, no decision of its own
            for c in y["at_cap_over"]:
                d = next((d for d in out["decisions"]["decisions"] if d["kind"] == "after our cap" and d["tm"] == y["tm"] and abs(d["cap"] - c["t"]) < 0.05), None)
                c["decision"] = d["id"] if d is not None else None
                if d is not None: d["stay"] = y["id"]; d["counted"] = "in the stay: its choice at the cap over (R-546 met, R-1151)"
    return out


R5_RECORDS = {"kill_terms": True, "decisions": True}   # round 5's stored records, each behind its own switch (no play reads any of them, R-496)


SERIES_STEP = 10 # the position series keeps the match's position this often (the match report's win chance line; `Moments.position_series`)
EXTRA = {}       # report id -> the runner cost rows of the match last read (R-412), kept beside the records by `all`


def _flag_forms(rid):
    from replaylib import Match
    from state import GameState
    try:
        st = GameState(Match.from_branch(rid))
        if not st.hall: return rid, None
        M = Moments(st)
        return rid, [(L["form"] or L["how"] or "open", len(set(L["serious"])), sum(1 for c in L["carries"] if c[0] not in L["serious"])) for L in M.flag_lives()]
    except Exception as e: return rid, {"error": f"{type(e).__name__}: {e}"}


def _one(rid):
    try: return rid, match_records(rid), EXTRA.pop(rid, None)
    except Exception as e: return rid, {"error": f"{type(e).__name__}: {e}"}, None


def dev_ids():
    """The development set (R-453): the matches Denning has reviewed, the golden and the line-up games. Run after every
    change (`moments.py all <file> --dev`, under a minute); every match only at a checkpoint."""
    import common, os
    here = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    want = json.load(open(os.path.join(here, "data", "model", "dev_set.json")))["matches"]
    have = set(common.read_ids())                           # the counted matches and the games kept as tests only (R-866)
    return [r for r in want if r in have]


def _engine_key():
    """A short hash of the engine as it stands (every .py file of this folder and the two tag files it reads): the parts of a run stopped half way are
    kept only for the same engine, on the same Python and libraries (`common.runtime`)."""
    import hashlib, glob, os, common
    here = os.path.dirname(os.path.abspath(__file__))
    h = hashlib.sha1()
    h.update(common.runtime().encode())
    for f in sorted(glob.glob(os.path.join(here, "*.py"))) + [os.path.join(os.path.dirname(os.path.dirname(here)), "data", "model", n) for n in ("skill_tags.json", "interrupt_worth.json")]:
        if os.path.exists(f): h.update(os.path.basename(f).encode()); h.update(open(f, "rb").read())
    return h.hexdigest()[:16]


def _one_part(arg):
    """One match read and written to a file of its own (`run_all`): nothing but its id and how it went comes back to the parent."""
    import os
    rid, parts = arg
    rid, rec, ex = _one(rid)
    if isinstance(rec, dict): return rid, rec["error"]
    if rec is None: return rid, None
    tmp = os.path.join(parts, rid + ".tmp")
    with open(tmp, "w") as f: json.dump({"rec": rec, "ex": ex}, f, default=list)
    os.replace(tmp, os.path.join(parts, rid + ".json"))
    return rid, True


def _own_file(f):
    """A file of a parts folder that is a match's own (not the engine's key, nor the lists of matches that stopped or have no hall, a shard's included)."""
    return f.endswith(".json") and not f.startswith(("errors.", "none."))


def run_all(path, jobs=2, ids=None, fresh=False, shard=None):
    """Every counted match (or `ids`) read, the plays file written to `path`.
    `shard` = (k, n) (the faster runs, R-902: a full run's reading on n machines side by side): this machine reads every n-th match from the k-th of the
    sorted ids, each to its file in the parts folder as always, with its own lists of the matches that stopped (`errors.<k>.json`) and of those with no
    hall (`none.<k>.json`), and stops there: no plays file is written and the parts stay. The parts folders of the n machines, copied into one, are
    what a run "taken up where it stopped" finds: the plain command then reads nothing (or reads here any match no machine delivered, and says so),
    and writes the plays file in the sorted order of the ids, so the file is the same whichever machine read which match. The engine's key is checked
    as for any taken-up run: parts written by another engine are thrown away and read again.
    Each match's result goes to a file of its own as it is read (`<path>.parts/`), and the plays file is put together from those files one match at a
    time: the run never holds more than the matches being read. (Until 2026-11-27 the parent held every result at once: the development set's 82 matches
    are 117 MB as written and a full run's 564 several GB in memory, so a second worker was killed for memory half an hour in and the pool waited for
    ever.) A run that stops is taken up where it stopped: a match whose file is there, written by this same engine (`_engine_key`), is not read again
    (`--fresh` reads every match again). A worker that dies stops the run with an error, said aloud (R-460): the parts stay, and the same command goes on.
    A worker is replaced every four matches (one kept for a whole run grows by about 30 MB a minute)."""
    import concurrent.futures as cf, multiprocessing, common, os, shutil
    from concurrent.futures.process import BrokenProcessPool
    ids = ids if ids is not None else common.read_ids()     # the counted matches and the games kept as tests only (R-866)
    idx, tests = common.replay_index(tests=True), set(common.tests_only())
    parts, key = path + ".parts", _engine_key()
    kf = os.path.join(parts, "ENGINE")
    if os.path.isdir(parts) and (fresh or not os.path.exists(kf) or open(kf).read().strip() != key): shutil.rmtree(parts)
    os.makedirs(parts, exist_ok=True)
    with open(kf, "w") as f: f.write(key)
    tag = "" if shard is None else f"{shard[0]}."
    bf, nf = os.path.join(parts, f"errors.{tag}json"), os.path.join(parts, f"none.{tag}json")
    bad, none = {}, set()
    for f in sorted(os.listdir(parts)):                     # this run's own lists and, at the join, every shard's
        if f.startswith("errors.") and f.endswith(".json"): bad.update({r: e for r, e in json.load(open(os.path.join(parts, f))).items() if r in ids})
        if f.startswith("none.") and f.endswith(".json"): none |= set(json.load(open(os.path.join(parts, f))))
    have = {f[:-5] for f in os.listdir(parts) if _own_file(f)}
    if shard is not None: ids = [r for i, r in enumerate(sorted(ids)) if i % shard[1] == shard[0]]
    todo = [r for r in ids if r not in have and r not in none and r not in bad]
    if len(todo) < len(ids): print(f"taken up where it stopped: {len(ids) - len(todo)} of {len(ids)} matches already read by this engine, {len(todo)} to read", flush=True)
    try:
        with cf.ProcessPoolExecutor(max_workers=jobs, mp_context=multiprocessing.get_context("spawn"), max_tasks_per_child=4) as pool:
            for n, (rid, how) in enumerate(pool.map(_one_part, [(r, parts) for r in todo]), 1):
                if how is None:
                    none.add(rid)
                    with open(nf, "w") as f: json.dump(sorted(none), f)
                elif how is not True:
                    bad[rid] = how
                    with open(bf, "w") as f: json.dump(bad, f)
                if n % 50 == 0: print(f"  {n} of {len(todo)} read", flush=True)
    except BrokenProcessPool:
        done = len([f for f in os.listdir(parts) if _own_file(f)])
        sys.exit(f"STOPPED (R-460): a worker died while reading a match, most likely killed for memory. {done} matches are kept in {parts}: run the same command again "
                 f"to go on from there, with --jobs 1 if it stops again.")
    out = sorted(r for r in ids if os.path.exists(os.path.join(parts, r + ".json")))
    if shard is not None:                                    # one machine's share: the parts stay for the join, which writes the plays file
        print(f"shard {shard[0]} of {shard[1]}: {len(out)} matches read, {len([r for r in ids if r in none])} with no hall, {len([r for r in ids if r in bad])} errors", list(bad.items())[:3])
        return
    def part(r):
        with open(os.path.join(parts, r + ".json")) as f: return json.load(f)
    fm, fe, ep, ut, ut_m, sc, n_rec = collections.Counter(), collections.Counter(), [], collections.Counter(), 0, [], 0
    tg = collections.Counter()                              # round 2 (3.4): target choice on the split
    es, es_d = collections.Counter(), collections.Counter()   # round 2 (3.4): the rows of escapes from a collapse by side and kind, and those a death followed within 10 s
    sn = collections.Counter()                              # round 2 (step 13a): the rows of a snare ready and unused by unit, side and kind
    r2, sv = [], collections.Counter()                      # round 2: each match's checks of the data, and the rows of saving a flag run by side and kind
    pv, dwaits = collections.Counter(), []                  # ... the rows of the runner pushed (3.2) the same way, and every wait of a pushed runner to use a defence that was ready
    waits = []                                              # ... and every wait from the first chance to a removal landing on a slowed runner (R-941: the usual one is the measure of a late removal)
    da, ds, da_s, da_odd = collections.Counter(), collections.Counter(), [], []      # step 13b: deaths by how they ended; resurrections stopped; seconds dead to the base res
    rc = []                                                 # R-907: each match's base res against the stored clock's two-minute mark
    with open(path, "w") as f:                               # written a match at a time: the three lists of the file are three passes over the parts
        f.write('{"matches": ' + json.dumps({r: {"map": idx[r]["map"], "date": idx[r]["date"][:10], "teams": idx[r]["teams"], **({"tests_only": True} if r in tests else {})} for r in out}) + ', "records": [')
        first = True
        for r in out:
            for x in part(r)["rec"]: f.write(("" if first else ", ") + json.dumps(x)); first = False; n_rec += 1
        f.write('], "plays": [')
        first = True
        for r in out:
            for x in (part(r)["ex"] or {}).get("plays", []): f.write(("" if first else ", ") + json.dumps(x)); first = False
        f.write('], "flag_cost": {')
        for i, r in enumerate(out):
            ex = part(r)["ex"] or {}
            f.write(("" if not i else ", ") + json.dumps(r) + ": " + json.dumps({k: v for k, v in ex.items() if k != "plays"}))
            for k, v in (ex.get("flag_moments") or {}).items(): fm[k] += v
            for k, v in (ex.get("flag_ends") or {}).items(): fe[k] += v
            if ex.get("end_play") and not ex["end_play"].get("short"): ep.append(ex["end_play"])
            for n_ in ex.get("untagged") or []: ut[n_] += 1
            ut_m += bool(ex.get("untagged"))
            sc += [(r, c) for c in ex.get("selfcheck") or []]
            if (ex.get("res_clock") or {}).get("n"): rc.append((r, ex["res_clock"]))
            for d_ in ex.get("deaths") or []:               # step 13b: what became of each death
                o_ = d_.get("after")
                if o_ is None: continue                     # a pact kill and the like carry it too; a death with none is counted under "no record"
                da[o_["kind"]] += 1
                if o_["kind"] == "base res": da_s.append(o_["dead_s"]); da["a base res went by"] += bool(o_.get("missed"))
                if o_["kind"] == "not recorded": da_odd.append(f"{r[:8]} {int(d_['t'] // 60)}:{int(d_['t'] % 60):02d}")
                for x_ in o_.get("stopped") or []: ds[x_["how"]] += 1
            r2.append(ex.get("round2_checks"))
            for x in ex.get("runner_pushed") or []:
                pv[(x["side"], x["kind"] + (", late" if x.get("late") and x.get("cast") else ""))] += 1
                if x["kind"] == "defence" and x.get("wait_s") is not None: dwaits.append(x["wait_s"])
            for x in ex.get("split_targets") or []:
                tg["rows"] += 1; tg["rows, " + str(x["objective"])] += 1
                for a_ in x["attempts"]: tg[f"attempts, {x['side']}, " + ("right" if a_["right"] else "wrong" if a_["wrong"] else "midline or frontline with no monk met" if x["objective"] == "offence" else "no right target by the job")] += 1
                if x.get("npcs"): tg["rows with NPCs damaged"] += 1; tg["first NPC damaged: " + x["npcs"][0]["kind"]] += 1
                g_ = x.get("npc_taken")
                if g_ is not None: tg["jobs to hold: rows"] += 1; tg["jobs to hold: NPC damage taken"] += bool(g_["dmg"]); tg["jobs to hold: it fed a death (fault)"] += g_["fault"]
            for x in ex.get("snares") or []:
                sn[(x["unit"], x["side"], x["kind"])] += 1
            for x in ex.get("escapes") or []:
                es[(x["side"], x["kind"] + (", an archer's Pin Down" if x.get("archer") else ", late removal" if x.get("late") else ""))] += 1; es_d[x["side"]] += bool(x["died"])
            for x in ex.get("flag_saves") or []:
                sv[(x["side"], x["kind"] + (", " + x["what"] if x["kind"] == "not interrupted" else ", late removal" if x.get("late") else ""))] += 1
                if x["kind"] == "slowed" and x.get("wait_s") is not None: waits.append(x["wait_s"])
        f.write('}, "errors": ' + json.dumps(bad) + "}")
    print(len(out), "matches,", n_rec, "moments,", len(bad), "errors", list(bad.items())[:3])
    kept = [r for r in out if r in tests]
    if kept: print(f"of them {len(kept)} kept as tests only (R-866: read against his marks, counted in no case and no figure): " + ", ".join(" v ".join(idx[r]["teams"]) for r in kept))
    print("flag runs set off for, by how the moment is read (R-461):", dict(fm))
    print("flag lives by how they ended, from gvg.report's flag objects (R-481):", dict(fe))
    print(f"the end of the match (jobs.lord_push, R-1212): {sum(1 for o in ep if (o.get('told') or {}).get('play') is not None)} Lord pushes (plays for 28:00); none in the others read to the end, by why: "
          f"{dict(collections.Counter((o.get('lord_push') or {}).get('why') or '' for o in ep if not o.get('short') and (o.get('told') or {}).get('play') is None))}")
    print(f"untagged skills on a bar (R-767: counted and listed, never read as doing nothing): {len(ut)} skills in {ut_m} matches" + (": " + ", ".join(f"{n} {k}" for n, k in ut.most_common(40)) if ut else ""))
    import execution as _ex
    off = sorted(((r, c) for r, c in rc if c["kind"] == "off"), key=lambda x: x[1]["off"])
    odd = [(r, c) for r, c in rc if c["kind"] == "no one clock" or (c["kind"] == "one return" and abs(c["phase"] - _ex.RES_FOUND_S) >= _ex.RES_CLOCK_OFF_S)]
    print(f"the base res on the stored clock (R-907; step 12: read at the match's own second): {len(rc)} matches in which the dead come back at a base res; in {len(off)} it is {_ex.RES_CLOCK_OFF_S} s or more off the two-minute mark and is read at its offset"
          + (" (" + ", ".join(f"{r[:8]} {c['off']:+d} s" for r, c in off) + ")" if off else "")
          + f"; {len(odd)} left on the mark for want of one base res" + (" (" + ", ".join(f"{r[:8]} {c['kind']}, {c['n']} returns" for r, c in odd) + ")" if odd else "")
          + f"; {sum(c['away'] for _r, c in rc)} returns in {sum(1 for _r, c in rc if c['away'])} matches lie away from their match's own res")
    da_s.sort()
    print("what became of each death (round 2, step 13b): " + ("; ".join(f"{k_} {n_}" for k_, n_ in sorted(da.items())) or "none")
          + (f"; lying dead to the base res, the middle one {da_s[len(da_s) // 2]:g} s" if da_s else "")
          + "; resurrections begun on a dead player and not finished: " + ("; ".join(f"{k_} {n_}" for k_, n_ in sorted(ds.items())) or "none")
          + (f"; found alive away from the base res with no resurrection in the record (R-460: said, never read as a base res): {', '.join(da_odd[:12])}" + (f" and {len(da_odd) - 12} more" if len(da_odd) > 12 else "") if da_odd else ""))
    r2_lines, r2_faults = _ex.say_checks(r2)
    print(chr(10).join(r2_lines))
    print("saving a flag run (round 2, 3.1), rows by whose entry and kind: " + ("; ".join(f"{s_}, {k_} {n_}" for (s_, k_), n_ in sorted(sv.items())) or "none"))
    if waits:                                               # R-941: the figure a late removal is read against, beside this run's own
        waits.sort()
        print(f"the usual wait for a removal on a slowed runner (R-941): {_ex.usual_wait():g} s in data/model/round2_lists.json; this run's own, the middle one of {len(waits)} removals after a chance: {waits[len(waits) // 2] if len(waits) % 2 else round((waits[len(waits) // 2 - 1] + waits[len(waits) // 2]) / 2, 2):g} s; "
              f"{sum(1 for w_ in waits if w_ > _ex.LATE_REMOVAL * _ex.usual_wait())} of them late (more than {round((_ex.LATE_REMOVAL - 1) * 100)}% slower)")
    print("target choice on the split (round 2, 3.4): " + ("; ".join(f"{k_} {n_}" for k_, n_ in sorted(tg.items())) or "none"))
    print("escapes from a collapse (round 2, 3.4), rows by whose entry and kind: " + ("; ".join(f"{s_}, {k_} {n_}" for (s_, k_), n_ in sorted(es.items())) or "none") + "; a death within 10 s: " + (", ".join(f"{s_} {n_}" for s_, n_ in sorted(es_d.items()) if n_) or "none"))
    print("a snare ready and unused (round 2, step 13a), rows by unit, whose entry and kind: " + ("; ".join(f"{u_}, {s_}, {k_} {n_}" for (u_, s_, k_), n_ in sorted(sn.items())) or "none"))
    print("the runner pushed (round 2, 3.2), rows by whose entry and kind: " + ("; ".join(f"{s_}, {k_} {n_}" for (s_, k_), n_ in sorted(pv.items())) or "none"))
    if dwaits:                                              # the figure a late defence is read against (R-941's form), beside this run's own
        dwaits.sort()
        print(f"the usual wait of a pushed runner to use a defence that is ready: {_ex.usual_defence_wait():g} s in data/model/round2_lists.json; this run's own, the middle one of {len(dwaits)} defences used: "
              f"{dwaits[len(dwaits) // 2] if len(dwaits) % 2 else round((dwaits[len(dwaits) // 2 - 1] + dwaits[len(dwaits) // 2]) / 2, 2):g} s")
    print(f"self-check (R-488): {len(sc)} times a player is counted in two fights at once for {JOIN_S} s or longer, in {len({r for r, _ in sc})} matches")
    if blanks((x for r in out for x in part(r)["rec"]), (p for r in out for p in (part(r)["ex"] or {}).get("plays", []))): sys.exit(1)
    if r2_faults: sys.exit("FAULT (R-460), round 2's checks of the data: " + "; ".join(r2_faults))
    shutil.rmtree(parts)                                     # the run is whole: the parts have served


def blanks(records, plays):
    """A reading which fails must fail loudly (R-460). Counts the blanks of every field of the moments' state and of the
    plays; a field blank on every row is a fault, printed as one and returned (the run then ends with an error). A
    blank that only means "not in the replay", or "does not apply here", shows as a share and is no fault."""
    rows = collections.defaultdict(lambda: [0, 0])
    def see(name, v): rows[name][0] += 1; rows[name][1] += v is None
    for x in records:
        for k, v in x["state"].items(): see("state." + k, v)
        for k in ("who", "scenario", "call", "verbs", "after"): see("moment." + k, x.get(k))
    for p in plays:
        for k in ("team", "scenario", "job", "met", "moment"):
            if k in p: see("play." + k, p[k])
        for k, v in (p.get("beside") or {}).items(): see(f"play[{p['play']}].beside." + k, v)
    some = sorted(((b / n, k) for k, (n, b) in rows.items() if b and b < n), reverse=True)
    fault = sorted(k for k, (n, b) in rows.items() if n >= 20 and b == n)
    print("blank in part (share of rows):", ", ".join(f"{k} {s:.0%}" for s, k in some) or "none")
    if fault: print("FAULT, blank on every row:", ", ".join(fault))
    return fault


def counts(path):
    D = json.load(open(path)); R = D["records"]
    print(len(D["matches"]), "matches;", len(R), "moments;", sum(x["forced"] for x in R), "forced")
    for fam in (1, 2, 3):
        F = [x for x in R if x["family"] == fam]
        print(f"\nFamily {fam}: {FAMILY[fam]} ({len(F)} moments, {round(100 * sum(x['forced'] for x in F) / max(len(F), 1))}% forced)")
        sc = collections.Counter(x["scenario"]["key"] for x in F)
        for k, n in sc.most_common():
            calls = collections.Counter(x["call"]["key"] for x in F if x["scenario"]["key"] == k and not x["forced"])
            lab = next(x["scenario"]["label"] for x in F if x["scenario"]["key"] == k)
            print(f"  {n:5}  {lab}")
            print("         " + "; ".join(f"{c} {v}" for c, v in calls.most_common(7)))


def after(path):
    """What followed each call, on average, at 90 s (the consequence record over every counted match). A description
    for checking that the readings make sense, not a verdict: nothing here is adjusted for the situation, and a call
    made from a losing position looks worse than it was. Forced reads are left out."""
    D = json.load(open(path)); R = [x for x in D["records"] if not x["forced"] and not x["after"]["90"]["ended"]]
    mean = lambda xs: (sum(xs) / len(xs)) if xs else 0.0
    print(len(R), "moments not forced, the match still going 90 s on. Columns, all from the deciding team's side over the 90 s: deaths (own, enemy);")
    print("NPCs lost (own, enemy); change in flag lead (flags); player-seconds up in the main team's fight; the same in other fights;")
    print("seconds with a player away for the flag (own, enemy); steps moved on the ladder (+ is toward the own pit)")
    for fam in (1, 2, 3):
        F = [x for x in R if x["family"] == fam]
        print(f"\nFamily {fam}: {FAMILY[fam]} ({len(F)})")
        for k, n in collections.Counter(x["call"]["key"] for x in F).most_common(12):
            G = [x["after"]["90"] for x in F if x["call"]["key"] == k]
            L = [g["lead_change"] for g in G if g["lead_change"] is not None]
            St = [g["step"][1] - g["step"][0] for g in G if None not in g["step"]]
            print(f"  {n:5} {k[:44]:44} deaths {mean([g['deaths'][0] for g in G]):.2f} {mean([g['deaths'][1] for g in G]):.2f}  NPCs {mean([g['npcs'][0] for g in G]):.2f} {mean([g['npcs'][1] for g in G]):.2f}"
                  f"  lead {mean(L):+.2f}  main {mean([g['numbers']['main_net'] for g in G]):+6.1f}  other {mean([g['numbers']['side_net'] for g in G]):+6.1f}"
                  f"  away {mean([g['flag_away_s'][0] for g in G]):4.1f} {mean([g['flag_away_s'][1] for g in G]):4.1f}  ladder {mean(St):+.2f}")
    T = [x["call"]["shape"]["timing"] for x in R]
    dl = [t for t in T if t["kind"]]
    print(f"\nTiming (R-297, R-321): {sum(1 for t in T if t['delay_s'] is not None)} calls with a first move read; {sum(1 for t in T if t['words'] == 'on time')} on time; "
          f"{len(dl)} delayed, of which {sum(1 for t in dl if t['kind'] == 'decision')} with something being gained elsewhere (a decision) and {sum(1 for t in dl if t['kind'] == 'execution')} with nothing (execution)")
    gl = collections.Counter(g.split(" (")[0] for t in dl for g in t["gained_elsewhere"])
    print("  what was being gained: " + "; ".join(f"{k} {v}" for k, v in gl.most_common()))


def runner(path):
    """The cost of running a flag in players (R-412: "roughly 0.8 of a player down, to be measured"), three ways."""
    D = json.load(open(path)); X = D["flag_cost"]
    runs = [r for v in X.values() if v for r in v["runs"]]
    med = lambda xs: statistics.median(xs) if xs else 0
    cap = [r for r in runs if r["how"] == "captured"]
    print(f"{len(runs)} flags run in {len(X)} matches ({len(cap)} captured)")
    print("1. While a flag is being run (from the runner leaving his team for it to its end), in the seconds his main team stood in a fight:")
    for name, rows in [("every flag", runs), ("captured", cap)] + [(f, [r for r in runs if r["form"] == f]) for f, _ in collections.Counter(r["form"] or "open" for r in runs).most_common(6)]:
        fs, ms = sum(r["fight_s"] for r in rows), sum(r["miss_s"] for r in rows)
        print(f"   {(name or 'open'):22} {len(rows):5} flags; run {med([r['run_s'] for r in rows]):5.0f} s (median); a fight for {100 * fs / max(sum(r['run_s'] for r in rows), 1):3.0f}% of it; a carrier missing from that fight {ms / max(fs, 1):.2f} of the time")
    for k, words in (("stand", "around the stand"), ("own", "on the runner's own ground"), ("enemy", "on the enemy's ground")):
        fs, ms = sum(r["by"][k][0] for r in runs if "by" in r), sum(r["by"][k][1] for r in runs if "by" in r)
        print(f"   with the main fight {words:28} {fs:8} s of fight; a carrier missing {ms / max(fs, 1):.2f} of the time")
    print("2. Seconds away from the fight per flag (R-360) over the run's length, captured flags: "
          f"{sum(r['away_s'] for r in cap) / max(sum(r['run_s'] for r in cap), 1):.2f} (median away {med([r['away_s'] for r in cap]):.0f} s of {med([r['run_s'] for r in cap]):.0f} s)")
    duty = [v["duty"][i] for v in X.values() if v for i in (0, 1) if v["duty"][i][0] >= 120]
    sh = sorted(d_[1] / d_[0] for d_ in duty)
    q = lambda p: sh[int(p * (len(sh) - 1))] if sh else 0
    print(f"3. Over a whole match, players away for the flag while the main team stood in a fight: {sum(d_[1] for d_ in duty) / max(sum(d_[0] for d_ in duty), 1):.2f} of a player on average "
          f"({len(duty)} team-matches; a quarter of them under {q(0.25):.2f}, half under {q(0.5):.2f}, a quarter over {q(0.75):.2f})")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "all": run_all(a[1], int(a[a.index("--jobs") + 1]) if "--jobs" in a else 2, dev_ids() if "--dev" in a else None, fresh="--fresh" in a,
                                    shard=(int(a[a.index("--shard") + 1]), int(a[a.index("--shard") + 2])) if "--shard" in a else None)
    elif a and a[0] == "counts": counts(a[1])
    elif a and a[0] == "after": after(a[1])
    elif a and a[0] == "runner": runner(a[1])
    elif a and a[0] == "flags":         # how every flag's life ended, over all counted matches
        import multiprocessing, common
        c, brief, bad = collections.Counter(), 0, 0
        with common.pool(int(a[a.index("--jobs") + 1]) if "--jobs" in a else 2) as pool:
            for rid, rows in pool.imap_unordered(_flag_forms, common.replay_ids(), chunksize=4):
                if not isinstance(rows, list): bad += rows is not None; continue
                for form, n, b in rows: c[form] += 1; brief += b
        tot = sum(c.values())
        for k, v in c.most_common(): print(f"{v:6} {round(100 * v / tot):3}%  {k}")
        print(f"{brief} pickups dropped within {SERIOUS_CARRY_S} s without a capture (not counted as carries); {bad} matches failed")
    elif a:
        from replaylib import Match
        if len(a) > 1 and a[1] == "end":                       # the end of the match as the draft record reads it (R-640 to R-646)
            from state import GameState
            import common
            print(json.dumps(Moments(GameState(Match.from_branch(next((r for r in common.replay_ids() if r.startswith(a[0])), a[0])))).end_play(), ensure_ascii=False, indent=1)); sys.exit()
        if len(a) > 1 and a[1] in ("splits", "flags"):         # the records, as kept
            from replaylib import Match
            from state import GameState
            import common
            st_ = GameState(Match.from_branch(next((r for r in common.replay_ids() if r.startswith(a[0])), a[0])))
            M_ = Moments(st_)
            print(json.dumps({"flux": flux_at(st_.m.o["meta"]["started"]), "attempts": M_.attempts(), "caught": M_.caught(), "split_fights": M_.split_fights(), "moves": [{k: v for k, v in x.items() if k not in ("with", "ids", "each")} for x in M_.moves()]} if a[1] == "splits" else M_.flags_record(), indent=1, default=list))
            sys.exit()
        recs = match_records(a[0]) or []
        for x in recs:
            if len(a) > 1 and str(x["family"]) != a[1]: continue
            print(f"{Match.f(x['t'] * 10):>5} F{x['family']} {x['team']:5} {x['scenario']['label']}"
                  + (f" ({', '.join(x['who'])})" if x["who"] else "") + f" -> {x['call']['label']}" + (" [forced: " + ", ".join(x["died"]) + "]" if x["forced"] else ""))
    else: print(__doc__)
